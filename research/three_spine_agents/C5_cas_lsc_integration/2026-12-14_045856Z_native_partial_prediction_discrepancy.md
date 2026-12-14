# C5: Length-sensitive native witness discrepancy, including partial signed banks

UTC iteration identifier 2026-12-14 04:58:56. P versus NP OPEN. Scoped unconditional implication of a specified ordinary polynomial decider, not a separation or an acquired family-wide high.

## 1. Target and intake

Read current AGENTS.md, targeted README, unified coordination directive, relevant unconditional entries and recent registry tail through U2393, original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2373, U2390, U2391 (targeted portions) and U2392, and historical pnp U1063. U2392 establishes exact native second-choice hardness on a genuine FALSE slice of the unchanged family, but does not address approximate signed predictions or distributed partial reconstruction. This iteration tests the specific attempted high-acquisition inference that an approximate or sparse locally witnessed representation of the literal native response is enough to avoid the exact-reconstruction counterexample. We obtain a length-sensitive discrepancy inequality even for nondeterministic signed pairs, mixtures and banks. No new certificate family is proposed as a replacement for the shared H_C.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2392 https://github.com/j15marti/pvsnp/blob/13dab28577b8712c73b19500d473b5d34ed83a4e/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_045105Z_native_choice_hardness_semantic_escape.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged channel accounting only; obsolete general SAT threshold not reused).

Literature verified: Hoeffding, Probability Inequalities for Sums of Bounded Random Variables, JASA 1963, https://doi.org/10.1080/01621459.1963.10500830 (original p14 visually inspected, exponential moment method); Murray–Williams, On the (Non) NP-Hardness of Computing Circuit Complexity, https://theoryofcomputing.org/articles/v013a004/v013a004.pdf (original p17 visually inspected, section 4.3 explicit NMCSP membership). Counting, concentration and fixed-PH truth-table certification are classical; no priority claim.

## 2. Length-sensitive discrepancy theorem (unconditional)

Let N=2^k, k>=2. Fix one effective ordinary self-delimiting binary encoding of pairs of nondeterministic bounded-fan-in Boolean circuits (including all gates, indices, input and witness ports, and framing). For every valid description P of actual encoded length l<=s=floor(N/2), put A_b(i)=exists w_b C_b(i,w_b), b=0,1. The ternary prediction at i is b if A_b=1 and A_(1-b)=0, otherwise abstain. In particular neither-sign and conflicting-sign outputs are BOTH abstentions. No witnesses from different rows are required to be identical. Let d be the number of predicted (nonabstaining) coordinates and a the number of those agreeing with table T. For d=0 impose no discrepancy requirement.

There exists an N-bit table T satisfying, simultaneously for EVERY valid description of length l<=s with d>0,

    (2a-d)^2 < 4 d (l+2).                                      (1)

In fact a random independent fair T violates at least one inequality with probability at most 2 exp(-4)/(1-2 exp(-2)) < 1. The bound is length-sensitive, not just cap-sensitive.

Proof. Fix a description. Its deterministic ternary function, after interpreting its existential ports exactly, is independent of the randomly chosen T. Conditional on this fixed function, a is Binomial(d,1/2). The signed sum X=2a-d consists of d independent fair signs. E exp(tX)=cosh(t)^d<=exp(dt^2/2); the latter follows by integrating tanh(t)<=t for t>=0, and symmetry. Markov's inequality, optimized at t=x/d, gives Pr(|X|>=x)<=2 exp(-x^2/(2d)). Substitute x=sqrt(4d(l+2)). At length l there are at most 2^l descriptions; sum over l=0..s, or upper bound by the infinite geometric series above. The bound is strictly less than one; invalid codes are ignored, and d=0 never fails. Thus T exists. This union bound is over fixed descriptions, so the resulting property holds even for descriptions selected after seeing T. QED.

