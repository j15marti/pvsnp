# U3955. Finding a small linear quotient of a verifier

This is a promise algorithm and a hardness result for recognizing its promise. It does not separate P and NP. We use the labeled [U3821 OTR-5 language](OTR-5.tex), distinct from the [earlier infix proposal and U3953–3954](otr5_flat.md). No novelty claim is made for the general learning method.

## Discovery

Fix an instance. Write f on n Boolean coordinates for its polynomial-time witness test, rejecting invalid encodings. Alternatively use the free inputs of a NAND circuit encoded by U3821, completing its internal values deterministically. These are different predicates. All additions below are over the binary field.

Define
\[
K=\{v:f(x+v)+f(x)\text{ is constant in }x\},\qquad d=n-\dim K.
\]
Composing translations shows K is linear and the constants give a linear functional on K. Extend that functional linearly to L on the ambient space. Then f+L is constant on K-cosets. Consequently
\[
f(x)=L(x)+g(Mx)
\]
for a rank d quotient map M with kernel K. Conversely any such decomposition has kernel contained in K, proving minimality of d. A circuit with q binary ANDs and free affine operations has d at most 2q. Write each AND operand as an affine form in raw inputs and prior products. Translations killing all 2q raw linear parts preserve every product by induction, leaving only a constant output difference. This allows unrestricted reuse.

**Theorem.** Given a bound D between 0 and n, under the promise d at most D, deterministic recovery of a minimum quotient, its table and a linear correction takes time polynomial in n and 2^D counting each evaluation as one step.

**Proof.** Build a set S hitting every affine flat of codimension at most D. Take a binary extension field of size Q the least power of two strictly above n times 2^D. Trial division of candidate monic defining polynomials suffices in time polynomial in Q. Fix a nonzero binary linear functional h on the field. Enumerate all field pairs a,b and include the vector with entries
\[
s_i=h(ba^i),\quad 0\le i<n.
\]
For any full row rank binary matrix A of at most D rows, each nonzero row combination defines a nonzero polynomial of degree below n using its coordinates as coefficients. Fewer than Q values of a are excluded by the union of their root sets. For a remaining a, every nonzero row combination acts nontrivially on b since multiplication by a nonzero field element is invertible. Thus b maps onto all syndromes As. This polynomial evaluation method is related to Alon, Goldreich, Håstad and Peralta, *Simple constructions of almost k-wise independent random variables*. The argument here needs only coverage.

Compute signatures
\[
\sigma(u)=(f(u+s)+f(u))_{s\in S}.
\]
Equality of signatures for u,v means the difference f(u+s)+f(v+s) equals its value at zero throughout S. This difference depends only on Ms, so coverage extends equality to every s. Equivalently u+v belongs to K. The converse follows immediately.

Start with representative zero. Scan standard basis vectors. When a signature is new, double the current list by adding that vector to each old representative and retaining the originals. Otherwise keep the list unchanged. Induction gives one representative of every coset generated so far, each labeled by coordinates in the selected basis. There are at most 2^D representatives. Use the final labels of the standard basis vectors as columns of M. The representative map R from labels to selected basis sums is linear. Put
\[
p_i=e_i+R(Me_i),\quad L_i=f(p_i)+f(0),\quad g(t)=f(R(t)).
\]
Since each p_i belongs to K and their translation constants add, these data reconstruct f exactly. This proves the theorem.

For each table entry t solve Mx=t and Lx=1+g(t) by linear elimination. A solution is a witness. On an unpromised instance cap the list at 2^D, abort on inconsistent labels and verify every proposed witness. Failure alone gives no UNSAT certificate.

## Recognition and its limits

For any polynomial-time computable nonnegative integer threshold D(n)=O(log n), testing d at most D(n) from an explicit Boolean circuit is coNP-complete. For the complement guess D+1 vectors and, for each nonempty subset sum, two points with unequal translation differences. These polynomially many tests certify independence modulo K. Conversely independent classes supply such a certificate.

For hardness take a formula F on r inputs and m=r+2 auxiliary bits u, increasing m by a fixed constant if needed so m exceeds D(r+m+1) and is at least two. Use
\[
f(x,u,b)=b+F(x)\prod_{j=1}^m u_j.
\]
If F is unsatisfiable this is affine. Otherwise fix an accepting x. Every nonzero pure u translation changes the product at precisely two u strings, hence its derivative is nonconstant. This m-dimensional subspace intersects K trivially and d is at least m. Both cases have an obvious witness at b=1 and u zero. NAND compilation preserves this statement on the free inputs only. The reduction gives no hardness for the raw position verifier.

Even the predicate accepting only the all-ones string has d=n for n at least two by the same two-point calculation, yet uses n-1 ANDs. Any bijection preserves the singleton obstruction. For membership queries alone, zero versus an unknown singleton requires all 2^n queries on the deterministic zero path. With error at most one third on each input, couple the randomness of both runs. Each possible singleton must be queried with probability at least one third on zero since the acceptance probabilities differ by at least that much. Summing gives expected cost at least 2^n/3. This argument does not apply to reading circuit descriptions.

## What suffices without global certification

A polynomial-time generator of polynomially many polynomial-time candidate maps into witness strings suffices if on each YES instance at least one composed verifier is nonzero with logarithmic d in the instance length. Run capped recovery on all maps, accepting only checked witnesses. NO instances can never pass. Conversely if P=NP, prefix search supplies a witness on YES instances and a constant map suffices. For surjective maps the constant-map converse no longer applies. A singleton has full dimension under every bijection.

[Finite check](check_affine_discovery.py) uses full-domain signatures through four bits. It checks representative recovery, not the field construction.
