# WOW II 133 when the vertices of degree other than two induce a forest

Founding research direction: BUGZ. AI-assisted proof and computation: ChatGPT Dot. Timestamp 2026-12-06T12:32:08.937Z UTC (not notarized); scheduled 2026-12-06 12:30 UTC.

**Theorem.** Let G be a finite connected simple graph of order at least two and radius r. Let B contain all its vertices whose degree is not two, and suppose G[B] is a forest. Let P be the maximum order of an induced path and L the mean of the independence numbers of the open neighborhoods. Then P ≥ max(r+1, 2r−2) and L < 4. Consequently P ≥ r+L whenever r≥2+ceil(L), in particular for every r≥6. For graphs under these assumptions containing a four-cycle, the weaker exponent-zero target P≥r+1 holds at every radius. For C4-free graphs the former is the real-valued [WOW II 133 target](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean).

**Proof.** Extend G[B] to a spanning tree T of G. On a diametral path of T, any two vertices of B joined by an edge in G are consecutive if both lie on the path: the edge is in T, and T has a unique path between its endpoints. Thus every possible chord has an endpoint of degree two in G. Once the two end vertices of the diametral path are removed, a surviving degree-two vertex already spends both edges of G on its two neighbors in the original path. It cannot meet a chord. The trimmed path is induced and has order diam(T)−1 when nonempty. Since deleting edges cannot lower eccentricities, rad(T)≥r, and a tree diameter is at least 2rad(T)−1. Thus P≥2r−2; independently any shortest path from a vertex to one at distance at least r is induced and has at least r+1 vertices.

Set D=V(G) minus B, M=|E(G)| and n=|V(G)|. If B is nonempty, there are at most |B|−1 edges internal to B and at most 2|D| edges incident with D, giving M≤|B|−1+2|D|<2n. If B is empty, G is a cycle and M=n. Local independence is bounded by local degree, hence L≤2M/n<4. Combine with the induced-path bound to obtain both assertions.

