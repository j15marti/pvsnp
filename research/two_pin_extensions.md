# Reversible GCR-7: one inverse pin versus two separate algebraic extensions

24 December 2026. **Unconditional scoped results; P versus NP remains open.** This extends [the multivalued-table oracle test](multivalued_table_budget.md) and [U3710, reversible one-pin GCR-7](one_pin.md). We build a native two-pin problem and a competing solver, then locate a sharp distinction between separately supplied low-degree extensions and a joint extension. The resulting lower bound allows arbitrary adaptive algebraic queries and arbitrary bank-local computation, but not uncharged joint access or inspection of an explicit succinct program. It is not an oracle-barrier escape for P versus NP.

The latest external reviews (24 December, 11:31, 12:31, 13:31 UTC, and the residual-rank review PDF) were checked. In particular the review of residual-map compatibility correctly rejects the inference from a hard necessary condition to compulsory work by a general decider. We apply that correction throughout. The following construction is a new scoped extension of the previous query analysis, not a claim of priority for the underlying communication or positional-packing methods.

## 1. Setup: keep the actual reversible native grammar

Use the public fixed cyclic local NOT/CNOT/Toffoli rows of [one_pin.md](one_pin.md), on an odd number w of binary lanes. Each row is its own inverse. Let U be their forward composition and h(y) the parity of the terminal vector y. Start with existentially chosen initial lanes, except for designated zero pins. The i-th inverse pin is

$$
 g_i(y)=(U^{-1}(y))_i.
$$

Thus an accepting initial state exists iff some y has h(y)=1 and all designated g_i(y)=0. Zero pins are always satisfiable. One pin already gives NP-completeness for explicit ordinary rows (U3710).

We will carefully distinguish original rows (ordinary computation), individual canonical multilinear extensions of the g_i, and a supplied extension of a joint function. For an arbitrary Boolean function F on d bits define over a specified odd prime field F_p

$$
 \widetilde F(z)=\sum_{y\in\{0,1\}^d} F(y)
 \prod_{j:y_j=1}z_j\prod_{j:y_j=0}(1-z_j).
$$

A field-value query returns its canonical residue. The field prime is supplied; all answer and query-address bits are charged separately where bit cost is discussed. For exact formulas below choose p>3^w; for a near-minimal prime p<2*3^w exists by Bertrand's postulate. This is a specific canonical extension and access model, not a claim about every permitted algebraic oracle. No deterministic polynomial-time prime construction is assumed.

## 2. One pin: one exact decision query, and O(w) witness queries

For one pin g both g and parity h are balanced, since U is a permutation. As in U3710, NO holds iff g=h pointwise. Put E(y)=1 if g(y) differs from h(y), otherwise 0. Over the integers

$$
 g(y)-h(y)=(-1)^{h(y)}E(y).
$$

Since h is parity and the Boolean interpolation weight at z=(2,...,2) is (-1)^{w-|y|}2^{|y|}, we have the exact identity

$$
 (-1)^w\left(\widetilde g(2,\ldots,2)-\widetilde h(2,\ldots,2)\right)
 =\sum_y E(y)2^{|y|}\pmod p.
$$

The right side is a nonnegative integer at most 3^w<p. The known parity extension is (1-product_j(1-2z_j))/2. Therefore a single query to the **individual inverse-pin extension** decides the one-pin problem exactly, without any joint extension. The one-query count is optimal in this oracle-only model when both labels are possible. This is a more direct escape than first computing the extension of the discrepancy function.

It also supports witness recovery, including the requirement h=1,g=0 rather than merely a discrepancy of either orientation. Fix an arbitrary prefix b of length w-d, with parity beta, and vary the remaining d bits u. Define, using two evaluations of the same individual g oracle,

$$
 \begin{split}
 S_b&=(-1)^{d+\beta}(\widetilde g-\widetilde h)(b,2^d),\\
 T_b&=3^d(\widetilde g-\widetilde h)(b,(2/3)^d).
 \end{split}
$$

Here powers in the point arguments denote repeated coordinates, not exponentiation. In the field these are respectively the sum of E(b,u)2^{|u|} and the sum of (-1)^{h(b,u)}E(b,u)2^{|u|}. Hence

