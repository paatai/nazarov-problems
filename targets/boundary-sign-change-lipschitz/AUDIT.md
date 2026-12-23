Curated by Paata Ivanisvili

# AUDIT — target `boundary-sign-change-lipschitz` (third complement to N099; 22 December 2026, PT)

**Questions.** J. M. Gallegos, Calc. Var. PDE 62 (2023), 113, "Further questions", first two items: "Is it true that dim 𝒮′_Σ(u) ∩ K [upper Minkowski dimension] is at most d − 2 for any compact K ⊂ Σ (ε₁ ≡ 1)? What about the (slightly) easier case where Ω is a C¹ domain?" and "Is the set 𝒮′_Σ(u) (d − 2)-rectifiable?" Here Σ is a part of the boundary of a Lipschitz domain with small constant, u is harmonic (or solves an elliptic equation), u = 0 on Σ, and 𝒮′_Σ(u) is the set of the points of Σ near which u changes sign. On the sheet it is called 𝒵(h).

**Result. VERIFIED** (two independent complete proofs), d ≥ 3.
- *Theorem 1.* There are c, τ₀ > 0, depending only on d: for every τ ≤ τ₀ there are a domain above the graph of a function f with Lip f ≤ τ and a harmonic function h ≢ 0, zero on the graph, for which 𝒵(h) has Hausdorff dimension at least d − 2 + cτ².
- *Theorem 2.* Let ω be a modulus of continuity, ω(r)/r nonincreasing, ∫₀¹ω(r)²dr/r = ∞. For every τ > 0 there are such examples with f ∈ C¹, |∇f| ≤ τ and ∇f with modulus ω, for which 𝒵(h) is not of σ-finite (d−2)-dimensional Hausdorff measure.
- *Consequences.* The first question has the answer **no** for Lipschitz domains, however small the constant is (for C¹ domains the answer is yes, target `boundary-singular-set-dimension`). The second question has the answer **no**, even for C¹ domains.
- *Mechanism.* Rows of bumps on the boundary, at rapidly decreasing scales and next to the current curve of sign change, move this curve by a multiple of the height of the bumps. The slope of the displacement is of order τ_k, so the length grows by the factor 1 + cτ_k² in each step, while the slopes of the boundary do not add up.

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 759292be1303be7dc7b22bdd0e528a74 as audited; 68ef2d93ac76320eed30b079d157c0bf with the appended errata | first proof |
| `constructor_A2.md` | 081b18f4971f6f12c4c12e80280e79fa | remark on the second question |
| `audit_hostile_A.md` | 441172c119e2872468dd684c1f9c802c | hostile audit |
| `blind_statements_A.md` | 2559ddee7d9a246b6f5fe70bbc8f3df6 | level 1: statements only |
| `blind_reconstruction_A.md` | 2bc90af4563b06c94f0f8514527a9e12 | second complete proof, different in all estimates |
| `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 04:00–04:22 | Theorems 1, 2 and all lemmas: VALID, every step derived again; six fixes, text only |
| Blind reconstruction A, level 1 | 04:01–04:25 (complete proofs on file at 04:13) | both theorems VALID, own complete proof; no correction of a claim |
| Reading of the second proof by the recorder (author of the hostile audit), after his verdict was saved | after 04:19 | no gap; see Section 3 |

*A third proof.* `paper/boundary-doubling-c1-domains/code_audit1/optional_sharpness.diff` (md5 e0507d6e75caad7d8b0df8bd74c26f90) contains a proof of the qualitative part (dimension larger than d − 2 for every bound of the Lipschitz constant; not σ-finite in some C¹ domains). It was written by an auditor of that paper before he had seen this target, and it was read and found correct by the writer of the paper (`SECOND_CHECK_optional.md` there, item 3). I have not checked it.

**Fixes.** They are listed in "Errata after the audit" at the end of `constructor_A.md`: the second question, credits, one constant, "open disc", d ≥ 3, bibliographic data, and the normalization f(0) = 0 that is used on the sheet. No step of a proof changes.

## 3. Notes of the recorder

*First proof (`constructor_A.md`).* The estimates are uniform in the generation because the doubling index at the points of the curve lies between the values of the degrees 3/2 and 5/2 at all scales; the first order response to the bumps is computed by a compactness argument, and the function ψ is not constant because its first Fourier coefficient is positive. The two quoted lemmas of the project are verified; the second one is needed only for one fixed degree, and then has a proof of a few lines (audit, Section 4).
*Second proof (`blind_reconstruction_A.md`).* No doubling index and no compactness: the function is written near the curve as A(n·(x − p))z plus an error that is controlled by an explicit recursion η_{k+1} = C₆(η_k/K + τ_k). Recomputed: (3.1)–(3.3), (L1)–(L3); the three parts of Lemma 3.1 (exponent −3, number of points by (H4), amplitude by (L2) and (H4)); (4.1)–(4.11) and the induction (H1)–(H4); Lemma 5.1 (Hopf at the points opposite to the bumps, decay Λ^{-3} + K^{-1} between them, count of the arcs, (5.2) and the loss CK^{-3/4}τ_k²); 6.1 with (6.1) (comparison function W); (6.2) and (iv); 7.1 and 7.2 with the set G of scales. This is the proof that is outlined on the sheet.

## 4. Known and new

*Known:* d − 1 − ε₁ for small Lipschitz constant (Gallegos 2023) and for quasiconvex Lipschitz domains (Cai 2025); a finite set for d = 2 (Gallegos); for C^{1,Dini} domains rectifiability and locally finite (d−2)-dimensional measure (Kenig–Zhao 2022 with Gallegos, Proposition 1.9). The examples of Kenig and Zhao (2023) with infinite measure are nonnegative functions, for which 𝒵(h) is empty. The quadratic effect of small deviations is classical for curves: Bishop–Jones 1997, Becker–Pommerenke 1987, square Dini conditions (Anderson–Becker–Lesley 1988, Toro 1995, Badger–Gill–Rohde–Toro 2014); in the interior of plane domains Jiang–Wang 2026 (Proposition A.1) have a nodal line of infinite length for an equation with continuous coefficients.
*New as far as we can tell:* Theorems 1 and 2 and the two answers.
*Searches:* 22 December 2026, 04:05–04:20 PT, listed in the audit, Section 6; the questions are still listed as open in the thesis of Gallegos (2025).

## 5. Open

- Finite measure if ∫₀¹ω dr/r = ∞ but ∫₀¹ω²dr/r < ∞: target `boundary-sign-change-square-dini` (not yet checked when this was written).
- An upper bound d − 2 + C(d)τ² for Lipschitz constant τ (known: d − 2 + ε(d,τ), ε → 0). For the construction itself the order τ² is right (blind reconstruction, 8.1).
- Equations with variable coefficients.

## 6. Record

Recorded on the sheet N099 as Theorem 4 (third complement) on 22 December 2026, 04:25 PT. Progress, result, target and the counts do not change: the printed question of N099 was already settled.
Statements in other files that are now outdated (not changed): `targets/boundary-singular-set-dimension/AUDIT.md`, Section 5, first two items (the bound d − 2 for a fixed small constant: false; finiteness and rectifiability in C¹ domains: false in general), and the end of `targets/boundary-singular-set-dimension/constructor_A.md`, errata, item 8 ("is open as far as we know"). The paper `boundary-doubling-c1-domains` says only that it does not discuss these questions; it is not outdated.
