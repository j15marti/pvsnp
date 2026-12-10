# Discounted separator amplification: an exact multilevel obstruction (DSA-1)

**2026-12-10, epsilon-contraction track, iteration 1.** Status: proved exponent-accounting identities and scoped construction; conditional on the specified collapse for the simulations. No unrestricted SAT lower bound or P-versus-NP separation. This is an optimization of the repository's SICL/SRDL route, not a claim of priority over alternation-trading literature.

## 1. Reviewed frontier

Read the [curated README](../../../README.md), blob 6a2190638200afc0974b97ae194804ec5384ef6a; [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f; [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842; and [CRF-1](../01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md). The current frontier obtains the one-layer asymmetrical bound gamma max(1,b,p,gamma ell), a golden-ratio threshold for raw separators, and a conjectural retained global epsilon contraction. The question here is whether arbitrarily many local split/compress operations can themselves achieve the latter.

Primary literature: Murray–Williams explicitly distinguish bottom-up circuit-composition amplification from top-down alternating checkpoint verification [1, pp. 8:7–8:9, Lemma 4]. Buss–Williams permit dual speedup rules and merge neighboring quantifiers, but characterize a restricted inference system [2, §6]. The following calculations use the repository's ordinary multitape, unary-clock collapse parameter, not a claim about the full Buss–Williams system.

## 2. Raw hierarchy and its capacity inequality

Let the dependency skeleton be a path of H = N^d vertices, or an ordered chain of transition regions with the same vertex accounting. At depth i (1 <= i <= k), each current interval is split by at most K_i explicitly listed separator vertices; the remaining components are consecutive intervals. Each final region contains at most L remaining vertices. Splits may be nonuniform across nodes. A missing split can be padded as K_i = 0. The depth k is finite and fixed before N tends to infinity.

**Lemma DSA-1A.** The capacity inequality is

    H + 1 <= (L+1) product_{i=1}^k (K_i+1).

Proof: removing K separators from an interval yields at most K+1 children. If each child contains at most h vertices, the parent contains at most K+(K+1)h = (K+1)(h+1)-1. Induct from the leaf bound. Equality can be attained in the abstract chain counting model by full balanced splits, up to rounding. This is a combinatorial statement independent of collapse.

Write K_i+1 = N^(r_i+o(1)) and L+1 = N^(ell+o(1)). Then

    sum_i r_i + ell >= d, r_i,ell >= 0.        (1)

This bound concerns raw separator counts, not independent Shannon bits. For a chain of full configurations, the actual list at a node contains K_i configurations of width W=N^(s+o(1)) (plus delimiters). The list exponent is b_i=r_i+s for active levels with K_i >=1; an empty level can be removed. For the most favorable bit-boundary accounting use b_i=r_i, ignoring width. In a general bounded-degree computation DAG, the existence of such a path decomposition is not guaranteed.

## 3. Cost of recursive local admission

Assume NP=coNP and use a fixed gamma >=1 that converts co-nondeterministic time t to nondeterministic time t^(gamma+o(1)) on a standard multitape model. By complementing the inclusion, the reverse polarity is available with the same exponent. The fixed unary-clock bounded-acceptance language supplies gamma under collapse; the clock writing is included. A fixed strict exponent slack can replace every o(1) use.

At level i, suppose a sound and complete local satisfiability predicate has a decomposition into child predicates by shared boundary guesses:

    Reach_i(z) iff exists A_i forall j Reach_{i+1}(Extract(z,A_i,j)).

The existence of one common boundary assignment is essential. Child variable sets must be disjoint after the assignment, or the exact reachability endpoints must agree. No untrusted topology or source formula is allowed. Let e_i be the explicit parent input exponent, b_i the boundary certificate exponent, p_i the charged extraction exponent, and u_{i+1} the nondeterministic exponent for a child predicate on its complete extracted input, expressed on the original N scale.

One conversion makes the child predicate co-nondeterministic at exponent gamma u_{i+1}. Merge its universal branching with the choice of j. Convert the whole resulting co-nondeterministic predicate for a fixed boundary list to nondeterministic time, then retain the outer existential boundary guess. The resulting **guaranteed upper ceiling** is

    u_i = gamma max(e_i,b_i,p_i,gamma u_{i+1}).   (2)

In particular, a level-dependent local algorithm is not invoked on the whole ancestral index: the child must be explicitly extracted in time N^(p_i+o(1)), with all necessary input and boundary data included in its own clock. If this cannot be done, (2) is not justified. This is the same asymmetric construction as the frontier, iterated inside out. The individual nondeterministic algorithms are uniform for each fixed k,d.

A concrete realization is fixed-length reachability for a fixed nondeterministic multitape machine with configurations of width W, a copied read-only source of length N, fixed segment endpoints and a clock. Guess actual intermediate endpoint configurations. Each child sees the source and its two endpoints, with scan/copy cost at most N+O(K_i W) up to logs. The leaf guesses a genuine local computation and checks its final endpoint in time O~(N+W+L). Input head positions and range checks are charged. Global acceptance can use an existentially chosen final accepting configuration with the additional N+W cost. No free indexed access is required for this implementation.

## 4. Exact optimal multilevel exponent in the ideal accounting

Ignore e_i,p_i floors and full configuration width for now, set b_i=r_i, and set the leaf exponent u_{k+1}=ell. This is the optimistic relaxation of (2). Expanding the max recurrence gives a root exponent ceiling

    U = max( gamma r_1, gamma^3 r_2, ..., gamma^(2k-1) r_k, gamma^(2k) ell ).

**Theorem DSA-1B (discounted separator capacity).** The exact optimum of this relaxed exponent program subject to (1) is

    U_min/d = 1/S_k(gamma),

    S_k(gamma) = sum_{i=1}^k gamma^(-(2i-1)) + gamma^(-2k).

For gamma>1,

    S_k = A + (1-A) gamma^(-2k),   A = gamma/(gamma^2-1).

For gamma=1, S_k=k+1.

Proof: if a common ceiling U is available, each r_i <= U/gamma^(2i-1) and ell <= U/gamma^(2k). Equation (1) then implies d <= U S_k. Conversely choose each variable at its cap with U=d/S_k, so their sum is exactly d. This is feasible in the continuous exponent program; fixed rational approximations and slack implement the ideal split capacities.

Consequences:

* For k=1, recover U_min/d = gamma^2/(gamma+1).
* If gamma >= phi=(1+sqrt(5))/2, then A <=1 and S_k<=1 at every finite k. No number of recursive raw separator levels can establish U<d by this program.
* If 1<gamma<phi, the ideal limit as k grows is U_min/d -> (gamma^2-1)/gamma. At phi, every depth gives exactly U_min=d.
* Positive input/configuration floors only worsen this program. In the full configuration model, b_i=r_i+s at k active levels, hence U S_k>=d+ks. The leaf also forces U>=gamma^(2k) max(1,s). Thus unbounded recursive depth cannot be silently taken at a fixed d.

This is an exact obstruction to *the upper-bound accounting strategy*, not a lower bound on all algorithms implementing a reachability predicate. The collapse conversions might be faster on special instances; other algorithms may avoid the separators. The obstruction does not require a hypothesis about actual circuit hardness.

## 5. Local epsilon savings are discounted, not retained global savings

Suppose a genuinely sound common compressed boundary representation is proved at each level, with guarantee b_i <= lambda_i r_i, where lambda_i=1-epsilon_i lies in (0,1]. Ignore all additive input, extraction, configuration and verification costs to favor the construction. Use the guaranteed bound itself (not an unproved smaller actual cost) in (2).

The exponent program now has

    U = max_i { gamma^(2i-1) lambda_i r_i, gamma^(2k) ell }.

Exactly the same minimax proof gives

    U_min/d = 1/S_k(lambda,gamma),

    S_k(lambda,gamma) = sum_{i=1}^k gamma^(-(2i-1))/lambda_i + gamma^(-2k).  (3)

The necessary and sufficient strict crossing condition **in this ideal exponent program** is S_k>1. This is an additive weighted capacity, not the product of retained global contractions.

**Corollary DSA-1C.** If lambda_i >= lambda_0 >0 at all levels, then

    S_k <= (A/lambda_0)(1-gamma^(-2k)) + gamma^(-2k).

Consequently, no finite depth crosses whenever gamma^2-1 >= gamma/lambda_0. In the constant lambda_i=lambda_0 case the bound is exact, and arbitrary depth can cross iff gamma^2-1 < gamma/lambda_0, for gamma>1.

In particular, the divergent schedule epsilon_i=1/(i+1) satisfies sum epsilon_i=infinity and product(1-epsilon_i)=0, yet lambda_i>=1/2. For this schedule and gamma>=1+sqrt(2), there is no crossing even in the ideal model. More precisely, for gamma>1 its limiting capacity is

    S_infty = gamma/(gamma^2-1) - gamma ln(1-gamma^(-2)).

At gamma=5 this is about 0.41244, below one; the simpler uniform bound already gives S_k<=1. Constant 10% local savings yield A/0.9 for the infinite-level capacity, not a geometric global reduction. For gamma=5 the constant local compression envelope requires lambda<5/24, equivalently epsilon>19/24 (79.1667%), before sufficient depth can cross in this relaxed model. Real extraction or input costs can only raise the requirement.

The point is logical: SACL's conjectured recurrence contracts the *whole final source-bound admission exponent*, while this construction discounts savings made in separately nested local subproblems. The divergent-series algebra is correct for SACL, but does not prove it from divergent local epsilon gains.

## 6. Can polarity sharing recover one slowdown per level?

There is a genuine conditional improvement for deterministic functional reachability. Let R_i(u,v) mean that the unique padded deterministic trajectory from u has endpoint v after the specified local interval. Both R_i and its complement can be expressed as an existential list of actual checkpoints followed by universal checking of child intervals. For the complement, existentially choose a different actual endpoint v' != v and certify the path to it. Total determinism ensures existence and uniqueness; invalid configurations are rejected according to the fixed local semantics.

Inductively suppose each child predicate and its complement has a nondeterministic algorithm of exponent u_{i+1}. Negating the latter gives a co-nondeterministic child algorithm for the predicate itself at the *same* exponent, without a further collapse. Universal child selection merges with that algorithm. One co-nondeterminism elimination then suffices. The same argument constructs both polarities for the parent. Starting at deterministic leaves, this yields

    u_i = gamma max(e_i,b_i,p_i,u_{i+1}).

This is a sound version of polarity sharing, with actual endpoint guesses, extraction and input width charged. The ideal raw optimization becomes

    U_N/d = 1/[sum_{i=1}^k gamma^(-i) + gamma^(-k)].

The denominator is (1-gamma^(-k))/(gamma-1)+gamma^(-k) for gamma>1. Its limit is 1/(gamma-1), but for gamma>=2 it is at most one at every finite depth. Under P=NP, a deterministic hierarchy contradiction still needs the final nondeterministic-to-deterministic conversion at factor gamma. The deterministic ceiling is gamma U_N, so a strict crossing requires that denominator >gamma. For gamma>=phi this never holds: for phi<=gamma<2 the denominator is at most 1/(gamma-1)<=gamma, and for gamma>=2 it is <=1. This is again a restricted split program, not the optimal alternation-trading frontier.

For arbitrary nondeterministic reachability, a witness of a different endpoint does not prove that the requested endpoint is unreachable; both endpoints can be attainable. Thus the construction does not supply the simultaneous polarity bound for arbitrary nondeterministic hierarchy-hard sources. In particular it cannot combine the one-slowdown nondeterministic hierarchy route with the deterministic uniqueness property without an additional theorem. A dual algorithm for both polarities with subcritical costs would be a meaningful separate research target.

## 7. Fixed two-block flattening is not a free escape

A complete hierarchy of explicit separator lists can instead be existentially guessed all at once, followed by a universal choice of leaf and a local test. This retains two blocks (or three if a leaf has an existential local witness), but it charges the entire boundary assignment.

Let K_total denote the number of distinct explicitly retained separator vertices over all levels. The final leaf intervals are components after deleting all these vertices. The same one-layer argument gives

    (K_total+1)(L+1) >= H+1.

This holds for arbitrarily nonuniform splits. Consequently the ideal raw shared index has b+ell>=d; no improvement over the frontier's one-layer bound comes from flattening explicit boundary lists. If list entries encode full configurations their size is additionally charged. A common circuit that can generate them without materializing the whole list is outside this obstruction; it needs an actual compressed shared-strategy theorem and efficient authentication, not a renaming of the hierarchy.

For a constructive positive example, deterministic linear/affine transitions can have such a shared index through matrix powers as established in the prior IHD/linear controls. That class is efficiently fast-forwardable and no hierarchy-hardness transfer is established. The Murray–Williams amplification hypothesis is stronger than raw local checkpoint savings: it composes entire transition circuits with small size, rather than incurring the weighted sum (3). It cannot be inferred from the raw hierarchy.

## 8. Resource ledger, limits and next experiment

* Every boundary list is a materialized certificate, guessed within its time budget, not efficiently constructed by assumption. In the branch that handles it, peak resident space is at least its bit length B_i; maintaining it for R charged steps costs at least B_i R in the visited/retained-footprint CM convention. An actual collapse algorithm is charged its full time and space, including the unary clock; on a standard bit-write machine space is at most time and CM is at most O(T^2) for the same run. No stronger simultaneous bound is inferred.
* The extraction algorithm pays for source and local inputs, child endpoint representation and any circuit evaluation. Any circuit index must include its gate description and all dependencies. Deterministic time-to-circuit conversion may be used only for the actual deterministic realization; no circuit-size bound for nondeterministic computations is silently inferred.
* Separator counts are not entropy. An information-transfer lower bound from a cut requires an actual independent-output recovery contract and restrictions on rereading/advice. No such lower bound follows for arbitrary histories merely from (1).
* The result does not establish nonrelativization or nonalgebrization of a separation. It neither assumes ETH/SETH nor invokes unproved circuit lower bounds.

**Next experiment:** test a source-bound *relational* summary that replaces a whole subtree of separator obligations by one exact semantic relation, rather than recovering all its boundary values. Measure the shared description, charged lookup, and residual verifier as a single exponent a_j on the original input scale. A genuine global recurrence a_{j+1}<=(1-epsilon_j)a_j+K_j with fixed alternation complexity is still the required missing lemma. A useful hostile control is the IHD hard-output embedding, which defeats universal exact value reconstruction; CRF-1 separately tests same-system reflection. Do not infer retained coverage from either local savings or independent good subsequences.

## References

1. C. D. Murray and R. R. Williams, *Easiness Amplification and Uniform Circuit Lower Bounds*, CCC 2017, Lemma 4 and comparison of prior methods, pp. 8:7–8:9. https://doi.org/10.4230/LIPIcs.CCC.2017.8
2. S. R. Buss and R. Williams, *Limits on Alternation-Trading Proofs for Time-Space Lower Bounds*, Computational Complexity 24 (2015), 533–600, especially the dual speedup/slowdown rules. https://doi.org/10.1007/s00037-015-0104-9 ; full preprint https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
3. Repository sources linked in §1, especially semantic acceptance frontier §Shared boundary indexing and asymmetric slowdown.

**Conclusion:** recursion by itself does not amplify the local epsilon gains into SACL. The strongest new result is the exact discounted-capacity formula (3), together with its divergent-epsilon counterexample and the rigorous polarity-sharing variant. The missing global semantic contraction remains open.
