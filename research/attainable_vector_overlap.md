# Two attainable vector sets and the cost of sharing variables

**Scope.** Unconditional upper and restricted lower bounds. No separation of P and NP or originality claim. The input is explicit. A row is a nonempty set of binary vectors, one of which must be chosen. On each side sum one choice per row. Ask whether the two sets of attainable sums intersect. Negating the right side gives a signed unit-increment zero-sum problem.

## 1. The fixed dimension obstruction

Allow even signed ternary vectors and arbitrary row lengths. For fixed dimension d, the decision problem takes f(d) times a polynomial of absolute degree in input bit length N. More specifically it takes a scan with O_d(1) word operations per explicitly listed vector plus a polynomial in log(N+2) of degree allowed to depend on d. Thus even a near-linear bit implementation is possible at fixed d, with enormous constants.

**Proof.** Negate right rows. Use a canonical base-three index for the at most $3^d$ vector types. Deduplicate each row and encode its exact set T by a bit mask. Count rows of each type, with multiplicities $c_T$. Introduce nonnegative integer counts $u_{T,v}$ for $v\in T$. Impose

$$
\sum_{v\in T}u_{T,v}=c_T,\qquad \sum_{T,v}u_{T,v}v=0.
$$

A selection gives these counts. Conversely partition the original rows of each type into groups of the prescribed sizes. There are at most $3^d 2^{3^d}$ integer variables. Apply fixed-dimensional integer programming [1] to the compressed system of bit length $O_d(\log(N+2))$. For the FPT assertion use Lenstra's fixed-dimension bound with absolute polynomial degree. Alternatively absorb any computable dimension-dependent power of log N into a dimension-dependent constant times N. Counters take logarithmic bits. A bit implementation can even stream with fixed many counters and logarithmic overhead. This does not give a practical solver at d=100. It rules out an asymptotic hundredth-power lower bound in explicit input length for that family. Correlated choices across rows would require a separate argument.

## 2. A sparse NP-complete subtype without arithmetic growth

Let the d coordinates be wires in a bipartite incidence graph of local Boolean constraints. Each side partitions the coordinates into nonempty blocks. One row on a block lists at most four distinct local bit patterns, extended by zero elsewhere. Each block has at most three coordinates. This is a sparse representation with implicit zeros. Each side is a Cartesian product after permuting coordinates.

**Theorem.** Intersection is NP-complete even with only these local rows. One common point corresponds to precisely one matching selection pair.

**Proof.** Use one Boolean variable per coordinate. Make left rows for input bits (free or pinned), deterministic fan-in-two gate truth tables including their output, and a unary accepting output sink. Split fan-out by binary copy gates with patterns 000 and 111. Treat gate ports as distinct coordinates. Each right row equates the two ports of one physical wire by listing 00 and 11. Prune dead gates and unused inputs. Both sides are partitions. A common sum assigns all ports consistently and therefore is a valid accepting circuit evaluation, uniquely determined by the free input values. Conversely each accepting evaluation gives exactly that sum. This is a linear port construction from Circuit SAT, with polynomial encoding cost. Membership follows by checking row choices. Uniqueness of the selection pair follows by restriction to each block. No unique-SAT hardness assumption is used.

A direct arithmetic encoding gives port variables domain {1,2}. For each row disjoin its patterns, writing each pattern as a conjunction of at most three tests $x_i=b_i+1$. This uses general conjunctions within alternatives. No claim that every such conjunction is a single two-comparison chain. The number of alternatives is bounded, with growing dimension carrying the difficulty.

## 3. Both decision polarities on a zero-or-one intersection family

Use bounded-degree graph CNFs from Bova, Capelli, Mengel and Slivovsky [2] with $p$ vertices, no isolated vertices and DNNF size $2^{\Omega(p)}$. Write

$$
H(x)=\bigwedge_{uv\in E}(x_u\lor x_v).
$$

Make a separate input bit $y_{v,e}$ for every incidence. Define

$$
A(y)=\bigwedge_{e=uv}(y_{u,e}\lor y_{v,e}),\qquad
B(y)=\bigwedge_v[\text{all incidence bits at v agree}],\quad K=A\land B.
$$

Compile the function $F(s,y)=K(y)\oplus s$ using section 2, pinning every input independently via singleton rows. Fix all topology and truth tables. Only the pin bits vary. Each bit occurs once in the varying part of this encoding. The total number of ports d is Theta(p). **Every input has either zero or one common point.** Both sides may be exponentially large: the right side has a free bit per wire, and linearly many left gate rows each allow at least two choices. A sparse explicit template costs $O(p\log p)$ bits. The pin-only function has length Theta(p).

**Lower bound.** DNNF means negations on leaves, unrestricted OR and disjoint variable sets at the children of each AND. If K had a small DNNF, existentially forget all but one incidence per vertex. Forgetting replaces both signs of a forgotten input by true, since existential quantification distributes over OR and through AND with disjoint supports. The result is H on renamed representatives: B forces exactly the common value at each vertex. Thus K requires exponential size. Restricting s to zero for F and to one for its complement gives K in either case. Hence both decision functions on pins need $2^{\Omega(d)}$ DNNF size. This also applies to DNNFs on ordinary sparse records by fixing the template fields, using one raw bit per pin. No lower bound for every promise encoding is asserted.

