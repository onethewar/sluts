# WOW II 133 for arbitrary nonuniform subdivisions

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT Dot. Recorded 2026-12-06T06:31:24.910Z UTC (system clock, not notarized). Run OMNI-WOW133-NONUNIFORM-20261206, scheduled 06:30 UTC.

**Theorem.** Let $H$ be a finite connected simple graph with at least two vertices. Replace each edge $e$ by an internally disjoint path of arbitrary integer length $k_e\ge2$, with fresh internal vertices. In the resulting graph $G$, $P(G)\ge r(G)+\bar\lambda(G)$, where $P$ is the maximum order of an induced path, $r$ is the radius, and $\bar\lambda$ is the mean independence number of the open neighborhoods. This establishes the full real-valued form of WOW II 133 on the stated class, not on all graphs.

DeLaVina's [original statement](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html#conj133) and the [Formal Conjectures formulation](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean) use exponent one on $C_4$-free graphs. Every cycle of $G$ comes from a cycle of length at least three in $H$, so it has length at least six. Thus $\bar\lambda(G)=\bar d(G)$. This theorem strengthens [the preceding uniform-length result](https://github.com/onethewar/sluts/blob/5380101809a4ae98b900db0a0f836886622cf128/proofs/restricted-results/wowii-133-induced-paths-polygons-subdivisions-2026-12-05.md) by removing equality of edge lengths. No historical priority claim.

## Proof

Write $a=|V(H)|$, $m=|E(H)|$, $M=\sum_e k_e$, $N=a+M-m=|V(G)|$, and $r=r(G)$. Since $M\ge 2m$ and $a>0$, $N\ge a+M/2>M/2$, hence $\bar d(G)=2M/N<4$. If $m\le a$, then $M\le N$ and $\bar d(G)\le2$.

**Endpoint repair.** Every edge of $G$ has an endpoint of degree two. Take any simple path and delete its two end vertices. A chord between remaining vertices would have an endpoint of degree two, which already uses both incident edges as consecutive edges of the original path. This is impossible. In particular, a diametral path of any spanning tree $T$ of $G$ yields an induced path of order $\operatorname{diam}(T)-1$. Since $r(T)\ge r(G)$ and a tree satisfies $\operatorname{diam}(T)\ge 2r(T)-1$, it follows that $P(G)\ge 2r-2$. This proves the result if $r\ge6$.

**Sparse base.** If $m=a-1$, then $G$ is a tree. If $r\ge2$, its diametral path is induced and has order at least $2r\ge r+2$. If $r=1$, the tree has at least three vertices, so $P\ge3$. If $m=a$, then $G$ is unicyclic and the unique cycle is induced. Its length is at least six; removing one vertex yields a path of order at least five. This is enough when $r\le3$; when $r\ge4$ the endpoint-repair bound is at least $r+2$.

**Dense base, $r\le5$.** Any simple path of $H$ lifts to an induced path of $G$: an unused base edge has internal vertices not in the lift, and edges of the used subdivided paths are consecutive. If $H$ has a four-edge simple path, the lifted order is at least nine, more than $r+\bar d(G)$.

The remaining possibility with $m>a$ has $a=4$. To see this, if $a\ge5$ and no four-edge path exists, any spanning tree has diameter at most three, so it is a star or a double star. If no three-edge path exists, this spanning tree must be a star. An edge between two leaves would give a three-edge path with another leaf through the center; thus $H$ is the star, a contradiction. When a three-edge path $a_0,b,c,d$ exists, an outside vertex adjacent to the path can touch only one of $b,c$: an endpoint extends the path; touching both supplies $a_0,b,x,c,d$. It cannot have an edge to another outside vertex, because that would extend through $b,c$ to one endpoint. Connectedness then makes every outside vertex a leaf at $b$ or $c$. Reverse the path if needed so a leaf $x$ attaches at $b$. The chords $a_0c$ and $a_0d$ would give paths $x,b,a_0,c,d$ and $x,b,a_0,d,c$, respectively. The only remaining possible chord is $bd$. Therefore $H$ has at most $a$ edges, a contradiction. For $a\le3$ the condition $m>a$ is impossible.

For $a=4$ and $m>a$, $H$ is $K_4$ or $K_4$ minus one edge, so it has a three-edge path. Also $M\ge2m$ and the function $2M/(4+M-m)$ is decreasing in $M$ because $m>4$. Hence $\bar d(G)\le4m/(4+m)\le12/5<3$. When $r\le4$, the three-edge lift has at least seven vertices and suffices. When $r=5$, endpoint repair gives eight, again enough. This closes all cases. $\square$

