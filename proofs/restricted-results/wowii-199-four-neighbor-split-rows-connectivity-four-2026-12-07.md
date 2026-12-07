# WOW II #199: the four-neighbor split stratum at connectivity four

Founding research direction: BUGZ. AI-assisted proof and computation: ChatGPT. Recorded 2026-12-07T04:04:07.515Z (UTC, not notarized).

## Restricted theorem

Let a finite simple split graph have clique C and independent side I. Suppose every independent vertex has degree at least four. For each clique row u write S(u) for its neighbors in I. Suppose max |S(u)| is exactly four, and |S(u) △ S(v)| ≤ 4 for every pair of clique rows. Then the graph has a Hamiltonian path. There is no bound on its order. The proof consists of a Hall reduction, a small-alphabet exhaustive endpoint lemma, and one Hall-based repair for every exception.

This proves the remaining size-four row stratum of the split cases at connectivity four of [DeLaViña’s WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). The problem asks for a Hamiltonian path if the largest induced tree has order at most vertex connectivity plus two. At connectivity four every independent vertex has degree at least four. The two clique centers u and v together with all leaves in S(u) △ S(v) form an induced tree, so the tree bound six implies the difference hypothesis. The [prior size-three result](https://github.com/onethewar/sluts/blob/71933434d9ff79cad940ac7ac5a02231dff05be2/proofs/restricted-results/wowii-199-all-intersecting-split-triples-connectivity-four-2026-12-07.md) and this proof now cover all maximum row sizes zero through four in split partitions at connectivity four. Size five and nonsplit graphs remain open here. The known [3/2-tough split-graph theorem](https://doi.org/10.1016/S0012-365X(95)00190-8) uses different hypotheses: four clique vertices joined to exactly four independent vertices satisfy this result even though deleting the clique gives toughness at most one. No priority or prize claim.

## Matching and labeled paths

Choose u0 with S(u0)=P of size four, and let J=I minus P. For a clique row with x = |S(u) outside P| and y = |S(u) intersect P|, we have x+y≤4 and 4−y+x≤4. Thus x≤y and x≤2. Every X⊆J sends at least 4|X| edges to N(X), and each row in N(X) receives at most two of these, so |N(X)|≥2|X|. Hall's theorem applied to two copies of every column of J supplies distinct clique rows for its two neighbors. The result is one two-edge path per J column and singleton paths at the other clique rows, with u0 a singleton. Every clique row is a physical endpoint (a singleton counts once).

For each of the four columns of P retain an arbitrary four neighbor rows including u0, and use the same retained graph throughout. Label each clique endpoint with a four-bit mask encoding its retained neighbors in P. Nontrivial path ends cannot have mask 15, since such a row already has a J neighbor. Ignore unlabeled singleton paths and paths with two unlabeled ends during the endpoint test, adding them back at the end.

## Exact endpoint lemma

One protected singleton has mask 15. Every bit occurs exactly three times in the other physical labels. Apart from the protected singleton, a component is either a singleton of mask 1 through 15 or an unordered pair of masks between 0 and 14, excluding (0,0). There are 134 usable types with nonzero incidence vector. Enumerate their multisets with residual vector (3,3,3,3). The coefficient of x1³x2³x3³x4³ in the product of (1−x^w)^−1 over these types is 1,535,557; the replay certifies this with a separate 256-cell coefficient dynamic program.

An insertion may join two different paths through P along two ends that carry its bit, or attach P to one such end and leave P as a terminal. At most two new terminals may be used. Forbid two independent terminals within any one path. A singleton counts as one physical neighbor but remains the other outer endpoint when used once. The resulting clique-ended paths can always be concatenated, arranging the one or two independent ends at the outside. Adding back unlabeled paths is allowed since no component has two independent ends. The forest verifier uses endpoint capacities two for singletons and one at each end of a nontrivial path, disjoint-set cycle checks, at most two independent ends globally and at most one per component. This is separate from the path-splicing search.

The exhaustive lemma has exactly three exceptions. After the protected singleton the only labeled components in each exception are two paths; the four endpoint masks are 7, 11, 13 and 14, paired in the three possible ways. All four physical ends are nontrivial and carry exactly three bits. An elementary reason those exceptions fail is that even with two new terminals, six end slots are needed and the only six available (two from u0 and one per other endpoint) are all consumed. There is no remaining clique end in the affected paths.

## Repair: reserve one endpoint, not another condition

If the first matching produces one of the exceptions, select any of its four triple-labeled endpoints, say v, and require v to be unmatched in the J matching. It has at most one J neighbor because its original row size is at most four and it has three retained P neighbors. For any X⊆J with v∈N(X), the old incidence bound improves to 4|X|≤2|N(X)|−1 since v contributes at most one. Integrality gives |N(X)|≥2|X|+1. Thus the doubled Hall condition survives deletion of v; for sets that did not see v nothing changes. Rematch. Row v is now an additional singleton with nonzero mask, while u0 and the retained P incidences remain unchanged. None of the three exceptional profiles has such an additional singleton, so the second matching has a successful insertion. Concatenation proves the unrestricted-order statement.

## Verification and scope

- BEFORE → AFTER: the earlier order-unbounded split proof covered maximum row size three; this adds size four. On this exact finite environment the all-clique-end baseline covers 1,530,989/1,535,557 profiles (99.7025%); at most one independent end raises that to 1,535,547/1,535,557; at most two distinct end components raises it to 1,535,554/1,535,557. The three remaining profiles are all covered by the analytic rematching argument. These are profile denominators, not percentages of all instances of the conjecture.
- The path-splicing verifier checked 1,535,557 profiles, 5,454,906 enumeration nodes and 6,153,931 splice attempts in 9.643 s. The separately enumerated forest check ran three capacities on the same count: 5,807,513 enumeration nodes and respectively 7,573,679, 6,352,735 and 6,337,956 candidate pair checks, totaling 130.121 s. A separate fast forest replay of the two-terminal case alone agreed in 21.867 s. The initial random profile probes and two- and three-bit auxiliary checks took 38.974 s combined; they are not used as proof. Times are observed runtime samples, not external comparisons.
- Literal reconstruction on 180 forced-rematch split graphs (60 per exceptional pairing) verified 180/180 Hamilton paths and all 29,070 edges; 45,540 matching adjacency scans and 34,860 splice attempts, in 1.556 s. Largest independent set was 65. The test is not a substitute for Hall's theorem and the exhaustive endpoint proof.
- No new Clay award, verified payout, or complete WOW II #199 solution claimed.

A Hamiltonian cycle is not required or guaranteed: the split graph with four clique vertices, each joined to all four independent vertices, plus an extra clique vertex seeing no independent vertex, meets the hypotheses. A Hamiltonian cycle would have to use both edges at each of the four original clique vertices on independent neighbors, leaving the extra clique vertex no allowed connection. This also detects the mistake of imposing clique ends for every component. The surviving result is a spanning path, not a proof of the full conjecture. External peer review and formal kernel certification have not been claimed.

Save the fenced block as `replay.js` and run `node replay.js`. No third-party dependencies.

```js
function coefficient(){
 const v=[];for(let a=1;a<16;a++)v.push([a,0]);for(let a=0;a<15;a++)for(let b=Math.max(1,a);b<15;b++)v.push([a,b]);
 const dp=Array(256).fill(0);dp[0]=1;
 for(const [a,b] of v){
  const inc=[0,1,2,3].map(j=>((a>>j)&1)+((b>>j)&1));
  const d=inc.reduce((z,x,j)=>z+x*4**j,0);
  for(let k=0;k<256;k++)if(inc.every((x,j)=>((k>>(2*j))&3)>=x))dp[k]+=dp[k-d];
 }
 return dp[255];
}


function splice(A, r, t=0, k=0) {
  if(k===r)return true;
  const bit=1<<k, terminal=1<<r;
  for(let i=0;i<A.length;i++){
    const x=A[i];
    for(let e=0;e<(x[1]===null?1:2);e++){
      if(!(x[e]&bit))continue;const a=x[1]===null?x[0]:x[1-e];
      for(let j=i+1;j<A.length;j++){
        const y=A[j];
        for(let f=0;f<(y[1]===null?1:2);f++){
          if(!(y[f]&bit))continue;const b=y[1]===null?y[0]:y[1-f];if(a===terminal&&b===terminal)continue;
          const B=A.slice();B.splice(j,1);B[i]=[a,b]; trials++;
          if(splice(B,r,t,k+1))return true;
        }
      }
      if(t<2&&a!==terminal){const B=A.slice();B[i]=[a,terminal];trials++;if(splice(B,r,t+1,k+1))return true}
    }
  }
  return false;
}
let trials=0;
function independent4(){
 const T=[];for(let a=1;a<16;a++)T.push([a,null]);for(let a=0;a<15;a++)for(let b=Math.max(a,1);b<15;b++)T.push([a,b]);
 T.sort((a,b)=>{function low([x,y]){const v=x|(y??0);return v&-v}return low(a)-low(b)||a[0]-b[0]||(a[1]??-1)-(b[1]??-1)});
 const W=T.map(([a,b])=>[0,1,2,3].map(j=>((a>>j)&1)+(((b??0)>>j)&1)));
 const A=[[15,null]],left=[3,3,3,3];let cnt=0,pass=0,nodes=0,fail=[];const t=Date.now();
 function g(k,start){
   nodes++;if(k===4){cnt++;if(splice(A,4))pass++;else if(fail.length<100)fail.push(A.slice());return}
   if(!left[k]){g(k+1,start);return}
   for(let j=start;j<T.length;j++){
     const w=W[j];if(w.slice(0,k).some(Boolean)||!w[k]||w.some((x,i)=>x>left[i]))continue;
     for(let i=0;i<4;i++)left[i]-=w[i];A.push(T[j]);g(k,j);A.pop();for(let i=0;i<4;i++)left[i]+=w[i];
   }
 }
 g(0,0);return {cnt,pass,fail,nodes,trials,ms:Date.now()-t}
}


function forest(A,r,mode=2){
const ph=A.flatMap(([a,b],i)=>b===null?[[a,i,2]]:[[a,i,1],[b,i,1]]);
const rows=Array.from({length:r},(_,b)=>ph.map(([m],i)=>((m>>b)&1)?i:-1).filter(i=>i>=0)).sort((x,y)=>x.length-y.length);
const p=A.map((_,i)=>i),tail=A.map(()=>0),cap=ph.map(x=>x[2]);
function root(i){while(p[i]!==i)i=p[i];return i}
let scans=0;
function f(k,t){
 if(k===r)return true;
 const a=rows[k];
 for(let x=0;x<a.length;x++){const i=a[x];if(!cap[i])continue;const u=root(ph[i][1]);cap[i]--;
 for(let y=x+1;y<a.length;y++){const j=a[y];if(!cap[j])continue;const v=root(ph[j][1]);scans++;if(v===u||tail[u]+tail[v]>1)continue;
 cap[j]--;p[v]=u;tail[u]+=tail[v];const ok=f(k+1,t);tail[u]-=tail[v];p[v]=v;cap[j]++;if(ok){cap[i]++;return true}
 }
 if(t<mode&&!tail[u]){tail[u]=1;const ok=f(k+1,t+1);tail[u]=0;if(ok){cap[i]++;return true}}
 cap[i]++}
 return false
}
return [f(0,0),scans]
}


function enum4(r,protectedFlag=true,skipOld=false){
 const T=[],tot=Array(r).fill(protectedFlag?3:4), F=(1<<r)-1;for(let a=1;a<=F;a++)T.push([a,null]);for(let a=0;a<=F-(protectedFlag?1:0);a++)for(let b=Math.max(a,1);b<=F-(protectedFlag?1:0);b++)T.push([a,b]);
 const w=T.map(([a,b])=>tot.map((_,j)=>((a>>j)&1)+(((b??0)>>j)&1)));
 let cnt=0,pass=[0,0,0],fail=[],s=[0,0,0],nodes=0;const t=Date.now();
 function g(i,left,A){nodes++;if(left.every(x=>x===0)){cnt++;for(let mode=skipOld?2:0;mode<=2;mode++){const [ok,k]=forest(A,r,mode);s[mode]+=k;if(ok)pass[mode]++;else if(mode===2&&fail.length<100)fail.push(A.slice())}return}
 for(let j=i;j<T.length;j++)if(w[j].every((x,k)=>x<=left[k])){A.push(T[j]);g(j,left.map((x,k)=>x-w[j][k]),A);A.pop();}
 }
 g(0,tot,protectedFlag?[[F,null]]:[]);return {r,types:T.length,cnt,pass,fail,s,nodes,ms:Date.now()-t}
}


function lift(S,n,P,retain){
 const rows=S.length, get=Array.from({length:n},(_,j)=>S.map((a,i)=>a.includes(j)?i:-1).filter(i=>i>=0));
 const J=Array.from({length:n},(_,j)=>j).filter(j=>j>=4);
 const L=S.map((a,i)=>i===0?15:a.reduce((m,x)=>x<4&&retain[x].includes(i)?m|(1<<x):m,0));
 let augmentScans=0,spliceTrials=0,repair=0;
 function match(del){
   const slot=J.flatMap(j=>[j,j]),owner=Array(rows).fill(-1);
   function dfs(a,seen){for(const u of get[slot[a]]){augmentScans++;if(u===del||seen[u])continue;seen[u]=true;if(owner[u]<0||dfs(owner[u],seen)){owner[u]=a;return true}}return false}
   for(let a=0;a<slot.length;a++)if(!dfs(a,Array(rows).fill(false)))throw Error("Hall");
   const inv=Array(slot.length);owner.forEach((s,i)=>{if(s>=0)inv[s]=i});
   const A=[];for(let a=0;a<slot.length;a+=2)A.push([inv[a],rows+slot[a],inv[a+1]]);for(let i=0;i<rows;i++)if(owner[i]<0)A.push([i]);return A;
 }
 function insert(A,b=0,ends=0){
   if(b===4)return A;
   const p=rows+b, bit=1<<b;
   for(let i=0;i<A.length;i++)for(let e=0;e<+(A[i].length>1)+1;e++){
     const a=e?A[i].at(-1):A[i][0];if(!(L[a]&bit))continue;
     const X=e?A[i]:A[i].slice().reverse();
     for(let j=i+1;j<A.length;j++)for(let f=0;f<+(A[j].length>1)+1;f++){
       const c=f?A[j].at(-1):A[j][0];if(!(L[c]&bit))continue;
       const Y=f?A[j].slice().reverse():A[j];if(X[0]>=rows&&Y.at(-1)>=rows)continue;
       const B=A.slice();B.splice(j,1);B[i]=X.concat(p,Y);spliceTrials++;const u=insert(B,b+1,ends);if(u)return u;
     }
     if(ends<2&&X[0]<rows){const B=A.slice();B[i]=X.concat(p);spliceTrials++;const u=insert(B,b+1,ends+1);if(u)return u}
   }
   return null;
 }
 let A=match(-1),res=insert(A);
 if(!res){
   const v=A.flat().find(i=>i<rows&&i!==0&&L[i].toString(2).replace(/0/g,"").length===3);
   if(v===undefined||S[v].filter(x=>x>=4).length>1)throw Error("obstruction did not lift");
   A=match(v);repair++;res=insert(A);if(!res)throw Error("repair failed");
 }
 const H=[],B=[];
 for(const path of res){if(path[0]>=rows)H.push(path);else if(path.at(-1)>=rows)H.push(path.slice().reverse());else B.push(path)}
 if(H.length===1)B.unshift(H[0]);else if(H.length===2){B.unshift(H[0]);B.push(H[1].slice().reverse())}else if(H.length>2)throw Error("leaves");
 const C=B.flat();if(new Set(C).size!==rows+n||C.length!==rows+n)throw Error("coverage");
 for(let i=0;i+1<C.length;i++){const a=C[i],b=C[i+1];if(a<rows&&b<rows)continue;if(a>=rows&&b>=rows||!S[Math.min(a,b)].includes(Math.max(a,b)-rows))throw Error("edge");}
 return {repair,augmentScans,spliceTrials,edges:C.length-1}
}
function literal(){
 const cases=[[7,11,13,14],[7,13,11,14],[7,14,11,13]];const bits=x=>[0,1,2,3].filter(j=>x>>j&1);
 let cnt=0,repair=0,augmentScans=0,spliceTrials=0,edges=0;const t=Date.now();
 for(const ls of cases)for(let e=0;e<60;e++){
   const S=[[0,1,2,3],...ls.map((m,i)=>[...bits(m),4+(i>>1)])];const retain=Array.from({length:4},(_,j)=>S.map((a,i)=>a.includes(j)?i:-1).filter(i=>i>=0));
   for(let j=4;j<6+e;j++)for(let c=0;c<(j<6?2:4);c++)S.push([...bits(ls[(j+c+e)%4]),j]);
   const z=lift(S,6+e,[0,1,2,3],retain);cnt++;repair+=z.repair;augmentScans+=z.augmentScans;spliceTrials+=z.spliceTrials;edges+=z.edges;
 }
 return {cnt,repair,augmentScans,spliceTrials,edges,ms:Date.now()-t}
}


const n=coefficient(),s=independent4(),f=enum4(4),l=literal();
const ex=[[[15,null],[7,11],[13,14]],[[15,null],[7,13],[11,14]],[[15,null],[7,14],[11,13]]];
for(const u of [s,f])if(u.cnt!==n||JSON.stringify(u.fail)!==JSON.stringify(ex))throw Error("enumeration disagreement");
if(n!==1535557||s.pass!==n-3||f.pass[2]!==n-3||l.repair!==180||l.cnt!==180)throw Error("baseline mismatch");
console.log(JSON.stringify({coefficient:n,splice:s,forest:f,literal:l},null,2));
```
