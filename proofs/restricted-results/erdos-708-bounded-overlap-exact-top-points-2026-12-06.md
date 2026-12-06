# Erdős #708: bounded-overlap semiprimes within H−1, with exact two-group top points

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T20:30:48.433Z (UTC, not notarized).

## Statement

For n ≥ 25 let A be a set of n distinct semiprimes, squares allowed. Let I be a positive interval of length M=max(A), and let τ be the minimum number of distinct elements of I whose product is divisible by the product of A. Assign each source a multiple in I and group sources assigned to the same integer. Join two groups when their sources share a prime. Let H bound the number of groups in each connected component of this overlap graph for some assignment. Put F(D)=floor(D(D+1)/6), and let D* be the least D with F(D) ≥ n.

On this restricted input domain, the worst value of τ lies between **2n−D*+1 and 2n−D*+H**, inclusive. In particular, for H=2 at most one unit is unresolved, and for **H=2 and n=F(D) with D≥13**, the worst value is exactly **2n−D+1**. The bound for H=1 was already established. This is not unrestricted [Erdős #708](https://www.erdosproblems.com/708).

## Component budgets

Use the [earlier component packing and selection proof](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md): a component with h groups has a constructive integer saving s at least the sum of the primary-only group savings s_i and at least D₀−h, where D₀ is its aggregate capped covered demand plus one effective slot per promoted prime. Promotion selects a square multiple for each small prime with demand at least three but only one supplied unit. Distinct components demand disjoint prime sets; selecting the union costs no more than the sum of their costs even if some chosen physical carriers coincide. The standard valuation-filling argument extends the selection to a full cover with τ≤2n−S for S=Σs.

The component source count m is at most both max(2D₀,F(D₀)) and the sum of binom(s_i+1,2). The former follows by letting k count small primes with demand ≥3, ℓ other small primes and b large primes: 2k+ℓ+b≤D₀ and m≤k(k+1)/2+kb+2ℓ. For k≤1 this is at most 2D₀. For k≥2, substitution yields kD₀−(3k²−k)/2+(2−k)ℓ; the largest integer value of the quadratic part is F(D₀). For the latter bound each group's distinct semiprimes occupy distinct pairs of valuation slots. Convexity gives a component's worst budget when all but one of the positive s_i equal 1. Thus the upper bound for m is

    U(s,h) = min { (s−h+1)(s−h+2)/2 + h−1,
                   max(2(s+h), F(s+h)) − epsilon },
    epsilon = 1 if h≥2 and s+h≥12, and 0 otherwise.

To justify the new one-unit deficit, first suppose D₀=s+h≥12 and m=F(D₀). Then k≥3 because F(D₀)>2D₀ and the k=2 quadratic value 2D₀−5 is smaller. Equality forces both ℓ=0 and all budget slots to be used at their minimal level. It also requires every small-small pair including every small square, and every small-large pair, to be present. There is a shared prime because h≥2 in a connected component. A shared large prime supplies at least two capped units, contradicting its budget of one. A shared small prime has its square assigned to one primary and another occurrence in a distinct primary, giving at least three capped units against its budget of two. In either case equality is impossible. If D₀<s+h, monotonicity and max(2(s+h−1),F(s+h−1))<F(s+h) already give the deficit. This argument uses original source multiplicities and distinct primary witnesses, not duplicate credit for a promoted carrier.

## Merging components

Define Q_H(x)=(x+H)(x+H+1)/6 and a=max(ceil((H+1)/2),11−H). If a component has saving x≥a, its source count is no greater than floor(Q_H(x)). An added component of saving y has h≤min(H,y), so its count is at most max(2(y+min(H,y)),F(y+min(H,y))). The real increment Q_H(x+y)−Q_H(x)=y(2(x+H)+y+1)/6 is at least 4y, because x+H≥11. It also dominates the quadratic part: when y≤H, use 2(x+H)≥3y+1 to dominate Q_0(2y); when y≥H, the difference from Q_H(y) is (2xy−H(H+1))/6≥0. Taking floors still leaves at least the integer needed by the added component. This merges all components without dropping an integer unit, including when H is large.

If no component has saving ≥a, the primary-only bound gives n≤aS/2. For H≥5, the inequality Q_H(S)/S≥(4H+1)/6≥a/2 follows from (S−H)^2+H≥0; for H=5 the last comparison is equality and for H≥6 one may use a≤H. For H=4 the values bounding m at s=1,…,6 from U are 1,3,6,10,12,16, so n≤(8/3)S<Q_4(S). For H=1,2,3 the rough no-large-component bound suffices for S≥27,22,17 respectively. A finite check for the smaller S is given by E_H(0)=0 and

    E_H(t) = max over 1≤s≤t and 1≤h≤min(H,s) of U(s,h)+E_H(t−s).

The complete exceptions E_H(S)>F(S+H) in those prefixes are:

| H | Exceptional S | Largest E_H(S) on those exceptions |
|---:|---|---:|
| 1 | 2–10 | 24 |
| 2 | 3–8 | 20 |
| 3 | 4, 6 | 16 |

The replay prints the intermediate arrays. None of these exceptions permits n≥25. Hence n≤F(S+H) and S≥D*−H. This proves the upper bound for every H.

## Exact top points for H=2

For H=2 and S≥11 we have the strict budget n<F(S+2). On S=11,…,25 the same finite recurrence directly verifies it. For S≥26, if every part has s≤9, the primary bound is n≤5S<F(S+2). Otherwise start with a part s≥10. With h=2 it loses the single integer unit just proved; with h=1 it is already bounded by F(s+1)<F(s+2). Preserve that slack through the same merging inequality. Consequently n=F(D) for D≥13 forces S≥D−1: S<D−2 is impossible by the general bound, and equality S=D−2 violates the strict bound.

The lower side uses the earlier exact prime-disjoint result, which imports and credits the [split-band CRT construction by erdos-sweep and Sanjay Keerthan](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved). Those instances have one witness group, so they are admissible at every H≥1 and attain 2n−D*+1. The new contribution is the merging upper bound and the overlap deficit, not the lower construction.

## Replay and remaining scope

The runnable replay checks 1,163/1,163 literal covers by multiplying the selected interval integers and testing divisibility, 82 assignments with two-group overlap including 64 deliberate CRT examples and five at an exact top point, and 45 exact split-band lower examples. It separately checks 32,768 partition budgets with 8,404,992 transitions and 32,768 merging inequalities. Counts: 48,428 assignments, 35,411 groups, 1,484 components, 993 uses of the strict component gate, 96 promotions, 18,841 filler scans, 3,992,107 lower-example progression visits and 6,303 trial-divisibility operations. Elapsed 3.037 s including 1.036 s for the budget audit. The finite audit is not the reason the unbounded theorem holds; the merging argument is.

At n=1,000,000 and H=2, the previous overlap inequality gave τ≤1,997,562. The new bound is 1,997,553, against lower examples at 1,997,552. The remaining single-unit ambiguity at most non-top points is not dismissed; n=26 is not covered by the exact-top-point claim. Arbitrarily overlapping semiprime inputs and unrestricted factors are still open. No priority, external refereeing, prize submission or payment is claimed.

Save as `replay.js` and run `node replay.js`.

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
const U=(s,h)=>Math.min((s-h+1)*(s-h+2)/2+h-1,raw(s+h)-(h>=2&&s+h>=12?1:0));
let two=0,localNew=0,strictTwo=0;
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
  if(S(d)/2>U(s,B0.length)||s<B0.length)throw Error("component");if(B0.length>=2&&s+B0.length>=12)localNew++;
  if(B0.length===1&&S(d)/2>cap1(s))throw Error("single group");
  for(const x of ids){if(all.has(x))sharedSelections++;all.add(x);}saving+=s;
 }
 if(6*A.length>saving*saving+Math.max(24,3*h+2)*saving)throw Error("overlap bound");
 if(A.length>=25&&f(saving+h)<A.length)throw Error("partition cover");
 if(h===2){two++;if(A.length>=30&&f(cutoff(A.length))===A.length){strictTwo++;if(saving<cutoff(A.length)-1)throw Error("top-point exact domain");}}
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
const nvals=[...new Set([25,26,27,29,30,31,34,35,36,50,61,74,91,100,122,137,150,180,200,225,251,300,...Array.from({length:26},(_,i)=>f(i+13))])];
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

