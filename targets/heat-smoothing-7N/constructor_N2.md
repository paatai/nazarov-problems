Curated by Paata Ivanisvili

# N213, constructor A, third text: weights of degree O(k) do not exist for general |f|, for any p > 2

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7N/` (written in `targets/heat-smoothing-7/`).
Times (PT): found Wednesday 30 December 2026, 05:45; numerical test of the key constant 05:53; this text 05:56.
**Corrected version, 30 December 2026, 06:37 PT:** the audited text (md5 8dec9cc9b29f036b0674b61ac2ddc10a) with the changes of Issues 7 to 11 of `audit_hostile_N.md`, and with Lemma S of the audit as a new Section 12; no statement of a theorem was changed.

**Status: NEGATIVE RESULT ON A METHOD (complete proof; hostile audit VALID WITH FIXES, blind reconstruction PROVED at level 1; see AUDIT.md).** The conjecture is neither proved nor refuted for any p > 2. No external theorem is used for Theorem N5 (Lemma S in Section 12 uses one).
This text extends Theorem N2 of `constructor_N.md` (there 2 < p < 4, any low-degree weight) to all p > 2, for weights that are sums of squares.

## 1. Claims (self-contained)

> **Setting.** γ is the standard Gaussian measure on ℝⁿ, E its mean. For V > 0 smooth and bounded, with bounded derivatives, and 1 < q < ∞ put k_q(V) = E|∇V^{q/2}|²/E V^q. For V = |f|² and p = 2q this is, up to a factor depending on p, the p-energy of |f|.
>
> **Theorem N5.** Let 1 < q < ∞ and q' = q/(q−1). For all c > 0 and C < ∞ there are n and a smooth V > 0 on ℝⁿ, bounded with bounded derivatives, 0 < k = k_q(V) < ∞, such that
>   E V|ψ|² ≤ c‖V‖_{L^q(γ)}‖|ψ|²‖_{L^{q'}(γ)}   for every polynomial ψ on ℝⁿ of degree ≤ Ck with values in a Hilbert space.
> The same is true on {−1,1}ⁿ with the uniform measure, k = E RΔR/E R², R = V^{q/2}, and degrees of Walsh expansions.

Meaning. Let f be a tail function of level d and p = 2q > 2. If V = |f|² had a weight W = |ψ|², deg ψ ≤ Ck, with E VW ≥ c‖V‖_q‖W‖_{q'}, for every tail function f, then in Gauss space k ≥ c'd would follow for all tail functions f of level d (Lemma S: fψ is a tail function of level d−deg ψ in L², ∇ψ is controlled by the Bernstein inequality in L^{2q'}, arXiv:2609.32851, and a tensor power removes the constant). This is statement (***) of the working notes of Lines A and P.
Theorem N5 says that (***) is false for general V, for every p > 2. It does not decide (***) for V = |f|² with a tail function f of level d much larger than k. So a proof on these lines has to use already for the weight that f is a tail function.

## 2. Ledger
- Theorem N5: [proved], sections 3–8.
- Key constant of Lemma 1 (largest frequency √(2D/s) near the origin of polynomials of degree D that are bounded in L^s(γ)): [numerical] `code_A/local_freq.py`: the quantity sup E cos(ry)|ψ|²/‖ψ‖²_{L^s}, deg ψ ≤ D, computed with coinciding upper and lower bounds,
  is ≤ 0.001 for D ≤ 0.5·D_c and between 0.15 and 0.31 for D = D_c := (s/2)r²/4 (s = 2.2, 3, 4 for r² = 60; s = 2.2, 3 for r² = 120; the case s = 4, r² = 120 was not finished).
- The iterated example itself was not computed numerically (its dimension is huge).

## 3. Notation and the two properties
Fix q, s := 2q' ∈ (2,∞), so s/2 = q' > 1 and (s/2)' = q. H denotes Hilbert spaces (they may change), |·| the norm of H. 𝕋^m = (ℝ/2πℤ)^m, "avg" = mean over 𝕋^m. Q = [−½,½)^m.

**G(D,ε)** for a bounded continuous U on ℝ^m: |E U|ψ|²| ≤ ε‖ψ‖²_{L^s(γ;H)} for all H and all H-valued polynomials ψ of degree ≤ D.

**T(F,ε)** for a continuous U on 𝕋^m: |avg U|Φ|²| ≤ ε(avg|Φ|^s)^{2/s} for all families Φ = (φ_κ)_{κ∈Q}, φ_κ(θ) = Σ_{l∈ℤ^m, |l+κ|²≤F} c_l(κ)e^{il·θ}, c_l(κ) ∈ H, |Φ|² := ∫_Q|φ_κ|²dκ.

**Start.** U = cos θ on 𝕋¹ has T(F,0) for every F < 1/4: two different integers l, l' cannot both satisfy |l+κ| < ½, so every |φ_κ|² is constant.

## 4. Polynomials bounded in L^s(γ)
**Lemma 1.** Let p be an H-valued polynomial of one variable of degree ≤ D, D ≥ 1, and M = sup_{t∈ℝ}|p(t)|e^{−t²/2s}. Then |p(t+iη)| ≤ M exp(t²/2s+|η|√(2D/s)) for real t, η, and M ≤ C_sD^{1/2s}‖p‖_{L^s(γ)}.
*Proof.* Let a = √(2sD), Ω'(ζ) = (ζ−√(ζ²−a²))/s on ℂ∖[−a,a] (root ~ ζ at ∞), 𝒰 = Re Ω, 𝒰(0) = 0. On the cut Re Ω' = t/s, so 𝒰(t) = t²/2s for |t| ≤ a; for |t| > a 𝒰(t) ≤ t²/2s. 𝒰 is continuous, harmonic off the cut and 𝒰 = D log|ζ|+O(1) at ∞ since Ω' ~ a²/(2sζ).
log|p| is subharmonic and ≤ D log|ζ|+O(1). By the maximum principle in ℂ∖[−a,a], log|p| ≤ log M+𝒰. For η > 0: ∂_η𝒰 = (Im√(ζ²−a²)−η)/s. With w = ζ²−a², (Im√w)² = (|w|−Re w)/2, which is decreasing in t² and equals a²+η² at t = 0. So ∂_η𝒰 ≤ (√(a²+η²)−η)/s ≤ a/s = √(2D/s).
This gives the first claim; it also shows that M is attained at some t_0 with |t_0| ≤ a. Put ρ = (1+√D)^{−1}. For |t−t_0| ≤ ρ Cauchy's estimate on the circle of radius ρ and the first claim give |p'(t)| ≤ C_s√D·Me^{t_0²/2s}, because (|t_0|+2ρ)²−t_0² ≤ 4ρa+4ρ² ≤ C_s and ρ√(2D/s) ≤ C_s.
So |p| ≥ ½Me^{t_0²/2s} on an interval of length c_sD^{−1/2} around t_0, where also e^{−t²/2} ≥ c_se^{−t_0²/2}. Hence ∫|p|^sdγ ≥ c_sM^sD^{−1/2}. ∎

**Lemma 2.** Let m ≥ 1, 0 < F' < F. There are c, C > 0 (depending on m, s, F, F') such that for r ≥ 1, every H-valued polynomial ψ on ℝ^m of degree ≤ (s/2)r²F' with ‖ψ‖_{L^s(γ)} ≤ 1 and G := ψ·(dγ/dy)^{1/2}:  ∫_{|ξ|≥r√F}(1+|ξ|)^{2m}|Ĝ(ξ)|²dξ ≤ Ce^{−cr}. (Ĝ unitary Fourier transform.)
*Proof.* Let D = max(1,(s/2)r²F') and e a unit vector. On every line in direction e Lemma 1 (η = 1) gives ∫|ψ(y+ie)|²dγ(t) ≤ e^{2√(2D/s)}M²∫e^{t²/s}dγ(t), M² ≤ C_sD^{1/s}(∫|ψ|^sdγ(t))^{2/s}, and ∫e^{t²/s}dγ < ∞ because s > 2. Integrate over the orthogonal variables (Jensen, 2/s ≤ 1); γ is rotation invariant. Since
|exp(−(t+i)²/4)|² = e^{1/2}e^{−t²/2},  ∫e^{−2e·ξ}|Ĝ|²dξ = ∫|G(y+ie)|²dy ≤ C_sD^{1/s}e^{2r√F'+C}. Choose δ with (1−δ)√F > √F' and finitely many unit vectors e such that every ξ has one with −e·ξ ≥ (1−δ/2)|ξ|. Sum over them. ∎

## 5. From the torus to Gauss space: the admissible degree is multiplied by q'r²
**Proposition A.** Let U ∈ C(𝕋^m), |U| ≤ 1, have T(F,ε), 0 < F' < F, η > 0. For r ≥ r_0 the function y ↦ U(ry) on ℝ^m has G((s/2)r²F', ε+η).
*Proof.* Let ψ, G be as in Lemma 2. For any G ∈ L²(ℝ^m;H) put φ_κ[G](θ) = r^{m/2}Σ_{l∈ℤ^m}Ĝ(r(l+κ))e^{il·θ}. By Poisson summation (Zak transform)
  |Φ[G](θ)|² := ∫_Q|φ_κ[G](θ)|²dκ = (2π/r)^mΣ_{k∈ℤ^m}|G((θ+2πk)/r)|²,  hence  E U(ry)|ψ|² = ∫U(ry)|G|²dy = avg U|Φ[G]|².
Split Ĝ at |ξ| = r√F: G = G_1+G_2, Φ_i = Φ[G_i]. Φ_1 is a family as in T(F,ε). By Cauchy–Schwarz (Σ(1+|l|)^{−2m} < ∞) and Lemma 2, sup_θ|Φ_2(θ)|² ≤ C∫_{|ξ|≥r√F}(1+|ξ|)^{2m}|Ĝ|²dξ ≤ C'e^{−cr}.
By Hölder for sums, |Φ[G](θ)|^s ≤ [(2π/r)^mΣ_kγ(y_k)|ψ(y_k)|^s]·[(2π/r)^mΣ_kγ(y_k)]^{s/2−1}, y_k = (θ+2πk)/r (γ also denotes the density); the second factor tends to 1 uniformly in θ, and the mean of the first is ∫|ψ|^sdγ ≤ 1. So (avg|Φ[G]|^s)^{1/s} ≤ 1+o(1), and the same for Φ_1.
Therefore |E U(ry)|ψ|²| ≤ |avg U|Φ_1|²|+2‖Φ[G]‖_2‖Φ_2‖_2+‖Φ_2‖_2² ≤ ε(1+o(1))+o(1), uniformly in ψ. ∎

## 6. From Gauss space to a torus: no loss
**Proposition B.** Let U ∈ C(ℝ^m), |U| ≤ 1, have G(D,ε), 0 < F < D, η > 0. For M ≥ M_0 the function θ ↦ U(x(θ)) on 𝕋^{mM}, x_i(θ) = √(2/M)Σ_{j=1}^Mcos θ_{ij}, has T(F,ε+η).

**Lemma 3.** Let J = J_1⊔…⊔J_m be finite, M−C_0 ≤ |J_i| ≤ M, x_i = √(2/M)Σ_{j∈J_i}cos θ_j on 𝕋^J, and φ an H-valued trigonometric polynomial with frequencies l ∈ ℤ^J, Σ_j|l_j| ≤ L. There is a polynomial ψ on ℝ^m of degree ≤ L with values in a Hilbert space, ‖ψ‖_{L²(γ)} ≤ C_{L,m}‖φ‖_2, such that for every polynomial P
  |avg P(x)|φ|²−E_γP|ψ|²| ≤ C(P,L,m,C_0)M^{−1}‖φ‖_2².
*Proof.* On L²(𝕋) with basis e_l let a^+e_0 = ½(e_1+e_{−1}), a^+e_l = ½e_{l+sgn l} (l ≠ 0), a^- = (a^+)*. Then cos θ = a^++a^-. Put A_i^± = √(2/M)Σ_{j∈J_i}a_j^±, so x_i = A_i^++A_i^-; A_i^± changes Σ|l_j| by ±1, and A_i^-(e_0⊗…⊗e_0) = 0. [a^-,a^+]e_0 = ½e_0, and [a^-,a^+]−½ is bounded and maps span(e_l, l ≠ 0) into itself.
On vectors with Σ|l_j| ≤ l at most l coordinates are not in the state e_0, so [A_i^-,A_{i'}^+] = δ_{ii'}+O((C_0+l)/M) there, while the A_i^+ commute with each other. By induction ‖A_i^±‖ ≤ C_l on these spaces. For exact canonical commutation relations every φ with (A^-)^αφ = 0 for |α| > L is φ = Σ_{|α|≤L}(α!)^{−1/2}(A^+)^αχ_α,
  χ_α = (α!)^{−1/2}Σ_{|β|≤L}((−1)^{|β|}/β!)(A^+)^β(A^-)^{α+β}φ,  and  <φ,P(x)φ> = Σ_{α,β}<χ_α,χ_β>E_γPh_αh_β (h_α normalised Hermite polynomials);
these are consequences of the commutation relations, used finitely many times. In our case each use produces an error O(1/M) in operator norm on vectors with bounded Σ|l_j|. So with the same formula for χ_α the function ψ = Σ_{|α|≤L}h_αχ_α has the stated properties. ∎

*Proof of Proposition B.* Choose ϑ ∈ (0,½) with F/(1−ϑ)² ≤ D and let L = ⌊F/(1−ϑ)²⌋ ≤ D. Suppose the claim fails: there are η_0 > 0, M → ∞ (along a sequence) and families Φ = Φ^{(M)} with (avg|Φ|^s)^{1/s} ≤ 1, frequencies |l+κ|² ≤ F and |avg U(x)|Φ|²| ≥ ε+η_0.
(1) *Special coordinates.* If φ_κ ≠ 0 then Σ_jκ_j² ≤ F, because |l_j+κ_j| ≥ |κ_j|. So S_κ = {j: |κ_j| > ϑ} has at most C_0 = F/ϑ² elements. For j ∉ S_κ, l_j ≠ 0: |l_j+κ_j| ≥ (1−ϑ)|l_j|, hence Σ_{j∉S_κ}|l_j| ≤ Σ_{j∉S_κ}l_j² ≤ F/(1−ϑ)², i.e. ≤ L.
Regard φ_κ as a function of the θ_j, j ∉ S_κ, with values in L²(𝕋^{S_κ};H), and apply Lemma 3 with x^{(κ)} = the sums over j ∉ S_κ. This gives ψ_κ of degree ≤ L. Let Ψ = (ψ_κ)_κ, 𝒲_M = |Ψ|² = ∫_Q|ψ_κ|²dκ, a non-negative polynomial of degree ≤ 2L on ℝ^m with E_γ𝒲_M ≤ C.
(2) *Moments.* |x−x^{(κ)}| ≤ C/√M, and x has uniformly bounded exponential moments under |Φ|²dθ: avg e^{λ|x|}|Φ|² ≤ (avg e^{λq|x|})^{1/q} ≤ C_λ by Hölder. So avg P(x)|Φ|² = E_γP𝒲_M+o(1) for every polynomial P.
(3) *Limit.* The 𝒲_M lie in a bounded set of a finite dimensional space; pass to a subsequence with 𝒲_M → 𝒲. The images μ_M of |Φ|²dθ under x have uniformly bounded exponential moments and their moments converge to those of 𝒲γ, which is determined by its moments. So μ_M → 𝒲γ weakly and avg U(x)|Φ|² → E_γU𝒲.
For continuous u ≥ 0 with compact support E_γu𝒲 = lim avg u(x)|Φ|² ≤ lim(avg u(x)^q)^{1/q} = ‖u‖_{L^q(γ)} (central limit theorem), so ‖𝒲‖_{L^{q'}(γ)} ≤ 1.
(4) By G(D,ε), |E_γU𝒲_M| ≤ ε‖𝒲_M‖_{q'} → ε‖𝒲‖_{q'} ≤ ε. So lim|avg U(x)|Φ|²| ≤ ε, a contradiction. ∎

## 7. Iteration
Fix δ ∈ (0,1) with λ := (1−δ)²q' > 1 (possible since q' > 1). Let ε > 0 and J ≥ 1. Start with cos θ on 𝕋¹ and F_0 = (1−δ)/4. Apply alternately A (with F' = (1−δ)F and a large r_j) and B (with F = (1−δ)D and a large M_j), J times A and J−1 times B, with errors η ≤ ε/2J. The result is a smooth function U_J on some ℝ^n, |U_J| ≤ 1, with
  **G(D_J,ε),  D_J = ¼λ^J∏_{j≤J}r_j².**
(Each A multiplies the number by (1−δ)q'r_j², each B by (1−δ); F_0(1−δ)^{2J−1}q'^J = ¼λ^J.) All functions are compositions of cosines and sums, so they are smooth with bounded derivatives.
*Energy.* As r → ∞, E_γ|∇(U(ry))|² = r²E_γ|∇U|²(ry) = r²(1+o(1))avg|∇U|². As M → ∞, avg|∇_θU(x(θ))|² = avg Σ_i|∂_iU(x)|²(2/M)Σ_jsin²θ_ij → E_γ|∇U|². So with r_j, M_j large enough E_γ|∇U_J|² ≤ 2∏r_j²·avg|∇cos θ|² = ∏r_j².
*Law.* In the same limits the law of U is preserved. So we may assume E(1+½U_J)^q ≥ Λ^q, where 1 < Λ^q < avg(1+½cos θ)^q depends only on q (strict Jensen inequality, q > 1).

## 8. Proof of Theorem N5
Put V_1 = 1+½U_J ∈ [½,3/2]. Then k_q(V_1) ≤ A_qE|∇U_J|² ≤ A_q∏r_j², so D_J ≥ (λ^J/4A_q)k_q(V_1). For m_0 ≥ 1 let V = V_1^{⊗m_0} on (ℝ^n)^{m_0}. The quotient k_q is additive for tensor products: k = k_q(V) = m_0k_q(V_1); k > 0 because V_1 is not constant. ‖V‖_q ≥ Λ^{m_0}.
Let ψ be a polynomial of degree ≤ D_J on (ℝ^n)^{m_0}, W = |ψ|², V^{(i)} = V_1(x_1)⋯V_1(x_i). By G(D_J,ε) in the variable x_i and Hölder,
  |E V^{(i)}W−E V^{(i−1)}W| = ½|E V^{(i−1)}U_J(x_i)W| ≤ (ε/2)E[V^{(i−1)}(E_{x_i}|ψ|^s)^{2/s}] ≤ (ε/2)(3/2)^{i−1}‖W‖_{q'}.
Hence E VW ≤ E W+ε(3/2)^{m_0}‖W‖_{q'} ≤ (1+ε(3/2)^{m_0})‖W‖_{q'} ≤ 2Λ^{−m_0}‖V‖_q‖W‖_{q'} if ε ≤ (2/3)^{m_0}.
Choose m_0 with 2Λ^{−m_0} ≤ c, then ε, then J with λ^J ≥ 4A_qm_0C, so that D_J ≥ Ck. ∎

**The cube.** Let V be as in the theorem for Gauss space, with the constants c/2 and 2C. On {−1,1}^{nN} put V_N(ε) = V(x(ε)), x_i = N^{−1/2}Σ_{j≤N}ε_{ij}. Multiplication by ε_j is a^++a^- with a^+1 = ε_j, a^+ε_j = 0, a^- = (a^+)*, [a^-,a^+]1 = 1. So Lemma 3 and steps (2)–(4) of the proof of Proposition B hold for functions of degree ≤ L on the cube (no special coordinates),
with V in place of U: for N → ∞, E V_N|φ|² ≤ (c/2)‖V‖_q‖|φ|²‖_{q'}+o(1)‖|φ|²‖_{q'} uniformly over φ of degree ≤ 2Ck. By the central limit theorem ‖V_N‖_q → ‖V‖_{L^q(γ)}, and the energies converge: for smooth g, E g(x)Δg(x) = ¼Σ_{i,j}E(g(x)−g(x^{(ij)}))² → E_γ|∇g|². ∎

## 9. Bearing on the question
- For every p > 2 the approach "find a low-degree weight for |f|²" is closed for general f and degrees O(k). With N1 (criterion (D), scalar multipliers) this covers all reductions known to us in which only |f| and functions of low degree enter linearly.
- Mechanism: polynomials bounded in L^s(γ), s > 2, have near the origin only frequencies ≤ √(2D/s), while in L² they reach √D. Each passage torus → Gauss space costs the factor s/2 > 1. This is the dual form of the construction of Heilman and Ivanisvili for 1 < p < 2.
- For exponents s < 2 the factor s/2 is < 1: the construction gives nothing against approximation in L^{p'}, p' < 2, i.e. nothing against the conjecture for p > 2. In particular Line P's analytic families K_w in L^{p'} are not affected, as long as no factor is estimated separately in some L^s, s > 2.
- Nothing follows about the truth of the conjecture.

## 10. Hardest steps for an auditor
1. Lemma 1: the majorant 𝒰 and the bound for ∂_η𝒰 at all t.
2. Proposition A: uniformity in ψ, and that the families Φ include all quasi-momenta κ ∈ Q (this is why T is formulated with κ and why the start is F < 1/4, not F < 1).
3. Proposition B: the special coordinates S_κ, and the use of property G for Hilbert space valued polynomials (Ψ takes values in a direct integral).
4. Lemma 3: that the identities for exact commutation relations survive with error O(1/M) uniformly in φ and |J|.
5. Section 8: order of the choices m_0, ε, J, then r_j, M_j.

## 11. Literature verdict
No source for Theorem N5 is known to me; only the sources quoted in the sheet were compared. The torus/Gauss lifting is taken from Heilman–Ivanisvili [HI26, HI26b], used here for L^s, s > 2, and for squares.

## 12. Why weights for tail functions would be enough (Lemma S, from the hostile audit)

This lemma and its proof are due to the hostile auditor (`audit_hostile_N.md`, Section 3). It was not among the statements of the blind reader; the integrator derived it again step by step. It gives the meaning of (***) in Gauss space. L is the number operator, f_t = e^{−tL}f, and (G) is the statement (G) of item (viii) on the sheet.

**Lemma S.** Let p = 2q > 2, s = 2q′. Suppose that there are c > 0, C < ∞ such that for all n, d and every real tail function f ∈ L^p(γ_n) of level d with finite p-energy k = E|∇|f|^{p/2}|²/E|f|^p there is a Hilbert space valued polynomial ψ ≠ 0 of degree ≤ Ck with E f²|ψ|² ≥ c‖f‖_p²‖ψ‖²_{L^s}. Then there is c′ > 0 depending on p, c, C only with ‖e^{−tL}f‖_p ≤ e^{−c′dt}‖f‖_p for all real tail functions f of level d and t ≥ 0. So k ≥ (p²/(4(p−1)))c′d for every polynomial f in the tail space of level d, that is, (G) of the sheet.

*Proof.* (1) For polynomials ψ of degree ≤ m with values in a Hilbert space ‖|∇ψ|‖_s ≤ B√m‖ψ‖_s, B = 2√(2e). For real ψ this is Theorem 1.2 of arXiv:2609.32851 (s ≥ 2), with the constant B√m/m_s, m_s = (E|g|^s)^{1/s}. For ψ = (ψ_i) apply it to Σg_iψ_i with independent Gaussian g_i and take the mean: the right side gives (B√m)^s‖ψ‖_s^s, the left side is ≥ ‖|∇ψ|‖_s^s by Jensen.
(2) Let f_t = e^{−tL}f and u(t) = E f_t²|ψ|². From −2∇f·∇(fψ²) = −2|∇(fψ)|²+2f²|∇ψ|² (sum over the components of ψ) we get the identity u′ = −2E|∇(f_tψ)|²+2E f_t²|∇ψ|². If deg ψ ≤ m < d, then f_tψ is orthogonal in L² to all polynomials of degree < d−m. So u′ ≤ −2(d−m)u+2B²m‖f_t‖_p²‖ψ‖_s².
(3) Let ‖f‖_p = 1, A ≥ 1, T = A/d, and suppose ‖f_{2T}‖_p > ½. Since (d/dt)log E|f_t|^p = −(4(p−1)/p)k(f_t), some t_0 ∈ [T,2T] has k(f_{t_0}) ≤ C_pd/A, C_p = p²log 2/(4(p−1)). Take ψ for f_{t_0}, m = CC_pd/A, and A so large that m ≤ d/2. By (2) on [t_0−T,t_0], with u(t_0−T) ≤ ‖ψ‖_s²,
u(t_0) ≤ (e^{−A}+2B²CC_p/A)‖ψ‖_s², while u(t_0) ≥ c‖f_{t_0}‖_p²‖ψ‖_s² > (c/4)‖ψ‖_s².
For A ≥ A_0(p,c,C) this is impossible.
(4) So ‖e^{−(2A_0/d)L}f‖_p ≤ ½‖f‖_p for all f, and by iteration ‖e^{−tL}f‖_p ≤ 2e^{−c′dt}‖f‖_p, c′ = (log 2)/(2A_0). Apply this to f^{⊗m}, a tail function of level md, take m-th roots and let m → ∞: the factor 2 disappears (this is the argument (C2) ⟹ (C1) of the sheet). The derivative at t = 0 gives the bound for k. ∎

On the cube step (2) holds as an inequality, since (a−b)(aα²−bβ²) = (aα−bβ)²−ab(α−β)²; but I know no Bernstein inequality with √m for the discrete gradient in L^s, s > 2.

*Remark of the integrator.* The proof uses the hypothesis only for functions of the form e^{−tL}g, t > 0, where g is f or a tensor power of f. So for the conclusion (G), which is about polynomials f without Hermite terms of degree less than d, it is enough to have the weights for polynomials f of this kind. The sheet states the lemma in this form.

Source for step (1): F. Chen, S. Chewi, J. Lu, M. S. Zhang, *Sharp Gaussian divergence and Bernstein–Markov inequalities*, arXiv:2609.32851v1 (26 September 2026, preprint), Theorem 1.2.
