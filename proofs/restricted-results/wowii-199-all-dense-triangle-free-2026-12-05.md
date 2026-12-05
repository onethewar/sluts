# WOW II 199 for all triangle-free graphs of minimum degree greater than one-third of their order

Founding research direction: BUGZ. AI-assisted derivation and internal audit: ChatGPT. Recorded 2026-12-05T16:32:29.769Z UTC (not independently notarized).

**Theorem.** Let G be a connected triangle-free graph, n=|V(G)|≥2, with minimum degree δ>n/3. If its largest induced-tree order t satisfies t≤κ+2, where κ is vertex connectivity, then G has a Hamiltonian path. Maximality is not required. In fact the same conclusion holds under the stronger-in-scope degree-only sufficient condition Δ≤δ+1, where Δ is the maximum degree.

This is a restricted proof of [Written on the Wall II, Conjecture 199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), not a proof of the full conjecture.

## 1. The tree premise forces a degree balance

The neighbors of a maximum-degree vertex are independent, so their induced graph together with the center is a star of order Δ+1. Thus
```
Δ+1 ≤ t ≤ κ+2 ≤ δ+2,
```
and Δ≤δ+1. The inequality κ≤δ follows by deleting the neighbors of a minimum-degree vertex, with the complete-graph case using its usual convention.

## 2. An independent set cannot be too large

Suppose I is independent and put a=|I|. Count the edges between I and its complement. Every vertex of I sends all its edges across. With Δ≤δ+1,
```
δa ≤ e(I,V−I) ≤ (δ+1)(n−a),
δ(2a−n) ≤ n−a.
```
If 2a−n≥2, the left side is at least 2δ>2n/3, whereas the right side is at most n/2. This is impossible. Thus α(G)≤floor((n+1)/2).

## 3. A spanning path

