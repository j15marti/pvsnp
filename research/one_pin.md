# GCR-7 with one fixed initial bit and reversible local rounds

24 December 2026. U3710. Unconditional classification of a restriction of existential initialization. No P versus NP separation is claimed.

## Interface

Use the GCR-7 coupled registers (project manuscript, pp. 14–15) with base P=0, odd w at least 3 and field width one. The change of quantifiers is essential. Selected initialization bits are unknown witness bits, not exposed pins of the original forward predictor. The row list is explicit. Only one lane t is active per round. With u=1 choose exactly one of x,z,y equal to one in that lane. Set all inactive fields to zero. These three rows toggle lane t by 1, the next bit, or the product of the next two bits, respectively, with cyclic indexing. Each is its own inverse. Write U for their composition and h for parity. The question is whether some allowed input s has h(U(s))=1. Charge w and the full wd row grid, including zeros. A sparse implementation can store a target and gate type per row with w still charged. There is no advice or ledger input.

Compare [U3709](gcr62_overwrite.md), which injects witness bits during a three-lane run. Here every row is public and fixed before execution. No witness bit is injected after initialization. Borrowed workspace is a standard reversible synthesis technique, see [Xu 2015](https://arxiv.org/abs/1506.03777). The proofs below are self-contained.

## Theorem 1. Zero versus one initial pin

With all lanes free, exactly half of the initial states accept. Reverse the rows from any odd terminal vector to find a witness. Prescribing a complete terminal vector likewise requires just one inverse run followed by checking the pin. With one initial lane fixed to zero and only parity prescribed, decision is NP-complete. Even with the pin, the affine subcase without product rows is decidable by propagating an affine form backward and testing its free coefficients and constant.

**Proof.** Bijectivity gives the first assertions. Forward simulation verifies membership in NP. Reduce nonempty 3-CNF with clauses of lengths one through three. We give implementation details to exclude hidden clean workspace.

For an arbitrary CNOT with target t and control c, follow the directed cyclic path from t to c. Label its edges 0 through l−1, with each edge adding the next vertex into its predecessor. Sweep edges in these four orders, omitting empty ranges:

1. 0 up to l−1
2. l−2 down to 0
3. 1 up to l−1
4. l−2 down to 1

For l=1 use the single edge. After the first two sweeps every nonterminal path vertex holds its original value plus the terminal value, by reverse induction. The last two repeat this on the suffix and restore all intermediate vertices. Three directed CNOTs swap any two lanes. Route two distinct controls to the next two lanes avoiding the target, apply the native product row and undo routing. Each logical operation costs O(w) rows, including wraparound.

Represent F by a balanced binary AND tree of clauses, using De Morgan inside each clause. Its AND depth h is at most ceil(log2 m)+2 for m clauses. To toggle a separate target by F, reserve two arbitrary borrowed bits per AND depth. A literal uses CNOT and possibly NOT. A negated subtree adds a NOT to its target. For a product AB borrow b,c. Visit the four corners by toggling c by B, b by A, c by B, b by A, in that order. After **each** toggle add the current bc to the target. The four contributions sum over GF(2) to

    b(c+B) + (b+A)(c+B) + (b+A)c + bc = AB.

Recursion uses only deeper borrowed bits and restores them. This works for every starting b,c. Input variables are read only at the logical level. There are O(4^h) logical gates, hence O(w m²) native rows and O(w² m²) dense grid positions. Add a free unused lane when needed for odd width.

Take the target as lane zero with initial bit p. After the formula toggle, add every other lane into lane zero. This cancels their contributions to terminal parity. For every input x and every borrowed and padding string a,

    U(p,x,a) = (p XOR F(x) XOR parity(x,a), x, a)
    h(U(p,x,a)) = p XOR F(x).

Fix p=0. This proves the reduction, including on unsatisfiable formulas. Exactly 2^|a| times the number of satisfying assignments accept. The unpinned permutation is triangular and self-inverse as a whole. Thus even this extra promise suffices. The reversible compiler itself is polynomial time. No erasure is used.

## Theorem 2. Backward test and exact discrepancy

Let g(y) be lane zero of U inverse on y. Both g and h are balanced. The instance is NO exactly when g=h everywhere. Indeed NO says the ones of h lie inside the ones of g, and the sets have equal size. The number of accepting pinned initializations is exactly half the Hamming distance between the two truth tables, since each direction of mismatch has equal size.

Consequently YES is equivalent to either g(0)=1 or some hypercube edge (y,y XOR e_i) having equal g values. If all edges flip, following any path from zero gives g=h XOR g(0). Each certificate needs at most two inverse evaluations. This verifies existence without necessarily exhibiting an accepting input. A direct accepting input can instead be guessed and verified forward.

For the compiled family g(y) XOR h(y)=F(x), where x occupies the unchanged data lanes of y. A formula true at one of 2^n data strings makes the discrepancy fraction exactly 2^(-n). A uniform terminal sample can therefore miss almost all errors. This gives no lower bound against reading the row list.

## Theorem 3. A dynamic forward/backward solver

For one pinned bit, begin at the terminal end with the affine parity form. Scan rows backward. A toggle adds its controlling expression if its target occurs in the form. Ignore a row with absent target. A product with present target splits into two cases by guessing the first control. Carry its guessed value as an affine equation at that layer and substitute the guessed constant times the second control. Apply this rule simultaneously to **all** live equations, including earlier guesses. Drop inconsistent branches and row-reduce the remaining systems. Start with parity equal to one, and intersect with the pin at the root. Solve any surviving system and verify forward.

Each branch is the exact preimage on its guessed slice because the controls are unchanged by that row. The two slices cover the prior space. A product needs no split if the target is absent everywhere or either control is already fixed on the current slice. For the latter test the controls on the post-state equal their pre-state values. Memoize equal reduced systems at the same row by exact comparison. With k product rows the bound is 2^k times a polynomial in the explicit input length. A depth-first version without memoization uses polynomial space. This is an upper bound only.

An alternative exact count uses **forward** branching from p=0. Guess controls as above, now substituting affine lane expressions in the original inputs and retaining the slice equations. Intersect each final slice with output one and count by rank. Distinct branch histories are disjoint. Even an exponential number of slices for this method is not an unrestricted lower bound.

## Adversarial edit and scope

Append one NOT on lane zero. The identity of the accepting data assignments flips to the complement while every earlier gate remains reusable. Empty and full acceptance swap, but a mixed instance stays YES under both versions. A previously accepted witness necessarily fails the edit. One stored satisfying and one stored falsifying assignment suffice for repeated switches on a mixed instance. Index each trace by the exact instance, row and operand slots. Hashes may select buckets, with full-key comparison required. Logging is external. No new solver work follows from fresh identifiers alone.

The explicit gate identities provide no demonstrated escape from relativization or algebrization. The still missing step is a lower bound against every uniform polynomial-time method for finding a discrepancy or deciding equality on the explicit description. Query scarcity, branch count and the cost of the displayed simulation do not prove it.

[Exhaustive small compiler checks](one_pin_check.py) verify the parity identity, restoration and inverse on 631 formulas and 313,088 complete initial states. These finite checks supplement the induction.
