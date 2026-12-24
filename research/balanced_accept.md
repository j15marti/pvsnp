# Balanced rectangles for GCR-7 one-sided acceptance

Scoped unconditional bound and explicit obstruction. [Checks](check_balanced_accept.py). See also [fixed host](fixed_host_reads.md). Background on balanced covers and DNNFs: [Bova, Capelli, Mengel and Slivovsky](https://florent.capelli.me/publi/kc_meets_cc.pdf). No novelty or separation claim.

Let v=3b, k=2b, N=binom(v,2), b>=2. Sample S uniformly among k-sets and present X_S with exactly its internal edges. A sound acceptor never accepts a graph without a k-clique. A rectangle is a Cartesian product of two sets of edge assignments for a partition into red and blue positions, each with at least N/3 edges. Partitions may vary by rectangle and tape.

## One rectangle

Every sound rectangle covers at most a fraction

$$\delta=(v+1)(5/9)^{v/12}$$

of the test inputs (cap at one). Indeed if it contains X_S and X_T for distinct sets, both cross mixtures must be YES. A k-clique in their union is S or T, because no edge joins their exclusive parts. If the red-S blue-T mixture contains S, every S-exclusive edge is red. Then the other mixture cannot contain S and must contain T, so every T-exclusive edge is also red. The reverse case gives blue. Thus the two inputs agree on a full side. Pairwise agreement on some side forces the entire family to have a constant side: two distinct red projections force equal blue projections, and any third differing there would have to agree with both red projections.

The constant side contains a matching of size at least v/12: greedy selection removes at most 2(v-1) edges per choice. Include vertices independently with probability 2/3. Each matching edge has prescribed internal status with probability at most 5/9, independently. Conditioning on exactly k vertices costs at most v+1 since k is a binomial mode. This proves the bound.

## Random tapes, sharing and overlap

For each tape r suppose sound rectangles cover all accepted test inputs, with count L_r. They need not account for other accepted inputs. Averaging gives

$$\min_S\Pr_r[A(X_S,r)=1]\le\delta\,{\bf E}_r L_r.$$

Thus RP coverage forces expected count at least 1/(2 delta), exponential in sqrt(N). Soundness on mixed graphs is essential. Fixed finite tapes in a one-sided algorithm have this property. No independence between gates or obligations is needed.

Here is a direct circuit application. Use binary AND/OR DAGs with negation only on literals. Smooth supports at OR by conjoining missing tautologies to the smaller-support branches as needed, and pad the root to all variables. This costs O(Ns) gates for size s and preserves decomposability if present. In a true evaluation descend through a true OR child or the larger-support AND child until the first support of size at most 2N/3. Its size is at least N/3. For each such gate g with support U define context C_g by OR over root-to-g paths of the conjunction of all AND siblings along that path. Then g AND C_g implies acceptance, and these terms cover every acceptance. Fan-out only adds paths to the same context.

Let h_g count variables in U on which C_g essentially depends. Fix those bits on the U side. The remaining context depends only on the outside, so at most 2^h_g sound rectangles cover this term. Hence the previous inequality applies with L_r replaced by the sum of 2^h_g over frontier gates. If all h_g <= h and smooth size <= s', then

$$\min_S\Pr_r[A(X_S,r)=1]\le s'2^h\delta.$$

For decomposable ANDs, all h_g vanish, even with unrestricted DAG sharing. Thus polynomial size and sublinear h in v force exponentially small success on some test. More generally at polynomial size RP coverage forces linear context overlap on some tape and gate. This counts distinct reused variables, not gates or time.

## Why the test cannot separate unrestricted RP

Compute the active vertex bits by OR of incident edges. Accept iff exactly k vertices are active and every active pair is adjacent. This polynomial circuit is globally sound and accepts every X_S. On acceptance it can output the active mask. Hence even this easy sound subfunction needs exponentially many balanced sound rectangles. No argument using only soundness and success on this test can force superpolynomial general circuit size. A next test must exploit completeness away from these inputs or prove a different cost for overlapping computation.
