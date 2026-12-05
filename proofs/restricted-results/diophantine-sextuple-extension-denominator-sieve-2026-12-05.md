# Good-prime denominator sieve for extending rational Diophantine tuples

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT.
Recorded 2026-12-05T19:32:15.648Z UTC (not notarized).

This note proves an exact local filter, counts the candidates it conserves, and certifies a bounded nonextension result for two known sextuples. It does not resolve the rational septuple problem. The sextuples are prior art: [Dujella–Kazalicki–Mikić–Szikszai](https://dujella.github.io/pdf/infsextuples.pdf) credit Gibbs for the first, and [Dujella's catalogue](https://dujella.github.io/ratio.html) gives the mixed-sign example. See [Dujella–Kazalicki–Petričević](https://doi.org/10.1016%2Fj.jnt.2019.06.006) for related results constructing sextuples with square denominators. Prior global arithmetic results and local square tests are not claimed as new. The contribution here is a fixed-anchor splitting criterion, its candidate-count asymptotic, and exact scoped replay; no literature priority or external review claimed.

## 1. The exact good-prime requirement

Fix nonzero rational anchors a₁,…,a_k. Let S contain 2 and all prime divisors of their reduced numerators and denominators. Let x=u/v in lowest terms with v>0. If p∉S divides v, write v=p^e v_p with p∤v_p (the subscript here labels the prime-to-p part, not the valuation). Then for each i, a_i x has valuation −e. The factor 1+(a_i x)^−1 is a principal p-adic unit; since p is odd it is a square by Hensel lifting at 1. Thus 1+a_i x has the same square class as a_i x. The following three requirements are exactly equivalent to 1+a_i x being a square in Q_p for every i:

1. e is even.
2. Every a_i/a₁ is a square modulo p.
3. The Legendre symbol of u at p equals the Legendre symbol of v_p/a₁ at p.

Indeed the normalized unit has residue a_i u/v_p, which is nonzero, and an odd-prime unit is a square if and only if its residue is a square. All primes in S and all primes not dividing v are deliberately excluded from this condition.

Let r be the dimension of the span of the ratios a_i/a₁ in Q*/Q*². The ratio conditions are independent of which anchor is chosen first. Away from S the good primes permitted in v are precisely the primes splitting completely in the multiquadratic field L=Q(sqrt(a_i/a₁):i≤k), since a prime acts trivially on each square root exactly when all these characters are +1. The degree is 2^r by square-class independence (Kummer theory); the splitting prime mean is δ=2^−r by Chebotarev. Thus an eligible v has a **unique** form v=s b², where s is squarefree and supported on S, and every prime divisor of b is either in S or splits completely in L. Conversely, for such v there is a nonempty CRT class set of coprime numerators satisfying all the specified good-prime conditions. For the two verified sextuples, r=5, the maximum possible for six anchors, so δ=1/32. This is a prime-splitting density, not a probability of successful extension.

## 2. Exact CRT numerator rate and the two asymptotics

For eligible v the fraction of residues u modulo rad(v) that pass all those conditions and are coprime to v is exactly

    w(v) = product_(p|v) (1−1/p) · 2^(−number of p|v outside S).

At a good prime the required Legendre symbol selects one of two equally sized classes of nonzero residues, and at other primes dividing v merely exclude zero. The CRT multiplies these counts. Hence for 1≤u≤U the count differs from U w(v) by at most rad(v) w(v) (full periods plus a last partial period). Since rad(sb²)≤s b≤sqrt(s v), this error summed over v≤V is O_S(sqrt(V) times the sum of w(v) over eligible v≤V). Negative u can be counted with the same period bound.

For fixed s, the count of b≤X with all primes in the stated set is the sum of a multiplicative indicator bounded by one, with prime mean δ. For the weighted sum, factor out w_s=∏_(p|s)(1−1/p). Then w(sb²)/w_s, set to zero on ineligible b, is multiplicative in b: at each allowed prime power p^j with j≥1 it is 1 for p|s, 1−1/p for p∈S not dividing s, or (1−1/p)/2 for a good splitting prime. Its prime mean for the sum of f(p) log p is δ/2. More explicitly the bounded modification from (1/2)1_{p split} on good primes contributes an absolutely convergent difference to the reciprocal-prime sum, while finitely many primes in S only change the constant.

Apply [Wirsing's mean-value theorem](https://doi.org/10.1007/BF01351892) to these nonnegative multiplicative functions with bounded prime powers. The split-prime weighted prime number theorem and reciprocal-prime asymptotics used here are the identity-class specialization of [Loughran–Matthiesen, Lemma 2.4](https://doi.org/10.4171/jems/1374). The bounded higher-prime-power Euler terms converge absolutely. The Wirsing Euler product consequently contributes a positive constant times (log X)^δ or (log X)^(δ/2), respectively, and its X/log X prefactor gives the mean-value powers one less than these. Substitute X=sqrt(V/s) for each of the finitely many s and sum. For positive constants depending only on the anchors this yields

    number of eligible v≤V             ~ C₀ sqrt(V) (log V)^(δ−1);
    sum of their w(v)                   ~ C₁ sqrt(V) (log V)^(δ/2−1);
    surviving positive reduced (u,v)    ~ C₁ U sqrt(V) (log V)^(δ/2−1)
       if U/sqrt(V)→∞.

These asymptotics count this deliberately incomplete local sieve, not rational points on the extension curve. No bad-prime, integral-prime, real-sign, or global compatibility conclusion follows merely from passing.

## 3. Constructive exact search against a matched baseline

Take a₁=P/Q reduced, Q>0. For fixed v write Q v=d h² with d squarefree. Then 1+a₁ u/v is a rational square if and only if P u+Q v=d z² for some nonnegative integer z. This follows because an integer square times d is exactly the set of integer numerators making (P u+Q v)/(d h²) a rational square, including zero. Enumerate the finite interval of z from 0≤P u+Q v and |u|≤U, with the congruence d z²≡Q v modulo |P|. Precompute its allowed modular z residues and visit only the associated progressions; enforce nonzero u and coprimality. Use exact integer square checks on the remaining anchors, by testing whether the product of the unnormalized numerator and positive denominator is an integer square.

Both baselines use the same constructive first-anchor enumerator and residue progression tables. Before: parity-only v=s b² (all b). After: additionally filter b to split-good primes. First-anchor exactness already imposes the required numerator sign on any retained good denominator prime, so there is no separate duplicated sign check in the large search.

Box: 0<|u|≤200,000, 1≤v≤1,000,000, gcd(u,v)=1. Input sextuple pairs verified 30/30. Both variants recovered exactly zero seventh entries for each sextuple within this box; the baseline and optimized searches agree. Repeating from just the first five anchors recovered both known held-out sixth entries, 180873/16 and 595/12, by exact arithmetic (2/2 positive controls). The ordinary brute direct square-check comparison in the small signed box |u|,v≤128 agreed on both anchor sets over 40,172 reduced fractions total.

| Anchors | Eligible v before → after | Constructive z visits before → after | Additional global square tests before → after | Search wall time once |
|---|---:|---:|---:|---:|
| Gibbs first | 15,106 → 10,302 | 411,394 → 276,574 | 69,687 → 31,430 | 193 → 114 ms |
| Mixed-sign | 16,937 → 12,242 | 915,155 → 553,185 | 150,575 → 56,135 | 388 → 213 ms |

Additional checks retained 87,565/220,262 (39.75%) vs the matched parity-only baseline. These are actual operations, not a fraction of the open problem solved. Separate cross-replay without progression acceleration agreed in input and output and in square-call counts. Scope audit: 2,000,000/2,000,000 denominator decisions were checked against independent exhaustive valuation enumeration. 262,144/262,144 raw local classifications agreed in the two small pair grids. An additional 223,898/223,898 exact numerator classifications on 12 full CRT periods agreed, including even and odd valuations, split and nonsplit primes, mixed bad primes, and two split primes simultaneously. For Gibbs the first splitting primes include 271 and 353; at denominator (271·353)² the independent checks accept 23,760 of the 95,663 residues, as predicted. The search-and-control reproducer took 5054 ms once; unaccelerated variant 5489 ms separately; extra full-CRT replay 2652 ms. The inner timings exclude the explicitly reported audit and shared setup and are not a general performance claim.

**Residual:** bad-prime and integral-prime constraints, extension curves, and heights beyond the box. Arithmetic applicability does not establish a seventh element or independent literature priority. No prize or publication submission to an external reviewer.

```js
const t0=Date.now(),V=1000000,U=200000;
const cases=[
 {name:"Gibbs first",a:[[11,192],[35,192],[155,27],[512,27],[1235,48],[180873,16]]},
 {name:"Mixed-sign",a:[[19,12],[33,4],[52,3],[60,2209],[-495,24964],[595,12]]}
];
const need=(c,m)=>{if(!c)throw Error(m);},mod=(x,m)=>(x%m+m)%m;
function gcd(x,y){x=Math.abs(x);while(y){const t=x%y;x=y;y=t;}return x;}
const spf=new Uint32Array(V+1);
for(let p=2;p<=V;p++)if(!spf[p]){spf[p]=p;if(p*p<=V)for(let i=p*p;i<=V;i+=p)if(!spf[i])spf[i]=p;}
function fact(n){let x=n,a=[];while(x>1){const p=spf[x];let e=0;do{x/=p;e++;}while(x%p===0);a.push([p,e]);}return a;}
const fg=(n)=>fact(Math.abs(n)).filter(([,e])=>e%2).map(([p])=>p);
function jac(n,p){let e=(p-1)/2,b=mod(n,p),r=1;while(e){if(e&1)r=r*b%p;b=b*b%p;e=Math.floor(e/2);}return r===p-1?-1:r;}
function qchar([n,d],p){return jac(n,p)*jac(d,p);}
function root(x){if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){const b=(a+x/a)>>1n;if(b>=a)return a;a=b;}}
function isRatSquare(N,D){if(N<0n)return false;const z=N*D,r=root(z);return z===r*r;}
function extend([p,q],u,v){return isRatSquare(BigInt(p)*BigInt(u)+BigInt(q)*BigInt(v),BigInt(q)*BigInt(v));}
function squareRank(a){
 const A=a.map(([n,d])=>[...(n<0?[-1]:[]),...fg(n),...fg(d)]),B=a.slice(1).map((_,i)=>{
 const u=new Set();for(const p of [...A[0],...A[i+1]]){if(u.has(p))u.delete(p);else u.add(p);}return [...u].sort((x,y)=>x-y);});
 const all=[...new Set(B.flat())].sort((x,y)=>x-y),M=new Map();
 for(const x of B){let r=x.reduce((s,p)=>s|(1n<<BigInt(all.indexOf(p))),0n);for(let i=all.length-1;i>=0;i--)if((r>>BigInt(i))&1n){if(M.has(i))r^=M.get(i);else{M.set(i,r);break;}}}
 return {rank:M.size,rows:B};
}
const results=[];
for(const data of cases){
 const {a,name}=data;let input=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){
  const [p,q]=a[i],[r,s]=a[j];need(isRatSquare(BigInt(p)*BigInt(r)+BigInt(q)*BigInt(s),BigInt(q)*BigInt(s)),"input sextuple");input++;
 }
 const S=new Set([2]);for(const [n,d] of a)for(const x of [n,d])for(const [p] of fact(Math.abs(x)))S.add(p);
 const rank=squareRank(a), cache=new Map();
 function split(p){if(!cache.has(p)){const c=qchar(a[0],p);cache.set(p,a.every(x=>qchar(x,p)===c));}return cache.get(p);}
 function isDen(v){const f=fact(v);return f.filter(([p])=>!S.has(p)).every(([p,e])=>e%2===0&&split(p));}
 const baseSQ=[1];for(const p of S)for(const b of baseSQ.slice())if(b*p<=V)baseSQ.push(b*p);
 function list(limit,use){let slots=0,vals=[];const ok=Array(Math.floor(Math.sqrt(limit))+1).fill(true);
 if(use)for(let b=2;b<ok.length;b++){const p=spf[b];ok[b]=ok[b/p]&&(S.has(p)||split(p));}
 for(const s of baseSQ){if(s>limit)continue;for(let b=1;s*b*b<=limit;b++){slots++;if(ok[b])vals.push(s*b*b);}}
 vals.sort((a,b)=>a-b);need(vals.every((x,i)=>!i||vals[i-1]!==x),"unique decomposition");return {slots,vals};}
 const c0=Date.now();const base=list(V,false), after=list(V,true);const listMs=Date.now()-c0;
 const c1=Date.now();let allAg=0,baseAt=0,afterAt=0;
 for(let v=1;v<=V;v++){const p=fact(v).filter(([p])=>!S.has(p)).every(([,e])=>e%2===0),s=isDen(v);
   need(p===(base.vals[baseAt]===v)&&s===(after.vals[afterAt]===v),"denominator replay");
   if(p)baseAt++;if(s)afterAt++;allAg++;}
 const allMs=Date.now()-c1;
 function hitFilter(u,v){
  if(gcd(u,v)!==1)return false;
  for(const [p,e] of fact(v))if(!S.has(p)){
   if(e%2||!split(p))return false;
   if(jac(u,p)!==jac(v/p**e,p)*qchar(a[0],p))return false;
  }return true;
 }
 function rawLocal(u,v){
  if(gcd(u,v)!==1)return false;
  for(const [p] of fact(v))if(!S.has(p)){
   for(const [A,B] of a){let N=A*u+B*v,D=B*v,e=0;
    if(!N)continue;
    while(N%p===0){N/=p;e++;}while(D%p===0){D/=p;e--;}
    if(e%2||jac(N,p)!==jac(D,p))return false;
   }
  }return true;
 }
 const c2=Date.now();let loc=0,reduced=0,accept=0;
 for(let v=1;v<=512;v++)for(let u=-128;u<=128;u++)if(u){const x=hitFilter(u,v),y=rawLocal(u,v);need(x===y,"local raw squares");loc++;if(gcd(u,v)===1)reduced++;if(x)accept++;}
 const localMs=Date.now()-c2;
 function go(den,AA,cap){const T=Date.now(),[p,q]=AA[0],qf=new Map(fact(q)),hits=[],mp=Math.abs(p),residueCache=new Map();let zLoops=0,congruences=0,gcdTests=0,checks=0,anchorPass=0;const stage=Array(AA.length).fill(0);
 for(const v of den){const f=new Map(qf);for(const [p,k] of fact(v))f.set(p,(f.get(p)||0)+k);
  let d=1;for(const [p,e] of f)if(e%2)d*=p;
  const N=q*v,L=Math.max(0,N-Math.abs(p)*cap),H=N+Math.abs(p)*cap;
  let l=Math.floor(Math.sqrt(L/d)),h=Math.floor(Math.sqrt(H/d));
  while(d*l*l<L)l++;while(d*h*h>H)h--;while(d*(h+1)*(h+1)<=H)h++;
  const da=d%mp,na=N%mp,key=da*mp+na;if(!residueCache.has(key)){const seq=[];for(let z=0;z<mp;z++)if((da*z*z)%mp===na)seq.push(z);residueCache.set(key,seq);}
 for(const r of residueCache.get(key))for(let z=l+mod(r-l,mp);z<=h;z+=mp){zLoops++;const A=d*z*z-N;need(A%p===0,'progression');congruences++;const u=A/p;
   if(!u||Math.abs(u)>cap)continue;gcdTests++;if(gcd(u,v)!==1)continue;
   anchorPass++;stage[0]++;
   let i=1;for(;i<AA.length;i++){checks++;if(!extend(AA[i],u,v))break;stage[i]++;}
   if(i===AA.length)hits.push([u,v]);}
 }return {hits,zLoops,congruences,gcdTests,checks,anchorPass,stage,residueTables:residueCache.size,ms:Date.now()-T};}
 const c3=Date.now();const brute=[],smV=128,smU=128;let bruteChecks=0,bruteBox=0;
 for(let v=1;v<=smV;v++)for(let u=-smU;u<=smU;u++)if(u&&gcd(u,v)===1){
  bruteBox++;let ok=true;for(const x of a){bruteChecks++;if(!extend(x,u,v)){ok=false;break;}}if(ok)brute.push([u,v]);}
 const small=go(after.vals.filter(v=>v<=smV),a,smU);
 const sort=t=>t.map(([x,y])=>x+"/"+y).sort().join();
 need(sort(small.hits)===sort(brute),"small direct rational");
 const smallMs=Date.now()-c3, before=go(base.vals,a,U), found=go(after.vals,a,U);
 need(sort(before.hits)===sort(found.hits),"large optimized versus baseline");
 const chosen=a.at(-1);need(hitFilter(...chosen),"held-out local");
 const hold=go(after.vals.filter(v=>v<=chosen[1]),a.slice(0,-1),Math.abs(chosen[0]));
 need(hold.hits.some(([u,v])=>u===chosen[0]&&v===chosen[1]),"held-out positive");
 const first=[];for(let p=3;p<=10000&&first.length<6;p+=2)if(spf[p]===p&&!S.has(p)&&split(p))first.push(p);
 results.push({name,input,rank,primes:[...S].sort((x,y)=>x-y),first,den:{before:base.vals.length,after:after.vals.length,allAg,listMs,allMs},local:{loc,reduced,accept,localMs},small:{bruteBox,bruteChecks,smallMs,hits:brute},before,found,hold:{chosen,hits:hold.hits.length,stage:hold.stage,ms:hold.ms}});
}
const out={U,V,results,ms:Date.now()-t0};console.log(out);

{const t0=Date.now(),fixtures=[];
for(const D of cases){
 const [a1]=D.a,S0=new Set([2]);for(const [A,B] of D.a)for(const n of [A,B])for(const [p] of fact(Math.abs(n)))S0.add(p);
 const good=[],bad=[];for(let p=3;p<=2000;p+=2)if(spf[p]===p&&!S0.has(p)){
   if(D.a.every(a=>qchar(a,p)===qchar(a1,p)))good.push(p);else bad.push(p);
 }
 const [p,r]=good,n=bad[0];
 for(const ff of [[[p,2]],[[p,4]],[[2,1],[3,1],[p,2]],[[p,2],[r,2]],[[p,3]],[[n,2]]]){
  const v=ff.reduce((a,[p,e])=>a*BigInt(p)**BigInt(e),1n), period=ff.reduce((a,[p])=>a*p,1), admissible=ff.every(([q,e])=>S0.has(q)||(e%2===0&&good.includes(q)));
  let got=0,form=0,pred=admissible?ff.reduce((a,[p])=>a*(S0.has(p)?p-1:(p-1)/2),1):0;
  for(let u=1;u<=period;u++){
   let x=true,y=true;
   for(const [q,e] of ff){if(u%q===0){x=false;y=false;break;}if(S0.has(q))continue;
    if(!admissible||jac(u,q)!==jac(Number(v/BigInt(q)**BigInt(e)%BigInt(q)),q)*qchar(a1,q))x=false;
    const Q=BigInt(q);
    for(const [A,B] of D.a){let N=BigInt(A)*BigInt(u)+BigInt(B)*v,d=BigInt(B)*v,k=0;if(N===0n)continue;
     while(N%Q===0n){N/=Q;k++;}while(d%Q===0n){d/=Q;k--;}
     if(k%2||jac(Number(N%Q),q)!==jac(Number(d%Q),q)){y=false;break;}}
   }
   need(x===y,"independent CRT period local mismatch");got+=+y;form+=+x;
  }
  need(got===pred&&form===pred,"independent CRT period density mismatch");
  fixtures.push({name:D.name,v:v.toString(),ff,period,pred,got});
 }
}
console.log({fixtures,controls:fixtures.reduce((a,x)=>a+x.period,0),ms:Date.now()-t0});}

```
