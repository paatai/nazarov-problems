Curated by Paata Ivanisvili

# Paper audit 1: `paper/coloured-noise-factorization`

22 December 2026, Pacific time. Written without opening the files of audit 2.

| | |
|---|---|
| Paper | *The factorization formula for Brownian polymers in random fields correlated in time*, draft 1, 20 pages |
| Audited `main.tex` | md5 `8176290b698af727b9c4374359c55021`, the same at the end of the audit |
| Version named in the order | md5 `a1c438d6356c4dcc6c7293515840a9bf`. It differs from the audited one in two sentences after Theorem 3 only, so the verdict holds for both |
| `code_audit1/fixes.diff` | md5 `127ea98c30c5eba0392738002c12311c`; `patch -p1` in the paper folder; result 21 pages, no warnings |
| `code_audit1/optional.diff` | md5 `9ba56a1a9b7e24241f94d80282192ed8`; to be applied **after** `fixes.diff`; result 24 pages, no warnings. **New mathematics: needs a second check before it is used** |

## 1. Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 1, MINOR 15

Every proof is complete and correct; I read all of them line by line. The only MAJOR point is a missing reference. No theorem, constant or exponent changes.

## 2. The special points of the order

- **Correlation in time.** Finite range in class (F), exponential decay in the classes (G) and (M). The abstract and Section 1.2 say so. Decay like a power is named as open (Section 1.6).
- **Second moments for disorder that is not independent in time.** There is no martingale argument, and none is needed. The proof rests on the exact identity (3.4): between two clusters the weights of the two paths separate into products of means. I re-derived (3.3) and (3.4) for all three classes and tested them with my own code in rational arithmetic (13 examples, broken index sets included; `identity_test.py`). The passage from (3.4) to Lemma 5.2 is correct, also for paths that end inside the last cluster.
- **Uniformity in the end point.** Theorem 3(a) is uniform for |v − m| ≤ c₁, that is, up to a ballistic distance. Theorem 3(b) is uniform for |y − x − m(t−s)| = o(t−s), with a polynomial rate for every σ < 1.
- **The two factors.** (a) has the infinite limits tilted by θ(v), (b) the untilted ones. Both are defined in (1.4) and Theorem 2; the definitions are consistent with the proofs.
- **Small β or the whole weak disorder region.** The theorems are for small β, and the paper says so in the abstract. It names all β in the L² region as open for these fields.
- **The remark on L¹ (Theorem 4, Remark 10.1).** Correct. Theorem 4 says nothing if β_{L²} = β_c. For the model (1.9) strict inequality is only expected; for the lattice model it is known.
- **What was asked.** Remark 2 in Section 1 of Hurth–Khanin–Navarro Lameda–Nazarov (opened, arXiv:2107.12738) says: "We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would need to assume that the correlations of the disorder field … are decaying sufficiently fast." No class of fields and no range of β is named. The paper gives such a formula (L¹ error, polynomial rate, every σ < 1) for three classes and small β. The theorem of the source covers its whole L² region, so in that respect the answer is not complete. The paper does not claim more than it proves.

## 3. Statements and proofs

| Statement | Checked once or twice before | My result |
|---|---|---|
| Section 2 (i)–(iii) | – | correct |
| Lemma 3.1 (identities) | twice | correct; own exact test |
| Lemma 3.2 (bounds; all three classes) | twice | correct |
| Lemmas 3.3, 3.4 | twice | correct |
| Lemma 4.1, independence of h | twice | correct |
| Lemma 4.2, both frequency ranges | twice | correct |
| Theorem 1 | twice | correct |
| Lemmas 5.1, 5.2 | twice | correct, also the last statement of Lemma 5.2 and the backward version |
| Lemma 6.1, limits, rate T^{−γ/2} | twice | correct |
| Theorem 2, continuity in the tilt (exponent ϑ) | blind proof and one reading | correct |
| Proposition 7.1, Theorem 3(a) (exponent ϑ/2) | blind proof and one reading | correct (see finding 13) |
| Theorem 3(b), (1.8) | blind proof and one reading | correct |
| Propositions 9.1, 9.2 | twice | correct |
| Proposition 9.3(a)–(c) | (c) twice, (a), (b) once | correct |
| Theorem 4 | twice | correct |
| **Remark 10.1** | once | correct: conditional independence, a_n(z), renewal argument, the factor 1/(1+λ_β), Cauchy–Schwarz over at most (2n+1)^d points |

