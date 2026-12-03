"""Exact finite binary-observation PARSE engine (unit query costs)."""
from itertools import combinations, product
from functools import lru_cache
from math import inf

def engine(n, cols, target):
    full=(1<<n)-1
    # Generate a semantic obstruction parse directly from the observation table.
    pairs=[(i,j) for i in range(n) for j in range(i+1,n) if ((target>>i)^(target>>j))&1]
    cover=tuple(sum(1<<k for k,(i,j) in enumerate(pairs) if ((c>>i)^(c>>j))&1) for c in cols)
    required=(1<<len(pairs))-1
    @lru_cache(None)
    def cover_opt(rem):
        if not rem:return 0
        pivot=rem&-rem
        return min((1+cover_opt(rem&~c) for c in cover if c&pivot),default=inf)
    @lru_cache(None)
    def tree_opt(s):
        if not(s&target) or not(s&(full^target)):return 0
        return min((1+max(tree_opt(s&c),tree_opt(s&~c)) for c in cols if s&c and s&~c),default=inf)
    na=cover_opt(required); ad=tree_opt(full)
    def tree(s):
        v=tree_opt(s)
        if v==0:return {'label':int(bool(s&target))}
        if v==inf:return {'impossible':True}
        for i,c in enumerate(cols):
            if s&c and s&~c and 1+max(tree_opt(s&c),tree_opt(s&~c))==v:
                return {'query':i,'0':tree(s&~c),'1':tree(s&c)}
    return na,ad,tree(full)

def reference(n,cols,target):
    # Independently test tuples of observations for fixed sets, and bounded-depth
    # decision tree feasibility using explicit world sets rather than bitmask DP.
    rows=[tuple((c>>i)&1 for c in cols) for i in range(n)]
    labels=[(target>>i)&1 for i in range(n)]
    m=len(cols); na=inf
    for k in range(m+1):
        for q in combinations(range(m),k):
            seen={}; ok=True
            for r,y in zip(rows,labels):
                key=tuple(r[j] for j in q)
                if key in seen and seen[key]!=y:ok=False;break
                seen[key]=y
            if ok:na=k;break
        if na!=inf:break
    @lru_cache(None)
    def feasible(worlds,k,remaining):
        if len({labels[i] for i in worlds})<=1:return True
        if not k:return False
        for j in remaining:
            a=tuple(i for i in worlds if rows[i][j]==0)
            b=tuple(i for i in worlds if rows[i][j]==1)
            if not a or not b:continue
            r=tuple(x for x in remaining if x!=j)
            if feasible(a,k-1,r) and feasible(b,k-1,r):return True
        return False
    ad=next((k for k in range(m+1) if feasible(tuple(range(n)),k,tuple(range(m)))),inf)
    return na,ad

if __name__=='__main__':
    import json,time,datetime,random
    start=time.perf_counter(); counts={'total':0,'feasible':0,'impossible':0,'adaptive_strict':0,'equal_feasible':0,'tree_world_checks':0}; example=None
    def check(n,cols,target):
        global example
        na,ad,tree=engine(n,cols,target); assert (na,ad)==reference(n,cols,target)
        counts['total']+=1
        if na==inf:counts['impossible']+=1; assert ad==inf;return
        counts['feasible']+=1
        if ad<na:
            counts['adaptive_strict']+=1
            if example is None:example={'n':n,'columns':cols,'target':target,'fixed':na,'adaptive':ad,'tree':tree}
        else:counts['equal_feasible']+=1;assert ad==na
        for i in range(n):
            node=tree;depth=0
            while 'query' in node:
                node=node[str((cols[node['query']]>>i)&1)];depth+=1
            assert node['label']==((target>>i)&1) and depth<=ad
            counts['tree_world_checks']+=1
    for cols in product(range(16),repeat=3):
        for target in range(1,15):check(4,cols,target)
    exhaustive=counts.copy()
    rng=random.Random(20261203)
    for _ in range(2000):check(8,tuple(rng.randrange(256) for _ in range(5)),rng.randrange(1,255))
    random_counts={k:counts[k]-exhaustive[k] for k in counts}
    print(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exhaustive':exhaustive,'heldout_seeded_random':random_counts,'example':example,'seconds':time.perf_counter()-start},indent=2))
