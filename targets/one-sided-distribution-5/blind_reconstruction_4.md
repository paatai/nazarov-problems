Curated by Paata Ivanisvili

# N130, fourth text: blind reconstruction (Theorem N, Corollary O)

Sources used: EX/targets/one-sided-distribution-5/blind_statements_4.md (md5 e59d10ae034961913262ea19a81e5ad6; no other file of that folder was opened) and my own reports [BR1] = EX/n130_5_blind_reconstruction.md, [BR3] = EX/n130_C3_blind_reconstruction.md.
Black boxes: (J) and (3A) as stated in the file.
Started 10:58, finished 11:06 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem N | **PROVED** (section 1; from the black boxes (J) and (3A)) | 1 |
| Corollary O | **PROVED** (section 2; from N) | 1 |

No hint was asked or received. What my J+ gives beyond this: one paragraph in section 3 (with an appendix, section 4: J+ with the exponent (1-eps)M).

## Plan

Go down through the scales. On a range without critical scales use (J) (m -> m/6); on a block of critical scales use (3A)(i) for F and for conj(F^) and cut F in x and in xi just below the block (m -> 0.9m). After all blocks one more (J) brings E and Sigma into (-8M^3,0),
where only O(log M) dyadic scales remain; then (3A)(ii) finishes. All cut-offs are self-adjoint contractions that act only on |x| or |xi| >= M^3/2; so the final function tends WEAKLY to f, although the number of steps grows with M; this is enough.

(Details below.)

## 1. Theorem N

**Preparation.** Let M be a large member of the sequence, N,E,Sigma,X,J as in the theorem, K the set of the critical scales, a := 1+|E|, b := 1+|Sigma|, so 7^N J a b <= M/log^5 M. Then a,b,J <= M, N <= log M/log 7, and
  (1.1) M_* = 7^{-N-1}M >= (1/7) J a b log^5 M -> infinity.
*Smaller blocks.* Replace each of the N intervals by the smallest interval of integers that contains the critical scales in it, and drop it if it contains none. We get disjoint G_r = [p_r,q_r], r = 1,...,N' <= N, numbered downwards (p_r > q_{r+1}), with at most J elements altogether, K in their union, and
p_r, q_r in K; so 2^{p_r} >= M^3. (M_* is not changed.) For 0 < rho <= infinity let E(rho) := E cap (-rho,0), Sigma(rho) := Sigma cap (-rho,0). We say that *F has the exponent m on rho* if ||F|| <= 1, ||F1_{R_-\E(rho)}|| <= e^{-m}, ||F^1_{R_-\Sigma(rho)}|| <= e^{-m}.
This remains true if rho is increased or m is decreased. By hypothesis f has the exponent M on infinity. For c: R -> [0,1] the multiplication c(x) and the Fourier multiplier c(D) are self-adjoint contractions.

**Lemma 1.1 (range without critical scales).** Let M_* <= m <= M, let F have the exponent m on rho, let q be an integer with 2^q >= M^3 such that no i in K satisfies i >= q and 2^i < rho. Then F' of (J) for R = 2^{q+1} has the exponent m/6 on 2^{q+2}.
Proof. (J) is applied with E' = E(rho), Sigma' = Sigma(rho), X' = X: R >= 2M^3 >= m^2 and log_2(X/R) <= log_2 X <= e^{M_*/50} <= e^{m/50}. Suppose x,y in E(rho) (or in Sigma(rho)), |x| >= R/2 = 2^q and delta m/|x| <= |x-y| <= m^3/|x|. Let 2^i <= |x| < 2^{i+1}.
Then i >= q, 2^i <= |x| < rho, 2^i >= M^3, delta M_*/|x| <= |x-y| <= M^3/|x|; so i in K, a contradiction. (J) gives the bounds outside E(rho) cap (-2R,0), which is contained in E(2^{q+2}); the same for Sigma. QED

