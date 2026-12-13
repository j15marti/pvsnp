# B5 red team: root counterpolicy transposition, without an independent low mode

UTC run identifier 2026-12-13 18:33:52. P versus NP OPEN. New scoped composition and fixed-family negative result. No priority claim for finite-game strategy transposition or the monotone dual-tree diagonal.

## 1. Intake and target

Read AGENTS.md, relevant current README sections, fetched unconditional.txt and inspected relevant entries and tail through U2236. Read original U1886, U1895, U1899, U2003, U2184, U2218, U2223, U2227, U2233, U2235, U2236, U1527. Checked pnp README and recent head 775b6f3760968e72a0b756ecaac5f32da16d3470 (EB4 free residual transport remains open). Targeted review, not full archive certification.

U2233 compresses a counterchallenge at a fixed root tape w via an indexed strategy/refutation. It does NOT supply a compact policy choosing a defeating challenge as w varies. Try that exact extra premise, to remove the independent U2003 low-mode verifier. Do not simply swap universal and existential blocks. The proof below gives an all-input exclusion for the resulting contract and a fixed-family countercontrol on the actual U2184 low family. A high mode on the Q1 family alone does not imply this latter countercontrol.

Original sources:
- U1886 https://github.com/j15marti/pvsnp/blob/ec21be8bec4dd4ca3c4d085fee3ae181e00d3a77/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_225421Z_advice_and_microscopic_query_frontier.md
- U1899 https://github.com/j15marti/pvsnp/blob/a3c1ef17246c4535e2da3efec0a12b6d0091f43f/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-12_233118Z_checkpoint_compression_generator_exclusion.md
- U2003 https://github.com/j15marti/pvsnp/blob/c9383b627f34e2b112f7415454c23f89ac3b1fd7/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_041537Z_hybrid_semantic_challenge_tail_trading.md
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2218 https://github.com/j15marti/pvsnp/blob/99ce38f4184cf7850ee6af72a6a51ebe25490f5e/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_171456Z_dual_counterchallenge_seed_banks.md
- U2233 https://github.com/j15marti/pvsnp/blob/8bcae8654aae93ef0a29397dd69caf21c38e5e8c/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_181810Z_symbolic_counterstrategy_refutation.md
- U1895 https://github.com/j15marti/pvsnp/blob/fa38b9be907c8bbef654ac950b7aff0b001c9f68/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-12_232426Z_certified_smallness_stratified_median.md
- U2235 https://github.com/j15marti/pvsnp/blob/28c5f931f55dce68bc9768466d87da83b2a03eb8/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_183111Z_semantic_cap_density_normalization.md
- U2236 https://github.com/j15marti/pvsnp/blob/535a448e48b92011d1498a027ee8b772ff81edef/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_182919Z_witnessed_interval_seed_acquisition.md
- U2227 https://github.com/j15marti/pvsnp/blob/6ca66fdb67eb4f13b16f988293a6e10e9b291d2d/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_175453Z_smaller_semantic_child_checkpoint.md
- U1527 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md

## 2. Root counterpolicy theorem (unconditional)

Fix ONE ordinary uniform source-bound Sigma3 game for NO of robust existential-first QBF2, on actual physical M-bit input x. Write its normalized, padded predicate as
  G(x) = exists w forall u exists z R(x,w,u,z).
Every string length is physically bounded in advance by the relevant declared cap; R is deterministic and total, including source binding, direct checks, malformed inputs and clock failures. In U2233, u is the full challenge (a,mode,P) with P the indexed symbolic strategy/refutation descriptor; z is the local error index/witness. Assume independent FALSE good-root coverage and soundness of G. No need to implement a low mode.

Let D be a universally chosen bit string of fixed cap H=M^(a+o(1)). A fixed total ordinary deterministic interpreter J(x,D,w) returns an actual padded universal challenge u, with charged time M^(b+o(1)). Include input-specific code, data, all outputs and explicit routing. A malformed D, invalid output or timeout is totalized to a fixed legal u0. Interpreter cannot see z. No free source, proof or oracle access. Suppose for every genuine TRUE x there is at least one D with
  forall w forall z NOT R(x,w,J(x,D,w),z).
This is a COMMON root counterpolicy; it may depend on actual x but must be fixed before w and z. It may use indexed actual source reads in J. It need not be verified separately.

Then NO has the exact ordinary Pi2 verifier
  forall D exists (w,z) R(x,w,J(x,D,w),z).
Completeness on FALSE: the same genuine winning w works against every J output; choose the genuine z afterwards. Soundness on TRUE: choose the stipulated D; no w,z can pass. The universal D may be malicious, but totalization keeps its challenge within the genuine universal domain. No acceptance for an illegal direct check is introduced by transposition.

