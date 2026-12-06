# WOW II #199: seven independent vertices at connectivity three in split graphs

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T17:03:04.800Z UTC (not notarized).

**Theorem.** Every finite simple 3-connected split graph with largest induced tree of order at most five and with a split partition of at most seven independent vertices has a Hamiltonian path. The [earlier split result](https://github.com/onethewar/sluts/blob/c60d2a9282a3ec79ad24c31a06407f31ee366768/proofs/restricted-results/wowii-199-split-extra-independent-vertex-2026-12-06.md) handles at most six vertices on the independent side, so here we consider seven. Together with the [higher-connectivity boundary](https://github.com/onethewar/sluts/blob/fba97ec92c2e9aeced869e1d06b432aaeade5250/proofs/restricted-results/wowii-199-split-eight-connectivity-four-2026-12-06.md), this gives k+4 for every k≥3. It is a restricted advance on [DeLaViña's WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), not a result about all graphs.

## Reduction by closure

Write the split incidence as m clique rows and seven independent columns. Original column degrees are at least three, original row sizes at most four, and any two original rows have symmetric difference at most three (by an induced star or double-star). Hence m≥6. Add each missing cross edge whose current row and column degrees sum to at least seven. Adding a universal apex makes this a [Bondy–Chvátal](https://doi.org/10.1016/0012-365X(76)90078-9) Hamiltonian cycle closure step: the endpoint degree sum in the augmented graph is at least m+8, its order. Thus a Hamiltonian path in the terminal graph gives one in the original. If every row is full, use six distinct rows between seven columns and insert extra clique rows along a clique segment.

Otherwise let u count terminal full rows, v_j count terminal nonfull neighbors of j, and H={j:v_j>0}. A terminal nonfull row omitting j has size at most 6−u−v_j and hence size at most three. Column j permits at most u+v_j−3 **original** omissions among full-side rows, by original degree at least three. Every full-side row originally omitted at least three columns. All comparisons below use original symmetric differences.

### Positive-full terminal, u≥3: impossible

If H is empty, comparison to a nonfull zero row bounds each original full-side row by three hits, insufficient for 21 original incidences with u≤6. This includes u=6, where every nonfull row has size zero. For u=5, nonfull rows are singleton or zero and all nonempty ones hit the same column, by the missing-cell inequality. Outside that column every original full-side row has at most three hits (compare to a nonfull row supported in H), so omission demand is at least 3·5, against capacity at most 2·6.

For u=4 and |H|≤2, the t≥5 untouched columns need at least 4(t−3)>t omissions by the same comparison, impossible. If |H|≥3, no nonfull row has size two, as it would need to contain H. Then v_j≤1 everywhere (a double hit would force all singletons to that column). Capacity is at most 14, with demand at least 12. Some column must be omitted twice since otherwise capacity is at most seven. Its singleton hit must have been original, because the two remaining full-side rows cannot reach degree three on their own. Comparing to this disjoint singleton makes each of the two omitting rows of size at most two, for at least 5+5+3+3=16 omissions, a contradiction.

For u=3, if |H|≤3, four untouched columns would originally hit every full-side row, contradicting comparison to a nonfull row. Otherwise there are no terminal size-three nonfull rows (they would need to contain H). If some v_j≥3, all positive nonfull rows contain j; any other v_i≥2 would force every pair to contain both i and j, incompatible with |H|≥4. Thus outside j the capacity is at most six and demand at least 2·3. Equality forces every original full-side row to omit exactly two outside j and j itself, so it has size four. At an outside omission i, there must be an original nonfull neighbor supplying that incidence. It is contained in {i,j} and disjoint from that full-side row, a contradiction. If instead v_j≤2 everywhere, each original omission has an original nonfull neighbor there (the other full-side rows supply at most two). Comparing to that row of size at most two bounds the original full-side row size by three. Every one of the three omission sets has at least four elements, and any two must intersect in at least three by the distance bound. Their total pairwise intersection is at least nine, while no column can be omitted more than twice, giving at most seven.

### Positive-full terminal, 0<u<3: impossible

Write a=3−u; every v_j≥a, and all omissions occur at raised columns where v_j>a. There are at least three raised columns. If exactly three, every original full-side row sees the other four. At any original omission an original nonfull neighbor is needed because u<3. Its terminal row, if of size three, contains all raised columns; if of size at most two, it sees at most one unraised column because it hits the chosen omission. In either case the original symmetric difference with the size-four full-side row is at least four. So there are at least four raised columns and no nonfull triple survives. Comparison at any omission with an original neighbor of size ≤2 then bounds every original full-side row by size three. A singleton at an omission sharpens this to size two.

* **Hub v_j≥a+3.** Every positive nonfull row contains j, and no other v_i≥a+2, as size-two rows would all then contain both and some other column would have no nonfull neighbors. Capacity outside j is at most six. If u=2, both original full-side rows need at least three omissions outside j, so equality forces them to omit j too and have size three. At an outside omission i their original neighbor is contained in {i,j} and disjoint, a contradiction. If u=1 and the original full-side row has size at most two, it can add j but cannot add any other missing j': before such a first addition its row size is at most three and the column's size at most v_j'≤3. If its original size is three, it can start growing only at j and so must omit j originally; it also omits another i and an original nonfull neighbor there is disjoint, again a contradiction.
* **No hub, only singleton or zero nonfull rows.** All full-side rows are originally size at most two. For u=2, a missing cell of such a row can see at most v_j+1≤4 column incidences before the first addition to any full-side row, so it cannot grow. For u=1 that bound is v_j≤4, with the same conclusion. These are absolute bounds even as nonfull rows change during closure.
* **No hub, some nonfull pair.** Every pair includes all columns with v_j=a+2, so there are at most two columns permitting two omissions. If u=2, the two omission sets of size at least four need at least three common omissions by original distance at most three, impossible. If u=1, the first addition to the full-side row requires original size three and v_j=4=a+2 at the missing column j (other missing cells have degree at most four). Thus every terminal size-two row contains j. At another original omission i the required original nonfull hit is a subset of {i,j}, disjoint from the original row of size three. This is impossible.

## Zero full rows: Hall deletion and a path construction

Use the **original** incidence, whose row degrees are now at most three and column degrees at least three. Write d_i for a column degree. We can delete one edge from each triple row, not using any column i more than d_i−3 times. This leaves every column at degree at least three and every row at degree at most two.

To prove the deletion matching, use Hall's theorem with d_i−3 copies of the relevant column:

* If all triples are supported on at most four columns, consider any nonempty selected subfamily of t triple rows with union U of size u. Every original row touching a column outside U has at most one outside entry and has at least one inside entry. Indeed it has to be within distance three of a selected triple (a singleton outside or a pair wholly outside is too far; a triple must share at least two entries). Thus the outside columns provide at least 3(7−u) additional inside incidences, apart from the 3t inside incidences of the selected triples. The slack sum in U is at least 3t+21−6u≥t: u=3 works for all t, and u=4 requires t≥2.
* If the triple union has at least five columns, all triples share a pair P. To see this, take {a,b,c} and {a,b,d}; a triple missing their common pair but intersecting both in two entries would be {a,c,d} or {b,c,d}. No triple containing a column outside {a,b,c,d} can intersect all three twice, contradicting union size five or more. There are at least three distinct leaves of triples through P. Any row meeting a column outside P must meet P, and can have only one outside entry: a singleton outside cannot hit all triples, and a two-element row outside cannot hit all three distinct leaves. All triple rows already have P. The five outside columns force at least 15 incidences in P, so slack there is at least nine. If there are T triple rows, slack there is also at least 2T−6 because each triple hits both columns. Together these bounds give at least T slack for any T (use nine if T≤9, otherwise 2T−6). All deletions can be assigned to P.

Now select any two remaining neighbors of each column. Every selected component is a path or a cycle. On any cycle, a column's unused neighbor is a row outside the cycle (cycle rows have both incident edges selected). That row has selected degree ≤1, so substituting its edge for one cycle edge opens the cycle without making another. Repeat; all surviving paths have row endpoints. Chain them along clique edges and append any unused clique rows. No incidence outside the original graph is needed in this stratum. This closes the connectivity-three boundary.

The advance is the impossibility classification of positive-full incomplete terminals and the slack-Hall deletion, not the closure theorem or Hall's theorem. Still open here: the split k+4 boundary for k≤2, split k+5 and above, and general nonsplit graphs. No full-conjecture claim, external certification or submission.

## Verification and reproducible replay

**1,174/1,174 (100%)** eligible labeled cases returned validated original spanning paths (373 all-full; 801 zero-full, including 200 with no triples, 400 with small union and 201 with a common pair on a larger union). The sample includes relabelings and a further 15,000 attempted matrices constructed under the row distance filter; 174 more were eligible. Five of five independent endpoint-DFS controls agreed with 105 extensions. One literal 19-vertex control checked 27,132 induced six-element subsets and 1,160 deletions of up to three vertices (four cuts found); any larger induced tree would contain an induced six-vertex subtree. Full 983 ms; constructor 113 ms; exact DFS 5 ms and literal audit 33 ms included in the full timer. Counters: 85,928 closure tests, 3,238 reverse switches, 25,566 original path edges, 2,934 incidence deletions, 13,162 trim probes and 346 cycle-opening swaps.

The separate structural audit exhausts all 756 nonempty distinct triple support families (pairwise intersection at least two) on seven columns, checking the claimed dichotomy and the small-union slack inequality. Duplicating rows only increases the Hall count on fixed union. It also checks all 8,256 unordered omission mask pairs (1,240 eligible). Measured 2 ms. Tests are not the proof and their denominators do not imply coverage of the original conjecture.

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0,pairs:0,lifts:0,liftEdges:0,hallFailures:0,hallSets:0,cycles:0,cycleControls:0,ctrlEdges:0,trimmed:0,trimProbes:0,common:0,smallUnion:0,noTriple:0};
let seed=2332199; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){const m=A.length,n=m+s,F=(1<<n)-1,V=Array.from({length:n},(_,i)=>i),N=V.map(i=>V.filter(j=>adj(A,s,i,j)));const failed=new Set();
 function go(i,left){if(!left)return true;const k=left*n+i;if(failed.has(k))return false;const cand=N[i].filter(j=>left>>j&1).sort((a,b)=>N[a].filter(j=>left>>j&1).length-N[b].filter(j=>left>>j&1).length);for(let j of cand){cnt.dp++;if(go(j,left^(1<<j)))return true;}failed.add(k);return false;}
 for(let i of V)if(go(i,F^(1<<i)))return true;return false;}
