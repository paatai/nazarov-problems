Curated by Paata Ivanisvili

# N131, uniform constants, part three (Theorem 10, Corollaries 11 and 12): blind reconstruction

Reader: blind reconstructor, own machine. Started Wed Dec 30, 2026, 11:17 PM PST. Input: `blind_inputs/N131_assembly4_part3_level1.md`, md5 121b62524ec66e86606acf6b84fecb27 (verified). Level 1: statements only.
**STATE: finished Wed Dec 30, 2026, 11:27 PM PST. Theorem 10, Corollaries 11 and 12 proved at level 1 (conditional on (FC)).**

*What I read for this task:* only the input file and the two rule files. I did not open `EX/targets/abn-exponent-*`, `EX/n131_*`, `EX/integration/n131*`, `targets/abn-exponent-5`, `targets/abn-exponent-6`, or the sheet N131.
*Earlier knowledge:* on 30 December I worked on other parts of N131 (audit of Theorems 11, 12, 14, 15, 16 of constructor B; blind reconstructions of U17, U18, and of the decoupling, small parts, near pairs, extremal pairs). For the last one I read, in my older checkout, lines 60 to 130 of the sheet (progress section) and parts of targets/abn-exponent-2 and -3. As far as I remember, Theorem 10 and Corollaries 11, 12 did not occur in any of these texts; I did not open them again for this task. The published fact (R) and Theorem 5(iii) in Section 5 are quoted from that reading.

| claim | verdict | level |
|---|---|---|
| Theorem 10 | **PROVED** | 1 |
| Corollary 11 | **PROVED**, K = 2/c_* | 1 |
| Corollary 12 | **PROVED**, from (FC) alone | 1 |

All three are conditional on (FC); Theorem 10 and Corollary 11 also use (T9), which I did not check.

## 0. Conventions and simple facts

C_0 ≥ 1, C ≥ 0: the constants of (N). PW_B = {F ∈ L²(ℝ) : F^ = 0 a.e. off B}. All sets are measurable, A_h = A+(−h/2,h/2).

(0.1) If |B| > 0, then δ(A,B) = inf{∫_{ℝ∖A}|F|² : F ∈ PW_B, ‖F‖_2 = 1}, because ‖P_AP_B‖² is the supremum of ‖P_AF‖² = 1−∫_{ℝ∖A}|F|² over these F.
(0.2) E(A,B) ≤ E(A′,B′) if A ⊂ A′, B ⊂ B′. E(λA+a,λ^{−1}B+b) = E(A,B) for λ > 0. Null sets do not matter; E = 0 if A or B is a null set.
(0.3) E(A,B) = E(B,−A). [Conjugation by the Fourier transform turns the multiplication by 1_A into the Fourier multiplier with symbol 1_{−A}, and the Fourier multiplier with symbol 1_B into the multiplication by 1_B; then take the adjoint.] Also (−A)_h = −(A_h).
(0.4) A ⊂ A_h, A_h is open, and every component of A_h has length ≥ h; so there are at most |A_h|/h components.

## 1. Localization by an averaged window

**Lemma 1.** Let A, B have finite positive measure, g > 0, and let n ≥ 2 be an integer with n ≥ C_0|A||B|+C+1. There are intervals W, W′ of length 2en/(πg) such that
 (a) E(A,B) ≤ E(A∩W,B_g)+log 2, (b) E(A,B) ≤ E(A_g,B∩W′)+log 2.
(No condition on the number of components of A and B.)

*Proof.* (a) Let φ(x) = (sin(πgx/n)/(πgx/n))^n and L = 2en/(πg). φ^ is, up to a factor, the n-fold convolution of the indicator function of [−g/(2n),g/(2n)] with itself; so φ^ = 0 off [−g/2,g/2].
*Norm.* As sin y/y ≥ 1−y²/6, we have φ ≥ (1−1/(6n))^n ≥ 5/6 for |πgx/n| ≤ n^{−1/2}. So ‖φ‖² ≥ (25/36)·2n^{1/2}/(πg).
*Tail.* |φ(x)| ≤ (n/(πg|x|))^n, so ∫_{|x|>L/2}|φ|² ≤ (L/(2n−1))(2n/(πgL))^{2n} = 2en·e^{−2n}/((2n−1)πg).
The quotient of the two is ≤ 1.44e·n^{1/2}(2n−1)^{−1}e^{−2n} ≤ 1.85e^{−2n} ≤ e^{−n} for n ≥ 2. So
 (1.1) ∫_{|x|>L/2}|φ|² ≤ e^{−n}‖φ‖².
