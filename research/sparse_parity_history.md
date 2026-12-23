# Finding a bad tableau gate by sparse parity checks

23 December 2026. Scoped unconditional error-witness compiler for the direct-assignment mode of U3669 on the layered U3671 tableau. The solver's admission answer and the unconditional separation remain open.

## 1. The original query and the comparison

In the [deterministic alternative U3671](../latex/Counterexamples/Counterexamples.tex), Section 9, the machine halts only after a NO on the explicit 3-CNF asking whether the offered certificate has an error. For a well-formed direct assignment, an error is a falsified tableau clause. On a hypothesized early halt, compare the proposed assignment \(p\) with \(x\), the actual deterministic bounded history in [U3698](../latex/History_U3671/History.tex). The actual timeout bit is zero on that event. If the proposed assignment also sets it to zero, the final unit itself is an error. Otherwise the final layer disagrees.

The theorem below uses actual gate layers \(0,\ldots,T\), with known input pins, and with each gate in layer \(t+1\) determined by a bounded number of bits from layer \(t\). Uniform blocking into the fixed number of machine microstages, or grouping a fixed local schedule into one cell rule, is allowed. The latter version must read the relevant internal bits at the chosen cell and step if a falsified microgate clause is required. No copies of the trained solver or new physical calls are introduced.

Address each layer in a fixed order with width \(W\), using identically zero padding as needed. Write

\[
 e_{t,i}=x_{t,i}\oplus p_{t,i},\qquad
 \partial e_{t,i}=e_{t,i}\oplus e_{t,i-1}\quad (1\le i\le W+1),
 \qquad e_{t,0}=e_{t,W+1}=0 .
\]

The second vector has two ones for each maximal interval of ones in \(e_t\). A long interval of disagreements can therefore be detected from its two endpoints.

## 2. A parity family that detects sparse vectors

Put \(b=\lceil\log_2(W+1)\rceil\) and use \(\mathbb F_{2^b}\) in a supplied irreducible-polynomial basis. Give the \(W+1\) positions distinct field labels \(\alpha_i\), obtained from the \(b\)-bit encodings of \(i-1\). For a binary vector \(u\) use

\[
 S_j(u)=\sum_i u_i\alpha_i^j,\qquad 0\le j<s.
\]

Each field coordinate of \(S_j\) is an exact binary affine probe when \(u\) is affine in the available wires. Its coefficient is computable from \((j,i)\) in polynomial bit cost in the address lengths. For \(1\le r\le s\), the columns of the first \(r\) rows at \(r\) distinct positions form a nonsingular Vandermonde matrix. Thus \(S(u)=0\) and \(u\ne0\) imply \(\mathrm{wt}(u)>s\). This is the usual parity-check argument for a Reed–Solomon matrix over the larger field. No decoding theorem is needed.

If one bit of \(S_j(u)\) is one, partition the address interval into two pieces. Observing that same coordinate of the sum on the first piece determines the other by XOR. Follow a piece with value one. At a singleton the indicated bit can be one only if \(u_i=1\). The cost is at most \(\lceil\log_2(W+1)\rceil\) further binary affine probes. For \(u=\partial e_t\), observe the two neighboring \(e\) bits after locating the boundary. At least one is a disagreement, with sentinel values already known.

## 3. Bisection with a certified alternative

**Theorem 1.** Given the proposed values and actual histories through the observation interface above, if a final gate bit disagrees then an adaptive verifier can find an initial pin failure, a falsified proposed gate, or a layer \(t\) with both

\[
\mathrm{wt}(e_t)>s\quad\text{and}\quad \mathrm{wt}(\partial e_t)>s .
\]

The last outcome comes with zero parity checks on both vectors and a specific differing coordinate. The verifier uses at most \(2sb(2+\lceil\log_2\max(1,T)\rceil)+O(\log(W+1)+1)\) binary probes when the local gate fan-in and microstage overhead are fixed. Thus if every relevant layer has either short disagreement support or few disagreement intervals, the verifier always returns a falsified initial or gate clause.

**Proof.** Define a layer to be marked when at least one of the two parity banks for \(e_t,\partial e_t\) is nonzero. If layer zero is marked, isolate a differing input, which falsifies its pin. Store its zero banks otherwise. If the final layer's banks are zero, its specified disagreeing bit already supplies the density certificate. Otherwise bisect between the unmarked initial layer and the marked final layer. This uses only opposite labels at the endpoints. No monotonicity of the labels in time is needed.

