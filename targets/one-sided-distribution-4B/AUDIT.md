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

**Readers.** The hostile auditor and the integrator are the same reader. So there are two independent readers of the claims, not three: the auditor (= integrator) and the blind reader. (State of 01:08 PT; two more readers since then, see Section 9.) The auditor did not open the blind report before the end of the audit. The blind reader saw only `blind_statements_B.md` and his own earlier report on Theorem U (`targets/one-sided-distribution-4/blind_reconstruction_U.md`). The two paper auditors should be new readers.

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

*(Note of 30 December 2026, 10:06 PT: the question of critical dense chains in Section 9 of `constructor_B.md` is answered for exceptional sets without clusters: such chains do not exist if the pieces have mutual distances at least M^{−ε(K)}. For these sets the loss does not add up over the dyadic scales. `../one-sided-distribution-5/AUDIT.md`.)*

*(Second note of 30 December 2026, 11:20 PT: clusters are harmless, too, except at critical distances, δM < |x||x−y| < M³. For all large M critical chains must have such pairs with |x| ≥ exp(M^t), for every t < 1/2. Same file, Section 8.)*

*(Third note of 30 December 2026, 11:37 PT: critical pairs at few scales are harmless, too. For all large M critical chains must have critical pairs at no less than M^s different dyadic scales, for every s < 1/4. Same file, Section 9.)*

Written by the integrator, 30 December 2026, 01:08 PT.

## 9. Second hostile audit and second blind reconstruction (added 30 December 2026, 03:58 PT)

Sections 1 to 8 are the record of 01:08 PT.

| Check | File, md5 | Theorem C | Theorem B | Corollary D |
|---|---|---|---|---|
| Second hostile audit, 30 December, 03:04 to 03:29 PT | `audit_hostile_B_second.md`, md5 `2379113078f05be95ad73880b39843bc` | **VALID** | **VALID**, both forms | **VALID** |
| Second blind reconstruction, 30 December, from 03:05 PT on; the hint was not read | `blind_reconstruction_B_second.md`, md5 `b0a2cc04491ed06add91615d4ed32637` | **PROVED** in a stronger form: all A₀, B₀ ≥ 0, intervals of length 2a, 2b, ‖g‖ ≤ 1, C₁ = 1770 | **PROVED**, both forms, c_* = 1/(16·1770²), C_* = 5·1770 | **PROVED** |

**Readers.** Theorems B and C and Corollary D now have four readers: two hostile auditors and two blind readers. The two auditors of the paper come in addition.

**Independence of the second blind reader.** The report says in Section 0, word by word:

> The sheet problems/N130-*/problem.tex. WARNING ABOUT INDEPENDENCE: on this branch the sheet contains, besides the statement and the previous results, a section "Our progress" with a page of main ideas of the proof of Theorem C (corners, induction over corners, one-sided combinations of translates glued by the corona theorem, the cut at points of small density) and an outline of "C implies B" and of the proof of D. I read this section together with the rest of the sheet before I noticed it. So this is a reconstruction of complete proofs from a published outline of ideas, not a reconstruction from the bare statements. Nothing else about the problem was opened.

and in Section 1:

> Level 1: no "level 2 request" was sent and the hint line was not read. But see the warning in Section 0: the outline of ideas in the sheet was known to me.

According to the end of his report, the following is not in the outline: all estimates and constants, the duality form of the cut, and Section 9 (gluing without the corona theorem). The second hostile auditor had read the same outline, too, and says that his verdict does not use it. Neither of the two opened another report on this target before the end of the check.

**Object of the second audit.** A later text of the constructor, `n130_4B_audit_version.md`, md5 `49726a9a8794435c8b5a3f5fbac7e218` (not in this folder). Compared again line by line for this record: apart from the notes, Sections 1 to 8 agree with `constructor_B.md`, except for the remark after Corollary D; Sections 9 and 10 differ in parts. So the verdict applies to the file in this folder. In the later text this remark says more: if E is contained in the union of K components of 𝒰(E) and a set of measure at most a₁, and Σ in the union of K′ components of 𝒰(Σ) and a set of measure at most b₁, then Theorem C holds with M′ = M exp(−C(1+K+K′+√(a₁b₁))), as long as this number is at least C(1+ab). It has one proof and one reader (the second auditor, with his correction 7.2). It is not on the sheet and not in the paper.

**Points of the second audit** (none is fatal, none concerns a statement or the logic)

| Point | Content | State |
|---|---|---|
| 7.1 (recommended) | A self-contained proof of the corona theorem that is used. The theorem quoted in (2.6) of `constructor_B.md` (Trent 2002, Theorem A) is for finitely many functions in the disc | **The paper has the exact statement and a printed reference:** Theorem 2.4 of `paper/one-sided-uncertainty-square-root`, for a continuum of functions in the half-plane, is derived there completely from the theorem for sequences in Treil and Wick, arXiv:1208.3410, (1.1). That text was opened again for this record: infinitely many functions, δ ≤ 1/2, bound Cδ⁻² log(1/δ), unit disc. Note 4 in `constructor_B.md` says the same in short form. So nothing has to be added. A self-contained proof (Proposition Q, bound 18δ⁻⁴, any number of functions) is in 5.1 of the second audit, and the changes of the constants in Proposition 5 that it needs are in 7.1; both were read again for this record, no gap |
| 7.2 (cosmetic) | Remark after Corollary D: "is the union of" has to be "is contained in the union of" | corrected text in 7.2; it applies also to the remark in `constructor_B.md`. The remark is not on the sheet and not in the paper |
| 7.3 (cosmetic) | Section 9, first item: the bound is for (1+\|E\|)(1+\|Σ\|), not for the product of the measures, which is 0 if one of the sets is empty | applies to `constructor_B.md`; sheet and paper have the right form |
| 7.4, 7.5 (cosmetic) | ‖g‖ ≤ 1 in Theorem C; a shorter proof of Proposition 7 with one function v | sheet and paper have both |
| 7.6 (cosmetic) | Rosenblum and Tolokonnikov have the bound Cδ⁻⁴ | Note 3 in `constructor_B.md`; sheet and paper |
| Section 8 | The form of Theorem C on the sheet (all A₀, B₀ ≥ 0, intervals of length 17a, 17b) is not in the audited text | checked separately by the second auditor: true. It is contained in the form that the second blind reader proves |

**A second proof of the gluing step.** Section 9 of the second blind report proves it without the corona theorem, with Green's formula in the quarter-plane. One proof, no other reader; nothing depends on it.

**Examples.** The second auditor looked for a counterexample among the known functions and with a program that varies the sets E and Σ (`n130_4B_audit_hostile_code/`; in `checks.py` only spaces at the matrix products were added). He found none, and in all examples (1+A(M))(1+B(M)) is at least of the order M. This does not say whether log² M is sharp.

**Status.** N130 stays **partial**. According to Section 10 of the second audit none of the questions (a), (b), (c) is answered as it stands.
