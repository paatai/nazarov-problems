Curated by Paata Ivanisvili

# INTEGRATION — target `mps-critical-length-2` (problem N138, disproof), 29 December 2026

**Corrected at the merge of the two paper audits (29 December 2026, 19:33 PT):** `our_status` in Section 2, the line in Section 3, the pointer texts in Section 4. The paper is final now (10 pages, Proposition 3.2 is new); what Sections 0, 5 and 6 say about the time before the paper audits is outdated. Both paper auditors confirmed the exponent 1/4.

## 0. Condition for use

**Sheet, paper, yaml block and all texts below may be used only after BOTH checks of `constructor_A.md` have passed** (hostile audit: VALID, all claims, 17:55 PT; blind reconstruction: VALID, all claims proved, level 1, 18:03 PT). They are written in the final form "disproved here". See `AUDIT.md`.

The paper and the sheet contain a shorter version of the proof than the audited text (list of the differences in `AUDIT.md`). Both checks have now passed, so the condition is fulfilled. The shorter version has been read by the integrator only. If one does not want to rely on it before the paper audit, only the exponent has to be weakened: replace 1/4 by 1/6 in the places listed in Section 5. Everything else on the sheet is covered by the audited text, by the remarks R1–R3 of the hostile audit or by the blind reconstruction.

## 1. Files (all in `EX/integration/n138/`, with the relative paths of the repository)

| File | New or changed |
|---|---|
| `paper/mps-critical-length-counterexample/main.tex`, `main.pdf`, `STATUS.md` | new |
| `problems/N138-littlewood-type-l-inequality-for-1-separated-rea/problem.tex`, `problem.pdf` | changed (11 pages, before: 18) |
| `targets/mps-critical-length-2/AUDIT.md`, `INTEGRATION.md` | new |
| `targets/mps-critical-length-2/short_proof_integrator.md`, `code_integrator/` (`block_check.py`, `construction_check.py`, `uniform_check.py`) | new |
| `targets/mps-critical-length-2/pointer_mps-critical-length.diff`, `pointer_mps-inequality.diff` | new; patches for the two older papers, see Section 4 |

From the shared folder the coordinator should add to `targets/mps-critical-length-2/`: `constructor_A.md`, `blind_statements_A.md`, `MAIN_READY.txt`, `n138_audit_hostile_A.md` (as `audit_hostile_A.md`) with its code folder, `n138_blind_reconstruction.md` (as `blind_reconstruction_A.md`) with its code folder. The folder `code_A/` that `constructor_A.md` cites was not in the shared folder.

**What was shortened on the sheet.** The complete proofs of Theorems A–D and F and the long outline for Theorem E were removed; they are in `paper/mps-critical-length` (Theorems 1.7, 1.1, 1.5, 1.11, 1.9). The proof of the criterion after Theorem C is in `targets/mps-critical-length/constructor_A4.md` (Theorem 13), the proofs of (G2)–(G4) are in `constructor_A2.md` there. Removed completely: item (G5) ("where this method stops"; it is Proposition 4 of `constructor_A.md` there), because it was only a comment on the open question. The entry [Avd] left the bibliography. All other statements and all letters A–F, (B1)–(B4), (G1)–(G4), (i)–(vi) are kept (without the explicit special case 0.87/(πG) of the elementary bound).

## 2. `problems.yaml`: complete new block of N138

(Replaces the present block. Same fields as before, checked with a yaml parser. The fields `recorded` and `recorded_commit` are to be filled in by the coordinator. There is no field `solution_refs`: in this file it is used only for solutions found in the literature, and no other entry with `result: disproved` has it. The literature field stays STILL OPEN, as fix F1 of the audit asks.)

