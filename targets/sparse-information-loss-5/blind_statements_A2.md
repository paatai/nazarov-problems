Curated by Paata Ivanisvili

# Statements for a blind reconstruction: N028, second part (constructor A)

Setting and claims only.

**Setting.** m ≥ 2, 1 < p < ∞, r = mp, p′ = p/(p−1), w > 0 locally integrable on ℝⁿ, σ = w^{−1/(r−1)}, [w] = sup_Q⟨w⟩_Q⟨σ⟩_Q^{r−1} < ∞ (sup over cubes with sides parallel to the axes, ⟨·⟩_Q Lebesgue means).
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy, 1 ≤ i ≤ m, 1 ≤ j ≤ n.
Norms of operators are norms L^r(w)×…×L^r(w) → L^p(w); N = max_{i,j}‖R_j^{(i)}‖. A family 𝒮 of dyadic cubes is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all dyadic Q; it is ½-thin if for every R ∈ 𝒮 the cubes R′ ∈ 𝒮, R′ ⊊ R, cover at most ½|R|. A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R. A family is ϑ-porous if every R ∈ 𝒮 contains a cube S_R of side ≥ ϑℓ(R) that is disjoint from all R′ ∈ 𝒮, R′ ⊊ R.

**Claim 1 (n = 1).** Let I be an interval, I^* the interval with the same centre and |I^*| = 2|I|, f ≥ 0 bounded, f = 0 outside I^*. Then
 ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(m)(∫_{I^*}|R_1^{(1)}(f,…,f)|^{1/m}dx+∫_{I^*}f dx).

**Claim 2 (n = 1).** For every finite ½-thin family 𝒮 of dyadic intervals and every dyadic Q: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C(m,p)N^{1/m}σ(Q).

**Claim 3 (n ≥ 1).** The same with C = C(n,m,p,ϑ), if 𝒮 is finite, ½-thin and ϑ-porous.

**Claim 4.** Let 1 < p < 2, γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)). If n = 1, then ‖A_{𝒮,m}‖ ≤ C[w]^γN and ‖A_{𝒮,m}‖ ≤ CN^β for all w ∈ A_{mp} and all Λ-Carleson 𝒮, C = C(m,p,Λ). For n ≥ 2 the same holds for ϑ-porous 𝒮, C = C(n,m,p,Λ,ϑ).
(You may use the results of `constructor_A.md`, in particular its Propositions 1, 3(a), 4(a), (b).)

**Claim 5.** γ and β in Claim 4 cannot be replaced by smaller numbers (n ≥ 1; the families can be taken porous). (You may use the examples of `constructor_A.md`.)