## Before → after → delta → verification → residual

- Before: the earlier proof permits a common length only. After: all edge length assignments with $k_e\ge2$. In the declared test population the equal-length input gate admits 1,685/57,094, the new theorem admits all 57,094/57,094, and 55,409 additional designs have unequal assigned lengths. This is input coverage, not a universal completion percentage. Among the added designs, 12,783 provably admit no uniform representation of length $k\ge2$: their skeleton has no degree-two vertices and the maximal degree-two-chain lengths have gcd one. Indeed all non-degree-two vertices of a uniformly expanded graph must be original vertices, and every such chain consists of whole uniform edges. Counts are across labeled designs, not graph isomorphism classes.
- Verification: 771 connected labeled simple bases through five vertices, every assignment of lengths 2 and 3, plus 1,200 seeded larger inputs with lengths up to 29. All 57,094/57,094 certificates passed pairwise chord checking and the exact integer target $r+\lceil2M/N\rceil$; independent target-length DFS passed 55,894/55,894 exhaustive-small designs. Radius was exact by BFS. No external peer review or Lean kernel run.
- Expenditure: 44,059,368 BFS neighbor incidences, 584,203 tree-path vertices, 373,539 bounded base-path DFS states, 184,683 lifted base edges, 6,002,398 chord comparisons (including trimmed-path assertions), 401,327 independent target DFS states, 7677 ms once for the complete checker. Counters cover different units; no runtime superiority claim. No paid execution or prize submission.
- Residual: graphs with unsubdivided edges between branch vertices (then a chord can survive both endpoint deletions), more general degree-two-chain skeletons with parallel edges or loops, and unrestricted WOW II 133. A next test is whether a small permitted set of branch-to-branch chords can be avoided by a spanning-tree choice. No award or eligibility claim.

## Reproduction

Run with plain Node.js, no dependencies. The certificate endpoints are chosen by BFS-tree diameter in the replay; the proof permits every spanning tree. For the finite suite the independent DFS receives only the expanded graph and exact target.