At the resulting consecutive layers \(t,t+1\), locate a differing wire \(v\) of the marked layer. Probe the actual and proposed operand bits in layer \(t\) and the proposed value of \(v\). When every operand agrees, the actual gate equations imply the proposal gives the wrong value of that gate. The observed bits then name a falsified truth-table clause of the proposal. If an operand differs, it supplies a specific nonzero coordinate at layer \(t\), where both parity banks were zero. The Vandermonde argument proves both size inequalities for that layer. In a fixed local microstage embodiment, inspecting the associated proposed internal bits identifies a falsified clause when the proposed completed cell value disagrees with the correct local rule on the proposed inputs. \(\square\)

In the proof, the last outcome is a dense discrepancy, while the other possible outcomes are clause witnesses. If the hypotheses are stated as earlier historical rows instead of as promises about an actual execution, any inconsistent local gate definition encountered in the comparison supplies an earlier failure. If the zero-syndrome alternative must be excluded, the verifier needs a prior certified statement covering that branch. Simply dropping zero-syndrome branches would be unsound. A doubling schedule in \(s\) can be used in the observation model, with total linear dependence on the final \(s\) up to the same logarithmic factors, when the original discrepancies satisfy the promise at some allowed scale.

**Fixed-sketch lower bound.** Any \(q\)-bit affine sketch that always distinguishes zero from nonzero vectors of weight at most \(s\) has
\[
 2^q\ge\sum_{i=0}^{\lfloor s/2\rfloor}\binom Wi .
\]
Two distinct vectors of weight at most \(\lfloor s/2\rfloor\) with the same sketch would have a nonzero difference of weight at most \(s\) in the linear kernel. This is a bound on these exact sketches. It places no restriction on a history proof using independent information.

## 4. Charging the observations and attaching the solver answer

**Interval representation.** The boundary bank can be evaluated directly from a list of constant intervals in time polynomial in the field dimension, \(s\) and the list length. Evaluate the \(s\) moments only at the endpoints of the one-intervals. The ordinary bank is also cheap given such a list. For a dyadic interval, the field labels form an affine subspace \(\beta+V\) in the polynomial basis. Start with the moments of the singleton \(\{\beta\}\) and adjoin one basis direction \(c\) at a time using
\[
\sum_{u\in A\cup(A+c)}u^j
 =P_j(A)+\sum_{k=0}^j\binom jk c^{j-k}P_k(A),
 \qquad P_k(A)=\sum_{u\in A}u^k .
\]
Here the two sets are disjoint and binomial coefficients are taken in the field. At most \(O(b)\) dyadic intervals cover any address interval. This accounts for the parity evaluation from supplied intervals without reading every bit. It does not generate or certify the intervals. [U3704](tape_edit_timeout.md) supplies interval histories under its own edit or sweep premises.

**Historical compilation.** Suppose the discrepancy banks and the local proposed bits have available charged affine forms on the actual completed region, or have short guarded rows giving such forms for each probe branch. Split into the transcript guards, with each transcript containing the forms on its path. If a common indexed family of earlier jobs proves the desired conclusion under each terminal guard, join the branches bottom-up. A join chooses its next form before its answer, and one child implication fails throughout a failing fiber. The join ranks are bounded by the depth of the observation tree. The guards, coefficient access, local response and terminal proofs must all be charged. This is the multi-stage version of the branch observations in [U3701](solver_link.md) and the joins in [U3700](history_jobs.md).

For an offered direct assignment, a witnessed bad clause identifies a valid branch of \(\mathrm{Bad}\) and hence of its explicit Cook query. This narrows the witness problem on the exact tableau. The admission call still outputs its actual bit. The new comparison does not prove that it accepts the Cook witness, and the gate relation of [U3711](paired_mask_order.md) applies only where the required actual or certified comparison is available. In particular:

1. For arbitrary offered circuits, a candidate's bit at each cell can be efficiently indexed without supplying its full-layer parity. For a fixed candidate one can hardwire a known moment as a constant, but an adaptive historical proof needs those moments or their certified values on every branch it uses. A bit decoder does not pay that cost.
2. The frozen printer searches more than direct assignments. The clause witness here is an error for its direct-assignment proposals. The row-based proposals need a witness to their own acceptance matrix. The method does not transfer by interpreting an arbitrary row descriptor as a proposed tableau.
3. No bound on the discrepancy profiles of the offered proposals, or on the cost of linking a Cook witness to the original admission answer, is established. A small probe count gives no speedup on a machine that must scan each dense probe in full.

The theorem replaces a black-box request for an error witness by two specific obligations involving the proposed snapshots and the actual admission gate. It uses Boolean gate definitions and elementary finite-field identities. It establishes neither a nonrelativizing nor a nonalgebrizing separation.

Finite controls checked 49,152 vector-and-threshold cases over \(\mathbb F_{16}\), all 31 dyadic intervals in the 16-element address space, and 5,000 random layered cases with a terminal disagreement. The layered checks returned 1,823 bad input pins, 2,826 bad gates and 351 certified dense discrepancies.
