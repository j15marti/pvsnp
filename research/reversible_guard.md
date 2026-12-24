# GCR-7 half-clique: simultaneous masking under reversible graph edits

24 December 2026. Unconditional results for the exposed Boolean template. General circuit lower bounds remain open.

## A hard domain and a compact group of edits

Take n=4l, k=2l, and fix the first 3l vertices active. Allow every edge among them. Write N=binom(3l,2) for the number of graph pins. The decision H is whether they contain a k-clique. This is the active GCR-7 half-clique template with constant activation pins. A witness chooses the vertices and checks their pairs. It can be expressed with Boolean menus and constant-size edge tests. Count the exposed graph pins here, not the expanded verifier syntax.

This language is NP-complete. First reduce CLIQUE with threshold t on s vertices to half-clique: for 2t<s add s-2t universal vertices forming a clique, and for 2t>s add 2t-s isolated vertices (handle trivial thresholds separately). From half-clique on 2l vertices add l universal vertices forming a clique and l inactive vertices. A clique of size 2l in the active graph must use at least l original vertices, and an original l-clique extends.

Fix any k-set B of active vertices. Its m=binom(k,2) edge pins are x, the rest y. For a mask a on those m pins put H_a(x,y)=H(x XOR a,y). For any polynomial-time specified sequence of such masks, each translated language is NP-complete by the same involution. This includes the baseline. There is one succinct indexed family, not an exponentially long list. For arbitrary nonuniform masks the circuit correspondence remains valid. No uniform hardness claim uses inaccessible advice.

## Exact rank on one common slice

For y=0, H_a is the indicator of x=1 XOR a, with 1 the all-ones vector. For any baseline b the functions H_a XOR H_b for a distinct from b restrict to the vectors e_(1 XOR a)+e_(1 XOR b). These are independent by reading the coordinate 1 XOR a. Hence their rank, even on the full domain, is exactly 2^m-1. This works simultaneously for every baseline b and the same slice.

## One wrapper covers every vertex block

Given any exact circuit C, compute the set of nonisolated active vertices by incident-edge ORs. Let g indicate that its size is at most k. On g=1 the answer is yes exactly if there are k nonisolated vertices and they form a clique, since k>=2. Feed (1 XOR g) times each edge to C and select the direct answer when g=1. Pair tests, masking and summing the indicator bits by binary counters cost O(N) gates. Use fan-in two AND/XOR, NOT and constants. This adds O(N) to the canonical ledger with shared wires and charged operand slots.

On every slice supported inside any k-set, all original wires are constant. This holds simultaneously for every B and every internal translation b. The additional features number O(N)=O(m). Count any baseline output as retained. Recovery here is from one baseline evaluation on variable inputs, with correctness required on the full domain. Any such recovery also works on the slice. Extra evaluations on changed inputs are charged. The same argument works for an additional fixed translation of outside pins by moving the slice accordingly.

## Linear recovery obstruction, even at constant-factor optimal size

For each B,b, the number of individual corrections recoverable from that baseline with t further binary ANDs and free affine operations is at most
$$
 \sum_{j=0}^{t+1}\binom{M}{j},\qquad M\le c m
$$
for an absolute c large enough, including inputs. This follows from independence and the [degree and span argument](adaptive_products.md). Substituting arbitrary features for formal variables preserves the dimension upper bound. For t=floor(delta m) with sufficiently small fixed positive delta, the binomial bound gives at most 2^(m/2) for large m: choose delta with delta log2(ec/delta)<1/2. Almost every correction therefore requires Omega(m) additional ANDs. For any t=o(m) at most 2^o(m) are recoverable. These are separate mask-specific recovery circuits even with free mask specialization. The bound does not cover pooling unrestricted traces across all translations.

For comparison, on the slice each correction costs O(m) additional gates by testing equality. No such full-domain recovery upper bound is claimed.

Every exact solver needs at least m-1 ANDs by restriction to y=0, where the target is the product of m bits. Thus wrapping an exact minimum circuit gives constant-factor optimal size in either AND cost or canonical ledger cost, separately minimizing the respective metric. If the minimum divided by N tends to infinity the ratio tends to one. This does not preserve exact minimality.

## What survives for exact minima

In the AND metric take a minimum circuit with s products. On any promise domain its AND outputs are independent modulo affine inputs: otherwise replace the latest dependent product everywhere by its affine expression in earlier products and inputs. This removes a product. For any partition of the domain into r regions, write d_i for the rank of the restricted AND outputs modulo restricted affine inputs. Then
$$
 s\le \sum_i d_i+(r-1)(N+1).
$$
Indeed the global span including affine functions injects into the direct sum of its restrictions. Each restricted affine span has dimension at most the global affine dimension, which is at most N+1. In particular some region retains at least (s-(r-1)(N+1))/r independent nonlinear features. This does not imply that the features span the required corrections. The statement concerns AND minima, since replacing a gate by a long XOR can increase ledger cost.

## Scope

Reversible edits preserving NP-completeness do not force cheap extraction. Exponential rank can be witnessed on an easy slice even when each whole translated language is hard. The wrapper only conceals the core on the stated slices. It does not hide every computation on the hard complement, or settle the exact-minimum recovery question. No barrier crossing follows. See the [earlier activation guard](half_clique_guard.md).
