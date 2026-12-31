Curated by Paata Ivanisvili

# N131, HULLS_12_E.md (hulls ≤ 1.2 times the measure, any numbers of components): hostile audit

Target: `n131_v6_audit_version/HULLS_12_E.md` (md5 c0affedd6a182c11bcb271bf93ff3cb9), programs `n131_v6_audit_version/code_hulls_12/`. Started: Wednesday 30 December 2026, 20:46 PT. No blind report and no other audit of this text was opened.

STATUS: FINAL, 21:10 PT, 30 December 2026. **The theorem is correct. No fatal point, no gap in the logic, no wrong number. One definition must be changed (H1: Ξ(e) for e ≤ 10^{−14}). All computer claims were verified a second time by an independent program in interval arithmetic (20 seconds).**

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem** (both hulls ≤ 1.2) | VALID WITH FIXES: one definition (H1, complete text in Section 8). The statement does not change |
| Lemma 1 (moving gaps), Lemma 2 (reflection, polarization) | VALID |
| Proposition 3 (reflection with two ranges) | VALID (cosmetic C1: β = 0) |
| (2.1) to (2.4), Lemma 4, Proposition 5 | VALID |
| (3.1), (3.2), (3.3), (3.4) | VALID (for e_1 ≤ 10^{−14} with H1) |
| Cases α, β1, β2, β3 | VALID |
| (Q0), (Q1), (Q2), (N3), (N4), (N5) | VALID; verified a second time by my own program in interval arithmetic |
| (N2) for 10^{−14} ≤ e ≤ .0275 | VALID; verified in interval arithmetic, smallest quotient 1.01478 |
| (N2) for e ≤ 10^{−14} "by hand" | VALID WITH FIXES (H1): the argument is complete, but as it is stated (N2) is false for e < 10^{−240} |
| Section 7 (a posteriori bound, quadrature error) | VALID |

**Answers to the attack list**

| Point | Result |
|---|---|
| Proposition 3: list of mirrors, which x are covered | all six cases correct; all x ∈ J covered; both hypotheses 2α+β ≤ \|J\|, α+2β ≤ \|J\| are used in full (7.2) |
| Lemma 1: several vectors, ε → 0 | correct; the limit is taken at the boundary points v, the convex combination holds for every ε |
| Proposition 5: choice of l; case (ii) | correct; the counting of masses and gaps in J″ and Q is right, also if there is no outer gap |
| (3.2) (ii) | correct: r, l are right-continuous step functions, m_1+m_2 = m |
| β2: which block has the largest level | the middle one, but only after the right gap has been moved to .12; the text has the right order |
| β3: three vectors, z_2 ≤ z_1 | correct: the second vector begins with the rest of g_k |
| (N5): inclusion of cells, z_1 with x_2 | correct (coordinates written out in Section 4) |
| Section 7: levels, 4 blocks | correct; the true factor on the ellipse is ≤ 4.5 (claimed 1000) |
| "by hand" complete? | yes, after the change of one definition (H1) |

## 2. Section 1 of the text (Lemma 1, Lemma 2, Proposition 3)

