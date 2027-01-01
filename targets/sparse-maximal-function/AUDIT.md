Curated by Paata Ivanisvili

# AUDIT — target `sparse-maximal-function` (problem N028; 29–30 December 2026, PT)

**Subject.** The third point of the list "What remains open" on the sheet N028: *m-linear operators with one function without weight.* For m = 2 and one function in L^∞ the sheet has the loss (log[w]_{A_p})^{1/2} against R_1^{(1)}, R_1^{(2)} and asks whether the logarithm is needed for all components together, and for n = 1. It says that nothing would be lost, even for two weights, if ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_1 ≤ CΣ‖(R_j^{(i)})^{∗2}[f,g]‖_1 for all f, g ≥ 0.

## Verdict: both checks passed. Hostile audit VALID; blind reconstruction PROVED at level 2

D[f,g] = (2π)^{−1}{(R^{(1)})^{∗2}−(R^{(2)})^{∗2}}[f,g] on the line.

1. **Theorem 0.1.** There is an absolute constant C with ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_{L¹(ℝ)} ≤ C‖D[f,g]‖_{L¹(ℝ)} for all f, g ≥ 0 in L²(ℝ). This is the inequality of the sheet for n = 1, with one operator in place of the sum. It holds also with the larger function sup_{|x′−x|<y} f_y(x′)g_y(x′) on the left side (f_y, g_y the Poisson extensions). This stronger form comes from the blind reconstruction and is proved in the paper; the hostile audit did not treat it.
2. **Corollary 0.2.** n = 1, m = 2, 1 < p < ∞, two arbitrary weights σ, w, second function in L^∞: the norm of every Λ-sparse operator is at most CΛ times the norm of R^{(1)}−R^{(2)}. Nothing is lost.

**What is answered:** the case n = 1 of the third point, for 1 < p < ∞, one function bounded, and even two different weights; one operator is enough. **What stays open:** n ≥ 2 with all components R_j^{(i)}. For n ≥ 2 and only R_1^{(1)}, R_1^{(2)} the sheet has the sharp power ½ of the logarithm and, for two weights, an infinite loss.

## Checks

| Check | File, md5 | Result |
|---|---|---|
| Hostile audit, 29 December 2026, 23:18–23:39 PT | `audit_hostile_M.md`, f88b545c6d76f8684086dc4ef076b742; object `constructor_M.md`, md5 9a835f21b2fe4922e8bd0cbf22165cea | Theorem 0.1 VALID, Corollary 0.2 VALID, also Theorem E, Proposition 3, Lemmas 4–8, Proposition 9 and the summation. No gap; 2 cosmetic corrections, 3 additions |
| Blind reconstruction, 29 December 2026, 23:24 PT, to 30 December 2026, 02:50 PT | `blind_reconstruction_M.md`, 2d07c0a33475ebd83e3500f25a397d20; inputs `blind_statements_M.md` and, from 02:24 PT on, `blind_hints_M.md` | **Level 1** (statements of the theorems only): the exact inequality with the area term (his Theorem B; Theorem E follows from it), and the inequality of Theorem 0.1 for A_∞ weights g in L², with a constant that depends on the weight. **Level 2** (the construction and the statements of the key lemmas were given, without proofs): Theorem 0.1 and Corollary 0.2 PROVED, with all key lemmas; none was found to be false |
| Third reading during the integration, by the author of the paper (so not an independent check) | this file | nothing wrong found. Derived again: Theorem E (2.3–2.7), the symbols in (S2) and their values on the three lines, the kernel k in (S5), the integral of Δ in (F4), Lemma 8 part 2, Proposition 9, all places in the next table, and the two proofs taken over from the blind reconstruction |

**What level 2 means here.** At level 1 the blind reader stopped at the passage from Theorem E to the maximal function (his Section 6.4) and asked for a hint. The level 2 file (`blind_hints_M.md`, written by the author of the paper) gave him the whole construction: the random grid, the numbers X∗, D^♯, ρ, the edge terms, the two kinds of periods with their stopping rules, the potential V, and the order in which the constants are chosen; also the statements of Proposition 3, (2.a), (2.b), Lemmas 4–8, (F0)–(F4), (N0)–(N2), Proposition 9 and (6.a)–(6.c), and one line on how Theorem E follows from his Theorem B. It gave no proofs of these statements. So the blind reconstruction confirms the proofs of the lemmas and the way they are put together; it did not find the construction by itself. The steps (S1)–(S5) inside the proof of Proposition 3 were not given, except the statements (2.a) and (2.b), which are (S1) and (3.1) in the paper, and his proof of Proposition 3 is different (local averages and a compactness argument in place of the Riesz decomposition and the three circles theorem).

**Independence.** Each of the two says in the report what was read: the hostile auditor no other report on this target; the blind reader the statements, the general instructions for such checks and, from 02:24 PT on, the level 2 file.

## The condensed places of the blind report, compared with the printed paper

The blind report names seven places where its own text is short. In the paper each of them is written out, as follows. All of them were derived again from the printed text of version 1.0. No gap was found; one reason was added.

