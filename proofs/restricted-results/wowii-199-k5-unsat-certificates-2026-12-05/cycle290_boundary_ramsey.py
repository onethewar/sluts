#!/usr/bin/env python3
"""Exact boundary-Ramsey feasibility audit for WOW II 199, kappa=5.

The recovered 501 profiles describe attachment counts around an induced C5.
For each deleted cycle vertex, the remaining P4 has a private boundary of at
most eight vertices.  In any graph with maximum induced-tree order <= 7 that
boundary must have independence number <= 3.  Triangle-freeness forbids an
edge between two boundary vertices that share a cycle neighbor.

This script asks the exact finite completion question: can the allowed pairs
be selected so that the boundary is triangle-free and has alpha <= 3?  It
solves every instance twice: a small proof-oriented hitting-set search and a
binary MILP (SciPy/HiGHS).
"""

from __future__ import annotations

import hashlib
import itertools as it
import json
import platform
import statistics
import time
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo
from datetime import datetime, timezone

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix


def now_pair() -> dict[str, str]:
    utc = datetime.now(timezone.utc)
    return {
        "utc": utc.isoformat(timespec="microseconds"),
        "et": utc.astimezone(ZoneInfo("America/New_York")).isoformat(timespec="microseconds"),
    }


def accepted(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    q = tuple(a[i - 1] + a[(i + 1) % 5] for i in range(5))
    total_b = sum(b)
    return (
        max(q) <= 3
        and all(3 <= q[i] + b[i] <= 4 and total_b - b[i] + q[i] <= 8 for i in range(5))
        and all(b[j] + a[h] <= 3 for j in range(5) for h in ((j - 1) % 5, (j + 1) % 5))
    )


def transforms(profile: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    a, b = profile[:5], profile[5:]
    return tuple(
        tuple(a[(sign * i + shift) % 5] for i in range(5))
        + tuple(b[(sign * i + shift) % 5] for i in range(5))
        for shift in range(5)
        for sign in (-1, 1)
    )


def canonical(profile: tuple[int, ...]) -> tuple[int, ...]:
    return min(transforms(profile))


def profiles() -> set[tuple[int, ...]]:
    out: set[tuple[int, ...]] = set()
    for a in it.product(range(4), repeat=5):
        q = tuple(a[i - 1] + a[(i + 1) % 5] for i in range(5))
        if max(q) > 3:
            continue
        domains = [tuple(x for x in range(4) if 3 <= q[i] + x <= 4) for i in range(5)]
        if any(not d for d in domains):
            continue
        for b in it.product(*domains):
            if accepted(a, b):
                out.add(a + b)
    return out


def boundary(profile: tuple[int, ...], removed: int) -> tuple[frozenset[int], ...]:
    """Return original C5-neighborhoods of private-boundary vertices."""
    a, b = profile[:5], profile[5:]
    items: list[frozenset[int]] = []
    for h in ((removed - 1) % 5, (removed + 1) % 5):
        items.extend([frozenset(((h - 1) % 5, (h + 1) % 5))] * a[h])
    for j in range(5):
        if j != removed:
            items.extend([frozenset((j,))] * b[j])
    return tuple(sorted(items, key=lambda s: tuple(sorted(s))))


def allowed_edges(items: tuple[frozenset[int], ...]) -> tuple[tuple[int, int], ...]:
    return tuple((u, v) for u, v in it.combinations(range(len(items)), 2) if items[u].isdisjoint(items[v]))


def solve_hitting(items: tuple[frozenset[int], ...]) -> tuple[bool, tuple[tuple[int, int], ...], int]:
    n = len(items)
    edges = allowed_edges(items)
    edge_index = {e: i for i, e in enumerate(edges)}
    four_masks: list[int] = []
    for quad in it.combinations(range(n), 4):
        mask = 0
        for e in it.combinations(quad, 2):
            if e in edge_index:
                mask |= 1 << edge_index[e]
        if mask == 0:
            return False, (), 1
        four_masks.append(mask)

    triangle_edge_masks = []
    for tri in it.combinations(range(n), 3):
        mask = 0
        for e in it.combinations(tri, 2):
            if e in edge_index:
                mask |= 1 << edge_index[e]
        if mask.bit_count() == 3:
            triangle_edge_masks.append(mask)

    calls = 0

    @lru_cache(maxsize=None)
    def search(chosen: int) -> int | None:
        nonlocal calls
        calls += 1
        if any((chosen & tm) == tm for tm in triangle_edge_masks):
            return None
        unsatisfied = [m for m in four_masks if not (chosen & m)]
        if not unsatisfied:
            return chosen
        # Branch on the most constrained independent-four obligation.
        target = min(unsatisfied, key=int.bit_count)
        bits = target
        while bits:
            bit = bits & -bits
            bits -= bit
            result = search(chosen | bit)
            if result is not None:
                return result
        return None

    result = search(0)
    if result is None:
        return False, (), calls
    witness = tuple(edges[i] for i in range(len(edges)) if result >> i & 1)
    return True, witness, calls


def solve_milp(items: tuple[frozenset[int], ...]) -> tuple[bool, tuple[tuple[int, int], ...]]:
    n = len(items)
    edges = allowed_edges(items)
    idx = {e: i for i, e in enumerate(edges)}
    rows: list[tuple[dict[int, float], float, float]] = []
    for tri in it.combinations(range(n), 3):
        cols = {idx[e]: 1.0 for e in it.combinations(tri, 2) if e in idx}
        if len(cols) == 3:
            rows.append((cols, -np.inf, 2.0))
    for quad in it.combinations(range(n), 4):
        cols = {idx[e]: 1.0 for e in it.combinations(quad, 2) if e in idx}
        if not cols:
            return False, ()
        rows.append((cols, 1.0, np.inf))
    if not rows:
        return True, ()
    mat = lil_matrix((len(rows), len(edges)), dtype=float)
    lo = np.empty(len(rows))
    hi = np.empty(len(rows))
    for r, (cols, lower, upper) in enumerate(rows):
        for c, value in cols.items():
            mat[r, c] = value
        lo[r], hi[r] = lower, upper
    result = milp(
        c=np.ones(len(edges)),
        integrality=np.ones(len(edges)),
        bounds=Bounds(np.zeros(len(edges)), np.ones(len(edges))),
        constraints=LinearConstraint(mat.tocsr(), lo, hi),
        options={"presolve": True},
    )
    if not result.success:
        return False, ()
    chosen = tuple(edges[i] for i, x in enumerate(result.x) if x > 0.5)
    return True, chosen


def check_witness(items: tuple[frozenset[int], ...], edges: tuple[tuple[int, int], ...]) -> None:
    n = len(items)
    eset = {tuple(sorted(e)) for e in edges}
    assert all(items[u].isdisjoint(items[v]) for u, v in eset)
    assert all(not all(tuple(sorted(e)) in eset for e in it.combinations(tri, 2)) for tri in it.combinations(range(n), 3))
    assert all(any(tuple(sorted(e)) in eset for e in it.combinations(quad, 2)) for quad in it.combinations(range(n), 4))


def digest(rows: list[dict]) -> str:
    payload = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def main() -> None:
    start = now_pair()
    ps = profiles()
    recovered = json.loads(Path("recovered/cycle7/profiles5.json").read_text())
    reps0 = {tuple(x) for x in recovered["representatives"]}
    assert len(ps) == 501 and {canonical(p) for p in ps} == reps0

    # Cache exact answers by the ordered list of neighborhood types.
    unique_items = sorted({boundary(p, i) for p in ps for i in range(5)}, key=lambda x: (len(x), x))
    hit_results = {}
    milp_results = {}
    hit_times = []
    milp_times = []
    calls = 0
    for trial in range(3):
        order = ("hit", "milp") if trial % 2 == 0 else ("milp", "hit")
        for method in order:
            t0 = time.perf_counter()
            local = {}
            for items in unique_items:
                if method == "hit":
                    ok, witness, c = solve_hitting(items)
                    calls += c
                else:
                    ok, witness = solve_milp(items)
                if ok:
                    check_witness(items, witness)
                local[items] = (ok, witness)
            elapsed = time.perf_counter() - t0
            (hit_times if method == "hit" else milp_times).append(elapsed)
            if method == "hit":
                hit_results = local
            else:
                milp_results = local
    assert {k: v[0] for k, v in hit_results.items()} == {k: v[0] for k, v in milp_results.items()}

    rows = []
    surviving = set()
    rejected = set()
    for p in sorted(ps):
        boundary_results = [hit_results[boundary(p, i)][0] for i in range(5)]
        row = {"profile": p, "boundaries": boundary_results}
        rows.append(row)
        (surviving if all(boundary_results) else rejected).add(p)
    surviving_reps = {canonical(p) for p in surviving}
    rejected_reps = reps0 - surviving_reps
    end = now_pair()

    output = {
        "claim_id": "RMEO-WOW199-K5-BOUNDARY-RAMSEY-20261204-01",
        "scope": "exact private-boundary completion necessary condition; not full graph realizability, connectivity, or traceability",
        "start": start,
        "end": end,
        "python": platform.python_version(),
        "scipy": __import__("scipy").__version__,
        "input_profiles": len(ps),
        "input_dihedral_representatives": len(reps0),
        "boundary_instances": 5 * len(ps),
        "unique_boundary_signatures": len(unique_items),
        "dual_solver_agreements": len(unique_items),
        "dual_solver_total": len(unique_items),
        "surviving_profiles": len(surviving),
        "rejected_profiles": len(rejected),
        "surviving_dihedral_representatives": len(surviving_reps),
        "rejected_dihedral_representatives": len(rejected_reps),
        "profile_reduction_percent": 100 * len(rejected) / len(ps),
        "representative_reduction_percent": 100 * len(rejected_reps) / len(reps0),
        "hitting_search_calls_across_three_trials": calls,
        "trials_per_solver": 3,
        "hitting_seconds": hit_times,
        "milp_seconds": milp_times,
        "median_hitting_seconds": statistics.median(hit_times),
        "median_milp_seconds": statistics.median(milp_times),
        "rows_sha256": digest(rows),
        "surviving_representatives": sorted(surviving_reps),
        "rejected_representatives": sorted(rejected_reps),
        "limitations": [
            "The completion is checked separately for each of five boundaries; a single global edge set realizing all completions is not constructed.",
            "Passing does not establish graph realizability, vertex connectivity five, induced-tree bound, or a Hamiltonian path.",
            "Novelty and independent external verification are unestablished.",
        ],
    }
    output["hitting_runtime_reduction_vs_milp_percent"] = 100 * (
        output["median_milp_seconds"] - output["median_hitting_seconds"]
    ) / output["median_milp_seconds"]
    Path("cycle290_boundary_ramsey_results.json").write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    Path("cycle290_boundary_ramsey_rows.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
