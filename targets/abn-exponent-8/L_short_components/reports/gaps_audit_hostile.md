Curated by Paata Ivanisvili

# N131, NOTE_M2.md (Theorem 4: gaps of T at least |T|; Theorem 1; Sections 2, 3): hostile audit

Target: `n131_gaps_audit_version/NOTE_M2.md` (md5 a202ded71869c1c353ef5015360ea9d3). Started: 04:33 PT, Thursday 31 December 2026. No other report on this text was opened.

STATUS: FINAL, 04:58 PT, Thursday 31 December 2026. **Theorem 4 is true for every N; two repairs, both written out here. It is contained in an earlier theorem. Theorem 1 is valid. Theorem 3 is conditional.**

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 4, N = 2 | **VALID WITH FIXES** (G1, to be fixed: Z only upper semicontinuous, covering; gluing without "harmonic"; bounded support. Complete text: Section 3) |
| Theorem 4, N ≥ 3 | **VALID WITH FIXES.** The statement is true. The quoted inequality on Z (D, 04:11, (3)) is only a sketch: one gluing step is missing there. As printed this is a gap in the proof; it is closed here in two independent ways: Section 3 (one sequence, no sum of levels, **better constant**) and Section 4 (the quoted inequality itself, even with the factor m = number of positive levels) |
| Theorem 4, reduction to the limit problem | **VALID WITH FIXES** (Steps 0, 1 of Section 3; one sequence is enough for every N). The note claims Theorem 4 only "in the limit problem"; Section 3 proves it for the true A(S,T), without harmonic maps |
| "The same with S and T exchanged" | **VALID** (symmetry of A for finite unions) |
| Theorem 1 | **VALID**; Theorem 1′ (Section 5) removes all regularity assumptions (G3) |
| Section 2 (two equal intervals) | **VALID relative to the limit problem**, whose equations are not proved in the note |
| Section 3, Theorem 3 | flux argument correct; **valid only relative to the limit problem with values in the tripod; GAP as an unconditional theorem** |

**Stronger form proved here (all N ≥ 2, all finite unions S):** 2A(S,T)/(|S||T|) ≤ l_1/|T| + l_2(l_1+l_2)/(2g|T|) ≤ l_1/|T| + l_2/(2g); so A ≤ |S||T|/2 already if all gaps of T are at least (l_1+l_2)/2.
**Credit:** this is exactly Theorem 1, (1.1), with Corollary 1 of `energy/constructor_A.md` (30 December; finite t, any N, uniform constants for measurable S), repeated in the common log (A, 03:44, 31 December). So Theorem 4 of the note is **not new**; for N ≥ 3 it is weaker. It must be cited.

| Issue | Class |
|---|---|
| G1 regularity and boundedness of Z, gluing, truncation at ε | to be fixed; text in Section 3 |
| G2 quoted inequality for N ≥ 3 | to be fixed (gap as printed); text in Sections 3 and 4 |
| G3 regularity of the levels in Theorem 1 as used in Sections 2, 3 | to be fixed; Theorem 1′ |
| G4 the alternative (e) / {a,v} = {W_1,W_2} in Section 3 | open; the title of Section 3 says "in the limit problem"; the statement of Theorem 3 must say it too |
| G5 "|D|Λ = |T| on S": only ≤ is proved and needed; "ghost ≤ A" in the Remark | cosmetic / one line in Section 6 |
| G6 credit to constructor_A.md, Theorem 1; "EVERY S" means every finite union, for a fixed pair | to be fixed |

## 2. Answers to the attack list (Theorem 4)

| Step of Theorem 4 | What I checked | Result |
|---|---|---|
| (a) | a ≤ max W_j from F = ΣF_j; pigeonhole for one sequence | correct |
| (b) | two parts attain the maximum on Z; second length; W_k ≤ l_kU_{S^} | correct in substance; covering of Z missing (G1) |
| (c) | boundary values, growth, harmonicity of U_{S^}−u on S | correct |
| 2A ≤ l_1\|S\|+l_2\|Z\| | (l_j−l_2)u+l_2U_{S^} ≤ ½(l_1−l_2)\|S\|+½l_2(\|S\|+\|Z\|), also for l_j ≤ l_2 | correct |
| (d), N = 2 | \|D\|(W_1+W_2) ≤ −2g on Z, ≤ \|T\| on S, ≤ 0 elsewhere, integral 0 | correct; proof with discs in Section 3 (G1) |
| (d), N ≥ 3 | D, 04:11, (3) | true, but only sketched there (G2) |
| thresholds | l_2\|T\|/(\|T\|−l_1) ≤ \|T\|; N = 2: \|T\|/2 | correct |

