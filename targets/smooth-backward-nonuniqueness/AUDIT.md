Curated by Paata Ivanisvili

# AUDIT — target `smooth-backward-nonuniqueness` (N181; third run; 21 December 2026, PT)

**Question.** F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5, second paragraph: must two solutions in L^∞(0,∞) of (Ax)′ = −x + 𝒢(x) that agree for t ≥ t′ > 0 agree for all t > 0? Here A is bounded and self-adjoint, and 𝒢 satisfies (1.2): 𝒢 ∈ C^∞, 𝒢(0) = 0, sup‖D𝒢‖ ≤ 1/4, all derivatives bounded.
By-product: Problem 3.4 of J.-L. Lions and B. Malgrange, Math. Scand. 8 (1960), p. 285.

## Verdict (21 December 2026, 21:29 PT): VERIFIED — the answer is no; N181 is disproved
Both checks have passed. Final form of the result (sheet N181, Theorems 1, 2 and Corollary 3): for every γ ∈ (0, 1/4] and s > 1 there are a compact, injective, positive self-adjoint A and 𝒢 with (1.2), sup‖D𝒢‖ ≤ γ, of Gevrey order s with uniform constants, and two bounded C^∞ solutions that coincide for t ≥ t_*
and differ at every t ∈ [0, t_*). The linear equation (Ae)′ = −(I − P(t))e with a small coupling P of Gevrey order s has a solution that vanishes exactly for t ≥ t_*. Hence backward uniqueness also fails for parabolic equations given by coercive, non-symmetric forms that are smooth in t (Problem 3.4 of Lions and Malgrange).

## Files
| File | md5 | Remark |
|---|---|---|
| `SKETCH.md` | 90c7daca633b9647962976ccc1e6ffb2 | the idea with which the work began |
| `constructor_A.md` | 769964ca6d30b30b8730394df3e73fcc (audited, 20:21 PT); eb9b88556762b5a5fbccf246f43424e3 (now) | Theorems 1–3, Corollary 4. Since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | cbceb124242ed976702f5b1aacc2eca1 (audited; unchanged) | Theorems 5, 6, 7, 9, 10, Corollary 11, Remark 8, Proposition P |
| `constructor_A3.md` | b1bd4d5a531e4cca6967be158b67ba78 (state of 22:14 PT) | corrections to both files, and additions that are **not audited** and not used on the sheet: Part VII (the explicit 2×2 system in every class C{M} that is not quasi-analytic) and Part VIII (the same with one scalar equation) |
| `blind_statements_A.md` | 2e3d93bf4f6d026b0914745d504aafa2 | statements given to the blind reconstruction (Theorems 1–3) |
| `blind_reconstruction_A.md` | 3ae285758ca29ffdb7787aa60200c34f | |
| `audit_hostile_A.md` | 0fb6c017eef2c59bd6ba7133d90ad3d1 | |
| `explicit_example.md` | 72b6453554ce458c13176aa16131ac15 (given to the second reader); c6a25791830564c16ebf4a8b781e8f84 (now; only the line "By hand" in Section 5 differs) | Theorem E: the explicit example of the sheet (Theorem 4 there), found while recording |
| `audit_explicit_example.md` | 824f6c6ae1d3d4c57aa9d0570757800d | second check of `explicit_example.md`, by a reader who saw only this file |
| `blind_statements_A2.md` | 32ca66b6ab0f7526095ad9813f0482a6 | statements for a blind reconstruction of (a), (b), (c) of the sheet (22:13 PT) |

`code_A/`, `code_blind_A/`, `code_audit_A/`, `code_record/`, `code_audit_E/` are numerical evidence and are not used in any proof.

