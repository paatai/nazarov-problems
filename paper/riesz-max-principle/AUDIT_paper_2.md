# Paper audit 2 — `paper/riesz-max-principle/main.tex` (problem N047)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` and `code_audit1/` were not opened).
Audited version: `main.tex` md5 2e8b4739a99a7aaa50421ce0750112ed, `main.pdf` md5 dd28b36a0971e0d237389baede185a2f (16 pp.).
Numbering below is that of the compiled paper (checked from the `.aux` of a /tmp build).

**Status: IN PROGRESS (saved incrementally).**

## Working notes (first pass, paper read alone)

- §2–§7 re-derived by hand on the first pass: Lemmas 2.1–2.6, Lemma 3.1, Prop. 3.2 (Steps 1–4), Thm 3.4, Cor. 3.6,
  Prop. 3.7, Thm 3.8, Lemmas 4.1–4.2, Prop. 4.3, Thm C, Thm D (Steps 1–4, thin shells), Thm E, Lemmas 7.1–7.5. No
  mathematical error found so far.
- Scope issue 1: abstract, item (1), omits the hypothesis m ≥ 2 of Theorem A (for m = 1 the proof route fails: the moment
  ∫P_1|u|^{-1} diverges, so Θ_1(s) = ρ_1(s) is not proved).
- Scope issue 2: abstract, last sentence ("missing lemmas that would settle the case d = 3") is unconditional, while §8 makes
  both routes conditional on unverified inputs.
- §8.2, converse of Prop. 8.2: the two named inputs do not suffice as stated ((C_1) only gives existence of some reflectionless
  measure, not convergence of blow-ups of the counterexample sequence).
- Theorem D, last sentence: quantifier order (fixed angular profile) should be in the statement.
- Theorem 3.8 proof: "|a+bv/t| > 0 a.e." needs (a,b) ≠ 0 (true because e·R^sμ(x) = |R^sμ(x)| > 0).
- Build: three pdflatex passes in /tmp, no warnings, no undefined references, no over/underfull boxes; PDF Author
  "Curated by Paata Ivanisvili", 16 pages; the shipped PDF text equals the rebuilt one.
