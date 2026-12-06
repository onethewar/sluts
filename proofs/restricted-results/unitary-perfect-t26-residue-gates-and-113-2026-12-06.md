# Unitary perfect numbers: level-26 residue obstruction and 776 excluded multiplier classes

Founding research direction: BUGZ. AI-assisted derivation and exact verification: ChatGPT. Recorded 2026-12-06T18:01:57.056Z UTC (not notarized).

**Scope.** A hypothetical unitary perfect number has exactly three odd prime powers of exponent ≥2, each at most 1,000,000; all other odd primes are ordinary, meaning of exponent one without a bound on their size. Its power-of-two exponent is a=2^26 m with m odd. In this scope, 776 specified divisibility classes of m are excluded, with no bound on m in any class. The certificate generator below prints their inclusion-minimal labels in `targetCombined.min`. On the reporting interval [1,20001], they cover 6,208/10,001 odd multipliers, versus 5,733 previously. The level is not fully excluded, and neither is the [unrestricted Erdős #1052 problem](https://www.erdosproblems.com/1052).

## The parity and saturated-residue tests

Write the exact balance as (2^a+1) times the product of all odd prime-power sources (p^e+1) = 2N. A prime occurring in one of these factors must occur in N. When the prime is ordinary, its first required occurrence forces its own source q+1; when it is marked, its existing mark already forces that source and sets its exponent cap. Repeated occurrences require their summed valuation. Odd descendants of an ordinary prime q are less than q, so a partial obligation closure is finite and an overfilled exponent is a contradiction. Missing terms cannot undo a contradiction. The [preceding scoped proof](https://github.com/onethewar/sluts/blob/555885bc2d54f4531bbe5c51ed99d45e53d3c0a8/proofs/restricted-results/unitary-perfect-four-fermat-levels-odd-multiplier-2026-12-06.md) used this rule and a Fermat seed. The replay independently regenerates its 2,811 source-compatible triples from 1,674,970 initial distinct-prime triples.

Since m is odd, p₀=76,861,124,116,481 divides the initial source 2^a+1. The replay checks its modular root and certifies its primality. Only marks {3^12,5^4,7^5} survive the obligation closure with p₀. The forced odd support uses 20 ordinary primes and fills the marked valuations (11,4,4) against capacities (12,4,5). This yields direct residue tests without factoring q+1.

Every prime q dividing 2^a+1 has the two-part of the order of 2 modulo q equal to 2^27. Indeed the order divides 2a but not a, and a has v₂(a)=26. Thus q≥2^27+1 and is ordinary in this scope, so the entire source 2^a+1 must be squarefree and p₀ occurs exactly once. Also 2^a+1≡−1 mod 3 and p₀≡−1 mod 3. The number of other prime factors q≡−1 mod 3 is therefore even. Each such factor forces at least one 3 via q+1, while only one unit of 3 remains. There are consequently **no** such other factors: every remaining prime factor of 2^a+1 is 1 mod 3. This constraint uses the residue of the entire mandatory source, not just a local factor tree.

Let B be 3·5 times the product of all twenty occupied ordinary primes in the p₀ closure. An additional source prime q cannot itself already be occupied; it cannot have gcd(q+1,B)>1; and q+1 cannot be divisible by 49, since only one unit of 7 remains. These are sufficient rejection tests, not sufficient for acceptance. They independently rejected 1,202/1,779 certified additional roots in the main scan before requiring a new full source factorization. The remaining 577 were rejected by full closure. No claim of a speedup based solely on these counter counts; the main replay actually performs both checks. The parity condition did not enlarge the excluded labels in this tested span beyond complete closure.

## A short certificate for every odd multiple of 113

The prime q=337,335,589,797,889 has q−1=2^28·3·11·113·337; 29 is a Lucas witness with this complete factorization. Direct verification gives 2^7,583,301,632 ≡ −1 mod q, where 7,583,301,632=2^26·113. Hence q divides the source whenever 113 divides odd m. Also q+1=5·67,467,117,959,578, exceeding the already saturated capacity of 5. For a compact check of the four units of 5 already forced, follow these four ordinary-source chains (an arrow p→r means r divides p+1, and each chain ends with one valuation of 5):

- 3^12+1 is divisible by 6481, then 6481→463→29→5.
- 5^4+1 is divisible by 313, then 313→157→79→5.
- p₀→12810187352747→37→19→5.
- p₀→12810187352747→28851773317→14425886659→5.

The listed internal nodes are prime; their exact Lucas or small sieve certificates are checked in the replay. The two branches of the shared parent are distinct factors of its one mandatory source, so the shared parent is not counted twice. Independently, the arrival-stack replay detects a duplicate at ordinary prime 157; the single modular saturation witness at 5 already suffices.

## Comparisons and verification

- Replayed the prior candidate index ceiling 240,000: 597 minimal divisibility labels, covering 5,733/10,001 scoped odd multipliers. Scan ceiling 1,200,000: 784 minimal labels, 6,182 covered. A focused search of 32 low uncovered multipliers at higher candidate indices found the new 113 certificate; including it increases coverage to **6,208/10,001 (62.07%)**. The final divisibility antichain has **776** labels because 113 makes several previously minimal multiples redundant. The net coverage gain is 475 odd values, within the reporting interval only.
- Main scan: 433,262 probable-prime screens, 74,431 order checks on candidates, 1,779 certified modular roots and matching descending/stack closures (41,013 and 74,601 visits respectively in this scan). The earlier fixed-seed stage separately verifies 2,811 exact traversal comparisons. Focused search: 558,502 indexed trials, 184,764 after the small-prime wheel, one exact candidate root, rejected independently by both closure methods and the residue test. All contributors used in proofs have deterministic certificates; the probable-prime stage only proposes candidates.
- Overall: 14,055,388 initial source-screen visits, 1,780 residue checks, 235,772 rho steps, 105,162 factor-product checks, 4,640 complete Lucas proofs in 25,291 witness attempts. Measured 12,464 ms, including 6,423 ms for scans and final summaries. No paid work, human refereeing or prize submission.
- External context: the [Fermat factor catalog](https://www.fermatsearch.org/factors/composite.php) records the p₀ factor and composite F26 cofactor, not its full factorization; [Maciejewski's bounded-box reductions](https://arxiv.org/abs/2605.20475) concern a different source box. This proof does not factor the remaining F26 cofactor, exclude m=1, or establish universality outside the stated marks. There are 3,793 unmatched odd values in the reporting range; unmatched is not an existence claim.

## Reproduction (package-free JavaScript)

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
const P=[];for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)P.push({p,q,e,f:F(q+1)});}
function close(roots,K,work){const use=new Set(),cnt=[0,0,0],todo=roots.slice();let tw=0;
 while(todo.length){const [p,e]=todo.pop();work.n++;if(p===2){tw+=e;continue;}
 let i=p===K[0].p?0:p===K[1].p?1:K[2]&&p===K[2].p?2:-1;
 if(i>=0){cnt[i]+=e;if(cnt[i]>K[i].e)return {bad:2};continue;}
 if(e!==1||use.has(p))return {bad:1};use.add(p);for(const v of F(p+1))todo.push(v);
 }return {tw,use,cnt,bad:0};}
const w={n:0},Kout=[];let triples=0;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(P[i].p!==P[j].p)
for(let k=j+1;k<P.length;k++)if(P[k].p!==P[i].p&&P[k].p!==P[j].p){
 const K=[P[i],P[j],P[k]],y=close(K.flatMap(x=>x.f),K,w);triples++;if(!y.bad)Kout.push({K,y});
}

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

function independent(roots,K,virtual=[]){
 const stack=roots.concat(virtual).map(p=>[p,1]);
 for(const x of K)for(const [p,e] of x.f)stack.push([BigInt(p),e]);
 const used=new Map(),grades=new Map(K.map(x=>[BigInt(x.p),x.e]));let visits=0;
 while(stack.length){
  const [p,e]=stack.pop();visits++;
  if(p===2n)continue;
  const n=(used.get(p)||0)+e;
  if(n>(grades.get(p)||1))return {pass:false,p:String(p),n,visits};
  used.set(p,n);
  if(grades.has(p))continue;
  certify(p);
  for(const [q,v] of factor(p+1n)){certify(q);stack.push([q,v]);}
 }
 return {pass:true,visits};
}

const oldV=76861124116481n,root=1n<<26n;if(pow(2n,root,oldV)!==oldV-1n||oldV%3n!==2n)throw Error("F26 seed");certify(oldV);
let K26=null,seedTests=0;for(const {K} of Kout){const b=closeBig([oldV],K,true),v=independent([oldV],K);if(b.pass!==v.pass)throw Error("seed comparison");seedTests++;if(b.pass){if(K26)throw Error("multiple survivors");K26=K;}}
if(!K26||K26.map(x=>x.q).join()!=="531441,625,16807")throw Error("seed scope");
const ref=closeBig([oldV],K26,true);if(ref.P.find(([p])=>p===3n)[1]!==11)throw Error("3 slack");
const constants={K:K26.map(x=>x.q),v3:11,seedTests};let mr=0,order=0,checks=0,pairs=0,stackSteps=0,descSteps=0;

const occupied=new Set(ref.P.filter(x=>!x[2]).map(x=>x[0].toString())),B=ref.P.filter(x=>!x[2]).reduce((z,[p])=>z*p,15n);let fast=0,prefixFast=0,fastMiss=0,gcdCalls=0;
function gate(p){gcdCalls++;return occupied.has(p.toString())||gcd(p+1n,B)>1n||(p+1n)%49n===0n;}
const rows=[],S=Date.now(),max=1200000,oldMax=240000,step=1n<<28n;
for(let k=1;k<=max;k++){
 const p=1n+BigInt(k)*step;
 if(p%3n===0n||p%5n===0n||p%7n===0n||p%11n===0n||p%13n===0n||p%17n===0n)continue;
 mr++;if(!probable(p))continue;
 let m=BigInt(k);while(!(m&1n))m>>=1n;
 order++;if(pow(2n,root*m,p)!==p-1n)continue;
 for(const [q] of factor(m))while(m%q===0n&&pow(2n,root*(m/q),p)===p-1n)m/=q;
 if(m>20001n||p===oldV)continue;
 certify(p);checks++;if(pow(2n,root*m,p)!==p-1n)throw Error("direct modular root");
 const d=closeBig([oldV,p],K26,true),v=independent([oldV,p],K26);pairs++;descSteps+=d.steps;stackSteps+=v.visits;
 if(d.pass!==v.pass)throw Error("closure conflict");
 const parity=p%3n===2n;
 if(parity&&d.pass&&d.P.find(([q])=>q===3n)[1]!==12)throw Error("parity strict");
 
 const direct=gate(p);if(direct){if(d.pass&&!parity)throw Error("false residue exclusion");fast++;if(k<=oldMax)prefixFast++;}
 if(!direct&&!d.pass)fastMiss++;
 rows.push({k,m:Number(m),p:String(p),bad:!d.pass,parity,direct});
}
const M=10001,odd=Array.from({length:M},(_,i)=>2*i+1);
function family(pred){const labs=[...new Set(rows.filter(pred).map(x=>x.m))].sort((a,b)=>a-b), min=labs.filter(x=>!labs.some(y=>y<x&&x%y===0));return {labs:labs.length,min,covered:odd.filter(x=>min.some(y=>x%y===0)).length};}
const old=family(x=>x.k<=oldMax&&x.bad), parityOld=family(x=>x.k<=oldMax&&(x.bad||x.parity)), extended=family(x=>x.bad), all=family(x=>x.bad||x.parity);
if(old.min.length!==597||old.covered!==5733)throw Error("inherited replay");
const strict=rows.filter(x=>x.parity&&!x.bad), strictNew=strict.filter(x=>!extended.min.some(d=>x.m%d===0));

const targets=odd.filter(m=>m>1&&!extended.min.some(d=>m%d===0)).slice(0,32),newRows=[];
let targetTrials=0,targetWheel=0,targetOrder=0,targetPrime=0;
for(const j of targets){const p0=BigInt(j),s=1+Math.floor(max/j);for(let i=s;i<s+18000;i++){
 const k=i*j,p=1n+BigInt(k)*step;targetTrials++;
 if([3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n].some(q=>p%q===0n))continue;targetWheel++;
 if(pow(2n,root*p0,p)!==p-1n)continue;targetOrder++;
 if(!probable(p))continue;targetPrime++;certify(p);
 const b=closeBig([oldV,p],K26,true),v=independent([oldV,p],K26);
 if(b.pass!==v.pass)throw Error("tight label agree");
 const obj={k,m:j,p:String(p),bad:!b.pass,parity:p%3n===2n,cause:v.p??null,desc:b.steps,stack:v.visits,direct:gate(p)};newRows.push(obj);rows.push(obj);
 if(obj.bad||obj.parity)break;
 }}
const targetCombined=family(x=>x.bad||x.parity);
const firstUncovered=odd.filter(x=>!all.min.some(y=>x%y===0)).slice(0,20);
console.log(JSON.stringify({constants,triples,source:Kout.length,types:P.length,sourceVisits:w.n,max,oldMax,mr,order,checks,pairs,stackSteps,descSteps,rhoOps,divChecks,certs,certAttempts,loopMs:Date.now()-S,totalMs:Date.now()-T,old:{labs:old.labs,min:old.min.length,covered:old.covered},parityOld:{labs:parityOld.labs,min:parityOld.min.length,covered:parityOld.covered},extended:{labs:extended.labs,min:extended.min.length,covered:extended.covered},all,strict,strictNew,firstUncovered,targets,newRows,targetTrials,targetWheel,targetOrder,targetPrime,targetCombined,fast,prefixFast,fastMiss,gcdCalls,modulus:B.toString(),occ:occupied.size}));

```
