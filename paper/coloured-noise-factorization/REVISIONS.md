Curated by Paata Ivanisvili

# Revisions — paper/coloured-noise-factorization

## Final version (22 December 2026, 05:32 PT): fixes of the two paper audits

From draft 1, the audited text (`main.tex` md5 8176290b698af727b9c4374359c55021, 856 lines, 20 pages, 24 references), to the final text (md5 93fd4180e389a2727be71b1db433a4fd, 869 lines, 21 pages, 31 references).
Audit 1: ACCEPT WITH FIXES, fatal 0, major 1, minor 15 (points 1–16). Audit 2: ACCEPT WITH FIXES, fatal 0, major 2, minor 5 (points M1, M2, m1–m5). All 23 points are applied. No theorem, lemma, constant, exponent or number of a statement changed. In the proofs only two sentences changed, both in the proof of Proposition 7.1.

"1-7" is point 7 of audit 1, "2-M1" is point M1 of audit 2.

| Request | Place | Change |
|---|---|---|
| 1-1 (major) | Section 1.4, Independent environments | new: Gerolla, Hairer and Li (2026), Theorem 1.5: noise white in time, spatial covariance of exact order abs(x)^(−κ), 2 < κ < d; two infinite limits, polynomial rate for σ < 1 − 1/κ |
| 1-2 | Section 1.3, model (1.9) | the model and the number β_c are credited to Mukherjee, Shamov and Zeitouni (2016), Corollary 2.3 |
| 1-3 | Section 1.4, Methods | the renewal approach to path measures is due to Mukherjee and Varadhan (2020), then Betz and Polzer (2022) and Polzer |
| 1-4 | Section 1.4, Fields correlated in time | the central limit theorem for the path measure is also in Gu, Ryzhik and Zeitouni |
| 1-5 | the same | Dunlap, Gu, Ryzhik and Zeitouni, Theorem 1.3 |
| 1-6 | Section 1.4, Independent environments | Comets, Cosco and Mukherjee (2020), Lemma 2.3 (diffusive scale); Remark B.2 of Cosco, Nakajima and Nakashima states the range abs(y−x) = o(t−s) |
| 1-7, 2-M1 (major) | the same | the first factorization beyond the L² region is due to Junk (2025), Corollary 1.6 |
| 1-8 | the same | the preprint of Shmalo also states the positive result for the Poisson environment (Theorem 1.3) |
| 1-9, 2-m2 | Section 1.4, Fields correlated in time | preprint of Chen (2024), Theorems 2.4 and 2.5 |
| 1-10 | Section 1.3, Beyond the L² region | "between the L² threshold and the critical value of weak disorder"; before: "in the whole region of weak disorder" |
| 1-11, 2-M2 (major) | Section 1.3, after Theorem 3 | "In general the first change is necessary; for the second one we show only that in general the drift is not 0"; before: "in general both changes are necessary" |
| 1-12 | Section 1.4 | "For fields that are correlated in time both properties fail in general"; before: without "in general" |
| 1-13, 2-m4 | proof of Proposition 7.1, second paragraph | the factor (2πT)^(−d/2) in the bound for p_T(y−x), and the lower bound for the normalizing number as the second reason |
| 1-14, 2-m1 | abstract | "divided by the transition probability of the walk"; the mean "takes the place of the transition probability" |
| 1-15 | Section 1.3, (i) | where a Gaussian kernel may stand in place of the mean: abs(y−x−mT) = o(T^(2/3)), by Theorem 1(c) |
| 1-16 | preamble | an unused macro is removed |
| 2-m3 | Section 1.6 | "We do not discuss whether the limits … are positive almost surely", with the reference to Theorem 1.1 of Dunlap, Gu, Ryzhik and Zeitouni; before: "We do not know whether …" |
| 2-m5 | proof of Proposition 7.1, case (3) | the cut is in the middle of the blocks of G_i between I_L and I_R, not at the block mid |

**Three small changes that no audit asked for**

| Place | Change | Reason |
|---|---|---|
| Section 1.6 | "For the model (1.9) we do not treat the case β = β_{L²}"; before: "… is open" | `code_audit1/optional.diff` contains a proof for this case. It has had no second check, so the paper neither uses it nor calls the case open |
| Section 10, before the proof of Theorem 4 | the argument that the set of these β is an interval is credited to the proof of Corollary 2.3 of Mukherjee, Shamov and Zeitouni | it is the same argument |
| reference [MV20] | the corrigendum and addendum (75 (2022), no. 7, 1642–1653) is added | Crossref |

**What was checked during the merge.** Each changed passage was compared with its source: the statements named in 1-1, 1-2, 1-4 to 1-9 and 2-m3 were read in the arXiv or preprint versions; for 1-3 the introduction of Polzer's paper and the abstracts of the other two. The data of the new journal articles were compared with Crossref. The two changed sentences in the proof of Proposition 7.1 and the new sentence of 1-15 were derived again. The final PDF was read once from beginning to end.

## Draft 1 (22 December 2026, 04:49 PT)

First complete version; its sources are listed in `STATUS.md`.
