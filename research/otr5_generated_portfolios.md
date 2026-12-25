# Universal circuits, generated portfolios and a sparse GCR-7 test

Use the corrected [local-label OTR-5](OTR-5.tex), U3821 and U3822. The earlier unguarded infix syntax is not used. These are elementary equivalences and a restricted bound, with no claim of separation or priority.

## One joint family

Use a candidate assignment w to a signed 3-CNF F. For public m-bit vectors a,b,c query the GCR-7 mixed difference of

    G(p,q) = p AND q AND (XOR_i [a_i (b_i AND c_i)])

where the notation means p AND q AND the parity of the bracketed terms. At the origin with unit directions the difference is the parity itself. More generally replace c_i inside the product by c_i XOR w_(i mod |w|). Require the result to equal one and F(w)=1, using the same w throughout. Use the witness-dependent version below, with at least one variable. This is the mixed-bit mask test, not an assertion of hardness for every GCR-7 variant.

Compile the verifier into fan-in two gates with pinned public data, free witness roles and a final output-one constraint. Convert gates to functional CNF constraints of width at most three. Pin each public bit using a signed unit clause repeated to width three. Apply U3822 with its alternating padding. For fixed F and m each varying clause changes only signs controlled by one pin, so every frame bit is constant or affine in one pin and length is fixed. The number of roles is linear in variables, clauses and m. Restrict to the explicit sparse length interval of U3822 and reject outside it.

Hardness follows by adding a variable forced to zero and using one active query term with that witness address and b_i=c_i=1. Reorder variables so the desired address is first. The test is then always one. Verification is polynomial. The corrected sparse language therefore contains an NP-hard set of frames. The following equivalences concern the whole sparse language L, with invalid encodings rejected.

## A single uniform interpreter

For length N let a proposal D be an encoded bounded-size Boolean circuit returning a putative OTR selection. Use a fixed polynomial-time interpreter I(D,x) that checks length and syntax and runs the ordinary witness verifier. Reject bad proposals. Thus every proposal is one-sided sound, even on malformed x. Call a proposal complete if I(D,x)=L(x) on every N-bit x. A list of proposals can be combined by checking each and returning the first valid selection, or a dummy if none pass. The size budget may be any fixed polynomial. A generator only sees 1^N and its random coins.

* Complete polynomial-size proposals at every length exist iff NP is contained in P/poly.
* A deterministic polynomial-time generator of complete proposals at every length exists iff P=NP.
* A randomized polynomial-time generator with inverse-polynomial probability of a complete proposal at every sufficiently large length exists iff RP=NP. In the forward construction from RP the probability can be at least 1-2^(-N).

Proof. Evaluation with verification gives each reverse direction, using polynomially many independent trials for inverse-polynomial success and hardwiring finitely many exceptions. For existence from NP in P/poly use circuits for the NP language of extendible witness prefixes. Pad the witness and prefix query to fixed lengths at N. Greedily extend by zero if feasible and by one otherwise, unrolling polynomially many queries. Standard polynomial reductions can use circuits for every output length up to a polynomial bound. The deterministic case uses the same construction uniformly.

Under RP=NP use one-sided prefix tests, amplifying each so the probability of any missed feasible prefix on one input is at most 1/2 by the union bound over the polynomial number of sequential steps with fresh coins. Verify the result. Unroll 2N independent trials with frozen coins into a single circuit returning the first verified answer. For each YES input miss probability is at most 2^(-2N). Union over all inputs gives the claimed generator success for N>=1. No efficient completeness test is assumed.

In particular the earlier target of defeating EVERY polynomial-clocked sound program's EVERY N+1 tape portfolio at some length is exactly NP outside P/poly. If NP is in P/poly, a fixed program can interpret its tape as a complete proposal, one tape suffices. Conversely a covering portfolio at every length for one program supplies polynomial advice. This argument quantifies over all sound programs, not just a designated sampler.

## A uniform obstruction with one common input per generator

RP differs from NP iff for every polynomial-time generator and every positive integer k there are infinitely many N with some YES input x such that

    Pr_D[I(D,x)=1] < N^(-k).

Indeed failure of the condition gives an inverse-polynomial pointwise algorithm, amplified with verification. Conversely RP=NP gives the high-success generator above. Equivalently it suffices to force complete-proposal probability below N^(-k) infinitely often for every generator and k. To see the quantitative bridge, combine q independent proposals. If every YES input has success at least p, the resulting circuit is complete with probability at least 1-2^N exp(-pq). Contrapositively if the combined success is at most delta<1, some single YES x has base success at most

    (N ln 2 - ln(1-delta))/q.

This depends on a common draw distribution and one fixed x. Counting the fraction of all circuit descriptions that work says nothing about an arbitrary generator's distribution.

## Testing the obstruction

Fix a formula forcing every witness bit to zero by unit clauses (repeat literals if needed), set c to ones and vary a,b. Decision on this affine slice is inner product. Any all-YES affine flat has dimension at most m: polarization makes its direction space isotropic for the nondegenerate alternating form a.b' + a'.b, so dimension is at most half of 2m. On an accepting input restrict one affine operand of each successive AND to its observed bit. The remaining output is affine, so one further restriction makes the flat all YES. Thus the composed verified acceptor needs at least m-1 AND gates whenever it accepts anything on this slice. This includes the verifier and does not lower bound the generator alone. The same constraint applies to any redesign computing a sound decision with nonempty acceptance there.

There is a uniform m-AND inner-product decider on the slice. The forced assignment and gate values yield selections in polynomial time. Even exponentially many required affine regions are compatible with a deterministic generator on this subfamily. The missing bound is against the mass of successful proposals under every efficient generator on the full family. No cumulative-memory or affine-region estimate here establishes that bound.