| Step | What I checked | Result |
|---|---|---|
| [FC], Theorem 1 | u = Σ(GJ)^kG1, J(x,y) = (πr²)^{−1} = π^{−1}∫σe^{−σr}dσ, r = c+(sum of the gaps between the two points): every term is a positive mixture of e^{−⟨σ,g⟩} | jointly log-convex, nonincreasing: correct |
| **Lemma 1, several vectors** | with p_{j_1…j_k} = Π_i(a^{(i)}_{j_i}/c_i) (sum 1): Σp·Σ_ic_ie_{j_i} = Σ_ia^{(i)} = g. So g is a convex combination of the corner points v. If two of the j_i coincide, the gap gets the sum of the c_i | correct |
| **Lemma 1, limit ε → 0** | v lies on the boundary of the orthant; (1−ε)v+εg is inside (g > 0 on Y), and Σp((1−ε)v+εg) = g for every ε. So W(g) ≤ max_vW((1−ε)v+εg) for every ε > 0; several gaps tend to 0 at the same time: T(g) ⊂ T′+(−r,r), r → 0, as in [FC] Lemma 2 | limsup ≤ level of the joined set: correct |
| Lemma 1, first line | the gaps that are not used are shortened to 0: levels increase, limit ≤ level of the joined set | correct |
| Lemma 2 (i) | maximum principle for the bounded function u_T(σ̃z)−u_T(z) in {Re z > c} | correct |
| Lemma 2 (ii) | own proof by the maximum principle for three functions, see 7.1 | correct |
| Lemma 2 (iii) | old gap (0,g), new gap (δ,δ+g), c = (δ+g)/2; σ exchanges them; the right remainder [δ+g,δ+g+y] ↦ [−y,0] ⊂ [−X,0]; both cases δ ≤ g and δ > g: the new set is the polarization | correct; also for y = 0 |
| W(m;g) nonincreasing in m ≤ ½; level of m ≤ W(m;g) | (iii) with X = 1−m ≥ ½ ≥ y; (i) at the centre of the gap | correct |
| **Proposition 3, mirrors** | right mirror v/2, v ∈ [A,1]: z ∈ J ↦ [v−½,v/2) ⊂ J; z = ½+s, s ≤ α ≤ A ≤ v ↦ v−½−s ∈ [−½,½]. Left mirrors the same | admissible |
| **Proposition 3, list of steps** | all six cases computed: right: s ≤ a′; a′ < s ≤ 1+a (v+v′ = a′+s; first image < −v′/2, because v < a+s); s > 1+a. Left: u ≤ a; a < u ≤ 2−a (v+v′ = a+u; first image > v/2, because v′ < a′+u); u > 2−a. All v ∈ [A,1], v′ ∈ [A′,1] | every y ∉ J reaches x_1; the number of steps is bounded for bounded y |
| **Proposition 3, which x are covered** | α ≥ β, X = (1−α−β)/2: conditions A ≤ a, A′ ≤ a′, A+A′ ≤ 2a′ hold for 0 ≤ x_1 ≤ X; x_1 = X gives all x ≥ X (α ≤ 2X). Mirror image: −y, 0 < y ≤ Y = min{X,½−α}; y = Y gives all x ≤ −Y (β ≤ 2Y) | all of J is covered if α, β > 0 |
| Proposition 3, β = 0 | then A′ = ε > 0 is needed, so only x_1 ≤ X−ε/2, and x ≥ max{x_1,α−x_1}; for ε → 0 all x ∈ J are covered except possibly 0 and X | dense set: enough by the remark in [P], Section 1. One word is missing in the text (cosmetic, C1) |

## 3. Section 2 of the text ((2.1) to (2.4), Lemma 4, Proposition 5)

| Step | What I checked | Result |
|---|---|---|
| (2.1) | 1 < 2A ≤ H_T·M_S ≤ 1.2M_S by (S3) | correct |
| (2.2) | (S1) with the window J of S, b = H_Tω(J) (from (S3), uniform on S∖J): 1 < \|J\|M_T+H_Tω(J), \|J\| = H_S−Γ−μ; divide by H_T. J = hull S gives η > 0. λ > 1/1.44; smaller λ_0 > 0 is allowed, because ω ≥ 0 (both signs of Γ−η+μ) | correct |
| Lemma 4 | i = largest index with Γ(J_i)−η ≥ G/2, so Γ(J)−Γ(J_{i+1}) > G/2, one side > G/4; the last b_l on this side (l ≤ i) is the outermost part of J_{i+1} there, so all these gaps lie between J and b_l; w_S(b_l) > λ_0(Γ(J_l)−η) ≥ λ_0G/2 | correct |
| Prop. 5, induction | on the number of components outside J; used only for J_l (l ≥ 2) and J″, both contain b_1 or b_l | correct |
| **Prop. 5, choice of l** | l = first index with c ≥ ζΦ_k. If none exists, every b_i has gaps < ζΦ_k between J and itself, so Γ(J) < 2ζΦ_k < Φ_k < G ≤ Γ(J): impossible. For i < l both sides of J_l∖J have gaps < ζΦ_k: Γ(J_l)−η > G−2ζΦ_k > (1−2ζ)Φ_k | correct |
| Prop. 5, lower bound | μ(J_l) > μ_k^−: for l = 1 μ > μ_{k−1} ≥ μ_k^−; for l ≥ 2 Φ(μ(J_l)) > (1−2ζ)Φ_k > Φ(μ_k^−) and Φ is nondecreasing. (2.2): w_S(b_l) > n_k | correct |
| Prop. 5, (Q1), first case of (Q2) | b_l is in the outer block of length ≤ μ_R ≤ μ_k | correct |
| **Prop. 5, case (i)** | m ≤ μ_L: outer block ≤ μ_R = μ−μ_L ≤ μ_k−m; V_3(x,0;c,c′) = V_2(x;c) is included in V̂ | correct |
| **Prop. 5, case (ii)** | m′ = m−μ_L > 0. J″ ends before the first gap right of b_l with outer mass ≤ m′: J″ ⊃ J∪b_l, μ(J″) ≤ μ_L+m′ = m, Γ(J″) = r_1+Γ_L; induction: r_1+Γ_L−η ≤ Φ(m). Q = Γ(J)−Γ_L−c−r_1 ≥ G−c−Φ(m) > c′. If there is no gap with outer mass ≤ m′, J″ reaches the end of S, μ(J″) = μ_L < m, r_1 = 0: the same. Block of b_l: m_j−m_{j′} < μ_R−m′ = μ−m, total m_j ≤ μ_k | correct (this is the delicate step; masses and gaps are counted on the right sides) |
| (2.3), (2.4) | direct | correct |

