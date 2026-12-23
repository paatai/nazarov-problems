Curated by Paata Ivanisvili

# Second blind reconstruction of `blind_statements_A.md` (N053, third attack)

Tuesday 22 December 2026, times in Pacific time. Started 12:35; first version 13:10 (level 1); hint file opened 13:11; final version 13:31.

## 1. Verdicts

| Statement | Verdict | Level | Quoted |
|---|---|---|---|
| Theorem 1 | **VALID**, own complete proof (Section 5) | 1 | (iii) |
| Theorem 2, γ converges near 0 and is meromorphic in ℂ | **VALID**, complete proof (3.1) | 1 | – |
| Theorem 2, a pole implies ν = D𝓗¹⌞L | **VALID**, complete proof (3.2–3.5) | **2** (hints H2, H3, H5, H6) | (i), (ii) |
| Theorem 3 | **VALID**, complete proof (Section 4) | 1, given Theorems 1, 2 | – |
| Corollary 4 | **VALID**, complete proof (Section 4) | 1, given Theorem 3 | – |
| Corollary 5 | **VALID**, complete proof (Section 4) | 1, given Theorem 2 | – |

No correction of the statements is necessary. The last sentence of Corollary 4 is to be read with the hypothesis of the corollary (existence of flat discs); without it the question is open. The earlier results (iv), (v) are not used.

**What I read.** `blind_statements_A.md` (md5 9103d23fd9cf380b72733e53286a5165), the rules, my own report `blind_reconstruction_A2.md` ([A2]), and from 13:11 on `blind_hints_A.md`. From [A2] I use only the standard facts of Section 2, the polygons of Lemma 1(b) and Proposition 2 (both repeated in 3.1); none of these depends on Theorem 2 or Corollary 5. The draft `blind_reconstruction_A.md` was opened at 13:20, after all proofs below had been written; see Section 7. Nothing else in the folder was opened or listed.

## 2. Conventions and lemmas

E = supp ν, Ω = ℂ∖E, C = C_ν, u = u_ν−λ; K denotes constants. From [A2, Section 2]: ν(B(z,r)) ≤ 2C₀r; |{z ∈ B(0,R): dist(z,E) < δ}| ≤ Kδ, so |E| = 0; |C|+|u| ≤ K(1+log⁺(1/dist(·,E))) on bounded sets, with the scaling invariant form

(2.1) |C(z)−C(z')|+|u(z)−u(z')| ≤ K(1+log(r/dist(z,E))) for z, z' ∈ B(x,r)∖E, x ∈ E, dist(z',E) ≥ cr.

*Lines.* For ν = D𝓗¹⌞L with direction e^{iα} C and u take the values c₀±c and e^{−2iα}(±c)+const on the two sides, c = −iπDe^{−iα}, and (*) holds only with γ = γ_{D,α}, tγ_{D,α}(t) = e^{−2iα}(s cot s−1), s = πDe^{−iα}t. The poles are ke^{iα}/D, k ∈ ℤ∖{0}. So γ_{D,α} determines D, and α mod π.

*Functionals.* For a polynomial P let 𝖯' = P, 𝖯₂' = 𝖯, S_P = π⁻¹∂̄(𝖯(C)), R_P = π⁻¹[∂̄(u𝖯(C))+∂(𝖯₂(C))]. These distributions do not depend on the constants of integration (∂̄u+∂C = 0), vanish off E, and S₁ = ν. For smooth ν they are P(C)ν and uP(C)ν. (*) says R_{e^{tζ}} = γ(t)S_{e^{tζ}} (with u = u_ν−λ). Let c(x,r), λ(x,r) be the means of C, u over B(x,r) with respect to area. By (2.1), for φ ∈ C_c^∞(B(x,r)), |∇^iφ| ≤ r^{−i} (i ≤ 2), and P = (ζ−c(x,r))^j

(2.2) |⟨S_P,φ⟩|+|⟨R_P−λ(x,r)S_P,φ⟩| ≤ K_jr; |c(x,r)−c(y,s)|+|λ(x,r)−λ(y,s)| ≤ K(1+log(r/s)) if B(y,s) ⊂ B(x,2r).

