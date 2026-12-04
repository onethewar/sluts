import json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
p=Path(__file__).with_name('results.json');r=json.loads(p.read_text()); g=r['capped_gap'];V=g['V'];D=g['D'];M=len(V[0]);K=g['K']; cuts=set()
for row,d in zip(V,D):
 supp=[i for i,v in enumerate(row) if v]
 for k in range(len(supp)+1):
  for S in combinations(supp,k):
   rem=d-sum(row[i] for i in S)
   if rem>0:cuts.add((tuple(0 if i in S else min(row[i],rem) for i in range(M)),rem))
cuts=sorted(cuts); C=[a for a,d in cuts];ds=[d for a,d in cuts]
lp=linprog(np.ones(M),A_ub=-np.array(C),b_ub=-np.array(ds),bounds=(0,1),method='highs');assert lp.success
x=[F(float(z)).limit_denominator(10000) for z in lp.x]; lam=[F(float(-z)).limit_denominator(10000) for z in lp.ineqlin.marginals]
assert all(0<=z<=1 for z in x) and all(z>=0 for z in lam)
assert all(sum(v*z for v,z in zip(row,x))>=d for row,d in cuts)
dual=sum(l*d for l,d in zip(lam,ds))-sum(max(0,sum(l*row[i] for l,row in zip(lam,C))-1) for i in range(M)); assert dual==sum(x)
feasible=0
for mask in range(1<<M):
 if all(sum(row[i] for i in range(M) if mask>>i&1)>=d for row,d in zip(V,D)):
  assert all(sum(row[i] for i in range(M) if mask>>i&1)>=d for row,d in cuts);feasible+=1
r['cuts']={'count':len(cuts),'optimum':str(dual),'primal':[str(z) for z in x],'nonzero_dual':[{'row':row,'rhs':d,'weight':str(l)} for (row,d),l in zip(cuts,lam) if l], 'integer_feasible_subsets':feasible,'all_subsets_checked':1<<M};p.write_text(json.dumps(r,indent=2));print(r['cuts'])