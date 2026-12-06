# WOW II #199: Four extra independent vertices in split graphs at connectivity six or more

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT. Timestamp: 2026-12-06T09:35:49.222Z (recorded UTC, not notarized).

**Theorem.** Let (G) be a finite connected split graph with partition C ⊔ J (clique and independent set), vertex connectivity (k≥6), and largest induced-tree order (t≤ k+2). If (|J|≤ k+4), then (G) has a Hamiltonian path. This is a restricted advance on [DeLaViña's WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118); the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean) is cited for scope, not for Lean certification of this proof. The [previous split theorem](https://github.com/onethewar/sluts/blob/c60d2a9282a3ec79ad24c31a06407f31ee366768/proofs/restricted-results/wowii-199-split-extra-independent-vertex-2026-12-06.md) covers (|J|≤ k+3) for all (k), so consider (s=|J|=k+4).

### 1. Constraints, closure, and omission budget

Represent the cross edges by rows for (C) and columns for (J). Original column degrees are at least (k). Each original row has at most (k+1) ones and the symmetric difference of any two has size at most (k): the relevant induced trees are a star and an adjacent-center double-star with all exclusive leaves, respectively. In fact, every induced tree uses at most two clique vertices, so these constraints capture the tree condition at this boundary. The degree sum gives m = |C| ≥ ⌈sk/(k+1)⌉ = s−1.

Add missing cross edges whenever the current row and column degrees sum to at least (s). In the whole graph this means the two degrees sum to at least (m+s-1). Adding a universal apex makes this precisely the [Bondy–Chvátal cycle-closure ru≤](https://doi.org/10.1016/0012-365X(76)90078-9); reversing the additions preserves traceability. Explicitly, remove the newly added edge from an augmented Hamiltonian cycle using it. On the resulting spanning path from the two endpoints, the degree sum in the old augmented graph is at least its order, so some consecutive pair has its earlier vertex adjacent to the last endpoint and its later vertex adjacent to the first. Otherwise the two degree contributions would use disjoint gaps, of which there are only order minus one. Reconnect there to get an old Hamiltonian cycle. Repeat and remove the apex.

In the terminal matrix let (u) count full rows and (vⱼ) count nonfull neighbors of column (j). At an absent cell, row degree plus (u+vⱼ) is at most (s-1). If every row is full, list (j_1,c_1,j_2,c_2,…,j_{s-1},c_{s-1}), then all remaining rows, then (j_s); all edges exist. Otherwise (u≤ s-1), and every nonfull row has degree at most (s-1-max(k,u)).

A terminal full-side row originally omitted at least three columns. By the original minimum degree, in a given column at most (u+vⱼ-k) original full-side rows can omit it. For a set (T) disjoint from any original nonfull-side row (B), (|R ∩ T|≤ |R △ B|≤ k) for an original full-side row (R). Another useful bound: if (R) omits (j) and has an original nonfull neighbor row (B) at (j), with (|B|≤2), then (|R △ B|≥ |R|) and therefore (|R|≤ k). If (B) is a singleton this sharpens to (|R|≤ k-1). These comparisons use only original rows.

### 2. An incomplete terminal cannot have (u≥ k)

Write (u=k+b), (0≤ b≤3), and (H={j:vⱼ>0}). If no nonfull row is positive, compare all original full-side rows to an original zero row. Their sizes are at most (k), giving at most (uk<sk) original incidences. This includes (b=3), when every nonfull row has degree zero.

* **(b=2).** Nonfull rows have degree at most one. A hit makes its column degree at least (k+3), so every positive nonfull row must hit that same column. The (k+3) other columns allow at most (2(k+3)) full-side omissions; comparison with a nonfull row shows each full-side row must omit at least three of them, demanding (3(k+2)>2(k+3)).
* **(b=1).** Nonfull rows have degree at most two, and a degree-two row must see all of (H). If (|H|≤2), its complement (T) has at least (k+2) columns; demand ((|T|-k)(k+1)>|T|) exceeds capacity there. If (|H|≥3), nonfull rows are singletons or zero, and each (vⱼ≤1): a double hit would force every singleton there. Omission capacity is at most (2s), less than (3(k+1)) for (k≥6).
* **(b=0).** If (|H|≤3), at least (k+1) untouched columns must originally see every full-side row, violating its distance to a nonfull row. Otherwise a degree-three nonfull row could not see all of (H), so nonfull degrees are at most two. If some (vⱼ≥3), every positive nonfull row contains (j). If a second column had (vᵢ≥2), every degree-two row would have to be ({i,j}), contradicting (|H|≥4). Thus outside (j) the omission capacity is at most (s-1), while the demand is at least (2k>s-1). If every (vⱼ≤2), every omitted column of a full-side row needs an original nonfull neighbor there (the other full-side rows supply at most (k-1)). By the two-element comparison all original full-side rows have size at most (k). The resulting demand (4k) exceeds capacity (2s).

### 3. Construct the path when (u<k)

If (u=0), every row has degree at most three. A set of (h) columns has at least (kh/3≥2h) different neighbors. Hall's theorem, applied to two copies of each column, gives two distinct private rows per column, with all pairs mutually disjoint. The resulting length-two paths can be linked via clique edges and unused rows appended.

Let (0<u<k) and (a=k-u≥1), so every (vⱼ≥ a). Call a column raised if (vⱼ≥ a+1). All full-side omissions are among raised columns, so there are at least three. If exactly three, each original full-side row misses precisely them and sees the other (k+1) columns. Choose an original nonfull neighbor at one of its omissions, which exists since (u<k). A terminal nonfull degree-three row must contain all three raised columns. Hence the original neighbor sees at most one unraised column (also true if its terminal row has size at most two). The symmetric difference with the original full-side row has size at least ((k+1)-1+1=k+1), a contradiction. So there are at least four raised columns and no terminal nonfull row of degree three. Now the two-element comparison at any omission yields at least four omissions per original full-side row.

1. **A column (j) has (vⱼ≥ a+3).** Every positive nonfull row contains (j). No other column has (vᵢ≥ a+2): if it did, every degree-two row would be ({i,j}), leaving other columns without the required (a) hits. The omission capacity outside column j is at most (s-1), so (3u≤ s-1=k+3); in particular (a ≠ 1). Each column other than (j) has at least two private rows of the form ({j,i}), distinct across (i). Chain their length-two paths and insert (j) into one linking edge, whose two endpoints both see (j). Append extras.
2. **All (vⱼ≤ a+2) and each nonfull row has size at most one.** Every original full-side row has size at most (k-1), by comparing at an omitted column with an original nonfull singleton. This gives (5u≤2s), excluding (a=1) for (k≥6). Choose two private singleton rows per column and chain.
3. **All (vⱼ≤ a+2) and a nonfull row has degree two.** Each degree-two row must contain every column with (vⱼ=a+2). At most two columns have this extra capacity. Therefore (4u≤ s+2=k+6), which implies (a≥4) if (k≥7). If (k=6) and (a≤3), equality forces (u=3,a=3), two columns of excess two, all other columns of excess one, and every original full-side row having size (k). Each degree-two row can see only the two high columns. Every original full-side row omits four columns, including at least one outside the high pair, with an original nonfull singleton neighbor. Its size must be at most (k-1), a contradiction. Thus (a≥4) also for (k=6). In the nonfull side alone, every (h) columns have at least (ah/2≥2h) neighbors. Apply the double Hall construction again.

All constructions in the terminal graph give a spanning path after adding leftover clique vertices; reversing closure gives the path in the original. This proves the restricted theorem.

### Scope and audit

The new boundary holds at every (k≥6), not just the tested range. Unrestricted WOW II #199, the split (k+4) boundary at (k≤5), and larger split independent sets are not sett≤d by this proof. No claim of a bounty, original priority, external review, or Lean kernel verification. The matching step is classical; the advancement is a closure classification using the new omission-budget and hub bounds. Unlike the prior bound, it admits (s=k+4) even when degree-two nonfull rows survive closure.

At the added boundary: **1,710/1,710 (100%)** qualifying inputs returned validated spanning paths, with 342 cases per terminal family (full, zero-full, positive-singleton, positive-double, and common-column star). Five seeded generated families at each connectivity 6–24; 15,010 total labeled incidences screened, including 13,300 untargeted random instances that did not meet the filter. Constructor + original-edge audit: 2,785 ms, 14,104,332 missing-cell closure tests, 222,360 matcher/switch probes, 2,000 successful reverse switches, and 395,730 original path edges checked. Original tree order and cutoff were computed directly for 4/4 selected controls, visiting 2,097,148 subsets. Independent exact subset-DP confirmed 6/6 selected cases using 155,304,324 attempted extensions and 32,591 ms. Full harness 49,545 ms; constructor and DP denominators differ, so no speedup is inferred. The separate arithmetic sanity grid checked 119,940 loop decisions in 3 ms. No paid work.

Replay using package-free JavaScript (Node.js). The independent baselines are literal induced-subset and cutoff checks and an exact endpoint subset-DP path solver, not external replication. Main path certificates are verified edge by edge in the original graph.

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0};
let seed=2332199; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){let n=A.length+s,D=new Int32Array(1<<n);for(let i=0;i<n;i++)D[1<<i]=1<<i;for(let mask=1;mask<1<<n;mask++){let end=D[mask];for(;end;end&=end-1){let i=31-Math.clz32(end&-end);if(mask===(1<<n)-1)return true;for(let next=(~mask)&((1<<n)-1);next;next&=next-1){let u=next&-next,j=31-Math.clz32(u);cnt.dp++;if(adj(A,s,i,j))D[mask|u]|=u;}}}return false;}
function literal(A,s,k){const n=A.length+s;let mt=0,cut=n-1;const T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 for(let M=1;M<1<<n;M++){cnt.subset++;const size=pop(M);if(size===1)continue;let R=M&(M-1),front=M^R;while(front){let v=31-Math.clz32(front&-front);front&=front-1;let B=T[v]&R;R^=B;front|=B;}if(R) cut=Math.min(cut,n-size);else if(size>mt){let e=0;for(let x=M;x;x&=x-1)e+=pop(T[31-Math.clz32(x&-x)]&M);if(e===2*(size-1))mt=size;}}
 if(cut!==k||mt>k+2)throw Error("literal definition mismatch");cnt.brute++;}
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
  if(hub>=0){kind="star";const used=new Set();for(let j=0;j<s;j++)if(j!==hub){let [x,y]=privateOptions(j);if(y==null||used.has(x)||used.has(y))throw Error("star");used.add(x);used.add(y);P.push(x,m+j,y);}P.splice(3,0,m+hub);}
  else{
   kind=u===0?"zero-full":pos.some(i=>d[i]===2)?"positive-double":"positive-single";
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
function design(k,kind,other){let s=k+4,F=(1<<s)-1,A=[];
 if(kind==="full"){for(let j=0;j<s-1;j++)A.push(F^((1<<j)|(1<<((j+1)%(s-1)))|(1<<((j+2)%(s-1)))));
 } else if(kind==="zero-full"){for(let j=0;j<s;j++){for(let b=0;b<Math.floor(k/3);b++)A.push((1<<j)|(1<<((j+1)%s))|(1<<((j+2)%s)));for(let b=0;b<k%3;b++)A.push(1<<j);}}
 else{let u=1,a=k-u;for(let j=0;j<u;j++){let miss=kind==="star"?1:0;for(let l=0;l<5;l++)miss|=1<<(5*j+l+(kind==="star"?1:0));A.push(F^miss);}
  for(let j=kind==="star"?1:0;j<s;j++)for(let b=0;b<a+1;b++)A.push((1<<j)|(kind==="star"?1:0));
  if(kind==="positive-double"){let j=0,l=5;let i=A.indexOf(1<<j,u),t=A.indexOf(1<<l,u);A[i]|=1<<l;A.splice(t,1);}
 }
 let idx=perm(A.length),P=perm(s);return idx.map(i=>P.reduce((n,j,p)=>n|((A[i]>>p&1)<<j),0));}
for(let k=6;k<=24;k++)for(const kind of ["full","zero-full","positive-single","positive-double","star"])for(let r=0;r<18;r++){const A=design(k,kind,true);test(A,k+4,k,k===6&&kind==="full"&&r<4,k===6&&kind==="full"&&r<6,kind);}
for(let k=6;k<=12;k++){let s=k+4,F=(1<<s)-1;for(let r=0;r<1900;r++){const m=s-1+rand(6),A=Array.from({length:m},()=>{let x=F,q=2+rand(6),p=perm(s);for(let j=0;j<q;j++)x^=1<<p[j];return x;});test(A,s,k);}}
if(cnt.dpOK===0||Object.keys(cnt.terminal).length!==5)throw Error("test coverage");
cnt.totalMs=Date.now()-time;console.log(JSON.stringify(cnt));
```

Arithmetic sanity-check replay, reported separately:

```js
console.log(eval("const t=Date.now();let n=0;for(let k=6;k<=10000;k++){const s=k+4;if(!(3*(k+2)>2*(k+3)&&3*(k+1)>2*s&&2*k>s-1&&4*k>2*s&&3*(k-1)>s-1&&5*(k-1)>2*s))throw Error(k);n+=6;\n for(let T=k+2;T<=s;T++){if(!((T-k)*(k+1)>T))throw Error(\"untouched \"+k);n++;}\n for(let a=1;a<=3;a++){if(k>=7&&4*(k-a)<=s+2)throw Error(\"Hall \"+k);n++;}}\n({decisions:n,ms:Date.now()-t})"));
```
