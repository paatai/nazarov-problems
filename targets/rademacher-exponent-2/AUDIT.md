Curated by Paata Ivanisvili

# AUDIT — target `rademacher-exponent-2` (N080 = P090-Q2; 21 December 2026, PT)

The sharp exponent in the distributional inequality of Nazarov, Nishry and Sodin for Rademacher Fourier series. Earlier target of the same problem: `targets/rademacher-exponent/` (exponents 4 and 3, special classes of sets).

## Verdict (21 December 2026, 22:47 PT): VERIFIED — N080 is SOLVED: κ\* = 2, and the exponent 2 is attained

**Statement on record (Theorem S).** There is an absolute constant C such that for every f ∈ L²_RF, every random constant b ∈ L^∞(Ω) with ‖b‖_∞ < ‖f‖/20 and every measurable E ⊂ Q = Ω×𝕋 with μ(E) > 0
  ∫_Q|f|²dμ ≤ exp(C log²(2/μ(E)))∫_E|f−b|²dμ.
Hence κ\* = 2 is a minimum. If ‖f‖ = 1 and ‖b‖_∞ < 1/20, then μ{|f−b| < e^{−λ}} ≤ 2e^{−c√λ} (λ ≥ 0) and ∫_Q|log|f−b||^pdμ ≤ (Cp)^{2p} (p ≥ 1). All three bounds are sharp up to the values of the constants, already for b = 0.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b81f2aac68deb6edf0e0061ea90be83b as audited; now dc3c213ef79a67a698a1925cbd81e06d with the section "Errata after the audit" | Theorem 1 (exponent 2 with a factor log log), Corollaries 2, 3; 21:28 PT |
| `constructor_A2.md` | 559afff507b95f653c82b25c82e92dff | sources actually opened; one heuristic remark; 21:59 PT |
| `audit_hostile_A.md` | 66d89339ba951f4e9ec4fa48864a7225 | hostile audit A; Section 8 contains Theorem S with proof; 22:42 PT |
| `audit_hostile_S.md` | 1c9d9e9b9636eac11017bc1cb034f1a3 | hostile audit of Section 8 of audit A, with the proof of sharpness; 22:43 PT |
| `blind_statements_A.md` | 51a138385ad22b42413383556037ca00 | claims given to the blind reconstructor (with the factor log log) |
| `blind_reconstruction_A.md` | 701d6e69819a3d323883be6f306a7733 | blind reconstruction, level 1; Theorem A = Theorem S; 22:43 PT |
| `code_audit_A/`, `code_blind_A/` | — | numerical evidence only |

## Checks
| Statement | Author | Check 1 | Check 2 |
|---|---|---|---|
| Theorem 1 (with log log), κ\* = 2, Corollary 3 with log^p | constructor A | hostile audit A: VALID, no fix in the mathematics | blind reconstruction A (level 1): VALID, by the stronger Theorem A |
| Theorem S (no log log), κ\* attained, tail, moments (Cp)^{2p} | auditor A (Section 8 of his report) | hostile audit S, by constructor A: VALID, no fix in the mathematics | blind reconstruction A (level 1): the same statement, proved independently and by a different method, before the reconstructor was told of it |
| Lower bound κ\* ≥ 2 | Nazarov–Nishry–Sodin, Section 4 | recomputed in audit A, 4.1 | recomputed in blind A, Section 8 |
| Sharpness for every small μ(E), of the tail and of the moments | audit S, 3.6 | recorder (third reading) | blind A, Sections 8–10 (for the sets of the example, and the moments) |

*Independence.* Audit S is independent for Lemmas S1, S2, Propositions S3, S4 and the final iteration; its author wrote Lemmas 1–6 of `constructor_A.md`, which were checked by auditor A and are not used by the blind proof. The blind proof uses only two published theorems, the Hanson–Wright inequality and Nazarov's Turán-type lemma; so Theorem S rests on two complete proofs that share only these two inputs.

