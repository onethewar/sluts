# WOW II #199: the full connectivity-three split case

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T22:02:08.265Z UTC (not notarized).

**Theorem.** Every finite simple 3-connected split graph with largest induced tree of order at most five has a Hamiltonian path. If it admits a split partition with at least seven independent vertices, it also has a Hamiltonian cycle. Thus this closes the split connectivity-three case of [DeLaViña's WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118). It does not resolve the nonsplit case or all higher connectivities.

## Incidence reductions and prior cases

Use a partition into clique rows and independent columns. Every column has at least three neighbors. Each row is supported on at most four columns because a row with five neighbors induces a six-vertex star. Two row supports have symmetric difference at most three: otherwise select four columns each incident to exactly one of the two rows; with the two adjacent rows they induce a six-vertex tree. Conversely these two conditions also exclude an induced six-vertex tree in a split graph, since an induced tree has at most two clique vertices and every independent vertex in a two-row induced tree must meet exactly one of them.

For an independent side of at most six use the [earlier seven-vertex path theorem](https://github.com/onethewar/sluts/blob/9553b309f57b54a0f4efe62f9a06644e5da91c26/proofs/restricted-results/wowii-199-split-seven-connectivity-three-2026-12-06.md). For an independent side of size at least seven, the [two unbounded cases](https://github.com/onethewar/sluts/blob/76b7e8f1236a7b0870696bed7bfda90c8870deb1/proofs/restricted-results/wowii-199-unbounded-independent-side-two-split-strata-2026-12-06.md) give paths with both endpoints in the clique when there is no four-entry row or when the union of the four-entry row supports has size at least six. Adding the edge between the clique endpoints gives a Hamiltonian cycle. The proof below handles the remaining compact four-support case. Related external work on [3-connected K1,4-free split graphs](https://research.utwente.nl/en/publications/the-hamiltonian-properties-in-ksub1rsub-free-split-graphs/) uses a different forbidden-star condition; no historical priority over prior work is claimed.

## Compact four-support case

Let C be the union of the four-entry row supports, of size four or five, and call columns outside C exterior. There are at least two exterior columns. Any row meeting an exterior column cannot have size four (all four-entry rows are supported in C); comparing with any four-entry row forces its support to consist of exactly one exterior column and two core columns. Indeed no row of size one or two meeting an exterior column can be within distance three of a four-set, and a size-three row needs at least two columns of that four-set.

Any two rows belonging to different exterior columns must share their two core columns: their size-three supports with distinct exterior entries must intersect in at least two positions. Since at least two exterior columns exist, comparison across them shows the same pair P is used by every exterior row. The residual core X=C minus P has two or three columns, all with neighbors exclusively among interior rows (those not meeting an exterior column).

Each exterior column has at least three distinct rows. For each exterior column choose two of its rows as endpoints of a two-edge segment through that column. These segments use disjoint sets of rows. Join the first two segments through one member of P; at the end of the second segment, append the other member of P and a spare third row of the first column. This is a single path with two clique ends that covers both P columns and the first two exterior columns. Append all other segments and unused exterior rows using clique edges. No interior row has been used.

In the remaining split graph with independent side X and the interior rows, each column still has degree at least three. Write r=|X|. If r=2, at least three interior rows have a nonempty residual support. For r=3, no interior row can meet all of X: such a row shares at most two columns with an exterior triple, and if it has t entries in P the symmetric difference with that triple is at least 6−t≥4. Hence there are at least four interior rows incident to X; otherwise each of the three columns would have to meet all three such rows. In either case the number of positive rows is at least r+1.

Apply [Bondy–Chvátal Hamiltonian cycle closure](https://doi.org/10.1016/0012-365X(76)90078-9) to this small-side split graph. If it has m rows, a missing row–column edge satisfies the closure condition when incident row support size plus column degree is at least r+1, since the graph has order m+r. First fill the positive rows: their size is at least one and columns have degree at least three. The at least r+1 full rows then allow filling all zero rows. The terminal complete split graph is Hamiltonian because m>r≥2. The closure theorem gives a Hamiltonian cycle in the original interior graph. Since m>r, this cycle contains a clique edge; delete it to get a spanning path with two clique ends. Join the two paths and close the ends by clique edges. This concludes the compact case, and hence the theorem.

## Verification and boundaries

Before: two unbounded split strata, with compact four-supports still open. After: the complete connectivity-three split case and a cycle guarantee for the stated partition sizes.

The replay builds and checks 3,466/3,466 Hamiltonian cycles at independent-side sizes 7–24, including 2,206 compact-support inputs (60 with exactly two exterior columns). It checks 232,190 original cycle edges, 27 distinct compact four-support families and 46 compatible common-pair choices. Four independent anchored cycle searches agree (91 nodes); their literal graph checks cover 962 vertex-deletion subsets and 305,977 six-vertex induced subsets. The Hall and cycle-opening routines use 1,440 incidence deletions and 65 cycle openings. The small-core replay uses exact clique-ended path search in place of the constructive closure proof, with 382,160 search nodes after reserving at most nine interior witnesses. Runtime 1.504 s.

**Replay correction:** the earlier two-strata Markdown's JavaScript was accidentally altered by a text-formatting pass. Use the standalone replay below for those strata as well as the new compact case; the earlier mathematical proof is unchanged. The unrestricted conjecture, proof certification by an external reviewer, and stronger higher-connectivity cases are not claimed.

Save as `replay.js` and run `node replay.js`.

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0,pairs:0,lifts:0,liftEdges:0,hallFailures:0,hallSets:0,cycles:0,cycleControls:0,ctrlEdges:0,trimmed:0,trimProbes:0,common:0,smallUnion:0,noTriple:0};
let seed=641920; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){const m=A.length,n=m+s,F=(1<<n)-1,V=Array.from({length:n},(_,i)=>i),N=V.map(i=>V.filter(j=>adj(A,s,i,j)));const failed=new Set();
 function go(i,left){if(!left)return true;const k=left*n+i;if(failed.has(k))return false;const cand=N[i].filter(j=>left>>j&1).sort((a,b)=>N[a].filter(j=>left>>j&1).length-N[b].filter(j=>left>>j&1).length);for(let j of cand){cnt.dp++;if(go(j,left^(1<<j)))return true;}failed.add(k);return false;}
 for(let i of V)if(go(i,F^(1<<i)))return true;return false;}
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


function commonFour(A,s){
 const m=A.length,F=(1<<s)-1,W=A.filter(x=>pop(x)===4),C=W.reduce((x,y)=>x&y,F);
 if(pop(C)!==3||new Set(W).size<3)throw Error("not common-three class");
 const J=Array.from({length:s},(_,j)=>j).filter(j=>!(C>>j&1));
 if(A.some(x=>pop(x&~C)>1||(x&~C)&&pop(x&C)<2))throw Error("unexpected row");
 const anchors=[],other=[];
 for(const j of J){
  const rows=A.flatMap((x,i)=>x>>j&1?[i]:[]),f=rows.find(i=>(A[i]&C)===C);
  if(rows.length<3)throw Error("degree");
  if(f===undefined)other.push([rows[0],m+j,rows[1]]);
  else anchors.push([f,m+j,rows.find(i=>i!==f)]);
 }
 if(anchors.length<3||J.length<4)throw Error("anchors");
 const [a,b,c,d,e,...rest]=anchors.concat(other),z=mask=>31-Math.clz32(mask&-mask);
 const x=z(A[b[2]]&A[d[0]]&C),y=z(A[e?e[0]:d[2]]&C&~(1<<x)),w=z(C&~((1<<x)|(1<<y)));
 if(Math.min(x,y,w)<0||new Set([x,y,w]).size!==3)throw Error("core selection");
 return e?[...a.slice().reverse(),m+w,...b,m+x,...d,...c.slice().reverse(),m+y,...e,...rest.flat()]:[...a.slice().reverse(),m+w,...b,m+x,...d,m+y,...c];
}

const timer=Date.now(), st={cases:0,c4:0,c5:0,twoOutside:0,noFour:0,large:0,tinyNodes:0,edges:0,exact:0,cycleDFS:0,cutsets:0,induced6:0,support:0,compatible:0};
function tiny(A,s){
 const m=A.length,selected=new Set();for(let j=0;j<s;j++){const N=A.flatMap((a,i)=>a>>j&1?[i]:[]);if(N.length<3)throw Error("degree");for(const i of N.slice(0,3))selected.add(i);}
 if(selected.size===s){const x=A.findIndex((a,i)=>a&&!selected.has(i));if(x<0)throw Error("positive row");selected.add(x);}
 const rows=[...selected],R=rows.map(i=>A[i]),k=rows.length,n=k+s,F=(1<<n)-1,dead=new Set();
 function dfs(v,rem){st.tinyNodes++;if(!rem)return v<k?[v]:null;const key=n*rem+v;if(dead.has(key))return null;
 for(let j=0;j<n;j++)if((rem>>j&1)&&adj(R,s,v,j)){const p=dfs(j,rem^(1<<j));if(p)return [v,...p];}
 dead.add(key);return null;}
 const q=dfs(0,F^1);if(!q)throw Error("tiny Hamilton path");return q.map(x=>x<k?rows[x]:m+x-k).concat(A.flatMap((_,i)=>selected.has(i)?[]:[i]));
}
function compact(A,s,C){
 const m=A.length,V=Array.from({length:s},(_,i)=>i),O=V.filter(i=>!(C>>i&1));
 const rows=O.map(j=>A.flatMap((a,i)=>a>>j&1?[i]:[])),P=A[rows[0][0]]&C;
 if(pop(P)!==2||O.length<2||rows.some((a,i)=>a.length<3||a.some(j=>A[j]!==((1<<O[i])|P))))throw Error("compact classification");
 if(O.length===2)st.twoOutside++;
 const X=V.filter(i=>((C^P)>>i&1)),inRows=A.flatMap((a,i)=>a&~C?[]:[i]),segs=rows.map((a,i)=>[a[0],m+O[i],a[1]]);
 const [u,v]=V.filter(i=>P>>i&1).map(i=>m+i);
 const out=segs[0].concat([u],segs[1],[v,rows[0][2]],segs.slice(2).flat());
 const used=new Set(out);for(const r of rows.flat())if(!used.has(r))out.push(r);
 const Ar=inRows.map(i=>X.reduce((a,x,j)=>a|((A[i]>>x&1)<<j),0));
 const inside=tiny(Ar,X.length).map(i=>i<inRows.length?inRows[i]:m+X[i-inRows.length]);
 return out.concat(inside);
}
function relabel(A,s){const p=perm(s);return perm(A.length).map(i=>p.reduce((u,k,j)=>u|((A[i]>>p[j]&1)<<j),0));}

function exactCycle(A,s){
 const m=A.length,n=m+s,F=(1<<n)-1,N=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).filter(j=>adj(A,s,i,j))),dead=new Set();
 if(n>=31)throw Error("oversize independent control");
 function go(v,M){st.cycleDFS++;if(!M)return adj(A,s,v,0);const k=v+n*M;if(dead.has(k))return false;
 const c=N[v].filter(i=>M>>i&1).sort((a,b)=>N[a].filter(i=>M>>i&1).length-N[b].filter(i=>M>>i&1).length);
 for(const j of c)if(go(j,M^(1<<j)))return true;dead.add(k);return false;}
 return go(0,F^1);
}
function literal(A,s){
 const n=A.length+s,F=(1<<n)-1,N=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>adj(A,s,i,j)?1<<j:0).reduce((a,b)=>a|b,0));
 function conn(M){let R=M&(M-1),f=M^R;while(f){const x=f&-f;f^=x;const b=N[31-Math.clz32(x)]&R;R^=b;f|=b;}return !R;}
 function rec(i,k,M,fn){if(!k){fn(M);return;}for(let j=i;j<=n-k;j++)rec(j+1,k-1,M|1<<j,fn);}
 for(let k=0;k<3;k++)rec(0,k,0,M=>{st.cutsets++;if(!conn(F^M))throw Error("connectivity");});
 rec(0,6,0,M=>{st.induced6++;let e=0;for(let p=M;p;p&=p-1)e+=pop(N[31-Math.clz32(p&-p)]&M);if(e===10&&conn(M))throw Error("induced tree");});
}

