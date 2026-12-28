# One-bit decision on locally labeled OTR-5

[Finite controls](check_otr5_flat.py). Unconditional family bound using [U3821, block format and shifted-start exclusion](OTR-5.tex) and [U3775, simultaneous dimension bound](hidden_flats.md). No separation claim. This uses the directory-free local-label language, not the free infix parser.

## U3953. Nearly one AND per independent pin with one decision bit

For unbounded k choose h=ceil(log2(32 k^2)), k>=16, and r=2^(k(h+1)). There is a uniformly constructible fixed OTR-5 layout with n=kr+r independent data bits and serialized length N=O(n log n). Even free mixtures of unrestricted XOR-AND circuits deciding existence at worst-input accuracy at least 7/8 on this layout need at least (k-h+1)r ANDs. Conversely O(kr) suffice, in fact kr+o(kr). The family is easy. The point is that its single decision output forces (1-o(1))n nonlinear gates, with no requirement to compute or retain designated internal functions.

### Build a Boolean table

Choose f on k bits with agreement at most 3/4 with every affine function on every h-dimensional affine flat. For a random table, each fixed test exceeds 3/4 with probability at most exp(-2^h/8) by the fair-coin tail bound. Enumerate base points, ordered independent directions, and affine predictions in those coordinates. The expected count of failures is at most

    2^(k(h+1)+h+1) exp(-2^h/8) < 1.

Assign table bits one by one, always taking a value that does not increase the conditional expected failure count. Each term is an exact binomial tail for the still unassigned entries of that flat. This is polynomial in r: at most r times 2^(h+1) tests, 2^k assignments, and polynomial in 2^h and k arithmetic bit cost per test. This is an existence and uniform generation proof, not a practical size recommendation. Larger flats partition into h-flats, so satisfy the same agreement bound.

### Compile and charge

On a k by r binary matrix X and r-bit vector y require the answer f(Xy) over F2. Encode this deterministic calculation as U3821 with a single option at each data role: set the proposed value digit to its data bit, instruction 00110 (copy first operand), first operand the role itself by mode 00, second operand 0. The equation is tautological, while the physical digit fixes the value. Every other gate is a two-option NAND as in U3821. Demand acceptance at the final role. The single value digit cannot create a new header by the original guard argument. The unique evaluation gives one selection if f(Xy)=1 and none otherwise. The only varying physical digits are the n raw pins. There are O(kr+2^k) roles using a binary selector tree for f; the b-bit addresses and labels have b=O(log n).

Restrict any purported decision circuit to the layout, and use uniform X and uniform nonzero y. Set d=k-h+1. U3775 bounds its average accuracy by

    3/4 + (1/4) min(1,(2^floor(q/d)-1)/(2^r-1)).

Indeed at each adaptive leaf the lost matrix directions have dimension at most q, independent of y. For independent controls the corresponding coefficient spaces {u y^T} form a direct sum. Thus controls losing at least d child dimensions span at most floor(q/d) dimensions. On other controls the child flat has dimension at least h, so even affine predictions with extra independent kernel coordinates fixed agree at most 3/4. For q<dr this bound is strictly below 7/8. The argument averages over circuit choice too. A direct solver forms the kr products and then uses at most 2^k-1 further ANDs for table selection, with free affine wiring. Since h=o(k) and 2^k=o(kr), the lower and upper bounds agree to leading order.

## U3954. Separate infix model warning

The earlier manuscript "The OTR-5 Problem Model and Its NP-Completeness" allows arbitrary five-bit starts with unrestricted infix syntax. Its proposed literal gadget 00000 + opcode + stuffed address + 00000 does not force the intended start. Take all eight sign patterns of the clause on three variables in lexicographic sign order (0 positive, 1 negative). This conjunction is unsatisfiable because each assignment falsifies one clause. Use w=10, unpadded length 955, pad to 1024, and request 47 starts. Keep all intended selections except the very last literal. Move its start from 926 to 923 (one-based), converting 01001 to 00001. The backward window is in bounds for every permitted offset 1 through 7. This is a positive variable, allowing the manuscript's default variable v_0 like all others to be true. Setting all variables true satisfies the first seven clauses and now also the last. Thus the reverse implication fails. This invalidates that reduction, not the language's possible hardness. It does not affect the later labeled model.
