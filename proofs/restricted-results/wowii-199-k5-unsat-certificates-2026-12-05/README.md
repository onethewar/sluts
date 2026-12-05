# WOW II 199 connectivity-five first-layer UNSAT certificates

Recorded 2026-12-05 UTC (2026-12-04 America/New_York).

## Source problem

Written on the Wall II Conjecture 199 asks whether every finite simple connected graph `G` with more than one vertex and

`tree(G) - 2 <= kappa(G)`

has a Hamiltonian path. Here `tree(G)` is the maximum order of an induced tree and `kappa(G)` is vertex connectivity. The maintained University of Houston-Downtown list marked the conjecture open when checked on 2026-12-05.

This package does **not** prove that conjecture.

## Scoped theorem certified here

In the recovered triangle-free, nonbipartite, connectivity-five reduction, a fixed induced five-cycle has first-layer attachment profile

`(a_0,...,a_4,b_0,...,b_4)`.

Allowed first-layer edges join only vertices with disjoint neighborhoods on the five-cycle. For each deleted cycle vertex, every four vertices in the resulting typed boundary must contain a selected edge. This is the first-layer form of the necessary condition that the boundary have independence number at most three.

The following four dihedral profile representatives admit no **single shared** triangle-free first-layer edge set satisfying all five boundary conditions:

```text
(0,0,0,2,2, 1,3,1,1,1)
(1,1,1,1,1, 1,1,1,2,2)
(1,1,1,1,1, 1,1,2,1,2)
(1,1,1,2,2, 1,2,1,1,1)
```

They represent 20 of the 501 labeled profiles in the recovered register. Sixty of 64 dihedral classes survive this test.

## Proof certificate

For a partial selected-edge set `S`, a certificate node is one of:

- `blocked`: an unmet boundary four-set has no edge that can be added without completing a triangle;
- `branch`: an unmet boundary four-set is chosen and the certificate contains a child for every triangle-safe edge in that four-set.

At a branch, every possible completion must select at least one edge of the unmet four-set. Triangle-unsafe edges cannot occur in a valid completion. The children therefore exhaust every valid completion. Each child strictly adds an edge, so induction on the finite remaining edge set proves that a checked root certificate has no valid completion.

The four certificates contain 85,047 nodes in total. The uncompressed canonical JSON is 5,209,492 bytes with SHA-256 `cfe35955cd278cfe70d554db4002872935eb28a07d25bb3a4b535162b1c4c8dd`. It is stored as numbered transport parts so each repository object remains small; `reassemble_certificate.py` checks the reconstructed byte length and digest.

`cycle292_check_certificates.py` independently reconstructs the allowed edges, every boundary obligation and every triangle from the profile before replaying all proof nodes. It accepted 4/4 certificates and 85,047/85,047 nodes in a local 1.99-second run. `cycle292_adversarial_check.py` made 12 deliberate coverage or leaf corruptions; the checker rejected 12/12.

## Reproduction

Requires Python 3.12 or later for the published measurements; the scripts use only the standard library plus the two frozen Cycle 290/291 semantic modules included here.

```bash
python reassemble_certificate.py
python cycle292_check_certificates.py
python cycle292_adversarial_check.py
```

To regenerate the proof object:

```bash
python cycle292_make_certificates.py
python cycle292_check_certificates.py
```

The recorded local generation took 38.33 seconds. Lifecycle cost excludes the earlier derivation, implementation time, maintenance and independent external review. Paid external cost was zero.

## Prior art and limits

Ramsey theory, hitting-set search, branch-and-bound proof trees, SAT certificates and MILP are established methods. A bounded search found the official open statement and Lean transcription but no source for this exact first-layer shared-witness exclusion. That is not a novelty proof. This package has no Lean kernel check and no independent external replication.

The certificates prove only four finite first-layer incompatibilities. They do not establish graph realizability for any survivor, vertex connectivity five, the full induced-tree bound, a Hamiltonian path, or the original conjecture.

Provenance: BUGZ supplied the founding research direction and target prioritization; ChatGPT assisted with formalization, implementation and reporting. The WOW II statement and established mathematical methods retain their independent provenance.
