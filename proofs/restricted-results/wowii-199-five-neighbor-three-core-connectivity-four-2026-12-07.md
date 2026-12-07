# WOW II #199: the size-five split stratum with a three-column core

Founding research direction: BUGZ. AI-assisted proof and computation: ChatGPT. Recorded 2026-12-07T05:01:33.215Z (UTC, not notarized).

## Exact theorem

Let a finite simple split graph have clique C and independent side I. Suppose every independent vertex has at least four neighbors. Let S(u) denote the independent neighbors of clique vertex u. Assume:
1. There is a set Q⊆I of exactly three columns such that every row S(u) has at most two neighbors outside Q.
2. Every clique row meets every row of size five.

Then the graph has a Hamiltonian path. No graph-order bound is imposed. The second hypothesis is implied by the tree bound in the connectivity-four split cases of [DeLaViña's WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). Indeed, two clique centers and the independent leaves belonging to exactly one of their neighborhoods give an induced tree, so the bound six forces pairwise symmetric difference at most four. In particular a size-five row cannot be disjoint from any row. The [previous result](https://github.com/onethewar/sluts/blob/79c0dd11a020a59caa5e6084c01029f4b6a021ce/proofs/restricted-results/wowii-199-four-neighbor-split-rows-connectivity-four-2026-12-07.md) covers maximum row size four. This theorem covers a genuinely new size-five stratum, not all such rows or nonsplit graphs. No priority claim.

## From the unbounded graph to a finite endpoint system

Write J=I minus Q. A row meets no more than two columns of J, so for X⊆J, 4|X|≤2|N(X)|. Apply Hall's theorem to two copies of each J column. The resulting distinct clique endpoints give a two-edge path for each J vertex and singleton paths for the unmatched clique rows. Retain four physical neighbor rows of each of the three Q vertices, marking every clique endpoint by the subset of retained neighbors it sees. Temporarily ignore components with no marks.

**Exact three-bit lemma.** If each bit appears at four physical endpoints, there is a path splice covering the three Q vertices, using at most two independent ends overall and no component with two such ends, except for the following one profile: two nontrivial paths each have label 7 at both ends, and there are no other labeled endpoints. To verify the finite lemma, use seven positive singleton masks and 35 unordered pairs of masks from 0 through 7 excluding (0,0). The coefficient of x⁴y⁴z⁴ in the product of (1−x^a y^b z^c)^−1 is 125,788, independently recovered by the coefficient DP. One checker enumerates actual path splices, joining distinct paths through a new Q vertex or attaching that vertex as an end. A second checks a contracted forest, endpoint capacities of two for singletons and one for nontrivial path ends, and the number and distribution of independent terminals. Both test all multisets and agree on the sole exception. In that exception even with two new terminal ends the splice would require four slots, and these would consume every old clique end, so an all-containing component with two independent ends cannot be avoided.

The exceptional profile needs the retained neighborhoods for all three bits to coincide. We may choose them not all equal unless all three original neighborhoods are exactly one and the same four-row set U: if arbitrary initial choices coincide and any column has another neighbor, replace one of its four retained rows. Hence only the identical-neighborhood case needs repair.

## Repair or classify the exceptional profile

Assume the bad profile occurs, so the four members of U are attached in pairs to two columns x and y of J. If any u∈U can be left unmatched in the doubled Hall matching, rematch without that row. It becomes a marked singleton, which destroys the unique exceptional profile.

Otherwise for each u∈U there is a tight set X⊆J with |N(X)|=2|X| and u∈N(X); otherwise all Hall inequalities survive deletion of u. Equality in the incidence bound forces every column of X to have exactly four neighbors and every row in N(X) to have exactly two J neighbors, both in X. The incidence subgraph is a union of isolated connected components of the full J-row incidence graph. Interpret each such row as an edge between its two distinct J columns, allowing parallel edges. Each vertex has degree four. The chosen matching orients every edge in the tight components toward the column owning the row; the equal degree constraints give indegree two and outdegree two. The orientation has a directed cycle containing each edge: a finite balanced digraph decomposes into directed cycles, and one can take a simple directed cycle through the specified edge.

If any marked row has a residual neighbor z outside {x,y}, that edge currently points out of z. Reverse a simple directed cycle containing it. The operation preserves every indegree, hence preserves the doubled matching. At most one incoming edge at each of x and y lies on the cycle, so both retain at least one marked row, and z gains a marked row. Now the marked endpoints lie on at least three initial paths and are not exceptional.

Otherwise all four marked rows are parallel between x and y. Both columns are saturated at degree four, then all five columns of Q∪{x,y} have exactly U as their neighborhood. Each u∈U has the size-five row Q∪{x,y}. Any other clique row is disjoint from this row, which is forbidden, so there is no other clique vertex. The minimum independent degree rules out any other independent vertex. This is precisely four clique vertices joined to five independent vertices, and an alternating Hamiltonian path is immediate. It is not Hamiltonian, illustrating why a cycle conclusion would be incorrect.

In every successful splice case, reinsert the unmarked paths and concatenate through clique ends, placing the one or two independent ends at the outside. This proves the theorem.

## A large size-five class automatically has this core

In an original connectivity-four split instance, choose any size-five row P. For S another row write x=|S outside P| and y=|S∩P|. Then x+y≤5 and 5−y+x≤4 imply x≤2 and force y=3 when x=2. Each two-element outside support is accompanied by a three-column support inside P.

Construct a graph of two-element outside supports, joining disjoint pairs; one can use a vertex for each row with two outside columns. If it is connected and has at least one edge, then all those rows share a common three-column support Q inside P: two disjoint outside pairs already exhaust the entire allowed symmetric difference of four, so their P supports agree. The hypothesis holds in particular if there are three pairwise disjoint outside pairs: every other outside pair is disjoint from at least one of them. Any row with just one outside column is disjoint in that column from one of the two disjoint pairs; its inside support differs from Q by at most one bit since its outer symmetric difference already uses three. It sees at most one of P minus Q, and hence has at most two neighbors outside Q in total. Rows with zero outside columns trivially have at most two outside Q. This proves applicability to these unbounded original size-five subfamilies.

There are real residual instances. For example take the five-subsets of a seven-column set that meet a fixed four-subset in at least three columns, then four more rows consisting of that four-subset plus a new column. Independent degrees are at least four and the new column has degree exactly four. Pairwise symmetric difference is at most four. The size-five rows have no common triple, so the theorem above does not settle this instance class. No counterexample to the conjecture is asserted.

## Measured verification

- 125,787 of 125,788 endpoint profiles splice directly; the single exception has an exact graph-level repair or a direct boundary path. Two verifiers, 532,228 enumeration nodes, 377,416 splice attempts and 429,775 contracted pair attempts, 2.400 s including the count DP.
- Literal witnesses: 164/164 paths and 27,416 checked edges, including 67 original symmetric-difference fixtures with at least three disjoint outside pairs, 60 forced Hall rematches, 36 forced balanced-orientation repairs and one alternating boundary graph. 71,920 Hall scans, 3,866 splices, 432 directed-path scans and 108 reversed edge orientations, 1.458 s. Largest independent side 143. These controls are not the justification for generalizing to unbounded order.
- BEFORE → AFTER: maximum row size at most four → additional size-five classes under the exact hypotheses; no universal coverage percentage, formal kernel check, outside review or prize claim.

Save the fenced code as `replay.js` and run `node replay.js`.
```js
function splice(A,k=0,ends=0){
 if(k===3)return A;
 const bit=1<<k;
 for(let i=0;i<A.length;i++)for(let e=0;e<(A[i][1]<0?1:2);e++){
  const x=A[i],p=x[e];if(!(p&bit))continue;const a=x[1]<0?x[0]:x[1-e];
  for(let j=i+1;j<A.length;j++)for(let f=0;f<(A[j][1]<0?1:2);f++){
   const y=A[j];if(!(y[f]&bit))continue;const b=y[1]<0?y[0]:y[1-f];if(a===8&&b===8)continue;
   const B=A.slice();B.splice(j,1);B[i]=[a,b];triesA++;if(splice(B,k+1,ends))return B;
  }
  if(ends<2&&a!==8){const B=A.slice();B[i]=[a,8];triesA++;if(splice(B,k+1,ends+1))return B;}
 }
 return null;
}
let triesA=0,triesB=0;
function forest(A){
 const ph=A.flatMap(([a,b],i)=>b<0?[[a,i,2]]:[[a,i,1],[b,i,1]]);
 const N=[1,2,4].map(b=>ph.map(([m],i)=>m&b?i:-1).filter(i=>i>=0));
 const p=A.map((_,i)=>i),t=A.map(()=>0),c=ph.map(x=>x[2]),r=i=>{while(p[i]!==i)i=p[i];return i};
 function f(k,e){
  if(k===3)return true;const a=N[k];
  for(let x=0;x<a.length;x++){
   const i=a[x],u=r(ph[i][1]);if(!c[i])continue;c[i]--;
   for(let y=x+1;y<a.length;y++){
    const j=a[y],v=r(ph[j][1]);triesB++;if(!c[j]||u===v||t[u]+t[v]>1)continue;
    c[j]--;p[v]=u;t[u]+=t[v];const ok=f(k+1,e);t[u]-=t[v];p[v]=v;c[j]++;
    if(ok){c[i]++;return true}
   }
   if(e<2&&!t[u]){t[u]=1;const ok=f(k+1,e+1);t[u]=0;if(ok){c[i]++;return true}}
   c[i]++;
  }
  return false
 }
 return f(0,0)
}
function profiles(){
 const time=Date.now(),T=[];for(let a=1;a<8;a++)T.push([a,-1]);for(let a=0;a<8;a++)for(let b=Math.max(a,1);b<8;b++)T.push([a,b]);
 const W=T.map(([a,b])=>[0,1,2].map(i=>((a>>i)&1)+(b<0?0:(b>>i)&1)));
 const dp=new Uint32Array(125);dp[0]=1;
 for(const [x,y,z] of W)for(let k=0;k<125;k++)if(k%5>=x&&Math.floor(k/5)%5>=y&&Math.floor(k/25)>=z)dp[k]+=dp[k-x-5*y-25*z];
 let count=0,nodes=0,pass=0,exception=[];const A=[];
 function go(start,x,y,z){nodes++;if(!(x+y+z)){const a=!!splice(A),b=forest(A);if(a!==b)throw Error("checker discrepancy");count++;if(a)pass++;else exception.push(A.slice());return}
  for(let i=start;i<T.length;i++){const [a,b,c]=W[i];if(a>x||b>y||c>z)continue;A.push(T[i]);go(i,x-a,y-b,z-c);A.pop()}
 }
 go(0,4,4,4);if(count!==dp[124]||count!==125788||JSON.stringify(exception)!=="[[[7,7],[7,7]]]")throw Error("endpoint lemma");
 return {count,nodes,pass,exception,triesA,triesB,ms:Date.now()-time}
}

function solve(S,n,preset){
 const nc=S.length, U=Array.from({length:n},(_,i)=>S.map((r,j)=>r.includes(i)?j:-1).filter(j=>j>=0));
 if(U.some(x=>x.length<4)||S.some(x=>x.filter(i=>i>=3).length>2))throw Error("hypotheses");
 for(const a of S)if(a.length===5)for(const b of S)if(!a.some(x=>b.includes(x)))throw Error("five-row intersection");
 const J=n-3, slot=Array.from({length:2*J},(_,i)=>3+(i>>1));
 const retain=U.slice(0,3).map(x=>x.slice(0,4));
 if(retain.every(x=>x.join()===retain[0].join())){
  const j=U.findIndex((x,i)=>i<3&&x.length>4);
  if(j>=0)retain[j]=U[j].slice(1,5);
 }
 const L=S.map((_,i)=>retain.reduce((v,r,j)=>v|(r.includes(i)?1<<j:0),0));
 let scans=0,splices=0,flips=0,repair=0,paths=0,boundary=0;
 function match(del=-1){
  const a=S.map(()=>-1);
  function dfs(k,seen){
   for(const j of U[slot[k]]){scans++;if(j===del||seen[j])continue;seen[j]=true;
    if(a[j]<0||dfs(a[j],seen)){a[j]=k;return true}
   }
   return false
  }
  for(let k=0;k<slot.length;k++)if(!dfs(k,S.map(()=>false)))return null;
  return a.map(k=>k<0?-1:slot[k]);
 }
 let own=preset??match();if(!own)throw Error("Hall");
 function routes(){
  const R=[];
  for(let q=3;q<n;q++){
   const f=own.map((s,i)=>s===q?i:-1).filter(i=>i>=0);if(f.length!==2||f.some(i=>!S[i].includes(q)))throw Error("owner");
   R.push([f[0],nc+q,f[1]]);
  }
  for(let u=0;u<nc;u++)if(own[u]<0)R.push([u]);return R;
 }
 function ins(A,k=0,e=0){
  if(k===3)return A;const bit=1<<k;
  for(let i=0;i<A.length;i++)for(let x=0;x<(A[i].length===1?1:2);x++){
   const X=x?A[i]:A[i].slice().reverse();if(!(L[X.at(-1)]&bit))continue;
   for(let j=i+1;j<A.length;j++)for(let y=0;y<(A[j].length===1?1:2);y++){
    const Y=y?A[j].slice().reverse():A[j];if(!(L[Y[0]]&bit)||X[0]>=nc&&Y.at(-1)>=nc)continue;
    const R=A.slice();R.splice(j,1);R[i]=X.concat(nc+k,Y);splices++;const out=ins(R,k+1,e);if(out)return out;
   }
   if(e<2&&X[0]<nc){const R=A.slice();R[i]=X.concat(nc+k);splices++;const out=ins(R,k+1,e+1);if(out)return out}
  }
  return null;
 }
 let A=ins(routes()),P;
 if(!A){
   const mark=L.map((x,i)=>x===7?i:-1).filter(i=>i>=0);
   if(mark.length!==4||new Set(mark.map(i=>own[i])).size!==2||mark.some(i=>own[i]<0))throw Error("profile exception");
   for(const u of mark){const z=match(u);if(z){own=z;repair++;A=ins(routes());break}}
   if(!A){
    const heads=new Set(mark.map(i=>own[i]));let witness=-1, outside=-1;
    for(const i of mark){
     const a=S[i].find(j=>j>=3&&!heads.has(j));if(a!==undefined){witness=i;outside=a;break}
    }
    if(witness>=0){
     const from=own[witness], queue=[from], prev=new Map([[from,null]]);
     for(let k=0;k<queue.length&&!prev.has(outside);k++){
      const u=queue[k];for(let j=0;j<nc;j++){
       paths++;if(own[j]<3||own[j]===u||!S[j].includes(u)||prev.has(own[j]))continue;
       prev.set(own[j],[u,j]);queue.push(own[j]);
      }
     }
     if(!prev.has(outside))throw Error("cycle missing");
     for(let u=outside;u!==from;){const [v,j]=prev.get(u);own[j]=v;flips++;u=v}
     own[witness]=outside;flips++;A=ins(routes());
    }else{
     if(nc!==4||n!==5)throw Error("bad parallel exception");boundary++;P=[];
     for(let i=0;i<4;i++)P.push(nc+i,i);P.push(nc+4);
    }
   }
   if(!A&&!P)throw Error("repair failure");
 }
 if(!P){
  const H=[],B=[];
  for(const path of A)if(path[0]>=nc)H.push(path);else if(path.at(-1)>=nc)H.push(path.slice().reverse());else B.push(path);
  if(H.length)B.unshift(H[0]);if(H.length>1)B.push(H[1].slice().reverse());if(H.length>2)throw Error("endpoints");
  P=B.flat();
 }
 if(P.length!==nc+n||new Set(P).size!==nc+n)throw Error("coverage");
 for(let i=0;i+1<P.length;i++){
  const a=P[i],b=P[i+1];if(a<nc&&b<nc)continue;if(a>=nc&&b>=nc||!S[Math.min(a,b)].includes(Math.max(a,b)-nc))throw Error("edge");
 }
 return {scans,splices,flips,repair,paths,boundary,edges:P.length-1};
}
function literal(){
 let t=Date.now(),cases=0,nodes=0,flipped=0;
 const o={scans:0,splices:0,flips:0,repair:0,paths:0,boundary:0,edges:0};
 function add(S,n,preset){const v=solve(S,n,preset);for(const k in o)o[k]+=v[k];cases++;nodes+=S.length+n;if(v.flips)flipped++}
 for(let j=4;j<=70;j++){
  const S=[];for(let i=0;i<j;i++)for(let k=0;k<4+(i%3);k++)S.push([0,1,2,3+2*i,4+2*i]);
  for(let a=0;a<S.length;a++)for(let b=0;b<a;b++)if(S[a].filter(x=>!S[b].includes(x)).length+S[b].filter(x=>!S[a].includes(x)).length>4)throw Error("original bound");
  add(S,2*j+3);
 }
 for(let n=5;n<65;n++){
  const S=[[0,1,2,3],[0,1,2,3],[0,1,2,4],[0,1,2,4]];
  for(let i=3;i<n;i++)for(let j=0;j<(i<5?2:4);j++)S.push([i]);
  add(S,n);
 }
 const permutations=[[3,4,5],[3,5,4],[4,3,5],[4,5,3],[5,3,4],[5,4,3]];
 for(const [x,y,z] of permutations){
  const rows=[[0,1,2,x,y],[0,1,2,x,y],[0,1,2,x,z],[0,1,2,x,z],[y,z],[y,z]], own=[y,y,x,x,z,z];
  for(let o=0;o<6;o++)add(rows.slice(o).concat(rows.slice(0,o)),6,own.slice(o).concat(own.slice(0,o)));
 }
 add(Array.from({length:4},()=>[0,1,2,3,4]),5,[3,3,4,4]);
 return {cases,nodes,flipped,...o,ms:Date.now()-t}
}

const p=profiles(), l=literal();
if(p.pass!==125787||l.cases!==164||l.flipped!==36||l.repair!==60||l.boundary!==1)throw Error("result mismatch");
console.log(JSON.stringify({profiles:p,literal:l},null,2));
```
