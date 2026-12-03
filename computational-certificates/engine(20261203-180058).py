import itertools as it, functools as ft, random, time, datetime, json, heapq
INF=10**9
@ft.lru_cache(None)
def ext(S,v): return S|frozenset(x^v for x in S)
def layers(n):
    L=[{frozenset([0])}]
    for _ in range(n): L.append({ext(S,v) for S in L[-1] for v in range(1,1<<n) if v not in S})
    return L

def opt(n,L,C):
    # Independent exact minimum basis cost for each subspace by matroid greedy.
    costs={}; order=sorted(C,key=lambda v:(C[v],v))
    for row in L:
        for S in row:
            B=frozenset([0]); c=0
            for v in order:
                if v in S and v not in B: B=ext(B,v); c+=C[v]
                if B==S: break
            costs[S]=c if B==S else INF
    for row in reversed(L):
        for S in row:
            costs[S]=min(costs[S],min((costs[ext(S,v)] for v in range(1,1<<n) if v not in S),default=INF))
    return costs

def distances(n,C):
    # Independent 0/1 XOR subset dynamic programming, no repetition needed.
    d=[0]+[INF]*((1<<n)-1)
    for v,c in C.items(): d=[min(d[x],d[x^v]+c) for x in range(1<<n)]
    return d

def prune(n,C):
    # Greedy dictionary extraction; shortest-path distances computed only on retained rows.
    K={}; d=[0]+[INF]*((1<<n)-1)
    for v,c in sorted(C.items(),key=lambda z:(z[1],z[0])):
        if d[v]<=c: continue
        K[v]=c; d=[min(d[x],d[x^v]+c) for x in range(1<<n)]
    return K

def run():
    start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.perf_counter(); arity={}; profiles=[]; rng=random.Random(3726); counts=dict(weighted_models=0,targets=0,rank_one_checks=0,necessity_checks=0,pruned_rows=0,original_rows=0,strictly_improved_targets=0,brute_subset_checks=0)
    for n in range(1,7):
        L=layers(n); prev=None
        for k in range(1,n+1):
            C={v:1 for v in range(1,1<<n) if v.bit_count()<=k}; O=opt(n,L,C)
            st=arity.setdefault(k,dict(targets=0,strict_vs_previous=0,prior_cost=0,new_cost=0,rank_optimal=0,rank_one_checks=0))
            for S,c in O.items():
                rank=len(S).bit_length()-1; eligible=frozenset([0]);
                for v in S:
                    if v and v.bit_count()<=k: eligible=ext(eligible,v)
                assert (c==rank)==(eligible==S)
                st['targets']+=1; st['rank_optimal']+=c==rank; st['new_cost']+=c
                if prev is not None:
                    assert c<=prev[S]; st['strict_vs_previous']+=c<prev[S];st['prior_cost']+=prev[S]
                if rank==1:
                    v=max(S);assert c==(v.bit_count()+k-1)//k;st['rank_one_checks']+=1
            prev=O
        if n<=5:
            for trial in range(20):
                C={v:rng.randrange(1,13) for v in range(1,1<<n) if v.bit_count()==1 or rng.random()<.85}
                K=prune(n,C); orig=opt(n,L,C); small=opt(n,L,K); assert orig==small
                d=distances(n,C); assert d==distances(n,K)
                counts['weighted_models']+=1;counts['targets']+=len(orig); counts['rank_one_checks']+=len(d)-1;counts['original_rows']+=len(C);counts['pruned_rows']+=len(C)-len(K)
                for v in K:
                    # Each retained row is strictly necessary: removal worsens its rank-one target.
                    D=distances(n,{w:c for w,c in C.items() if w!=v});assert D[v]>d[v];counts['necessity_checks']+=1
                if n<=4:
                    # Exhaust all subdictionaries, verify exact optima independently via span containment.
                    best={S:INF for S in orig}; items=list(C.items()); stack=[(frozenset([0]),0)]
                    for v,c in items: stack += [(ext(S,v),cost+c) for S,cost in stack]
                    for S,c in stack: best[S]=min(best[S],c)
                    for row in reversed(L):
                        for S in row: best[S]=min(best[S],min((best[ext(S,v)] for v in range(1,1<<n) if v not in S),default=INF))
                    assert best==orig; counts['brute_subset_checks']+=len(best)
        ext.cache_clear()
    res=dict(start_utc=start,end_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),seconds=time.perf_counter()-t,arity=arity,weighted=counts)
    print(json.dumps(res,indent=2));return res
if __name__=='__main__':run()
