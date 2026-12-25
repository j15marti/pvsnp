# A static GCR-7 and OTR-4-v2 coupling with exact recovery costs

[Finite checks](check_coupled_hidden.js). This is a scoped unconditional result about witness generation. It builds on the [active GCR-7 half-clique template](reversible_guard.md), [consequential switches](consequential.md), [U3749](overlapping_crowns.md), [U3758](otr4_matrix_prefix.md), [U3760](otr4_stability.md), [U3763](otr4_excess.md) and the hidden-dimension question in [U3768–U3769](otr4_five.md). The fixed graph test and the erasing solver below allow the graph to depend on individual products even after all adjacent sums have been fixed.

## 1. Statement

Let $\ell\ge2$, $g=\ell^2$. The core has $3\ell$ active vertices and target $2\ell$, with $\ell$ inactive vertices in the half-clique convention. Let $S$ be the minimum deterministic binary AND count for returning an exact-size clique mask and the fixed counting trace in Section 2 on every YES core graph. No NO behavior is required. The trace adds at most $O(\ell)$ gates to ordinary mask search. Cost is nonuniform per size. Allow free affine maps over the binary field, arbitrary depth, sharing, cancellation, retention and global redesign.

The combined instance is one literal five-bit OTR-4-v2 frame. Its varying pins are an arbitrary base adjacency vector $H$ and six independent bits per cell of an $\ell$ by $\ell$ array. With local cell indices put

$$
a=x_1y_1,\qquad b=x_2y_2,\qquad c=x_3y_3,\qquad F=(a+b,b+c).
$$

The witness includes $F$ in every cell and a clique of the graph edited by the products as specified below. The $a,b,c$ themselves are not requested. A hidden dimension is one more independent diagonal product combination available by affine readout beyond the required $F$, counting all raw pins, constants, gate labels and outputs. Functions are compared on the entire YES domain unless a restriction is specified.

**U3770.** The exact minimum for the joint task is $S+3g$, attained with all $g$ hidden dimensions available. For every core solver of cost $s$ there is also a joint solver of cost at most $s+9g-\ell$ with **zero** hidden dimensions. Both upper transformations are uniform given a uniform core solver. There is no algorithmic assumption on the value of $S$. The decision version of the family is NP-complete.

**U3771.** On one fixed base graph, even when all adjacent sums are fixed to a common pattern, there are $2^g$ possible settings of the hidden product bits, exactly $2^\ell$ of which yield YES, each with a different unique clique. On the YES domain of this same base graph with sums allowed to vary, the second solver has an exact nonlinear recovery law. For a parity of the diagonal products, let $I$ be the rows touching cells in which the parity takes an odd number of products. From all the solver's retained wires the exact extra AND cost is $|I|$. If the internal swap controls are restricted to a nonempty affine space $r_0+D$, the cost is $\dim(\operatorname{proj}_I D)$. These are costs of a new computation on a specified retained trace. They are not compulsory costs of solving the frame.

## 2. Literal static instance and core interface

Partition the active vertices into pairs $(u_i,v_i)$ and singletons $w_j$, with $1\le i,j\le\ell$. In cell $(i,j)$ edit only the two edges

$$
G_{u_iw_j}=H_{u_iw_j}+a_{ij},\qquad
G_{v_iw_j}=H_{v_iw_j}+b_{ij}.
$$

All other edges equal their base pins. The edited graph is a semantic definition. No edited edge or product is supplied as an input.

Use the zero reference, equal registers and serialization of U3758 and U3760 Section 4. Site 1 is the constant one from 00000 on zeros. A raw bit is loaded with 00010 and selector zero by reading the address 0 or 1 twice in the first two operands, with route zero. Its address pins are affine in that bit. The two sums per cell use the U3760 identity. For $xy+zw$ take 01111, selector $x$, operands $z,\operatorname{mux}(x,w,y),\operatorname{mux}(z,x,w)$ and route zero, with the first alternative selected on zero. Its values at $x=0,1$ are $zw,y+zw$.