function semanticControl(A,s){const n=A.length+s,F=(1<<n)-1,T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 function conn(M){let R=M&(M-1),f=M^R;while(f){const x=f&-f;f^=x;const b=T[31-Math.clz32(x)]&R;R^=b;f|=b;}return !R;}
 let tree=0,cut=0,cuts=0;
 function subsets(i,left,M,cb){if(!left){cb(M);return;}for(let k=i;k<=n-left;k++)subsets(k+1,left-1,M|(1<<k),cb);}
 subsets(0,6,0,M=>{tree++;let e=0;for(let q=M;q;q&=q-1)e+=pop(T[31-Math.clz32(q&-q)]&M);if(e===10&&conn(M))throw Error("induced tree order 6");});
 for(let k=0;k<=3;k++)subsets(0,k,0,M=>{cuts++;if(!conn(F^M)){if(k<3)throw Error("vertex cutoff");cut++;}});
 if(!cut)throw Error("no three-cut");return {tree,cuts,cut};
}
function trim(A,s){
 const D=Array(s).fill(0),T=A.flatMap((a,i)=>pop(a)===3?[i]:[]);
 if(A.some(a=>pop(a)>3))throw Error("zero full row >3");
 for(const a of A)for(let j=0;j<s;j++)if(a>>j&1)D[j]++;
 if(T.length){const U=T.reduce((z,i)=>z|A[i],0);if(pop(U)>=5){const I=T.reduce((z,i)=>z&A[i],(1<<s)-1);if(pop(I)!==2)throw Error("large union structure");cnt.common++;}else cnt.smallUnion++;}else cnt.noTriple++;
 const S=D.flatMap((d,j)=>Array(Math.max(0,d-3)).fill(j)),M=S.map(()=>-1);
 function go(i,seen){for(let k=0;k<S.length;k++)if(!seen[k]&&A[i]>>S[k]&1){cnt.trimProbes++;seen[k]=1;if(M[k]<0||go(M[k],seen)){M[k]=i;return true;}}return false;}
 for(const i of T)if(!go(i,[]))throw Error("slack Hall");
 const R=A.slice();M.forEach((i,k)=>{if(i>=0){R[i]^=1<<S[k];cnt.trimmed++;}});
 if(R.some(a=>pop(a)>2))throw Error("row degree");
 for(let j=0;j<s;j++)if(R.filter(x=>x>>j&1).length<3)throw Error("column degree");
 return R;
}

