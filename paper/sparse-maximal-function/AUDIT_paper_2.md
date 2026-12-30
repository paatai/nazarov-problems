Curated by Paata Ivanisvili

# N028, paper sparse-maximal-function (draft 1.0): paper audit, auditor 2

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue. 4 minor issues in the paper (one wrong theorem number of a quoted result, two sentences that say more than is proved, one missing line in (N2), (β)); 1 minor and 2 cosmetic issues on the sheet; nothing to change in the note of the other paper. All theorems, lemmas and propositions are true as printed, with the printed hypotheses and constants, and the proofs are complete.

main.tex read: commit d4ee9bfbe, md5 c4416490c5317d54d8d26a8e4ad4b3fc (1153 lines, 28 pages). Started 03:32 AM PT, finished 03:59 AM PT, December 30, 2026. The report of auditor 1 was not opened. The files constructor_M.md, audit_hostile_M.md and blind_reconstruction_M.md were used only to see what earlier readers had treated, not as a source of proofs.

## 1. Table of statements

"VALID" means: I derived the statement and every printed step of its proof again, with the printed hypotheses and constants.

| Place | Statement | Verdict | What was recomputed |
|---|---|---|---|
| 1.1 | symbol −i(ζ+ξ)(ξ²+ζ²)^{−1/2}, kernel odd and homogeneous, L²×L² → L¹, principal value a.e. | VALID | Fourier transform of s_j\|s\|^{−3}, signs of both terms; the two truncations |
| Theorem 1 (`t:main`) | ∫sup⟨f⟩_Q⟨g⟩_Q ≤ C‖D[f,g]‖_1 | VALID | whole chain, Sections 2–8 |
| Remark 1 | false for complex functions | VALID | symbol is 0 on η = −2ξ, so ‖D‖_1 = O(1/N) |
| Remark 2 | L^p × L^{p′} | VALID | (Q1) with p, p′; monotone convergence |
| Remark 3 | converse inequality | VALID | sparse form ≤ C‖sup‖_1; approximation |
| Remark 4 | larger maximal function | VALID | Harnack; constant 1/(4π²); proof at the end of 8.3 |
| Corollary 2 (`c:sparse`) and its converse | norm ≤ CΛ·norm of R^{(1)}−R^{(2)} | VALID | adjoints, D formula, truncation of σ and w, duality |
| (1.1) | N varies by ≤ C_0 f*g* | VALID | gradient of κθ(d/y) |
| 1.7 | order of the constants | VALID | compared with every later use, see Section 8 |
| Theorem E (`t:E`), (2.1)–(2.12) | ∫g\|f+iHf\| + area ≤ (π/2)‖D‖_1 | VALID | all formulas, the two rays, T, V, Schwarz–Pick, constants, 2.8 |
| Proposition 3 (`p:3`) | ‖𝓜‖_1 ≤ B_0(‖D‖_1+𝒢_f^loc), 𝓜 = sup_y f_y g_y | VALID | (S1)–(S5) |
| (S1), Step 1, (3.1) | area integral of X^s | VALID | |
| (S1), Step 2 (new proof) | 𝒢 ≤ C_0‖𝓜‖_1 by Green's formula in W_λ | VALID | boundary terms, layer cake, limit ε → 0 |
| (S2), (3.2), (3.3) | paraproducts, fg = P_f(g)+P_g(f)+β, D^♭ | VALID | (Q5), (Q4′); symbols and their values on the three lines ξ = 0, η = 0, ζ = 0 |
| (S3), (3.4), (3.5) | ‖D[f,g]−D^♭‖_1 ≤ C_0(𝒢_f^sum𝒢_g^sum)^{1/2} | VALID | each case: smallest frequency ξ, η, ζ, and comparable frequencies; the double sum |
| (S4)(i), (ii), (3.6)–(3.8) | 𝒢_f^sum ≤ C_0𝒢; 𝒢_f^sum ≤ ε‖𝓜‖_1+C_ε𝒢_f^loc | VALID | drop of g_t, chain of balls, three circles; the numbers 0.2476, 80, 0.389−0.253 |
| (S5), (3.9)–(3.11) | from the paraproduct to 𝓜 | VALID | Green function, three bounds of the kernel, absorption |
| 4.1, 4.2 | grid: lengths in [¾, 9/4]2^{−n}, k ≤ 3, at most two generations; conditional independence | VALID | induction, L against the true length |
| 4.4 | probability ≤ C_0c_1 | VALID | 3200c_1Σ2^{−(n−n_e)} |
| 4.5, remark on means | f̃ has means ≤ Cφ_k(e) | VALID | |
| Lemma 4 (`l:4`), both statements | 𝔼[ℰ_Q\|F_n] | VALID | all three sums; new paragraph "For j > n_0" (Cauchy–Schwarz, S finite, S ≤ 2M_{n_0}+…) |
| Lemma 5, Lemma 6, Lemma 7 | localization | VALID | all cases; principal values; Green's formula, signs |
| (F0)–(F3), (6.1) | FAR periods | VALID | exponents, Kolmogorov with 2s′ < 1, truncations, Hölder |
| (F4) | constant 1 in front of \|Q\|\|D_Q\| | VALID | ∫Δ = ∫ĝHf̂ (symbol at ζ = 0 is −i sgn ξ), 2X\|a\|\|b\| ≤ X(\|a\|²+\|b\|²) |
| 7.1, (N0) | stops are F_n-measurable; Theorem E for f̂, ĝ | VALID | f^{[n]}, disjointness of the J^{(n)}, sum of the masses = 𝔅(Q) |
| (N1), (7.1), (7.2) | windows | VALID | (a)–(e); masses at e and e′; log only at e′; case d > \|Q″\| |
| (N2) (α), (7.3), (7.4) | f̂ against f | VALID | the three kinds of stops; 4 and 6 in (7.4) |
| (N2) (β), (7.5)–(7.7) | size of F̂; reason for I ⊂ Q | VALID WITH FIX | I ⊂ Q: \|Q\| ≤ (9/4)2^{−n−1} < (9/4)y/c_1 ≤ \|Q\|; factor c_1^{3/2}; four sums in (7.7). Add one line, issue 4 |
| (N2) (γ) | end of (N2) | VALID | ½y+y/10 < ¾y, factor ⅔ |
| Lemma 8 (`l:8`) | points that are not good | VALID | 4i, i²2^{−i/4}, order of integration; C_0 is absolute |
| Proposition 9 (`p:9`), NEAR | (PI) | VALID | exits ¼A, windows Av, A/(8r_1) twice, C_9−r_1−¼ ≥ ½C_9 |
| Proposition 9, FAR | (PI) | VALID | ¼+⅛+⅛ = ½; r_0^{1−s}(ρ/r_0)^{1−s′} = (r_0/ρ)^{s′−s}ρ^{1−s} |
| 8.2, (8.1)–(8.3) | summation, levels die out | VALID | no interval is a stop of its own period; ¾-contraction; absorption ½−⅛ ≥ ¼ |
| 8.3, (8.4), (8.5), choice of n_0 | end of the proof, Q_0 → ℝ, general f, g | VALID | v ≤ CC_9^{1/s}; finiteness of 𝒢_f^loc; Fatou; Remark 4 |

