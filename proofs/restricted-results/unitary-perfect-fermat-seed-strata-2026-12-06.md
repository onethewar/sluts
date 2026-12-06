# Fermat-seed exclusions for three higher odd powers in unitary perfect numbers

Founding research direction: BUGZ. AI-assisted derivation and exact computation: ChatGPT Dot. Clock timestamp 2026-12-06T08:34:00.375Z UTC (not notarized). OMNI-E1052-FERMAT-SEED-STRATA-20261206, scheduled 08:30 UTC.

**Theorem.** Let a unitary perfect number have exactly three odd prime powers of exponent at least two, each at most 1,000,000. All other odd primes have exponent one, with no size bound. Write a for its positive 2-adic exponent. No such number exists in any of these two (possibly overlapping) sets of exponent classes:

1. The entire level v₂(a) = t for any t in {6, 7, 8, 10, 11, 12, 13, 15, 17, 18, 19, 21, 25, 27, 29, 30}.
2. All a equal to d times a positive odd integer, for any d in the following list (minimal for positive odd divisibility within this second test):
   
   24, 25, 33, 35, 36, 38, 42, 46, 50, 51, 52, 54, 62, 65, 66, 76, 77, 78, 80, 81, 82, 83, 84, 86, 90, 95, 97, 100, 102, 111, 112, 118, 123, 130, 132, 133, 135, 143, 144, 147, 149, 154, 170, 171, 177, 182, 189, 194, 196, 200, 204, 208, 209, 213, 214, 220, 221, 222, 232, 236, 238, 242, 247, 253, 254, 267, 273, 280, 282, 286, 288, 289, 290, 293, 295, 309, 316, 318, 320, 323, 338, 339, 340, 345, 348, 351, 370, 372, 374, 386, 392, 397, 402, 403, 412, 413, 426, 438, 440, 442, 444, 451, 465, 470, 471, 474, 479, 484, 490, 492, 493, 496, 498, 499, 505.