function openCycles(R,pos,s){
 const m=R.length, A=Array.from({length:m+s},()=>[]), options=Array.from({length:s},(_,j)=>pos.filter(i=>R[i]>>j&1));
 function insert(x,y){A[x].push(y);A[y].push(x);}
 function del(x,y){A[x].splice(A[x].indexOf(y),1);A[y].splice(A[y].indexOf(x),1);}
 for(let j=0;j<s;j++){if(options[j].length<3)throw Error("low column");for(const i of options[j].slice(0,2))insert(i,m+j);}
 while(true){
  const used=new Set();let col=-1;
  for(let i=0;i<m+s;i++)if(A[i].length&&!used.has(i)){const q=[i];used.add(i);let cyc=true, j=-1;for(let k=0;k<q.length;k++){const v=q[k];if(v>=m)j=v;if(A[v].length===1)cyc=false;for(const w of A[v])if(!used.has(w)){used.add(w);q.push(w);}}
   if(cyc){col=j;break;}}
  if(col<0)break;
  const row=options[col-m].find(i=>!A[col].includes(i));if(row==null||A[row].length>1)throw Error("unused incidence");del(col,A[col][0]);insert(col,row);cnt.cycles++;
 }
 const P=[], seen=new Set();for(let i=0;i<m;i++)if(A[i].length===1&&!seen.has(i)){let u=i;while(u>=0){seen.add(u);P.push(u);u=A[u].find(v=>!seen.has(v))??-1;}}
 if(P.filter(i=>i>=m).length!==s)throw Error("cycle opener incomplete");
 return P;
}