The points that STATUS.md names were read twice. The new proofs (S1), Step 2, and Lemma 4, "For j > n_0", are complete; 𝓜 = sup_y f_yg_y is used correctly in Proposition 3, (S5) and Section 8.3, and Remark 4 follows. Order of the constants: Λ and c_1 are chosen from C_0 and B_0 only (Lemma 8 and Section 4.4 have absolute constants), C before r_0, r_1, and C_9, r_2, v, K, A are functions of n_0; no constant is used before it is chosen.

## 2. Issues

No fatal issue, no major issue. Paper: 4 minor. Sheet: 1 minor, 2 cosmetic (Section 4). All replacements below were tested: each old text occurs exactly once, and the patched copies compile (28 and 26 pages, no undefined reference).

**1. (minor) Section 1.5, (Q2), main.tex line 161: wrong number of the quoted result.** The bibliography names the journal version (Indiana Univ. Math. J. 51 (2002), 1261–1276). I opened it: the statement is **Corollary 2.3** (p. 1267; the pointwise inequality is Theorem 2.1). There is no "Corollary 1" in it. The content is exactly as quoted: strong type for 1 < q_1,…,q_m ≤ ∞, q < ∞, weak type if one q_j = 1, and T_* is defined with the same truncation |x−y_1|²+…+|x−y_m|² > δ².
- old: `By \cite[Corollary~1]{GT2}, for`
- new: `By \cite[Corollary~2.3]{GT2}, for`

