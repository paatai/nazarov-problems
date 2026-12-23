Curated by Paata Ivanisvili

# Paper audit 2 of version 3 — `paper/semi-one-sided` (problem N134)

Audited: `main.tex` md5 `47ea70094b498a3a327ee1ddcc85a447`, `main.pdf` md5 `93a8c291b0c26b80d1e2375137b560ab`, 24 pp.; the file did not change during the audit. Work: December 21, 2026, 23:24 PT to 23:41 PT. The other auditor's files were not opened. The proofs of Section 10 and of Proposition 8.1(c) were re-derived before the reports of `targets/semi-one-sided-2/` were read.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.** All statements that are new or changed in version 3 are correct, with complete proofs. The fixes are changes of wording; no statement of a theorem, proposition or lemma and no constant changes. `code_audit2_v3/fixes.diff` contains all of them (applies with `patch -p1`, three pdflatex runs without warnings, 24 pp.).

## 2. Issues

| No. | Class | Place | Issue | Fix (exact texts in `fixes.diff`) |
|---|---|---|---|---|
| 1 | MINOR | Remark 10.2, first sentence | "no index is exceptional" is false with the definition in Step 3. Example: k = (2,4), F = the comb {cos 4πx > 0} plus one cell of length 1/32; then \|F\| = 17/32, u_0/u_1 = 1.78 > 3/2, so j = 1 is exceptional, although v(t) ≥ 1/16 for all t. The proof in the remark does not use the sentence. Also "the exponent can be improved" is not true for ν close to ½: ν(2ν−1) > 1/64 only for ν > 0.5152 | "then v(t) ≥ 2ν−1 > 0 for every t, so every head coefficient can be estimated by one rotation, and Steps 2 and 3 are not needed. The exponent obtained in this way is better than that of Theorem G unless ν is close to ½." |
| 2 | MINOR | § 1.3, after Theorem G | "For sets of measure larger than ½ the exponent is better (Remark 10.2)": for the same reason Remark 10.2 alone does not give this for ν < 0.515; part (ii) does (exponent ν⁴/4 for ½ < ν ≤ ⅔, ν³/4 for ν > ⅔) | "(part (ii) and Remark 10.2)" |
| 3 | MINOR | § 1.5, Kozma–Olevskii | The rotation in Theorem G is t = s/D_j with s chosen by averaging; it need not be small. The rotations of Kozma and Olevskii are small (β = 2^{−k}, k large) | "a rotation that cancels the terms farthest from N, was used, with small rotations, by Kozma and Olevskii" |
| 4 | MINOR (credit) | § 1.5, same paragraph | Kozma and Olevskii also say that the shift can be used when Q is very fast increasing. Such Q need not satisfy the condition of Theorem G, so this belongs to a fair comparison | "they remark that the device also works when the negative part increases very fast," inserted before "and they ask" |
| 5 | MINOR | § 2.5, first sentence | "All results except Proposition 1.1 are proved from the following lemma" is not correct: Theorems E and G and Propositions 9.5 and 9.6 do not use Lemma 2.6 | "All results on Problem Q except Propositions 1.1 and 9.5 are proved …" |
| 6 | MINOR | § 9.4 ("The remaining case") and § 11, question (1) | The list of open cases overlooks Remark 10.3. Example: k_j = 2^j + 1 violates the gcd condition, but all k_j are odd, so Remark 10.3 with m = 2 covers this head for every F with \|F\| ≥ ½ + c | "apart from the cases with \|F\| > ½ in Remark 10.3"; in § 11 a parenthesis |
| 7 | MINOR | Reference [KzO] | The quotation agrees word for word with arXiv:1202.5538; the published version was not compared | "(quoted from this version)" |

No action needed: Nakazi precedes Nazarov alphabetically, but the list is ordered by labels.

## 3. What was checked

**Lemma 10.1.** Correct. After scaling to R = 1, Jensen on S and on 𝕋∖S gives log|ĝ(l)|² ≤ s log σ² + (entropy ≤ log 2); σ ≤ 1 allows every κ ≤ s.

