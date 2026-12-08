# A sharp six-neighbor packing bound over the WOW II #199 circulant
Founding research direction: BUGZ. AI-assisted proof and exact replay. 2026-12-08 UTC; exact time in the cycle replay.

## Statement
Let G be a finite simple graph containing induced H=C14(1,4,7) and no induced eight-vertex tree. In any independent family of vertices outside H, at most five can have exactly six neighbors in H. Five is sharp even among 5-connected graphs. If every vertex in the independent family has at least six core neighbors, there are at most ten vertices in the family. Consequently, in the [joint merged path-cover reduction](https://github.com/onethewar/sluts/blob/ca3c7ad4b8bf9b8d30e0daf25e9086c36f71e18b/proofs/restricted-results/wowii-199-c14-minimum-seven-neighborhoods-2026-12-08.md), the ten-path cap persists after dropping the minimum allowed nonempty attachment degree from seven to six. This does not claim the six-neighbor Hamiltonicity conclusion by itself.

## Six-neighbor rigidity
For a mask A⊂V(H) to occur, it must avoid intersecting every component of an induced seven-vertex forest in exactly one vertex. This condition is necessary and sufficient for the core plus one attachment to avoid an eight-tree involving that attachment: each component must meet the attachment to connect, and a second hit would create a cycle. The exact forest scan and independent literal BFS give exactly 14 admissible size-six masks, the shifts S_j=j+{0,1,2,5,8,11} in Z/14. Every one has core cut size 20.

Two independent vertices bearing S_i,S_j are incompatible if j−i is 0, ±1, ±4 or 7. Indeed shift to i=0 and reflect the pair of indices by interchanging the two vertices and translating if necessary, so only relative differences 0,1,4,7 need certificates. Append the two outside vertices to the following respective six core vertices:
* 0: {2,3,4,6,9,12}
* 1: {0,3,5,6,8,11}
* 4: {0,2,3,5,8,11}
* 7: {0,2,3,5,8,11}
In each case, the resulting induced graph has seven edges and is connected. Thus all mask labels in the family are distinct and their labels form an independent set in H. The independence number of H is five, by [the established outer-layer proof](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), or the direct six-set scan below. Sharp example: add five independent outside vertices with labels {0,2,5,8,11} and no additional edges. The literal 19-vertex replay checks all eight-subsets and every deletion of at most four vertices; the graph has no induced eight-tree and is 5-connected.

## A ten-path cap for mixed degrees
The previous [singleton-plus-edge parity argument](https://github.com/onethewar/sluts/blob/2c78b1967d74f59c5a9a479579044381a8d0ac74/proofs/restricted-results/wowii-199-c14-ten-path-cap-2026-12-08.md) gives sum_A (|delta_H(A)|+5|A|)≤560 for any independent outside family. Size-six masks have weight 50 and every larger admissible mask has weight at least 52. At most five masks cost 50. Therefore any 11 members would cost at least 5·50+6·52=562, a contradiction. The earlier star-only bound was floor(84/6)=14. Using the weights alone would still allow 11, so the distinct six-neighbor packing constraint changes the cap.

## Verification and residual
This is a restricted result toward [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118). The literal replay below enumerates all 12,911 masks of sizes ≥6, checks all 14 relative mask shifts in literal two-vertex extensions, checks independence number and tests the sharp example. The cycle bundle contains a second component-contraction implementation of the six-mask compatibility profile. No external referee, prize claim or novelty assertion. To complete the C14 Hamiltonicity branch, analyze all eligible-edge Hall pools of size at most nine under the six-neighbor mask allowance, or replace the splice construction.

### Python 3 literal replay
```python
from itertools import combinations, combinations_with_replacement
from math import comb
from time import perf_counter
from collections import Counter
start=perf_counter()
S=[0,1,2,5,8,11]
core=[sum(1<<((i+d)%14) for d in (1,4,7,10,13)) for i in range(14)]
m=[sum(1<<((i+j)%14) for i in S) for j in range(14)]
def bits(v):
 while v:
  b=v&-v;v^=b;yield b.bit_length()-1
def graph(I):
 a=core+[m[j] for j in I]
 for k,j in enumerate(I,14):
  for v in bits(m[j]):a[v]|=1<<k
 return a
def reached(a,q):
 visible=q&-q;front=visible
 while front:
  h=0
  for v in bits(front):h|=a[v]
  front=h&q&~visible;visible|=front
 return visible==q
def tree(a,q):return sum((a[i]&q).bit_count() for i in bits(q))==14 and reached(a,q)
def masks(N,k):
 return [sum(1<<v for v in z) for z in combinations(range(N),k)]
C6=masks(14,6); C7=masks(14,7)
# Literal BFS single-vertex admissibility and cut-weight (no contraction).
bins={}
for q in range(1<<14):
 k=q.bit_count()
 if k<6:continue
 a=core+[q]
 for v in bits(q):a[v]|=1<<14
 if not any(tree(a,(1<<14)|t) for t in C7):
  cut=sum((core[v]&~q).bit_count() for v in bits(q))
  bins.setdefault(k,[]).append((q,cut))
assert {q for q,_ in bins[6]}==set(m)
spectrum=[(k,len(bins[k]),min(c for _,c in bins[k])) for k in sorted(bins)]
assert min(5*k+c for k,v,c in spectrum if k>=7)==52
assert all(c==20 for q,c in bins[6])
print('admissible',spectrum)
# All rotation distances, including repeated masks, on actual two-vertex graphs.
res=[]
for j in range(14):
 a=graph([0,j]); hits=[s for s in C6 if tree(a,s|(3<<14))]
 assert bool(hits)==(j in {0,1,4,7,10,13})
 res.append((j,len(hits)))
print('rotation-class tree counts',res)
assert sum(not any(core[a]>>b&1 for a,b in combinations(z,2)) for z in combinations(range(14),6))==0
J=[0,2,5,8,11];a=graph(J);ALL=(1<<len(a))-1
assert not any(tree(a,z) for z in masks(19,8))
assert all(reached(a,ALL^z) for k in range(5) for z in masks(19,k))
print('sharp fixture',comb(19,8),'8-sets;',sum(comb(19,k) for k in range(5)),'vertex deletionsets')
print('elapsed',perf_counter()-start)
```
