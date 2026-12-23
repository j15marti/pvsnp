# Multivalued arithmetic tables: optimal row budgets and an algebraic-oracle test

**Status: unconditional within stated representation/query models. P versus NP remains open.** This strengthens the [fixed-arity signed-power capacity note](power_arity_capacity.md) by allowing every numerical state to matter and by charging both the number of rows and the bits in their arithmetic constants. It also gives a concrete low-degree-extension counterexample to a proposed adversarial lift. No priority claim or unrestricted separation is made.

The external hourly review (2026-12-23 07:31 UTC) correctly asks for a stepwise oracle audit: the algorithmic-method connection theorem is not itself a blanket nonrelativization result. We therefore give both an ordinary bit-query and a canonical multilinear-extension query analysis of exactly the same source, including the bit cost of field answers. The prior fixed-arity proof is not invalidated; this is a different, more expressive grammar.

## 1. Native arithmetic language

Declare N variables over the N signed consecutive integers from -floor(N/2) through N-1-floor(N/2); equivalently use labels in [0,q-1] for q=N after adding floor(N/2). We also study an independent common q>=2. Fix r>=3. A row mentions j<=r distinct variables with labels u_0,...,u_{j-1}. It carries an explicitly charged q^j-bit nonnegative integer K (leading zeros allowed). Define I=sum_{a=0}^{j-1} q^a u_a. Require

$$
       K \bmod 2^{I+1} \ \ge\ 2^I. \tag{1}
$$

This is exactly bit I of K. It realizes every j-ary relation on the common domain. The expression uses the proposed arithmetic operators and variable-dependent exponentiation with a fixed positive base. Its largest exponent is q^r; with q=N and fixed r, even directly manipulated integers have polynomial bit length in the declared variable count. A verifier can instead look up the recorded bit. Indices are binary, variables explicitly declared, and row constants are full tables, not unit-cost unbounded integers. No unrestricted exponential-expression evaluation premise.

**NP-completeness:** ordinary 3-SAT embeds by using the two labels 0 and 1, unary Boolean-domain rows and one table constraint per original clause. Pad with unused declared variables to a number N greater than the number of these rows, set q=N, and build tables at that q. Even the promise m<=N, where m is the explicitly listed row count, is therefore NP-complete. The reduction has polynomial explicit bit length (at most polynomially many tables of at most N^r bits), and certificates of N log_2 N bits are polynomially verifiable. If exactly N listed rows are desired, add always-true rows, allowing repeated tautologies. It is the general language that is NP-complete; a particular compilation template can be much easier.

Unlike the prior POWER construction, the grammar does not identify variables of the same parity. The forward compiler below exploits many distinct numerical states, and Section 4 gives a simultaneous separation witness for those states. A deterministic direct solver can enumerate q^N assignments and check each in polynomial bit time. This is only an upper bound, not a tight general solver bound.

## 2. Backward capacity: domain, arity, and row count

Take n distinguished named inputs, restricted to labels 0 and 1, with 1<=ell<=n active (the first ell). Let M=2^ell. The source family consists of every Boolean function f on the active bits, ignoring the others. An exact encoding must preserve every pin:

$$
 f(b_1,\ldots,b_\ell)=1
 \quad\Longleftrightarrow\quad
 \exists z\ F_f(b_1,\ldots,b_n,z). \tag{2}
$$

We require n named input variables, and count every auxiliary declaration. A compiler is permitted to choose a different template for each f. It is not allowed to change its formula for each pin query. Arbitrary auxiliary domains depending on the source are not free; here the common domain is predetermined by N and q. A function has 2^M possibilities across this family.

After sorting each scope, intersect all rows on the same scope into a single table. Row order, redundant rows and comments cannot add semantics. For fixed N,q there are consequently at most

$$
 2^{\sum_{j=1}^r\binom Nj q^j}
 \le 2^{O_r((Nq)^r)}
$$

distinct conjunction relations, and hence no more projected Boolean functions. This capacity estimate counts all arbitrary table contents, not only relations described by a short fixed arithmetic signature. In addition, with at most m listed rows, the number of choices is at most

$$
 (1+\sum_{j=1}^r\binom Nj2^{q^j})^{m},
$$

by using a sentinel in unused row positions of a length-m description. Its base-2 log is O_r(m(q^r+log(N+2))). For an upper budget N allowing smaller declarations with q equal to their own count, sum the counts over the at most N choices; this adds only log_2 N to the exponents. No padding assumption is required for the lower bound.

