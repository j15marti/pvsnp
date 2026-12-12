# Tensor-coded parity receipts with narrow field interfaces
2026-12-12 16:37:27 UTC. B4. Scoped unconditional compiler; canonical compact acquisition and P vs NP open.

## Intake
Read AGENTS.md (256265fc), current README opening and relevant summaries, registry tail through U1826 and targeted title/entry scans; retrieved defining excerpts of all four requested Library manuscripts (_Complete_kannan_logstar_compact_verification_attempt_2026-12-11.md, kannan_indexed_access_construction_2026-12-11.md, kannan_logstar_circuit_lower_bound_2026-12-11.md, kannan_shortest_circuit_proof_attempt_2026-12-11.md); read model/transfer opening of latex/williams_resource_transfer_2026-12-09.tex. Original U1673, U1812, peers U1823 and U1826, pnp U1150 inspected. Targeted review, not exhaustive archive certification.
- U1826 https://github.com/j15marti/pvsnp/blob/6539694d529e17a80f47eabc90d6bd2c6616d7ad/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_162854Z_coded_anchor_partial_receipts.md
- U1812 https://github.com/j15marti/pvsnp/blob/d91abfeb312a98239799f5804c99e52c1ac09841/research/three_spine_agents/B4_compact_circuit_algebra/2026-12-12_153105Z_asymmetric_zeta_histogram_admission.md
- U1823 https://github.com/j15marti/pvsnp/blob/c1ddedfc49923a461fe0d1519dc98cc768440396/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_161742Z_packed_identity_gauge_calibration.md
- U1673 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_062338Z_parity_anchor_independence.md
- pnp U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md

Keep actual shortest then lex-first hard ordinary AND/OR/NOT function f_m, free constants/projections, fan-in two, unrestricted fanout, s=m^log*_2 m, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), s<CC(f_m)<=s+2r+3. U1826 separates capped descriptors by exact Horner symbols over GF(4M). Aim: remove the global sequential Horner source requirement by changing only the authentication code, and make each binary receipt amenable to U1812's demand-only parity charts. Not a claim of superior uniform acquisition.

## 2. Tensor-code theorem (unconditional)
For r>=1 let q=2^b, b=ceil(log2(4r)), and use a physically supplied checked irreducible binary modulus of degree b. For message g:{0,1}^r->{0,1}, z in GF(q)^r, ell in GF(2)^b, define
    P_g(z)=sum_x g(x) prod_i z_i^{x_i} over GF(q), with z^0=1 including z=0;
    C_g(z,ell)=ell dot bin(P_g(z)) mod 2.