**2. (minor) Section 1.3, last paragraph, line 137: a sentence that contradicts Corollary 2 for n = 1.** Printed: "for two weights the loss against these two components is infinite". The report [ML] proves this for n ≥ 2 only (its Theorem 4(b)), and only for some pairs of weights. For n = 1 it is false by Corollary 2 of this paper.
- old: `For $n\ge2$ and $p=2$ this is attained; for two weights the loss against these two components is infinite.`
- new: `For $n\ge2$ and $p=2$ this is attained. For $n\ge2$ and two weights the loss against these two components can be infinite.`

**3. (minor) Section 1.2, sentence after Corollary 2, line 115: more is said than is proved.** The Corollary is for a second function in L^∞. A function without weight in L^{p_2}, p_2 < ∞, is not covered, and it does not follow (by duality one would need the L^r norm of the maximal function with r > 1).
- old: `is replaced by a sparse operator, if the second function carries no weight. The weights`
- new: `is replaced by a sparse operator, if the second function is bounded and carries no weight. The weights`

**4. (minor) Section 7.4, (β), line 928: "So I was tested in generation n" needs one more line.** The printed inequality shows I ⊂ Q. It is also used that n is not smaller than the generation m in which Q became a start; otherwise (Q belongs to the generations m−1 and m and became a start in m, n = m−1) I = Q was not tested in this period. The case does not occur, by the same inequality for the generation m; this should be said.
- old: `$|Q| \le (9/4)2^{-n-1} < (9/4)y/c_1 \le |Q|$.`
- new: `$|Q| \le (9/4)2^{-n-1} < (9/4)y/c_1 \le |Q|$. In the same way $n \ge m$, if $Q$ became a start in generation $m$: $|Q| \le (9/4)2^{-m}$ gives $y \le (4/9)c_1|Q| \le c_12^{-m}$.`

## 3. Quoted results and credits

| Quoted | Opened by me | Result |
|---|---|---|
| (Q1), Coifman–Meyer 1978, Théorème 1 | yes (journal) | 1/p = Σ1/p_j **≤** 1 (checked on the page image; the text layer shows "<"), symbols of order 0, so smooth at the origin, as the paper says. L²×L² → L¹ is included |
| (Q2), Grafakos–Torres 2002 (Indiana) | yes (journal) | content as quoted, number wrong, issue 1 |
| (Q7), Lerner–Nazarov, Definition 6.2, Lemma 6.3 | yes (arXiv) | as quoted; the Carleson condition there is for all Q in the lattice, and the paper says how this follows |
| Lerner–Nazarov, Theorem 13.2 | yes | 3^n lattices, 14·3^n-Carleson families, log-Dini condition on the modulus; used correctly in Remark 3 and after Corollary 2 |
| Lerner–Nazarov, Section 14, the question | yes | "How much information will be lost on this way?" The paper describes it correctly and does not claim to answer it as a whole |
| Conde-Alonso–Rey | yes (arXiv) | pointwise bound, also for multilinear operators; credit right |
| Kakaroumpas–Nieraeth | yes (arXiv) | Theorem 6.13 with Example 6.19; described correctly |
| Li–Sun; Li–Wick; Dalenc–Petermichl | yes (arXiv) | as described (Li–Sun, Theorem 1.1: fractional maximal operators, 0 ≤ α < mn, so α = 0 is included) |
| [ML] | yes (`constructor_A.md`, `AUDIT.md`) | title, bound (log)^{1/2}, sharpness for n ≥ 2, p = 2, and the condition (∗) = (O1) are right; one sentence too strong, issue 2 |
| (Q3) and the standard facts | – | derived or well known; ‖(∬_{Γ(x)}\|∇f_y\|²)^{1/2}‖_2 = ‖f‖_2 and \|∇P_y\| = P_y/y are exact |

