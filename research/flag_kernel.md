# A solver-specific adversary for GCR-7 vertex flags

Unconditional results for the graph 3-coloring specialization of pairwise GCR-7. The input is one adjacency bit per unordered pair of n named vertices. A flag is an n-bit membership vector S. It succeeds if for **some** proper 3-coloring, some class C satisfies

$$
|S\cap C|-|S|/3\ \ge\ \delta n.
$$

Fix rational $0<\delta\le 2/9$. A list of L flags wins if any slot succeeds. There is no requirement on uncolorable graphs. Include any explicitly wired intermediate masks and pad unused slots with empty masks. See [the compatibility reduction](compatible_flags.md). Every mask may depend on the very graph the adversary constructs.

## Results

1. For $1\le L\le n^{O(1)}$, every always successful XOR-AND circuit needs $\Omega_\delta(n^2/\log(2L))$ binary ANDs. Affine operations, cancellation, fan-out, input access and arbitrary interleaving are free. Below the bound a deterministic adversary takes time polynomial in n, L and the explicit circuit length for fixed $\delta$. One graph defeats all L outputs against **all** proper colorings. This is near-linear in dense input length.
2. More generally if on a homogeneous parity kernel of codimension t the flags have Boolean degree at most D, we get $t=\Omega_\delta(n^2/(4^D\log(2L)))$ when $4^D\log(2L)=o(n)$. The kernel must work simultaneously for the whole list. For the constructive version it must be supplied or derived. We prove the polynomial adversary claim for fixed D.
3. In a different model, depth-d unbounded-fan-in AND/OR/NOT circuits for fixed $d\ge1$, polynomial lists require size $\exp(\Omega_{\delta,d}(n^{1/(d+1)}))$. This model excludes free parity gates. See [depth proof](flag_depth.md).

No oracle barrier or general time separation is claimed. The [checks](check_flag_kernel.py) exercise the finite construction.

## 1. Reduce gates to parity constraints

Process the circuit on a restriction through the all-zero adjacency string. Maintain affine expressions for every processed wire. For each AND freeze one operand at its value at zero by imposing a single homogeneous linear equation. Multiplication by that constant is affine. Previously processed identities persist even if the operands share their entire history. Drop redundant rows. With t ANDs we have a matrix A of rank at most t such that every signal is affine on $\ker A$.

An adaptive parity algorithm also fits when tests on the all-zero transcript have rank at most t and the remaining readouts on that path are affine. Every member of the kernel follows the same transcript by induction. The algorithm may use every original bit in each affine readout. A general RAM need not have a cheap transcript of this kind.

## 2. The switching family and a moment estimate

Take m layers. Layer j contains three groups of h vertices each, indexed by $k\in\mathbb Z_3$. For independent uniform switch bits $x_2,\ldots,x_m$ define $y_1=0$ and $y_j=\sum_{i=2}^j x_i\bmod 3$. The intended color of group (j,k) is $k+y_j$. Suppose these colors are forced on this core up to one common permutation. The graph's adjacency string will be affine over the binary field in x. A flag restricted to this family has membership bits $f_{jku}(x)$ of Boolean degree at most D for $1\le u\le h$.

Put $\omega=\exp(2\pi i/3)$ and

$$
Z=(3mh)^{-1}\sum_{j,k,u} f_{jku}(x)\omega^{k+y_j}.
$$

The excess for any color divided by $3mh$ is $(2/3)\operatorname{Re}(\omega^{-c}Z)$ for the appropriate c. This tests all three classes without guessing the global permutation.

**Phase bound.** For a product F of any number of these membership bits and a phase $\chi=\omega^{\sum c_i x_i}$ with s nonzero coefficients modulo three,

$$
|\mathbb E F\chi|\le \rho_D^s,\qquad
\rho_D=\exp(-3/2^{2D+3}).
$$

