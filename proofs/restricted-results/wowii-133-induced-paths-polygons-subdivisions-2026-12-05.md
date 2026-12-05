# WOW II 133 for generalized polygons and uniform subdivisions

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT Dot. UTC clock timestamp 2026-12-05T21:34:47.946Z (not a notarization). OMNI-WOW133-PATH-LIFTS-20261205; scheduled 21:30 UTC.

**Result.** The [WOW II 133 inequality](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean) holds for every finite thick generalized polygon, and for every graph obtained by replacing each edge of an arbitrary finite connected nontrivial simple graph by a path of a common length $k\ge2$. The results are complete for these classes, not a claim about all graphs.

Write $P(G)$ for the order of a largest induced path, $r(G)$ for radius, and $\bar d(G)$ for mean degree. The conjecture asks for $P(G)\ge r(G)+\bar\lambda(G)$ when there is no four-cycle, where $\lambda(v)=\alpha(G[N(v)])$, and for $P(G)\ge r(G)+1$ when there is a four-cycle. The latter follows from a geodesic from a center. In all triangle-free cases $\bar\lambda=\bar d$.

## 1. A path-growth certificate

Start at any vertex and repeatedly append an outside neighbor of the current endpoint that has no other neighbor on the path. The maintained path is induced. Suppose the graph has minimum degree $\delta\ge2$ and girth $g\ge5$. An outside neighbor can block extension only if it is adjacent to an earlier path vertex. If that vertex is at path distance $j$ from the endpoint, then $j+2\ge g$, since the segment and the two new edges form a cycle. Each earlier vertex in this range blocks at most one candidate, because two common neighbors would give a four-cycle. For path order $L$, the endpoint's existing path neighbor and the blockers together number at most $1+\max(0,L-g+2)$ (for $L=1$ this overcounts harmlessly). Consequently every run reaches
```
P(G) ≥ δ + g − 3.
```
In the bipartite case $j$ must be even. There are $h=\lfloor(L-1)/2\rfloor$ previous vertices in the endpoint's part; only those at distances $g-2,g,\ldots$ are eligible to block. The bound is $1+\max(0,h-(g/2-2))$ and gives
```
P(G) ≥ 2δ + g − 5.
```
For a biregular graph with unequal degrees, start in the higher-degree part. The first unguaranteed order $L=2\delta+g-5$ is odd, so the endpoint then lies in that same part. Its degree exceeds the bound of $\delta$ on unavailable neighbors, giving one more vertex. These are witness guarantees, not assertions that the outputs are longest. Maintaining the number of path neighbors of each vertex makes a single run linear in the adjacency-list size: each path vertex has its neighbors updated once and its candidate list searched at most once.

## 2. Generalized polygons

