Curated by Paata Ivanisvili

# AUDIT — target `boundary-doubling-modulus` (complement to N099; 22 December 2026, PT)

**Question.** For which moduli of continuity ω of the normal is the boundary doubling index of N099 bounded in every C¹ domain with this modulus? The Dini condition is sufficient (Adolfsson–Escauriaza, Kukavica–Nyström). For d ≥ 3 the condition ω(0+) = 0 alone is not (`targets/lipschitz-cone-nodal-count`).
**Result. VERIFIED.**
- *Dichotomy with a rate (Theorem 1).* If N_h(p,r) ≤ c/ω(128r) − C at one small scale r, then N_h(p,ρ) ≤ N_h(p,r) + C for all ρ ≤ r; c, C depend only on d. So at each boundary point the index is either bounded or larger than c/ω(128r) − C at all small scales.
- *Beyond Dini (Theorem 2, Corollary 3).* The index is uniformly bounded if ∫_r^1 ω(t)dt/t − (1/C_*) log log(1/r) is not bounded below as r → 0, for example if ω(r) ≤ ε/log(1/r) with ε < 1/C_*, although the Dini integral diverges.
- *Mechanism (Lemma 4).* If the boundary is τ-flat and τμ_k ≤ c(d), the index cannot pass the value μ_k that belongs to the half-integer degree k + ½, uniformly in k.

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | abb15fa3b56afed4377c9df06dea3ca3 as audited; 58f121710d3167b409405d23a0dc9083 with the appended errata | first proof |
| `constructor_A2.md` | 230f39f581c87a85b9eb94f5f337a208 | two remarks (number of a quoted lemma; question of Gallegos) |
| `audit_hostile_A.md` | a5100b396e3bc0f90677d1ef43cf05da | hostile audit |
| `blind_statements_A.md` | 955023058c3ee03f525045ac5df187a2 | level 1: statements only (a quoted lemma has a wrong number there, see errata, m1) |
| `blind_reconstruction_A.md` | 70d5983f24a2c1100559cffe0ad93e0f | second, different, complete proof |
| `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 01:01–01:50 | Lemmas 1.1–2.2, Lemma 4, Theorems 1, 2, Corollary 3: VALID; no mathematical fix; two credits (S1, S2) and six minor points (m1–m6) |
| Blind reconstruction A, level 1 | 01:02–01:31 | all claims VALID, own complete proof; no correction |
| Reading of both proofs by the recorder (author of the hostile audit of the companion target) | 01:56–02:10 | no gap; see Section 3 |

**Fixes.** S1, S2, m1–m6 are listed in "Errata after the audit" at the end of `constructor_A.md`. They concern credits, one wrong lemma number and wording. No step of a proof changes. The sheet states Theorem 2 with the equivalent hypothesis of m2 (proof in the errata).

## 3. Notes of the recorder

*First proof (`constructor_A.md`).* Recomputed: Lemma 2.2 (radii, 1 + 7v, C₁ = 224); Step 1 and (3.1); Step 2 (mean slopes, ε₂ = 3aλ, aμ ≤ 2^{m+7}c₁); (3.7); the five multiplier bounds; the weighted Caccioppoli inequality and the constants 14, 3, 400; Step 4; Theorem 1 (a), (b); (4.1) and the choice of r₁; the equivalence m2 and its consequence.
*Second proof (`blind_reconstruction_A.md`).* For harmonic v in the half-space, r^{−K}∫_{B_r}v² with K = 2k + 1 + d is a sum of odd powers of r with non-negative coefficients, so its values at 2r and r/2 add up to at least 5/2 times its value at r (Lemma D). A crossing of the half-integer level would give less than 2. The flattened function differs from such a v by a relative error C(d)τk, by a solution operator with kernel bounded by 1 for all k (Lemma E). Recomputed: Lemma D; the kernels in (9); (12) with both parts of the error; Step 5. This is the idea that is used on the sheet. It gives slightly more: the hypothesis N ≤ μ_k suffices, and ρ₀, Φ can be chosen independent of L.
*Credits.* Read by the recorder: H. Koch, D. Tataru (author's version), Theorem 1 with (4) and Proposition 5.1; W. Jiang, J. Wang, arXiv:2609.17224, Theorem 3.8. The errata and the sheet quote them correctly.

## 4. Known and new

*Known:* "bounded or tending to infinity" (Kriventsov–Li 2025, Theorem 1.3); the growth factor 1 + Cτ per scale (Logunov–Malinnikova–Nadirashvili–Nazarov 2021, Lemma 4); the interior analogue of Theorem 2 with the same borderline ε/log(1/r) (Koch–Tataru 2001, Theorem 1); in the interior, almost monotonicity of the index under a condition that is exponential in an a priori bound for the index (Jiang–Wang 2026, Theorem 3.8).
*New as far as we can tell:* the rate in Theorem 1 (linear in the index, no a priori bound), and Theorem 2 with Corollary 3 at the boundary of C¹ domains.
*Dimension two:* the index is always bounded there; the content is d ≥ 3.

## 5. Open

For d ≥ 3: is the index bounded for ω(r) = C/log(1/r) with large C, or for any other explicit modulus that is not covered by Theorem 2? It is not claimed that 1/log(1/r) is the sharp order. The counterexamples of the companion target give no explicit modulus.

## 6. Record

Recorded on the sheet N099 as Theorem 2 (complement) on 22 December 2026, 02:11 PT.