function solve(A,s,k){const m=A.length,n=m+s,F=(1<<s)-1,R=A.slice(),J=[],col=Array(s).fill(0),d=R.map(pop);
 for(let i=0;i<m;i++)for(let j=0;j<s;j++)if(R[i]>>j&1)col[j]++;
 let ch=true;while(ch){ch=false;for(let i=0;i<m;i++)for(let j=0;j<s;j++)if(!(R[i]>>j&1)){cnt.closure++;if(d[i]+col[j]>=s){R[i]|=1<<j;d[i]++;col[j]++;J.push([i,j]);ch=true;}}}
 const full=R.flatMap((x,i)=>x===F?[i]:[]), u=full.length, a=k-u, pos=R.flatMap((x,i)=>x>0&&x<F?[i]:[]), nd=Array(s).fill(0);
 for(let i of pos)for(let j=0;j<s;j++)if(R[i]>>j&1)nd[j]++;
 let P=[], kind="full";const privateOptions=(j)=>pos.filter(i=>R[i]>>j&1);
 if(u===m){for(let j=0;j<s;j++){P.push(m+j);if(j<m)P.push(j);}for(let i=s;i<m;i++)P.push(i);}
 else{
  if(u!==0)throw Error("genuine positive-full terminal "+JSON.stringify({A,R,u,nd}));
  const W=trim(A,s);kind="zero-full";P=openCycles(W,W.flatMap((x,i)=>x?[i]:[]),s);
  const U=new Set(P);for(let i=0;i<m;i++)if(!U.has(i))P.push(i);
 }
 cnt.terminal[kind]=(cnt.terminal[kind]||0)+1;
 P.push(n);
 for(let t=J.length-1;t>=0;t--){let [c,j]=J[t],y=m+j;R[c]^=1<<j;
 let x=P.indexOf(c),b=P.indexOf(y),L=P.length;if(!((x+1)%L===b||(b+1)%L===x))continue;
 if((b+1)%L===x){x=b;}const Z=Array.from({length:L},(_,h)=>P[(x+1+h)%L]);
 const edge=(i,j)=>i===n||j===n||adj(R,s,i,j);let cut=-1;
 for(let i=1;i+1<L;i++){cnt.probes++;if(edge(Z[0],Z[i+1])&&edge(Z[i],Z[L-1])){cut=i;break;}}if(cut<0)throw Error("cycle undo");
 P=Z.slice(0,cut+1).concat(Z.slice(cut+1).reverse());cnt.switches++;
 }
 let at=P.indexOf(n);P=P.slice(at+1).concat(P.slice(0,at));
 if(P.length!==n||new Set(P).size!==n)throw Error("vertices");for(let i=1;i<n;i++){cnt.verifyEdges++;if(!adj(A,s,P[i-1],P[i]))throw Error("bad path "+JSON.stringify({k,m,kind,i,P,A,R,J}));}return kind;}
