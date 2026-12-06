# WOW II #199: Nine independent vertices at connectivity five in split graphs

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded UTC: 2026-12-06T15:07:00.236Z (not notarized).

**Theorem.** Let G be a finite simple split graph with vertex connectivity 5 and largest induced tree of order at most 7. If its split partition has at most nine independent vertices, then G has a Hamiltonian path. The [preceding bound](https://github.com/onethewar/sluts/blob/c60d2a9282a3ec79ad24c31a06407f31ee366768/proofs/restricted-results/wowii-199-split-extra-independent-vertex-2026-12-06.md) covers eight independent vertices; [the connectivity ≥6 boundary](https://github.com/onethewar/sluts/blob/a9df55bd478d1b6f0b9c80f8d8b0ace97fb9b1c9/proofs/restricted-results/wowii-199-split-plus-four-high-connectivity-2026-12-06.md) covers k+4. Thus k+4 now holds for all k≥5. This is a restricted result for [DeLaViña's WOW II #199](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean); it is not Lean-certified.

### Closure constraints

Take nine independent columns and m clique rows. Column degrees are initially at least five, row sizes at most six, and original pairwise row symmetric differences at most five (a star or a double-star gives the corresponding induced tree). Thus m≥⌈45/6⌉=8. Close any absent cross edge when current column and row degrees sum to at least nine. Adding a universal apex makes this a [Bondy–Chvátal](https://doi.org/10.1016/0012-365X(76)90078-9) cycle-closure step: the augmented endpoint sum is at least m+10. Hence traceability descends from the terminal graph to G. If every row is full, alternate the nine columns with eight distinct rows and insert remaining rows at a clique-vertex gap by using two consecutive clique vertices between two columns (if there are no extra rows, alternate throughout).

Otherwise write u for the number of terminal full rows and v_j for the number of terminal nonfull neighbors of column j. A terminal nonfull row omitting j has size at most 8−u−v_j, hence at most 3. In any column the number of original omissions among the u full-side rows is bounded by u+v_j−5; its original degree was at least five. Each original full-side row omits at least three columns. Below, comparisons of symmetric differences always use original rows.

### Incomplete terminal: u≥5 is impossible

Let H={j:v_j>0}. If H is empty, any nonfull row was originally empty, so each full-side row originally had size at most five. Since u≤8 by the terminal missing-cell inequality, there cannot be 45 original incidences. This also handles u=8 because any nonfull row then has size zero.

* u=7: nonfull rows are singletons or zero. Once a column is hit, every nonempty nonfull row hits it, by the missing-cell inequality. Outside this one column each full-side row has at most five original hits (compare to a nonfull row supported in H). Therefore at least 3·7 omissions are needed outside H, exceeding capacity 2·8.
* u=6: if |H|≤2, each full-side row has at most five original hits outside H. On t=9−|H|≥7 untouched columns the omission demand is at least 6(t−5)>t, exceeding capacity. If |H|≥3, no nonfull row has size two, because it would have to contain all of H. Then v_j≤1 for every j: a double hit would force every nonempty nonfull row to hit that column. Total omission capacity is at most 18, equal to the minimum demand. Equality forces v_j=1 and exactly two omissions in each column, and both the four original full-side hits and the one nonfull hit are needed for degree five. Compare an original full-side row of size six at any of its omissions with the original singleton there: distance seven, impossible.
* u=5: if |H|≤3, at least six untouched columns must originally see every full-side row, contradicting comparison to a nonfull row. Otherwise no nonfull row has size three, since it would need to contain H. If some v_j≥3, every nonempty nonfull row contains j; a second column of v≥2 would force every size-two row to contain that column too, impossible with |H|≥4. Outside j the omission capacity is thus at most eight, but every full-side row omits at least two outside j. If instead all v_j≤2, at each original omission an original nonfull row must hit there (at most four others are full-side). Comparison to that row of size at most two bounds the omitting original row's size by five. Demand at least 20 exceeds capacity at most 18.

### Incomplete terminal: 0<u<5

Put a=5−u; every v_j≥a and an original full-side omission requires v_j>a (call such a column raised). There are at least three raised columns. If there are exactly three, every original full-side row sees the other six. At one omission there is an original nonfull neighbor (u<5). Its terminal row has size at most three; if three it contains all three raised columns, and if at most two it has at most one unraised column. The original symmetric difference from the six-element full-side row is at least six, a contradiction. So there are at least four raised columns and no terminal nonfull row of size three. Comparing at an original omission to an original nonfull row of size at most two shows that every original full-side row has size at most five and therefore at least four omissions. If the nonfull row is a singleton, the bound sharpens to size four, because a disjoint singleton adds one to the distance.

* If some v_j≥a+3, every nonempty nonfull row contains j. No second column can have v_i≥a+2, since size-two rows would all have to contain both i and j and some other column would then have no nonfull neighbors. There is capacity at most eight outside j, so 3u≤8, giving a≥3. For every i≠j choose two rows of type {i,j}. They are disjoint pairs as i varies. Chain the resulting paths through clique edges and insert j between two consecutive chosen row endpoints belonging to different paths; both see j.
* If every nonfull row is a singleton or zero and there is no such hub, omission capacity is at most 18 and each full-side row omits at least five. Thus u≤3 and a≥2. Choose two distinct singleton rows per column and chain.
* Otherwise there is a size-two nonfull row and no hub. Every size-two row must contain all columns with v_j=a+2, so at most two columns have extra omission capacity two. The total omission capacity is at most eleven. Thus u≤2. If u=1 then each column has at least four nonfull neighbors, while every nonfull row has size at most two. For h columns, double counting gives at least 2h neighbors. Hall's theorem on doubled column slots yields the required private pairs. If u=2, the two original full-side omission sets each have size at least four; the distance bound of five requires their intersection to have at least two elements. An intersection element must use capacity two, so the intersection is exactly the two columns with v_j=a+2=5. Also neither set can have size six or more, since 6+4−2·2>5. Both full-side rows therefore have original size at least four and miss both high columns. Each high column needs its five terminal nonfull neighbors already in the original graph. Any terminal size-two row consists of both high columns, so it was already that pair originally. Comparison with either original full-side row gives distance at least six. This contradiction eliminates u=2 in this subcase.

### Incomplete terminal: u=0; bypass double Hall

Here every column has at least five neighbors and every row has degree at most three. Keep exactly four incidences per column and take four disjoint copies of the resulting bipartite graph. For each original row of trimmed degree d, create 3−d new degree-four column vertices; each of these is adjacent to that row's four copies. This is a **simple** (3,4)-biregular graph. [Asratian and Casselgren, Theorem 1](https://arxiv.org/pdf/0706.1740#page=2), gives a pseudo path factor: each degree-four column is internal in a path. Delete the new column vertices and restrict to one copy. All original columns still have degree two in the resulting linear forest, as no dummy incidence touches them. Its nontrivial paths end at rows, so clique edges link the paths. Add any unused clique rows to a clique-row endpoint; the hub construction and the private-pair construction also permit this. This closes the last terminal stratum. As a separate corollary, the same lift solves the zero-full terminal at connectivity four with eight columns: the maximum row degree is still three and the minimum column degree is four. Double Hall is genuinely false here: take five rows with the same three columns and five private singletons for each of the other six columns. The three columns see only five rows, but chaining may share rows and still gives a Hamiltonian path.

The new transfer is the explicit simple four-copy lift plus the connectivity-five closure classification, not the existing path-factor theorem. Still open here: positive-full incomplete terminals at connectivity four, the connectivity-at-most-three k+4 boundary, k+5 and above, and nonsplit cases. No claim of priority, full conjecture solution, independent external review, or verified payment.

### Replay

**800/800 (100%)** eligible generated cases yielded edge-checked Hamiltonian paths (160 labeled cases per terminal family, including relabelings; 8,000 untargeted screened cases did not qualify). 54/160 zero-full fixtures fail double Hall and all have spanning paths. Main harness: 49.775 s wall, 0.168 s within construction and audit, 401,158 closure tests, 18,881 matching/switch probes, 2,046 pair candidates, 1,596 reverse switches, 34,493 original path edges verified, 64,076 Hall subsets, 54,876 lift edges across 160 lifts. Separate in-harness exact semantic control: one 24-vertex instance, all 16,777,215 nonempty induced subsets, plus independent memoized Hamiltonian DFS (23 attempts, 1 ms). A targeted semantic recheck on the same fixture used 735,471 eight-vertex induced sets and 55,455 deletions of at most five vertices (3 cuts found), 1049 ms. Separate overlap audit: 131,328 unordered omission-mask pairs, 11,340 admissible, 36 ms. These numbers are replay evidence, not estimates of theorem coverage.

Package-free JavaScript. The replay checks the lift's degree and simplicity directly and constructs paths independently by exact acyclic pair selection on the original terminal incidence in the zero-full stratum. It checks every edge after undoing closure. The literal induced-tree/connectivity subset check and exact memoized DFS are separate controls, not the proof of the unbounded-size theorem. No paid computation.

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0,pairs:0,lifts:0,liftEdges:0,hallFailures:0,hallSets:0};
let seed=2332199; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){const m=A.length,n=m+s,F=(1<<n)-1,V=Array.from({length:n},(_,i)=>i),N=V.map(i=>V.filter(j=>adj(A,s,i,j)));const failed=new Set();
 function go(i,left){if(!left)return true;const k=left*n+i;if(failed.has(k))return false;const cand=N[i].filter(j=>left>>j&1).sort((a,b)=>N[a].filter(j=>left>>j&1).length-N[b].filter(j=>left>>j&1).length);for(let j of cand){cnt.dp++;if(go(j,left^(1<<j)))return true;}failed.add(k);return false;}
 for(let i of V)if(go(i,F^(1<<i)))return true;return false;}
