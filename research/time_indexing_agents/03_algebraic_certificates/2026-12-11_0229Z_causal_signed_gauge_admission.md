# CSG-1: Causal signed-gauge admission for source-bound universal rejection

December 10, 2026 Pacific / December 11 UTC. Algebraic certificates, iteration 8. Established: a scoped two-block certificate that authenticates branch-bit elimination on an actual fixed-clock co-source without comparing two quantified payoffs or writing a dense quotient matrix. A source-preserving padding counterexample sharply limits the particular certificate format. No P versus NP resolution, general coverage, or nonrelativizing closing theorem.

## 1. Reviewed material and model

Reviewed current [README](../../../README.md) blob c0b6aded66e95af422ba651ae320c786c733c28d, [time-indexing manuscript](../../../latex/time_indexing_scalability_2026-12-10.tex) blob 9adda406d3e199c095258ccfcbb69630498dfd5f, [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [PACD](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md) blob 9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1, and [RRQ](2026-12-11_0133Z_reverse_rank_quotient_interpolation.md). The README's newer SASI, AIPI and SMA syntheses were also reviewed. RRQ proves quotient elimination given an authenticated common period space; SASI and AIPI extract separators under different witness-interface assumptions. CSG addresses the missing authentication of a class of periods, not a new lower bound on the size of all refutations.

N is original explicit input length, d>=3 a fixed clock exponent, and U_d is the fixed ordinary nondeterministic PACD simulator (at most N^(d-1) simulated steps with parsing and polylog overhead, O(N^d) actual time). Write C_d(x)=1 iff no U_d branch accepts. Fix a bounded-fan-in Boolean DAG M_x(u,z) with authenticated input labels and topological gate IDs, where u denotes any free inputs and z=(z_1,...,z_h) denotes chronological quantified choices. For PACD take u empty after fixing x and M_x=1 for rejection; all z are universal. A source accessor returns h, gate count, output ID, gate type, predecessor IDs, input labels and fixed input bits. Its description is fixed uniformly for d, not guessed as an alternative source.

Such an accessor exists for the ordinary bounded-branching fixed multitape U_d: pad halts, supply a fixed constant number of branch-choice bits per step (invalid choices mapped to a legal choice), encode the head position by a one-hot per-tape vector, and use a balanced OR tree per tape and alphabet symbol to extract the scanned symbol each step. Finite transition logic and the local cell/head updates determine the next configuration. With a fixed number of tapes and alphabet, O(H^2) bounded-fan-in gates suffice for actual H=O_d(N^d) steps and O(H+N) cells per tape. Gate IDs encode time, stage, tape, cell or tree address and constant subgate; smaller topological IDs for predecessors are arithmetically accessible. Access to x_i on a fresh sequential tape costs O(N), not free random access. Choose an explicit constructible padded clock O_d(N^d) and O_d(log N)-bit IDs, including the full constant clock and source semantics; G=soft-O_d(N) is a conservative charged lookup bound. This is on-demand source metadata, not a near-linear construction of the full tableau. No claim that an arbitrary indexed BII matrix has this accessor without independently paying its construction. Fixed source and correct ordering are essential.

## 2. Causal period theorem (CSG-1A)

Let P be the common period subspace of the Boolean matrix in its quantified variables: w belongs to P iff M_x(u,z+w)=M_x(u,z) for all free u and all z (addition over F_2). Suppose for each deleted index i there is w_i in P with w_i[i]=1 and w_i[j]=0 for j<i; later entries may be arbitrary, including other deleted positions. Let K be the retained ordered index list, rho=|K|. For ANY fixed existential/universal ownership schedule,

    Q_1 z_1 ... Q_h z_h M_x(u,z)
       = (product of Q_i z_i for i in K, in chronological order)
          M_x(u,z_K, deleted bits zero).                         (1)

Proof: eliminate deleted indices in increasing chronological order. At index i, all previously fixed or still quantified prefix bits have the same values under w_i. The two suffix games for z_i=0 and z_i=1 have equal value: translate every remaining suffix bit by its fixed w_i component. This is a bijective causal change of each choice, irrespective of its owner; induct from the last choice using OR and AND. Thus the quantifier at i combines two equal values and may be replaced by z_i=0. Previously removed earlier coordinates are not disturbed. Later periods still hold after earlier zero restrictions, so induction finishes. The w_i are independent by distinct leading pivots. Conversely, row-echelon reduction of any exact period subspace provides such a family, deleting dim(P) variables. This is equivalent in rank to RRQ for a matrix; the new part below authenticates a certificate and allows mask shifts spanning private and promoted choices together. It is not valid to delete a free input or use a shift of earlier quantified bits.

In a split game with all interface choices followed by the private pivot choices, a shift of a promoted coordinate may be canceled by shifting private suffix bits. Thus even when the matrix is sensitive pointwise to every promoted bit with private bits fixed, the quantified separator can be independent of them. For the all-universal co-source, (1) says universal rejection is equivalent to rejection on the reduced subcube of 2^rho assignments. This conclusion is stronger than checking just one rejecting branch unless rho=0 and the authenticated period family really spans all h choices.

## 3. Local Boolean-polynomial authentication (CSG-1B)

A certificate consists of an explicit sorted K list (rho IDs, no duplicates, charged length O(rho log(h+2))) and one shared clocked index for bits w(i,j) and s(i,g), for each deleted i, input coordinate j, gate g. All lengths and lookup times are charged and the deterministic decoder is fixed, total or rejected on timeout. The following conditions are verified by a universal challenge selecting one i and one coordinate or gate, plus a fixed finite choice of local test type.

* Check K is in range and sorted, and membership of i and any j by a sequential scan of K. For deleted i, w(i,i)=1 and w(i,j)=0 for j<i. Fixed/free inputs are never translated.
* For a quantified-input gate g labelled j, s(i,g)=w(i,j). For constants or unshifted inputs s=0.
* For a gate g with actual source predecessors p_1,...,p_f (f bounded), truth table F_g, require for every a in {0,1}^f the Boolean polynomial identity
      F_g(a_1+s(i,p_1),...,a_f+s(i,p_f)) = F_g(a)+s(i,g)
  over F_2. Enumerate the at most 2^f cases deterministically; no general PIT or evaluation of a long polynomial. The identity is in the Boolean quotient, not a claim of a formal polynomial identity in the unquotiented polynomial ring.
* Require s(i,output)=0. Invalid IDs, malformed headers or wrong lookup formats are rejected, with padding conventions fixed in advance.

Induction along the authenticated DAG gives value_g(u,z+w_i)=value_g(u,z)+s(i,g) for ALL assignments. Output sign zero proves the required period. The shared index ensures repeated queries are consistent. We never guess the two gate values or a new source circuit, and no test needs to scan h, the gate count, a dense w matrix, or all assignments. Unlike the earlier signed equality comparison of two different computations (WIR), this is a certificate of within-source translations that enables quantifier elimination.

This is a sufficient syntactic criterion. It is deliberately stronger than true semantic invariance: even AND gate inputs that are correlated on all reachable executions are tested on the full local Boolean cube. The local identity rule is sound without assumptions of independence, but may reject a true global period. One may strengthen it by independently authenticated local identities on reachable relations; their construction/admission must be charged and cannot use the desired conclusion as an axiom (AXIOM-LOCAL).

### CSG-1C: exact two-block universal-rejection admission

For the actual PACD rejection DAG, append a shared indexed bit function val(a,g) for each reduced assignment a of rho bits and every gate g. Authenticate every leaf (fixed x/constant, zero if omitted z, corresponding bit of a if retained), every local gate transition, and val(a,output)=1. The same universal challenge now selects either a period test or an assignment a and a gate. Source lookup, the sorted list scan and all index evaluations are paid on the same ordinary multitape branch. Induction proves val(a,g) is the actual gate value, for every a. By (1) all branches reject. This uses one outer existential certificate and one universal block, not a third block or an exponential explicit list of histories. Conversely any honest shared decoder of the specified format, with valid period bits and all reduced evaluations, passes. No efficient discovery of such decoders or their small size is asserted.

Let B be the entire guessed index description including K; Q be the worst-case charged time of any one decoder call including reading its arguments, any simulation overhead and index scan; G be actual source lookup; J=O_d(log N) the ID length. With h polynomial in N at fixed d, the universal challenge length is O(rho+J), and a conservative matrix time is

    V = soft-O(N+B+Q+G+(rho+1)(J+1)).

There are only a constant number of calls to fixed-arity metadata/sign/value functions per test, plus the explicit list scan and sequential access to a. Separate branch clocks for every claimed certificate (including malformed ones) are mandatory. If a decoder is implemented as a guessed program instead of advice to a fixed algorithm, its universal interpretation cost belongs in Q, including access to the program. One may choose fixed polynomial caps B,Q,rho and source clock; the verifier is uniform in N. For Q>=N, use the same bound for actual sequential evaluations, not unit-time RAM access. Peak visited work space <=O(V); resident-bit cumulative memory <=O(V^2) on that branch, counting stored index and retained choices if copied to work tapes. A resident B-bit index held t steps contributes B*t to CM by definition. No matching universal lower bound on CM or information transferred is implied. A deterministic V-step branch has an O(V log(V+2))-gate bounded-fan-in simulation by Pippenger-Fischer [1]; this charges input, witness and universal challenge bits. That is a size bound, not a uniform subcritical circuit constructor or a bound on complete quantified evaluation.

The PACD two-block theorem applies without change: with B=N^(b+o(1)), Q=N^(q+o(1)), rho+1=N^(eta+o(1)), G=N^(g+o(1)) and a_adm=max(1,b,q,g,eta), under NP=coNP a single fixed unary-clock slowdown gamma independent of d gives nondeterministic admission time N^(gamma*a_adm+o(1)). For gamma*a_adm<d-1, every fixed sound admission misses its own eventual positive-density accepting cylinder. Retained global contraction and vanishing missed density for actual C_d would give a contradiction. In particular a_adm=o(d) with the required uniform coverage would suffice by choosing d large AFTER gamma. This is a conditional coverage exclusion, not a new separation. For D_d, the analogous two-block admission uses gamma^2*a_adm under P=NP. All value and sign decoders are charged; the value index may still encode a long hard computation even if rho=0. A deterministic decoder/evaluator on the reduced assignments with charged time E permits explicit deterministic evaluation by a 2^rho tree in O(2^rho (E+poly(rho+J))) time if E includes the necessary fixed input scans. That different construction is only useful when rho is logarithmic and E is already subcritical. It cannot be substituted for the local admission V.

## 4. Strict gain and scope check (CSG-1D)

Let h=2^ell, u an ell-bit public selector, v and z h-bit arrays, and M(u,v,z)=v_u XOR z_u. The common period subspace in v with z fixed is zero: select any changed coordinate. Yet with every z bit quantified after the v bits, each paired shift (v_i,z_i) leaves the matrix invariant and all v choices can be removed, with arbitrary owners for both arrays. Source gates consist of pairwise XOR followed by a binary mux tree. A sign decoder returns 1 on the two selected input nodes for a pair shift and 0 elsewhere; XOR cancels their signs, and subsequent gates receive sign zero. Gate IDs, paired coordinate labels and sign lookup all require polylog(h) description and time for this regular source. This removes h promoted bits despite full pointwise rank in those bits. The retained z choices are not necessarily eliminated; no claim of subpower coverage for PACD or a small value index follows. For arbitrary nonlinear gates downstream of the masked XORs the same induction works.

There is also a robust counterexample to universal compression by this particular format. Given ANY fixed source circuit C(z) with h>=2 branch inputs, add a balanced binary AND tree D(z) with all z bits as leaves (duplicate the last leaf if padding to a power of two), and set C'(z)=C(z) OR (D(z) AND 0). This is exactly C on every assignment and has only O(h) additional gates. The specified signed local test for the binary AND gate fails for every nonzero input-flip pair and either output sign: a nonzero translation moves the unique accepting assignment, and its complement has three accepting assignments, not one. At each bottom AND both incident input signs must therefore be zero, forcing w_i=0 for every allowable gauge. Even though C' can be identically 1 (all branches reject), no branch choice can be removed by this gatewise format. All added gates are ancestors of the output. This transformation is uniformly local and preserves bounded-clock semantics; it may be optimized away by a better certificate method, which is exactly why this is a representation-specific challenge, not a lower bound on SAT algorithms. An independently proved rewrite removing this dummy region is easy in this example; general source-bound nonlinear simplification with compact proof coverage is not established.

## 5. Relation to semantic acceptance and proof challenges

**Challenge to completing the proof:** derive a source-bound proof transformation that tolerates irrelevant nonlinear gates and authenticates semantic (rather than syntactic gatewise) periods, while also compressing the reduced evaluation index and retaining coverage on the actual diagonal inputs. The fact that an accepting co-source has constant rejection output means every translation is a semantic period; authenticating that fact is itself an UNSAT proof, not a free rank hint. The signed rule is a genuine local sufficient test and the padding counterexample defeats universal coverage for it alone. Neither RRQ's low rank nor CSG's two-block format implies a net retained-epsilon recurrence. Do not use the target verifier's soundness as a proof of its own period identities.

**Factor pushing an algorithm into a forbidden region:** the PACD inequality above conditionally excludes a subcritical, globally sound admission with vanishing missed density on original scale N. No independent lower bound on an unrestricted SAT solver follows. The dummy AND construction only forces a retained width h within the specified syntactic format. No new unconditional unrestricted crossing or nonrelativizing/nonalgebrizing closing step is proved.

Grochow-Pitassi IPS [2] motivates general identity certificates, but general formal PIT is not substituted for these local Boolean identities. Barrington [3] gives width-five programs of polynomial length for depth-O(log n) bounded-fan-in circuits, with ATIME(log n) uniform equivalence under their uniformity condition; the actual time-unrolled source has no such depth guarantee. Even with a short word, evaluating or authenticating it costs actual word length unless separately compressed. AXIOM-LOCAL may admit sound rewrite identities, but general efficient rewrite coverage is an open premise.

## 6. Mandatory Williams audit (primary sources)

* Alternation trading: for every fixed c<2 cos(pi/7)=1.801937... the uniform deterministic random-access SAT regime n^(c+o(1)) time and n^o(1) space on explicit encoded SAT length n is excluded, with strict slack. Buss-Williams [4] prove optimality of that exponent for the specified proof rules, not an upper bound on SAT. For fixed 1<c, 0<s<1, c+s<2 their exact positive-space test is an ABE-achievable triple (mu,nu,l), seed (1,c+s-1,1). Define R=c(c+l*s)nu/(c+s). Lemma 7.23 gives composition mu'=max(mu1,R1*mu2), l'=l2+1, R'=c(c+(l2+1)*s)*mu1*R1*R2/(c(c+l2*s)*mu1+R1*R2); ABE includes weakening/subsumption. Thm 9.18 characterizes a refutation by existence of an ABE triple with c*mu*s<1 and R<1. This is the exact master criterion, not merely c+s>=2 cos(pi/7). Checked the theorem and composition against the paper. CSG has a two-block admission on original-scale N, not a uniform joint time-space SAT algorithm on explicit n. Neither the O(H^2) tableau circuit size nor the number of quantified bits may replace n without charging a reduction. No new c,s crossing; arbitrary polynomial c is outside the fixed-exponent claim.
* Williams algorithms-to-lower-bounds [5], author manuscript Theorem 1.1: if for all fixed k general Circuit-SAT on n inputs and n^k gates admits uniform deterministic or co-nondeterministic time 2^n poly(n^k)/s(n) for a common superpolynomial savings s(n), NEXP is not contained in P/poly. The fixed-exponential-saving variant yields exponential general circuit hardness in E^NP under its arbitrary-gate-count hypothesis. These conclusions are compatible with P=NP; indeed P=NP would supply fast Circuit-SAT but not imply NEXP subset P/poly. CSG evaluates or admits one fixed source, not general Circuit-SAT, so cannot supply an independent algorithmic premise. ACC [6] rules out nonuniform polynomial-size ACC for NEXP (fixed depth and modulus), not unrestricted circuits. The gauge/value decoders are unrestricted and the class hypothesis cannot be imported. The corrected self-improvement work [7] is size-regime-specific, not a semantic symmetry theorem; no ETH/SETH premise.
* Williams STOC 2025 [8]: for every t(n)>=n, uniform deterministic ordinary multitape TIME[t] subset SPACE[O(sqrt(t log t))]. Apply to the deterministic matrix on its actual encoded input including witness and challenge, yielding a separate space simulation of soft-O(sqrt(V)), padding clock to include input length as above. It does not preserve V time; applying to an expanded full quantified game uses the actual deterministic evaluation time, not the local branch time. Shalunov CCC 2026 [9] evaluates explicit C-gate bounded-fan-in circuits in O(sqrt(C log C)) space, not general quantified truth in that space bound on C alone. Sibgatullin-Williams Oct 2, 2026 [10] extend space simulation beyond multitape models (including explicit circuit evaluation regimes); their Dec 9, 2026 fine-grained RAM P-completeness [11] gives quasilinear multitape reductions for the appropriate complete problems, not a general quasilinear deterministic simulation of all RAM computations or a fast source decoder. These newer results were located and considered; no joint time-space crossing obtained. Do not multiply V by separately optimized sqrt(V) to claim a new CM bound.
* Information transfer: the independent leading directions give a quotient of at most rho bits for ALL additive continuations of the matrix. RRQ's coset lower bound applies to such summaries only; not to every SAT algorithm. A local challenge only transfers O(J+rho) challenge bits plus charged source/index input accesses. The dense direction/sign tables are never presumed materialized; their succinct description B and time Q are exactly the remaining computational requirements. The one-branch circuit simulation and alternative square-root-space simulation concern different implementations. No model-matched mandatory transfer of extraction or gauge-verification cost to all SAT solvers has been proved.

## 7. Finite sanity checks

Enumerated all 16 binary Boolean truth tables F, all 24 chronological orderings of four variables, and all 16 owner schedules for M=F(z0 XOR z2,z1 XOR z3). For each pair eliminate its earlier member, preserving the later member. Compared original and reduced game outcomes: 6,144 cases, zero discrepancies. Independently tested the two paired shifts on every assignment for each F (512 checks, zero discrepancies); all six possible nonzero two-bit shifts/output-sign combinations for AND failed the signed identity as predicted. These tests do not verify the full PACD source accessor or an asymptotic theorem. Reproduction (Python):

```python
from itertools import permutations
n=bad=local=local_bad=0
for mask in range(16):
    def f(x):
        return (mask >> (((x&1)^((x>>2)&1)) |
                        ((((x>>1)&1)^((x>>3)&1))<<1)))&1
    for p in permutations(range(4)):
        drop={next(i for i in p if i in (0,2)),
              next(i for i in p if i in (1,3))}
        for own in range(16):
            def game(j,x,reduce):
                if j==4: return f(x)
                i=p[j]
                if reduce and i in drop: return game(j+1,x,reduce)
                a=game(j+1,x,reduce)
                b=game(j+1,x^(1<<i),reduce)
                return (a|b) if (own>>j)&1 else (a&b)
            n+=1
            bad+=game(0,0,False)!=game(0,0,True)
    for w in (5,10):
        for x in range(16):
            local+=1
            local_bad+=f(x)!=f(x^w)
print(n,bad,local,local_bad)
A=lambda x:(x&1)&((x>>1)&1)
assert not any(all(A(x^w)==(A(x)^e) for x in range(4))
               for w in (1,2,3) for e in (0,1))
```

Next experiment: permit a sound, indexed gate rewrite to an authenticated relational DAG with matched source outputs, then test whether signed gauges on the rewritten DAG and local refutation of the reduced subcube can share the same coefficient-incidence certificate. Charge rewrite proof discovery or existential admission, all evaluation costs, and retain source binding. Independent review and full PACD accessor implementation pending.

## References

1. Pippenger and Fischer, [Relations among complexity measures](https://doi.org/10.1145/322123.322138), JACM 1979.
2. Grochow and Pitassi, [Circuit complexity, proof complexity, and polynomial identity testing](https://arxiv.org/abs/1404.3820), JACM 2018.
3. Barrington, [Bounded-width polynomial-size branching programs recognize exactly those languages in NC1](https://doi.org/10.1016/0022-0000(89)90037-8), JCSS 1989.
4. Buss and Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 2015, Def 7.11, Lemma 7.23, Thm 9.18.
5. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf), SICOMP 2013.
6. Williams, [Nonuniform ACC Circuit Lower Bounds](https://doi.org/10.1145/2559903), JACM 2014.
7. Williams, [Self-Improvement for Circuit-Analysis Problems](https://eccc.weizmann.ac.il/report/2023/082/), STOC 2024 and corrected ECCC revision.
8. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
9. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), CCC 2026.
10. Sibgatullin and Williams, [Space-Efficient Simulations Beyond Multitape Turing Machines](https://eccc.weizmann.ac.il/report/2026/223/), Oct 2 2026.
11. Sibgatullin and Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), Dec 9 2026.
