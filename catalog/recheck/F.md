# Literature re-check, batch F (worker bc-a717dea2-7b53-59b5-81b0-9fe9dc2d752b)

Verbatim final report of the batch worker (received 2026-12-20, by 20:15 PT). Verdicts are proposals; status changes are applied only after the coordinator's checks recorded in `LOG.md`.

I've checked all 18 problems and the report is ready. None is newly solved and nothing is CLAIMED; three findings matter. Tijdeman (1971) already proves the project's N125 Theorem D. Lust-Piquard (1997) partly anticipates the project's N141 reformulation; the project never read her paper. The N131 sheet's Gan–Yang quote comes from a version of the preprint that has since been replaced. No git writes, pull requests or comments were made.

N125: PARTIALLY SOLVED - new results - Problem 1 is still open, but older literature missing from the sheet already proves the project's Theorem D (Tijdeman 1971, Theorem 1) and gives a better prior constant for l = 1 (1/8, Voorhoeve, reported by van der Poorten 1977).
N127: NO CHANGE - no work derives uniform log-integrability from the Λ(p) property alone; Sartori (2023) still needs R(V) < ∞ and D(V) to be a Λ(p′) system.
N128: NO CHANGE - no proof that log|f| ∈ L¹ for all Zygmund spectra; the latest result is still Sartori (2023), under extra hypotheses.
N129: NO CHANGE - the 2026 Turán–Nazarov papers (Friedland, Zhang, Yu–Huang) do not touch the sharp constant; none of the project's results is anticipated.
N130: NO CHANGE - no one-sided uniqueness result for decay in distribution; nothing anticipates the project's result (two closed-access book chapters remain unread).
N131: NO CHANGE - κ* is still unknown and 2026 papers still use Ce^{C|E||Σ|}; the sheet's Gan–Yang quote is only in v1 of arXiv:2611.11361.
N132: NO CHANGE - nothing on unions of Zygmund spectra; Saucedo–Tikhonov (2026), a lacunary Logvinenko–Sereda theorem on ℝ, is related only.
N133: NO CHANGE - the optimal β* is not addressed anywhere; no anticipation found.
N134: NO CHANGE - no work removes the logarithm in the semi-one-sided theorem; no anticipation found.
N138: NO CHANGE - the T = 1 case for real frequencies is still open (Jaming–Kellay–Saba–Wang (JKSW): "Also its validity for T = 1/γ is an open question"); 2026 work covers only L ≥ 72 or integer frequencies.
N139: NO CHANGE - no progress on U(𝕋) for Bessel systems; the plank and coefficient-problem literature does not mention the question.
N141: NO CHANGE - the conjecture is still open, but Lust-Piquard (J. Funct. Anal. 1997) already contains the envelope reformulation of (D) and a per-space version of the project's finite-dimensional question; the project never read this paper.
N142: NO CHANGE - nothing on passing from finite subsystems to largeness beyond the standard weak*-compactness argument.
N143: NO CHANGE - stays UNCLEAR; Rainer (2026) calls the analogy with the polynomial degree "limited", and no bound exists.
N144: NO CHANGE - stays UNCLEAR; only class-level closure statements (Rainer 2026, Prop. 3.3), no calculus for the Bang degree.
N145: NO CHANGE - stays UNCLEAR; no estimate of the Bang degree under analytic changes of variable.
N147: NO CHANGE - stays UNCLEAR; no literature on this form, and the sheet's Green-capacity bound is already described there as known in substance.
N148: NO CHANGE - stays UNCLEAR; no constructive or sharp quantitative proof of Beurling's theorem for Bernstein classes.

### N125 (P004-Q1, P005-Q2): Zeros of exponential sums with bounded complex frequencies in discs of radius δl
- **Verdict:** PARTIALLY SOLVED - new results. All of them come from older literature missing from the sheet. Problem 1 itself is still open, so the status stays PARTIALLY SOLVED.
- **Citations:**
  1. R. Tijdeman, "On the number of zeros of general exponential polynomials", Indag. Math. 33 = Proc. KNAW Ser. A 74 (1971), 1–7, DOI 10.1016/S1385-7258(71)80003-3, no arXiv.
     - **Theorem 1, (2.2).** Let f = Σ P_k(z)e^{w_k z}, n = Σ(deg P_k + 1) and Δ = max|w_k|. For every z₀ and all R, s, t > 0 with s > 1, the number of zeros in the closed disc |z − z₀| ≤ R is at most (1/log s){(n−1) log((st+s+t)/t) + (st+s+2t)RΔ + 1/s}.
     - **Consequence.** Take s = t ≥ e with s log s ≥ 4/ε, and use log(s+2) ≤ log s + 2/s. This gives N_p(D(z₀,r)) ≤ (1+ε)(n−1) + C(ε)r with C(ε) = (s²+3s)/log s ≍ ε⁻²/log(1/ε), for all n ≥ 2 and |λ_k| ≤ 1. Hence Problem 1 holds for every l ≥ εn with some δ(ε) > 0 (the case l = 1 comes from item 3 or Hayman).
     - **Theorem 3 proof, (3.2):** N(z₀,R,f) − (n−1) ≤ (1/log s){(n−1)(1/s+1/t) + (st+s+2t)RΔ + 1/s}.
     - **§3** states, citing a classical theorem, that f "cannot have zeros of order greater than n−1".
     - **Theorem 2:** N_R ≤ n−1 when RΔ ≤ min(n⁻², 24⁻²).
  2. M. Waldschmidt, "Répartition des valeurs d'une somme de fonctions exponentielles", Sém. Théorie des Nombres de Bordeaux 1970–1971, exp. no. 4 (Numdam STNB_1971____A4_0). It restates Tijdeman's inequality: "Tijdeman [18] a récemment amélioré cette inégalité en montrant que, pour tous réels t > 0 et s > 1, on a : … [(n−1)Log((st+s+t)/t) + (st+s+2t)ρΩ + 1/s]/Log s".
  3. A. J. van der Poorten, "On the number of zeros of functions", L'Enseignement Math. 23 (1977), article starting p. 19, §4, DOI 10.5169/seals-48918. Here σ = n and Ω = max|ω_k|.
     - **Theorem 1** has the same parametric shape as Tijdeman's. **Corollary 1** gives 3(σ−1)+4ΩR, 2(σ−1)+5ΩR (credited to Waldschmidt) and 4(σ−1)+3ΩR.
     - **p. 29 (garbled scan):** "M. Voorhoeve has shown, using an idea of Hayman [8], that if σ > 4 then R < 1/8 Ω implies n(F,R) ≤ σ − 1". Read as R < 1/(8Ω), this is δ = 1/8 for l = 1 when n > 4. The scan garbles the fraction and the ≤ sign.
     - Also on p. 29: "Voorhoeve [31] has shown that n(F,R,z₀) < 2(σ−1) + (4/π)ΩR".
  4. I could not see the original of the 1/8 result.
     - **Likely source:** M. Voorhoeve, A. J. van der Poorten, R. Tijdeman, "On the number of zeros of certain functions", Indag. Math. 37 = Proc. KNAW Ser. A 78 (1975), 407–416, DOI 10.1016/1385-7258(75)90049-9. It cites Hayman 1973; its text was not accessible.
     - **Related:** M. Voorhoeve, "On the oscillation of exponential polynomials", Math. Z. 151 (1976), 277–294, DOI 10.1007/BF01214940; its bound 2(n−1)+(4/π)ΩR is known only as quoted by others.
