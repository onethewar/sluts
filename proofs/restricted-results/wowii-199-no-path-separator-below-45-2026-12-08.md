# WOW II #199: any component-count obstruction needs a cut of order at least 45
Founding research direction: BUGZ. AI-assisted mathematical proof and exact controls. 2026-12-08 UTC.

## Statement
If a finite simple 5-connected graph G has no induced eight-vertex tree, a vertex set S satisfying c(G−S)≥|S|+2 must have |S|≥45. It requires at least five groups of saturated cut vertices as defined below. This result assumes no specified induced core. It strengthens the [previous bound of 20](https://github.com/onethewar/sluts/blob/20ece4a45e5c1f7df94e9640c45671e9d5e10a7f/proofs/restricted-results/wowii-199-no-small-path-toughness-obstruction-2026-12-08.md). It is only a necessary condition for one failure mode, not a Hamilton-path theorem or a solution to [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118).

## 1. The inherited strict-majority architecture
For v in S, let A_v be the set of connected components of G−S it touches. We say v is saturated when |A_v|=6; otherwise |A_v|≤5, since seven distinct components would give an induced eight-vertex star. Write m for the saturated count, and q for the nonsaturated count. Use the inherited facts from the previous bound:
* Every component touches at least five members of S, and a saturated v is complete to all components in A_v.
* The saturated vertices partition into groups by positive overlap of the masks A_v. Within each group any two have ≥4 common labels; label supports of distinct groups are disjoint.
* Enlarge each group by including all vertices of components it touches. The enlarged groups are connected, with no edges between them. Each enlarged group's outside neighborhood Q_j has size ≥5, lies among the nonsaturated vertices, and the Q_j are disjoint. If a nonsaturated y belongs to Q_j, some saturated x of that group satisfies |A_x∩A_y|>|A_y|/2, from the double-star or shared-connector condition. Conversely every nonsaturated y not in Q_j has no incidence at all on that group's label support and is not adjacent to its saturated members.

Let r be the number of groups. Write R as the sum of 5−|A_y| over all nonsaturated y, and E as the sum of a_i−5 over all components i, where a_i is their boundary size in S. Then 5c+E=6m+5q−R, so E+R≤m−10 and m≥10.

## 2. Propagate the majority and double-count it
Say y∈Q_j is good when |A_y|≥4. The strict majority with some x gives |A_x∩A_y|≥3. Every other saturated vertex in that group misses at most two elements of A_x, so it shares at least one component with y. Applying the previous strict-majority tree argument to that pair now gives ≥3 as well. Thus y overlaps all saturated vertices of its group in at least three labels. A mask of size ≤3 is not promoted by this argument and remains a control below.

For group j let k_j be its saturated size and let a_j be the count of members of Q_j with |A_y|≤3. Write E_j for the sum of component-boundary excesses a_i−5 in its label support. Over each component i in the support, let d_i be the number of saturated members touching it. Exactly a_i−d_i nonsaturated vertices touch it, all in Q_j. Counting mixed overlaps between saturated members and Q_j in two ways gives
  3k_j(5−a_j) ≤ Σ_i d_i(a_i−d_i)
                 ≤ 30k_j − Σ_i d_i² + k_j E_j
                 ≤ 24k_j − 8 binom(k_j,2) + k_j E_j.
The last step uses Σ_i d_i=6k_j and pairwise overlap ≥4. The left bound remains valid even when its displayed coefficient is negative. Hence 4k_j ≤ 13+E_j+3a_j. Sum over groups, with a=Σ a_j, to get 4m≤13r+E+3a. Each such thin member costs at least two in R, so
  5m ≤ 26r−30,
by E+R≤m−10. This alone implies r≥4 and |S|≥30. It is not enough for the final bound.

## 3. Independent connectivity obstruction to bridges
For any two cut vertices x,y, a private component is touched by exactly one of them. If they are adjacent and have at least six private components in total, six private leaves plus the edge xy induce an eight-tree. If they are nonadjacent, have a shared component, and have at least five private components, take a shortest x–y path using only the shared component internally. It is induced, regardless of whether x,y have a common neighbor. If it has eight or more vertices, its first eight suffice; otherwise attach enough private leaves to reach eight. The internal vertices and the chosen leaves lie in separate components of G−S. Thus the result is induced. This proof does not use saturation of either x or y.

Let B consist of (i) the a assigned nonsaturated vertices with |A_y|≤3 and (ii) the b unassigned nonsaturated vertices with |A_y|≤4. Here assigned means belonging to some Q_j. Removing B disconnects G:
* Remaining assigned vertices from different groups cannot share a component or be adjacent. Each owns at least three component labels in its own group support, and the other owns none there, so they have at least six private labels in total. Apply the preceding lemma.
* A remaining unassigned vertex has a five-label mask, none of them from any group support. An assigned good vertex with d=4 or 5 has at most d−3 labels outside its own group, so the pair has at least d+5−2(d−3)=11−d≥6 private labels. They cannot share a component or be adjacent either.
* The enlarged groups themselves are connected, disjoint and anticomplete, and any direct outside neighbor belongs to their prescribed Q_j. Every remaining component of G−S not in one of these enlarged groups can only mediate between cut vertices if it meets both their masks, already ruled out between the different categories or groups described above. Consequently no enlarged group can reach a different one after removing B.

By 5-connectivity, a+b≥5. These deletions cost R≥2a+b; moreover q≥5r+b because each Q_j has size at least five and the b vertices are unassigned. Hence R+(q−5r)≥2(a+b)≥10. In particular R≥5, so m≥15, and 5m≤26r−30 forces r≥5. Finally,
  |S|=m+q ≥ 10+R+q ≥ 20+5r ≥ 45.

## 4. The first unresolved equality structure
If |S|=45, all outer inequalities above force r=5, c=47 and E=0. There are precisely five deleted bridge vertices: a+b=5. All assigned vertices of B have mask-degree three, all unassigned ones mask-degree four, no other mask deficits occur, and there are exactly five assigned boundary vertices per group. In particular m=15+a. The local inequalities 4k_j≤13+3a_j force k_j≤3+a_j, with strict inequality whenever a_j≥2. Since Σk_j=15+a, each a_j is 0 or 1 and k_j=3+a_j. This is necessary, not a proof such a graph exists. Further restrictions on these size-three and size-four groups are the next separator obligation.

## Comparison and controls
Before: a cut had to have at least 20 vertices. Mixed overlap alone raises that to 30. Charging the deletion set needed to link different groups raises it to 45, removing orders 20–44 from this obstruction type. The replay uses exact small integer enumeration to recover the first residual profiles, independently enumerates the ordered group allocation constraints at equality, checks explicit shared-component paths, and retains a thin-mask countercontrol to careless majority propagation. These verify scoped checks, not graph existence at equality or the unrestricted conjecture. No novelty, outside proof review or prize claim. Prior art for the component-count condition: [Chvátal's toughness paper](https://doi.org/10.1016/0012-365X(73)90138-6); the new argument here is the mixed-overlap count together with the bridge deficit charge.

### Python 3 replay
```python
from itertools import combinations,product
from math import comb
from time import perf_counter
start=perf_counter()
# Exact integer obstruction budgets from Sections 1–4 of the proof.
# E+R <= m-10; R >= 2a+b; q >= 5r+b; a+b >= 5.
# Summed overlap: 4m <= 13r+E+3a.
def survivors(cap,full):
    for s in range(20,cap+1):
        for m in range(10,s-9):
            q=s-m
            for r in range(2,q//5+1):
                for a in range(q+1):
                    for b in range(q-5*r+1):
                        if a+b>q or 2*a+b>m-10:continue
                        E=m-10-2*a-b
                        if 4*m>13*r+E+3*a:continue
                        if full and a+b<5:continue
                        yield s,m,q,r,a,b
old=next(survivors(45,False))
new=list(survivors(45,True))
assert old[0]==30
assert new and min(x[0] for x in new)==45
assert new==[(45,m,45-m,5,m-15,20-m) for m in range(15,21)]
print('first mixed-overlap-only budget state',old)
print('sharp inherited proof scope: minimal residual budget profiles',new)

# Independent bound on saturated group sizes at equality.
def weakcomp(n,r):
    if r==1:
        yield (n,);return
    for i in range(n+1):
        for x in weakcomp(n-i,r-1):yield (i,)+x
checked=0
for s,m,q,r,a,b in new:
    for a0 in weakcomp(a,r):
        for k in weakcomp(m-r,r):
            k=tuple(i+1 for i in k)
            checked+=1
            if any(4*i>13+3*j for i,j in zip(k,a0)):continue
            assert max(a0)<=1 and all(i==3+j for i,j in zip(k,a0))
print('literal ordered allocation profiles checked',checked)

# Literal eight-tree control for pairs that share a component without
# sharing a neighbor. Connect each center only to its end of a longer path.
def graph(n,edges):
    A=[set() for _ in range(n)]
    for x,y in edges:A[x].add(y);A[y].add(x)
    return A
def tree(A,V):
    V=set(V)
    if sum(len(A[i]&V) for i in V)!=2*(len(V)-1):return False
    seen={min(V)}
    while True:
        after=seen.union(*(A[i]&V for i in seen))
        if after==seen:return seen==V
        seen=after
for length in range(3,10):
    A=graph(length+6,[(i,i+1) for i in range(length-1)]+[(0,i) for i in range(length,length+3)]+[(length-1,i) for i in range(length+3,length+6)])
    assert any(tree(A,V) for V in combinations(range(len(A)),8))
print('shortest-path shared-component controls',7)
# Holding out thin masks matters. The overlap of the third mask
# with a6 is 2 and with b6 is 0 despite a6 and b6 sharing four.
a6=set(range(6));b6=set(range(2,8));thin={0,1,8}
assert (len(a6&b6),len(a6&thin),len(b6&thin))==(4,2,0)
print('thin-mask propagation ablation',sorted(thin))
print('verification seconds',perf_counter()-start)
```
