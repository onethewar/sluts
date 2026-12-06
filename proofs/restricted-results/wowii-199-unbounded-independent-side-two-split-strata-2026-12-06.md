# WOW II #199: two unbounded independent-side strata of split graphs

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T19:02:01.695Z (UTC, not notarized).

**Theorem.** Let a finite simple split graph have a partition into a clique and an independent set of size s ≥ 7. Suppose the graph is 3-connected and has no induced tree of order six. Then it has a Hamiltonian path in either of these cases:

1. Every clique vertex has at most three independent neighbors.
2. The union of the independent neighborhoods of the clique vertices with four independent neighbors has size at least six.

In either case there is no upper bound on s. More specifically, the constructions give a spanning path that starts and ends in the clique. This extends two restricted strata of the [seven-vertex split boundary](https://github.com/onethewar/sluts/blob/9553b309f57b54a0f4efe62f9a06644e5da91c26/proofs/restricted-results/wowii-199-split-seven-connectivity-three-2026-12-06.md), not all of [DeLaViña's WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118).

## Incidence conditions

Call a clique vertex a row and an independent vertex a column. Every column has degree at least three. Each row has size at most four: otherwise it and five independent neighbors induce a six-vertex star. The symmetric difference of any two row neighborhoods has size at most three: otherwise choose four independent vertices exclusive to one or the other; with the two adjacent rows they induce a six-vertex tree. The rest of this argument uses only the resulting incidence conditions.

## No four-entry rows

The previous seven-column Hall deletion extends without a column ceiling. Write `d_j` for original column degrees and match each triple row to one of its columns with capacity `d_j-3`. Delete the corresponding edges. Here is Hall's condition.

If all triple supports have union of size at most four, take any nonempty family of `t` triple rows with union of size `u`. A row touching an outside column has exactly one outside entry and at least one inside entry: this follows by comparing it with any chosen triple and using symmetric difference at most three. Therefore the `3(s-u)` or more outside incidences force at least that many additional inside incidences, disjoint from the `3t` chosen inside incidences. The total capacity in the union is at least `3t+3s-6u ≥ t`, since s ≥ 7, `u=3` or (4), and `u=4` implies `t ≥ 2`.

Otherwise all triples share a common pair. Indeed two distinct triples share two elements; any triple not containing that pair but meeting both twice lies in their four-element union. Such a triple precludes every triple containing an element outside that union. There are at least three distinct leaves attached to the common pair. Every row touching an outside column has an inside entry and only one outside entry: a singleton outside or a pair wholly outside cannot meet all three distinct triples, and triples already contain the pair. If there are `T` triple rows, the pair has capacity at least both `3(s-2)-6 ≥ 9` and `2T-6`. The maximum is at least `T`, so all triple deletions can use the pair.

The retained incidence has row degrees at most two and column degrees at least three. Select two incidences at each column. For any cycle, pick an unused neighbor of one of its columns. That row is outside the cycle and has selected degree at most one. Replace one incident cycle edge at the column by the edge to that row, opening the cycle without creating another. After repeating, all paths have row endpoints. Join them by clique edges and append unused rows.

## Four-entry supports of large union

Two distinct four-sets intersect in at least three. Write two as `C+a` and `C+b`, where `C` is a triple. Any four-set not containing `C` that meets both in three elements lies in `C+a+b` and includes both `a,b`. But then no fourth set containing an element outside this five-set can meet all three in at least three: to meet the first two, it would have to contain `C`, and its intersection with the third would then be two. Thus, in the large-union case, every four-set is `C+j`, with at least three distinct outside values of `j`.

A three-entry row meets each four-set at least twice. If it contained at most one core column it would have to include each of at least three distinct outside values as well, or could not meet any four-set twice. So a three-entry row contains at least two core columns. Every two-entry row is contained in every four-set, and a singleton is also in their intersection. Consequently, any row incident to an outside column meets at least two core columns and is incident to no other outside column.

For each outside column choose two distinct incident rows, making a segment of length two. These segments are vertex-disjoint. At least three segments can be chosen with one endpoint adjacent to the entire core; call these segments A, B, C'. Mark the full endpoint on each. Since there are at least five outside columns when s ≥ 8, take two further segments D and E. Use three distinct core columns as follows:

* To join the unmarked endpoint of B to an endpoint of D, use any common core neighbor `x`; both endpoints see at least two of the three.
* To join the marked endpoint of C' to an endpoint of E, use a core neighbor `y ≠ x` of E's endpoint; it sees at least two.
* Join the marked endpoints of A and B through the last core column.

These links produce disjoint paths A–B–D and C'–E, with all core columns used. Join their row endpoints, the other segments, and all unused rows through clique edges. At s = 7 take four outside segments, connect A–B and B–D as above, and connect the marked endpoint of C' to the remaining endpoint of D via a different core column chosen before the A–B color. In this last construction both D's free endpoint and the marked endpoint of C' admit at least two colors, leaving one for A–B. Thus this direct construction applies at (s=7) as well.

## Verification and residual

Before: seven independent vertices in the inherited connectivity-three result. After: arbitrary independent-side size in each of the two stated strata. The residual in the split connectivity-three boundary at s ≥ 8 consists of at least one four-entry row with the union of such rows supported on at most five columns. General nonsplit graphs and the full conjecture remain unresolved here.

A deterministic replay verified 4,320/4,320 labelled original spanning paths (1,080 four-entry examples) over independent-side sizes 7–24, with 242,100 path edges. It also checked 9,352 distinct compatible four-support families on 8 and 9 columns (4,424 large-union families), 64 core-color configurations, and four independent endpoint-DFS controls, with 100 DFS extensions. Measured 1,126 ms overall, including 8 ms for the support census. Counters: 52,796 Hall probes, 12,153 deletions and 291 cycle openings. These finite controls test the construction, not the full conjecture.

Save as `replay.js` and run `node replay.js`. The trimmed incidence routines are adapted from the earlier seven-column replay linked above.

```js
const time=Date.now(),cnt={raw:0,qual:0,terminal:{},closure:0,probes:0,switches:0,verifyEdges:0,subset:0,dp:0,brute:0,fullProof:0,dpOK:0,dpMs:0,constructMs:0,disagreeControl:0,crossMask:0,pairs:0,lifts:0,liftEdges:0,hallFailures:0,hallSets:0,cycles:0,cycleControls:0,ctrlEdges:0,trimmed:0,trimProbes:0,common:0,smallUnion:0,noTriple:0};
let seed=641920; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},perm=n=>{let a=Array.from({length:n},(_,j)=>j);for(let j=n-1;j>0;j--){let t=rand(j+1);[a[j],a[t]]=[a[t],a[j]];}return a;};
function adj(A,s,x,y){if(x===y)return false;let m=A.length;if(x<m&&y<m)return true;if(x>=m&&y>=m)return false;if(x>=m)[x,y]=[y,x];return Boolean(A[x]&(1<<(y-m)));}
function exact(A,s){const m=A.length,n=m+s,F=(1<<n)-1,V=Array.from({length:n},(_,i)=>i),N=V.map(i=>V.filter(j=>adj(A,s,i,j)));const failed=new Set();
 function go(i,left){if(!left)return true;const k=left*n+i;if(failed.has(k))return false;const cand=N[i].filter(j=>left>>j&1).sort(`a,b`=>N[a].filter(j=>left>>j&1).length-N[b].filter(j=>left>>j&1).length);for(let j of cand){cnt.dp++;if(go(j,left^(1<<j)))return true;}failed.add(k);return false;}
 for(let i of V)if(go(i,F^(1<<i)))return true;return false;}
function trim(A,s){
 const D=Arrays.fill(0),T=A.flatMap((a,i)=>pop(a)===3?[i]:[]);
 if(A.some(a=>pop(a)>3))throw Error("zero full row >3");
 for(const a of A)for(let j=0;j<s;j++)if(a>>j&1)D[j]++;
 if(T.length){const U=T.reduce((z,i)=>z|A[i],0);if(pop(U)>=5){const I=T.reduce((z,i)=>z&A[i],(1<<s)-1);if(pop(I)!==2)throw Error("large union structure");cnt.common++;}else cnt.smallUnion++;}else cnt.noTriple++;
 const S=D.flatMap((d,j)=>Array(Math.max(0,d-3)).fill`j`),M=S.map(()=>-1);
 function go(i,seen){for(let k=0;k<S.length;k++)if(!seen[k]&&A[i]>>S[k]&1){cnt.trimProbes++;seen[k]=1;if(M[k]<0||go(M[k],seen)){M[k]=i;return true;}}return false;}
 for(const i of T)if(!go(i,[]))throw Error("slack Hall");
 const R=A.slice();M.forEach((i,k)=>{if(i>=0){R[i]^=1<<S[k];cnt.trimmed++;}});
 if(R.some(a=>pop(a)>2))throw Error("row degree");
 for(let j=0;j<s;j++)if(R.filter(x=>x>>j&1).length<3)throw Error("column degree");
 return R;
}

function openCycles(R,pos,s){
 const m=R.length, A=Array.from({length:m+s},()=>[]), options=Array.from({length:s},(_,j)=>pos.filter(i=>R[i]>>j&1));
 function insert(x,y){A[x].push`y`;A[y].push`x`;}
 function del(x,y){A[x].splice(A[x].indexOf`y`,1);A[y].splice(A[y].indexOf`x`,1);}
 for(let j=0;j<s;j++){if(options[j].length<3)throw Error("low column");for(const i of options[j].slice(0,2))insert(i,m+j);}
 while(true){
  const used=new Set();let col=-1;
  for(let i=0;i<m+s;i++)if(A[i].length&&!used.has(i)){const q=[i];used.add(i);let cyc=true, j=-1;for(let k=0;k<q.length;k++){const v=q[k];if(v>=m)j=v;if(A[v].length===1)cyc=false;for(const w of A[v])if(!used.has(w)){used.add(w);q.push(w);}}
   if(cyc){col=j;break;}}
  if(col<0)break;
  const row=options[col-m].find(i=>!A[col].includes(i));if(row==null||A[row].length>1)throw Error("unused incidence");del(col,A[col][0]);insert(col,row);cnt.cycles++;
 }
 const P=[], seen=new Set();for(let i=0;i<m;i++)if(A[i].length===1&&!seen.has(i)){let u=i;while(u>=0){seen.add`u`;P.push`u`;u=A[u].find(v=>!seen.has(v))??-1;}}
 if(P.filter(i=>i>=m).length!==s)throw Error("cycle opener incomplete");
 return P;
}


function commonFour(A,s){
 const m=A.length,F=(1<<s)-1,W=A.filter(x=>pop`x`===4),C=W.reduce((x,y)=>x&y,F);
 if(pop`C`!==3||new Set(W).size<3)throw Error("not common-three class");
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
const timer=Date.now(), totals={small:0,pair:0,none:0,four:0,edges:0,dfs:0,supports:0,largeUnion:0,color:0,scopes:{}};
function verify(A,s,which,exactCheck=false){
 const m=A.length,n=m+s;
 if(Math.min(...Array.from({length:s},(_,j)=>A.filter(x=>x>>j&1).length))<3||A.some(x=>pop`x`>4)||A.some((x,i)=>A.slice(i+1).some(y=>pop(x^y)>3)))throw Error("fixture");
 let p;if(which==="four")p=commonFour(A,s);else{const R=trim(A,s);p=openCycles(R,R.flatMap((x,i)=>x?[i]:[]),s);}
 const used=new Set(p);for(let i=0;i<m;i++)if(!used.has(i))p.push(i);
 if(p.length!==n||new Set(p).size!==n||p.some(x=>x<0||x>=n)||p.some((x,i)=>i&&!adj(A,s,x,p[i-1])))throw Error("bad path");
 if(exactCheck){if(n>=31||!exact(A,s))throw Error("DFS");totals.dfs++;}
 totals[which]++;totals.edges+=p.length-1;totals.scopes[s]=(totals.scopes[s]||0)+1;
}
function relabel(A,s){const p=perms;return perm(A.length).map(i=>p.reduce((u,k,j)=>u|((A[i]>>j&1)<<k),0));}
for(let s=7;s<=24;s++)for(let r=0;r<60;r++){
 let none=[],small=[7,11,13],pair=[];
 for(let j=1;j<s;j++)for(let k=0;k<3;k++){none.push(1|(1<<j));if(j>3||k===0)small.push(1|(1<<j));}
 for(let j=2;j<s;j++)for(let k=0;k<3;k++)pair.push((1<<j)|(k===0&&(j<5||rand(2))?3:1));
 for(const [A,k] of [[none,"none"],[small,"small"],[pair,"pair"]])verify(relabel(A,s),s,k,r===0&&s===8);
 const A=[],corePair=[3,5,6][rand(3)];for(let j=3;j<s;j++)for(let k=0;k<3+(r%3===0?1:0);k++){
  const forced=k===0&&j<6, candidate=rand(4)?corePair:7;A.push((1<<j)|(forced?7:candidate));
 }
 verify(relabel(A,s),s,"four",r===1&&s===8);
}
for(const b of [3,5,6,7])for(const d of [3,5,6,7])for(const e of [3,5,6,7]){
 const x=(b&d)&-(b&d),y=(e&~x)&-(e&~x),w=7&~(x|y);
 if(!x||!y||!w||pop(w)!==1||!(b&x)||!(d&x)||!(e&y))throw Error("color fixture");totals.color++;
}
const aTime=Date.now();
for(const s of [8,9]){
 const F=(1<<s)-1,M=Array.from({length:F+1},(_,x)=>x).filter(x=>pop`x`===4),compat=M.map(x=>M.filter(y=>y>x&&pop(x^y)<=3));
 function go(B,U,I,cand){
  for(const x of cand){const k=M.indexOf`x`,V=U|x,J=I&x;totals.supports++;
   if(pop(V)>5){totals.largeUnion++;if(pop(J)!==3||B+1<3)throw Error("family classification");}
   go(B+1,V,J,cand.filter(y=>compat[k].includes`y`));
  }
 }
 go(0,0,F,M);
}
console.log(JSON.stringify({totals,dfsExtensions:cnt.dp,trimProbes:cnt.trimProbes,trimmed:cnt.trimmed,cycleOpenings:cnt.cycles,supportAuditMs:Date.now()-aTime,ms:Date.now()-timer}));

```
