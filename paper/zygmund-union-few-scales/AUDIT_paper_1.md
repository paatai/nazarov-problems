Curated by Paata Ivanisvili

# Paper audit 1 — paper/zygmund-union-few-scales/main.tex (whole paper) and sheet problems/N132-*/problem.tex, items (xvi)-(xix)

Auditor 1 (hostile). Commit 801b507b2; main.tex md5 d7171b6b8df315721cd0922f6f9964e3 (656 lines). Started: Tue Dec 29 08:40:56 PM PST 2026.
(File name: until this moment this path held the paper audit 1 of ANOTHER paper, paper/sidon-spectra-uniform; that report is committed unchanged as paper/sidon-spectra-uniform/AUDIT_paper_1.md, md5 b0db3e335a6aa703a644e560c9d94181.)
Not read: the report of auditor 2.

## Verdict: ACCEPT WITH FIXES

All theorems, propositions, lemmas, corollaries and remarks of the paper are correct as stated, and the proofs are complete; I recomputed every step and every constant. The three texts that only the writer had read (Remark 8.2, Proposition 8.3, the stronger Proposition 8.4) are correct. No fatal and no major issue; 7 minor and 5 cosmetic ones, all in the introduction, in connecting sentences and on the sheet. Finished: Tue Dec 29 08:53:44 PM PST 2026.

