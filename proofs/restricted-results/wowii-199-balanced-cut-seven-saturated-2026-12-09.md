# WOW II #199: spanning paths at balanced cuts with at least seven saturated vertices

Founding research direction: BUGZ. AI-assisted proof and executable checks. UTC: 2026-12-09T03:01:38Z.

**Theorem.** Let G be a finite simple 5-connected graph without an induced tree on eight vertices. Suppose a cut S leaves c(G−S)=|S|≥2 components, and at least seven vertices of S touch six different components each. Then G has a Hamilton path. If at least eight vertices of S touch six components each, G has a Hamilton cycle.

This advances a balanced-cut case beyond the earlier [tight c=|S|+1 result](https://github.com/onethewar/sluts/blob/faca7714353648a63973971e89da43b51eb4c2c5/proofs/restricted-results/wowii-199-tight-component-cut-hamilton-path-2026-12-08.md). The statement is restricted; it does not settle [WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118).

## 1. All components are cliques, with only a few nonsaturated vertices
Use the incidence and bridge lemmas of [the established component-count theorem](https://github.com/onethewar/sluts/blob/c6d9bdbe6c5970711c2e990d6e29124330988e23/proofs/restricted-results/wowii-199-component-count-obstruction-eliminated-2026-12-08.md). A mask lists the components a cut vertex touches. A saturated vertex has mask size six and is complete to those components. Positive overlap of saturated masks partitions them into pairwise-overlap groups, with pairwise overlap at least four in each group. Every component label has at least five incident cut vertices. Put m for the total saturated count, q for nonsaturated count, R for the sum of deficits of nonsaturated mask sizes below five, and E for the sum of excess label degrees over five. The balanced condition gives E+R=m.

The bridge lemmas exclude two or more saturated groups in this case as well. Precisely, if r≥2 groups are present and g are marked, the local total and unmarked contact arguments in Sections 1–3 of the linked proof give simultaneously W≥(25/2)r, W≥20(r−g), and W+4g≤13r−20(c−|S|)=13r, where W is the total bridge weight. These bounds depend on r≥2 and the incidence deficit identity; the local tables do not require positive c−|S|. Thus 8g≤r and 16g≥7r, impossible for positive r. There is only one group.

Enlarge it by adjoining the components it touches and let Q be the outside neighbor set of the resulting connected subgraph. Each member of Q is nonsaturated; its mask overlaps strictly more than half with some saturated mask. Those of mask size at least four share at least three labels with every saturated mask. Let a count the remaining Q vertices. If |Q|≥5, the mixed overlap count of the same proof gives 4m≤13+E+3a. Since E=m−R and R≥2a, this gives 3m≤13+a≤13+m/2, impossible for m≥7. Hence |Q|≤4. By 5-connectivity there is no vertex outside the enlargement and Q. Thus Q consists of all q nonsaturated vertices, and every component is touched by a saturated vertex. Such a component must be a clique: two nonneighbors inside it plus the saturated center and one leaf from each of the other five components induce an eight-vertex star.

Using the actual q in the mixed overlap count gives
3(q−a)≤28−4m+E.
This follows by summing the products d_i(a_i−d_i) over component labels, where d_i is saturated degree and a_i total degree, and using the at-least-four pairwise saturated overlaps as in the tight-cut proof. Since R≥2a and a≤q, this implies 2q≤28−3m. In particular m≤9.

## 2. Exact finite degree-profile restriction
Let B be the nondecreasing list of q nonsaturated mask sizes in {1,…,5}. Enumerate it with q≤4, R=5q−sum(B)≥0, E=m−R≥0, and the last overlap inequality. For a component label choose integers (d_i,b_i) with 1≤d_i≤m and 0≤b_i≤q, where the second number is nonsaturated degree. Require d_i+b_i≥5. Across m+q labels the sums are sum d_i=6m, sum b_i=sum(B), sum(d_i+b_i−5)=E. Necessarily
sum binom(d_i,2)≥4 binom(m,2).
A bounded integer recurrence stores the largest sum of binom(d_i,2) after each label at a triple of partial sums for saturated degree, nonsaturated degree, and excess. It starts at the zero triple with value zero; every allowed (d,b) increases the triple by (d,b,d+b−5) and the objective by binom(d,2). An absent exact final sum is infeasible. The replay independently checks the optimum by enumerating multiplicities of (excess,b) column types, deriving d=5+excess−b. This is arithmetic on small degree profiles, not enumeration of all graphs.

For m=7 the surviving lists have q≤2. If q=2 they are (1,5), (2,4), (2,5), (3,3), (3,4), (3,5), (4,5), (5,5). In particular one can reserve a lower-degree nonsaturated endpoint and leave the other with original degree at least three. For m=8 one has q=0, or q=1 with degree at least three. In particular the would-be three/three profile at q=2 permits at most 102 summed overlaps, below the required 112. For m=9 only q=0 survives. These are necessary profiles; no existence of all rows is asserted.

## 3. Construct the Hamilton object
Use the balanced bipartite incidence graph of cut vertices and component labels. The [reversible bipartite closure rule](https://www.sciencedirect.com/science/article/pii/0012365X76900789), with proof in the linked tight-cut result, permits adding a missing cross edge in an n-by-n graph when the degree sum is at least n+1. Reversing these additions from a complete bipartite graph reconstructs a Hamilton cycle in the original incidence graph.

When m≥8, or when m=7 and q=0 or q=1 with degree at least two, first fill in all missing saturated edges. Initial endpoint degrees are at least six and five and n≤9, so this is permitted. If there is a nonsaturated vertex, next fill its missing edges: on the label side the degree is at least m, so the rule permits these as well. Undo closure. Every component label in the resulting Hamilton cycle meets at most one nonsaturated vertex. This cycle lifts to a Hamilton cycle of G.

For m=7, q=1 with degree one, or m=7,q=2, select a minimum-degree nonsaturated vertex y and any label j in its mask. Reserve y and j as the first cut vertex and first clique. Delete both from the incidence graph. The remaining balanced sides have n≤8. Remaining saturated degrees are at least five and label degrees are at least four, so fill all missing saturated edges. If the other nonsaturated vertex exists it now has degree at least two, and the label degrees are at least seven; this permits completing its edges too. Undo closure. Start the resulting cycle at any saturated neighbor of the reserved label j, which exists since all labels have degree at least five and there were at most two nonsaturated vertices. Open the cycle there, keeping its first vertex that saturated neighbor and its last vertex a label. Prepend y and j. This is an alternating path using every cut vertex and every label, and again no label is between two nonsaturated vertices. This reservation still works if both nonsaturated masks coincide, unlike an attempt to give both two disjoint neighbors from a common three-set.

To lift, replace each clique label by a spanning path through its vertices. Any incident nonsaturated cut vertex has a genuine neighbor in the clique. Select that as its endpoint when relevant; the other endpoint can be any distinct vertex when the clique has size at least two, since its other cut neighbor is saturated. Two saturated neighbors may use arbitrary distinct endpoints. A singleton clique uses its only vertex, and a terminal clique only needs its one attached endpoint. Thus the paths and cycles here use all actual graph vertices, not just a quotient.

## Evidence, cost and next
Before: the tight cut c=|S|+1 was traceable. After: the balanced cut c=|S| also certifies traceability when m≥7 and Hamiltonicity when m≥8. Independent arithmetic verified all 65 numerical profile rows considered (including m=6 as an out-of-scope control); 55 passed that necessary test, 19 with m≥7. Verified 120 cycles and 108 paths on scoped incidence expansions, 4,819 closure additions and 1,321 inverse repairs. The untouched coincident-mask holdout spans 36 literal vertices. Separately, the actual 8×8 cyclic two-hole crown control was checked on all 2,517 deletions of fewer than five vertices and all 12,870 induced eight-sets. Synthetic incidence controls need not have all global hypotheses; the proof supplies the structural implication. Times and peak memory are in the archive. No outside verification, priority, or prize eligibility claim. Next: balanced cuts with at most six saturated vertices, or counterexamples without balanced cuts. Nothing here settles those cases.

## Replay
Python 3 standard library. Save the following sections to profiles.py and replay.py; run python3 replay.py.

### profiles.py

```python
from itertools import combinations_with_replacement
from math import comb
from functools import lru_cache
@lru_cache(None)
def maxover(m,q,E):
 n=m+q
 # A component has d saturated and b nonsaturated adjacencies.
 # Keep a multiset of pairs (d,b) and use a DP with integer budget.
 ps=[(d,b,d+b-5,comb(d,2)) for d in range(1,m+1) for b in range(q+1) if 5<=d+b<=5+E]
 D={(0,0,0):0}
 for _ in range(n):
  N={}
  for (x,y,e),v in D.items():
   for d,b,f,z in ps:
    if x+d>6*m or y+b>5*q or e+f>E:continue
    k=(x+d,y+b,e+f);N[k]=max(N.get(k,-1),v+z)
  D=N
 return D.get((6*m,5*q-(m-E),E),-1)
def profiles():
 result=[]
 for m in range(6,10):
  for q in range(5):
   for B in combinations_with_replacement(range(1,6),q):
    a=sum(x<=3 for x in B);R=5*q-sum(B);E=m-R
    if E<0 or 3*(q-a)>28-4*m+E:continue
    z=maxover(m,q,E)
    row=(m,q,B,R,E,z,4*comb(m,2),z>=4*comb(m,2))
    result.append(row)
 return result
if __name__=='__main__':
 A=profiles()
 for x in A:
  if x[-1] or x[0]>=8:print(x)
 print('total',len(A),'retained',sum(x[-1] for x in A))

```

### replay.py

```python
from profiles import profiles
from collections import Counter
from random import Random
from math import comb
from itertools import combinations
from time import perf_counter
from functools import lru_cache
import json
T=perf_counter()
@lru_cache(None)
def alternate(m,q,E,B):
 # Fill unordered columns with (excess, nonsaturated incidences),
 # not with saturated counts. Verify the same optimum independently.
 options=[(e,b) for e in range(E+1) for b in range(q+1) if 1<=5+e-b<=m]
 @lru_cache(None)
 def rec(i,n,e,b):
  if not n:return 0 if (e,b)==(0,0) else -1
  if b>n*q or e<0 or b<0:return -1
  if i==len(options):return -1
  z,j=options[i];d=5+z-j
  best=rec(i+1,n,e,b)
  for k in range(1,n+1):
   if k*z>e or k*j>b:break
   R=rec(i+1,n-k,e-k*z,b-k*j)
   if R>=0:best=max(best,R+k*comb(d,2))
  return best
 return rec(0,m+q,E,B)
P=profiles()
assert all(z==alternate(m,q,E,sum(B)) for m,q,B,R,E,z,K,ok in P)
ret=[x for x in P if x[-1]]
hi=[(m,q,B) for m,q,B,*_ in ret if m>=7]
assert all(q<=2 and (q!=2 or max(B)>=3) for m,q,B in hi if m==7)
assert all(q<=1 and (not q or B[0]>=3) for m,q,B in hi if m>=8)
alg=Counter()
def cycle(A):
 n=len(A);A=[set(z) for z in A]
 B=[{i for i in range(n) if j in A[i]} for j in range(n)]
 changes=[]
 for i in range(n):
  for j in range(n):
   if j in A[i]:continue
   assert len(A[i])+len(B[j])>=n+1
   A[i].add(j);B[j].add(i);changes.append((i,j))
 C=[k for j in range(n) for k in (j,n+j)]
 for i,j in reversed(changes):
  A[i].remove(j);B[j].remove(i)
  p=C.index(i);C=C[p:]+C[:p]
  if C[1]==n+j:C=[C[0]]+C[:0:-1]
  if C[-1]!=n+j:continue
  k=next(k for k in range(1,n-1) if C[2*k+1]-n in A[i] and j in A[C[2*k]])
  C=C[:2*k+1]+C[:2*k:-1]
  alg['inverse_repairs']+=1
 alg['added_edges']+=len(changes)
 assert all((v-n in A[u]) if u<n else (u-n in A[v]) for u,v in zip(C,C[1:]+C[:1]))
 return [(v if v<n else v-n,v<n) for v in C]
def construct(A,m,force_path):
 n=len(A); q=n-m
 reserve=None
 if q==2 or (q==1 and len(A[m])==1):
  i=m+min(range(q),key=lambda j:len(A[m+j]))
  j=min(A[i]);N=[u for u in range(n) if u!=i];L=[v for v in range(n) if v!=j]
  sub=[{L.index(v) for v in A[u] if v!=j} for u in N]
  cyc=[(N[x] if typ else L[x],typ) for x,typ in cycle(sub)]
  along=next(k for k,(x,typ) in enumerate(cyc) if typ and x<m and j in A[x])
  cert=[(i,True),(j,False)]+cyc[along:]+cyc[:along]
  circular=False
 else:
  cert=cycle(A);circular=not force_path
 assert len(cert)==2*n and len(set(cert))==2*n
 def inc(a,b):
  x,k=a;y,l=b
  assert k!=l
  return y in A[x] if k else x in A[y]
 assert all(inc(u,v) for u,v in zip(cert,cert[1:]+(cert[:1] if circular else [])))
 return cert,circular
def lift(A,m,sizes,path=False):
 C,circ=construct(A,m,path)
 n=len(A);V=n;G=[set() for _ in range(n)];clusters=[]
 def add(u,v):G[u].add(v);G[v].add(u)
 for j,k in enumerate(sizes):
  U=list(range(V,V+k)); G.extend(set() for _ in U);V+=k;clusters.append(U)
  for u,v in combinations(U,2):add(u,v)
  for i,mask in enumerate(A):
   if j in mask:
    for v in U if i<m else U[:1]:add(i,v)
 P=[]
 for i,(x,isleft) in enumerate(C):
  if isleft:P.append(x);continue
  U=clusters[x][:]
  a=C[i-1][0] if i or circ else None;b=C[(i+1)%len(C)][0] if i+1<len(C) or circ else None
  assert sum(y is not None and y>=m for y in (a,b))<=1
  if len(U)>1 and a is not None and a>=m:
   z=next(t for t in U if t in G[a]);U.remove(z);U.insert(0,z)
  if len(U)>1 and b is not None and b>=m:
   z=next(t for t in U if t in G[b]);U.remove(z);U.append(z)
  P+=U
 assert sorted(P)==list(range(V))
 assert all(v in G[u] for u,v in zip(P,P[1:]+(P[:1] if circ else [])))
 return G,circ
rng=Random(162)
for m,q,B in hi:
 n=m+q
 for _ in range(12):
  for tries in range(100000):
   A=[set(rng.sample(range(n),d)) for d in [6]*m+list(B)]
   if all(sum(j in row for row in A)>=5 for j in range(n)):break
  else:raise RuntimeError((m,q,B))
  G,c=lift(A,m,[1+rng.randrange(4) for _ in range(n)])
  alg['cycle' if c else 'path']+=1
# Independent literal check of the high-saturation hypothesis on the
# 8x8 cyclic two-hole crown, and exact extension to selected clique twins.
A=[set(range(8))-{i,(i+1)%8} for i in range(8)]
G,c=lift(A,8,[1]*8);assert c
def comp(W):
 W=set(W);n=0
 while W:
  n+=1;L=[W.pop()]
  while L:
   D=W&G[L.pop()];W-=D;L.extend(D)
 return n
allv=set(range(len(G)))
for k in range(5):
 for D in combinations(allv,k):
  assert comp(allv-set(D))==1
  alg['literal_subfive_deletions']+=1
for U in combinations(allv,8):
 U=set(U);assert sum(len(G[u]&U) for u in U)!=14 or comp(U)!=1
 alg['literal_eightsets']+=1
# Adversarial partial attachment: two nonsaturated masks identical,
# all actual clique endpoints identical. Still lift an open spanning path.
B=[set(range(9))-{i,(i+1)%9,(i+2)%9} for i in range(7)]+[{2,3,4}]*2
# Use a generated mask matrix with both masks fixed and exact column minimum.
for trial in range(100000):
 B[:7]=[set(rng.sample(range(9),6)) for _ in range(7)]
 if min(sum(j in x for x in B) for j in range(9))>=5:break
else:raise AssertionError
GG,c=lift(B,7,[3]*9);assert not c
alg['identical_partial_holdout_vertices']=len(GG)
print(json.dumps(dict(profile_rows=len(P),passed=len(ret),high_rows=len(hi),
  checks=alg,elapsed=perf_counter()-T),indent=2))

```
