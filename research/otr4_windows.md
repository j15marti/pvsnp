# Several simultaneous first intersections on overlapping shifts

[Checks](check_otr4_windows.py) | [Cyclic permutations](otr4_cycle.md) | [Matrix comparison](fiber_rank.md)

## Primary answer problem

Take independent uniform binary x of length n and y of length n+b-1. Require all b answers

    Z_j = sum_i x_i y_(i+j)  (0 <= j < b),

with sums in F2. A predictor sees x,y and may ignore all auxiliary outputs. It has q binary ANDs with free affine wiring, arbitrary sharing, cancellation, depth and retention. Randomness selects a circuit independently of the input. This note gives a sufficient gate lower bound, not optimality or priority claims.

For every 1<=l<=b put t=max(0,q-b+l). Joint success is at most

    2^-l + (1-2^-l) min(1, 2^(t-n)).

In particular q<=n+b-2 forces failure at least 1/4. With b=n and q=n the bound is at most 2^(1-floor(n/2)) by taking l=floor(n/2), n>=2. At exact success the span of gate functions modulo affine inputs contains at least n-1 independent dimensions outside the b primary targets.

## Proof

For any nonzero mask a the bilinear coefficient matrix of a dot Z has independent rows: they are shifts of a with distinct first nonzero positions. Thus the polar form on (x,y) has rank 2n. Affine terms leave it unchanged.

Fix one tape. Expand the b output bits as affine functions of inputs and q AND labels in topological order. Choose l independent output masks annihilating the coefficient columns of the last q-t gates. This is possible since q-t<=b-l. The l predictions now use only a common t-gate prefix. The masks may depend on the tape. They are chosen before seeing x,y.

Partition input space by branching on one operand of each prefix AND, substituting zero or its other operand. Each reachable leaf is affine of codimension c<=t. All prefix predictions there are affine. For any nonzero combination of the l masks the correct parity minus its predicted value has polar rank at least 2n-2c on this leaf, since deleting c rows and columns lowers rank by at most 2c. The bias of a quadratic of polar rank r on a uniform affine domain is at most 2^(-r/2): square the bias, average over translations, and observe cancellation except in the radical, whose relative size is 2^-r. Hence each nontrivial parity of the l errors has bias at most min(1,2^(t-n)). Expand the indicator of zero l-bit error as the mean of all its signed characters. Full success implies zero projected error. Average over leaves and tapes. No masks need be common across tapes.

At exact success remove affine-dependent AND labels by substitution. The remaining count equals the nonlinear span dimension. The b targets are independent modulo affine inputs by the rank calculation. Apply the l=1 bound to the reduced circuit for the hidden dimension claim. Alternatively the first n-1 independent gates cannot span any nonzero target modulo affine inputs. This proof does not add separate scalar bounds for overlapping outputs.

## Sparse single-defect implementation

Use [the row-tree compiler](otr4_group_tapes.md) with m the next power of two at least 2nb, n,b>=2. Let c be its free control. Encode each raw data bit with a zero Boolean output routed to c or address zero according to that bit. Use those masked data in AND and XOR sites for the shifts. At c=0 the evaluated data and shifts are zero, so the supplied initial assignment gives no nonlinear advice. Raw frame bits are constant or affine in x,y. All addresses have fixed width.

A single permutation can use the first b adjacent pairs to carry Z_j as their swap orientations. For a cyclic version let C be that permutation, with all remaining pairs straight, and let A,B be fixed permutations. Require P Q=A, Q R=B, R P Q=C using the [previous cyclic frame](otr4_cycle.md), taking m leaves per tree with no forbidden last leaf. The odd-order linear algebra of that note is not used. Supply the right side C from the shift wires: each pair block has entries Z_j and 1+Z_j, with zero elsewhere. At inactive control mask the diagonal ones by c using c+Z_j, and similarly gate the fixed matrices. At active control the unique solution is R=C A^-1, Q=B R^-1, P=A Q^-1. Reading the corresponding entries of R recovers Z by a fixed permutation of columns. A solver need only return those b bits for the theorem to apply.

Use the final acceptance feedback of the earlier frame. At c=0 evaluate the prefix and set the final z=1, giving exactly one defect. At c=1 each accepted permutation triple determines all auxiliary sites. The shift bank costs O(nb) sites. The explicit matrix verification costs Theta(m^3) sites with O(m^2) active or changed, including the other logic as in the cyclic note. This expansion deliberately favors transparent accounting over compactness. All members have the same encoded length. The b primary targets are not the whole compiled witness. Explicit product sites can make returning that whole witness more expensive. The claimed hidden dimensions are relative only to the b decoded bits and apply even without requiring those sites as outputs.

## Fractional tapes and ceiling

If a gamma fraction of fixed tapes have circuits of budget at most n+b-2 on the whole family, each such tape fails somewhere. No changes to those tapes are required. Averaging over the same uniform distribution for all tapes gives one fixed unique frame with error at least gamma/4. This also applies to a single uniform machine if its actual specializations meet that bound, charging decoding and selection. It does not force gamma to be positive. The primary vector uses at most nb ANDs directly and the entire frame has a uniform polynomial solver. Nothing implies a class separation. A lower bound against a single hardwired input without a common solver would be impossible.

The checker tests every nonzero mask at b=n=2 through 8, exact unconditioned signed sums through n=4 and the numerical bound below threshold. It does not exhaust circuits or parse the full frame.
