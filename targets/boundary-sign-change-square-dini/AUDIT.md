Curated by Paata Ivanisvili

# AUDIT — target `boundary-sign-change-square-dini` (fourth complement to N099; 22 December 2026, PT)

**Question.** h ≢ 0 is harmonic in the region Ω above the graph of f in the unit ball of ℝ^d, d ≥ 3, and zero on the graph; 𝒵(h) is the set of the boundary points near which h changes sign. By `boundary-sign-change-lipschitz` its (d−2)-dimensional measure can be infinite if the normal has a modulus ω with ∫₀¹ω²dr/r = ∞, and its dimension can be at least d − 2 + cτ² for Lipschitz constant τ. Are these statements sharp?

**Result. VERIFIED** (two complete proofs). Yes, for functions with bounded doubling index.
- *Theorem 1.* If f ∈ C¹, ∇f has the modulus ω, ∫₀¹ω(r)²dr/r < ∞ (square Dini) and the doubling index is bounded, then 𝒩(𝒵(h) ∩ B_{1/8},t) ≤ Ct^{−(d−2)}; so the (d−2)-dimensional measure is finite. The set is (d−2)-rectifiable.
- *Theorem 2.* Under the square Dini condition, for every h: the points of 𝒵(h) with bounded index form a (d−2)-rectifiable set of σ-finite (d−2)-dimensional measure.
- *Theorem 3.* If Lip f ≤ τ ≤ τ_Λ and N_h(p,r₀) ≤ Λ for all boundary points p in B_{1/4} and one r₀ ≤ 2^{−10}, then 𝒵(h) ∩ B_{1/8} has upper Minkowski dimension at most d − 2 + C_Λτ².
- *Corollary 4 (with the companion).* For functions with bounded index and moduli with ω(r)/r nonincreasing the square Dini condition is necessary and sufficient for finite measure, for σ-finite measure and for rectifiability; the order τ² is optimal.
- *Mechanism.* The distance of h to the homogeneous harmonic polynomials of the current degree satisfies a linear recursion over the scales with the flatness of the boundary as forcing term. It bounds the β-numbers of the set, and only their squares are summed.

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 35b5dd7962ad732486f97401bbbb2a16 as audited; 69c5890f43a1b0deb6cabbb5739f720f with the appended errata | first proof |
| `constructor_A2.md` | acc0841171b8365b24378ae874fd8983 | one slip; rectifiability in Corollary 4 |
| `audit_hostile_A.md` | f64d40e2626b07aae746fc23a015a1e4 | hostile audit; Sections 6 and 7 contain a second route to Theorems 2, 3 and an optional stronger estimate |
| `blind_statements_A.md` | fccffa8221422039935fa9d3a8138d7f | level 1: statements only |
| `blind_reconstruction_A.md` | 2a075cd4589fe554e229d570c50cb7d3 (04:37 PT, final; the version of 04:30 PT had the md5 27376ca9675f394e86e4e46f9015a79c; since then three clarifications in Lemmas 2, 6 and Section 7, remarks and literature; the final version was read again by the author of the hostile audit) | second complete proof |
| `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 04:10–04:34 | Theorems 1–3, Corollary 4 and all lemmas: VALID, every step recomputed; changes R1–R6 concern credits and wording |
| Blind reconstruction A, level 1 | 04:10–04:30 | Theorems 1–3 VALID, own complete proof; no correction of the statements |
| Reading of both proofs by the recorder (author of the hostile audit of the companion) | 04:33–04:37 | no gap; see Section 3 |

**Fixes.** R1–R6 are listed in "Errata after the audit" at the end of `constructor_A.md`. No step of a proof changes. The sheet uses the wording that the audit accepts.

## 3. Notes of the recorder

*First proof.* Recomputed: (2.1), (2.2); Lemma 2.1, Steps 1–3 (linear dependence on θ, starting value of the lower degrees at the scale r_p); Lemma 3.1 (part of degree m − 1, the quadratic form 𝐪); Lemma 4.1 with (4.2) and the exchange of the sums; Lemma 5.1; Proposition 6.1 (the factor ρ^{−(d−3)}(4ρ)^{d−2}, the order ρ → δ → κ_m → τ_m, the hypothesis (H_m) for the smaller balls); 7.1–7.4.
*Second proof.* Recomputed: Lemma 1 (linear error by reflection in {y_d = ±a}), Lemma 2 and (2.2)–(2.4) (the ratio of the parts of low and high degree crosses the value 1 only once), Lemmas 3–7, Proposition 8 (classes, at most one big atom, (5.4), Parts 1 and 2), Propositions 9 and 10, the proofs of the theorems. The recursion of this proof is the shortest one; it does not need the lemma on the doubling index at half-integer levels except to propagate a bound for the index.
*External theorems.* Naber–Valtorta, Theorem 3.4, and Azzam–Tolsa, Corollary 1.3, are used with all hypotheses verified. The audit notes that the first one is proved in full, in a stronger form, by Edelen, Naber and Valtorta (Math. Z. 310 (2025), 45, Theorem 2.20).

## 4. Known and new

*Known:* for C^{1,Dini} domains finite measure and rectifiability (Kenig–Zhao 2022; Gallegos 2023, Proposition 1.9), and the sharpness of the Dini condition for the set {∇h = 0} (Kenig–Zhao 2023); d − 1 − ε₁ for small Lipschitz constant (Gallegos 2023); the square law for sets that are close to planes at all scales (Mattila–Vuorinen 1990).
*New as far as we can tell:* Theorems 1–3 and Corollary 4. Searches: audit, Section 5 (22 December 2026).

## 5. Open

- Finite measure under the square Dini condition if the index is unbounded.
- A constant in Theorem 3 that does not depend on the index.
- Equations with variable coefficients.
- Not on the sheet: the stronger form of Theorem 2 in the errata of `constructor_A.md`, item 8 (the points with unbounded index form a relatively closed set, and the measure is locally finite outside of it; this follows from both proofs).
- Not recorded, needs a second check: Theorem U of the audit (Section 7), one covering estimate with the factor exp(C∫_t θ²ds/s) for all C¹ domains and small Lipschitz constants, which contains Theorems 1 and 3. *Update (22 December 2026, 23:18 PT):* this item and the one before it have been checked since then. The stronger form of Theorem 2 is part (b) of Theorem 2 in `paper/boundary-sign-changes`. Theorem U is, in an adapted form, Proposition 3.9 and (1.5) there; Remark 6.1 says in which sense the estimate is sharp. Both paper audits checked the proofs line by line and found them correct. There is no separate blind reconstruction.

## 6. Record

Recorded on the sheet N099 as Theorem 5 (fourth complement) on 22 December 2026, 04:37 PT. Progress, result, target and the counts do not change.
Superseded: `targets/boundary-sign-change-lipschitz/AUDIT.md`, Section 5, first item (finite measure under the square Dini condition: true for bounded index) and second item (d − 2 + Cτ²: true, with a constant that depends on the index).
