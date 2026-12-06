# WOW II correspondence: total domination on trees (#241, #342, #365)
Founding research direction: BUGZ
AI-assisted derivation and replay: ChatGPT
Recorded 2026-12-06T18:06:21.216Z UTC (not notarized)
Status: exact catalogue correspondence checked; independent computational controls, not external refereeing or Lean certification. 

1. #241 — verified proof on the defined domain; explicit singleton-centre convention.
Catalogue: https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=140
Live text: https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/

Let S be the degree-two vertices and let c be the number of components of T[N[S]]. In a tree with at least two vertices, each such component contains a vertex of S whose two neighbors are in the same component. Thus any total dominating set D must meet each component. If c>0 and |D|=c, all selected vertices lie in T[N[S]], one per component, so none has a selected neighbor. With c=0 any total dominating set still has at least two vertices. Therefore gamma_t >= max(2,c+1).

The catalogue's dist_avg(C) is the average of nonzero distances BETWEEN centre vertices, not the average FROM centres to all vertices. A tree with two centres has adjacent centres, so this average is 1 and the stronger inequality proves the exact catalogue target. On a unicentred tree the average is empty; if assigned 0, the target also holds. The occupancy inequality itself does not need this convention. A one-vertex tree has no total dominating set under the ordinary finite definition. The four-vertex path is sharp for the bicentred case.

2. #342 — attributed deduction from a published theorem, not a new proof of that theorem.
Catalogue: https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html
Source theorem: https://math1um.github.io/Research/r08.pdf#page=3

Let q count isolated vertices of the subgraph induced by the support vertices, where a support vertex is adjacent to a leaf. Let A be the annihilation number. Set k=ceil(n/2). If sorted degree d_k<=2, the k smallest degrees sum to at most 2k-2<=n-1, because they include the two leaves. Otherwise the largest n-k degrees sum to at least 3(n-k)>=n-1, so again the k smallest sum to at most n-1 (the full sum is 2(n-1)). Thus A>=ceil(n/2). Theorem 4 of DeLaViña, Larson, Pepper and Waller gives gamma_t<=floor((n+q)/2). Consequently gamma_t<=A+floor(q/2), which implies the catalogue's weaker ceiling bound for all n>2.

3. #365 — verified stronger result; independent proof of the catalogue's original domain.
Catalogue: https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html

For every tree T of order at least three, let Q be the isolated support vertices, q=|Q|, and E the number of edges induced by degree-two vertices. Then E <= 3(gamma_t-q)-1. This gives a right-hand side q+(E+1)/3 for gamma_t, and hence the catalogue's q+E/3. Sharp example: the five-vertex path has q=2, gamma_t=3 and E=2.

Proof. The star is immediate: E=0, q=1, gamma_t=2. In a nonstar tree take a minimum total dominating set D without leaves. Such a set exists: a selected leaf with support s can be replaced by a nonleaf neighbor of s, since s is selected and itself forced by the leaf. If that nonleaf is already selected the leaf can be dropped. Every support belongs to D, so R=D minus Q has size gamma_t-q; R is nonempty because Q is independent.

The vertices of degree two induce a disjoint union of paths, including singletons. On a path P with at least two vertices, write t for the number of selected vertices from R, z for the number of those at path ends, b for the number of vertices of Q on the path, and e for the number of endpoint neighbors outside P belonging to D. Any Q vertex on P lies at an end, has an unselected leaf outside P and needs its path neighbor in D. Thus e<=2-b. Total domination inside P gives
    |P| <= 2t-z+b+e.
When t>=1, the path edges are therefore at most 3t-z. On a singleton define z=1 if it belongs to R and 0 otherwise; its zero edges satisfy the same bound. When t=0 and |P|>=2, b=0 (a Q endpoint would force a vertex of R inside P). The displayed bound forces |P|=2 and both exterior neighbors in D. Call such two-vertex paths residual.

Suppose there is a residual path. Contract each residual segment of the form D-outside / two unselected vertices / D-outside into one edge. For each distinct endpoint in Q, also include an edge to one selected neighbor in R. The contracted graph so obtained is a forest: before shortening paths it is a subgraph of T, and all residual interiors are disjoint and unselected. It contains at least one edge. Let r_o count vertices of R outside the degree-two vertices, and w count the distinct degree-two witnesses from R added to the forest. These witnesses are endpoints, or singleton paths, of their degree-two components. If z_tot is the sum of all z, then w<=z_tot. Counting edges of the forest against vertices and cancelling the Q endpoints shows that the number of residual paths is at most r_o+w-1. Add the local path bounds:
    E <= 3(|R|-r_o)-z_tot + r_o+w-1 <= 3|R|-1.

If there are no residual paths, the local bound already has at least one unit of slack when r_o>0 or z_tot>0. Otherwise every vertex of R is internal to a degree-two path, so no vertex of Q can occur outside the degree-two vertices: it would have no selected neighbor in R, and Q is independent. Consequently there are no exterior selected vertices, so e=0. With at least one edge, one nontrivial path has t>=1. Equality in |P|-1<=2t+b-1<=3t would require t=1,b=2 and |P|=4, but the two isolated support endpoints of a four-vertex path then force two distinct path neighbors from R. Thus there is strict slack. When E=0, nonemptiness of R directly gives the stated bound. This completes the proof.

4. Replay result.
All 280,392 labelled trees of orders 2 through 8 passed the applicable bounds; 143,289 had two centres. #342 and #365 each applied to 280,391 of these (orders 3 through 8). The separate 12-vertex fixture exercised the otherwise absent forest-charging branch with both residual endpoints isolated support vertices and their witnesses on other degree-two paths. Combined with this fixture: 10,245,517 candidate total-domination masks and 403,842 leafless-set local-accounting checks. Measured 16,403 ms in the first replay and 21,370 ms in a fresh replay; 280,393 cases including the fixture. Nothing here says #363 is proved; its original formula has a publicly reported 27-vertex counterexample: https://github.com/google-deepmind/formal-conjectures/issues/7360

