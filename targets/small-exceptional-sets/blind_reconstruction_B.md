Curated by Paata Ivanisvili

# N234, small exceptional sets in Turan's lemma: blind reconstruction B (level 2)

Started 29 December 2026, 17:27 Pacific time. Read: only `blind_inputs/n234_blind_statements_level2.md` (setting, claims, statements of
Lemmas A, B, C without proofs) and the two rule files. Nothing else about this problem was opened.

STATUS: FINISHED 29 December 2026, 17:52 Pacific time. Complete proof (Sections 1-9); one full reading by the author after writing, parts changed later (2.3, 8, 9) re-read

## 0. Verdicts
- **Theorem 1: PROVED (level 2)**, even with e^{4βn} instead of e^{5βn} (Sections 1–6).
- **Theorem 2: PROVED (level 2)** (7.1). **Corollary 3: PROVED (level 2)** (7.2), without (Ni).
- **Remark on the rate: PROVED (level 2) in a stronger form**: C(log log(1/x))²/log(1/x) (Section 8).
- Lemma A: proved, true as written (Section 3 with the additional floor M_j ≥ ne^{−j}; without it see 9.1).
- Lemma B: proved, true as written (Section 4, 9.2).
- Lemma C: proved, true as written (Section 5, 9.3). In its use in Proposition D the constant C_4 must depend on β (C_4 ≥ 2log(2/κ)); with an absolute C_4 the pointwise argument at the good indices has a gap (9.4). Repaired here.
- Quoted results used: (N) and (H), as stated in the statements file, and Vitali's covering lemma, the maximum principle for bounded subharmonic functions in a half plane.

- Not checked: the quoted theorems (N) and (H) themselves (used exactly as stated in the statements file).

*Idea.* Between two neighbouring scales the filter has a kernel with decay exp(−(Mw|τ|/H)^{1/2}). If the coarse sum P_j is large at t, a penalized maximum gives a point s where the finer sum P_{j+1} is large and is
almost the largest value on the whole line, up to the factor exp((Mw|u−s|/H)^{1/2}); the mean value inequality for the logarithm of a function of exponential type then shows that P_{j+1} is large on a fixed proportion of
an interval around t. This costs a factor c(β) in measure, and an averaging over the level μ shows that this happens only N_0(β) times on the way from the coarsest to the finest scale.


## 1. Conventions and the order of the constants

I = [0,1], δ(u) = dist(u, I) for real u. An n-term sum may have zero coefficients. For real u the elementary inequality
 (1.1) log(1+2x) ≤ 2√x (x ≥ 0)
is used often (x ≤ 1: 2x ≤ 2√x; x ≥ 1: derivatives 2/(1+2x) ≤ 1/√x and log 3 < 2).

*Absolute constants.* A ≥ 2 from (N); C_0 = log(2A), C_1 = 2C_0+2, C_2 = C_1+4, C_3 = C_1+C_0. The function
 g(y) = (1/(π²|y|)) log|(1+|y|)/(1−|y|)|  (Section 2.3) and G_2 = ‖g‖_{L²(R)} < ∞, C_5 = ∫|y|^{1/2} g = 4/π, a_0 = 5, c_3 = 1/(4G_2²).

*Constants depending on β ∈ (0,1), in the order of their choice.*
1. σ_0 = β/(8C_2), κ = σ_0/8 (so κ < 1/100), H = 2400/κ², e^q = 4 + 96/κ (so q > 4);
2. C_4 = max(4C_0, 2 log(2/κ)); N_0 = D′ = 8(C_4+1)C_2/β; D = 2(3+C_0)D′ (so D ≥ 13, D ≥ C_3, D ≥ C_4);
3. C_6 = max{144 D²He^{2q}/κ, 2304 C_5²D²/κ², 216 e D H e^{2q}, 5184 e²C_5²}, c = c_3/(10(C_6+a_0)) (< 1);
4. r = β²/1152; K = 64 (C_2+C_3)² H/r; ρ = min{1/8, (β/(4Ke^q))·(β/(4C_3G_2))²};
5. x(β) = c^{N_0} ρ; n(β) at the very end (only Section 6.3 needs n large).

(C_4 depends on β through log(2/κ); see the comments in Section 9.) Note 4r + 2ρ ≤ 1/2.

*Normalisation.* f is an n-term sum, |f| ≤ 1 on I∖G, |G| ≤ x(β) ≤ ρ. A centre ω_0 is fixed; f is replaced by e^{−iω_0t}f(t), so
ω_0 = 0. The frequencies are ω_1,…,ω_n. w_j = K n e^{qj}, J ≥ 1 is chosen with w_J ≥ max|ω_k|. Ω = [2r, 1−2r].

## 2. Kernels with subexponential decay and a mean value inequality

**2.1 The measures μ_m.** For an integer m ≥ 1 let μ_m be the law of X = Σ_{k≥0} Σ_{l≤m2^k} b_k U_{k,l}, where U_{k,l} are independent and
uniform on [−1,1] and b_k = 6/(π² m 2^k (k+1)²). As Σ_k m2^k b_k = 1, μ_m is a probability measure on [−1,1] (absolutely continuous).
Ψ_m(τ) = ∫e^{iyτ}dμ_m(y) = Π_k (sin(b_kτ)/(b_kτ))^{m2^k}, so |Ψ_m| ≤ 1. Put v_0 = eπ²/6 = 4.47….

*Claim.* |Ψ_m(τ)| ≤ exp(−(m|τ|/45)^{1/2}) if |τ| ≥ v_0 m.
*Proof.* Let |τ| = mv, v ≥ v_0. Let k ≥ 0 be the largest integer with 2^k(k+1)² ≤ v/v_0; this means b_k|τ| ≥ e, so
|Ψ_m(τ)| ≤ e^{−m2^k}. By maximality 2^{k+1}(k+2)² > v/v_0, and (k+2)² ≤ 5·2^k for all k ≥ 0 (check k = 0,1,2,3; for k ≥ 3 the ratio of
consecutive left sides is ≤ 1.44). Hence 10·4^k > v/v_0, 2^k > (v/(10v_0))^{1/2} ≥ (v/45)^{1/2} and m(v/45)^{1/2} = (m|τ|/45)^{1/2}. ∎