| Blind report | Subject | Paper | What is printed there |
|---|---|---|---|
| 8.1(i) | averages of f at the scale y differ from f_y by at most C times an area function | (S3), (3.4) | not needed in this form. A dyadic piece is an exact convolution of y∂_yf_y with a kernel ≤ C_0ω_j, and fg = P_f(g)+P_g(f)+β is an exact identity |
| (K) in 8.4 | from the paraproduct to the maximal function, by compactness | (S5), Step 3, (3.11) | no compactness: Riesz decomposition with the Green function, and an explicit bound of the kernel k(z,w) for y ≥ 2w_2, y ≤ w_2/2 and in between |
| 8.5 | 𝒢_f ≤ C_ε𝒢_f^{loc}+ε𝒢 | (S4)(ii), (3.6)–(3.8) | no compactness: the drop of g_t along a vertical line (3.6), then a chain of balls and the three circles theorem (3.8) in place of normal families |
| 10.3 | neighbouring stops of very different length | proof of Lemma 6, cases 1 and 2 | the larger atom is the base; the smaller ones are sorted by δ+\|Q_2\| (sets E_k), the logarithm is log⁺(\|Q_1\|/(δ+\|Q_2\|)) |
| 11.3(b) | the same for the Hilbert transform | Lemma 7, Step 2; proof of (7.1), items (b), (c), (d) | larger and smaller stops are treated separately, near and far from Q′ |
| 11.5(3) | shift of the end points of earlier stops | proof of (7.1), item (e), (7.2) | G_{Q″} = γ1_{Q″}+μ_e+μ_{e′}; the cases d ≤ \|Q″\|, d > \|Q″\| and the end points of Q; the other end point e′ needs the third sum in ℰ |
| (N2), Steps 2(d) and 3 | removed points, size of F̂ | (N2)(β), (7.5)–(7.7) | error term E(z), its integral in four items. Added: why I ⊂ Q for y ≤ (4/9)c_1\|Q\| |

## Proofs taken over from the blind reconstruction

1. *(S1), 𝒢 ≤ C_0‖𝓜‖_1.* The paper now works with 𝓜 = sup_{y>0} f_yg_y, the maximal function of the Poisson extensions, in Proposition 3 and in Section 8.3, and proves (S1) by Green's formula in the regions W_λ (blind report, 7.5). The first text used sup_Q⟨f⟩_Q⟨g⟩_Q, principal intervals and a random translation of the dyadic grid. The new proof is shorter, and it gives Theorem 0.1 with the larger maximal function (Remark 4 of the paper).
2. *Lemma 4, estimate of M_j for j > n_0.* Cauchy–Schwarz for ∂_y∫f_yg_y (blind report, 9.3(b)) in place of Taylor's formula with a cut-off.

**These two proofs were not seen by the hostile auditor**, who checked the older ones (his rows (S1) and Lemma 4). They rest on the blind report and on the reading by the author of the paper. The paper auditors should read them first: (S1), Step 2; Lemma 4, the paragraph "For j > n_0"; and the places where the new 𝓜 is used, (S5), Steps 1, 3, 4, and the last paragraph of Section 8.3. *(Added on 31 December 2026: both paper auditors have checked all these places: valid. The paper is final, version 1.1, 30 December 2026, 04:12 PT.)*

All other proofs in the paper are those of the audited text `constructor_M.md`, apart from wording, layout and the fixes in the next section.

**Where the difficulty lies.** (1) The sign of the area term in Theorem E (Schwarz–Pick; f ≥ 0). (2) (S4)(ii): the area integral with larger means of g is reduced to the one with local means. (3) The edge terms: they are small only in the mean over the random end points (Lemma 4). (4) No error may carry the constant C_1 = C_9A, and the constant in (F4) is exactly 1.

## Fixes of the hostile audit and where they were carried out

| Item | Place in `paper/sparse-maximal-function/main.tex` |
|---|---|
| 1 (cosmetic, 2.2: domain of the supremum) | Section 2.2 |
| 2 (cosmetic: f ≡ 0 or g ≡ 0) | Sections 2.8 and 8.3 |
| 3 (L^p × L^{p′}) | Remark 2, with the full text of the audit |
| 4 (positivity) | Remark 1; one sentence on the sheet after Theorem 14 |
| 5 (converse) | Remark 3 and the last paragraph of Section 1.2; one sentence on the sheet after Theorem 14 |
| Section 6 of the audit (credit) | Section 1.3 |

`constructor_M.md` in this folder is the audited file, unchanged. The fixes are in the paper only. **Statements corrected:** none.

## Relation to the sheet

- New: Theorem 14 (label `t:max`), (a) = Theorem 0.1, (b) = Corollary 0.2, both for n = 1, m = 2.
- Theorem 10(b) (label `t:mlin`) stays as it is: for n ≥ 2 and p = 2 its logarithm is sharp against R_1^{(1)}, R_1^{(2)}. For n = 1 it is improved by Theorem 14(b).
- Consistent with Theorem 10(d): there are two weights on the line for which R^{(1)} is bounded and a sparse operator is not. So R^{(1)} alone is not enough; by Theorem 14(b) the difference R^{(1)}−R^{(2)} is unbounded for these weights.
- The label "solved" of the sheet and the list "Not decided" on its first page are not touched. (The list concerns weights on all functions; the case of one function without weight is not in it.)

