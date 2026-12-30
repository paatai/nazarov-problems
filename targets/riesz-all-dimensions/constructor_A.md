Curated by Paata Ivanisvili

# The s-Riesz transform in all dimensions: N041, N045, N050, N058 for the pairs (s,d) that are still open

Constructor A. Started Tuesday 29 December 2026, 11:32 PT. First status version: Tuesday 29 December 2026, 17:45 PT; this version 18:40 PT.

**Status: OBSTRUCTION (with rigorous partial results for all pairs).** No new pair (s,d) of N041, N045, N050, N058 is settled. Proved for all 0<s<d: where a reflectionless measure is light compared with its environment, its support is close to an affine subspace of dimension ≤⌊s+1⌋ (Theorem 1); a "directional inequality", which measures the distance of s from the integers (Theorem 2);
a reflectionless cone with maximal density at its vertex is a plane, and s is an integer (Theorem 3); an exact non-polynomial identity for covariance matrices (Theorem 5); N045 for non-integer s follows, in every dimension, from one statement (MD): the density of a reflectionless measure has no maximum over all balls (Theorem 6). Theorem 3 is (MD) for homogeneous measures.
Also proved: an example that limits proofs by compactness (Theorem 4): for every k≥1, N≥2 there is s∈(k,k+1) and a non-flat homogeneous measure of degree s on N orthogonal k-planes whose s-Riesz transform vanishes on the support; only the growth bound at small balls fails. So the missing lemma (Section 5) has to use the growth bound at typical points and small scales.

Notation: K(u)=u|u|^{-s-1}, F(x,r)=r^{-s}∫exp(-|y-x|²/(2r²))dν(y) (density), δ=d-s, ⟨s⟩ = fractional part of s. A locally finite measure ν with ν(B(x,r))≤r^s for all balls is *reflectionless* if
⟨Rν,φ⟩:=½∬K(x-y)(φ(x)-φ(y))dν(x)dν(y)=0 for all Lipschitz φ with compact support and ∫φdν=0 (the part with far y is read as in (1.1) below). This is what one gets as a weak limit when the Riesz transform is bounded and its oscillation tends to 0.

## 1. Claims

> **Theorem 1 (light parts are flat; all 0<s<d).** For every ε>0 there are N, c>0 (depending on ε,s,d) such that the following holds. Let ν be reflectionless with ν(B(x,r))≤r^s for all balls. Let x₀∈ℝ^d, r>0, A=r∫_{|y-x₀|>Nr}|y-x₀|^{-s-1}dν(y), m=ν(B(x₀,Nr)) and suppose m≤cA^{s+1}r^s.
> Then there is an affine subspace W with dim W≤s+1 and ν({x∈B(x₀,r): dist(x,W)>εr})≤εm.
>
> **Theorem 2 (directional inequality; all 0<s<d).** For a finite measure μ, a unit vector e and r>0 let M_e(x,r)=r^{-s}∫((y-x)·e/r)²exp(-|y-x|²/(2r²))dμ(y). Then ∫M_e(x,r)dμ(x)≤∫F(x,r)dμ(x), and Σ_eM_e=sF+r∂_rF for orthonormal bases. If μ has growth 1, 0<a<b, 𝔉=∫_a^b∫F dμ dr/r, A_e=∫_a^b∫M_e dμ dr/r,
> then 0≤A_e≤𝔉 and Σ_eA_e(𝔉-A_e)≥⟨s⟩(1-⟨s⟩)𝔉²-Cμ(ℝ^d)𝔉.
>
> **Theorem 3 (cones with maximal density at the vertex; all 0<s<d).** Let ν≠0 be reflectionless and homogeneous of degree s (ν(tE)=t^sν(E)), with F(x,r)≤F(0,1) for all x∈ℝ^d, r>0. Then s is an integer and ν is a multiple of ℋ^s on an s-dimensional linear subspace.
>
> **Theorem 4 (sharpness of the growth bound).** Let k≥1, N≥2 be integers and P_1,…,P_N mutually orthogonal k-dimensional subspaces of ℝ^{Nk}. There is exactly one s∈(k,k+1) such that ν=|x|^{s-k}Σ_iℋ^k|_{P_i} satisfies R^sν(x)=0 (principal value) at every x∈supp ν, x≠0; it is
> given by ηΓ(½-η)Γ(k/2)=(N-1)Γ(1-η)Γ((k+1)/2), η=(s-k)/2. This ν is homogeneous of degree s, ν(B(0,r))=Cr^s, it is reflectionless in the weak sense, not flat, s∉ℤ, and F(x,r)≥ε₀r∫_r^∞F(x,ρ)dρ/ρ² on its support. (It has F(x,r)≈(|x|/r)^{s-k}, r<|x|, so ν(B(x,r))≤Cr^s fails for x≠0.)
>
> **Theorem 5 (covariance identity).** Let C_r(x)=I+r²∇²log F(x,r) (the covariance matrix, divided by r², of the probability measure proportional to exp(-|y-x|²/(2r²))dν(y)). With t=r², v=∇log F: t∂_tC=½tΔC+t v·∇C+C²-C. For a random measure whose law is invariant under dilations and under change of the base point (precise statement in 3.5),
> E tr C=s and E C=E C², where x has the density F(x,r).

> **Theorem 6 (reduction of N045; all 0<s<d).** If μ is a finite measure without atoms, R^s_μ is bounded on L²(μ) and limsup_{r→0}r^{-s}μ(B(x,r))>0 on a set of positive measure (for example ℋ^s|_E, 0<ℋ^s(E)<∞), then there is a reflectionless measure ν≠0 of growth s with F_ν(x,r)≤F_ν(0,1) for all x, r. So for s∉ℤ N045 follows from
> **(MD)**: *no reflectionless ν≠0 has a density F_ν with a maximum over all (x,r).*

## 2. Ledger

* Theorem 1 [proved]. Theorem 2 [proved]. Theorem 3 [proved]. Theorem 4 [proved; also checked by numerical integration]. Theorem 5 [proved]. Theorem 6 [proved].
* N045 for s∉ℤ [conditional on (MD)]. (MD) itself [open; proved for homogeneous measures, Theorem 3; known for s<1 and d-1<s<d].
* Reduction to the random version (ML) of Section 5 [conditional on the propagation step (P), not proved].
* Three-point method in all dimensions at once (d=∞): dual objects, so failure of the method, at s=24, 30, 40; nothing above the numerical tolerance for s≤18 [numerical, code_A/dual_all_d.py, dual_all_d_output.txt]. So its limit for all dimensions at once lies between 14 (proved) and 24. Four-point functions without a link to three-point functions: no gain [numerical, code_A/fourpt.py].
* Positivity of the entropy pairing (idea I8) on self-similar sets in dimensions 1-3 [numerical, code_A/entropy_*.c]; in general open.
* Ideas I1, I3 [failed]. Idea I2 [heuristic].

