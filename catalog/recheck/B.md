# Literature re-check, batch B (worker bc-d7ea033b-a730-52df-84de-54a7c4695ee9)

Saved verbatim from the worker's final report (continuation run, 2026-12-21 UTC). Instructions: `catalog/recheck/INSTRUCTIONS.md`.
Coordinator decisions are recorded in `catalog/recheck/LOG.md`, not here.

---

N037: NO CHANGE - necessity of the Jones-energy criterion for general measures with 1<m<n−1 is still open; the only new item is the AD-regular-only claim already recorded under N046.

N038: CLAIMED (unrefereed AI-assisted claim) - a Dec 14, 2026 AI-assisted preprint claims c·(log n)/n ≤ Fav(K_n) ≤ B·(log n)/n. Its authors have not fully rebuilt its formal proof. If correct, this answers the question with p = 1. The human-written bounds are still (log n)/n ≲ Fav(K_n) ≲ n^{−1/6+δ} (n^{−1/5+u} unrefereed). The status would move from STILL OPEN to UNCLEAR.

N040: CLAIMED (unrefereed AI-assisted claim) - besides the recorded formalized p = 0.2500912 claim, the same Dec 2026 AI-assisted preprint would give every p < 1; there is no human-written proof of any p > 1/4.

N041: NO CHANGE - the Mateu–Prat–Verdera conjecture for s ∈ (1, d−1) \ ℤ is still open; no new work found.

N044: SOLVED (preprint) - Grigoriadis–Paparizos–Psaromiligkos (arXiv:2610.32922, Oct 2026), Theorem 1 and Proposition 3.1. They prove A₂ ⇒ log w = u + Hv with ‖v‖∞ < π/2 directly, using a superharmonic-function estimate and Hahn–Banach, without the boundedness of H on L²(w). The proof is on the circle (standard transfer to ℝ) and is not constructive.

N045: NO CHANGE - unboundedness of R^s for non-integer s ∈ (1, d−1) is still open; nothing new since 2019.

N046: CLAIMED (unrefereed AI-assisted claim) - status unchanged. New reception: a Nov 2026 preprint calls the AI-generated preprint "claimed" and notes an uncited debt to Jaye–Nazarov–Tolsa, and a Dec 2026 preprint cites it as having treated the range. No independent human check found.

N047: NO CHANGE - Eiderman's Dec 7, 2026 seminar abstract says the maximum principle is open in general (latest results from 2018); the project's partial result is not anticipated.

N049: NO CHANGE - v2 (Nov 8, 2026) of Merlo–Mourgoglou–Puliatti still says the unbuffered fixed-truncation theorem in the full range is unknown; nothing newer.

N050: NO CHANGE - the H^n(E) < ∞ (non-AD-regular) version in codimension > 1 is still open; the AI-generated claim covers only AD-regular measures.

N051: NO CHANGE - flatness of n-AD-regular reflectionless measures for 2 ≤ n ≤ d−1 is still open (Tolsa, ICM 2026, Question 4.10).

N052: NO CHANGE - Jaye–Nazarov Question 1.2 (a) and (b) are still open; the latest partial result (Chen–Liu–Liu, Sept 2026) is already recorded.

N053: NO CHANGE - there is no AD-regular purely unrectifiable example for z̄/z², and no rectifiability theorem; the project's partial result is not anticipated.

N054: NO CHANGE - there is no characterization of measures whose principal-value Cauchy transform vanishes a.e.; the latest statement is still Jaye–Nazarov 2018.

N055: NO CHANGE - Jaye–Nazarov Question 10.4 is not addressed by any later work; the project's partial result is not anticipated.

N056: NO CHANGE - no work addresses whether homogeneous odd kernels alone force the Wolff energy bound.

N058: NO CHANGE - there is no proof of (iii)⇒(ii) or (ii)⇒(i) that avoids the energy conditions.

N060: NO CHANGE - there is no classification of reflectionless measures for s ∈ (d−1, d) without growth control; the project's partial result is not anticipated.

### N037 (P049-Q1): Multidimensional curvature-type criterion for L²-boundedness of Riesz transforms
- Verdict: NO CHANGE (stays PARTIALLY SOLVED).
- Citations: no new result.
  - The state of the art is unchanged. Dąbrowski–Tolsa, "The measures with L²-bounded Riesz transform and the Painlevé problem", Mem. Amer. Math. Soc. (2026), no. 1634, DOI 10.1090/memo/1634, arXiv:2402.08615, characterizes L²(μ)-boundedness of R^{n−1}_μ by growth plus the Jones-energy condition (codimension one).
  - Sufficiency of the energy condition for all m is already recorded in the sheet.
  - The only new item bearing on necessity for 1<m<n−1 is the AD-regular claim in an unrefereed 2026 AI-generated preprint (see N046). Even if correct, it would give necessity only for AD-regular μ (bounded R ⇒ uniform rectifiability ⇒ β-number Carleson condition), not for general μ.
- Match check: the sheet asks for necessity ("only if") for general measures μ when 1<m<n−1. No paper proves it. The Dec 2026 papers that cite this circle of results (Cao, arXiv:2612.21895; Hoffman, arXiv:2610.32534) are about the Heisenberg group and parabolic space.
- Link check:
  - arXiv:2402.08615: HTTP 200, "The measures with L²-bounded Riesz transform and the Painlevé problem", Dąbrowski, Damian; Tolsa, Xavier (2 versions).
  - Crossref DOI 10.1090/memo/1634: 200, same title, Memoirs AMS 2026.
  - arXiv:2112.00540: 200, "Rectifiability; a survey", Mattila, Pertti (3 versions).
  - arXiv:2607.16457: 200, "Interactions between quantitative rectifiability, singular integrals, and boundary value problems for harmonic functions", Tolsa, Xavier (2 versions).
  - Crossref DOI 10.1137/25M1804054: 200, same title, Tolsa, Proc. ICM 2026.
- Most recent confirmation of openness:
  - Mattila, arXiv:2112.00540v3: "The validity of '≳' in Theorem DT21 for 1<m<n−1 is an open question, as it should be, since the David-Semmes conjecture is then open."
  - Tolsa, ICM 2026 (written before the AI-generated claim): "The David-Semmes problem is still open when n is an integer such that 1<n<d−1".
  - No human-written work after the claim asserts necessity for general measures.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (all titles scanned): DT26: 5; Girela-Sarrión 2019: 19; Nazarov–Volberg (source): 2.
  - OpenAlex title/abstract, publications from 2026-06-01: "beta numbers"+"Riesz": 0; "Jones"+"square function"+"Riesz": 0; "uniform rectifiability"+"codimension": 1 (the AI-generated preprint); "Menger curvature": 11 (none relevant).
  - arXiv search (web interface; the arXiv API returned HTTP 429/503 throughout): "David-Semmes": 50; "uniform rectifiability Riesz transform codimension": 3; "Riesz transform rectifiability lower density": 0.
  - Web search "Riesz transform L2 bounded characterization beta numbers Jones energy higher codimension general measures": nothing new.
  - MathOverflow search: "David-Semmes": 2 (unrelated); "Riesz transform rectifiable": 0.

