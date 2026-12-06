# WOW II #199: all split graphs at connectivity two

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T17:30:23.530Z UTC (not notarized).

**Theorem.** If G is a connected split graph with vertex connectivity k≤2 and largest induced tree of order at most k+2, then G has a Hamiltonian path. There is no bound on its independent-set order. Together with the [connectivity-three and higher split results](https://github.com/onethewar/sluts/blob/9553b309f57b54a0f4efe62f9a06644e5da91c26/proofs/restricted-results/wowii-199-split-seven-connectivity-three-2026-12-06.md), this proves the split |J|≤k+4 boundary at **every** positive connectivity, and drops the cardinality condition entirely at k≤2. This does not resolve [DeLaViña's original #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) on general graphs.

## Incidence constraints

Write C for clique rows and J for independent columns. Every column has degree at least k. A row has at most k+1 entries; the symmetric difference of any two distinct rows has at most k entries. These follow from the induced star centered at one clique row, and the induced double-star whose leaves are the exclusive neighbors of two adjacent clique rows. Empty rows are allowed subject to the same bounds. The edgeless one-vertex case is immediate.

## Connectivity two

If |J|≤4 use the previously proved [split small-side theorem](https://github.com/onethewar/sluts/blob/65cfb2692221f9393770df609a45cdc29812cf9f/proofs/restricted-results/wowii-199-split-closure-clique-separators-2026-12-06.md), which covers |J|≤k+2. Write s=|J|≥5 for the new argument.

1. **Some row has three entries.** Any singleton row lies inside every triple, any two-entry row is contained in every triple, and every pair of triples intersects in at least two entries: apply the distance bound of two to their sizes. Therefore every independent column occurs in a triple. For a pairwise 2-intersecting family of triples whose union has at least five elements, all triples have a common pair. Indeed take two distinct triples {a,b,c}, {a,b,d}. A triple missing their common pair would have to be {a,c,d} or {b,c,d}. Any triple using a fifth element must include a,b in order to meet the first two in two elements, and then meets the exceptional triple in at most one. Hence the common-pair classification holds. With common pair P={x,y}, the entire incidence is of the following form: rows contained in P, or rows P∪{z} with z outside P. For every z outside P choose two distinct neighbors. These row choices are private to that z since a row contains at most one outside column. They form disjoint paths row–z–row. There are at least three such paths; chain them through clique edges and insert x and y on different linking edges, whose endpoints all see both hubs. Append any remaining clique rows at a row endpoint.
2. **There are pairs but no triples.** Any two pairs intersect, and a singleton lies in every pair, by the distance bound. Thus the union of pair rows is all J. A pairwise intersecting family of pairs either is supported on at most three elements or has one common element: from {a,b},{a,c}, if there is a pair missing a it must be {b,c}, ruled out by any pair using a fourth element. Therefore all pairs here share a common x. Every outside column has two private rows of the form {x,z}. Chain their paths as above and insert x on one link.
3. **Only singleton or empty rows.** Each column has two private rows immediately. Chain their paths.

The construction in all three strata is already in the original graph. For s≥5 it gives the canonical form of the entire original cross incidence, not merely a terminal structure.

## Connectivity one

Rows have size at most two and distance at most one. If a row contains a pair, every other row is nonempty and contained in the same pair. Thus s=2. If that pair row is the sole clique vertex, it is the center of the required length-two path; otherwise take another row, let z be a column it sees, and use the other column, the pair row, z, the second row, and the remaining clique rows in order. If there is no pair, all nonempty rows are the same singleton since distinct singleton rows would have distance two. Then s≤1 and the path is immediate. This argument is specific to split graphs and does not claim priority on broader low-tree-number results.

## Audit and replay

The direct constructor or the small-side exact witness finder returned valid paths for 5,839/5,839 labeled fixtures out of 15,960 screened, through 100 independent vertices and 297 clique rows. This includes 529 common-pair, 494 common-hub, 480 singleton/empty, 120 connectivity-one conditions, and 4,216 small-side graphs (the latter solved by memoized DFS for reproduction rather than by the general theorem). Six separate selected controls cross-checked the direct constructor with memoized endpoint DFS. 329,917 path edges verified, 1,552 hub insertions and 42,502 total DFS attempts. Main replay: 7504 ms. The independent exhaustive support audit examined 79,571 nonempty compatible row-support families on five through nine columns, of which 1,030 cover all columns. It confirmed canonical common-pair, common-hub and singleton forms on 880, 140 and 10 covering families respectively, in 48 ms. Literal graph audit: four fixtures, 12,563 induced subsets of size k+3 and 47 nonempty deletions of fewer than k vertices, plus the original connectivity check; 64 ms. These controls are not evidence on nonsplit cases. No paid compute.

```js
const t=Date.now(),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
let seed=172264,checked=0,small=0,edges=0,dpNodes=0,samples=0,raw=0,brute=0,largeMax=0,mxRows=0,k2Bundles=0,randomQualified=0;
const strata={};
function rand(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
function perm(n){const A=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){const j=rand(i+1);[A[i],A[j]]=[A[j],A[i]];}return A;}
function adj(A,m,x,y){if(x===y)return false;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return A[x].includes(y-m);}
function exact(A,s){const m=A.length,n=m+s,V=Array.from({length:n},(_,i)=>i),F=(1n<<BigInt(n))-1n,K=V.map(i=>1n<<BigInt(i)),N=V.map(i=>V.filter(j=>adj(A,m,i,j))),memo=V.map(()=>new Set());function search(i,L){if(!L)return [i];if(memo[i].has(L))return null;const opts=N[i].filter(j=>L&K[j]).sort((x,y)=>N[x].length-N[y].length);for(const j of opts){dpNodes++;const P=search(j,L^K[j]);if(P)return [i,...P];}memo[i].add(L);return null;}for(const i of V){const P=search(i,F^K[i]);if(P)return P;}return null;}
function validate(A,s,P){const m=A.length; if(!P||P.length!==m+s||new Set(P).size!==m+s||P.some(x=>!Number.isInteger(x)||x<0||x>=m+s))throw Error("path coverage");for(let i=1;i<P.length;i++){edges++;if(!adj(A,m,P[i-1],P[i]))throw Error("path edge");}}
function solve(A,s,k){
 const m=A.length,C=Array.from({length:m},(_,i)=>i),options=Array.from({length:s},(_,j)=>C.filter(i=>A[i].includes(j)));
 let P=[],kind="";
 if(k===1){
  kind="cut1";
  if(s===0)P=C;
  else if(s===1){const b=options[0][0];P=[m,b,...C.filter(i=>i!==b)];}
  else if(s===2){
   const b=A.findIndex(x=>x.length===2),d=C.find(i=>i!==b);if(b<0)throw Error("two-column row");
   if(d===undefined)P=[m,b,m+1];else{const j=A[d][0];P=[m+1-j,b,m+j,d,...C.filter(i=>i!==b&&i!==d)];}
  }else throw Error("excess at cut1");
 }else if(s<=4){kind="small";P=exact(A,s);small++;}
 else{
  const tri=A.filter(r=>r.length===3),pair=A.filter(r=>r.length===2),F=Array.from({length:s},(_,j)=>j),L=tri.length?tri:pair,H=L.length?F.filter(j=>L.every(row=>row.includes(j))):[];
  if(tri.length&&H.length!==2||!tri.length&&pair.length&&H.length!==1)throw Error("hub classification");
  kind=tri.length?"common-pair":pair.length?"common-hub":"singletons";
  const blocks=F.filter(j=>!H.includes(j)).map(j=>[...options[j].slice(0,1),m+j,...options[j].slice(1,2)]);
  if(blocks.some(p=>p.length!==3)||new Set(blocks.flat()).size!==3*blocks.length)throw Error("private paths");
  for(let i=0;i<blocks.length;i++){if(i&&i<=H.length){const z=m+H[i-1];if(!adj(A,m,P.at(-1),z)||!adj(A,m,z,blocks[i][0]))throw Error("hub bridge");P.push(z);k2Bundles++;}P.push(...blocks[i]);}
  P.push(...C.filter(i=>!new Set(P).has(i)));
 }
 validate(A,s,P);strata[kind]=(strata[kind]||0)+1;return P;
}
function test(A,s,k,ctrl=false){
 raw++;const d=Array(s).fill(0);for(const a of A)for(const i of a)d[i]++;
 const ok=(s===0||Math.min(...d)>=k)&&A.every(r=>r.length<=k+1)&&A.every((r,i)=>A.slice(i+1).every(v=>r.length+v.length-2*r.filter(j=>v.includes(j)).length<=k));
 if(!ok)return false;
 solve(A,s,k);checked++;largeMax=Math.max(largeMax,s);mxRows=Math.max(mxRows,A.length);
 if(ctrl){validate(A,s,exact(A,s));samples++;}return true;
}
function design(kind,s,r){
 let A=[];if(kind==="common-pair"||kind==="common-hub"||kind==="singletons"){
  const h=kind==="common-pair"?2:kind==="common-hub"?1:0,H=Array.from({length:h},(_,j)=>j);
  for(let j=h;j<s;j++)for(let k=0;k<2+rand(3);k++)A.push(H.concat(j));
  for(let j=0;j<r%3;j++)A.push(H.slice(0,Math.max(0,h-1+j%2)));
 }else if(kind==="cut1"){
  if(s===0)A=[[],[],[]];if(s===1)A=[[0],[],[0]];if(s===2)A=[[0,1],[r%2],[0,1]];
 }
 const P=perm(s);return perm(A.length).map(i=>A[i].map(j=>P[j]));
}
for(let s=5;s<=100;s++)for(const mode of ["common-pair","common-hub","singletons"])for(let r=0;r<5;r++){const A=design(mode,s,r);if(!test(A,s,2,s===5&&r===0))throw Error(mode);}
for(let s=0;s<3;s++)for(let r=0;r<40;r++)if(!test(design("cut1",s,r),s,1,r===0))throw Error("cut1");
for(let s=1;s<=8;s++){
 const opts=Array.from({length:1<<s},(_,m)=>m).filter(m=>pop(m)<=3);
 for(let r=0;r<1800;r++){let pool=opts.slice(),A=[];for(let j=0,m=3+rand(10);j<m;j++){const x=pool[rand(pool.length)];A.push(Array.from({length:s},(_,i)=>i).filter(i=>x>>i&1));pool=pool.filter(y=>pop(x^y)<=2);}if(test(A,s,2))randomQualified++;}
}
console.log(JSON.stringify({checked,raw,small,edges,dpNodes,samples,largeMax,mxRows,strata,k2Bundles,randomQualified,ms:Date.now()-t}));
```

Independent row-support audit:

```js
const t=Date.now(),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};let families=0,covered=0,pairCase=0,hubCase=0,singleCase=0;
for(let s=5;s<=9;s++){
 const F=(1<<s)-1,A=Array.from({length:F+1},(_,x)=>x).filter(x=>pop(x)<=3);
 function go(P,V,U){
 if(P.length){families++;if(U===F){covered++;const T=P.filter(v=>pop(v)===3),Q=P.filter(v=>pop(v)===2),R=T.length?T:Q,H=R.length?R.reduce((a,b)=>a&b,F):0;
 if(pop(H)!==(T.length?2:Q.length?1:0)||P.some(r=>pop(r&~H)>1)||P.some(r=>(r&~H)&&((r&H)!==H)))throw Error("noncanonical role");
 if(T.length)pairCase++;else if(Q.length)hubCase++;else singleCase++;
 }}
 for(let i=0;i<V.length;i++){const x=V[i];go([...P,x],V.slice(i+1).filter(y=>pop(x^y)<=2),U|x);}
 }
 go([],A,0);
}
console.log(JSON.stringify({families,covered,pairCase,hubCase,singleCase,ms:Date.now()-t}));
```

Literal tree/cut audit (reuse replay helper functions, replacing the test loops with this code):

```js
let trees=0,cuts=0,connControls=0;for(const mode of ["common-pair","common-hub","singletons","cut1"]){
const A=design(mode,mode==="cut1"?2:5,0),m=A.length,n=m+(mode==="cut1"?2:5),k=mode==="cut1"?1:2,F=(1<<n)-1,T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,m,i,j)?1<<j:0).reduce((x,y)=>x|y,0));
function conn(M){let R=M&(M-1),f=M^R;while(f){const x=f&-f;f^=x;const b=T[31-Math.clz32(x)]&R;R^=b;f|=b;}return !R;}
for(let S=1;S<=F;S++){const v=pop(S);if(v===k+3){trees++;let e=0;for(let q=S;q;q&=q-1)e+=pop(T[31-Math.clz32(q&-q)]&S);if(e===2*(v-1)&&conn(S))throw Error("large induced tree");}if(v<k){cuts++;if(!conn(F^S))throw Error("small cut");}}
if(!conn(F))throw Error("disconnected");connControls++;
}
console.log(JSON.stringify({trees,cuts,connControls,ms:Date.now()-t}));
```

Fresh materialized-family replay: all 704 covering support families on five through eight columns were realized with two multiplicity patterns. All 1,408/1,408 returned valid paths, 20,272 original rows and 28,536 original path edges checked in 158 ms. Reuse the main replay helper functions, replacing its test loops with the following:

```js
let fam=0,cases=0,oread=0;for(let s=5;s<=8;s++){
const full=(1<<s)-1,mask=Array.from({length:full+1},(_,i)=>i).filter(i=>pop(i)<=3);
function go(P,L,U){if(U===full){fam++;const tuples=P.map(x=>Array.from({length:s},(_,i)=>i).filter(i=>x>>i&1));
 for(let a=0;a<2;a++){const A=tuples.flatMap((x,i)=>a===0?[x,x]:i%2?[x,x,x]:[x,x]);if(!test(A,s,2))throw Error("materialized family lost eligibility");cases++;oread+=A.length;}
}
for(let i=0;i<L.length;i++){const x=L[i];go([...P,x],L.slice(i+1).filter(y=>pop(x^y)<=2),U|x);}}
go([],mask,0);}
console.log(JSON.stringify({fam,cases,oread,edges,ms:Date.now()-t}));
```

Residual: arbitrary independent-side size at k≥3, and nonsplit #199. No external certification, submission or prize claim.