## 4. Findings

The exact old and new texts are in `fixes.diff`. Line numbers are those of the audited file.

**MAJOR**

1. **Line 182 (Section 1.4). The closest known theorem in continuous space is missing.** L. Gerolla, M. Hairer, X.-M. Li, *Scaling limit of the KPZ equation with non-integrable spatial correlations*, Nonlinearity 39 (2026), no. 11, 115016 (arXiv:2407.13215), Theorem 1.5: for noise that is white in time, with spatial covariance of order |x|^{−κ}, 2 < κ < d, and small β, the point-to-point function divided by the heat kernel is Z⃗·Z⃖ up to an error of order T^{−μ}(1 + T^{−1/2}|y−x|) in L^p, for every p < ∞, μ = 1/2 − 1/κ. These are two infinite limits, a polynomial rate, the range σ < 1 − 1/κ, and the same threshold for the decay in space as here. The noise is white in time, so the theorems of this paper stay new, but the reader must be told.

**MINOR: credit**

2. Lines 165 and 169. The model (1.9) and its critical value have no reference. Both are due to C. Mukherjee, A. Shamov, O. Zeitouni, Electron. Commun. Probab. 21 (2016), Paper No. 61; Corollary 2.3 there defines β_c by uniform integrability, as here. Both companion papers cite it.
3. Line 186. "A renewal approach to path measures as in [BS05] is due to Polzer" is wrong. It is due to Mukherjee and Varadhan (Comm. Pure Appl. Math. 73 (2020), 350–383) and was continued by Betz and Polzer (ibid. 75 (2022), 2345–2392). Polzer's own introduction says so.
4. Line 184. The text names a central limit theorem for the path measure only for Betz–Spohn and Mukherjee. Gu, Ryzhik and Zeitouni prove one, too (Section 4.2 of the arXiv version).
5. Line 184. Dunlap, Gu, Ryzhik and Zeitouni: Theorem 1.3 is missing. The solution with macroscopic data is close to a deterministic function times the solution with constant data. For fields correlated in time this is the statement closest to a factorization.
6. Line 182. Cosco, Nakajima and Nakashima state the range |y−x| = o(t−s) in Remark B.2. Their printed bound gives only σ < 3/4, so the sentence of the paper is right, but their claim should be mentioned. For the diffusive scale add Comets, Cosco and Mukherjee (2020), Lemma 2.3.
7. Line 182. The first factorization beyond the L² region is due to S. Junk (J. Eur. Math. Soc. 2025, arXiv:2307.05097, Corollary 1.6; σ < 3/4), before Junk and Lacoin.
8. Line 182. Shmalo's preprint, cited for the failure in L¹, also states the positive result for the Poisson environment in the whole weak disorder region (Theorem 1.3).
9. Line 184. J. Chen, arXiv:2412.14712 (unrefereed): free energies of lattice polymers in fields correlated in time.

**MINOR: statements and wording**

