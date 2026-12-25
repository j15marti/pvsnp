# Arbitrary-order repair under witness-dependent selection

[Finite controls](check_otr4_pairs.py) · [Base construction and RAM contract](otr4_same_cut.md)

## Construction

Use the linked sparse OTR-4-v2 construction, h divisible by four, m=h/2, n=h/4. Keep the good public Hankel pins t, Y=T x, masked input pins and parity test. Recall why Y is uniform on even x conditional on any h/16 or fewer raw coordinate observations. Every nonzero row combination has weight strictly between h/16 and 15h/16, so it cannot be in the span of parity and the observed coordinates. The base proof supplies such pins without requiring the solver to construct them.

Add an explicitly supplied graph H on an even s <= sqrt(h) vertices, s>=2. Use free sites C for a membership vector of a clique of size at least s/2. Check all nonedges and the population count. For i from 0 to n-1 require free sites W to pass

    a_i = C_(i mod s) XOR W_(i-1),    W_(-1)=0
    D_j = Y_j XOR x_j
    W_i = D_(2i+a_i).

All data pins in these tests are masked by the activation bit b. Use the ordinary NAND compilation, with output b AND Even AND Clique AND AllTests before the final feedback gadget. Set b,C,W initially zero, evaluate the prefix and set z=1. The only violation is the final equation. H and t can be fixed across the x experiment, so the initial prefix reveals no x. With the same padding the layout has N=h polylog(h) bits and each input bit accesses at most one x coordinate. The graph check costs O(h polylog(h)). Sparsity here is removable padding.

For each valid C on even x there is exactly one W by forward substitution. Decision is exactly Even(x) AND HalfClique(H). The latter can encode ordinary clique by adding universal vertices if the required size exceeds half, or isolated vertices if below half (for target k>=2 add |2k-s| vertices of the indicated type). The lower bound below holds for every fixed YES graph including the complete graph.

## Robust window estimate

Use the base charged RAM model with L=ceil(log2(N+2)), polynomial time T and a fixed tape. A fixed observer sees a stream of indexed bit commitments, at most one per step, in arbitrary order. It can be part of the algorithm or a fixed instrument on its execution with all costs included. Count distinct indices with the first commitment per index in the stream. Require no repeats for the global error statement below, or charge a deduplication filter before the stream. No order or independence is required of the selected indices.

Consider a window simulated from an s' bit guess using at most h/32 raw probes. Fix any prefix of k distinct commitments, k<=floor(h/64). Probe both x coordinates for each pair afterwards. At each leaf of this augmented simulation, the k index pairs and guessed answers are fixed. All 2k corresponding D bits are jointly uniform conditional on the leaf. The number of indices for which BOTH alternatives disagree with the commitment is therefore Bin(k,1/4). Each such index is wrong for every legal C, even a C selected after seeing x. Conditioning on a correct state guess would invalidate uniformity. Instead count all guesses before checking validity.

For any fixed 0<rho<1/4 the probability of at most rho k forced errors on such a leaf is at most

    2^(-k d),   d = rho log2(4 rho) + (1-rho) log2(4(1-rho)/3) > 0.

This follows by applying Markov to exp(-lambda times the error count) and optimizing lambda. Union over 2^s' guesses, polynomially many window parameters and lengths, and s' up to O(h). Thus except on an inverse-polynomial fraction of even x, simultaneously for all windows with k<=floor(h/64),

    k <= (s' + O(L))/d + e/rho,

where e counts actual errors relative to any chosen legal answer. Larger descriptions are trivial. For longer windows split the commitments into at most 32 groups of floor(h/64) or fewer and apply the leaf argument separately to each group using the same simulation and extra probes only for that group. The grouping costs a constant factor on the description term only. This also handles variable numbers of commitments by union over possible counts. No union over graphs, clique labels or output permutations is used.

## Simultaneous exclusions

Suppose K distinct commitments are made with E errors relative to one legal witness. For any fixed eta<rho<1/4 assume E<=eta K. Slide windows of width w=floor(c h/L) for sufficiently small c. Include starts before time zero with blank initialization, so every commitment occurs in exactly w truncated windows. Sum the estimate, with actual snapshot length S_j for ordinary starts and zero for negative starts. Then

    (K-E/rho) w <= O_rho(CM + (T+w)L).

Consequently for K growing faster than L,

    CM + TL = Omega_eta(K h/L).

For the base checkpoint contract with P,Q < c h/L use width floor(c h/(L Q)), Q>=1. Guesses cost B+|d_j| at internal cuts and zero at blank starts. Summation gives

    Q [ T(B+L) + R ] = Omega_eta(K h/L).

Constants can depend on the observer, decoder and machine. As in the base proof these simultaneous statements hold on 1-o(1) of even x with tape probability 1-o(1) as implications. Intersect with success to obtain probability at least 1/2-o(1) for an RP-style exact search solver. For a one-sided acceptor sound on odd x the base dynamic exclusion also transfers on successful runs, since the graph is fixed YES and all raw accesses remain local. That last exclusion requires soundness separately if using approximate answers.

In particular K=n and E=0 gives the previous quadratic-over-log floor with arbitrary order and solver-chosen core. The error exponent concerns the necessary pair test only. No tightness for finding a globally consistent clique is claimed.

## Bypass

An acceptor can compute parity and invoke a graph decider without computing any W. On the complete graph subfamily this is unconditional and elementary. Even on arbitrary H a hypothetical RP graph decider suffices. A search algorithm given C can evaluate the entire supplied prefix and recurrence in polynomial time. The instrument hypothesis is substantive. An observer that recomputes responses from retained x must pay for its own work. These bounds neither force such commitments in decision nor exclude all polynomial budgets.