(i) *Step (b).* Correct in substance. Off S^ all parts have level ≤ 0: this is the definition of Z, uniform on compact sets by Hartogs' lemma, and far away by a smooth multiplier (Section 3, (0b)): Z is **bounded**. Z need not be a finite union, and the levels are only upper semicontinuous; so "W_k ≤ l_kU_{S^}, U_{S^} ≤ |S^|/2" is not justified as printed. Cure: S ∪ {max W ≥ ε} is compact, cover it by a finite union E with |E| ≤ |S|+|Z|+ε, let ε → 0. Ends and accumulation points of Z then play no role. "At least two parts attain the maximum" is true at every point of Z (proof: Step 2). The second length is right: if the maximum is attained by F_1 and F_k, k ≥ 2, then max W = W_k ≤ l_kU ≤ l_2U.
(ii) *Step (c).* Correct. W_j − l_jU_S is bounded above and subharmonic in the slit plane (U_S ≥ |y|), its boundary values are ≤ W_j on R∖S, ∞ and the ends of S have harmonic measure 0; U_E − U_S is bounded and harmonic there with boundary values U_E.
(iii) *Step (d), N = 2.* −2g on Z is correct, but "W_1 = W_2 is harmonic across the axis" is not proved (common zeros of F_1 and F_2) and not needed: subharmonicity is enough. ∫|D|X = 0 is correct, X is bounded with bounded support, |D|X = O(x^−2).
*Step (d), N ≥ 3.* D's item (3) of 04:11 is a **sketch**. The counting with bases of a matroid is correct (I recomputed it), also at points where only m of the N levels are positive. **Missing:** the step from the bases to |D|Λ. It uses a base α above the axis and another base β below; this needs that the minors α and β have the same level in a *complex neighbourhood*, that is, that the set of bases is constant near the point. Example N = 3, m = 1: all three levels equal at x, w_1 = w_2 > w_3 above and w_2 = w_3 > w_1 below the axis; then the maximum of the levels cannot be glued with (α, β) = ({3}, {1}). The final inequality |D|Λ ≤ −min g is nevertheless true; complete proof in Section 4. "|D|Λ = |T| on S" is not proved in the text; only ≤ is needed, and ≤ is clear (growth of the full determinant).
(iv) *Reduction.* One sequence F_n for one point x_0 is enough, for every N; then only compactness of finitely many sequences of subharmonic functions is needed. L² norm off S: two-constants estimate (0a). If one wants Λ, one takes Gram determinants of functionals (no choice of sequences F). Section 3 is written with one sequence and proves **more**: the bound of N = 2 holds for all N.
(v) *Exchange of S and T.* Correct: A(S,T) = A(T,S) for finite unions (sheet), and Theorem 4 is applied to the pair (T,S): all gaps of S at least |S|/2 give A ≤ |S||T|/2 for every finite union T.

## 3. Complete proof for every N ≥ 2 (fix G1; replaces (b)–(d) and the reduction)

**Theorem 4′.** T has N ≥ 2 components, all gaps ≥ g, S is a finite union of closed intervals. Then 2A(S,T)/(|S||T|) ≤ l_1/|T| + l_2(l_1+l_2)/(2g|T|) ≤ l_1/|T| + l_2/(2g). So A ≤ |S||T|/2 for every S if g ≥ l_2(l_1+l_2)/(2(|T|−l_1)), in particular if g ≥ (l_1+l_2)/2.

*Notation.* T_1 < … < T_N, c_j = centre of T_j. P = Poisson integral in both half-planes. K_rf(x) = mean of P[f] over the disc D(x,r) = k_r∗f; k_r(x) = k_1(x/r)/r is even, decreasing in |x|, bounded, ∫k_r = 1. So ∫(K_rf−f) = 0 for bounded f with bounded support, and K_rf → f at Lebesgue points. m_r = 4r/(3π) = mean of |y| over D(x,r).

