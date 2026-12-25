# A common NO set for the algorithm and its decision circuit

[Finite checks](check_otr4_joint_decision.py) · [Paired repair](otr4_pairs.md) · [Input layout](otr4_same_cut.md)

This is a new variant of the paired sparse OTR construction. It gives a linear decision lower bound in data length, even without an output witness. It does not separate RP from NP.

## Family

Let m>=4, h=16m, r=2m. Use the good public Hankel layout of the linked construction with h/2 transformed bits Y. On uniform even x these bits are independent uniform, including after observations of at most h/16 raw coordinates. Split the first 7m into m pairs D, a length r word U and a length r+m word V. Here D uses Y directly, without the earlier raw-coordinate XOR.

Supply a graph H on even s<=sqrt(h) vertices with 2<=s<=m. For a clique membership vector C of weight at least s/2, repeat its bits periodically to get an m-bit word B. Set W_(-1)=0 and

    W_i = D_(2i + (B_i XOR W_(i-1)))    for 0 <= i < m.
    Z_i = XOR_(j=0,...,r-1) U_j V_(j+i)   for 0 <= i <= m.

Accept exactly when x is even and some such C satisfies

    Z_0 XOR <B XOR W, (Z_1,...,Z_m)> = 1.

This predicate can gate all clique edges, or simply be conjoined with the clique check. For example when Z_1 alone is set, changing the selected first response flips this test for fixed C. When all Z vanish no choice works. The recurrence by itself no longer guarantees acceptance. This does not imply an algorithm must calculate W explicitly.

Use the base free sites, b-masked input, NAND verification, one final feedback defect and padding. The shifted products are another convolution using the base packing construction. The graph check, periodic wiring and test fit N=h polylog(h). For fixed H,t every frame bit is constant or affine in x. The lower bounds use a subfamily with good t. The generalized language allows arbitrary supplied verifier layouts in the usual explicit OTR format. No uniform generation of good t is required for these lower bounds.

## Density and conditioning

For any nonzero (m+1)-bit mask a, the bilinear form <a,Z> has matrix rank r. Its rows are shifts of a with distinct first nonzero positions. For uniform U,V its sign bias is 2^(-r), since averaging over V cancels every nonzero U. For fixed D and any fixed valid C the test mask starts with one. Therefore the YES fraction among even x for any graph with a legal clique is at least (1-2^(-r))/2. Conditioning on YES costs a factor at most 2/(1-2^(-r)) on exceptional probabilities.

The paired window proof applies directly with m pairs, omitting the extra probes. Use groups of at most floor(h/64) distinct indices as before. For explicit search the same cumulative memory and replay inequalities hold on typical YES inputs with the same observer contract. This statement uses the unconditional leaf estimate first and conditions only afterwards. There is no assertion of independence after conditioning.

## A bound on every accepting affine restriction

Work inside the even input space. Let F be any nonempty affine subspace of relative codimension c. The map to (U,V) is surjective on the ambient space. The full-space average of the sign of <a,Z> times any linear character has magnitude at most 2^(-r) for a nonzero. Indeed a character varying on a fiber cancels. Otherwise averaging over V leaves at most one U, by full row rank. Expanding the indicator of F into its 2^c characters and normalizing gives bias at most 2^(c-r) on F. Hence

    Pr_F[Z=0] >= 2^(-m-1) [1 - (2^(m+1)-1) 2^(c-r)].

For c<=r-m-1 this is strictly positive. Thus every nonempty all-YES flat has codimension at least r-m=m. This bound uses only the shared NO set. It applies independently of the witness chosen, and even to any sound accepting subset.

## Two views of one execution

Fix any tape of a one-sided solver. Every accepting leaf of an adaptive affine-query decision tree must make at least m independent queries on even x. More generally, for a finite unrolled computation using free affine operations, affine branch tests and binary AND, follow one accepting execution. At a branch restrict to the observed outcome. At each AND restrict one current affine operand to its observed value. After this restriction the product is affine. Each step adds at most one independent constraint. Induction leaves an all-accepting flat through the actual input. Thus at least m independent constraints in total must be available from branches and ANDs. Indirect addressing must be expanded or its address bits fixed and charged. Arbitrary nonlinear primitives are not free.

For a straight-line XOR/AND decision circuit with g binary ANDs, do the same and finally fix the affine output, costing at most one further constraint. Consequently g>=m-1 on every tape accepting at least one input. This holds with arbitrary fan-out, all input bits available and any redesign. A circuit using a different finite Boolean basis can be expanded at constant overhead for bounded fan-in. The unrolled clocked machine circuit is one such circuit. Its gates and the algorithm's work cannot be summed as independent bills.

In the affine-query model a successful run with q independent query constraints also has a covering consequence. If c<=m-1, the displayed bound gives positive conditional NO mass, so an acceptor using that few restrictions cannot be sound. A one-sided randomized machine with this cap on every tape has zero acceptance probability. For an unrestricted RP solver at least half of the tapes on each YES input must instead meet the floor.

## Limits

A fixed valid C gives a polynomial procedure for its own test. On a graph with a known unique valid C this suffices for decision. The complete zero-set test itself is also polynomial. This rules out obtaining a superpolynomial bound solely from avoiding that set with nonzero acceptance. More fundamentally any affine restriction argument counting independent constraints on the original input saturates at h-1. A stronger argument must use the cost of producing or combining nonlinear functions, or exploit a uniform machine restriction. No oracle-barrier conclusion follows.