### N038 (P052-Q1): Exact rate of decay of Fav(K_n)
- Verdict: CLAIMED (unrefereed AI-assisted claim). The literature status would change from STILL OPEN to UNCLEAR.
- Citations:
  - **The claim.** Yibo Peng, Haotian Tang, Zhihao Zheng (Beijing Normal University), "The exact asymptotic for the Favard length of the four-corner Cantor set". Preprint hub hexagonmath.org, identifier 2612.01998v2, version 2 of Dec 14, 2026, 28 pp., no DOI, unrefereed.
    - The identifier is not an arXiv number: arXiv:2612.01998 is an unrelated paper.
    - Theorem 1.1: for the four-corner approximants K_n = C_n × C_n (4^n squares of side 4^{−n}, mean projection length over a half-turn), lim_{n→∞} n·Fav(K_n)/log n = C with an explicit series constant C ≈ 4.9017. Also "there are absolute constants 0 < c < B such that c(log n)/n ≤ F_n ≤ B(log n)/n for every integer n ≥ 2."
    - Provenance, from the landing page: "Text origin: A mix of human-written and AI-generated", and "Generative AI tools assisted with the mathematical derivations, the generation of finite certificates, and the Lean 4 formalization."
    - The accompanying repository's verification guide says a full clean build and a fresh kernel replay "remain unverified".
    - The formal main statement matches Theorem 1.1 (read, not rebuilt). No citing works; no discussion found.
  - **Human literature (unchanged).**
    - Bateman–Volberg, Math. Res. Lett. 17 (2010), DOI 10.4310/MRL.2010.v17.n5.a12, arXiv:0807.2953: Fav(K_n) ≥ c·(log n)/n.
    - Nazarov–Peres–Volberg, St. Petersburg Math. J. (2011), DOI 10.1090/S1061-0022-2010-01133-6, arXiv:0801.2942, Theorem 1: Fav(K_n) ≤ C_δ n^{δ−1/6}.
    - Marshall, arXiv:2509.02882v2 (Aug 2026, unrefereed): Fav(K_n) ≤ C_u n^{−1/5+u}.
- Match check: if correct, Theorem 1.1 answers the question exactly as stated.
  - φ(n) = (log n)/n works with absolute constants for all n ≥ 2, so Fav(K_n) = n^{−1+o(1)} and p = 1.
  - The set, the normalization and the n ≥ 2 quantifier match the sheet, and the lower bound is Bateman–Volberg's.
  - The only support is an AI-assisted unrefereed manuscript with a formalization its authors say they have not fully rebuilt. Under the policy this is CLAIMED.
- Link check:
  - https://hexagonmath.org/2612.01998v2: 200, title "The exact asymptotic for the Favard length of the four-corner Cantor set", contributors Yibo Peng, Haotian Tang, Zhihao Zheng, "Version 2 / Dec 14, 2026".
  - https://hexagonmath.org/pdf/2612.01998v2: 200, same title and authors.
  - The accompanying formalization repository (linked from the landing page): 200.
  - arXiv:0807.2953: 200, "An estimate from below for the Buffon needle probability of the four-corner Cantor set", Bateman, Michael; Volberg, Alexander.
  - Crossref DOI 10.4310/MRL.2010.v17.n5.a12: 200, same title.
  - arXiv:0801.2942: 200, "The power law for the Buffon needle probability of the four-corner Cantor set", Nazarov, Fedor; Peres, Yuval; Volberg, Alexander.
  - Crossref DOI 10.1090/S1061-0022-2010-01133-6: 200, same title.
  - arXiv:2509.02882: 200, "Improved Power Laws for the Favard Length Problem in All Dimensions", Marshall, Caleb (2 versions).
  - arXiv:2610.22908: 200, "Nearly Sharp Uniform Projection Bounds and Superlinear Vitushkin Inequalities for Deterministic Self-Similar Sets", Jia, Kaining; Mangiapanello, Layna; Marshall, Caleb; Risner, Victoria (2 versions).
  - arXiv:2610.35502: 200, "Survey on Favard length and rectifiability", Dąbrowski, Damian.
- Most recent confirmation of openness (human-written literature, before the claim):
  - Jia–Mangiapanello–Marshall–Risner, arXiv:2610.22908v2 (Nov 23, 2026): Marshall "established power laws … including the four-corner bound N^{−1/5+u} for every u > 0", and "Bateman–Volberg [1] prove the lower bound (log N)/N for the classical four-corner iterates".
  - Dąbrowski, arXiv:2610.35502 (Oct 2026): "What is the rate of decay of Fav(K_n)? …", with the upper bound "improved in a very recent preprint of Marshall to Fav(K_n) ≲_ε n^{−(1/5−ε)}", and of (log n)/n: "currently this is the best lower bound for Fav(K_n)".
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (all titles scanned): Nazarov–Peres–Volberg: 40; Bateman–Volberg: 32; Marshall 2025: 8; Dąbrowski 2026: 1 (unrelated stability result).
  - OpenAlex title/abstract, from 2026-06-01: "Favard length": 6; "four-corner": 335 (mostly unrelated; relevant ones scanned).
  - arXiv search: "Favard length": 30; "four-corner Cantor": 16; "Buffon needle Cantor": 10.
  - hexagonmath.org site search: "Favard": 1 (this preprint); "Nazarov": 2 (unrelated).
  - Web search "Favard length four-corner Cantor set log n/n 2026": found the preprint and its landing page.
  - MathOverflow search: "Favard length": 0; "four-corner Cantor": 2 (unrelated).

### N040 (P052-Q3): Beating the n^{−1/4} barrier for the upper bound
- Verdict: CLAIMED (unrefereed AI-assisted claim). Stays UNCLEAR.
- Citations:
  - **Already recorded.** Yongxi Lin, public code repository (Sept 2026), with a machine-checked formalization produced with AI assistance of Fav(K_n) ≤ C·n^{−156307/625000} (p = 0.2500912); unrefereed, no paper.
  - **New.** Peng–Tang–Zheng, hexagonmath.org 2612.01998v2 (Dec 14, 2026), Theorem 1.1: Fav(K_n) ≤ B·(log n)/n for all n ≥ 2. This would give every p < 1. It is AI-assisted and unrefereed, and its formal proof has not been fully rebuilt (see N038).
  - **Human-written bounds.** Nazarov–Peres–Volberg, Theorem 1 (refereed, every p < 1/6). Marshall, arXiv:2509.02882v2 (unrefereed preprint, every p < 1/5; an earlier 1/4 claim was withdrawn).
