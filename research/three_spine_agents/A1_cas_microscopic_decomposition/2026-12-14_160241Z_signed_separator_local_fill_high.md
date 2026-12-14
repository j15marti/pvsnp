# A1: Two-sign separator receipts with selected local filling
UTC identifier 2026-12-14 16:02:41. P versus NP OPEN. Unconditional scoped compiler and conditional acquisition/exclusion; no priority claim.

## 1. Intake and target
Read current AGENTS.md, relevant registry and corrections through U2561, targeted original U2184/U2260/U2268/U2271, U2531/U2549, U2561, recent U2551/U2552/U2556/U2560 in index, unified directive, historical pnp U1063 charged recurrence, both windows of shared PIAC note. U2275/U2276 consulted in index as diagnostics only. Target U2549's decision-only contraction: do not require one circuit for every private computation bit. Commit only signs of actual shared variables, and let selected local private fills follow the universal challenge. This is a different H from U2531/U2412; never reuse their progressions. Standard projection/gluing and Krajicek implicit proofs credited (ECCC TR03-055 primary abstract, PDF p.1 visually checked; https://eccc.weizmann.ac.il/report/2003/055/download/). See also original U2549's fixed-PH hard table, not recertification of the whole archive.

Originals:
- U2184 https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3
- U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265
- U2268 https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c
- U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
- U2531 https://github.com/j15marti/pvsnp/commit/7f19de17fb8b39376286086c8cd47dcf693abc42
- U2549 https://github.com/j15marti/pvsnp/commit/89777a086126ef7dd10c8ac3a1c7679d1b94693b
- U2561 https://github.com/j15marti/pvsnp/commit/a8e1759b0643641549746758074b443d31180c4e
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

## 2. Exact two-sign local-fill theorem (unconditional)
Let a finite actual Boolean CNF F be partitioned into indexed blocks F_i. Every original clause belongs to at least one block (use an exact partition below). Fix a public variable set J containing every variable that occurs in two distinct blocks. No private variable occurs across blocks. A public variable unused by all blocks is harmless. For block i let J_i be the distinct public IDs that occur in it. Retain original IDs across blocks. One physical Boolean circuit C(j,b,w) defines the allowed signs S_C(j)={b in {0,1}: exists w C(j,b,w)=1}, on genuine public addresses. All inputs and witness widths are paid; ordinary circuits, no oracle gates.

One fixed three-block matrix has two kinds of universally selectable challenges:
1. Conflict: choose any actual public occurrence (i,slot), and two witness strings w0,w1. Accept exactly if NOT(C(j,0,w0) AND C(j,1,w1)). The final existential z is ignored. Using an occurrence instead of arbitrary global address permits genuine domain authentication without an expensive global public-variable census.
2. Fill: choose actual block i. The final existential z gives one complete local assignment (including the selected boundary values) and one witness per distinct j in J_i. Accept exactly if that assignment satisfies the actual F_i and every indicated sign is witnessed by C.

First validate root encoding, physical caps and circuit ports. Malformed root rejects all u. Invalid padded universal selector passes after root validation; every real block and every real occurrence with all legal w0,w1 selectable. For fill, invalid local response fails. No universal phase reads a hypothesized vector of boundary values; disjointness is checked in a separate conflict challenge.

The fixed C wins iff (a) no used public j has both signs, and (b) each F_i has a satisfying assignment with every public coordinate in S_C(j). Necessity follows directly from the conflict and fill challenges. Sufficiency: take each block's local witness. At any public variable occurring in two blocks, both assignments choose the unique allowed sign. Existence of a filling also ensures nonempty S_C(j) at every used public variable. All private IDs belong to a single block; gluing the local assignments gives one global satisfying assignment. Conversely a satisfying global assignment whose public restriction has a compact exact two-sign circuit gives a winning root: select the true assignment in each block and its actual sign receipts. No compact private assignment, no small projected relation, and no complete strategy circuit are required. A deterministic boundary bit circuit B gives C(j,b,w)=[B(j)=b], ignoring w. A one-sign circuit alone does not automatically give its opposite sign cheaply.

This exact statement is strictly about the declared partition, not arbitrary local consistency. For example, F_1=(x), F_2=(NOT x) both individually satisfiable; allowing both signs at x and omitting conflict checks makes the fill mode accept while the conjunction is unsatisfiable. If x is mistakenly classified private, soundness also fails. Root-dependent private ownership without authenticated consistency is forbidden.