function literal(A,s,k){const n=A.length+s;let mt=0,cut=n-1;const T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 for(let M=1;M<1<<n;M++){cnt.subset++;const size=pop(M);if(size===1)continue;let R=M&(M-1),front=M^R;while(front){let v=31-Math.clz32(front&-front);front&=front-1;let B=T[v]&R;R^=B;front|=B;}if(R) cut=Math.min(cut,n-size);else if(size>mt){let e=0;for(let x=M;x;x&=x-1)e+=pop(T[31-Math.clz32(x&-x)]&M);if(e===2*(size-1))mt=size;}}
 if(cut!==k||mt>k+2)throw Error("literal definition mismatch");cnt.brute++;}

function chains(R,rows,s,cap=2){
 const m=R.length,opts=Array.from({length:s},(_,j)=>rows.filter(i=>R[i]>>j&1)),order=opts.map((_,j)=>j).sort((a,b)=>opts[a].length-opts[b].length),A=Array.from({length:m+s},()=>[]);
 function connected(x,y){const stack=[x],seen=new Set([x]);while(stack.length){const u=stack.pop();if(u===y)return true;for(const v of A[u])if(!seen.has(v)){seen.add(v);stack.push(v);}}return false;}
 function find(t){if(t===s)return true;const j=order[t],z=m+j,ls=opts[j];for(let a=0;a<ls.length;a++)for(let b=a+1;b<ls.length;b++){
  const x=ls[a],y=ls[b];cnt.pairs++;if(A[x].length>=cap||A[y].length>=cap||connected(x,y))continue;
  A[x].push(z);A[y].push(z);A[z]=[x,y];if(find(t+1))return true;A[x].pop();A[y].pop();A[z]=[];
 }return false;}
 if(!find(0))return null;const P=[],seen=new Set();
 for(let i=0;i<m;i++)if(A[i].length===1&&!seen.has(i)){let u=i;while(u>=0){seen.add(u);P.push(u);u=A[u].find(v=>!seen.has(v))??-1;}}
 if(P.filter(i=>i>=m).length!==s)throw Error("incomplete chain");
 return P;
}
function liftAudit(R,s){
 const m=R.length,D=R.map(()=>0), E=[];
 for(let j=0;j<s;j++){let k=0;for(let i=0;i<m&&k<4;i++)if((R[i]>>j)&1){D[i]++;E.push([j,i]);k++;}if(k!==4)throw Error("4");}
 const L=Array.from({length:4*s},()=>new Set()),Q=Array(4*m).fill(0);
 function link(x,y){if(L[x].has(y))throw Error("parallel");L[x].add(y);Q[y]++;cnt.liftEdges++;}
 for(let c=0;c<4;c++)for(const [x,y] of E)link(c*s+x,c*m+y);
 for(let y=0;y<m;y++)for(let h=D[y];h<3;h++){const x=L.length;L.push(new Set());for(let c=0;c<4;c++)link(x,c*m+y);}
 if(!L.every(x=>x.size===4)||!Q.every(x=>x===3))throw Error("biregular");
 cnt.lifts++;
}

