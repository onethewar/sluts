# WOW II #133 on Steiner incidence graphs: induced paths from ordinary secants

Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-07T12:33:57.363Z UTC (not notarized).

## Exact target and scope

In the [official Written on the Wall II catalogue, #133](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=77), the target is path(G) ≥ rad(G)+λ_avg(G)χ_C4(G). Here path counts vertices on a largest induced path; λ(v) is the independence number of the open neighborhood; χ_C4 is 1 when there is no 4-cycle, even non-induced. We establish the stated inequality, without rounding or altering the invariants, on incidence graphs of all finite 2-(v,k,1) designs with k≥2 (including the one-block case). We also give a path certificate for variable block sizes. No claim on arbitrary graphs, priority, or external acceptance. Standard incidence-graph conventions are as in [Goldberg, Rajendraprasad and Mathew, Domination number of incidence graphs of block designs](https://www.sciencedirect.com/science/article/abs/pii/S0096300319305922).

## Ordinary-secant certificate

Let a finite pairwise balanced design consist of points and blocks of size at least two, with every pair of distinct points on exactly one block. Its incidence graph is bipartite and C4-free. Therefore λ(v)=degree(v) at every vertex, and if there are v points, b blocks and I incidences, λ_avg=2I/(v+b). Every point has distance at most two to every other point and at most three to every block (choose a point in the block); hence rad≤3.

For any point subset S, join two points in an auxiliary graph if their unique common block contains exactly those two points of S. Every spanning path in this ordinary-secant graph lifts to an induced path of order 2|S|−1 in the incidence graph. Indeed, interleave the common blocks of consecutive points. The chosen blocks are all distinct (otherwise a block with exactly two points of S would have to be used twice for the same unordered pair), and the selected vertices have precisely the specified edge incidences. Conversely, every induced path in the incidence graph having points at both ends gives such a spanning path on its set of points. A maximal path with one or two block endpoints can be shortened by at most two vertices to fit this form, except for a singleton block vertex, which is immaterial for a connected graph with an edge.

For two distinct blocks A,B, set m=min(|A∖B|,|B∖A|). If m≥1, take m points on each side, all outside the overlap. Any block containing a cross pair is different from A and B and cannot contain two points of the chosen part of either side, by pair uniqueness. Thus the secant graph contains K_(m,m), whose alternation gives path(G)≥4m−1. This implies #133 for any such variable-block design satisfying 4m−1≥3+2I/(v+b). It only needs one qualifying pair. It does not assert a counterexample when no pair qualifies.

## All uniform Steiner designs

Write r for the number of blocks through a point. Every block has k points, so λ_avg=2kb/(v+b)<2k. A single block gives a star: path=3, rad=1, and λ_avg<2.

* k≥4 and at least two blocks: any two share at most one point, so m≥k−1, and 4m−1≥4k−5≥2k+3. This proves the desired bound.
* k=3 with two disjoint blocks: m=3 gives an induced path of order 11, whereas rad+λ_avg<9. If all pairs of blocks intersect and r>1, count the blocks meeting a fixed block: b=1+k(r−1). Also vr=bk and v−1=r(k−1), by incidence and point-pair counting. Substitution gives (k−1)(r−1)(r−k)=0, hence r=k=3. The incidence graph is cubic, so rad+λ_avg≤6, while any two blocks give m=2 and a path of order seven.
* k=2: every pair is its own block. The incidence graph is a once-subdivided complete graph, and ordering all v points gives an induced path with 2v−1 vertices. For v≥4 this is at least seven, larger than rad+λ_avg<7. For v=3 the graph is C6, with path=5, radius=3 and λ_avg=2. For v=2 use the one-block case.

As a stronger quantitative illustration, any projective plane of order q (not just a field construction) has k=q+1, r=q+1, and every two lines meet in one point. Its incidence graph therefore has an induced path of order at least 4q−1; #133 asks for at most q+4. In an affine plane of order q, two parallel lines likewise yield 4q−1. No exact global maximum is claimed.

## Exact replay and remaining work

The certificate avoids searching all vertex subsets or replacing the original target with a finite check. Replay independently used direct membership for inducedness and unique-pair tables for construction. It checked 59 explicitly generated systems (43 uniform, 16 selectively refined designs), 323,227 point-pair uniqueness and coverage obligations, 8,521 path witnesses, 4,617,898 inducedness pair checks, and 37 exact graph-radius replays. All 43/43 uniform graphs and 12/12 refined graphs with a qualifying pair had constructive passing witnesses. Four refined graphs with only one surviving nontrivial block are retained as bypass controls for the two-large-block implementation, not counterexamples. Elapsed V8 time 40.850 s; no comparative solver runtime claim. Reproduce with the following dependency-free JavaScript. The general #133 obligation remains: obtain sufficiently large induced paths outside these incidence classes, especially high-radius C4-free graphs or graphs with triangles. No prize eligibility claim.

```js
function replaySteiner(){
const qadd=(a,b,p)=>((a+b)%p+p)%p;
function affine(p){const e=[];for(let m=0;m<p;m++)for(let b=0;b<p;b++)e.push(Array.from({length:p},(_,x)=>x*p+qadd(m*x,b,p)));for(let x=0;x<p;x++)e.push(Array.from({length:p},(_,y)=>x*p+y));return{v:p*p,e};}
function projective(p){const z=affine(p);z.e.forEach((u,i)=>u.push(z.v+Math.floor(i/p)));z.e.push(Array.from({length:p+1},(_,i)=>z.v+i));z.v+=p+1;return z;}
function binaryST(d){const v=(1<<d)-1,e=[];for(let a=1;a<=v;a++)for(let b=a+1;b<=v;b++){const c=a^b;if(c>b)e.push([a-1,b-1,c-1]);}return{v,e};}
function complete(v){let e=[];for(let i=0;i<v;i++)for(let j=i+1;j<v;j++)e.push([i,j]);return{v,e};}
function refine({v,e},k){let f=e.slice(0,k);for(const B of e.slice(k))for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)f.push([B[i],B[j]]);return{v,e:f};}
let R={systems:0,uniform:0,mixed:0,pairs:0,routeEdges:0,selectedPairs:0,paths:0,fullBFS:0,failScopes:0,smallStars:0},rows=[];
function check(name,z){
const {v,e}=z,tab=Array.from({length:v},()=>new Int32Array(v).fill(-1)),nb=Array.from({length:v+e.length},()=>[]);
e.forEach((B,b)=>{for(const x of B){nb[x].push(v+b);nb[v+b].push(x);}for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){
 let x=B[i],y=B[j];if(tab[x][y]>=0)throw Error("repeated pair");tab[x][y]=tab[y][x]=b;
}});
for(let i=0;i<v;i++)for(let j=i+1;j<v;j++){if(tab[i][j]<0)throw Error("missing pair");R.pairs++;}
const ecc=(s)=>{const Q=[s],d=new Int16Array(nb.length).fill(-1);d[s]=0;let j=0;while(j<Q.length){const u=Q[j++];for(const w of nb[u])if(d[w]<0){d[w]=d[u]+1;Q.push(w);}}if(Q.length!==nb.length)throw Error("connected");return d[Q.at(-1)];};
let radius=e.length===1?1:3;if(nb.length<=260){radius=Math.min(...nb.map((_,i)=>ecc(i)));R.fullBFS++;}else if(ecc(0)>3)throw Error("radius upper");
let deg=nb.reduce((m,x)=>m+x.length,0), k=e[0].length, unif=e.every(B=>B.length===k);R.systems++;R[unif?"uniform":"mixed"]++;
function verify(S,decide){
 if(new Set(S).size!==S.length)throw Error("repeat");
 for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){
   const x=S[i],y=S[j],xP=x<v,yP=y<v, adjacent=(xP!==yP)&&e[(xP?y:x)-v].includes(xP?x:y);
   if(adjacent!==(j===i+1))throw Error("inducedness");R.selectedPairs++;
 }
 if(decide&&S.length*nb.length<radius*nb.length+deg)throw Error("target");
 R.routeEdges+=S.length-1;R.paths++;
}
if(e.length===1){verify([e[0][0],v,e[0][1]],true);R.smallStars++;rows.push([name,"star"]);return;}
if(unif&&k===2){let S=[0];for(let i=1;i<v;i++)S.push(v+tab[i-1][i],i);verify(S,true);rows.push([name,S.length]);return;}
let best=null, nChecked=0;
for(let i=0;i<e.length;i++)for(let j=i+1;j<e.length;j++){
 const A=e[i].filter(x=>!e[j].includes(x)), B=e[j].filter(x=>!e[i].includes(x)), m=Math.min(A.length,B.length);if(m<2||e[i].length===2||e[j].length===2)continue;
 if(m>(best?.m??0))best={A,B,m};
 if(nChecked>=256&&(i*31+j*19)%991!==0)continue;
 const S=[A[0]];for(let l=0;l<m;l++){S.push(v+tab[A[l]][B[l]],B[l]);if(l+1<m)S.push(v+tab[B[l]][A[l+1]],A[l+1]);}
 if(S.length!==4*m-1)throw Error("length");verify(S,false);nChecked++;
}
if(best){const {A,B,m}=best,S=[A[0]];for(let l=0;l<m;l++){S.push(v+tab[A[l]][B[l]],B[l]);if(l+1<m)S.push(v+tab[B[l]][A[l+1]],A[l+1]);}
 const passes=unif||S.length*nb.length>=radius*nb.length+deg;verify(S,passes);rows.push([name,S.length,nChecked,passes]);
}else {R.failScopes++;rows.push([name,"no qualifying block pair"]);if(unif)throw Error("uniform gap");}
}
for(const p of [2,3,5,7,11,13,17,19]){check("AG "+p,affine(p));check("PG "+p,projective(p));}
for(let d=3;d<=7;d++)check("binary ST "+d,binaryST(d));
for(const v of [2,3,4,5,8,14,23])check("pair design "+v,complete(v));
for(let k=2;k<=16;k++){check("star "+k,{v:k,e:[Array.from({length:k},(_,i)=>i)]});}
for(const p of [3,5,7,11])for(const k of [0,1,2,3,6]){if(k===0)continue;check("refined "+p+"/"+k,refine(affine(p),k));}
return {R,rows};
}
console.log(replaySteiner());
```