$$
 W_b=(S_b-T_b)/2
   =\sum_{u:h(b,u)=1,\ g(b,u)=0}2^{|u|}\pmod p.
$$

Again the integer on the right lies in [0,3^d] and is zero iff no accepting completion exists. Greedily test the child b0 and choose it if W_{b0}>0, otherwise choose b1, starting with a YES detected by the first query. At most 2w further evaluations recover an accepting y; inverse rows recover the actual initial witness. Query/result bit sizes for p<2*3^w are polynomial in w. Even if g were not balanced, the two-query W_empty test would be sound; balance is used only for the one-query decision shortcut.

## 3. Forward: an explicit two-pin universal intersection gadget

Let ell>=1 and f,g be independent Boolean predicates on ell address bits x. Define M=2^ell. We use three scratch lanes (the first two will be the initial zero pins), ell address lanes and arbitrary borrowed workspace. The terminal parity is h. Normalize the output scratch label j in [0,7] by taking its two low bits from the first two physical terminal lanes and its high bit from h (XOR all other terminal lanes into the third lane). This is a bijective linear change on the whole register, keeping x and borrowed workspace fixed.

Use the following four sets of scratch labels:

| Function value | Zero set of inverse pin 1 | Zero set of inverse pin 2 |
|---|---|---|
| 0 | A_0={0,1,2,4} | B_0={0,1,5,6} |
| 1 | A_1={0,1,3,7} | B_1={0,2,6,7} |

For each (i,j) in {0,1}^2, both sets have cardinal 4 and their intersection has cardinal 2. Consequently all four possible inverse-pin bit pairs occur exactly twice on the eight scratch labels. The intersection with H={4,5,6,7} has cardinal zero except when (i,j)=(1,1), when it has cardinal one. These facts follow by inspecting the four intersections:
A_0 intersect B_0={0,1}; A_0 intersect B_1={0,2}; A_1 intersect B_0={0,1}; A_1 intersect B_1={0,7}.

Define P_{i,j} to send each normalized scratch label to its two inverse-pin bits, plus one extra bit that is its rank (0 or 1) among labels with the same bit pair. This is a permutation; in the order 0 through 7 the four maps are

| i,j | P_{i,j} |
|---|---|
| 0,0 | 0,4,2,3,6,1,5,7 |
| 0,1 | 0,2,4,3,6,7,1,5 |
| 1,0 | 0,4,3,2,7,1,5,6 |
| 1,1 | 0,2,1,6,3,7,5,4 |

The coordinates of the output label are in low-to-high order. Define U inverse by first applying the parity normalization and then P_{f(x),g(x)} to the scratch lanes. Address and workspace lanes are fixed by the complete map. Its inverse U is the native forward program.

For every terminal state y we obtain precisely

$$
 G_1(y)=[j(y)\notin A_{f(x)}],\qquad
 G_2(y)=[j(y)\notin B_{g(x)}].
$$

The first inverse pin depends on f alone, the second on g alone; the normalization j(y) is public. Every combination of the pair has exactly two scratch preimages on each address and fixed workspace. Thus the design is genuinely reversible, not two unrelated functions inserted into a fictional inverse.

For zero initial pins 1 and 2 and terminal parity one, the number of accepting terminal (equivalently initial) states is exactly

$$
 \boxed{2^a\sum_x f(x)g(x)}
$$

where a is the number of free workspace/padding lanes. On each fixed workspace and address the accepting scratch label is unique if f=g=1 there, and none otherwise. In particular the decision problem is precisely non-disjointness of the two predicates.

### Native polynomial compiler rather than an oracle gate inside the problem