```yaml
- id: N138
  slug: littlewood-type-l-inequality-for-1-separated-rea
  title: Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1
  area: Uncertainty principles, exponential sums and quasianalyticity
  catalog_ids:
  - P007-Q1
  source: Nazarov, Some remarks on the Smith-Pigno-McGehee proof of Littlewood's conjecture, St. Petersburg Mathematical Journal 7, no. 2, 106-120 (1996)
  source_short: Nazarov
  year: 1995
  literature_status: STILL OPEN
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — disproved: the answer is no, one cannot take Δ = 1. For every ε > 0 there are rational frequencies λ_1 < … < λ_N with 1 ≤ λ_{j+1} − λ_j < 2 and real coefficients a_j, not all 0, such that ∫_{−1/2}^{1/2} |Σ a_j e^{2πiλ_j t}| dt ≤ ε Σ |a_j|/j. So there is no absolute constant at Δ = 1, and the best constant c(Δ) in Nazarov''s inequality on intervals of length Δ > 1 tends to 0 as Δ decreases to 1. There is also one infinite 1-separated sequence of frequencies for which the inequality at Δ = 1 fails with every constant. With N frequencies the quotient of the two sides can be as small as C(log log N)^{−1/4}. The proof is elementary and complete on the sheet. Idea: runs of L consecutive frequencies that repeat with the period L + 1 − b with a small b > 0, so that the two large peaks of the sum lie just outside the interval; such blocks for L = 2^k are added with random signs. A second, independent proof uses the frequencies n − (β/π) log n, realized by 1-separated runs from which one integer each is omitted. The result answers the question completely, and also the first part of Question 2 in the survey of Jaming and Saba (2024). New as far as we can tell; the tools are standard. What stays true at Δ = 1 (older results of this project): the inequality holds (A) for arbitrary real frequencies, without separation, if the arguments of the coefficients lie in a fixed arc of length less than π; in particular ∫_{−1/2}^{1/2} |Σ_{j≤N} e^{2πiλ_j t}| dt ≥ c₀ log N (Littlewood''s case a_j = 1), and this order is exact; and for all complex coefficients, if the frequencies are 1-separated and (D) for some θ any K + 1 consecutive ones outside θ + ℤ span at least K + η (K and η fixed; at most K′ further runs in other cosets may be added), or (E) λ_j − λ_1 ≤ Qj and they form a chain of runs of consecutive frequencies in arbitrary cosets of ℤ whose starting ranks grow geometrically, or (F) λ_j − λ_1 ≤ Qj and their residues modulo 1 lie in one arc of a fixed length less than ½, for example in ℤ ∪ (θ + ℤ) with θ ≠ ½. Also: a lower L² bound on a shorter interval implies the L¹ inequality, so every length above the upper uniform density of the frequencies is allowed. By the counterexample the growth condition in (E) and the condition on the residues in (F) cannot be omitted, not even if all gaps lie in [1, 1 + δ] with a small δ > 0. Open: the order of the loss (the best constant for N frequencies lies between c/log N and C(log log N)^{−1/4}), and which sets of frequencies have the inequality at Δ = 1. Papers: `mps-critical-length-counterexample` (the counterexample; final, passed two independent paper audits), `mps-critical-length` ((A), (D), (E), (F), other lengths; final) and `mps-inequality` (earlier positive results with explicit constants; final). The last two were written before the counterexample and call the question open'
  openness_file: catalog/openness/E1_uncertainty.md
  status_refs:
  - label: F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, 106–120 (Russian original); the question is on p. 107
    url: https://www.mathnet.ru/eng/aa550
    locator: §1, p. 107
  - label: P. Jaming, K. Kellay, C. Saba, Math. Ann. 389 (2024); explicit constants for long intervals, T = 1 called open
    url: https://arxiv.org/abs/2303.10919
    locator: Theorem 1.1 and the introduction
  - label: P. Jaming, C. Saba, survey (2024); constants for 1 < T ≤ 2, the case T = 1 as an open question (the condition T > 1 is necessary, by the result of this project)
    url: https://arxiv.org/abs/2311.17714
    locator: §4.2; §5, Question 2
  - label: P. Jaming, K. Kellay, C. Saba, Y. Wang, J. Fourier Anal. Appl. 31 (2025); every T > 0 if the gaps tend to infinity; T = 1 called open
    url: https://arxiv.org/abs/2409.07093
    locator: Theorem 1.5 and the text after Theorem 1.4
  - label: M. Weber, Math. Inequal. Appl. 14 (2011); nonnegative coefficients, arbitrary real frequencies, even powers instead of the L¹ norm
    url: https://arxiv.org/abs/0907.4767
    locator: Theorem 1
  - label: A. Bonami, Sz. Gy. Révész, C. R. Math. Acad. Sci. Paris 346 (2008); for nonnegative coefficients the L¹ norm on a short interval is not a fixed part of the norm on a longer one
    url: https://arxiv.org/abs/0711.0676
    locator: Theorem 5
  - label: J.-P. Kahane, Ann. Inst. Fourier 7 (1957), 293–314; lower L² bounds for separated frequencies on intervals longer than the upper density
    url: https://doi.org/10.5802/aif.72
    locator: Théorème 4
  papers:
  - mps-critical-length-counterexample
  - mps-critical-length
  - mps-inequality
  target: mps-critical-length-2
  progress: full
  result: disproved
  short_title: 'The McGehee–Pigno–Smith inequality for 1-separated real frequencies fails on intervals of length exactly 1 (Nazarov''s question: Δ = 1 is not allowed); open: the order of the loss'
  keywords:
  - exponential sums
  - Littlewood conjecture
  - McGehee–Pigno–Smith inequality
  - L¹ norms
  - separated frequencies
  - critical length
  - counterexample
  - Dirichlet kernel
  - random signs
  - nonnegative coefficients
  - Hardy inequality
  - Ingham-type inequalities
  - Kadec 1/4-theorem
  - upper uniform density
  - Riesz sequences of exponentials
  recorded: '2026-12-29 18:03 PT'
  recorded_commit: 'TO BE FILLED IN'
```

