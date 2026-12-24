# OTR-log n: additive repair cost under mixed parity queries

Extends the [two-part construction](otr_log_repair.md). [Finite tests](check_otr_chain.py). Unconditional bounds for a restricted family. No RP separation.

## A chain of witness-dependent tables

Use k=ceil(log2 n), r=floor(log2 n) stages and 2r strips of length L=floor(n/(8r)) each, for sufficiently large n. As in the two-part construction each strip has L data bits, s+1 monotone boundary bits where s=L-k+1, and complementary copies. Total used length 4r(L+s+1)<=n. Pad with fixed zeros. Starting from zero, each complement pair requires one change. The unique boundary selects a length-k data window with endpoints one, exterior zero and arbitrary interior. Only the selected window has both endpoints one. Each strip thus encodes B=s 2^(k-2) possible labels. All legal repairs have equal weight.

Stage i uses two strips with labels (h,a) and (g,b), where h,g are single bits and a,b range over B/2 possibilities. The transition requires g=h XOR parity(j) for j the zero-based index of (a,b) in [M], M=(B/2)^2. Require the first incoming bit zero, and copy outgoing g to the next incoming h. The within-stage relation additionally requires T[i,h,j]=1. These tests use pairs of selected windows, leaving inactive pairs unrestricted. For the initial bit one may restrict the first strip's active window using another strip as a dummy. All tests on the same pair are intersected. Reserve the state bit in the interior. Masks are independent entries at permitted joint values.

Thus each word of r indices specifies one possible trajectory. Its validity is the product of r table bits. Distinct trajectories give distinct multilinear monomials, independent even modulo affine functions for r>=2. There are M^r=2^Theta(log² n) of them. Yet two suffix feasibility bits per stage suffice: start with both terminal states feasible and compute

    F[i,h] = OR_j (T[i,h,j] AND F[i+1,h XOR parity(j)]).

Trace one successful path forward. This takes O(rM) Boolean operations for feasibility. For deterministic witness generation in the free-XOR model, keep first-success indicators by prefix OR and gate them by the current state. Each physical output is an XOR of the indicators selecting that bit. Thus O(rM) AND gates suffice including all repair bits. The construction shows that superpolynomially many independent global products, actual state-dependent selection, and compulsory errors can coexist with an efficient common decoder.

## Exact deterministic parity query bound

Tie the two incoming-state masks at each stage to a single independent vector x_i of M bits. A solver now selects a one in each nonzero mask. It is promised all masks are nonzero. Even adaptive parity questions mixing all masks require exactly r(M-1) queries in the worst case. Scanning M-1 bits per mask suffices. Here is the lower bound.

Maintain an affine set of inputs consistent with the answers. Its projection on the live blocks is a homogeneous space H, and retired blocks are affine functions of the live data with a pinned one in each. Initially H is full. For a live block i define K_i as the subspace of H supported solely on i. Maintain dim K_i >= 2 after retirements. Answer the next parity by its value at live zero, costing at most one dimension of H and reducing each dim K_i by at most one.

Whenever dim K_i=1, take its nonzero vector v. Pin to one a coordinate of i where v is one. This costs exactly one dimension. Project away i. Every vector of the former projection onto the other blocks still lifts, since adding v toggles the pin without changing them. The lift is unique since the projection kernel was exactly the line spanned by v. Thus the new live space is homogeneous, the retired data are affine functions, and the other supported kernel dimensions cannot decrease. Process all such retirements before the next query.

After q queries and a retirements the live dimension is at least rM-q-a. Hence before r(M-1) queries there is a live block i. Choose independent u,v in K_i and one nonzero supported vector in every other live block. Add their latter sum to each of u,v,u+v and lift to full inputs. All three satisfy the promise and all prior answers. In block i no coordinate is one on all three. The same output cannot be valid for all three. This proves the lower bound. Only the three projected i-blocks need sum to zero.

## Shared gates, state and rereads

An XOR-AND circuit with t AND gates can be simulated by asking one parity per AND in topological order. Once one operand is known the product is affine on the current branch. Ask the n output parities at the end. Therefore t>=r(M-1)-n = Omega(n^4/log n), matching the order of the chain upper bound. This uses the tied restriction even if the solver handles the fully state-dependent family. The dense OTR input is Theta(n^4). No superlinear lower bound in input length follows.

If preparation uses t0 ANDs and retains S arbitrary resulting bits, followed by an adaptive decoder using at most q raw mask probes and otherwise unrestricted computation on retained data, then t0+S+q>=r(M-1) for deterministic exact search. Simulate preparation with t0 parity questions and learn retained bits with at most S more. If both phases form one static circuit the stronger total gate bound applies without any S loss. With arbitrary uncharged preparation S can hold a completed witness.

For randomized decoding with arbitrary S-bit retained state, use independent uniform singleton masks. Fix all coins. For each possible state, the reread tree can skip repeated probes, fixed bits and duplicated cells. Each path sees at most r ones. Padding transcript ends with zero produces at most sum_{j<=min(r,q)} binom(q,j) leaves by prefix-freeness. Each leaf output identifies at most one singleton tuple. Hence success averaged over inputs and coins is at most

    min(1, 2^S sum_{j<=min(r,q)} binom(q,j) / M^r).

For q=0 this requires S>=r log2 M - 1 for half success. For q>=r use sum <= (e q/r)^r. Full retention defeats this cut bound. The deterministic parity adversary depends on the tape, so that proof gives no analogous randomized AND bound.

Checks compare path counts and tied products in 900 small examples, and verify affine lifting and three-input contradictions in 450 adaptive trials. These test the abstract model, not the full window compiler.