**Theorem (sharp coupled budgets).** Fix integer r>=3 and real gamma>=1. In the signed common-domain grammar q=N, among encodings with at most floor(N^gamma) rows, the smallest worst-case total variable budget for all f in (2) is

$$
 \boxed{N_*=\Theta_{r,\gamma}\left(\max\left\{n,M^{1/(r+\eta)}\right\}\right),
 \qquad \eta=\min\{\gamma,r\}.} \tag{3}
$$

Constants are allowed to depend on the fixed r,gamma. For the lower bound, the two description counts at q=N and m<=N^gamma give at most 2^{O_r(N^{r+eta})+O(log N)} distinct projections. Comparing to 2^M yields N=Omega(M^{1/(r+eta)}), and N>=n by the distinguished declarations. For a sufficiently small constant c, the fraction representable with N<=c M^{1/(r+eta)} is at most 2^{-M/2} for large M (if N<n the fraction is zero). No efficient procedure to find such a hard f from a succinct source is claimed.

The case gamma=1 is the user's coupled N variables, N values, at most N rows. Its exponent is 1/(r+1). With all scopes available (gamma>=r), it becomes 1/(2r). The previous finite-vocabulary Boolean-sign result instead gives exponent 1/r. Allowing many numerical states can genuinely help, provided the information in the table constants is paid for.

## 3. Forward generalized block compiler

Here is a uniform construction for any q>=2 with r>=3. Partition the ell active bits into r ordered blocks of sizes ell_j differing by at most one, allowing empty blocks for ell<r. In each block set

$$
 t_j=\min\{\ell_j,\lfloor\log_2(q-1)\rfloor\},
 \quad p_j=\ell_j-t_j,\quad B_j=2^{p_j}.
$$

Split into p_j prefix bits and t_j suffix bits. Build Boolean flags for every prefix pattern using a binary AND-like gate on the previous flag and the next bit, testing the required sign. The constant empty prefix flag is one. Each gate takes at most one table of arity three, has a unique Boolean output, and only O(B_j) flags are needed in a block (all prefix-tree levels). For that block create a single suffix code s_j taking values 0 through 2^{t_j}-1. Enforce the upper bound by a unary row, and enforce its binary digits against the t_j source bits by binary tables. This is a compact unique code, not a free choice of an entire suffix.

For each full prefix alpha in block j, create a carrier y_{j,alpha} with the deterministic ternary relation

$$
 y_{j,\alpha}=\begin{cases}
 1+s_j,&\text{prefix matches }\alpha,\\
 0,&\text{otherwise}.
 \end{cases}
$$

Exactly one carrier per block is active; active labels can convey 2^{t_j} distinct suffixes. For each r-tuple of full prefixes, introduce one r-ary table on its carriers. It accepts whenever any carrier is zero. For all active labels within the suffix-code ranges, it returns f evaluated on the concatenated prefixes and suffixes. Other (unreachable) labels may be accepted. Thus exactly one of these optional data tables is relevant on every source input. All auxiliary values in the constructed active bank are fixed uniquely by the pins; the chosen padding variables need not be fixed.

Counting prefix flags, carriers, suffix codes and Boolean input-domain rows gives

$$
 \begin{split}
 &N_{\rm used}=O_r\left(n+\max\{1,M^{1/r}/q\}\right),\\
 &m=O_r\left(n+\max\{1,M/q^r\}\right).
 \end{split} \tag{4}
$$

Indeed B_j=O(max(1,M^{1/r}/q)); their product is O_r(max(1,M/q^r)), using balanced block sizes. The sum of B_j is also bounded by O_r(max(1,M/q^r)) for r>=1. These bounds include the O(ell) suffix-digit rows and n input-domain rows. For ell<r the constants absorb empty-block flags. No row larger than arity r is used.

To finish Theorem (3), choose a declared N equal to a sufficiently large constant times max(n,M^{1/(r+eta)}), rounded up, and take q=N before building the tables. Since eta<=r, M^{1/r}/N is at most N times a small constant by increasing that constant in the declaration. There is room for N_used. For the row count, M/N^r<=N^eta times an arbitrarily small fixed coefficient when N is scaled up. Since eta>=1 and n<=N divided by the chosen constant, (4) fits floor(N^gamma), including rounding for small cases by enlarging the constant. Pad unused variable declarations to exactly N. This proves tightness simultaneously for all fixed gamma>=1. If desired, pad rows with tautologies after the construction to exactly N in the gamma=1 case. Padding does not interfere with (2).

