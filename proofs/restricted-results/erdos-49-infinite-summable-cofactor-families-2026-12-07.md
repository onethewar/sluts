# Erdős #49: infinitely many variable cofactors under a reciprocal-sum budget

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-07T00:30:08.918Z UTC (not notarized).

## Statement

Fix 0<δ<5/12 and any set K of integers k≥2 with σ=Σ_(k∈K) 1/k<1. Let U contain every prime, any selection of prime squares, and any selection of composite numbers c=kq with k∈K, q prime and k≤c^δ; no other integers are admitted. Let F_U(N) be the maximum length of a subsequence of U∩[2,N] increasing strictly in both integer value and Euler totient. Let B_U(N) count the admitted prime squares p²≤N with no prime in (p²−p,p²).

There is an integer-square cutoff M such that for all N≥M,

    F_U(N)−π(N) = F_U(M)−π(M) + B_U(N)−B_U(M).

In particular infinitely many allowed cofactors produce no new late excess. This is a restricted eventual result for the strict version of [Erdős #49](https://www.erdosproblems.com/49), not the unrestricted conjecture or a computation of M.

Example: take K={2,3}∪{2^j:j≥4}. Here σ=23/24. This admits infinitely many cofactor types, including proper composite cofactors, along the same allowed family. It is not representable as finitely many fixed-cofactor families plus finitely many O(x^β), β<1, families: pick a k in K outside the fixed list. For large primes q, the slice kq satisfies k≤(kq)^δ; it cannot lie in a different fixed-cofactor family because a sufficiently large prime factor q determines the cofactor. That slice alone has order x/log x elements through x. This explains the extension beyond the [previous sparse/cofactor square result](https://github.com/onethewar/sluts/blob/268d393611e7e40bbde9f037a9ebf423d26905a3/proofs/restricted-results/erdos-49-prime-squares-exact-excess-2026-12-06.md).

## Union of conflicting primes

For a composite c put J(c)={p prime: φ(c)<p<c}. In any strict chain of composites the compatible primes are exactly the primes outside the union of its J(c). This is because a preceding prime contributes p−1, and every prime after c is automatically compatible. Maximize the excess by choosing a composite chain; its contribution is its length minus the size of that union. Decompose by overlap of the J(c), keeping each empty J(c) as a singleton. In a nonempty connected component, take a,b the least and greatest composite. Along the strict chain both endpoints increase, and connectivity in prime indices makes its union exactly the primes in (φ(a),b). Write H=b−φ(a).

## Long windows for the variable cofactors

If such a component contains a cofactor term c, choose any θ with 7/12<θ<1−δ. If c≤b/2 then H≥b/2. Otherwise φ(a)≤φ(c) and c−φ(c)≥c/k≥c^(1−δ): some prime dividing k is at most k, and that prime alone gives the first inequality. Therefore H≥b^θ once b is large. For a cofactor term on its own, the same estimate with a=b=c shows that its J(c) cannot be empty for sufficiently large c.

The [short-interval prime number theorem](https://doi.org/10.4153/CJM-1982-095-9) gives

    # primes in (b−H,b) = (1+o(1))H/log b

uniformly for b^θ≤H≤b. To see the relevant uniformity from the fixed-exponent version, choose θ0 strictly between 7/12 and θ. Partition the interval into blocks of length t^θ0 at their left endpoints t, ignoring a final incomplete block of length O(b^θ0). For H≤b/2, all these t are comparable to b. For H>b/2, one may remove the segment below b/(log b)^2 using the trivial integer count, o(H/log b); on the retained part log t∼log b uniformly. The small final block is likewise o(H/log b) by θ0<θ. The fixed-exponent prime asymptotic is uniform over the retained left endpoints as the smallest such endpoint grows. Open endpoints change counts by at most two.

## Finite head, uniformly small reciprocal tail

Every admitted cofactor term kq within this component has q∈(φ(a)/k,b/k] and k≤b^δ. Use a fixed cofactor truncation R. For each k≤R, the preceding prime asymptotic after scaling the endpoint and the width by k gives at most (1+o(1))H/(k log b) terms, uniformly across these intervals. The o(1) may depend on R; take the large-b limit with R fixed first.

For R<k≤b^δ use the [Montgomery–Vaughan Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708) for ordinary primes in an interval of length H/k. Since H/k≥b^(θ−δ), this gives a constant C_(θ,δ), independent of k and b, times H/(k log b). Endpoints can be covered by enlarging the interval by at most two before applying the inequality. Thus uniformly,

    limsup of (# cofactor terms)/(H/log b)
      ≤ Σ_(k∈K,k≤R) 1/k + C_(θ,δ) Σ_(k∈K,k>R) 1/k.

Send R to infinity and obtain the exact upper coefficient σ, rather than applying the sieve constant to the entire cofactor population. The prime-square additions are at most √b=o(H/log b). Since σ<1, the component contains fewer composites than conflicting primes for all sufficiently large b. No estimate of the density of selected q within a cofactor has been assumed.

Distinct prime-square windows are disjoint and their totients strictly increase, so pure-square components have positive contribution precisely when their single window is empty. Take a square M=t² beyond every endpoint of a positive cofactor component and every sufficiently early exception. Any maximizing chain can discard its nonpositive components; its components up to M contribute at most F_U(M)−π(M), and its later positive ones are just the bad squares. Conversely add the bad squares beyond M to a chain attaining F_U(M): the first new totient is at least (t+1)t>M, the new totients increase, and the new square windows are empty. Both inequalities give the exact identity.

The prime-density tools and the conflict-union formula are prior ingredients. The advancement is the reciprocal-tail criterion for an infinite family not handled by the old fixed-list and power-sparsity ranges. At σ≥1 the proof does not supply strict slack; at δ≥5/12 the stated interval input no longer suffices. No claim is made about sharpness of either restriction.

## Verification and cost
Three distinct explicit infinite cofactor universes were checked, each admitting all prime squares. They were {2,3} plus powers of 2 from the fourth power, δ=2/5; {3,4,5} plus powers of 3 from the third power, δ=1/3; and {2,5} plus powers of 5 from the second power, δ=2/5. The respective reciprocal sums are 23/24, 151/180, and 3/4. Through 4,000,000 all three showed zero excess at every prefix (π=283,146 at the endpoint), with respectively 295,604, 262,594 and 230,742 admitted cofactor terms, plus 303 square rows per family. This finite check does not establish a theorem cutoff or eliminate late bad square windows.

Replay checked 11,999,997 admission decisions by largest-prime classification versus a separate product enumerator; 1,639,287 matched strict-LIS updates by Fenwick and patience sorting; and 4,096 independent trial-division totient checks. It also cross-checked the conflict formula in 192 synthetic masked-prime universes, including 167 positive-excess controls and 17,046 exact chain/component checks. Counters: 3,716,853 sieve composite writes, 18,603,005 Fenwick reads, 12,301,987 Fenwick writes, 26,920,364 patience binary-search comparisons, 1,345,438 trial divisions. Peak simultaneously live typed-array design for the three sieve arrays, square/product masks and one Fenwick tree is 18(N+1) bytes, excluding JS objects and any garbage collector retention. Measured run 8085 ms. No paid use, independent external reproduction, prize submission, or payout.

Save the following as `replay.js` and run `node replay.js`.

```js
const T=Date.now(),N=4000000,L=N+1,least=new Uint32Array(L),largest=new Uint32Array(L),phi=new Uint32Array(L),J=[],sq=new Uint8Array(L),product=new Uint8Array(L);
let sieveWrites=0,enumHits=0,newPrime=0;
phi[1]=1;largest[1]=1;
for(let n=2;n<=N;n++){
 if(!least[n]){least[n]=largest[n]=n;phi[n]=n-1;J.push(n);newPrime++;}
 for(const p of J){const x=p*n;if(x>N)break;least[x]=p;largest[x]=largest[n];phi[x]=phi[n]*(p===least[n]?p:p-1);sieveWrites++;if(p===least[n])break;}
}
for(const p of J){if(p*p>N)break;sq[p*p]=1;}
function powers(b,i){const a=[];for(let x=b**i;x<=512;x*=b)a.push(x);return a;}
const K=[[2,3,...powers(2,4)],[3,4,5,...powers(3,3)],[2,5,...powers(5,2)]],S=K.map(x=>new Set(x)),den=[5,3,5],num=[2,1,2];
const allowed=(k,n,w)=>k**den[w]<=n**num[w];
for(let w=0;w<3;w++)for(const k of K[w])for(const p of J){
 const n=k*p;if(n>N)break;if(!allowed(k,n,w))continue;
 if(product[n]&(1<<w))throw Error("two large prime factors");
 product[n]|=1<<w;enumHits++;
}
let reads=0,writes=0,bins=0,phiChecks=0,divisions=0,cmp=0,updates=0,ordinary=0;
function tr(n){let v=n,ans=n;for(let d=2;d*d<=v;d++){divisions++;if(v%d===0){ans-=ans/d;do{v/=d;}while(v%d===0);}}if(v!==1)ans-=ans/v;return ans;}
for(let j=0;j<4096;j++){
 const n=2+(Math.imul(j+114,2654435761)>>>0)%(N-1);
 if(phi[n]!==tr(n))throw Error("phi trial division");phiChecks++;
}
const out=[];
for(let w=0;w<3;w++){
 const bit=new Uint32Array(L),piles=[];let mp=0,peak=0,peakAt=0,pr=0,rows=0,composite=0,squares=0,distinct=new Set(),lastComposite=0;
 function fen(y){let x=0;for(let i=y-1;i;i-=i&-i){x=Math.max(x,bit[i]);reads++;}x++;
  for(let i=y;i<=N;i+=i&-i){writes++;if(bit[i]>=x)break;bit[i]=x;}return x;}
 for(let n=2;n<=N;n++){
  const k=n/largest[n],prime=least[n]===n,C=k!==1&&S[w].has(k)&&allowed(k,n,w),P=Boolean(product[n]&(1<<w));
  if(C!==P)throw Error("admission replay");cmp++;
  if(!prime&&!sq[n]&&!P)continue;
  rows++;updates++;if(prime)pr++;if(sq[n])squares++;if(P){composite++;lastComposite=n;distinct.add(k);}
  const y=phi[n], v=fen(y);
  let a=0,b=piles.length;while(a<b){bins++;const mid=(a+b)>>1;if(piles[mid]<y)a=mid+1;else b=mid;}
  piles[a]=y;mp=Math.max(mp,v);
  if(piles.length!==mp)throw Error("LIS engines differ");
  const excess=mp-pr;if(excess>peak){peak=excess;peakAt=n;}ordinary++;
 }
 out.push({k:K[w],num:num[w],den:den[w],prime:pr,multiplierComposites:composite,primeSquares:squares,rows,excess:mp-pr,peak,peakAt,distinct:[...distinct].sort((a,b)=>a-b),lastComposite});
}
let seed=46214,masked=0,maskChecks=0,chainChecks=0,componentChecks=0,maskedPositive=0;
const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);};
for(let i=0;i<192;i++){
 const n=36+rng(27),pp=J.filter(p=>p<=n&&rng(3)===0),cc=[];
 for(let x=4;x<=n;x++)if(least[x]!==x&&rng(5)===0&&cc.length<12)cc.push(x);
 const U=pp.concat(cc).sort((x,y)=>x-y),best=[];
 for(let j=0;j<U.length;j++){best[j]=1;for(let k=0;k<j;k++)if(phi[U[k]]<phi[U[j]])best[j]=Math.max(best[j],best[k]+1);maskChecks++;}
 const exact=Math.max(0,...best)-pp.length;let mx=0;
 for(let b=0;b<1<<cc.length;b++){
  const ch=cc.filter((_,j)=>b>>j&1);if(ch.some((x,j)=>j&&phi[ch[j-1]]>=phi[x]))continue;chainChecks++;
  const Jc=ch.map(c=>pp.filter(p=>p>phi[c]&&p<c));
  const all=new Set(Jc.flat());
  let s=0,curr=[],last=-1;
  // Ordered nonempty intervals in prime indices: endpoints monotone in a strict chain.
  for(let j=0;j<Jc.length;j++){
   const a=Jc[j];
   if(!a.length){s++;continue;}
   if(curr.length&&a[0]>last){s-=curr.length;curr=[];}
   if(!curr.length)curr=a.slice();else curr.push(...a.filter(z=>z>last));
   last=a.at(-1);
  }
  s-=curr.length;componentChecks++;
  if(s!==-all.size+Jc.filter(x=>!x.length).length)throw Error("component union");
  mx=Math.max(mx,ch.length-all.size);
 }
 if(exact!==mx)throw Error("conflict formula");masked++;if(mx>0)maskedPositive++;
}
const result={N,out,cmp,updates,reads,writes,bins,sieveWrites,newPrime,enumHits,phiChecks,divisions,masked,maskChecks,chainChecks,componentChecks,maskedPositive,ms:Date.now()-T};
console.log(JSON.stringify(result));
```
