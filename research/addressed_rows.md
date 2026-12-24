# Choosing relevance in one static graph

[Checks and executable attack](addressed_rows.py) · [Prior preparation bound](paired_preparation.md) · [Forced witness cube](reservoir_cut.md). Scoped unconditional results, no separation or priority claim.

## One input, many possible addresses

Take a>=2 cores of r vertices each, b pairs, and h>=1 guard vertices, with r,b>=1. Each core is complete and distinct cores have no edges between them. Pairs are internally independent and complete to other pairs. The guard clique sees all pairs and just the addressed core j. Each endpoint has an r-bit row of missing edges to each core. For every core and pair, at least one endpoint row is zero. All pins are available from the start. The one-hot address is an affine copy of guard adjacency bits. Pad with isolates if desired.

At threshold k=h+r+b every qualifying witness includes the guards, all of core j and one clean endpoint per pair. This follows by counting the maximum contribution of each part, then imposing guard compatibility. To embed in ordinary GCR-7 with n=3l and k=2l, take h=2l-r-b positive and (a-1)r+b<=l. No new external input or intermediate report is imposed. Costs below refer to the promise. A full solver must also pass these tests.

## Simultaneous clean executions

Let an arbitrary candidate have T binary ANDs with free affine operations and unrestricted sharing. Run it on zero missing edges for every address and check its answers. For each pair in each core allow missing edges only on the endpoint chosen at that core's clean execution. This gives abr independent data coordinates. Every resulting graph remains YES at every address.

Let M count gates at which the two clean operand values, viewed as a point of the two-dimensional binary affine plane over all addresses, take at least three distinct points. Then

$$T+M+b\ \ge\ abr.$$

Proof. On a common linear subspace of data maintain the invariant that every earlier gate has one common linear slope in the data plus a possibly address-dependent constant. For operands A,B with slopes u,v the two clean constants are known for every address. If A is constant across clean addresses impose u=0, so the product has common slope zero or v. Handle constant B symmetrically. If the XOR of the clean constants is constant, impose u+v=0. Now the operands are identical or complementary throughout the subspace, so the product is A or zero. These cases exhaust sets of at most two points. Otherwise impose u=v=0, spending at most two equations. The argument works with affine dependence on earlier gates because the same wiring and slopes operate at every address.

Finally zero the common slopes of the b first-endpoint answer bits. If the combined rank is below abr, find a nonzero vector by elimination. Pick an address having a damaged row. The first-endpoint answers are unchanged there. Thus a damaged endpoint is still selected or the claimed output is otherwise invalid. Taking the opposite clean partners supplies an explicit witness. All operations take polynomial time in the explicit circuit and graph sizes. The rank test may succeed against a candidate above the numerical attack budget.

Consequently T>=ceil((abr-b)/2). For a=2, M=0 identically. Compute each core's first-endpoint cleanliness bits, then select the addressed result with a-1 ANDs per pair using one-hot address bits. This costs ab(r-1)+b(a-1)=abr-b. The remaining witness coordinates are affine. This proves an exact optimum b(2r-1) for two addresses. The same optimum follows for any number of addresses in the subclass M=0 since the displayed construction has M=0. For two addresses one can also use br products to select the addressed rows first and b(r-1) to test them. Equal gate totals need not entail equal live storage.

## A time cut when the address is already known

At a fixed cut let the remaining fixed circuit have t binary ANDs and free raw input rereading. Include all retained information affecting output, including committed positions or program choice. Split the interface into c bits common across all addresses for fixed data and s bits allowed to change with the address. Nonlinear summaries are arbitrary. Affine effects of raw pins may be absorbed into suffix wiring. An opened adaptive memory interface can use padded reply slots as address-dependent bits, counting any other data-dependent effects and routing as in the prior cut bound.

Stack the raw data coefficients of the two operands per suffix product and the b first-endpoint outputs into L. Its rank d<=2t+b, with no factor a because the circuit is fixed. Apply the [forced cube construction](reservoir_cut.md) to the ab row pairs. Reserve one endpoint block when it contributes r independent columns modulo previous reserved columns. Otherwise, for each endpoint choose a nonzero local combination canceled using reserved columns. XOR one such vector per unreserved pair. Every reserve pair retains its untouched partner, and each unreserved pair has a separately forced orientation. This gives m>=ab-floor(d/r) independent choices inside ker L.

For fixed address and interface the suffix outputs are constant on this kernel by induction. Across all addresses the joint interface tuple must distinguish all 2^m data choices. There are at most 2^{c+as} tuples. Hence

$$2t+b\ \ge\ r(ab-c-as).$$

The same proof works with c+as replaced by any upper bound on the log of the number of attainable joint interface tuples. If m>c+as, sampling a random cube point and checking all a addresses finds a verifiable YES failure with probability at least 1-2^{c+as-m}. This is a family of alternative static inputs. The solver runs once per input, and suffix operations are not added across hypothetical executions.

For b<r and t=0 this forces c+as>=ab. Both extremes are possible: cache all ab choices independent of address and multiplex later (allowing b(a-1) suffix gates in this case), or pass just b addressed choices and finish affinely. In fact with zero suffix ANDs, common memory alone cannot select between variable answers because address differences in affine outputs are constant. The displayed tradeoff is necessary, not in general sufficient.

## Limits

The time-cut result applies separately to every cut. Overlapping suffixes cannot be summed. Even large numbers of addresses satisfy abr=O(n²) on the graph. The explicit upper bound rules out superpolynomial cost on this promise. An unrestricted solver could determine relevance through a different computation. The missing step is a hard static family requiring repeated incompatible work without charging hypothetical separate executions. Neither oracle barrier is resolved.
