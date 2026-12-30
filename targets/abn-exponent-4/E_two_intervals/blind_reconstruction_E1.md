Curated by Paata Ivanisvili

# N131, file E1: blind reconstruction: Theorem 1 and Corollary 1 at level 1, Main Theorem at level 2

Started 2026-12-30 10:52 PST, skeleton 2026-12-30 11:08 PST. Only input on the topic: blind_inputs/n131_E1_blind_statements.md, md5 1a34f34d6854bb2e005c5b800df2a042. For part LEVEL 2 also blind_inputs/n131_E1_main_level2.md (statements only, opened 12:38 PST). No other file on the problem was opened.

## Status table (kept up to date)

| statement | verdict | where |
|---|---|---|
| Theorem 1, (1.1) and (1.2) | PROVED (level 1) | Part A, A0–A6 |
| Theorem 1, uniform form for measurable S (also for (1.2)) | PROVED (level 1) | A7 |
| Corollary 1 | PROVED (level 1) | A8 |
| Main Theorem (two intervals) | **PROVED (level 2)**: part LEVEL 2, C1–C6 (level 1 alone: only the cases of B2) | C6 |

Idea of the proof of Theorem 1 in one paragraph: a weight W with spectrum in (−tg,tg) makes the components of F orthogonal; W < 0 on S, and |W| = e^{−2πtψ}, where ψ solves an obstacle problem for |D| = (−Δ)^{1/2} (|D|ψ = s̄ on S, ≥ −g elsewhere). For intervals ψ is explicit and gives (1.2); general S are reduced to intervals by Riesz rearrangement of a discrete optimal stopping scheme; the mass balance ∫|D|ψ = 0 gives (1.1).

# Part A. Theorem 1 and Corollary 1: full proofs

**A0 (notation).** Lengths s = s_1 ≥ s_2 ≥ … ≥ s_N, s̄ = (s+s_2)/2, gaps ≥ g, T := s̄+g, Λ(c) := log cot(πc/4). p_r(x) = r/(π(r²+x²)), P_rf = p_r∗f (Cauchy semigroup). K_r := K+[−r,r]. For ψ bounded continuous and σ with ∫|σ|/(1+x²) < ∞ we write **|D|ψ = σ** if ψ−P_rψ = ∫_0^rP_qσ dq for all r > 0. Let Ψ(x+iy) := P_{|y|}ψ(x). Then ∂_yP_yψ = −P_yσ for y > 0, hence
 (A0.1) ΔΨ = −2σ(x)dx on ℝ (distributions), Ψ is harmonic off ℝ.
 (A0.2) *If G is a finite union of bounded open intervals with disjoint closures and σ ≥ c on G (c ∈ ℝ), then ψ(x) ≥ E_xψ(X_τ)+c·u_G(x) for x ∈ G.* Proof: Δ|Im z| = 2dx on ℝ, so v := Ψ+c|Im z|−E_zψ(X_τ)−c u_G(z) is superharmonic in D_G, bounded, and 0 on ℝ∖G; so v ≥ 0.
 (A0.3) |ψ(x)−ψ(x′)| ≤ C(‖ψ‖_∞+‖σ‖_∞)|x−x′|^{1/2} (|x−x′| ≤ 1): ‖ψ−P_rψ‖ ≤ r‖σ‖, |P_rψ(x)−P_rψ(x′)| ≤ C‖ψ‖|x−x′|/r, r = |x−x′|^{1/2}.
For u_ϱ(x) := ((ϱ²−x²)^+)^{1/2} = Martin function of (−ϱ,ϱ): |D|u_ϱ = 1 for |x| < ϱ and = 1−|x|/(x²−ϱ²)^{1/2} for |x| > ϱ (derivative of Im(z²−ϱ²)^{1/2}−Im z).

**Lemma A1 (interval).** Let a > 0, T > g > 0, b := a/sin(πg/(2T)), dν(ϱ) := (2T/π)a dϱ/(ϱ(ϱ²−a²)^{1/2}) on [a,b], ψ_a := ∫u_ϱ dν(ϱ). Then ψ_a ≥ 0 is continuous, even, decreasing in |x|, supported in [−b,b], |D|ψ_a ≥ T·1_{[−a,a]}−g, |D|ψ_a is bounded, and max ψ_a = ψ_a(0) = (2aT/π)Λ(g/T).
*Proof.* ν([a,b]) = (2T/π)arccos(a/b) = T−g. For |x| > a, ∫_a^{|x|}dϱ/(ϱ((ϱ²−a²)(x²−ϱ²))^{1/2}) = π/(2a|x|), so ∫_{ϱ<|x|}|x|(x²−ϱ²)^{−1/2}dν = T if a < |x| ≤ b and < T if |x| > b. Hence |D|ψ_a = T−g on (−a,a), = −g on a < |x| < b, and ∈ [−g,T−g] beyond. ψ_a(0) = ∫ϱ dν = (2aT/π)arcosh(b/a), and arcosh(1/sin β) = log cot(β/2), β = πg/(2T). ∎

**Lemma A2 (all sets).** Let E ⊂ ℝ be bounded and measurable, T > g > 0, h > 0, f := T1_E−g, ψ^{(0)} := 0, ψ^{(k+1)} := max(0,P_hψ^{(k)}+hf). Then ψ^{(k)} ↑ ψ^h, bounded with bounded support. Put σ := (ψ^h−P_hψ^h)/h, ψ_0 := h^{−1}∫_0^hP_rψ^h dr. Then
 (i) |D|ψ_0 = σ, −g ≤ σ ≤ T−g, σ = T−g a.e. on E, σ = O(x^{−2}), ∫σ = 0, 0 ≤ ψ_0 = O(x^{−2});
 (ii) |{ψ^h > 0}| ≤ |E|T/g; (iii) ψ_0 ≤ C_*h where ψ^h = 0, C_* = C·T;
 (iv) sup ψ_0 ≤ (T|E|/π)Λ(g/T)+o(1) as h → 0, uniformly for |E| ≤ e_0 and (g,T) in compact subsets of {T > g > 0}.
*Proof.* The map is monotone, so ψ^{(k)} increases. *Comparison:* let J = [−a,a], ϑ > 0, and let ψ′ be the function of Lemma A1 for [−a−ϑ,a+ϑ], T′ = (1+ϑ)T and the same g. As ∫_{|x|>ϑ}p_q ≤ 2q/(πϑ), P_q(|D|ψ′) ≥ T1_J−g for q ≤ h ≤ h_0(ϑ). So ψ′−P_hψ′ = ∫_0^hP_q|D|ψ′dq ≥ h(T1_J−g), and by induction ψ^{(k)} ≤ ψ′ if E ⊂ J. This gives boundedness and bounded support for bounded E.
 (i) d/dr P_rψ^h = −|D|P_rψ^h gives |D|ψ_0 = σ. Where ψ^h > 0: ψ^h = P_hψ^h+hf, σ = f. Where ψ^h = 0: P_hψ^h+hf ≤ 0, so f ≤ σ = −P_hψ^h/h ≤ 0; on E this is impossible (f > 0). ∫σ = 0 because ∫P_hψ^h = ∫ψ^h.
 (ii) 0 = ∫σ ≤ (T−g)|E|−g|{ψ^h > 0}∖E|.
 (iii) By iteration ψ^h = hΣ_{j<k}P_{jh}σ+P_{kh}ψ^h. With A_h := h^{−1}∫_0^hP_r dr: ψ^h−ψ_0 = (1−A_h)ψ^h = Σ_{j<k}(hP_{jh}σ−∫_{jh}^{(j+1)h}P_rσ dr)+(1−A_h)P_{kh}ψ^h. The last term tends to 0 uniformly as k → ∞ (ψ^h ∈ L¹). The terms j ≥ 1 are (h/2)(P_{jh}−P_{(j+1)h})σ+O(h³ sup_{r≥jh}‖∂_r²p_r‖_1‖σ‖_∞) and ‖∂_r²p_r‖_1 ≤ C/r²; the first parts telescope, the errors are ≤ Ch/j². The term j = 0 is ≤ 2h‖σ‖_∞. So ‖ψ^h−ψ_0‖_∞ ≤ Ch‖σ‖_∞.
 (iv) *Rearrangement.* Let J be the centred interval with |J| = |E|, ψ_J^{(k)} the scheme for J; B^* denotes the centred interval of length |B|. **Claim:** ∫_Bψ^{(k)} ≤ ∫_{B^*}ψ_J^{(k)} for all measurable B, |B| < ∞. Induction: let B′ := B∩{P_hψ^{(k)}+hf > 0}. Then ∫_Bψ^{(k+1)} = ∫ψ^{(k)}·(p_h∗1_{B′})+hT|E∩B′|−hg|B′|. By Riesz' rearrangement inequality and the layer cake formula for the symmetric decreasing function p_h∗1_{B′^*}, together with the induction hypothesis, the first term is ≤ ∫ψ_J^{(k)}(p_h∗1_{B′^*}). Also |E∩B′| ≤ min(|E|,|B′|) = |J∩B′^*|. So ∫_Bψ^{(k+1)} ≤ ∫_{B′^*}(P_hψ_J^{(k)}+hf_J) ≤ ∫_{B′^*}ψ_J^{(k+1)} ≤ ∫_{B^*}ψ_J^{(k+1)}. Hence ess sup ψ^h ≤ ess sup ψ_J^h ≤ ψ′(0) by the comparison above; ψ_0 is an average of P_rψ^h; let ϑ → 0. ∎
[With T = g+1, g → 0+ … the same argument gives (F1).]

**Setting for A3–A6.** K: a union of at most m_0 disjoint closed intervals whose lengths and gaps are ≥ κ; 0 < ρ ≤ κ/64, ρ ≤ 1/8; ε_1 > 0 small (3ε_1 < g); g_0 := g−2ε_1, g_1 := g−3ε_1, T_1 := s̄+g_1; ψ_0, σ_0 from Lemma A2 for E := K_{4ρ}, T_1, g_1, h; so σ_0 = s̄ on K_{4ρ}, σ_0 ≥ −g_1. χ: smooth, 0 ≤ χ ≤ 1, χ = 1 on K_{2ρ}, χ = 0 off K_{3ρ}, |χ″| ≤ C/ρ²; so ||D|χ| ≤ C/ρ. η := ε_1ρ/(2C). **ψ := ψ_0+ηχ**, n := g_0+|D|ψ ∈ [ε_1/2, n_+], n_+ := s̄+g+1. *All constants C below depend only on N, s, s_2, g, m_0, κ, |K|, ρ, ε_1, h (through sup ψ_0), not on t, on F, or on the position of the intervals of K.*

