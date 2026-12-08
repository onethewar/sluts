# A Hamilton-cycle criterion for six distinct attachment neighborhoods in the C14 branch of WOW II #199

Founding research direction: BUGZ. AI-assisted derivation and exact checks. 2026-12-08 04:03:47 UTC.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced eight-vertex tree and with an induced H=C14(1,4,7), indexed modulo 14. Suppose exactly six vertices outside H have nonempty proper neighborhoods in H, all six neighborhoods are distinct, and five of them contain the complement of a common independent five-set in H. Then G has a Hamilton cycle, with no bound on the total order of G.

The [prior five-neighborhood theorem](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md) uses an independent complement to repair one exceptional lower-mask profile. Its outer-layer reduction, using the earlier [outer-layer path construction](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), applies unchanged with six incomplete attachments: all vertices other than H and these attachments are covered by at most six disjoint paths with endpoints complete to H. It is enough to build a cycle through H and the six attachments with at least six H-edges left. The present proof treats a different, six-distinct class in the [original WOW II #199 problem](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), not the full C14 branch or the unrestricted conjecture.

## Capacity lemma

Let I be an independent five-set in H and M=V(H) minus I. A Hamilton cycle C of H has four internal edges of M and ten edges crossing I. Suppose m of the six distinct attachment neighborhoods contain M, where 3≤m≤6. Suppose the other 6−m attachments already have distinct eligible slots on C (an edge is eligible when both endpoints belong to the neighborhood). Then all six attachments can be assigned distinct slots on C.

Indeed, if r of those preassigned slots are internal edges of M, the cohort of m needs h=max(0,m+r−4) crossing slots to supplement the 4−r free internal slots. Since r≤6−m, h≤2. For h=0 use only internal edges. If h=1, at most one preassigned edge crosses I. The added-vertex sets N∩I of the cohort are distinct, so for m≥3 their union has size at least two. Select a cohort member containing an added vertex not incident with the preassigned crossing. One of the cycle edges incident with this added vertex is eligible. If h=2 there are no preassigned crossing edges. Choose two added vertices from two distinct cohort members: such representatives exist because not all but one of the distinct sets can be empty, and their union has more than one element. Since I is independent, the two vertices have disjoint incident edge sets on C, so these two slots differ. Fill the remaining places using the unused internal edges; by construction these are eligible for the rest of the cohort. Splicing into six slots leaves eight H-edges. This proves the lemma.

## Apply to five of six

The sixth attachment has an edge in its H-neighborhood. To verify this finite core assertion, for each nonempty independent mask N check that H has an induced seven-vertex forest F in which each component contains exactly one element of N. If the sixth neighborhood were N, adding its outside vertex to F would be an induced eight-vertex tree. The Python certificate below verifies all 224 nonempty independent masks. A mask of size eight or more cannot be independent because H contains the ordinary 14-cycle. This check does not assume any graph outside H.

Every edge of H lies on a Hamilton cycle of H: the cycle
`0,1,2,3,4,5,6,10,11,12,13,9,8,7,0`
has edges at all three circular distances 1, 4 and 7, and rotations move each distance to every edge of the same distance. Place the sixth attachment on one eligible edge on such a cycle, then apply the capacity lemma with m=5. The six complete-endpoint paths can use distinct retained core edges. This proves the restricted theorem.

## Reproduce the finite check

Use Python 3 with assertions enabled. The check is independent of the slot-capacity proof; there is no exhaustive search over graphs outside H.

```python
from itertools import combinations
W = range(14)
def edge(a,b):
    return (a-b)%14 in {1,4,7,10,13}
forests = []
for T in combinations(W,7):
    todo = set(T)
    components = []
    for seed in T:
        if seed not in todo:
            continue
        part, stack = {seed}, [seed]
        todo.remove(seed)
        while stack:
            x = stack[-1]
            found = {y for y in todo if edge(x, y)}
            stack.pop()
            todo -= found
            part |= found
            stack.extend(found)
        components.append(part)
    if sum(edge(a,b) for a,b in combinations(T,2)) == 7-len(components):
        forests.append(components)
assert len(forests) == 210
checked = 0
for r in range(1,8):
    for S in combinations(W,r):
        if any(edge(a,b) for a,b in combinations(S,2)):
            continue
        N = set(S)
        assert any(all(len(N & part)==1 for part in F) for F in forests)
        checked += 1
assert checked == 224
C = [0,1,2,3,4,5,6,10,11,12,13,9,8,7]
assert sorted(C) == list(W)
edges = list(zip(C,C[1:]+C[:1]))
assert all(edge(a,b) for a,b in edges)
assert {min((a-b)%14,(b-a)%14) for a,b in edges} == {1,4,7}
print("224/224 independent masks; all three edge orbits covered")
```

Scope ledger: five shared independent-complement supersets were not covered by the previous theorem when all six actual neighborhoods were distinct. They are covered here. The six-distinct branch without this sufficient condition remains open. No independent external review, sponsor submission, acceptance or award is claimed.
