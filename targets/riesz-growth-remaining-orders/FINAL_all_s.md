Curated by Paata Ivanisvili

# Question 10.4 of Jaye and Nazarov: the final theorem as one statement, and a map of its proof (constructor R)

30 December 2026. This file proves nothing new. It says what is proved, where, and with which status. [R4] etc. = `constructor_R4.md` in this folder; [H4], [H5] etc. = `targets/riesz-growth-large-s/constructor_H4.md`, ...; [G], [G2] = `targets/riesz-growth-all-radii/`; [S3] = `targets/riesz-growth-codim-one/constructor_S3.md`; [V] = the paper on all dimensions.

## 1. The statement

**Theorem.** Let d >= 3 and 1 < s < d-1. There is eps = eps(s,d) > 0 such that for every nonzero nice reflectionless measure mu for the s-Riesz transform in R^d
lim_{R -> infinity} R^{-s/2-eps} mu(B(0,R)) = infinity.
In particular mu(B(0,R)) >= R^{s/2+eps} for all R >= R_0(mu). So the answer to Question 10.4 is YES for all s in (1,d-1) and all d.

More precisely, the limit of R^{-g}mu(B(0,R)) is infinite for every g < g(s), where

| s | g(s) in every dimension | larger value under (C) | where | status |
|---|---|---|---|---|
| 1 < s <= 4/3 | there is no such mu | | [Ref] | checked |
| 4/3 < s < 3, s not 2 | g_1(s) = [3s+(3s-2k)(s-1)]/[3+2(3s-2k)], k = ceil(s) | | [G], [R2] | confirmed (two checks) |
| s = 2 | 1+eps(d) | | [G2] | confirmed (two checks) |
| s = 3 | 41/27 = 3/2+1/54 | | [S3] (Theorem S3 in R^4, m = 1/4) + [R7] (deduction, all d) | S3: hostile VALID WITH FIXES (F1 of n055_S3_audit_hostile.md: one quoted lemma, text there), checked line by line by R, blind in work; R7: confirmed (two checks) |
| 3 < s < 5, s not 4 | (2s-1)/3 | | [H2], [H3] | H2, H3 confirmed (two checks each) |
| s = 4 | 2+eps(d) | | [H2] | confirmed (two checks) |
| s = 5 | 8/3 | | [R3], [H3] | R3, H3 confirmed (two checks each) |
| s >= 6 integer | s/2+3/(s^2-7) | 2(s-1)/3 | [H4] (= [R6]); (C): [R3] | H4: hostile VALID, blind: S2 (no concentration of energy) proved, S1 in work; R6: hostile VALID WITH FIXES (given (NG) = [H4, 5.1]); R3 confirmed (two checks) |
| s > 5, not an integer | s/2+3/(2(s-2)) | (2s-1)/3 | [H5]; (C): [H3] | H5: hostile VALID, checked line by line by R, blind in work; (C): H3 confirmed (two checks) |

*Tools (all s, all d):* [R4] (mean potential, thinness): confirmed (two checks; blind: S1 at level 1, S2 at level 2), fixes in ERRATA_R4.md. [R4b] (second level, integers): confirmed (two checks), fixes in ERRATA_R4b_R5_R6.md. [R5]: hostile VALID WITH FIXES (used only in [R6], not needed for the theorem). [H4, Theorem H5] (no concentration of energy): confirmed (two checks).

Status column as of 30 December 2026, 05:57 PT.

(C): s <= 5, or s >= d-3, or d <= 19. All values are > s/2. The number g(s) in the table is what the proofs give, not a conjecture about the truth.

## 2. The proof in six steps (s > 3; the same steps for s < 3 with [G], [R2], [G2])

Suppose mu(B(0,T)) <= C_*T^g for a sequence T -> infinity, g < g(s); theta(x,r) = r^{-s}mu(B(x,r)) <= 1, 0 in E = supp mu. M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)}, **A** = the linear part of the exterior field; k = floor(s)+1.

