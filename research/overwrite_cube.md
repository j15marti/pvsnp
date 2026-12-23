# Witness-selected overwrites and the eight-point certificate

23 December 2026 · U3706 · **Scoped unconditional results. P versus NP remains open.**

## 1. Task and cost

Use the signed chain from [U3705, Sections 1–2](overwrite_gcr_xor.md) with a different terminal anchor. U3705 studies an evolving two-row trace. Here the witness chooses a register position and we charge the cost of a single answer with a free quadratic readout.

Let $F$ describe a nonempty witness relation whose witnesses all agree on a bit $b=B(F)$. For independent $n$-bit registers $x,y$ with $n\ge2$ and bit $a$, flip position $1+b$ (one-based) and require

$$H=b+a(x+e_{1+b})^\top y.$$

Bit arithmetic is over $\mathbb F_2$. A verifier checks a witness, derives the flip and checks the answer. The two possible orientations differ on half the active inputs. There is no need for the solver to execute the update or erase anything.

For the GCR-SAT-v4 selected-clause version, anchor $t_r=H$ and select $t_{i-1}+t_i=z_i$ for $1\le i\le r$. With $K$ valid background extensions before adding the free chain bits, each retained proper subset $J$ has $K2^{r-|J|-1}$ extensions per target value. Indeed a missing edge frees the component containing $t_0$, and each component besides the anchored one has two orientations. The full signed count is $K(-1)^{H+\sum_i z_i}$. This requires independent chain bits and unique extension of deterministic auxiliaries per background witness. The counts concern selected edges only. The circuit results use direct fields or affine pins with affine recovery. They do not claim multiplicities for an arbitrary integer compiler. Fix the chain signs in the proofs or XOR their known parity into the output.

Write $C_d$ for the minimum number of paid binary products of affine forms in inputs and earlier products, with a free final Boolean polynomial of degree at most $d$ in those wires. Affine operations, depth, retention and fan-out are unrestricted. Each product is counted once. Costs refer to the promise at a fixed capacity. Put $C_1$ for ordinary multiplicative complexity.

## 2. Exact error curve

**Theorem 1.** Fix any promised descriptor, allowing its bit to be hardwired. For uniform independent $x,y,a$ the minimum error of a predictor with at most $s$ paid products and a quadratic readout, $0\le s\le n$, is

$$\varepsilon_s=(1-2^{-(n-s)})/4.$$

**Elimination.** Keep $a$ live. Pick the earliest product with a remaining free data coordinate in either operand. Write that operand as $v_i+L$ and substitute $v_i=L+e$ everywhere, for each child $e=0,1$. The product becomes zero or its other operand. Earlier products are independent of all remaining free data. Thus substitution is acyclic, keeps the readout quadratic and removes one product. Retain expressions for the original data for lifting. Both children partition the parent for each fixed control value.

After $j$ steps the restored data are $Mv+c(a)$, with $M$ of rank $2n-j$ common to both settings. Each step solves for one coordinate and preserves all other free coordinates. Offsets depend only on the fixed descriptor and control, so are affine in the single bit $a$. At a leaf no product uses free data. The predictor is quadratic in $(v,a)$ since each remaining paid wire depends only on $a$. Each leaf has equally many points for both controls, uniform in $v$.

**Rank and error.** The polar form of $Q=x^\top y$ is $\beta((x,y),(x',y'))=x^\top y'+x'^\top y$. It is nondegenerate. On $V=\mathrm{im}(M)$ its radical lies in $V^\perp$, of dimension $j$, so its restricted rank is at least $2n-2j$. The target difference across controls has this polar form in the free coordinates. Translation and the selected flip change only lower-degree terms. The predictor difference across controls is affine.

For a quadratic $q$ of polar rank $2k$, the squared bias of its sign is the average over shifts $h$ of the mean sign of $q(v)+q(v+h)$. Outside the radical the inner mean vanishes by affine balance. Hence absolute bias is at most $2^{-k}$, also after adding any affine function. The two differences therefore disagree on at least $(1-2^{-(n-s)})/2$ of free assignments. Each disagreement forces at least one error among the two controls. Averaging over leaves proves the bound.

