# A1: Query-union KL moments and exact raw-mask/auxiliary split

UTC run identifier 2026-12-14 13:01:36. P versus NP OPEN. Scoped finite theorem, conditional source transfer. No literature-priority claim.

## 1. Intake and target
Read current AGENTS.md, targeted unconditional registry through U2516 (including U2184/U2260/U2268/U2271/U2275/U2276/U2412/U2487/U2502/U2515), original proofs of those entries (targeted sections), unified directive, pnp U1063 charged-resource note and the complete 467-line shared PIAC library note. Not archive-wide recertification. U2502's global entropy and correlation floors and U2515's raw-only DAG floor do NOT necessarily limit a moment method that measures divergence only on actually observed seed unions. Replace global divergence by exact transcript divergence without changing the verifier. For the literal GOS law, bound the raw-mask contribution even on arbitrarily large seed unions; isolate the still-unacquired auxiliary contribution.

Originals: [U2184](https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3), [U2260](https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265), [U2268](https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c), [U2271](https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd), [U2275](https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c), [U2276](https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba), [U2412](https://github.com/j15marti/pvsnp/commit/dfcf535340364ad2e6ce02d9426138394fb4dca3), [U2487](https://github.com/j15marti/pvsnp/commit/8ba10bf9288e81efe6ac0a9d04e6098be6dc6f97), [U2498](https://github.com/j15marti/pvsnp/commit/7d339e3081142dbe5d8500c1b4d79265c94f06d3), [U2502](https://github.com/j15marti/pvsnp/commit/86042fcfe4485549636c67a6f7152516d86731b5), [U2515](https://github.com/j15marti/pvsnp/commit/77c8fb1810c8365740502f9b7afdb3f80e274b8e), [pnp U1063](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex).
Primary literature checked: Gur–O'Connor–Spooner, [A Zero-Knowledge PCP Theorem](https://arxiv.org/html/2411.07972v1), Definitions 2.9–2.12 and Theorem 7.1(ii); PPT and black-box simulator convention checked in HTML. Stockmeyer, [On Approximation Algorithms for #P](https://doi.org/10.1137/0214060), primary abstract (constant factor Delta3^P); Alon–Babai–Itai, [A Fast and Simple Randomized Parallel Algorithm for the Maximal Independent Set Problem](https://doi.org/10.1016/0196-6774(86)90019-2), primary abstract, limited-independence method. Classical KL data processing and moment methods, especially U2498/U2515, credited. No exact #SAT or cryptographic hardness.

## 2. Transcript-local KL moment theorem (unconditional finite statement)
Let W be any finite static Boolean proof verifier with at most h>=1 actual reads per seed, adaptive allowed. Let X~mu be any law supported on perfect static proofs. Let A be one fixed list of proof coordinates, U=X_A. For each genuine a draw Y from the exact conditionally independent law with pinned anchor a and independent other bits having probabilities p_j(b|a)=Pr_mu[X_j=b|U=a]. Give off-support anchor values an arbitrary total default.

For a t-tuple S of independent original seeds, run W on the SAME proof for all t runs. Let T_S be the resulting complete ordered query/answer transcript (including actual addresses, halts and acceptance); repeated queries use the same bit. Define
  J_t = E_(a,S) D_2( Law_mu(T_S|U=a) || Law_Y(T_S|a) ),
where D_2 is base-two KL divergence. This is a mathematical cost statistic, not a free oracle or a task of enumerating transcripts.

Suppose one deterministic finite-coin decoder D(a,j,r) samples bits with probabilities at least tau*p_j(b|a) for both signs on every genuine a, 0<tau<=1. Then there exists ONE a in genuine support and ONE fixed polynomial hash seed defining a static ordinary Boolean proof B with
  score_W(B) >= tau^h * 2^(-J_t/t).                 (1)
Use k=min(2^L,h*t)-wise independent random symbols, L actual address width. With s decoder coin bits and ell=max(1,L,s), a degree <k polynomial over GF(2^ell) and s selected output bits per address suffice; field representation, k complete coefficients and anchor data paid. B is deterministic once fixed.

Proof: fix a,S. Under mu, every completed transcript is all-accepting. In Y, every transcript in the mu support has positive probability because each of its distinct queried bits has positive conditional marginal. Data processing to the all-accepting event gives Q_Y(all pass|a,S)>=2^(-D_2(P||Q)). More explicitly KL >=log2(1/Q_Y(E)). Average over (a,S), Jensen gives E_Y score(Y)^t>=2^(-J_t), since the independent seeds use the SAME static Y. Replacing independent marginal coins by independent approximate decoder symbols multiplies probability of each completed accepting transcript by at least tau^(ht): every distinct nonanchor address appears once in the path-probability product; adaptive addresses are fixed by earlier answers, and different completed paths are disjoint. The k-wise independent symbols then preserve all these path probabilities exactly, including repeated reads, because the event describing a completed path fixes only the symbols at <=k distinct addresses (if the full address space is smaller, all symbols are independent). Averaging over the anchor and polynomial seed gives (1). No anchor probability division in the statistical proof. QED.

Exact adaptive chain rule: at the first reveal of each distinct nonanchor address j, let F be the preceding transcript and seed tuple plus a. Its contribution to J_t is E D_2(Law(X_j|F)||Bernoulli(p_j(1|a))); revisits and anchors contribute zero. This follows by factoring probabilities along the deterministic decision tree; address choices are not random beyond prior replies. Thus selection bias in adaptive paths is paid rather than substituting a nonadaptive entropy formula.

For nonadaptive W the distinct union I(S) is determined by S alone, so
  J_t = E_S [ sum_(j in I(S)) H(X_j|U) - H(X_I(S)|U) ].     (2)
For either case J_t<=D_2(mu||nu)=sum_j H(X_j|U)-H(X|U) by data processing, where nu first draws U from its true law and then independent marginals. This strictly improves the global-deficit sufficient bound of U2498 when only a small portion of the dependence is jointly observed. It is not an assumption that local marginals alone guarantee a small J_t.

## 3. Literal GOS mask/auxiliary split (unconditional finite statement on that law)
Use the fixed-witness literal GOS honest law of U2502 (systematic raw grid retained under the binary alphabet reduction and composition). Take NO anchors for simplicity. Raw grid G consists of N*ell0 independent K-bit parity groups (K>=2), each uniform subject to its fixed XOR. All other coordinates, including off-grid evaluations and appended inner/sumcheck proof bits, are auxiliary.

For every seed union I of the actual NONADAPTIVE W, write R=I intersect raw grid and F=I minus raw grid. Define C(R)=number of entire K-bit parity groups contained in R. For each proper restriction of a group, entropy equals its cardinality; for a complete group, entropy equals K-1. Each single raw bit is fair. Independence across groups gives exactly
  sum_(j in R) H(X_j)-H(X_R)=C(R).
Hence the full (2) has the exact decomposition
  J_t = E_S C(R) + J_aux,t,
  J_aux,t = E_S [sum_(j in F) H(X_j) - H(X_F|X_R)] >=0.       (3)
The latter includes both internal auxiliary total correlation and raw/auxiliary mutual information. It is not limited to inner proof bits. Importantly, the number of complete groups in any actual t-seed union is at most |R|/K<=ht/K, so
  J_t/t <= h/K + J_aux,t/t.                                 (4)
Even when global raw correlation is enormous (U2502, U2515), it contributes at most h/K to the per-seed local moment cost. This does not require sparse neighborhoods, random address dispersion, a compressed full mask, or N small. No claim of raw-grid-only verification: the auxiliary term is mandatory, and dropping it would invalidate source transfer. No extension of the old GOS simulator to t*h queries is required: only single-coordinate simulation is used by the decoder, while (3) is a mathematical sufficient property of the law, not an efficiently evaluated statistic.

For tau^h>=0.99, the sufficient acquisition condition
  J_aux,t/t <= log2(3*0.99/2) - h/K
implies score>=2/3 whenever the right side is nonnegative. The first constant is about 0.57096 bits/seed. In the actual GOS family choose its fixed query cap as in U2487; K chosen to exceed the corresponding outer masking query budget grows at least with that prescribed cap if that parameter choice is used. Thus h/K can be o(1) for constant h, without varying W after fixing it. Otherwise retain the exact h/K term. The remaining auxiliary bound has NOT been acquired.

## 4. Paid decoder and physical proof cost
Under the exact bounded fair-bit batch-simulation contract of U2487, simulate one malicious deterministic query-list reader (anchor plus j, list supplied as data via the black-box interface) on binary source m. Fix its finite polynomial time/coin cap. For each sign b make the actual event circuit accepting precisely simulator coins giving (a,b). The complete circuit includes anchor addresses, source, parser, random bits, all gate ports. Under marked collapse fix actual constant-factor counting algorithm (Stockmeyer Delta3^P) and finite circuit exponent on these explicit event circuits. Use a fixed number of independent copies of each event circuit and take roots of approximate powered counts to achieve any fixed multiplicative gamma>1. For variable h charge O(h/epsilon) copies and arithmetic; on the fixed constant-query W this is constant. Approximate the roots conservatively with strict slack; zero counts exact. For two estimated counts normalize to p_hat, so p_hat(b)>=p_j(b|a)/gamma^2. Choose tau0<1, and s such that 2^s(1-tau0)>=2. Give b initially ceil(2^s*tau0*p_hat(b)) of the 2^s outcomes and allocate remaining outcomes deterministically. This defines a total dyadic decoder with tau=tau0/gamma^2, arbitrary close to 1 by fixed choices. All operations on actual polynomial-bit estimates; no rejection on rare anchors. If only expected-time or approximate simulation is supplied, this exact count conversion is not automatic; the finite theorem instead requires an independently established pointwise domination decoder. With b=0, approximate TV error may also be handled by smoothing, but that alternative is not asserted here.

One static B(j) returns an anchor bit if pinned, else evaluates the hardwired field polynomial at j and calls the actual decoder on the selected random symbol. Field multiplication and addition can be unrolled by schoolbook bit operations (poly(ell)); Horner uses k steps, and explicit encodings add log factors. A sufficient complete bit-encoded circuit size is
  soft-O(Dsize + |A|*(L+1) + k*poly(ell+1)).
Dsize includes all decoder and source input bits, gates, coin ports and actual arithmetic. For fixed W, b=0 and exact polynomial descriptor-scale simulator, Dsize,L,ell,h=poly(log M). Choosing t=floor(M^r) for fixed r>0 gives |B|<=M^(r+o(1)), using hardwired coefficients (not a free oracle or uniform search). Even though the moment statistic concerns t potentially huge seeds, the actual branch evaluates only one compact B and the microscopic W; no t-seed bank is materialized in H. Existence of a good hash seed suffices for existential root admission. Claim only under the charged bounded-coin decoder contract, not acquisition of the missing score guarantee.

## 5. Marked contradiction attempt and actual same-H transfer
ASSUME P=NP. Fix actual ordinary polynomial explicit QBF2, Circuit-SAT and fixed-PH counting algorithms and exponents, before fractional caps. On unchanged U2184 Q1(m), M=m^(A+o(1)), binary m length n=O(log M), explicit construction/evaluation puts the descriptor NO language in E. Use the same fixed GOS W from U2487/U2502, its original U2412 high H_W and exact same-H low, not a new selector or alternate progression. GOS Theorem 7.1 supplies bounded-batch perfect simulation at the separately fixed cap; fix all finite evaluator implementations before r,rho. H_W is the actual ordinary Sigma3 matrix:
  validate physical root v=(B,shift generators), widths, source and clocks;
  replay each shifted amplified W on the hypothetical answers in universal u;
  if any replay accepts or any claimed-one receipt fails: accept;
  otherwise z must select an actually reached claimed-zero address and
      provide an actual positive receipt for B there; accept iff it verifies.
The proof is U2412's first-disagreement argument; malformed mandatory data fail. Actual shift coverage is equivalent to passing all universal challenges, and actual proof score>=2/3 supplies shifts. No free proof reads. Under a strict padded B cap rho, all charged high work and whole first and universal tape satisfy f=kappa=alpha=rho up to strict slack. The exact same-H low checks immediate cases and evaluates the explicit pinned Circuit-SAT residuals for reached claimed-zero occurrences by the fixed ordinary algorithm of exponent p. Common c empty, q=p*rho (with strict slack), sound for all roots including malicious nondeterministic circuits. Original m^delta root padding paid via e=max(delta,Aq). Choose 0<r<rho<min(delta/A,beta/A,1/p). Exact code/cutoff guard is U2260's; it rejects all other second codes. Thus max(1,e)<A.

On the fixed actual U2260 (L, complement H_W) progression, D'=0, Q1 genuinely FALSE and H_W=0 (exact low). If an actual perfect proof law with the paid decoder on that progression has J_t/t<=log2(3*tau^h/2), (1) yields a legal deterministic B within the cap and a winning root of the SAME H, contradiction. Therefore on every sufficiently large such m, for every applicable law/decoder with that cap,
  J_t/t > log2(3*tau^h/2).
For the literal fixed-witness GOS law satisfying the decoder premise, (4) forces
  J_aux,t/t > log2(3*tau^h/2)-h/K.
This is the exact missing source-specific profile. The raw mask floor is not sufficient to explain failure of this compiler. No bound on auxiliary deficit derived from collapse. Both the necessary inequality and conditional acquisition implication use the same actual code progression, not a calibration selector.
END marked contradiction attempt. P versus NP OPEN.

## 6. Adversarial controls and finite tests
Strict improvement over global KL: N independent fair equality pairs (X_i,Y_i) with Y_i=X_i, and a pinned zero address. With probability epsilon the verifier chooses a random pair and tests equality; otherwise it queries only the first member of a random pair and the pinned bit (checks zero). All honest tables are perfect. Global entropy and global independent-product KL both grow as N. In any t-seed union, a full pair can only be exposed by an equality seed, so J_t<=epsilon*t. Thus (1) gives >=tau^h 2^-epsilon, although N/t can be arbitrarily large. For epsilon=0.1, exact marginals give >=0.933. This is a strict improvement in the sufficient statistic, not a real source acquisition.

Countercontrol: choose only uniformly random pair equality tests. The exact same marginals and perfect law give J_t=N(1-(1-1/N)^t), approaching t when t/N->0. This follows because each distinct queried pair contributes one bit. Independent marginals give expected one-run score 1/2. A simple all-zero perfect proof still exists, so a large J_t is a failure of this sufficient certificate, NOT a proof-complexity lower bound. The global batch simulator for these pairs is cheap (one fresh fair coin per distinct pair). Thus cheap exact marginal/batch simulation alone cannot imply the new local KL condition.

Executed Python finite tests: three adaptive two-seed address routers on three proof bits, including repeated queries; all uniform three-point multisets of the eight proof tables; three anchor choices; t=1,2,3. Acceptance leaf sets fixed from the complete law before any anchor, so every honest proof perfect and the verifier unchanged across anchors. For each case computed both exact (finite sum with floating log for KL) transcript moment and direct independent-table moment. 21,840 conditional transcript comparisons, 3,240 moment equalities and KL inequalities; zero discrepancies at 1e-12 tolerance. Separately exact rational occupancy formula for N=1..7, t=1..4 (28 cases).

Reproduction:
```python
from itertools import product, combinations_with_replacement
from collections import Counter
from math import log2
from fractions import Fraction
X=list(product((0,1),repeat=3)); checks=cases=0
for ids in [(1,2,2,1),(0,1,1,0),(1,1,2,2)]:
    def trace(x,seeds):
        return tuple((x[0],x[ids[2*s+x[0]]]) for s in seeds)
    for inds in combinations_with_replacement(range(8),3):
        law=Counter(X[i] for i in inds)
        allowed=[{trace(x,(s,))[0] for x in law} for s in (0,1)]
        for A in [(),(0,),(2,)]:
            ua=Counter(); joint=Counter()
            for x,n in law.items():
                a=tuple(x[j] for j in A); ua[a]+=n
                for j in range(3): joint[a,j,x[j]]+=n
            for t in (1,2,3):
                J=moment=direct=0
                for a,n in ua.items():
                    p={j:joint[a,j,1]/n for j in range(3)}
                    def prob(x):
                        v=1
                        for j,b in enumerate(x): v*=p[j] if b else 1-p[j]
                        return v
                    direct+=n/3*sum(prob(x)*(sum(trace(x,(s,))[0] in allowed[s] for s in (0,1))/2)**t for x in X)
                    for seeds in product((0,1),repeat=t):
                        P=Counter(trace(x,seeds) for x,nx in law.items() for _ in range(nx) if tuple(x[j] for j in A)==a)
                        Q=Counter()
                        for x in X: Q[trace(x,seeds)]+=prob(x)
                        D=sum(v/n*log2((v/n)/Q[z]) for z,v in P.items())
                        weight=n/3/2**t; J+=weight*D
                        moment+=weight*sum(v for z,v in Q.items() if all(z[i] in allowed[s] for i,s in enumerate(seeds)))
                        checks+=1
                assert abs(moment-direct)<1e-12
                assert moment+1e-12>=2**(-J); cases+=1
for N in range(1,8):
    for t in range(1,5):
        exact=Fraction(sum(len(set(s)) for s in product(range(N),repeat=t)),N**t)
        assert exact==N*(1-Fraction(N-1,N)**t)
print(checks,cases,28)
```

## 7. PIAC and next edge
For the separately fixed canonical PIAC bit-language PCP, the same local-moment theorem is a conditional paid protocol construction if perfect laws, physically cheap decoders and small query-union KL profiles exist on every required YES input. If the complete deterministic proof circuit and full one-round branch exponent are bounded by r(k), commit it before the verifier's random seed. The audited PIAC sampling then yields E(k)<=2r(k), giving a sufficient 2a_SAT*r(k)<k. This does not infer uniform construction from nonuniform sampling or ignore dishonest roots: the ordinary verifier checks the actual committed circuit; source soundness holds for every static proof. No local KL cap for the canonical source acquired.

Next smallest target: for ONE fixed actual GOS W on unchanged Q1, bound the conditional auxiliary deficit in (3) on t=M^r actual seed unions, including off-grid evaluations and inner-proof bits. A sufficiently small auxiliary KL contribution, rather than small total proof entropy or global mask correlation, now suffices. Examine the systematic low-degree evaluation and inner-proof dependencies on these actual queried coordinates; no assumption that raw masks are the only dependence. The theorem is classical transcript KL/data processing and finite-field independence; no nonrelativization or nonalgebrization bypass established. No unrestricted lower bound or separation.