**2.2 The kernels k_M (M ≥ 1 real).** B = 3+48/κ, b = B−3. Let V̂ be the trapezoid: 1 for |ω| ≤ B−b = 3, 0 for |ω| ≥ B+b, linear in between.
With Λ_R(ω) = (1−|ω|/R)_+ we have V̂ = ((B+b)Λ_{B+b} − (B−b)Λ_{B−b})/(2b); the inverse Fourier transform of Λ_R is a nonnegative
function with integral 1, so V̂ is the Fourier transform of a function V with ‖V‖_1 ≤ 2B/(2b) = 1+κ/16 ≤ e^{κ/16}. Put φ = |V|.
For M ≥ 1 let m = 2^p ≤ M < 2m, θ = M/m − 1, μ^M = (1−θ)μ_m + θμ_{2m}, Ψ^M = (1−θ)Ψ_m+θΨ_{2m}, k_M = V·Ψ^M.
(a) k̂_M(ω) = ∫k_M(τ)e^{−iωτ}dτ = ∫V̂(ω−y)dμ^M(y) is in [0,1], equals 1 for |ω| ≤ 2 and 0 for |ω| ≥ B+b+1 = 4+96/κ = e^q.
(b) For every fixed ω, M ↦ k̂_M(ω) is continuous on [1,∞) (piecewise linear between powers of 2, with matching values).
(c) |k_M(τ)| ≤ φ(τ) exp(κM/16 − (M|τ|/H)^{1/2}) for all τ, with ‖φ‖_1 ≤ e^{κ/16}.
*Proof of (c).* Let m′ ∈ {m,2m}; M/2 < m′ ≤ 2M. If |τ| ≤ v_0m′ ≤ 2v_0M, then (M|τ|/H)^{1/2} ≤ M(2v_0/H)^{1/2} = κM(2v_0/2400)^{1/2} ≤ κM/16
and |Ψ_{m′}| ≤ 1 suffices. If |τ| > v_0m′, then by 2.1 |Ψ_{m′}(τ)| ≤ exp(−(m′|τ|/45)^{1/2}) ≤ exp(−(M|τ|/90)^{1/2}) and H ≥ 90. ∎

For w > 0 the function ν(τ) = w k_M(wτ) has the symbol k̂_M(ω/w), and for a finite sum p(t) = Σc_ke^{iω_kt}:
(p∗ν)(t) = ∫p(t−τ)ν(τ)dτ = Σ c_k k̂_M(ω_k/w)e^{iω_kt}.

**2.3 Mean value inequality.** *Let Q ≢ 0 be a finite sum Σc_ke^{iω_kt} with all |ω_k| ≤ W, s ∈ R, R > 0. Then*
 (2.1) log|Q(s)| ≤ WR + ∫_R log|Q(s+Ry)| g(y) dy,
*g ≥ 0 is a probability density, g(y) ≤ 0.28 y^{−2} for |y| ≥ 2 (hence ∫_{|y|≥a} g ≤ 0.56/a for a ≥ 2, and ∫_{|y|≥a_0} g ≤ 1/8), ∫|y|^{1/2}g = 4/π.*
*Proof.* F(z) = e^{iWz}Q(z) is entire and bounded in {Im z ≥ 0}, since W+ω_k ≥ 0. For N > 0 the function max(log|F|, −N) is bounded and
subharmonic in the upper half plane and continuous up to the real line, so it is at most the Poisson integral of its boundary values
(maximum principle for bounded subharmonic functions U in a half plane with continuous boundary values: apply the usual
maximum principle on large half discs to U − (Poisson integral) − ε log|z+i| and let ε → 0). N → ∞ and monotone convergence give for y > 0
 log|Q(x+iy)| ≤ Wy + (1/π)∫ y/((x−u)²+y²) log|Q(u)|du, and the same with |y| for y < 0 (use e^{−iWz}Q).
Average over the circle z = s+Re^{iϑ}: subharmonicity of log|Q| gives log|Q(s)| ≤ (2/π)WR + ∫log|Q(s+Ry)|g(y)dy with
 g(y) = (1/2π)∫_0^{2π} (1/π)|sin ϑ|/((y−cos ϑ)²+sin²ϑ) dϑ = (1/π²)∫_{−1}^1 dx/(1+y²−2yx) = (1/(π²|y|)) log|(1+|y|)/(1−|y|)|
(Tonelli is allowed because log|Q| is bounded above). g is an average of probability densities. For |y| ≥ 2,
log((|y|+1)/(|y|−1)) = 2 artanh(1/|y|) ≤ (2/|y|)/(1−y^{−2}) ≤ (8/3)/|y| and 8/(3π²) < 0.28. The harmonic extension of |x|^{1/2} is
R^{1/2}cos((ϑ−π/2)/2)/cos(π/4) at Re^{iϑ}, 0 < ϑ < π, and its mean over ϑ is (4/π)R^{1/2}. g has only logarithmic singularities, so G_2 < ∞. ∎

## 3. Lemma A (filtered sums) — proved, with one additional property (a floor for M_j)

z_j = #{k : 2w_j < |ω_k| < w_{j+2}}, 𝓘 = {0 ≤ j ≤ J−1 : z_j ≥ 1}.

**Lemma A.** *Let |f| ≤ 1 on I∖G, |G| ≤ ρ. There are sums P_J = f, P_{J−1},…,P_0, levels 0 = λ_J ≤ λ_{J−1} ≤ … ≤ λ_0 ≤ C_1n and numbers M_j
(j ∈ 𝓘) such that*
(A1) *P_j = P_{j+1}∗ν_j, ν_j(τ) = w_jk_{M_j}(w_jτ), if j ∈ 𝓘, and P_j = P_{j+1} if j ∉ 𝓘. The frequencies of P_j lie in (−w_{j+1}, w_{j+1}) for
0 ≤ j ≤ J, and the coefficients of P_0 are those of f multiplied by numbers in [0,1] which are 1 if |ω_k| ≤ 2w_0;*
(A2) *|{t∈Ω : log|P_j(t)| > λ_j}| ≤ ρ for all j; if λ_j > λ_{j+1}, then |{t∈Ω : log|P_j(t)| > μ}| > ρ for every μ < λ_j;*
(A3) *Σz_j ≤ 2n; M_j ≥ max(z_j, n e^{−j}, λ_j−λ_{j+1}) for j∈𝓘; Σ_{j∈𝓘}M_j ≤ C_2n;*
(A4) *|P_{j+1}(u)−P_j(u)| ≤ e^{λ_j+C_0z_j}(1+2δ(u))^{z_j} for j∈𝓘, u∈R; |P_j(u)| ≤ e^{C_3n}(1+2δ(u))^n for 0≤j≤J, u∈R.*