**Lemma 2.1 (weak limits).** *If ν satisfies (*) with (λ,γ), then every weak limit ν' of measures ν_{x_i,r_i}, x_i ∈ E, r_i > 0, is AD-regular with unbounded support and satisfies (*) with some λ' and the same γ.*
*Proof.* C_{ν_{x,r}}(z) = C_ν(x+rz)+a, u_{ν_{x,r}}(z) = u_ν(x+rz)+b with constants a, b. Compose (*) with z ↦ x+rz and multiply by e^{ta}: ν_{x,r} satisfies (*) with (λ+b,γ). If ν_i → ν', then C_{ν_i} → C_{ν'}, u_{ν_i} → u_{ν'} off supp ν', and by (2.1) in L^p_loc for p < ∞. The coefficient of t² gives λ_iπν_i = ∂̄(u_{ν_i}C_{ν_i})+½∂(C_{ν_i}²); so λ_i converges, and all coefficients of (*) converge. ∎

**Lemma 2.2 (supports in a line).** *If ν satisfies the coefficients of t², t³ of (*) and E lies in a line L, then ν = D𝓗¹⌞L.*
*Proof.* Let L = ℝ. Then ν = ρ(x)dx, 0 < c ≤ ρ ≤ K a.e. on E, ρ = 0 off E. As w is real, u_ν = C+(z−z̄)C' up to a real constant, and C(z̄) = conj C(z). C has boundary values C_± in L^p_loc, C_+−C_- = −2πiρ, and (z−z̄)C' → 0 in L^p_loc at ℝ. So u_± = C_±−λ (λ real, changed by a constant). If ∂̄F+∂G = 0 and F, G jump by [F], [G] across ℝ, then [F] = [G]. The coefficient of t² gives [(C−λ)C] = ½[C²], that is (C_+−C_-)(C_++C_-−2λ) = 0. So C_± = λ∓iπρ on E. The coefficient of t³ gives [(C−λ)C²/2−C³/6] = γ₁[C]; with C = λ+c the left side is [c³]/3; so −π²ρ²/3 = γ₁ on E, and ρ = D on E. Let f = C−λ in the upper half-plane; its boundary values are −iπD on E and real off E. So f² has real boundary values; by reflection it is entire, of growth O(log²|z|), hence constant, f² = −π²D². So f is not real anywhere, |ℝ∖E| = 0 and E = ℝ. ∎

**Lemma 2.3 (rectifiable pieces).** *Let Γ be a rectifiable curve with 𝓗¹(E∩Γ) > 0, ν = h𝓗¹⌞E. For 𝓗¹-almost every x ∈ E∩Γ, ν_{x,r} → h(x)𝓗¹⌞T_x as r → 0, T_x the tangent line.*
*Proof.* Up to a null set Γ is covered by countably many C¹ curves; let Γ be one of them. For almost every x ∈ E∩Γ, x is a point of density of E∩Γ in Γ, a Lebesgue point of h on E∩Γ, and 𝓗¹((E∖Γ)∩B(x,r)) = o(r). ∎

## 3. Theorem 2

**3.1. First part (level 1).** *Case A: a Jordan polygon σ ⊂ Ω has a point of E in its interior D_σ.* C and u are smooth near σ. Mollify (*) and use Green's formula in D_σ: N(t) = tγ(t)Δ(t) as formal power series, with the entire functions N(t) = ∮_σe^{tC}(tu dz−dz̄) and Δ(t) = ∮_σe^{tC}dz = 2πiν(D_σ)t+…, ν(D_σ) > 0 (this is [A2, Proposition 2]). So γ = N/(tΔ).
*Case B: there is none.* Then E contains a continuum with more than one point. Otherwise let x ∈ E. Then {x} is a component of the compact set K₁ = E∩B̄(x,1), so there is a relatively open and closed A ⊂ K₁ with x ∈ A ⊂ B(x,½). A and E∖A are closed. Take a tiling by regular hexagons of diameter less than ⅛ and less than dist(A,E∖A), and let Q be the union of the closed hexagons that meet A. Then ∂Q∩E = ∅, ∂Q consists of disjoint Jordan polygons, and one of them encloses x (as in [A2, Lemma 1(b)]; Corollary 5 is not used). This is Case A. The continuum has positive finite length, so it contains a rectifiable arc, and by Lemmas 2.3 and 2.1 γ = γ_{D,α} for some D, α. In both cases γ converges near 0 and is meromorphic in ℂ. ∎

**3.2. Good circles.** Let
 ω_t = e^{tC}(dz̄−t(u−γ(t))dz) = Σ_{m≥0}t^mη_m.
(*) says that all η_m are closed in the sense of distributions on ℂ. Their coefficients are in L^p_loc, p < ∞. So η_m = dΦ_m with continuous Φ_m.
For x ∈ E, r > 0 fix z_{x,r} ∈ B(x,r) with dist(z_{x,r},E) ≥ cr, and let C(x,r) = C(z_{x,r}).

**Lemma 3.1.** *There are constants K_n such that for all x ∈ E, r > 0 at least half of all ϱ ∈ [r,2r] are such that σ = ∂B(x,ϱ) has the following properties.*
*(a) r⁻¹∫_σe^{n|C−C(x,r)|}(1+log⁺(r/dist(z,E)))^n|dz| ≤ K_n for all n ∈ ℕ.*
*(b) For every ε > 0 there is K_{σ,ε} with |C(y,s)| ≤ K_{σ,ε}+ε log(1/s) for all y ∈ E, s ∈ (0,½) with dist(y,σ) ≤ 8s.*
*(c) ν(σ) = 0, limsup_{s→0}s⁻¹ν({dist(·,σ) < s}) < ∞, all Φ_m are absolutely continuous on σ with derivative given by η_m, and ∮_σC dz = 2πiν(B(x,ϱ)).*
*Proof.* (c) holds for almost every ϱ. Let 𝒟 = ∪𝒟_k be dyadic cubes of E with small boundaries (i): ℓ(Q) = 2^{−k}, and the sets {y ∈ Q: dist(y,E∖Q) < τℓ(Q)}, {y ∈ E∖Q: dist(y,Q) < τℓ(Q)} have measure at most Kτ^{a'}ℓ(Q). For j ≥ k let χ_{Q,j} = Σψ_{Q'} over the Q' ∈ 𝒟_j, Q' ⊂ Q, where (ψ_{Q'})_{Q'∈𝒟_j} is a smooth partition of unity near E at the scale 2^{−j}, subordinate to discs around the Q'. χ_{Q,j+1}−χ_{Q,j} lives, near E, on at most K2^{(1−a')(j−k)} discs of radius 2^{−j}. So by (2.2) the limit S_P(Q) = lim_j⟨S_P,χ_{Q,j}⟩ exists for P = ζ−c(x_Q,ℓ(Q)), and it is at most Kℓ(Q). It is additive: S_P(Q) = ΣS_P(Q') over the children, and S₁(Q) = ν(Q). Let c_Q = S_ζ(Q)/ν(Q). Then |c_Q−C(z)| ≤ K for all z ∈ B(x_Q,K'ℓ(Q)) with dist(z,E) ≥ cℓ(Q). For y ∈ Q₀ the numbers c_{Q_k(y)}, Q_k(y) ∈ 𝒟_k, form a martingale with respect to ν/ν(Q₀) with increments bounded by K. By the Azuma–Hoeffding inequality ν{y ∈ Q₀: |c_{Q_k(y)}−c_{Q₀}| ≥ λ} ≤ 4ν(Q₀)exp(−cλ²/(k−k₀)), Q₀ ∈ 𝒟_{k₀}.
Let 2^{−k₀} be comparable to r. For n ∈ ℕ let ε_n = 1/(8n), and let 𝔅_n be the set of the maximal cubes Q near B(x,2r), of generation k₀+k, k ≥ 1, with |c_Q−C(x,r)| > A_n+ε_nk. As (A+εk)²/k ≥ 2Aε+ε²k, Σ_{𝔅_n}ℓ(Q) ≤ KrΣ_kexp(−c(A_nε_n+ε_n²k)), which is at most κ2^{−n}r if A_n is large. So the circles that meet one of the discs B(x_Q,K₃ℓ(Q)), Q ∈ 𝔅_n, n ∈ ℕ, have radii in a set of measure at most Kκr ≤ r/8. Moreover ∫_r^{2r}|∂B(x,ϱ)∩{dist(·,E) < 2^{−k}r}|dϱ ≤ K2^{−k}r². So for all ϱ outside a set of measure r/8 the length of σ∩{dist(·,E) < 2^{−k}r} is at most K2^{−k/2}r for all k ≥ 0. For the other ϱ let z ∈ σ, 2^{−k−1}r ≤ dist(z,E) < 2^{−k}r, y ∈ E a nearest point, y ∈ Q ∈ 𝒟_{k₀+k}. Neither Q nor one of its ancestors belongs to 𝔅_n; so |C(z)−C(x,r)| ≤ A_n+ε_nk+K. Hence the integral in (a) is at most KrΣ_ke^{n(A_n+K)+k/8}(K+k)^n2^{−k/2} = K_nr. (b) follows in the same way: if K₃ is large, σ meets B(x_Q,K₃ℓ(Q)) for the cube Q ∋ y with ℓ(Q) comparable to s, so |C(y,s)−C(x,r)| ≤ A_n+K+ε_nK log(r/s) for all n. ∎

