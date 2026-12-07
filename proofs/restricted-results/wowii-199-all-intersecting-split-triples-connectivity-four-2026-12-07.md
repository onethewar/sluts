# WOW II #199: the intersecting-triple split stratum at connectivity four

Founding research direction: BUGZ. AI-assisted proof and computational verification: ChatGPT. Recorded 2026-12-07T02:03:50.276Z (UTC, not notarized).

## Restricted theorem

Let a finite simple split graph of order at least three have clique C and independent side I. Assume every vertex of I has at least four neighbors, every clique vertex has at most three neighbors in I, and the distinct three-element neighborhoods on the clique side are pairwise intersecting. Then the graph has a Hamiltonian cycle. The proof is constructive and uses an exhaustive finite endpoint lemma with independent replay. There is no bound on the order of the graph.

In particular this settles the degree-three clique-side stratum of the split-graph cases of [DeLaViña’s WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) at connectivity four. The original conjecture asks for a Hamiltonian path when the largest induced tree has order at most connectivity plus two. A connectivity-four graph has minimum degree at least four. Two disjoint triple neighborhoods would give an induced tree on their two clique centers and six independent leaves, order eight, contradicting the order-six bound. Thus the theorem hypotheses hold on the stated stratum. Clique-side supports of size four or five and nonsplit graphs are not settled by this result.

## Reduction from an unbounded graph

If any triple exists, choose the independent neighborhood P of one such clique row u0. Then |P|=3, P meets every triple and u0 has no neighbors in J=I minus P. If no triple exists put P empty. Every clique row has at most two neighbors in J. Each X⊆J has at least 4|X| incidences into N(X), hence |N(X)|≥2|X|. Hall's theorem on two copies of each column assigns distinct clique rows to the two slots of every vertex of J. On the original graph these are disjoint two-edge paths through all of J, together with the unused clique rows as singleton paths.

Every clique vertex is currently an endpoint. In the triple case, the protected row u0 is a singleton adjacent to all three P vertices. Retain four endpoint-neighbors of each vertex of P including u0 and omit its other edges for the purpose of finding splices (they remain in the original graph). Label an endpoint by its subset of retained neighbors in P. The spared singleton has label 111 in binary. Neither endpoint of a two-edge path can have label 111: it already has a neighbor in J, so a full P label would exceed original clique-side degree three. No other constraints on endpoint labels are needed for the finite lemma.

## Finite endpoint lemma

Consider a disjoint family of paths with one protected singleton labeled 111. There are three new vertices corresponding to bits; each bit occurs at exactly four distinct physical endpoints, or equivalently at three after the protected singleton is accounted for. Labels of endpoints of two-end paths are at most 110 numerically, excluding 111. A bit can be inserted by joining different paths through two endpoints bearing that bit. The protected singleton, and any other singleton, counts once toward the degree but can keep its vertex as the outer end after its first use. All three bits can be inserted without creating a cycle.

Here is the exhaustive proof certificate. Ignore paths with no labeled endpoints. A type is a nonzero singleton mask from 1 to 7 (seven types) or an unordered pair (a,b) with 0≤a≤b≤6 and (a,b)≠(0,0) (27 types). Its three incidence counts count physical endpoints, including separate ends with identical masks. After removing the protected singleton, enumerate precisely all multisets of the 34 types whose three incidence totals are (3,3,3). This list is finite because each listed type consumes at least one of the nine residual incidences. The coefficient of x³y³z³ in the product over types of (1−x^i y^j z^k)^−1 is 9,226, recovered by a separate coefficient dynamic program in the replay. The insertion continuation depends only on these types: choose distinct paths and legal endpoints, replace both paths by the pair of their opposite ends, remove the inserted bit from all labels, and recurse on the remaining bits. A singleton's sole vertex describes both abstract slots but counts as only one physical neighbor. The first exhaustive program returns success on all 9,226 multisets.

A structurally separate verifier does not simulate insertions. It enumerates a pair of distinct physical neighbors for each new bit in fixed order, with capacity two on singleton vertices and one on each nontrivial endpoint. After contracting the initial components, reject a pair which would create a loop or cycle; this is checked with representative links and rollback. Every accepted forest expands to a vertex-disjoint union of paths: original paths plus new degree-two vertices, with no branching by capacity and no cycle by contraction. It agrees on every multiset; three intentionally impossible incidence controls fail. This verifies the bounded lemma rather than sampling unbounded graphs.