Choose F ∈ PW_B with ‖F‖_2 = 1 and ∫_{ℝ∖A}|F|² ≤ δ(A,B)+e^{−n}. For a ∈ ℝ put F_a(x) = F(x)φ(x−a), W_a = [a−L/2,a+L/2]. The transform of F_a is the convolution of F^ (zero off B) with a function that is zero off [−g/2,g/2]; the end points are a null set, so F_a ∈ PW_{B_g}. By Fubini
 ∫‖F_a‖²da = ‖φ‖²,
 ∫∫_{x ∉ A∩W_a}|F_a(x)|²dx da ≤ ‖φ‖²∫_{ℝ∖A}|F|²+‖F‖²∫_{|x|>L/2}|φ|² ≤ (δ(A,B)+2e^{−n})‖φ‖².
So there is an a with F_a ≠ 0 and ∫_{ℝ∖(A∩W_a)}|F_a|² ≤ (δ(A,B)+2e^{−n})‖F_a‖². By (0.1) δ(A∩W_a,B_g) ≤ δ(A,B)+2e^{−n}. By (N) and the choice of n, 2e^{−n} ≤ (2/e)e^{−C_0|A||B|−C} ≤ δ(A,B). This is (a) with W = W_a.
(b) By (0.3) and (a) for the pair (B,−A): E(A,B) = E(B,−A) ≤ E(B∩W′,−(A_g))+log 2 = E(A_g,B∩W′)+log 2. ∎

## 2. Theorem 10: PROVED

*Constants, in the order of their choice* (they depend on ε and on the constants of (N) and (T9) only): c_* and C_9(·) = the constants of (T9); C_1 = 2C_0+C+2; C_2 = max(90,2C_1+4); T_0(ε) = (1+log(C_2/ε))^{2/c_*} ≥ 1.

*Normalization.* By a dilation (0.2) |S| = 1, |Σ| = T; hypotheses and claim do not change. Now h = q, g = qT. If T < T_0(ε), then E(S,Σ) ≤ C_0T_0(ε)+C by (N). Let T ≥ T_0(ε), and n = ⌈2C_0T+C⌉+1. Then n ≥ 2 and n ≤ C_1T.

*Step 1 (S gets a bounded hull).* Lemma 1(a) for A = S, B = Σ, g = qT: there is an interval W with |W| = 2en/(πqT) ≤ 2C_1/q and
 E(S,Σ) ≤ E(S∩W,Σ_g)+log 2.
If S∩W is a null set, then E(S,Σ) ≤ log 2 and we are done.

*Step 2 (Σ_g gets a bounded hull).* |S∩W||Σ_g| ≤ (1+ε/20)T ≤ 2T, so the same n is allowed in Lemma 1(b) for A = S∩W, B = Σ_g and thickening by h = q: there is an interval W′ with |W′| = 2en/(πq) ≤ 2C_1T/q and
 E(S∩W,Σ_g) ≤ E((S∩W)_h,Σ_g∩W′)+log 2.
If Σ_g∩W′ is a null set, we are done. (Each of the two sets is thickened only once.)

*Step 3 (cleaning).* S′ = (S∩W)_h is contained in S_h, so |S′| ≤ 1+ε/20. By (0.4) its components have lengths ≥ q and there are at most 1.05/q of them; hull S′ has length ≤ 2C_1/q+q. Fill all gaps of S′ of length ≤ εq/80. If the measure is still < 1, attach an interval to the right end of the hull so that the measure becomes 1. The result S″ ⊃ S′ is a finite union of intervals with
 1 ≤ |S″| ≤ 1+ε/20+(1.05/q)(εq/80) ≤ 1+ε/15, components ≥ q, gaps ≥ εq/80, hull ≤ (2C_1+2)/q.