Consequences for the SAME T:
- On d>0 coordinates, |a/d-1/2| < sqrt((l+2)/d). Thus a total predictor of sublinear encoded length has vanishing advantage; any predictor with constant conditional advantage must pay length proportional to its covered population.
- A perfectly correct partial signed predictor has d<4(l+2). A finite bank of individually perfectly correct predictors covering all N entries therefore satisfies sum_i(l_i+2)>N/4, ignoring empty predictors or adding their nonnegative cost. Explicit bank framing charges at least a constant per entry; hence the bank has Omega(N) encoded mass. This is not a claim about a bank with erroneous signs and an unrestricted external correction mechanism.
- For an arbitrary distribution over eligible descriptions, independent of the subsequently sampled uniform coordinate i (the distribution can depend on T), let D=E[d], L=E[l]. By triangle inequality and Cauchy-Schwarz, |E[2a-d]|<=2 sqrt(D(L+2)). If D>0 then |Pr(correct | nonabstain)-1/2|<=sqrt((L+2)/D). A randomized mixture of small total predictors cannot rescue their accuracy. Per-coordinate selection is covered only if the selector plus its entire library is compiled into an eligible pair; there is no free arbitrary selector.

These conclusions do not restrict ordinary algorithms that avoid predicting the native table, use an unbounded external semantic oracle, or compute output-directed proofs without retaining these literal signs. Encoding the actual fixed decoder of Q1 into ordinary circuits is allowed at the paid resulting encoded size; pointers are not free prediction gates.

## 3. Fixed PH membership and unchanged U2184 native source

Define HARD-DISC(1^N,T) for legal N power of two >=4, length N table T, to assert (1) for every valid pair of length <=floor(N/2). Reject malformed input. This is one fixed Pi2P language. Its complement on legal inputs guesses the pair, its TWO complete N-bit acceptance tables and a complete accepting witness for every alleged positive entry. Deterministically check each positive witness, compute the exact ternary support, d, a and integer discrepancy violation. Universally challenge any claimed-zero entry of either table and any legal complete witness; require rejection. These two blocks verify exact existential semantics on both tables. All materialized data are polynomial in explicit unary N (witness widths bounded by encoding); integer squares and counters have O(log N) bits. Malformed inputs handled separately. Neither exact #SAT nor approximating any implicit count is required. Compare Murray–Williams section 4.3.

Theorem (unconditional implication). Suppose a single fixed ordinary deterministic exact HARD-DISC decider D_H has charged time O(L^h) for physical input length L, fixed integer h>=1, including any model translation and input framing. Keep precisely U2184 constants A>1, 0<delta<beta<1, original selector j=nu_2(m), original Q1(m) physical M=m^(A+o(1)), original totalized low simulation clock floor(m^A), actual Q1 TRUE iff D'=exists v L_j(m,v). There exists one fixed positive-density arithmetic progression of m on which, eventually:
(i) Q1 is genuinely FALSE;
(ii) every winning native second choice, at every legal native first choice, contains an N-bit prefix satisfying (1), for N=M^(1/h+o(1));
(iii) one fixed ordinary family-sound decision-only H_slice accepts this slice, with f=kappa=alpha=0 up to subpower factors, and exact same-H q=0.

Proof. Fix D_H, h and bound constants first. For n=bitlength(m) choose k=max(2,floor(A*(n-1)/h)-ceil(sqrt(n))) and N=2^k. This is charged polylog arithmetic; N^h <= m^A / 2^(h ceil(sqrt(n))) eventually. Define one fixed ordinary low code L_disc in the ORIGINAL enumeration:

    ignore external padded v and dummy own existential choice;
    universally choose N physical bits T (ignore only declared inert interpreter padding);
    construct complete explicit query (1^N,T);
    run the fixed D_H;
    return NOT D_H.

The actual selected-code work, including N choice bits, copying the query, fixed-code and source decoding, clock arithmetic, setup and failed work, is soft-O(N^h+m^delta+polylog m)=o(m^A). The m^delta term generously charges the entire supplied v even though ignored. The original outer interpreter's nominal padded choice and clock remain unchanged; no claim of a smaller clock for the entire interpreter. On the same selected-code realization bit space <=soft-O(N^h+m^delta), cumulative writable bit-rounds <=(T_bit+1)(S_bit+1); not a circuit-move identity. Select any fixed legal dummy Pi3 B0 and the fixed original pair index j of (L_disc,B0). On nu_2(m)=j all sufficiently large m simulate exactly by U2184. By section 2 there is a good T, so D'=exists v exists dummy forall T NOT HARD-DISC(T)=0. Q1 is FALSE. Its literal complementary native game is forall (v,dummy) exists T HARD-DISC(T) with actual padding, so EVERY winning second-choice prefix satisfies (1), irrespective of the legal first choice.

