Curated by Paata Ivanisvili

# Paper audit 1 of `paper/exponential-polynomial-zeros/main.tex`

Audited version: draft 1, 399 lines, md5 cc387a94b7eb6a11a18986758c6b3dd8 (the version named in STATUS.md; the md5 27318d9e… of the task message was an earlier state of the same morning). Started 05:51 PT, first complete version 06:16 PT, final version 06:31 PT. Not opened: the report and the files of audit 2, every `blind_*` file of the target.

---

# 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 12.

- **Theorem 1, Corollaries 2–4, Proposition 5 and all lemmas: proofs complete and correct.** I derived every line and every constant again.
- **Problem 1 of 1992 is answered completely** (Corollary 2), and so is the question of 1993 (Corollary 3). I compared both with the sources.
- **Novelty:** no earlier source for (n−1) + O(Δr) with general complex frequencies found. "As far as we know … new" is justified.
- The one MAJOR issue is a false sentence on what is known for smaller radii (Section 1.3). It does not touch any proof.

`code_audit1/fixes.diff` (for `patch -p1` in the folder of the paper) contains all fixes; the result compiles without warnings, 9 pages. `code_audit1/optional.diff` (to be applied after it) contains a stronger statement with proof; it needs a second check before it is used.

---

# 2. Issues

## MAJOR

**M1. Section 1.3, "For smaller r we do not know whether more than n−1 zeros are possible at all".** This is false for every n ≥ 3. "Smaller" means Δr < π(n−1)/2. But the function that the next paragraph uses, Σ_{k<n} e^{ω^k z} = n·Σ_j z^{nj}/(nj)!, ω = e^{2πi/n}, has n zeros of equal modulus less than (2·n!)^{1/n}. This is 2.29 < 3.14 for n = 3 (true radius 1.8498), 4.85 < 14.14 for n = 10, and (1+o(1))·n/e against 1.57·n for large n. Proof: f(u) = Σ_j u^j/(nj)! satisfies f(0) = 1 and f(−2·n!) < −1 + 4/C(2n,n) < 0. (The companion paper lists the cases n = 3, 4 in its Section 8.1.)
*Fix:* the sentence is replaced by this example with its proof, and by "We do not know whether more than n−1 zeros are possible if Δr is a small multiple of n". Section 4.1 gets the consequence: the ε of the open question is at most 1/e.

## MINOR

| No. | Place | Issue | Fix (in `fixes.diff`) |
|---|---|---|---|
| m1 | 1.1, before the quotation of 1993 | There the z_j are not all zeros of p, but the zeros of the polynomial factor Q of p, which contains the zeros nearest to 0, and z ∈ [−½, ½]. Corollary 3 is stronger (all z, all zeros). | wording; "We answer both questions" says this, and stands after the reformulation |
| m2 | 1.2, Chebyshev excess | Khovanskii and Yakovenko assume that the convex domain is bounded | "bounded" added |
| m3 | after Proposition 5 | p_n(z) = (2i sin(z/(n−1)))^{n−1}. Voorhoeve uses (2cos z)^{n−1} in the same way (pp. 277–278). Credit is missing. | one sentence |
| m4 | 1.3, Pólya | exact place missing | p. 287 added (I read the original, see Section 5) |
| m5 | 1.4 | "of order n" is not defined for functions with multiple frequencies | definition added |
| m6 | 1.4 | 2(n−1) + (4/π)Δr for discs is stated by Voorhoeve himself, as Corollary 3.1 (p. 285), not only a consequence of his Theorem 3. The same page quotes Waldschmidt's bound. | references corrected |
| m7 | 1.4 and 4.1 | the bound n−1 for Δr ≤ 0.3358 is proved in [ESZ, Theorem 5.8] for sums of n exponentials, not for all p ∈ V_Q; the same for the distance n/40 in [ESZ, Theorem 6.3] | "for sums of n exponentials", theorem number; "such a sum" |
| m8 | 1.4, comparison of constants | the bound of Khovanskii and Yakovenko is missing: (8/π)(√n+1) ≤ 3500 for n ≤ 1.88·10⁶ | "and the bound of Khovanskii and Yakovenko is better if n ≤ 1.8·10⁶" |
| m9 | 1.5 | the divided difference is 1/N! times an average of p^{(N)}, and the factorial matters below. Also: divided differences and Hermite's formula were used for zero counts of solutions of linear equations by London and Schwarz (Trans. Amer. Math. Soc. 135 (1969), §3) | factor added; one sentence and one reference |
| m10 | Remark 4.4 | "which it calls open": the current version of [ESZ] has a note on its first page that refers to this paper | wording |
| m11 | bibliography, [Na2] | the English quotation comes from the author's English version, not from the published translation | "Quoted from …" with the archived address (I checked that it works and contains the sentence) |
| m12 | 1.4, novelty | Voorhoeve's thesis (Leiden 1977) was not seen and is not mentioned; a reader who knows the literature will ask | one sentence: not seen; Tijdeman's review of 1986 quotes from it the bound 2n + (4/π)Δr (see Section 5) |