*Proof.* (i) *Counting.* |ω_k| = x > 0 is counted in z_j iff log(x/(Kn))/q − 2 < j < log(x/(2Kn))/q, an open interval of length < 2; so at most
twice, and Σz_j ≤ 2n. If the frequencies of P_{j+1} are in (−w_{j+2},w_{j+2}) and j ∉ 𝓘, they are in [−2w_j,2w_j] ⊂ (−w_{j+1},w_{j+1}). For j∈𝓘
the symbol of ν_j vanishes for |ω| ≥ e^qw_j = w_{j+1} and is 1 for |ω| ≤ 2w_j (2.2(a)). This gives (A1) for any choice of M_j ≥ 1, and
P_{j+1}−P_j is always a z_j-term sum (zero if j ∉ 𝓘).

(ii) *Levels.* For h continuous on Ω let Λ(h) = inf{λ∈R : |{t∈Ω : log|h(t)|>λ}| ≤ ρ} ∈ [−∞,∞). The set for λ = Λ(h) has measure ≤ ρ (increasing
unions), and for μ < Λ(h) the measure is > ρ. If sup_Ω|h−h′| ≤ ε then e^{Λ(h′)} ≤ e^{Λ(h)}+ε, so h ↦ e^{Λ(h)} is continuous for the sup norm.

(iii) *Choice of M_j.* λ_J = 0; (A2) holds for j = J because |G| ≤ ρ. Let P_{j+1}, λ_{j+1} be given. If j ∉ 𝓘 put P_j = P_{j+1}, λ_j = λ_{j+1}. Let j∈𝓘,
m_j = max(z_j, ne^{−j}) ≥ 1. For M ≥ m_j let h_M = P_{j+1}∗(w_jk_M(w_j·)) and Γ(M) = max(λ_{j+1}, Λ(h_M)) − λ_{j+1} ≥ 0. By 2.2(b) (finitely many
frequencies) M ↦ h_M is continuous in the sup norm, so by (ii) Γ is continuous on [m_j,∞); it is bounded since |h_M| ≤ Σ|c_k|. If Γ(m_j) ≤ m_j let
M_j = m_j. If Γ(m_j) > m_j, the continuous function Γ(M)−M is positive at m_j and tends to −∞, so there is M_j > m_j with Γ(M_j) = M_j. Put
P_j = h_{M_j}, λ_j = λ_{j+1}+Γ(M_j) = max(λ_{j+1}, Λ(P_j)). Then (A2) holds, M_j ≥ max(m_j, λ_j−λ_{j+1}) and M_j ≤ m_j+(λ_j−λ_{j+1}). Therefore
 (3.1) Σ_{i∈𝓘, i≥j} M_i ≤ Σz_i + Σ_{i≥0} ne^{−i} + λ_j ≤ 4n + λ_j.

(iv) *Bound of the levels.* (N) with E = I∖G (|E| ≥ 1/2) and the interval [−δ(u),1+δ(u)] gives |f(u)| ≤ (2A(1+2δ(u)))^n for all real u. For u ∈ I,
δ(u−Στ_i) ≤ Σ|τ_i| and 1+2Σ|τ_i| ≤ Π(1+2|τ_i|); hence
 |P_j(u)| ≤ (2A)^n Π_{i∈𝓘,i≥j} ∫(1+2|τ|)^n|ν_i(τ)|dτ.
Here M_iw_i ≥ ne^{−i}·Kne^{qi} ≥ Kn², so (1+2|τ|)^n ≤ e^{2n√|τ|} ≤ exp((M_iw_i|τ|/H)^{1/2}) (K ≥ 4H), and by 2.2(c) each integral is
≤ e^{κM_i/16}‖φ‖_1 ≤ e^{κM_i/8}. With (3.1): log|P_j| ≤ C_0n+(κ/8)(4n+λ_j) on I. If λ_j > 0, let j′ ≥ j be the largest index with λ_{j′} = λ_j; then
λ_{j′} > λ_{j′+1}, λ_{j′} = Λ(P_{j′}) ≤ C_0n+(κ/8)(4n+λ_{j′}), and so λ_j ≤ 2(C_0+1)n = C_1n. With (3.1), Σ_{𝓘}M_i ≤ (4+C_1)n = C_2n.

(v) *(A4).* On Ω minus a set of measure ≤ 2ρ we have |P_{j+1}|, |P_j| ≤ e^{λ_j}; this part of I has measure ≥ 1−4r−2ρ ≥ 1/2. (N) for the z_j-term sum
P_{j+1}−P_j and the interval [−δ(u),1+δ(u)] gives |P_{j+1}(u)−P_j(u)| ≤ (2A(1+2δ(u)))^{z_j−1}·2e^{λ_j} ≤ (2A)^{z_j}(1+2δ(u))^{z_j}e^{λ_j}. In the same way
|P_j(u)| ≤ (2A(1+2δ(u)))^{n−1}e^{λ_j} ≤ e^{(C_0+C_1)n}(1+2δ(u))^n. ∎

*Remark.* The floor ne^{−j} is used twice: for the tails of the kernels outside I in (iv), and in Lemma B (it makes the hypothesis n ≤ DM_je^j of
Lemma B automatic). It costs only O(n) in ΣM_j.

## 4. Lemma B (one step from a coarse to the next finer scale) — proved

η_j = (r/8)e^{−(q−1)j}. The objects are those of Lemma A.

**Lemma B.** *Let j∈𝓘, ℓ ≥ 0, and assume* (4.1) λ_{j−i}+C_0z_{j−i} ≤ ℓ+DM_je^i *for all 0 ≤ i ≤ j with j−i∈𝓘. Let r ≤ r′ ≤ 2r, let
Y ⊂ [r′,1−r′] be measurable and log|P_j| > ℓ on Y. Then |{t∈[r′−η_j,1−r′+η_j] : log|P_{j+1}(t)| > ℓ−κM_j}| ≥ c|Y|.*

*Proof.* Write M = M_j, w = w_j, v = log|P_{j+1}|. By (A3): (4.2) Mw ≥ ne^{−j}·Kne^{qj} = Kn²e^{(q−1)j}, 1 ≤ M ≤ C_2n, n ≤ Me^j.

**Step 1 (penalized maximum).** Let t∈Y. By (A1) and 2.2(c)
 e^ℓ < |P_j(t)| ≤ ∫|P_{j+1}(t−τ)| wφ(wτ)e^{κM/16−(Mw|τ|/H)^{1/2}}dτ ≤ e^{κM/16+κ/16} sup_{u∈R} |P_{j+1}(u)|e^{−(Mw|u−t|/H)^{1/2}}.
P_{j+1} is continuous, bounded on R and ≢ 0, so the supremum is attained at a point s = s(t). Let L = v(s), T = |s−t|. Then
 (4.3) L ≥ ℓ − κM/8 + (MwT/H)^{1/2},  (4.4) v(u) ≤ L + (Mw|u−s|/H)^{1/2} for all u∈R;
