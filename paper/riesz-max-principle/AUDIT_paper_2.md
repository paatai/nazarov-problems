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

## Independent numerics so far (`code_audit2/`, evidence only)
- `audit2_constants.py`: every decimal of Table 1, of §1 and of A.5 (ρ_2(1.8) = 5.66154…) is a correct round-down of the
  40-digit value; ρ_m(s) also recomputed from the definition of P_1 (moment quadrature) to 15 digits, N_0 by quadrature,
  c_F for m = 1 by an independent tail-subtracted quadrature; monotonicity and the asymptotics of Lemma 2.6;
  C_1(3,1) = 2061.33…, 1 + 4C_1 = 8246.3 < 8300, the 19.1521… total, g(6/5), and max g = R* with R* tanh R* = 1.
- `audit2_theta.py`: Θ_m(s) = ρ_m(s), maximum at (a,b) = (0,1), for m = 2, s ∈ {1, 1.5, 1.9}; also (outside the proved
  range) for m = 2, s ∈ {0.5, 0.8} and for m = 1, s ∈ {0.3, 0.5, 0.9}. So abstract item (1) for m = 1 is plausible but
  unproved (the paper's route needs the divergent moment ∫P_1|u|^{-1} when m = 1).
- `audit2_curvature_sphere.py` (ring formula for s = 1): Theorem C construction at (d,s) = (3,1) with λ = π/2:
  ratio 1.7233, 1.7952, 1.8297, 1.8429, 1.8494 for ε = 0.2, 0.1, 0.05, 0.03, 0.02, increasing towards 1.86209…; sup on the
  support → (A² + λ²c_F²)^{1/2} = 11.6999 and the axis maximum → A + λN_0 = 21.7863, as in the proof.
  Theorem D on four axisymmetric densities: normal component = −M/2 to 8 digits on S; sup_S = sup_supp; (6.1) and
  θ_μ ≤ 4A hold; ratios 1.00–1.14.
- `audit2_capA6.py`: the A.6 cap ratio is 1.05086 (paper: 1.051).

## Citations (sources in /tmp only)
- Quotes compared with the compiled sources: EN18 (arXiv:1701.04500), NToV14 (1212.5229), JNV13 (1204.2135), Tol26
  (2607.16457), Jaye's Oberwolfach abstract (OWR 34/2017). All verbatim, with two presentation exceptions: the EN18
  quote tags the inequality "(f2)" where EN18 prints "(1.1)", and the Tol26 quote prints "[NToV]" where Tol26 prints
  "[90]" (and "[NToV]" is not a key of this paper's bibliography).
- Content claims checked in the sources: EN18 (K1)–(K7) and the ingredient list of the proof of EN18 Thm 2.3
  ([NTV98, Thm 7.1], [JN18, Lemma 8.4], [Vih96, Lemma 2], [NTV03], [PT15, Thm 1.1]); both EN18 Melnikov-curvature
  quotes; PT15 Thm 1.1 (no nonzero reflectionless measures for 0 < s < 1, no growth hypothesis needed); ENV14 §"The
  maximum principle" (componentwise, C^∞ densities); CS07 Poisson formula (a = 1 − 2σ, so 1 − a = α); Tol26 §4
  (reflectionless measures, the Jaye–Nazarov theorem for the Cauchy transform); Farag's abstract (identities of
  Melnikov type for the kernel x/|x|^2 in R^n). The Menger symmetrisation constant 1/6 rechecked numerically in R^3.
- Bibliographic data: all 16 DOIs resolve on Crossref with matching authors, title, journal, volume, issue and pages;
  Tol26 also matches the arXiv journal-ref (ICM 2026, Vol. 2, pp. 313–340); EN18's series volume 261 confirmed on
  zbMATH; Jay17 is pp. 2123–2124 of Report 34/2017 (Oberwolfach Rep. 14, no. 3). No invented reference.

## Hygiene
- Author line and PDF Author exactly "Curated by Paata Ivanisvili"; no affiliation, address or email; final
  acknowledgment exactly "This work was done with Grok Bot and Cursor agents."; no other company or lab name in
  `main.tex`, `STATUS.md`, `code/` or the PDF metadata.