**Theorem G, line by line.**
- *Hypothesis.* D_{j−1} = gcd(k_j, D_j), so (10.1) says that D_{j−1} is a proper divisor of D_j; hence k_n ≥ 2^{n−1}. The two sufficient conditions in the text are correct. The condition passes to subsets of {k_1,…,k_n}, so coefficients that happen to vanish do no harm. For n = 1 it is empty.
- *Step 1.* ĝ(k) = (e((k−N)t) − 1)ĥ(k); D_j | k_i for i > j; the lowest surviving position is N−k_j. ‖g‖ ≤ 2, and the norm on F∩(F−t) is ≤ 2ρ. (10.2) and |a_n| ≤ √2ρ^ν are correct.
- *Step 2.* v(t) = Σ|c_m|²e(mt). The mean value is 2u_j − Σ_{m≡k_j}|c_m|² − Σ_{m≡−k_j}|c_m|². Both classes consist of multiples of D_{j−1} that are not multiples of D_j, so each sum is ≤ u_{j−1} − u_j, also if k_j ≡ −k_j. The lower bound 4u_j − 2u_{j−1} is correct.
- *Step 3.* ∏u_{j−1}/u_j = u_0/u_{n−1} ≤ 1/ν and each factor is ≥ 1, so b ≤ J_ν. For the other j the mean value is ≥ u_j ≥ ν², and with v ≤ ν and |e(k_jt)−1|² ≤ 4 the chosen t has |e(k_jt)−1| ≥ ν^{1/2}, v(t) ≥ ν²/4. (10.4) is correct, also for j = n.
- *Step 4.* 1 + 2√2 < 4. The order i_1 > … > i_b removes the lowest remaining position first, as Lemma 10.1 requires. The case σ_r ≥ 1 is treated correctly, since then all later σ are ≥ 1.
- *Step 5.* σ_b^ν = (1+√2)^{ν+…+ν^b}σ_0^{ν^{b+1}} ≤ (1+√2)^{ν+…+ν^{J_ν}}σ_0^{ν^{J_ν+1}} if σ_0 < 1. For ν = ½ the constant is 3.389 < 4 and the exponent is (1/16)(1/4) = 1/64. For general ν the constant is 4√2 < 6 and the exponent ν^{J_ν+3}/4. The reduction to |F| = ν (case |F| ≥ ν) is correct because all hypotheses pass to subsets of F.
- *Consequence.* 4n^{1/8} ≤ 4ⁿ, so (L\*) holds for these heads with C = 4, ϑ = 1/64.

**Remarks 10.2–10.4.** Correct except for the sentence in issue 1. In Remark 10.2, ⌊q/2⌋/q ∈ [⅓,½] gives |e(k_jt)−1| ≥ √3; 1 + 1.64 < 3; √2·3^{3/4} = 3.224 < 4; the outer function shows that no exponent larger than |F| is possible. In Remark 10.3 the average over m rotations keeps exactly the class of N modulo m. In Remark 10.4(b), F∩(F−t) = ∅ for all useful t. In (d), k_n ≤ (3/2)ⁿ < 2^{n−1} for n ≥ 3, and ⌊2.25x⌋ ≥ 2⌊x⌋ gives at most two terms per dyadic scale. For every m ≤ 200 some ⌊(3/2)^j⌋ with j ≤ 2200 is divisible by m, so Remark 10.3 does not cover this head uniformly in n for |F| ≤ 0.995; the statement that none of the results covers it is fair.

**Proposition 8.1(c), Lemmas 2.2(b) and 2.6.** Correct. {g ≠ 0} lies in the image of ωE, so |F| ≥ 1 − ω|E|. With a′ = a/(2(1−ν)) ≥ a (this needs ν ≥ ½) one has ω ≤ (1−ν)/a and |F| ≥ ν. 2u + u_3 = 1. The number of head terms is ≤ 4(1+η′)a′(b+|λ|) = 2(1+η′)a(b+|λ|)/(1−ν). The coefficient of ab is 2(1+η′)log C/(1−ν) − ϑC_Q/2 < 0. The special cases 8 log C/ϑ and 16A (from C = e^{2ε}, ϑ = ε/A) are correct.