(4.4) is the maximality of s together with √|u−t| ≤ √|u−s|+√|s−t|.

**Step 2 (s is close to t).** δ(s) ≤ T because t∈I; (A4) and (1.1) give L ≤ C_3n+2n√T. With (4.3), ℓ ≥ 0, κM/8 ≤ C_2n and (4.2)
 n(Ke^{(q−1)j}T/H)^{1/2} ≤ (C_2+C_3)n + 2n√T.
K ≥ 16H, so 2√T is at most half of (Ke^{(q−1)j}T/H)^{1/2}; hence T ≤ 4(C_2+C_3)²(H/K)e^{−(q−1)j} = (r/16)e^{−(q−1)j} = η_j/2. So s∈I, δ(s) = 0
and L ≤ C_3n.

**Step 3 (the part of P_{j+1} that is responsible for the size L).** Let m ≥ 0 be the least integer with L ≤ ℓ+2DMe^m. If m ≥ 1, then
2DMe^{m−1} < L−ℓ ≤ C_3n ≤ C_3Me^j, so e^{m−1−j} < C_3/(2D) < 1 and m ≤ j. Put Q = P_{j+1−m} (Q = P_{j+1} if m = 0). By (A1) its frequencies are in
(−W,W), W = w_{j+2−m} = we^{q(2−m)}. Let m ≥ 1. By (A4) and (4.1)
 (4.5) |P_{j+1}(u)−Q(u)| ≤ Σ_{0≤i<m, j−i∈𝓘} e^{λ_{j−i}+C_0z_{j−i}}(1+2δ(u))^{z_{j−i}} ≤ m e^{ℓ+DMe^{m−1}}(1+2δ(u))^n ≤ m e^{L−DMe^{m−1}}(1+2δ(u))^n.
Since δ(u) ≤ |u−s|, (1+2δ(u))^n ≤ e^{2n√|u−s|} ≤ exp((Mw|u−s|/H)^{1/2}) by (4.2) and K ≥ 4H. Moreover m e^{−DMe^{m−1}} ≤ m e^{−13m} ≤ 1/4
(e^{m−1} ≥ m). With (4.4):
 (4.6) |Q(s)| ≥ (3/4)e^L and |Q(u)| ≤ (5/4)exp(L+(Mw|u−s|/H)^{1/2}) for all u∈R.
For m = 0 the same holds without the factors 3/4 and 5/4.

**Step 4 (mean value inequality).** Let A_0 = κM/2 if m = 0, A_0 = (1/2)DMe^{m−1} if m ≥ 1, E = {u∈R : log|Q(u)| > L−A_0} and
 R = min{κM/(16e^{2q}w), κ²MH/(256C_5²w)} (m = 0), R = min{DMe^{m−1}/(24W), D²MHe^{2m−2}/(576C_5²w)} (m ≥ 1).
Let γ = ∫_{s+Ry∉E} g(y)dy. In (2.1) for Q use log|Q| ≤ L−A_0 off E and (4.6) on E; with ∫|y|^{1/2}g = C_5 and log(4/3)+log(5/4) < 0.52 this gives
 A_0γ ≤ WR + C_5(MwR/H)^{1/2} + 0.52·1_{m≥1}.
If m = 0, the first two terms are ≤ κM/16 each (W = e^{2q}w), so γ ≤ 1/4. If m ≥ 1, they are ≤ DMe^{m−1}/24 = A_0/12 each and
0.52 ≤ A_0/12 because A_0 ≥ D/2 ≥ 6.5; again γ ≤ 1/4. By Section 2.3, ∫_{|y|≤a_0, s+Ry∈E} g ≥ 3/4−1/8 > 1/2, and by the Cauchy–Schwarz inequality
|{|y| ≤ a_0 : s+Ry∈E}| ≥ 1/(4G_2²) = c_3. So
 (4.7) |E∩[s−a_0R,s+a_0R]| ≥ c_3R.
**Step 5 (E∩I ⊂ {v > ℓ−κM}).** If m = 0: v > L−κM/2 ≥ ℓ−κM/8−κM/2 on E by (4.3). If m ≥ 1 and u∈E∩I, then δ(u) = 0 and by (4.5)
|P_{j+1}(u)| ≥ e^{L−A_0} − m e^{L−2A_0} ≥ (1/2)e^{L−A_0}, as m e^{−A_0} ≤ m e^{−6.5m} ≤ 1/2; and L−A_0 > ℓ+2DMe^{m−1}−(1/2)DMe^{m−1} ≥ ℓ+1.5D > ℓ+1.
So v(u) > ℓ.

**Step 6 (sizes of R and T).** (a) a_0R ≤ η_j/2. For m = 0: R ≤ κ²M²H/(256C_5²Mw) ≤ C_2²He^{−(q−1)j}/(256K). For m ≥ 1: DMe^{m−1} < C_3n/2 (Step 3), so
R ≤ (DMe^{m−1})²H/(576C_5²Mw) ≤ C_3²He^{−(q−1)j}/(2304K). In both cases a_0R ≤ 5(C_2+C_3)²He^{−(q−1)j}/(256K) < (r/16)e^{−(q−1)j}. With Step 2,
[s−a_0R,s+a_0R] ⊂ [t−η_j,t+η_j] ⊂ [r′−η_j,1−r′+η_j] ⊂ I.
(b) T ≤ C_6R. By (4.3) and the choice of m, (MwT/H)^{1/2} ≤ 2DMe^m+κM/8 ≤ 3DMe^m, so T ≤ 9D²HMe^{2m}/w. For m = 0:
T/R ≤ max{144D²He^{2q}/κ, 2304C_5²D²/κ²}. For m ≥ 1 (W = we^{q(2−m)}): T/R ≤ max{216DHe^{m+1+q(2−m)}, 5184e²C_5²} ≤ max{216eDHe^{2q}, 5184e²C_5²},
because q ≥ 1. (This is the point where the growth e^i of the allowed levels is beaten by the ratio e^q of the scales.)

**Step 7 (covering).** Let Z′ be the set in the conclusion. For t∈Y let I_t = [t−(C_6+a_0)R, t+(C_6+a_0)R], R = R(t). By (b) I_t ⊃ [s−a_0R,s+a_0R], and by
(4.7), Step 5 and (a) |Z′∩I_t| ≥ c_3R = c_3|I_t|/(2(C_6+a_0)). The lengths |I_t| are bounded, so by Vitali's covering lemma there are countably many
disjoint I_{t_k} with Y ⊂ ∪5I_{t_k}. Hence |Y| ≤ 5Σ|I_{t_k}| ≤ (10(C_6+a_0)/c_3)Σ|Z′∩I_{t_k}| ≤ |Z′|/c. ∎

