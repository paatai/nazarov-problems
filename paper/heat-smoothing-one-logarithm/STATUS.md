Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-one-logarithm

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 10:15 PT: the dated note is sharper now.** Section 1.4 gives the exact rate 2d/p in Gauss space (best possible constant for all d together) and names the paper `heat-smoothing-gauss-space`, Section 1, as the source, in place of the sheet. No theorem and no proof was changed; version number and status stay. `main.tex` md5 62b15aacb79cabd339de3a428ca1b742.

**30 December 2026, 08:17 PT: dated note.** Section 1.4 says now that the analogue of the conjecture in Gauss space is proved for every p ≥ 2, with the rate d/(p − 1). On the cube the conjecture stays open for p > 2, and the results of this paper on the cube are the best ones that are known. Source: sheet N213, item (xii); `targets/heat-smoothing-7W/AUDIT.md`. No theorem and no proof was changed; version number and status stay. `main.tex` md5 then 4ea99954f07768786f6fb0be453ac6cf (before: dd43052d5a4bfa0e3f787450911c5e57), `main.pdf` 8 pages.

Version 1.1, 30 December 2026, 01:49 PT. Title: "Heat smoothing on the Hamming cube for exponents between two and four". 8 pages, 11 references, `amsart`. The paper itself has no date line.
Problem N213 (heat smoothing conjecture of Mendel and Naor, exponents p > 2), partial. **The conjecture stays open for every p > 2.** For 2 ≤ p ≤ 4 the paper proves the rate c·d/log(ed) with an absolute constant (before: c_p·d/(log d)², Cortooms), also with values in a Hilbert space and in Gauss space.

| File | md5 |
|---|---|
| `main.tex` | dd43052d5a4bfa0e3f787450911c5e57 |
| `main.pdf` | 3a9be5dfd8cde3696bf87be5820d2a5f |
| `AUDIT_paper_1.md` (`n213_AUDIT_paper_log_1.md`) | 8a74de470eef0838e295b814af5a9dc9 |
| `AUDIT_paper_2.md` (`n213_AUDIT_paper_log_2.md`) | 64a2191bf46f3e543c654a870ff358d5 |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull or underfull boxes. No program is needed for the proofs. Numerical tests without proof value: `code/` (author; run again by the merger with the same output, up to rounding errors of the difference quotients), `code_audit1/` (audit 1).

## The audits

Both auditors derived every step again and found all statements true as printed, with the printed constants. This includes the two parts that nobody had checked before: Theorem 1.2 in Gauss space, and the last sentence of Theorem 1.3. All fixes concern credit and wording. Merger: paper auditor 1. The merger read every changed place again in the compiled PDF; nobody else has read the merged text.

| Fix | Report | Place in `main.tex` | Change in `REVISIONS.md` |
|---|---|---|---|
| Lemma 6.1 and two estimates in Section 6 are in the preprint of Cortooms | audit 2, 1 (the most important one; audit 1 had missed it) | Section 6 after Lemma 6.1; end of Section 1.3 | 11, 8 |
| origin of the name "heat smoothing" | audit 1, 1; audit 2, 2 | Section 1.1 | 1 |
| results of Eskenazis and Ivanisvili in Gauss space | audit 1, 2; audit 2, 3 | Section 1.2, reference [EI23] | 5, 13 |
| bound for small times in the formal project of Cortooms | audit 1, 3 | Sections 1.1, 1.2 | 3, 4 |
| relation to the theorem of Poon | audit 1, 4; audit 2, 5 | Section 1.3 | 6 |
| condition L ≥ log(e/T₁) | audit 2, 6 | Section 1.3 | 7 |
| where p ≤ 4 is used | audit 2, 4 | Section 3 | 9 |
| meaning of d; reference to the definition of f_M | audit 1, 6 and 5 | Lemma 3.1; Section 7.2 | 10, 12 |
| the two forms of the question are equivalent for fixed p | optional in both reports | Section 1.1, new reference [HSR] | 1, 15 |
| numbers of the theorems in [HMO17] | audit 1, optional 5 | Section 1.1, reference [HMO17] | 2, 14 |
| comment lines "PLACE" deleted | audit 1, 7; audit 2, optional 5 | – | 16 |