In particular the result applies to unbounded a in these classes, not just a finite search up to 512. The three marked powers are bounded; this does not solve [Erdős #1052](https://www.erdosproblems.com/1052).

## Proof

Use the balance $(2^a+1)\prod_{p^e\Vert N,\ p\text{ odd}}(p^e+1)=2N$. Fix a marked triple K, and expand the factorization of each marked source p^e+1 plus factors of any known divisor of 2^a+1. Each arriving ordinary odd prime must have total valuation exactly one on the left, since it has exact exponent one on the right in this case; when it arrives once it is forced and generates p+1. A repetition or valuation greater than one is fatal. An arrival at a marked prime is counted against its fixed exponent and does not generate a further source (its marked source was already included); exceeding the exponent is fatal. Ordinary dependencies strictly decrease on odd primes. Any partial conflict persists for a full seed because added factors cannot subtract and the marks are fixed. Only conflict tests are used, not exact balances on partial seeds. This closure is the same condition as in the [independently replayed prior triple certificate](https://github.com/onethewar/sluts/blob/2f54de9b87e1f93852c3b933f9d1a17a1e1cb500/proofs/restricted-results/unitary-perfect-three-higher-power-projection-2026-12-06.md).

**Low-divisor lane.** For each odd prime p≤10^6 compute the exact multiplicative order of 2 modulo p: start from p−1 and repeatedly divide by a prime factor when the modular power remains 1. An even order 2b implies p divides 2^d+1 exactly when d is an odd multiple of b. For each d≤512, accumulate the valuation of p in 2^d+1, computed by direct valuation of 2^b+1 plus v_p(d/b) from the lifting-the-exponent identity for odd d/b. Multiply these certified prime powers to form a seed divisor. Direct BigInt division confirms every valuation used; no probable factor or completeness claim for larger primes is needed. Whenever a/d is odd, 2^d+1 divides 2^a+1 by the factorization of x^m+1 for odd m. Thus a zero-survivor seed proves the entire claimed odd-multiple class.

**Fermat lane.** If v₂(a)=t then F_t=2^(2^t)+1 divides 2^a+1. Take selected known prime factors of F_t from [the Fermat factor table](https://www.fermatsearch.org/factors/composite.php) (and [Brent's F8 account](https://maths-people.anu.edu.au/~brent/F8.html)). Direct modular exponentiation verifies each stated factor, so the circularity of assuming either a full Fermat factorization or a catalog primality status is avoided. For all large primes used in the closure, the replay reconstructs a complete factorization of p−1 recursively and verifies a Lucas witness: a^(p−1)≡1 mod p and gcd(a^((p−1)/q)−1,p)=1 for every distinct prime q of p−1. These conditions establish primality via full multiplicative order, with the exact sieve terminating recursion. Miller–Rabin and rho only propose factors; Lucas witnesses and exact product checks discharge the arithmetic. A source-only replay admits 2,811 of 1,674,970 triples. For each Fermat stratum compare a separately assembled seed closure with a descending-prime closure merging seed and all marked sources, and require agreement on every triple. The 16 listed strata have zero survivors:
   
- t=6: 274177 × 67280421310721
- t=7: 59649589127497217
- t=8: 1238926361552897
- t=10: 45592577 × 6487031809
- t=11: 319489 × 974849
- t=12: 114689 × 26017793 × 63766529 × 190274191361 × 1256132134125569
- t=13: 2710954639361 × 2663848877152141313 × 3603109844542291969
- t=15: 1214251009 × 2327042503868417
- t=17: 31065037602817
- t=18: 13631489
- t=19: 70525124609 × 646730219521
- t=21: 4485296422913
- t=25: 25991531462657 × 204393464266227713 × 2170072644496392193
- t=27: 151413703311361 × 231292694251438081
- t=29: 2405286912458753
- t=30: 640126220763137 × 1095981164658689

The two lemmas imply the theorem; finite replay enumerates every possible marked triple of the stated size. General source-SCC bounds of [Maciejewski](https://arxiv.org/abs/2605.20475) apply to different boxes; this result does not claim to supersede them.

## Before → after → verification → residual

- Prior table: five structurally excluded odd-multiple classes in the cited triple certificate, alongside a≤36 which remains valid. Now 218 excluded among 510 tested low-divisor seed labels (including two supplementary Fermat labels), reduced by odd divisibility to 115 sufficient low-divisor classes, plus 16 entire 2-adic levels using selected Fermat factors. No percentage of the unrestricted problem.
- 218 exact marked-power types. Source replay: 1,674,970 triples, 14,055,388 arrivals, 2,811 survivors. Low-divisor replay: 314,920 order tests, 1,849 prime-height rows and 174 LTE exponent updates; 1,433,610/1,433,610 seed/triple decisions agreed between two assembly paths, with 16,108,290 seed-only and 44,738,163 merged arrivals. Main replay 25,757 ms.
- Fermat lane: 73,086/73,086 merged versus separated decisions across 26 strata; 844,184 seed-only and 1,207,468 merged processed prime entries, 4,066 rho steps, 1,646 factor product checks, 109 large-prime Lucas certifications in 645 witness trials. Final lane 4,507 ms, 10,737 ms including distinct source replay. Counts use different units; no speedup outside this test is claimed. No paid compute.
- Residual: fewer or more marked powers, larger marked powers, remaining v₂(a) levels, and unrestricted finiteness. Within the stated triple box, the cited Fermat divisors alone leave four survivors at t=5, 12 at t=9, 3 at t=16, 10 at t=23, and 1 at t=26; not solutions. No Lean run, external referee, prize eligibility or submission.

## Standalone replays

Run the cells independently in Node.js without dependencies. Wall times vary.

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
const charge=new Map([[2,1]]);
function C(n){let z=0;for(const [p,e] of F(n)){if(!charge.has(p))charge.set(p,C(p+1));z+=e*charge.get(p);}return z;}
const P=[];for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)P.push({p,q,e,c:C(q+1)-e*C(p),f:F(q+1)});}
const seeds=Array.from({length:A+1},(_,a)=>a?F(2**a+1):[]),D=seeds.map((f,a)=>a?f.reduce((z,[p,e])=>z+e*C(p),0)-a-1:0);
function close(roots,K,work){const use=new Set(),cnt=[0,0,0],todo=roots.slice();let tw=0;
 while(todo.length){const [p,e]=todo.pop();work.n++;if(p===2){tw+=e;continue;}
 let i=p===K[0].p?0:p===K[1].p?1:K[2]&&p===K[2].p?2:-1;
 if(i>=0){cnt[i]+=e;if(cnt[i]>K[i].e)return {bad:2};continue;}
 if(e!==1||use.has(p))return {bad:1};use.add(p);for(const v of F(p+1))todo.push(v);
 }return {tw,use,cnt,bad:0};}
function support(roots,lastK){const U=new Set(),todo=roots.slice();while(todo.length){const [p]=todo.pop();if(p===2||U.has(p)||lastK.some(q=>q.p===p))continue;U.add(p);for(const v of F(p+1))todo.push(v);}return U;}

const w={n:0},Kout=[];let triples=0;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(P[i].p!==P[j].p)
for(let k=j+1;k<P.length;k++)if(P[k].p!==P[i].p&&P[k].p!==P[j].p){
 const K=[P[i],P[j],P[k]],y=close(K.flatMap(x=>x.f),K,w);triples++;if(!y.bad)Kout.push({K,y});
}
function modpow(a,b,n){let q=1;while(b){if(b%2)q=(q*a)%n;a=(a*a)%n;b=Math.floor(b/2);}return q;}
const bound=512,qfac=Array.from({length:bound+1},()=>[]);let primes=0,ordTest=0,facRows=0,lteRows=0;
for(const p of ps)if(p>2){
 let d=p-1;for(const [r] of F(p-1))while(d%r===0){ordTest++;if(modpow(2,d/r,p)!==1)break;d/=r;}
 if(d%2||d/2>bound)continue;
 primes++;const base=d/2,bp=BigInt(p),big=bp*bp;
 const x=(1n<<BigInt(base))+1n;let v=0,a=x;while(a%bp===0n){v++;a/=bp;}
 if(v<=0)throw Error("period");
 for(let b=base;b<=bound;b+=d){let n=b/base,e=v;while(n%p===0){e++;n/=p;lteRows++;}qfac[b].push([p,e]);facRows++;}
}
for(let d=1;d<=bound;d++){
 let val=(1n<<BigInt(d))+1n;
 for(const [p,e] of qfac[d]){const q=BigInt(p)**BigInt(e);if(val%q)throw Error("divisibility");val/=q;if(val%BigInt(p)===0n)throw Error("LTE");}
 if(d<=36&&seeds[d].some(([p,e])=>p<=1e6&&!qfac[d].some(([x,f])=>p===x&&e===f)))throw Error("miss");
}
const fs=[3,5,17,257,65537,641,274177,null,1238926361552897,2424833,45592577,319489];
for(let t=0;t<fs.length;t++)if(fs[t]){
 const p=fs[t];if(p>=1e9)continue;
 const a=BigInt(p),e=1n<<BigInt(t);
 if(((1n<<e)+1n)%a)throw Error("fermat divide");
 if(F(p).length!==1||F(p)[0][0]!==p)throw Error("factor prime");
 if(Number(e)>bound)qfac[Number(e)]=[[p,1]];
}
let all=[],control=0,scans=0,joins=0,checkSeed={n:0},mergedWork={n:0};
for(let d=1;d<qfac.length;d++){if(!qfac[d]?.length)continue;
 let alive=0;
 for(const {K,y} of Kout){const z=close(qfac[d],K,checkSeed);
  let valid=!z.bad&&K.every((o,i)=>y.cnt[i]+z.cnt[i]<=o.e);
  if(valid)for(const q of z.use){joins++;if(y.use.has(q)){valid=false;break;}}
  const q=close(qfac[d].concat(K.flatMap(x=>x.f)),K,mergedWork),ref=!q.bad;
  if(valid!==ref)throw Error("compiled/merged");
  if(ref)alive++;control++;
 }
 all.push([d,qfac[d].length,alive]);
}
const excluded=all.filter(x=>x[2]===0).map(x=>x[0]),minimal=excluded.filter(d=>!excluded.some(e=>e<d&&d%e===0&&d/e%2===1));
console.log({types:P.length,triples,source:Kout.length,visits:w.n,primes,ordTest,facRows,lteRows,control,joins,work:[checkSeed.n,mergedWork.n],tested:all.length,excluded:excluded.length,minimal,fermat:all.filter(x=>!(x[0]&(x[0]-1))),ms:Date.now()-T});
```

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
const charge=new Map([[2,1]]);
function C(n){let z=0;for(const [p,e] of F(n)){if(!charge.has(p))charge.set(p,C(p+1));z+=e*charge.get(p);}return z;}
const P=[];for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)P.push({p,q,e,c:C(q+1)-e*C(p),f:F(q+1)});}
const seeds=Array.from({length:A+1},(_,a)=>a?F(2**a+1):[]),D=seeds.map((f,a)=>a?f.reduce((z,[p,e])=>z+e*C(p),0)-a-1:0);
function close(roots,K,work){const use=new Set(),cnt=[0,0,0],todo=roots.slice();let tw=0;
 while(todo.length){const [p,e]=todo.pop();work.n++;if(p===2){tw+=e;continue;}
 let i=p===K[0].p?0:p===K[1].p?1:K[2]&&p===K[2].p?2:-1;
 if(i>=0){cnt[i]+=e;if(cnt[i]>K[i].e)return {bad:2};continue;}
 if(e!==1||use.has(p))return {bad:1};use.add(p);for(const v of F(p+1))todo.push(v);
 }return {tw,use,cnt,bad:0};}
function support(roots,lastK){const U=new Set(),todo=roots.slice();while(todo.length){const [p]=todo.pop();if(p===2||U.has(p)||lastK.some(q=>q.p===p))continue;U.add(p);for(const v of F(p+1))todo.push(v);}return U;}

const w={n:0},Kout=[];let triples=0;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(P[i].p!==P[j].p)
for(let k=j+1;k<P.length;k++)if(P[k].p!==P[i].p&&P[k].p!==P[j].p){
 const K=[P[i],P[j],P[k]],y=close(K.flatMap(x=>x.f),K,w);triples++;if(!y.bad)Kout.push({K,y});
}

const grids=[
[0,"3"],[1,"5"],[2,"17"],[3,"257"],[4,"65537"],[5,"641","6700417"],[6,"274177","67280421310721"],[7,"59649589127497217"],
[8,"1238926361552897"],[9,"2424833"],[10,"45592577","6487031809"],[11,"319489","974849"],[12,"114689","26017793","63766529","190274191361","1256132134125569"],
[13,"2710954639361","2663848877152141313","3603109844542291969"],[15,"1214251009","2327042503868417"],[16,"825753601"],[17,"31065037602817"],[18,"13631489"],[19,"70525124609","646730219521"],[21,"4485296422913"],[23,"167772161"],[25,"25991531462657","204393464266227713","2170072644496392193"],[26,"76861124116481"],[27,"151413703311361","231292694251438081"],[29,"2405286912458753"],[30,"640126220763137","1095981164658689"]];
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a;}
function pow(a,e,m){let o=1n;for(a%=m;e>0n;e>>=1n,a=a*a%m)if(e&1n)o=o*a%m;return o;}
const MRbases=[2n,325n,9375n,28178n,450775n,9780504n,1795265022n];
function probable(n){
 if(n<1000002n)return n>1n&&spf[Number(n)]===Number(n);
 if(!(n&1n))return false;
 let d=n-1n,s=0;while(!(d&1n)){d>>=1n;s++;}
 for(const a of MRbases){if(a%n===0n)continue;let y=pow(a,d,n);if(y===1n||y===n-1n)continue;
 let yes=false;for(let j=1;j<s;j++){y=y*y%n;if(y===n-1n){yes=true;break;}}
 if(!yes)return false;
 }return true;
}
let rhoOps=0,divChecks=0,certs=0,certAttempts=0;
function nontriv(n){
 for(const p of ps.slice(0,45)){const q=BigInt(p);if(n%q===0n)return q;}
 for(let c=1n;c<=12n;c++){let x=2n,y=2n,d=1n;
  for(let j=0;j<120000;j++){x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(x-y,n);rhoOps++;if(d!==1n)break;}
  if(d!==1n&&d!==n)return d;
 }
 throw Error("rho residual "+n);
}
const FACT=new Map([["1",[]]]),CERT=new Map();
function factor(n){const S=String(n);if(FACT.has(S))return FACT.get(S);
 let v;if(n<1000002n)v=F(Number(n)).map(([p,e])=>[BigInt(p),e]);
 else if(probable(n))v=[[n,1]];else{const q=nontriv(n);const m=new Map();for(const [p,e] of [...factor(q),...factor(n/q)])m.set(p,e+(m.get(p)||0));v=[...m].sort((a,b)=>a[0]<b[0]?-1:1);}
 if(v.reduce((y,[p,e])=>y*p**BigInt(e),1n)!==n)throw Error("product");divChecks++;FACT.set(S,v);return v;
}
function certify(n){if(n<1000002n){if(n<=1||spf[Number(n)]!==Number(n))throw Error("base");return;}
 if(CERT.has(n))return;
 const F=factor(n-1n);for(const [p] of F)certify(p);
 for(let a=2n;a<2048n;a++){certAttempts++;if(pow(a,n-1n,n)===1n&&F.every(([p])=>gcd(pow(a,(n-1n)/p,n)-1n,n)===1n)){CERT.set(n,a);certs++;return;}}
 throw Error("no Lucas proof "+n);
}
function closeBig(roots,K,combine){
 const M=new Map(),grades=new Map(K.map(x=>[BigInt(x.p),x.e]));let steps=0;
 function add(p,k){M.set(p,(M.get(p)||0)+k);}
 if(combine)for(const r of K)for(const [p,e] of r.f)add(BigInt(p),e);
 for(const p of roots)add(p,1);
 let P=[];
 while(M.size){let p=0n;for(const q of M.keys())if(q>p)p=q;
 const e=M.get(p);M.delete(p);steps++;
 if(p===2n)continue;
 if(grades.has(p)){if(e>grades.get(p))return {pass:false,steps};P.push([p,e,true]);continue;}
 if(e!==1)return {pass:false,steps};
 P.push([p,e,false]);certify(p);
 for(const [q,d] of factor(p+1n)){certify(q);add(q,d);}
 }
 return {pass:true,steps,P};
}
let by=[], checks=0, n1=0,n2=0,controls=0;
const T2=Date.now();
for(const [t,...src] of grids){
 const roots=src.map(BigInt);
 for(const p of roots){if(pow(2n,1n<<BigInt(t),p)!==p-1n)throw Error("not factor");certify(p);}
 let alive=0,ordinary=[];
 for(const {K,y} of Kout){
  const q=closeBig(roots,K,false),v=closeBig(roots,K,true);n1+=q.steps;n2+=v.steps;
  let pass=q.pass;
  if(pass)for(const [p,e,marked] of q.P){
   if(marked){const i=K.findIndex(x=>BigInt(x.p)===p);if(K[i].e<e+y.cnt[i]){pass=false;break;}}
   else if(p<=BigInt(Number.MAX_SAFE_INTEGER)&&y.use.has(Number(p))){pass=false;break;}
  }
  if(pass!==v.pass)throw Error("branch mismatch "+t);
  if(pass){alive++;ordinary.push(K.map(x=>x.q));}
  checks++;
 }
 by.push({t,roots:src,alive,first:ordinary.slice(0,3)});
}
console.log({types:P.length,triples,source:Kout.length,by,checks,n1,n2,rhoOps,divChecks,certs,certAttempts,bigPhase:Date.now()-T2,ms:Date.now()-T});
```