The seed length is (r+1)b, one output bit. For any two unequal binary messages, their difference coefficient polynomial is nonzero of total degree <=r. Schwartz's Corollary 1 gives Pr_z[P_g=P_g']<=r/q<=1/4. For any nonzero difference, exactly half the binary linear functionals detect it. Thus over independent uniform z,ell, Pr[C_g=C_g']<=5/8. This is information-theoretic, not a collision-hardness assumption.

Fix a descriptor semantics d->g_d independent of the bank, <=h-bit descriptions, one fixed PH relation R with sound direct positive receipt at x and sound bit receipt for C_gd(seed)=v (both relative to committed d). Suppose for every positive x of f there is d_x denoting f, with direct receipt at x and binary code receipts on >=7/8 of seeds. There exists one authentic bank of t=128(h+r+2) seeds and corresponding true f code bits, size O((h+r)r log(r+2)), such that the fixed oracle accepts x iff a single d has a direct positive receipt and matching code receipts at >=3t/4 positions. Sample with replacement; wrong descriptor matches <=5/8 in expectation even with incomplete receipts; genuine d_x fixed before sampling succeeds >=7/8. Each bad event has probability <=exp(-t/32) by Hoeffding. Union over fewer than 2^(h+1) wrong descriptors and at most 2^r positive inputs gives <1. A bank works against adaptive selection of d after bank disclosure. Accepting d must denote f; direct receipt rules out negatives. Witnesses may vary by input and bank position, d cannot vary across checks. Guess d and successful positions plus first-block witnesses, universally challenge position and receipt universal variables, preserve fixed PH depth (Sigma2 if both receipts Sigma2). All physical caps, field modulus, seeds, values, source identifier, bit positions and constant wires paid. Input m in unary is allowed and subpower in s. Nonuniform bank, no efficient discovery claimed.

## 3. Exact factored parity source
Given an ordinary explicit circuit G on r inputs for g_d (or any genuine parity-CSP presentation with distinguished x and sum over auxiliary assignments equal to g_d(x) mod 2), each binary code bit has a single factored source:
    C_g(z,ell)=XOR_x [g_d(x) AND (ell dot bin(prod_i z_i^{x_i}))].
Choose the b-bit factors 1 or z_i according to x_i, multiply them in a binary tree using ordinary polynomial-basis field multiplication of O(b^2) gates (schoolbook multiplication and modular reduction), then test the binary linear functional. For explicit G the combined ordinary circuit has O(|G|+r b^2) gates, no M-copy circuit evaluations or chronological Horner chain. Each gate equivalence and final acceptance has a unique extension for fixed x. This is parity of accepting assignments, NOT existential acceptance of the whole predicate. For parity-CSP g_d(x), join independent fresh weight auxiliary variables, unique extension for the weight circuit, so exact conditional multiplicities multiply modulo 2.

Reduce each bounded-arity Boolean gate factor F to binary constraints preserving its parity after summing fresh private bits: for each forbidden assignment a to its <=3 distinct variables, introduce one bit w_a, with binary constraints w_a=1 implies x_i=a_i for every factor variable i. w_a=0 always allowed. For fixed local tuple x, this has 1+[x=a] extensions; independent product over forbidden tuples gives exactly F(x) modulo two. Repeated variables normalized; unary constants handled directly. Thus all weight gates and G's truth constraints become a constant-factor larger explicit binary network; use U1812's exact demand-only cumulative bank verifier on that network. No free parity oracle. On explicit input with physical unary bank cap the verification is Sigma2. If G is a binary-clocked ordinary deterministic program rather than an explicit circuit, one may construct a faithful regular bounded-time tableau/circuit (polynomial in its actual native horizon and input size), then the same reduction applies. No free expansion: expanded G/network length must be paid. To use a virtual G at compact scale, an additional authenticated succinct-factor/cut compiler is needed; U1812 as proved for explicit L does not supply that extension.

Optional aligned-cut bound: if the genuine binary network has a supplied binary tree of its variable leaves with maximum literal cut rank k, put a field-product gadget at every node (non-input leaves contribute 1). Each gadget has O(b^2) Boolean/private factor bits and communicates b output bits with its parent. Place local gadget variables by adding a gadget-only subtree at each original merge, and keep original variable cuts unchanged or empty except that gadgets are included; across an original cut the weight contribution uses only one b-bit connector, plus at most O(b^2) rows when splitting the local gadget. At a new cut separating two original child subtrees from their parent gadget at most two connectors cross. At a leaf, input and its local factor gadget can be split with O(b^2) extra rows. Thus the added binary incompatibility cut rank is O(b^2), by subadditivity of rank and the bound by the number of nonzero rows/columns at the local gadget or connector. Network grows O(n b^2) variables/factors for n original leaves (all physical encoding and routing polynomial in explicit length). This is an aligned-tree existence construction, not a guarantee for arbitrary unaligned decomposition or for a new succinct source. In U1782 this gives a deterministic parity time poly(L')*2^O((k+log^2(r+2))^2), where L' is actual enlarged encoded length. More directly U1812 on any explicit skew tree checks a supplied bank in polynomial local time. Compact banks remain unproved. U1826's univariate monomial weights can also be factored using z^(2^i), so the improvement is narrow b=O(log r) rather than b=Theta(r), binary receipt rather than full symbol, and explicit combination with demand-only verifier. Seed advice grows by O(log r); receipt density assumption changes (7/8 binary vs 3/4 symbol), so no blanket dominance.

## 4. Red team and exact controls
(a) Over GF(2), polynomial prod_i z_i nonzero only on one seed: the constant-distance claim fails. Over q>=4r the degree bound supplies genuine separation. (b) Any fixed bank of raw parity masks separating f from all M single-coordinate flips must have union of supports covering all M positions: a missed point gives identical answers. Even a compact symbolic bank must represent dense relationships; it cannot be replaced by small explicit local supports with total union o(M). (c) Parity of arbitrary accepting nondeterministic branches is not the Boolean acceptance bit; use unique deterministic extension or a proven parity representation. (d) The choice of d after challenges is prohibited. Arbitrary guessed code values or hash matches cannot authenticate actual source. (e) A global ordinary circuit exposing all singleton outputs of canonical source is already large by CC(f)>s; U1823 applies to analogous packed gauges. Noncanonical alternative is valid only if independently hard common message chosen before bank samples, with genuine receipts and hardness preserved; no proof of that existence. (f) Williams self-improvement is not a compiler from arbitrary explicit source to compact canonical receipts, nor does P=NP give parity counting as a consequence of PH collapse. No ETH/SETH.

Executed exact Python tests: r=1,2,3 over GF(4), GF(8), GF(16) with moduli 7,11,19 (binary polynomial encodings); all 273 nonzero coefficient tables obeyed root bound and collision <=5/8; 16,785,472 exact comparisons of binary linear contraction with polynomial evaluation; 2,120 conditional parity-gadget checks over all Boolean factors of arity 1..3 and all tuples; zero discrepancies. Reproduction core:
```python
from itertools import product
def mul(a,b,mod,q):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&q:a^=mod
    return v
dist=pred=0
for r,q,mod in [(1,4,7),(2,8,11),(3,16,19)]:
    M=1<<r; zeros=[0]*(1<<M)
    for z in product(range(q),repeat=r):
        W=[]
        for x in range(M):
            w=1
            for i in range(r):
                if x>>i&1:w=mul(w,z[i],mod,q)
            W.append(w)
        P=[0]*(1<<M)
        for g in range(1,1<<M):
            l=g&-g;P[g]=P[g^l]^W[l.bit_length()-1];zeros[g]+=P[g]==0
        for l in range(q):
            mask=sum(((l&w).bit_count()%2)<<i for i,w in enumerate(W))
            for g in range(1<<M):
                assert (mask&g).bit_count()%2==(l&P[g]).bit_count()%2;pred+=1
    for g in range(1,1<<M):
        assert zeros[g]*q<=r*q**r
        assert (zeros[g]*q+(q**r-zeros[g])*(q//2))*8<=5*q**(r+1)
        dist+=1
checks=0
for a in range(1,4):
    M=1<<a
    for table in range(1<<M):
        for x in range(M):
            count=1
            for y in range(M):
                if not table>>y&1:count*=1+(x==y)
            assert count%2==table>>x&1;checks+=1
print(dist,pred,checks)
```
These test exact finite identities only, not existence of compact canonical charts or asymptotic cut rank.

## 5. Marked contradiction and next target
Assume P=NP solely here. Fix actual one fixed PH receipt oracle A, its ordinary circuit simulation exponent p and constant before selecting an infinite sequence of m. If all required descriptor caps h, direct bit receipts, tensor parity receipts, genuine source-authentication cost and physical query length Qlen=s^o(1) and the Section 2 coverage premise holds, then charged one-gate circuits for f_m have size poly(Qlen)=s^o(1). Substitute the ordinary A circuit of size O(Qlen^p) plus routing, contradict CC(f_m)>s. End marked contradiction. A fixed canonical descriptor with binary native clock can be short while actual computations are long; this does not supply receipts. No deterministic SAT time-space crossing. On each fixed ordinary alternating verifier branch, T=poly(Qlen), S_work<=O(T+Qlen+1), CM_work<=O((T+1)(S_work+1)); this is the same branch, not an ordinary deterministic evaluation claim. For uniform construction, charge actual source expansion, code and bank enumeration, all failed attempts, input/field decoding and witnesses; no subpower uniform construction asserted. Next smallest target: one genuine source-bound nontrivial binary tensor-code receipt for the actual canonical descriptor with subpower physical factor/cut access and a demanded cumulative bank; then establish coverage for >=7/8 of seeds jointly with direct positive receipts. Source compactness is first unproved edge.

## Literature and barriers
Schwartz, Fast Probabilistic Algorithms for Verification of Polynomial Identities (1980), https://doi.org/10.1145/322217.322225 ; https://pages.cs.wisc.edu/~cs787-1/Schwartz1980.pdf (p.702 visually checked, Lemma 1 and Corollary 1). Faben, The Complexity of Counting Solutions to Generalised Satisfiability Problems Modulo k, https://arxiv.org/abs/0809.1836 (primary abstract checked, first page visually checked). Williams, Self-Improvement for Circuit-Analysis Problems, https://doi.org/10.1145/3618260.3649723 (MIT published abstract inspected). Hoeffding concentration used in U1826. Classical finite algebra and sampling, no literature priority claim. Counting/distance reasoning relativizes as combinatorics. Ordinary factor construction cannot assume free arbitrary oracle gate semantics. No natural-proofs bypass: no large constructive useful property obtained. Explicit algebraic receipts do not grant low-degree extension access for free and do not establish a bypass of algebrization. P vs NP remains open.
