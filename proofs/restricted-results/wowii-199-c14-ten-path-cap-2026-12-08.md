# A ten-path packing bound over the C14(1,4,7) core
December 8, 2026 UTC (exact preparation timestamp in the replay). Founding research direction: BUGZ; AI-assisted proof and replay.

## Statement
Let a finite simple graph G have no induced eight-vertex tree, and let H=C14(1,4,7) be an induced subgraph. There cannot be 11 independent vertices in G outside H each with at least seven neighbors in H. More generally any such independent family has size at most ten. Consequently in the [previous outer-layer reduction for Written on the Wall II #199](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), if each nonempty attachment neighborhood has at least seven core vertices, a merged path cover has at most ten paths. The cover corollary uses one nonempty endpoint per path, which can be chosen independently across paths because merged paths have no edges between their endpoints. The packing theorem itself does not assume connectivity or a path cover.

## Proof
Write A_i for the core neighbors of outside vertex i and r_v for how many A_i contain core vertex v. The induced-star obstruction gives r_v≤6, since seven of the mutually nonadjacent outside vertices plus v would induce an eight-tree. Put d_v=6−r_v.

For core edge uv, let h_uv be the number of A_i meeting {u,v} in exactly one vertex. Six such outside vertices plus u and v would induce a tree, so h_uv≤5. Since h_uv≡r_u+r_v≡d_u+d_v (mod 2), we in fact have h_uv≤4+d_u+d_v. If the latter parity is even, the bound follows from h_uv≤4; otherwise d_u+d_v≥1. Sum over the 35 edges of the 5-regular core to obtain
sum_i |delta_H(A_i)| ≤ 140+5 sum_v d_v,
where delta_H(A) is the edge cut of A. Adding 5 sum_v r_v=5 sum_i |A_i| yields the total budget
sum_i ( |delta_H(A_i)|+5|A_i| ) ≤ 140+5·84=560.

Each admissible A_i with |A_i|≥7 has |delta_H(A_i)|+5|A_i|≥52. To check this finite local fact, enumerate the 9,908 masks of sizes 7 through 14 inclusive. For each candidate A, an induced eight-tree using this single outside vertex exists exactly when some seven-vertex induced core forest has one neighbor of A in every component. Reject these masks. The resulting minimum cuts by size are as follows:

|size|7|8|9|10|11|12|13|14|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|admissible masks|44|273|616|609|308|91|14|1|
|minimum cut|17|16|15|12|11|8|5|0|

For size seven the weight lower bound is 52; larger masks give at least 56. Thus eleven outside vertices cost at least 572, exceeding 560. This proves the bound.

## Provenance, comparison, and scope
The public objective is [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf); this manuscript proves only the precisely stated packing theorem. The previous BUGZ bound used singleton incidence: 84/7=12. The new step combines single-vertex and edge obstructions using parity, charging each representative both for its cut and its incidences. Cap 12→10 (−2, 16.7% of the previous cap, not a conjecture-completion percentage). Earlier independent-path arguments and the parity-free star bound are unchanged. No assertion of priority or sharpness. The only remaining path-cover size not handled by the already-certified splice cases is ten, requiring the size-nine Hall pools or a different construction.

## Exact local replay
The following standard-library Python 3 code validates the small certificate directly. A second implementation in the cycle archive constructs the literal eight-vertex graphs and uses edge count and BFS rather than contracting the forest; its observed bins agree.

```python
"""Direct replay of the 10-path cap. No package dependencies."""
from collections import Counter
from time import perf_counter
from itertools import combinations
start = perf_counter()
V = range(14)
E = [(a,b) for a in V for b in range(a+1,14) if b-a in {1,4,7,10,13}]
assert len(E)==35 and all(sum(v in e for e in E)==5 for v in V)
forests = []
for T in map(set, combinations(V,7)):
    components = [{i} for i in T]
    for a,b in E:
        if not {a,b} <= T: continue
        sa = next(c for c in components if a in c)
        sb = next(c for c in components if b in c)
        if sa is sb: break
        components.remove(sa); components.remove(sb); components.append(sa|sb)
    else: forests.append(components)
assert len(forests) == 210
bins = []
for k in range(7,15):
    cut = Counter()
    for S in map(set, combinations(V,k)):
        if all(any(len(S&c)!=1 for c in f) for f in forests):
            cut[sum((a in S)!=(b in S) for a,b in E)] += 1
    bins.append((k,sum(cut.values()),min(cut)))
print(bins)
assert bins == [(7,44,17),(8,273,16),(9,616,15),(10,609,12),(11,308,11),(12,91,8),(13,14,5),(14,1,0)]
assert min(5*k+d for k,n,d in bins)==52
assert (4*35+5*84)//52==10
print('elapsed seconds',perf_counter()-start)
```