**Step 1 (a > 0; t is not close to T).** a > 0: ERRATA_R4, item 2 (all s, d). t < T^{1-eps_0}: [H4, Lemma 6.2] (s > 5, all d), [H2, Section 5] and [H3] (s <= 5).
**Step 2 (mean potential, thinness).** [R4, Theorems A, B], all s, all d, no positivity condition: int f p dmu <= T^{-c}a r^2 int f dmu, and E cap B(0,r) lies within T^{eps_1-1}r^2 of an affine plane of dimension <= k, for t <= r <= T^{1-eps_1}. So all scales between h_1 = T^{-1}t^2 (times T^{small}) and T^{1-} are flat over a k-plane.
**Step 3 (integers only: second level).** If s is an integer and dim = s+1, let lam a be the largest eigenvalue of **A** on L_1, t_2 = (M/(lam a))^{1/(s+1)}. *Regime F* (lam T >= T^{eps_*}t_2): [R4b, Theorem C]: E cap B(0,t_2) lies within h_2 = t_2^2/(lam T) (times T^{small}) of an s-plane. *Regime D* (otherwise): the work is done at the scale t_3, t_3^{s+2} = t^{s+1}T, with density al = at_3^2/T there.
**Step 4 (no concentration of energy; growth on flat scales).** [H4, Theorem H5]: in a cluster that is flat over an n-plane, s-1 < n <= s+1, the energy cannot sit on small scales, all d. Hence blow-up limits at flat scales are measures on R^n without defect, where all forms are positive, and the density at 0 (with the energy and the effective field) grows inwards at most with the rate
- 0+ if n = s is an integer ([H4, Prop. 5.1]); 0+ if s is not an integer, n = k (needs the exclusion of floor(s)-planes: [H3, Theorem H4] under (C), [H5] in general);
- 1-beta (beta = beta(s) > 0) if n = s+1 ([H4, Prop. 5.1]); for s = 3 the rate 3/4 (any number < 7/9 is enough): Theorem S3 of [S3] in R^4, used in [R7, Prop. 3.1].
**Step 5 (the last scales).** Below h_1 nothing is known about the geometry of E. The one-centre form gives c_mu <= C h^{A_0}{density, energy and field at the scale h} with
- A_0 = 1 under (C) (field |x|^{1-s}x, [R2, Theorem Q]); in particular for s <= 5 in every dimension;
- A_0 = (s-3)/2 for s > 5 in every dimension (field |x|^{-4}x, [V, Theorem 1.3(a)]; [H4, Lemma 6.1] = [R6, Lemma 2.1]).
**Step 6 (count).** Section 3.

## 3. The count, all cases

Write a = T^{-1-x}, t = T^tau, lam = T^{-l}; a <= C/T gives x >= -o(1). M = at^{s+1} = T^{(s+1)tau-1-x}.

*Non-integers.* Density al = at at the scale t, constant down to h_1 = t^2/T, then rate A_0: c_mu <= T^{o(1)}at h_1^{A_0}, i.e. A_0(2tau-1) >= 1+x-tau-o(1). So tau >= (1+A_0+x)/(1+2A_0) and
log_T M >= (s+1)(1+A_0)/(1+2A_0)-1+x{(s+1)/(1+2A_0)-1}-o(1). For A_0 = 1: (2s-1)/3. For A_0 = (s-3)/2: s/2+3/(2(s-2)). (The coefficient of x is (s-2)/3, respectively 3/(s-2), so x = 0 is the worst case.) See [H5, Section 8].
*Integers, regime D.* Density at_3^2/T at t_3, rate A_1 <= 1 down to h_1, then A_0. With A_1 = 1: at_3^3/T h_1^{A_0-1} >= T^{-o(1)}, which gives 2(s-1)/3 for A_0 = 1 and s/2+3/(s^2-7) for A_0 = (s-3)/2 ([R6, Section 5], [H4, 7.2]). For s = 4 (A_0 = 1, A_1 = 1-beta) one gets 2+eps, and for s = 3 (A_0 = 1) the condition is A_1 < 7/9; A_1 = 3/4 gives 3/2+1/54.
*Integers, regime F.* Density lam a t_2 at t_2, constant down to h_2, rate 1 on [h_1,h_2], then A_0. The result is never smaller than in regime D, because lam a t_2h_2 = at_2^3/T <= at_3^3/T ([R6, 4.1], [H4, 7.3]).
