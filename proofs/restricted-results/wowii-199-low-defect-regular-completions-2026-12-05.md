# Regular completions that project Hamiltonian paths back to the original graph

Founding research direction: BUGZ. AI-assisted derivation and internal audit: ChatGPT. Recorded 2026-12-05T17:01:31.838Z UTC (not independently notarized).

**Theorem.** Let G be a 2-connected graph on n vertices with degrees in {d−1,d}, where d≥3. Let r be the number of vertices of degree d−1. G has a Hamiltonian path in each of these cases:

1. **One added edge:** r=2, the two deficient vertices are nonadjacent, and n≤3d.
2. **One added vertex:** r=d and n≤3d−1.
3. **Two adjacent added vertices:** r=2d−2 and n≤3d−3.

No triangle-free assumption is needed for these criteria. The auxiliary graph may have triangles; only original edges are used in the returned path.

## Proof

Use [Jackson's regular-graph theorem](https://doi.org/10.1016/0095-8956(80)90042-8): a 2-connected d-regular graph of order at most 3d has a Hamiltonian cycle. The third case uses [Li's edge-Hamiltonian refinement](https://doi.org/10.1016/0012-365X(90)90042-G): if the order is at most 3d−1, a designated edge lies on a Hamiltonian cycle whenever deleting its two endpoints leaves a connected graph.

**Case 1.** Join the two deficient vertices by one edge. The graph is now d-regular, still 2-connected, and of order at most 3d. If the auxiliary spanning cycle uses the added edge, delete that edge to obtain a spanning path using only original edges. Otherwise delete any edge of the original spanning cycle.

**Case 2.** Add one vertex adjacent precisely to the d deficient vertices. Every original vertex now has degree d and the added vertex also has degree d. The graph is 2-connected: deleting the new vertex leaves G; deleting any original vertex leaves the original remainder connected and at least one neighbor of the new vertex. The order is n+1≤3d. Delete the new vertex from the auxiliary Hamiltonian cycle.

**Case 3.** Split the 2d−2 deficient vertices into two disjoint sets of d−1 each. Add adjacent vertices x and y. Connect x precisely to the first set and y precisely to the second, besides the edge xy. The result is d-regular. Deleting either added vertex leaves the other joined to G. Deleting any original vertex leaves G minus that vertex connected and at least one original neighbor of each new vertex because d−1≥2. Thus the result is 2-connected. Its order is n+2≤3d−1, and deleting x and y leaves G connected. Li's theorem gives a Hamiltonian cycle **using xy**. In this cycle the two added vertices are consecutive, so deleting both leaves one spanning path of G. An arbitrary auxiliary Hamiltonian cycle need not suffice; the specified edge is essential to this transfer.

## Consequences for WOW II 199

[The original conjecture](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) assumes that a connected graph has largest induced-tree order t≤κ+2, and asks for a Hamiltonian path. In a triangle-free graph, the induced star at a maximum-degree vertex gives Δ+1≤t≤κ+2≤δ+2. If the graph is not regular, this forces Δ=δ+1 and κ=δ. For δ≥2 the graph is then 2-connected; apply the three criteria with d=δ+1 and r counting the minimum-degree vertices. They cover these prescribed near-regular profiles at n=3δ, and cases 1 and 2 also reach n=3δ+3 and n=3δ+2, respectively. They do not cover arbitrary values of r.

For comparison, the regular boundary is covered by established work: [Cranston and O's connected regular path theorem](https://www.sciencedirect.com/science/article/abs/pii/S0020019013002214) gives a spanning path in a connected δ-regular graph of order at most 3δ+3 (the case δ=2 is immediate because it is a cycle).

## Controls, credit and limits

Independent exact controls used two routes: subset DP on the original graph and an explicit auxiliary cycle found under the required edge condition, followed by a projection check against the original adjacency. They agreed on 173/173 generated triangle-free instances: 82, 19, 72 for cases 1–3 respectively, including 99 instances with n≥3δ. Local test runtime 2636 ms. The tests are on input degree profiles; they do not assert that every tested graph satisfies the separate induced-tree premise. The proofs above, not finite controls, establish the general completion criteria.

Jackson, Li, and Cranston–O are prior art. The three completion-and-removal rules are the BUGZ-directed transfer in this note; novelty and external verification are not certified. The full WOW II conjecture and arbitrary near-regular boundary profiles remain open here. No prize claim.

Reproduce the bounded controls with a JavaScript runtime, no dependencies:

```js
function audit() {
 const start=Date.now(),records=[];
 function reg(d,p){const A=Array(2*p).fill(0);for(let i=0;i<p;i++)for(let h=0;h<d;h++){const j=p+(i+h)%p;A[i]|=1<<j;A[j]|=1<<i;}return A;}
 const sub=(A,ids)=>ids.map(x=>ids.reduce((u,y,j)=>u+((A[x]>>y&1)<<j),0));
 function conn(A,s){let B=s&-s,R=B;while(B){const b=B&-B;B^=b;const add=A[31-Math.clz32(b)]&s&~R;R|=add;B|=add;}return s===R;}
 const connected2=A=>A.every((_,i)=>conn(A,((1<<A.length)-1)^(1<<i)));
 function anyPath(A){const n=A.length,F=(1<<n)-1,P=new Uint32Array(F+1);for(let i=0;i<n;i++)P[1<<i]=1<<i;
 for(let s=1;s<=F;s++)for(let y=P[s];y;y&=y-1){const x=31-Math.clz32(y&-y);for(let a=A[x]&~s;a;a&=a-1){const b=a&-a;P[s|b]|=b;}}return !!P[F];}
 function cycle(A,first,mustLast=-1){const F=(1<<A.length)-1,tab=new Set();
 function rec(path,seen){const at=path.at(-1);if(seen===F)return (A[at]>>first&1)&&(mustLast<0||at===mustLast)?path:null;
 const key=seen*A.length+at;if(tab.has(key))return null;tab.add(key);
 for(let q=A[at]&~seen;q;q&=q-1){const bit=q&-q,j=31-Math.clz32(bit);if(j===mustLast&&(seen|bit)!==F)continue;const p=rec([...path,j],seen|bit);if(p)return p;}return null;}
 return rec([first],1<<first);}
 const pop=x=>{let n=0;for(let y=x;y;y&=y-1)n++;return n;};
 function trial(d,p,mode,h=0,base=null,anchor=p+h){
  const A=base??reg(d,p),drop=mode===1?[0]:mode===2?[0,anchor]:[],ids=A.map((_,i)=>i).filter(i=>!drop.includes(i));
  const G=sub(A,ids);
  if(mode===0){G[0]^=1<<anchor;G[anchor]^=1;}
  if(!connected2(G))return;
  const expect=mode===0?2:mode===1?d:2*d-2,def=G.map(pop).filter(x=>x===d-1).length;
  if(def!==expect||G.some(x=>pop(x)<d-1||pop(x)>d)||!anyPath(G))throw Error("direct");
  const C=cycle(A,0,mode===1?-1:anchor);if(!C)throw Error("regular witness");
  const project=mode===0?C:C.filter(x=>!drop.includes(x));
  if(project.length!==G.length||project.some((x,i)=>i&&!(G[ids.indexOf(x)]>>ids.indexOf(project[i-1])&1)))throw Error("projection");
  records.push({d,p,mode,h,n:G.length,family:base?'andrasfai':'bipartite',atOrBelowBoundary:G.length>=3*(d-1)});
 }
 for(let d=3;d<=6;d++)for(let p=d;p<=Math.floor(3*d/2);p++){
  trial(d,p,1);for(let h=0;h<d;h++){trial(d,p,0,h);if(2*p<=3*d-1)trial(d,p,2,h);}
 }
 for(const [k,m] of [[2,1],[2,2],[2,3],[3,1],[3,2],[4,1],[5,1],[6,1]]){
  const N=(3*k-1)*m,d=k*m;if(d<3||N>18)continue;
  const A=Array(N).fill(0),n=3*k-1;for(let i=0;i<N;i++)for(let j=0;j<N;j++){const p=Math.abs((i/m|0)-(j/m|0));if(k<=p&&p<2*k)A[i]|=1<<j;}
  trial(d,0,1,0,A);for(let b=k;b<2*k;b++){trial(d,0,0,0,A,b*m);if(N<=3*d-1)trial(d,0,2,0,A,b*m);}
 }
 return {total:records.length,atOrBelowBoundary:records.filter(r=>r.atOrBelowBoundary).length,byMode:[0,1,2].map(i=>records.filter(r=>r.mode===i).length),records,ms:Date.now()-start};
}
console.log(audit());
```
