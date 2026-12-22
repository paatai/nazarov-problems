Curated by Paata Ivanisvili

# Constructor report A — N134: the missing lemma as a sharp extremal problem for heads (semi-one-sided-5)

Tuesday 22 December 2026. Started 06:40 PT; first version 08:10 PT. "[SOS, …]" refers to the project paper
`paper/semi-one-sided/main.tex` (version 4) and its numbering; "[S4, …]" to `targets/semi-one-sided-4/constructor_A.md`.

**Status: PARTIAL.** Proved: (1) the missing lemma (L*) of [SOS], and with it an affirmative answer to Nazarov's question with an absolute
constant, follow from one inequality, Conjecture X below, which compares every head with the head {1,…,n}; a weaker inequality of the
form cost ≤ C^n e^{AM} would be enough. (2) Conjecture X holds for the heads {1,…,n}, with equality for a point mass.
Not proved: Conjecture X for other heads. Numerical evidence for it is strong (Section 6).

## Claims

**Conventions.** 𝕋 = ℝ/ℤ with normalized Lebesgue measure; H² is the Hardy space of the disc; f̂(k) are Taylor coefficients; ‖·‖ is the
norm of L²(𝕋); for f ∈ H² let f_{≤n} = Σ_{k≤n}f̂(k)z^k. For a finite positive measure μ on 𝕋 let H[μ](z) = ∫(ζ+z)/(ζ−z)dμ(ζ) and
δ_μ = exp(μ(𝕋) − H[μ]) = exp(−2Σ_{q≥1}μ̂(q)z^q), so δ_μ(0) = 1. For a finite set K of positive integers let

    cost_μ(K) = min{ ‖v‖ : v ∈ H², v(0) = 1, (δ_μ v)^(k) = 0 for all k ∈ K }.

For M ≥ 0, n ≥ 0 let D(M,n) = ‖(exp(2Mz/(1−z)))_{≤n}‖. (So D(M,0) = 1.)

**Conjecture X.** cost_μ(K) ≤ D(μ(𝕋), |K|) for every finite positive measure μ and every finite K ⊂ {1,2,3,…}.

**Theorem 1 (reduction) [proved].** Suppose that there are constants A, B ≥ 0 and c_0 ≥ 1 with cost_μ(K) ≤ c_0 e^{B|K|+Aμ(𝕋)} for all
μ = l·χ_E dm (E ⊂ 𝕋 measurable, l > 0) and all finite K ⊂ {1,2,…}. Then the inequality of (L*) holds for all F with |F| ≥ ν, for every
ν > A/(A+1), and Problem Q of [SOS] has an affirmative answer. If Conjecture X holds, then (L*) holds as stated in [SOS] (|F| ≥ ½,
every head) with C = 4√2 and ϑ = 1/6, and Problem Q has an affirmative answer with every constant C_Q > 48 log(4√2) (≈ 83.2).

**Theorem 2 (dense heads) [proved].** cost_μ({1,…,n}) = ‖(1/δ_μ)_{≤n}‖ ≤ D(μ(𝕋),n) for every finite positive measure μ, with equality if μ
is a point mass.

---

## 1. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved] §3 |
| Theorem 2 | [proved] §4 |
| Conjecture X | [open]; numerical evidence §6 |
| Conjecture X fails if "for fixed K, a point mass is the worst measure" or "moving a head position down increases the cost" are added | [numerical] §6 |

## 2. Preliminaries
**2.1. The class of δ_μ.** Let M = μ(𝕋) > 0. Since Re H[μ] = P[μ] > 0 in 𝔻 and H[μ](0) = M, the function ω = (H[μ]−M)/(H[μ]+M) is a Schur
function with ω(0) = 0, and H[μ] = M(1+ω)/(1−ω). Hence

    δ_μ = δ_e∘ω,  1/δ_μ = E∘ω,  δ_e(z) = exp(−2Mz/(1−z)),  E(z) = exp(2Mz/(1−z)).

δ_e = δ_{Mδ_1} belongs to a unit point mass (times M) at 1; a point mass at another point ζ gives ω(z) = ζ̄z. So Conjecture X compares every
head with the dense head and every measure with a point mass.
**2.2. D(M,n).** The coefficients E_q of E are positive (exp of a series with positive coefficients). By Parseval on |z| = r < 1,
Σ_{q≤n}E_q²r^{2q} ≤ max_{|z|=r}|E|² = exp(4Mr/(1−r)), so D(M,n) ≤ r^{−n}exp(2Mr/(1−r)) for all r ∈ (0,1).

