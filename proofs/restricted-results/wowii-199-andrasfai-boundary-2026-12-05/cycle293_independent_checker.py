#!/usr/bin/env python3
"""Independent exact audit of Cycle 293 positive graph witnesses."""

from __future__ import annotations

import itertools as it
import json
import time
from functools import lru_cache
from pathlib import Path


def external(profile):
    a, b = profile[:5], profile[5:]
    out = []
    for i in range(5):
        out += [frozenset(((i - 1) % 5, (i + 1) % 5))] * a[i]
        out += [frozenset((i,))] * b[i]
    return out


def graph(profile, selected):
    ext = external(profile)
    n = 5 + len(ext)
    edges = {tuple(sorted((i, (i + 1) % 5))) for i in range(5)}
    for j, neighbors in enumerate(ext):
        for c in neighbors:
            edges.add(tuple(sorted((c, 5 + j))))
    for u, v in selected:
        assert ext[u].isdisjoint(ext[v])
        edges.add(tuple(sorted((5 + u, 5 + v))))
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return ext, edges, adj


def connected_after(adj, removed):
    n = len(adj)
    live = ((1 << n) - 1) & ~removed
    if live == 0:
        return True
    seen = live & -live
    frontier = seen
    while frontier:
        bit = frontier & -frontier
        frontier -= bit
        u = bit.bit_length() - 1
        new = adj[u] & live & ~seen
        seen |= new
        frontier |= new
    return seen == live


def minimum_cut(adj):
    n = len(adj)
    for r in range(n - 1):
        for cut in it.combinations(range(n), r):
            mask = sum(1 << x for x in cut)
            if not connected_after(adj, mask):
                return cut
    return tuple(range(n - 1))


def boundary_checks(profile, selected):
    ext = external(profile)
    eset = {tuple(sorted(e)) for e in selected}
    for removed in range(5):
        boundary = [j for j, neighbors in enumerate(ext)
                    if (len(neighbors) == 1 and removed not in neighbors)
                    or (len(neighbors) == 2 and removed in ((next(iter(neighbors)) - 1) % 5, (next(iter(neighbors)) + 1) % 5))]
        # Use the defining attachment types directly to avoid the compact formula above.
        boundary = []
        a, b = profile[:5], profile[5:]
        cursor = 0
        for i in range(5):
            for _ in range(a[i]):
                if i in ((removed - 1) % 5, (removed + 1) % 5):
                    boundary.append(cursor)
                cursor += 1
            for _ in range(b[i]):
                if i != removed:
                    boundary.append(cursor)
                cursor += 1
        for quad in it.combinations(boundary, 4):
            assert any(tuple(sorted(e)) in eset for e in it.combinations(quad, 2))


def induced_tree_of_size(adj, size):
    n = len(adj)
    for subset in it.combinations(range(n), size):
        mask = sum(1 << x for x in subset)
        edge_twice = sum((adj[v] & mask).bit_count() for v in subset)
        if edge_twice != 2 * (size - 1):
            continue
        # Seven edges plus connected implies tree.
        outside = ((1 << n) - 1) ^ mask
        if connected_after(adj, outside):
            return subset
    return None


def hamiltonian_path(adj):
    n = len(adj)
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def dfs(mask, last):
        if mask == full:
            return (last,)
        choices = adj[last] & ~mask
        ordered = []
        while choices:
            bit = choices & -choices
            choices -= bit
            v = bit.bit_length() - 1
            ordered.append(((adj[v] & ~mask).bit_count(), v))
        for _, v in sorted(ordered):
            tail = dfs(mask | (1 << v), v)
            if tail is not None:
                return (last,) + tail
        return None

    for start in range(n):
        result = dfs(1 << start, start)
        if result is not None:
            return result, dfs.cache_info().currsize
    return None, dfs.cache_info().currsize


def main():
    start = time.perf_counter()
    source = json.loads(Path("cycle293_k5_realizability_results.json").read_text())
    rows = []
    for row in source["rows"]:
        if not row["feasible"]:
            continue
        profile = tuple(row["profile"])
        selected = tuple(tuple(e) for e in row["selected_edges"])
        ext, edges, adj = graph(profile, selected)
        # Full triangle audit.
        assert all(not ((adj[u] >> v & 1) and (adj[u] >> w & 1) and (adj[v] >> w & 1))
                   for u, v, w in it.combinations(range(len(adj)), 3))
        boundary_checks(profile, selected)
        cut = minimum_cut(adj)
        assert len(cut) >= 5
        hp, states = hamiltonian_path(adj)
        if hp is not None:
            assert len(hp) == len(adj) and len(set(hp)) == len(adj)
            assert all((adj[u] >> v) & 1 for u, v in zip(hp, hp[1:]))
        tree8 = induced_tree_of_size(adj, 8)
        exact_tree_number = None
        exact_tree_witness = None
        if tree8 is None:
            for size in range(7, 0, -1):
                witness = induced_tree_of_size(adj, size)
                if witness is not None:
                    exact_tree_number = size
                    exact_tree_witness = witness
                    break
        rows.append({
            "profile": profile,
            "order": len(adj),
            "edge_count": len(edges),
            "minimum_cut_size": len(cut),
            "minimum_cut": cut,
            "hamiltonian_path": hp,
            "hamiltonian_states": states,
            "induced_eight_tree": tree8,
            "exact_tree_number_if_below_eight": exact_tree_number,
            "exact_tree_witness": exact_tree_witness,
        })
    result = {
        "claim_id": source["claim_id"],
        "positive_witnesses_checked": len(rows),
        "positive_witnesses_total": source["witness_classes"],
        "exact_connectivity_five": sum(x["minimum_cut_size"] == 5 for x in rows),
        "hamiltonian_path_witnesses": sum(x["hamiltonian_path"] is not None for x in rows),
        "induced_eight_tree_witnesses": sum(x["induced_eight_tree"] is not None for x in rows),
        "exact_tree_number_seven": sum(x["exact_tree_number_if_below_eight"] == 7 for x in rows),
        "elapsed_seconds": time.perf_counter() - start,
        "rows": rows,
    }
    Path("cycle293_independent_results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