**Not opened by me** (the publisher pages answer with a browser check, or the text is a book): Grafakos–Torres, Adv. Math. (Proposition 6); Coifman–Meyer–Stein; Coifman–Weiss; Duong–Yan; Fefferman–Stein; Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Theorem 3.11); Stein 1969; Zygmund 1929; Conway; Doob; Garnett. For all of them except Coifman–Meyer–Stein, Zygmund and the three books `AUDIT.md` or earlier audits report a comparison. The statements are used in the form in which they are quoted.

**Bibliographic data.** Titles, volumes, issues, years and pages of 15 references were compared with a public index of the publishers: all correct, also Kakaroumpas–Nieraeth, Adv. Math. 486 (2026), 110744. Li–Sun (Houston J. Math.) is not in that index; its arXiv number is correct. All 20 references are cited, and no citation is without an entry.

**Novelty and history.** Theorem 1, Corollary 2 and the area term in Theorem E are presented as new; the converse is credited to Lerner–Nazarov and Conde-Alonso–Rey, arg(f+iHf) is called classical, and the open case n ≥ 2 is named. I found no claim that goes further than what is proved, except issues 2 and 3.

## 4. Sheet N028 (Theorem 14) and the paper sparse-information-loss-different-weights

**Sheet, `problem.tex` md5 a0ccddf8197b6654cb1ae0def816283e.** Theorem 14 agrees with Theorem 1 and Corollary 2 of the paper ((R^{(1)}−R^{(2)})^{∗2} = 2πD; norms over bounded functions with bounded support by the convention before Theorem 10). The outline of the proof, the statement on the larger maximal function, the text "How this was checked" (level 2, what was given to the blind reader), the credit paragraph and the new form of the open point (n ≥ 2) are correct. "By Theorem 10(d) the single component R^{(1)} is not enough" is right: Theorem 10(d) holds for n = 1, m = 2. My own build has the same text as `problem.pdf`.

**5. (minor) First page, problem.tex line 58.** "If m = 2 and one function carries no weight" is followed by the new sentence "For n = 1 nothing is lost, even for two weights (Theorem 14)". Theorems 10(b) and 14(b) are for a function in L^∞. In the sentence before, about two functions, all exponents greater than 1 are allowed; so the reader will think the same here.
- old: `If $m=2$ and one function carries no weight, the loss against $R_1^{(1)},R_1^{(2)}$ is at most`
- new: `If $m=2$ and one function is bounded and carries no weight, the loss against $R_1^{(1)},R_1^{(2)}$ is at most`

**6. (cosmetic) problem.tex line 411.** "its norm" refers grammatically to the single component R^{(1)}; meant is the difference.
- old: `By \cite[Theorem~13.2]{LN} its norm is, conversely,`
- new: `By \cite[Theorem~13.2]{LN} the norm of the difference is, conversely,`

**7. (cosmetic) problem.tex line 411.** "The inequality in (a) is false for functions with arbitrary signs": the paper and the target folder prove this for complex functions only (Remark 1). For real functions it is true as well, but no proof is written down. Either write "for complex functions" on the sheet, or add the example of optional item 1 to Remark 1 of the paper.

After this audit the words "draft, paper audits pending" on the sheet and in `AUDIT.md` have to be changed. In the source table of `AUDIT.md` the row "Grafakos–Torres (Indiana), Theorem 1, Corollary 1" should name Theorem 2.1 and Corollary 2.3.

