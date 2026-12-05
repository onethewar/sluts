# WOW II 40 for nonuniform and partially subdivided graphs

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT Dot. UTC clock timestamp 2026-12-05T22:01:46.776Z (not notarized). OMNI-WOW40-SUBDIVISION-FOREST-20261205, scheduled 22:00 UTC.

**Result.** WOW II 40 holds for every subdivision of a connected nontrivial simple graph in which the lengths of replacement paths may differ, provided every edge is subdivided or the edges left unsubdivided form a matching. More generally a local Hall-type condition on one minimum feedback vertex set suffices even if the unsubdivided edges do not form a matching. The argument gives explicit linear-forest certificates and retains extra edges on long subdivision paths.

## Statement and loss variables

For a finite connected nontrivial graph $G$, let $f$ be maximum induced forest order, $b$ maximum induced bipartite order, and $p$ the minimum order of a vertex-disjoint path cover (singletons allowed). [WOW II 40](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks $2f\ge p+b+1$. Put $\tau=|G|-f$, $o=|G|-b$ and $\ell=|G|-p$. Then $\tau$ is the feedback vertex number, $o$ the odd cycle transversal number and $\ell$ the maximum edge count of a spanning linear forest. The target is $\ell+o\ge2\tau+1$. The [existing deficiency formulation and distinguished-edge strategy](https://github.com/cozuya/wowii-conjecture-40/blob/main/proofs/PROOFS.md) motivate certifying the stronger $\ell\ge2\tau+1$ directly on the class below.

## The lift

Let $H$ be finite connected simple and nontrivial. Replace each $uv\in E(H)$ by a fresh internally disjoint path of integer length $k_{uv}\ge1$, giving $G$. Call $uv$ *short* when $k_{uv}=1$, and *long* otherwise. Put $I=\sum_{e\in E(H)}\max(0,k_e-2)$, the total number of edges of the replacement paths with both ends internal.

First, $\tau(G)=\tau(H)$. An original feedback vertex set deletes every lifted cycle: if a cycle visits an internal vertex, it follows its replacement segment all the way to original endpoints, so it projects to a base cycle. Conversely take any feedback vertex set of $G$. Retain its original vertices and replace every internal vertex in it by one original endpoint of its replacement path. If a base cycle avoided this chosen set, its lifted cycle would avoid the original set in $G$, a contradiction. The replacement does not increase cardinality.

Fix a minimum feedback vertex set $S$ of $H$ and write $B=H-S$. For each $s\in S$, some two distinct neighbors lie in the same tree component of $B$: restoring $s$ must create a cycle (by minimality), and the rest of that cycle lies in one tree. In particular $B$ has an edge if $S$ is nonempty, and it has an edge also when $S$ is empty by nontriviality.

Assume:
1. Every $s\in S$ has at least one long edge to $B$.
2. If $R$ is the set of vertices of $S$ with exactly one long edge to $B$, the short-edge bipartite incidence graph between $R$ and $V(B)$ has a matching saturating $R$.

Take all $I$ internal edges. For each $s\in S\setminus R$, choose any two long edges to $B$ and add just their first edges from $s$. For $s\in R$, add the first edge of its unique long edge to $B$, and the short edge assigned to it by the matching. There are exactly $2|S|$ added edges. The components built this way are paths: each long edge to $B$ has its stub selected at only the $S$ end; the matching gives distinct original anchors in $B$; each path through a vertex of $S$ touches at most one of those original anchors. Long paths between other vertices still retain only their interiors. Hence every original vertex of $B$ has degree zero or one, and distinct original vertices of $B$ are in distinct components.

Let $F$ be any linear forest in $B$ of degree at most one at every matched anchor. For each $e\in E(F)$ complete its entire replacement path by adding the missing end edge or edges. This adds exactly $\min(2,k_e)$ edges per $e$. After contraction of the pre-existing path pieces, these additions connect distinct anchor components according to the forest $F$, so they do not create a cycle. All degrees remain at most two by the anchor restriction. Adding isolated vertices where needed gives the quantitative certificate
```
ell(G) >= I + 2 tau(G) + sum_(e in F) min(2,k_e).
```
In particular $F$ may be one edge of $B$, which gives $\ell(G)\ge I+2\tau(G)+1$ and settles WOW II 40 without computing $o(G)$.

If every base edge is long, $R$ is empty by the two-neighbor property, and one edge of $B$ supplies 2, giving margin at least $I+1$ over $2\tau(G)+1$ even before adding the nonnegative $o(G)$. If the short base edges form a matching, every $s$ has at least one long edge into $B$ and each $s\in R$ has a short edge into $B$; those short edges already match $R$. No parity or uniform length hypothesis is needed. The Hall condition is sufficient, not claimed necessary. An implementation can take a supplied minimum FVS, find the matching by augmenting paths, and construct the certificate without searching for a longest linear forest.

## Executed check

- **Before → after:** an exact path-cover solver is sufficient but not needed for this class. Given a base feedback set, the certificate uses local stubs, a matching, internal segments, and one edge in the base forest. It conserves the full feedback vertex number and makes a certified margin of at least $I+1$ for full subdivisions; at least $I$ under the partial-subdivision condition. This is not a wall-time comparison with a general solver.
- **Certificate checks:** 957 connected bases from 1,358 input graphs (all labels through five vertices, 256 deterministic sampled inputs through eight, and four larger complete graphs). All 957/957 length-two subdivisions, 957/957 varied full subdivisions and 957/957 partial matching subdivisions passed. Another 911/957 inputs in an arbitrary short-edge pattern met the sufficient condition and passed, including 422 with a nonmatching short-edge set. The 46 unmatched cases were not resolved by that sufficient-condition test, not counterexamples. All 3,782/3,782 produced spanning linear forests checked by independent component and degree calculations. Direct matched edge usage totaled 438; selected edges totaled 34,436.
- **Independent exact baseline:** on 415 checked small subdivisions, enumerated induced subsets for forest and bipartite sizes and used path-subset DP for exact minimum path-cover numbers. All 415/415 agreed on the preserved feedback vertex number and confirmed the certificate and target; no optimality claim for the certificate. Scope and costs: 1,061,741 induced subsets, 6,367,264 directed induced edge visits, 6,367,264 path-endpoint states and 4,815,199 eligible path subpartitions. Base FVS search 30,299 tested subsets and 809,965 scanned edge slots. Combined replay 7466 ms. The slash counts are tests, not percentages of the conjecture.

## Provenance and residual

[Original WOW II archive](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) and [the maintained prior deficiency/bipartite analysis](https://github.com/cozuya/wowii-conjecture-40). The proof transfers the lifted-path idea from the [separate WOW II 133 result](https://github.com/onethewar/sluts/blob/5380101809a4ae98b900db0a0f836886622cf128/proofs/restricted-results/wowii-133-induced-paths-polygons-subdivisions-2026-12-05.md) to a spanning certificate, not the same inequality. No literature priority, formal Lean run, or general solution is claimed. Residual: arbitrary graphs and partial subdivisions that cannot supply two suitable incidences at every feedback vertex, or that cannot find distinct short anchors. No external submission or prize award claimed.

## Executable replay (Node.js)

```js
const begin=Date.now();
let Fvis=0,Vedge=0,build=0,checks=0,full2=0,varied=0,partial=0,hall=0,hallSkip=0,raw=0,rawEdges=0,rawSubsets=0,dpStates=0,dpPartitions=0,empty=0,directUses=0,minMargin=Infinity,minFullMargin=Infinity,trueMargin=Infinity;
function DSU(n){const d=Array.from({length:n},(_,i)=>i);function r(x){while(d[x]!==x){d[x]=d[d[x]];x=d[x];}return x;}return (x,y)=>{x=r(x);y=r(y);if(x===y)return false;d[x]=y;return true;};}
const pc=x=>{let c=0;while(x){x&=x-1;c++;}return c;};
function minimum(n,E){let best=n,ans=0;
 for(let m=0;m<(1<<n);m++){const k=pc(m);if(k>=best)continue;
  Fvis++;const u=DSU(n);let ok=true;
  for(const [a,b] of E){Vedge++;if(!(m&(1<<a|1<<b))&&!u(a,b)){ok=false;break;}}
  if(ok){best=k;ans=m;if(!k)break;}
 }
 return {best,ans};
}
function construct(n,E,L,S){
 const N=Array.from({length:n},()=>[]), F=[],paths=[],edge=[],outMap=new Map();let id=n, I=0;
 const inside=x=>!!(S&(1<<x));
 for(let j=0;j<E.length;j++){
  const [a,b]=E[j],k=L[j],p=[a];for(let l=1;l<k;l++)p.push(id++);p.push(b);paths.push(p);
  for(let l=0;l<k;l++){edge.push([p[l],p[l+1]]);if(l>0&&l<k-1){F.push([p[l],p[l+1]]);I++;}}
  if(inside(a)!==inside(b)){
   const s=inside(a)?a:b,u=s===a?b:a,adj=s===a?p[1]:p.at(-2);
   N[s].push({k,u,adj});
  }
 }
 const need=[];
 for(let s=0;s<n;s++)if(inside(s)){
  const w=N[s].filter(x=>x.k>=2);
  if(!w.length)return null;
  F.push([s,w[0].adj]);if(w.length>=2)F.push([s,w[1].adj]);else need.push([s,N[s].filter(x=>x.k===1).map(x=>x.u)]);
 }
 function augment(id,seen){
  for(const w of need[id][1])if(!seen.has(w)){
   seen.add(w);if(!outMap.has(w)||augment(outMap.get(w),seen)){outMap.set(w,id);return true;}
  }
  return false;
 }
 for(let t=0;t<need.length;t++)if(!augment(t,new Set()))return null;
 for(const [u,i] of outMap)F.push([u,need[i][0]]);
 directUses+=outMap.size;
 let best=null;
 for(let j=0;j<E.length;j++)if(!inside(E[j][0])&&!inside(E[j][1])&&(!best||L[j]>best.k))best={k:L[j],p:paths[j]};
 if(!best)throw Error("no remaining edge");
 const P=best.p,k=best.k;F.push([P[0],P[1]]);if(k>1)F.push([P[k-1],P[k]]);
 return {id,edge,F,I,take:Math.min(2,k)};
}
function certify(c,tau,mode){
 const {id,edge,F,I,take}=c;
 const H=Array.from({length:id},()=>[]), D=new Map();
 for(const [a,b] of edge){const k=Math.min(a,b)+":"+Math.max(a,b);if(D.has(k))throw Error("non simple");D.set(k,0);}
 for(const [a,b] of F){const k=Math.min(a,b)+":"+Math.max(a,b);if(D.get(k)!==0)throw Error("bad selected edge");D.set(k,1);H[a].push(b);H[b].push(a);}
 const deg=H.every(z=>z.length<=2), seen=new Uint8Array(id);
 let trees=0;for(let s=0;s<id;s++)if(!seen[s]){trees++;const Q=[s];seen[s]=1;let edges=0;
  for(let i=0;i<Q.length;i++)for(const v of H[Q[i]]){edges++;if(!seen[v]){seen[v]=1;Q.push(v);}}
  if(edges!==2*(Q.length-1))throw Error("cycle");
 }
 if(!deg||id-trees!==F.length||F.length!==I+2*tau+take||F.length<2*tau+1)throw Error("bad bound");
 minMargin=Math.min(minMargin,F.length-2*tau-1);if(mode<2)minFullMargin=Math.min(minFullMargin,F.length-2*tau-1);
 build+=F.length;checks++;
}
function independent(n,edges){
 const adj=new Int32Array(n);for(const [a,b] of edges){adj[a]|=1<<b;adj[b]|=1<<a;}
 const all=(1<<n)-1, End=new Int32Array(all+1),P=new Uint8Array(all+1),K=new Uint8Array(all+1), C=new Uint8Array(all+1);
 for(let m=1;m<=all;m++){
  let en=0;for(let x=m;x;x&=x-1){
   const bit=x&-x,v=31-Math.clz32(bit),low=m^bit;dpStates++;
   if(!low||End[low]&adj[v])en|=bit;
  }
  End[m]=en;
  if(en)P[m]=1;else{let b=n,hi=m&-m;for(let x=m;x;x=(x-1)&m){if((x&hi)&&End[x]){dpPartitions++;b=Math.min(b,1+P[m^x]);}}P[m]=b;}
  const dsum=()=>{let unseen=m,cycles=false,odd=false;
   while(unseen){const s=unseen&-unseen;let Q=s,A=s,B=0,cur=s,second=false,vertices=0,s2=0;
    while(cur){let next=0;for(let x=cur;x;x&=x-1){const v=31-Math.clz32(x&-x);next|=adj[v]&m;s2+=pc(adj[v]&m);vertices++;rawEdges++;}
     if(next&(second?B:A))odd=true;
     cur=next&~Q;Q|=cur;if(second)A|=cur;else B|=cur;second=!second;
    }
    unseen&=~Q;if(s2!==2*(vertices-1))cycles=true;
   }
   return [cycles,odd];
  };
  const [cy,odd]=dsum();rawSubsets++;K[m]=cy?0:pc(m);C[m]=odd?0:pc(m);
 }
 let f=0,bip=0;for(let m=1;m<=all;m++){f=Math.max(f,K[m]);bip=Math.max(bip,C[m]);}
 return {tau:n-f,o:n-bip,ell:n-P[all]};
}
let rnd=0xc3a55e17;
const rand=()=>rnd=(Math.imul(1664525,rnd)+1013904223)>>>0;
let input=0,bases=0,nonmatching=0;
function run(n,E){
 input++;let u=DSU(n),c=n;for(const [a,b] of E)if(u(a,b))c--;if(c!==1)return;
 bases++;const {best,ans}=minimum(n,E);if(!best)empty++;
 const already=new Set();
 for(let mode=0;mode<4;mode++){
  const L=E.map(([a,b],i)=>{
   if(mode===0)return 2;if(mode===1)return 2+rand()%4;
   if(mode===2){if(!already.has(a)&&!already.has(b)){already.add(a);already.add(b);return 1;}return 2+(i%3);}
   return (i+b)%3===0?1:2+((a+b+i)%2);
  });
  const q=construct(n,E,L,ans);
  if(!q){if(mode!==3)throw Error("matching/full guarantee");hallSkip++;continue;}
  if(mode===0)full2++;if(mode===1)varied++;if(mode===2)partial++;if(mode===3){hall++;const z=Array(n).fill(0);for(let j=0;j<L.length;j++)if(L[j]===1){const [a,b]=E[j];z[a]++;z[b]++;}if(z.some(x=>x>1))nonmatching++;}
  certify(q,best,mode);
  if(q.id<=13&&((bases+mode)%5===0||raw<32)){
    const z=independent(q.id,q.edge);
    if(z.tau!==best||z.ell<q.F.length||z.ell+z.o<2*z.tau+1)throw Error("independent exact");
    trueMargin=Math.min(trueMargin,z.ell+z.o-2*z.tau-1);raw++;
  }
 }
}
for(let n=2;n<=5;n++){
 const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);
 for(let m=0;m<(1<<E.length);m++)run(n,E.filter((_,i)=>m&(1<<i)));
}
for(let i=0;i<256;i++){
 const n=6+i%3,E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rand()%256<52+i%177)E.push([a,b]);run(n,E);
}
for(const n of [9,10,12,14]){
 const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);run(n,E);
}
const res={input,bases,empty,Fvis,Vedge,checks,full2,varied,partial,hall,hallSkip,nonmatching,directUses,build,minMargin,minFullMargin,raw,rawEdges,rawSubsets,dpStates,dpPartitions,trueMargin,ms:Date.now()-begin};
text(res);
```