- **Match check:** Problem 1 needs N_p(D(z₀,r)) ≤ (n−1) + r/δ with a single absolute δ.
  - Item 1 gives the coefficient 1+ε on n−1, with δ(ε) → 0 as ε → 0, so the range l = o(n) stays open.
  - Item 3 covers only l = 1.
  - No source solves the full problem.
- **Link check:**
  - doi.org/10.1016/S1385-7258(71)80003-3: HTTP 200 after redirect to the publisher. Crossref 200: "On the number of zeros of general exponential polynomials", R. Tijdeman, Indag. Math. (Proc.) 74 (1971) 1–7.
  - numdam.org/item/STNB_1971____A4_0/: HTTP 200, "Répartition des valeurs d'une somme de fonctions exponentielles"; the PDF header reads "Michel WALDSCHMIDT".
  - doi.org/10.5169/seals-48918: 302 to the e-periodica view page. The DataCite record reads "ON THE NUMBER OF ZEROS OF FUNCTIONS", van der Poorten, A. J., 1977. The site sends automated clients a verification page, so the text was read through a search-engine index.
  - doi.org/10.1016/1385-7258(75)90049-9: 302 to the publisher. Crossref 200: "On the number of zeros of certain functions", M. Voorhoeve; A. J. van der Poorten; R. Tijdeman, Indag. Math. (Proc.) 78 (1975) 407–416.
  - doi.org/10.1007/bf01214940: 302. Crossref 200: "On the oscillation of exponential polynomials", Marc Voorhoeve, Math. Z. 151 (1976) 277–294.
  - doi.org/10.2140/pjm.1973.44.117: HTTP 200. Crossref: "Differential inequalities and local valency", Walter Hayman, Pacific J. Math. 44 (1973) 117–137.
  - arxiv.org/abs/2606.24823: HTTP 200, "A Disk-Growth Remez Principle and a Modular Proof of the Measurable Turán-Nazarov Inequality", Omer Friedland, 23 Jun 2026.
- **Anticipation:**
  - **(ii), Theorem D: anticipated.** It is Tijdeman 1971, Theorem 1 (2.2), with s = t large; see also (3.2) and Waldschmidt 1971.
    - `paper/exp-sum-zeros/main.tex` (Novelty) calls Theorem D "a routine consequence that we did not find stated".
    - `targets/exp-sum-zeros/audit_hostile.md` lists Tijdeman 1971 as "Not accessible (publisher paywall)".
    - Recommendation: credit Tijdeman's Theorem 1 for (ii), and change the sheet's "Large l" bullet from "l ≥ Cn" to "l ≥ εn".
  - **(i), δ = 0.26 (refined 0.3358): not anticipated.** But the prior constant to compare against is Voorhoeve's 1/8 (n > 4), not Hayman's 0.025; update the sheet and the paper.
  - **(iii):** "the order is at most n−1" is classical (Tijdeman 1971 §3). The rest of (iii) was not found.
  - **(iv), (vi):** not found. **(v):** already credited as known.
- **Most recent confirmation of openness:** Friedland, arXiv:2606.24823 (unrefereed, Jun 2026), Lemma B.1: the number of zeros in D(z₀,r) "is at most C(m + σr)", with an unspecified absolute C. No paper restating Problem 1 was found.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web search (abstract field unless noted):**
    - "exponential polynomial" zeros disc: 2
    - "exponential polynomials" zeros disk: 2
    - "exponential sums" zeros disk: 4
    - quasipolynomial zeros: 25
    - "exponential polynomials" "number of zeros": 4
    - "Chebyshev excess" (all fields): 0
    - "local valency": 40
    - Tijdeman zeros: 4
  - **OpenAlex:**
    - Title/abstract "exponential polynomials zeros disc": 28. "zeros of exponential sums": 3176 (top results scanned).
    - Full text "Tijdeman": 3630 (top results scanned).
    - Citing works: N92 1; N93 14 plus 5 on a duplicate record; Tijdeman 1971 71 (2022+ scanned); Hayman 1973 87 (2021+ scanned); Friedland 1.
  - **zbMATH Open API:** "exponential polynomials zeros disc" 2015–26: 4. Two author queries for Voorhoeve failed (timeout, HTTP 502).
  - **Web search, earlier session (4–5 links each):** Tijdeman/Turán zeros; Tijdeman zeros; Tijdeman Theorem 1 log s; Remez exponential polynomials.
  - **Web search, this session (5 links each):**
    - Voorhoeve–van der Poorten–Tijdeman 1975: 3 queries; one surfaced the van der Poorten survey.
    - Van der Poorten survey and local valency: 1 query.
    - Voorhoeve 1/8 local-valency radius: 2 queries.
  - **Zenodo:** only anonymous, irrelevant hits, with no claim on any Batch F problem.
  - **Unusable:**
    - A second citation-index API (HTTP 429).
    - arXiv API (HTTP 400/429, replaced by arXiv web search).
    - zbMATH web interface (403).
    - e-periodica direct download (bot challenge).
    - The 1975 publisher page (JavaScript only).