**Lemma 1.2 (block of critical scales).** Let M_* <= m <= M, p <= q integers, 2^p >= M^3, q-p+1 <= J, let F have the exponent m on 2^{q+3}. Put Y := 2^p, th := theta(./Y) (theta from (3A)). Then F'' := (1-th(D))[(1-th)F] has the exponent 0.9m on 2^p.
Proof. (3A)(i) is applied to F with (E(2^{q+3}),a), (Sigma(2^{q+3}),b), and to F* := conj(F^) with the roles interchanged ((F*)^ = conj(F)). Y >= M^3 >= 10^9 max(a,b)log m. A set contained in (-2^{q+3},0) meets the column [-2^{i+1}Y,-2^{i-1}Y] only if 2^{i-1+p} < 2^{q+3}, i < q-p+4:
at most q-p+4 <= J+3 <= 4J columns. By (1.1), 4J ab log^2 m <= 28M_*/log^3 M <= c_0m and 4J log m <= c_0m for M large. Hence ||1_{R_-}(D)[th F]|| <= e^{-0.95m}, and for F*: ||1_{R_-}(x) th(D)F|| <= e^{-0.95m} (theta is real, F[th conj(F^)] = conj(th(D)F)).
Now F'' = (1-th)F - th(D)F + th(D)[th F]. (1-th)F is 0 for x <= -Y and at most |F| elsewhere; th(D) = th(D)1_{R_-}(D). So outside E(2^p), on R_-: ||F''|| <= e^{-m}+2e^{-0.95m}. And (F'')^ = (1-th(xi))(F^-(th F)^) is 0 for xi <= -Y, so outside Sigma(2^p), on R_-, its norm is
<= e^{-m}+e^{-0.95m}. Both are <= 3e^{-0.95m} <= e^{-0.9m}. QED

**Iteration.** F_0 = f, m_0 = M, rho_0 = infinity. For r = 1,...,N': Lemma 1.1 with q = q_r+1, rho = rho_{r-1}, m = m_{r-1} (no i in K has i > q_r and 2^i < rho_{r-1}: for r = 1 because q_1 = max K; for r >= 2 because rho_{r-1} = 2^{p_{r-1}} and K has no element between q_r and p_{r-1}),
then Lemma 1.2 with p = p_r, q = q_r. The result F_r has the exponent m_r := 0.15 m_{r-1} on rho_r := 2^{p_r}. At the end Lemma 1.1 once more, with q = i_0 := min{i: 2^i >= M^3}, rho = rho_{N'} (all critical scales are >= p_{N'}; if N' = 0, K is empty). The result G has the exponent
  m_G = 0.15^{N'}M/6 >= 7^{-N'-1}M >= M_*  on 2^{i_0+2} < 8M^3.                                          (1.2)
All exponents that occur lie in [M_*,M]; by (1.1) they are as large as (J) and (3A) require, uniformly.

**Weak limit.** G = T_n...T_1 f, n = 4N'+2 <= 4 log M/log 7+2, where each T_i is c(x) or c(D) with c = 1 on [-M^3/2,infinity) (alpha = 1 on [-1.49R,inf), R >= 2M^3; 1-th = 1 on [-Y/2,inf), Y >= M^3). For a Schwartz function phi
  |<G-f,phi>| = |<f,T_1...T_n phi-phi>| <= sum_i ||(1-T_i)phi|| <= n(||phi 1_{(-inf,-M^3/2)}||+||phi^ 1_{(-inf,-M^3/2)}||) -> 0   (phi-T_1...T_n phi = sum_i T_1...T_{i-1}(1-T_i)phi).
As ||G|| <= 1, G -> f weakly in L^2 along the sequence. (Norm convergence is not claimed and not needed; n may tend to infinity.)

**End of the proof.** Fix B >= 1; use (3A)(ii) for G with m = m_G, a, b_B := Bb and J_1 := 5+3log_2 M: E(2^{i_0+2}) meets [-2^{i+1}a,-2^ia) only if 2^ia < 8M^3, at most 4+3log_2 M indices. J_1 log(2+m) <= C log^2 M <= c_0M_* and J_1ab_B log^2(2+m) <= C B ab log^3 M <= 7CBM_*/log^2 M <= c_0M_*
by (1.1), for M large. So there is w with int_{-b_B}^{b_B}|(wG)^|^2 <= e^{-2c_1m_G}, w >= 1-e^{-c_1m_G} on {|x| <= c_1m_G/b_B}, and m_G/b_B >= M_*/(Bb) >= log^5 M/(7B) -> infinity; so w -> 1 pointwise. Let psi be a Schwartz function with psi^ supported in (-B,B). Then
|<wG,psi>| <= e^{-c_1m_G}||psi|| -> 0, and <wG,psi> = <G,psi>-<G,(1-w)psi> -> <f,psi>, because ||(1-w)psi|| -> 0. So <f,psi> = 0 for all these psi and all B, i.e. f^ = 0. **Theorem N is proved.**

## 2. Corollary O

