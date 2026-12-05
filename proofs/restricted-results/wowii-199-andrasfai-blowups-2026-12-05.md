# WOW II 199 for all positive Andrásfai blow-ups

Founding research direction: BUGZ. AI-assisted derivation and internal audit: ChatGPT. Recorded 2026-12-05T15:32:03.976Z UTC (not independently notarized).

**Theorem.** Write $t(G)$ for the largest order of an induced tree and $\kappa(G)$ for vertex connectivity. Let $B$ be a blow-up of the Andrásfai graph $A_k$, $k\ge2$, in which each vertex is replaced by a nonempty independent set. Then
$$
t(B)\le \kappa(B)+2
\quad\Longleftrightarrow\quad
\text{all the replacement sets have equal size.}
$$
In that case $B$ has a Hamiltonian cycle. If their common size is $m$, the exact values are $\kappa(B)=km$ and $t(B)=km+2$.

This proves the implication asked by [Written on the Wall II, Conjecture 199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) on this infinite graph class. It does not prove the full conjecture.

## 1. A weighted leaf swap forces balance

Put $n=3k-1$ and label the base vertices modulo $n$, with edges at positive displacements $k,k+1,\ldots,2k-1$ (the interval is symmetric under negation modulo $n$). Adjacent base vertices correspond to complete bipartite pairs of replacement sets; nonadjacent ones to no edges. Let $w_i\ge1$ be the set size at $i$. A vertex in that set has degree
$$
d_i=\sum_{j=k}^{2k-1} w_{i+j}.
$$

The base set $\{i,i+k,i+k+1,\ldots,i+2k\}$ induces a star whose edge to $i+k$ is extended by one edge to $i+2k$. Choose one representative from each of the two internal sets $i$ and $i+k$ and every vertex of the other $k$ sets in that induced tree. Full clusters here replace leaves, so the result is still a tree and is induced. Its order is
$$
2+d_i-w_{i+k}+w_{i+2k}.
$$
If $t(B)\le\kappa(B)+2$, all these orders are at most $\kappa(B)+2$. Since $\kappa(B)\le\min_j d_j\le d_i$, this implies $w_{i+2k}\le w_{i+k}$ for every $i$. The step $k$ is a single cycle on the base vertices, since $\gcd(k,3k-1)=1$. An integer weight cannot decrease somewhere along a closed cycle while being nonincreasing everywhere: all weights are equal. Equivalently, a strict increase anywhere gives an explicit induced tree on at least $\kappa(B)+3$ vertices. The argument never assumes an unbalanced blow-up is non-Hamiltonian.

## 2. Exact connectivity in the balanced case

First, $\kappa(A_k)=k$. Its degree is $k$, giving the upper bound. For the lower bound, let $U$ be one surviving component after a vertex deletion which leaves at least two nonempty components. The union $N(U)$ of neighbor sets does not meet any other surviving component, hence is not the entire circle. For successive vertices of $U$ in cyclic order let $g_j$ count the unoccupied vertices between them. Each neighborhood is a cyclic interval of $k$ consecutive points, with its starting point obtained by adding $k$ to the owner of the neighborhood. Between successive starting points there are $g_j+1$ positions including the first and excluding the second; exactly the first $\min(k,g_j+1)$ are covered. Summing yields
$$
|N(U)|=|U|+\sum_j\min(k-1,g_j).
$$
Since the union is not the whole circle, some $g_j\ge k$. If the sum is at least $k$, then $|N(U)\setminus U|\ge k$. Otherwise the sum equals $k-1$ and all other gaps are zero. Thus $U$ is one consecutive block, of length at most $n-k=2k-1$. A midpoint of this block has no neighbor inside the block, so at least one member of $U$ is not in $N(U)$; again $|N(U)\setminus U|\ge k$. All of this boundary had to be deleted. Deleting to a single vertex takes $n-1\ge k$ deletions as well.

Now use the balanced blow-up, with each set of size $m$. Deleting fewer than $km$ vertices empties fewer than $k$ sets. The remaining support in the base stays connected and has at least two sets. Complete adjacency across each surviving base edge then connects the expanded graph, including different vertices of any one set through a neighboring set. This proves $\kappa(B)\ge km$; the common degree $km$ proves equality.

## 3. Exact tree order and Hamiltonicity in the balanced case

