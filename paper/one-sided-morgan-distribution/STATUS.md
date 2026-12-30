Curated by Paata Ivanisvili

# Status — paper/one-sided-morgan-distribution

**Status: FINAL.** Revision 2 (9 December 2026) was confirmed by both paper auditors; see "Revision 2" below.

**29 December 2026, 23:38 PT: note on two half-lines.** Section 1.2: a uniqueness theorem with both conditions in distribution on the half-line only, for doubly exponential decay, is in the new paper `paper/one-sided-uncertainty-distribution` (final since 30 December 2026). Questions (a), (b), (c) are still open. One reference added; no theorem and no proof changed. `main.tex` md5 99b7c90345152999b88f2e6361c0bc35 (before: 26e6e1d1cc39d532f98eec12883ca8fc).

**29 December 2026, 18:40 PT: the logarithm in Nazarov's Theorem 2.4 can be removed.** Section 1.3, "Semi-one-sided case": the sentence "Whether the logarithm can be removed is problem N134 of this collection, on which the project's own paper [SOS] gives a partial answer." is replaced by "The logarithm can be removed [SHARP, Theorem C] (problem N134 of this collection); for special cases with explicit constants see [SOS]." New reference [SHARP] (`paper/semi-one-sided-sharp`). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `26e6e1d1cc39d532f98eec12883ca8fc`, `main.pdf` md5 `343dcd05663ce1b7e1c9209a72f936a1`, 20 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `013dfbcbf096ae40d37410e358c513a6`, `main.pdf` md5 `c6ff06c8403c1f4167d198107d8fd0e3`. Other md5 sums in this file are older.

**22 December 2026, 19:35 PT: a note on the best constant.** Section 9, item "Constants": every constant with the property in (a) is at least 4π², and 4π² is the best constant if one of the two conditions is replaced by a condition on the L² tail (`paper/distributional-uncertainty-tail`, Corollary 4(i), (iv)). The statement of Section 1 that every admissible constant exceeds 2π stays true. The acknowledgment is the current standard sentence. New reference [SOU]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `013dfbcbf096ae40d37410e358c513a6`, `main.pdf` md5 `c6ff06c8403c1f4167d198107d8fd0e3`, 20 pages. The text before (commit 807d3bcb): `main.tex` md5 `bfd7969f88fe8d3f71aaca20f9e0b388`, `main.pdf` md5 `0fc7e21a81e114004f6b5b6580180c04`. Other md5 sums in this file are older.

*Record of revision 1:* **revision 1 of version 1, written 2026-12-10; the confirmation round mentioned below is finished.** Version 1 passed two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`), both PASS WITH FIXES with no theorem changed. Revision 1 applies all required fixes of both audits, merged where they overlap, following the coordinator's rulings. It also applies most of the optional suggestions (R4).

## Revision 1

### R1. Files and inputs

| file | md5 | size |
|---|---|---|
| `main.tex` | `e9de86bb97d9b56cd4400b5bc819318c` | 98 962 bytes, 773 lines |
| `main.pdf` | `c8cdcbd87fcabbae3d2e3f26f8f48030` | 20 pages, 777 740 bytes |
| `code/` | 32 files (16 programs, 16 outputs) | 124 020 bytes in total, largest file 8.4 KB |

Version 1 was `main.tex` `c351c37e8c362a52cb99a54e1b48777b` (93 931 bytes) and `main.pdf` `e7927867638357ded574d92a8b932988` (19 pages). Copies of the version-1 `main.tex` and `STATUS.md` were kept in `/tmp` only.

| input of the revision | md5 |
|---|---|
| `AUDIT_paper_1.md` (required F1–F12, suggestions S1–S14) | `6e699b567c186f72b75e290e30d1509e` |
| `AUDIT_paper_2.md` (required F1–F12, suggestions S1–S10, five decisions) | `1cfe1f4e83c45cbbe287de2c15fd1957` |
| the coordinator's rulings (in the revision brief) | — |
| Demange, Mém. Soc. Math. Fr. 119, pp. 24–27 of §1.6: open-access PDF of the memoir, a third-party file kept in `/tmp` (same md5 as in `AUDIT_paper_1.md`) | `66866d4a4a7569e26050db7f5221f62c` |
| Bonami–Demange survey [BD], §7: open-access PDF of the journal (read online, not stored) | — |
| Havin's survey [Hv], §2.2, reread for suggestion A1-S3 (online, not stored) | — |
| `data/pdf/arch_paper.tex`: lines 2140, 2142, 2158–2159, 2196, 2223, 2226 and 2228 rechecked, and reference [9] there is Morgan's paper | `347f6f8b717c4c5e0c658726c2e49bb3` |
| `targets/one-sided-distribution-uncertainty/blind_reconstruction_A.md`, Lemma A, consulted for suggestion A2-S7 (read only) | `e285f16a2e670fb7aedc0589478c85eb` |

### R2. Build report

- Fresh scratch directory `/tmp/osdu_r1_build_liBm`; pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian).
- Four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`: all four exit 0.
- Final log: no errors and no LaTeX or package warnings. In particular there are no undefined references or citations, no overfull or underfull boxes and no rerun request.
- `pdftotext main.pdf - | grep -c '??'` → 0.
- `pdfinfo`: 20 pages; Title "A sharp one-sided Morgan theorem with one condition in distribution"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- Only `main.pdf` was copied back. `main.tex` in the repository is byte-identical to the built copy (checked with `cmp`).
- The packages are unchanged from version 1.
- Pages 3, 4, 12, 14, 17 and 19 were rendered and inspected. In the table of §10 the two new program names break after an underscore; there is no other layout issue.
- The page count grew from 19 to 20, because of the additions in §1.3, Remark 5.2 and §8 item 7.
- `main.tex`, the PDF text, `STATUS.md` and `code/` were scanned for company names, tool names and e-mail addresses. The only hit is the prescribed acknowledgment sentence in `main.tex`.

### R3. Required fixes → changes

