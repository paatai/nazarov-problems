Curated by Paata Ivanisvili

# Status of the paper "Two weights for Calderón–Zygmund operators: one doubling measure, and the condition of Cotlar and Sadosky"

**Status: DRAFT, version 0.96 (Wednesday 30 December 2026, 10:23 PT). Two paper audits pending.** main.tex md5 5b9741ac7294dff3ba3d0ab716eff352, 14 pages (the references begin on page 13). No version is published.

*Changes from version 0.95 (md5 880f20023ef22e5b2e693152e8803970, 10:19 PT):* only the literature. New paragraphs "What was known" and "Parts of the theorems are classical" at the end of Section 1.3, one sentence in Section 1.4 moved there, seven references. No statement and no proof was changed.

*Changes from version 0.9 (md5 176e854e8a62e4096e7ea9c570edf2ec, 10:11 PT), after the hostile audit of CS (final 10:14 PT, C1 to C5 valid):* Section 6.3 is new (Proposition 6.1: certificates for the system of all R_jR_k in R^3 exist for some unbounded weights, and are not necessary); in version 0.9 it said that nothing was known about the use of larger systems. In the introduction: the paragraph after Corollary 1.9, one sentence in Theorem 1.7 and in the abstract, two references in Section 1.4. New: Remark 5.1 (complex operators). Deleted: the remark on the span L (Hahn-Banach). Nothing else was changed.

## 1. Contents and sources

Sources: [B2] = exchange/n017_B2_audit_version.md (md5 d7fbb12a9f569eb9fb9da5818aa438b8), [CSt] = exchange/n017_CS_audit_version.md (md5 f95d4be2857daac9ea8d5b975650037e), the hostile audit of B2, the blind reconstructions of B2 and CS, and the hostile audit of CS (md5 9dc79f56e19340115cb7b2b3abfed3bc). Companion paper [IT] = two-weight-indicator-tests, version 1.0 (md5 4f66cb81fddea3d53ff98f2f08ef0edd).

| Paper | Source | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1.1, Corollary 1.2 (one doubling measure, all p) | [B2], B4, B5 | valid | S1: proved, level 1 (homogeneous kernels) |
| Proposition 1.3 (one Riesz transform, p = 2, moment condition) | [B2], B6, in the stronger form R2 of the hostile audit | valid (B6) | S2: proved, level 1 (B6) |
| Proposition 3.1 (dyadic model) | [B2], B7 | valid | S3: proved, level 1, every beta > 0 |
| Theorem 1.5 (one multiplier operator) | [CSt], C1 | valid | S1, S2: proved, level 1 |
| Theorem 1.6 (vector of Riesz transforms) | [CSt], C2; complete list of the annihilators from the blind reconstruction | valid | S3: proved, level 1 |
| Theorem 1.7 (systems in the plane) | [CSt], C3 | valid | not among the blind statements |
| Theorem 1.8 (Haar multipliers) | [CSt], C4 | valid | S4: proved, level 1 |
| Corollary 1.9 (no criterion of this kind) | [CSt], C5 | valid | S5: proved, level 1 |
| Proposition 6.1, existence | hostile audit of CS, Step 5 | found there | no |
| Proposition 6.1, non-existence | hostile audit of CS, Step 8 ("needs its own check") | found there | no |
| Remark 5.1 (complex operators) | hostile audit of CS, F3 | found there | no |

## 2. Where the paper differs from the sources (please check these places first)

1. *Proposition 1.3 and Section 2.4.* The moment condition (1.5) is assumed only for cubes centred at points of the support (R2 in the hostile audit of B2). So every line that is not orthogonal to the x_i-axis is admitted. The proof was derived again by the integrator; no other reader has seen it.
2. *Proposition 3.1.* Every beta > 0 and K = 22: in the example of [B2] the factor 2^{-k} for the numbers t is replaced by lambda^{-k}, lambda = 2^{1+beta}. (The blind reader proved the statement for every beta > 0 with a different example.)
3. *Section 5.1, 5.2.* The proofs are the shorter ones of the blind reconstruction (limits t -> 0+ and t -> infinity in (4.2); the identities (4.3)). The proofs in [CSt] (lines and circles; averaging over O(n), radial functions) are different, and also correct. The list (i)-(iii) in Theorem 1.5 is from [CSt], the complete list in Theorem 1.6 from the blind reconstruction.
4. *Remark 5.1* is F3 of the hostile audit, with a first step that fits the proof in Section 5.1. *Section 1.3.* The class of h is stated precisely: h(x)(x+i)^{-2} in H^1(R) (fix F1 of the hostile audit of CS). Section 4.2 contains the converse for n = 1: all annihilators of the Hilbert transform are of the form (1.8).
5. *Proposition 6.1 (Section 6.3).* Both parts are from the hostile audit of CS. The integrator derived them again. In the second part Korn's inequality and an integral over a thin cylinder replace the auditor's argument with monotone vector fields. Quoted: the lemma of Saint-Venant for distributions on R^3 and Korn's inequality.
6. *(1.2).* The upper bounds |x'-z|, |y'-z| <= C_2 s are derived from (1.1), not assumed. If w is doubling, only the first line of (1.2) is used.
7. *Credits.* Added: Cruz-Uribe and MacLellan (Studia Math. 2021), Theorem 1.3; Lacey, Sawyer and Uriarte-Tuero (Anal. PDE 2012), Theorem 1.24; Hytönen (2021), (1.1); for the torus Cotlar and Sadosky (Contemp. Math. 107) and Sadosky (MSRI Publ. 33), Theorem 3.5. Read by the integrator in the arXiv versions and in the survey of Sadosky; the Contemp. Math. paper itself was not read. Cotlar and Sadosky (Studia Math. 1975, last remark) and Cruz-Uribe, Martell and Perez (Adv. Math. 2007, introduction) are cited after the hostile audit of CS; the integrator could not open them. From the literature check (exchange/literature_check_N162_N017.md, Section 2): Sadosky 2008, p. 134 (quotation compared by the integrator with the journal file); Garnett and Jones 1978, Corollary 1.2; Bañuelos 2026, (2.7); Janson 1978, Uchiyama 1978; Lindberg 2017; Peng and Zhao 2004 (these are quoted from the literature check).

## 3. Quoted, not proved

[IT, Theorem 1.2] (all of Section 2); [IT, Theorem 1.4(ii) with Section 12.4, Corollary 1.3] (Proposition 1.3 only); [IT, Proposition 12.4], [GK, Theorem 1.2(c), Theorem 1.4] (comments only); the inequality of Fefferman and Stein for doubling measures; boundedness of the operators T_j on L^2 with an A_2 weight and of martingale transforms with a dyadic A_2 weight (Corollary 1.9 only); the theorem of Cotlar and Sadosky (motivation only).

## 4. What the paper does not claim

It does not say that a question is answered completely. Two arbitrary measures: open for one Riesz transform and p different from 2, and for p = 2 with tests on 1_R and x_i 1_R only. Proposition 3.1 is about the dyadic model only. Conditions of a different form than (1.7) are not excluded; discontinuous symbols are not covered, and larger systems for n >= 3 only in one example (Proposition 6.1).
