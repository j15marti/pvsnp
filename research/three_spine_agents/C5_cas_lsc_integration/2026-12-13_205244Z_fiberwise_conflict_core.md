# C5: Fiberwise directional gluing through a bijunctive conflict core
UTC iteration identifier 2026-12-13 20:52:44. P versus NP OPEN. Scoped unconditional verifier implication, not a claim of priority for majority closure, implication graphs, or local consistency.

## 1. Intake and actual target
Read AGENTS.md, relevant current README, unconditional.txt through U2271 (targeted entries), original U0028 p2 and U1481–84 pp2–4 from library, original U1455/U1458, U1499/U1527/U1552, U2003/U2184/U2257/U2260/U2268/U2271/U1829, pnp README and U1063. Other U1451–59 and U1485–88 reviewed in registry, not all originals recertified. U2270/U2269 reviewed in registry. No archive-wide certification. U2260 provides the actual low-only frozen-tail target; U2271 glues arbitrary local SAT witnesses if opposite unsafe directions never occur across different blocks. This run allows such conflicts inside a small shared core and also allows conflicts OUTSIDE the core if they occur in incompatible core fibers. The verifier needs no selected core assignment after the universal challenge and no explicit global 2-CNF or running-intersection tree. This is a complementary sound mode, not acquisition of H or universal coverage.

Sources:
- U0028 https://chatgpt.com/library?file_id=libfile_bb24725bda588191b16eeb4044274a6a&account_id=personal
- U1481–84 https://chatgpt.com/library?file_id=libfile_d64ed2fb5e78819186a4316054845c7d&account_id=personal
- U1455 https://github.com/j15marti/pvsnp/blob/main/latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/index/index_section.tex
- U1458 https://github.com/j15marti/pvsnp/blob/main/latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/resource/resource_accounting.tex
- U1499 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1957Z_relational_affine_hash_monoid.md
- U1527 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md
- U1552 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_2100Z_static_key_symbolic_span.md
- U1829 https://github.com/j15marti/pvsnp/blob/a613d167b769cb85d2edd4be5448402c8d723823/research/three_spine_agents/C1_resource_contraction/2026-12-12_163628Z_bijunctive_adhesion_envelope.md
- U2003 https://github.com/j15marti/pvsnp/blob/c9383b627f34e2b112f7415454c23f89ac3b1fd7/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_041537Z_hybrid_semantic_challenge_tail_trading.md
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged channels only, no unproved original-scale shrinker).
Primary literature: Aspvall, Plass, Tarjan, IPL 1979, Theorem 1, p122 image verified, https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math268_2007WS/2SAT.pdf ; Schaefer STOC 1978 https://doi.org/10.1145/800133.804350 (abstract retrieved, PDF open failed); Jeavons, Cohen, Gyssens, JACM 44:527–548 (1997), https://ora.ox.ac.uk/objects/uuid%3A6e1f3e37-2a7a-4342-9932-0d6605ff01d4 (bibliographic record); FLMV Corollary 7.12 printed p27 image verified https://lance.fortnow.com/papers/files/tst.pdf (avoid reversed printed 7.11 antecedent). Majority lemma reproved below. No ETH/SETH, cryptographic hardness, or free oracle.

## 2. Fiberwise conflict-core gluing theorem (unconditional)
Let F be a finite conjunction of explicit Boolean blocks F_i with actual shared variable IDs. A consistent optional pin restriction is allowed; work with the restricted blocks, no empty false clause dropped. Let K be a set of unpinned core variable IDs, S_i=scope(F_i) intersect K. Let R_i be the projection of satisfying assignments of F_i onto S_i. Assume every F_i is satisfiable. For a local satisfying assignment a and x outside K, say (a,x,b) is unsafe when flipping x to b makes F_i false (absent x has no unsafe direction).

Condition C: there do not exist distinct blocks i,j, x outside K, and satisfying local assignments a_i,a_j agreeing on S_i intersect S_j with opposite unsafe directions (a_i,x,0) and (a_j,x,1). Either order is allowed. Condition C is FIBERWISE: opposite directions witnessed in incompatible core contexts do not count.

Then SAT(F) iff the family of projected relations R_i has a common assignment to K. Necessity holds without C. For sufficiency fix a compatible assignment w to K and restrict every block to w's local values. Each fiber is nonempty. If two distinct fibers had opposite unsafe directions, the witnessing original assignments would agree on their common core scope, violating C. Apply U2271 within these fibers: for each noncore variable, if a direction is safe in all fibers choose that bit. Otherwise both unsafe directions must occur in one unique owner block, with both directions safe in every other block; choose its value from one chosen local witness of that owner. All local witnesses can be changed one variable at a time to these targets, preserving satisfaction because each changed value is safe for EVERY satisfying assignment of that fiber. Glue by exact IDs. This proof is existential, not a free algorithm to produce those witnesses.

