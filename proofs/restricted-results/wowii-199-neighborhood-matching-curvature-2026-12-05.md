# An edge-matching and curvature certificate for triangle-free WOW II #199

Founding research direction: BUGZ. AI-assisted derivation and independent replay: ChatGPT.
Recorded 2026-12-05T18:03:02.158Z (UTC; not notarized).

This note transfers the induced-tree premise of [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) to polynomial-time edge-local tests and graph curvature. Optimization and curvature theorems used below are prior art. The cubic implication is a second proof of an already-reported BUGZ result, not a new closure of the conjecture. The overall conjecture and literature priority for the transfer remain unverified.

## 1. Exact edge-local induced-tree formula

Let G be connected, triangle-free, and simple, with at least two vertices. Write t for its maximum induced-tree order and k for vertex connectivity. For an edge uv put A=N(u) minus v and B=N(v) minus u. Let H be the bipartite graph of G-edges between A and B, and ν its maximum matching size. The largest induced tree using u, v and only vertices of A or B otherwise has order

    d(u) + d(v) − ν.

Indeed A and B are disjoint independent sets; each arm vertex sees its own center and not the other. A chosen cross edge would close a four-cycle through the centers. Conversely an independent selection of H-vertices yields exactly a double star. Its maximum leaf count is |A|+|B| minus the minimum cover size, which is ν by [Kőnig's theorem](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf). A minimum vertex cover supplies the explicit maximal tree by retaining its complement. This is a polynomial-time reject certificate: t≤k+2 implies ν≥d(u)+d(v)−k−2. Passing is necessary only.

The star at each vertex implies Δ≤k+1≤δ+1. If degrees differ, they are δ and δ+1 and k=δ. For equal-degree endpoints of degree d, ν≥d−2. For both endpoints of degree δ+1 the arms have a perfect matching. On a mixed edge with d(u)=d+1 and d(v)=d, ν=d−1, saturating B.

## 2. Zero-idleness Ollivier transport

For an equal-degree edge, a perfect arm matching extends by the pair vu. If one arm vertex on each side remains, pair the unmatched a with u and v with the unmatched b. This matches the full neighborhoods at distance one. For mixed degrees orient the larger endpoint as u. Every a∈A contributes mass 1/(d+1) to its matched B vertex or, for the single unmatched a, to u. From v send 1/[d(d+1)] to each of B∪{u}, filling each destination to its mass 1/d. All transfers use edges. Since neighborhoods are disjoint, no unit of probability can travel less than distance one, and the Wasserstein distance is exactly one. Thus zero-idleness curvature vanishes on every edge under the tree premise. The regular triangle-free matching connection is established in [Bhattacharya–Mukherjee](https://sites.stat.columbia.edu/sumitm/Ricci.pdf); the point here is the sufficient edge-tree premise, including mixed edges.

## 3. Lin–Lu–Yau refinement

**Equal degree d.** At idleness 1/(d+1), both measures are uniform on closed neighborhoods. Cancel common mass at u and v: rerouting an incoming and an outgoing shipment through either common vertex directly cannot increase cost by the triangle inequality. Remaining minimum cost is an assignment A→B in graph distance, divided by d+1. The [idleness-function formula](https://arxiv.org/abs/1704.04398) gives Lin–Lu–Yau curvature (d+1−c)/d, where c is the unscaled optimal cost. An arm-perfect matching gives c=d−1, hence curvature 2/d. Otherwise ν=d−2 and distances are 1, 2 or 3. The minimum c is d if some maximum arm matching leaves a pair at distance two (exactly one nonedge in an assignment of cost d); if no such pair exists, c=d+1, by using one unmatched pair at distance three and observing that two or more nonedges cost at least that much. Thus the respective curvature values are 2/d, 1/d and 0. The perfect-arm maximum agrees with [prior curvature results](https://doi.org/10.1002/jgt.22630).

**Mixed degree d+1 at u, d at v.** The [limit-free dual formula](https://arxiv.org/abs/1712.00875) writes curvature as 1−max D(f), over 1-Lipschitz f with f(u)=1 and f(v)=0, where

    D(f) = sum_A f/(d+1) − (1+sum_B f)/d.

A saturated arm matching gives sum_A f ≤ sum_B f+(d−1)+2: each matched difference is at most one and the unmatched a has f(a)≤2. Since every b∈B has f(b)≥−1, D(f)≤1−2/[d(d+1)]. Equality forces f(b)=−1 for all b, zero on matched A, and value 2 at the unmatched a. Thus equality requires a∈A at distance 3 from every b∈B. Conversely if such an a exists, it has no H edge and any saturated matching leaves it unmatched. Those values are pairwise 1-Lipschitz on {u,v}∪A∪B (within each arm set distances between distinct vertices are two). They extend to G by x ↦ min_y(f(y)+dist(x,y)). Thus equality holds exactly in the stated distance case, including vacuous B for d=1. In particular LLY curvature is never negative under the tree premise and is strictly positive on all edges incident to degree δ+1. Strict positivity on all edges in higher degrees is not established.

## 4. Second proof for the connected cubic case

By [Cushing et al., Theorem 1.1](https://doi.org/10.1080/10586458.2019.1660740), connected cubic graphs with nonnegative zero-idleness curvature are prisms and Möbius ladders. A prism with rim m≥5 has an induced tree comprising m−1 consecutive vertices of one rim and the copies of two nonadjacent vertices in that path, of order m+1≥6. For a Möbius ladder on 2m vertices, m≥5, take m consecutive cycle vertices and the opposite of an interior vertex. This also yields a tree of order m+1≥6. Both contradict t≤k+2≤5. The smaller triangle-free options are the cube, K₃,₃, and the Wagner graph, all Hamiltonian (the two prism rim paths joined by two spokes give a cycle; the ladders have their defining cycle). This reproduces the earlier cubic conclusion by transport. No higher-degree Hamiltonian-path implication is asserted.

## Replay and limits

Matching versus independent exhaustive best-arm leaves: 948,601/948,601 edge instances on 139,728 labeled triangle-free input graphs of orders 2 through 7 (including disconnected inputs for the local formula). 2,909,246 baseline partial leaf subsets, 1,435,764 matching adjacency queries, separately counted, not equivalent unit costs. Independently compute eligible graphs by vertex deletions and induced-subset tree tests. Full-transport and curvature testing passed 1369/1369 edges across 164 eligible graphs: 846/846 mixed edge checks (6 attaining the exact lower bound), 523/523 equal degree; positivity happened on this bounded set only. The dual-grid checker is exact: floor(f+θ), 0≤θ<1, preserves the integer endpoint values and unit Lipschitz constraints, and averaging it over θ recovers f. Any labels passing pairwise distances extend by the formula above. Local aggregate 6425 ms. Separate induced-subset check replayed 11/11 small triangle-free prisms/ladders over 174,645 nonempty subsets in 41 ms. No external verification, priority claim, prize award, or full conjecture solution. Edge-local necessity must be combined with global structure.

```js
const start=Date.now(), pc=x=>{let r=0;for(;x;x&=x-1)r++;return r;}, ix=x=>31-Math.clz32(x), bits=m=>{const a=[];for(;m;m&=m-1)a.push(ix(m&-m));return a;};
let graphs=0,edgeCases=0,subsetCases=0,kuhnTrials=0,eligible=0,eEdge=0,mixed=0,mixedSharp=0,allInteriors=0,positive=0;
const need=(t,s)=>{if(!t)throw Error(s);};
for(let n=2;n<=7;n++){
 const full=(1<<n)-1, G=Array(n).fill(0), E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 function con(m){let vis=m&-m,q=vis;while(q){const x=q&-q;q^=x;const a=G[ix(x)]&m&~vis;vis|=a;q|=a;}return vis===m;}
 function match(A,B,adj){const M=new Int32Array(B.length).fill(-1);let c=0;function go(a,S){for(let j=0;j<B.length;j++){if(!S[j]&&adj(A[a],B[j])){S[j]=1;if(M[j]<0||go(M[j],S)){M[j]=a;return true;}}}return false;}for(let a=0;a<A.length;a++)c+=+go(a,new Uint8Array(B.length));return c;}
 function see(){
  graphs++;const edges=[];
  for(const [u,v] of E)if(G[u]>>v&1){const Am=G[u]^(1<<v),Bm=G[v]^(1<<u),A=bits(Am),B=bits(Bm),m=A.length+B.length;let opt=0;edgeCases++;
   for(let a=Am;;a=(a-1)&Am){let blocked=0;for(let x=a;x;x&=x-1)blocked|=G[ix(x&-x)];opt=Math.max(opt,pc(a)+pc(Bm&~blocked));subsetCases++;if(!a)break;}
   const nu=match(A,B,(x,y)=>{kuhnTrials++;return G[x]>>y&1;});
   need(opt===m-nu,"double star");edges.push({u,v,A,B,nu});}
  if(!con(full))return;const D=G.map(pc),d=Math.min(...D);let k=d,T=0;
  for(let r=1;r<full;r++)if(pc(r)<k&&!con(full^r))k=pc(r);
  for(let m=1;m<=full;m++)if(pc(m)>T){let e=0;for(let x=m;x;x&=x-1)e+=pc(G[ix(x&-x)]&m);if(e===2*(pc(m)-1)&&con(m))T=pc(m);}
  if(T>k+2)return;eligible++;
  const dist=G.map((_,u)=>{const r=Array(n).fill(99);r[u]=0;const q=[u];for(let i=0;i<q.length;i++)for(const v of bits(G[q[i]]))if(r[v]===99){r[v]=r[q[i]]+1;q.push(v);}return r;});
  for(let ed of edges){let {u,v,A,B,nu}=ed;if(D[u]<D[v])[u,v,A,B]=[v,u,B,A];let a=D[u],b=D[v];
   need(a+b-nu<=k+2,"bound");eEdge++;
   const mm=(a===b?a:a*b),S=bits(G[u]).flatMap(x=>Array(mm/a).fill(x)),Q=bits(G[v]).flatMap(x=>Array(mm/b).fill(x));
   need(match(S,Q,(x,y)=>dist[x][y]===1)===mm,"transport");
   const P=[...A,...B],f=Array(n).fill(0);f[u]=1;f[v]=0;let best=-1e9;
   function labels(i){if(i===P.length){const v=a*b-b*A.reduce((s,x)=>s+f[x],0)+a*(1+B.reduce((s,x)=>s+f[x],0));best=Math.max(best,a*b-v);return;}
    const x=P[i];for(let h=Math.max(1-dist[u][x],-dist[v][x]);h<=Math.min(1+dist[u][x],dist[v][x]);h++){
     if(P.slice(0,i).some(y=>Math.abs(h-f[y])>dist[x][y]))continue;f[x]=h;labels(i+1);}}
   labels(0);const cur=a*b-best;
   need(cur>=0,"LLY nonnegative");if(cur>0)positive++;
   if(a!==b){mixed++;const far=A.some(x=>B.every(y=>dist[x][y]===3));need(cur>=2&&(cur===2)===far,"mixed equality");if(far)mixedSharp++;}
   else{allInteriors++;const near=nu===a-2&&A.some(x=>B.some(y=>dist[x][y]===2&&match(A.filter(z=>z!==x),B.filter(z=>z!==y),(r,t)=>G[r]>>t&1)===a-2));const val=nu===a-1?2:near?1:0;need(cur===a*val,"equal degree exact formula");}
  }
 }
 function rec(i){if(i===E.length){see();return;}const[u,v]=E[i];rec(i+1);if(!(G[u]&G[v])){G[u]^=1<<v;G[v]^=1<<u;rec(i+1);G[u]^=1<<v;G[v]^=1<<u;}}
 rec(0);
}
const result={graphs,edgeCases,subsetCases,kuhnTrials,eligible,eEdge,mixed,mixedSharp,allInteriors,positive,ms:Date.now()-start};
console.log(result);

console.log((()=>{const out=[];for(const type of ["prism","mobius"])for(let m=3;m<=8;m++){if(type==="prism"&&m===3)continue;const n=2*m,G=Array(n).fill(0),full=(1<<n)-1;const add=(x,y)=>{G[x]|=1<<y;G[y]|=1<<x;};if(type==="prism"){for(let i=0;i<m;i++){add(i,(i+1)%m);add(m+i,m+(i+1)%m);add(i,m+i);}}else{for(let i=0;i<n;i++)add(i,(i+1)%n);for(let i=0;i<m;i++)add(i,m+i);}
const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c;},ix=x=>31-Math.clz32(x),con=x=>{let z=x&-x,seen=z;while(z){const a=z&-z;z^=a;const next=G[ix(a)]&x&~seen;seen|=next;z|=next;}return seen===x;};
let t=0,k=3,sets=0;for(let x=1;x<=full;x++){const c=pop(x);sets++;if(c<k&&!con(full^x))k=c;if(c<=t)continue;let twice=0;for(let y=x;y;y&=y-1)twice+=pop(G[ix(y&-y)]&x);if(twice===2*(c-1)&&con(x))t=c;}out.push({type,m,n,t,k,sets});}
const got=out.filter(x=>x.t<=x.k+2).map(x=>x.type+x.m).sort().join();if(got!=="mobius3,mobius4,prism4")throw Error(got);return out;})());
```
