# OTR-5 and GCR-SAT-v5: approximate restoration with witness-selected permutations

Uses the [U3821 linked payload](OTR-5.tex) and [U3708 two-control overwrite extension](witness_gcr_overwrite.md). These are two encodings of the same relation. This is a restricted unconditional bound, not a separation. [Finite checks](check_otr5_shift.py).

## Implicit choices

Take n >= 4 divisible by 4, m=n, a=n/4. The only varying data are independent uniform strings X of length n and Y of length n+m-1. A witness chooses a bits b. Permute X by swapping pair (2i,2i+1) when b_i=1, for i<a. Write U for the result. Require the m bits

    Z_j = XOR over 0 <= i < n of U_i AND Y_(i+j),  0 <= j < m.

There are exponentially many distinct vector functions, since even coefficient extraction in Z_0 identifies the permutation. They need not be distinct on every input. One can also impose a test on b,X,Y,Z. For instance force b_i=Z_i for i<a whenever an accepting fixed point exists. The probability theorem below is over the original uniform data, not a distribution conditioned on existence. For a total variant force b_i=Y_i AND Y_(i+1) for i<floor(a/2) and leave the rest free. The bound grants every choice even if the verifier restricts it.

## Encoding and error metric

Use free Boolean variables for b,Z. Pin the input variables to data bits. Compute the swap and test all correlations by a fixed polynomial circuit. In U3821 use one option for each pinned input with constant opcode 00000 or 11110 and corresponding value. Everything varying is affine in the data. For each free bit put its two options in increasing value order. The two possible starts differ by the fixed block length B. Their bit at the least significant set bit of B always differs, so extracting the free bit from a binary position costs at most a fixed complement. This holds for exact witnesses. On malformed outputs we define the decoded answer by that very same bit regardless of validity.

In U3708 use cyclic free bits for the variables, with pins as affine constraints. Encode every gate by clauses excluding forbidden triples. For each clause use three fresh selector bits with XOR one, padding shorter clauses by repeating literals. Start and finish at state one. For each selector pair and each selector paired with the negation of its literal, reset the state to zero if both controls hold, otherwise keep the state. Zero is absorbing. This forces exactly one true selector pointing to a true literal. Pin the acceptance output. Read Z directly from the low bits of U_j-1 in the cyclic representation, which only requires complementing the low bit of U_j.

Success here means the decoded m designated answers are within e bit errors of Z for some b, even allowing the solver to omit b. Errors may be placed adversarially. This is not a soundness theorem for e failed local equations or arbitrary corrupted links.

## Fourier argument

Fix a random tape and a fixed permutation. Allow any XOR-AND DAG of q binary ANDs with free affine operations, unrestricted sharing and full retention. For any nonzero mask c, c dot Z is a bilinear form of matrix rank n. Before permuting rows, its rows are shifts of the same nonzero length-m mask. The first nonzero positions are distinct. Its absolute correlation with any affine function is at most 2^(-n), by averaging first over Y, since at most one X cancels the Y coefficients.

Any Boolean function computed with t ANDs has absolute correlation at most 2^(t-n) with this form. Branch on the first affine operand of each AND in topological order, replacing that gate by zero or its second operand. Each leaf has affine output on an affine cell. Its indicator has Fourier coefficient absolute sum at most one by character expansion of the linear equations. Thus each leaf contributes at most 2^(-n) before normalization by cell mass, i.e. in the full uniform expectation. Sum over at most 2^t leaves.

Choose 1 <= l <= m. An l-dimensional linear space of masks kills the last min(q,m-l) gate columns in the m outputs. This follows by writing outputs as affine combinations of inputs and all AND values and taking a left kernel. Each masked answer then uses only the first t=max(0,q-m+l) gates. For any fixed error vector, Fourier expansion of the l projected equalities gives probability at most

    2^(-l) + (1-2^(-l)) 2^(t-n).

Union over masks of errors of weight <= e and all possible permutations, then average over tapes. Thus success is at most

    min(1, 2^a sum_{j<=e} binom(m,j) [2^(-l) + 2^(max(0,q-m+l)-n)]).

If s bits of input-dependent advice select the DAG multiply the uncapped bound by 2^s. No penalty for retaining values computed within the charged DAG. The space of projected masks can depend on the tape, but not on the data.

With q<=n, l=n/2 and e<=floor(n/100), this is at most 2^(1-0.169n) without advice, by binary entropy. For any fixed list of M such randomized solvers one input makes the sum of success probabilities at most M times the displayed bound. In the free-choice and total variants every input is satisfiable.

## Upper bound and limit

For free choices set b=0. For the total pin variant compute the pins and set remaining choices to zero. Compute the swaps once and all correlations directly in n^2+O(n) ANDs. Both encodings have polynomial-size full witness generation by tracing the verifier. Even exponentially many possible permutations give at most a polynomial upper bound here. All implicit parities together depend on just m answers. Requiring a rank condition on output masks alone cannot give a superpolynomial exponent in the input length. An additional constraint forcing the selection itself to be expensive would need an independent proof.

## Feedback remains tractable

In fact even an arbitrary affine coupling L b XOR T Z = d (including b equal to the first a outputs) permits polynomial-time search or rejection. For fixed data write Z=c XOR D b, where c is the no-swap vector and

    D[j,i]=(X[2i] XOR X[2i+1]) AND (Y[2i+j] XOR Y[2i+1+j]).

Each swap changes just these two terms, and the pairs are disjoint. Solve (L XOR T D)b=d XOR T c by binary elimination. This also gives a compact representation of all achievable Z as an affine image. Even arbitrary verifier constraints on b,Z can be reduced by this substitution, though nonlinear constraints need not become easy. A polynomial-size unrolled circuit may implement pivot selection by multiplexers. No per-permutation work is necessary.