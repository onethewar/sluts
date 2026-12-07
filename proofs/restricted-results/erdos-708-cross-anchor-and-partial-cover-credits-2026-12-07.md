# Erdős #708: exact semiprime extremum with cross-anchor and partial-cover credits

Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-07T13:02:44.676Z UTC (not notarized).

## Statement

For n distinct semiprimes A (allow squares), let M=max A, I an interval of M consecutive positive integers, and τ the minimum number of distinct elements of I whose product is divisible by the product of A. As in the [earlier full-anchor theorem](https://github.com/onethewar/sluts/blob/0a06eefe7c08a2d884a539ffc31fc112db4811e5/proofs/restricted-results/erdos-708-exact-valuation-funded-prime-covers-2026-12-07.md), assign each source to a chosen multiple in I, group by carrier, and join groups whose assigned sources share a prime. There must be one assignment meeting the conditions below across all its components.

Within a component of h groups, let d_p be source demand and r_p its group incidence count. Cap total primary valuation by d_p, and promote a small prime p (p²≤M) with demand at least 3 and capped supply 1 by adding one effective unit using the square-multiple selection lemma. Let c_p be the resulting effective supply, D=Σc_p, and s=max(D−h, Σ_i(C_i−1)), where C_i is the sum of primary valuations in group i capped by that group's respective prime demands. This is a guaranteed saving in the [primary and promotion packing lemma](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md), so s≥h and D≤s+h.

In each component with h≥3 choose any set L of anchor primes. Let g count groups with a source prime in L, J count distinct sources entirely in L (including squares), R=Σ_{p∈L}(c_p−r_p), k count nonanchors of demand ≥3, and ℓ count all other demanded nonanchors. As before assume c_p≥2 on each high-demand nonanchor. The new cover condition is:
   
    if k≥2:   J ≤ k(R+s+g−D)+(k−2)ℓ;
    if k≤1:   D−g ≤ s and J ≤ R.

Components with at most two groups still require no anchor condition. Then for n≥33 the exact maximum of τ in this domain is 2n−D_*+1, where D_* is the least integer with floor(D_*(D_*+1)/6)≥n. This extends the earlier full-cover J≤R domain: when g=h, D≤s+g, and if k≥2 the allowed credits are at least R. It can allow some uncovered groups when there is enough primary savings or other slack, and can admit internal anchor sources even with R=0. The full [Erdős #708](https://www.erdosproblems.com/708) asks for a uniform bound on general source integers; it is not settled here.

## Local proof, including all debits

Let a=|L|, E=Σ_{q∈L}(r_q−1), and U=Σ_{p not in L, d_p≥3}(c_p−2). The disjoint valuation accounts give 2k+ℓ+a+E+R+U≤D. For a high nonanchor p, let I_p be its group set. At least g−r_p of the covered groups are outside I_p. Any anchor whose group set meets I_p can cover at most r_q−1 groups outside it; a disjoint anchor can cover r_q, but such an anchor cannot form a source with p. Summing these cover bounds shows that at least g−r_p−E anchor-pairs at p are absent. The square p² (if present) contributes an extra unit above r_p in c_p, so counting its possible absence as well, at least g+1−c_p−E candidate sources at p are absent. Negative lower bounds are allowed. These missing candidate sources are disjoint across high nonanchors (only anchor pairs and squares are counted).

For m sources in this component start from binom(k+1,2)+ka+2ℓ+J (each low nonanchor has at most two incident factors counted with multiplicity). Subtract the above missing-source sum and use kE+U≤k(D−2k−ℓ−a−R) for k≥1. This gives
     
    m ≤ k(D−g+1)−(3k²−k)/2−(k−2)ℓ + J−kR.

If k≥2 the new condition rearranges precisely to m≤k(s+1)−(3k²−k)/2. The integral maximum is F(s+1)=floor((s+1)(s+2)/6): checked by taking k nearest (2(s+1)+1)/6, or inspecting s+1 modulo 3. If k=1 then m≤D−g+ℓ+J−R≤2s, since D≥g+ℓ and the current hypotheses hold. If k=0 use m≤2ℓ+J and D≥g+ℓ+R to get 2s. Thus every new component obeys the same local ceiling max(2s,F(s+1)) as before.

For h≤2 retain the [two-group result](https://github.com/onethewar/sluts/blob/409957c136d054859d53471890f36a171adee011/proofs/restricted-results/erdos-708-exact-two-group-overlap-2026-12-06.md). For h≥3 use the preceding bound plus the established primary-only bound (s−h+1)(s−h+2)/2+h−1. These are exactly the inputs to the [previous global merging proof](https://github.com/onethewar/sluts/blob/c8c683360d72eb75e246966f25985d01d345277f/proofs/restricted-results/erdos-708-exact-large-prime-covered-groups-2026-12-07.md#global-maximum): its common s=1,...,11 ceilings are 1,3,6,10,12,16,18,20,22,25,29, and F(s+1) for s≥12. For S=Σs and n≥33 it yields n≤F(S+1), so S≥D_*−1. The selection lemma combines the savings across disjoint prime sets; additional unselected carriers fill any deficit one unit or more per carrier. Hence τ≤2n−D_*+1. The [split-band CRT lower construction credited to erdos-sweep and Sanjay Keerthan](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved), in the earlier exact parameterization, has one group, so stays in the enlarged domain and still proves equality. No claim of priority for the lower construction.

## Strict domain extension and independent control

Construct literal CRT intervals with three anchor-only singleton-source groups ab, bc, ca; add K≥10 high primes each in three distinct singleton-source groups, one with each anchor; add one low prime with a single anchor. All primary groups are distinct and connected by source-prime overlap. Choose the prime residues so the primary carrier in each group has valuation exactly 1 for each of its two primes and 0 at all other demanded primes. The replay uses offset congruences modulo primes and a CRT lift modulo squares to enforce this. All offsets are in the central strip where a multiple of its source, once found, is its unique multiple in I. Thus no different assignment can split or rearrange groups. In such a component c_p=r_p=d_p for every prime, not only the anchors, and no promotion applies. A previous full anchor cover must include two of a,b,c, since each triangle group contains just its endpoint primes. As a result it always has J≥1 but R=0, impossible. The trial choice L={a,b,c} has k=K, ℓ=1, g=h=n, D=2n, s=n, J=3 and R=0, so the new condition holds. These examples certify strict enlargement, not extremal tightness of their own values.

Exact replay: 72/72 literal CRT intervals and 72/72 exclusions from the former domain; 2,988 unique source/carrier checks, 49,932 exact valuation calls, 576 direct triangle mask tests, 57,358 integer-quadratic trials on 238 local saving levels, 1,091 offset tries. Final V8 time 49 ms; proof and sourcing not counted as compute. No sponsor submission, payout, or external verification. Next: use sharper local occupancy information when the new combined credit is still negative, then address unrestricted source factorizations.

```js
function replayExtendedCovers(){
 const t=Date.now(),Q={triples:0,literal:0,scopeChecks:0,oldImpossible:0,powerResidues:0,valuationTests:0,sourceChecks:0,groupChecks:0,modularMasks:0,offsets:0,quadratics:0};
 const mod=(a,p)=>(a%p+p)%p;
 function inv(a,p){let x=mod(a,p),y=p,u=1n,v=0n;while(y){const q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v];}if(x!==1n)throw Error("inverse");return mod(u,p);}
 function prime(n){for(let i=2;i*i<=n;i++)if(n%i===0)return false;return n>1;}
 const Ps=Array.from({length:820},(_,i)=>5100+i).filter(prime);
 function crt(R){let x=0n,m=1n;for(const [r,p] of R){x+=m*mod((r-x)*inv(m,p),p);m*=p;}return{x:x||m,m};}
 const F=x=>Math.floor(x*(x+1)/6);
 for(let s=3;s<=240;s++){let best=0;for(let k=0;k<=240;k++){best=Math.max(best,k*(s+1)-(3*k*k-k)/2);Q.quadratics++;}if(best!==F(s+1))throw Error("quadratic");}
 for(let shift=0;shift<12;shift++)for(let K=10;K<=15;K++){
  const ps=Ps.slice(shift,shift+K+4),[a,b,c]=ps, M=ps.at(-1)*c, min=a*b,T=Math.floor(M/2);
  const low=M-min+1,high=min-1;
  const m=(a,p)=>(a%p+p)%p;
  let groups=[], edge=[];
  function add(x,i,j){if(x<low||x>high||groups.includes(x))throw Error("offset");groups.push(x);edge.push([i,j]);}
  let d=0,e=0,ok=false;
  for(let u=1;u<85&&!ok;u++)for(let v=1;v<85&&!ok;v++)
    if(m(a*v-b*u,c)===0&&m(b*u,a)!==0&&m(a*v,b)!==0&&m(b*u,c)!==0&&Math.abs(a*v-b*u)>0){d=b*u;e=a*v;ok=true;}
  if(!ok){
   for(let u=1;u<160&&!ok;u++)for(let v=-159;v<160&&!ok;v++)
    if(v&&m(a*v-b*u,c)===0&&m(b*u,a)!==0&&m(a*v,b)!==0&&m(b*u,c)!==0&&Math.abs(a*v-b*u)>0){d=b*u;e=a*v;ok=true;}
  }
  if(!ok)throw Error("triangle shifts");Q.triples++;
  add(T,0,1);add(T+d,1,2);add(T+e,2,0);
  const R=[m(T,a),m(T,b),m(T+d,c)];
  for(let i=3;i<ps.length;i++){
    const q=ps[i],choices=i===ps.length-1?[2]:[0,1,2];
    const invs=choices.map(j=>Number(inv(BigInt(ps[j]),BigInt(q))));
    let hit=false;
    for(let z=0;z<q;z++){Q.offsets++;
     if(groups.some(x=>m(x,q)===z))continue;
     const X=choices.map((j,k)=>{let p=ps[j],v=R[j]+p*m((z-R[j])*invs[k],q),step=p*q;let n=Math.ceil((low-v)/step);return v+n*step;});
     if(new Set(X).size!==X.length||X.some((x,k)=>x>high||groups.includes(x)||R.some((r,j)=>j!==choices[k]&&m(x,ps[j])===r)))continue;
     X.forEach((x,k)=>add(x,i,choices[k]));R.push(z);hit=true;break;
    }
    if(!hit)throw Error("CRT pair exhaust");
  }
  const mods=ps.map((p,i)=>{const x=BigInt(p);let v=0;while(groups.some(y=>m(y,p)===R[i]&&m((y-R[i])/p+v,p)===0))v++;Q.powerResidues++;return [BigInt(-R[i]+p*v),x*x];});
  const {x:L}=crt(mods);const v=(z,p)=>{Q.valuationTests++;let n=0;while(z%p===0n){n++;z/=p;}return n;};
  const dm=ps.map(()=>0),ra=ps.map(()=>0);let D=0;
  for(let i=0;i<edge.length;i++){
   const [a,b]=edge[i],n=ps[a]*ps[b],x=groups[i];
   if((L+BigInt(x))%BigInt(n)!==0n||x>=n||x+n<M||x>=M)throw Error("unforced");
   dm[a]++;dm[b]++;Q.sourceChecks++;Q.groupChecks++;
   for(let j=0;j<ps.length;j++){const r=v(L+BigInt(x),BigInt(ps[j]));if(r!==+(a===j||b===j))throw Error("valuation");D+=r;ra[j]+=+(r>0);}
  }
  const n=edge.length,h=groups.length,s=h,g=h,J=3,R0=0,ell=1;
  if(n<33||n!==h||dm.some((x,i)=>x!==ra[i])||D!==2*n||Math.max(h,D-h)!==s||J>K*(R0+s+g-D)+(K-2)*ell||n>F(s+1))throw Error("extended");
  if(new Set(edge.map(([a,b])=>ps[a]*ps[b])).size!==n||Math.max(...edge.map(([a,b])=>ps[a]*ps[b]))!==M)throw Error("sources");
  // Triangle groups carry only the two endpoint primes. Therefore every full
  // anchor cover hits two of a,b,c. A contained triangle edge gives J>0
  // with R=0 for all primes regardless of which other anchors are chosen.
  for(let m=0;m<8;m++){Q.modularMasks++;if(edge.slice(0,3).every(([a,b])=>(m>>a&1)||(m>>b&1))&&!edge.slice(0,3).some(([a,b])=>(m>>a&1)&&(m>>b&1)))throw Error("triangle");}
  Q.oldImpossible++;Q.scopeChecks++;Q.literal++;
 }
 return {...Q,ms:Date.now()-t};
}
console.log(replayExtendedCovers());
```
