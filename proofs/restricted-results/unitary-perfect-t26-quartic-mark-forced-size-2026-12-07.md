# Unitary perfect numbers: a conditional 84-digit prime-power floor
Founding research direction: BUGZ. AI-assisted mathematics and exact checking. UTC record: 2026-12-07T15:02:52.807Z.

## Statement

Write $p^{e_p}\parallel N$ for an exact prime-power component. Assume $N$ is unitary perfect, $v_2(N)=2^{26}m$ with $m$ odd, and exactly three odd bases have exponents at least 2, called marked. Let $R=76861124116481$, $D=12810187352747$, and $M=9271219361$.

**1.** If $v_2(e_R)=2$, then the other two marked bases $(x,y)$ and the minimum divisibility of $e_y$ satisfy:

| $x$ | $y$ | $e_y$ is divisible by at least this power of 2 |
|---:|---:|---:|
| 3 | 139 | 512 |
| 3 | 277 | 64 |
| 3 | 409 | 32 |
| 3 | 9271219361 | 16 |
| 17 | 9271219361 | 32 |

In the fourth row, if $v_2(e_M)=4$, then $v_2(e_3)$ is neither 1 nor 3. The largest odd prime-power component is at least $409^{32}=375963649123010751979693402340014337600229017004100665617201817194934131287545204481$. The immediate floor from $R$ alone was $R^4$, so this is a factor of about $1.08\cdot10^{28}$, within that conditional class only. It is a necessary bound, not an exhibited balanced number or an assertion of optimality.

**2.** If $R$ is marked with an odd exponent and $D$ is also marked, then $32\mid e_D$. If $R$ is ordinary, $v_2(e_D)=2$ is impossible.

## Proof and scope