### N127 (P004-Q3): Kislyakov-type conjecture: Λ(p)-sets versus uniform log-integrability
- **Verdict:** NO CHANGE.
- **Citations:** nothing new solves it.
  - **Latest related:** A. Sartori, "Asymptotic nodal length and log-integrability of toral eigenfunctions", Comm. Math. Phys. 402 (2023), from p. 1513, DOI 10.1007/s00220-023-04752-3, arXiv:2101.06985. Theorem 2.6 (credited to Nazarov) gives uniform log-integrability when "R(V)<∞ and D(V) is a Λ(p′) system", which is more than the Λ(p) property.
  - **Not relevant:**
    - S. Neuwirth, arXiv:2603.28227: Λ(p) sets for all p that are not Rosenthal sets.
    - H. Jung, B. Langowski, A. Ortiz, T. Vu, arXiv:2504.18533: exposition of Bourgain's Λ(p) theorem.
    - A. Limani, arXiv:2604.24900: lecture notes.
- **Match check:** no source derives K_{p−ε} < ∞, or any uniform log-integrability, from Λ(p) alone.
- **Link check:**
  - arxiv.org/abs/2101.06985: 200, Sartori.
  - doi.org/10.1007/s00220-023-04752-3: 200 after redirect. Crossref: "Asymptotic Nodal Length and Log-Integrability of Toral Eigenfunctions", Andrea Sartori, CMP 402 (2023).
  - arxiv.org/abs/2603.28227: 200, Neuwirth, "Two random constructions inside lacunary sets".
  - arxiv.org/abs/2504.18533: 200, Jung, Langowski, Ortiz, Vu.
  - arxiv.org/abs/2604.24900: 200, Limani.
- **Most recent confirmation of openness:** Sartori 2023, Theorem 2.6, still assumes "R(V)<∞ and D(V) is a Λ(p′) system". No paper restating the conjecture was found.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "Lambda(p)" uniqueness: 1
    - "Lambda(p)" logarithm: 1
    - "log-integrability": 21
    - Kislyakov lacunary: 0
    - "Lambda(p) sets": 2
    - lacunary logarithm integrable: 4
    - Mikheev: 22
  - **OpenAlex:**
    - Title/abstract "lacunary logarithmic integrability": 3.
    - Full text: "log-integrability" lacunary 2025+: 2; Mikheev lacunary Lambda(p) 2023+: 0; "Havin" lacunary logarithm 2025+: 3.
    - Citing works: N92 1; Sartori 0 (coverage gap).
  - **zbMATH API:** "log-integrability": 9. "lacunary logarithm integrability": 0 (HTTP 404 means no hits).
  - **Web search:** Λ(p) Kislyakov; log-integrability Sartori (5 links each).

### N128 (P004-Q4): Havin's question: log-integrability for Zygmund-lacunary spectra
- **Verdict:** NO CHANGE.
- **Citations:** same as N127. Sartori 2023, Thm 2.6, needs R(V) < ∞ together with the Λ(p′) property of D(V); R(V) < ∞ alone is not enough. Nothing newer.
- **Match check:** no proof that log|f| ∈ L¹ for every f with spectrum in an arbitrary Zygmund spectrum (R(Λ) < ∞).
- **Link check:** as in N127.
- **Most recent confirmation of openness:** Sartori 2023 (quote as in N127). No later paper.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - Zygmund lacunary: 17
    - Zygmund "positive measure" Fourier: 0
    - lacunary logarithm integrable: 4
    - "Hadamard lacunary" uniqueness: 0
    - "log-integrability": 21
  - **OpenAlex:** "Zygmund lacunary sequence logarithm integrable": 0. "Havin" lacunary logarithm 2025+: 3. N92 citing: 1.
  - **zbMATH:** Zygmund lacunary 2020–26: 42 (titles scanned). "log-integrability": 9.
  - **Web search:** Zygmund/Havin; log-integrability Sartori.

### N129 (P004-Q5): Sharp constant in Turán's lemma
- **Verdict:** NO CHANGE.
- **Citations:**
  - O. Friedland, arXiv:2606.24823 (Jun 2026, unrefereed): a modular proof of the measurable Turán–Nazarov inequality with absolute constants; "No sharpness is claimed for the absolute constant in the algebraic base."
  - R. Zhang, "Optimal Extrapolation Bounds for Sparse Fourier Sums", arXiv:2607.10501 (v2, 13 Oct 2026): does not improve A_∞ ≤ 2e.
  - J. Yu, S. Huang, "Fractal Turán-Nazarov Inequality and Observability for Schrödinger Equations", arXiv:2607.17505: restates known constants.
- **Match check:** none determines A_n or A_∞; 4 ≤ A_∞ ≤ 2e stands.
- **Link check (all HTTP 200 with matching title and authors):**
  - arxiv.org/abs/2606.24823: Friedland.
  - arxiv.org/abs/2607.10501: Ruizhe Zhang, v2 13 Oct 2026.
  - arxiv.org/abs/2607.17505: Jiaqi Yu, Shanlin Huang.