A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`; line numbers are those of version 1. A script that extracts every fenced Old block of both audits and searches for it in `main.tex` confirms that no Old string of a required fix remains. Four Old strings of suggestions remain (A2 S2, S3, S4 and S7), as intended, because those suggestions insert text next to them.

| required fix | change in Revision 1 |
|---|---|
| A1 F1 = A2 F7 (l. 605) | The proof of Proposition 7.2 now reads "Theorem~\ref{thm:Mgen} gives h ≡ 0". This is Theorem 4.3, whose hypothesis is (H1). |
| A1 F2 + A2 F6 (l. 561) | The closing sentence of Example 6.3, merged from both audits: f_X is in the setting of Theorem M itself (its time side is bounded pointwise by (3/2)φ), and it is consistent with Theorem M. Hypothesis (i) holds with B = π, and for fixed X a distribution majorant C_X e^{−B′t²} on ℝ₋ exists exactly when B′ < π, so √(BB′) < π = b₂(2). A parenthesis, taken from A1's justification, gives the reason: for large t the exceptional set at that level is an interval of length X + t√(B′/π) + o(1). |
| A1 F3 (a–c) + A2 F2 (l. 116) | §1.3, "Pointwise one-sided decay", now cites [N93, §2.3, l. 2140–2159], l. 2196–2228, and "l. 2223 and 2226 print (sin π/2)^q". A1 F3a proposed 2142–2159 and A2 S3 proposed 2140–2159. The range 2140–2159 is used because the new attribution note cites l. 2140. |
| A1 F4 = A2 F1 (l. 73) | The translation now reads "I have not been able to obtain a good analogue for decay in distribution here." This is A1's wording; A2's "I do not succeed in obtaining" has the same sense. |
| A1 F5 (l. 67) | "In [N92] Nazarov announced, with proofs in [N93], a uniqueness theorem …". |
| A1 F6, with A2 S8 (l. 118) | Dzhrbashyan's remark now says "on the half-line (0,+∞), in which case Φ is analytic only in the upper half-plane". A new sentence adds that the liminf condition is unchanged under u ↦ −u, so the reflection t ↦ −t gives the statement on (−∞,0). |
| A1 F7a = A2 F4 (l. 495 and l. 171) | Remark 5.2 is now a neutral statement of fact, as ruled. Its content: (1) Demange's Theorem 1.6.5 is stated for 1 < p < 2, and for d = 1 its hypotheses (1.32) involve χ₊ and B = 2πa^p/p, B′ = 2πb^{p′}/p′; the misprint \|x₁\| for \|ξ₁\| in the second condition is noted. (2) Demange uses the same Fourier normalization, so the threshold corresponds to ab = sin(π/p). (3) After x ↦ −x, a function of Theorem 1.3 at the threshold satisfies (1.32), because bounded functions are tempered; so it is a nonzero solution in the critical case of the remark quoted in §1.3. (4) The function of [N93] that Demange describes gives solutions for every ab < sin(π/p), by his Lemma 1.6.6. The ‡ marker is kept. In §1.5, "What we could access" now lists §1.6 of Demange's memoir (pp. 24–27) and §7 of [BD]. "For Theorem 1.3 we make no novelty claim" is kept, as ruled. |
| A1 F7b = A2 F5 (l. 669) | §9 item 6 is deleted, so §9 has five items. |
| A1 F8 = A2 F12 (l. 655) | §8 item 8 now reads "3.2005, 2.4391, 2, 1.7069, 1.4850, 1.2929 for p = 1.25, 1.5, 2, 3, 5, 10"; h1 prints all six. |
| A1 F9 / A2 F8 (l. 654), with the ruling | §8 item 7 is rewritten. It names f (μ = 1, the inverse Fourier transform of E) and gives 471.506, 31.739 and 9.806 at x = −3. The twelve values of log\|f₁\| + B_*\|x\|^p at x = −0.5, −1, −2, −3 lie between −5.29 and −0.28. The values come from a1b, which agrees with a1 at the points where both were computed. A sentence says that r2's quadrature along the horizontal line through the saddle point has not converged for q < 2 and \|x\| ≥ 1: at x = −3 it prints 471.505 and 31.738, and −5.064 instead of −5.283 for q = 1.25, and its ratio to the saddle-point prediction varies between 0.846 and 1.244. a1 and a1b, with their outputs, were copied into `code/` (R5). §10 now has two new table rows, "four sources" and a1's run time. The ruling supersedes A1's F9 variant, which kept only program values. |
| A1 F10 (l. 656) | §8 item 9: the bound in (ii) holds on the grid of `check_theorem_M_constants` (δ = 1/2, X ∈ {5, 50, 300}, five levels s), where the largest ratio is 0.9753; the factor 3 cannot be lowered. |
| A1 F11 (l. 657) | §8 item 10: "the exact minimum of ∫_J\|q\|² over c₁,…,c_n, divided by the same bound, is at least 13.08, 4.23, 2.44, 1.95, 1.64". |
| A1 F12 = A2 F11 (l. 708, 735, 744) | DOIs added: [BDJ] 10.4171/RMI/337; [In] 10.1007/BF01180426, with "no. 1"; [LL] 10.1090/gsm/014. |
| A2 F3 (l. 167, 440, 448) | Corollaries 4.8 and 4.9 carry † in their headers. In §1.5 they are removed from "Checked by both passes" and added to the † list. |
| A2 F9 = A1 S11 (l. 659) | §8 item 12: "stays bounded as R grows from 50 to 3200 (1.53 to 1.99 at the base point i/2, 6.08 to 7.92 at 2i, 26.6 to 35.8 at 10i)". |
| A2 F10 (l. 706) | [BD] now reads Collect. Math. **57** (2006), Vol. Extra, 1–36. |
| Ruling on attribution (A2 decision 1, S10 and S4) | Neutral wording replaces the possessive attributions, in eight places: (1) the abstract: "which is the constant of the one-sided Morgan theorem"; (2) §1.3: "The one-sided Morgan theorem, in the form of [N93, …]"; (3) §1.4 and §5: "the sharpness part of the one-sided Morgan theorem [N93, l. 2158–2159]"; (4) §5: "the construction of [N93, l. 2296–2331]" instead of "Nazarov's construction"; (5) the title of Remark 4.7: "relation to the one-sided Morgan theorem"; (6) §8 item 6: "The extremal function of [N93, l. 2256–2331]"; (7) §9 item 5: "the sector version of the one-sided Morgan theorem"; (8) the §10 table: "the extremal function of [N93]". The attribution note added in §1.3 reads: "On attribution: [N93, l. 2140] attributes the whole theorem, including its one-sided part, to Morgan [Mor], whereas Demange [Dem, §1.6] and the survey [BD, §7] attribute the one-sided version to Nazarov [N93]." The title, the keywords, "Morgan form", the quotations and the bibliographic titles are unchanged, since there "Morgan" is a name. |
| Ruling on inaccessible literature | §1.5, "Novelty", adds: "This assessment has a gap: we could not consult Havin–Jöricke [HJ, pp. 128–137] or Lectures 24–25 of Levin's book [Le] (see the next paragraph)." |
| Ruling on software names (A1 decision 4, A2 decision 4) | Kept in §10. |

### R4. Optional suggestions

| suggestion | status | reason, or place |
|---|---|---|
| A1 S1 | applied | Step 7 now reads "for all U ≥ r₂^q". Here (4.5) holds for U ≥ 2 and (4.6) for R ≥ r₂, and r₂^q ≥ 2. |
| A1 S2 | applied | §1.5: the identification "was made by the hostile audit only (†), and the first audit of this paper re-derived it independently from Dzhrbashyan's condition and Lemma R". This is merged with A2 S5. |
| A1 S3 | applied | The Havin quotation is extended verbatim: "(that is those (M,N) for which f = 0 follows from the inequalities in (19) if both (or one) of them are fulfilled only on the ray (0,+∞))". The wording was checked against the online text of the survey, and the paper says what (19) is. |
| A1 S4 | applied | Merged with A2 S3: "For 1 < p < 2, Demange … along the positive half-line …; both conditions are local and not invariant under rearrangement". |
| A1 S5 | applied | "says, for p ≥ 2 and f in the Schwartz class, that …". |
| A1 S6 | applied | "[i.e. Corollary 2.3]" is inserted in the [N93] quotation of §1.1. |
| A1 S7 = A2 S1 | applied | Example 6.3(ii) now ends "…, and since Ψ(t) < 2 for every t > 0, this covers all t > 0." |
| A1 S8 | skipped | δ/2 is correct and is what (iii) uses. The bound 3δ/4 would change the constants of (iii) without changing any conclusion, and §8 item 9 already reports the ratio 1.5. |
| A1 S9 | applied | Before the items of Example 6.3 a note says that §6 assumes ‖f‖₂ = 1 and that f_X is not normalized. The reason given is that ½ ≤ ‖f_X‖₂/‖φ‖₂ ≤ 3/2 and that κ depends only on Σ, L and λ, so the conclusions of (iii) are unchanged by normalization. |
| A1 S10 = A2 S9 | applied | §10 gives h5's run time as "between 30 and 70 seconds, depending on the machine". |
| A1 S11 | applied | Same as A2 F9. |
| A1 S12 | applied | [Hv] is moved before [HJ] and [HW]. By the same rule, [Ben] is moved before [BD] and [BDJ]. |
| A1 S13 | applied | The abstract now says "follows in substance from". |
| A1 S14 | skipped | The sentence already restricts "at least 1.39" to h6's 720 configurations. The optimized value 1.363 comes from a program of paper audit 1 that is not in `code/`. |
| A2 S2 | applied | "The emphasis is ours." The Russian original quoted in §1.1 has no emphasis. |
| A2 S3 | applied | Merged with A1 F3a and A1 S4. |
| A2 S4 | applied | As ruled; the wording is given in R3. The writer read both attributions. Demange, p. 25: "Nazarov gave in [23] an interesting analogue of Theorem 1.1.6, which can be called a one-sided uncertainty principle". [BD] §7: "Previous one-sided versions of Morgan's Theorem are due to Nazarov [33]". In both, the cited item is [N93]. |
| A2 S5 | applied | Merged with A1 S2. |
| A2 S6 | applied | Remark 4.6 now gives J_s = √π Γ(s/2+1)/Γ(s/2+3/2), checked against ∫₀^π sinⁿ = √π Γ((n+1)/2)/Γ(n/2+1). |
| A2 S7 | applied, with a qualification | Lemma 2.1 is added to "Checked by both passes" with the qualification "(in the blind reconstruction with a weaker constant in (ii))". The blind reconstruction's Lemma A has the same kernels and the bounds (i) and (iii). Its arc bound is Q_R ≤ (32y₀/(πR)) sin ψ for R ≥ 2y₀, against 8 sin τ/(3πU) in (ii). |
| A2 S8 | applied | In the form of A1 F6, which names (0,+∞) and adds the reflection. |
| A2 S10 | applied | As ruled; this is the abstract change in R3. |

### R5. Files copied into `code/` (paper audit 2)

The files were copied with `cp -p` from `code_audit2/`, which was not modified. The stored outputs of the audit were copied, not the reruns.

| file | md5 | origin |
|---|---|---|
| `a1_threshold_direct_quadrature.py` | `a795313874facf5261e1af11e6ce933b` | paper audit 2 |
| `a1_threshold_direct_quadrature_output.txt` | `292dfbb34053fedfa3d2f60b24ec0a28` | paper audit 2 (stored output) |
| `a1b_threshold_steepest_descent.py` | `88ec43c8dbca0e91aa3676677ecf858b` | paper audit 2 |
| `a1b_threshold_steepest_descent_output.txt` | `cde6472d4597765ebefd2cf79566f691` | paper audit 2 (stored output) |

Both programs were rerun from copies in `/tmp/osdu_r1_rerun_tMR8`:
- a1b took about 7 s, and its output is byte-identical to the stored one.
- a1 took about 51 s, and its output is identical except for one printed running time ("[35.0s]" against "[34.9s]", on the line q = 1.25, x = −1).

Every value quoted in §8 item 7 was checked against these outputs; the r2 values were checked against `r2_extremal_output.txt`. The four files contain no names and no e-mail addresses.

### R6. Further changes made by the writer

- §1.5, the (‡) marker: it now reads "added in this write-up; neither verification pass saw them". Version 1 said "checked only by its writer", which stopped being true after the paper audits.
- §1.5, a new sentence: "Two independent audits of the first version of this paper re-derived every proof, including those of the statements marked (†), (∗) and (‡), reran the programs, and found no error that changes a theorem; the corrections they asked for are incorporated here."
- §1.3: a cross-reference "(Remark 5.2)" after "which is b₂(p) in our normalization".
- §10: a note that the output of a1b calls item 7 of §8 "item 6". The r2 row of the table says "(not converged for q < 2, \|x\| ≥ 1)" [corrected in Revision 2: q = 1.25, \|x\| ≥ 1 and q = 1.5, \|x\| ≥ 1.5].

### R7. Items for the confirmation round

1. **Remark 5.2 (‡)** has new wording. Please check three things:
   - the hypotheses as transcribed from (1.32), including the note that the second condition is printed with \|x₁\| for \|ξ₁\|;
   - the identity B^{1/p}B′^{1/p′} = 2πab/(p^{1/p}p′^{1/p′});
   - the last sentence. Demange writes "this example gives a solution for any ab < sin(π/p)", which the paper renders as "gives solutions for every ab < sin(π/p) by [Dem, Lemma 1.6.6]".
2. **Attribution note (§1.3).** A2 places Demange's attribution on p. 24. In the copy read here (md5 in R1) it is on p. 25. The paper cites [Dem, §1.6] and [BD, §7] without page numbers.
3. **Line range in §1.3.** "l. 2140–2159" merges A1 F3a (2142–2159) and A2 S3 (2140–2159).
4. **§8 item 7.** The values are sourced as ruled. At q = 1.5, x = −1, r2 agrees with a1b to the printed digits (−1.1444) [Revision 2: this is genuine convergence, error estimate ~4·10⁻³³, both paper audits]. The statement "has not converged for q < 2 and \|x\| ≥ 1" rests on the quadrature's own error estimates (A2 §2.3: 7.2·10⁻² at q = 1.5, x = −2, and 2.8·10⁻¹ at q = 1.25, x = −1).
5. **§1.5.** Please confirm that the new sentence about the two paper audits describes your audits correctly.
6. **Example 6.3.** Two additions were checked by the writer only: the parenthesis about the interval of length X + t√(B′/π) + o(1), and the normalization note (A1 S9).
7. **Havin quotation.** The extension (A1 S3) was checked against an online copy of the survey, which is not stored.
8. **Lemma 2.1** is now in the "both passes" list, with the qualification of A2 S7 described in R4.
9. **Item numbering.** A2 calls the threshold item of §8 "item 6"; it is item 7 (A2's F12 refers to item 8 correctly). The output of a1b also says "item 6", and §10 notes this.

### R8. Corrections to the version-1 record below

- §5: version 1 said that the ratios for p = 3, 5, 10 were recomputed by the writer with a direct quadrature that is not in `code/`. This was false: `h1_kernel_and_constants.py` prints them (output lines 46–48). Corrected in place (A1 F8, A2 F12).
- §5: the run time of h5 was ≈ 66 s on the writer's machine and 31 s on the audits' machines. §10 now says "between 30 and 70 seconds".
- Header table: "172 KB in total" was the disk usage of `code/`. The 28 version-1 files have 109 439 bytes.
- §7: items 2, 5 and 9 are settled, and items 4, 6 and 8 were rechecked by both audits. Each item is marked in place.
- §1, §2 (rows F2 and F5) and §3: updated where Revision 1 changed the text, and marked "[Revision 1]".

---

# Version 1 record (written 2026-12-10; corrected where marked)

| file | md5 | size |
|---|---|---|
| `main.tex` (version 1) | `c351c37e8c362a52cb99a54e1b48777b` | 93 931 bytes |
| `main.pdf` (version 1) | `e7927867638357ded574d92a8b932988` | 19 pages, 767 585 bytes |
| `code/` (version 1) | 28 files (14 programs, 14 outputs), see the code table | 109 439 bytes in total (172 KB disk usage), largest file 8.4 KB [Revision 1: byte count added] |

- Title: *A sharp one-sided Morgan theorem with one condition in distribution* (amsart).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- The acknowledgment is the one sentence prescribed by the brief; it appears only in `main.tex`, as the last section before the bibliography.
- Subject: problem N130 (P004-Q6 / P005-Q6), the one-sided uncertainty principle for decay in distribution.
- Status of N130 as presented: PARTIAL (modest). The doubly distributional problem (a)–(c) and the localization lemma (LOC) remain OPEN. The paper says so in the abstract, in §1.2 (bold sentence after Problem 1.2), in §1.4 ("What remains open"), in §7 (Statements (LOC) and (LOC′) are labelled "open"), and in §9.

## 1. Agreement with the coordinator's verdict (`AUDIT.md`, l. 49–59)

| verdict item | place in the paper |
|---|---|
| Theorem M, every p ∈ (1,∞); one condition pointwise or as an L¹ tail, the other in distribution | Theorem M (§1.4); Theorem 4.3 (weaker hypothesis (H1)) with Lemma 4.2 |
| symmetric with f and f̂ exchanged | Corollary 1.4, proved after Remark 4.7 |
| constant sharp: nonzero examples, pointwise on both sides, for every B^{1/p}B′^{1/p′} ≤ b₂(p) | Theorem 1.3, §5 (Lemma 5.1); Proposition 3.1(ii) |
| order-level form | Corollary 4.8 (and Corollary 4.9, polynomial exceptional sets) |
| doubly distributional case with K-localized exceptional sets around finitely many centres, constant K·b₂(p) | Definition 7.1, Corollary 1.5 (proof in §7) |
| every admissible constant in the e^{Cab} form exceeds 2π | Proposition 3.1(i) |
| degenerate cases: vanishing on a left half-line; one-sided H² characterization | Propositions 3.2 and 3.3, Remark 3.4 |
| Theorem M with the sharp constant NEW AS FAR AS WE CAN TELL; non-sharp version known in substance (Dzhrbashyan 1957 + layer cake) | §1.5 "Novelty"; §1.3 "Integral conditions and Carleman's formula"; Remark 4.6 |
| N130 → PARTIAL (modest) | abstract ("partial answer"); §1.4 |
| Open: (a)–(c) without localization; (LOC) | §1.2, §1.4, §7, §9 items 1–2 |

Single-scale construction (Proposition 6.1), Remark 6.2, (O1)–(O3), Example 6.3, (LOC′) with Proposition 7.2, the Ingham obstruction (Proposition 7.3) and the atom count (Remark 7.4) are presented as in the audited write-up, with the fixes below.

Markers in the paper: (†) checked by the hostile audit only; (∗) checked by the blind reconstruction only; (‡) added by the writer [Revision 1: the paper now says "added in this write-up; neither verification pass saw them", and §1.5 states that both paper audits re-derived every proof]; [heuristic] not proved. [Revision 1: Corollaries 4.8 and 4.9 now carry (†).]

## 2. Fixes applied (hostile audit, in version 1)

| finding (hostile audit) | where in the paper |
|---|---|
| **F1** (LOC′) needs f₁, f₂ ∈ L²(ℝ) supported in (−∞,0]; without it the split f₁ = −fχ_(0,∞), f₂ = f makes (LOC′) trivial and Prop. 4.2 would assert (b); replace the wrong third bullet by the majorant of f̂ from the hypothesis of (b) + Lemma R with w = 1/(1+ξ²), ψ = max{0, B′s^{p′} − log C₀}·1[s ≥ t₀] | §7: Statement (LOC′) (support hypothesis); the paragraph after it (why it is essential); proof of Proposition 7.2 (new argument; [Revision 1: it cites Theorem 4.3, A1 F1 = A2 F7]); §1.5 (first paragraph) |
| **F2** Example 3.3: r₀ = √(log(4/3)/π) ≈ 0.3026, X₀(δ); t₁ = (9 log 2/π)^{1/2} sentence; "for L ≥ 1/(2r₀)"; smaller L escape but e = I once E ⊃ (−2L,0) | Example 6.3, items (ii), (iii) and the closing sentence. In (ii) the union bound is stated for 0 < s < 2 instead of 0 < s < 1 as in the write-up, which proves the audit's remark (checked there numerically) that the majorant holds for all t > 0; the t₁ sentence was kept in version 1 [Revision 1: removed (A1 S7 = A2 S1), and the closing sentence replaced (A1 F2 + A2 F6)] |
| **F3** Ingham constant is (1/L)cot(π/(2L\|J\|))(1+Σ\|c_j\|²) ≥ \|J\|·c̃(L\|J\|), c̃(u) = cot(π/(2u))/u; "once ρ² < c̃(L\|J\|)"; gap bullets g < L heuristic | Proposition 7.3 (statement and full proof with the cosine weight); the paragraph on gaps g < L is labelled [heuristic] and says "if Σ contains intervals of length ≍ b" and "upper bound" |
| **F4** Remark 4.4: consequences only uniformly in positions and for near-side atoms; fixed configurations fail (φ(x)+φ(x+10)); far-side atoms reach √(BB′) = π; all consistent with (LOC), K = 1 | Remark 7.4 [heuristic]; the false claims ("a configuration with one far atom needs ≤ π/2", "only the centred Gaussian reaches π") are removed |
| **F5** (minor, collected): rename the localization exponent and the Gaussian; Remark 2.7 wording; Lemma 2.2(ii) "for r ≥ r₀"; Prop. 1.3(i) for arbitrary ψ; P005 caveat (row 2b); asymmetric kernel tests and stronger Lemma R tests | exponent ν in Corollary 4.9, Gaussian φ in Example 6.3 and Remark 7.4; Remark 4.5 (arc term exactly 0, ray and negative axis ±(log U − ½) + O(U⁻²)); Lemma 4.2(ii); Remark 3.4 (†); §1.3 (passage F → f only sketched, l. 2196–2228; misprint at l. 2223 and 2226 [Revision 1: version 1 had l. 2196–2227 and l. 2222, A1 F3 = A2 F2]); §8 items 1 and 3 report the asymmetric tests (h1) and the equality/sharpness tests (h2) |
| **F6** prior art: Dzhrbashyan 1957, Theorem 1 and the remark after its proof; Havin §2.2; Havin–Jöricke pp. 128–137; "this is Dzhrbashyan's threshold" | §1.3 "Integral conditions and Carleman's formula" (with a quotation from Havin §2.2); §1.5 "Novelty" and "What we could access"; Remark 4.6 (last sentence); bibliography [Dz] |
| **F7** Example 3.3 closing paragraph: keep the first two sentences, replace the rest by the [heuristic] paragraph (φ + Σ φ(X_j/2)φ(·+X_j), X_j = 2^j, constant slightly below π/5, [−2.24T, 0], "(O1) obstructs the route of Prop. 3.1, not the localization lemma") | Example 6.3, last two paragraphs; (O1) in §6.1 no longer identifies (O1) with a failure of (LOC) |
| Ingham constant (verdict item) | = F3, Proposition 7.3 |
| row 10 (ledger #10: "for L ≥ 1/(2r₀)"; #14 rephrased per F4) | Example 6.3(iii) and closing sentence; Remark 7.4 |
| §7 item 1 (novelty wording; check Havin–Jöricke and Levin) | §1.5 (modest new result, non-sharp version known in substance); access report in §1.5; §9 item 5 |
| §7 item 2 (optional log-integral strengthening) | Remark 4.4 (†), only as a remark: it states that Steps 1–5 do not use (H2) and that (H2) enters only in Step 6 |

Writer's corrections made while writing version 1 (not audit findings):
- In Remark 4.4 the sparse bumps change the log-integral up to R by o(log R), not by O(1): each bump costs O(1), and there are O(log log R) bumps below R.
- In Proposition 3.1(iii) the tail bounds need a, b ≥ max{1, t₀}.
- In Step 5 the null-set argument is stated for the inverse map ξ ↦ −|ξ|^q.
- The quoted line ranges of P005 are l. 2339–2344 and 2374–2378.
- In §8 two numbers are quoted exactly as the programs print them: 9.25·10⁻¹³ in item 1, and 0.3491, 0.7854, 2.4053, 2.9865, 3.1207 in item 11(d). Rounding them further would have been ambiguous.

## 3. Label map (write-ups → paper)

| construction write-up | paper |
|---|---|
| Lemma R | Lemma R (§2.2), applied form (2.2) |
| half-disc kernel (§2) | Lemma 2.1 |
| Prop. 1.1, 1.2, 1.3, 1.4 | Prop. 3.1, 3.2, 3.3 (+ Remark 3.4), 3.5 |
| Theorem 2.1 (Theorem M), Lemma 2.2, Lemma 2.3 | Theorem M / Theorem 4.3, Lemma 4.2, Lemma 4.1 |
| Cor. 2.4, 2.5 | Cor. 1.4, 4.8 |
| Cor. 2.6 (one centre at 0; polynomial localization) | Cor. 1.5 (case N = 1, y₁ = 0); Cor. 4.9 |
| Remarks 2.7, 2.8, 2.9 | Remarks 4.5, 4.6, 4.7 and §1.3 |
| Prop. 3.1, Remark 3.2, Example 3.3, (O1)–(O3) | Prop. 6.1, Remark 6.2, Example 6.3, §6.1 |
| Definition (§4), Prop. 4.1, Prop. 4.2 | Definition 7.1, Corollary 1.5 (proved in §7), Prop. 7.2 |
| Remark 4.3, Remark 4.4 | Prop. 7.3 with the heuristic paragraph after it, Remark 7.4 |
| hostile audit §3 (log-integral form) | Remark 4.4 |
| blind reconstruction: threshold construction (R2), Ingham (R6), Runge necessity | Theorem 1.3 / Lemma 5.1, Prop. 7.3, paragraph after Prop. 7.3 |
| (no write-up counterpart; added by the writer, ‡) | Remark 5.2 [Revision 1: no longer hedged; a neutral statement that the threshold functions for 1 < p < 2 satisfy Demange's hypotheses at ab = sin(π/p)] |

## 4. Sources read (version 1; for Revision 1 see R1)

| source | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/one-sided-distribution-uncertainty/AUDIT.md` | `4abf40cceba1f58f3d61fcb5c320c8e2` |
| `targets/one-sided-distribution-uncertainty/audit_hostile_A.md` | `36d7cc453546fa3786bc69dc177cf5b3` |
| `targets/one-sided-distribution-uncertainty/blind_reconstruction_A.md` | `e285f16a2e670fb7aedc0589478c85eb` |
| `targets/one-sided-distribution-uncertainty/blind_statements_A.md` | `175d8ca220fd4018a1211243e8fd7031` |
| `targets/one-sided-distribution-uncertainty/constructor_A.md` | `f7ea61fb1c91328ff54a8925e66893bf` |
| `targets/one-sided-distribution-uncertainty/NOTE.md` | `00c7e808011e1aa9323121da2bdf73e7` |
| `problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex` | `93c3dfa77c2d0351b3b74579023adee3` |
| `catalog/papers/P004.md` | `8cf288ab47f355132487254440a7bad5` |
| `catalog/papers/P005.md` | `dbde48c7f9c2db48191ce1b6363e4735` |
| `data/pdf/P004.txt` (OCR of the Russian original) | `5a59892bda8ea4c960c9b770137ed325` |
| `data/pdf/P004_hi-5.png` (page image of p. 121, used to check the Russian quotation) | `3c4f8859755c1c7f7a665b12281ed15e` |
| `data/pdf/arch_paper.tex` (archived English file of P005, quoted by line number) | `347f6f8b717c4c5e0c658726c2e49bb3` |
| `paper/semi-one-sided/main.tex` (format, bibliography style) | `5082bc3013f94738230855b9a402ee97` |
| `paper/uncentered-maximal-dimension/main.tex` (format) | `512dbe8c52cf0969084da84646d5708d` |
| Dzhrbashyan 1957, scanned copy from the Pan-Armenian Digital Library (third-party file, kept in `/tmp`, not copied into the repository) | `302a718a89e0a0053eb3229523e90eab` |
| Havin's survey §2.2 and the publisher's pages of Havin–Jöricke and Levin (read online, not stored) | — |

