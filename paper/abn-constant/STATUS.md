Curated by Paata Ivanisvili

# STATUS — paper/abn-constant

Status: DRAFT, paper audit pending (only for the new parts of version 2.0; version 1.2 below is final and its statements and proofs are unchanged)

## Version 2.0 (15:42 PT, 29 December 2026): the exponent 8 log 2 for two arbitrary sets

10 pages, 19 references. `main.tex` md5 `7e66beeb0cea82d342af5e05151f3e7d`, `main.pdf` md5 `ddcefa4596bf7c5acd79cd67b1a719da` (changes with every build). Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, warnings, undefined references, overfull or underfull boxes.

**New (problem N131, with consequences for N130 and N134).** Section 6, "Two general sets: the exponent is at most 8 log 2": Theorem 6.1 (Akhtari–Vaaler, quoted), Corollary 6.2 (Σ|c_n| ≤ 2^(N/m) exp(m⁻¹∫_F log|f|)), Theorem 6.3 (C(E,Σ) ≤ A_δ e^((8 log 2+δ)|E||Σ|) for all sets of finite measure, so π ≤ κ* ≤ 8 log 2 = 5.545…), Remark 6.4, Corollary 6.5 (distribution of |f| and |f̂|: 8 log 2+δ and 4 log 2 in place of 66 and 33). Changed sentences: abstract (last two sentences), introduction (last paragraph), Section 5 (two sentences). All old numbers are unchanged. List: `REVISIONS.md`.

**Sources** (folder `targets/sidon-spectra-uniform/`): `constructor_A.md`, Part B (md5 e1336b58edd164d869075b03a0eebc67); `audit_hostile_A.md`, Section 2, VALID, fixes F8 and F9 (md5 aca7446817cdd8bf77cf53fc860e2c26); `blind_reconstruction_A.md`, Sections 10 and 11, PROVED (md5 85ef825c4a021e74dbc8d68dc0d53193). The proof of Theorem 6.3 is that of the blind reconstruction (explicit constants, all steps written out); Remark 6.4 follows the hostile audit.

**Opened by the writer for this version:** Akhtari–Vaaler (arXiv:1810.12413, Theorem 1.1, Corollary 1.1, proof); Nazarov 1993 (English text of the author: Theorems 1.4, 2.2, Corollary 2.3, the definition before it, the remark on w); Nazarov 2000 (author's text of 1995, complete); bibliographic data of Dobrowolski–Smyth and Nazarov 2000 from zbMATH.

**Points for a paper auditor.** (1) Step (ii) of the proof of Theorem 6.3: the count of the integers n with n/v ∈ Σ, the low frequencies |n/v| ≤ κ⁻². (2) Step (iv), the two probabilities. (3) Corollary 6.5(a): the proof uses sets E and Σ of measure exactly a and b. The texts of the target take E = {|f| > Φ(a)}; this set can have measure less than a, and then the integral of |f|² outside E is not bounded by ∫_a^∞Φ². The proof in the paper avoids this. It was written by the writer. (4) Remark 6.4(b): the claim that the induction of Nazarov 2000 works with A = 9 log 2 if it starts from Corollary 6.2. (5) Corollary 6.5(b): the constant 4 log 2.

---

Record of the earlier versions:

## Version 1.2 (20:49 PT, 22 December 2026): the case of two distant intervals; the paper stays FINAL

The paper says that the conjecture is not known when both sets are unions of two intervals. A parenthesis now says that for a given loss δ in the exponent the bound holds if one of the sets is a union of two intervals whose distance is large compared with their lengths (sheet N131).
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
7 pages. `main.tex` md5 `56f6967314415e0801a51b4b38c6c185`, `main.pdf` md5 `82d4e2368dc09b1df7b0a095be823ac5`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `3d1a3ef06ba27a691d44846d00846462`, `main.pdf` md5 `a7640c79e4fcde6bf1a4dfe2744b6364`; its record follows.

## Version 1.1 (01:02 PT, 22 December 2026): acknowledgment and version line only; the paper stays FINAL

Only the acknowledgment and the version line changed.
No theorem, proof, number or other sentence changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
7 pages. `main.tex` md5 `3d1a3ef06ba27a691d44846d00846462`, `main.pdf` md5 `a7640c79e4fcde6bf1a4dfe2744b6364`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `8775ce47e49496845bc0db8e849fbe0b`, `main.pdf` md5 `42ebdd6b6d1e27dc4a1c535f780242c6`; its record follows. The paper stays FINAL.

# Status — paper/abn-constant

- Results: AB3′ (sharp exponent π when one set is an interval; verified) and the credited remark AB1 (π/2 conjecture fails for intervals;
  essentially Reznikov 2010) — targets/abn-constant/AUDIT.md.
- Paper: main.tex / main.pdf (7 pp.), "On the exponent in the Amrein–Berthier–Nazarov uncertainty inequality", author line "Curated by Paata Ivanisvili".
- Paper audit 1: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:27 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:30 PT).
- Revisions: REVISIONS.md (incl. one cosmetic abstract edit after both PASS verdicts).
- Status: **FINAL** (passed two independent paper audits).
