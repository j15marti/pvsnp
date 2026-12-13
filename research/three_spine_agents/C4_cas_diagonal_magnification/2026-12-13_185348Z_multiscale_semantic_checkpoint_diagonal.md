# C4: Finite-depth choice-free semantic checkpoint diagonal on the unchanged VHB language
UTC identifier 2026-12-13 18:53:48. P versus NP OPEN. Scoped unconditional extension of U2227; no priority claim for alternation trading or hierarchy methods.

## 1. Intake and precise target
Read AGENTS.md, targeted current README, registry entries and tail through U2240; original U0028 Library manuscript Part I sections 1–4, U0465, U0341–42, U1527, U1564–66, U1580–81, U0431, U2182, U2227 and peer U2228/U2238. Checked pnp README and GPB-1/2 (explicit guarded path banking, not a general canonical contraction). Targeted review, not archive-wide recertification. U2227's one-split local semantic test excludes gamma/r below phi at subpower space. Its missing child can itself be represented by a finite hierarchy of source-authenticated local tests. Can we amplify the exclusion without changing the fixed PH language, assuming compact choices, or assuming all child tests are cheap? The following proves a hard-instance disjunction at fixed finite depth. It does not construct cheap ABRM coverage.

Sources:
- U0028 https://chatgpt.com/library?file_id=libfile_bb24725bda588191b16eeb4044274a6a&account_id=personal
- U0465 https://github.com/j15marti/pvsnp/blob/main/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md
- U0341–42 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md
- U1527 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md
- U1564–66 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_affine_order_and_exact_source_clocks.md
- U1580–81 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_bidirectional_time_space_squeeze.md
- U0431 https://github.com/j15marti/pvsnp/blob/main/research/time_indexing_agents/04_resource_barriers/2026-12-11_0042Z_rejecting_branch_CM_and_choice_tradeoff.md (only complete-configuration path gluing, no RAM-to-deterministic transfer).
- U2182 https://github.com/j15marti/pvsnp/blob/2aba9d0a99cf6881e57ce51a816d4955bbcd5960/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_145631Z_sparse_hardbit_padding_floor.md
- U2227 https://github.com/j15marti/pvsnp/blob/6ca66fdb67eb4f13b16f988293a6e10e9b291d2d/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_175453Z_smaller_semantic_child_checkpoint.md
- U2228 https://github.com/j15marti/pvsnp/blob/d22808784350950f211cccf57db8454401f11b64/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_175631Z_all_order_boolean_zero_sumcheck.md
- U2238 https://github.com/j15marti/pvsnp/blob/19d0111d8af15771ecb0e2cf8803fcaf374068af/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_183352Z_root_counterpolicy_transposition.md
- pnp GPB https://github.com/j15marti/pnp/blob/1d3c71d4795c3e0293e15247aafa684e9595044a/research/agents/nonrelativizing/2026-12-05_0216Z_STRATEGY_DAG_GUARDED_PATH_BANK.md

## 2. Multiscale theorem (unconditional)
Fix balanced integer root r>1 and the precise literal length-prefixed VHB_R encoding of U2227. Its physical tuple consists of machine code A, literal prefix u, binary native length, binary caps U,S,B, three unary roots, and row. Caps satisfy U<=K_T^r,S<=K_S^r,B<=K_B^r. M is the least power of two >=16(B+1), native rows are actual u||zeros||binary row, and the bit question is whether the last bit of the lexicographically first word at Hamming distance at least M/4 from EVERY bounded existential prediction vector is zero. This is one unchanged language in Sigma4P intersect Pi4P. On row-independent candidates, this last-bit question is YES iff every B-bit advice has an accepting candidate branch: if any predictor is constant zero the lex first eligible word ends in one (0^(3M/4)1^(M/4), even if constant one also occurs); if all predictors are one, the all-zero word is eligible.

Fix integer m>=1 (number of checkpoint splits including the outer split). For a correct ordinary existential recognizer E of this language, let gamma>=r, sigma>=0 and c=gamma/r. Then infinitely many genuine YES queries of physical length P have no accepting branch simultaneously using P^(gamma+o(1)) time and P^(sigma+o(1)) visited work bits if
  sigma < c^(-m),
  gamma + m*sigma < r * sum_{i=0}^m c^(-i).                       (1)