function solve(A,s,k){const m=A.length,n=m+s,F=(1<<s)-1,R=A.slice(),J=[],col=Array(s).fill(0),d=R.map(pop);
 for(let i=0;i<m;i++)for(let j=0;j<s;j++)if(R[i]>>j&1)col[j]++;
 let ch=true;while(ch){ch=false;for(let i=0;i<m;i++)for(let j=0;j<s;j++)if(!(R[i]>>j&1)){cnt.closure++;if(d[i]+col[j]>=s){R[i]|=1<<j;d[i]++;col[j]++;J.push([i,j]);ch=true;}}}
 const full=R.flatMap((x,i)=>x===F?[i]:[]), u=full.length, a=k-u, pos=R.flatMap((x,i)=>x>0&&x<F?[i]:[]), nd=Array(s).fill(0);
 for(let i of pos)for(let j=0;j<s;j++)if(R[i]>>j&1)nd[j]++;
 let P=[], kind="full";const privateOptions=(j)=>pos.filter(i=>R[i]>>j&1);
 if(u===m){for(let j=0;j<s;j++){P.push(m+j);if(j<m)P.push(j);}for(let i=s;i<m;i++)P.push(i);}
 else{
  if(u>=k)throw Error("forbidden full band "+[k,u]);
  const hub=u>0?nd.findIndex(v=>v>=a+3):-1;
  if(u===0){kind="zero-full";liftAudit(R,s);for(let h=1;h<=F;h++){cnt.hallSets++;if(pos.filter(i=>R[i]&h).length<2*pop(h)){cnt.hallFailures++;break;}}P=chains(R,pos,s);if(!P)throw Error("path factor");}
  else if(hub>=0){kind="star";const used=new Set();for(let j=0;j<s;j++)if(j!==hub){let [x,y]=privateOptions(j);if(y==null||used.has(x)||used.has(y))throw Error("star");used.add(x);used.add(y);P.push(x,m+j,y);}P.splice(3,0,m+hub);}
  else{
   kind=pos.some(i=>d[i]===2)?"positive-double":"positive-single";
   const M=Array(m).fill(-1);
   function augment(j,seen){for(let i of privateOptions(j%s)){cnt.probes++;if(seen[i])continue;seen[i]=true;if(M[i]<0||augment(M[i],seen)){M[i]=j;return true;}}return false;}
   for(let j=0;j<2*s;j++)if(!augment(j,Array(m).fill(false)))throw Error("double Hall "+[k,u,kind,j,JSON.stringify(R)]);
   const inv=[];M.forEach((j,i)=>{if(j>=0)inv[j]=i;});for(let j=0;j<s;j++)P.push(inv[j],m+j,inv[j+s]);
  }
  const U=new Set(P);for(let i=0;i<m;i++)if(!U.has(i))P.push(i);
 }
 cnt.terminal[kind]=(cnt.terminal[kind]||0)+1;
 P.push(n);
 for(let t=J.length-1;t>=0;t--){let [c,j]=J[t],y=m+j;R[c]^=1<<j;
 let x=P.indexOf(c),b=P.indexOf(y),L=P.length;if(!((x+1)%L===b||(b+1)%L===x))continue;
 if((b+1)%L===x){x=b;}const Z=Array.from({length:L},(_,h)=>P[(x+1+h)%L]);
 const edge=(i,j)=>i===n||j===n||adj(R,s,i,j);let cut=-1;
 for(let i=1;i+1<L;i++){cnt.probes++;if(edge(Z[0],Z[i+1])&&edge(Z[i],Z[L-1])){cut=i;break;}}if(cut<0)throw Error("cycle undo");
 P=Z.slice(0,cut+1).concat(Z.slice(cut+1).reverse());cnt.switches++;
 }
 let at=P.indexOf(n);P=P.slice(at+1).concat(P.slice(0,at));
 if(P.length!==n||new Set(P).size!==n)throw Error("vertices");for(let i=1;i<n;i++){cnt.verifyEdges++;if(!adj(A,s,P[i-1],P[i]))throw Error("bad path "+JSON.stringify({k,m,kind,i,P,A,R,J}));}return kind;}