- **Anticipation:** not found for any project result: M₂(r) = 2r−1 and A₂ = 2; A(κ) → 4 for small spread; the fixed-ratio rate ρ(r); Theorem B; Proposition H.
- **Most recent confirmation of openness:** Friedland 2026: "No sharpness is claimed for the absolute constant in the algebraic base."
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - Turan zeros exponential: 1
    - "Turan-Nazarov": 1
    - "Nazarov-Turan": 0
    - Turan lemma exponential: 1
    - Remez "exponential sums": 0
    - Remez "exponential polynomials": 3
    - "power sums" Turan: 3
    - Turan sharp constant (all fields): 20
  - **OpenAlex:**
    - Title/abstract: "Turán lemma constant exponential" 6; "Turán-Nazarov" 19.
    - Full text: "Turan-Nazarov" 2026-06+: 25; "Turán's lemma" 2026-10+: 0.
    - Citing works: N92 1; N93 14 plus 5; Friedland 1.
  - **zbMATH:** Turán lemma 2024–26: 46. Nazarov Remez exponential 2020–26: 1.
  - **Web search:** Remez/Turán–Nazarov constant (5); a Q&A-site search on the Turán lemma constant (5).

### N130 (P004-Q6, P005-Q6): One-sided uncertainty principle for decay in distribution
- **Verdict:** NO CHANGE.
- **Citations:** nothing solves it. Related only:
  - B. Malman, "Spectral clumping for functions decreasing rapidly on a half-line", arXiv:2310.20188: one-sided integral decay; already known to the project.
  - T. S. Jensen, D. Pilod, J. P. G. Ramos, "Discrete unique continuation for Schrödinger equations", arXiv:2611.17073 (Nov 2026): pointwise and discrete.
  - A. Limani, arXiv:2604.24900: lecture notes.
- **Match check:** no source has a one-sided condition in distribution on f or f̂.
- **Link check (all 200 with matching title and authors):**
  - arxiv.org/abs/2310.20188: Malman.
  - arxiv.org/abs/2611.17073: Jensen, Pilod, Ramos.
  - arxiv.org/abs/2604.24900: Limani.
- **Anticipation:** nothing anticipates the sharp one-sided Morgan theorem with one condition in distribution. As `paper/one-sided-morgan-distribution/STATUS.md` already notes, Havin–Jöricke pp. 128–137 and Levin's Lectures 24–25 remain unchecked (closed access).
- **Most recent confirmation of openness:** no paper restates the problem; the latest related work (Jensen–Pilod–Ramos, Nov 2026) is pointwise.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "one-sided" "uncertainty principle": 3
    - "decreasing rearrangement" Fourier: 7
    - Morgan "uncertainty principle": 8
    - "decay in distribution" (all fields): 231 (titles scanned)
    - Benedicks "half-line": 0
  - **OpenAlex:** "one-sided uncertainty principle" 2024+: 200 (scanned). Full text "Morgan" "one-sided" Nazarov uncertainty 2024+: 7. Citing works: N92 1; N93 14 plus 5.
  - **zbMATH:** "uncertainty principle" one-sided 2020–26: 1. Morgan uncertainty 2024–26: 23.
  - **Web search:** one-sided Morgan; semi-one-sided (5 each).

### N131 (P005-Q1): Sharp exponent in the Amrein–Berthier–Nazarov inequality
- **Verdict:** NO CHANGE.
- **Citations:**
  - A. Iosevich, P. Jaming, A. Mayeli, "Uncertainty principle, annihilating pairs and Fourier restriction", Acta Math. Hungar. 178 (2026), 220–238, DOI 10.1007/s10474-026-01589-9, arXiv:2502.13786: uniform annihilation estimates on locally compact abelian groups; no sharp exponent.
  - W. Gan, Y. Yang, "Uncertainty principle on 𝕋^m × ℝ^n", arXiv:2611.11361 (v1 8 Nov 2026, v2 7 Dec 2026, unrefereed): uses Nazarov's and Jaming's bounds with unspecified constants.
  - P. D'Ancona, D. Fiorletta, and in 2606.10691 also F. Nicola: arXiv:2504.13746, 2606.10685, 2606.10691. Dynamical Amrein–Berthier versions with qualitative constants.
  - A. Kulikov, arXiv:2603.07407: covers two intervals only; already cited in the project's paper.
  - D. V. Gorbachev, "Sharp Bernstein–Nikolskii inequalities for polynomials and entire functions of exponential type", arXiv:2609.32072 (Sep 2026, survey), §6.4: "The Remez problem in the uniform metric has been solved for algebraic polynomials and, only recently, for trigonometric polynomials … The author is not aware of solutions in other cases."
- **Match check:** none determines κ* or shows that intervals are extremal.
- **Link check (all 200 with matching title and authors unless noted):**
  - arxiv.org/abs/2502.13786: Jaming, Iosevich, Mayeli.
  - doi.org/10.1007/s10474-026-01589-9: Crossref 200, Acta Math. Hungar. 178 (2026), from p. 220.
  - arxiv.org/abs/2611.11361 (v2) and arxiv.org/abs/2611.11361v1: Wenkai Gan, Yufeng Yang.
  - arxiv.org/abs/2504.13746, 2606.10685, 2606.10691: D'Ancona, Fiorletta (and Nicola).
  - arxiv.org/abs/2603.07407: Aleksei Kulikov.
  - arxiv.org/abs/2609.32072: D. V. Gorbachev.
  - arxiv.org/abs/math/0612367: Jaming. Crossref for DOI 10.1016/j.jat.2007.04.005: JAT 149 (2007) 30–41.
  - Ganzburg DOIs:
    - 10.1006/jath.2000.3484: Crossref 200, JAT 106 (2000) 77–109.
    - 10.1016/j.jat.2016.11.007: Crossref 200, JAT 215 (2017) 92–105.
    - 10.1007/s003650010020: doi.org timed out; Crossref 200, Constr. Approx. 17 (2001) 275–306.