## 5. Lemma C (choice of the level) — proved (with C_4 = C_4(β), see Section 9)

Objects of Lemma A. For μ ∈ 𝓜 = [βn/2, βn) and λ_0 ≥ βn let j_* = j_*(μ) = max{j : λ_j > μ}. Since λ_J = 0 < μ, j_* < J and λ_{j_*} > μ ≥ λ_{j_*+1}; in
particular j_*∈𝓘. For j_* < b ≤ J put y_b = μ−λ_b ≥ 0, S_b = Σ_{i∈𝓘, j_*≤i<b} M_i. An index b∈𝓘 is *bad for μ* if b = j_*, or b > j_* and y_b ≤ C_4M_b.

**Lemma C.** *If λ_0 ≥ βn, there is μ∈𝓜 with*
(C1) *y_b ≥ σ_0S_b for all b with j_* < b ≤ J;* (C2) *at most N_0 indices are bad for μ;*
(C3) *for every bad b, (4.1) holds with j = b and every level ℓ ≥ μ−(D/2)M_b.*

*Proof.* We show that three exceptional sets F_1, F_2, F_3 ⊂ 𝓜 have measure ≤ βn/8 each; |𝓜| = βn/2 > 3βn/8. All sets are finite unions of intervals.

*F_1 = {μ : (C1) fails}.* For μ∈F_1 choose b(μ) > j_*(μ) with μ−λ_{b(μ)} < σ_0ℒ(μ), ℒ(μ) = Σ_{i∈𝓘, j_*(μ)≤i<b(μ)}M_i. If μ, μ′∈F_1 and
j_*(μ′) < b(μ), then μ′ ≥ λ_{j_*(μ′)+1} ≥ λ_{b(μ)} > μ−σ_0ℒ(μ). Hence
 (5.1) μ′ ≤ μ−σ_0ℒ(μ) implies j_*(μ′) ≥ b(μ).
Let ε > 0. Choose μ_1∈F_1 with μ_1 > sup F_1−ε, then μ_2 ∈ F_1∩(−∞, μ_1−σ_0ℒ(μ_1)] within ε of the supremum of this set, and so on, as long as
the set is not empty. By (5.1) the index intervals [j_*(μ_k), b(μ_k)) are disjoint and nonempty, so there are at most J steps, and
F_1 ⊂ ∪_k (μ_k−σ_0ℒ(μ_k), μ_k+ε]. So |F_1| ≤ σ_0Σ_kℒ(μ_k)+Jε ≤ σ_0C_2n+Jε, and ε → 0 gives |F_1| ≤ σ_0C_2n = βn/8.

*F_2 = {μ : more than N_0 bad indices}.* For b∈𝓘 let U_b = {μ∈𝓜 : b is bad for μ}. If b = j_*(μ), then μ∈[λ_{b+1},λ_b); otherwise
μ∈[λ_b, λ_b+C_4M_b]. So |U_b| ≤ λ_b−λ_{b+1}+C_4M_b ≤ (1+C_4)M_b, and ∫_𝓜 #{bad b}dμ ≤ (1+C_4)C_2n. Hence |F_2| ≤ (1+C_4)C_2n/N_0 = βn/8.

*F_3 = ∪{U_b : b∈𝓑}*, where 𝓑 = {b∈𝓘 : M_{b−k} > D′M_be^k for some 1 ≤ k ≤ b with b−k∈𝓘}. For b∈𝓑, M_b < (1/D′)Σ_{k≥1}e^{−k}M_{b−k} (M_i = 0 for i∉𝓘),
so Σ_{b∈𝓑}M_b ≤ (1/D′)(Σ_{k≥1}e^{−k})ΣM_a ≤ C_2n/D′ and |F_3| ≤ (1+C_4)C_2n/D′ = βn/8.

Let μ∈𝓜∖(F_1∪F_2∪F_3). (C1), (C2) hold. If b is bad for μ, then b∉𝓑, that is M_{b−k} ≤ D′M_be^k for all k ≥ 1 with b−k∈𝓘. Also λ_b ≤ μ+M_b (if b = j_*,
then λ_b ≤ λ_{b+1}+M_b ≤ μ+M_b; if b > j_*, then λ_b ≤ μ). For 0 ≤ i ≤ b, b−i∈𝓘, by (A3)
 λ_{b−i}+C_0z_{b−i} ≤ λ_b + Σ_{1≤k≤i, b−k∈𝓘}M_{b−k} + C_0M_{b−i} ≤ μ + M_b + D′M_b(e+…+e^i) + C_0D′M_be^i ≤ μ+(3+C_0)D′M_be^i = μ+(D/2)M_be^i,
because e+…+e^i ≤ 1.6e^i. If ℓ ≥ μ−(D/2)M_b, the right side is ≤ ℓ+(D/2)M_b+(D/2)M_be^i ≤ ℓ+DM_be^i. ∎

## 6. Proposition D and Theorem 1

**Proposition D.** *Let f be an n-term sum (n ≥ 1), |f| ≤ 1 on I∖G, |G| ≤ x(β). For every centre: λ_0 < βn and |P_0| ≤ e^{2βn} on [3r,1−3r].*

**6.1 Proof of λ_0 < βn.** Suppose λ_0 ≥ βn. Take μ from Lemma C, j_* = j_*(μ). For b = j_*,…,J we construct measurable sets Y_b ⊂ [r_b,1−r_b], r ≤ r_b ≤ 2r,
with
 (6.1) log|P_b| > ℓ_b on Y_b, ℓ_b := μ−κS_b (S_{j_*} = 0).
