# WOW II #199: Eight independent vertices at connectivity four in split graphs

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT. Recorded 2026-12-06T15:32:15.148Z (UTC, not notarized).

**Theorem.** A finite simple 4-connected split graph with a largest induced tree of order at most six has a Hamiltonian path whenever its split partition has at most eight independent vertices. In fact the proof needs only that every independent vertex has at least four neighbors in the clique. The [earlier bound](https://github.com/onethewar/sluts/blob/c60d2a9282a3ec79ad24c31a06407f31ee366768/proofs/restricted-results/wowii-199-split-extra-independent-vertex-2026-12-06.md) handles at most seven independent vertices at connectivity four. Together with the [connectivity-five proof](https://github.com/onethewar/sluts/blob/d947b6e96c0aa32bc0feda2d96249af6cc433434/proofs/restricted-results/wowii-199-split-nine-connectivity-five-2026-12-06.md) and its higher-connectivity antecedent, this settles the split k+4 boundary for all k≥4. This is a restricted result for [WOW II #199](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean).

For eight columns and m clique rows, the original matrix has column degrees at least four, row sizes at most five and pairwise row symmetric differences at most four, by induced stars and double-stars. In particular m≥⌈32/5⌉=7. Add a missing edge when its current row and column sizes sum to at least eight: adding a universal apex reduces reversal to [Bondy–Chvátal cycle closure](https://doi.org/10.1016/0012-365X(76)90078-9), as in the linked earlier proof. An all-full terminal is traceable by alternation and insertion of extra clique rows. Otherwise let u count terminal full rows, v_j count terminal nonfull neighbors of column j, and H={j:v_j>0}. An absent terminal cell has row size at most 7−u−v_j. A column j allows at most u+v_j−4 original omissions among the full-side rows. Every original full-side row has at least three omissions. Distances and original omission counts are always calculated before closure.

### Exclude u≥4 in an incomplete terminal
If H is empty, compare to an original empty row. Each full-side row originally contains at most four columns and u≤7, insufficient for 32 original hits; this includes u=7. If u=6, nonfull degrees are at most one and all positive rows meet the same column j by the missing-cell bound. Each full-side row has at most four hits outside j by comparison to a nonfull row supported there. Demand at least 3·6 outside j exceeds capacity 2·7.

If u=5 and |H|≤2, on t≥6 untouched columns there are at most four hits per full-side row, by comparison to a nonfull row; demand 5(t−4)>t. If |H|≥3 then nonfull rows are singletons or zero, since a size-two row would cover H. Each v_j≤1, since a double hit forces all singletons there. At most 16 omissions are allowed and at least 15 occur. In particular some column has two omissions. That column must have v_j=1 and the singleton hit must be original, since the three remaining full-side rows cannot alone supply four hits. An omitting full-side row then has size at most three (its distance to that singleton is its own size plus one), so total omissions are at least 5+4·3=17, a contradiction.

If u=4 and |H|≤3, at least five untouched columns must see all full-side rows originally, again a contradiction by comparison to a nonfull row. Otherwise nonfull degrees are at most two. If some v_j≥3, every nonempty nonfull row contains j; any other v_i≥2 would force all pairs to contain both, impossible with |H|≥4. Demand outside j at least 2·4 exceeds capacity seven. If every v_j≤2, at each omission an original nonfull neighbor is necessary, since the other full-side rows supply at most three. Comparing to its original row of size at most two gives original size at most four for the omitting row. There must consequently be 16 omissions and capacity is at most 16. Every column is omitted twice, so the four original omission sets, each of size four, have total pairwise intersection eight. But distance at most four implies an intersection of at least two for each of the six pairs, giving at least 12.

### Positive u≤3
Write a=4−u. Everywhere v_j≥a, and omissions lie only in raised columns where v_j>a. There are at least three such columns. With exactly three, every full-side row originally contains the five others. At any omission its original nonfull neighbor has at most one unraised entry: if its terminal size is three, it contains all three raised columns; otherwise its terminal size is at most two. The original row distance is at least five, a contradiction. With four or more raised columns no nonfull size-three row survives. At any original omission, there is an original nonfull neighbor of size at most two, forcing original full-side row size at most four, hence at least four omissions. A singleton at an omission sharpens this to at least five omissions.

1. **Some v_j≥a+3.** All positive nonfull rows contain j. Any second column having v≥a+2 would force all pairs to that same pair, leaving another column without its required a hits. Thus outside j the omission capacity is at most seven and demand is at least 3u, implying a≥2. For each i≠j take two rows {i,j}, creating disjoint row-column-row paths, then link them with clique edges and insert j on one link.
2. **Only singletons and zero rows, no such hub.** Each full-side row has at least five omissions and every column has capacity at most two. If u=3, each of the three pairs of omission sets would intersect at least three times by distance at most four, but the sum of the intersections is at most eight (capacity two per column). Thus u≤2 and a≥2. Take two private singleton rows per column.
3. **A size-two row, no such hub.** Every size-two row contains each of the columns with v=a+2, so there are at most two of these and the total omission capacity is at most ten. This forces u≤2. If u=2, the two omission sets of size at least four intersect in at least two columns; only a column with v=a+2 can be in both. They therefore intersect exactly in the two high columns and both sets have exactly four elements by the distance bound. A high column, absent originally in both full-side rows, needs all four terminal nonfull neighbors originally. Thus a terminal size-two row, necessarily consisting of both high columns, already consisted of both originally. It is disjoint from an original row of size four, a contradiction. If u=1, every column has at least three nonfull neighbors and every nonfull row has degree at most two. Choose any two neighbors for each column. Each component is a path or a cycle. In any cycle a column has an unused incident edge to a row outside that cycle (cycle rows already use their full two incident edges). That row has selected degree at most one, so replacing one cycle edge at the column by this unused edge opens the cycle and creates no new one. Repeat; the resulting paths have row endpoints, so join them via clique edges.

### Zero full rows
The terminal cross graph has column minimum degree four and row maximum degree three. Keep four edges per column, make four copies, and for a row of degree d add 3−d new columns each adjacent to the four copies of that row. Apply [Asratian–Casselgren, Theorem 1](https://arxiv.org/pdf/0706.1740#page=2) to the simple (3,4)-biregular graph. Deleting the new columns and taking one copy preserves selected degree two in each original column in its linear forest. Link its paths via clique edges. In all incomplete cases unused rows can be appended to a row endpoint before reversing closure.

The known path-factor theorem is not claimed as new. The advance is the new omission intersection bound and the direct cycle-opening repair in the positive-full degree-two stratum. Unrestricted #199 and the split k+4 boundary for k≤3 are not resolved. No prize claim, priority claim, or external review.

### Replay

**1,000/1,000 (100%)** qualifying labeled fixtures returned verified Hamiltonian paths in the original graph, 200 per terminal stratum (some relabelings). All 10,000 untargeted random matrices were screened but did not qualify. The independent memoized endpoint solver returned yes in 4/4 dense controls, 76 attempted extensions and 1 ms. A literal 20-vertex audit checked 77,520 induced seven-vertex subsets and 6,196 deletions of at most four vertices (3 separating sets), 91 ms. Any tree with at least seven vertices contains an induced subtree of size seven, so the bounded-size audit suffices on that fixture.

Main replay 654 ms total; 131 ms within construction and original path verification. Measured 275,223 missing-cell tests, 14,481 matcher and reverse-switch probes, 1,900 successful reverse switches, 29,543 original path edges, 1,976 acyclic-pair candidates, 200 degree-and-simplicity lift audits (49,716 edges), and 40,876 double-Hall subsets (67/200 zero-full fixtures violate double Hall). The degree-two repair opened 800 cycles in the main fixtures and 1,459 in 1,200/1,200 separately built controls (22,337 chain edges checked including clique joins). Distinct omission audit: 58,363 four-row search nodes, 117,054 three-row nodes, and 32,896 unordered two-row mask pairs in 74 ms. No paid execution, no Lean certification, and the replay counts are not an estimate of theorem coverage.

Package-free JavaScript:

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0,pairs:0,lifts:0,liftEdges:0,hallFailures:0,hallSets:0,cycles:0,cycleControls:0,ctrlEdges:0};
let seed=2332199; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){const m=A.length,n=m+s,F=(1<<n)-1,V=Array.from({length:n},(_,i)=>i),N=V.map(i=>V.filter(j=>adj(A,s,i,j)));const failed=new Set();
 function go(i,left){if(!left)return true;const k=left*n+i;if(failed.has(k))return false;const cand=N[i].filter(j=>left>>j&1).sort((a,b)=>N[a].filter(j=>left>>j&1).length-N[b].filter(j=>left>>j&1).length);for(let j of cand){cnt.dp++;if(go(j,left^(1<<j)))return true;}failed.add(k);return false;}
 for(let i of V)if(go(i,F^(1<<i)))return true;return false;}
function semanticControl(A,s){const n=A.length+s,F=(1<<n)-1,T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 function conn(M){let R=M&(M-1),f=M^R;while(f){const x=f&-f;f^=x;const b=T[31-Math.clz32(x)]&R;R^=b;f|=b;}return !R;}
 let tree=0,cut=0,cuts=0;
 function subsets(i,left,M,cb){if(!left){cb(M);return;}for(let k=i;k<=n-left;k++)subsets(k+1,left-1,M|(1<<k),cb);}
 subsets(0,7,0,M=>{tree++;let e=0;for(let q=M;q;q&=q-1)e+=pop(T[31-Math.clz32(q&-q)]&M);if(e===12&&conn(M))throw Error("induced tree order 7");});
 for(let k=0;k<=4;k++)subsets(0,k,0,M=>{cuts++;if(!conn(F^M)){if(k<4)throw Error("vertex cutoff");cut++;}});
 if(!cut)throw Error("no four-cut");return {tree,cuts,cut};
}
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

function openCycles(R,pos,s){
 const m=R.length, A=Array.from({length:m+s},()=>[]), options=Array.from({length:s},(_,j)=>pos.filter(i=>R[i]>>j&1));
 function insert(x,y){A[x].push(y);A[y].push(x);}
 function del(x,y){A[x].splice(A[x].indexOf(y),1);A[y].splice(A[y].indexOf(x),1);}
 for(let j=0;j<s;j++){if(options[j].length<3)throw Error("low column");for(const i of options[j].slice(0,2))insert(i,m+j);}
 while(true){
  const used=new Set();let col=-1;
  for(let i=0;i<m+s;i++)if(A[i].length&&!used.has(i)){const q=[i];used.add(i);let cyc=true, j=-1;for(let k=0;k<q.length;k++){const v=q[k];if(v>=m)j=v;if(A[v].length===1)cyc=false;for(const w of A[v])if(!used.has(w)){used.add(w);q.push(w);}}
   if(cyc){col=j;break;}}
  if(col<0)break;
  const row=options[col-m].find(i=>!A[col].includes(i));if(row==null||A[row].length>1)throw Error("unused incidence");del(col,A[col][0]);insert(col,row);cnt.cycles++;
 }
 const P=[], seen=new Set();for(let i=0;i<m;i++)if(A[i].length===1&&!seen.has(i)){let u=i;while(u>=0){seen.add(u);P.push(u);u=A[u].find(v=>!seen.has(v))??-1;}}
 if(P.filter(i=>i>=m).length!==s)throw Error("cycle opener incomplete");
 return P;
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
   if(kind==="positive-double"){P=openCycles(R,pos,s);}else{
   const M=Array(m).fill(-1);
   function augment(j,seen){for(let i of privateOptions(j%s)){cnt.probes++;if(seen[i])continue;seen[i]=true;if(M[i]<0||augment(M[i],seen)){M[i]=j;return true;}}return false;}
   for(let j=0;j<2*s;j++)if(!augment(j,Array(m).fill(false)))throw Error("double Hall "+[k,u,kind,j,JSON.stringify(R)]);
   const inv=[];M.forEach((j,i)=>{if(j>=0)inv[j]=i;});for(let j=0;j<s;j++)P.push(inv[j],m+j,inv[j+s]);}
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
 cnt.qual++;const t=Date.now(), got=solve(A,s,k);cnt.constructMs+=Date.now()-t;if(label&&label!==got)throw Error("stratum "+[label,got]);if(lit){const t=Date.now(),q=semanticControl(A,s);cnt.semantic={...q,ms:Date.now()-t};}if(DP){let t=Date.now();if(!exact(A,s))throw Error("DP");cnt.dpOK++;cnt.dpMs+=Date.now()-t;}
}


function design(kind,r){
 const s=8,F=255,A=[];
 if(kind==="full"){for(let j=2;j<8;j+=2)for(let b=0;b<4;b++)A.push(3|(3<<j));}
 else if(kind==="zero-full"){
  if(r%3===0){for(let b=0;b<4;b++){A.push(7);for(let j=3;j<8;j++)A.push(1<<j);}}
  else if(r%3===1){for(let b=0;b<4;b++){let Q=perm(8);for(let i=0;i<8;i+=2)A.push((1<<Q[i])|(1<<Q[i+1]));}}
  else{for(let b=0;b<4;b++){let Q=perm(8);for(let i=0;i<8;){let k=Math.min(1+rand(2),8-i),x=0;for(let z=0;z<k;z++)x|=1<<Q[i++];A.push(x);}}}
 }
 else if(kind==="positive-double"){
  A.push(240);for(let j=0;j<4;j++)for(let b=0;b<4;b++)A.push((1<<j)|(1<<(j+4)));
 }else if(kind==="star"){
  A.push(225);for(let j=1;j<8;j++)for(let b=0;b<4;b++)A.push(1|(1<<j));
 }else{
  A.push(224);for(let j=0;j<8;j++)for(let b=0;b<4+(j===0?1:0);b++)A.push(1<<j);
 }
 let idx=perm(A.length),P=perm(s);return idx.map(i=>P.reduce((n,j,p)=>n|((A[i]>>p&1)<<j),0));
}
for(const kind of ["full","zero-full","positive-single","positive-double","star"])for(let r=0;r<200;r++){const A=design(kind,r);test(A,8,4,kind==="full"&&r===0,kind==="full"&&r<4,kind);}
for(let r=0;r<10000;r++){const m=7+rand(9),A=Array.from({length:m},()=>{let x=255,q=3+rand(5),p=perm(8);for(let j=0;j<q;j++)x^=1<<p[j];return x;});test(A,8,4);}
const cyclesMain=cnt.cycles;
for(let s=2;s<=16;s++)for(let r=0;r<80;r++){
 const R=[];for(let i=0;i<3;i++){const P=perm(s);for(let j=0;j<s;j+=2)R.push((1<<P[j])|(j+1<s?1<<P[j+1]:0));}
 const m=R.length,P=openCycles(R,Array.from({length:m},(_,i)=>i),s);
 if(P.length!==new Set(P).size||P[0]>=m||P.at(-1)>=m||P.filter(x=>x>=m).length!==s)throw Error("coverage");
 for(let i=1;i<P.length;i++){if(!adj(R,s,P[i-1],P[i]))throw Error("bad control edge");cnt.ctrlEdges++;}
 cnt.cycleControls++;
}
if(cnt.dpOK!==4||Object.keys(cnt.terminal).length!==5||!cnt.hallFailures||cnt.cycles<=cyclesMain)throw Error("coverage");
cnt.cyclesMain=cyclesMain;
cnt.totalMs=Date.now()-time;console.log(JSON.stringify(cnt));
```

Independent omission audit:

```js
const t=Date.now(),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
function audit(u,min,exact,cap){
 const masks=Array.from({length:256},(_,i)=>i).filter(x=>pop(x)>=min&&(!exact||pop(x)===min));let candidates=0,full=0,over=0,far=0;
 function go(P,at,D){if(P.length===u){full++;return;}for(let i=at;i<masks.length;i++){const x=masks[i];candidates++;const Q=D.map((d,j)=>d+(x>>j&1));if(Q.some(z=>z>cap)){over++;continue;}if(P.some(y=>pop(x^y)>4)){far++;continue;}go([...P,x],i,Q);}}
 go([],0,Array(8).fill(0));return {u,candidates,full,over,far};
}
const audit4=audit(4,4,true,2), audit3=audit(3,5,false,2);let pairs=0,kept=0;
for(let x=0;x<256;x++)for(let y=x;y<256;y++){pairs++;if(pop(x)<4||pop(y)<4||pop(x&y)>2||pop(x^y)>4)continue;kept++;if(pop(x)!==4||pop(y)!==4||pop(x&y)!==2)throw Error("u=2");}
if(audit4.full||audit3.full)throw Error("impossible family");
console.log(JSON.stringify({audit4,audit3,pairs,kept,ms:Date.now()-t}));
```
