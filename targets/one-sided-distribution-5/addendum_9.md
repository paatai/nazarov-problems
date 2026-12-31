Curated by Paata Ivanisvili

# N130: addendum to `constructor_9.md` (dependence on the hull, the condition on X) and overview of the texts 6 to 9

Folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026. The texts are frozen; this file changes none of their statements.

## 1. Dependence on sigma [checked, short]

In `constructor_6.md` and `constructor_9.md` all constants are explicit in sigma: Lambda ~ sigma, R_1 ~ sigma, C_3 ~ sigma^2, c_*(sigma) ~ sigma^{-2}, eta_1(sigma) ~ sigma^{-2}, so c(sigma) >= c' sigma^{-4} and C(sigma) <= C' sigma with absolute c', C' > 0.
The factors C_M are at most (C' sigma M)^{C'}; they are always compared with e^{c'M} (absolute c'). The other places where M has to be large are r_0 >= M^3 against sigma M (hulls <= 1/8), and eta_1 D >= 12p, V < 1/8 for D >= 5200 sigma r_0. All this holds for M >= (C' sigma)^{C'}. So M_0(sigma) = (C' sigma)^{C'} is possible, and one may take sigma = M^theta with a small theta >= 0:

> **Corollary Z2.** There is theta_0 > 0 such that the following holds for 0 <= theta <= theta_0. Let f in L^2(R), f not 0, ||f|| <= 1. For all M >= M(f,theta) and all E, Sigma in (-X,0), log_2 X <= e^{M/200}, for which f has the level M and |x| dist(x,Z) <= M^{1+theta} for all x in E and all x in Sigma with |x| >= M^3, we have
>   (1+|E|)(1+|Sigma|) >= min( c' M^{1-4 theta}, M/log^6 M ).

*Proof.* As for Corollary Z1, with sigma = M^theta: if the product is smaller, then |E|, |Sigma| <= c' M^{1-4 theta} <= c(sigma)M, and Theorem Z applies with r_0 = M^3, R <= C' M^{3+theta}. QED

## 2. The condition log_2 X <= e^{M/200} [remark]

It is used twice. (i) In Proposition 1 of `constructor_9.md` for the number of the blocks D with full cells. This is not necessary: for y >= Y_4 = D/(1300 sigma) the remainder is at most 2e^{-(T_0-1)p}(Y_4/y)^p ||h_y||_{L^1}, because V_y = 2 sigma M/y; so the sum over D converges geometrically for every y. (ii) In condition 4. of the hypothesis NL of `constructor_3.md`. By the result A1 in `n130_C3_audit_hostile.md` (Section 3 there, proof by the auditor) that condition can be dropped, also in Proposition 8 of `constructor_3.md` (his Proposition 8').
So with A1 the condition on X in Theorem Z and in its corollaries disappears. I have not checked A1 independently.

## 3. Overview of the texts 6 to 9

| text | base | clusters | mass of a block [-2D,-D] | result |
|---|---|---|---|---|
| 6, Theorems S, T, Corollary U | lattice | hull sigma M/abs(x), otherwise arbitrary | <= c^2/8, or few full cells | f = 0 if the inner part is small; no critical dense chains |
| 7, Theorems V, W | arbitrary | gaps >= lambda, abs(Q-Q) <= c lambda^2/abs(x) | (follows) | the same; power M^{1/4} for this class |
| 8, Theorems X, Y | arbitrary | gaps >= lambda, at most n pieces | <= c lambda/n, distributed in any way | the same; no critical dense chains of this kind |
| 9, Theorem Z, Corollary Z1 | lattice | hull sigma M/abs(x), otherwise arbitrary | <= c(sigma)M, distributed in any way | (1+abs(E))(1+abs(Sigma)) >= M/log^6 M |

"Hull sigma M/abs(x)" in 7, 8 as well: inside of a cluster all critical lags may occur, at all scales.

*Common mechanism.* For far rows the local data (the Fourier transform of f in one cell, or the energy density) are polynomials of low degree in the column variable; so they are determined by columns much farther out, where the clusters are shorter. Hence long lags vanish at far rows; by the log-integral (Lemma 1 of text 6) they vanish at all negative rows, if the set of the lags that are seen at the same time has a measure <= cM/|x|. After that `constructor_3.md` applies.

*What is open.*
1. Arbitrary bases with lags between sigma M/|x| and 1 (clusters of all sizes), or with clusters of very many pieces.
2. Arbitrary bases with heavy blocks (mass >= c lambda/n) at arbitrarily large scales.
3. So there is no power of M for all sets, and there is no counterexample. By Theorem Y (with the mild condition on X) a counterexample to every power of M must show one of the features 1, 2 beyond |x| = exp(M^{1/2}), with lambda and 1/n powers M^{-1/20}; and by Corollary Z2 it cannot live near a lattice.

*Status.* The texts 6 to 9 are not audited yet. They use `constructor_3.md` (audited: valid). The final theorems (T, U, W, Y, Z1, Z2) use Theorem 1 of `one-sided-distribution-3` (audited: valid), hence N134. No literature search was made for these texts, so no novelty is claimed.