One more small addition in `fixes.diff`: in the proof of Lemma 2.4 the term (m−j)·log(1−j/m) for j = m is 0.

---

# 3. Proof check

"Covered twice" refers to the hostile audit and the blind reconstruction of the result; the latter was not finished when I wrote this. So I checked everything line by line.

| Statement | Proof complete and correct? | Remarks |
|---|---|---|
| Lemma 2.1 | yes | Θ is a finite combination of derivatives in x at the roots, so it commutes with ∂_z and with the integral; Θ(Qg) = 0 needs exactly i < m_μ; L = 0 because p vanishes at the nodes with multiplicity |
| Lemma 2.2 | yes | n−k terms in F_k, \|κ_j\| ≤ M^{−j}Q₊, length 2πM. The product of the powers is (Mρ)^{N−k}ρ^{−N}. S does not depend on p. |
| Lemma 2.3 | yes | Jensen in T for fixed t; finite because b_j < N+1 |
| Lemma 2.4 | yes | also for n = 1 and j = n−1 |
| **Lemma 2.5** | yes | see Section 4.1 |
| Normalization | yes | both means lie in the respective discs; Q₁(D)f = e^{−μ̄z}(Q(D)p)(z+z̄) |
| **Step 1** | yes | see Section 4.2 |
| **Step 2** | yes | M\|z_j\| ≤ 8r, N ≥ 64r; m = N−k > N/2 ≥ 32r; exponent −0.6872·N + 0.75 < 0 for N ≥ 3 |
| End of the proof | yes | 190r + 1 ≤ 640r for r > 1/450; 2n < 1920r; 64e⁴ = 3494.28 |
| Corollary 2 | yes | open and closed discs |
| Corollary 3 | yes | also for \|z−z_j\| = 0 |
| Corollary 4(a), (b) | yes | (b) also if p(z_0) = 0 |
| Proposition 5(a) | yes | |
| **Proposition 5(b)**, progressions | yes | not covered twice |
| **Proposition 5(b)**, general | yes | not covered twice. Lemma 1.3 of the paper of 1993 is quoted exactly. The reduction (merging, shift, strip of width 2r+2ε) is correct. |
| **Lower bound (n−1) + Δr/π** for Δr ≥ π(n−1)/2 | yes | not covered twice; ⌊x⌋ ≥ x/2 for x ≥ 1 |
| **C ≥ 1, failure for δ > 1** | yes | not covered twice. n sides of length 2 sin(π/n) give (n/π)·sin(π/n)·r − O(log r) zeros. Pólya's theorem is quoted exactly. |
| **Real frequencies**: δ ≤ π/2 for open discs, failure for δ > π/2 | yes | not covered twice |
| **Remark 4.1** | yes | not covered twice; (K−1)/log K → 1 |
| Remark 4.2 | yes | M ≤ (2e(R+r)/r)^{n−1}e^{Δ(R+r)}m and the Blaschke factor 2rR/(R²+r²) are the ones of the source; the quotient of the logarithms is larger than 1 because (K²+1)/(2K) < K < 2e(K+1) |
| "Δr ≥ n/1500" in Section 1.4 | yes | Tijdeman's bound is better from Δr = (n−1)/1748 on |
| **Section 4.1**, matrix integral ⇒ at most n−1 zeros for r ≤ εn | yes | not covered twice. A = diag(z_j)/(εn), B = Λ, ζ = iε (up to the factor i in the frequencies); the criterion [ESZ, Theorem 4.3] has the same integral. For multiple frequencies one approximates and uses the theorem of Hurwitz, with a slightly smaller ε. |

---

# 4. The points of the task