Suppose that O is false for some theta and f. Then there are M -> infinity and E,Sigma,X with the hypotheses of O for which the set K_theta of the scales counted in O has N := #K_theta < (theta/5)log M elements. As (log 7)/5 < 0.39: 7^N <= M^{0.39theta}, M_* = 7^{-N-1}M >= M^{1-0.39theta}/7 >= M^{1-theta/2} for M large.
* S(M,N) holds: log_2 X <= e^{M^{1/2}} <= e^{M_*/50}, since M_* >= M^{0.61}/7; the other conditions are assumed.
* Every critical scale of S(M,N) is in K_theta, because delta M_*/|x| >= delta M^{1-theta/2}/|x|. So the critical scales lie in N one-point intervals, J = max(N,1) <= 1+log M.
* 7^N J(1+|E|)(1+|Sigma|) <= M^{0.39theta}(1+log M)M^{1-theta} <= M/log^5 M for M large.
Theorem N gives f = 0, a contradiction. **Corollary O is proved.**

## 3. What J+ gives (one paragraph)

Use J+ of [BR3] instead of (J) in Lemma 1.1; nothing else changes. *(a) Weaker definition of critical scales:* i is critical if 2^i >= C_5M and there are x,y in E or x,y in Sigma with 2^i <= |x| < 2^{i+1} and delta M_*/|x| <= |x-y| <= C_4M/|x| (C_4, C_5 absolute; so M^3 is replaced by C_4M in the window
and by C_5M in the range), and X is not needed: E, Sigma may be unbounded sets of finite measure (after the first step they are bounded, as (3A)(i) requires; Y >= C_5M >= 10^9max(a,b)log M holds since a,b <= M/log^5 M). In fact Lemma 1.1, used with the exponent m, forbids only the pairs with
delta m/|x| <= |x-y| <= C_4m/|x|: at every stage a window of constant ratio. *(b) Fewer losses:* J+ as proved in [BR3] gives m -> 0.44m instead of m/6; with 0.9 from Lemma 1.2 one block costs 0.396 > 1/2.6. So 7^{-N-1} and 7^N may be replaced by 2.6^{-N-1} and 2.6^N in S(M,N) and Theorem N, and
(theta/5)log M by (theta/2)log M in Corollary O (2.6^{(theta/2)log M} = M^{0.478 theta}). *(c) Almost no loss in the non-critical ranges:* by Proposition S below, m -> (1-eps)m for every eps > 0. With eps = 1/200 and 3e^{-0.95m} <= e^{-0.949m} one block costs 0.944 > 1/1.07; so 7 may be replaced by 1.07,
and (theta/5)log M in Corollary O by 7 theta log M (1.07^{7 theta log M} <= M^{0.474 theta}); delta, C_4, C_5 are then the (absolute) constants of Proposition S for eps = 1/200. The only remaining loss is the factor 0.95 of (3A)(i) at the critical blocks. *Remarks on Corollary O:* its constant delta is irrelevant
(M_* is larger than M^{1-theta/2} by a positive power of M, so delta may be any fixed positive number, M_f depending on it), and the range 2^i >= M^3 can be kept; so the better counts (theta/2)log M and 7 theta log M hold for the scales counted in O, even with the smaller window delta M^{1-theta/2}/|x| <= |x-y| <= C_4M/|x|.
*(d) Range (independent of J+):* in O one may count only the scales with 2^i >= exp(M^{theta/2}). Indeed, let K contain only these critical scales and put i_0 := min{i: 2^i >= exp(M^{theta/2})}; the only change is J_1 <= C M^{theta/2} in the last step, and (3A)(ii) still applies, because
J_1 ab_B log^2 M <= C B M^{theta/2}M^{1-theta}log^2 M <= c_0M_* and J_1 log(2+M) <= c_0M_*, as M_* >= M^{1-0.39theta}/7 (for the constants 2.6 and 1.07: exponent 1-0.48theta) and theta/2 > 0.48 theta.

## 4. Appendix: J+ with almost no loss

**Proposition S.** For every eps in (0,1) there are delta, C_4, C_5, M_0, depending only on eps, such that for M >= M_0 the hypothesis NL+(M,R) of [BR3] with these constants implies ||F1_{R_-\E_0}||, ||F^1_{R_-\Sigma_0}|| <= e^{-(1-eps)M} for F = (1-alpha(D/R))[(1-alpha(./R))f].
Proof (the iteration of [BR1, 7.2] in the setting of [BR3]). *Parameters, in this order:* eps_1 = eps/4, m_1 = ceil(8/eps_1), gamma = 1/(20m_1), eta = gamma/2, A_* = 64*8^{m_1}, vt <= 1/300 with 3 vt log(4A_*+6) <= eps_1/2, delta = vt e^{-2/vt}/(4 pi e A_*), C_4 = 1000/eta, C_5 >= 8/c_a, 100, then M_0;
N = floor(vt M), n = ceil(M), V_0 = eta C_4M/8 = 125M. S = |Vf|^2, Omega(tau,A) := {x <= -tau R, |xi| <= A|x|} cup {xi <= -tau R, |x| <= A|xi|}, sigma(tau,A) := int int_{Omega(tau,A)}S <= 1.
*One step:* if 0.55 <= tau-gamma, tau+gamma <= 0.65, 16 <= A <= A_*, then for M >= M_0
  sigma(tau+gamma,A/4) <= e^{-eps_1M} sigma(tau-gamma,2A) + e^{-(2-4eps_1)M}.                               (4.1)
