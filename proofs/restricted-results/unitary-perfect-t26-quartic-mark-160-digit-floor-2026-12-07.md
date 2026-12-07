# A conditional 160-digit prime-power floor for unitary perfect numbers
Founding research direction: BUGZ. AI-assisted derivation and exact replay. 2026-12-07T18:31:51.849Z UTC (ordinary timestamp).

Use the notation of the [prior quartic-mark bound](https://github.com/onethewar/sluts/blob/0d3370b815e7f3d4c18c6ec1efc2d76ccc45b3c6/proofs/restricted-results/unitary-perfect-t26-quartic-mark-forced-size-2026-12-07.md): $N$ is unitary perfect, $v_2(N)=2^{26}m$ with $m$ odd, and exactly three odd prime bases are marked (their exact exponents are at least two). Put $R=76861124116481$, $D=12810187352747$, and $M=9271219361$.

1. If $v_2(e_R)=2$, an odd prime-power component is at least $M^{16}$, a 160-digit integer. The previous conditional floor was $409^{32}$ (84 digits).
2. If $R$ is ordinary and $D$ is marked, then $v_2(e_D)=4$ is impossible. If instead $v_2(e_D)=3$, mandatory-source closure leaves only the four possible pairs of other marks $(3,7),(3,97),(7,123601),(97,123601)$.

## Proof
The identity $2N=\prod_{p^{e_p}\parallel N}(p^{e_p}+1)$ implies that two independent occurrences of an ordinary odd base contradict its exact exponent one. Further, $p^{2^k}+1\mid p^{e_p}+1$ when $v_2(e_p)=k$. Any partial prime divisor supply is valid because omitted demands cannot cancel included demands. The [previous certificate](https://github.com/onethewar/sluts/blob/0d3370b815e7f3d4c18c6ec1efc2d76ccc45b3c6/proofs/restricted-results/unitary-perfect-t26-quartic-mark-forced-size-2026-12-07.md) proves the exhaustive five possible other mark pairs and the five exponent divisibility floors for the case $v_2(e_R)=2$. In all these cases $17$ and $M$ are mandatory from $R^4+1$.

* If the marks are $R,3,409$ and $v_2(e_{409})=5$, a new prime $19404946542017$ divides $409^{32}+1$. By successive ordinary expansions it forces $17$, along the chain $19404946542017\to53018979623\to6293801\to4621\to2311\to17$. Each arrow certifies divisibility of the previous prime plus one; all vertices of the chain are ordinary. This duplicates the direct arrival from $R^4+1$. Thus $64\mid e_{409}$.
* If the marks are $R,3,277$ and $v_2(e_{277})=6$, the prime $49497089\mid277^{64}+1$ forces $41$ via $86837$. Independently $M$ forces $41$ via $409$. None of these nodes are marked, so $128\mid e_{277}$.

The revised five lower bounds are $139^{512},277^{128},409^{64},M^{16},M^{32}$. Exact integer comparison gives minimum $M^{16}$, which has 160 digits. No existence or optimality claim follows.

If $R$ is ordinary, it is a mandatory source from the 2-component by the cited seed certificate and cannot be selected as a mark. For $v_2(e_D)=4$, the three certified partial demands from $D^{16}+1$ are $2017,694952161,12641478238369$. The first two were available previously; the third is the new factor. Build the full descending DAG of forced ordinary expansions from these and $R$, stopping at $D$. Any choice outside the graph cannot change the demands within it. Optional stops within it represent at most two other marks; repeated ordinary arrivals refute a cut. Enumerating all $1+26+\binom{26}{2}=352$ cuts gives zero survivors. For $v_2(e_D)=3$, use $97,123601\mid D^8+1$ instead, certifying both individually. Of 22 cuts, the stated four survive; survival does not prove any completion. The source replay includes strictly larger or separate controls: limited $409^{64}+1$ factors do not presently exclude its class and the partial $R^8+1$ source leaves seven cuts.

## Scope and replay
Original [Erdős #1052](https://www.erdosproblems.com/1052); unitary product identity as in [Subbarao and Warren](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/741FD190AF22FFAC67645BCB29324531/S000843950005267Xa.pdf/div-class-title-unitary-perfect-numbers-div.pdf). The same conditional floor rose 84 to 160 digits, not universal proof progress. Two exact exponent classes were eliminated in the quartic branch; one separate $D$ class was excluded and four candidates retained in another. Unfactored residuals are not assumed prime. No acceptance, payout, or external review.

The Node replay uses recursive Lucas certificates, exact products and two traversals, and makes 388 cut decisions across six graphs, 4,505 stack arrivals, 9,110 descending visits, 198 rho steps, 213 product checks, 15 Lucas certificates and 60 witness attempts (0.070 s retained run). A separate Python/SymPy replay agrees on 377 focused cuts across five graphs (0.0065 s, excluding import). Discovery found the 409 factor in 2.004 s for its ECM stage, and the $D^{16}+1$ factor in 1.266 s including its partial-factor stage; other timed exploratory rows and unsuccessful caps are retained separately. Proof and packaging time unmetered. Save the fenced source as next.js and run node next.js.

Next: $M^{16}$ is now the floor-setting row. Eliminate it or tighten admissible exact exponent classes of its other mark, without treating the probable large cofactor as certified.

## Exact Node.js certificate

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
const r8 = [[35153n,1]], d16=[[2017n,1],[694952161n,1],[12641478238369n,1]], y277_64=[[49497089n,1]],y409_64=[[641n,1]];
for(const [p,j,fac] of [[R,8,r8],[D,16,d16],[277n,64,y277_64],[409n,64,y409_64]]){
 let k=p**BigInt(j)+1n;for(const [q,e] of fac){certify(q);if(k%q**BigInt(e))throw Error('source'); k/=q**BigInt(e);}
}
prove('R8',[R],r8);
prove('R ordinary D16',[D],[[R,1],...d16]);
prove('R ordinary D8',[D],[[R,1],...certPart(D,8)]);
prove('R quartic 277^64',[R,3n,277n],[[17n,1],[M,1],...y277_64]);
const q409=19404946542017n;certify(q409);if((409n**32n+1n)%q409)throw Error('source 409^32');
prove('R quartic 409^32',[R,3n,409n],[[17n,1],[M,1],[q409,1]]);
prove('R quartic 409^64',[R,3n,409n],[[17n,1],[M,1],...y409_64]);
const bounds=[[139n,512n],[277n,128n],[409n,64n],[M,16n],[M,32n]].map(([p,e])=>p**e);if(bounds.reduce((a,b)=>a<b?a:b)!==M**16n||String(M**16n).length!==160)throw Error("floor");
console.log(JSON.stringify({work,rhoOps,divChecks,certs,certAttempts,out,ms:Date.now()-T}));
```

## Independent Python replay

```python
from collections import Counter
from itertools import combinations
from sympy import factorint,isprime
from time import perf_counter
t=perf_counter(); R=76861124116481;D=12810187352747;M=9271219361
tests=[
 ('D16 ordinary R',[D],[R,2017,694952161,12641478238369],D,16,0),
 ('D8 ordinary R',[D],[R,97,123601],D,8,4),
 ('277^64 quartic R',[R,3,277],[17,M,49497089],277,64,0),
 ('409^32 quartic R',[R,3,409],[17,M,19404946542017],409,32,0),
 ('409^64 quartic R',[R,3,409],[17,M,641],409,64,1),
]
for name,fixed,rs,p,e,expect in tests:
 sources=rs[1:] if fixed==[D] else rs[2:]
 assert all((p**e+1)%q==0 and isprime(q) for q in sources)
 if fixed==[D]:
  assert isprime(R) and pow(2,1<<26,R)==R-1
 else:
  assert (R**4+1)%(17*M)==0 and isprime(17) and isprime(M)
 rules={}
 work=list(rs)
 while work:
  q=work.pop()
  if q in fixed or q in rules: continue
  f={int(a):b for a,b in factorint(q+1).items()}
  prod=1
  for a,b in f.items():assert isprime(a);prod*=a**b
  assert prod==q+1
  rules[q]=[a for a,b in f.items() for _ in range(b) if a!=2]
  work+=rules[q]
 opt=set(rules)-{R}
 survivors=[];n=0
 for j in range(4-len(fixed)):
  for c in combinations(sorted(opt),j):
   n+=1;stop=set(c)|set(fixed)
   frontier=Counter(rs)
   while True:
    if any(frontier[u]>1 for u in frontier if u not in stop):break
    active=[u for u in frontier if u not in stop and frontier[u]>0 and u in rules]
    if not active:survivors.append(c);break
    v=max(active);frontier[v]=0
    frontier.update(rules[v])
   # removing an arrival is sound because all subsequently expanded sources are smaller.
 assert len(survivors)==expect,(name,survivors)
 print(name,n,len(rules),survivors)
print('seconds',perf_counter()-t)
```