### Explicit bit volume

In the interesting regime M>=n^{r+eta}, N_* is of order M^{1/(r+eta)}. At that variable scale, the row-count lower bound is Omega(M/N^r)=Omega(N^eta) by the second description count, and (4) attains O(N^eta). A worst-case input therefore needs Theta(N^eta) rows. Each row has at most N^r bits plus O_r(log N) address bits; all rows together in the constructed bank take O(M) bits, including explicit declarations, and counting 2^M source functions forces worst-case Omega(M) bits in any uniquely decodable binary description. Hence the worst-case charged bit volume at the optimal variable scale is Theta(M). The lower bound is on the worst case, not every f; simple f can have much shorter descriptions.

For a polynomial-size circuit source take ell=floor(k log_2 n) (k fixed; ell<=n for large n), so M=Theta(n^k). Each f has a direct disjunction-of-minterms circuit of O(ell M) binary gates. Equation (3) now gives Theta(max(n,n^{k/(r+eta)})). For r=3, gamma=1 and k=404 the variable budget grows as n^101. For gamma>=3, k=606 gives the same exponent. Neither is a time lower bound in source bit length; the source table already has Theta(n^k) bits.

### Exact dynamic provenance

All optional data row scopes are keyed by (block number, prefix pattern) in canonical block order. A source address has exactly one destination (row ID, base-q tuple index). There are M distinct destinations, because prefix and suffix reconstruction is injective. Store each table as a mutable bit array, not as a unit-cost giant integer. One source-bit update flips exactly one table bit; exact keys or checked hashes give provenance. A dynamic symbolic bank can omit tautological data rows and unused carrier subtrees, retaining a fixed capacity parameter q and exact reference counts. Charge rereading, initialization, allocation and all explicit serialization. A change in q may require rebuilding addresses and is not claimed to be a constant-time update.

## 4. A genuine magnitude distinction, and the circuit built in parallel

For a clean local distinction choose a domain q=2^t+1 with t>=1 and balanced blocks having length >t. Then every carrier has q reachable states: the zero inactive symbol and all 2^t positive labels, with all suffixes independently reachable under the appropriate prefix. The budget scaling is unchanged by rounding N up to the next such q when q=N in the large expansion regime. For one explicit f, use the predicate that the r suffix codes sum to zero modulo 2^t (ignoring prefixes). In every optional table, two different positive labels of any carrier induce different fibers: choose another block code to make the sum zero for one label, and zero codes for the other blocks. Inactive label zero is also distinct from each positive label: choose other active codes that make the sum nonzero for that label; the zero carrier still accepts. Thus no two carrier symbols are identified by all local contexts of this one table. This is a true q-way local semantic distinction, not a parity quotient. It does not imply hard global solving: the control f is just a modular sum.

On the entire arbitrary-table source, the SAT decision circuit is

$$
 D(f)=\bigvee_{b\in\{0,1\}^{\ell}}f(b).
$$

It has exactly M-1 fan-in-two gates for M variable table bits, by a binary OR tree and essential-input edge counting. In the compiled fixed bank all M data positions are distinct and all other entries are fixed, so this circuit also decides SAT on that template. A dynamic OR tree after O(M) initialization allows one bit update and finding a positive address in O(log M) word operations, and the known deterministic lifting rules reconstruct a witness. Printing the witness costs its explicit length. The capacity and row bounds survive even though decision is just OR. The compiler works on a full table or by enumerating a circuit truth table; it is not asserted to run in polynomial time on arbitrary succinct circuits.

For an unprocessed explicit table, any deterministic exact decision procedure in the source-bit query model requires all M reads on the zero table: the adversary may put one at any unread address. For reconstructing all of f, the same M reads are required on every input. Under a uniform independent f, reconstruction after at most h probes succeeds with probability at most 2^{h-M}, even with adaptive randomized probes. For ordinary bounded-error OR, the mixture of the zero table and a uniformly located singleton gives an Omega(M) query bound. These are source-bit query bounds, not superpolynomial in the explicit source length.

## 5. Algebraic-oracle ledger: a sharp bypass and a matching charged bound

For exactly this source, suppose instead that the machine receives the canonical multilinear extension

$$
 \widetilde f(z)=
 \sum_{b\in\{0,1\}^\ell} f(b)
       \prod_{i:b_i=1}z_i\prod_{i:b_i=0}(1-z_i)
$$