**New sentences in the abstract and in §§ 1.3–1.6, 8, 9.4, 11.** Consistent with the theorems and with the problem sheet. The paper says in the abstract, in § 1.3 and in Remark 10.4(c) that Theorem G gives no new case of the question. No sentence that calls the lacunary head open is left. All 18 rows of the table in `REVISIONS.md` agree with the diff, and the diff contains no other change.

**Credits, opened in the source.**
- G. Kozma, A. Olevskii, arXiv:1202.5538, end of § 4: the definition, the example {−2ⁿ} ∪ ℤ⁺ with the shift 2^{−k}, and the quoted question with the sentence on Nazarov are there. Bibliographic data correct (Crossref).
- T. Nakazi, Studia Math. 78 (1984), 7–14: the paper computes τ_n(w) = inf ∫|1+f|²w over trigonometric polynomials f with frequencies −n,…,−1,1,2,…, for w^{−1} ∈ L¹. The largest |ĥ(N)| for the full block and ∫|h|²w ≤ 1 is τ_n(w)^{−1/2}, and here w is bounded above and below. So the parenthesis in Section 8 is correct. Bibliographic data correct (Crossref).
- A search for later work on "Privalov spectra" and for a quantitative version of the argument found nothing.

**Whole text.** Read once. Apart from issue 5 no inconsistency between old and new parts was found. All references resolve, and all items of the bibliography are cited. House style: author line, pdfauthor and the acknowledgment sentence as prescribed; no other mention of tools or companies; no e-mail address.

## 4. Numerical tests (evidence only)

`code_audit2_v3/check_thmG.py`; 36 248 checks, 0 failures.
- *Steps 2 and 3* with exact rational v(t): 4000 random sets F (unions of cells of grids with 12 to 60 cells) with 13 small heads, and 1500 random heads with entries ≤ 60 that satisfy (10.1).
- *Extremal functions* in ball arithmetic: for ρ = 10^{−10}, 10^{−40}, 10^{−120}, |F| ∈ {¼, ⅓, ½, 7/12, ¾} and combs with an exceptional index, the largest |ĥ(N)| and |a_j| for tails of degree 24 to 40 were computed up to a factor √2 from the inverse Gram matrix and compared with (10.2), (10.4), (10.5), both parts of Theorem G and Remarks 10.2, 10.3. No violation.
- *Size of the true exponent* (`check_exponent.py`, 1904 checks, 0 failures). For combs with an exceptional index (tails of degree up to 120, ρ = 10^{−5}, 10^{−10}, 10^{−20}) and for all 80 sets of 6 of 12 cells up to rotation (head {N−1, N−2, N−4}, tails of degree 40, ρ = 10^{−8}) one finds log|ĥ(N)|/log ρ ≥ 0.22. So these examples are far from the exponent 1/64; the paper does not claim that it is sharp.
- The authors' script `code/check_v3.py`, rerun from a copy: 20 of 20.

## 5. Optional addition (not part of the fixes)

`code_audit2_v3/optional_privalov.diff`, to be applied after `fixes.diff`: a Remark 10.5 with proof and one sentence in § 1.5. *If D_j = gcd(k_{j+1}, k_{j+2}, …) does not divide k_j for all large j, then {−k_j} ∪ {0,1,2,…} is a Privalov spectrum.* This contains the example of Kozma and Olevskii and is a partial answer to their question. The version for f ∈ L² is the "possible addition" in `STATUS.md`; I checked it, and it is correct. The version in the diff is for pointwise convergent series, as in the definition of Kozma and Olevskii; its proof uses in addition the theorems of Abel and Privalov for power series. It needs one more reading before it is used.