Let Σ′ be the union of the components of Σ_g that meet W′. |Σ′| ≤ (1+ε/20)T, the components have lengths ≥ qT and ≤ 1.05T, hull Σ′ has length ≤ 2C_1T/q+2.1T. The same cleaning (gaps ≤ εqT/80 are filled, measure at least T) gives Σ″ ⊃ Σ′ with
 T ≤ |Σ″| ≤ (1+ε/15)T, components ≥ qT, gaps ≥ εqT/80, hull ≤ 2C_1T/q+3.1T ≤ (2C_1+4)T/q.
By monotonicity E(S,Σ) ≤ E(S″,Σ″)+2log 2.

*Step 4 (use of (T9)).* Put S* = |S″|^{−1}S″, Σ* = |S″|Σ″, T* = |Σ*| = |S″||Σ″|. Then |S*| = 1, E(S*,Σ*) = E(S″,Σ″), T ≤ T* ≤ (1+ε/15)²T. The lengths of the components, the gaps and the hull of S*, and those of Σ* divided by T* (that is, those of Σ″ divided by |Σ″|), lie in [εq/90,C_2/q], since (1/80)(15/16) > 1/90. This interval is contained in [e^{−R},e^R] with
 R = T^{c_*/2}+log(C_2/ε) ≤ T^{c_*/2}(1+log(C_2/ε)) ≤ T^{c_*} ≤ (T*)^{c_*}, because T ≥ T_0(ε).
So (T9) with ε/3 applies:
 E(S″,Σ″) ≤ (π+ε/3)T*+C_9(ε/3) ≤ (π+ε)T+C_9(ε/3),
because (1+ε/15)² ≤ 1+.138ε and .138π+1.138/3 < .82.
Altogether E(S,Σ) ≤ (π+ε)T+C(ε) with C(ε) = C_9(ε/3)+2log 2+C_0T_0(ε)+C. ∎

## 3. Corollary 11: PROVED, with K = 2/c_*

Let S, Σ be unions of at most N intervals. If one of them is a null set, then E = 0; if one has infinite measure and the other one positive measure, the right side is infinite. So let |S| = 1 and |Σ| = T ∈ (0,∞) (dilation). Let C_{10}(ε) be the constant of Theorem 10, q = exp(−T^{c_*/2}), h = q, g = qT.
A union of at most N intervals grows by at most Nh if it is thickened: |S_h| ≤ 1+Nq, |Σ_g| ≤ (1+Nq)T.
*Case T ≥ T_N := (log(20N/ε))^{2/c_*}.* Then Nq ≤ ε/20, both conditions of Theorem 10 hold, and E(S,Σ) ≤ (π+ε)T+C_{10}(ε).
*Case T < T_N.* By (N) E(S,Σ) ≤ C_0T_N+C. As log(20N/ε) = log(20/ε)+log N ≤ (1+log(20/ε))(1+log N), this is ≤ C_0(1+log(20/ε))^K(1+log N)^K+C with K = 2/c_*.
So the claim holds with C(ε) = C_{10}(ε)+C_0(1+log(20/ε))^K+C. ∎
K does not depend on the constants C(M,N,ε) of (FC), because c_* in (T9) is absolute. These constants enter only into C(ε), through (T9).

## 4. Corollary 12: PROVED, from (FC) alone (without (T9) and Theorem 10)

Let S, Σ be compact, |S|, |Σ| > 0, and ε, h ∈ (0,1]. S_h is a bounded open set whose components have lengths ≥ h; so it has a finite number M(h) of components. The same for Σ_h: N(h) components. For r > 0 the set rΣ_h is a union of N(h) intervals, and rΣ ⊂ rΣ_h. By monotonicity and (FC)
 E(S,rΣ) ≤ E(S_h,rΣ_h) ≤ (π+ε)r|S_h||Σ_h|+C(M(h),N(h),ε) for all r > 0.