as a value-query oracle over a specified prime field F_p with p>M. Such a prime can be chosen below 2M for M>=2 by Bertrand's postulate. We treat it as supplied; no deterministic polynomial-time prime-construction claim is needed. This is one particular permitted low-degree extension, not a claim about arbitrary extensions.

**Decision:** one evaluation at z=(1/2,...,1/2) gives

$$
 M\widetilde f(z)=\sum_b f(b)\pmod p.
$$

The right side is between zero and M<p, so this decides SAT exactly. One field answer has O(ell) bits for the chosen prime. Thus the ordinary M-read adversary fails specifically when the low-degree extension is granted. This is an explicit failure of the proposed query lift, not a nonalgebrizing P-versus-NP separation.

**Reconstruction:** for arbitrary adaptive exact reconstruction using Q such field-element answers there are at most p^Q transcripts (condition on the independent random seed). Since one transcript's output represents at most one f, under uniform f the success probability is at most min(1,p^Q/2^M). Consequently deterministic exact reconstruction needs at least M/log_2 p queries; the same order holds for constant success on the uniform distribution as M grows.

A matching algorithm is a version of Kronecker substitution in the Boolean interpolation basis. Let B=2^t be the largest power of two at most min(M,floor(log_2 p)). Fix ell-t coordinates to a binary prefix, and leave t varying coordinates. Put

$$
 a_i=2^{2^i}\quad(0\le i<t),\qquad z_i=a_i/(1+a_i).
$$

The denominators are invertible: if t>=1, a_i+1<p, since a_i<=2^{B/2} and p>2^B-1; for t=0 there are no denominators. Evaluate at this point with the other coordinates pinned. Multiplying the answer by prod_i(1+a_i) produces

$$
 \sum_{u\in\{0,1\}^t} f(\mathrm{prefix},u)\,
               2^{\sum_i2^i u_i}\pmod p .
$$

The sum lies in [0,2^B-1] and p is greater than that, so its canonical residue is the exact packed B-bit truth subtable. Repeat for M/B disjoint prefixes. Thus for primes M<p<2M, exact reconstruction uses

$$
 \boxed{Q=\Theta(M/\log_2 p)=\Theta(M/\ell)}
$$

field-value queries. More generally Q=Theta(max(1,M/log_2 p)) over prime fields p>M, with the lower bound at least one. If answers are exposed as binary bits, at least M answer bits in total remain necessary for exact reconstruction. Counting answer bits, address bits, field arithmetic and output prevents confusing large word access with free information transfer. For a gigantic field a single answer may carry the entire truth table, but that answer has M or more bits.

**Ordinary circuit cost of the extension.** For an explicit table, computing the center evaluation from scratch is just the sum of its bits and requires the ordinary M-read worst case. For a succinct general Boolean circuit C, exact rational evaluation of its *multilinear extension* at the center gives #SAT(C)/2^ell. It is therefore not a free operation: computing it exactly solves #SAT. If integer modular arithmetic is preferred without finding a large prime deterministically, choose the odd ring Z/(2^{ell+1}+1)Z, where 2 is invertible and the integer count fits; the same identity holds. This is distinct from evaluating a gate-by-gate arithmetic replacement of C. For example x AND x arithmetizes to x^2, which is correct on Boolean inputs but has value 1/4 at 1/2 rather than the multilinear value 1/2. A general circuit may reuse input variables arbitrarily. Normalizing to its full multilinear polynomial can expose the missing counting task.

## 6. Direction toward an actual hierarchy contradiction

The new results isolate two separate possible escape routes rather than assert either has closed.

| Step | Proven status | Oracle/extension audit |
|---|---|---|
| Explicit arithmetic row verifier, NPC for m<=N | Ordinary uniform reduction | Does not establish completeness for arbitrary oracle-aided verifiers in same fixed grammar |
| Row/variable/bit capacity for exact pins | Counting bounded descriptions, matching dynamic compiler | Holds for explicit tables; not a claim about uncharged oracle predicates |
| M ordinary inspections on zero source | Exact ordinary bit-query lower bound | Fails under the supplied canonical extension by the center query |
| Theta(M/log p) full reconstruction | Field-answer counting and explicit packed decoder | Already allows algebraic queries, but bounds reconstruction, not arbitrary deciding algorithms |
| Fast ordinary circuit SAT via cheap center evaluation | Exact extension at center is #SAT | Not an algorithm; gate-by-gate arithmetization does not suffice |
| P=NP implies needed cheap exact extension or mandatory complete reconstruction | Not proved | No known general implication; even the explicit table OR bypass falsifies mandatory reconstruction |
| Nonrelativizing/nonalgebrizing P != NP | Open | No separation step established |

