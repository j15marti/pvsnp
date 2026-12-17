# C4 | Exact mixed-flat gate costs and bounded-defect span closure

Directive five teams 2026-12-16, Spine 4 adaptive gate elimination, C4 optimality audit (6b1ca4376af88191ada5de1e9bc2e75f), original directory. Intake reference 2026-12-17 11:55:38 UTC; continuation U3319, U3303, U3289. P versus NP OPEN. Analytical upper bound and symmetry, with complete finite enumeration for specified lower/normal-form controls. No priority claim.

## 1. Actual intake and independent peer comparison

Read AGENTS.md, both README openings, unconditional.txt header/corrections and U3289/U3303/U3319/U3325/U3329, original C4 U3289/U3319 proofs, original B4 and A4 passages, pnp CM_Forbidden_Region_Status_2026-11-22.md and latex/semantic_coverage_fwld.tex lines 438–467. Library search returned substantive excerpts of Overlap_Bound.md (blockwise two-consumer pinning), Repeated_Drops.md (sum of linear-size drops and inverse XOR cost), Layout_Bounds.md (physical area/edge-use rather than ordinary gate size). These are scoped; no independent full recertification of all old files. Searched current primary literature on Boolean multiplication, nonlinear feedback and code bounds, refined search for exact synthesis and time-space/algebraic-oracle limits.

