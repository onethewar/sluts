from refine import optimal, saving
from verify import P, peel_core, witness
from collections import Counter
from math import prod
from random import Random
import json

def main():
    rng=Random(7082026);C=Counter();examples=[];maxstates=0
    for i in range(600):
        pool=[2,3,5,7,11] if i%2==0 else [3,5,7,11,13]
        vals=set();target=rng.randint(4,12)
        while len(vals)<target:
            ps=rng.sample(pool,rng.randint(2,3));a=prod(p**(rng.randint(1,2) if p<=5 else 1) for p in ps)
            if a<=5000:vals.add(a)
        A=sorted(vals);M=max(A);W=P.make_schedule(A,rng);R=sum(len(P.fac(a)) for a in A)
        core,order=peel_core(W,M)
        if not core:starts=(0,rng.randrange(1,10**6),rng.randrange(10**8,10**9))
        else:starts=(0,1234567,987654321)
        S,so,sv=optimal(W,M,'S')
        F=Counter(a for a in A if len(P.fac(a))>=2)
        T,to,tv=optimal(F,M,'S');assert saving(T)>=saving(S)
        C['schedules']+=1;C['partial_2n']+=R-saving(S)<=2*len(A);C['full_2n']+=R-saving(T)<=2*len(A)
        C['full_search_states']+=tv;maxstates=max(maxstates,tv);C['full_strict_gain']+=saving(T)>saving(S)
        C['full_savings']+=saving(T);C['partial_savings']+=saving(S)
        C['full_bound_le_n_plus_1']+=R-saving(T)<=len(A)+1
        C['full_bound_le_n_plus_2']+=R-saving(T)<=len(A)+2
        for x in starts:witness(A,T,{},to,x);C['direct']+=1
        if R-saving(S)>2*len(A) and len(examples)<5:examples.append(dict(A=A,W=dict(W),partial=S,full=T,order=to,partial_bound=R-saving(S),full_bound=R-saving(T)))
    print(json.dumps(dict(counts=C,max_states_per_input=maxstates,examples=examples),indent=2))
if __name__=='__main__':main()