# Erdős #49: prime extremality after adding sparse powerful and smooth composites

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT Dot. Clock timestamp 2026-12-06T14:32:30.594Z UTC (not notarized); scheduled 2026-12-06 14:30 UTC. This is a strict-chain result on a restricted universe, not the unrestricted [exact prize question](https://conjectures.io/problems/erdos49-erdos-49-variants-primes-maximal).

## Theorem

Fix a finite set K of integers at least two and a finite collection of composite families E_i. Suppose #E_i∩[1,x]=O(x^βᵢ) and every sufficiently large c in E_i satisfies c−φ(c)≥c^αᵢ, with max(βᵢ,7/12)<αᵢ<1. Allow all primes, composites kp with k in K and p prime, the E_i, and any finite list of additional composites. For this universe the maximal strict totient-chain length F(N) has eventually constant excess over π(N). There exists a cutoff such that after deleting only the composite values below it, F(N)=π(N) for every N≥2. The cutoff is existential here, not a computed threshold.

In particular the sparse additions can include **all powerful numbers except prime squares**, and **all composites whose largest prime factor is at most a fixed power of log c**, simultaneously. It also applies to any subfamily thereof containing all the primes. A powerful number has exponent at least two at every prime divisor. These additions are not subject to a bounded-cofactor representation.

## Proof

For a composite c write J(c) for the primes p with φ(c)<p<c. In any strict composite chain C, the primes compatible with all its elements are exactly the primes outside ∪J(c): a later prime always has larger totient, and an earlier prime fails strictness precisely if p−1≥φ(c). Compatible primes can all be added simultaneously. The integer 1 is dispensable, substituting prime 2 if needed for N≥2. Thus the excess is the maximum of |C|−|∪J(c)|. Split the J(c) into connected components in their prime-set intersection graph, treating empty J(c) as isolated. Their contributions to the excess add. For a nonempty connected component whose composite minimum is a and maximum is b, the union is exactly the run of primes in (φ(a),b): the left and right prime-index endpoints are ordered along C, and connectedness rules out a gap. We show that all components with sufficiently large b have nonpositive excess.

**A strict density margin for the fixed cofactors.** For sufficiently large c=kp write λ_k=φ(k)/k, so φ(c)=λ_k c−φ(k); p no longer divides k. Equal λ_k values have identical prime supports: the largest prime of the support survives as the largest prime in the reduced denominator of ∏(1−1/q), then strip its factor and repeat. Conversely the support determines λ. For a fixed support P, the sum of reciprocals of *all* integers with precisely that support equals ∏_{q∈P}(q−1)⁻¹≤1. Since K is finite and P nonempty, the reciprocal sum in any λ-class of K is strictly below one. Let σ<1 be the maximum. If K is empty skip this fixed-cofactor argument. Put ζ=max_k λ_k<1.

Write L(x)=∫₂ˣ du/log u. Given η>0 and endpoints sufficiently large, any strict chain of the fixed-cofactor composites, with min a₀ and max b₀, has at most
  σ(L(b₀)−L(a₀))+η L(b₀)
terms. To prove this, choose a fixed γ>1 smaller than every ratio of two distinct λ values greater than one (arbitrary γ>1 if there is only one λ). Divide [a₀,b₀] into geometric bins of ratio γ anchored downwards at b₀. In a bin, λ cannot decrease along a strict chain once all indices are large: if c<d≤γc and λ_c>λ_d, then φ(c)−φ(d)≥(λ_c−γλ_d)c−max_kφ(k)>0. Each bin therefore has at most |K| consecutive runs of a single λ class. On the range [u,v] of one run, counting each possible k separately using the prime number theorem bounds its count by σ(L(v)−L(u))+ε L(v), uniformly for v≥u sufficiently large. Here π(w/k)=L(w)/k+o(L(w)) for each fixed k, and finitely many endpoint rounding errors are absorbed by taking the threshold large. The disjoint run ranges sum to at most L(b₀)−L(a₀). The errors are summable uniformly in a₀: for large x, L(x) log x≤2x implies L(t)/L(b₀)≤√(t/b₀) for large t≤b₀. Summing that bound over the geometric-bin endpoints and their at most |K| runs allows ε to be chosen so the total error is at most η L(b₀).

Now take any connected component ending at b with at least one sufficiently large fixed-cofactor composite; let a₀ be the first such term. Its largest fixed-cofactor term is ≤b, so the preceding count is ≤σ(L(b)−L(a₀))+η L(b). The component prime union contains all primes in (φ(a₀),b), at least L(b)−L(ζa₀)−η L(b) for large endpoints, again by the prime number theorem. For large a₀ we have L(ζa₀)≤(1−κ)L(a₀) with κ=(1−ζ)/2>0. Subtracting the count of fixed-cofactor terms leaves at least (min(1−σ,κ)−2η)L(b) prime slots. Choose η smaller than one quarter of the minimum. That surplus absorbs the O(1) small exceptional terms and all the sparse families, each O(b^βᵢ)=o(L(b)).

**Purely sparse components.** If a component has no sufficiently large fixed-cofactor term, it consists of terms from the finitely many E_i plus at most a bounded number of early or explicitly added terms. For each E_i that occurs, let aᵢ be its first term in this component (early members may be treated as additional bounded terms). If b≥2aᵢ, the prime union includes the primes in (b/2,b), which are ≫b/log b. Otherwise choose fixed max(βᵢ,7/12)<θᵢ<αᵢ. Since aᵢ>b/2, for large b its defect c−φ(c) at c=aᵢ exceeds b^θᵢ. The prime union therefore includes the primes in (b−b^θᵢ,b), of number ≫b^θᵢ/log b by [the prime number theorem in short intervals above exponent 7/12](https://doi.org/10.4153/cjm-1982-095-9). In either case the total possible number O(b^βᵢ) of E_i terms is o(the size of the union). This holds family-by-family, even when the families have different exponents, so summing finitely many such estimates absorbs them all; the union also tends to infinity and absorbs the bounded terms. The same prime lower bounds show that an isolated J(c) is nonempty whenever c in any allowed family is sufficiently large. Thus no deficit component can have arbitrarily large endpoint b. Delete all components contributing nonpositive excess from any maximizing chain. Every remaining component ends below a fixed cutoff; this proves stabilization and the claim after deleting early composites.

**Powerful and smooth instantiations.** Each powerful n has a representation n=u²v³ with v squarefree (subtract exponent three exactly for odd prime exponents). The count is O(√x Σ_{v≥1}v^(−3/2))=O(√x). Unless n is a prime square, its smallest prime p satisfies p≤n^(1/3): this follows from a prime exponent ≥3 if only one prime divides it, or n≥p⁴ if there are at least two distinct primes. Thus n−φ(n)≥n/p≥n^(2/3), and use (β,α)=(1/2,2/3). No statement about arbitrary prime squares is made.

For the smooth example put A₀=max(1,A) where A is the fixed exponent in (log n)^A. The elementary Rankin bound with s=1−1/(2A₀) gives
  #{n≤x : P⁺(n)≤(log x)^A} ≤ x^s ∏_{p≤(log x)^A}(1−p^(−s))⁻¹ = x^s exp(O_A(√log x)).
The product estimate follows by bounding the sum of p^(−s) by the sum over all positive integers up to (log x)^A. The variable smoothness threshold (log n)^A is at most this fixed threshold for n≤x. Take β=1−1/(4A₀) and α=1−1/(8A₀). Every sufficiently large such composite has defect at least n/(log n)^A ≥ n^α. Therefore both exceptional examples can be admitted together.

## Comparison, verification, and residual

- [Tao's theorem](https://link.springer.com/article/10.1007/s44007-024-00115-z) proves the unrestricted asymptotic but not the exact strict prime-extremality variant. [Yi Yu's restricted cofactor preprint](https://aixiv.online/abs/2612.00878) states stabilization even for certain growing cofactors, stronger than our fixed-cofactor lane alone. The extension here is the sparse-composite union: e.g. large prime cubes do not meet that preprint's stated small-cofactor condition. This does not assert that all of Yu's growing-cofactor families can be combined by this proof. No earlier priority claim.
- Relative to the [100-million exact replay](https://github.com/onethewar/sluts/blob/9d1d98df725d318c77a2f4a57ddeb191972522c7/proofs/restricted-results/erdos-49-strict-prime-extremality-100-million-2026-12-06.md), this supplies an unbounded restricted argument rather than a larger finite bound. 4,234,979/4,234,979 retained rows checked by independent Fenwick longest-chain and patience updates for six mixed families through 2,000,000, with 3,839 separate trial-division checks. The sieve found 2,664 admitted powerful nonsquares-of-primes (and excluded 223 prime squares from that lane) and 197,431 log²-smooth composites. These sets may overlap each other or the bounded cofactors; only the code's union is counted. 25,000 sampled pure-powerful windows had no deficit (minimum excess 20); 8,191 support/slope checks and 308,256 within-bin separations. Measured 12,614 ms, with 35,458,941 Fenwick reads and 49,224,796 writes. No external certification or paid computation.
- Remaining: prime squares, unrestricted composite factorizations, and a computed reduction cutoff. No prize claim or submission.

## Reproduction (Node.js)

```js

const T=Date.now(),N=2000000,spf=new Uint32Array(N+1),ph=new Uint32Array(N+1),largest=new Uint32Array(N+1),pr=[],pix=new Uint32Array(N+1),exc=new Uint8Array(N+1),ec=new Uint32Array(N+1);
ph[1]=1;
for(let n=2;n<=N;n++){
 if(!spf[n]){spf[n]=n;ph[n]=n-1;largest[n]=n;pr.push(n);}
 for(const p of pr){const j=n*p;if(j>N)break;spf[j]=p;largest[j]=largest[n];
  if(n%p===0){ph[j]=ph[n]*p;break;}ph[j]=ph[n]*(p-1);
 }
 pix[n]=pix[n-1]+(spf[n]===n);
}
let arith=0,primeSquares=0,nonSquares=0,representation=0,checkPhi=0,tags=0;
for(let n=2;n<=N;n++){
 let m=n,strong=true,temp=n,b=1,root=1,rr=1;
 while(m>1){const p=spf[m];let e=0;while(m%p===0){m/=p;e++;}
  if(e<2)strong=false;
  if(e%2===1&&e>=3)b*=p;
  if(e>=2)root*=p**Math.floor((e-(e%2===1&&e>=3?3:0))/2);
  temp-=temp/p;rr*=p;
 }
 if(n%521===0||n===N){let m=n,v=n,p0=1;for(let p=2;p*p<=m;p++)if(m%p===0){v-=v/p;p0=p;while(m%p===0)m/=p;}if(m>1){p0=m;v-=v/m;}if(v!==ph[n]||temp!==ph[n]||p0!==largest[n])throw Error('trial division');}
 if(n%521===0||n===N)checkPhi++;
 if(strong){
  if(root*root*b*b*b!==n)throw Error("powerful representation");
  representation++;
  if(rr===spf[n]&&n===spf[n]*spf[n])primeSquares++;
  else{exc[n]=1;nonSquares++;const p=spf[n];if(p*p*p>n||ph[n]>n-n/p)throw Error("exception gap");}
 }
 ec[n]=ec[n-1]+exc[n];arith++;
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
const radical=n=>{let v=1;while(n>1){const p=spf[n];v*=p;while(n%p===0)n/=p;}return v;};
const reg=new Map(),back=new Map();
for(let n=2;n<=8192;n++){const g=gcd(n,ph[n]),q=(ph[n]/g)+"/"+(n/g),r=radical(n);
 if((reg.has(q)&&reg.get(q)!==r)||(back.has(r)&&back.get(r)!==q))throw Error("slope support");
 reg.set(q,r);back.set(r,q);tags++;
}
function width(n){const w=Math.ceil(Math.cbrt(n));let d=w*w;while(d*d*d>n*n)d--;while((d+1)**3<=n*n)d++;return d;}
let windows=0,evidenceMin=Infinity;
let seed=491206;
function rand(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*k/4294967296);}
const starts=Array.from({length:5000},()=>2000+rand(650000));
for(const a of starts)for(const b of [a,a+1,a+rand(Math.floor(2*Math.sqrt(a))),a+rand(a),Math.min(N,2*a+rand(a))]){
 const lo=a-width(a);if(lo<0)throw Error("window");
 const need=ec[b]-ec[a-1],have=pix[b-1]-pix[lo];
 if(have<need)throw Error("exception room");
 evidenceMin=Math.min(evidenceMin,have-need);windows++;
}
function appendArray(A,k){let a=0,b=A.length;while(a<b){const h=(a+b)>>1;if(A[h]<k)a=h+1;else b=h;}if(a===A.length){A.push(k);return true;}A[a]=k;return false;}
const out=[];let grows=0,allowed=0,binPairs=0,fenwickRead=0,fenwickWrite=0;
for(const b of [2,4,8,16,32,64]){
 const A=[],F=new Int32Array((N>>1)+2),D=2*b*b,X=2*b*b*b+1,bin=new Map();let cur=0, hi=X+Math.floor(X/D), local=0,allowedExc=0,smooth=0,mixed=0;
 for(let n=2;n<=N;n++){
  while(n>hi){const types=[...bin.values()].sort((a,b)=>a.n*b.d-b.n*a.d);
   for(let j=1;j<types.length;j++){if(types[j].min<=types[j-1].max)throw Error("slope order");binPairs++;}
   bin.clear();const start=hi+1;hi=start+Math.floor(start/D);
  }
  const prime=spf[n]===n, c=n/largest[n],core=!prime&&c<=b&&(c%largest[n]!==0);
  const sm=!prime&&largest[n]<=Math.log(n)**2;if(!prime&&!core&&!exc[n]&&!sm)continue;if(sm)smooth++;if(sm&&exc[n])mixed++;
  if(core&&n>=X){
   const x=ph[c],d=gcd(x,c),key=(x/d)+"/"+(c/d),prior=bin.get(key)??{n:x/d,d:c/d,min:ph[n],max:ph[n]};
   if(ph[n]!==x*(largest[n]-1))throw Error("core phi");
   prior.min=Math.min(prior.min,ph[n]);prior.max=Math.max(prior.max,ph[n]);bin.set(key,prior);
  }
  if(exc[n])allowedExc++;
  const k=(ph[n]>>1)+1, z=appendArray(A,k);let max=0;
  for(let i=k-1;i;i-=i&-i){max=Math.max(max,F[i]);fenwickRead++;}
  const v=max+1,next=v>cur;if(next)cur=v;
  if(z!==next||z!==prime||A.length!==pix[n])throw Error("prefix mismatch");
  for(let i=k;i<F.length;i+=i&-i){F[i]=Math.max(F[i],v);fenwickWrite++;}
  allowed++;local++;if(z)grows++;
 }
 out.push({b,local,allowedExc,smooth,mixed,primeCount:A.length});
}
console.log(JSON.stringify({N,arith,primeSquares,nonSquares,representation,checkPhi,tags,distinctSlopes:reg.size,windows,evidenceMin,allowed,grows,binPairs,fenwickRead,fenwickWrite,out,ms:Date.now()-T}));

```
