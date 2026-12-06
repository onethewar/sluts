# WOW II #199: One more independent vertex in the split-graph case

Founding research direction: BUGZ. AI-assisted proof, computation and replay: ChatGPT. This is a restricted theorem for [DeLaViña's conjecture #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), not a solution of the general conjecture. No formal Lean or independent human review is claimed. Recorded 2026-12-06T02:33:45.876Z from the UTC clock; not notarized.

**Theorem.** Let G be a connected split graph with clique C and independent set J. Put k=κ(G), let t be the largest order of an induced tree, and suppose t≤k+2. If |J|≤k+3, then G has a Hamiltonian path. In particular the result holds if α(G)≤k+3. The previous [split closure theorem](https://github.com/onethewar/sluts/blob/65cfb2692221f9393770df609a45cdc29812cf9f/proofs/restricted-results/wowii-199-split-closure-clique-separators-2026-12-06.md) only required |J|≤k+2 and still covers that range for every k. In addition, in the new boundary case |J|=k+3, every incomplete terminal cross-closure with at least one full row has at most floor((k+3)/4) full rows, and no remaining row meets two independent columns.

## 1. Original constraints and terminal bookkeeping

It suffices to prove s=|J|=k+3. If k=1, two original rows differ in at most one position, and each has size at most two. A size-two row forces all other rows to be subsets of that same pair; otherwise all nonempty rows are the same singleton. The coverage of four columns is impossible. Hence the new boundary only needs k≥2. In the original graph, let a clique row R(c) be the set of its independent neighbors; a column is an independent vertex. Every original column has degree at least k, and k equals the minimum column degree. The original rows satisfy |R(c)|≤k+1 and |R(c)△R(d)|≤k. Indeed one clique center and its independent neighbors form an induced star. Two adjacent clique centers and all their exclusive independent neighbors form an induced double-star.

Apply only cross-edge closure, adding any missing edge when row degree plus column degree is at least s. In the original split graph notation this means the two graph degrees sum to at least |V(G)|−1. By adding a universal apex and applying [Bondy–Chvátal cycle closure](https://www.sciencedirect.com/science/article/pii/S0012365X76900789), each insertion preserves traceability in both directions. For explicit certificates, reverse the insertions and use the usual degree-sum cycle switch through the apex, then remove the apex. Only the original rows are assumed to satisfy the induced-tree constraints; the closure need not.

In the terminal incidence matrix, let u count the full rows and let v_j count the nonfull rows hit by column j. A nonfull row has size at most two, because every column has degree at least k. If u≥s the matrix is full. A full terminal matrix has a spanning alternating path with any extra clique vertices appended, since |C|≥s−1. For this size bound, m=|C|≥k; m=k would force the original rows full, and m=k+1 would allow at most s missing incidences, whereas the original row cap forces at least 2m>s missing incidences.

## 2. Rule out all incomplete terminals with u≥k

**u=k+2.** Every nonfull row is zero at termination, because a positive row would close. Relative to such an original zero row, every original full-side row had size at most k. Then the original incidence total is at most uk<sk, contrary to the degree requirement.

**u=k+1.** Every nonfull row has size at most one. If no original nonfull-side row is positive, comparing the other original rows with an original zero gives the same incidence contradiction. Otherwise, every positive terminal nonfull row hits the same column j: a hit gives j terminal degree at least k+2, so any other positive nonfull row lacking j would close. Fix an original singleton witnessing j. By the original row cap and distance bound, any original full-side row sees at most k of the other k+2 columns (at most k−1 if it misses j). Therefore those rows omit at least 2(k+1) incidences among the other columns. But each other column has all its original neighbors on the full side, and has at least k of k+1, so at most k+2 incidences can be missing there. Contradiction.

**u=k.** Let L be the number of columns touched by a terminal nonfull row. An original full-side row can omit only these columns, since every untouched column must originally see all k full-side rows. With L≤1 the original cap is impossible. If L=2, each full-side row must originally miss both touched columns, and see all k+1 untouched columns. A touched column has an original nonfull neighbor, by its original degree requirement. That row lies entirely in the touched columns, and its distance from an original full-side row exceeds k.

If L≥3, a nonfull row of size two would miss some touched column and close, since that column has degree ≥k+1. Thus nonfull rows are singletons or zero. If a touched column has two hits, then its terminal degree is ≥k+2, so all positive nonfull rows must see it, contradicting L≥3. Therefore v_j≤1. Every omission from an original full-side row forces at least one original nonfull neighbor at that column. That neighbor is singleton, so the original distance bound makes the row's size at most k−1. Thus there are at least 4k missing incidences among the original full-side rows, versus at most the sum of v_j, which is ≤s. This contradicts k≥2.

## 3. Resolve the remaining terminal forms

If u=0 and k≥3, every clique row has at most two independent neighbors. The graph is K₁,₄-free: an induced star centered in the clique can have at most one clique leaf in addition to its at most two independent leaves, and independent centers have clique neighborhoods. Its minimum column degree is at least k≥3, so it is 3-connected. Apply [Dai, Zhang, Broersma and Zhang's theorem for 3-connected K₁,₄-free split graphs](https://doi.org/10.1016/j.disc.2022.112826) to obtain a Hamiltonian cycle and hence a path. For k≥4 there is also an elementary path construction: by Hall, every set of t columns has at least 2t clique neighbors, as its at least kt incidences use rows of degree at most two. Match two copies of each column to distinct rows, form length-two paths around each column, and join via clique edges.

Suppose instead that 0<u<k. Put a=k−u≥1. Every column has at least a terminal nonfull neighbors. Call a column raised if v_j≥a+1. Every column that is not raised requires *all* full-side neighbors originally, since otherwise its original degree would be at most (u−1)+a<k. Consequently all omissions from any original full-side row occur among raised columns, of which there must be at least two. If there are exactly two, each original full-side row must omit both and see all k+1 other columns. Either raised column has an original nonfull neighbor by the original minimum degree. That neighbor, whose row has size at most two, makes an original distance of at least k+1 to a full-side row: its row hits an omitted column and can agree with the full-side row in at most one position. This is impossible.

There are therefore at least three raised columns. A terminal nonfull row of degree two would miss one and add an edge, so each nonfull row has size at most one. If v_j≥a+2, then column j has total degree ≥k+2, and all singleton rows must hit j to avoid closure; that is impossible as every other column requires at least a nonfull neighbors. Thus v_j≤a+1. Every column has an original nonfull singleton neighbor (u<k); comparing an original full-side row with a singleton at any omitted column shows the original row has size at most k−1. At least 4u incidences were omitted. The available excess over a nonfull neighbors per column is at most one, so the original minimum degree implies 4u≤s. If k=2, this form is impossible: every row that would later be full originally had degree at most one, and every terminal column has degree at most three. The first edge added to an intended full row could never meet the threshold s=5. For k≥3 the inequality excludes u=k−1. Therefore a≥2 and every column has two private nonfull neighbors, disjoint from the private neighbors of other columns. The length-two paths through the independent vertices can be chained via clique edges. Append the remaining clique vertices, including the full rows, and reverse closure. This settles the case with positive u.

## 4. The remaining k=2 terminal case

Now s=5 and u=0. If any edge was added during closure, the row receiving it then had size at most one, so that column attained terminal degree at least four. Every nonempty terminal row must see that column to avoid another insertion. Consequently every size-two row contains a common column, and any singleton hits it as well. If no edge was added, the original row distance bound holds at termination: the size-two rows are pairwise intersecting, and every singleton must meet every size-two row. A pairwise-intersecting family of two-element sets is a star or is contained in the three edges of a triangle: take two distinct sets with one common point; an edge missing that point must use the two other points. A genuine triangle and any permitted singletons cannot cover five columns. A single size-two support also cannot cover all columns. Thus if size-two rows exist they form a star covering all five columns, and every singleton is on the central column.

If every row has size at most one, just choose two private clique neighbors for every column, join the length-two paths and append extras. In the star case each of the four noncentral columns has at least two distinct private clique rows of the form {center, leaf}. Use two such rows around each noncentral column to obtain four clique-ended paths. Join the paths through clique edges and replace one joining edge by a two-edge path through the central independent vertex: all its selected endpoints see the center. Append unused clique vertices and reverse closure. This proves the theorem for k=2 also.

**Remaining:** split graphs with independent side above k+3 and unrestricted WOW II #199. The Dai et al. theorem supplies the low-row k=3 case; it is not claimed as new.

## 5. Exact executed controls

- **Boundary, κ≥3:** 505,682 labeled incidences screened. All 1,140/1,140 qualifying κ+3 cases yielded explicit valid paths (1,040 full-terminal, 22 zero-full terminals, 78 positive-full terminals). Samples include 121 generated cases through κ=24. An independent induced-subset computation checked both tree number and connectivity on 1,890/1,890 rows, visiting 10,169,502 subsets; independent exact endpoint subset-DP verified 10 additional selected paths. The main run took 22360 ms, including 2665 ms in the constructor and 298 ms in the sampled DP.
- **Low κ:** all 65,536 four-by-four matrices were checked for the impossible κ=1 boundary. The κ=2 audit screened 174,085 labeled incidences; all 10/10 qualifying cases had independent exact DP path reconstructions, including the star terminal branch. It used 1,077,810 endpoint extensions in 1099 ms. Evidence in this paragraph is bounded; the low-κ proofs above are not bounded by the enumeration.
- **Matched constructive comparison:** 288 frozen relabelings of two boundary families, κ=4 and 5. Across five alternating batches, exact endpoint subset-DP median 7,699 ms versus 23 ms for closure plus witnessed-path validation. The respective measured workloads were 470,465,280 endpoint extensions and 151,385 closure tests with 5,020 cycle switches and 17,750 index probes. Whole timing harness 46321 ms, including warmups. The purpose of this comparison is to check that the explicit path construction is practical on the matched favorable benchmark, not to claim advantage over general split-graph algorithms. Constructor and DP workloads are different units.

## Replay

Run these three JavaScript blocks independently with Node.js, without any packages. The first one constructs paths where its double-representative matcher succeeds; the theoretical κ=3 zero-full case uses the separately cited theorem when a double matching is unavailable. The second one independently reconstructs low-connectivity paths. The third benchmarks the matched boundary cases.

```js
const stamp=Date.now();
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
function pre(rows,s){const m=rows.length, deg=Array(s).fill(0);let t=1;
 for(let i=0;i<m;i++){t=Math.max(t,1+pop(rows[i]));for(let x=0;x<s;x++)deg[x]+=(rows[i]>>x)&1;for(let j=0;j<i;j++)t=Math.max(t,2+pop(rows[i]^rows[j]));}
 return {k:Math.min(...deg),t,deg};}
function adj(rows,s){const m=rows.length,N=m+s,g=Array.from({length:N},()=>new Uint8Array(N));
for(let i=0;i<m;i++){for(let j=0;j<i;j++)g[i][j]=g[j][i]=1;for(let x=0;x<s;x++)if(rows[i]>>x&1)g[i][m+x]=g[m+x][i]=1;}return g;}
function validate(g,p){return p.length===g.length&&new Set(p).size===p.length&&p.every((x,i)=>x>=0&&x<g.length&&(!i||g[p[i-1]][x]));}
function solve(rows,s,stats){const m=rows.length,N=m+s,F=(1<<s)-1,cur=rows.slice(),cols=pre(rows,s).deg,log=[];
for(let change=true;change;){change=false;for(let j=0;j<m;j++){const d=pop(cur[j]);for(let x=0;x<s;x++){stats.pred++;if(!(cur[j]>>x&1)&&d+cols[x]>=s){cur[j]|=1<<x;cols[x]++;log.push([j,m+x]);change=true;break;}}}}
 const U=cur.flatMap((r,i)=>r===F?[i]:[]);let p=[],branch;const k=pre(rows,s).k;
 if(U.length===m){if(s>m+1)throw Error('imbalance');let i=0,j=0;for(;i<m&&j<s;){p.push(m+j++,i++);}if(j<s)p.push(m+j++);while(i<m)p.push(i++);branch='complete';}
 else {
   const full=new Set(U), low=cur.flatMap((r,i)=>full.has(i)?[]:[i]);
   if(U.length>=k||U.length===k-1||low.some(i=>pop(cur[i])>2)||U.length&&low.some(i=>pop(cur[i])>1))throw Error("terminal classification");
   const own=new Map(),mate=new Int32Array(2*s).fill(-1);
   const nb=Array.from({length:s},(_,x)=>low.filter(i=>cur[i]>>x&1));
   function aug(x, seen){for(const j of nb[x>>1]){if(seen.has(j))continue;seen.add(j);if(!own.has(j)||aug(own.get(j),seen)){own.set(j,x);mate[x]=j;return true;}}return false;}
   if(!mate.every((_,i)=>aug(i,new Set())))throw Error("Dai branch needs another constructive routine on this sample");
   for(let x=0;x<s;x++)p.push(mate[x*2],m+x,mate[x*2+1]);
   for(let i=0;i<m;i++)if(!own.has(i))p.push(i);
   branch=U.length?'positive':'zero';
 }
 const H=adj(cur,s);if(!validate(H,p))throw Error('terminal path');
 const apex=N;for(const [x,y] of log.reverse()){H[x][y]=H[y][x]=0;let j=p.findIndex((w,i)=>i&&((p[i-1]===x&&w===y)||(p[i-1]===y&&w===x)));if(j<0)continue;stats.repair++;const cycle=[...p,apex],l=cycle.length,i=cycle.indexOf(x);const after=cycle[(i+1)%l]===y,step=after?-1:1;const q=Array.from({length:l},(_,j)=>cycle[(i+l+step*j)%l]);if(q[l-1]!==y)throw Error('cut orientation');const has=(a,b)=>a===apex||b===apex||H[a][b];let r=-1;
 for(let b=0;b<l-1;b++){stats.repairProbes++;if(has(x,q[b+1])&&has(y,q[b])){r=b;break;}}
 if(r<0)throw Error('no swap');const z=q.slice(0,r+1).concat(q.slice(r+1).reverse()),a=z.indexOf(apex);p=z.slice(a+1).concat(z.slice(0,a));if(!validate(H,p))throw Error('undo');}
 if(!validate(adj(rows,s),p))throw Error('result');return {p,branch};}
function exactHP(g){const n=g.length, all=(1<<n)-1,dp=new Uint16Array(1<<n);const B=g.map(a=>a.reduce((m,c,j)=>m|(c<<j),0));for(let i=0;i<n;i++)dp[1<<i]=1<<i;let states=0;
for(let s=1;s<all;s++){for(let f=dp[s];f;f&=f-1){const x=31-Math.clz32(f&-f);for(let t=B[x]&~s;t;t&=t-1){const a=t&-t;dp[s|a]|=a;states++;}}}return {ok:!!dp[all],states};}
function brute(g){const n=g.length,M=1<<n,full=M-1;let t=1,k=n-1,subs=0;const B=g.map(a=>a.reduce((m,c,j)=>m|(c<<j),0));
const conn=s=>{let q=s&-s,c=q;while(q){const x=31-Math.clz32(q&-q);q&=q-1;const r=B[x]&s&~c;c|=r;q|=r;}return c===s;};
for(let s=1;s<M;s++){const d=pop(s);subs++;const connected=conn(s);if(!connected)k=Math.min(k,n-d);else if(d>t){let e=0;for(let q=s;q;q&=q-1)e+=pop(s&B[31-Math.clz32(q&-q)]);if(e===2*(d-1))t=d;}}
return {t,k,subs};}
const T=Date.now(), S={scanned:0,connected:0,passed:0,complete:0,zero:0,positive:0,pred:0,repair:0,repairProbes:0,param:0,paramSubsets:0,dp:0,dpStates:0,closeMs:0,dpMs:0,generated:0};
let r=199033, seen=new Set(), ex={};const rnd=n=>(r=(Math.imul(r,1664525)+1013904223)>>>0)%n;
function rowcase(rows,s,always=false){
 const m=rows.length, f=pre(rows,s), k=s-3; S.scanned++;if(f.k===0)return;S.connected++;
 if(m+s<=15&&(always||S.scanned%199===1)){const x=brute(adj(rows,s));if(x.t!==f.t||x.k!==f.k)throw Error('parameters');S.param++;S.paramSubsets+=x.subs;}
 if(f.k!==k||f.t>k+2)return;S.passed++;
 const now=Date.now(),v=solve(rows,s,S);S.closeMs+=Date.now()-now;S[v.branch]++;
 if(!ex[v.branch])ex[v.branch]={rows,s,p:v.p,k};
 if(m+s<=15&&(always||S.passed%7===1)){const now=Date.now(),x=exactHP(adj(rows,s));if(!x.ok)throw Error('dp');S.dp++;S.dpStates+=x.states;S.dpMs+=Date.now()-now;}
}
function cases(k,m,all){
 const s=k+3,L=(1<<m)-1,columns=[];
 for(let z=0;z<=L;z++)if(pop(z)>=k)columns.push(z);
 let n=all?columns.length**s:10000;
 for(let i=0;i<n;i++){let z=i;const rs=Array(m).fill(0);
 for(let j=0;j<s;j++){const a=columns[all?z%columns.length:(rnd(65536)>>>5)%columns.length];z=Math.floor(z/columns.length);
 for(let t=0;t<m;t++)if(a>>t&1)rs[t]|=1<<j;}
 rowcase(rs,s);}
}
cases(3,4,true);cases(4,5,true);
for(let k=3;k<=9;k++)for(const d of [1,2,3])cases(k,k+d,false);
for(let k=3;k<=24;k++){
 const s=k+3,F=(1<<s)-1;
 if(k>=4){const a=Array.from({length:s-1},(_,i)=>F^((1<<i)|(1<<(i+1))));rowcase(a,s,true);S.generated++;}
 {const a=Array.from({length:k*s},(_,i)=>1<<(i%s));a[0]|=2;a[s+1]=0;rowcase(a.filter(Boolean),s,true);S.generated++;}
 if(k>=4)for(let u=1;u<=Math.floor(s/4);u++){
  if(u>1&&k<8)continue;
  const a=[];for(let i=0;i<u;i++)a.push(F^(15<<(4*i)));
  for(let j=0;j<s;j++)for(let b=0;b<k-u+ +(j<4*u);b++)a.push(1<<j);
  rowcase(a,s,true);S.generated++;
 }
}
const z={S,ex,ms:Date.now()-T};console.log(JSON.stringify(z,null,2));

```

```js
const stamp=Date.now();
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
function pre(rows,s){const m=rows.length, deg=Array(s).fill(0);let t=1;
 for(let i=0;i<m;i++){t=Math.max(t,1+pop(rows[i]));for(let x=0;x<s;x++)deg[x]+=(rows[i]>>x)&1;for(let j=0;j<i;j++)t=Math.max(t,2+pop(rows[i]^rows[j]));}
 return {k:Math.min(...deg),t,deg};}
function adj(rows,s){const m=rows.length,N=m+s,g=Array.from({length:N},()=>new Uint8Array(N));
for(let i=0;i<m;i++){for(let j=0;j<i;j++)g[i][j]=g[j][i]=1;for(let x=0;x<s;x++)if(rows[i]>>x&1)g[i][m+x]=g[m+x][i]=1;}return g;}
function validate(g,p){return p.length===g.length&&new Set(p).size===p.length&&p.every((x,i)=>x>=0&&x<g.length&&(!i||g[p[i-1]][x]));}
const T=Date.now(),s=5,S={incidence:0,admissible:0,paths:0,complete:0,zero:0,positive:0,dpStates:0,k1:0};
const dp=(g)=>{const n=g.length,a=(1<<n)-1,F=new Uint16Array(1<<n),B=g.map(r=>r.reduce((x,y,i)=>x|(y<<i),0));let ops=0;
 for(let i=0;i<n;i++)F[1<<i]=1<<i;
 for(let s=1;s<a;s++)for(let j=F[s];j;j&=j-1){const x=31-Math.clz32(j&-j);for(let q=B[x]&~s;q;q&=q-1){const y=q&-q;F[s|y]|=y;ops++;}}
 if(!F[a])throw Error("no Hamilton path");
 const p=[];let set=a,i=31-Math.clz32(F[set]&-F[set]);
 while(set){p.unshift(i);set^=1<<i;if(!set)break;const avail=F[set]&B[i];if(!avail)throw Error("reverse");i=31-Math.clz32(avail&-avail);}
 return {p,ops};};
function run(rows){
 const m=rows.length,q=pre(rows,s);S.incidence++;if(q.k!==2||q.t>4)return;S.admissible++;
 const g=adj(rows,s),v=dp(g);if(!validate(g,v.p))throw Error("bad reconstruction");S.paths++;S.dpStates+=v.ops;
 const r=rows.slice(),deg=q.deg.slice(),F=(1<<s)-1;
 for(let ch=true;ch;){ch=false;for(let i=0;i<m;i++)for(let j=0;j<s;j++)if(!(r[i]>>j&1)&&pop(r[i])+deg[j]>=s){r[i]|=1<<j;deg[j]++;ch=true;}}
 const U=r.filter(z=>z===F).length;if(U===m){S.complete++;return;}
 if(U>=2||r.some(z=>z!==F&&pop(z)>2))throw Error("low k classification");
 if(U===1){S.positive++;if(r.some(z=>z!==F&&pop(z)>1)||deg.filter(x=>x===2).length>2)throw Error("positive exceptions");}
 else{S.zero++;const pairs=new Set(r.filter(a=>pop(a)===2));if(pairs.size&&![...pairs].reduce((a,b)=>a&b,F))throw Error("star");}
}
for(const m of [3,4]){
 const P=Array.from({length:1<<m},(_,i)=>i).filter(a=>pop(a)>=2);
 for(let i=0;i<P.length**s;i++){const rows=Array(m).fill(0);let r=i;
 for(let x=0;x<s;x++){const a=P[r%P.length];r=Math.floor(r/P.length);for(let j=0;j<m;j++)if(a>>j&1)rows[j]|=1<<x;}run(rows);}
}
let seed=1992;for(let h=0;h<12000;h++){const m=5+h%4,A=[];
 for(let j=0;j<m;j++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;A.push(seed>>>13&31);}run(A);}
for(let center=0;center<5;center++){const a=[];for(let j=0;j<5;j++)if(j!==center)a.push((1<<j)|(1<<center),(1<<j)|(1<<center));run(a);run(a.concat(1<<center));}
for(let h=0;h<65536;h++){const a=Array.from({length:4},(_,i)=>(h>>(4*i))&15),q=pre(a,4);S.k1++;if(q.k===1&&q.t<=3)throw Error("impossible k=1 boundary");}
const out={S,ms:Date.now()-T};console.log(JSON.stringify(out,null,2));
```

```js
const stamp=Date.now();
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
function pre(rows,s){const m=rows.length, deg=Array(s).fill(0);let t=1;
 for(let i=0;i<m;i++){t=Math.max(t,1+pop(rows[i]));for(let x=0;x<s;x++)deg[x]+=(rows[i]>>x)&1;for(let j=0;j<i;j++)t=Math.max(t,2+pop(rows[i]^rows[j]));}
 return {k:Math.min(...deg),t,deg};}
function adj(rows,s){const m=rows.length,N=m+s,g=Array.from({length:N},()=>new Uint8Array(N));
for(let i=0;i<m;i++){for(let j=0;j<i;j++)g[i][j]=g[j][i]=1;for(let x=0;x<s;x++)if(rows[i]>>x&1)g[i][m+x]=g[m+x][i]=1;}return g;}
function validate(g,p){return p.length===g.length&&new Set(p).size===p.length&&p.every((x,i)=>x>=0&&x<g.length&&(!i||g[p[i-1]][x]));}
function solve(rows,s,stats){const m=rows.length,N=m+s,F=(1<<s)-1,cur=rows.slice(),cols=pre(rows,s).deg,log=[];
for(let change=true;change;){change=false;for(let j=0;j<m;j++){const d=pop(cur[j]);for(let x=0;x<s;x++){stats.pred++;if(!(cur[j]>>x&1)&&d+cols[x]>=s){cur[j]|=1<<x;cols[x]++;log.push([j,m+x]);change=true;break;}}}}
 const U=cur.flatMap((r,i)=>r===F?[i]:[]);let p=[],branch;const k=pre(rows,s).k;
 if(U.length===m){if(s>m+1)throw Error('imbalance');let i=0,j=0;for(;i<m&&j<s;){p.push(m+j++,i++);}if(j<s)p.push(m+j++);while(i<m)p.push(i++);branch='complete';}
 else {
   const full=new Set(U), low=cur.flatMap((r,i)=>full.has(i)?[]:[i]);
   if(U.length>=k||U.length===k-1||low.some(i=>pop(cur[i])>2)||U.length&&low.some(i=>pop(cur[i])>1))throw Error("terminal classification");
   const own=new Map(),mate=new Int32Array(2*s).fill(-1);
   const nb=Array.from({length:s},(_,x)=>low.filter(i=>cur[i]>>x&1));
   function aug(x, seen){for(const j of nb[x>>1]){if(seen.has(j))continue;seen.add(j);if(!own.has(j)||aug(own.get(j),seen)){own.set(j,x);mate[x]=j;return true;}}return false;}
   if(!mate.every((_,i)=>aug(i,new Set())))throw Error("Dai branch needs another constructive routine on this sample");
   for(let x=0;x<s;x++)p.push(mate[x*2],m+x,mate[x*2+1]);
   for(let i=0;i<m;i++)if(!own.has(i))p.push(i);
   branch=U.length?'positive':'zero';
 }
 const H=adj(cur,s);if(!validate(H,p))throw Error('terminal path');
 const apex=N;for(const [x,y] of log.reverse()){H[x][y]=H[y][x]=0;let j=p.findIndex((w,i)=>i&&((p[i-1]===x&&w===y)||(p[i-1]===y&&w===x)));if(j<0)continue;stats.repair++;const cycle=[...p,apex],l=cycle.length,i=cycle.indexOf(x);const after=cycle[(i+1)%l]===y,step=after?-1:1;const q=Array.from({length:l},(_,j)=>cycle[(i+l+step*j)%l]);if(q[l-1]!==y)throw Error('cut orientation');const has=(a,b)=>a===apex||b===apex||H[a][b];let r=-1;
 for(let b=0;b<l-1;b++){stats.repairProbes++;if(has(x,q[b+1])&&has(y,q[b])){r=b;break;}}
 if(r<0)throw Error('no swap');const z=q.slice(0,r+1).concat(q.slice(r+1).reverse()),a=z.indexOf(apex);p=z.slice(a+1).concat(z.slice(0,a));if(!validate(H,p))throw Error('undo');}
 if(!validate(adj(rows,s),p))throw Error('result');return {p,branch};}
function exactHP(g){const n=g.length, all=(1<<n)-1,dp=new Uint16Array(1<<n);const B=g.map(a=>a.reduce((m,c,j)=>m|(c<<j),0));for(let i=0;i<n;i++)dp[1<<i]=1<<i;let states=0;
for(let s=1;s<all;s++){for(let f=dp[s];f;f&=f-1){const x=31-Math.clz32(f&-f);for(let t=B[x]&~s;t;t&=t-1){const a=t&-t;dp[s|a]|=a;states++;}}}return {ok:!!dp[all],states};}
function brute(g){const n=g.length,M=1<<n,full=M-1;let t=1,k=n-1,subs=0;const B=g.map(a=>a.reduce((m,c,j)=>m|(c<<j),0));
const conn=s=>{let q=s&-s,c=q;while(q){const x=31-Math.clz32(q&-q);q&=q-1;const r=B[x]&s&~c;c|=r;q|=r;}return c===s;};
for(let s=1;s<M;s++){const d=pop(s);subs++;const connected=conn(s);if(!connected)k=Math.min(k,n-d);else if(d>t){let e=0;for(let q=s;q;q&=q-1)e+=pop(s&B[31-Math.clz32(q&-q)]);if(e===2*(d-1))t=d;}}
return {t,k,subs};}
const t=Date.now(), controls=[],cl={pred:0,repair:0,repairProbes:0};let seed=19943;
const rand=n=>(seed=(Math.imul(seed,1103515245)+12345)>>>0)%n;
for(const k of [4,5]){const s=k+3,F=(1<<s)-1;
 for(let i=0;i<144;i++){const p=Array.from({length:s},(_,j)=>j);
  for(let j=s-1;j>0;j--){const a=rand(j+1);[p[a],p[j]]=[p[j],p[a]];}
  const rows=Array.from({length:s-1},(_,j)=>F^(1<<p[j])^(1<<p[j+1]));
  for(let j=s-2;j>0;j--){const a=rand(j+1);[rows[a],rows[j]]=[rows[j],rows[a]];}
  const q=pre(rows,s);if(q.k!==k||q.t>k+2)throw Error('generator');controls.push({rows,s});
 }}
let dpN=0;function dp(){const now=Date.now();for(const {rows,s} of controls){const r=exactHP(adj(rows,s));if(!r.ok)throw Error('dp');dpN+=r.states;}return Date.now()-now;}
function cls(){const now=Date.now();for(const {rows,s} of controls){const r=solve(rows,s,cl);if(!validate(adj(rows,s),r.p))throw Error('closure');}return Date.now()-now;}
dp();cls();dpN=0;cl.pred=cl.repair=cl.repairProbes=0;
const ref=[],opt=[];for(let i=0;i<5;i++)if(i%2){opt.push(cls());ref.push(dp());}else{ref.push(dp());opt.push(cls());}
const z={controls:controls.length,ref,opt,dpN,cl,ms:Date.now()-t};console.log(JSON.stringify(z,null,2));
```