*Update (22 December 2026, 23:37 PT):* `constructor_A3.md` has the md5 867da4c60b582789e082f9541bbd2de9 now; since the state of 22:14 PT only Section VIII.1 was added (22:55 PT: in the example of Part VIII, u has no zeros for t < t_*; Theorem 14). Part VIII with this addition has been checked since then: `blind_reconstruction_A3.md` (md5 f66feacb748f2631c41c7f585b8ab611, in the repository since 22 December, 00:15 PT) has an own complete proof for every class C{M} that is not quasi-analytic, VALID; and both paper audits checked the proof in `paper/smooth-backward-nonuniqueness` (Theorem 1.3, Section 4 there). This record has no hostile audit of Parts VII and VIII as they are written in `constructor_A3.md`. No check of the 2×2 system of Part VII, a second proof of Theorem 5(a), is recorded; the paper has one scalar equation in its place.

## Checks
- **Hostile audit A** (20:38–21:29 PT). `constructor_A.md`: Theorems 1, 2, 3 and the remarks 3.11 VALID; Corollary 4 VALID, one line to be added; no gap in a proof. The question is the one of the source, point by point (Section 2 of the audit). Wording: fixes 1–5. `constructor_A2.md`: Theorems 5, 6(b), 7, 9, 10, Corollary 11, Remark 8 and Proposition P VALID;
  Theorem 6(a) VALID for γ ≤ 1/4, with fix F2 for larger γ; the paragraph "The threshold" VALID WITH FIX F1. Independent numerical tests in `code_audit_A/`.
- **Blind reconstruction A** (level 1, from the statements only; finished 20:04 PT). Theorems 1, 2, 3 VALID with own complete proofs; no correction. The construction is different: tensor powers of a rotating solution of a 2×2 system instead of nilpotent blocks with Gaussian states. A second proof of Theorems 1 and 2 (not of Theorem 3) with 2×2 blocks follows the operator of Pliś (1961).
  It also contains, unasked, the answer to Problem 3.4 of Lions and Malgrange (its Section 10), found independently of `constructor_A.md`.
- **Third reading** (21:45–22:10 PT) by the recorder, who is the author of the hostile audit and had not seen the blind reconstruction before: its Sections 1–10 were checked line by line (all constants in Lemmas 1–3, the windows, the equation, smoothness at t_*, the size of P, the nonlinear step, the Gevrey bounds for P and 𝒢); no gap. Remark 8.3 (one example for all s > 1) was read, not recomputed, and is not used.
- **Second check of the explicit example** (finished 22:27 PT) by a reader who saw only `explicit_example.md`: Theorem E, its Gevrey bound, the application to Problem 3.4 (Section 3) and the passage to the question of the source (Section 4) VALID, no fix required. The remark on Gevrey order 2 at the end of Section 4 is true, and the report supplies a proof (item 13).
  Own numerical test in `code_audit_E/` (equation with u differentiated numerically: relative residual at most 8·10^{−79}; operator equation of Section 4 tested against trigonometric polynomials). The report also proves a stronger statement, which the recorder has checked: u(t,x) ≠ 0 for all x and 0 ≤ t < t_*, so c = (u_t − (b∂ₓ)²u)/u on the whole circle.

## What was checked twice and what once
| Statement (numbers of the sheet) | Checks |
|---|---|
| Theorems 1 and 2, every s > 1 | two independent proofs (a third one for the C^∞ version) |
| Corollary 3 (Problem 3.4 of Lions and Malgrange) | two independent derivations |
| Theorem 4 (explicit scalar parabolic equation) and the passage from it to the question; Gevrey order 2 | two checks of the same proof: by the recorder who found it (by hand, symbolically, and numerically in `code_record/`), and by the second reader (`audit_explicit_example.md`). Related: the 2×2 version for every s > 1 (A2, Theorem 10) passed the hostile audit; the author of `constructor_A.md` wrote a scalar form with the reflection x ↦ π − x at about the same time (A3, Part VIII) |
| (a) every class C{M} that is not quasi-analytic, M_l/l! log-convex (A2, Theorems 5 and 9) | two checks: hostile audit, and `blind_reconstruction_A2.md` (md5 fbb738bf4147f8b34c88cfa426a25af6, 22 December 2026, 00:12 PT; VALID, own proofs) |
| (b) which operators A (A2, Theorems 6 and 7) | two checks: hostile audit, and `blind_reconstruction_A2.md` (VALID, own proofs) |
| (c) A ≥ 0 and D𝒢 self-adjoint: uniqueness | injective A: verified earlier (target `backward-uniqueness`); A ≥ 0 with a kernel: two checks (hostile audit of A2, Part III; `blind_reconstruction_A2.md`, Remark 8, VALID) |
| 𝒢 = 0 near the origin is possible (one sentence on the sheet) | two checks: found in the audit (Remark M1; two lines); `blind_reconstruction_A3.md`, Addition 16, VALID |
| A2, Theorem 10 and Corollary 11 (explicit 2×2 system for every s > 1) | one check; not on the sheet (Theorem 4 replaces it there) |

