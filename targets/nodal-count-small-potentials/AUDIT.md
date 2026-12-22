Curated by Paata Ivanisvili

# AUDIT — target `nodal-count-small-potentials` (N092, reading (ii) for small potentials; lead L1 of `catalog/recheck/sweep2_C2.md`; 21 December 2026, PT)

## Verdict (21 December 2026, 22:39 PT): VERIFIED — Theorem 1, Corollary 2, Theorem A
Recorded on the sheet N092 (partial; half disk unchanged) at 22:58 PT. The recorder was the hostile auditor A, so there was no separate third reader; for the record I read the complete blind reconstruction A and rechecked its main steps.

**Result.** For V_ε = d₁x₁² + d₂x₂² + d₃x₃² + εx₁⁴ on the round sphere, d₁ < d₂ < d₃, 0 < |ε| < ε₀(d, δ), all V in a C²-neighbourhood of V_ε and all t > 0: for n ≥ n₀(V, t) at least c(2n+1) of the eigenvalues of −Δ + tV in the n-th cluster have only real eigenfunctions with at most δn² nodal domains. Hence N(φ_j) = (a + o(1))λ_j fails along every subsequence of density one for a non-empty C²-open cone of potentials: reading (ii) has a negative answer for an open cone of small smooth potentials.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ebd146d4fca1a58ccd1ca949a887acd9 | statements and proof; as audited (md5 ee921ffc85f9fb4c0fa217471ccc6c5e, 21:35 PT), with the section "Errata after the audit" added at 22:45 PT |
| `blind_statements_A.md` | d099e833f0daf8121bc335306f388ec9 | statements for the blind reconstruction |
| `audit_hostile_A.md` | ec09149c9ae3857e594a64fb66f665b0 | hostile audit A; code and output in `code_audit_A/` |
| `blind_reconstruction_A.md` | 3425d6354b54f0050c569f56715e8173 | blind reconstruction A, level 1; code in `code_blind_A/` |
| `blind_statements_B.md` | 6ac71054183de4447f44b33c302fdfa6 | statements of part 2 (not verified yet) |
| `sheet_wording_B.md` | bca96dc523423955ba64c9defff263de | prepared text for part 2, not in use |

## Hostile audit A (started 21:46 PT; verdicts delivered 22:32 PT; report completed 22:58 PT)
- Theorem A, Theorem 1, Corollary 2 and all lemmas: VALID, no gap. All cited theorems were compared with their sources.
- Text around the theorems: VALID WITH FIXES. F1 credit to Kurlberg–Wigman; F2 later versions of the question; F3 numbers in Remark 9.4; F4 a wrong sentence on the sheet; F5 notation. No fix concerns a proof.
- Numerics with an independent program: the number of nodal domains grows like n, not like n²; the predicted amplitudes agree with the eigenfunctions within about 2 %.
- The version of the report delivered at 22:32 PT (md5 fc4e23b36c36bb722f30b177d257d1a9) had a placeholder instead of the table of numerical results. The completed version contains the table, one corrected attribution (Section 1), corrected numbers in F3 and the condition δ < a in Section 0 and in wording (B). Verdicts and Section 6 are unchanged.

## Blind reconstruction A (level 1; 22:39 PT)
- Theorem 1 and Corollary 2: VALID, complete own proof by a different route: two equations with errors O(1/n) instead of the averaged equation to all orders, compactness in L² of the amplitudes, comparison on discs of radius r/n, a localized area bound; an algebraic proof that the amplitudes differ.
- It gives slightly more: a C¹-neighbourhood is enough (this is also in `constructor_A.md`), and c depends on d₁, d₂, d₃, δ only.

## Fixes
| Fix | Where applied |
|---|---|
| F1 credit: two waves of different amplitude (Kurlberg–Wigman, Adv. Math. 330 (2018), Lemma 6.1) | errata E1; sheet (proof in brief, credit, references) |
| F2 later versions: Sodin 2016, Question 8; Sodin 2020, Question 4 | errata E2; sheet (section Statement, What remains open) |
| F3 counts in Remark 9.4 | errata E3 |
| F4 "Nothing unconditional is known … for any other surface" | sheet (Previous results), `catalog/openness/C2_nodal.md` |
| F5 two cut-offs with one letter | errata E5 |
| Attribution of the statement on level sets (averaging, not Macià–Rivière) | errata E4; sheet (Previous results); audit report, Section 1 |

## Known and new
- Known: averaging and the distribution of the eigenvalues in a cluster (Weinstein, Guillemin, Colin de Verdière); invariance and structure of the limit measures (Macià–Rivière 2016); two plane waves of different amplitude have no closed nodal line (Kurlberg–Wigman 2018); the drop of the nodal count under perturbation of a separable system, numerically (Aiba–Suzuki 2005).
- New as far as we can tell: the theorem and the corollary, that is, the use of these facts for individual eigenfunctions of −Δ + V on the sphere.

## What stays open
- Reading (ii) for perturbations of the metric (Remark 9.1 of `constructor_A.md` is a sketch and is not claimed).
- The version of 2020 of the question, "at least some portion of them": not decided by Theorem 1.
- Potentials outside the cone; potentials that are not smooth or change with the energy; limsup N(φ_j) = ∞ (Sodin 2016, Question 8).

## Part 2: Theorem B (not verified yet, not on the sheet)
For every δ in (0, 1) a C²-open cone of potentials for which at least (1−δ)(2n+1) eigenvalues of the n-th cluster have only eigenfunctions with at most δn² nodal domains; and n₀(V, t) independent of t in (0, 1]. Statement: `blind_statements_B.md`; proof: `audit_hostile_A.md`, Section 6. Checks under way: blind reconstruction B (`blind_reconstruction_B.md`) and hostile audit B (`audit_hostile_B.md`). If both are positive, `sheet_wording_B.md` replaces the present text of the sheet.

## Note (22 December 2026, 15:52 PT): what has been settled since
- **Theorem B (Part 2) is verified.** Hostile audit B (`audit_hostile_B.md`, md5 c1467595c4c25c1aa6e2d9cea6c14fdc, 21 December 2026, 23:06 PT) and blind reconstruction B (`blind_reconstruction_B.md`, level 1, md5 d549c2fdd06835753c15a919488d6d3d) are both VALID for Theorem B, its corollary and the uniformity in t. It is Theorem 1 of `paper/nodal-count-small-potentials`, which passed two paper audits. So "not verified yet" in the table and in the heading of Part 2 is outdated. The sheet gives Theorem B in the description of the paper; `sheet_wording_B.md` was not used.
- **Reading (ii) for perturbations of the metric** (first point of "What stays open") has been answered, also in the negative: `targets/nodal-count-perturbed-metrics/AUDIT.md`, 22 December 2026.