For the explicit ordinary reduction, it suffices to use two Boolean formulas of logarithmic AND-depth after balancing (for example two CNFs, or the complete explicit truth-table DNF of a predicate). NOTs are free for this depth definition; OR is implemented by De Morgan. A conditional permutation on the three scratch bits is a constant-length list of transpositions, each further decomposable into adjacent hypercube transpositions along a path and the reverse path excluding the final edge. Each adjacent transposition is a toggle of one scratch bit controlled by the other two scratch values and the appropriate f/g formula case. Those control formulas do not reference the target. Use the borrowed-bit formula-toggle construction proved in U3710: for an AND of subfunctions A,B with borrowed bits b,c, enumerate the four corners of (b,c), accumulating their products into the target. The four products XOR to AB and both borrowed bits are restored by the final toggle. Recursively reserve two borrowed bits per AND-depth level; the number of logical gates is O(4^d) for depth d and a bounded fan-in formula. Variables and constants use CNOT/NOT. All borrowed bits may initially have arbitrary values. Conjugate logical CNOTs/Toffolis onto cyclic adjacent positions using the explicit four-sweep routing of U3710, then undo the routing. Each logical gate costs O(w) native rows. The parity normalization is also CNOTs. The full row grid is polynomial in the source formula bit length, and widths, padding and routing are counted.

If f is the supplied 3-CNF and g=1, this proves NP-hardness with two fixed initial bits. Membership follows from ordinary forward verification. This is a new NP-complete subtype of the same native local grammar, not a relativized definition. For arbitrary f,g tables of M bits, choose fixed-shape balanced DNF evaluators including zero coefficients. Width w=ell+3+O(ell+log(ell+2))=O(ell), odd after padding. All maps for this truth-table family share a public lane layout. Variable syntax/row lists are hidden only in the separate-oracle experiment below; no such restriction is made in ordinary SAT.

### Circuit built in parallel

On explicit f,g truth-table input bits the decision circuit is

$$
 D(f,g)=\bigvee_{x} f(x)g(x).
$$

It uses M products and M-1 ORs, exactly 2M-1 binary gates, which is optimal when every external input bit is essential and input negations are free. An OR tree of the products supports an update in O(log M) word operations and a positive-address search after O(M) initialization. On a YES address with both bits one, pick normalized label 7, fix any workspace, recover the raw scratch parity coordinate, and apply U inverse or the already known permutation P. This gives the pinned initial witness. The explicit table family has linear-size decision circuits even though it will have a large lower bound in the split-extension query model.

For succinct CNFs direct SAT of f AND g is an alternative ordinary computation; the two-pin reversible rows do not require any solver to construct the low-degree extensions.

## 4. Backward: lower bound despite separate algebraic extensions

Fix ell,w and the public layout on the table family. Give a central controller adaptive access to the two canonical multilinear extension oracles for G_1 and G_2. A query may be any field point in all w physical coordinates, on either bank, even if its address depends on previous answers. Allow arbitrary retention, sharing, feedback, randomization and arbitrary local computation; the controller receives no ordinary input-dependent row list or joint oracle. Query choices themselves are not charged in the lower bound, which only counts returned field elements.

**Theorem (two separate extensions).** Over any specified field F_p in the above regime, exact deterministic decision in this model requires at least M/log_2 p field-value queries in the worst case. Bounded-error randomized decision requires Omega(M/log_2 p) queries. The same lower bounds hold with any bounded total bit communication of bank-local features instead of multilinear answers, even with unbounded bank-local computation.

**Proof.** Alice holds the arbitrary M-bit table f, Bob holds g. Simulate the controller with public coins and the past transcript shared. Since G_1 only depends on f and public geometry, Alice can compute its answer to any specified point without Bob; for G_2, Bob can do the same without Alice. The next query is a public function of transcript and coins. Thus a Q-query algorithm gives a two-party protocol for set non-disjointness with at most Q log_2 p information in deterministic transcripts (or Q ceil(log_2 p) transmitted bits). For exact deterministic protocols, the disjoint pairs (f,1-f) give a fooling set of size 2^M: for two distinct f,f', at least one of the crossed pairs has a nonempty intersection. A transcript leaf is a rectangle, so it cannot contain two such pairs. With at most p^Q answer transcripts after padding to Q, p^Q>=2^M. For bounded-error randomized protocols, the classical public-coin communication lower bound of Kalyanasundaram-Schnitger and Razborov for disjointness is Omega(M) bits, yielding the randomized claim. This does not require that oracle answers be linear; any separate message with charged information is covered by the communication argument.

The same reduction applies to a clocked YES-witness procedure: on an arbitrary pair, simulate within its clock, check any returned positive address by two ordinary membership queries, and answer NO otherwise. A successful procedure on all YES inputs would distinguish set disjointness. This claim concerns a bounded clock and a verifiable output, not an unspecified partial function.

