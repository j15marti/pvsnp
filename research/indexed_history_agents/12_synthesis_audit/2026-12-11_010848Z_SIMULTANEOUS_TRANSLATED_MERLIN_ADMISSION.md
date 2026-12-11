# STMA-1: Simultaneous translated-Merlin admission with one late adaptive reply

December 11, 2026, 01:08:48 UTC (December 10 Pacific). Synthesis track. **Status:** proved scoped exact two-block compiler for the negative side of a bounded public-coin three-message protocol; conditional original-scale diagonal exclusions, including an asymmetric approximate variant; unconditional sample-count counterexample for this format. No claim of priority over Arthur–Merlin games, expander sampling, or Sipser–Lautemann counting. P versus NP remains open; independent review and a full native implementation are pending.

## 1. Source intake and choice of target

Retrieved the [root README](../../../README.md), observed blob f3ef14c563b657ea25fba1c77426d7f261ef1944; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842 (identical to the retrieved [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)); [charged indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f. In particular IDC/FCIC require coverage of the very same diagonal prefix; RIDC must ultimately give exact source authentication, not merely an agreement estimate.

Relevant actual reports read in this and the preceding synthesis review include [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [EPD](2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [RMA](2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), [TCR](2026-12-10_2206Z_TRANSCRIPT_CONSISTENCY_RANDOMNESS_FRONTIER.md), [SCR](2026-12-10_2303Z_SAMPLED_CORE_REFUTATION.md), [ADRA](2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md), [RWB](../../time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md), and recent specialist reports:

| Track | Actual latest relevant source and implication |
|---|---|
| 01 | [CRF-6](../../time_indexing_agents/01_diagonal_reflection/2026-12-11_0015Z_asymmetric_density_correction.md), asymmetric negative correction; exact density identity. |
| 02 | [SMM-1](../../time_indexing_agents/02_epsilon_contraction/2026-12-11_0015Z_synchronized_monitor_moment_degree.md), synchronized affine monitors; final-profile degree alone cannot compress compatibility. |
| 03 | [BII](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0029Z_bidirectional_interface_batched_interpolation.md), chronological mixed-extension interfaces; independent choices cannot replace adaptive chronology. |
| 04 | [RBC](../../time_indexing_agents/04_resource_barriers/2026-12-11_0042Z_rejecting_branch_CM_and_choice_tradeoff.md), same-branch cumulative-memory and nondeterministic choice costs. |
| 05 | [SPR](../../time_indexing_agents/05_magnification_witnesses/2026-12-11_0053Z_seeded_prefix_refutation.md), compact address sequence for a circuit-hitting sample; still needs an actual source reduction. |
| 06 | [SASI](../../time_indexing_agents/06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md), two-block extraction using simultaneous signatures of private witnesses; does not prove general coverage. |
| 07 | [CRIA](../07_fixed_clock/2026-12-11_0015Z_CLOCKED_REGULAR_INVARIANT_ADMISSION.md), exact indexed closure; explicit regular invariants can require many states. |
| 08 | [SAGA](../08_robust_algebraic/2026-12-11_0028Z_RIDC_SIGNED_AFFINE_GRAM_ADMISSION.md), exact deterministic signed affine-Gram checking and canonical field-extension counting challenge. |
| 09 | [AFC](../09_dependency_fast_forward/2026-12-11_0047Z_AFFINE_FINITE_CONTROL_KRYLOV_ADMISSION.md), finite-control affine dynamics and exact dual spans; not arbitrary nonlinear branches. |
| 10 | [CPL](../10_circuit_hardness/2026-12-11_0045Z_CAUSAL_PREFIX_LIST_CALIBRATION.md), conditional hard-table calibration for causal list forecasting; no compact forecasting guarantee. |
| 11 | [NFA](../11_admission_shortcut/2026-12-11_005631Z_NONNEGATIVE_FLOW_ADMISSION.md), exact nonnegative flow verification; its structural representation must actually exist. |
| 12 | ADRA, linked above; explicit affine refutations can bypass collapse but general affine compilation is not available. |

Read actual source excerpts from [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI requires a common input, the wrapper's source-specific guard does not yield hereditary all-input contraction, and range/Levin acquisition remains charged. AXIOM-LOCAL is used only as the actual IHD source-binding construction, not as an independent theorem of general compression. This is a targeted source cross-review, not an independent verification of the entire historical corpus.

RMA requires a single charged representation of a complete causal strategy if the prover is adaptive. TCR avoids this requirement but pays 2^r for r coins. SCR samples a small inconsistent core, which need not exist even for logarithmic randomness and a constant gap. Here the complementary polarity and a restricted message order permit a new quantitative compiler without any representation of the late strategy, even with polynomially many random bits. Classical constant-round AM hierarchy collapse [1] is not a new theorem; the purpose here is to prove the exact original-scale cost and avoid invoking unspecified polynomial overhead.

## 2. Model: all random bits revealed before the last response

Let x be the actual N-bit source, or its authenticated compact (prefix, binary N) descriptor. Fix one ordinary deterministic finite-alphabet multitape verifier V(x,w,s,z) with a constructible hard clock Q on all inputs and a fixed message/format convention.

Merlin sends an initial commitment w of B bits, Arthur reveals an independent uniform r-bit string s, then Merlin sends a last response z of at most Q bits. This is a public-coin MAM protocol; AM is the case B=0. Pad shorter messages canonically, and count any delimiter, length and padding within B and the response cap. All verifier communication, random bit processing, source accesses and clocks are charged. There are no hidden coins, no future random bits, and no separate provers whose messages must be mutually independent. Later deterministic exchanges, if desired, can be included in z and checked as a bounded transcript. The source is genuine, not a certificate-supplied replacement.

Write G_w={s : exists z V(x,w,s,z)=1}. The actual optimal protocol acceptance probability is max_w |G_w|/2^r: a fixed first message must precede the coins, but after all coins have been revealed there is no consistency condition across distinct seeds beyond the common w. This equality is a finite existence argument; no efficient strategy is claimed.

Define the high-gap promise by existence of w with |G_w|/2^r >=2/3. Define the low-gap promise by every w having |G_w|/2^r <=1/3. Neither promise is imposed on intermediate inputs. For a source protocol, high gap must hold on the actual positive sources, not on a different language.

## 3. STMA-1A: simultaneous translated samples (unconditional)

**Theorem.** There is an exact existential-universal deterministic predicate admitting all low-gap inputs and rejecting every high-gap input, using an existential sample description of O(B+r+1) bits and total charged branch time and universal challenge length bounded by

    soft-O(M+B+(B+r+1)(Q+r+1)).                 (1)

Here M is one-time source handling (N for the explicit source, polylog N for a compact descriptor with actual source access charged in Q). The polynomial-scale tilde hides only polylogarithmic factors in the actual lengths. The statement uses no bound on the circuit size, description length, computation time or construction of the final response strategy.

**Proof, sample construction.** Pad r with unused bits to an even R>=2 with R<=r+3, so the seed universe is the Boolean group of size 2^R. This also preserves good-set densities. Identify a seed with two residues mod 2^(R/2). Use the 8-regular Margulis–Gabber–Galil graph [2], whose adjacency second eigenvalue is at most 5sqrt(2). Its eight neighbors are the affine shear maps (u±2v,v), (u±(2v+1),v), (u,v±2u), (u,v±(2u+1)); edge labels include multiplicities. Make it lazy with eight additional self-loop labels. Its normalized transition matrix has nonnegative spectrum and nontrivial eigenvalue at most (1+5sqrt(2)/8)/2 <.95. Take a fixed 128-step power, so the nontrivial operator norm is below 1/100. Each powered step uses 512 bits of edge labels and O(R) multitape bit work (constant factor 128); generate neighbors by shifts and modular additions/subtractions. The walk starts uniformly.

Let W be this powered transition, J the constant averaging projection, P the diagonal projection onto any fixed set S of density mu<=1/3. In uniform L2, for any gap j>=1,

    ||P W^j P|| <= ||P J P|| + ||P(W^j-J)P|| <= mu+1/100 <= 103/300.

Also ||P 1||^2=mu. Stationarity and the Markov property give, for any t increasing specified visit positions, probability that all t visits lie in S at most mu(mu+1/100)^(t-1) <= (103/300)^t. This is the direct spectral hitting estimate, not an assumption of independent visits.

Choose k=120(B+R+1), a multiple of 3, and let t=2k/3. A union bound over t-position subsets shows

    Pr[at least t visits in S] <= 2^k (103/300)^(2k/3)
       = (84872/90000)^(k/3).                   (2)

For a fixed w and a fixed translation y of R bits, S=G_w XOR y has density <=1/3 on low-gap inputs. Union bound over all 2^(B+R) pairs (w,y). By (2) the failure probability is less than one: 1-84872/90000>.05, so the bound is at most 2^(B+R) exp(-2(B+R+1))<1. Hence some single powered-walk description generates shifts s_1,...,s_k such that for EVERY commitment and EVERY translation y,

    #{i : y XOR s_i in G_w} < 2k/3.             (3)

The existential description is the R-bit starting point plus 512(k-1) edge bits; total O(B+r+1). It is selected for this input, not one fixed advice string for all inputs. The probabilistic proof establishes existence only. No graph, good-set membership table or list of all 2^R seeds is computed.

**Proof, exact authentication.** Guess the sample description. Universally challenge it with (w,y,z_1,...,z_k), where each late response is in the actual permitted format. Compute the genuine walk and require

    3 * sum_i V(x,w,y XOR s_i,z_i) < 2k.         (4)

Unused padded bits are stripped before invoking the actual V. For a malformed existential description reject independently of the challenge; invalid late replies cannot contribute a successful invocation, and all legal challenges are included. Use exact integer counts. For low-gap inputs the sample from (3) satisfies (4) for every challenge, even malicious ones. For high-gap inputs fix an actual high-density w. For ANY guessed shifts, average over a uniform y; each y XOR s_i is uniform, so the expected number of members in G_w is at least 2k/3. Some y attains at least 2k/3. Choose a valid accepting response for each successful index; other slots may contain any padded reply. This is one universal challenge violating (4). No guessed sample, incorrect estimate, or malformed response can manufacture acceptance of a high-gap input.

The key quantifier saving is that the sample works simultaneously for every early commitment. Choosing a separate shift sample after seeing w would generally place it in a third block. The late responses, by contrast, belong in the universal challenge, not the existential description. This is the complementary polarity of the public-coin protocol.

**Resource accounting.** The challenge stores one w, one y and k bounded response slots; each invocation reads at most Q bits/steps and source/commitment heads can be reset by retracing at most Q steps from their fixed initial positions. Copy the shared genuine source and w onto separate read-only-equivalent tapes once, not once per sample. Generate the next shift in O(R) time, invoke V with one response, discard touched scratch, count successes in O(log k) bits. Scan/format all supplied fields. Total time is O(M+B+k(Q+R+polylog k)) up to fixed tape and clock normalization overhead. The certificate length and all input/quantifier bits fit (1). Working storage, including copies and one response, can be bounded by soft-O(M+B+Q+r+1) on this same streaming run; if the full universal challenge is stored instead of streamed, charge its full length. These are upper bounds for the matrix, not a lower bound or a resource promise for a SAT solver.

For bounded-word RAM V, the same exponent is available with a universal violation trace: along with each claimed successful response include an actual accepting execution trace, validate chronological control, sort memory records by (invocation, address, time), and merge static reads with the genuine common source and w once. A false positive for the matrix would need a valid trace bundle for at least 2k/3 accepting invocations; determinism ensures such a bundle exists exactly when the corresponding responses succeed. Unsuccessful slots may be absent. All shifts are regenerated by the trusted walk. This uses the charged sorted-trace construction in RTA/TCR [3], not a deterministic quasilinear RAM simulation. Bound word lengths by polylog N and include trace data and sorting. QED.

**Alternative when r is small.** Without a sample, universally challenge with w and a response for every seed, and require fewer than 2/3 of all seeds to accept. High/low gap exactness follows immediately. Cost soft-O(M+B+2^r(Q+r+1)); an outer dummy existential suffices. Use the better actual complete verifier, not a mixed set of optimal resources. STMA is useful when r is superlogarithmic, or when the sample exponent is below the enumeration exponent. For r=0 use the direct universal predicate.

**STMA-1C: distinct-good-set compression (unconditional).** Suppose that on each low-gap input to be covered the family {G_w : w in {0,1}^B} contains at most 2^h distinct sets, for a publicly constructible integer cap h>=0. There is no requirement to compute, enumerate or recognize the distinct sets. Replace k by 120(h+R+1) in the same walk. The union bound need only range over 2^(h+R) distinct translated sets, so (3) still holds. The high-gap rejection proof works for every sample regardless of this cap. The verifier still universally checks EVERY actual commitment w, and must charge its B bits. The resulting bounds are

    existential description = O(h+r+1),
    matrix time and universal challenge length = soft-O(M+B+(h+r+1)(Q+r+1)).

For h+1=N^(chi+o(1)), the compact local exponent is now

    a0=max(b, max(chi,tau)+max(q,tau)).

This can improve the sample exponent even when the actual shared first message is long, but cannot avoid reading/quantifying that message once. If V depends on w only through a fixed affine map of rank rho (over GF(2)) and the map is the SAME across all seeds and late responses, h=rho suffices. More generally any exact h-bit semantic signature determining the entire good-seed set suffices. Separate per-seed rank bounds do not imply this: a seed can request an arbitrary coordinate of the B-bit commitment, yielding 2^B distinct patterns even though each individual coordinate map has rank one. The adversarial low-weight masks of Section 6 make the same issue within a low-gap family; they have exponentially many distinct good sets. No global semantic signature is guaranteed by SASI's restricted affine recovery lemma. Crucially the soundness of (4) is unconditional on high-gap inputs even if the distinct-set cap is false there. Thus a cap may be proved only on the C_d inputs to be covered. This extends the coverage theorem of Section 4 using this revised exponent, without an extra alternation or a charged constructor for signatures. The existence of a suitable source-specific signature bound is open.

## 4. PACD, EPD, fixed-clock FCIC and retained contraction

Use C_d=NOT U_d of PACD, d>=3 fixed, where U_d accepts iff the encoded ordinary nondeterministic machine has some accepting branch on the complete source x within N^(d-1) native steps. All interpretation, parsing and common-tape normalization costs fit O(N^d); fixed strict slack below d-1 is required for self-diagonalization.

Let V_d be a fixed charged MAM protocol with high gap on ALL genuine U_d positives and low gap on a specified subset of C_d positives. No gap or behavior on other C_d positives is required. Under NP=coNP fix one uniform co-nondeterminism-elimination exponent gamma from the NP algorithm for the complement of the universal ordinary nondeterministic unary-clock language. This is fixed before choosing d or resource caps.

For B+1<=N^(b+o(1)), r+1<=N^(tau+o(1)), Q+1<=N^(q+o(1)), define

    theta=max(b,tau),
    a0=theta+max(q,tau),
    a=max(1,a0) for explicit sources.

On a compact descriptor, use a0 (including descriptor handling and polylog overhead). Choose fixed positive rational caps with strict slack. The existential sample and universal challenge of (1) have total branch cost bounded by N^(a+o(1)) or N^(a0+o(1)) as appropriate. The inner universal predicate's failure is a bounded nondeterministic computation with an explicitly constructed unary clock, not a free oracle. Retain the outer guess and eliminate only the inner block. The converted admission for C_d is ordinary nondeterministic and sound. Its time exponent is gamma*a for explicit x, or max(1,gamma*a0) for a compact source with one linear scan to validate (prefix,N). The cost of the source scan is not incorrectly repeated inside the compact predicate.

**Factor pushing an algorithm into a forbidden region (conditional):** if gamma*a<d-1 (explicit) or gamma*a0<d-1 (compact), the resulting uniform sound admission misses every input of one fixed eventually accepting cylinder or the corresponding canonical compact prefix at every sufficiently large N. Thus the very same V_d cannot have low gap on that family even once at sufficiently large lengths. This follows by choosing the prefix of the converted machine: there U_d equals its acceptance predicate, and soundness implies it is false. The original input scale is N, not the message length or the virtual formula length. This is a conditional exclusion of coverage by the specified protocol, not an unrestricted SAT lower bound.

**STMA-coverage (open sufficient separation contract).** For unbounded fixed d, construct such source protocols with a0(d)=o(d), and prove low-gap coverage on each eventually accepting compact prefix infinitely often, or vanishing missed accepting-input density along unbounded lengths for the explicit source. The same conclusion follows if a recursively enumerable, externally sound portfolio covers every eventual prefix with a fixed subcritical member as in EPD; soundness requires the high-gap guarantee on every actual U_d positive for each member. The uniformity of V and its clocks, not efficient construction of a late strategy or sample, is essential. First fix gamma, then choose fixed d, then fixed rational caps, then let N grow. Under the contract PACD contradicts coverage. No such coverage is established.

For deterministic IHD D_d under P=NP, apply the same compiler to a protocol for NOT D_d. Two quasilinear Cook–Levin eliminations yield compact exponent max(1,c^2*a0); explicit exponent c^2*a. For d=3 one can choose fixed rational caps after c with c^2*a0<2; infinitely-often subpolynomial B,r,Q along every eventual accepting compact prefix would suffice if realized by one fixed sound clocked scheme (or EPD portfolio). Do not assume an effective uniform N^o(1) clock from per-prefix existence. This is a semantic FCIC analogue, not full history or RIDC reconstruction. Exact local transition validation in a protocol remains an independent source-binding obligation. Neither (4) nor an approximate history gives that automatically.

Retained epsilon: if a finite sequence of source-bound transformations maintains the same protocol polarity, high-gap soundness and required low-gap coverage, and bounds theta+max(q,tau) by kappa*d*product_{j<=J}(1-epsilon_j)+K_J with K_J independent of d and divergent sum of epsilons in (0,1), then choose J after gamma and d after J as in CO-SACL. The inequality crosses for sufficiently large fixed d. There is no construction of that retained contraction here. In particular shrinking only the first commitment while increasing the late response or query exponent can leave the product in (1) large.

## 5. STMA-1B: approximate and asymmetric correction

CRF-6's identity extends to an imperfect gap protocol. Let R(x) be the raw proposal, set R=1 on high-gap cases and R=0 on low-gap cases, arbitrary on the ambiguous set W. Let Z(x) be any fixed existential correction intended to certify C_d. Define A0=NOT R OR Z. The CRF-6 errors are E_miss={U_d=1,R=0}, E_bad={U_d=1,R=1,Z=1}, E_res={U_d=0,R=1,Z=0}. Their disjoint union is exactly the error of A0 versus C_d. Replace NOT R by the exact STMA two-block predicate S. It agrees with NOT R outside W. Therefore

    density(error(S OR Z, C_d))
       <= density(E_miss)+density(E_bad)+density(E_res)+density(W).

Under NP=coNP the actual combined nondeterministic decider is clocked at exponent max(gamma*a,v) on explicit sources, where v bounds the complete correction time and witness length; use max(1,gamma*a0,v) on compact ones. If strictly below d-1, on its own fixed cylinder its answer is the complement of C_d at every sufficiently large length, regardless of whether it is sound. Consequently the displayed sum of four densities is at least a fixed positive constant there. For the explicit uniform-input density interpretation it is bounded below by 2^(-|p*|). No requirement of perfect gap on all inputs for this version, and no compact late strategy assumption. A common infinite sequence where the sum tends to zero would suffice. Independent favorable subsequences for different errors do not suffice. For a compact prefix version, use actual disagreement rather than density over all binary inputs. Z may have a larger exponent than the raw protocol, provided it remains below the diagonal deadline. This is a quantitative extension of CRF-6, not a construction of its approximate source predicates.

## 6. Hostile controls and representation-cost challenge

(a) No adaptivity before all coins are revealed. A private fair bit s, a reply b without seeing s, and acceptance iff b=s has actual value 1/2 but independent per-seed responses always succeed. With two hidden independent bits the analogous acceptance is 1/4, yet the same false per-seed method yields 1. A PCP whose different seeds require opposite bits at the same address has the same problem if its immutable proof is replaced by independent final responses. The early w must encode any shared commitment actually required by the soundness proof; it cannot be deleted or chosen independently for every sample. These counterexamples invalidate using STMA on arbitrary IP or PCP without a separately proved appropriate public-coin protocol.

(b) The B factor in sample count cannot be removed in this translation-sample format just by more randomness-efficient seed generation. Let m=2^r, B=m. On a fixed negative input, a first message w is an arbitrary m-bit mask. If its Hamming weight is <=floor(m/3), V accepts precisely at seeds whose mask bit is one; otherwise it rejects every seed. No late response needed. A sequential verifier can scan the mask and count in soft-O(m) time. Every commitment has acceptance <=1/3. For any proposed list of k shifts with ceil(2k/3)<=floor(m/3), choose a mask containing the distinct seeds of the first ceil(2k/3) positions and use translation y=0. That commitment violates the required strict threshold, independent of how the shifts were described. Thus a simultaneous sample in this general format may require Omega(B) visits even though the negative input is trivial. This is an unconditional sample-count lower bound for this particular method; it is NOT a lower bound on general proof admission or even on the certificate length of an indexed sample. It also does not rule out compression or a completely different verifier.

(c) Source specificity: a generic NP witness for U_d uses a computation of native length N^(d-1) or an explicit tableau of at least comparable size. A standard proof checker pays for that witness/encoding; the new compiler does not shorten it. A conventional PCP has a common immutable proof and cannot be converted into this MAM protocol by revealing its random queries before asking for uncommitted answers. Goldwasser–Sipser/Babai–Moran constant-round conversions [1] have polynomial overhead; without an exact source-scale bound they cannot supply a subcritical exponent. A proof that a public commitment binds a long witness by a short hash cannot be assumed unconditionally. Deterministic commitments that uniquely bind ALL H-bit strings need at least H bits by counting; a source-specific semantic commitment may need less, but must have its own gap proof. RWB's conservative extensions, PMR's local clause accessor and AFC's dual spans are possible structured ingredients, not general commitments.

(d) FCIC/RIDC caution: a robust code evaluator that predicts a local value with advantage does not necessarily give a MAM protocol with this gap for the complete U_d source. Final local transition authentication must hold on every guessed index; testing a random transition can miss a single corrupted final step. The exact universal predicate (4) is sound for every sample only on the independently established gap promise. It does not prove the promise for arbitrary local history proposals.

## 7. Mandatory Williams and resource audit

- **Alternation trading.** Williams's subpolynomial-space SAT lower bound excludes deterministic random-access SAT time n^c with c<2cos(pi/7), on the actual encoded formula length n. Buss–Williams [4], for their positive-space regime 1<c<2, 0<sigma<1, c+sigma<2, exactly characterize their refutations by an ABE-achievable triple (mu,nu,ell) satisfying c*mu*sigma<1 and rho=c(c+ell*sigma)*nu/(c+sigma)<1 (Theorem 9.18). Seed (1,c+sigma-1,1) is Lemma 7.13. Lemma 7.23 composition has mu'=max(mu1,rho1*mu2), 1/nu'=1/((c+sigma)*mu1)+1/(rho1*nu2), ell'=ell2+1, with the stated subsumption/domain rules. Rechecked the primary text including the Theorem 9.18 and seed pages. The 2cos(pi/7) endpoint is a ceiling of their specified subpolynomial-space rules, not a general upper bound on SAT hardness. STMA gives a source-specific alternating matrix, not a complete deterministic SAT algorithm with the requisite simultaneous time and space at n. No new achievable-triple rule or crossing of that ceiling is established; gamma is a separate arbitrary finite collapse exponent on ordinary machines.
- **Algorithm-to-circuit lower bounds.** Williams [5], Thm 1.1: one superpolynomial savings function over 2^v poly(v^k) for all fixed k on general circuits of v inputs and v^k gates in the allowed (co-non)deterministic time implies NEXP not subset P/poly. Thm 1.2: a fixed eta>0 saving 2^((1-eta)v) poly(C) on general C-gate circuits implies a language in E^NP without size 2^(epsilon*v) circuits for some epsilon>0. P=NP supplies those algorithmic premises by a polynomial encoding of Circuit-SAT; E^NP=E under P=NP. The stated circuit lower bounds alone must not be treated as almost-everywhere hardness when comparing against FCIC's infinitely-often circuit easiness. The IHD/FCIC-SU conflict instead uses the separate canonical hard-table construction under collapse with hardness at all sufficiently large lengths. STMA only admits one semantic negative source and supplies no circuit upper bound for all E or NEXP. ACC [6] uses fixed depth, fixed modulus gates and restricted circuit-SAT/easy witnesses, yielding NEXP not subset ACC (and stronger E^NP restricted bounds), not arbitrary Boolean circuit lower bounds. The matrix can be circuitized by the ordinary tape time-to-circuit simulation at cost O(T log T) gates [3]; this is on its complete challenge input, not a small circuit for an arbitrary late strategy. Hardwiring a sample costs its actual encoded bits. No free uniformity or circuit-size transfer.
- **Square-root space and newer improvements.** Williams STOC 2025 [7] gives DTIME(t) subset DSPACE(O(sqrt(t log t))) for t>=actual input length on deterministic multitape machines. Apply only to the deterministic STMA matrix on its full input, giving a separate workspace upper bound, with no simultaneous time guarantee and no reduction of quantified input length. Shalunov CCC 2026 [8] gives O(sqrt(C log C)) space for explicit C-gate circuit evaluation, likewise not admission time or index acquisition. The September 25 OpenAI one-writable-tape preprint [9] claims two-fifths-power space with unrestricted simulation time and polylog-space initial-symbol access; even if valid, it is model restricted and does not yield a simultaneous multitape or SAT speedup. Sibgatullin–Williams December 9 [10] establishes fine-grained RAM completeness for problems including HornSAT, not a generic fast deterministic tape simulation; the sorted nondeterministic trace method is deliberately charged above. Their abstract notes a separate RAM-space simulation claim; it is not relied upon here.
- **Recent circuit/range avoidance.** Ren–Williams July 12 revision [11] establishes near-maximum lower bounds in E^prMA/1, not ordinary E. Chen–Li–Liang June 12, 2026 revision [12] has exponential-time Arthur–Merlin with subexponential advice and a coAM dense-property construction, not a subcritical uniform source protocol in our model. It cannot be imported to establish STMA coverage by dropping advice, promise or quantitative overhead. The public-coin method here is consistent with known AM results, not a new general derandomization.
- **CM, information transfer and same-source ledger.** On the stated streaming deterministic matrix, time (1) and space soft-O(M+B+Q+r+1) hold together; their product is an upper bound on its cumulative bit memory, not an independent lower bound or the CM of the collapsed machine. The RAM trace variant pays the total trace input and sorting space separately. RBC's exclusions beta*(alpha*nu-1)<1 and beta*max(nu-1,eta)<1 require its actual bounded-word same-branch resource envelopes; STMA provides neither a low-CM rejecting branch of every SAT solver nor a short choice stream for it. B bits are a common first commitment, not a proof of small information across all nonlinear proof cuts. SASI's rank equals separate linear-message widths only in its own affine recovery model. Neither proof extraction nor matrix circuitization bounds the description of all computational histories. All source access, construction of the verifier and sample-check code, unary padding, actual query and response bits are charged; existence of sample is enough because it is guessed, whereas efficient generation of the semantic verifier is part of the contract.
- **Relativization, algebrization, natural proofs.** The sample lemma works for any set of good seeds, so it is a black-box semantic counting argument and is not itself a nonrelativizing or nonalgebrizing ingredient. The diagonal plus relative collapse conversion can likewise be formulated relative to an oracle. The unresolved source-gap construction would need to exploit ordinary computation in a way not preserved by relativization/algebrization; a syntactic source encoding, an expander, or algebra alone does not certify this. We make no constructive large property separating unrestricted circuits in the sense of natural proofs [13]. No ETH/SETH, uncharged lookup, advice, or unproved hardness is used.

## 8. Reproducible finite controls (executed)

The following JavaScript exhausts all 256 good sets on an eight-seed XOR group and all 70 distinct four-shift sets. It checks the exact averaged high-gap and simultaneous low-gap tests for this finite example; it does not instantiate the asymptotic expander walk. It also checks the adversarial mask construction for all ordered lists of length 1,2,3. Output: 17,920 set/sample pairs, 2,590 high-gap tests, 2,590 low-gap tests, 0 mismatches, all 70 samples work for the entire low-gap family; 584 lower-bound controls, 0 discrepancies.

```javascript
const pop=x=>{let c=0;while(x){x&=x-1;c++;}return c};
const n=8,k=4,t=Math.ceil(2*k/3);let tests=0,high=0,low=0,bad=0,common=0;
const sets=Array.from({length:1<<n},(_,i)=>i);
const shifts=sets.filter(s=>pop(s)===k).map(s=>Array.from({length:n},(_,i)=>i).filter(i=>s>>i&1));
for(const S of shifts){
  let goodCommon=true;
  for(const G of sets){
    const c=pop(G);let max=0;
    for(let y=0;y<n;y++){
      let h=0;for(const s of S)h+=((G>>(y^s))&1);
      max=Math.max(max,h);
    }
    tests++;
    if(3*c>=2*n){high++;if(max<t)bad++;}
    if(3*c<=n){low++;if(max>=t){bad++;goodCommon=false}}
  }
  if(goodCommon)common++;
}
let lowerChecks=0,lowerFail=0;
for(let m=1;m<=3;m++){
  for(let w=0;w<n**m;w++){
    let v=w,mask=0;
    for(let j=0;j<Math.ceil(2*m/3);j++){
      mask|=1<<(v%n);v=Math.floor(v/n);
    }
    lowerChecks++;if(3*pop(mask)>n)lowerFail++;
  }
}
console.log({tests,high,low,bad,common,shiftSets:shifts.length,lowerChecks,lowerFail});
```

These checks support the finite threshold semantics only; the spectral estimate is proved in Section 3, and no empirical claim about general SAT follows.

## 9. Remaining theorem and concrete next experiment

**Challenge to completing the proof:** prove high gap on the actual U_d positives and low gap on sufficiently many actual C_d positives for a uniform MAM verifier with theta+max(q,tau)=o(d), or derive the weaker common-error contract in Section 5. No general such protocol follows from NP=coNP, P=NP, gap amplification or the existence of an arbitrary proof system. The new compiler removes the specific requirement to store a complete adaptive response strategy; it does not supply a small first commitment or cheap source access. The strongest general alternative remains exact RWB/PMR semantic coverage with EPD, not full-value IDC.

Next experiment: construct a source-bound first commitment for a bounded nondeterministic transition source using conservative extension equations, with a public-coin late response that proves consistency against the *same* committed relation. Test on synchronized nonlinear monitor examples and contradictory shared-bit clauses, then on the PACD source. Prove the actual high/low gap before using this compiler, and charge a genuine fixed-clock decoder and every authentication bit. A source-local construction that retains a small commitment across repeated contraction stages would supply a plausible ordinary-computation-specific ingredient; none is proved yet.

**P versus NP remains open.** The new result is the exact quantified compilation and its resource consequence, not the existence of the required protocol or an independently certified separation.

## References

1. L. Babai and S. Moran, Arthur–Merlin Games: A Randomized Proof System, and a Hierarchy of Complexity Classes, JCSS 36 (1988), 254–276, https://doi.org/10.1016/0022-0000(88)90028-1 ; C. Lautemann, BPP and the Polynomial Hierarchy, IPL 17 (1983), 215–217, https://doi.org/10.1016/0020-0190(83)90044-3.
2. O. Gabber and Z. Galil, Explicit Constructions of Linear-Sized Superconcentrators, JCSS 22 (1981), 407–420, https://doi.org/10.1016/0022-0000(81)90040-4 ; spectral construction and normalization also checked in Hoory, Linial, Wigderson, Expander Graphs and Their Applications, Bull. AMS 43 (2006), §8, https://doi.org/10.1090/S0273-0979-06-01126-8.
3. Y. Gurevich and S. Shelah, Nearly Linear Time, 1989, https://doi.org/10.1007/3-540-51237-3_10 ; N. Pippenger and M. J. Fischer, Relations Among Complexity Measures, JACM 26 (1979), https://doi.org/10.1145/322123.322138.
4. S. Buss and R. Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 24 (2015), Theorem 9.18, Lemmas 7.13 and 7.23, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf.
5. R. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J. Comput. (2013), Thms 1.1–1.2, https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf.
6. R. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 61 (2014), https://doi.org/10.1145/2559903.
7. R. Williams, Simulating Time With Square-Root Space, STOC 2025, https://arxiv.org/abs/2502.17779.
8. Y. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
9. OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space, September 25, 2026 preprint, https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026.
10. D. Sibgatullin and R. Williams, Fine-Grained P-Completeness, ECCC TR26-366, Dec 9, 2026, https://eccc.weizmann.ac.il/report/2026/366/.
11. H. Ren and R. Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, ECCC TR26-118, revision 1, July 12, 2026, https://eccc.weizmann.ac.il/report/2026/118/.
12. L. Chen, J. Li, J. Liang, Maximum Circuit Lower Bounds for Exponential-time Arthur Merlin, ECCC TR24-182, revision 2, June 12, 2026, https://eccc.weizmann.ac.il/report/2024/182/.
13. T. Baker, J. Gill, R. Solovay, Relativizations of the P=?NP Question, SIAM J. Comput. 1975; A. Razborov and S. Rudich, Natural Proofs, JCSS 1997; S. Aaronson and A. Wigderson, Algebrization: A New Barrier in Complexity Theory, ACM TOCT 2009.