- Match check: either claim, if correct, solves the problem exactly as stated: some p > 1/4 and C < ∞ with Fav(K_n) ≤ C n^{−p} for all n ≥ 1, the case n = 1 being trivial. Both are AI-assisted or formalization-only and unrefereed, so CLAIMED. No human-written proof reaches p > 1/4.
- Link check:
  - https://hexagonmath.org/2612.01998v2 and https://hexagonmath.org/pdf/2612.01998v2: 200 (details under N038).
  - The public code repository cited in the sheet (Lin26): 200.
  - arXiv:0801.2942: 200 (Nazarov, Peres, Volberg).
  - arXiv:2509.02882: 200 (Marshall, 2 versions).
- Most recent confirmation of openness: not applicable (claimed solved). For human-written work, Jia et al., arXiv:2610.22908v2 (Nov 23, 2026), cite "the four-corner bound N^{−1/5+u} for every u > 0" as the latest, and Dąbrowski (Oct 2026) cites "Fav(K_n) ≲_ε n^{−(1/5−ε)}".
- Searches done (Dec 20-21, 2026): the same as N038.

### N041 (P053-Q1, P083-Q1, P097-Q1, P104-Q2, P108-Q1, P110-Q2, P111-Q1): Mateu–Prat–Verdera conjecture for non-integer s
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results. The recorded state stands:
  - Mateu–Prat–Verdera 2005: s ∈ (0,1).
  - Jaye–Nazarov–Reguera–Tolsa, Mem. Amer. Math. Soc. 266 (2020), no. 1293, DOI 10.1090/memo/1293, arXiv:1602.02821, Theorem 1.1: s ∈ (d−1, d).
  - Jaye–Nazarov, arXiv:1604.02014: all antisymmetric CZOs.
  - Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), DOI 10.1016/j.aim.2018.09.025, arXiv:1612.04754: Mattila–Preiss-type operators and the square function.
- Match check: no paper proves that L²(μ)-boundedness of R^s_μ implies the Wolff energy bound for s ∈ (1, d−1) \ ℤ, d ≥ 3, in any of the seven formulations.
- Link check:
  - arXiv:1602.02821: 200, "The Riesz transform of codimension smaller than one and the Wolff energy", Jaye, Nazarov, Reguera, Tolsa (2 versions).
  - Crossref DOI 10.1090/memo/1293: 200, same title, Memoirs AMS 2020.
  - arXiv:1604.02014: 200, "On the boundedness of non-integer dimension Calderón-Zygmund Operators with antisymmetric kernels", Jaye, Nazarov.
  - arXiv:1612.04754: 200, "The measures with an associated square function operator bounded in L²", Jaye, Nazarov, Tolsa.
  - Crossref DOI 10.1016/j.aim.2018.09.025: 200, same title.
- Most recent confirmation of openness:
  - Jaye–Nazarov–Reguera–Tolsa (arXiv:1602.02821): "Here we settle the case of s∈(d−1,d). The case of s∈(1,d−1)\Z remains open."
  - Jaye–Nazarov (arXiv:1604.02014): "It is an open problem whether the boundedness of the s-Riesz transform is equivalent to the Wolff energy condion (1.2) if s∈(1,d−1)\N."
  - No later statement or progress was found. Eiderman's Dec 7, 2026 abstract (see N047) on the closely related maximum principle says the latest results date from 2018.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (titles scanned): Jaye–Nazarov–Reguera–Tolsa 2020: 14; Jaye–Nazarov 2016: 1; Eiderman–Nazarov–Volberg 2010: 23; Jaye–Nazarov–Volberg 2013: 11; Jaye–Nazarov–Tolsa 2018: 10.
  - OpenAlex title/abstract, from 2026-06-01: "Wolff energy": 0; "non-integer"+"Riesz": 1 (unrelated); "s-Riesz": 1 (unrelated); "Riesz transform": 129 (scanned).
  - arXiv search: "Wolff energy Riesz": 4; "Riesz transform non-integer": 8; "Mateu Prat Verdera": 5; "square function odd kernels Wolff energy": 0.
  - zbMATH Open API: "reflectionless Riesz": 9 (nothing new); further zbMATH queries returned HTTP 502.
  - Web search "Mateu-Prat-Verdera conjecture non-integer s 2026": nothing new.
  - MathOverflow search: "Wolff energy": 0.

### N044 (P069-Q3): A direct proof that A₂ implies Helson–Szegő
- Verdict: SOLVED (preprint).
- Citations: Christos Grigoriadis, Michail Paparizos, Georgios Psaromiligkos, "A direct proof of the equivalence of the A₂ and the Helson–Szegő conditions", arXiv:2610.32922, v1 Oct 23, 2026, 15 pp., math.CA, no DOI, unrefereed.
  - Theorem 1 (forward direction is Proposition 3.1): if w ∈ A₂(𝕋), with arcs including the whole circle, then there are real u, v ∈ L^∞(𝕋) with log w = u + Hv and ‖v‖∞ ≤ α < π/2, where H is the periodic Hilbert transform.
  - The route has four steps:
    - Lemma 2.1: A₂ self-improvement w^{1+δ} ∈ A₂, by a real-variable reverse-Hölder argument.
    - Lemmas 2.5–2.7: an explicitly constructed superharmonic function.
    - Proposition 2.8: |∫ f log w dm| ≤ M‖f‖₁ + (π/2 + η)‖Hf‖₁ for real mean-zero trigonometric polynomials f, "with M depending only on [w]_{A₂} and η".
    - A real Hahn–Banach extension on L¹ ⊕ L¹ then produces u and v.
  - Abstract: "Our proof derives the Helson–Szegő representation directly from the Muckenhoupt A₂ condition, without using boundedness of H on L²(w)."
- Match check: the sheet asks for a proof of A₂ ⇒ (HS) that does not pass through the weighted estimate (W). The paper does exactly that: neither Hunt–Muckenhoupt–Wheeden nor the Helson–Szegő theorem is used in the forward direction. Caveats for the second check:
  - **Setting.** The paper is on 𝕋 and the sheet on ℝ. The transfer is the standard Cayley-transform transplant (A₂ ⇔ Poisson-A₂, which is Möbius-invariant; conjugate functions correspond up to an additive constant, and ‖v‖∞ is preserved). It does not use (W), and the sheet already notes this equivalence.
  - **Constructiveness.** The "ideally constructive" wish is not met, because Hahn–Banach is non-constructive. The bounds are quantitative, though: ‖v‖∞ ≤ α([w]_{A₂}) < π/2 and ‖u − c‖∞ ≤ C([w]_{A₂}), where c is a normalizing constant.
  - **Status of the preprint.** It is unrefereed, with 0 citing works in OpenAlex. The authors are human researchers with refereed publications in analysis, and no dispute, comment or later version was found.
  - **Where to look.** I suggest the second check concentrate on Proposition 2.8 and the superharmonicity in Lemma 2.7.