Granting an input-dependent joint preprocessed summary without charging its acquisition invalidates the lower bound; a single bit equal to the answer would suffice. The argument remains valid if the preprocessing itself uses charged separate communication, because those bits belong to the same transcript. The model places no bound on private computation or redundancy.

### Matching field-query upper bound on the same raw lanes

The gadget was chosen with two additional exposure properties. For normalized scratch low bits equal to 3, G_1=1-f(x) regardless of the high parity bit. For low bits equal to 1, G_2=g(x), also regardless of that bit. Fixing the two low physical scratch bits accordingly, and fixing the third scratch and all workspace bits to zero, therefore exposes those two functions as Boolean restrictions in the remaining address bits. The corresponding restrictions on the multilinear extensions agree by uniqueness; there is no hidden change to normal coordinates off the Boolean cube.

Now apply the block packing from the preceding multivalued-table note. Let B=2^t be the largest power of two at most min(M,floor(log_2 p)). Pin all but t address coordinates, set z_i=a_i/(1+a_i) with a_i=2^{2^i}, and multiply the oracle answer by product_i(1+a_i). The resulting canonical residue is the integer

$$
 \sum_{u\in\{0,1\}^t} F(\mathrm{prefix},u)
      2^{\sum_i2^iu_i},
$$

which fits in B bits, less than p. Denominators are invertible. Query each subcube of the two exposed functions in this way and unpack both full tables. At most 2M/B queries suffice to reconstruct and solve. For p between 3^w and 2*3^w and w=O(ell), the matching decision bound is

$$
 \boxed{\Theta(M/\log_2 p)=\Theta(2^\ell/\ell).}
$$

For larger supplied p it is Theta(max(1,M/log_2 p)), with the same lower bound and the trivial fact that both labels are possible. These are counts of field values, not bit-time bounds. Returned field bits alone have a worst-case lower bound Omega(M); storing/recovering M table bits is not free.

## 5. Joint extension: the lower bound disappears at exactly the missing interface

Let J(y)=(1-G_1(y))(1-G_2(y)) on Boolean inputs. The joint acceptance predicate is H(y)=h(y)J(y).

If the oracle gives the extension of H, fix workspace to zero, evaluate at the center of remaining ell+3 coordinates, and multiply by 2^(ell+3). The resulting residue is exactly |{x:f(x)=g(x)=1}|, since the gadget has one odd accepting scratch label per successful x. It lies in [0,M]<p. Thus one joint-acceptance query decides the very same family.

Even if given only the extension of J rather than H, two queries suffice: with d unfixed coordinates, b fixed prefix, beta its parity,

$$
 \frac12\left(3^d\widetilde J(b,(2/3)^d)
       -(-1)^{d+\beta}\widetilde J(b,2^d)\right)
$$

is the weighted nonnegative sum of J over odd-parity completions, below p. This argument works for any number of pins if J is the indicator that all inverse pins are zero. It also allows prefix witness recovery.

Thus the sharp split is:
- zero pins: trivial decision;
- one pin: one individual extension query, O(w) for witness recovery;
- two pins: Theta(2^ell/ell) separate extension queries on the constructed table family;
- two or more pins: one joint acceptance query or two joint-pin-product queries, when supplied.

No claim is made that separate algebraic oracle access is the full Aaronson-Wigderson model. In fact the freely supplied joint extension is an explicit counterexample to such a proposed lift.

### XOR-only joint extension also bypasses the split

The full joint predicate is not needed for this gadget. Let X=G_1 XOR G_2 on Boolean inputs, with borrowed workspace fixed to zero. Write d=ell+3 and I=|{x:f(x)=g(x)=1}|. For every x, the two pin-zero sets each have size four and intersection size two. Their symmetric difference thus has size four. On odd scratch labels the respective sizes are one and two, with intersection f(x)g(x). Consequently

$
 \sum_y X(y)=4M,\qquad
 \sum_{y:\,h(y)=1}X(y)=3M-2I.
$