## 4. Sections 3 and 4 of the text

| Step | What I checked | Result |
|---|---|---|
| J_1 without central gaps | exactly one component lies between the left and the right non-central gaps; its measure is ≥ .76 | J_1 well defined |
| (3.1) | 2(.12+γ_R)+.12+γ_L ≤ .36+2(.2−e_1) = .76−2e_1 ≤ \|J_1\|; e_1 = 0 would give level ≤ M_S ≤ 1 | correct |
| (3.2) (i) | Lemma 1 in S∪J_1 with two vectors, both sums g; middle block ≥ .76; Lemma 2 (iii) with X ≥ .76 ≥ y; one-sided cases = the case x ∈ {0,m} in the definition of G | correct |
| **(3.2) (ii)** | {x : r(x) < g} is an up-set, contains m, r is a right-continuous step function: r(m_1) < g. For x < m_1: r(x) ≥ g, so l(m−x) < g; as x ↑ m_1, m−x ↓ m_2 and right-continuity of l gives l(m_2) < g. m_1 = 0: l(m) < g by (i) | correct; m_1+m_2 = m |
| (3.2) (iii) | e(J′) = e_1+r(m_1)+l(m_2) < e_1+2g, μ(J′) ≤ m_1+m_2; (2.3) | correct |
| (3.3), (3.4) | one central gap at outer masses z, 1−z > .12; level of the block of K ≤ W(min(z,1−z);e_1) ≤ W(.12;e_1). M_T ≤ M_S: d(S) ≤ d(T) ≤ ξ(e_1) | correct |
| "by symmetry y ≥ x" | a gap with both outer masses = ½ belongs to the right group before and after the reflection; then y̌ ≥ x > y ≥ x̌ for the reflected set, so y ≥ x can still be reached | correct |
| Case α | e(J) ≤ 2a; 3y+2x ≤ .6 and γ_R+γ_L ≤ .2−e(J) give both conditions of (2.4); z ≤ y ≤ .2, so the block with J is the long one | correct; contradiction with (N3) also if no central gap lies outside J (e_1 ≤ 2a < e_*) |
| Positions > .25 | chosen gap with outer mass in [.25,½], length ≥ a: level ≤ W(.25;a) < 5/6 | correct |
| β1 | x, y > .12, middle block ≥ ½ | correct |
| **β2, which block is the largest** | [z′\|l\|1−z−z′\|r_0\|z], z ≤ .25 (r_0 ≥ .0145 > a), z′ < .44, middle ≥ .31. Right block ≤ middle block (reflection at the right gap, z ≤ .25 < .31). Moving the right gap to .12 raises the left and the middle block. Now z′ < .44 < .88−z′: left ≤ middle. Then the left gap goes to .12. For z′ ∈ [.44,½]: W(.44;a′) | correct in this order; the order matters (before the move the left block could be the longest one, z′ = .43, middle = .32) |
| β2, concavity | the level is jointly convex in (l,r), so concave loss on the segment l+r = e_* | correct |
| **β3, three vectors** | sums a, g_2 = e_1−a−a′, a′. Right group: g_1,…,g_{k−1} ≤ a < g_1+…+g_k, all central; the rest of the central right gaps has total ≥ e_1−a′−a. Left: total of the gaps 1,…,k is > a, central part ≤ a′, so the non-central part is > a−a′ = .010 > a′ | correct |
| **β3, order z_2 ≤ z_1** | the second vector starts with the rest of g_k: outer mass ≤ m_k ≤ every outer mass of the first group. Equality only if both choose g_k: one gap a+g_2 | correct |
| β3, long block | ≥ 1−.12−.25 = .63 ≥ z_1+g_2 (≤ .25+.184): the whole right part is reflected into it at the centre of the gap a; the left block ≤ .12 as well | largest level: correct |
| **(N5), inclusion of the cells** | right end at 0: right block [−z_2,0] ⊂ [−s_2,0]; middle block ⊂ [−g_2−p_2,−g_2−s_1]; long block: right end −g_2−a−z_1 ≤ −g_2−a−p_1, left end −g_2−a−1+x_1 (the same). New gaps a−(p_2−p_1), g_2−(s_2−s_1) | correct |
| **(N5), lower bound of z_1** | z_1 ≥ (.6−2x)/3 ≥ (.6−2x_2)/3 for x ≤ x_2; the left gap is moved to x_1 ≤ x. The two ends of the x-cell are used in the right places | correct |

