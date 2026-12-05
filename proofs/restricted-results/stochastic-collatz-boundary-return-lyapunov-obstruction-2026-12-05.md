# A logarithmic Lyapunov obstruction for the stochastic Collatz boundary-return chain

Founding research direction: BUGZ. AI-assisted proof and exact replay: ChatGPT.
Recorded 2026-12-05T18:33:11.942Z UTC (not notarized).

**Scope.** [Althöfer's €300 Prize 0](https://althofer.de/collatz-prizes.html) asks for almost-sure absorption from every positive odd starting value. The theorem below rules out a class of proof strategies on the actual positive integers. It does not prove escape, recurrence, or the conjecture. [Doumas and Papanicolaou](https://arxiv.org/abs/1503.03658) discuss this fair ±1 case and obtain recurrence results for a different offset law. The local two-adic behavior and the general question are not attributed as new. We use [the earlier BUGZ sign-tube exit law](https://github.com/onethewar/sluts/blob/45d002b8f3e7ec33115877d35e2be9404564ed3f/proofs/restricted-results/stochastic-collatz-sign-tube-exit-law-2026-12-05.md); that paper only ruled out a per-step power-of-log potential. Here the comparison is at the **next boundary visit**, not at a fixed number of steps or at an artificial exit. Outside literature priority and external review are unverified.

## Theorem

Let B be the set of positive odd integers congruent to 3 or 5 modulo 8. Run the fair-coin chain n ↦ odd(3n±1) with independent coins. From x∈B let T be the next time at B or at the absorbing state 1. For any c,α>0 there is no finite-real-valued V on B∪{1} with V(n) ∼ c(log n)^α as n→∞ through B and E_x V(X_T)≤V(x) for all sufficiently large x∈B.

More precisely, set β=(log₂3)/2, ρ=(2 log₂3)/3, and x_K=(8(1+2^K)−1)/3 for even K≥4. Along these starts,

    liminf E[V(X_T)] / V(x_K) ≥ (1 + (ρ β^(1/12))^α)/2 > 1

for any V with the stated asymptotic, whether or not the drift inequality is assumed.

## Proof

**Tubes and a uniform lower bound.** Outside B and 1 there is a sign s∈{−1,1} with depth r=ν₂(n−s)≥3. At every step while r≥3, state s+2^r m (odd m>0) goes to s+3·2^(r−A)m with A an independent fair choice of 1 or 2: opposite sign gives A=1 and same sign gives A=2. Stop the tube at depth 2 or 1. Writing L=r−2 for the threshold, τ for first time S_t=ΣA reaches L, the exit exponent loss is S_τ=L or L+1. Exact hit gives depth 2 and therefore B; overshoot has probability (1−(−1/2)^L)/3, by the recurrence averaging the two previous thresholds with values 0 at 0 and 1 at −1. Thus from every tube the chance of reaching B by its end is at least 1/2. No positive integer tube can hit 1 (post-step n−s≥6). If a tube exits outside B, another starts. The number Y of tubes to reach B when starting outside B is stochastically bounded by a geometric variable of parameter 1/2, so E Y≤2; if already at B the count is zero.

For every such tube its exit z satisfies z−s=(n−s)3^τ2^(−S_τ)≥(n−s)^β. Indeed τ≥S_τ/2, S_τ≤log₂(n−s), and β<1. Consequently log z≥β log n−(1+β)log 2. Fix C≥(1+β)log 2/(1−β) and write ℓ(n)=log n+C. Every tube exit satisfies ℓ(z)≥βℓ(n); over Y tubes the factor is at least β^Y.

**An actual boundary reset.** For even K put y=1+2^K and x=x_K. Then x is an integer congruent to 5 mod 8; its two transitions are y (valuation 3, plus branch) and 4y−1≡3 mod 8 (valuation 1, minus branch). The latter already returns to B, with ℓ(4y−1)/ℓ(x)→1. Conditional on the plus branch, follow the tube at y and call its exit z. With L=K−2, the strong law and S_τ∈{L,L+1} show τ/L→2/3 in probability (indeed almost surely under the common increment coupling). The exit z=1+3^τ2^(K−S_τ) thus satisfies ℓ(z)/ℓ(x)→ρ in probability. This ratio is uniformly bounded, because τ≤L.

**Parity and the two short tubes.** Exact hit returns directly to B. On overshoot z=1+2·3^τ. If τ is even then z≡3 mod 8 and returns. If τ is odd, ν₂(z+1)=3 (since 3^τ≡3 mod 8). This first auxiliary tube has just one step; its low branch goes to B and its high branch goes to b=(1+3^(τ+1))/2. If b is not in B it is in a tube centered on +1 of depth 1+ν₂(τ+1)=O(log K). For the depth identity, write τ+1=2q; ν₂(9^q−1)=3+ν₂(q), by factoring odd powers and noting every squaring contributes one extra factor 2. This second auxiliary tube needs O(log K) steps and independently reaches B at its end with conditional probability at least 1/2. If either auxiliary tube already returns, stop there.

Probability of overshoot with odd τ tends to 1/6. In fact F_L=E[(-1)^τ 1_{overshoot}] satisfies F_L=−(F_(L−1)+F_(L−2))/2 for L≥1, with F₀=0, F₋₁=1. Its roots (−1±i√7)/4 have modulus 1/√2, so F_L→0. The overshoot probability tends to 1/3. Hence conditional on entering y, the probability of not having returned after the main tube and available short tubes has limsup at most (1/6)(1/2)(1/2)=1/24. Let Y count any subsequent tubes, zero if already returned. Fresh coin flips in each give limsup E[Y]≤2/24=1/12. For these starts the boundary return is almost sure, never visiting 1 before that return.

**Positive growth at the genuine return.** At the end of the main and available short tubes, let R denote the ratio of shifted logarithms to ℓ(x). The short tubes change the ordinary log by at most O(log K) uniformly, using the exact within-tube multipliers 3/2 and 3/4 for n−s; switching between n and n−s adds bounded endpoint corrections. Thus R→ρ in probability and R is uniformly bounded. The final ratio is at least R β^Y, even if R and Y are dependent. For α>0, bounded convergence in probability gives E|R^α−ρ^α|→0. Jensen gives Eβ^(αY)≥β^(α E[Y]); so the conditional liminf of the expected final ratio to power α on the plus branch is at least (ρ β^(1/12))^α. The other branch contributes 1 in the limit. To transfer to V, for each ε>0 use V(n)≥(c−ε)ℓ(n)^α−C_ε everywhere on B, then divide by V(x)∼cℓ(x)^α and take ε down to zero. Infinite positive expectations, if present, also violate the inequality. Finally β>19/24 because 3^12>2^19, and (4/3)^6(19/24)^7>1 by integer comparison. As ρ=4β/3 and β<1, even ρβ^(1/6)>1, hence ρβ^(1/12)>1 (approximately 1.0363588222494595). This proves the claim. □

## Evidence and residual

Nine even K=4,…,20 starting fixtures checked directly by integer coin trees: 21,879 main tree nodes, 10,944 terminal paths, 8,340 short-tube branch edges. Exact dyadic path counts agreed with the overshoot probability and signed-parity recurrence for all nine and obeyed the incomplete-return bound. Separate exact checks use 512 odd exit times through 1023 for the auxiliary depth identity; integer inequalities certify the positive constant independently of floating point. Local elapsed 25 ms for these controls, not a speed comparison. The lower-bound proof is uniform in K and is not inferred from the bounded checks.

The theorem excludes even asymptotically smooth power-of-log potentials on the reduced boundary chain. It does not exclude strongly arithmetic potentials, a different stopping set, more elaborate history-dependent constructions, or non-Lyapunov proof routes. The boundary-residue conditioning needed for universal absorption remains unresolved. No prize submission, payment, or external review.

```js
const t0=Date.now(),need=(b,m)=>{if(!b)throw Error(m);};
const bound=n=>{const x=n&7n;return x===3n||x===5n;};
function vd(x){let v=0;while(!(x&1n)){x>>=1n;v++;}return v;}
function step(n,e){const a=3n*n+e,k=vd(a);return [a>>BigInt(k),k];}
let starts=0,cells=0,terminal=0,auxEdges=0,shallow=0,digitCases=0;const summary=[];
for(let K=4;K<=20;K+=2){
 const y=1n+(1n<<BigInt(K)),x=(8n*y-1n)/3n,L=K-2,scale=2*K+4,D=1n<<BigInt(scale);
 need(bound(x)&&step(x,1n)[0]===y&&step(x,-1n)[0]===4n*y-1n&&bound(4n*y-1n),"initial reset");starts++;
 let oddOver=0n,over=0n,fail=0n,total=0n,signed=0n;
 const weight=t=>1n<<BigInt(scale-t);
 function second(n,t,r){if(r<=2){if(!bound(n))fail+=weight(t);return;}
   for(const e of [-1n,1n]){const [z,k]=step(n,e);auxEdges++;second(z,t+1,r-k);}
 }
 function main(n,t,S){
  cells++;need(n===1n+3n**BigInt(t)*(1n<<BigInt(K-S)),"main affine");
  if(S>=L){terminal++;total+=weight(t);if(S===L){need(bound(n),"exact exit");return;}
   over+=weight(t);signed+=(t%2?-1n:1n)*weight(t);
   if(t%2===0){need(bound(n),"even overshoot");return;}oddOver+=weight(t);
   need(!bound(n)&&vd(n+1n)===3,"odd overshoot");
   const [low]=step(n,1n),[high]=step(n,-1n);
   auxEdges+=2;
   need(bound(low)&&high===(1n+3n**BigInt(t+1))/2n,"depth three");
   if(bound(high))return;
   const r=1+vd(BigInt(t+1));need(vd(high-1n)===r,"shallow next tube");shallow++;
   second(high,t+1,r);return;}
  for(const e of [-1n,1n]){const [z,k]=step(n,e);main(z,t+1,S+k);}
 }
 main(y,0,0);
 const stored0=1n<<BigInt(scale-L),sg=L%2?-1n:1n;
 need(total===D&&3n*over===D-sg*stored0&&4n*fail<=oddOver,"dyadic probability");
 // Signed parity recurrence, scaled by 2^L.
 let P=0n,Q=-1n;for(let j=2;j<=L;j++){[P,Q]=[Q,-Q-2n*P];}
 need(signed===Q*stored0&&2n*oddOver===over-signed,"signed parity recurrence");
 summary.push({K,odd:Number(oddOver)/Number(D),pending:Number(fail)/Number(D)});
}
for(let t=1;t<=1023;t+=2){
 const p=3n**BigInt(t),z=1n+2n*p,b=step(z,-1n)[0];need(vd(z+1n)===3&&bound(step(z,1n)[0])&&b===(1n+3n*p)/2n&&vd(b-1n)===1+vd(BigInt(t+1)), "long parity/depth test");digitCases++;
}
need(3n**12n>2n**19n&&4n**6n*19n**7n>3n**6n*24n**7n,"growth constant certificate");
const result={starts,cells,terminal,auxEdges,shallow,digitCases,summary,ms:Date.now()-t0};console.log(result);
```
