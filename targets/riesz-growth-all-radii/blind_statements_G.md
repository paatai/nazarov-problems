Curated by Paata Ivanisvili

# Statements for a blind reconstruction: target riesz-growth-all-radii, constructor G (setting and claims only)

**Setting.** d ≥ 3, 1 < s < d-1, K(x) = x|x|^{-s-1} on ℝ^d. A Borel measure μ ≥ 0 on ℝ^d is *nice* if μ(B(x,r)) ≤ Λr^s for all x ∈ ℝ^d, r > 0, with some Λ < ∞. A nice μ is *reflectionless* for the s-Riesz transform if for every real Lipschitz function f with compact support and ∫f dμ = 0
 ½∬K(x-y)[f(y)ψ(x)-ψ(y)f(x)]dμ(x)dμ(y)+∫(1-ψ(x))∫K(x-y)f(y)dμ(y)dμ(x) = 0,
where ψ is any Lipschitz function with compact support and ψ = 1 near supp f.

**Claim 1 (Theorem G).** Let 3/2 ≤ s < 3, s ≠ 2, d > s+1, and let μ ≠ 0 be nice and reflectionless for the s-Riesz transform in ℝ^d. Then for every g < g_1(s): lim_{R→∞}R^{-g}μ(B(0,R)) = ∞, where
 g_1(s) = (3s²-4s+4)/(6s-5) for 3/2 ≤ s < 2, g_1(s) = (s²-2s+2)/(2s-3) for 2 < s < 3.
In particular there is ε = ε(s) > 0 with μ(B(0,R)) ≥ R^{s/2+ε} for all sufficiently large R.

**Claim 2 (Proposition 7.1, a Liouville theorem).** Let k ≥ 2 be an integer, k-1 < s < k. There is κ_0^* = κ_0^*(k,s) < 2(k-s) such that the following holds for κ_0^* ≤ κ_0 < 2(k-s), 0 < A < 1, a' > 0. Let ν ≥ 0 be a measure on ℝ^k such that for some C_1 and all ρ ≥ 1
 (L1) ν(B(p,r)) ≤ C_1ρ^{-a'}(ρ/r)^Ar^s for |p| ≤ ρ, 0 < r ≤ ρ;
 (L2) ∬_0^∞(r^{-s}ν(B(x,r)∩B(0,ρ)))²r^{-κ_0}(dr/r)1_{B(0,ρ)}(x)dν(x) ≤ C_1ρ^{s-κ_0-3a'};
 (L3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all Lipschitz X: ℝ^k → ℝ^k with compact support.
Then ν = 0. (In the text (L2) is written with a smooth cut-off.)

**Claim 3 (Proposition 6.3, thinness; notation).** In the situation of Claim 1 let T be large, M = μ(B(0,T)), a = ∫_{|y|≥T/8}|y|^{-s-1}dμ(y), t = (M/a)^{1/(s+1)}, 0 ∈ supp μ, and suppose t < T^{1-ε_0}. Then for every δ > 0, if ε_0-dependent small powers of T are ignored, supp μ∩B(0,t) lies in the T^{o(1)}t²/T-neighbourhood of a ⌈s⌉-dimensional plane. (Precise form: Proposition 6.3 of the text.)

**May be used without proof (verified text `targets/reflectionless-square-function/constructor_A.md`, part 1):** Theorem 4 with (3.6)–(3.8) (cubic identity and positivity of the multipliers), the facts (F1)–(F3), (4.4), (4.5), Lemmas 5.1, 6.1, 6.2, formula (5.2), Proposition 6.3(a), and (7.1).