## Replay
Save the JavaScript below as `replay.js` and run `node replay.js`. No packages required.

```js
const t=Date.now();const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};let count=0,bic=0,leafless=0,stars=0,masks=0,leaflessAudit=0,residual=0,none=0,eq241=0,eq365=0,eq342=0,three=0;
const by=[];
function test(A,n){const F=(1<<n)-1,deg=A.map(pop),V=Array.from({length:n},(_,i)=>i),N2=V.filter(i=>deg[i]===2),D2=N2.reduce((u,i)=>u|1<<i,0),L=V.filter(i=>deg[i]===1).reduce((s,i)=>s|1<<i,0),S=V.reduce((s,i)=>s|(A[i]&L?1<<i:0),0),Q=V.reduce((s,i)=>s|((S>>i&1)&&!(A[i]&S)?1<<i:0),0),q=pop(Q);
 function components(M){const C=[];while(M){let z=M&-M,u=z;M^=z;while(z){let b=z&-z,i=31-Math.clz32(b);z^=b;let a=A[i]&M;M^=a;z|=a;u|=a;}C.push(u);}return C;}
 const C=components(N2.reduce((s,i)=>s|A[i]|1<<i,0)).length;
 const paths=components(D2),E=N2.length-paths.length;
 let a=0,z=0;for(const d of deg.slice().sort((a,b)=>a-b)){if(z+d>n-1)break;z+=d;a++;}
 const ecc=V.map(i=>{let seen=1<<i,d=0,f=seen;while(seen!==F){let w=0;for(const j of V)if(f>>j&1)w|=A[j];f=w&~seen;seen|=f;d++;}return d;});
 const rad=Math.min(...ecc),cent=V.filter(i=>ecc[i]===rad);if(cent.length!==1&&cent.length!==2||cent.length===2&&!(A[cent[0]]>>cent[1]&1))throw Error("center");
 if(cent.length===2)bic++;
 let best=n+1,minChosen=0;
 for(let X=S;X<=F;X++){if((X&S)!==S)continue;masks++;if(!A.every(r=>r&X))continue;const sz=pop(X);if(sz<best){best=sz;minChosen=0;}if(sz===best&&!(X&L))minChosen=X;}
 if(best<Math.max(2,C+1)||best<C+(cent.length-1))throw Error("241");
 if(best===Math.max(2,C+1))eq241++;
 if(n>2){three++;if(best>a+Math.floor(q/2)||E>3*(best-q)-1)throw Error("342 or 365");
 if(best===a+Math.floor(q/2))eq342++;if(E===3*(best-q)-1)eq365++;
 if(!minChosen){if(!deg.includes(n-1))throw Error("leaf replacement");stars++;}
 else {leafless++;const R=minChosen&~Q;
 for(let X=S;X<=F;X++){if((X&S)!==S||(X&L)||!A.every(r=>r&X))continue;leaflessAudit++;const R=X&~Q;let z=0,local=0,rr=0,UZ=0,QX=0,K=0;
 for(const P of paths){
  const B=V.filter(i=>P>>i&1),tt=pop(P&R);
  let zz=B.filter(i=>(R>>i&1)&&pop(A[i]&P)<2).length;z+=zz;
  if(B.length===1){if(B.length-1>3*tt-zz)throw Error("singleton local");continue;}
  if(tt){if(B.length-1>3*tt-zz)throw Error("local slot");local+=B.length-1;continue;}
  if(B.length!==2||P&Q)throw Error("residual path");rr++;
  const W=B.reduce((s,i)=>s|(A[i]&~P),0);if((W&X)!==W)throw Error("residual external");QX|=W&Q;
 }
 const O=R&~D2;
 if(rr){for(const i of V)if(QX>>i&1){const q=A[i]&R;if(!q)throw Error("S0 witness");UZ|=(q&-q)&D2;}
 if(rr+1>pop(O)+pop(UZ)||pop(UZ)>z)throw Error("residual forest count");residual++;}
 else {if(local>3*pop(R)-1)throw Error("strict no residual");none++;}
 if(E!==local+rr)throw Error("partition");
 }}
 }count++;return best;}
function prufer(n,k){const A=Array(n).fill(0),C=Array(n-2),d=Array(n).fill(1);for(let i=0;i<C.length;i++){C[i]=k%n;k=Math.floor(k/n);d[C[i]]++;}
 for(const v of C){const u=d.indexOf(1);A[u]|=1<<v;A[v]|=1<<u;d[u]--;d[v]--;}
 const i=d.indexOf(1);d[i]=0;const j=d.indexOf(1);A[i]|=1<<j;A[j]|=1<<i;return A;}
for(let n=2;n<=8;n++){const s=count;for(let k=0;k<n**(n-2);k++)test(prufer(n,k),n);by.push([n,count-s]);}
function from(n,edges){const A=Array(n).fill(0);for(const [u,v] of edges){A[u]|=1<<v;A[v]|=1<<u;}return A;}
// Two isolated external support vertices joined through two unselected degree-two vertices.
// Their chosen witnesses both lie at endpoints of other degree-two paths.
const special=from(12,[[0,1],[1,2],[2,3],[0,4],[3,5],[0,6],[6,7],[7,8],[3,9],[9,10],[10,11]]);
const r0=residual;test(special,12);if(residual<=r0)throw Error("missing residual stress");
console.log(JSON.stringify({count,bic,three,leafless,stars,masks,leaflessAudit,residual,none,eq241,eq342,eq365,by,stressResidual:residual-r0,ms:Date.now()-t}));
```
