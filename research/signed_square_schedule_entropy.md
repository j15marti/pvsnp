# How much feedback crosses a signed-square barrier?

**Scope.** Unconditional bounds for a local stochastic model. We sharpen [the fixed-schedule estimate](signed_square_feedback.md) to a matching leading rate for schedule entropy, and a time versus checkpoint tradeoff. Neither bounds unrestricted decision time. No priority claim.

## Setup and result

Use the signed square encoding of a 3-CNF P on n declared bits, n at least 2. Variables range over integers from -n through n. One row requires some square to be 1. Each unordered pair has a row requiring equal squares. Translate positive and negative literals respectively to $x_i=x_i^2$ and $-x_i=x_i^2$. Energy E counts failed rows. Zero has energy 1 and solutions are precisely satisfying sign vectors. Thus the encoding is parsimonious and NP-complete. Write

$$
D=2n+1,\quad t=\lceil n/2\rceil,\quad B=\lfloor n^2/4\rfloor,\quad
\beta=12\ln D/n,\quad A=\beta(B-1).
$$

All logs are natural except bit counts. A move changes at most one coordinate. Each available Markov kernel preserves the same probability law proportional to $\exp(-\beta E)$. Start at zero. Fix the input and any independent controller seed. The controller selects kernels causally after seeing past moves. The transition draws are fresh, independent of that seed. Count attempted updates including holds. Let W be the actual sequence of chosen kernels up to horizon L, with fixed identity padding after a stop. Use a finite or countable kernel menu. All state-dependent parameters and timing that change kernels are part of W.

**Theorem.** Let p be the probability of visiting a solution by L. Set

$$
R=\binom nt2^t n(1+(n-1)D^{-3})^t,\qquad
a=[A-\ln R-\ln L]_+.
$$

If at most K schedules can occur, $p\le K e^{-a}$. The entropy in nats satisfies $H(W)\ge pa-h(p)$, where h is binary entropy in nats. These hold also conditional on an independent random seed, with entropy averaged and a common K bound. For polynomial L and success $1-o(1)$, both log support and entropy are at least $(3-o(1))n\ln n$. Conversely given one solution there are polynomial-horizon controllers achieving both $(3+o(1))n\ln n$ upper bounds. This measures schedule variability at fixed input, not information needed to discover a witness.

## 1. Sharper crossing count

Every successful path visits support size t. Each state there has at least B failed pair rows from zero versus nonzero. Among its t active magnitudes let the most frequent have multiplicity t-k. The additional unequal pairs are at least $tk/2$ since the sum of squared multiplicities is at most $(t-k)t$. Choose a most frequent magnitude in n ways and the k exceptions in at most $\binom tk(n-1)^k$ ways. Allow all signs and ignore other penalties. Since $\exp(-\beta t/2)\le D^{-3}$, summing gives

$$
\sum_{|\mathrm{supp}(x)|=t}\exp[-\beta(E(x)-1)]\le R e^{-A}.
$$

In particular $\ln R=O(n)$, saving the leading entropy cost of counting arbitrary magnitudes. For any predetermined schedule the law at each time is bounded entrywise by the Gibbs law divided by its mass at zero, by induction using invariance. Union over L times gives probability at most $e^{-a}$.

## 2. Adaptive schedules

For a fixed schedule w each path contributing to joint success and W=w has probability at most its probability under open-loop replay of w. The additional conditional kernel-selection probabilities multiply to at most one. Summation gives joint mass at most $e^{-a}$ per schedule. This proves the support bound. Conditional on success each schedule therefore has probability at most $e^{-a}/p$. Hence $H(W)\ge p H(W\mid\text{success})\ge p(a+\ln p)\ge pa-h(p)$ for positive p. Average over the independent seed using concavity of h. This argument permits feedback every step, including adaptive stopping. It cannot charge an external seed correlated with future transition draws as independent.

## 3. Matching schedule variability