**Lemma A3 (weight).** For t ≥ 1 there is an entire function Φ with |Φ(z)| ≤ Ce^{πtg_0|Im z|} and C^{−1}e^{−2πtψ} ≤ |Φ|² ≤ Ce^{−2πtψ} on ℝ. For t ≥ t_0 there is a real function q, |q| ≤ 1, with spectrum in [−ε_1t,ε_1t], q ≤ −½ on K_ρ, q ≥ ½ off K_{2ρ}. **W := q|Φ|²** is bounded, has spectrum in [−t(g−ε_1),t(g−ε_1)], and ∫W F_jF̄_k = 0 for j ≠ k, F_j ∈ PW_{tΣ_j}.
*Proof.* dμ := tn(y)dy. Let I_k (k ∈ ℤ) be consecutive intervals with μ(I_k) = 1; ℓ_− := 1/(tn_+) ≤ |I_k| ≤ ℓ_+ := 2/(tε_1). y_k := ∫_{I_k}y dμ, ζ_k := y_k−iℓ_+, L(z) := Σ_k[log|z−ζ_k|−∫_{I_k}log|z−y|dμ(y)]. For w := z−y_k, |w| ≥ 4ℓ_+, the k-th term is ℓ_+Im w/|w|²+O(ℓ_+²/|w|²) (the first moment of μ|_{I_k} about y_k vanishes); for the ≤ Cℓ_+/ℓ_− other k it is ≤ log(5ℓ_+)−log ℓ_−+2, and for real z it is ≥ −log 5. Summation (at most two of the y_k in an interval of length ℓ_−): the series converges, L ≤ C on ℂ, |L| ≤ C on ℝ. ΔL = 2πΣδ_{ζ_k}−2πμ. Let Φ_1 be entire with simple zeros exactly at the ζ_k. By (A0.1), log|Φ_1|−(πtg_0|Im z|−πtΨ+L) is harmonic in ℂ (Laplacians: 2πtg_0dx+2πt|D|ψdx−2πtn dx = 0), so it is Re H, H entire; Φ := Φ_1e^{−H} satisfies log|Φ| = πtg_0|Im z|−πtΨ+L. Since Ψ ≥ 0 and Ψ = ψ on ℝ, the bounds follow. With Φ^*(z) := conj(Φ(z̄)), |Φ|² = ΦΦ^* on ℝ is the restriction of an entire function of type 2πtg_0 which is bounded on ℝ, so its spectrum lies in [−tg_0,tg_0].
 *q:* let k ≥ 0 be a constant multiple of (sin(πx/4)/(πx/4))⁴ with ∫k = 1 (spectrum in [−1,1], k ≤ C/(1+x⁴)), k_t(x) := ε_1tk(ε_1tx), q := 1−2·1_{K_{3ρ/2}}∗k_t. As ∫_{|x|>ρ/2}k_t ≤ C(ε_1tρ)^{−3}, q has the stated properties for t ≥ t_0.
 *Orthogonality:* G := F_jF̄_k ∈ L¹∩L², its (continuous) Fourier transform is supported in tΣ_j−tΣ_k ⊂ {|ξ| ≥ tg}. W_δ := W·(sin(πδx)/(πδx))² ∈ L² has spectrum in [−t(g−ε_1)−δ, t(g−ε_1)+δ], so ∫W_δG = 0 for small δ; let δ → 0. ∎

Put Ω_± := {±q > 0}; Ω_− ⊂ K_{2ρ}, Ω_+∩K_ρ = ∅. For F = ΣF_j ∈ PW_{tΣ} let X_j² := ∫_{Ω_+}W|F_j|², X² := ΣX_j². So ∫_{ℝ∖K_{2ρ}}|Φ|²|F_j|² ≤ 2X_j².

**Lemma A4 (pointwise bounds).** With G_r := interior of K_r and a constant C independent of t, F, x:
 (A4.1) for x ∈ K_{2ρ}: |F_j(x)|² ≤ CX_j²·exp 2πt·avg_{r∈[3ρ,4ρ]}(E_x^{G_r}ψ_0(X_τ)+s_ju_{G_r}(x));
 (A4.2) for x ∉ K_{2ρ}: |F_j(x)|² ≤ CX_j²·exp 2πt(ψ(x)+δ_ρ), δ_ρ := C_0(ρ/κ)^{1/2}, C_0 = C_0(s,g,|K|).
*Proof.* Let G be a finite union of bounded open intervals with disjoint closures, x ∈ G ⊃ K_{2ρ}. v := log|F_je(−c_jz)|², c_j the centre of tΣ_j, is subharmonic and ≤ C(F)+2πts_j|Im z|. (F3) with φ = max(v,−k), k → ∞, gives v(x) ≤ E_x^Gv(X_τ)+2πts_ju_G(x). Average this over a parameter r of G and let P_x be the averaged exit distribution. Jensen: E_{P_x}v = E_{P_x}log(|Φ|²|F_j|²)−E_{P_x}log|Φ|² ≤ log(‖dP_x/dy‖_∞·2X_j²)+C+2πtE_{P_x}ψ by Lemma A3.
 *The density.* For a component J′ of ℝ∖G monotonicity in the domain gives ω_x^G ≤ ω_x^{ℝ∖J′} on J′; for J′ = [0,ℓ′], x = −d the latter has the density π^{−1}(d(d+ℓ′))^{1/2}/((y+d)(y(ℓ′−y))^{1/2}), for a half-line π^{−1}(d/y)^{1/2}/(y+d). So the density is ≤ C·dist(y,∂J′)^{−1/2}, C depending on a lower bound for d, ℓ′. If the end points of J′ move with speed ±1 when r changes, the average over r is bounded.
 *Choice of G.* x ∈ K_{2ρ}: G = G_r, r ∈ [3ρ,4ρ]; ψ = ψ_0 off K_{3ρ}: (A4.1). x ∈ K_{5ρ}∖K_{2ρ}: G = G_r, r ∈ [6ρ,7ρ]. x ∉ K_{5ρ}: G = G_r∪(x−r′,x+r′), r ∈ [3ρ,4ρ], r′ ∈ [ρ²,2ρ²] (average over both). In the last two cases (A0.2) with c = −g_0 (|D|ψ = n−g_0 ≥ −g_0) gives E_x^Gψ+s_ju_G(x) ≤ ψ(x)+(g_0+s_j)u_G(x). In the second case x is within 5ρ of an end point e of a component of G_r, and the adjacent component J′ of ℝ∖G_r has length ≥ κ/2; so u_G(x) ≤ m(G)·ω(x,∂B(e,κ/2);B(e,κ/2)∖J′) ≤ C m(G)(ρ/κ)^{1/2}. In the third case, by (F2), u_G(x) ≤ 2ρ²+m(G)P_x(|X−x| ≥ ρ/2) ≤ 2ρ²+Cρ, X the exit point of (x−r′,x+r′). And m(G) ≤ |G|/2. ∎

**Lemma A5 (absorption).** For t ≥ t_0: X² ≤ 2∫_{Ω_+}W|F|².
*Proof.* By Lemma A3 ∫W|F|² = Σ_j∫W|F_j|², so
 ∫_{Ω_+}W|F|² = X²+∫_{Ω_−}|W|(|F|²−Σ_j|F_j|²) ≥ X²−∫_{Ω_−}|W|(2|F_1||F−F_1|+Σ_{j≥2}|F_j|²),
because |F|² ≥ |F_1|²−2|F_1||F−F_1|. On Ω_− ⊂ K_{2ρ}: ψ = ψ_0+η, and by (A0.2) with c = s̄ on G_r ⊂ K_{4ρ}, E_x^{G_r}ψ_0 ≤ ψ_0(x)−s̄u_{G_r}(x). With (A4.1), for (i,j) ≠ (1,1): |W||F_i||F_j| ≤ CX_iX_j·exp 2πt(−ψ_0−η+ψ_0+avg_r((s_i+s_j)/2−s̄)u_{G_r}(x)) ≤ CX_iX_je^{−2πtη}, since s_i+s_j ≤ s+s_2 = 2s̄. So the last integral is ≤ C e^{−2πtη}X² ≤ X²/2 for t ≥ t_0. ∎

**A6 (general consequences).** Write M_0 := max ψ_0.
 (A6.1) for all x ∈ ℝ, j: |F_j(x)|² ≤ CX²·exp 2πt(M_0+½(s−s_2)m(K_{4ρ})+η+δ_ρ).
Indeed for x ∈ K_{2ρ} the exponent in (A4.1) is ≤ ψ_0(x)+avg(s_j−s̄)u_{G_r}(x), and s_j−s̄ ≤ (s−s_2)/2.
 (A6.2) *Better bounds with the support of ψ.* Let 0 < ε′ < ½min_{K_{3ρ}}ψ_0 (this minimum is ≥ s̄ρ by (A0.2), for every h) and 4C_*h ≤ ε′. By (A0.3) there is d′ > 0 (independent of K, t) such that ψ_0 varies by ≤ ε′/2 on intervals of length d′. Let 𝒢 be the union of the closed cells of the grid d′ℤ which meet {ψ_0 ≥ ε′}. Then ψ_0 ≥ ε′/2 > C_*h on 𝒢, so by Lemma A2 𝒢 ⊂ {ψ^h > 0} up to a null set, |𝒢| ≤ |K_{4ρ}|T_1/g_1; K_{3ρ} ⊂ 𝒢 and ψ = ψ_0 < ε′ off 𝒢; the number of cells is ≤ C. *Claim:* for ρ′ ≤ d′/100 and all x ∈ ℝ, j ≥ 2,
 |F_j(x)|² ≤ CX²·exp 2πt(s_2u_{𝒢′}(x)+ε′+δ′), 𝒢′ := int 𝒢_{4ρ′}, δ′ = δ′(ρ′) → 0 as ρ′ → 0.
 The proof is that of Lemma A4 with G = int 𝒢_r, r ∈ [ρ′,2ρ′], if x ∈ 𝒢_{ρ′/2}, and G = int 𝒢_r∪(x−r′,x+r′), r ∈ [ρ′/8,ρ′/4], r′ ∈ [ρ′²,2ρ′²], otherwise; E_x^Gψ ≤ ε′, and u_G(x) ≤ u_{𝒢′}(x) in the first case, u_G(x) ≤ δ′/s in the second.

