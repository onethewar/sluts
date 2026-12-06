# Erdős #708: exact extremum when witness overlap components have at most two groups

Founding research direction: BUGZ. AI-assisted derivation and verification: ChatGPT. Recorded 2026-12-06T22:59:46.343Z (UTC, not notarized).

## Statement

Let A be a set of n distinct semiprimes, including possible squares, and let I be any positive interval of length M=max(A). Write τ for the minimum number of distinct integers of I whose product is divisible by the product of A. Assign each source a multiple in I and group sources assigned to the same integer. Make two groups adjacent if a prime occurs in the assigned sources of both. Assume there exists an assignment for which each component has at most two groups. For every **n≥33**, the maximum of τ on this domain is

`2n − D* + 1`, where `D* = min{D : floor(D(D+1)/6) ≥ n}`

At n=1,000,000 this closes the previous one-unit gap: the maximum is 1,997,552, not merely at most 1,997,553. This is a restricted result, not a solution of [unrestricted Erdős #708](https://www.erdosproblems.com/708).

## Constructive cover and accounting

First coalesce any paired component if one primary integer is a multiple of all its sources. This changes no prime set of another component and never creates overlap with one. A remaining pair has neither primary capable of covering all its sources. Use the [previous selection and promotion argument](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md): let m count sources of one component, h count its groups, C be the sum over primes of capped primary supply, and k0 count the promoted primes (small, demand at least three, primary supply one). Set D0=C+k0. The integer saving s is the larger of the primary-only sum of individual savings and D0−h. Thus s≥h and D0≤s+h. Add the chosen carriers and fill remaining deficiency one unit at a time; on disjoint demanded prime sets the savings sum to give τ≤2n−S, where S=Σs. The old selection argument handles carriers shared between components without charging them twice.

Call a prime small if p²≤M. Let k count small primes with total demand at least three, ℓ the other demanded small primes, and b demanded large primes. Then 2k+ℓ+b≤D0. Two large primes cannot form a source, and at most 2ℓ sources meet low-demand small primes. Hence for any integer budget D≥2k+ℓ+b, the source count is at most max(2D,F(D)), with F(D)=floor(D(D+1)/6), as shown in the previous proof. In particular, if k≥2 the more precise bound is

`m ≤ kD − (3k² − k)/2 − (k − 2)ℓ`.

This uses only the distinct-source count, not an assumption that the bound is attained.

## A reduced two-group component saves the missing slot

For a remaining pair with s≥12, put D=s+2 (so D≥14). We prove m≤F(D−1). If 2k+ℓ+b≤D−1, use the preceding bound with D−1 and F(D−1)≥2(D−1). Otherwise 2k+ℓ+b=D=D0. If k≤1, 2D≤F(D−1). For k=2 or 3 the respective bounds 2D−5 and 3D−12 are at most F(D−1) for D≥14. Hence below assume k≥4.

In the equality of valuation budgets, every prime uses precisely its minimal effective allowance: two units for a high-demand small prime and one for every other prime. Any prime shared between the two groups supplies at least two capped valuation units. Thus every shared prime is high-demand small. Its square cannot belong to A for this component: the square in one primary and divisibility by the prime in the other imply three capped units. Denote by a and c the high-demand counts exclusive to the first and second group, by t the shared count (so t≥1), and by x and y the large counts exclusive to the first and second group.

If ℓ≥2 the penalty (k−2)ℓ≥k suffices, giving m≤k(D−1)−(3k²−k)/2≤F(D−1). Take ℓ=0 or 1. If both groups contain an exclusive prime among the high-demand and large types, the distinct forbidden high-type sources comprise t shared squares plus ac+ay+cx products between exclusives. Except when b=0 with a,c>0, the loss is at least k: if a=c=0 it is t=k; if exactly one of a,c vanishes, the opposite group has an exclusive large prime; if a,c≥2 use ac≥a+c; if both are positive and one is one, any exclusive large prime supplies the one further loss required. In the exception b=0, m≤binom(k+1,2)+2ℓ. If ℓ=0, this is at most F(D−1) for k≥5 by D≥2k and k(k−5)≥0; k=4 follows from D≥14. If ℓ=1 then D=2k+1≥14, so k≥7, and F(2k)≥binom(k+1,2)+2. This finishes the case of two exclusive high-or-large supports.

Otherwise a group carries no exclusive high-demand or large prime. If it carries no exclusive low-demand prime either, all its sources are between distinct shared primes, and all divide the other primary. That would already have been coalesced. Thus ℓ=1, and that unique low-demand prime is exclusive to this group. If t≥2, the penalty k−2 and two omitted squares give a loss of k. If t=1, the low prime can be paired only with the one shared prime; it cannot be a square since the low prime uses exactly one capped unit. The generic allowance of two low-demand sources must drop to one, adding the second unit of loss. In both cases m≤F(D−1), as required.

## Merging the component bounds

For a single group use the published bound B(s)=min(s(s+1)/2,max(2s+2,F(s+1))). Use that same bound as a combined ceiling for paired components with s≥12, since m≤F(s+1) and the primary-only pair-count bound is also at most s(s+1)/2. For paired components with 2≤s<12 use [the earlier two-group bound](https://github.com/onethewar/sluts/blob/825f854203c65824aa5f56d7a14c0c36802ecfb9/proofs/restricted-results/erdos-708-bounded-overlap-exact-top-points-2026-12-06.md):

`U(s,2) = min(s(s−1)/2 + 1, max(2(s+2), F(s+2)) − [s≥10])`.

Let C(s) be the larger of B(s) and U(s,2) where both apply, otherwise B(s). For s≥12 it equals F(s+1); for s=1,…,11 it is 1,3,6,10,12,16,18,20,22,25,29, each at most 8s/3.

For q(z)=(z+1)(z+2)/6, start with any part x≥12. The increment q(x+y)−q(x) is y(2x+y+3)/6, at least 8y/3 for smaller parts; for y≥12 it is at least q(y) since the difference is (2xy−2)/6. Taking floors loses no integer unit in these comparisons, so repeated merging proves n≤F(S+1). If all parts are below 12 and S≥13, then n≤8S/3≤q(S), again giving the desired floor. For S≤12 the exact finite recurrence E(0)=0, E(S)=max_{1≤s≤S}(C(s)+E(S−s)) gives E(1),…,E(12)=1,3,6,10,12,16,18,20,22,26,29,32. Hence n≥33 forces S≥D_*−1 in all cases.

For the matching lower bound use the [credited split-band CRT construction](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved), with the [exact n parameterization](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md) already recorded. Those examples need only one group and are therefore admissible here. The new contribution is the matching upper bound for reduced pairs, not the lower construction.

## Verification and limits

The supplied replay passed 1,164/1,164 literal cover products, including 83 with original two-group overlap, and 109/109 instances in the final n≥33 domain. Coalesced 15 component pairs; 64 reduced pairs reached the strengthened high-saving gate. It also rechecked 45 exact lower fixtures, 119,860 eligible abstract prime-support profiles (out of 124,700 enumerated, budgets 14–32), and 1,024/1,024 integer partition budgets with 524,800 transitions. The profile test builds the allowed high-high and high-large edges explicitly, so the numerical check does not merely reevaluate the lost-edge formula. Counts overlap across suites where noted. Total 1.732 s, including 0.641 s for the profile loop; 48,483 source assignments, 35,413 original groups, 1,485 components, 96 promotions, 18,948 fill scans, 3,992,107 lower-fixture progression visits, and 6,303 trial-divisibility operations. These are local checks, not an externally refereed or formally verified proof.

Residual: the present proof does not settle every n below 33, overlap components of three or more groups, or sources of arbitrary factorization. The earlier n=30 exact point remains. No prize submission or payment.

Save the following, unchanged, as `replay.js` and run `node replay.js`.

```js

const T=Date.now(); let state=708261630,sourceCount=0,groupCount=0,compCount=0,upperCases=0,exactCases=0,paired=0,overlap=0,disjointMulti=0,progressions=0,promotions=0,fillScans=0,partitionChecks=0,partitionPairs=0,primality=0,sharedSelections=0;
const rng=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(n*state/4294967296);};
const vp=(x,p)=>{let e=0;while(x%p===0n){x/=p;e++;}return e;};
const V=n=>Array(n).fill(0),S=x=>x.reduce((a,b)=>a+b,0),plus=(a,b)=>a.map((x,i)=>x+b[i]);
const cap=(a,b)=>a.map((x,i)=>Math.min(x,b[i]));
const mx=(x)=>Math.max(...x), md=(a,m)=>((a%m)+m)%m;
function inv(a,m){let p=m,q=md(a,m),v=0n,w=1n;while(q){const k=p/q;[p,q]=[q,p-k*q];[v,w]=[w,v-k*w];}if(p!==1n)throw Error("inverse");return md(v,m);}
function crt(rows){let z=0n,M=1n;for(const [x,m] of rows){z+=M*md((x-z)*inv(M,m),m);M*=m;}return z+M;}

const f=D=>Math.floor(D*(D+1)/6), raw=D=>Math.max(2*D,f(D)), cap1=s=>Math.min(s*(s+1)/2,raw(s+1));
const U=(s,h)=>Math.min((s-h+1)*(s-h+2)/2+h-1,raw(s+h)-(h>=2&&s+h>=12?1:0));
let two=0,localNew=0,strictTwo=0,reduced=0,coalesced=0,newDomain=0,largeReduced=0;
function cutoff(n){let x=Math.floor((Math.sqrt(24*n+1)-1)/2);while(f(x)<n)x++;while(f(x-1)>=n)x--;return x;}
function primal(p){for(let d=2;d*d<=p;d++){primality++;if(p%d===0)return false;}return true;}
function totalCaps(P,A,L,slots){
 const M=mx(A), v=A.map(a=>P.map(p=>vp(BigInt(a),p))), need=v.reduce(plus,V(P.length)), G0=new Map(), assigned=new Map();
 for(let i=0;i<A.length;i++){const q=BigInt(A[i]),start=Number(md(-L,q)),x=slots?slots[i]:start+A[i]*rng(1+Math.floor((M-1-start)/A[i]));if(x<0||x>=M||(L+BigInt(x))%q)throw Error("witness");if(!G0.has(x)){G0.set(x,V(P.length));assigned.set(x,[]);}assigned.get(x).push(A[i]);G0.set(x,plus(G0.get(x),v[i]));sourceCount++;}
 const G=[...G0.entries()], pa=G.map((_,i)=>i), first=V(P.length).map(()=>-1);
 function root(i){return i===pa[i]?i:(pa[i]=root(pa[i]));}
 G.forEach(([x,d],i)=>d.forEach((v,j)=>{if(!v)return;if(first[j]<0)first[j]=i;else pa[root(i)]=root(first[j]);}));
 const B=new Map();G.forEach((x,i)=>{const r=root(i);if(!B.has(r))B.set(r,[]);B.get(r).push(x);});
 groupCount+=G.length;compCount+=B.size;const h=Math.max(...[...B.values()].map(B=>B.length));if(h===1&&B.size>1)disjointMulti++;if(h>1)overlap++;
 const at=x=>P.map(p=>vp(L+BigInt(x),p)), all=new Set();let saving=0;
 for(let B0 of B.values()){
  if(B0.length===2){const sources=B0.flatMap(([x])=>assigned.get(x));const pivot=B0.find(([x])=>sources.every(a=>(L+BigInt(x))%BigInt(a)===0n));if(pivot){B0=[[pivot[0],B0.map(r=>r[1]).reduce(plus,V(P.length))]];coalesced++;}else reduced++;}
  const K=B0.map(x=>x[0]), d=B0.map(x=>x[1]).reduce(plus,V(P.length)), supplies=K.map(at).reduce(plus,V(P.length));
  let budget=S(cap(d,supplies)), prim=B0.reduce((z,[x,e])=>z+S(cap(e,at(x)))-1,0), ids=new Set(K), hits=0;
  for(let j=0;j<P.length;j++)if(d[j]>=3&&supplies[j]===1&&P[j]*P[j]<=BigInt(M)){
   const x=Number(md(-L,P[j]*P[j]));if(x>=M||K.includes(x))throw Error("bad promotion");
   ids.add(x);hits++;promotions++;
  }
  budget+=hits;
  let s=Math.max(prim,budget-B0.length);
  if(prim>budget-B0.length)ids=new Set(K);
  if(S(cap(d,[...ids].map(at).reduce(plus,V(P.length))))-ids.size<s)throw Error("coverage");
  if(S(d)/2>U(s,B0.length)||s<B0.length)throw Error("component");if(B0.length>=2&&s+B0.length>=12)localNew++;
  if(B0.length===2&&s>=12){largeReduced++;if(S(d)/2>f(s+1))throw Error('reduced budget');}
  if(B0.length===1&&S(d)/2>cap1(s))throw Error("single group");
  for(const x of ids){if(all.has(x))sharedSelections++;all.add(x);}saving+=s;
 }
 if(6*A.length>saving*saving+Math.max(24,3*h+2)*saving)throw Error("overlap bound");
 if(A.length>=25&&f(saving+h)<A.length)throw Error("partition cover");
 if(h===2){two++;if(A.length>=30&&f(cutoff(A.length))===A.length){strictTwo++;if(saving<cutoff(A.length)-1)throw Error("top-point exact domain");}}
 if(h<=2&&A.length>=33){newDomain++;if(saving<cutoff(A.length)-1)throw Error('exact extended domain');}
 let av=[...all].map(at).reduce(plus,V(P.length));
 for(let j=0;j<P.length;j++)for(let x=Number(md(-L,P[j]));av[j]<need[j]&&x<M;x+=Number(P[j])){
  fillScans++;if(!all.has(x)){all.add(x);av=plus(av,at(x));}}
 const a=A.reduce((n,v)=>n*BigInt(v),1n),c=[...all].reduce((n,v)=>n*(L+BigInt(v)),1n);
 if(c%a||all.size>2*A.length-saving)throw Error("literal cover");
 upperCases++;return {h,saving,cover:all.size};
}
const P=[2,3,5,7,11,13,17,19,23,29,31,37].map(BigInt), base=P.flatMap((q,i)=>P.slice(i).map(r=>Number(q*r)));
for(let r=0;r<1000;r++){
 const n=4+rng(70),a=[];while(a.length<n){const x=base[rng(base.length)];if(!a.includes(x))a.push(x);}
 totalCaps(P,a,BigInt(rng(1000000)+1),null);
}
const band0=Array.from({length:251},(_,i)=>5000+i).filter(primal),band1=Array.from({length:251},(_,i)=>5750+i).filter(primal);
const nvals=[...new Set([25,26,27,29,30,31,34,35,36,50,61,74,91,100,122,137,150,180,200,225,251,300,...Array.from({length:26},(_,i)=>f(i+13))])];
for(const n of nvals){
 const D=cutoff(n),k=Math.floor((D+2)/3),h=D-2*k,small=band0.slice(0,k),large=band1.slice(0,h);
 if(small.length!==k||large.length!==h||f(D)!==k*(k+1)/2+k*h)throw Error("integer optimum");
 const A=small.flatMap((q,i)=>small.slice(i).map(r=>q*r)).concat(large.map(q=>q*small[0]));
 for(let i=1;i<k&&A.length<n;i++)for(const r of large){if(A.length===n)break;A.push(small[i]*r);}
 if(A.length!==n||new Set(A).size!==n)throw Error("fill");
 const M=mx(A),left=Math.floor(M/2),right=M-left-1,P=small.concat(large).map(BigInt),rows=P.map((q,i)=>{
  if(i<k)return [q*q,q*q*q];const Q=q*q;
  for(let t=1n;t<q;t++){const d=Q-t*q;if(d>BigInt(right)&&Q-d>BigInt(left))return [t*q,Q];}
  throw Error("no large square gap");
 });
 const U=crt(rows),L=U-BigInt(left),seen=new Set();
 for(let i=0;i<P.length;i++){
  const p=P[i];if(vp(U,p)!==(i<k?2:1))throw Error("hub valuation");
  const pp=p*p,q=Number(md(-L,pp));if(i<k?q!==left||q+Number(pp)<M:q<M)throw Error("extra square");
  for(let j=Number(md(-L,p));j<M;j+=Number(p)){progressions++;if(j===left)continue;if(seen.has(j))throw Error("multiple distinct prime carrier");seen.add(j);}
 }
 const test=totalCaps(P,A,L,A.map(()=>left));if(test.h!==1||test.cover!==2*n-D+1)throw Error("exact lower");exactCases++;
}
for(let r=0;r<30;r++){
 const h=2+r%3,w=4+r%3,primes=band0.slice(0,h*w).map(BigInt),rows=primes.map((p,i)=>[p*p-BigInt(Math.floor(i/w)),p*p*p]),L=crt(rows),A=[],anchors=[];
 for(let t=0;t<h;t++){const Q=primes.slice(t*w,t*w+w);for(let j=0;j<w;j++)for(let k=j;k<w;k++){A.push(Number(Q[j]*Q[k]));anchors.push(t);}}
 const r0=totalCaps(primes,A,L,anchors);if(r0.h!==1)throw Error("disjoint CRT");
}

for(let r=0;r<24;r++){
 const P0=[11n,13n,17n,19n],P1=[23n,29n,31n,37n],P=P0.concat(P1),offset=11n;
 const L=crt(P0.map(q=>[q===offset?-offset:q,q*q]).concat(P1.map(q=>[q*q-offset,q*q*q]))),A=[],X=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){A.push(Number(P0[i]*P0[j]));X.push(0);}
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){A.push(Number(P1[i]*P1[j]));X.push(Number(offset));}
 if(totalCaps(P,A,L+BigInt(r)*P.reduce((a,p)=>a*p*p*p,1n),X).h!==1)throw Error("forced shared carrier");
}
if(sharedSelections<24)throw Error("shared carrier stress");

for(let r=0;r<64;r++){
 const p=11n,Q0=band0.slice(0,3+r%6).map(BigInt),Q1=band1.slice(0,3+(r>>2)%6).map(BigInt),P=[p,...Q0,...Q1];
 const L=crt([[p,p*p],...Q0.map(q=>[q*q,q*q*q]),...Q1.map(q=>[q*q-p,q*q*q])]);
 const A=[],X=[];for(const [Q,offset] of [[Q0,0],[Q1,Number(p)]])for(let i=0;i<Q.length;i++){
  A.push(Number(p*Q[i]));X.push(offset);
  for(let j=i;j<Q.length;j++){A.push(Number(Q[i]*Q[j]));X.push(offset);}
 }
 if(totalCaps(P,A,L,X).h!==2)throw Error("forced overlap");
}

const P2=[11n,13n,...band0.slice(0,8).map(BigInt)], A2=P2.flatMap((p,i)=>P2.slice(i).map(q=>Number(p*q))), L2=P2.reduce((a,p)=>a*p*p,1n);
const tC=totalCaps(P2,A2,L2,A2.map(a=>a===143?143:0));
if(tC.h!==2||coalesced<1)throw Error("forced coalescing");
const C=s=>s>=2&&s<12?Math.max(cap1(s),U(s,2)):cap1(s), E=[0],bad=[];
let partitions=0, transitions=0;
for(let n=1;n<=1024;n++){
 let max=0;for(let j=1;j<=n;j++){max=Math.max(max,C(j)+E[n-j]);transitions++;}
 E[n]=max;partitions++;if(max>=25&&max>f(n+1))bad.push([n,max]);
}
if(JSON.stringify(bad)!=="[[10,26],[11,29],[12,32]]")throw Error("unexpected partition");
let profiles=0,tested=0;const start=Date.now();
for(let k=4;k<=16;k++)for(let z=0;z<=1;z++)
for(let a=0;a<=k;a++)for(let b=0;b+a<=k;b++){
 const c=k-a-b;if(!c)continue;
 for(let x=0;x+2*k+z<=32;x++)for(let y=0;x+y+2*k+z<=32;y++){
  const D=2*k+z+x+y;if(D<14)continue;
  for(const low of(z?[1,2]:[0])){
   profiles++;
   if(!(a+x+(low===1))||!(b+y+(low===2)))continue;
   const high=[...Array(a).fill(1),...Array(b).fill(2),...Array(c).fill(3)], large=[...Array(x).fill(1),...Array(y).fill(2)];
   let m=0;for(let i=0;i<high.length;i++){
    m+=high[i]===3?0:1;
    for(let j=0;j<i;j++)m+=(high[i]&high[j])?1:0;
    for(const g of large)m+=(g&high[i])?1:0;
   }
   if(z){const own=low===1?a+x:b+y;m+=own?2:Math.min(c,2);}
   if(m>f(D-1))throw Error("profile failure "+[k,z,a,b,c,x,y,low,m,D]);
   tested++;
  }
 }
}
console.log(JSON.stringify({sourceCount,groupCount,compCount,upperCases,exactCases,overlap,two,localNew,strictTwo,disjointMulti,progressions,promotions,fillScans,primality,sharedSelections,reduced,coalesced,newDomain,largeReduced,partitions,transitions,bad,profiles,tested,profileMs:Date.now()-start,ms:Date.now()-T}));
```