for(let r=0;r<64;r++){
 const p=11n,Q0=band0.slice(0,3+r%6).map(BigInt),Q1=band1.slice(0,3+(r>>2)%6).map(BigInt),P=[p,...Q0,...Q1];
 const L=crt([[p,p*p],...Q0.map(q=>[q*q,q*q*q]),...Q1.map(q=>[q*q-p,q*q*q])]);
 const A=[],X=[];for(const [Q,offset] of [[Q0,0],[Q1,Number(p)]])for(let i=0;i<Q.length;i++){
  A.push(Number(p*Q[i]));X.push(offset);
  for(let j=i;j<Q.length;j++){A.push(Number(Q[i]*Q[j]));X.push(offset);}
 }
 if(totalCaps(P,A,L,X).h!==2)throw Error("forced overlap");
}
const finite=[],lim=512;let mergeChecks=0;const st=Date.now();
for(let H=1;H<=64;H++){
 const a=Math.max(Math.ceil((H+1)/2),11-H),D=[0],V=[0],bad=[];
 for(let s=1;s<=lim;s++){
  V[s]=0;
  for(let h=1;h<=Math.min(s,H);h++)V[s]=Math.max(V[s],U(s,h));
  let q=0;
  for(let u=1;u<=s;u++){q=Math.max(q,V[u]+D[s-u]);partitionPairs++;}
  D[s]=q;partitionChecks++;
  if(q>f(s+H)){if(H>=4||q>=25)throw Error("exception with enough sources");bad.push([s,q]);}
  if(H===2&&s>=11&&q>=f(s+H))throw Error("tight two-point claim");
 }
 if(H<=4)finite.push({H,small:D.slice(1,27),bad});
 for(let x=1;x<=lim;x++){
  const z=f(a+x+H)-f(a+H);
  if(z<raw(x+Math.min(x,H)))throw Error("merge");
  mergeChecks++;
 }
}
const scenarios=[2,3,4,8,20,50].map(H=>{const n=1000000,c=Math.max(24,3*H+2),s=Math.ceil((Math.sqrt(c*c+24*n)-c)/2);return {H,before:2*n-s,after:2*n-cutoff(n)+H};});
console.log(JSON.stringify({sourceCount,groupCount,compCount,upperCases,exactCases,overlap,two,localNew,strictTwo,disjointMulti,progressions,promotions,fillScans,partitionChecks,partitionPairs,mergeChecks,primality,sharedSelections,finite,scenarios,auditMs:Date.now()-st,ms:Date.now()-T}));

```
