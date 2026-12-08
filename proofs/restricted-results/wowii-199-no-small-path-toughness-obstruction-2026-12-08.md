# WOW II #199: no Hamilton-path separator obstruction below order twenty
Founding research direction: BUGZ. AI-assisted mathematical proof and exact controls. 2026-12-08 UTC.

## Theorem
Let G be a finite simple 5-connected graph with no induced tree on eight vertices. If a set S of s vertices leaves c≥s+2 nonempty components, then at least ten vertices of S touch at most five components of G−S, and s≥20. Moreover the saturated vertices of S fall into at least two groups; the corresponding connected subgraphs of G have mutually disjoint neighborhoods in the nonsaturated part of S, with each neighborhood of size at least five. Here saturated means touching exactly six components.

This is a necessary-condition result relevant to [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118). A Hamilton path implies c(G−S)≤|S|+1 because separating the path at the removed vertices leaves at most |S|+1 subpaths; the converse is not assumed. The theorem has no induced-C14 hypothesis. It does not prove Hamiltonicity or show that an obstruction of order 20 exists. The prior general toughness setting is [Chvátal, Tough graphs and Hamiltonian circuits](https://doi.org/10.1016/0012-365X(73)90138-6).

## 1. Incidences and induced-tree controls
Use each component of G−S as a label, and for x∈S let A_x be the set of components x touches. Each component touches at least five vertices of S by 5-connectivity (otherwise deleting its boundary separates it from another component). Each |A_x| is at most six, since neighbors chosen from seven different components with x would induce an eight-vertex star. If |A_x|=6, then x is complete to each component it touches. Otherwise a neighbor of x and a nonneighbor adjacent to it inside a touched component give a two-edge induced path from x; one neighbor from each of the other five components gives an induced eight-tree. In fact each component touched by a saturated vertex is a clique: two nonadjacent neighbors in it and one from each of the other five would give an eight-vertex star. Only completeness is needed below.

For saturated x and arbitrary y∈S with x≠y, set h=|A_x∩A_y| and d=|A_y|. If x,y are adjacent, taking six leaves from their private components (components in just one of the two sets) would induce an eight-vertex double-star. Thus 6+d−2h≤5. If x,y are nonadjacent and h>0, choose a connector in a shared component adjacent to y, and therefore to saturated x. Five leaves in private components would now induce an eight-vertex tree. Thus 6+d−2h≤4 in this case. All chosen components are distinct, so these are induced statements, not just subgraph statements.

Consequently two saturated masks having positive overlap must have overlap at least four; and adjacent saturated vertices cannot have disjoint masks. Positive overlap is transitive within the saturated family: two overlaps of size at least four with a six-set force at least two common labels, which by the preceding rule increases to at least four. The resulting groups of saturated vertices have pairwise disjoint label supports. Within each group, any two distinct masks intersect in at least four labels, with repeated masks also allowed.

## 2. A single saturated group is impossible
Write m for the number of saturated vertices, q=s−m, and let a_i≥5 be the number of vertices of S touching component i. Total incidences give
    5c ≤ Σ_i a_i ≤ 6s−q = 5s+m.
Since c≥s+2, we have m≥10. Put e_i=a_i−5. Its total E=Σ_i e_i is at most m−10. Let d_i count only the saturated vertices touching component i. Then Σ_i d_i=6m and 0≤d_i≤5+e_i. At each i we have
    binom(d_i,2) ≤ 2d_i + e_i(5+e_i)/2.
For d_i≤5 this is immediate; for d_i≥5 the excess d_i(d_i−5)/2 is increasing in d_i. As Σ e_i²≤E², summing bounds the total pairwise overlap by
    Σ_i binom(d_i,2) ≤ 12m+(m−10)(m−5)/2.
If there were a single saturated group, its pairwise overlaps would also sum to at least 4 binom(m,2). This is impossible for m≥10: the difference between the lower and upper bounds is 60 at m=10, and increases by 3m−5 when m is increased to m+1.

## 3. Each group needs five different nonsaturated neighbors
Enlarge each saturated group into a vertex set by including all vertices of all components it touches. The enlargement is connected: its saturated vertices have pairwise overlapping masks, and all included components are connected. The enlarged groups are disjoint, have no edges between them, and are anticomplete to any exterior component in none of the groups. Their entire outside neighborhoods lie in the q nonsaturated vertices of S.

If a nonsaturated y neighbors an enlarged group, then either it is adjacent to some saturated x in that group or it touches a component in a saturated mask from the group. In both cases Section 1 forces |A_x∩A_y|>d/2, where d=|A_y|. Enlarged groups have disjoint label supports, so no such y can neighbor two of them. As there are at least two enlarged groups, 5-connectivity gives each at least five neighbors outside itself. Their neighborhoods are disjoint, giving q≥10. With m≥10 this proves s≥20.

## A sharp small-cut case and controls
At a 5-cut with six components, every outside component touches all five cut vertices, so each cut vertex is saturated. Section 1 then gives six disjoint cliques, all complete to S. Ordering the clique paths alternately with the five vertices of S gives a Hamilton path. Six components can indeed occur: the literal example in the replay is 5-connected and has no induced eight-tree. This has no bearing on sharpness of twenty.

Star incidence alone would only give s≥10 and admits the explicit 10-by-12 regular incidence ablation in the replay, which fails the independent induced-tree check. The stronger argument raises the necessary minimum from 10 to 20, eliminating orders 10–19 for this separator-based route. Exact replay uses literal edge count plus BFS to validate the private-neighbor constructions and the ablation, and integer arithmetic to replay the inequality. No claim about all failure routes, novelty, external review or a prize award. Next: derive extra restrictions at s=20 (which would force m=q=10, c=22, and each component boundary size exactly five), or attack non-separator spanning-path obstructions.

### Python 3 replay
```python
from itertools import combinations
from math import comb
from time import perf_counter
from fractions import Fraction
t=perf_counter()
def build(n,edges):
 A=[0]*n
 for u,v in edges:A[u]|=1<<v;A[v]|=1<<u
 return A
def bits(w):
 while w:
  b=w&-w;w-=b;yield b.bit_length()-1
def sets(n,k):
 return [sum(1<<i for i in x) for x in combinations(range(n),k)]
def conn(A,s):
 z=0;r=s&-s
 while r:
  z|=r;q=0
  for x in bits(r):q|=A[x]
  r=q&s&~z
 return z==s
def tree(A,s):return sum((A[i]&s).bit_count() for i in bits(s))==14 and conn(A,s)
lit=0
for common in range(4):
 for joined in [0,1]:
  if not joined and common==0:continue
  P=set(range(6));Q=set(range(6-common,12-common));k=max(P|Q)+1
  # left centers indexed k,k+1, exterior components are singletons.
  A=build(k+2,[(i,k) for i in P]+[(i,k+1) for i in Q]+([(k,k+1)] if joined else []))
  W=[s for s in sets(k+2,8) if tree(A,s)]
  p=sorted(P^Q)[:6 if joined else 5]
  s=sum(1<<i for i in [*p,k,k+1]+([] if joined else [min(P&Q)]))
  assert s in W
  print('overlap',common,'edge',joined,'witnesses',len(W))
  lit+=len(sets(k+2,8))
# A nonsaturated center cannot contact two saturated clusters.
mixed=0
for m in range(6):
 for h in range(m+1):
  for joined in (0,1):
   if not (h or joined):continue
   P=set(range(6));Q=set(range(6-h,6-h+m));k=max(P|Q)+1
   A=build(k+2,[(i,k) for i in P]+[(i,k+1) for i in Q]+([(k,k+1)] if joined else []))
   if 2*h<=m:
    assert any(tree(A,v) for v in sets(k+2,8))
    mixed+=1
# One-cluster pair budget: positive for all m>=10 by exact quadratic;
# replay 1,000 integer cases and independently check forward differences.
def gap(m):return 4*comb(m,2)-12*m-Fraction((m-10)*(m-5),2)
for m in range(10,1010):
 assert gap(m)>0 and gap(m+1)-gap(m)==3*m-5
print('mixed forbidden center configurations',mixed,'literal equal-degree 8-set checks',lit)
print('one-cluster exact inequality checks',1000,'first margin',gap(10))
# Incidence-only ablation: a biregular 10 by 12 separator incidence satisfies all
# row and column budgets but has literal induced eight-trees.
adj=[{(i+j)%10 for j in range(5)} for i in range(10)]+[set(range(5)),set(range(5,10))]
A=build(22,[(u,10+i) for i,J in enumerate(adj) for u in J])
assert all(x.bit_count()==6 for x in A[:10]) and all(x.bit_count()==5 for x in A[10:])
w=next(s for s in sets(22,8) if tree(A,s))
print('ablation 10×12 biregular eight-tree',list(bits(w)))
# Sharp witness that the first 5-separator statement cannot strengthen to <=5 comps.
C=[[5],[6,7],[8],[9,10],[11],[12,13,14]]
A=build(15,[(x,y) for x in range(5) for y in range(5,15)]+[(x,y) for D in C for x,y in combinations(D,2)])
assert not any(tree(A,s) for s in sets(15,8))
assert all(conn(A,((1<<15)-1)^s) for i in range(5) for s in sets(15,i))
path=[v for j,D in enumerate(C) for v in D+([j] if j<5 else [])]
assert len(set(path))==15 and all(A[x]>>y&1 for x,y in zip(path,path[1:]))
print('sharp six-component 5-cut',comb(15,8),'literal 8-sets; all sub-five deletions pass')
print('elapsed',perf_counter()-t)
```