Note first that ℓ_b ≥ βn/2−κC_2n = βn/2−βn/64 > 0.
*Start.* Y_{j_*} = {t∈Ω : log|P_{j_*}(t)| > μ}, r_{j_*} = 2r. As λ_{j_*} > max(μ, λ_{j_*+1}), (A2) gives |Y_{j_*}| > ρ.
*Step b → b+1 (j_* ≤ b < J).*
 – b ∉ 𝓘: P_{b+1} = P_b, S_{b+1} = S_b; take Y_{b+1} = Y_b, r_{b+1} = r_b.
 – b∈𝓘 bad: ℓ_b ≥ μ−(D/2)M_b. (Trivial if b = j_*. If b > j_*, then κS_b ≤ (κ/σ_0)y_b ≤ C_4M_b/8 ≤ (D/2)M_b by (C1), badness and D ≥ C_4.) So (C3) gives (4.1)
 for j = b, ℓ = ℓ_b, and Lemma B with r′ = r_b gives Y_{b+1} ⊂ [r_b−η_b,1−r_b+η_b], log|P_{b+1}| > ℓ_b−κM_b = ℓ_{b+1} on Y_{b+1}, |Y_{b+1}| ≥ c|Y_b|; r_{b+1} = r_b−η_b.
 – b∈𝓘 not bad: then b > j_*, y_b > C_4M_b, y_b ≥ σ_0S_b. By (A4) on I, |P_{b+1}−P_b| ≤ e^{λ_b+C_0z_b}, and
 λ_b+C_0z_b ≤ μ−y_b+C_0M_b ≤ μ−(3/4)y_b (C_4 ≥ 4C_0), ℓ_b ≥ μ−(κ/σ_0)y_b = μ−y_b/8. So |P_{b+1}−P_b| ≤ e^{ℓ_b−y_b/2} on I. As y_b ≥ C_4 ≥ 2,
 on Y_b: log|P_{b+1}| > ℓ_b+log(1−e^{−y_b/2}) ≥ ℓ_b−2e^{−C_4/2} ≥ ℓ_b−κ ≥ ℓ_b−κM_b = ℓ_{b+1} (C_4 ≥ 2log(2/κ); log(1−u) ≥ −2u for 0 ≤ u ≤ 1/2).
 Take Y_{b+1} = Y_b, r_{b+1} = r_b.
Σ_bη_b ≤ (r/8)Σe^{−(q−1)b} ≤ r/4, so r_b ≥ r always. By (C2) the second case occurs at most N_0 times. For b = J: |f| > e^{ℓ_J} > 1 on Y_J ⊂ I, so Y_J ⊂ G and
|G| ≥ |Y_J| ≥ c^{N_0}|Y_{j_*}| > c^{N_0}ρ = x(β), a contradiction. ∎

**6.2 Proof of the bound in the interior.** Let P_0 ≢ 0, s∈[3r,1−3r], R = β/(4Ke^q), N = {t∈Ω : log|P_0(t)| > λ_0}, |N| ≤ ρ. The frequencies of P_0 are in (−w_1,w_1),
w_1R = βn/4. If s+Ry∈Ω∖N, then log|P_0(s+Ry)| ≤ βn. If s+Ry∈N, then log|P_0(s+Ry)| ≤ C_3n by (A4). If s+Ry∉Ω, then R|y| ≥ r and by (A4), (1.1)
log|P_0(s+Ry)| ≤ C_3n+2n(R|y|)^{1/2}. By (2.1)
 log|P_0(s)| ≤ βn/4 + βn + C_3n∫_{s+Ry∈N}g + n∫_{|y|≥r/R}(C_3+2(R|y|)^{1/2})g(y)dy.
Third term: ≤ C_3nG_2(ρ/R)^{1/2} ≤ βn/4 by the choice of ρ. Fourth: r/R = 4Ke^qr/β ≥ 2, so by Section 2.3 it is ≤ n(0.56C_3R/r + 2.24R/√r)
≤ n(C_3+3)R/r = βn(C_3+3)/(4Ke^qr) ≤ βn/4, since Kr = 64(C_2+C_3)²H ≥ C_3+3. So log|P_0(s)| ≤ (7/4)βn. ∎

**6.3 f is a sum of at most 3n pieces.** Let f be as in Proposition D (now without shift), w_0 = Kn. For k∈Z let P^{(k)} be the function P_0 for the centre 2kw_0, multiplied
back by e^{2ikw_0t}. By Lemma A and Proposition D (δ, r as before)
 (6.2) P^{(k)} = Σ_l c_la_{k,l}e^{iω_lt}, a_{k,l}∈[0,1], a_{k,l} = 1 if |ω_l−2kw_0| ≤ 2w_0; |P^{(k)}| ≤ e^{2βn} on [3r,1−3r]; |P^{(k)}(u)| ≤ e^{C_3n+2n√δ(u)} on R.
Let χ_k = 1_{[(2k−1)w_0,(2k+1)w_0)} and θ_k(ω) = ∫χ_k(ω−w_0y)dμ_n(y), μ_n from 2.1 (m = n). Then θ_k is continuous, Σ_kθ_k = 1, θ_k(ω) ≠ 0 implies |ω−2kw_0| ≤ 2w_0 (so at most
three k for each ω), and θ_k is the Fourier transform of σ_k(τ) = e^{2ikw_0τ}(sin(w_0τ)/(πτ))Ψ_n(w_0τ) ∈ L¹. Put f_k = Σ_lc_lθ_k(ω_l)e^{iω_lt}. Then f = Σ_kf_k, at most
3n of the f_k are ≢ 0, and f_k = P^{(k)}∗σ_k because a_{k,l}θ_k(ω_l) = θ_k(ω_l).
*L¹ norm.* By 2.1, ‖σ_k‖_1 = ∫|sin x/(πx)||Ψ_n(x)|dx ≤ (2/π)[1+log(v_0n)+∫_{v_0n}^∞x^{−1}e^{−(nx/45)^{1/2}}dx] ≤ (2/π)[1+log(5n)+(90/n)/(v_0n)] ≤ 20+log n.
*Tail.* Let |τ| ≥ r. Then w_0|τ| ≥ Knr ≥ v_0n, so |σ_k(τ)| ≤ (πr)^{−1}exp(−n(K|τ|/45)^{1/2}). For t∈I: |P^{(k)}(t−τ)| ≤ e^{C_3n+2n√|τ|}, and C_3 ≤ (1/4)(K|τ|/45)^{1/2} (as
Kr ≥ 720C_3²), 2√|τ| ≤ (1/4)(K|τ|/45)^{1/2} (as K ≥ 2880). So
 ∫_{|τ|≥r}|P^{(k)}(t−τ)σ_k(τ)|dτ ≤ (πr)^{−1}∫_R exp(−(n²K|τ|/180)^{1/2})dτ = (πr)^{−1}·720/(n²K) ≤ 1.
For t∈[4r,1−4r] and |τ| ≤ r we have t−τ∈[3r,1−3r]. Hence |f_k(t)| ≤ (20+log n)e^{2βn}+1 and
 (6.3) |f(t)| ≤ 3n((20+log n)e^{2βn}+1) ≤ e^{3βn} for t∈[4r,1−4r], n ≥ n_1(β).