**Step 0 (bounds).** Let B < A_{x_0}(S,T). There are t = t_n → ∞ and F ∈ PW_{tT} with ∫_{R∖S}|F|² ≤ 1, |F(x_0)|² ≥ e^{2πtB}, and ‖F‖² ≤ e^{C_0t} by (N). F = ΣF_j, G_i = F_1+…+F_i, H_i = F−G_i.
(0a) *For r, ε > 0 there are ρ, t_0 with |F(z)| ≤ e^{πεt} for |z−x| ≤ ρ, dist(x,S) ≥ r, t ≥ t_0.* Proof. log|F| ≤ C_1t in D(x,r), r ≤ 1. Let |z−x| ≤ r/2, y ≠ 0, ω_z = harmonic measure of the half disc of D(x,r) containing z. On the diameter dω_z ≤ ds/(π|y|), the arc has ω_z ≤ C|y|/r. By Jensen's inequality log|F(z)| ≤ ½log(1+1/(π|y|)) + C C_1t|y|/r. Take the mean over D(z,ρ) for |z−x| ≤ ρ ≤ r/4: log|F(z)| ≤ C(ρ)+2C C_1tρ/r. ∎
(0b) *With R = C_0/g the same holds for all F_j, G_i, H_i if dist(x,S) ≥ R+1.* Proof. ψ(x) = [sin(πt(|T_j|+g)x)/(πx)]·[sin(πtgx/m)/(πtgx/m)]^m, m = ⌈tgR⌉. ψ^ = 1 on |ξ| ≤ t|T_j|/2 and = 0 for |ξ| ≥ t|T_j|/2+tg, so F_j = F∗(e(c_jt·)ψ). For |x| ≥ R: |ψ(x)| ≤ t(|T_j|+g)(m/(πtgR))^m ≤ t(|T_j|+g)e^{−tgR} (t large, 1/π < 1/e). So for real x, dist(x,S) ≥ R: |F_j(x)| ≤ |S|^{1/2}e^{C_0t/2}t(|T_j|+g)e^{−C_0t}+‖ψ‖_2 ≤ C(1+t). For complex z near x as in (0a). ∎

**Step 1 (limits).** For a subsequence (πt)^{−1}log|F_j| → w_j, …|G_i| → γ_i, …|H_i| → χ_i in L¹_loc(C) and in L¹_loc(R), limits subharmonic (or ≡ −∞); limsup of the maxima over a compact K ≤ max_K of the limit (Hartogs). M := max_jw_j on R is upper semicontinuous, M(x_0) ≥ B, M ≤ 0 where dist(x,S) ≥ R+1. A function Φ of the Hardy space with spectrum in [α,∞) has log|Φ(z)| ≤ P[log|Φ|](z)−2παy, y > 0. Hence, for ε > 0 and b_j := (w_j−ε)^+ on R (by (0b) the supports are uniformly bounded, so P[·] converges):
(1.1) w_j(z)+2c_jy ≤ ε+P[b_j](z)+|T_j||y| in C;
(1.2) with c = middle of the gap i: χ_i+2cy ≤ ε+P[(χ_i−ε)^+]−gy for y > 0, γ_i+2cy ≤ ε+P[(γ_i−ε)^+]−g|y| for y < 0.

**Step 2 (ghosts).** *Let x ∈ R∖S. In some disc D(x,ρ): max(γ_i,ε) = max(χ_i,ε) for all i. If M(x) > ε, there is 1 ≤ i ≤ N−1 with γ_i(x) = χ_i(x) = M(x), and M(x) is attained by a part j ≤ i and by a part j > i.* Proof. By (0a) |G_i| ≤ |H_i|+e^{πεt/2} and conversely in D(x,ρ). So the equality holds a.e., hence everywhere (subharmonic functions). From F_j = G_j−G_{j−1}, G_0 = 0, G_N = F: w_j ≤ max(γ_j,γ_{j−1}), and the level of F is ≤ ε/2 at x. So γ_i(x) ≥ M(x) > ε for some 1 ≤ i ≤ N−1, and χ_i(x) = γ_i(x). But γ_i ≤ max_{j≤i}w_j and χ_i ≤ max_{j>i}w_j. ∎