If the original branch-time exponent is F, the new exponent is
  G = max(F,a,b).
All choice tapes are physically written; decoder and terminal predicate are run once per branch; source access, buffers, malformed and failed work charged. Workspace <= soft-O(branch time) on the same bounded-word random-access realization. A separate deterministic space or circuit-move lower bound is not claimed. If the original game uses a compact challenge D to name a physical P, all required P output bits, code and local compiler costs are included in b and F; pointer alone does not count as an explicit query.

### All-input exclusion

If G<1, then these contracts cannot simultaneously hold on all ordinary robust QBF2. Importantly the transposed NO orientation is Pi2, not Sigma2; FLMV Theorem 2.1 alone is not a proof. Use U1886's length-regular quasi-linear bit-local QBF2 completeness and U1899 Section 2's SAME-POLARITY monotone dual-tree diagonal. Complement the exact Pi2 NO verifier to a Sigma2 TRUE verifier and transfer to every Sigma2QL language at exponent G with polylog overhead. For clarity, reconstruct the same-polarity argument. Choose rational G<eta<1. On physical m-bit inputs encode fixed candidate code e, a prefix p of length at most 2 ceil(m^eta), delimiters and zero padding. For the fixed candidate, normalize its Sigma2 game to two blocks of ceil(m^eta) bits and deterministic capped terminal predicate R_e. Define D_e at a leaf to be the complement of the actual terminal predicate of e on the ROOT source with path p fixed, not on the leaf descriptor. At an internal existential (OR) node D is AND of the candidate's two decisions on same-length child descriptors; at a universal (AND) node use OR. A finite conjunction/disjunction of independent Sigma2 games remains Sigma2: pair the quantifier tapes and combine terminal matrices. Copying and patching the actual child source and capped universal simulation cost quasi-linear time, hence this is one fixed Sigma2QL language D, with e parsed from the source, not a family chosen after the simulator. On the actual code of the purported fast simulator of D, the same-length children are all decided correctly, so induction gives D(root)=NOT D(root). This is U1899's existing diagonal, credited, not a new hierarchy theorem. It also handles the complementary orientation by complementing the construction.

Thus no low verifier exponent e or collapse premise is needed for the exclusion. Example F=.76,a=.85,b=.80 yields G=.85<1 regardless of whether an independent low-mode e<1/.76 exists. The root-policy requirement is additional and unproved. This is an unconditional exclusion of a representation contract, not an unrestricted QBF time lower bound.

### Menus and hitting-list alternatives

If on every genuine FALSE root a source-bound indexed menu of K<=M^(mu+o(1)) candidate w contains one genuinely winning tape, and every menu entry is generated in time M^(d+o(1)) (uniform, total, no oracle), the same two-block transposition can universally write a full table of ONE u_i for each candidate, then existentially choose i,z and generate w_i and access u_i. This is exact: on TRUE choose defeating u_i independently for every entry, on FALSE select the winning index. With physical challenge width M^(v+o(1)), G=max(F,mu+v,d). Charge the entire universal table, but do NOT evaluate every candidate or every local proof in one branch. Invalid slots default to a legal padded w; a fixed cap may pad duplicate entries. If K=0 allow a designated dummy losing tape or enforce K>=1. This is a special case of the policy theorem, not an automatic menu acquisition.

Alternatively for every TRUE x let a list of at most M^(ell+o(1)) genuine u's hit every w (for each w some list entry defeats ALL z). Universally write the list, existentially give w and a separate z for each entry, check every actual predicate. NO iff this passes all lists; exponent at most F+ell, assuming list entries and responses fit the original branch cap. Invalid padded entries default to a legal challenge. This version does not require a cheap index-to-defeating-challenge map, but pays all response checks. For an arbitrary game, a distribution on u that defeats every w with probability >=rho guarantees a list of length O((|w|+1)/rho) by a finite union bound; no random execution and no free list construction claimed. Do not replace the universal list with an existential list, or let z determine the policy.

## 3. Actual fixed U2184 low-family countercontrol

Retain U2184 Section 2 EXACTLY: fixed rational A>1, 0<delta<beta<1, fixed Q0(m,v) decoder, v of length floor(m^delta), M0=m^(1+o(1)). Its tail T(m,v) is the Pi2 complement of the remaining two-block game of selected B_j after B_j's first universal string v is fixed. Q0 FALSE iff T true. Selection j=nu2(m) enumerates (L_j,B_j) pairs; Q0 is a syntactic compiler independent of B_j's actual decisions. No different diagnostic grammar is introduced.