After all insertions, every vertex is covered by disjoint paths with clique ends. Join them consecutively using clique edges and close the last end to the first. If only one path remains its distinct ends close it, since at order at least three its end edge is not used in the path. If all vertices are clique vertices the clique itself gives the cycle. Taking the cycle minus one edge supplies the path required by the original conjecture.

## Comparison and measured verification

The earlier [two-column transversal result](https://github.com/onethewar/sluts/blob/8784f5b253d9d4c33143d32728eb77a9659a24e2/proofs/restricted-results/wowii-199-two-column-transversal-connectivity-four-2026-12-07.md) did not cover transversal number three. Here it is allowed without a bound on the independent side. For example, use three-support rows from the Fano lines or all triples on a five-element core, repeat rows sufficiently to meet degree four, and add as many new independent columns as desired with four or more private singleton-support rows each. Pairwise symmetric differences remain at most four, so these are examples of the original induced-tree premise and the triple transversal number is three. This differs from the baseline [Hamiltonicity theorem for 3-connected induced-four-leaf-star-free split graphs](https://doi.org/10.1016/j.disc.2022.112826), which has different hypotheses. No priority claim is made.

- Finite proof: 9,226/9,226 profiles pass. The splice replay visits 33,066 enumeration nodes and 9,515 memo states, tries 9,533 legal joins, and took 0.319 s. The forest verifier lists 9,226/9,226 by a different enumeration, visits 96,760 enumeration nodes, tries 76,142 endpoint pairs and 29,086 forest joins, and took 0.328 s.
- Literal graph reconstruction: 360/360 cycles, including 240/240 of triple transversal number three, 146,409 original cycle edges, 49,536 matching slots, 216,817 slot-adjacency scans and 1,145 splice attempts. Largest independent side: 136. Time 6.212 s for this replay. The graph examples are controls, not a substitute for the bounded exhaustive proof.
- No computational speedup over an equivalent external solver or end-to-end proof claim beyond this scope. Remaining: clique support sizes four and five at connectivity four and the unrestricted conjecture. No prize submission, verified prize solution, or payout.

Save the following as `replay.js` and run `node replay.js`. The three runs are separated and their counters are printed.

```js
(() => {
const T=Date.now(),pc=x=>(x&1)+((x>>1)&1)+((x>>2)&1),types=[];
for(let i=1;i<=7;i++)types.push({a:i,b:i,d:i,s:true});
for(let a=0;a<=6;a++)for(let b=Math.max(1,a);b<=6;b++)types.push({a,b,d:a|b,s:false});
const degree=(p,j)=>((p.a>>j)&1)+(p.s?0:((p.b>>j)&1));
const B=[1,2,4], key=(a,b)=>(Math.min(a,b)<<3)|Math.max(a,b), C=[], all=new Map();let states=0, transitions=0;
function find(paths,left){
 if(!left)return true;
 const k=left+";"+paths.join();if(all.has(k))return all.get(k);
 states++;
 const aset=paths.map(p=>[p>>3,p&7]);for(const m of B)if(left&m){
 const l=left^m;
 for(let i=0;i<aset.length;i++)for(let j=i+1;j<aset.length;j++){
  const q=aset[i],r=aset[j];
  for(let u=0;u<2;u++)if(q[u]&m)for(let v=0;v<2;v++)if(r[v]&m){
   transitions++;const rest=aset.filter((_,k)=>i!==k&&j!==k).map(([a,b])=>key(a&l,b&l));rest.push(key(q[1-u]&l,r[1-v]&l));const pp=rest.filter(Boolean).sort((a,b)=>a-b);
   if(find(pp,l)){all.set(k,true);return true;}
  }
 }
 }
 all.set(k,false);return false;
}
let frames=0,failed=0,enumNodes=0;
function get(lo,d,ch){enumNodes++;if(!d.some(Boolean)){
 frames++;const p=[63,...ch.map(t=>key(t.a,t.b))].sort((a,b)=>a-b);
 if(!find(p,7)){failed++;C.push(ch.map(t=>[t.s?"S":"P",t.a,t.b]));}return;
}
for(let i=lo;i<types.length;i++){const t=types[i],e=d.map((v,j)=>v-degree(t,j));if(e.some(v=>v<0))continue;get(i,e,[...ch,t]);}
}
get(0,[3,3,3],[]);
if(failed!==0||frames!==9226)throw Error("splice exhaustion");const result={frames,failed,enumNodes,states,transitions,C,ms:Date.now()-T};console.log({...result,C:C.slice(0,30)});
})();

(() => {
const T=Date.now(), R=[], one=[1,2,4], bit=(m,j)=>(m>>j)&1;
for(let m=1;m<=7;m++)R.push([m]);
for(let j=0;j<7;j++)for(let i=0;i<=j;i++)if(i||j)R.push([i,j]);
const v=R.map(r=>one.map((_,j)=>r.reduce((s,m)=>s+bit(m,j),0)));
let frames=0,enumNodes=0,pairAttempts=0,edges=0,negative=0;
function verify(types){
 const rows=[],cap=[],parent=[];
 const neigh=[[],[],[]];
 for(let j=0;j<types.length;j++)for(const m of types[j]){
   const t=rows.length;rows.push(j);cap.push(types[j].length===1?2:1);
   for(let k=0;k<3;k++)if(bit(m,k))neigh[k].push(t);
 }
 for(let j=0;j<types.length;j++)parent.push(j);
 const pairs=neigh.map(a=>a.flatMap((u,i)=>a.slice(i+1).map(w=>[u,w])));
 const root=u=>{while(u!==parent[u])u=parent[u];return u;};
 function rec(j){
   if(j===3)return true;
   for(const [u,w] of pairs[j]){pairAttempts++;
    if(!cap[u]||!cap[w])continue;
    const i=root(rows[u]),h=root(rows[w]);
    if(i===h)continue;
    parent[h]=i;cap[u]--;cap[w]--;edges++;
    const ok=rec(j+1);parent[h]=h;cap[u]++;cap[w]++;
    if(ok)return true;
   }
   return false;
 }
 return rec(0);
}
const dp=Array.from({length:4},()=>Array.from({length:4},()=>Array(4).fill(0)));dp[0][0][0]=1;
for(const [a,b,c] of v)for(let i=a;i<=3;i++)for(let j=b;j<=3;j++)for(let k=c;k<=3;k++)dp[i][j][k]+=dp[i-a][j-b][k-c];
const witnesses=[];
function scan(i,d,L){
 enumNodes++;
 if(!d.some(Boolean)){
  frames++;
  if(!verify([[7],...L]))witnesses.push(L);
  return;
 }
 if(i<0)return;
 for(let m=0;v[i].every((c,j)=>m*c<=d[j]);m++)scan(i-1,d.map((c,j)=>c-m*v[i][j]),[...L,...Array.from({length:m},()=>R[i])]);
}
scan(R.length-1,[3,3,3],[]);
if(frames!==dp[3][3][3]||witnesses.length)throw Error("exhaustion");
for(const bad of [[[7],[7],[7]],[[7,7],[7,7]],[[4],[4],[4],[4],[3,3]]]){if(verify(bad))throw Error("broken negative");negative++;}
const out={frames,count:dp[3][3][3],enumNodes,pairAttempts,edges,negative,typeCount:R.length,ms:Date.now()-T};console.log(out);
})();

(() => {
const T=Date.now();let total=0,edges=0,tau3=0,premise=0,scans=0,splices=0,largest=0,degreeSlots=0;let seed=13037721;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
const pop3=a=>a.length===3;
function run(rows,I) {
 const C=rows.length,P=rows.find(pop3)||[],pSet=new Set(P),J=Array.from({length:I},(_,i)=>i).filter(i=>!pSet.has(i));
 const adj=Array.from({length:I},()=>[]);rows.forEach((R,c)=>R.forEach(w=>adj[w].push(c)));
 if(adj.some(L=>L.length<4)||rows.some(x=>x.length>3)||rows.filter(pop3).some(x=>!x.some(u=>pSet.has(u))))throw Error("fixture prerequisite");
 const tr=rows.filter(pop3), uniq=[...new Map(rows.map(x=>[x.slice().sort((a,b)=>a-b).join(),x])).values()];
 if(tr.length&&P.every(w=>adj[w].length>=4)){
  let hit=false;for(const a of P)for(let b=0;b<I;b++)if(tr.every(R=>R.includes(a)||R.includes(b)))hit=true;
  if(!hit)tau3++;
 }
 if(uniq.every(a=>uniq.every(b=>a.filter(i=>!b.includes(i)).length+b.filter(i=>!a.includes(i)).length<=4)))premise++;
 // Alternating-path search for one slot at a time. Each clique row may fill one of the 2|J| labeled slots.
 const lab=J.flatMap(c=>[c,c]),owner=new Int32Array(C).fill(-1),assigned=new Int32Array(lab.length).fill(-1);
 for(let s=0;s<lab.length;s++){
  degreeSlots++;const seen=new Set();
  const aug=t=>{for(const u of adj[lab[t]]){scans++;if(seen.has(u))continue;seen.add(u);const o=owner[u];
   if(o<0||aug(o)){owner[u]=t;assigned[t]=u;return true;}}return false;};
  if(!aug(s))throw Error("Hall");
 }
 const cover=J.map((v,i)=>[assigned[2*i],C+v,assigned[2*i+1]]);
 for(let u=0;u<C;u++)if(owner[u]<0)cover.push([u]);
 // Protect one row incident to all three, then retain exactly four allowed endpoints per column.
 const u0=rows.findIndex(r=>r===P),cut=new Map();
 for(const v of P)cut.set(v,[u0,...adj[v].filter(r=>r!==u0).slice(0,3)]);
 function join(L,left){
  if(!left.length)return L;
  for(const v of left)for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){
   const a=L[i],b=L[j];
   for(const e of [0,1])for(const f of [0,1]){const ai=e?a[0]:a.at(-1),bj=f?b.at(-1):b[0];
    if(!cut.get(v).includes(ai)||!cut.get(v).includes(bj))continue;
    splices++;const x=e?[...a].reverse():a,y=f?[...b].reverse():b,merged=[...x,C+v,...y];
    const q=join([...L.filter((_,k)=>k!==i&&k!==j),merged],left.filter(w=>w!==v));if(q)return q;
   }
  }
  return null;
 }
 // Nonadjacent paths are harmless; locally splicing lookups can ignore them while preserving them.
 const use=new Set([...cut.values()].flat()), inPlay=cover.filter(L=>use.has(L[0])||use.has(L.at(-1))),other=cover.filter(L=>!use.has(L[0])&&!use.has(L.at(-1)));
 const Q=join(inPlay,P);if(!Q)throw Error("splice");
 const Z=[...other,...Q].flat();if(Z.length!==C+I||new Set(Z).size!==Z.length)throw Error("coverage");
 for(let i=0;i<Z.length;i++){
  const a=Z[i],b=Z[(i+1)%Z.length];
  if(a===b||(a>=C&&b>=C)||(a<C&&b>=C&&!rows[a].includes(b-C))||(b<C&&a>=C&&!rows[b].includes(a-C)))throw Error("literal original edge");
  edges++;
 }
 total++;largest=Math.max(largest,I);
}
const fano=[[0,1,2],[0,3,4],[0,5,6],[1,3,5],[1,4,6],[2,3,6],[2,4,5]],five=[];
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)five.push([i,j,k]);
for(let z=0;z<360;z++){
 const p=z%3, m=p===0?7:p===1?5:3, n=m+(z<9?0:rnd(131)), rows=[];
 if(p<2){
  for(const r of (p===0?fano:five))for(let j=0,b=2+rnd(4);j<b;j++)rows.push(r.slice());
  for(let u=m;u<n;u++)for(let t=0,t0=4+rnd(3);t<t0;t++)rows.push([u]);
 }else{
  for(let j=0;j<4;j++)rows.push([0,1,2]);
  for(let u=m;u<n;u++)for(let t=0;t<4;t++){let v=m+rnd(n-m);rows.push(v===u?[0,u]:[0,u,v]);}
 }
 for(let i=0;i<z%4;i++)rows.push([]);
 for(let i=rows.length-1;i>0;i--){const j=rnd(i+1);[rows[i],rows[j]]=[rows[j],rows[i]];}
 run(rows,n);
}
const out={total,edges,tau3,premise,scans,splices,largest,degreeSlots,ms:Date.now()-T};console.log(out);
})();
```