Make each clique-mask bit free by 01111 on zero operands with the site itself controlling a route to address 0 or 1. Count the mask in a fixed binary adder tree. At its first level combine each $(u_i,v_i)$ by just the XOR and AND of its bits. Subsequent sites use only these results and the singleton bits. For definiteness, sum the resulting two-bit words and zero-extended singleton words in a balanced tree padded by zeros, using ripple addition and keeping the carry. The size is $O(\ell)$ by summing $O(j+1)$ per node over levels with $O(\ell/2^j)$ nodes. Test equality to $2\ell$. AND is 00010 with selector zero. XOR uses a copy of one earlier input by 00010 plus the other by the route. Constants and complements are available. Thus every counting-trace bit is invariant under independently swapping the members of any vertex pairs. The core interface includes all these trace bits. A final site $z=1+z(1+\mathrm{ok})$ using NAND and an earlier complemented test bit enforces success and is then one.

For an edge whose endpoint mask bits are $p,q$, a check forbidding $pqLT=1$ uses one site with its own value $z$, field 10000, selector zero, operands

$$
\operatorname{mux}(p,0,z),\quad \operatorname{mux}(q,0,L),\quad T
$$

and constant route to site 1. Thus $z=1+zpqLT$. The check is impossible on violation and otherwise forces $z=1$. Each of $L,T$ can use one operand multiplexer. Provide the complement of each raw $H_e$ at an earlier affine site. For an unedited edge use $(L,T)=(1+H_e,1)$. For an edge edited by $xy$ use the three checks

$$
(1+H_e,1+x),\qquad (1+H_e,1+y),\qquad (H_e,xy).
$$

Here $1+x$ is the operand $\operatorname{mux}(x,1,0)$ and $xy$ is $\operatorname{mux}(x,0,y)$. These expressions occur inside an instruction. They need no individual product sites in the witness. When both endpoints are selected, the checks require $xy=1$ if $H_e=0$, and $xy=0$ otherwise. All route targets are strictly earlier. The self reads at the free and check sites are permitted.

Consequently every valid witness gives the core mask, its trace and all sums. Conversely these, the raw data and constant check values give the entire witness by affine wiring on YES inputs. The three registers copy the same string. All constraints belong to one frame. It has $\Theta(\ell^2)$ sites and $\Theta(\ell^2\log\ell)$ serialized bits, including addresses. There are no future queries or externally supplied calculations.

Zero data recovers arbitrary core search. For completeness, a CLIQUE instance on $n$ vertices of threshold $t$ reduces to half-clique by adding $n-2t$ universal clique vertices when $2t<n$, or $2t-n$ isolated vertices when $2t>n$, handling trivial sizes separately. From the resulting $2\ell$ vertices of target $\ell$, join $\ell$ universal clique vertices to obtain the active problem. Membership follows by verifying the frame. Thus the family is NP-complete for decision and the uniform witness problem admits the standard search and decision reductions.

## 3. Exact minimum with full retention

Computing all $3g$ products once gives $G$ and $F$ by affine wiring. Evaluate the core solver once. All hidden dimensions are available, with independence certified in Section 5.

For the lower bound adapt U3763 Section 2 and U3749. Keep $H$ entirely free. Process the $3g$ pairs $(x,y)$, always taking the earliest remaining AND with an operand involving an unprocessed raw pair variable after affine wiring is expanded. Set its mate to zero and solve for that variable to make the operand zero. The mate is from the same pair. No preceding AND uses an unprocessed variable, so this substitution uses only affine operations on surviving pins and earlier labels. Delete the gate and substitute globally, preserving acyclicity. Processed products remain zero even after subsequent substitutions.

To exclude a stall, choose $H$ complete on the $2\ell$ paired vertices. Those vertices form a clique regardless of every product and every substitution. Any unprocessed pair still occurs in a required sum, which has mixed difference one in that pair with the other free data fixed. If no AND sees any unprocessed variable the difference is zero. This contradiction uses correctness on a full YES cube, without prescribing the solver's choices of clique.

After $3g$ deletions the edited graph is exactly the arbitrary $H$. Any YES core gives a YES frame via the saved substitutions. The remaining circuit outputs a valid core witness with the specified counting trace. Its cost is at least $S$. The argument does not assume that the given solver contains a recognizable graph subroutine.

## 4. A redesign eliminating every hidden dimension

