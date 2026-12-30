Curated by Paata Ivanisvili

# Hostile audit A of `targets/riesz-all-dimensions/constructor_A.md` (N041, N045), Theorems 1-6

Target md5 4870bcea350fcec02e2f9127efd9755a. Started Tuesday 29 December 2026, 19:25 PT.
Status: FINAL. This version 19:59 PT.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 | **VALID** (empty for s≥d-1) |
| Theorem 2 | **VALID** |
| Theorem 3 | **VALID** as stated. But it is not "(MD) for homogeneous measures", as the status paragraph, the ledger, remark (c) and Section 9 claim (F1) |
| Theorem 4 | **VALID**; the constant, the weak form and the vanishing potential confirmed by four programs that were written without looking at the constructor's (k=1, N=2,3; constant also for k=2, N=2) |
| Theorem 5 | (a) **VALID**; (b) **VALID WITH FIXES** (integrability, F2); both confirmed numerically |
| Theorem 6 | **VALID**; the corollary "N045 follows from (MD)" **VALID WITH FIXES** (F3, F4), quotations F5. (MD) is equivalent to the non-existence of all non-zero reflectionless measures with growth (F10); so the reduction is the known one of Jaye–Nazarov |
| Section 9 (text for the sheets) | must not be used as it is: F1, F7, F8, F10 |

No fatal error was found. N041 and N045 stay open for the same pairs as before. The three findings that matter most: F10 ((MD) is only a normalized form of the known question N052(a)), F1 (Theorem 3 is claimed for too much), F7 (the "soft edge" measures are reflectionless; the growth bound is needed at large scales too).

## 1. Step table

Order of the constants. Theorem 1: ε → κ₂ → (t, N, κ₁) → κ → θ → c; N, c depend only on ε, s, d. Theorem 6: μ → m_1 → L → m=m_L → η → (E₂, r₀) → x → (r_j, z_j) → T → η→0. Both are consistent.

| Step | What I checked | Result |
|---|---|---|
| (1.1) | absolute convergence, independence of B and a | correct |
| Rescalings, weak limits | ⟨Rν',φ⟩=r^{-s}⟨Rν,φ((·-x₀)/r)⟩ for ν'=r^{-s}ν(x₀+r·); uniform growth gives uniform tails O(1/T) and diagonal part O(τ) | "reflectionless" is preserved (this is also Jaye–Nazarov I, Cor. 8.5) |
| Thm 1, A=0 or m=0 | then ν(B(x₀,Nr))=0 or nothing to prove | correct |
| Thm 1, A small | every error is relative to A: far field O(A/N)+O(At), inner force κ₁A | correct, because of the exponent s+1 in m≤cA^{s+1} |
| Thm 1, points that are not good | iteration of ν(B(x,2ρ))>Dν(B(x,ρ)) | ν(B(x,θ))≤(θ/t)^{2d}m; the text has the weaker (2θ/t)^{2d}m |
| Thm 1, I_x | the integrand vanishes unless y or z is in B(x,2ρ); split at \|y-z\|=τ=κAθ; also for s<1 | correct |
| Thm 1, dim W₀ | g_i>(1-√κ₂)/(s+1), g_i≥0, Σg_i=1 | dim W₀≤⌊s+1⌋ if (s+1)/(1-√κ₂)<⌊s+1⌋+1; integer s included |
| Thm 1, remark (a) | version for bounded R_μ: Lebesgue points of h, good points with small mass | correct |
| Thm 2, sign | Fourier: ∬∂_e²G_r dμdμ=-∫ξ_e²Ĝ_r\|μ̂\|²dξ≤0 | correct |
| Thm 2, minimum | concave function on {α∈[0,1]^d, Σα=σ}: extreme points | correct; C=2^{s/2}Γ(1+s/2) works |
| Thm 3, (3.1) | derivative of λ→U_{a/λ}(x) at λ=1 | correct, sign included |
| Thm 3, vector b, U=b·x | see 3.2 below | correct |
| Thm 3, maximality | used three times: ∇F(0,1)=0; U≥0 (needs F(x,1)≤Θ on supp ν, all scales by homogeneity); D²F(0,1)≤0 | correct |
| Thm 3, last step | Laplace uniqueness; Lebesgue density of ν in V≅ℝ^s; 0∈supp ν; no density of ν is assumed anywhere | correct |
| Thm 3, test | light cone x₄²=x₁²+x₂²+x₃², s=3: uniform, not flat | no contradiction: M=diag(½,½,½,3/2)≰I, and R_ν≠0 (3.2) |
| Thm 3 / Thm 4 | in Theorem 4 F(·,1) has a strict local maximum at 0 (M=s/(Nk)·I), but sup F=∞ | compatible |
| Thm 4, composition formula | constants re-derived; continuation to a+b=k-1 in {a,b<k, a+b>k-2} (convex; right side analytic, also at a=0) | correct (K4 for k=1) |
| Thm 4, weak form | \|R_ε\|≤C, R_ε→0, local integrability of \|x-y\|^{1-s}, symmetric truncation at ∞ | correct |
| Thm 4, vertex | test function x₁(1-\|x\|²)²₊, support contains 0 (weak_form_vertex_check.py) | no force concentrated at 0: W=2e-12 (N=2), 7e-11 (N=3) at s(1,N) |
| Thm 4, literature test | Ruiz de Villa–Tolsa (principal values and 0<θ^{*s}<∞ imply s∈ℤ); Jaye–Nazarov II, Prop. 3.3 (d=2, s=1.425) | no conflict: θ^{*s}=∞ on supp ν∖{0} |
| Thm 5, equation for C | H_t=½ΔH+v·∇H+H²; numerically (d=3, random measure) error 1e-7 | correct |
| Thm 5, (3.4) | see 3.3 below | correct |
| Thm 6, (3.5) and choice of points | see 3.4 below | correct |

