# Literature re-check, batch C (worker bc-6cafdab9-0941-5db8-a53d-1c2a643a097e)

Verbatim final report of the batch worker (received 2026-12-20 19:58 PT). Verdicts are proposals; status changes are applied only after the coordinator's checks recorded in `LOG.md`.

# Batch C literature re-check (Dec 20-21, 2026)

N062: NO CHANGE - no proof or counterexample without univalence; the 13 works citing Marshall–Smith (1999) and the 10 citing Ortel–Smith (1988) add nothing; the project's constants are not anticipated.
N063: CLAIMED (unrefereed AI-assisted claim) - a mass-posted repository manuscript (Dec 15, 2026) claimed invariant matchings to GEF zeros and Ginibre points with e^{-cR^4} tails; the repository removed it as spam on Dec 18, 2026 (HTTP 410). Literature status stays PARTIALLY SOLVED.
N064: NO CHANGE - nothing on the length of the gradient curve after Nazarov–Sodin–Volberg (2007) (71 citing works checked); the project's bounds are not anticipated.
N066: NO CHANGE - no tail bounds for N_z in the literature; a removed Dec 2026 repository manuscript about E N_z asserts nothing on tails; the project's bounds are not anticipated.
N067: NO CHANGE - nothing on M after Abreu (2022); the project's results (mean degree 8, E⁰M < 8) are not anticipated.
N068: NO CHANGE - Question 12.5 of Nazarov–Sodin–Volberg still unanswered; the project's structure theorem is not anticipated.
N069: NO CHANGE - Holden–Peres–Zhai (2021) Theorem 4 (counting maxima) is still the only literature input; the project's skeleton results are not anticipated.
N073: NO CHANGE - no representation of GEF zeros as a lattice perturbation with weakly correlated displacements; 2026 perturbed-lattice preprints treat other questions.
N076: NO CHANGE - exact JLM constants for GEF zeros still unknown in the literature; the project's moderate-deviation constant for 1/2<α<1 is not anticipated.
N078: NO CHANGE - no large or huge deviation results for smooth linear statistics at t ≳ r; the project's results are not anticipated.
N079: SOLVED (preprint) - Nishry–Paquette, arXiv:2403.19380, Theorem 1.4, proves F(D)=C a.s. for every unbounded critical-regular GAF, exactly the class in the sheet's precise restatement. Under the recheck policy, reclassify UNCLEAR → SOLVED (preprint) and keep the caveat that "decaying regularly" is undefined.
N080: NO CHANGE - the exponent 6 is not improved in the literature (2026 users still quote it); the project's 2 ≤ κ* ≤ 3 is not anticipated.
N219: NO CHANGE - endpoint σ=1/p still open in d=2,3 (Roos–Seeger v2, May 2026; Gan–He–Li–Wu v2, Jan 2026); new unrefereed repository manuscripts keep a loss.
N223: NO CHANGE - no ln^n N lower bound for general bounded sets containing a ball; the 2026 papers on Lebesgue constants treat other settings; the project's results are not anticipated.
N225: NO CHANGE - Q6 solved (Muirhead–Rivera–Vanneuville 2023), Q2 only for short-range fields; RPW nodal-line boundedness and RPW component-count variance asymptotics still open (McAuley, Feb 2026).
N227: CLAIMED (unrefereed AI-assisted claim) - Wang, arXiv:2609.11444 (AI assistance disclosed), is still unrefereed, uncited and independently unverified as of Dec 21, 2026; status stays UNCLEAR.
N230: NO CHANGE - n=7 still open. Sheet correction: Beeson's arXiv:2607.19572 (cited as [Bee3]) was withdrawn on Sep 24, 2026. The project's SAT results are not anticipated.
N233: NO CHANGE - nothing on random spectra of size n^p in this setting; the project's results are not anticipated.
N234: PARTIALLY SOLVED - new results - Zhang, arXiv:2607.10501 (accepted at SODA 2027; AI assistance disclosed), Theorem 1.1, gives the case where E is an interval (more generally, E has small diameter): B(x)=O(√x), ε_n=O(log n). General measurable E is still open; the project's results are not anticipated.
N235: NO CHANGE - nothing on the forced constant-coefficient chain; 2026 dyadic and shell-model papers treat coefficients growing geometrically.

### N062 (P031-Q2): Marshall–Smith angular-mass inequality without univalence
- Verdict: NO CHANGE
- Citations: no new result. Source and background, both already in the sheet:
  - D. E. Marshall, W. Smith, "The angular distribution of mass by Bergman functions", Rev. Mat. Iberoam. 15 (1999) 93–116, DOI 10.4171/rmi/251. Proves inequality (1.1) for univalent f and states that the non-univalent case is open.
  - M. Ortel, W. Smith, "The argument of an extremal dilatation", Proc. Amer. Math. Soc. 104 (1988) 498–502, DOI 10.1090/S0002-9939-1988-0962819-2. Gives the equivalent quasiconformal formulation.
- Match check: no work proves the inequality for non-univalent f or gives a counterexample.
- Link check:
  - https://doi.org/10.4171/rmi/251 → 302; Crossref API 200: "The angular distribution of mass by Bergman functions", Donald E. Marshall, Wayne Smith, Rev. Mat. Iberoam. 15 (1999) 93–116.
  - https://doi.org/10.1090/S0002-9939-1988-0962819-2 → 302; Crossref 200: "The argument of an extremal dilatation", Marvin Ortel, Wayne Smith, PAMS 104 (1988) 498–502.
- Anticipation: not found. The project's results (C₀₀ < 5.0543; δ(ε) > 0 for ε > 83.70°, with δ(π/2) ≥ 0.0989; the two-sector bound for ε > 78.59°) appear in none of the 13 citing works of Marshall–Smith or the 10 of Ortel–Smith (OpenAlex), and nowhere else that I found.
- Most recent confirmation of openness: Marshall–Smith (1999): "it is an open problem to prove (1.1) without the restriction that f be univalent". No later statement or progress found; none of the citing works is from 2025–2026.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Marshall–Smith 13, Ortel–Smith 10 (all screened).
  - OpenAlex full text: "angular distribution of mass" 140; "inverse image of sectors" 3; "Ortel and Smith" 23.
  - arXiv API: all:"extremal dilatation" 3; abs:Bergman AND abs:sector AND abs:univalent 0; all:"angular distribution" AND all:Bergman 1.
  - zbMATH web: ab:"angular distribution" 371 (noise; recent entries screened); ab:"inverse image of sectors" returned a bot-protection page, so no count.
  - Web search earlier in this run (exact string not retained): 5 results, nothing new.

