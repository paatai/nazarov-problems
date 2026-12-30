Curated by Paata Ivanisvili

# Errata and additions to constructor_C.md, version 1.1 (md5 05614838e77654568dbcdf8fa2b387fe, frozen). Started Tuesday 29 December 2026, 19:32 PT

**E1 (remark only; no proof is affected).** Section 8, remark (5), says that the exponent of the weights Φ_x "must be smaller than a third of the exponent in Lemma 5.2 (i)". This is wrong as a necessary condition (1/6 is not smaller than a third of ½, and 1/6 is what the proof uses, correctly). Correct statement: if Lemma 5.2 (i) holds with the exponent β, then the proof of Lemma 5.4 works for all weights (d_x/(d_x+|z−z_x|))^α with 0 < α < β/(1+β); for β = ½ this is α < 1/3. Reason: with W(ρ) ≤ min(a, C(Λ/ρ)^β) and ρ₀ = Λa^{-1/β} the sum in (A) is ≤ CΛ^αa^{1−α/β}, and min(1,1/(Λa))Λ^αa^{1−α/β} ≤ Λ^{α+α/β−1}; (C) needs only α < β. The sentence in brackets after Lemma 5.2 (any α < β/3 can be used) is correct, because β/3 < β/(1+β) for β < 2.

**A1 (addition).** `variants.md`, part (a), contains a second and shorter proof of Proposition 3.3 for the pair (ψ,μ) that is constructed there (with the factor d_x^{-α} in the weights, small absolute α > 0): μ is then Hölder continuous on ℂ with norm ≤ C‖q‖ and zero on the circle and on Z, and the map is handled by the classical Hölder theory of the Beltrami equation. It gives h ∈ C^{1,α}(𝔻̄).