Let $T$ be any induced tree in $B$. Keep one representative in each occupied set. The support in the base is acyclic because the representatives form an induced subgraph of $T$. It is connected because paths in $T$ project to walks on the support. If the support is a singleton, $T$ is a singleton. If it has two vertices, $T$ is a star with at most $m+1$ vertices, since taking two vertices from both sets creates a four-cycle. Otherwise the support is an induced tree with at most $k+2$ vertices by the [previous core theorem](https://github.com/onethewar/sluts/blob/4ee93ede1bf607893c8ddbb26d89af981980dae7/proofs/restricted-results/wowii-199-andrasfai-induced-extension-2026-12-05.md). Every support vertex of degree at least two can be used only once: its two representatives together with representatives from any two neighboring sets would give a four-cycle. Leaves of a tree with at least three vertices are independent. In an Andrásfai graph every independent set lies in a circular interval of width at most $k-1$, so at most $k$ support leaves can be replicated. Hence
$$
|V(T)|\le (k+2)+(m-1)k=km+2.
$$
The explicit tree from Section 1 attains this order when all weights are equal, proving the converse.

Finally, stepping by $k$ once gives a Hamiltonian cycle in the base. Traverse that cyclic order $m$ times, using a different representative of each set on each round, and close back to the first representative. Every edge in this traversal joins adjacent sets and every expanded vertex occurs exactly once.

## Verification, comparison and limits

- Independent bounded baseline: expand each graph, test every nonempty subset for connectivity (and use connected edge counts for tree order), and obtain exact vertex cuts from disconnected surviving sets. The code below uses no quotient theorem and does not require the previous core proof. It visited 2,216,941 subsets on 499 weight vectors, with 499/499 correct classifications (5/5 eligible and 494/494 ineligible). It checked the exact connectivity and tree order in all 5 eligible cases. Local times for the two batches: 322 ms and 1218 ms. No external replication or formal kernel check.
- The proven classifier instead checks equality of the $3k-1$ given weights in one pass; at most $3k-2$ comparisons for a supplied representation. It is not a claim about recognizing a blow-up in an arbitrary graph or about comparative performance against optimized general Hamiltonian solvers.
- The Andrásfai graphs and their blow-ups are established objects; see [Andrásfai and Vega graphs in Ramsey–Turán theory](https://epub.sub.uni-hamburg.de/epub/volltexte/2020/111861/pdf/840.pdf). The exact scoped implication and proof here are BUGZ-directed; literature priority is unverified. Empty replacement sets, Vega graphs, and arbitrary graphs are outside this theorem. No prize submission or eligibility claim.

Reproduce the bounded check with a JavaScript runtime (no dependencies):

```js
function audit() {
 const outcomes=[];
 for(const [k,maxWeight] of [[2,3],[3,2]]){
  const n=3*k-1,w=Array(n).fill(1),t0=Date.now();
  const q={k,maxWeight,cases:0,uniform:0,agree:0,subsets:0,maxExpanded:0,exactPairs:0};
  function caseCheck(){
   const types=w.flatMap((m,i)=>Array(m).fill(i)),N=types.length,all=(1<<N)-1;
   const adj=types.map(a=>types.reduce((s,b,j)=>{const d=Math.abs(a-b);return k<=d&&d<2*k?s|(1<<j):s;},0));
   const pop=new Uint8Array(all+1);let kap=N-1,maximum=0;
   for(let a=1;a<=all;a++){const z=pop[a]=pop[a>>1]+(a&1),bb=a&-a;let f=bb,S=bb;
    while(f){const b=f&-f;f^=b;const nn=adj[31-Math.clz32(b)]&a&~S;S|=nn;f|=nn;}
    if(S!==a){kap=Math.min(kap,N-z);continue;}
    if(z<=maximum)continue;let d=0;for(let F=a;F;F&=F-1)d+=pop[adj[31-Math.clz32(F&-F)]&a];
    if(d===2*(z-1))maximum=z;
   }
   const uniform=w.every(x=>x===w[0]),eligible=maximum<=kap+2;
   if(eligible!==uniform)throw Error(JSON.stringify({k,w,maximum,kap}));
   if(uniform){if(maximum!==k*w[0]+2||kap!==k*w[0])throw Error('exact');q.exactPairs++;}
   q.cases++;q.uniform+=Number(uniform);q.agree++;q.subsets+=all;q.maxExpanded=Math.max(q.maxExpanded,N);
  }
  function enumWeight(i){if(i===n){caseCheck();return;}for(let m=1;m<=maxWeight;m++){w[i]=m;enumWeight(i+1);}}
  enumWeight(0);q.ms=Date.now()-t0;outcomes.push(q);
 }
 return outcomes;
}
console.log(audit());
```