**Attainment.** With $x'=x+e_{1+b}$, pay for $ax'_i$ for $i\le s$ and return $b+\sum_{i\le s}(ax'_i)y_i$. On the active half the omitted inner product has bias $2^{-(n-s)}$ by averaging over its second argument. This achieves equality. Hardwiring the bit only proves attainment on the fixed slice.

## 3. Constructive extraction and SAT residual

**Theorem 2.** If the descriptor family contains an efficiently supplied instance with known forced bit, a polynomial-time transformation of the explicit gate list produces either a concrete promised error or a residual predictor for $B$ with at least $n$ fewer paid products whose errors lift. In particular,

$$C_2(B)+n\le C_2(H)\le C_1(B)+n.$$

Keep $F,a$ symbolic during elimination and follow one branch, for example always $e=0$. Offsets now use retained descriptor-dependent wires. If elimination stalls before $n$ removals, specialize to the known descriptor. The restricted polar rank is at least two. Find two free directions $u,w$ with $\beta(Mu,Mw)=1$ by scanning basis pairs. Take $v=\lambda u+\mu w$ and both controls. These eight restored inputs are distinct by injectivity and the control bit. The predictor has zero XOR on this three-cube. The target has coefficient one on $a\lambda\mu$, hence XOR one. Equivalently their products of signs are respectively $+1$ and $-1$. Evaluate the eight targets to locate a wrong prediction. These are eight inputs to one predictor, not eight input wires.

Otherwise set $a=0$ and remaining free data to zero. The target is $B(F)$ regardless of restored data. Reversing the substitutions lifts any failure. The procedure stores affine coefficient vectors and replaces all uses together, so its cost is polynomial in the explicit list size. It does not decide correctness of the residual. For the upper bound compute $B$ with an affine readout, use it to form the two shifted coordinates affinely, then pay for $n$ products $ax'_i$. A free quadratic answer for $B$ need not be an affine operand. No equality of the two base costs is presumed.

**Repairs.** Count all repairs in the current budget $s<n$. On a fixed descriptor, any list of fewer than $2^{2n-1}(1-2^{-(n-s)})$ excluded input triples misses some error. For constructive avoidance of $q$ triples, fix $d=\lceil\log_2(q+1)\rceil$ coordinates of $x$ to an absent pattern when $d<n-s$. Fix the matching $y$ coordinates to zero. The remaining inner product has $n-d>s$ pairs, so the same cube procedure applies. This smaller constructive range differs from the counting guarantee.

## 4. Why eight and 7/8 also occur in exact-width 3-SAT

A clause on three distinct variables is false on one of eight local assignments. Its falsity indicator is the product of the three complemented literal values. After choosing the three axes, this polynomial has cubic coefficient one, just like the restricted target above. In particular $a\lambda\mu$ is the falsity indicator of $\neg a\lor\neg\lambda\lor\neg\mu$. Adding a quadratic changes the error pattern but preserves odd parity. A closest quadratic misses one vertex, and every quadratic misses at least one. Thus the cube gives agreement at most $7/8$.

For exact-width 3-CNF, each clause excludes $1/8$ of the full cube. A union bound requires at least eight clauses for unsatisfiability. All eight sign patterns on a common triple attain the bound. A uniform assignment satisfies $7/8$ of clauses in expectation, so some assignment satisfies at least that fraction. The directions of the inequalities differ. The clause result uses covering and averaging, the predictor result uses parity. Short clauses or repeated variables invalidate the general eight-clause minimum. Neither argument proves a time lower bound for unrestricted SAT.

## 5. Scope and checks

[Standard-library check](check_overwrite_cube.py) exhausts the attaining circuits through seven pairs and the local cubic and clause identities. The universal statements follow from the proofs. The threshold is linear in the register length. Retention is free, the flip can be folded into an affine shift on a fixed descriptor, and independent charges on repeated use of the same registers have not been established.