**6.4 The ends of I; end of the proof of Theorem 1.** Let t_0∈[0,4r), a = (4r−t_0)/(1−8r) ∈ (0,8r] (r ≤ 1/16) and h(x) = f(t_0+(1−8r)x). h is a sum of n exponentials with purely
imaginary exponents, and x∈[a,a+1] corresponds to t∈[4r,1−4r]. By (H) and (6.3), 6√(8r) = β/2:
 |f(t_0)| = |h(0)| ≤ 30n²e^{6n√a}e^{3βn} ≤ 30n²e^{(7/2)βn} ≤ e^{4βn} for n ≥ n_2(β).
For t_0∈(1−4r,1] apply this to f(1−t). So sup_I|f| ≤ e^{4βn} for n ≥ n(β) = max(n_1,n_2).
Finally let P be any n-term sum, |G| ≤ x(β) (< 1/2). If s_0 = sup_{I∖G}|P| = 0, then P vanishes on a set of positive measure, P ≡ 0 and the claim is trivial.
Otherwise apply the result to f = P/s_0. **Theorem 1 is proved, even with e^{4βn} instead of e^{5βn}.** ∎

## 7. Theorem 2 and Corollary 3

**7.1 Proof of Theorem 2.** β_k = 2^{−k} (k ≥ 1). Put x_0 = 1, n_0 = 1 and recursively x_k = min{x(β_k), x_{k−1}/2}, n_k = max{n(β_k), n_{k−1}+1}. So x_k ↓ 0, x_1 ≤ 1/2,
n_k ↑ ∞ strictly. Define
 B(x) = 5+log(A/(1−x)) for x_1 < x < 1, B(x) = 5β_k for x_{k+1} < x ≤ x_k (k ≥ 1);
 ε_n = log(2A) for n < n_1, ε_n = 5β_k for n_k ≤ n < n_{k+1} (k ≥ 1).
B is positive, nondecreasing and B(x) → 0 as x → 0+; ε_n → 0. Let P be an n-term sum, x = |G| ∈ (0,1), S = sup_{I∖G}|P|.
 – x > x_1: (N) with J = I, E = I∖G gives sup_I|P| ≤ (A/(1−x))^{n−1}S ≤ e^{B(x)n}S.
 – x_{k+1} < x ≤ x_k and n ≥ n_k: x ≤ x(β_k), n ≥ n(β_k), so sup_I|P| ≤ e^{5β_kn}S = e^{B(x)n}S by Theorem 1.
 – x ≤ x_1 and n < n_1: by (N) sup_I|P| ≤ (2A)^{n−1}S ≤ e^{ε_nn}S.
 – x_{k+1} < x ≤ x_k and n_1 ≤ n < n_k: let i be such that n_i ≤ n < n_{i+1}; then i < k, x ≤ x_k ≤ x(β_i), n ≥ n(β_i), so sup_I|P| ≤ e^{5β_in}S = e^{ε_nn}S.
In all cases sup_I|P| ≤ e^{B(x)n+ε_nn}S. ∎

**7.2 Proof of Corollary 3.** Let 0 < x = |G| < 1/2, N = ‖P‖_{L^q(I∖G)}. If N = 0, then P = 0 a.e. on I∖G, a set of positive measure, so P ≡ 0. Let N > 0, λ = Nx^{−1/q} and
G′ = G ∪ {t∈I∖G : |P(t)| > λ}. By Chebyshev's inequality the added set has measure ≤ N^qλ^{−q} = x, so 0 < |G′| ≤ 2x < 1. Theorem 2 for G′ and the monotonicity of B:
 sup_I|P| ≤ e^{B(2x)n+ε_nn} sup_{I∖G′}|P| ≤ e^{B(2x)n+ε_nn}Nx^{−1/q}.
Hence ‖P‖^q_{L^q(I)} ≤ N^q + |G| sup_I|P|^q ≤ N^q(1+e^{q(B(2x)+ε_n)n}) ≤ 2e^{q(B(2x)+ε_n)n}N^q (the factor |G| = x cancels x^{−1}), which is the claim with
ε_{n,q} = ε_n + (log 2)/(qn). ∎ (The inequality (Ni) is not needed.)

## 8. The remark on the rate — proved, in a stronger form

**Claim.** *There is an absolute C such that for 0 < x ≤ 1/10*
 limsup_n (1/n) log sup{sup_I|P|/sup_{I∖G}|P| : P ≢ 0 an n-term sum, |G| ≤ x} ≤ C(log log(1/x))²/log(1/x) ≤ C′(log log(1/x)/log(1/x))^{1/2}.

*Proof.* C denotes absolute constants, 0 < β ≤ 1/2, 𝐥 = log(1/β). By the list in Section 1: κ = β/(64C_2), H ≤ Cβ^{−2}, e^q ≤ Cβ^{−1}, C_4 ≤ C𝐥, N_0 = D′ ≤ Cβ^{−1}𝐥,
D ≤ Cβ^{−1}𝐥; therefore C_6 ≤ Cβ^{−C} and log(1/c) ≤ C𝐥; r = β²/1152, K ≤ Cβ^{−4}, and ρ ≥ β^C/C. Hence
 (8.1) log(1/x(β)) = N_0 log(1/c)+log(1/ρ) ≤ C_9 β^{−1}𝐥².  (So Theorem 1 holds with x(β) ≥ exp(−C_9β^{−1}log²(1/β)).)
Let x_* be a small absolute constant. For 0 < x ≤ x_* put β = C_{10}(log log(1/x))²/log(1/x). If C_{10} is large and then x_* is small, then β ≤ 1/2, 𝐥 ≤ log log(1/x), so
C_9β^{−1}𝐥² ≤ (C_9/C_{10}) log(1/x) ≤ log(1/x), i.e. x ≤ x(β). By Theorem 1 the limsup is ≤ 5β. For x_* ≤ x ≤ 1/10 the limsup is ≤ log(2A) by (N), and the right side is bounded
below on this interval (log log 10 > 0.8). The second inequality of the claim holds because (log log(1/x))^{3}/log(1/x) is bounded. ∎

(The exponent 2 of log log comes from C_4 ≍ log(1/β). No attempt was made to improve the rate.)

## 9. The three lemmas as they were stated: what is true, what had to be changed

