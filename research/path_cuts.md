# Disjoint nonlinear paths for ordinary half-clique search

25 December 2026, Pacific time. [Finite checks](check_path_cuts.js).

This note tests whether an implementation can move all serial nonlinear work into a small common set of gates. We use an ordinary graph with explicit edges, a polynomial-size witness and one data word shared by every test. The conclusions concern circuit structure and a restricted counting algorithm. They do not separate complexity classes. No priority claim.

## U3792. Agreement on a flat and the randomized cut bound

### One family, several depths

Use n=2^(6u), s=2^(2u) with positive integer u. Work in the n-dimensional binary vector space K=GF(2^n) with a fixed basis. One instance supplies X in K and a graph H on s vertices. Let C be any s-bit membership mask of a clique of size at least s/2 in H. Embed C by zero extension as i(C) in K. A valid answer supplies C and all the words

    Z_h = F_d(X+i(C)),   F_d(z)=z^(2^d-1),
    0 <= h <= 2u-1,     R=2^h,   d=R+1.

Each h uses the same X and the same C. Binary polynomial degree below means squarefree degree in the input bits, not the exponent of a polynomial in one field variable. We will prove a simultaneous statement about actual circuits computing these words even if they choose C differently at different inputs. Exact search is required only on YES instances.

All maps here have uniform polynomial-size circuits. For example, start with GF(2) and repeatedly double the dimension by adjoining a root of y^2+y+a for an element a of absolute trace one. The trace polynomial is nonzero of degree less than the field size, so some basis element has trace one. The image of y^2+y is precisely the trace-zero subspace by its kernel size and trace invariance. This gives an irreducible quadratic at each step. Field addition is binary linear, squaring is linear and multiplication is bilinear, with polynomial-time construction of structure constants by the tower recursion. Each F_d is the product of d successive Frobenius powers. Thus the tests do not contain exponential tables. Balanced product trees give multiplicative depth ceil(log2 d) for F_d once X and C are available.

### Compiling to an ordinary half-clique

Make a fixed-layout CNF for the Boolean verifier of C and the Z words, using gate equivalences and an acceptance unit. Pin raw bits of H and X by one unit clause per distinct input variable. Only the signs of these units vary. For the variables of C and Z add the two-literal clauses (v OR not v) so any complete choice of consistent literals reveals each bit. Unused tautologies must not be simplified away.