## 3. Proof of Theorem 1
Let F, h, ρ, N and n be as in (L*), |F| ≥ ν, and let the nonzero coefficients of h below N lie at the positions N−k, k ∈ K, |K| ≤ n,
K ⊂ {1,…,N}. We may assume |F| = ν (replace F by a subset) and 0 < ρ < 1. Let l = log(1/ρ), E = 𝕋∖F, Ω the outer function with |Ω| = 1/ρ on
F and |Ω| = 1 on E, Ω(0) > 0. Since log|Ω| = lχ_F, Ω = exp(l H[χ_F dm]), and with H[χ_F dm]+H[χ_E dm] = H[dm] = 1 we get
Ω/Ω(0) = exp(l(1−ν) − l H[χ_E dm]) = δ_μ with μ = lχ_E dm and μ(𝕋) = l(1−ν). By [S4, Lemma 2.3] (its proof works for every v ∈ H² for
which δv ∈ H², and δ_μ ∈ H^∞ here), |ĥ(N)| ≤ √2ρ^ν cost_μ(K). (If the head has fewer than n terms, enlarge K; the cost does not
decrease.) Under the assumption of the theorem, |ĥ(N)| ≤ √2c_0e^{Bn}ρ^{ν−A(1−ν)}, and ν − A(1−ν) > 0 for ν > A/(A+1). This is the inequality of
(L*) for |F| ≥ ν with C = √2c_0e^B and ϑ = ν−A(1−ν). By [SOS, Proposition 8.1(c)], Problem Q has an affirmative answer.
Now assume Conjecture X, and let |F| ≥ ½, so μ(𝕋) = l(1−ν) ≤ l/2. By 2.2 with r = ¼, cost_μ(K) ≤ D(μ(𝕋),n) ≤ 4^n exp(⅔μ(𝕋)), hence
|ĥ(N)| ≤ √2·4^nρ^{ν−2(1−ν)/3} ≤ √2·4^nρ^{1/6}, because ν ≥ ½. As n ≥ 1, this is (L*) with C = 4√2 and ϑ = 1/6. By [SOS, Proposition 8.1(c)] every
C_Q > 8 log C/ϑ = 48 log(4√2) works. ∎

## 4. Proof of Theorem 2
Let δ = δ_μ, φ = 1/δ. For v ∈ H² with v(0) = 1, the conditions (δv)^(k) = 0 for k = 1,…,n say that δv = 1 + O(z^{n+1}), that is,
v = φ + O(z^{n+1}), v_{≤n} = φ_{≤n}. So the minimum of ‖v‖ is ‖φ_{≤n}‖, attained at v = φ_{≤n}. By 2.1, φ = E∘ω, and Rogosinski's theorem
(Σ_{q≤n}|(E∘ω)^(q)|² ≤ Σ_{q≤n}|Ê(q)|² for every Schur function ω with ω(0) = 0: the operator f ↦ f∘ω is a contraction on H² [Littlewood]
and maps z^jH² into z^jH², so f_{≤n} ↦ (f∘ω)_{≤n} is a contraction) gives ‖φ_{≤n}‖ ≤ D(μ(𝕋),n). (A second proof: φ = exp(2Σμ̂(q)z^q)
and |2μ̂(q)| ≤ 2μ(𝕋); the coefficients of the exponential of a power series are polynomials with positive coefficients in the coefficients
of the series, so |φ̂(q)| ≤ Ê(q).) For μ = Mδ_ζ, φ(z) = E(ζ̄z), and equality holds. ∎

## 5. What is missing
(to be extended in the final version: equivalent forms, attempts at a proof, the KKT condition for the worst measure)

## 6. Numerics [numerical; not used in the proofs] (`code_A/`)
(to be extended)
- `random_test.py`: 320 000 random measures (up to 8 atoms) and heads (n ≤ 6, positions ≤ 80, mass ≤ 12): no violation of Conjecture X.
- `hill.py`: 910 hill climbs over the measure for heads of 1–8 terms up to position 120: no violation; equality only for a point mass
  and {1,…,n}.
- `joint_search.py`: 5282 runs that optimize the measure (all masses on a grid of up to 48 points, exact gradient) and the head at the same
  time: the best value found is Conjecture X with equality, always for one atom and {1,…,n}.
- `structure_test.py`: for a fixed head a point mass need not be the worst measure (two antipodal atoms are worse for heads with many even
  positions), and moving one head position down can lower the cost. So Conjecture X does not follow from either statement.

## 7. Literature and credit
(to be written)
