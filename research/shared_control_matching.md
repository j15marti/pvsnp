# One shared control, exact cost and a four-input witness audit

**Scope.** Unconditional XOR–AND identities for decision and arbitrary valid search on a matching family. No separation or priority claim. [Consequential switches](consequential.md) use private control pins under ordinary sensitivity. Here a stronger addressing property lets one control pin serve every switch. The search solver need only succeed on YES inputs. See also [point extension](point_extension.md) and [slot parity](slot_parity.md).

## 1. The two costs

Let R(x,z) specify allowed output vectors, with x in F2^n. On a don't-care input allow all outputs. Assume for each i there is a known context z_i and an output position j_i where every allowed output equals x_i, for **all** x. Require a nonempty allowed set everywhere. Define M(R) as the fewest two-input ANDs in a circuit satisfying R, with affine gates, sharing, negation and cancellation free. Decision is a special case. For search the extension on NO inputs is arbitrary. All input coordinates are exposed and the output format is fixed.

Let A be any public n by p binary matrix of rank r. With p selector bits b and **one** control y define

$$R_A(x,z,b,y)=R(x+yAb,z).$$

Then

$$M(R_A)=M(R)+r.$$

Factor A=UV through r coordinates. Compute Vb by free XORs, multiply each coordinate by y, apply U and evaluate a single optimal base circuit. This is also a polynomial-time uniform transformation for explicitly given circuits and matrices. Dense linear operations still cost time in a machine model.

For the lower bound inject r independent selector directions by b=Jv with AJ of full column rank. During elimination maintain

$$b=JDv+h(x,z,y),$$

with D of full column rank and h independent of the remaining v, potentially nonlinear. In the first surviving product with an operand having a nonzero free selector coefficient, all earlier products are selector independent. Thus that operand equals one free bit plus an affine combination of the other free bits, nonselector inputs and earlier wires. Solve for that bit to set the operand to zero. The substitution uses earlier wires only, so there is no cycle or new AND. Delete the product at every use. The remaining coordinates retain an identity submatrix in the substitution, preserving full column rank. To avoid a notation ambiguity, h includes the J factor on every newly introduced offset.

**Stall audit.** If no product has such an operand while a free direction e remains, every output has a constant slope in that direction, independent of x,z,y. Choose a row i where AJDe is one. Take x=0 and the same addressing context z_i throughout. Run the residual substitution at v=0,e for y=0 and again for y=1. Recover original b separately each time, evaluating earlier wires as necessary. The required XOR of the two j_i outputs is zero at y=0 and one at y=1. The offset cancels within each pair even if it depends on y and z. The circuit cannot have both slopes. Comparing the four outputs with their known required values identifies a concrete error. This takes polynomial time in the explicit circuit, matrix and context descriptions by ordinary coefficient propagation and replay. If the circuit is correct no stall can occur. After r deletions set y=0. The residual solves R on all x,z, proving the lower bound. A circuit with fewer than r products must stall. A circuit with at least r products can pass this entire test and still be wrong elsewhere.

The same proof works when the address reads the complement of x_i. If the observed output is an affine function of several output bits, take that fixed affine combination at the chosen context.

## 2. A concrete matching relation with all-YES search tests

Each of the three parts A,B,C has vertices indexed by 0 through m−1 and their primed copies. For every address e=(i,j,k) include exactly one of

