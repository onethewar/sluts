#!/usr/bin/env python3
"""Global simultaneous boundary-completion audit for the 501 WOW-II-199 profiles."""

from __future__ import annotations

import hashlib
import itertools as it
import json
import platform
import statistics
import time
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

from cycle290_boundary_ramsey import accepted, canonical, profiles


def now_pair() -> dict[str, str]:
    utc = datetime.now(timezone.utc)
    return {"utc": utc.isoformat(timespec="microseconds"), "et": utc.astimezone(ZoneInfo("America/New_York")).isoformat(timespec="microseconds")}


def external_vertices(profile: tuple[int, ...]) -> tuple[tuple[str, int, frozenset[int]], ...]:
    a, b = profile[:5], profile[5:]
    out = []
    for i in range(5):
        out.extend([("a", i, frozenset(((i - 1) % 5, (i + 1) % 5)))] * a[i])
        out.extend([("b", i, frozenset((i,)))] * b[i])
    return tuple(out)


def boundary_indices(vertices: tuple[tuple[str, int, frozenset[int]], ...], removed: int) -> tuple[int, ...]:
    return tuple(
        j for j, (kind, i, _) in enumerate(vertices)
        if (kind == "b" and i != removed) or (kind == "a" and i in ((removed - 1) % 5, (removed + 1) % 5))
    )


def build(profile: tuple[int, ...]):
    vertices = external_vertices(profile)
    edges = tuple((u, v) for u, v in it.combinations(range(len(vertices)), 2) if vertices[u][2].isdisjoint(vertices[v][2]))
    idx = {e: i for i, e in enumerate(edges)}
    hit_masks = []
    for removed in range(5):
        bd = boundary_indices(vertices, removed)
        for quad in it.combinations(bd, 4):
            mask = 0
            for e in it.combinations(quad, 2):
                if e in idx:
                    mask |= 1 << idx[e]
            if mask == 0:
                return vertices, edges, (), (), False
            hit_masks.append(mask)
    triangle_masks = []
    for tri in it.combinations(range(len(vertices)), 3):
        mask = 0
        for e in it.combinations(tri, 2):
            if e in idx:
                mask |= 1 << idx[e]
        if mask.bit_count() == 3:
            triangle_masks.append(mask)
    return vertices, edges, tuple(set(hit_masks)), tuple(triangle_masks), True


def solve_hitting(profile: tuple[int, ...]):
    vertices, edges, hits, triangles, possible = build(profile)
    if not possible:
        return False, (), 1
    calls = 0

    @lru_cache(maxsize=None)
    def search(chosen: int) -> int | None:
        nonlocal calls
        calls += 1
        if any((chosen & t) == t for t in triangles):
            return None
        pending = [m for m in hits if not chosen & m]
        if not pending:
            return chosen
        # Fewest currently triangle-safe branches first.
        best_bits = None
        best_count = 10**9
        for mask in pending:
            safe = 0
            bits = mask
            while bits:
                bit = bits & -bits
                bits -= bit
                trial = chosen | bit
                if not any((trial & t) == t for t in triangles):
                    safe |= bit
            count = safe.bit_count()
            if count == 0:
                return None
            if count < best_count:
                best_count, best_bits = count, safe
        assert best_bits is not None
        bits = best_bits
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
    return True, tuple(edges[i] for i in range(len(edges)) if result >> i & 1), calls


def solve_milp(profile: tuple[int, ...]):
    vertices, edges, hits, triangles, possible = build(profile)
    if not possible:
        return False, ()
    rows = []
    for mask in triangles:
        rows.append(({i: 1.0 for i in range(len(edges)) if mask >> i & 1}, -np.inf, 2.0))
    for mask in hits:
        rows.append(({i: 1.0 for i in range(len(edges)) if mask >> i & 1}, 1.0, np.inf))
    if not rows:
        return True, ()
    mat = lil_matrix((len(rows), len(edges)), dtype=float)
    lo, hi = np.empty(len(rows)), np.empty(len(rows))
    for r, (cols, lower, upper) in enumerate(rows):
        for c, value in cols.items():
            mat[r, c] = value
        lo[r], hi[r] = lower, upper
    result = milp(c=np.ones(len(edges)), integrality=np.ones(len(edges)), bounds=Bounds(0, 1), constraints=LinearConstraint(mat.tocsr(), lo, hi), options={"presolve": True})
    if not result.success:
        return False, ()
    return True, tuple(edges[i] for i, x in enumerate(result.x) if x > 0.5)