**9.1 Lemma A: true as written.** I proved it with the additional property M_j ≥ ne^{−j} (the floor). The point where care is needed is λ_0 ≤ C_1n: outside I the sums may grow like (1+2δ(u))^n, and the
absolute bound ∫(1+2|τ|)^n|ν_j(τ)|dτ can be as large as e^{cn log n} when M_jw_j ≪ n² (for example M_j = O(1), j = O(1)). The floor removes this, because M_jw_j ≥ Kn². *Without the floor* (choice (iii) with
m_j = z_j, so M_j ≥ max(z_j, λ_j−λ_{j+1}), M_j ≤ z_j+λ_j−λ_{j+1}) the bound is also true, by the following argument. Let Φ_J = C_0n; we define Φ_j such that
 (9.1) λ_j ≤ Φ_j and |P_j(u)| ≤ e^{Φ_j}(1+2δ(u))^n for all u∈R.
If j∈𝓘 and M_jKe^{qj} ≥ 4Hn, then M_jw_j ≥ 4Hn², (1+2|τ|)^n ≤ exp((M_jw_j|τ|/H)^{1/2}), and by 1+2δ(u−τ) ≤ (1+2δ(u))(1+2|τ|) we can take Φ_j = Φ_{j+1}+κM_j/8. If j∈𝓘 and M_j < 4Hne^{−qj}/K, then
λ_j ≤ λ_{j+1}+M_j ≤ Φ_{j+1}+M_j, and |P_j| ≤ |P_{j+1}|+|P_{j+1}−P_j| with the first part of (A4) (its proof uses only the levels) shows that Φ_j = Φ_{j+1}+(2+C_0)M_j is possible. If j ∉ 𝓘, Φ_j = Φ_{j+1}. Hence
λ_j ≤ Φ_j ≤ C_0n+(κ/8)Σ_{i≥j}M_i+(2+C_0)(4Hn/K)Σ_ie^{−qi} ≤ (C_0+1)n+(κ/8)(2n+λ_j) if K ≥ 8H(2+C_0), and λ_j ≤ C_1n follows as before.
What is not enough is the one-line argument "f is ≤ e^{Cn} and the kernels have L¹ norm ≤ e^{κM_j/8}": it ignores the growth of f outside I.

**9.2 Lemma B: true as written**, that is, with n ≤ DM_je^j instead of the floor (only M_j ≥ z_j, M_j ≤ C_2n, (A1), (A4) are used otherwise). Changes in Section 4: choose K ≥ 64(C_2+C_3)²HD/r. (4.2) becomes
Mw ≥ Kn²e^{(q−1)j}/D. Step 2: T ≤ 4(C_2+C_3)²(HD/K)e^{−(q−1)j} ≤ η_j/2. Step 3: 2DMe^{m−1} < C_3n ≤ C_3DMe^j, so e^{m−1−j} < C_3/2; put Q = P_{max(j+1−m,0)} and sum in (4.5) over 0 ≤ i ≤ min(m−1,j); the type of Q is
W = w_{max(j+2−m,1)} ≤ (C_3/2)^q we^{q(2−m)}. Steps 4, 5, 7 do not change. Step 6(a): the two bounds of R get the factor D; 6(b): 216eDHe^{2q} is replaced by 216eDHe^{2q}(C_3/2)^q.

**9.3 Lemma C: true as written for every fixed C_4 ≥ 1** (absolute or depending on β), with N_0 and D depending on C_4 and β. Without the floor one also needs n ≤ DM_be^b at the bad b: add the exceptional set
F_4 = ∪{U_b : M_b < ne^{−b}/D}, |F_4| ≤ (1+C_4)Σ_bne^{−b}/D ≤ 2(1+C_4)n/D ≤ βn/16 if D ≥ 32(1+C_4)/β; still |F_1|+…+|F_4| < βn/2.

**9.4 The use of Lemma C: here I need C_4 depending on β** (C_4 ≥ 2log(2/κ) is enough, so logarithmically). If C_4 is absolute, the sentence "at a good b the difference P_{b+1}−P_b is much smaller than the level, so the level set
hardly changes" is not justified by the stated inequalities: at a good b with M_b = 1 and y_b slightly larger than C_4 one only knows |P_{b+1}−P_b| ≤ e^{μ−y_b+C_0z_b}, a relative change of size about e^{−y_b}; there can be of the
order of C_4/σ_0 such indices with y_b ≤ 2C_4, and the losses of the level they allow add up to about e^{−2C_4}C_4/σ_0, which for small β is much larger than y_b; after that the comparison of P_{b+1}−P_b with the current level is
lost. (I do not claim that the level set really can be lost in this way, only that the pointwise estimate does not exclude it.)
Averaging over μ does not help (the average number of such b over μ∈𝓜 can be ≍ 1/β). With C_4 ≥ 2log(2/κ) each good step costs at most κ ≤ κM_b, and the total loss up to b is ≤ κS_b ≤ y_b/8. This is the only
correction of the plan; it changes N_0 from O(1/β) to O(β^{−1}log(1/β)).

**9.5 Conclusion (Proposition D):** correct. "f is a sum of at most 2n pieces of this kind" needs a small addition: the pieces that sum up to f are not the P_0's of different centres but P^{(k)}∗σ_k with a second family of
kernels, whose tails at distance r must beat e^{C_3n}. For this the kernels must depend on n (here Ψ_n, decay exp(−n(K|τ|/45)^{1/2})); a fixed kernel with decay exp(−|w_0τ|^{1/2}) is not sufficient.

**9.6 Order of the constants (summary).** A → C_0,…,C_3; β → σ_0 → κ → (H,q) → C_4 → (N_0,D′,D) → (C_6,c) → r → K → ρ → x(β) → n(β). Only n(β) refers to the size of n, and no constant depends on J, the frequencies or the centre.
Where the choices are used: K ≥ 4H in Lemma A(iv) and in (4.5)–(4.6); K ≥ 16H and K ≥ 64(C_2+C_3)²H/r in Steps 2 and 6 of Lemma B, in 6.2 and 6.3; q ≥ 1 in Step 6(b) and Lemma A(iv); κ ≤ σ_0/8 and κC_2 = β/64 in 6.1;
D ≥ C_3 in Step 3; D ≥ C_4 in 6.1; ρ in 6.2 only.

*Numerical sanity checks (not part of the proof):* ∫g = 1, ∫|y|^{1/2}g = 4/π, ∫_{|y|>5}g = 0.0814 < 1/8, G_2² = 0.2026; (2.1) for 200 random sums; Claim 2.1 for m = 1, 2, 3, 7, 50, 1000: no contradiction. Lemma C on 292 random sequences (z_j, λ_j, M_j): no contradiction, but this is a weak test. |F_1| reached 5.8% of 𝓜 (allowed 25%), while F_2 and F_3 were empty in every run (at most 21 bad indices, N_0 > 1000), so the bounds of |F_2|, |F_3| were not really exercised; they rest on the proof only. Lemmas A and B were not tested numerically.