**Proof of (1.2) and (1.1) for a finite union S.** Take K = S, κ := the smallest length or gap of S, D := ∫_{ℝ∖S}|F|². As Ω_+∩S = ∅, Lemma A5 gives X² ≤ CD.
 *(1.2):* by (A6.1) sup_S|F|² ≤ NΣ_jsup|F_j|² ≤ CD exp 2πt(M_0+½(s−s_2)m(S_{4ρ})+η+δ_ρ), so A(S,Σ) ≤ M_0+½(s−s_2)m(S_{4ρ})+η+δ_ρ. Let h → 0, then ε_1 → 0, ρ → 0: by Lemma A2(iv) M_0 → at most (T|S|/π)Λ(g/T), by (F4) m(S_{4ρ}) → m(S). This is (1.2).
 *(1.1):* for x ∈ S and G_r = int S_r, r ∈ [2ρ,3ρ] (so G_r ⊂ 𝒢′), as in Lemma A4 log|F_1(x)|² ≤ E_{P_x}log|F_1|²+2πts·avg u_{G_r}(x), where P_x has a bounded density on ℝ∖S_{2ρ}. Off S: |F_1|² ≤ N(|F|²+Σ_{j≥2}|F_j|²) ≤ C·b·(|F|²+X²), b(y) := exp 2πt(s_2u_{𝒢′}(y)+ε′+δ′) by (A6.2). So E_{P_x}log|F_1|² ≤ log C(D+X²)+E_{P_x}log b, and by (F2) E_x^{G_r}u_{𝒢′}(X_τ) = u_{𝒢′}(x)−u_{G_r}(x). Hence on S
 |F_1|² ≤ CD exp 2πt(s_2u_{𝒢′}+avg(s−s_2)u_{G_r}+ε′+δ′) ≤ CD exp 2πt(½s_2|𝒢′|+(s−s_2)m(S_{3ρ})+ε′+δ′),
 and for j ≥ 2 (A6.2) gives |F_j|² ≤ CD exp 2πt(½s_2|𝒢′|+ε′+δ′). Now |𝒢′| ≤ |𝒢|+C(d′)ρ′ and |𝒢| ≤ |S_{4ρ}|(s̄+g_1)/g_1. Let t → ∞, then ρ′, ε′ (with h), ε_1, ρ → 0: A(S,Σ) ≤ ½s_2|S|(1+s̄/g)+(s−s_2)m(S). The second inequality in (1.1) is m(S) ≤ |S|/2. No exponent depends on N. ∎

**A7 (uniform forms, every measurable S).** *Claim:* for N, Γ, ε there is C such that for all Σ with N components and gaps ≥ g ≥ Γs and all measurable S, |S| < ∞: C(S,Σ) ≤ C exp((1+ε)2π|S|B), where B is either of
 B_1 := ½(s+s_2s̄/g), B_2 := (1/π)(s̄+g)Λ(g/(s̄+g))+¼(s−s_2).
*Normalisation.* C(λS,Σ) = C(S,λΣ), so let |S| = 1 and write tΣ for the spectrum, with s = 1. If g > 1/ε replace g by 1/ε (gaps are still ≥ g; B_1, B_2 change by ≤ Cε). So g ∈ [Γ,1/ε], s_2 ∈ (0,1], and all exponents that occur in A6 (for |K| ≤ 3) are ≤ B_max = B_max(Γ,ε). For t ≤ t_0(N,Γ,ε) use (N): C(S,tΣ) ≤ Ce^{C_0Nt_0}. Let t be large.
 *Coarse graining.* Let η_0, κ ∈ (0,¼). Cells Q = [iκ,(i+1)κ]. K := the union of the cells with |Q∩S| ≥ (1−η_0)κ, and of one arbitrary cell. So |K| ≤ (1−η_0)^{−1}+κ, at most m_0 = 2/κ+1 components, lengths and gaps ≥ κ. All constants of A3–A6 for this K depend only on N, Γ, ε, κ, ρ, ε_1, h.
 *Remez inequality on the other cells.* Let Q ⊄ K, so |Q∖S| ≥ η_0κ. F_j(x) = e(tc_jx)G_j(x), G_j entire; by (A6.1) and the Poisson formula for functions of exponential type, |G_j(z)|² ≤ CX²e^{2πt(B_max+1)} for |Im z| ≤ 1. Let P_j be the Taylor polynomial of G_j of degree d := ⌈δt⌉ at the centre of Q. On Q, with R = κ^{1/2}: |G_j−P_j|² ≤ C(κ/(2R))^{2d}X²e^{2πt(B_max+1)} ≤ Cκ^{d}X²e^{2πt(B_max+1)} =: 𝓔. P := Σ_jP_je(tc_jx) is a limit of exponential polynomials with N(d+1) real frequencies. The Turán–Nazarov lemma (F. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66: sup_I|p| ≤ (A|I|/|E|)^{n−1}sup_E|p| for p = Σ_{k≤n}c_ke^{iλ_kx}, λ_k real, A absolute), used on E = {x ∈ Q∖S: |P|² ≤ 2·mean of |P|² over Q∖S}, gives sup_Q|P|² ≤ A_1^{2N(d+1)}·2(η_0κ)^{−1}∫_{Q∖S}|P|², A_1 := 2A/η_0. Hence
 (A7.1) sup_Q|F|² ≤ C_κA_1^{2N(d+1)}(∫_{Q∖S}|F|²+𝓔).
 Choose η_0 = ε, then δ with A_1^{2N(δt+2)} ≤ C e^{εt}, then κ so small that κ^{δ}e^{ε+2π(B_max+1)} ≤ e^{−1}. Then
 (A7.2) sup_Q|F|² ≤ C e^{εt}∫_{Q∖S}|F|²+C e^{−t}X² for all cells Q ⊄ K.
 *Conclusion.* D := ∫_{ℝ∖S}|F|². Since Ω_+∩K = ∅, |W| ≤ C, |S| = 1: X² ≤ 2∫_{Ω_+}W|F|² ≤ C D+CΣ_{Q⊄K}|S∩Q|sup_Q|F|² ≤ C e^{εt}D+C e^{−t}X²; so X² ≤ C e^{εt}D for t ≥ t_0.
 – B_2: by (A6.1) sup_ℝ|F|² ≤ C e^{εt}D exp 2πt(M_0+½(s−s_2)½|K_{4ρ}|+η+δ_ρ), and ∫_S|F|² ≤ sup|F|². With ρ, ε_1, h small depending on κ, ε, Γ, N (Lemma A2(iv) is uniform), the exponent is ≤ 2πt(B_2+Cε).
 – B_1: for x ∈ S∖K use (A7.2). For x ∈ K repeat the proof of (1.1) with K in place of S; the only change is E_{P_x}|F|² ≤ C∫_{ℝ∖K_{2ρ}}|F|² ≤ C(D+sup_{S∖K}|F|²) ≤ C e^{εt}D (by (A7.2)). The exponent is ≤ 2πt(½s_2|𝒢′|+(s−s_2)½|K_{3ρ}|+Cε) ≤ 2πt(B_1+Cε).
 In both cases ∫|F|² ≤ C e^{2πt(B+Cε)}D. As B ≥ s/4 = ¼, Cε is absorbed in the factor 1+ε. ∎

**A8 (Corollary 1).** Let every gap be ≥ s̄. Take g := s̄ ≥ s/2, so Γ = ½ and s+s_2s̄/g = s+s_2 ≤ |Σ|: by A7 (B_1, with ε/π in place of ε) C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S. More generally let every gap be ≥ g := s_2s̄/(|Σ|−s). Then s+s_2s̄/g = |Σ|, and |Σ|−s ≤ (N−1)s_2 gives g ≥ s̄/(N−1) ≥ s/(2(N−1)), so Γ = 1/(2(N−1)) is admissible. For N equal intervals g = s/(N−1). Finally, for equal intervals B_2 = (1/π)(s+g)Λ(c), c = g/(s+g), and s = (s+g)(1−c); so B_2 ≤ N s/2 = |Σ|/2 is exactly Λ(c) ≤ (πN/2)(1−c). This condition implies Λ(c) ≤ πN/2, hence c ≥ c_N > 0 and g ≥ Γ_Ns, and A7 with B_2 applies. ∎

**Remarks.** (1) (Heuristic, not used.) For S = interval, s = s_2 and N → ∞ equally spaced components the lattice example F = f·(Dirichlet kernel) suggests that (1.2) is sharp among bounds that use only the lengths and the gaps. (2) Lemma A2(iv) contains (F1): m(S) ≤ |S|/2.

# Part B. Main Theorem: what is proved, and the missing step

Normalisation: s_1 = 1 ≥ s_2 = r > 0, gap g, L := 1+r+g (length of the hull of Σ), ĝap := the gap interval, n_1, n_2 the heights of Σ on Σ_1, Σ_2. F ∈ PW_{tΣ}, D := ∫_{ℝ∖S}|F|², f := F1_S. All inequalities between exponents are meant up to o(1), uniformly in F. Y_1, Y_2 := exponents (1/(2πt))log of sup_{tΣ_1}|f^|²/D and of ∫_{tΣ_2}|f^|²/D (positive parts). As ‖F‖² ≤ D+‖f^‖², A(S,Σ) ≤ max(Y_1,Y_2). The claim is max(Y_1,Y_2) ≤ (1+r)|S|/2.

**B1 (four tools, all PROVED, for every finite union S).**
 (H) A_x(S,Σ) ≤ L u_S(x). (Σ lies in an interval of length L.)
 (X) *For every bounded interval I: A(S,Σ) ≤ |I|m(Σ)+Lλ_I and Y_2 ≤ |I|n_2+Lλ_I, λ_I := sup_{S∖I}u_S.* By (H) ∫_{ℝ∖I}|F|² ≤ e^{2πtLλ_I}D. f_I := F1_I satisfies ∫_{ℝ∖tΣ}|f_I^|² ≤ ∫_{ℝ∖I}|F|², so by the one-interval theorem with the roles of space and frequency exchanged |f_I^(tξ)|² ≤ e^{2πt|I|u_Σ(ξ)}∫_{ℝ∖I}|F|².
 (**) *Y_1 ≤ max_{ξ∈Σ_1}[|S|u_{Σ_1}(ξ)+Y_2ω(ξ)], ω(ξ) := P_ξ(the exit point of Σ_1 lies in ĝap∪Σ_2).* f ∈ L²(S) and ∫_{ℝ∖tΣ}|f^|² ≤ D. For ξ_0 ∈ tΣ_1 the weight ϱ := 0 on tΣ_1, e^{−2πtY_2} on t(ĝap∪Σ_2), 1 elsewhere is monotone on both sides of ξ_0, and ∫|f^|²ϱ ≤ 2D. By exact transplantation (Theorem 4 of round 3) the constant for S is at most the one for an interval J, |J| = |S|, and for J the argument of Lemma A4 (F3 on slightly larger intervals, Jensen) gives the exponent |J|u_{Σ_1}(ξ)+Y_2ω(ξ).
 With ξ = ½tanh σ: 2u_{Σ_1} = sech σ, ω = (2/π)arctan(e^σT_0), T_0 := ((g+r)/(1+g+r))^{1/2}. So for |S| = 2: **Y_1 ≤ 1+r as soon as Y_2 ≤ Y_crit(r,g) := min_{σ≥0}(1+r−sech σ)/((2/π)arctan(e^σT_0)).**
 (S) *Two-slit lemma.* θ := ũ_S+iu_S maps the upper half plane conformally onto itself minus vertical slits of heights max_{S_k}u_S, θ(z) = z+O(1). For a hull 𝒦 let Len(𝒦) := lim_{y→∞}πy·P_{iy}(planar Brownian motion leaves ℍ∖𝒦 through 𝒦). Then |S| = Len(all slits), Len is monotone in 𝒦. For x_0, x_1 ∈ S the abscissae of θ(x_0), θ(x_1) differ by ∫_{[x_0,x_1]∖S}k_S ≥ |[x_0,x_1]∖S| (k_S = ∂ũ_S ≥ 1 off S). Hence |S| ≥ Len₂(u_S(x_0),u_S(x_1);p), p ≥ |[x_0,x_1]∖S|, where Len₂(h,h′;p) belongs to two slits of heights h, h′ at distance p; it is the total length of the two-component set with these data, and it increases with h, h′, p (in p: ζ ↦ P_ζ(hit a slit before ℝ) decreases with the horizontal distance, by reflection). *So the geometry of an arbitrary S is controlled by two-component sets.*

