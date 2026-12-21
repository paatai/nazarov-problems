Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N118, Busemann's inequality for k-intersection bodies)

Audited version: `constructor_A.md`, md5 59b3d808f52a4c73c9d0de36bab720ec (checked before the audit), with `code_A/`, against the sheet `problems/N118-*/problem.tex`. Audit: 21 December 2026, 14:07-14:40 PT.
The file `blind_reconstruction_A.md` was not read. Nothing outside `audit_hostile_A.md` and `code_audit_A/` was written; no git command that writes was used.

## 1. Verdict

**No fatal error found.** I re-derived every step of the proofs by hand from the definitions; the programs in `code_audit_A/` are evidence only.

| Item | Verdict |
|---|---|
| Normalization (2.1)-(2.2), Lemmas 1, 2, 3 | VALID |
| Theorem A (inequality; equality cases) | VALID |
| Theorem 1 (a) | VALID |
| Theorem 1 (b) | VALID |
| Theorem 1 (c) | VALID |
| Corollary 2 | VALID |
| Theorem 3 (Part I, Part II, uniform statement) | VALID |
| Theorem 4 (inequality, equality cases, examples (i)-(iv)) | VALID |
| Proposition 5 (a), (b) | VALID; its Addition (N/k an integer) VALID WITH FIX F3 (wording of the approximation step) |
| (8.1) | VALID; credit for N/k = 2 in FIX F2 |
| Section 10 (literature) | VALID WITH FIXES F1, F2 (credit) |
| Section 12 (sheet text) | VALID WITH FIX F4: use `code_audit_A/n118_sheet.diff` |

All fixes are minor and fully specified in Section 3. None changes a theorem or its proof. **Novelty:** Theorem 1 for general star bodies and k >= 2 is new as far as I can tell; two classes of invariant bodies
(k = 2 in C^m, k = 4 in H^m) were already known and are not credited in the audited file (F1).

## 2. What was checked by hand

### 2.1 Normalization and the statement on the sheet
* Polar coordinates in H (dimension k) and H^perp (dimension n-k) and int_{H^perp} G = int_H \hat G (kernel exp(-2 pi i x.xi), constant 1) give rho_L^k = (k/(n-k)) T_k rho_K^{n-k}. Balls: (k/(n-k)) lambda(k) = kappa_{n-k}/kappa_k, as the
  definition requires. Ellipsoids: \hat F(xi) = |det A| lambda(k) |A^t xi|^{-k}; so I_k(AK) = |det A|^{1/k} A^{-t} I_kK and |I_k(AK)|^k/|AK|^{n-k} does not depend on A.
* Both sides of (5) on the sheet have degree n(n-k) under dilations of K. So (5) with equality for balls is exactly |I_kK| <= |I_kB_K|, and C_{n,k} = kappa_n^{2k-n} kappa_{n-k}^n / kappa_k^n as on the sheet.
* k | n and k < n/2 give l = n/k >= 3. For l = 2 (k = n/2) there is equality for all K; this case is correctly excluded.
* k = 1: rho_{I_1K} = |K n theta^perp|/2, C_{n,1} = 2^{-n} kappa_{n-1}^n/kappa_n^{n-2}; Theorem 1(b) is Busemann's inequality with the right constant and the right equality cases (n >= 3).

### 2.2 Lemmas 1-3
* Lemma 1. Exponents: t^{n-z-1} t^{-n} dt with r = 1/t gives r^{z-1} dr. Both uses of Fubini need only 0 < Re z < n. The transform does not depend on the choice of G. The Gaussian gives lambda(k).
* Lemma 2. The partial sums a_2+...+a_j <= n-a_1 < n, so all partial convolutions converge absolutely; degree -(l-1)n+(n-z_1)+(l-2)n = -z_1. The regularized functions F_i^e are in C_c^infty(R^n) (they vanish near 0), are bounded by C|x|^{-n+a_i},
  and their transforms by C|xi|^{-a_i}, uniformly in e. The two limits are justified, because |x|^{-a_1} and |xi|^{-(n-a_1)} are locally integrable (0 < a_1 < n). For l = 2 the statement is Parseval's formula on the sphere. Complex exponents are allowed.
* Lemma 3. chi_e(U) can be a function of tr U; so it is invariant under conjugation by O(n). Averaging (2.1) over rotations is legitimate because (U^{-1}H)^perp = U^{-1}H^perp. The function u^e is smooth on S. Injectivity: for k = 1 trivial; for k >= 2 average over
  H in a hyperplane (k <= n-1) and use the theorem of Minkowski and Funk for even continuous functions. This also gives uniqueness of I_kK. So the formula holds in the limit for merely continuous rho_K, and \hat F = ((n-k)/k) ||.||_L^{-k} as distributions.

