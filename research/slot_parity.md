# Matching survives adaptive parity probes and shared AND elimination

**Scope.** Unconditional residual-function and tree bounds. A single shared circuit can reuse a whole residual on all the exhibited branches. No P versus NP separation or priority claim. This combines [slot matching](slot_matching.md) with the stifling method of [Chattopadhyay, Mande, Sanyal and Sherif](https://arxiv.org/abs/2211.17214) and compares the additive elimination in [repair_split](repair_split.md). The distinction here is retaining an exact smaller copy of the same NP-complete mask family on the selected branches.

## Family and cost

In $W_k$ each of 2k ordered slots enables any subset of marker, zero and one. A witness chooses at most one enabled symbol per slot, in order, using at least k symbols. Its word is markers followed by a binary availability tensor of positive power-of-two side admitting a perfect 3D matching. In $H_k$ replace each enable bit by majority on three private raw bits. This uses 18k independent bits. Copying each old bit three times transfers NP-hardness and verification stays polynomial. Its complement is coNP-complete. The earlier maximum-degree-three template compiler works by checking majority inside the verifier. More explicitly guess one Boolean proxy per raw bit, gate its true orientation by that availability edge, and compute majority and the request implications on proxies. The existential proxies may understate the input, which preserves the answer by monotonicity. There is one controlled edge per raw bit and still $O(k\log^2(2k))$ template edges.

Write M(k) for minimum number of binary AND gates in a shared DAG for H with arbitrary affine operations over GF(2) free. This cost is invariant under complement. Each binary Boolean gate can be implemented with at most one AND and affine operations by its two-variable polynomial, so lower bounds also apply to ordinary binary gate count. We do not charge the affine substitutions as free in a time model.

## A two-sided pivot

Keep already consumed slots disabled and all raw bits of every untouched slot free. Maintain an injective affine map from the free bits to the original input. For any affine probe after substitution, follow the forced branch if constant. Otherwise choose the first active coordinate in its support. In that slot set every other raw bit to zero. For either requested answer b, set the chosen coordinate to b XOR the constant XOR the remaining outside-slot terms. This consumes exactly one slot. Its three majorities vanish regardless of the pivot value. Untouched slots remain free. Compose substitutions, evaluating pivots in reverse order. The two images are disjoint because the queried value differs. The record consists of the pivot index, branch bit and remaining coefficient vector per step, at most O(kq) bits for q steps. Dense linear substitution takes polynomial time in the explicit maps and circuit. This argument is a slot-level application of stifling, not a new general parity lifting theorem.

After q consumed slots, $q<k$, force the first q surviving slots to marker only using constants and leave the rest free. The result is exactly $H_{k-q}$ since prepending q markers or removing at most q used markers changes the length threshold appropriately. Each resulting affine image has dimension $18(k-q)$. At q=k, k intact slots still suffice for an arbitrary matching tensor as in the earlier paper. In particular the function is nonconstant there.

## Two different consequences

1. In an adaptive affine decision tree, prune forced probes and retain both children at every effective split. If the solver stops with a circuit, it may stop at any depth. Every stop at effective depth $d<k$ needs at least $M(k-d)$ ANDs in the leaf after arbitrary affine preprocessing. If every effective path continues through q splits, $q<k$, there are $2^q$ disjoint affine copies of $H_{k-q}$ at the frontier. Charging separate continuation circuits at each such frontier node costs at least $2^q M(k-q)$ ANDs in total. A pure exact parity decision tree has at least $2^{k+1}$ leaves by nonconstancy through k splits. A merged program has no such node-count conclusion.

2. In a single circuit, remove constant-operand products by affine substitution throughout their fanout. Pick the first remaining AND in topological order. Its inputs are nonconstant affine forms. Apply the two-sided pivot to one operand. At zero the AND vanishes and at one it becomes its other operand. On both branches at least one original AND is removed at all uses. Repeat independently. For each $0\le q<k$ this constructs $2^q$ disjoint affine copies, each computed by a specialization with at least q distinct original gates removed on its path. Thus

$$ M(k)\ \ge\ q+M(k-q). $$

To justify that the process can continue, with at least k intact slots fix k−1 to marker only, one to permit just data-one through its majority, and all others empty. Acceptance equals that majority, which is nonaffine. This also gives $M(k)\ge k+1$ by continuing k steps. This last absolute bound is weak. For example fixing k slots to k−1 markers then a one, with each symbol gated by a majority and all else disabled, gives degree 2k by disjointness and hence the familiar degree bound 2k−1. The point of the elimination is preserving the entire smaller function. The branch count does **not** multiply the shared gate count.

## A circuit realizing maximal reuse on the exhibited branches

This obstruction applies even to H itself. Inspect the first raw marker bit in each of the first q slots in order. On the pivot images the other eight raw bits of each inspected slot are zero. Force the next q slots to marker only and keep the last $2(k-q)$ slots free. The resulting $2^q$ disjoint affine copies all use the identical suffix coordinates.

Build a globally correct circuit. Test a guard G that the other eight bits per inspected slot are zero and the next q slots have the chosen marker-only constants. Leave the q pivot bits untested. Compute an arbitrary exact fallback $D_k$ for H and a single minimum circuit B for the smaller H on the suffix. Output

$$D_k\ \oplus\ G\cdot(D_k\oplus B).$$

G needs at most 17q binary ANDs with free negation (use constant one for q=0). The output mux needs one more. For every input with G true the first q slots are disabled, so the formula is correct. The same B serves every branch. This does not bound the fallback cost, or show that a minimum circuit has this layout. It disproves charging a separate B merely from disjointness of the affine copies. Even the first q eliminated products can be made explicit by computing each inspected marker majority first as $uv\oplus (u\oplus v)w$ in a direct fallback using those decoders, with u the pivot. Put the q products uv first in topological order. After each pivot those products disappear and the untouched ones remain. This is an example of a circuit, not a lower bound for optimal designs.

For a low-cost control replace the word test by threshold k on nonempty slots. Use the same majority decoders. The prior linear carry-save counter still works. Both D and B and the guard together now use O(k) gates, while the same pivot process and residual packing apply. At half scale exponential branch count is compatible with linear shared work. The matching predicate must supply any extra hardness.

## Limits

A query's coefficient vector may span every free bit, so this extends raw inspection to dense parities. The resulting substitutions need not be monotone. The monotone leaf theorem for raw inspections therefore cannot simply be imported. The frontier inequality counts disjointly billed continuations. No lower bound on the number of distinct specializations implementable by one shared subgraph is proved. Under an assumed polynomial algorithm the additive recurrence and the fallback construction are both consistent. The residual argument is independent of the payload language except where nonlinearity or NP-hardness is used. There is no demonstrated relativization or algebrization barrier escape.

## Reproducible local check

Python 3 below exhausts ordered pairs of affine forms on two three-bit majority blocks (128 choices per form, including constants), both children at nonconstant probes, and every remaining assignment. It checks the pivot equations and disabled outputs on 60,988 terminal branch records. It tests the local substitution with one majority per block, not the whole compiler or general theorem. For nine-bit slots all additional coordinates in a consumed slot are fixed to zero.

```python
from itertools import product

# A linear form is a bit mask, with bit 0 the constant.
def val(a,x):
    return ((a & (2*x+1)).bit_count() & 1)

def sub(a,block,pivot,rhs):
    rest=a & ~block
    return rest ^ (rhs if a & pivot else 0)

def visit(n,forms,used,rows,answers):
    if not forms:
        for x in range(1<<(3*n)):
            if any((x>>(3*i))&7 for i in used):
                continue
            y=x
            for pivot,rhs in reversed(rows):
                if val(rhs,y): y |= pivot>>1
            assert all(((y>>(3*i))&7).bit_count()<=1 for i in used)
            assert all(val(a,y)==b for a,b in answers)
        return 1
    raw=forms[0]
    a=raw
    for pivot,rhs in rows:
        j=(pivot.bit_length()-2)//3
        a=sub(a,14<<(3*j),pivot,rhs)
    if a<2:
        return visit(n,forms[1:],used,rows,answers+[(raw,a)])
    pivot=(a&~1)&-(a&~1)
    i=(pivot.bit_length()-2)//3
    block=14<<(3*i)
    return sum(visit(n,forms[1:],used+[i],rows+[(pivot,(a&~block)^b)],
                     answers+[(raw,b)]) for b in (0,1))

print(sum(visit(2,list(f),[],[],[]) for f in product(range(128),repeat=2)))
```
