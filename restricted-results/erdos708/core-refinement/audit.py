from refine import optimal,saving
from verify import P,union_min,peel_core,witness
from itertools import product,combinations
from collections import Counter
from math import prod,lcm
from random import Random
import json

def partitions(xs):
    if not xs:yield ();return
    a,*rest=xs
    for p in partitions(rest):
        yield ((a,),)+p
        for i in range(len(p)):yield p[:i]+((a,)+p[i],)+p[i+1:]
def options(d):
    return [tuple(prod(b) for b in p if len(b)>1) for p in partitions([q**e for q,e in P.fac(d).items()])]

def main():
    rng=Random(708104);ncheck=0;examined=0;valid=0
    for k in range(50):
        A=set()
        while len(A)<rng.randint(3,4):
            ps=rng.sample([2,3,5,7,11],rng.randint(2,3));A.add(prod(p**rng.randint(1,2) for p in ps))
        A=sorted(A);M=max(A);W=Counter(A);T,o,_=optimal(W,M,'S');best=-1
        for selection in product(*(options(a) for a in A)):
            U=Counter(d for ls in selection for d in ls);examined+=1
            if P.peel(U,M,'union') is not None:best=max(best,saving(U));valid+=1
        assert saving(T)==best;ncheck+=1
    # Exact all-interval Hall condition on concrete core.
    A=[28,42,63,77,132,154,175];W=Counter({28:1,21:1,63:1,77:1,33:1,175:1});M=max(A)
    C,o=peel_core(W,M);assert C=={63:1,77:1,175:1}
    minima=[]
    for k in range(1,4):
        for ds in combinations(sorted(C),k):
            b,exact=union_min(M,ds);assert exact and b>=k
            minima.append(dict(moduli=ds,min_union=b,demand=k))
    # Check direct products over all phases modulo the anchor lcm. 
    # Remaining repairs depend on x but the proof works for all x.
    period=lcm(*W);assert period==69300
    for x in range(period):witness(A,W,C,o,x)
    print(json.dumps(dict(exhaustive_optimality_checks=ncheck,refinement_states_examined=examined,feasible_refinements=valid,hall_core=C,hall_minima=minima,direct_period=period),indent=2))
if __name__=='__main__':main()