function verify(A,s,test=false){
 const m=A.length,W=A.filter(x=>pop(x)===4),C=W.reduce((x,y)=>x|y,0);
 if(A.some((a,i)=>pop(a)>4||A.slice(i+1).some(b=>pop(a^b)>3))||Math.min(...Array.from({length:s},(_,j)=>A.filter(x=>x>>j&1).length))<3)throw Error("input");
 let q;if(!C){const R=trim(A,s);q=openCycles(R,R.flatMap((x,i)=>x?[i]:[]),s);st.noFour++;}
 else if(pop(C)>5){q=commonFour(A,s);st.large++;}
 else{q=compact(A,s,C);st[pop(C)===4?"c4":"c5"]++;}
 const used=new Set(q);for(let i=0;i<m;i++)if(!used.has(i))q.push(i);
 if(q.length!==m+s||new Set(q).size!==q.length||q[0]>=m||q.at(-1)>=m||q.some((x,i)=>!adj(A,s,x,q[(i+1)%q.length])))throw Error("not original Hamiltonian cycle");
 st.cases++;st.edges+=q.length;
 if(test){if(!exactCycle(A,s))throw Error("independent search");literal(A,s);st.exact++;}
}
for(let s=7;s<=24;s++)for(let rep=0;rep<60;rep++)for(const k of [4,5]){
 const P=3,A=[],common=k===4?[15]:rep%2?[15,23]:[15,23,27];
 for(const x of common)for(let b=0;b<3+(rep%3);b++)A.push(x);
 for(let j=k;j<s;j++)for(let b=0,n=3+(rep%4);b<n;b++)A.push(P|(1<<j));
 let ok=Array.from({length:1<<k},(_,i)=>i).filter(x=>pop(x)<4&&pop(x)<=2*pop(x&P)&&common.every(y=>pop(x^y)<=3));
 for(let i=0;i<rep%7;i++){const x=ok[rand(ok.length)];if(x==null)break;A.push(x);ok=ok.filter(y=>pop(x^y)<=3);}
 verify(relabel(A,s),s,rep===0&&s===7);
}
for(let s=7;s<=24;s++)for(let rep=0;rep<35;rep++){
 const A=[],G=[];
 if(rep%3===0)for(let j=1;j<s;j++)for(let b=0;b<3;b++)A.push(1|(1<<j));
 if(rep%3===1){A.push(7,11,13);for(let j=1;j<s;j++)for(let b=0;b<(j<=3?1:3);b++)A.push(1|(1<<j));}
 if(rep%3===2)for(let j=2;j<s;j++)for(let b=0;b<3;b++)A.push((b===0&&j<6?3:1)|(1<<j));
 const P=[3,5,6][rand(3)];for(let j=3;j<s;j++)for(let b=0;b<3;b++)G.push((1<<j)|((b===0&&j<6||rand(4)===0)?7:P));
 verify(relabel(A,s),s,s===7&&rep===0);verify(relabel(G,s),s,s===7&&rep===0);
}
for(const m of [4,5]){
 const F=1<<m,S=Array.from({length:F},(_,i)=>i).filter(x=>pop(x)===4);
 for(let z=1;z<1<<S.length;z++){
  const W=S.filter((_,i)=>z>>i&1),U=W.reduce((a,b)=>a|b,0),I=W.reduce((a,b)=>a&b,F-1);if(pop(U)!==m)continue;st.support++;
  for(let p=0;p<F;p++)if(pop(p)===2&&W.every(w=>(w&p)===p)){
   st.compatible++;if(pop(I)<2||W.length>(m===4?1:3))throw Error("support families");
   const A=W.flatMap(x=>[x,x,x]);for(let j=m;j<8;j++){const r=p|(1<<j);A.push(r,r,r);}verify(A,8);
  }
 }
}
console.log(JSON.stringify({st,ms:Date.now()-timer,trimmed:cnt.trimmed,cyclesOpened:cnt.cycles}));

```
