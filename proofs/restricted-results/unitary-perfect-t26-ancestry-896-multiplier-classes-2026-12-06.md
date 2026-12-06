# Unitary perfect numbers: level-26 ancestry gate and 896 multiplier classes

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT. Recorded 2026-12-06T20:01:05.418Z (UTC, not notarized).

**Scope.** A hypothetical unitary perfect number has power of two 2^a with a=2^26 times an odd multiplier m, exactly three odd prime powers with exponent at least two, each at most 1,000,000, and no bound on the remaining odd primes, all of which have exponent one. Within that scope this proves exclusions for 896 minimal divisibility classes of m. Every odd multiple of a listed label is excluded; 6,601/10,001 odd multipliers in [1,20,001] are covered. Neither level 26 nor [unrestricted Erdős #1052](https://www.erdosproblems.com/1052) is resolved.

## Inherited exact constraints

Use the balance product of all prime-power sources (p^e+1) = 2N. A prime entering a source must be present in N, and every odd prime of exponent one contributes its own source p+1 exactly once. An odd child of such a source is strictly less than its parent. Overspending the known exponent of a prime cannot be repaired by subsequent sources.

The [preceding proof and replay](https://github.com/onethewar/sluts/blob/a2f4878175e93cc9b16450e4964684e49264ec8d/proofs/restricted-results/unitary-perfect-t26-residue-gates-and-113-2026-12-06.md) establish that the Fermat seed p₀=76,861,124,116,481 leaves only the three marks 3^12, 5^4 and 7^5. Their sources together with the seed force 20 ordinary primes and marked valuations (11,4,4). This replay regenerates those inputs. The [Fermat factor catalogue](https://www.fermatsearch.org/factors/composite.php) provides external context for the remaining composite F26 cofactor.

All factors of the initial source 2^a+1 are ordinary because the 2-part of the order of 2 modulo such a prime is 2^27. Each such prime is 1 modulo 2^27 and so 1 modulo 8, making 2 a quadratic residue; its order divides (q−1)/2. Therefore q=1+2^28 k. The initial source is squarefree, and p₀ is its only prime 2 modulo 3: the product residue demands an odd count, p₀ already contributes one, and the one remaining unit of 3 permits at most one additional such root.

## A two-generation ancestry certificate

In any hypothetical completion, call the initial source primes besides p₀ the new roots. Every new ordinary prime not a root must occur in the source of some other new ordinary prime. It has exactly one parent because its exponent is one. An inherited source would have already made it an inherited prime. Strictly descending odd factors terminate, so the new primes have rooted ancestry, not autonomous components.

Neither 3 nor 7 divides the initial source. Since exactly one unit each of 3 and 7 is still required, exactly one new ordinary prime s has 3 dividing s+1, with valuation one, and exactly one new ordinary prime spends the unit of 7 (possibly the same prime). Thus s is the unique new ordinary prime 2 modulo 3. This cannot be a root. It has a unique new parent t, which is 1 modulo 3. All other odd factors of t+1 are 1 modulo 3, including 7 if used. Therefore t+1 is −1 modulo 3 and its odd part is −1 modulo 3, so v₂(t+1) is even. Every other new ordinary prime p distinct from s and t has p≡1 mod3, odd part of p+1 congruent to 1 mod3, and odd v₂(p+1). Roots have v₂(q+1)=1 by their order condition, making t a nonroot: s is at least two edges below an initial source root. If one discovers any additional ordinary prime 2 modulo 3, or a second 1-modulo-3 parent whose source has even 2-valuation, completion is impossible.

As a related inexpensive check, a root q's odd source part cannot have an odd divisor 2 modulo 3: all its odd factors are 1 modulo 3, including the possible unit of 7. The prime s must satisfy s≡2 mod9 when v₂(s+1) is even, and s≡5 mod9 when odd, by dividing its source by the single unit of 3.

## Three compact exclusions that do not require primality

Any integer D coprime to p₀ with D≡2 mod3 and 2^(2^26·j)≡−1 mod D rules out every odd multiple m of odd j. Raising the modular relation to the odd power m/j makes D divide the initial source without containing p₀, whereas all its prime factors would then have to be 1 modulo 3. This is a complete rejection regardless of whether D happens to be prime.

| j | D |
|---:|---:|
| 133 | 427494737969153 |
| 173 | 724546487320577 |
| 241 | 1820330083483649 |

The main scan also certifies a root for j=61 at 1,200,533,821,980,673 (Lucas base 13); closure overspends ordinary prime 11. The focused scan finds closure certificates for 251 and 253 as well as the residue certificate for 241.

## Before, after, verification, residual

The inclusion-minimal labels grew 776→896, certified coverage 6,208→6,601 of 10,001 (+393, 66.01%). The base candidate index grew 1.2 million→6 million; three focused classes added 33 covered multipliers after the main scan. All 2,232 main modular roots and 3 focused roots pass deterministic Lucas certification, and the descending and independent arrival-stack traversals agree on their contradictions. A separate progression marking pass checks all 10,001 coverage decisions against the minimal antichain. The ancestry congruences were also checked by fully factoring 39,231 primes of residue 1 and 39,265 of residue 2 below one million, not used as an external proof of the general statement.

Counters in the initial scan: 1,204,415 probable-prime screens; 353,280 order checks; 8,901,834 wheel writes; 51,600 descending and 93,589 stack visits for the main roots; 1,559,277 focused indexed trials with 507,757 after the wheel; 6,006 complete Lucas proofs, 33,466 witness attempts; 476,238 rho steps and 301,023 factor-product checks. Initial scan replay 36.883 s including earlier seed verification, before adding the final coverage and residue audit; the complete replay took 38.448 s. No speedup against an equal-work external baseline is claimed.

Residual: 3,400 unmatched odd multipliers in the reporting interval, including m=1; the unknown F26 cofactor, other mark models and the unrestricted problem. No award, submission, or external certification.

Save the following as `replay.js` and run `node replay.js`. The full labels are in `targetCombined.min`.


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
const rows=[],S=Date.now(),max=6000000,oldMax=240000,step=1n<<28n;
const wheel=new Uint8Array(max+1);let wheelWrites=0;
 const wheelT=Date.now();
 for(const ell of ps.filter(p=>p>2&&p<=251)){const E=BigInt(ell),b=Number((E-pow(step,E-2n,E))%E);for(let k=b;k<=max;k+=ell){wheel[k]=1;wheelWrites++;}}
 const wheelMs=Date.now()-wheelT;
for(let k=1;k<=max;k++){
 if(wheel[k])continue;
 const p=1n+BigInt(k)*step;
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

const baseline=family(x=>(x.k<=1200000||(x.m===113&&x.p==='337335589797889'))&&(x.bad||x.parity));if(baseline.min.length!==776||baseline.covered!==6208)throw Error('6,208 baseline');const targets=odd.filter(m=>m>1&&!extended.min.some(d=>m%d===0)).slice(0,64),newRows=[];
let targetTrials=0,targetWheel=0,targetOrder=0,targetPrime=0;
for(const j of targets){const p0=BigInt(j),s=1+Math.floor(max/j);for(let i=s;i<s+25000;i++){
 const k=i*j,p=1n+BigInt(k)*step;targetTrials++;
 if([3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n].some(q=>p%q===0n))continue;targetWheel++;
 if(pow(2n,root*p0,p)!==p-1n)continue;targetOrder++;
 if(!probable(p))continue;targetPrime++;certify(p);
 const b=closeBig([oldV,p],K26,true),v=independent([oldV,p],K26);
 if(b.pass!==v.pass)throw Error("tight label agree");
 const obj={k,m:j,p:String(p),bad:!b.pass,parity:p%3n===2n,cause:v.p??null,desc:b.steps,stack:v.visits,direct:gate(p)};newRows.push(obj);rows.push(obj);
 if(obj.bad||obj.parity)break;
 }}
const targetCombined=family(x=>x.bad||x.parity);const delta=odd.filter(v=>targetCombined.min.some(x=>v%x===0)&&!baseline.min.some(x=>v%x===0));
const firstUncovered=odd.filter(x=>!all.min.some(y=>x%y===0)).slice(0,20);

const auditT=Date.now();let checked=0,one=0,rootLike=0,rootPair=0,special=0,parityEven=0,mod9=0;
for(const p of ps){if(p===2)continue;const f=F(p+1),h=f[0][1],a=f.filter(([q])=>q%3===2&&q!==2).reduce((s,r)=>s+r[1],0);
 if(p%3===1){if(a%2!==(h+1)%2)throw Error("local parity");checked++;if(a===1){one++;if(h%2)throw Error("parent parity");}if(h%2===0)parityEven++;
  if(p%8===1){rootLike++;if(a%2)throw Error("child parity");if(a>=2)rootPair++;}
 }else if(p!==3){special++;const v=f.find(([q])=>q===3)?.[1]??0;if(v<1)throw Error("consumer");if(v===1&&a===0){mod9++;if(p%9!==(h%2?5:2))throw Error("mod9");}}
}
const audit={checked,one,rootLike,rootPair,special,parityEven,mod9,auditMs:Date.now()-auditT};
const cover=new Uint8Array(20002), rawAll=[...new Set(rows.filter(x=>x.bad||x.parity).map(x=>x.m))];
for(const z of rawAll)for(let k=z;k<cover.length;k+=2*z)cover[k]=1;
let coverChecks=0;for(const k of odd){coverChecks++;if(Boolean(cover[k])!==targetCombined.min.some(z=>k%z===0))throw Error("coverage");}
if(coverChecks!==10001||targetCombined.covered!==6601||targetCombined.min.length!==896)throw Error("replay baseline");
const compact=[[133n,427494737969153n],[173n,724546487320577n],[241n,1820330083483649n]];
for(const [j,d] of compact)if(d%3n!==2n||gcd(d,oldV)!==1n||pow(2n,root*j,d)!==d-1n)throw Error("compact proof");
const metrics={compact:compact.length,audit,coverChecks,baseline,targetCombined,delta,wheelMs,wheelWrites,constants,triples,source:Kout.length,types:P.length,sourceVisits:w.n,max,oldMax,mr,order,checks,pairs,stackSteps,descSteps,rhoOps,divChecks,certs,certAttempts,loopMs:Date.now()-S,totalMs:Date.now()-T,old:{labs:old.labs,min:old.min.length,covered:old.covered},parityOld:{labs:parityOld.labs,min:parityOld.min.length,covered:parityOld.covered},extended:{labs:extended.labs,min:extended.min.length,covered:extended.covered},all,strict,strictNew,firstUncovered,targets,newRows,targetTrials,targetWheel,targetOrder,targetPrime,targetCombined,fast,prefixFast,fastMiss,gcdCalls,modulus:B.toString(),occ:occupied.size};console.log(JSON.stringify(metrics));
```