Fix a solution and activate its coordinates in order. At support i the path energies are $E_0=1$ and $E_i=i(n-i)$ for i positive. At each edge select a kernel pairing just the current and next states, fixing all others. The forward probability is $p_i=\exp[-\beta(E_{i+1}-E_i)_+]$ with the reverse Metropolis probability. Detailed balance holds. Switch after a successful move. Independent geometric waits $G_i$ have means $1/p_i\le D^{12}$ and entropy at most $1+\ln(1/p_i)$, by summing the geometric series. The positive rises telescope to B-1, so the entropy of all waits is at most A+n. A horizon $L=n^2D^{12}$ loses at most $1/n$ success probability by Markov. For a support cap also stop an attempt sequence if stage i exceeds $\lceil 3\ln(n)/p_i\rceil$ trials. Geometric tails lose at most $n^{-2}$ total. The product of the caps plus one per stage bounds the number of schedules, giving log support at most $A+O(n\ln\ln(n+2))$. Both caps can be applied together. The controller uses a stage index and counters of logarithmic bit length beyond a stored target. The waiting times account for the large schedule entropy even for a trivial known target.

## 4. Time versus feedback phases

Take 1 through t phases, say s, with a predetermined kernel program per phase (possibly indexed by its start time and previous switch times). Only the timing of the at most s-1 switches carries feedback. Continue the last program after hitting, with the event defined by first visit. For L at least s there are at most $(L+1)^{s-1}$ schedules. Thus probability at least 1/2 requires

$$
s\ln(L+1)\ge A-\ln R-\ln 2.
$$

Conversely, given a target, there is a controller with at most s phases and success at least 1/2 by a horizon satisfying

$$
\ln L\le A/s+O(\ln n).
$$

**Construction.** Partition the increasing energy path up to t at levels $1+j(B-1)/s$ for j from 1 through s. Take the last index below or at each level, starting at index zero. Skip empty segments. As each step rises by at most n, the rise in any segment is at most $(B-1)/s+n$. Append the descent to the last segment. In each segment use a single fixed nearest-neighbor Metropolis kernel on that segment of the target path, holding off the path. Propose each direction with probability 1/2 and hold on out-of-segment proposals. Switch upon reaching the upper index endpoint.

For segment indices u through v put $w_i=e^{-\beta E_i}$. The expected crossing time starting at u is

$$
\sum_{i=u}^{v-1}\frac{2\sum_{j=u}^{i}w_j}{\min(w_i,w_{i+1})}.
$$

Indeed if g_i denotes the difference of expected hitting times at i and i+1, the first-step equation times $w_i$ telescopes to $\min(w_i,w_{i+1})g_i/2=\sum_{j=u}^i w_j$. Each ratio $w_j/\min(w_i,w_{i+1})$ with $j\le i$ is bounded by the exponential of beta times the maximum upward excursion of that segment, also on its descending tail. Total expectation is at most $2n^2\exp(A/s+\beta n)$. Double and round up for the median bound.

Consequently for $s=o(n)$ the optimal log horizon is $(1+o(1))A/s$. Polynomial update horizons on this family require and, given a target, permit $\Theta(n)$ phases in the sense of minimum order. In particular for a fixed power clock $L=n^{100}$ the necessary phase count is at least $(3/100-o(1))n$. With a menu of at most $n^c$ possible next programs per switch, the lower bound still forces linearly many phases for polynomial horizons by adding $cs\ln n$ to its left side. Arbitrary answers to queries at switches are not covered without charging their effect on the schedule.

## 5. A matched circuit and the cost of finding a target

Use the [prefix parity control](signed_square_feedback.md) with m=n-1 independent instance pins. Every pin can reverse the decision, but m-1 XORs optimally decide it and the same prefix values give the target on YES. Every lower bound above still applies to visiting that target. More generally every satisfiable P has the same path profile. No per-instance existential lower bound on controller size follows when the controller can hardwire one witness.

