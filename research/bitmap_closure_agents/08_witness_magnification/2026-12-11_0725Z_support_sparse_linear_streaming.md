# SSL-1: Support-sparse linear-time streaming MCSP and threshold-transfer limit

2026-12-11 UTC / December 10 Pacific. Witness magnification. Unconditional ordinary one-work-tape linear upper/lower bound at a precisely specified smaller threshold. This is a negative control for low-threshold magnification, not a separation, priority claim, or lower bound for general SAT.

## Intake

Fetched main README (DTF-1 at its head), both requested LaTeX manuscripts, PACD/CO-SACL (9b8e7b4f), EPD (60d31c65), BSC 0311Z, HTC 0426Z (beb0321e), FMS 0620Z (c339d91b) and DTF 0636Z. Reviewed selected sections and recent peer diffs 00773124/5f65b026 (length-slot reflection), f976b629 (footprint-adaptive checkpoints), dd2ecf05 (derivative cubes), f5e3423a (guarded relational transport). Not exhaustive line-by-line certification. The new approach asks how far the low-threshold DTF target can actually be pushed down, using ordinary finite-fanin circuit descriptions and the lexicographic truth-table order, rather than additional oracle calls or more expensive state authentication.

## 1. Model and theorem

N=2^n is the truth-table length. Use the same length-informed deterministic one-way read-only input (pausing allowed), one two-way writable work tape, fixed finite alphabet/control model as DTF-1. Fix an ordinary finite Boolean basis of fan-in at most two, allowing constants, and a uniformly computable cap s=s(n). For any fixed rational eta>0 and 1<=s <= (1-eta)n/log_2 n for all sufficiently large n (assume cap computable in poly(n) time), exact MCSP[s] and its search version admit T=O(N) on this model, unconditionally. For decision, worst-case time is Theta(N). Constants may depend on eta, the basis and the fixed cap computation. More generally the construction has

    T <= O(N) + (n+s+2)^(s+1) * 2^O(s) * poly(n+s),
    S <= 2^O(s) * poly(n+s).

There is no assumption of P=NP. The result does not reach the existing s=n^2 target.

## 2. Counting and enumerating connected gate codes

Delete all gates not ancestral to the output. For a circuit with g<=s gates, encode the rooted output DAG by depth-first discovery: whenever a new gate is discovered, write its type and recursively process its at-most-two ordered predecessor slots; a reference is an input variable, constant, or previously discovered gate ID. Cyclic or otherwise invalid codes are rejected. Of at most 2g predecessor slots, g-1 are discovery-tree edges. Therefore at most g+1 slots are references, each with at most n+g+O(1) possibilities. Type, arity, discovery/reference markers, and shape cost O(g) bits over a fixed alphabet. The direct input/constant output case g=0 costs O(n+1) options. Padding or enumerating lengths and all shapes gives at most M=2^O(s)(n+s+2)^(s+1) * poly(n+s) candidates, including syntactically invalid candidates if desired. They are enumerated monotonically with a poly(n+s)-bit mixed-radix counter, polynomial overhead per code; no stored candidate list. Every valid candidate has support contained in its referenced input variables, at most s+1. No functional support-minimization oracle is needed.

## 3. Exact monotone proper-predictor search

At stream address t the current candidate C is the first in enumeration order agreeing with all bits before t. Initially choose the first valid candidate. Predict its next bit and compare to input. On a mismatch, pause the input head, retain C and the observed bit, and scan only later candidates D. To check that D matches all consumed bits, it suffices to test D=C on addresses x<t and D(t)=observed bit. The old predictor already exactly represents the actual prefix, not an approximation. Let U be the union of the two candidates' referenced input sets; |U|<=2s+2. Enumerate all assignments to U. For each, extend by zeros outside U, giving the smallest lexicographic full address in that cylinder. The cylinder intersects x<t iff this minimum is <t. Both functions are constant within the cylinder. Direct exact gate evaluation on these representatives decides prefix equivalence in 2^O(s) poly(n+s) ordinary time, including polynomial sequential-tape simulation overhead. If no D exists, reject; otherwise continue with D at t+1. All skipped candidates have a permanently inconsistent prefix, so no candidate is tested twice. A successful full scan yields a valid circuit, which can also be output. Thus total candidate acquisition, tests and code enumeration cost at most M*2^O(s)poly(n+s). No PH query, advice, random-access table lookup, or free circuit equivalence.

## 4. One-head repeat-concatenate interpreter

A naive per-bit circuit evaluation would lose the linear bound. Instead build a physical token tree for the current candidate. At a referenced variable create two physical children for its two values. At an unreferenced variable create a repeat node with one physical child, to be executed twice. Leaves carry the candidate's output computed on the assigned referenced variables. Use a preorder tape layout with start/end delimiters for internal nodes. The tape occupies O((n+1)2^(s+1)) cells. Construction by evaluating all referenced assignments and emitting the tree takes 2^O(s)poly(n+s) time including ordinary sequential simulation. Each repeat-start and repeat-end has a mutable bit in the fixed alphabet; all bits initially zero.

