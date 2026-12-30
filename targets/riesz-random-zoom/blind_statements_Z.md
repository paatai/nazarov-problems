Curated by Paata Ivanisvili

# Statements for a blind reconstruction (setting and claims only; no hints)

**Setting.** d ≥ 4. For real 1 < s < d let K_s(v) = v|v|^{−s−1} on ℝ^d∖{0}. A measure is a nonnegative Borel measure on ℝ^d that is finite on bounded sets. It is 1-nice (for the exponent s) if μ(B(x,r)) ≤ r^s for all x ∈ ℝ^d, r > 0. For a 1-nice μ and a Lipschitz function f with compact support and ∫f dμ = 0 choose a Lipschitz function g with compact support, g = 1 near supp f, and put
 ⟨R(fμ),1⟩_μ = ½∬K_s(x−y)[f(y)g(x)−f(x)g(y)]dμ(x)dμ(y)+∫(1−g(x))∫K_s(x−y)f(y)dμ(y)dμ(x)
(absolutely convergent, independent of g). μ is reflectionless for the s-Riesz transform if this vector is 0 for all such f (Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), §2.3).

Let ψ = Γ′/Γ. A pair (s,d), 1 < s < d real, is good if ψ(s/2)+ψ((d−s)/2) < ψ(3/2)+ψ((d+1)/2). (For integers 2 ≤ n ≤ d−2: d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.)

**Theorem Z.** Let n, d be integers with 2 ≤ n ≤ d−2 such that (n,d) is good. Then there is η > 0, depending only on n and d, such that for every real s with n < s < n+η the only 1-nice reflectionless measure for the s-Riesz transform in ℝ^d is μ = 0.

**Corollary Z′.** For the same n, d, s there is a constant C with sup_{ℝ^d}|K_s∗μ| ≤ C sup_{supp μ}|K_s∗μ| for all μ = ρdx, ρ ≥ 0 continuous with compact support.

*May be used:* the text paper/reflectionless-cubic-identity (its identity and positivity, Theorem 7 and Section 3; the regularity at small scales, Proposition 7.2; the rigidity, Lemma 6.1). That text assumes "s ≤ 3 or s ≥ d−3 or d ≤ 11", only for the positivity of its multipliers; the positivity for good pairs has to be proved or, for a first reading, these three cases may be assumed. Also the results of Jaye–Nazarov and Eiderman–Nazarov quoted there.