## 3. Proofs

**3.0 Conventions.** For φ Lipschitz with supp φ⊂B(a,ϱ) and ∫φdν=0, with B=B(a,2ϱ),
(1.1) ⟨Rν,φ⟩=½∬_{B×B}K(x-y)(φ(x)-φ(y))dν dν+∫φ(x)∫_{B^c}(K(x-y)-K(a-y))dν(y)dν(x).
Both integrals converge absolutely if ν(B(x,r))≤r^s, because ∫_{|x-y|<τ}|x-y|^{1-s}dν(y)≤C_sτ and ∫_{|y-a|>2ϱ}|y-a|^{-s-1}dν≤C_s/ϱ. The value does not change if B is replaced by a larger ball or a is moved (Fubini and ∫φ=0).

**3.1 Proof of Theorem 1.** By translation and dilation (ν→r^{-s}ν(r·)) let x₀=0, r=1. Let N≥6. Then A=∫_{|y|>N}|y|^{-s-1}dν≤C_s/N≤1 (N large); we may assume A>0. Put E(x)=∫_{|y|>N}(K(x-y)-K(-y))dν(y). For |x|≤3
E(x)=A(I-(s+1)G)x+O(A/N), G=A^{-1}∫_{|y|>N}ŷ⊗ŷ|y|^{-s-1}dν(y), ŷ=y/|y|; G≥0, tr G=1,
since D K(-y)=(I-(s+1)ŷ⊗ŷ)|y|^{-s-1} and |D²K(x-y)|≤C|y|^{-s-2}.

*Good points.* Let 0<θ<t<1/2, D=2^{2d}. Call x∈supp ν∩B(0,1) good if ν(B(x,2ρ))≤Dν(B(x,ρ)) for some ρ∈[θ,t]. If x is not good, then ν(B(x,θ))≤(2θ/t)^{2d}m, because B(x,2t)⊂B(0,N). A maximal θ-separated set of points that are not good has at most C_dθ^{-d} elements, so
the points that are not good have ν-measure ≤C_dt^{-2d}θ^dm. This is ≤εm if θ≤θ(ε,t,d).

*Averages at a good point.* Let x be good with the radius ρ, η(u)=min(1,(2-u)_+), φ_x=η(|·-x|/ρ)/∫η(|·-x|/ρ)dν. Then ∫φ_xdν=1, 0≤φ_x≤1/ν(B(x,ρ)), Lip φ_x≤1/(ρν(B(x,ρ))), supp φ_x⊂B(x,2ρ). Let I_x=½∬_{B(0,N)²}K(y-z)(φ_x(y)-φ_x(z))dν dν. For 0<τ≤θ
|I_x|≤ν(B(x,ρ))^{-1}∫_{B(x,2ρ)}[ρ^{-1}∫_{|y-z|<τ}|y-z|^{1-s}dν(z)+∫_{B(0,N)∩{|y-z|≥τ}}|y-z|^{-s}dν(z)]dν(y)≤D(C_sτ/θ+τ^{-s}m).
Take τ=κAθ and use m≤cA^{s+1}: |I_x|≤D(C_sκ+c(κθ)^{-s})A. So |I_x|≤κ₁A with κ₁ as small as we like (first κ small, then c small).