*Third reading (recorder, 22:50–23:00 PT).* The recorder is the author of audit A and of Theorem S, so this reading is independent only for the blind proof and for audit S. Blind proof: Lemmas 1–6 and the proof of Theorem A read line by line, all inequalities recomputed (constants in Lemma 1; the determinant and the exponential moments in Lemma 2; the dimension count in Lemma 3; the exchange argument in Lemma 4; Parseval in Lemma 5; the median scale, the covering argument and the multiplicity 2 in Lemma 6; the number of steps): **no error**. Audit S: Section 3.6 (sharpness) and Section 5 (S4 without maximal functions, by Schur's test) recomputed: correct; the sheet uses both.

## Fixes
| Fix | Where | Applied |
|---|---|---|
| F1: cost and gain of a step in the case of sparse intervals; "cost per unit of log μ(E)" | sheet text of `constructor_A.md`, Section 13 | errata; new text on the sheet |
| F2: ½μ(E)e^{−cn} in place of μ(E)e^{−n/8}/2 | same | errata; sheet |
| F3: the lower bound (cp)^{2p} is a computation, not a statement of the source | Section 10 | errata; sheet |
| F4: no log log factor; exponent 2 attained | all "not claimed / still open" remarks | errata; sheet (version B of the accepted wording) |
| audit S, Section 6: the a_k(t) are chosen first (piecewise constant in t) and are the same for all Z; "sharp" comes with a proof | sheet | yes |

## The question and its answer
- *Source* (Nazarov–Nishry–Sodin, Section 1.2; arXiv:1301.0529, p. 3; Algebra i Analiz 25 (2013), no. 3, p. 150): "The power 6 on the RHS is not the best possible, but we will show that it cannot be replaced by any number less than 2." The sheet asks: "Determine κ\*; at least, prove the inequality with some exponent κ < 6." **Answered completely:** κ\* = 2, attained, for all f and all E, also with random constants (Theorem 2.1 of the source).
- *Thesis of A. Nishry*, arXiv:1310.7542v3, Section 6 "Some open problems", p. 50 (checked in the source): "Following the last section, it is not clear what is the optimal constant in the statement of Theorem 5. Proving that the constant is strictly larger than 2 seems to be an interesting problem (in case it is true)." Theorem 5 is Theorem 2.1 of the source; the next paragraph speaks of "the optimal constant in the power of the logarithm". **Answer: it is not true; the optimal power is 2.** The other problems of that section (Problems 17–19, other random variables, a simple probabilistic proof) are not touched.

## Known and new
- *Known:* the scheme (Nazarov 1993, Chapter 3; Nazarov–Nishry–Sodin), the example for κ\* ≥ 2, the Turán-type lemma, the Hanson–Wright inequality. The dimension bound O(log(2/μ(E))) is an earlier result of this project.
- *New as far as we can tell:* the exponent (in print it is 6; latest use found: Angst–Mansanarez–Pham–Poly, arXiv:2612.30202, 18 December 2026); relations supported on a part of the shifts with the count of patterns; the approximate spectrum of 2n+1 frequencies with loss C^n; the factor e^M in place of M^n; the sampling inequality of the blind proof (Lemma 2 there). The last three were not searched separately in the literature on exponential sums.
- *Older form of the question:* for Hadamard lacunary series without random signs, Nazarov (unpublished preprint, 1995) has the power 10 and writes that it "cannot be replaced by any number less than 2 even for arcs E". Not covered by Theorem S. (22 December 2026: answered, too. The power 2 holds for every measurable E and is optimal for the spectrum {2^k}; `targets/hadamard-log-power/AUDIT.md`.)

## What stays open
- Whether more is true after discarding an event of small probability (last sentence of the quotation in the source; Problem 17 of the thesis).
- The bilinear bound exp(C log(2/p)·log(2/g)) for twisted product sets {ω ∈ X, θ−φ(ω) ∈ G}, P(X) = p, m(G) = g (true for product sets); Theorem S gives exp(C log²(2/(pg))). The bilinear form of the worst-rotation Turán lemma of the earlier paper.
- The value of C is not part of the problem and was not studied.

## Consequences for earlier texts
The questions of `paper/rademacher-exponent` on the exponent exactly 3, the exponent exactly 2, the doubling lemma and twisted product sets with the power 2 (hence, by Proposition prop:worstequiv there, the worst-rotation Turán lemma in the power-2 form) are answered positively. Lemma 6 of the blind reconstruction gives more: in every step either ‖f‖² ≤ e^{CL}∫_E|f−b|² or the measure grows by a fixed factor at the cost e^{CL}, L = log(2/μ(E)); so the doubling inequality holds even with polynomial cost, D(ν) ≤ (2/ν)^{A₀}D(min{2ν, 9/10}), and the "missing step" of that paper (label prob:DLprime) exists for all sets. List of the outdated sentences, with line numbers and proposals: `/tmp/coord/outdated_N080.md` (for the writer of the new paper; a status update, version 4.1, of the old paper was begun by another worker at 23:02 PT).

## Recorded
Sheet `problems/N080-*/problem.tex`; `catalog/openness/C1_random_zeros.md` (block P090-Q2); entry for `problems.yaml` prepared for the coordinator.
