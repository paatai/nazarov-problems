Curated by Paata Ivanisvili

# AUDIT — target `jlm-constants-2` (problem N076; follow-up of `jlm-constants`; December 2026, PT)

**Claim.** n(r) is the number of zeros of the Gaussian entire function in {|z| < r}, L(α,δ) = lim_{r→∞} r^{−φ(α)} log P{|n(r) − r²| > δr^α}, φ(α) = 2α−1 (½ ≤ α ≤ 1), 3α−2 (1 ≤ α ≤ 2).
(1) For 1 < α < 2 and δ > 0 both one-sided limits exist and equal −(2/3)δ³, so **L(α,δ) = −(2/3)δ³**.
(2) For α = 2, log P{n(r) ≤ pr²} = −(Z_p+o(1))r⁴ (0 ≤ p < 1) and log P{n(r) ≥ pr²} = −(Z_p+o(1))r⁴ (p > 1) with the constants Z_p of Ghosh and Nishry; so **L(2,δ) = −Z_{1+δ} for every δ > 0**.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | db4557ccbccf2356107d1958192f8baf (0f037cabbc70f9c81cb6f989be083db8 before the errata; this is the audited version) | statement and proof; section "Errata after the audit" added by the recorder |
| `constructor_A2.md` | 476ccfae202bb6226dfbaad75867aff0 | note on the reading list; no change of a claim or proof |
| `audit_hostile_A.md` | e32c666ff6c33e7110dbebca1ef0f30f | hostile audit |
| `blind_statements_A.md` | 1c99c8a10523aa7f94959d15f91eb810 | statements given to the blind reader (level 1) |
| `blind_reconstruction_A.md` | bc088a23eb2a5a212d3548926b8aa29e | blind reconstruction |
| `code_audit_A/`, `code_blind_A/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (21 December 2026, 21:46–23:47 PT): claims (1) and (2) VALID, every line checked, no gap; VALID WITH FIXES as a text. All fixes concern credit, wording and simplification.
- **Blind reconstruction A** (level 1; on file 23:28 PT, 21 December 2026): all claims VALID with own complete proofs, no correction. It has the same simplification of (2) and the same verdict on the literature.
- *Third reading.* The recorder (who is the hostile auditor) opened the blind reconstruction after his own report was final and checked it line by line (Lemmas 1 and 2, Propositions 3 and 4, Sections 5–7): no error found.

**Comparison of the two proofs.** The same route, found independently: Jensen's formula for the radii r and √m; a negative moment of the values at M equidistant points, where M ≍ r^α is the number of Taylor coefficients that matter; a dominant Taylor coefficient for the lower bound. Differences: the negative moment is bounded by an expansion over subsets with the inequalities of Fischer and Hadamard (constructor), or by the largest eigenvalue of the covariance matrix (blind reader); in the lower bound the constructor restricts all coefficients by the weights (k−m)^{−2}, the blind reader only about r^α of them.

**By-products on the sheet** (not among the claims given to the two checks). (a) log P{±(n(r) − r²) > δr^α} = −r⁴Z_{1±δr^{α−2}} + O(r^α log r) for 1 < α ≤ 2; (b) P{n(r) = ⌊r²+br^α⌋} = exp(−((2/3)|b|³+o(1))r^{3α−2}) for b ≠ 0, 1 < α < 2; (c) log P{±(n(r) − r²) > t} = −r⁴Z_{1±t/r²} + O(t log r) for every scale t = t_r with t/(r√(log r)) → ∞, t = O(r²) (for the lower sign t/r² ≤ c < 1). All three are proved in the blind reconstruction (Section 7); the recorder read these proofs and checked that the constructor's proof, which is the one on the sheet (complete, one page), gives them too: Q = r²ψ(m/r²) ≍ t²/r² ≫ log r, about t sample points, errors O(t log r) against a main term ≍ t³/r². So each has two proofs and two readers. Not on the sheet: the second-order term for 4/3 < α < 2 (blind reconstruction, Section 7(i)).

**Numerics (evidence only).** Two independent sets of programs. The explicit bounds of the lemmas close in on the constant also for α = 1.1, 1.2 and 4/3. A simulation that uses no step of the proof (the exact derivative of log P with respect to log r, sampled in the space of zeros) gives the constant ⅔ with an accuracy of half a percent at r = 20 and r = 30.

## Fixes
Listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet: 1 (claim (2) is not new), 2 (L(2,δ) = −Z_{1+δ} for all δ > 0), 3 (new is only 1 < α ≤ 4/3), 4 (credit to Buckley–Nishry–Peled–Sodin 2018 for the method of the negative moment), 5 (α = ½ is not open), 6 (the rate function of the Ginibre ensemble at α = 1 is explicit), 7 (minor), 8 (addition of the recorder: the order r^{3α−2} was known).
Item 8 corrects both check reports, which say that Nazarov–Sodin–Volberg (2008) has exponents only: their Theorem 1 does, but the proof in their Section 3 ends with P ≤ exp(−cr^{3α−2}).

## Known / new, by α
| α | L(α,δ) | status |
|---|---|---|
| ½ | log P{\|N(0,1)\| > δ/√c_1}, c_1 = ζ(3/2)/(4√π) | known: central limit theorem (Nazarov–Sodin, ICM 2010, Corollary 1.2), variance (Forrester–Honner 1999) |
| (½, 1) | −δ²/(2c_1) | this project, target `jlm-constants` (6 December 2026) |
| 1 | – | **open** |
| (1, 4/3] | −(2/3)δ³ | **new as far as we can tell**: the upper bound for the probability, hence the limit. Known: the order (Krishnapur 2006, Nazarov–Sodin–Volberg 2008); the lower bound was announced without proof (Ghosh–Nishry 2018, 2019) |
| (4/3, 2) | −(2/3)δ³ | constant known (Ghosh–Nishry, for P{n(r) = m}, stated without a written proof); the tail version is proved here |
| 2 | −Z_{1+δ} | known: contained in Ghosh–Nishry 2019, Theorem 6 with Sections 4.4 and 7.3; second proof here |

## Status word
**Partial.** Justification: the source asks for the limit "for α ≤ 2", its exponent φ is defined at α = 1 (φ(1) = 1), and the same subsection lists α = 1 as a case of its own ("The point α = 1 corresponds to the classical large deviations principle"); so α = 1 belongs to the question, and it is the only value of α that is still open. The literature status stays PARTIALLY SOLVED.

## Open
α = 1: existence and value of lim r^{−1} log P{|n(r) − r²| > δr}. In the proof the main term and the error would have the orders r and r log r. For general scales the open window is r(log r)^{−15} ≲ t ≲ r(log r)^{1/2} (first pass below it, by-product (c) above it). (A separate target, `jlm-critical-scale`, was announced for this case; there was no file when this record was written.)

Recorded on the sheet N076, 21 December 2026.

## Outdated sentences in earlier papers (not changed)
- `paper/jlm-constants/main.tex` (final, 16 pp.): line 117, "The cases α = 1 and α > 1 remain open" (now only α = 1, for α ≤ 2). Subsection "The range 1 < α ≤ 4/3", lines 575–584: line 580, "They also assert, without proof, that the lower bound … If this assertion is granted, it gives" (now proved); line 584, "For 1 < α ≤ 4/3 no matching upper bound is known, and the question of Nazarov and Sodin remains open. For 4/3 < α < 2 the tail version would follow from a form of the point asymptotics that is uniform in τ; we have not checked this" (all three settled). Line 569 (α = 1 remains open) is still correct.
- `paper/gef-deviations/main.tex` (version 2): nothing is wrong because of this result. Line 191 ("Sharp constants are known for the hole probability, … and for overcrowding") could now include r² ± δr^α, 1 < α < 2. Lines 1033 and 1043–1044 are outdated by `gef-linear-statistics-2` and are listed there.

## Addendum (22 December 2026)
The case α = 1, named above as the only open one, is settled in the target `jlm-critical-scale` (`targets/jlm-critical-scale/AUDIT.md`): a large deviation principle for (n(r) − r²)/r with speed r. With this N076 is recorded as solved; the sections "Status word" and "Open" above describe the state of 21 December.
