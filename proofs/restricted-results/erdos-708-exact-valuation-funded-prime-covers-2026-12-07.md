# Erdős #708: exact semiprime extremum with valuation-funded prime covers

Founding research direction: BUGZ. AI-assisted derivation and exact controls. Recorded 2026-12-07T07:01:59.684Z (UTC, not notarized).

## Theorem

Let \(A\) be a set of \(n\) distinct semiprimes (squares allowed), and \(I\) a positive interval of \(M=\max A\) consecutive integers. Let \(\tau\) be the minimum size of a subset of \(I\) whose product is divisible by \(\prod A\). An assignment chooses a multiple from \(I\) for each source; group sources by the assigned multiple and connect groups sharing a source prime. In each such connected component, assume either that it has at most two groups, or that there exists an anchor set \(L\) of demanded primes such that:

1. Every group has a source involving a prime of \(L\).
2. Every demanded nonanchor of demand at least three has \(c_p\ge2\), and the number \(J\) of distinct sources with both factors in \(L\) (including squares) is at most \(R=\sum_{q\in L}(c_q-r_q)\), where \(r_q\) counts groups having a source involving \(q\), and \(c_q\) is the capped primary supply plus the promotion unit defined below.

The same assignment must work for all components. Then for \(n\ge33\) the exact maximum of \(\tau\) on this domain is \(2n-D_*+1\), where \(D_*\) is the least \(D\) with \(F(D)=\lfloor D(D+1)/6\rfloor\ge n\). This is a restricted result for [Erdős #708](https://www.erdosproblems.com/708), not unrestricted asymptotic resolution.

For example, it suffices that there are no distinct-prime sources with both factors anchors, regardless of anchor squares: any assigned \(q^2\) contributes at least one extra unit to \(c_q-r_q\). In particular, when all its primes are small and the prime graph of the nonsquare sources is bipartite, if every group has a nonsquare source, either color class works. The condition includes arbitrary numbers of groups with **no prime larger than \(\sqrt M\)**. It strictly includes the [earlier large-prime cover](https://github.com/onethewar/sluts/blob/c8c683360d72eb75e246966f25985d01d345277f/proofs/restricted-results/erdos-708-exact-large-prime-covered-groups-2026-12-07.md): choose all its large primes as anchors; then \(J=0\). It also permits cross-anchor products when extra primary valuation pays for them.

## Local proof

In one component with \(h\) groups, cap the total primary supply at each prime by its demand. Promote primes with \(p^2\le M\), demand at least three and capped supply exactly one; adding a multiple of \(p^2\) contributes one effective extra unit at cost at most one, so \(c_p\) denotes capped supply plus this one if promoted. Let \(D_0=\sum c_p\). The [previous selection lemma](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md) gives a saving \(s\ge h\) with \(D_0\le s+h\), by comparing the primary individual-group and aggregate-with-promotions strategies. The remaining valuation units can be filled at one witness per unit. Distinct components use disjoint sets of demanded primes, so taking the union of their witness sets costs at most \(2n-\sum s\).

Let \(k\) count nonanchors of demand at least three, \(\ell\) all other demanded nonanchors, and \(b=|L|\). By condition 2, these high-demand nonanchors all have \(c_p\ge2\). For small primes this follows from promotion even when primary supply is one. Genuinely large nonanchors without that extra effective unit are disallowed by the condition, not promoted.

For each \(p\) let \(I_p\) be the groups in which it occurs. The square flag \(\epsilon_p\) equals one if \(p^2\in A\). This yields \(c_p\ge r_p+\epsilon_p\). Put \(W=2k+\ell+b\), \(E=\sum_{q\in L}(r_q-1)\), and \(U=\sum_{p\notin L,\ d_p\ge3}(c_p-2)\), where \(d_p\) is demand. These are disjoint debits, so \(W+E+U+R\le D_0\). Denote by \(g\) the size of \(\bigcup_{q\in L}I_q\); the theorem requires \(g=h\), but the calculation also covers partial covers.

Fix one high-demand nonanchor \(p\). At least \(g-r_p\) covered groups are outside \(I_p\). An anchor that meets \(I_p\) accounts for at most \(r_q-1\) such groups. A disjoint anchor accounts for \(r_q\) and cannot form a source with \(p\). Counting the union by a sum therefore forces at least \(g-r_p-E\) absent anchor pairs. An absent square gives another \(1-\epsilon_p\); together these are at least \(g+1-c_p-E\) missing sources. Different high-demand nonanchors count disjoint missing sources in this step.

Start with the ceiling \(\binom{k+1}{2}+kb+2\ell+J\): sources among high nonanchors, mixed high-to-anchor pairs, at most two incidences for each low nonanchor, and internal anchor sources. Subtract the missing sources. For \(k\ge1\) the result simplifies to
\[
m\le k(D_0-g+1)-(3k^2-k)/2-(k-2)\ell+J-kR.
\]
Indeed the positive terms \(kE+U\) are bounded by \(k(D_0-W-R)\). For \(k\ge2\), under \(J\le R\), the last term and the low-prime correction are nonpositive, and maximizing the integer quadratic gives \(m\le F(s+h-g+1)\). For \(k=1\) the bound is \(D_0-g+\ell+J-R\le2(s+h-g)\), since \(D_0\ge \ell+\sum_{q\in L}r_q\ge\ell+g\). For \(k=0\) use \(m\le2\ell+J\) and \(D_0\ge\ell+g+R\). In particular, the local bound is \(\max(2s,F(s+1))\) for a full cover.

## Exact global envelope

For \(h\le2\), use the [earlier two-group bound](https://github.com/onethewar/sluts/blob/409957c136d054859d53471890f36a171adee011/proofs/restricted-results/erdos-708-exact-two-group-overlap-2026-12-06.md). For the new components \(h\ge3\), the preceding bound is \(F(s+1)\) when \(s\ge9\). Below 9 combine it with the earlier primary-only ceiling \((s-h+1)(s-h+2)/2+h-1\). This produces the same common component envelope: \(F(s+1)\) at \(s\ge12\), and ceilings \(1,3,6,10,12,16,18,20,22,25,29\) at \(s=1,\ldots,11\). The [previous merging argument](https://github.com/onethewar/sluts/blob/c8c683360d72eb75e246966f25985d01d345277f/proofs/restricted-results/erdos-708-exact-large-prime-covered-groups-2026-12-07.md#global-maximum) then gives \(n\le F(\sum s+1)\) for \(n\ge33\), yielding the claimed upper bound. The matching one-group family comes from the [split-band CRT lower construction of erdos-sweep and Sanjay Keerthan](https://isitsolved.com/journal/2612.00762/erdos-708-lower-bound-g-n-2n-sqrt-6n-1-2-with-exactly-solved) with the [earlier exact parameterization](https://github.com/onethewar/sluts/blob/8ffcc985c41312a5a7648a32928ef5a67cba8718/proofs/restricted-results/erdos-708-exact-prime-disjoint-semiprimes-2026-12-06.md). Our increment concerns the upper-bound domain, not priority for the lower bound.

## Controls, cost and residual

85,995 abstract three-prime assignment/anchor/valuation records; 57,363 satisfy the budget, 30,093 cover all groups, and 75,684 local omission inequalities checked in all qualifying records including the literal suite. Separately, 456/456 literal CRT covers, all with every source's multiple forced by the interval and no large prime, so genuinely outside the previous domain. 152 include a cross-anchor source plus a square funded by two surplus units; 296 have \(n\ge33\) and pass the exact global ceiling. 20,064 assigned sources, 9,804 groups, 862,023 valuation calls, 10,083 fill scans, 19,887 selected witnesses. Final suite 1546 ms, not a speedup comparison. No outside referee, submission, or claimed prize. Remaining: components with no suitable anchor set and genuinely general source factorizations.

Dependency-free JavaScript replay:

```js
function replayAnchors(){
const T=Date.now(),F=n=>Math.floor(n*(n+1)/6),S=a=>a.reduce((s,x)=>s+x,0);
const out={abstract:0,qualify:0,qualifyAll:0,local:0,loops:0,cross:0,literal:0,externalScope:0,allSmall:0,withAnchorPair:0,eligible33:0,sources:0,groups:0,valuationCalls:0,fills:0,selected:0};
function core(edges,ps,X,D0,rg,L,sz){
 let n=edges.length,h=X.length,g=rg.filter(row=>row.some((v,i)=>v&&L[i])).length,J=edges.filter(([i,j])=>L[i]&&L[j]).length;
 let R=0,W=0,E=0,A=0,k=0,l=0,b=0,tot=S(D0);
 const demand=ps.map((_,i)=>S(rg.map(row=>row[i]))),r=ps.map((_,i)=>rg.filter(row=>row[i]).length);
 for(let i=0;i<ps.length;i++)if(r[i]){if(L[i]){b++;E+=r[i]-1;R+=D0[i]-r[i]}else if(demand[i]>=3){k++;A+=D0[i]-2}else l++}
 W=2*k+l+b;if(W+E+R+A>tot)throw Error("budget");
 if(J>R)return false;
 out.qualify++;out.qualifyAll+=+(g===h);
 const lp=ps.map((_,i)=>i).filter(i=>L[i]&&r[i]), mask=edges.reduce((s,[i,j])=>s|(1n<<BigInt(ps.length*i+j)),0n);
 for(let i=0;i<ps.length;i++)if(!L[i]&&demand[i]>=3){
  let miss=Number(!(mask&(1n<<BigInt(ps.length*i+i))));
  for(const j of lp)miss+=Number(!(mask&(1n<<BigInt(ps.length*Math.min(i,j)+Math.max(i,j)))));
  if(miss<g+1-D0[i]-E)throw Error("miss");
  out.local++;
 }
 const s0=sz??(n?S(rg.map(row=>row.filter(Boolean).length-1)):0),s=Math.max(s0,tot-h);
 if(n>Math.max(2*(s+h-g),F(s+h-g+1)))throw Error("local theorem");
 out.loops+=edges.filter(([i,j])=>i===j&&L[i]).length;out.cross+=edges.filter(([i,j])=>i!==j&&L[i]&&L[j]).length;
 return {g,J,R,s};
}
for(let code=1;code<4096;code++){
 const el=[],p=[0,1,2],X=[],z=Array.from({length:3},()=>Array(3).fill(0));let q=code;
 for(let i=0;i<3;i++)for(let j=i;j<3;j++){let u=(q%4)-1;q=Math.floor(q/4);if(u>=0){z[u][i]++;z[u][j]++;el.push([i,j,u]);}}
 const rg=z.filter(r=>r.some(Boolean)); for(let i=0;i<rg.length;i++)X.push(i);
 for(let mask=1;mask<8;mask++)for(let e=0;e<3;e++){
  const v=p.map(i=>rg.filter(r=>r[i]).length),dm=p.map(i=>S(rg.map(r=>r[i])));
  const c=p.map(i=>Math.min(dm[i],Math.max(dm[i]>=3?2:0,v[i]+Number(el.some(([a,b])=>a===i&&b===i)))+(i===e?1:0)));
  core(el,p,X,c,rg,p.map(i=>(mask>>i)&1));out.abstract++;
 }
}
const isPrime=x=>{for(let i=2;i*i<=x;i++)if(x%i===0)return false;return x>1},Ps=Array.from({length:800},(_,i)=>5000+i).filter(isPrime).map(BigInt);
const mod=(a,n)=>(a%n+n)%n,inv=(a,n)=>{let x=mod(a,n),y=n,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x%y];[u,v]=[v,u-q*v];}if(x!==1n)throw Error("CRT");return mod(u,n)};
const crt=a=>{let x=0n,m=1n;for(let [r,n] of a){x+=m*mod((r-x)*inv(m,n),n);m*=n;}return x||m};
for(let h=3;h<=40;h++)for(let t=0;t<12;t++){
 const mode=t%3,ps=Ps.slice(t,t+h+2),q=ps[0],p=ps[1],ep=[],A=[],groups=Array.from({length:h},()=>ps.map(()=>0));
 function add(i,j,k){let a=Math.min(i,j),b=Math.max(i,j);ep.push([a,b,k]);A.push(ps[a]*ps[b]);groups[k][a]++;groups[k][b]++;}
 for(let i=0;i<h;i++){add(i+2,i+2,i);add(0,i+2,i);}
 if(mode>=1)add(0,0,0);
 if(mode===2)add(0,1,0);
 const M=A.reduce((s,x)=>x>s?x:s,0n),X=Array.from({length:h},(_,i)=>M/2n+BigInt(i)*q);
 const L=crt([[q**BigInt(mode+1)-X[0],q**BigInt(mode+2)],...(mode===2?[[p-X[0],p*p]]:[]),...ps.slice(2).map((p,i)=>[p*p-X[i],p*p*p])]);
 const vp=(v,p)=>{out.valuationCalls++;let n=0;while(v%p===0n){n++;v/=p}return n};
 if(ps.some(p=>p*p>M)||new Set(A).size!==A.length)throw Error("literal all small");
 for(let i=0;i<A.length;i++){let x=X[ep[i][2]];if((L+x)%A[i]||x>=M||x>=A[i]||x+A[i]<M)throw Error("forced");}
 const vals=X.map(x=>ps.map(p=>vp(L+x,p))),dm=ps.map((_,i)=>S(groups.map(r=>r[i]))),c=ps.map((p,i)=>Math.min(dm[i],S(vals.map(r=>r[i])))),P=[];
 for(let i=0;i<ps.length;i++)if(dm[i]>=3&&c[i]===1){c[i]++;P.push(i)}
 const s0=S(groups.map((row,k)=>S(row.map((v,j)=>Math.min(v,vals[k][j])))-1));
 const res=core(ep,ps,X,c,groups,ps.map((_,i)=>i===0||(mode===2&&i===1)),s0);
 if(!res||res.g!==h||res.J!==mode||res.R<mode)throw Error("literal cover");
 const chosen=new Set(X);
 if(S(c)-h>s0)for(const i of P){const x=mod(-L,ps[i]*ps[i]);if(x>=M||chosen.has(x))throw Error("promotion");chosen.add(x);}
 const vv=ps.map(()=>0),feed=x=>ps.forEach((p,i)=>vv[i]+=vp(L+x,p));chosen.forEach(feed);
 for(let i=0;i<ps.length;i++)for(let x=mod(-L,ps[i]);vv[i]<dm[i]&&x<M;x+=ps[i]){out.fills++;if(!chosen.has(x)){chosen.add(x);feed(x);}}
 if([...chosen].reduce((s,x)=>s*(L+x),1n)%A.reduce((s,x)=>s*x,1n)||chosen.size>2*A.length-res.s)throw Error("exact literal");
 if(A.length>=33){let z=1;while(F(z)<A.length)z++;if(chosen.size>2*A.length-z+1)throw Error("global");out.eligible33++;}
 out.literal++;out.externalScope++;out.allSmall++;out.withAnchorPair+=+(mode===2);out.sources+=A.length;out.groups+=h;out.selected+=chosen.size;
}
out.ms=Date.now()-T;return out
}
console.log(replayAnchors());
```
