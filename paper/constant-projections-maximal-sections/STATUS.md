Curated by Paata Ivanisvili

# STATUS: `paper/constant-projections-maximal-sections`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Note of 30 December 2026, 01:48 PT: ℝ⁵; the paper stays FINAL.** The case ℝ⁵ of Theorem 3(b) far from the ball, the last one that was open, is settled in `paper/constant-maximal-sections-symmetry` (Theorem 1.2 and Corollary 1.3; the statement passed a hostile audit and a blind reconstruction; the paper is final, two independent paper audits). The paper says so now in Section 1.3 and in Section 9, item (3), with one new reference. **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed. Exact text: `REVISIONS.md`.
`main.tex` md5 `c3a3305305cca2e168f9866af35fd39e`, `main.pdf` md5 `d2f64d091ae5f05208cc2f9efbe8a959`, 25 pages; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `de664bd58d0b59672e94aeb11767f50e`, `main.pdf` md5 `e43844afe04386cadf3762ece70e51c5`.

**Note of 29 December 2026, 21:09 PT: real-analytic functions; the paper stays FINAL.** Section 1.4: the variance V_φ is not constant for a non-linear odd function φ that extends holomorphically to a certain fixed, large complex neighbourhood of the sphere: `paper/constant-maximal-sections-analytic`, Theorem 1.3 (final, passed two independent paper audits; problem N110, `targets/constant-maximal-sections-2/AUDIT.md`: hostile audit and blind reconstruction passed). New reference [RAP]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `de664bd58d0b59672e94aeb11767f50e`, `main.pdf` md5 `e43844afe04386cadf3762ece70e51c5`, 25 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `05aadfbe857f7efafde6d1d26fa32cfe`, `main.pdf` md5 `6929861a3f318102bf89e8775473e8a0`.

**22 December 2026, 23:18 PT: dated note added, the paper stays FINAL.** The cases ℝ¹⁴ and ℝ²⁶ have been settled since the merge (`targets/maximal-sections-cartan`, Part II: hostile audits and blind reconstructions; sheet N110, item (vi)). The paper says so now after Theorem 4 and in Section 9, item (3), with one new reference. No theorem, proof or number of a statement changed; the note was not read by the paper auditors. `main.tex` md5 05aadfbe857f7efafde6d1d26fa32cfe, `main.pdf` md5 6929861a3f318102bf89e8775473e8a0, 25 pages, 26 references (the other md5 sums in this file are older). Old and new text: last section of this file.