## Credits

The linear analogue is the converse of the L log L theorem for f ≥ 0 (Stein 1969; for the Hilbert transform known before), and arg(f+iHf) is a classical test function there. The converse inequality is contained in Lerner–Nazarov, Theorem 13.2, and Conde-Alonso–Rey. Neighbouring results: Lerner–Ombrosi–Pérez–Torres–Trujillo-González, Theorem 3.11, Kakaroumpas–Nieraeth (single cubes only); Li–Sun (maximal operators, testing); Li–Wick, Dalenc–Petermichl (lower bounds without positivity). New as far as we can tell: Theorem E with its area term, Theorem 0.1, Corollary 0.2.

## Files

| File | md5 |
|---|---|
| `constructor_M.md` | 9a835f21b2fe4922e8bd0cbf22165cea |
| `audit_hostile_M.md` | f88b545c6d76f8684086dc4ef076b742 |
| `blind_statements_M.md` | 1a7123fb248860a2510fad85b169967d |
| `blind_hints_M.md` | 4287f8baa403fc5865ff7236817b0203 |
| `blind_reconstruction_M.md` | 2d07c0a33475ebd83e3500f25a397d20 |
| `code/check_constants.py` | b522b7ee6a9b4fdb151c7478bf8cb222 |
| `code/check_other_end_point.py` | 1f7b3b825c40eab3196ab67ba936025c |
| `code/check_symbols.py` | b0f22915edf2d8f49d5cf58929d8953a |
| `code/check_theorem_E.py` | 16ffa2311edfbb98b53aeeb73a990980 |
| `code/lp_ratio.py` | 8a20b4db956c520f949ca4e0d46d956b |

The programs belong to the constructor's text and are evidence only; no proof uses a computation. During the integration all five ran without an error (`lp_ratio.py`, which the hostile auditor did not run, needs SciPy; with its default values the best quotient is 1.898). The blind reader's numerical tests (Section 1 of his report) have no program file. *(Added 31 December 2026, 13:36 PT:* in `lp_ratio.py` only blanks around the sign for the matrix product were added after the table was made; its md5 is now e5c8ae633bde17e779d80a9ec613cbfa.)

## Quoted theorems: which sources were opened

| Source | Opened by | Result |
|---|---|---|
| Grafakos–Torres (Indiana), Theorem 2.1, Corollary 2.3; Fefferman–Stein, Theorems 3, 9; Lerner–Nazarov, Lemma 6.3 | hostile auditor | as quoted |
| Lerner–Nazarov, Theorem 13.2 | integration | as quoted |
| Grafakos–Torres (Adv. Math.), Proposition 6 (authors' preprint) | integration | covers (Q1): smooth off the origin, 1 < p_j < ∞, 1/p = Σ1/p_j |
| Coifman–Meyer 1978, Théorème 1 | integration | 1/p = Σ1/p_j ≤ 1, so L²×L² → L¹ is included; symbols smooth also at the origin, as the paper says |
| Coifman–Weiss, Theorem (4.1) and the end of Section 1 | integration | covers (Q4′), also the remark that the atomic H¹ is the same space with an equivalent norm |
| Duong–Yan, Proposition 4.1(a) | integration | covers (Q5), with the same area function and the same supremum over tents |
| Stein 1969, Theorems 1, 2, 3 (Section 1.3, credit only) | integration | Theorem 3 is stated there without proof; the credit in the paper now says this |
| Lerner–Ombrosi–Pérez–Torres–Trujillo-González, Theorem 3.11; Kakaroumpas–Nieraeth, Theorem 6.13 with Example 6.19 (credit only) | integration | as described in Section 1.3 |
| Li–Sun, Li–Wick, Dalenc–Petermichl, Conde-Alonso–Rey (credit only) | integration, abstracts only | as described in Section 1.3 |
| Coifman–Meyer–Stein, Theorem 1 | nobody | Duong–Yan name it as the source of their Proposition 4.1 |
| Books of Conway, Doob, Garnett; Zygmund 1929 | nobody | standard facts, history |

Paper: `paper/sparse-maximal-function/` (final, version 1.1, two paper audits: ACCEPT WITH FIXES, all fixes applied). Integrated 30 December 2026, 00:15 PT; completed after the blind reconstruction, 30 December 2026, 03:21 PT.

31 December 2026, 05:27 PT: N028 is **partial** again (it was "solved" from 29 to 31 December). No theorem of this folder changes. Two new readers applied the strict rule of 30 December, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`): the question on the sheet names classes that are not covered, above all the most usual bilinear case (all components together, different weights, m = 2, n ≥ 2), and also target exponents p ≤ 1, weak-type and endpoint bounds, and matrix weights.
