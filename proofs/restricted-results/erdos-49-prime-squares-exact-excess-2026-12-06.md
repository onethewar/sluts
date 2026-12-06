# Erdős #49: exact prime-square excess and a sparse bound on its growth

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT. Recorded 2026-12-06T16:02:45.641Z UTC (not notarized). This addresses the strict-chain variant of [Erdős #49](https://www.erdosproblems.com/49), not the weak variant or the unrestricted strict conjecture.

## Statement

Let U contain all primes, an arbitrary subset of prime squares, and the composites allowed by the [fixed-cofactor and sparse-family theorem](https://github.com/onethewar/sluts/blob/599e73b7f3255138e3004fba259ccc393f266053/proofs/restricted-results/erdos-49-sparse-composite-extension-2026-12-06.md): finitely many fixed-cofactor forms kp, finitely many finite additions, and finitely many families E_i with count O(x^β_i) and eventual defect c−φ(c)≥c^α_i for max(β_i,7/12)<α_i<1. Use square membership in the union, regardless of how it was admitted. Let F_U(N) be the maximum strict increasing-totient subsequence length on U∩[2,N], and let B_U(N) count the admitted prime squares p²≤N for which (p²−p,p²) contains **no prime**.

There is a cutoff which can be chosen to be an integer square M, such that for every N≥M,

`F_U(N) − π(N) = F_U(M) − π(M) + B_U(N) − B_U(M)`.
In particular admitting **all** prime squares, all other powerful numbers, and the prior fixed-cofactor and polylogarithmically smooth families simultaneously adds at most O_ε(N^(0.07+ε)) excess above a constant. After excluding the empty-window prime squares there is no late excess; admitting them all gives eventual constancy if and only if only finitely many of their windows are empty. If U consists only of primes and a selection of prime squares, the exact identity F_U(N)−π(N)=B_U(N) holds for all N≥2, without cutoff.

## Exact reduction

For each composite c, the conflicting primes are J(c)={prime q: φ(c)<q<c}. For any strict composite chain C, all primes outside the union of its J(c) can be inserted, and none in the union can be. This follows from q's totient q−1 and the strict comparison to φ(c); a prime after c is always compatible. Thus the excess is the maximum over C of |C|−|∪J(c)|. Decompose C into connected components by intersections of J(c), treating empty sets as isolated vertices. For a component with nonempty union, the union consists of all primes between the original endpoints φ(a) and b, where a and b are the minimum and maximum composites of the component: along the strict chain the left endpoints and right endpoints both increase, and connectedness rules out missing prime indices. Each component contributes independently to the excess.

For c=p², J(c) lies in (p²−p,p²). The windows of distinct integer roots r<s are disjoint: s²−s≥(r+1)r>r². The squares' totients are strictly increasing with their roots. Therefore square-only components are singletons, and only empty ones can yield positive excess, exactly one each. This gives the cutoff-free pure statement directly.

For a component containing at least one nonsquare:
 
1. If it contains a sufficiently large fixed-cofactor term, the earlier fixed-cofactor proof leaves a margin ≫b/log b above the number of fixed-cofactor terms. This absorbs all sparse-family terms, bounded exceptions and the at most √b prime squares. It uses exactly the prior within-slope prime count and does not count squares as fixed-cofactor terms.
2. Otherwise consider the first term a_i of each occurring sparse family after removing finitely many early exceptions. For a_i≤b/2 its interval to b contains ≫b/log b primes. For a_i>b/2, take max(β_i,7/12)<θ_i<α_i. The component union contains (b−b^θ_i,b) in prime indices, since φ(a_i)≤a_i−a_i^α_i<b−b^θ_i for large b. The [short-interval prime number theorem](https://doi.org/10.4153/cjm-1982-095-9) supplies ≫b^θ_i/log b primes. Either estimate dominates the O(b^β_i) terms of that family and also √b since θ_i>1/2. Sum the bounds on term counts relative to the same union, not the prime lower bounds, across finitely many families. If the component contains no such term, it contains an original nonsquare from a fixed finite set. For its member c the union includes all primes from φ(c) to b, and the large-b prime number theorem absorbs both the finite set and √b.

These arguments concern nonempty components; no sufficiently large nonsquare has J(c) empty, by the same earlier defect estimates. So choose M=t² above all possible endpoints of positive nonsquare-containing components. In a maximizing chain delete components with nonpositive contribution. The remaining composites through M contribute at most F_U(M)−π(M), and every later contribution comes from one bad square. This gives the upper bound. For the lower bound take an optimal composite chain at M and add every admitted bad square after M: its totient is at least (t+1)t>M, such totients increase, and no new primes are lost. This also shows that if all composites through M are removed, the excess for all N is exactly the number of retained bad squares, zero for N≤M. The proof does not compute M.

## Unconditional bound on the exceptional square count

Use [Olli Järviniemi's large-gap estimate](https://arxiv.org/abs/2212.10965): for consecutive-prime gaps g whose left prime lies in [Y,2Y] and g≥√Y, the sum of their lengths is O_ε(Y^(0.57+ε)). For an empty window with integer root p≥3, the whole interval (p²−p,p²) lies in a prime gap whose left prime ℓ<p² and length is at least p>√ℓ. This applies to integer roots, not only primes. If p²∈[X,2X], all such left primes are ≤2X. The exceptional windows are disjoint and have length at least √X. Summing the gap estimate dyadically for ℓ≤2X, with the threshold for each dyadic block met, bounds the total length available to the windows by O_ε(X^(0.57+ε)). Hence there are O_ε(X^(0.07+ε)) exceptional roots in that square range, and summing ranges gives B_U(N)=O_ε(N^(0.07+ε)). The large-gap estimate is prior art; the advancement is the exact eventual transfer from those windows to mixed-universe strict totient excess. This does not prove that every prime-square window has a prime. Nor does it rule out excess from other unrestricted composite families.

## Verification

- 78,498/78,498 prime roots ≤1,000,000 had a prime in the open window. Last square 999,966,000,289, predecessor 999,966,000,263. Largest tested square-to-previous-prime distance 246 (root 909,463); narrowest clearance above the open lower endpoint 1. Also 9,999/9,999 integer roots 2–10,000 passed. Exact bounded primality via [Jaeschke's six-base threshold](https://doi.org/10.1090/S0025-5718-1993-1192971-8), with 3,355 independent trial-primality decisions using 6,867,612 trial divisors. Measured 4,657 ms, 1,986,011 primality calls, 744,297 strong rounds, 38,504,002 modular multiplications, 2,122,048 sieve writes, 1,000,001 bytes for the root sieve array alone.
- 4,236,197/4,236,197 paired Fenwick/patience retained-row updates in six mixed universes through 2,000,000, including 1,338 repeated-in-universe square rows, versus 4,234,979 rows without mandated square admission. Every universe reached π(2,000,000)=148,933 with exact prefix equality. Measured 16,035 ms, 35,470,329 Fenwick reads and 49,237,762 writes; 3,839 trial-division controls.
- 1,279,936/1,279,936 synthetic prefix checks on 64 separately masked prime lists including 594 forced bad-square events (not evidence about actual primes), in 174 ms. The pure-square formula passed a nonzero-excess control.
- No independent external certification, no paid execution and no prize submission.

## Executable replays (package-free JavaScript)

### Square windows

```js
const t=Date.now(),U=1000000,A=new Uint8Array(U+1),pr=[];
let sieve=0,tries=0,rounds=0,mults=0,trial=0,trialVals=0,minMargin=Infinity,maxDist=0,maxP=0,end=0,last=0,bad=0,badInteger=0,smallCount=0,disjoint=0;
for(let q=2;q<=U;q++)if(!A[q]){pr.push(q);for(let j=q*q;j<=U;j+=q){A[j]=1;sieve++;}}
const bases=[2,3,5,7,11,13],small=[2,3,5,7,11,13,17,19,23,29,31,37,41,43];
function prime(n){
 tries++;for(const p of small)if(n%p===0)return n===p;
 if(n<2||n>=3474749660383)throw Error("range");
 const N=BigInt(n),E=N-1n;let d=E,s=0;while(!(d&1n)){s++;d>>=1n;}
 for(const a of bases){
  rounds++;let b=BigInt(a),x=1n,k=d;while(k){if(k&1n){x=x*b%N;mults++;}k>>=1n;if(k){b=b*b%N;mults++;}}
  if(x===1n||x===E)continue;let pass=false;
  for(let j=1;j<s;j++){x=x*x%N;mults++;if(x===E){pass=true;break;}}
  if(!pass)return false;
 }return true;
}
function trialPrime(n){for(const p of pr){if(p*p>n)return true;trial++;if(n%p===0)return n===p;}return true;}
for(let i=0;i<pr.length;i++){
 const p=pr[i],b=p*p,a=b-p;
 if(i>0&&last>=a)throw Error("disjoint");if(i>0)disjoint++;last=b;
 let w=b-1;while(w>a&&!prime(w))w--;if(w<=a){bad++;continue;}
 if(i%521===0||i===pr.length-1){for(let z=b-1;z>=w;z--){trialVals++;if(trialPrime(z)!==(z===w))throw Error("trial predecessor mismatch");}}
 end=w;const d=b-w;
 if(d>maxDist){maxDist=d;maxP=p;}minMargin=Math.min(minMargin,w-a);
}
for(let p=2;p<=10000;p++){const b=p*p;let q=b-1;while(q>b-p&&!prime(q))q--;if(q<=b-p)badInteger++;smallCount++;}
if(bad||badInteger)throw Error("genuine exceptional interval");
console.log(JSON.stringify({U,roots:pr.length,last,end,bad,badInteger,smallCount,maxDist,maxP,minMargin,disjoint,sieve,tries,rounds,mults,trial,trialVals,bytes:A.byteLength,ms:Date.now()-t}));
```

### Mixed exact chain verification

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
const out=[];let grows=0,allowed=0,binPairs=0,fenwickRead=0,fenwickWrite=0,squareRows=0;
for(const b of [2,4,8,16,32,64]){
 const A=[],F=new Int32Array((N>>1)+2),D=2*b*b,X=2*b*b*b+1,bin=new Map();let cur=0, hi=X+Math.floor(X/D), local=0,allowedExc=0,smooth=0,mixed=0;
 for(let n=2;n<=N;n++){
  while(n>hi){const types=[...bin.values()].sort((a,b)=>a.n*b.d-b.n*a.d);
   for(let j=1;j<types.length;j++){if(types[j].min<=types[j-1].max)throw Error("slope order");binPairs++;}
   bin.clear();const start=hi+1;hi=start+Math.floor(start/D);
  }
  const prime=spf[n]===n, c=n/largest[n],core=!prime&&c<=b&&(c%largest[n]!==0);
  const sm=!prime&&largest[n]<=Math.log(n)**2;const sq=spf[n]*spf[n]===n;if(!prime&&!core&&!exc[n]&&!sm&&!sq)continue;if(sq)squareRows++;if(sm)smooth++;if(sm&&exc[n])mixed++;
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
console.log(JSON.stringify({N,arith,primeSquares,nonSquares,representation,checkPhi,tags,distinctSlopes:reg.size,windows,evidenceMin,allowed,grows,squareRows,binPairs,fenwickRead,fenwickWrite,out,ms:Date.now()-T}));

```

### Forced-empty controls

```js
const t=Date.now(),N=20000,P=new Uint8Array(N+1);P.fill(1,2);for(let p=2;p*p<=N;p++)if(P[p])for(let v=p*p;v<=N;v+=p)P[v]=0;
let roots=[];for(let p=2;p*p<=N;p++)if(P[p])roots.push(p);
let checks=0,forced=0,runs=0,allRows=0;
for(let r=0;r<64;r++){const Q=P.slice(),labels=new Map();for(let i=0;i<roots.length;i++){const p=roots[i];if(((i+31*r)*37)%11<3)for(let x=p*p-p+1;x<p*p;x++)Q[x]=0;let bad=1;for(let x=p*p-p+1;x<p*p;x++)if(Q[x])bad=0;labels.set(p*p,[p*p-p,bad]);}
 const lis=[],items=[];let excess=0,pc=0;
 for(let n=2;n<=N;n++){const z=labels.get(n);if(Q[n]||z){items.push(Q[n]?n-1:z[0]);pc+=Q[n];if(z){excess+=z[1];forced+=z[1];}let low=0,hi=lis.length,v=items.at(-1);while(low<hi){const k=(hi+low)>>1;if(lis[k]<v)low=k+1;else hi=k;}lis[low]=v;allRows++;}if(lis.length-pc!==excess)throw Error("positive counterfactual");checks++;}
 runs++;
}
console.log(JSON.stringify({checks,forced,runs,allRows,ms:Date.now()-t}));
```
