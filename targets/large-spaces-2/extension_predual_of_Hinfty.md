Curated by Paata Ivanisvili

# Ball's question for Y = L¹/H¹₀: a positive answer (complete proof; NOT yet read by a second person)

22 December 2026, 00:38 PT. Author: the auditor of `large-spaces-2`. Nothing of this is on a sheet.

**Why.** K. Ball (Handbook of the Geometry of Banach Spaces I (2001), §3.4) asks for which Banach spaces Y the following holds: if unit vectors x_j ∈ Y satisfy ‖Σc_jx_j‖ ≤ M(Σ|c_j|²)^{1/2}, then for every square-summable (w_j) some y* ∈ Y* has |y*(x_j)| > w_j for all j. He suggests the spaces of cotype 2. By `paper/large-spaces`, Proposition 1.8, a positive answer to the finite-dimensional core FD-Q3 of N141 would give this for all Y of cotype 2.
Item (iv) of the sheet N141 gives it if Y is 2-uniformly PL-convex. The standard example of a space of cotype 2 without such a norm is L¹/H¹₀, the predual of H^∞. `paper/hinf-large` treats Y = L¹/H¹₀ only for x_j that come from a Bessel system in H²; its Remark on Ball's question ends with "we do not know the answer" for the general case. Here is the general case.

**Notation.** m is normalized Lebesgue measure on 𝕋, A the disc algebra, Z = L¹(𝕋)/H¹₀ with the quotient norm, Z* = H^∞, ⟨F, y+H¹₀⟩ = ∫Fy dm. C, c are positive absolute constants that may change.

> **Theorem B.** There is an absolute constant c > 0 with the following property. Let x_1, x_2, … ∈ Z (finitely or infinitely many), ‖Σc_jx_j‖ ≤ M(Σ|c_j|²)^{1/2} for finitely supported complex (c_j), and ‖x_j‖ ≥ β > 0. Then for all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ H^∞, ‖F‖_∞ ≤ 1, with |⟨F,x_j⟩| ≥ c(β²/M)a_j for all j. One even gets |Re⟨F,x_j⟩| ≥ c(β²/M)a_j.

If the upper estimate is assumed for real c_j only, it holds for complex c_j with √2M. So Ball's question has a positive answer for Z, as a complex and as a real space, and for all spaces that are isomorphic to subspaces of Z (restrict the functional). In the language of N141: L(K) ≤ C d(K)⁻² for all bodies K = {(⟨F,x_j⟩)_{j≤n} : ‖F‖_∞ ≤ 1} ⊂ B_{ℂⁿ}.

By weak* compactness of the unit ball of H^∞ it is enough to treat finite families j = 1, …, n; we may assume a_j > 0.

## Step 1. A density

Let T : A → ℓ²_n, TF = (⟨F,x_j⟩)_j. Then ‖T‖ ≤ M. By a theorem of Bourgain (Acta Math. 152 (1984), 1–48, Corollary 2.8; short proof: G. Pisier, *A simple proof of a theorem of Jean Bourgain*, arXiv:math/9201228) every bounded operator from A to a Hilbert space is 2-summing, with π₂(T) ≤ C‖T‖. By Pietsch's theorem there is a probability measure ν₀ on 𝕋 with Σ_j|⟨F,x_j⟩|² ≤ C²M²∫|F|²dν₀ for F ∈ A. Let φ₀ be the density of its absolutely continuous part.
*The singular part can be dropped.* Let δ > 0 and let E be a closed set with m(E) = 0 that carries the singular part up to mass δ. By Fatou's theorem there is p ∈ A with p = 1 on E and |p| < 1 on 𝔻̄∖E. Apply the inequality to F(1−p^r) and let r → ∞, then δ → 0: ⟨F(1−p^r),x_j⟩ → ⟨F,x_j⟩ by dominated convergence, F(1−p^r) = 0 on E and → F off E. So

(1) Σ_j|⟨F,x_j⟩|² ≤ C²M²∫|F|²φ₀dm for F ∈ A, and, with the dilations F(rz), r → 1, also for F ∈ H^∞.

## Step 2. A good majorant of the density

Let 𝓜 be the Hardy–Littlewood maximal operator on 𝕋, φ₁ = φ₀+1, ω = (𝓜(φ₁^{3/4}))^{2/3} and φ = ω². Then

- ω ∈ A₁ with an absolute constant (Coifman–Rochberg: (𝓜u)^γ ∈ A₁ for γ < 1; here γ = 2/3);
- φ = (𝓜(φ₁^{3/4}))^{4/3} ≥ φ₁ ≥ max(1,φ₀) a.e., and ∫φ dm ≤ C∫φ₁ dm ≤ C, because 𝓜 is bounded on L^{4/3}.

(A majorant φ ∈ A₂ with ∫φ ≤ C does not exist in general; that φ is the *square of an A₁ weight* is what is needed in Step 5.) Let dν = φ dm, ‖·‖_ν the norm and (f,g)_ν = ∫fḡ dν the scalar product of L²(ν), h the outer function with |h|² = φ, and H²(ν) = {g ∈ L²(ν) : gh ∈ H²}. This is a closed subspace that contains H^∞ as a dense subset (Beurling). We have