With m clauses and v literal occurrences, make a vertex per occurrence and join occurrences from different clauses unless contradictory. All edges are constants or affine functions of raw bits. In particular two varying unit clauses concern different variables, and an edge from a varying unit to a fixed literal is a constant, a bit or its complement. Join a clique of v new universal vertices to all old vertices, then add 2m isolates. There are 2(v+m) vertices. An (at least) half-clique must use all v universal vertices and exactly one from each clause, since the old clique number is at most m. Conversely any valid assignment gives such a clique. The positive vertex of each added decoding clause reads out its bit. Thus the full adjacency representation is affine in H,X and the compact output is a projection. The decision reduction from half-clique just fixes X and pads H to a permitted size by the pair joins of [U3744](visible_squares.md#u3744-defeat-bounded-common-neighborhood-tests). Consecutive permitted core sizes differ by a constant factor.

This uses ordinary half-clique in the GCR-7 search track. The same verifier can instead use [U3758](otr4_matrix_prefix.md)'s literal OTR-4-v2 compilation with affine pins. The conclusions apply to projected answer bits even when a circuit returns the full trace. Both physical encodings can be much larger than n. Unlike the [recursive history table](otr4_table_access.md), all data and all fixed wiring have polynomial length in n.

### Agreement lemma

On an affine binary flat of dimension L in K and for any fixed shift a, let P be a K-valued polynomial of binary degree at most R in flat coordinates, 1<=R<d<=n. For uniform x in the flat,

    Pr[P(x)=F_d(x+a)] <= min(1, ((2^d-1)/2^L)^(1/2^R)).     (1)

Write D_b for the additive difference in direction b. For independent directions b_1,...,b_d over GF(2), the d-fold difference of F_d equals the determinant of the matrix with entries b_i^(2^j), 0<=j<d. In expanding the product of the d Frobenius factors, every surviving term uses each direction exactly once. Signs coincide in characteristic two. This [Moore determinant](https://encyclopediaofmath.org/index.php?title=Moore_determinant) is nonzero. Otherwise a nonzero binary-linear polynomial sum_j c_j z^(2^j) of degree at most 2^(d-1) vanishes on the span of those directions, giving at least 2^d roots.

For R independent directions the R-fold difference of F_d is therefore nonconstant, since we can extend them to d independent directions in K. As a univariate polynomial its degree is at most 2^d-2^R. Each direction must occur in at least one factor, consuming powers with sum at least 1+2+...+2^(R-1). The shift does not raise the degree. The R-fold difference of P is constant. Hence for fixed independent directions the equality of these differences holds at at most 2^d-2^R base points.

If the agreement set has density alpha, a random R-dimensional binary cube in the flat lies in it with probability at least alpha^(2^R). Here the base and directions are independent uniform choices in the flat and its translation space, allowing degenerate cubes. To see the bound, fix the first R-1 directions. For the indicator of a good base for that smaller cube, the last random translation gives two independent bases. Average the squared density and use Jensen, starting at dimension zero. The probability of dependent directions is at most (2^R-1)/2^L by sequential exposure. On a good cube the differences agree. Adding the dependent and independent contributions gives (1). In the special case of affine P this is the one-difference root test.

### Circuit cut with arbitrary sharing

Fix H. In a binary XOR/AND circuit allow free affine operations, all input access, unrestricted fan-out, cancellation, retention and arbitrary redesign. Flatten affine wiring so each AND has two affine operands in inputs and earlier ANDs. The dependency graph has one vertex per AND and edges for nonzero coefficients after cancellation. Use only gates needed for the projected output (or keep additional gates). Depth counts vertices on a directed path, with an empty graph of depth zero. Compare the fixed-graph reset model in [U2541](three_spine_agents/B5_circuit_proof_audit/2026-12-14_144044Z_depth_robust_cone_audit.md). Here we quantify over every implementation of the relation.

Take any topological prefix of p ANDs. Partition raw X by successively splitting on one nonconstant operand and substituting. After at most p splits all prefix labels are affine on each cell, whose dimension L is at least n-p. This is the ordinary affine partition in [U3784](cyclic_mask.md). No tape-dependent input choice is made.

In a cell remove a set S of remaining AND vertices so that the graph after deletion has depth at most h. Treat removed outputs as extra pins. Write t for the dimension of the actual deleted labels as Boolean functions on this entire cell modulo affine functions of its coordinates. Always t<=|S|. Using the chronological pivot convention of [CAC-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/polycrystal/2026-12-06_M49_CAC_CAUSAL_AFFINE_CUT.md), mark a label if independent of the affine inputs and earlier marked labels. Replace it by a guess and replace each dependent label by its affine expression in the cell input and earlier guesses. This uses actual functional identities. Computing them efficiently is not assumed.

For any fixed guesses the projected outputs have degree at most R=2^h, by induction on uncut depth. The true guesses recover the original answer. If the core has B valid masks, union over guesses and core choices and apply (1) to Z_h. Thus the cell success probability is at most

    min(1, B 2^t ((2^d-1)/2^L)^(1/2^R)).                 (2)

The cut may differ by cell. In fact the same bound holds with 2^t replaced by any number of distinct affine predictions for the removed labels sufficient to include their true values on successful runs. This is an agreement estimate on the actual solver, not a presumption that it uses a prediction list. Unlike [U3790](operand_prediction.md), these predictions do not receive the final answer.

If all cells have t<=T, replace L by n-p and t by T in (2). This also holds for a distribution of circuits independent of X, with separate topological orders, cuts and representations on each tape. Hence one fixed input attains success at most the bound over tapes. If a fraction gamma of tape and cell mass has no such cut, writing b for the capped bound, the upper bound becomes gamma+(1-gamma)b.

Take p<=n/2, R<=log2(n)/2, T=floor(sqrt(n)/8). Then B<=2^s, 2^R<=sqrt(n), and (2) is at most 2^(-Omega(sqrt(n))). For sufficiently large n these h occur in the same family. Thus at inverse-polynomial success a nonnegligible mass of cells and tapes must resist even this many arbitrary deletions. A maximal collection of pairwise vertex-disjoint paths of h+1 vertices hits every such path with its union. Whenever deleting T vertices is insufficient, there must be more than T/(h+1) such paths. Count disjointness at one scale only.

## U3793. Exact computation across many depths on the same graph family

The following estimate continues beyond the useful randomized range of (2). It uses the Boolean consistency checks of deleted signals, rather than guessing them without charge.

For an exact selector, on **every** cell and for **every** depth-h cut as above,

    (2t+s) R >= floor(L/d),          d=R+1.                 (3)

This is a lower bound on independent internal values at a depth-reducing cut, even if the core witness varies arbitrarily with X. It counts rank modulo affine cell inputs. It does not quotient by the entire final answer.

### A polynomial obstruction on a nonempty branch

Parametrize the cell by L binary coordinates y with x=x0+sum_i b_i y_i. Suppose a nonzero Boolean polynomial Q of degree e is supported on points where P(y)=F_d(x+a), with deg P<d. Then

    e >= floor(L/d).                                       (4)

Here and below products are reduced by y_i^2=y_i. To prove (4), assume e<floor(L/d). For degree-leading terms the product is computed in the graded algebra K[y]/(y_i^2). Indeed repeated indices lose degree under Boolean reduction. Let Q_e be the leading form and l_j=sum_i b_i^(2^j) y_i. The first L such forms are a basis by the Moore determinant. Since Q(P+F_d)=0, comparison in degree e+d gives

    Q_e l_0 ... l_(d-1) = 0

in the graded algebra. Apply Frobenius to the coefficients alone. The binary Q_e stays fixed. Thus Q_e times the product of each disjoint block of d successive basis forms among the first L vanishes. The change of basis is invertible in the graded algebra because the square of every linear form is zero. In its squarefree basis, multiplying by a block sends all monomials missing that block to distinct monomials and kills the others. Every monomial of Q_e must consequently meet all floor(L/d) blocks, contradicting its degree. This proves (4).

Now select any realized pivot string and core answer c on the cell. Substitute the pivot string as in U3792. For each of the t pivot gates require its original product to equal its guessed value. Each such check has degree at most 2R, since both operands have degree at most R after substitution. Also require the s computed core bits to equal c, costing degree at most R each. The product of the equality indicators Q has degree at most (2t+s)R. It is nonzero by the realized choice. On its support the substituted computation agrees with the original by chronological induction. At a dependent deleted label the affine identity is used only after earlier guesses have been verified. The argument would fail for identities known only on a different or unverified promise.

The output P for Z_h has degree at most R, and exactness gives P=F_d(x+i(c)) on the support of Q. Apply (4). This proves (3). If (3) fails for a circuit that may err, the same Q makes at least one coordinate of Q(P+F_d) nonzero, so the cell has error at least 2^(-((2t+s)R+d)). A nonzero Boolean polynomial of degree b is one on at least a 2^(-b) fraction by fixing all coordinates outside a highest-degree monomial and taking its parity. For the error variant choose c to be the computed s bits, whether or not they describe a clique. Invalid masks are already failures.

### Consequences and boundary

For p<=n/2 and 0<=h<=2u-2 we have R<=s/4. Since d<=2R, (3) forces

    t >= n/(8 R^2) - 1/(2R) - s/2 = Omega(n/4^h).

The displayed equality uses big-Omega in the indicated range, since n=s^3. For each h there are Omega(n/((h+1)4^h)) vertex-disjoint directed paths of h+1 ANDs after the prefix. For example h=2u-2 still forces Omega(n^(1/3)/log n) disjoint paths of length h+1 in vertices. The same circuit has to meet all these requirements and all use the same raw input. The argument does not add path counts from different h. It also does not infer that an arbitrary input requires the entire circuit on its own.

Working backward from separation exposes a precise limitation. Once C is known, the entire added task has a deterministic polynomial-time implementation. Its auxiliary gate labels and a literal clique can be filled in by evaluation. In the other direction the output projects to C. Thus even an exact solver experiencing all the simultaneous depth obstructions can be built in polynomial time relative to a core solver. A succinct witness and sharing-resistant paths at many scales are compatible with that upper bound. No superpolynomial size argument follows from this construction, nor has an oracle barrier been crossed.

## U3794. Exact counting with supplied chronological cuts

Here the input is a Boolean circuit, not a clique. This is an application of the same cut identities to an algorithmic suggestion. Compare [CAC-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/polycrystal/2026-12-06_M49_CAC_CAUSAL_AFFINE_CUT.md), [U0003, Section 4](https://chatgpt.com/library?file_id=libfile_77941a32189481919d4abfde7ff1232e&account_id=personal) and [Chen and Kabanets](https://www.sciencedirect.com/science/article/pii/S0304397516301189) for related counting methods.

Given a prefix of p ANDs and a supplied deletion set leaving depth at most one after that prefix, let t be the number of deleted gates, or use t supplied chronological pivots with correct affine identities on each cell. The number of inputs on which a designated output is one can be computed deterministically in

    2^p 5^t poly(description length, n)

time with polynomial working space for the ordinary structural cut. For compressed cuts charge any additional work and storage for obtaining the valid identities. The bound makes no efficient promise about discovering such a cut or proving semantic identities.

There are at most 2^p affine cells. Within each, leave the t guessed bits v as formal variables alongside the free input coordinates. The designated output and every pivot operand are quadratic in these joint variables. This follows because the uncut ANDs have no uncut predecessors after substitution. For a pivot with substituted operands A,B, let chi(z)=(-1)^z. Use the identity

    1[v_i=AB] = 1/2 + chi(v_i)(1+chi(A)+chi(B)-chi(A+B))/4.

Expand all t factors and the output-one indicator (1-chi(output))/2. There are at most 2 times 5^t terms, each a dyadic multiple of a quadratic sign. Sum over the joint variables at once. The verified pivot string is unique on each input, so no overcounting or extra 2^t enumeration occurs. To sum a quadratic sign, remove any cross term u v by writing the phase as u v + u A + v B + C with A,B affine in the other variables. Summation over u,v leaves 2 chi(C+AB), still quadratic. A final affine sign sum is zero for a nonconstant form and otherwise is signed domain size. Common denominators and accumulated integers need only polynomially many bits. Stream terms and cells.

This gives a superpolynomial saving over 2^n for polynomial descriptions when n-p-t log2(5)=omega(log n), assuming the cut is supplied and usable within the budget. The gate count beyond the cut can be large. A single quadratic output after a linearized prefix is the t=0 case. Multiple requested output equalities cost an extra factor at most 2 per equality by this expansion. We have not proved closure under the circuit compositions or the parameter bounds needed for a Williams-style lower bound. The counting algorithm alone implies no separation.
