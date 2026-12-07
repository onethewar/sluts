# WOW II #381: support-neighborhood isolates and total domination

Founding research direction: BUGZ. AI-assisted derivation and checking. Recorded 2026-12-07T05:32:43.105Z UTC, not notarized.

The [University of Houston–Downtown catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) asks for a bound on the isolates induced by the support neighborhood of a tree. Here the bound is proved with either the open-neighborhood union or external neighborhood, taking the maximum of ambient vertex degrees among the supports. The stronger bound for the open union is sharp, and the equality cases for both neighborhood readings are classified. The arguments apply to connected simple graphs with a leaf on at least three vertices.

Two different total-domination algorithms agreed on 34,131 applicable test records (some populations overlap), including all 15,152 applicable labelled graphs through order six, 18,247 labelled trees through order seven, 720 seeded trees and twelve constructions. The same replay tested all equality classifications, with 138,797 candidate combinations and 6,719,913 coverage transitions; approximately 2.090 s in the final run. This is finite checking of deductive arguments, not proof by sampling. No claim of priority, external peer review, formal kernel checking or prize eligibility. No submission to the catalogue or any journal.

## Complete LaTeX source

```latex
\documentclass[11pt]{article}
\usepackage{amsmath,amsthm,amssymb,hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{corollary}{Corollary}
\newcommand{\gt}{\gamma_{\mathrm t}}
\begin{document}
\title{Support-neighborhood isolates and total domination}
\author{BUGZ (founding research direction)\\AI-assisted derivation, reconstruction and checking}
\date{December 7, 2026}
\maketitle
\begin{abstract}
We prove the tree inequality listed as Conjecture 381 in \emph{Written on the Wall II}. The proof works for both the union of open neighborhoods and the external neighborhood of the support set. For the open-neighborhood union we obtain a sharp stronger bound, characterize equality, and give the equality cases for the original bound under both readings.
\end{abstract}
\section{Parameters and source}
All graphs are finite, simple and connected, have order at least three, and have a leaf. A leaf has degree one; a support vertex is a neighbor of a leaf. Let $S$ be the set of support vertices, $L$ the set of leaves, and $d=\max_{s\in S}\deg_G(s)$ the maximum degree in the whole graph among support vertices. In this domain every support vertex has degree at least two, and no support is a leaf. For a vertex set $A$, let $N(A)=\bigcup_{a\in A}N_G(a)$ and $I(A)$ be the set of isolated vertices in $G[A]$. Write $H=N(S)$ and $H_{\rm ext}=H\setminus S$. A total dominating set $D$ satisfies $N(D)=V(G)$; let $g=\gt(G)$ be its minimum size. Every total dominating set contains $S$, since it must dominate every leaf.

The \href{https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html}{University of Houston--Downtown catalogue}, entry 381 (announced February 18, 2009), asks in a tree of order greater than two for $\gt(T)$ to be at least the number of isolates in the induced graph on $N(S(T))$ divided by $\Delta(S(T))-1$. We bind the denominator to ambient degrees: on the four-vertex path the maximum degree in the support-induced graph would be one, making that reading undefined on the catalogue domain. The proof below covers the two open-neighborhood conventions separately; it does not replace them by a closed neighborhood.
\section{Inequality and sharpness}
\begin{theorem}
In the stated domain,
\[
 |I(H_{\rm ext})|\le (d-1)g,
 \qquad |I(H)|\le(d-1)(g-1)+1\le (d-1)g .
\]
The stronger open-union bound is attained by a tree for all integers $d,g\ge2$.
\end{theorem}
\begin{proof}
Fix a minimum total dominating set $D$ and put $s=|S|$. For each support, at least one neighbor lies in $D$, so $|I(A)\setminus D|\le \sum_{v\in S}(\deg_G(v)-1)\le(d-1)s$ for either choice of $A$. Each selected isolate belongs to $D\setminus S$: for the external set this follows from its definition, and in the open union a support in $H$ has an adjacent support which is also in $H$. Thus $|I(A)|\le(d-1)s+(g-s)=(d-1)g-(d-2)(g-s)$. This proves the external bound.

For the open union, if $I(H)$ is nonempty, an isolate $x\in H$ has a support neighbor $v\notin H$. Hence $v$ has no support neighbor and requires a selected vertex outside $S$. Thus $g-s\ge1$, giving the strengthened inequality. If $I(H)$ is empty it holds immediately. To attain equality, take a hub $z$, adjacent to $g-1$ supports each with $d-1$ new pendant leaves. The supports are forced and are independent, so $g-1$ vertices cannot totally dominate. Adding the hub attains $g$, and $H$ is independent of size $1+(d-1)(g-1)$.
\end{proof}
\section{Equality in the open-union bound}
\begin{theorem}
For $d\ge3$, equality in $|I(H)|\le(d-1)(g-1)+1$ holds exactly when all of the following hold:
\begin{enumerate}
\item Every support has degree $d$; $S$ and $H$ are disjoint, and $H$ is independent.
\item A vertex $z\in H$ is adjacent to every support, and each member of $H\setminus\{z\}$ has exactly one support neighbor.
\item Every vertex outside $S\cup H$ is adjacent to $z$.
\end{enumerate}
In trees these are precisely the hub-and-leaves constructions above, allowing a star when there is just one support.
\end{theorem}
\begin{proof}
Equality requires $I(H)\ne\varnothing$ and, since $d-2>0$, $g-s=1$. Let $D\setminus S=\{z\}$. All capacity inequalities are tight. Thus $z\in I(H)$, every support has degree $d$ with exactly one selected neighbor, and its $d-1$ other neighbors lie in $I(H)$, with no repetitions across supports. If a support belonged to $H$, any one of those $d-1$ other neighbors would fail to be isolated in $G[H]$. Hence $S\cap H=\varnothing$. The unique selected neighbor must then be $z$, and $H$ consists entirely of the counted isolates. Total domination by $S\cup\{z\}$ forces condition 3. Conversely, under 1--3 this set is total dominating, and $S$ cannot dominate itself. Thus $g=s+1$ and the isolated set has $1+(d-1)s$ vertices.

For a tree, suppose a vertex $y$ lies outside $S\cup H$. It is adjacent to $z$. It has no neighbor in $S$ by definition of $H$. An additional neighbor in $H\setminus\{z\}$ forms a cycle through its support and $z$, and an additional neighbor outside $S\cup H$ forms a triangle with $z$. Thus $y$ is a leaf, which would make $z$ a support, contradiction. No such $y$ exists, and every non-hub neighbor of a support is a leaf. This proves the tree classification.
\end{proof}
\begin{theorem}
For $d=2$, the three-vertex path is an equality case and the four-vertex path is not. In every other graph in this domain, put $W=H\setminus L$ and $K=V(G)\setminus(S\cup L\cup W)$. Then equality holds precisely when $W$ is independent and every vertex of $K$ has a neighbor in $W$.
\end{theorem}
\begin{proof}
An adjacent pair of degree-two supports exhausts the connected graph as a four-vertex path. A support with two leaf neighbors exhausts it as a three-vertex path. Otherwise each support is joined to a unique leaf and to a unique connector in $W$, and the supports are independent. Every leaf lies in $I(H)$, and $I(H)\setminus L$ is the set $Z$ of isolates of $G[W]$.

If equality holds, the earlier capacity bound shows that every vertex of $D\setminus S$ lies in $I(H)$. For each $z\in Z$ at least one selected vertex is needed from $z$ and the leaves of its associated supports, because otherwise those supports are not dominated. These clusters are disjoint. If a connector lies in $W\setminus Z$, it cannot be selected and the leaf of at least one associated support must be selected in addition. This would force $g-s>|Z|$, contradicting equality $g=|I(H)|=s+|Z|$. Therefore $W=Z$ is independent. A vertex of $K$ has no support or leaf neighbor, so it must be dominated by a selected vertex in $W$.

Conversely, if $W$ is independent and dominates $K$, then $S\cup W$ totally dominates the graph. Every connector cluster still costs at least one selected vertex beyond $S$, so $g=s+|W|=|I(H)|$. The two exceptional paths are checked directly: $P_3$ has two isolated neighbors of its support and $g=2$; $P_4$ has $H=V(P_4)$ and no isolate.
\end{proof}
\section{Equality in the catalogue bound}
\begin{corollary}
For the open union, equality in $|I(H)|\le(d-1)g$ is possible only for $d=2$, with the preceding equality cases. For the external neighborhood, when $d\ge3$ equality in $|I(H_{\rm ext})|\le(d-1)g$ holds exactly for the tree formed by two adjacent supports each with $d-1$ pendant leaves. When $d=2$, add $P_4$ to the open-union equality cases.
\end{corollary}
\begin{proof}
The two open-union bounds differ by $d-2$. For the external neighborhood and $d\ge3$, equality forces $g=s$ and $D=S$. The capacity inequalities require each support to have degree $d$, exactly one support neighbor, and $d-1$ distinct neighbors in the external isolate set, with no repetition across supports. Every vertex outside $S$ has a support neighbor since $S$ totally dominates. Thus $G[S]$ is a disjoint union of edges and every other vertex is a pendant leaf of exactly one support. Connectivity forces one edge. The indicated tree realizes equality. In the $d=2$ case only $P_4$ can have adjacent supports; it has two external isolates and $g=2$. Otherwise the neighborhood readings coincide.
\end{proof}
\section*{Scope and reproducibility}
The catalogue implication and equality classifications are deductive. Finite checks used two different total-domination algorithms and do not substitute for the proofs. Formal kernel certification, external peer review, priority, and prize eligibility are not claimed.
\end{document}
```