More precisely, one fixed outer candidate and literal prefix for r,m independent of E produces a recurring progression of root queries Q_n of length n^(1+o(1)); the hard positive is either Q_n or an actually specified descendant at one of m smaller growing physical scales n^(p_i+o(1)), 1=p_0>p_1>...>p_m>0. Every descendant concerns a segment of E on the SAME actual Q_n. No need for compact choice circuits or a uniform time bound on E's other branches. No efficient search for the hard descendant is claimed.

For m=1 this recovers U2227. At sigma=0, for every c in [1,2), a fixed finite m gives (1), since for c>1 the limiting sum is c/(c-1)>c. For gamma<r use monotonicity with gamma replaced by r at subpower space. Thus no correct existential recognizer has all genuine positive inputs covered by accepting branches of subpower space and P^(2r-epsilon) time, for any fixed epsilon>0. This is a scaled lower bound for VHB, NOT for SAT, and no literature priority claim.

## 3. Strict allocation proof
Choose rational Gamma>gamma, Sigma>sigma and 1=p_0>...>p_m>0, with
  Gamma*p_(i+1)<r*p_i (i<m), Sigma<p_m,
  Gamma< sum_{i=0}^{m-1}(r*p_i-Sigma)+r*p_m.
They exist by (1), continuity and choosing p_i just below (r/Gamma)^i in geometric progression; strict slack also ensures p_i decreasing even when c=1. All capacities positive because r>1 and p_i>=p_m>Sigma. Allocate positive rational beta_0,...,beta_(m-1),ell with sum Gamma and
  beta_i+Sigma<r*p_i, ell<r*p_m.
For example multiply every capacity by the same ratio Gamma/sum capacities. Fix all these exponents, the code E and m BEFORE the n-limit. Set K_i=ceil(n^beta_i) and L_m=ceil(n^ell), L_i=K_i L_(i+1) for i=m-1 down to 0. Hence L_0=n^(Gamma+o(1)). Complete configuration width w=soft-O(n^Sigma) includes all work contents in bounded symmetric windows, head positions, finite state, input position and counters; absorbing halts permit exact padded lengths. Root's genuine accepting branch within the target caps fits L_0 and w for all sufficiently large n, because Gamma>gamma and Sigma>sigma. No change in E's code or physical input.

Example r=4,gamma=7,sigma=.1,m=2, Gamma=7.02,Sigma=.11,p_1=.56,p_2=.31,beta_0=3.80,beta_1=2.08,ell=1.14. Bank exponents 3.91 and 2.19, child evaluation exponents 3.9312 and 2.1762; native caps 4 and 2.24, leaf cap 1.24. All strict. U2227 cannot exclude this profile.

## 4. Actual finite-depth compiler and induction
Use the fixed length selector v2(n) of U2227 to choose E and rational resource tuple; each tuple occurs on an infinite progression. Fixed outer A_* (depending only on r,m) reads its own code from a literal source header containing an eligible prefix and self-delimited code A_*; it counts and scans its actual n-bit zero-gap row, then ignores row. Root Q_n is exactly (A_*,u,n,n^r,n^r,n^r,1^n,1^n,1^n,last row). Its ordinary physical length is soft-O(n) and at least n. On the selected progression all fields have an exact literal-run descriptor of size O(log n) with fixed-code constants. Every bit, delimiter and endmarker of the actual Q_n can be accessed by binary comparisons with polylog n work; no source-bit oracle. Every query below explicitly contains this descriptor, E code and actual selected endpoint data, not a replacement computation on a shorter input.

Define finite fixed candidate interpreters J_m,...,J_1 bottom-up, one per level. At level i>=1 a query Q_i contains literal seed with E code, root descriptor, full start and end configurations, schedule and root work-window bound. Native source length is chosen to contain this literal seed plus the diagnostic tail, soft-O(w+log n); scan it at that actual length, not n. Physically emit unary roots ceil(n^p_i) (padding roots upward permitted) and caps U_i=S_i=ceil(n^p_i)^r. Query length is n^(p_i+o(1)); advice B_i is enough for the indicated explicit bank or choice word, padded only by charged bits if necessary. All child construction, exact integer powers, rational exponent rounding, and malformed checks are paid. Use fixed common tape model, fixed E on each progression, quasilinear overhead for bounded simulation and explicit sequential tape movement.

