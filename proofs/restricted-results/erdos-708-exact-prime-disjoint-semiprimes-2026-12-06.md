# Erdős #708: exact semiprime extremum for prime-disjoint witness groups

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT. Recorded 2026-12-06T16:32:12.506Z UTC (not notarized).

## Theorems

Let A be a set of n distinct semiprimes (squares allowed), I an interval of max(A)=M consecutive positive integers, and τ the minimum number of distinct elements of I whose product is divisible by the product of A. Assign each a∈A a multiple in I and group sources assigned to the same integer. Join two groups when their assigned *sources* share a prime factor. Let H be the largest number of groups in a connected component of this overlap graph, for any particular assignment. There is always an assignment since a≤M. The theorem holds for every assignment, not only a chosen optimal one.

**Overlap bound.** There is an integer saving S such that τ≤2n−S and 6n≤S²+max(24,3H+2)S. In particular for any fixed H the additive error relative to 2n−√(6n) is bounded independently of n, and the leading coefficient is sharp by the lower examples below. The previous all-semiprimes bound had additive O(n^(1/4)) without an H restriction; either bound can be used.

**Exact prime-disjoint bound.** For n≥25, restricting to inputs admitting an assignment with H=1, the extremum of τ is
`2n + 1 − ceil((sqrt(24n + 1) − 1)/2)`.
This includes but is not limited to inputs with a single common multiple in I. It extends from a lower witness family and asymptotic results to an exact extremum over the specified multi-group domain, not over all semiprimes or [unrestricted #708](https://www.erdosproblems.com/708).

## Component packing and disjoint accounting

For a group with m_i sources and assigned witness b_i, let C_i=Σ_p min(d_ip,v_p(b_i)), where d_ip is that group's valuation demand. The first v_p(a) labels of p for each source a represent it as a two-slot subset of the C_i labels. These subsets are different for different a, so m_i≤binom(C_i,2). Also C_i≥2 because b_i is a multiple of a source. Selecting all primaries within a component gives a saving of at least Σ_i(C_i−1) within that component: allocated demands sum independently over distinct witnesses and the aggregate cap cannot reduce their summed covered units.

Now take a component j of h_j groups and m_j sources, and use the simultaneous promotion lemma from the [sharp semiprime coefficient proof](https://github.com/onethewar/sluts/blob/affb60724bc9911955a8b260bbac9d8e64685498/proofs/restricted-results/erdos-708-sharp-semiprime-savings-2026-12-06.md). Write d_p for the component's total demand and b_p for the total valuation of its primary witnesses. Let C=Σ_p min(d_p,b_p). For each p with p²≤M, d_p≥3 and b_p=1, add one multiple of p² in I. If there are k₀ such primes, these promotions cost at most k₀ distinct extra carriers and gain at least 2k₀ capped valuation units; they may share carriers. For D=C+k₀, the guaranteed saving is D−h_j.

For completeness, let k count small primes with d_p≥3, ℓ other small primes and b large primes. Then 2k+ℓ+b≤D, because every involved prime starts with at least one supplied unit and each high-demand small prime has two effective slots. At most 2ℓ sources meet the low-demand small primes. Two large primes cannot form a source since each exceeds √M. Hence m_j≤binom(k+1,2)+kb+2ℓ. If k≤1 this is at most 2D. Otherwise it is at most kD−(3k²−k)/2, whose integral maximum is floor(D(D+1)/6): the maximizer is the integer nearest (2D+1)/6, with either choice on ties. Thus m_j≤max(2D, floor(D(D+1)/6)).

Choose the larger guaranteed saving S_j of the primary and promotion selections in component j. Then h_j≤S_j and D≤S_j+h_j. Distinct components have disjoint demanded prime sets. The union of their selected carrier sets therefore realizes at least the sum of independently capped covered units, while coincident carriers are physically paid for once. This holds even if a promotion in one component is the primary of another. Finish by choosing one unused carrier of any still-deficient prime per step: the product of a length-M interval has each valuation at least v_p(M!), which dominates the product of the distinct source integers ≤M. Each step decreases the total deficit by at least one. Therefore τ≤2n−S for S=Σ_j S_j.

Put u=S_j, h=h_j. The component bound gives 6m_j≤max(12(u+h),(u+h)(u+h+1)). The linear term is at most 24u. The quadratic term is at most u²+(3H+2)u, since 2uh≤2Hu and h(h+1)≤(H+1)u. Summing and using Σu²≤S² proves the overlap bound. For fixed H, it implies S≥√(6n)−max(24,3H+2)/2.

## Exact upper bound for H=1

Let q(u)=(u+1)(u+2)/6 and define B(u)=min(u(u+1)/2, max(2u+2,floor(q(u)))). For H=1, a component is one group and satisfies m_j≤B(S_j) by both bounds. We show that a partition S=Σu of positive parts verifies ΣB(u)≤floor(q(S)) when S≥11, and ΣB(u)≤24 when S≤10.

If some part a≥10, then B(a)=floor(q(a)). For every integer x≥1, q(a+x)−q(a)=(2ax+x²+3x)/6 is at least both q(x) and 2x+2 (the latter follows already at a=10, with equality for x=1). Thus floor(q(a+x))−floor(q(a))≥B(x) and repeated merging gives the upper bound. If every part is smaller than 10, the table for u=1,…,9 is 1,3,6,10,12,14,16,18,20. It gives B(u)≤(5/2)u, and q(S)≥(5/2)S for S≥12. For S≤9 the same ratio gives at most 22. At S=10 equality 25 would require every part to be four, impossible. At S=11, an integer sum at least 27 can lose at most 1/2 relative to 27.5. Only a part four loses zero and only a part five loses exactly 1/2; four-parts and at most one five cannot sum to eleven. The case S≤10 containing a part a≥10 is just S=a=10 and B(10)=22. This completes the partition bound.

For n≥25 we must have S≥11. Put F(D)=floor(D(D+1)/6) and let D_* be the least D with F(D)≥n. The preceding proof gives S≥D_*−1 and τ≤2n−D_*+1. Solving the integer inequality for D_* gives the ceiling in the theorem.

## Matching lower bound for each n≥25

The geometry is the [published split-band construction by erdos-sweep with Sanjay Keerthan](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved). We use it with the optimizing integer k=floor((D_*+2)/3), h=D_*−2k, so F(D_*)=k(k+1)/2+kh. Choose k small primes from [X,1.05X] and h large primes from [1.15X,1.20X], possible for arbitrarily large X by the prime number theorem. Include every small-small pair product including squares, and n−k(k+1)/2 distinct small-large products, with at least one for each large prime. This is possible: D_*≥12, k≥4, h≥(D_*−4)/3, and F(D_*)−F(D_*−1)≤ceil(D_*/3). In particular (k−1)h≥F(D_*)−F(D_*−1)−1, so n≥F(D_*−1)+1≥k(k+1)/2+h.

An interval of length M≤1.26X² centered at a CRT integer U is chosen so U has valuation two on each small prime and one on each large prime. For a small p impose U≡p² mod p³. For a large q impose a nonzero multiple mod q² positioning the adjacent q² multiples just outside the interval, possible because q²−M>2q for sufficiently large X. Use the CRT modulo the pairwise coprime prime powers and take U sufficiently positive. Any off-center number with two different demanded primes would have nonzero displacement from U divisible by their product (at least X²), larger than the half-length. Similarly no off-center number supplies a small-prime square, and no large-prime square is in the interval at all. Only U can supply more than one useful unit, supplying exactly D_* demanded units. Thus every cover costs at least 2n−D_*+1, and filling from U attains it. The assignment with sole witness U has H=1. The construction and prior general lower claim are credited; the new theorem is the matching upper bound for the broad prime-disjoint assignment class and the quantitative H bound.

## Verification, expenditure, and residual

- **1,076/1,076** upper constructions independently verified by multiplying the actual selected positive integers and testing divisibility. Includes 58 prime-disjoint multi-group cases, 996 overlapping cases, and 24 deliberate cross-component shared selections. 42,392 assignments, 35,260 groups, 1,397 components, 96 promotions, 8,089 filler scans.
- **22/22** separately parameterized exact interval examples (n=25 to 300) matched the new formula, with 1,786,109 carrier-progression visits and direct verification of off-center capacity. 6,303 trial divisibility operations generated available fixture primes.
- **3,000/3,000** partition budgets independently checked by integer recurrence with 4,498,500 transitions. Full replay measured 1,897 ms. It is not an external replication or coverage estimate.
- Example in the exact domain: at n=1,000,000 the extremal value is 1,997,552; the prior unrestricted-semiprime upper bound there was 1,997,668, which is not an exact value for unrestricted semiprime inputs. Residual: remove the overlap-size dependence and handle sources with more than two prime factors. No paid work or prize submission.

## Replay (package-free JavaScript)

```js

const T=Date.now(); let state=708261630,sourceCount=0,groupCount=0,compCount=0,upperCases=0,exactCases=0,paired=0,overlap=0,disjointMulti=0,progressions=0,promotions=0,fillScans=0,partitionChecks=0,partitionPairs=0,primality=0,sharedSelections=0;
const rng=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return Math.floor(n*state/4294967296);};
const vp=(x,p)=>{let e=0;while(x%p===0n){x/=p;e++;}return e;};
const V=n=>Array(n).fill(0),S=x=>x.reduce((a,b)=>a+b,0),plus=(a,b)=>a.map((x,i)=>x+b[i]);
const cap=(a,b)=>a.map((x,i)=>Math.min(x,b[i]));
const mx=(x)=>Math.max(...x), md=(a,m)=>((a%m)+m)%m;
function inv(a,m){let p=m,q=md(a,m),v=0n,w=1n;while(q){const k=p/q;[p,q]=[q,p-k*q];[v,w]=[w,v-k*w];}if(p!==1n)throw Error("inverse");return md(v,m);}
function crt(rows){let z=0n,M=1n;for(const [x,m] of rows){z+=M*md((x-z)*inv(M,m),m);M*=m;}return z+M;}

const f=D=>Math.floor(D*(D+1)/6), raw=D=>Math.max(2*D,f(D)), cap1=s=>Math.min(s*(s+1)/2,raw(s+1));
function cutoff(n){let x=Math.floor((Math.sqrt(24*n+1)-1)/2);while(f(x)<n)x++;while(f(x-1)>=n)x--;return x;}
function primal(p){for(let d=2;d*d<=p;d++){primality++;if(p%d===0)return false;}return true;}
function totalCaps(P,A,L,slots){
 const M=mx(A), v=A.map(a=>P.map(p=>vp(BigInt(a),p))), need=v.reduce(plus,V(P.length)), G0=new Map();
 for(let i=0;i<A.length;i++){const q=BigInt(A[i]),start=Number(md(-L,q)),x=slots?slots[i]:start+A[i]*rng(1+Math.floor((M-1-start)/A[i]));if(x<0||x>=M||(L+BigInt(x))%q)throw Error("witness");if(!G0.has(x))G0.set(x,V(P.length));G0.set(x,plus(G0.get(x),v[i]));sourceCount++;}
 const G=[...G0.entries()], pa=G.map((_,i)=>i), first=V(P.length).map(()=>-1);
 function root(i){return i===pa[i]?i:(pa[i]=root(pa[i]));}
 G.forEach(([x,d],i)=>d.forEach((v,j)=>{if(!v)return;if(first[j]<0)first[j]=i;else pa[root(i)]=root(first[j]);}));
 const B=new Map();G.forEach((x,i)=>{const r=root(i);if(!B.has(r))B.set(r,[]);B.get(r).push(x);});
 groupCount+=G.length;compCount+=B.size;const h=Math.max(...[...B.values()].map(B=>B.length));if(h===1&&B.size>1)disjointMulti++;if(h>1)overlap++;
 const at=x=>P.map(p=>vp(L+BigInt(x),p)), all=new Set();let saving=0;
 for(const B0 of B.values()){
  const K=B0.map(x=>x[0]), d=B0.map(x=>x[1]).reduce(plus,V(P.length)), supplies=K.map(at).reduce(plus,V(P.length));
  let budget=S(cap(d,supplies)), prim=B0.reduce((z,[x,e])=>z+S(cap(e,at(x)))-1,0), ids=new Set(K), hits=0;
  for(let j=0;j<P.length;j++)if(d[j]>=3&&supplies[j]===1&&P[j]*P[j]<=BigInt(M)){
   const x=Number(md(-L,P[j]*P[j]));if(x>=M||K.includes(x))throw Error("bad promotion");
   ids.add(x);hits++;promotions++;
  }
  budget+=hits;
  let s=Math.max(prim,budget-B0.length);
  if(prim>budget-B0.length)ids=new Set(K);
  if(S(cap(d,[...ids].map(at).reduce(plus,V(P.length))))-ids.size<s)throw Error("coverage");
  if(S(d)/2>raw(s+B0.length)||s<B0.length)throw Error("component");
  if(B0.length===1&&S(d)/2>cap1(s))throw Error("single group");
  for(const x of ids){if(all.has(x))sharedSelections++;all.add(x);}saving+=s;
 }
 if(6*A.length>saving*saving+Math.max(24,3*h+2)*saving)throw Error("overlap bound");
 if(h===1&&A.length>=25&&f(saving+1)<A.length)throw Error("disjoint bound");
 let av=[...all].map(at).reduce(plus,V(P.length));
 for(let j=0;j<P.length;j++)for(let x=Number(md(-L,P[j]));av[j]<need[j]&&x<M;x+=Number(P[j])){
  fillScans++;if(!all.has(x)){all.add(x);av=plus(av,at(x));}}
 const a=A.reduce((n,v)=>n*BigInt(v),1n),c=[...all].reduce((n,v)=>n*(L+BigInt(v)),1n);
 if(c%a||all.size>2*A.length-saving)throw Error("literal cover");
 upperCases++;return {h,saving,cover:all.size};
}
const P=[2,3,5,7,11,13,17,19,23,29,31,37].map(BigInt), base=P.flatMap((q,i)=>P.slice(i).map(r=>Number(q*r)));
for(let r=0;r<1000;r++){
 const n=4+rng(70),a=[];while(a.length<n){const x=base[rng(base.length)];if(!a.includes(x))a.push(x);}
 totalCaps(P,a,BigInt(rng(1000000)+1),null);
}
const band0=Array.from({length:251},(_,i)=>5000+i).filter(primal),band1=Array.from({length:251},(_,i)=>5750+i).filter(primal);
const nvals=[25,26,27,29,30,31,34,35,36,50,61,74,91,100,122,137,150,180,200,225,251,300];
for(const n of nvals){
 const D=cutoff(n),k=Math.floor((D+2)/3),h=D-2*k,small=band0.slice(0,k),large=band1.slice(0,h);
 if(small.length!==k||large.length!==h||f(D)!==k*(k+1)/2+k*h)throw Error("integer optimum");
 const A=small.flatMap((q,i)=>small.slice(i).map(r=>q*r)).concat(large.map(q=>q*small[0]));
 for(let i=1;i<k&&A.length<n;i++)for(const r of large){if(A.length===n)break;A.push(small[i]*r);}
 if(A.length!==n||new Set(A).size!==n)throw Error("fill");
 const M=mx(A),left=Math.floor(M/2),right=M-left-1,P=small.concat(large).map(BigInt),rows=P.map((q,i)=>{
  if(i<k)return [q*q,q*q*q];const Q=q*q;
  for(let t=1n;t<q;t++){const d=Q-t*q;if(d>BigInt(right)&&Q-d>BigInt(left))return [t*q,Q];}
  throw Error("no large square gap");
 });
 const U=crt(rows),L=U-BigInt(left),seen=new Set();
 for(let i=0;i<P.length;i++){
  const p=P[i];if(vp(U,p)!==(i<k?2:1))throw Error("hub valuation");
  const pp=p*p,q=Number(md(-L,pp));if(i<k?q!==left||q+Number(pp)<M:q<M)throw Error("extra square");
  for(let j=Number(md(-L,p));j<M;j+=Number(p)){progressions++;if(j===left)continue;if(seen.has(j))throw Error("multiple distinct prime carrier");seen.add(j);}
 }
 const test=totalCaps(P,A,L,A.map(()=>left));if(test.h!==1||test.cover!==2*n-D+1)throw Error("exact lower");exactCases++;
}
for(let r=0;r<30;r++){
 const h=2+r%3,w=4+r%3,primes=band0.slice(0,h*w).map(BigInt),rows=primes.map((p,i)=>[p*p-BigInt(Math.floor(i/w)),p*p*p]),L=crt(rows),A=[],anchors=[];
 for(let t=0;t<h;t++){const Q=primes.slice(t*w,t*w+w);for(let j=0;j<w;j++)for(let k=j;k<w;k++){A.push(Number(Q[j]*Q[k]));anchors.push(t);}}
 const r0=totalCaps(primes,A,L,anchors);if(r0.h!==1)throw Error("disjoint CRT");
}

for(let r=0;r<24;r++){
 const P0=[11n,13n,17n,19n],P1=[23n,29n,31n,37n],P=P0.concat(P1),offset=11n;
 const L=crt(P0.map(q=>[q===offset?-offset:q,q*q]).concat(P1.map(q=>[q*q-offset,q*q*q]))),A=[],X=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){A.push(Number(P0[i]*P0[j]));X.push(0);}
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){A.push(Number(P1[i]*P1[j]));X.push(Number(offset));}
 if(totalCaps(P,A,L+BigInt(r)*P.reduce((a,p)=>a*p*p*p,1n),X).h!==1)throw Error("forced shared carrier");
}
if(sharedSelections<24)throw Error("shared carrier stress");
const part=[0];
for(let s=1;s<=3000;s++){let z=cap1(s);for(let i=1;i<s;i++){z=Math.max(z,part[s-i]+cap1(i));partitionPairs++;}part.push(z);if(s>=11&&z>f(s+1)||s<=10&&z>24)throw Error("partition arithmetic");partitionChecks++;}
console.log(JSON.stringify({sourceCount,groupCount,compCount,upperCases,exactCases,overlap,disjointMulti,progressions,promotions,fillScans,partitionChecks,partitionPairs,primality,sharedSelections,part:part.slice(0,15),ms:Date.now()-T}));
```