We call these circles *good*, and a *good path* is a finite union of arcs of good circles. By (a) and (2.1) ∫_σe^{n|C|}(1+|u|)|dz| < ∞ for every good path and every n. By (c) ∮_ση_m = 0 for closed good paths σ. So

(3.1) ∮_σe^{tC}(tu dz−dz̄) = tγ(t)∮_σe^{tC}dz for every closed good path σ,

first as power series, then for all t ∈ ℂ that are not poles of γ; both integrals are entire functions of t. In other words ∮_σω_t = 0.

**3.3. The moments vanish at a pole.** Let N ∈ ℂ be a pole of γ; N ≠ 0.

**Proposition 3.2.** *∮_σz^ke^{NC}dz = 0 for all closed good paths σ and all k ≥ 0.*

*Proof.* Induction on k. For k = 0 the left side of (3.1) is finite at t = N; so ∮_σe^{NC}dz = 0. Let k ≥ 1, and suppose that the periods of z^{k−1}e^{NC}dz vanish. It is enough to consider a Jordan curve σ that is a good path; let D be its interior.
*(1) Cells.* Let r > 0 be small. Choose a maximal r-separated subset x₁,…,x_q of E∩D̄, and good circles ∂B_i, B_i = B(x_i,ϱ_i), ϱ_i ∈ [r,2r]. Then q ≤ K_D/r, the discs cover E∩D̄ and have bounded overlap. Let A_i = (B_i∩D)∖∪_{j<i}B̄_j and D' = D∖∪B̄_i; so D̄' does not meet E. All boundaries are good paths, and as chains σ = ∂D = Σ_i∂A_i+∂D'. On the graph X = σ∪∪_i(∂B_i∩D̄) there is a function G with dG = z^{k−1}e^{NC}dz, unique up to a constant on each connected component of X.
*(2) A closed form.* For s and s+N that are not poles of γ let
 Θ_s = G·ω_s−(z^k/k)·ω_{s+N}.
Off E, for a local primitive G, dΘ_s = z^{k−1}e^{NC}dz∧e^{sC}dz̄−z^{k−1}dz∧e^{(s+N)C}dz̄ = 0. By (3.1) the period of Θ_s on a closed good path does not change if a constant is added to G or to z^k. So ∮_{∂D'}Θ_s = 0 (use a primitive in D'), and ∮_σΘ_s = Σ_i∮_{∂A_i}Θ_s.
*(3) Small cells.* Let s = −N+τ with τ ≠ 0 small, not a pole of γ(·−N), and let σ_i be one of the closed curves that form ∂A_i, z_i ∈ σ_i, c_i = C(x_i,r). Suppose first that B_i does not meet σ. Then σ_i consists of arcs of ∂B_i and of neighbouring good circles, so by (a) ∫_{σ_i}e^{n|C−c_i|}(1+log⁺(r/dist(z,E)))^n|dz| ≤ K_nr. Hence |G−G(z_i)| ≤ K_Dr|e^{Nc_i}| on σ_i and ∫_{σ_i}|ω_s| ≤ K_sr(1+log(1/r))|e^{sc_i}|, similarly for ω_τ. So
 |∮_{σ_i}Θ_s| = |∮_{σ_i}[(G−G(z_i))ω_s−k⁻¹(z^k−z_i^k)ω_τ]| ≤ K_{D,s}r²(1+log(1/r))|e^{τc_i}|.
As |c_i| ≤ K_D(1+log(1/r)), the sum over these i is at most K r^{1−K_D|τ|}(1+log(1/r))², which tends to 0 as r → 0 if |τ| < 1/K_D.
There remain the i for which B_i meets σ. By (c) their number is bounded as r → 0. By (b), for every ε > 0, |c_i| ≤ K_ε+ε log(1/r) for them and their neighbours; on arcs of σ in B_i Cauchy's inequality gives ∫e^{n|C|}(1+|u|)|dz| ≤ K_{σ,n}r^{1/2}. So ∫_{σ_i}|dG| and ∫_{σ_i}(|ω_s|+|ω_τ|) are at most K(r^{1/2}+r^{1−ε'}), and |∮_{σ_i}Θ_s| → 0. With r → 0 we obtain ∮_σΘ_{−N+τ} = 0 for all small τ ≠ 0.
*(4) Continuation.* G on σ does not depend on s. So
 s ↦ ∮_σΘ_s = ∮_σGe^{sC}(dz̄−su dz)+sγ(s)∮_σGe^{sC}dz−k⁻¹∮_σz^ke^{(s+N)C}(dz̄−(s+N)u dz)−k⁻¹(s+N)γ(s+N)∮_σz^ke^{(s+N)C}dz
is meromorphic in ℂ. It vanishes for s near −N, so it is 0. Let s → 0. The first three terms are holomorphic at s = 0. So is the last one, although γ(s+N) has a pole there and N ≠ 0. So ∮_σz^ke^{NC}dz = 0. ∎