If the title for general readers is wanted without a formula: "Nazarov's extension of the McGehee–Pigno–Smith inequality fails at the critical length".

## 3. `catalog/openness/E1_uncertainty.md`, block P007-Q1: dated line (at the end of the block)

- 2026-12-29, 18:03 PT (project result, `targets/mps-critical-length-2/AUDIT.md`): answered by this project: NO, Δ = 1 is not allowed. For every ε > 0 there are rational λ_1 < … < λ_N with 1 ≤ λ_{j+1} − λ_j < 2 and real a_j, not all 0, with ∫_{−1/2}^{1/2} |Σ a_j e^{2πiλ_j t}| dt ≤ ε Σ |a_j|/j; so c(Δ) → 0 as Δ ↓ 1, and one infinite sequence of frequencies has no constant at all. Hostile audit VALID, blind reconstruction (level 1, with a different example) VALID. Status word for the literature unchanged, STILL OPEN: no answer was found in the literature (searched again on 2026-12-29 by three readers). The earlier dated lines ("Still open: all 1-separated sets …") are outdated. Still open: the order of the loss, and which sets of frequencies have the inequality at Δ = 1.

Also in this file: the summary list at the top (line 14) counts P007-Q1 among the problems with the status STILL OPEN; this stays right for the literature. In `catalog/papers/P007.md` the last sentence of "Assessment" ("for all 1-separated frequencies and all complex coefficients the question is open") needs the addition: "Answered on 29 December 2026 by this project: no (sheet N138)."

## 4. Pointers for the two older papers (their texts call the question open)

**The first patches are applied (versions 2.1 and 5.1 of the two papers). The files `pointer_*.diff` contain now only the corrections of the paper audits, against `main.tex` 9bd96994b12d0364162ddb98fa97dd88 (version 2.1) and 363b00181d7625fabc54b77f09aad57a (version 5.1); the texts below are the corrected ones.** First state: ready as patches against the files of that time (`patch -p1 < …`, also `git apply`; both papers were compiled with them, no new warnings except one vertical overfull box of 2.2 pt): `pointer_mps-critical-length.diff` (against `main.tex` 7d7b6b0818406d4290131e315d7d9e68, version 2) and `pointer_mps-inequality.diff` (against `main.tex` b7797638290c2877de835fbae8b2bc02, version 5). No theorem, proof or number changes; the page numbers become 23 (before 22) and 26 (before 25). STATUS.md and REVISIONS.md of the two papers (versions 2.1 and 5.1, "notes on the later paper only") are left to the coordinator.

