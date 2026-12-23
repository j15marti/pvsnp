# Signed square repairs: exact batch height and the price of feedback

**Scope.** Unconditional results about a 3-SAT encoding, local paths, and specified stochastic processes. The exponential bound concerns finding a zero-energy state by visiting it. It does not bound SAT decision or a solver that writes a witness directly. No priority claim.

## 1. A distributed construction

Take an ordinary 3-CNF P on n declared variables, n at least 2. Let each integer coordinate range over $[-n,n]$ or just $\{-1,0,1\}$. Start at the all-zero vector. Use the following clauses, counting each once.

1. One clause $\bigvee_i(x_i^2=1)$.
2. For every unordered pair, the unit clause $x_i^2=x_j^2$.
3. Copy every clause of P, translating a positive literal to $x_i=x_i^2$ and a negative literal to $-x_i=x_i^2$.

The clause count is fluid, $1+\binom n2+|P|$. Disjunctions can be padded by repeating alternatives without changing energy. There are no auxiliary variables. E is the number of violated clauses. Every input sign clause succeeds at zero, and only the first clause fails, by one numerical unit. The translated literal residual away from zero need not be one.

**Proposition.** Solutions are in bijection with satisfying Boolean assignments. All magnitudes must coincide and some magnitude must be one. Then positive sign encodes true. Conversely every satisfying sign vector works. Thus the decision problem is NP-complete, its complement coNP-complete, and every solution changes all n coordinates by one. The compiler has polynomial cost even writing all edges. Constant powers suffice. On this image the backward solver drops the known first two groups and decodes signed literals, preserving every solution. For arbitrary encodings first validate the template, including edge completeness. This does not resolve general SAT.

## 2. Optimal paths, including arbitrary detours

Allow moves changing at most b coordinates, $1\le b\le n$. For any satisfiable P put $r=\lceil(n-b)/2\rceil$. The exact minimum peak energy from zero to a solution is

$$
H_b=\max\{1,r(n-r)\}.
$$

**Proof.** If t coordinates are nonzero, at least $t(n-t)$ pair clauses fail. For r positive, a path from support size zero to n must visit $[r,n-r]$. Jumping over it needs at least $n-2r+2>b$ changes. This argument permits backtracking, arbitrary signs and other magnitudes. The start costs one.

Fix any solution and activate coordinates directly at their solution signs. Every translated Boolean clause stays true because any unset literal is true and fully set clauses agree with the solution. At positive support t the cost is exactly $t(n-t)$. Visit sizes from 0 through r, jump to $n-r$ if different, then advance to n. The middle jump costs at most b coordinate changes. For b=n jump directly. This proves equality.

For any peak budget $1\le h<\lfloor n^2/4\rfloor$ let j be the largest integer at most $n/2$ with $j(n-j)\le h$. The exact smallest permitted batch for success is $n-2j$, by the same forbidden interval argument. This is an existence threshold. Constructing the path requires finding a solution.

More generally replace the complete graph by any connected graph G. For satisfiable P the optimal peak equals the minimum over all subset walks from empty to full with symmetric differences at most b of the maximum of 1 and the largest edge boundary encountered. Projection to nonzero support gives the lower bound. Lifting every visited subset using one fixed solution gives equality, including for nonmonotone walks. Thus the entire optimum profile on YES instances is independent of P at fixed G. This separates the geometry from the sign search.

## 3. A finite-time lower bound from the actual initial state

Use the complete graph and $b<n$. Let $\pi(x)\propto e^{-\beta E(x)}$, with $\beta\ge0$. Consider any predetermined sequence of b-local Markov kernels preserving the same $\pi$, starting at zero. The sequence may depend on the whole instance, time and an independent random tape. No stationarity of the initial state, reversibility, irreducibility or mixing assumption is required. Let T be the first visit to a solution. Put $D$ equal to the domain size and $M=\sum_{t=r}^{n-r}\binom nt(D-1)^t$.

**Theorem.** For all integer horizons L at least 1,

$$
\Pr(T\le L)\le \min\{1,L M\exp[-\beta(r(n-r)-1)]\}.
$$

**Proof.** Initially the point mass is bounded entrywise by $\pi/\pi(0)$. Nonnegative kernels preserving $\pi$ maintain this domination by induction. Every successful trajectory visits the middle band, whose M states each have energy at least $r(n-r)$. Sum the domination bound over the band and times 1 to L. The normalizer cancels. Average over independent schedules if necessary.

For b=1 and $\beta=12\ln D/n$, using $M\le D^n$, success probability at least one half requires

$$
L\ge \tfrac12 D^{2n-O(1/n)}.
$$

This holds for the full signed domain as well as the ternary domain. Taking half this horizon gives an expected-time lower bound of the same order. For sparse P the full-domain bound is exponential in order $n\log n$, with explicit bit length of order $n^2\log n$ for the complete graph. The instances need no large powers or exponentially precise inputs. Transition probabilities are mathematical parameters; the resource here is updates.

## 4. Feedback breaks the time transfer on the same input