Choose the row control $r_i=x_{i1,3}+x_{i2,3}$, the XOR of the third $x$ bits in its first two cells. These are existing inputs. Swap the two vertices of pair $i$ if $r_i=1$. Write $\pi$ for this involution. A controlled exchange of two bits $p,q$ takes one AND, computing $r_i(p+q)$ and adding it to both bits.

* Permute $H$ to $\pi H$ at cost $\ell(3\ell-2)$, applying each vertex exchange to its incident edges excluding that pair's own edge.
* In each cell exchange $x_1,x_2$ and $y_1,y_2$ under its row control. Multiply the resulting pairs to get $a',b'$, the correspondingly exchanged products. This costs four ANDs per cell including the exchanges. Edit the permuted graph with these products. It is exactly $\pi G$.
* Return $a'+b'=a+b$. For the other sum use the two mixed gates $x_2(y_2+y_3)$ and $(x_2+x_3)y_3$. Their sum is $b+c$.
* Evaluate the given core solver once on $\pi G$ and undo the exchanges on its mask at cost $\ell$. Its counting trace is already correct. Complete the witness as in Section 2.

The total is $s+6g+\ell(3\ell-2)+\ell=s+9g-\ell$. Only the edited graph is connected to the core solver. It may otherwise have arbitrary internal computation. No retained wire is deleted. Section 6 proves the zero-hidden-dimension assertion, including all wires from the graph solver.

## 5. One fixed consequential graph

Take $H_*$ complete except for the nonedges $u_i v_i$. A clique of size $2\ell$ must take all the $w_j$ and one vertex of each pair. Row $i$ allows $u_i$ precisely when its $a$ vector is zero and $v_i$ precisely when its $b$ vector is zero. The choices across rows are independent.

Set every local answer $F$ to $(1,0)$. This permits all $2^g$ choices of $a$, with $b=c=1+a$ entrywise. A row now succeeds exactly when $a$ is constant across it. The $2^\ell$ successful choices force different unique masks, while flipping any one hidden cell from such a choice and maintaining $F$ destroys feasibility. All these product patterns are realizable by raw bits. Uniqueness concerns a fixed raw instance, not uniqueness of its parameterization. This restricted test is easy to solve.

For the recovery theorem use $H_*$ with $F$ varying. All $3g$ product functions are independent modulo affine pins on this YES domain, even under any nonempty affine restriction $R=r_0+D$ on the controls. Indeed, put $b=0$ by zeroing its raw pins and let the first pairs vary freely, and conversely for the second pairs. Mixed differences force all their coefficients to vanish in any affine identity. With $a=b=0$, difference in any $y_3$ leaves its paired $x_3$ in a product with nonzero coefficient. Each $x_3$ can vary even for fixed controls because the first two third-input bits can be changed together. Thus no such coefficient is possible either. In particular the answer space has dimension $2g$ and the remaining quotient has dimension $g$.

## 6. Exact recovery after the redesign

Take an arbitrary diagonal parity. Subtract free combinations of the adjacent sums to reduce it to a parity of $a$ over a set $J$ of cells. A cell belongs to $J$ exactly when its original multiplicity was odd. Let $I$ be the rows meeting $J$ and let $k=\dim(\operatorname{proj}_I D)$. All extra gates may mix every old wire and previous extra gate.

**Upper bound.** Since $a=a'+r_i(a+b)$ in row $i$, the missing correction is
$$
\sum_{i\in I} r_i \sum_{j:(i,j)\in J}(a_{ij}+b_{ij}).
$$
On $R$ expand the projected controls in a fixed origin and $k$ basis directions. Each basis coefficient is an affine function of the controls on $R$, by a left inverse. The origin term is free. One AND per remaining direction suffices.

**Lower bound.** Select one cell from $J$ in each row of $I$. Introduce an independent test bit $t_i$ at that cell and put
$$
(x_1,x_2,x_3)=(1+r_i,r_i,r_i),\qquad
(y_1,y_2,y_3)=(t_i,t_i,t_i).
$$
At all other cells set the first two pairs and $y_3$ to zero. Set unused $x_3$ pins to enforce the specified controls affinely. If one of the first two cells is selected, set the other third $x$ to zero. Otherwise set the first third $x$ to $r_i$ and the second to zero. This is a genuine affine section of the original input. All $r\in R$ and all $t$ are allowed.