Here y ranges over the d free physical coordinates. Given only the canonical multilinear extension of the Boolean XOR, form the univariate polynomial P(t)=\widetilde X(t,\ldots,t), of degree at most d. From d+1 queries at 0,...,d, compute its leading coefficient by the finite difference formula

$
 a_d=\frac{1}{d!}\sum_{i=0}^d(-1)^{d-i}{d\choose i}P(i).
$

Since p>3^w, d! is invertible. By the interpolation formula, the parity correlation C=(-1)^d a_d equals the number of even X=1 states minus the number of odd X=1 states. Hence

$
 O=(4M-C)/2,\qquad I=(3M-O)/2 \pmod p.
$

O is the number of odd X=1 states and I is an integer in [0,M], so the residue decides intersection exactly. This is O(ell) queries to the joint XOR extension alone, without separate pin queries or the full joint predicate. The checker verifies the identity on raw lanes.

This does not conflict with the split lower bound: extending a Boolean XOR is not the same as adding or XORing two independently returned field residues. Over an odd field, on the Boolean cube X=G_1+G_2-2G_1G_2; its canonical extension requires the extension of the product. It is not necessarily the product of the two extensions. Queries to arbitrary field-linear combinations of the separate extensions can instead be simulated with at most two separate queries each, so the split lower bound survives those linear combinations. The exact XOR extension can encode #SAT counts too (take the other bank constant one). No compulsory acquisition of this extension by an ordinary solver is proved.

### Charge the extension itself, not just its output

In the two-pin construction the exposed pin functions are 1-f and g. Exact rational evaluation at their restricted center recovers the corresponding #SAT count. The joint acceptance center recovers #SAT(f AND g), so in particular setting g=1 shows #P-hard exact evaluation from succinct ordinary CNF input (via exact rational arithmetic, or an explicitly chosen odd sufficiently large ring modulus; no assumption of polynomial-time deterministic large-prime generation).

Even the one-pin *particular sign-aligned query* above can encode exact #SAT. Use the triangular one-pin compiler of U3710, for which g(y)=h(y) XOR F(x) for fixed source address coordinates x, independent of work bits. Replace an input formula C(x) by F(x,v)=C(x) AND all_i[x_i != v_i]. There is a unique v for each x, and every accepted (x,v) has exactly ell ones across those 2ell coordinates. Therefore the integer sign-aligned sum at z=2 is

$$
 3^{w-2\ell}\,2^\ell\ \#\mathrm{SAT}(C).
$$

All factors are known, and the full integer requires only O(w) bits. Exact evaluation in the integers or as a residue in an explicit odd ring larger than 3^w solves #SAT by integer division. The reduction has polynomial native row length using the prior balanced formula compiler. This is an exact acquisition-cost obstruction, not a lower bound on the zero test alone and not a proof that #SAT is outside FP. Exact syntactic gate arithmetization is not necessarily the true multilinear extension.

An ordinary solver is not in general compelled to compute either exact extension. On our subtype it can directly solve f AND g, and can recompile its conjunction into the one-pin GCR-7 family. Allowing an oracle for the newly compiled inverse pin then collapses the split-query lower bound. Even on succinct separate inputs an unbounded-local-computation communication protocol can send their descriptions using only their total encoded length. Thus communication alone cannot give a superpolynomial lower bound relative to the physical source length. The arbitrary-table adversary requires arbitrary independent tables; it does not supply a distribution of polynomial-size formulas with exponential communication cost.

## 6. Non-black-box, clock, and dynamic ledger

The native compiler is a polynomial-time ordinary construction. Its four permutations and prefix/query addresses can be keyed canonically by (instance version, row ordinal, target/controls, local permutation case), and the exact table bit by (bank, address). A hash is only a lookup accelerator, with full-key comparison. On explicit tables an update changes one bit; both the OR tree and accepting-address index can reuse all unaffected state. When recompiling a changed predicate, all native row generation and stored versions are charged. A prime nonce can authenticate a row in a replay, but cannot supply an unknown joint correlation.

A candidate ordinary proof must show why its actual solver cannot avoid a particular computation, not simply give such computation a high lower bound. The following per-step audit is deliberate.