For each fixed r<1/h, any ordinary encoded predictor of length M^(r+o(1)) (including paid hardwired advice, actual source substitutions and native index projection) is eventually below N/2. For d=Theta(N), its conditional advantage is at most M^(-(1/h-r)/2+o(1)); even partial d>=M^(b+o(1)), b>r with an actual lower bound at that rate, yields advantage <=M^(-(b-r)/2+o(1)). Perfect partial banks need Omega(N) total physical mass; arbitrary distributions of such subunit-size predictors with constant expected coverage fraction have vanishing conditional advantage. This is a native-choice property, not a post hoc padded solver.

Finally choose a fixed sufficiently large cutoff m0 for the established exact simulation and define the concrete actual matrix

    R_slice(m,empty,empty,empty) = (m>=m0 and nu_2(m)==j).
    H_slice = exists empty forall empty exists empty R_slice.
    W_slice(m,v,u) = R_slice(m,empty,empty,empty) on legal padded choices.

H_slice accepts only a mathematically proved FALSE slice. It is sound on every original descriptor, complete on this slice, and has the stated polylog costs, empty common c, and exact frozen tail (decline other complement codes when implementing low L in U2260 syntax). No native table bits are reconstructed. The m0 is a fixed existential constant justified by the fixed code overhead, not a purported effective uniform extractor of polynomial runtime bounds. This H_slice is NOT complete on the full family: its own final U2260 code-pair progression need not be j; indeed U2260 implies misses on its own progression. QED.

## 4. Marked contradiction attempt and dependency map

ASSUME P=NP. Fix actual ordinary HARD-DISC, Circuit-SAT and QBF2 deciders and actual finite exponents h,p,P2 FIRST; HARD-DISC is fixed Pi2P. The theorem is therefore available under the assumption. It refutes the generic inference from qualitative collapse to arbitrarily small native-witness predictors, even if accuracy rather than exact reconstruction is requested, and even if the literal response is spread among independently verified partial signed circuits. It does NOT establish a contradiction from collapse alone. The hard prefix is inside the actual native game, but a semantic high can disregard it as H_slice explicitly does. The threshold r<1/h need not encompass r<1/p; h is not assumed small or equal to p. No proof that a U2373 winning support must cover this table in a favorable certified graph.

Keep the shared candidate literal U2373 H_C, not the slice checker as a new all-family candidate: root (g,pi,B,w_o), validate exact source-sound certified graph, output receipt, then universal actual gate/sign/receipt challenge and existential genuine local forcing pattern and parent receipts. For bounded encoded root exponent r and A*r<delta, f=kappa=alpha=r up to slack. Exact same-H low P_C reproduces all mandatory checks and uses constant actual forcing-pattern tests, with q=r for deterministic B or q=max(r,p*rho) for nondeterministic B capped at actual encoded exponent rho<=r. All failure, tape and explicit query costs retained. U2389/U2390 may improve eligible receipt checking under separately acquired isolation or ranked contraction conditions; U2391's late-polynomial replacement is unsound without commitment. These are not evidence of actual complete high roots. No change to H_C or claim of its acquisition.

The all-family exact baseline is still the literal complement of U2184's own D' interpreter: empty leading root, universally choose actual padded first choice, existentially choose actual padded second choice, run the actual bounded D' matrix and negate. It has f=1 up to subpower, kappa=0, alpha<=1 (U2284), not Af<beta. The fixed explicit QBF2 evaluator baseline costs M^max(1,P2)+o(1) including source construction, not subunit. U2260 closing logic remains D'<=H<=1-D' on the actual pair progression, so both high completeness and common-c low coverage there are excluded when all strict bounds hold. For the maintained H_C the missing edge is acquisition of one favorable authenticated graph and support on the actual FALSE inputs; the present theorem rules out one native-prediction route and does not force all favorable graph choices to reveal T. END MARKED CONTRADICTION.

