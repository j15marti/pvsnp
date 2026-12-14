# A1: Globally compatible low-order marginals do not acquire compact PCP roots
UTC identifier 2026-12-14 10:04:56. P versus NP OPEN. Unconditional masking/score identity and scoped conditional diagnostic counterexample; no acquired high verifier. No literature-priority claim.

## 1. Intake and missing inference
Read AGENTS.md, coordination directive, relevant current unconditional.txt entries/corrections through U2469 (targeted, not archive-wide certification), original U2184/U2260/U2268/U2271/U2275/U2276/U2412, recent U2463/U2469 and registry entries U2464/U2465/U2467/U2468, historical pnp U1063, and shared PIAC note (467 lines). Relevant originals:
- U2184 https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3
- U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265
- U2268 https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c
- U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
- U2275 https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c
- U2276 https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2463 https://github.com/j15marti/pvsnp/commit/eb5a90bec65771fefb8c1d660a46c240bde7aee4
- U2469 https://github.com/j15marti/pvsnp/commit/e0570d03fc812e6f98ff77095dbda00fbee26a53
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Test the inference that even EXACT globally compatible low-order proof-bit marginals, together with a low-entropy distribution supported entirely on perfect static proofs, suffice to acquire a compact proof. This is stronger input information than independent locally satisfiable constraints. It is not the specific sufficient hypotheses of U2464/U2465/U2469. Keep literal U2412 V,H as the shared target. Use a deliberately modified verifier W only as a source-preserving countertest and do not identify its code with V.

Primary sources: Ben-Sasson–Goldreich–Harsha–Sudan–Vadhan, Short PCPs Verifiable in Polylogarithmic Time, https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf , Definitions 2.2–2.3 and Theorem 2.5, PDF pages 4–5 visually checked. Use the PCP specialization on the actual short explicit descriptor, not proximity on an implicit large formula. Shamir, How to Share a Secret, https://dspace.mit.edu/entities/publication/91c51bfc-5678-409c-80c5-44ce8fcdbadf , original MIT report record checked; here only elementary all-share XOR masking is used, with no cryptographic hardness. Finite-field polynomial limited independence is classical; proof included.

## 2. Exact score-preserving masking and global marginal theorem (unconditional finite statement)
For any fixed static-proof verifier V with proof address width L, and integer t>=2, introduce new proof addresses (j,k), 1<=k<=t. Define D(S)(j)=XOR_{k=1}^t S(j,k). W on the identical source and coins runs V, replaces each actual reached read j by t actual static reads and their XOR, and supplies the resulting bit to V. Adaptive query routing and repeats are unchanged after decoding. Induction on the actual transcript proves for EVERY static S, EVERY seed:
    W^S(m,s)=V^{D(S)}(m,s).
Every base P is the decoding of a share assignment (take t-1 zero shares), so optimal scores agree exactly. No conditional promise on the shares and no additional prover round.

For EVERY base P, there is a probability law mu_P on static share assignments with:
(i) every draw decodes to exactly P;
(ii) every set J of <=t-1 distinct share addresses has the uniform joint distribution on {0,1}^J;
(iii) the Shannon entropy of the entire random share table is <=K*ell bits, where K=t(t-1) and ell>=ceil(log2(2^L*(t-1))) and 2^ell>=K, e.g. ell=L+ceil(log2(t+1))+ceil(log2(K+1))+1.
Thus on a perfectly complete source this is a globally compatible distribution supported entirely on perfect static proofs. All marginal and conditional queries involving at most t-1 distinct coordinates are exactly computable without any knowledge of the actual proof. Entropy is small even though the fixed P is NOT charged as a random variable. This is not a bound on the physical representation or sampler size.

Proof: for each j choose t-1 mask bits X(j,k); set S(j,k)=X(j,k) for k<t and S(j,t)=P(j) XOR XOR_{k<t} X(j,k). A set of <=t-1 observed coordinates involves at most (t-1)^2<=K underlying mask bits. With independent fair masks, for each block the observed subset is a proper subset of its t coordinates: if it includes the final parity share, at least one unobserved mask bit remains and makes that share independently fair given the observed mask bits. Distinct blocks use disjoint masks. All observed coordinates are consequently independent fair bits, regardless of P.

To reduce entropy exactly, inject mask coordinates into GF(2^ell). Choose K independent uniform field coefficients of a degree<K polynomial, evaluate at each mask coordinate, and take a fixed nonzero binary linear functional of each evaluation. At any <=K distinct field points, the Vandermonde matrix has full row rank (its first d columns already invertible for d points), so evaluations are independent uniform field elements and the mask bits are independent fair bits. The observed distribution therefore remains EXACTLY the same as under fully independent masks. The entire share table is determined by the K*ell random bits and fixed P, so entropy <=K*ell. This construction is a mathematical distribution, not a claimed efficient global sampler: evaluating the final share needs actual P(j). No field construction is used by W or by the marginal oracle. The field description may be fixed per length for this existence proof.