### N063 (P037-Q1, P067-Q9): Matching or transport to GEF zeros (and to $\mathcal S$, $\mathcal G$) with tails $e^{-cR^4}$
- Verdict: CLAIMED (unrefereed AI-assisted claim). The literature status stays PARTIALLY SOLVED: the claim was mass-posted, cannot be verified, and has been removed.
- Citations:
  - The claim. Z. He (name as in the record metadata), "Signed flux and invariant matchings at the scale of holes", unrefereed repository manuscript, Zenodo, Dec 15, 2026, DOI 10.5281/zenodo.25225186. It claims translation-invariant perfect matchings from the lattice to the GEF zero set and to the Ginibre process with P{|M(0)| ≥ r} ≤ C e^{-c r^4}, the hole-probability order. That would settle the GEF and G parts.
    - The repository removed the record on Dec 18, 2026 (tombstone: reason "Spam", "User was blocked").
    - The same account posted at least 200 manuscripts on unrelated subjects from October 2026 on, which is consistent with automated generation.
    - No refereed, human-readable proof exists.
  - Already in the sheet: D. Elboim, Y. Spinka, O. Yakir, "Optimal matchings of randomly perturbed lattices", IMRN 2026, DOI 10.1093/imrn/rnag034, arXiv:2506.16873. Theorem 1.1 solves the $\mathcal S$ part; GEF and Ginibre are matched only with a logarithmic correction.
  - New 2026 preprints, related but not answering:
    - Y. Spinka, O. Yakir, arXiv:2601.08983: factor matchings on non-amenable unimodular graphs.
    - Flimmel, arXiv:2610.24650: void probabilities for perturbed lattices under mixing.
    - A. Borichev, M. Sodin, arXiv:2612.20299: Bargmann–Fock excess of the randomly perturbed lattice.
- Match check: the removed manuscript's stated theorem would match the GEF and G parts exactly (same tails e^{-cR^4}), but it is unverifiable. Nothing refereed, and no preprint by established researchers, removes the logarithmic correction for GEF zeros or for Ginibre.
- Link check:
  - https://doi.org/10.5281/zenodo.25225186 → 302 → zenodo.org/records/25225187 HTTP 410 (removal page: "Spam", "User was blocked", December 18, 2026). DataCite API 200: title as above, creator "He, Zixuan", 2026.
  - https://doi.org/10.1093/imrn/rnag034 → 302; Crossref 200: "Optimal Matchings of Randomly Perturbed Lattices", Dor Elboim, Yinon Spinka, Oren Yakir, IMRN 2026.
  - https://arxiv.org/abs/2506.16873: 200, same title and authors (v1 Jun 20, 2025).
  - https://arxiv.org/abs/2601.08983: 200, "Optimal factor matchings for point processes on non-amenable unimodular graphs", Spinka, Yakir.
  - https://arxiv.org/abs/2610.24650: 200, "Void probabilities for perturbed lattices under mixing", Flimmel.
  - https://arxiv.org/abs/2612.20299: 200, "The Bargmann-Fock excess for the randomly perturbed lattice", Borichev, Sodin.
- Most recent confirmation of openness: Elboim–Spinka–Yakir, IMRN 2026, §4.2: "We do not know whether the logarithmic correction can be removed for the GEF zeros, and it would be interesting to find out." No later refereed or established-author statement.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nazarov–Sodin–Volberg 2007 71; Nazarov–Sodin ICM 2010 39; Elboim–Spinka–Yakir 9.
  - OpenAlex full text: "invariant matching" + "Gaussian entire function" 2; "translation invariant matching" 35; "hole probability" + "matching" (from 2025-06-01) 56.
  - arXiv API: abs:matching AND abs:"perturbed lattice" 10; abs:matching AND abs:"Gaussian entire" 0; abs:Ginibre AND abs:matching 13; abs:"hole probability" AND abs:matching 2; abs:allocation AND abs:zeros AND abs:Gaussian 74.
  - zbMATH web: ab:"hole probability" py:2024-2026 7; ab:"Gaussian entire function" ab:matching returned a bot-protection page.
  - Web search earlier in this run (exact strings not retained): found the repository manuscript.
  - Repository record page and DataCite metadata checks.

### N064 (P037-Q2): Tail of the length of the gradient curve to the sink
- Verdict: NO CHANGE
- Citations: no new result. Source: F. Nazarov, M. Sodin, A. Volberg, "Transportation to random zeroes by the gradient flow", Geom. Funct. Anal. 17 (2007) 887–935, DOI 10.1007/s00039-007-0613-z, arXiv:math/0510654, Question 12.2.
- Match check: no work after the source bounds P{ℓ_z > R}.
- Link check:
  - https://doi.org/10.1007/s00039-007-0613-z → 302; Crossref 200: "Transportation to Random Zeroes by the Gradient Flow", Fedor Nazarov, Mikhail Sodin, Alexander Volberg, GAFA 17 (2007) 887–935.
  - https://arxiv.org/abs/math/0510654: 200, same title and authors (v3 Mar 5, 2007).
- Anticipation: not found. The project's bounds e^{-CR^{3/2}(log R)^{1/4}} ≤ P{ℓ_z > R} ≤ C R^4 e^{-4R}, and the fact that the travel time is Exp(2) independently of the environment, appear in none of the 71 citing works of the source.
- Most recent confirmation of openness: only the source (2007); no later mention found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of the source: 71 (all screened).
  - OpenAlex full text: "gravitational allocation" 83.
  - arXiv API: abs:"gradient flow" AND abs:"Gaussian entire" 1 (the source); abs:"gravitational allocation" 1.
  - zbMATH web: ab:"gradient flow" ab:"random zeroes" returned a bot-protection page.
  - Web search "mathoverflow gaussian entire function zeros gravitational allocation basins number of neighbours skeleton": 5 results, nothing new.

### N066 (P037-Q4): Tails of the number $N_z$ of neighbouring basins
- Verdict: NO CHANGE
- Citations: no new result on tails.
  - Seen and set aside: Z. He (name as in the metadata), "Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds", Zenodo, Dec 2026, DOI 10.5281/zenodo.25026503. It concerns E N_z (problem N065, outside this batch), and its description states: "No numerical value of E N_z, neighbour-count tail, or maximum-degree law is asserted." The repository removed it as spam on Dec 18, 2026.
  - Source: Nazarov–Sodin–Volberg (2007), Question 12.4.
- Match check: nothing bounds P{N_z ≥ N}.
- Link check:
  - https://doi.org/10.5281/zenodo.25026503 → 302 → zenodo.org/records/25026504 HTTP 410 (removal page: "Spam", December 18, 2026). DataCite API 200: title as above, creator "He, Zixuan".
  - Source links as under N064 (302/200).
- Anticipation: not found. The project's bounds exp(−½N² log N − 4N²) ≤ P{N_z ≥ N} ≤ C exp(−c√N (log N)^{3/2}) appear in none of the source's 71 citing works, and nowhere else that I found.
- Most recent confirmation of openness: only the source, Question 12.4 (2007), which asks to find the order of decay of P{N_z > N}; no later mention.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of the source: 71.
  - OpenAlex full text: "basins of attraction" + "gravitational allocation" 8.
  - arXiv API: abs:basins AND abs:Gaussian AND abs:zeros 12 (none relevant).
  - zbMATH web: ab:"gravitational allocation" 3 (all known).
  - Web search as under N064.

