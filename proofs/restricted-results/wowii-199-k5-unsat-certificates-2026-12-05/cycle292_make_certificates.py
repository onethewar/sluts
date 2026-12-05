#!/usr/bin/env python3
"""Emit exact exhaustive-cover UNSAT certificates for four WOW-II-199 profiles."""

from __future__ import annotations

import hashlib
import json
import time
from functools import lru_cache
from pathlib import Path

from cycle290_global_boundary import build
from cycle291_verify import EXPECTED_REJECTED


def make_one(profile: tuple[int, ...]) -> dict:
    vertices, edges, hits, triangles, possible = build(profile)
    assert possible
    nodes: dict[int, dict] = {}

    @lru_cache(maxsize=None)
    def prove(chosen: int) -> bool:
        bad = next((i for i, t in enumerate(triangles) if (chosen & t) == t), None)
        if bad is not None:
            nodes[chosen] = {"k": "triangle", "i": bad}
            return True
        pending = [(i, m) for i, m in enumerate(hits) if not chosen & m]
        if not pending:
            return False
        best = None
        for hi, mask in pending:
            safe = 0
            bits = mask
            while bits:
                bit = bits & -bits
                bits -= bit
                trial = chosen | bit
                if not any((trial & t) == t for t in triangles):
                    safe |= bit
            candidate = (safe.bit_count(), hi, safe)
            if best is None or candidate < best:
                best = candidate
        assert best is not None
        _, hi, safe = best
        if safe == 0:
            nodes[chosen] = {"k": "blocked", "h": hi}
            return True
        children = []
        bits = safe
        while bits:
            bit = bits & -bits
            bits -= bit
            child = chosen | bit
            if not prove(child):
                return False
            children.append(child)
        nodes[chosen] = {"k": "branch", "h": hi, "c": children}
        return True

    assert prove(0)
    ordered = []
    for chosen in sorted(nodes):
        row = {"s": format(chosen, "x"), **nodes[chosen]}
        if "c" in row:
            row["c"] = [format(x, "x") for x in row["c"]]
        ordered.append(row)
    return {
        "profile": list(profile),
        "vertex_count": len(vertices),
        "edge_count": len(edges),
        "hit_count": len(hits),
        "triangle_count": len(triangles),
        "root": "0",
        "node_count": len(ordered),
        "nodes": ordered,
    }


def main() -> None:
    start = time.perf_counter()
    certs = [make_one(p) for p in sorted(EXPECTED_REJECTED)]
    payload = {
        "claim_id": "RMEO-WOW199-K5-EXHAUSTIVE-COVER-CERT-20261205-01",
        "scope": "four shared first-layer edge-completion instances only",
        "format": "exhaustive hitting-set cover DAG; every leaf is triangle-forbidden or has a boundary obligation with no triangle-safe edge",
        "certificates": certs,
    }
    raw = (json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n").encode()
    Path("cycle292_unsat_certificates.json").write_bytes(raw)
    summary = {
        "claim_id": payload["claim_id"],
        "profiles": len(certs),
        "nodes": [x["node_count"] for x in certs],
        "total_nodes": sum(x["node_count"] for x in certs),
        "certificate_bytes": len(raw),
        "certificate_sha256": hashlib.sha256(raw).hexdigest(),
        "generation_seconds": time.perf_counter() - start,
    }
    Path("cycle292_generation_results.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
