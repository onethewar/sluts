# BUGZ — Instrumental exogenesis, batch 04
2026-12-03. Founding research direction: BUGZ. AI-assisted research.
For a finite deterministic system, existing behavioral equivalence partitions X. If the largest class has m elements, ceil(log2 m) unrestricted binary observations suffice by assigning distinct codes within each class. Without further interventions this is optimal given the existing behavioral class identity; with interventions it need not be optimal. For any added observation q, its behavioral distinction set is the backward reachability closure of its directly distinguished pairs. Closure distributes over unions, so minimum selection from a finite candidate library is set cover on the residual pair universe. These are standard elementary results, not claimed original.
Experiment executed: 5832 three-state systems, binary original observation, two arbitrary transformations. 3024 need zero new observations, 2776 need one, 32 need two. All 84984 pair assertions passed (5832*3 + 2808*8*3 + 32*3 = 84984). Of the one-observation solutions, 1426 systems admit a solution that is not instantaneously injective. Exhaustive word oracle through length 3 is sufficient because there are only three distinct unordered pair vertices. Two-observation fallback is injective. No external review, Lean certification, physical sensor feasibility or new public conjecture resolution.
Reproduction:
```python
from itertools import product, combinations
from collections import Counter
F=list(product(range(3),repeat=3)); P=list(combinations(range(3),2)); O=list(product(range(2),repeat=3))
def closure(o,fs):
 d={p for p in P if o[p[0]]!=o[p[1]]}
 while True:
  e=d|{p for p in P if any(tuple(sorted((f[p[0]],f[p[1]]))) in d for f in fs)}
  if e==d:return d
  d=e
def oracle(o,fs):
 d=set()
 for a,b in P:
  for k in range(4):
   for w in product(range(2),repeat=k):
    x,y=a,b
    for j in w:x,y=fs[j][x],fs[j][y]
    if o[x]!=o[y]:d.add((a,b));break
   if (a,b) in d:break
 return d
hist=Counter(); checks=0; synergy=0
for o in O:
 for fs in product(F,repeat=2):
  base=closure(o,fs); assert base==oracle(o,fs);checks+=3
  if len(base)==3:hist[0]+=1;continue
  good=[]
  for q in O:
   z=tuple(zip(o,q)); a=closure(z,fs);assert a==oracle(z,fs);checks+=3
   if len(a)==3:good.append(q)
  if good:
   hist[1]+=1
   synergy+=any(len(set(zip(o,q)))<3 for q in good)
  else:
   hist[2]+=1
   assert len(closure(tuple(zip(o,(0,0,1),(0,1,0))),fs))==3;checks+=3
assert dict(hist)=={2:32,1:2776,0:3024}
assert checks==84984 and synergy==1426
```
Ledger 72: exhaustive minimum additional binary observation classification. 73: intervention amplification existence classification. Both bounded research obligations, not independent original theorems. Prior 71 obligations and inherited benchmark records retained, not rerun.