# Erdős #708: the exact semiprime extremum with large-prime-covered witness groups

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT. Recorded 2026-12-07T04:33:48.741Z (UTC, not notarized).

## Precise scope

Let A be a set of n distinct semiprimes, including possible squares, and I a positive interval of M=max(A) consecutive integers. Write τ for the minimum number of distinct interval integers whose product is divisible by the product of A. Assign each source one multiple in I; form a group for each distinct assigned integer. The groups overlap when a prime occurs in the sources assigned to both. A prime is **large** if its square exceeds M.

Assume some assignment has the following property: within each connected overlap component, either there are at most two groups, or **every group contains an assigned source with a large prime factor**. A single large prime may serve every group. No bound on component size or overlap shape is imposed. For n≥33 the maximum τ on this domain is exactly

`2n − D* + 1, where D* is the least D with F(D)=floor(D(D+1)/6) ≥ n.`

At n=1,000,000 it is 1,997,552 on this domain. This is a restricted result, not a solution of [Erdős Problem #708](https://www.erdosproblems.com/708) for unrestricted sources, or even for every semiprime input.

## Constructive saving and an incidence bound

Use the [previous selection lemma](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md). In one component with h primary integers let c_p be the lesser of aggregate primary valuation supply and total valuation demand for p, plus one if p is promoted. Promotion is only for a small prime with demand at least three and primary supply one; a chosen multiple of its square supplies the added effective unit. Write D0=Σc_p. The lemma supplies an integer saving s≥h with D0≤s+h; choose the better of primary-only individual-group savings and aggregate capped coverage with promotions. Selection cost is at most the number of covered valuation units minus s. The sets of demanded primes of different components are disjoint, so one can select the union and then fill any missing valuation, with at most 2n−Σs total integers. There are enough interval multiples because the number of sources ≤M divisible by each prime power is at most its count on a length-M interval.

Let k count high-demand small primes (demand at least 3), ℓ the other small primes, and b large primes. Put W=2k+ℓ+b. For every demanded prime p let I_p be the set of groups in which p occurs in assigned sources, r_p=|I_p|, and for high-demand p let ε_p indicate whether p² is a source in the component. Every group in I_p contributes to primary valuation and to demand; the source p² adds one to both totals. Thus c_p≥r_p+ε_p for high-demand p, and c_p≥r_p for all primes. Also c_p≥2 for high-demand small primes and ≥1 otherwise. Consequently with E=Σ_(q large)(r_q−1) and A_h=Σ_(p high)(c_p−2), one has **W+E+A_h≤D0**.

Let g be the number of groups covered by large primes, i.e. the cardinality of the union of the large-prime I_q. Fix one high-demand small prime p. At least g−r_p of the covered groups are outside I_p. A large prime q that meets I_p covers at most r_q−1 of those outside groups. A large q disjoint from I_p covers r_q, and p q cannot be a source. Counting the outer union by this sum shows that at least g−r_p−E large-prime pairs with p are missing. The absence of the square contributes another 1−ε_p. Thus the actual number of missing pairs and squares counted at p is at least g+1−c_p−E. Summing over high-demand small primes involves no duplicate counting: every counted mixed pair has one unique small prime and every square its own prime.

## Cancellation of overlap costs

The naive ceiling on distinct sources is binom(k+1,2)+kb+2ℓ: there are no large-large sources and every low-demand small prime contributes at most two incidences. For k≥1 subtract all the preceding omissions:

`m ≤ kW − (3k²−k)/2 − (k−2)ℓ − k(g−1) + kE + A_h`
`  ≤ k(D0−g+1) − (3k²−k)/2 − (k−2)ℓ,`

using E+A_h≤D0−W and k≥1. For k≥2 the ℓ term is nonpositive; maximizing the integer quadratic gives m≤F(D0−g+1)≤F(s+h−g+1). For k=1 the bound is m≤D0−g+ℓ. The covered union has size g≤Σ_q r_q=b+E, so ℓ≤D0−g, giving m≤2(s+h−g). For k=0 the same follows from m≤2ℓ. Therefore **every component**, regardless of overlap shape, satisfies the local deficit formula

`m ≤ max(2(s+h−g), F(s+h−g+1)).`

When g=h the group cost disappears entirely. The shared large prime's excess valuation, which might look like a loss in the incidence argument, is charged exactly to budget slack. This is why large primes do not need to be exclusive to groups.

## Global maximum

For h≤2 keep the [earlier exact two-group envelope](https://github.com/onethewar/sluts/blob/409957c136d054859d53471890f36a171adee011/proofs/restricted-results/erdos-708-exact-two-group-overlap-2026-12-06.md). It gives F(s+1) for s≥12 and the ceilings C(1),...,C(11)=1,3,6,10,12,16,18,20,22,25,29. For h≥3 with g=h the new bound is F(s+1) for s≥9. Below 9 take the minimum of 2s and the old primary-only ceiling (s−h+1)(s−h+2)/2+h−1; this is no more than C(s). The same envelope is thus valid without limiting h.

For completeness it merges as follows. If some part x≥12, q(x)=(x+1)(x+2)/6. For y<12 the increment q(x+y)−q(x)≥8y/3≥C(y), and for y≥12 the increment is at least q(y) since their difference is (2xy−2)/6. Taking floors preserves the required integer gain. If all parts are below 12, total S at least 13 gives n≤8S/3≤q(S). If S≤12, the exact integer recurrence in the replay gives a maximum 32 even when size 12 is allowed at its ceiling F(13)=30. Thus n≥33 implies n≤F(S+1) and τ≤2n−D*+1.

For equality combine the [credited split-band CRT lower bound](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved) (erdos-sweep and Sanjay Keerthan) with its exact n parameterization recorded in the previous [prime-disjoint proof](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md). Those lower examples require one group and belong to the new domain. The new contribution here is the upper bound. No priority or external peer review claimed.

## Executed checks

- BEFORE → AFTER: every component at most two groups → arbitrary size when each group in larger components contains an assigned large-prime source; the exact value is unchanged. The finer local bound measures groups not covered by large primes, not the raw number of overlap groups.
- 352/352 literal CRT covers with 3–24 overlapping groups, including 256/256 n≥33 examples. Of these, 176 examples have just one large prime shared by all groups and no exclusive large prime anywhere; all source witnesses there are forced by the interval and the source. Thus these genuinely lie outside the earlier two-group scope, not merely under a different choice of witnesses. The largest fixture has 120 sources. Across the two suites: 18,758 assigned sources, 4,752 groups, 944,332 prime-valuation calls, 17,132 filler scans and 20,316 selected witnesses. Measured final subruns 0.780 s and 0.469 s.
- 262,106 private-anchor support cases / 786,318 budget inequalities; 23,552 mixed support unions / 141,312 overlap inequalities and 318,896 mixed support intersections. Checks measured 0.622 s and 0.349 s. Partition check: 251,937 component ceiling controls and 261,440 mergers, 0.085 s. These finite controls are separate from the analytic proof.
- RESIDUAL: unrestricted semiprime components with uncovered groups remain; arbitrary factorizations, small-n envelope and general problem remain open here. No prize submission or payment.

Save as `replay.js` and run `node replay.js`. No dependencies.
```js
const F=d=>Math.floor(d*(d+1)/6), S=a=>a.reduce((x,y)=>x+y,0);
const mod=(x,n)=>(x%n+n)%n, vp=(x,p)=>{let a=0;while(x%p===0n){x/=p;a++}return a;};
let divs=0;
function isPrime(x){for(let d=2;d*d<=x;d++){divs++;if(x%d===0)return false}return x>=2}
function inv(a,m){let x=mod(a,m),y=m,r=1n,s=0n;while(y){const q=x/y;[x,y]=[y,x%y];[r,s]=[s,r-q*s]}if(x!==1n)throw Error("inverse");return mod(r,m)}
function crt(A){let x=0n,w=1n;for(const [r,m] of A){x+=w*mod((r-x)*inv(w,m),m);w*=m}return x===0n?w:x}
function verifyProfiles(){
 const T=Date.now();let count=0,edges=0,extra=0;
 for(let h=2;h<=16;h++)for(let mask=1;mask<2**h;mask++)for(let sq=0;sq<=1;sq++){
  const active=Array.from({length:h},(_,j)=>(mask>>j)&1),r=S(active), min=Math.max(2,r+sq);
  let missing=1-sq;
  for(let j=0;j<h;j++){edges++;if(!active[j])missing++}
  for(let c=min;c<=min+2;c++){extra++;if(missing+c-2<h-1)throw Error("anchor budget")}
  count++;
 }
 return {count,edges,extra,ms:Date.now()-T}
}
function literal(){
 const T=Date.now(), P=Array.from({length:501},(_,i)=>5000+i).filter(isPrime).map(BigInt), Q=Array.from({length:601},(_,i)=>6100+i).filter(isPrime).map(BigInt);
 let cases=0,atoms=0,slots=0,choices=0,fill=0,exceptions=0,different=0,eligible=0,maxh=0,valid=0,largestN=0,primeLoops=0;
 for(let h=3;h<=24;h++)for(let t=0;t<8;t++){
  const style=t%2, extra=Math.floor(t/2), loc=P.slice(extra,extra+h), edge=P.slice(extra+h,extra+h+(style?h-1:1)), anchor=Q.slice(extra,extra+h);
  const P0=loc.concat(edge,anchor), index=new Map(P0.map((p,i)=>[p,i]));
  const X=[0n];for(let i=1;i<h;i++)X.push(X.at(-1)+(style?edge[i-1]:edge[0]));
  const A=[], by=Array.from({length:h},()=>[]);
  function arm(j,a,b){const prod=a*b;if(a>b)[a,b]=[b,a];A.push([prod,a,b,j]);by[j].push([a,b]);}
  for(let i=0;i<h;i++){
   const a=loc[i];arm(i,a,a);arm(i,a,anchor[i]);
   if(style){if(i)arm(i,a,edge[i-1]);if(i+1<h)arm(i,a,edge[i]);}
   else arm(i,a,edge[0]);
   if(extra>0&&i%extra===0)arm(i,anchor[i],style?edge[Math.min(i,h-2)]:edge[0]);
  }
  const M=A.reduce((m,x)=>x[0]>m?x[0]:m,0n);if(new Set(A.map(x=>x[0])).size!==A.length||X.at(-1)>=M)throw Error("fixture");
  const rows=[];
  for(let i=0;i<h;i++){const z=loc[i],q=anchor[i];rows.push([z*z-X[i],z*z*z],[q-X[i],q*q]);}
  for(let j=0;j<edge.length;j++){const p=edge[j];rows.push([p*p-X[style?j:0],p*p*p]);}
  const L=crt(rows);
  const demands=P0.map(()=>0), grp=Array.from({length:h},()=>P0.map(()=>0));
  for(const [q,a,b,j] of A){
   if((L+X[j])%q)throw Error("assignment");atoms++;
   for(const p of [a,b]){demands[index.get(p)]++;grp[j][index.get(p)]++;}
  }
  for(const [i,p] of anchor.entries()){
   const a=index.get(p);if(p*p<=M||!grp[i][a]||grp.some((g,j)=>j!==i&&g[a]))throw Error("exclusive large");
  }
  const val=x=>P0.map(p=>{primeLoops++;return vp(L+x,p)}), primary=X.map(val);
  const d0=demands.map((d,j)=>Math.min(d,S(primary.map(x=>x[j])))), k0=[];
  let k=0,ell=0,b=0;
  for(let j=0;j<P0.length;j++){
   const p=P0[j];if(p*p>M)b++;
   else if(demands[j]>=3){k++;if(d0[j]===1)k0.push(j);}
   else ell++;
  }
  const W=2*k+ell+b,D0=S(d0)+k0.length; if(W>D0)throw Error("minimal slots");
  const s0=S(grp.map((g,i)=>S(g.map((d,j)=>Math.min(d,primary[i][j])))-1)),s=Math.max(s0,D0-h);
  let savedExtra=0;
  for(let j=0;j<P0.length;j++){
   const p=P0[j];if(p*p>M||demands[j]<3)continue;
   let miss=0;for(const q of anchor)if(!A.some(z=>z[0]===p*q))miss++;
   if(!A.some(z=>z[0]===p*p))miss++;
   if(miss+d0[j]+Number(k0.includes(j))-2<h-1)throw Error("local debit");
   savedExtra+=miss;
  }
  if(savedExtra<k*(h-1)-(D0-W)||A.length>Math.max(2*s,F(s+1)))throw Error("component");
  if(s+h>0&&F(s+h)>Math.max(2*s,F(s+1)))different++;
  let all=new Set(X);
  if(s0<=D0-h)for(const j of k0){const x=mod(-L,P0[j]**2n);if(x>=M||X.includes(x))throw Error("promotion");all.add(x);choices++;}
  let av=P0.map(()=>0);
  const add=x=>val(x).forEach((z,j)=>{av[j]+=z});
  for(const x of all)add(x);
  for(let j=0;j<P0.length;j++)for(let x=mod(-L,P0[j]);av[j]<demands[j]&&x<M;x+=P0[j]){
   fill++;if(!all.has(x)){all.add(x);add(x)}
  }
  const selected=[...all].reduce((r,x)=>r*(L+x),1n),target=A.reduce((r,z)=>r*z[0],1n);
  if(selected%target||all.size>2*A.length-s)throw Error("literal");
  if(A.length>=33){eligible++;let D=1;while(F(D)<A.length)D++;if(all.size>2*A.length-D+1)throw Error("exact upper");}
  maxh=Math.max(maxh,h);largestN=Math.max(largestN,A.length);cases++;slots+=h;valid+=all.size;
 }
 return {cases,atoms,slots,choices,fill,different,eligible,maxh,valid,largestN,primeLoops,divs,ms:Date.now()-T}
}
function partition(){
 const T=Date.now(),C=[0,1,3,6,10,12,16,18,20,22,25,29],E=[0];
 for(let s=1;s<=12;s++){let v=0;for(let j=1;j<=s;j++)v=Math.max(v,(j>=12?F(j+1):C[j])+E[s-j]);E[s]=v}
 if(E[12]!==32)throw Error("cutoff");
 let count=0,paths=0;
 for(let s=1;s<=4096;s++){
  if(s>=9&&F(s+1)<2*s)throw Error("floor");
  for(let h=3;h<=s&&h<=64;h++){
   const v=Math.min(Math.max(2*s,F(s+1)),(s-h+1)*(s-h+2)/2+h-1);if(s<12&&v>C[s])throw Error("small");count++;
  }
  if(s>=12)for(let y=1;y<=64;y++){
   if(F(s+y+1)-F(s+1)<(y<12?C[y]:F(y+1)))throw Error("merge");paths++;
  }
 }
 return {E,C,count,paths,ms:Date.now()-T}
}
function sharedLarge(){
 const T=Date.now(),P=Array.from({length:501},(_,i)=>5000+i).filter(isPrime).map(BigInt),Q=Array.from({length:601},(_,i)=>6100+i).filter(isPrime).map(BigInt);
 let count=0,groups=0,eligible=0,atoms=0,witness=0,promotion=0,scan=0,primeLoops=0,largestN=0,lowerPairs=0;
 for(let h=3;h<=24;h++)for(let t=0;t<8;t++){
   const q=Q[t],A=[],Q0=P.slice(t,t+2*h).concat([q]),Ix=new Map(Q0.map((p,i)=>[p,i])),d=Q0.map(()=>0);
   function arm(j,a,b){A.push([a*b,j,a,b]);d[Ix.get(a)]++;d[Ix.get(b)]++;}
   const X=Array.from({length:h},(_,i)=>BigInt(i)*q);
   let rows;
   for(let i=0;i<h;i++){
     const a=Q0[2*i],b=Q0[2*i+1];
     arm(i,a,a);arm(i,a,q);arm(i,a,b);
     if(t&1){arm(i,b,b);arm(i,b,q)}

   }
   const M=A.reduce((m,z)=>z[0]>m?z[0]:m,0n);for(let i=0;i<h;i++)X[i]+=M/2n;rows=[[q-X[0],q*q]];for(let i=0;i<h;i++)for(const p of Q0.slice(2*i,2*i+2))rows.push([p*p-X[i],p*p*p]);const L=crt(rows);
   if(q*q<=M||X.at(-1)>=M||new Set(A.map(a=>a[0])).size!==A.length)throw Error("shared fixture");
   const group=X.map(()=>Q0.map(()=>0)),pairs=new Set(A.map(a=>a[0]));
   for(const [a,i,p,q] of A){if((L+X[i])%a||X[i]>=a||X[i]+a<M)throw Error("forced assignment");group[i][Ix.get(p)]++;group[i][Ix.get(q)]++;atoms++;}
   const val=x=>Q0.map(p=>{primeLoops++;return vp(L+x,p)}), pv=X.map(val), d0=d.map((e,j)=>Math.min(e,S(pv.map(p=>p[j]))));
   if(group.some(g=>g.at(-1)<1)||d0.at(-1)!==h)throw Error("large sharing");
   let k=0,l=0,missing=0;const K=[];
   for(let j=0;j<Q0.length-1;j++){
    const p=Q0[j];if(p*p>M)throw Error("bands");
    if(d[j]<3){l++;continue}k++;
    if(d0[j]===1)K.push(j);
    if(!pairs.has(p*q))missing++;if(!pairs.has(p*p))missing++;
   }
   const W=2*k+l+1,D0=S(d0)+K.length,E=h-1;
   const s0=S(group.map((g,i)=>S(g.map((v,j)=>Math.min(v,pv[i][j])))-1)),s=Math.max(s0,D0-h);
   if(W+E>D0||missing<k*(h-1-E)-(D0-W-E)||A.length>Math.max(2*s,F(s+1)))throw Error("shared anchor bound");
   const all=new Set(X);if(s0<=D0-h)for(const j of K){const x=mod(-L,Q0[j]**2n);if(x>=M||all.has(x))throw Error("promotion");all.add(x);promotion++;}
   const av=Q0.map(()=>0),add=x=>val(x).forEach((u,j)=>av[j]+=u);
   for(const x of all)add(x);
   for(let j=0;j<Q0.length;j++)for(let x=mod(-L,Q0[j]);av[j]<d[j]&&x<M;x+=Q0[j]){
    scan++;if(!all.has(x)){all.add(x);add(x)}
   }
   const selected=[...all].reduce((r,x)=>r*(L+x),1n),target=A.reduce((r,z)=>r*z[0],1n);
   if(selected%target||all.size>2*A.length-s)throw Error("literal shared");
   if(A.length>=33){eligible++;let D=1;while(F(D)<A.length)D++;if(all.size>2*A.length-D+1)throw Error("exact upper");}
   count++;groups+=h;witness+=all.size;largestN=Math.max(largestN,A.length);
 }
 return {count,groups,eligible,atoms,witness,promotion,scan,primeLoops,largestN,divs,ms:Date.now()-T}
}
function unionControls(){
 const T=Date.now();let state=7184241, checks=0,intersections=0,groupScans=0, inequalities=0;
 const rng=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(n*state/4294967296)};
 for(let h=2;h<=24;h++)for(let i=0;i<1024;i++){
  const B=Array.from({length:1+rng(2*h)},()=>1+rng(2**h-1));
  const union=B.reduce((a,b)=>a|b,0),E=B.reduce((e,b)=>e+b.toString(2).replace(/0/g,"").length-1,0);
  const P=1+rng(2**h-1),r=P.toString(2).replace(/0/g,"").length;
  const g=union.toString(2).replace(/0/g,"").length, outside=(union&~P).toString(2).replace(/0/g,"").length;
  let n=0;for(const q of B){intersections++;n+=Number(!(P&q));}
  if(outside>n+E||g-r>outside)throw Error("union incidence");
  for(let sq=0;sq<2;sq++)for(let c=Math.max(2,r+sq);c<=Math.max(2,r+sq)+2;c++){
   inequalities++;if(n+1-sq+c-2+E<g-1)throw Error("reduced provenance")
  }
  checks++;
 }
 return {checks,intersections,inequalities,ms:Date.now()-T}
}

const counts={privateProfile:verifyProfiles(),privateLarge:literal(),partition:partition(),sharedLarge:sharedLarge(),union:unionControls()};
if(counts.privateLarge.cases!==176||counts.sharedLarge.count!==176||counts.sharedLarge.eligible!==128||counts.privateProfile.count!==262106||counts.union.inequalities!==141312)throw Error("result mismatch");
console.log(JSON.stringify(counts,null,2));
```