## 3. Actual ordinary H on unchanged U2184 and charged ledger
MARKED CONTRADICTION ATTEMPT: assume P=NP. Fix actual ordinary polynomial algorithms for explicit QBF2, explicit Circuit-SAT and (only for the countercontrol) U2549 unary HardPrefix; fix all finite exponents including actual SAT time exponent p before choosing fractions. For each fixed rational diagnostic A,delta,beta retain U2184 Q1, M=m^(A+o(1)); actual ordinary D on binary m materializes Q1 and accepts exactly when it is FALSE. Use U2531 exact locally indexed deterministic Cook-Levin system F_D, with complete input initialization, fixed paid polynomial clock and local transition constraints, all indices O(log M). Its satisfiability is equivalent to genuine FALSE. No materialization on a high branch of the full source or entire computation.

Fix an ordinary indexed partition of this actual constraint system and public designation such that: (i) all actual clauses owned and all private IDs unique to one block; (ii) a selected block can be fully generated, parsed, deduplicated and locally renumbered in M^(d+o(1)) bit work, its complete physical encoding and assignment length <=M^(d+o(1)); (iii) at most M^(b+o(1)) distinct used public IDs in each block (b<=d); occurrence authentication within selected block costs <=M^(d+o(1)) unless faster. A regular rectangular tableau partition into tiles with public boundary cells and a fixed owner for every local clause is one concrete indexed format; singleton clause partition with all variables declared public is always available at d=b=0. No existence of a compact boundary circuit follows from that format. No guessed partition/cap or source bit substitution. Any fixed overhead beyond these bounds must increase d.

Choose root complete encoding cap M^(rho+o(1)), witness tape cap M^(omega+o(1)), 0<=omega<=rho, with explicit syntax. Root is C, including all gate wiring and port counts. H_sep(m)=exists v forall u exists z R_sep(m,v,u,z). Executable matrix:

    if not validate_root(v,m): reject
    if invalid_selector(u): accept
    if u.mode == conflict:
        generate actual block and authenticate occurrence j
        if no such public occurrence: accept
        return not (eval(C,j,0,w0) and eval(C,j,1,w1))
    if u.mode == fill:
        materialize actual F_i and canonical public-ID list
        parse z as local assignment and one witness per public ID
        reject if response malformed
        for each j in canonical public-ID list:
            require eval(C,j,assignment[j],w_j)==1
        return evaluate actual F_i on the local assignment

The time on each branch includes full v, actual block and boundary authentication, reading/validating z, routing, gate evaluation and all failures. Topologically encoded bounded-fan-in circuits evaluate in soft-O(encoded size) in the bounded-word random access model, with full wire IDs and ordinary bit operations paid; local CNF evaluation after sorting/renumbering is soft-linear. Occurrence check costs at most block generation, not a free source oracle. The public conflict challenge includes block ID, occurrence ID and two padded witness tapes, not a vector of all boundary signs. Final fill response length <= M^(max(d,b+omega)+o(1)). Thus sufficient simultaneous exponents are
    kappa=rho, alpha=omega, f=max(d,b+rho).
Use strict slack for clocks, rounding and log factors. This is a genuine separation of first tape, universal tape and final response; unlike the previous one-sign replay the universal tape does not pay b+rho. Padding of first tape to U2184's m^delta is ignored by H; low charges its own physical padding. If an actual satisfying F_D has a boundary assignment with exact two-sign root within caps, H_sep accepts. Family soundness holds for every legal root including malicious C.

## 4. Exact same-H low; fixed deterministic-root subset
For the literal R_sep, the low test on frozen (m,v,u) can be exact, without an additional common c. Conflict branch evaluate actual R directly. Fill branch:
    materialize actual F_i and canonical public IDs
    for each j:
        materialize and solve two ordinary pinned Circuit-SAT instances
        for exists w C(j,0,w) and exists w C(j,1,w)
        if both UNSAT: reject
        if exactly one SAT: append the corresponding unit to F_i
        if both SAT: append no pin
    solve the complete explicit pinned F_i (use fixed linear-size CNF-to-circuit translation)
    return result
Root/selector validation identical to R_sep. Both signs MUST be left free on a malformed/ambiguous C, rather than silently select a bit; otherwise equivalence for a single fill challenge need not hold. Independent witnesses for each distinct public ID exist exactly when the chosen bit lies in the computed domain. Hence for every v,u the low test equals exists z R_sep, even for ambiguous C or missing signs. Conflict checks reject ambiguous roots globally. Full query lengths M^(rho+o(1)) and M^(d+o(1)) and at most M^(b+o(1)) pinned-root queries. q=max(p*d,b+p*rho,omega), including setup and all failed work. One-row U2260 compiler, no common certificate, no pointers.

