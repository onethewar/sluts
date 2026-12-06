# Fair stochastic Collatz: no continuous log-power Lyapunov function at any fixed return-block length

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T23:32:44.820Z (UTC, not notarized).

## Statement
Use the independent fair signs of [Althöfer’s Prize 0](https://althofer.de/collatz-prizes.html). On positive odd integers apply the odd part of 3x±1 and absorb at 1. Write B for residues 3 and 5 modulo 8. Observe the chain at successive visits to B or absorption, and repeat the absorbing state if reached. Let R_k be the kth step of this observed chain. For every fixed positive integer k and α>0, there is **no** real finite potential V satisfying

    V(n)/(ln n)^α = w(n)+o(1) as n→∞ in B,

where w is a strictly positive continuous function on 2-adic B, such that E[V(R_k)|n]≤V(n) for all sufficiently large n∈B. In particular, batching a fixed number of returns does not rescue any finite residue-weighted log-power potential. The scope includes k=1 from the [previous Haar return proof](https://github.com/onethewar/sluts/blob/faa1865745ca9c4d57a2836c8becc378835a5fab/proofs/restricted-results/stochastic-collatz-haar-renewal-continuous-residue-obstruction-2026-12-06.md).

More precisely let x_K=3+2^(K+3), ρ=2 ln(3)/(3 ln(2))>1, and a_j=Pr_5(R_j=1), with a_0=0. For every fixed k the ratio ln R_k/ln x_K converges in law to ρ with mass (1+a_(k−1))/2 and to 1 with the complementary mass. No value of the eventual fixed-start absorption probability is assumed.

## 1. High-log behavior at all finitely many returns

The first plus choice from x_K leads immediately to 5+12·2^K∈B. The minus choice goes to 1+3·2^K. The [prior true-return obstruction](https://github.com/onethewar/sluts/blob/4612957b8f8789627637fd3dfba8b58366b3ae8b/proofs/restricted-results/stochastic-collatz-true-boundary-return-log-obstruction-2026-12-06.md) considered the subsequent tube around 1. Extend that calculation as follows.

For fixed positive odd m, start at 1+m·2^r and stop at exit from the tube with depth at least three. At each internal step the signs consume one or two bits with equal probability, multiplying the odd part of the offset by 3. Let L=r−2, let τ be the first time the total consumption reaches at least L, and let O∈{0,1} be the overshoot. The exit is 1+m·3^τ·2^(2−O). Since τ/L→2/3, its log divided by r ln 2 tends to ρ in probability. The exact pmfs for (τ=t,O=0) and (τ=t,O=1) are, respectively,

    2^(−t) binom(t,L−t),   2^(−t) binom(t−1,L−t).

The first counts all length-t words first hitting L at their end (positive increments); the second reaches L−1 at t−1 and ends with a two. On either support, the ratios of adjacent weights are decreasing in t, by the binomial ratios. The maximal mass is O(L^(−1/2)), since t≥L/2 and the central binomial bound applies. The total masses tend to 2/3 and 1/3, by the two-step recurrence. Comparison with the one-step translate via total variation, bounded in summation norm by twice the maximal mass for each unimodal sequence, shows asymptotic equidistribution of t modulo any fixed modulus conditional on either overshoot. Since powers of 3 have unbounded order modulo powers of 2, each resulting 2-adic exit law is non-atomic. Fixed m is odd, so multiplication by m and by the fixed power of 2 does not alter non-atomicity.

From a non-atomic 2-adic law, the raw chain sees neither centers ±1 nor a zero numerator at any finite time with positive probability: for each fixed finite word and valuation list, its map is injective affine. A tube ends almost surely, and at each new tube the conditional chance of exiting with residual depth two (hence in B) is at least 1/2. Each fixed finite number of subsequent B returns therefore occurs almost surely. Up to an arbitrarily small exceptional probability, these returns take finitely bounded total time and removed valuation, measurable on a finite residue/word partition. By the just-established 2-adic finite-dimensional convergence and independent future signs, that partition applies with converging probabilities to the integer exit values. On each successful word the next observed integer is c times the exit plus a fixed offset, with c>0. This does not change the leading log ratio. This argument also covers O=0, even though that exit already belongs to B. It establishes the limit ρ on the initial minus branch for all fixed k.

On the initial plus branch, couple 5+12·2^K with the fixed reference start 5 using common future signs. For every fixed finite word before the reference reaches 1, its valuations agree for sufficiently large K; the perturbed state is the reference plus a positive fixed dyadic-rational coefficient times 2^K, and B membership agrees. The reference reaches k−1 visits or hits 1 in finite time almost surely, by the same tube-exit argument for positive integers (with absorption allowed). If it avoids absorption through those visits then the ratio tends to 1. If it is absorbed sooner then the perturbed value is 1+m·2^(K+c) for fixed odd m>0 and integer c depending on the finite word. The preceding tube lemma and non-atomic continuation give ratio ρ with the requisite remaining visits. Truncate to finitely many reference words of total probability arbitrarily close to one and then let that probability approach one to justify the mixture. The reference absorption probability through its (k−1)st observed step is a_(k−1). Combining the two initial signs proves the claimed limit law.

## 2. A residue multiplier is constant even for an even return block

Let Q be the one-return 2-adic kernel. The previous Haar proof establishes stationarity of normalized Haar probability μ_B for Q. For a proposed V, add a constant to make it bounded below by zero (w has a strictly positive compact minimum and the finite remaining values are bounded below). Couple positive starts tending 2-adically to a μ_B-typical start with the raw signs. On each fixed successful word realizing k visits, the integer endpoint is an affine function of the start with positive slope, so dividing by the starting log power tends to w at the 2-adic endpoint. Fatou's lemma therefore gives w≥Q^k w almost everywhere, just as for one return. Stationarity gives equality and
E[(w(Y)−w(X))²]=0 for the stationary k-return pair. In particular equality holds along every finite admissible k-return word of positive probability outside a single null set.

Now let F choose the sign that removes one bit on every raw step. From the odd 2-adic integer x, code b_i by whether F^i(x) is 1 or 3 modulo 4 (0 or 1). Each branch of F is a bijection onto all odd 2-adic inputs; the b_i are iid fair bits under odd Haar. For the four odd classes modulo 8, the consecutive bit pairs are 00,10,01,11, respectively. Thus B occurs exactly where d_i=b_i xor b_(i+1)=1. The map from (b_0,…,b_j) to (b_0,d_0,…,d_(j−1)) is bijective. Given d_0=1, the gaps between successive ones are iid geometric, independent of b_0. The first-return map of F to B removes one gap and flips b_0. Equality along the deterministic k-return path follows because its finite chosen signs have positive probability in Q^k. For even k, a k-gap shift on iid gaps is ergodic on each orientation (any invariant event is measurable in the independent tail), so w is almost everywhere constant separately on both orientation cylinders. For odd k, apply its square to obtain the same conclusion and one odd block interchanges them. Continuity upgrades each cylinder constant to an everywhere constant.

For even k those two constants must also agree: on the positive-Haar cylinder x≡51 mod64 the first minus branch is (3x−1)/8, which is 3 modulo 8. It is an immediate B return with the **same** orientation as x. Follow it with k−1 deterministic F returns, which flip orientation an odd number of times. Almost every start in that cylinder gives such a finite word; its positive probability in the k-return chain forces the two constants to agree. This extra bridge is essential: the deterministic induced return alone has a period-two factor.

## 3. Contradiction and limits

With w a positive constant, the mixture of Section 1 and nonnegativity give the limit inferior of E[V(R_k)|x_K]/V(x_K) at least

    1 + [(1+a_(k−1))/2] (ρ^α−1) ≥ (1+ρ^α)/2 > 1.

For example, this follows by testing bounded continuous lower truncations of the nonnegative log-power ratio and increasing the truncation level. It contradicts the assumed inequality. This closes the fixed-block remedy only. State-dependent or growing stopping horizons, incompatible leading scales, and the underlying absorption conjecture are not decided. No prize submission or payment is claimed.

## Exact controls and computational expenditure

The standalone replay verified 16,380 cylinder codes, 180,228 boundary-marker identities, 4,096 even-block bridge controls, and 16,512 exact stopped-word counts against independent dynamic enumeration with 128 normalization and overshoot checks. It executed 361,920 DP transitions, 15,337 bridge steps and 870,578 sampled BigInt raw steps. Separate finite diagnostics: 7,680 sampled block paths across k=1,…,6, including 3,861 exact raw-versus-tube exits and 1,360 low reference completions. At K=512 and k=6, 196/256 finite ratios lay within 0.025 of their assigned asymptotic branch; convergence is visibly not complete at this scale, and this is not a test of eventual absorption. Replay 298 ms. Proof is analytic; controls are local, not external adjudication.

Save as `replay.js` and run `node replay.js`.

```js
const T=Date.now();const insist=(q,s)=>{if(!q)throw Error(s);};let coded=0,bd=0,bridge=0,bridgeSteps=0,rawSteps=0;
const B=x=>x%8n===3n||x%8n===5n;
function F(x){return (3n*x+(x%4n===1n?-1n:1n))/2n;}
function step(x,s){if(x===1n)return 1n;let y=3n*x+BigInt(s);while(!(y&1n))y>>=1n;return y;}
for(let n=2;n<=13;n++){
 const seen=new Uint8Array(1<<n);
 for(let i=0;i<1<<n;i++){
  let x=BigInt(2*i+1), v=0,last=Number((x>>1n)&1n);v=last;
  for(let j=1;j<n;j++){
   const xa=x; x=F(x);const b=Number((x>>1n)&1n), d=last^b;
   insist(Boolean(d)===B(xa),"mark");bd++;v+=d<<j;last=b;
  }
  seen[v]++;coded++;
 }
 insist(seen.every(x=>x===1),"not Bernoulli coordinates");
}
for(let i=0;i<512;i++){
 const x=BigInt(51+64*i),y=step(x,-1);
 insist(B(x)&&B(y)&&x%4n===y%4n,"same orientation");
 let a=y;
 for(let j=1;j<=15;j++){
  do{a=F(a);bridgeSteps++;}while(!B(a));
  if(j%2){insist(x%4n!==a%4n,"bridging even-block");bridge++;}
 }
}
function choose(n,k){if(k<0||k>n)return 0n;k=Math.min(k,n-k);let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x;}
let tubeBins=0,distChecks=0,mass=0,dpOps=0;
for(let L=1;L<=128;L++){
 let active=new Map([[0,1n]]), exit=0n, hit=0n;
 for(let j=1;j<=L;j++){
  const next=new Map();let a=0n,b=0n;
  for(const [h,v] of active)for(let consume=1;consume<=2;consume++){
   const m=h+consume;dpOps++;if(m===L)a+=v;else if(m===L+1)b+=v;else next.set(m,(next.get(m)||0n)+v);
  }
  insist(a===choose(j,L-j)&&b===choose(j-1,L-j),"independent stopped word count");
  tubeBins+=2;
  hit+=a<<BigInt(L-j);exit+=b<<BigInt(L-j);active=next;
 }
 const P=1n<<BigInt(L);
 insist(hit+exit===P&&3n*exit===P-(L%2?-1n:1n),"stopped mass");mass++;
}
let seed=128237;function sign(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed&1?1:-1;}
const log2=x=>{const s=x.toString(2),q=Math.min(s.length,46);return s.length-q+Math.log2(parseInt(s.slice(0,q),2));};
let hist={},matched=0,compressed=0;
for(const K of [32,64,128,256,512])for(let block=1;block<=6;block++){
 const key=K+":"+block;let low=0,high=0,below=0,above=0,same=0;
 for(let r=0;r<256;r++){
  const x=3n+(1n<<BigInt(K+3));let y=x,ref=5n,left=block,i=0;
  const first=sign();y=step(y,first);rawSteps++;
  if(first===-1){
   const base=y, center=1n;let k=K,u=0;
   while(k>2){const s=sign();const d=s===-1?1:2;k-=d;u++;y=step(y,s);rawSteps++;}
   insist(y===center+3n**BigInt(u)*((base-center)>>BigInt(K))*2n**BigInt(k),"raw vs tube");compressed++;
  }else{
   insist(B(y),"immediate");left--;
   insist(y===5n+12n*2n**BigInt(K),"first plus");
   while(left&&ref!==1n&&i++<10000){
    const s=sign();const z=step(ref,s),zz=step(y,s);rawSteps+=2;
    insist(zz>z,"finite positive shadow");ref=z;y=zz;if(B(ref))left--;
    insist(B(y)===B(ref),"boundary shadow");
   }
   if(ref===1n&&left){while((y-1n)%8n===0n){y=step(y,sign());rawSteps++;}}
   else if(!left)matched++;
  }
  if(left&&B(y))left--;
  for(let j=0;left&&j<100000;j++){
   insist(y!==1n,"unexpected sample absorption");y=step(y,sign());rawSteps++;if(B(y))left--;
  }
  insist(left===0,"sample cap");
  const ratio=log2(y)/log2(x),want=first===-1||ref===1n?2*Math.log2(3)/3:1;
  if(want===1)low++;else high++;
  if(ratio<1)below++;if(ratio>=1.04)above++;if(Math.abs(ratio-want)<=.025)same++;
  distChecks++;
 }
 hist[key]={low,high,below,above,within025:same};
}
console.log(JSON.stringify({coded,bd,bridge,bridgeSteps,tubeBins,mass,dpOps,distChecks,rawSteps,matched,compressed,largest:hist["512:6"],hist,ms:Date.now()-T}));
```
