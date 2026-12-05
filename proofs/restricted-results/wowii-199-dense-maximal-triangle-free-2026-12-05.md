# WOW II 199 for dense maximal triangle-free graphs

Founding research direction: BUGZ. AI-assisted derivation and internal audit: ChatGPT. Recorded 2026-12-05T16:01:18.884Z UTC (not independently notarized).

**Theorem.** Let G be an n-vertex maximal triangle-free graph with n ≥ 2 and minimum degree δ(G) > n/3. Let t(G) be the largest order of an induced tree. If t(G) ≤ κ(G)+2, then G has a Hamiltonian path. More precisely, any such G satisfying the premise is either complete bipartite with part sizes differing by at most one, or a balanced blow-up of an Andrásfai graph. Here maximal means no edge can be added without making a triangle, not maximum edge count.

This proves [Written on the Wall II, Conjecture 199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) on the stated graph class, not on arbitrary graphs.

## 1. The degree-plus-three obstruction for Vega blow-ups

Use the [published Vega construction, §4.1](https://doi.org/10.1002/jgt.22682), with the core Aᵢ on 0,…,3i−2 in circular labeling. The core edges are the displacements in [i,2i−1] modulo 3i−1. Write A, B, C for the consecutive core blocks [0,i−1], [i,2i−1], [2i,3i−2]. On the outside hexagon a-v-c-u-b-w-a, the pairs (a,u), (b,v), (c,w) are adjacent to all of A, B, C respectively. The extra vertex x is adjacent to a,b,c, and y is adjacent to u,v,w. There is also an edge xy. The four variants optionally delete y, core vertex 2i−1, or both. Every remaining cluster of the blow-ups considered here is nonempty.

The neighbors of c in the template are precisely x, u, v and the vertices of C. They are independent. The vertices 0,a,w induce a three-vertex path, disjoint from c and its neighborhood. Each neighbor of c sees exactly one path vertex:

| Neighbor of c | Unique path vertex it sees |
|---|---|
| x | a |
| u | 0 |
| v | a |
| any core vertex in C | w |

The hexagon and extra edges give the incidences of x and v, and the block adjacencies give u→0 and C→w. A vertex of C is not adjacent to 0 because its positive displacement from 0 lies between 2i and 3i−2. All other absent incidences in the table follow directly from the construction. Neither optional deletion changes these vertices or their incidences.

In the blow-up, choose one representative each from 0,a,w and every vertex in each neighbor cluster of c. The latter vertices are pairwise nonadjacent and each sees exactly one path representative, so they are leaves of an induced tree. If d_c is the degree of a vertex in the c cluster, this tree has d_c+3 vertices. Since κ(G) ≤ d_c, every such Vega blow-up has t(G) ≥ κ(G)+3. This exclusion does not require balanced weights, maximality, or the degree threshold.

## 2. The maximal dense class

Use the established result of Brandt and Thomassé, as stated in [Łuczak, Polcyn and Reiher, Theorem 5.1](https://onlinelibrary.wiley.com/doi/full/10.1002/jgt.22682): under the maximality and minimum-degree assumptions here, G is a proper blow-up of an Andrásfai or Vega graph. Proper means every cluster of the chosen template is nonempty. These graphs are connected. Alternatively, each component of a triangle-free graph of minimum degree δ>0 contains an edge whose endpoints have disjoint neighborhoods, so has order at least 2δ; when δ>n/3 this forbids two components.

- Section 1 excludes the Vega case.
- For an Andrásfai blow-up of rank i≥2, [the preceding induced-tree and blow-up theorem](https://github.com/onethewar/sluts/blob/152ff0a049f31ce09b6ca3f30bb21f8887fa6084/proofs/restricted-results/wowii-199-andrasfai-blowups-2026-12-05.md) forces equal cluster sizes and constructs a Hamiltonian cycle.
- The edge template A₁ gives Kₐ,ᵦ with a,b positive. Its connectivity is min(a,b); its induced trees are stars, since choosing at least two vertices from each side creates a four-cycle. Thus t=max(a,b)+1, and the premise is |a−b|≤1. Alternating the parts gives a Hamiltonian path.

This exhausts the classified graph families.

## Scope, credit and controls

The classification is due to Brandt and Thomassé. The graph templates are prior art. The new step in this program is the size d_c+3 induced-tree obstruction and its composition with the previous Andrásfai result. Literature priority, external review and formal kernel certification remain unverified.

Adding edges can destroy induced trees and create Hamiltonian paths. The result does not lift to a nonmaximal graph merely by a maximal completion. Graphs outside the degree or maximality hypothesis are not treated. No prize submission, eligibility or cash claim.

Internal controls: 380/380 template variants checked for i=2,…,96; 6,080/6,080 weighted expanded witnesses had exactly the required size and passed an independent connectivity and edge-count check (1,779,168 witness vertices in aggregate; 43.091 s locally). They corroborate the finite instances, not the universal proof.

Reproduce the checks in a JavaScript runtime, no dependencies:

```js
function vega(k,mu,nu){
const n=3*k-1,E=Array.from({length:n+8},()=>new Set()),p={a:n,b:n+1,c:n+2,u:n+3,v:n+4,w:n+5,x:n+6,y:n+7};const j=(a,b)=>{E[a].add(b);E[b].add(a);};
for(let i=0;i<n;i++)for(let d=k;d<2*k;d++)j(i,(i+d)%n);
for(let i=0;i<n;i++)for(const a of ["au","bv","cw"][Math.floor(i/k)])j(p[a],i);
const cycle="avcubw";for(let i=0;i<6;i++)j(p[cycle[i]],p[cycle[(i+1)%6]]);
for(const s of ["xa","xb","xc","xy","yu","yv","yw"])j(p[s[0]],p[s[1]]);
const remove=[];if(mu)remove.push(p.y);if(nu)remove.push(2*k-1);for(const i of remove)for(const x of E[i])E[x].delete(i);
return {E,p,V:E.map((_,i)=>i).filter(i=>!remove.includes(i))};
}
function audit() {
 const rows=[], time=Date.now(); let variantChecks=0, weightedChecks=0, coveredVertices=0;
 for(let k=2;k<=96;k++)for(let mu=0;mu<=1;mu++)for(let nu=0;nu<=1;nu++){
  const {E,V,p}=vega(k,mu,nu);
  const N=[...E[p.c]],path=[0,p.a,p.w];
  if(path.some(x=>!V.includes(x)||x===p.c||N.includes(x)))throw Error("path outside star");
  if(!E[0].has(p.a)||!E[p.a].has(p.w)||E[0].has(p.w))throw Error("path");
  if(N.some((x,i)=>N.slice(0,i).some(y=>E[x].has(y))||path.filter(y=>E[x].has(y)).length!==1))throw Error("leaf attachment");
  variantChecks++;
  for(let seed=0;seed<16;seed++){
   const w=i=>seed===0?1:1+(((i+17)*(seed+3)*1103+997*k+77*mu+nu)%11);
   const d=N.reduce((s,i)=>s+w(i),0),types=[...path,...N.flatMap(i=>Array(w(i)).fill(i))];
   const seen=new Uint8Array(types.length),queue=[0];seen[0]=1;let edgeCount=0;
   for(let j=0;j<queue.length;j++){
    const a=queue[j];for(let b=0;b<types.length;b++)if(E[types[a]].has(types[b])){edgeCount++;if(!seen[b]){seen[b]=1;queue.push(b);}}
   }
   if(types.length!==d+3||queue.length!==types.length||edgeCount!==2*(types.length-1))throw Error("expanded witness failed");
   weightedChecks++;coveredVertices+=types.length;
  }
 }
 return {variantChecks,weightedChecks,coveredVertices,wallMs:Date.now()-time};
}
console.log(audit());
```