(2) w ∈ H^∞, G ∈ H²(ν) ⟹ wG ∈ H²(ν); G ∈ H²(ν), |G| ≤ C a.e. ⟹ G ∈ H^∞.

(For the second: 1/h ∈ H^∞, so G = (Gh)/h ∈ H².) By (1) the functionals F ↦ ⟨F,x_j⟩ extend continuously to H²(ν). So there are ψ_j ∈ H²(ν) with

(3) ⟨F,x_j⟩ = (F,ψ_j)_ν for F ∈ H^∞, and ‖Σc_jψ_j‖_ν ≤ B(Σ|c_j|²)^{1/2}, B = CM.

## Step 3. The functional

Let Φ(z) = ∫₀^{|z|}arctan r dr, z ∈ ℂ. Φ is convex and C¹, ∇Φ(z) = arctan(|z|)z/|z|, |∇Φ| ≤ π/2, and D²Φ(z) ≥ (1+|z|²)⁻¹, because arctan(r)/r ≥ 1/(1+r²). Let 𝒦 = L²(ν)⊖H²(ν) and, for f ∈ L²(ν), λ > 0,

Ψ_λ(f) = min_{k∈𝒦}(∫Φ(f+k)dν + (λ/2)‖k‖_ν²) ≤ ½‖f‖_ν².

Let k = k(f) be the unique minimizer, g = f+k, G = ∇Φ(g), F_λ = G+λk. The first-order condition says (F_λ,κ)_ν = 0 for κ ∈ 𝒦, that is, F_λ ∈ H²(ν). Moreover λ‖k‖_ν² ≤ ‖f‖_ν².

*Comparison.* Let f' ∈ L²(ν) with minimizer k', g' = f'+k'. Expanding both terms of Ψ_λ(f') at (g,k) and using (F_λ,k'−k)_ν = 0,

(4) Ψ_λ(f') ≥ Ψ_λ(f)+Re(F_λ,f'−f)_ν+∫D dν (if f'−f ∈ H²(ν), so that (k,f'−f)_ν = 0), D ≥ |g'−g|²/(2(1+|g|²+|g'|²)).

## Step 4. Maximal signs

Let f_ε = B⁻¹Σε_ja_jψ_j, ε ∈ {−1,1}ⁿ; so ‖f_ε‖_ν ≤ 1. Fix λ and let ε maximize Ψ_λ(f_ε); f = f_ε. Fix j and let f' arise from f by changing the sign ε_j: f'−f = −2B⁻¹ε_ja_jψ_j. As Ψ_λ(f') ≤ Ψ_λ(f), (4) gives 2B⁻¹a_jε_jRe(F_λ,ψ_j)_ν ≥ ∫D dν. Let τ ∈ H^∞, ‖τ‖_∞ ≤ 1, ⟨τ,x_j⟩ = ‖x_j‖. Since τ ⊥ 𝒦 and g'−g = f'−f+(k'−k),

