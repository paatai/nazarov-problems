# Paper audit 2 (version 2) — semi-one-sided

**Status: IN PROGRESS** (skeleton; saved incrementally)

Audited object: working-tree version 2 of `paper/semi-one-sided/main.tex` (md5 1d83ab3d4714d534e0fc1d85f93cc9db, 912 lines) /
`main.pdf` (md5 74098e9a249de70b89de21c2c4fddfc6, 21 pp.), uncommitted at audit time; version 1 (FINAL) = commit `e1a545c`.

## Progress log
- Read `targets/ROLES.md`; read Section 9 and the definitions it uses (Lemma 2.2, 2.4, 2.7, Section 8) from the paper alone.
- Re-derived Lemma 9.1, Theorem E(i),(ii), Theorem F, Cor. F.1, Remark 9.3, Remark 9.4 (modulo sources), Prop. 9.5, Prop. 9.6:
  no mathematical error found so far (details below, to be completed).
- `git diff e1a545c`: Sections 2–7 untouched (no hunk in v1 lines 202–671). Changes outside Section 9: abstract; intro
  (statements of Theorems E, F, Cor. F.1 + discussion; mechanism sentence; credit paragraph; scope sentence); Section 8 (one
  sentence after Prop. 8.1, one new bullet, one sentence in each end of Remark 8.2); summary; open questions; bib items EV, Ko, PW.
- Hygiene: clean build in `/tmp/sos_build` (3 pdflatex runs, exit 0, no warnings, no over/underfull boxes); rebuilt PDF text
  identical to repo PDF text; PDF Author "Curated by Paata Ivanisvili", Creator/Producer empty; `\author` line exact;
  acknowledgment exact; no other company/lab names in `main.tex` or PDF text; STATUS.md version-2 md5 values match the files.
- Sources (in /tmp/a2v2 only): Kovrijkine, PAMS 129 (2001) original PDF (archived copy of the publisher PDF, 10 pp.) — Lemma 1
  read: "Let φ(z) be analytic in D(0,5) and let I be an interval of length 1 such that 0 ∈ I and let E ⊂ I be a measurable set of
  positive measure. If |φ(0)| ≥ 1 and M = max_{|z|≤4}|φ(z)|, then sup_I|φ| ≤ (C/|E|)^{ln M/ln 2} sup_E|φ|." — matches Remark 9.4.
  Egidi–Veselić arXiv:1609.07020v6 (29 Sep 2020) — Theorem 4.1 = Kovrijkine's lemma with (12/|A|)^{2 log M/log 2}, introduced by
  "The following result is formulated in Lemma 1 (and its proof) of [Kovrijkine] where we refer for a proof"; Remark 4.2(3): the
  exponent in Kovrijkine is log M/log 2, "We were only able to reproduce the proof with this extra factor of two". So EV *state*
  (do not prove) the inequality → citation fix C1. Numbering Theorem 4.1 / Remark 4.2 confirmed (shared counter, Section 4).
  Nazarov `paper.tex` (md5 347f6f8b…, same as data/pdf/arch_paper.tex): Theorem 1.5 (Turán lemma) at l. 1237–1246 exactly.
  Crossref: EV, Ko, PW bibliographic data correct.
- Numerics (`code_audit2_v2/check_audit2_v2.py`, 56 s single-threaded, output `check_audit2_v2_output.txt`): 0 failures.
  Lemma 9.1 on 400 random heads; Theorem E(i)/(ii) extremal lower bounds in 60-digit arithmetic (max ratio to the paper's bound
  0.69 / 0.058); Theorem F arc claim on 20000 random unions (min (largest gap)·2q = 1.008); K, ∫K, ‖K‖², circle averages;
  Prop. 9.5 inequality on 288 cases (min margin 1.69); weight facts; constants. Optimal R in Prop. 9.5 gives 432/π² (optional).
- Scope finding S1: "(L*) holds when F contains an arc" is only true with constants depending on the arc length; with uniform
  constants it would be equivalent to the full (L*) (enlarge any F by a tiny arc). Abstract, §1.6 and §10 need the qualifier.