**Step 3 (mass balance).** *Z_ε := {x ∈ R∖S: M(x) > ε} satisfies |Z_ε| ≤ (l_1+l_2)|S|/(2g).* Proof. L := l_1+l_2, Y := max_{j≠k}(b_j+b_k) on R, D_r := (K_rY−Y)/m_r.
(A) D_r ≥ −L on R. Let Y(x) = b_j(x)+b_k(x), j ≠ k. (w_j+2c_jy−ε)^+ is subharmonic and ≤ P[b_j]+|T_j||y| by (1.1), so b_j(x) ≤ K_rb_j(x)+|T_j|m_r. Add the same for k.
(B) liminf_{r→0} D_r ≥ 2g a.e. on Z_ε. Take i from Step 2 and f_− := (γ_i−ε)^+, f_+ := (χ_i−ε)^+ on R. By Step 2 f_−+f_+ ≤ Y on R, and f_−(x) = f_+(x) = M(x)−ε ≥ ½Y(x). Let c be the middle of the gap i. Step 2 also holds for e(−ctz)F (same moduli on R, (0a) with a smaller ρ): V := max(γ_i+2cy,ε) = max(χ_i+2cy,ε) in D(x,ρ), V is subharmonic. We use χ_i above and γ_i below the axis; by (1.2), for r < ρ,
 M(x)−ε = V(x)−ε ≤ ½ mean_{D(x,r)}(P[f_+]−g|y|)^+ + ½ mean_{D(x,r)}(P[f_−]−g|y|)^+.
Here a^+ = a+(−a)^+, and mean(g|y|−P[f_±])^+ ≤ gr·(part of D(x,r) where P[f_±] < gr) = o(r), if x is a Lebesgue point of f_±, because f_±(x) > 0. So Y(x) ≤ 2(M(x)−ε) ≤ K_r(f_++f_−)(x)−2gm_r+o(r) ≤ K_rY(x)−2gm_r+o(r).
(C) Off S ∪ Z_ε we have Y = 0, so D_r ≥ 0. Now ∫D_r = 0, and Fatou's lemma for D_r+L·1_{S∪Z_ε} ≥ 0 gives L|S|+L|Z_ε| ≥ (2g+L)|Z_ε|. ∎

**Step 4 (upper bound).** S ∪ {M ≥ 2ε} is compact. Take a finite union E of closed intervals whose interior contains it, |E| ≤ |S|+|Z_ε|+ε. w_j+2c_jy−|T_j|U_E is subharmonic and bounded above in the plane slit along R∖int E, with boundary values ≤ 2ε. So w_j+2c_jy ≤ |T_j|U_E+2ε in C. Hence **M ≤ l_2U_E+2ε on R∖S**: clear if M(x) ≤ ε; otherwise M(x) = w_j(x) for two different j (Step 2), and one of them has |T_j| ≤ l_2. In the plane slit along R∖int S the function U_E−U_S is harmonic, bounded, continuous, with boundary values U_E. So w_j+2c_jy−|T_j|U_S−l_2(U_E−U_S)−2ε is subharmonic, bounded above, with boundary values ≤ 0 outside the finite set ∂S. By the maximum principle and continuity of the right side
 w_j+2c_jy ≤ (|T_j|−l_2)U_S+l_2U_E+2ε in C.
At x_0: B ≤ M(x_0) ≤ ½(l_1−l_2)|S|+½l_2(|S|+|Z_ε|+ε)+2ε. With Step 3 and ε → 0: 2B ≤ l_1|S|+l_2(l_1+l_2)|S|/(2g). ∎

*Used from outside:* ‖F‖² ≤ e^{C_0t} (Nazarov), U_E ≤ |E|/2 for finite unions, compactness of subharmonic functions.

## 4. The quoted inequality for N ≥ 3, complete proof (fix G2; not needed after Section 3)

ℓ_j^z: F ↦ F_j(z) are functionals on the space PW_{tT} with norm ‖F‖_S² = ∫_{R∖S}|F|², Λ_m(z) = lim (2πt)^{−1}log Σ_{|I|=m}‖∧_{j∈I}ℓ_j^z‖² (level of the m-rowed Gram determinants), Λ_0 = 0, Λ = Λ_N. All these functions are subharmonic (sums of |holomorphic|²); (0a), (0b) hold uniformly on the unit ball. Fix ε > 0 and put **Y := max_{0≤m≤N}(Λ_m−mε)**, the sum of all (level−ε)^+.

