#!/usr/bin/env python3
"""Lazy-cut MILP for kappa>=5 first-layer completions of WOW-II-199 profiles."""

from __future__ import annotations

import hashlib
import itertools as it
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

from cycle290_boundary_ramsey import canonical, profiles
from cycle290_global_boundary import build, boundary_indices, external_vertices
from cycle291_verify import EXPECTED_REJECTED


def fixed_edges(profile):
    vertices = external_vertices(profile)
    out = {(i, (i + 1) % 5) if i < (i + 1) % 5 else ((i + 1) % 5, i) for i in range(5)}
    # Repair wrap representation and attach each external vertex to its C5 neighbors.
    out = {tuple(sorted((i, (i + 1) % 5))) for i in range(5)}
    for j, (_, _, neighbors) in enumerate(vertices):
        for c in neighbors:
            out.add(tuple(sorted((c, 5 + j))))
    return out


def components(n, edges, removed):
    live = [v for v in range(n) if v not in removed]
    if not live:
        return []
    adj = {v: [] for v in live}
    for u, v in edges:
        if u in adj and v in adj:
            adj[u].append(v)
            adj[v].append(u)
    unseen = set(live)
    out = []
    while unseen:
        root = min(unseen)
        stack = [root]
        unseen.remove(root)
        comp = {root}
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v)
                    comp.add(v)
                    stack.append(v)
        out.append(frozenset(comp))
    return out


def violated_cuts(profile, selected):
    ext = external_vertices(profile)
    n = 5 + len(ext)
    edges = fixed_edges(profile) | {tuple(sorted((5 + u, 5 + v))) for u, v in selected}
    violations = []
    for r in range(5):
        for removed_tuple in it.combinations(range(n), r):
            removed = frozenset(removed_tuple)
            comps = components(n, edges, removed)
            if len(comps) > 1:
                live = frozenset(range(n)) - removed
                for comp in comps:
                    other = live - comp
                    # Canonicalize complementary shores.
                    shore = min(comp, other, key=lambda x: (len(x), tuple(sorted(x))))
                    violations.append((removed, shore))
    return violations


def base_rows(profile, edges, hits, triangles):
    rows = []
    for mask in triangles:
        rows.append(({i: 1.0 for i in range(len(edges)) if mask >> i & 1}, -np.inf, 2.0))
    for mask in hits:
        rows.append(({i: 1.0 for i in range(len(edges)) if mask >> i & 1}, 1.0, np.inf))
    return rows


def solve_rows(edge_count, rows):
    mat = lil_matrix((len(rows), edge_count), dtype=float)
    lo = np.empty(len(rows))
    hi = np.empty(len(rows))
    for r, (cols, lower, upper) in enumerate(rows):
        for c, value in cols.items():
            mat[r, c] = value
        lo[r], hi[r] = lower, upper
    return milp(
        c=np.ones(edge_count),
        integrality=np.ones(edge_count),
        bounds=Bounds(np.zeros(edge_count), np.ones(edge_count)),
        constraints=LinearConstraint(mat.tocsr(), lo, hi),
        options={"presolve": True},
    )


def solve_profile(profile, batch_all=True):
    vertices, edges, hits, triangles, possible = build(profile)
    if not possible:
        return False, (), 0, 0, "base-impossible"
    index = {e: i for i, e in enumerate(edges)}
    rows = base_rows(profile, edges, hits, triangles)
    cut_keys = set()
    iterations = 0
    while True:
        iterations += 1
        result = solve_rows(len(edges), rows)
        if not result.success:
            return False, (), iterations, len(cut_keys), "milp-infeasible"
        selected = tuple(edges[i] for i, x in enumerate(result.x) if x > 0.5)
        violations = violated_cuts(profile, selected)
        if not violations:
            return True, selected, iterations, len(cut_keys), "witness"
        added = 0
        for removed, shore in violations:
            live = frozenset(range(5 + len(vertices))) - removed
            other = live - shore
            cols = {}
            for i, (u, v) in enumerate(edges):
                gu, gv = 5 + u, 5 + v
                if (gu in shore and gv in other) or (gv in shore and gu in other):
                    cols[i] = 1.0
            key = (tuple(sorted(removed)), tuple(sorted(shore)), tuple(sorted(cols)))
            if key not in cut_keys:
                cut_keys.add(key)
                if not cols:
                    return False, (), iterations, len(cut_keys), "structural-cut"
                rows.append((cols, 1.0, np.inf))
                added += 1
                if not batch_all:
                    break
        if added == 0:
            raise AssertionError("violations found but no new cut")


def verify(profile, selected):
    vertices, edges, hits, triangles, possible = build(profile)
    assert possible
    idx = {e: i for i, e in enumerate(edges)}
    mask = sum(1 << idx[e] for e in selected)
    assert not any((mask & t) == t for t in triangles)
    assert all(mask & h for h in hits)
    assert not violated_cuts(profile, selected)


def main():
    start = time.perf_counter()
    reps = sorted({canonical(p) for p in profiles()})
    survivors = [p for p in reps if p not in EXPECTED_REJECTED]
    assert len(survivors) == 60
    rows = []
    for p in survivors:
        t0 = time.perf_counter()
        ok, witness, iterations, cuts, status = solve_profile(p, batch_all=True)
        if ok:
            verify(p, witness)
        rows.append({
            "profile": p,
            "feasible": ok,
            "status": status,
            "selected_edges": witness,
            "selected_edge_count": len(witness),
            "milp_iterations": iterations,
            "connectivity_cuts": cuts,
            "seconds": time.perf_counter() - t0,
        })
        print(len(rows), p, ok, status, iterations, cuts, rows[-1]["seconds"], flush=True)
    payload = {
        "claim_id": "RMEO-WOW199-K5-TRUNCATED-REALIZABILITY-20261205-01",
        "scope": "C5 plus first-layer vertices only; positive witnesses are exact, negative results do not exclude extensions with outer layers",
        "classes_tested": len(rows),
        "witness_classes": sum(x["feasible"] for x in rows),
        "nonwitness_classes": sum(not x["feasible"] for x in rows),
        "witnesses_verified": sum(x["feasible"] for x in rows),
        "total_milp_iterations": sum(x["milp_iterations"] for x in rows),
        "total_connectivity_cuts": sum(x["connectivity_cuts"] for x in rows),
        "elapsed_seconds": time.perf_counter() - start,
        "rows_sha256": hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",", ":"), default=list).encode()).hexdigest(),
        "rows": rows,
    }
    Path("cycle293_k5_realizability_results.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "rows"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
