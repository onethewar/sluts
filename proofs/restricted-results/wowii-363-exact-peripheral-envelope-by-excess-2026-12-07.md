# WOW II #363: exact peripheral-distance envelope at fixed domination excess

Founding research direction: BUGZ. AI-assisted proof and exact controls. Recorded 2026-12-07T08:03:46.920Z (UTC, not notarized).

## Source and scope

[UHD's WOW II #363](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) is listed open there, but Jonas J. Gebendorfer's [October 2026 counterexample and later attached certificate](https://github.com/google-deepmind/formal-conjectures/issues/7360) refute its printed half coefficient under the standard boundary/periphery interpretation. His order-27 test tree has total domination number 9, six isolated supports, and average \(151/25\), so the printed right side is \(451/50>9\). The same issue credits [levzzz5154's November 27 formalization](https://github.com/levzzz5154/open-problems-lean/blob/5fac952e5ea3aebe76ece3fc5f32999e99a34d87/Graffiti363Sharp.lean) of the sharp uniform replacement \(3/10\). We recovered the BUGZ manuscript rederiving that coefficient; neither the disproof nor the sharp uniform constant is claimed here as new. The result below is the exact envelope with **fixed** domination excess, and includes a pointwise attainment as well as a sharp average supremum. We have not run the external Lean files.

## Theorem

Let \(T\) be a tree on more than two vertices. Its support vertices are the vertices adjacent to leaves; \(i\) counts the isolated vertices of the support-induced subgraph. Write \(k=\gamma_t(T)-i\), where total domination requires a chosen neighbor even for selected vertices. Let \(P\) be the set of vertices of maximum eccentricity, \(b=\max_v d_T(v,P)\), and \(a\) the average positive distance to \(P\) (over vertices outside \(P\)). Then \(k\ge1\). The exact maximum of \(b\) over trees at fixed \(k\) is
\[
 B(1)=2,\qquad
 B(3m)=10m-1,\quad B(3m+1)=10m+3,\quad B(3m+2)=10m+4,
\]
with \(m\ge1\) in the first two progressions and \(m\ge0\) in the third. At \(k=1\) the maximum of \(a\) is \(4/3\). For every \(k\ge2\) the supremum of \(a\) is \(B(k)\) and is not attained.

## Upper bound via radius-two cells

All supports lie in every total dominating set. Remove the \(i\) isolated supports from a minimum set, leaving \(k\) vertices \(C\). Removed vertices cannot dominate one another, and each has a neighbor in \(C\). Every vertex is therefore within two steps of \(C\); in particular \(k\ge1\).

Take diametral endpoints \(x,y\). On the path between them, a radius-two ball covers at most five vertices so the length is at most \(5k-1\), and every point of the path is within \(\lfloor(5k-1)/2\rfloor\) of \(P\). For a vertex \(v\notin P\) off the path, let \(h\) be its attachment and let \(p,q,t\ge1\) be the arm lengths to \(x,y,v\). Setting \(s=\min(p,q)\) gives \(1\le t\le s-1\), since \(t=s\) would make \(v\) itself peripheral and \(t>s\) contradicts the diameter. The distance to \(P\) is at most \(s+t\). Shorten the longer of the two arms to length \(s\) for the purposes of a covering bound.

Project the centers \(C\) to this tripod subtree, which cannot increase their distances to points of the subtree. Use nearest-center cells with a fixed tie order. A cell is connected: on the path toward its own center, the competitor distance can decrease by at most the path distance, so the winning center stays winning (also with tie order). It has diameter at most four. The hub cell occupies prefixes of lengths \(u_1,u_2,u_3\) in the three arms, with pairwise sums at most four; other cells each lie in one arm and occupy at most five vertices. Hence if there are \(j_1,j_2,j_3\) non-hub cells on the arms, with sum at most \(k-1\), then
\[
 s\le \min(u_1+5j_1,u_2+5j_2),\qquad
 t\le \min(u_3+5j_3,s-1).
\]
We optimize this integer bound by allowing equality at the two maxima shown, imposing \(t\ge1\) and using \(\sum j_i=k-1\) (padding only enlarges the capacities). Call the resulting maximum \(F(k)\).

A coordinatewise maximal hub vector is a permutation of \((4,0,0),(3,1,1)\), or \((2,2,2)\), so evaluating the displayed min expressions on the following finite base suffices. A dash means no \(t\ge1\) case.

| \(k\) | permutations of (4,0,0) | permutations of (3,1,1) | (2,2,2) | \(F(k)\) |
|---:|---:|---:|---:|---:|
|1|–|–|3|3|
|2|–|4|3|4|
|3|9|9|9|9|
|4|9|11|13|13|
|5|14|14|14|14|

For \(k\ge6\) the maximum at \(k-3\) can be lifted by adding one cell to each arm, increasing \(s\) and \(t\) by five and \(F\) by ten at least. Conversely a maximizing tuple must have all \(j_i\ge1\) and \(t\ge6\). If a long arm has zero cells then \(s\le4\) and \(s+t\le7\). If the short arm has zero cells then \(t\le4\) and \(s+t\le\lfloor(5k+7)/2\rfloor\), using \(u_1+u_2\le4\). If the short arm has a cell but \(t\le5\), the analogous bound is \(\lfloor(5k+4)/2\rfloor\). Each is strictly below the lower value furnished by lifting the bases \(F(3)=9,F(4)=13,F(5)=14\); check \(k=6,7,8\) and note a lift adds ten versus at most eight on the other bounds. Thus subtracting one cell on each arm is permissible at an optimum: it subtracts five from both maxima for \(s,t\), keeps \(t\ge1\), and proves \(F(k)=F(k-3)+10\). For \(k\ge2\), both \(F(k)\) and the desired pointwise bound equal \(B(k)\), and the on-path bound is no larger.

At \(k=1\), the original minimum total dominating set consists of its isolated supports and one other vertex. All induced components must meet that other vertex (there are no edges between the isolated supports and every selected vertex has a selected neighbor), so the induced graph is a star. Each outside vertex has a neighbor there, and is a leaf: any further adjacency to that connected induced tree, or an edge between two outside vertices, creates a cycle using their attachment edges. There is at least one isolated support, since a singleton cannot totally dominate. The center has no outside leaf neighbor, since that would make it a support adjacent to an isolated support. Consequently the tree is either a star or a center adjacent to \(i\ge2\) supports each with private leaves. In the first case \(b=a=1\). In the second the leaves are precisely the periphery and the positive distances are \(i\) ones and one two; \(b=2,\ a=(i+2)/(i+1)\le4/3\). A five-vertex path attains both \(k=1\) bounds.

## Pointwise witnesses and the sharp average

For \(k=2\) use the tripod with lengths \(3,3,1\). Its three supports are isolated, and the supports and the depth-one vertex on each long arm totally dominate. Its short terminal is distance four from the two peripheral endpoints. Since the upper bound is strictly increasing in \(k\), it has exactly \(k=2\).

For \(k\ge3\) use tripods with equal long arm lengths \(s,s\) and short length \(t<s\), and pick center vertices \(C\) as follows. Depths run from the hub at zero; the listed arithmetic progressions end as specified.

| excess | \((s,t)\) | hub in \(C\)? | centers on each long arm | centers on short arm |
|---|---|---|---|---|
| \(3m\) | \((5m,5m-1)\) | no | \(3,8,\ldots,5m-2\) | \(2,7,\ldots,5m-3\) |
| \(3m+1,\ m\ge1\) | \((5m+2,5m+1)\) | yes | \(5,10,\ldots,5m\) | \(5,\ldots,5(m-1),5m-1\) |
| \(3m+2,\ m\ge1\) | \((5m+5,5m-1)\) | no | \(3,8,\ldots,5m+3\) | \(2,7,\ldots,5m-3\) |

Take all nonterminal core neighbors of these centers as designated supports. They are independent: on the same arm successive centers are separated by four or five, so their respective neighbor sets are nonadjacent, and with a hub center all depth-one supports are on distinct arms. In the cases without hub center, the two long arms start with supports at depth two and the short arm at depth one; no designated support is the hub. Add a private leaf to each designated support lacking one, where a core terminal already adjacent to it counts as one. By the stated depths every core terminal is adjacent to a designated support; no other vertex becomes a support. Each core vertex is within two of \(C\), as adjacent centers on each arm are at most five apart and the hub or short center covers the initial portions. This makes the union of the \(k\) centers and the designated supports totally dominating, including every added leaf. New leaves are at depth less than \(s\): the only potential long-arm depth-\(s\) leaf parents already have the core terminal and receive no new leaf. Thus the only peripheral vertices are the two long terminals, and the short terminal has distance \(s+t=B(k)\). The strictly increasing upper bound proves the excess is exactly \(k\).

For \(k\ge2\) clone the short terminal as many times as desired by adding leaves at its parent. The periphery and supports stay unchanged, the same total dominating set works, and all clones have distance \(B(k)\) to the periphery; the strictly increasing upper bound preserves the actual excess \(k\). Therefore \(a\to B(k)\). In any such finite tree (and in any competing tree with the same \(k\)) a neighbor of a peripheral leaf is nonperipheral and contributes distance one, so \(a<B(k)\). Together the formulas recover but do not claim priority for the uniform coefficient \(3/10\).

## Verification and remaining work

Exact finite controls: 2,504,880 cover profiles through excess 70, 20,809 tree records including 18,247 labelled trees through order seven, 2,048 seeded trees, and 514 constructed cases. 18,328 independent brute-force total-domination checks (2,281,664 subsets) and all-eccentricities comparisons on the same bounded subset. 508 pointwise and cloning cases through excess 128 and 5 replays of the prior disproof. 527,884 total input edges, 2643 ms final local replay, not a performance comparison. Records overlap. The theorem does not classify all pointwise extremizers or fix the optimum simultaneously at each order and excess. No upstream submission, independent referee acceptance, or prize claim.

Dependency-free JavaScript:

```js
function replay363Envelope(){
const T=Date.now(),stat={covers:0,nTest:0,exhaustive:0,brute:0,subsets:0,seeded:0,constructed:0,edges:0,limitChecks:0,priorRefutations:0};
const B=k=>k===1?2:k%3===0?10*(k/3)-1:k%3===1?10*((k-1)/3)+3:10*((k-2)/3)+4;
let seed=1258746;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8);
function add(a,u,v){a[u].push(v);a[v].push(u)}
function node(a,u){a.push([]);add(a,u,a.length-1);return a.length-1}
function dist(a,src){const q=[...src],d=Array(a.length).fill(-1);for(const u of src)d[u]=0;for(let i=0;i<q.length;i++)for(const w of a[q[i]])if(d[w]===-1){d[w]=d[q[i]]+1;q.push(w);}return [d,q.at(-1)];}
function dp(a,u,p){let children=a[u].filter(v=>v!==p).map(v=>dp(a,v,u));return [0,1].map(x=>{let s=x,g=Infinity;for(const f of children){let a=f[x],b=f[2+x],m=Math.min(a,b);s+=m;if(Number.isFinite(m))g=Math.min(g,b-m);}return [s+g,s]}).flat()}
function audit(a,tag,kWant,wWant){
 const n=a.length,leaf=a.map(r=>r.length===1),S=a.map(r=>r.some(x=>leaf[x])),iso=S.filter((x,j)=>x&&a[j].every(y=>!S[y])).length,f=dp(a,0,-1),g=Math.min(f[0],f[2]),k=g-iso;
 if(n<=11){let best=n,N=a.map(r=>r.reduce((s,x)=>s|(1<<x),0));for(let m=1;m<1<<n;m++){stat.subsets++;if(N.every(x=>m&x)){let q=0;for(let s=m;s;s&=s-1)q++;best=Math.min(q,best);}}if(g!==best)throw Error("solver");stat.brute++}
 const x=dist(a,[0])[1],[dx,y]=dist(a,[x]),[dy]=dist(a,[y]),D=dx[y],P=a.map((_,j)=>j).filter(j=>Math.max(dx[j],dy[j])===D);
 if(n<=11){let all=a.map((_,j)=>Math.max(...dist(a,[j])[0]));if(all.some((w,j)=>w!==Math.max(dx[j],dy[j])))throw Error("periphery");}
 const [ds]=dist(a,P),w=Math.max(...ds),pos=ds.filter(Boolean),sum=pos.reduce((x,y)=>x+y,0);
 if(k<1||w>B(k)||3*sum>10*k*pos.length||(k===1&&3*sum>4*pos.length)||(k>=2&&sum>=B(k)*pos.length))throw Error("bound");
 if(kWant!==undefined&&(k!==kWant||w!==wWant))throw Error(JSON.stringify({kWant,wWant,k,w,n}));
 stat[tag]++;stat.nTest++;stat.edges+=n-1;return {g,iso,avg:[sum,pos.length],k,w,ds,P};
}
function tripod(s,t){let a=[[]],p=[s,s,t].map(q=>{let v=0,P=[0];for(let i=0;i<q;i++){v=node(a,v);P.push(v);}return P});return {a,p}}
for(let k=1;k<=70;k++){let z=0;
for(let x=0;x<=4;x++)for(let y=0;y<=4-x;y++)for(let z0=0;z0<=4-Math.max(x,y);z0++)
 for(let i=0;i<k;i++)for(let j=0;i+j<k;j++){
 const s=Math.min(x+5*i,y+5*j),t=Math.min(z0+5*(k-1-i-j),s-1);if(t>=1)z=Math.max(z,s+t);stat.covers++;
 }
 if(z!==(k===1?3:B(k)))throw Error("cover");
}
for(let n=3;n<=7;n++)for(let q=0;q<n**(n-2);q++){let a=Array.from({length:n},()=>[]),P=[],f=Array(n).fill(1),s=q;for(let j=1;j<n-1;j++){let z=s%n;s=Math.floor(s/n);P.push(z);f[z]++;}for(let z of P){let u=f.indexOf(1);add(a,u,z);f[u]--;f[z]--;}add(a,f.indexOf(1),f.lastIndexOf(1));audit(a,"exhaustive")}
for(let j=0;j<2048;j++){const n=8+rnd()%100,a=Array.from({length:n},()=>[]);for(let i=1;i<n;i++)add(a,i,rnd()%i);audit(a,"seeded");}
let a=[[]];for(let j=0;j<4;j++)node(a,j);const p5=audit(a,"constructed",1,2);if(p5.avg.join("/")!=="4/3")throw Error("P5");
for(let k=2;k<=128;k++){
 const m=Math.floor(k/3),type=k%3,s=k===2?3:type===0?5*m:type===1?5*m+2:5*m+5,t=k===2?1:type===0?5*m-1:type===1?5*m+1:5*m-1;
 for(let clones of [0,8,64,512]){
  let {a,p}=tripod(s,t);
  if(k>2){
   let C=type===1?[0]:[];
   for(let arm=0;arm<3;arm++){
    const P=p[arm];
    if(type===1){for(let j=1;j<=m;j++)C.push(P[5*j-Number(arm===2&&j===m)]);}
    else for(let j=arm===2?2:3;j<=P.length-3;j+=5)C.push(P[j]);
   }
   if(C.length!==k)throw Error(JSON.stringify({C,k,s,t}));
   const Z=new Set(C.flatMap(v=>a[v].filter(w=>a[w].length!==1)));
   for(const v of Z)if(a[v].every(w=>a[w].length!==1))node(a,v);
  }
  for(let j=0;j<clones;j++)node(a,p[2][t-1]);
  const r=audit(a,"constructed",k,B(k));
  if(r.ds[p[2][t]]!==B(k)||r.P.length!==2||r.avg[0]<clones*B(k))throw Error("limit witness");
  stat.limitChecks++;
 }
}
for(let L of [10,11,17,37,64]){
 let {a,p}=tripod(5,4);node(a,p[0][2]);node(a,p[1][2]);node(a,p[2][1]);for(let j=1;j<L;j++)node(a,p[2][3]);let q=audit(a,"constructed",3,9);
 if(q.g!==9||q.iso!==6||q.avg[0]!==9*L+61||q.avg[1]!==L+15||q.avg[0]<=6*q.avg[1])throw Error(JSON.stringify(q));stat.priorRefutations++;
}
stat.ms=Date.now()-T;return stat
}
console.log(replay363Envelope());
```
