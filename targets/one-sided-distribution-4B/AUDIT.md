Curated by Paata Ivanisvili

# Record of the checks: `targets/one-sided-distribution-4B` (N130, both conditions in distribution and only on a half-line: the square root)

All times are Pacific times, 29 and 30 December 2026. Object of the checks: `constructor_B.md`, md5 `60ef992d23763e35dacc0953a558aa27` (309 lines). The file in this folder has five dated notes in addition (\[Note 1\] to \[Note 5\], md5 `f9ccc1c55b6bd5ac06c41a560e38f839`); no line of the audited text was changed or removed.

## 1. What was claimed

For f in L²(ℝ) let α_f(a) be the infimum of ∫\|f\|² over ℝ₋ minus a set of measure at most a, and β_f(b) the same for f̂. Let A_f(M), B_f(M) be the smallest measures of sets outside of which f, f̂ have norm at most e^{−M} on ℝ₋. P_{<S} is the projection onto the functions without frequencies above S.

| Name | Claim |
|---|---|
| **Theorem B** | There is an absolute C_* such that liminf_{a,b→∞} exp(exp(C_*√(ab)))(α_f(a)+β_f(b)) = 0 implies f = 0. Stronger form: (1+A_f(M))(1+B_f(M)) ≥ c_* log²M for all M ≥ M(f), if f ≠ 0 |
| **Theorem C** | If f, f̂ have norm at most e^{−M} on ℝ₋ outside of sets E, Σ with \|E\| ≤ a, \|Σ\| ≤ b, and M ≥ exp(C₁(1+√(ab))), then for A₀ ≥ 2000a, B₀ ≥ 2000b there are T ∈ [−A₀−200a, −A₀], S ∈ [−B₀−200b, −B₀] such that P_{<S}(f1_{(−∞,T)}) and 1_{(−∞,T)}P_{<S}f have norm at most e^{−M′}, M′ = M exp(−C₁(1+√(ab))) |
| **Corollary D** | f = 0 if \|f\|, \|f̂\| are majorized in distribution on ℝ₋ by O(exp(−e^{εt^p})), O(exp(−e^{εt^q})) with 1/p+1/q < 2 |

**Not claimed:** questions (a), (b), (c) of the sheet, that is, the factor e^{Cab} and the majorants e^{−Bx^p}.

## 2. Verdicts

| Check | File, md5 | Theorem C | Theorem B | Corollary D |
|---|---|---|---|---|
| Hostile audit | `audit_hostile_B.md` (`n130_B_audit_hostile.md`), md5 `91511278e532b1ac317b43fd7d52255a`, 30 December | **VALID** | **VALID**, both forms | **VALID** |
| Blind reconstruction, level 1, with the printed hint | `blind_reconstruction_B.md` (`n130_B_blind_reconstruction.md`), md5 `a23a453674acc8a5228802ab9fe455c5`, 30 December | **PROVED** as stated, and for all A₀, B₀ ≥ 0 with intervals of length 17a, 17b | **PROVED** as stated | **PROVED** as stated |

**Readers.** The hostile auditor and the integrator are the same reader. So there are two independent readers of the claims, not three: the auditor (= integrator) and the blind reader. The auditor did not open the blind report before the end of the audit. The blind reader saw only `blind_statements_B.md` and his own earlier report on Theorem U (`targets/one-sided-distribution-4/blind_reconstruction_U.md`). The two paper auditors should be new readers.

