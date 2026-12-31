Curated by Paata Ivanisvili

# Second reading (E) of constructor_S.md (version of 14:47 file time, Sections 1, 2)

**Section 1.** I recomputed every line of Lemma 1: (a) all six regions and the slopes at v = 0, (b), (c) both cases, (d) with the reductions. CORRECT. Small remarks:
1. (d), u+ > 1: replacing u+ by 1 does change p (it becomes larger), and this is fine: the slope of yb_0 on the left of u = 1 is >= -T0, so the inequality for ((1,v),z-) at the level p' >= p implies the one for (z+,z-). The sentence "p and yb_p(z-)-yb_0(z-) do not change" is only about u- < 0.
2. **Corollary 1, v < 0: a term is missing.** (T0-1)[1-(1-u)/(1-v)] = (T0-1)(u-v)/(1-v) = (T0-1)[u+(1-u)|v|/(1+|v|)], and T0-1 = (c+h2(1))delta^2. So for v < 0 the right side of (1.4) needs + C delta^2(1-u)|v|/(1+|v|). It is negligible only for |v| <= l u/Lam. In Case 3 of Proposition 3 it is absorbed by the term -C delta^2 s which is there already. So only (1.4) has to be changed.
3. For -(T0-1) < v <= 0 one has vh > 0 (the formula for v >= 0 applies); the difference is O(delta^3 A(u)), one word is enough.
Lemma 1': correct.

**Section 2.** Lemma 2 and Proposition 3 recomputed completely (Steps 0-2, Cases 1-4, (2.5)). CORRECT, with these small changes:
4. Case 3: with the corrected Corollary 1 the term with delta^2 in (2.4) is C delta^2 s instead of delta^2 s. The later lines already have C.
5. Case 3, end: for 1/32 <= s <= 1/12 the term -s^3 is not absorbed by s^2/32. Use there Loss >= s^2/(1+s) (true for all s >= 0, because G*(u,.) <= G*(u,0) = g1(u)); so one line: "for s >= 1/50 the bracket is >= s^2/3-C delta s > 0".
6. Case 4: in the second half p <= u = W(z') is what is needed (p' <= u*1), and uv* >= kappa l/4 instead of kappa l in the estimate of log2(1/(uv*)); both harmless.
7. Step 1: near v = 0 the comparison x_p <= W_p is uniform in u, because all terms have the factor 1-u: good. For v = 1 h_q(u,1) = 0 by Lemma 2(b) with u, v exchanged.
So **uv+kappa h <= y <= W on [0,1]^2 and (2.5) are confirmed by a second reading** (30 Dec, E).

# Sections 3-5 (version of 15:17 file time)

