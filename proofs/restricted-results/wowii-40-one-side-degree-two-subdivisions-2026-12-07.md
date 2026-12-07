# WOW II #40 for graphs with one bipartition side of degree at most two
Founding research direction: BUGZ. AI-assisted proof and executable checks. UTC record: 2026-12-07T14:33:50.008Z.

## Statement and source

DeLaViña's [WOW II, #40](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=23) asks whether every connected simple graph of order at least two satisfies
$$ f(G)\ge\left\lceil\frac{p(G)+b(G)+1}{2}\right\rceil, $$
where $f$ is the largest induced-forest order, $p$ is the minimum number of disjoint ordinary paths covering the vertices (singletons allowed), and $b$ is the largest induced-bipartite order. Write $\tau=n-f$, $\ell=n-p$ (the maximum number of edges in a spanning linear forest), and $\eta=n-b$. Then the inequality is exactly $\ell+\eta\ge2\tau+1$. The deficiency equivalence and incidence-flow context are due to [Chris Ozols's preprint](https://github.com/cozuya/wowii-conjecture-40/blob/main/paper/paper.tex). We use [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26). No priority or full-conjecture claim is made.

**Restricted theorem.** If a finite simple bipartite graph $G=(P,Q;E)$ has at least one edge and every vertex of $Q$ has degree at most two, then $\ell(G)\ge2\tau(G)+1$. The same inequality holds after any further subdivisions of its edges. In particular, this proves the conjecture on every graph formed by subdividing each edge of a nonempty loopless multigraph at least once, with arbitrary additional subdivisions, when the resulting graph is connected. The theorem itself does not require connectedness.

## Proof

1. Form the loopless multigraph $H$ on $P$ by making each two-neighbor vertex of $Q$ an edge between its neighbors; keep parallel edges distinct. Cycles in $H$ include parallel-edge digons, which correspond to four-cycles in $G$. The other vertices of $Q$ are leaves or isolates and have no effect on cycles. Thus a decycling set of $P$ in $H$ decycles $G$. Conversely take any feedback vertex set of $G$ and keep its vertices in $P$; replace each of its deleted two-neighbor vertices in $Q$ by one of its neighbors, and omit deleted leaves/isolates. This uses at most as many vertices, and if an $H$ cycle survived, its corresponding $G$ cycle would avoid the original deletion set. Hence $\tau(G)=\tau(H)$.

2. Give each $P$ vertex two clones and match the clones into $Q$. Uncloning the resulting matching gives a spanning forest of stars of length at most two, with $m$ edges if the matching is maximum. The deficiency form of Hall gives
$$m=\min_{S\subseteq P}\big(2(|P|-|S|)+|N_G(S)|\big).$$
Indeed one may fill out every represented clone pair in a maximizing deficiency set without changing its neighborhood; each filled-out set corresponds to some $S$. For each such $S$, deleting $P\setminus S$ leaves $H[S]$. Repeatedly delete a vertex on a remaining cycle in $H[S]$ until acyclic. Every deletion removes at least two distinct edges, counting multiplicities, which cannot be charged again. Thus $2\tau(H[S])\le|E(H[S])|\le|N_G(S)|$. This proves $m\ge2\tau(G)$.

3. If $m>2\tau(G)$, the clone forest suffices. If equality holds, $\tau(G)>0$ since there is an edge. Let $h$ be the number of $P$ vertices of $G$-degree at least two. There is at least one such vertex. Deleting all but one of them kills every cycle in $G$, so $\tau(G)\le h-1$. If all $h$ had two matched edges after uncloning, then $m\ge2h>2\tau(G)$, a contradiction. Pick one such vertex $u$ with fewer than two matched edges. There is an unused incident edge $uv$. Since the current component of $u$ is just $u$ and its matched leaves, $v$ is in another component; every $Q$ vertex has current forest degree at most one. Adding $uv$ preserves acyclicity and maximum degree two. The resulting linear forest has $2\tau(G)+1$ edges.

4. Under one subdivision, $\tau$ stays constant: an old decycling set still works, and a new decycling set using the fresh degree-two vertex can replace that vertex by an endpoint of the subdivided edge. The maximum spanning linear-forest size never decreases: extend a selected edge along its subdivision path, or add the fresh vertex as an isolate if the edge was not used. Iterate as needed. Since $\eta\ge0$, the same WOW II inequality follows in potentially nonbipartite subdivisions.

The four-cycle is sharp: $m=2$, $\tau=1$, and the extra edge creates a spanning path of length 3. Disjoint copies also show that the unaugmented clone matching alone can meet only $2\tau$, regardless of size. Arbitrary bipartite graphs with both side maximum degrees greater than two remain outside the proof. Within this family the proof is universal; the tests below are falsification controls, not its basis.

## Reproduction and scope

Save the block below as `check.cjs`, then run `node check.cjs` (no dependencies). One representative per multiset of right-side neighborhoods is checked for $1\le |P|\le5$, $1\le |Q|\le6$, omitting edgeless instances. This orbit reduction does not quotient left labels. Executed 88,908/88,908 constructive witnesses; 2,599,822 independent Hall-subset evaluations and the same number of one-side feedback-mask evaluations; 3,335 full both-side feedback-optimum comparisons with 707,404 masks. The extra edge was needed in 154 instances. In the run: 5.105 s tool-local computation, 1,926,376 matching search calls. Proof development time and external replication not measured. Nothing was submitted to a prize or a journal.

```js
const t=Date.now(), stats={graphs:0,hall:0,forest:0,augmented:0,strictVsClones:0,dfs:0,exactFull:0,deepMasks:0};
function check(p,A){
 let q=A.length,n=p+q;if(!A.some(Boolean))return;stats.graphs++;
 const edges=[];A.forEach((a,j)=>{for(let i=0;i<p;i++)if(a>>i&1)edges.push([i,p+j]);});
 function cyclic(list,mask){const d=Array.from({length:n},(_,i)=>i),f=i=>d[i]==i?i:d[i]=f(d[i]);for(const [u,v] of list)if((mask>>u&1)&&(mask>>v&1)){let a=f(u),b=f(v);if(a==b)return true;d[a]=b}return false}
 const pop=x=>{let m=0;while(x){x&=x-1;m++}return m};
 let tau=p;
 for(let s=0;s<1<<p;s++){stats.forest++;let v=p-pop(s);if(v<tau&&!cyclic(edges,s|(((1<<q)-1)<<p)))tau=v;}
 if(n<=8){let t=n;for(let s=0;s<1<<n;s++){stats.deepMasks++;const z=n-pop(s);if(z<t&&!cyclic(edges,s))t=z;}if(t!=tau)throw Error('mixed deletion');stats.exactFull++;}
 let hall=2*p;for(let s=0;s<1<<p;s++){hall=Math.min(hall,2*(p-pop(s))+A.filter(a=>a&s).length);stats.hall++;}
 const mat=new Int16Array(q).fill(-1);
 const rec=(j,seen)=>{stats.dfs++;for(let a=0;a<q;a++)if(A[a]>>Math.floor(j/2)&1&&!seen[a]){seen[a]=1;if(mat[a]<0||rec(mat[a],seen)){mat[a]=j;return true}}return false};
 for(let j=0;j<2*p;j++)rec(j,new Uint8Array(q));
 const L=[];for(let a=0;a<q;a++)if(mat[a]>=0)L.push([mat[a]>>1,p+a]);if(L.length!==hall||hall<2*tau)throw Error('hall');
 if(hall===2*tau){stats.augmented++;const d=new Uint8Array(n);L.forEach(([u,v])=>{d[u]++;d[v]++;});const e=edges.find(([u,v])=>d[u]<2&&!L.some(([x,y])=>u===x&&v===y));if(!e)throw Error('augmentation');L.push(e);}
 if(L.length>hall)stats.strictVsClones++;
 const d=new Uint8Array(n);L.forEach(([u,v])=>{d[u]++;d[v]++;});if(L.length<2*tau+1||cyclic(L,(1<<n)-1)||d.some(x=>x>2))throw Error('claim');}
for(let p=1;p<=5;p++){const V=Array.from({length:1<<p},(_,i)=>i).filter(i=>(i&(i-1)&((i&(i-1))-1))===0);const rec=(a,k)=>{if(a.length)check(p,a);if(a.length===6)return;for(let j=k;j<V.length;j++)rec([...a,V[j]],j);};rec([],0);}
text({...stats,ms:Date.now()-t});
```