Every necessary change of both reports is applied. **Not applied (optional items only):**
- Audit 2, optional 1: 9/8 in place of 2 in Lemma 6.1, and then 1/42 in place of 1/75 in Theorem 1.1(c). The proof in the report is complete (the merger checked it), but it changes the constants of the main theorem after both audits, and the rate stays the same.
- Audit 2, optional 2 (another proof for values in a Hilbert space) and 4 (P. Cattiaux, d = 1, p = 4 in Gauss space).
- Audit 1, optional 2 (what Lemma 3.1 says on log E(P_tu)^q), 3 (the rate of Cortooms in Gauss space) and 4 (date line).

**Places for a stronger theorem** (rate c_p d for 2 < p < 4, work in progress): after Theorem 1.1, end of Section 1.4, after Remark 8.2; also the abstract. The title fits both versions.

# Record of version 1 (30 December 2026, 01:12 PT; draft, `main.tex` md5 26d4e72d5eb3bd6fe191150226564202)

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/heat-smoothing-7/constructor_A.md` (audited text with dated notes) | b2bf1cf2ccb2adfe1698e4ca880d9e5f |
| H | `targets/heat-smoothing-7/audit_hostile_A.md` | 2c1fa7975548facf0862819b34194e55 |
| B | `targets/heat-smoothing-7/blind_reconstruction_A.md` | d8f5f39ec719f3aa4ad3b0d023d67b7c |

## Map: statements, sources, checks

| Paper | Source of the proof | Checked before |
|---|---|---|
| Theorem 1.1 (a), (b) | B, Section 3 (integration along T′ = L(T), T = s/2; time s = log(ed)/d) | C proves the same with other constants; both checked |
| Theorem 1.1 (c) | B, Section 4 (comparison of two Dirichlet forms at the time log(ed)/d, no case distinction) | both (H, issue 1: absolute constant; other proof) |
| Theorem 1.2 | B, Section 2 (one Cauchy–Schwarz step for F″F−(F′)²; no variances) | both; the sharper factor with T(t) is in B, remark 2 |
| Lemma 3.1 (four points) | B, Lemma 1 (= C, Lemma 3, in another form) | both |
| Lemma 3.2 (noise) | B, Lemma 2 (Taylor expansion); C and H prove it with projections | both |
| Lemma 6.1 (two points) | B, Lemma 4 | both (H checked other constants) |
| Theorem 1.3 (i), Hilbert space | B, Section 5; C, 4.8 with fix [N2] | both |
| Theorem 1.3 (ii), Gauss space, Theorem 1.1 | C, 4.8 (elementary symmetric polynomials, central limit theorem), written out here | H; not in B |
| Theorem 1.3 (ii), Gauss space, Theorem 1.2 | written for this paper (convexity in a new variable passes to the limit; H, issue 3 asked for a proof) | **new, not checked before** |
| Theorem 1.3, last sentence (all f in L^p of Gauss space) | written for this paper (density) | **new, not checked before** |

## New in this paper (not in the target)

1. The proof of Theorem 1.2 in Gauss space (Section 7.2) and the density argument for all of L^p(γ_m; H).
2. The explanation of the method in Section 1.3: log‖P_t f‖_p^p cannot be convex in t for p > 2, because of Theorem 5 of Cortooms.
3. Remark 8.2 (Theorem 1.2 is sharp up to its factor, by Walsh functions).

## Literature opened for this draft

Mendel–Naor (arXiv:1207.4705; Lemma 5.4, Remark 5.5), Cortooms (version 2, 17 December 2026), Heilman–Ivanisvili (arXiv:2612.36345), Poon (bibliographic data and abstract). Not opened: Meyer 1984 (cited through Mendel–Naor), Eskenazis–Ivanisvili and Ivanisvili–Nazarov (data from the sheet N213). Search on 30 December 2026: no better rate for p > 2 found.
