# WOW II 199: outer-layer rigidity around the 14-vertex circulant

Founding research direction: BUGZ. AI-assisted derivation and exact replay. 2026-12-07T17:31:40.562Z UTC (ordinary timestamp).

Let G be a finite simple connected graph with no induced tree on eight vertices. Suppose G contains induced H=C14(1,4,7), on Z/14 with adjacency difference ±1, ±4 or 7. Let L_i be the distance-i layer from H. Then:

1. Every v in L1 has at least six neighbors in H.
2. L_i is empty for i≥3. Every neighbor in L1 of any vertex in L2 is complete to H.
3. Every component K of G[L2] is a clique. A vertex in L1 touching K is complete to K; the sets of L1 neighbors of different components of G[L2] are disjoint. In particular, each such component consumes at least κ(G) distinct vertices of L1 that are complete to H.

## Finite core certificates

With a single attachment mask M and any core subset S of size seven, H[S] plus the attachment is a tree exactly when H[S] is a forest and M hits each forest component exactly once. Proof: connectedness requires a hit in each component; two hits in a connected component produce a cycle via the attachment. Conversely one hit per component connects without a cycle. The same test on six core vertices certifies induced seven-vertex trees rooted at the attachment.

Enumerate all 16,383 nonzero masks. At seven core vertices, 14,413 are rejected and 1,970 survive; the smallest surviving mask has six vertices. Edge-count-plus-DFS confirms every rejecting witness and checks each of the survivors against all 3,432 seven-subsets. Then at six core vertices, 1,969 of the 1,970 survivors admit a rooted seven-vertex tree, and the only exception is the full mask. A separate direct check validates every rooted witness and enumerates all 3,003 six-subsets for the exception. The unextended core has 126 induced seven-vertex trees and none on eight. The core has independence number five: {0,2,5,8,11} is independent, and an independent six-set plus a full attachment would contradict the verified exception.

## Lifting to arbitrary outer layers

The first certificate gives (1). If y in L2 touches x in L1 and x has a rooted seven-tree on H+x, then y extends that tree by one leaf because y misses all of H. So x must be complete to H. A shortest path from H through x,y,z at distances 1,2,3, combined with the independent five core vertices, would induce an eight-tree rooted at x: only x connects to the core and x,z are nonadjacent. Hence depth at most two.

If x in L1 touches a component of L2 only partially, take adjacent y,z in that component with y adjacent to x and z not. Again x,y,z plus the independent core five give an eight-tree. Thus x is complete to any component it touches. If that component has two nonadjacent vertices y,z, or if x touches two different components and y,z are in different components, use the independent core five and the two nonadjacent leaves y,z at x to create an eight-tree. These prove all assertions in (3). Deleting the neighbor set of a component separates it from H, so this set has size at least κ(G).

Depth two is sharp even at κ=5: add a 5-clique U completely joined to H and to a nonempty new clique K, with no H–K edges. Removing U disconnects, while any surviving vertex of U is universal. An induced tree meeting U and having order at least three uses at most one vertex of U, and the other vertices are independent; H contributes at most five, K at most one. A tree avoiding U stays in H or K. Thus there is no induced eight-tree, and K is an arbitrarily large second-layer clique. The result does not bound first-layer order, certify Hamiltonicity in general or exhaust the original conjecture's five-connectivity profiles.

## Provenance, replay and residual

