# One internal NOT and shared translation queries in GCR-7

24 December 2026. Scoped unconditional results for the reversible [U3710](one_pin.md) interface. The input is an explicit odd-width reversible row sequence. Pin initial lane zero to 0 and ask for odd terminal parity. All other initial lanes are free. Related controls are [U3711](quadratic_cut.md) and the two-sided density bound [U3713](cut_density.md).

## One edit of a certified NO instance is NP-complete

Let p denote lane zero, z a selector, x the variables of a nonempty 3-CNF F, and b arbitrary borrowed workspace. Use the U3710 compiler for the Boolean formula z AND F(x) with its final parity-gather circuit omitted. This gives an explicit native reversible sequence A with effect

    A(p,z,x,b) = (p XOR zF(x), z, x, b).

Let G gather the parity of all lanes other than p into p without changing them. The unedited sequence is A, A inverse, G. Its terminal parity is p for every initial state, with a direct syntactic cancellation certificate. Insert a single native NOT on lane z exactly between A and A inverse. For the edited sequence the result at lane zero before G is

    p XOR zF(x) XOR (z XOR 1)F(x) = p XOR F(x).

Consequently the edited terminal parity is F(x) on the pinned input. Every satisfying x extends with all choices of z and b, and every edited witness projects to a satisfying x. In particular the count is 2^(1+|b|) times the number of F witnesses. The sequence and the dense row encoding are polynomial in the source length. Guessing the complete initial state and simulating gives NP membership. Require the input format to specify A and the edited lane, or check the palindromic layout explicitly. The associated complement is coNP-complete.

The hardness is for a uniform solver receiving the prefix. A base decision bit or a generated certificate of the unedited NO is insufficient as a complete summary of all possible edited answers. The reduction permits inspecting or preprocessing A, and it does not bound that preprocessing. The checked YES convention still allows an efficient solver to return the correct answer on both versions.

## Exact cut law for every translation edit

Keep one fixed A and use the same cancelled suffix A inverse followed by G. Write s for the complete cut state and g(s) for lane zero of A inverse at s. It is balanced by bijectivity. Insert a translation s↦s+a, with addition over GF(2); a unit direction is exactly one NOT. Cut states representing accepted pinned inputs are precisely

    g(s)=0 and g(s+a)=1.

The two mismatch types pair by s↦s+a. Thus the acceptance count is half the support size of the derivative D_a g(s)=g(s+a)+g(s). Conditional on the pinned inputs, the acceptance probability equals the derivative support fraction of the full cube. This specializes the U3713 cut identity.

The NO masks are exactly K={a:D_a g=0 identically}, the translation period subspace. It is closed under addition by the identity

    D_(a+b) g(s) = D_a g(s) + D_b g(s+a).

Two masks in the same coset of K have the same derivative function and the same accepting cut states, so their original initialization witnesses are also identical as sets. Conversely, equal derivative functions imply masks differ by a period. The NO family comprises one coset. Across any explicitly given mask subspace V, the number of distinct derivative functions is 2^(dim V−dim(V intersect K)). Every nonzero quotient coset has a witness. If the cut is known, a basis of K gives an exact linear online decision rule for all words a, while a certificate of a YES can name a cut mismatch and invert A. This classification gives no efficient means of finding K from arbitrary A.

For a direction constrained to be an affine function a(u) of the challenge bits, the NO inputs form an affine subspace or the empty set. Therefore this fixed-prefix, affine-translation interface cannot realize an arbitrary Boolean decision table. In the SAT reduction above the prefix changes with the formula. In particular, hardness of the single edit does not imply hardness of a batch of translations for one fixed preprocessed prefix.

## Compute the period space for a low-degree pulled-back pin

Promise that g has Boolean algebraic degree at most D. Here Boolean polynomials are multilinear. This promise may be supplied by a syntactic depth bound or a verified coefficient presentation. Interpolate g by evaluating A inverse at inputs of Hamming weight at most D and using Boolean Möbius inversion on subsets of each support. For fixed D, polynomially many evaluations and operations suffice. Interpolation alone does not certify the degree promise for arbitrary A.

Initialize V to the full direction space. Calculate D_a g symbolically for each basis vector a of V. Stop if they are all zero. Otherwise let t be the maximum degree of any of those derivatives. The derivative of any vector in V also has degree at most t because of the identity above. Translation of a multilinear polynomial preserves its top homogeneous component, since any nontrivial use of a constant term lowers degree. Hence the degree-t coefficient vector of the derivative is a linear function of the mask on V, even if the full derivative is not linear. Take its kernel on V and repeat. Each proper refinement reduces the dimension. Every genuine period survives, and when all basis derivatives vanish the entire surviving space consists of periods. Thus this process computes K in polynomial time for fixed D. It shares one coefficient table and one evolving direction space across the entire batch. Canonical reduced row echelon form permits exact equality checks without a collision assumption.

To construct a witness for a nonperiod a, take a highest-degree monomial of the nonzero derivative, set all variables outside its support to zero, and test the assignments on that support. Its coefficient persists, so one of these points has derivative one. Degree is at most D−1. If the point has g=1, translate it by a to obtain a point with g=0 and derivative one. Invert A to recover an accepting initialization. For quadratic g there is an especially short version. The derivative has linear part B(a,s) for the polar form B, and constant g(a)+g(0). Restrict first to the radical of B. The remaining constant condition is linear on the radical, so ordinary elimination gives K directly.

## Transfer and barrier status

The single-edit construction preserves NP-completeness, explicit forward and backward simulation, a named internal gate, and a polynomially verifiable witness. The full translation classification permits sharing and includes an exact polynomial algorithm under a degree promise. Neither compiling the source nor certifying a mismatch forces a polynomial-time solver to give a false NO. The period identity and balanced mismatch argument also hold for an opaque permutation evaluated with inverse access. Fixed-degree interpolation is algebraic. Explicit native routing in the reduction alone gives no nonrelativizing or nonalgebrizing separation argument.

[Finite checks](internal_edit_check.py) compare the compiler with the source formula over every state of four small circuits and compare the period algorithm with exhaustive translation testing on small Boolean polynomials.
