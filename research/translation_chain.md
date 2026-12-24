# GCR-7 | Extracting a second computation from the pivot translation

24 December 2026. Unconditional scoped theorem, no separation or priority claim.
[Checker](check_translation_chain.py) · [Earlier affine charge](repair_span.md).

## A single witness and nonlinear repairs

Let B(F) be half-clique on an even number of vertices, target at least two.
A witness w selects a clique of exactly half the vertices. Use distinct
public banks W_i=(X_i,Y_i) of 2m_i bits, public addresses a_i of 2m_i bits,
and one enable z. Work over GF(2). For a fixed witness put

$$
 Q_i=X_i^T Y_i, \qquad L_i=(a_i+M_i(w))^T W_i,
 \qquad f_d=Q_d, \qquad f_i=Q_i+L_i f_{i+1}\quad(i<d).
$$

Here M_i can be the first 2m_i bits of the repeated incidence vector of w.
The final address is unused. H asks if some common clique witness passes
z f_1 = 0. Thus reset z=0 recovers unrestricted B. A polynomial-size
verifier computes the layers in reverse order. In the mixed-query template
use T_i(u,v)=u Q_i+uv L_i f_{i+1} with terminal tail zero. At the origin
with unit directions the first difference is Q_i, the second is zero, and
the mixed bit is the product term. The XOR of the first and mixed bits of
the address is the next state. Auxiliary calculations use the same witness.
The construction is NP-complete by reset. Charge all explicit banks and
wiring. Circuit results are for the displayed Boolean pins, so a transfer
to a syntax encoding must account for non-affine input generation.

Fix F to a graph with exactly one half-clique (keep just its internal
edges). With z=1, H is 1+f_1. Any fixed addresses on this restriction
can be chosen by compensating for the known masks. This easy restriction
is used to force charges without restricting F in the final reset circuit.

## The theorem

MC counts binary ANDs with free affine operations including constants,
arbitrary sharing, cancellation and depth. Set c_{d+1}=0 and

$$
 c_i=\min\{2m_i,\ m_i+c_{i+1}\}.
 \qquad \boxed{\mathrm{MC}(H)\ge \mathrm{MC}(B)+c_1.}
$$

For two layers of width m the additional charge is 2m. On the unique
witness restriction every active test in the first bank has a nonzero
quadratic part, so the affine tests there do not establish this charge.
Indeed on any graph with a witness, at fixed later pins and addresses
the active answer is the OR of terms 1+Q_1+linear. It accepts W_1=0 and
may be constant. We only claim the need for a different argument on the
designated unique-witness slice.

## Proof by extracting the translation

Maintain a circuit with a reset output computing B at z=0 independently
of all remaining repair pins. Also maintain a free affine readout of its
signals that equals f_i on a fixed active slice. The slice fixes F,z and
earlier controls, leaving the present and later banks and addresses free.
Initially use the complement of H as the readout. The readout can differ
from the reset output. Never physically impose the active slice on the
whole circuit.

Eliminate W_i throughout the circuit, including both outputs. At the
first product having a current free bank bit in an affine operand, solve
that operand to zero for one such bit. Prior products do not depend on
the remaining free bank bits, so this global substitution deletes one
product without creating any. Keep the pivot expressions as extra affine
readouts, substituting in those too. Iteration gives

$$
 W_i=Uu+v, \qquad j=2m_i-\dim u,
$$

where j products have been deleted, U is constant with independent columns
(the surviving original rows are an identity), and v is independent of u.
At termination all products are independent of u and v is affine in the
surviving signals and nonbank inputs. The current readout is affine in u
with a constant slope. The reset answer is still B on every F since it
was independent of this entire bank. This holds even when the pivot
translations depend on F,z and all later inputs.

Write P(s,t)=Q_i(s+t)+Q_i(s)+Q_i(t). Its matrix exchanges the two halves
and is invertible. On the active slice all second differences along
V=im U vanish. Hence P vanishes on V times V, so V is contained in its
orthogonal complement for P and dim V <= m_i. This forces j >= m_i.
The final layer needs no further argument.

If V is zero the charge is already 2m_i. Otherwise choose any nonzero
direction e in V and fix the effective address to a coordinate vector
meeting e in one bit. For U b=e, let lambda be the constant readout
slope on b. Take a Boolean difference along b at u=0. It gives

$$
  \lambda = Q_i(e)+P(v,e)+f_{i+1}.
$$