[Official WOW II #199 statement](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) and [DeLaViña and Waller, Independence, Radius and Hamiltonian Paths](https://www.uhd.edu/documents/academics/sciences/mathematics-statistics/ind-radius-hamiltonian-pathsdec.pdf#page=29). The original conjecture asks for a spanning path whenever tree(G)≤κ(G)+2. This restricted structure applies to the κ=5 boundary when the specified core is induced; it is not asserted that all such graphs have this core. No independent external review, priority or prize claim.

In an empty directory, save and run the two Python sources below (stdlib only) as named: python core.py > core.json; python layers.py > layers.json. Measured core forest scan 0.705 s, direct verification 12.062 s, extra rooted scan and witness verification in layers.json. Proof formation and packaging not metered. Prior baseline: finite truncated core profiles. New result: exact layers beyond this specified core are controlled at arbitrary order, with 16,383/16,383 nonzero masks checked and 1,969/1,970 rooted witnesses. Next: characterize Hamiltonian path ports on the at-least-five complete-to-core neighbors of each second-layer clique, then treat remaining first-layer profiles.

### core.py

```python
from itertools import combinations
from time import perf_counter
import json
t=perf_counter()
n=14; allmask=(1<<n)-1
edges={(i,(i+d)%n) for i in range(n) for d in [1,4,7]}
adj=[0]*n
for i,j in edges:adj[i]|=1<<j;adj[j]|=1<<i
def bits(x):
 while x:
  a=x&-x;x^=a;yield a.bit_length()-1
def tree(a,S):
 if sum((a[i]&S).bit_count() for i in bits(S))!=2*(S.bit_count()-1): return False
 R=0;F=S&-S
 while F:
  R|=F;G=0
  for i in bits(F):G|=a[i]
  F=G&S&~R
 return R==S
S7=[sum(1<<i for i in s) for s in combinations(range(n),7)]
# A candidate 8-vertex tree has seven vertices in the core. A disjoint induced
# forest becomes a tree on adding the new vertex iff its mask hits each tree once.
forests=[]
for s in S7:
 r=s;cc=[]
 while r:
  b=r&-r;f=b
  while b:
   y=0
   for i in bits(b):y|=adj[i]
   b=y&r&~f;f|=b
  r^=f;cc.append(f)
 if sum((adj[i]&s).bit_count() for i in bits(s))==2*(7-len(cc)):forests.append((s,cc))
witness=[-1]*(1<<n)
for s,cc in forests:
 for m in range(1,1<<n):
  if witness[m]<0 and all((m&c).bit_count()==1 for c in cc):witness[m]=s
after=perf_counter()
survivors=[m for m in range(1,1<<n) if witness[m]<0]
for m in range(1,1<<n):
 a=[v|((1<<n) if m&(1<<i) else 0) for i,v in enumerate(adj)]+[m]
 s=witness[m]
 if s>=0:assert tree(a,s|(1<<n))
 else:assert all(not tree(a,s|(1<<n)) for s in S7)
S8=[sum(1<<i for i in s) for s in combinations(range(n),8)]
assert all(not tree(adj,s) for s in S8)
counts={i:sum(m.bit_count()==i for m in survivors) for i in range(1,15)}
print(json.dumps({'survivors':survivors,'count_by_degree':counts,'forests':len(forests),'scan_s':after-t,'verify_s':perf_counter()-after,'tree7':sum(tree(adj,s) for s in S7),'tree8_core':0,'witness':witness}))
```

### layers.py

```python
import json,itertools,time
T=time.perf_counter();r=json.load(open('core.json'))
adj=[sum(1<<((i+d)%14) for d in [1,4,7,10,13]) for i in range(14)]
def gsize(S):
 e=sum((adj[i]&S).bit_count() for i in range(14) if S>>i&1)//2
 cs=[]
 while S:
  X=S&-S;C=X
  while X:
   j=(X&-X).bit_length()-1
   X^=1<<j
   U=adj[j]&S&~C
   C|=U;X|=U
  cs.append(C);S^=C
 return e,cs
cert={}
fs=[]
for I in itertools.combinations(range(14),6):
 s=sum(1<<i for i in I);e,c=gsize(s)
 if e==6-len(c):fs.append((s,c))
for m in r['survivors']:
 for s,c in fs:
  if all((m&a).bit_count()==1 for a in c):
   cert[m]=s;break
missing=list(set(r['survivors'])-set(cert))
# Separate direct edge+DFS checks of every rooted witness.
def tree(M,S):
 a=adj+[M];a=[v|((1<<14) if (M>>i)&1 else 0) for i,v in enumerate(adj)]+[M]
 idx=[i for i in range(15) if (S>>i)&1]
 if sum((a[i]&S).bit_count() for i in idx)!=2*(len(idx)-1):return False
 seen={idx[0]}; todo=[idx[0]]
 for u in todo:
  for v in idx:
   if (a[u]>>v)&1 and v not in seen: seen.add(v);todo.append(v)
 return len(seen)==len(idx)
assert len(r['survivors'])==1970 and min(m.bit_count() for m in r['survivors'])==6
assert missing==[16383]
assert all(tree(m,s|(1<<14)) for m,s in cert.items())
assert all(not tree(16383,sum(1<<i for i in I)|(1<<14)) for I in itertools.combinations(range(14),6))
I=(0,2,5,8,11)
assert all(not ((adj[u]>>v)&1) for u,v in itertools.combinations(I,2))
print(json.dumps(dict(hits=len(cert),total=len(r['survivors']),missing=missing,s=time.perf_counter()-T,cert=cert)))
```