## 5. The computations: repeated, and verified independently in interval arithmetic

**5.1 Repetition.** `verify_out_rig` (21.6 s) gives a table that is identical with `rig_6944.txt`; `verify_12_rig` (5 min 42 s) gives the log of the author: ALL CLAIMS HOLD. The programs do what Sections 5 and 6 say (read line by line; cells of (Q2), (N2), (N5) cover the stated ranges, all roundings of cells are harmless).

**5.2 Independent program** `hull12_iv.c` + `ivlevel.h` + `gen_tab.py` (own code, nothing copied). Differences: (1) INTERVAL arithmetic with directed rounding in every operation; lengths and gaps are intervals; .6944, .004, .013, .003, .0275 are exact rational numbers. (2) P is given by its zeros, one in each block, so |P| is a product of distances, and the only subtraction is the distance to the zero in the own block. (3) 16 nodes per panel; nodes, weights and the ellipse bounds (ϱ = 7/2) come from ball arithmetic (200 bits). (4) The quadrature error (64/15)Mϱ^{−32}/(1−ϱ^{−2}) is computed for every panel, with a proved bound M of the integrand on the ellipse. (5) Own cells, chosen adaptively; own search for m, g, m(c). Result (20 seconds, `hull12_iv.txt`):

| Claim | Result in interval arithmetic |
|---|---|
| (Q0) | 3.24026367·10^{−4} ≤ 3.24026384·10^{−4}: verified (Φ_0 was chosen by bisection, so the margin is small by construction) |
| (Q1), (Q2), k = 1,…,241 | verified for the table as it is (25 038 cells in c, 148 179 cells in x) |
| **(N2)**, the most delicate one | 383 cells in [10^{−14},.0275]: smallest quotient **1.01478** at e = .02742 (m = .0408, g = .00236): verified |
| (N3) | .963743 < 1: verified |
| (N4) | .17882, .17057, .18004, .17431, .25825 > 1/6: verified |
| (N5) | whole region x ∈ [0,.12], z_1 ≤ .25, z_2 ≤ z_1, e_1 ≥ .0275: verified with 3497 adaptive boxes |

*Test of the routine:* 40 random sets against a solution with 40 digits: true value ≤ interval bound ≤ true value+8·10^{−13}|T|. 200 000 random sets with 2 to 4 blocks (gaps down to 10^{−14}): the author's bound is larger than mine in every case, by 1.6·10^{−11} to 9·10^{−9}.

**5.3 The error estimate in Section 7 of the text.**

