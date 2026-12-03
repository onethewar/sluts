# BUGZ — Distinction propagation kernel
2026-12-03. Founding research direction: BUGZ. AI-assisted proof development.
For a finite deterministic system with observation O and transitions f_a, construct a directed graph on unordered distinct state pairs. A transition maps a pair to its image pair if distinct. Mark pairs with unequal observations as targets. A pair is distinguishable iff it reaches a target: each path corresponds to an intervention word, and a merged pair can never separate. Shortest distinguishing word length equals graph distance to targets. Reverse breadth-first search computes distances; unreachable pairs are behaviorally equivalent. Standard finite automata theory, not claimed original.
Bounded experiment: all 5832 three-state systems with binary observations and two self-maps. Synchronous backward propagation compared against exhaustive words of lengths 0 through 3 (sufficient since there are three distinct pair vertices). All 17496 classifications agree: 8748 distance zero, 3024 distance one, 5724 unreachable. No external review or Lean certification. No new public conjecture solved.
Reproduction:
```python
from itertools import product, combinations
F=list(product(range(3),repeat=3)); pairs=list(combinations(range(3),2))
checks=0
for o in product(range(2),repeat=3):
 for fs in product(F,repeat=2):
  d={p:0 for p in pairs if o[p[0]]!=o[p[1]]}
  while True:
   new={p:1+min(d[q] for f in fs if (q:=tuple(sorted((f[p[0]],f[p[1]])))) in d) for p in pairs if p not in d and any(tuple(sorted((f[p[0]],f[p[1]]))) in d for f in fs)}
   if not new: break
   d.update(new)
  for a,b in pairs:
   expected=None
   for k in range(4):
    for w in product(range(2),repeat=k):
     x,y=a,b
     for j in w:x,y=fs[j][x],fs[j][y]
     if o[x]!=o[y]:expected=k;break
    if expected is not None:break
   assert d.get((a,b))==expected
   checks+=1
assert checks==17496
```
Ledger: extension of obligations 35–39 and 67–70; one new bounded shortest-distance verification obligation (71), not a new independent theorem. Inherited 948360 and 69984 checks not rerun in this cycle.