If additionally each R_i is majority-closed, its strongest unary/binary clause hull equals R_i. Proof: necessity clear. If a candidate tuple has each unary and binary restriction realized in R_i, induct on number of coordinates in a subset. For a subset of size >=3, choose three tuples realizing it except possibly one of three distinct coordinates (by induction); their coordinatewise majority realizes the entire subset. Closure completes the induction, including empty/nonempty and unary cases. Consequently the global core problem is exactly a 2-CNF H whose clauses are ALL genuine local unary and binary consequences on S_i, even if this graph is virtual. Units are duplicate-literal clauses. By the standard implication graph theorem, H is UNSAT iff a literal and its complement are mutually reachable. If |K|=R>0, each direction has a simple path of at most 2R-1 edges. No assumption on overlap tree, no need to recover all private witnesses or select w. With K empty all local SAT and condition C suffice. This is a refinement of U2271 plus a classical majority projection, distinct from U1829's paid bag-tree upper-hull algorithm.

## 3. Charged exact partial Sigma2 admission for the actual U2260 frozen tail
Keep the fixed U2184 pair Q0(m,v), Q1(m), physical scales M0=m^(1+o(1)), M=m^(A+o(1)), descriptor |v|=floor(m^delta), 0<delta<beta<1<A. Fix an actual ordinary family-sound high Sigma3 NO H=exists v forall u exists z R_H(m,v,u,z), with time f, first tape kappa, universal tape alpha<=f, Af<beta, A*kappa<delta. B is its exact Pi3 complement with original padding convention. Use the ordinary indexed Cook-Levin CNF for the actual frozen R_H as in U2271 (fixed polynomial clock after H; local records contain authentic IDs and initial v,u, source semantics; no arbitrary formula substitution). Use a fixed partition into addressed blocks of all clause records. The full virtual CNF may be polynomially larger than M; a pointer is not a physical SAT query. Local block generation includes all actual source reads and timeouts; no omitted clauses. Any optional pins must be generated uniformly before challenge and exact pairwise occurrence agreement checked as in U2271; omitted below, or pay their full cost.

One common low-only certificate c with <=M^(r+o(1)) bits is chosen BEFORE u. One fixed total deterministic generator G(m,v,c,u) emits a sorted distinct core ID list K of length R<=M^(rho+o(1)), with complete setup and generation time <=M^(g+o(1)), including reading c as needed, validation, allocation, all output. Every ID and block address uses O(log M) bits for fixed polynomial compiler; allow harmless extra core IDs. Local selected block length, pin augmentation, full local assignments and all physical SAT query encoding lengths <=M^(j+o(1)); generation and local deterministic scans/sorting/matching cost <=M^(a+o(1)), taking a>=j. Use one fixed ordinary deterministic exact SAT algorithm on explicit strings with time <=L^(p+o(1)), p>=1. This is an actual algorithm, not a free decision primitive; brute force is not assumed polynomial. When the theorem is invoked under collapse the actual p is fixed before selecting j and other fractional exponents. Setup G and local routines see the identical m,v,c,u, never the later challenge as a parameter to G. Physical caps totalized on arbitrary c,u and failed work.

Define a Sigma2 game exists c forall (u, tag, challenge) with deterministic matrix. Mandatory setup/list legality checked on EVERY branch. Challenge types:
1. Local nonemptiness: a real selected block must be SAT, by the ordinary exact checker.
2. Fiberwise conflict: select distinct actual blocks, shared noncore ID x, and two complete local assignments. If both satisfy their actual blocks and agree on overlapping core IDs, reject if their opposite flips both fail. Otherwise pass. Authenticate IDs, signs and pins, using actual blocks, not guesses.
3. Majority: choose one real block and three complete local satisfying assignments. Construct their majority on that block's actual core IDs. Run exact SAT of the same block pinned to those bits; reject if UNSAT. Non-satisfying supplied tuples are harmless. This tests the projected relation rather than all private variables; no private majority assumption.
4. Mutual reachability: choose x in K, two paths from x to NOT x and back, each of length at most 2R-1, and for EVERY directed edge a real block ID witnessing that implication. Check endpoints, membership, syntax, and for edge a_lit -> b_lit require the selected actual block contains both corresponding core IDs and entails NOT a_lit OR b_lit. Entailment is checked by exact UNSAT of that actual block with pins a_lit true, b_lit false. For a unit edge use one variable. Reject iff the complete legal pair of paths has EVERY edge entailed. If a legal path has an invalid edge implication, accept that challenge; all its selected real blocks must still be generated within caps. Invalid optional index/assignment may pass only after mandatory checks, but failed generation/timeout of a genuinely selected real object always rejects. When R=0 omit path challenge.