$$ (i,j,k)\quad\text{if }x_e=1,\qquad(i,j,k')\quad\text{if }x_e=0.$$

All other triples (those with at least one of the first two vertices primed) are controlled independently by z. Thus n is m cubed. These are complementary availability literals. This is a succinct paired mask convention with explicit polynomial expansion, distinct from a mask of independent bits. For the switched version replace x by x+yAb. Charge that operation in the exposed-input circuit.

For address e list the remaining unprimed indices in the three parts in increasing order after excluding i,j,k respectively. Zip these lists into triples (a,b,c). Supply both

$$ (a,b',c),\qquad (a',b,c')$$

for each zipped triple. They are forced since each involved primed A or B vertex has only that incident edge. The remaining vertices are i,i',j,j',k,k' in their respective parts.

* For decision add only $(i',j',k')$. Feasibility is exactly x_e.
* For search add both $(i',j',k')$ and $(i',j',k)$. Every input in this context is YES. Its unique matching uses $(i,j,k)$ exactly when x_e is one. Read that incidence bit from the output. The test cannot be evaded by selecting an alternative witness.

All unlisted z edges are absent. Hence the identity applies separately to minimum decision cost and minimum witness generation cost, with potentially different unknown base costs. The search audit supplies an explicit satisfying witness on a failing input. For a candidate algorithm that interprets any failed verification as NO, this gives a genuine false NO. Decision alone may instead err in either direction. If verification is compiled into a circuit its cost must be counted.

NP-hardness follows by setting all x to one and enabling only a given 3DM instance on the entirely primed triples in z. The unprimed part is complete and cannot mix with the primed part. A witness projects to a witness of the original instance. Membership in NP follows by checking the matching. The switched version retains this restriction at y=0. The standard [degree-three chain split](tensor_owners.md) on the full physical template preserves solutions with unique extension and projects by the original incidence coordinates. Thus the same decision and search costs hold after splitting with the same exposed inputs: for search the reverse lift of witnesses uses only affine wires, since on each chain the choice at a link is the parity of the indicators for the free position on one side of that link (exactly one free position). This does not assert the same result for independently programmable chain edges.

## 3. Reuse, restoration and a competing circuit

With A the identity, m cubed independently selected switches share one bit y. Exactly m cubed extra ANDs are necessary and sufficient even for search. All x,z coordinates survive gate elimination. The selector dimensions are consumed. This is partial restoration, not restoration of every input.

For successive edits using the **same** b and y and fixed matrices A_i, the total transformation is x plus y times the sum of the matrices applied to b. The exact increment is the rank of the sum over F2. Two identical edits cancel. Disjoint independent banks sharing y instead give the rank of the horizontal concatenation, at most n even for arbitrarily many banks. For instance L independent full banks at the same addresses cost n extra products in total, by XORing their selectors before multiplying. Recording every physical edit in a provenance log does not change this minimum final-output cost. An online task demanding all intermediate outputs is a different relation.

An efficient control is an address multiplexer on x with the same input contexts encoded by an index. Its base circuit uses a binary selection tree of linear size, and the same rank law holds. Thus the law alone does not distinguish matching from P. A polynomial-time solver for the base can evaluate every rank-r switched version with polynomial overhead. No reason has been proved that an arbitrary polynomial solver must stall. No oracle or algebraic barrier escape follows.

## 4. Reproduction

The check below exhausts the exposed base addresses for m=2 and all primed hardness masks at that size. It checks the forced search edge by deleting it and requiring infeasibility. It does not enumerate circuits. Observed output is 2048 256.

```python
from itertools import product, permutations
from functools import lru_cache

def possible(m, edges):
    rows=[[] for _ in range(2*m)]
    for a,b,c in edges: rows[a].append((b,c))
    @lru_cache(None)
    def f(a,B,C):
        if a==2*m: return True
        return any(f(a+1,B|1<<b,C|1<<c) for b,c in rows[a]
                   if not ((B>>b)&1 or (C>>c)&1))
    return f(0,0,0)

def context(m,e,mode):
    i,j,k=e
    rem=lambda h:[v for v in range(m) if v!=h]
    E={(a,m+b,c) for a,b,c in zip(rem(i),rem(j),rem(k))}
    E|={(m+a,b,m+c) for a,b,c in zip(rem(i),rem(j),rem(k))}
    E.add((m+i,m+j,m+k))
    if mode: E.add((m+i,m+j,k))
    return E
m=2
T=list(product(range(m),repeat=3))
n=0
for x in product((0,1),repeat=len(T)):
    E={(a,b,c+m*(1-v)) for (a,b,c),v in zip(T,x)}
    for e,b in zip(T,x):
        assert possible(m,E|context(m,e,0))==bool(b)
        G=E|context(m,e,1)
        assert possible(m,G)
        edge=(*e[:2],e[2]+m*(1-b))
        assert not possible(m,G-{edge})
        n+=1
    old={e for e,b in zip(T,x) if b}
    yes=any(all((i,p[i],q[i]) in old for i in range(m))
            for p in permutations(range(m)) for q in permutations(range(m)))
    assert possible(m,set(T)|{tuple(v+m for v in e) for e in old})==yes
print(n,2**len(T))
```

Background: [3DM NP-completeness, Theorem 2.2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GIMOWW20_CCC.pdf), [vector multiplicative complexity](https://arxiv.org/abs/1407.6169).