Claim: every fixed ordinary family-sound Pi2 NO verifier V for Q0(m,v), with exponent G<delta on physical M0, misses at least one actual FALSE Q0(m,v) at every sufficiently large m in a positive-density progression. This includes the transposed root-policy verifier under Section 2's caps if its original mode and policy premises are claimed on this entire LOW family. It does not require a low-mode Sigma2 verifier. It does not assert a miss on U2184's length-only Q1 family.

Proof. Choose fixed rational G<eta<delta. For each m let b=ceil(m^eta). Normalize V into a two-block Pi2 game (universal then existential) with b bits each, deterministic total terminal matrix. Uniform simulation overhead and original source-bit access via Q0 polylog decoder fit m^eta with slack for V's fixed code; alternatively cap terminal at b polylog. Define valid v_p as fixed-length v of floor(m^delta) bits encoding path length and path p of <=2b bits, with zero padding. At leaves define D_m(v_p)=NOT terminal_V(m,v_empty,p), using actual ROOT descriptor. At internal universal (AND) nodes D_m is OR of the two V(m,v_child) decisions, at existential (OR) nodes AND. Both OR and AND of two independent Pi2 games remain Pi2. Pair their tapes with independent coordinates; use the same actual m and Q0 source generator, with each child fixed before its corresponding game. Malformed descriptors get a fixed value. Copying/patching entire v if necessary costs soft-O(m^delta); source-bit calls are paid via the fixed virtual Q0 decoder. Fixed B uses first universal v and then the complement of D_m(v), a Sigma2 tail, so B is Pi3. Its total branch cost soft-O(m^delta+m^eta) fits m^beta; first string is exactly floor(m^delta). Let j index (any dummy low code,B). On nu2(m)=j for all sufficiently large m, U2184's T(m,v)=D_m(v), including every valid descendant v_p. There is no semantic recursion in generation of the Q0 bit: B is only encoded syntactically by that compiler; B's actual bounded computation is what the formula represents.

If V were correct on every descriptor at this m, D_m(v)=V(m,v). Induct from leaves to root: D_m(v_p) is the complement of the actual V(m,v_empty) game subtree with prefix p. Thus D_m(v_empty)=NOT V(m,v_empty), impossible. By soundness some actual FALSE Q0 at that m is missed. Progression density 2^(-j-1). No claim of a common missed descriptor for all V, nor of efficient miss acquisition. QED.

For example U2184's A=1.21,beta=.98,delta=.61 accommodates G=.60 with strict gap. All descriptor copying is allowed in the *native diagonal* at m^.61, not treated as free within the proposed verifier at m^.60. Larger G=.85 is not excluded by this particular delta=.61 low-family argument, though excluded by the ALL-input theorem. A descriptor-free or length-only Q1 high mode alone does not furnish the Q0 premise, and its raw lift must be proved separately.

## 4. Acquisition attempt and countercontrols

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial implementations of all finitely many needed PH languages before selecting exponents. On an explicit input x and a candidate w that is losing, the relation selecting a defeating u satisfying forall z NOT R is fixed-PH with polynomial balance. Prefix search under collapse can find u, and hardwiring x into the search computation gives an ordinary polynomial-size circuit mapping w to u. This only proves QUALITATIVE existence of a policy. Its physical size and evaluation time can have arbitrary fixed exponent in M; the relation may access the entire raw source. Even on short descriptor-aware sources a padded runtime or choice cap appears in the evaluation input scale, so a fixed but unknown polynomial exponent can erase the margin. No inference of subcritical a,b, compact U2233 refutations or exact #SAT from collapse. END MARKED CONTRADICTION.

Countercontrols:
1. R(w,u,z)=[w!=u] on bits (z dummy) has no winning w, but for every constant u some w passes. A policy u=w defeats all. Merely moving the original universal challenge before w is unsound.
2. A valid P per w is NOT one physically small program for all P. For arbitrary row-badness relation, take the unique defeating challenge u=truth_table(w), with arbitrary table, so descriptions of general policy families need not be small by counting. This is a combinatorial interface control, not a circuit lower bound for the actual U2184 source compiler. The exact fixed-family theorem above supplies the relevant diagnostic control.
3. A decoder using z to produce u is not legal transposition; on an original good row R(u,z)=[u=z], it can choose u=NOT z and fabricate failure.
4. A guessed proof of an unrelated UNSAT CNF is not a defeating challenge. U2233 actual pinned source compiler, local exact gate and axiom checks, acyclicity and proof soundness remain required.
5. A root menu need not contain a genuinely winning w even when a high verifier accepts; incomplete menus only verify their restricted predicate. The direct U2184 theorem needs whole low-family soundness and coverage.
6. One cannot use FLMV 2.1 alone for same polarity, or silently use a reduction of a sublinear computation at a size smaller than its actual arbitrary source. U1899's same-length construction avoids both issues.