**B2 (partial results on the Main Theorem, for every finite union S).**
 (a) PROVED for g ≥ (s_1+s_2)/2 (Corollary 1), and for S or Σ an interval.
 (b) PROVED for g ≥ 0.3·max(s_1,s_2). From Theorem 1: Y_2 ≤ min(½r|S|(1+(1+r)/(2g)), (1/π)T|S|Λ(g/T)), T = (1+r)/2+g [(A6.2), (A6.1); far away |F_2|² ≤ e^{o(t)}D because ψ → 0]. With (**) or (1.2) alone the claim follows if min(…) ≤ Y_crit(r,g) or (2/π)TΛ(g/T)+½(1−r) ≤ 1+r. This was certified with ball arithmetic for 0.004 ≤ r ≤ 1, 0.3 ≤ g ≤ (1+r)/2 (cert.py). For r < 0.004: Y_2 ≤ 2.674r, ω ≤ 0.3344+σ/π, and 1−sech σ ≥ 0.352min(σ,1)² give the claim. [Numerically the condition holds down to g = 0.292, for r = 1 down to 0.076.]
 (c) PROVED if m(S) ≤ (|S|/2)|Σ|/L, by (H); PROVED if (1−r)(1−2m(S)/|S|) ≥ r((1+r)/(2g)−1), by (1.1).

**B3 (THE MISSING STEP).** Let |S| = 2, 0 < g < 0.3 (for r near 1 only g < 0.076 is left). By B2(c) only sets S with m(S) > m_*(r,g) := max((1+r)/(1+r+g), (1+r−r(1+(1+r)/(2g)))/(1−r)) are left; they are close to an interval. By (**) it is enough to prove
 **(M) Y_2 ≤ min(Y_crit(r,g), 1+r) for every finite union S with |S| = 2, m(S) > m_*(r,g);**
 in words: an upper bound for the exponent of the component F_2 of F with spectrum in the SHORT interval. For S = interval, Y_2 = 2n_2, and Y_crit/(2n_2) is a factor between 1.1 (g ~ 10^{−6}) and about 3.
 *What works.* For λ > 0 let I_λ be the convex hull of {u_S > λ}. By (S), |I_λ| ≤ 2+2p(λ), p(λ) := sup{p: Len₂(m_*,λ;p) ≤ 2}, so by (X) Y_2 ≤ (2+2p(λ))n_2+Lλ. *Numerically* (slit.py, not certified) the minimum over λ is < Y_crit for all r ≥ 0.45 and all g between 10^{−5} and the range of (1.2), and for smaller r in a zone g ≤ c(r), roughly r ≥ C g^{3/2} (for instance r = 0.1: g ≤ 0.07; r = 0.01: g ≤ 0.014).
 *What does not work.* (i) **Small r with C r^{2/3} < g < 0.3.** Here S may contain small pieces, far from its main part, whose height λ satisfies Y_crit−2n_2 < Lλ < L(1−m_*). For them (X) is too crude: it bounds F_2 by the whole function F, which on such a piece is essentially F_1. Needed: a bound for Y_2 (or directly for Y_1) in which such pieces enter only with their measure or with a small factor. Two candidates which I could not carry through for general S: the one-sided weights a = e(−tgx)A(x), A ∈ H^∞, which give |D|(H_1+H_2) ≤ −2g on {x ∉ S: H > 0} (H_i the exponent of |F_i|², H = H_1 = H_2 there); and transplantation in the variable x with a monotone envelope of L u_S outside an interval J_0 (bound (T) in the notes). (ii) **g → 0** (g < 10^{−6}): (**) must be used with the decreasing envelope of |I|u_Σ on Σ_2 instead of the constant Y_2; I expect no difficulty. (iii) A certified version of the two-parameter inequality in the zone where (X)+(S) works.
 *What would finish the proof:* a statement of the type "Y_2 ≤ |S|n_2+(small multiple of |S|−2m(S))", or a replacement of (X) that uses the heights n_1, n_2 of Σ and the measure of S∖I instead of sup_{S∖I}u_S.

**B4 (numerical evidence, not proofs).** Exponents computed from the smallest eigenvalue of 1−P_SP_{tΣ}P_S with 300–900 digits (expo.py), S and Σ both two intervals, t ≤ 11: A(S,Σ) lies between about 2m(S)m(Σ) and 1.2 times this number, far below |S||Σ|/2 (for example 0.62 against 1.50). No sign of a counterexample. For S with two components the minimum of (H), (1.1), (1.2), (X), (T), (**) was < |S||Σ|/2 at all tested parameters.

**Verdict at level 1 (superseded for the Main Theorem by part LEVEL 2).** Theorem 1 (both bounds, uniform form) and Corollary 1: PROVED, level 1. Main Theorem: NOT PROVED at level 1; proved for gaps ≥ 0.3·max(s_1,s_2) and in the cases B2(a), (c); the consequence for measurable S follows from the Main Theorem by Theorem 5 of round 3. **Request level 2** (statements on the case of small gaps, in particular how the heights n_1, n_2 are used).

# Appendix. Working notes on the Main Theorem (ideas and experiments, not proofs)

- (1.2) alone covers two equal intervals (length s) for g >= 0.075 s; (1.1) covers g >= s̄ for all ratios; hull bound A <= (|Sigma|+g)m(S) is trivial. Open region: small g, and small s_2/s with g < ~s̄/2.
- New tool: the Wronskian w = F_1F_2'-F_1'F_2 = F_1F'-F_1'F has spectrum in t(Sigma_1+Sigma_2), an interval of length t|Sigma| for EVERY gap, and it is small off S. If |F_1| and |F_2| are maximal at a common point x_0, the one-interval theorem for w gives A <= |Sigma|u_S(x_0) <= |S||Sigma|/2.
- Numerics (two-interval S and Sigma): A is close to 2m(S)m(Sigma), far below |S||Sigma|/2 unless S and Sigma are both nearly intervals.
- For N = 2 one may use ONE-SIDED weights a = e(−tgx)A(x), A ∈ H^∞(upper half plane), since F_2·conj(F_1)·a has positive spectrum. This gives on R = {x ∉ S: exponent H of F_1 ≈ −F_2 positive} the sharper relation (5): |D|(H_1+H_2) ≤ −2g on R.
- Dual side: for f = F1_S ∈ L²(S) the exact transplantation (Theorem 4) with the monotone weight (0 on Sigma_1, e^{−2πtY_2} on gap ∪ Sigma_2, 1 elsewhere) gives, for EVERY S, Y_1 ≤ max_{ξ∈Sigma_1}[|S|u_{Sigma_1}(ξ)+Y_2·P_ξ(exit of Sigma_1 into gap ∪ Sigma_2)] (**), Y_i = exponent of max |F_i|². For s_2 → 0 this together with Y_2 ≤ s_2m(A) is enough when S is an interval.
- LP experiments for S = interval: constraints (types s_1, s_2, hull, (5)) already give < |S||Sigma|/2 for s_2 ≥ 0.2 s_1; for small s_2 (**) is needed.
- Four bounds that hold for EVERY S (L = |Sigma|+g, two intervals): (H) A ≤ L·m(S). (1.1)/(1.2) of Theorem 1. (X) A ≤ min over intervals I of |I|·m(Sigma)+L·sup_{S∖I}u_S (F is ≤ e^{2πtL sup u_S} off I, then the one-interval theorem with the roles of S and Sigma exchanged). (T) exact transplantation in the x-variable: for an interval J_0 and x ∈ J_0 the exponent is ≤ |Sigma|u_{J_0}(x)+E_x[φ], φ = envelope of L·u_S outside J_0, monotone away from J_0. Question to decide: is the minimum always ≤ |S||Sigma|/2?
- For sets S with two components the minimum of (H), (1.1), (1.2), (X), (T) is < |S||Sigma|/2 in all numerical tests, but the margin tends to 0 with s_2. More promising because the S-geometry enters only crudely: (**) is exact for every S and needs only an upper bound for Y_2 (the exponent on the SHORT interval), with a margin of a constant factor. If m(S) ≤ (|S|/2)/(1+g/|Sigma|), bound (H) is enough; otherwise S is close to an interval I and Y(ξ) ≤ |I|u_Sigma(ξ)+L·sup_{S∖I}u_S on Sigma_2.

# LEVEL 2 (Main Theorem; started 12:40 PST after opening n131_E1_main_level2.md, md5 9838918e8f572ce1e42cf73a9d40306a)

Normalisation as in the level 2 file: |S| = |Σ| = 1, |Σ_2| = q ≤ ½, gap k, B = 1+k, n = max_{Σ_2}u_Σ, m = m(S), d = 1−2m.

| statement | verdict | where |
|---|---|---|
| K2, K3 | PROVED | C1 |
| K4 (inequality, for all gaps), K5, K6 (stronger) | PROVED; the explicit f of K4 not treated, not needed | C2 |
| T7, T7* (improved) | PROVED | C3 |
| T3, K1 | PROVED | C3 |
| T2 (even without the first alternative in the maxima) | PROVED, not needed | C4 |
| K7 replaced by one inequality (FI) for k < ½; k ≥ ½ is Corollary 1 | PROVED (ball arithmetic q ≤ 1000k, by hand q ≥ 1000k); original K7 not checked | C3.5, C5 |
| Main Theorem | PROVED | C6 |

*Key observation (saved early, full proof in C3).* Z := |F_1|²−|F_2|² = Re[(F_1+F_2)·conj(F_1−F_2)] on ℝ extends to an entire function with spectrum in t[−σ_1,σ_1] (σ_1 ≥ σ_2 the lengths), and |Z| ≤ |F|(|F_1|+|F_2|) is small off S. Let 𝓜 := sup_ℝ max(|F_1|²,|F_2|²), attained at x_0. If the other component is < ϑ𝓜 at x_0, |Z(x_0)| ≥ (1−ϑ)𝓜; if it is ≥ ϑ𝓜, the Wronskian F_1F_2′−F_1′F_2 is ≥ ct𝓜 at x_0 (Bernstein–Szegő). Both functions give 𝓜² ≤ exp 2πt(e(x_0)+2σ_1u_S(x_0)+o(1)), e(x) = E_x[exponent of |F_j|² at X_τ ∉ S]. So **A(S,Σ) ≤ sup_S(½e+σ_1u_S)**. This is criterion (B) and T2, without the alternative |Σ|m(S).