The crucial point is that P(v,e) is a **linear combination of the recorded
pivot translations**. The two evaluations in the proof require no copied
circuits. Set u=0 globally, and use lambda + Q_i(e) + P(v,e) as the next
affine readout. Its validity is required only on the narrowed active slice.
Keep the reset output on every F. No extra AND is needed. This establishes
the invariant for layer i+1.

The surviving case costs at least m_i+c_{i+1}, the exhausted case at least
2m_i. Every charged gate has disappeared before the next charge. At the
end fix leftover repair pins and reset, leaving a circuit for B. This
proves the theorem. The original elementary ledger identifies seven
occurrence and operand-role primes per removed binary product. XOR
substitution costs prevent inferring the same difference of ledger minima.

## Adversarial check and limits

A proposed surviving space of dimension above m_i yields two directions
with P nonzero. The four points in their translated plane have odd output
parity under f_i and even parity under an affine readout. At least one
point disagrees. A wrong claimed next readout similarly gives a two-point
test by the first difference identity. Lifting points through the stored
substitutions gives original assignments under the current invariant.
These are local discrepancies. The identities do not give a polynomial
algorithm for finding an erroneous tail assignment, nor a universal
false NO.

Unrolling gives the minimum of sum m_i and all prefix costs
sum_{i<j} m_i + 2m_j. Widths 2^(d-i) force the full sum 2^d-1, already
linear in the exposed bank size. Equal widths saturate this bound at 2m
after two layers. An elimination order can exhaust the outer bank:
compute the 2m separate products of address and bank bits for L first
and pivot on their bank operands. This is a construction, not a claim
that every minimum circuit behaves this way.

For an explicit polynomial competitor to the proposed amplification,
let masks be zero or depend only on public pins. Then H=B AND (1+z f_1).
Computing the tail once per layer costs at most
sum m_i + sum_{i<d}(2m_i+1) additional ANDs, plus two for enabling
and combining. This is also the verifier-side cost for a supplied
witness with the stated incidence masks. It does not bound the cost of
finding the witness for the full masked problem.

Attempting maximal reuse by identifying all W_i and effective addresses
within a witness gives f_1=Q for odd d and Q+LQ for even d. The map s -> Q+Ls
interchanges Q and Q+LQ since L squared equals L. The repeated computation collapses
even before existential quantification. More general overlap invalidates
the extraction whenever changing u also changes the tail. For
g=Q+L T with varying T, the extra term in the difference is
L(W+e) times (T(W+e)+T(W)). Thus one needs to preserve a hard tail
on a usable slice or charge the additional difference without a duplicate
of the remaining circuit. No nonrelativizing or nonalgebrizing result follows.

Background: [Boyar and Find](https://arxiv.org/abs/1407.6169) on vector
multiplicative complexity and [Aaronson and Wigderson](https://www.scottaaronson.com/papers/algstoc.pdf)
on barrier requirements. Run python3 research/check_translation_chain.py.
The checker tests small translated spaces, slopes, layer arithmetic and
the recurrence, not optimality of unrestricted circuits.

## Overlap refinement: the selected endpoint

For a varying tail and an effective address meeting e in one bit, the
difference actually selects the endpoint with L=1. Explicitly, at a
fixed effective address a, put b=v+(1+a^T v)e. Then

$$
  (Q+LT)(v+e)+(Q+LT)(v)=Q(e)+P(v,e)+T(b).
$$

This also handles a genuine dependence on previously eliminated pins in
the following restricted form. In each nonterminal layer replace the tail
by f_{i+1}+D_i(W_i), with D_i any known Boolean function. For the
dimension step above, first set the effective address to zero, killing
the entire tail. This still forces dim V <= m_i since U is constant.
Next choose the unit effective address meeting e. The new readout now
contains D_i(b) in addition to f_{i+1}. If D_i is affine, b and D_i(b)
are affine readouts on this slice, so subtracting the correction preserves
the entire theorem. Even dense reuse of the current bank is allowed here.

For a nonlinear D_i of known product cost p_i, explicitly computing D_i(b)
gives the rigorous variant c_d=m_d and
c_i=min(2m_i, m_i+max(0,c_{i+1}-p_i)). The added gates are charged:
the augmented circuit has at most s-j+p_i products if the input circuit
had s, with the old reset output untouched. Alternatively skip recursion
for the m_i bound. The ordinary verifier for this variant must include
the cost of D_i. The ledger count for augmented elimination cannot label
all later pivots as original products. For truly shared tail inputs the
identity only yields evaluation at the computed b. It gives no independent
control of that argument.