Divide by r|S||Σ| and let r → ∞ with fixed h and ε:
 limsup_{r→∞}E(S,rΣ)/(r|S||Σ|) ≤ (π+ε)|S_h||Σ_h|/(|S||Σ|).
For h → 0 the sets S_h decrease to the closure of S, which is S, and |S_1| < ∞; so |S_h| → |S|, and |Σ_h| → |Σ|. Then let ε → 0. ∎
(It also follows from Theorem 10: for T = r|S||Σ| → ∞ we have q → 0, |S_{q|S|}| → |S|, |(rΣ)_{qr|Σ|}|/r = |Σ_{q|Σ|}| → |Σ|.)

## 5. Remarks and two extras (not asked; same tools)

(1) In Theorem 10 the exponent c_*/2 can be replaced by any fixed c′ ∈ (0,c_*); so every K > 1/c_* is allowed in Corollary 11.
(2) Lemma 1 loses only the factor 2 in δ, whatever the number of components is; no clusters and no choice of scales are needed.

**Proposition A (Corollary 12 without compactness).** Assume (FC). If 0 < |S| < ∞ and Σ is bounded, |Σ| > 0 (both measurable), then limsup_{r→∞}E(S,rΣ)/(r|S||Σ|) ≤ π. The same with exchanged roles. (For compact Σ this follows at once from the published Theorem 5(iii) of targets/abn-exponent-3, applied to Σ_h.)
*Proof.* Published reduction (R) (targets/abn-exponent-3, constructor_A, Section 0): for all m, ε there are Q, C such that, if B lies in m intervals of length ≤ b and |A| < ∞, then E(A,B) ≤ E(A*,B)+εb|A|+log C for a union A* of at most Q intervals with |A*| ≤ (1+ε)|A|. Let d be the length of hull Σ. (R) for (S,rΣ), m = 1, b = rd, gives S*_r with at most Q intervals. (R) for (rΣ,−S*_r), m = Q, b = (1+ε)|S|, gives Σ*_r with at most Q′ intervals. Q, Q′ and the constants do not depend on r. By (0.3) and (FC)
 E(S,rΣ) ≤ εrd|S|+ε(1+ε)r|S||Σ|+(π+ε)(1+ε)²r|S||Σ|+C″(ε). Divide by r|S||Σ|, let r → ∞, then ε → 0. ∎

**Proposition B (one arbitrary set).** Assume (FC); K′ = max(1,1/c_*). For every ε ∈ (0,1] there is C(ε) with E(S,Σ) ≤ (π+ε)|S||Σ|+C(ε)N^{K′} for all unions S of at most N intervals and ALL measurable Σ of finite measure; the same with S, Σ exchanged. (With an unspecified constant C(N,ε) this is the published Theorem 5(iii) of targets/abn-exponent-3; the power of N is the addition.)
*Proof.* |S| = 1, |Σ| = T, κ = ε/100. (TN) [Nazarov 1993, Theorem 1.5]: sup_J|P| ≤ (C_T|J|/|D|)^{ν−1}sup_D|P| for D ⊂ J, |D| > 0, P = Σp_j(x)e^{2πiμ_jx} with ν coefficients altogether; C_T ≥ 1. C_4 = 40log(2C_T/κ). If T < C_3N^{K′}, use (N). Let T ≥ C_3N^{K′}; C_3 = C_3(ε) is so large that the conditions marked (!) hold. Note N ≤ T/C_3, N ≤ (T/C_3)^{c_*}. q = exp(−T^{c_*/2}), n and C_1 as in Section 2.
(i) |S_q| ≤ 1+Nq ≤ 1+κ (!). By Lemma 1(b) E(S,Σ) ≤ E(S_q,Σ_1)+log 2, Σ_1 = Σ∩W′, |W′| ≤ 2C_1T/q.
(ii) Let δ = δ(S_q,Σ_1) ≥ e^{−2C_0T−C}. By (0.1), (0.3) there is f = f1_{S_q}, ‖f‖ = 1, ∫_{ℝ∖Σ_1}|f^|² ≤ 2δ. With the centres a_j of the components of S_q, f^ = Σ_{j≤N}e^{−2πia_jξ}G_j, G_j has its spectrum in [−1,1], Σ‖G_j‖² = 1. Let m = ⌊εT/(C_4N)⌋ ≥ εT/(2C_4N) ≥ 1 (!), and 2πecT/m = exp(−4C_0C_4N/ε); this defines c ∈ (0,1). Divide ℝ into intervals J of length cT, let P_J be the sum with the G_j replaced by their Taylor polynomials of degree < m at the centre of J. The remainders are ≤ ((cT)^{m−1}/(m−1)!)∫_J|G_j^{(m)}|, and ‖G_j^{(m)}‖ ≤ (2π)^m‖G_j‖. So
 Σ_J∫_J|f^−P_J|² ≤ N((cT)^m(2π)^m/(m−1)!)² ≤ Nm²(2πecT/m)^{2m} ≤ Nm²e^{−4C_0T} ≤ δ (!).
