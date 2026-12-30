Curated by Paata Ivanisvili

# Riesz transforms of integer order: statements for a blind reconstruction (level 1)

These statements belong to the sheet `problems/N047-*`. Do not open: this sheet, `catalog/recheck/sweep_2026_12_29_older/`, `older_texts/` in the exchange folder, or any other file on this problem.

**Setting.** d ≥ 2 is an integer, |·| the Euclidean norm on ℝ^d, m_d Lebesgue measure, B(x,r) the open ball with centre x and radius r. A *measure* is a non-negative Borel measure on ℝ^d that is finite on bounded sets. For 0 < s < d let
K_s(v) = v|v|^{−s−1}, v ∈ ℝ^d∖{0}.
For a measure μ = ρ m_d with a continuous function ρ ≥ 0 of compact support let
R^sμ(x) = ∫K_s(x−y)dμ(y), x ∈ ℝ^d (the integral converges absolutely; R^sμ is a vector in ℝ^d).
supp μ is the closed support of μ.

**Reflectionless measures.** Let 1 < s < d, and let μ be a measure with μ(B(x,r)) ≤ r^s for all x ∈ ℝ^d and all r > 0. Let f: ℝ^d → ℝ be a Lipschitz function with compact support and ∫f dμ = 0. Choose a Lipschitz function g: ℝ^d → ℝ with compact support and g = 1 in a neighbourhood of supp f, and put
⟨f⟩_μ = ½∬K_s(x−y)[f(y)g(x)−f(x)g(y)]dμ(x)dμ(y) + ∫(1−g(x))∫K_s(x−y)f(y)dμ(y)dμ(x) ∈ ℝ^d.
Both integrals converge absolutely, and ⟨f⟩_μ does not depend on the choice of g. The measure μ is called *reflectionless for the s-Riesz transform* if ⟨f⟩_μ = 0 for all such f. (Formally ⟨f⟩_μ = −∫f·(K_s∗μ)dμ. The measure μ = 0 is reflectionless.)

**Condition (H) for a pair (s,d):** s ≤ 3, or s ≥ d−3, or d ≤ 11.

**Theorem T.** Let 1 < s ≤ d−2 be a real number (integer or not) and suppose (H). Let μ be a measure with μ(B(x,r)) ≤ r^s for all x ∈ ℝ^d, r > 0, that is reflectionless for the s-Riesz transform, and suppose that
∫_B∫_0^1 (r^{−s}μ(B(x,r)))² r^{−κ} (dr/r) dμ(x) < ∞ for every ball B and every real κ < 2
(the value of the integral may depend on κ in any way). Then μ = 0.

**Theorem M.** Let n be an integer with 2 ≤ n ≤ d−2, and suppose (H) for s = n, that is, n ≤ 3 or n ≥ d−3 or d ≤ 11. Then there is a constant C, which depends only on d and n, such that for every measure μ = ρ m_d with a continuous ρ ≥ 0 of compact support
sup_{x∈ℝ^d}|R^nμ(x)| ≤ C · sup_{x∈supp μ}|R^nμ(x)|.
(No value for C is claimed.)

**Two additions to Theorem M.**
(M1) Let n and d be as in Theorem M. There is a number η > 0, which depends only on n and d, such that for every real s with n ≤ s < n+η there is a constant C = C(s,d) with sup_{ℝ^d}|R^sμ| ≤ C·sup_{supp μ}|R^sμ| for all μ as in Theorem M. (No value for η is claimed.)
(M2) The conclusion of Theorem M holds also for n = 4 and for n = d−4 if d ≤ 15, and for n = 5 and n = 7 if d = 12. (For d ≤ 11 this is contained in Theorem M.)

**What may be used.** No theorem is needed to formulate the statements. Published theorems may be used if they are cited with their exact statements. Not allowed: a text that proves the inequality of Theorem M, or the vanishing of reflectionless measures, for the exponents in question.

**Task.** Decide whether Theorems T and M and the additions are true, and prove or refute them independently. Theorem T is a statement of its own; it may be proved first and may be used for Theorem M. If only a part can be proved (for example s = n = 2, or small d), say exactly which one.