| Step | What I checked | Result |
|---|---|---|
| a posteriori bound | P/R^{1/2} = 1+c_1/z+…, so h = Im z+c_1arg z+O(1) is bounded apart from Im z for ANY real monic P; ∂_yh = 0 on T; h = r_1+…+r_j on the gaps; maximum principle for the bounded function u_T−h (reflected to ℂ∖(ℝ∖T)): \|u_T−h\| ≤ max_j\|r_1+…+r_j\| | level ≤ 2max\|∫_{a_i}^x\|+4Σ\|r_j\|: correct; the solution of the linear system need not be accurate |
| maximum over x | the integrand has one zero per block (n zeros, one sign change in each block because r_j ≈ 0); the program evaluates there | correct |
| ellipse ϱ = 5 | first panel [0,h_1]: the singularity ±i arsinh q, q = (d/L)^{1/2}, is outside iff arsinh q > 1.108h_1; true for h_1 ≤ min{.7q,π/4}. Later panels [s,2s]: real part −1.5s against the semi-axis 1.3s. Largest panel: 2.8π/8 < π/2 | analytic: correct |
| formula | N-point Gauss, \|a_k\| ≤ 2Mϱ^{−k}, even k ≥ 2N, 2+2/(k²−1) ≤ 32/15: error ≤ (64/15)Mϱ^{−2N}/(1−ϱ^{−2}) | correct |
| **factors 40 (n ≤ 3), 1000 (n = 4, 5)** | needed: max on the ellipse ≤ factor·∫_{−1}^1A. 5100 random sets, n = 2,…,5 (`ellipse_claim.py`): the true factor is ≤ 4.5 in all cases | the claim is true with a large reserve; for 4 blocks the real relative error is ≤ 3·10^{−13}, the program allows 10^{−10} |
| rounding | "< 10^{−13} relative to A" is an operation count | not needed any more: 5.2 |

## 6. "(N2) for e ≤ 10^{−14} by hand": is it complete?

| Step | What I checked | Result |
|---|---|---|
| (i) | u ≤ u_hull ≤ 1.01(s+g+y)^{1/2}; for w ∈ b the distance to the point s is ≥ s+g; ∫_0^∞(s+g)^{−3/2}ds = 2g^{−1/2}; 2·1.02/π = .649 ≤ .66; 2∫G_b(z,·) = 2u_b ≤ y. Three blocks: the far outer block lies inside the hull, so it is included in the integral over s | correct |
| (ii) | w_i ≤ .1333√e+2e ≤ .14√e; exit density (1/π)(δ/s)^{1/2}(δ+s)^{−1}((ℓ−δ)/(ℓ+s))^{1/2} ≤ (1/π)(sδ)^{−1/2}; P ≤ (2/π)√e; 2u ≤ 1−e+.18e for δ ≥ .01; ≤ .2+.28√e otherwise; every splitting y_1+y_2 = 2e, also (0,2e) | G(2e,e) ≤ 100e: correct |
| (iii) | 4·.77 = 3.08 ≤ 3.1; .66(.77)^{−1/2} = .752; G < 2.17μ^{2/3} < 3.1μ^{2/3}: contradiction. (3.2) with m = 2e: 201e+3.1(2e)^{2/3} ≤ 4.93e^{2/3} | correct |
| (iv) | u_T = u_I−E_x[u_I(X_τ)]; u_I ≥ (.12·.88)^{1/2} = .325 on Z; πG_I(−.44,.76) = .469; inside Z the numerator is .8448, in length units ln(.4224) < 0 ≤ .01; sup_w∫_Zln(1/\|w−z\|)dz = e(ln(2/e)+1); 2·.46·.32 = .2944 | correct |
| end | e^{2/3}(ln(2/e)+1.01) is increasing and ≤ 1.58·10^{−8} | .29/(ln(2/e)+1.01)−e > 8e^{2/3} for all 0 < e ≤ 10^{−14}: correct |
| **what is missing** | the number Ξ(e) of Section 3 is ≥ Φ_0 = 9.33·10^{−4} for EVERY e > 0 (Φ is a step function), but Ψ(.12;e) = (.504+o(1))/ln(1/e) → 0. So (N2), "0 < e ≤ e_*", is false as it stands for e < 10^{−240} | the argument is complete, the DEFINITION of Ξ must be changed for e ≤ 10^{−14}: fix H1 |

(Numbers: `byhand.py`, 40 digits.)

