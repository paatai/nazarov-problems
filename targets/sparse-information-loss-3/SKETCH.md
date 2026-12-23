Curated by Paata Ivanisvili

# N028, third pass: which power of [w], and of the norm, is lost by one operator or a finite family — sketch and outcome

Started 05:48 PT, Tuesday 22 December 2026. First version 06:05 PT, final version 06:29 PT. Outcome: theorems, see `constructor_A.md`.

## 0. The question as posed in the task was already answered in the previous target
The task calls operators without the Janson-Uchiyama condition (J), "for example ONE Riesz transform", open. `targets/sparse-information-loss-2/constructor_A.md` (md5 12e5317187600cdd4a09f6a8d7edd6a6) proves for R_1, n >= 2, all p:
the loss is exactly [w]_{A_p}^{theta_p}, theta_p = (1/2) max(1, 1/(p-1)) (Theorems 1(a), 2(a), Corollary 3(b)); the power of the norm is 2, up to one logarithm in the upper bound (Theorems 5, 2(a)).
The idea in the task (weights of one variable) is the proof of Theorem 2(a) there. This pass does the second item of the task: the classification for homogeneous multipliers of degree 0.
Left open there: (O1) one-sided kernels; (O2) (J) with common zeros of the Omega_j (p = 2: exponent of [w] only located in [1/4, 3/8]); (O3) the power of the norm with common zeros.

Notation: N = max ||T_j||_{L^p(w)}, K = [w]_{A_p}, Z = common zeros of the Omega_j on the sphere, m_w, m_sigma = packing constants.

## Idea 1 (O1): drop the non-degeneracy — PROVED (Theorem 1)
One visible direction u_0 is enough if the cubes are good (random lattices). ||A_S|| <= C K^{theta_p} N for every family; sharp if and only if (J) fails.

## Idea 2 (O2, lower bound): core and peaks — PROVED (Theorem 2(a))
sigma: core of mass 1, background annuli of mass 1/N; w: peaks at 2^{-i}u, u in Z. K = N^{2p-1} (p <= 2), norm N, sparse operator N^2. Gives mu_p; 1/3 for p = 2.
First version with tubes around the ray of direction u: works too, but needs a rounded end of the tube; peaks at points are simpler. A peak with alpha = n (logarithm) FAILS to give the clean power; n < alpha < n + p works without logarithm.

## Idea 3 (O2, upper bound): rigidity — PROVED if |Z| = 0 (Theorem 2(b))
If w-heavy and sigma-heavy parts do not see each other, sigma is close to a measure on a null cone; by (J) (Uchiyama's theorem) such a measure cannot have constant T_j nu off the cone. So a disjoint family of sets F(R) exists. Exact exponent mu_p, no logarithm.

## Idea 4 (O3): the power of the norm — PROVED for (J), |Z| = 0, and for all real-analytic families in the plane (Theorem 4)
Without (J) there are limit measures (lines with constant density). In the plane they always have infinite density at the invisible point: graph-Laplacian identity for Omega_j on the lines. n >= 3 without (J): OPEN (property (D)).
Tried for n >= 3: averaging over dilations reduces (D) to homogeneous measures of degree d in [n, n+1/2]; the positivity of the Fourier transform that is used for n = 2 is not available for measures on curves. No result.

## Idea 5: common zeros of positive measure — only examples (Proposition 5)
Steps in visible directions: K = N^{ps-1}, sparse operator N^s. For n >= 3 larger losses than K^{mu_p}. The upper bound is open: the argument of Idea 3 needs that a positive measure on the closed cone of the invisible points (now with interior) cannot have constant T_j nu on the
visible points; for special Omega_j this may fail, so the answer may depend on more than Z.