**3.4. e^{NC} is entire.** Let σ = ∂D be a good circle, z ∈ D∖E, and take cells as in (1) with 4r < dist(z,E). By Cauchy's formula in D', e^{NC(z)} = (2πi)⁻¹∮_{∂D'}e^{NC(w)}(w−z)⁻¹dw. On ∂A_i ⊂ B̄(x_i,2r) the function (w−z)⁻¹ is a uniform limit of polynomials. So the integrals over ∂A_i vanish by Proposition 3.2, and
 e^{NC(z)} = (2πi)⁻¹∮_σe^{NC(w)}(w−z)⁻¹dw (z ∈ D∖E).
The right side is analytic in D. As D is arbitrary, e^{NC} = f on Ω with an entire function f, and f ≠ 0 on Ω.

**3.5. Conclusion.** Let x ∈ E, f(x) ≠ 0, and let B be a disc around x with f = e^g in B. Then NC = g+2πin in B∖E with an integer valued n ∈ L¹(B). So Nπν = ∂̄(NC) = 2πi∂̄n, that is ∂_1n+i∂_2n = −iNν in B. As n and ν are real and ν ≥ 0, ∇n = |N|e₀ν, where e₀ is the unit vector −iN/|N|. So n depends only on ⟨·,e₀⟩ and is nondecreasing in this variable, and it is integer valued. Hence ν⌞B is a locally finite sum of measures (m/|N|)𝓗¹⌞(ℓ∩B), m ∈ ℕ, with lines ℓ orthogonal to e₀, that is, parallel to N.
Let x ∈ E be a zero of f; the zeros are isolated. By the first case E∩B(x,ϱ)∖{x} consists of chords of B(x,ϱ) parallel to N which do not contain x, finitely many near x because E has locally finite length, and of one or two radii on the line ℓ₀ through x parallel to N, with constant densities. For small ϱ only the radii are left. So a blow-up of ν at x is supported in a line; by Lemmas 2.1 and 2.2 it is D𝓗¹⌞ℓ₀. So there are two radii, with the same density.
So near each of its points E is a segment parallel to N with constant density. Hence E is a union of lines ℓ_j parallel to N, with densities D_j ≥ c, and their number is finite, because ν(B(0,R)) ≤ KR. In coordinates z = e^{iα}(x+iy), N = |N|e^{iα}, ℓ_j = {y = y_j}: C = c₀−iπe^{−iα}ΣD_jsgn(y−y_j) and u = e^{−2iα}(C−c₁). The coefficient of t² of (*) gives [uC] = ½e^{−2iα}[C²] on each ℓ_j, that is C_++C_- = 2c₁. But the mean of C_+ and C_- on ℓ_j is c₀−iπe^{−iα}(Σ_{y_l<y_j}D_l−Σ_{y_l>y_j}D_l), and these numbers are different for different j. So there is only one line. ∎

## 4. Theorem 3, Corollaries 4 and 5

**Corollary 5.** Let ν_{x_i,r_i} → D𝓗¹⌞L. By Lemma 2.1 γ = γ_{D,α}, which has poles. By Theorem 2 ν is of this form. If 𝓗¹(E∩Γ) > 0, such a limit exists by Lemma 2.3. ∎

**Theorem 3.** Let ν ∈ W(μ) be the measure of Theorem 1. By Theorem 2 γ has no pole, because supp ν is not a line. So γ is entire. Suppose that there is no c > 0 as claimed. Then there are x_i ∈ supp ν, r_i > 0 and lines L_i with dist(y,L_i) ≤ r_i/i for all y ∈ supp ν∩B(x_i,r_i). Let ν' be a weak limit of a subsequence of ν_{x_i,r_i}. Then supp ν'∩B(0,1) lies in a line. Let ν'' be a weak limit of ν'_{0,s_j}, s_j → 0. Its support lies in a line, and it is a weak limit of measures ν_{x_i,s_jr_i} (diagonal sequence). By Lemma 2.1 it satisfies (*) with the same γ, and by Lemma 2.2 it is D𝓗¹⌞L. So γ has poles, a contradiction. ∎

**Corollary 4.** Suppose that μ is not UR, and let ν, c be as in Theorem 3, ν = lim μ_{x_i,s_i}, s_i/diam E → 0. Let N belong to ε = c/4. There are y_i ∈ E, s_i' ≥ s_i/N and lines L_i with B(y_i,s_i') ⊂ B(x_i,s_i) and dist(w,L_i) ≤ εs_i' on E∩B(y_i,s_i'). For a subsequence (y_i−x_i)/s_i → y ∈ supp ν, s_i'/s_i → s ∈ [1/N,1], and the rescaled lines converge to L. So dist(w,L) ≤ εs for all w ∈ supp ν∩B(y,s), which contradicts Theorem 3. A purely unrectifiable E is not UR; so in this case T_K is unbounded. ∎

## 5. Theorem 1

Let μ be AD-regular, E = supp μ, T_K bounded on L²(μ), μ not UR. C, u, S_P, R_P, c(x,r), λ(x,r) belong to μ (constants of normalization are irrelevant); (2.1), (2.2) hold for r ≤ diam E. K depends on C₀, on the norm of T_K and on the orders m, p, q that occur.

**Plan.** The densities of order m of a cube, suitably normalized, are bounded, and up to a drift they form a martingale. The drift is a product of lower order variations and of the deviation of μ from flat measures D𝓗¹⌞L. By (iii) the total deviation is unbounded; the variations of all orders are of smaller order. So there are places where μ is far from flat and all densities are almost constant.

**5.1. Random squares.** Let B₀ = B(x₀,1), x₀ ∈ E (after scaling). Let ω be uniformly distributed in [0,1)², and let 𝒟_k, k ≥ 0, be the grid of squares of side 2^{−k}, translated by ω; the grids are nested. For y ∈ E let Q_k(y) ∈ 𝒟_k contain y, 2^{−κ(y)} = dist(y,∂Q_k(y)). Then P(κ(y) ≥ j) ≤ K2^{−(j−k)}. We consider only squares with μ(Q) > 0; avg_Q is the mean with respect to μ.

(5.1) *For j ≥ k, q ≥ 1, y ∈ E: E_ω[1_{{j≤κ(y)<j+1}}avg_{Q_k(y)}(1+κ−k)^q] ≤ K2^{−(j−k)}(1+j−k)^q.*
*Proof.* On this event B(y,2^{−j−1}) ⊂ Q = Q_k(y), so μ(Q) ≥ c2^{−j}. The part of the mean with κ ≤ 2j−k is at most K(1+j−k)^q. The rest belongs to points at distance less than ϱ = 2^{−2j+k} from ∂Q. Given the event, and given which side is nearest, the position of this side is uniformly distributed in an interval of length comparable to 2^{−j}, and the position in the other direction has a density at most K2^k. So the conditional expectation of the integral of (1+κ−k)^q over this layer is at most Kμ(B(y,2^{2−k}))ϱ2^j(1+j−k)^q ≤ K2^{−j}(1+j−k)^q. Divide by μ(Q). ∎ (The same holds if κ(y) is replaced by the distance to the boundary of the child of Q_k(y) that contains y.)

