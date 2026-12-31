Curated by Paata Ivanisvili

# Hostile audit: N131, H_D1_reflection.md (determinant D(S,tT) and reflection)

31 December 2026, 02:41 - 02:55 PT. Frozen folder n131_det_audit_version, md5 checked: H_D1_reflection.md d597468da2c2f84779efd75553110ff7; limit_theorem.md ("LT") 2024e8a98ceebb9332f4b02bdda1e26e. D(S,T) = -log det(1-P_SQ_TP_S).

## 0. Verdict (relative to limit_theorem.md)

| Statement | Verdict | Reason in one line |
|---|---|---|
| Section 1, (1.1)-(1.3) | VALID | derivative of a Gram determinant; polynomial bound at the end points |
| Lemma 2 (i), reflection | VALID | e^{o(t)} uniformly in F, up to Re w = c and in a full neighbourhood of the end point a |
| Lemma 2 (ii), gain from T' | VALID | \|N\| <= 1 off [a,b]; no branch cut enters |
| Lemma 2 (iii), multiplier | VALID | exponential decay on the annulus for all angles |
| Lemma 2 (iv), gluing | VALID WITH FIXES | proves the factor 1+Ct^{-3}, not the stated 1+e^{-c't}; restate (2.1) (F1) |
| Section 3, integration and limits | VALID | bad s have small measure for every t; order of limits correct; cosmetic C2, C3 |
| Theorem 1 | VALID | only 1+o(1) in (2.1) is used |
| Corollary (D1) | VALID | exchange of S and T by D(S,T) = D(T,S) and scaling |

No fatal error, no gap. The theorem is as good as the reflection theorem of LT ("reality", LT Sections 3-6), see Section 7.

## 1. Sections 1 and 2, step by step

| Step | What I checked | Result |
|---|---|---|
| (1.1) | D = -log det of the Gram operator G_S = Q(1-P_S)Q on PW_{tT}; moving a right end by de changes G_S by -ev_e^* ev_e de, so dD = K_S(e,e)de; left ends with the sign - | correct |
| (1.2) | \|F\| <= Ct\|\|F\|\|_S on the complement of S, end points included (LT (1.2), polynomial approximation, no edge asymptotics); for T by D(S,tT) = D(T,tS); integration gives C(s+th)t^2 as long as no components merge | correct |
| (1.3) | same norm, larger space | correct |
| Lemma 2 (i), admissibility | c = centre of the last component of S_s for every s; S_s^r n (-oo,c) = [a_s,c) lies in S_s | correct |
| (i), bound of G | LT 7b(ii) is proved for EVERY F with \|\|F\|\|_s <= 1 and uses only: \|G.e\| <= t^C off S_s for Re w < c+3eta; \|G(w)\|_w <= t^C e^{t psi_t(w)} on the strip \|Re w-c\| <= 2eta; psi_t -> 0 uniformly on \|Re w\| <= C_0 (7a); LT Lemma 2, second case. In LT Lemma 2 the point w_0 is arbitrary (chi(w_0) = 1, w_0 not in Z): real points, points of the complement of S and END points of S are allowed, the constant depends on K, R only. The strip to c itself by (1.5) | correct: e^{o(t)} uniformly in F and in w, Re w <= c, \|w\| <= R, in a full neighbourhood of a |
| (i), the set Y | Y is excluded only in LT Lemma 4 and Prop. 9; then psi is continuous, >= 0, subharmonic off the finite set Y, hence on C, hence 0; so psi_t -> 0 also at and near the end points | correct, no gap at a |
| (i), G.e | G.e(x) = conj F(2c-x); x < a near a corresponds to 2c-x > b, in the complement of S, because K is the LAST component | correct |
| (ii), N | cos is even: N entire, exponential type 2 pi th_1t, bounded on R, so spectrum in [-th_1t,th_1t]; (w-a)(w-b) >= 0 on R minus (a,b): \|N\| <= 1 there. No branch cut enters: only \|cos\| and \|Im of the root\| are used, both independent of the sign of the root | correct |
| (ii), root | (w-a)(w-b) = 2l(a-w)(1+(a-w)/2l), a-w = re^{i phi}: \|Im\| >= (2l)^{1/2}r^{1/2}sin(phi/2)-C_1r^{3/2} for phi in [0,2pi], c_1 = (2l)^{1/2} | correct |
| (ii), gain | min(1,1/sinh y) <= 4e^{-y}; no gain at phi = 0, 2pi (the real points x < a) | correct as stated |
| (iii), M | m even, so M(w) = m((a-w)^{1/2}) entire of order 1/2; \|sin u\| <= e^{\|Im u\|} for all phi; (n/(dtr^{1/2}))^n <= 3e^{-n_0}, n_0 = dt(q/2)^{1/2}/e | correct for all phi |
| (iii), compensation | the growth e^{dt r^{1/2}sin(phi/2)} of M is cancelled exactly by (ii) with d = 2 pi th_1c_1; what remains is e^{-dt(q/2)^{1/2}/e} for ALL phi, also at phi = 0, 2pi, where M alone is small. The condition on q reads C_1q <= c_1/(2^{3/2}e): independent of th_1 and t; also q < r_0, q < gap/2, q < l | correct |
| (iv), equation | L^2 theorem for the metric \|.\|' of (S_s,tT'): semipositive for EVERY s and t (LT Lemma 1(a)); no goodness of s for T' is used. u is holomorphic near a and int \|u\|'^2\|w-a\|^{-2} < inf, so u(a) = 0; int \|u\|'^2e^{-psi} <= e^{-2c_2t+o(t)} | correct |
| (iv), points x < a near a | D(x,t^{-2}) does not meet supp grad chi, u is holomorphic there and p'_w(e) <= t^C by (1.2), (1.5) (\|shift\| t^{-2}: factor e^{C}); this works up to x = a, because (1.5) has no exception at end points | correct |
| (iv), points near supp grad chi | a-7q/8-t^{-2} <= x <= a-5q/8+t^{-2} lies in the annulus of (2.2); V.e is entire, \|V.e\| <= t^C eps there by the mean value | correct |
| (iv), infinity | chi = 0 at z_k = ikt^3; \|u_j(z_k)\| <= t^C eps e^{tg'_j(z_k)}; h, P as in LT; V'_j in L^2 with spectrum in tT'_j | correct |
| (iv), powers | all losses are t^C with C independent of t; eps t^C <= e^{-c_3t} for every c_3 < c_2/2 | correct |
| (iv), main term | \|chi H.e\| <= \|G.e\| for x < a (\|M\| <= 1 on the real half-line x <= a); int_{a-q}^a\|G.e\|^2 = int_b^{b+q}\|F\|^2 <= 1; \|P\| >= 1-Ct^{-6} on R, P(a) = 1 | correct |
| (iv), conclusion | K'(a,a) >= (\|F(b)\|-e^{-c_3t})^2/(1+Ct^{-3})^2 and K'(a,a) >= t\|T_1\| (sinc function), so K(b,b) <= (1+Ct^{-3})K'(a,a) | correct; the statement (2.1) must be adapted: F1 |

## 2. Section 3 and the corollary

| Step | What I checked | Result |
|---|---|---|
| Induction | S^{(g)} is a union of M-1 intervals of the same measure; M = 1 trivial | correct |
| (3.2) | both ends of K move to the left: +k_a-k_b; D is C^1 in dl; C_* depends on s_0 through the gaps >= 2s_0 of (S^{(dl)})_s | correct |
| good s | rising sun lemma: \|{s : sup_{0<sg<=s_0}(D_R(s+sg)-D_R(s))/sg > La_Rt}\| <= C_R/La_R; sum over R <= eta_1s_0 for C = 1/s_0; this is a statement for EACH t, no subsequence | correct |
| Claim | X_t >= eta: the bad s contribute <= eta_1C_* = eta/4, so for each such t there is a good s with difference >= eta/2; LT works for ANY selection s(t) of good s and any La_R independent of t, after passing to a subsequence; Lemma 2 for (S^{(dl)},T_th) contradicts | correct |
| averages | X_t <= C_*, continuous in (dl,s,th); dominated convergence | correct |
| (3.3) | int_0^{Th}[k_a(th+th_1)-k_a(th)]dth = int_{Th}^{Th+th_1}-int_0^{th_1} <= th_1C_*t^2; th+th_1 <= 2Th, and T_{2Th} has as many components as T because 4Th < gap | correct |
| dl near g | for dl < g-6s_0 the set S^{(dl)} satisfies the assumption of LT (S_{3s_0} has as many components as S); at dl = g-6s_0 two components of S_{3s_0} touch. One value of dl has measure 0, D(dl_0,s,th) itself needs only s <= 2s_0 | correct, C2 |
| merging | the last comparison goes through S^{(g)}: (S^{(dl_0)})_s is contained in S^+, and D(S^+,tT_Th) <= D(S^{(g)},tT)+C(s_0+Th)t^2 with constants of S^{(g)}: one-sided, so the square-root behaviour of D when a gap closes does no harm | correct |
| order of limits | t -> inf for fixed th_1, Th, s_0; then th_1 -> 0 (C_* fixed); then Th, s_0 -> 0 | correct |
| Corollary | D(S,T) = D(T,S) (unitary equivalence, tested numerically), D(lS,T) = D(S,lT); Theorem 1 for the pair (T,J) with the parameter t: D(T,tJ) <= D(J',tJ)+o(t^2); two intervals: D = (pi n)^2/8+(1/4)log(pi n/2)+.4385+o(1) | correct |

## 3. The points that decide the proof (own derivation)

**3.1. Why the exponential gain is uniform around a.** Put w = a-omega^2, Re omega >= 0. Near a the root is ((w-a)(w-b))^{1/2} = (2l)^{1/2}omega(1+O(|omega|^2)), so 1/|N| <= 4exp(-2 pi th_1t c_1|Im omega|+Ct|omega|^3), while M = m(omega) with |m(omega)| <= exp(dt|Im omega|)(n/(dt|omega|))^n. With d = 2 pi th_1c_1 the two factors in |Im omega| cancel, and (n/(dt|omega|))^n <= 3e^{-dt(q/2)^{1/2}/e} on |omega|^2 >= q/2. On the real half-line x < a (Im omega = 0, no gain from T') the factor m alone is exponentially small, and this costs nothing at a itself, where m(0) = 1. So the enlargement of T is needed only to pay for the growth of m off this half-line.

**3.2. Why the constant is 1 and not e^{o(t)}.** The loss e^{o(t)} of Theorem R enters only through |H|' on the annulus, where it is beaten by e^{-c_2t}. The main term of ||V'.e||_S is int_{a-q}^a|G.e|^2 = int_b^{b+q}|F|^2 <= 1, without any loss. This is the reason why K(b,b) and K'(a,a), both of size t^2, can be compared up to 1+o(1), although LT controls norms only up to e^{o(t)}.

**3.3. Why goodness of s does no harm.** The good s depend on t, dl, th; nothing is known about a single s. But the bad set has measure <= eta_1s_0 for each t, the integrand is <= C_*, and after averaging over s only monotonicity in s, th is used. So no uniformity in dl, th of the o(1) of Lemma 2 is needed.

## 4. Numerical tests (own program, Gauss-Legendre matrices in ball arithmetic; evidence, not proof)

(a) Two intervals, n = 16: D-(pi n)^2/8-(1/4)log(pi n/2) = .43845 (known constant .43850). D(S,tT) = D(T,tS) to 10^{-8}.
(b) D(S,tT)/D(J,tT), |J| = |S|, for t = 4, 8, 12: S = T = [0,.5] u [.6,1.1]: .771, .704, .662; S = [0,.7] u [.9,1.2], T = [0,.3] u [.5,1.2]: .783, .667, .664; three components against two: .718, .530, .491. Search over S (2-3 components) and T (1-3 components), |S| = |T| = 1: largest ratio 1.0000 at t = 3 and .9999 at t = 6, only for S degenerating to an interval.
(c) Lemma 2, k_b = K_{S,tT}(b,b), k_a' = K_{S,tT'}(a,a), th_1 = .04: k_b/k_a' <= .70 in five examples, t = 4 to 16. For the same T (no enlargement) the largest k_b/k_a found at t = 7 was 1.025, decreasing to .917 (t = 14) and .890 (t = 21).
(d) Shift of the last component, S = [0,.6] u [.6+gap,1+gap], T = [0,.5] u [1,1.5], t = 16, gap 1, .6, .4, .2, .1, .05, 0: D/t^2 = .351, .356, .363, .384, .414, .447, .647: increasing; the same for T = [0,.4] u [.5,1.1].
(e) Remark 1: T = [0,1], S = [0,.5] u [.6,1.1]: (D-(1/2)log t)/t^2 = .7211, .7100, .7079 (t = 8, 16, 24), pi int u_S = .7066; S = [0,.2] u [.5,1.3]: .8571 against .8559.

## 5. Issues with exact texts

**F1 (to be fixed: statement of Lemma 2).** (2.1) is stated with the factor 1+e^{-c't}, the proof gives 1+Ct^{-3}. *Replace (2.1) by* "K_{S_s,tT}(b_s,b_s) <= (1+Ct^{-3})K_{S_s,tT'}(a_s,a_s), T' = T_{th_1}", delete c', *and add at the end of (iv):* "Since K_{S,tT'}(a,a) >= t|T_1| (take the kernel of PW_{tT_1}), the additive error e^{-c_3t} is absorbed." [The original statement is also true: take z_k = ik e^{kappa t} with a small kappa = kappa(c_2) instead of ikt^3. Then e^{psi(z_k)} <= Ce^{6 kappa t}, |kappa_j(z_k)| >= (te^{kappa t})^{-5}c e^{tg_j(z_k)}, int(1+|x|)^6(1+|x|e^{-kappa t})^{-8}dx <= Ce^{7 kappa t}, |P(x)| >= 1-Ce^{-2 kappa t}: all losses are e^{C kappa t} against eps = e^{-c_2t/2}.] Nothing else changes, Section 3 needs only 1+o(1).

**C2 (cosmetic: dl_0).** LT, Section 3, assumes that S_{3s_0} has as many components as S; for S^{(dl_0)}, dl_0 = g-6s_0, two of them touch. *Write* "dl_0 = g-7s_0"; the gaps of (S^{(dl)})_s are then >= 3s_0, and S^+ (last component enlarged by 10s_0 more) can stay.

**C3 (cosmetic: constants).** In the Claim: "La_R = 2^{R+1}C_R/(s_0eta_1)"; the increments use s+sigma <= 3s_0. Say that C_* and C_R depend on s_0.

**C4 (cosmetic).** (i): add "LT, Lemma 2, allows every w_0, also the end point a: the constant depends on K, R only, and by (1.5) p_w(e) <= t^C for |w-x| <= t^{-2}, x in R minus S."

## 6. The points named in the task

| Point | Answer |
|---|---|
| (1) Lemma 2(i) | yes: up to Re w = c, uniformly in F, in a full neighbourhood of a; Y is excluded only in the proof of reality, and is removable there |
| (2) Lemma 2(ii) | correct; no branch cut matters; the vanishing gain at phi = 0, 2pi is compensated by M |
| (3) (iii) | correct for all phi; the condition on q does not depend on th_1, t |
| (4) (iv) | correct at the end a and near supp grad chi; powers of t against e^{-c_2t}; only the statement (2.1) must be adapted (F1) |
| (5) Section 3 | correct; the bad set is small for every t; order of limits right; at dl = g-6s_0 nothing merges for s <= 2s_0, the last step uses S^{(g)} from above (C2) |
| (6) corollary | correct |

## 7. What was taken from limit_theorem.md, and two final paragraphs

Checked again here: LT (1.1)-(1.5), Lemmas 1, 2, 3, 4(a), (b), the maximal inequality (3.1), 7a, 7b. The proof of "reality" (Lemmas 5, 6, Propositions 7-9) I have read once and found no error; this was not a full audit. The verdicts are relative to it. exact_flow_C.md in the same folder was not audited.

**(1) What it gives for the question of the sheet.** (D1) is an inequality for ALL eigenvalues together: sum_k log(1/(1-lambda_k)) <= (pi n)^2/8 (1+o(1)), n = |S||T|t. The question asks for the first term, log(1/(1-lambda_0)) <= pi n(1+o(1)). This does not follow: from (D1) alone one gets only a bound of order n^2 for one term. So (FC) stays open. The method compares suprema (K_S at two end points); for the first eigenfunction the author's Remark 2 says correctly where it fails.

**(2) Novelty and credit (short search).** For one interval T: H. Widom, Comm. Math. Phys. 171 (1995) [sine kernel on a union of intervals]; for two intervals with all constants B. Fahs, I. Krasovsky, Comm. Pure Appl. Math. (2023), arXiv:2003.08136, who build on Deift, Its and Zhou. There lim D/t^2 is given by hyperelliptic integrals; that it equals pi|T|^2 int u_S and is largest for an interval is then the Saint-Venant inequality for the Cauchy process (rearrangement). For S and T both with several components I found neither asymptotics nor an inequality like Theorem 1. The multiplier step (N, M) is of the usual Paley-Wiener type; the reflection with a slightly larger partner seems new.