**Paper sparse-information-loss-different-weights**, main.tex md5 513f8e839c9961f21f94cf74cfc9e65b. Changed: one note at the end of Section 8, and reference [25]. The note is correct as printed. It says "bounded and without weight", and it does not matter which of the two functions this is, because R^{(1)}−R^{(2)} changes only its sign when the two functions are exchanged. Own build: 37 pages, no undefined reference, same text as `main.pdf`. No change needed.

## 5. Formal points

- First page and pdfauthor: "Curated by Paata Ivanisvili". Yes. First line of main.tex: yes.
- Acknowledgments: the prescribed sentence, word by word. Outside of it no name of a technology company or of an AI product, no e-mail address (searched in main.tex).
- Own build (three runs of pdflatex): 28 pages, no undefined or multiply defined reference, one overfull box of 2.3 pt (line 350), text identical with the committed `main.pdf`.
- Numbers in STATUS.md (28 pages, 20 references, md5) are right.
- `AUDIT.md` and STATUS.md describe correctly which proofs the hostile auditor did not see. I derived these proofs completely; see the table.

**Numerical tests** (own programs with outputs in `EX/n028M_AUDIT_paper_2_code/`; evidence only, nothing in the table rests on them):
- `check_section2.py`: Π(0) computed from the kernel κ agrees with (2.6) to 6 digits for six random f; (2.7) and (2.8) agree with difference quotients; |T′| ≤ tan ψ·V′ and (2.11) hold.
- `ratio_search.py`: 24 random pairs: ∫g|f+iHf| ≤ 0.82‖D‖_1 (allowed: π/2); ‖sup_y f_yg_y‖_1 ≤ 0.70‖D‖_1.
- `real_signs.py`: the example of optional item 1 (left side grows by a constant when ε is halved, right side stays bounded).

## 6. Optional items

1. *Remark 1 (line 66), real functions.* After "because the symbol vanishes on the line $\eta=-2\xi$." one can add: `It is also false for real functions, already if only $f$ changes its sign. Let $a$ be smooth and odd with support in $[-1,1]$ and $\int|a|=1$, let $f=\varepsilon^{-1}a(x/\varepsilon)$, and let $0\le g\le1$ be smooth with compact support, $g=1$ on $[-1,1]$. Then the left side is at least $c\log(1/\varepsilon)$, but $\|D[f,g]\|_1\le C$: for $|z|>2\varepsilon$ use $\int f=0$, and for $|z|\le2\varepsilon$ compare $D[f,g]$ with $D[f,1]=\sqrt2\,Hf$.` (Checked: |∂_uκ| ≤ Cd^{−3} gives |D[f,g](z)| ≤ Cε/z² for |z| > 2ε; ∫_{|z|≤2ε}|Hf| ≤ (4ε)^{1/2}‖f‖_2 = C; and |D[f,1−g]| ≤ C for |z| ≤ 2ε.) It shows that both functions have to be nonnegative, and it covers the sentence on the sheet (issue 7).
2. *(S1), Step 2.* After "in $W_\lambda\cap\{y>\varepsilon\}$": `(finitely many triangles, because only finitely many components of $\Omega_\lambda$ are longer than $2\varepsilon$)`. This justifies Green's formula.
3. *Section 1.7, item 3.* Add `$c_1\le2^{-4}$`; Section 4.1 uses it. (\eqref{eq:8.5} gives it only if C_0 ≥ 2.)
4. *Section 8.3, "monotone convergence".* The set T_{Q_0} is random. Better: `The left side is at least the integral over $(-L/4,L/4)\times(0,L/2)$, which increases to $\mathcal G_f^{\mathrm{loc}}$.`
5. *(Q1).* The number "Proposition 6" was compared with the authors' preprint only. For the other paper of the same authors the cited number was not the number in the journal (issue 1); so check this one in the journal, too.
6. *Section 1.3.* `\cite[Theorem~6.13]{KN}` in place of `\cite{KN}` (number of arXiv:2412.15026; the sheet cites it in this way).