*Plan of the LEVEL 2 proof (saved early; proofs below).* (1) K4 in a stronger form, for ALL gaps, and a same-side version, by growing one slit (Loewner flow): dL/dη ≥ 2a(gap/L). (2) T7*: cut S into consecutive clusters S_i with hulls of length ≤ ℓ, S_0 the main one, λ_(1) ≥ λ_(2) the two largest values of max_{S_i}u_S, i ≠ 0: Y_2 ≤ max{Bλ_(1), ℓn+½B(λ_(1)+λ_(2))} (half-trick on the frequency side). (3) Final inequality with one parameter D: a(D)·min{2Z, 4(Z−(1+2D)n)} ≥ Bd, Z = max{H_N, q+(1−q)d}, for 0 ≤ d < k/(1+k). K5, K6 are then not needed.


## C1. K2 and K3: PROVED

**C1.0 (discrete formula).** For a finite union S and h > 0 let v^h := h·Σ_{j≥0}(1_SP_h1_S)^j1_S, the limit of the increasing scheme v ↦ 1_S(P_hv+h) started at 0. *Claim:* v^h → u_S pointwise on S as h → 0.
*Proof.* Let σ := |D|u_S; σ = 1 on int S, and σ(x) = −(1/π)∫_Su_S(y)(x−y)^{−2}dy < 0 off S; near the end points |σ| ≤ C dist^{−1/2}, so σ is locally integrable and u_S−P_hu_S = ∫_0^hP_qσ dq ≤ h. So u_S ≤ 1_S(P_hu_S+h), and by monotone iteration u_S ≤ v^h as soon as v^h < ∞. *Upper bound:* let ϑ > 0, u′ := u_{S_ϑ}, σ′ := |D|u′. For x ∈ S: P_qσ′(x) ≥ 1−∫_{|x−y|>ϑ}p_q(x−y)(1+|σ′(y)|)dy ≥ 1−C_ϑq, because σ′ = 1 on (x−ϑ,x+ϑ). So (1+ϑ)(u′−P_hu′) ≥ (1+ϑ)h(1−C_ϑh) ≥ h on S for h ≤ h_0(ϑ): (1+ϑ)u′ is a supersolution, v^h ≤ (1+ϑ)u_{S_ϑ}. Let h → 0, then ϑ → 0 (F4). ∎

**K2.** *T : S → S′ bijective, a translation on each component, |Tx−Ty| ≤ |x−y|. Then u_S ≤ u_{S′}∘T.* The kernel of 1_SP_h1_S is p_h(x−y) ≤ p_h(Tx−Ty), since p_h decreases in |x|; T preserves Lebesgue measure. By induction on j, (1_SP_h1_S)^j1_S(x) ≤ (1_{S′}P_h1_{S′})^j1_{S′}(Tx). Multiply by h, sum, let h → 0. ∎

**K3.** *S_σ = S^0 ∪ (Q+σ), σ in an interval J on which the two parts stay disjoint. Then σ ↦ u_{S_σ}(x) (x ∈ S^0) and σ ↦ u_{S_σ}(y+σ) (y ∈ Q) are log-convex.* It is enough to consider a compact subinterval of J; there the distance of S^0 and Q+σ is ≥ δ > 0. Let h < δ. In the j-th term of C1.0, an integral over (S^0 ∪ Q)^j after the shift of the variables in Q+σ, the kernels between points of the same part do not depend on σ; those between x ∈ S^0 and y+σ are (h/π)(h²+s²)^{−1}, s = x−y−σ, |s| ≥ δ > h, and (d²/ds²)(−log(h²+s²)) = 2(s²−h²)/(h²+s²)² ≥ 0. So the integrand is a product of functions log-convex in σ. Products, integrals and sums (Hölder) and pointwise limits of log-convex functions are log-convex. ∎

*K3 is not used below; K2 is used once (in C2.3).*

## C2. Geometry: K4 for all gaps, K5, K6

a(D) = 2(D(1+D))^{1/2}/(1+2D) = (1−(1+2D)^{−2})^{1/2}: increasing, concave, a(0) = 0, so a(x)+a(y) ≥ a(x+y).

**C2.1 (slit domains).** S = S_1∪…∪S_N, S_1 < … < S_N, R(z) := product of z−e over the 2N end points. Let θ = ũ+iu_S in ℍ, θ(z)−z → 0 at ∞. On ℝ∖S u_S = 0, so θ′ is real; on int S ∂_yu_S = 0 (symmetry), so θ′ = i u_S′. So θ′² is rational, with at most simple poles at the end points and value 1 at ∞. Each S_i contains a zero of u_S′ (a zero of θ′² of order ≥ 2). Counting: θ′ = ∏_i(z−ξ_i)/R^{1/2}, **exactly one critical point ξ_i in each S_i**, u_S′ > 0 left of it and < 0 right of it, and −u_S″(ξ_i) = ∏_{j≠i}|ξ_i−ξ_j|/|R(ξ_i)|^{1/2} (R contains all 2N factors). θ maps ℍ conformally onto ℍ minus the slits [p_i,p_i+ih_i], h_i = max_{S_i}u_S, p_1 < … < p_N; S_i corresponds to the two sides of the i-th slit, the gaps to the segments of ℝ between the p_i. Conversely every such slit domain comes from exactly one S (Im θ = u_S).
 For a boundary set E: |θ^{−1}(E)| = lim_{y→∞}πy·P_{iy}(Brownian motion leaves the slit domain through E). Consequence:
 (C2.1) *Let S″ belong to a subset of the slits of S. Then |S″| ≤ |S|, and the total gap length between two remaining components is at least as large in S″ as in S.* (If the path hits the union of the remaining slits before ℝ, it hits the union of all slits before ℝ: so |S″| ≤ |S|. And with fewer slits it leaves through a given segment of ℝ at least as often: so the gaps do not become shorter. A single slit may be hit more often when others are removed; this is not used.)

**C2.2 (growth of one slit).** Let the slit of the component P = [e_−,e_+] grow, height η → η+dη, the other slits being fixed; x := ξ_P, κ := −u_S″(x). Near x θ = p+i(η−½κ(z−x)²+…). So the new map is θ∘f, f : ℍ → ℍ∖γ, γ a small arc at x, vertical up to higher order, of height ε, dη = ½κε², and f^{−1}(z) = z+(ε²/2)/(z−x)+o(ε²) away from x. Hence every end point e moves with de/dη = 1/(κ(e−x)), and an interval [e,e′] not containing x changes its length by
 (C2.2) d(e′−e)/dη = −(e′−e)/(κ(x−e)(x−e′)) < 0: *all components except P and all gaps become shorter.* With M := S∖P, |M|^* := Σ_i|M_i|/((x−m_i^−)(x−m_i^+)) (M_i = [m_i^−,m_i^+]), A_1 := (x−e_−)(e_+−x), L := |S|:
 (C2.3) dL/dη = κ^{−1}(|P|/A_1−|M|^*), κ^{−1} = (A_1|R_M(x)|)^{1/2}/|Π(x)|, Π(z) := ∏_{M_i}(z−ξ_i).

**C2.3 (Growth lemma).** *Let P be the rightmost component of S (or the leftmost), M = S∖P ≠ ∅, g the gap between M and P, L = |S|. If the slit of P grows, then dL/dη ≥ 2a(g/L).*
*Proof.* Let P be on the right, μ := |M|, M_c := [max M−μ, max M], x = ξ_P.
 *Step 1: |Π(x)| ≤ Π_M(x), where Π_M(z) = ∏(z−ξ_i⁰) belongs to u_M (P removed).* M has N components, ε_i := (−1)^{N−i}. For z > max M let ω_M(·,z) be the density at z of the harmonic measure of D_M. As in C2.1 (poles of order 4 at z after squaring, decay O(ζ^{−4}) at ∞) on M_i
 ∂_yω_M(y,z) = −ε_ic_0(z)Q_z(y)ν(y)/|R_M(y)|^{1/2}, Q_z = ∏(y−q_i), q_i ∈ M_i, ν(y) = (z−y)^{−2}, c_0(z) > 0; u_M′ = −ε_iΠ_M/|R_M|^{1/2}.
 *q_i > ξ_i⁰ for all i.* For s ∈ [0,1] let dμ_s := ν^s|R_M|^{−1/2}dy and let Q = Q^{(s)} be the monic polynomial of degree N with ∫_{M_i}Q dμ_s = 0 for all i (unique: a difference would have degree < N and a zero in each M_i); its zeros q_i(s) ∈ M_i are simple and smooth in s; q(0) = ξ⁰, q(1) = q. Let p_j := Q/(y−q_j). Differentiation gives Σ_j𝒜_{ij}q̇_j = b_i, 𝒜_{ij} := ε_i∫_{M_i}p_jdμ_s, b_i := ε_i∫_{M_i}Q log ν dμ_s. On M_i ε_iQ changes its sign from − to +, has mean 0, log ν increases, 1/(y−q_j) decreases (j ≠ i): so b_i > 0, 𝒜_{ij} < 0 for j ≠ i. Let p := ∏_{i<N}(y−c_i), c_i in the gap between M_i and M_{i+1}; ε_ip > 0 on M_i, and p = Σv_jp_j with v_j = p(q_j)/p_j(q_j) > 0. So (𝒜v)_i = ε_i∫_{M_i}p dμ_s > 0. If −λ := min_jq̇_j/v_j = q̇_i/v_i ≤ 0, then b_i = Σ_j𝒜_{ij}(q̇_j+λv_j)−λ(𝒜v)_i ≤ 0, a contradiction. So q̇_j > 0. 
 On M, u_S = u_M+∫_Pω_M(·,z)u_S(z)dz, so u_S′ = −ε_i[Π_M+∫_Pc_0u_SQ_zν dz]/|R_M|^{1/2} on M_i. At y = ξ_i⁰ exactly q_i, …, q_N lie to the right, so Q_z(ξ_i⁰) has the sign −ε_i and u_S′(ξ_i⁰) > 0: ξ_i > ξ_i⁰. Since x is to the right of M, 0 < Π(x) < Π_M(x).
 *Step 2.* Π_M(x)/R_M(x)^{1/2} = ∂_yu_M(x) = 1+(1/π)∫_Mu_M(y)(x−y)^{−2}dy. Closing all gaps of M by shifts to the right is a contraction T : M → M_c with x−Ty ≤ x−y. By K2 ∂_yu_M(x) ≤ ∂_yu_{M_c}(x) = (τ+μ/2)/(τ(τ+μ))^{1/2}, τ := x−max M. Also |M|^* ≤ μ/(τ(τ+μ)) =: μ/A_2 (each part moves towards x).
 *Step 3.* By (C2.3), dL/dη ≥ A_1^{1/2}A_2^{1/2}(τ+μ/2)^{−1}(|P|/A_1−μ/A_2), if the bracket is ≥ 0; and by C2.4 the right-hand side is ≥ 2a(g/L) > 0. ∎

