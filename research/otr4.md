# OTR-345-v4 | One error, exponentially many responses

[Executable specification and checks](otr4.py). Proposed experimental successor to framed v3. This is a new layout, not a change to the v3 codebook. The [earlier OTR cycle](otr_cycle.md) already achieves pair counts and a parsimonious fixed-point encoding. Here the extra objective is to distinguish interpretations by their response to one physical bit flip even in a linear-length frame. No separation claim.

## Binary format

Index from zero. Input is m ones and a zero, m>=2, then m rows. A row 0t is the constant t. A row 1jktttt uses two ceil(log2 m)-bit unsigned indices j,k followed by a four-bit table in 00,01,10,11 order (MSB first). Reject out-of-range indices and malformed or trailing data. Row i computes F_i(A) on A_j,A_k or returns its constant.

Witness is m consecutive blocks A_i B_i C_i 0 0. Markers are always enforced. The three-bit window starts at A, four-bit at B, five-bit at A. Their checks are respectively A_i=B_i, B_i=C_i, and

    C_i = F_i(A) XOR B_{r_i(A)}.

The routed term is zero for rows 0,1. For i>=2 read w=ceil(log2 i) preceding bits with A_(i-1) least significant to obtain v. The address is

* 0 if A_i=1,
* otherwise 1 if i is even or A_(i-1)=0,
* otherwise 1+(v mod (i-1)).

Every routed address is earlier than i and witness-dependent. The third check may read remote sites. Width specifies the local window, not the full number of pins. Only these designated windows are eligible. The frame does not have v3 count fields. The verifier evaluates all checks on the supplied witness in polynomial time.

## Exact pair and response theorem

Under any two layers, every A extends uniquely. With layers 3,4 use B=C=A. With 3,5 take B=A and compute C. With 4,5 set B=C and compute in increasing order because routed reads use earlier B. Thus each pair admits exactly 2^m witnesses on every well-formed frame, including NO frames. A uniform sample from any pair passes all three with probability Z/2^m, where Z is the number of full witnesses. This concerns that sampling strategy only.

Take any pair completion, flip B_0 holding all else fixed, and compare the vectors of fifth-check violations before and after. Their XOR is exactly

    (0,0,A_2,...,A_(m-1)).

Indeed precisely the rows addressed to zero change. Thus among each pair's completions there are 2^(m-2) response vectors, each attained four times. These are operationally distinguishable effects of the same intervention, not just different address names. The flipped string need not remain pair-valid.

Computing the entire fifth-check right-hand side as a vector from arbitrary A,B requires at least m-2 AND gates with affine operations free: the mixed unit squares in A_i and B_0 give all the corresponding basis vectors, and the output is affine in the inputs and the AND values. This is an evaluation bound. A solver need not compute that vector on arbitrary candidates.

## Full compatibility is NP-complete

Compile an acyclic Circuit-SAT instance with at least one input to local fixed-point rows. Give each input an identity row, each gate its two-source table (repeat a source if needed), and append one row q=NOR(output,q). Output zero is inconsistent and output one forces q=0. Use two initial constant zeros, then for every local row insert a constant zero followed by that row, redirecting old wire j to position 3+2j. On full witnesses A=B=C. Every even padding row is forced zero since it routes to index 0 or 1, both zero. Every odd data row sees a zero predecessor, hence reads 0 or 1 as an address and gets zero as a value. All local fixed-point equations are preserved. Each satisfying input extends uniquely, and every full solution yields one satisfying input. Size is O(g log(g+1)) bits for g wires. This proves NP-completeness and exact witness preservation. It deliberately neutralizes the route on full solutions, so hardness specific to routing is unproved.

## Sharp limitation and next test

Set rows 0,1 and every even row to constant zero, remaining rows to arbitrary constants. The same argument forces A=B=C equal to the constants. This family has N=3m+1 bits, one full solution, 2^m pair candidates, 2^(m-2) distinct responses to a single flip and a linear scan solver. Uniform pair sampling succeeds with probability 2^(-m). The solver bypasses that sampling cost completely.

A more discriminating experiment would require that many selected reads actually affect the full solution after all forced equalities are substituted. Even that would need an independent lower bound against global simplification. The count alone establishes no lower bound on arbitrary randomized solvers.
