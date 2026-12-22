Curated by Paata Ivanisvili

# SKETCH_2: N118, second constructor on (5,2); ideas and what happened

Started 02:54 PT, 22 December 2026 (machine blocked for some time). `SKETCH.md` and `NOTE.md` are by the previous worker and were not changed.
Main problem: N118, first open case (n,k) = (5,2). Notation as in `constructor_A.md`.

1. **Real exponents.** The multilinear identity and the Brascamp-Lieb-Luttinger inequality work for real k_i > 0 with sum k_i = n; for n/k an integer (k real) the
   sharp inequality holds for the same reason. This does not reach (5,2): n/k = 5/2 is not an integer, and every form is polynomial of integer degree in F_K^.
2. **Dummy dimensions.** (a) Tensor products F(x)H(y) keep the ratio n/k, and the product body has infinite volume (the radial integrals diverge at one of the two
   coordinate subspaces unless both ratios agree, and then they diverge logarithmically). (b) l_2-sums K + [-1,1] in R^{n+1} give (6,2) for a body built from K in R^5, but only the
   restriction of the transform to the equator is F_K^; the inequality becomes the ordinary trilinear one for K-radial functions with exponential decay.
3. **Power series in F_K^.** For truncated K-radial functions the moments int (f^)^l, l >= 3, increase under symmetrization, and l = 1, 2 are invariant. So int phi(f^) increases
   for phi = alpha t + beta t^2 + sum_{l>=3} a_l t^l, a_l >= 0. Such phi grow at least like t^3 away from the free terms, so they cannot single out the exponent n/k in (2,3).
4. **Splitting R^n = R^a x R^b (method of Theorem 4 of the paper).** Works formally for a != b with Lieb's inequality on R^a and R^b, but then the ball is not an extremal of
   the two Hardy-Littlewood-Sobolev inequalities (exponent b(n-k)/n instead of (n-k)/2), so the constant is not sharp. Sharp only for a = b.
5. **Rearrangement on the Fourier side (survives).** F_K^ is L-radial with L = I_kK. Riesz's inequality for a nonlocal quadratic form in F_K^ gives, for n/2-1 < k < n/2, a sharp
   lower bound for int_K int_M |x.y|^{n-2k} for every star body M, and the optimal M gives Theorem A. Limits: (a) the bound is |Gamma_{n-2k}^oK|, and Petty's inequality says that this is
   at most the ball value, so the conjecture does not follow; (b) cubic forms on the Fourier side do not work: the divergent term int F_K^3 is not invariant under rearrangement on the
   Fourier side; (c) for n - 2k > 2 higher-order forms do not decrease under rearrangement.
6. **Duality in the three-body inequality (survives).** Theorem 2 of the paper with (k,k,1) and third body I(I_kK) gives Theorem B.
7. **Maximizers.** At a maximizer of |I_kK|/|I_kB_K| (if it exists) K is a dilate of I_k(I_kK). Theorems A and B then hold for K and for L = I_kK. This gives no contradiction:
   |IK| and |Gamma_1^oK| can both be much smaller than for the ball. Missing: any inequality that bounds |I_2K| from above when |IK| and |Gamma_1^oK| are small.
8. **Numerics.** Random zonal bodies and local ascent in O(a)xO(b)-invariant bodies (n = 5: a = 1, 2; n = 7: a = 1, 2, 3), without the condition F_K^ >= 0: the conjecture's ratio never exceeded
   1 (`code_A2/ascent_symmetric.out`). With `NOTE.md` this speaks for the conjecture; the missing step for (5,2) is still a method for exponents n/k between 2 and 3.

## Second phase (05:13 PT, after `constructor_A.md` was frozen)

05:22 PT. **Local theorem in the volume metric (done, `constructor_A2.md`).** The Banach-Mazur version is Yaskin's; the L^{n/(n-k)}-version covers tall thin spikes. Corollary: L_K close to L_B.
05:30 PT. **Radon transform form (done, `constructor_A3.md`, Section 2).** In the chart x_1 = 1 the conjecture is || |D_s|^{k-1} Rg ||_{n/k} <= C ||g||_{n/(n-k)} on R^{n-1}. For bodies of revolution and (5,2) this is an explicit
one-dimensional inequality with a half-integral kernel (convolution in log coordinates). No proof: the kernel changes sign, so no rearrangement; the known cases k = 1, k = n/2 and dimension d = 3, 5 for the same
operator do not interpolate with exact constants (same obstruction as in `NOTE.md`, Section 2).
05:34 PT. **Varying k near n/m, m even (done, `constructor_A3.md`, Theorem E).** Lipschitz in k uniformly in K, stability at k = n/m from Christ's theorem, local theorem uniformly in k.
05:43 PT. **Monotone iteration K -> I_kK (done, Proposition G).** Numerically the ellipsoids attract every start in the O(a)xO(b) classes and in the zonal class of (5,2), also for signed functions. This is strong
evidence for the conjecture, but no proof of global attraction.
Rejected: combining Theorem A with a reversed inequality (the identity a^{2k/n} = P(K,M)/Q(I_kK,M), valid for every star body M, only repeats the definition of a); dummy dimension from (6,2) (the
restriction to the equator is right, but a pointwise bound of the transform of K + [-1,1] by a function of (F_K)^ fails for directions with a cone-like section function).