Latest located substantive report commits at intake, UTC Dec17 (actual proof excerpts read; links https://github.com/j15marti/pvsnp/commit/PREFIX):
A1 11:09:38 fdfe36ac U3320 (field multiplier/local acquisition);
A2 11:18:29 5af58a6d U3323 (designated fibers);
A3 11:17:44 c39ee2da U3321–22 (genuine YES marked seeds);
A4 11:24:48 c66c94be U3325 (exact nested selector);
A5 11:22:38 4089f57c U3324 (collective upper counts);
B1 11:34:48 23e86fff U3326 (histogram fibers);
B2 11:39:18 c2d1632e U3327 (shared-core conditioning);
B3 11:40:58 5159e6e3 U3328 (grouped sparse radius);
B4 11:44:21 4991a7e7 U3329 (protected bank);
B5 11:47:34 8e5a19b6 U3330 (guarded multiplicity);
C1 11:50:49 382cb0e9 U3331 (chronological dictionary);
C2 11:52:46 00152a79 U3332 (covariance orbit);
C3 11:01:57 7e7efac4 U3318 (black-box fiber inversion), refreshed U3333 f69fe91d (dyadic fingerprint);
C4 11:08:27 7ca0b8ab U3319 (hyperplane/mixed flats);
C5 11:01:31 e108f520 (keyed reflection).
All fifteen original mathematical passages within 60 minutes of reference intake, A4/B4/C4 read in depth. Separate task result retrieval for all 15 returned 15 bodies, 13 marked truncated; only C5 latest body timestamp 11:03:05 within reference hour, others older, so repository proofs used. No absence-of-advance inference. Later refresh not represented as available at intake.

A4 U3325 exact C(MUX(y,a,f))=C(f)+3 gives growing last-control drops but surplus C-essential_inputs+1 grows by one per layer, not superpolynomial. B4 U3329 exact shared bank C(F_S)=C(f)+m+2|S|+1, sign rank 2^|S| over odd-characteristic fields, and sum log-ranks quadratic while exact nested drop linear: do not count independent reconstruction anew at each branch. Their proofs use ordinary B2 scalar gates and protected slices; here we count unrestricted AND gates with free affine operations for vector outputs. C2 orbit recognition suggests symmetry reduction before exhaustive synthesis. C3 U3333 degree and decoder tariff require an exact affine fingerprint; no transfer to scalar SAT. Note its ordinary/algebraic oracle audit text reverses the AW asymmetric conventions; use AW Definition 2.3 directly, not that wording. Other teams' inspected results use distinct observation/encoding models; no composition by adding their lower bounds.

## 2. Exact mixed codimension-three flat cost (analytical upper; lower independently audited)

K=GF(16)=F2[t]/(t^4+t+1), F(a,b)=ab. M counts unrestricted acyclic XOR/AND circuits, free affine operations, constants and fanout. Q counts products of two affine raw forms only. Polar forms are alternating over F2. For a binary codimension-three affine flat V in K² with normal space N in trace-dual coordinates, put D=span_F2{det(u,v):u,v in N}, delta=dim D. U3319 proved M=4 on K-line normals and M>=5 for all other normals. We strengthen the latter to equality: M=Q=5 for ALL mixed normals. For pure normals M=Q=4. Translations change only affine output terms. An invertible K-linear transformation of the two input factors changes ab by determinant scaling and two squares (binary-linear). Arbitrary trace-dual coordinate GL2(K) transformations are thus free in M/Q; affine costs paid separately for ordinary gates.

If delta=0, N lies in a K-line, so one factor can be free and the other of binary dimension one. Four coordinate products suffice; four independent quadratic outputs give the lower bound. If mixed, choose K-independent e1,e2 in N, write a third basis vector as alpha e1+beta e2. Then delta=dim span(1,alpha,beta), equal to 2 or 3. If delta=2, write alpha,beta as binary combinations of 1,h. After subtracting binary multiples and changing the first two binary basis vectors, N=span(e1',e2',h e1') for a K-basis e1',e2'. Thus by K-linear change V is a product of a binary 2-plane A and a 3-plane B. Scale A to span(1,l), l not in F2, and independently scale B to span(1,l,z) for some z outside span(1,l): multiplicative K* acts transitively on 3-planes (15 nonzero trace normals), no hidden lookup. Three Karatsuba products compute (a0+a1*l)(b0+b1*l); two more compute b2*z times a. Reconstruction affine. Works also for l of degree two.

If delta=3, all binary independent pairs in N are K-independent (wedge-to-determinant map injective). Number of such N is |GL2(K)|*(14*12)/168 = 61200: choose ordered K-basis, then alpha,beta such that 1,alpha,beta independent, divide by |GL3(2)|=168. Stabilizer of N in GL2(K) is trivial. Indeed its determinant lambda preserves the 3-plane D, so multiplication by lambda permutes seven nonzero elements; every orbit has length ord(lambda) dividing 15 and 7, hence lambda=1. The induced exterior-square action on N is identity by determinant map injectivity. Exterior-square representation of GL3(2) is faithful (inverse transpose in dual bases). Thus the stabilizer acts trivially on N and fixes a K-basis. Single orbit.

Use representative N=span((1,0),(0,1),(2,4)) in integer polynomial field notation. A basis of its trace annihilator is (1,0),(2,0),(0,1),(4,2),(0,4), checked by trace equations. Thus a=x0+2*x1+4*x3, b=x2+2*x3+4*x4 (additions in K). Five affine-input products:
p=x1*x4;
q=(x0+x1)*(x3+x4);
r=x2*(x0+x1+x3);
s=(x0+x2)*x3;
u=(x1+x3)*(x2+x4).
Four output coordinate bits in polynomial basis are p+r+u, p+s+u, p+q+s, x3+p. Expand in Boolean ring using t^4=t+1 to verify; also checked all 32 inputs. This proves Q<=5 and M<=5 analytically. Together with U3319 and independent closure checks below, equality follows. All codimensions refer to full eight-dimensional binary input space.

## 3. Exact bounded-defect span closure (general algorithm and finite audit)

Let n raw inputs, m explicit Boolean truth-table outputs. Quotient the vector space of Boolean functions by affine functions A. Use canonical normalization by subtracting the affine function agreeing at 0 and every unit vector. Let W be output span in quotient, dim k. A minimum circuit has independent AND signals modulo A and earlier signals; a dependent one can be substituted away. For a subspace T containing W, start with S=0. Repeatedly enumerate ANDs of all pairs of functions in A+S, normalize, and add any product in T outside S to S. Stop when no extension exists. This gives cl(T), independent of insertion choices: each addition is attainable with one AND, and induction on gate order shows all attainable gates within T lie in any fixed-point S. Every basis of S is accessible by free affine combinations, so greedy saturation does not consume excess ANDs. Constant operand complements need not be enumerated because (a+1)b=ab+b, changing only old-span signals. Repeated identical operands add no dimension by Boolean idempotence.

For integer d>=0, decide M(W)<=k+d by recursively enumerating extensions T=W initially. Saturate T; succeed if W subset cl(T). Otherwise, if dim T=k+d fail. Enumerate all products of functions in A+cl(T) outside T; recurse on T+span(product modulo A). Completeness: if an actual minimum solution has final span V containing T, its first gate outside T has earlier gates lying in cl(T), and is one of the enumerated candidates; if no such gate, the solution lies in T and closure succeeds. Soundness: each successful branch has an explicit attaining sequence of <=dim T independent AND gates computing W. No bilinear or quadratic-intermediate assumption. For fixed d and k=O(n) the running time is polynomial in EXPLICIT truth table length, not succinct raw description length. Conservative bit-time (n+m+k+d+2)^O(1) * 2^(n+2(d+1)(n+k+d+1)), counting at most 2^(2(n+k+d+1)) operand pairs per saturation round or branch generation and O(k+d) rounds; normalize and test membership by elimination in truth-table vectors of length 2^n. DFS streaming operand masks and basis matrices costs poly(n+m+k+d)*2^n bits (no free materialization of the complete search tree); can emit a witness circuit and affine coefficients on success, reject otherwise. This exact algorithm is scoped to defect, not a low-threshold ordinary MCSP solver or asymptotic lower bound. Historical priority not claimed.

For delta=3 representative, normalized output space W dimension four, closure dimension one. Enumerate all possible one-dimensional extensions modulo W from A+cl(W): exactly 342 distinct cosets. Both independent implementations (C++ bitset pivot elimination, Python direct span sets) give final closure dimensions 2:221, 3:94, 4:21, 5:6. No 4-AND solution (closure of W not full); six successful 5-dimensional gate spaces. All six are generated by five rank-two affine products (checked independently by taking span of all raw products in each T). Therefore every minimum five-AND circuit on any delta=3 flat has ALL its gate functions of degree at most two, even if its operands reuse nonlinear signals. Every attainable optimal gate span admits equal-cost affine-input normalization. This is a complete finite computer-assisted statement, not a random test or general Boyar-Find theorem. It concerns functions computed at gates, not syntactic absence of feedback. The six successful extension representatives depend on normalization; C++ pivot representatives in hex: 00666600, 00aaaa00, 11442288, 300cfcc0, 309a6ac0, 30c030c0. Each has algebraic degree two. The explicit five-product witness in section 2 is one such solution.

Independent check of U3319 lower for delta=2: for each h=2,...,15 use N=span((1,0),(0,1),(h,0)); compute W and cl(W) on its five-dimensional annihilator. Closure dimensions 2 (two h) and 3 (twelve h), never four. Thus no four-AND solution for all 14 representative choices, by the analytic normal form and exact finite closure theorem. This rechecks the prior lower without assuming the feedback normalization lemma. 421574 unordered pair checks with Python membership sets. Delta=3 C++ 8089234 checks and Python independent exhaustive span verification. Initial multi-case C++ experiment timed out after completing first case; not counted as complete delta=2 synthesis. Delta=2 upper proved separately and W-only check completed; no claim about classification of all optimal delta=2 gate spans.

Minimal standalone verifier (Python; exact, all truth functions bitsets of length 32):
```python
from itertools import combinations
from collections import Counter
raw=[sum(1<<j for j in range(32) if (j>>i)&1) for i in range(5)]
mask=(1<<32)-1
def norm(x):
    if x&1: x^=mask
    for i in range(5):
        if (x>>(1<<i))&1: x^=raw[i]
    return x
def span(gs):
    v=[0]
    for g in gs: v += [x^g for x in v]
    return set(v)
A=span(raw)
def closure(T,start=()):
    gs=list(start); S=span(gs)
    full={a^t for a in A for t in T}; full|={x^mask for x in full}
    while len(S)<len(T):
        old={a^s for a in A for s in S}; old|={x^mask for x in old}
        operands=[a^s for s in sorted(S) for a in sorted(A)]
        g=next((norm(a&b) for a,b in combinations(operands,2)
                if (a&b) in full and (a&b) not in old),None)
        if g is None: break
        gs.append(g); S|={x^g for x in S}
    return gs
O=[0x5fa0a0a0,0x95c06ac0,0x96aa3c00,0x33ccff00]
W=span([norm(x) for x in O]); assert len(W)==16
base=closure(W); assert len(base)==1
v=[a^s for s in span(base) for a in A]
E={min(norm(a&b)^w for w in W) for a,b in combinations(v,2)}-{0}
rawprod={norm(a&b) for a,b in combinations(sorted(A),2)}
hist=Counter()
for e in E:
    T=W|{e^w for w in W}
    g=closure(T,base); hist[len(g)]+=1
    if len(g)==5:
        Q={0}
        for p in rawprod&T: Q|={x^p for x in Q}
        assert Q==T
assert len(E)==342 and hist=={2:221,3:94,4:21,5:6}
```
O bitset ordering x0 least significant assignment bit. The two executed checkers used precisely this incremental set closure or pivot membership, respectively; this reformatted code does not claim a separate third execution.

Expander-style small Tanner control: K3,3 cut code has 32 distinct words from 64 vertex assignments, minimum nonzero weight 3, all-ones word present, verified independently. On nine independent products q_e=a_e*b_e, vector of cut projections has M=9 (all-ones projection polar rank18 and explicit nine products). High code distance remains consistent with linear reconstruction. No extrapolation to general expander family.

## 4. New same-chain pruning rule and failed closure

Codim2 exact M=6 inherited U3303. Codim3 pure M=4 or mixed M=5 now exact. Along a real nested flag from codim2 to codim3, optimal loss is 2 or 1 respectively. Every 7-AND hyperplane implementation, if one exists, must obey: when two affine pin equations eliminate the first two gates and resulting full ambient normal space has delta=3, the remaining five gate functions restricted to that flat are quadratic and their normalized span is one of six admissible extensions after a charged coordinate transform. The remaining five gates are necessarily optimal, by section 2. This is strictly stronger than the previous mere lower floor. For full 8-gate candidate the analogous statement applies after eliminating three gates to delta=3. No claim that every first-two prefix admits such a delta=3 flat: choosing controls confined to one K-line can yield pure flats. Also quadratic behavior on one restricted flat does not imply globally quadratic gates. The exact unresolved edge is compatibility of the six residual spaces across different controlling choices of first two gates; need a single common global prefix and suffix, not independent reconstructed circuits. Hamming reciprocal Q=8 on hyperplanes (U3319) does not itself imply M=8. M(full) remains 8..9, M(hyperplane) 7..8.

## 5. Joint collapse, win-win and scaling

H=P=NP implies PH=P=coNP, BPP=P by fixed PH inclusion, polynomial NP witness and bounded Sigma2 explicit minimum circuit synthesis, E=NE and EXP=NEXP by time-constructible padding. Under H lex-first hard m-bit address function table (length 2^m), outside circuits <=floor(2^m/(A m)) for large fixed A, exists by counting. Prefix feasibility is fixed Sigma2 over explicit table, candidate circuits and charged comparison; use 2^m prefix calls, polynomial physical lengths with one fixed solver exponent. Gives an E bit language needing Omega(2^m/m) gates, hence Meyer conditional EXP not subset P/poly and NEXP not subset P/poly (Williams ICM survey Thm5.5). H* conjuncts all necessary, no #SAT or growing PH collapse.

Implication DAG:
H -> fixed PH optimization and SAT circuits of size O(N^c) [conditional proved, fix c first].
H -> E=NE, EXP=NEXP and canonical E-hard table [conditional proved].
ordinary field geometry -> local exact costs and finite optimal gate-space restriction [unconditional scoped].
H + canonical hard table + same-object compiler into fixed explicit NP language + intrinsic unrestricted circuit loss with superpolynomial growth [last two OPEN] -> contradiction.
For one same hard family, if compiler has length 2^(alpha*m+o(m)) and routing cost 2^(u*m+o(m)), sufficient crossing max(alpha*c,u)<1; no such compiler. Cook-Levin on exponential computation charges expanded time, and fixed-defect synthesis has polynomial exponent only in explicit truth table, not original m. Neither theorem supplies compact gate family. A4/B4 exact ordinary scalar surpluses remain O(N) on one core. Exhaustive branches H with M(full)=8 or9, or H with a seven-gate hyperplane vs no such circuit, both consistent with all established asymptotic constraints; even settling nine does not separate P from NP. No c'=1+(c-1)/2 transfer. Alternative lower-bound magnification requires actual scalar Gap-MCSP exponent >1+epsilon at cofinal thresholds, not high vector rank. No valid win-win contradiction across current branches.

## 6. Fully charged resources and barriers

Physical field family scale N=2r, r=4 local result, residual input 5 (not the 32-entry explicit truth table). Free affine operations only in M,Q. Dense field coordinate changes cost O(r²) ordinary XORs and coefficient storage, explicit multiplication schoolbook polynomial (e.g. O(r³) gates conservatively with reduction), fixed local constructions constant. For arbitrary n,m explicit truth-table synthesis section 3 charges all inputs and output, candidate construction, normalization, search failure, basis storage and circuit extraction. No oracle invoked; under H ordinary minimum circuit acquisition remains polynomial only in explicit source and cap, not a promise of smaller circuits. Ordinary G-gate bounded fanin DAG serialization O((G+N)log(G+N+2)) with ordinary sequential scan evaluation conservative quadratic-log time in serialization; input residence counted. The resource vector for field operations has polynomial upper G,T,S and CM<=T*S_peak; no same-input SAT upper beyond arbitrary c. Exact M(5-variable flat)=5 or4 is not a time lower bound.

- Lipton–Viglas small-space SAT c<sqrt2, FLMV c<phi with suitable simultaneous space, Williams Thm4.11 general polynomial time-space product exponent phi with slack, and subpoly-space time threshold 2cos(pi/7) per Buss–Williams. No native SAT time/space pair from gate-space closure, so slack not established. Williams square-root-space simulation does not retain time. No joint same-machine forbidden region.
- Information transfer/cell probe/cut/routing: exact residual rank is not a number of independently acquired bits per gate. Explicit coordinate maps and vector outputs paid; layout bounds do not apply to free ordinary fanout and nonplanar circuit area. No mandatory head-move or memory-access crossing.
- CM original definition sum_t S_t incl resident input, scoped Omega(N²) explicit tournament under charged acquisition, not compact field source. No transferable lower bound; do not combine separate executions' T and S. Entropy/description: finite truth tables do not force a superlinear runtime; code-distance control has linear product bank. No physical energy relation proved.
- Circuit size: Kannan fixed exponent PH lower bounds, Meyer's conditional E/EXP hard functions and Williams ACC results retain their actual circuit classes. No scalar general lower or small circuit transfer from vector sharing. Braulov et al. 2026 directional-affine-disperser 3n/2-k lower bound is linear and applies to its stated predicate, not arbitrary SAT.
- Oracle-Levin original formulation: Kt(z)<=C(Kt^NP(z)+1) under H with explicit charged queries, circuit table printing Kt<=O(G log(G+m)+log N). No unbounded same-object ratio follows. A cheap fixed-defect search on explicitly supplied table charges table; cannot select a hard truth table cheaply on address scale. No unproved ETH/SETH, crypto premise, exact #SAT.
- Proof complexity, pebbling, branching programs: finite truth-table span proof certifies a specified gate model; no arbitrary proof-system length or compulsory DAG-pebbling lower bound.

Ordinary oracle audit: PSPACE-complete A gives P^A=NP^A=PSPACE; arbitrary oracle gates can compute a whole Boolean map's selected output without obeying the affine/AND closure enumeration. Thus local theorem exploits ordinary gate semantics, but no essential transfer from H to a separation, and no certified nonrelativizing proof. AW Definition 2.3 separation C not subset D requires C^tildeA not subset D^A for all A,tildeA; inclusion C subset D requires C^A subset D^tildeA. Theorem 5.1 gives NP^tildeA subset P^A using PSPACE-complete A and multilinear extension, 5.3 gives NP^A not subset P^tildeA in another model. Degree-two Boolean identities do not force ordinary cost for extension-oracle gates. No nonalgebrizing closing edge. Natural proofs: no large constructive useful property of truth tables against P/poly obtained; no cryptographic hypothesis invoked. All novel finite assertions subject to independent external review.

## 7. Sources and next smallest test

Find and Boyar, Multiplicative Complexity of Vector Valued Boolean Functions, https://arxiv.org/abs/1407.6169 (code theorem for Sigma-Pi-Sigma, not unrestricted feedback); Morse, 2026-08-31, https://arxiv.org/abs/2608.30238 (nine ANDs for four-term polynomial multiplication with SEVEN outputs, not GF16 four-output reduction; preprint, formalization claims not independently checked); Braulov et al. 2026-12-14 https://arxiv.org/abs/2612.22834 (directional dispersers). Williams ICM survey https://people.csail.mit.edu/rrw/ICM-survey.pdf Thm5.5; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm4.11; Buss–Williams https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/; FLMV https://lance.fortnow.com/papers/files/tst.pdf; AW https://www.scottaaronson.com/papers/alg.pdf Thm5.1–5.3; BGS https://doi.org/10.1137/0204037; Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/. Williams Thm4.11 rechecked on original PDF page A:18 (PDF page index 17): t*s >= Omega(n^(phi-epsilon)) for every epsilon>0 when t,s polynomially bounded in its model. Consulted abstracts/targeted theorem statements and inherited checked primary passages; not independently reread all papers cover to cover.

Next: use stabilizer of original hyperplane and quotient normalization to enumerate initial two gate operand planes plus their one-bit feedback coefficients. For every controlling restriction yielding delta=3, impose that the SAME remaining suffix gates reduce to one of six spaces; test paired flats, including same gate restrictions on different constant choices. A4 exact selector and B4 protected-slice intervention are relevant only if source slice preservation is proved; test pure-line prefix case separately. Need either exhaustive exclusion or actual 7-gate counterexample; no progress yet on asymptotic intrinsic SAT loss. Avoid repeating full multi-case exhaustive search without symmetry or claiming arbitrary degree-two gate implies affine product. No schedules modified.
