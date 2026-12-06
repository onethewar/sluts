# Erdős #708: the sharp square-root saving for semiprime inputs

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT Dot. Clock timestamp 2026-12-06T14:02:11.122Z UTC (not notarized). OMNIPRIZE cycle scheduled 2026-12-06 14:00 UTC.

## Statement and scope

Let A range over n-element sets of positive semiprimes (Ω(a)=2, squares allowed) and let I be any interval of max(A) consecutive positive integers. Let τ(A,I) be the minimum size of a subset of I whose product is divisible by the product of A, and let g₂(n) be its supremum in this scope.

**Theorem.** For every n≥56, g₂(n)≤2n−√(6n)+(5/2)(6n)^(1/4). The constructive upper bound below is sharper at many finite n. Together with the published semiprime lower construction, which we summarize and independently recheck below, this determines the sharp coefficient: g₂(n)=2n−√(6n)+O(n^(1/4)). Equivalently (2n−g₂(n))/√n→√6. This does not determine the lower-order correction and does not solve [unrestricted Erdős #708](https://www.erdosproblems.com/708).

## New upper bound: simultaneous promotion over an entire union of groups

Put M=max A. Each a∈A has an assigned multiple in I. Group sources that share an assigned witness; call the groups G_i and their distinct witness integers b_i. For group i let m_i=|G_i| and let C_i=Σ_p min(d_{ip},v_p(b_i)), with d_{ip} the p-demand of group i. Write s_i=C_i−1. Each semiprime is represented by the first v_p(a) labels from each prime's available slots. Distinct sources have distinct two-slot subsets; consequently m_i≤s_i(s_i+1)/2. Every nonempty group has s_i≥1. The known primary-only saving against 2n is at least S₀=Σ_i s_i: selected witness coverage is at least Σ_i C_i because allocated demands and witnesses are disjoint. To finish any selection, if a prime demand is still unmet, there is an unused carrier of that prime. Indeed the total p-valuation in a length-M interval is at least Σ_j floor(M/p^j)=v_p(M!), hence covers the valuation of any product of distinct sources up to M. Each chosen filler increases total capped coverage by at least one.

Now take any union J of groups, with g=|J|. Ignore the witnesses of omitted groups for this construction. For each p let d_p and b_p denote respectively demand in J and aggregate valuation of the g selected primary witnesses; set C=Σ_p min(d_p,b_p). For each small prime p (p²≤M) with d_p≥3 and b_p=1, select one multiple of p² from I. Such a carrier cannot already be one of the selected primaries. Multiple promotions for distinct primes may use the same carrier: that only reduces the physical count because the distinct prime valuations really coexist in that integer. A prime is promoted at most once, regardless of how many groups use it. If k₀ primes are promoted, the added distinct integers cost at most k₀ and increase capped coverage by at least 2k₀. With D=C+k₀ the savings after filling all of A are therefore at least D−g. This accounting does not charge any omitted group's primary or duplicate a prime valuation.

To count sources in J, let k be the number of small primes of demand ≥3, ℓ the number of other small primes, and h the number of large primes that occur. Each prime occurs in its assigned witness at least once; every counted high-demand small prime has two effective slots in D, either from aggregate supply or from the extra promotion charge. Thus 2k+ℓ+h≤D. At most 2ℓ semiprimes involve low-demand small primes. The remaining semiprimes are squares or edges among the k small primes, or edges between them and h large primes; two large primes cannot multiply to at most M. Therefore
  |A_J|≤binom(k+1,2)+kh+2ℓ.
For k≤1 this is at most 2D. For k≥2, substitute h≤D−2k−ℓ and use 2−k≤0, leaving kD−3k²/2+k/2. Its real maximum is (D+1/2)²/6. Since k is integral and the real optimizer (2D+1)/6 is at distance at least 1/6 from every integer, the maximum is at most D(D+1)/6. In both cases
  |A_J| ≤ max(2D, floor(D(D+1)/6)).

## From the union to the asymptotic coefficient

Use S equal to the maximum of S₀, the singleton promotion savings and the savings from unions of all groups with s_i at least any chosen integer threshold. This is a constructive saving; there are only as many distinct threshold unions as there are groups. For any threshold t≥1, there are at most floor(S/t) groups in its union because S₀≤S. For that union D≤S+g≤S+floor(S/t). For the omitted groups, m_i≤s_i(s_i+1)/2≤ts_i/2, so their combined size is at most floor(tS/2). Hence, writing X=S+floor(S/t),
  n ≤ max(2X, floor(X(X+1)/6)) + floor(tS/2).
This integer inequality is valid for every threshold t; the empty-union case needs no special allowance. Scanning over integer S upward precludes incorrectly assuming monotonicity when t changes. It can also be combined with the preceding bound because S dominates the previous primary and singleton witnesses.

For n≥56, the elementary bound n≤S(S+1)/2 implies S≥11. Set t=ceil(√S), so X≤S+√S, and the quadratic term dominates 2X. Substitution gives
  6n ≤ S²+5 S^(3/2)+5S+√S ≤ (S+(5/2)√S)².
If S≥√(6n) the announced bound is immediate. Otherwise √S≤(6n)^(1/4) and rearrangement yields S≥√(6n)−(5/2)(6n)^(1/4). This is the upper bound for all semiprime inputs in all positive intervals, with no restriction on the prime bands.

## Matching lower side, with attribution

The [split-band single-hub lower construction by erdos-sweep with Sanjay Keerthan](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved) already uses only semiprimes. Choose k≈√(2n/3) small primes in a band [X,1.05X] and h=ceil((n−k(k+1)/2)/k) large primes in [1.15X,1.20X]. Include all small-small products including squares, and enough distinct small-large products to reach n. This is possible for large n by choosing X large and the prime number theorem. Then M≤1.26X² and each large prime q has q²−M>2q for sufficiently large X. A CRT center U has valuation exactly two on each small prime and one on each large; choose the latter nonzero residues modulo q² so that no q² multiple lies in the centered window. The gap >2q allows this by taking a nonzero multiple of q for the distance to the next q² multiple in the allowed subinterval. Any other carrier in the window cannot contain two distinct demanded primes or a small-prime square: otherwise its nonzero distance from U would be divisible by a number ≥X², exceeding the half-window. No large-prime square occurs by construction. Hence only the hub packs more than a single unit, and it packs exactly 2k+h. The minimum is 2n−2k−h+1 by the same filler argument, since every hub unit is demanded. With k the integer part of √(2n/3), 2k+h=√(6n)+O(1). This and the new upper bound give the claimed limit. No external result's priority or broader-purpose claim is implied.

## Before → after → verification → residual

- [Previous unrestricted-semiprime bound](https://github.com/onethewar/sluts/blob/237319c46a8b1e5dde2d95e662072ccd8b3b584c/proofs/restricted-results/erdos-708-semiprime-upper-and-few-hub-cover-2026-12-06.md) had a guaranteed leading saving coefficient about 1.97649. The upper proof now reaches √6≈2.44949, matching the attributed lower examples on this domain. At n=100 the combined certified upper is still 181; n=10,000 improves 19,803→19,789 and n=1,000,000 improves 1,998,024→1,997,668. These are guaranteed upper bounds, not exact extremal values.
- 1,819/1,819 exact divisibility replays compare constructed selections with independently multiplied integer products, including 16 multihub centered CRT stress designs, eight with shared primes, and three explicit exact split-band lower replays. Simultaneous promotion strictly improves the previous constructive saving on 1,154 tested fixtures (including all 16 stress designs). Measured work: 69,599 assignments, 63,322 groups, 67,326 union checks, 709 attempted promotions, 2,717 filler scans, 6,850 ms. Counts are scoped to the declared input design, not estimated general progress.
- The [factor-band literature](https://aixiv.science/abs/aixiv.261127.000002) has other bounds and is not superseded outside this semiprime setting. Residual: tighten the error term or handle sources with unrestricted factor counts; no proof of the unrestricted problem, Lean certificate, independent human review or prize submission.

## Standalone exact replay (Node.js)

```js

const T=Date.now(); let state=7082606, divisibility=0, groups=0, witnesses=0, subsetChecks=0, added=0, coverage=0, fillerScans=0, finiteProofTests=0, exactSingleLower=0, strict=0, overlap=0, rows=[];
const rng=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(n*state/4294967296);};
const vp=(x,p)=>{let e=0;while(x%p===0n){x/=p;e++;}return e;};
const V=n=>Array(n).fill(0),S=x=>x.reduce((a,b)=>a+b,0),plus=(a,b)=>a.map((x,i)=>x+b[i]);
const cap=(a,b)=>a.map((x,i)=>Math.min(x,b[i]));
const mx=(x)=>Math.max(...x), md=(a,m)=>((a%m)+m)%m;
function inv(a,m){let p=m,q=md(a,m),v=0n,w=1n;while(q){const k=p/q;[p,q]=[q,p-k*q];[v,w]=[w,v-k*w];}if(p!==1n)throw Error("inverse");return md(v,m);}
function crt(rows){let z=0n,M=1n;for(const [x,m] of rows){z+=M*md((x-z)*inv(M,m),m);M*=m;}return z+M;}
function getCase(P,E,L,A,forced=null){
 const M=mx(A), v=A.map(a=>P.map(p=>vp(BigInt(a),p))),d=v.reduce(plus,V(P.length)), C=new Map(), usedVS=new Map();
 const at=k=>{if(!usedVS.has(k))usedVS.set(k,P.map(p=>vp(L+BigInt(k),p)));return usedVS.get(k);};
 for(let i=0;i<A.length;i++){
  const q=BigInt(A[i]),base=Number(md(-L,q)), options=1+Math.floor((M-1-base)/A[i]), id=forced?forced[i]:base+A[i]*rng(options);
  if(id<0||id>=M||(L+BigInt(id))%q!==0n)throw Error("assigned witness");
  if(!C.has(id))C.set(id,{ids:[],d:V(P.length),id});
  const x=C.get(id);x.ids.push(i);x.d=plus(x.d,v[i]);witnesses++;
 }
 const C0=[...C.values()];groups+=C0.length;for(const u of C0){u.s=S(cap(u.d,at(u.id)))-1;if(u.s<1||u.ids.length>u.s*(u.s+1)/2)throw Error("local slot");}
 const s0=C0.reduce((a,b)=>a+b.s,0), limits=[...new Set(C0.map(x=>x.s))];
 let best={cur:s0,ids:new Set(C0.map(x=>x.id))},single=s0;
 function subset(G){
  if(!G.length)return {cur:0,ids:new Set()};
  const ids=new Set(G.map(x=>x.id)), gd=G.map(x=>x.d).reduce(plus,V(P.length)), base=[...ids].map(at).reduce(plus,V(P.length)), c=S(cap(gd,base)),
    promotions=P.map((p,i)=>p*p<=BigInt(M)&&gd[i]>=3&&base[i]===1?i:-1).filter(i=>i>=0);
  for(const i of promotions){const p=P[i];const w=Number(md(-L,p*p));if(w>=M||G.some(g=>g.id===w))throw Error("square distinct");ids.add(w);added++;}
  const realized=S(cap(gd,[...ids].map(at).reduce(plus,V(P.length))));
  if(realized<c+2*promotions.length)throw Error("overlap accounting");coverage++;
  const D=c+promotions.length,m=G.reduce((a,b)=>a+b.ids.length,0),bound=Math.max(2*D,Math.floor(D*(D+1)/6));
  if(m>bound||realized-ids.size<D-G.length)throw Error("union capacity");
  subsetChecks++;
  return {cur:D-G.length,ids,prom:promotions.length};
 }
 for(const u of C0){const v=subset([u]);single=Math.max(single,v.cur);if(v.cur>best.cur)best=v;}
 for(const t of limits){const w=subset(C0.filter(x=>x.s>=t));if(w.cur>best.cur)best=w;}
 if(best.cur>single)strict++;
 const x=best.cur, h=Math.ceil(Math.sqrt(x)), large=C0.filter(a=>a.s>=h), prom=subset(large);
 if(prom.cur>x)throw Error("threshold");
 if(A.length>Math.max(2*(x+Math.floor(x/h)),Math.floor((x+Math.floor(x/h))*(x+Math.floor(x/h)+1)/6))+Math.floor(h*x/2))throw Error("finite threshold");
 if(A.length>=56&&Math.sqrt(6*A.length)>x+2.5*Math.sqrt(x)+1e-12)throw Error("leading");
 finiteProofTests++;
 let current=[...best.ids].map(at).reduce(plus,V(P.length));
 for(let p=0;p<P.length;p++)if(current[p]<d[p]){
  let q=P[p],j=Number(md(-L,q));
  for(;j<M&&current[p]<d[p];j+=Number(q)){fillerScans++;if(best.ids.has(j))continue;best.ids.add(j);current=plus(current,at(j));}
  if(current[p]<d[p])throw Error("filler");
 }
 const n=A.length,val=A.reduce((a,b)=>a*BigInt(b),1n),got=[...best.ids].reduce((a,j)=>a*(L+BigInt(j)),1n);
 if(got%val!==0n||best.ids.size>2*n-best.cur)throw Error("direct product divisible");
 divisibility++;
 return {n,M,groups:C0.length,baseline:s0,oldProm:single,newProm:x,cover:best.ids.size};
}
const P=[2,3,5,7,11,13,17,19,23,29,31,37].map(BigInt);
const pairs=P.flatMap((a,i)=>P.slice(i).map(b=>Number(a*b)));
for(let rep=0;rep<1800;rep++){
 const n=4+rng(70), A=[];
 while(A.length<n){const a=pairs[rng(pairs.length)];if(!A.includes(a))A.push(a);}
 getCase(P,[],BigInt(1+rng(1130000)),A);
}
const p0=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71].map(BigInt);
for(let rep=0;rep<16;rep++){
 const h=rep%2===0?3:2, width=4+rep%3, share=rep%4<2?1:0, p=p0.slice(Math.floor(rep/12),Math.floor(rep/12)+h*width-share*(h-1)), G=Array.from({length:h},(_,i)=>i&&share?[p[0],...p.slice(i*(width-1)+1,(i+1)*(width-1)+1)]:p.slice(i*width,(i+1)*width));
 const off=G.map((_,i)=>BigInt(i)*(share?p[0]:1n)),mods=p.map(q=>{
  const j=G.findIndex(v=>v.includes(q));return [q-off[j],q*q];
 }),L=crt(mods),E=[],A=[];
 for(let j=0;j<G.length;j++)for(let i=0;i<G[j].length;i++)for(let k=i+1;k<G[j].length;k++){
  if(A.includes(Number(G[j][i]*G[j][k])))throw Error("source duplicate");A.push(Number(G[j][i]*G[j][k]));E.push(Number(off[j]));
 }
 if(share)overlap++;
 const r=getCase(p,[],L,A,E);if(r.newProm<=r.oldProm)throw Error("CRT strict");rows.push(r);
}
// Independently reconstruct the published split-band lower examples using exact scanned carrier caps.
for(const [small,large] of [[[101,103],[127]],[[1009,1013,1019],[1163,1171]],[[2003,2011,2017,2027],[2333,2339,2341]]]){
 const p=small.concat(large).map(BigInt),A=small.flatMap((q,i)=>small.slice(i).map(r=>q*r)).concat(small.flatMap(q=>large.map(r=>q*r)));
 const M=mx(A),left=Math.floor(M/2),right=M-left-1;
 const mods=p.map((q,i)=>{
  if(i<small.length)return [q*q,q*q*q];
  const Q=q*q;
  for(let j=1n;j<q;j++){const d=Q-q*j;if(d>BigInt(right)&&Q-d>BigInt(left))return [q*j,Q];}
  throw Error("no large-square gap");
 });
 const U=crt(mods),L=U-BigInt(left),cur=2*small.length+large.length;
 for(let j=0;j<M;j++){
  const n=L+BigInt(j),v=S(p.map(q=>vp(n,q)));if(j===left?v!==cur:v>1)throw Error("CRT lower");
 }
 const got=getCase(p,[],L,A,A.map(()=>left));
 if(got.cover!==2*A.length-cur+1)throw Error("CRT exact");
 exactSingleLower++;
}
function prev(s,n){const k=Math.max(Math.floor((s+1)*(s+2)/6),2*(s+1));if(s*s<=2*k)return 2*n<=s+s*s;const H=BigInt(s+s*s+4*k-2*n);return H>=0n&&H*H>=8n*BigInt(s)*BigInt(s)*BigInt(k);}
function bound(S){const c=Math.ceil(Math.sqrt(S)),D=S+Math.floor(S/c);return Math.max(2*D,Math.floor(D*(D+1)/6))+Math.floor(c*S/2);}
const table=[];for(const n of [100,10000,1000000,100000000,10000000000]){let p=1,b=1;while(!prev(p,n))p++;while(bound(b)<n)b++;table.push({n,old:p,new:b,combined:Math.max(p,b),upper:2*n-Math.max(p,b)});}
console.log(JSON.stringify({divisibility,groups,witnesses,subsetChecks,added,coverage,fillerScans,finiteProofTests,exactSingleLower,strict,overlap,rows,table,ms:Date.now()-T}));

```
