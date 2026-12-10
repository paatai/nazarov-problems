# Paper audit 2: `paper/busemann-petty-5/` (N112), version 1

Independent auditor 2. The other auditor's report (`AUDIT_paper_1.md`) and folder (`code_audit1/`) were not read.

- Audited files: `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88` (identical to the file in source commit `83bd8d08`) and the working-tree `main.pdf` md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`. Both checksums were verified at the start and again at the end.
- Date: 2026-12-10 (UTC).
- Read: `main.tex` (all 546 lines), `STATUS.md`, `targets/busemann-petty-5-8/AUDIT.md` (coordinator's verdict), `NOTE.md`, `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `blind_statements_A.md`, all 15 scripts in `code/` and their outputs, and the cited sources listed in §4.
- Scratch: `paper/busemann-petty-5/code_audit2/` (own scripts and outputs) and `/tmp` (reruns of the paper's scripts and the build). Nothing was written to `code/`, `main.tex`, `main.pdf` or `STATUS.md`, and no build product was written to the repository. No version-control write operation was run.

## Verdict: PASS WITH FIXES

I found no mathematical error in any theorem, lemma, corollary or proof. Theorem A (with Lemma 2.2), Corollaries 2.6–2.10, Theorem B, Theorem C(a)–(e) and Proposition D were rederived. Lemma 2.2, identity (1.2), Remark 2.5, Corollary 2.7(b),(c) and Proposition D were also checked numerically by methods that share no code with the paper. Theorem B uses [AK15, Theorem 1] exactly as stated there (n ≥ 4, symmetric convex body of revolution, δ^e_{IK}(ε) = c_K ε² + O(ε³), c_K > 0), and the modulus used there is dilation-invariant, as the proof needs. The paper claims what the record supports: N112 stays open, there is no progress on N113 (the eighth problem), and Conjecture S is labelled as evidence only.

The required fixes concern one false sentence, attributions, the accuracy of quoted numbers, and one numerical claim that was not reproducible as written and is partly wrong. None of them changes a theorem.

- F1: a sentence about Banach–Mazur neighbourhoods of ellipsoids that is false for bodies (line 80);
- F2: a theorem number that the cited arXiv version does not have (line 80);
- F3: a typo in a variable name inside a proof (line 198);
- F4: a misattributed inequality in Martini–Mustafaev (line 230);
- F5: missing credit for the multipliers in Proposition D, which are in [ANRY21, §9], and for the spectral gap, computed in a 2026 paper (line 152, new bibitem);
- F6: the cylinder listed among the bodies "that are not of revolution" (line 454);
- F7: the R³ values of \(\bar\Psi(IK)\) for polytopes are biased upward by \(0.0014\) to \(0.0082\), far more than the stated control, because \(IK\) has conical points. Hence c₃ ≈ 0.67 and the exponent 0.613 are underestimates (corrected: 0.69 and 0.635). All margins stay positive (lines 454, 456, 156, 491);
- F8: "predicts the ratio" should be "predicts that the ratio is at most" (line 456);
- F9: five "at most" or "to within" bounds that are rounded down (lines 445, 448, 451, 462);
- F10: the sentence on the two stalled least-squares runs rests on a computation that was not kept, and its "local minimum" reading is wrong. I reproduced the follow-up: both runs reach the ball after restarts (lines 451, 483, 489).

## 1. Mathematics

Every proof was read line by line and rederived. The table lists what was checked and how. "Own script" means a script in `code_audit2/` that shares no code with `code/`.

| Item | How checked | Result |
|---|---|---|
| Notation (line 164), \(N_K(\xi)=F(K^\circ,\xi)\), one-sided derivatives of the gauge | [Sch14, Thm 1.7.2] applied to \(h_{K^\circ}\) | Correct |
| Lemma 2.2: \(A'(u;w)=\int\rho^n(\langle\xi,w\rangle\bar m_u-\frac12\lvert\langle\xi,w\rangle\rvert\omega_u)\,d\sigma_u\) | Own derivation (radial parametrization, dominated convergence with the Lipschitz bound \(1/r\)). Own script `kink_check.py`: tilted double cone \(\mathrm{conv}(D\cup\{\pm p\})\), \(p=(0.35,-0.2,1)\), with the closed-form gauge \(\lvert x_3\rvert+\lvert x'-x_3p'\rvert\), 40-digit quadrature with the kinks as breakpoints, Richardson-extrapolated one-sided difference quotients. At \(u=e_3\) every \(\xi\in S_u\) is a ridge point, \(\omega_u=2\), \(\bar m_u=-\langle\xi',p'\rangle\), so both terms are nonzero. | Agrees with the prediction \(-\pi\langle w,p'\rangle-4\lvert w\rvert\) to \(4.3\times10^{-13}\) for four directions \(w\). The kink \(A'(e_3;e_1)+A'(e_3;-e_1)=-8.0000000000\) (predicted \(-8\)). At a generic \(u\), \(A'(u;w)=-A'(u;-w)\) equals the formula to \(3.5\times10^{-14}\). |
| Theorem 2.4 / identity (1.2): \(F(K,u)=h u+\frac hA(\frac12Z_u-b_u)\) | Own derivation from Lemma 2.2, \(A=C/h\) and \(h'(u;w)=h_{F(K,u)}(w)\). Own script: (1.2) on the ellipsoid \(\mathrm{diag}(1,1.7,0.6)B^3\) (smooth, \(b_u\ne0\)); in the plane, where the proof also works with \(\sigma_u\) the counting measure on \(\{\pm\xi\}\), on the regular hexagon and three affine images (non-smooth solutions of the planar (BP5)); the square as a negative control | Ellipsoid \(5.6\times10^{-14}\); hexagon and affine images reproduce every edge to \(\le8.9\times10^{-16}\); the square (not a solution) misses by \(1.0\), as it must |
| Theorem 2.4, last paragraph: \(Z_u\) strictly convex and \((n-1)\)-dimensional | Own derivation | Correct; line 198 has the typo \(v\mapsto\) for \(t\mapsto\) (F3) |
| Remark 2.5 (cube) | Own script: exact section areas by clipping vs \((4-\lvert\varepsilon\rvert)\sqrt{2+\varepsilon^2}\); one-sided slopes; \(h_{Z_{e_3}}(e_1)\) | Closed form to \(1.8\times10^{-15}\); slopes \(-2.0000000\) on both sides; \(h_Z=4\) |
| Theorem A(i)–(iii), Corollaries 2.6 and 2.9 | Own derivation | Correct |
| Corollary 2.7(a),(d),(e) | Own derivation | Correct; for (d), the \(\ell_{3/2}\) example needs the classical fact that the 3-dimensional \(\ell_{3/2}\)-ball is not a zonoid (S6) |
| Corollary 2.7(b), new proof | Complete own check: for \(w\in H\) with \(F(B,w)=\{b\}\) and \(s=(h_B(w)-\langle w,p\rangle)/\langle p,\nu\rangle\), the functional \(\langle w+s\nu,\cdot\rangle\) equals \(h_B(w)\) exactly at \(b\) and \(p\) on \(B\cup\{\pm p\}\), and its value at \(-p\) is \(-h_B(w)<h_B(w)\). Own script: brute-force maximization over a dense sample of a random double cone | Correct: \(F(K,w+s\nu)=[p,b]\). One such \(w\) suffices; "almost every" needs Rademacher's theorem besides [Sch14, Cor 1.7.3] (S7) |
| Corollary 2.7(c), new proof | Complete own check: \(P_H\vert_{v^\perp}\) has kernel \(v^\perp\cap\mathbb R\nu=\{0\}\) because \(\langle\nu,v\rangle\ne0\), so it is a bijection onto \(H\); for \(u\in v^\perp\), \(F(K,u)=F(B,u)+[-v,v]\). Own script: brute force on a random cylinder | Correct: \(b+[-v,v]\) is a 1-dimensional face |
| Remark 2.8 (Brunn) | Own derivation; MM12 checked (§4) | Mathematics correct; attribution of the inequality is wrong (F4) |
| Corollary 2.10, including \(r_F=\frac4\pi Z\tan\nu_0\) | Own derivation: \(\omega_{e_3}=2\tan\nu_0/R\), \(h_{Z_{e_3}}=R^3\cdot\frac{2\tan\nu_0}R\cdot4\), then (1.2) | Correct |
| Lemma 3.1 with (3.2), the reduction (3.3), Lemma 3.4 (Birkhoff pairing), Lemma 3.5 (even \(n\)), Proposition 3.7, Lemma 3.8 (R⁴: \(H(s)G(s)=ZR^3s\), (3.9)) | Own derivations; (3.2) also enters my Proposition D check below, which matches to \(2.4\times10^{-9}\) | Correct |
| Theorem B | Proof via Corollary 2.10 and [AK15, Theorem 1]. Checked against the AK15 text: Theorem 1 covers symmetric convex bodies of revolution in \(\mathbb R^n\), \(n\ge4\), and gives \(\delta^e_{IK}(\varepsilon)=c_K\varepsilon^2+O(\varepsilon^3)\), \(c_K>0\) (Definition 2: \(x-y\) parallel to the axis). AK15 notes that this modulus is invariant under dilations along the axis and its orthogonal complement. A band in \(\partial K^\circ\) gives \(\delta^e_{K^\circ}(\varepsilon)=0\) for small \(\varepsilon\), and \(IK=CK^\circ\) | Correct, hypotheses met. AK15 Remark 1: the theorem fails in general for \(n=3\) (S9) |
| Theorem C(a),(b) | Own derivation of the expansions and of Lemma 3.10 (curvature) | Correct; (b) allows a flat point at the pole, as stated |
| Lemma 3.11 (triangularity), Lemma 3.12 (relations (i)\(_k\), (ii)\(_k\)) | Own derivation of the coefficients \(\frac{3ZR^{2k+2}}{2k+1}a_k\), \(R^3r_p^{2k}b_k\), \(ZR^2r_e^{2k}a_k\), \(-\frac{3RZ^{2k}}{2k}b_{k-1}\) and of which coefficients enter the right-hand sides | Correct. The right-hand sides also depend on \(R\) and \(Z\), so "do not depend on \(K\)" (line 396) is loose (S5) |
| Theorem C(c),(d) | Triangular solve with pivots \(ZR^2r_e^{2k}\), \(R^3r_p^{2k}\); comparison with \(E_{R,Z}\); analytic continuation | Correct |
| Theorem C(e) (Radon meridian) | Own derivation. On the meridian the planar (BP5) is \(2H(s)g(s)^{1/3}=c\); with (3.9), \(G'=\kappa G^3s^{-3}\), so \(G^{-2}=\kappa s^{-2}+c_2\), \(g=\kappa(\kappa+c_2s^2)^{-3/2}\), \(\rho^{-2}=\kappa^{1/3}\sin^2\psi+\kappa^{-2/3}(\kappa+c_2)\cos^2\psi\) | Correct. "Radon meridian" is defined in (e) as a meridian satisfying the planar (BP5), consistently with line 78 and [Day47]. The proof is a direct integration and does not use (a)–(d), so the abstract's "Consequently" is loose for this case (S4) |
| Remark 3.13 (why the method stops) | Read; item (2) is labelled as a formal count | Consistent; no claim beyond a heuristic |
| Proposition D | Own derivation: second variation of \(\Psi\), Funk–Hecke, \(\lambda_k=(-1)^{k/2}\frac{(k-1)!!}{(n-1)(n+1)\cdots(n+k-3)}\), \((n-1)\lambda_2=-1\), \((n-1)\lambda_4=\frac3{n+1}\), \(\lvert\lambda_{k+2}/\lambda_k\rvert=\frac{k+1}{n+k-1}\). Own script `propD_check.py` (different method, below) | Correct. The multipliers and their bound are in [ANRY21, §9]; credit is missing (F5) |
| §4, consequences of Conjecture S | \(\Psi(CK^\circ)=\Psi(K)\); \(\Psi(K)\le\Psi(IK)\le\Psi(I^2K)=\Psi(K)\), using Busemann's theorem for the convexity of \(IK\) | Correct, including the restriction to convex bodies |
| Remark 4.1 (BP8) | Logic of (a)–(c) checked; sources in §4 | Correct; each fact is labelled "known in substance" |
| §6, linearized Lemma F | Own derivation: the linearization of (BP5) at the ball is \(f+(n-1)\mathcal Rf=\text{const}\), that is \((1+(n-1)\lambda_k)f_k=0\) for even \(k\ge2\), so only degrees 0 and 2 survive | The conclusion is correct. The sketched ODE argument is not proved in the paper, but the multiplier argument proves the claim directly (S8) |

**Independent check of Proposition D (`code_audit2/propD_check.py`, output `propD_check.txt`).** The paper's check (`r6_check.py`) differentiates the formal harmonic expansion. Mine computes actual volumes instead, for zonal \(\varphi=\sum a_kP_k^{(n)}\) and \(\rho=1+\varepsilon\varphi\):

- \(\operatorname{vol}K\) by Gauss–Jacobi quadrature of \(\rho^n\);
- \(h_K\) by Newton's method in the meridian plane, then \(\operatorname{vol}K^\circ\) from \(\langle h_K^{-n}\rangle\);
- \(\rho_{IK}\) from the section formula (3.2), then \(\operatorname{vol}IK\) and \(\operatorname{vol}(IK)^\circ\) the same way.

The \(\varepsilon^2\) coefficients were fitted from even parts at \(\varepsilon=\pm0.002,\dots,\pm0.012\) for \(n=3,4,5,6\), with \(\varphi\in\{P_4,P_6,P_8,\ 0.7+0.5P_2+P_4-0.6P_6\}\). The mixed case includes degree 0 and degree 2 parts, which tests both the absence of cross terms and the cancellation of degree 2.

- All 16 cases agree with \(-\sum q_k\|\varphi_k\|^2\) and \(-\sum q_k(n-1)^2\lambda_k^2\|\varphi_k\|^2\) to relative \(2.4\times10^{-9}\). For example, \(n=3\), \(P_4\) gives \(-2.33333333\) and \(-1.31250000\); \(P_6\) gives \(-4.15384615\) and \(-1.62259615\).
- The closed form of \(\lambda_k\) agrees with Gegenbauer values for \(n\le30\) and even \(k\le200\) to \(3.1\times10^{-13}\). The bound \((n-1)\lvert\lambda_k\rvert\le\frac3{n+1}\) and \(q_k>0\) hold for all even \(k\ge4\) in that range.

The paper's quoted values in §5.6 (\(-2.3333,-1.3124\) and \(-4.1532,-1.6225\)) are consistent with this, to their stated accuracy.

## 2. Numerics

### 2.1 Reruns of the paper's scripts

I copied `code/` to `/tmp/a2run` (with an untouched second copy for comparison) and reran all 14 scripts there (the fifteenth, `rev_tools.py`, is a module), single-threaded (`OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=1`) and at low priority. The timestamps confirm that every output was regenerated, not copied. Each was compared byte for byte with the stored file:

- **Identical, every one:** `test_rev.txt`/`.json`, `kink_formula_check.txt`, `jet_recursion_check.txt`, `r1_check.txt`, `r3_reduction_check.txt`, `r4_jets.txt`, `r6_check.txt`, `santalo_random.txt`/`.json`, `santalo_3d.txt`/`.json`, `newton_rev.txt`/`.json`, `lyapunov_test.txt`/`.json`, `rev_iterate_3_4.txt`, `rev_iterate_3.0_4.0.json`, `deficit_ratio_check.txt` and `writer_checks.txt`.
- **Run times** under heavy load from other processes on the machine (load average about 38 on 8 cores): `rev_iterate.py` 635 s, `newton_rev.py` 138 s, `r4_jets.py` 2180 s. These are compatible with §7's "about 10" and "about 11 minutes" on an unloaded machine.

### 2.2 Quoted numbers

Every number in §5 was traced to a stored output and, where marked, recomputed independently.

| Place | Quoted | Stored or recomputed | Status |
|---|---|---|---|
| §5.1, line 445 | ellipsoid residual "at most \(1.0\times10^{-7}\)" | maximum \(1.014\times10^{-7}\) (\(n=5\), semi-axes \((2,\frac12)\)) | rounded down (F9) |
| §5.1 | cylinder \(3\times10^{-9}\), \(3.3\times10^{-6}\); \(T\) to \(7.7\times10^{-8}\) | \(2.956\times10^{-9}\), \(3.272\times10^{-6}\), \(7.711\times10^{-8}\) | correct |
| §5.2, line 448 | 30 runs converge; residual after 40 steps "at most \(4.0\times10^{-6}\)" (\(n=3\)), "\(7.0\times10^{-10}\)" (\(n=4\)) | all 30 converge; maxima \(4.005\times10^{-6}\) and \(7.046\times10^{-10}\) (double cone) | rounded down (F9) |
| §5.2 | convexity test fails at step 0 for seven bodies in each dimension; rate \(0.23\)–\(0.24\) and \(0.078\) per five steps | stored outputs; own check of \((3/4)^5=0.237\), \((3/5)^5=0.078\) | correct |
| §5.3, line 451 | 28 of 30 reach the ball "with residual at most \(4.4\times10^{-16}\)"; others \(6.7\times10^{-3}\), \(8.1\times10^{-3}\) | maximum \(4.441\times10^{-16}\); \(6.666\times10^{-3}\), \(8.085\times10^{-3}\) | first bound rounded down (F9); restart sentence: §2.4 and F10 |
| §5.4, line 454 | 256 cases, 252 distinct; 271 cases, 266 distinct | recounted from `santalo_random.json`, `lyapunov_test.json`, `santalo_3d.json` | correct |
| §5.4 | smallest margin \(3.8\times10^{-7}\), deficit \(4.5\times10^{-7}\) (band, \(\R^3\)); ellipsoids \(\le5.2\times10^{-9}\) | own code: \(3.815690\times10^{-7}\), \(4.512494\times10^{-7}\) (§2.3) | correct, and well above the numerical error |
| §5.4 | 15 bodies in \(\R^3\) "that are not of revolution" | the list includes the cylinder | wording (F6) |
| §5.4 | cube \(0.8103\), octahedron \(0.7372\), cuboctahedron \(0.8627\), prism \(0.8702\), random polytopes; "ball and an ellipsoid reproduced to \(2.1\times10^{-4}\)" | reproduced by the stored code, but the polytope values are biased upward by \(0.0014\)–\(0.0082\) (§2.3) | inaccurate (F7) |
| §5.4 | \(\ell_p\) values; cylinder \(0.8964\), agreeing with the revolution code to \(1.4\times10^{-4}\); all margins exceed \(0.019\) | stored; own cylinder value \(0.89624934\) (closed-form section function) | correct |
| §5.4, line 456 | deficit ratios \(0.601,0.392,0.282,0.216\) for bodies of revolution | `deficit_ratio_check.txt` | correct |
| §5.4, line 456 | largest ratio \(0.670\) (octahedron), \(c_3\approx0.67\); exponent at most \(0.613\) | corrected values \(0.691\) and \(0.635\) (§2.3) | inaccurate (F7) |
| §5.4, line 456 | "predicts the ratio \(9/(n+1)^2\)"; \(0.5625,0.36,0.25,0.184\) | values correct; Proposition D gives only an upper bound for the limit of the ratio | wording (F8) |
| §5.5 | \(1+1.92\times10^{-4}\), \(1+3.04\times10^{-4}\), \(1+4.1\times10^{-4}\) | own code: \(1.9225\), \(3.0433\), \(4.1045\) (\(\times10^{-4}\)) | correct |
| §5.6, line 462 | Lemma 2.2 "to within \(10^{-4}\)" on polytopes; "about \(2\times10^{-5}\) relative" | `kink_formula_check.txt`: one-sided derivatives differ by up to \(1.13\times10^{-4}\), kink sums by up to \(1.91\times10^{-4}\) (random polytope 0) | rounded down (F9) |
| §5.6 | (3.3) for \(E_{1.3,0.7}\) to \(10^{-9}\); jet recursion; Proposition D values | stored outputs, reruns identical; Proposition D independently (§1) | correct |

### 2.3 Independent checks (code in `code_audit2/`)

**The smallest margin.** `santalo_check.py`, part (i), treats the band \(\rho=1+\varepsilon e^{-(\cos\psi/w)^2}\), \(\varepsilon=2\times10^{-4}\), \(w=0.08\). It computes volumes by Gauss–Jacobi rules on the analytic radial function, support functions by Newton's method, and \(\rho_{IK}\) by the section integral (3.2), all from scratch.

- With \(m=800\), \(1600\), \(3200\) nodes, the margin \(\bar\Psi(IK)-\bar\Psi(K)\) is \(3.815690\times10^{-7}\) for \(n=3\), and the change from \(m=1600\) to \(m=3200\) is \(1.1\times10^{-16}\). For \(n=4\) it is \(7.255206\times10^{-7}\).
- The second-order prediction of Proposition D, from the Gegenbauer coefficients of \(e^{-(t/w)^2}\), gives \(3.823\times10^{-7}\) and \(7.263\times10^{-7}\). The difference is of the expected third order.
- The paper's code gives \(3.815\times10^{-7}\) and \(7.255\times10^{-7}\).

So the margin \(3.8\times10^{-7}\) exceeds the numerical error, which is at most \(10^{-15}\) in my computation, by eight orders of magnitude. It is a property of the body, not of the discretization.

**Polytopes in \(\R^3\): a grid bias (F7).** `santalo_3d.py` computes \(h_{IK}\) as a discrete maximum of \(\langle u,\rho_{IK}(t)t\rangle\) over a Fibonacci grid of \(40000\) directions \(t\). By Lemma 2.2, for a polytope the section function has a kink exactly at the directions \(u\) whose hyperplane \(u^\perp\) contains an edge. These are \(u=\pm a\times b/\lvert a\times b\rvert\) for the edges \([a,b]\): for the cube the 12 directions \((\pm1,\pm1,0)/\sqrt2\) and their permutations, for the octahedron \(\pm e_i\).

At these directions \(\rho_{IK}\) has a corner, so \(IK\) has a conical point and \(h_{IK}\) is not differentiable on a whole cap of directions. A discrete maximum then misses the support function by an amount of order of the grid spacing, not its square, and in the direction that inflates \(\operatorname{vol}((IK)^\circ)\). The ball and the ellipsoid have no conical points, so the control "\(2.1\times10^{-4}\)" does not bound this error. Two checks:

- *The paper's own routines, refined* (`santalo3d_refine.py`, part a; outputs `santalo3d_refine_a_*.txt`). Same quadrature (\(6000\) points); the grid for \(h_{IK}\) has \(40000\), \(160000\), \(640000\) points. Cube: \(0.81033\to0.80819\to0.80708\). Octahedron: \(0.73721\to0.73280\to0.73081\). The distance to the values below halves at each step, which is first-order convergence. The \(40000\)-point values are exactly the paper's.
- *An inner hull method with the conical points* (`santalo3d_refine.py`, part b, and `santalo3d_polytopes.py`). Exact section areas (the plane through the origin cut against the edges); the convex hull \(P_m\) of the points \(A(\xi)\xi\) for \(\xi\) on rotated cube-sphere grids with \(N=64,128,256\), together with the directions \(\pm a\times b/\lvert a\times b\rvert\); \(\Psi(P_m)=\operatorname{vol}(P_m)\operatorname{vol}(P_m^\circ)\) by exact hull volumes; Richardson extrapolation in \(N^{-2}\). The random polytopes are regenerated with the paper's seed and call order, and the exact \(\bar\Psi(K)\) agree with the paper's values to \(3.5\times10^{-4}\). Cube: \(0.806159,0.806205,0.806216\); extrapolations \(0.806220\), \(0.806220\). Octahedron: \(0.728929,0.728985,0.728999\); extrapolations \(0.729004\), \(0.729004\). Without the conical points the same method converges only at first order (part (iii) of `santalo_check.txt`; superseded).

All ten polytopes of `santalo_3d.py` (`santalo3d_polytopes.txt`; the extrapolation uses \(N=128,256\)):

| Polytope | \(\bar\Psi(K)\) (exact) | \(\bar\Psi(IK)\) corrected | paper | bias of paper | margin | deficit ratio (paper) | exponent (paper) |
|---|---|---|---|---|---|---|---|
| cube | 0.60793 | 0.80622 | 0.81033 | +0.0041 | 0.198 | 0.494 (0.484) | 0.433 (0.423) |
| octahedron | 0.60793 | 0.72900 | 0.73721 | +0.0082 | 0.121 | **0.691** (0.670) | **0.635** (0.613) |
| cuboctahedron | 0.75991 | 0.85754 | 0.86272 | +0.0052 | 0.098 | 0.593 (0.572) | 0.560 (0.538) |
| hexagonal prism | 0.68392 | 0.86888 | 0.87024 | +0.0014 | 0.185 | 0.415 (0.411) | 0.370 (0.366) |
| random polytope 0 | 0.70349 | 0.86810 | 0.87038 | +0.0023 | 0.165 | 0.445 (0.437) | 0.402 (0.395) |
| random polytope 1 | 0.65455 | 0.78313 | 0.78762 | +0.0045 | 0.129 | 0.628 (0.615) | 0.577 (0.563) |
| random polytope 2 | 0.66634 | 0.81504 | 0.81829 | +0.0033 | 0.149 | 0.554 (0.545) | 0.504 (0.494) |
| random polytope 3 | 0.67837 | 0.85171 | 0.85527 | +0.0036 | 0.173 | 0.461 (0.450) | 0.414 (0.403) |
| random polytope 4 | 0.64477 | 0.79477 | 0.80192 | +0.0071 | 0.150 | 0.578 (0.558) | 0.523 (0.503) |
| random polytope 5 | 0.68767 | 0.85161 | 0.85585 | +0.0042 | 0.164 | 0.475 (0.462) | 0.429 (0.416) |

For the cube, the octahedron, the cuboctahedron, the prism and random polytope 4 the three grids show clean second-order convergence; the two extrapolations agree to \(2\times10^{-6}\). For the other five random polytopes the convergence is slower, and the two extrapolations differ by \(1.1\times10^{-5}\) to \(1.5\times10^{-4}\). For the slowest, random polytope 1, a separate run at \(N=512\) (`santalo3d_polytopes_fine_random_polytope_1.txt`) gives \(0.783128\). Richardson extrapolation from \(N=256,512\) gives \(0.78311\), within \(2\times10^{-5}\) of the tabulated value. So the corrected values are accurate to about \(10^{-4}\), far below the bias. Every bias is upward, as predicted.

So the margins for polytopes in \(\R^3\) stay at least \(0.097\), and Conjecture S is unaffected. But the extremal statistics move:

- the largest deficit ratio in the \(\R^3\) sample is \(0.691\) (octahedron), not \(0.670\), so "\(c_3\approx0.67\)" should be "\(c_3\approx0.69\)";
- the largest exponent is \(0.635\), not \(0.613\).

The other bodies of the \(\R^3\) list have no such conical points. The \(\ell_p\)-balls (\(p>1\)) are \(C^1\), so \(\omega_u=0\) and \(A\) is differentiable by Lemma 2.2. For the cylinder, a plane through the origin meets each rim circle in at most two points, so \(\sigma_u\{\omega_u>0\}=0\) for every \(u\). For the cylinder my value \(0.89624934\) is \(1.5\times10^{-4}\) below the paper's 3-d value, consistent with the stated control. I did not recompute the \(\ell_p\) values.

### 2.4 The least-squares restarts (`ls_restart.py`, output `ls_restart.txt`)

The paper says the follow-up for the two stalled Levenberg–Marquardt runs was not kept and not rerun (lines 451 and 483). I reproduced it from the stored end points in `newton_rev.json`, using the paper's own residual, its parametrization and its map \(T\) (imported from `code/`), with restarts of 600 evaluations each.

- **\(n=3\), trial 7** (stored residual \(6.666\times10^{-3}\), distance to the ellipse \(3.04\times10^{-2}\), \(\min(h+h'')=-2.8\times10^{-4}\)). The first restart reaches the ball (residual \(2.2\times10^{-16}\)) after 57 evaluations. This confirms "reaches the ball after a restart".
- **\(n=4\), trial 5** (stored residual \(8.085\times10^{-3}\), \(\min(h+h'')=+4.2\times10^{-8}\), so on the boundary of the convexity constraint, as stated). The first restart decreases the residual to \(7.549\times10^{-3}\) in 600 evaluations. The second reaches the ball (\(1.1\times10^{-16}\)) after 47 evaluations. A single run of 6000 evaluations from the stored point, without restarts, ends at \(5.418\times10^{-3}\), still on the constraint (\(\min(h+h'')=1.5\times10^{-7}\)). It is still decreasing slowly there.
- **\(T\) from the stored end points.** Forty steps of \(T\), from the convex bodies defined by the two stored end points, reach the ball. For \(n=3\) the residual goes from \(6.7\times10^{-3}\) to \(3.4\times10^{-8}\), and for \(n=4\) from \(8.1\times10^{-3}\) to \(8.9\times10^{-12}\). This confirms "the convex body it defines is iterated to the ball by \(T\)".

So the second stalled run is not a local minimum of the penalized problem; it is a slow stretch of the iteration along the constraint. The sentence "it was read as a local minimum of the penalized problem" is therefore wrong, and the rest of the description can now be stated as reproduced (F10).

## 3. Claims against the verified record

The record is `targets/busemann-petty-5-8/AUDIT.md`: the coordinator's verdict of 2026-12-09, "N112 → PARTIAL (modest)", "N113 (BP8): no progress claimed".

- **N112 is not claimed solved.** The abstract says "It is open", §6 ends with "The fifth Busemann–Petty problem remains open in every dimension \(n\ge3\)", and the abstract and introduction state only the partial results (faces; strict convexity for bodies of revolution, \(n\ge4\); the \(\R^4\) results; the formal expansion). This is consistent with PARTIAL (modest).
- **No progress on N113.** Remark 4.1 says the BP8 facts are "known in substance, and we do not count them as progress on that problem", and §1.4 says "we claim no progress on that problem". The three statements are exactly the record's (regularity; BP5 and BP8 imply an ellipsoid; \(K\) and \(K^\circ\) both BP5 imply an ellipsoid).
- **Conjecture S is evidence only.** It is stated as a conjecture, the numerical support carries \numerical\ (lines 149, 442), and the record's count "271/271" matches line 454. Proposition D is labelled formal (`\formal`), and the paragraph after it says that no local monotonicity follows.
- **Labels.** "New as far as we can tell" (line 154) covers exactly the items the record lists as new, in the paper's numbering: Lemma 2.2 (labelled elementary), Theorem A apart from the credited exclusions, Corollaries 2.9 (elementary) and 2.10, Lemmas 3.4 and 3.5, Proposition 3.7, Theorem B as a combination with [AK15], Theorem C, Proposition D and Conjecture S. "Known in substance" covers the cylinder argument, the key step of Theorem B, and Remark 4.1, as in the record.
- **Required fixes from the record.** These are present:
  - the attributions (lines 84 and 152);
  - \(c_3\) (line 456, but see F7);
  - Conjecture S implies the MSY theorem only for convex bodies (line 435);
  - Marini–De Philippis (Remark 4.1(b));
  - the redundant positive-curvature hypothesis (Theorem C(c)).

  I found no gap in the proofs (§1), and that check includes the places of the hostile audit's three one-line gaps.
- **Two changes to the record follow from this audit.** First, the value of \(c_3\): the record's correction "0.62 should be 0.67" is itself an underestimate; the corrected sample value is \(0.69\) (F7). Second, the multipliers in Proposition D are in [ANRY21, §9] (F5). The novelty of the second-order expansion of \(\Psi\) is not affected.

## 4. Literature

| Source | Checked against | Result |
|---|---|---|
| ANRY21 | arXiv:2101.08384 (source in `data/src/P130/`) | §1: Problem 5, \(GL(n)\)-invariance, the planar Radon curves, and the main theorem, which is **unnumbered** ("Theorem."). §2: the original formulation and BP8. §9: the operator \(\mathfrak M\), \(Z_m\mapsto-(n-1)\mathcal RZ_m\) for even \(m\ge4\), "a strong contraction". The published version could not be opened, so "Theorem 1" (line 80) is unsupported (F2), and the §9 multipliers are not credited (F5). Bibliographic entry correct (checked against the publisher's DOI metadata). |
| ANRY23 | bibliographic record | entry correct; §5 locator not checked (book chapter not accessible) |
| AK15 | arXiv:1304.3359 | Theorem 1: for a symmetric convex body of revolution in \(\R^n\), \(n\ge4\), \(\delta^e_{IK}(\varepsilon)=c_K\varepsilon^2+O(\varepsilon^3)\), \(c_K>0\), as used in lines 86, 152, 324. Remark 1: false in general for \(n=3\) (S9). Entry correct. |
| MM12 | full text | Theorem 8 (double cones, Busemann isoperimetrix) follows from inequality (3), \(\lambda(K)\le\lambda_{d-1}(K\cap u^\perp)\lambda_1(K\vert l_u)\le d\lambda(K)\), whose left-hand equality case is the cylinder. This matches lines 84, 152, 218, and line 230's "inequality (3)". Theorem 3 (cylinders, Holmes–Thompson) follows from inequality (2), \(\lambda(K)\le\lambda_{d-1}(K\vert u^\perp)\lambda_1(K,u)\le d\lambda(K)\), which uses projections and maximal chords, not sections (F4). Entry correct. |
| Campi 1999 | published abstract (Mathematika 46) | "no origin-symmetric convex polyhedron in \(\R^3\) is the intersection body of a star body": matches line 84 |
| Zhang 1999 | published abstract | "no origin-symmetric convex polytope in \(\R^n\) (\(n>3\)) is the intersection body of a star body": matches line 84 |
| KYZ11 | arXiv:1006.1546 | The question whether \(IK\) is always closer to the ball, and the negative answer for \(p\)-convex bodies, \(p<1\), in large dimension, is Theorem 5 of the arXiv version. The published numbering was not accessible. The entry is correct but has neither issue number nor DOI (S1). |
| MSY25 | arXiv:2408.08171 | Theorem 1.1: \(I^2K=cK\) iff \(K\) is a centred ellipsoid, for star bodies and \(n\ge3\). Corollary 1.2 (\(IK=cK\) iff centred ball) is deduced there from Theorem 1.1 by passing to \(I^2\), so "this is the step used in [MSY25, Corollary 1.2]" (Remark 4.1(c)) is accurate. MSY25 also mention Gardner's Open Problem 8.7, consistent with "see also [Gar26, Problem 8.7]". The §9.2 quotation on line 74 omits its opening words (S3). Entry correct. |
| MdP14 | journal text | Theorem 1.1: if \(K\) has a curvature function \(f_K=c_Kh_K^{-N-1}\), then \(K\) is an ellipsoid, with no regularity assumed; Petty had \(C^2\) bodies or bodies of revolution. This matches Remark 4.1(b). Entry correct. |
| FNRZ11 | arXiv:1003.4056 | local attractor: matches line 82 |
| Gar26 | not accessible (the update file could not be fetched) | "Problem 8.7" unverified; it is only a "see also" |
| Spektor, arXiv:2607.09412 (July 2026; not cited) | full text | The linearization of \(I\) at the ball has multipliers \((n-1)\mu_d\) (Funk multipliers, the paper's \((n-1)\lambda_k\)). \(I^2\) has multipliers \(\sigma_d=((n-1)\mu_d)^2\), with \(\sigma_4=9/(n+1)^2\) and gap \((n-2)(n+4)/(n+1)^2\). No statement on the volume product. Proposition D's multiplier bound and the ratio \(9/(n+1)^2\) of line 456 are this computation (F5). |

**KYZ11, exact entry.** J. Kim, V. Yaskin and A. Zvavitch, *The geometry of p-convex intersection bodies*, Adv. Math. **226** (2011), no. 6, 5320–5337; doi:10.1016/j.aim.2011.01.011; arXiv:1006.1546. The paper's entry (line 528) has the correct authors, title, journal, volume, year and pages. For completeness, S1 gives the replacement with the issue number and the arXiv number.

## 5. Build and formalities

- **Build.** I built a fresh copy of `main.tex` in `/tmp/a2build2` with four passes of `pdflatex -interaction=nonstopmode -halt-on-error`. All four passes exit with code 0. The result has 14 pages, with no warnings, no undefined references or citations, no overfull or underfull boxes, and no "??" in the text. The text extracted from the fresh build agrees with the text of the committed `main.pdf`, so `main.pdf` is current.
- **Metadata.** The PDF metadata give Author "Curated by Paata Ivanisvili", Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", and empty Creator and Producer. The author line in the PDF reads "Curated by Paata Ivanisvili".
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents."
- **Names, e-mails, affiliations.** `main.tex`, the PDF text and `code/` contain no e-mail address, no affiliation, and no other company, product or tool name, apart from the acknowledgment and ordinary library imports in the scripts.
- **The repository.** No build product was written into the repository. `code/` and `code_audit2/` contain no `__pycache__`.

## Required fixes

Each fix gives the line of `main.tex`, the problem, the old text (unique in `main.tex`) and the new text. Fixes F7 and F10 also need a coordinator decision on scripts; see the end of this report.

There are 30 old strings: 21 in F1–F10 and 9 in the suggestions. All of them occur exactly once in `main.tex`, and none of the new strings occurs. Three scratch copies in `/tmp` were built with four passes each:

- all 30 replacements applied;
- F1–F10 only;
- F1–F9 with the minimal deletion for F10.

Each builds cleanly: exit code 0, 14 pages, no warnings, no undefined references, no overfull or underfull boxes, and no "??".

**F1.** Line 80 (§1.2, "Near the ball"). For bodies the sentence is false. The Banach–Mazur distance between two ellipsoids is 1, so every Banach–Mazur neighbourhood of an ellipsoid contains all other ellipsoids, and these are solutions. Read for \(GL(n)\)-classes, all ellipsoids are one point, and the sentence only restates the theorem. The intended statement is that the ellipsoids are the only solutions in that neighbourhood.

Old:
```tex
By $GL(n)$-invariance every ellipsoid has a Banach--Mazur neighbourhood that contains no other solution.
```
New:
```tex
Since the Banach--Mazur distance is invariant under $GL(n)$, this neighbourhood contains every ellipsoid, and the ellipsoids are the only solutions in it.
```

**F2.** Line 80. The main theorem of arXiv:2101.08384, which the bibliographic entry cites, is unnumbered ("Theorem.", in §1). The published version could not be checked. The section locator is correct for both versions, and line 58 already uses it.

Old:
```tex
is an ellipsoid \cite[Theorem~1]{ANRY21};
```
New:
```tex
is an ellipsoid \cite[\S1]{ANRY21};
```

**F3.** Line 198 (proof of Theorem 2.4, last paragraph). The variable of the map is \(t\), not \(v\).

Old:
```tex
Moreover $v\mapsto|\langle\xi,w+tv\rangle|$ is differentiable at $t=0$
```
New:
```tex
Moreover $t\mapsto|\langle\xi,w+tv\rangle|$ is differentiable at $t=0$
```

**F4.** Line 230 (Remark 2.8). [MM12, Theorem 3] (cylinders, Holmes–Thompson isoperimetrix) is derived from inequality (2) of MM12, \(\lambda(K)\le\lambda_{d-1}(K\vert u^\perp)\lambda_1(K,u)\le d\lambda(K)\), which is about projections and maximal chords. It is not derived from the section inequality (3) that the remark proves. Inequality (3) is what MM12 use for double cones (Theorem 8).

Old:
```tex
Martini and Mustafaev use the same inequality for the Holmes--Thompson isoperimetrix \cite[Theorem~3]{MM12}.
```
New:
```tex
For the Holmes--Thompson isoperimetrix, Martini and Mustafaev exclude cylinders with the analogous inequality for projections and maximal chords \cite[inequality~(2) and Theorem~3]{MM12}.
```

**F5.** Line 152 (§1.4) and the bibliography (line 542). Proposition D is claimed new (line 154). Its spectral input is not:

- the multipliers \(-(n-1)\lambda_k\) on even harmonics of degree \(k\ge4\), with the explicit formula of the paper, are the operator \(\mathfrak M\) of [ANRY21, §9], shown there to be a strong contraction;
- the resulting gap \(1-9/(n+1)^2=(n-2)(n+4)/(n+1)^2\) of the linearization of \(I^2\) at the ball, which is also the ratio \(9/(n+1)^2\) on line 456, is computed in Spektor, arXiv:2607.09412 (July 2026).

The second-order expansion of the volume product appears in neither and stays new. The credit belongs where the other credits are.

Old:
```tex
The question answered numerically in \S\ref{sec:numbm} is from \cite{KYZ11}.
```
New:
```tex
The question answered numerically in \S\ref{sec:numbm} is from \cite{KYZ11}. The multipliers $-(n-1)\lambda_k$ in Proposition~\ref{propD} are those of the linearization of \eqref{eq:bp5} at the ball in \cite[\S9]{ANRY21}, where they are shown to define a strong contraction on the even harmonics of degree at least $4$, and the resulting spectral gap $1-9/(n+1)^2=(n-2)(n+4)/(n+1)^2$ of the linearization of $I^2$ at the ball is computed in \cite{Spe26}; what Proposition~\ref{propD} adds is the second-order expansion of the volume product.
```
Old:
```tex
\bibitem[Zha99]{Zha99}
```
New:
```tex
\bibitem[Spe26]{Spe26} S.~Spektor, \emph{Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy}, arXiv:2607.09412 (2026).

\bibitem[Zha99]{Zha99}
```

**F6.** Line 454 (§5.4). The list of "15 bodies in \(\R^3\) that are not of revolution" includes the cylinder, which is of revolution. The same sentence compares it with the computation for bodies of revolution, and the count 266 depends on it.

Old:
```tex
For $15$ bodies in $\R^3$ that are not of revolution, computed on spherical Fibonacci grids,
```
New:
```tex
For $15$ bodies in $\R^3$, all but the cylinder not of revolution, computed on spherical Fibonacci grids,
```

**F7.** Lines 454, 456 and 156, and the list of scripts (line 491). For polytopes, the values of \(\bar\Psi(IK)\) are biased upward by \(0.0014\) to \(0.0082\), much more than the stated control \(2.1\times10^{-4}\). By Lemma 2.2, \(IK\) has conical points, where \(h_{IK}\) is computed by a discrete maximum with an error of first order in the grid spacing (§2.3). The corrected values change the octahedron's deficit ratio from \(0.670\) to \(0.691\) and the largest exponent from \(0.613\) to \(0.635\). No conclusion of the paper changes: the margins for polytopes are still at least \(0.097\). The new values come from `code_audit2/santalo3d_polytopes.py`, which is self-contained. If the coordinator adopts them, the script and its output should be copied to `code/` (see the decisions below).

Old:
```tex
$\bar\Psi$ goes from $0.6079$ to $0.8103$ for the cube, from $0.6079$ to $0.7372$ for the octahedron, from $0.7599$ to $0.8627$ for the cuboctahedron, from $0.6839$ to $0.8702$ for a hexagonal prism,
```
New:
```tex
$\bar\Psi$ goes from $0.6079$ to $0.8062$ for the cube, from $0.6079$ to $0.7290$ for the octahedron, from $0.7599$ to $0.8575$ for the cuboctahedron, from $0.6839$ to $0.8689$ for a hexagonal prism,
```
Old:
```tex
with margins between $0.13$ and $0.18$ for six random polytopes; all margins exceed $0.019$. The ball and an ellipsoid are reproduced to $2.1\times10^{-4}$, with upward bias.
```
New:
```tex
with margins between $0.12$ and $0.18$ for six random polytopes; all margins exceed $0.019$. The ball and an ellipsoid are reproduced to $2.1\times10^{-4}$, with upward bias. This control does not cover polytopes: by Lemma~\ref{lem:deriv} the section function of a polytope has a kink at every $u$ for which $u^\perp$ contains an edge, so $IK$ has a conical point in each of these directions, and a support function computed as a discrete maximum over a grid of $40000$ points overestimates $\bar\Psi(IK)$ by $0.001$ to $0.008$. For the ten polytopes the values given here are therefore computed from the inner convex hulls of the points $A_K(\xi)\xi$, with $\xi$ on cube-sphere grids to which these directions are added, extrapolated in the grid size; they are accurate to about $10^{-4}$, and $\bar\Psi(K)$ is computed exactly.
```
Old:
```tex
is $0.670$ in $\R^3$, attained by the octahedron, so $c_3\approx0.67$ on this sample;
```
New:
```tex
is $0.691$ in $\R^3$, attained by the octahedron, so $c_3\approx0.69$ on this sample;
```
Old:
```tex
is at most $0.613$ in $\R^3$.
```
New:
```tex
is at most $0.635$ in $\R^3$.
```
Old:
```tex
the constant $c_3\approx0.67$ of \S\ref{sec:numsantalo} (given as $0.62$ in the original write-up)
```
New:
```tex
the sample value of the constant $c_3$ in \S\ref{sec:numsantalo} (given as $0.62$ in the original write-up)
```
Old:
```tex
\item \texttt{santalo\_3d.py}, outputs \texttt{santalo\_3d.txt}, \texttt{santalo\_3d.json} (original write-up): bodies in $\R^3$ that are not of revolution, \S\ref{sec:numsantalo}.
```
New:
```tex
\item \texttt{santalo\_3d.py}, outputs \texttt{santalo\_3d.txt}, \texttt{santalo\_3d.json} (original write-up): the $\ell_p$-balls and the cylinder in $\R^3$ in \S\ref{sec:numsantalo}. Its values for the ten polytopes there, and the deficit ratios computed from them in \texttt{deficit\_ratio\_check.txt} and \texttt{writer\_checks.txt}, are superseded by the next item.
\item \texttt{santalo3d\_polytopes.py}, output \texttt{santalo3d\_polytopes.txt} (paper audit): the ten polytopes in \S\ref{sec:numsantalo}, from inner convex hulls with the conical directions of $IK$ added.
```

**F8.** Line 456. Proposition D gives the limit of the deficit ratio as a weighted average of \((n-1)^2\lambda_k^2\) over the degrees \(k\ge4\) present. It is at most \(9/(n+1)^2\), with equality only for perturbations of degree 4. "Predicts the ratio" states equality.

Old:
```tex
Near the ball Proposition~\ref{propD} predicts the ratio $\max_{k\ge4}(n-1)^2\lambda_k^2=9/(n+1)^2$, that is $0.5625,0.36,0.25,0.184$.
```
New:
```tex
Near the ball Proposition~\ref{propD} predicts that the ratio is at most $\max_{k\ge4}(n-1)^2\lambda_k^2=9/(n+1)^2$, that is $0.5625,0.36,0.25,0.184$, with this value approached by perturbations of degree $4$.
```

**F9.** Lines 445, 448, 451 and 462. Five bounds stated as "at most" or "to within" are below the stored maxima: \(1.014\times10^{-7}\) (`test_rev.txt`, \(n=5\)); \(4.005\times10^{-6}\) and \(7.046\times10^{-10}\) (`rev_iterate_3_4.txt`, double cone); \(4.441\times10^{-16}\) (`newton_rev.txt`); and \(1.13\times10^{-4}\) for one-sided derivatives and \(1.91\times10^{-4}\) for kink sums (`kink_formula_check.txt`, random polytope 0).

Old:
```tex
is at most $1.0\times10^{-7}$ for $n=2.5,3,4,5$
```
New:
```tex
is at most $1.1\times10^{-7}$ for $n=2.5,3,4,5$
```
Old:
```tex
at most $4.0\times10^{-6}$ for $n=3$ and $7.0\times10^{-10}$ for $n=4$
```
New:
```tex
at most $4.1\times10^{-6}$ for $n=3$ and $7.1\times10^{-10}$ for $n=4$
```
Old:
```tex
$28$ reach the ball with residual at most $4.4\times10^{-16}$
```
New:
```tex
$28$ reach the ball with residual at most $4.5\times10^{-16}$
```
Old:
```tex
to within $10^{-4}$, for the cube and four random origin-symmetric polytopes
```
New:
```tex
to within $2\times10^{-4}$, for the cube and four random origin-symmetric polytopes
```

**F10.** Line 451 (§5.3), line 483 (§7) and the list of scripts (line 489). The last sentence of §5.3 rests on a computation that was not kept, and its final clause is wrong. I reproduced the follow-up from the stored end points with the paper's own code (`code_audit2/ls_restart.py`, §2.4). The first stalled run reaches the ball after one restart. The second sits on the convexity constraint but is not a local minimum: the residual keeps decreasing, and a second restart reaches the ball. \(T\) takes both bodies to the ball. Recommended version, with the script copied to `code/`:

Old:
```tex
In the original computation, whose follow-up script was not kept and which we did not rerun, the first of them reaches the ball after a restart, and the second stalls on the boundary of the convexity constraint, while the convex body it defines is iterated to the ball by $T$; it was read as a local minimum of the penalized problem.
```
New:
```tex
Restarted from its end point, the first reaches the ball after $57$ further evaluations. The second has stopped on the boundary of the convexity constraint, where the iteration is slow but not stationary: a first restart lowers the residual to $7.5\times10^{-3}$, and a second reaches the ball after $47$ evaluations. The convex bodies defined by both end points are iterated to the ball by $T$.
```
Old:
```tex
The follow-up computation for the two stalled least-squares runs mentioned in \S\ref{sec:numls} has no stored script and is not included.
```
New:
```tex
The follow-up computation for the two stalled least-squares runs of \S\ref{sec:numls} was redone in the paper audit, by \texttt{ls\_restart.py}.
```
Old:
```tex
\item \texttt{newton\_rev.py}, outputs \texttt{newton\_rev.txt}, \texttt{newton\_rev.json} (original write-up): \S\ref{sec:numls}.
```
New:
```tex
\item \texttt{newton\_rev.py}, outputs \texttt{newton\_rev.txt}, \texttt{newton\_rev.json} (original write-up): \S\ref{sec:numls}.
\item \texttt{ls\_restart.py}, output \texttt{ls\_restart.txt} (paper audit): the restarts of the two stalled runs of \S\ref{sec:numls}, and $T$ from their end points.
```
If the script is not added to `code/`, the minimal fix is to delete the sentence on line 451 quoted above and the sentence on line 483 quoted above. The remaining text, "The other two stop after the maximal number of function evaluations, at residuals \(6.7\times10^{-3}\) (\(n=3\)) and \(8.1\times10^{-3}\) (\(n=4\)). No solution other than the ball was found.", is accurate on its own.

## Optional suggestions

**S1.** Line 528. Complete the KYZ11 entry:

Old:
```tex
\bibitem[KYZ11]{KYZ11} J.~Kim, V.~Yaskin and A.~Zvavitch, \emph{The geometry of $p$-convex intersection bodies}, Adv. Math. \textbf{226} (2011), 5320--5337.
```
New:
```tex
\bibitem[KYZ11]{KYZ11} J.~Kim, V.~Yaskin and A.~Zvavitch, \emph{The geometry of $p$-convex intersection bodies}, Adv. Math. \textbf{226} (2011), no.~6, 5320--5337; arXiv:1006.1546.
```

**S2.** Line 58. In the quotation, what was renamed is the equation tag (1), which became (BP5), not a reference.

Old:
```tex
\cite[\S1]{ANRY21} (reference renamed):
```
New:
```tex
\cite[\S1]{ANRY21} (equation tag renamed):
```

**S3.** Line 74. The quotation from [MSY25, §9.2] omits the opening words of its sentence, "Lastly, it is worthwhile mentioning", so as quoted its first sentence has no main verb.

Old:
```tex
Problem 5 of Busemann and Petty \cite{BP56}, whose equivalent formulation
```
New:
```tex
Lastly, it is worthwhile mentioning Problem 5 of Busemann and Petty \cite{BP56}, whose equivalent formulation
```

**S4.** Line 50 (abstract). Theorem C(e), the Radon case, is proved by direct integration and does not follow from the curvature and contact results that "Consequently" refers to.

Old:
```tex
Consequently a solution of revolution in $\R^4$ with a real-analytic meridian, or with a meridian that is a Radon curve, is an ellipsoid.
```
New:
```tex
Consequently a solution of revolution in $\R^4$ with a real-analytic meridian is an ellipsoid; so is one whose meridian is a Radon curve.
```

**S5.** Line 396 (Lemma 3.12). The functions \(\mathcal F_k,\mathcal F'_k\) depend on \(R\) and \(Z\) (for instance through \(r_p\) and \(r_e\)).

Old:
```tex
with functions $\cF_k,\cF'_k$ that do not depend on $K$.
```
New:
```tex
with functions $\cF_k,\cF'_k$ that depend on $K$ only through $R$ and $Z$.
```

**S6.** Line 220 (Corollary 2.7(d)). The example uses the fact that the 3-dimensional \(\ell_{3/2}\)-ball is not a zonoid. This is classical: zonoids are the polar bodies of unit balls of subspaces of \(L_1\), and \(\ell_3^3\) does not embed isometrically in \(L_1\). It deserves a reference.

**S7.** Line 226 (Corollary 2.7(b)). [Sch14, Corollary 1.7.3] characterizes differentiability of \(h_B\). "Almost every" also needs the almost-everywhere differentiability of convex functions, and one \(w\) suffices.

Old:
```tex
For almost every unit vector $w\in H$ the face $F(B,w)$ of $B$ is a single point $b$ \cite[Corollary~1.7.3]{Sch14}.
```
New:
```tex
Choose a unit vector $w\in H$ for which the face $F(B,w)$ of $B$ is a single point $b$; by \cite[Corollary~1.7.3]{Sch14} this holds for almost every $w$, since the restriction of $h_B$ to $H$ is convex and hence differentiable almost everywhere.
```

**S8.** Line 470 (§6). The multipliers prove the linearized Lemma F directly, with no ODE argument. For a perturbation \(1+\varepsilon f\) of the radial function, the linearization of (BP5) at the ball is \(f+(n-1)\mathcal Rf=\text{const}\). It multiplies the component of \(f\) of even degree \(k\ge2\) by \(1+(n-1)\lambda_k\), which vanishes only for \(k=2\), since \((n-1)\lambda_2=-1\) and \((n-1)\lvert\lambda_k\rvert\le\frac3{n+1}<1\) for \(k\ge4\). The constant absorbs the degree-0 component.

Old:
```tex
in agreement with the multipliers of \cite{ANRY21}.
```
New:
```tex
as also follows from the multipliers of \cite[\S9]{ANRY21}: the linearization of \eqref{eq:bp5} at the ball multiplies the component of even degree $k\ge2$ by $1+(n-1)\lambda_k$, which vanishes only for $k=2$, while the constant in \eqref{eq:bp5} absorbs the component of degree $0$.
```

**S9.** Line 472. [AK15, Remark 1] says that Theorem 1 fails in general for \(n=3\) (double cone example), which is stronger than "is stated for \(n\ge4\)".

Old:
```tex
the result of \cite{AK15} used in the proof of Theorem~\ref{thmB} is stated for $n\ge4$.
```
New:
```tex
the result of \cite{AK15} used in the proof of Theorem~\ref{thmB} is stated for $n\ge4$ and fails in general for $n=3$ \cite[Remark~1]{AK15}.
```

**S10.** Line 459. This sentence is a numerical finding, but it reads as a theorem.

Old:
```tex
For convex bodies of revolution close to the ball the answer is also negative.
```
New:
```tex
Numerically, the answer is also negative for convex bodies of revolution close to the ball.
```

## Decisions for the coordinator

1. **F7: adopt the corrected polytope values.** If yes, copy `code_audit2/santalo3d_polytopes.py` and `code_audit2/santalo3d_polytopes.txt` to `code/`. The script needs only `code/santalo_3d.json`, which it reads through the path `../code/`, so it also runs unchanged from inside `code/`. It takes 94 s, single-threaded, on an unloaded machine. A fresh run of the current script in `/tmp` reproduces the stored output byte for byte. The polytope values in `santalo_3d.txt`, in line 7 of `deficit_ratio_check.txt` and in lines 18–27 and 32 of `writer_checks.txt` then become superseded, as the new item for the list of scripts says. Alternatively, the coordinator can change `writer_checks.py` and `deficit_ratio_check.py` to read the new values, and rerun them. The alternative is to keep the old values and add only the caveat sentence of F7 and the corrected \(c_3\) and exponent, but that leaves the table inconsistent with them.
2. **F10: add the restart script or delete the sentence.** Either copy `code_audit2/ls_restart.py` and `ls_restart.txt` to `code/`, or apply the minimal deletion. The script imports `newton_rev.py`, `rev_tools.py` and `rev_iterate.py` through the path `../code/`, so it also runs unchanged from inside `code/`. It takes 371 s, single-threaded, on an unloaded machine, which is shorter than the two longest runs named in §7, so that sentence needs no change. A fresh run of the current script in `/tmp` reproduces the stored output except for the last digit of one residual of order \(10^{-11}\) (\(8.860\times10^{-12}\) against \(8.861\times10^{-12}\)), a rounding-level difference.
3. **F2:** if the coordinator can see the published version of ANRY21 and it numbers the theorem "Theorem 1", the locator can stay; the arXiv version has no number.
4. **F5:** whether to cite the 2026 preprint arXiv:2607.09412 (Spe26) as well as [ANRY21, §9]. I recommend both: the preprint predates this paper and computes exactly the gap behind the bound in Proposition D and the ratio on line 456.
5. **The label "(paper audit)"** used in F7 and F10 for the provenance of the new scripts follows the paper's existing labels, "(hostile audit)" and "(blind reconstruction)". The coordinator may choose another wording.
6. **The record.** `AUDIT.md` gives \(c_3\approx0.67\). With F7 it becomes \(c_3\approx0.69\).

## Own scripts and outputs (`code_audit2/`)

| Script | Output | Purpose |
|---|---|---|
| `propD_check.py` | `propD_check.txt` | Proposition D from actual volumes (§1) |
| `kink_check.py` | `kink_check.txt` | Lemma 2.2 on a tilted double cone; Remark 2.5; identity (1.2) on an ellipsoid and on planar hexagons; Corollary 2.7(b),(c) by brute force |
| `santalo_check.py` | `santalo_check.txt` | (i) the band with the smallest margin, (ii) the cylinder, (iii) a first hull computation for the cube and octahedron without the conical points (superseded by the two scripts below), (iv) Banach–Mazur distances |
| `santalo3d_refine.py` | `santalo3d_refine_a_*.txt`, `santalo3d_refine_b_*.txt` | (a) the paper's routines on finer grids; (b) the hull method with the conical points, for the cube and octahedron |
| `santalo3d_polytopes.py` | `santalo3d_polytopes.txt`, `santalo3d_polytopes_fine_random_polytope_1.txt` | corrected values for all ten polytopes; one finer grid for the slowest |
| `ls_restart.py` | `ls_restart.txt` | the least-squares restarts (§2.4) |

Scripts that import from `code/` set `sys.dont_write_bytecode = True`. At the end of the audit, the final versions of `propD_check.py`, `kink_check.py`, `santalo3d_refine.py` (all four parts), `santalo3d_polytopes.py` (both modes) and `ls_restart.py` were rerun in a copy in `/tmp`. Every output agrees byte for byte with the stored one, except for the one rounding-level digit in `ls_restart.txt` noted under decision 2. `santalo_check.txt` was written after the last change to its script. Run times, single-threaded and unloaded: under 1 minute each, except `santalo3d_polytopes.py` (94 s) and `ls_restart.py` (371 s).

---

## Confirmation round (revision 1)

### Verdict: PASS

All ten of my required fixes F1–F10 are in Revision 1. Five were applied verbatim or as equivalent edits. The other five were merged with the other audit's fixes, and each merged version is correct and at least as precise as mine. I found no new error in any changed line, whether from the merged edits, from the other audit's fixes or from the writer's own additions. All of the writer's flagged points check out. The copied scripts reproduce their stored outputs, and the fresh build is clean. **No further change is required.** Two optional wording changes are listed in C6.

**Files checked**

| file | md5 | notes |
|---|---|---|
| `main.tex` | `911fa3274be5d995b36e42207f362549` | 555 lines; identical to the file in commit `9d973297` |
| `main.pdf` (working tree) | `33a229b224bec8450d7304aa04eba0ce` | 15 pages |
| comparison base: `main.tex` of commit `83bd8d08` | `acb3b45dc8d9e1ca294b4bb3d2bbfc88` | 546 lines |

The diff against the base has 31 hunks. In Revision 1 they are at lines 50, 58, 74, 80, 82, 86, 152, 154, 156, 198, 226, 230, 324, 396, 430, 445, 448, 451, 454, 456–460, 463, 466, 474, 476, 487, 493, 496–499, 511, 535 and 548–549. I read every one. Line numbers below refer to Revision 1. I checked both md5s again after writing this section.

### C1. My required fixes

| fix | where and how | status |
|---|---|---|
| F1: the Banach–Mazur neighbourhood | Line 80, verbatim: "Since the Banach--Mazur distance is invariant under $GL(n)$, this neighbourhood contains every ellipsoid, and the ellipsoids are the only solutions in it." This also settles the other audit's F3. | applied |
| F2: the locator of the main theorem of ANRY21 | Line 80, `\cite[\S1]{ANRY21}`, as the coordinator ruled. | applied |
| F3: \(t\mapsto\) | Line 198, verbatim. | applied |
| F4: MM12, Theorem 3 | Line 230, merged with the other audit's F5. The remark's inequality is "the left half of [MM12, inequality (3)], which Martini and Mustafaev use for double cones [MM12, Theorem 8]; for the Holmes–Thompson isoperimetrix they exclude cylinders with the analogous inequality for projections and maximal chords [MM12, inequality (2) and Theorem 3]". This matches MM12: (3) is the section–width inequality, (2) is the projection–chord inequality, and Theorem 3 is the statement about cylinders. | applied, correct |
| F5: credit for the multipliers and the gap | Lines 82, 152, 430 and 448, and the entry Spe26 (lines 548–549), merged with the other audit's F10. ANRY21 §9 and Spe26 are both cited, as the coordinator ruled. Line 152 keeps the novelty claim on the second-order expansion of the volume product. | applied, correct (see C2) |
| F6: the cylinder is of revolution | Line 456: "For $15$ bodies in $\R^3$, all except the cylinder not of revolution,". | applied |
| F7: the polytope values, \(c_3\) and the exponent | Lines 456–460 give the values, the two hull methods, the explanation of the bias, \(c_3\approx0.69\) and \(0.635\). Line 156 reads "the sample value of the constant $c_3$". In the list of computations, lines 496–499 declare the superseded outputs. `santalo3d_polytopes.py` and its two outputs were copied to `code/`, as the coordinator ruled. | applied, correct (see C3) |
| F8: Proposition D gives a bound | Line 460: "to leading order the ratio is a weighted average of the numbers $(n-1)^2\lambda_k^2$ over the even degrees $k\ge4$ present, hence at most $9/(n+1)^2$ … with equality for perturbations of degree $4$". | applied, more precise than my text |
| F9: five bounds | \(1.1\times10^{-7}\) (line 445); \(4.1\times10^{-6}\) and \(7.1\times10^{-10}\) (line 448); \(4.5\times10^{-16}\) (line 451); \(2\times10^{-4}\) (line 466). | applied |
| F10: the least-squares follow-up | Line 451, merged with the other audit's F9: the disclosure is replaced by the two reproductions (see C3). Also line 487 and the list item on line 493. `ls_restart.py` and its output were copied, as the coordinator ruled. | applied, correct |

The suggestions the writer adopted are also applied correctly. These include S7, extended to Corollary 2.7(c) and Remark 2.8 (C3, point 5), and the multiplier proof of S8 (line 474).

### C2. The other audit's fixes and the edits made with them

**AK15 locators.** Lines 86, 152 and 324 cite Theorem 3.5, and line 476 cites Remark 3.6. I checked both in the journal version, Canad. J. Math. 67 (2015), no. 1, 3–27.

- Theorem 3.5 is the main theorem: for \(n\ge4\), intersection bodies of symmetric convex bodies of revolution have uniform equatorial power type 2.
- Remark 3.6 reads "In general, Theorem 3.5 is not true in dimension 3", with the double cone as the example.
- The arXiv version 1304.3359 numbers them Theorem 1 and Remark 1. Its §3 contains Lemmas 1–4, Theorem 1 and Remarks 1–2, which the journal's shared counter numbers 3.1–3.7.
- The entry on line 511 is correct.

**KYZ11.** The entry on line 535 reads Adv. Math. 226 (2011), no. 6, 5320–5337, doi:10.1016/j.aim.2011.01.011, arXiv:1006.1546. The DOI record and an independent citation of the paper agree. "Theorem 5 of the arXiv version" (line 463) is the large-dimension result for \(p\)-convex bodies.

**Line 396.** It now says the functions \(\mathcal F_k,\mathcal F_k'\) "depend on $K$ only through $R$, $Z$ and the indicated coefficients". This is equivalent to the other audit's proposal and correct, since \(r_e=-1/(2a_1)\) is a function of an indicated coefficient.

**The bounds of the other audit's F7, and the writer's \(7.8\times10^{-8}\)**, recomputed from the stored data:

| quoted bound | stored maximum | where |
|---|---|---|
| \(1.1\times10^{-7}\) | \(1.014\times10^{-7}\) | `test_rev.txt`, line 12 |
| \(7.8\times10^{-8}\) (writer's rounding) | \(7.711\times10^{-8}\) | `test_rev.txt`, lines 15–16 (\(T\) applied to the ellipse, \(n=3,4\)) |
| \(4.1\times10^{-6}\) and \(7.1\times10^{-10}\) | \(4.0045\times10^{-6}\) and \(7.0457\times10^{-10}\) | `rev_iterate_3.0_4.0.json` |
| \(5.3\times10^{-9}\) | \(5.221\times10^{-9}\) | `santalo_random.json`, ellipse_0.3 with \(n=6\) |
| \(2\times10^{-4}\) | \(1.91\times10^{-4}\) | `kink_formula_check.txt` |

The five-step ratios of the cylinder's residual, from step 10 on, are 0.243, 0.233, 0.239, 0.237, 0.238 and 0.237 in \(\R^3\), so "0.23–0.24" holds. The only ratio outside that range, 0.200, is the one from step 5 to step 10, which "from step 10 on" excludes. In \(\R^4\) the ratios are 0.079, 0.078, 0.078 and 0.073, after which the stored residuals have no digits left, so "about 0.078" holds.

**Spe26** (lines 82, 152, 154, 430 and 448), checked against arXiv:2607.09412.

- Theorem 1.2 gives the multipliers \((n-1)\mu_d\) of the linearization of \(I\) at the ball. These are the paper's \((n-1)\lambda_k\): both are \(-1\) at degree 2 and \(3/(n+1)\) at degree 4. It also gives the gap \(1-9/(n+1)^2=(n-2)(n+4)/(n+1)^2\) of the linearization of \(I^2\).
- Corollary 1.5 says that near the ball, the non-ellipsoidal part of the shape contracts by at most \(3/(n+1)+o(1)\) per application of \(I\).
- To first order at the ball, polarity acts as \(-\mathrm{id}\) on the radial perturbation. So \(T:K\mapsto(IK)^\circ\) has the same multipliers up to sign, and "the contraction rate of [Spe26, Corollary 1.5]" on line 448 is right.
- The entry on lines 548–549 matches the preprint's title, author and number.
- Line 154 adds Spe26 to the literature search list. This is accurate: the hostile audit's literature table lists the preprint (`targets/busemann-petty-5-8/audit_hostile_A.md`, line 228).

**Line 74.** The quotation of MSY25 §9.2 is now verbatim, checked against the arXiv text of 2408.08171. The changes on lines 50 and 58 are only wording.

### C3. The writer's flagged points

**1. AK15 Theorem 3.5 and Remark 3.6.** Both are confirmed in the journal version (C2).

**2. §5.3, combining both reproductions.** Every number of §5.3 appears in one of the two stored outputs or in `newton_rev.py`:

| statement on line 451 | stored value | where |
|---|---|---|
| penalty at 400 points, limit of 600 evaluations | 400 equally spaced penalty points on \([0,\pi/2]\); `max_nfev=600` | `newton_rev.py` |
| 28 runs reach the ball with residual \(\le4.5\times10^{-16}\) | \(4.441\times10^{-16}\) | `newton_rev.txt` |
| the stalled runs end at \(6.7\times10^{-3}\) and \(8.1\times10^{-3}\) | \(6.666\times10^{-3}\) and \(8.085\times10^{-3}\) | both outputs |
| the first reaches the ball after 57 further evaluations | 57 | both outputs |
| the second is on the boundary of the convexity constraint | \(\min(h''+h)=4.2\times10^{-8}\) on 20001 points | `ls_followup_check.txt` |
| 3000 further evaluations: \(5.9\times10^{-3}\) | \(5.936\times10^{-3}\) | `ls_followup_check.txt` |
| 6000 further evaluations: \(5.4\times10^{-3}\) | \(5.418\times10^{-3}\) | `ls_restart.txt` |
| a restart with 600 evaluations: \(7.5\times10^{-3}\); a second restart reaches the ball after 47 | \(7.549\times10^{-3}\); 47 | both outputs; `ls_restart.txt` |
| \(T\) after 40 steps: \(3.4\times10^{-8}\) and \(8.9\times10^{-12}\) | \(3.360\times10^{-8}\) and \(8.861\times10^{-12}\) | `ls_restart.txt` |

"The convex bodies defined by both end points" is accurate. `ls_restart.py` iterates \(T\) from \(\{x:\langle x,u\rangle\le h(u)\}\), which is convex even though the stored \(n=3\) end point has \(\min(h''+h)=-2.8\times10^{-4}\) on a fine grid. "So neither run stopped at a local minimum of the penalized problem" follows, because the first restart of each run lowers the residual.

**3. The rewritten §5.4.**

*Polytopes.*

- Comparing the other audit's values at \(N=8\times10^5\) with my extrapolated values, the two hull computations differ by at most \(9\times10^{-6}\) (random polytope 5). So "They agree to \(10^{-5}\)" holds.
- The last refinement changes the values by at most \(6.2\times10^{-5}\) in the other audit's computation and \(1.46\times10^{-4}\) in mine. So "less than \(1.5\times10^{-4}\)" holds for the last refinement (see optional note 2).
- The quoted values 0.8062, 0.7290, 0.8575 and 0.8689 are the common rounding of both computations.
- The random-polytope margins, 0.1286 to 0.1733, lie between 0.12 and 0.18, as stated.
- The smallest polytope margin is 0.0976 (cuboctahedron), so "at least \(0.097\)" holds.

*The \(\ell_p\)-balls, checked independently.* The new script `code_audit2/lp_check.py` uses no hulls:

- \(\mathrm{vol}(IK)=\frac13\int A_K^3\) and \(\mathrm{vol}((IK)^\circ)=\frac13\int h_{IK}^{-3}\), computed by a Gauss–Legendre product rule on the octant;
- \(A_K\) by the periodic trapezoid rule on great circles;
- \(h_{IK}(u)\) by maximizing \(A_K(\xi)\langle\xi,u\rangle\) over \(\xi\): first over a candidate grid, then by a pattern search with Newton steps;
- four levels, up to 96 nodes per side and 4096 points per circle.

The control is the ellipsoid with semi-axes \((1,1.3,0.7)\). Its \(IK\) is an ellipsoid, so the exact value is 1, and the script gives 1.000000000 at every level.

| body | \(\bar\Psi(K)\), closed form | \(\bar\Psi(IK)\), finest level | change from previous level | other audit | quoted |
|---|---|---|---|---|---|
| \(\ell_{1.2}\) | 0.8230453 | 0.8907907 | \(5\times10^{-7}\) | 0.890828 | 0.8908 |
| \(\ell_{1.5}\) | 0.9554169 | 0.9745691 | \(1\times10^{-7}\) | 0.974569 | 0.9746 |
| \(\ell_3\) | 0.9554169 | 0.9774245 | \(1\times10^{-7}\) | 0.977425 | 0.9774 |
| \(\ell_6\) | 0.8230453 | 0.9136064 | \(6\times10^{-7}\) | 0.913607 | 0.9136 |

All four quoted values are confirmed. The two methods agree to \(10^{-6}\), except for \(\ell_{1.2}\): there the other audit's \(1/N\) extrapolation is \(3.7\times10^{-5}\) high, and that audit itself reports 0.89080 when extrapolating with the observed convergence ratio.

The \(\ell_{1.5}\) margin is 0.019152, so "exceeds \(0.019\)" holds. It is the smallest of the 15 margins: the others are \(\ell_3\) 0.0220, \(\ell_{1.2}\) 0.0677, \(\ell_6\) 0.0906, the cylinder 0.146, and the polytopes at least 0.0976.

*Cylinder and ball.*

- Cylinder: the hull value 0.896249, the value 0.896244 from the computation for bodies of revolution (`lyapunov_test.json`) and my closed-form value of round 1, 0.8962493, agree to \(10^{-5}\), as stated.
- Ball: the hull computation gives 0.9999967 at \(8\times10^5\) points, an error of \(3.3\times10^{-6}\), within the stated \(4\times10^{-6}\).

*The bias of the first computation*, `santalo_3d.json` minus the corrected values:

- Polytopes: \(1.36\times10^{-3}\) (prism) to \(8.21\times10^{-3}\) (octahedron), within the stated "\(1.3\times10^{-3}\) to \(8.3\times10^{-3}\)".
- The other five bodies: \(8.6\times10^{-5}\) (\(\ell_3\)) to \(7.0\times10^{-4}\) (\(\ell_{1.2}\)), matching "\(8\times10^{-5}\) to \(7\times10^{-4}\)".
- Controls: \(7.8\times10^{-5}\) for the ball and \(2.12\times10^{-4}\) for the ellipsoid, within the stated \(2.2\times10^{-4}\).

*The explanation by conical points* is a correct consequence of Lemma 2.2.

- If an edge lies in \(u^\perp\), then \(\omega_u>0\) on an arc of \(S_u\). Hence \(h_{Z_u}(w)>0\) for every nonzero \(w\in u^\perp\), and \(A'(u;w)+A'(u;-w)=-h_{Z_u}(w)<0\) in every direction.
- So \(\rho_{IK}=A_K\) has a cone point at \(u\), and the normal cone of \(IK\) there has nonempty interior. Inside that cone, a maximum over grid directions misses \(h_{IK}\) at first order.
- Where \(u^\perp\) contains only a vertex, \(\omega_u>0\) only on a \(\sigma_u\)-null set, and there is no first-order kink. The text claims conical points only for edge directions, which is consistent with this.

*Deficit ratio and exponent.* The octahedron's 0.6912 and 0.6351 are the largest values in \(\R^3\). The other 14 bodies reach at most 0.628 (random polytope 1) and 0.594 (\(\ell_{1.2}\)). The 72 cases of bodies of revolution in \(\R^3\) (56 + 16, two of them duplicates) reach at most 0.6009 and 0.5929.

**4. The extra rounding.** \(7.8\times10^{-8}\) (stored \(7.711\times10^{-8}\)) and \(2.2\times10^{-4}\) (stored \(2.120\times10^{-4}\)) are upper bounds rounded up. "Has its largest value in \(\R^3\), \(0.635\)" states the rounded value of 0.63507, not a bound. All three are consistent.

**5. S7, extended.** Both extensions are correct.

- Corollary 2.7(c): since \(\nu\notin v^\perp\), the projection onto \(H\), restricted to \(v^\perp\), is a bijection onto \(H\). Take the \(w\) of (b) with \(F(B,w)=\{b\}\). The \(u\in v^\perp\) that projects to \(w\) has \(F(B,u)=F(B,w)\), because \(B\subset H\). Hence \(F(K,u)=b+[-v,v]\).
- Remark 2.8 uses that \(F(K,u)\) is a point for almost every \(u\). This holds because \(h_K\) is differentiable almost everywhere [Sch14, Corollary 1.7.3].

**6. The provenance sentence on line 156** is accurate and contains no names.

- The two audits did lead to the corrected values for the 15 bodies.
- They led to the corrected citations (AK15, ANRY21, MM12, KYZ11) and to the credit for ANRY21 §9 and Spe26.
- They led to the reproduction of the restarts.
- Their scripts are listed in §7 with the labels "(paper audit 1)" and "(paper audit 2)".

### C4. Reruns of the copied scripts

The 13 files copied into `code/` are byte-identical to their originals in `code_audit1/` and `code_audit2/`, and their md5s are those listed in `STATUS.md`. I copied `code/` to `/tmp` and ran the copied scripts there, each single-threaded, six at a time on eight processors.

| script | time | result |
|---|---|---|
| `santalo3d_polytopes.py` | 116 s | identical |
| `santalo3d_polytopes.py fine random_polytope_1 128 512` | 48 s | identical |
| `polytope3d_check.py` | 102 s | identical |
| `polytope3d_all.py` | 433 s | identical |
| `smooth3d_check.py` | 153 s | identical |
| `ls_followup_check.py` | 411 s | identical |
| `ls_restart.py` | 383 s | identical except line 14: \(8.860\times10^{-12}\) where the stored file has \(8.861\times10^{-12}\) |

- For the four scripts that only print, I compared the printed output with the stored `.txt` file.
- The `ls_restart.py` difference is the one §7 discloses ("the last digit of one residual of order \(10^{-11}\)"), and the quoted \(8.9\times10^{-12}\) is unaffected.
- All error streams were empty, and no bytecode was written anywhere in `paper/busemann-petty-5/`.
- The §7 statements about the copied scripts hold: `polytope3d_all.py` and `smooth3d_check.py` read `santalo_3d.json`, and the docstring of `santalo_3d.py` claims an error of the order of the squared grid spacing.

### C5. Build and formalities

- **Build.** I built `main.tex` alone in a fresh directory in `/tmp`, with four compilation passes in non-stop mode with halt on error. Every pass exits with code 0. The result has 15 pages, with no warnings, no undefined references or citations, no overfull or underfull boxes, and no "??".
- **Text.** The text extracted from the fresh build is identical to that of the stored `main.pdf`.
- **Metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents."
- **Names and e-mails.** `main.tex` contains no e-mail address, and the words added since commit `83bd8d08` contain no company, product or tool name.

### C6. Optional (not required)

Each of the following Old strings occurs exactly once in `main.tex`. A scratch copy with both replacements builds cleanly: 15 pages, no warnings.

**1. Line 451.** "lower the residual only to \(5.9\times10^{-3}\) and \(5.4\times10^{-3}\), but a restart with \(600\) evaluations lowers it to \(7.5\times10^{-3}\)" can read as a contradiction, since \(7.5\times10^{-3}>5.4\times10^{-3}\).

Old:
```tex
but a restart with $600$ evaluations lowers it to $7.5\times10^{-3}$, and a second restart, from that point, reaches the ball after $47$ evaluations.
```
New:
```tex
whereas restarting helps: a first restart with $600$ evaluations ends at $7.5\times10^{-3}$, and a second restart, from that point, reaches the ball after $47$ evaluations.
```

**2. Line 456.** In my computation, the first refinement, from \(6\cdot64^2\) to \(6\cdot128^2\) cube-sphere points, changed one value by \(3.4\times10^{-4}\). The stated bound holds for the last refinement.

Old:
```tex
and within each of them refining the grid changes the values by less than $1.5\times10^{-4}$.
```
New:
```tex
and within each of them the last refinement of the grid changes the values by less than $1.5\times10^{-4}$.
```

**New script in `code_audit2/`.**

- `lp_check.py` (md5 `025fd5cd9c7c8b27a4b3c0f4857e12cc`) writes `lp_check.txt` (md5 `fa91ea84d08786def9f5e92febac7839`).
- It is self-contained: it imports nothing from `code/`, so running it writes no bytecode into the repository. Its 20 independent tasks take 85 s on 8 processes.

---

## Confirmation round (revision 2)

### Verdict: PASS

Revision 2 makes exactly the four announced clarifications and nothing else, and each of them is correct. In particular, the mathematics of the sentence added to §7 is right, and my own computation confirms it:

- the section function of a polytope is differentiable at every \(u\) for which \(u^\perp\) contains no edge;
- only the conical points of \(IK\) cause first-order errors.

Only the sentence's last clause, "which are among the sampled directions", is too strong. It is exact for `polytope3d_all.py`, the script behind the §5.4 values. `polytope3d_check.py`, however, samples the circles \(v^\perp\) only to within half a step of the conical points. No value or mathematical statement of the paper depends on the clause. So, by the standard I applied to C6.2 in the previous round, its correction is optional (D4). It is the same correction the other audit proposes. The fresh build is clean. **No further change is required.**

**Files checked**

| file | md5 | notes |
|---|---|---|
| `main.tex` | `c772e961d8d288908c33310c04043729` | 555 lines; identical to the file in commit `0412635e` |
| `main.pdf` (working tree) | `25138a5dc7c8086ff098149d0d4383c9` | 15 pages |
| comparison base: `main.tex` of commit `9d973297` | `911fa3274be5d995b36e42207f362549` | 555 lines |

I checked both md5s at the start of this round and again after writing this section.

### D1. Exactly four changes

Exactly four lines differ from the base: 230, 451, 456 and 497. Each of the four announced Old texts occurs exactly once in the base. Replacing them by the announced New texts turns the base into Revision 2 byte for byte. So nothing else changed, and my C6.1 and C6.2 were applied verbatim.

### D2. The four changes

| change | line | check |
|---|---|---|
| the other audit's O1 | 230 | Correct. MM12's inequality (3) bounds the product of the central section and the width. Its left half has equality exactly for cylinders, and its right half exactly for double cones. Theorem 8, on double cones, is obtained "from (3)", so it rests on the right half. "whose right half" says this, whereas "which" could be read as referring to the left half. The rest of the sentence is unchanged and was checked in the previous round (C1, F4). |
| my C6.1 | 451 | Verbatim. The numbers are those of `ls_restart.txt` (C3, point 2): the first restart ends at \(7.549\times10^{-3}\) after 600 evaluations, and the second reaches the ball after 47. The sentence no longer seems to contradict the \(5.9\times10^{-3}\) and \(5.4\times10^{-3}\) of the single runs. |
| my C6.2, the other audit's O2 | 456 | Verbatim. Correct: the last refinement changes the values by at most \(6.2\times10^{-5}\) in the other audit's computation and \(1.46\times10^{-4}\) in mine (C3, point 3). |
| the other audit's O3 | 497 | The description of the comments and the mathematics are correct (D3). The last clause is exact for only one of the two scripts (D4). |

### D3. The mathematics of the sentence added to §7

**The comments.** `polytope3d_all.py` calls the circles \(v^\perp\) the place "on which A is not smooth (IK has ridges there)". The docstring of `singular_circles` in `polytope3d_check.py` says "A is not smooth and IK has ridges and corners" there. The sentence describes both correctly.

**Differentiability.** By Lemma 2.2, \(A'(u;w)+A'(u;-w)=-h_{Z_u}(w)\).

- For an origin-symmetric polytope, \(\omega_u\) is positive on a set of positive \(\sigma_u\)-measure only if an edge lies in \(u^\perp\). A vertex \(v\) in \(u^\perp\) without an edge contributes only the directions \(\pm v/|v|\).
- So if \(u^\perp\) contains no edge, \(A'(u;\cdot)\) is linear. Since \(A\) is locally Lipschitz, \(A\) is then differentiable at \(u\).
- If \(u^\perp\) contains an edge, \(\omega_u>0\) on an arc, so \(h_{Z_u}(w)>0\) for every \(w\neq0\). This is the conical point of \(IK\) described in §5.4.

**Numerical check** (`code_audit2/ridge_check.py`, part 1). I used exact section areas and Richardson-extrapolated one-sided derivatives. The test bodies are the cube, the octahedron and a random origin-symmetric polytope with 14 vertices. Each difference step is kept below 5% of the distance from \(u\) to the nearest plane \(v^\perp\) that does not contain \(u\).

- **On the circles.** I took nine points of circles \(v^\perp\), three per polytope, each with four directions \(w\), including the direction across the circle. There \(|A'(u;w)+A'(u;-w)|\le3.5\times10^{-8}\). The largest value occurs at a point \(1.9\times10^{-4}\) rad from an edge direction, where the step must be \(5\times10^{-6}\). At the other eight points the sums are at most \(4.9\times10^{-10}\).
- **At edge directions.** At nine edge directions, three per polytope, the sums lie between \(-11.1\) and \(-0.014\). The smallest kink belongs to an edge whose two facets have outer normals only \(1.8^\circ\) apart.

**First-order error only from the conical points.** My computation `santalo3d_polytopes.py` adds the edge directions to its cube-sphere grids, but not the circles.

- **Cube and octahedron.** Successive refinements change the cube's value by \(4.6\times10^{-5}\) and then \(1.1\times10^{-5}\), and the octahedron's by \(5.6\times10^{-5}\) and then \(1.4\times10^{-5}\). The changes shrink by a factor of 4 each time the grid spacing halves, which is second-order convergence. So leaving the circles unsampled causes no first-order error, as differentiability across them predicts.
- **Other bodies.** The cuboctahedron, the prism and random polytope 4 also converge at second order. The other random polytopes converge more slowly, but just as slowly in `polytope3d_all.py`, which samples the circles densely. For random polytope 1, the last refinement changes the value by \(4.9\times10^{-5}\) in my computation and by \(4.7\times10^{-5}\) in that one.

### D4. Optional (not required): the last clause of line 497

**`polytope3d_all.py`.** This script adds \(\pm\) the normalized cross product of every pair of vertices, shifted by \(10^{-10}\) to avoid degenerate incidences. These directions include every edge direction. So for this script, the one behind the §5.4 values, the clause holds.

**`polytope3d_check.py`.** This script samples each circle only at the parameters \((k+\frac12)2\pi/M\), with \(M=20000\), \(50000\) and \(200000\) for \(N=5\cdot10^4\), \(2\cdot10^5\) and \(8\cdot10^5\).

- **Distance to the conical points.** Part 2 of `ridge_check.py` shows that none of the 24 edge directions of the cube or of the octahedron is among these samples. The nearest sample is half a step away: \(1.571\times10^{-4}\), \(6.283\times10^{-5}\) and \(1.571\times10^{-5}\) rad.
- **Effect on the values.** Part 3 measures the consequence for the script's values with circles.
  - Without additions, my run reproduces the stored values of `polytope3d_check.txt` digit for digit: 0.8062352 and 0.7290826 at \(N=5\cdot10^4\), and 0.8062302 and 0.7290405 at \(N=2\cdot10^5\).
  - Adding the exact edge directions lowers the cube and octahedron values by \(4.5\times10^{-5}\) and \(1.1\times10^{-4}\) at \(N=5\cdot10^4\), and by \(1.8\times10^{-5}\) and \(4.5\times10^{-5}\) at \(N=2\cdot10^5\).
  - These shifts are proportional to \(1/M\), so they are a small first-order residual.

**Why it is optional.** No value of the paper depends on the clause. §5.4 quotes the values of `polytope3d_all.py` and `santalo3d_polytopes.py`. §7 lists `polytope3d_check.py` only for the exact section areas, the ball control and the first-order error of a grid maximum.

**The proposed text.** The other audit proposes the same correction as its O4, and its text is correct:

- "samples exactly" holds up to the deliberate shift of \(10^{-10}\);
- \(1.6\times10^{-4}\) rad bounds the distances above at every \(N\).

Its Old text occurs exactly once in Revision 2. A scratch copy with the replacement builds cleanly: 15 pages, a clean final log, and extracted text that differs from that of the stored `main.pdf` only in this clause. I endorse that text rather than propose a second wording.

Old:
```tex
from the conical points described in \S\ref{sec:numsantalo}, which are among the sampled directions.
```
New:
```tex
from the conical points described in \S\ref{sec:numsantalo}, which \texttt{polytope3d\_all.py} samples exactly and the circle samples of \texttt{polytope3d\_check.py} approach to within $1.6\times10^{-4}$ radians.
```

### D5. Build and formalities

- **Build.** I built `main.tex` alone in a fresh directory in `/tmp`, with four compilation passes in non-stop mode with halt on error.
  - Every pass exits with code 0.
  - The result has 15 pages and 25 fonts, all embedded.
  - The final log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The text has no "??".
- **Text.** The text extracted from the fresh build is identical to that of the working-tree `main.pdf`.
- **Metadata.** The title, the author "Curated by Paata Ivanisvili" and the empty Creator and Producer fields are unchanged.
- **Acknowledgment.** It is still exactly "This work was done with Grok Bot and Cursor agents."
- **Names and e-mails.** `main.tex` contains no e-mail address, and the words added in Revision 2 contain no company, product or tool name.

**New script in `code_audit2/`.**

- `ridge_check.py` (md5 `b76688b8c82bd631c076b7604162f395`) writes `ridge_check.txt` (md5 `654b373f61a02f525dcc6e7537cc1e34`).
- Part 1 uses its own exact section areas. Parts 2 and 3 import the routines of `code/polytope3d_check.py` unchanged, after setting `sys.dont_write_bytecode = True`.
- I ran it in a copy in `/tmp`. It takes 14 s, and its error stream is empty. No bytecode was written anywhere in `paper/busemann-petty-5/`.

---

## Confirmation round (revision 3)

### Verdict: PASS

Revision 3 makes exactly one change: the optional correction D4 of the previous round, which is the other audit's O4. It is applied verbatim and is correct. The fresh build is clean. **No further change is required.**

**Files checked**

| file | md5 | notes |
|---|---|---|
| `main.tex` | `471cf8a6421ac0978aec0d906917375f` | 555 lines; identical to the file in commit `02ff9dc7` |
| `main.pdf` (working tree) | `aaff4241bd9b32dc81a348d836e36ce1` | 15 pages |
| comparison base: `main.tex` of commit `0412635e` | `c772e961d8d288908c33310c04043729` | 555 lines |

I checked both md5s at the start of this round and again after writing this section.

### E1. The change

- **Only the clause changed.** Only line 497 differs from the base. Replacing the Old text of D4 by its New text turns the base into Revision 3 byte for byte. So the clause was applied verbatim, and nothing else changed.
- **The clause is correct**, as shown in D4. `polytope3d_all.py` samples every edge direction, up to its deliberate shift of \(10^{-10}\). The circle samples of `polytope3d_check.py` come within \(1.571\times10^{-4}\) rad of these directions at \(N=5\cdot10^4\), and closer at larger \(N\) (`ridge_check.txt`, part 2).
- **Grammar.** The sentence still reads correctly: "which" is the object of both "samples" and "approach".

### E2. Build and formalities

- **Build.** I built `main.tex` alone in a fresh directory in `/tmp`, with four compilation passes in non-stop mode with halt on error.
  - Every pass exits with code 0.
  - The result has 15 pages and 25 fonts, all embedded.
  - The final log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The text has no "??".
- **Text.** The text extracted from the fresh build is identical to that of the working-tree `main.pdf`. It is also identical to that of the scratch build with the D4 text from the previous round. Compared with the text of the Revision 2 PDF, only the words of this clause differ.
- **Metadata.** The title, the author "Curated by Paata Ivanisvili" and the empty Creator and Producer fields are unchanged.
- **Acknowledgment.** It is still exactly "This work was done with Grok Bot and Cursor agents."
- **Names and e-mails.** `main.tex` contains no e-mail address, and the words added in Revision 3 contain no company, product or tool name.

This round adds no files to `code_audit2/`.