const cases=[];
function test(A,s,k,lit=false,DP=false,label=null){cnt.raw++;let c=Array(s).fill(0);for(let a of A)for(let j=0;j<s;j++)if(a>>j&1)c[j]++;
 const ok=Math.min(...c)===k&&A.every(x=>pop(x)<=k+1)&&A.every((x,i)=>A.slice(i+1).every(y=>pop(x^y)<=k));if(!ok){if(label)throw Error("bad generated "+label+" "+[s,k,Math.min(...c)]);return;}
 cnt.qual++;const t=Date.now(), got=solve(A,s,k);cnt.constructMs+=Date.now()-t;if(label&&label!==got)throw Error("stratum "+[label,got]);if(lit)literal(A,s,k);if(DP){let t=Date.now();if(!exact(A,s))throw Error("DP");cnt.dpOK++;cnt.dpMs+=Date.now()-t;}
}

function design(kind,r){
 const s=9,F=511,A=[];
 if(kind==="full"){for(let j=3;j<9;j+=2)for(let b=0;b<5;b++)A.push(7|(3<<j));}
 else if(kind==="zero-full"){
  if(r%3===0){for(let b=0;b<5;b++){A.push(7);for(let j=3;j<9;j++)A.push(1<<j);}}
  else if(r%3===1){for(let b=0;b<5;b++){let Q=perm(8).map(x=>x+1);A.push(1|(1<<Q[0])|(1<<Q[1]));for(let i=2;i<8;i+=2)A.push((1<<Q[i])|(1<<Q[i+1]));}}
  else{for(let b=0;b<5;b++){let Q=perm(s);for(let i=0;i<9;){let k=Math.min(1+rand(2),9-i),x=0;for(let z=0;z<k;z++)x|=1<<Q[i++];A.push(x);}}}
 }
 else{
  A.push(F^(kind==="star"?63:31));
  for(let j=kind==="star"?1:0;j<s;j++)for(let b=0;b<5;b++)A.push((1<<j)|(kind==="star"?1:0));
  if(kind==="positive-double"){let j=0,l=5;let i=A.indexOf(1<<j,1),t=A.indexOf(1<<l,1);A[i]|=1<<l;A.splice(t,1);}
 }
 let idx=perm(A.length),P=perm(s);return idx.map(i=>P.reduce((n,j,p)=>n|((A[i]>>p&1)<<j),0));
}
for(const kind of ["full","zero-full","positive-single","positive-double","star"])for(let r=0;r<160;r++){const A=design(kind,r);test(A,9,5,kind==="full"&&r<1,kind==="full"&&r<1,kind);}
for(let r=0;r<8000;r++){const m=8+rand(9),A=Array.from({length:m},()=>{let x=511,q=3+rand(5),p=perm(9);for(let j=0;j<q;j++)x^=1<<p[j];return x;});test(A,9,5);}
if(cnt.dpOK!==1||Object.keys(cnt.terminal).length!==5||cnt.hallFailures===0)throw Error("coverage");
cnt.totalMs=Date.now()-time;console.log(JSON.stringify(cnt));