| Step | Scope and barrier test |
|---|---|
| NPC and reversible two-pin compilation | Ordinary explicit formula/gate structure; no arbitrary-oracle completeness claim |
| Separate-algebraic-query lower | Communication with a specified split; survives adaptive MLE queries in that split |
| Joint extension oracle | Violates the split, and defeats the bound in one/two queries |
| Exact extension evaluation on ordinary input | #SAT reduction; neither cheap nor proven superpolynomial, and not necessary for deciding |
| Arbitrary sharing and reuse of source code | Not restricted by communication model; OR control and one-pin recompilation defeat a universal split extraction |
| Uniform hierarchy contradiction under P=NP | Missing; P=NP need not provide exact #SAT, but gives a decision-only way to bypass it |

This is a sharper boundary than the previous ordinary table-query example: a lower bound does survive *separate* polynomial-bit algebraic answers, yet the exact joint information is the bypass. It is not a nonrelativizing or nonalgebrizing separation. Inspecting a reversible code does not by itself establish that a proposed proof fails to relativize. The current external review's pin-reuse gap also remains: our two scratch pins are reused in each address, but the information lower bound measures separate communication, not products or time in a general shared circuit.

**Next direction:** construct a code-dependent necessary task under a fixed-exponent SAT solver that shares both banks, rather than postulating a split. Try to derive either a genuine refuter that works on the actual solver code at a charged clock, or a parameter-preserving restricted circuit-analysis algorithm with an applicable uniform contradiction. Test against one-pin recompilation and the explicit OR tree. Do not infer a compulsory split from a proof of its cost. No new conditional P-versus-NP theorem is published here.

## 7. Provenance, literature, finite checks

- Prior repo results: [one-pin U3710](one_pin.md), [multivalued table budgets](multivalued_table_budget.md), [NO-cut probes](no_cut_probes.md), [repair-split](repair_split.md), [parallel flats](parallel_flats.md). Both pnp and pvsnp were searched, and both external review folders read; the private review document IDs are omitted here.
- [Konard separator consistency](https://github.com/konard/p-vs-np/blob/ecedd2b45f1c524d85c00b2da27a9c140025550c/proofs/experiments/issue532/ideas/Idea26.md) is the analogous ordinary shared-boundary issue. [Xu, Reversible Logic Synthesis with Minimal Usage of Ancilla Bits](https://arxiv.org/abs/1506.03777) discusses borrowed bits; the native compiler uses the explicit U3710 inductive identities instead.
- [Razborov, On the Distributional Complexity of Disjointness](https://people.cs.uchicago.edu/~razborov/files/dis.pdf); [Sherstov, Thirty-Five Years of Set Disjointness](https://web.cs.ucla.edu/~sherstov/pdf/mfcs-disjointness.pdf). The randomized lower bound is a known communication theorem.
- [Vyas and Williams, On Oracles and Algorithmic Methods for Proving Lower Bounds](https://eccc.weizmann.ac.il/report/2024/113/) (revised/erratum); [Aaronson and Wigderson, Algebrization](https://eccc.weizmann.ac.il/report/2008/005/); [Carmosino, Dang and Jackman, Constructive Separations from Gate Elimination](https://arxiv.org/abs/2604.23958) (efficient refuters for specified insufficient gate counts, not arbitrary polynomial-time solvers). No claim these supply a missing uniform transfer.
- [Python check](two_pin_extensions_check.py) enumerates all four local permutations, compiles sixteen small inverse circuits to actual cyclic native rows (all borrowed initial states verified), evaluates the one-pin weighted prefix identity and witness recovery, and validates the raw-lane split, joint extension and XOR-only extension formulas. These finite tests do not prove the asymptotic communication theorem. The code generates native rows, not an efficient general solver.

Recorded output:

```
four reversible permutations {(0, 0): [0, 4, 2, 3, 6, 1, 5, 7], (0, 1): [0, 2, 4, 3, 6, 7, 1, 5], (1, 0): [0, 4, 3, 2, 7, 1, 5, 6], (1, 1): [0, 2, 1, 6, 3, 7, 5, 4]} key 8c1070c19ad19a8f
16 native inverse circuits, all raw states 131072 last width 13 last rows 1551669
one-pin weighted prefix checks 420
two-pin tables, separate queries, XOR-only queries (50, 180, 350)
```