Leaf i=m: advice is an L_m-step transition-label string, B_m=O_E(L_m); deterministic J_m accepts exactly when that string fails to describe a legal path within the root work windows between the actual endpoints on the physical Q_n. Restore start, execute each selected transition using exact literal-run input accessor, reject valid path, accept invalid path, compare full endpoint. Time and space <=soft-O(w+L_m+log n), strictly below cap by Sigma<p_m and ell<r*p_m. The last-bit query is genuinely YES iff no such path exists.

Internal i=1,...,m-1: advice is K_i+1 complete checkpoints for the specified L_i-step segment; root i=0 uses an initial checkpoint and accepting final endpoint for E on Q_n. A candidate nondeterministically selects one syntax/endpoint defect or adjacent link. Invalid selected indices reject. Scan only the necessary advice prefix sequentially, retaining selected checkpoints; can scan whole used bank within the bound. Unused suffix ignored. If a selected record or required endpoint is invalid accept defect. Otherwise form the actual level i+1 query for that adjacent pair, and run the SAME ordinary E code on it, with branch clock ceil(|Q_(i+1)|^Gamma) and visited work cap ceil(|Q_(i+1)|^Sigma), accepting only a genuine accepting halt. Timeout/overflow/rejection is NOT a defect certificate. No recursive oracle semantics; each E execution is just bounded ordinary code. J_i has a fixed next-level interpreter in its compiler; depth is fixed, not an input-controlled change in language membership.

Every internal candidate on every branch, including failed checks, has
  T_i=soft-O(n_i+K_i*w+|Q_(i+1)|+|Q_(i+1)|^Gamma),
  S_i=soft-O(w+polylog n+|Q_(i+1)|+|Q_(i+1)|^Sigma).
Here n_0=n, n_i=soft-O(w+log n) for i>0. For i=0 the actual source scan may use n steps, strictly below r. At i>0 scanning is below r*p_i. Bank size and time fit because beta_i+Sigma<r*p_i. Child construction and simulation fit because Gamma*p_(i+1)<r*p_i, Gamma>=r>1; space fits since Sigma<p_m and p_(i+1)<p_i, and p_(i+1)*Sigma<r*p_i. Work windows and counters included, and visited workspace no greater than time plus initialization. All caps include actual advice movement, not free random access. CM_work (cumulative writable-bit rounds) <= T_i max(1,S_i) on that same implementation, with no separate circuit-move lower bound. E has no additional free advice; if it did, full common immutable identity and position would be needed at every join.

Induct from the leaves: a real legal segment implies the associated query is NO. Indeed choose its true checkpoint bank; each child link has a legal path, hence by induction child query is NO, and E soundness prevents any accepting defect check, regardless of clock. Thus the bank yields constant-zero predictor. Conversely if a legal segment is absent and its query is NO, some bank lacks a detected defect; it has valid endpoints/syntax but some impossible adjacent segment (otherwise full-state gluing gives a real path). For that actual child, either it is YES with no capped accepting E branch (hard child), or it is NO and absent, permitting descent. At depth m absence is exactly YES. If an absent segment has YES query already, it is hard provided it was selected from a parent's undetected link. This proof does NOT assume that missing legal paths imply internal query YES without accounting for a hard descendant.

Root: if E has any genuine accepting branch in the declared padded horizon/windows, a true bank survives, hence VHB(Q_n)=NO, contradicting soundness of that same E branch. Therefore no such branch exists. If Q_n is YES, it is hard. Otherwise its undetected bank has an impossible adjacent link; descend as above, ending at a hard positive query at some level <=m. This is an existence argument over advice, not a polynomial-time bank-finding algorithm. Each level's length tends to infinity; infinitely many distinct genuine positive hard queries result. Their strict slack excludes the original exponents gamma,sigma on the same accepting branch.

## 5. Adversarial checks and exact tests
One undetected impossible link can cause a negative internal query, so claiming all absent segments have YES queries is false. Complete endpoints cannot be replaced by projected state; independent local histories may demand incompatible hidden data. A child containing an arbitrary uncompressed raw input could have length >=n; the exact root literal-run descriptor is indispensable. Changing E per level without a common actual correctness and cap contract is not this theorem. No way to let m grow with n without redoing code, clock, slack and source accounting; the limit 2r is obtained via fixed m for each strict profile, not an infinite computation. There is no universal guaranteed contraction of genuine arbitrary source computation.