**Proposition.** D_r := (K_rY−Y)/m_r satisfies: D_r ≥ −|T| on R; D_r ≥ 0 where Y = 0; and at every x ∈ R∖S with Y(x) > 0 there are m ≥ 1 *different* gaps i_1 < … < i_m, m = the smallest number with Y(x) = Λ_m(x)−mε, such that **liminf_{r→0} D_r(x) ≥ g_{i_1}+…+g_{i_m} ≥ mg.** Hence |D|Λ ≤ −mg in this sense, and g|Z| ≤ g∫_Z m(x)dx ≤ |S||T|.

*Proof.* On S: Y(x) = W_I(x)−mε with W_I = level of ∧_{j∈I}ℓ_j, |I| = m; (W_I−mε)^+ ≤ Y on R, and W_I has the growth of the lengths of I, together ≤ |T|; as in (A). Now x ∈ R∖S. Let Γ_i = ℓ_1+…+ℓ_i, X_i = δ_z−Γ_i, δ_z: F ↦ F(z). By (0a) ‖δ_z‖² ≤ e^{πεt} in a disc D(x,ρ). Write ℓ_j = Γ_j−Γ_{j−1}, Γ_N = δ_z, and expand ∧_{j∈I}ℓ_j: we get products of m different Γ_i, i ≤ N−1, and terms with a factor δ_z; the latter have level ≤ Λ_{m−1}+ε/2. Since Λ_m(x) > Λ_{m−1}(x)+ε (m is the smallest), some 𝒲 := level of Γ_{i_1}∧…∧Γ_{i_m} satisfies 𝒲(x) = Λ_m(x); this also excludes m = N. Let 𝒲′ := level of X_{i_1}∧…∧X_{i_m}. As Γ_i = δ_z−X_i, in the same way 𝒲 ≤ max(𝒲′,Λ_{m−1}+ε/2) in D(x,ρ), and conversely. So with Y_− := max_{k<m}(Λ_k−kε) ≥ 0
 V := max(𝒲−mε,Y_−) = max(𝒲′−mε,Y_−) in D(x,ρ), V subharmonic, V(x) = Y(x) > Y_−(x).
The determinants of X_{i_1},…,X_{i_m} have their spectrum to the right of tΣ_a(left end of T_{i_a+1}), those of Γ_{i_1},…,Γ_{i_m} to the left of tΣ_a(right end of T_{i_a}). Let c* = sum of the middles of the m gaps, G = g_{i_1}+…+g_{i_m}, and on R: f_+ := max(𝒲′−mε,Y_−) ≤ Y, f_− := max(𝒲−mε,Y_−) ≤ Y. Then for y > 0: 𝒲′−mε+2c*y ≤ P[f_+]−Gy and Y_−+2c*y ≤ P[f_+]+Cy; for y < 0 the same with 𝒲, f_−. So V+2c*y ≤ P[f_±]−G|y| except on B_r := {z ∈ D(x,r): V(z) = Y_−(z)}, where it is ≤ P[f_±]+C|y|. Y_− is upper semicontinuous, so V ≤ Y(x)−δ on B_r with some δ > 0; since Y(x) ≤ mean of V over D(x,r) and V ≤ Y(x)+o(1), |B_r|/|D(x,r)| → 0. Therefore
 Y(x) ≤ mean_{D(x,r)}(V+2c*y) ≤ ½K_r(f_++f_−)(x)−Gm_r+o(r) ≤ K_rY(x)−Gm_r+o(r).
The integral of D_r is 0; Fatou's lemma as in (C), then ε → 0. ∎

*Remark.* D's stronger local formula (integral of m−r(left)−r(right) over the hull) is justified only where the set of bases is constant near x. His final inequality is confirmed, with the factor m gained.

## 5. Theorem 1 (comparison theorem)