There is a uniform distinction. A polynomial bit-time randomized controller that on every YES input visits a verified solution with probability at least 1/2 within a known polynomial clock would put SAT in RP by simulation. On NO it cannot produce a valid witness. Conversely if NP=RP, amplify the one-sided decision algorithm on prefixes and fix a satisfying sign at each step with total error at most 1/8. Verify the target before using it. Run the successive pair controller for $8nD^{12}$ updates, losing at most 1/8 more. For a bounded bit clock one can simulate the rational-root probabilities by independent binary prefixes. For uphill rise k compare the prefix interval endpoints raised to n with $D^{-12k}$, aborting on ambiguity after $\lceil\log_2(8L)\rceil$ bits per attempt. The union loss is at most 1/8 and integer arithmetic is polynomial. This is a clocked simulation with abort, not an assertion of exact dyadic Gibbs transitions. Thus a randomized witness-generation route addresses RP versus NP. A deterministic decision lower bound does not follow from failure of a restricted stochastic schedule.

## Provenance and scope

Related work: [previous square proof](signed_square_feedback.md), [causal acquisition](three_spine_agents/B4_lsc_resource_transfer/2026-12-15_033553Z_adaptive_causal_stochastic_feedback.md), [stationary search](../LowerBounds/04/LB040057.md), [feedback fluctuation relations](https://arxiv.org/abs/0907.4914), [adaptive information bounds](https://arxiv.org/abs/1506.02629). The proofs above are direct. No novelty claim or oracle barrier escape. For reproducibility, identify a path by ordered variable IDs and target signs, a phase by its endpoints, and an update by phase and trial index. Hashes are optional accelerators, never a substitute for exact key equality. Counting schedules is not a lower bound on the code or storage of a generator.

## Finite checks

Run this Python 3 block. It checks seven small magnitude sums, 357 segment hitting-time recurrences on the increasing portion at a rational test temperature, and prints natural-log bounds converted to bits. The last column is A in bits, not a finite upper bound.

```python
from math import comb, exp, log, floor
from itertools import product
from fractions import Fraction as F
# Enumerate magnitude histograms by explicit tuples at the crossing.
for n in range(2,9):
    t=(n+1)//2
    D=2*n+1
    beta=12*log(D)/n
    total=0.
    for a in product(range(n), repeat=t):
        extra=sum(a[i]!=a[j] for i in range(t) for j in range(i))
        total+=exp(-beta*extra)
    assert total<=n*(1+(n-1)*D**-3)**t+1e-9
# Check exact expected crossing times against the conductance formula.
tests=0
for n in range(2,21):
    t=(n+1)//2
    e=[1]+[i*(n-i) for i in range(1,t+1)]
    for s in range(1,t+1):
        ends=[max(i for i in range(t+1) if s*(e[i]-1)<=j*(e[t]-1)) for j in range(1,s+1)]
        a=0
        for b in ends:
            if b==a: continue
            assert s*(e[b]-e[a]-n)<=e[t]-1
            # beta = ln 2 for rational test, proposal probability 1/2
            w=[F(1,2**v) for v in e[a:b+1]]
            gaps=[2*sum(w[:i+1])/w[i+1] for i in range(b-a)]
            for i,g in enumerate(gaps):
                assert w[i+1]*g/(2*w[i])-(gaps[i-1]/2 if i else 0)==1
            assert sum(gaps)<=2*(b-a)**2*2**(e[b]-e[a])
            tests+=1
            a=b
        assert a==t
print("7 shell checks,",tests,"phase checks")
for n in [10,80,100,1000]:
    D=2*n+1
    t=(n+1)//2
    B=n*n//4
    beta=12*log(D)/n
    logR=log(comb(n,t))+t*log(2)+log(n)+t*log(1+(n-1)*D**-3)
    L=n*n*D**12
    bits=(beta*(B-1)-logR-log(L))/log(2)
    print(n,round(bits,2),round(beta*(B-1)/log(2),2))
```