## 4.1 Lemma 2.5
Σ|μ_k|² has n terms and Σ|z_j|² has N terms; both are used correctly. The centring is used three times: Σμ_k/ζ = 0, Σz_j/z = 0 and Σ_{j≥1}b_j = 0. The hypotheses give |μ_k/ζ| ≤ ½, |z_j/z| ≤ ½, |b_0| ≤ Mρ ≤ (N+1)/2 and |b_j| ≤ Mρ/2, so (2.3) applies to every term. The factor 2 in 2/M² comes from Q₊/Q₋ (upper and lower bound); B₊/ρ^N needs only the upper bound.

## 4.2 Step 1 and the constants
- 8n/M² = 480r; 4r²N/ρ² = 240r(1+q/n), and 240rq/n ≤ q/4 because r/n ≤ 1/960; β+β² = 0.01695; 4βr·nN/(N+1)² ≤ r/15. Sum ≤ 721r + q/4 + 0.017.
- log(4e/60) = −1.70805 and log 60 − ¼ = 3.84434. So log S ≤ 721r − 3.84q − 1.69.
- q = 0, r ≤ 1/450: 721/450 = 1.6022 < 1.69. q = ⌈190r⌉: 3.84·190 = 729.6 > 721.
- No quantity depends on p, and n enters only through terms that are O(r). There is no hidden loss e^{cn}: with Mρ = βn the product of the two losses is e^{O(r/β)}.

## 4.3 Multiplicities
Multiple zeros are repeated nodes in the formulas of Newton and Hermite–Genocchi; multiple frequencies are multiple roots of Q. Both are covered from the start. I also tested identity (2.1) numerically with multiplicities up to 4 (frequencies) and 5 (points).

## 4.4 Very small and very large radius
- r → 0: Step 1 gives at most n−1 zeros for Δr ≤ min(1/450, n/960). For n = 1 the bound is 0, correctly.
- r > n/960: Step 2 does not use Step 1 and has no restriction. For n fixed and r → ∞ the theorem gives 3500Δr; the truth is at most (1+o(1))Δr (Pólya).
- The two steps overlap correctly; there is no gap for n = 1, 2, where n/960 < 1/450.