*Comparison of two good points.* For good x,x' apply (1.1) with the ball B(0,N) to φ=φ_x-φ_{x'}: 0=I_x-I_{x'}+∫φE dν. As |∫φ_x(y)y dν(y)-x|≤2t, we get
|(I-(s+1)G)(x-x')|≤κ₂:=C(κ₁+t+1/N), C=C(s,d).

*The subspace.* Let e_i, g_i be the eigenvectors and eigenvalues of G and W₀=span{e_i: |1-(s+1)g_i|<√κ₂}. For these i we have g_i>(1-√κ₂)/(s+1), and Σg_i=1, so dim W₀≤(s+1)/(1-√κ₂); hence dim W₀≤s+1 if κ₂ is small enough (depending on s). For the other i, |(x-x')·e_i|≤√κ₂. So all good points lie within √(dκ₂)≤ε of W=x'+W₀,
where x' is one fixed good point (if there is no good point, there is nothing to prove). The order of choice is t, N, κ, θ, c. ∎

*Remarks.* (a) *Measures with bounded Riesz transform.* Let μ be a finite measure of growth 1 and R_μ bounded on L²(μ). Then ⟨Rμ,φ⟩=∫φh dμ for ∫φdμ=0 with a function h∈L²(μ) (a weak limit of R_{μ,ε}1), and for μ-almost every x₀ the mean of |h-h(x₀)| over B(x₀,Nr) tends to 0 as r→0. For good points with μ(B(x,ρ))≥θ₁m the averages of h with the weight φ_x differ from h(x₀)
by at most θ₁^{-1} times this mean; the other good points have measure ≤C_dθ^{-d}θ₁m≤εm. Hence: for μ-almost every x₀ and all ε,A₀>0 there is r₀>0 such that the conclusion of Theorem 1 (with 3ε instead of ε) holds for μ, x₀ and all r<r₀ with A≥A₀ and m≤cA₀^{s+1}r^s.
(b) W₀ is the approximate null space of the tidal tensor I-(s+1)G of the far masses. If it is {0} (the generic case), the light part is concentrated near one point: a droplet of radius ≪r. (c) If d-s>1, tr(I-(s+1)G)=d-s-1>0: the far masses pull the light part apart in at least one direction.

**3.2 Proof of Theorem 2.** Let G_r(x)=exp(-|x|²/(2r²)). As ∂_e²G_1=((x·e)²-1)G_1, we have M_e-F=r²∂_e²F(·,r). Also G_r=c_{d,r}G_{r/√2}*G_{r/√2} with c_{d,r}>0, so
∫∂_e²F(x,r)dμ(x)=r^{-s}∬∂_e²G_r(x-y)dμdμ=-c_{d,r}r^{-s}∫_{ℝ^d}|∂_e(G_{r/√2}*μ)(z)|²dz≤0.
This is the first claim. (Equality for one r means that G_{r/√2}*μ does not depend on z·e, so μ=0; for measures that are only locally finite the corresponding averaged statement has equality exactly for invariance under translations along e.) Differentiation of r^{-s}∫exp(-|y-x|²/(2r²))dμ gives r∂_rF=-sF+Σ_eM_e.
Integrate over [a,b] with dr/r and over μ: Σ_eA_e=s𝔉+∫(F(x,b)-F(x,a))dμ=s𝔉+O(μ(ℝ^d)). Put α_e=A_e/𝔉∈[0,1] and σ=Σα_e, |σ-s|≤Cμ(ℝ^d)/𝔉. The function Σα_e(1-α_e) is concave, so its minimum on {α∈[0,1]^d, Σα_e=σ} is attained at a vertex, where at most one α_e is not 0 or 1; the minimum is
⟨σ⟩(1-⟨σ⟩). The function σ→⟨σ⟩(1-⟨σ⟩) is Lipschitz with constant 1. ∎

*Meaning.* 1-α_e measures the roughness of the measure in the direction e, α_e its spread. In a scale-invariant setting the correlation of the pieces R_ρ, R_{ρ'} (scales ρ≪ρ') of the Riesz transform is asymptotic to (ρ/ρ')·𝔉²Σα_e(1-α_e) if the scales are asymptotically independent; so for s∉ℤ these correlations have a positive tail of a fixed size.

**3.3 Proof of Theorem 3.** Put Θ=F(0,1)=F(0,r). *Decay.* F(·,1) has its maximum at 0, so ∇F(0,1)=0; by homogeneity F(x,r)=F(x/r,1), hence |Θ-F(x,r)|≤C|x|²/r² and |∇F(x,r)|≤C|x|/r² for r≥|x|. So
U(x)=∫_0^∞(Θ-F(x,r))dr≥0 converges, U(λx)=λU(x), and U is a locally uniform limit of the smooth functions U_a(x)=∫_a^∞(Θ-F(x,r))dr, 0≤U-U_a≤Θa. From U_a(λx)=λU_{a/λ}(x),
(3.1) U_a(x)=x·∇U_a(x)-a(Θ-F(x,a)).
*Use of the equation.* -∫_a^T∇F(x,r)dr=∫K_{a,T}(x-y)dν(y), K_{a,T}(u)=u∫_a^Tr^{-s-2}exp(-|u|²/(2r²))dr, and K_{a,T}(u)→c₀K(u), c₀>0, |K_{a,T}|≤c₀|K|. Let φ be Lipschitz with compact support and ∫φdν=0. By antisymmetry ∫φ∇U_adν=lim_T½∬K_{a,T}(x-y)(φ(x)-φ(y))dνdν, and as a→0 this tends to c₀⟨Rν,φ⟩=0
(dominated convergence near the diagonal; for the tail use |∇F(x,r)|≤C|x|/r²). For one φ₀ with ∫φ₀dν=1 the limit b=lim_{a→0}∫φ₀∇U_adν exists for the same reasons; hence lim_{a→0}∫φ∇U_adν=b∫φdν for all Lipschitz φ with compact support. Take the components of xψ(x), ψ Lipschitz with compact support, in (3.1): ∫Uψdν=∫b·x ψ(x)dν(x) for all ψ. So U(x)=b·x on supp ν.
Now ∇F(0,1)=0 means ∫y exp(-|y|²/2)dν(y)=0, so ∫b·y exp(-|y|²/2)dν=0; as b·y=U(y)≥0 on supp ν, U=0 on supp ν. Since Θ-F(x,r)≥0 is continuous in r,
(3.2) F(x,r)=Θ for all x∈supp ν and all r>0.
*Conclusion.* Let γ be the probability measure Θ^{-1}exp(-|y|²/2)dν(y) and x∈supp ν. For t>0 also tx∈supp ν, and (3.2) at (tx,1) reads ∫exp(t x·y)dγ(y)=exp(t²|x|²/2). Both sides are analytic in t; the coefficients of t² give ∫(x·y)²dγ(y)=|x|². Let M=∫y⊗y dγ. The maximum of F(·,1) at 0 gives D²F(0,1)=Θ(M-I)≤0, so M≤I, and
⟨Mx,x⟩=|x|² gives Mx=x. So supp ν⊂V:=ker(I-M), M=I on V and M=0 on V^⊥. Hence dim V=tr M=s, by the identity Σ_eM_e=sF+r∂_rF of Theorem 2 at x=0 and ∂_rF(0,r)=0; so s∈ℤ. By (3.2) and the uniqueness theorem for Laplace transforms ν(B(x,r))=c r^s for all x∈supp ν, r>0. By differentiation ν=c'ℋ^s|_S, S=supp ν⊂V, c'ℋ^s(V∩B(x,r))=c r^s,
and therefore ℋ^s(S∩B(0,r))=ℋ^s(V∩B(0,r)) for all r, S=V. ∎

**3.4 Proof of Theorem 4.** Let P be one of the planes, x∈P, x≠0, η=(s-k)/2∈(0,½).

*Force of the own plane.* For a,b<k, a+b>k the composition formula is ∫_P|x-y|^{-a}|y|^{-b}dy=C(a,b)|x|^{k-a-b}, C(a,b)=π^{k/2}γ(a)γ(b)γ(2k-a-b), γ(t)=Γ((k-t)/2)/Γ(t/2). Taking the gradient,
(3.3) ∫_P(x-y)|x-y|^{-a-2}|y|^{-b}dy=((a+b-k)/a)C(a,b)|x|^{k-a-b-2}x.
The left side, read as lim_{ε→0,T→∞}∫_{|x-y|>ε,|y|<T}, converges for a<k, b<k, a+b>k-2 (near x the odd part of the integrand cancels, and near ∞ the leading term is odd in y), locally uniformly for complex a,b, so it is analytic there (a≠0) and (3.3) holds in this larger domain. Take a=s-1, b=k-s, so a+b-k=-1. With
Γ(-½)=-2√π, Γ((k-s)/2)=Γ(-η)=-Γ(1-η)/η, (s-1)Γ((s-1)/2)=2Γ((s+1)/2) we obtain the own force
R_own(x)=-ηπ^{(k+1)/2}Γ(½-η)Γ(s/2)/[Γ(1-η)Γ((k+1)/2)Γ((s+1)/2)]·x/|x|.
(For k=1, s-1=2η>0, so a≠0 always.)

*Force of another plane P'.* For y∈P' |x-y|²=|x|²+|y|², and the part of the integrand that is odd in y vanishes:
∫_{P'}(x-y)(|x|²+|y|²)^{-(s+1)/2}|y|^{s-k}dy=x·(2π^{k/2}/Γ(k/2))∫_0^∞(|x|²+ϱ²)^{-(s+1)/2}ϱ^{s-1}dϱ=[π^{(k+1)/2}Γ(s/2)/(Γ(k/2)Γ((s+1)/2))]·x/|x|.
The sum over the N-1 other planes and the own plane is 0 if and only if g(η):=ηΓ(½-η)Γ(k/2)/(Γ(1-η)Γ((k+1)/2))=N-1. The function g is continuous on (0,½), g(0+)=0, g(½-)=∞, and (log g)'=1/η-ψ(½-η)+ψ(1-η)>0 because the digamma function ψ increases. So there is exactly one solution.

*Weak form.* For 0<ε<|x|/2 the truncated force R_ε(x)=∫_{|x-y|>ε}K(x-y)dν(y) differs from R(x)=0 by at most C|x|^{s-k-1}∫_{|y-x|<ε,y∈P}|x-y|^{1-s}dy≤C(ε/|x|)^{k+1-s}, and for ε≥|x|/2 it is bounded by scaling. So |R_ε|≤C and R_ε→0 on supp ν∖{0}. For Lipschitz φ with compact support, ∬_{|x-y|>ε}K(x-y)(φ(x)-φ(y))dνdν=2∫φR_εdν→0
(tails: symmetric truncation in |y|<T), and the left side converges to 2⟨Rν,φ⟩, because ∫_{|x-y|<1}|x-y|^{1-s}dν(y)≤C(1+|x|)^{s-k}. So ν is reflectionless in the weak sense, with constant 0.

*Densities.* ν is homogeneous of degree k+(s-k)=s. For x∈P, F(x,r)≈(1+|x|/r)^{s-k} (above and below), and r∫_r^∞F(x,ρ)dρ/ρ²≤C(1+|x|/r)^{s-k}, because the integrand is at most C(1+|x|/r)^{s-k}ρ^{-2}. So F(x,r)≥ε₀r∫_r^∞F(x,ρ)dρ/ρ². ∎

*Numbers* (program code_A/cones_orthogonal_planes.py): k=1,N=2: s=1.425052…; k=2,N=2: s=2.550554…; k=3,N=2: s=3.616510…; k=40,N=2: s=40.879301…. Direct integration for k=1, N=2: own force -2.477044, force of the other line +2.477045.

**3.5 Proof of Theorem 5.** *The equation.* F_t=½ΔF+(δ/2t)F for t=r², so ℓ=log F satisfies ℓ_t=½(Δℓ+|v|²)+δ/(2t), v=∇ℓ. Taking second derivatives, H=∇²ℓ satisfies H_t=½ΔH+v·∇H+H². As C=I+tH,
tC_t=tH+t²H_t=(C-I)+½tΔC+t v·∇C+(C-I)²=½tΔC+t v·∇C+C²-C.
*Random measures.* Let ν be a random locally finite measure with 0∈supp ν, ν(B(x,r))≤r^s, E|log ν(B(0,1))|⁴<∞, such that (i) λ^{-s}ν(λ·) has the law of ν for λ>0; (ii) E∫h(ν,y)dν(y)=E∫h(ν-y,-y)dν(y) for all Borel h≥0, where ν-y is the measure translated by -y (mass transport). (Weak limits of finite measures, seen from random points and random scales, have the properties (i) and (ii).)
Let g_t(x)=(2πt)^{-d/2}exp(-|x|²/(2t)), and for a translation covariant Ψ(ν,x) put ⟨Ψ⟩=E∫Ψ(ν,x)g_t(x)dx. By (ii) this is the average of Ψ with the density F(x,r)dx (per unit mass of ν).
(3.4) ⟨div J+v·J⟩=0 for covariant vector fields J(ν,x) (with integrable terms).
Indeed F^{-1}div(FJ)=div J+v·J, and F(x)=r^{-s}∫G_r(x-y)dν(y); exchanging the roles of 0 and y by (ii) gives E∫g_tF^{-1}div(FJ)dx=E∫(J·∇g_t+g_tdiv J)dx=0.
By (i), E∫g_tC_rdx does not depend on t. Differentiate, with ∂_tg_t=½Δg_t: 0=⟨½tΔC+tC_t⟩=⟨t(ΔC+v·∇C)+C²-C⟩=⟨C²-C⟩ by (3.4) with J=∇C_{ij}. In the same way E∫g_tℓdx is constant: 0=⟨½tΔℓ+tℓ_t⟩=⟨tΔℓ+½t|v|²+δ/2⟩, and ⟨|v|²⟩=-⟨Δℓ⟩ by (3.4), so ⟨tΔℓ⟩=-δ and ⟨tr C⟩=d-δ=s.
Integrability: |ℓ|, |v|, C and their derivatives of order ≤2 at (x,r) are bounded by a power of 1+|x|/r+|log ν(B(0,r))r^{-s}|, because the moments of order ≤4 of (y-x)/r under exp(-|y-x|²/(2r²))dν(y)/∫ are bounded in this way. ∎

**3.6 Theorem 6 and its proof (reduction of N045 to one statement; all 0<s<d).**

> **Theorem 6.** Let μ be a finite measure on ℝ^d without atoms such that R^s_μ is bounded on L²(μ), and suppose limsup_{r→0}r^{-s}μ(B(x,r))>0 on a set of positive μ-measure (for example μ=ℋ^s|_E, 0<ℋ^s(E)<∞). Then there is a reflectionless measure ν≠0 with ν(B(x,r))≤Cr^s for all balls and F_ν(x,r)≤F_ν(0,1) for all x∈ℝ^d, r>0.
> Consequently, for a pair (s,d), s∉ℤ, the answer to N045 is "R^s_{ℋ^s|E} is unbounded for all E with 0<ℋ^s(E)<∞" as soon as the following holds:
> **(MD)** *there is no reflectionless measure ν≠0 with F_ν(x,r)≤F_ν(0,1)<∞ for all x∈ℝ^d and r>0.*

*Proof.* Boundedness gives μ(B(x,r))≤C₀r^s for all balls (standard for measures without atoms). Hence F_μ≤C₁, and F_μ(z,r)≤C₁exp(-L²/4) if dist(z,supp μ)≥Lr.
*Choice of the points.* For L≥1 let θ_L(x)=limsup_{r→0}sup_{|z-x|≤Lr}F_μ(z,r), a bounded Borel function that increases with L, and m_L=μ-ess sup θ_L≥m_1>0. Fix L with C₁exp(-L²/4)≤m_1, put m=m_L and let 0<η<¼. The set {θ_L>m(1-η)} has positive measure and θ_L≤m μ-a.e. By Egorov's theorem, applied to the functions sup_{r≤1/n}sup_{|z-x|≤Lr}F_μ(z,r), which decrease to θ_L, there are r₀>0 and a compact
set E₂⊂{θ_L>m(1-η)}, μ(E₂)>0, with sup_{|z-x|≤Lr}F_μ(z,r)≤m(1+η) for x∈E₂, r≤r₀. Let μ₂=μ|_{E₂}; its Riesz transform is bounded on L²(μ₂). Then
(3.5) F_{μ₂}(z,r)≤m(1+η) for all z∈ℝ^d, r≤r₀:
if dist(z,E₂)≤Lr, use F_{μ₂}≤F_μ; otherwise F_{μ₂}(z,r)≤C₁exp(-L²/4)≤m. For μ-almost every x∈E₂ we have μ(B(x,r)∖E₂)=o(μ(B(x,r)))=o(r^s), so sup_{|z-x|≤Lr}|F_μ(z,r)-F_{μ₂}(z,r)|→0 (split at |y-x|=Tr and let T→∞). Hence there are r_j→0 and z_j, |z_j-x|≤Lr_j, with F_{μ₂}(z_j,r_j)≥m(1-2η).
*Oscillation.* Let h∈L²(μ₂) be a weak limit of R_{μ₂,ε}1 (ε→0). Then ⟨Rμ₂,φ⟩=∫φh dμ₂ for Lipschitz φ with ∫φdμ₂=0. For μ₂-almost every x, ∫_{B(x,r)}|h-h(x)|dμ₂=o(μ₂(B(x,r)))=o(r^s). Choose x with both properties. If |φ|≤1, Lip φ≤1/r_j, supp φ⊂B(z_j,Tr_j) and ∫φdμ₂=0, then
|⟨Rμ₂,φ⟩|=|∫φ(h-h(x))dμ₂|=o(r_j^s) for every fixed T.
*Limits.* ν_j=r_j^{-s}μ₂(z_j+r_j·) has growth C₀. Let ν be a weak limit of a subsequence. By (3.5) F_ν≤m(1+η) everywhere, and F_ν(0,1)≥m(1-2η) (Gaussian tails are uniformly small). ν is reflectionless: for a Lipschitz φ with compact support and ∫φdν=0 let χ≥0 be a Lipschitz function with compact support and ∫χdν=1, and
c_j=∫φdν_j/∫χdν_j→0; by the previous step ⟨Rν_j,φ-c_jχ⟩→0, and ⟨Rν_j,φ⟩→⟨Rν,φ⟩, because in (1.1) the part |x-y|<τ is ≤Cτ uniformly in j, the part |y|>T is ≤C/T uniformly, and the rest has a continuous kernel. Finally let η→0 along a sequence; the measures ν=ν^{(η)} have uniform growth, and a weak limit has all the required properties. ∎

*Remarks.* (a) No Wolff energy and no selection of cubes is needed, because the density of ℋ^s|_E does not tend to 0. For N041 one needs the version of (MD) with F(x,r)≤F(0,1)(1+|x|+r+1/r)^{ε₀} and a second step (Section 6, I11). (b) For d-1<s<d (MD) is known (Jaye–Nazarov II, Proposition 2.3 and Lemma 5.6; quoted as Proposition 9.2 in arXiv:1602.02821). For 0<s<1 it is known too (Prat–Tolsa). (MD) is sufficient for N045 but perhaps
not necessary: for the pairs settled in N041 the answer to N045 is known, and I do not know whether (MD) holds there. The proof gives more than one measure: almost every point of E₂ sees infinitely many such places; the corresponding random version of (MD) (Section 5) is weaker and also sufficient. (c) Theorem 3 is (MD) for homogeneous measures, for all pairs. (d) At a maximum the matrix C=C_1(0) of Theorem 5 satisfies 0≤C≤I and tr C=s (from ∇F=0, ∇²F≤0, ∂_rF=0), so for s∉ℤ at least one eigenvalue lies strictly between 0 and 1. (e) For integers s, (MD) has to be replaced by "every such ν is flat"; this alone does not yet give N050. (f) The proof works for every weakly continuous functional Ψ of the rescaled measures ν_{x,r}=r^{-s}ν(x+r·) in place of F(0,1), if Ψ(0)=0 and limsup Ψ(μ_{z,r})>0 on a set of positive measure (for centres far from the support Ψ is then small): one gets a reflectionless ν with Ψ(ν)=max_{x,r}Ψ(ν_{x,r})>0. So for N045 one may choose the functional; one good choice, for which the maximum contradicts the equation, is enough. (Compare the use of the maximum principle for |R| when d-1<s<d in the papers of Section 7.)

## 4. Bearing on the sheets

* **N041, N045, N050, N058: the range of settled pairs does not change.** The open range stays d≥58 (integers: d≥60), s>14, d-s>14 (without the further pairs of the sheets).
* What can be added to the sections "What remains": Theorem 1 (first step of a blow-up proof, for all pairs), Theorem 4 (a limit of blow-up proofs), the four-point experiment, and the limit (between 14 and 24) of three-point forms in all dimensions at once.
* Theorem 4 also concerns the classification of reflectionless measures (N052, N055; Question 1.2(b) of Jaye–Nazarov II; Question 4.10 of Tolsa's ICM survey, which is for integers n and measures with n-growth): without the growth bound at small balls there are non-flat homogeneous examples for non-integer s. Theorem 3 is a positive result for all s: a homogeneous example that satisfies the growth bound
must have F(x,r)>F(0,1) for some x and r.

## 5. The smallest missing lemma

**For N045: (MD) of Theorem 6.** The numerical experiment I1 (Section 6) treats exactly (MD): with two points of the measure and the centre of the maximum as the only variables, positivity, the equation and the maximality of the density do not suffice at (s,d)=(10,20) and for s=10, d=40, 100, 400. So (MD) also needs more points or a compactness argument, already for pairs where N045 is settled.

**A weaker statement that would also suffice (random version), and that is closer to what N041 and N050 need:**

**(ML)** *Let s∉ℤ. There is no random measure ν≠0 such that almost surely ν is reflectionless, ν(B(x,r))≤r^s for all balls, the law is invariant under dilations and under change of the base point (3.5), and F(x,r)≥ε₀a(x,r) for all x∈supp ν and r>0, where a(x,r)=r∫_r^∞F(x,ρ)dρ/ρ².*
(For s∈ℤ: every such ν is flat.)

*How N045 is related to (ML) [conditional].* Let 0<ℋ^s(E)<∞, s∉ℤ, and let R be bounded for μ=ℋ^s|_E. At μ-a.e. x the upper density is positive and the oscillation of R tends to 0. If the scales with density bounded below have positive frequency at typical points, averages over scales give random reflectionless measures that are invariant in the sense of 3.5 and not 0 (otherwise one has to work with σ-finite invariant measures; this adds technical work). If F/a is very small at some point and scale, Theorem 1 shows that the measure is there close to a subspace of
dimension ≤⌈s⌉. What is needed next is a propagation step:
**(P)** *once a reflectionless measure is sufficiently flat with respect to a k-plane, k=⌈s⌉, over a long range of scales, then it stays flat at all smaller scales, and so F(y,r)→0 as r→0 for almost every y near this place.*
Together with recurrence (positive upper density at almost every point) (P) excludes small values of F/a, and (ML) gives the contradiction. For regular measures and s=k∈ℤ (P) is Theorem 6.4 of the preprint DOI 10.83295/x64v-efgw (normal coordinates divided by the flatness constant, a fractional energy estimate, a Liouville theorem). For s∉ℤ two points of that proof are missing: there is no lower bound for the density, so energy
may concentrate at small scales, and the limit measures in the k-plane need not have constant density (example below). I did not prove (P).

*Why the known argument does not prove (ML).* For regular measures one takes a ball that touches the support at x₀. A tangent measure at x₀ lies in a half-space y₁≥0, the sum over the scales ρ→0 of ∫_{|y|≈ρ}y₁|y|^{-s-1}dν must be finite, and since the density is bounded below, a second tangent measure lies in y₁=0 (Vihtilä; Nazarov–Tolsa–Volberg). Under (ML) the density at x₀ may tend to 0 like r^κ with 0<κ<1, and nothing follows.
This really happens for measures that are reflectionless up to a constant vector (a uniform outer field): for j∈{⌊s⌋,⌈s⌉} and β=(s+1-j)/2 let ν=(y₁)₊^βℋ^j on ℝ^j×{0}. After integration over the other variables of ℝ^j the potential is a multiple of ∫_0^∞|x₁-y₁|^{j-s}y₁^βdy₁, and with 2σ=j+1-s the coefficient of x₁^{β+2σ} for x₁>0 is
Γ(2σ)[Γ(β+1)/Γ(β+1+2σ)+Γ(-β-2σ)/Γ(-β)]=Γ(2σ)Γ(-β-2σ)Γ(-β)^{-1}[1+sin(π(β+2σ))/sin(πβ)]=0, since β+2σ=2-β. So the potential is affine on the support. Here F(0,r)=cr^κ, κ=(j+1-s)/2∈(0,1): the "soft edge" of a droplet that is held by an outer field.

*Evidence for (ML).* It is true for all pairs settled so far. It is true for homogeneous measures with maximal density at the vertex (Theorem 3), and for measures that are also regular (Vihtilä). All soft edges that I know are flat.
*Evidence that no weaker hypothesis suffices.* Theorem 4: homogeneity of degree s, F(0,r)=const, F≥ε₀a and reflectionlessness do not imply flatness or s∈ℤ, if the bound ν(B(x,r))≤r^s is only assumed for balls centred at 0. So a proof of (ML) has to use the growth bound at typical points and small scales. In the example each typical point sees a k-plane with k<s, and the density increases to ∞ at small scales; the step
that is excluded by (P)-type arguments (a k-plane with k<s cannot be replaced by another structure at a smaller scale) is exactly what must be made quantitative.

## 6. Ideas tried and where each one fails

**I1. The density is maximal at one point (tangent measure at a point of maximal density).**
Fields X=a(|y-x|)(y-x) about the maximum point; far-field dipoles force X=-∇φ, φ the profile of the density. So the question is:
"does the maximal density decrease along the repulsive flow ∂_tμ=-div(μR^sμ)?" Relaxation to two points of μ and the centre: semidefinite programme
(blocks l≤L, constraints E[μ(y)(F(0,1)-F(λy,r))]≥0). Results [numerical, code_A/lm2.py, spherical harmonics of degree ≤L only]: optimum <0 at (10,20) (-0.08 in natural units), also with the second moment matrix fixed to be isotropic; for s=10 it gets worse as d grows (-0.63, -0.82, -0.81 for d=40, 100, 400).
A negative value is a feasible pseudo-measure, so the relaxation is not sufficient there. (At (2,4), (3,6), (6,12) the truncated optimum was >0; because of the truncation in l this proves nothing.)
So "maximal density + two points" is weaker than the known three-point method. FAILED as a method for large s.

**I2. Why every fixed number of points fails for s,d-s → ∞ [heuristic].** In this limit the multiplier of (power weight)×(slowly varying function f) is the value of f at a complex
critical configuration that is invariant under conjugation+exchange; squares f=g² of symmetric functions are always admissible, and g can be chosen to vanish on the critical set of the Riesz force. So any proof has to use unboundedly many points (compactness, blow-up, dimension reduction), or non-polynomial functionals.

**I3. Pointwise non-negative functions of m+2 points (higher analogue of Menger curvature).** For G=V_{m+1}^{1/m-s} (V=volume of the simplex) the derivative of ∫G dμ^{m+1} along the flow is an integral of
S(Y)=Σ_{i<j}|y_i-y_j|^{-s-1}(a_i+a_j)(h(a_i)+h(a_j)), a=affine dependency of the m+2 points, h(a)=a|a|^{p-2}, p=1/m-s. For m=1 this is the known function (≥0 iff s≤1).
Random tests, m=2,3,4: S changes sign for all s, already for s=0.3. FAILED. (For p≥1 S≥0 always, but this is only the convexity of V^p and has the wrong scaling.)

**I4. Hyperbolic form of the three-point problem [exact; an identity, not a new positivity result].** For a,b,c with D=ab+bc+ca>0 let Γ(a,b,c)=∭exp(-(a|x-y|²+b|x-z|²+c|y-z|²)/2)dμ³, H=D^{s/2}Γ. The shapes (a:b:c) form the hyperbolic plane, a=0, b=0, c=0 are the sides
of an ideal triangle T, H=1 for planes, and ∫|R^sμ|²dμ = −(2c_s²/3)∫(dL/L)∫_T ΔH_L dA (inward flux of H through the sides; note the minus sign). In the half-plane z=λ+ir, H(z) is the mean density at the point x+λ(y-x) at the scale r|x-y| for pairs x,y of points of μ.

**I5. Earnshaw argument [see Theorem 1].** The far potential is superharmonic; the virial identity with the field M^{-1}y (M=second moment matrix of a cluster) shows that an isolated cluster cannot be in equilibrium unless it lies in a
subspace of dimension <s+1. More generally, where a reflectionless measure is light compared with its environment, its support is close to an affine subspace of dimension ≤s+1 (the zero set of the gradient of the far potential, whose Hessian has trace ≤ -c).

**I6. Four points, d=∞ [numerical, code_A/fourpt.py, four_solve.py].** Fully S₄-symmetric functions of the 6 pair variables, all positivity conditions tested on a grid (36×36 blocks, 4 orders in γ), zero Riesz flux: the smallest flux relative to a single basis function is 3.7e-2 (39 functions, s=30), 2.8e-2 (39 functions, s=10), but 8e-8 (129 functions, s=30)
and 5e-8 (129 functions, s=10), with all blocks positive definite. So on this grid an admissible four-point object with zero flux exists already for s=10, where three points suffice: four-point functions alone (without the link to the three-point function through the growth bound) give nothing. This agrees with I2.

**I7. The jump process and intrinsic kernels [idea].** Let Lf(x)=∫(f(x)-f(y))|x-y|^{-s-1}dν(y). Then the components of R are the commutators [L,x_e], and ν is reflectionless iff the coordinates are L-harmonic. Hence formally ∫(x-y)p_t(x,y)dν(y)=0 for all t for the heat kernel p_t of L: a reflectionless measure is symmetric at every scale with respect to its own kernels.
L² has the off-diagonal kernel ∫J(x,z)J(z,y)J(x,y)[|x-y|^{s+1}-|x-z|^{s+1}-|y-z|^{s+1}]dν(z), J(x,y)=|x-y|^{-s-1}. It vanishes for planes. If it were ≤0 everywhere for an invariant random reflectionless measure, then the measure would be flat, because its average against (x_e-y_e)² is E|R_e|²=0. No reason for the sign was found; for 1-stable processes (index 1) the variance is infinite, so the
martingale central limit theorem, which gives flatness for kernels of finite range (all truncated transforms zero), does not apply: every scale contributes the same amount.
*Dichotomy [sketch].* For the process with jumps <ρ only, the effective diffusivity Σ_eff exists for every invariant random measure (Kipnis–Varadhan). By scaling, for ρ→0 the process converges to a Brownian motion on V=range Σ_eff that stays in supp ν; so ν splits as ℋ^k|_V×ν'. After splitting Σ_eff=0: each coordinate can be approximated by functions of arbitrarily small
short-range energy, so ν is "disconnected at every scale" in the energy sense. This did not lead to a contradiction: the far masses compress the clusters.

**I8. Entropy instead of energy (a non-polynomial functional) [open].** Test fields V_ε=-∇(g_ε*log F_ε) give the null form E R·V_ε=0 (the entropy at the scale ε is stationary under the flow of R). For separated scales ρ≪ε the scale ρ contributes E F_ρtr((I-C_ε)M_ρ) with 0≤M_ρ≤I, tr M_ρ=s on average (Theorem 2, locally averaged). By Ky Fan and Theorem 5,
E tr(C_εM_ρ)≤E(sum of the s largest eigenvalues of C_ε)≤(s E tr C_ε²)^{1/2}=s=E tr M_ρ (s∈ℤ; similar for s∉ℤ), with equality only for planes. So the contribution is ≥0 if the weight F_ρ is not correlated with C_ε. For two points of large mass and a light pair between them the pairing is negative, so for a single finite measure there is no such inequality.
Numerics (code_A/entropy_*.c, self-similar sets in dimensions 1-3): all contributions are positive, for p=½, 1, 3/2, 2 (functionals ∫F^p). *Where it stops:* the weights F_ρ, and the scales ρ≈ε, where no separation is available. The three-point obstruction does not apply to this functional; whether E R·V_ε>0 for all non-flat invariant measures is a clean open question that would imply (ML).

**I9. Field C^{-1}(y-b) (all normal directions with equal weight) [failed so far].** With b, C the mean and covariance of ν near (x,ε), the field V=C^{-1}(y-b) sees the full trace of the tidal tensor of the far masses, d-s-1>0, for every shape of the cluster, and pairs inside the cluster contribute ≥0. For Gaussian clusters all masses contribute ≥0, by Stein's identity and superharmonicity
of |x|^{1-s}. For general clusters masses at a distance comparable to the cluster have no sign. This is the same difficulty as in I8.

**I10. Attempts to construct a counterexample [no example].** *Orbits of compact groups.* For cones over products of spheres the energy is a convex function of the squared radii, so there is one critical shape; there u<0 on the support in all cases computed (also for homogeneity s'≠s, s-1<s'<s+1). *Orthogonal planes.* Theorem 4 has unbounded densities. With growth one needs k-1<s≤k and radial densities with gaps, for example log-periodic. In the variable log|x| the radial force is a convolution, and its symbol (exact formula in code_A/orthogonal_planes_symbol.py) has a negative real part for large k (k≥11 for N=2), so the quadratic form of the virial theorem is not positive definite.
But the kernel of the force between orthogonal planes is pointwise positive (x·(x-y)=|x|²), and the symbol of the own force has non-negative real part in all cases computed; so for non-negative densities the mean outward force is >0. The states that move with constant speed exist with gaps (relaxation of particles, k=10, N=2), but the speed is never 0. So no example with growth of this type.
No example that satisfies the growth bound was found, for any s.

**I11. The blow-up scheme of Jaye–Nazarov–Reguera–Tolsa.** Sections 10-16 of arXiv:1602.02821 (selection of cubes, density drop, a "strange" reflectionless measure of small energy) work for all s∈(0,d). Two non-existence results are used that are proved there only for d-1<s<d by a maximum principle: Proposition 9.2 (no reflectionless ν≠0 with F(x,r)≤F(0,1)·(1+|x|+r+1/r)^{ε₀}) and the
last step (Section 17 ff.). In codimension >1 both are open for s>14, d-s>14; the first one is the non-homogeneous version of Theorem 3.

**I12. Screening (why (ML) should be true) [heuristic, new; the most promising direction].** Let B_ε(x)=ε∫_ε^∞(F_ρI-M_ρ)(x)dρ/ρ² be the tidal tensor of the scales >ε (B_ε=ε∇R_{>ε} up to a constant). Exactly, ε∂_εB_ε=B_ε-(F_εI-M_ε), and F_εI-M_ε=-ε²∇²F_ε. The equation R=0, tested with the field (y-x)_ee·exp(-|y-x|²/(2ε²)), reads
B_{ε,ee}(x)M_{ε,ee}(x)-ε²∂_e²G^e_ε(x)=0 (up to the scales ρ≈ε), where G^e_ε is the energy of the scales <ε in the direction e, smoothed at the scale ε. If the inner structure is the same at all points near x, then G^e=κF with κ>0, and therefore
(6.1) ε∂_εB_ee=B_ee(1+M_ee/κ).
So |B_ee| decreases at least like ε as ε→0, in every direction with M_ee≠0, for every behaviour of the density F: a field that pulls the cluster apart makes it spread, and the spread mass screens the field. In an invariant random measure this forces B_ee=0, F_εI=M_ε in all directions with M_ee≠0, i.e. a plane. What is missing is a substitute for "G^e=κF": the energy per mass of the inner scales ("temperature")
may vary with the position. If the potential is constant on the support (for example for homogeneous measures), the total inner energy at y∈supp ν is minus the outer potential at y, a smooth function; so the temperature is then controlled by B itself. An inequality of the form ∫w(x)B_ε:(F_εI-M_ε)dx≤0 with a suitable weight, for all reflectionless ν, would imply (ML).

## 7. Literature (searches of 29 December 2026: arXiv listing by keywords, the papers below read in the relevant parts)

* Jaye–Nazarov, *Reflectionless measures for Calderón–Zygmund operators I, II* (arXiv:1409.8556, 1507.08329): definition, compactness, reduction of the Wolff energy bound to the non-existence of reflectionless measures. *Non-existence for 0<s<1*: L. Prat, X. Tolsa, arXiv:1502.01483.
* Jaye–Nazarov–Reguera–Tolsa, arXiv:1602.02821 (Mem. AMS 2020): d-1<s<d; the blow-up part works for all s∈(0,d), the non-existence part does not (Section 6, I11). It states that a full description of reflectionless measures is open.
* Chen–Liu–Liu, arXiv:2609.32179 (26 September 2026): for integers n, n-growth and a lower mass bound at large scales: a reflectionless measure with finite orthogonal energy, or equal to a flat measure outside a compact set, is flat. Question 4.10 of Tolsa's ICM survey (arXiv:2607.16457) asks whether all reflectionless measures with n-growth are flat. The paper contains no statement on cones and none on non-integer s.
* Vihtilä (Proc. AMS 124, 1996): no regular s-dimensional measure, s∉ℤ, has a bounded s-Riesz transform. Preprint DOI 10.83295/x64v-efgw (24 September 2026, unrefereed): regular measures, integers n, all codimensions; propagation of flatness.
* Tolsa, arXiv:2512.14534 (codimension 1, general Radon measures); Hoffman, arXiv:2610.32534; Hoffman–Hyde–Mourgoglou, arXiv:2610.42142: no result for general measures in codimension >1.
* The identity E C=E C² is the scale-invariant form of the known formula for the derivative of the matrix of minimal mean square errors of the Gaussian channel (Payaró–Palomar 2009); tr: Guo–Shamai–Verdú.

**Verdict.** Theorem 1: NEW AS FAR AS WE CAN TELL; the ingredients (far field expansion, antisymmetry, doubling radii) are standard. Theorem 2: the integration by parts is elementary, we did not find the inequality with the defect ⟨s⟩(1-⟨s⟩) in the literature. Theorem 3: NEW AS FAR AS WE CAN TELL. Theorem 4: NEW AS FAR AS WE CAN TELL (the composition formula of Riesz is classical). Theorem 5: KNOWN identity in a new setting. Theorem 6: the idea (blow-up at places of almost maximal density) is that of Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa; the short form for sets of finite measure was not found in the literature. The four problems themselves: STILL OPEN for the remaining pairs.

## 8. What an auditor should attack first

1. Theorem 1: the order of the choice of constants (t, N, κ, θ, c) and the bound of the inner force I_x, where only m≤cA^{s+1} is available and the density at small scales is only bounded by 1.
2. Theorem 1: the measure of the points without a doubling radius; the case dim W₀=s+1 for integers s.
3. Theorem 3: the existence of the vector b and the passage a→0 in (3.1); that ν is only assumed to be reflectionless in the weak sense.
4. Theorem 4: the analytic continuation of the composition formula to a+b=k-1 and the sign of the own force; the weak form near 0 and near ∞.
5. Theorem 6: the choice of L before η, the use of Egorov's theorem for centres z outside the support, and the passage from μ to μ₂ in the lower bound.
6. Section 5: the reduction to (ML) is conditional on (P) and is only sketched; nothing in the claims depends on it.

## 9. Proposed text for the sheets (section "What remains" of N041; similar for N045 and N050)

\begin{quote}
\emph{All pairs.} Three facts on reflectionless measures hold for every $0<s<d$ (proofs in \texttt{targets/riesz-all-dimensions/constructor\_A.md}; not audited). (a) If $\nu(B(x,r))\le r^s$ for all balls, $\nu$ is reflectionless, $A=r\int_{|y-x_0|>Nr}|y-x_0|^{-s-1}d\nu(y)$ and $\nu(B(x_0,Nr))\le c\,A^{s+1}r^s$, then up to $\varepsilon\,\nu(B(x_0,Nr))$ the measure in $B(x_0,r)$
lies in the $\varepsilon r$-neighbourhood of an affine subspace of dimension at most $s+1$. (b) A reflectionless measure that is homogeneous of degree $s$ and has its largest density at the vertex is a multiple of $\mathcal H^s$ on a subspace, and $s\in\mathbb Z$. (c) If $0<\mathcal H^s(E)<\infty$ and $R^s_{\mathcal H^s|E}$ is bounded, then there is a reflectionless measure $\nu\ne0$ of growth $s$ whose Gaussian density $r^{-s}\int e^{-|x-y|^2/2r^2}d\nu(y)$ attains its maximum over all $(x,r)$; so for $s\notin\mathbb Z$ problem N045 follows, in every dimension, if no such measure exists (by (b) none is homogeneous). The growth bound at all balls cannot be replaced by the bound at balls centred at one point: for every $k\ge1$ and $N\ge2$ there is exactly one $s\in(k,k+1)$ for which
$|x|^{s-k}\sum_{i=1}^N\mathcal H^k|_{P_i}$, with mutually orthogonal $k$-dimensional subspaces $P_i\subset\mathbb R^{Nk}$, is reflectionless (for $k=1$, $N=2$: $s=1.42505\dots$). So a proof by compactness for the remaining pairs has to use the growth bound at typical points and small scales.
\end{quote}

Finished: Tuesday 29 December 2026, 18:37 PT.
