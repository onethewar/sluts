# WOW II 199 — four connectivity-five boundary profiles eliminated

Recorded computation: 2026-12-04T16:56:06Z–2026-12-04T16:58:15Z  
Clean replay: 2026-12-05, 40.478971287 seconds

## Status

Restricted computer-assisted result. This is **not** a proof or disproof of Written on the Wall II Conjecture 199. Novelty, historical priority and independent acceptance are unverified.

## Original problem

WOW II Conjecture 199 asks whether every finite simple connected graph `G` with more than one vertex and

`tree(G) - 2 <= kappa(G)`

has a Hamiltonian path. Here `tree(G)` is the maximum order of an induced tree and `kappa(G)` is vertex connectivity.

Official source: https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html

## Restricted result

An inherited reduction of the triangle-free, nonbipartite, connectivity-five case produced 501 necessary labeled attachment profiles around an induced five-cycle, in 64 dihedral classes. For each deleted cycle vertex, the private boundary must have independence number at most three: four independent boundary vertices together with the remaining induced four-vertex path would form an induced tree of order eight, contradicting `tree(G) <= 7`.

If each of the five boundaries may choose its own edge completion, all 64 classes are feasible. If one shared first-layer edge set must satisfy all five boundaries simultaneously, the following four classes are infeasible:

```
(0,0,0,2,2, 1,3,1,1,1)
(1,1,1,1,1, 1,1,1,2,2)
(1,1,1,1,1, 1,1,2,1,2)
(1,1,1,2,2, 1,2,1,1,1)
```

Their dihedral orbits contain 20 of the 501 labeled profiles. Therefore this shared-witness condition eliminates 4/64 classes (6.25%) and 20/501 labeled profiles (3.992016%). The remaining 60 classes are not certified realizable and are not proved traceable.

## Verification

- Separate-boundary model: 956/956 unique boundary signatures agreed between exact hitting search and SciPy/HiGHS MILP; 0/64 classes eliminated.
- Global model: 64/64 classes agreed between the two solvers.
- Positive outputs: 120/120 witnesses replayed for allowed edges, triangle-freeness and every independent-four obligation.
- Clean replay: reconstructed 501 profiles and 64 classes, matched the frozen register, made 86,492 exact-search calls and reproduced the four rejected classes.
- Compact deletion-minimal UNSAT-core extraction exceeded a 120-second bounded attempt and was stopped. No formal UNSAT certificate is included.

The exact search is an independent algorithmic cross-check of the MILP verdict, but both implementations share the same mathematical model. No external reproduction or proof-assistant checking has occurred.

## Reproduce

Requirements: Python 3.12 and SciPy 1.17.

```bash
python cycle291_verify.py
```

Expected affirmative results:

- 501/501 profiles reconstructed in scope
- 64/64 dihedral classes tested
- 64/64 dual-solver agreement
- 120/120 positive witnesses replayed
- 4 rejected classes and 20 rejected labeled profiles

## Files

- `cycle290_boundary_ramsey.py` — profile generation and separate-boundary solvers.
- `cycle290_global_boundary.py` — global shared-edge solvers and witness checker.
- `cycle291_verify.py` — clean deterministic replay.
- `profiles5.json` — frozen inherited profile register.
- `cycle291_verify_results.json` — replay output.

## Limitations

Passing the shared-boundary test does not establish graph realizability, vertex connectivity five, outer-layer compatibility, the full induced-tree condition or a Hamiltonian path. Failing establishes only incompatibility with this necessary first-layer model. The official conjecture remains open.

## Provenance and attribution

Founding research direction and target prioritization: BUGZ. AI-assisted formalization, implementation and reporting: ChatGPT. Original WOW II conjecture and catalogue: Ermelinda DeLaVina, University of Houston-Downtown. Ramsey theory, MILP and graph-theoretic definitions are established prior art.

No prize, patent, exclusive ownership, first-proof priority or external acceptance is claimed.