## 4.5 The wording of Problem 1
**1992** (scan of the original, pp. 119–120): the translation is exact, including "неясно даже при l = 1", "не более A(l+n−1) нулей" and "вполне достаточно положительного решения". The question asks for one absolute δ, all n, all l ∈ ℕ, complex λ_j with |λ_j| ≤ 1. Corollary 2 is this statement; it also covers the stronger readings (closed discs, zeros with multiplicity). Nothing of the problem remains open.
**1993** (the author's English version, §4.1): the quotation is exact. For the meaning of z_j see m1. The inequality for all zeros implies it for a part of them, because the j-th distance can only grow. So Corollary 3 answers the question.

---

# 5. Literature

| Source | How seen | Result of the comparison |
|---|---|---|
| Nazarov 1992 | scan of the original | exact |
| Nazarov 1993, Lemmas 1.3, 4.2, 4.3, Proposition 4.1 | the author's English version | exact, except m1 |
| Tijdeman 1971 | text | (2.2) and (2.3) are as quoted; s = t large gives the bound with 1+ε. His Theorem 3 is of the same kind (N ≤ (1+ε)n for Δr ≤ n·e^{−c/ε}) and, as he says, improves a lemma of Gelfond (Ch. III, §4, Lemma III). |
| Voorhoeve 1976 | scan, pp. 277–285 | (2), Corollary 2.1, Theorem 3, Corollary 3.1; see m3, m6 |
| van der Poorten 1977 | text of pp. 26–28 | p. 28 is right for all three quotations |
| Khovanskii–Yakovenko 1996 | scan | Theorem 2, Lemma 4 with corollary, quotation of §3.4: exact, except "bounded" (m2) |
| Hayman 1973, Theorem 7 | text | exact |
| Brudnyi 2001, Theorem 1.2, Remark 1.4 | text | exact |
| Pólya 1920 | **original** (digital copy of the Bavarian Academy), pp. 285–290 | the statement is Section 2, p. 287: "Die Anzahl derjenigen Nullstellen …, die sich der zur besagten Seite senkrechten Richtung anschließen und einen absoluten Betrag unterhalb r haben, ist asymptotisch rs/2π bis auf einen Fehler, der durch lg r dividiert beschränkt bleibt". So item 4 of STATUS.md ("original not seen") can be changed. Pólya only sketches the proof; a survey (J. Heittokangas, K. Ishizaki, K. Tohge, Z.-T. Wen, arXiv:2202.01574, Theorem 2.5) states the same theorem and names Dickson for a full proof with O(1). |
| Friedland 2026, Lemma B.1 | text | exact |
| Novak 2022 | text | Theorem 1.2 states the non-vanishing; Theorem 4.9 covers orders d ≤ N; §4.7 begins "It remains to extend Theorem 4.9 into the unstable critical range, N < d ≤ tN²" and "The basic mechanism is easy to describe", and treats d = N+1, m = 0. The description in Section 4.1 of the paper is fair and exact. |
| Friedland–Yomdin 2013 (arXiv:1107.0039) | text | uses Nazarov's 4m + 7λr; nothing on Problem 1 |
| Novikov–Yakovenko 2023 (survey, arXiv:2302.03513, §3.5.1) | text | no better bound for general spectra; the question on the excess is not mentioned |
| [ESZ] | repository | Theorem D, Proposition 8.1, (8.2), Question 8.2, Theorems 4.3, 5.8, 6.3: numbers and statements are right; see m7, m10 |

**The thesis of Voorhoeve (1977)** is the only source that could contain more and is not accessible. There is new evidence that it does not: Tijdeman, who was the advisor, writes in his review of Turán's book (Bull. Amer. Math. Soc. 14 (1986), 318–322) that he had proved 3n + 4RΩ and that Voorhoeve, with a reference to the thesis, "obtained in a completely different way the upper bound 2n + 4RΩ/π". (I read this in a text extract, in which the formula is damaged by the recognition; it agrees with Corollary 3.1 of the paper of 1976.)

**Search for the bound (n−1) + O(Δr):** arXiv (11 queries), web (about a dozen, one in Russian), the works above, the titles of the works since 2015 that cite Tijdeman 1971 (29) and Voorhoeve 1976 (12), and Hayman's list of research problems (arXiv:1809.07200; Problems 2.28 and 2.29 of Turán are related, but do not ask this). The list of works citing Khovanskii–Yakovenko 1996 was not available today. One automatic summary claimed that the question on the Chebyshev excess had been answered in the survey of 2023 and in the preprint of Friedland; both texts contain no such statement (Friedland has C(n+Δr)). Nothing found. The bibliography agrees with Crossref (van der Poorten: with the table of contents of the volume).

---

# 6. Numerics (`code_audit1/checks.py`, output `checks.txt`)

Not used in the verdict. (1) The constants of Steps 1 and 2. (2) Identity (2.1) with multiple frequencies and points, relative error below 10^{−72}. (3) The n zeros of Σ_k e^{ω^k z} for n = 2,…,300: modulus 1.5708, 1.8498, 2.2214, 2.6073, …, 111.76. (4) The functions g_b of `optional.diff`. (5) The number of zeros of Σ_k e^{ω^k z} for large r against (n/π)·sin(π/n)·r. `chain.py` (output `chain.txt`) tests the chain "product ≤ bound of Lemma 2.5 ≤ bound of the step" and the bound for log S in 25 cases of Steps 1 and 2 (frequencies and zeros in discs, on circles, at two points, on segments); it holds in each.

---

# 7. Optional strengthening (`code_audit1/optional.diff`, after `fixes.diff`; second check needed)

1. **The order of the term CΔr.** For every θ > 1/e there are c > 0 and n_0 such that for n ≥ n_0 and Δr ≥ θn the maximal number of zeros in a closed disc of radius r is at least (n−1) + cΔr. (The paper has this for Δr ≥ π(n−1)/2.) The example is g_b(z) = Σ_k ω^{−bk}e^{ω^k z} = n·Σ_j z^{nj+b}/(nj+b)!: b zeros at 0 and n zeros of equal modulus less than (2(n+b)!/b!)^{1/n}, which is (1+o(1))·(n/e)·(1+β)^{1+β}β^{−β} for b/n → β. Complete proof in the diff.
2. **The constant.** With Voorhoeve's bound for Δr > n/960 instead of Step 2 one gets C = 962. One sentence.

---

# 8. Form

- Author line, PDF author, acknowledgments: as required; no other names of tools or companies, no e-mail address. No internal jargon.
- All 14 references are cited. No undefined references, no warnings, no overfull boxes.
- The abstract claims nothing beyond the theorems.
- STATUS.md: the numbers are right; item 4 can be changed (Pólya).

Final version 06:31 PT, 22 December 2026. md5 of `fixes.diff`: b537b5d351c84cbd10c453eeaaa37dd2; of `optional.diff`: 52bd3358f06a12c536524db2733c58c2.
