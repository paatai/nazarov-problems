Curated by Paata Ivanisvili

# Statements for a blind reconstruction (dilation-self-improvement-3, N104)

**Setting.** |·| is length, volume or the Euclidean norm. A convex body is a compact convex set with interior points. For a Borel set A in a convex body K and 0 < δ < 1 let A_δ = {x ∈ A : |[x,y]∖A| ≤ δ|x−y| for all y ∈ K}. A cap of K is a set {x ∈ K : g(x) ≤ z}, g affine. Γ ⊂ R^n is an open convex cone with vertex 0 (Γ = R^n is allowed), μ = p dx ≠ 0 with p ≥ 0, p ∈ L¹_loc(Γ), and μ(rE) = r^αμ(E) for r > 0, E ⊂ Γ, with some α > 0 ("homogeneous of degree α"). μ_{k,m} = μ^{⊗k}⊗Leb_m on Γ^k×R^m, μ_m = μ_{1,m}.
(D) with δ_0: μ_m(A) ≥ μ_m(A_{δ_0})^{δ_0}μ_m(K)^{1−δ_0} for all m ≥ 0, convex bodies K ⊂ Γ×R^m, A ⊂ K.
(D*): there are δ_0, δ' ∈ (0,1), c_N ∈ (0,1], c_N^{1/N} → 1, with μ_{k,m}(A) ≥ c_Nμ_{k,m}(A_{δ_0})^{δ'}μ_{k,m}(K)^{1−δ'}, N = kn+m, for all k ≥ 1, m ≥ 0, convex bodies K ⊂ Γ^k×R^m, A ⊂ K.
(S): μ(A)^{1/α} ≥ δμ(A_δ)^{1/α}+(1−δ)μ(K)^{1/α} for all convex bodies K ⊂ Γ, δ ∈ (0,1), A ⊂ K with μ(A_δ) > 0.
"For caps" means: only for sets A that are caps of K.

**What may be quoted.** (1.2) μ(A) ≥ μ(A_δ)^δμ(K)^{1−δ} for log-concave measures μ and all δ (Nazarov, Sodin, Volberg), but only in Theorems 2, 3, 4, not in Theorem 1. The localization theorem of Fradelizi and Guédon (extreme points of the set of s-concave probability measures on K with one linear constraint) in Theorem 3. In the proof of Theorem 1 no form of the Brunn–Minkowski inequality and no known form of (S) may be quoted, also not for volume.

**Theorem 1.** If (D) holds for one δ_0 and for caps, or if (D*) holds for caps, then (S) holds. (For p = 1, α = n: the sharp inequality |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n} in R^n follows from |A| ≥ c_N|A_{δ_0}|^{δ'}|K|^{1−δ'} for caps of convex bodies in all R^N.)

**Theorem 2.** Let p be positive and twice differentiable on Γ, and let (S) hold for one δ and for caps. Then p is log-concave, and (D), (D*) hold for all A, all δ_0 = δ', with c_N = 1.
**Theorem 2'.** Let p ∈ L¹_loc(Γ), and let (S) hold for one δ and for caps. Then p has a log-concave version.

**Theorem 3.** Let n ≥ 2, d > 0, μ^ε = |x|^d dx on Γ_ε = {x ∈ R^n : x_1 > |x|cos ε}, α = n+d. For every ε ∈ (0,π/2) and every δ (S) is false for μ^ε, already for caps. But:
(a) μ^ε_{k,m}(A) ≥ (cos ε)^{dk}μ^ε_{k,m}(A_δ)^δμ^ε_{k,m}(K)^{1−δ} for all k, m, K, A, δ;
(b) if ε ≤ (250(1+d))^{−1}M^{−1/2}, then μ^ε_m(A) ≥ μ^ε_m(A_δ)^δμ^ε_m(K)^{1−δ} for all m with n+m ≤ M, all K, A, δ;
(c) if ε ≤ min(0.16,(1000d)^{−1/2}), then μ^ε_m(A)/μ^ε_m(K) ≥ 1−δt−10t², t = 1−μ^ε_m(A_δ)/μ^ε_m(K), for all m, K, A, δ;
(d) let 0 < δ < 1, G : (0,1] → [0,1], sup{G(r)r^{−δ} : 0 < r ≤ 1−τ} < 1 for every τ ∈ (0,1), and G(1−t) ≤ 1−δt−10t² for small t > 0 (for example G(r) = r^{δ'}, δ' > δ); if ε is small enough, μ^ε_m(A)/μ^ε_m(K) ≥ G(μ^ε_m(A_δ)/μ^ε_m(K)) for all m, K, and all A with μ^ε_m(A_δ) > 0.
(e) e^{−x}dx on (0,∞) satisfies (D) for all δ_0, but (S) is false for it, for every α > 0 and every δ.

**Theorem 4.** Let Ω ⊂ R^n be open and convex, p ∈ L¹_loc(Ω), p ≥ 0, μ = p dx ≠ 0 (not necessarily homogeneous). Equivalent are: (i) p has a log-concave version; (ii) (D) with Ω in place of Γ, for all δ_0 and all A; (iii) the same for one δ_0 and for caps; (iv) (D*) with Ω in place of Γ, for caps. If Ω is a cone and μ is homogeneous of degree α, also: (v) (S) for all μ_m, with the exponents 1/(α+m).

**Proposition 3.** In Theorem 3 let N = n+m. There are c_d, C_d, ε_2(d) > 0 such that for ε ≤ ε_2(d) the inequality μ^ε_m(A) ≥ μ^ε_m(A_δ)^δμ^ε_m(K)^{1−δ} is true for all K, A, δ if N ≤ c_dε^{−2}, and false for every δ, for suitable K and caps A, if N ≥ C_dε^{−2}log²(1/ε).
