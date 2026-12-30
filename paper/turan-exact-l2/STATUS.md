Curated by Paata Ivanisvili

# STATUS: paper/turan-exact-l2 (problem N129)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"The exact L² form of Turán's lemma and the constant 4". Version 1, final text of 29 December 2026, 18:57 PT. Problem N129. Target: `targets/turan-exact-l2`.

| | |
|---|---|
| Pages | 16 (audited draft: 16), `amsart` |
| `main.tex` | md5 `ee046e417398031838c8fe18606cd971` (audited draft: `905a66a8ae7c6b4348cc6f812db4b0cf`) |
| `main.pdf` | md5 `34a5a9a436c94c599b3f0156cb41d0e9` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `2f5c82bd0005a09e6c04c7523eea27b2`: ACCEPT WITH FIXES (0 fatal, 0 major; paper: 5 minor, 4 cosmetic; sheet blocks: 5 minor, 1 cosmetic); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `25b02295faa14411cfdfca06bed26270`: ACCEPT WITH FIXES (0 fatal, 0 major; paper: 2 minor, 4 cosmetic; sheet blocks: 4 minor, 3 cosmetic); its programs were not saved in the shared folder |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every step of all proofs again, independently of each other. No theorem, proof or constant was wrong. The fixes concern sentences about the literature, one false sentence on the known bounds for A_n in Section 7, one missing hypothesis in the last sentence of Remark 6.3, and wording. No number of a theorem, lemma, remark or equation changed (all 76 labels compared). Merged by paper auditor 1; every changed place was read again in the compiled PDF.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` (TeX Live 2023) in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 P5 = audit 2 issue 1 (minor) | Section 1.1, before and after (1.2) | (1.2) is credited to Theorem I of [N2] (text of audit 1); what the note [N1] contains, and that (1.2) was then open for complex frequencies (text of audit 2) |
| Audit 1 P1 (minor) | Section 7, "The constants A_n for fixed n" | "we know only the two bounds in (1.11)" was false: for n = 4, 5, 6 the factor of Makai and de Bruijn gives A_4 ≤ 36^{1/3} < 3.31, A_5 < 3.62, A_6 < 3.84; with proof |
| Audit 1 C3 | Section 1.6, "Two intervals" | reference to Section 7 for n = 4, 5, 6 |
| Audit 1 P2 (minor) | Section 1.6, "Evaluation at an endpoint" | Erdélyi's sentence: the published English version is the same as arXiv v1; only the Russian version has the word "conjecture" (audit 2 had compared the Russian text only; both statements are true) |
| Audit 1 C1, C4; audit 2 issue 6 (cosmetic) | the same paragraph; "Coinciding exponents" | numbers of the journal version (Theorem 2.12, Lemma 3.9); credit for the lower bound n (Erdélyi, Theorem 2.6); the reference "[5]" inside the quotation of Denisov |
| Audit 1 P4 (minor) | Section 1.6, "The questions of Halász" | "For the inequality between …" |
| Audit 2 issue 2 (minor) | Section 1.6, "The L² norm on both sides" | the exponent 2(n − 1) is credited to Balkema. The note in [Ti], p. 362, was read again in the digitized volume by the merger: correct |
| Audit 2 issue 3 (cosmetic) | after (1.5) | "κ_n(a,b) is also the constant" |
| Audit 2 issues 4, 5 (cosmetic) | Theorem 1.6(c) and its proof | "for all T > 0 and all E"; the case δ′ = 0 |
| Audit 1 C2 (cosmetic) | before (4.4) | credit for the addition of the two one-sided estimates |
| Audit 1 P3 (minor) | Remark 6.3, last sentence | the assumption of Proposition 2.4 is added |

**Optional items that were applied** (both readings support them): Remark 3.1, the formula for Sh holds for every h ∈ L²(0,∞), with proof, and q(b) = e(b)p(b) for every n (audit 1, Section 6, no. 1; audit 2, Sections 3.2 and 6, no. 4); Section 1.3, one sentence that A_n is not known for fixed n ≥ 4 (audit 1, no. 2); Section 1.7, the question on a fixed ratio after Question 8.1 of [P] is answered as well (audit 2, no. 3); Remark 3.2, wording (audit 2, no. 6).
**Optional items that were not applied:** audit 2, no. 1 (3/4 in place of 49/60 in (1.10): it would change constants of the theorem, and only one reader has the proof); audit 2, no. 2 (overlapping intervals in the estimate of Tijdeman's type; not needed); audit 2, no. 5 (how some papers quote Parsons; only one reader); audit 1, nos. 3 to 6 and the optional pointer in P4 (additional remarks and references, not needed for the paper).

The corrections of the text blocks for the sheet N129 are in `SHEET_FIXES.md` of the merge folder; the sheet itself is not part of this merge.

---

## Record of the draft (29 December 2026, 17:50 PT; `main.tex` md5 `905a66a8ae7c6b4348cc6f812db4b0cf`), shortened

### Sources (folder `targets/turan-exact-l2/`)

| File | md5 |
|---|---|
| `constructor_A.md` | b6cad8c8328bf46e2d131c0fa269ee8d |
| `audit_hostile_A.md` (VALID WITH FIXES, F1–F6) | ed299bb9063e047fc84121c88a0ea822 |
| `blind_reconstruction_A.md` (all claims VALID, level 1) | fde047e69292da268188e10db4b5911b |

The record of the checks, the fixes and the choice of the proofs is `targets/turan-exact-l2/AUDIT.md`. The text that the two checkers of the target had not read (list there, items 1–7) was read by both paper auditors.

### What the paper proves

- **Theorem 1.1.** For 0 ≤ a < b, Im λ_j ≤ 0 and p in the span H_Λ of the exponentials e^{iλ_j t} (with polynomial factors for multiple λ_j): |p(0)|² ≤ κ_n(a,b)∫_a^b|p|², κ_n(a,b) = (b−a)^{−1}Σ_{k<n}(2k+1)P_k((b+a)/(b−a))², the constant of the polynomials of degree n − 1. Equality only for λ_1 = … = λ_n real.
- **Theorem 1.2.** One polynomial q of degree ≤ n − 1 with q(0) = p(0) and ∫_a^b|q|² ≤ ∫_a^b|p|² for all a ∈ [0,b).
- **Theorem 1.3.** Turán's lemma for two intervals with the constant 4, all n, complex frequencies; 4·2^{−1/(n−1)} ≤ A_n < 4, sup A_n = 4. **Corollary 1.4.** Nikolskii type inequality; growth rate ρ(r) for a fixed ratio; Halász' constant 6 replaced by 2.
- **Theorem 1.5.** Exact ℓ² inequality for power sums, |z_j| ≥ 1, m ≥ −1, N ≥ n.
- **Theorem 1.6, Corollary 1.7.** Measurable sets: polynomials, n = 2, reduction, monotone weights; sup_I|p| ≤ (2|I|/|E| − 1)sup_E|p| for n = 2.

Not claimed: anything for general measurable sets and n ≥ 3; the value of A_n for a fixed n ≥ 4.

### Relation to `paper/turan-constant` (final, version 1.1)

Superseded: Theorem A, Corollary A1, Theorem A′ (small spread of the frequencies); Questions 8.1 and 8.2 are answered (yes), and so is the question on a fixed ratio after Question 8.1. Not superseded: Proposition 1.1 (two exponentials with a given gap), Theorem B (nearly coinciding frequencies), Proposition 6.1, Proposition H and the certified examples (the Chebyshev value is not the sup-norm constant for n ≥ 3), Appendix A (classical constants, A_3 = 2√2), Questions 8.3 and 8.4. That paper was not changed; a sentence with a pointer to the new paper is proposed in `targets/turan-exact-l2/INTEGRATION.md`, part (e).

### What is new, and what is known

New as far as we can tell: Theorem 1.1 for real frequencies and for complex exponents; Theorems 1.2, 1.3; Corollary 1.4; Theorem 1.5 for N > n; Theorem 1.6, Corollary 1.7. Known: Theorem 1.1 for real exponents (Erdélyi, Adv. Math. 208 (2007), Lemma 3.4, method of Smith and Pinkus; for all L^q norms); Theorem 1.5 for N = n (Makai, Dancs 1958; de Bruijn 1960); the exponent 2(n − 1) in the estimate with the L² norm on both sides (Balkema, in Tijdeman 1970). All this is said in Section 1.6. Both paper auditors searched again (29 December 2026) and found no earlier proof of the new statements.

### References

Opened by at least one of the integrator and the two paper auditors: all references except Turán 1953 (p. 40 quoted from Makai 1959), Letac 1977, Littlewood 1925, Smith 1978 (bibliographic record or abstract), Parsons 1987 and Gorbachev–Tikhonov 2026 (abstract), Totik–Varjú 2007 (integrator: pp. 593–594). Nazarov 1993: Theorem I, Theorem 1.5, Section 4.1 (Russian text). Erdélyi 2017: arXiv v1, author's version of November 2016, and both published texts (English and Russian).