const cases=[];
function test(A,s,k,lit=false,DP=false,label=null){cnt.raw++;let c=Array(s).fill(0);for(let a of A)for(let j=0;j<s;j++)if(a>>j&1)c[j]++;
 const ok=Math.min(...c)===k&&A.every(x=>pop(x)<=k+1)&&A.every((x,i)=>A.slice(i+1).every(y=>pop(x^y)<=k));if(!ok){if(label)throw Error("bad generated "+label+" "+[s,k,Math.min(...c)]);return;}
 cnt.qual++;const t=Date.now(), got=solve(A,s,k);cnt.constructMs+=Date.now()-t;if(label&&label!==got)throw Error("stratum "+[label,got]);if(lit){const t=Date.now(),q=semanticControl(A,s);cnt.semantic={...q,ms:Date.now()-t};}if(DP){let t=Date.now();if(!exact(A,s))throw Error("DP");cnt.dpOK++;cnt.dpMs+=Date.now()-t;}
}



function design(kind,r){
 const s=7,A=[];
 if(kind==="full"){for(let j=3;j<7;j++)for(let b=0;b<3;b++)A.push(7|(1<<j));}
 if(kind==="no-triple"){for(let j=1;j<7;j++)for(let b=0;b<3;b++)A.push(1|(1<<j));}
 if(kind==="one-triple"){for(let b=0;b<3;b++)A.push(7);for(let j=3;j<7;j++)for(let b=0;b<3;b++)A.push(1|(1<<j));}
 if(kind==="small-union"){A.push(7,11,13);for(let j=1;j<7;j++)for(let b=0;b<(j<=3?1:3);b++)A.push(1|(1<<j));}
 if(kind==="common-pair"){let q=3+(r%3);for(let j=2;j<7;j++)for(let b=0;b<3;b++)A.push((1<<j)|(j<2+q&&b<1+(r%3)?3:1));}
 let idx=perm(A.length),P=perm(s);return idx.map(i=>P.reduce((n,j,p)=>n|((A[i]>>p&1)<<j),0));
}
for(const kind of ["full","no-triple","one-triple","small-union","common-pair"])for(let r=0;r<200;r++){
 const A=design(kind,r);test(A,7,3,kind==="full"&&r===0,r===0,kind==="full"?kind:"zero-full");
}
const masks=Array.from({length:128},(_,x)=>x).filter(x=>pop(x)<=4);
for(let z=0;z<15000;z++){
 let avail=masks.slice(),t=8+rand(15),A=[];for(let i=0;i<t;i++){const x=avail[rand(avail.length)];A.push(x);avail=avail.filter(y=>pop(x^y)<=3);}
 test(A,7,3);
}
if(cnt.dpOK!==5||!cnt.noTriple||!cnt.common||!cnt.smallUnion)throw Error("coverage");
cnt.totalMs=Date.now()-time;console.log(JSON.stringify(cnt));
```

Structural audit:

```js
const t=Date.now(),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
const T=Array.from({length:128},(_,x)=>x).filter(x=>pop(x)===3);let all=0,small=0,common=0;
function go(P,ls,U,I){if(P.length){all++;const u=pop(U);if(u<=4){small++;if(2*P.length+21-6*u<0)throw Error("slack inequality");}else{common++;if(pop(I)!==2)throw Error("common pair");}}for(let i=0;i<ls.length;i++){const x=ls[i];go([...P,x],ls.slice(i+1).filter(y=>pop(x&y)>=2),U|x,I&x);}}
go([],T,0,127);
let omitPairs=0,eligible=0;for(let x=0;x<128;x++)for(let y=x;y<128;y++){omitPairs++;if(pop(x)<4||pop(y)<4||pop(x^y)>3)continue;eligible++;if(pop(x&y)<3)throw Error("omission overlap");}
console.log(JSON.stringify({all,small,common,omitPairs,eligible,ms:Date.now()-t}));
```
