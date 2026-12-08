# Paper audit 1 — version 2 of `paper/reflectionless-growth/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2_v2.md` and `code_audit2_v2/` not read). Scratch: `code_audit1_v2/`.

Audited files: `main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833 (25 pp.),
"Power growth of reflectionless measures for Riesz transforms". Version 1 for comparison: `main.tex` md5
00953388ee6fb597b30dcfd38bf2bc40 (commit d63dcc8).

Verification sources (md5 checked against `STATUS.md`, all equal): `targets/reflectionless-growth/AUDIT.md` a9852495…,
`constructor_B.md` 2762f20b…, `audit_hostile_B.md` ddd70f60…, `blind_reconstruction_B1.md` 146c0b6b…,
`blind_reconstruction_B2.md` c031fabe…, `NOTE.md` 783bd574….

**Status of this file: in progress.**

## Verdict

(pending)

## Working notes (to be consolidated)

- §§2–8 against version 1: `diff` of the two source ranges shows exactly the three stated changes ((M2) variable τ → u;
  Remark 8.1(d) added; one sentence added to Remark 8.2(c)). Acknowledgments and bibliography: byte-identical to version 1.
  Preamble: only `pdftitle`, `\title` and five macros changed.
- §9 checked line by line: Lemma 9.4 ((9.5), (9.6)); Lemma 9.2 (A_s from the Chebyshev sum, exact); Remark 9.7(a) (maximal
  function bound, weak (1,1) with 3, A_s ↦ 1 + 9·2^{s+4}/(1−2^{s−2}); segment example, 2·8^{s−2} − 1 ≥ ½ iff s ≥ 1.8617);
  Remark 9.7(b) (N atoms; s = 2 harmonic sum; the set of t has measure ≥ (3/4 − 7/(4N))L > L/2 for N ≥ 8); Lemma 9.8
  (∫H′ ≤ 16‖ν‖²/L, the constant 40 = √1600, Vitali 5r); Lemma 9.9 (the paper's 2^{s+1/2} is a valid, slightly lossy bound:
  the exact power is 2^{3s/4+1} ≤ 2^{s+1/2} for s ≥ 2); Remark 9.10(a) (constant 2/9 exact) and (b) (density bound, the count
  (r+w)/(2w)+1 < 2r/w for r > w, ‖ν‖ ≤ (5/32)ΛLw^{s−1}, |x−y| ≤ 11w/2, exponent bookkeeping); Corollary 9.12 (k_* ≤ 1 + log₂,
  derivative 26112 − 12800/ln 2 > 0).
- §10 checked line by line: Lemma 10.1 (algebraic identity, signs, absolute convergence, (10.3)); (10.5)–(10.6);
  Proposition 10.7 (i)–(iii) (|m−p| ≤ (1+4η)ρ, mixed pairs 7/4, the two A² bounds); Theorem 2 (λ ≥ 16 and 8 ≤ λ < 16;
  2^s ≤ s(s+1) on [1,2]); Proposition 10.8 fully re-derived (s = 2: k_* ≤ 3 + ℓ + log₂(1/η), monotonicity on (0,0.6),
  16.8(1+ℓ), total ≤ 3.7·10⁻³ ≤ 1/8; s > 2: ρ-exponent 1 − s, each term ≤ 2^{1−s}/12); Remark 10.10.
