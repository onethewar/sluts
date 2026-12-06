# Fair stochastic Collatz: exact Haar return law and obstruction to continuous residue-weighted log powers

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT. Recorded 2026-12-06T21:31:31.872Z UTC (not notarized).

Use the independently fair signs in [Althöfer's stochastic Collatz Prize 0](https://althofer.de/collatz-prizes.html). On positive odd integers the raw step is the odd part of 3x±1, and 1 is absorbing. Let B be the odd values of residues 3 and 5 modulo 8. For a start in B, let R be the next positive-integer visit to B or to 1. In the 2-adic process, let the return be the next visit to B.

**Results.** For the raw 2-adic process started with normalized Haar measure on B, let T be the return time and L the total number of removed factors of two. The terminal 2-adic value is Haar on B and independent of the pair (T,L). Its generating function is

    E[u^T z^L] = u A(z)/(1−u C(z)),
    A(z) = z/4 + (z/2)^3/(1−z/2),
    C(z) = z/4 + z²/4.

In particular, T is geometric with success probability 1/2, E[T]=2 and E[L]=4. Separately, for every α>0 there is **no** finite real supermartingale potential for all sufficiently large positive starts in B of the form

    V(n) / (ln n)^α = w(n) + o(1),

where w is any strictly positive continuous function on the 2-adic boundary B and the o(1) is along positive n→∞ in B. This excludes every fixed power-of-two finite-residue weighting, as well as uniformly approximable infinite-bit weights. It does not prove or disprove fixed-start absorption.

## Raw Haar stationarity and exact reversed kernel

Take normalized Haar measure μ on the odd 2-adic integers. For a fixed sign ε and a raw valuation v≥1, prescribing an odd output y modulo 2^m is equivalent to the one input congruence

    3x+ε ≡ 2^v y  (mod 2^(v+m)).

The input residue is odd and unique. Conditioning on sign, it has mass 2^(−v−m+1). Thus μ is stationary for the forward raw chain, and in reverse, conditional on the current y, the sign is fair and v is independent with probability 2^(−v). The preceding state is x=(2^v y−ε)/3. Undefined forwards at zero numerators form a μ-null set, also null along the stationary process at every finite time.

For reverse steps, membership of x in B depends on v as follows. If v=1, exactly one of the two signs puts x in B, whichever y modulo 4 occurs. If v=2, neither does: the two residues are 1 and 7. If v≥3, both do: the residues are 3 and 5. The joint generating weights for hitting B and continuing outside are therefore A and C above, independent of y even before averaging. This gives the geometric series for the first previous B, which is almost surely finite. For every finite excursion, its forward path mass under stationary μ equals the mass of the reversed path under the reversed kernel. Dividing by μ(B) at either end gives the forward return law under μ conditioned on B: the same (T,L) law independent of its terminal value. In particular the forward 2-adic boundary kernel Q preserves μ_B, the normalized Haar measure on B. Differentiating at u=z=1 yields the stated means. The corresponding mean logarithm of the multiplicative coefficient is 2ln 3−4ln 2<0 **for this Haar return law**, not a drift estimate for every positive integer.

## Continuous residue weights force an invariant constant

Suppose such a V exists. Since w has a positive minimum on the compact boundary, V tends to infinity there and can be made nonnegative by adding a constant, including at 1. Fix a 2-adic boundary start x with almost-sure finite Q-return and no zero numerator on that path, and positive starts n_j tending to infinity and converging 2-adically to x. For any fixed finite successful sign word of the 2-adic return, its valuations and boundary tests eventually agree for n_j. The positive-integer return along that word is then an affine function c n_j+d with a fixed positive c, so its logarithm divided by ln n_j tends to one and its residues converge to the 2-adic terminal state. Thus continuity and Fatou's lemma for the common sign-sequence coupling give w(x)≥Qw(x) for μ_B-almost every x. No finite-size distribution of positive integers has been assumed stationary.

Integrate using μ_B invariance to obtain equality almost everywhere. Under the stationary boundary pair (X,Y), the expectation of (w(Y)−w(X))² vanishes: the marginal second moments agree and E[w(Y)|X]=w(X). Hence almost every start has the same weight at every finite admissible first-return sign word of positive probability.

To see constancy, let F select the unique sign whose step removes one factor of two. On the two residue classes modulo 4 it is x↦(3x−1)/2 or x↦(3x+1)/2, respectively. Each branch maps its cylinder bijectively to all odd values, expanding by one binary digit, and preserves Haar measure after combining the branches. Consequently from any boundary cylinder modulo 2^m, F^(m−1) maps onto all odd values with positive measure for the preimage of every target cylinder. Between start and a terminal boundary cylinder, each successive deterministic F return is an admissible Q-return word, of probability 2^(−length). By Haar preservation of F the exceptional null set for equality can be avoided at every intermediate point. Thus there exist equal-weight points in any specified pair of boundary cylinders of equal precision. If continuous w were nonconstant, at sufficiently fine precision two cylinders would have disjoint weight ranges, a contradiction.

Now w is a positive constant. The [previous actual boundary-return obstruction](https://github.com/onethewar/sluts/blob/4612957b8f8789627637fd3dfba8b58366b3ae8b/proofs/restricted-results/stochastic-collatz-true-boundary-return-log-obstruction-2026-12-06.md) then applies: along x_K=3+2^(K+3) the boundary logarithmic ratio converges to equal masses at 1 and 2log₂(3)/3>1, forbidding a constant-weight log power. This proves the final assertion. The same argument permits nonnegative nonzero continuous w if V is separately bounded below.

## Replay and limits

Before: one-step return potential excluded for a constant asymptotic weight. After: any continuous residue multiplier of a positive log power is excluded; the exact stationary joint renewal law is added. The replay verifies 4,064 raw Haar cylinder counts, 87,380 ordered deterministic boundary-cylinder reachability pairs, 76/76 exact truncated terminal masses against the generating function across five precision/deadline grids, and 640 independent BigInt first-return vector comparisons. The largest implemented grid certifies 33,670,176,768/34,359,738,368 of its truncated Haar paths with output precision preserved. Work: 130,048 raw inputs, 1,514,608 one-bit deterministic steps, 461,928 DP vector nodes, 4,616 independent branches, 357 coefficient terms. Replay 2.641 s. These are finite controls for the exact arguments, not fixed-integer absorption statistics.

Residual: positive-integer absorption remains open; possible methods include discontinuous valuation-dependent scales, longer stopping constructions not represented by the stated asymptotic, and non-Lyapunov approaches. No external submission, paid work, or prize claim.

Save the following as `replay.js` and run `node replay.js`.

```js

const T0=Date.now(),B=x=>x%8===3||x%8===5,md=(x,m)=>(x%m+m)%m;
const stat={rawSource:0,histogramCells:0,detInputs:0,detSteps:0,detPairs:0,vectorNodes:0,rawTreeNodes:0,rawChecked:0,bins:0,generatingTerms:0};
const nu=(x)=>{let v=0;while(x%2===0){x/=2;v++;}return [v,x];};
for(let m=2;m<=8;m++){
 const d=2**m,p=m+8,L=2**p;
 for(const e of [-1,1]){
  const A=Array.from({length:9},()=>new Int32Array(d/2));
  for(let x=1;x<L;x+=2){stat.rawSource++;const v=md(3*x+e,L);if(!v)continue;const [j,u]=nu(v);if(j<=8)A[j][(u%d)>>1]++;}
  for(let j=1;j<=8;j++)for(const count of A[j]){stat.histogramCells++;if(count!==2**(p-m-j))throw Error('raw stationary cylinder');}
 }
}
for(let m=3;m<=10;m++){
 const d=2**m,L=2**(2*m-1),pairs=new Uint8Array(d*d);
 for(let x=3;x<L;x+=2)if(B(x)){
  stat.detInputs++;let z=x;
  for(let j=0;j<m-1;j++){z=(3*z+(z%4===1?-1:1))/2;stat.detSteps++;}
  if(B(z))pairs[(x%d)*d+(z%d)]++;
 }
 for(let a=3;a<d;a+=2)if(B(a))for(let z=3;z<d;z+=2)if(B(z)){
  stat.detPairs++;if(pairs[a*d+z]!==1)throw Error('boundary cylinder reachability');
 }
}
function known(m,P,H,independent){
 const D=2**m,targets=Array.from({length:D},(_,i)=>i).filter(B),order=new Map(targets.map((r,i)=>[r,i])),scale=2**H;
 const memo=new Map(),Z=new Uint32Array(targets.length),acc=(a,b)=>{for(let i=0;i<a.length;i++)a[i]+=b[i];};
 function F(x,b,h,initial=false){
  if(b<m)return Z;
  const key=x+':'+b+':'+h+'|'+initial;
  if(memo.has(key))return memo.get(key);
  const R=new Uint32Array(targets.length);stat.vectorNodes++;
  if(!initial&&B(x)){R[order.get(x%D)]=2**h;}
  else if(h){const d=2**b;for(const e of [-1,1]){const a=md(3*x+e,d);if(a){const [v,y]=nu(a);acc(R,F(y,b-v,h-1));}}}
  memo.set(key,R);return R;
 }
 function raw(x,b,h,initial,R){
  if(b<m)return;stat.rawTreeNodes++;
  if(!initial&&B(Number(x%8n))){R[order.get(Number(x%BigInt(D)))]+=2**h;return;}
  if(!h)return;
  for(const e of [-1n,1n]){
   let t=3n*x+e,k=0,bits=b;while(bits&&t%2n===0n){t/=2n;k++;bits--;}
   if(bits>=m)raw(t,b-k,h-1,false,R);
  }
 }
 let min=Infinity,max=0,sum=0,source=0;const total=Array(targets.length).fill(0);
 for(let x=3;x<2**P;x+=2)if(B(x)){
  source++;const v=F(x,P,H,true);
  if(independent){const R=new Uint32Array(v.length);raw(BigInt(x),P,H,true,R);
   if(R.some((q,i)=>q!==v[i]))throw Error('independent return');stat.rawChecked++;}
  acc(total,v);
 }

 const budget=P-m;
 let C=[1],pred=0;
 for(let t=1;t<=H;t++){
  for(let d=0;d<C.length;d++)for(let v=1;v+d<=budget;v++){
   const a=v===1?1:v===2?0:2;if(!a||!C[d])continue;
   pred+=a*C[d]*2**(budget+H-d-v-t);stat.generatingTerms++;
  }
  const nxt=Array(Math.min(budget+1,C.length+2)).fill(0);
  for(let d=0;d<C.length;d++){if(d+1<nxt.length)nxt[d+1]+=C[d];if(d+2<nxt.length)nxt[d+2]+=2*C[d];}C=nxt;
 }
 if(total.some(x=>x!==pred))throw Error('renewal generating function');
 const per=source*scale/targets.length;
 for(const x of total){stat.bins++;if(x>per)throw Error('truncated incoming mass exceeds Haar capacity');min=Math.min(min,x);max=Math.max(max,x);sum+=x;}
 return {m,P,H,source,targets:targets.length,known:sum,denominator:source*scale,per,min,max,probability:sum/(source*scale)};
}
const laws=[[4,9,7,true],[5,11,9,true],[6,14,12,false],[6,17,17,false],[7,18,19,false]].map(x=>known(...x));
const result={stat,laws,ms:Date.now()-T0};console.log(JSON.stringify(result));

```
