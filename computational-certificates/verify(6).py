from itertools import product, combinations
from collections import Counter
from pathlib import Path
import csv, json, hashlib
P=Path(__file__).resolve().parent

def subset(a,b): return a&b==a

def atlas(n,F):
    top=(1<<n)-1; F=sorted(set(F),key=lambda x:(x.bit_count(),x)); bottom=F[0]
    assert top in F and all(a&b in F for a in F for b in F)
    cl=[]
    for s in range(top+1):
        v=top
        for a in F:
            if subset(s,a): v &= a
        cl.append(v)
    edges=set(); direct=set(); skips=zero=0
    lo={bottom:0}; hi={bottom:0}
    for a in F:
        cand={cl[a|(1<<i)] for i in range(n)}-{a}
        for b in cand:
            if not any(c!=b and subset(c,b) for c in cand): edges.add((a,b))
        for b in F:
            if a!=b and subset(a,b) and not any(c!=a and c!=b and subset(a,c) and subset(c,b) for c in F): direct.add((a,b))
        for i in range(n):
            b=cl[a|1<<i]
            if b==a: zero+=1
            elif (a,b) not in edges: skips+=1
    assert edges==direct
    for b in F[1:]:
        pred=[a for a,c in edges if c==b]
        lo[b]=1+min(lo[a] for a in pred); hi[b]=1+max(hi[a] for a in pred)
    exchange=True
    for s in range(top+1):
        for i in range(n):
            for j in range(n):
                if cl[s|1<<i]>>j&1 and not cl[s]>>j&1 and not cl[s|1<<j]>>i&1: exchange=False
    assert exchange==(skips==0)
    return cl,edges,zero,skips,all(lo[b]==hi[b] for b in F),exchange,lo[top],hi[top]

def run():
    rows=[]; summary=Counter(); example=None; nongraded=None
    n=4; top=15
    for m in range(1<<top):
        F=[s for s in range(top) if m>>s&1]+[top]; fs=set(F)
        if not all(a&b in fs for a in F for b in F): continue
        cl,edges,z,sk,graded,exchange,lo,hi=atlas(n,F)
        span=[s for s in range(16) if cl[s]==top]
        fail=0
        for costs in product(range(1,4),repeat=n):
            opt=min(sum(costs[i] for i in range(n) if s>>i&1) for s in span)
            s=0; gc=0
            for i in sorted(range(n),key=lambda i:(costs[i],i)):
                if cl[s|1<<i]!=cl[s]: s|=1<<i; gc+=costs[i]
            assert cl[s]==top and gc>=opt
            if gc!=opt:
                fail+=1
                if example is None and len(F)<=5 and cl[0]==0: example={'closed_sets':F,'costs':costs,'greedy':gc,'optimal':opt,'selected_mask':s}
        assert not exchange or fail==0
        if not graded and nongraded is None and cl[0]==0: nongraded={'closed_sets':F,'shortest':lo,'longest':hi}
        summary.update(systems=1,closed_states=len(F),covers=len(edges),singleton_probes=n*len(F),zero_probes=z,jump_probes=sk,cover_probes=n*len(F)-z-sk,graded=int(graded),exchange=int(exchange),cost_cases=81,greedy_failures=fail,systems_with_failure=int(fail>0),nonexchange_no_failure=int(not exchange and fail==0))
        rows.append([m,len(F),len(edges),z,sk,int(graded),int(exchange),lo,hi,fail])
    with (P/'closure_systems.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['family_mask','closed_states','covers','redundant_probes','jump_probes','graded','exchange','shortest_maximal_chain','longest_maximal_chain','greedy_failures_of_81']);w.writerows(rows)
    # additional concrete families, obtained by independent generators
    fams=[]
    fams.append(('Boolean subsets',6,list(range(64))))
    # span as subset of 7 nonzero vectors in F2^3, enumerated by all generators
    F=set()
    for m in range(128):
        s={0}
        for i in range(7):
            if m>>i&1:s|={x^(i+1) for x in s}
        F.add(sum(1<<(x-1) for x in s if x))
    fams.append(('Binary subspaces F2^3',7,F))
    # graph connectivity closure, complete graph on four vertices
    ed=list(combinations(range(4),2)); F=set()
    for m in range(64):
        p=list(range(4))
        def root(x):
            while p[x]!=x:x=p[x]
            return x
        for i,(a,b) in enumerate(ed):
            if m>>i&1:p[root(a)]=root(b)
        F.add(sum(1<<i for i,(a,b) in enumerate(ed) if root(a)==root(b)))
    fams.append(('Network connectivity partitions',6,F))
    # all divisors of 360 = 2^3 * 3^2 * 5: prefixes of three chains
    F=[((1<<a)-1)|(((1<<b)-1)<<3)|(((1<<c)-1)<<5) for a,b,c in product(range(4),range(3),range(2))]
    fams.append(('Divisor lattice of 360',6,F))
    # prerequisite diamond plus independent node
    F=[s for s in range(32) if all(not(s>>j&1) or s>>i&1 for i,j in [(0,1),(0,2),(1,3),(2,3)])]
    fams.append(('Prerequisite ideals',5,F))
    concrete=[]
    for name,n,F in fams:
        cl,e,z,sk,g,x,lo,hi=atlas(n,F)
        concrete.append(dict(name=name,ground_elements=n,states=len(F),covers=len(e),zero=z,jump=sk,graded=g,exchange=x,shortest=lo,longest=hi))
    out=dict(summary=dict(summary),counterexample=example,nongraded=nongraded,concrete=concrete)
    (P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()
