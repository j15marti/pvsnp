# GCR-SAT v6.2 | Residual extraction with a moving address

24 December 2026. Unconditional circuit bounds on exposed pins. No separation of P and NP.

## Promise and cost

Let x range over a finite nonempty set X of binary descriptors, with a forced bit B(x). All r query pins z are independently exposed and every pair is promised. Let G(x,z)=B(x) XOR R(x,z). A GCR witness can supply the correction provided all legal witnesses agree on the bit, and the verifier computes it within its budget. In the point case R=[z=a(x)] a forced address suffices. The argument assumes no efficient address finder. To transfer to formula inputs the template bits must be affine functions of these pins or the encoding cost must be deducted.

Use binary AND count MC with free affine maps over F2, unrestricted depth and arbitrary reuse. MC_e(B;mu) allows error at most e under a distribution mu on X. This concerns the minimum of a single circuit on the promise. A hard restriction of the descriptor set may be used throughout.

## Forward elimination, backward choice of a residual

Suppose R(x0,.) has odd support for some x0. Fix 1 <= l <= r. For *every* correct s-product circuit there is one set J of l original query coordinates and a circuit with at most s-r+l products on x and v in {0,1}^l that computes

    B(x) XOR R(x, Dv + o(x)),      (Dv + o(x))|J = v.

D is fixed, and o may be nonlinear. No independent circuit for o is needed.

Proof. At the first product involving a remaining free query variable, solve an operand v_i + L(v_rest) + h(x) to a constant. L is linear and h uses only already available computations independent of free query variables. Replace the product everywhere by zero or the other operand. Substitution into all consumers is affine in the remaining variables and previous wires, with no new product. Earlier products remain independent of free variables. The two branches partition the surviving cube at x0. Choose the one with odd correction support. Its remaining free variables still label original coordinates. While the free dimension is at least two, the residual at x0 has full Boolean degree, since the top coefficient is the XOR of the truth table and adding B(x0) preserves odd parity. It cannot be affine. Thus r-l distinct products can be removed. This proves the formula. The branch choice is existential for general R. For a known reference point, track its surviving coordinates instead.

Let A_x be the support of R(x,.). For each l-set J let b_J(x) be a proposed pattern on J with at most c products, satisfying

    Pr_mu[b_J(x) belongs to projection_J(A_x)] <= e.

Then

    MC(G) >= r-l + MC_e(B;mu) - c.                       (1)

Indeed substitute the pattern for the surviving pins of the extracted circuit. Only a projected hit can corrupt B. Use the worst cost and error over J, or any bounds valid for every J obtainable by the pivots. Pointwise avoidance gives exact extraction. This counts the added computation once, including any sharing among pattern bits. The same extracted circuit serves all patterns on its surviving pins.

## Consequences

1. If |A_x| <= k, average over constant patterns after elimination. For any mu a single pattern has error at most min(1,k/2^l). In fact the sum of the errors of the 2^l residual circuits is at most E_mu |A_x|, by injectivity of v -> Dv+o(x). Thus even a point address with full range gives MC(G) >= r-l + MC_{2^-l}(B;mu). No VC restriction is needed. Selecting a best constant can be nonuniform. With a known reference point, sampling a uniform constant instead gives the same error bound separately at each x over the coins.
2. A common support union of VC dimension d<r permits l=d+1 and c=e=0 by picking an absent projection on J. More generally suppose every support lies in a radius-k ball around a descriptor-dependent prediction h(x), k<r. On any k+1 surviving pins take the bitwise complement of h|J. Only those bits need be computed. If their worst joint cost is c then MC(G) >= MC(B)+r-k-1-c. In particular h affine is free. For x=(u,y) with u an arbitrary r-bit word and a(x)=u XOR e_{j(y)} for a witness-selected index j, the raw range is the entire cube. Two complemented surviving u bits suffice, giving MC(B)+r-2. This is a moving forbidden pattern even when no fixed forbidden pattern exists.
3. For an affine point address a(x), take l=1 and flip the predicted surviving bit. This proves the exact identity MC(G)=MC(B)+r-1. The upper circuit multiplies the r affine equality factors and XORs B. More generally, for any point address of joint cost c, evaluation gives MC(G) <= MC(B)+c+r-1. The extra charge cannot be amplified universally by restoring the same pins. In the affine case, starting with an optimal implementation of B, restoring G costs at least r-1 net new gates even with arbitrary rewriting, because of the equality. A cycle of exact transformations back to the same function cannot yield a positive net saving on a minimal circuit. This does not exclude savings on nonminimal implementations or a genuinely different residual problem.
4. For arbitrary point addresses a different exact recovery uses l=2. Evaluate the extracted circuit at three distinct remaining patterns and take majority. At most one can hit. If p products in the extracted circuit have no syntactic dependence on v and t are downstream, the cost is at most p+3t+1, since majority(a,b,c)=a XOR ((a XOR b) AND (a XOR c)). Thus MC(B) <= s-r+3+2t for r>=2. The approximation in (1) can be removed at a price controlled by the surviving query-dependent computation. A known shareable joint evaluation may lower that price further. This upper simulation is not a claim that three independent evaluations are necessary.

## Errors and ledger

For a point correction, a premature affine stall with at least two live pins gives a four-query error set at x0. Take the surviving exceptional point and flip two distinct live pins singly and together. The required XOR on this face is one, the candidate XOR zero. If all pivots succeed, errors of the residual on non-hit patterns lift. In particular with exact avoidance every residual error lifts. A reference witness establishes the address only under the forced-address promise. The construction alone does not certify that arbitrary descriptors satisfy that promise.

The v6.2 ledger assigns each executed binary product a fresh triple and two distinct parent/child role pairs. A full gate trace has at least seven such allocations per product. For the elimination audit tag each deleted product by its original producer and update all outgoing uses together. The residual proof concerns circuit structure, not the runtime of a solver that skips gates. Ledger bits and replay time are separate. These bounds remove at most r-1 products by this mechanism. The hard term MC_e(B;mu) needs an independent lower bound. Neither oracle barrier is overcome.

[Finite controls](check_moving_address.py) check the point pivot, the translated one-hot example and the constant-pattern averaging inequality. See also [repair compatibility](repair_split.md), [NO-cut probes](no_cut_probes.md), [Boyar, Peralta and Pochuev](https://doi.org/10.1016/S0304-3975(99)00182-6) and [Aaronson and Wigderson](https://www.scottaaronson.com/papers/alg.pdf). No priority claim.
