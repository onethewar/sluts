# WOW II #133 with one cycle in the core of non-degree-two vertices

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T19:31:17.599Z (UTC, not notarized).

**Theorem.** Let G be a finite connected simple graph of radius r with at least two vertices. Write B for its vertices of degree other than two. If G[B] has exactly one cycle, of length c, put h = 2r−2. The maximum induced-path order P satisfies

    P ≥ max { r+1, ceil(2h/3), min(h, max(h−c+2, ceil((h+c−2)/2))) }.

Let L be the mean independence number of open neighborhoods. Then L < 4. In particular P ≥ r+L for r ≥ 14. The cycle-sensitive bound also proves P ≥ r+L if r ≥ c+4, or if c ≥ 11 and r ≥ 6. The graph may have arbitrarily many cycles outside G[B] and need not be a cactus.

For graphs containing a four-cycle, the remaining target P ≥ r+1 already follows from a shortest path. For C4-free graphs the preceding inequality P ≥ r+L on the declared radius domain is a restricted case of [WOW II #133 as stated in Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L343-L375). It is not a proof of the full conjecture.

## Proof

Remove one edge e from the unique cycle of G[B]. Extend the resulting forest on B to a spanning tree T of G. The tree cannot contain e, since it already contains the rest of the core cycle. Any edge of G[B] other than e cannot be a chord of a T-path: that edge belongs to T, whose path between its endpoints is unique.

Take a diametral path of T and delete its two end vertices. If its surviving order is m, then m ≥ h, because rad(T) ≥ r and diam(T) ≥ 2rad(T)−1. Every surviving vertex whose G-degree is two already has both its G-neighbors on the original tree path immediately next to it, so it cannot create a chord among surviving vertices. Thus this trimmed path has at most one chord, e.

If there is no chord, its m vertices give the claimed two bounds involving h. Otherwise write the chord as ij in 1-based order along the path, i < j. The T-path from i to j has length c−1 (the rest of the core cycle), so j−i = c−1. The prefix ending just before j, the suffix starting just after i, and the path joining the two outside tails via the chord are induced. Their respective orders are j−1, m−i, and m−c+2. The three sum to 2m, and the first two sum to m+c−2. This proves both lower bounds by m ≥ h. The separate bound r+1 is the order of a shortest path to a farthest vertex from a center.

For the local bound, write D = V(G) minus B and let d count the edges with both endpoints in D. There are at most |B| edges internal to B. All other edges number exactly 2|D|−d by the degree-two count. Consequently |E(G)| ≤ 2|V(G)|−|B|−d, and L ≤ 2|E(G)|/|V(G)| < 4 since B is nonempty. In a C4-free graph one can compute L exactly from L = (2|E(G)|−3t)/|V(G)| where t counts triangles: any open neighborhood induces a matching plus isolated vertices, and the matching edges summed over neighborhoods count each triangle three times.

If r ≥ 14, ceil(2h/3) ≥ r+4. If r ≥ c+4, both h and h−c+2 are at least r+4. If c ≥ 11 and r ≥ 6, both h and ceil((h+c−2)/2) are at least r+4. In all three cases this proves the target. In individual instances it suffices for the displayed bound to reach r+ceil(L).

## Replay and scope

Before: [the forest-core proof](https://github.com/onethewar/sluts/blob/a74e7d7ee682969bf924e02c0b73ae581c88fd71/proofs/restricted-results/wowii-133-degree-two-complement-forest-2026-12-06.md) covered no cycles in G[B]. After: one core cycle with a constructive three-path certificate and the stated size conditions.

The replay screens all 33,866 labelled graphs of orders 2–6 and 336 seeded non-cactus designs with one core cycle. The latter all meet the stronger P ≥ r+L target by constructed certificates (308/308 C4-free designs). Across both populations, 5,466 graphs have one core cycle and 1,360 of their trimmed paths actually expose the single chord. Independent induced-path search confirms 120/120 small C4-free graphs in the class, 32/32 larger sampled certificates, and 286/286 small synthetic chord cases. All 2,925 synthetic chord placements satisfy the three-path bounds. Work: 22,427 path validations, 1,548,117 checked vertex pairs, 61,944 radius BFS traversals, 61,944 local-independence requests, 150,714 neighborhood search nodes and 8,197 induced-path search nodes. Measured 1.969 s for the replay, including 77 ms for the synthetic batch. These are fixture counts, not general-conjecture coverage.

Remaining: smaller-radius cyclic cores not reached by the bound and graphs with multiple cycles in G[B]. No external review, formal proof certification, or prize claim.

Save the following as `replay.js` and run `node replay.js` without dependencies.

```js

const T=Date.now();
let state=4261509;
function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>7)%n;}
const mk=n=>Array.from({length:n},()=>[]);
const edge=(a,u,v)=>{a[u].push(v);a[v].push(u);};
function DS(n){const p=Array.from({length:n},(_,j)=>j), f=x=>p[x]===x?x:(p[x]=f(p[x]));return (x,y)=>{x=f(x);y=f(y);if(x===y)return false;p[y]=x;return true;};}
function bfs(a,s){const d=new Int32Array(a.length).fill(-1),p=new Int32Array(a.length).fill(-1),q=[s];d[s]=0;for(let i=0;i<q.length;i++)for(const v of a[q[i]])if(d[v]<0){p[v]=q[i];d[v]=d[q[i]]+1;q.push(v);}const z=q.at(-1);return {d,p,z,all:q.length,e:d[z]};}
function forestTree(a){const n=a.length,t=mk(n),join=DS(n),later=[];let high=0,M=0;
 for(let u=0;u<n;u++)for(const v of a[u])if(u<v){M++;if(a[u].length!==2&&a[v].length!==2){high++;if(!join(u,v))return null;edge(t,u,v);}else later.push([u,v]);}
 for(const [u,v] of later)if(join(u,v))edge(t,u,v);
 return {t,high,M};
}
let neighborhoods=0,neighborhoodMasks=0,radiusBfs=0,independentNodes=0;
function al(a,u){neighborhoods++;const b=a[u],k=b.length;if(k<2)return k;const M=Array.from({length:k},(_,i)=>b.reduce((v,x,j)=>a[b[i]].includes(x)?v|(1n<<BigInt(j)):v,0n));if(M.every(x=>!x))return k;
 let ans=0;function f(i,s,c){neighborhoodMasks++;if(c+k-i<=ans)return;if(i===k){ans=c;return;}if(!(M[i]&s))f(i+1,s|(1n<<BigInt(i)),c+1);f(i+1,s,c);}f(0,0n,0);return ans;}
function enough(a,k){function rec(v,used){independentNodes++;if(used.length>=k)return true;for(const w of a[v])if(!used.includes(w)&&used.slice(0,-1).every(u=>!a[u].includes(w))&&rec(w,used.concat(w)))return true;return false;}return a.some((_,v)=>rec(v,[v]));}
function checkPath(a,s){if(new Set(s).size!==s.length)throw Error("repeat");for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++)if(a[s[i]].includes(s[j])!== (j===i+1))return false;return true;}

const data={enumerated:0,connected:0,oneCycle:0,forest:0,rejected:0,capacity:0,c4free:0,provedTarget:0,provedC4Free:0,exactDFS:0,chordActive:0,synthetic:0,large:0,calcPaths:0,knownNonCactus:0,edgeAudit:0,minNewRadius:null,smallExact:0,smallPass:0,smallFail:0,synthExact:0};
function path(d,z){const out=[];for(let k=z;k>=0;k=d.p[k])out.push(k);return out;}
function splitTree(a){
 const n=a.length,B=a.map(x=>x.length!==2),t=mk(n),join=DS(n),later=[],off=[];let m=0,h=0,dd=0;
 for(let i=0;i<n;i++)for(const j of a[i])if(i<j){m++;if(B[i]&&B[j]){h++;if(join(i,j))edge(t,i,j);else off.push([i,j]);}else{if(!B[i]&&!B[j])dd++;later.push([i,j]);}}
 for(const q of later)if(join(...q))edge(t,...q);
 return {B,t,m,h,dd,off};
}
function pieces(q,i,j){return [q.slice(0,j),q.slice(i+1),q.slice(0,i+1).concat(q.slice(j))];}
function checked(a,s){data.calcPaths++;data.edgeAudit+=s.length*(s.length-1)/2;if(!checkPath(a,s))throw Error("path verification");}
function run(a,mode,known=false){const n=a.length;
 if(mode==="enumerate")data.enumerated++;else data.large++;
 if(bfs(a,0).all!==n)return;data.connected++;
 const S=splitTree(a);if(S.off.length!==1){data[S.off.length?"rejected":"forest"]++;if(mode!=="enumerate")throw Error("fixture");return;}
 data.oneCycle++;if(known)data.knownNonCactus++;
 const [x,y]=S.off[0],c=bfs(S.t,x).d[y]+1;
 let r=n,center=0;for(let v=0;v<n;v++){radiusBfs++;const e=bfs(a,v).e;if(e<r){r=e;center=v;}}
 const p=bfs(a,center),short=path(p,p.z);checked(a,short);
 let c4=false,tri=0;for(let i=0;i<n;i++){for(const j of a[i])if(j>i)for(const k of a[j])if(k>j&&a[i].includes(k))tri++;
  for(let j=i+1;j<n;j++)if(a[i].filter(k=>a[j].includes(k)).length>=2)c4=true;}
 const L=a.reduce((t,_,i)=>t+al(a,i),0);
 if(L>=4*n||S.m>2*n-S.B.filter(Boolean).length-S.dd||!c4&&L!==2*S.m-3*tri)throw Error("mean");
 data.capacity++;
 if(!c4)data.c4free++;
 const d=bfs(S.t,bfs(S.t,0).z),trim=path(d,d.z).slice(1,-1),m=trim.length;
 if(m<2*r-2)throw Error("diameter");
 let u=trim.indexOf(x),v=trim.indexOf(y),best=short.length;
 if(u<0||v<0){checked(a,trim);best=Math.max(best,m);}
 else{data.chordActive++;if(u>v)[u,v]=[v,u];if(v-u!==c-1)throw Error("fundamental cycle");for(const q of pieces(trim,u,v)){checked(a,q);best=Math.max(best,q.length);}}
 const ell=2*r-2,F=Math.max(r+1,Math.ceil(2*ell/3),Math.min(ell,Math.max(ell-c+2,Math.ceil((ell+c-2)/2))));
 if(best<F||r>=14&&F<r+4||c>=11&&r>=6&&F<r+4)throw Error("guarantee");
 const k=r+Math.ceil(L/n);
 if(mode==="enumerate"&&!c4){data.smallExact++;if(enough(a,k))data.smallPass++;else data.smallFail++;}
 if(best>=k){data.provedTarget++;if(!c4){data.provedC4Free++;data.minNewRadius=Math.min(data.minNewRadius??r,r);}
 if(mode==="large"&&n<=48&&data.exactDFS<32){if(!enough(a,k))throw Error("independent DFS");data.exactDFS++;}}
}
for(let n=2;n<=6;n++){const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);for(let m=0;m<1<<pairs.length;m++){const a=mk(n);for(let k=0;k<pairs.length;k++)if(m>>k&1)edge(a,...pairs[k]);run(a,"enumerate");}}
for(let c=3;c<=14;c++)for(let rep=0;rep<28;rep++){
 const a=mk(c+1);for(let j=0;j<c;j++)edge(a,j,(j+1)%c);
 for(let i=0;i<c;i++)for(let j=i+1;j<=c;j++)if(!a[i].includes(j)&&(j===c||rng(4)===0)){let x=i;const len=2+rng(3);for(let t=0;t<len;t++){const y=a.length;a.push([]);edge(a,x,y);x=y;}edge(a,x,j);}
 const [[x,y]]=splitTree(a).off;
 for(const start of [x,y]){let x=start, len=2+((rep*5)%35)+(start===y?rep%4:0);while(len--){const y=a.length;a.push([]);edge(a,x,y);x=y;}}
 run(a,"large",true);
}
const bruteStart=Date.now();
for(let m=3;m<=27;m++)for(let i=0;i<m;i++)for(let j=i+2;j<m;j++){
 const a=mk(m),q=Array.from({length:m},(_,i)=>i);for(let k=1;k<m;k++)edge(a,k-1,k);edge(a,i,j);const c=j-i+1,P=pieces(q,i,j);for(const p of P)checked(a,p);
 if(P.reduce((t,p)=>t+p.length,0)!==2*m||Math.max(...P.map(p=>p.length))<Math.max(Math.ceil(2*m/3),m-c+2,Math.ceil((m+c-2)/2)))throw Error("three-way identity");
 if(m<=13){if(!enough(a,Math.max(...P.map(p=>p.length))))throw Error("independent path search");data.synthExact++;}
 data.synthetic++;
}
console.log(JSON.stringify({data,neighborhoods,neighborhoodMasks,radiusBfs,independentNodes,totalMs:Date.now()-T,syntheticMs:Date.now()-bruteStart}));

```
