Curated by Paata Ivanisvili

# N132 (union of two spectra): one-sided layers at any number of scales are harmless

**Status (29 December 2026, 23:12 PT).** Own result of this search, found after the final version of `report.md` and not contained in it. A second reader derived every step again and closed three small gaps; the coordinator followed the repaired proof. It does not settle N132. Not audited by the project.

**Setting.** A, B ⊂ ℤ finite and disjoint, R ≥ 1, and every k ≠ 0 has at most R representations a−a′ with a, a′ ∈ A, and at most R with elements of B. Let γ_1, …, γ_N be orthonormal in L²(𝕋) with spectrum in A∪B, and g = N^{−1}Σ_iP_Aγ_i·conj(P_Bγ_i). N132 is equivalent to a bound −Re∫_Eg ≤ (1−δ)m/2 for all E with μ(E) = m ≤ ½ and N ≥ N_0, where δ > 0 and N_0 depend on R and m only (sheet N132, item (xix)). For λ ∈ A∪B put v_λ = N^{−1/2}(γ̂_i(λ))_i ∈ ℂ^N, F = Σ_{a∈A}v_ae(ax), H = −Σ_{b∈B}v_be(bx). Then −g = ⟨F,H⟩, and Σ_λv_λ⊗v_λ* = I/N, that is (1) Σ_λ|⟨w,v_λ⟩|² = |w|²/N for w ∈ ℂ^N, Σ_λ|v_λ|² = 1.

**Proposition S.** *Let Q_1+…+Q_L = I be orthogonal projections of ℂ^N and K ≥ 0. Suppose that for every l there is a side of 0 such that every k on this side has at most K representations k = a−b, a ∈ A, b ∈ B, with ⟨Q_lv_a,v_b⟩ ≠ 0. Then for every measurable E ⊂ 𝕋 with μ(E) = m ∈ (0,1)*
 −Re∫_Eg ≤ sin(πm)/(2π)+(m/2)^{1/2}(RL/N)^{1/2}+2m^{1/2}(KL/N)^{1/2}.
*The main term sin(πm)/(2π) < m/2 is best possible, already for L = 1, K = 0.*

So grids whose labels are on one side of 0 do no harm, at any number L of scales and on both sides of 0, if their layers are orthogonal in the multiplicity space ℂ^N and L is small compared with N. The proposition splits ℂ^N and not the sets A, B. When such a splitting exists is open.

*Proof. Step 1 (norms).* Let w_l = ⟨Q_lF,Q_lH⟩, so −g = Σ_lw_l; π_l = Σ_a|Q_lv_a|², π′_l = Σ_b|Q_lv_b|², so Σ_l(π_l+π′_l) = 1. Write |Q_lF|² = π_l+e_l, |Q_lH|² = π′_l+e′_l. The coefficient of e_l at k ≠ 0 is a sum of at most R numbers ⟨Q_lv_a,v_{a′}⟩, so by (1) ‖e_l‖₂² ≤ RΣ_{a,a′}|⟨Q_lv_a,v_{a′}⟩|² ≤ Rπ_l/N, and ‖e′_l‖₂² ≤ Rπ′_l/N. Let w_l⁻ be the part of w_l with the frequencies on the side of the hypothesis, w_l⁺ = w_l−w_l⁻ (0 is not a frequency, since A∩B = ∅). In the same way ‖w_l⁻‖₂² ≤ Kπ_l/N.

*Step 2 (an extremal function for an arc).* Let I be the arc |x| ≤ m/2, s_k = χ̂_I(k) = sin(πkm)/(πk), ω = Σ_{j∈ℤ}s_{|j|+1}e(jx), κ = e(−x)ω. For n ≤ −1 κ̂(n) = s_{|n|} = χ̂_I(n), so χ_I−κ ∈ H². *ω > 0 almost everywhere:* for 0 < r < 1 let G_r(t,x) = Σ_jr^{|j|}cos(2π(|j|+1)t)e(jx). The Poisson means of ω are ∫_IG_r(t,x)dt, and ∫_𝕋G_r(t,x)dt = 0. For r → 1 G_r → G = sin²(2πt)/(cos2πt−cos2πx), uniformly where |cos2πt−cos2πx| ≥ ε. For x outside I ω(x) = ∫_IG dt > 0; for x inside I ω(x) = −∫_{𝕋∖I}G dt > 0. Hence ‖κ‖₁ = ω̂(0) = sin(πm)/π. And ‖κ‖₂² = Σ_js_{|j|+1}² ≤ ‖χ_I‖₂² = m.

*Step 3 (an arbitrary set).* Let u be the Poisson extension of χ_E, f = u+iũ with f(0) = m, and let Φ map the strip 0 < Re < 1 conformally onto the disc, Φ(m) = 0. θ = Φ∘f is an inner function with θ(0) = 0, because Re f ∈ {0,1} and ũ is finite almost everywhere on 𝕋. The image of the line Re = 1 is an arc of length m (harmonic measure seen from m); rotate it to I, so E = θ^{−1}(I). θ preserves μ, so κ_E := κ∘θ has the norms of κ, and χ_E−κ_E ∈ H². So ∫_Ew = ∫wκ_E for w ∈ L² with positive frequencies only; for negative frequencies take the complex conjugate of κ_E.

*Step 4 (sum).* Let κ_l be κ_E or its conjugate, according to the side of w_l⁺. Then ∫_Ew_l = ∫w_lκ_l+∫w_l⁻(χ_E−κ_l). With t = (π′_l/π_l)^{1/2}, |w_l| ≤ ½(t|Q_lF|²+|Q_lH|²/t) = (π_lπ′_l)^{1/2}+½(te_l+e′_l/t) (w_l = 0 if π_l or π′_l is 0). So
 |∫_Ew_l| ≤ (π_lπ′_l)^{1/2}sin(πm)/π+½m^{1/2}(R/N)^{1/2}(π_l^{1/2}+π′_l^{1/2})+2m^{1/2}(Kπ_l/N)^{1/2}.
Sum over l: Σ(π_lπ′_l)^{1/2} ≤ ½, Σ(π_l^{1/2}+π′_l^{1/2}) ≤ (2L)^{1/2}, Σπ_l^{1/2} ≤ L^{1/2}. ∎

*The main term is attained:* let {a_i} be a Sidon set, k ≥ 1, a_i−a_j ≠ k for all i, j, and γ_i = 2^{−1/2}(e(a_ix)−e((a_i−k)x)). Then −g = ½e(kx), and E = {cos2πkx > cosπm} gives exactly sin(πm)/(2π).

**What is open.** (1) Layers that are partly correlated. The first case: A_1 < B_1 < A_2 < B_2 finite, A = A_1∪A_2, B = B_1∪B_2, R bounded, N → ∞: is −Re∫_Eg ≤ sin(πm)/(2π)+o(1)? (2) The full problem is this question for A_1 < B_1 < … < A_J < B_J with a bound (1−δ)m/2, δ and N_0 independent of J. In computations with the order and the pointwise relations of F and H only (no sparse sets), levels of at least 0.64, 0.78, 0.88 and 0.98 times m/2 occur for J = 1, 2, 4, 32 (m = ½); so the order alone cannot give a bound that is uniform in J.
