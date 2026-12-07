# Hostile audit B (with literature check) — rough-burgers, constructor_A.md §§5–7

STATUS: IN PROGRESS (proof audit of §§5–7 done in draft; literature search in progress). Verdicts below are provisional.

Auditor: hostile auditor B. Version audited: `targets/rough-burgers/constructor_A.md` as of 2026-12-07 14:08 (49103 bytes), §§5–7
(Lemma 5.1, Theorem 4, Corollary 5.2, Remark 5.3, Lemma 6.1, Theorem 5, Remark 6.2, Lemma M, Proposition 7.1, Remark 7.2, literature remark).
Scratch: `/tmp/rb_hostB/` (third-party sources, outside the repository).

## Draft notes (to be expanded)
- Companion citations checked against `paper/burgers-continuity/main.tex` numbering (amsart, shared theorem counter per section):
  Lemma 2.2 = `lem:kernel` (Λf(x0) ≥ 0 at a maximum point, f ∈ C²); Lemma 2.6 = `lem:smooth`; Lemma 3.5 = `lem:oleinik` (Danskin argument);
  Prop. 4.2 = `prop:S` (a)–(f); Lemma 4.4 = `lem:rough` ((ii): u(x+h,t) − u(x,t) ≤ h/t for u0 ∈ L¹). All as cited.
- Lemma 5.1: valid. Theorem 4: valid (c ∈ L² shown; Lemma 5.1 hypotheses met; Young with ‖ρ_k‖_{L¹} = 1; Parseval). Quantitative bound valid.
- Corollary 5.2: (a) valid (measurability argument correct); (b) valid, wording nit for δ < δ0.
- Remark 5.3(a): norm exactly 1 (sup over k, not attained for finite T).
- Lemma 6.1: valid (standard).
- Theorem 5: valid; missing one line: v(0) = u0 follows from (D) + v ∈ C([0,T];L¹) + v ∈ L²_loc near t = 0.
- Prop. 7.1: valid for W^b_p; "(and in W^∞)" not covered as written (W^∞ has no C([0,T];L¹) assumption, Lemma M needs it).
- AA intro quote verified verbatim (arXiv:0907.3695 TeX l. 124). Miao–Wu uniqueness only in L̃^∞_T Ḃ^{1/p}_{p,1} ∩ L¹_T Ḃ^{1+1/p}_{p,1}.
