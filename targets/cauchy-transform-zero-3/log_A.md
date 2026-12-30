Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-3 (complex measures with atoms), constructor A: log

* 10:58 PM PT, 29 December 2026. Started.

## Plan (H = expected, not proved)
**(Q) Criterion by the quadratic differential, all finite complex nu, no structure assumed [H].** q = (Cnu)^2. nu is a solution iff
 (Q1) at |nu|-a.e. x without mass q has a finite approximate limit and Cnu has none;
 (Q2) at every atom z the residue at z of (Cnu_r)^2 tends to 0 (nu_r = nu without the charge in 0<|w-z|<=r); it equals 2 nu({z}) C_r nu(z).
 New compared with item (3) of the sheet: rectifiability is a conclusion, atoms are included. Idea: blow-ups of Cnu take two values +-s, so the limit is the jump of a set of locally finite perimeter.
**(A'') Approximation [H, easy].** Every complex solution is a limit in total variation of elementary solutions with exactly the same large atoms (from the proof of Theorem 1(b) in pv-cauchy-measures-3).
**(M) Masses of purely atomic solutions [H].** Infinite: every summable sequence of non-zero complex numbers. Finite: n=1 always, n=2 never, n=3 iff sigma = sum_{i<j} m_i m_j = 0; n>=4: sigma=0 necessary, and sufficient if no proper subfamily with >= 2 members has sigma=0.
**(E) Sets [H].** Every set with >= 3 points carries a complex solution with >= 3... atoms: (1/(z_j-z_k)) is antisymmetric, so singular for an odd number of points. Two points: only point masses.
**(U) Uniqueness [H].** On E only nu=0: E empty. Only 0 and point masses: E has at most 2 points. No solution without atoms: E purely unrectifiable.

## 11:00 PM PT. (Q) proved in outline [each step checked once]
Let nu = f|nu|, |f|=1, F = Cnu, q = F^2; x without mass, Lebesgue point of f, ap lim q = s^2 finite, F without approximate limit.
 1. s != 0 (else F -> 0).
 2. limsup Theta(x,r) < infinity: at record scales r_k (Theta(x,r_k) >= half of sup_{r>=r_k} Theta) F(x+r_k y)/Theta_k -> 0 in measure, but its dbar tends to pi f(x) lambda, lambda != 0. Contradiction.
 3. All blow-ups F_infty of F at x have values +-s, F_infty = s(2 1_P - 1), and D 1_P = (pi f(x)/s) lambda with lambda >= 0: constant direction. So P is a half-plane (or empty or C) and lambda = (|s|/pi) H^1 on a line of a FIXED direction, or 0.
 4. limsup Theta > 0 (else F has an approximate limit). No limit vanishes near 0: take the largest scale below rho_k with Theta >= c=|s|/pi; the limit there is a line with 2 sqrt(1-d^2/R^2) <= 1 for all R > 1, absurd.
 5. So all limits are lines through 0, F = +-s on the two sides; C_r nu(x) = mean of F over B(x,r) - int_{B(x,r)} conj(x-w)/r^2 dnu -> 0.
Converse: structure theorem + zero-density theorem (sheet, items (1), (2)).
* 11:01 PM PT. constructor_A.md: Theorem 1 with proof written [proved].

## 11:04 PM PT. Goals (1b), (2), (3): results found, to be written
**Approximation [proved in outline].** In Step 7 of the proof of Theorem 1(b) (pv-cauchy-measures-3) take 2J auxiliary points b_k instead of J: the conditions Pi(z_j)=1, Pi'(z_j)=0 are then solvable (matrix (1/(z_j-b_k), 1/(z_j-b_k)^2) invertible). So the approximations have exactly the same large atoms.
**Masses, finite families.** sigma(I) = sum_{i<j in I} m_i m_j. Necessary sigma(J)=0. Sufficient if sigma(I) != 0 for all proper I, |I|>=2: O'Neil's generic existence + compactness (a collapsing cluster I forces sigma(I)=0) [proved].
 n=4 complete [proved by hand]: sigma(J)=0 and sigma(I)=0 for a triple I means m_I = a(1,w,w^2), w = e^{2 pi i/3}. With m_4 = a m the only candidate is z_1=(m-w)(m-w^2), z_2=(m-1)(m-w^2), z_3=(m-1)(m-w), z_4=0; so a solution exists iff m is not 1, w, w^2. Hence for the masses (1,1,w,w^2) sigma=0 but there is NO solution.
**Masses, infinite families [proved in outline]:** every summable family of non-zero complex numbers occurs. Clusters: one main mass at p_n and a chain of tiny masses mu_j with steps D_j = mu_{j-1} mu_j/(mu_0 e_n), e_n = external field (a chain carries a constant force). Schauder-Tychonoff fixed point theorem in a product of discs.
**Sets [proved in outline].** Three points always carry a solution with 3 atoms: m = (1/(z2-z3), 1/(z3-z1), 1/(z1-z2)). If E is not purely unrectifiable, every finite set of atoms is the atomic part of a solution whose density is carried by E: Cnu = e^{b/2} R_+ + e^{-b/2} R_-, b = int_{E''} dw/(z-w), E'' = J small pieces of E; linear system with matrix ~ V diag(l) V^T, V Cauchy matrix.
* 11:09 PM PT. Sections 4 (Theorem 2) and 5 (finite mass families, n=3,4 complete) written [proved].
* 11:11 PM PT. Section 6 (Theorem 3(a): every infinite summable family of complex masses occurs) written [proved].
* 11:12 PM PT. Section 7 (Theorem 4 and remark on prescribed atoms) written [proved].
* 11:13 PM PT. Sections 8, 9 and blind statements written. Next: hostile rereading of the whole text.
* 11:15 PM PT, 29 December 2026. Version 1 frozen (MAIN_READY.txt). Whole text reread once; corrections: 14 eps in Theorem 2, radii in (C), Smirnov class in Section 7.
* 11:16 PM PT. Read the issues of the audit of cauchy-transform-zero-2 (my own text; valid with fixes). Only the wrong theorem number also occurs in the new text: errata_A.md, E1. Next: literature check for finite families (O'Neil), n=4.
* 11:17 PM PT. [credit] O'Neil 1987 read (Def. 3.1.1, Thm 5.1.1, Thm 8.1.1): sufficiency in Theorem 3(b) and n=4 for real masses are his; errata_A.md, E2. New: Theorem 3(a) and the non-real exceptions for n=4.
* 11:17 PM PT. [credit] Newton-Ostrovskyi 2010 for Theorem 4(a): errata E3.