Executed Python exact tests: 256 Boolean 2x2x2 matrices, full policy transposition 256 checks, 18 false admissions with only constant policies, 768 menu checks and 768 hitting-list checks; 15,360 dual-subtree complement comparisons over all 256 leaf assignments for each of four two-block gate patterns at depth 3, no root fixed points. These are finite logical controls, not implementation of the full QBF source compiler.

Reproduction core:
    from itertools import product
    for raw in product((0,1),repeat=8):
        A=[[any(raw[4*w+2*u+z] for z in range(2)) for u in range(2)] for w in range(2)]
        orig=any(all(row) for row in A)
        assert orig==all(any(A[w][P[w]] for w in range(2)) for P in product(range(2),repeat=2))
        for W in [(0,),(1,),(0,1)]:
            assert any(all(A[w]) for w in W)==all(any(A[w][u] for w,u in zip(W,v)) for v in product(range(2),repeat=len(W)))
        for U in [(0,),(1,),(0,1)]:
            assert all(any(not A[w][u] for u in U) for w in range(2))== (not any(all(A[w][u] for u in U) for w in range(2)))
    for gates in [(all,any,any),(all,all,any),(any,all,all),(any,any,all)]:
        for vals in product((False,True),repeat=8):
            def ev(p,flip=False):
                if len(p)==3:
                    v=vals[int(p,2)];return not v if flip else v
                g=gates[len(p)]
                if flip:g=any if g is all else all
                return g(ev(p+b,flip) for b in ('0','1'))
            for k in range(4):
                for p in product('01',repeat=k):
                    p=''.join(p); assert ev(p,True)==(not ev(p))
            assert ev('')!=ev('',True)

## 5. Cross-spine ranking and next smallest target

1 CAS: highest priority, derive actual source-bound high-mode FALSE good-root coverage and a common TRUE root counterpolicy with G=max(F,a,b)<1, or retain U2003 independent modes with max(1,E)F<1. On actual U2184 low family G<delta already impossible. New result removes quantitative low-mode requirement if this additional policy exists. It is not a proof that such a policy exists. U2233's per-w proof mode on the calibration flag slice is not a full source-specific acquisition theorem. Prioritize the actual missed diagnostic progression: determine whether source-authenticated symbolic strategies/refutations for varying w can be generated by a common indexed policy with one evaluated record within the cap, or find a certified complementary fallback. Generic shared label caches ruled out in U2223's interface.
2 LSC: U1895's exact stratified median upper bound uses polynomially many short fixed Sigma3 queries, charged packed predictions and final output; U2236 additionally gives witnessed interval median queries at Sigma2 with separately charged bank acquisition in fixed PH. Under a marked P=NP contradiction all fixed short calls can be eliminated at additive poly(n) cost, preserving O(N) word work and poly(n) writable bits; no exact counting. Need ordinary unrestricted streaming lower bound in that model, not rank/state floors. U2235 strengthens dense stream mass to clipped actual gate complexity, but does not establish distinctness, decision essentiality or controller existence. No new lower bound from these.
3 ABRM/PACD: U1527's canonical coverage condition counts distinct original x on actual self-prefix and requires alpha(d)+(gamma-1)lambda(d)<d-1. U2227 gives a valid scoped two-scale checkpoint alternative for VHB, not actual final canonical coverage. Keep native clock and physical child queries charged; do not infer unrestricted SAT lower bounds.

Primary literature: FLMV https://lance.fortnow.com/papers/files/tst.pdf visually verified printed pp5,27, proof of Theorem 2.1 and Corollary 7.12; 7.11 printed antecedent typo, proof and corollary govern. Opposite-polarity hierarchy used for U2003, not same-polarity endpoint here. U1899's same-length monotone dual-tree proof checked directly. Williams https://www.cs.cmu.edu/~ryanw/automated-lbs-full.pdf Theorem 2.2 explicitly complementary; no use of an unsupported same-polarity interpretation. MMW https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf Theorem 1.2 and Section 4 decision vs function oracle; Chen et al https://doi.org/10.4230/LIPIcs.ITCS.2020.70 locality distinction. Same-polarity construction credited to U1899 and classical monotone diagonal. No new hierarchy theorem or literature-priority claim.

Barrier audit: finite-game transposition itself relativizes with matched access and totalization. The ordinary bit-local source reduction cannot silently absorb arbitrary oracle calls or algebraic extension gates. No demonstrated bypass of relativization, natural proofs or algebrization. No large constructive natural property or cryptographic assumption used. New exclusion relies on actual uniform all-input coverage, actual physical choice tapes and interpreter costs. No proof of P=NP or P!=NP.