For any proper-subset observation the same law holds under EVERY P, including rejecting base proofs. For a full block, parity is deterministically P(j). Precisely, given any t-1 bits of the block, the last conditional bit is forced by P(j); until the full t-coordinate block is included, no marginal conveys P(j). This proves the exact order threshold. Independent fair rounding has uniform full-block parity and need not preserve any source acceptance. These are unconditional identities, not complexity assumptions.

## 3. Marked contradiction attempt and actual source/code integration
ASSUME P=NP. Fix actual ordinary polynomial QBF2 and Circuit-SAT evaluators, and their complete explicit encoding time and ordinary circuitization exponents p and a, respectively for SAT decision and pinned-SAT circuit implementation (a includes any simulation and encoding slack). Only then choose any desired fractional caps. Retain unchanged U2184 Q1, M=m^(A+o(1)), n=bitlength(m); parameters of the already fixed family are not retuned during computation. By U2412 materialize the whole real explicit Q1 and run the fixed QBF2 evaluator to see that the exact binary descriptor NO language is in EXP. The efficient PCP theorem supplies the already selected source-sound V, with poly(n) proof addresses/coins/query count/time, perfect completeness and soundness <=1/3. This is proof-oracle access ONLY.

Choose fixed t=ceil(log2(m+2))+1, or any fixed ordinary polynomial(n) function >=2. W retains the source, same seed law and gap, query count multiplied by t and address width increased by O(log t); all source work poly(n). All full physical mask addresses and legal read conventions fixed; invalid padding uses the original V convention. The marginal query specifies a physically listed set of <=t-1 coordinates plus desired signs; check legality/distinctness, return exact dyadic 2^(-|J|). Conditional queries on disjoint sets with union size <=t-1 similarly return 2^(-|new set|). Complete marginal work and encoding are poly(n). K*ell is poly(n). On every genuine FALSE, choose a perfect V proof P mathematically; mu_P is supported on perfect W proofs. No uniform acquisition of P or the global sampler is presumed.

Fix any rational r>0 with A*r<delta and p*r<1, with strict slack. Apply U2412's exact high compiler to W, NOT as a substitute for literal V. Actual H_W=exists v forall u exists z R_W with v=(physical one-sign circuit B, amplified shift generators). Matrix:
  validate physical circuit B, all legal widths, actual source, generators and clocks;
  u gives a shift-base seed and complete hypothetical adaptive answer transcripts for all shifted amplified W runs, plus B witness for every claimed-one answer;
  replay actual W, including t share reads at each decoded V read and all actual XOR/address routing;
  if any replay accepts or a claimed-one receipt fails: accept with dummy z;
  else z selects a reached claimed-zero share address and supplies a genuine B witness; accept iff that actual B evaluation accepts.
Mandatory failures reject, optional malformed universal encodings pass only after mandatory validation. U2412 pointwise first-difference proof applies verbatim to actual W. Amplify with O(n) independent seeds and common affine shifts as in U2412; one static proof P_B(j,k)=exists w B(j,k,w) is used for every transcript. All physical receipts, copies, root, generation, failed evaluations, replay and routing charged; f=kappa=alpha=r with arbitrarily small fixed slack. Family soundness holds for all malicious B. Any score>=2/3 physical eligible B gives a winning root.

Exact same-H low freezes v,u, performs actual deterministic replay/checks and, if not immediately accepting, evaluates OR of the paid explicit pinned-B SAT instances at all actual claimed-zero addresses. There are poly(n) such queries with full size M^(r+o(1)), not pointers. Common c empty. q=p*r with slack; e=max(delta,A*q) pays the actual U2184 padded first tape. Sound for ALL roots. U2260 therefore gives its ACTUAL fixed (L_W,complement H_W) progression of genuine FALSEs on which H_W has NO winning root, since low admission is exact. In particular no eligible one-sign circuit achieving >=2/3 exists there. Yet all the global marginal and entropy hypotheses in section 2 hold on every member of this progression, with a polylogarithmic exact marginal oracle. This is a decisive counterexample under the marked collapse premises to the proposed acquisition inference for arbitrary source-preserving PCPs. It is not a statement that the literal V is W.