| Statement | Verdict | Remarks |
|---|---|---|
| Lemma 2.1 (a), (b) | VALID | constant 1/(4J²(1+R)) recomputed |
| Lemma 2.2, Remark 2.3 | VALID | own check of d(m), a, b, c, δ: b−δ > c, b+δ/2 < 1, d(c) = d_0 excludes dimension d_0+1; Remark 2.3 also if m_1 ≤ m' |
| Lemma 3.1, Lemma 3.2 | VALID | all identities recomputed |
| Lemma 4.1 | VALID | |{|S_x| ≥ m/2}| ≥ 3m/4; losses m/8 + σ; Peetre inequality; constants 16(1+Y²)B/m and c_Y m/4; W real ≥ 1; no dependence on W, E |
| Lemma 4.2, Remark 4.3 | VALID | order (4.3); case without negative frequencies (W = 1) |
| Theorem 1.1, Proposition 5.1 | VALID | orientation k = λ'−λ consistent; jD ≤ JD intervals; β_j, s_j; k > 0 enters only by ‖G_j‖ ≤ 2J² |
| Corollary 1.2 (a)–(d), last statement; Example 5.2; Remark 5.3 | VALID | (d): c(λ') < c(λ) if λ' < λ is an essential pair; 4R recomputed. Random tests: 40 graphs, 3000 pairs of sets |
| Theorem 1.3, Proposition 6.1 | VALID | 16/3 ≤ 6 and 8/3 + 6 ≤ 9 recomputed; |g| > 1/2 covered by (6.3); numerical test of (6.3), (6.4) |
| Remark 6.2 | VALID | 5/9 recomputed; T × Z/3 example checked |
| Proposition 7.1 | VALID | η², ‖a−α‖ ≤ q, factor 2^{-1/2} recomputed |
| Proposition 7.2 and the sentence after it | VALID | c(m) is chosen before R, δ, Y; (2+e^{2π}) ≤ 3e^{2π} |
| Theorem 8.1 | VALID | Steps 1–4 checked by hand; own FFT test on the circle for p = 5, 7: 12 of 20 and 34 of 42 singular values ≥ 1/140 |
| Remark 8.2 (writer only) | VALID | |
| Proposition 8.3 (writer only) | VALID | 0 ≤ Φ_1 ≤ 1; Hoeffding 4e^{−nt²}; tail 1/(2πM); order Λ, Φ, then t, then n. FFT test with random E_n, m = 0.5 and 0.2: 12–34 singular values ≥ ω/150 |
| Proposition 8.4 (writer only in this form) | VALID | own proof; exhaustive search over 11128 sets K ⊂ Z: largest N = 2, which occurs |
| Proposition 8.5 and the T × Z/2 example | VALID | δ = 1/(2Cm) ≤ 1/2; for m > 1/2 use m = 1/2 |
| Sheet, items (xvi), (xvii), (xviii), outline of the proofs, "What remains open" | VALID | the reduction to Step 2 of the older proof is correct |
| Sheet, item (xix) | VALID WITH FIX | issues M6, M7 |

## Issues (no fatal, no major ones)
Every replacement below was applied to scratch copies: each old text occurs exactly once, and both files build without warnings.

**M1 (minor), Section 1.1, main.tex line 61.** Nazarov asks for a bound that depends only on μ(E); the abstract speaks of a bound in terms of R(Λ_1), R(Λ_2), μ(E). That these forms are equivalent is known, but the paper does not say it. After "... depends on $E$ only through $\mu(E)$." insert:
`It does not matter whether this bound may depend on the pair $\Lambda_1,\Lambda_2$ or only on a number $R$ with $R(\Lambda_1),R(\Lambda_2)\le R$: the two forms of the question are equivalent \cite[Theorem~1.1]{Iv1}.`

**M2 (minor), Section 1.3, line 117: quoted results.** (a) [Iv3, Theorem 1.2(a)] also needs R(Λ_j) ≤ R. (b) [Iv2, Theorem 4] needs digits of bounded size, and in part (b) the constant depends on the sequence. Replace
- `with constants that depend on the numbers named here.` by `with constants that depend on the numbers and sequences named here.`
- `have boundedly many digits with respect to` by `have boundedly many nonzero digits, of bounded size, with respect to`
- `or if the $\Lambda(q)$-constants of $\Lambda_1\cup\Lambda_2$ are $O(q)$` by `or if $R(\Lambda_1),R(\Lambda_2)\le R$ and the $\Lambda(q)$-constants of $\Lambda_1\cup\Lambda_2$ are $O(q)$`

**M3 (minor), Section 2, line 168.** Section 2.2 of [Iv2] has constants C, C_1 that are not explicit; the explicit bound is Section 2.3. Replace by `A proof with explicit bounds is in \cite[Sections~2.2 and~2.3]{Iv2}.`

**M4 (minor), Section 8, line 502.** [Iv1, Theorem 1.7(c)] counts the singular values in (m−δ_R(m), ∞), not those "close to μ(E)". Replace `$P_{\Lambda_2}\one_E|_{L^2_{\Lambda_1}}$ that are close to $\mu(E)$.` by
`$P_{\Lambda_2}\one_E|_{L^2_{\Lambda_1}}$, $\Lambda_1\cap\Lambda_2=\emptyset$, that are larger than $\mu(E)-\delta$; here $\delta>0$ may depend on $R$ and $\mu(E)$.`

**M5 (minor), Section 1.2, line 114, and Section 8, line 575.** "An exact version does not exist in $\Z$" is false as printed: Proposition 8.4 says N ≤ 2, and N = 2 occurs, for example K = {0,10} with (V,U) = ({0},{−10,0}) and ({0,10},{0}). Replace
- `there exists in groups with torsion but not in torsion-free groups (` by `there exists with arbitrarily many pairs of sets in groups with torsion, but only with at most two pairs in torsion-free groups (`
- `an exact version does not exist in $\Z$.` by `an exact version with more than two pairs of sets does not exist in $\Z$.`

**M6 (minor), sheet, item (xix), problem.tex line 412.** The item does not contain Proposition 8.4 (rigidity); it uses Remark 8.2 (one spectrum lies to the left of the other) and Proposition 8.5. Replace `(Theorem~8.1, Propositions~8.4 and~8.5)` by `(Theorem~8.1, Remark~8.2, Proposition~8.5)`.

**M7 (minor), sheet, item (xix), lines 414-415.** The sheet says that the count would follow from "if all |ĝ(r)| are small, then ‖g‖ is small". This is not proved anywhere. The implication in the target (Lemma A of constructor_A.md) has the stronger hypothesis (ARITH_R): the part of g at the frequencies with |ĝ(r)| ≤ η has small norm, also if other coefficients are large. Theorem 8.1(a) refutes both. Replace the sentence by
`So the arithmetic statement ``if $N$ is large and all $|\hat g(r)|$ are small, then $\|g\|$ is small'' is false; other arithmetic statements are not excluded.`

**C1 (cosmetic), Section 1.4, line 132; sheet line 440-441.** (1/9)(1+2cos θ)² is one third of the Fejér kernel of degree 2. `it is one third of a Fej\'er kernel.`; sheet: `(one third of a Fej\'er kernel)`.
**C2 (cosmetic), Section 1.2, line 96.** [Iv2, Theorem 3] is stated for finite simple graphs: `be a finite simple graph without $4$-cycles`.
**C3 (cosmetic), Section 6, line 379.** STATUS.md says "no warnings", but the build gives five hyperref warnings (mathematics in a bookmark). `\section{Two moments and the threshold \texorpdfstring{$\frac13$}{1/3}}` removes all of them.
**C4 (cosmetic), abstract, line 45.** `If no $k\ne0$ has many representations together with $-k$` (k = 0 is allowed in Theorem 1.3).
**C5 (cosmetic), sheet, item (xix), line 412.** As in M4: `cross compression that are larger than $\mu(E)-\delta$, with $\delta>0$ depending on $R$ and $\mu(E)$.` in place of `cross compression near $\mu(E)$.`
With all fixes the paper has 15 pages instead of 14 (STATUS.md).

## Sources
- Fournier 1973, Theorem 6: I could NOT see the complete printed statement. The free PDF of the publisher and the copy at CORE refuse automatic access. The text layer that I could read breaks off inside the theorem, after "Then there are constants C, depending on δ, and K depending". It does confirm: P has frequencies ≤ 0, F has frequencies > 0, n_{k+1} ≥ (1+δ)n_k, |E| > 0. Remark 6 there gives the conclusion ‖F‖_2 ≤ C(∫_E|P+F|)/|E|, says that the hypothesis ‖P‖_2 ≤ ‖F‖_2 is used (it may be weakened to ‖P‖_2 ≤ B‖F‖_2, with larger K), and asks whether it can be dropped. The description in Section 1.3 agrees with all this. That K depends on E is not visible in the statement itself; the paper's wording is plausible, but this one point is still unconfirmed. A search engine summary that states the dependence is not a source.
- Companion papers [Iv1], [Iv2], [Iv3]: all theorem numbers and statements compared with the final versions (result: M1-M4, C2). Nazarov's sentence agrees with the quotation in these papers; I did not open the 1993 article, nor Mikheev, Hare, Fan, Zygmund and Saucedo-Tikhonov.
- Older uniform bound for separated spectra: two web searches, nothing found.

## Optional
1. Section 1.3: give Fournier's conclusion with the factor 1/μ(E) and a constant that depends only on δ (Remark 6 of his paper), after somebody has seen the printed page.
2. Sheet (xix): one sentence that Φ can be replaced by the indicator of a set with μ(E) = m (Proposition 8.3).
3. code/check_theorem_8_1.py: the variables rng, k, co in the first loop are not used.
