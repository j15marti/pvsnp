# Invertible tape changes defeat universal high-degree cancellation

[Finite tests](check_otr4_lift.py) | [Joint degree bound](otr4_joint_tapes.md) | [Earlier tape restrictions](otr4_tapes.md)

At a common encoded length N use the unique single-defect instances I. Let D be the binary span of the discrepancies of all proposed repair-mask bits from their correct values over all inputs. Let beta be the probability a deterministic specialization fails on at least one promised input. A nonzero element of D of degree at most p(N) implies beta >= 2^-p(N). Its converse fails even at beta=1.

## Exact degree multiplication

Pad the R-bit tape with disjoint L-bit blocks y_i and substitute r_i = z_i XOR product_j y_ij. Keeping y unchanged makes this map an involution. For fixed y it permutes z. Thus the entire joint distribution of outputs across all instances is preserved, including beta, every row error and all intersections. This costs R(L-1) ANDs shared by all uses.

For any nonconstant f on the original tape its multilinear degree becomes exactly L deg(f). A highest-degree monomial produces a unique product of its full y blocks. No other monomial can produce that term because the blocks are disjoint. Substitution commutes with linear combination. If D omits constant one its minimum nonzero degree multiplies by L. If D contains constant one then beta=1 already.

## Counterexample on the actual search task

A genuine repair mask is never zero. Draw an N-bit selector t and an independent candidate mask s padded to a common polynomial length. On input I propose s if t equals the complete encoding I and zero otherwise. Whenever at least two inputs are promised at that length, every tape fails somewhere since at most one gets a nonzero mask. On singleton lengths the failure probability remains positive.

Every nonempty combination of distinct bit discrepancies is nonconstant. Fix t to a selected row, then flipping one selected s bit flips the combination. Separately the same holds for combinations of whole-row failure indicators by varying s between the correct mask and an incorrect one. External verification and abstention preserve the failure indicators. If abstentions decode to zero, bit errors within each row become multiples of that row's failure indicator. There may then be dependencies but constant one remains absent.

After substitution with L>p(N), projection to degrees above p(N) is injective on D. This includes all combinations obtained by signed instance differences, overlapping cubes or linear cancellation through shared gate ancestry. For every fixed polynomial p there exists a uniform polynomial-time machine defeating the test. The machine may depend on p.

## Arbitrary algorithms

Mix the selector experiment into any machine with probability 2^-a by a shared a-bit test. The joint output distribution changes by total variation at most 2^-a, including the change in beta. Restriction to selector mode proves independence modulo constants for raw candidate-bit discrepancies. Apply the involution. All overhead is polynomial for polynomial a,L. Restricting attention to highly successful algorithms alone does not rescue the raw degree strategy.

## A covering alternative

Let B be the bad tapes. For beta>0 at most ceil((R+1)/beta) XOR translates of B cover the tape cube. Indeed k independent uniform shifts leave expected uncovered count at most 2^R exp(-k beta), less than one at this k. Conversely a k-cover implies beta>=1/k by counting.

Thus RP differs from NP iff for every uniform candidate some length admits a cover with at most (R+1)2^N shifts. Forward: some promised input fails with probability above one half by randomized isolation and verified repair, so beta exceeds one half. Reverse: the cover forces a row with error at least 2^(-2N)/(R+1). Under equality amplify a verified finder until its error beats this bound even accounting for the polynomial tape growth. For example repeat 4N+O(log(N+2)) times with constants chosen for the original polynomial tape bound. This is an existence reformulation. No efficient construction of such covers or separation is proved.