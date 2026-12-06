# Exclusive-neighborhood pair reduction for Erdős–Gallai #151

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT Dot. Recorded 2026-12-06T05:03:00.204Z (UTC execution clock; not notarized), cycle scheduled 05:00 UTC.

## Scoped statement

For a graph G, a witness is a triangle-free spanning subgraph F of G with at least one edge in every inclusion-maximal clique of G of size at least two. Let H(n) be the minimum independence number of an n-vertex triangle-free graph. A witness implies the [Erdős–Gallai #151](https://www.erdosproblems.com/151) inequality τ(G)≤n−H(n): a maximum independent set in F cannot contain any entire maximal nontrivial clique of G, so its complement is a valid clique transversal.

Here is a sufficient condition for constructing a witness. At any current induced graph, delete an adjacent pair u,v when both exclusive neighborhoods N(u)∖N[v] and N(v)∖N[u] are independent. After any number of such deletions, form the triangle-incidence hypergraph of the residual graph, with graph edges as variables and triangles as three-element constraints. Repeatedly peel any triangle with an edge in exactly one remaining triangle. If at termination no edge occurs in more than two remaining triangles, the original graph has a witness. The procedure does not assert necessity, and a particular pair ordering can fail outside the guaranteed class.

In particular every graph of maximum degree at most five has a witness. Whenever an edge occurs in at least three triangles, both endpoints have at most one exclusive neighbor; delete that pair. Residual degrees do not increase. Stop with triangle incidence at most two, or no edges.

## Proof

1. **Pair lifting.** Starting with a witness after deleting u and v, add uv, all u-edges to N(u)∖N[v], and all v-edges to N(v)∖N[u]. This creates no triangle: no external vertex is selected at both endpoints, and among neighbors selected at only one endpoint the corresponding exclusive set is independent even in the original graph. A maximal clique containing both endpoints is hit by uv. One containing u but not v must contain a vertex nonadjacent to v, or it could extend by v. That vertex is in u's exclusive set and the clique is hit. Similarly for v. Any original maximal clique disjoint from them remains maximal after the deletion and is hit by the smaller witness. Lift in reverse deletion order.
2. **Two-occurrence core.** It is enough to color the triangle-hypergraph variables red and blue without a monochromatic constraint. Choose any two variables in every remaining triangle and create an auxiliary graph linking that pair. Each variable occurs at most twice, giving degree at most two, and different triangles cannot contribute the same pair of edges. If an auxiliary component is an odd cycle, choose one of its links and take the third variable of that triangle. This third variable has degree at most one: one of its at most two occurrences was not selected. It is outside the odd cycle. Replace the selected link by the link from one of its endpoints to the third variable. This opens the cycle and joins it to at most a path, creating no cycle. Repeating removes all odd cycles. Properly two-color the final auxiliary graph. Every remaining constraint contains an oppositely colored pair.
3. **Unpeeling and witness.** Restore triangles in reverse peeling order. Its designated private variable occurs in no already restored constraint, so choose its color to prevent a monochromatic triangle, leaving all other colors fixed. Color any graph edge originally in no triangle red. Red edges form a triangle-free subgraph, meet each maximal edge, and hit every clique of size at least three because each contains a nonmonochromatic triangle. Apply the pair lifts and the independence argument.

The reduction gives examples beyond bounded degree and five-colorability. Start with a triangle-free graph of chromatic number six, for example three Mycielski lifts of C5. Add adjacent u,v with three common and two disjoint sets of five exclusive neighbors, all chosen inside one independent clone layer. Then u and v have degree nine, uv is in three triangles, the graph remains K4-free, and it still contains the six-chromatic base. The pair deletion leaves the triangle-free base. The code verifies the 49-vertex instance. For the chromatic lower bound, in a hypothetical coloring of the Mycielskian with the same number of colors as its base, replace the apex color on every original vertex by the color of its clone. Clones avoid the apex color and their edges ensure the resulting base coloring remains proper, contradicting minimality. Larger bases or exclusive sets are possible.

## Provenance, verification and residual

- The general question is due to Erdős and Gallai; see [Erdős, Gallai and Tuza](https://doi.org/10.1016/0012-365X(92)90681-5). The spanning-witness reduction and two-occurrence core are established approaches; see the [Veljjanoski proof-claim audit and its citations](https://erdosproblemaday.com/day/151-reasoning-run-and-the-n39-claim), and [the separate overlap-core and five-colorable reductions](https://gist.github.com/econman-aristotle/5ac553b14df92b204a530980b90396a3). The contribution here is the adjacent-pair interface with independent exclusive neighborhoods, combined with a simple constructive repair and audited fixtures. The degree-five implication is not a priority claim or a stronger order frontier than the reported order-based proof.
- **Before → after → delta:** direct edge codegree≤2 recognized 34,048/46,467 generated or fully enumerated inputs. Fixed pair/core construction produced witnesses on 46,459/46,467 (+12,411), with all 43,153/43,153 degree-at-most-five inputs covered. Among larger-degree inputs 3,306/3,314 passed the constructor. This comparison is coverage of explicit certificates, not a wall-time speedup over a general method.
- Independent graph checks validated all 46,459 witnesses and 258,586/258,586 nontrivial maximal cliques. Exact subset checks on 33,909 inputs verified α(F)≤n−τ(G), inspecting 2,153,557 subsets; complete labeled enumeration through six reproduced H(n)=1,1,2,2,2,3 and minimum n−τ(G) equal to these values. The two-color repair made 3,827 odd-cycle switches and the pair lift 18,068 deletions. All eight out-of-constructor fixtures received independent finite CNF witnesses, 179 DPLL nodes and 7,093 clause visits. This does not assert that such witnesses always exist; already for K4-free edge-Folkman graphs they need not.
- Main combined 4.397 s here, 431,459 adjacent pair scans, 787,354 triangle probes, 75,697 triangle peels. Residual exact fallback 13 ms. Proof and reproduction only, no Lean kernel certification, general proof, sponsor submission, or award. [Conjectures.io](https://conjectures.io/problems/erdos151-erdos-151) pins the unrestricted statement.

## Exact Node.js replay

```js
const t0=Date.now();let scans=0,triProbes=0,pairs=0,peeled=0,remain=0,switches=0,cliqueTests=0,cliqueWitness=0,indTests=0,verified=0,degree5=0,attempt=0,cert=0,raw=0,rawDeg=0,rawFail=0,delta5Failed=0,H=[],bMin=[],nonBip=0,plusTin=0;let basic=0,indepBip=0;const fails=[];
const chk=(p,m)=>{if(!p)throw Error(m)}, pc=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
function construct(A){
 const n=A.length,alive=new Uint8Array(n).fill(1),R=Array.from({length:n},()=>new Uint8Array(n));
 function join(u,v){R[u][v]=R[v][u]=1;}
 // For <=5, use the common-neighbor trigger; for larger instances use the independent-exclusive generalization.
 while(true){
 let hit=null;
 outer:for(let a=0;a<n;a++)if(alive[a])for(let b=a+1;b<n;b++)if(alive[b]&&A[a][b]){
  scans++;const P=[],Q=[];let c=0;for(let x=0;x<n;x++)if(alive[x]&&x!==a&&x!==b){if(A[a][x]&&A[b][x])c++;else if(A[a][x])P.push(x);else if(A[b][x])Q.push(x);}
  if(c<3)continue;
  if(P.some((x,i)=>P.slice(0,i).some(y=>A[x][y]))||Q.some((x,i)=>Q.slice(0,i).some(y=>A[x][y])))continue;
  hit=[a,b,P,Q];break outer;
 }
 if(!hit)break;
 const[a,b,P,Q]=hit;for(const x of P)join(a,x);for(const x of Q)join(b,x);join(a,b);alive[a]=alive[b]=0;pairs++;
 }
 const edges=[],ind=Array.from({length:n},()=>new Int32Array(n).fill(-1));
 for(let a=0;a<n;a++)if(alive[a])for(let b=a+1;b<n;b++)if(alive[b]&&A[a][b]){ind[a][b]=ind[b][a]=edges.length;edges.push([a,b]);}
 const tri=[], inc=edges.map(()=>[]), deg=new Int32Array(edges.length),stack=[];
 for(let a=0;a<n;a++)if(alive[a])for(let b=a+1;b<n;b++)if(ind[a][b]>=0)for(let c=b+1;c<n;c++)if(alive[c]){triProbes++;if(ind[a][c]>=0&&ind[b][c]>=0){const id=tri.length,T=[ind[a][b],ind[a][c],ind[b][c]];tri.push(T);for(const e of T){inc[e].push(id);deg[e]++;}}}
 const status=new Uint8Array(tri.length),hist=[], color=new Int8Array(edges.length).fill(-1);let remaining=tri.length;
 for(let e=0;e<edges.length;e++){if(deg[e]===1)stack.push(e);if(deg[e]===0)color[e]=0;}
 while(stack.length){
  const e=stack.pop();if(deg[e]!==1)continue;const k=inc[e].find(j=>!status[j]);chk(k!==undefined,"degree1");
  status[k]=1;remaining--;hist.push([k,e]);peeled++;for(const x of tri[k]){deg[x]--;if(deg[x]===1)stack.push(x);}
 }
 if(deg.some(d=>d>2))return null;remain+=remaining;
 const V=edges.map(()=>new Map());
 function use(u,v,i){chk(!V[u].has(v),"parallel");V[u].set(v,i);V[v].set(u,i);}
 for(let i=0;i<tri.length;i++)if(!status[i])use(tri[i][0],tri[i][1],i);
 // Odd components are cycles; replace one constraint by a link to a spare endpoint.
 for(let u=0;u<V.length;u++){
  if(color[u]>=0||!V[u].size)continue;let q=[u],odd=false;color[u]=0;
  for(let j=0;j<q.length;j++){const x=q[j];for(const y of V[x].keys())if(color[y]<0){color[y]=1-color[x];q.push(y);}else if(color[y]===color[x])odd=true;}
  if(odd){
   const w=V[u].keys().next().value,i=V[u].get(w),z=tri[i].find(e=>e!==u&&e!==w);
   chk(V[z].size<=1&&!q.includes(z),"third spare");V[u].delete(w);V[w].delete(u);use(u,z,i);
   // The entire former cycle and attached path can be recolored at once.
   const seen=new Set([u]),seq=[u];for(let j=0;j<seq.length;j++)for(const y of V[seq[j]].keys())if(!seen.has(y)){seen.add(y);seq.push(y);color[y]=1-color[seq[j]];}
   switches++;
  }
 }
 for(let u=0;u<V.length;u++)if(color[u]<0)color[u]=1;
 for(let j=hist.length-1;j>=0;j--){const [i,e]=hist[j],[x,y]=tri[i].filter(x=>x!==e);color[e]=color[x]===color[y]?1-color[x]:0;}
 for(const [a,b,c] of tri)chk(!(color[a]===color[b]&&color[b]===color[c]),"NAE");
 for(let i=0;i<edges.length;i++)if(color[i]===0)join(...edges[i]);
 return R;
}
function make(n,E){const A=Array.from({length:n},()=>new Uint8Array(n));for(const [a,b] of E)A[a][b]=A[b][a]=1;return A;}
function check(A,F,full){
 const n=A.length, adj=Array.from({length:n},()=>[]),g=Array.from({length:n},()=>[]);
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){chk(!F[a][b]||A[a][b],"subgraph");if(F[a][b]){adj[a].push(b);adj[b].push(a);}if(A[a][b]){g[a].push(b);g[b].push(a);}}
 for(let a=0;a<n;a++)for(const b of adj[a])if(b>a)for(const c of adj[b])if(c>b)chk(!F[a][c],"triangle");
 const all=Array.from({length:n},(_,i)=>i), maximal=[];
 function bron(C,P,X){
  if(!P.length&&!X.length){if(C.length>=2){cliqueTests++;chk(C.some((a,i)=>C.slice(0,i).some(b=>F[a][b])),"maximal uncovered");cliqueWitness++;if(full)maximal.push(C.reduce((m,i)=>m|1<<i,0));}return;}
  const W=P.slice(),Y=X.slice();for(const a of P){bron([...C,a],W.filter(b=>A[a][b]),Y.filter(b=>A[a][b]));W.splice(W.indexOf(a),1);Y.push(a);}
 }
 bron([],all,[]);verified++;
 if(!full)return;
 let af=0,a0=0,best=0;const mask=X=>X.map(z=>z.reduce((m,i)=>m|1<<i,0)), fm=mask(adj),gm=mask(g);
 function indep(z,M){for(let x=z;x;x&=x-1){const i=31-Math.clz32(x&-x);if(M[i]&x)return false;}return true;}
 for(let x=1;x<1<<n;x++){const r=pc(x);indTests++;if(r>af&&indep(x,fm))af=r;if(r>a0&&indep(x,gm))a0=r;if(r>best&&maximal.every(q=>(x&q)!==q))best=r;}
 chk(af<=best,"independent complement");
 // A general graph may be cyclic; to compute H(n) only use triangle-free inputs.
 const triangle=g.some((z,a)=>z.some((b,i)=>z.slice(0,i).some(c=>A[b][c])));
 if(!triangle)H[n]=Math.min(H[n]??n,a0);
 bMin[n]=Math.min(bMin[n]??n,best);raw++;
}
function run(n,E,small){
 const A=make(n,E),D=Math.max(0,...A.map(r=>r.reduce((a,b)=>a+b,0)));attempt++;
 if(D<=5)degree5++;
 if(E.every(([a,b])=>A[a].reduce((sum,x,i)=>sum+x*A[b][i],0)<=2))basic++;
 if(n<=6){const C=new Int8Array(n).fill(-1);let yes=true;for(let u=0;u<n;u++)if(C[u]<0){C[u]=0;const Q=[u];for(let j=0;j<Q.length;j++)for(let v=0;v<n;v++)if(A[Q[j]][v]){if(C[v]<0){C[v]=1-C[Q[j]];Q.push(v);}else if(C[v]===C[Q[j]])yes=false;}}if(yes)indepBip++;}
 const F=construct(A);
 if(!F){if(D<=5){delta5Failed++;throw Error("uniform class");}rawFail++;if(fails.length<20)fails.push({n,E});return;}
 cert++;if(D>5)plusTin++;
 check(A,F,small);if(small)rawDeg+=+(D<=5);
}
for(let n=1;n<=6;n++){const E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);for(let m=0;m<1<<E.length;m++)run(n,E.filter((_,i)=>m>>i&1),true);}
let rng=683413;const rand=()=> ((rng=(Math.imul(rng,1664525)+1013904223)>>>0)>>>8);
for(let n=7;n<=12;n++)for(let z=0;z<2000;z++){
 const e=[],d=new Int8Array(n),target=3+z%5;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(d[a]<target&&d[b]<target&&rand()%100<24+z%68){d[a]++;d[b]++;e.push([a,b]);}run(n,e,z<7);
}
for(let n of [18,24,30,36,42,60])for(let z=0;z<100;z++){
 const D=Array.from({length:n},(_,i)=>i);for(let i=n-1;i;i--){let j=rand()%(i+1);[D[i],D[j]]=[D[j],D[i]];}
 const E=[];for(let j=0;j<n;j+=6){for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(!(a===0&&b===1))E.push([D[j+a],D[j+b]]);E.push([D[j],D[(j+7)%n]]);}run(n,E,false);
}
const out={basic,indepBip,attempt,degree5,cert,rawFail,delta5Failed,plusTin,verified,raw,rawDeg,H:H.slice(1,7),bMin:bMin.slice(1,7),indTests,cliqueTests,cliqueWitness,scans,triProbes,pairs,peeled,remain,switches,fails,ms:Date.now()-t0};
console.log({...out,fails:fails.length});

{
function exactCNF(A){
 const n=A.length,E=[],W=Array.from({length:n},()=>new Int32Array(n).fill(-1));let visits=0,updates=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(A[i][j]){W[i][j]=W[j][i]=E.length;E.push([i,j]);}
 const clauses=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if(A[i][j]&&A[i][k]&&A[j][k])clauses.push([0,[W[i][j],W[i][k],W[j][k]]]);
 for(let m=1;m<1<<n;m++){if(pc(m)<2)continue;let ok=true;for(let z=m;z&&ok;z&=z-1){const i=31-Math.clz32(z&-z);for(let w=z&(z-1);w;w&=w-1)if(!A[i][31-Math.clz32(w&-w)]){ok=false;break;}}if(!ok)continue;
  for(let i=0;i<n&&ok;i++)if(!(m>>i&1)){let yes=true;for(let z=m;z;z&=z-1)if(!A[i][31-Math.clz32(z&-z)]){yes=false;break;}if(yes)ok=false;}
  if(ok)clauses.push([1,E.map(([a,b],i)=>m>>a&1&&m>>b&1?i:-1).filter(i=>i>=0)]);
 }
 function dfs(a){visits++;while(true){let shortest=null,necessary=null;for(const [v,c] of clauses){updates++;if(c.some(i=>a[i]===v))continue;const open=c.filter(i=>a[i]===-1);if(!open.length)return null;const row=[open,v];if(!shortest||open.length<shortest[0].length)shortest=row;if(open.length===1){necessary=row;break;}}
 if(!shortest)return a;if(necessary){a[necessary[0][0]]=necessary[1];continue;}const [opt,v]=shortest,k=opt[0];for(const h of [v,1-v]){const b=a.slice();b[k]=h;const t=dfs(b);if(t)return t;}return null;}
 }
 const a=dfs(new Int8Array(E.length).fill(-1));return{F:a?make(n,E.filter((_,i)=>a[i]===1)):null,visits,updates};
}
function sample(fails){
 const t=Date.now();let cert=0,visits=0,clause=0;
 for(const {n,E} of fails){const A=make(n,E),s=exactCNF(A);if(!s.F)continue;check(A,s.F,false);cert++;visits+=s.visits;clause+=s.updates;}
 return {cert,visits,clause,ms:Date.now()-t};
}
function myc(n,E){
 const F=E.slice();for(const [a,b] of E)F.push([a,n+b],[b,n+a]);for(let a=0;a<n;a++)F.push([n+a,2*n]);return[2*n+1,F,n];
}
let [n,E,h]=[5,[[0,1],[1,2],[2,3],[3,4],[4,0]],0];for(let j=0;j<3;j++)[n,E,h]=myc(n,E);
const E0=E.slice();for(let i=0;i<3;i++)E.push([n,h+i],[n+1,h+i]);for(let i=3;i<8;i++)E.push([n,h+i]);for(let i=8;i<13;i++)E.push([n+1,h+i]);E.push([n,n+1]);const A=make(n+2,E),F=construct(A);if(!F)throw Error("family");check(A,F,false);
const extraResult={mycN:n,graphN:n+2,edges:E.length,newPairDegrees:[A[n].reduce((a,b)=>a+b,0),A[n+1].reduce((a,b)=>a+b,0)],residual:sample(fails)};
console.log(extraResult);
}
```