**`paper/mps-critical-length/main.tex`**
1. Abstract (line 42), last two sentences. New: "In general the inequality fails for $\Delta=1$, as is shown in a later paper. We describe what a counterexample must contain and the simplest case that we cannot decide." (5 characters shorter than now, so the limit of 1920 is kept.)
2. End of Section 1.1 (after line 62), new paragraph: "\emph{Added on 29 December 2026.} The question has a negative answer: by \cite[Theorem~1.1]{Iv3} there is no absolute constant in \eqref{eq:mps} for all $1$-separated sets, not even for real coefficients and for gaps less than $2$. The theorems of this paper are not affected, but the sentences that call the question open are outdated. The example does not decide Question~\ref{q:chains}."
3. Bibliography, new entry [Iv3] before [JKS].

**`paper/mps-inequality/main.tex`**
1. Abstract (line 45): "For general frequencies and coefficients the answer is negative, as is shown in a later paper." in place of "For general frequencies and coefficients this question remains open."
2. Introduction, after the paragraph that begins "In general the question in parentheses is open" (line 68), new paragraph: "\emph{Added on 29 December 2026.} The question in parentheses has a negative answer \cite[Theorem~1.1]{Iv3}. The theorems of this paper are not affected, but the sentences that call the question open are outdated."
3. Section 9, after its first paragraph (line 920), new paragraph: "\emph{Added on 29 December 2026.} By \cite{Iv3} we have $C(1)=0$, and $C^{(k)}$ tends to $0$ as $k\to\infty$, at least like a negative power of $\log k$. So the answer is no to the first part of Question~\ref{q:runs} and to Question~9.5, and by \cite[Proposition~3.2]{Iv3} it is no to Question~\ref{q:interleaved}(b) for every $G>1$. The example does not decide the second part of Question~\ref{q:runs} and Question~\ref{q:interleaved}(a)." And in the abstract "So the frequency sets of counterexamples have unboundedly many gaps with …" in place of "So a negative answer would require unboundedly many gaps with …".
4. Bibliography, new entry [Iv3] after [Iv2].

## 5. Places that depend on statements with fewer readers

**The exponent 1/4** (the audited text has 1/6; the blind reconstruction proves C(log log log N)^{1/2}(log log N)^{−1/4} with another example, so every exponent less than 1/4 has two independent proofs; the exponent 1/4 itself has one reader, the integrator, until the paper audit):
- paper: abstract; Theorem 1.2(a), (b), (c) and the sentence after the lower bounds; Section 3.3; last lines of Sections 3.5 and 4; Section 5 after Question 5.1;
- sheet: paragraph "Rates" (four times); first item of "What remains open" (twice);
- yaml block: `our_status` (twice).
If it is to be weakened, replace −1/4 by −1/6 in the statements. All of them stay true, and nothing else changes.

**The case of two cosets.** `constructor_A2.md` of this target (work log, not audited) announces a positive answer for unions of runs in ℤ and ½ + ℤ. As agreed it is ignored here. If it is verified, these places have to be changed: paper, Question 5.2 and the text after it; sheet, last sentence of the status part ("the first undecided case …"), second item of "What remains open"; yaml, last sentences of `our_status`; the openness line in Section 3; the two pointers that say that Question 10.2 and Question 9.4(a) for θ = ½ remain open.

## 6. Not done

- `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `STATE.md`, `PROGRESS.md`, `catalog/*` were not touched (task of the coordinator). README and REPORT list N138 as partial and with the old short title. The sentence in README/REPORT on the number of disproved problems changes by one.
- STATUS.md and REVISIONS.md of the two older papers: see Section 4.
- The paper has had no paper audit. The points to attack are listed in its STATUS.md.
- Whether N138 gets the mark "solved" is decided by independent readers, not here.