```

Omission overlap audit:

```js
const start=Date.now();let checked=0,admissible=0;const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};for(let x=0;x<512;x++)for(let y=x;y<512;y++){checked++;const a=pop(x),b=pop(y),h=pop(x&y);if(a>=4&&b>=4&&h<=2&&pop(x^y)<=5){admissible++;if(h!==2||a>5||b>5)throw Error("omission overlap");}}console.log(JSON.stringify({checked,admissible,ms:Date.now()-start}));
```

Targeted semantic recheck (using the replay helpers above, in place of its final test loops):

```js
function semanticControl(A,s){const n=A.length+s,F=(1<<n)-1,T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 function conn(M){let R=M&(M-1),f=M^R;while(f){const x=f&-f;f^=x;const b=T[31-Math.clz32(x)]&R;R^=b;f|=b;}return !R;}
 let tree=0,cut=0,cuts=0;
 function subsets(i,left,M,cb){if(!left){cb(M);return;}for(let k=i;k<=n-left;k++)subsets(k+1,left-1,M|(1<<k),cb);}
 subsets(0,8,0,M=>{tree++;let e=0;for(let q=M;q;q&=q-1)e+=pop(T[31-Math.clz32(q&-q)]&M);if(e===14&&conn(M))throw Error("induced tree order 8");});
 for(let k=0;k<=5;k++)subsets(0,k,0,M=>{cuts++;if(!conn(F^M)){if(k<5)throw Error("vertex cutoff");cut++;}});
 if(!cut)throw Error("no five-cut");return {tree,cuts,cut};
}
const control=semanticControl(design("full",0),9);
console.log(JSON.stringify({...control,ms:Date.now()-time}));
```