## 5. Code

All programs in `code/` are byte-identical copies of the originals. The outputs of the version-1 programs are outputs of reruns made for this paper from copies in `/tmp` (Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0). [Revision 1: the two outputs of paper audit 2 are its stored outputs; see R5.]

The construction and hostile-audit folders contain no stored outputs; the reruns reproduce the numbers quoted in `constructor_A.md` §5 and in `audit_hostile_A.md`. The five blind-reconstruction outputs are byte-identical to the stored `.out` files.

Every computed value quoted in §8 of the paper was checked against the rerun output named there, at the quoted precision. There are about 85 such values; the other numbers in §8 are input parameters of the programs. The qualitative statements of §8 were checked as well: bounds attained, monotonicity, "holds for all t ∈ (0,12]", and agreement with b₂(p).

[Revision 1, corrected; A1 F8, A2 F12.] The ratios 1.7069, 1.4850, 1.2929 (p = 3, 5, 10) of §8 item 8 are printed by `h1_kernel_and_constants.py` (output lines 46–48). Version 1 wrongly said that the writer had recomputed them with a direct quadrature not in `code/`. Remark 4.6 quotes them as 1.71, 1.49, 1.29.

| program | md5 | origin | output (md5) | runtime | used in |
|---|---|---|---|---|---|
| `check_halfdisc_kernel.py` | `21992634b5d16126efe3e6804d768133` | construction | `0bfd0e78c57a90205fbcbb03fab5c50a` | < 10 s | Lemma 2.1 |
| `check_theorem_M_constants.py` | `c810665100669e7cb750de7932298998` | construction | `cb12ad5fc9e94460882249e0f9b723a7` | < 10 s | Lemma 4.1, Step 6, Remark 4.5, Lemma R, Example 6.3(ii) |
| `h1_kernel_and_constants.py` | `db4d4a60a03ba4beb5f8e20a4f5e6860` | hostile audit | `d2a1056a4a6c32c620ffe735991ebc46` | < 10 s | Lemma 2.1, Lemma 4.1, b₂, Remark 4.6, §8 item 8 (all six ratios) |
| `h2_lemma_R_adversarial.py` | `8bda3518d3a7a4c7484421813951985e` | hostile audit | `6ade36e0defeaf9563fcb77ebf601a7e` | < 10 s | Lemma R, Step 6 |
| `h3_theorem_M_chain.py` | `96570abbe66987a49eb7802a927d413c` | hostile audit | `cb386f178e3502477b51588e5604e909` | < 10 s | Steps 3–5 at p = 2 |
| `h4_morgan_extremal.py` | `9feb6c2b74d9351582e9f9898e8383b8` | hostile audit | `6e15ca72d6aa580f3d70e5074f80be2f` | ≈ 38 s (39 s on the machine of paper audit 1) | the extremal function of [N93], (2.3) |
| `h5_example_3_3.py` | `f244143be81ca318f6cb2fd22a9e4f6d` | hostile audit | `bfb4f1512ed7f0c3b61f91812e2ab7ca` | ≈ 66 s here, about 31 s on the machines of both paper audits [Revision 1] | Example 6.3 |
| `h6_ingham.py` | `37eb6769776ee4eb1bde87ff126c0403` | hostile audit | `62ba3699d4d20f91a4ad2777f406e114` | < 10 s | Proposition 7.3 |
| `h7_counterexample_attempts.py` | `7a5d32a7546421cba2ff45ea58c55ca4` | hostile audit | `05d41183fd69c43e20dbf5badc7af88d` | < 10 s | Remarks 4.4, 7.4; Example 6.3 (last paragraph) |
| `lemma_r_and_spread.py` | `0035a2d13d786ab3105f13c138491288` | blind reconstruction | `bc4fc7dbd983987362d5a24a72e2034a` | < 10 s | Lemma R, Poisson–Jensen identity, spread-out bumps |
| `r1_harmonic_measure.py` | `da633ad51b201d1f93473cbdb76136c1` | blind reconstruction | `d7c80204c54af7b84473c4ce16f98f39` | < 10 s | Lemma 2.1, log R asymptotics |
| `r1_kernel_symbolic.py` | `0f0b5862509331e2cd6a1272dd5736e4` | blind reconstruction | `30342f0773177657352db582a3a71422` | < 10 s | Lemma 2.1 (symbolic) |
| `r2_extremal.py` | `e192ecb16d4a75943ac7aae80abf9135` | blind reconstruction | `168fe0586409c942efcdfd4176a1792f` | < 10 s | Theorem 1.3, Lemma 5.1 [Revision 1, corrected in Revision 2 to q = 1.25, \|x\| ≥ 1 and q = 1.5, \|x\| ≥ 1.5: its quadrature has not converged for q < 2, \|x\| ≥ 1; §8 item 7 quotes a1b] |
| `r6_ingham.py` | `a8327722f017fddfd8f2fa2436478c10` | blind reconstruction | `42caf901a42f9831a06e259ebd23c46d` | < 10 s | Proposition 7.3, necessity of L\|J\| > 1 |
| `a1_threshold_direct_quadrature.py` [Revision 1] | `a795313874facf5261e1af11e6ce933b` | paper audit 2 | `292dfbb34053fedfa3d2f60b24ec0a28` (stored) | ≈ 51 s | Theorem 1.3: f₁ by quadrature on the real axis, with error estimates |
| `a1b_threshold_steepest_descent.py` [Revision 1] | `88ec43c8dbca0e91aa3676677ecf858b` | paper audit 2 | `cde6472d4597765ebefd2cf79566f691` (stored) | ≈ 7 s | Theorem 1.3: f and f₁ along the steepest-descent contour; §8 item 7 |