10. Line 165. "Cannot hold in the whole region of weak disorder" is proved for the model (1.9) only if β_{L²} < β_c. New: "between the L² threshold and the critical value".
11. Line 157. "In general both changes are necessary." For the mean this is Proposition 9.3(b). For the drift the paper proves only m ≠ 0, not that the formula without the shift fails. The sentence is weakened in `fixes.diff`; a proof of the full claim is in `optional.diff`.
12. Line 182. "Both properties fail for fields that are correlated in time": add "in general".
13. Line 564 (proof of Proposition 7.1). The bound Ce^{εN} for the mass of the full paths needs the factor (2πT)^{−d/2} in the bound for p_T(y−x); otherwise a factor T^{d/2} is left over.
14. Line 51 (abstract). The formula of the source has the transition probability as a factor. The abstract omits it and later says that the mean "takes the place of the heat kernel".
15. Line 159. State where a Gaussian kernel is allowed in place of the mean: |y−x−mT| = o(T^{2/3}), by Theorem 1(c).
16. Line 36. The macro `\Var` is not used.

Form: the author line, `pdfauthor` and the acknowledgment sentence are as prescribed. There are no undefined references, no uncited entries and no non-ASCII characters.

## 5. Optional additions (`optional.diff`)

Each has a complete proof. **They have had no second check.**

- **O1, Proposition 6.2.** The limits in Theorem 2 are positive almost surely. Section 1.6 calls this unknown. Idea: Z_{x,s} is an average of the variables Z_{z,s+1} with positive weights, so the event {Z = 0} is invariant under time shifts, and the shifts are mixing.
- **O2, Proposition 10.1.** The case β = β_{L²} of the model (1.9), which Section 1.6 calls open. If β_{L²} < β_c, the L¹ formula with infinite limits **holds for d ≥ 4 and fails for d = 3**. The mean of the product of the two limits exceeds 1 by at most Ct^{1−d/2}(1 + S(t)), where S(t) grows at most like t^{1/2}, t/log t, t for d = 3, 4, ≥ 5. Part (a) uses Theorem 3 of [GS26]. The three growth rates were confirmed numerically in a solvable example (`threshold_test.py`).
- **O3, Proposition 9.3(d).** The drift is necessary: for the fields ξ_w, w ≠ 0, of Proposition 9.3(a) the formula with the two untilted limits is false for y = x.

## 6. Literature

- **Opened:** the source; Dunlap–Gu–Ryzhik–Zeitouni; Gu–Ryzhik–Zeitouni; Cosco–Nakajima–Nakashima; Comets–Cosco–Mukherjee; Vargas; Lacoin; Mukherjee–Shamov–Zeitouni; Gerolla–Hairer–Li; Junk; Junk–Lacoin (both); both preprints of Hurth–Khanin–Navarro Lameda; Comets–Cosco; Shmalo; Chen; Polzer. Theorem numbers and quotations in the paper agree with them. The arXiv or preprint versions were used.
- **Companion papers:** the statements quoted from `global-solutions-weak-disorder` (Theorem 3) and `continuous-factorization` agree with those papers.
- **Bibliographic data:** all journal entries agree with Crossref or zbMATH.
- **Not opened:** Sinai, Finner, Betz–Spohn, Birkner–Sun, Berger–Toninelli, Ioffe–Velenik and Mukherjee 2022. What the paper says about the first five agrees with the works that I opened or needs no source (the inequality of Finner is proved in the paper).
- **Not verified:** Kifer 1997. The publisher's page could not be opened. The source confirms Theorem 6.1, the continuous setting and the diffusive scale, but not the hypothesis "independent on disjoint time intervals". For Boldrighini–Minlos–Pellegrinotti only the bibliographic data were checked.
- **Search for earlier work** (arXiv, and the papers that cite the source, Dunlap et al. and Gu et al.): no factorization formula for the point-to-point function in a field correlated in time was found.

## 7. Outside this paper

`paper/continuous-factorization` does not cite Gerolla–Hairer–Li either. It lists "the polynomial rates for 3/4 ≤ σ < 1" as new. Theorem 1.5 there gives a polynomial rate for σ < 1 − 1/κ, small β and covariances of exact order |x|^{−κ}, κ < d; for d ≥ 5 this can exceed 3/4. Covariances with compact support do not satisfy its hypothesis as printed, but as far as I can see the proof uses only the upper bound for the covariance. That paper should cite the theorem and qualify its claim.