First, the sharper domain capacity shows that even q=N and m=N cannot give nearly input-preserving exact formulas for arbitrary polynomial-size circuits: choose k>r+1. Allowing auxiliary table contents and true numerical magnitudes helps, but generic witness-preserving compilation still loses the free-input parameter. An algorithm for such a compiled instance with time exponential in total N need not be fast in the original n. A decision-only reduction may bypass all of these capacity bounds. Under P=NP one can simply decide the source and emit a constant yes/no formula, so the proof cannot force a representation by using collapse alone.

Second, the algebraic oracle bypass identifies precisely which black-box assumption fails, rather than calling the whole algorithmic method nonrelativizing. Vyas and Williams study relativizing parts of algorithm-to-lower-bound connections; the nonrelativizing content of concrete lower bounds must be checked in their actual algorithms. The 2026 threshold-circuit CAPP result illustrates a successful circuit-class-specific step, not an unrestricted uniform NP lower bound. A general route needs a cheap ordinary algorithm for a necessary circuit task under P=NP together with a uniform hierarchy contradiction, or a direct unrestricted time lower bound for the chosen NP-complete language. Here a solver need not compute the exact extension at all, and its zero test at the center is exactly ordinary SAT, not #SAT.

**Next target:** distinguish a concrete code-dependent circuit task necessary under a hypothetical fixed-exponent SAT solver from exact #SAT and from full reconstruction. Any proposed algebraic shortcut must specify whether it evaluates a syntactic arithmetization or the true multilinear extension. Replay the explicit OR and modular-sum controls, and charge the real cost of obtaining the extension. The present manuscript improves the scoped compiler theorem and gives a two-way oracle test; it does not prove a new conditional separation.

## Sources and provenance

- Prior [power-arity note](power_arity_capacity.md), [attainable vectors](attainable_vector_overlap.md), [signed square entropy](signed_square_schedule_entropy.md) and the latest pvsnp [sparse tensor control](tensor_owners.md). Both pnp and pvsnp were searched for related techniques. The two external review folders and 07:31 UTC review were checked; private review document IDs are not published here.
- [Konard's separator consistency](https://github.com/konard/p-vs-np/blob/ecedd2b45f1c524d85c00b2da27a9c140025550c/proofs/experiments/issue532/ideas/Idea26.md), an exact interface model whose general compression remains open.
- [Marx, constraint-satisfaction representation and bounds](https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1807/LIPIcs.STACS.2009.1807.pdf), explicit truth-table constraints are a standard model; [ACE solver](https://github.com/xcsp3team/ACE) supports integer and table constraints. No solver code imported.
- [MIT lecture notes on Kronecker substitution](https://math.mit.edu/classes/18.783/2017/LectureNotes3.pdf), classical positional packing. The application above is a direct interpolation-basis calculation, not a claim to have invented the method.
- [Vyas and Williams, On Oracles and Algorithmic Methods for Proving Lower Bounds](https://eccc.weizmann.ac.il/report/2024/113/) (revised with erratum), [Chen, Tal and Wang, Super-quadratic Lower Bounds for Depth-2 Linear Threshold Circuits](https://eccc.weizmann.ac.il/report/2026/039/), [Aaronson and Wigderson, Algebrization](https://eccc.weizmann.ac.il/report/2008/005/), [Baker, Gill and Solovay](https://doi.org/10.1137/0204037). None establishes the missing general implication.
- [Finite checks](multivalued_table_budget_check.py): exact arithmetic bit predicate, compiler lifts, canonical single-bit update and algebraic reconstruction. The test enumerates small source assignments and directly evaluates the multilinear oracle from the full table; it is not a fast algorithm for computing it on succinct circuits or a test of the asymptotic lower bounds.

Recorded output:

```
table 3 3 2 variables 21 rows 29 source-pins 8 key 4d01d464bce9f463
table 6 3 3 variables 24 rows 35 source-pins 64 key 14fbba6ee0077bfc
table 7 3 5 variables 19 rows 27 source-pins 128 key cb75c91a55b2fd60
table 8 4 9 variables 20 rows 29 source-pins 256 key b28d69ff464dedc8
table 6 3 16 variables 15 rows 22 source-pins 64 key 1094dca77e90298e
table 6 3 24 variables 15 rows 22 source-pins 64 key 0145570fd374bd32
all-five-value distinct row fibers 24
all source pins 584 field tables 64 packed field queries 800
```
