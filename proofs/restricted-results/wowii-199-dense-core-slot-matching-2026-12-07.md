# WOW II #199: dense cores and a second Hall matching

Founding research direction: BUGZ. AI-assisted proof and computation. Recorded 2026-12-07T10:34:02.923Z (UTC, not notarized).

## Result

Let a finite simple split graph have clique \(C\) and independent side \(I\), with a designated \(Q\subseteq I\) of size \(q\ge3\). Write \(J=I\setminus Q\). Assume:

1. Every clique vertex sees all but at most one vertex of \(Q\).
2. Every clique vertex sees at most \(r\) vertices of \(J\), and every vertex of \(J\) sees at least \(2r\) clique vertices, for an integer \(r\ge1\).
3. Every vertex of \(Q\) has a clique neighbor, and \(|C|-|J|\ge q-1\).

Then the graph has a Hamiltonian path. The size condition in (3) is automatic from the others if \(|C|\ge2q-3\). This holds for arbitrary graph order and is constructive. It does not imply a Hamiltonian cycle.

## Proof

For each \(X\subseteq J\), incidence counting gives \(2r|X|\le r|N(X)|\), so \(|N(X)|\ge2|X|\). Apply Hall's theorem to two copies of each vertex of \(J\). The inequalities for full doubled subsets imply every inequality for partial doubled subsets, because the number of copies in any partial subset is at most twice the size of its original support. The resulting disjoint two-edge paths, one for each \(J\) vertex, together with unused clique vertices as singleton paths, cover \(C\cup J\). Each path has only clique endpoints, and there are \(s=|C|-|J|\) paths. Also \(|J|\le \lfloor |C|/2\rfloor\).

For an endpoint \(v\), call \(N(v)\cap Q\) its label. There are two endpoints from distinct paths whose labels together cover \(Q\). Indeed if a label is \(Q\) itself use any endpoint on another path. If not, every label misses exactly one vertex; if all cross-path pairs missed the same vertex on both labels, comparison with an endpoint on another path would force all endpoints to omit that one vertex. Every clique vertex is a physical endpoint of one of the paths, so this would contradict the non-isolation assumption on \(Q\).

Order and orient all \(s\) paths so the two chosen endpoints become the first and last. There are \(s-1\ge q-2\) interfaces; mark any \(q-2\) of them as slots, and mark both outside ends. An outside slot can take any core vertex in the label of its endpoint (at least \(q-1\) choices). An interface slot takes a core vertex in the intersection of the two endpoint labels (at least \(q-2\) choices).

The slot neighborhoods satisfy Hall's condition: any nonempty collection of size at most \(q-2\) has at least \(q-2\) available labels; a collection of size \(q-1\) includes an outside slot and thus has at least \(q-1\); all \(q\) slots together have union \(Q\) because the two outside labels do. Match them injectively to \(Q\). Insert these matched vertices in the marked slots, join the other interfaces directly by clique edges, and read the result in order. This is a Hamiltonian path and does not repeat vertices. Finally \(s\ge \lceil |C|/2\rceil\) proves the sufficient order condition.

## Application to WOW II #199

