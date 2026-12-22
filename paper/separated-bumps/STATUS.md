Curated by Paata Ivanisvili

# STATUS — paper/separated-bumps

**Status: draft 2, ready for the paper audits** (22 December 2026, 03:40 PT). Both checks of the extension (part A2 of the target) are positive: hostile audit VALID WITH FIXES, all fixes are in this draft; blind reconstruction VALID, no correction. The text is that of 03:07 PT; only this file changed since.

- Title: "The separated bump theorem: a short proof and extensions". 15 pages, `amsart`.
- Target: `targets/separated-bumps` (problems N020, N021; sources: Nazarov–Reznikov–Volberg, arXiv:1306.2653; Cruz-Uribe–Reznikov–Volberg, Adv. Math. 255 (2014), Conjectures 1 and 2).
- `main.tex` md5 5aabd6bdb5c04a1f14b0740294e820e6; `main.pdf` md5 e63628d0325048bedbbf3decc0e19364. (Draft 1: `main.tex` b8968efc1a730bcd394b9ee5cbadf7c6.)
- Reports used: `constructor_A.md` c1b95b68a908ce6ef1d558b813627d87, `audit_hostile_A.md` becdc742b25967b380d0f49ee967856a, `blind_reconstruction_A.md` cb220607b2a994f38af3f341a006fb3d, `constructor_A2.md` f63c2e2b4cca5dc234685fc7a2d9bd06 (audited version 3ee03e490d83e73cba629ecc74571124), `audit_hostile_A2.md` eb867d221bfc1d348ba49fdeabc42bbf, `blind_reconstruction_A2.md` 05b8a177eacf126d21d3723af6f7ac2f.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes.

## Priority: read this first
The strong type theorem for all Young functions and all 1 < p < ∞ is **not** new. It is due to M. Pavlov (Zenodo, version 1.0, public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), and so is the idea to use the entropy of ⌊log₂u⌋. The weak type theorem for Young functions follows from his Theorem 1.2 as well. The proof in Section 3 was written before that preprint was known here. The abstract and Sections 1.1, 1.2, 1.4, 1.5 and 3.4 give him the credit. His proof was read line by line by two readers, no gap (`catalog/recheck/deep_check_N020_N021_A.md`, `deep_check_N020_N021_B.md`). An auditor should judge whether what remains is enough for a paper.

## What has been checked, and how often
| Statement | Checks |
|---|---|
| Theorem 1.1(a), (b) if Φ_1, Φ_2 are Young functions (constants not explicit); Corollary 1.3 | two independent proofs and a third reading (sheet N020); (a) also in Pavlov's preprint |
| Section 2 (testing theorems, reduction) | both first reports; the two theorems are published |
| Section 6 (Proposition 6.1) | proof of the sheet N020, in the notation of Section 3 |
| Proposition 3.1 with Lemma 3.4 | writer and hostile audit A2 (line by line, VALID). The blind reconstruction proves the consequences below in a different way and does not contain this proposition |
| Theorem 1.1 for general growth functions; the factor 1 + I_i; Corollary 1.2 for all Young functions | two independent proofs (hostile audit A2 of the printed one; blind reconstruction A2) and a third reading |
| Theorem 1.4 (optimality) | writer and hostile audit A2 (VALID WITH FIXES: normalization and wording, both done). **Not in the blind reconstruction**; the example is a truncated version of one of Treil and Volberg |
| Theorems 1.5 and 1.6, strong and weak type | two independent proofs and a third reading, as for Theorem 1.1. The blind reconstruction has Theorem 1.5 with the L log L form of ρ_Q (last sentence of Section 4.3); the form with the maximal function follows from it by Remark R3 of the audit |
| Section 5, last paragraph (normalization) | the audit's fix M3, rewritten by the writer for growth functions; checked twice by the writer, **not read by a second person in this form** |
| Section 7.1, loglog functions with σ ≤ 1 | **one reader** |
| Section 7.3 (Rahm's conjecture is false for fractional sparse operators of positive order) | found by the hostile audit (its Remark R2) and checked by the writer; the text has a simpler version with constant branching up to rounding: checked twice and tested numerically (n = 1) by the writer, **not read by a second person** |

## What a referee should check first
1. Lemma 3.4: (3.12), the partition of the cubes of 𝒫, the telescoping sum, and that Q is one of the parts of π(Q).
2. Properties (A)–(C) in Section 4.1, with the constants 2^{−7}, −r−5 and the normalization κ_Q = 2λ_Q/u_Q.
3. Lemma 3.2 for all 1 < p < ∞; the choice of the classes in 3.4 (r_*(F,j) and not r(F)).
4. (4.4) in the proof of Theorem 1.5; the example and the normalization in Section 5; Section 7.3.
5. The statements on what is new (Section 1.4), and the sentences on Cen, Rahm, Treil–Volberg (Remark 9.1) and He. Search also Zenodo, DataCite and the author's sites.

## Changes from draft 1
- Conventions: cubes with u(Q)v(Q) = 0 are omitted in the suprema of Theorems 1.5 and 1.6 (M1). M2 was already right in draft 1. Normalization at the end of Section 5 (M3). "for n = 1 and T = H" after Theorem 1.4 (M4). The false sentence M5 of the report was not in the paper.
- Credit: weak type for Young functions (C1); general Φ (C2); X. Cen, arXiv:2611.22097, Lemma 2.3 (C3); Rahm's conjecture only for order zero (C4); the example of Section 5 is a truncated version of the one of Treil and Volberg (C5). The paragraph "What is new" is rewritten, the abstract is adapted.
- New: Section 7.3; references [2] (Cen) and [6] (He); one sentence at the end of Section 4.3 (Theorem 1.5 also holds with the L log L form of ρ_Q; compare Remark R3 of the audit).

## Deviations from the reports, fallback
Main proof: `constructor_A2.md`, not the two verified proofs. Those are represented by Section 6 (the shorter one). If a paper audit finds a gap in Section 3.5, Section 3 can be replaced by Sections 2 and 3 of `blind_reconstruction_A2.md`: another proof of the same consequences, of about the same length together with the verification of its hypothesis (H). It was not used, because the hostile audit read the printed proof, and because Section 6 uses the notation of Section 3. The packing inequality (3.7) is proved by counting heights (Lemma 3.3), not with the maximal operator of the sheet. Proposition A and example 5.4 of the first hostile audit, and the auditor's short proof of the testing inequality for Theorem 1.6, are not in the paper.