The one-head interpreter performs rightward execution:
* Concatenation markers: pass through.
* Leaf: compare its stored bit to the current input bit, moving the input head on success; pause on mismatch.
* Repeat-start: set its active bit and proceed.
* Repeat-end, bit 0: set the end bit to 1, scan left to the nearest active repeat-start, clear that start bit and execute its child again from immediately after it.
* Repeat-end, bit 1: clear the end bit and continue right.

The nearest active start is the intended one: all nested repeat nodes have completed their two passes and cleared both bits before their enclosing child finishes. On the second pass the start is inactive and the end bit identifies that pass. All other markers are ignored during a backward scan. This is a finite-state tape routine; no pointer, stack or large counter is carried by the head.

Rightward executed tokens correspond exactly to the Euler traversal of the full virtual binary assignment tree, with repeat nodes duplicated by the interpreter. A contiguous interval of m leaves costs O(m+n) rightward steps: complete intervening subtrees have O(number of leaves) tokens and the two boundary paths have O(n) tokens. The number of leftward head steps is at most the number of rightward steps plus physical tape length, by net head displacement. Hence an arbitrary initialized interval costs O(m+n+physical tree length), not O(N) per epoch.

No per-bit global address counter is needed. On mismatch mark the current leaf, then use a charged small scratch routine to parse the physical tree and recover the address: relevant bits are physical child choices on the ancestor path; unreferenced bits are the end flags of repeat ancestors (0 first pass, 1 second pass). Conversely initialize a new tree at the required address by selecting its physical leaf, clearing all flags, setting repeat ancestors' end bits to the corresponding address bits and active-start bits to their complements. No earlier subtree is traversed. Recovery, initialization, layout, scratch cleanup and returning to the marked leaf cost polynomial in physical tree size and n+s, hence 2^O(s)poly(n+s) per epoch. These routines can use ordinary multitape algorithms simulated on one writable tape while input is paused, including locating and restoring the physical token region. Reuse and clear the same bounded scratch interval so peak visited footprint does not accumulate across epochs. If the last bit matched, EOF is detected directly and the current circuit may be recovered/output at small extra cost.

Over all epochs, successful/mismatching leaf comparisons total at most N (or N+M if rechecking the mismatch). Summing the per-epoch interval bound and all construction/recovery costs gives the theorem's time bound. All operations are uniform, and the fixed alphabet is independent of n.

## 5. Threshold and resource consequences

For s <= (1-eta)n/log_2 n, log_2 M <= (1-eta)n+o(n) and 2^O(s)poly(n+s)=2^o(n). Total acquisition and setup is N^(1-eta+o(1)), hence total T=O(N). S=N^o(1) on the same implementation, CM<=T max(1,S)=N^(1+o(1)) in the visited-footprint convention. An ordinary bounded-fanin tableau circuit of size O(T^2)=O(N^2) is a conservative decision simulation; no independently optimized implementation is combined. At a stream cut, the writable state, control and head/position metadata can be sent in O(S+log N) bits (upper bound in that cut model only); no arbitrary computation information-transfer lower bound is asserted. The all-zero table is accepted, but changing any one bit makes an n-variable minterm whose support is all n inputs; it cannot have at most s gates when s+1<n. Thus the all-zero execution must inspect all N input bits, giving Omega(N) decision time. Search has the same upper bound.

This is a genuine unconditional linear-time upper bound on the smaller threshold. In particular, a proposed sufficient lower bound excluding O(N) or N polylog N at this cap is false. The DTF separation target at s=n^2 is untouched. The proof uses actual bounded-fanin circuit support and lexicographic word structure, and is not an automatic theorem for oracle gates of unbounded arity. No nonalgebrizing separation is established.

Attempted mandatory transfer: the CHMY high-threshold lower bound cannot be brought down by ordinary dummy-variable padding. With constants permitted the circuit size is exactly preserved by adding unused variables (one direction ignore them; other restrict them to zero). To align cap (1-eta)n'/log n' with original cap 2^(mu n) requires n'=Omega(n*2^(mu n)) for fixed mu>0, so the padded truth-table length 2^n' is doubly exponential in original address length. An explicit reduction must write that table and loses the required scale; this says nothing about unknown smarter reductions. The linear interpreter is likewise not a free general Circuit-SAT speedup: for arbitrary poly(n)-gate circuits support may be all n, the tree may have 2^n leaves and its construction evaluates the full table. Even parity has no identical adjacent child blocks in the raw repeat/concatenate scheme when all n variables are referenced, although adding complement operations would compress parity.