### N067 (P037-Q5, P067-Q11): Number $M$ of basins meeting at a local maximum: mean $8$ and tails
- Verdict: NO CHANGE
- Citations: no new result. Known: L. D. Abreu, "Local maxima of white noise spectrograms and Gaussian entire functions", J. Fourier Anal. Appl. 28 (2022), DOI 10.1007/s00041-022-09979-7, arXiv:2210.06721. It gives the intensity of local maxima (already in the sheet; its Remark 6 is the sheet's openness confirmation).
- Match check: nothing on E⁰M or the tails of M.
- Link check:
  - https://doi.org/10.1007/s00041-022-09979-7 → 302; Crossref 200: "Local Maxima of White Noise Spectrograms and Gaussian Entire Functions", Luís Daniel Abreu, JFAA 28 (2022).
  - https://arxiv.org/abs/2210.06721: 200, same.
- Anticipation: not found. The project's results (mean degree 8 under the Palm measure, and E⁰M < 8 because of bridges) are not in Abreu's 15 citing works (OpenAlex, up from 11 on Dec 6; none on the skeleton) or in the source's 71.
- Most recent confirmation of openness: Abreu (2022), Remark 6, as in the sheet; nothing later.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Abreu 2022 15; Nazarov–Sodin–Volberg 2007 71.
  - arXiv API: abs:saddle AND abs:"Gaussian entire" 1 (after an HTTP 429 retry).
  - Web search as under N064.

### N068 (P037-Q6, P067-Q12): Almost-sure topological restrictions on finite parts of the skeleton
- Verdict: NO CHANGE
- Citations: no new result.
  - Source: Nazarov–Sodin–Volberg (2007), Question 12.5.
  - Also: F. Nazarov, M. Sodin, "Random complex zeroes and random nodal lines", Proc. ICM 2010, Vol. III, 1450–1484, DOI 10.1142/9789814324359_0106, arXiv:1003.4237.
- Match check: no result on almost-sure topological restrictions.
- Link check:
  - https://doi.org/10.1142/9789814324359_0106 → 302; Crossref 200: "Random Complex Zeroes and Random Nodal Lines", Fedor Nazarov, Mikhail Sodin, Proc. ICM 2010, 1450–1484.
  - https://arxiv.org/abs/1003.4237: 200.
- Anticipation: not found. The project's structure theorem, and the configuration Θ that occurs with positive probability, are not in the 39 citing works of the ICM survey or the 71 of the 2007 paper.
- Most recent confirmation of openness: ICM survey (2010): "We do not know whether there are any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely." No later statement found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: ICM survey 39; 2007 paper 71.
  - OpenAlex full text: "gravitational allocation" + "skeleton" 7.
  - arXiv API: abs:skeleton AND abs:"gradient flow" 3 (none relevant).
  - Web search as under N064.

### N069 (P037-Q7, ATT-nsv-allocation-maxima-graph): Skeletons realized for $N$ uniform points on the sphere
- Verdict: NO CHANGE
- Citations: no new result. Known: N. Holden, Y. Peres, A. Zhai, "Gravitational allocation for uniform points on the sphere", Ann. Probab. 49 (2021) 287–321, DOI 10.1214/20-AOP1452, arXiv:1704.08238. Theorem 4 shows the expected number of local maxima is of order n/log n; it addresses only the counting part of NSV Question 12.6 (already in the sheet).
- Match check: no characterization of which skeletons are realized.
- Link check:
  - https://doi.org/10.1214/20-AOP1452 → 302; Crossref 200: "Gravitational allocation for uniform points on the sphere", Nina Holden, Yuval Peres, Alex Zhai, Ann. Probab. 49 (2021) 287–321.
  - https://arxiv.org/abs/1704.08238: 200.
- Anticipation: not found. None of the following is in Holden–Peres–Zhai or its 8 citing works:
  - S = N + M − 2, M ≤ 2N − 4, S ≤ 3N − 6, and at most 5N − 10 critical points;
  - the N = 3 case, where both the figure-eight and the theta skeleton occur.
- Most recent confirmation of openness: Holden–Peres–Zhai (2021) treat only the counting aspect; no later work.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Holden–Peres–Zhai 8; Nazarov–Sodin–Volberg 2007 71.
  - OpenAlex full text: "gravitational allocation" + "sphere" 40.
  - zbMATH web: ab:"gravitational allocation" 3.
  - Web search "gravitational allocation sphere uniform random points skeleton basins local maxima graph structure": 5 results, nothing new.

### N073 (P067-Q10): Zeros as weakly correlated perturbations of the lattice
- Verdict: NO CHANGE
- Citations:
  - Source: M. Sodin, B. Tsirelson, "Random complex zeroes, II. Perturbed lattice", Israel J. Math. 152 (2006) 105–124, DOI 10.1007/bf02771978, arXiv:math/0309449.
  - New, related only: A. Borichev, M. Sodin, arXiv:2612.20299 (Dec 2026), the Bargmann–Fock excess of the randomly perturbed lattice. This is a statement about perturbed lattices, not a representation of GEF zeros.
- Match check: no work represents GEF zeros as a perturbation of the lattice with weakly correlated displacements. Even the removed N063 manuscript, if correct, would give only a matching with e^{-cr^4} tails, without decorrelation.
- Link check:
  - https://doi.org/10.1007/bf02771978 → 302; Crossref 200: "Random complex zeroes, II. Perturbed lattice", Sodin, Tsirelson, Israel J. Math. 152 (2006) 105–124.
  - https://arxiv.org/abs/math/0309449: 200.
  - https://arxiv.org/abs/2612.20299: 200, "The Bargmann-Fock excess for the randomly perturbed lattice", Borichev, Sodin.
- Most recent confirmation of openness: implicit only. Elboim–Spinka–Yakir (IMRN 2026, §4.2) leave open even the matching question for GEF zeros (quoted under N063).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of Sodin–Tsirelson II: 42.
  - OpenAlex full text: "perturbed lattice" + "Gaussian entire function" 27.
  - arXiv API: abs:"perturbed lattice" AND abs:zeros 16; abs:"Gaussian entire" AND abs:lattice AND abs:perturbation 1 (after an HTTP 429 retry).
  - zbMATH web: ab:"perturbed lattice" ab:zeros 2.

### N076 (P067-Q6): Exact constants in the Jancovici–Lebowitz–Manificat law
- Verdict: NO CHANGE
- Citations: no new result.
  - Source: F. Nazarov, M. Sodin, A. Volberg, "The Jancovici–Lebowitz–Manificat law for large fluctuations of random complex zeroes", Comm. Math. Phys. 284 (2008) 833–865, DOI 10.1007/s00220-008-0646-7, arXiv:0707.3863. Gives exponents only.
  - B. Tsirelson, "Moderate deviations for random fields and random complex zeroes", arXiv:0801.1050. Gaussian moderate deviations for smooth test functions only: "I consider only smooth test functions, leaving aside interesting effects of sharp boundary".
  - F. Nazarov, M. Sodin, "Fluctuations in random complex zeroes: asymptotic normality revisited", IMRN 2011, no. 24, 5720–5759, arXiv:1003.4251. Variance and asymptotic normality only; no deviation constants.
- Match check: no exact constant for any α is proved for the number of zeros in a disc.
- Link check:
  - https://doi.org/10.1007/s00220-008-0646-7 → 302; Crossref 200: Nazarov, Sodin, Volberg, CMP 284 (2008) 833–865.
  - https://arxiv.org/abs/0707.3863: 200.
  - https://arxiv.org/abs/0801.1050: 200, "Moderate deviations for random fields and random complex zeroes", Tsirelson.
  - https://arxiv.org/abs/1003.4251: 200, "Fluctuations in random complex zeroes: Asymptotic normality revisited", Nazarov, Sodin (jref IMRN 2011).
  - https://doi.org/10.1007/s00365-018-9418-6 → 302; Crossref 200: Ghosh, Nishry, Constr. Approx. 48 (2018) 101–136.
- Anticipation: not found. The project's moderate-deviation limit −z²/(2c₁) for √R ≪ t_R ≪ R/(log R)^{15}, which gives the exact JLM constant for 1/2 < α < 1, is not in:
  - the 36 citing works of the source, the 32 of Ghosh–Nishry 2018 or the 25 of Ghosh–Nishry (CPAM);
  - Tsirelson 2008 (smooth statistics only) or Nazarov–Sodin 2011.

  The variance asymptotic itself is classical and is already credited in the sheet.
- Most recent confirmation of openness: Ghosh–Nishry, Constr. Approx. 48 (2018), Remark 5.1: "It seems that no such expression is known for a=1". No later GEF result found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: source 36; Ghosh–Nishry 2018 32; Ghosh–Nishry CPAM 25.
  - OpenAlex full text: "Jancovici-Lebowitz-Manificat" 30; "Jancovici, Lebowitz and Manificat" 9; "moderate deviations" + "Gaussian entire function" 12.
  - arXiv API: abs:Jancovici AND abs:Lebowitz 5.
  - zbMATH web: ab:"Jancovici" 18.

### N078 (P067-Q8): Large and huge deviations for smooth linear statistics ($t\gtrsim r$)
- Verdict: NO CHANGE
- Citations: no new result.
  - Source: Nazarov–Sodin ICM 2010 survey (links under N068).
  - Related, known: Tsirelson arXiv:0801.1050, moderate deviations for smooth statistics below the scale r.
  - New, unrelated: Zhu–Guo, "Higher-order sum rules for zeros of the planar Gaussian entire function", arXiv:2610.23697 (Oct 2026). Exact identities, no deviation bounds.
- Match check: no unconditional large or huge deviation result for smooth linear statistics at t ≳ r.
- Link check:
  - https://arxiv.org/abs/2610.23697: 200, title as above, Zhu, Guo.
  - https://arxiv.org/abs/0801.1050: 200.
  - Survey links as under N068.
- Anticipation: not found. The project's orders of magnitude for t ≳ r, and its exact asymptotics for r ≪ t ≪ r³ and for t ≫ r³, are not in the literature. Tsirelson covers only the moderate range, as the sheet already notes.
- Most recent confirmation of openness: the survey sentence quoted in the sheet. No 2025–2026 work on this range found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: ICM survey 39; Krishnapur 2006 (overcrowding) 40; Sodin–Tsirelson II 42.
  - OpenAlex full text: "linear statistics" + "Gaussian entire function" (from 2025) 14; "large deviations" + "Gaussian entire function" (from 2025) 10.
  - arXiv API: abs:"linear statistics" AND abs:"Gaussian entire" 3.
  - zbMATH web: ab:"linear statistics" ab:"Gaussian entire" 4.

### N079 (P090-Q1): Range of Gaussian Taylor series in the critical regime (Question 1.4)
- Verdict: SOLVED (preprint). In catalog terms: reclassify UNCLEAR → SOLVED (preprint) for the sheet's precise restatement, with the caveat below.
- Citations: A. Nishry, E. Paquette, "The image of random analytic functions: coverage of the complex plane via branching processes", arXiv:2403.19380 (v1 Mar 28, 2024; v2 May 23, 2024). Unrefereed; no journal version or DOI found (arXiv jref empty; Crossref bibliographic query and OpenAlex, Dec 21, 2026).
  - Definition 1.3: a GAF is critical-regular if a_n = n^{-1/2}(log(n+1))^{-β} ω(log(n+1)), with β ∈ [1/2, 1] and ω slowly varying.
  - Theorem 1.4: every unbounded critical-regular GAF F = Σ ξ_n a_n z^n satisfies F(𝔻) = ℂ almost surely.
  - Remark 1.5: the proof works under Σ_m m^{-2β} ω²(m) < ∞ and Σ_m m^{-β} ω(m) = ∞.
- Match check:
  - The sheet's precise restatement asks, for standard complex Gaussian ξ_k and a "regularly decaying" a_k (example class exactly as in Definition 1.3) with Σ a_k² < ∞ and Σ a_k/√k = ∞, whether F(𝔻) = ℂ a.s.
  - For this class, comparing dyadic blocks: Σ a_k² < ∞ ⇔ Σ m^{-2β} ω(m)² < ∞, and Σ a_k/√k = ∞ ⇔ Σ m^{-β} ω(m) = ∞, which are Remark 1.5's conditions.
  - Σ a_k/√k = ∞ makes F a.s. unbounded (Fernique's theorem, recalled in the source), so Theorem 1.4 applies.
  - Hence Theorem 1.4 gives the stated conclusion for every sequence in the class: same Gaussian setting, same hypotheses, same conclusion.
  - The authors are established researchers (Nishry co-authored the source paper of the question). The work is from 2024, not AI-assisted, and not disputed. Under the recheck policy it counts as SOLVED (preprint).
  - The sheet's two reasons for UNCLEAR were (a) unrefereed, which the policy now covers, and (b) "decaying regularly" is undefined in the source.
  - Caveat to keep: "critical-regular" means that k^{1/2} a_k is regularly varying in log k. Decaying sequences outside this class, Kahane's general dichotomy, and the Rademacher analogue remain open.
- Link check:
  - https://arxiv.org/abs/2403.19380: 200, title as above, Nishry, Alon; Paquette, Elliot; v2 May 23, 2024; no journal reference.
  - https://doi.org/10.1090/S1061-0022-2014-01300-3 → 302; Crossref 200: "Log-integrability of Rademacher Fourier series, with applications to random analytic functions", F. Nazarov, A. Nishry, M. Sodin, St. Petersburg Math. J. 25 (2014) 467–494 (source of Question 1.4).
  - https://arxiv.org/abs/1301.0529: 200, same (jref Algebra i Analiz 25 (2013), no. 3).
- Most recent confirmation of openness (residual parts only): Nishry–Paquette, Question 1.9: "For an unbounded Rademacher analytic function F: 𝔻 → ℂ with Σ a_n² < ∞, is F(𝔻) = ℂ?"
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nishry–Paquette 0; source 20 (2026 items screened; none disputes or extends Nishry–Paquette).
  - OpenAlex full text: "random Taylor series" (from 2024-06-01) 17; "critical-regular" 494 (noise).
  - arXiv API: abs:"random Taylor series" 9.
  - zbMATH web: ab:"random Taylor series" py:2023-2026 3 (Nishry–Paquette listed as a preprint).
  - Crossref bibliographic query for the title: no journal version.
  - Web search "mathoverflow random Taylor series Gaussian coefficients range whole complex plane Kahane critical case": 5 results, nothing new.

### N080 (P090-Q2): Sharp exponent in the distributional inequality for Rademacher Fourier series
- Verdict: NO CHANGE
- Citations: no new result.
  - Source: Nazarov–Nishry–Sodin (links under N079).
  - Seen: S. Kawada, "Universal Radial Laws for Random Polynomials: Erdős Problem #522 and Non-Universal Fluctuations", arXiv:2610.11324 (Oct 2026). Uses the source inequality with exponent 6, so it is not an improvement.
- Match check: no improvement of the exponent 6.
- Link check:
  - https://arxiv.org/abs/2610.11324: 200, title as above, Kawada, Sebastien.
  - Source links as under N079 (302/200).
- Anticipation: not found. The project's improvement of the exponent to 4 and then 3 (so 2 ≤ κ* ≤ 3) is not in:
  - the source's 20 citing works or the 5 citing works of Nazarov–Nishry–Sodin 2016 (Rademacher Taylor series);
  - Kawada 2026.
- Most recent confirmation of openness: implicit only. Kawada's 2026 preprint still uses (Cp)^{6p}, as in the sheet; nothing later.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: source 20; Nazarov–Nishry–Sodin 2016 5.
  - OpenAlex full text: "Rademacher Fourier series" 22; "log-integrability" + "Rademacher" 24.
  - arXiv API: abs:Rademacher AND abs:Fourier AND abs:series 18 (2025–26 hits unrelated).
  - zbMATH web: ab:"Rademacher Fourier series" returned a bot-protection page.

### N219 (ATT-hns-endpoint-local-smoothing): Endpoint ($\varepsilon=0$) local smoothing for the wave equation
- Verdict: NO CHANGE
- Citations: no new result.
  - Known: Y. Heo, F. Nazarov, A. Seeger, "Radial Fourier multipliers in high dimensions", Acta Math. 206 (2011) 55–92, DOI 10.1007/s11511-011-0059-x, arXiv:0902.0943. Theorem 1.2 gives the endpoint for d ≥ 4 and p > 2(d−1)/(d−3).
  - Openness confirmations: J. Roos, A. Seeger, "Problems on spherical maximal functions", arXiv:2511.11283 v2 (May 10, 2026); S. Gan, D. He, X. Li, S. Wu, "On local smoothing estimates for wave equations", arXiv:2502.05973 v2 (Jan 4, 2026).
  - Unrefereed repository manuscript: X. Chen (name as in the metadata), "Critical local smoothing for convex homogeneous phases", Zenodo 2026, DOI 10.5281/zenodo.23683446. Its estimates carry a loss, not ε = 0. The October 2026 AI-generated manuscript already recorded in the sheet also keeps the ε-loss.
  - 2026 arXiv items, not at σ = 1/p:
    - He–Sikora, arXiv:2612.14230;
    - Rozendaal–Schippa, "Local smoothing for rough wave equations", arXiv:2608.01440;
    - Lee–Lee–Oh, arXiv:2610.04968.
- Match check: no proof of the σ = 1/p estimate in d = 2, 3, or in the intermediate range 2d/(d−1) < p ≤ 2(d−1)/(d−3) for d ≥ 4.
- Link check:
  - https://doi.org/10.1007/s11511-011-0059-x → 302; Crossref 200: "Radial Fourier multipliers in high dimensions", Yaryong Heo, Fëdor Nazarov, Andreas Seeger, Acta Math. 206 (2011) 55–92.
  - https://arxiv.org/abs/0902.0943: 200.
  - https://arxiv.org/abs/2511.11283: 200, Roos, Seeger (v2 May 10, 2026).
  - https://arxiv.org/abs/2502.05973: 200, Gan, He, Li, Wu (v2 Jan 4, 2026).
  - https://doi.org/10.5281/zenodo.23683446 → 302 → zenodo.org/records/23683447 HTTP 200. DataCite 200: "Critical local smoothing for convex homogeneous phases", Chen, Xi.
  - arXiv:2612.14230 200 ("Resolvent Growth, Bochner–Riesz Summability, and the Fefferman Obstruction", He, Sikora); arXiv:2608.01440 200; arXiv:2610.04968 200 ("The strong ℓ^r spherical maximal function", Lee, Lee, Oh).
- Most recent confirmation of openness:
  - Roos–Seeger v2 (May 10, 2026): "no such endpoint bound is currently available in dimensions two and three".
  - Gan–He–Li–Wu v2 (Jan 4, 2026), Remark 1.4: "It is open whether there are local smoothing estimates at the endpoint σ=1/p for dimensions n=2,3."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Heo–Nazarov–Seeger 76; Roos–Seeger 10; Guth–Wang–Zhang 2020 139 (2026 items screened).
  - OpenAlex full text: "endpoint local smoothing" 5; "local smoothing" + "Heo, Nazarov" 9.
  - arXiv API: abs:"local smoothing" AND abs:endpoint 18.
  - zbMATH web: ab:"local smoothing" ab:endpoint 14.
  - Web search earlier in this run (exact strings not retained): found the repository manuscripts.

### N223 (ATT-nazarov-lebesgue-constants-ball-lower-bound): Lebesgue constants $\gtrsim\ln^nN$ for dilates of any bounded set containing a ball
- Verdict: NO CHANGE
- Citations: no new result.
  - Source and openness: E. Liflyand, "Lebesgue constants of multiple Fourier series", Online J. Anal. Comb. (2006), 1–112, DOI 10.61091/ojac-105, §4.2.
  - New 2026 work, not answering:
    - E. Nursultanov, S. Tikhonov, F. Weisz, "Pitt's inequalities and bounds for Dirichlet kernels", J. Fourier Anal. Appl. 32 (2026), DOI 10.1007/s00041-026-10263-1. L^p bounds (p > 1) for multiple Dirichlet kernels.
    - T. Tao, "Local Bernstein theory, and lower bounds for Lebesgue constants", arXiv:2603.21453 (v3 Apr 2026). One-dimensional interpolation.
- Match check: no work gives ‖D_{NW}‖_1 ≳ ln^n N for an arbitrary bounded W containing a ball.
- Link check:
  - https://doi.org/10.61091/ojac-105 → 302; Crossref 200: "Lebesgue constants of multiple Fourier series", E. R. Liflyand, OJAC (2006) 1–112.
  - https://doi.org/10.1007/s00041-026-10263-1 → 302; Crossref 200: "Pitt's Inequalities and Bounds for Dirichlet Kernels", Erlan Nursultanov, Sergey Tikhonov, Ferenc Weisz, JFAA 32 (2026).
  - https://arxiv.org/abs/2603.21453: 200, Tao, Terence.
- Anticipation: not found. The following are not in Liflyand's 46 citing works or in the 2026 papers above:
  - the lattice reformulation;
  - the bound for planar sets with a "fat" extreme point;
  - the uniform bounds for unions of convex pieces and for rectilinear sets.

  The sheet already credits the classical fixed-set results.
- Most recent confirmation of openness: Liflyand (2006), §4.2: "This problem is still open." No later statement found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of Liflyand 2006: 46.
  - OpenAlex full text: "Lebesgue constants" + "Nazarov" (from 2024) 14; "Lebesgue constant" + "multiple Fourier series" (from 2024) 11.
  - arXiv API: abs:"Lebesgue constants" 107. The 2025–26 hits were screened: interpolation, Vilenkin systems, Leja points; none on multiple Fourier partial sums.
  - zbMATH web: ti:"Lebesgue constants" py:2023-2026 17.

### N225 (ATT-nazarov-sodin-nodal-component-questions): Large components and component-count variance for random nodal sets (Sodin's lecture notes)
- Verdict: NO CHANGE
- Citations:
  - Known:
    - S. Muirhead, A. Rivera, H. Vanneuville (with L. Köhler-Schindler), "The phase transition for planar Gaussian percolation models without FKG", Ann. Probab. 51 (2023) 1785–1829, DOI 10.1214/23-AOP1633, arXiv:2010.11770. Corollary 1.10 answers Q6.
    - D. Beliaev, M. McAuley, S. Muirhead, "A central limit theorem for the number of excursion set components of Gaussian fields", Ann. Probab. 52 (2024) 882–922, DOI 10.1214/23-AOP1672, arXiv:2205.09085. Q2 for short-range fields.
    - Beliaev–McAuley–Muirhead, "A covariance formula for the number of excursion set components of Gaussian fields and applications", AIHP 61 (2025) 713–745, DOI 10.1214/23-AIHP1430, arXiv:2303.07823.
  - New 2026, related only:
    - Lakshmi Priya M.E., "Concentration for the nodal component count of Gaussian Laplace eigenfunctions", AIHP 62 (2026) 1926–1968, DOI 10.1214/25-aihp1574. Concentration, not variance asymptotics.
    - M. McAuley, "Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association", arXiv:2601.04002 (v2 Feb 25, 2026). Needs integrable covariance, which excludes the RPW.
    - M. McAuley, "Three central limit theorems for the unbounded excursion component of a Gaussian field", Ann. Appl. Probab. 36 (2026) 146–205, DOI 10.1214/25-aap2228.
    - D. Beliaev, A. Hegde, "Excursion Fluctuations and Spectral Universality in Gaussian Fields", arXiv:2606.15630. Excursion volumes, not component counts.
- Match check: none gives the variance asymptotics of the nodal component count for the random plane wave (long-range), and none proves boundedness of RPW nodal lines (Q5).
- Link check:
  - https://doi.org/10.1214/23-AOP1633 → 302; Crossref 200: title as above, Muirhead, Rivera, Vanneuville, Köhler-Schindler, Ann. Probab. 51 (2023) 1785–1829.
  - https://arxiv.org/abs/2010.11770: 200.
  - https://doi.org/10.1214/23-AOP1672 → 302; Crossref 200: title as above, Ann. Probab. 52 (2024) 882–922.
  - https://arxiv.org/abs/2205.09085: 200.
  - https://doi.org/10.1214/23-AIHP1430 → 302; Crossref 200: title as above, AIHP 61 (2025) 713–745.
  - https://arxiv.org/abs/2303.07823: 200.
  - https://doi.org/10.1214/25-aihp1574 → 302; Crossref 200: title as above, AIHP 62 (2026) 1926–1968.
  - https://arxiv.org/abs/2601.04002: 200, McAuley, Michael.
  - https://doi.org/10.1214/25-aap2228 → 302; Crossref 200: title as above, AAP 36 (2026) 146–205.
  - https://arxiv.org/abs/2208.04340: 200, "Uniqueness of unbounded component for level sets of smooth Gaussian fields", Severo.
  - https://arxiv.org/abs/2606.15630: 200, Beliaev, Hegde.
- Most recent confirmation of openness:
  - Q2: McAuley, arXiv:2601.04002 v2 (Feb 2026): "For fields with slower covariance decay (i.e., long-range dependence), precise asymptotics have not been established, but lower and upper bounds are known."
  - Q5: Muirhead–Rivera–Vanneuville (2023): "our result does not settle the boundedness of zero level lines". Severo, arXiv:2208.04340: "remains open for the important example of the monochromatic random wave". No later result.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works:
    - Muirhead–Rivera–Vanneuville 34;
    - Beliaev–McAuley–Muirhead 2024 18 and 2025 5;
    - Nazarov–Sodin "Fluctuations in the number of nodal domains" 14;
    - Sodin's "Lectures on random nodal portraits" 0 (the OpenAlex record has no linked citations).
  - OpenAlex full text: "random plane wave" (from 2025-06-01) 68; "number of nodal domains" + "variance" (from 2025-06-01) 23.
  - arXiv API: abs:"random plane wave" AND abs:nodal 5.
  - zbMATH web: ab:"random plane wave" 12.

### N227 (W001-Q1): The positivity set of a harmonic polynomial in R^3 is not polynomially small
- Verdict: CLAIMED (unrefereed AI-assisted claim). Unchanged; the status stays UNCLEAR.
- Citations: Zhehui Wang, "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions", arXiv:2609.11444 (v1 Sep 10, v2 Sep 22, 2026).
  - Theorem 1.6 claims a lower bound for the volume of the positivity set in terms of the doubling index, of order (log N)^{1−n} (exact statement in the sheet). For harmonic polynomials of degree n in R³ this would answer the question.
  - The preprint discloses AI assistance; the author states he verified the proofs.
  - As of Dec 21, 2026: no journal version, 0 citing works (OpenAlex), and no independent verification found. The later Foster–Greilhuber–Jiang–Wang paper, "Sharp upper bounds for critical sets of harmonic functions", arXiv:2612.11442 (Dec 7, 2026), shares an author and does not cite 2609.11444, so it is not independent confirmation.
- Match check: if correct, Theorem 1.6 answers the question as stated, with a logarithmic rather than polynomial bound. Under the policy (AI-assisted, unrefereed) it stays CLAIMED.
- Link check:
  - https://arxiv.org/abs/2609.11444: 200, title as above, Wang, Zhehui; v2 Sep 22, 2026; no journal reference.
  - https://arxiv.org/abs/2612.11442: 200, title as above, Foster, Greilhuber, Jiang, Wang.
  - https://doi.org/10.1353/ajm.2005.0030 → 302; Crossref 200: "Sign and area in nodal geometry of Laplace eigenfunctions", Fëdor Nazarov, Leonid Polterovich, Mikhail Sodin, Amer. J. Math. 127 (2005) 879–910.
  - https://arxiv.org/abs/math/0402412: 200.
- Most recent confirmation of openness: no refereed answer exists. The refereed best bound recorded in the sheet (polynomially small) is unchanged.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nazarov–Polterovich–Sodin 52 (2026 items screened); Wang 0.
  - OpenAlex full text: "positivity set" + "harmonic" 1372 (too broad); "doubling index" (from 2025-06-01) 1008 (too broad).
  - arXiv API: abs:"positivity set" AND abs:harmonic 2 (the 2026 hit is unrelated).
  - zbMATH web: ab:"positivity set" ab:harmonic 4 (none relevant).
  - Web search "mathoverflow volume of positivity set harmonic polynomial degree n R^3 lower bound {u>0} ball": 5 results, nothing beyond Wang and the source.

### N230 (W001-Q2): Dividing an equilateral triangle into n congruent (possibly disconnected) polygons
- Verdict: NO CHANGE, plus a sheet correction.
- Citations:
  - Correction. M. Beeson, "No Prime Tiling of an Isosceles Triangle", arXiv:2607.19572, is cited in the sheet as [Bee3] for "no isosceles triangle can be cut into a prime number N>3 of congruent triangles". It was withdrawn in v2 (Sep 24, 2026), with the comment "Lemma 9 is not correct as stated. The theorem has meantime been proved by Vico Bonfioli".
  - That statement is now claimed only in V. Bonfioli, "Congruent dissections of a triangle: prime counts, the counts up to 400 and a census update, and a family of isosceles targets", Zenodo 2026, DOI 10.5281/zenodo.23400433. The record is unrefereed and supported by proof-assistant checks, so it is a CLAIMED-type item under the policy.
  - Other 2026 work concerns triangles cut into congruent triangles only, not N230's polygons:
    - M. Beeson, G. Roşu, "Tiling a triangle into a prime number of congruent triangles", arXiv:2607.23453 (v4 Nov 10, 2026);
    - M. Beeson, M. Laczkovich, Zhang, "Solution of Erdős Problem 633", arXiv:2604.03609.
- Match check: no work treats possibly disconnected congruent polygons for n = 7.
- Link check:
  - https://arxiv.org/abs/2607.19572: 200, "No Prime Tiling of an Isosceles Triangle", Beeson, Michael; v2 Sep 24, 2026 (1 KB, withdrawal comment as quoted).
  - https://doi.org/10.5281/zenodo.23400433 → 302 → zenodo.org/records/24991071 HTTP 200. DataCite 200: title as above, Bonfioli, Vico, 2026.
  - https://arxiv.org/abs/2607.23453: 200, Beeson, Roşu.
  - https://arxiv.org/abs/2604.03609: 200, Beeson, Laczkovich, Zhang.
  - https://arxiv.org/abs/1811.09723: 200, "No triangle can be cut into seven congruent triangles", Beeson.
  - https://doi.org/10.4169/amer.math.monthly.124.6.547 → 302; Crossref 200: "Dissection of an Equilateral Triangle Into Five Congruent Open Sets", Mikhail A. Patrakeev, Amer. Math. Monthly 124 (2017).
  - https://mathoverflow.net/questions/424893: 200, "Triangles that can be cut into mutually congruent and non-convex polygons".
- Anticipation: not found. The project's SAT impossibility results for grid-aligned pieces (side 7: 7 cell-made, and 7, 14 and 42 tile-made; side 11: 11 cell-made) do not appear in the literature.
- Most recent confirmation of openness: MathOverflow question 424893 (answer edited Aug 3, 2025): "5 is possible, and 13, but 7 is elusive." The sheet's blog quote of May 15, 2025 says the same. No 2026 statement found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Beeson 2018 (seven triangles) 4; Patrakeev 0.
  - OpenAlex full text: "congruent pieces" + "equilateral triangle" 30; "congruent triangles" + "equilateral triangle" (from 2025-06-01) 74.
  - arXiv API: abs:"equilateral triangle" AND abs:congruent 18 (2026 hits screened; only 2607.19572 relevant).
  - zbMATH web: ab:"equilateral triangle" ab:congruent 48.
  - Web search earlier in this run (exact strings not retained): found the MathOverflow thread and the blog post.

### N233 (W001-Q5): Uniform Zygmund-type inequality for random sparse spectra, |A| = n^p, 1/2<p<1
- Verdict: NO CHANGE
- Citations: no new result. Related, different question: B. Kashin, S. Konyagin, V. Temlyakov, "Sampling discretization of the uniform norm", Constr. Approx. 57 (2023) 663–694, DOI 10.1007/s00365-023-09618-4, arXiv:2104.01229. Sampling discretization of the sup norm for trigonometric polynomials; not a comparison of L²(E) and L²(𝕋) norms for random spectra of size n^p.
- Match check: no result on this random-spectrum inequality for 1/2 < p < 1.
- Link check:
  - https://doi.org/10.1007/s00365-023-09618-4 → 302; Crossref 200: "Sampling Discretization of the Uniform Norm", Constr. Approx. 57 (2023) 663–694.
  - https://arxiv.org/abs/2104.01229: 200, Kashin, Konyagin, Temlyakov.
- Anticipation: not found. The project's results are not in the citing works of Nazarov's 1993 Turán-lemma paper (two OpenAlex records, 14 and 5) or of Nazarov 2000 (20), nor in the hits below. These results are:
  - the reduction to unions of at most n−1 arcs;
  - the necessary decay F(x) ≤ γ' x^{2ℓ₂−1}, via arithmetic progressions;
  - the result for dilates of unions of arcs.
- Most recent confirmation of openness: indirect only, as in the sheet. Nothing specific to the random model was found.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works as listed above.
  - OpenAlex full text: "random sparse" + "trigonometric polynomials" 17; "Zygmund inequality" (from 2024) 992 (too broad).
  - arXiv API: abs:random AND abs:sparse AND abs:"trigonometric polynomials" 6 (none relevant).
  - zbMATH web: ab:random ab:"sparse spectrum" 2 (irrelevant).
  - Web search "random sparse spectrum trigonometric polynomials uniform estimate subset measure Nazarov problem n^p frequencies": 5 results.
  - Web search "random subset of {1..n} with n^p elements trigonometric polynomials L2 norm on set E comparable whole circle uniform constant random spectrum Zygmund lacunary": 5 results.
  - Neither web search found anything on this question.

### N234 (W001-Q6): Turán's lemma with exponent B(|E|)n, B(0+)=0, when E has small measure
- Verdict: PARTIALLY SOLVED - new results. The case where E lies in one short interval is now covered; general measurable E is still open.
- Citations:
  - Ruizhe Zhang, "Optimal Extrapolation Bounds for Sparse Fourier Sums", arXiv:2607.10501 (v1 Jul 11, 2026; v2 Oct 13, 2026; cs.DS, math.CA). Accepted at the 38th ACM–SIAM Symposium on Discrete Algorithms (SODA 2027; proceedings to appear).
    - Theorem 1.1: for every g(t) = Σ_{j=1}^k v_j e^{iλ_j t} with λ_j ∈ ℝ, v_j ∈ ℂ, and every x ≥ 1, |g(x)| ≲ k e^{4k arcosh x} ‖g‖_{L²[−1,1]}. For 0 ≤ δ ≤ 1, |g(1+δ)| ≲ k e^{4k√δ} ‖g‖_{L²[−1,1]}.
    - Proposition 4.3: the exponent is optimal up to a constant (Chebyshev polynomials).
    - The paper compares this explicitly with Nazarov's Turán lemma for I = [−1, 1+δ], E = [−1, 1]: "As δ → 0, the factor is still e^{O(k)}".
    - Its AI-disclosure section states that AI tools proposed and revised parts of the proof, and that the author reconstructed and verified every argument.
  - Consequence for the problem (my one-step derivation, not stated in the paper):
    - Let E ⊂ I = [0,1] lie in an interval [a, a+η] with η ≤ 1/8. The longer of [0,a] and [a+η, 1], call it J, lies in I∖E and has length at least (1−η)/2.
    - Map J affinely onto [−1,1], reflecting if needed; this keeps n-term sums with real frequencies. E then lies in [1, 1+δ] with δ ≤ 4η/(1−η) ≤ 4.6η.
    - Theorem 1.1(3) and ‖g‖_{L²} ≤ √2 sup|g| give sup_I |P| ≤ C n e^{9n√η} sup_{I∖E} |P|.
    - So for E an interval the inequality holds with B(x) = 9√x and ε_n = log(Cn). This matches the order of the sheet's lower bound B(x) ≥ 2√x(1+o(1)), whose Chebyshev example uses an end interval.
  - Related 2026 work, not giving B(0+) = 0 for general E: O. Friedland, arXiv:2606.24823 (already in the sheet); J. Yu, S. Huang, "Fractal Turán–Nazarov inequality and observability for Schrödinger equations", SIAM J. Control Optim. 64 (2026) 4623–4646, DOI 10.1137/25m181605x, arXiv:2607.17505.
- Match check:
  - The problem asks for all measurable E of small measure. Zhang's theorem covers E of small diameter, in particular intervals: arbitrary n, arbitrary real frequencies, complex coefficients, B(x) = O(√x).
  - Sets spread over I, such as unions of many short intervals with short gaps, are not covered, because then I∖E has no long interval close to every point of E. So this is a partial result, not a solution.
  - The result appears in an AI-assisted paper, but the paper is accepted at a refereed venue, so the CLAIMED rule (AI-assisted and unrefereed) does not apply. If the coordinator treats a conference acceptance not yet in print as unrefereed, this becomes a CLAIMED-type partial result.
- Link check:
  - https://arxiv.org/abs/2607.10501: 200, title as above, Zhang, Ruizhe; v2 Oct 13, 2026; no journal reference.
  - https://arxiv.org/pdf/2607.10501v2: 200, PDF. I read Theorem 1.1, Proposition 4.3, the Turán-lemma discussion, the acknowledgments (which thank "the anonymous SODA reviewers") and the AI-disclosure section.
  - https://www.siam.org/conferences-events/siam-conferences/soda27/program/accepted-papers/: HTTP 403 to a scripted request (bot-protection page). The copy retrieved through the web-search tool lists "Optimal Extrapolation Bounds for Sparse Fourier Sums — Ruizhe Zhang".
  - https://ruizhezhang.com/: 200: "To appear in the 38th ACM-SIAM Symposium on Discrete Algorithms (SODA'2027)".
  - https://arxiv.org/abs/2606.24823: 200, "A Disk-Growth Remez Principle and a Modular Proof of the Measurable Turán-Nazarov Inequality", Friedland, Omer.
  - https://doi.org/10.1137/25m181605x → 302; Crossref 200: "Fractal Turán-Nazarov Inequality and Observability for Schrödinger Equations", Jiaqi Yu, Shanlin Huang, SICON 64 (2026) 4623–4646.
  - https://arxiv.org/abs/2607.17505: 200.
- Anticipation: not found.
  - All of the project's results concern arbitrary measurable E with structured frequencies: bounded spread with B(x) = 7.2 max{√x, (Kx)^{1/3}}, the sharp small-spread rate log((1+√x)/(1−√x)), clusters, the L² form, and progressions of clusters.
  - Zhang's theorem concerns arbitrary frequencies with E inside a short interval. The two are complementary and neither contains the other.
  - The sheet's "Previous results" and "Best known results" should add the interval case.
- Most recent confirmation of openness (general E): no explicit statement. Zhang (2026) treats only extrapolation across one interval; Friedland (2026) does not give B(0+) = 0 (sheet).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Nazarov's 1993 Turán-lemma paper 14 + 5; Nazarov 2000 20.
  - OpenAlex full text: "Turan lemma" 97; "Turán lemma" 97; "Nazarov-Turan" 19.
  - arXiv API: abs:Turan AND abs:lemma 9 (none on this question).
  - zbMATH web: ab:Turan ab:lemma py:2023-2026 40 (mostly graph theory).
  - Four web searches, 5 results each. One of the first three returned arXiv:2607.10501; the fourth confirmed the acceptance.
    - "Turán lemma exponential sums measure of set small exponent B(|E|) n tends to zero Nazarov improvement"
    - "exponential sums arbitrary real frequencies sup over complement of small set e^{-A n sqrt(epsilon)} Turan Nazarov complete version complex coefficients"
    - "Remez-type inequality exponential sums purely imaginary exponents bounded spectrum small exceptional set sqrt(measure) Erdelyi entire functions of exponential type"
    - "\"Optimal Extrapolation Bounds for Sparse Fourier Sums\" Zhang SODA 2027 accepted papers"

### N235 (W001-Q7): Uniform L^∞ bound for the forced constant-coefficient dyadic chain
- Verdict: NO CHANGE
- Citations: no new result. 2026 dyadic and shell-model papers seen; all treat coefficients growing like λ^j with λ > 1, or viscous or finite-energy settings, and not the constant-coefficient chain with unit forcing and infinite-energy data:
  - M. Dai, X. Yang, "Global H^1 regularity for the inviscid Obukhov model", arXiv:2612.22930 (Dec 14, 2026);
  - A. Cheskidov, M. Dai, S. Palasek, "Cascade mechanisms for Navier-Stokes blow-up", arXiv:2609.26790;
  - S. Palasek, "Finite-time blow-up in an elementary model of the 3D Navier-Stokes equations", arXiv:2605.13827;
  - Ziqian Zhang, "Sharp Regularity Thresholds for Viscous Katz–Pavlović Dyadic Models", arXiv:2609.21312;
  - T. Kim, "Finite-time blowup in the inviscid GOY and Sabra models", arXiv:2611.32870.
- Match check: no uniform sup bound for u_j' = u_{j−1}² − u_j u_{j+1}, u_0' = f − u_0 u_1, with 0 ≤ f ≤ 1 and 0 ≤ u_j(0) ≤ 1.
- Link check:
  - arXiv 2612.22930, 2609.26790, 2605.13827, 2609.21312 and 2611.32870: all 200, titles and authors as listed.
  - https://doi.org/10.1090/S0002-9947-04-03532-9 → 302; Crossref 200: "Finite time blow-up for a dyadic model of the Euler equations", Nets Katz, Nataša Pavlović, Trans. Amer. Math. Soc. 357, 695–708.
  - arXiv:math/0610814 and math/0610815 (Cheskidov–Friedlander–Pavlović): 200.
- Anticipation: not found. The project's existence and uniqueness result, sup_j u_j(t) ≤ min{1+t, 3/4 + √(9/16 + 1.122t)}, and u_k(t) ≤ 1 + 1.2√(k+5) are not in:
  - the 124 citing works of Katz–Pavlović or the 41 of Cheskidov–Friedlander–Pavlović;
  - the 2026 papers above.
- Most recent confirmation of openness: the problem page itself (2006–2010); no later mention.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: Katz–Pavlović 124; Cheskidov–Friedlander–Pavlović 41.
  - OpenAlex full text: "Katz-Pavlovic" 39; "dyadic model" + "Euler" (from 2025) 87.
  - arXiv API: abs:"dyadic model" 65 (2025–26 hits screened).
  - zbMATH web: ab:"dyadic model" py:2023-2026 17.
  - Web search "infinite chain du_j/dt = u_{j-1}^2 - u_j u_{j+1} forcing bounded solutions energy preserving dyadic model constant coefficient": 5 results, nothing on the constant-coefficient case.

### Notes outside the 20 verdicts
- N065 (E N_z = 8/3, outside this batch): the removed repository manuscript under N066 claims in its title that E N_z < 8/3, the same answer as the project's verified result. It was mass-posted and removed as spam on Dec 18, 2026, so it is not literature under the policy. Whoever checks N065 should know it existed.
- Tool limits: from Dec 21 the zbMATH web interface returned a bot-protection page, and its API returned HTTP 502 earlier, so four zbMATH counts are missing. The arXiv API was throttled (HTTP 429) for two queries, which succeeded on retry. Some web-search strings from earlier in the run were not retained; those lines say so.