| Step | What I checked | Result |
|---|---|---|
| (i) | For A = {f > s}: (1/h)∫_A(f−P_hf) = ∫_A∫_{A^c}(f(x)−f(y))dydx/(π((x−y)²+h²)), all terms ≥ 0 and increasing as h → 0. So the limit exists for f and for f* by monotone convergence, and Riesz' inequality passes to the limit. | correct, no regularity needed |
| (ii) | \|D\|Φ(x) = (2/π)p.v.∫φ(y)dy/(x−y) = ∫_{−x}^x\|D\|φ for even φ. Every (−x,x), 0 < x < l, is a level set of f*, because f has no plateaus. | correct |
| (iii), x_1 < l | Pair y > 0 with −y: the sum is ≥ 2Φ(x_1)w(x_1+y) > 0, also if inf Φ on (0,∞) is < −Φ(x_1). | correct |
| (iii), x_1 = l | Φ(l)−Φ(x) ≤ 2∫_x^l f* = O((l−x)^{3/2}); the part \|x−y\| < (l−x)/2 gives ≥ −C(l−x)^{1/2}, the rest ≥ −C(l−x)^{1/2} plus the positive part (Fatou). | correct |
| end | φ(0) ≤ 0, so max f ≤ τl, l = ½\|{f>0}\| ≤ ½\|S\| | correct |

*Cosmetic:* f* is only locally Lipschitz in (−l,l) (this is all that is used). f* = O((l−|x|)^{1/2}) needs f = O(dist^{1/2}) at one end point of {f > 0} only.

*Fix G3 (to be fixed for the use in Sections 2, 3):* there Theorem 1 is applied to levels, whose continuity, piecewise analyticity and absence of plateaus are not proved. The following form needs nothing of this.

**Theorem 1′.** f ≥ 0 bounded and measurable, |{f > 0}| = 2l < ∞, and J(s) := ∫_{f>s}∫_{f≤s}(f(x)−f(y))w(x−y)dydx ≤ τ|{f > s}| for almost every s ∈ (0, ess sup f). Then ess sup f ≤ τl.
*Proof.* By (i) J* ≤ J. Write f*(x) = ∫1_{|x|<r}dν(r), ν ≥ 0 on (0,l], ν((0,l]) = ess sup f. Since ∫_{|x|<a}∫_{|y|>b}w(x−y)dydx = (2/π)log((b+a)/(b−a)) for a < b, the flux of f* through {f* > s} = (−q,q) is h(q) = (2/π)∫log|(q+r)/(q−r)|dν(r). So h(q) ≤ 2τq for the half lengths q of almost all level sets, and by Fatou for their limits. If (q_1,q_2) is a plateau of f*, then ν = 0 there and h is convex on it [second derivative of the logarithm: (q−r)^{−2}−(q+r)^{−2} ≥ 0]; so h(q) ≤ 2τq there too (h(0) = 0 if q_1 = 0). Now I(r) := ∫_0^l log|(q+r)/(q−r)|·l dq/(q(l²−q²)^{1/2}) = π²/2 for 0 < r ≤ l: with l = 1, q = sinφ, I′(r) = 2p.v.∫_0^{π/2}dφ/(sin²φ−r²) = 0, and I(1) = 2Σ_k(2k+1)^{−1}∫_0^{π/2}sin^{2k} = π arcsin 1. Multiply h(q) ≤ 2τq by l/(q(l²−q²)^{1/2}) and integrate: π·ν((0,l]) ≤ 2τl·π/2. ∎

## 6. Sections 2 and 3

*Section 2 (two equal intervals).* The flux argument is correct: {a > s} ⊂ {q > s}; lam lives on {a = q} and has the same mass on both sets (for all s outside a countable set also if lam has atoms); the flux of q through its own level set is ≥ 0. With Theorem 1′ no regularity of a is needed. *Input that is not proved in the note:* the system for (a,q) (Z, 01:33: "derived by hand"). So: valid relative to the limit problem. The conclusion itself does not depend on it: H, 03:51, Theorem 1, gives the exponent π|S||T| for two equal intervals and every finite union S at every n.

*Section 3 (two intervals of any lengths).*

