# BUGZ — Ledger certification batch 02
Date: 2026-12-03. Founding research direction: BUGZ. AI-assisted proof development.

## Historical right-congruence (35–39)
For finite deterministic transitions T_a and observation O, define x~y iff O(T_w x)=O(T_w y) for every finite word w, including empty. This is an equivalence and is transition-stable by prepending a letter to each continuation. The quotient preserves all observations and transitions. Any deterministic observation-preserving quotient identifies only equivalent states, hence this quotient has minimum cardinality. Standard automata minimization, not claimed original.

## Adaptive identification (40–50, partial mapping)
For finite uniformly weighted candidates S and fixed deterministic binary probes with positive costs c_p, V(singleton)=0 and V(S)=min over splitting probes of c_p|S|+V(S0)+V(S1), with infinity for no feasible tree. Decompose at root and induct on |S|. Standard decision-tree optimization. Economic stopping criterion (46) and other specific claims require separate audit.

## Regression
Executed ledger_audit.py (4096), primacy_kernel.py (23236), gpe_parse.py (168000), umie_history.py (498028 pair checks plus 156036 transition checks), anie_bounds.py (255000 lower-bound checks plus 16000 policy evaluations). Primary total 948360. All assertions passed. Bounded optimizer took 0.21794s vs reference 0.15107s, despite 24556 vs 79304 states. No speedup claimed.

## New executable quotient compiler test
Exhaustive 5832 systems: three states, binary observation, two arbitrary self-maps. 17496 pair checks, 34992 transition checks, 17496 observation checks, all passed. Independent pair-graph reachability checks distinguishability against partition refinement. Reproduction:
```python
from itertools import product, combinations
from collections import deque
F=list(product(range(3),repeat=3))
for o in product(range(2),repeat=3):
 for fs in product(F,repeat=2):
  p=o
  while True:
   d={}
   q=tuple(d.setdefault((p[i],*(p[f[i]] for f in fs)),len(d)) for i in range(3))
   if q==p: break
   p=q
  reps=[p.index(i) for i in range(len(set(p)))]
  for i in range(3):
   assert o[reps[p[i]]]==o[i]
   for f in fs: assert p[f[reps[p[i]]]]==p[f[i]]
  for a,b in combinations(range(3),2):
   seen={(a,b)}; todo=[(a,b)]
   for x,y in todo:
    for f in fs:
     z=(f[x],f[y])
     if z not in seen: seen.add(z);todo.append(z)
   assert (p[a]==p[b])==all(o[x]==o[y] for x,y in seen)
```
New test total 69984 assertions. Four reviewed theorem families across batches 01–02; global minimality and complete 66-entry audit not established. No Lean certification, external review, new public open-problem resolution or originality claim.
