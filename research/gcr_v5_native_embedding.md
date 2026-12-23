# Native 3-SAT embedding in GCR-SAT v5

23 December 2026. Scoped unconditional reduction and circuit comparison. The prime ledger is the external accounting layer defined in GCR-SAT v5, pages 8–9. The decision question throughout is existence of an integer assignment satisfying the menus and clauses.

## 1. A bijection using the native cyclic menus

**Theorem 1.** There is a polynomial-time parsimonious reduction from 3-SAT to the syntactically specified GCR-SAT v5 fragment below. The fragment has \(q=n\), width-two cyclic menus, and clauses of at most three comparisons using only the v5 predicates \(S,V\) and their complements. A source pin becomes a unit comparison. The source assignment is recoverable componentwise.

**Proof.** For \(m\ge2\) Boolean coordinates, use \(m\) consecutive triples \((X_i,Y_i,U_i)\) with cyclic offsets \((0,q-2,0)\) and \(q=n=3m\). Use the v5 wrap \(w(t)=1+((t-1)\bmod q)\). For each \(i\), add the two units

\[
 S(X_i,X_{i+1},Y_{i+1}),\qquad
 \neg S(Y_i,X_{i+1},Y_{i+1}),\qquad
 S(u,v,w')=[2(u+v+w')\le3(q+1)] ,
\]

where triple indices are cyclic. The two units imply \(X_i<Y_i\). The first menu \(X_i\in\{Y_i,w(Y_i+1)\}\) therefore forces \((X_i,Y_i)=(1,q)\). At these values every anchor unit holds. The \(Y_i\) menu permits exactly \(U_i=1\) or \(2\) when \(Y_i=q\). The \(U_i\) menu gives those same two values since its successor is \(X_{i+1}=1\). Thus every bit vector \(t\) has exactly one anchored assignment, with \(U_i=1+t_i\).

For \(V(u,v,w')=[2((u+v)\bmod(w'+1))<w'+1]\), evaluate \(V(U_i,X_{i+1},X_{i+1})\). With the anchor values this is one exactly when \(U_i=1\). Translate a negative literal by this comparison and a positive literal by its complement. OR preserves the original clause and its width. Source pins translate to the corresponding units. The same translation works for auxiliary variables of a Cook verifier. Initial padding to \(m\ge2\), when needed, uses fixed bits and adds no multiplicity. All indices, constants, comparisons and menu offsets have polynomial-length encodings. The stated fragment lies in NP by guessing its \(n\) values and evaluating its fixed comparison grammar. \(\square\)

