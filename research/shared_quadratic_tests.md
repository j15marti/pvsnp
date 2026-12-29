# U3956. Shared preprocessing and one-bit quadratic tests

Use the [witness-dependent GCR-7 mixed test](otr5_generated_portfolios.md) and [U3821–3822 local-label OTR-5](OTR-5.tex). We charge binary AND gates with all affine operations over the binary field free. Arbitrary reuse and cancellations are allowed. This is a constructed subfamily, not a lower bound on every SAT reduction.

## Realization

Let n be at least two, N = n(n-1)/2. The free data are n bits x. A public mask A has one bit for every unordered pair i<j. The intended existential decision is

\[
Q_A(x)=\bigoplus_{i<j} A_{ij}x_ix_j.
\]

Pin the witness w to x by unit clauses. In the GCR-7 mixed difference of pq times the parity of a_k b_k(c_k+w_{k\bmod n}), assign a slot for each pair with witness index j, a=A_ij, b=x_i and c=0. Use n slots per i, with unused terms zero. Thus the mixed difference must equal one on the unique pinned witness. Equivalently put a=x_i,b=1 for a fixed active pair and zero for inactive pairs. Encode gates by functional clauses and pin data by signed unit clauses repeated to width three. With a fixed layout, U3822 places signs in the clause labels, so the frame bits are constants or affine copies of individual pins. The lower bounds therefore transfer by affine substitution. The free data here are x and, only in the joint version, A. The quadratic number of mask pins and encoding overhead count toward physical length. The witness is deliberately easy, isolating the one-bit requirement.

## Any retained library, arbitrary redesigned continuations

Allow q arbitrary previously computed Boolean functions of x, chosen with knowledge of the entire family. Put h=n+q+1. For any t at least zero, the fraction of masks computable with at most t additional AND gates is at most

\[
\min(1,2^{B-N}),\qquad B=(2t+1)h+t^2.
\]

Indeed pad to t gates. At gate j starting with zero, the two operands have at most 2(h+j) coefficient bits in total. The final affine output has h+t bits. Summation gives B. Distinct masks give distinct functions by evaluation at weight-two inputs. This counts all possible continuations, including ones that ignore the library. If a prefix uses q AND gates retain all gate outputs for free. The proof even allows the q functions to be supplied without construction cost. The mask chooses a whole continuation, not a different circuit for each x.

For q=O(n), almost every mask costs Omega(n) extra gates, matching the order of the row grouping upper bound below. With t=0, covering all masks requires q at least N by independence modulo affine functions. Storing the N pair products attains equality.

## Repeated obligations without new data bits

Start empty and answer r successive masks on the same symbolic x, retaining every gate. Each answer must be correct for all x. For 4 <= n and 1 <= r <= N there is an adaptive sequence forcing at least

\[
\sqrt{rN}/32
\]

ANDs. To see this, write H=sqrt(rN)/32. While q<H choose a mask whose cost exceeds floor(H/r) whenever B<N for that budget. For n at least 8, n+1 <= N/3 and n+1 <= 2 sqrt(N). With t <= sqrt(N/r)/32 we have
\[
B \le N/3 + N/32 + 4N/32 + 3N/1024 < N .
\]
For 4 through 7, H<1 and one nonzero mask suffices. After r rounds the accumulated cost exceeds H unless already reached. Repeated masks with an available answer cannot be chosen as hard. This is a statement about retained symbolic computations, not an execution on one fixed x.

Even offline, some fixed r-tuple requires order sqrt(rN) gates for 1 <= r <= N/4. Count complete circuits with s gates and r affine outputs. Their description length is at most
\[
2s(n+1)+s(s-1)+r(n+1+s).
\]
For n at least 8 and s <= sqrt(rN)/32 this is strictly below rN by the same estimates. There are 2^(rN) distinct tuples. This argument requires all r answers and gives no explicit hard tuple.

## One circuit seeing the entire mask

For the single output Q(A,x) with both A and x supplied, any circuit needs at least N ANDs. Maintain a parametrization of A by remaining independent mask variables plus functions of x. Visit gates in order. Whenever an operand depends on a remaining mask variable, set the operand to zero by solving for that variable. This is possible because prior surviving products depend only on x, so the operand is affine in remaining mask variables with constant coefficients. Each elimination kills the gate and costs one mask dimension. Otherwise retain the gate as a function of x. If fewer than N gates were used, variation along a remaining mask coordinate would give a constant output difference. Its actual difference is Q_D(x) for a fixed nonzero mask direction D, which is nonconstant. Contradiction. This argument imposes no preprocessing order.

Conversely compute
\[
\bigoplus_{i=1}^{n-1} x_i \left(\bigoplus_{j>i} A_{ij}x_j\right)
\]
with at most N+n-1 ANDs, or n-1 for a fixed mask. The N pair products suffice for every fixed mask with a free affine readout. Even requiring all fixed masks creates no further nonlinear cost once these are retained. A variable mask is a different interface.

## Scope

The counting theorem forces extra work before saturation. The joint bound charges a full redesign but scales only linearly with the number of independent mask pins. Neither result proves superpolynomial growth, establishes hardness for implicitly generated masks, or requires a solver to expose all intermediate answers. No P versus NP separation follows.
