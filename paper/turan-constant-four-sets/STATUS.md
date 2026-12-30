Curated by Paata Ivanisvili

# STATUS: "Turán's lemma for measurable sets: dense sets and widely spread frequencies"

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 09:07 PT: dated note.** Section 1.1 says now that one can take 9 for all sets, and 4 if |E| ≤ δ₀|I|. Source: sheet N129, items (a), (b); records of the checks: `targets/turan-constant-four-T`, `-C3` (hostile audit and blind reconstruction each; for the number 9 the blind reconstruction has 20). No theorem and no proof was changed; version number and status stay. `main.tex` md5 2105cf42e89f69a49562bf99717fea38 (before: 4e1802e44a023da021f0f48ca7b24c91), `main.pdf` 11 pages.

**Version 1.1**, 30 December 2026, 06:38 PT (version 1.0: 05:11 PT). Problem N129; it stays open, and the paper says so.

| | |
|---|---|
| Pages | 11, `amsart`, 11 references |
| `main.tex` | md5 4e1802e44a023da021f0f48ca7b24c91 (version 1.0, read by both auditors: 8afa7ca60105ac24918c3c3defb7999d) |
| `main.pdf` | changes with every build |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 3 minor, 1 cosmetic, 1 on the status) | md5 7ffc059c0438505caa832ff1c830f2bb |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 1 minor, 3 cosmetic) | md5 fe00eb3ceb8d029fffe14a67b79b0a5f |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs; no warnings, no undefined references, no overfull boxes |
| Companion | `paper/turan-constant-four-lists` (lines M and P) |

Programs of the audits: `code_audit1/`, `code_audit2/` (in the reports: `n129_paper_sets_audit1_code/`, `n129_AUDIT_sets_2_code/`; the patched text `main_patched.tex` of report 2 is not copied). They are evidence only.

## Fixes

"1.2" means issue 2 of audit 1, "2.a" the optional improvement a of audit 2. Old and new texts: `REVISIONS.md`. The numbers of all statements and formulas are unchanged.

| Issue | Where | What |
|---|---|---|
| 1.1 = 2.2, 2.4 | abstract, (1); sheet, item on dense sets (corrected there in commit 45dc4edc0) | for every constant larger than 2/θ the number r depends also on this constant; text of audit 2 |
| 1.2 = 2.1 | Remark 5.1 | the costs β(δ) can occur in all steps at the same time; what is open is the best base for the supremum. Example of audit 1 (exact equality on a periodic set) |
| 1.3 | Section 1.3 (a) | the sets of Theorem 1.4 are excepted from "open" |
| 1.4 = 2.c | `code/constants.py` | lines of an older text removed, three numbers added |
| 2.3 | proof of Proposition 5.2 | numbers B_i > 0 |
| 1.5 | sheet and records | see `CHANGES.md` of the merge |
| **2.a**, 1.O1 | **Theorem 1.3**, its proof | the right side is the geometric mean of abs(p) over E; the sup form follows. The proof gave this already; new is only the limit for lists with multiplicities (log abs(p_ν) → log abs(p) in L¹) |
| 1.O1, 2.e | Remark 5.1 | the base e^(β(δ)+η) in Theorem 1.3; proof in report 1, O1 |
| 1.O3 | after Theorem 1.3 | the hypothesis implies n ≥ 1/θ |
| 2.d | after the proof of Theorem 1.5 | true also for Im λ_j ≤ 0 |
| companion | reference [Rep] | the file that was called "the complete proof" has a gap in Lemma 7(a); the repair and a second complete proof are named now. Found by both auditors of `turan-constant-four-lists`; the two audits of this paper had missed it. Same text in both papers. The reference [L4] names version 1.1 of that paper now |

**Not applied (optional).** 1.O2, explicit θ = 1/7 for A = 4 (only in report 1). 1.O4, "only real frequencies" (the second sentence of the paper says it). 2.b, the constant 3.49 in Theorem 1.4 (the exact maximum 3.482 is only numerical).

**Worded at the merge, not read by the other auditor:** changes 4 and 5, the combination of both texts in change 6, the two sentences after Theorem 1.3 in change 2. After the merge every changed place was read again in the PDF (pages 1 to 3 and 8 to 11).

## Content and origin of the proofs

Both auditors derived every proof again, in particular the two parts that had only one reader before (Lemma 2.3 (b), Theorem 1.3). All statements VALID.

| Statement | In the targets | Checks |
|---|---|---|
| Theorem 1.1, base e^b with b > β(δ) | Theorem H has b > max(C_0, (log 2)/δ), C_0 = 1.278… | Theorem H: hostile VALID, blind PROVED. Stronger form: (1) C_0 is removed by a mean over the scales (Section 8 of the hostile report); (2) (log 2)/δ is replaced by β(δ) ≤ log(2/δ), Lemma 2.3(b), found by the integrator. Both: paper audits VALID |
| Corollary 1.2 | contains Corollary H2 (relative density 0.55) | consequence of Theorem 1.1 |
| Theorem 1.3 | item 6 in Section 6 of the hostile report on P (for a fixed ratio); with Lemma 2.3(b) for all measurable sets with absolute θ and K | one proof (idea in the hostile report on P, general form by the integrator); both paper audits VALID. The form with the geometric mean: report 2, confirmed by the merger. Independent check of a weaker form (a constant smaller than 4): Corollary E1 of the second text of constructor C, see below |
| Theorem 1.4 | Theorem L2, factor n^4 | blind C2, Section 10 (factor n²); paper audits VALID |
| Theorem 1.5 | Theorem L, constant 2 | blind C2, Section 9 (constant √2); paper audits VALID |
| Proposition 5.2, Corollary 5.3 | Proposition 8.1, Corollary 8.2 | both checks of the target; paper audits VALID |
| Lemmas 2.1, 2.2, 2.5, Section 3 | Lemmas 2.1, 2.2, 3.1–3.3 | blind C2, Sections 2 and 3; paper audits VALID |

**Sources:** `targets/turan-constant-four-C2/`: `constructor_C2.md` 9abe8be75f7151be84743677c29c901d, `audit_hostile_C2.md` c4932ad3977a86e8f782d5875292b8cd, `blind_reconstruction_C2.md` 988a27bff52607e1f166b27b8c942cef; `targets/turan-constant-four-P/audit_hostile_P.md` (Section 6, item 6).

**Second text of constructor C** (`targets/turan-constant-four-C2/constructor_C2b.md`, md5 190745438e52d6ad7b6adfbbe12f53a5; its checks were not finished when version 1.0 was written; not used in this paper): the statement of Theorem 1.1 for b > (log 2)/δ (hostile audit VALID), and Corollary E1 (hostile audit VALID after one repair, blind reconstruction PROVED).

**If a better constant is published.** A third text of constructor C claims the constant 9 for all lists. Its hostile audit was still in work at the time of this merge. If it is confirmed and published, the sentence "the best known constant in (1.1) is 21" in Section 1.1 needs a dated note.

**References.** Opened by the auditors: [Fr], [Ko], [TY], [L1], [L3], [L4], [S], [Rep]. Not opened: [Na], [Re], [Tu]. The merger was paper auditor 1.

`code/constants.py` checks the decimal constants. `targets/turan-constant-four-C2/code_integration/check_step.py` tests Lemma 2.3(b); the programs of both audits test it, too. This is evidence only.
