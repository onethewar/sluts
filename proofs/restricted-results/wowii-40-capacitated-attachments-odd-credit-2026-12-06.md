# Capacitated attachments and odd-cycle credit for WOW II 40

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT Dot. Recorded 2026-12-06T04:01:30.630Z (UTC clock, not notarized), cycle scheduled 04:00 UTC.

## Statement

For a connected nontrivial graph G, let f and b be the largest orders of induced forests and induced bipartite graphs, and let p be the smallest number of paths in a vertex-disjoint path cover (singletons allowed). [WOW II 40](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks if 2f ≥ p+b+1. Write τ = |G|−f, o = |G|−b, and ℓ = |G|−p. Thus τ is the feedback vertex number, o the odd-cycle transversal number, and ℓ the largest edge count of a spanning linear forest. The target is ℓ+o ≥ 2τ+1. See [the maintained deficiency and distinguished-edge analysis](https://github.com/cozuya/wowii-conjecture-40/blob/main/proofs/PROOFS.md) for prior approaches.

Let G be formed by replacing every edge of a connected nontrivial simple graph H by a path of any length k≥1, with fresh disjoint interiors. Fix a minimum feedback vertex set S of H and put B=H−S. Let I be the total count of replacement-path edges with two internal endpoints. Create a bipartite matching instance with two copies of each s in S, and unit capacity on each resource:
- an original vertex u in B can be used from s via a short edge su of length one;
- a long replacement path (length at least two) with endpoint s in S can be used from either S endpoint, but not both. This includes long paths whose two endpoints are in S.

Let M be the maximum matching size. For any maximum matching, the construction below supplies a spanning linear forest with I+M+g edges and t vertex-disjoint triangles, where g is the number of extra edges selected from replacement paths with both base endpoints in B. In particular,
```
ℓ(G)+o(G) ≥ I+M+g+t,
g+t ≥ 1.
```
So the conjectured inequality holds if I ≥ 2|S|−M, in particular whenever the two copies of every s can be matched. More generally it holds when I+g+t ≥ 2|S|−M+1. This is a sufficient condition, not claimed necessary.

## Proof

1. Subdivision preserves the feedback vertex number: lifting a minimum feedback vertex set removes all lifted cycles. Conversely move every deleted internal vertex to one original endpoint of its replacement path, retain all deleted original vertices, and discard duplicates. A base cycle avoiding the resulting set would lift to a cycle avoiding the original deletion set. Hence τ(G)=|S|. The forest B contains an edge. If S is empty this is connected nontriviality. Otherwise choose any s in the minimum set; restoring s creates a cycle using at least one edge entirely within B.
2. Take every edge with both endpoints internal. For each unit matched to a long path, add the single first edge from its corresponding s. For each unit matched to an original B vertex, add that short edge. Each long path participates through at most one end, so its selected piece has no other original vertex. Every original B vertex is used at most once. Each component thus has at most one vertex of S, with at most two arms, and is a path. Two original B vertices lie in the same component precisely when they are the two short anchors of one s. The edge count is I+M.
3. Inspect paths whose base endpoints are both in B. Try their short edge or both end edges of the long path, one at a time; accept only when degrees stay at most two and no cycle is introduced. Add g edges this way. During this step, count each short edge whose two endpoints are the matched anchors of the same s, using the original matching. It completes a triangle in G whether or not any greedy additions are made. These t triangles are vertex-disjoint because both anchors and the two assignment slots of each s are exclusive. Hence o≥t. With g=0, every original B vertex still has degree at most one. Any long path inside B would then provide its first edge since its interior is initially separate. Any short B edge between different components would also be accepted. An edge of B exists by step 1, so if g=0 then some short edge is paired through an s and produces t≥1. This proves both inequalities and the certificate.
4. Maximum matching has an independent graph-theoretic witness: from unmatched left copies take all reachable right resources and their matched owners. No unmatched right resource is reachable, and the number of reachable left copies minus their right neighbors is exactly 2|S|−M. This is a tight Hall obstruction to increasing the matching, not a counterexample to WOW II 40.

The [previous BUGZ lift](https://github.com/onethewar/sluts/blob/c952c4073354935ca0d0f5f080bf023da655813e/proofs/restricted-results/wowii-40-subdivision-linear-forest-lift-2026-12-05.md) required one long edge into B at every s and distinct anchors for remaining short requirements. Its assumptions imply saturation here. The new proof admits zero-long vertices, capacity-respecting long S–S paths, and odd-cycle credit when the linear forest alone falls short. No literature priority or general resolution is asserted.

## Executed scorecard

- On the same 44,702 patterns across 1,671 connected base inputs, 33,471 met the earlier sufficient condition; 44,682 passed the new constructive certificate (11,211 additional, 20 not decided by this fast certificate). The older sufficient condition, not an unrelated optimized general-purpose path-cover solver, is the comparator.
- Among the additional certificates, 11,100 had an s without a long path to B, 4,501 actually used a long path with both endpoints in S, and 23 used odd-cycle credit to reach threshold; those counts can overlap. All 44,702 spanning forests passed independent adjacency, degree and component checks. Matching size matched exhaustive assignment in 1,100/1,100 tests, 12,613 branch visits, and the program checked its alternating-set certificate at each matching.
- Exact induced-subset forest/bipartite tests and path-cover DP confirmed 646/646 small-graph controls (218,752 endpoint states, 103,309 eligible subpartitions, 61,142 induced subsets), and separately confirmed all 20 fast-method residual examples (7,760 endpoint states, 2,574 eligible subpartitions, 2,076 induced subsets; may overlap the controls). No counterexample found here. They remain limitations of the sufficient condition, not unresolved test records.
- Costs: 90,796 base FVS subsets; 176,106 augment attempts and 511,352 assignment probes for current and baseline together; 139,956 base-forest edges inspected in the extension; 434,625 selected edges verified. Main replay 2,023 ms; separate exact passes 95 ms and 3 ms. A separate residual fixture collection repeated the deterministic main enumeration. No unmatched wall-time speedup is claimed. Finding a minimum FVS is not free; the constructive guarantee assumes a supplied minimum set.
- Residual: arbitrary partial subdivisions beyond the sufficient condition and arbitrary connected graphs; pursue better allowance for unsaturated attachments or an independent odd-cycle packing. No prize claim, external review or Lean certification.

## Standalone Node.js replay

```js
const z0=Date.now();let edgeProbes=0,flows=0,selection=0,forestChecks=0,solved=0,old=0,newOnly=0,withInternal=0,zeroLong=0,oddNeeded=0,deficient=0,brute=0,bruteOps=0,total=0,selected=0,capSource=0,capSink=0,roots=0,subsets=0;
const chk=(b,m)=>{if(!b)throw Error(m);}, pc=m=>{let t=0;while(m){m&=m-1;t++;}return t;};
function uf(n){const p=Int32Array.from({length:n},(_,i)=>i);function at(x){while(p[x]!==x){p[x]=p[p[x]];x=p[x];}return x;}return(a,b)=>{a=at(a);b=at(b);if(a===b)return false;p[a]=b;return true;};}
function connected(n,E){const u=uf(n);let q=0;for(const [a,b] of E)q+=+u(a,b);return q===n-1;}
function fvs(n,E){let size=n,S=0;for(let u=0;u<(1<<n);u++){if(pc(u)>=size)continue;subsets++;const g=uf(n);if(E.every(([a,b])=>(u>>a&1)||(u>>b&1)||g(a,b))){size=pc(u);S=u;if(!size)break;}}return[S,size];}
function lift(n,E,L){let N=n,I=[];const paths=[],edges=[];for(let j=0;j<E.length;j++){const [a,b]=E[j],v=[a];for(let t=1;t<L[j];t++)v.push(N++);v.push(b);paths.push(v);
 for(let k=0;k<L[j];k++){const edge=[v[k],v[k+1]];edges.push(edge);if(k>0&&k<L[j]-1)I.push(edge);}
 }return{N,I,paths,edges};}
function networks(n,E,L,S,paths){const V=[],src=Array.from({length:n},()=>[]),oldL=new Uint8Array(n),oldR=Array.from({length:n},()=>[]), is=x=>S>>x&1;
 for(let i=0;i<E.length;i++){const [a,b]=E[i];for(const [s,t,p] of [[a,b,paths[i]],[b,a,paths[i].slice().reverse()]])if(is(s)){
  if(L[i]>1){src[s].push([n+i,p[1],i]);if(!is(t))oldL[s]++;}
  else if(!is(t)){src[s].push([t,t,i]);oldR[s].push([t,t,i]);}
 }}
 for(let s=0;s<n;s++)if(is(s))V.push(s);
 return{V,src,oldL,oldR};}
function match(V,src,two){
 const left=two?V.flatMap(s=>[s,s]):V, chosen=new Map(), own=new Int32Array(left.length).fill(-1);
 function aug(i,seen){for(const e of src[left[i]]){const r=e[0];edgeProbes++;if(seen.has(r))continue;seen.add(r);const j=chosen.get(r)?.i;
 if(j===undefined||aug(j,seen)){chosen.set(r,{i,e,s:left[i]});own[i]=r;return true;}}
 return false;}
 for(let i=0;i<left.length;i++){flows++;aug(i,new Set());}
 const U=new Set(),W=new Set(),Q=[];for(let i=0;i<left.length;i++)if(own[i]===-1){U.add(i);Q.push(i);}
 for(let j=0;j<Q.length;j++)for(const [r] of src[left[Q[j]]]){if(W.has(r))continue;W.add(r);const i=chosen.get(r)?.i;chk(i!==undefined,"augment available");if(!U.has(i)){U.add(i);Q.push(i);}}
 chk(U.size-W.size===left.length-chosen.size,"Hall cut");
 return{M:chosen.size,chosen};}
function exhaustive(V,src){const left=V.flatMap(a=>[a,a]), U=new Set();let best=0;function dfs(i,m){bruteOps++;if(m+left.length-i<=best)return;if(i===left.length){best=m;return;}for(const [q] of src[left[i]])if(!U.has(q)){U.add(q);dfs(i+1,m+1);U.delete(q);}dfs(i+1,m);}dfs(0,0);return best;}
let rng=914574;const rnd=()=>((rng=(Math.imul(rng,1664525)+1013904223)>>>0)>>>8);
let examples=[], exactJobs=[],residual=[];
function run(n,E,L,S,tau,exact){
 const g=lift(n,E,L),{N,I,paths,edges}=g,{V,src,oldL,oldR}=networks(n,E,L,S,paths), is=x=>S>>x&1;total++;capSource+=V.length*2;for(const o of src)capSink+=o.length;
 const before=V.every(s=>oldL[s]>=1)&&(()=>{const U=V.filter(s=>oldL[s]===1);return match(U,oldR,false).M===U.length;})();if(before)old++;
 const {M,chosen}=match(V,src,true);if(M<2*tau)deficient++;if(exact||total%97===0){chk(exhaustive(V,src)===M,"matching mismatch");brute++;}
 const R=I.slice(), deg=new Uint8Array(N),union=uf(N),orig=new Map();let usedInternal=false;
 function push(a,b,force=false){const ok=deg[a]<2&&deg[b]<2&&union(a,b);if(!ok){chk(!force,"initial forest");return false;}deg[a]++;deg[b]++;R.push([a,b]);return true;}
 R.length=0;for(const [a,b] of I)push(a,b,true);
 for(const {s,e} of chosen.values()){push(s,e[1],true);if(e[0]<n)orig.set(e[0],s);else {const [a,b]=E[e[2]];if(is(a)&&is(b))usedInternal=true;}}
 const start=R.length;chk(start===I.length+M,"edge count");let t=0;
 for(let j=0;j<E.length;j++){const[a,b]=E[j];if(is(a)||is(b))continue;const p=paths[j], k=L[j];if(k===1&&orig.has(a)&&orig.get(a)===orig.get(b))t++;selection++;
  push(p[0],p[1]);if(k>1)push(p[k-1],p[k]);
 }
 let lo=R.length+t;if(lo<2*tau+1)residual.push({N,edges,tau,lo,R:R.length,t});
 if(M===2*tau)chk(lo>=I.length+2*tau+1,"saturated certificate");
 if(before)chk(lo>=2*tau+1,"baseline preservation");
 const lookup=new Set(edges.map(([a,b])=>Math.min(a,b)*N+Math.max(a,b))), adj=Array.from({length:N},()=>[]);
 for(const [a,b] of R){chk(lookup.delete(Math.min(a,b)*N+Math.max(a,b)),"illegal edge");adj[a].push(b);adj[b].push(a);}
 const seen=new Uint8Array(N);for(let i=0;i<N;i++)if(!seen[i]){const Q=[i];seen[i]=1;let s=0;for(let j=0;j<Q.length;j++){chk(adj[Q[j]].length<=2,"degree");for(const v of adj[Q[j]]){s++;if(!seen[v]){seen[v]=1;Q.push(v);}}}chk(s===2*(Q.length-1),"cycle");}
 forestChecks++;selected+=R.length;if(lo>=2*tau+1){solved++;if(!before){newOnly++;if(usedInternal)withInternal++;if(V.some(s=>oldL[s]===0))zeroLong++;if(t&&R.length<2*tau+1)oddNeeded++;if(examples.length<4&&M===2*tau&&t&&R.length<2*tau+1)examples.push({n,E,L,S,M,I:I.length,t});}}
 if(exact&&N<=13)exactJobs.push({N,edges,tau,lo,R:R.length,t});
}
for(let n=2;n<=5;n++){const pairs=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)pairs.push([a,b]);
 for(let m=1;m<1<<pairs.length;m++){const E=pairs.filter((_,i)=>m>>i&1);if(!connected(n,E))continue;roots++;const[S,tau]=fvs(n,E);
  if(n<=4||E.length<=6){for(let k=0;k<1<<E.length;k++)run(n,E,E.map((_,i)=>1+(k>>i&1)),S,tau,n<=4);}
  else for(let k=0;k<32;k++)run(n,E,E.map(()=>1+rnd()%3),S,tau,false);
 }}
for(let n=6;n<=10;n++)for(let c=0;c<180;c++){const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(b===a+1||rnd()%7<3)E.push([a,b]);roots++;const[S,tau]=fvs(n,E);
 for(let k=0;k<18;k++)run(n,E,E.map(()=>1+(rnd()%8<3?1+rnd()%3:0)),S,tau,false);
}
const out={total,old,newOnly,solved,withInternal,zeroLong,oddNeeded,deficient,forestChecks,brute,bruteOps,examples,exactJobs:exactJobs.length,edgeProbes,flows,selection,selected,capSource,capSink,roots,subsets,ms:Date.now()-z0};
console.log(out);

let dpStates=0,dpPartitions=0,rawSubsets=0,rawEdges=0;function independent(n,edges){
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
function auditExact(jobs){const start=Date.now();let min=Infinity,full=0;for(const j of jobs){const a=independent(j.N,j.edges);if(a.tau!==j.tau||a.ell<j.R||a.o<j.t||a.ell+a.o<j.lo)throw Error("exact joint score");min=Math.min(min,a.ell+a.o-2*a.tau-1);full+=+(a.ell+a.o>=2*a.tau+1);}return {count:jobs.length,full,min,dpStates,dpPartitions,rawSubsets,rawEdges,ms:Date.now()-start};}
console.log(auditExact(exactJobs));
console.log(auditExact(residual));
```