Until 22 December 2026 the sheet said that (a)–(c) had been checked only once; since 01:47 PT it says that each of them passed both checks. (Table updated 01:51 PT.)

## Fixes
Fixes 1–5 (Section 7 of the audit): all applied on the sheet; listed as errata at the end of `constructor_A.md`. F1–F5 (Section B4) concern `constructor_A2.md`; they are listed in `constructor_A3.md`, Section 1, and F1–F4 are applied on the sheet (F5 is not used there). Statements that the question is open were changed
on the sheets N181, N182, N183, in `catalog/openness/F_operators_pde.md` and in the papers `paper/smooth-backward-uniqueness` (version 2, revision 2) and `paper/backward-uniqueness` (status revision). The paper `paper/nonsmooth-decay` contains no such statement.

## Known and new
- Known: the mechanism of the first proof (nilpotent blocks that decay first slowly and then fast, transfer to faster blocks by exponentially small terms, infinitely many steps in finite time): A. Pliś, J. Math. Mech. 9 (1960), 557–562, for elliptic systems with C^m coefficients. A version of Theorem 2 with P ∈ C^m, m < ∞, can be read off from it (A2, Proposition P). A. Pliś, Comm. Pure Appl.
  Math. 14 (1961), 599–617, has elliptic operators with C^∞ coefficients; a C^∞ version of Theorem 2 may be implicit there. This paper was not accessible; it is quoted after Alinhac (Journées EDP 1981, exp. 7) and Matsumoto (Proc. Japan Acad. 50 (1974), 100–103). Making the coefficient of a linear equation autonomous by an additional unknown is standard.
- New as far as we can tell: the answer to the question of the source; the C^∞ and Gevrey versions for A > 0 and for coercive forms, hence the answer to Problem 3.4 of Lions and Malgrange; the explicit parabolic equation; (a) and (b), except the positive half of (a) for coercive forms. For most sequences M (M_{j+l} ≤ C^{j+l}M_jM_l) that half follows from H. Tanabe, J. Math. Soc. Japan 19 (1967), 521–542, Theorem 3.3, and for forms analytic in t from T. Kato, H. Tanabe, Osaka J. Math. 4 (1967), 1–4 (corrected on 22 December 2026). No example of backward non-uniqueness for a parabolic equation with coefficients that are C^∞ in all variables was found.
- Citation indexes, 21 December 2026: no work cites the source. Among the works that cite Lions–Malgrange none answers Problem 3.4 (titles read); it is recalled as a problem in arXiv:1912.09372, Remark 11.

## Open
(1) The bilinear model 𝒢(x) = B(x,x) with solutions that are not small (the case of the Boltzmann equation at large amplitude); analytic 𝒢 without uniform Cauchy estimates. (2) Quasi-analytic classes C{M} with M log-convex but M_l/l! not log-convex. (3) The exact condition on A: the gap between Σ exp(−C N_k) = ∞ and "≫ log k dimensions in every window".
(4) Indefinite A with self-adjoint D𝒢.

## Recorded
Sheet N181 (disproved), 21 December 2026, 22:08 PT; the second check of Theorem 4 was entered at 22:29 PT. The older results on this sheet, items (A)–(E) and linear 𝒢, belong to the target `smooth-backward-uniqueness` and are unchanged.
