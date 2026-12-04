import networkx as nx, json
from itertools import combinations

def invariants(G):
    G=nx.convert_node_labels_to_integers(G)
    n=len(G); N=[set(G[v]) for v in range(n)]
    P={v for v in range(n) if len(N[v])==1}
    S=set().union(*(N[v] for v in P)) if P else set()
    D=next(set(c) for k in range(1,n+1) for c in combinations(range(n),k) if all(N[v].intersection(c) for v in range(n)))
    A=sum(1 for k in range(1,n+1) if sum(sorted(map(len,N))[:k])<=G.number_of_edges())
    q=sum(not (N[v]&S) for v in S)
    return N,P,S,D,A,q

def check381(N,S,D):
    assert S and S<=D
    H=set().union(*(N[v] for v in S)); I={v for v in H if not N[v]&H}
    Iext={v for v in H-S if not N[v]&(H-S)}
    d=max(len(N[v]) for v in S); g=len(D)
    assert len(I)<=len(Iext) or not I # not necessarily? I subset Iext (I disjoint S)
    assert len(Iext)<=(d-1)*g
    assert len(I)<=(d-1)*(g-1)+1
    return len(I)==(d-1)*(g-1)+1

counts=dict(atlas_graphs_with_leaves=0,atlas_sharp_equalities=0,trees=0,trees_sharp_equalities=0,conj342=0,sharp_family=0,conj315=0)
for G in nx.graph_atlas_g():
    if len(G)<3 or not nx.is_connected(G): continue
    N,P,S,D,A,q=invariants(G)
    if S:
        counts['atlas_graphs_with_leaves']+=1
        counts['atlas_sharp_equalities']+=check381(N,S,D)
    alpha=max(len(c) for k in range(len(G)+1) for c in combinations(range(len(G)),k) if all(v not in N[u] for u,v in combinations(c,2)))
    if alpha==len(P):
        for k in range(1,len(G)+1):
            for c in combinations(range(len(G)),k):
                C=set(c)
                if all(N[v]&C for v in range(len(G))) and all(any(N[v]&C=={u} for v in range(len(G))) for u in C): assert k==len(D)
        counts['conj315']+=1
for n in range(3,13):
    for G in nx.nonisomorphic_trees(n):
        N,P,S,D,A,q=invariants(G)
        counts['trees']+=1; counts['trees_sharp_equalities']+=check381(N,S,D)
        assert A>=(n+1)//2 and 2*len(D)<=n+q and len(D)<=A+(q+1)//2
        counts['conj342']+=1
for d in range(2,11):
    for g in range(2,11):
        G=nx.Graph(); G.add_node(0); D=set(range(g));
        for s in range(1,g):
            G.add_edge(0,s)
            for j in range(d-1): G.add_edge(s,(s,j))
        S={v for v in G if any(G.degree(u)==1 for u in G[v])}
        # g=2: center is itself a leaf, so actual support vertex degree d
        assert S==D-{0} and all(set(G[v])&D for v in G)
        H=set().union(*(set(G[v]) for v in S)); I={v for v in H if not set(G[v])&H}
        assert len(I)==(d-1)*(g-1)+1 and not any(set(G[s])&S for s in S)
        counts['sharp_family']+=1
print(json.dumps(counts,indent=2)); open('results.json','w').write(json.dumps(counts,indent=2)+'\n')