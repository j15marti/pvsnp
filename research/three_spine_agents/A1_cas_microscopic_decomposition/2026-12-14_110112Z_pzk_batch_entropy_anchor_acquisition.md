# A1: Perfect-ZK batch simulation and entropy-anchor acquisition

UTC identifier 2026-12-14 11:01:12. P versus NP OPEN. Unconditional finite rounding inequality; scoped compiler and conditional diagnostic implications. No priority claim.

## 1. Intake
Read current AGENTS.md, unified directive, targeted unconditional index through U2485, originals U2184/U2260/U2268/U2271/U2275/U2276/U2412/U2474, U2484/U2485, historical pnp U1063 and shared PIAC note. Targeted, not archive-wide recertification. U2474's exact low-order marginals can conceal full-block parity; U2484's relative entropy deficit is a different hypothesis. Test whether a full bounded-batch joint simulator plus small Shannon entropy suffices, without assuming a compact joint stateless sampler. Use a new fixed source-correct W on unchanged Q1, not the old literal V; apply U2412's exact compiler and freeze its own actual tail.

Originals: [U2184](https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3), [U2260](https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265), [U2268](https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c), [U2271](https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd), [U2275](https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c), [U2276](https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba), [U2412](https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md), [U2474](https://github.com/j15marti/pvsnp/commit/4b35ba03bfbdff69a54db5825b2cbb6831300f18), [U2484](https://github.com/j15marti/pvsnp/commit/3b28fcedd0e2a8552a3637b06d670e7538e5b5dd), [U2485](https://github.com/j15marti/pvsnp/commit/eab09391018231b78114681317cb9761c55d2af5), [pnp U1063](https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex) (charged channels only).

Primary literature: Gur, O'Connor, Spooner, A Zero-Knowledge PCP Theorem, STOC 2025, https://arxiv.org/abs/2411.07972, PDF pp3,11,12,30 visually checked; definitions 2.9–2.12, construction 6.7, Theorem 7.1(ii). The formal class definition is an intersection over query bounds, not a license to vary the bound retaining one code. Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 14 (1985), https://doi.org/10.1137/0214060, original abstract checked: multiplicative approximate counting in fixed PH, not exact #P. Classical entropy chain rule, conditional entropy monotonicity and Bayes rounding credited.

## 2. Weighted entropy-anchor rounding (unconditional finite statement)

Fix a finite nonadaptive Boolean static-proof verifier W. Its original seed law induces at most h>=1 addresses per seed independent of proof answers. Let X be a random entire static proof with Shannon entropy H(X) in bits and expected score L. Let w_j be the expected number of occurrences of address j in an original query list; pad to h with ignored fixed dummy bits. Hence sum_j w_j=h, pi(j)=w_j/h. Fix b>=0. Suppose for every ordered anchor list A of b addresses (repeats permitted) and every j there is a finite fair-coin sampler S(A,j) whose law T_j on (X_A,X_j) is within TV epsilon of the actual joint law P_j. Assume a deterministic counter returns multiplicative gamma>=1 approximations to counts of coin strings yielding any specified (a,bit); zero maps to zero.

There exists ONE A and ONE outcome a in the genuine support of X_A such that the static proof B(j), defined by the larger approximate joint count for (a,bit) with deterministic tie breaking, has
    score(B) >= L - h*[gamma^2 H(X)/(2(b+1)) + (gamma^2+1) epsilon].
The same A,a is used at every address. No efficiency assumption for this finite theorem.

Proof: take iid J_1,...,J_(b+1) from pi independent of X. For t=0,...,b define e_t=E_J H(X_{J_(t+1)}|X_{J_1},...,X_{J_t}) at fixed indices. Conditioning reduces entropy, and iid indices imply e_(t+1)<=e_t. The chain rule averaged over index lists gives sum_t e_t<=H(X), also with repeats. Thus e_b<=H(X)/(b+1); some deterministic A satisfies sum_j pi(j) H(X_j|X_A)<=H(X)/(b+1). The true Bayes error r_j=sum_a min(P_j(a,0),P_j(a,1)) <=H(X_j|X_A)/2 by h2(p)>=2 min(p,1-p).

Set G=gamma^2. The approximate-count rule cannot choose a sign with sampler joint mass less than the other divided by G. Thus its error under T_j is <=G times the Bayes error under T_j. For a fixed predictor its error event changes by <=epsilon under TV; apply this both to the selected predictor and the true Bayes predictor. Hence Pr_X[B_(X_A)(j)!=X_j]<=G*r_j+(G+1)epsilon. No division by anchor probability. Multiply by w_j and sum. Whenever W^X accepts and every queried bit agrees, W^B accepts. Union bound and averaging prove the stated score bound for E_X score(B_(X_A)); some genuine anchor outcome attains it. QED.

For L=1, gamma=11/10, epsilon<=1/(100h), H(X)<=(b+1)/(2h) yields loss <=0.3025+0.0221=0.3246, score>=0.6754>2/3. Full joint law through b+1 is essential to this bound; no conditional rejection sampling of rare events.

## 3. Actual ordinary decoder

    AnchorBit(m,A,a,j):
        validate physical lengths
        for bit in [0,1]:
            C_bit = materialize complete clocked sampler-event circuit
            estimate[bit] = actual fixed multiplicative counter(C_bit)
        return 1 if estimate[1] > estimate[0] else 0

All padded fair-coin ports, list, source/address, event output, routing and circuit bits charged. If the full physical sampler-event circuit and anchor input are <=M^(d+o(1)) with generation included, and the actual full circuitization exponent of the fixed counter/decoder is a_* (or absorb sampler compilation into a_*), hardwiring m,A,a gives B(j,w)=AnchorBit(m,A,a,j), ignoring witness w, of size <=M^(a_*d+o(1)). If an exact sampler is only expected polynomial time uniformly over the declared lists, truncate at a fixed sufficiently large polynomial clock and use a default padded tuple on failure to reach fixed TV epsilon. The finite proof handles this error without needing exponentially precise conditional samples.

## 4. Marked contradiction and acquired source interface

ASSUME P=NP. Fix actual ordinary explicit QBF2 and Circuit-SAT evaluators and a deterministic multiplicative counter for explicit circuits via Stockmeyer's fixed-PH guarantee. Fix their finite exponents. Keep the original rational parameters and Q1 unchanged, M=m^(A+o(1)), n=bitlength(m). Full materialization and the actual QBF2 evaluator put {m:Q1(m) FALSE} in E, hence NEXP. Fix integer C>=1 and query cap q*=n^C+1. Apply Gur–O'Connor–Spooner Theorem 7.1(ii) at this fixed cap to that language. Select one fixed constant-query nonadaptive Boolean PCP, repeat twice independently with AND to obtain W with soundness <=1/4 on genuine TRUE and perfect completeness on genuine FALSE. Its honest proof law X_m has score one almost surely. Its verifier, seed/address widths and full query count h are charged. The black-box simulator for a verifier submitting a physical ordered list of <=q* addresses samples the exact corresponding honest joint view on genuine FALSE sources. For a fixed polynomial query cap its complete work is polynomial in n, including list data; if needed truncate uniformly for TV<=1/(100h). The proof and simulator may depend on the chosen cap. We have acquired batch-local joint sampling, NOT a global joint stateless sampler or small entropy.

Instantiate U2412's ordinary compiler on this fixed W. Fix rational rho>0 after actual evaluators with A*rho<delta and p*rho<1 (p the real fixed SAT exponent). H_W=exists v forall u exists z R_W. Root v contains complete one-sign circuit B(j,w) capped at M^rho with slack, and actual Lautemann shift generators. Amplify W with O(n) repetitions to gap 1-M^-3 versus M^-3 at proof scores >=2/3 versus <=1/3, all using SAME static P_B(j)=exists w B(j,w). Universal u supplies base seed y and hypothetical transcripts for poly(n) shifts, plus claimed-one receipts. The actual R_W is:

    validate root, widths, source, actual clock;
    replay every shifted amplified W using supplied hypothetical bits;
    if any replay accepts: return 1;
    if any claimed-one receipt fails at its actual address: return 1;
    require z selects one actually reached claimed-zero and supplies a genuine B witness;
    return actual B evaluation (reject if no such occurrence).

Malformed optional challenges harmless only after mandatory validation; all genuine transcripts and receipts selectable. If all shifted actual computations reject, their genuine transcripts defeat every z. If one accepts, a hypothetical rejecting transcript with valid positive receipts must differ first at a false claimed-zero, with a genuine B witness. Therefore this is exact shift covering for SAME B. Covering exists at score>=2/3 by repeated squaring of uncovered fraction, impossible on TRUE by the union bound. No oracle in actual high. All paid poly(n) transcripts and physical circuit/receipt ports give f=kappa=alpha=rho with strict slack (choose an adequate declared cap).

Freeze literal R_W. The exact low per-u test replays and checks immediate cases, otherwise ORs actual SAT answers for each reached claimed-zero B instance, with complete circuit, pins and witness ports. Poly(n) calls give q=p*rho with slack; common c empty. For deterministic ignored-witness B, the canonical-zero mode also suffices, though not exact on arbitrary roots. Use exact low here. As U2260 reject unless actual selected complement code is literally that of H_W and lengths conform. e=max(delta,Aq)<A. The actual final code pair is fixed before selecting progression. U2260 yields D'=0 and Q1 genuinely FALSE on its progression, and because the low is exact, H_W has no winning root there.

Take b=n^C. If H(X_m)<=(b+1)/(2h), Sections 2–3 give a deterministic polylog(M)-size proof B of score>=0.6754 on THAT SAME progression, hence winning high root and exact low admission. Contradiction. Thus on every sufficiently large member of this actual FALSE progression every honest proof law to which the fixed simulator applies satisfies
    H(X_m) > (n^C+1)/(2h).
Sharper floor H(X_m) > (2(b+1)/gamma^2)*(1/(3h)-(gamma^2+1)epsilon) when positive.

END marked contradiction. This is a collapse-dependent diagnostic implication, not a separation. The entropy upper bound has not been acquired. No claim the same W supports arbitrarily increased q*, or that old literal U2412 V has this simulator. The finite theorem applies to literal V if nonadaptive with a supplied genuine joint sampler. No conflation of final progressions.

## 5. Adversarial control and executed tests

Let X=(R,R), R uniform bit. On any ordered nonempty query list, a sampler outputs the constant bit r XOR (first address mod 2), with fair coin r. Every list law equals the actual globally consistent law. But frozen-coin singleton outputs are opposite for addresses 0 and 1, for both coins. An equality verifier accepts all honest proofs, rejects these frozen singleton tables. Anchor rounding repairs the coupling failure. U2474's masked views only guarantee joint access up to t-1, not b+1 with b larger than the actual entropy/query factor.

Executed checks: all 330 uniform four-point multisets of the 3-bit cube, address weights (1,2,3)/6, anchor lengths 0..3, 1320 distribution/length cases and 13200 ordered-anchor/approximate-majority checks; largest residual of best risk minus H/[2(b+1)] zero. Separate exhaustive denominator-4 laws on four outcomes and all permitted two-outcome approximate-majority decisions: 1960 TV inequalities passed. Same-tape control passed both coins. Finite numerical tests only.

Reproduction:
```python
from itertools import combinations_with_replacement, product
from collections import Counter
from math import log2
w=[1/6,2/6,3/6]; G=1.21
checks=cases=0
for xs in combinations_with_replacement(range(8),4):
    X=[tuple((x>>j)&1 for j in range(3)) for x in xs]
    H=-sum(c/4*log2(c/4) for c in Counter(X).values())
    for b in range(4):
        best=1e9
        for A in product(range(3),repeat=b):
            ms=[Counter((tuple(x[i] for i in A),x[j]) for x in X) for j in range(3)]
            keys=set(tuple(x[i] for i in A) for x in X)
            risk=sum(w[j]*sum(min(m[a,0],m[a,1]) for a in keys)/4 for j,m in enumerate(ms))
            worst=sum(w[j]*sum(max(c0,c1) if max(c0,c1)<=G*min(c0,c1)+1e-12 else min(c0,c1)
                  for a in keys for c0,c1 in [(m[a,0],m[a,1])])/4 for j,m in enumerate(ms))
            assert worst<=G*risk+1e-12
            best=min(best,risk); checks+=1
        assert best<=H/(2*(b+1))+1e-12; cases+=1
laws=[[xs.count(i)/4 for i in range(4)] for xs in combinations_with_replacement(range(4),4)]
tvchecks=0
for p in laws:
    for t in laws:
        tv=sum(abs(x-y) for x,y in zip(p,t))/2
        opt=sum(min(p[2*a],p[2*a+1]) for a in (0,1))
        for g in range(4):
            bs=[(g>>a)&1 for a in (0,1)]
            if any(t[2*a+bs[a]]*G+1e-12<t[2*a+1-bs[a]] for a in (0,1)): continue
            assert sum(p[2*a+1-bs[a]] for a in (0,1))<=G*opt+(G+1)*tv+1e-12
            tvchecks+=1
print(cases,checks,tvchecks)
```

## 6. PIAC and next edge

For a separately fixed source-correct nonadaptive PCP of the canonical PIAC bit language, if the entropy cap and full physical batch-sampler/anchor exponent d(k) hold for every required YES input, the deterministic decoder gives a committed static proof circuit of exponent a_*d(k). A one-round ordinary protocol evaluates it and actual PCP, no oracle. For complete verifier/commitment exponent r(k) covering all costs, audited PIAC sampling gives E(k)<=2r(k); a strict 2a_SAT*r(k)<k suffices. No entropy cap derived, no nonuniform-to-uniform transfer or honest-only continuation bound assumed.

Next smallest target: on ONE fixed W prove a globally compatible law of perfect proofs of entropy <=(b+1)/(2h) WITH the paid batch simulator, or directly prove the weighted conditional Bayes-risk bound. Replacing the honest law by a low-entropy law can destroy the simulation property. The actual algebraic masking variables and their projection across all source-check scopes need analysis. Classical entropy and approximate counting do not establish nonrelativization; naming algebraic coding does not bypass algebrization. No deterministic FLMV/Williams bound used.

Status: local bounded-batch source interface acquired under collapse; unconditional rounding inequality proved; high/low strict resource accounting for acquired roots proved; complete high acquisition remains OPEN. P versus NP OPEN.