## 2. Issues

**No fatal issue was found.** The theorems 1-6 are correct. The items F1-F11 have to be repaired before the text or the proposed paragraph for the sheets is used. K1-K7 are cosmetic.

**F1 (to be fixed; ledger, status paragraph, remark (c) after Theorem 6, Section 9(c)). Theorem 3 is not "(MD) for homogeneous measures".**
(MD) speaks about a measure whose density has its maximum at (0,1); if ν is homogeneous about a vertex p, then p may be different from 0. Theorem 3 covers only p=0 (maximum at the vertex). If p≠0, then by homogeneity the maximum is attained on the whole ray {(p-λp, λ): λ>0}, the limit value F(p,1)=lim_{r→∞}F(x,r) may be smaller than the maximum Θ, and then the integral U(x)=∫_0^∞(Θ-F(x,r))dr diverges and the proof of Theorem 3 breaks down at its first step. I do not know a proof for p≠0. Section 4 of the target itself says that a homogeneous example with growth would have F(x,r)>F(0,1) for some (x,r); if the supremum is attained there, such an example violates (MD), and Theorem 3 does not exclude it. So the sentence "(by (b) none is homogeneous)" in the proposed text for the sheets is not proved.
*Fix.* Replace everywhere "(MD) is proved for homogeneous measures" by "(MD) is proved for homogeneous measures *whose maximal density is attained at the vertex*"; in Section 9(c) write "(by (b) none is homogeneous with the maximum at its vertex)".

**F2 (to be fixed; Theorem 5(b)). The integrability is only asserted ("bounded by a power").** With the assumption E|log ν(B(0,1))|⁴<∞ the size of the power matters. *Fix (complete text).* Let t∈[t₁,t₂], r²=t, r₁²=t₁, Λ=1+|x|²+|log ν(B(0,r₁))|; constants depend on s,d,t₁,t₂. Since F(x,r)≥r^{-s}ν(B(0,r₁))exp(-(|x|+r₁)²/(2t₁)) and F≤C, we have |log F|≤CΛ. Let E_x be the expectation for the probability measure proportional to exp(-|y-x|²/(2r²))dν(y). Splitting at |y-x|=Lr,
E_x(|y-x|/r)^q ≤ L^q+C_q e^{-L²/4}/F(x,r); with L²=1+4log⁺(1/F) this gives E_x(|y-x|/r)^q≤C_qΛ^{q/2}.
For j≥1 the derivative ∇^jℓ is r^{-j} times the j-th cumulant of (y-x)/r (minus r^{-2}I for j=2), so |∇^jℓ|≤C_jΛ^{j/2}. Hence ℓ, ∂_tℓ, C=O(Λ), ∇C=O(Λ^{3/2}), and ΔC, v·∇C, C², ∂_tC=O(Λ²). By (i), log ν(B(0,r₁)) has the law of s log r₁+log ν(B(0,1)). So if E|log ν(B(0,1))|²<∞, then (1+|x|²)g_{2t₂}(x)Λ² is integrable with respect to dx⊗P and dominates, uniformly for t∈[t₁,t₂], all integrands and their t-derivatives. This justifies the differentiation under E∫dx, the integration by parts in x (for fixed ν everything grows polynomially) and, in (3.4), the use of (ii) for a function h with signs and Fubini's theorem: there one needs E∫g_t(Λ^{1/2}|J|+|div J|)dx<∞, and J=∇C_{ij} or J=v. ∎ So the second moment of the logarithm is enough, and the fourth moment that is assumed is more than enough.