**C2.4 (algebraic inequality).** *Let μ, |P|, g > 0, L = μ+|P|, 0 < v < |P|, A_1 = v(|P|−v), τ = g+v, A_2 = τ(τ+μ). Then (τ+μ/2)^{−1}(|P|(A_2/A_1)^{1/2}−μ(A_1/A_2)^{1/2}) ≥ 2a(g/L).*
*Proof.* Put γ = μ/2, β = |P|/2, U = τ+γ, m₀ = g+L/2; so A_2 = U²−γ², A_1 = β²−(U−m₀)², a(g/L) = (1−(γ+β)²/m₀²)^{1/2}. Write γ = U sin α, U−m₀ = β sin δ (α ∈ (0,π/2), |δ| < π/2), κ₀ = β/U. Half of the left side is Λ₁ := cos α/cos δ−κ₀tan α cos δ; a(g/L) = (1−w²)^{1/2}, w := (sin α+κ₀)/(1−κ₀sin δ) < 1. For every ϑ ∈ [0,π/2): (1−w²)^{1/2} ≤ (1−w sin ϑ)/cos ϑ.
 (i) δ ≥ 0: take ϑ = α, and 1/(1−κ₀sin δ) ≥ 1+κ₀sin δ. Then cos α·(Λ₁−(1−w²)^{1/2}) ≥ cos²α(1/cos δ−1)+κ₀sin α(1−cos δ)+sin α(sin α+κ₀)κ₀sin δ ≥ 0.
 (ii) δ < 0: let δ′ = |δ|, s = sin δ′, and tan(ϑ/2) := T := sin((α+δ′)/2)/cos((α−δ′)/2) ∈ (0,1). It is enough that G(κ₀) := cos ϑ·Λ₁+sin ϑ·(sin α+κ₀)/(1+κ₀s)−1 ≥ 0 for 0 ≤ κ₀ ≤ κ_m := (1−sin α)/(1−s) (w ≤ 1). G is concave in κ₀, so only the ends matter. G(0) = 0: with K = cos α/cos δ′ this is (K+1)T²−2T sin α−(K−1) = 0, whose larger root is sin(α+δ′)/(cos α+cos δ′) = T. At κ_m: w = 1, Λ₁ = (1−sin α)(1−s sin α)/(cos α cos δ′), and G(κ_m) ≥ 0 ⟺ Λ₁ ≥ (1−T)/(1+T) = [(1−sin α)/cos α]·[(1−s)/cos δ′]; true since 1−s sin α ≥ 1−s. ∎
*Numerical check (growth.py):* 3000 random sets, 2–5 components: (C2.2) keeps the other heights fixed (error 2·10^{−5} of finite differences), min (dL/dη)/(2a(g/L)) = 1.000001.

**C2.5 (Theorem K4\*, all gaps).** *Let L = |S|, x_0 ∈ S, C the component of x_0. Let y_1, …, y_r ∈ S lie to the right of C, y_1′, …, y_s′ ∈ S to the left, in different components, 0 < g_1 < … < g_r and 0 < g_1′ < … < g_s′ the total gap lengths between C and these points; g_0 = g_0′ = 0. Then*
 L ≥ 2max_Cu_S+2Σ_ia((g_i−g_{i−1})/L)u_S(y_i)+2Σ_ja((g_j′−g_{j−1}′)/L)u_S(y_j′).
*Proof.* Remove the slits of all components which contain none of the points x_0, y_i, y_j′. By (C2.1) L decreases and the gap lengths between consecutive remaining components do not decrease; a is increasing. So it is enough to prove the inequality, with u_S(y) replaced by the heights h_y of the components, when S consists of these components. Start with the slit of C alone (an interval of length 2h_C, equality). Let the other slits grow one after the other from 0 to their final heights, in the order y_1, …, y_r, y_1′, …, y_s′. The growing component P is always the last one on its side, so the Growth lemma applies, with g = the gap to its neighbour. For
 𝓕 := L−2h_C−Σ(over the slits present) 2a(gap to the inner neighbour/L)·height
 we have at the start of each growth no change (L and the gaps are continuous as η → 0+), and during the growth of P: dL/dη−2a(g/L) ≥ 0, while all gaps decrease (C2.2) and L increases, so all coefficients a(·/L) decrease. So 𝓕 increases, 𝓕 ≥ 0. ∎

**C2.6 (K4, K5, K6).** Let |S| = 1, u_S(x_0) = m(S) = (1−d)/2, g(y) = total gap length between x_0 and y.
 *K4: PROVED for all l, r > 0* (instead of ≥ 1/10): u_S(x)+a(l)u_S(y_L)+a(r)u_S(y_R) ≤ ½. (The explicit function f in the second half of K4 is not needed and was not treated.)
 *K5: PROVED, stronger:* d ≥ 2a(g(y))u_S(y) if g(y) > 0. K5 follows: for g ≤ 1/10, 2a(g)u ≥ 4gu ≥ 8gu², since a(g) ≥ 2g there and u ≤ ½; for g ≥ 1/10, a(g) ≥ a(1/10) > ½, 2a(g)u ≥ u ≥ 0.8u².
 *K6: PROVED, stronger and without restrictions:* if r(λ_i)+l(λ_i) ≥ D_i, λ_1 > λ_2 > 0, 0 < D_1 ≤ D_2, then d ≥ 2min{λ_1a(D_1)+λ_2a(D_2−D_1), λ_1a(D_2)}. Take the (at most four) points which realise r(λ_i), l(λ_i): C2.5 and subadditivity of a give d ≥ 2λ_1a(D_1′)+2λ_2a(D_2′−D_1′), D_i′ := r(λ_i)+l(λ_i) ≥ D_i. If D_1′ ≥ D_2 this is ≥ 2λ_1a(D_2); otherwise it is ≥ 2[λ_1a(D_1′)+λ_2a(D_2−D_1′)], concave in D_1′ ∈ [D_1,D_2], so at least the smaller of the values at the ends.
 *What is used below:* (C2.6) **if y_1, y_2 ∈ S have g(y_i) ≥ D and lie on different sides of x_0, or on the same side with |g(y_1)−g(y_2)| ≥ D, then d ≥ 2a(D)(u_S(y_1)+u_S(y_2));** and d ≥ 2a(D)u_S(y) if g(y) ≥ D.

## C3. T7, T7*, T3 and K1

**C3.0 (conventions).** For f ∈ L²(S) put D(f) := ∫_{ℝ∖tΣ}|f^|². With the roles exchanged, A_η(Σ,S) ≤ b (η ∈ Σ) means: for all ε there is C with |f^(tη)|² ≤ Ce^{2πt(b+ε)}D(f) for all t ≥ 1, f ∈ L²(S) (powers of t are absorbed by ε). M ≥ 1 etc. are normalised by D(f) = 1.
 (C3.1) *For E ⊂ S: ∫_E|f|² ≤ Ce^{2πt(B sup_Eu_S+ε)}D(f).* Let G ∈ PW_{tΣ}, G^ = 1_{tΣ}f^. ‖f−G‖² = D(f), so ∫_{ℝ∖S}|G|² ≤ D(f). Σ lies in an interval of length B, so by the one-interval theorem |G(x)|² ≤ Ce^{2πt(Bu_S(x)+ε)}D(f) on S. ∎

**C3.2 (tool).** *Let G_0 be a finite union of intervals, V entire, bounded on ℝ, |V(z)| ≤ C_Ve^{2πℓ|Im z|}, and |V(ξ)| ≤ M(1+w(ξ)) for ξ ∉ tG_0, where w ≥ 0, ∫w ≤ 1. Then |V(tη)| ≤ CMe^{2πt(ℓu_{G_0}(η)+ε)} for η ∈ G_0, C = C(G_0,ℓ,ε).* Proof: (F3) for v(z) = log|V(tz)| (cut off below) and the interior of (G_0)_r, r ∈ [ρ,2ρ]: v(η) ≤ E_ηv(X_τ)+2πtℓu_{(G_0)_r}(η). Average over r: the averaged exit law has a density ≤ C(ρ) off G_0 (proof of A4), so by Jensen E v(X_τ) ≤ log M+log(1+C). By (F4) ρ can be chosen with ℓu_{(G_0)_{2ρ}} ≤ ℓu_{G_0}+ε. ∎ [The same with t fixed in the type: if V has type 2πtℓ in the unscaled variable x and |V| ≤ M off G_0.]

**T7: PROVED.** f = f_I+f_r, f_I := f1_I, λ := max_{S∖I}u_S. By (C3.1) |f_r^|² ≤ |S|‖f_r‖² ≤ M² := Ce^{2πt(Bλ+ε)} on ℝ. Off tΣ: |f_I^| ≤ |f^|+M ≤ 2M(1+|f^|²). After a modulation f_I^ has type π|I|, so C3.2 (ℓ = |I|/2) gives |f_I^(tη)|² ≤ CM²e^{2πt(|I|u_Σ(η)+ε)}. ∎

**T7\* (improved mixed bound): PROVED.** *Let I_0, I_1, …, I_K be disjoint intervals of length ≤ ℓ whose union contains S, λ_i := max_{S∩I_i}u_S, and let λ_(1) ≥ λ_(2) be the two largest of λ_1, …, λ_K (λ_(2) := 0 if K = 1). Then for η ∈ Σ*
 A_η(Σ,S) ≤ max{Bλ_(1), ℓu_Σ(η)+½B(λ_(1)+λ_(2))}.
*Proof.* f_i := f1_{I_i}, f = Σf_i. By (C3.1) |f_i^|² ≤ M_i := Ce^{2πt(Bλ_i+ε)} on ℝ for i ≥ 1. Let
 Z := |f_0^|²−Σ_{i≥1}|f_i^|² on ℝ.
Each |f_i^|² is the restriction of f_i^(z)·conj(f_i^(z̄)), entire of type 2π|I_i| ≤ 2πℓ and bounded on ℝ. So Z is entire of type ≤ 2πℓ. On ℝ, f_0^ = f^−Σ_{i≥1}f_i^, hence
 Z = |f^|²−2Re(f^·conj Σ_{i≥1}f_i^)+2Σ_{1≤i<j}Re(f_i^·conj f_j^).
