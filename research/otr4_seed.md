# Nonlinear OTR-4: one NAND seed and a uniform overlapping word

[Executable checks](check_otr4_seed.py). This is the nonlinear OTR-4 selector model, distinct from [OTR-345-v4](otr4.md). Uses the [parity argument](v3_parity.md). The restriction below is explicit so that no further framing or layer assumptions are needed.

## Syntax and exact threshold

A witness bit per row equals the result of selecting the first or last four bits of a five-bit word by witness selector S and applying that opcode to bits A,B,C. For nonzero opcodes use coefficients of ABC,AB,AC,BC (permuting the last three is immaterial here), and 0000 means NAND(A,B). Use equal alternative operand addresses if the model provides two banks. Repeated addresses, forward references and fixed points are allowed. For specificity store row count in unary then the word and four fixed-width zero-based indices per row (the frozen banks can instead be duplicated). Malformed frames reject.

With no occurrence of opcode 0000 among selectable choices, the zero vector always solves the system. Now use exactly one row with word 00000 (one equation, both windows 0000), and only word 01111 elsewhere. Its operator is

    J(A,B,C;S) = AB XOR AC XOR BC XOR SABC.

Use rows H=NAND(L,L) and L=J(H,H,H;H). The latter is identically zero, forcing H=1. Every other row is of the single form

    D(a,s)=J(a,H,H;s) = H XOR aHs.

Thus at H=1 the selected overlapping opcode implements NAND(a,s). All data and selector indices a,s refer only to nonseed rows. The selector is essential on the unrestricted row inputs at H=a=1. On full solutions identities can of course simplify.

## Parsimonious compiler

Use a NAND circuit C with u>=1 inputs and g gates, output o. Give each input a pair x_i=D(b_i,b_i), b_i=D(x_i,x_i). These exactly enforce complementary bits. For each input choose either x_i or b_i by the public shift z_i. Apply two D inverters to that source to get y_i=x_i XOR z_i. Translate every NAND gate to D, retaining fan-out. Append t=D(o,o), q=D(t,q). If o=0 the last row says q=NOT q. If o=1 it forces q=1. Every accepting input w of C therefore has exactly one completion, with x=w XOR z. Rows total m=4u+g+4. Every bit of the frame is affine in z at fixed C because each varying index depends on only one shift bit. Read u from a public header or supply it as public layout metadata.

At the zero witness only H fails. Flipping H alone fixes it, leaves L correct, and makes every one of the other m-2 equations fail. In contrast, an unrestricted solver may evaluate all internal values at once after choosing x, then set q=1. At most q fails. This is an NP-complete single-error subclass by the direct NAND Circuit-SAT reduction, with a trivial zero solution when the exceptional opcode is forbidden. It proves no necessity of following the isolated flip.

## One-bit spine

For a unique circuit C with answer w, a predictor on the compiled frame and independent uniform mask a has signed bias b(C,z) against parity a dot (w XOR z), averaging over a and its own coins. For every k,c require arbitrarily large frames with one such C satisfying

    E_z max_{|P|<=floor(log2 N)} |b_P(C,z)| < N^(-c),

where N is serialized length and programs run for N^k steps. This is equivalent to RP differing from NP. The proof in the linked v3 note uses only affine shift encoding for its gate bound, and unique extensions with recoverable primary bits for the equivalence. Specifically if RP=NP amplified prefix search predicts parity with constant bias. Conversely, failure of the target gives inverse-polynomial average best bias on every sufficiently large unique C. An inverse-polynomial fraction of shifts then have an inverse-polynomially biased program. Try all fewer than 2N programs and both polarities, use Hadamard list decoding and verify every candidate. Randomized isolation and repetition give SAT in RP. See [list decoding](https://www.dsteurer.org/complexity12/notes/listdecoding-hadamard) and [isolation](https://www.cs.cornell.edu/courses/cs6810/2009sp/scribe/lecture13.pdf).

For a distribution of circuits independent of mask and shift, q binary ANDs with free affine operations give E_z |b| <= min(1,2^(q-u)). Indeed fixing one operand per product gives at most 2^q affine leaves. The sign function has Fourier l1 norm at most 2^q by the triangle inequality. The required mask frequencies w XOR z are distinct so the sum of absolute slice biases uses each joint coefficient at most once. Average over tapes. A list pays at most its cardinality. With w known, computing the masked parity on just q coordinates attains the bound for q<=u. This charges parity evaluation only.

## Exact cancellation test

For any completed solution, the isolated seed flip response from the initial state is identical across inputs. It conveys no information about w. A direct proposal with H=1, L=0, complementary rails, consistent internal values and q=1 has exactly the rejection bit of C as its final error. Thus for *any* randomized primary proposal algorithm followed by this completion, repair success equals its probability of finding an accepting assignment. The many transient violations need not incur independent random losses. No unrestricted time lower bound or barrier crossing follows.