(2B⁻¹a_jβ)² ≤ |(τ,g'−g)_ν|² ≤ ∫|g'−g|²(1+|g|²+|g'|²)⁻¹dν · ∫(1+|g|²+|g'|²)dν ≤ 2∫D dν · (∫φ dm+‖g‖_ν²+‖g'‖_ν²).

With Step 5 (‖g‖_ν, ‖g'‖_ν ≤ C) we get ∫D dν ≥ cB⁻²a_j²β², hence ε_jRe(F_λ,ψ_j)_ν ≥ cB⁻¹β²a_j.

## Step 5. The key bound: ‖g‖_ν ≤ C(1+‖f‖_ν) for all f ∈ L²(ν), λ > 0

*Test functions.* Let w ∈ H^∞. By (2) wF_λ ∈ H²(ν), so (k,wF_λ)_ν = 0. With k = g−f and gḠ = |g|arctan|g| this is

(5) ∫w̄|g|arctan|g|dν + λ∫w̄|k|²dν = ∫w̄fḠdν.

*Choice of w.* Let g ≠ 0. The function |g|ω is in L²(m), with norm ‖g‖_ν. Let u₁ = (𝓜((|g|ω)^{3/2}))^{2/3}. Then u₁ ≥ |g|ω a.e., ‖u₁‖_{L²(m)} ≤ C‖g‖_ν (𝓜 on L^{4/3}), and u₁ ∈ A₁ with an absolute constant (Coifman–Rochberg). So W = u₁/ω satisfies

W ≥ |g|, ‖W‖_ν = ‖u₁‖_{L²(m)} ≤ C‖g‖_ν, W ∈ A₂ with an absolute constant (A₁·A₁⁻¹ ⊂ A₂).

*Lemma (Helson–Szegő).* There is w₀ analytic in 𝔻 with c₂W ≤ |w₀| ≤ 2W on 𝕋 and |arg w₀| ≤ π/2−c₁ in 𝔻, c₁, c₂ > 0 absolute.
Proof. Let q be outer, |q|² = W. By Hunt–Muckenhoupt–Wheeden the Riesz projection is bounded on L²(W) with an absolute constant. So the angle between the analytic functions and the conjugates of analytic functions with mean zero in L²(W) is bounded below: ρ = dist(q̄/q, H^∞) ≤ 1−c. Take a ∈ H^∞ with ‖q̄/q−a‖_∞ ≤ ρ and w₀ = aq² ∈ H¹. Then |1−w₀/W| ≤ ρ on 𝕋; so |w₀| ∈ [(1−ρ)W,(1+ρ)W] and |arg w₀| ≤ arcsin ρ on 𝕋, and in 𝔻 because w₀ is the Poisson integral of its boundary values. ∎

Apply (5) to w = w_η = w₀/(1+ηw₀), η > 0. As Re w₀ > 0, |1+ηw₀| ≥ max(1,η|w₀|); so w_η ∈ H^∞, |w_η| ≤ |w₀|. As 1/w_η = 1/w₀+η, again |arg w_η| ≤ π/2−c₁, so Re w_η ≥ c|w_η|. The real part of (5) gives c∫|w_η||g|arctan|g|dν ≤ (π/2)∫|w_η||f|dν ≤ C‖W‖_ν‖f‖_ν. Let η → 0 (Fatou):

∫|g|²arctan|g|dν ≤ C∫|w₀||g|arctan|g|dν ≤ C‖g‖_ν‖f‖_ν.

Since arctan r ≥ π/4 for r ≥ 1, ‖g‖_ν² ≤ ∫φ dm+C‖g‖_ν‖f‖_ν ≤ C(1+‖g‖_ν‖f‖_ν), and the claim follows. ∎

## Step 6. λ → 0

Take λ → 0 along a sequence with one maximal ε. ‖λk‖_ν ≤ √λ → 0. The functions G are bounded by π/2, so along a subsequence they converge weakly in L²(ν) to some G₀, |G₀| ≤ π/2, and F_λ → G₀ weakly. H²(ν) is weakly closed, so G₀ ∈ H²(ν), and G₀ ∈ H^∞ by (2). By (3) and Step 4, ε_jRe⟨G₀,x_j⟩ = ε_jRe(G₀,ψ_j)_ν ≥ cB⁻¹β²a_j ≥ c(β²/M)a_j. Put F = (2/π)G₀. ∎

## Remarks

1. *What is new compared with `paper/hinf-large`.* There ν = m (φ = 1), and the bound of Step 5 is Corollary "L²" of that paper, by M. Riesz' theorem. New: the density of Bourgain's theorem and the choice of a majorant that is the square of an A₁ weight, for which every v ∈ L²(ν) has a majorant in A₂ of comparable norm.
2. *The disc algebra.* With Lemma W of `audit_hostile_A.md`, Section 6 (also not yet checked), the same functionals give: for x_j ∈ A* (singular parts allowed) with the upper estimate M and ‖x_j‖ ≥ β, and Σa_j² ≤ 1, there is F ∈ A with ‖F‖_∞ ≤ C M β⁻² and |x_j(F)| ≥ a_j for all j. Sketch: A* = Z ⊕₁ M_s(𝕋); use W(z) = lim_{λ→0}Ψ_λ on the first part, Nazarov's functional with the density of ν₀'s singular part on the second; (4) and Step 5 give the strong convexity in the directions x_j that Lemma W requires. So N141 and N142 would have positive answers for A and all systems in A*, not only for Bessel systems in L².
3. *General Y of cotype 2.* By a theorem of Pisier (Acta Math. 151 (1983)) every space of cotype 2 embeds in a space of cotype 2 that satisfies Grothendieck's theorem; so a density as in Step 1 can always be assumed. What is missing in general is Step 5, where the multiplication by analytic functions with values in a sector is used.
4. *Points to attack.* (a) Step 1: the constant in Bourgain's theorem for operators into ℓ²_n does not depend on n. (b) Step 2: exponents 3/4, 2/3, 4/3. (c) (4): the term (λk,f'−f)_ν vanishes because f'−f ∈ H²(ν). (d) Step 5: w₀ is unbounded, w_η is bounded; only |w_η| ≤ |w₀| is used, no maximal function on L²(ν). (e) M enters only through B.
5. *Literature.* Coifman–Rochberg, Proc. Amer. Math. Soc. 79 (1980); Hunt–Muckenhoupt–Wheeden, Trans. Amer. Math. Soc. 176 (1973); Helson–Szegő, Ann. Mat. Pura Appl. 51 (1960); Garnett, *Bounded Analytic Functions*, Ch. IV, VI. One web search for this case of Ball's question (22 December 2026) found nothing; Verreault's survey (arXiv:2203.05540, §5.3) gives only the case L¹. A proper search is still to be made.