def verify(profile: tuple[int, ...], witness: tuple[tuple[int, int], ...]) -> None:
    vertices = external_vertices(profile)
    eset = {tuple(sorted(e)) for e in witness}
    assert all(vertices[u][2].isdisjoint(vertices[v][2]) for u, v in eset)
    for tri in it.combinations(range(len(vertices)), 3):
        assert not all(tuple(sorted(e)) in eset for e in it.combinations(tri, 2))
    for removed in range(5):
        bd = boundary_indices(vertices, removed)
        for quad in it.combinations(bd, 4):
            assert any(tuple(sorted(e)) in eset for e in it.combinations(quad, 2))


def main() -> None:
    start = now_pair()
    ps = profiles()
    reps = sorted({canonical(p) for p in ps})
    recovered = json.loads(Path("recovered/cycle7/profiles5.json").read_text())
    assert set(reps) == {tuple(x) for x in recovered["representatives"]}

    hit_times, milp_times = [], []
    hit_result = milp_result = {}
    total_calls = 0
    # Representatives are sufficient because feasibility is dihedrally invariant.
    for trial in range(3):
        for method in (("hit", "milp") if trial % 2 == 0 else ("milp", "hit")):
            t0 = time.perf_counter()
            local = {}
            for p in reps:
                if method == "hit":
                    ok, witness, calls = solve_hitting(p)
                    total_calls += calls
                else:
                    ok, witness = solve_milp(p)
                if ok:
                    verify(p, witness)
                local[p] = (ok, witness)
            elapsed = time.perf_counter() - t0
            if method == "hit":
                hit_times.append(elapsed)
                hit_result = local
            else:
                milp_times.append(elapsed)
                milp_result = local
    assert {p: x[0] for p, x in hit_result.items()} == {p: x[0] for p, x in milp_result.items()}
    survivors = [p for p in reps if hit_result[p][0]]
    rejected = [p for p in reps if not hit_result[p][0]]
    rows = [{"profile": p, "feasible": hit_result[p][0], "witness_edges": hit_result[p][1]} for p in reps]
    output = {
        "claim_id": "RMEO-WOW199-K5-GLOBAL-BOUNDARY-20261204-01",
        "scope": "simultaneous first-layer edge completion necessary condition; not full graph realizability, connectivity, outer layers, induced-tree bound, or traceability",
        "start": start,
        "end": now_pair(),
        "python": platform.python_version(),
        "scipy": __import__("scipy").__version__,
        "input_profiles": len(ps),
        "input_dihedral_representatives": len(reps),
        "dual_solver_agreements": len(reps),
        "dual_solver_total": len(reps),
        "surviving_representatives": len(survivors),
        "rejected_representatives": len(rejected),
        "rejected_profiles_by_orbit": sum(1 for p in ps if canonical(p) in set(rejected)),
        "representative_reduction_percent": 100 * len(rejected) / len(reps),
        "hitting_search_calls_across_three_trials": total_calls,
        "hitting_seconds": hit_times,
        "milp_seconds": milp_times,
        "median_hitting_seconds": statistics.median(hit_times),
        "median_milp_seconds": statistics.median(milp_times),
        "rows_sha256": hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "rejected_profile_list": rejected,
        "limitations": [
            "Only edges among first-layer external vertices are selected; distance-two/three vertices are absent.",
            "Feasibility is necessary, not sufficient, for a qualifying graph.",
            "Novelty and independent external verification are unestablished.",
        ],
    }
    output["hitting_runtime_reduction_vs_milp_percent"] = 100 * (output["median_milp_seconds"] - output["median_hitting_seconds"]) / output["median_milp_seconds"]
    Path("cycle290_global_boundary_results.json").write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    Path("cycle290_global_boundary_rows.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
