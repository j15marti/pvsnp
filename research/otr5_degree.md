# A logarithmic prediction deficit with free low-degree computation

[Finite controls](check_otr5_degree.py) · [Sparse local labels](OTR-5.tex) · [Earlier affine comparison](hankel_space.md)

The restriction below is on functional degree after cutting internal wires. There is no size bound on the rest of the computation. This is a restricted search theorem. The explicit family also supplies a polynomial escape on easy cores.

## Same input coordinates for every output

Fix any satisfiable CNF core with at least one witness bit. Let d>=2 and k,n>=1. Use independent uniform input banks X_1,...,X_(d-1) of length n and Y of length n+k-1. For 0<=j<k set

    Z_j = XOR_{i<n} Y_(i+j) product_{l=1}^{d-1} X_(l,i).

The product can be shared across every shift. To couple to the GCR-7 mixed-bit interface, take a legal core witness w and require answer roles R_j = Z_j XOR w_(j mod |w|). Equivalently use the mixed difference at zero of G(p,q)=pq(Z_j XOR w_(j mod |w|)). The full selection exposes w and R. Their affine recombination recovers Z for every legal answer, even if w was chosen after seeing the banks. This deliberate coupling does not make the decision bit hard.

Compile with functional fan-in two gates and pin bank bits by unit clauses repeated to width three. Use U3822 with alternating quadratic padding. Each raw frame bit is affine in at most one bank bit because only one sign source changes per pin clause. Encode each selected position as a binary number. At each free variable role its two possible block starts differ in some fixed coordinate. That bit or its complement extracts the proposed value, with arbitrary behavior on invalid outputs. Thus a verified complete selection implies correct Z via a fixed affine readout of the proposal alone, without charging an appended verifier. The verifier has O(nd+nk+core size) gates. For core size O(n), k<=n, d<=n the encoded length N is polynomial in n. The family retains NP-hardness by allowing arbitrary cores and choosing n large enough.

## Correlation proof

The correlation argument uses the classical generalized inner product method. See [Viola and Wigderson, Norms, XOR Lemmas, and Lower Bounds for Polynomials and Protocols](https://theoryofcomputing.org/articles/v004a007/). We apply it to linear combinations of shifts sharing the same Y bank and then to the selection interface.

Put t=d-1, epsilon=(1-2^(-t))^(n/2^t). For any nonzero output mask a and any Boolean polynomial P of degree <d in the raw banks,

    |E (-1)^(a.Z + P)| <= epsilon.

Indeed T_i = XOR_j a_j Y_(i+j) is a uniform n-bit vector because the shifted rows have distinct first nonzero positions. Apply Cauchy-Schwarz t times, each time squaring the absolute expectation, averaging outside one new X bank and duplicating that bank independently. After these steps the original bias to power 2^t is at most the expectation of the sign of the mixed difference. Every surviving monomial of P must have contained a variable from each of the t banks. It therefore has no Y variable. The remaining Y-dependent exponent is

    sum_i T_i product_l (X_(l,i) XOR X'_(l,i)).

Averaging Y kills it unless the vector of products vanishes, an event of probability (1-2^(-t))^n. This proves the inequality. All other data, including the core and the random tape, are fixed independently of the banks.

For any vector P of k polynomials of degree <d, Fourier expansion of the equality indicator gives

    Pr[P=Z] <= beta = 2^(-k) + (1-2^(-k)) epsilon.

The same proof works on any independent projection to l output parities with k replaced by l.

## Arbitrary shared computation and entropy

Fix a tape and suppose a b-bit value D computed arbitrarily from the banks selects one of 2^b low-degree vector predictors. The predictors may use all original inputs, have unlimited size, and depend arbitrarily on the selected value. By union over fixed choices success is at most 2^b beta. Do not condition the bank distribution on a correct guess. In particular this applies to any b internal signals whose replacement by constants always leaves degree <d at the recovered output. Count every bypass that violates this condition. The cut may be chosen separately for each tape but must work over the entire bank domain.

More generally for a single fixed menu with a variable-length prefix-free choice string D, Kraft gives E[1_success 2^(-length(D))] <= beta. Thus conditional mean length on successes of probability p is at least log2(p/beta). Also every particular branch has joint success mass <= beta. Its conditional probability given success is <= beta/p. Thus the conditional min-entropy of D on successful inputs is at least log2(p/beta). With independent coins condition on each tape first, or use average guessing probability given the tape and success, which is also <= beta/p by summing the maximal joint masses. This measures dependence of the selected branch on the data. Given the entire data and coins its entropy can be zero.

A complementary criterion uses no wire cut. If the k actual predicted functions span rank at most k-l modulo degree <d, l independent output parities have low degree, so success is <= 2^(-l)+epsilon. For fixed XOR/AND circuits this rank is at most the number of AND outputs of functional degree >=d, since outputs are affine combinations of gate labels. Padding with gates need not change functional rank. In particular a circuit of multiplicative depth <ceil(log2 d) has rank zero.

## Common outlier with an explicit price

Choose d=1+floor((log2 n)/4), k=floor(sqrt(n)/4) for large n. Then epsilon<=exp(-sqrt(n))<=2^(-k), so beta<=2^(1-k). For any 0<delta<=1, ANY fixed distribution of solvers independent of the banks satisfies

    Pr[success and a qualifying cut of size <= k-1-log2(1/delta)] <= delta.

Here qualify each fixed-tape circuit globally, never using a different menu chosen for free on each input. The same bound holds for rank deficiency l>=1+log2(1/delta) because epsilon<=2^(-k) when the bound is nonvacuous.

For at most 2 N^c randomized controllers choose delta=1/(4 N^(c+1)). Their aggregate probability of success on qualifying tapes is at most 1/(2N) on average over data. Hence some single satisfiable input has aggregate at most 1/(2N), and at least half have aggregate at most 1/N. One may include both tests as a union by halving delta. For a universally successful solver on every input, the complementary tapes must have substantial probability. This is a structural obligation on an unrestricted solver, not a deficit on all its tapes.

## Escape and remaining gap

Compute the n shared products by balanced trees and combine each with the shifted Y. This uses n(d-2)+nk binary ANDs for Z and depth at most ceil(log2(d-1))+1. A known core witness then suffices to fill every other role in polynomial time. Cutting the k final Z bits and allowing arbitrary selection already costs k, and exact correctness forces rank k modulo degree <d by the correlation bound. Thus the logarithmic gap below k is meaningful but the unrestricted budget can escape it. The same signals can pay at multiple degree thresholds. No superpolynomial size or uniform separation follows.