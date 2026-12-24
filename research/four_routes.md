# Four-coordinate routing experiment for OTR-4-v2

[Reference implementation](four_routes.py). An explicit working variant, not a claim about compatibility with any other v2 codebook. Builds on [U3752](otr4.md). Here routing performs every NAND and a single-flip signature separates even fully satisfying witnesses. No time lower bound or separation.

## Model

Use m four-bit witness blocks A_i B_i C_i 0 indexed from zero. Markers always apply. Layers AB and BC require the respective registers equal. The third layer requires C_i = mux(A_s,L,R), selecting L at zero and R at one. Each source is a constant or a signed earlier B coordinate. The selector may be any A coordinate. A row thus mentions at most four coordinates including the target. References can be remote. The input is a list of rows, for example unary m terminated by zero, then per row the selector index and two sources. Use ceil(log2(m+1)) bits per index, index m for a constant source, one extra sign bit per source (the value for a constant). Reject malformed indices and trailing data.

Every pair admits precisely 2^m witnesses: give A freely and either copy it twice, copy it into B and evaluate C, or compute B=C forward. A full witness is determined by A.

## Routing carries satisfiability

For a topologically ordered NAND circuit with n>=1 inputs and one designated output o, put one initial row 0, one row per input and gate in order, and a final row t. Use:

* C_0 = 1.
* C_i = mux(A_i,0,B_0) on primary inputs.
* C_i = mux(A_j,B_0,NOT B_k) for NAND(j,k).
* C_t = mux(A_t,NOT B_o,0).

At full consistency B_0=1. Input rows are identities, gate rows evaluate NAND and the final equation has no solution when the output is zero and the unique solution A_t=0 otherwise. This is a bijection on satisfying assignments. NAND circuit satisfiability is NP-complete by the usual constant-size AND/OR/NOT translations. Verification is polynomial, proving NP-completeness for this model. The routing operation is the only nonlinear primitive. Fixing the chosen branch of every mux, including imposing its selector value, leaves just signed equalities and constants, solvable by parity propagation. This does not imply any solver needs to enumerate branches.

## Distinct effects on genuine solutions

Flip B_0 only, leave all other witness bits untouched, and take the XOR of the routing-violation vectors before and after. Its projection onto input rows equals the original n-bit assignment since precisely input rows with A_i=1 read B_0. Thus the number of distinct signatures on full solutions equals the circuit's satisfying assignment count. Deciding if a signature exists is NP-complete and counting distinct signatures on these compiled frames is #P-complete by the bijection (use the standard parsimonious Boolean formula to circuit translation). The flipped witness need not be legal. A tautology with n free inputs gives 2^n signatures but a trivial witness. This is exponential in sites with O(n) gates, not necessarily in bit length for fixed-width explicit addresses.

## An escape from branch enumeration

On compiled frames form the undirected graph of NAND operand pairs (j,k), including loops. For any supplied vertex cover of size h, enumerate just the values of those h wires. With at least one operand known per gate, every NAND reduces to a constant or a negated copy. Retain all guessed-value equations and output one. Signed equality consistency yields an assignment or refutes each branch in polynomial time. Thus search takes 2^h poly(frame length) time. Repeated operands may instead be simplified to NOT before forming the graph. An input of large cover alone gives no lower bound: disjoint NAND gates feeding a binary NAND tree have large cover and admit bottom-up possible-value sets when leaves are distinct and no subtrees are shared.

The compiler also exposes a different limit: all but the final feedback can be evaluated forward once primary inputs are known. A proof must rule out globally finding good primary assignments, not merely evaluating their consequences.