The only quoted result that is not a textbook fact is the corona theorem for infinitely many functions, with a bound that is a power of 1/δ. The auditor compared the exact statement with Trent 2002 (Theorem A, publisher's page) and with Treil and Wick, arXiv:1208.3410, (1.1).

## 3. Points of the hostile audit, and where they are carried out

| Point | Content | Carried out |
|---|---|---|
| C1 (cosmetic) | Rosenblum and Tolokonnikov have the bound Cδ^{−4}, not only a qualitative theorem | Note 3 in `constructor_B.md`; paper, proof of Theorem 2.4 |
| C2 (cosmetic) | form of the corona theorem without a reference to another file | Note 4; paper, proof of Theorem 2.4 |
| C3 (cosmetic) | the form with log²M is the stronger one; "equivalently" in the announcement is not right | Note 1; sheet ("in a stronger, quantitative form"); paper, Theorem 1.2 |
| C4 (cosmetic) | O(1+√(ab)) is the length of a path of corners; there are O(1+ab) corners | Note 5; sheet and paper, Section 1.4 |
| optional | border case 1/p+1/q = 2 with B^{1/p}B′^{1/q} > C_*² | paper, Corollary 1.3 (b); not on the sheet, because only one reader has checked it |

## 4. Two proofs, and which one is used

Both proofs have the same plan: pieces of E and Σ with \|E_i\|\|Σ_j\| ≤ c, two norms at every corner, transfer between them at sparse points, induction over the corners with depth n+m ≈ √(ab).

| | Constructor | Blind reader |
|---|---|---|
| sparse points | outside of an open set where E has density > 1/100 in some interval (two-sided) | \|E ∩ (T−s,T)\| ≤ s/16 for all s > 0 (one-sided) |
| contours | rays and triangles | vertical lines |
| single step for a small product | duality with the outer function φ of ℝ₊, corona theorem in H² | the proof of the first paper (bounded solutions g_L) |
| dense intervals | need \|J\| ≤ \|β\|/10, so A₀ ≥ 2000a | no condition, so all A₀ ≥ 0 |
| earlier corners needed | (T′,S) and (T,S′) | also (T′,S′) |
| end of the proof of Theorem B | test functions and a contour shift by 1/\|S\| | multiplier of size ≤ 1 that tends to e^{−2π} |

**The paper and the sheet take the blind reader's proof**, which is shorter and gives the stronger form of Theorem C. Two things are taken from the constructor: the corner (T′,S′) is not needed, because P_{<S′} = P_{<S′}P_{<S}; and the single step uses duality, here with a vertical line (paper, Proposition 3.1, Steps 5 and 6).

The integrator read the blind reconstruction line by line, with the appendix, and recomputed the constants. No gap. Sheet and paper state Theorem C for all A₀, B₀ ≥ 0; this form has the proof of the blind reader and this reading.

## 5. What has no blind reconstruction

- Paper, Theorem 1.5 and Lemma 3.3: the removal of the exceptional set of f (Theorem R of the sheet) with √(ab) in place of ab. New in the integration.
- Paper, Corollary 1.3 (b): the border case.
- Paper, Remark 6.3: a wave packet shows that M ≥ (π/4)ab is not enough in Theorem C.

Both paper auditors derived them again on 30 December 2026: VALID (`AUDIT_paper_1.md` and `AUDIT_paper_2.md` of the paper). So each of them has three readers.

## 6. Evidence that is not part of the proofs

The auditor tested the corner step and the dense step in a finite Fourier model (`n130_B_audit_code/`); there was no contradiction, and the model loses only constant factors. Lemma 3.3 of the paper was tested in the same way. All known examples have (1+A_f(M))(1+B_f(M)) ≥ cM. So no example shows that log²M is sharp.

## 7. Novelty and credit

Web searches on 29 and 30 December 2026 found no quantitative theorem with both conditions on half-lines except the results of this project. New as far as we can tell: Theorems B and C, Corollary D. To be credited: the question, the theorem on sets of finite measure and the one-sided multiplier (Nazarov 1993, Section 2.5); the corona theorem (Carleson; for infinitely many functions Rosenblum, Tolokonnikov, Uchiyama, Trent); the single steps are those of `targets/one-sided-distribution-4`.

## 8. Status of N130

Proposed: **partial**, unchanged. Questions (a), (b), (c) are open.

Written by the integrator, 30 December 2026, 01:08 PT.
