# Sparse unique OTR-4-v2 repair and nearby defective tapes

[Finite checks](check_otr4_group_tapes.py) | [Previous tape note](otr4_tape_involution.md)

## A grouped compiler counting all auxiliary sites

Use the zero reference and three equal registers of OTR-4-v2. Given an n-input g-NAND test V, take m=2^ell the least power of two at least max(2,n,g). Use m groups of m leaves. The length N counts the entire encoding including a supplied defective triple. Use k=ceil(sqrt(N)) below.

Create e=1 by 00000 on zeros and a free b by 01111 on zeros routed by b to zero or e. For each group use b as root. For each parent p in the binary tree create a right site r=p AND r (self-read legal), followed by a left site l=p XOR r. AND uses field 00010 selected at zero with direct operands p,r,0. For l use the same AND on p,p and route to the earlier r. If p=0 both children vanish. If p=1 exactly one is active, with either choice legal.

At each depth j=1,...,ell take the balanced OR of all right children at that depth. A single site needs no reduction. OR uses 01110 selected at zero with operands 1,u,v. These ell bits read the path in order. For b=1, every m-tuple of labels has exactly one tree extension, and for b=0 all sites of every tree and all readouts vanish. There are m^m logical choices in active mode before the final test.

Use the first n label bits for V and require every spare bit to equal zero. Conjoin this test with b to give o, then append u=NAND(o,o), z=NAND(z,u). Ordinary NAND(s,t) uses 01111 with operands e,e,s and selector t, zero route. For b=0 evaluate the entire prefix including u and set z=1, copying all registers. Exactly the final third-layer check fails. The only full witnesses have b=1, o=1, z=1. Their number is exactly the number of accepting inputs of V. Inactive and active trees are uniquely determined once their permitted labels are fixed.

Each group uses 2(m-1) child sites and m-1-ell additional OR sites. Each active group has ell ones among child sites and at most ell(ell-1)/2 among additional OR sites. All remaining circuitry costs O(g+m ell) sites. For M=Theta(m^2) sites the supplied register, any solution, and their difference have weight O(m log^2 m) each, including auxiliaries. Tripling preserves the bound. This says nothing about sparsity of the encoded addresses. Uniform label guessing succeeds with probability m^(-m) on unique instances, but the spare label constraints are visible and can be exploited. The group trees can be compressed back to path bits. No extra hardness is claimed.

## Two different neighborhood statements

Use the promise of unique repair in this grouped family. A machine is uniform polynomial time with R(N) polynomially bounded random bits padded to a common length. B_N is the set of tapes failing somewhere at length N. Let U_N be its radius-k Hamming neighborhood, with densities beta and alpha respectively. Empty input lengths have empty B_N. Every statement below allows arbitrary sharing and polynomial retention.

The elementary inequalities are beta <= alpha <= V(R,k) beta, with V the Hamming ball volume. For fixed machine log2 V=O(sqrt(N) log(N+2)) by listing changed indices. Some input has failure probability at least beta 2^(-N).

**Every center.** For every machine, at arbitrarily large lengths U_N is the full cube if and only if NP is not contained in P/poly. Here the quantifier over machines belongs to the left side of the equivalence.

If a machine has even one good tape at each sufficiently large length, those tapes serve as advice solving unique grouped repair. For SAT of input length n, try affine isolation of the accepting inputs for every output length, compile, run with that advice and verify. The affine isolation step intersects K>0 witnesses with a random affine zero set. At a suitable length the expected survivor count lambda is in [1/4,1/2], so pairwise independence gives probability of one survivor at least lambda-lambda^2 >=3/16. All required length advice fits in polynomial space since the compiled lengths are polynomial. Repeat independently to error below 2^(-n-1) and fix isolation coins by union bound over all length-n inputs. Finite small lengths can be hardwired. This gives SAT in P/poly. Hence if NP is not contained in P/poly, infinitely many lengths have no good tape at all.

Conversely if NP is contained in P/poly, use advice circuits for the NP prefix extension predicate to recover witnesses, trying each next bit. Supply their polynomial-size description through a random tape with each bit repeated 2k+1 times and decode by majority. A tape centered at the correct repeated advice has an entirely good radius-k ball. This defeats the every-center statement at every length, without requiring the correct advice to be uniformly obtainable.

**A fraction of centers.** For every machine, at arbitrarily large lengths alpha >= 2^(-N) if and only if RP differs from NP. Under separation, a candidate must have some input with failure greater than 1/2 at infinitely many lengths, else hardwire finite exceptions and use the isolation reduction. Conversely under equality amplify verified repair by 4N independent runs. Then beta <= 2^N 2^(-4N), and alpha <= 2^(-3N+o(N)) for this machine, contradicting the stated threshold. This is an equivalence, not a proof of the bound.

**Why small edits alone do not give the needed fraction.** Repeat each tape bit of any solver 2k+1 times and decode by majority. This preserves the joint distribution of all outputs on uniform tapes. Every originally good tape yields a good radius-k ball around its repeated encoding. For a simple example, a machine that reads a uniform candidate mask and verifies it is usually wrong, but on a class with one common correct mask it has a good center. A radius argument for every center must handle advice. For the fraction version the outstanding step is to force many centers with at least one actual reachable failure. Counting the candidate labels does not bound this probability.

[Isolation background](https://theory.stanford.edu/~trevisan/notes/complexitynotes02.pdf).