- **Anticipation:**
  - **The project's result C ≤ (2π/η + 3/2)e^{(π+η)|E||Σ|} when one set is an interval:** not found in the literature.
  - **The sharp Remez inequality for entire functions it rests on (the project's "Corollary 2a"):** the project's own searches for it had failed, so I ran them again.
    - M. I. Ganzburg, JAT 106 (2000), full text: Remez inequalities for polynomials only.
    - Ganzburg, JAT 215 (2017): Markov–Bernstein limit relations, no Remez inequality.
    - A search summary claimed Ganzburg had a sharp "cosh" constant. That was false: the fetched texts contain no such statement.
    - Ganzburg, Constr. Approx. 17 (2001), was not read. Its zbMATH review mentions Remez-type inequalities for trigonometric and exponential polynomials and Nikolskii inequalities for entire functions, so a non-sharp version there remains possible.
- **Note for the sheet:** the quoted Gan–Yang sentence "how to control the size of the constant governing the inequality is more important" is in v1 (arXiv:2611.11361v1, §1) but not in v2 (7 Dec 2026). Cite v1 explicitly, or use v2's wording: "Nazarov in one dimension and Jaming in higher dimensions gave quantitative estimates in terms of the size or geometry of the sets [4, 5]."
- **Most recent confirmation of openness:**
  - Iosevich–Jaming–Mayeli 2026: "The constant C(S,Σ) was later shown by Nazarov [32] to be of the form Ce^{C|S||Σ|} when G=ℝ".
  - Gan–Yang v2 (Dec 2026), quote above.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "annihilating pair": 22
    - "Amrein-Berthier": 10
    - Nazarov "uncertainty principle": 12
    - "strong annihilating": 12
    - prolate "finite measure": 1
  - **OpenAlex:**
    - "annihilating pair" 2025-06+: 1482 (top results scanned).
    - Full text "Amrein-Berthier" Nazarov constant 2025-06+: 16.
    - Citing works: Jaming 2007 122 (114 fetched); Iosevich–Jaming–Mayeli 4.
  - **zbMATH:** "Amrein-Berthier" 2024–26: 12.
  - **Web search (5 links each):**
    - ABN constant
    - ABN interval exponent π
    - "sharp Remez inequality entire functions … cosh Ganzburg"
    - Ganzburg "Polynomial inequalities on measurable sets"

### N132 (P005-Q3): Quantitative Zygmund theorem for a union of two Zygmund spectra
- **Verdict:** NO CHANGE.
- **Citations:**
  - M. Saucedo, S. Tikhonov, "A Logvinenko-Sereda theorem for lacunary spectra", arXiv:2603.21950 (Mar 2026, unrefereed).
    - Proves ‖F‖_{L²(ℝ)} ≲ ‖Fχ_E‖ for thick E ⊂ ℝ and F = Σ f_n e^{2πiλ_n x} with spec f_n ⊂ [0,1] and (λ_n) lacunary; answers a question of Kovrijkine.
    - Related only: it is on ℝ, uses thick sets, and has no union structure. Worth adding to the sheet as related work.
  - Sartori 2023, as in N127.
- **Match check:** no source treats unions of Zygmund spectra on 𝕋.
- **Link check:** arxiv.org/abs/2603.21950: 200, Miquel Saucedo, Sergey Tikhonov, 23 Mar 2026. Sartori as in N127.
- **Anticipation:** not found for any of the project's results (equivalence of the weak and strong forms, J translates, anchored unions, unions of k arcs, Lemma D, Proposition F).
- **Most recent confirmation of openness:** no paper on unions of Zygmund spectra was found; Sartori (2023) still assumes R(Λ) < ∞ plus extra hypotheses.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - Zygmund lacunary: 17
    - Zygmund "positive measure" Fourier: 0
    - lacunary logarithm integrable: 4
    - "Hadamard lacunary" uniqueness: 0
    - lacunary Turan: 0
    - Sidon "positive measure" uncertainty: 0
  - **OpenAlex:** "union of lacunary sets uncertainty principle": 0. "Zygmund lacunary sequence logarithm integrable": 0. N93 citing: 14 plus 5.
  - **zbMATH:** Zygmund lacunary 2020–26: 42.
  - **Web search:** lacunary uncertainty unions; Zygmund/Havin.

### N133 (P005-Q4): Optimal exponent β* in the quantitative Zygmund theorem
- **Verdict:** NO CHANGE.
- **Citations:** none new. Saucedo–Tikhonov (2603.21950) gives no explicit power of the measure of E.
- **Match check:** β* is not determined anywhere.
- **Link check:** as in N132.
- **Anticipation:** not found for power 1 up to a log factor on unions of K arcs, on Λ inside an interval of length N, or on periodic Swiss-cheese sets.
- **Most recent confirmation of openness:** no paper states the problem; the latest related result (Sartori 2023) covers only a subclass.
- **Searches done (Dec 20–21, 2026):** as in N132, plus arXiv web "Mikheev": 22 and "Lambda(p) sets": 2.

### N134 (P005-Q5): Semi-one-sided uniqueness without the logarithmic factor
- **Verdict:** NO CHANGE.
- **Citations:** none new. Malman (arXiv:2310.20188) is related only.
- **Match check:** no bound of the form e^{Cab} replacing e^{(1+ε)ab log ab} was found.
- **Link check:** arxiv.org/abs/2310.20188: 200, Bartosz Malman.
- **Anticipation:** not found for the project's results (no logarithm when the large values are localized; constant C > 64; reduction to an H² Turán lemma).
- **Most recent confirmation of openness:** no paper states the problem, and no work citing N93 addresses its Theorem 2.4.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:** "one-sided" "uncertainty principle": 3. Morgan "uncertainty principle": 8. Benedicks "half-line": 0.
  - **OpenAlex:** "one-sided uncertainty principle" 2024+: 200. Full text Morgan one-sided Nazarov: 7. N93 citing: 14 plus 5.
  - **zbMATH:** "uncertainty principle" one-sided 2020–26: 1.
  - **Web search:** semi-one-sided (5).

### N138 (P007-Q1): Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1
- **Verdict:** NO CHANGE.
- **Citations:**
  - P. Jaming, K. Kellay, C. Saba, Y. Wang, "On L¹-norms for non-harmonic trigonometric polynomials with sparse frequencies", J. Fourier Anal. Appl. 31 (2025), DOI 10.1007/s00041-025-10156-9, arXiv:2409.07093. Full text (v1): "Also its validity for T = 1/γ is an open question."
  - P. Jaming, K. Kellay, C. Saba, "The Littlewood problem and non-harmonic Fourier series", Math. Ann. 389, 1939–1961 (Crossref year 2023), DOI 10.1007/s00208-023-02692-w, arXiv:2303.10919: explicit constants for T > 1.
  - P. Jaming, C. Saba, survey, DOI 10.21494/ISTE.OP.2024.1173, arXiv:2311.17714.
  - P. Ohrysko, "A proof of Kahane's conjecture in the Wiener algebra", arXiv:2610.14981 (Oct 2026). Uses the JKS result only "For every L ≥ 72" and notes "The condition L ≥ 72 is equivalent to T ≥ 144π/δ".
  - Integer frequencies only:
    - T. F. Bloom, B. Green, Quart. J. Math. 77 (2026) 541–552, DOI 10.1093/qmath/haag016, arXiv:2602.16482.
    - A. E. Alsalem, arXiv:2612.03970 (Dec 2026, unrefereed, about a different problem).
  - Not relevant:
    - Haak, Jaming, Wang, Wang, arXiv:2603.15193: L² estimates.
    - Buffe, Duca, Robert, arXiv:2611.33122: a control application.
    - Broucke, Matolcsi, Révész, arXiv:2607.27780: Diophantine Littlewood conjecture.
    - An unrefereed note on OpenReview whose PDF shows no authors: Besicovitch-norm (long-interval) version, not T = 1.
- **Match check:** nothing addresses T = 1 (or T = 1/γ) with real frequencies.
- **Link check:**
  - All arXiv abs pages above return 200 with matching title and authors. Examples: 2409.07093 (Jaming, Kellay, Saba, Wang); 2610.14981 (Przemysław Ohrysko, 10 Oct 2026); 2612.03970 (Abdulaziz E. Alsalem, 2 Dec 2026).
  - Crossref 200 for:
    - 10.1007/s00041-025-10156-9: JFAA 31 (2025).
    - 10.1007/s00208-023-02692-w: Math. Ann. 389.
    - 10.21494/iste.op.2024.1173: Jaming–Saba.
    - 10.1093/qmath/haag016: Bloom–Green, QJM 77 (2026) 541–552. doi.org returns 302 without following redirects.
  - openreview.net/references/pdf?id=lW5e8DrQP8: 200; title "The non-periodic Littlewood conjecture", no authors shown.
- **Anticipation:** not found for (i) reduction to Δ ↓ 1, (ii) C(Δ) ≤ 1/(2π) and C_ℤ ≤ 1/π, (iii) failure of diagonal dominance, (iv) two blocks (313.5), (v) protected runs (260.1).
- **Most recent confirmation of openness:**
  - JKSW (arXiv:2409.07093v1): "Also its validity for T = 1/γ is an open question."
  - Ohrysko (Oct 2026) still works with L ≥ 72.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - Littlewood "non-harmonic": 2
    - McGehee Pigno: 4
    - Nazarov Littlewood: 7
    - Ingham L1: 0
    - Littlewood "real frequencies": 1
  - **OpenAlex:**
    - Full text Nazarov "real frequencies" Littlewood 2024+: 1.
    - "Littlewood conjecture non-integer frequencies": 7.
    - Citing works: N95 0; JKS 9; JKSW 4; JS 12.
  - **zbMATH:** Littlewood non-harmonic 2022–26: 5. Littlewood conjecture 2024–26: 273 (titles scanned).
  - **Web search:** Littlewood non-harmonic (5); a Q&A-site search on real-frequency Littlewood (5).

### N139 (P014-Q1): Is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β?
- **Verdict:** NO CHANGE.
- **Citations:**
  - W. Verreault, "Plank theorems and their applications: a survey", Bull. Lond. Math. Soc. 58, e70230, DOI 10.1112/blms.70230, arXiv:2203.05540 (v2), §5.3: "observe that Theorem 5.8 does not require orthogonality of the unit functionals, but only asks for an ℓ2 estimate". It does not mention U(𝕋), condition (D), or largeness.
  - F. Lust-Piquard, J. Funct. Anal. 149 (1997), 352–376, DOI 10.1006/jfan.1997.3111: lists U(𝕋) only as a classical example for the trigonometric system.
  - Related only:
    - Kulikov, Saucedo, Tikhonov, arXiv:2605.06025: C(𝕋) with sparse spectrum.
    - Galicer, Ortega-Moreno, Pinasco, arXiv:2606.02567: weighted strong polarization and a strengthened Bang plank theorem.
    - Bakaev, Yehudayoff, arXiv:2609.30409.
    - Akopyan, Polyanskii, arXiv:2609.36163.
- **Match check:** nothing on U(𝕋) for general Bessel systems.
- **Link check:**
  - arXiv abs pages for 2203.05540, 2605.06025, 2606.02567, 2609.30409 and 2609.36163: all 200 with matching authors.
  - Crossref 200 for 10.1112/blms.70230 (Verreault) and 10.1006/jfan.1997.3111 (Lust-Piquard, J. Funct. Anal. 149(2) 352–376); doi.org returns 302 to the publisher.
- **Most recent confirmation of openness:** Verreault §5.3 (quote above) reports no progress, and nothing later was found.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "coefficient problem" Bang: 0
    - plank Nazarov: 0
    - plank (all fields): 627 (titles scanned)
    - "Bang's lemma": 0
    - "uniformly convergent Fourier series": 5
  - **OpenAlex:**
    - Full text "coefficient problem" plank Bang: 10. "plank problem" 2025+: 114.
    - Search for the Lust-Piquard paper: 11 hits.
    - Citing works: N97 1; Verreault 10; Lust-Piquard 13.
  - **zbMATH:** "coefficient problem" Bang: 2. Lust-Piquard "coefficient problem": 1 (review read).
  - **Web search:** Bang coefficient problem; KKdL large spaces; Lust-Piquard coefficient problem (5 each).

### N141 (P014-Q3): Duality characterization of large spaces (believed false by the author)
- **Verdict:** NO CHANGE. The question is still open.
- **Citations:** F. Lust-Piquard, "On the coefficient problem: a version of the Kahane–Katznelson–de Leeuw theorem for spaces of matrices", J. Funct. Anal. 149 (1997), 352–376, DOI 10.1006/jfan.1997.3111 (zbMATH review Zbl 0912.43008: "The author also provides a very general version of the coefficient problem"). Its last section, "The envelope E(X) of a sequence space X and the coefficient problem", contains:
  - **Example (c):** "Nazarov [N] considers the following condition on the sequence space X: for every b ∈ ℓ², there exists f ∈ X, ‖f‖_X ≤ K, such that Σ_j |b(j)||f(j)| ≥ ‖b‖₂ … An equivalent formulation is that ‖b‖₂ ≤ K‖b‖_{X→ℓ¹} or equivalently ℓ² embeds in E₀(X)". This is condition (D).
  - **Proposition 15:** if every g is dominated by some f, a uniform norm bound follows; and if N(g) = inf{‖f‖_X : |g| ≤ |f|} is equivalent to a norm, it is equivalent to the E(X)-norm.
  - **"The general coefficient problem":** "(ii) Is N(g) … equivalent to a norm when g runs through the finitely supported functions on I?"
  - **"Observation":** the majorant property implies N ≍ ‖·‖_{E(X)}.
- **Match check:** she neither states nor settles Nazarov's conjecture.
- **Link check:** doi.org/10.1006/jfan.1997.3111 returns 302 to the publisher. Crossref 200: title as above, Françoise Lust-Piquard, J. Funct. Anal. 149(2), 352–376, 1997. The full text was read through a search-engine copy.
- **Anticipation: partial, for the framework only.**
  - Under (D) one has E₀(X) = ℓ² up to isomorphism, so her question (ii) for a given X is the per-space form of the project's finite-dimensional question (Question fd).
  - Her Observation covers the unconditional or solid case up to constants; the project calls that case folklore.
  - Not in her paper:
    - The project's reduction theorem (Question 1 holds if and only if Question fd and N142 both hold).
    - The reflexive counterexample construction.
    - The sections principle.
    - The link to Ball's cotype-2 question.
  - `paper/large-spaces/STATUS.md` lists this paper as "Not inspected … it is not cited". Recommendation: cite it and position the reduction against Example (c) and Proposition 15.
- **Most recent confirmation of openness:** Verreault §5.3 (see N139) does not mention the conjecture; no later work was found.
- **Searches done (Dec 20–21, 2026):** as in N139, plus the Lust-Piquard full text.

### N142 (P014-Q4): Is largeness determined by finite subsystems?
- **Verdict:** NO CHANGE.
- **Citations:** Lust-Piquard 1997. In the proof of Theorem 4: "As M is a dual space, a w*-compactness argument allows to pass from finite sequences to infinite ones". That is the standard passage for dual spaces, which the project already credits as standard (unit balls closed in L²). Proposition 15(a) is the converse direction.
- **Match check:** nothing on the general Banach-space question (for example U(𝕋) or the disc algebra).
- **Link check:** as in N141.
- **Anticipation:** not found for lattice norms, unit balls closed in L², ℓ²-sums of finite blocks, or uniformly large interval sections, beyond the standard compactness argument.
- **Most recent confirmation of openness:** Verreault §5.3 does not mention the question; no later work was found.
- **Searches done (Dec 20–21, 2026):** as in N139.

### N143 (P022-Q1): Bounding the Bang degree by the degree or by the Bernstein degree
- **Verdict:** NO CHANGE (stays UNCLEAR).
- **Citations:**
  - A. Rainer, "Effective quasianalytic Remez inequalities on tame sets", arXiv:2606.08183: "The Bang degree is however not a generalization of the polynomial degree and the analogy between the two is limited."
  - A. Rainer, "Bézout bounds and rational points on quasianalytic graphs", arXiv:2610.21725, Theorem 3.1: zeros of p(x,f(x)) are at most N(µ, 12e^{4Hm}d^{2d}B₀, 2, b₀), where b₀ is a lower bound for ‖p‖ on the graph. No comparison with the polynomial degree or the Bernstein degree.
  - M. Bhowmik, S. Pradhan, arXiv:2606.04530 and 2606.04524: use uniform bounds; quote: "Clearly, n_h depends on both the decay of the ratios N_{k−1}/N_k and a lower bound for ‖h‖".
  - R. Pierzchała, Adv. Math. 407 (2022) 108565, DOI 10.1016/j.aim.2022.108565: Markov inequalities and o-minimality; not about the Bang degree.
- **Match check:** no bound of n_f by deg f or by the Bernstein degree.
- **Link check:**
  - arXiv abs pages 2606.08183 and 2610.21725 (Armin Rainer), 2606.04530 and 2606.04524 (Mithun Bhowmik, Sanjib Pradhan), math/0208233 (Nazarov, Sodin, Volberg): all 200 with matching authors.
  - Crossref 200: 10.7146/math.scand.a-14449 (NSV, Math. Scand. 95 (2004), from p. 59); 10.1016/j.aim.2022.108565 (Pierzchała).
- **Most recent confirmation of openness:** Rainer 2026 (quote above).
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "Bang degree": 2
    - "Bang degree" (all fields): 2
    - "Bernstein degree": 4
    - quasianalytic Remez: 1
  - **OpenAlex:** citing works of NSV 37 (all read), Rainer 2606.08183 2, Rainer 2610.21725 0.
  - **zbMATH:** "Bang degree": 3.
  - **Web search:** Bang degree NSV; Bang degree invariance 2026 (5 each).

### N144 (P022-Q2): Calculus of the Bang degree
- **Verdict:** NO CHANGE (stays UNCLEAR).
- **Citations:**
  - Rainer arXiv:2610.21725, Proposition 3.3: if f is (µ|_N, M₀)-smooth and p ∈ P_{2d}, then h = p(x,f(x)) is (2µ|_N, ½e^{4Hm}d^{2d}‖p‖)-smooth.
    - This is a closure statement at the level of classes ("passing to a modified class"); h's Bang degree is then read off from ‖h‖, not bounded via n_f. The sheet could mention it as the closest statement.
  - Rainer arXiv:2606.08183, Lemma 2.8: the shift rule, already in the sheet.
- **Match check:** no estimate of n_{f+g}, n_{fg}, n_{f/g} or n_{f′} in terms of n_f and n_g.
- **Link check:** as in N143.
- **Most recent confirmation of openness:** Rainer (Oct 2026) gives only class-level closure.
- **Searches done (Dec 20–21, 2026):** as in N143.

### N145 (P022-Q3): Invariance of the Bang degree under real-analytic diffeomorphisms
- **Verdict:** NO CHANGE (stays UNCLEAR).
- **Citations:**
  - Bhowmik–Pradhan, arXiv:2606.04530: works in quasi-analytic charts, using class membership [DR16, Thm 2.3] and uniform bounds n_{N,s}; no Bang-degree comparison under composition.
  - Rainer's two papers do not treat changes of variable.
- **Match check:** no estimate n_{f∘φ} ≤ C n_f + C′ was found.
- **Link check:** as in N143.
- **Most recent confirmation of openness:** no paper on composition was found (Jun–Oct 2026 works checked).
- **Searches done (Dec 20–21, 2026):** as in N143.

### N147 (P026-Q2): Disc version with capacity
- **Verdict:** NO CHANGE (stays UNCLEAR).
- **Citations:** none found on capacity of sublevel sets of logarithmic potentials in this form.
- **Match check:** not applicable.
- **Link check:** arxiv.org/abs/math/0301217: 200, Borichev, Nazarov, Sodin. Crossref 200 for 10.7146/math.scand.a-14448 (Math. Scand. 95 (2004), from p. 44).
- **Anticipation:** the exact Green-capacity bound is "known in substance", as the sheet itself says. No anticipation of the logarithmic-capacity obstructions was found.
- **Most recent confirmation of openness:** no literature on the question was found; BNS has 4 citing works, none relevant.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "logarithmic potential" sublevel: 0
    - Remez subharmonic: 0
    - capacity sublevel logarithmic: 4
  - **OpenAlex:** "capacity sublevel sets subharmonic" 2015+: 3. Full text "Borichev" "Nazarov" "Sodin" quasianalytic capacity 2020+: 0. BNS citing: 4.
  - **zbMATH:** capacity sublevel subharmonic 2015–26: 6.

### N148 (P026-Q3): Constructive proof and sharp quantitative form of Beurling's theorem
- **Verdict:** NO CHANGE (stays UNCLEAR).
- **Citations:**
  - A. Brudnyi, J. Approx. Theory 200 (2015), 259–293, DOI 10.1016/j.jat.2015.08.004 (journal title "On Bernstein classes of well approximable maps"), arXiv:1505.03322 (arXiv title "On Bernstein classes of quasianalytic maps"). Uses Beurling's theorem as known: "(4) (Beurling [Be]) The zero locus of each f ≢ 0 in B*(C(I),V) has Lebesgue measure 0."
  - W. Pleśniak, "Identity principles for Bernstein quasianalytic functions", Comment. Math. 53 (2013), DOI 10.14708/cm.v53i2.783.
  - Related only:
    - S. Sodin, "On a uniqueness theorem of E. B. Vul", Constr. Approx. 53 (2021) 235–248, DOI 10.1007/s00365-020-09505-2, arXiv:1903.01749.
    - A. Kiro, arXiv:2601.06812.
- **Match check:** no constructive proof and no sharp Remez-type form.
- **Link check:**
  - arXiv abs pages 1505.03322 (Alexander Brudnyi), 1903.01749 (Sasha Sodin, with the Constr. Approx. reference) and 2601.06812 (Aver Kiro): all 200 with matching authors.
  - Crossref 200 for 10.1016/j.jat.2015.08.004, 10.14708/cm.v53i2.783 and 10.1007/s00365-020-09505-2.
- **Most recent confirmation of openness:** Brudnyi 2015 (quote above); nothing later was found.
- **Searches done (Dec 20–21, 2026):**
  - **arXiv web:**
    - "Bernstein quasianalytic": 0
    - Beurling quasianalytic: 10
    - "Bernstein classes" quasianalytic: 2
    - quasianalytic "best approximation": 0
  - **OpenAlex:** "Bernstein quasianalytic": 9. Full text Beurling quasianalyticity Bernstein class "best approximation" 2022+: 0. BNS citing: 4.
  - **zbMATH:** Bernstein quasianalytic: 22. Beurling quasianalytic 2015–26: 15.
  - **Web search:** Bernstein quasianalytic BNS; Brudnyi Bernstein classes; Pleśniak identity principles (5 each).