### 2.3 Theorem A
* Finiteness: Phi = O(|x|^{-k_1}), k_1 < n, and G has compact support, so J < infinity and J* < infinity.
* (4.1): r = s rho_{K_1}(theta) gives r^{n-k_1-1}dr = rho^{n-k_1} s^{n-k_1-1}ds. Correct.
* Level sets: {F_i > t} = t^{-1/(n-k_i)} int K_i and {G > s} = (2-s) int K_1. No convexity is used. The volumes give F_i* = ||.||_{B_i}^{-(n-k_i)} and G* = g(||.||_{B_1}).
* (R) is used with l functions and l-1 variables; the theorem of Brascamp, Lieb and Luttinger allows this (nonnegative measurable functions whose superlevel sets have finite measure).
* Constants: f_i^0 = ||f_i||_{L^{n/(n-k_i)}(sigma)}; (3.1) with f_i = 1 gives prod lambda(k_i). So (2.3) is sharp. Zeros of f_i are allowed in the inequality (monotone limit).
* Equality. U = F_3*...*F_l has degree -(k_1+k_2) in (-n,0) and its superlevel sets are dilates of one star body M. J <= J_1 is Riesz's inequality; J_1 <= J* needs int_B U* <= int_B F_3* * ... * F_l* for centred balls B, and this follows from (R) with the set
  {U > t} of volume |B| (all volumes occur). Since J_1 is finite, equality of the integrals gives equality for almost all (s,t,tau). The map to (a,b,c) is a diffeomorphism onto (1,2) x (0,infinity)^2, and the triples with strict triangle inequality form a non-empty open set.
