Curated by Paata Ivanisvili

# Statements for a blind check (s-Riesz transform, reflectionless measures; N041, N045, constructor A)

**Setting.** 0<s<d are real numbers, d an integer. K(u)=u|u|^{−s−1}, u∈ℝ^d∖{0}. All measures are non-negative Borel measures on ℝ^d. A locally finite measure ν has *growth s* if sup_{x,r} r^{−s}ν(B(x,r))<∞, and growth s *with constant 1* if ν(B(x,r))≤r^s for all x∈ℝ^d, r>0.
Density: F(x,r)=F_ν(x,r)=r^{−s}∫exp(−|y−x|²/(2r²))dν(y), x∈ℝ^d, r>0.

*Reflectionless.* Let ν have growth s, let φ be a Lipschitz function with support in B(a,ϱ) and ∫φdν=0, and B=B(a,2ϱ). Put
⟨Rν,φ⟩=½∬_{B×B}K(x−y)(φ(x)−φ(y))dν(x)dν(y)+∫φ(x)∫_{ℝ^d∖B}(K(x−y)−K(a−y))dν(y)dν(x).
(Both integrals converge absolutely, and the value does not depend on a and ϱ.) ν is *reflectionless* if ⟨Rν,φ⟩=0 for all such φ.

*Bounded Riesz transform.* R^s_μ is bounded on L²(μ) if the operators f→∫_{|x−y|>ε}K(x−y)f(y)dμ(y) are bounded on L²(μ) uniformly in ε>0.

⟨t⟩ is the fractional part of a real number t. Dimension of a subspace means the linear dimension.

**Theorem 1.** For every ε>0 there are N<∞ and c>0, depending only on ε, s, d, with the following property. Let ν be reflectionless with growth s with constant 1. Let x₀∈ℝ^d, r>0,
A=r∫_{|y−x₀|>Nr}|y−x₀|^{−s−1}dν(y), m=ν(B(x₀,Nr)), and suppose m≤cA^{s+1}r^s. Then there is an affine subspace W⊂ℝ^d with dim W≤s+1 and ν({x∈B(x₀,r): dist(x,W)>εr})≤εm.

**Theorem 2.** For a finite measure μ, a unit vector e and r>0 let M_e(x,r)=r^{−s}∫((y−x)·e/r)²exp(−|y−x|²/(2r²))dμ(y).
(a) ∫M_e(x,r)dμ(x)≤∫F_μ(x,r)dμ(x).
(b) Σ_eM_e=sF_μ+r∂_rF_μ if e runs through an orthonormal basis.
(c) Let μ have growth s with constant 1, 0<a<b, 𝔉=∫_a^b∫F_μ(x,r)dμ(x)dr/r, A_e=∫_a^b∫M_e(x,r)dμ(x)dr/r. Then 0≤A_e≤𝔉, and for every orthonormal basis Σ_eA_e(𝔉−A_e)≥⟨s⟩(1−⟨s⟩)𝔉²−Cμ(ℝ^d)𝔉, where C depends only on s and d.

**Theorem 3.** Let ν≠0 be a reflectionless measure of growth s with ν(tE)=t^sν(E) for all t>0 and all Borel sets E, and suppose F_ν(x,r)≤F_ν(0,1) for all x∈ℝ^d, r>0. Then s is an integer, and ν=c·ℋ^s|_V for an s-dimensional linear subspace V and a constant c>0.

**Theorem 4.** Let k≥1 and N≥2 be integers, let P_1,…,P_N be mutually orthogonal k-dimensional subspaces of ℝ^{Nk}, and for k<s<k+1 let ν=|x|^{s−k}Σ_iℋ^k|_{P_i}.
(a) There is exactly one s∈(k,k+1) for which lim_{ε→0,T→∞}∫_{|x−y|>ε,|y|<T}K(x−y)dν(y)=0 for every x∈supp ν∖{0}. With η=(s−k)/2 it is the solution of ηΓ(½−η)Γ(k/2)=(N−1)Γ(1−η)Γ((k+1)/2).
(b) For this s, lim_{T→∞}∬_{|x|<T,|y|<T}K(x−y)(φ(x)−φ(y))dν(x)dν(y)=0 for every Lipschitz function φ with compact support (for each T the integral converges absolutely).
(c) ν(tE)=t^sν(E), and there is ε₀>0 with F_ν(x,r)≥ε₀r∫_r^∞F_ν(x,ρ)ρ^{−2}dρ for all x∈supp ν, r>0. But sup_{x,r}r^{−s}ν(B(x,r))=∞.

**Theorem 5.** (a) Let ν≠0 have growth s, F=F_ν(x,r), t=r², v=∇log F, C=I+r²∇²log F (d×d matrices; ∇, Δ in the variable x). Then C(x,r) is the covariance matrix, divided by r², of the probability measure proportional to exp(−|y−x|²/(2r²))dν(y), and t∂_tC=½tΔC+t(v·∇)C+C²−C.
(b) Let ν be a random measure such that almost surely 0∈supp ν and ν has growth s with constant 1, and E|log ν(B(0,1))|⁴<∞. Suppose that for every λ>0 the measure E→λ^{−s}ν(λE) has the same law as ν, and that
E∫h(ν,y)dν(y)=E∫h(ν−y,−y)dν(y) for all Borel functions h≥0, where ν−y is the image of ν under z→z−y.
For t=r²>0 and a function Ψ(ν,x) put ⟨Ψ⟩=E∫Ψ(ν,x)(2πt)^{−d/2}exp(−|x|²/(2t))dx. Then ⟨tr C⟩=s and ⟨C⟩=⟨C²⟩ (C=C(x,r) as in (a), C² the matrix square) for every r>0.

**Theorem 6.** Let μ be a finite measure without atoms such that R^s_μ is bounded on L²(μ), and suppose limsup_{r→0}r^{−s}μ(B(x,r))>0 on a set of positive μ-measure. Then there is a reflectionless measure ν≠0 of growth s with F_ν(x,r)≤F_ν(0,1) for all x∈ℝ^d, r>0.
*Corollary.* Let s∉ℤ. If there is no reflectionless measure ν≠0 of growth s with F_ν(x,r)≤F_ν(0,1) for all x∈ℝ^d, r>0, then for every ℋ^s-measurable set E⊂ℝ^d with 0<ℋ^s(E)<∞ the operator R^s_{ℋ^s|E} is not bounded on L²(ℋ^s|E).

**Task.** Decide whether the claims are true, and prove or refute them independently.