**Section 3** (Lemma 5): (3.1) is the same functional as in constructor_E.md, Section 3 (J = eta S). (a)-(g) recomputed. CORRECT. Remarks:
8. (b), lower bound: -rho(1-t)/eta with eta = max(1,rho) is only >= -(1-t), so the inequality is k_rho >= -C((1-t)+B)log2(4+rho), not C(A+B). The conclusion B <= C(1-t) stays. For k_0 (rho = 0) the bound with A(t)log2(2/t) is right (take eta = 1).
9. (e) "If there is no b": this does not occur for t < 1, because J/eta -> -infinity; one word is enough.
**Section 4** (Lemma 6): (a) from Lemma 3 of [F], boundary slopes at u = 1 with phi(0)^2 = Q(1-kappa p) checked; (b), (d), (e) recomputed, including (Lam^2/4)[u int A'^2+A^2] = Lam^2 g1 and A-uA' = u^2. CORRECT. The assumption "S stays concave at d" has to be checked where the lemma is used (I look at it in Sections 6, 7).
**Section 5** (Lemma 7): (A), (B), (C), (D) recomputed. CORRECT. The construction is good: only y itself and the exact criterion (R) are used. Remarks:
10. (D) horizontal, v < -C delta^2: for u+ < 1/Lam (1.4) is not stated; use Lemma 2(a) of [F]: y(.,v) <= 0 if v <= -(C(Q)/2Q-1), and C(Q)/2Q-1 = O(delta^2).
11. (D) horizontal, far case: N# is not exactly concave for small u' if v < 0 (d_u^2 N^b = -2 delta^2 eta and eta >= -C delta); the error is C delta^3, much smaller than kappa delta.
12. (D) s >= Lam^{-1/4}: the additional term C delta^2(1-u)|v_-| of the corrected (1.4) is here << x1 kappa delta Lam^{1/2}s: harmless.

# Section 6 (version of 15:17 file time)
Lemma 8 (Steps 1-4), the "Consequence" and Proposition 9 recomputed line by line. CORRECT. The induction does not accumulate errors, because A(s) has the same form with the fixed function m. Remarks:
13. Step 1, u <= s: kb_rho eta >= l^12 u^2/5 >= l^4/45 with u >= uc/2 > l^-4/2.1: fine.
14. Step 3: the corrected (1.4) adds C delta^2(1-u)|v_-|/(1+|v_-|) to x_p(z-); since |v_-| >= c delta l^-8 this is <= C delta l^8 v_-^2(1-u), far below the loss c(1-u)min(v_-^2,1).
15. Step 3, zone a: N(.,v) (continued by (u-v)v/(1-v) for u < 0) is piecewise affine on [v,(2nu)^{1/2}] with a CONVEX kink at u = 0 (slope + delta^2 (1-s)^3(1+3s)/12); so N is below its chord, which is the direction that is needed. Say this in Steps 2 and 3.
16. Step 4, last bracket (v < v_B(1) for F_rho, but not for F_0): I checked it. With q = (1-v)Phi'(1) in [(1-kappa p)^{1/2},1]: (1-v)d_uF_0(1-,v) = v-(q-1)^2 >= v-kappa p, because (q-1)^2 <= (kappa p)^2; so the chord of F_rho has the smaller slope at (1,v), and F_0 is concave in u. One line in the text would be good.
17. Completion for F[Sb_rho,rho delta] at d = uc/2: kb is constant (= l^12) near d, u_e = O(delta^2), the slope of the affine piece is Lam(1-d)+l^12/d+O(kappa Lam^2) >= Sb'(d) = Lam(1-2d): so S stays concave. Please add this line (it is the assumption of Section 4).

# Sections 7, 8 (version of 15:17 file time)
Lemma 10, (7.1), facts (f1)-(f3), Lemma 11, Lemma 12, Proposition 13, Theorem U recomputed completely. **CORRECT, two places of the text must be changed (no gap in the argument):**
18. **Lemma 12 (a1): Kb-Kb_rho >= 1.9/l-q0 and kb-kb_rho >= -q0 are false for b <= u < uf** (there k = kb_0 contains 6 e8/t, and kb is already on the small branch C9 t(l+log2(2/t)); int_b^{uf} 6e8/t = 6 l^-1 log(l/2)). They are true for uf <= u <= 3uf, and only this is needed: state (a1) only for the part of Lemma 12(a), i.e. for (i) V <= -(9/10)delta nu_c, all b <= u <= 2uf: here (2nu)^{1/2} >= (7.2)^{1/2}uf = 2.68uf > 2uf, so (u,v) is in zone a of BOTH functions, the curve points lie in [2.6uf,2.9uf], where the inequality for Kb, kb holds, and the affine interpolation to the diagonal gives F+kappa p(1-u)-F[Sb_rho,p] >= kappa delta u*1.8/l; (ii) U >= 3uf/2, -(9/10)delta nu_c < V <= 0: u >= uf, zone b directly, zone a with curve point in [uf,3uf].
19. **Proposition 13 (J2), horizontal:** q(u') = |u'|/4 for |u'| >= 1/10 is too large (at |u'| = 1/10 one has u'^2/(1+|u'|) = |u'|/11). Take q = |u'|/12. The later use (q(u_-) >= 10 delta^2l^-12, q(u_-)/2-u^2 >= c q(u_-)) stays true (for |u_-| >= 1/10, u < 0: |u| <= |u_-|/2+C delta^2, but Y_0(z) is needed only for z in Q0, |u| <= delta nu_c+x_c).
20. (a2): UV+i(U) = N^b-kappa Lam A v+x_c v+...: the term x_c v >= 0 is omitted; the formula is a lower bound, which is what is used in (a2), (b), (c).
21. (a2), "short computation": Xh_rho(eta) <= uK_0+um+e+e eta+X_rho(eta) with the SAME function X_rho evaluated at eta (hull of the same obstacles), and X_rho(t+u^2/2)-X_rho(t) <= psi(u^2/2), psi(t) = A(u)t[log2(1/t)+log2(1/u)+C] concave, psi(0) = 0. This is the cleanest way to say it.
22. (f3) for u >= d: the terms delta Lam/10 and 5 delta Lam u are absorbed by C9 u l because u >= d = delta Lam: good. For u <= d the slope is >= Lam+C9(l+log2(2/d))-0.2 >= 3Lam: C9 >= 3 is needed (say so).
**So Theorem U (limsup (T-Lam-P(Lam mod 1)) <= 0, P from (LP) with any admissible pi >= S_out) is confirmed by a second reading, 30 Dec, E.** I did not check the numerical tests of the lemmas.

## Second part: Section 9 (Theorem 14, sharp form), read 30 December 2026, 11:06 PT
**Result: correct.** Checked:
- (2): dS/dx = ln2 (h/v-h_v)-A; 0 <= h/v-h_v <= [2h(t,v)-h(t,2v)]/v = 2A+2[S(t,x)-S(t,x-1)]: yes. (1): A(t)-(1-q)A(t')-qA(t'') = |t-t'|d, d = x^{-1/2}: yes.
- 9.1: s_n increases to pi(tau), so it converges in L^1; a_n > 0 at t forces s_n >= s_n(t)+a_n/2 on an interval of length c a_n n^{-1/2} (by (1)), hence a_n^2 <= C n^{1/2} int |s_n(t+y)-s_n(t)| dy; the translates of a convergent (relatively compact) sequence are uniformly continuous in L^1. Yes.
- 9.2: mean of H_t' over a symmetric window: A-mean A = const >= 0, so the correction -(A-mean A) eta log2 eta is concave; (9.1): shift x by an integer into [X,X+1], S grows, pi^s is periodic, x+n <= Lam+2l. Yes.
- 9.4: beta(t) = q1g(t1)+q2g(t2)-(Lam/4)q1q2(t1-t2)^2, q1a1^2+q2a2^2 = q1q2(t1-t2)^2; inf over a+b = c of a^2/3+b^2/4 is c^2/7 >= c^2/8; beta'^2 <= Lam beta from 0 <= beta(t+s) <= beta-|beta'|s+(Lam/4)s^2 with s = 2|beta'|/Lam. Yes. On [0,1/l] g = C, so beta = C there.
- 9.3: the linear term om(u0)eta is neutral in (5.3), (5.4); the penalty (Lam/2)eta(u-u0)^2 pays ((Lam+2l)/3)eta(u-u0)^2. Yes.
- 9.5: with kb_rho -> kb_rho+beta: Sb'' <= -2Lam+Lam/2+... < 0; (kappa^2/4)u int k'^2 = kappa delta u q, q = (1/4Lam)int k'^2 = o(1); Step 1 needs (6e8/u+beta)eta >= u e8+e+(e+om)eta+l^-6, true because beta >= om; Step 4: Sb'' may be very negative (concave kinks of beta), but R <= kappa |Delta Sb'| |u_rho-u| sup|v-v_B| <= kappa delta l^C Lam^{-1/2}, smaller than the margin kappa delta x1 l^-7. Yes.
- 9.6: x_c = delta^2/12+kappa delta[int kb+q(0)], T^2 = 12x_c/kappa^2 = Lam^2+12Lam(int kb+q(0))+o(Lam). Yes.
So **T(kappa) = Lam+P(Lam mod 1)+o(1)** with the true P is proved and has two readers' agreement (S, E). It is not needed for the non-definability, but it is the better statement for the sheet.

## Erratum to the second part (30 December 2026, 14:13 PT)
**My line on 9.6 above ("Yes") was wrong: a term is missing there.** With the new fh the bound (5.2') in Lemma 12 (a2) contains the additional term om(u)eta, which at u ~ uf is not covered by (C_M-C)A(u)t with a constant C_M. The hostile audit (n027_def_U_audit_hostile.md, I8) found it and gives the repair: om(t) <= C A(t)log2(2/t) for l^-4 <= t <= 1/l, and C_M = l. I also had not seen I1 (the first front), I2 (case u <= 0 in Step 3) and I3. With these repairs Theorem U and Theorem 14 are correct; Theorem 14 is not needed for the main claim.
