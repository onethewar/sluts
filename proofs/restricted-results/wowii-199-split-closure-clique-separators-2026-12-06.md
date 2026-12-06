# WOW II #199: Split-graph closure and limits on clique separators

Founding research direction: BUGZ. Mathematical derivation, code and exposition: ChatGPT, with independent computational checks as described below. Recorded 2026-12-06T01:03:26.010Z UTC from the execution clock (not notarized). No claim of historical priority, formal Lean certification, or external referee approval.

## Statements and scope

Let G be a finite connected simple graph on at least two vertices, let k=κ(G) be its vertex connectivity, and let t(G) be the maximum order of an induced tree. Assume t(G)≤k+2, the premise of DeLaViña's WOW II #199.

1. **Split closure theorem.** If G has a split partition C∪J with C a clique, J independent, and |J|≤k+2, then G has a Hamiltonian path. In particular this applies to split graphs with α(G)≤κ(G)+2. The proof gives an explicit path and undo operations, not merely an existence test.
2. **Clique separator theorem.** If deleting a clique S of size m disconnects G into r components, then
   r ≤ min(floor(m(k+1)/k), k+floor((m+1)/2)) ≤ m+1.
   In a split graph the consequence c(G−S)≤|S|+1 holds for every vertex set S, with no restriction on |J|. This condition alone is not asserted sufficient for a Hamiltonian path.

These statements neither prove #199 in general nor prove it for split graphs with arbitrarily large independent part. Source: [DeLaViña, WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118); see also the [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean).

## Exact split invariant

Write m=|C| and s=|J|, and write R(c)=N(c)∩J. The clique-only case is immediate. Otherwise k is the minimum number of clique neighbors of a vertex of J. Deleting fewer vertices leaves a nonempty clique and at least one clique neighbor for every surviving independent vertex. If a minimum-degree independent vertex has fewer than m neighbors, deleting its neighbors isolates it from a surviving clique vertex. If all cross edges exist, the upper bound m follows by deleting C when s≥2 or by the complete-graph convention when s=1.

An induced tree contains at most two clique vertices (three would make a triangle). With one clique vertex, it is a star. With two c,d, it includes the edge cd; an independent leaf cannot see both vertices, and a leaf seeing neither would be isolated. Conversely all exclusive leaves can be included. Thus t is the maximum of 1+max_c|R(c)| and 2+max_{c≠d}|R(c)△R(d)|, omitting the second expression if m=1. In particular, the original rows have size at most k+1 and pairwise symmetric difference at most k.

## Path closure and proof of statement 1

