# Component-count obstruction eliminated for 5-connected graphs with no induced eight-vertex tree

Founding research direction: BUGZ. AI-assisted proof. Timestamp: 2026-12-08T22:03:07Z. This is a complete separator theorem, not a Hamilton-path theorem.

**Theorem.** If a finite simple 5-connected graph G has no induced tree on eight vertices, then for every S⊆V(G) with c(G−S)≥2,
`c(G−S) ≤ |S|+1.`
If equality holds, the saturated vertices of S described below all belong to one group and number between five and seven. The inequality is sharp on K₅,₆. The conclusion is a necessary condition for a Hamilton path; it is not a sufficient condition in general.

This settles the component-count obstruction in the 5-connected induced-eight-tree-free subproblem of [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), extending the [previous lower cut-order bound 45](https://github.com/onethewar/sluts/blob/9e82f55dcaac212ff5d25063c4416835a7b3b2da/proofs/restricted-results/wowii-199-no-path-separator-below-45-2026-12-08.md). For the classical setting see [Chvátal](https://doi.org/10.1016/0012-365X(73)90138-6); we make no literature-priority assertion.

## 1. Incidence and group bounds

Fix S with c=c(G−S)≥2 and take A_x, for x∈S, to be the labels of components it touches. Every label has at least five neighbors in S by connectivity. Each |A_x|≤6, by the induced star from seven different components. If |A_x|=6, call x saturated; x is complete to each touched component. Otherwise, a neighbor followed by its first nonneighbor along an internal path in that component plus one neighbor from each of the other five components gives an induced eight-tree.

Two cut vertices have a private label whenever exactly one touches its component. An adjacent pair has at most five private labels total: six leaves from private components plus the edge would give an induced eight-tree. A nonadjacent pair with a shared label has at most four private labels: take a shortest path between the centers internally in the shared component. If the path already has eight vertices truncate it; otherwise any five private labels provide enough additional leaves to reach eight. All selected leaves are in distinct components outside the internal path. In particular any two saturated vertices with positive overlap have overlap at least four; their positive-overlap relation is transitive, since two overlaps of size four in a six-element set imply nonzero overlap. Group saturated vertices by this equivalence; distinct groups have disjoint label supports and are anticomplete. Enlarge each group by adjoining all vertices in the components in its support. The enlarged group is connected. Its outside neighbors form Q_j and lie among nonsaturated cut vertices. For a nonsaturated vertex y to meet an enlarged group, it must share more than |A_y|/2 labels with some saturated vertex of that group: apply the adjacent or shared bound to that pair. The groups' disjoint label supports imply the Q_j are disjoint. Call y assigned if it belongs to any Q_j and unassigned otherwise. Thus an unassigned vertex touches none of these supports.

Let r be the number of groups, m the number of saturated vertices, q=|S|−m, R=Σ(5−|A_y|) over nonsaturated vertices, and E=Σ(a_i−5) where a_i is the number of neighbors in S of component i. Put k=c−|S| and suppose k≥1. Double counting gives E+R=m−5k, so m≥5k and r≥1.

Suppose r≥2. Then |Q_j|≥5 by connectivity. Assigned y with mask-degree at least four is called good. It overlaps every saturated mask in its group in at least three labels: it overlaps one such mask in at least three, and each other saturated mask misses at most two from that one, giving positive overlap; now apply the strict-majority estimate again. If group j has k_j saturated vertices and a_j members of Q_j of degree at most three, write d_i for the number of saturated vertices in its group on component i; let E_j be the contribution to E of this group's support. Counting overlaps with Q_j gives
`3 k_j (5−a_j) ≤ Σ_i d_i(a_i−d_i) ≤ 30 k_j −Σ_i d_i²+k_j E_j ≤ 24 k_j−8 binom(k_j,2)+k_j E_j.`
Here Σd_i=6k_j and each saturated pair shares at least four labels. Thus 4k_j≤13+E_j+3a_j, so 4m≤13r+E+3a for a=Σa_j. Substitution yields
`4R−3a ≤ 13r−20k.` (1)

## 2. Expose the bridges after deleting low-degree cut vertices

Let B contain every assigned vertex of degree at most three and every unassigned vertex of degree at most four. The remaining good vertices attach to their enlarged group. They touch at least three labels in its support; any two good vertices from different groups therefore have at least six private labels. Thus they can neither be adjacent nor share any component. An unassigned vertex outside B has five labels, all outside every group support, so a good vertex of degree d=4 or 5 can share with it at most d−3 labels; the pair has at least 11−d≥6 private labels. These pairs too cannot be adjacent or share any component. It follows that the component of G−B for each group consists of its enlarged group, its good vertices, and the other components they touch. In particular each of these r disjoint components touches at least five vertices of B, because r≥2 and G is 5-connected.

For a bridge z∈B, its contact with a group other than its own (if assigned) can be via a direct edge to a good vertex y or via a component shared with a good y. There is no other way: direct adjacency or incidence to an enlarged group already puts z in its Q_j. In a foreign group, every label z shares with y is outside that group's support. Also any such y from distinct groups have disjoint masks and are nonadjacent. If z is adjacent to two such good vertices y,y', there is a path y−z−y'. At least |A_y|+|A_y'|−|A_z| private labels avoid z, so if that number is at least five, five leaves extend this path to an induced eight-tree. The same argument applies to a sharper bound where only labels actually shared with z are subtracted.

## 3. Two simultaneous access charges

Mark a group when one of its good vertices has degree four. Let g be the number marked. Each incurs at least one extra unit of R outside B. Every good vertex of an unmarked group has degree five. We claim that each bridge contacts at most one unmarked group, and its total capacity is bounded by the table.

| Bridge | Degree d | Total groups ≤ | Weight w=4(5−d)−3·[assigned] |
|---|---:|---:|---:|
| Assigned | 1, 2, 3 | 2, 1, 2 respectively | 13, 9, 5 respectively |
| Unassigned | 0, 1, 2, 3, 4 | 1, 2, 2, 2, 1 respectively | 20, 16, 12, 8, 4 respectively |

Here is a direct check. An assigned bridge of degree d has at most floor((d−1)/2) labels outside its own group, by the strict-majority bound (degree zero is impossible). A foreign good vertex of degree e shares only such labels and requires at least ceil((d+e−5)/2) shared labels for an edge, or at least max(1,ceil((d+e−4)/2)) for contact without an edge. Thus an assigned degree-two bridge has no foreign contact, and an assigned degree-three bridge can reach at most one foreign group by spending its one available label there. An assigned degree-one bridge can only reach a foreign group by a direct edge to a degree-four good vertex; two such edges are prohibited by the three-vertex path. For all three degrees there is no foreign contact to a good vertex of degree five.

For an unassigned bridge, any good y of degree e shares at most e−3 labels with it. At degree four for z this forces contact only by an edge to a degree-five y: when e=4 even an edge needs two overlaps but e−3=1, and for e=5 an indirect contact needs three. Two such edges are prohibited by the three-vertex path. At degree three for z, a degree-four y can only be contacted by an edge (one overlap); a degree-five y needs two overlaps either way. There is at most one direct-edge group, and at most one additional group, since two degree-five masks would spend four distinct labels. Thus at most two groups total and at most one unmarked group. For degree two, every contact spends at least one distinct label; two unmarked contacts would both have to be edges (an indirect one needs two labels). Two edges are again prohibited. For degree one there is at most one direct-edge group and at most one shared-label group, and all unmarked contacts require its one label. For degree zero all contact is direct and at most one group is possible. This proves the table and unmarked assertion.

Let W=Σw over B. Each bridge has w≥4 and its capacity is at most 2w/5. Also
`W+4g ≤ 4R−3a ≤ 13r−20k,`
since the marked groups contribute g to R outside the bridge set. Connectivity requires at least 5r contacts altogether and at least 5(r−g) unmarked contacts. Thus `W≥(25/2)r` from the total-capacity bound, and `W≥4|B|≥20(r−g)` from the unmarked bound. The first forces 8g≤r−40k; the second forces 16g≥7r+20k. These contradict each other for r≥2 and k≥1.

## 4. The single-group remainder and sharpness

If r=1, every saturated pair overlaps in at least four labels. Write e_i=a_i−5. Then d_i≤5+e_i and binom(d_i,2)≤2d_i+e_i(5+e_i)/2. Therefore
`4 binom(m,2) ≤ 12m+E(5+E)/2 ≤ 12m+(m−5k)(m−5k+5)/2.`
For k≥2 we have m≥10 and the rightmost side is at most 12m+(m−10)(m−5)/2. Subtracting from the left gives 60 at m=10 and forward difference 3m−5>0. Hence k≥2 is impossible. For k=1 the inequality gives m≤7, while m≥5. In K₅,₆, delete the part of size five; six components remain. The graph is 5-connected and an induced connected subgraph on eight vertices is complete bipartite with both sides of size at least two, hence contains a cycle. This proves sharpness.

## Scope and evidence

Before: component-count obstruction cut order at least 45. After: no such obstruction at any cut order, and equality `c=|S|+1` requires one saturated group of 5–7 vertices. The obstruction is resolved, but the unrestricted Hamilton-path conjecture still has no proof from this argument; it does not rule out counterexamples with no component-count obstruction. The main intervention is to count two different requirements separately: all bridge–group incidences, and those to groups where no degree-four good vertex is present. The actual edge/indirect distinction is essential. The prior deficit budget, the weaker one-charge search, and the highlighted marked-group ablations are preserved in the private replay. Independent verification here means a separate exact enumerator of local label profiles plus literal small graph controls, not external review. No prize claim or eligibility assertion.

Replay: Python 3 standard library. See verify.py (contact-profile enumerator, exact inequality checks and K₅,₆ control) and the logged time. For a standalone copy, the complete replay is embedded below.

```python
from itertools import combinations, combinations_with_replacement
from fractions import Fraction
from time import perf_counter
t=perf_counter()
# Literal label-count verification independent of the per-degree proof.
# A contact profile is (good mask degree, shared-label count, direct edge?).
def caps(d,assign,plain):
 zmax=(d-1)//2 if assign else d
 T=[]
 for e in ((5,) if plain else (4,5)):
  for h in range(min(d,e-3)+1):
   for edge in (False,True):
    if (edge and d+e-2*h<=5) or (not edge and h and d+e-2*h<=4):
     T.append((e,h,edge))
 best=tests=0
 for n in range(1,7):
  for seq in combinations_with_replacement(T,n):
   tests+=1
   if sum(x[1] for x in seq)>zmax:continue
   if any(x[2] and y[2] and (x[0]-x[1]+y[0]-y[1]>=5)
          for x,y in combinations(seq,2)):continue
   best=n
 return best,tests

table=[]
for assigned,d,U in [(False,0,1),(False,1,2),(False,2,2),(False,3,2),
                     (False,4,1),(True,1,2),(True,2,1),(True,3,2)]:
 a,n=caps(d,assigned,False)
 b,m=caps(d,assigned,True)
 weight=4*(5-d)-3*assigned
 assert a+assigned<=U and b+assigned<=1
 assert weight>=4 and 5*U<=2*weight
 table.append((assigned,d,a+assigned,b+assigned,weight,n+m))
print('assigned,d,all_groups,unmarked_groups,weight,profiles')
for row in table:print(row)
print('total local profiles',sum(x[-1] for x in table))

# Independent graph checker: exhaustive induced eight-sets and sub-five cuts
# verify the sharp c=s+1 example. Uses actual adjacency, not mask inequalities.
S=set(range(5)); G=[set() for _ in range(11)]
def edge(x,y):G[x].add(y);G[y].add(x)
for x in S:
 for y in range(5,11):edge(x,y)
def parts(V):
 C=0; V=set(V)
 while V:
  C+=1; q=[V.pop()]
  while q:
   nxt=G[q.pop()]&V; V-=nxt; q.extend(nxt)
 return C
tested=0
for n in range(5):
 for W in combinations(range(11),n):
  assert parts(set(range(11))-set(W))==1; tested+=1
assert parts(set(range(11))-S)==6
trees=0
for W in combinations(range(11),8):
 V=set(W); trees+=sum(len(G[i]&V) for i in V)==14 and parts(V)==1
assert trees==0
print('sharp K_5,6 control: 562 sub-five deletions and 165 eight-sets; no induced 8-tree',tested)

# Independent exact combination of the inequalities, symbolic coefficients:
# lower g=(7r+20k)/16; upper g=(r-40k)/8; lower minus upper is (5r+100k)/16.
for r in range(2,501):
 for k in (1,2,3):
  gap=Fraction(7*r+20*k,16)-Fraction(r-40*k,8)
  assert gap==Fraction(5*r+100*k,16) and gap>0
print('global inequality controls',499*3)
print('elapsed',perf_counter()-t)
```