* Burchard, Theorem 1 (author's preprint, read): "Let A, B and C be measurable sets of finite positive measure in R^n ... If |alpha-beta| < gamma < alpha+beta, then there is equality in J(A,B,C) <= J(A*,B*,C*) if and only if, up to sets of measure zero, A = a+alpha E,
  B = b+beta E, C = c+gamma E, where E is a centered ellipsoid, and a, b, and c = a+b are vectors in R^n", with J(A,B,C) = iint 1_A(y)1_B(x-y)1_C(x)dydx. This is what is used. Centroids of symmetric sets are 0; star bodies that agree almost everywhere are equal.
* (Remark, no fix needed.) To pass from K_2 to K_i it is enough that convolution is commutative; the symmetry of (3.1) in the index 1 is not needed.
* Converse: J is multiplied by |det A|^{l-1} and the right side by prod |det A|^{(n-k_i)/n} = |det A|^{l-1}. Correct.

### 2.4 Theorem 1 and Corollary 2
* (a): dominated convergence with the majorants C|x|^{-n+k_i} on the right, uniform convergence on the left. The right side of (2.3) depends only on the volumes |K_i|.
* (b): rho_L^{lk} = rho_L^n. Correct. (c): (2.1) for H^perp says K = I_{n-k}L; C_{n,k}C_{n,n-k} = 1; L is a centred ellipsoid if and only if K is.
* Corollary 2: r = n-jk satisfies 1 <= r <= n-2, l = j+1 >= 3; every centred ellipsoid E is I_r of a dilate of E°, whose volume depends only on |E|; so I_rB_{K_{j+1}} = B_E. For E a ball equality holds only for balls. Correct.
* If k divides n, Corollary 2 for balls E follows from (b) by Hoelder's inequality; if all k_i divide n, (a) follows from (b) in the same way. The new content is in the other cases.

### 2.5 Theorem 3
* (6.2): ((n-k)/k)(|L|/kappa_n)^{k/n} <= rho lambda(k)(|K|/kappa_n)^{(n-k)/n} with equality for balls at rho = 1; so the k/n-th power of the volume ratio is at most rho. Correct.
* Part I, Step 1: conj(T_zf) = T_{conj z}(conj f) for even f; m factors with exponents z, conj z (m/2 times each) of sum ms = n; Theorem A for the continuous function |f| (zeros allowed). For m = 2 it is an isometry.
* Step 2: G_w represents u_w for the exponent z(w); at most n+1 derivatives give a polynomial bound in |w|, uniformly on the strip, because 0 < s_1 <= Re z(w) <= n/2. |u_w|^{n/(n-s_0)} = f^p on Re w = 0 and |u_w|^{n/(n-s_1)} = f^p on Re w = 1; Hoelder's exponents are m and m'. The three lines theorem
  allows polynomial growth. The extremal g = (T_kf)^{p'-1} is smooth, because T_kf > 0 is smooth.
* Step 3: u'' = (psi'(s/2)-psi'((n-s)/2))/4; one-sided bound for the interpolation error from u'' <= M; all fractions re-computed: log rho <= n/(4m^2(m+2)) + 1/(2m^2), (1/k)log rho <= 1/(4m^2)+1/(nm) <= k^2/n^2+2k/n^2 <= 3k^2/n^2. Correct (k >= 1 is used in the last step).
* Part II: (6.3) by integrating over {1 < nu < 2}; exponent n-2-(n-k-1)p = p-2 because (n-k)p = n; the partial transform is integrable because n-k > 1. (6.4): I obtain the constant 2^p p(2/(p-1)+1/(2-p)) when the function is cut at half the height t; it is at most C/(p-1) for p <= 3/2. For
  3/2 <= p < 2 interpolation between 3/2 and 2 keeps the constant bounded, so nothing degenerates as k -> n/2 (p -> 2). As p -> 1 the factor C/(p-1) <= Cn/k is harmless. Powers of pi and of 2 cancel. In Stirling's formula the main terms give exactly -n log A_p; the rest is at most (1/2)log n + 1.
  So rho <= C n^{3/2}. Correct.
* Uniform statement: the two bounds balance at k = n^{2/3}(log n)^{1/3}. Correct.

### 2.6 Theorem 4
* (7.1) is Lieb's inequality with the kernel |w|^{-k} on R^N, p = 2N/(2N-k), 0 < k < N; lambda_N(k) = c_{N,k}. The extremal functions are quoted correctly (Lieb and Loss, Theorem 4.3).
* Identity: \hat F(.,zeta) is the transform of |y|^{-(N-k)} \hat phi_{y/|y|}(|y|zeta) (integrable in y); the multiplication formula and (6.3) for the function \hat F Gamma of degree -2N give B(f,g); r^{N-1} r^{-(N-k)} = r^{k-1}. Correct. The Cauchy-Schwarz step pairs the variables correctly:
  for fixed e the point r zeta runs through R^N, for fixed zeta the point re does.
* Transitivity is needed twice: of the first projection for ||phi_e||_p (function f), of the second one for ||chi_zeta||_p (function g). g = h^{p'-1} is G-invariant because T_k commutes with O(n). Constant: f = g = 1 gives equality in all three steps. Correct.
* Equality: both factors in (7.3) are extremal for almost all e, zeta; the FT of (c^2+|w-a|^2)^{-(2N-k)/2} is c^{-(N-k)}exp(-2 pi i a.xi)m(c|xi|); m is strictly decreasing and finite at 0 because N-k > 0; Fubini gives c_e and C_e constant and a_e linear in e. Correct.
* Examples. (iii) G = {(R_q,R_q)}, R_q = right multiplication by a unit quaternion on H = R^4. R_q is in SO(4), and for unit y, y' the quaternion q = y^{-1}y' gives yq = y'. So both projections are transitive and the hypothesis holds; 3 does not divide 8. (ii), (iv), (i) are clear.
* **Independent proof for example (iii).** Invariant functions on S^7 are functions on S^4 (Hopf map); degree 2j on S^7 corresponds to degree j on S^4. The operator T_3 has the eigenvalues (-1)^j pi Gamma(j+3/2)/Gamma(j+5/2), which are those of the kernel |u-v|^{-3} on S^4 composed with u -> -u.
  So the inequality in this class is Lieb's inequality on S^4 with exponent 8/5. The constant and the equality cases agree. The kernel is positive, so in this class I_3K exists for every K.

### 2.7 Section 8
* Proposition 5(a): (M) for chi = phi_e and chi = chi_zeta, Hoelder with exponents (p',p), Minkowski's inequality for p <= p'. The order of the mixed norms is right. All steps are equalities for f = g = 1.
* (b): \int R_chi v = int V|\hat chi|^2 = iint chi chi' Q; the superlevel sets of Q_+ are dilates of one set; Riesz, then (S)_{N,k}, then (7.1). Correct. (M) is affine invariant (checked: both sides get the factor |det A|^{-2+k/N}).
* Addition: R_chi = T_k M_chi, M_chi >= 0, R_chi >= 0. This is needed for odd N/k: there Theorem A bounds int (T_kv)^l, which does not give (S)_{N,k} when T_kv changes sign. The file does not claim more. Fatou needs pointwise convergence of the transforms (F3).
* (8.1): correct for all real k = N/l > 0, l >= 2. The left side may be infinite at single directions (cube, k >= 2), but it is integrable.
* Consequence for n = 2^j, 0 < k < 1: correct (start: N = 1, where (S) is trivial and (M) is Lieb's inequality on the line). In the notation of arXiv:2601.20117 it gives the inequality of Theorem 14 there (not its equality cases) for n = 2^j and **all** p in (-1,0),
  without the condition n/|p| in N; the authors ask whether this condition can be dropped. (For a convex body K not star-shaped about 0 use f(u) = (n-k) int_0^infty 1_K(ru) r^{n-k-1} dr <= (n int_0^infty 1_K(ru) r^{n-1} dr)^{(n-k)/n}.) Only a remark; not on the sheet.
* "Ruled out": u is strictly convex on (0,n/2), so interpolation always loses. For k > N/2 the eigenvalues of T_k^{(N)} grow like j^{k-N/2}, so (S)_{N,k} fails. Correct.

### 2.8 Remark: which bodies are covered when k = 2, 3 (used in one sentence of the sheet patch)
Let A_xi(t) = |K n {x.xi = t}|. From ||x||_K^{-n+k} = (n-k) int_0^infty s^{-n+k-1} 1_{sK}(x) ds one gets T_kf(xi) = (n-k) int_0^infty s^{k-1} \hat A_xi(s) ds for smooth K. Hence
rho_{I_2K}(xi)^2 = (1/(2 pi^2)) int_R (A_xi(0)-A_xi(t)) t^{-2} dt and rho_{I_3K}(xi)^3 = -(3/(8 pi^2)) A_xi''(0). For an origin-symmetric convex body A_xi(t) <= A_xi(0), so the first expression is positive. If the boundary is C^infty with positive curvature, then
(K_t+K_{-t})/2 + ct^2B is contained in K_0 for the sections K_t, and the Brunn-Minkowski inequality gives A_xi''(0) < 0. So I_2K and I_3K exist for these bodies (Lemma 3), and Theorem 1(b) is not restricted to bodies near the ball. The constants were checked on the ball, the second formula also for a
non-ellipsoidal K in R^7 (Part D of `audit_star_bodies.py`, 7 digits).

## 3. Fixes

**F1 (credit, Section 10 and the "Verdict" line there).** Replace the item "For `S^1`-invariant bodies in `C^m`, `k = 2`, Theorem 1 is contained in a complex Busemann inequality; compare arXiv:2304.00794. Theorem 1 needs no symmetry." by:

> Let `m >= 3`. If a star body `K` in `C^m = R^{2m}` is invariant under multiplication by complex numbers of modulus 1, then so is `I_2K` (uniqueness), hence `pi rho_{I_2K}(theta)^2 = |K n (C theta)^perp|`, and Theorem 1(b) for `(n,k) = (2m,2)` is the complex Busemann intersection inequality of
> Saroglou and Wannerer [SW25, Theorem 1.3 and Remark 1.2]. In the same way their quaternionic inequality gives `(n,k) = (4m,4)` for bodies in `H^m` that are invariant under unit quaternions. arXiv:2304.00794 proves volume inequalities only for exponents `p >= -1`, so not for `k = 2`. Theorem 1 needs no symmetry.
> [SW25] C. Saroglou, T. Wannerer, *Complex and quaternionic analogues of Busemann's random simplex and intersection inequalities*, Math. Ann. 393 (2025), no. 2, 1797-1825, DOI 10.1007/s00208-025-03279-3; arXiv:2409.01057.

In the "Verdict" line replace "Theorem 1 for `k >= 2`" by "Theorem 1 for `k >= 2` (except for the two classes of invariant bodies in [SW25])".

**F2 (credit for (8.1)).** After "(8.1) shows that it does for all `k = N/l`, for instance `k = 2`, `N >= 4` even." add: "For `l = 2` this follows at once from Parseval's formula on the sphere and the inequality of Haddad and Ludwig for radial mean bodies [HL22]; for `l >= 3` Theorem A is needed."

**F3 (Section 8, last sentence of the Addition).** Replace "General `chi`: approximation in `L^{2N/(2N-k)}` and Fatou's lemma." by "General `chi`: the cut-offs `chi(w)eta(w/R)` converge in `L^1` and in `L^{2N/(2N-k)}`, so their transforms converge uniformly; use Fatou's lemma."

**F4 (Section 12).** Replace the sheet text by the patch `code_audit_A/n118_sheet.diff`. Differences: the credit [SW25] and [HL25] is added; the known cases go to "Previous results"; "claimed, audit pending" is replaced by the final status; the class of functions chi in the open inequality is stated; the equality
argument is included in the short proof.

## 4. What was checked by computer (`code_audit_A/`; own programs, evidence only)

* `audit_star_bodies.py`. (A) The definition itself: for non-ellipsoidal K without symmetry and (n,k) = (6,2), (5,2), (7,3), |L n H|_k = |K n H^perp|_{n-k} for random H, with L computed from T_k: relative error below 1e-14. (B) Quotient ||(T_kf)_+||_{n/k}/(lambda(k)||f||_{n/(n-k)}) for random non-symmetric positive
  f: at most 1 for (6,2), (9,3), (8,2), (12,3), (12,4) and also for the open pairs (5,2), (7,2), (7,3), (8,3); a power iteration that increases the quotient converges to 1.0000000. (C) Theorem A for three different functions and (k_i) = (1,2,3), (2,2,2), (1,3,5), (2,2,3).
* `audit_lq_balls.py`: bodies far from ellipsoids, K = unit ball of l_q^n, by one-dimensional integrals (no harmonics). |I_kK|/|I_kB_K| for (6,2): 0.933 (q=1), 0.988 (q=1.5), 1.000 (q=2), 0.961 (q=4); for (9,3): 0.875, 0.977, 1.000, 0.920. k = 1 (Busemann) as a test of the constants: n = 3: 0.985 (q=1), n = 6: 0.870.
* `audit_formulas.py`: (3.1) with unequal and with complex exponents (Monte Carlo); the closed bounds of Theorem 3 for all k < n/2, n <= 3000: (1/k)log rho is at most 0.21 times 3k^2/n^2 in Part I and at most 1.4 log n/k in Part II, and min times (n/log n)^{2/3} is at most 0.35; Step 1 of Part I for random complex f; the Hopf
  class for (8,3); (8.1) for cubes: 0.876 for (N,k) = (4,2), 0.720 for (6,2), 0.747 for (6,3), 0.571 for (8,2); the consequence of Proposition 5 for n = 4, 8 and k < 1.
* `audit_theorem4.py`: Theorem 4, class (ii) (f depends on |y|, |z|, y.z), for the pairs (8,3), (10,3), (10,4), (12,5), (14,3), (16,3), (16,7), none with k | n: Q <= 1 for random f and after a power iteration. The same program tests the remark of Section 9 on `check_M.py`: the quotients up to 1.011 seen on 32
  angles (also for k = 0.8 and k = 1, N = 2, where (M) is proved) fall to 0.86-0.98 when the same functions are evaluated on 512 angles. So they are a grid effect, as the constructor says, and do not contradict Proposition 5(b).
* The constructor's programs were run again on a copy; the numbers in Section 9 are reproduced (the maximum 1.0005 +- 0.0004 in `check_mixtures.py` is Monte Carlo noise; the quadrature tests above stay below 1). The value 1.12 for (5,2) in Section 8 is correct (1.1124).

## 5. Novelty

**Verdict: NEW AS FAR AS I CAN TELL** for Theorem A; Theorem 1 (k >= 2, general star bodies); Corollary 2 (k not dividing n); Theorem 3; Theorem 4 (k not dividing n); Proposition 5; (8.1) for N/k >= 3 and k > 1. **KNOWN:** Theorem 1 for k = 1 (Busemann); k = 2 for circle-invariant bodies in C^m and k = 4 for bodies in H^m invariant
under unit quaternions (F1). Exact statements (I read the quoted pages myself, except where marked):
* Saroglou-Wannerer, arXiv:2409.01057v2, Theorem 1.3: "Let m in {1,...,n-1} and let K_1,...,K_m in F^n be convex bodies with non-empty interior. If p in {1,2,4} denotes the dimension of F over R, then |K_1|...|K_m| >= ((kappa_{np})^m/(kappa_{mp})^n) int_{Gr_m(n,F)} |K_1 n E|^{n/m}...|K_m n E|^{n/m} dE ... If m >= 2, then equality
  holds in (3) if and only if the K_i are homothetic (real, complex, or quaternionic) ellipsoids centered at the origin." Remark 1.2: "convexity can be replaced with compactness in Theorem 1.3 below as well." With m = n-1 this is F1.
* Adamczak-Paouris-Pivovarov-Simanjuntak, arXiv:2211.16263, Theorem 2.3: "Let f in P_n and let p in [-1,0). Let C be an origin-symmetric convex body with dim(C) >= 1. If p > -1 and n/|p| in N, then |Z_{p,C}(f)| <= |Z_{p,C}(f*)|." Only |p| <= 1, that is k in (0,1].
* Yaskin, arXiv:2208.03882: Question 1 (all real 0 < p < n), "Question 1 has an affirmative answer for p = 1 and p = n-1"; Theorem 3 (factor sqrt(n/(2k)) for the volume radius), Theorem 5 (near the ball). The case of integer n/p is not mentioned.
* Haddad-Ludwig, arXiv:2212.12194, Theorem 1 and Lemma 8: Riesz's inequality for iint f(x)f(y)||x-y||_K^{-q}dxdy with the equality case from Burchard; bilinear, no Fourier transform, no k-intersection bodies.
* arXiv:2601.20117v3, Theorem 15: "Let n >= 1 and let K in R^n be a convex body and p in (0,1] be such that n/p in N. Then, ... (19). ... We do not know if (19) can hold for any p > 1." So (8.1) answers this for p = n/l, l >= 2, p > 1.
* Ellmeyer-Hofstaetter, arXiv:2304.00794v3, Corollary E: exponents 0 < p < 1 or -1 <= p < 0 with n/|p| in N only.
* An unrefereed deposit of December 2026 (DOI 10.5281/zenodo.25199613, on conjectures of Rubin) bounds Radon transforms between Grassmannians, ||Tf||_{N/a} <= ||f||_{N/m}. It gives upper bounds for sections of L = I_kK, not for |L|, because I_k with k >= 2 involves the inverse of a Radon transform. It does not imply Theorem 1. (Judged from its abstract; its proof was not checked.)
* Busemann-Straus and Grinberg, as quoted in Dann-Paouris-Pivovarov, arXiv:1501.02048, (1.11): "if K is a convex body in R^n and 1 <= k <= n-1, then int |K n E|^n dmu_{n,k}(E) <= (omega_k^n/omega_n^k)|K|^k". For L = I_kK it gives int |L n H|^n dH <= c|K|^{n-k}, which is weaker than, and does not imply, a bound
  for |L|. The flag version (arXiv:1902.09076, Theorem 1.2) and Gardner's version for Borel sets (Adv. Math. 216 (2007), 358-386; known to me only from the search report) are of the same type. Milman-Yehudayoff, arXiv:2005.04769, Theorem 1.3, concerns projections.
* Similar names, different operators: the bi-dual m-intersection bodies I_{m,q} of Cai-Leng-Wu-Xi, which are defined by the dual Radon transform R_m^* and always exist (sharp volume inequality: arXiv:2611.34157, Theorem 1.3; fixed points: Lin-Tang, arXiv:2611.23812v2), and the intersection bodies of lower order
  (Lin-Xiong, arXiv:2510.26381, Theorem 1.4). None of these statements concerns bodies with |L n H|_k = |K n H^perp|_{n-k} for k >= 2.

Searches (21 December 2026). A helper ran the systematic part: 155 arXiv queries (all titles since 2022 read), a keyword scan of the 2898 arXiv papers of October-December 2026 in the three relevant classes, works citing Koldobsky-Paouris-Zymonopoulou (33), Yaskin (4), Adamczak et al. (14) and Haddad-Ludwig (16) in OpenAlex,
two other citation indexes, and deposits in open repositories. I repeated seven arXiv queries and two web searches and found nothing further. **Not searched:** MathSciNet, zbMATH and the general scholarly search engines; talks and unpublished notes cannot be excluded. The only citing work of Yaskin's paper that was not opened is T. Li, B. Zhu, Sci. China
Math. 69 (2026), 2711-2728 (paywalled); its abstract is about stability estimates for bodies in terms of their intersection bodies with densities, not about volume inequalities.

## 6. Sheet patch

`code_audit_A/n118_sheet.diff` (apply with `patch -p1` from the repository root). It changes the line "Our progress", adds two known cases to "Previous results", replaces the section "Our progress" and adds eight references (data checked on Crossref). Tested on a copy: the patch applies cleanly; three runs of pdflatex, 5 pages, no errors, no
undefined references, no overfull boxes. I looked at all pages. The disclosure sentence and the audit record line occur exactly once. The status wording assumes that the blind reconstruction also succeeds.
