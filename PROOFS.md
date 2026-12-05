# Mathematical proofs and proof sketches

Each titled entry displays the archived argument and links to its source. The introduction to the consolidated record explains the evidence and review status. Entries may overlap.

Jump to [latest WOWII proofs](#latest-wowii-proofs), [graph theory](#graph-theory), [number theory](#number-theory), [Boolean functions and exact recovery](#boolean-functions-and-exact-recovery), [earlier proof sketches](#earlier-proof-sketches), or [additional theorem families](#additional-theorem-families).

[Consolidated record and executable certificates](proofs/BUGZ-all-proofs-review.txt)

## Latest WOWII proofs

### The induced-forest inequality for trees and unicyclic graphs

WOWII #40, restricted.

[Source record](restricted-results/wowii-40-133-199-topoff.md#L5).

Let f be the largest induced forest order, b the largest induced bipartite order, and p the minimum number of disjoint ordinary paths covering the vertices.

**Proposition.** If G is a connected simple graph of order n ≥ 2 with at most one cycle, then 2f ≥ p+b+1.

**Proof.** For a tree, f=b=n and p≤n−1: use one edge and singleton paths. For a unicyclic graph, deleting one cycle vertex gives f≥n−1, and b≤n. If n≥4, choose three consecutive vertices on its cycle. If the cycle is longer than a triangle, those three form a path, and there exists another edge disjoint from them: use two consecutive remaining cycle vertices if the cycle has length at least five. For a four-cycle, instead use a Hamiltonian path on the cycle. For a triangle, choose an edge from the triangle to an outside vertex, which exists by connectedness, and extend across all three triangle vertices to obtain a four-vertex path. In each case there is a path cover with at most n−3 paths: a three-vertex path and a disjoint edge, or one four-vertex path, with all remaining vertices singleton. Hence p+b+1≤2n−2≤2f. For n=3 the unicyclic graph is K3, with f=b=2 and p=1, giving equality. ∎

### A diameter test for longest induced paths in graphs without four-cycles

WOWII #133, restricted.

[Source record](restricted-results/wowii-40-133-199-topoff.md#L13).

Let L be the largest induced path order, r the radius, D the diameter, and let ℓ(v) be the independence number of the graph induced by the open neighborhood of v. With no four-cycle (induced or otherwise), each neighborhood consists of disjoint edges and isolated vertices. Indeed, a two-edge path inside a neighborhood would complete a four-cycle with its center. Thus ℓ(v) is its degree minus the number of edges in its neighborhood. Each triangle contributes one neighborhood edge at each of its three vertices. If G has n vertices, m edges, and q triangles, the mean of ℓ is exactly (2m−3q)/n.

A diameter geodesic is induced and has D+1 vertices. Therefore, in the four-cycle-free case, the unfloored conjectured inequality follows whenever 2m−3q≤n(D+1−r). Any counterexample to that version must violate this test. This argument does not assume that any endpoint of a longest induced path has above-average local independence.

### The only qualifying triangle- and four-cycle-free graphs are P₂, P₃, and C₅

WOWII #199, restricted.

[Source record](restricted-results/wowii-40-133-199-topoff.md#L19).

**Proposition.** Let G be a finite connected simple graph on at least two vertices with no triangle and no four-cycle. Let t be its largest induced tree order and k its vertex connectivity. Then t≤k+2 holds exactly for P2, P3, and C5. In particular all graphs in this class satisfying the hypothesis have a Hamiltonian path.

**Proof.** For every edge uv, the vertices u, v and all their other neighbors induce a tree on d(u)+d(v) vertices. A common neighbor or a same-side leaf edge creates a triangle, and a cross-side leaf edge creates a four-cycle. Therefore d(u)+d(v)≤k+2. Minimum degree is at least k, so k≤2. When k=1, every endpoint of an edge has degree at most two, so G is a path (a cycle has connectivity two). For a path, t=n, so n≤3. When k=2, every degree equals two and G is a cycle. Its largest induced tree has n−1 vertices, so n≤5. The short-cycle exclusions give n=5. Direct substitution verifies the three listed graphs. ∎

## Graph theory

### An induced-path and complement path-cover lower bound

WOWII #137 · nontrivial connected graphs.

[Source record](proofs/BUGZ-all-proofs-review.txt#L13).

```text
1. #137 (2005-07-12): L(G)p(H)>=4.
Lemma: connected P4-free graphs on >=2 vertices have disconnected complements. Induct: K2 immediate. Delete spanning-tree leaf v; by induction complement components A_i number >=2. If H connected, v has a G-nonneighbor in each A_i; since G connected, v also has a neighbor in some A_i. Along a complement path therein choose consecutive x,y with vx edge, vy nonedge. In another A_j choose z nonadjacent to v. Cross-component G edges xz,yz exist; v,x,z,y induce P4, contradiction.
Proof: L>=2; p(H)>=2 suffices. Otherwise H connected, so lemma gives L>=4. QED. K1 gives product 1, sole singleton-inclusive exception. Equality requires (L,p)=(2,2) or (4,1); L=2 forces complete G (shortest nonadjacent path contains P3), hence K2. Minimum by order: 1,4,6 for n=1,2,3 (inspect K3,P3); 4 for n>=4 via G=bar(P_n), connected with traceable complement and induced P4 but no P5 (bar(P5) has degree 3, impossible inside P_n). Classical lemma, priority unconfirmed.
```

### The induced-forest inequality under path-cover and connectivity bounds

WOWII #40 · restricted.

[Source record](proofs/BUGZ-all-proofs-review.txt#L17).

```text
2. #40: 2f>=p+b+1 (partial).
f>=a+1 by adjoining any vertex to maximum independent set; b<=2a. Thus p=1 suffices. Chvatal-Erdos gives p<=max(1,a-k): if a>k+1 join q=a-k-1 universal clique vertices, obtain spanning path (connectivity k+q, independence a), delete q vertices. Therefore counterexample requires a>=k+2 and b>=a+k+2. Complete multipartite: largest parts m>=l; b=m+l, f=m+1 (three parts yield triangle, two parts each >=2 yield C4); p=max(1,2m-n), by alternating largest part and others, or Chvatal-Erdos if balanced. Hence p<=m-l+1 and claim follows. General case open.
```

### Longest induced paths from radius and local independence

WOWII #133 · restricted.

[Source record](proofs/BUGZ-all-proofs-review.txt#L20).

```text
3. #133: L>=R+A^e (partial), A=mean_v independence(G[N(v)]), e=1 if no four-cycle (even with chords), 0 otherwise. Covers stronger unfloored formulation. L>=D+1 by geodesics, settling e=0 or D+1>=R+A. Trees: L=D+1, R=ceil(D/2), A=2(n-1)/n<2 (K2 immediate). Cycles: C3 immediate, C4 e=0, n>=5 L=n-1,R=floor(n/2),A=2. Triangle/C4-free n>=3: on longest induced path v1,...,vL, each outside neighbor of v1 meets some v_j (else extend), j>=4 (no triangle/C4); each j has at most one common neighbor with v1 (no C4). Thus d<=L-2, L>=max(D+1,d+2). Here A=average degree; settles whenever bound>=R+A, including regular radius<=2. General case open.
```

### Even-distance bounds that guarantee a Hamiltonian path

WOWII #189 · restricted, includes prior results.

[Source record](proofs/BUGZ-all-proofs-review.txt#L22).

```text
4. #189: max_v E(v)<=d2+1 implies traceability (partial); E counts even-distance vertices including self, d2 second-smallest degree with multiplicity. Diameter<=2: E(v)=n-deg(v), hence d+d2>=n-1. Add universal vertex; every nonadjacent pair degree sum>=n+1, so Ore gives Hamiltonian cycle; delete added vertex. Bipartite: E(v)=size of own part, so n<=2d2+2; traceability follows from Easwar–Johari Thm 4.2 and non-2-connected case of Thm B (https://arxiv.org/abs/2609.11719). Both classes covered by external work; general case open.
```

### Induced-tree bounds that guarantee a Hamiltonian path

WOWII #199 · restricted.

[Source record](proofs/BUGZ-all-proofs-review.txt#L24).

```text
5. #199: t<=k+2 implies traceability (partial). Assume hypothesis.
Separator S, s=|S|, c>=2 components outside: each component meets >=k vertices of S; each u in S meets <=k+1 components (induced star). Hence kc<=(k+1)s, c<=s+floor(s/k); s<2k implies c<=s+1.
Clique S: write B_u=components met by u, d_C=#vertices of S meeting C. For u!=v, induced double-star on uv with one leaf per component in symmetric difference gives |B_u XOR B_v|<=k. Sum: ks(s-1)/2>=sum_C d_C(s-d_C)>=k(sc-s(k+1)), since d_C>=k, sum d_C<=s(k+1). If c>=s+2 then s<=2k-3, contradicting s>=2k from prior bound. Thus all clique separators satisfy c<=s+1. This necessary path condition is not sufficient.
If maximum independent set lies in N(u), a+1<=t<=k+2, so Chvatal-Erdos applies. Covers universal-vertex, complete multipartite and cographs (lemma #1: complement disconnected, maximum independent set lies in one component, any other component sees all of it).
Triangle/C4-free: maximum degree<=k+1 by stars; k=1 implies path/cycle. For k>=2, induced double-star on any edge uv gives 2k<=deg(u)+deg(v)<=t<=k+2, forcing k=2 and all degrees 2.
Triangle-free k=2 even with C4: 2<=degree<=3, no induced P5. Shortest odd cycle if any is induced C5; outside adjacent vertex has one/two cycle neighbors. Delete one neighbor if two, a nonneighbor if one; remaining P4 plus vertex induces 5-tree, impossible. Thus G=C5 or bipartite. In same part, any pair shares neighbor (otherwise geodesic contains P5), and neighborhoods nested (otherwise two private neighbors plus shared neighbor induce P5). Maximal neighborhood covers other part, so each part size 2 or 3. Minimum degree 2 forces complete bipartite if one part size 2; for (3,3), bipartite degree-sum criterion Moon–Moser gives Hamiltonian cycle (4>3). General case open.
```

## Number theory

### Every integer with at most two prime factors counted without multiplicity appears in A256224

Restricted · full permutation open.

[Source record](proofs/BUGZ-all-proofs-review.txt#L32).

```text
6. A256224 (restricted): a1=1,a2=2,a3=3; choose least unused positive a_n with gcd(a_n,a_{n-2}) a prime power >1 and gcd(a_n,a_{n-1})=1. Exists: pq with p|a_{n-2}, fresh prime q. Injective, hence eventually above any bound. Infinitely many primes occur: otherwise fixed fresh q makes pq bounded by q times largest occurring prime, contradiction. Every prime p occurs infinitely often: otherwise choose p^i dividing no term, and q>p^i whose first occurrence n is after all p-multiples plus two steps (infinitely many primes). Replace q^j in a_n by p^i: both gcds unchanged, unused smaller candidate. Every p^k occurs: otherwise late p-multiple a_n makes p^k admissible at n+2, whose actual term exceeds p^k. Every p^r q^s (distinct primes, positive exponents) occurs: if missing m, choose late p-power after all terms <=m. Each subsequent term containing exactly one of p,q must be followed by a multiple of the other, else m admissible two steps later; adjacent coprimality excludes both. Infinite alternation contradicts arbitrarily late powers of a third prime. Thus all integers with <=2 distinct primes occur; full permutation open. https://oeis.org/A256224
```

### Density-zero exceptions to integer hits in rounded rational iteration

A365367 and A365368 · stated parameter range.

[Source record](proofs/BUGZ-all-proofs-review.txt#L34).

```text
7. A365367/A365368 (restricted): coprime a>b>=3, b odd; x0=n positive integer, x_{i+1}=(a/b)round(x_i). Put j_i=round(x_i), T(j)=floor((aj+(b-1)/2)/b). No ties; j_{i+1}=T(j_i); hit at i+1 iff b|j_i. T(j+bh)=T(j)+ah, hence starting n+h b^t shifts state i<=t by h a^i b^(t-i). Hit decisions through t depend only on n mod b^t. Each surviving residue has b lifts whose state t covers all residues mod b; exactly one hits next. Induct: (b-1)^t surviving classes. Never-hit upper density <=((b-1)/b)^t for all t, hence natural density zero. T(j)>=j, so every positive-step hit >n. Universal termination open. https://oeis.org/A365367 ; https://oeis.org/A365368
```

### A divisibility implication for Mersenne primes and Fermat-form exponents

A366029 · one direction.

[Source record](proofs/BUGZ-all-proofs-review.txt#L36).

```text
8. A366029 (one direction): k>1; M=2^k-1,E=M-1. Claim Mk^2 | ((k-1)^E-1) when M prime or k=2^(2^m)+1,m>=0. Since E even, (k-1)^E=(1-k)^E=1-kE mod k^2; k^2 divisibility iff k|E, which implies gcd(k,M)=1. M prime implies k prime; Fermat gives k|E and M|(k-1)^E-1. Otherwise k=2^s+1,s=2^m; 2^s=-1 mod k and 2s|2^s, so 2^(k-1)=1 mod k, hence k|E. Also (k-1)^E=2^(sE)=1 mod M since 2^k=1 mod M and k|sE. Converse open. https://oeis.org/A366029
```

### Necessary prime-support conditions for unitary perfect numbers

Erdős #1052 · restricted.

[Source record](proofs/BUGZ-all-proofs-review.txt#L38).

```text
9. Erdos 1052, fixed support (restricted): unitary perfect n=prod_{p in S}p^e satisfies prod(p^e+1)=2n. n=1 or one component impossible; all-odd >=2 components gives 4|2n contradiction, so 2 in S. Each p^e+1 has all prime factors in S. Bang-Zsigmondy on p^(2e)-1 for e>=2 supplies prime r of order 2e dividing p^e+1, except (p,e)=(2,3). Thus e<=max(3,floor((max S-1)/2)). Finite exact search for every fixed S, no cutoff on n. For primes<=47, enumerate 16383 supports (2 plus nonempty subsets of 14 odd primes); filter p^e+1 by support; test product equation. Certificate A (Part D) historically found only 6,60,90,87360 after 9710128 product tests. Classification conditional on correct execution; unrestricted problem open. https://www.erdosproblems.com/1052
```

### A finite-search certificate for excluding ten-component unitary perfect numbers

Erdős #1052 · computationally conditional.

[Source record](proofs/BUGZ-all-proofs-review.txt#L40).

```text
10. Erdos 1052, ten components (conditional computational exclusion). Order distinct-base prime powers q1<...<qk with prod(1+1/q)=2. At node R=A/B reduced remaining product, t remaining, last l. R<=1 impossible; t=1 forces q=B/(A-B), test prime power/order/base. Otherwise B divides product of remaining q, so every prime p|B mandatory with exponent>=v_p(B); used mandatory base impossible. Include base 2 if unused; otherwise 2^t|A (remaining q odd). More than t mandatory bases impossible. For lower bound x>=l+1, let m_p(x) least eligible p-power >=x with required exponent. With r mandatory bases every completion has R<=prod_p(1+1/m_p(x))*(1+1/x)^(t-r). RHS nonincreasing to 1: exact binary search bounds next q; enumerate mandatory powers if r=t, else all prime powers through bound; recurse R*q/(q+1). Induction on t ensures all solutions searched if guards pass. Certificate B (Part D): historically k=9 (prior art) 20404 nodes; k=10 561593 nodes, no solutions or guards. Conditional on correct guard-free execution, complete catalog through 3000000, correct SymPy factorization/primality below 2^64. No unrestricted resolution. https://arxiv.org/abs/2605.20475 ; https://www.fq.math.ca/Scanned/26-4/wall.pdf
```

## Boolean functions and exact recovery

### Exact query complexity for recovering missing values of low-degree Boolean functions

Affinely independent missing points.

[Source record](proofs/BUGZ-all-proofs-review.txt#L42).

```text
11. PARSE (complete under assumptions): f:F2^n->F2 degree<=d, n>=d+2,d>=0; t affinely independent missing points T, 1<=t<=d+2. Minimum distinct noiseless queries outside T, even adaptive exact, Q=2^(d+2)-2^(d+2-t)-t.
Lower: each successful transcript must span target evaluation rows of degree<=d monomials, else nullspace perturbation preserves answers but changes target. Thus t dual checks supported on queries+T, restricting to unit vectors on T. Dual of RM(d,n) is RM(n-d-1,n) by monomial orthogonality and dimensions. Nonzero degree<=r Boolean polynomial weight>=2^(n-r) (induct P=A+x_n B: B=0 doubles weight, else wt(A)+wt(A+B)>=wt(B), deg B<=r-1). Each nonzero check combination weighs >=2^(d+1); each union position counted 2^(t-1) times across 2^t-1 combinations. Union size>=2^(d+2)-2^(d+2-t); subtract t. Upper: embed T in (d+2)-flat; origin outside affine span makes target vectors independent (even dependence contradicts affine independence, odd puts origin in span). Extend to basis, targets unit vectors. Coordinate-i=1 hyperplane is (d+1)-flat containing only target i; XOR f=0 there. Query union minus T; union complement has 2^(d+2-t) points, giving Q. QED. No noisy/general learning claim. Reference: Wei, Generalized Hamming Weights (1991).
```

### Minimum linear factorization rank and fiber counts for quadratic Boolean maps

Stated assumptions.

[Source record](proofs/BUGZ-all-proofs-review.txt#L45).

```text
12. BEANSTALK (complete under assumptions): quadratic F:F2^n->F2^m; B(x,y)=F(x+y)+F(x)+F(y)+F(0), K={k:B(x,k)=0 for all x}, r=n-dim K, D(k)=F(k)+F(0), H=D(K), h=dim H. Minimum rank linear factorization F=G∘L is r+h. For complement U of K, #F^{-1}(b)=2^(n-r-h)*sum_{u in U}1[b+F(u) in H]. Proof: F(x+k)+F(x)=D(k)+B(x,k); period iff k in K and D(k)=0 (set x=0). D linear on K, period subspace P dimension n-r-h. Any ker L subset P, quotient by P attains rank bound. For x=u+k, F(x)=F(u)+D(k); each compatible u has |P| preimages, others zero. QED. No universal compression/P=NP claim. Reference: Carlet, Boolean Functions for Cryptography and Coding Theory (2021).
```

## Earlier proof sketches

### Exact recovery of a prescribed family of tasks

[Source record](proofs/BUGZ-all-proofs-review.txt#L50).

```text
1. Exact task-sufficient encoding.
For finite X and question family F, E admits an exact decoder for every f in F iff E(x)=E(y) always entails f(x)=f(y). Necessity: identical codes imply identical decoder output. Sufficiency: define a decoder on each used code as the common output on its fiber. This is a known factorization/sufficient-statistic result.
```

### Minimum encoding alphabet size and ternary code length

[Source record](proofs/BUGZ-all-proofs-review.txt#L53).

```text
2. Minimum code cardinality and ternary length.
Let m be the number of equivalence classes under identical F outcomes. Distinct classes cannot collide, hence >=m used codes. Encoding one code per class attains m. Over G with three glyphs, 3^n>=m, hence n>=ceil(log_3 m). No bound on construction cost follows.
```

### Additional distinctions required when the task family expands

[Source record](proofs/BUGZ-all-proofs-review.txt#L56).

```text
3. Task expansion and distinction debt.
If F subset F', any pair equivalent under F' was equivalent under F, but the converse can fail. Example parity on two bits merges 00 and 11, but a new first-bit query separates them. Previously sufficient memory need not survive a new task.
```

### Injectivity required for preserving every future task

[Source record](proofs/BUGZ-all-proofs-review.txt#L59).

```text
4. Universal unknown future task preservation cannot be lossless under noninjective encoding.
If all indicator questions 1_{x=a} are admissible, any distinct x,y are separated by one such question. Therefore any exact encoder for all possible questions is injective.
```

### Counting and indexing ternary words

[Source record](proofs/BUGZ-all-proofs-review.txt#L62).

```text
5. Raw ternary word count / exact indexing.
G^n contains 3^n words by multiplying 3 independent per-slot choices; base-three rank/unrank gives a bijection. This counts strings, not meanings or problem-solving powers.
```

### Classifying ternary strings up to simultaneous relabeling

[Source record](proofs/BUGZ-all-proofs-review.txt#L65).

```text
6. Simultaneous relabeling patterns for ternary strings.
For n>=1, number of S3-orbits is (3^n+3)/6. Burnside: identity fixes 3^n words; each of three transpositions fixes the one constant word on its unmoved label; 3-cycles fix none. For n=7, 365 structural patterns from 2,187 labeled words. Quotient is not label-preserving.
```

### Classifying unary functions on three states up to conjugacy

[Source record](proofs/BUGZ-all-proofs-review.txt#L68).

```text
7. Unary transformations on three states up to conjugacy.
There are 3^3=27 maps. Burnside: identity fixes 27; each of three transpositions fixes 3; each of two 3-cycles fixes 3. Therefore (27+9+6)/6=7 orbits, sizes 1,2,3,3,6,6,6. Independently enumerated.
```

### Recoverability does not determine a unique glyph assignment

[Source record](proofs/BUGZ-all-proofs-review.txt#L71).

```text
8. G^n glyph identity is not logically forced by recoverability.
Any bijection from a finite state set into another alphabet with a matching decoder transports all finite transformations. Binary, ternary, and quaternary encodings can all preserve the same abstract operations. A preferred symbolic vocabulary may remain useful; literal glyph necessity does not follow.
```

### A counterexample to dropping grouping

[Source record](proofs/BUGZ-all-proofs-review.txt#L74).

```text
9. Grouping cannot always be dropped.
In synthetic ternary algebra a*b=(a+2b) mod 3, ((0*1)*2)=0 but (0*(1*2))=1. Both have the same flat input word. Therefore bracket structure can carry consequential distinctions. Not a measured CK/PT/HUS law.
```

### Additional witnesses for identity across registers

[Source record](proofs/BUGZ-all-proofs-review.txt#L77).

```text
10. Cross-register identity needs extra witnesses.
Two worlds with identical source tuple W=(-1,1,0) but target effect a=0 versus a=1 cannot be mapped correctly by a deterministic function of W alone. Under a restricted 18-world test with a=>e, naive effort=effect fails six times. This is ordinary non-identifiability/factorization.
```

### Distinguishing missing observations from insufficient expressivity

[Source record](proofs/BUGZ-all-proofs-review.txt#L80).

```text
11. Missing observation versus missing expressivity.
If target is x0 XOR x4 and only x0 is observed, identical observed inputs can require different outputs; no computation-only repair ensures correctness. If x0 and x1 are observed but target is x0 AND x1, a GF(2)-affine model cannot represent the four-row truth table; adding interaction x0*x1 resolves that *specified grammar gap*. Synthetic cases, not a frontier-model gain.
```

### Merging exact boundary states in CNF satisfiability

[Source record](proofs/BUGZ-all-proofs-review.txt#L83).

```text
12. Exact boundary-seam states for CNF SAT can be merged.
Given a CNF and variable cut, for each viable prefix retain whether each crossing clause has already been satisfied. If two prefixes have identical status bits, then every crossing clause has the same truth under every fixed suffix; past clauses are already true and future-only clauses depend only on the suffix. Thus whole-formula truth agrees for every suffix. Leads to an O(poly(L)*2^w) algorithm where w=max crossing-clause count. No bound w=O(log L) for all inputs.
```

### Reducing satisfiability to 2-SAT with a structural backdoor

[Source record](proofs/BUGZ-all-proofs-review.txt#L86).

```text
13. Structural backdoor reduction to 2-SAT.
For 3-CNF, if S hits every 3-literal clause, assigning all variables in S leaves 2-CNF, solvable in polynomial time. Enumerate 2^|S| assignments, each with 2-SAT. A 3-branch hitting-set search finds a size-k set in O(3^k poly(L)). Overall O((3^k+2^k)poly(L)), where k is minimal hit-set size. Known parameterized SAT method, not P=NP.
```

### Testing XOR satisfiability by cycle consistency

[Source record](proofs/BUGZ-all-proofs-review.txt#L89).

```text
14. XOR cycle global satisfiability test.
For xi XOR x(i+1)=bi around a cycle, XOR all equations: each xi cancels twice, so XOR(bi)=0 is necessary. If parity is zero, choose x0=0 and propagate sequentially to satisfy each edge including the closing edge. Therefore criterion necessary and sufficient, calculable O(n). Known linear algebra. Prior package tested 8,184 labelings n=3..12.
```

### Limits of expressing OR clauses with linear XOR equations

[Source record](proofs/BUGZ-all-proofs-review.txt#L92).

```text
15. Linear XOR equations cannot exactly express arbitrary OR clauses.
GF(2)-affine solution relations are closed under ternary coordinatewise XOR, including after eliminating existential auxiliary coordinates. 001, 010, 011 satisfy 3-OR but their triple XOR 000 does not. Thus 3-OR cannot be expressed exactly by systems consisting only of linear XOR equations, even with existential auxiliary variables. Nonlinear polynomial encoding can represent 3-OR, but need not be easy to solve.
```

### Exact residual equivalence without an efficiency guarantee

[Source record](proofs/BUGZ-all-proofs-review.txt#L95).

```text
16. Exact semantic residual equivalence test is not automatically efficient.
For any Boolean formula phi(y), let H(b,y)=b AND phi(y). Residuals H(0,y)=false and H(1,y)=phi(y) coincide for all y iff phi is UNSAT. Thus an exact polynomial-time residual-equivalence oracle for arbitrary formulas would give polynomial-time UNSAT (and SAT), implying P=NP. No such oracle established.
```

### Limits of finite tests for universal program equivalence

[Source record](proofs/BUGZ-all-proofs-review.txt#L98).

```text
17. Arbitrary finite tests cannot prove universal program equivalence.
For finite tested T in infinite X, functions h0=0 everywhere and h1=0 on T, 1 elsewhere, agree on T but not globally. Universal equality of arbitrary programs is also undecidable by reduction from nonhalting. Proven known logic, not a new open-problem solution.
```

### A counterexample to predicting quantum dynamics from a reduced present state

[Source record](proofs/BUGZ-all-proofs-review.txt#L101).

```text
18. A small 'present' state may fail to determine future quantum dynamics.
In an ideal two-qubit SWAP model, two initial system states can be transferred to an unobserved environment; both yield the same reduced system state after one SWAP. A subsequent SWAP restores their distinct states (trace distance 1->0->1), while a reset control has 1->0->0. Existing quantum open-system theory predicts this. The account's quantum pilot reproduced it numerically, not on hardware.
```

## Additional theorem families

### Fixed positional witnesses for exact task recovery

[Source record](proofs/BUGZ-all-proofs-review.txt#L106).

```text
C1. AUTOTUNE — fixed positional witnesses (2026-11-12; THEOREM_AND_PROOF.md).
For words of length n>=3 over an alphabet of >=2 symbols, given the unordered multiset of adjacent ordered pairs (with multiplicities), the minimum fixed position set guaranteeing exact recovery has n-2 positions. A minimum set works iff its omitted pair includes an endpoint; there are 2n-3 such pairs.
Proof: Two omitted internal positions i,j are indistinguishable by comparing words all a except one b at i or j: same dyads, same observed positions. If >=3 positions omitted but at most one internal, both endpoints and one internal i are omitted; compare all a except b at i with all a except b at both ends. Both have ab, ba and n-3 copies aa. Thus fewer than n-2 observations fail. If both endpoints omitted, subtract known interior dyads; the two remaining edges determine both endpoints (if swapping assignments works, both edges coincide). If one endpoint and one internal omitted, directed in/outdegree imbalance and known opposite endpoint determine missing endpoint (balanced implies identical endpoints). Subtract known edges; remaining (a,x),(x,b) determine x from residual outdegrees minus contribution of a. Count omitted pairs: n-1+n-2. QED. Fixed exact protocol only; adaptive/noisy setting not settled.
```

### Retained-state lower bounds and variable-order separation

[Source record](proofs/BUGZ-all-proofs-review.txt#L110).

```text
C2. Contextual retained-state bound and variable-order separation (2026-11-21; BUGZ_ONCO_P_vs_NP_Attack_2026-11-21.txt).
For Boolean F(x,y), let N count distinct functions F(x,·). Any E,D with D(E(x),y)=F(x,y) for every x,y requires N distinct messages and at least ceil(log2 N) fixed-length bits; distinct residuals have a distinguishing y, while class IDs attain bound. For equality of m-bit strings, every x has distinct residual (choose y=x), so N=2^m. Any deterministic layered ordered read-once branching program reading all x before y has width >=2^m at the cut. Interleaving x_i,y_i gives width <=3 (mismatch sink plus at most two pending-bit states). QED. Known residual/branching-program techniques; no universal SAT runtime bound.
```

### Minimum marginal tables for relational recovery

[Source record](proofs/BUGZ-all-proofs-review.txt#L113).

```text
C3. Relational identity — minimum marginal-table recovery (2026-12-02; report(20261202-235237).txt).
Given all codimension-one margins of a positive real k-way table with axis sizes n_i, the null space of marginal maps is tensor product of the zero-sum subspaces U_i, dimension D=prod(n_i-1). Proof: decompose each axis R^{n_i}=U_i direct sum span(e_last), where summation kills U_i and maps e_last to 1. Each tensor summand containing the second factor on axis i survives that marginal, so being in all kernels forces every factor into U_i. Products of e_j-e_last give basis. With margins fixed, fewer than D scalar linear observations leave a nonzero null vector; small perturbations preserve positivity. D independent coordinate observations suffice, since all coordinate restrictions together separate the kernel. Choose independent coordinate rows in increasing nonnegative additive cost until rank D; the linear-matroid greedy basis theorem gives minimum cost. Uniform even/odd binary parity distributions have equal proper marginals but disjoint supports (each k-1 assignment has exactly one completion of each parity). QED. Fixed exact linear-observation model; classical linear algebra/matroid theory, not a claim for all encodings. Reference: https://jeffe.cs.illinois.edu/teaching/algorithms/notes/E-matroids.pdf
```

### Two-anchor parametrization of rational Diophantine extensions

[Source record](proofs/BUGZ-all-proofs-review.txt#L116).

```text
C4. Rational Diophantine two-anchor parametrization (2026-12-01; BUGZ_G7_Dynamic_Constraint_Cogenesis, recovered in BUGZ_Septuple_All_Recovered_Research.txt).
Fix distinct nonzero rationals a,b with 1+ab square, k=b/a. Every nonzero x with 1+ax=u^2, 1+bx=v^2 (rational u,v) is generated by
x=4t(t-1)(k-t)/[a(t^2-k)^2], t rational, t^2!=k.
Proof: v^2-ku^2=1-k; for x!=0, u!=1, set t=(v-1)/(u-1). Substituting v=1+t(u-1) gives (u-1)[(t^2-k)(u-1)+2(t-k)]=0. If t^2=k then t=k, forcing k=0 or 1, excluded. Thus u-1=2(k-t)/(t^2-k), u+1=2t(t-1)/(t^2-k), giving formula. Conversely these u,v satisfy both squares. Discard x=0,a,b and duplicates. With 1+ab square, five such distinct extensions automatically meet 11 of 21 pair constraints; a valid rational septuple iff all ten remaining extension-extension constraints hold. Every septuple has this representation. QED. Classical conic parametrization; no seventh member found. Source context: https://web.math.pmf.unizg.hr/~duje/ratio.html
```

## Prize Hunter Ω∞ — December 4, 2026

[Six mathematical proof dossiers: Collatz, Hodge, P vs NP, BSD, Erdős #1052, and rational Diophantine septuple](prize-dossiers/2026-12-04/README.md). Includes recovered proofs, benchmark evidence, and explicit remaining prize obligations; not a claim of unrestricted solutions.