**F3 (to be fixed; (MD), Theorem 6, remark (b)). The class of measures.** In Prat–Tolsa (arXiv:1502.01483, Theorem 1.1) "reflectionless" includes, by definition, that R_ν is bounded on L²(ν) (the same in Tolsa's survey and in arXiv:2609.32179). In the target it does not. So "(MD) is known for 0<s<1 (Prat–Tolsa)" is not an exact quotation. *Fix.* Add to Theorem 6 the conclusion "**and R_ν is bounded on L²(ν)**", and state (MD) for such ν only (this makes (MD) weaker, and it is still sufficient). *Proof.* Let K_δ(u)=u·max(|u|,δ)^{-s-1}. |K_δ(u)-K(u)1_{|u|>δ}|≤δ^{-s}1_{|u|≤δ}, and this kernel is bounded on L² by growth and Schur's test; so the operators with the kernels K_δ are bounded on L²(μ), hence on L²(μ₂), by one constant N₀ for all δ>0. Rescaling keeps N₀. For f,g∈C_c(ℝ^d) and ν_j→ν weakly,
|∬K_δ(x-y)f(y)g(x)dν_j(y)dν_j(x)|≤N₀‖f‖_{L²(ν_j)}‖g‖_{L²(ν_j)};
the integrand is continuous with compact support, so the same holds for ν, for every δ>0. The second limit (η→0) is the same. ∎
(Alternatively: for every reflectionless ν with growth the truncations of R_ν1 are uniformly bounded, Jaye–Nazarov I, Lemma 7.1, and then the T(1) theorem of Nazarov–Treil–Volberg gives the boundedness. So the two classes coincide; but this should be said.) For d-1<s<d the quotation is correct: the definition of Jaye–Nazarov does not contain the boundedness.

**F4 (to be fixed; "N045 follows from (MD)").** On the sheet N045 is stated for finite μ with μ(B(x,r))≤Λr^s and ℋ^s(supp μ)<∞, not for ℋ^s|_E. One sentence is missing: *Let μ≠0 be such a measure. For the set A of all x∈supp μ with limsup_{r→0}r^{-s}μ(B(x,r))=0, Mattila, Theorem 6.9(1), gives μ(A)≤2^sλℋ^s(supp μ) for every λ>0, so μ(A)=0. Hence the hypothesis of Theorem 6 holds for every μ≠0 in N045.*

**F5 (to be fixed; quotations and credit).**
(a) "Jaye–Nazarov II, Proposition 2.3": the statement is **Proposition 3.3** (in arXiv:1507.08329v1 and in the journal version, J. Eur. Math. Soc., Online First): "If s∈(d-1,d), then the only nice reflectionless measure for the s-dimensional Riesz transform is the zero measure" (nice: μ(B(x,r))≤Λr^s). The number 2.3 is copied from arXiv:1602.02821. For (MD) this proposition alone is enough; Lemma 5.6 (slightly larger growth) is not needed.
(b) Theorem 6 without the maximality of the density is **Theorem 1.1 of Jaye–Nazarov, arXiv:1309.6661** ("If the only reflectionless measure for a CZO T is the zero measure, then property (†) holds"; (†): μ s-dimensional, T_μ bounded ⇒ μ=0). This paper is cited on the sheet of N045 but not in the target; it must be credited (see also F10).
(c) Section 4 cites "Question 1.2(b) of Jaye–Nazarov II" for Theorem 4; for s∉ℤ the relevant one is Question 1.2(**a**) (all measures with growth (1.1), s∉ℤ); (b) is for integers and AD-regular measures.
(d) Section 7: Jaye–Nazarov II reduces to the non-existence of reflectionless measures only the bound ∫W_p(χ_Qμ)dμ≤Cμ(Q) for *some large p* (Proposition 3.2), not the Wolff energy bound with the exponent 2 of N041.
(e) Eiderman–Nazarov–Volberg (N045 for d-1<s<d; d=2 in the paper, with the remark that the proof works in every dimension) is not mentioned in Section 7.
(f) Section 7 quotes arXiv:2609.32179 as "a reflectionless measure with finite orthogonal energy … is flat". Theorem 1.1 of that paper gives only supp μ⊂b+P (no statement on the density). Flatness is proved there for Lipschitz graph measures with density a, a-a_∞∈L² (Theorem 1.2), and for measures that agree with a flat measure outside a compact set (Theorem 1.3). *Fix:* quote these three statements separately.

**F6 (to be fixed; Section 5, outside of the six theorems). Theorem 1 does not give what the sketch of the reduction to (ML) uses.** Section 5 says: "If F/a is very small at some point and scale, Theorem 1 shows that the measure is there close to a subspace". Theorem 1 needs m≤cA^{s+1}r^s, that is F(x,r)≤c'a(x,r)^{s+1}. If a is small, then F≤ε₀a does not imply this (example: a=δ, F=ε₀δ/2, δ→0), and (ML) gives no lower bound for a. So the sketch has a second gap besides (P). *Fix.* Either state (ML) with the weaker assumption F(x,r)≥ε₀a(x,r)^{s+1} (then (ML) becomes a stronger statement), or say that the places where a and F/a are both small need a further argument. In addition, remark (b) after Theorem 6 says that the random version is "weaker and also sufficient". Weaker is correct (take realizations and points with F(z,1) near the essential supremum and pass to the limit: (MD) implies (ML)). "Also sufficient" is not proved and contradicts the ledger, where the reduction is conditional on (P); delete these words, also in the bold headline of Section 5. The exponent s+1 cannot be improved inside this proof of Theorem 1: τ/θ+τ^{-s}m, minimized over τ, is comparable to m^{1/(s+1)} for fixed θ.

**F7 (to be fixed; Section 5 and the last sentence of Section 9). Constant vectors; the growth bound is needed at large scales too.** Section 5 calls ν=(y₁)₊^βℋ^j on ℝ^j×{0}, j∈{⌊s⌋,⌈s⌉}, β=(s+1-j)/2, "reflectionless up to a constant vector". With the definition of Section 1 (test functions with ∫φdν=0) constant vectors are always allowed, so this ν *is* reflectionless in the weak sense. (The pairing exists: |x-y|^{1-s} is locally integrable because s-1<j, and ∫_{|y|>1}|y|^{-s-1}dν<∞ because j+β<s+1. That R_ν is constant on the support was checked by hand and with soft_edge_check.py for s=0.5, 0.8, 1.2, 1.5, 2.7, 14.3. For j=d, d-1<s<d, it is item (8) on the sheet of N060, which calls it reflectionless.) For j=⌈s⌉ it satisfies the growth bound at all small balls near a given point and
ν(B(x,r))≤Cr^s(1+|x|+r)^{1-⟨s⟩/2} for all balls.
So for **every** s∉ℤ there is a non-zero reflectionless measure for which only the growth at *large* scales fails. And ℋ^k on a k-plane, k=⌊s⌋, is reflectionless for every s∈(k,k+1), and only the growth at *small* scales fails (for k=d-1 this example is in arXiv:1602.02821, Section 5). Theorem 4 gives only one s for every pair (k,N), so by itself it does not justify the sentence "a proof by compactness for the remaining pairs has to use the growth bound at typical points and small scales". *Fix of the last sentence of Section 9:* "So a proof for the remaining pairs has to use the growth bound at small scales (for ℋ^k on a k-plane, k<s<k+1, only this bound fails; the example above shows that homogeneity of degree s does not help) and at large scales (for (y₁)₊^{⟨s⟩/2}ℋ^{⌈s⌉} on a half-space of dimension ⌈s⌉ only the bound at large scales fails)."

**F8 (to be fixed; Section 9(a)). Quantifiers.** The order of ε, N, c is missing. *Fix:* "For every ε>0 there are N and c>0, depending only on ε, s, d, such that: if ν is reflectionless with ν(B(x,r))≤r^s for all balls, A=…, and ν(B(x₀,Nr))≤cA^{s+1}r^s, then …". For s≥d-1 the statement is empty (W=ℝ^d); this should be said.

**F9 (to be fixed; remark (f) after Theorem 6). "The proof works for every weakly continuous functional Ψ" is not true as it stands:** (3.5) uses the monotonicity F_{μ₂}≤F_μ, which a general Ψ does not have. *Fix (complete; it also shortens the proof of Theorem 6, because μ₂ is not needed).* Let Ψ be continuous on the compact set of measures with growth C₀, Ψ(0)=0; write μ_{z,r}=r^{-s}μ(z+r·), θ_L(x)=limsup_{r→0}sup_{|z-x|≤Lr}Ψ(μ_{z,r}), m_L=ess sup θ_L≥m_1>0. By compactness there is L such that Ψ(σ)≤m_1/2 whenever σ(B(0,L))=0. Put m=m_L, 0<η<¼, and choose a compact E₂⊂{m(1-η)<θ_L≤m}, μ(E₂)>0, and r₀ with Ψ(μ_{z,r})≤m(1+η) for x∈E₂, |z-x|≤Lr, r≤r₀. Let x∈E₂ be a density point of E₂ and a Lebesgue point of h (weak limit of R_{μ,ε}1), r_j→0, |z_j-x|≤Lr_j, Ψ(μ_{z_j,r_j})≥m(1-2η), and μ_{z_j,r_j}→ν. Then Ψ(ν)≥m(1-2η), and ν is reflectionless as in the text. Let z∈ℝ^d, r>0. If ν(B(z,Lr))>0 (open ball), then for large j there is x_j∈E₂ with |x_j-(z_j+r_jz)|<Lr_jr, because μ(B(x,Tr_j)∖E₂)=o(r_j^s); so Ψ(μ_{z_j+r_jz,r_jr})≤m(1+η), and Ψ(ν_{z,r})≤m(1+η) by continuity. If ν(B(z,Lr))=0, then Ψ(ν_{z,r})≤m_1/2. Finally η→0. ∎

**F10 (to be fixed; meaning of Theorem 6). (MD) is equivalent to the non-existence of *all* non-zero reflectionless measures with growth, so Theorem 6 is not a new reduction of N045.**
*Proof of the equivalence, for a fixed pair (s,d).* Let ν≠0 be reflectionless with ν(B(x,r))≤r^s for all balls, and m=sup_{x,r}F_ν(x,r)∈(0,∞). Choose (x_j,r_j) with F_ν(x_j,r_j)→m and put ν_j=r_j^{-s}ν(x_j+r_j·). These measures are reflectionless with growth 1, F_{ν_j}≤m and F_{ν_j}(0,1)→m. A weak limit ν_∞ is reflectionless with growth 1 (the step "Limits" of Theorem 6), F_{ν_∞}≤m everywhere and F_{ν_∞}(0,1)=m>0. So (MD) fails as soon as one non-zero reflectionless measure with growth exists; the converse is trivial. ∎
Hence (MD) for s∉ℤ is exactly a positive answer to Question 1.2(a) of Jaye–Nazarov II (problem N052(a)), and "N045 follows from the non-existence of non-zero reflectionless measures" is Theorem 1.1 of arXiv:1309.6661, which the sheet of N045 already quotes. (The hypotheses are the same too: if limsup r^{-s}μ(B(x,r))≥δ on a compact set E₂ with μ(E₂)>0, then ℋ^s(E₂)≤C_sμ(E₂)/δ<∞ by Mattila, Theorem 6.9(2), so μ|_{E₂} is s-dimensional in the sense of Jaye–Nazarov.) The maximality is a normalization that one gets for free by compactness, like the extremal measure of Jaye–Nazarov II, Proposition 8.1, which maximizes |R_ν(1)|. It may be useful in a proof, but it does not make the statement that has to be proved weaker. So (MD) is known exactly where N052(a) is known: for 0<s<1 (Prat–Tolsa, with F3), for d-1<s<d (Jaye–Nazarov), **and for 1<s<4/3+η_d, d≥3 (Theorem I on the project's sheet N052)**; the ledger and remark (b) omit the last case.
*Fix.* Say this in the status paragraph, the ledger, after Theorem 6 and in Section 9(c), for example: "(c) (Jaye–Nazarov) For s∉ℤ problem N045 follows if there is no non-zero reflectionless measure with ν(B(x,r))≤r^s for all balls; by compactness it is enough to exclude those whose Gaussian density r^{-s}∫e^{-|x-y|²/2r²}dν(y) has a maximum over all (x,r). By (b) such a measure is not homogeneous about a point at which the maximum is attained."

**F11 (to be fixed; credit inside the project).** (a) Theorem 1 has a precursor that is not cited: sheet N055, "Isolated clusters are nearly flat", = Theorem C of `paper/reflectionless-growth`. There the same mechanism (tidal tensor of the far masses; tr(P·DK(w))≥(k-s-1)|w|^{-s-1} for projections P of rank k) gives the same dimension ⌊s⌋+1 for a cluster that is separated by an *empty* annulus, with an explicit error O(ρ₁/ρ₂) in the second moment. New in Theorem 1: no empty annulus is needed, only m≤cA^{s+1}r^s; the price is a qualitative conclusion for most of the mass in a much smaller ball. (b) Theorem 3 should be compared with Theorem C(iii) on the sheet N052 (conical n-AD-regular reflectionless measures are flat for the "good" pairs of integers, without an assumption on the maximum) and with N060, item (33)(iii). (c) Theorem 4 with k=1, N=2 lies in the range of N060 (d=2, s=1.4250516…∈(d-1,d)): it is a homogeneous reflectionless measure that is not a product measure; the sheet of N060 knows only the concentric spheres of its item (11) as examples of this kind. This is a new example for N060 and should be mentioned there.

**Cosmetic.**
K1. Theorem 1: take closed balls (or |y-x₀|≥Nr in A); otherwise the sphere |y-x₀|=Nr is counted nowhere.
K2. Status paragraph: "its support is close to an affine subspace" – correct is "all but a small part of its mass in the smaller ball is close to …".
K3. Theorem 4: the statement should say how the principal value is taken at ∞ (the integral converges there only conditionally): lim_{T→∞} over |y|<T, or over |x-y|<T, which gives the same (the difference is O(|x|/T)).
K4. (3.3): for k=1 there is no region in which the gradient can be taken under an absolutely convergent integral (it would need a<k-1). Say: for 0<a<k the distribution gradient of |u|^{-a} is the principal value -a·u|u|^{-a-2}, because the boundary terms are O(ε^{k-a}).
K5. Theorem 6, limits: ∫φdν_j≠0, so ⟨Rν_j,φ⟩ depends on the choice of a and B; use the right side of (1.1) with fixed a, B, which is linear in φ and converges.
K6. Theorem 3: say that F≤Θ implies ν(B(x,r))≤e^{1/2}Θr^s, so that (1.1) can be used.
K7. Remark "Meaning" after Theorem 2 is heuristic and should be marked so (the correlation is ½(ρ/ρ')Σ_eA_e(𝔉-A_e) up to normalization); the statement on equality for locally finite measures has no proof.

## 3. The points that decide the validity (own derivations)

**3.1 Theorem 1: the inner force.** Let x₀=0, r=1, growth 1, B=B(0,N), m=ν(B), x good with radius ρ∈[θ,t], β=ν(B(x,ρ)), so ν(B(x,2ρ))≤Dβ and 0≤φ_x≤1/β, Lip φ_x≤1/(ρβ), supp φ_x⊂B(x,2ρ). The integrand of I_x=½∬_{B×B}K(y-z)(φ_x(y)-φ_x(z))dνdν is symmetric in (y,z) and is 0 if y,z∉B(x,2ρ). Hence for every τ>0
|I_x| ≤ ∫_{B(x,2ρ)}[(ρβ)^{-1}∫_{|y-z|<τ}|y-z|^{1-s}dν(z)+β^{-1}τ^{-s}m]dν(y) ≤ D(C_sτ/θ+τ^{-s}m).
The first integral is ≤C_sτ by growth, for s≥1 with dyadic annuli and for s<1 trivially. With τ=κAθ and m≤cA^{s+1} this is ≤D(C_sκ+cκ^{-s}θ^{-s})A. The assumption with A^{s+1} is used exactly here. Let E(y)=∫_{|z|>N}(K(y-z)-K(-z))dν(z)=A(I-(s+1)G)y+O(A/N) for |y|≤2, since |D²K(y-z)|≤C|z|^{-s-2}≤CN^{-1}|z|^{-s-1}. For two good points x,x' the function φ_x-φ_{x'} has mean 0 and support in B(0,2)⊂B(0,N/2), so (1.1) with a=0 gives
0=I_x-I_{x'}+∫(φ_x-φ_{x'})E dν, ∫φ_xE dν=A(I-(s+1)G)x+O(At)+O(A/N).
Dividing by A: |(1-(s+1)g_i)(x-x')·e_i|≤κ₂=C(κ₁+t+1/N) for every eigenvector e_i of G. An arbitrary constant vector (R_ν=b on the support) cancels in the difference. A is never compared with 1 except in A≤1, so small A is no problem.

**3.2 Theorem 3: the vector b.** Let G_a=∇U_a. For Lipschitz φ with compact support put L_a(φ)=∫φG_adν. Splitting the r-integral at 1,
L_a(φ)=½∬K_{a,1}(x-y)(φ(x)-φ(y))dνdν-∫φ(x)∫_1^∞∇F(x,r)dr dν(x).
As a→0 the first term converges (|K_{a,1}|≤c₀|K|, Gaussian decay for |u|≥1, |K(u)||φ(x)-φ(y)|≤C|u|^{1-s}), the second does not depend on a and is finite because |∇F|≤C|x|/r². So L(φ)=lim L_a(φ) exists for all φ, not only for those with mean 0. For ∫φdν=0, L(φ)=c₀⟨Rν,φ⟩=0: write L_a(φ)=lim_{T→∞} of (1.1) with K_{a,T} instead of K and use |K_{a,T}|≤c₀|K|, |∇K_{a,T}(u)|≤C|u|^{-s-1}. Hence L(φ)=b∫φdν. In (3.1) take the i-th component of L_a(x_iψ), sum over i and let a→0: ∫Uψdν=∫b·xψdν, so U=b·x on supp ν (U is continuous). Finally ∫y e^{-|y|²/2}dν=∇F(0,1)=0 and U≥0 give U=0 on supp ν, so F(x,r)=Θ there, because the integrand Θ-F≥0 is continuous in r.
*Remark (not needed).* ∇F(0,1)=0 holds for every homogeneous reflectionless ν with growth: with φ_λ=φ(·/λ), ∫φdν=1, the function λ^{-s}φ_λ-φ has mean 0, and G_{a,T}(λx)=G_{a/λ,T/λ}(x) gives 0=lim_{a→0}lim_{T→∞}∫φ(G_{a/λ,T/λ}-G_{a,T})dν=log λ·∇F(0,1).
*Test.* For the cones of Theorem 4 (k=1) symmetry gives b=0; so U must vanish on supp ν exactly at s=s(1,N). Program potential_check.py: U(x)/|x|=-6e-10 (N=2, s=1.4250516) and -1e-9 (N=3, s=1.6165105), but 0.87, -1.11 and 1.57, -2.49 for s∓0.1. This confirms the step U=b·x and Theorem 4 together.
*Light cone.* Here U=c(|x'|²-x₄²)₊/|x'| (harmonic off the cone, homogeneous of degree 1), so on the cone R_ν is half of the outer normal derivative of U (up to a factor), a normal field of constant non-zero length and not a constant vector: the cone is not reflectionless.

**3.3 Theorem 5: the identity (3.4).** r²=t, G_r(x)=e^{-|x|²/(2t)}, g_t=(2πt)^{-d/2}G_r, F(ν,x)=r^{-s}∫G_r(x-y)dν(y). For covariant J put
h(ν,y)=∫g_t(x)F(ν,x)^{-1}r^{-s}[∇G_r(x-y)·J(ν,x)+G_r(x-y)div J(ν,x)]dx.
Then ∫h(ν,y)dν(y)=∫g_tF^{-1}div(FJ)dx=∫g_t(div J+v·J)dx. By covariance (F(ν-y,x)=F(ν,x+y) etc.) and the substitution x+y→x,
h(ν-y,-y)=∫g_t(x-y)F(ν,x)^{-1}r^{-s}[∇G_r(x)·J(ν,x)+G_r(x)div J(ν,x)]dx, and r^{-s}∫g_t(x-y)dν(y)=(2πt)^{-d/2}F(ν,x).
So ∫h(ν-y,-y)dν(y)=∫(∇g_t·J+g_tdiv J)dx=∫div(g_tJ)dx=0, and (ii) gives E∫g_t(div J+v·J)dx=0. (ii) is stated for h≥0; with the integrability of F2 it holds for this h. With J=∇C_{ij}: ⟨ΔC+v·∇C⟩=0, with J=v: ⟨Δℓ+|v|²⟩=0. Dilation invariance: E∫g_t(x)C_r(ν,x)dx=E∫g_1(x)C_1(ν,x)dx for all t, and t∂_t of the left side is ⟨½tΔC+tC_t⟩=⟨t(ΔC+v·∇C)+C²-C⟩. So ⟨C²⟩=⟨C⟩ as matrices; in the same way ⟨tΔℓ⟩=-δ and ⟨tr C⟩=d-δ=s. ∎
Properties (i), (ii) for weak limits of μ_{x,r}, x∼μ/‖μ‖, log r uniform on long intervals, μ with growth: (ii) is exact for every fixed r (symmetry of μ×μ), and it says that the measure P(dν)ν(dy) is invariant under (ν,y)→(ν-y,-y); tested with continuous functions with compact support in y this passes to limits. The condition on log ν(B(0,1)) does not follow and has to be assumed, as the text does.
*Test* (cov_identity_check.py, no symmetry of the set): three maps of ratio 0.3 in the plane, s=0.912489: ⟨C⟩=(0.44047, 0.05638; 0.05638, 0.47202)=⟨C²⟩, trace 0.912487; middle thirds: ⟨C⟩=⟨C²⟩=0.630930=s.

**3.4 Theorem 6.** *(3.5).* If dist(z,E₂)≤Lr, there is x∈E₂ (compact) with |z-x|≤Lr, and F_{μ₂}(z,r)≤F_μ(z,r)≤m(1+η) for r≤r₀. If dist(z,E₂)>Lr, then F_{μ₂}(z,r)≤e^{-L²/4}r^{-s}∫e^{-|y-z|²/(4r²)}dμ≤C₁e^{-L²/4}≤m_1≤m, where C₁ depends only on C₀ and s. L is chosen from m_1 (that is, from μ) before m=m_L and η, so there is no circle. The supremum over z near the support, not only over z∈supp μ, is needed: the maximum in (MD) is over all of ℝ^d.
*Lower bound.* μ(B(x,Tr)∖E₂)=o(r^s) at density points of E₂ and the tail is O(e^{-(T-L)²/4}), so F_μ-F_{μ₂}→0 uniformly for |z-x|≤Lr.
*Equation.* With h=w-lim R_{μ₂,ε}1 in L²(μ₂): |⟨Rμ₂,φ((·-z_j)/r_j)⟩|≤‖φ‖_∞∫_{B(x,(T+L)r_j)}|h-h(x)|dμ₂=o(r_j^s) for ∫φ((·-z_j)/r_j)dμ₂=0, and ⟨Rν_j,φ⟩=r_j^{-s}⟨Rμ₂,φ((·-z_j)/r_j)⟩=o(1). For ∫φdν=0 one uses φ-c_jχ, c_j→0, and the right side of (1.1) with a fixed ball. *Bounds for the limit:* for fixed (z,r), r_jr≤r₀ for large j, so F_ν(z,r)≤m(1+η) for all r>0, also for large r. So ν^{(η)} has F≤m(1+η), F(0,1)≥m(1-2η), uniform growth C₀; the limit η→0 has F≤m=F(0,1)>0. ∎
The order of the limits is therefore correct. The theorem holds for all 0<s<d, also for integers.

## 4. Does this answer the question of the sheets?

No, and the target says so. N041 asks for the Wolff energy bound with the exponent 2, N045 for the unboundedness of R^s_μ for s-dimensional μ, s∉ℤ; both stay open exactly for the pairs that were open before (d≥58, s>14, d-s>14). What the target adds: (i) Theorem 6 does not add a new reduction: (MD) is equivalent to the non-existence of non-zero reflectionless measures with growth (F10), and N045 (not N041) was already reduced to this by Jaye and Nazarov. (ii) (MD) holds for homogeneous measures with the maximum at the vertex (Theorem 3), and as a whole it is known for s<1, 1<s<4/3+η_d and d-1<s<d (F10). (iii) Theorem 1 describes the light parts of a reflectionless measure; for s<d-1 it is not empty as a statement, but I know no reflectionless measure with growth that is not flat, so I know no example in which it says something non-trivial about an exact reflectionless measure; its use is the version for bounded R_μ (remark (a)). (iv) Theorem 4 (with F7) shows which hypotheses cannot be dropped. For N041 one would need (MD) with a slowly growing factor and a second non-existence theorem, as in arXiv:1602.02821; the target says this correctly in remark (a) after Theorem 6. The reduction of N045 to (ML) is only a sketch and has one more gap (F6).

## 5. Novelty and credit (short search, 29 December 2026)

* Theorem 6: the blow-up scheme and the reduction are due to Jaye and Nazarov (arXiv:1309.6661, Theorem 1.1 and Section 5; arXiv:1507.08329, Section 5); almost extremal places are used in arXiv:1507.08329 (Lemma 4.5, "senior" cubes) and arXiv:1602.02821. The maximality of the Gaussian density is a compactness remark (F10). So the statement is not new in substance; the direct proof for sets of finite measure is short and correct.
* Theorem 3: not found. The step "constant density at all points of the support" is the notion of a uniform measure (Marstrand, Preiss; Kowalski–Preiss for the light cone); by Marstrand's theorem (3.2) alone gives s∈ℤ. The proof in the target does not need these theorems.
* Theorem 4: not found (new also for N060, F11(c)). Reflectionless measures without the growth bound were known (Lebesgue measure, hyperplanes, periodic families of hyperplanes for d-1<s<d: arXiv:1602.02821, Section 5). New are the homogeneity of degree s and ν(B(0,r))=Cr^s.
* The measure (y₁)₊^βℋ^j of F7 is the half-space solution of the fractional obstacle problem (density dist^{1-α}, 2α=j+1-s; see Serfaty, arXiv:2407.21194, Section 2.4, for the link with Riesz energies); not new.
* Theorem 5: known formula for the derivative of the matrix of mean square errors (Payaró–Palomar), as the target says. The trace part for self-similar measures is contained in the results on the MMSE dimension: Y. Wu, S. Verdú, IEEE Trans. Inform. Theory 57 (2011), 4857–4879 (snr·mmse oscillates about the information dimension); this should be added.
* Theorem 2: elementary; I did not find it in the literature. Theorem 1: the version with an empty annulus is in this project (F11); the version here not found elsewhere.
* Quotations that I compared with the sources and found correct: Vihtilä's theorem (as quoted in Jaye–Nazarov II), Question 4.10 of arXiv:2607.16457 (it is for 2≤n≤d-1), Proposition 9.2 and the remark on Sections 10–16 in arXiv:1602.02821, the abstract of arXiv:2512.14534. Not checked: DOI 10.83295/x64v-efgw (Theorem 6.4), Section 6 of the target (ideas I1–I12 and their numerical experiments), the ranges of settled pairs.

**Programs** (`n041_audit_code/`, each with its output): `cones_check.py`, `weak_form_check.py`, `weak_form_vertex_check.py`, `potential_check.py` (Theorem 4 and the key step of Theorem 3); `cov_identity_check.py`, `misc_check.py` (Theorems 5 and 2); `soft_edge_check.py` (F7). They are evidence only; no verdict depends on them.