For a fixed u, passing all tags establishes all conditions of Section 2, and the absence of a contradictory pair of paths. Therefore exists z R_H is true. Sound for every admitted v and arbitrary c. Completeness on a winning v is guaranteed if there exists ONE c chosen before u for which every actual u admits the stated capped generated core, all blocks are locally SAT, condition C holds and projections are majority-closed. No negative countercover on losing v is needed; no separate selected core assignment or separate global implication graph construction. If extra pin restriction is used it must preserve at least one solution on covered challenges. For arbitrary u, the core itself may differ. This is actual coverage of frozen-tail challenges, NOT a proof that such c exists.

Charged bound with all data on original scale:
 q=max(r,alpha,g,rho+max(a,p*j)).
Path tape length O(R log M), each of O(R) selected edges costs generation plus exact local SAT evaluation; all failures paid. Other challenge costs no larger (R+1 in place of R). Local assignments physically universally guessed; no further alternation. Peak S<=M^(s+o(1)), s=max(r,alpha,g,rho,a,p*j) by serial reuse of query buffers and conservative time-bounded workspace of actual routines. T<=M^(q+o(1)), CM<=M^(q+s+o(1)) for the same alternating branch including physical choice tapes (CM=sum_t(1+live writable bits)). This is not a deterministic FLMV T/S crossing or circuit moves. Source and immutable v are read-only with their accesses paid, physical v input/copy cost m^delta counted at low scale. Bounded-word O(log M), dense storage or standard charged polylog simulation; no independent resource minima.

U2260 transfer: construct fixed L accepting only the actual B code and this low game. Then e=max(delta,A*q). Reject off the selected B code; on it soundness holds on all padded v after fixed finite exceptions. If q<1, max(1,e)<A, and on the fixed U2184 progression of the code pair (L,B), Q1 is FALSE and either H misses it or EVERY winning root has no common c satisfying all these checks. Proof: U2184 exact D'=exists v L, Q1 TRUE iff D', H<=1-D', and L<=T_H implies D'<=H. Hence D'=0; if H=1 no winner can have coverage. This is the actual one-site exclusion, not an independently assumed low verifier. All parameters and H/G/code fixed before m varies.

## 4. Strict margin and adversarial controls
Illustrative only: A=1.21, beta=.98, delta=.61, f=.80, kappa=.50, alpha=.80. Then Af=.968<.98, A*kappa=.605<.61. Fix p=5 for illustration, j=.12, a=.50, rho=.25, r=.85, g=.80. q=.85, s=.85, e=1.0285<A. A full explicit global witness or implication graph is not charged as free here; neither is constructed. Numerical profile is hypothetical, not measured or derived from collapse.

Strict extension: two blocks both enforce x=a, K={a}. At a=0 both blocks prohibit flipping x to 1; at a=1 both prohibit flipping x to 0. Unconditional opposite-direction tests across the two blocks fail, but no compatible fiber conflict exists and each core projection is full. The criterion accepts without choosing a value for a. With empty K it fails. On r disjoint copies (two duplicate equality factors per pair), any unpinned core satisfying C must include at least one member of every pair: otherwise the two opposing unsafe witnesses have compatible empty overlap in that pair. Picking one per pair is sufficient and all core projections are full. This is a sharp minimum r for this unpinned interface; pinning or other algorithms can escape. Arbitrarily many irrelevant free shared labels do not affect the necessary core size.

Path cap countercontrol: r>=3 variables in a cycle, equality on r-1 links and inequality on the last. All blocks SAT and bijunctive; choose K all variables. The graph formed by their nontrivial literal implications is a 2r-cycle with shortest complement distance r (self loops irrelevant). Thus replacing the universal path length by any cap <r gives a false positive, even with exact local implication checking. Not a lower bound for ordinary 2-SAT. Dropping majority check also unsound: the even and odd 3-bit parity relations on the same 3 core variables each project fully onto every pair, yet have empty common intersection. Dropping C unsound: with K empty, separate opposite unit constraints on one variable pass local SAT and trivial core checks. All countercontrols are ordinary explicit formulas, not a claim of actual hard diagnostic coverage. They may serve as independent padding slices of a verifier only when fresh variables and the original H clock slack are explicitly respected; no padding is used to infer a bound for H.