Let Σ_2 be the union of the J with |J∖Σ_1| < κ|J|; |Σ_2| ≤ T/(1−κ) ≤ (1+2κ)T. For the other J use (TN) with ν ≤ Nm and D = the part of J∖Σ_1 where |P_J|² is at most twice its mean over J∖Σ_1; |D| ≥ κ|J|/2. So ∫_J|P_J|² ≤ Λ∫_{J∖Σ_1}|P_J|², Λ = (2/κ)(2C_T/κ)^{2Nm} ≤ (2/κ)e^{εT/20}, and ∫_J|f^|² ≤ 4Λ∫_{J∖Σ_1}|f^|²+6Λ∫_J|f^−P_J|². The sum gives δ(S_q,Σ_2) ≤ 14Λδ, that is, E(S_q,Σ_1) ≤ E(S_q,Σ_2)+εT/20+log(28/κ).
(iii) Components and gaps of Σ_2 are ≥ cT, c ≥ e^{−C_5(ε)N}, hull Σ_2 ≤ |W′|+2cT. By Lemma 1(a) with g = κcT: E(S_q,Σ_2) ≤ E(S_q∩W,(Σ_2)_g)+log 2, |W| ≤ 2C_1/(κc), |(Σ_2)_g| ≤ (1+κ)|Σ_2|. Take the components of S_q that meet W, fill gaps ≤ κ/N, and attach intervals so that the measures are at least 1 and T: S_4, Σ_4 with |S_4| ≤ 1+2κ, |Σ_4| ≤ (1+4κ)T. As in Section 2, Step 4, all lengths, gaps and hulls are in the range of (T9) with R = C_6(ε)+T^{c_*/2}+C_5(ε)N ≤ T^{c_*} (!). (T9) with ε/3 and (1+2κ)(1+4κ) ≤ 1+.061ε give E(S_4,Σ_4) ≤ (π+.6ε)T+C_9(ε/3).
The sum of (i), (ii), (iii) is ≤ (π+ε)T+C(ε). Exchange of the roles: (0.3). ∎
(If a set that occurs is a null set, the corresponding E is 0 and the proof ends there.)

## 6. What was used, what was not checked

- (FC) is a hypothesis. It is used directly only in Section 4 and in Proposition A; everywhere else only through (T9).
- (T9) was taken as given, I did not check it. It is used once in each proof, for one pair of sets, with ε/3. The word "absolute" for c_* matters: K = 2/c_* is absolute only if c_* does not depend on the constants C(M,N,ε) of (FC).
- (N) is used in the full generality of measurable sets. (TN) and (R) are used only in the extras; I took (R) from the published target and did not prove it again.
- The two thickening conditions of Theorem 10 are used only to control the measures after Lemma 1. For two arbitrary measurable sets the proof gives no uniform constant, in agreement with "Not claimed".
- No computation is part of a proof. ((1.1) was also checked numerically for n = 2, 3, 5, 10, 40.)
