Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Abstract, and end of the introduction: dated note that Problems 5 and 8 (S. Shao, arXiv:2612.41854 and arXiv:2612.41857) are answered positively in every dimension n ≥ 3 by unrefereed preprints (sheets N112, N113). Two references added; no theorem and no proof changed. `main.tex` md5 a8d019af8ed2e190a90d833f2466efa4 (before: eeae99a889181f53bdfd5f622fb0e8d8), `main.pdf` 15 pages.

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public; a later preprint.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3], [Vaz4] of the bibliography. Section "What stays open", last sentence: the preprint of O. Abas of 27 December 2026 (unrefereed, not checked by us), Theorem 5, says that for the symmetry O(p)×O(q) the solutions of (PΠ) are the ellipsoids and the products of two balls; new reference [Aba26a]. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `eeae99a889181f53bdfd5f622fb0e8d8`, `main.pdf` md5 `6e076903386923dc8e5edf1ac001e345`, 15 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `90244966ecfd831ab4a35eb4eb1590f7`, `main.pdf` md5 `ac86f60cb0e4473e03b03f4c5a738eb0`. Other md5 sums in this file are older.

**22 December 2026, 17:16 PT: dimension 13.** Preamble (macros `\settledfive`, `\openfive`; they are used in the abstract and in Section "What stays open"); Section "What stays open"; new reference [N112]. Problem 5 is settled for 5 ≤ n ≤ 13 and for n ≥ n₀, open for n = 3, 4 and 14 ≤ n < n₀; for n = 13 the paper refers to the sheet N112 (`targets/busemann-petty-5-linear/AUDIT.md`, part A6). No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 90244966ecfd831ab4a35eb4eb1590f7, `main.pdf` md5 ac86f60cb0e4473e03b03f4c5a738eb0, 15 pages (other md5 sums in this file are older).

**22 December 2026, 16:50 PT: credits to earlier texts, and the present dimensions.** End of the abstract; Section 1.4 (new paragraph on Theorems 1 and 2, sentence on what is new); Section "What stays open". The statements of Theorems 1 and 2 (Problems 8 and 5) had been given before, in a more general form, in unrefereed texts of A. Vázquez (14 December 2026; not checked by this project), so they are not called new any more; the case of bodies of revolution in even dimensions in Theorem 2 is older (`paper/busemann-petty-5`, 10 December), and Theorem 3 stays new for strictly convex bodies and for n ≥ 4. Problem 5 is settled for 5 ≤ n ≤ 12 and open for n = 3, 4 and 13 ≤ n < n₀; Problem 8 is settled for 3 ≤ n ≤ 6 and open for 7 ≤ n < n₀ (macros in the preamble). New references [Iv5], [Iv6], [Vaz1]–[Vaz4]; [N113] is no longer cited. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 fb7e655d63111550cc78171dd9def4e9, `main.pdf` md5 ed8b7ff4dcfb88c460bb201285df7a62, 15 pages (other md5 sums in this file belong to earlier versions).

**22 December 2026, 15:15 PT: outdated status sentences corrected.** End of the abstract; Section "What stays open" (Problem 5 settled for n ≥ n₀; Problem 8 for n = 3, 4, 5 and n ≥ n₀); references [Iv3], [Iv4], [N113]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 a7c05685c7a79d23f3b1d61b5303eeef, `main.pdf` md5 1d2a55ee70592c6f5fcba2402e23657f, 14 pages (other md5 sums in this file are older).