**Matching escape with one shared conjunction.** A is a linear DNNF over disjoint edge blocks. B is a linear DNNF over disjoint vertex blocks, using the two constant strings per vertex. K needs only one AND joining these overlapping supports. Its complement has a linear DNNF by OR of local violations. Select the two polarities by disjoint conjunctions with s or its negation. Both F and its complement therefore have linear binary circuits in negation normal form with at most one nondecomposable AND. Zero such gates costs exponential size, one suffices. Each incidence bit is essential by flipping it from the all-ones string at a vertex of degree at least two or, for a degree-one endpoint, start with all incidences of its neighbor zero and all other bits one, then flip the endpoint bit. The selector is essential too, giving a linear lower bound by connected fan-in-two gate counting.

## 4. Adaptive conditioning and the backward test

Suppose an adaptive procedure branches on pins and at each terminal partial assignment supplies an exact DNNF on the remaining inputs. Charge all distinct terminal contexts in a decision tree, even if residual functions repeat. For either polarity, if L is the number of leaves and S the maximum residual size, then

$$
L(S+O(d))\ \geq\ 2^{\Omega(d)}.
$$

Indeed conjoin each residual with its path literals on disjoint support, discarding inconsistent paths and repeated tests. OR over paths. This compiles a DNNF computing the pin function. The same argument permits an unordered cover by sound terms with residual DNNFs. Polynomial residuals force exponentially many contexts and worst-case linear binary branching depth. This charges an explicit global compilation, not the work of following one path. For a fixed set of t pins making the circuit decomposable after simplification on all assignments, $2^t(S+O(d))$ satisfies the same bound.

**Adversarial interpretation.** Any subexponential proposed compilation misses or mislabels some pin pattern. Exhaustively comparing it with the linear circuit finds a counterexample when the size bound applies. That adversary fails against the one-overlap circuit. A single shared conjunction can involve linearly many variables. Counting just the offending gates cannot force computational amplification. Even a polynomial-time decision procedure need never output the compilation.

For the general subtype a direct dynamic solver processes rows in any chosen order. Keep the set of extendible-so-far assignments on exactly the ports seen on one side only. Join each state to matching local patterns, delete closed ports, project and merge exact duplicates. Induction on rows proves the invariant by existentially eliminating ports absent from all future rows. With maximum active width w, sorted records give $2^w\operatorname{poly}(N)$ time and space. Gate evaluation on pinned templates can bypass this table. If hashing, compare full keys on collision and retain row IDs separately for witness reconstruction. Charge key movement and backpointers. Neither width nor number of possible keys lower-bounds general time.

A uniform separation would require a lower bound against arbitrary computation on variable templates. The fixed template already refutes any universal transfer from DNNF cost to decision time. Neither relativization nor algebrization is overcome.

## Provenance

- [1] H. W. Lenstra Jr., [Integer Programming with a Fixed Number of Variables](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf), 1983.
- [2] S. Bova, F. Capelli, S. Mengel and F. Slivovsky, [A Strongly Exponential Separation of DNNFs from CNF Formulas](https://arxiv.org/abs/1411.1995), graph CNF lower bound.
- Related repository controls: [LB030037](../LowerBounds/03/LB030037.md), [LB100074](../LowerBounds/10/LB100074.md), [guarded coloring](guarded_coloring_deletions.md). Here the lower and upper bounds apply to both polarities of the same pin decision problem. This note combines known results with elementary reductions.

## Finite check

This Python 3 check compares the two expressions on all 8,328 pinned inputs for complete graphs of orders 2 through 4, and checks the existential projection. It evaluates the gates before port expansion. It does not test the asymptotic lower bound.

```python
from itertools import product, combinations


def test(n):
    edges = list(combinations(range(n), 2))
    groups = [[2*i+j for i,e in enumerate(edges) for j,u in enumerate(e) if u==v] for v in range(n)]
    projected = set()
    count = 0
    for y in product((0,1),repeat=2*len(edges)):
        a = all(y[i] or y[i+1] for i in range(0,len(y),2))
        b = all(len({y[i] for i in g})==1 for g in groups)
        if a and b:
            projected.add(tuple(y[g[0]] for g in groups))
        for s in (0,1):
            # Evaluate truth-table rows in topological order. Pin bits are singletons.
            ports = list(y)+[s]
            def gate(i,j,op):
                rows = [(x,z,int(op(x,z))) for x,z in product((0,1),repeat=2)]
                matches = [r for x,z,r in rows if (x,z)==(ports[i],ports[j])]
                assert len(matches)==1
                ports.append(matches[0])
                return len(ports)-1
            terms = [gate(i,i+1,int.__or__) for i in range(0,len(y),2)]
            terms += [gate(g[0],i,int.__eq__) for g in groups for i in g[1:]]
            out=terms[0]
            for t in terms[1:]:
                out=gate(out,t,int.__and__)
            out=gate(out,len(y),int.__xor__)
            assert ports[out]==((a and b)^s)
            count+=1
    assert projected=={x for x in product((0,1),repeat=n) if all(x[u] or x[v] for u,v in edges)}
    print(n,count,len(projected))

for n in (2,3,4):
    test(n)
```