**Transfer from the preceding proof.** In an edge-subdivision architecture, an unsubdivided edge is harmless when retained in T. Thus this result allows any forest of unsubdivided base edges, with all remaining edges replaced by paths of arbitrary lengths ≥2, in the stated radius regime (and any better certified cutoff from L). The earlier [all-edges-subdivided theorem](https://github.com/onethewar/sluts/blob/239029f35153b65f3a475a80f9fbd01ded63db9b/proofs/restricted-results/wowii-133-nonuniform-subdivisions-2026-12-06.md) retains its all-radius guarantee, a separate lane rather than superseded. Strictly new relative to that lane: take K4 with its center-to-leaf three-edge star left unsubdivided, replace the other three edges by length-three paths, and attach a path of length at least 12 at the center. The graph is C4-free, non-cactus, and graph radius is at least six. Degree-three-or-higher adjacent vertices exclude any representation that subdivides every edge of a simple base at least once.

**Before → after → delta → verification → residual.** On the declared C4-free test slice, there are 6,628 certified cases, including 5,477 graphs with an edge whose endpoints both have degree other than two. Across the full fixture, 10,101/13,010 forest-eligible graphs passed the constructed real threshold; all 7,739 small covered cases checked by independent target-length induced search agreed. Coverage is not a conjecture-completion percentage: 7601 of the small certificates and 52 of the larger certificates use a tree path that keeps at least one endpoint when legal, rather than the unconditional trimmed-path cutoff. Of the 2,909 uncovered small forest graphs, a separate search found 2,041 additional graphs satisfying the stronger real-valued target, leaving 868 nonpasses on that stronger target across the all-graph slice (not asserted C4-free or conjecture counterexamples). Test population: all 33,866 simple labeled graphs on 2–6 vertices, of which 27,475 connected, and 2,500 seeded nonuniform designs. Exact work: 195,804 radius BFS traversals, 195,804 local independence requests, 141,207 branching search nodes on neighborhood subsets, 111,950 independent path-search nodes. Replay 3.798 s including 3.223 s on larger designs. No runtime superiority, formal Lean proof, external referee or priority claim. Remaining meaningful scope: small radius with higher L and a cyclic core of edges between non-degree-two vertices; no prize claim.

## Standalone verification, Node.js

```js

const T=Date.now();
let state=4261509;
function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>7)%n;}
const mk=n=>Array.from({length:n},()=>[]);
const edge=(a,u,v)=>{a[u].push(v);a[v].push(u);};
function DS(n){const p=Array.from({length:n},(_,j)=>j), f=x=>p[x]===x?x:(p[x]=f(p[x]));return (x,y)=>{x=f(x);y=f(y);if(x===y)return false;p[y]=x;return true;};}
function bfs(a,s){const d=new Int32Array(a.length).fill(-1),p=new Int32Array(a.length).fill(-1),q=[s];d[s]=0;for(let i=0;i<q.length;i++)for(const v of a[q[i]])if(d[v]<0){p[v]=q[i];d[v]=d[q[i]]+1;q.push(v);}const z=q.at(-1);return {d,p,z,all:q.length,e:d[z]};}
function forestTree(a){const n=a.length,t=mk(n),join=DS(n),later=[];let high=0,M=0;
 for(let u=0;u<n;u++)for(const v of a[u])if(u<v){M++;if(a[u].length!==2&&a[v].length!==2){high++;if(!join(u,v))return null;edge(t,u,v);}else later.push([u,v]);}
 for(const [u,v] of later)if(join(u,v))edge(t,u,v);
 return {t,high,M};
}
let neighborhoods=0,neighborhoodMasks=0,radiusBfs=0,independentNodes=0;
function al(a,u){neighborhoods++;const b=a[u],k=b.length;if(k<2)return k;const M=Array.from({length:k},(_,i)=>b.reduce((v,x,j)=>a[b[i]].includes(x)?v|(1n<<BigInt(j)):v,0n));if(M.every(x=>!x))return k;
 let ans=0;function f(i,s,c){neighborhoodMasks++;if(c+k-i<=ans)return;if(i===k){ans=c;return;}if(!(M[i]&s))f(i+1,s|(1n<<BigInt(i)),c+1);f(i+1,s,c);}f(0,0n,0);return ans;}
function enough(a,k){function rec(v,used){independentNodes++;if(used.length>=k)return true;for(const w of a[v])if(!used.includes(w)&&used.slice(0,-1).every(u=>!a[u].includes(w))&&rec(w,used.concat(w)))return true;return false;}return a.some((_,v)=>rec(v,[v]));}
function checkPath(a,s){if(new Set(s).size!==s.length)throw Error("repeat");for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++)if(a[s[i]].includes(s[j])!== (j===i+1))return false;return true;}
const pop={small:{screen:0,connected:0,forest:0,strictlyOutside:0,covered:0,coveredOutside:0,exact:0,improvedRadius:0,controlOutside:0,c4free:0,c4freeCovered:0,c4freeCoveredOutside:0},large:{screen:0,connected:0,forest:0,strictlyOutside:0,covered:0,coveredOutside:0,exact:0,improvedRadius:0,controlOutside:0,c4free:0,c4freeCovered:0,c4freeCoveredOutside:0}};
function run(a,mode){const z=pop[mode];z.screen++;const n=a.length;if(bfs(a,0).all!==n)return;z.connected++;const ft=forestTree(a);if(!ft)return;z.forest++;if(ft.high)z.strictlyOutside++;
 let isC4free=true;
 for(let u=0;isC4free&&u<n;u++)for(let v=u+1;isC4free&&v<n;v++){let common=0;for(const x of a[u])if(a[v].includes(x)&&++common===2){isC4free=false;break;}}
 if(isC4free)z.c4free++;
 let r=n;for(let u=0;u<n;u++){radiusBfs++;r=Math.min(r,bfs(a,u).e);}
 const S=a.reduce((s,_,u)=>s+al(a,u),0), k=r+Math.ceil(S/n);
 if(ft.M*2>=4*n)throw Error("mean degree");
 const formal=(2*r-2>=k);
 const x=bfs(ft.t,0).z,bt=bfs(ft.t,x),s=[];for(let v=bt.z;v>=0;v=bt.p[v])s.push(v);
 if(s.length<2*r)throw Error("tree diameter");
 const inner=s.slice(1,-1);if(!checkPath(a,inner))throw Error("inner chords");
 let chosen=inner;for(const p of [s,s.slice(1),s.slice(0,-1)])if(p.length>chosen.length&&checkPath(a,p))chosen=p;
 if(formal&&chosen.length<k)throw Error("formal coverage");
 if(chosen.length>=k){z.covered++;if(ft.high)z.coveredOutside++;if(isC4free){z.c4freeCovered++;if(ft.high)z.c4freeCoveredOutside++;}if(!formal)z.improvedRadius++;if(n<=18){if(!enough(a,k))throw Error("DFS mismatch");z.exact++;}}
 else if(mode==="small"&&enough(a,k))z.controlOutside++;
}
for(let n=2;n<=6;n++){const pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);for(let mask=0;mask<(1<<pairs.length);mask++){const a=mk(n);for(let j=0;j<pairs.length;j++)if(mask&(1<<j))edge(a,...pairs[j]);run(a,"small");}}
const sampleT=Date.now();
for(let seed=0;seed<2500;seed++){
 const n=5+rng(18),a=mk(n), join=DS(n);let bare=0;
 const skeleton=mk(n),treePairs=[];
 for(let i=1;i<n;i++){const j=seed%4===0?i-1:rng(i);edge(skeleton,i,j);treePairs.push([i,j]);}
 for(let e=0;e<seed%17;e++){const u=rng(n),v=rng(n);if(u!==v&&!skeleton[u].includes(v))edge(skeleton,u,v);}
 for(let u=0;u<n;u++)for(const v of skeleton[u])if(u<v){
  const f=treePairs.some(([i,j])=>i===v&&j===u);
  let k=f&&rng(3)!==0?1:2+rng(7);
  if(k===1){bare++;if(!join(u,v))throw Error("unsplit forest");}
  let x=u;while(--k){const y=a.length;a.push([]);edge(a,x,y);x=y;}edge(a,x,v);
 }
 run(a,"large");
}
console.log(JSON.stringify({pop,neighborhoods,neighborhoodMasks,radiusBfs,independentNodes,totalMs:Date.now()-T,randomMs:Date.now()-sampleT}));

```