# STATUS — paper/busemann-petty-revolution

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)**, 21 December 2026, 17:24 PT. The results have passed the hostile audit and the blind
reconstruction (coordinator's verdict of 16:12 PT; addendum of the audit on the fifth problem without smoothness, 16:20 PT) and are recorded on the problem sheets:
N108 item (ix), N112 item (viii), N113 items (i) and (ii).

- Title: "The fifth and eighth Busemann–Petty problems and fixed points of the projection body operator for bodies of revolution". 14 pages, `amsart`, 26 references.
- Target: `targets/busemann-petty-8-revolution` (problems N113, N112, N108).
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` | 606da20d2cf222de473c9ebcf82819ae |
| `main.pdf` (14 pages) | cd5f7c296712f8240dd5a4d8c92b0c83 |
| `main.tex` of draft 1, the audited version | e8bacca3f96f329899794f1d5bd47236 |

- Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs in this folder; no errors, warnings, undefined references, overfull or
  underfull boxes. (Draft 1 gave six pdfTeX warnings about duplicate link targets; the option `hypertexnames=false` removes them.) Auxiliary files removed. No computation is used in
  the paper, so there is no `code/`. The md5 of the PDF changes with every build (time stamp).

## Paper audits

Both audits read `main.tex` of draft 1.

| Audit | Report (md5) | Patch (md5) | Verdict | Issues |
|---|---|---|---|---|
| 1 | `AUDIT_paper_1.md` (78359ecf0ad1426f9d117aedd23b15aa) | `code_audit1/fixes.diff` (0abac2e211f9383cd9eaa2a1c624485f) | ACCEPT WITH FIXES | FATAL 0, MAJOR 0, MINOR 9 |
| 2 | `AUDIT_paper_2.md` (1889522ac0da670028dfb13200603dcb) | `code_audit2/fixes.diff` (dad1567f6274463ef49483b5f5f2e516) | ACCEPT WITH FIXES | FATAL 0, MAJOR 0, MINOR 14 |

**Applied:** F1–F9 of audit 1 and F1–F14 of audit 2: credits (planar case, double cones, Minkowski valuations, inequalities for Π², status of Petty's conjectured inequality), scope of
[Iv2, Theorem F], the false sentence on curvature functions in Section 1.4, definition of a body of revolution, one half sentence each in the proofs of Lemmas 5.2(c) and 5.5,
δ ∈ (0,1) in Lemmas 4.2 and 4.3, Remark 3.2, wording, bibliography, link targets. No theorem, proposition or lemma was changed otherwise.

**Same point, two wordings:**
- Planar case of (P8): audit 2 (Petty stated it; Balestro, Martini and Shonoda give the proof). Section 1.2 only refers to Section 1.4.
- Double cones: audit 1, next to (P5), because it names the isoperimetrix, the language of the source; the sentence of audit 2 at the start of the next paragraph was left out.
- Petty's conjectured inequality: audit 2 (three preprints of 2026, the one for n ≥ 4 named by its title), with the last sentence of audit 1.
- DOI of [CFLXX26]: 10.5281/zenodo.21828435 (audit 1), as in the companion [Iv2]; the DOI of audit 2, …434, is the one for all versions of the same record.
- [Iv2, Theorem F], the sentence on curvature functions and Remark 3.2: the two texts were combined; the content is the same.

**Beyond the audits:** "with balls in place of ellipsoids" for [OMS21] (their Theorem 1; Π itself is not covered there), and two unused theorem environments were deleted (remark in
Section 7 of audit 1). **Not applied:** the optional points O1, O2 of audit 2.

**Checked for this version:** [BMS19], [MM12], [OMS21], [Sar15] in Crossref and, where an arXiv number is given, arXiv; [CFLXX26] in DataCite; the address of [Che26]; in the sources: Theorem 6.2 of
[BMS19] with the remark on Petty, Theorem 1 of [OMS21], abstract and Lemma 5.6 of [Sar15], Theorem F of [Iv2], and "Theorem 4.1.5" of [Gar06] as cited by Ivaki.

## Source versions

C = `constructor_A.md` (md5 8e4e617cfaf0bf1b299a56ed875a35aa); H = `audit_hostile_A.md` with its addendum (md5 05c24e80e6c7c0c1085d33e413abe46a);
B = `blind_reconstruction_A.md` (md5 edc89ce1812eef653e8ccadf9e734339).

## Statements and where they come from

| Paper | Statement | Source |
|---|---|---|
| Theorem 1 | Problem 8, all O(p)×O(q)-invariant bodies, p, q ≥ 1, n = p+q ≥ 3 (contains bodies of revolution) | C Theorems 1, 4(a); B Theorem A |
| Theorem 2 | Problem 5, the same class, no smoothness | C Theorem 2; B Theorem B; checked in the addendum of H |
| Theorem 3 | for every n ≥ 3 the bodies of revolution with Π²K = cK, and those with ΠK = TK, are the centred ellipsoids of revolution and circular cylinders | C Theorem 5; B Theorem C; H Addition A1 |
| Proposition 4 | \|IK\|\|(IK)°\| ≤ \|K\|\|K°\| for solutions of Problem 8, equality only for ellipsoids; stated as known in substance | C Theorem 3; credit as in H, F2 |

## Deviations from the report (C) and from B

1. **Theorem 1 (Section 3).** Comparison with a touching ball as in B, Section 2, but with the two integral formulas (3.1), (3.2) in place of the derivatives (2.3) of B.
   The step κ'(φ₀) = 0 of B is not needed. No Monge–Ampère regularity and no maximum principle, unlike C.
2. **Theorem 2 (Section 4).** Lemma 4.1 (sup κ < ∞) follows Steps 2 and 3 of B, but with difference inequalities; the differentiability of the section function
   (Step 1 of B) is not used. Lemmas 4.2 and 4.3 (if sup κ ≤ 1 and K is not a ball, then sup κ < 1) replace Steps 4, 5a, 5b of B. This form was new in
   draft 1; both paper audits re-derived it.
3. **Theorem 3 (Section 5).** The cylinders are treated as in H (A1) and B (4.2); the two relations for facets and edges are derived from formula (5.2) and not from
   the surface area measure. The proof for strictly convex bodies was new in draft 1; both paper audits re-derived it. Lemma 5.2 gives the support points of ΠN by integration
   over the two-dimensional sections parallel to a meridian plane. It gives the mean value identities (5.8), (5.9), a bound for sup κ without Gronwall's inequality (Lemma 5.4), and the
   end of the proof (Lemma 5.5) without variation formulas for volumes of projections and without the C¹ property of K. The proof in B, 4.3–4.6, is an independent
   check of the statement.
4. **Proposition 4.** Proof as in C and B, with the credits of F2 (Lutwak 1986, Ivaki 2020, Marini–De Philippis 2014, Petty 1985, Busemann 1949).
5. F1, F3 and F4 of the audit concern the numerics, the sheets and wording of the report that is not used here. The numerics are not mentioned in the paper.

Numerical tests by the writer (evidence, not in the paper): (2.7) against (4.2) by Monte Carlo for (p,q) = (2,1), (3,1), (2,2), (3,2), (2,3); (5.2) and (5.7) against
Cauchy's formula for n = 3, 4, 5 (5 to 6 digits); the mean value property for 26 random strictly convex bodies, n = 3, 4, 6: no violation (tolerance 0.002). The scripts were not kept in the folder.

## What a referee should check first

1. Lemma 5.2(a), (b): the relation between the outer normal of the section N_r and that of N, v = s/(ux), and formula (5.2).
2. Lemma 5.4, Step 2: the absorption of Θ(ε), and that C₁ does not depend on r₀.
3. Lemma 5.5 and the cases (i)–(iii) in the proof of Theorem 3, in particular u_* = ∞ and u_* = 0.
4. Lemma 4.1, Steps 2 and 3 (one-sided bound for ρ', then x ≤ C tan φ), and the use of p ≥ 2 in Step 1.
5. Lemma 4.3, case q = 1: the equation is used twice (first near the equator, then everywhere).
6. Lemma 3.1(c) and the cases φ₀ = 0, π/2 in the proof of Theorem 1.

## Open points

- Bibliography: checked on Crossref, arXiv, DataCite and zbMATH, except [Gar06] and [Sch14] (books). Not opened: Petty 1955, Busemann 1949, Lutwak 1986, Petty 1985, Weil 1971; the
  text says from which later source each statement is quoted, or the statement is standard. [Che26] is cited from the preprint's first pages.
- The preprint for n ≥ 4 on Petty's conjectured inequality (24 September 2026) has no bibliography entry; it is named by its title because of the house rule on names.
- The paper does not treat Π²K = cK for O(p)×O(q)-invariant bodies with p, q ≥ 2; it says so in Section 1.5.
- Not committed: no git command that writes was used.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 d3e9fa2bb82929d3edfaff63aa1ac200). Verdict: **CONFIRMED**. Corrections applied: none.