- **Title:** Convex bodies with constant projections and constant maximal sections in most directions. **Pages:** 25, 25 references, `amsart`. **Merged:** 22 December 2026, 14:14 PT.
- **Problem:** N110 (Bonnesen's question on constant M_K and P_K; Problem 1 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin). **The question stays open**; the paper says so in the abstract, in Section 1.1 and in Section 9.
- **Targets:** `targets/maximal-sections-projections/` (Theorems 1, 2), `targets/maximal-sections-cartan/` (Theorems 3, 4).

**md5**
- `main.tex`: 80af249b30506caf304edaa800ab2128
- `main.pdf`: e033888614bb8b44674aa3c1743aa24d
- `audit1.md`: dbeb2914b6b9f43eeba250934a1d63cf (ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 7); `code_audit1/fixes.diff`: 5199cd02cfb7d6e974fde3d2062ae102
- `audit2.md`: be0c55ae759e8a95b671546cb3bd8cc8 (ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 6); `code_audit2/fixes.diff`: c7556b65ce4d0850c0514e263ec2c029
- audited draft 1 (13:17 PT): `main.tex` 9831fecc2c22613aff2730b6287d9a1e

**Build:** pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Fixes applied

*Audit 1:* M1 (abstract: "positive but arbitrarily small measure"), M2 (Section 1.5: G ≥ 0 instead of G > 0), M3 (reference to Section 4 of [GRYZ12]), M4 (proof of Lemma 5.2: the kernels k_± on [½S_*,1] instead of [y₁,1]), M5 (Section 7.6: K is a union of level sets), M6 (the number κ in the proof of Lemma 7.8), M7 (marks `%R8` and `code/without_section8.diff` removed). *Audit 2:* m2 (what [HR26] treats), m3 (reference [CS, Theorem A]), m4 (the example before Lemma 7.8), m5 (the case b = 0 in the proof of Lemma 4.2); m1 and m6 are M5 and M7.

The repair M4 was checked line by line by the merger: a(ε;S) = k₊(S,y₊) is needed for S down to S_* = S₀−4δ₀, where y₊ is smaller than y₁ = S₀−3δ₀. On [½S_*,1] the kernels are smooth and positive, η and E vanish on [0,y₁], and Lemma 5.1 applies with y₀ = ½S_*; the integral in (5.2) still starts at y₁.

## Deviations from the audits

None. For Section 7.6 both audits propose a text; the text of audit 1 is used. The optional theorem in Section 4 of audit 1 (ℝ¹⁴ and ℝ²⁶ without closeness to the ball) is not one of the required fixes and is not included. Both cases have passed hostile audit and blind reconstruction and were recorded at 14:20 PT, after this merge (sheet N110, item (vi)); audit 1 has written complete sections with proofs. The second auditor has read them line by line and recomputed the computer algebra: correct, one wording changed (`code_audit2/second_reading_R14_R26.md`). Tested patches for the final text: `code_audit2/optional_both_final.diff` (34 pages), `code_audit2/optional_d14_final.diff` (30 pages).

## Statements and checks

| Statement | Source | Checks |
|---|---|---|
| Theorem 1 for 3 ≤ d ≤ 6; Theorem 2 for k ≤ 5 | `constructor_A2.md` | hostile audit A2, blind reconstruction A2; both paper audits |
| **Theorem 1 for d ≥ 7 and Theorem 2 for k ≥ 6, with the explicit set a₀ ≤ abs⟨u,e⟩ ≤ a₁** | `audit_hostile_A3.md`, Section 6; `addendum_one_interval.md`; the proof in Section 4 of the paper is a third one | two proofs by two readers; the proof in the paper was checked line by line in both paper audits. The target record had only the weaker form with finitely many intervals of directions (hostile audit A3, blind reconstruction A3) |
| Theorem 3 (a), (b); Propositions 7.4, 7.6, 7.9 | `constructor_A.md`, `constructor_A2.md` (Cartan) | hostile audits A, A2, blind reconstructions A, A2; both paper audits |
| Theorem 4 (dimension 8, no closeness), Section 8 | `constructor_A3.md` (Cartan) | hostile audit A3, blind reconstruction A3; both paper audits |
| Theorem 6.1 (Nash–Moser with uniform constants), appendix | `supplement_A2.md` | hostile audit A2; both paper audits |

## Proofs that differ from the reports

1. Lemma 4.2: the identity is reduced to the moments (4.3); positivity is read off from (4.6), the product formula (4.8) is proved with Gaussian vectors; for d = 3 the kernel is an image measure.
2. Lemma 4.3 and Section 4.3: upper bound by a maximum principle, smoothness by the implicit function theorem with the dilatation parameter, start with a cut-off logarithm.
3. Proposition 7.2: Laplace transform of the cone of positive definite matrices. 4. Proposition 7.5: the constants by hand (not optimal). 5. (7.16) for m = 4, 8: the estimate of the Radon transform for integer orders.
6. Lemma 3.1 follows the blind reconstruction A2, Section 8 the blind reconstruction A3, the appendix `supplement_A2.md`.

## Overlap with other papers

Nothing is proved twice except the formulas of Section 2 and Lemma 5.1, which are in `paper/bonnesen-counterexample` ([BQ]) and are credited there. `paper/bonnesen-sections` ([CS]): Theorem A is used, Theorems B and C are quoted. `paper/ball-chords-brightness` ([BC]): other pairs of functions, quoted only.

## Scripts (evidence only, no proof uses them)

`code/check_kernel.py` (Lemma 4.2), `check_volterra.py` (Section 4, d = 5, 7, 10), `check_width.py` (Proposition 7.2), `check_spectral.py` (Proposition 7.5, exact arithmetic), `check_r8.py` (Section 8, symbolic); outputs in the `.txt` files. Own programs of the auditors in `code_audit1/`, `code_audit2/`.

## Not seen in the original

Saint Raymond 1989 (hence the proof in the appendix), Cartan 1939, Münzner 1980 and 1981, Harish-Chandra 1957, Itzykson–Zuber 1980, Faraut–Korányi 1994, Gardner's book. *Before an announcement:* the report of the workshop 26w5574 (2026) names "the Klee and Bonnesen problems" as resolved, without a reference; Section 1.4 quotes it together with Gardner's update of September 2026 ("appear to be open"). Asking one of its authors is still recommended.

## Dated note of 22 December 2026, 23:18 PT: old and new text

1. Section 1.3, last paragraph. Old: "Our results say nothing about invariant bodies in $\R^5$, $\R^{14}$ and $\R^{26}$ that are not close to a ball." New: the same sentence, followed by "(Note added on 22 December 2026: for $\R^{14}$ and $\R^{26}$ this has been settled since then \cite{N110}. Closeness to the ball is not needed there either, so in Theorem~\ref{t:coh}(b) it is needed at most for $d=5$.)"
2. Section 9, item (3). Added at the end: "(For $\R^{14}$ and $\R^{26}$ see the note after Theorem~\ref{t:eight}; only $\R^5$ is left.)"
3. Bibliography. New item [N110]: the problem sheet N110, and the folder with the complete proofs.

The optional patches named under "Deviations from the audits" (`code_audit2/optional_both_final.diff`, `code_audit2/optional_d14_final.diff`) were made for the version of 14:14 PT (`main.tex` md5 80af249b30506caf304edaa800ab2128). With one of them the note has to be adapted.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The texts of the old and the new PDF were compared word by word.