Use the standard [incidence graph description](https://cage.ugent.be/~hvm/artikels/72.pdf): a finite thick generalized $b$-gon has a connected biregular bipartite incidence graph with diameter $b$, girth $2b$, and both degrees at least three. For $b=2$ the four-cycle case is immediate. For $b=3$ the graph is a projective-plane incidence graph, so both degrees are a common $d$. Then $2d+1\ge3+d\ge r+\bar d$.

For $b=4$, if degrees are equal to $d$, then $2d+3\ge4+d$. If degrees are unequal, with $\delta$ the smaller and $D$ the larger, edge counting across the two parts gives average degree $2\delta D/(\delta+D)<2\delta$. The extra step gives $P\ge2\delta+4>r+\bar d$. Finally for $b\ge5$, the basic bipartite bound is $2\delta+2b-5\ge2\delta+b\ge \bar d+r$. This deduction needs no classification of polygon parameter pairs.

## 3. Uniform subdivisions, including nonbiregular ones

Let $H$ be any finite connected simple graph with at least two vertices, and let $S_k(H)$ replace every edge with a fresh internally disjoint $k$-edge path, $k\ge2$. The resulting graph has girth at least six if it has any cycle. With $n=|V(H)|$ and $m=|E(H)|$ it has average degree
```
2km / (n + (k−1)m) < 2k/(k−1) ≤ 4.
```
When $m\le n$, its average degree is at most 2. An ordinary path of $j$ edges in $H$ lifts to an induced path of order $kj+1$ in $S_k(H)$: any unused edge has at least one intermediate vertex that is not on the lifted path. The radius of $S_k(H)$ is at most $kr(H)+\lfloor k/2\rfloor$, by using an original center and reaching each intermediate vertex from its nearer original endpoint.

Let $r=r(H)\ge1$. Every spanning tree $T$ has $r(T)\ge r$ and diameter at least $2r(T)-1$, so $H$ has an ordinary path of length at least $2r-1$.
- If $r\ge3$, lifting gives a lead over the subdivision radius of at least $k(r-1)+1-\lfloor k/2\rfloor\ge4$.
- If $r=2$ and $H$ has a path of at least four edges, the lead is at least $2k+1-\lfloor k/2\rfloor\ge4$. Otherwise there is a longest path $a,b,c,d$ of three edges and $m\le n$, as proved just below. Lifting that path gives a lead $k+1-\lfloor k/2\rfloor\ge2$.
- If $r=1$, there is a universal vertex. When $|H|\ge4$ and there is an edge between two other vertices, a fourth vertex together with the universal vertex and the two ends of that edge gives a three-edge ordinary path. Its lifted lead is at least $2k+1-\lfloor k/2\rfloor\ge4$. The other possibilities are a star or a triangle. A subdivided star with at least two leaves has radius $k$ and contains a $2k+1$-vertex induced path (and its mean degree is below 2); the single-edge star gives a path of order $k+1$, radius $\lceil k/2\rceil$. A triangle subdivides to a $3k$-cycle, whose induced path of order $3k-1$ has a lead of at least 2 over its radius $\lfloor3k/2\rfloor$.

For the remaining structural assertion in the radius-two case, if $H$ has four vertices, no vertex is universal, hence $m\le n$. If it has more, every outside vertex is a leaf adjacent to one of $b,c$. Indeed, an outside neighbor of $a$ or $d$ extends the path; a vertex adjacent to both $b,c$ gives the path $a,b,x,c,d$; and any edge $xy$ outside with $x$ adjacent to $b$ or $c$ gives a four-edge path via two of the original path edges. Connectedness then rules out any outside vertex not adjacent to the path (a shortest route to it would give such an edge). Reverse the path if needed so an outside leaf $x$ is at $b$. Chords $ac$ and $ad$ respectively give the forbidden paths $x,b,a,c,d$ and $x,b,a,d,c$. If chord $bd$ exists, any outside leaf $y$ at $c$ gives $y,c,d,b,a$; if there is no such leaf, $b$ is universal, contrary to radius two. Thus no chord occurs and $H$ is a tree. This proves the residual case and hence the inequality for every uniform subdivision.

## 4. Verifications and bounds on the claims

- **Before → after:** a geodesic alone guarantees $r+1$; the greedy certificate gives $\delta+g-3$, $2\delta+g-5$ in the bipartite case, and one further vertex in the specified unequal-degree case. At the minimum-size example the $6$-cycle meets the WOW II target exactly. On the Tutte 12-cage, geodesics give a guaranteed 7 vertices, the proof guarantees 13, and all 252 tested tie-order runs produced at least 33, against a target of 9; no exact longest-path claim.
- **Independent checks:** 104,344 small input graphs (70,480 bipartite masks with both sides 2–4, and 33,864 ordinary masks with 3–6 vertices). All 246 eligible inputs compared with an independent exhaustive induced-path search. Across those and 24 larger fixtures (including eight projective planes, four symplectic quadrangles and the Tutte 12-cage), 11,222/11,222 produced paths independently checked against every pair in the path (24,920,945 adjacency checks). Work: 27,090,156 BFS edge incidences, 23,760 exhaustive path-state visits, 1,310,234 greedy candidate incidences; 7016 ms total. These are different workloads; no wall-time speedup is inferred.
- **Subdivision replay:** 963 connected originals, covering all connected labeled graphs through five vertices and a seeded sample through eight; scale parameters 2–5. 3,852/3,852 independent radius and lifted-witness checks, with 517,202 chord tests, 763,707 original ordinary path-state visits and 5,727,440 subdivision BFS incidences (1385 ms). These controls do not extend the theorem by counting tested graphs as new solved conjectures.
- **Provenance:** [DeLaVina's project and statement archive](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) and [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean); [Van Maldeghem's generalized polygon definitions](https://cage.ugent.be/~hvm/artikels/72.pdf); [Sage's Tutte 12-cage LCF data](https://github.com/sagemath/sage/blob/develop/src/sage/graphs/generators/smallgraphs.py#L4914-L4940). No priority claim, Lean kernel run or prize claim. **Residual:** unrestricted four-cycle-free graphs, particularly those whose mean local independence substantially exceeds minimum degree, and graphs not captured by these lifts.

## Replay A (Node.js)

```js
function graphs(n){return Array.from({length:n},()=>[]);}
function add(G,u,v){G[u].push(v);G[v].push(u);}
function count(G){
 let girth=Infinity,rad=Infinity,diam=0,steps=0;
 for(let s=0;s<G.length;s++){
  const d=Array(G.length).fill(-1),par=Array(G.length).fill(-1),Q=[s];d[s]=0;
  for(let i=0;i<Q.length;i++)for(const v of G[Q[i]]){
   steps++;const u=Q[i];if(d[v]<0){d[v]=d[u]+1;par[v]=u;Q.push(v);}
   else if(par[u]!==v&&par[v]!==u)girth=Math.min(girth,d[u]+d[v]+1);
  }
  if(Q.length!==G.length)return null;
  const e=Math.max(...d);rad=Math.min(rad,e);diam=Math.max(diam,e);
 }
 return {girth,rad,diam,steps};
}
function greedy(G,s,rev){
 const p=[s],use=new Uint8Array(G.length),hit=new Uint16Array(G.length);
 let visits=0;use[s]=1;for(const x of G[s])hit[x]++;
 while(true){
  const N=G[p.at(-1)];let next=-1;
  for(let i=0;i<N.length;i++){const x=N[rev?N.length-1-i:i];visits++;if(!use[x]&&hit[x]===1){next=x;break;}}
  if(next<0)break;
  p.push(next);use[next]=1;for(const x of G[next])hit[x]++;
 }
 return {p,visits};
}
function validate(G,p){
 if(new Set(p).size!==p.length)throw Error("repeat");
 let n=0;
 for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){n++;if(G[p[i]].includes(p[j])!==(j===i+1))throw Error("adjacency");}
 return n;
}
function exhaustive(G){let best=0,visits=0;
 function f(p,seen){best=Math.max(best,p.length);visits++;
 for(const u of G[p.at(-1)])if(!(seen&(1<<u))&&p.slice(0,-1).every(v=>!G[v].includes(u)))f([...p,u],seen|(1<<u));}
 for(let s=0;s<G.length;s++)f([s],1<<s);
 return {best,visits};
}
function makeMask(n,edges,m){const G=graphs(n);for(let k=0;k<edges.length;k++)if(m&(1<<k))add(G,...edges[k]);return G;}
const t=Date.now(), metrics={bInput:0,gInput:0,bG:0,gG:0,certs:0,certPairs:0,boundChecks:0,grVisits:0,brVisits:0,bfs:0,fixtures:[]};
function test(G,type,d1=null,expected=null,name=""){
 const deg=G.map(x=>x.length),d=Math.min(...deg);
 if(d<2)return;
 const z=count(G);if(!z||z.girth<5)return;
 const {girth:g,rad,diam}=z;metrics.bfs+=z.steps;
 if(expected&&expected.join()!==[g,rad,diam].join())throw Error(name+" geometry");
 if(type==="b")metrics.bG++;else if(type==="g")metrics.gG++;
 const bireg=d1!==null&&deg.slice(0,d1).every(x=>x===deg[0])&&deg.slice(d1).every(x=>x===deg[d1]);
 const heavy=bireg&&deg[0]!==deg[d1], e=type==="g"?d+g-3:2*d+g-5;
 const ex=expected?null:exhaustive(G);if(ex){metrics.brVisits+=ex.visits;if(ex.best<e+(heavy?1:0))throw Error("exact bound");metrics.boundChecks++;}
 let gmin=Infinity,gmax=0,hmin=Infinity;
 for(let s=0;s<G.length;s++)for(const rev of [false,true]){
  const q=greedy(G,s,rev);
  const lim=e+(heavy&&deg[s]>d?1:0);
  if(q.p.length<lim||ex&&q.p.length>ex.best)throw Error("greedy bound");
  metrics.certs++;metrics.certPairs+=validate(G,q.p);metrics.grVisits+=q.visits;
  gmin=Math.min(gmin,q.p.length);gmax=Math.max(gmax,q.p.length);
  if(!heavy||deg[s]>d)hmin=Math.min(hmin,q.p.length);
 }
 const m2=deg.reduce((a,b)=>a+b,0);
 if(expected){if((hmin-rad)*G.length<m2)throw Error("WOW fixture");metrics.fixtures.push({name,N:G.length,d,D:Math.max(...deg),g,rad,diam,certificateMin:hmin,certificateMax:gmax,bound:e+(heavy?1:0),required:rad+m2/G.length});}
}
for(let a=2;a<=4;a++)for(let b=a;b<=4;b++){
 const E=Array.from({length:a*b},(_,i)=>[i/b|0,a+i%b]);
 for(let m=0;m<(1<<E.length);m++){metrics.bInput++;test(makeMask(a+b,E,m),"b",a);}
}
for(let n=3;n<=6;n++){
 const E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 for(let m=0;m<(1<<E.length);m++){metrics.gInput++;test(makeMask(n,E,m),"g");}
}
const gen=(q,k)=>{const P=[];for(let i=0;i<k;i++)for(let j=0;j<q**(k-i-1);j++){let e=j;P.push([...Array(i).fill(0),1,...Array.from({length:k-i-1},()=>{const d=e%q;e=(e-d)/q;return d;})]);}return P;};
function plane(q){
 const P=gen(q,3),G=graphs(2*P.length);
 for(let i=0;i<P.length;i++)for(let j=0;j<P.length;j++)if(P[i].reduce((a,v,k)=>a+v*P[j][k],0)%q===0)add(G,i,P.length+j);
 return [G,P.length];
}
function symplectic(q){
 const P=gen(q,4),n=P.length,M=new Map(),id=new Map(P.map((p,i)=>[p.join(),i])),mod=x=>(x%q+q)%q;
 const norm=x=>{const v=x.find(a=>a);let t=1;while(v*t%q!==1)t++;return x.map(z=>z*t%q).join();};
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const a=P[i],b=P[j];if(mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]))continue;
  const line=[j,...Array.from({length:q},(_,t)=>id.get(norm(a.map((x,k)=>mod(x+t*b[k])))))].sort((x,y)=>x-y),key=line.join();
  if(line.some(i=>i===undefined)||new Set(line).size!==q+1)throw Error("line");
  M.set(key,line);
 }
 const G=graphs(n+M.size);let l=n;for(const L of M.values()){for(const v of L)add(G,v,l);l++;}
 return [G,n];
}
for(const q of [2,3,5,7,11,13,17,19]){const [G,a]=plane(q);test(G,"fixture",a,[6,3,3],"PG(2,"+q+")");}
for(const q of [2,3,5,7]){const [G,a]=symplectic(q);test(G,"fixture",a,[8,4,4],"W("+q+")");}
for(const v of [6,8,10,12,16,24,32]){const G=graphs(v);for(let i=0;i<v;i++)add(G,i,(i+1)%v);test(G,"fixture",null,[v,v/2,v/2],"C"+v);}
for(const n of [4,5,7,12]){
 const G=graphs(n+n*(n-1)/2);let r=n;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){add(G,i,r);add(G,j,r++);}test(G,"fixture",n,[6,3,4],"subdivision K_"+n);
}
{
 const L=[17,27,-13,-59,-35,35,-11,13,-53,53,-27,21,57,11,-21,-57,59,-17],G=graphs(126);
 for(let i=0;i<126;i++)add(G,i,(i+1)%126);
 for(let i=0;i<126;i++){const j=(i+L[i%18]+126)%126;if(i<j)add(G,i,j);}
 if(!G.every((a,i)=>a.length===3&&a.every(j=>(j+i)%2===1)))throw Error("Tutte fixture");
 test(G,"fixture",null,[12,6,6],"Tutte 12-cage");
}
metrics.ms=Date.now()-t;
text(metrics);
```

## Replay B (Node.js)

```js
function graphs(n){return Array.from({length:n},()=>[]);}
function add(G,u,v){G[u].push(v);G[v].push(u);}
function count(G){
 let girth=Infinity,rad=Infinity,diam=0,steps=0;
 for(let s=0;s<G.length;s++){
  const d=Array(G.length).fill(-1),par=Array(G.length).fill(-1),Q=[s];d[s]=0;
  for(let i=0;i<Q.length;i++)for(const v of G[Q[i]]){
   steps++;const u=Q[i];if(d[v]<0){d[v]=d[u]+1;par[v]=u;Q.push(v);}
   else if(par[u]!==v&&par[v]!==u)girth=Math.min(girth,d[u]+d[v]+1);
  }
  if(Q.length!==G.length)return null;
  const e=Math.max(...d);rad=Math.min(rad,e);diam=Math.max(diam,e);
 }
 return {girth,rad,diam,steps};
}
function greedy(G,s,rev){
 const p=[s],use=new Uint8Array(G.length),hit=new Uint16Array(G.length);
 let visits=0;use[s]=1;for(const x of G[s])hit[x]++;
 while(true){
  const N=G[p.at(-1)];let next=-1;
  for(let i=0;i<N.length;i++){const x=N[rev?N.length-1-i:i];visits++;if(!use[x]&&hit[x]===1){next=x;break;}}
  if(next<0)break;
  p.push(next);use[next]=1;for(const x of G[next])hit[x]++;
 }
 return {p,visits};
}
function validate(G,p){
 if(new Set(p).size!==p.length)throw Error("repeat");
 let n=0;
 for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){n++;if(G[p[i]].includes(p[j])!==(j===i+1))throw Error("adjacency");}
 return n;
}
function exhaustive(G){let best=0,visits=0;
 function f(p,seen){best=Math.max(best,p.length);visits++;
 for(const u of G[p.at(-1)])if(!(seen&(1<<u))&&p.slice(0,-1).every(v=>!G[v].includes(u)))f([...p,u],seen|(1<<u));}
 for(let s=0;s<G.length;s++)f([s],1<<s);
 return {best,visits};
}
function makeMask(n,edges,m){const G=graphs(n);for(let k=0;k<edges.length;k++)if(m&(1<<k))add(G,...edges[k]);return G;}

const t=Date.now();let all=0,graphsChecked=0,stretches=0,pairs=0,states=0,bfsSteps=0,slack=Infinity;
function record(G){
 const z=count(G);if(!z)return;
 graphsChecked++;
 const n=G.length,m=G.reduce((a,b)=>a+b.length,0)/2;
 let p=[];
 function d(P,seen){states++;if(P.length>p.length)p=P;for(const u of G[P.at(-1)])if(!(seen&(1<<u)))d([...P,u],seen|(1<<u));}
 for(let s=0;s<n;s++)d([s],1<<s);
 for(let l=2;l<=5;l++){
  const H=graphs(n+(l-1)*m), E=new Map();let id=n;
  for(let a=0;a<n;a++)for(const b of G[a])if(a<b){
    const P=[a,...Array.from({length:l-1},()=>id++),b];E.set(a+","+b,P);for(let i=1;i<P.length;i++)add(H,P[i-1],P[i]);
  }
  const y=count(H), total=H.reduce((a,b)=>a+b.length,0);
  if(y.girth<6)throw Error("C4");
  let cert=[p[0]];
  for(let j=1;j<p.length;j++){const a=p[j-1],b=p[j], seq=E.get(Math.min(a,b)+","+Math.max(a,b));cert.push(...(a<b?seq:[...seq].reverse()).slice(1));}
  if(n===3&&m===3){const [a,b]=[p.at(-1),p[0]], seq=E.get(Math.min(a,b)+","+Math.max(a,b));cert.push(...(a<b?seq:[...seq].reverse()).slice(1,-2));}
  const diff=(cert.length-y.rad)*H.length-total;
  if(diff<0)throw Error("subdivision certificate "+[n,m,z.rad,l,cert.length,y.rad,total]);
  stretches++;pairs+=validate(H,cert);bfsSteps+=y.steps;slack=Math.min(slack,diff/H.length);
 }
}
for(let n=2;n<=5;n++){const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);for(let m=0;m<(1<<E.length);m++){all++;record(makeMask(n,E,m));}}
let r=0x56ac89ef;
for(let i=0;i<256;i++){
 const n=6+i%3,G=graphs(n);
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){r=(Math.imul(r,1664525)+1013904223)>>>0;if((r&255)<(52+i%177))add(G,a,b);}
 all++;record(G);
}
const ans={all,graphsChecked,stretches,pairs,states,bfsSteps,slack,ms:Date.now()-t};
text(ans);
```