Also one cheaper subset mode: require canonical syntactic root wrapper C(j,b,w)=[B(j)=b] (the full encoding authenticates witness-ignorance and equality; reject any other root). Evaluate B directly per public variable instead of pinned SAT. Then q_det=max(p*d,b+rho,omega). It is sound for all admitted roots; exact tail coverage on every winning deterministic wrapper. This is the SAME H, not a replacement high. For a fixed low mode choose q<1, Af<beta, A*rho<delta; e=max(delta,Aq) and max(1,e)<A. U2260 then gives D'=0, Q1 FALSE on that actual pair progression, and no covered winning root there. Example purely prospective p=4,d=.18,b=.08,rho=.35,omega=.02,A=1.21,delta=.61,beta=.98: f=.43, alpha=.02, kappa=.35, q_det=.72, Af=.5203, A*kappa=.4235; general q=1.48 fails. This demonstrates a feasible conditional ledger, NOT acquisition or a measured p. All algorithms fixed first. END MARKED CONTRADICTION ATTEMPT.

## 5. Adversarial actual-source control: microscopic local blocks do not acquire common boundary
Inside marked P=NP, U2549's actual fixed unary HardPrefix algorithm yields canonical N=Theta(M) table T_N distance >N/8 from all <=N/4-bit one-sign codes. Use its independent total G track, forming F_plus=F_D AND F_G, retaining unchanged Q1. Append a fresh copy variable to each designated final G output bit with equality constraints; this is an exact satisfiability-preserving extension. Partition into individual clause records, or fixed constant-size local gadgets; declare the entire actual scope public (or at minimum every shared variable and all designated final G bits). Actual local records have O(log M) IDs, constant scope and polylog generation; b=d=0. In the exact shared designation each final G output is shared because its defining tableau constraints and fresh copy constraint lie in different blocks. The public occurrence lookup is explicit.

Every winning two-sign root yields the true T_N on those public addresses by gluing. Hardwire the known final row address map and sign 1 in C. The resulting ordinary one-sign circuit for T_N has size soft-O(|C|+polylog M); for rho<1 this is o(N), contradiction. This excludes compact boundary acquisition on that modified actual H_sep's own progression, EVEN with microscopic individual blocks. This is a collapse-dependent scoped countercontrol, not an unrestricted lower bound, not the unmodified D and not a counterexample to all partitions. Erasing the independent total G track (U2549) is exact for source truth; alternatively making it one private block can remove its public trace but then the full local block may be enormous. No claim that every semantic quotient must retain it.

## 6. Executed finite audit
Enumerated all 16 Boolean predicates per block on one shared bit x and one distinct private bit. All 16 receipt banks C(b,w) for one witness bit. Checked 4096 root/system pairs, 24576 universal branch outcomes. For each root verified global winning iff unique allowed shared sign with both local satisfiabilities, and per-fill equivalence to domain-pinned exact SAT including both-sign and no-sign cases. Zero discrepancies.
Reproduction:
    from itertools import product
    cases=branches=0
    for F,G in product(range(16),repeat=2):
      for bank in range(16):
        C=lambda b,w: bool((bank>>(2*b+w))&1)
        allowed=[b for b in (0,1) if any(C(b,w) for w in (0,1))]
        expected=len(allowed)==1 and all(any((P>>(2*allowed[0]+y))&1 for y in (0,1)) for P in (F,G))
        hi=[]
        for w0,w1 in product((0,1),repeat=2):
          hi.append(not(C(0,w0) and C(1,w1)));branches+=1
        for P in (F,G):
          h=any(C(b,w) and bool((P>>(2*b+y))&1) for b,w,y in product((0,1),repeat=3))
          l=any(bool((P>>(2*b+y))&1) for b in allowed for y in (0,1))
          assert h==l;hi.append(h);branches+=1
        assert all(hi)==expected;cases+=1
    print(cases,branches)

## 7. Remaining edge and PIAC
Next smallest sufficient acquisition: for the genuine unmodified D tableau, derive one fixed authenticated partition with b,d and a deterministic or two-sign circuit for ONLY its actual shared boundary, on at least unbounded large members of the actual fixed H_sep/L progression, with the inequalities above. Need not encode private values or all possible projected boundary assignments. P=NP supplies local SAT decisions on explicitly materialized blocks, not the common boundary assignment at a compact scale. The generic microscopic partition fails by the countercontrol, and no compact semantic partition for actual D has been acquired.

PIAC: if a separately fixed exact indexed source for canonical hard function admits the same signed boundary compiler on every YES, uniform random challenge among conflict and fill challenges does NOT yield constant soundness: one conflicting witness pair or one failed block can have exponentially small mass. Cannot substitute this local universal game for a constant-gap public-coin protocol or infer a PIAC exponent crossing. A genuine gap amplification preserving the separator budget would be a further premise. No relativization/algebrization bypass shown; finite gluing is combinatorial, no unrestricted lower bound, deterministic FLMV/Williams not invoked. P versus NP OPEN.