[DeLaViña's printed #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks for a Hamiltonian path in a graph with maximum induced tree order six and connectivity four. In the split subcase, every independent vertex has at least four neighbors and each clique row has size at most five (otherwise a clique center and six independent leaves induce a tree of order seven). If some four columns see at least three neighbors in **every** clique row, then assumption (2) holds with \(r=2\). If \(|C|\ge5\), the theorem above applies with \(q=4\). If \(|C|=4\), every independent vertex sees the whole clique, so \(|I|\le5\) by the row bound and a Hamiltonian path follows by alternation. Smaller clique size is incompatible with the degree assumption. Dropping the path-count condition in the abstract theorem is not valid: four clique vertices completely joined to six independent vertices satisfy the other conditions for \(q=4,r=2\), but a path can have at most one more independent vertex than clique vertices. This negative control is not a #199 instance.

This closes an unbounded class outside the [previous three-column theorem](https://github.com/onethewar/sluts/blob/a7f5d8658ab6a15e229dd1a360b6ba43e96bd80d/proofs/restricted-results/wowii-199-five-neighbor-three-core-connectivity-four-2026-12-07.md), including its stated 27-vertex residual example. Specifically take the five-subsets of seven columns with at least three members of \(\{0,1,2,3\}\), then add four rows consisting of that fixed four-set plus column 7. The 19 rows have empty intersection, so no three-column core could contain all but two neighbors of every size-five row. Each independent degree is at least four, column 7 has degree exactly four, and any two rows have symmetric difference at most four. Thus this is a genuine connectivity-four/maximum-induced-tree-six instance: an induced tree in a split graph has at most two clique vertices, and with two its order is bounded by two plus their row symmetric difference. It attains six by a size-five row and its leaves. One can adjoin arbitrarily many additional columns with four rows each, every row equal to the fixed four-set plus its new column, preserving all checks and the empty row intersection.

## Verification and limits

Literal witnesses: 931 of 931 valid paths, 123,913 checked edges, including 129 relabelings of the earlier residual fixture (including the original), 96 larger versions preserving the #199 hypotheses, 704 broader dense-core cases, and the two small clique cases. Work: 155,283 first-matching edge inspections and 7,659 slot assignments. A separate subset-DP tested 140,000 synthetic slot profiles for core sizes four to ten. An independent literal backtrack tested all 2,541 abstract four-core slot profiles in the stated size class with two outside labels of full union. The sufficient-condition proof is not inferred from sampling. One independent-set imbalance falsifier shows why the general route-count condition cannot be silently dropped. Final local replay: 20.607 s; no equal-work runtime comparison.

No coverage claim for all size-five strata, general split graphs or nonsplit graphs. The significant transfer is from one Hall cover to a second Hall match on the route interfaces, avoiding the prior finite endpoint enumeration in this dense-core regime. Next: determine what survives when rows may miss two members of a four-column core; the slot lower bounds used here no longer imply Hall. No novelty, independent referee acceptance, or prize submission claimed.

Save the following as a Node.js script. It produces a literal path for the previous open fixture (clique rows numbered from zero, independent vertices offset by the number of clique rows).

```js

function auditDenseCore(){
let t=Date.now(),seed=92042;const rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
const w={graphs:0,residual:0,sparseOther:0,boundary:0,checkedEdges:0,assign:0,hall:0,grownResidual:0,negative:0,jointProfiles:0,literalJointProfiles:0};
function makePath(rows,n,k){
 const nc=rows.length, q=k;const inc=Array.from({length:n},(_,i)=>rows.map((r,j)=>r.includes(i)?j:-1).filter(j=>j>=0)), mat=rows.map(r=>new Set(r));
 if(inc.some(x=>x.length<4)||rows.some(r=>r.filter(j=>j<q).length<q-1||r.filter(j=>j>=q).length>2))throw Error("premise");
 const owner=Array(nc).fill(-1), slots=Array.from({length:2*(n-q)},(_,i)=>q+(i>>1));
 function match(s,seen){for(const r of inc[slots[s]]){w.hall++;if(seen.has(r))continue;seen.add(r);if(owner[r]<0||match(owner[r],seen)){owner[r]=s;return true;}}return false;}
 if(!slots.every((_,i)=>match(i,new Set())))throw Error("Hall");
 const A=[];for(let i=q;i<n;i++){const v=owner.map((x,j)=>x>=0&&slots[x]===i?j:-1).filter(j=>j>=0);if(v.length!==2)throw Error("owner");A.push([v[0],nc+i,v[1]]);}
 for(let i=0;i<nc;i++)if(owner[i]<0)A.push([i]);
 let path;
 if(A.length<q-1){if(q!==4||nc!==4||n>5||inc.some(x=>x.length!==4))throw Error("boundary");
  path=[];for(let j=0;j<n;j++){path.push(nc+j);if(j<nc)path.push(j);}if(path.length!==nc+n)throw Error('boundary count');w.boundary++;
 }else{
  let best;
  for(let a=0;a<A.length&&!best;a++)for(let b=a+1;b<A.length&&!best;b++)for(let l of [0,A[a].length-1])for(let r of [0,A[b].length-1]){
   if(Array.from({length:q},(_,i)=>i).every(i=>mat[A[a][l]].has(i)||mat[A[b][r]].has(i)))best=[a,b,l,r];
  }
  if(!best)throw Error("ends");
  const [i,j,u,v]=best,first=A[i].slice(),last=A[j].slice();if(u)first.reverse();if(!v)last.reverse();
  const R=[first,...A.filter((_,idx)=>idx!==i&&idx!==j),last],mask=x=>new Set(rows[x].filter(j=>j<q));
  const needs=[mask(first[0]),...Array.from({length:q-2},(_,k)=>new Set([...mask(R[k].at(-1))].filter(x=>mask(R[k+1][0]).has(x)))),mask(last.at(-1))];
  const use=new Set(),labels=[];function assign(k){if(k===q)return true;for(const x of needs[k])if(!use.has(x)){w.assign++;use.add(x);labels[k]=x;if(assign(k+1))return true;use.delete(x);}return false;}
  if(!assign(0))throw Error("second Hall");
  path=[nc+labels[0]];for(let k=0;k<R.length;k++){path.push(...R[k]);if(k<q-2)path.push(nc+labels[k+1]);}path.push(nc+labels[q-1]);
 }
 if(path.length!==nc+n||new Set(path).size!==nc+n||path.some((x,k)=>x<0||x>=nc+n||(k&&((x>=nc&&path[k-1]>=nc)||(x>=nc&&!mat[path[k-1]].has(x-nc))||(path[k-1]>=nc&&!mat[x].has(path[k-1]-nc))))))throw Error("literal");
 w.graphs++;w.checkedEdges+=path.length-1;return path;
}
const comb=(n,k)=>{const A=[];function rec(r,s){if(r.length===k){A.push(r);return;}for(let x=s;x<n;x++)rec(r.concat(x),x+1);}rec([],0);return A;};
const example=comb(7,5).filter(r=>r.filter(j=>j<4).length>=3).concat(Array.from({length:4},()=>[0,1,2,3,7]));
if(example.some(a=>example.some(b=>a.filter(x=>!b.includes(x)).length+b.filter(x=>!a.includes(x)).length>4)))throw Error("example row stratum");
w.originalPath=makePath(example,8,4);w.residual++;
for(let a=0;a<128;a++){
 const C=Array.from({length:7},(_,i)=>(5*i+3*a)%7);
 const S=example.map(r=>r.map(j=>j<4?(j+a)%4:j)).sort((A,B)=>{const z=r=>r.reduce((s,x)=>s+C[x%7],0);return z(A)-z(B);});makePath(S,8,4);w.residual++;
}
for(let extra=1;extra<=96;extra++){
 const S=example.map(r=>r.slice());for(let x=0;x<extra;x++)for(let duplicate=0;duplicate<4;duplicate++)S.push([0,1,2,3,8+x]);
 if(S.some(a=>a.filter(j=>j<4).length<3||a.length!==5))throw Error('growth');
 makePath(S,8+extra,4);w.grownResidual++;
}
// K4 joined to six independent vertices satisfies the general conditions except path count;
// every path alternates or reduces the possible number of independent vertices, hence I>C+1 fails.
if(!(6>4+1))throw Error('missing negative control');w.negative++;
for(let k=4;k<=14;k++)for(let m=0;m<64;m++){
 const J=k+1+rnd(28),n=k+J, rows=[];
 for(let j=k;j<n;j++)for(let a=0;a<4;a++){
   const off=rnd(k),r=Array.from({length:k},(_,i)=>i).filter(i=>i!==off);r.push(j);
   if(a===0){const p=k+(j-k+1)%J;r.push(p);}rows.push(r);
 }
 for(let a=0;a<k;a++)rows.push(Array.from({length:k},(_,i)=>i));
 makePath(rows,n,k);w.sparseOther++;
}
for(const n of [4,5])makePath(Array.from({length:4},()=>Array.from({length:n},(_,j)=>j)),n,4);
for(let q=4;q<=10;q++){
 const all=(1<<q)-1, masks=[all,...Array.from({length:q},(_,j)=>all^(1<<j))], K=[];
 for(const a of masks)for(const b of masks)if((a|b)===all)K.push([a,b]);
 let L=[...new Set(masks.flatMap(a=>masks.map(b=>a&b)))];
 for(let j=0;j<20000;j++){
  const e=K[rnd(K.length)],u=Array.from({length:q-2},()=>L[rnd(L.length)]).concat(e);
  let r=[1];for(const y of u){let a=new Uint8Array(1<<q);for(let i=0;i<r.length;i++)if(r[i])for(let z=y&~i;z;z&=z-1)a[i|(z&-z)]=1;r=a;}
  if(!r[all])throw Error("slot Hall");w.jointProfiles++;;
 }
}
const all=15,T=[15,14,13,11,7],W=[...new Set(T.flatMap(a=>T.map(b=>a&b)))];
for(const a of T)for(const d of T)if((a|d)===all)for(const b of W)for(const c of W){
 const v=[a,b,c,d], visit=(j,used)=>j===4||[0,1,2,3].some(z=>v[j]&1<<z&&!(used&1<<z)&&visit(j+1,used|1<<z));
 if(!visit(0,0))throw Error("literal slot");
 w.literalJointProfiles++;
}
return {...w,ms:Date.now()-t};
}

console.log(auditDenseCore());
```
