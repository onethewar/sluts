import networkx as nx
from itertools import combinations
import json

def gamma_brute(G):
    N=[sum(1<<u for u in G[v]) for v in G]
    full=(1<<len(G))-1
    for k in range(1,len(G)+1):
        for S in combinations(range(len(G)),k):
            z=0
            for i in S:z|=N[i]
            if z==full:return k
    raise AssertionError

def gamma_dp(G):
    def f(v,p):
        children=[f(w,v) for w in G[v] if w!=p]
        res={}
        for a in (0,1):
            for b in (0,1):
                best={0:a,1:float('inf')}
                for C in children:
                    nxt={0:float('inf'),1:float('inf')}
                    for h in (0,1):
                        for x in (0,1):nxt[h|x]=min(nxt[h|x],best[h]+C[x,a])
                    best=nxt
                res[a,b]=min(best.values()) if b else best[1]
        return res
    root=f(0,None)
    return min(root[0,0],root[1,0])

def invariants(G):
    leaves={v for v,d in G.degree if d==1}; S={next(iter(G[v])) for v in leaves}; H=G.subgraph(S)
    c=nx.number_connected_components(H); q=len(list(nx.isolates(H)))
    e2=G.subgraph([v for v,d in G.degree if d==2]).number_of_edges()
    total=0; A=0
    for d in sorted(d for _,d in G.degree):
        total+=d
        if total>G.number_of_edges():break
        A+=1
    return c,q,e2,A

counts={k:0 for k in ['trees','independent_brute','362','diameter_strengthening','365','degree2_strengthening','344','332_control','extremal_family']}
for n in range(3,15):
    for T in nx.nonisomorphic_trees(n):
        T=nx.convert_node_labels_to_integers(T); g=gamma_dp(T); c,q,e2,A=invariants(T); diam=nx.diameter(T); rad=(diam+1)//2
        if n<=11:
            assert g==gamma_brute(T); counts['independent_brute']+=1
        for name,ok in [('362',3*(g-c)>=rad+1),('diameter_strengthening',5*(g-c)>=diam+1),('365',3*(g-q)>=e2),('degree2_strengthening',3*(g-q)>=e2+1),('344',g<=A-1+c),('332_control',2*g<=n+q)]:
            assert ok,(name,n,nx.to_graph6_bytes(T,header=False),g,c,q,e2,A,diam);counts[name]+=1
        counts['trees']+=1
for e in range(1,101):
    T=nx.path_graph(5*e)
    # Every intended support retains a leaf, even at internal block joins.
    for i in range(e):
        for j in [1,3]:
            v=5*i+j
            if not any(T.degree(w)==1 for w in T[v]):T.add_edge(v,len(T))
    c,q,e2,A=invariants(T);g=gamma_dp(T);diam=nx.diameter(T) if e<=20 else max(nx.single_source_shortest_path_length(T,max(nx.single_source_shortest_path_length(T,0),key=nx.single_source_shortest_path_length(T,0).get)).values())
    assert c==2*e and g==3*e and diam==5*e-1
    counts['extremal_family']+=1
print(json.dumps({'networkx':nx.__version__,'counts':counts,'violations':0},indent=2))