Off tΣ the last sum is ≤ C(M_(1)M_(2))^{1/2} (only products of two *different* pieces occur), so |Z| ≤ C(M_(1)M_(2))^{1/2}(1+|f^|²) with ∫_{ℝ∖tΣ}|f^|² = 1. By C3.2 |Z(tη)| ≤ C(M_(1)M_(2))^{1/2}e^{2πt(ℓu_Σ(η)+ε)} on Σ. Finally |f^|² ≤ (K+1)Σ|f_i^|² ≤ (K+1)(|Z|+2Σ_{i≥1}|f_i^|²). ∎
 [Compared with T7: ½B(λ_(1)+λ_(2)) instead of Bλ_(1). This is the reason why one level is enough and K6 is not needed.]

**T3 (transplantation bound): PROVED.** *Σ_1 = (a_1,b_1) a component of Σ, l ≥ 0 bounded on ℝ∖Σ_1, nonincreasing on [b_1,∞), nondecreasing on (−∞,a_1], |f^(tη)|² ≤ C_εe^{2πt(l(η)+ε)}D(f) on Σ∖Σ_1. Put b(ξ) := |S|u_{Σ_1}(ξ)+E_ξl(X_τ) (exit from Σ_1). Then A_ξ(Σ,S) ≤ b(ξ) for ξ ∈ int Σ_1, and sup_{tΣ_1}|f^|² ≤ Ce^{2πt(sup b+ε)}D(f).*
*Proof.* D(f) = 1. Let ϱ := 0 on tΣ_1 and ϱ(tη) := min{1,(C_εt|Σ|)^{−1}}e^{−2πt(l(η)+ε)} for η ∉ Σ_1. Then ∫|f^|²ϱ ≤ ∫_{ℝ∖tΣ}|f^|²+1 ≤ 2. For ξ ∈ Σ_1 ϱ is nondecreasing away from tξ. By the exact transplantation theorem (after a modulation) |f^(tξ)|² ≤ 2K, where K is the best constant in |h^(tξ)|² ≤ K∫|h^|²ϱ for h ∈ L²(J), J an interval, |J| = |S|. For such h with ∫|h^|²ϱ = 1, (F3) for log|h^(tz)|² and (Σ_1)_r, r ∈ [ρ,2ρ], averaged over r, gives as in C3.2
 log|h^(tξ)|² ≤ avg_r{E^{(r)}_ξ[log ϱ(tX)^{−1}]+2πt|J|u_{(Σ_1)_r}(ξ)}+log C ≤ 2πt·avg_r b^{(r)}(ξ)+2πtε+C log(t+1), b^{(r)}(ξ) := |S|u_{(Σ_1)_r}(ξ)+E^{(r)}_ξl(X).
 Let ς_r be the affine map of Σ_1 onto (Σ_1)_r. As l decreases away from Σ_1, E^{(r)}_{ς_rξ}l(X) = E_ξl(ς_rX) ≤ E_ξl(X), so b^{(r)}(ς_rξ) ≤ b(ξ)+C r. Since Σ_1 ⊂ ς_r(Σ_1), sup_{Σ_1}b^{(r)} ≤ sup b+Cr; and b is continuous in int Σ_1. Let ρ → 0. ∎

**C3.3 (half-trick for F_1, F_2): PROVED.** *Σ = Σ_1∪Σ_2, lengths σ_1 ≥ σ_2, F = F_1+F_2 ∈ PW_{tΣ}, D := ∫_{ℝ∖S}|F|². If |F_2|² ≤ Ce^{2πt(Y+ε)}D on ℝ for all F, Y ≥ 0, then A(S,Σ) ≤ ½Y+σ_1m(S).*
*Proof.* D = 1. (1) Let ρ > 0 be small and x ∉ S_ρ. (F3) on small intervals (x−r′,x+r′) ⊂ ℝ∖S (averaged over r′ ∈ [2ρ′,3ρ′]) gives |F(z)|² ≤ C e^{8πtBρ′} for |z−x| ≤ ρ′; so |F(x)|²+|F′(x)|² ≤ Ce^{2πtε} if ρ′ = ρ′(ε). As F_1 = F−F_2 and |F_2′| ≤ Ct sup|F_2| (Bernstein), |F_j|²+t^{−2}|F_j′|² ≤ Ce^{2πt(Y+ε)} off S_ρ.
 (2) Let 𝓜 := sup_ℝmax(|F_1|²,|F_2|²) = |F_i(x_0)|², {i,j} = {1,2}; √ϑ ∈ (σ_j/(σ_j+2k),1), k the gap.
 *Case |F_j(x_0)|² ≤ ϑ𝓜.* Z := |F_1|²−|F_2|² has |Z(x_0)| ≥ (1−ϑ)𝓜, is entire of type ≤ 2πtσ_1, and Z = Re(F·conj(F_1−F_2)), so |Z| ≤ Ce^{πt(Y+2ε)} off S_ρ.
 *Case |F_j(x_0)|² > ϑ𝓜.* w := F_iF_j′−F_i′F_j = F_iF′−F_i′F. |w| ≤ Ct e^{πt(Y+2ε)} off S_ρ; its spectrum lies in t(Σ_1+Σ_2), of length t(σ_1+σ_2) ≤ 2tσ_1. *Lower bound:* |F_i| is maximal at x_0, so F_i′(x_0) = 2πicF_i(x_0), c real, and c ∈ tΣ_i by Bernstein's inequality. Let c_j be the centre of tΣ_j, F_j = e(c_jx)G; |G| ≤ 𝓜^{1/2}, G(x_0) = Γe^{iφ}, Γ ≥ (ϑ𝓜)^{1/2}, and |Im(e^{−iφ}G′(x_0))| ≤ πtσ_j𝓜^{1/2}. |c_j−c| ≥ t(σ_j/2+k). So |w(x_0)| ≥ 𝓜^{1/2}|2π(c_j−c)Γ+Im(e^{−iφ}G′(x_0))| ≥ πt𝓜[(σ_j+2k)√ϑ−σ_j] = c′t𝓜, c′ > 0.
 In both cases C3.2 (or directly, if x_0 ∉ S_ρ) gives 𝓜 ≤ Ce^{2πt(½Y+σ_1m(S_{2ρ})+2ε)}. And ∫_S|F|² ≤ 4|S|𝓜. ∎

**C3.4 (K1): PROVED** (with H(S) replaced by the better quantity Y_2). |S| = |Σ| = 1. Y_2 := the least b ≥ 0 with |f^(tη)|² ≤ Ce^{2πt(b+ε)}D(f) for all η ∈ Σ_2, f ∈ L²(S). a_0 = (1−q)/2, ρ = ((q+k)/(1+k))^{1/2}, ω(φ) = (2/π)arctan(ρ cot(φ/2)), H_N = min_{0<φ<π}(½−a_0sin φ)/ω(φ) (≤ ½: φ → 0). *A(S,Σ) ≤ ½ in each of the cases* (A) d ≥ k/(1+k); (N) Y_2 ≤ H_N; (B) Y_2 ≤ q+(1−q)d.
 (A): A ≤ B m(S) = (1+k)(1−d)/2. (N): T3 with l = Y_2 on gap∪Σ_2, l = 0 elsewhere. At the point of Σ_1 with distance a_0(1−cos φ) from Σ_1's end at the gap, u_{Σ_1} = a_0sin φ, and the exit law gives gap∪Σ_2 the mass ω(φ). So sup b ≤ ½, and A = A(Σ,S) ≤ max(½,Y_2) = ½. (B): for F ∈ PW_{tΣ} let f = F1_S; D(f) ≤ D(F) := ∫_{ℝ∖S}|F|², and |F_2|² ≤ tq∫_{tΣ_2}|F^|² ≤ 2tq(∫_{tΣ_2}|f^|²+D(F)). So C3.3 applies with Y = Y_2: A ≤ ½Y_2+(1−q)(1−d)/2 ≤ ½. ∎

**C3.5 (reduction to one elementary inequality).** Put Z = Z(d) := max{H_N, q+(1−q)d}, n = max_{Σ_2}u_Σ.
 *If for every d ∈ [0,k/(1+k)) there is D > 0 with* **(FI) a(D)·min{2Z, 4(Z−(1+2D)n)} ≥ (1+k)d and Z ≥ (1+2D)n,** *then A(S,Σ) ≤ ½ for every finite union S, |S| = 1.*
*Proof.* Suppose A > ½. By K1 d < k/(1+k), Y_2 > Z. Let x_0 be a maximum point of u_S, C its component, g(·) the gap distance from C, D as in (FI), ℓ := 1+2D, I := hull of all components with g ≤ D; |I| ≤ |S∩I|+2D ≤ ℓ. If S ⊂ I, then Y_2 ≤ |I|n ≤ ℓn ≤ Z, a contradiction. Otherwise let y_1 be a maximum point of u_S on S∖I, λ_1 := u_S(y_1), and w := ℓ−|S∖I| ≥ 2D. Group R* := all components of S∖I on the side of y_1 with |g−g(y_1)| < w/2; its hull has length < |S∖I|+w = ℓ. The other components of S∖I are divided, on each side, into consecutive groups in which g varies by less than w; their hulls have length ≤ ℓ. Let λ_2 := max of u_S over S∖(I∪R*), attained at y_2 (λ_2 := 0 if this set is empty). By T7*, Z < Y_2 ≤ max{Bλ_1, ℓn+½B(λ_1+λ_2)}. Since g(y_1), g(y_2) > D, and y_2 lies on the other side or |g(y_1)−g(y_2)| ≥ w/2 ≥ D, (C2.6) gives d ≥ 2a(D)(λ_1+λ_2). So (1+k)d > 2a(D)Z or (1+k)d > 4a(D)(Z−ℓn), contrary to (FI). ∎

## C4. T2: PROVED, without the alternative |Σ|m(S) (not needed below)

|S|, |Σ| arbitrary, gap g, s̄ = |Σ|/2, T = s̄+g. In C3.3 let the bound off S be a function: |F_j|² ≤ CD e^{2πt(b(x)+ε)} off S_ρ, b bounded and continuous. The same proof (E_{x_0}b(X) instead of Y) gives A(S,Σ) ≤ sup_S(½E_xb(X_τ)+σ_1u_S(x)).
 (i) Take b = ψ+small from (A4.2), X² ≤ CD: E_xψ(X_τ) ≤ ψ(x)−s̄u_S(x), max ψ → at most (T|S|/π)Λ(g/T) = Y/2. So A ≤ Y/4+(σ_1−s̄/2)|S|/2 = (|S|/2)(σ_1−|Σ|/4)+Y/4.
 (ii) Take b = σ_2u_{𝒢′}+small from (A6.2) (for F_1 off S: |F_1| ≤ |F|+|F_2|), |𝒢′| → at most |S|(1+s̄/g): E_xb = σ_2(u_{𝒢′}−u_S), so A ≤ ½σ_2|𝒢′|/2+(σ_1−σ_2/2)|S|/2 = (|S|/2)(σ_1+σ_2|Σ|/(4g)). ∎

## C5. The inequality (FI) for 0 < k < ½, 0 < q ≤ ½, 0 ≤ d < k/(1+k): PROVED (ball arithmetic for q ≤ 1000k, by hand for q ≥ 1000k)