Executed finite audit: enumerated abstract two-bank/two-link states through three levels (106,1696,1696 cases), checking soundness and absence => cheap acceptance or hard descendant, with every legal/certified/uncertified leaf option. Exact rational exponent allocation verified 5634 strict profiles (r=2..8, gamma in quarter steps from r to <2r, sigma in twentieths 0..1, m=1..5); 609 profiles counted with multiplicity by depth outside the one-split region. Zero discrepancies. Code:
    from fractions import Fraction as F
    from itertools import product
    states=[(1,0,0,0),(0,1,0,1),(0,1,1,0)]
    for depth in range(1,4):
        out=set(); cases=0
        for ch in product(states,repeat=4):
            f=any(ch[2*i][0] and ch[2*i+1][0] for i in range(2))
            y=all(ch[2*i][2] or ch[2*i+1][2] for i in range(2))
            assert not(f and y)
            for a in range(1+int(y)):
                h=(y and not a) or any(x[3] for x in ch)
                assert f or a or h
                out.add((int(f),int(y),a,int(h))); cases+=1
        print(depth,cases); states=sorted(out)
    count=new=0
    for r in range(2,9):
      for g4 in range(4*r,8*r):
        g=F(g4,4); c=g/r
        for s20 in range(21):
          s=F(s20,20)
          for m in range(1,6):
            if not(s<c**(-m) and g<r*sum(c**(-i) for i in range(m+1))-m*s):continue
            eps=F(1,2)
            while True:
              G=g+eps; S=s+eps; cc=G/r
              p=[(1/cc-eps)**i for i in range(m+1)]
              cap=[r*p[i]-S for i in range(m)]+[r*p[m]]
              if 1/cc>eps and S<p[m] and min(cap)>0 and G<sum(cap):break
              eps/=2
            cuts=[G*x/sum(cap) for x in cap]
            assert sum(cuts)==G and all(0<x<y for x,y in zip(cuts,cap))
            assert all(G*p[i+1]<r*p[i] for i in range(m))
            count+=1
            if m>1 and not(s<1/c and g<r+r/c-s):new+=1
    assert (count,new)==(5634,609)
Finite logical and arithmetic checks, not native performance or formal certification.

## 6. Closure attempt and next smallest target
MARKED CONTRADICTION: assume P=NP. Fix r and actual ordinary polynomial E for VHB_R before selecting m and resource parameters. If E had subpower writable space and gamma<2r, the theorem would contradict correctness; however neither constraint follows from the collapse. Increasing r changes the fixed language and its unknown polynomial evaluator. Original ABRM with fixed explicit Circuit-UNSAT exponent gamma_UNSAT still needs alpha(d)+(gamma_UNSAT-1)lambda(d)<d-1 and independent actual canonical coverage. The new theorem gives no such coverage or exponent upper bound. END MARKED CONTRADICTION.

Next smallest target: independently obtain a source-authenticated complementary decision mode for actual final-verifier source obligations, with a strict original-scale residual moment bound for BOTH parent and all genuinely required local semantic children. Do not count an unproved leaf-admission property as free or inherit a polynomial exponent from a different language. Send this finite-depth exclusion to CAS: recursive child fallback must cover negative/nonadmitted parents and all actual derived positive children; a parent-only resource guarantee is insufficient. The syntactic bounded simulations and gluing are compatible with consistently relativized computation if query tapes and oracle transitions are charged; no nonrelativizing or nonalgebrizing advance is claimed. No useful-large circuit property against general P/poly is constructed, so the Natural Proofs issue is not resolved by this diagonal. No ETH/SETH, cryptography, #SAT or free oracle.

Primary literature inspected: Fortnow–Lipton–van Melkebeek–Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf (Theorems 2.1–2.2 and 7.11/Corollary 7.12, page 27 verified visually); Ryan Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, https://people.csail.mit.edu/rrw/automated-lbs.pdf (Section 5, p.21 inspected). Those general lower bounds and model hypotheses are distinct from this specific padded VHB hierarchy; no stronger general SAT bound claimed. Baker–Gill–Solovay DOI 10.1137/0204037 and Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf for barrier audit; Razborov–Rudich Natural Proofs DOI 10.1006/jcss.1997.1494. 
