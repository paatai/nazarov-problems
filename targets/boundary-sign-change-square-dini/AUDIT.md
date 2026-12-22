Curated by Paata Ivanisvili

# AUDIT — target `boundary-sign-change-square-dini` (fourth complement to N099; 22 December 2026, PT)

**Questions.** (1) Converse of the target `boundary-sign-change-lipschitz`: is the measure of 𝒵(h) finite if ∫₀¹ω(r)²dr/r < ∞, and is the dimension at most d − 2 + Cτ² for a small Lipschitz constant τ? Here 𝒵(h) is the set of the boundary points near which a harmonic function h, zero on the boundary, changes sign; ω is the modulus of continuity of the normal. (2) J. M. Gallegos, Calc. Var. PDE 62 (2023), 113, "Further questions": "Is the set 𝒮′_Σ(u) (d − 2)-rectifiable?" (𝒮′_Σ(u) = 𝒵(h) for harmonic functions.)

**Result. VERIFIED** (two independent complete proofs), d ≥ 3.
- *Theorem 1.* If the domain is square Dini (∫₀¹ω²dr/r < ∞) and the doubling index of h is bounded, then 𝒵(h) ∩ B_{1/8} is covered by C t^{−(d−2)} balls of radius t, for every t < 1. So it has finite (d−2)-dimensional Hausdorff measure. It is (d−2)-rectifiable.
- *Theorem 2.* Without a bound for the index, let ℬ(h) be the set of the points with unbounded index. ℬ(h) is relatively closed, and 𝒵(h) is rectifiable with finite measure on every compact set that does not meet ℬ(h).
- *Theorem 3.* If the Lipschitz constant is at most τ ≤ τ_Λ and the index is at most Λ at one scale, then the upper Minkowski dimension of 𝒵(h) ∩ B_{1/8} is at most d − 2 + C(d,Λ)τ².
- *Corollary 4 (with the verified target `boundary-sign-change-lipschitz`).* For functions with bounded index the square Dini condition is necessary and sufficient for finite measure, for σ-finite measure and for rectifiability of 𝒵(h) in all domains with the modulus ω. The order τ² in Theorem 3 is optimal.
- *Mechanism.* The distance of h at a boundary point to the homogeneous harmonic polynomials satisfies a linear recursion over the dyadic scales, with the flatness of the boundary as forcing term. So it is square summable. It bounds Jones' β-numbers of the set of the points of the same degree, and the discrete Reifenberg theorem of Naber and Valtorta gives the packing bound.

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 35b5dd7962ad732486f97401bbbb2a16 as audited; 11c25b463c88063ed5854a7d1b0e4d39 with the appended errata | first proof |
| `constructor_A2.md` | acc0841171b8365b24378ae874fd8983 | two remarks (a slip in 7.4; the question on rectifiability) |
| `audit_hostile_A.md` | f64d40e2626b07aae746fc23a015a1e4 | hostile audit |
| `blind_statements_A.md` | fccffa8221422039935fa9d3a8138d7f | level 1: statements only |
| `blind_reconstruction_A.md` | 27376ca9675f394e86e4e46f9015a79c | second complete proof |
| `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 04:10–04:34 (verdicts saved 04:29) | Theorems 1–3, Corollary 4 and all lemmas: VALID, every step recomputed; six changes, credits and wording only |
| Blind reconstruction A, level 1 | 04:10–04:30 | Theorems 1–3 VALID, own complete proof; no correction of a claim |
| Reading of the second proof by the recorder (author of the hostile audit), after his verdict was saved | 04:32–04:36 | no gap; see Section 3 |

**Fixes.** They are listed in "Errata after the audit" at the end of `constructor_A.md`: credit to Mattila and Vuorinen for the square law, a slip in 7.4, the question on rectifiability, two remarks, bibliographic data, the dependence of the constant in Theorem 1, and the stronger form of Theorem 2. No step of a proof changes.

## 3. Notes of the recorder

*First proof (`constructor_A.md`).* The recursion is written for the sup norm distance to polynomials (Lemma 2.1); the plane comes from the part of degree m − 1 of P(v + ·) (Lemma 3.1); the points with a much smaller stopping scale are covered by few balls with a factor C(d)ρ < ½, which is absorbed (Proposition 6.1).
*Second proof (`blind_reconstruction_A.md`).* L² projections onto the parts of degree ≤ j and > j; recomputed: Lemma 1 (linear error in τ, three cases for y_d), Lemma 2 (a)–(c), the transition indices T_j and (2.2)–(2.4), Lemmas 3–6 (compactness; (d−3)-plane near a transition), Lemma 7 (β-numbers from Euler's identity and the eigenvalues of the second moments), Proposition 8 (classes with separated radii, at most one large ball at each scale, (5.1)–(5.6)), Propositions 9 and 10, Section 7. It gives the stronger form of Theorem 2.
*A second route to Theorems 2 and 3* is in Section 6 of the hostile audit. It uses the elementary covering argument of Mattila and Vuorinen instead of the theorem of Naber and Valtorta, and gives Theorem 1 up to a power of log(1/t).
*External theorems:* Naber–Valtorta 2017, Theorem 3.4 (its proof is only sketched there; Edelen–Naber–Valtorta 2025, Theorem 2.20, has a complete proof and suffices), and Azzam–Tolsa 2015, Corollary 1.3. Both were compared with the texts. *Quoted results of the project:* `boundary-doubling-modulus`, Lemma 4, and `boundary-singular-set-dimension`, Lemma 2.2, both verified.
*Not checked by a second reader, not on the sheet:* Theorem U in Section 7 of the hostile audit, a bound C t^{−(d−2)}exp(C∫_t^1ω²ds/s) for the covering numbers in every C¹ domain (bounded index), which contains Theorems 1 and 3.

## 4. Known and new

*Known:* for C^{1,Dini} domains the set {h = |∇h| = 0}, which at the boundary is 𝒵(h), has finite (d−2)-dimensional Minkowski content and is rectifiable (Kenig–Zhao 2022; Gallegos 2023, Proposition 1.9). For {∇h = 0} the Dini condition is sharp (Kenig–Zhao 2023, positive functions). For C¹ domains the dimension of 𝒵(h) is at most d − 2 (target `boundary-singular-set-dimension`). A set that lies within δr of k-planes at all its points and scales has dimension at most k + Cδ² (Mattila–Vuorinen 1990). Square Dini conditions are classical for quasiconformal boundary maps and elliptic measure (Carleson 1967; Fabes–Jerison–Kenig 1984).
*New as far as we can tell:* Theorems 1–3 and Corollary 4.
*Searches:* 22 December 2026, 04:15–04:32 PT, listed in the audit, Section 5.

## 5. Open

- Finite measure of 𝒵(h) in square Dini domains near points with unbounded index, and whether the square Dini condition bounds the index (known: ω(r) ≤ ε/log(1/r) is enough, target `boundary-doubling-modulus`).
- A constant in Theorem 3 that does not depend on the index.
- Equations with variable coefficients; the interior singular set near the boundary.

## 6. Record

The text for the sheet N099 (Theorem 5, fourth complement) is prepared as a patch against the version with md5 3c6ec2fd0023bdd03ef8c8320036b178 and was test-compiled (18 pages, no warnings). The recorder of the companion target enters it together with the entry for `problems.yaml`. Progress, result, target and the counts do not change.