Stronger tie to the original V progression: fix an original U2412 cap rho0 with A*rho0<delta and p*rho0<1, and its exact same-H low. Its actual U2260 progression lacks every eligible >=2/3 one-sign B for V. If a deterministic W proof B' has size M^(s+o(1)), hardwire t share indices and XOR outputs to obtain a deterministic V proof of size M^(s+o(1)); poly(n) overhead charged. For a one-sign W circuit, use the fixed ordinary pinned-Circuit-SAT evaluator compiled to an actual deterministic circuit on the variable address, with B' physically hardwired; evaluate all t pins and XOR. Size M^(a*s+o(1)) with complete encodings, not a free complement gate for nondeterministic proof semantics. Thus for a*s<rho0 no such W circuit exists on the ORIGINAL V progression either. This uses exactly V's original code progression, not an arbitrary easy slice. The reverse direction (embed V proof with zero dummy shares) is soft-linear and works even for one-sign representation. No assertion of equivalence at unchanged exponent for nondeterministic proof circuits without the paid evaluation.

END marked contradiction attempt. The actual literal V high H and exact same-H low remain unchanged. No full high coverage acquired. Do not infer collapse contradiction from distribution entropy. The finite masking theorem holds unconditionally; the ordinary source instantiation and diagnostic consequences use fixed evaluator/PCP premises. No unrestricted solver lower bound.

## 4. Positive repair and remaining edge
If an actual deterministic ordinary address-indexed sampler C(m,r,j,k) for mu_P is physically supplied with poly(n) seed width and full encoded size <=M^s, then fix ANY seed in its support (for a perfect-support distribution), hardwire it, and XOR its t outputs. This yields an actual deterministic V proof of size M^(s+o(1)), no SAT exponent. More generally if a joint sampler produces expected W score >=2/3, some seed produces that score, and the same conclusion holds. With s<rho0, A*rho0<delta, the literal H and its deterministic zero-witness low cover that source. This is a real sufficient transfer on the final V progression, but the joint sampler is exactly what low-order marginal access and low entropy do not supply. If the distribution is only known abstractly, indexing its support can be as expensive as indexing the hard proof. Do not conflate physical seed entropy with physical circuit encoding. Alternatively full-block conditional queries of this special mu_P can recover a single actual P(j), but require that higher-order source information and paid access; no general acquisition from collapse follows.

U2464 lattice rounding, U2465 capped affine row-space marginal access, and U2469 local Gibbs contraction assume additional structural and score conditions. The countertest does not refute them: W's actual full query scopes include whole share blocks, and their correct conditional distributions may carry exactly the missing parity information. Do not bound their full-scope correlation by the zero correlation of proper subsets. PIAC: this is a counterexample to replacing full adversarial continuation covers by low-order honest-proof marginals or low entropy. It does not bound the actual continuation classes F_i or produce an ordinary paid public-coin protocol. A compact deterministic joint sampler on a separately fixed PIAC bit PCP would give an ordinary one-round committed circuit proof and the already known conditional sampled exponent E(k)<=2s(k) (full circuit/transcript cost charged, polylog local verifier), crossing only if 2a_SAT*s(k)<k; no such sampler acquired. No nonuniform-to-uniform transfer claimed.

Next smallest target: derive actual compact joint address sampler, or a directly source-correct static proof, for one favorable literal U2412 V on its actual required FALSE progression; prove its full encoded exponent s<rho0. Low-order exact access, even globally extendible with perfect support and small entropy, cannot replace that premise generically. Audit: masking and decoding are elementary and can be applied in relativized settings where the verifier/evaluator premises hold; no bypass of relativization or algebrization or natural proofs demonstrated.

## 5. Finite tests (executed)
Python exhaustive independent masks for N,t=(2,2),(3,3),(2,4), all base tables, all proper-subset joint marginals of sizes 1..t-1, and all adaptive two-query address triples. 16 base cases, 784 parity checks (one per complete share table), 744 exact joint-marginal comparisons, 16,000 adaptive transcript comparisons; zero discrepancies. These tests use full independent masks; limited-independence reduction proved algebraically, not exhaustively tested. Reproduction:
```python
from itertools import product, combinations
from collections import Counter
cases=mt=pt=at=0
for N,t in [(2,2),(3,3),(2,4)]:
    for P in product((0,1),repeat=N):
        outs=[]
        for X in product((0,1),repeat=N*(t-1)):
            S=[]
            for j in range(N):
                b=X[j*(t-1):(j+1)*(t-1)]
                S.extend((*b,P[j]^(sum(b)%2)))
            def bit(j): return sum(S[j*t:(j+1)*t])%2
            assert all(bit(j)==P[j] for j in range(N)); pt+=1
            for a,i,k in product(range(N),repeat=3):
                x=bit(a); y=bit(k if x else i)
                assert (x,y)==(P[a],P[k if P[a] else i]); at+=1
            outs.append(S)
        for k in range(1,t):
            for J in combinations(range(N*t),k):
                c=Counter(tuple(s[j] for j in J) for s in outs)
                assert len(c)==2**k and set(c.values())=={len(outs)//2**k}
                mt+=1
        cases+=1
print(cases,pt,mt,at)
```