τ := q/k. a(k)(1+2k) = 2(k(1+k))^{1/2}; ρ² = (q+k)/(1+k) ≥ q.

**C5.1 (lower bound for H_N).** H_N ≥ H̲ := (π/4)(q/arctan ρ)β(q), β = 1−q for q ≤ 1/10, β = 1−q/2 for 1/10 ≤ q ≤ ½.
 With φ = π/2−ψ (φ > π/2 is less restrictive), s = tan(ψ/2) ∈ [0,1), y = (1+s)/(1−s): ω = (2/π)arctan(ρy), 1−cos ψ = 2s²/(1+s²). The claim is
 (C5.1) β·arctan(ρy)/arctan ρ ≤ 1+((1−q)/q)·2s²/(1+s²).
 The quotient decreases in ρ (t/((1+t²)arctan t) is decreasing), so take ρ = √q. *q ≤ 1/10:* for s ≤ ½−q use arctan(ρy) ≤ y arctan ρ; after multiplication by q(1−s)(1+s²) the claim is (q−s)²+s²(1−2q−2s)+q²s(1+s+s²) ≥ 0. For ½−q ≤ s ≤ ¾ (so s ≥ 0.4): y ≤ 1+20s²/(1+s²) ⟺ 11s²−10s+1 ≤ 0, true on [0.12,0.79]. For s ≥ ¾: arctan(ρy)/arctan ρ ≤ (π/2)/arctan√q ≤ 1.63/√q, and the right side is ≥ 0.72(1−q)/q. *q ≥ 1/10:* ball arithmetic in (q,s) (part 0 of the program).

**C5.2 (upper bounds for n).** (n1) n ≤ q/(2a(k)): C2.5 for the set Σ: 1 ≥ 2max_{Σ_1}u_Σ+2a(k)n and max_{Σ_1}u_Σ ≥ (1−q)/2.
 (n2) Let R = q+k/2, x = tR the distance of η ∈ Σ_2 from the midpoint of the gap, U := u_{hull Σ}, so U² = (1−q+k/2+x)(R−x). Then u_Σ(η) ≤ U(η)−U_*·arcosh(1/t)/Λ_τ, U_* := (q(1−q+k))^{1/2}, Λ_τ := 2arsinh((2τ+1)^{1/2}). *Proof.* By (F2) U−u_Σ = E_ηU(X_τ) ≥ min_{gap}U·P_η(X_τ ∈ gap). On the gap U² is concave, with end values q(1−q+k) ≤ (1−q)(q+k); so min_{gap}U = U_*. Replace Σ by the smaller set {k/2 < |x| < R} (possible since q ≤ 1−q); this decreases P_η. For it P_η = ∫_x^R/∫_{k/2}^R of dv/((v²−k²/4)(R²−v²))^{1/2}. The numerator is ≥ arcosh(R/x)/R. The denominator is K′(κ)/R, κ = 1/(2τ+1), and K′(κ) = ∫_0^∞dv/((1+v²)(1+κ²v²))^{1/2} = 2∫_0^{κ^{−1/2}} ≤ 2arsinh(κ^{−1/2}) (symmetry v → 1/(κv)). ∎ So n ≤ n₂ := max_t(…).

**C5.3 (four inequalities without d).** With n̄ ≥ n, ℓ = 1+2D, Z₂ := max{H̲,ρ²}, m := min{k, (1+k)(H̲−q)^+/(1−q)}, (FI) holds for all d if H̲ ≥ ℓn̄ and
 2a(D)Z₂ ≥ k, 4a(D)(Z₂−ℓn̄) ≥ k, 2a(D)H̲ ≥ m, 4a(D)(H̲−ℓn̄) ≥ m.
 (Z(d) ≥ max{H̲,q+(1−q)d}; for fixed D both sides of (FI) give functions convex and piecewise linear in d with one kink, at (1−q)d = H̲−q; before it they decrease. So the minimum over [0,k/(1+k)] is at the kink or at the right end, where q+(1−q)d = ρ².)

**C5.4 (certificate for q ≤ 1000k).** Program code_n131_E1_blind/cert_FI.py (ball arithmetic, 80 bits, 0.3 s). Constant D in each region:
 A: 0 < τ ≤ ½, D = 0.36 and ½ ≤ τ ≤ 1, D = 0.2, with n̄ from (n1), variables (k,τ) ∈ [0,½]×[0,1]; B: 1 ≤ τ ≤ 3, D = 0.12; 3 ≤ τ ≤ 30, D = 0.1; 30 ≤ τ ≤ 1000, D = 0.03, with n̄ = min(n1,n₂), variables (q,τ), q ∈ [0,½].
 *Normalisation, so that q → 0 and k → 0 are inside compact boxes.* A: multiply by ρ/q. h := H̲ρ/q = (π/4)(ρ/arctan ρ)β, N := ρ/(2a(k)) = (1+2k)(1+τ)^{1/2}/(4(1+k)), mρ/q = min{ρ/τ,(1+k)(h−ρ)^+/(1−q)}; and Z₂−ℓn̄ ≥ ((1+τ)/(1+k))k(1−ℓN/h), or, for boxes with k > 0, k·max{(1+τ)/(1+k)−ℓθN, θ(h−ℓN)}, θ = τ/ρ. B: divide by q^{1/2}: q^{1/2}/ρ = ((τ+q)/(1+τ))^{1/2}, n1/q^{1/2} = (1+2k)τ^{1/2}/(4(1+k)^{1/2}), the maximum in n₂ over t in 100 intervals; first with m, k/q^{1/2} ≤ (q/τ²)^{1/2}, otherwise (q > 0.01) the four inequalities of C5.3 directly.
 On every box each monotone factor is evaluated at the correct corner; a test passes only if the ball is strictly positive. Result: part 0 9989 boxes, A 104, B 425 boxes, all passed: CERTIFIED. *Cross-check* (crosscheck.py, floating point, 60000 random (q,k,d) with the exact n and H_N): min of (left side)/(right side) of (FI) = 1.085 (q → 0, k → ½); H_N/H̲ ≥ 1, n̄/n ≥ 1.

**C5.5 (q ≥ 1000k, by hand, with the profile of u_Σ instead of the constant Y_2).** Then k ≤ 1/2000. Suppose A > ½; so d < k/(1+k). c := min{0.09, 1.3/Λ_τ}, D := c/10. By (C2.6) λ := max_{S∖I}u_S ≤ d/(2a(D)) for I = hull{g ≤ D}, and T7 gives on Σ_2: A_η ≤ (1+2D)u_Σ(η)+e₀, e₀ := k/(2a(D)). Let û(η) := sup{u_Σ(η′): η′ ∈ Σ_2, η′ ≥ η}, l := (1+2D)û+e₀ on gap∪Σ_2, l := 0 elsewhere. By T3 and U = u_{Σ_1}+E_ξU(X_τ), for ξ ∈ Σ_1: b(ξ) = U(ξ)−E_ξ[(U−l)(X_τ)1_{gap∪Σ_2}].
 (1) *U−û ≥ cU_* for x ≤ R/4, U−û ≥ 0 for x ≤ R.* U decreases on Σ_2 (q ≤ ½), U ≥ U_* on the gap. For x′ ≥ x, x′ ∈ Σ_2: if x′ ≤ R/2, U(x)−u_Σ(x′) ≥ U_*arcosh(2)/Λ_τ; if x′ ≥ R/2 and x ≤ R/4, it is ≥ U(R/4)−U(R/2) = R((1−q+k/2)/4−R/16)/(U(R/4)+U(R/2)) ≥ 0.0935U_*. In particular n = û(b_1) ≤ (1−c)U_*.
 (2) The exit density at distance v from b_1 is v^{−1/2} times a decreasing function, so P_ξ(x ≤ R/4) ≥ ½ω, ω := P_ξ(gap∪Σ_2). So E_ξ[…] ≥ ωU_*(½c−2D−e₀/U_*). As a(D) ≥ 1.97D^{1/2}, U_* ≥ (q/2)^{1/2}: e₀/U_* ≤ 0.81/(τc^{1/2}) ≤ 0.1c, because τc^{3/2} ≥ 27 for τ ≥ 1000 (Λ_τ ≤ log(8τ+8)). So E_ξ[…] ≥ 0.2cωU_* ≥ 0.
 (3) If U(ξ) ≤ ½, then b(ξ) ≤ ½. If U(ξ) > ½, then |ξ−centre of hull Σ| ≤ 0.708k^{1/2}, so cot(φ/2) ≥ 0.93, ω ≥ (2/π)arctan(0.93q^{1/2}) ≥ 0.52q^{1/2}, and b(ξ) ≤ (1+k)/2−0.2c·0.52q^{1/2}(q/2)^{1/2} ≤ ½+k/2−0.073cq ≤ ½, since cτ ≥ 7.
 (4) On Σ_2: l ≤ U_*[(1+0.2c)(1−c)+0.1c] ≤ ½(1+k)(1−0.7c) ≤ ½. So A ≤ ½, a contradiction. ∎

## C6. Main Theorem: PROVED (level 2)

Let S be a finite union, Σ two intervals. By translation and A(λS,Σ) = A(S,λΣ) = λA(S,Σ) let |S| = |Σ| = 1. Gap k ≥ ½: (1.1) with g = k, s̄ = ½ gives A ≤ ½(s+s_2s̄/k) ≤ ½. Gap k < ½: C3.5 with C5.3–C5.4 (q ≤ 1000k), C5.5 (q ≥ 1000k). So A(S,Σ) ≤ |S||Σ|/2. For one interval this is the known theorem. The statement for measurable S, with a constant C(ε), is Theorem 5 of round 3 with N = 2; the exchanged roles follow from A(S,Σ) = A(Σ,S). ∎

**Order of the quantifiers.** S, Σ fixed → ε → averaging widths ρ, ρ′ (C3.2, C3.3, T3) → constants C → t ≥ 1. The inequality (FI) contains no t; its only parameters are q, k, d, D.

**Changes with respect to the level 2 file.** K4 for all l, r > 0, with a same-side version (C2.5); K5, K6 become corollaries; T7 is replaced by T7*; criterion (B) and T2 without the alternative |Σ|m(S); one level is enough in the whole range; the numerical part is one inequality (FI) (about 10500 boxes). *Not treated because not needed:* the explicit function f in the second half of K4; the original inequalities of K7 (I did not check them).

**Black boxes used** (allowed by the input files): (F1)–(F4), the one-interval theorem in pointwise form, exact transplantation (Theorem 4 of round 3), Theorem 5 of round 3, (N) (only in A7). From the literature: Harnack, Bernstein, Riesz' rearrangement inequality, the Turán–Nazarov lemma (only in A7).

**What a hostile reader should check first:** C2.3 Step 1 (critical points move towards P) and C2.4; the identity for Z in T7*; the grouping in C3.5; the corner choices in cert_FI.py.