Indeed $f=(1-(-1)^f)/2$. Expand the product into polynomial signs with total absolute coefficient at most one. The exponents are XORs and still have degree at most D. For $g=(-1)^P\chi$, repeated Cauchy-Schwarz bounds $|\mathbb E g|^{2^k}$ by the average cube product of order k with conjugation on odd corners and XOR steps. This follows inductively from $|\mathbb E g|^2=\mathbb E_h\mathbb E_x g(x)\overline{g(x+h)}$ and Jensen's inequality. Take $k=D+1$. The kth difference kills P. For each active coordinate, a zero among its k direction bits cancels its phase. If all are one, averaging the base bit gives the cosine of $2\pi\,2^{k-1}c_i/3$, equal to $-1/2$. Independence across coordinates gives the cube average $(1-3/2^{k+1})^s$, proving the claim. For affine flags one may use $\rho=\sqrt3/2$ directly by factoring each parity character. See the [Viola–Wigderson norm method](https://www.ccs.neu.edu/home/viola/papers/GF2%2BCC.pdf).

**Moment bound.** For integer $1\le r\le m$,

$$
\mathbb E|Z|^{2r}\le \left(\frac{4r}{m(1-\rho_D)}\right)^r .
$$

Expand r copies of Z and r conjugates. Sort the 2r layer indices, retaining the signs of the factors. There are at most $(2r)!$ orderings. Put $j_0=1$. On the gap $j_{a-1}<i\le j_a$ the phase coefficient is the suffix sum of the signs from a through 2r modulo three. Adjacent suffix sums cannot both vanish. At least r gaps are thus active, including possible zero-length gaps. Pick r active gap indices for each ordering. Sum their lengths with geometric weights, paying at most $(1-\rho_D)^{-r}$. The other r lengths sum to at most m−1, giving at most $\binom{m-1+r}{r}$ choices. Group and vertex multiplicities cancel in the normalization. Finally
$$
(2r)!\binom{m-1+r}{r}/m^{2r}\le (4r/m)^r.
$$
Dependencies of the f's on **all** switches are allowed. No independence of the outputs is used.

Set $\tau=3\delta/4$, $r=\lceil\log_2(2L)\rceil$, and
$$
m=\left\lceil 128\cdot4^D r/\tau^2\right\rceil .
$$
Since $1-\rho_D\ge3/(16\cdot4^D)$, Markov's inequality gives $\Pr[|Z|\ge\tau]\le 4^{-r}$ per slot. A union bound leaves a common switch vector with absolute core excess strictly below $\delta(3mh)/2$ for every slot and class.

## 3. Fit the entire switching family into the solver's kernel

This is where the graph depends on the actual computation. A rectangle means the set of all possible edges between two disjoint vertex groups. Its columns are the corresponding columns of A. Set
$$
\alpha=\delta/256,\quad g=3m+\lfloor\delta m/4\rfloor,\quad b=\lfloor n/g\rfloor .
$$
Make g groups of b vertices. Leave the remainder isolated. Assume
$$
t\le \alpha\delta m b^2/16.
$$
We derive a losing input. The right side is $\Omega_\delta(n^2/m)$ in the stated regime.

**Retire high-rank pairs.** Start with zero column span W. While some two remaining groups have rectangle rank at least $\alpha b^2$ modulo W, retire both groups and enlarge W by their rectangle's columns. Only use edges between the two partners in each retired pair. At most $2t/(\alpha b^2)\le\delta m/8$ groups retire. There are at least 3m left. All retired edges together lie in a disjoint union of bipartite graphs, so *any* XOR combination of them is harmless to colorability.

**Make a dense graph on any remaining pair.** A remaining rectangle has rank less than $\alpha b^2$ modulo W. Choose a column basis in the quotient. Turn on every nonbasis edge in the rectangle and select basis bits so that the column sum belongs to W. Fewer than $\alpha b^2$ edges are missing. Add a fixed subset of the retired edges with that same column sum. The resulting vector belongs to $\ker A$. This is done independently once per needed rectangle. In XORs of different such vectors only the retired edges can overlap. Thus active rectangles retain their density. This step avoids paying the full rank budget separately at every switch.

**Force the colors.** Use 3m remaining groups in m layers. Within a layer include the three dense rectangles between different groups. Inside each group mark as bad any vertex missing more than b/8 neighbors in either of the other two groups of its layer. There are fewer than $16\alpha b$ bad vertices per group. Choose $h=\lceil(1-16\alpha)b\rceil$ good vertices in each group as its core, once for all switches.

Two core vertices in one group have common core neighbors in each of the other two groups of size at least $h-b/4$. One can choose two such neighbors adjacent to each other, since a good vertex misses at most b/8 in the other group. These adjacent witnesses force the two original vertices to agree in every proper coloring. Every pair of core groups in one layer has at least one edge, so their labels are distinct.