```js
console.log((() => {

const A=n=>Array.from({length:n},()=>[]);
function add(g,u,v){g[u].push(v);g[v].push(u);}
function need(n,r,m){return r+Math.floor((2*m+n-1)/n);}
let qB=0,qT=0,qH=0,qC=0,qD=0,qL=0;
function distances(g,s){const n=g.length,D=new Int32Array(n).fill(-1),P=new Int32Array(n).fill(-1),Q=[s];D[s]=0;
 for(let i=0;i<Q.length;i++)for(const v of g[Q[i]]){qB++;if(D[v]<0){D[v]=D[Q[i]]+1;P[v]=Q[i];Q.push(v);}}
 return {D,P,Q};}
function rad(g){let r=g.length;for(let s=0;s<g.length;s++){const {D,Q}=distances(g,s);if(Q.length!==g.length)return -1;r=Math.min(r,D[Q.at(-1)]);}return r;}
function treePath(g){const n=g.length,T=A(n),{P}=distances(g,0);for(let i=1;i<n;i++){if(P[i]<0)throw Error("disc");add(T,i,P[i]);}
 const p=distances(T,0).Q.at(-1),{P:par,Q}=distances(T,p),R=[];for(let x=Q.at(-1);x>=0;x=par[x]){R.push(x);qT++;}return R;}
function shortPath(H,k){function go(P){qH++;if(P.length===k)return P;for(const v of H[P.at(-1)])if(!P.includes(v)){const q=go(P.concat(v));if(q)return q;}return null;}
 for(let s=0;s<H.length;s++){const p=go([s]);if(p)return p;}return null;}
function expand(H,els){
 const g=A(H.length),paths=new Map();let j=0,sum=0;
 for(let s=0;s<H.length;s++)for(const v of H[s])if(v>s){
 const l=els[j++],P=[s];let prev=s;sum+=l;
 for(let k=1;k<l;k++){let w=g.length;g.push([]);add(g,prev,w);P.push(w);prev=w;}
 add(g,prev,v);P.push(v);paths.set(s+","+v,P);paths.set(v+","+s,P.slice().reverse());
 }return {g,paths,sum};
}
function cycle(g){
 const {P}=distances(g,0);
 for(let u=0;u<g.length;u++)for(const v of g[u])if(v>u&&P[u]!==v&&P[v]!==u){
 const w=[],z=[];for(let x=u;x>=0;x=P[x])w.push(x);for(let x=v;x>=0;x=P[x])z.push(x);
 while(w.length>1&&z.length>1&&w.at(-2)===z.at(-2)){w.pop();z.pop();}
 if(w.at(-1)!==z.at(-1))throw Error("cycle");
 return w.concat(z.slice(0,-1).reverse());
 }return null;
}
function check(g,p){if(new Set(p).size!==p.length)throw Error("duplicate");for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){qC++;if(g[p[i]].includes(p[j])!==(j===i+1))throw Error("not induced");}}
function literal(g,k){const B=g.map(x=>new Set(x));
 function dfs(path){qD++;if(path.length===k)return true;for(const v of g[path.at(-1)]){if(path.includes(v))continue;let ok=true;for(let i=0;i<path.length-1;i++)if(B[v].has(path[i])){ok=false;break;}if(ok&&dfs(path.concat(v)))return true;}return false;}
 for(let s=0;s<g.length;s++)if(dfs([s]))return true;return false;}
const T=Date.now(),lane={},counts={inputs:0,literal:0,uniform:0,mixed:0,coprime:0,skeletons:0,large:0},gcd=(a,b)=>b?gcd(b,a%b):a;
function run(H,els,small){
 const {g,paths,sum}=expand(H,els),n=g.length,R=rad(g),k=need(n,R,sum),m=els.length,a=H.length;
 const D=treePath(g),Q=D.slice(1,-1);check(g,Q); if(Q.length<2*R-2)throw Error("trim inequality");
 let P,used;
 if(R>=6){P=Q;used="large radius";}
 else if(m<a){P=D;used="tree";}
 else if(m===a){
 const C=cycle(g);if(!C||C.length<6)throw Error("bad girth");
 P=C.slice(1);if(P.length<Q.length)P=Q;used="one cycle";
 }else{
 const S=shortPath(H,5);
 if(S){used="four-edge lift";P=S;}
 else {if(a!==4||m>6)throw Error("small dense structure");P=shortPath(H,4);used="four-vertex dense";if(R>=5){used="four-vertex trim";P=null;}}
 if(P){const Z=[P[0]];for(let j=1;j<P.length;j++){qL++;Z.push(...paths.get(P[j-1]+","+P[j]).slice(1));}P=Z;}else P=Q;
 }
 check(g,P);if(P.length<k)throw Error(JSON.stringify({H,els,n,R,k,used,P}));
 if(small){if(!literal(g,k))throw Error("literal");counts.literal++;}
 counts.inputs++; if(!small)counts.large++;
 lane[used]=(lane[used]||0)+1;
 if(els.every(x=>x===els[0]))counts.uniform++;else{
 counts.mixed++;
 if(H.every(h=>h.length!==2)&&gcd(...[els.reduce(gcd),0])===1)counts.coprime++;
 }
}
for(let a=2;a<=5;a++){
 const E=[];for(let u=0;u<a;u++)for(let v=u+1;v<a;v++)E.push([u,v]);
 for(let mask=1;mask<2**E.length;mask++){
 const H=A(a);let m=0;for(let b=0;b<E.length;b++)if(mask>>b&1){add(H,...E[b]);m++;}
 if(m<a-1||distances(H,0).Q.length<a)continue;counts.skeletons++;
 for(let len=0;len<2**m;len++)run(H,Array.from({length:m},(_,i)=>2+(len>>i&1)),true);
 }}
let seed=0x1332026;const rnd=m=>((seed=(1664525*seed+1013904223)>>>0)>>>10)%m;
for(let i=0;i<1200;i++){
 const a=2+rnd(10),H=A(a);
 for(let v=1;v<a;v++)add(H,rnd(v),v);
 for(let u=0;u<a;u++)for(let v=u+1;v<a;v++)if(!H[u].includes(v)&&rnd(100)<(i%4)*14)add(H,u,v);
 const m=H.reduce((s,x)=>s+x.length,0)/2;
 run(H,Array.from({length:m},()=>2+rnd(i%4===0?28:i%4===1?5:3)),false);
}
return {counts,lane,qB,qT,qH,qC,qD,qL,ms:Date.now()-T};
})());
```
