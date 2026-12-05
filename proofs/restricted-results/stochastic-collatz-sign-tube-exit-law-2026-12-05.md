# Exact sign-tube exit law and a Lyapunov obstruction for stochastic Collatz

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT.
Recorded 2026-12-05T17:31:01.286Z (UTC; not notarized).

**Scope.** This is a restricted theorem about the fair-coin chain in [Althöfer's Prize 0](https://althofer.de/collatz-prizes.html). It neither proves nor disproves absorption, and is not a prize claim. The long trailing-bit effect and the two local branch scales are not claimed as new: see the sponsor's discussion of stochastic variants and [the public trailing-one question](https://mathoverflow.net/questions/518291/bit-cost-of-sustaining-trailing-one-runs-in-the-stochastic-3n%C2%B11-map). The BUGZ ledger previously established tube exit parity, repeated visits to the boundary class conditional on survival, and an obstruction for a logarithm plus a separable depth correction. The contribution here is the exact stopped law and an obstruction without a separability or periodicity assumption. Literature priority and independent external review are unverified.

## Exact law

Write odd(u) for the positive odd part of the positive integer u. At each step choose a sign independently and fairly and apply odd(3n ± 1). Fix s = ±1, positive odd m, and K ≥ 3. Start at n₀ = s + 2^K m. Until the exponent remaining on n−s is at most 2, a step with sign −s gives the same center s and multiplies n−s by 3/2; a step with sign s multiplies it by 3/4. Indeed, at exponent r ≥ 3 the numerators are 2s + 3·2^r m′ and 4s + 3·2^r m′, with exact valuations 1 and 2 respectively. Thus with iid A_j uniform on {1,2}, S_t = Σ_{j≤t} A_j, and L = K−2, the first exit time is τ = min{t:S_t≥L}; for all t≤τ,
   
    n_t = s + 3^t 2^(K−S_t)m.

Write O = S_τ−L ∈ {0,1}. With binomial coefficients zero outside their standard range, for 1≤t≤L,

    P(τ=t,O=0) = 2^(−t) binom(t,L−t),
    P(τ=t,O=1) = 2^(−t) binom(t−1,L−t).

In the exact-hit case any sequence of t positive increments summing to L is eligible. In the overshoot case the last increment must be 2 and the prefix must sum to L−1. This proves the two formulas. In particular the exit value is exactly s + 3^t 2^(2−O)m.

Let E_L be Eτ for threshold L, and set E₀ = E₋₁ = 0. The first-step recurrence E_L = 1+(E_(L−1)+E_(L−2))/2 for L≥1 has the unique solution
   
    E_L = (2/3)L + (2/9)(1−(−1/2)^L).

The corresponding overshoot probability is (1−(−1/2)^L)/3: it satisfies the same homogeneous averaging recurrence with starting values 0,1 at 0,−1. As τ≤L, E S_τ=(3/2)Eτ by summing E[A_j 1_{τ≥j}] for j≤L; the indicator is determined before increment j. Hence the exact expected log gain in n−s is
   
    E log((n_τ−s)/(n₀−s)) = (log 3 − (3/2) log 2) E_L > 0.
   
This stopped expansion is compatible with later contraction.

## No power-of-log one-step Lyapunov function

**Theorem.** For any α>0 and c>0 there is no finite real V on the positive odd integers satisfying both V(n) ∼ c(log n)^α as odd n→∞ and E[V(n_next) | n]≤V(n) outside a finite set.

**Proof.** Keep m and s fixed, let K→∞, and couple all thresholds by the same iid increment sequence. The strong law S_t/t→3/2 and S_τ∈{L,L+1} imply τ/L→2/3 almost surely. Therefore
   
    log(n_τ)/log(n₀) → ρ := (2 log 3)/(3 log 2) = 1.056641667... > 1.

The logarithm ratio is bounded deterministically for all sufficiently large K by the exact exit formula and τ≤L. Every visited state, not just the exit, tends to infinity uniformly over the coin histories, since n_t−s=2^K m∏_{j≤t}(3/2^A_j)≥2^K m(3/4)^K=(3/2)^K m. Consequently (E[V(n_τ)]/V(n₀)→ρ^α) by the uniform asymptotic and bounded convergence. Yet the stopped process V(n_(t∧τ)) is a supermartingale for all sufficiently large K: before τ every state lies outside the exceptional finite set. It has finitely many possible states for each K, and τ≤L, so iterating conditional expectations yields E[V(n_τ)]≤V(n₀). Contradiction. □

The same argument is quantitative without an asymptotic equality: if b=liminf V(n)/(log n)^α is positive and finite, any such supermartingale must obey liminf over K of V(s+2^K m)/(log(s+2^K m))^α≥bρ^α, for each fixed positive odd m and either sign. For any ε>0 use V(n)≥(b−ε)(log n)^α uniformly at exit, then let ε decrease to zero. In particular a candidate bounded globally between two positive multiples of (log n)^α needs asymptotic upper-to-lower ratio at least ρ^α. This is a necessary constraint, not a sufficient potential construction. It does not apply directly to the embedded chain that skips the tube and compares boundary returns.

## Reproduction

Independent small raw branch enumerator vs. affine law: 140/140 fixtures (both signs, five odd multipliers, 14 entrance depths), 51,340 raw branch edges, 25,810 terminal paths. Separate exact transition-count dynamic program vs. binomial formula, mass, time and overshoot: 256/256 thresholds, 2,845,568 nonzero transition updates. Local combined elapsed 567 ms once, not a benchmark against prior software. Arbitrary K follows from the proof, not the finite replay. Copy the following to a JavaScript console or run under Node.js (replace text with console.log if desired).

```js
const begin=Date.now();let fixtures=0,edges=0,leaves=0,laws=0,cells=0;
const need=(v,msg)=>{if(!v)throw Error(msg);};
function odd(x){while(!(x&1n))x>>=1n;return x;}
function choose(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;}
for(let L=1;L<=256;L++){
 const h=Array.from({length:L},()=>0n);h[0]=1n;let mass=0n,mean=0n,last=0n;
 for(let t=1;t<=L;t++){
  const y=Array(L).fill(0n),out=[0n,0n];
  for(let x=0;x<L;x++)if(h[x])for(let j=1;j<=2;j++){const z=x+j;if(z<L)y[z]+=h[x];else out[z-L]+=h[x];cells++;}
  h.splice(0,L,...y);
  need(out[0]===choose(t,L-t)&&out[1]===choose(t-1,L-t),"exit law");
  const c=1n<<BigInt(L-t);mass+=c*(out[0]+out[1]);mean+=c*(out[0]+out[1])*BigInt(t);last+=out[1]*c;
 }
 const D=1n<<BigInt(L),sign=L%2?-1n:1n;
 need(mass===D&&9n*mean===BigInt(6*L+2)*D-2n*sign&&3n*last===D-sign,"mass, time, overshoot");laws++;
}
for(const s of [-1n,1n])for(const m of [1n,3n,5n,17n,1025n])for(let K=3;K<=16;K++){
 const L=K-2,counts=new Map();
 function dfs(n,t,a){
  need(n===s+3n**BigInt(t)*(m<<BigInt(K-a)), "raw state vs affine state");
  if(a>=L){const key=t+","+(a-L);counts.set(key,(counts.get(key)||0n)+1n);leaves++;return;}
  for(const eps of [-1n,1n]){edges++;dfs(odd(3n*n+eps),t+1,a+(eps===s?2:1));}
 }
 dfs(s+(m<<BigInt(K)),0,0);
 for(let t=1;t<=L;t++)for(let o=0;o<=1;o++)need((counts.get(t+","+o)||0n)===(o?choose(t-1,L-t):choose(t,L-t)),"raw exits");fixtures++;
}
console.log({fixtures,edges,leaves,laws,cells,ms:Date.now()-begin});
```

**Residual:** Analyze drift or recurrence for the actual boundary-return chain, where exceptionally deep tubes can be entered from a low-depth boundary. No global absorption proof, no formal kernel certification, no sponsor submission.