- Link check:
  - arXiv:2610.32922: 200, "A direct proof of the equivalence of the A2 and the Helson--Szego conditions", Grigoriadis, Christos; Paparizos, Michail; Psaromiligkos, Georgios (1 version). The HTML version https://arxiv.org/html/2610.32922v1 also returns 200.
  - arXiv:1003.1596: 200, "Two weight estimate for the Hilbert transform and corona decomposition for non-doubling measures", Nazarov, Treil, Volberg.
  - Crossref DOI 10.1007/BF02410947: 200, "A problem in prediction theory", Helson, Szegö, Ann. Mat. Pura Appl. 1960.
  - Crossref DOI 10.1090/S0002-9947-1973-0312139-8: 200, "Weighted norm inequalities for the conjugate function and Hilbert transform", Hunt, Muckenhoupt, Wheeden, Trans. AMS 1973.
- Most recent confirmation of openness: not applicable (solved). Before this preprint, the paper itself says: "To the best of our knowledge, no direct proof of the implication from the A₂ condition to the Helson–Szegő representation, avoiding boundedness of H on L²(w), has previously appeared in the literature."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nazarov–Treil–Volberg 2010: 89 (scanned); Grigoriadis–Paparizos–Psaromiligkos: 0.
  - OpenAlex title/abstract, from 2026-06-01: "Helson-Szego": 1; "Helson-Szegő": 1 (both this preprint).
  - arXiv search "Helson-Szego": 7 (only this preprint relevant).
  - Web search "direct proof A2 Helson-Szego Grigoriadis Paparizos Psaromiligkos 2026": 5 results, all copies of the preprint.
  - MathOverflow search "Helson-Szego": 1 (unrelated, 2024).
  - hexagonmath.org site search "Helson": 1 (unrelated: Helson zeta functions).

### N045 (P075-Q1, P092-Q1): Unboundedness of the s-Riesz transform of s-dimensional measures for non-integer s ∈ (1, d−1)
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results. The recorded partial results stand:
  - Eiderman–Nazarov–Volberg, J. Anal. Math. 122 (2014), DOI 10.1007/s11854-014-0001-1, arXiv:1109.2260: d = 2, 1 < s < 2, and s ∈ (d−1, d).
  - Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. (2015), DOI 10.5186/aasfm.2015.4055: s ∈ (0,1), via the non-existence of reflectionless measures.
  - Eiderman–Nazarov–Volberg, Proc. LMS 2010.
  - Jaye–Nazarov–Volberg 2013 and Jaye–Nazarov 2019.