[Subbarao and Warren, *Unitary Perfect Numbers*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/741FD190AF22FFAC67645BCB29324531/S000843950005267Xa.pdf/div-class-title-unitary-perfect-numbers-div.pdf) gives the identity $2N=\prod_{p^e\parallel N}(p^e+1)$. The forced seed $R\mid 2^{2^{26}m}+1$ and descending mandatory-source cuts were established in the [previous low-valuation certificate](https://github.com/onethewar/sluts/blob/b8b3ff18b2744ec879e0b8f48a93ecd1be1ee65f/proofs/restricted-results/unitary-perfect-t26-uniform-valuation-class-source-cuts-2026-12-07.md); the seed is rechecked below. For $j=2^{v_2(e_p)}$, $e_p/j$ is odd, so $p^j+1\mid p^{e_p}+1$. It suffices to use **certified partial factors** of those sub-sources; every omitted contribution is nonnegative.

For each forced ordinary odd prime, the mandatory next source is $p+1$. Its odd divisors are smaller, so the search is finite. Twice demanding an ordinary odd prime contradicts balance. Stop at known marks or at tentative additional marks; the full descending graph before inserting those additional stops contains every prime whose ordinary expansion they can change. Thus enumerating cuts in this graph of size at most the remaining mark budget is exhaustive for avoiding a contradiction. Two differently organized replays (stack demand propagation and descending frequency aggregation) must agree; neither treats absence of overspend as a solution.

For the first claim, $17M\mid R^4+1$ and the two factors are certified. Starting with just these two odd demands and with $R$ already using one mark, 79 cuts give exactly the five listed pairs. With both marks fixed, test the successive $j=1,2,4,\ldots$ on the second mark through half the stated minimum. All those 29 cases fail. Adding the two indicated classes of $3$ to the fourth row's $M^{16}+1$ sub-source makes those two tests fail as well. Taking the minimum of the five component floors gives $409^{32}$. For the second claim, start with the full available $R+1$ demand in the odd-exponent case or one ordinary arrival of $R$ in the ordinary case, then add the corresponding certified partial sub-sources of $D$. All relevant cuts fail for the classes stated.

The conclusion advances one set of exceptional exponent classes, not unrestricted [Erdős #1052](https://www.erdosproblems.com/1052). The cases $v_2(e_R)\ge3$, residual $D$ classes, and higher-valuation witnesses still matter. No originality claim, referee acceptance, submission, or payment is asserted.

## Executable certificate

Run as a single Node.js file, no dependencies. Final replay: 287 cut decisions in 38 graphs; 2963 stack arrivals, 3238 descending visits, 19842 rho steps, 479 exact factor-product checks and 36 nontrivial Lucas proofs, in 0.536 s. Separate exploratory Brent scans: 9,006,192 updates in 3.315 s. Other exploratory/arithmetic branches and proof preparation are not included in the final replay clock. Unfactored cofactors are not assumed prime.

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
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

const R=76861124116481n,D=12810187352747n,U=14425886659n,V=28851773317n;
certify(R);if(pow(2n,1n<<26n,R)!==R-1n)throw Error("initial root");
const work={cases:0,arrivals:0,descending:0,graphs:0},out=[];
function prove(tag,fix,roots,{test}={}){
 const skip=new Set([2n,...fix]),room=3-fix.length,dag=new Map(),todo=roots.slice();
 while(todo.length){const [p]=todo.pop();certify(p);if(skip.has(p)||dag.has(p))continue;
  const f=factor(p+1n);for(const [q] of f){certify(q);if(q!==2n&&q>=p)throw Error("descent");}dag.set(p,f);todo.push(...f);
 }
 const opts=[...dag.keys()].filter(p=>p!==R).sort((a,b)=>a<b?-1:1);
 let checks=0,cnt=[0,0,0,0],pass=[];
 function stackCheck(cuts){const skip2=new Set([...skip,...cuts]),arr=roots.slice(),seen=new Set();
  while(arr.length){const [p,e]=arr.pop();work.arrivals++;if(skip2.has(p))continue;if(e>1||seen.has(p))return false;seen.add(p);arr.push(...dag.get(p));}return true;
 }
 function sortedCheck(cuts){const stop=new Set([...skip,...cuts]),freq=new Map();
  function put(p,e){if(!stop.has(p))freq.set(p,(freq.get(p)||0)+e);}
  for(const [p,e] of roots)put(p,e);
  for(const p of [...dag.keys()].sort((a,b)=>a>b?-1:1)){work.descending++;const e=freq.get(p)||0;if(e>1)return false;if(e===1)for(const [q,v] of dag.get(p))put(q,v);}return true;
 }
 function rec(cuts,min){const p=stackCheck(cuts),q=sortedCheck(cuts);work.cases++;checks++;if(p!==q)throw Error("two traversals disagree");if(p){cnt[cuts.length]++;pass.push(cuts);if(test&&!test(cuts))throw Error("unexpected survivor "+tag);}
 if(cuts.length<room)for(let i=min;i<opts.length;i++)rec([...cuts,opts[i]],i+1);}
 rec([],0);work.graphs++;
 out.push({tag,checks,cnt,sources:roots.map(([p,e])=>[String(p),e]),passes:pass.map(k=>k.map(String))});return pass;
}
const M=9271219361n;
const certPart=(p,e,include=[])=>{
 let n=p**BigInt(e)+1n;const f=[];
 for(const b of [...ps.map(BigInt),...include]){let k=0;while(n%b===0n){n/=b;k++;}if(k){certify(b);f.push([b,k]);}}
 if(f.reduce((z,[q,e])=>z*q**BigInt(e),n)!==p**BigInt(e)+1n)throw Error('partial multiplication');
 return f;
};
const X=[3n,3n,3n,3n,17n],Y=[139n,277n,409n,M,M], eMax=[256,32,16,8,16];
const K=[[17n,1],[M,1]];if((R**4n+1n)%(17n*M)!==0n)throw Error('R source divisibility');
const pair=prove("R v2=2",[R],K);
if(pair.map(q=>q.join(":")).sort().join(",")!==X.map((x,i)=>x+":"+Y[i]).sort().join(","))throw Error('unexpected R support');
const source=(p,e)=>e<=2||(p<500n&&e<=8)?factor(p**BigInt(e)+1n):certPart(p,e);
for(let i=0;i<Y.length;i++)for(let e=1;e<=eMax[i];e*=2)
 prove("R pair "+X[i]+":"+Y[i]+" y2^ "+e,[R,X[i],Y[i]],[...K,...source(Y[i],e)],{test:()=>false});
for(const e of [2,8])prove("R,3,M; 3 class "+e,[R,3n,M],[...K,...source(M,16),...source(3n,e)],{test:()=>false});
const rsrc=factor(R+1n);
for(const e of [1,2,4,8,16])prove("R odd D class "+e,[R,D],[...rsrc,...(e<=2?source(D,e):certPart(D,e,e===16?[694952161n]:[]))],{test:()=>false});
prove("R ordinary D4",[D],[[R,1],...certPart(D,4)],{test:()=>false});
const powers=Y.map((q,i)=>q**BigInt(eMax[i]*2));
const bound=powers.reduce((a,b)=>a<b?a:b);
if(bound!==409n**32n)throw Error("bound");
const result={work,rhoOps,certs,certAttempts,divChecks,ms:Date.now()-T,bound:String(bound),out:out.map(x=>[x.tag,x.checks,x.cnt])};
console.log(JSON.stringify(result));
```