*Values on squares.* Let (ψ_i) be a smooth partition of unity in the interior of Q, supp ψ_i ⊂ B(y_i,ϱ_i), ϱ_i comparable to and less than dist(y_i,∂Q)/10, |∇^lψ_i| ≤ Kϱ_i^{−l}, bounded overlap. Put S_P(Q) = Σ_i⟨S_P,ψ_i⟩, and R_P(Q) in the same way. If E meets supp ψ_i in x_i, then B(x_i,ϱ_i) ⊂ Q; so Σϱ_i ≤ Kμ(Q) for these i. Let c_Q, λ_Q = c(x,2^{−k}), λ(x,2^{−k}) for some x ∈ Q∩E. By (2.2), for P = (ζ−c_Q)^j, j ≤ m,

(5.2) |S_P(Q)|+|R_P(Q)−λ_QS_P(Q)| ≤ Kμ(Q)Λ(Q), Λ(Q) = avg_Q(1+κ−k)^{m+1}.

For almost every ω all these numbers are finite, do not depend on the partition and are additive, S_P(Q) = ΣS_P(Q') over the children, S₁(Q) = μ(Q). (Multiply two partitions. For additivity cut off an ε-layer of ∂Q'; it costs at most K(1+log(1/ε))^{m+1}μ({dist(·,∂Q') < Kε}), which tends to 0 along a sequence ε → 0, because its expectation is at most Kε(1+log(1/ε))^{m+1}.)
Let E_Q[P] = S_P(Q)/μ(Q), E_Q[uP] = R_P(Q)/μ(Q), and G_Q(t) = E_Q[ue^{tζ}]/E_Q[e^{tζ}] = Σ_{l≥0}g_l(Q)t^l. This series does not change if C is replaced by C−c. So |g_l(Q)| ≤ KΛ(Q)^p for l ≥ 1.

**5.2. Variation.** For the children Q' of Q let p = μ(Q')/μ(Q), e_{Q'}(t) = E_{Q'}[e^{tζ}]/E_Q[e^{tζ}] = 1+Σ_{j≥1}e_j(Q')t^j. By additivity Σpe_{Q'} = 1 and G_Q = Σpe_{Q'}G_{Q'}. Hence

(5.3) g_l(Q)−Σpg_l(Q') = Σ_{j=1}^lΣ_{Q'}pe_j(Q')(g_{l−j}(Q')−g_{l−j}(Q)),

and with v_l(Q)² = Σp|g_l(Q')−g_l(Q)|²

(5.4) Σp|g_l(Q')|²−|g_l(Q)|² ≥ v_l(Q)²−2|g_l(Q)|Σ_{j=1}^l(Σp|e_j(Q')|²)^{1/2}v_{l−j}(Q).

*Order 0.* With a mollifier, π⁻¹[∂̄(u_δC_δ)+½∂(C_δ²)] = u_δμ_δ. So R₁ is the weak form of T_K1, and as T_K is bounded on L²(μ), R₁ = bμ with inf_c∫_{B(x,r)}|b−c|²dμ ≤ Kr for all x ∈ E, r > 0. So g₀(Q) = avg_Qb, and Σv₀(Q)²μ(Q) over all squares inside the squares of 𝒟₀ that meet B(x₀,10) is at most K.

**5.3. Deviation from flat measures.** For x ∈ E, r = 2^{−k} ≤ diam E let δ(x,k) be the infimum over all flat measures τ = D𝓗¹⌞L of
 sup{|r⁻¹∫f((w−x)/r)d(μ−τ)(w)|: f ∈ C_c^5(B(0,4)), ‖f‖_{C⁵} ≤ 1}+r⁻²∫χ₀((w−x)/r)dist(w,L)dμ(w),
χ₀ ∈ C_c^∞(B(0,4)) fixed, 0 ≤ χ₀ ≤ 1, χ₀ = 1 on B(0,3). If 2^{−k} > diam E, let δ(x,k) = 1. So δ ≤ K, β₁(x,r) ≤ Kδ(x,k), and δ(x,k) ≤ Kδ(y,k−2) if |x−y| ≤ 2^{−k}. Let a = 3/4 and
 δ*(x,k)² = Σ_i∫w_{ik}(x,y)δ(y,i)²dμ(y), w_{ik}(x,y) = 2^i2^{−2a|i−k|}(1+2^{min(i,k)}|x−y|)^{−4}.
δ* varies slowly in x (at the scale 2^{−k}) and k; δ ≤ Kδ*; δ(x,i) ≤ K2^{a(k−i)}δ*(x,k) for i ≤ k; and 2^k∫_{B(x,2^{2−k})}δ(y,l)dμ(y) ≤ K2^{(a−1/2)(l−k)}δ*(x,k) for l ≥ k. As 2a > 1, Σ_k∫w_{ik}(x,y)dμ(x) ≤ K. So

(5.5) ∫_{B(x₀,12)}Σ_{0≤k≤n}δ*(x,k)²dμ(x) ≤ K(1+∫_{B(x₀,20)}Σ_{0≤k≤n}δ(x,k)²dμ(x));

the contributions of the scales i < 0, i > n and of |y−x₀| > 20 are at most K.

**Lemma 5.1.** *E_ωΣμ(Q)Λ(Q)^qΣ_{Q'}p|e_j(Q')|² ≤ K(1+∫_{B(x₀,20)}Σ_{0≤k≤n}δ(x,k)²dμ(x)), the sum over all Q ∈ 𝒟_k, 0 ≤ k ≤ n, inside squares of 𝒟₀ that meet B(x₀,10).*

*Proof.* *Flat measures.* For τ = D𝓗¹⌞L, C_τ = c₀±c, we have S_P(τ) = P̄τ, P̄ = ½∫_{−1}^1P(c₀+θc)dθ.
*Smooth test functions. Claim:* let φ ∈ C_c^∞(B(x,r)), |∇^iφ| ≤ r^{−i} for i ≤ 7, r = 2^{−k}, let τ be almost optimal for δ(x,k), and let c₀ be such that C_μ−C_τ has mean 0 on B(x,r). Then |⟨S_P,φ⟩−P̄∫φdμ| ≤ Krδ*(x,k) for P = (ζ−c₀)^j, j ≤ m.
Let C_s, μ_s be the convolutions with s⁻²ϑ(·/s), ϑ a radial mollifier with support in the unit disc, and
 I(s) = ∫φP(C_s)μ_sdA = −π⁻¹∫𝖯(C_s)∂̄φdA → ⟨S_P,φ⟩ (s → 0).
For s = r the functions C_s−c₀ and μ_s are integrals of μ against smooth functions of size r with tails r|w|⁻². So |I(r)−I^τ(r)| ≤ KrΣ_{i≤k}2^{−(k−i)}(1+k−i)δ(x,i) ≤ Krδ*(x,k), since a < 1. For s < r, dI/ds = −π⁻¹∫P(C_s)∂_sC_s∂̄φdA. By the mean value property ∂_sC_s = 0 at distance more than s from E. Let ϕ ∈ C_c^∞(B(0,3)), ϕ = 1 on B(0,2), and Φ_s(z) = ∫ϕ((z−y)/s)dμ(y); so Φ_s ≥ cs at distance at most s from E. Then
 dI/ds = −π⁻¹∫H_s(y)dμ(y), H_s(y) = ∫P(C_s)∂_sC_sΦ_s(z)⁻¹ϕ((z−y)/s)∂̄φ(z)dA(z).
H_s(y) is a smooth function of the measure near y at the scale s, of size K/r (up to powers of 1+log(r/s)). For a flat measure whose line passes through y it is a function h_s(y;c₀,c) which is smooth in y at the scale r. Let H_s(y) belong to μ. Replace μ by the flat measure that is optimal at (y,s), then this one by τ, moved parallel to itself through y. The error is at most (K/r)(1+log(r/s))^m times Σ_{s≤2^{−l}≤r}δ(y,l)+δ(x,k)+(tails at y)+dist(y,L_{y,s})/s, because the parameters of the optimal flat measures at neighbouring scales differ by at most K times the deviations. The mean over y of the last term is again bounded by the mean of δ(y,l), 2^{−l} comparable to s. Finally ∫h_sd(μ−τ) = O(δ(x,k)), and −π⁻¹∫h_sdτ = dI^τ/ds. So |dI/ds−dI^τ/ds| ≤ K(1+log(r/s))^m(δ*(x,k)+Σ_{s≤2^{−l}≤r}r⁻¹∫_{B(x,2r)}δ(y,l)dμ(y)) (tails included, by the properties of δ*). Integrate over s ∈ (0,r): at most KrΣ_{l≥k}2^{−(l−k)}(1+l−k)^m2^{(a−1/2)(l−k)}δ*(x,k) ≤ Krδ*(x,k). As I^τ(0+) = P̄∫φdτ = P̄∫φdμ+O(rδ), the claim follows.
*Squares.* Apply the claim to ψ_i. The numbers c₀, c that belong to (x_i,ϱ_i) differ from those that belong to Q by at most KΣδ*(x_i,l) over k ≤ l, 2^{−l} ≥ ϱ_i. So E_Q[(ζ−c₀)^j], c₀ = c₀(Q), differs from the flat value (½∫θ^jdθ)c^j at Q by at most KΥ(Q),
 Υ(Q) = avg_Q[(1+κ(y)−k)^mΣ_{k≤l≤κ(y)+K}δ*(y,l)],
and the flat values at Q and at a child Q' differ by at most KΥ(Q'). So |e_j(Q')| ≤ KΛ(Q)^{p}(Υ(Q)+Υ(Q')). By Cauchy's and Jensen's inequalities μ(Q)Λ(Q)^qΥ(Q)² ≤ K∫_Q(1+κ−k)^{2m+1}Σ_{k≤l≤κ(y)+K}δ*(y,l)²dμ(y)·avg_Q(1+κ−k)^{q'}, and similarly for the children. Take E_ω for fixed y, l, and use (5.1): the coefficient of δ*(y,l)² is at most KΣ_{k≤min(n,l+K)}2^{−(l−k)}(1+|l−k|)^{q''}. This is at most K, and for l > n at most K2^{−(l−n)}(1+l−n)^{q''}; as δ* ≤ K, the l > n contribute at most K. For l ≤ n use (5.5). ∎

**Lemma 5.2.** *For every η > 0 there are ε₁ > 0 and N such that δ(x,k) ≤ ε₁, N2^{−k} ≤ diam E imply δ(x,k) ≤ NV_N(x,k)+ηδ*(x,k). Here V_N(x,k) = inf_λ sup|2^k∫(b−λ)χdμ| over χ ∈ C_c^∞(B(x,N2^{−k})) with |∇χ| ≤ 2^k.*

*Proof.* Otherwise there are η and measures μ_j of the class (scaled to x = 0, k = 0, with diameters tending to ∞) with ε_j = δ_j(0,0) → 0, V_j ≤ ε_j/j and δ*_j(0,0) ≤ ε_j/η. The last bound gives

(5.6) ∫_{B(0,R)}δ_j(y,i)²dμ_j(y) ≤ K_{R}ε_j²2^{(2a−1)i} (i ≥ 0), δ_j(0,i) ≤ Kε_j2^{a|i|} (i ≤ 0)

(K may depend on η). After a rotation and a translation the almost optimal flat measure at (0,0) is τ_j = D_j𝓗¹⌞ℝ, D_j → D > 0. Let η_j = (μ_j−τ_j)/ε_j. Summing over scales, |∫fdη_j| ≤ KR^{1+a} for f ∈ C_c^5(B(0,R)), |∇^if| ≤ R^{−i}, and ∫_{B(0,R)}|Im w|dμ_j ≤ Kε_jR^{2+a}, R ≥ 1. On B(0,R) sup_E|Im w| → 0 by AD-regularity, so ∫_{B(0,R)}|Im w|²dμ_j = o(ε_j). Hence, for a subsequence, ⟨η_j,f⟩ → ⟨η,f⟩ = ∫σf(x,0)dx+D∫h(x)∂_yf(x,0)dx with real distributions σ, h on ℝ; tested with functions at the scale R they are of size R^{1+a}, R^{2+a}.
*The limit equation.* Let K = ΣK_s, s ∈ 2^ℤ, K_s(z) = K(z)θ(|z|/s) with a smooth partition of unity, θ ∈ C_c^∞((½,2)). For φ ∈ C_c^∞(ℂ) and a fixed large R let
 𝔮_j(φ) = ½Σ_{s≤R}∬K_s(z−w)(φ(z)−φ(w))dμ_jdμ_j+Σ_{s>R}∬φ(z)[K_s(z−w)−K_s(−w)]dμ_jdμ_j.
If ∫φdμ_j = 0, then 𝔮_j(φ) = Σ_s∬φ(z)K_s(z−w)dμ_jdμ_j = ∫b_jφdμ_j, because K_s is odd; so |𝔮_j(φ)| ≤ K_φV_j. For τ_j in place of μ_j every term of 𝔮_j vanishes: ∫K_s(z−w)dτ_j(w) = 0 for z ∈ ℝ. We estimate the terms.
(1) s ≤ s₀. The term is ∫H^{(s)}(z)dμ_j(z), H^{(s)}(z) = ½∫K_s(z−w)(φ(z)−φ(w))dμ_j(w), a smooth function of the measure at (z,s) of size Ks. As in the proof of Lemma 5.1, replacing μ_j near z by τ_j, moved to z, costs KsΣ_{s≤2^{−l}≤1}δ_j(z,l) and tails, in the mean over z; the resulting function of z is smooth of size s, and its integral with respect to τ_j is 0. So by (5.6) the term is at most K_Rε_j(s+s·s^{1/2−a}). The sum over s ≤ s₀ is at most Kε_js₀^{3/2−a}.
(2) s ≥ s₁. As a function of w, K_s(z−w)−K_s(−w) is smooth of size s⁻² at the scale s. So η_j contributes Kε_js^{a−1}; τ_j contributes at most Ks⁻¹∫|φ||Im z|dμ_j ≤ Kε_js⁻¹. The sum over s ≥ s₁ is at most Kε_js₁^{a−1}.
(3) s₀ < s < s₁. The kernels are smooth. So the sum of these terms is ε_j(∫φT'η_jdτ_j+∫φT'τ_jdη_j)+O(ε_j²), T' the truncated transform. With ∂_{y'}K(ξ−iy') = 3iξ⁻² and ∂_yK(ξ+iy) = −3iξ⁻² at 0, ε_j⁻¹ times it tends to D∫φ(x,0)[∫σ(x')(x−x')⁻¹dx'−3iD∫(h(x)−h(x'))(x−x')⁻²dx']dx (truncated).
Let ∫φ(x,0)dx = 0, and correct φ by c_jχ, c_j = O(ε_j), such that the integral with respect to μ_j is 0; this costs O(ε_j²). With V_j = o(ε_j), j → ∞, s₀ → 0, s₁ → ∞ we get ⟨p.v. (1/x)∗σ−3iπD|∂_x|h, φ(·,0)⟩ = 0 for all φ of mean 0. As σ and h are real, (1/x)∗σ and |∂_x|h are constant. So the Fourier transforms of σ, h are supported in {0}; σ, h are polynomials, by the growth of degree at most a and 1+a. So σ is constant and h is affine.
*Contradiction.* So η is tangent to the family of flat measures: there are flat τ'_j with ⟨μ_j−τ'_j,f⟩ = o(ε_j) for every f. This is uniform on the unit ball of C_c^5(B(0,4)): if also ‖f‖_{C⁴} ≤ θ, decompose f at a small scale s; the local norms are at most K(θ+s⁵), and (5.6) gives |⟨η_j,f⟩| ≤ K(θ+s⁵)s⁻²; the unit ball of C⁵ is compact in C⁴. In the same way ∫χ₀|Im w−ε_jh(Re w)|dμ_j ≤ KΣ_ys²δ_j(y,log₂(1/s))+o(ε_j) ≤ Kε_js^{3/2−a}+o(ε_j) for every fixed s, the sum over an s-net y. Indeed, let Im w = ℓ_y(Re w) be the optimal line at (y,s). The integrals of Im w against test functions at (y,s) are those of ε_jh(Re w) up to o(ε_j) by the weak convergence, and those of ℓ_y(Re w) up to Ks²δ_j(y,log₂(1/s)); so |ℓ_y−ε_jh| ≤ Ksδ_j(y,log₂(1/s))+o(ε_j) near y. So δ_j(0,0) = o(ε_j), a contradiction. ∎

**5.4. Choice of the disc.** Let a_n be the supremum over x ∈ E, 2^{−j} ≤ diam E of 2^j∫_{B(x,2^{−j})}Σ_{k=j}^{j+n}δ(y,k)²dμ(y); a_n ≤ Kn. As β₁ ≤ Kδ and μ is not UR, (iii) gives a_n → ∞. Choose a disc for which the quantity is at least a_n/2, and scale it to B₀. Then the right side of (5.5), also with larger constants, is at most K(a_n+1).
*Places far from flat.* ∫_{B₀}Σ_{k≤n}V_N(x,k)²dμ ≤ K_N. In fact it is enough to test b with χ of mean 0, |∇χ| ≤ K_N2^k. Write b−λ = ΣΔ_ib, the martingale differences for the cubes (i), Σ‖Δ_ib‖² ≤ K_N on B(x₀,K_N). For i ≥ k the integral 2^k∫χΔ_ib dμ gains the factor 2^{−(i−k)}, because Δ_ib has mean 0 on the cubes of generation i. For i < k it is 0 unless B(x,N2^{−k}) meets the boundary of a cube of generation i+1; by (i) such x fill at most the part K_N2^{−a'(k−i)} of each cube Q of generation i, and |Δ_ib|² ≤ K avg_Q|Δ_ib|² on Q, because Δ_ib is constant on the children. Now use Cauchy's inequality. So by Lemma 5.2 with small η and (5.5), ∫_{B₀}Σ_{k≤n}δ²1_{{δ>ε₁}}dμ ≥ a_n/4−K (the k with N2^{−k} > diam E ≥ 1 contribute at most K_N), and X = {(x,k): x ∈ B₀∩E, 0 ≤ k ≤ n, δ(x,k) > ε₁} has measure at least ca_n−K with respect to μ×(counting measure).
*Variations.* Let 𝔙_l = E_ωΣv_l(Q)²μ(Q), over all Q ∈ 𝒟_k, 0 ≤ k < n, inside squares of 𝒟₀ that meet B(x₀,10). Multiply (5.4) by μ(Q) and add; the left side telescopes, and its expectation is at most K for l ≥ 1. By Cauchy's inequality and Lemma 5.1 𝔙_l ≤ K+K(1+a_n)^{1/2}(Σ_{i<l}𝔙_i)^{1/2}; and 𝔙₀ ≤ K. So

(5.7) 𝔙_l ≤ K_l(1+a_n)^{1−2^{−l}} = o(a_n) for every l.

**5.5. The limit.** Fix M and then M' with M2^{−M'} ≤ 1/M. For (x,k) ∈ X with 2M+2M' < k < n−M (the other k only fill a set of measure K_{M,M'}) consider the conditions
(a) B(x,M2^{−k}) ⊂ Q_{k−M'}(x);
(b) Σv_l(Q)²μ(Q) ≤ 2^{−k}/M'', the sum over all Q ⊂ Q_{k−M'}(x) of the generations k−M',…,k+M, for all l ≤ M; M'' is as large as we like;
(c) for all i ≥ 0 and R, q, m ≤ M: Σμ(Q)Λ(Q)^q ≤ K_{R,q,m}(1+i)²2^{−k}, the sum over the Q ∈ 𝒟_{k+i} that meet B(x,R2^{−k}); Λ belongs to the order m.
For fixed (x,k), (a) fails with probability at most K/M, and, by (5.1), (c) with probability at most 1/10 if the K_{R,q,m} are large (they do not depend on M). By (5.7) and Chebyshev's inequality (b) fails on a set of measure o(a_n) in X×[0,1)². So for large n there are (x,k) ∈ X and ω with (a), (b), (c). Let M → ∞. For a subsequence the measures μ_{x,2^{−k}} converge to some ν; as k → ∞, ν ∈ W(μ).
*ν has constant densities of all orders.* Rescale (x,2^{−k}) to (0,1), and replace C by C−c(0,1), u by u−λ(0,1). Let φ ∈ C_c^∞(B(0,R)), m ≥ 1, Q* = Q_{−M'}(0) ⊃ B(0,M). By (2.2) and (c), ⟨R_P,φ⟩ = Σφ(x_Q)R_P(Q)+O((1+i)^{m+3}2^{−i}), the sum over the squares of side 2^{−i}, for deg P ≤ m, and the same for S_P. By (b) Σμ(Q)|g_l(Q)−g_l(Q*)|² → 0 (M → ∞, i fixed). As R_{e^{tζ}}(Q) = G_Q(t)S_{e^{tζ}}(Q), the coefficients up to order m of ⟨R_{e^{tζ}},φ⟩−G_{Q*}(t)⟨S_{e^{tζ}},φ⟩ tend to 0 as M → ∞ (then i → ∞). With one φ ≥ 0, φ = 1 on B(0,1), it follows inductively that the numbers g_l(Q*) stay bounded. So for a subsequence G_{Q*} converges to a series G. C and u converge in L^p_loc to C_ν, u_ν up to constants. Hence R_{e^{tζ}} = G(t)S_{e^{tζ}} for ν, and this is (*).
*supp ν is not contained in a line.* δ(0,0) is continuous with respect to weak convergence. So δ_ν(0,0) ≥ ε₁, ν is not flat, and by Lemma 2.2 supp ν is not contained in a line. ∎

## 6. Numerical checks (evidence only)

`code_blind_A_second/checks.py`, output `checks.txt`; μ is the length on ℝ or on the graph y = εe^{−x²}.
(1) The linearization in Lemma 5.2: at x = 0; 0.7 and ε = 10⁻³ one finds ε⁻¹T_K1 = −10.6347i; −3.0340i, and −3πi|∂_x|h = −10.6347i; −3.0340i.
(2) The claim in Lemma 5.1: ⟨S_{ζ^j},φ⟩/⟨S₁,φ⟩ has the flat values 0 and −π²/3 for j = 1, 2; for ε = 0.04, 0.02, 0.01 the deviation divided by ε is 1.1814, 1.1816, 1.1816 for j = 1 and tends to 0 for j = 2.
(3) Proposition 3.2 for a line of density D and a circle that crosses it: |∮z^me^{NC}dz| < 10⁻¹⁴ for ND = 1, 2 and m = 0, 1, 2; for ND = 3/2 the values are 4.3, 1.3, 2.0.
(4) The period of Θ_s (k = 1, N = 1/D) on this circle is at most 2·10⁻⁹ for three complex s; its two parts have size 12 to 45.

## 7. Comparison with `blind_reconstruction_A.md`

That file (1343 bytes, state of 09:25) contains a protocol and a table of verdicts, but no proofs; so only the verdicts can be compared. They agree with mine, also in the levels: the second part of Theorem 2 was found there with hints too, all other statements without. After opening the file I only tightened details of my own proofs (weights in Lemma 3.1(a), the convention for scales above the diameter, the dyadic form of 𝔮_j, ranges of indices) and wrote Sections 6–8; the file contains nothing that could have been used.

## 8. Sources and literature

*Quoted.* (i), (ii), (iii) from the statements file. In 3.1: a continuum of finite length contains, for any two of its points, a rectifiable arc that joins them (Falconer, *The geometry of fractal sets*, Lemma 3.12); checked in the source. All other tools are standard: W^{1,p} ⊂ C for p > 2, absolute continuity on almost all circles, BMO of T_K1 for a bounded antisymmetric operator, Schwarz reflection.

*Literature* (searched after the proofs were written; only publicly available papers were opened, no text from a copy of this repository appeared).
– Jaye–Nazarov, *Three revolutions in the kernel are worse than one* (arXiv:1307.3678): T_K is bounded on a purely unrectifiable measure of linear growth which is not AD-regular. They write that an AD-regular example would be of interest and that they have not been able to construct one.
– Huovinen's thesis (1997): if the lower density is positive and finite almost everywhere and the principal values for z^k/|z|^{k+1}, k odd, exist almost everywhere, then μ is rectifiable. As K is the conjugate of z³/|z|⁴, this covers K. The hypothesis is the existence of principal values, not L²-boundedness. Jaye–Merchán (arXiv:2103.01155) weaken the assumption on the density. (Both quoted from Mattila, *Rectifiability; a survey*, arXiv:2112.00540, Section 10.5, and from Jaye–Nazarov.)
– Huovinen (2001): an AD-regular purely unrectifiable set for the kernel Re z/|z|²−(Re z)³/|z|⁴, not for K.
– Chunaev–Mateu–Tolsa (arXiv:1607.07663): the kernels (Re z)³/|z|⁴+t Re z/|z|², −2 < t < −√2; for t = −3/4, the real part of K up to a factor, they only mention the example of Jaye and Nazarov.
In these papers blow-ups are used through symmetric or reflectionless measures. I found neither the system (*), nor the function γ, nor one of the statements 1–5. **Verdict: no earlier source found.** The statements do not decide whether boundedness of T_K implies UR for all AD-regular μ; Theorem 3 only restricts the possible counterexamples.
