Curated by Paata Ivanisvili

# Second check of the optional additions, paper/bonnesen-counterexample

22 December 2026, 04:40–04:59 PT. Object: Section 1.5 (Theorems 3, 4, 5, Corollary 2) and Section 9 (their proofs) of the final `main.tex` (md5 cc2110650223f7510a40534371220230). Before the merge this text was `complements/preview.tex` (04:27 PT, md5 60415b7826079ed91599e687b98e2b39).

**What this check is, and what it is not.**
- The *statements* have two independent checks, the hostile audit and the blind reconstruction of `targets/bonnesen-complements` (both final at 03:28 PT, all claims VALID), and a third reading when they were recorded.
- The *printed text* was written after these checks. It was read line by line only here, by its writer, who also made the merge: once in the draft and once more in the final PDF. So this is not an independent reading. The two paper auditors read draft 1, which did not contain these sections, and audit 2 (finding 11) says that the added proofs need a new reading. An independent reading is still missing.

| Addition | In the paper | Checks of the statement | Verdict on the printed proof |
|---|---|---|---|
| sections and projections of every dimension k | Theorem 3, §9.1 | hostile audit, blind reconstruction | **VALID** |
| equality to infinite order at the equator; real-analytic bodies of revolution | Theorem 4, §9.2, §9.3 | hostile audit, blind reconstruction | **VALID** |
| the same if only one body is a body of revolution | §1.5, after Theorem 4 | hostile audit; it is Theorem 4 with Theorem D of [Iv] | **VALID** |
| equal central sections in addition, odd d | Theorem 5, Corollary 2, §9.4, §9.5 | hostile audit, blind reconstruction | **VALID** |

## 1. Corrections made in this check

1. **After Corollary 2.** "Pairs of bodies of revolution … for which all three functions are equal" was false as it stood, because K₂ = K₁ was not excluded. Now "pairs of non-congruent bodies of revolution about ℝe". The next sentence, on even dimensions, says the same.
2. **After Theorem 4.** "coincide near 0, but not everywhere" does not exclude equality up to σ and c. Now "but the bodies are not congruent".
3. **Use of Theorem D of [Iv].** For d = 3 it needs a strictly convex K₂. Now it is said why this holds (positive curvature).
4. **§9.3.** Limits of integration in (9.4); Σ is defined for r² ≥ 0; the set where the bracket in (9.4) is positive is the interval (t₋,t₊), because sections are convex.
5. **§9.1.** For n = 4: the two bodies of Nazarov, Ryabogin and Zvavitch have the same axis (their Section 4). For ξ ∈ W the two sections are equal. K₂ is not a ball if K₁ is not.
6. **Abstract.** The sentence on real-analytic bodies is reworded.

No formula and no step of a proof changed.

## 2. Line by line

**§9, first paragraph.** Near a pole a smooth function on the sphere that is invariant under the rotations about ℝe is a smooth function of 1−y² (even functions, Whitney), so H is smooth up to y = ±1.

**§9.1.** *k = 1:* both functions depend only on K−K; p = 1−2εy³ > 0. *k ≥ 2:* n = k+1 ≤ d, so W exists for every V, also for e ∈ V and e ⊥ V. The reflection in W fixes e and maps K to itself, so K|W = K∩W. V is a hyperplane in W. For ξ ∈ ℝ^d the projection to W is the translation by −(ξ−ξ|W) on V+ξ, so no translate gives more than M_{K′}(u), and ξ ∈ W gives equality. *Not congruent:* g(te+w) = ±te+Rw+be, so ϱ₂(s) = ϱ₁(±(s−b)). The example for n = 4: f₊ ≠ f₋, and f₊(ξ) = f₋(−ξ) fails on the cap.

**Lemma 9.1.** (i) (g/y)′ = −g^♮/y²; with R = ∫₀^y Q, the derivatives of yR need only derivatives of F of order ≤ k+1. (ii) Θ even: the derivative of (1−y²)^((d−1)/2)Θ is (1−y²)^((d−3)/2)[(1−y²)Θ′−(d−1)yΘ] = 0, and d ≥ 3 gives the value 0 at y = 1. G(E^♮,(O^♮)²) is the even part of p^(d−1); ∂_ϱG ≥ (d−1)ϱ^(d−2) > 0; quotient at (1,0): C(d−1,2)/(d−1).