Output files are named `<program>_output.txt`. Comments inside the programs use the numbering of the write-ups for which they were written (see the label map).

## 6. Build report (version 1)

- Fresh scratch directory `/tmp/osdu_v1b_7vfr`; pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian).
- Four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`: all four exit 0.
- Final log: no errors, no LaTeX or package warnings (in particular no undefined references or citations), no overfull or underfull boxes, no rerun request.
- `pdftotext main.pdf - | grep -c '??'` → 0.
- `pdfinfo`: 19 pages; Title and Author as above; Creator and Producer empty.
- Only `main.pdf` was copied back; `main.tex` in the repository is byte-identical to the built copy.
- Packages: amsart, fontenc (T2A, T1), inputenc, babel (russian, english), amsmath, amssymb, amsthm, array, geometry, hyperref.
- Scan of `main.tex`, `STATUS.md` and `code/` for company names, tool names and e-mail addresses: the only hit is the prescribed acknowledgment sentence in `main.tex`.

## 7. Items that version 1 flagged for the paper auditors (status after Revision 1 in brackets)

1. **Literature not accessible.** Havin–Jöricke pp. 128–137 and Levin, *Lectures on Entire Functions*, Lectures 24–25, could not be read; only the publisher's abstract of the Havin–Jöricke chapter (pp. 119–195) and Levin's table of contents were accessible. A sector version with the sharp constant could be there (§1.5, §9 item 5). [Still open. Revision 1 also states it in §1.5 "Novelty", as ruled.]
2. **Dzhrbashyan [Dz].** The writer read Theorem 1 (p. 9) and the remark after its proof (pp. 10–11) in the scan, partly through a poor OCR. The OCR puts the one-sided hypotheses on (0,+∞) (e.g. (15′), (24′)), while the hostile audit's F6 text writes (−∞,0); version 1 said only "a half-line". The identification of the half-plane constant of Remark 4.6 with the threshold of Dzhrbashyan's theorem combined with Lemma R is the hostile audit's (marked † in §1.5); the writer checked the statements, not that computation. The Russian title in the bibliography is from the scan's first page; the page range 7–24 from the scan's 18 pages. [Settled. Paper audit 1 read the remark: the half-line is (0,+∞), and Φ is analytic in the upper half-plane. The paper now says so and adds the reflection to (−∞,0) (A1 F6). Paper audit 1 also re-derived the half-plane threshold from Dzhrbashyan's condition (4) and Lemma R (A1 S2).]
3. **Single-pass results** (marked in the paper): (†) Proposition 3.5, Proposition 6.1, Remark 6.2, Example 6.3, Remark 4.6, Remark 4.4, Remark 3.4; (∗) Theorem 1.3 at the threshold for p ≠ 2 (§5, Lemma 5.1) and the necessity of L|J| > 1 (Runge, paragraph after Proposition 7.3). [Revision 1: Corollaries 4.8 and 4.9 were added to (†) (A2 F3). Both paper audits re-derived all of these.]
4. **Remark 4.4 (log-integral form).** The derivation in the paper (the two lower bounds for m_R, the choice R̃ = R^{1/(1−η)}, the dilation invariance and the case of an infinite integral) was expanded by the writer from the hostile audit's sketch; please recheck it line by line. [Rechecked line by line by both paper audits: correct.]
5. **Writer-only statements** (‡): in version 1, Remark 5.2 on Demange's critical case was hedged; please check it against Demange §1.6. Also writer-only: the union bound of Example 6.3(ii) for 0 < s < 2 (the write-up had 0 < s < 1), the rewritten proof of Proposition 7.2 (F1 merged into one argument), and Remark 6.2 (the reference to Nazarov's normalization and to l. 2677–2694 and 2880–2902 of the English file). [Settled. Both paper audits read Demange §1.6. Remark 5.2 now states the fact neutrally (A1 F7a = A2 F4), and §9 item 6 is deleted (A1 F7b = A2 F5). The union bound and Remark 6.2 were confirmed by the audits. Proposition 7.2's proof now cites Theorem 4.3 (A1 F1 = A2 F7).]
6. **Theorem M proof text.** The proof (§4, Steps 1–7) is the audited proof rewritten for the paper; please recheck the explicit constants in Steps 4a–4c and 6 (e.g. y_u^q ≤ u sin^qγ + q2^{q−1}u^{1−1/q}, the bound ∫ sin τ log(π/(π−τ)) dτ ≤ π, r^{q−1}/(1+r^{2q}) ≤ 1, the Bernoulli step and the constant q/2 + 1 + 1/(2q) in Step 6). [Rechecked by both paper audits: correct. Step 7 now reads "U ≥ r₂^q" (A1 S1).]
7. **Heuristic text.** Remark 7.4 (F4) and the last paragraph of Example 6.3 (F7) are labelled [heuristic]; the paragraph on gaps g < L after Proposition 7.3 and (O2) as well. [Unchanged.]
8. **Quotations.** The Russian passage of P004 p. 121 was checked against the page image; apart from macro names it differs from the catalog transcription only by the comma between the two O-conditions, which the original does not have. The English quotations of P005 (l. 1689–1693, 2100–2111, 2142–2158, 2339–2344, 2374–2378) were checked against `data/pdf/arch_paper.tex`. The Havin quotation (§1.3) was taken from the online survey and is not stored. [Rechecked by both paper audits. Revision 1 makes four changes: the translation of «не удается» (A1 F4 = A2 F1); "The emphasis is ours" (A2 S2); the range cited as l. 2140–2159 (A1 F3, A2 S3); and the Havin quotation extended (A1 S3).]
9. **Bibliography data.** No DOI is given for [BD], [BDJ], [In], [LL], [Ru] (none confirmed by the writer) or for [N93] (Zbl number instead). The arXiv items are cited with the titles given in `problem.tex`. Dzhrbashyan's Russian title is from the first page of the scan, and the page range 7–24 is inferred from the scan's 18 pages. [Settled. DOIs were added for [BDJ], [In] (with "no. 1") and [LL] (A1 F12 = A2 F11), and the volume of [BD] was corrected to 57 (A2 F10). According to A2, [BD], [Ru], [N93] and [Dz] have no DOI.]Status: **FINAL (version 1, revision 2; 2026-12-09 22:31 PT). Paper 96. Both paper audits PASS WITH FIXES on version 1 → revision 1 (all 24 required fixes) →
both auditors failed revision 1 on one range statement (and one page range) → revision 2 (three replacements) confirmed PASS by both (sections "Confirmation
round (revision 2)" of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`).** `main.tex` md5 `bfd7969f88fe8d3f71aaca20f9e0b388`, `main.pdf` md5
`0fc7e21a81e114004f6b5b6580180c04`, **20 pp.**

