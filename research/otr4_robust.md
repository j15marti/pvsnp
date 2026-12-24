# OTR-4: robust activation and approximate nonlinear restoration

[Finite checks](check_otr4_robust.py). Builds on [one seed](otr4_seed.md). The construction works in that nonlinear OTR-4 model and, with the indicated alternate check, the three-register framed OTR-4-v2 specification. No separation claim.

## Local compiler

Use one seed H=NAND(L,L) with word 00000 and L=J(H,H,H;H)=0. All remaining rows use 01111, with D(a,s)=J(a,H,H;s)=H XOR aHs. Here J is majority XOR the selector times the triple product. In v2 all main computations read A, H=A_1, L=A_2, operands use direct banks, and routes default to zero. Count failed individual equations E, including copies in v2. At zero exactly the seed fails.

Take a Boolean constant-arity CSP with d>=1 tests and O(d) bits, including any proof bits. Give each variable a complementary pair x=D(b,b), b=D(x,x). Compute each predicate separately by a private constant-size NAND circuit using D, ending at a private output o. Input bits are shared. Avoid constants L,H inside predicate logic by generating constants locally from a variable and its negation (dummy input allowed). Force acceptance privately:

* Plain: t=D(o,o), q=D(t,q).
* Routed v2: q=D(q,H) XOR B_r, where r=0 when A_q=0 and r=o when A_q=1. Place o earlier. At H=1 the local term is NOT q. With all local copies consistent, q=0 is impossible, q=1 requires o=1. The route is active in every full solution.

For each test also include one private tag D(L_i,L_i) with private L_i=J(H,H,H;H)=0 and an optional private product block described below. There is a constant K with m<=Kd sites. A polynomial-size network of public indices specifies the instance, using O(d log(d+1)) bits.

At H=1 every false predicate on the raw primary assignment requires a violation inside its own private rows, even for arbitrary guesses of all internal values. A clean private block evaluates the predicate correctly and enforces acceptance. No copy of a shared input is used in place of its A bit. Thus E dominates the number of false predicates. Exact CSP solutions extend uniquely. This charges violations on the *submitted candidate*, irrespective of how the solver computes it. It does not require separate solver computations per block.

At H=0 every ordinary D is zero. In plain OTR-4 the weight of a candidate is at most E. In v2 every nonzero triple outside the routed q rows costs at least one failed equation at that site. A nonzero clean q triple needs a nonzero earlier private o triple, which already pays a failure. Hence full bit weight is at most 6E. The seed row cannot be clean with nonzero triple when H=0. At full satisfaction H=1 and the d tags are one. Thus a weight threshold d/2 and E<d/12 exclude the dormant escape without inspecting H. One can instead require H=1 directly.

## From few errors to a real satisfying input

Use Dinur, [The PCP Theorem by Gap Amplification](https://www.cs.toronto.edu/~toni/Courses/PCP/handouts/pcp-dinur.pdf), Definition 2.2 and polynomial assignment-tester construction in section 9. A tester for a Boolean circuit has perfect completeness and rejects every proof on primary string y on at least epsilon times the relative distance to the accepting strings, for an absolute epsilon>0 (distance one for empty set). Convert constant-alphabet labels into constant-length Boolean blocks. On primary vertices use the actual Boolean bits; on proof vertices use a total decoding onto the alphabet. Omit unused proof vertices. The primary length is O(d) for the code below, since in the nonempty case each primary bit must be tested since flipping it leaves the code, and one may repeat the whole test list equally often until its length dominates the primary length. A tester with no constraints would violate soundness on a noncodeword.

Given a circuit C on n>=1 inputs test membership in the set of encodings of accepting inputs. Here is one elementary polynomial-length code. Choose a field of size Q a power of two between 2n and 4n inclusive for n>=2, using Q=8 for n=1. Use the n bits as polynomial coefficients of degree below n. Evaluate on the whole field and encode each symbol by its Q-bit binary Hadamard word. Distinct words differ in at least 1/4 of positions. Field tables can be built by polynomial-size exhaustive search for an irreducible polynomial of logarithmic degree. Membership and extraction on exact codewords use interpolation, coefficient checks, re-encoding and C.

Within relative distance 1/32 decode each symbol by nearest Hadamard word. Fewer than Q/8 symbols are wrong since each error costs at least Q/4 bit errors. Recover the polynomial by solving for a nonzero locator L of degree at most floor(Q/8) and numerator P of degree at most n-1+floor(Q/8), with P(a)=L(a) times the received symbol at each a. A solution exists by vanishing at all errors. Every solution has P=L times the original polynomial by counting agreement roots. Divide, check binary coefficients and verify C. 

Consequently if H=1 and E < epsilon d/32, a polynomial decoder recovers an accepting input of C on every such output. Equivalently choose the weight condition above and E<delta d for delta=min(1/100,epsilon/32). This gives a constant relative gap since m<=Kd. In particular every advanced candidate on NO incurs linearly many failed checks. On YES the same holds for candidates whose primary word is far from every accepting encoding. It does not imply all incorrect candidates have large error. Tester proof extensions may be nonunique.

A randomized polynomial algorithm producing a qualifying approximate repair on every YES with probability >=1/2 implies SAT in RP by decoding and verification. Conversely RP=NP allows exact search by prefix queries and amplification. No uniqueness assumption is needed. Counting failures alone without the progress condition is useless because the original zero witness has one failure.

## Approximate internal computation made compulsory at output

For each test independently vary two public bits x_i,y_i encoded by addresses H or the private L_i. In a private block compute l=D(addr(x_i),addr(x_i)), a=D(l,l), and analogously b from y_i. Add c=D(a,b), z_i=D(c,c), six rows total. Every clean block at H=1,L=0 gives z_i=x_i y_i. A candidate could falsify a shared L for one error. Using the private zero instead protects against that shortcut. Thus there are at most E incorrect extracted products. All address bits are affine in x,y on fixed layouts. At H=0 the private L_i rows still output zero. All-zero initialization is preserved.

Fix any satisfiable base and let x,y vary independently. Let a randomized XOR-AND solver use at most q<=d ANDs per tape, with arbitrary sharing and free affine operations. For some data input its probability of producing an active candidate with at most t failed equations is bounded by

    min(1, sum_{j=0}^t binom(d,j) (3/4)^(d-q)).

Indeed fix a tape and any fixed error pattern of weight at most t. XOR it into the extracted products for free. The exact-product average-success bound applies: annihilate the q gate columns by a left kernel of dimension d-q, expand the affine system indicator into characters, and use bias at most 2^(-weight) from independent product pairs. Projection to pivot coordinates bounds the sum by (3/4)^(d-q). Union over patterns, average tapes, and then take the worst input. The average bound also holds with a factor 2^s for s retained advice bits selecting the suffix, provided the seed is independent of the data and all other data-dependent state is charged. For whole circuits full retention needs no surcharge.

For t<=d/100 and q<=3d/4 this is <=2^(-0.0229 d) by the binary entropy bound on Hamming volume. The same holds for heavy candidates by the dormant bound. This uses fresh product inputs and explicit output sites. It cannot yield superpolynomial work in the serialized length. The tester amplifies wrong answers, not the time to find a correct one. The model allows global reconstruction and no fixed path is charged.