Next smallest target: derive an ordinary certified semantic acceleration of the actual bounded interpreter on the fixed family (U2284 rate inclusion or weaker jointly fixed progression coverage), whose correctness proof need not reconstruct native response bits. Test whether a proposed semantic rule is sound on arbitrary selected codes before trying another local receipt compression. No independent closure audit is possible without the missing acquisition. 

## 5. Finite exact audit (executed)

Synthetic abstract decoder with one fixed ternary function per binary code of length 0..3, N=16, including constant 0, constant 1, and conflicting-sign abstention; tested every table and decoder, checked the exact binomial counts, then integer weighted mixture inequalities and binomial tail controls. Results: 983,040 table/predictor tests; 65,262 good tables, 274 bad; individual bad counts [274,34,0,...,0]; 2,020 mixture checks; 4,096 binomial comparisons; zero assertion failures. Not an enumeration of the actual circuit grammar or an execution of D_H/native compiler. Reproducible:

```python
from math import comb, exp
import random
N=16; full=(1<<N)-1
rng=random.Random(2392)
preds=[]
for l in range(4):
    for code in range(1<<l):
        a0=full if l==0 else rng.randrange(1<<N)
        a1=0 if l==0 else rng.randrange(1<<N)
        if l==1 and code==0: a0,a1=0,full
        if l==1 and code==1: a0,a1=full,full
        preds.append((l,a0,a1))
counts=[0]*len(preds); good=[]; tests=0
for T in range(1<<N):
    bad=False
    for i,(l,a0,a1) in enumerate(preds):
        D=a0^a1; d=D.bit_count()
        a=(D & ~(a1^T)).bit_count()
        fail=d>0 and (2*a-d)**2>=2*d*(2*l+4)
        counts[i]+=fail; bad|=fail; tests+=1
    if not bad: good.append(T)
for (l,a0,a1),count in zip(preds,counts):
    d=(a0^a1).bit_count()
    expect=0 if d==0 else (1<<(N-d))*sum(comb(d,a) for a in range(d+1) if (2*a-d)**2>=2*d*(2*l+4))
    assert count==expect
assert good
checks=0
for T in good[::max(1,len(good)//100)]:
    for _ in range(20):
        ws=[rng.randrange(0,8) for _ in preds]
        D=X=L=0
        for w,(l,a0,a1) in zip(ws,preds):
            mask=a0^a1; d=mask.bit_count(); a=(mask & ~(a1^T)).bit_count()
            D+=w*d; X+=w*(2*a-d); L+=w*(2*l+4)
        assert X*X<=2*D*L
        checks+=1
pairs=0
for d in range(1,129):
    for l in range(32):
        b=sum(comb(d,a) for a in range(d+1) if (2*a-d)**2>=2*d*(2*l+4))
        assert b/(1<<d)<=2*exp(-(2*l+4))+1e-15
        pairs+=1
print(tests,len(good),counts,checks,pairs)
```

## 6. Scope audit

All main statements use ordinary uniform bit-charged computation, actual source identity and fixed exponents; nondeterministic circuit encodings are finite physical strings. There is no ETH/SETH, cryptographic hardness, free oracle, exact #SAT or assumed restriction on the ultimate solver. Counting/finite concentration are not a nonrelativizing or nonalgebrizing hinge; an oracle analogue would need the same bounded grammar and separately verified explicit query semantics. No natural-proofs bypass: the hard table property is large and fixed-PH recognizable, but no general hard NP function has been acquired, and cryptographic hardness is not assumed. No deterministic FLMV/Williams crossing inferred. U2392 is credited for the original native slice and semantic escape, the new contribution is length-sensitive discrepancy of approximate, partial and distributed signed native representations. Repository review targeted, not archive-wide; recent peers reviewed through index U2393 at intake, not all originals independently recertified. Neither required acquisition is proved. P versus NP OPEN.
