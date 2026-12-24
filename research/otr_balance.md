# OTR-3 balance, entropy and short witness recovery

Unconditional construction and limitations, no RP separation. [Sampler and checks](check_otr_balance.py). Count only locally realizable cells. There are q=n-2 windows and M=binom(q,2) tables, one for each pair of starts. At distance h the shared bits split a table into 8/d square blocks of side d=2^min(h,3). Thus its effective length is 8d. Fix any planted n-bit word w. Require its selected cell in every table to be one.

## Exact conditional balance has a universal decoder

In each block give every row and column exactly d/2 ones. Adjacent windows then have two compatible continuations per row, exactly one accepted. Enumerate eight initial triples, propagate the next digit and verify all tables. This is deterministic polynomial time on every instance in the class, including worst cases. Even the row condition alone on adjacent pairs suffices. With j exceptional adjacent tables there are at most 8 times 2^j paths, so logarithmically many exceptions still give polynomial time.

The number A_d of regular blocks for d=2,4,8 is respectively 2,90,116963796250 (row recursion in the checks). Complementation halves the count when planting one cell. Sample each table independently uniformly subject to planting. The conditional entropy in bits is

$$H_s=3(n-3)+(2\log_2 90-1)(n-4)+(\log_2 116963796250-1)\binom{n-4}{2}.$$

The leading fraction of unrestricted table capacity is about 55.9 percent. Exact local balance rules out near-full raw table entropy.

Every alternative surviving adjacent tests differs at every window, since adjacent transitions are bijective. Condition on those tests. For a disjoint pair the alternative selects a different row and column. Given the planted one, among the remaining 7 by 7 positions there are 32-4-4+1=25 ones, symmetric under row and column permutations fixing the planted cell. Thus the chance of any second witness is at most

$$7(25/49)^{\binom{n-4}{2}}.$$

## Weaker balance with no deterministic continuation guarantee

Instead place exactly half ones in each entire effective table, planting one. For m=8d cells there are binom(m,m/2)/2 choices. The conditional entropy H_w is the sum of their base-two logarithms, asymptotically (log2 binom(64,32)-1)/64 of raw capacity. The same argument below works with independent fair nonplanted entries, with H=N_eff-M. In both models any other cell passes with probability at most 1/2 independently across distinct tables.

Consider just the first t windows of a candidate prefix. If s windows differ from the plant then s(2t-s-1)/2 tables select changed cells. At most binom(t,s)7^s prefixes have that pattern of changes, counting inconsistent replacements as well. Hence the probability of any surviving false prefix is at most

$$F(t)=(1+7\cdot 2^{-(t-1)/2})^t-1.$$

At t=q this proves uniqueness with high probability. More importantly, enumerate prefixes of L+2 bits with L=ceil(8 log2 n) capped at q. Check all internal relationships. When exactly one survives, append either possible next bit, retaining the unique valid extension or reporting failure on ambiguity. Verify the final word. This fixed polynomial-time algorithm fails with probability at most the sum of F(t) from L through q, which is O(log(n)/n^4) for sufficiently large n. The initial enumeration has at most 8n^8 candidates. For any fixed larger constant in place of 8 the polynomial failure exponent improves. All probabilities are over the planted input, not the solver coins on each input.

## Conditional incompressibility makes this decoder reliable

Fix w, even one with plain K(w given n) >= n. For any of the three uniform planted spaces of cardinality D write H=log2 D. Most tables have K(G given w,n) >= floor(H)-c by counting. In the weak and fair models enumerate, without a time limit, the bad tables on which the specified decoder fails. The bad fraction is at most O(log(n)/n^4). A bad table has a description by its rank in this finite computable list, with length at most H-4 log2 n+log2 log2 n+O(1) given w,n. The decoder of the rank computes the list size itself. Therefore for each fixed deficiency c and sufficiently large n, **every** conditionally incompressible table at that threshold is solved by the fixed algorithm. The same rank argument with t=q gives uniqueness. In the strict model use the bijection bound for uniqueness.

For uniform w the pair space has 2^n D elements. The same counting argument gives simultaneous high complexity of the pair, word and conditional tables with constant slack. On unique instances exhaustive search recovers the pair from G given n, so K(G given n) can reach n+H-O(1). Conversely, for any G with K(G given n) >= n+H-c the bad-pair enumeration also excludes failure at large n. These are plain unbounded description bounds. The fixed fast solver gives O(1) time-bounded conditional witness complexity for a sufficiently large polynomial clock. Random sampling gives high probability, not a computable certificate of plain incompressibility.

This excludes the proposed conjunction under these balance or constant-deficiency hypotheses. It leaves correlated and lower-entropy instances open. A polynomial-time solver for a planted distribution does not solve unrestricted OTR-3. No nonrelativizing or nonalgebrizing separation follows.