Between successive layers j−1 and j include the dense rectangle from k to l exactly when
$$
k\ne l+x_j\pmod 3 .
$$
Each included rectangle has an edge between its cores since $h^2>\alpha b^2$. Thus each new core group sees the two wrong previous colors and is forced to take the remaining color. Induction forces precisely the labels from Section 2 up to one common permutation. Assigning those labels on the entire active groups and two different colors per retired pair gives an explicit proper coloring. Unused groups are isolated.

Each rectangle vector is fixed and is included according to a constant or one switch literal. Their XOR, including all compensating retired edges, is an affine graph map into $\ker A$. Consequently the degree hypothesis used in Section 2 holds for the actual graph-dependent outputs. There is no frozen-output or independent-menu assumption.

**Finish.** The noncore count is bounded by
$$
n-3mh\le g+\delta n/12+16\alpha n<\delta n/2
$$
for sufficiently large n since $m=o(n)$. A noncore vertex contributes at most 2/3 in absolute excess. Section 2 now balances every flag on the whole graph strictly within $\delta n$ for every coloring. Taking D=1 after the gate restriction proves the circuit bound.

All steps use linear algebra and explicit graph operations followed by at most $2^{m-1}$ switch settings. For fixed D and $\delta$ this is polynomial in L, with a large exponent. Testing the core class counts on a proposed input certifies the conclusion. One may sample switches instead, with success probability at least $1-L4^{-r}$ per draw. The argument applies to an explicitly given circuit or a known polynomial clock compiled into such a circuit. Its cost is measured in the implementation presented to the adversary.

## 4. Where the adversary stops

The adversary is solver-specific. A sufficiently strong solver can read the relationships it plants. For example, enumerate triangle seeds and repeatedly assign the remaining color to any vertex seeing two different assigned colors. On this planted family a triangle of core vertices in the first layer exists. Starting with that triangle, each first-layer group has at least $h-b/4$ forced core vertices. These force the remaining core vertices of the layer. Moving to the next layer, all but at most $2\alpha b^2/h$ core vertices per group see both required previous colors. Internal edges then force the rest of that core. Repeat. These propagations agree with a proper coloring because any coloring can be permuted to agree with the initial triangle.

The three assigned color sets from each seed form a polynomial list. For the good seed one set has size at least $3mh/3$ and is monochromatic. This already wins, for example at $\delta=1/100$. Thus the particular construction admits its own polynomial-time response beyond the proved budgets. Also any circuit becomes constant after fixing all input pins, so a count of independent parity restrictions alone cannot force superpolynomial size. A general separation would need a further argument beyond this restriction.

## 5. Adaptive reads with no free final input dependence

There is a sharper algorithmic bound if all information from the graph reaches the algorithm through parity answers, including the final readout. Any deterministic solver of this kind with arbitrary local computation and a polynomial list needs $\Omega_\delta(n^2)$ independent parity answers on the empty graph. Individual adjacency probes are a special case. This version would be invalid if fresh affine masks of the input could bypass the transcript.

For simplicity first let n=3m. The all-zero path fixes a list. Choose three equal classes balancing it to absolute excess less than $\delta n/2$, by the fixed-menu construction with both tails (the union bound is $6L\exp(-3\delta^2 n/2)$). Fixing random triple permutations one by one with conditional expectations is deterministic polynomial time for explicit lists. Restrict the zero-path parity rows to all cross-class edges. Set nonpivot edges to one and solve for pivot edges, leaving at most q missing edges, where q is the row rank. The realized graph has the original transcript by induction.

If $q\le\delta n^2/96$, at most $24q/n\le\delta n/4$ vertices miss at least n/12 cross neighbors. In each class there remain more than n/4 good vertices. Two good vertices of one class have more than n/12 common good neighbors in each other class. Pick two adjacent such neighbors to force the first pair equal. Good vertices of different classes have edges between their classes, hence the good core is forced up to permutation. Changing colors on the discarded vertices changes any one color count by at most their number. Thus every original flag still fails. Up to two leftover isolated vertices cost O(1) extra slack by running the argument on the largest multiple of three. The graph and its coloring are computed from one execution and polynomial postprocessing.