Use a known target solution and its one-coordinate activation path. At state x on the path, choose the two-state Metropolis kernel pairing x with its successor y, fixing every other state. Its move probability from x is $\min(1,\exp[-\beta(E(y)-E(x))])$, with the reverse probability given by the same rule. Each such kernel separately satisfies detailed balance. Retry until successful and then select the next kernel. The effective state-dependent process need not preserve $\pi$. Each rise is at most n. Hence

$$
\mathbb E T\le n e^{\beta n}=nD^{12}
$$

at the displayed temperature. Exact probabilities here are algebraic and can also be sampled by comparing random binary prefixes with the root of a rational via integer powering, with polynomial expected bit cost per attempt. Specifically the probability for positive integer rise k solves $p^n=D^{-12k}$, and the chance of an undecided prefix of length j is at most $2^{-j}$. This upper bound charges updates after obtaining the target. Section 5 supplies targets in linear gate count.

**Quantitative extension.** Suppose the actual step kernel after any history is pointwise bounded on the current row by $e^{c_t}$ times the corresponding predetermined reference row, with deterministic $c_t\ge0$. Multiplying transition bounds along paths increases the finite-time bound by at most $\exp(\sum_{t=1}^L c_t)$. Therefore for success probability at least one half,

$$
\sum_{t=1}^L c_t + \ln(2LM) \ge \beta(r(n-r)-1).
$$

A zero reference probability cannot be increased under finite domination. This is a likelihood-ratio budget, not a CPU or memory lower bound. In particular it does not charge a polynomial solver for a global inference.

## 5. An adversarial circuit control for both answers

Take m independent instance bits $a_i$. Use $n=m+1$ Boolean states $t_0,\ldots,t_m$ with endpoints 0 and 1 and equations $t_i=t_{i-1}\oplus a_i$. Each equation for a fixed input bit is equality or disequality, given by two binary clauses. Repeat literals to reach width three, including endpoint units. Apply section 1. The varying bits select polarities, with topology fixed. The unique candidate is prefix parity. Existence equals parity, and on YES the solution is unique.

An unread bit reverses the answer for every input. Thus deterministic pin query complexity is m on both sides. The decision circuit uses exactly m−1 binary gates with XOR available and free output negation for the complement. Any connected binary fan-in output cone on m essential inputs needs at least m−1 gates by counting edges. The same chain makes all prefixes available to generate the witness. This is a pin circuit for this template, not a circuit verifying unknown templates. It pays linear work in m for the solution, despite the preceding stochastic lower bound.

For provenance one can index pair rows by their sorted endpoints and translated rows by source clause and ordered literal positions. An online energy evaluator maintains counts by magnitude, so pair violations equal $\binom n2-\sum_j\binom{c_j}2$. Changing one coordinate updates two counts and only incident sign clauses, plus the unit-magnitude count. Index construction and occurrence lists must be charged. No hash equality assumption is used.

## Context and limitations

Related internal controls include [repair paths and matching](repair_polarity/README.md), [stationary stochastic search](../LowerBounds/04/LB040057.md), [fixed sign parity](../latex/fixed_sign_exact22/FixedSign.tex), and [attainable vector overlap](attainable_vector_overlap.md). This calculation gives exact batch heights, deterministic initialization and a feedback counterexample in the same signed power encoding. For related cut-based dynamics see [Montanari and Saberi](https://stanford.edu/~saberi/coord-focs.pdf). For a distinct SAT reconfiguration objective see [Asymptotically Optimal Inapproximability of E-k-SAT Reconfiguration](https://arxiv.org/abs/2508.00276). No oracle separation or nonalgebrizing lower bound is claimed.

## Reproducible check

The following Python 3 code computes unrestricted minimax paths on ternary instances with alternating forced signs, then checks the Boolean recurrence. It checks 20 batch cases and 62 pin inputs. It does not establish the asymptotic results.

```python
from itertools import product, combinations
from heapq import heappush, heappop
def solve(n,b):
    start=(0,)*n
    def E(x):
        return (int(not any(x)) + sum(a*a!=c*c for a,c in combinations(x,2))
                + sum(x[i]!=(-1)**i*x[i]**2 for i in range(n)))
    q=[(1,start)]
    dist={start:1}
    while q:
        h,x=heappop(q)
        if h!=dist[x]: continue
        if E(x)==0: return h
        for j in range(1,b+1):
            for idx in combinations(range(n),j):
                for v in product(*[set((-1,0,1))-{x[i]} for i in idx]):
                    y=list(x)
                    for i,t in zip(idx,v): y[i]=t
                    y=tuple(y)
                    k=max(h,E(y))
                    if k<dist.get(y,10**9):
                        dist[y]=k
                        heappush(q,(k,y))
for n in range(2,7):
    heights=[solve(n,b) for b in range(1,n+1)]
    for b,h in enumerate(heights,1):
        r=(n-b+1)//2
        assert h==max(1,r*(n-r))
    print(n,heights)
for m in range(1,6):
    for pins in product((0,1),repeat=m):
        count=sum(t[0]==0 and t[-1]==1 and all(t[i]^pins[i]==t[i+1] for i in range(m))
                  for t in product((0,1),repeat=m+1))
        assert count==sum(pins)%2
print("62 parity controls passed")
```
