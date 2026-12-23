Curated by Paata Ivanisvili

# Blind reconstruction A — statements-only brief (target `busemann-k-intersection-2`, problem N118, second attack)

You are a BLIND RECONSTRUCTOR at level 1: hypotheses and claimed conclusions only. Prove or refute the claims below independently, with your own complete
proofs. If you get stuck, ask for `blind_hints_A.md` (level 2) and say so in your report.

**Allowed reading:** this brief and `targets/ROLES.md`; the sheet `problems/N118-*/problem.tex`; `paper/busemann-k-intersection/main.tex` (its results are
verified and may be used); the literature, for example Koldobsky, *Fourier Analysis in Convex Geometry*; Koldobsky–Paouris–Zymonopoulou, arXiv:1105.2629; Yaskin,
arXiv:2208.03882; Lutwak–Zhang, *Blaschke–Santaló inequalities*, J. Differential Geom. 47 (1997); Haddad–Ludwig, arXiv:2207.06375, 2209.10540, 2212.12194;
Burchard, *Cases of equality in the Riesz rearrangement inequality*; standard textbooks; anything else in print. Keep third-party files in /tmp.

**Forbidden:** every other file in `targets/busemann-k-intersection-2/` (constructor report, SKETCH*, NOTE, code, hints, audits) and every other folder under `targets/`;
`STATE.md`, `PROGRESS.md`, briefs; the git history of this target.

**Write only** `targets/busemann-k-intersection-2/blind_reconstruction_A.md` and `targets/busemann-k-intersection-2/code_blind_A/`.

## Setting
n >= 2, S = S^{n-1}. f^(xi) = int f(x) e^{-2 pi i x.xi} dx. A star body is a compact set K = {0} cup {x != 0 : |x| <= rho_K(x/|x|)} with rho_K > 0 continuous and even;
||x||_K is its gauge. For an even f in L^2(S) and 0 < k < n/2 let f_[k](x) = |x|^{-n+k} f(x/|x|) (locally integrable, tempered) and let T_kf be the restriction to S of its Fourier
transform, which is homogeneous of degree -k (for smooth f it is a smooth function; on H_{2j} the operator T_k is multiplication by a constant multiple of
(-1)^j prod_{i<j} (2i+k)/(2i+n-k), and T_k: L^2(S) -> L^{n/k}(S) is bounded for n/2-1 <= k < n/2). Put, for f not 0,
  Lambda(f) = { xi != 0 : |(f_[k])^(xi)| > 1 }  (so |Lambda(f)| = (1/n) int_S |T_kf|^{n/k}),   G_f(y) = int_S f(theta)^2 |theta.y|^beta dtheta,   Gamma(f) = { y : G_f(y) <= 1 }.
For a star body K and 1 <= k <= n-1 the k-intersection body L = I_kK (if it exists) is the origin-symmetric star body with vol_k(L cap H) = vol_{n-k}(K cap H^perp) for all
H in G(n,k); then rho_L^k = (k/(n-k)) (||x||_K^{-n+k})^ on S. I = I_1 up to the factor 1/2; |.| is volume; B_K is the centred ball with |B_K| = |K|; B is the unit ball.
Gamma_beta^o K := { y : int_K |x.y|^beta dx <= 1 }. L_K is the isotropic constant: L_K^2 = (det int_K x x^T dx)^{1/n} |K|^{-1-2/n}.

## Claims
**C1.** Let 0 < beta < 2, beta < n, k = (n-beta)/2. For every real even f in L^2(S), f not 0:
  |Lambda(f)|^{2k} |Gamma(f)|^beta <= |Lambda(1)|^{2k} |Gamma(1)|^beta.
If f is in C^infty(S), equality holds if and only if f = c rho_E^{n-k} for a centred ellipsoid E and a constant c != 0.

**C2.** Let 0 < beta < 2, k = (n-beta)/2, K an origin-symmetric star body, F = ||x||_K^{-n+k}. Then |{|F^|>1}|^{2k} |Gamma_beta^o K|^beta is at most its value for B_K, with
equality for centred ellipsoids, and only for them if rho_K is in C^infty(S). If moreover k is an integer and I_kK exists, then
  (|I_kK|/|I_kB_K|)^{2k} <= (|Gamma_beta^o B_K|/|Gamma_beta^o K|)^beta.
In particular, for n = 5, k = 2 and beta = 1: (|I_2K|/|I_2B_K|)^4 <= |Gamma_1^o B_K|/|Gamma_1^o K|.

**C3.** The same inequalities hold for beta = 2, k = n/2 - 1, n >= 3 (equality for ellipsoids; uniqueness is not claimed). Hence, for n even, 1 <= k = n/2-1, and I_kK existing:
  (|I_kK|/|I_kB_K|)^{1/n} <= (L_K/L_B)^{1/k}.

**C4.** For n/2-1 < k < n/2 and even f in L^2(S): ||T_kf||_{L^{n/k}(sigma)} <= T_k1 ||f||_{L^2(sigma)}, sigma the normalized surface measure.

**C5.** Let n = 2k+1 and suppose that I_kK exists. Then |I(I_kK)| <= |I(I_kB_K)|, with equality only for centred ellipsoids.

Say for each claim: proved, refuted (with a counterexample), or not decided. Numerical evidence alone does not count.
