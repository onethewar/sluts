# WOW II #363: a finite-core and eventual fixed-order envelope

Founding research direction: BUGZ. AI-assisted proof and exact controls. Recorded 2026-12-07T09:03:10.674Z (UTC, not notarized).

## Result and relation to prior work

[UHD's WOW II #363](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) relates total domination to the average distance to the periphery. The printed half coefficient is refuted by [Jonas J. Gebendorfer](https://github.com/google-deepmind/formal-conjectures/issues/7360); the same discussion credits [levzzz5154's sharp uniform \(3/10\) bound](https://github.com/levzzz5154/open-problems-lean/blob/5fac952e5ea3aebe76ece3fc5f32999e99a34d87/Graffiti363Sharp.lean). Neither is claimed as new. We use the [previous fixed-excess pointwise envelope and tripod construction](https://github.com/onethewar/sluts/blob/d2c946b5d44e6cc18638aac44deb5e3a06cc89e9/proofs/restricted-results/wowii-363-exact-peripheral-envelope-by-excess-2026-12-07.md) to prove a finite reduction at fixed order and the exact eventual form of the maximum. This is a restricted follow-up theorem, not a new solution of the printed conjecture.

Let \(T\) be a tree on more than two vertices, \(P\) its maximum-eccentricity vertices, \(i\) the number of isolated supports in the support-induced subgraph, and \(k=\gamma_t(T)-i\). Write \(b=\max_v d(v,P)\), and \(a\) for the average of \(d(v,P)\) over \(v\notin P\). Fix \(k\ge3\), and let \(B=B(k)\) be the exact pointwise envelope:
\(B(3m)=10m-1,\ B(3m+1)=10m+3,\ B(3m+2)=10m+4\).
Define the integer defect
\[
\Delta(T)=\sum_{v\notin P}(B-d(v,P)).
\]
The previous theorem gives \(b\le B\) and an explicit \(k\)-witness \(W\) with \(b=B\) and exactly two peripheral vertices. Set \(\Delta_0=\Delta(W)\) and \(n_0=|W|\).

An eligible core is a tree with excess \(k\), \(b=B\), and defect at most \(\Delta_0\), with at most one leaf per parent at distance zero or \(B\). Let \(\mathcal C\) be the finite list of such trees on at most \(2\Delta_0\) vertices (up to isomorphism). For each \(n\ge\max(n_0,\Delta_0+3)\), the exact maximum at order \(n\) is
\[
 \max a=B-\min_{\substack{C\in\mathcal C\\|C|\le n}}
                 \frac{\Delta(C)}{n-|P(C)|}.
\]
In particular, let \((\Delta_*,p_*)\) be the lexicographically smallest \((\Delta(C),|P(C)|)\) on \(\mathcal C\). For \(n\ge \max(n_0,\Delta_0+3,2\Delta_0)\) with \(n>p_*+\Delta_*(p_*-2)\),
\[
 \boxed{\max a=B-\frac{\Delta_*}{n-p_*}}.
\]
The coefficients are computable by finite tree generation, not asserted evaluated here. The prior tripods have \(O(k)\) vertices after adding support leaves, and \(B=O(k)\), so the core size bound is \(O(k^2)\); this is not a polynomial-time claim. At \(k=3\) the standard tripod has \(n_0=18,\ \Delta_0=74\). Thus order \(n\ge77\) is reduced to cores of size at most 148, and the single eventual rational branch applies by order 528, since \(p_*\le\lfloor74/8\rfloor=9\). These are certified cutoffs, not claims of optimal cutoffs.

## Proof

1. **Maximal-distance vertices are leaves.** The previous radius-two covering argument bounds diameter by \(5k-1\). Every vertex of the smallest subtree spanning \(P\) belongs to a diametral path. Indeed, root at the tree center, subdividing the central edge at its midpoint if necessary. Peripheral leaves reach the same maximum depth, with peripheral leaves in at least two different center branches. A path from a peripheral leaf to one in a different branch is diametral, and the union of these paths spans \(P\). A vertex on a diametral path has distance to \(P\) at most \(\lfloor(5k-1)/2\rfloor<B(k)\) for \(k\ge3\), by the displayed formulas. In a branch outside that spanning subtree, distance to \(P\) grows by one along each edge away from the attachment, so a vertex at \(B\) is a leaf, with a parent at \(B-1\). Every peripheral vertex is a leaf; its parent is nonperipheral and has distance one.

2. **Sibling deletion preserves the measured quantities.** Among siblings at distance zero or \(B\), keep one leaf per parent. A parent cannot support siblings of different distance values: siblings are exchanged by an automorphism. The permanent surviving leaf forces its parent in any total dominating set. Any selected removed leaf can be replaced by the surviving sibling (or dropped if it is already selected); in the other direction a total dominating set of the reduced tree dominates all reinserted leaves. Thus \(\gamma_t\) and the support-induced subgraph are unchanged. The diameter is greater than two for \(b=B\) and \(k\ge3\). Any diametral pair can be mapped to surviving leaves by exchanging siblings, preserving the distance. Distances to surviving peripheral leaves equal distances to the old periphery on retained vertices, since a removed peripheral sibling is interchangeable with its survivor. No retained vertex changes eccentricity, by the same replacement of its farthest deleted leaf if needed. Hence \(b,\Delta,k\) are invariant. Conversely, cloned leaves at distance \(B\) do not change these invariants or the periphery count. This inverse follows by the same argument: sibling pairs have distance two, smaller than diameter, and every new leaf is interchangeable with its model for all other distances.

3. **Bound the core size.** In the reduced tree let \(w\) count vertices at distances \(1,\ldots,B-1\), let \(l\) count leaves at \(B\), and let \(p\) count peripheral leaves. The \(l\) parents have distance \(B-1\), the \(p\) parents have distance one, each parent is distinct within its group by sibling deletion, and the two groups are disjoint since \(B>2\). Thus \(l+p\le w\) and \(p(B-1)\le\Delta\); also \(w\le\Delta\), since each contributes at least one. Therefore the core has at most \(2\Delta\) vertices. Every eligible core can be padded to any larger order by duplicating one of its distance-\(B\) leaves, without adding defect or periphery.

4. **Reduce the optimum.** Padding \(W\) gives \(a=B-\Delta_0/(n-2)>B-1\) at the stated orders. Any maximizing tree has \(b=B\) by integrality of vertex distances, and \(\Delta/(n-p)\le\Delta_0/(n-2)\) forces \(\Delta\le\Delta_0\) because \(p\ge2\). Reduce this tree and pad its core with distance-\(B\) leaves only. It has the same defect and no more peripheral vertices than before, so its average cannot drop. The core list therefore includes a representative attaining the global fixed-order maximum, and all its candidates are attainable. Once every core can be padded, at equal defect the smaller \(p\) is at least as good. A larger defect is an integer at least \(\Delta_*+1\), so \((\Delta_*+1)/(n-2)>\Delta_* /(n-p_*)\) exactly when \(n>p_*+\Delta_*(p_*-2)\), proving the eventual form.

## Verification and remaining obligations

Dependency-free JavaScript control: 1176 matched cloned and compressed extremal families across excess 3 through 100, 31968 removed leaves, 11759 exact integer branch-cutoff checks, 18247 labelled trees through order seven with independent brute total domination and all-sources eccentricities, and 4096 seeded extra probes (none attained the envelope for \(k\ge3\), so they add no extremal compression coverage). 1657491 edge entries across all solver calls in 4390 ms on the retained replay; this is not a runtime speedup claim. The general assertion is proved above, not inferred from tests. Next: compute actual \((\Delta_*,p_*)\) for \(k=3\) without exhaustive unrestricted generation, or extend the finite reduction to \(k=2\), where the diametral path can already reach \(B\). No independent referee acceptance, prior formalization replay, prize claim or external submission.

```js
function extend(){const start=Date.now(),S={labelled:0,random:0,eligibleRandom:0,family:0,compressed:0,leavesRemoved:0,glue:0,lex:0,edges:0,robustIndependent:0};const B=k=>k===1?2:k%3===0?10*(k/3)-1:k%3===1?10*((k-1)/3)+3:10*((k-2)/3)+4;
let seed=3847835;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8);
function add(a,u,v){a[u].push(v);a[v].push(u)}
function node(a,u){a.push([]);add(a,u,a.length-1);return a.length-1}
function dist(a,src){const q=[...src],d=Array(a.length).fill(-1);for(const u of src)d[u]=0;for(let i=0;i<q.length;i++)for(const w of a[q[i]])if(d[w]===-1){d[w]=d[q[i]]+1;q.push(w);}return [d,q.at(-1)];}
function dp(a,u,p){let children=a[u].filter(v=>v!==p).map(v=>dp(a,v,u));return [0,1].map(x=>{let s=x,g=Infinity;for(const f of children){let a=f[x],b=f[2+x],m=Math.min(a,b);s+=m;if(Number.isFinite(m))g=Math.min(g,b-m);}return [s+g,s]}).flat()}

function info(a,br=false){const n=a.length, leaf=a.map(v=>v.length===1),support=a.map(v=>v.some(w=>leaf[w])),iso=support.filter((v,i)=>v&&a[i].every(j=>!support[j])).length,f=dp(a,0,-1),g=Math.min(f[0],f[2]),k=g-iso;
 const dx=dist(a,[dist(a,[0])[1]])[0],D=Math.max(...dx),y=dx.indexOf(D),dy=dist(a,[y])[0],P=a.map((_,i)=>i).filter(i=>Math.max(dx[i],dy[i])===D),[d]=dist(a,P),b=Math.max(...d),def=d.reduce((x,t)=>x+(t?B(k)-t:0),0);
 if(br){let bruteD=a.map((_,i)=>Math.max(...dist(a,[i])[0]));if(P.join()!=bruteD.map((x,i)=>x===Math.max(...bruteD)?i:-1).filter(z=>z>=0).join())throw Error('P');let q=a.map(v=>v.reduce((s,x)=>s|(1<<x),0)),best=n;for(let m=1;m<1<<n;m++)if(q.every(x=>m&x)){let z=0;for(let x=m;x;x&=x-1)z++;best=Math.min(best,z);}if(best!==g)throw Error('gamma');S.robustIndependent++;}
 S.edges+=n-1;return {leaf,iso,g,k,D,P,d,b,def};}
function comp(a,f){const keep=new Set(),seen=new Set();for(let i=0;i<a.length;i++){const q=f.leaf[i]&&[0,B(f.k)].includes(f.d[i]);if(!q||!seen.has(a[i][0]))keep.add(i);if(q)seen.add(a[i][0]);}
 const v=[...keep],ix=new Map(v.map((x,i)=>[x,i])),c=v.map(x=>a[x].filter(y=>ix.has(y)).map(y=>ix.get(y))),r=info(c,c.length<=8);
 if(f.b!==r.b||f.D!==r.D||f.g!==r.g||f.iso!==r.iso||f.def!==r.def||v.some((o,i)=>r.d[i]!==f.d[o]))throw Error('invariance');
 if(c.length>2*r.def||r.P.length*(B(r.k)-1)>r.def||a.some((_,i)=>f.d[i]===f.b&&!f.leaf[i]))throw Error('kernel bound');
 S.compressed++;S.leavesRemoved+=a.length-c.length;return {c,r};}
function witness(k){const m=Math.floor(k/3),r=k%3,s=r===0?5*m:r===1?5*m+2:5*m+5,t=r===1?5*m+1:5*m-1;
 let a=[[]],p=[s,s,t].map(l=>{let v=0,Q=[0];for(let i=0;i<l;i++){v=node(a,v);Q.push(v)}return Q});let C=r===1?[0]:[];
 for(let arm=0;arm<3;arm++){let P=p[arm];if(r===1){for(let j=1;j<=m;j++)C.push(P[5*j-Number(arm===2&&j===m)])}else for(let j=arm===2?2:3;j<=P.length-3;j+=5)C.push(P[j]);}
 if(C.length!==k)throw Error('size');const Z=new Set(C.flatMap(v=>a[v].filter(w=>a[w].length!==1)));for(let v of Z)if(a[v].every(w=>a[w].length!==1))node(a,v);return {a,p,t,s};}
let d0={};for(let k=3;k<=100;k++){const {a,p,t,s}=witness(k),w=info(a);if(w.k!==k||w.b!==B(k)||w.P.length!==2)throw Error('witness');if(k<=10)d0[k]={n:a.length,def:w.def};
 for(let j=0;j<12;j++){let b=a.map(v=>[...v]);for(let v of [p[0][s-1],p[1][s-1],p[2][t-1]])for(let i=0,dup=rnd()%19;i<dup;i++)node(b,v);
 const w=info(b),{c,r}=comp(b,w);const u=r.d.indexOf(B(k)),n=b.length;for(let i=c.length;i<n;i++)node(c,c[u][0]);const g=info(c);if(g.g!==w.g||g.iso!==w.iso||g.def!==w.def||g.b!==w.b||g.P.length> w.P.length||g.def*(n-w.P.length)>w.def*(n-g.P.length))throw Error('glue');S.family++;S.glue++;}}
for(let n=3;n<=7;n++)for(let j=0;j<n**(n-2);j++){let q=j,a=Array.from({length:n},()=>[]),d=Array(n).fill(1),v=[];for(let i=0;i<n-2;i++){v.push(q%n);d[q%n]++;q=Math.floor(q/n);}for(let x of v){const y=d.indexOf(1);add(a,x,y);d[y]--;d[x]--;}add(a,d.indexOf(1),d.lastIndexOf(1));const f=info(a,true);S.labelled++;if(f.k>=3&&f.b===B(f.k))comp(a,f);}
for(let j=0;j<4096;j++){const n=8+rnd()%80;let a=Array.from({length:n},()=>[]);for(let i=1;i<n;i++)add(a,i,rnd()%i);const f=info(a);S.random++;if(f.k>=3&&f.b===B(f.k)){S.eligibleRandom++;comp(a,f)}}
for(let d=1;d<=120;d++)for(let p=2;p<=26;p++){const t=p+d*(p-2);for(let n=Math.max(t-1,p+1);n<=t+2;n++){if(((d+1)*(n-p)>d*(n-2))!==(n>t))throw Error('lex');S.lex++;}}
return {S,d0,ms:Date.now()-start}}
console.log(extend());
```