## 7. Decisive points, own derivation

**7.1 Lemma 2 (ii) (polarization), short proof.** Let u = u_T, u′ = u_{T′}, z in the closed half-plane Re z ≤ c, z* = σ̃z. Put w_1 = u′(z)−u(z), w_2 = u′(z)−u(z*), w_3 = ½[u′(z)+u′(z*)−u(z)−u(z*)]. All three tend to 0 at ∞. Suppose min(w_1,w_2,w_3) = −m < 0 at a point p. Off ℝ and off the line they are harmonic. At a point z < c with z, z* ∈ T all are harmonic; with z, z* ∉ T all are 0; if z ∈ T, z* ∉ T: w_2 = u′(z) ≥ 0, w_3 = ½w_1 > −m, w_1 is harmonic; if z ∉ T, z* ∈ T: w_1 ≥ 0, w_3 = ½w_2, w_2 is harmonic. On the line w_1 = w_2 = w_3, and w_3 is symmetric with respect to the line, so it is ≥ −m on both sides and harmonic near p. So −m would be attained at an inner point of a harmonic function: contradiction. Hence w_1 ≥ 0. ∎

**7.2 Proposition 3.** The two ranges are exactly what is needed: a right mirror v/2 sends the part of S beyond J on the right (s ≤ α) into J iff v ≥ α (and v ≤ 1). To bring a point from the right at distance s > a′ to x_1 one needs a right and a left mirror with v+v′ = a′+s, v ≥ A, v′ ≥ A′; for s slightly above a′ this forces A+A′ ≤ 2a′. So x_1 ≤ X = (1−α−β)/2, and from x_1 = X the mirrors v = x+X ≥ α reach all x ≥ X iff α ≤ 2X, that is 2α+β ≤ 1. For x < 0 the mirror image needs in addition α ≤ ½−y (now α is the range of the "second" side), which gives Y = min{X,½−α}, and β ≤ 2Y is again α+2β ≤ 1 and 2α+β ≤ 1. So the two hypotheses of Proposition 3 are used in full, and no x is left out.

**7.3 The chain of inequalities.** e_1 > 0 → (3.2): the level of T is ≥ 1/(1+Ξ(e_1)) → d(S) ≤ d(T) ≤ ξ(e_1), where e_1 belongs to the set S with the LARGER level. Then S itself has central gaps of total length e_1, which costs d(S) ≥ Ψ(.12;e_1), more than ξ(e_1) for e_1 ≤ .0275 (N2), and for larger e_1 either one long window catches almost all central gaps (case α, Proposition 3) or a central gap group sits at an outer mass ≥ (.6−2x)/3 (case β, (N4), (N5)). There is no circular use: Φ is fixed first (for every S and T with 2A > 1), then Ξ, then e_*, then a, a′.

**7.4 Order of the constants.** h = 1.2 → λ_0 = .6944 → ζ = .004 and the table (μ_k,Φ_k) → Ξ, ξ → e_* = .0275 → a = .013, a′ = .003. Conditions used: a < e_*−a, a′ < a−a′, 2a < e_*, a′ < e_*−a; all true.

## 8. Issues and complete texts of the fixes

No fatal point, no gap in the logic, no wrong number.

**H1 (to be fixed; one definition).** (N2) is claimed for all 0 < e ≤ e_*, but with the definition of Ξ in Section 3 it is false for e < 10^{−240} (see Section 6). New text, directly after the definition of Ξ(e):

> *For 0 < e ≤ 10^{−14} we put Ξ(e) := 8e^{2/3} instead of the infimum. (3.2) remains true for these e_1: by (ii) and (iii) at the end of Section 5, (3.2) (i) to (iii) with m = 2e_1, g ↓ 100e_1 and the bound Γ(J′)−η ≤ 3.1(2e_1)^{2/3} in the place of Φ(m) give 1/M_T−1 ≤ 201e_1+3.1(2e_1)^{2/3} ≤ 8e_1^{2/3}. Ξ is nondecreasing on (0,.2], because the infimum is ≥ Φ_0 = 9.3·10^{−4} for e > 10^{−14}.*

and in Section 5: "*(iii)* … So (3.2) holds with Ξ(e) = 8e^{2/3} for e ≤ 10^{−14}." The rest of the text does not change.