## Replay (Python 3.10+, standard library)

```python
"""Source-bound #381 extremal classifiers, Python 3.10+, no packages."""
from collections import Counter, deque
from itertools import combinations, product
from heapq import heapify, heappop, heappush
import random, json, time

counts=Counter()
timings={}
cases=Counter()
examples={}
def bits(n,b):
    return (v for v in range(n) if b>>v&1)

def graph(n,edges):
    E=[0]*n
    for a,b in edges:
        E[a]|=1<<b; E[b]|=1<<a
    return E

def nbh(E,H):
    z=0
    for x in bits(len(E),H):z|=E[x]
    return z

def connected(E):
    X=1
    while True:
        Y=X|nbh(E,X)
        if X==Y:return X==(1<<len(E))-1
        X=Y

def gamma_combinations(E,S):
    n=len(E); F=(1<<n)-1; V=[i for i in range(n) if not S>>i&1]; base=nbh(E,S)
    for k in range(len(V)+1):
        for C in combinations(V,k):
            counts['combinations']+=1
            dom=base
            for v in C:dom|=E[v]
            if dom==F:return S.bit_count()+k
    raise AssertionError("no total dominating set")

def gamma_coverage(E):
    # No required support set used. BFS on covered subsets, not vertex subsets.
    F=(1<<len(E))-1; Q=deque([(0,0)]); known={0}
    while Q:
        X,d=Q.popleft()
        if X==F:return d
        for Y in E:
            counts['coverage_transitions']+=1
            Z=X|Y
            if Z not in known:
                known.add(Z);Q.append((Z,d+1))
    raise AssertionError("no total dominating set")

def check(E,kind):
    n=len(E); F=(1<<n)-1; L=sum(1<<v for v in range(n) if E[v].bit_count()==1)
    if not L or not connected(E):return None
    S=nbh(E,L); H=nbh(E,S); s=S.bit_count()
    I=sum(1<<v for v in bits(n,H) if not E[v]&H)
    deg=max(E[v].bit_count() for v in bits(n,S))
    g=gamma_combinations(E,S); assert gamma_coverage(E)==g
    assert I.bit_count()<=(deg-1)*(g-1)+1<=(deg-1)*g
    Hout=H&~S
    Iout=sum(1<<v for v in bits(n,Hout) if not E[v]&Hout)
    assert Iout.bit_count()<=(deg-1)*g
    if deg>=3:
        C=[z for z in bits(n,H) if E[z]&S==S]
        P=not H&S and H==I and all(E[v].bit_count()==deg for v in bits(n,S))
        pred=P and any(all((E[v]&S).bit_count()==1 for v in bits(n,H^(1<<z))) and (E[z]& (F&~(S|H)))==(F&~(S|H)) for z in C)
    elif n==3:
        pred=True
    elif S&H:                       # Only P4 can have adjacent supports here.
        assert n==4 and g==2 and not I
        pred=False
    else:
        W=H&~L; K=F&~(S|L|W)
        pred=all(not E[v]&W for v in bits(n,W)) and nbh(E,W)&K==K
    exact=I.bit_count()==(deg-1)*(g-1)+1
    assert pred==exact,(E,S,H,I,deg,g,pred)
    ext=Iout.bit_count()==(deg-1)*g
    if deg>=3:
        e_pred=n==2*deg and s==2 and all(E[v].bit_count()==deg and (E[v]&S).bit_count()==1 and (E[v]&L).bit_count()==deg-1 for v in bits(n,S))
    else:
        e_pred=pred or bool(S&H)
    assert ext==e_pred,(E,S,H,Iout,deg,g,e_pred)
    if ext:cases[kind+'_external_equal']+=1
    cases[kind]+=1; cases[kind+('_d2' if deg==2 else '_d3plus')]+=1
    if exact:cases[kind+'_equal']+=1
    if exact and deg==2 and n>4 and g>s+1:examples.setdefault('nonhub_d2',E)
    return exact

def prufer(code):
    n=len(code)+2;deg=[1]*n
    for x in code:deg[x]+=1
    Q=[i for i,d in enumerate(deg) if d==1];heapify(Q);edges=[]
    for x in code:
        u=heappop(Q);edges.append((x,u));deg[x]-=1
        if deg[x]==1:heappush(Q,x)
    edges.append((heappop(Q),heappop(Q)))
    return edges

if __name__=='__main__':
    start=time.perf_counter()
    for n in range(3,7):
        uv=list(combinations(range(n),2))
        for m in range(1<<len(uv)):
            counts['graph_masks']+=1
            check(graph(n,(uv[j] for j in bits(len(uv),m))), 'graphs')
    timings['graphs_s']=time.perf_counter()-start
    start=time.perf_counter()
    for n in range(3,8):
        for c in product(range(n),repeat=n-2):check(graph(n,prufer(c)),'trees')
    timings['trees_s']=time.perf_counter()-start
    start=time.perf_counter()
    rng=random.Random(38120261207)
    for n in range(8,14):
        for _ in range(120):
            check(graph(n,prufer([rng.randrange(n) for _ in range(n-2)])), 'seeded_trees')
    for d in range(2,6):
        for k in range(1,1+min(5,11//d)):
            F=[(0,s) for s in range(1,k+1)]
            for s in range(1,k+1):
                for j in range(d-1):F.append((s,k+(s-1)*(d-1)+1+j))
            G=graph(1+k*d,F)
            assert check(G,'sharp')
    timings['seeded_plus_sharp_s']=time.perf_counter()-start
    print(json.dumps(dict(suites=cases,work=counts,timings=timings,examples=examples),indent=2))
```
