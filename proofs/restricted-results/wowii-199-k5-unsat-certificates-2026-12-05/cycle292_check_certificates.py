#!/usr/bin/env python3
"""Independent replay checker for cycle292 exhaustive-cover certificates."""

from __future__ import annotations

import hashlib
import itertools as it
import json
import time
from pathlib import Path


def semantics(profile):
    a, b = profile[:5], profile[5:]
    vertices = []
    for i in range(5):
        vertices += [("a", i, frozenset(((i - 1) % 5, (i + 1) % 5)))] * a[i]
        vertices += [("b", i, frozenset((i,)))] * b[i]
    edges = tuple((u, v) for u, v in it.combinations(range(len(vertices)), 2)
                  if vertices[u][2].isdisjoint(vertices[v][2]))
    index = {e: i for i, e in enumerate(edges)}
    hits = set()
    for removed in range(5):
        boundary = [j for j, (kind, i, _) in enumerate(vertices)
                    if (kind == "b" and i != removed)
                    or (kind == "a" and i in ((removed - 1) % 5, (removed + 1) % 5))]
        for quad in it.combinations(boundary, 4):
            mask = sum(1 << index[e] for e in it.combinations(quad, 2) if e in index)
            assert mask
            hits.add(mask)
    triangles = []
    for tri in it.combinations(range(len(vertices)), 3):
        es = [index[e] for e in it.combinations(tri, 2) if e in index]
        if len(es) == 3:
            triangles.append(sum(1 << x for x in es))
    return edges, tuple(hits), tuple(triangles)


def check_one(cert):
    edges, hits, triangles = semantics(cert["profile"])
    assert [len(edges), len(hits), len(triangles)] == [cert["edge_count"], cert["hit_count"], cert["triangle_count"]]
    nodes = {int(x["s"], 16): x for x in cert["nodes"]}
    assert len(nodes) == cert["node_count"]
    seen = set()

    def walk(chosen):
        if chosen in seen:
            return
        seen.add(chosen)
        row = nodes[chosen]
        kind = row["k"]
        if kind == "triangle":
            assert (chosen & triangles[row["i"]]) == triangles[row["i"]]
            return
        assert not any((chosen & t) == t for t in triangles)
        hi = row["h"]
        assert not chosen & hits[hi]
        safe = []
        bits = hits[hi]
        while bits:
            bit = bits & -bits
            bits -= bit
            if not any(((chosen | bit) & t) == t for t in triangles):
                safe.append(chosen | bit)
        if kind == "blocked":
            assert not safe
            return
        assert kind == "branch"
        assert safe
        children = [int(x, 16) for x in row["c"]]
        assert children == safe
        for child in children:
            assert child in nodes
            walk(child)

    walk(int(cert["root"], 16))
    assert len(seen) == len(nodes)
    return len(seen)


def main():
    start = time.perf_counter()
    raw = Path("cycle292_unsat_certificates.json").read_bytes()
    payload = json.loads(raw)
    counts = [check_one(c) for c in payload["certificates"]]
    result = {
        "claim_id": payload["claim_id"],
        "certificates_checked": len(counts),
        "certificates_total": 4,
        "nodes_checked": counts,
        "total_nodes_checked": sum(counts),
        "certificate_sha256": hashlib.sha256(raw).hexdigest(),
        "elapsed_seconds": time.perf_counter() - start,
        "status": "all exhaustive-cover certificates accepted",
    }
    Path("cycle292_checker_results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