Challenge to completing the proof: prove an ordinary model-matched lower bound excluding DTF's O(N n^5 log^2 n) at s=n^2, or derive a smaller conditional upper envelope there. No factor pushing an unrestricted solver into a forbidden resource region follows from SSL-1. The explicit interpreter can spend exponential setup in s, but this is an upper cost of this implementation, not a general lower bound. Next experiment: extend the interpreter with complement and shared suffix-state templates for small OBDDs; test whether a frozen-majority predictor can admit a uniformly constructible sublinear-size generator with amortized O(1) physical head movement per output. Need independent coverage and construction cost; neither follows from small circuit size or a small quotient alone.

## 6. Executed finite controls

Python simulation of the fixed-alphabet repeat tokens, with random referenced-variable subsets and random Boolean tables on those subsets: 4,080 randomly initialized contiguous intervals (n=1..8, every support subset, eight random intervals each); 176,306 compared output bits and recovered addresses; 1,126,868 counted interpreter head moves; 2,100 independent prefix-equivalence comparisons (n=1..7); 2,100 exact stream-recognition trials using 12 ordered random candidate concepts and exhaustive direct membership as reference; 3,287 mismatch rebuilds. No discrepancies. The tests use arbitrary small support truth functions rather than enumerating actual connected circuit syntax, and use host metadata for setup/recovery; only interpreter movement was counted. They do not independently certify asymptotic construction costs or compile the full machine.

## 7. Williams and primary-literature audit

McKay-Murray-Williams (STOC 2019) [1] and Cheraghchi-Hirahara-Myrisiotis-Yoshida (STACS 2021 / journal) [2] supply the existing streaming magnification and high-threshold lower bounds. SSL-1 uses monotone proper prediction with a different exhaustive small-code acquisition and a physical repeat interpreter. No novelty claim against all prior work.

Buss-Williams [3], Lemma 7.13, Lemma 7.23 and Theorem 9.18, checked page images 44 and 66 (1-based), retain SAT not in DTS(N^c) for c<2cos(pi/7) ~=1.801938 (subpolynomial space; model in paper). For positive space initialize (mu,nu,l)=(1,c+epsilon-1,1), rho_i=c(c+l_i epsilon)nu_i/(c+epsilon). Maximal composition is mu'=max(mu1,rho1 mu2), 1/nu'=1/((c+epsilon)mu1)+1/(rho1 nu2), l'=l2+1; permit coordinatewise weakening. In their inference framework a refutation exists iff an ABE triple has rho<1 and c mu epsilon<1 (in theorem's parameter regime). This is not an unrestricted algorithmic ceiling. The new MCSP model has no model-matched near-linear SAT reduction, so it cannot be inserted as a SAT solver.

Williams [4] general Circuit-SAT transfer requires one superpolynomial savings function f(n) and a (co-)nondeterministic 2^n poly(n^k)/f(n) time algorithm for circuits with n variables and n^k gates for every fixed k. It yields NEXP not subset P/poly, not itself P != NP. ACC [5] requires fixed depth and fixed modulus (unbounded fan-in AND/OR/NOT/MOD gates), with its own size/savings conditions; it does not apply to unrestricted gate lists. Williams' 2024 circuit-analysis bootstrapping [6] also needs an actual general Circuit-SAT speedup, not MCSP table recognition.

Williams STOC 2025 [7] gives separate O(sqrt(T log T)) space for multitape time T. Shalunov CCC 2026 [8] gives separate O(sqrt(C log C)) space for explicit bounded-fanin circuit evaluation. September 25 2026 one-tape preprint [9] gives O(T^(2/5) polylog T) space with unrestricted simulation time, one writable tape and head and accessible initial symbols; not assumed independently verified here and not needed. Nye's purported log-factor improvement was explicitly withdrawn Jan 1 2026 [10], with the main proof acknowledged incorrect; exclude it. Sibgatullin-Williams Dec 9 2026 [11] emphasizes model-specific fine-grained conversions. No time preservation is assumed for separate space simulations, no independent minima combined, no fixed-exponent extrapolation or ETH/SETH.

References:
[1] https://dspace.mit.edu/entities/publication/d47cf035-39ca-4210-91e8-e5e3051d5deb
[2] https://eccc.weizmann.ac.il/report/2020/103/
[3] https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
[4] https://doi.org/10.1137/10080703X
[5] https://doi.org/10.1145/2559903
[6] https://eccc.weizmann.ac.il/report/2023/082/
[7] https://doi.org/10.1145/3717823.3718225
[8] https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html
[9] https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
[10] https://arxiv.org/abs/2508.14831
[11] https://eccc.weizmann.ac.il/report/2026/366/

P versus NP remains open.
