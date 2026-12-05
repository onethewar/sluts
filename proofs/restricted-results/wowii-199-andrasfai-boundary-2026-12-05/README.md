# WOW II 199: an exact connectivity-five boundary certificate

Created and executed: 2026-12-05 (America/New_York)  
Founding research direction: BUGZ; executable analysis with AI assistance.

## Result

Let

\[
G=\operatorname{Cay}(\mathbb Z/14\mathbb Z,\{1,4,7,10,13\})=C_{14}(1,4,7).
\]

An exhaustive finite certificate establishes:

- `|V(G)| = 14`, `|E(G)| = 35`, and every vertex has degree 5;
- `G` is triangle-free;
- the vertex connectivity is exactly `kappa(G)=5`;
- the largest induced tree has exactly 7 vertices, so `tree(G)-2=5`;
- `0,1,...,13,0` is a Hamiltonian cycle;
- the 98 oriented induced five-cycles yield exactly five dihedral first-layer profile classes.

Thus this established Andrásfai graph lies exactly on the `tree(G)-2 = kappa(G) = 5` boundary of WOW II problem 199 and satisfies the conjectured Hamiltonian-path conclusion. The five exact-premise profile witnesses found in the preceding search are all isomorphic to this one graph.

This is a **restricted computational result**, not a proof of WOW II 199. The graph `C14(1,4,7)` is known prior art (the fifth Andrásfai graph, also studied as a Chvátal-Erdős graph). The exact induced-tree count and its connection to the five WOW-II boundary profiles were not located in the bounded literature search; originality remains unverified.

## Exact verification

`cycle293_circulant_certificate.py` independently checks:

- all 1,471 vertex deletions of size at most four remain connected;
- deleting the five neighbors of vertex 0 disconnects the graph;
- all 16,383 nonempty induced vertex sets, giving tree number 7 and 126 maximum induced trees;
- the displayed Hamiltonian cycle;
- every induced five-cycle and its first-layer profile.

Run:

```bash
python3 cycle293_circulant_certificate.py
sha256sum cycle293_circulant_results.json
```

Expected result SHA-256:

```text
f92f42634e51e013518b927873c46880c97f4ca665ba778a8eba8ebaea047fe1
```

The broader search requires Python 3, NumPy, and SciPy. It used a binary MILP with lazy vertex-connectivity cuts on all 60 surviving connectivity-five first-layer profiles. It found 45 exact-connectivity truncated witnesses; an independent checker found Hamiltonian paths in 45/45, induced 8-vertex trees in 40/45, and exact tree number 7 in 5/45. Exact isomorphism replay reduced the final five to one class.

## Scope and limitations

- The 15 MILP-infeasible *truncated* first-layer models do not eliminate the corresponding original profiles; vertices beyond the first layer may restore connectivity.
- The computation proves properties of finite graphs represented in the files. It does not establish that the first-layer model covers every graph satisfying the original conjecture.
- No Lean, Coq, or Isabelle kernel checked this package.
- No independent external replication or peer review has occurred.
- No claim of solution, prize eligibility, or mathematical priority is made.

## Files

- `cycle293_circulant_certificate.py` and `cycle293_circulant_results.json`: compact exact certificate.
- `cycle293_k5_realizability.py` and results: 60-profile lazy-cut MILP search.
- `cycle293_independent_checker.py` and results: independent graph-property audit.
- `cycle293_classify_boundary_graphs.py` and results: exact graph-isomorphism replay.
- `cycle290_boundary_ramsey.py`, `cycle290_global_boundary.py`, `cycle291_verify.py`, and `profiles5.json`: frozen semantic dependencies.
- `SHA256SUMS`: byte-level package manifest.

## Remaining decisive obligation

Derive a human-checkable structural classification showing whether every connectivity-five graph with maximum induced-tree order at most seven reduces to this Andrásfai boundary graph or to another finite family, without assuming that all vertices lie in the first layer of a chosen induced five-cycle.

