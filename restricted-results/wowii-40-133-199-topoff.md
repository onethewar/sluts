# Partial results on WOWII 40, 133, and 199

The general conjectures remain open in this note. The proofs below give restricted cases and necessary conditions. Novelty and independent review have not been established.

## 40 — Connected graphs with at most one cycle

Let f be the largest induced forest order, b the largest induced bipartite order, and p the minimum number of disjoint ordinary paths covering the vertices.

**Proposition.** If G is a connected simple graph of order n ≥ 2 with at most one cycle, then 2f ≥ p+b+1.

**Proof.** For a tree, f=b=n and p≤n−1: use one edge and singleton paths. For a unicyclic graph, deleting one cycle vertex gives f≥n−1, and b≤n. If n≥4, choose three consecutive vertices on its cycle. If the cycle is longer than a triangle, those three form a path, and there exists another edge disjoint from them: use two consecutive remaining cycle vertices if the cycle has length at least five. For a four-cycle, instead use a Hamiltonian path on the cycle. For a triangle, choose an edge from the triangle to an outside vertex, which exists by connectedness, and extend across all three triangle vertices to obtain a four-vertex path. In each case there is a path cover with at most n−3 paths: a three-vertex path and a disjoint edge, or one four-vertex path, with all remaining vertices singleton. Hence p+b+1≤2n−2≤2f. For n=3 the unicyclic graph is K3, with f=b=2 and p=1, giving equality. ∎

## 133 — An exact diameter certificate

Let L be the largest induced path order, r the radius, D the diameter, and let ℓ(v) be the independence number of the graph induced by the open neighborhood of v. With no four-cycle (induced or otherwise), each neighborhood consists of disjoint edges and isolated vertices. Indeed, a two-edge path inside a neighborhood would complete a four-cycle with its center. Thus ℓ(v) is its degree minus the number of edges in its neighborhood. Each triangle contributes one neighborhood edge at each of its three vertices. If G has n vertices, m edges, and q triangles, the mean of ℓ is exactly (2m−3q)/n.

A diameter geodesic is induced and has D+1 vertices. Therefore, in the four-cycle-free case, the unfloored conjectured inequality follows whenever 2m−3q≤n(D+1−r). Any counterexample to that version must violate this test. This argument does not assume that any endpoint of a longest induced path has above-average local independence.

## 199 — Classification with no triangle or four-cycle

**Proposition.** Let G be a finite connected simple graph on at least two vertices with no triangle and no four-cycle. Let t be its largest induced tree order and k its vertex connectivity. Then t≤k+2 holds exactly for P2, P3, and C5. In particular all graphs in this class satisfying the hypothesis have a Hamiltonian path.

**Proof.** For every edge uv, the vertices u, v and all their other neighbors induce a tree on d(u)+d(v) vertices. A common neighbor or a same-side leaf edge creates a triangle, and a cross-side leaf edge creates a four-cycle. Therefore d(u)+d(v)≤k+2. Minimum degree is at least k, so k≤2. When k=1, every endpoint of an edge has degree at most two, so G is a path (a cycle has connectivity two). For a path, t=n, so n≤3. When k=2, every degree equals two and G is a cycle. Its largest induced tree has n−1 vertices, so n≤5. The short-cycle exclusions give n=5. Direct substitution verifies the three listed graphs. ∎

## Source

[Written on the Wall II, University of Houston–Downtown](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/).
