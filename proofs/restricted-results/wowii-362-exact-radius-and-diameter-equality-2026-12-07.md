# WOW II #362: exact radius bound and equality families

Founding research direction: **BUGZ** (pseudonym). AI-assisted proof audit, synthesis and executable controls. Record time: 2026-12-07T06:01:55.150Z (UTC, not notarized).

## Statement and provenance

[University of Houston–Downtown, Written on the Wall II, entry #362](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), announced February 18, 2009 and listed open at retrieval, asks whether \(g\ge c+(1+r)/3\) for every tree of order greater than two. Here \(g\) is the total domination number (neighbors must belong to the set even for chosen vertices), \(r\) is the radius and \(c\) counts the components induced by the supports and leaves. We use the catalogue's arithmetic grouping. The older BUGZ-directed proof supplied the sharp diameter inequality and one attaining family. This version explicitly binds its parameter to the catalogue, obtains the sharp radius envelope at every integer excess, and classifies equality in the diameter and catalogue inequalities. No priority, peer review or catalogue acceptance is claimed.

**Theorem.** Write \(e=g-c\) and \(d=\operatorname{diam}(T)\). Then \(e\ge1\) and \(d\le5e-1\). In particular for every prescribed integer \(e\ge1\) the exact maximum possible radius is \(\lfloor5e/2\rfloor\); equivalently the radius alone forces \(g\ge c+\lceil2r/5\rceil\). Equality in \(d\le5e-1\) holds exactly for the spine family below. Equality in #362 as an unrounded inequality holds exactly for double stars, the radius-two member of the spine family, and the two-block spine family.

**Spine family.** Start with a path on \(5k\) vertices, numbered from zero. In each block \(i=0,\ldots,k-1\), call positions \(5i+1,5i+3\) supports and \(5i+2\) a center. The support at each of those two positions must have at least one leaf neighbor; attach pendant leaves as needed, and optionally more. The endpoints of the path already serve as leaves for two supports. To any center, optionally attach extra support neighbors, each with at least one private pendant leaf and no other neighbors besides its center and those leaves. There are no other vertices or edges. This family has \(e=k\) and \(d=5k-1\). A double star consists of two adjacent centers each with at least one pendant leaf. The one-block spine is equivalently a non-support center joined to at least two supports, each with at least one leaf.

## Proof

Every leaf of a tree of order greater than two has a support as its unique neighbor and is not itself a support. Thus adjoining all leaves to the support-induced forest adds only pendant vertices, without changing its component count. Every support lies in every total dominating set.

Fix a minimum total dominating set \(D\). Write \(H_i\) for the \(b\) components of \(T[D]\), \(s_i=|H_i|\), \(a_i=|H_i\cap S|\), \(c_i\) for the number of support-induced components within \(H_i\), and \(t_i=s_i-a_i\). Each \(H_i\) has an edge because \(D\) totally dominates itself. Each support component is wholly within one \(H_i\). Define \(e_i=s_i-c_i=t_i+a_i-c_i\). If \(t_i\ge1\) then \(e_i\ge1\) since \(a_i\ge c_i\). If \(t_i=0\) then \(H_i\) is a connected tree of at least two supports, so \(c_i=1\) and again \(e_i\ge1\). Therefore \(e=\sum_i e_i\ge b\ge1\). Any path in \(H_i\) uses at most \(a_i-c_i\) support-support edges (the total number there) and at most \(2t_i\) edges incident with non-supports (each such path vertex has at most two path incidences). Thus its length is at most \(2e_i\).

Assign every vertex outside \(D\) to a component containing one of its neighbors in \(D\). Inside each resulting cluster, assigned vertices are pendant: each has its assignment edge, and adding any further internal edge to this connected subtree would create a cycle. Its diameter is at most \(2e_i+2\). The quotient obtained by contracting clusters is itself a tree. A diameter path therefore visits a simple path of distinct clusters; it uses at most \(b-1\) cross-cluster edges, and length at most \(2e_i+2\) inside each visited cluster. Consequently
\[
d\le\sum_i(2e_i+2)+(b-1)=2e+3b-1\le5e-1.
\]
The tree radius is \(\lceil d/2\rceil\), so \(r\le\lfloor5e/2\rfloor\le3e-1\). This proves the original bound.

### Exact diameter equality

If \(d=5e-1\), every intermediate estimate must be an equality. There are \(b=e\) clusters visited by the diameter path, \(e_i=1\) for all of them, and the diameter path traverses four edges within each cluster. Since its core portion lies in \(H_i\), this entails a length-two core segment flanked by two assigned outside vertices. If \(t_i=0\), then \(e_i=1\) makes \(H_i\) a single edge; it cannot contain a length-two segment. Otherwise \(e_i=1\) forces \(t_i=1\) and \(a_i=c_i\). Hence there are no support-support edges in \(H_i\), and connectedness makes \(H_i\) a star about its unique non-support, with at least two support neighbors. Its core segment on the diameter is support–center–support. The four-edge traversals joined by a single crossing edge each give the stated five-vertex blocks. All cross-cluster edges are on this path: the quotient tree already has its \(b-1\) edges there. An assigned outside vertex not on the diameter is thus a leaf of the full tree, attached to a support. The remaining vertices of \(D\) are precisely the extra support neighbors of the block centers, each with its required leaves. The normal form follows.

Conversely, the spine family has an independent support set exactly as listed, since all leaves attach to specified supports and the centers, intermediate connectors and leaves are not supports. All supports together with the \(k\) block centers form a total dominating set: the supports and centers dominate each other, and all remaining vertices are leaves or bridge endpoints adjacent to supports. Thus \(g\le c+k\). The spine itself has diameter lower bound \(5k-1\), so the general upper bound gives \(g=c+k\) and \(d=5k-1\). This construction also attains the sharp radius envelope at every excess \(k\). We make no additional classification of the cases \(d=5e-2\) when that diameter gives the same sharp radius.

### Exact catalogue equality

Equality requires \(r=3e-1\); the sharp envelope rules out \(e\ge3\). For \(e=2\), the required \(r=5\) forces \(d=9\) by the bound, so this is exactly the two-block spine family. For \(e=1\), \(b=1\) and the sole \(H_1\) either is an edge with both endpoints supports or is a star with one non-support center and no support-support edges. There are no cross-cluster edges, so every outside vertex is a leaf. The first type is a double star and has radius two. The second has radius two exactly when at least two supports meet the center; with only one support the whole tree is a star of radius one. Each double star has \(g=2,c=1\); the other two families have the claimed equality by the diameter construction. This completes the classification.

## Exact bounded verification

19,975 records: 18,247 labelled Prüfer trees through order seven, 1,280 seeded recursive trees with 9–108 vertices, 384 constructed spine instances through 64 blocks, and 64 single-leaf mutations. These are records, not distinct isomorphism types. All pass the inequality and both structural equality classifiers. Brute-force subset enumeration independently checks the tree dynamic program and all-eccentricities radius on 18,301 records (the brute-force candidate count is 2,300,187); 373,406 input edges across all records. 3,114 diameter equalities; 3,654 catalogue equalities, including 6 at excess two. Final replay 1687 ms on the Dot execution environment; not a speed comparison. Proof, writing and source retrieval time not included. This is an internal two-method audit on overlapping bounded data, not outside replication. An earlier implementation hit an invalid infinity subtraction in the dynamic program; the replay below skips that subtraction and is the measured final version.

Copy the following into a modern JS runtime (no libraries; e.g. Node.js):

```js
function replay362(){
  const start=Date.now(),o={tests:0,labeled:0,random:0,families:0,dp:0,brute:0,subsets:0,diamEquality:0,originalEquality:0,e1Equality:0,e2Equality:0,sharpRadius:0,mutations:0,edges:0};
  function prufer(n,x){const a=Array.from({length:n},()=>[]),p=[],d=Array(n).fill(1),add=(u,v)=>{a[u].push(v);a[v].push(u)};for(let i=0;i<n-2;i++){let y=x%n;x=Math.floor(x/n);p.push(y);d[y]++}for(const y of p){let u=d.indexOf(1);add(u,y);d[u]--;d[y]--}let u=d.indexOf(1),v=d.lastIndexOf(1);add(u,v);return a}
  function distance(a,u){let q=[u],p=Array(a.length).fill(-1),d=Array(a.length).fill(-1);d[u]=0;for(let i=0;i<q.length;i++)for(const v of a[q[i]])if(d[v]<0){d[v]=d[q[i]]+1;p[v]=q[i];q.push(v)}return {p,d,z:q[q.length-1]}}
  function treeDP(a,u,p){const ch=a[u].filter(v=>v!==p).map(v=>treeDP(a,v,u)),f=[[],[]];for(const x of [0,1]){let t=x,delta=Infinity;for(const v of ch){const m=Math.min(v[0][x],v[1][x]);t+=m;if(Number.isFinite(m))delta=Math.min(delta,v[1][x]-m)}f[x][1]=t;f[x][0]=t+delta}return f}
  function audit(a,suite,want){const n=a.length,leaf=a.map(x=>x.length===1),S=a.map(x=>x.some(v=>leaf[v])),B=a.map((_,i)=>S[i]||leaf[i]), seen=new Set();let c=0,C2=0;
    for(let u=0;u<n;u++)if(B[u]&&!seen.has(u)){c++;let q=[u];seen.add(u);for(let i=0;i<q.length;i++)for(const v of a[q[i]])if(B[v]&&!seen.has(v)){seen.add(v);q.push(v)}}
    for(let u=0;u<n;u++)if(S[u])C2+=1-a[u].filter(v=>v<u&&S[v]).length;
    const g0=treeDP(a,0,-1),g=Math.min(g0[0][0],g0[1][0]),e=g-c;
    if(n<=12){const N=a.map(x=>x.reduce((m,v)=>m|(1<<v),0));let best=n;for(let s=1;s<1<<n;s++){o.subsets++;if(N.every(m=>m&s)){let z=0;for(let b=s;b;b&=b-1)z++;best=Math.min(best,z)}}if(best!==g)throw Error("DP");o.brute++}
    const u=distance(a,0).z,F=distance(a,u),d=F.d[F.z],r=Math.ceil(d/2),P=[];for(let v=F.z;v!==-1;v=F.p[v])P.push(v);
    if(n<=12){const rr=Math.min(...a.map((_,v)=>Math.max(...distance(a,v).d)));if(rr!==r)throw Error("radius");}
    const on=new Set(P);
    const spine=P.length%5===0&&P.every((v,i)=>{
        const tag=i%5,q=a[v].filter(w=>!on.has(w));
        if(tag===1||tag===3)return S[v]&&q.every(w=>leaf[w]);
        if(tag===2)return !S[v]&&q.every(w=>!leaf[w]&&S[w]&&a[w].every(y=>y===v||leaf[y]));
        return !q.length;
    });
    const doubleStar=S.filter(Boolean).length===2&&S.some((v,i)=>v&&a[i].some(j=>S[j]))&&a.every((_,i)=>leaf[i]||S[i]);
    const coreStar=a.some((z,i)=>!S[i]&&z.length>=2&&z.every(j=>S[j]&&a[j].every(k=>k===i||leaf[k])));
    const exact=3*e===r+1,eq=d===5*e-1,sharp=r===Math.floor(5*e/2);
    if(c!==C2||e<1||d>5*e-1||3*e<r+1||eq!==spine||exact!==(doubleStar||coreStar||(P.length===10&&spine))||(want!==undefined&&e!==want))throw Error(JSON.stringify({a,g,c,e,d,r,spine,doubleStar,coreStar,exact,eq,want}));
    o.tests++;o[suite]++;o.dp++;o.edges+=n-1;o.diamEquality+=+eq;o.originalEquality+=+exact;o.e1Equality+=+(exact&&e===1);o.e2Equality+=+(exact&&e===2);o.sharpRadius+=+sharp;
    return {e,d,r};
  }
  for(let n=3;n<=7;n++)for(let i=0;i<n**(n-2);i++)audit(prufer(n,i),"labeled");
  let seed=987861;const R=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8);
  for(let i=0;i<1280;i++){let n=9+R()%100,a=Array.from({length:n},()=>[]);for(let j=1;j<n;j++){let k=R()%j;a[j].push(k);a[k].push(j)}audit(a,"random")}
  for(let e=1;e<=64;e++)for(let rep=0;rep<6;rep++){
    const a=Array.from({length:5*e},()=>[]),add=(u,v)=>{a[u].push(v);a[v].push(u)},tip=u=>{a.push([]);add(u,a.length-1);return a.length-1};
    for(let j=1;j<5*e;j++)add(j-1,j);
    for(let j=0;j<e;j++){if(j>0)tip(5*j+1);if(j<e-1)tip(5*j+3);for(let k=0;k<rep;k++){let v=tip(5*j+2);for(let l=0;l<1+R()%3;l++)tip(v)}}
    let x=audit(a,"families",e);if(x.d!==5*e-1)throw Error("family");
    if(rep===0){tip(Math.floor(5*e/2));audit(a,"mutations")}
  }
  o.ms=Date.now()-start;return o
}
console.log(replay362());
```