MARKED CONTRADICTION. Assume P=NP. Fix one actual ordinary SAT algorithm and its exponent p before selecting fractional j or clocks. If H were complete and the common core acquisition above held on one genuine winning root at every FALSE Q1, with q<1 and high caps, Section 3 would contradict U2184. But qualitative collapse gives neither H at f<1/A nor the required small core, low-only common generator, or local block budget. Choosing K as all tableau variables can violate rho+max(a,p*j)<1; pinning the full actual witness after u adds the prohibited existential block, and guessing a common generator for it before u has no established compactness theorem. Hence no separation. END MARKED CONTRADICTION.

## 5. Exact tests (executed)
Enumerated every pair of nonempty Boolean relations on three shared variables, for all 8 core masks: 520,200 relation-pair cases. 185,882 passed both local majority and fiberwise condition C. Compared true conjunction nonemptiness with projection intersection: zero discrepancies. Independently checked 1,950 nonempty majority-closed projected relations against unary/binary hull; zero discrepancies. Checked both signs of all r variables in signed equality cycles for r=3..40; shortest complement distance r in all 38 cycle sizes. No random or empirical asymptotic lower-bound claim.

Reproduction (Python 3):
```python
from itertools import product
n=3; U=range(1<<n)
P=[[a for a in U if mask>>a&1] for mask in range(1<<len(U))]
def maj(a,b,c): return (a&b)|(a&c)|(b&c)
def metadata(vals,K):
    proj=set(a&K for a in vals)
    closed=all(maj(a,b,c) in proj for a,b,c in product(proj,repeat=3))
    bad=[set() for _ in range(2*n)]
    vs=set(vals)
    for a in vals:
        for j in range(n):
            if K>>j&1: continue
            for b in (0,1):
                t=(a&~(1<<j))|(b<<j)
                if t not in vs: bad[2*j+b].add(a&K)
    return proj,closed,bad
checks=admitted=errors=exact_hulls=0
for K in range(8):
    md=[metadata(v,K) for v in P]
    for proj,closed,_ in md:
        if not proj or not closed: continue
        ix=[j for j in range(n) if K>>j&1]
        hull={a for a in U if a&~K==0 and all(any((a&mask)==(b&mask) for b in proj) for mask in [1<<j for j in ix]+[(1<<j)|(1<<k) for j in ix for k in ix if j<k])}
        assert hull==proj; exact_hulls+=1
    for i in range(1,256):
        A,ac,ab=md[i]
        for j in range(1,256):
            B,bc,bb=md[j];checks+=1
            if not (ac and bc):continue
            if any((ab[2*t]&bb[2*t+1]) or (ab[2*t+1]&bb[2*t]) for t in range(n)):continue
            admitted+=1
            if bool(A&B)!=bool(i&j):errors+=1
for r in range(3,41):
    adj=[[] for _ in range(2*r)]
    for i in range(r):
        j=(i+1)%r;flip=int(i==r-1)
        for b in (0,1):
            x=2*i+b;y=2*j+(b^flip)
            adj[x].append(y);adj[y].append(x)
    for start in range(2*r):
        dist={start:0};Q=[start]
        for x in Q:
            for y in adj[x]:
                if y not in dist:dist[y]=dist[x]+1;Q.append(y)
        assert dist[start^1]==r
print(checks,admitted,exact_hulls,errors)
```

## 6. Barrier and open-edge audit
The gluing proof is structural over explicitly encoded Boolean relations and actual local clauses; black-box oracle transitions would require a newly authenticated local relation representation. It is not a general bypass of relativization or algebrization (Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf), and not a natural-proofs circuit separation property (Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/). Fixed-length hashes do not prove equality of core IDs or source contexts; exact IDs and actual clause generation are mandatory. No general solver time-space-CM lower bound follows from this certificate mode. U0028's original binary-length prefix language is not confused with U1527's distinct external-input canonical co-source. No ABRM self-prefix coverage is inferred.

Next smallest target: on the actual frozen H matrix (not only on an artificial equality control), prove a common pre-u generator for a sufficiently small fiberwise conflict core or an authenticated fallback covering every u of one genuine winning root, at the strict q margin. If this fails, produce an actual code-pair diagnostic miss showing either high H absent or all such cores too costly; no assumption that the full Cook-Levin scope is small. Complement U2268 and U2271 by finite fixed mode choice if their own charged soundness holds, not by free per-u certificates. For ABRM retain alpha(d)+(gamma-1)lambda(d)<d-1 and independent canonical coverage. Both remain open. P versus NP OPEN.
