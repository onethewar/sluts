from itertools import product
from random import Random
from fractions import Fraction as F
from collections import defaultdict
from scipy.optimize import linprog
import json

def run():
    rng=Random(70820261204); counts=defaultdict(int)
    for trial in range(100):
        # Each new bag meets its parent in one variable, all other variables fresh.
        bags=[(0,1,2)]; n=3
        for j in range(rng.randrange(1,5)):
            parent=rng.randrange(len(bags)); v=rng.choice(bags[parent]); bags.append((v,n,n+1)); n+=2
        weights=[tuple(rng.randint(1,3) for _ in bag) for bag in bags]
        demands=[rng.randint(1,sum(w)) for w in weights]
        allowed=[[a for a in product((0,1),repeat=len(bag)) if sum(x*y for x,y in zip(a,w))>=d] for bag,w,d in zip(bags,weights,demands)]
        # Extended LP with local distribution variables and common x marginals.
        cols=[(j,a) for j,aa in enumerate(allowed) for a in aa]; N=len(cols)+n
        eq=[]; rhs=[]
        for j,bag in enumerate(bags):
            eq.append([int(i==j) for i,a in cols]+[0]*n); rhs.append(1)
            for t,v in enumerate(bag):
                eq.append([a[t] if i==j else 0 for i,a in cols]+[-int(u==v) for u in range(n)]);rhs.append(0)
        lp=linprog([0]*len(cols)+[1]*n,A_eq=eq,b_eq=rhs,bounds=(0,1),method='highs');assert lp.success
        opt=n
        for a in product((0,1),repeat=n):
            if all(sum(a[v]*w for v,w in zip(bag,ww))>=d for bag,ww,d in zip(bags,weights,demands)):opt=min(opt,sum(a))
        assert abs(lp.fun-opt)<1e-8; counts['tree_lp_integer_comparisons']+=1
        # Exact test of gluing, with a random consistent family from two overlapping bags.
        # Include a shared separator of size two and zero probabilities on some atoms.
        atoms=list(product((0,1),repeat=4)); raw=[rng.randrange(4) for _ in atoms]
        if not sum(raw):raw[0]=1
        Z=sum(raw); left=defaultdict(F);right=defaultdict(F);sep=defaultdict(F)
        for a,w in zip(atoms,raw):
            left[a[:3]]+=F(w,Z);right[a[1:]]+=F(w,Z);sep[a[1:3]]+=F(w,Z)
        g={a:(left[a[:3]]*right[a[1:]]/sep[a[1:3]] if sep[a[1:3]] else F(0)) for a in atoms}
        assert sum(g.values())==1
        for a in product((0,1),repeat=3):
            assert sum(w for b,w in g.items() if b[:3]==a)==left[a]
            assert sum(w for b,w in g.items() if b[1:]==a)==right[a]
            counts['exact_marginal_equalities']+=2
        counts['exact_gluing_instances']+=1
    # Inconsistent cycle: equality along a path, inequality on last edge.
    for k in range(3,13):
        edges=[(i,i+1,0) for i in range(k-1)]+[(k-1,0,1)]
        assert not any(all(a[i]^a[j]==v for i,j,v in edges) for a in product((0,1),repeat=k))
        for removed in range(k):
            assert any(all(a[i]^a[j]==v for e,(i,j,v) in enumerate(edges) if e!=removed) for a in product((0,1),repeat=k));counts['proper_cycle_subset_checks']+=1
        counts['cycle_obstructions']+=1
    return dict(counts)
if __name__=='__main__':print(json.dumps(run(),indent=2))