**Nonbipartite case.** The 5-cycle is immediate. Otherwise use [Brandt's dense triangle-free cycle theorem](https://doi.org/10.1007/978-1-4614-7254-4_7). For a nonbipartite triangle-free graph other than the 5-cycle with δ>n/3, its circumference is min{n,2(n−α)}. Our bound makes this at least n−1. A spanning cycle gives a spanning path. If the cycle has exactly n−1 vertices, the remaining vertex has a neighbor on the cycle because its degree is positive. Begin the path at that vertex and traverse the cycle from its neighbor, omitting the closing edge.

**Bipartite case.** The part sizes differ by at most one, since each part is an independent set of size at most floor((n+1)/2). If they match, each size is a=n/2 and δ>a/2. If they differ, let a be the larger size, add a dummy vertex to the smaller part, and join it to the entire larger part. In this balanced auxiliary graph the minimum degree is still at least δ>(2a−1)/3≥a/2 for a≥2. The n=2 case is immediate.

For completeness, a balanced bipartite graph with a≥2 in each part and minimum degree >a/2 has a spanning cycle, by the standard bipartite degree-sum argument (see [Moon and Moser](https://doi.org/10.1007/BF02759704)). Here is the short closure proof. Add any missing cross-edge xy. If a spanning cycle using xy exists after addition, removing xy gives an old spanning path in the order x=x₁,y₁,x₂,y₂,…,xₐ,yₐ=y. The sets of indices j for which xyⱼ exists and for which xⱼy exists intersect because their sizes sum to more than a. Using both edges at such an index closes a spanning cycle: go from x along the old path to xⱼ, jump to y, then follow the old path backward to yⱼ and return to x. Every edge in this cycle was present before addition. Fill in the missing cross-edges, use a spanning cycle of the resulting complete bipartite graph, then undo the additions using this argument. If a dummy vertex was added, remove it from the spanning cycle to obtain the required path in G.

## Scope, controls and credit

The removal of the maximality assumption is substantive: the 10-vertex crown graph K₅,₅ minus a perfect matching is not maximal triangle-free, and has δ=Δ=κ=4 and t=5. It lies in the theorem's domain and satisfies the original premise. The near-regularity condition cannot be weakened to Δ≤δ+2 as a sufficient condition by this claim: Kₘ,ₘ₊₂ for m≥3 is dense and triangle-free, has degree spread two, and has no spanning path by alternation. It does not satisfy the original tree premise.

Internal exhaustive controls enumerated all 139,728 labeled triangle-free graphs on 2–7 vertices in 873 ms locally. The 71/71 graphs meeting the strict degree threshold and near-regularity passed an independent exact path subset DP; the separately checked crown example passed as well. This is not a claim about experimental coverage at larger orders. The use of Brandt and Moon–Moser is prior art; the combination with the induced-star and degree-sum reductions is credited here as a BUGZ-directed derivation. Novelty and external review are not certified. The low-degree and non-triangle-free parts of WOW II 199 remain outside this proof. No prize claim.

Audit code (copy into a JavaScript runtime):

```js
function audit() {
 const started=Date.now(), totals=[];
 function examine(A,requireK=false){
  const n=A.length,all=(1<<n)-1,pop=new Uint8Array(all+1);
  for(let m=1;m<=all;m++)pop[m]=pop[m>>1]+(m&1);
  const deg=A.map(a=>pop[a]),delta=Math.min(...deg),Delta=Math.max(...deg);
  if(3*delta<=n||Delta>delta+1)return null;
  let alpha=0,tree=1,kappa=n-1,missing=false;
  for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(!(A[i]>>j&1)&&!(A[i]&A[j]))missing=true;
  for(let m=1;m<=all;m++){
   let independent=true;
   for(let b=m;b;b&=b-1)if(A[31-Math.clz32(b&-b)]&m){independent=false;break;}
   if(independent)alpha=Math.max(alpha,pop[m]);
   if(requireK){let f=m&-m,t=f,e=0;while(f){const b=f&-f;f^=b;const u=A[31-Math.clz32(b)]&m;e+=pop[u];f|=u&~t;t|=u;}
    if(t!==m)kappa=Math.min(kappa,n-pop[m]);else if(e===2*(pop[m]-1))tree=Math.max(tree,pop[m]);}
  }
  const mask=new Uint16Array(all+1);for(let i=0;i<n;i++)mask[1<<i]=1<<i;
  for(let m=1;m<=all;m++)for(let ends=mask[m];ends;ends&=ends-1){const b=ends&-ends;for(let s=A[31-Math.clz32(b)]&~m;s;s&=s-1){const c=s&-s;mask[m|c]|=c;}}
  if(!mask[all]||2*alpha>n+1)throw Error(JSON.stringify({A,delta,Delta,alpha}));
  return {delta,Delta,alpha,hasPath:!!mask[all],nonmaximal:missing,tree:requireK?tree:null,kappa:requireK?kappa:null};
 }
 for(let n=2;n<=7;n++){
  const A=Array(n).fill(0),E=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)E.push([i,j]);
  const row={n,triangleFree:0,eligible:0,nonmaximal:0,passed:0};
  function rec(k){if(k===E.length){row.triangleFree++;const r=examine(A);if(r){row.eligible++;row.nonmaximal+=+r.nonmaximal;row.passed+=+r.hasPath;}return;}
   rec(k+1);const [i,j]=E[k];if(A[i]&A[j])return;A[i]^=1<<j;A[j]^=1<<i;rec(k+1);A[i]^=1<<j;A[j]^=1<<i;}
  rec(0);totals.push(row);
 }
 const crown=Array(10).fill(0);
 for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(i!==j){crown[i]|=1<<(j+5);crown[j+5]|=1<<i;}
 const crownAudit=examine(crown,true);
 if(!crownAudit.nonmaximal||crownAudit.tree>crownAudit.kappa+2)throw Error("crown witness");
 return {totals,crownAudit,wallMs:Date.now()-started};
}
console.log(audit());
```
