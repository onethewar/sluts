# WOW II #199: Hamiltonian cycles from a two-column transversal of split triples

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-07T00:03:19.491Z (UTC, not notarized).

## Theorem
Let G be a finite simple split graph of order at least three with clique C and independent set I. Suppose each independent vertex has at least four neighbors, every clique vertex has at most three independent neighbors, and some set P⊆I of at most two vertices meets the independent neighborhood of every clique vertex with three independent neighbors. Then G has a Hamiltonian cycle.

In particular this certifies a class of the connectivity-four split cases of [DeLaViña’s WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), for arbitrarily large independent sides, when the original induced-tree bound is also imposed. The clique-neighborhood and transversal hypotheses of this theorem are additional; general connectivity four is not resolved. The earlier [connectivity-three split result](https://github.com/onethewar/sluts/blob/732207fa3b3e0b83e87944aa02a09d61d5376837/proofs/restricted-results/wowii-199-all-split-connectivity-three-2026-12-06.md) uses different constraints.

## Residual matching with exposed clique ends
Let J=I−P. Every clique row is incident to at most two columns of J. For X⊆J there are at least 4|X| incidences into N(X), so |N(X)|≥2|X|. Hall's condition on two copies of each column holds, since any set of copies is supported on X and has at most 2|X| members. Thus assign two distinct clique neighbors to each residual column w, with all assigned rows distinct; put them on a two-edge segment through w. Regard every unused clique vertex as its own one-vertex path. This is a vertex-disjoint path cover of G−P, and initially every clique vertex is available as a path endpoint (for a singleton count its vertex only once). Each path has at most two different endpoints. To insert a vertex of P, take two of its endpoint-neighbors in distinct paths and concatenate the paths through it. Endpoints not used to make that join remain endpoints; using a singleton does not needlessly remove its single endpoint from both ends of the argument.

If P is empty nothing needs insertion. If P has one vertex, four neighbors across paths of at most two different endpoints guarantee an insertion. Now let P={a,b}. If b has at least five neighbors, first insert a arbitrarily using distinct paths; at most two b-endpoints become inaccessible, leaving at least three and ensuring that b can be inserted. If b has exactly four neighbors and a has an endpoint-neighbor outside N(b), choose it for the first join, with another a-neighbor in a different path. At most one b-endpoint is lost and the same argument applies. Initially all clique vertices are endpoints, so these cases fail only when N(a)=N(b)=U has size exactly four.

## The four common-neighbor obstruction and its repair
If the four U vertices occur in at least three initial paths, their endpoint counts by path are 2+1+1 or 1+1+1+1. In the first case insert a between a path with two U endpoints and one with one; this leaves a U endpoint of the joined path and another in the untouched path. In the second case insert a between any two of the paths, leaving two other paths. Now insert b at two remaining U endpoints on different paths.

The remaining case is a 2+2 distribution over just two paths. An arbitrary first join here can leave b's only endpoints on the same path. Reserve any u∈U by excluding it from the residual matching. Since u is adjacent to both a and b, it has at most one neighbor in J. For a set X⊆J affected by deleting u, count incident edges before deletion: 4|X|≤2|N(X)|−1. Therefore |N(X)|≥2|X|+1, and after deletion the doubled Hall condition still holds. Recompute the matching; u is now a singleton path, and the other three U vertices necessarily occur on at least two other paths. Apply the preceding case. This one reserved vertex is the constructive repair for the borderline count.

All paths now include their assigned independent vertices and start and end in C. Concatenate the disjoint paths with clique edges, then close from the last endpoint to the first. At order at least three these are distinct clique endpoints as needed (if one path remains it is already spanning, and its endpoint edge is not an internal path edge). If I is empty the clique itself suffices.

## Relation to the original premise and prior results
If the largest induced tree has order at most six, its split-row incidence formulation permits support size at most five and pairwise symmetric difference at most four. In the degree-three stratum assumed here the triple neighborhoods are therefore pairwise intersecting. This theorem handles the ones with a transversal of size at most two; triple families of transversal number three and rows with four or five independent neighbors remain outside the proof. There is no independent-side order cutoff.

Dai, Zhang, Broersma and Zhang [proved Hamiltonicity for 3-connected split graphs without an induced four-leaf star](https://doi.org/10.1016/j.disc.2022.112826). That hypothesis does not imply or follow from this theorem's hypotheses in general. In particular this proof includes graphs with an induced four-leaf star: take any row with three independent neighbors and a clique row with no independent neighbors. Their induced star uses the three independent vertices and that second clique row as leaves. Such a zero row can be added to the unbounded common-pair fixtures without breaking either the transversal or the original order-six induced-tree premise. The new result is the bounded endpoint repair and its unbounded split class, not Hall's theorem or a claim of external priority.

## Verification and residual

The constructive replay verified **1,394/1,394** literal Hamiltonian cycles, checking **352,286** original cycle edges and every vertex exactly once. It includes **634/634** cases checked against the original order-six split premise, of which 576 contain a four-leaf induced star. The graph generator forces the common-neighbor repair on 572 inputs, and the replay takes that branch 573 times in total. It enumerates 53,448 four-column multiset candidates, tests incidence admissibility, and includes independent sides up to 146. Total matching runs 1,967, adjacency scans 1,779,611, path splices 2,785.

The full all-row-pairs replay took 27169 ms and 81,701,304 symmetric-difference comparisons. Deduplicating equal supports and comparing each distinct unordered pair once preserves the condition and yielded 2046 ms and 2,118,153 comparisons. All other recorded counts agreed. This is a matched single-run verification comparison, not a speed claim against an external solver. These finite controls support an unbounded proof but do not replace it.

Residual: triple transversals of size three, support sizes four and five, broader connectivities, and nonsplit inputs. No external adjudication, prize submission, or payment.

Save the following as `replay.js` and run `node replay.js`.

```js
const T=Date.now(),I=(n)=>Array.from({length:n},(_,i)=>i);
const ck=(b,m)=>{if(!b)throw Error(m);};
let matches=0,scans=0,reserve=0,splices=0,edges=0,nodes=0,eligible=0,wow=0,starWitness=0,checks=0,cases=0;
function graph(A,r){const N=I(r).map(()=>[]);A.forEach((a,i)=>a.forEach(j=>N[j].push(i)));return N;}
function solve(A,N,P){
 const m=A.length,r=N.length,base=I(r).filter(x=>!P.includes(x));let used=null;
 function matching(drop=-1){
  const mate=Array(m).fill(-1),assign=Array(2*base.length).fill(-1);
  function push(z,seen){
   for(const u of N[base[z>>1]]){scans++;if(u===drop||seen[u])continue;seen[u]=true;
    if(mate[u]<0||push(mate[u],seen)){mate[u]=z;assign[z]=u;return true;}}
   return false;
  }
  for(let j=0;j<assign.length;j++)ck(push(j,Array(m).fill(false)),"matching failed");
  matches++;
  const S=base.map((c,i)=>[assign[2*i],m+c,assign[2*i+1]]);
  const taken=new Set(assign);for(let i=0;i<m;i++)if(!taken.has(i))S.push([i]);return S;
 }
 let S=matching();
 const ends=p=>p.length===1?p:[p[0],p.at(-1)];
 function candidates(c){const X=new Set(N[c]);return S.flatMap((p,i)=>ends(p).filter(v=>X.has(v)).map(v=>({i,v}))); }
 function join(a,b,x){
  ck(a.i!==b.i,"same segment");
  const p=S[a.i].slice(),q=S[b.i].slice();
  if(p.at(-1)!==a.v)p.reverse();if(q[0]!==b.v)q.reverse();
  ck(p.at(-1)===a.v&&q[0]===b.v,"orientation");
  S=S.filter((_,j)=>j!==a.i&&j!==b.i);S.push([...p,m+x,...q]);splices++;
 }
 function unique(x){const a=candidates(x);for(const p of a)for(const q of a)if(p.i!==q.i)return [p,q];throw Error("no insertion");}
 if(P.length===2){
  const [a,b]=P, B=new Set(N[b]);
  if(N[b].length>=5)join(...unique(a),a);
  else{
   const other=candidates(a).find(o=>!B.has(o.v));
   if(other){const q=candidates(a).find(o=>o.i!==other.i);ck(q,"no second A");join(other,q,a);}
   else{
    ck(N[a].length===4&&N[b].length===4,"not four identical endpoints");
    if(new Set(candidates(a).map(x=>x.i)).size===2){S=matching(N[a][0]);reserve++;}
    const M=new Map();for(const x of candidates(a)){if(!M.has(x.i))M.set(x.i,[]);M.get(x.i).push(x);}
    const grp=[...M.values()].sort((a,b)=>b.length-a.length);ck(grp.length>=3,"no remaining bridge");
    join(grp[0][0],grp[1][0],a);
   }
  }
  join(...unique(b),b);
 }else for(const c of P)join(...unique(c),c);
 return S.flat();
}
function run(A,r,P,requireWOW=false){
 const N=graph(A,r);ck(N.every(x=>x.length>=4)&&A.every(x=>x.length<=3),"domain");
 ck(A.every(x=>x.filter(v=>!P.includes(v)).length<=2)&&P.length<=2,"transversal");
 const m=A.length, path=solve(A,N,P);
 ck(path.length===m+r&&new Set(path).size===m+r,"coverage");
 for(let i=0;i<path.length;i++){
  const u=Math.min(path[i],path[(i+1)%path.length]),v=Math.max(path[i],path[(i+1)%path.length]);
  ck(u<m&&(v<m||A[u].includes(v-m)),"nonedge");edges++;
 }
 cases++;nodes+=path.length;
 if(requireWOW){
  const U=[...new Map(A.map(a=>[a.slice().sort((x,y)=>x-y).join(),a])).values()];
  for(let i=0;i<U.length;i++)for(let j=0;j<i;j++){const a=U[i],b=U[j];ck(a.filter(x=>!b.includes(x)).length+b.filter(x=>!a.includes(x)).length<=4,"tree bound");checks++;}
  wow++;
  if(A.some(a=>a.length===3&&A.some(b=>a.every(x=>!b.includes(x)))))starWitness++;
 }
}
let seed=1990019;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(n*seed/4294967296);}
for(let r=2;r<=144;r++)for(let v=0;v<4;v++){
 const A=[[0,r,r+1],[0,r,r+1],[1,r,r+1],[1,r,r+1]];
 for(let x=0;x<r;x++)for(let y=0;y<(x<2?2:4)+rand(2);y++)A.push([x]);
 if(v%2)A.push([]);
 if(v>=2)A.push([0,1]);
 run(A,r+2,[r,r+1],true);
}
const force=reserve;ck(force===572,"forced reserve not exercised");
for(let r=2;r<=96;r++)for(let v=0;v<8;v++){
 const A=[];
 for(let round=0;round<4;round++){
  const p=I(r);for(let j=r-1;j>=1;j--){const k=rand(j+1);[p[j],p[k]]=[p[k],p[j]];}
  for(let k=0;k<r;k+=2){const s=p.slice(k,k+2);if(rand(2))s.push(r+rand(2));A.push(s);}
 }
 for(let z=0;z<4;z++){A.push([r]);A.push([r+1]);}if(v%2)A.push([]);
 run(A,r+2,[r,r+1]);
}
const m=4;
for(const size of [4,5,6]){
 const subsets=I(1<<m).filter(i=>i!==15).map(b=>I(m).filter(x=>b&(1<<x)));
 const A=[];
 function all(lo){
  if(A.length===size){eligible++;const N=graph(A,m);if(N.some(a=>a.length<4))return;
   const P=I(m).flatMap((a,i)=>I(m).slice(i+1).map(b=>[a,b])).find(P=>A.every(x=>x.filter(v=>!P.includes(v)).length<=2));
   if(P)run(A,m,P,A.every(a=>A.every(b=>a.filter(x=>!b.includes(x)).length+b.filter(x=>!a.includes(x)).length<=4)));
   return;
  }
  for(let j=lo;j<subsets.length;j++){A.push(subsets[j]);all(j);A.pop();}
 }
 all(0);
}
for(const [A,r,P] of [[I(5).map(()=>[0]),1,[0]],[[[0,1],[0],[0],[0],[1],[1],[1]],2,[]],[[[0,1,2],[0,1,2],[0,1,2],[0,1,2]],3,[0,1]]]){
 run(A,r,P,true);
}
const z={cases,matches,reserve,force,splices,edges,nodes,eligible,wow,starWitness,checks,scans,ms:Date.now()-T};
console.log(JSON.stringify(z));
```
