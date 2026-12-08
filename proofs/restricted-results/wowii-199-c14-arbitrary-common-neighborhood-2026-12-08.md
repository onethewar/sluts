# WOW II #199: arbitrary-size equal-neighborhood cohorts around the C14 core

Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded UTC: 2026-12-08T08:03:34Z.

**Restricted theorem.** Let G be finite, simple and 2-connected with no induced eight-vertex tree and with induced H=C14(1,4,7), adjacent at cyclic differences ±1, ±4 or 7. Suppose all vertices having a nonempty proper neighborhood in H have the same neighborhood M there (or there are no such vertices). Then G has a Hamilton cycle. There is no upper bound on the number of incomplete attachments, their internal graph, or the order of G. The [full WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) asks for a Hamilton path under tree(G)−2≤κ(G); the general conjecture remains open.

## Proof

Let X be the incomplete attachment cohort. If X is nonempty, M is a nonempty proper subset of H and is admissible: if it meets every component of an induced seven-vertex core forest in exactly one vertex, adding any vertex of X would give an induced eight-vertex tree. Let t(M) be the largest order of an induced core tree that meets M exactly once. A connected core and proper nonempty M imply t(M)≥2, by taking a crossing edge. Admissibility implies t(M)≤6, since an induced tree of order ≥7 meeting M once has a connected seven-subtree containing its unique vertex in M.

If X had 8−t(M) independent vertices, adjoining these vertices to a maximizing tree would add leaves at its unique vertex in M, inducing an eight-tree. Thus α(G[X])≤7−t(M)≤5. Start with singleton paths on X and repeatedly merge any two paths with adjacent endpoints. When no merge remains, one endpoint from each path gives an independent set. Consequently X can be partitioned into p≤7−t(M) paths, all with both endpoints adjacent to every vertex of M. This handles arbitrary edges internal to X; no assertion that X itself is a clique or independent is needed.

Use this fixed core Hamilton cycle:
    0,1,2,3,4,5,6,7,8,9,13,12,11,10,0.
The finite certificate below verifies that **for every proper nonempty admissible M**, at least 7−t(M) edges of this one cycle have both endpoints in M. Therefore distinct such edges accept the p paths by splicing each into its edge. This leaves at least 14−5=9 original core edges. No X means no splices are needed.

For the other vertices use the [outer-layer structure](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md). L2 consists of cliques with disjoint port sets contained in the vertices complete to H; each clique has at least two such ports by 2-connectivity. Cover each clique with a path through two of its ports, and give remaining full ports singleton paths. Merge paths along adjacent endpoints until maximal; seven surviving paths would have independent endpoint representatives all adjacent to any one core vertex, giving an eight-star. Hence at most six paths remain, regardless of |X|. Insert them into distinct retained core edges. This visits every vertex once and closes the Hamilton cycle.

## Verification, comparisons and residual

The prior [complete six-attachment proof](https://github.com/onethewar/sluts/blob/227a546414872f2f4f159f926c59568b01efd609/proofs/restricted-results/wowii-199-c14-six-incomplete-all-neighborhoods-2026-12-08.md) covers arbitrary six-mask configurations, not arbitrary attachment count. Here a forbidden induced tree bounds the path demand per common mask, eliminating the attachment-count bound in this one-mask branch.

- 1,969/1,969 admissible proper masks; path caps 1,2,3,4,5 appear on 821,707,336,91,14 masks respectively. All 3,677/3,677 mask-and-demand witnesses reconstructed as actual cycles. A C++ scan and Python reverse-forest audit independently build admissibility. The fixed-cycle certificate has only two masks with zero capacity slack.
- For comparison, the cycle census evaluated all 8,697 Hamilton cycles of the core against all 1,969 masks (17,124,393 pairs); 8,687 met all caps. One explicit cycle suffices, and the proof neither uses nor assumes completeness of the census.
- Elapsed: C++ mask/path scan 0.009 s, independent forest plus splice audit 0.315 s, full cycle census 0.065 s, fixed-cycle certificate 0.252 s; C++ builds 0.778 and 0.542 s. Initial unsuccessful draft canceled before result, not benchmarked; other reasoning and packaging uninstrumented. No priority, external referee acceptance, prize award or full-conjecture completion claimed.
- Next: two different incomplete neighborhoods. Try joint demand from forced adjacencies of path endpoints, rather than summing independent per-mask caps and losing the available splicing budget. Also keep the general seven-attachment frontier open.

### Fixed-cycle certificate (Python 3 standard library)

Save as certificate.py and run with assertions enabled.

```python
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json
n=14;F=(1<<n)-1
edges=[(i,j) for i,j in combinations(range(n),2) if j-i in (1,4,7,10,13)]
adj=[{v for v in range(n) if tuple(sorted((u,v))) in edges} for u in range(n)]
B=lambda S:sum(1<<v for v in S)
def components(xs):
    todo=set(xs);out=[]
    while todo:
        s=[todo.pop()]
        for v in s:
            w=adj[v]&todo;todo-=w;s.extend(w)
        out.append(s)
    return out
def f(s):
    cc=components(s)
    e=sum(len(adj[v]&set(s)) for v in s)//2
    return cc if e==len(s)-len(cc) else []
forbidden=set()
for s in combinations(range(n),7):
    c=f(s)
    if c:
        outside=set(range(n))-set(s)
        for chosen in product(*c):
            m=B(chosen)
            for k in range(len(outside)+1):
                for ext in combinations(outside,k):forbidden.add(m|B(ext))
A=set(range(1,F))-forbidden
T={k:[B(s) for s in combinations(range(n),k) if len(f(s))==1] for k in range(2,7)}
cap={m:7-max(k for k,ts in T.items() if any((t&m).bit_count()==1 for t in ts)) for m in A}
assert len(A)==1969
p=(0,1,2,3,4,5,6,7,8,9,13,12,11,10)
assert set(p)==set(range(n))
pairs=list(zip(p,p[1:]+p[:1]))
assert all(v in adj[u] for u,v in pairs)
c=Counter()
for m,k in cap.items():
    s=sum(bool((m>>u&1) and (m>>v&1)) for u,v in pairs)
    assert s>=k,(m,s,k)
    c[s-k]+=1
print(len(cap),sum(cap.values()),dict(sorted(c.items())))
```