## Revision 2 (2026-12-09 22:28 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `e9de86bb97d9b56cd4400b5bc819318c`, commit `e46ef551`). Exactly three changes:

| source | place | change |
|---|---|---|
| audit 1 F13 = audit 2 confirmation (required) | §8 item 7, l. 654 | "For q < 2 and \|x\| ≥ 1 … has not converged:" → "For q = 1.25, \|x\| ≥ 1 and for q = 1.5, \|x\| ≥ 1.5 … has not converged (at q = 1.5, x = −1 it has converged and agrees with a1b):" (audit 1's text) |
| audit 1 F13 = audit 2 confirmation (required) | §10 table, l. 689 | "(not converged for q < 2, \|x\| ≥ 1)" → "(not converged for q = 1.25, \|x\| ≥ 1 and for q = 1.5, \|x\| ≥ 1.5)" |
| audit 2 confirmation (required) = audit 1 S15 (optional) | §1.5, l. 171 | "§1.6 of Demange's memoir [Dem] (pp. 24–27)," → "pp. 24–27 of §1.6 of Demange's memoir [Dem]," (audit 2's text) |

The STATUS statements of revision 1 about the r2 range and "happens to agree" are annotated in place. Build: four passes in `/tmp/osm-r2`, clean, 20 pages.

## Earlier status


