#!/usr/bin/env python3
"""Mutation tests: the independent checker must reject corrupted certificates."""

from __future__ import annotations

import copy
import json
import time
from pathlib import Path

from cycle292_check_certificates import check_one


def rejected(cert) -> bool:
    try:
        check_one(cert)
    except (AssertionError, KeyError, IndexError):
        return True
    return False


def main():
    start = time.perf_counter()
    payload = json.loads(Path("cycle292_unsat_certificates.json").read_text())
    tests = 0
    for original in payload["certificates"]:
        # 1. Delete the first root child: coverage must fail.
        cert = copy.deepcopy(original)
        root = next(x for x in cert["nodes"] if x["s"] == cert["root"])
        assert root["k"] == "branch" and len(root["c"]) > 0
        root["c"].pop()
        assert rejected(cert)
        tests += 1

        # 2. Redirect a root child to the root: exact successor semantics must fail.
        cert = copy.deepcopy(original)
        root = next(x for x in cert["nodes"] if x["s"] == cert["root"])
        root["c"][0] = cert["root"]
        assert rejected(cert)
        tests += 1

        # 3. Turn a blocked leaf into an empty branch: the checker must not accept
        # vacuous branching as a proof step.
        cert = copy.deepcopy(original)
        leaf = next(x for x in cert["nodes"] if x["k"] == "blocked")
        leaf["k"] = "branch"
        leaf["c"] = []
        assert rejected(cert)
        tests += 1

    result = {
        "adversarial_mutations_rejected": tests,
        "adversarial_mutations_total": 12,
        "profiles": 4,
        "elapsed_seconds": time.perf_counter() - start,
        "status": "all deliberate corruptions rejected",
    }
    Path("cycle292_adversarial_results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
