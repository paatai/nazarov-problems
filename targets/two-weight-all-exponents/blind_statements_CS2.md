Curated by Paata Ivanisvili

# Blind statements for constructor_CS2.md (statements only)

Setting: (T_jf)^ = m_jf̂, m_j bounded, homogeneous of degree 0 on ℝⁿ∖{0}, m_j(−ξ) = conj m_j(ξ). V ⊂ S^{n−1} open, V∩(−V) = ∅, all m_j are C^∞ on V. 𝒮_V: real Schwartz functions f whose Fourier transform is C^∞ with compact support in the cone over V∪(−V) without 0. F = (f,T₁f,…,T_Mf).

**Level 1.**
S1. Let n ≥ 2, T₁ = the Riesz transform R₁ (m₁ = −iξ₁/|ξ|), M ≥ 1 and T₂, …, T_M arbitrary as above, V a neighbourhood of a point where the tangential gradient of m₁ is ≠ 0. Let u = v = |x|^{−a}, n−2 < a < n. Prove or disprove: there are C < ∞ and a measurable real symmetric (M+1)×(M+1) matrix function N, ∫|N|(1+|x|)^{−L}dx < ∞ for some L, with ∫⟨NF,F⟩dx = 0 for all f ∈ 𝒮_V and diag(Cu,−v,0,…,0)+N ≥ 0 a.e.
S2. Let n ≥ 2, T = R₁, 1 < p < ∞, v ≥ 0, v ≢ 0. Prove or disprove: there are u < ∞ and a function Φ(x,z), x ∈ ℝⁿ, z ∈ ℝ², measurable in x, continuous in z, |Φ(x,z)| ≤ c(x)(|z|^{1/2}+|z|^L), ∫c(x)(1+|x|)^{−L}dx < ∞, with ∫Φ(x,f(x),Tf(x))dx = 0 for all real Schwartz f with f̂ ∈ C_c^∞(ℝⁿ∖{0}), and u(x)|s|^p−v(x)|t|^p+Φ(x,s,t) ≥ 0 for all s, t and a.e. x.

**Key lemma (open only after S1, S2 were tried).**
L1. n = 2, ω(φ) = (cos φ, sin φ) ∈ V for φ ∈ I, N as in S1 (only the condition ∫⟨NF,F⟩dx = 0 for f ∈ 𝒮_V). Then for every φ ∈ I the function Σ_{j,k}N_{jk}(x)m_j′(φ)conj(m_k′(φ)), m_j′ = d/dφ m_j(ω(φ)), is a polynomial in x.
