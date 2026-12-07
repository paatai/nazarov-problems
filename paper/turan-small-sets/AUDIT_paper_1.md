# Paper audit 1 — `paper/turan-small-sets/`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Version audited: `main.tex` md5 1ca155a086b8b8ccdf7ae7f6fb57aa3c (1028 lines), `main.pdf` md5 82d1ed2414f1cb2ed4d29d997976fd1b (22 pp.)
— both hashes confirmed at the start of the audit.
Started 2026-12-07 06:45 UTC. Scratch work in `/tmp/pa1_tss/`.

**Status: IN PROGRESS** (saved 07:00 UTC; sections are filled in as the audit proceeds).

## Progress log (to be replaced by the final report)
- Quotation of Q6: checked against the Internet Archive captures of 2 Sep 2006, 28 Aug 2008, 16 Jun 2010 (all three
  byte-identical, md5 c2c34084…). Word-for-word match, including "Turan's" without accent and the missing space in
  "ρ_kbelong"; the header phrase "Here are some problems I tried but could not solve" is verbatim.
- Lemma 2.11 (Nikolskii): checked against arXiv:1602.02315v1 source (`sums_rev.tex`): Theorem 2.3 is exactly
  ‖f‖_[0,1] ≤ (πn/2)‖f‖_{L2[0,1]} for f ∈ T_n (arbitrary real frequencies, complex coefficients); its proof applies the
  endpoint inequality with Denisov's constant π/2 on [0,y] and [y,1]. Denisov's paper is Erdélyi's ref. [11]
  (Proc. AMS 144 (2016) 1029–1039), as in the paper's [De].
- §2 (Lemmas 2.1–2.11, Cor. 2.6): checked line by line, no error (details to follow).
- Thm 3.1, Thm A (coefficient 7.1122 < 7.12), Cor. 3.2 (a)–(c): checked, no error.
- Prop. 3.4: hostile check done — VALID; `code/constants.py` rerun: output identical to `code/constants.txt` (33/33 PASS);
  independent recomputation 2Ψ(1/2) = 5.93701157866615; u→0 optimum 5.35136 at σ ≈ 1.438, ω ≈ 1.531.
- Thm B, Remark 4.1: checked, no error.
- Lemma 1.1, Prop. E, Remark 5.1, Remark 5.2: checked (blind derivations of Lemma 1.1 and Remark 5.2 done first).
- Blind derivations of Lemma 6.1, Lemma 6.2, Prop. 6.3 done (to be written below), before reading their proofs.
  Comparison: 6.1 and 6.3 same route and constants; 6.2 different route (paper: components of Σ counted by right
  endpoints; mine: area formula), mine gives a stronger bound that implies the paper's. All VALID.
- Lemma 6.4, Prop. 6.5, Remark 6.6 read and checked (not on my blind list): no error.
- §7: Lemma 7.1 VALID; Lemma 7.2 (rewritten) VALID; Theorem C VALID, but the sentence at lines 640–641 is false in
  general (both claims; counterexample κ=1, F₁ = 11 points in [0,10], F₂={1}, F₃={5}); the proof only uses it for runs
  that start at c=1 or after a positive gap, where it holds → required wording fix. Remark 7.3(a): C_m = ∏_{2≤j≤m} jΓ_j.

## Summary
(pending)

## FINAL VERDICT
(pending)

## Detailed checks
(pending)

## Prop. 3.4 hostile verdict
(pending)

## Blind derivations (task 3) with verdicts
(pending)

## Required changes
(pending)

## Optional suggestions
(pending)