- Match check: no work proves ‖R^s μ‖ = ∞ (in any of the sheet's equivalent forms) for every finite μ ≠ 0 with H^s(supp μ) < ∞, when s ∈ (1, d−1) \ ℤ and d ≥ 3.
- Link check:
  - arXiv:1109.2260: 200, "The s-Riesz transform of an s-dimensional measure in R² is unbounded for 1<s<2", Eiderman, Nazarov, Volberg (3 versions).
  - Crossref DOI 10.1007/s11854-014-0001-1: 200, same title.
  - arXiv:1507.08329: 200, "Reflectionless measures for Calderón-Zygmund operators II: Wolff potentials and rectifiability", Jaye, Nazarov.
  - Crossref DOI 10.4171/JEMS/844: 200, same title.
  - arXiv:1701.04500: 200, "On the maximum principle for the Riesz transform", Eiderman, Nazarov.
  - Crossref DOI 10.1007/978-3-319-59078-3_12: 200, same title.
  - arXiv:1502.01483: 200, "Non-existence of reflectionless measures for the s-Riesz transform when 0<s<1", Prat, Tolsa.
  - Crossref DOI 10.5186/aasfm.2015.4055: 200, same title.
  - arXiv:0801.1855: 200, "Vector-valued Riesz potentials: Cartan type estimates and related capacities", Eiderman, Nazarov, Volberg.
  - Crossref DOI 10.1112/plms/pdq003: 200, same title.
- Most recent confirmation of openness:
  - Jaye–Nazarov 2019: "For s∈(1,d−1) with s∉Z even showing that this qualitative property holds remains an open problem."
  - Eiderman–Nazarov 2018: "The obstacle for extension of this result to all noninteger s between 1 and d−1 is the lack of the maximum principle."
  - That maximum principle was still described as open on Dec 7, 2026 (Eiderman's talk, see N047).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (titles scanned): Eiderman–Nazarov–Volberg 2014: 38; Eiderman–Nazarov–Volberg 2010: 23; Jaye–Nazarov–Volberg 2013: 11; Jaye–Nazarov 2019: 16; Eiderman–Nazarov 2018: 0.
  - OpenAlex title/abstract, from 2026-06-01: "non-integer"+"Riesz": 1; "s-Riesz": 1; "Riesz transform": 129 (none relevant).
  - arXiv search: "Riesz transform non-integer": 8; "reflectionless Riesz": 4.
  - Web search on the maximum principle and non-integer Riesz transforms (2026): only the Eiderman abstract.

### N046 (P082-Q1, P110-Q1): David–Semmes problem in codimension > 1 (AD-regular case)
- Verdict: CLAIMED (unrefereed AI-assisted claim). Status unchanged (UNCLEAR).
- Citations:
  - **The recorded claim.** "Riesz transforms and uniform rectifiability in higher codimension", unrefereed preprint (dated Sept 24, 2026, released Oct 6, 2026), DOI 10.83295/x64v-efgw. Its only creator is an organizational author (an AI developer); there is no human author. Theorem 1.3: for d ≥ 4 and 2 ≤ n ≤ d−2, an n-AD-regular μ with uniformly L²(μ)-bounded hard truncations is uniformly n-rectifiable.
  - **New reception since the sheet:**
    - John Hoffman, "Riesz Transform Bounds Imply Parabolic Uniform Rectifiability of Graphs", arXiv:2610.32534v2 (Nov 23, 2026): "A solution of the David–Semmes conjecture in the remaining higher-codimension cases has recently been claimed in [the preprint]. Its blow-up argument appears to be heavily influenced by the cylindrical blow-up procedure of Jaye, Nazarov, and Tolsa [JNT18, Section 11], although that work is not cited in [the preprint]."
    - Mingming Cao, "The David-Semmes problem in the Heisenberg group", arXiv:2612.21895 (Dec 14, 2026): "Very recently, the remaining Euclidean range 2 ≤ s ≤ d − 2 was treated in [47], building on the reflectionless measure theory of Jaye, Nazarov, and Tolsa". It also says "While the Euclidean theory has reached a remarkable level of completeness …". This is a citation, not a verification.
    - A public tracker of AI-produced mathematical claims: "No independent mathematician has checked this yet."
- Match check: as the sheet records, Theorem 1.3 matches the question exactly. Its only support is an AI-generated unrefereed manuscript plus a machine-checked formalization. No human-written refereed or independently checked proof exists, so under the policy it stays CLAIMED.
- Link check:
  - https://doi.org/10.83295/x64v-efgw: 200, resolves to a preprint-hub landing page. DataCite metadata: title "Riesz transforms and uniform rectifiability in higher codimension", resource type Preprint, 2026, creator nameType Organizational.
  - arXiv:2610.32534: 200, "Riesz Transform Bounds Imply Parabolic Uniform Rectifiability of Graphs", Hoffman, John (2 versions).
  - arXiv:2612.21895: 200, "The David-Semmes problem in the Heisenberg group", Cao, Mingming (1 version).
  - https://vibemathed.com/problem/david-semmes-riesz-higher-codimension: 200, page title "The David-Semmes problem in higher codimension: bounded Riesz transforms force uniform rectifiability for 1 < n < d-1".
  - arXiv:1212.5229: 200, "On the uniform rectifiability of AD regular measures with bounded Riesz transform operator: the case of codimension 1", Nazarov, Tolsa, Volberg.
  - Crossref DOI 10.1007/s11511-014-0120-7: 200, Acta Math. 2014.
- Most recent confirmation of openness (human-written literature, before the claim): Tolsa, ICM 2026 (arXiv:2607.16457; DOI 10.1137/25M1804054): "The David-Semmes problem is still open when n is an integer such that 1<n<d−1".
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nazarov–Tolsa–Volberg 2014: 147 (scanned); the AI-generated preprint: 2 (arXiv:2610.42142 and arXiv:2510.26934).
  - OpenAlex title/abstract, from 2026-06-01: "David-Semmes": 6; "uniform rectifiability"+"codimension": 1; "uniformly rectifiable"+"Riesz": 4.
  - arXiv search: "David-Semmes": 50; "uniform rectifiability Riesz transform codimension": 3.
  - Web search on the reception of the higher-codimension claim: found the tracker and the two preprints above.
  - MathOverflow search "David-Semmes": 2 (unrelated).
  - hexagonmath.org site search: "Riesz": 35; "rectifiab": 8 (none relevant).

### N047 (P082-Q2, P083-Q3, P118-Q1, ATT-eiderman-nazarov-riesz-maximum-principle): Maximum principle for Riesz transforms below codimension 1
- Verdict: NO CHANGE (STILL OPEN; the project's partial result is unchanged).
- Citations: no new results. There is a new confirmation of openness: V. Ya. Eiderman, talk "Принцип максимума для векторных потенциалов Рисса" ("The maximum principle for vector Riesz potentials"), Seminar on Operator Theory and Function Theory, St. Petersburg Department of the Steklov Institute, Dec 7, 2026, with an abstract on Math-Net.Ru.
- Match check: the abstract restates the conjecture (positive compactly supported μ; sup over ℝ^d ≤ C(d,s)·sup over supp μ) and says it is proved only for 0 < s < 1 and d−1 ≤ s < d. Nothing proves the case 1 ≤ s < d−1, Jaye's smooth-density version for 1 < s < d−1, or a substitute principle.
- Link check:
  - https://www.mathnet.ru/eng/present53008: 200, seminar page for the talk, speaker V. Ya. Eiderman, Dec 7, 2026.
  - https://www.mathnet.ru/PresentFiles/53008/abstract_petersburg_2026.pdf: 200, title "Принцип максимума для векторных потенциалов Рисса", author "В.Я. Эйдерман". One later re-download timed out.
  - arXiv:1701.04500: 200, Eiderman, Nazarov.
  - Crossref DOI 10.1007/978-3-319-59078-3_12: 200.
  - arXiv:1204.2135: 200, "The fractional Riesz transform and an exponential potential", Jaye, Nazarov, Volberg.
  - Crossref DOI 10.1090/S1061-0022-2013-01272-6: 200, same title.
- Anticipation: not found. The project's partial result includes, among other items, the sharp constant ρ_m(s) for planar measures f·dH^m|_L with m−1 ≤ s < m. None of these appear in:
  - Eiderman–Nazarov 2018 (which proves 0 < s < 1 and radial densities, with no sharp planar constants);
  - Eiderman–Nazarov–Volberg 2014, Jaye–Nazarov–Volberg 2013, or the Dec 2026 abstract;
  - any work citing Eiderman–Nazarov 2018 (0 in OpenAlex) or Eiderman–Nazarov–Volberg 2014 (38, titles scanned).
- Most recent confirmation of openness: Eiderman, Dec 7, 2026 abstract: "Этот принцип максимума доказан для 0 < s < 1 и d − 1 ≤ s < d, и является открытой задачей в общем случае. Насколько мне известно, последние результаты, относящиеся к этой задаче, получены в 2018 году." In English: "This maximum principle has been proved for 0<s<1 and d−1≤s<d, and is an open problem in the general case. As far as I know, the latest results related to this problem were obtained in 2018."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Eiderman–Nazarov 2018: 0; Eiderman–Nazarov–Volberg 2014: 38; Jaye–Nazarov–Volberg 2013: 11.
  - OpenAlex title/abstract, from 2026-06-01: "maximum principle"+"Riesz transform": 1 (unrelated).
  - arXiv search "maximum principle Riesz transform": 4 (none new).
  - Web search "maximum principle Riesz transform codimension greater than one Eiderman Nazarov conjecture 2026": found the Dec 7, 2026 talk.
  - MathOverflow search "maximum principle Riesz": 1 (unrelated).
  - hexagonmath.org site search: "maximum principle": 6; "Wolff": 4 (all unrelated).

### N049 (P085-Q1): Hofmann's local Tb problem without buffering, super-duality range
- Verdict: NO CHANGE (stays PARTIALLY SOLVED).
- Citations:
  - Merlo–Mourgoglou–Puliatti, "Local Tb theorems with applications to the Neumann problem and caloric measure", arXiv:2610.40135, v2 Nov 8, 2026, unrefereed. The content relevant here is unchanged from the version recorded in the sheet.
  - Hytönen–Nazarov, Adv. Math. (2020), DOI 10.1016/j.aim.2020.107306, arXiv:1206.0907, Theorem 2.2: buffered systems, full range.
  - Martikainen–Mourgoglou–Tolsa, J. Funct. Anal. (2018), DOI 10.1016/j.jfa.2017.12.013, arXiv:1512.02950: improved Cotlar inequality and unbuffered testing for p, q ∈ (1,2] with 1/p + 1/q < 1 + 1/(n·max{p,q}).
- Match check: the open part is the unbuffered fixed-truncation theorem for general CZOs outside the Martikainen–Mourgoglou–Tolsa region of the super-duality range. No new work covers it. The two works citing Merlo–Mourgoglou–Puliatti (arXiv:2611.24808, arXiv:2611.24519) concern the L^p Neumann problem.
- Link check:
  - arXiv:2610.40135: 200, "Local Tb theorems with applications to the Neumann problem and caloric measure", Merlo, Andrea; Mourgoglou, Mihalis; Puliatti, Carmelo (2 versions).
  - arXiv:1206.0907: 200, "The local Tb theorem with rough test functions", Hytönen, Nazarov.
  - Crossref DOI 10.1016/j.aim.2020.107306: 200, same title.
  - arXiv:1512.02950: 200, "Improved Cotlar's inequality in the context of local Tb theorems", Martikainen, Mourgoglou, Tolsa.
  - Crossref DOI 10.1016/j.jfa.2017.12.013: 200, same title.
- Most recent confirmation of openness: Merlo–Mourgoglou–Puliatti v2 (Nov 8, 2026): "We do not know whether the unbuffered fixed-truncation theorem holds in this generality for the full range 1 < p, q ≤ ∞."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Hytönen–Nazarov 2020: 21; Merlo–Mourgoglou–Puliatti: 2 (titles scanned).
  - OpenAlex title/abstract, from 2026-06-01: "local Tb": 22; "Tb theorem": 2 (none on unbuffered testing).
  - arXiv search "local Tb theorem": 29 (none new).
  - MathOverflow search "local Tb": 7 (unrelated).
  - hexagonmath.org site search "Tb": 27 (unrelated).

### N050 (P086-Q1): Rectifiability from a bounded n-Riesz transform in codimension > 1, non-AD-regular version
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results. Léger covers n = 1 and Nazarov–Tolsa–Volberg (Publ. Mat. 2014) covers n = d−1. The AI-generated higher-codimension preprint (N046) claims only the AD-regular case, not the H^n(E) < ∞ version.
- Match check: nothing proves that, for 2 ≤ n ≤ d−2, a set E with H^n(E) < ∞ and R_{H^n|E} bounded on L²(H^n|E) must be n-rectifiable.
- Link check:
  - arXiv:2607.16457: 200, Tolsa.
  - Crossref DOI 10.1137/25M1804054: 200, Tolsa, Proc. ICM 2026.
  - arXiv:2512.14534: 200, "New criteria for the rectifiability of Radon measures in terms of Riesz transforms", Tolsa, Xavier (2 versions).
- Most recent confirmation of openness: Tolsa, ICM 2026, states the H^n(E) < ∞ theorem only for n = 1 and n = d−1: "In the case n=1, this result was proved … by Léger … The case n=d−1, d>2, is again due to Nazarov, the author, and Volberg." Nothing after the 2026 claim addresses the non-AD-regular version.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (scanned): Nazarov–Tolsa–Volberg, Publ. Mat. 2014: 59; Nazarov–Tolsa–Volberg, Acta 2014: 147.
  - OpenAlex title/abstract, from 2026-06-01: "Riesz transform": 129; "uniformly rectifiable"+"Riesz": 4.
  - arXiv search "Riesz transform rectifiability lower density": 0.
  - Web search "rectifiability bounded n-Riesz transform codimension greater than one non-AD-regular 2026": only the AD-regular AI-generated claim, Tolsa arXiv:2512.14534, and an unrelated planar paper.

### N051 (P091-Q1): Flatness of AD-regular reflectionless measures for the n-Riesz transform (higher-dimensional Jaye–Nazarov scheme)
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results.
  - Chen–Liu–Liu, arXiv:2609.32179 (Sept 2026, unrefereed), already recorded: partial rigidity.
  - The AI-generated higher-codimension preprint (N046) explicitly avoids this classification: "we do not invoke a classification of arbitrary higher-codimension reflectionless measures".
- Match check: no paper proves that every non-trivial good n-AD-regular reflectionless measure for 2 ≤ n ≤ d−1 is c·H^n restricted to a plane.
- Link check:
  - Crossref DOI 10.1007/978-3-319-09477-9_15: 200, "Reflectionless Measures and the Mattila-Melnikov-Verdera Uniform Rectifiability Theorem", Jaye, Nazarov, LNM (GAFA seminar) 2014. This is the source.
  - arXiv:2609.32179: 200, "Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs", Chen, Lu; Liu, Haolin; Liu, Hongyu.
  - arXiv:2512.14534: 200, Tolsa.
  - Crossref DOI 10.1137/25M1804054: 200, Tolsa, ICM 2026.
- Most recent confirmation of openness:
  - Tolsa, ICM 2026, Question 4.10: "Only in the case n=1 is the answer to this question known, and it is true, as shown by Jaye and Nazarov".
  - Tolsa, arXiv:2512.14534: "It is not known if they are all n-flat even in the n-Ahlfors regular case with n=d−1".
  - Chen–Liu–Liu: "That survey records the classification for n=1 and lists the case 2≤n≤d−1 as open, including the AD-regular codimension-one case."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Jaye–Nazarov LNM 2014: 8; Chen–Liu–Liu: 0.
  - OpenAlex title/abstract "reflectionless", from 2026-06-01: 165 (mostly physics; harmonic-analysis hits: Chen–Liu–Liu and the AI-generated preprint only).
  - arXiv search "reflectionless Riesz": 4.
  - zbMATH Open API "reflectionless Riesz": 9 (nothing new).
  - Web search "reflectionless measures Riesz transform flat classification 2026": Chen–Liu–Liu only.
  - MathOverflow search "reflectionless": 0.
  - hexagonmath.org site search "reflectionless": 0.

### N052 (P092-Q2, P104-Q1, ATT-jaye-nazarov-reflectionless-rigidity): Classification of reflectionless measures for the s-Riesz transform
- Verdict: NO CHANGE (stays PARTIALLY SOLVED).
- Citations: no new results. The recorded partial answers stand:
  - Prat–Tolsa 2015: s ∈ (0,1).
  - Jaye–Nazarov 2019, Proposition 3.3: s ∈ (d−1, d).
  - Jaye–Nazarov 2014/2018: n = 1.
  - Chen–Liu–Liu 2026: partial rigidity.
- Match check: (a) for s ∈ (1, d−1) \ ℤ and (b) for integer 2 ≤ s ≤ d−1 remain unanswered.
- Link check:
  - arXiv:1507.08329: 200, Jaye, Nazarov.
  - Crossref DOI 10.4171/JEMS/844: 200, JEMS.
  - arXiv:1409.8556: 200, "Reflectionless measures for Calderón-Zygmund Operators I: Basic Theory", Jaye, Nazarov.
  - Crossref DOI 10.1007/s11854-018-0047-6: 200, J. Anal. Math. 2018.
  - arXiv:1502.01483: 200, Prat, Tolsa.
  - Crossref DOI 10.5186/aasfm.2015.4055: 200.
  - arXiv:2609.32179: 200, Chen, Liu, Liu.
- Most recent confirmation of openness:
  - Tolsa, ICM 2026, Question 4.10: "Let n be an integer such that 2≤n≤d−1. If μ is a reflectionless measure with polynomial n-growth (or even n-Ahlfors regular) for the n-Riesz transform, then is μ n-flat?", with "Only in the case n=1 is the answer to this question known".
  - Tolsa, arXiv:2512.14534: "It is not known if they are all n-flat even in the n-Ahlfors regular case with n=d−1".
  - For (a), nothing after Jaye–Nazarov 2019.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (scanned): Jaye–Nazarov 2019: 16; Jaye–Nazarov 2018 (J. Anal. Math.): 12; its arXiv record: 4; Jaye–Nazarov 2013 preprint: 2.
  - OpenAlex title/abstract "reflectionless", from 2026-06-01: 165.
  - arXiv search "reflectionless Riesz": 4.
  - zbMATH Open API "reflectionless Riesz": 9.
  - Web search "Jaye Nazarov Question 1.2 reflectionless non-integer answer 2026": Chen–Liu–Liu only.

### N053 (P094-Q1): An AD-regular purely unrectifiable measure with bounded z̄/z² singular integral?
- Verdict: NO CHANGE (STILL OPEN; the project's partial result is unchanged).
- Citations: no new results. Older works checked for anticipation:
  - Chousionis–Urbański, "Homogeneous kernels and self similar sets", Indiana Univ. Math. J. 64 (2015) 411–431, DOI 10.1512/iumj.2015.64.5491, arXiv:1309.6242. For real-analytic homogeneous kernels on self-similar sets without rotations they prove:
    - failure of principal values (Thm 3.6);
    - T* unbounded in L^∞ (Thm 3.5);
    - an L² criterion requiring a non-zero fixed-point integral (Thm 4.1);
    - genericity (Cor 5.2).
    None of these states unboundedness of z̄/z² on every self-similar set.
  - Mateu–Prat, "L²-bounded singular integrals on a purely unrectifiable set in R^d", Ann. Fenn. Math. 46 (2021) 187–200, DOI 10.5186/aasfm.2021.4613, arXiv:1912.11257, Theorem 1: a "(d−1)-dimensional purely unrectifiable probability measure" (upper growth only, a Jaye–Nazarov-type construction, not AD-regular) on which the kernels P_{2k+1}(x)/|x|^{d+2k} are bounded. For d = 2, k = 1 these are the real and imaginary parts of z̄/z² up to sign.
  - Jaye–Merchán, Adv. Math. (2022), DOI 10.1016/j.aim.2022.108297, arXiv:2103.01155: principal values only.
  - Jaye–Vempati, Proc. AMS (2024), DOI 10.1090/proc/16994: even kernels.
- Match check: no paper gives an AD-regular purely unrectifiable μ with T_μ bounded for K = z̄/z², or proves that none exists.
- Link check:
  - arXiv:1307.3678: 200, "Three revolutions in the kernel are worse than one", Jaye, Nazarov.
  - Crossref DOI 10.1093/imrn/rnx101: 200, IMRN.
  - arXiv:1309.6242: 200, "Homogeneous kernerls [sic] and self similar sets", Chousionis, Urbański.
  - Crossref DOI 10.1512/iumj.2015.64.5491: 200, "Homogeneous kernels and self similar sets".
  - arXiv:1912.11257: 200 (PDF retrieved; Theorem 1 read).
  - https://doi.org/10.5186/aasfm.2021.4613: 200, resolves to the journal article page.
  - arXiv:2103.01155: 200, "The Huovinen transform and rectifiability of measures", Jaye, Merchán.
  - Crossref DOI 10.1016/j.aim.2022.108297: 200.
  - Crossref DOI 10.1090/proc/16994: 200, "Even singular integral operators that are well behaved on a purely unrectifiable set", Jaye, Vempati.
- Anticipation: not found. The project's results are not in Chousionis–Mattila, Chousionis–Urbański, Jaye–Merchán, Mateu–Prat, Jaye–Vempati, or the 16 works citing Jaye–Nazarov IMRN 2018:
  - no self-similar example for any linear parts, including irrational rotations and reflections;
  - uniformly separated Moran sets;
  - all kernels in the span;
  - the touching-cell case.
  The closest is Chousionis–Urbański, which covers rotation-free sets and gives a criterion and genericity, not "every set".
- Most recent confirmation of openness: Jaye–Nazarov, IMRN 2018: "Unfortunately the measure in Theorem 1.1 does not satisfy the AD-regularity condition", and "We have not been able to construct such a measure (yet)". Mattila's survey (arXiv:2112.00540) says of their example: "This set is not AD-regular". Nothing later.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Jaye–Nazarov IMRN 2018: 16 (scanned).
  - OpenAlex title/abstract, all years: "self-similar"+"singular integral": 35; "self-similar sets"+"singular integrals": 2; "self similar"+"Huovinen": 0; "homogeneous kernels"+"self similar": 6.
  - arXiv search "Huovinen": 84 (2 relevant, both known).
  - Web search "AD-regular purely unrectifiable bounded z̄/z² kernel": Jaye–Nazarov 2018, Huovinen, Jaye–Merchán only.
  - Web search "Chousionis Urbański homogeneous kernels self-similar sets": Chousionis–Urbański 2015.

### N054 (P097-Q2): Measures in ℂ whose principal-value Cauchy transform vanishes a.e. on the measure
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results. The partial results are still Tolsa–Verdera 2006; Melnikov–Poltoratski–Volberg, Publ. Mat. 52 (2008), DOI 10.5565/PUBLMAT_52208_03, arXiv:0704.0621; and Jaye–Nazarov 2019, Remark 10.3 (the arcsine measure).
- Match check: no characterization, and no new non-existence criterion, was found.
- Link check:
  - arXiv:0704.0621: 200, "Uniqueness theorems for Cauchy integrals", Melnikov, Poltoratski, Volberg.
  - Crossref DOI 10.5565/PUBLMAT_52208_03: 200.
  - arXiv:1409.8556: 200, Jaye, Nazarov.
  - Crossref DOI 10.1007/s11854-018-0047-6: 200.
- Most recent confirmation of openness: Jaye–Nazarov, J. Anal. Math. 2018: "The full characterization of them is still unknown, though partial progress has been made by Tolsa and Verdera [TV06], and Melnikov, Poltoratski, and Volberg [MPoV08]." No later statement.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (scanned): Tolsa–Verdera 2006: 13; Melnikov–Poltoratski–Volberg 2008: 15; Jaye–Nazarov 2018: 12.
  - OpenAlex title/abstract, from 2026-06-01: "Cauchy transform"+"measure"+"vanish": 4 (unrelated); "principal value"+"Cauchy transform": 1 (unrelated).
  - arXiv search "Cauchy transform principal value vanishes measure": 0.
  - Web search "measures with principal value Cauchy transform vanishing almost everywhere characterization": only Melnikov–Poltoratski–Volberg 2008 and a 2008 talk.
  - MathOverflow search "Cauchy transform principal value": 4 (unrelated).
  - hexagonmath.org site search "Cauchy": 50 (unrelated).

### N055 (P104-Q3): Growth at infinity of nonzero reflectionless measures for R^s, 1 < s < d−1
- Verdict: NO CHANGE (STILL OPEN; the project's partial result is unchanged).
- Citations: no new results.
- Match check: no work addresses Jaye–Nazarov 2019 Question 10.4 (μ(B(0,R)) ≥ R^{s/2+ε} for all large R).
- Link check:
  - arXiv:1507.08329: 200, Jaye, Nazarov.
  - Crossref DOI 10.4171/JEMS/844: 200.
- Anticipation: not found.
  - Section 10 of Jaye–Nazarov 2019 contains only Lemma 10.1, Proposition 10.2 (finite energy ⇒ μ = 0) and Remark 10.3. It has no power-type lower bound for μ(B(0,R)).
  - No such bound, with any exponent, appears in Chen–Liu–Liu 2026, in the 16 works citing Jaye–Nazarov 2019, or in the 14 citing Jaye–Nazarov–Reguera–Tolsa 2020.
- Most recent confirmation of openness: the source, Jaye–Nazarov 2019, §10: "The growth of a reflectionless measure at infinity is something we do not yet understand particularly well." No later statement.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works (scanned): Jaye–Nazarov 2019: 16; Jaye–Nazarov–Reguera–Tolsa 2020: 14.
  - OpenAlex title/abstract "reflectionless", from 2026-06-01: 165.
  - arXiv search "reflectionless Riesz": 4.
  - zbMATH Open API "reflectionless Riesz": 9.
  - MathOverflow search "reflectionless": 0.

### N056 (P108-Q2): Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound?
- Verdict: NO CHANGE (STILL OPEN).
- Citations: no new results. Jaye–Nazarov 2016 covers all antisymmetric kernels and Jaye–Nazarov–Tolsa 2018 covers Mattila–Preiss-type kernels and the square function. Nothing restricts to homogeneous kernels Ω(x/|x|)|x|^{−s}.
- Match check: the question (homogeneous odd C¹ kernels with one common constant ⇒ Wolff energy bound, for s ∈ (1, d−1) \ ℤ) is not addressed. The only work citing Jaye–Nazarov 2016 (arXiv:2510.26934) concerns parabolic and Heisenberg settings.
- Link check:
  - arXiv:1604.02014: 200, Jaye, Nazarov.
  - arXiv:1612.04754: 200, Jaye, Nazarov, Tolsa.
  - Crossref DOI 10.1016/j.aim.2018.09.025: 200.
- Most recent confirmation of openness: the source, Jaye–Nazarov 2016. No later statement found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Jaye–Nazarov 2016: 1; Jaye–Nazarov–Tolsa 2018: 10.
  - arXiv search: "square function odd kernels Wolff energy": 0; "Wolff energy Riesz": 4.
  - Web search "Jaye Nazarov Tolsa square function all smooth odd kernels direct proof": the source papers only.

### N058 (P110-Q3): Direct proof of the implications between square-function and SIO boundedness
- Verdict: NO CHANGE (stays UNCLEAR).
- Citations: no new results.
- Match check: none of the 10 works citing Jaye–Nazarov–Tolsa 2018 proves (iii)⇒(ii) or (ii)⇒(i) without going through the energy conditions (iv). Hoffman (arXiv:2610.32534) cites it only for the blow-up procedure in its Section 11.
- Link check:
  - arXiv:1612.04754: 200, Jaye, Nazarov, Tolsa.
  - Crossref DOI 10.1016/j.aim.2018.09.025: 200, Adv. Math. 2018.
- Most recent confirmation of openness: the source, Jaye–Nazarov–Tolsa 2018: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)"
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Jaye–Nazarov–Tolsa 2018: 10 (scanned).
  - arXiv search "square function odd kernels Wolff energy": 0.
  - Web search on a direct proof via the square function: the source only.

### N060 (P111-Q2): Full description of reflectionless measures for R^s, s ∈ (d−1, d), without the growth condition
- Verdict: NO CHANGE (STILL OPEN; the project's partial result is unchanged).
- Citations: no new results.
- Match check: no classification of diffuse reflectionless measures with restricted growth at infinity for s ∈ (d−1, d) beyond the listed examples, and no description of the non-uniqueness, was found.
- Link check:
  - arXiv:1602.02821: 200, Jaye, Nazarov, Reguera, Tolsa.
  - Crossref DOI 10.1090/memo/1293: 200.
  - arXiv:1507.08329: 200, Jaye, Nazarov.
- Anticipation: not found. The project's results are absent from:
  - Jaye–Nazarov–Reguera–Tolsa 2020, which only lists examples;
  - Jaye–Nazarov 2019, which needs growth control;
  - Chen–Liu–Liu 2026, which concerns integer dimensions;
  - the 14 works citing Jaye–Nazarov–Reguera–Tolsa 2020.

  The missing results are:
  - the reduction of product measures m_{d−1} ⊗ ν to one-dimensional k-reflectionless measures;
  - the negative answer to "only the listed examples".
- Most recent confirmation of openness: the source, Jaye–Nazarov–Reguera–Tolsa 2020, §5: "If one could provide a full description of the reflectionless measures associated to the s-Riesz transform, then it is likely that a much more straightforward p[roof …]". No later statement.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Jaye–Nazarov–Reguera–Tolsa 2020: 14 (scanned).
  - OpenAlex title/abstract "reflectionless", from 2026-06-01: 165.
  - arXiv search "reflectionless Riesz": 4.
  - zbMATH Open API "reflectionless Riesz": 9.
  - Web search "reflectionless measures codimension smaller than one description": the source and Chen–Liu–Liu only.

**Notes for the coordinator**
- **N044** is the only SOLVED (preprint) proposal and needs the second check in `catalog/recheck/LOG.md`. The points to settle are Proposition 2.8 and Lemma 2.7, the circle-to-line transfer, and whether the unmet "ideally constructive" wish matters.
- **N038** would move from STILL OPEN to UNCLEAR (CLAIMED). The same Dec 2026 claim also bears on N040.
- **Coverage.** Across this run I scanned 341 distinct OpenAlex citing works in 30 lists. The arXiv API was rate-limited throughout, so I used arXiv's web search. zbMATH returned HTTP 502 for all queries after the first.
- Nothing was written to the repository, and nothing was posted anywhere.