Repeat [BR3, sections 1-4] with X_0 := tau R and the present A, eta, N. Changes:
(1) For z in I_j^{(2)}, |t-z| <= M^{1/2} <= eta X_0: (1-3eta)X_j <= |t| <= (2+3eta)X_j and (1-3eta)tau R > R/2; so the spectrum of h_x is again in |y| <= 2 delta M/X_j. The Taylor error is <= e^{-2(N+1)/vt} <= e^{-2M}.
(2) In e_j only |xi| <= AX_j (resp. |x| <= AX_j) occurs. The part |x'|,|xi'| <= eta X_j of the smoothing of |S-S°| sees only W_j := {z in I_j^{(2)}, |zeta| <= (A+eta)X_j}, which lies in Omega(tau-gamma,2A) ((1-2eta)tau >= tau-gamma, (A+eta)/(1-2eta) <= 2A); a point lies in at most two W_j. The other parts
  are <= C L_k e^{-3.5M} in total. On W_j: |S-S°| <= eta_0S+(1+1/eta_0)|Vf-V_1f_0|^2 with ||Vf-V_1f_0||^2 <= 4e^{-2M} and eta_0 := e^{-2eps_1M}. The same for the second half of e_j. So sum_j e_j <= C L_k^2(eta_0 sigma(tau-gamma,2A)+eta_0^{-1}e^{-2M}) =: eps_0'.
(3) Sections 3 and 4 of [BR3] remain as they are (tails e^{-3.5M}, 12e^{-2.28M}, both smaller than e^{-2M}): the sum of int int S over all U_i and U_i^sym is <= C A^3L_k^2(N+1)^{10}(4A+6)^{3N}(eps_0'+L_k^2e^{-2M}) <= e^{0.9eps_1M}(eta_0 sigma(tau-gamma,2A)+eta_0^{-1}e^{-2M}) for M large.
  The U_i, U_i^sym cover Omega(tau,(A-1)/2), which contains Omega(tau+gamma,A/4). This is (4.1).
*Iteration:* (4.1) for i = 1,...,m_1 with tau = 0.55+(2i-1)gamma, A = A_*8^{-(i-1)} gives sigma(0.65,128) <= e^{-m_1eps_1M}+2e^{-(2-4eps_1)M} <= 3e^{-(2-4eps_1)M}.
*End:* {x <= -0.65R, xi <= R/2} lies in Omega(0.65,128). As in [BR3, section 5] (distance 0.35R instead of 0.4R; c_aR/4 >= 2M): ||1_{R_-}(D)[alpha(./R)f]||, ||1_{R_-}(x)alpha(D/R)f|| <= sqrt3 e^{-(1-2eps_1)M}+(smaller terms) <= 2e^{-(1-2eps_1)M}, and both norms of F are
<= e^{-M}+4e^{-(1-2eps_1)M} <= e^{-(1-4eps_1)M} = e^{-(1-eps)M}. QED

## 5. What was used, what was not checked

* Black boxes: (J) (I have my own proof, [BR3]), (3A)(i) and (ii) as stated; not checked. The statements "multiplication by alpha / theta(x/Y) moves frequencies by at most ..." were not needed.
* Where the hypotheses enter: 7^NJ(1+|E|)(1+|Sigma|) <= M/log^5 M gives (1.1), hence all conditions of (3A) and M_* -> infinity; log_2 X <= e^{M_*/50} only the condition on X' in (J); the definition of critical scales only Lemma 1.1.
* The point that decides the validity: the number of steps N may tend to infinity, so ||f-G|| -> 0 is not clear step by step; weak convergence is enough and follows because the cut-offs are self-adjoint contractions that do not touch |x|, |xi| < M^3/2.
* No numerical computation was used. The second reading was my own; J+ and Proposition S have not been checked by anybody else.