**§9.3.**
- If a or b is flat, then E₁−E₂ is flat by Lemma 9.1(i) for all n; the two formulas for H₂(y)−H₁(±y) are right.
- g^♮ = O(y^(2i+1+2j+1)), so 2n = 2i+2j+2. ϱ₀ = p_{H₂}(0), q₀ = q_{H₂}(0).
- (9.4): power of r: (1−d)+2m+1 = 0. (9.5), (9.6): r^(1−2i)a^♮(rt) = r²P_a, r^(−2i)X_a(rt), r^(2−2n)g^♮(rt) = r²P_g, r^(1−2n)X_g(rt); by parity all are smooth in (r²,t). (9.7): a^♮ = −2iαy^(2i+1)+…
- ∂_{r²}Ψ at r = 0: −ϱ₀²t²−ϱ₀E″(0)t² = −ϱ₀q₀t²; −4ϱ₀η; (ς−Z₀)²+2(ς−Z₀)Z₂. The integration by parts removes Z₂.
- (9.9): t = w−ξ/q₀+ξξ′/q₀², 2η′ = wξ′, the terms ∓2(ϱ₀/q₀)wξξ′ cancel, wξ−2η = ϑ, ϑ′ = ξ. Tested symbolically.
- Maximum at ς = ⟨ξ⟩+…, value const−κm(ϱ₀/q₀)W₀(⟨ξ²⟩−⟨ξ⟩²); the mixed derivative of the variance is twice the covariance: (9.10).
- Parity (t,ς,λ,μ) → −(t,ς,λ,μ): g^♮ is even and X_g is odd, so ν does not change. D(λ,μ) = Φ_*(λ,μ)−Φ_*(−λ,μ) is odd in both variables, and ∂_λ∂_μD(0) = 2γ.
- Conclusion: λ, μ, ν give H₁ and H₂; 2λμ = ½r^(2i+2j−2) up to the sign of λ, which is used in (9.11); ν = r^(2n−2) = r^(2i+2j) contributes O(r^(2i+2j+2)) to M. A critical point with positive volume is the global maximum (Brunn).
- Real-analytic case: the inverse of the Gauss map is real-analytic; h_{−K}(v) = h_K(−v).

**Lemma 9.2.** m−1 = (d−4)/2 ∉ ℤ, n = m+½ ∈ ℕ. (iii) t−t′ has positive real part for Re t > α². (ii) No binomial coefficient of m−1 vanishes; polynomials in y² are dense in C[0,α].

**Lemma 9.3.** (1)–(4) checked, with the cases y_g = 0 and α = 0. In (4) ϱ₁ is chosen first, then ϱ₀ < ϱ₁ by (3). f^(k)(β) = 0 because D_f accumulates at β from the right and f is smooth at β < 1. The counterexample for even d is right.

**§9.5.** S_H(x,τ) is of class C³ near (1,0): three derivatives after H″, so r₁ ≥ 5 is enough. The neighbourhood may depend on x, because x is fixed when n → ∞. K₂ → −K₂ exchanges a and b. Γ_n → (d−2)/2 in C^(r₁+2), and Lemma 9.1(i) costs two derivatives. (9.13): D𝒮 at E₂ kills odd directions; ∫(θ−½)dθ = 0; (α+β)α ≤ 2αβ. Radial function: 1+f−½|∇f|². (9.14) in (9.12): the terms with a_*b_* cancel; w′/w = 1/y+dy/(1−y²). D²ℬ−D²𝒜 = −ℒ⊗ℒ/∂_τ²S₁. ℒ[f]: the weight depends on τ², so only f′ remains; for odd f it is a positive multiple of 𝒥(f′)(√x).

**Corollary 2.** The constants C_j can be chosen for all |ε| ≤ ε₁ at once. If a is flat, then ‖E₁−E₂‖₀ ≤ C‖(E₁−E₂)^♮‖₂ = O(|ε|^N).

**§1.5, credits.** [RY13, Section 2]: Theorem 2.4 (sections through the origin, all k) and Lemma 2.1 with the remark after Corollary 2.3 (projections, all k) for the same pair of bodies. Read again.

## 3. Differences between the printed proofs and the reports of the target

1. §9.3 follows `constructor_A.md`, Section 3. *New:* the difference g of the even parts is a third parameter ν in the same scaling. So only the two given bodies occur, and no first variation for small x is needed.
2. Lemma 9.2(iii) is proved as Lemma 5(2) of the blind reconstruction; Lemma 9.3 is Lemma 4.1 of the constructor with the corrected definition of y_f.
3. §9.5 follows the constructor; Corollary 2 follows the blind reconstruction.
4. Not in the paper: remarks R1, R2, R3 of the hostile audit (one check only).

## 4. Tests (evidence only; `code_second_check/`)

Programs written from the printed text.
- `check_equator.py`: pairs with exactly equal projections, d = 3 and 5, (i,j) = (1,1), (1,2): (M₁−M₂)/(½r^(2i+2j)γ), extrapolated to r = 0, is 1 up to 10⁻⁴.
- `check_complements.py`, A: the step from (9.12), (9.14) to the equation for w, its solutions, and (9.9), symbolically. B: (9.13) for central and maximal sections, d = 3, 5, 7, two values of x: relative difference between the volumes and the formulas at most 2·10⁻⁹. C: Theorem 3 for (d,k) = (4,2), (5,2), (5,3), four subspaces each, with e ∈ V and e ⊥ V: the maximum over all translations agrees with the body in ℝ^(k+1) up to 10⁻¹⁴.

A first run had a symbolic zero test that failed for a true identity, and one test point at which a factor in (9.16) happened to vanish. Both tests were repaired and all were run again.
