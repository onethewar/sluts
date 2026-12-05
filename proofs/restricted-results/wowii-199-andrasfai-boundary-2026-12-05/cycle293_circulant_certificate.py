#!/usr/bin/env python3
"""Exact finite certificate for the boundary circulant Cay(Z14,{±1,±4,7})."""

from __future__ import annotations

import hashlib
import itertools as it
import json
import time
from collections import Counter
from pathlib import Path


N = 14
STEPS = {1, 4, 7, 10, 13}


def adj_masks():
    return [sum(1 << ((u + d) % N) for d in STEPS) for u in range(N)]


def connected(adj, vertices):
    if not vertices:
        return True
    seen = vertices & -vertices
    frontier = seen
    while frontier:
        bit = frontier & -frontier
        frontier -= bit
        u = bit.bit_length() - 1
        new = adj[u] & vertices & ~seen
        seen |= new
        frontier |= new
    return seen == vertices


def is_tree(adj, mask):
    vertices = [v for v in range(N) if mask >> v & 1]
    if not vertices:
        return False
    edges = sum((adj[v] & mask).bit_count() for v in vertices) // 2
    return edges == len(vertices) - 1 and connected(adj, mask)


def canonical_profile(profile):
    a, b = profile[:5], profile[5:]
    return min(
        tuple(a[(sign * i + shift) % 5] for i in range(5))
        + tuple(b[(sign * i + shift) % 5] for i in range(5))
        for shift in range(5) for sign in (-1, 1)
    )


def induced_c5_profiles(adj):
    cycles = []
    profiles = set()
    for cyc in it.permutations(range(N), 5):
        if cyc[0] != min(cyc) or cyc[1] > cyc[-1]:
            continue
        if not all(adj[cyc[i]] >> cyc[(i + 1) % 5] & 1 for i in range(5)):
            continue
        if any(adj[cyc[i]] >> cyc[j] & 1 for i in range(5) for j in range(i + 1, 5) if j - i not in (1, 4)):
            continue
        cycles.append(cyc)
        a, b = [0] * 5, [0] * 5
        for v in set(range(N)) - set(cyc):
            neighbors = {i for i, x in enumerate(cyc) if adj[v] >> x & 1}
            if len(neighbors) == 1:
                b[next(iter(neighbors))] += 1
            else:
                assert len(neighbors) == 2
                center = next(i for i in range(5) if neighbors == {(i - 1) % 5, (i + 1) % 5})
                a[center] += 1
        profiles.add(canonical_profile(tuple(a + b)))
    return cycles, sorted(profiles)


def main():
    start = time.perf_counter()
    adj = adj_masks()
    assert all(x.bit_count() == 5 for x in adj)
    assert all(not ((adj[u] >> v & 1) and (adj[u] >> w & 1) and (adj[v] >> w & 1))
               for u, v, w in it.combinations(range(N), 3))

    cut_checks = 0
    full = (1 << N) - 1
    for r in range(5):
        for cut in it.combinations(range(N), r):
            cut_checks += 1
            assert connected(adj, full ^ sum(1 << x for x in cut))
    neighbor_cut = tuple(sorted(v for v in range(N) if adj[0] >> v & 1))
    assert len(neighbor_cut) == 5
    assert not connected(adj, full ^ sum(1 << x for x in neighbor_cut))

    tree_counts = Counter()
    tree_examples = {}
    for mask in range(1, 1 << N):
        if is_tree(adj, mask):
            size = mask.bit_count()
            tree_counts[size] += 1
            tree_examples.setdefault(size, tuple(v for v in range(N) if mask >> v & 1))
    tree_number = max(tree_counts)
    assert tree_number == 7

    hamiltonian_cycle = tuple(range(N)) + (0,)
    assert all(adj[u] >> v & 1 for u, v in zip(hamiltonian_cycle, hamiltonian_cycle[1:]))

    cycles, profiles = induced_c5_profiles(adj)
    assert len(cycles) == 98 and len(profiles) == 5
    result = {
        "claim_id": "RMEO-WOW199-CIRCULANT-BOUNDARY-20261205-01",
        "definition": "Cayley graph on Z/14Z with step set {1,4,7,10,13}",
        "order": N,
        "edges": sum(x.bit_count() for x in adj) // 2,
        "degree": 5,
        "triangle_free": True,
        "vertex_cut_checks_passed": cut_checks,
        "vertex_connectivity": 5,
        "minimum_cut_witness": neighbor_cut,
        "induced_subsets_checked": (1 << N) - 1,
        "tree_number": tree_number,
        "maximum_induced_tree_count": tree_counts[tree_number],
        "maximum_induced_tree_witness": tree_examples[tree_number],
        "hamiltonian_cycle": hamiltonian_cycle,
        "oriented_induced_c5_cycles": len(cycles),
        "dihedral_first_layer_profiles": profiles,
        "profile_count": len(profiles),
    }
    raw = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    Path("cycle293_circulant_results.json").write_bytes(raw)
    print(json.dumps({
        **result,
        "elapsed_seconds": time.perf_counter() - start,
        "results_sha256": hashlib.sha256(raw).hexdigest(),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