The reduction uses the native triples of the v5 guide. [U3705](https://github.com/j15marti/pvsnp/blob/20cde11debc3560825397408ad50c9c0a9b97d0a/research/overwrite_gcr_xor.md) uses a 3-SAT background with an overwrite trace and [U3706](https://github.com/j15marti/pvsnp/blob/20cde11debc3560825397408ad50c9c0a9b97d0a/research/overwrite_cube.md) accounts for an independent signed chain with a witness-selected anchor. The result here gives an explicit unique-extension compiler using the narrow cyclic menu and comparison grammar, including source pins.

## 2. NP-completeness survives the exact cancellation benchmark

**Theorem 2.** For each source 3-CNF \(F\) and any \(r\ge1\) of polynomial size, append \(r+1\) independent Boolean coordinates in the same native anchored grammar. Call their bits \(t_0,\ldots,t_r\). In the background fix \(t_r=b\) for a supplied public bit \(b\). Use the \(r\) selected unit comparisons

\[
 [t_{i-1}\oplus t_i=z_i],\qquad 1\le i\le r,
\]

where \(z_i\) are public bits. Then the complete instance has exactly \(\#F\) witnesses, and every nonempty complete instance satisfies exact proper-subset cancellation for the **standard v5 target**. On this syntactically specified class the decision problem is NP-complete even with fixed public \(b,z\).

**Proof.** Use \(V(U_{i-1},U_i,X_j)\), with \(X_j=1\), to test equality of the two encoded bits. Complement it for \(z_i=1\). Use the standard target with \(A=U_0\) and \(B,C,D\) set to three distinct anchored \(X\) coordinates. Unused padding bits, if needed, are fixed. Then

\[
 P=[((A+B)\bmod(C+1))<D]=1-t_0 .
\]

Let \(M=\#F\). Keeping only selected edges indexed by \(J\) yields \(r+1-|J|\) path components. The component with \(t_r\) has fixed orientation. Every other component has two orientations, and whenever \(J\) is proper this includes the component with \(t_0\). The component choices are independent of each source witness. With the v5 sign convention \(Z_J=N_J^0-N_J^1\), we obtain

\[
\begin{aligned}
 L_J&=M\,2^{r-|J|} && (J\subseteq[r]),\\
 Z_J&=0 && (J\subsetneq[r]),\\
 Z_{[r]}&=M\,(-1)^{1+b+\sum_i z_i}.
\end{aligned}
\]

All equalities continue to hold after any source pin, with \(M\) replaced by the restricted count. With all chain edges present, each source witness has exactly one chain extension. The allowed input family can be parsed syntactically with no test of satisfiability or cancellation. The theorem thus gives hardness of the decision language on that family. \(\square\)

There are two consequences for which circuit to study. With the source formula as the input, the decision function of the encoded pair is exactly the decision function of \(F\), even with the chain and its nonce schedule present. On the nonempty promise, the forced standard target in this family has a circuit computing only the XOR of the public bits and a constant. It needs \(O(r)\) bounded-fan-in XOR gates and zero nonlinear multiplications in the free-XOR model. The hard decision and easy promised prediction coexist in the same exact-cancellation family. Thus proper-subset signed counts alone cannot establish a lower bound for that prediction, or amplify the decision complexity of the source circuit.

The unsigned count of even a single proper subset encodes the exact source count as \(M=L_J/2^{r-|J|}\). Giving a solver \(L_J\) for free therefore also gives it the source decision. At the opposite extreme, \(F=\bigwedge_{i=1}^k x_i\) gives the full-pin reply profile \(\prod_i p_i\) on \(p\in\{0,1\}^k\), of Boolean polynomial degree \(k\). Every nonempty pinned query in this example satisfies the signed-cancellation condition. With any \(d<k\), the low-weight reply bank of [U3710](../latex/xor_sat_links/XORLinks.tex) misses the only accepting query. Signed cancellation in the witness space supplies no degree bound on reply profiles across input pins.

## 3. Application to the recorded U3671 answer

Let \(Q\) be the actual Cook error query in [U3671, Section 9](../latex/Counterexamples/Counterexamples.tex). The reduction of Theorems 1–2 can be applied to every \(Q\), including those for row-based proposals. Use a Cook verifier with exact deterministic gate equivalences if a unique extension from the error string itself is required. A Cook assignment extends to a native v5 witness by the local literal map and the predetermined anchor and chain values. Restricting a source witness bit commutes with giving the corresponding v5 unit comparison. The prime ledger can record which check, pin or reuse generated an extension, with an exact link back to the source coordinate.

This proves an equivalence between the two explicit decision queries and supplies the witness translation. The exact U3671 run invokes its trained SAT program on \(Q\). Turning it into a native-v5 decision call changes the program, its clock cost and the self-referential tableau. A new construction can incorporate the fixed-time translation in its charged polynomial clock. To use v5 on the original clock one still needs a historical implication from the translated YES to the actual SAT answer. Neither source-bit pins nor the signed-chain identities supply that implication. In particular, the guarded mask compiler of [U3711](paired_mask_order.md) still requires supporting actual paired gates, and the [U3712](sparse_parity_history.md) error localization still needs charged probe access in its direct-assignment setting.

Ledger event ordinal \(s\) and the exact pair \((R,p_s)\) have a canonical one-to-one correspondence on a valid run. Renaming references consistently leaves the witness, its validity and the dependency graph unchanged. Generating and verifying prime labels has a separate cost. In this interface the ledger cannot force a retained result to be recomputed. The relevant open problem is whether an actual implementation has a short, charged proof relating its admission wire to a valid witness, or whether some other code-specific argument yields the original timeout certificate. No barrier crossing or class separation is established.

Finite checks enumerated the anchored menu witnesses for two through five triples, exercised 6,000 source assignments with pinned clauses, and verified 10,920 signed chain subset cases.
