Curated by Paata Ivanisvili

# AUDIT — target `boundary-singular-set-dimension` (second complement to N099; 22 December 2026, PT)

**Questions.** (1) N099 has a negative answer for d ≥ 3 (`targets/lipschitz-cone-nodal-count`). How large can the set of boundary points with unbounded doubling index be? (2) J. M. Gallegos, Calc. Var. PDE 62 (2023), 113, "Further questions": "Is it true that dim 𝒮′_Σ(u) ∩ K [upper Minkowski dimension] is at most d − 2 for any compact K ⊂ Σ (ε₁ ≡ 1)? What about the (slightly) easier case where Ω is a C¹ domain?" Here 𝒮′_Σ(u) is the set of the points of Σ near which u changes sign.

**Setting.** Ω ∩ B₁ is the region above the graph of a Lipschitz function f in the unit ball; h ≢ 0 is harmonic in Ω, continuous on the closure and zero on ∂Ω ∩ B₁; 𝒮(h) is the set of all p ∈ ∂Ω ∩ B_{1/4} such that h has a zero in Ω ∩ B(p,r) for every r > 0.

**Result. VERIFIED** (two independent complete proofs).
- *Theorem 1.* If f ∈ C¹, then 𝒮(h) has upper Minkowski dimension at most d − 2. This is sharp (h = y₁y_d in the half-space). It answers the second sentence of the question of Gallegos for harmonic functions.
- *Theorem 2.* For every ε > 0 there is τ_*(d,ε) > 0 such that the dimension is at most d − 2 + ε if Lip f ≤ τ_*.
- *Corollary 3.* All p with limsup_{r→0} N_h(p,r) = ∞ belong to 𝒮(h). So in C¹ domains they form a set of dimension at most d − 2.
- *Mechanism (Proposition 4).* Boundary points at which the index has nearly the same value N ≥ (d+3) log 2 on the scales between 1 and R lie close to the boundary of the convex hull of their projections to ℝ^{d−1}, with constants that do not depend on N.

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 7085f4dcdb309645f13de6cb0683e041 as audited; 2a14c00cd2f2be2d129ab59126a7c5da with the appended errata | first proof (the version of 01:24 PT had the md5 c592131e31d5027da896c7bc6b464889) |
| `audit_hostile_A.md` | 677ecb18f772e5dd90612a0d04a1ecd6 | hostile audit |
| `blind_statements_A.md` | 0b4241bd9f98675e26f33bcac72bec50 | level 1: statements only (two wrong side remarks, see errata, item 8) |
| `blind_hints_A.md` | a3ab65fa595ad3ec5b16e4f495c2c985 | level 2; not opened, not needed |
| `blind_reconstruction_A.md` | c525f4baecf21c12b8107e26207f7dcc | second complete proof, with a different proof of the main step |
| `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 01:26–02:03 | Theorems 1, 2, Corollary 3, Proposition 4 and all lemmas: VALID, every inequality recomputed; seven fixes, text only |
| Blind reconstruction A, level 1 | 01:27–02:28 (complete proofs on file at 01:44) | all claims VALID, own complete proof; no correction of a claim, two side remarks of the statements file corrected; re-derived line by line by two helper readers |
| Reading of the first proof by the recorder (author of the blind reconstruction) | after 02:28 | no gap; see Section 3 |

**Fixes.** They are listed as items 1–8 in "Errata after the audit" at the end of `constructor_A.md`. They concern credits (item 1 is the important one), one sentence of the header, the definition of the set in Corollary 3 (limsup), bibliographic data, and the two side remarks of the statements file. No step of a proof changes. The sheet uses the corrected wording.

## 3. Notes of the recorder

*First proof (`constructor_A.md`).* If q lies well inside the convex hull of points with the same index, then h is, near a point at height ρ ≫ 1/c above q, concentrated near the vertical axis in all horizontal directions. A Carleman inequality in the interior, with the weight log|x| − κ|x′|²/ρ² + κ′(x_d − X)²/ρ², excludes this. Recomputed: Lemma 1.4 (slopes, ε₁ = 2η + 10a); Lemma 2.1 (exit probabilities, iteration) and Lemma 2.2; Lemma 3.1 (commutator, sign of (3.1), absorption of the errors); (4.3)–(4.12) and the final inequality n³ ≤ C_ρ e^{−7n/ρ²}; the compactness argument of §5; Lemmas 6.1, 6.2, 6.4 and the count (6.5)–(6.6); the order of the choices of the constants in Theorems 1 and 2; Corollary 3.
*Second proof (`blind_reconstruction_A.md`).* h is exponentially small in all directions that are not nearly vertical. So h can be cut off before it reaches the boundary, and one gets a harmonic v = ΣP_k in a full ball that is exponentially small in the lower half. For Γ(z) = Σ‖P_k‖²(−z)^k this means that Γ is exponentially small on the positive axis, while |Γ(z)| ≤ Γ(−|z|). The two constants theorem then makes ∫v² = Γ(−t²) exponentially small, which contradicts the growth of h. This is the argument that is outlined on the sheet. Bounded N (compactness) and the count over the scales are similar in the two proofs.
*Common sources of both proofs:* the log-convexity theorem of Kukavica and Nyström (proved again in both checks) and the almost monotone index (Lemma 4 of Logunov, Malinnikova, Nadirashvili and Nazarov).
*Credits.* Read by the recorder in the texts: Gallegos, Theorem 1.1, Proposition 1.9 and "Further questions"; Cai, main theorem; Kenig–Zhao, arXiv:2212.01541, Theorem 1.2, and arXiv:2402.08881, §4; Jiang–Wang, Theorems 3.5 and 4.8; Teng–Wang–Zhu, Lemma 2. Journal data from Crossref.
*The usual singular set.* §6 of the audit shows that the bound d − 2 is false for the larger set {∇h = 0}: there are a C¹ domain and a positive h ∈ C¹(Ω̄) for which it has dimension d − 1. The recorder has checked the argument (peak function F on a null set of dimension one, q = C − log(1 − F), Φ = ∫q). It is not on the sheet, and nothing is claimed about its novelty.

## 4. Known and new

*Known:* the bound d − 1 − ε₁ (Gallegos 2023 for small Lipschitz constant and for equations with Lipschitz coefficients; Cai 2025 for quasiconvex Lipschitz domains); locally finite sets for d = 2 (Gallegos); for C^{1,Dini} domains 𝒮(h) = {∇h = 0} on the boundary (Gallegos), with locally finite (d−2)-dimensional measure (Kenig–Zhao 2022). For C¹ domains and h with a *uniformly bounded* index, Theorem 1 follows in substance from Kenig–Zhao 2025 (§4, extension across the boundary with continuous coefficients) and Jiang–Wang 2026 (Theorem 4.8, volume estimates for quantitative strata). The interior analogue of Proposition 4 is the simplex lemma of Teng, Wang and Zhu (arXiv:2612.35272, 21 December 2026, Lemma 2); see also Foster–Gallegos (arXiv:2508.21214).
*New as far as we can tell:* Theorems 1 and 2 and Corollary 3, without a bound for the index; Proposition 4 at a rough boundary, uniformly in N.

## 5. Open

- The bound d − 2 for Lipschitz domains with a fixed small constant (first sentence of the question of Gallegos), and equations with variable coefficients.
- Finiteness of the (d−2)-dimensional measure, or rectifiability, of 𝒮(h) in C¹ domains, d ≥ 3. The examples of Kenig and Zhao with infinite measure are positive functions, for which 𝒮(h) is empty.
- The largest possible dimension of the set of points with unbounded index in C¹ domains; it lies between d − 3 and d − 2.

(Added on 22 December 2026, 20:50 PT: the first two items have been answered since, for harmonic functions. The bound d − 2 is false for Lipschitz domains, however small the constant is (`targets/boundary-sign-change-lipschitz`, Theorem 1). In C¹ domains finite measure and rectifiability are false in general (Theorem 2 there) and true under the square Dini condition for functions with bounded doubling index (`targets/boundary-sign-change-square-dini`). Paper: `paper/boundary-sign-changes`. Equations with variable coefficients and the third item are still open.)

## 6. Record

Recorded on the sheet N099 as Theorem 3 (second complement; 𝒮(h) is called 𝒵(h) there) on 22 December 2026, 02:41 PT. Progress, result, target and the counts do not change: the printed question of N099 was already settled. The sheet N100 (Lin's conjecture) is not changed, since the result says nothing about it: for C¹ domains and for small Lipschitz constant the conjecture is Tolsa's theorem.
Statements in other files that are now outdated (not changed): `paper/boundary-doubling-c1-domains/main.tex`, line 133 ("How large can the set of boundary points with unbounded doubling index be in a C¹ domain?": now at most d − 2), and `paper/boundary-doubling-c1-domains/STATUS.md`, line 48 ("is under check").