The selected products are $((1+r_i)t_i,r_i t_i,r_i t_i)$. Their permuted first two products are $(t_i,0)$, so the permuted graph depends only on $t$ and always has a valid clique. Every old wire on this section is an affine function of the controls plus a function of $t$ alone:

1. The raw pins have this form. Every intermediate permutation of $H_*$ leaves it unchanged.
2. The exchange ANDs on the selected data are $r_i$ and zero. The two mixed gates for $b+c$ both vanish.
3. Every wire of the arbitrary core solver depends only on $t$. Every valid mask contains one member per pair. Therefore the undo exchange ANDs equal $r_i$.
4. The counting trace and all affine output wiring obey the same assertion.

Up to a free term the requested parity has become $\sum_{i\in I}r_i t_i$. Restrict $r$ further to an affine section whose projection on $I$ has $k$ independent parameters $z$. The target modulo functions of $t$ is $z^\top B t$ for a matrix $B$ of row rank $k$. Grant **all** functions of $t$ free and raw $z$ free. No old wire requires more.

To see why fewer than $k$ new ANDs cannot suffice, choose the earliest new AND seeing a free $z$ variable in an affine operand. Set that operand to zero by solving for one such variable and eliminate the gate. Its offset is a function of $t$ because preceding gates ignore free parameters. The affine embedding of the remaining parameters has full column rank, so the coefficient matrix of the remaining bilinear term still has full row rank. All $t$-only offsets remain free. A stall with any free parameter is impossible because its output difference would be constant, whereas the required difference is a nonzero linear form of $t$. Iteration costs at least $k$ gates.

Thus the exact cost is $k$. In particular for unrestricted controls a nonempty $J$ costs at least one, proving $h=0$ even on $H_*$. An affine readout on the whole YES domain would restrict to one here. The same upper construction works globally and the lower bound on $H_*$ suffices globally.

**Further consequences.** On the control restriction $R$ let $f$ count the coordinates constant throughout $R$. A parity costs zero exactly when its odd cells are confined to these $f$ rows. Hence $h=\ell f$. If the control codimension is $q$ then $f\le q$, with equality by coordinate fixing. Recovering all diagonal products jointly on that restriction needs exactly $g-\ell f$ new ANDs. Each new AND enlarges the retained space by at most one dimension, and a single product per missing cell suffices using the two sums. In particular even the worst simultaneous recovery on the unrestricted problem costs only $g$.

## 7. What this excludes

For this coupled family the ordinary optimum is $S+3g$ with full retention available, and even the zero-hidden-dimension optimum lies between $S+3g$ and $S+9g-\ell$. With full retention free, appending all explicit products costs only $3g$ even to an arbitrary solver. The number of alternatives on a fixed layout does not multiply the cost of producing one valid witness. The sharp single-parity recovery theorem is specific to the displayed implementation. A different solver need not recover a single such parity.

The compilation is polynomial in the explicit solver description. A uniform polynomial-time core search algorithm gives a uniform polynomial-time retaining algorithm. For the erasing circuit family one can compile a uniform core algorithm to circuits using only the permuted adjacency as the core input. The hidden dimension measures these circuit wires, without any assumption about a machine's physical memory layout. Conversely, zero data recovers core search. Fixing every bit of an instance in advance would allow a nonuniform circuit to hardwire its answer. The quantifier here is one circuit per length correct on every YES setting of one static layout.

No superpolynomial cost is established for $S$, no error guarantee is asserted for randomized solvers, and no barrier escape follows. The point is that even genuinely consequential hidden products and a nonzero nonlinear recovery bill do not by themselves force such a cost.

**Checks.** The companion JavaScript tests the local record identities, all 32,768 six-vertex graphs under all four swap settings, the fixed-base acceptance and uniqueness counts, and 176 combinations of affine control promises and first-product parities. It checks the mixed-difference ranks of the lower-bound sections. It does not enumerate all circuits. For background see [Karp on CLIQUE](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf) and [Mirwald and Schnorr on quadratic multiplicative complexity](https://doi.org/10.1016/0304-3975(92)90235-8).