| Step | What I checked | Result |
|---|---|---|
| ab = Λ−vb = min(a,Λ/2) | in (e): vb = v, ab = a < Λ/2; outside: vb = Λ/2 ≤ a | correct, **if** the alternative (e) / {a,v} = {W_1,W_2} holds |
| \|D\|vb ≤ −g in (e) | subharmonicity: W(x) ≤ ½(mean above, growth of W_2)+½(mean below, growth of W_1) | correct for continuous levels; "harmonic across the axis" is not needed (cosmetic) |
| flux | {vb > s} minus {ab > s} lies in (e); \|D\|Λ ≤ \|T\| | correct |
| consequence at x_0 | both parts ≥ A: Λ/2 ≥ A; otherwise ab = (A+v)/2 | correct |
| Remark (common peak) | "ghost ≤ A" is not explained. Add: vb has no maximum in (e), because \|D\|vb ≤ −g there; outside (e) vb = Λ/2 ≤ a ≤ A. | to be fixed (this line) |

*The alternative is the weak point.* For a general positive 2×2 matrix with exponents λ_1 ≥ λ_2 one has two more cases: (α) W_1 = W_2 = a = λ_1 > λ_2; (β) W_1 = W_2 = λ_1 > a > λ_2. Then Λ−vb = λ_2 < a, and the proof bounds only λ_2, not a. The note excludes (α), (β) by "the retraction onto the tripod does not raise energy or a". This needs: the limit of the true levels is the energy minimizer with values in the tree, and it is unique. I found no proof of this (limit_theorem.md does not contain it). So Theorem 3 is **valid relative to the limit problem, a GAP as an unconditional theorem.** Theorem 4 uses only "|D|(W_1+W_2) ≤ −2g on Z", which is proved in Section 3 of this report without any tree.

## 7. Own tests (programs in n131_gaps_audit_code/)

1. `check_thm4.py`: exact largest eigenvalues, |S| = 1, |T| = 3 and 5, N = 2, 3, 4, S with 1 to 4 pieces, gaps from .05|T|, hill climbing, about 376 000 pairs: E ≤ 2π|S||T|·(bound of Theorem 4′) without exception; the largest quotient is the one of one interval (l_2 → 0). Weak test: at this size the logarithmic terms help.
2. `ghost_zone.py`: limit problem for two equal intervals (own solver; 2A agrees with slopes of exact eigenvalues within the oscillation in t): 48 pairs, g = .2 to .8: |Z| is between .28 and .51 of |S||T|/(2g); q ≤ ½U_{S∪Z} on Z in all cases; the ghost zone ends inside the window.
3. Program of the note (`flux2.py`, run on a copy): sup(min(a,Λ/2)−ab), which must tend to 0 if the tripod alternative holds, is .038 at t = 6 (89 pairs) and .023 at t = 12 (47 pairs). This supports the alternative, it is not a proof.
4. By hand: the thresholds g ≥ l_2|T|/(|T|−l_1), g ≥ |T|, g ≥ |T|/2 (N = 2) and the value 1.08 in "Comparison" follow from the formula of Theorem 4 (correct).

## 8. Short conclusions

(1) *The question of the sheet.* The sheet asks for the exponent π|S||T| for all sets. Theorem 4 gives it, for a fixed pair (S,T) and t → ∞, if all gaps of T (or all gaps of S) are at least the mean of the two longest components. It says nothing about short gaps, which are the open case for N ≥ 3. A(S,T) does not give a constant that is uniform in S; for this one needs the uniform form in constructor_A.md.

(2) *Novelty and credit.* Theorem 4 is contained in Theorem 1 of energy/constructor_A.md; the argument (second length for the ghosts, mass balance on the ghost zone) is the same. I read Sections 3.2 and 3.3 there line by line: correct, and they are the finite-t version of Section 3 of this report. For N = 2 the full claim, all lengths and all gaps, is the Main Theorem of that text (computer-assisted; not checked here), so point (1) of "What is missing" is an open point only for a proof without computer. New in the note: Theorem 1 as a comparison theorem with the flux condition, and the short proof of Section 2. New here: the inequality |D|Λ ≤ −(sum of m different gaps) on Z, and Theorem 1′.

(3) *Not checked.* The limit problem as a variational problem (existence, uniqueness, values in the tree); Section 0; Section 5; the thresholds of other lines in "Comparison"; the programs of the note line by line; the Main Theorem of constructor_A.md.
