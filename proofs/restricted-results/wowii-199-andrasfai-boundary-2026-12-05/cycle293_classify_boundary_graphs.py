#!/usr/bin/env python3
"""Exact isomorphism classification of the five full-premise Cycle 293 graphs."""

from __future__ import annotations

import collections
import json
from pathlib import Path

from cycle293_independent_checker import graph


def distances(adj, root):
    dist = [-1] * len(adj)
    dist[root] = 0
    frontier = [root]
    for u in frontier:
        bits = adj[u]
        while bits:
            bit = bits & -bits
            bits -= bit
            v = bit.bit_length() - 1
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                frontier.append(v)
    return tuple(sorted(collections.Counter(dist).items()))


def invariant(adj, v):
    common = sorted((adj[v] & adj[u]).bit_count() for u in range(len(adj)) if u != v)
    return ((adj[v]).bit_count(), distances(adj, v), tuple(common))


def isomorphic(a, b):
    if len(a) != len(b):
        return None
    ia = [invariant(a, v) for v in range(len(a))]
    ib = [invariant(b, v) for v in range(len(b))]
    if sorted(ia) != sorted(ib):
        return None
    mapping = {}
    used = set()

    def rec():
        if len(mapping) == len(a):
            return dict(mapping)
        unmapped = [u for u in range(len(a)) if u not in mapping]
        u = max(unmapped, key=lambda x: (sum((a[x] >> q) & 1 for q in mapping), ia[x]))
        for v in range(len(b)):
            if v in used or ib[v] != ia[u]:
                continue
            if any(((a[u] >> x) & 1) != ((b[v] >> y) & 1) for x, y in mapping.items()):
                continue
            mapping[u] = v
            used.add(v)
            result = rec()
            if result is not None:
                return result
            used.remove(v)
            del mapping[u]
        return None

    return rec()


def graph6(adj):
    n = len(adj)
    assert n <= 62
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6:
        bits.append(0)
    return chr(n + 63) + "".join(chr(63 + sum(bits[k + i] << (5 - i) for i in range(6))) for k in range(0, len(bits), 6))


def main():
    src = json.loads(Path("cycle293_k5_realizability_results.json").read_text())
    audited = json.loads(Path("cycle293_independent_results.json").read_text())
    keep = {tuple(r["profile"]) for r in audited["rows"] if r["exact_tree_number_if_below_eight"] == 7}
    rows = []
    adjs = []
    for row in src["rows"]:
        p = tuple(row["profile"])
        if p not in keep:
            continue
        _, _, adj = graph(p, tuple(tuple(e) for e in row["selected_edges"]))
        adjs.append(adj)
        rows.append({"profile": p, "graph6": graph6(adj), "degree_sequence": sorted(x.bit_count() for x in adj)})
    classes = []
    mappings = []
    for i, adj in enumerate(adjs):
        for ci, rep in enumerate(classes):
            iso = isomorphic(adj, adjs[rep])
            if iso is not None:
                mappings.append({"graph": i, "class": ci, "representative": rep, "mapping": iso})
                break
        else:
            classes.append(i)
            mappings.append({"graph": i, "class": len(classes) - 1, "representative": i, "mapping": {j: j for j in range(len(adj))}})
    # Directly replay every returned isomorphism.
    for item in mappings:
        a, b = adjs[item["graph"]], adjs[item["representative"]]
        m = {int(k): v for k, v in item["mapping"].items()}
        assert len(set(m.values())) == len(a)
        assert all(((a[u] >> v) & 1) == ((b[m[u]] >> m[v]) & 1) for u in range(len(a)) for v in range(len(a)))
    out = {"graphs": len(adjs), "isomorphism_classes": len(classes), "rows": rows, "mappings": mappings}
    Path("cycle293_classification_results.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"graphs": len(adjs), "isomorphism_classes": len(classes), "graph6": [r["graph6"] for r in rows]}, indent=2))


if __name__ == "__main__":
    main()
