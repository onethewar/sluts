#!/usr/bin/env python3
"""Clean replay for the WOW-II-199 connectivity-five boundary obstruction."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from cycle290_boundary_ramsey import canonical, profiles
from cycle290_global_boundary import solve_hitting, solve_milp, verify


EXPECTED_REJECTED = {
    (0, 0, 0, 2, 2, 1, 3, 1, 1, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 2, 2),
    (1, 1, 1, 1, 1, 1, 1, 2, 1, 2),
    (1, 1, 1, 2, 2, 1, 2, 1, 1, 1),
}


def main() -> None:
    start = time.perf_counter()
    ps = profiles()
    reps = sorted({canonical(p) for p in ps})
    assert len(ps) == 501
    assert len(reps) == 64

    recovered = json.loads(Path("recovered/cycle7/profiles5.json").read_text())
    assert set(reps) == {tuple(x) for x in recovered["representatives"]}

    rejected = set()
    positive_witnesses = 0
    solver_agreements = 0
    exact_calls = 0
    for p in reps:
        hit_ok, hit_witness, calls = solve_hitting(p)
        milp_ok, milp_witness = solve_milp(p)
        exact_calls += calls
        assert hit_ok == milp_ok
        solver_agreements += 1
        if hit_ok:
            verify(p, hit_witness)
            verify(p, milp_witness)
            positive_witnesses += 2
        else:
            rejected.add(p)
    assert rejected == EXPECTED_REJECTED

    rejected_labeled = {p for p in ps if canonical(p) in rejected}
    assert len(rejected_labeled) == 20
    output = {
        "claim_id": "RMEO-WOW199-K5-GLOBAL-BOUNDARY-20261204-01",
        "input_profiles": len(ps),
        "dihedral_classes": len(reps),
        "solver_agreements": solver_agreements,
        "solver_total": len(reps),
        "positive_witnesses_verified": positive_witnesses,
        "rejected_classes": len(rejected),
        "rejected_labeled_profiles": len(rejected_labeled),
        "surviving_classes": len(reps) - len(rejected),
        "exact_search_calls": exact_calls,
        "elapsed_seconds": time.perf_counter() - start,
        "rejected": sorted(rejected),
        "profile_register_sha256": hashlib.sha256(
            Path("recovered/cycle7/profiles5.json").read_bytes()
        ).hexdigest(),
        "status": "restricted computational elimination; not a proof of WOW II 199",
    }
    Path("cycle291_verify_results.json").write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
