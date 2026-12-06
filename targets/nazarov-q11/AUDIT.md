# AUDIT — target nazarov-q11 (W001-Q11, Nazarov's "Unsolved problems" page, problem 11)

Claims (constructor_A.md): (1) negative answer on the circle — Φ = (1+e^{2it})^{−1/2}, f = Φ + e^{−it}\bar Φ, g = e^{it}Φ + e^{−2it}\bar Φ:
complementary spectra, f, g ∈ L^p for all p < 2, f\bar g = 1 + sgn cos t, ∫ f\bar g = 1 ≠ 0; (2) family with f\bar g ≡ 1 (Theorem G);
(3) negative answer on R (spectra at distance ≥ 1/2); (4) equivalence with hereditary completeness of exponentials in L²(w);
(5) positive results for eventually periodic spectra with nested end patterns.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:53 PT. File: `blind_reconstruction.md`.
- Phase 1: same counterexample found independently (key fact: e^{it}Φ² = 1/(2cos t) is real; f = 2Φ·1_{cos t>0}; spec f =
  {0,2,4,…} ∪ {−1,−3,…}, spec g the complement; f, g ∈ L^p iff p < 2; f\bar g = 2·1_{cos t>0}; ∫ f\bar g dm = 1); line case by
  multiplying with a Schwartz function with Fourier support in (−1/2, 1/2).
- Phase 2: constructor's Theorem 1 is this pair; its line theorem uses the same transfer; Theorem G checked by hand and numerically.
- Verdict: **VALID** for claims (1), (2), (3). Claims (4), (5) not covered.

## Hostile audit (+ literature)
- Agent: fresh subagent, 2026-12-06 01:53 PT. File: `audit_hostile.md`.
- (1) **VALID** with the principal branch of (1+z)^{−1/2} (= 1 at 0): coefficients, complementary spectra, L^p for p < 2 and
  f\bar g = 1 + sgn cos t verified symbolically and numerically (> 45 digits); flipping the branch on a half-circle breaks it.
- (2) **VALID**, but the summary in the NOTE ledger is inverted: pairs with f\bar g ≡ 1 exist iff 1/p + 1/q > 1; ∫ f\bar g = 0 is forced
  iff 1/p + 1/q ≤ 1.
- (3), (4), (5) **VALID**. Fixes: state the branch; correct the inverted ledger line; fix the one-cut proof sketch in NOTE; tag
  constructor_A §9.1's classification as heuristic. Strengthening: a real, even counterexample exists.
- Novelty: NEW AS FAR AS WE CAN TELL (an unrefereed 2026 preprint contains a remark refuted by the weight from the equivalence; Kazarian
  1987 and Nikolski's 2019 chapter not read in full — residual risk).

## Conclusion
Claims (1), (2), (3): hostile VALID (fixes recorded) + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 02:32 PT: the answer to Nazarov's problem 11 is negative on the circle and on the line. Claims (4) (equivalence with
hereditary completeness of exponentials in weighted L²) and (5) (positive results for eventually periodic spectra): hostile VALID only;
blind reconstruction launched.

## Blind reconstruction of claims (4), (5) (level 1)
- Agent: fresh subagent, 2026-12-06 02:33 PT. File: `blind_reconstruction_2.md`.
- (4-i) VALID — own counterexample with spec f = {0,2,4,…} ∪ {−1,−3,…}, spec g = {1,5,9,…} ∪ {−2,−6,…}, f\bar g ≡ −1 (a constant product is
  possible already at period 2). (4-ii) VALID — the two definitions of hereditary completeness proved equivalent; failing weight
  w = (1+|g|)/(1+|f|) (also w = |g|). (5) VALID — same proof (summed residue-class product + Smirnov's theorem); nestedness cannot be
  dropped for period 2.

## Final conclusion
All claims (1)–(5) verified (hostile audit VALID + blind reconstructions VALID), 2026-12-06 02:55 PT.

## Novelty update (2026-12-06 04:40 PT)
- Paper audit 2 found that [PRY, Theorem 3.7] already gives one direction of the equivalence (a weight for which {e^{int}} is not
  hereditarily complete in L²(w) yields a counterexample to Nazarov's question). The paper now credits this. Open check (running): whether
  such a weight was already known, which would make a negative answer implicit before our explicit counterexample.

# New claim from paper audit 1 (round 2): Theorem 6.4(a) disproves the p = 2 case of Cheng–Miamee–Pourahmadi (PAMS 126 (1998)), Theorem 1
- Origin: paper auditor 1 (`paper/nazarov-q11/AUDIT_paper_1.md`, Re-review round 2, V3(c), proposed Remark rem:CMP).
- Check: fresh subagent, `check_CMP.md` (2026-12-06): Phase 1 blind reconstruction (before reading the auditor's argument) — [proved]:
  projection formulas for σ₂(w,S) and σ₂(1/w,S^c); Π(S) ≥ 1 with equality iff ĥ(0) = 0 on L²_A(w) ⊖ E_A(w); the identity holds for all S iff
  {e_n} is hereditarily complete in L²(w); for w₁, S = A★∖{0} already gives Π ≥ 1.0173 (rigorous certificate; ≈ 1.108 numerically); the
  proviso of [CMP, Thm 1] is automatic at p = 2; the quoted statement of [CMP, Thm 1] was confirmed (normalized measure). Phase 2: the
  auditor's argument and Remark rem:CMP are correct, with two wording insertions (why k exists and k ∈ A★; E_A = E_S + ℂ). The Q1
  statements about Urbanik 2000 and Frank–Klotz 2002 are accurate (precisions: "ℤ-exact"; weights W with W, W^{−1} integrable; credit
  Miamee–Pourahmadi 1988, Lemma 3.6, for half-lines).
- Verdict (2026-12-06 09:59 PT): **VALID** — two independent derivations (auditor; blind checker) plus a line-by-line hostile check. The p = 2 case
  of [CMP, Theorem 1] is false, and it is equivalent to a positive answer to Nazarov's question.