**Cosmetic.**
- C1 (Proposition 3, β = 0). A′ must be positive, so x_1 = X is not allowed if β = 0. Text: "If β = 0, take A′ = ε > 0; then x_1 ∈ [0,X−ε/2] is allowed, and ε → 0 gives all x ∈ J except possibly x = X (this exception occurs only for α = ½). By the remark in Section 1 of [P] a dense set of points x is enough."
- C2 (Section 4, "By symmetry let y ≥ x"). Text: "(A gap with both outer masses equal to ½ is a right gap for S and for its mirror image. If y < x for S, then y ≥ x for the mirror image, because this gap is the innermost one.)"
- C3 (Status, Section 7). The sentence "the bound for the rounding errors is an operation count, not interval arithmetic" can be replaced by: "All claims (Q0)–(Q2), (N2)–(N5) were verified a second time by an independent program in interval arithmetic (directed rounding, quadrature error bounded for every panel; 20 seconds)."
- C4 (Section 7). The factors 40 and 1000 are far from sharp; the true factor (maximum on the ellipse against ∫_{−1}^1A) is ≤ 4.5 in 5100 random sets with 2 to 5 blocks.
- C5 (programs). The head of `verify_12_rig.c` names a claim (N1) that does not exist in the text; the head of `verify_out_rig.c` refers to another file.

## 9. Inputs, tests of the statement, closing remarks

**Inputs that are quoted.** (S1), (S3): used with the right roles and factors (2A = double exponent, b = H_Tω(J)). [FC]: Theorem 1 and Lemma 2 checked here (Section 2). Theorem P with weight 0: I re-derived its proof from the reflection theorem (p_y(v) ≤ e^{o(t)}p_{x_1}(v) for all v and all y ∉ S_s; D = det(F_j^{(i)}) has its spectrum in tT_1+…+tT_N, an interval of length t|T|; |D(y)|² ≤ p_y(e)²det 𝒦̄(y) ≤ e^{o(t)}det 𝒦̄(x_1) off S_s; |D(x_1)|² = p_{x_1}(e)²det 𝒦̄(x_1); Phragmén–Lindelöf). The reflection theorem itself (limit_theorem.md, Theorem R) is quoted, not audited here.

**Tests of the statement.** `pairs_test.py`: exact largest eigenvalues for |S| = 1, |Σ| = T = 3, 5, 7, two to four components in each set, hulls ≤ 1.2 (half of the runs with gaps of total length exactly .2), 129 000 pairs, hill climbing for E(S,Σ): never larger than for two intervals; the best pairs are the degenerate ones (all components but one have measure ≤ .014). No sign of a contradiction.

**(1) Does it answer the question of the sheet?** No, only a part. *Proved:* for each fixed pair of finite unions with |hull S| ≤ 1.2|S|, |hull T| ≤ 1.2|T| the exponent of S, tT for t → ∞ is at most π|S||T|t; the numbers of components, the gaps and the sizes of the pieces are arbitrary. *Not proved:* a bound that is uniform in the number of components for finite t; measurable sets; hulls larger than 1.2 (the number comes from the method: (N2) has a margin of 1.5 % only). *Heuristic:* nothing in the proof.

**(2) Novelty and credit.** No new search of the literature. Polarization of domains: Dubinin, Betsakos, Brock–Solynin (credited in the text). The combination "convexity of the levels in the gaps" + "both sets must have visible mass outside of the central window" is, as far as I know, new in this project; it replaces 1.08 and 1.1 of earlier versions.

**(3) What was not checked.** Theorem R of limit_theorem.md; the other files of the folder; the remarks after the proofs ("Meaning").

*Own programs* (`EX/n131_hulls12_audit_code/`): `gen_tab.py` → `tab.h`; `ivlevel.h`, `hull12_iv.c` (complete verification; compile line in the head of `ivlevel.h`; `./hull12_iv ../n131_v6_audit_version/code_hulls_12/rig_6944.txt QN`); `test_level.c`, `cmp_level.c`, `cmp_level.py` (tests of the routine; `cmp_level.c` needs the author's `levup6.h`); `ellipse_claim.py`; `byhand.py`; `pairs_test.py`; outputs `.txt`.
