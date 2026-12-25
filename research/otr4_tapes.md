# Bad tapes need not contain large affine subspaces

[Signed error floor](otr4_error_floor.md) | [Finite checks](check_otr4_tapes.py)

The proposed universal all-failure affine certificate is false. The counterexample works for the exact single-defect OTR-4-v2 search problem, including unique solutions. It makes no complexity separation assumption.

## A uniform map

For m output bits use independent uniform binary strings x,y,z of lengths L,L+m-1,m. With indices starting at zero let

    W_j = z_j + sum_{i=0}^{L-1} x_i y_{i+j}     (0 <= j < m).

All arithmetic is binary. The output is exactly uniform by z. For each nonzero output mask b, every normalized Walsh coefficient of the sign of b dot W has magnitude at most 2^-L. Indeed averaging against a tape character over y forces the coefficient vector of y to equal the y mask. That vector is the ordinary polynomial product b(X)x(X), with no truncation. Multiplication by nonzero b is injective (look at the highest term), so at most one x survives. Averaging over z can only remove terms.

## Conditioning on nonlinear events

Fix one input. Let E be any event on the tape of density alpha >= 2^-k. Assume E is recognized by a fixed affine/AND DAG with at most q binary AND gates including all tape-dependent preprocessing. Equivalently for the proof it suffices that E is a disjoint union of at most 2^q affine pieces. Indeed branching on one operand of each AND leaves affine computations and one final affine acceptance constraint. Each affine indicator has normalized Walsh l1 norm one when nonempty, by direct character summation on its direction space. Thus the indicator of E has norm at most 2^q. This includes a single affine flat at q=0 by the pieces formulation, regardless of how expensive its membership circuit is.

Expanding the event indicator in characters gives conditional bias at most 2^(k+q-L) for every nonzero output mask. Fourier inversion gives, for every output w,

    | Pr[W=w | E] / 2^-m - 1 | <= (2^m-1) 2^(k+q-L).

Take L=k+q+m+s. Every output survives, with relative error below 2^-s for s>=0. Summing gives the same multiplicative bounds for any subset of outputs. The conclusion is simultaneous over all admissible events, including events chosen after inspecting the machine and the instance. The budgets are fixed before constructing the map.

## Application and sharpness check

Guess register A=W, set B=C=A and verify, returning failure otherwise. On every uniquely repairable input success is exactly 2^-m. Yet for k=N, q=0, s=1 every affine flat of codimension <=N has success exceeding 2^(-m-1). No such flat certifies failure. Any fixed polynomial k and q can be used with polynomial overhead. The quantifier is for each budget there exists a machine. This does not beat all polynomial budgets with one machine.

Even with full knowledge of the unique solution, any density-at-least-half event certifying failure needs q >= L-m AND gates by the inequality with k=1. Conversely requiring just the first guessed bit to disagree uses L ANDs and has density half. Fixing x to zero and z_0 to the wrong bit also yields an all-failure flat of codimension L+1. These are bounds on describing subsets of errors, not on solving search.

## Arbitrary algorithms and amplification

An m-coin machine can use W instead of its original tape. Every unconditional output probability is unchanged. For any fixed input the success and failure sets in the original coin space are subsets of outputs, so both conditional probabilities satisfy the relative bound, even if exponentially small. This applies equally to a whole amplified run by using its entire random tape as the output length. An existing successful solver can also be augmented with an independent fallback guess before the transformation, ensuring some success on every promised input.

A weaker sufficient and necessary criterion for RP != NP is that every polynomial-time repair machine have a promised input and a tape event of density at least 2^-N with conditional failure at least 1/2. The forward implication uses the whole tape space and the unique repair reduction. The reverse implication follows from amplifying a hypothetical solver to below 2^(-N-1) failure. The event can even be required affine since the whole space qualifies. The map shows why finding an unusually failure-rich low-cost event cannot in general replace proving a lower bound on the unconditional failure rate.

Background on affine extraction: [Affine extractors over prime fields](https://cris.technion.ac.il/en/publications/affine-extractors-over-prime-fields/). The argument above is elementary and self-contained.