Add missing cross edges c j whenever the current |R(c)|+deg(j)≥s. This is the Bondy–Chvátal closure rule for Hamiltonian paths restricted to the cross edges: the degree sum in G is at least (m+s)−1. To see the rule, adjoin one universal vertex to turn Hamiltonian paths into Hamiltonian cycles. If a cycle after insertion uses the new edge xy, remove xy to obtain x=p0,…,p_{N−1}=y in the graph without xy, where N counts the apex. The predecessor indices i with x adjacent to p_{i+1}, and successor indices i with y adjacent to p_i, each lie in a set of size N−1; their total sizes are at least N. A common index gives the cycle x,…,p_i,y,…,p_{i+1},x. Removing the apex gives a path before insertion. Reverse the entire order to obtain the original path. The classical source is [Bondy–Chvátal, A method in graph theory (1976)](https://www.sciencedirect.com/science/article/pii/0012365X76900789); the case analysis below is not attributed to that article.

If s≤k, every missing cross edge can be added. If s=k+1, each originally or currently nonempty row fills; an unfilled row at termination is zero. If such a zero row remained, there would be exactly k full rows: at least k to serve every column, and no more, since otherwise the zero row also fills. All columns must have been adjacent to all those k rows originally. An original full row and original zero row would differ in k+1 positions, impossible. Thus all rows fill in this case as well.

Let s=k+2. At termination every nonfull row has size at most 1, since a row with two neighbors can take any missing cross edge. Let u be the number of full rows, and consider a terminal matrix not already full.

* **u≥k+2:** every column has degree at least s, so there cannot be a nonfull row.
* **u=k+1:** a nonfull positive row could take any missing edge, so all remaining rows are zero. Their original rows were also zero. By the original distance bound, each original nonzero row had size at most k. This gives at most (k+1)k original cross edges, less than the necessary sk.
* **u=k:** if any nonfull positive row exists, choose its unique column j. That column has degree at least k+1. All nonfull positive rows must see j, since otherwise they could add an edge to it. The other k+1 columns are adjacent only to the k full rows, so each of those adjacencies had to be present already. By the original row-size bound, each full row originally missed j. Its original distance to a singleton row seeing j is k+2, impossible. If there is no positive nonfull row, the original full rows had to see all k+2 columns, again impossible.
* **u<k:** each column requires a hit from a degree-one row. If any column had degree greater than k, every degree-one row would have to see it to prevent adding an edge; other columns would then have none. Thus all columns retain degree exactly k and no edge has been added. There are no full rows: an original full row would exceed the original row-size cap. The column neighborhoods are pairwise disjoint. If k≥2, choose two distinct clique neighbors for each independent vertex, join the disjoint length-two paths through clique edges, and append the unused clique vertices. If k=1 this terminal case is impossible: two distinct columns force singleton rows whose distance is 2.

In the all-cross-edges terminal case, s≤m+1: for s≤k+1 use m≥k; for s=k+2, m=k would force all cross edges originally, violating the original row-size cap. An alternating path, with any excess clique vertices appended, works when s≤m+1. Undo the inserted edges as above.

## Proof of statement 2

For each v∈S, let A_v be the set of components of G−S with a neighbor of v. Choosing one neighbor in each component gives a star with |A_v| leaves, so |A_v|≤k+1. For any distinct u,v∈S, use the edge uv and one leaf in each component exclusive to one of u,v. Representatives from different components have no edges between them, and exclusivity removes edges to the other center. This yields |A_u△A_v|≤k.

For component j let d_j be its number of neighbors in S. Since its neighbors separate it from another component, k≤d_j≤m. Count incidence to obtain kr≤m(k+1). Count all exclusive pairs to obtain
  sum_j d_j(m−d_j) ≤ k m(m−1)/2.
The left side is at least k sum_j(m−d_j)≥ k m(r−k−1), because d_j≥k and sum_j d_j≤m(k+1). Therefore r≤k+(m+1)/2. If m<2k, the first bound gives r≤m+1. If m≥2k, the second bound gives r≤m, which is stronger.

For an arbitrary deleted set D in a split graph, replace D by D∩C. Restoring deleted vertices of the independent part cannot merge two components: all surviving clique vertices are in the same component if any and the independent vertices have neighbors only in the clique. Removing just D∩C thus leaves at least as many components and removes no more vertices. Apply the clique bound whenever this disconnects; the connected case is trivial.

## Reproducibility and comparison

- Labeled split incidence matrices: 3,199,677 tested, 2,512,321 connected, 461,317 in the theorem's premise. An explicit Hamilton path passed edge, uniqueness, and vertex-count checks in 461,317/461,317 qualified cases; 2,571 had s=k+2. Closure produced 461,291 complete-cross terminals and 26 disjoint terminals. The population comprises every matrix in the loops below plus 51 generated family cases through k=27; labels are not isomorphism classes.
- Independent subset enumeration reproduced tree number and vertex connectivity for 2,511/2,511 split controls, covering 1,743,153 induced vertex sets. Independent exact subset Hamilton DP passed 21,498/21,498 sampled theorem cases, over 521,645,006 feasible endpoint extensions. The constructive checker performed 22,253,313 eligibility checks, 786,807 path reversals, and 2,455,884 endpoint-pair probes. Main exhaustive run 61468 ms, including 14999 ms constructing witnesses and 32821 ms running the sampled independent DP.
- Independently enumerated all 33,866 simple labeled graphs on two through six vertices; 27,475 were connected and 8,608 met the premise. The clique inequality held for all 19,140/19,140 separating cliques in those graphs; 2,544 bounds were strictly stronger than the generic |S|+1 condition. The arbitrary-separator split consequence held for 15,660/15,660 instances in that independently generated population. This pass inspected 1,732,996 subsets in 1875 ms.
- Before → after on the same 1,500 frozen qualifying split inputs after cheap premise screening: optimized bitmask endpoint DP → constructive split closure with explicit path check. Seven alternating batches: median 1,142 → 45 ms (25.38× for this workload), with total measured paired time 8614 ms, warmups excluded. Across seven passes the DP used 132,758,248 endpoint extensions; closure used 477,078 eligibility checks, 18,340 reversals and 56,924 pairing probes. These are different operation types. No comparison against an optimized general split-graph path algorithm is claimed. This is bounded computation plus the independent unbounded mathematical arguments above.

**Remaining:** the general WOW II #199 conjecture and split graphs with independent part larger than k+2; external review, formal certification and any prize all unverified.

## Standalone Node.js replay

Run each fenced program separately. The first two are the full matrix and all-graph audits; the third duplicates the shared test routines so the timed test is standalone.

```js
const stamp=Date.now();
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
function pre(rows,s){const m=rows.length, deg=Array(s).fill(0);let t=1;
 for(let i=0;i<m;i++){t=Math.max(t,1+pop(rows[i]));for(let x=0;x<s;x++)deg[x]+=(rows[i]>>x)&1;for(let j=0;j<i;j++)t=Math.max(t,2+pop(rows[i]^rows[j]));}
 return {k:Math.min(...deg),t,deg};}
function adj(rows,s){const m=rows.length,N=m+s,g=Array.from({length:N},()=>new Uint8Array(N));
for(let i=0;i<m;i++){for(let j=0;j<i;j++)g[i][j]=g[j][i]=1;for(let x=0;x<s;x++)if(rows[i]>>x&1)g[i][m+x]=g[m+x][i]=1;}return g;}
function validate(g,p){return p.length===g.length&&new Set(p).size===p.length&&p.every((x,i)=>x>=0&&x<g.length&&(!i||g[p[i-1]][x]));}
function close(rows,s,stats){const m=rows.length,N=m+s,F=(1<<s)-1,cur=rows.slice(),cols=pre(rows,s).deg,log=[];
for(let change=true;change;){change=false;for(let j=0;j<m;j++){const d=pop(cur[j]);for(let x=0;x<s;x++){stats.pred++;if(!(cur[j]>>x&1)&&d+cols[x]>=s){cur[j]|=1<<x;cols[x]++;log.push([j,m+x]);change=true;break;}}}}
 const U=cur.flatMap((r,i)=>r===F?[i]:[]);let p=[],branch;
 if(U.length===m){if(s>m+1)throw Error('imbalance');let i=0,j=0;for(;i<m&&j<s;){p.push(m+j++,i++);}if(j<s)p.push(m+j++);while(i<m)p.push(i++);branch='complete';}
 else {if(cur.some(r=>pop(r)>1))throw Error('bad terminal');const used=new Set();
 for(let x=0;x<s;x++){const ns=cur.flatMap((r,i)=>r>>x&1?[i]:[]);if(ns.length<2)throw Error('low');for(const i of ns.slice(0,2)){if(used.has(i))throw Error('reuse');used.add(i);}p.push(ns[0],m+x,ns[1]);}
 for(let i=0;i<m;i++)if(!used.has(i))p.push(i);branch='disjoint';}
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
const st={frames:0,connected:0,qualified:0,boundary:0,complete:0,disjoint:0,pred:0,repair:0,repairProbes:0,treeAndK:0,subsets:0,hp:0,hpStates:0,closeMs:0,exactMs:0,sep:0,large:0};
let smallSamples=0,hardExamples=[];
function rowcase(rows,s,src,always){st.frames++;const z=pre(rows,s),m=rows.length,k=z.k,qual=k>0&&z.t<=k+2&&s<=k+2;if(k===0)return;st.connected++;
 if(m+s<=15&&(always||(st.frames%997===1))){const g=adj(rows,s),w=brute(g);if(z.k!==w.k||z.t!==w.t)throw Error('parameters');st.treeAndK++;st.subsets+=w.subs;for(let mask=0;mask<1<<s;mask++){let nb=0,t=pop(mask);for(const r of rows)if(r&mask)nb++;if(z.t<=k+2&&t){const b=Math.min(Math.floor(nb*(k+1)/k),k+Math.floor((nb+1)/2));if(t>b||t>nb+1)throw Error('separator');st.sep++;}}}
 if(!qual)return;
 st.qualified++;if(s===k+2)st.boundary++;const x=Date.now(),q=close(rows,s,st);st.closeMs+=Date.now()-x;st[q.branch]++;
 if(m+s<=15&&(s===k+2&&smallSamples<1500||always||st.qualified%23===1)){if(s===k+2)smallSamples++;const x=Date.now(),h=exactHP(adj(rows,s));st.exactMs+=Date.now()-x;if(!h.ok)throw Error('exact');st.hp++;st.hpStates+=h.states;}
 if(s===k+2&&!hardExamples.some(z=>z.k===k&&z.branch===q.branch))hardExamples.push({k,s,rows,branch:q.branch,path:q.p});
}
for(let m=1;m<=9;m++)for(let s=1;s<=8&&m*s<=20;s++)for(let c=0;c<1<<(m*s);c++){const f=(1<<s)-1,rows=Array.from({length:m},(_,i)=>c>>(s*i)&f);rowcase(rows,s,'box',false);}
for(let k=2;k<=27;k++){const s=k+2;if(k>=3){const m=k+1,F=(1<<s)-1;const rows=Array(m).fill(F);for(let j=0;j<s;j++)rows[j%m]^=1<<j;rowcase(rows,s,'complete-minus-one-per-column',true);st.large++;}
 const rows=Array.from({length:k*s},(_,j)=>1<<(j% s));rowcase(rows,s,'disjoint-with-k-representatives',true);st.large++;}
const out={st,hardExamples,ms:Date.now()-stamp};console.log(JSON.stringify({...out,hardExamples:hardExamples.slice(0,4)},null,2));
```

```js
const start=Date.now(),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
const S={graphs:0,connected:0,qual:0,cliqueCuts:0,strictVsPath:0,splitArbitraryCuts:0,subsets:0};let ex=null;
for(let n=2;n<=6;n++){
 const F=(1<<n)-1,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 for(let z=0;z<1<<edges.length;z++){
  S.graphs++;const A=Array(n).fill(0);for(let e=0;e<edges.length;e++)if(z>>e&1){const [i,j]=edges[e];A[i]|=1<<j;A[j]|=1<<i;}
  const comps=s=>{let r=0;while(s){r++;let q=s&-s;s^=q;while(q){const b=q&-q;q^=b;const a=A[31-Math.clz32(b)]&s;s^=a;q|=a;}}return r;};
  if(comps(F)!==1)continue;S.connected++;
  let k=n-1,t=1,isSplit=false;const c=new Uint8Array(F+1),clq=new Uint8Array(F+1);
  for(let mask=0;mask<=F;mask++){
   S.subsets++;const w=pop(mask);c[mask]=comps(mask);if(c[mask]>1)k=Math.min(k,n-w);
   let ea=0,eb=0;for(let i=0;i<n;i++)if(mask>>i&1)ea+=pop(A[i]&mask);else eb+=pop(A[i]&(F^mask));
   if(c[mask]===1&&ea===2*(w-1))t=Math.max(t,w);
   clq[mask]=(ea===w*(w-1));if(clq[mask]&&eb===0)isSplit=true;
  }
  if(t>k+2)continue;S.qual++;
  for(let mask=0;mask<=F;mask++){const r=c[F^mask],m=pop(mask);if(r<=1)continue;
   if(isSplit){S.splitArbitraryCuts++;if(r>m+1)throw Error('split cut');}
   if(!clq[mask])continue;S.cliqueCuts++;
   const a=Math.floor(m*(k+1)/k),b=k+Math.floor((m+1)/2);if(r>Math.min(a,b)||r>m+1)throw Error('clique cut');
   if(Math.min(a,b)<m+1){S.strictVsPath++;if(!ex)ex={n,z,k,t,m,r,mask,edges:edges.filter((_,i)=>z>>i&1)};}
  }
 }
}
const out={S,ex,ms:Date.now()-start};console.log(JSON.stringify(out,null,2));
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
function close(rows,s,stats){const m=rows.length,N=m+s,F=(1<<s)-1,cur=rows.slice(),cols=pre(rows,s).deg,log=[];
for(let change=true;change;){change=false;for(let j=0;j<m;j++){const d=pop(cur[j]);for(let x=0;x<s;x++){stats.pred++;if(!(cur[j]>>x&1)&&d+cols[x]>=s){cur[j]|=1<<x;cols[x]++;log.push([j,m+x]);change=true;break;}}}}
 const U=cur.flatMap((r,i)=>r===F?[i]:[]);let p=[],branch;
 if(U.length===m){if(s>m+1)throw Error('imbalance');let i=0,j=0;for(;i<m&&j<s;){p.push(m+j++,i++);}if(j<s)p.push(m+j++);while(i<m)p.push(i++);branch='complete';}
 else {if(cur.some(r=>pop(r)>1))throw Error('bad terminal');const used=new Set();
 for(let x=0;x<s;x++){const ns=cur.flatMap((r,i)=>r>>x&1?[i]:[]);if(ns.length<2)throw Error('low');for(const i of ns.slice(0,2)){if(used.has(i))throw Error('reuse');used.add(i);}p.push(ns[0],m+x,ns[1]);}
 for(let i=0;i<m;i++)if(!used.has(i))p.push(i);branch='disjoint';}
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
const vars=[];let seed=199001;const rng=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let it=0;vars.length<1500&&it<100000;it++){const m=4+(rng(65536)>>>8)%5,s=2+(rng(65536)>>>8)%4,F=(1<<s)-1;const rows=Array.from({length:m},()=>((rng(65536)>>>7)&F));const a=pre(rows,s);if(a.k>0&&a.t<=a.k+2&&s<=a.k+2)vars.push({rows,s});}
if(vars.length!==1500)throw Error("controls");const closure={pred:0,repair:0,repairProbes:0};let baseOps=0;
function pass(which){const start=Date.now();for(const {rows,s} of vars){if(which){const h=close(rows,s,closure);if(!validate(adj(rows,s),h.p))throw Error('close');}else{const h=exactHP(adj(rows,s));if(!h.ok)throw Error('dp');baseOps+=h.states;}}return Date.now()-start;}
pass(false);pass(true);baseOps=0;closure.pred=closure.repair=closure.repairProbes=0;
const b=[],a=[];for(let j=0;j<7;j++)if(j%2){a.push(pass(true));b.push(pass(false));}else{b.push(pass(false));a.push(pass(true));}
const out={n:vars.length,baseline:b,closure:a,baseOps,closureOps:closure,total:b.concat(a).reduce((x,y)=>x+y,0)};console.log(JSON.stringify(out,null,2));
```
