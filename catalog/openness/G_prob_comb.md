# Openness check G — probability, combinatorics and analysis on the cube

- Checked on 2026-12-06 by openness-check subagent G. All searches below are dated 2026-12-06. Hit counts are the totals reported by each API: OpenAlex `cites:` counts and search `count`, arXiv `totalResults`, zbMATH totals. For WebSearch, the count is the number of results returned (5 per query).
- Tools: OpenAlex API (citing works, title search, full-text search); arXiv API (two queries failed with HTTP 429/503 rate limiting; after that, arXiv abstract pages and PDFs were fetched directly and searched after `pdftotext -layout`); zbMATH Open API; MathOverflow search; WebSearch/WebFetch; T. Tao's crowdsourced table of optimization constants; a public repository of AI-generated 2026 manuscripts with Lean formalizations (index of 736 manuscripts in 376 families, keyword-scanned; relevant families concern trace reconstruction, dimension of self-similar measures and mass-action systems); an online index of 475 AI-assisted papers (titles scanned; one relevant verification report, for P061-Q2); own simulations for P142-Q1.
- Statuses follow the coordinator's policy for unrefereed claims (see the instructions):
  - refereed work, or an undisputed preprint by established human researchers, counts as SOLVED (marked "preprint");
  - claims made only in AI-generated or AI-assisted unrefereed preprints, or supported only by machine-checked formalizations, are UNCLEAR ("claimed solved by …") and are not attacked.
- Status counts (35 IDs):
  - SOLVED: 5 (P016-Q1, P058-Q5, P061-Q3, P061-Q6, P120-Q3). P120-Q3 rests on an unrefereed, computer-assisted Feb 2026 preprint by established researchers.
  - PARTIALLY SOLVED: 11 (P047-Q1, P058-Q1, P058-Q2, P058-Q3, P061-Q1, P061-Q4, P112-Q1, P120-Q2, P131-Q1, P131-Q3, P142-Q2).
  - STILL OPEN: 9 (P054-Q1, P058-Q4, P117-Q1, P117-Q2, P120-Q4, P121-Q1, P121-Q2, P131-Q2, P142-Q1).
  - UNCLEAR: 10 (P047-Q2, P061-Q2, P061-Q5, P066-Q1, P066-Q2, P066-Q3, P066-Q4, P120-Q1, P125-Q1, P125-Q2). All are claimed solved, wholly or in part, in unrefereed 2026 work. P047-Q2, P061-Q5, P066-Q2 and P066-Q3 moved from PARTIALLY SOLVED, and P125-Q2 from STILL OPEN, in the re-check of 2026-12-20.
  - 2026-12-21: P120-Q1 and P125-Q1 are now SOLVED (preprint); see the last lines of their blocks. The counts above are those of 2026-12-20.
  - 2026-12-21: P066-Q1, P066-Q2, P066-Q3 and P066-Q4 are now SOLVED (preprint); see the last lines of their blocks.
  - 2026-12-21: P125-Q2 is now PARTIALLY SOLVED (preprints; false for 1 < p < 2, open for p > 2); see the line of 2026-12-21 in its block.
  - 2026-12-21: P061-Q5 is now PARTIALLY SOLVED (refereed variational formula for every d ≥ 3; the value is open for small d); P112-Q1 stays PARTIALLY SOLVED, but the polynomial question is answered (no; preprint); see the last lines of their blocks.
  - 2026-12-22: P061-Q5 is now SOLVED (preprint), in the form of the Mézard–Parisi (full replica-symmetry-breaking) formula for every d ≥ 3, after two complete independent readings of the proof; no closed form and no certified numerical value for small d; see the last line of its block.
  - 2026-12-22: P142-Q2 is now SOLVED (preprint), after two complete independent readings of the proof; see the last line of its block.
  - 2026-12-22: P047-Q2 is now PARTIALLY SOLVED (preprint), after two complete independent readings of the preprint; the question is answered by this project; see the last line of its block.
  - 2026-12-22: P061-Q1 is now SOLVED, asymptotically (refereed papers; decided after the votes of three independent readers); the exact value is open for d = 5, 8, 9 and all d ≥ 11; see the last line of its block.
- Borderline case P066-Q4 (global attractor conjecture): the claimed proof is a human preprint by an established researcher (G. Craciun, v3 of Sep 2026) and nobody disputes it. I kept it UNCLEAR because the most recent expert statement (Feliu, Oct 2026) says it still awaits validation. The persistence claim of P066-Q1, which would also imply it, is AI-generated. Reclassify as SOLVED (preprint) if the policy is meant literally; it is not a target either way. (Superseded on 2026-12-21: SOLVED (preprint), see the last line of its block.)
- Note on P142-Q1: it is open in the literature, but an elementary star-graph argument (sketched in its block, with simulations) appears to answer the literal question negatively.

---

### P016-Q1: Busemann–Petty problem in ℝ^4
- Statement: If K, L ⊂ ℝ^4 are origin-symmetric convex bodies with vol_3(K ∩ ξ^⊥) ≤ vol_3(L ∩ ξ^⊥) for every unit vector ξ, must vol_4(K) ≤ vol_4(L)?
- Status: SOLVED (affirmative).
- Evidence:
  - G. Zhang, "A positive solution to the Busemann–Petty problem in R^4", Ann. of Math. (2) 149 (1999), 535–543, DOI 10.2307/120974, arXiv:math/9903205 (Zbl 0937.52004). The answer in ℝ^4 is yes.
  - R. J. Gardner, A. Koldobsky, Th. Schlumprecht, "An analytic solution to the Busemann–Petty problem on sections of convex bodies", Ann. of Math. (2) 149 (1999), 691–703, DOI 10.2307/120978, arXiv:math/9903200 (Zbl 0937.52003). A unified Fourier-analytic solution: affirmative for n ≤ 4, negative for n ≥ 5.
- Most recent confirmation of openness: not applicable.
- Best known results now: the problem is settled in every dimension (yes for n ≤ 4, no for n ≥ 5).
- Searches done (2026-12-06):
  - zbMATH `ti:"Busemann-Petty problem" py:1999`: 6.
  - arXiv `ti:"Busemann-Petty" AND (au:Zhang OR au:Koldobsky)`: 9.
  - OpenAlex title search "positive solution to the Busemann-Petty problem in R4": 10 (W2172026658, 245 citations).
  - OpenAlex DOI 10.2307/120978: W2006252618 (261 citations).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=drop from the open-problem list.

### P047-Q1: Bernoulli-factory rate (Δ_n)^α for integer α (Zygmund case)
- Statement: For α = r + 1 ∈ ℕ and f : [0,1] → [δ, 1−δ] with f^{(r)} in the Zygmund class, are there consistent Bernstein-positive approximations g_n ≤ f ≤ h_n (the conditions of Holtz–Nazarov–Peres) with h_n − g_n ≤ C Δ_n(x)^{α}, Δ_n(x) = max{√(x(1−x)/n), 1/n}, i.e. a factory with P_p(N > n) ≤ C Δ_n(p)^α?
- Status: PARTIALLY SOLVED. The uniform-in-p version is now characterized for all exponents, including integers. The boundary-adapted envelope Δ_n^α in the integer case is still open.
- Evidence:
  - J. Taylor, "Dice enterprises and polynomial approximation: uniform query tails", arXiv:2610.38964 (28 Oct 2026, unrefereed; AI assistance disclosed, so not counted as established literature under the policy; noted in the re-check of 2026-12-20).
    - For continuous f with values in (0,1) and every q > 0: some factory has sup_p P_p(N > n) = O(n^{−q}) iff E_k(f) = O(k^{−2q}), where E_k is the error of best uniform polynomial approximation. An oblivious factory attains the bound, and the result extends to dice on simplices.
    - Since f^{(r)} Zygmund implies E_k(f) = O(k^{−(r+1)}), this gives the integer case with the uniform envelope O(n^{−α/2}). That equals Δ_n^α only away from the endpoints; HNP's envelope requires O(n^{−α}) at p ∈ {0, 1}.
    - Taylor says so himself: HNP's envelope "requires faster decay near the endpoints than a uniform power-tail bound". He also counts only input tosses, not fair-coin flips.
  - Necessity in the integer case is HNP's own Theorem 13.
- Most recent confirmation of openness: J. Koskela, T. Karvonen, K. Łatuszyński, D. Spanò, "A debiased Bernoulli factory and unbiased estimation of a probability", arXiv:2510.01941v2 (1 Sep 2026): "As discussed in [HNP11, Section 7], the natural extension of Theorem 1 to integer ρ should involve generalised Lipschitz spaces …, rather than the more familiar spaces C^ρ[0,1]."
- Best known results now:
  - Non-integer α: full characterization (HNP Theorem 8).
  - Integer α: necessity (HNP Theorem 13), plus the uniform-tail version O(n^{−α/2}) (Taylor 2026).
  - Missing: the pointwise envelope C Δ_n(p)^{r+1} under the Zygmund hypothesis.
- Searches done (2026-12-06):
  - OpenAlex `cites:W2076086394` (HNP, DOI 10.1007/s00365-010-9108-5): 12 citing works; relevant ones are Taylor 2610.38964, Koskela et al. 2510.01941, Morina et al. (Ann. Appl. Probab. 2022) and a 2026 thesis of Morina.
  - arXiv `all:"Bernoulli factory" OR all:"Bernoulli factories"`: 40; `all:"new coins from old"`: 3; `all:"dice enterprise"`: 2; `all:Bernoulli AND factory AND Zygmund`: 0.
  - OpenAlex full text `"Bernoulli factory" Zygmund`: 6 (only HNP relevant); `"Bernoulli factory" "integer" "Holtz"`: 10 (the citing list).
  - zbMATH `ti:"Bernoulli factory"|"Bernoulli factories"|"dice enterprise"`: 18 (nothing on the integer case or on moments).
  - MathOverflow search "Bernoulli factory": 5 questions, none on the integer case.
  - WebSearch "Bernoulli factory simulation rate integer smoothness Zygmund class Holtz Nazarov Peres conjecture": 5.
  - WebFetch of P. Occil's notes "Open Questions on the Bernoulli Factory Problem": no record of the integer case.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=HNP's Lorentz-operator/Taylor step fails at integer smoothness, and the replacement must keep both Bernstein positivity and the endpoint accuracy Δ_n^{r+1};
  suggested angle=combine Taylor's Bernstein-inversion/mixing construction with Ditzian–Totik φ-modulus estimates (ω_φ^{r+2}(f,t) ≲ t^{r+1}) and endpoint-weighted error control.
- 2026-12-22 (03:10 PT): credit on sheet N185 and in `paper/bernoulli-factory` (version 1.1). Z. He, "Integer-Zygmund Bernoulli factories with the full endpoint rate", version 1.0, 10 December 2026, 8 pp., DOI 10.5281/zenodo.25034628 (record removed; text WRS-P005917), unrefereed, Theorem 1: Conjecture 34 for every integer order. Later than the proof of this project (6 December 2026); not checked.

### P047-Q2: Bernoulli factories with a finite α-th moment of the number of tosses
- Statement: For α > 0, characterize the f : [0,1] → (0,1) that admit a factory with E_p(N^α) < ∞, pointwise or uniformly in p ∈ [0,1]. The conjectured answer is a Besov-type smoothness condition adapted to Δ_n.
- Status: UNCLEAR (re-check of 2026-12-20; was PARTIALLY SOLVED: uniform version up to an endpoint, via Taylor 2026).
- Claimed solution: C. D. Long, "Stopping-time moments of Bernoulli factories", Hexagon preprint 2612.01357v1 (12 Dec 2026), https://hexagonmath.org/abs/2612.01357v1, written in response to this project's manuscript of 8 Dec 2026. Abstract: "We characterize the stopping-time moment budgets attainable by adaptive Bernoulli factories with free auxiliary randomness through inequalities on finitely many target values." It also claims the pointwise failure for the cusp at every non-integer α (Thm 2.1), the necessity half of the project's local conjecture for α < 1 (Prop. 2.4), its failure for α ≥ 1 (Thm 2.2), and the failure of the sufficiency half for every α > 0 (Thm 2.5, Prop. 2.7). The record declares primarily AI-generated text with independent review of the proofs pending; unrefereed. Found by the hostile audit of 2026-12-20 (targets/factory-moments/audit_hostile_B.md §11). Related: the automated Lean archive trureturing (Oct 2026) states the pointwise cusp obstruction for 2α ∉ ℕ; a nonadaptive variant is settled in an AI-generated manuscript of 25 Nov 2026 (targets/factory-moments/ISSUE1_VERDICT.md).
- Evidence:
  - Taylor, arXiv:2610.38964 (Oct 2026, unrefereed), Theorem 1.1 together with Markov's inequality gives two bounds on the class with sup_p E_p N^α < ∞:
    - it contains every f with E_k(f) = O(k^{−2q}) for some q > α;
    - it is contained in {E_k(f) = O(k^{−2α})}, because sup_p E_p N^α < ∞ implies sup_p P_p(N > n) ≤ C n^{−α}.
    - Taylor's N counts input tosses only; HNP count rounds that each contain one input toss and one fair-coin toss.
  - S. Nacu, Y. Peres, "Fast simulation of new coins from old", Ann. Appl. Probab. 15 (2005), arXiv:math/0309222 (before HNP): Proposition 22 relates uniformly bounded k-th moments with uniform tails to C^k smoothness, and their Question 3 asks whether this is an equivalence.
- Most recent confirmation of openness: no paper restates the moment question after HNP. Taylor (Oct 2026) characterizes only power-law uniform tails.
- Best known results now:
  - Uniform version: the two bounds above.
  - Pointwise version: only HNP Theorem 8 (f ∈ C^β with β > 2α non-integer implies E_p N^α < ∞ for all p).
- Searches done (2026-12-06): same as P047-Q1.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=sup_p and Σ_n do not commute, so moment bounds do not translate directly into approximation rates;
  suggested angle=conjecture that sup_p E_p N^α < ∞ is achievable iff Σ_k k^{2α−1} E_k(f) < ∞ (a Ditzian–Totik Besov B^{2α}_{∞,1} condition). Prove "if" by running Taylor's construction with summable error budgets, then attack "only if".
- 2026-12-22 (09:43 PT): status PARTIALLY SOLVED (preprint; was UNCLEAR). Two complete independent readings of C. D. Long, Hexagon 2612.01357v1, found no gap (`catalog/recheck/deep_check_N186_A.md`, `deep_check_N186_B.md`): his Theorem 1.1 is a dual characterization by inequalities between values of f, not a condition on the smoothness of f, and he says so; the local condition is necessary in the interior, not at the end points for α ≥ 1, and it is not sufficient (Theorems 2.1, 2.2, 2.5, Propositions 2.4, 2.7). **Solved by this project** (sheet N186, `targets/bernoulli-factory-moments-2/AUDIT.md`, paper `factory-moments-characterization`): for every α > 0, a necessary and sufficient condition on f for sup_p E_pN^α < ∞ and one for E_pN^α < ∞ at every p, by the errors of local polynomial approximation with the step Δ_n and the behaviour at 0 and 1, with a free ranking of the scales. The conjectured form (the Besov condition of the line "Attack assessment") is sufficient and not necessary. Open: a criterion without a free choice.

### P054-Q1: Uniformly bounded orthonormal basis of span{e^{iξ_j x}} after a bounded change of density
- Statement: Is there an absolute C such that, for all N and real ξ_1 < … < ξ_N, the space H = span{e^{iξ_j x}} on I = [0,1] has a weight w with C^{−1}1_I ≤ w ≤ C 1_{3I} and an L²(w)-orthonormal basis u_1, …, u_N of H with ‖u_j‖_{L^∞(I)} ≤ C for all j?
- Status: STILL OPEN in the literature; solved by this project in the strongest form, see the last line of this block.
- Evidence:
  - None of the 34 OpenAlex-listed citing works constructs such a basis or mentions the question. Titles were scanned, and the arXiv texts of Bernicot 1211.5218, Guo–Zorin-Kranich 2010.00812, Zorin-Kranich 1902.10577, Di Plinio–Ou 1510.06433 and Di Plinio 2611.02768 were grepped for "orthonormal basis", "uniformly bounded" and "Borwein".
  - The October 2026 solutions of Rudin's problem are in a different setting: homogeneous polynomials on complex spheres. They are F. Gonçalves, J. P. Ferreira, M. Radziwiłł, arXiv:2610.14160, and P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946.
- Most recent confirmation of openness: no later paper restates it. The published paper (Math. Res. Lett. 17 (2010)) says the needed estimate would follow from an "(almost) orthonormal basis … or an appropriate perturbation of the Hilbert space". It then proves only the special cases listed below and uses the Borwein–Erdélyi inequality instead.
- Best known results now:
  - Special cases (proofs not included in the paper): separated frequencies ξ_j − ξ_{j−1} > |I|^{−1}, and localized frequencies ξ_N − ξ_1 ≤ C_ε N^{1−ε}|I|^{−1}.
  - In general, only the Nikolskii-type bound ‖v‖_{L^∞(I)} ≤ N^{1/2}|I|^{−1/2}‖v‖_{L²(3I)} (Borwein–Erdélyi).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.4310/MRL.2010.v17.n3.a11: W2963928614 (37 citations); `cites:W2963928614`: 34 citing works.
  - arXiv `all:"uniformly bounded orthonormal"`: 13; `all:"bounded orthonormal basis" AND subspace`: 0; `all:"orthonormal basis" AND "exponential sums" AND bounded`: 2.
  - zbMATH `ti:"uniformly bounded orthonormal"`: 19; `ti:"bounded orthonormal"` with author Kashin: 1.
  - OpenAlex full text `"orthonormal basis" "exponential sums" "uniformly bounded"`: 174 (noise); `"Nazarov, Oberlin" "orthonormal basis"`: 1; OpenAlex search "uniformly bounded orthonormal basis exponential sums interval Nikolskii": 86 (none relevant).
  - WebSearch (bounded orthonormal basis, span of exponentials, change of density): 5, nothing new.
- Attack assessment: precision=semi (the class of admissible inner products is not fixed by the paper); tractability in a 2-day intense effort=low-medium; key difficulty=an absolute constant for arbitrary frequency configurations, where clusters behave like polynomials and gaps like separated exponentials;
  suggested angle=split the frequencies into separated clusters, apply the two known cases cluster by cluster and glue with a bounded change of density; or adapt the 2026 discrepancy-type constructions for Rudin's problem.
- 2026-12-22: literature status unchanged (STILL OPEN; searches repeated on 2026-12-21 and 2026-12-22: 41 citing entries, arXiv, web; nothing on this question). **Solved by this project in the strongest form** (sheet N187, with the complete proof; hostile audit and blind reconstruction VALID, `targets/flat-orthonormal-bases/AUDIT.md`): for every finite set of real frequencies the space H with the inner product of L²(3I) itself has an orthonormal basis bounded by C|I|^{−1/2} on I, with one absolute constant C. So the statement at the top of this block is true with w = 1_{3I}. More generally, for every finite multiset of complex frequencies and every interval J the bound C·dist(x, ∂J)^{−1/2} holds for an orthonormal basis in L²(J). The proof uses the Carleson–Hunt theorem.

### P058-Q1: Dimension of convolutions of arbitrary self-similar measures (correlation dimension)
- Statement: For self-similar measures μ, μ′ on ℝ (unequal contraction ratios and overlaps allowed, arbitrary weights) whose ratios are not commensurable (log|λ_i|/log|λ′_j| ∉ ℚ for some i, j), is D(μ ∗ (μ′∘S_λ^{−1})) = min(D(μ) + D(μ′), 1) for every λ ≠ 0, with D the correlation dimension, and likewise for Hausdorff dimension?
- Status: PARTIALLY SOLVED. The Hausdorff-dimension version is solved in full generality. The correlation (L^q) version is known only for homogeneous measures.
- Evidence:
  - Hausdorff dimension:
    - M. Hochman, P. Shmerkin, "Local entropy averages and projections of fractal measures", Ann. of Math. 175 (2012), arXiv:0910.1956, Theorem 1.4. Covers Gibbs measures on regular IFSs (C^{1+ε}, strong separation) under a minimality (irrationality) assumption, for every projection with nonzero coefficients.
    - B. Bárány, A. Käenmäki, A. Pyörälä, M. Wu, "Scaling limits of self-conformal measures", arXiv:2308.11399, Theorem 1.5. For independent conformal IFSs on ℝ (e.g. log λ(f_i)/log λ(g_j) ∉ ℚ) and quasi-Bernoulli measures, dim(μ ∗ ν) = min{1, dim μ + dim ν}, with no separation condition.
    - An unrefereed AI-generated preprint (24 Sep 2026, with a Lean formalization) claims dim_H μ = min{1, h_RW/χ} for every self-similar measure on ℝ. This concerns single measures, not convolutions, so it is only tangential here.
  - L^q dimensions:
    - P. Shmerkin, "On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions", Ann. of Math. 189 (2019), arXiv:1609.07802, Theorem 7.2. D(η_1 ∗ η_2, q) = min(D(η_1,q) + D(η_2,q), 1) for all q ∈ (1,∞), for homogeneous self-similar η_j with log λ_2/log λ_1 ∉ ℚ, under an exponential-separation hypothesis.
    - D. Galicer, S. Saglietti, P. Shmerkin, A. Yavicoli, "L^q dimensions and projections of random measures", Nonlinearity 29 (2016), arXiv:1504.04893. Extends NPS to some random/1-variable convolutions.
- Most recent confirmation of openness: Galicer–Saglietti–Shmerkin–Yavicoli (2016): "Recently many related results have been obtained for Hausdorff dimension, but much less is known for L^q dimensions." No later paper gives the non-homogeneous correlation-dimension statement. Among the 31 citing works scanned, Algom–Rodriguez Hertz–Wang (arXiv:2609.36035, Sep 2026) still quote NPS as the L² result for μ_a ∗ μ_b.
- Best known results now:
  - Hausdorff version: done for all λ ≠ 0, overlaps allowed (BKPW).
  - L^q version: homogeneous measures with exponential separation (Shmerkin 2019), and the Cantor case μ_a ∗ μ_b (NPS).
  - Open: correlation/L^q dimension for non-homogeneous measures.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1007/s11856-011-0164-8: W2140035157 (34 citations); 31 citing works scanned.
  - arXiv `(abs:"L^q dimension"|"Lq dimension"|"correlation dimension"|"L^q spectrum") AND convolution AND self-similar`: 7 (no non-homogeneous result).
  - arXiv abstract pages of 2308.11399 and 1504.04893; text of 2308.11399 grepped.
  - Keyword scan of the AI-preprint repository index (one family on the entropy-rate dimension formula).
- Attack assessment: precision=semi (the paper leaves the non-resonance hypothesis implicit); tractability in a 2-day intense effort=low; key difficulty=Shmerkin's L^q inverse theorem iterates convolutions of a single-ratio (homogeneous) structure;
  suggested angle=run Shmerkin's L^q-flattening along a common scale sequence for non-homogeneous IFSs (random-walk scenery), starting with q = 2.
- 2026-12-21: **answered by this project for the correlation dimension: NO** (sheet N188, `targets/correlation-dimension-nonhomogeneous/AUDIT.md`; hostile audit and blind reconstruction VALID). The identity can fail under the condition of the statement (log|λ_i|/log|λ′_j| ∉ ℚ for some i, j), and also if log|λ_i|/log|λ′_j| ∉ ℚ for all i, j; in both cases already for λ = 1 and normalized Hausdorff measures on strongly separated self-similar sets. For every q > 1 the L^q identity fails for suitable weights. All examples contain an exact relation ∏λ_i^{n_i} = ∏(λ′_j)^{m_j}; for systems without such a relation the question stays open. The literature status stays PARTIALLY SOLVED. Missing above: P. Shmerkin, S. Usuki, "Markov-driven self-similar measures and non-homogeneous slicing", arXiv:2611.00962v1 (31 Oct 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: the L^q identity for all q > 1, all λ ≠ 0 and arbitrary weights, for non-homogeneous systems with the open set condition and a Diophantine condition that excludes all exact relations. So the lines "Status" and "Best known results now" above are superseded for the L^q version. No source states that the identity fails (full texts of 399 arXiv works that cite the source or related papers).
- 2026-12-22 (03:10 PT): credit on sheet N188; status unchanged. X. Jin, T. Sahlsten, arXiv:2611.12607 (9 November 2026, unrefereed), Corollary 1.8: μ∗μ′ is absolutely continuous if the logarithms of the ratios satisfy a joint Diophantine condition with exponent τ and D(μ)+D(μ′) > 1+2τ. The condition does not exclude exact relations and gives nothing on the correlation dimension; the sheet has an example with absolute continuity (if the corollary is correct) and upper correlation dimension < 0.99.

### P058-Q2: Is μ_a ∗ μ_b absolutely continuous when d_a + d_b > 1 and log b/log a ∉ ℚ?
- Statement: For 0 < a, b < 1/2 with log 2/log(1/a) + log 2/log(1/b) > 1 and log b/log a ∉ ℚ, is the convolution μ_a ∗ μ_b (λ = 1) of the Cantor–Lebesgue measures absolutely continuous?
- Status: PARTIALLY SOLVED (re-check of 2026-12-20; was STILL OPEN).
- Re-check of 2026-12-20: P. Shmerkin, "On the exceptional set for absolute continuity of Bernoulli convolutions", Geom. Funct. Anal. 24 (2014), 946–958, DOI 10.1007/s00039-014-0285-4, arXiv:1303.3992, Theorem 1.3: there is E ⊂ (0,1) with dim_H E = 0 such that for homogeneous self-similar systems with SSC, ratios λ1 ∉ E and λ2 with log λ2/log λ1 ∉ Q and similarity dimensions summing to more than 1, μ1 ∗ (S_r μ2) is absolutely continuous (L² fractional derivatives) for every r ≠ 0; "in particular, A(F1) + rA(F2) has positive Lebesgue measure". E is not explicit and contains all Pisot and Salem reciprocals. For C_a, C_b this answers the question whenever a ∉ E or b ∉ E; open for pairs in E × E (all Pisot pairs, e.g. a = 1/4, b = 1/3) and for every explicit pair. Missed on 2026-12-06; found by re-check batch H1 (`catalog/recheck/H1.md`); theorem checked by the coordinator in the arXiv PDF.
- Evidence:
  - NPS itself: for a = 1/4, b = 1/3 (which satisfy the hypotheses), μ_{1/4} ∗ (S_t)_#μ_{1/3} is singular for a dense G_δ set of t. So no version for all λ holds, and the question at λ = 1 remains.
  - A. Algom, F. Rodriguez Hertz, Z. Wang, "Absolutely continuous convolutions and projections of fractal measures", arXiv:2609.36035 (28 Sep 2026). Absolute continuity holds when the dimensions sum to more than 1, provided one measure is self-conformal and not C²-conjugate to linear. This excludes linear Cantor measures.
  - Shmerkin–Solomyak (Trans. Amer. Math. Soc. 2016): absolute continuity only outside an exceptional set of parameters.
- Most recent confirmation of openness: Algom–Rodriguez Hertz–Wang (Sep 2026), on the NPS example: "This shows that arithmetic non-resonance alone cannot force absolute continuity, and highlights the essential role of the nonlinearity hypothesis in Theorem 1.1." No paper proves absolute continuity for a fixed linear pair at λ = 1.
- Best known results now: correlation dimension min(1, d_a + d_b) for every λ ≠ 0 (NPS); absolute continuity outside an exceptional parameter set (Shmerkin–Solomyak), and for every λ ≠ 0 when one factor is nonlinear (Algom–Rodriguez Hertz–Wang 2026).
- Searches done (2026-12-06):
  - OpenAlex citing works of NPS: 31 scanned.
  - arXiv `"absolutely continuous" AND convolution AND Cantor AND measures`: 1; `Cantor AND sum AND "positive Lebesgue measure"`: 3.
  - WebSearch "sum of two central Cantor sets C_a + C_b positive Lebesgue measure … open question Peres Shmerkin": 5.
  - Text of 2609.36035 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=almost-every-parameter methods cannot certify λ = 1, and the 2026 method needs nonlinearity;
  suggested angle=study the explicit pair a = 1/4, b = 1/3 at λ = 1: decide whether λ = 1 lies in the NPS singular G_δ via Fourier/L² estimates along frequencies 3^k and 4^k.
- 2026-12-22 (00:10 PT): **partial result of this project** (sheet N189; hostile audit and blind reconstruction VALID, `targets/cantor-convolution-explicit-pair/AUDIT.md`): an algorithm computes a number a* ∈ (0.4608, 0.4832) outside Shmerkin's exceptional set E, so μ_{a*} ∗ (μ_b ∘ S_λ^{−1}) has an L² density for every λ ≠ 0, for example with b = 1/3 or 1/4. The source asks about all pairs, not for an explicit pair, so this is partial. Literature status unchanged: PARTIALLY SOLVED. Open: all pairs in E × E (all Pisot pairs, e.g. (1/4, 1/3)) and any pair in closed form. Added to the literature: P. Shmerkin, Ann. of Math. 189 (2019), Section 9: "we do not know how to find even one explicit parameter that is not exceptional".
- 2026-12-22 (01:11 PT): **second partial result of this project** (sheet N189, Theorem B; hostile audit and blind reconstruction VALID, `targets/cantor-convolution-integers/AUDIT.md`): for the pairs (1/3, 1/4), (1/3, 1/5), (1/3, 1/6) an algorithm computes in every rational interval a number λ* for which μ_a ∗ (μ_b ∘ S_{λ*}^{−1}) has an L² density. It was known that all λ outside a set of Hausdorff dimension 0 have this property (Shmerkin–Solomyak, Trans. AMS 368 (2016), Theorem D), and that the measure is singular for a dense set of λ (source, Theorem 4.1). λ = 1 stays open for these pairs. The sheet also states what is missing at λ = 1: Shmerkin's method would need exponential decay of the Fourier transform of μ_{1/q} along the numbers p^n/(1 − 1/p), which we do not know. Literature status unchanged: PARTIALLY SOLVED.
- 2026-12-22 (03:10 PT): credits on sheet N189; status unchanged. (1) T. A. Salem, DOI 10.5281/zenodo.24685731 (30 November 2026, unrefereed), Theorem 1: for Pisot 1/a, 1/b with irrational log b/log a and algebraic λ ≠ 0 the Fourier transform is O(exp(−c log log|ξ|/log log log|ξ|)); read once, no error; no absolute continuity. (2) Y. Yu, DOI 10.5281/zenodo.24704535 (1 December 2026, unrefereed), Theorem 1: a quantitative form of correlation dimension 1 for sums of integers with restricted digits in two independent integer bases; read once, no error.
- 2026-12-22 (05:15 PT): addition on sheet N189; status unchanged. Zero–one law (Proposition D on sheet N190; hostile audit and blind reconstruction VALID, `targets/cantor-sums-pisot-2/AUDIT.md`): if log b/log a ∉ ℚ, then μ_a ∗ (μ_b ∘ S_λ^{−1}) is absolutely continuous for every λ ≠ 0, or singular for a dense G_δ set of λ. So absolute continuity for all λ in one interval would give it for λ = 1. No pair is decided by this.

### P058-Q3: Lebesgue measure of C_a + λC_b (Peres–Shmerkin question) and the Pisot case
- Statement: (a) For 0 < a, b < 1/2 with d_a + d_b > 1 and log b/log a ∉ ℚ, is Leb(C_a + C_b) > 0? (b) If moreover 1/a and 1/b are Pisot (e.g. a = 1/4, b = 1/3), is there λ ≠ 0 with Leb(C_a + λC_b) = 0?
- Status: PARTIALLY SOLVED (re-check of 2026-12-20; was STILL OPEN): part (a) holds whenever a ∉ E or b ∉ E; part (b) untouched.
- Re-check of 2026-12-20: P. Shmerkin, "On the exceptional set for absolute continuity of Bernoulli convolutions", Geom. Funct. Anal. 24 (2014), 946–958, DOI 10.1007/s00039-014-0285-4, arXiv:1303.3992, Theorem 1.3: there is E ⊂ (0,1) with dim_H E = 0 such that for homogeneous self-similar systems with SSC, ratios λ1 ∉ E and λ2 with log λ2/log λ1 ∉ Q and similarity dimensions summing to more than 1, μ1 ∗ (S_r μ2) is absolutely continuous (L² fractional derivatives) for every r ≠ 0; "in particular, A(F1) + rA(F2) has positive Lebesgue measure". E is not explicit and contains all Pisot and Salem reciprocals. Part (a) is answered outside E × E; open for pairs in E × E and every explicit pair beyond the thickness range; part (b) (Pisot pairs, which lie in E × E) unchanged. Missed on 2026-12-06; found by re-check batch H1 (`catalog/recheck/H1.md`); theorem checked by the coordinator in the arXiv PDF.
- Addition of 2026-12-21: part (b) for multiplicatively independent integers 1/a, 1/b ≥ 3 (so for a = 1/4, b = 1/3): J. Branch, "Zero-length projections of independent Cantor sets", preprint, version 1.0.1, 1 Dec 2026 (unrefereed; seen only through the next item), and Anonymous, "Zero-length projections of multiplicatively invariant sets", preprint 2612.02339 (https://aixiv.online/pdf/2612.02339), 7 Dec 2026, Theorems 1.1 and 3.2 (unrefereed; AI assistance disclosed, so not counted as established literature; the proof is short and was checked here). Measure zero holds for a dense G_δ set of λ. Pairs of Pisot numbers that are not both integers are not treated there.
- Evidence:
  - Y. Takahashi, "Sums of two homogeneous Cantor sets", Trans. Amer. Math. Soc. (2019), arXiv:1710.10066: arbitrarily small perturbations inside the class of homogeneous Cantor sets create an interval in the sum. The "mysterious region" between dimension > 1 and the thickness condition remains.
  - Newhouse thickness gives an interval when ab/((1−2a)(1−2b)) ≥ 1.
  - Peres–Shmerkin (2009): dim_H(C_a + λC_b) = min(1, d_a + d_b) for all λ ≠ 0.
  - Algom–Rodriguez Hertz–Wang (arXiv:2609.36035) get positive measure of supp μ + t supp ν for every t ≠ 0, but only when one factor comes from a C² IFS that is not C²-conjugate to linear.
- Most recent confirmation of openness: Takahashi (TAMS 2019): "The problem is still open for affine Cantor sets. Even for the case of middle-α Cantor sets this question has not yet completely settled." No later work on affine pairs was found. The 2026 results need nonlinearity.
- Best known results now: interval under the thickness condition; positive measure after perturbation or for almost every parameter; nothing on part (b).
- Searches done (2026-12-06):
  - arXiv `(Cantor set(s)) AND (arithmetic sum|sumset|sum of two) AND "Lebesgue measure"`: 3; `Cantor AND sum AND "positive Lebesgue measure"`: 3.
  - WebSearch (as in P058-Q2): 5.
  - OpenAlex citing works of NPS: 31.
  - Text of 1710.10066 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no method handles a fixed linear pair in the region between dim > 1 and thickness ≥ 1;
  suggested angle=for (b), compute covering numbers of C_{1/4} + λC_{1/3} at scales 12^{−k} for λ near the NPS singular set, looking for digit-collision structure.
- 2026-12-22 (00:40 PT): sheet N190 revised (`targets/cantor-sums-2/AUDIT.md`). Literature status unchanged: PARTIALLY SOLVED. Own results: part (b) partial (null sums for a dense G_δ set of λ for infinitely many pairs of Pisot numbers that are not both integers, `targets/cantor-sums-pisot/AUDIT.md`); part (a) only an explicit example, known in kind from Pourbarat (Commun. Contemp. Math. 17 (2015)): a = 0.2826, b = 0.3755, all C_a + λC_b contain intervals. Added to the literature: Mendes–Oliveira, Nonlinearity 7 (1994), Theorem D; Pourbarat, Discrete Contin. Dyn. Syst. 38 (2018), Theorem 2, and Ergodic Theory Dynam. Systems 43 (2023), Example 2. Open: (a) for a, b ∈ E with (1/a − 2)(1/b − 2) > 1, for example (1/4, 1/3); (b) for the Pisot pairs covered by neither criterion on the sheet, for example (1 + √2, q), q = 5, 6, 7.
- 2026-12-22 (01:11 PT): sheet N190, two additions (`targets/cantor-convolution-integers/AUDIT.md`); literature status and own status unchanged. (1) Known identity: Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}·#(A_k + B_m)·Leb(C_3 + C_4) (web article "A moving target for Erdős problem 125", 23 September 2026, unrefereed, Theorem 3.7(ii); proof checked). So C_{1/3} + λC_{1/4} has positive measure for all λ = (2/3)·4^m/3^k or for none; it is open which (a case of a question of Hochman, see Glasscock–Moreira–Richter, J. London Math. Soc. 109 (2024), Section 5.1). (2) For (1/3, 1/4), (1/3, 1/5), (1/3, 1/6) an algorithm computes in every rational interval a λ* with Leb(C_a + λ*C_b) > 0 (sheet N189, Theorem B). Part (a), that is λ = 1, stays open for these pairs.
- 2026-12-22 (03:10 PT): credit on sheet N190; status unchanged. Y. Yu, DOI 10.5281/zenodo.24704535 and 10.5281/zenodo.24701353 (1 December 2026, unrefereed): for the sets A, B of sums of distinct powers of 3 and of 4, #((A+B)∩[0,N)) ≥ N·exp(−C log N/log log N). Positive upper density, and so Leb(C_{1/3}+C_{1/4}) > 0 in this way, stays open.
- 2026-12-22 (05:15 PT): sheet N190, Proposition D (`targets/cantor-sums-pisot-2/AUDIT.md`; hostile audit and blind reconstruction VALID); literature status and own status unchanged. Zero–one law: if log b/log a ∉ ℚ, then the set of λ ≠ 0 with Leb(C_a + λC_b) = 0 is empty or a dense G_δ, and it is nonempty if and only if the infimum of the measure over 1 ≤ λ ≤ 1/b is 0; the same alternative holds for "contains no interval" and for singular natural measures. For pairs with a null λ, for example all independent integers 1/a, 1/b ≥ 3, stable intersections and recurrent compact sets are impossible. The law combines known arguments (Pourbarat, arXiv:1306.5880v12, proof of Theorem 1; Peres–Schlag–Solomyak 2000, Proposition 8.1; Simon–Vágó, Proc. Amer. Math. Soc. 147 (2019), arXiv:1702.06785, Remark 2); the statement was not found. No pair is decided by it. Open as before: (1 + √2, q), q = 5, 6, 7, and part (a).

### P058-Q4: Packing measure of C_a + C_b in the subcritical case
- Statement: For 0 < a, b < 1/2 with s = d_a + d_b ≤ 1 and log b/log a ∉ ℚ, is the s-dimensional packing measure P^s(C_a + C_b) positive?
- Status: STILL OPEN.
- Evidence: no paper studies packing measure of such sums. Known context: H^s(C_a + C_b) = 0 (Eroğlu 2007) and dim = s (Peres–Shmerkin). Farkas (arXiv:1307.2841) treats Hausdorff measure of projections only. The 5 OpenAlex citing works of Orponen's packing-dimension-of-projections paper are irrelevant.
- Most recent confirmation of openness: none; the question has not been restated since NPS.
- Best known results now: P^s(C_a + C_b) < ∞ (easy); H^s(C_a + C_b) = 0.
- Searches done (2026-12-06):
  - arXiv `abs:"packing measure" AND (projection|projections|sum|self-similar)`: 12.
  - OpenAlex citing works of W1973133872 (Orponen 2013): 5.
  - OpenAlex full text `"packing measure" "Cantor sets" "Nazarov"`: 10 (none relevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-low; key difficulty=P^s > 0 needs finite lower s-density of μ_a ∗ μ_b almost everywhere, i.e. bounded overlap multiplicity at a positive proportion of scales;
  suggested angle=use the irrational rotation of the scale ratio (log b/log a ∉ ℚ) to show that, at a positive density of scales, the overlap count of the two-scale construction is bounded at typical points; this gives liminf_r (μ_a ∗ μ_b)(B(x,r))/r^s < ∞.
- 2026-12-22 (01:47 PT): sheet N191 revised (`targets/packing-cantor-sums-2/AUDIT.md`); literature status unchanged: STILL OPEN. Own results (partial): P^s(C_a + C_b) > 0 for comeager many b for every a, also for very Liouville ratios; for almost every λ the packing measure of C_a + λC_b is F*λ^(d_b); by the density theorem for packing measures (Taylor–Tricot 1985, Saint Raymond–Tricot 1988) P^s(C_a + C_b) = 0 if and only if the lower s-density of μ_a ∗ μ_b is infinite almost everywhere. Added to the literature: Feng, Hua and Wen (Bull. London Math. Soc. 31 (1999)): packing measure and premeasure agree on C_a + C_b. Open: any explicit irrational pair.
- 2026-12-22 (03:10 PT): two remarks on sheet N191, both confirmed by a second reader (`catalog/recheck/second_readings_small_A.md`, Section 2); status unchanged. For an irrational ratio: the set of λ > 0 with P^s(C_a+λC_b) = 0 is meager, and H^{d_a+d_b}(C_a+λC_b) = 0 for every λ > 0 (a corollary of Eroğlu's Theorem 2.1).

### P058-Q5: Furstenberg's projection question for the one-dimensional Sierpiński gasket
- Statement: For S = {Σ_i 3^{−i}ω_i : ω_i ∈ {(0,0), (1,0), (0,1)}} ⊂ ℝ², is dim_H π_θ(S) = 1 for every orthogonal projection onto a line of irrational slope?
- Status: SOLVED (affirmative).
- Evidence: M. Hochman, "On self-similar sets with overlaps and inverse theorems for entropy", Ann. of Math. 180 (2014), 773–822, arXiv:1212.1873, Theorem 1.6. The projections are F_t = {Σ_k i_k 3^{−k} : i_k ∈ {0, 1, t}}, and dim F_t = 1 for every t ∉ ℚ. Hochman credits the derivation to Shmerkin and Solomyak. I checked the theorem in the arXiv text.
- Most recent confirmation of openness: not applicable.
- Best known results now: complete answer for irrational slopes. Kenyon earlier showed that F_t has zero Lebesgue measure for irrational t.
- Searches done (2026-12-06): OpenAlex citing works of NPS (31); text of 1212.1873 grepped for Theorem 1.6.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable; key difficulty=none;
  suggested angle=none.

### P061-Q1: Factor-of-IID chromatic number of regular trees
- Statement: Determine χ_IID(T_d), the least k such that the d-regular tree (more generally a degree-d Cayley graph) has a factor-of-i.i.d. proper k-colouring, exactly or asymptotically as d → ∞.
- Status: SOLVED, asymptotically, since 2026-12-22; see the last line of this block. Exact values are open for d = 5, 8, 9 and all d ≥ 11. Earlier: PARTIALLY SOLVED (the asymptotics are known; exact values for small d are open).
- Evidence:
  - A. Bernshteyn, "Measurable versions of the Lovász Local Lemma and measurable graph colorings", Adv. Math. 353 (2019), arXiv:1604.07349. If a measure-preserving action factors onto the [0,1]-shift and its Schreier graph has degree d and girth ≥ 5, then χ_μ ≤ (1 + o(1)) d/ln d. The abstract calls the resulting bound for the free group "asymptotically tight up to a factor of at most 2 (which answers a question of Lyons and Nazarov)".
  - M. Rahman, B. Virág, "Local algorithms for independent sets are half-optimal", Ann. Probab. 45 (2017), arXiv:1402.0485: FIID independent sets in T_d have density ≤ (1 + o(1)) ln d/d. Hence χ_IID(T_d) ≥ (1 − o(1)) d/ln d.
  - Bernshteyn, "Borel fractional colorings of Schreier graphs", Ann. Henri Lebesgue (2022), DOI 10.5802/ahl.145, records that the measurable chromatic number of the free-group shift graph G_n (degree 2n) is (2 + o(1)) n/ln n. This closes the factor-2 gap of Kechris–Marks Problem 6.61.
  - C. Conley, A. Marks, R. Tucker-Drob, "Brooks's theorem for measurable colorings", Forum Math. Sigma 4 (2016): χ_μ ≤ d for d ≥ 3, so χ_IID(T_3) = 3.
  - R. Thornton, arXiv:2402.02575 (2024): FIID 4-colourings of T_4 that use the 4th colour with probability ≤ ε, and FIID 5-colourings of T_6.
- Most recent confirmation of openness: Thornton (2024), Problem 4.1: "Does F2 have a measurable 3-coloring?" The 2026 FIID-colouring papers (Hsu–Sium–Thornton arXiv:2609.33890; Weilacher arXiv:2601.19045) do not address it.
- Best known results now: χ_IID(T_d) = (1 + o(1)) d/ln d; χ_IID(T_3) = 3; χ_IID(T_4) ∈ {3, 4}; χ_IID(T_6) ≤ 5.
- Searches done (2026-12-06):
  - OpenAlex `cites:W2061102075` (Lyons–Nazarov, 84 citations): 78 listed, titles scanned.
  - arXiv `(abs:"factor of iid"|"factor of i.i.d."|"factors of iid"|"factor-of-iid"|FIID) AND (coloring|colouring|chromatic)`: 11.
  - WebSearch "factor of iid chromatic number regular tree d/log d Bernshteyn Rahman Virag asymptotically": 5.
  - Texts read: 1604.07349, 2402.02575, Pikhurko survey 2009.09113, Kechris–Marks survey (Oct 2020 version).
  - arXiv abstract pages: 2609.33890, 2601.19045.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=deciding χ_IID(T_4) needs either a new FIID 3-colouring or an obstruction beyond independence-ratio and correlation bounds;
  suggested angle=look for an entropy/correlation inequality for FIID processes on T_4 (Backhausz–Szegedy–Virág type) that rules out proper 3-colourings.
- 2026-12-21: **partial result of this project** (sheet N193; hostile audit and blind reconstruction VALID, `targets/fiid-three-colouring/AUDIT.md`): χ_IID(T_4) = 3, χ_IID(T_6) = 4, χ_IID(T_5) ∈ {3, 4}. So F₂ has a measurable 3-colouring (Thornton, arXiv:2402.02575, Problem 4.1; also AIM problem list "Descriptive graph theory", Problem 1.1). Literature status unchanged: PARTIALLY SOLVED. Added from the second literature sweep: lower bound k(1 − 1/k)^{d/2} ≥ 1 for FIID proper k-colourings (Molloy–Reed for random regular graphs, in Shi–Wormald, Combin. Probab. Comput. 16 (2007) 459–494, Theorem 1.3; for three colours and d = 6 in Aronesty, arXiv:2612.08173, 4 Dec 2026). Also for all degrees: χ_IID(T_d) ≤ k if k ≥ 3 and d ≤ 1 + k ln k; χ_IID(T_d) ∈ {4, 5} for 7 ≤ d ≤ 9 and ∈ {5, 6} for 10 ≤ d ≤ 13 (second check: `audit_extension_B.md` in the same folder). Open: the value for d = 5, which of the two values is right for 7 ≤ d ≤ 13, and the values for d ≥ 14.
- 2026-12-22: **two more exact values by this project** (sheet N193; hostile audit and blind reconstruction VALID, `targets/fiid-colouring-2/AUDIT.md`; computer-assisted): χ_IID(T_7) = 4 and χ_IID(T_10) = 5, also for every group that acts simply transitively on the vertices. So the Bernoulli shifts of F₅ have measurable chromatic number 5 (Kechris–Marks, Problem 6.61, for n = 5). Also χ_IID(T_d) ≤ 7 for d ≤ 16 and ≤ 8 for d ≤ 20 (certificates with two readers). Literature status unchanged: PARTIALLY SOLVED; no source for these values was found (22 December 2026). For random regular graphs: chromatic number 5 for d = 10 (Kemkes–Pérez-Giménez–Wormald, Adv. Math. 223 (2010), Theorem 1); for d = 7 it is 4 or 5, and 4 if 7 is below the threshold d_RSB(4) of Chen–Wang–Zhang, arXiv:2610.40510, Theorem 4.3, which is not computed there. Open: the value for d = 5 (3 or 4), d = 8, 9 (4 or 5), d = 11, 12, 13 (5 or 6), and d ≥ 14.
- 2026-12-22, 07:28 PT: PARTIALLY SOLVED → **SOLVED, asymptotically** (refereed papers). χ_IID(T_d) = (1 + o(1)) d/ln d as d → ∞. For factors that are equivariant under all automorphisms of T_d: upper bound A. Bernshteyn, "Distributed algorithms, the Lovász Local Lemma, and descriptive combinatorics", Invent. Math. 233 (2023), no. 2, 495–542, DOI 10.1007/s00222-023-01188-3, Theorem 3.9 (Borel graphs without cycles of length at most four, every Borel probability measure; apply it to the graph of the rooted copies of T_d with pairwise different labels); lower bound Rahman–Virág, Theorem 2.1. For the free groups F_n, d = 2n: upper bound Bernshteyn 2019, Theorem 1.1; lower bound Bernshteyn 2022, Section 3, deduced from Rahman–Virág. Correction to the evidence above: Theorem 1.1 of 2019 concerns factors with respect to a group that acts simply transitively on the vertices, Theorem 2.1 of Rahman–Virág concerns factors with respect to all automorphisms; the two theorems alone do not suffice for either number. Decided after the votes of three independent readers (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`): the source asks for the number and gives bounds for large d only, and the abstract of Bernshteyn 2019 says that its bound answers the question of Lyons and Nazarov. The word "asymptotically" belongs to the status. Exact values are known only for d = 3 (Conley–Marks–Tucker-Drob) and d = 4, 6, 7, 10 (this project; an extension, verified). Open: the exact value for d = 5, 8, 9 and all d ≥ 11.

### P061-Q2: Invariant random χ-colourings of Cayley graphs (Lyons–Schramm)
- Statement: If G is a Cayley graph of a finitely generated group Γ with chromatic number χ < ∞, is there a Γ-invariant probability measure on the proper χ-colourings of G?
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved, with a negative answer, by an unrefereed AI-assisted preprint of Oct 2026). I checked the whole argument, which is short and elementary, and found no gap.
- Evidence:
  - A. Ferudun, "A Cayley graph with chromatic number three and no invariant random three-coloring", preprint (12 Oct 2026), DOI 10.5281/zenodo.23309993. The example:
    - Γ = (C_5 ∗ (C_2 × C_2)) × C_2 = (⟨a⟩ ∗ ⟨b, c⟩) × ⟨t⟩ and S = {a^{±1}, a^{±1}t, bt, ct, bct}.
    - The 7-regular Cayley graph X has χ(X) = 3 but no Γ-invariant random proper 3-colouring, and the invariant chromatic number is 4.
  - The proof:
    - Cosets of ⟨a, t⟩ induce C_5 blown up by independent pairs {g, gt}. In any proper 3-colouring at least 4 of these 5 pairs are monochromatic.
    - Cosets of ⟨b, c, t⟩ induce K_{4,4} minus a perfect matching. There at most 1 of the 4 pairs is monochromatic.
    - Invariance makes q = P(f(g) = f(gt)) independent of g, which forces both 5q ≥ 4 and 4q ≤ 1.
  - A proper 3-colouring exists by greedy extension along the tree of cosets (I re-derived it), and a finite quotient gives an invariant 4-colouring.
  - An online AI-assisted verification report on this preprint also exists. There is no refereed confirmation.
- Most recent confirmation of openness (before the claim): Kechris–Marks survey (2020 version), Problem 6.66; M. Abért's problem list, Question 31.
- Best known results now: claimed answer no in general (the example above). Yes for amenable groups, by the standard invariant-mean argument.
- Searches done (2026-12-06):
  - arXiv `(abs:"invariant random" …) AND coloring AND (Cayley|"chromatic number")`: 0; `abs:"Lyons and Schramm" AND coloring`: 0; `invariant AND coloring AND Cayley AND chromatic`: 0.
  - OpenAlex full text `"invariant random" "coloring" "Lyons and Schramm"`: 10, including the preprint (W7221504456).
  - WebSearch "Cayley graph chromatic number invariant random coloring Lyons Schramm question counterexample": 5.
  - Index of AI-assisted papers: one matching verification report.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (claimed solved; not a target under the status policy); key difficulty=refereeing only;
  suggested angle=none. An independent human write-up of the one-page argument would settle the status. Natural follow-ups are torsion-free or one-ended counterexamples.
- 2026-12-22 (02:12 PT): **SOLVED (preprint).** A. Ferudun, "A Cayley graph with chromatic number three and no invariant random three-coloring", version 1.0 (12 October 2026; the only version; unrefereed; automated assistance disclosed by the author), DOI 10.5281/zenodo.23309994, Theorem 1. The answer is no. Complete proof read line by line, independently, by two readers of this project, no gap (`targets/invariant-colouring-gap/audit_hostile_A.md`, Section 5; `catalog/recheck/deep_check_N194_B.md`). The example answers the printed question completely (all Cayley graphs, torsion not excluded, chromatic number of the graph, invariance under Γ). An answer on MathOverflow (question 483588, 19 November 2026) refers to it; no objection found. The stronger result of this project (21 December 2026; `targets/invariant-colouring-gap/AUDIT.md`: on F₂ the pairs (χ, χ_inv) are exactly (2,2) and all (k,K) with 3 ≤ k ≤ K) stays on the sheet N194.

### P061-Q3: Borel/measurable König theorem for 3-regular bipartite graphs
- Statement: Must every 3-regular bipartite Borel graph (vertex classes [0,1] and [2,3]) have a Borel perfect matching, or a perfect matching that is measurable modulo null sets for an invariant measure?
- Status: SOLVED (negative in both versions; the measurable version rests on an undisputed 2021 preprint).
- Evidence:
  - A. Marks, "A determinacy approach to Borel combinatorics", J. Amer. Math. Soc. 29 (2016), 579–600, arXiv:1304.3830: regular acyclic Borel bipartite graphs with no Borel perfect matching.
  - C. Conley, S. Jackson, A. Marks, B. Seward, R. Tucker-Drob, "Hyperfiniteness and Borel combinatorics", arXiv:1611.02204: "for every d > 1 there is a d-regular acyclic hyperfinite Borel bipartite graph with no Borel perfect matching".
  - G. Kun, "The measurable Hall theorem fails for treeings", arXiv:2106.02013 (2021): "for every d ≥ 3, a d-regular acyclic measurably bipartite graphing that admits no measurable perfect matching, resolving a problem of Kechris and Marks". This is an arXiv preprint (18 citations in OpenAlex) that the literature treats as settling the measurable version. The Borel version rests on refereed work.
  - Two independent complete readings of Kun's proof (2026-12-22, `catalog/recheck/deep_check_N195_A.md`, `catalog/recheck/deep_check_N195_B.md`; version 3 of 10 October 2024): Theorem 1.2 is correct after one repair. Lemma 3.1(6) (limits of proper sequences of d-regular graphs are d-regular), Lemma 3.1(8) and the last sentence of Lemma 3.3 are false as stated; for the sequence of the paper the regularity follows from a Borel–Cantelli argument. The second report contains a shorter complete proof.
  - Positive side: M. Bowen, G. Kun, M. Sabok, "Perfect matchings in hyperfinite graphings", arXiv:2106.01988: every regular hyperfinite bipartite graphing that is one-ended, or has odd degree, admits a measurable perfect matching.
- Most recent confirmation of openness: not applicable.
- Best known results now:
  - Borel: no (Marks; hyperfinite examples by CJMST).
  - Measure-preserving graphings: no in general (Kun); yes for hyperfinite one-ended or odd-degree graphings (BKS).
- Searches done (2026-12-06):
  - arXiv `("perfect matching"|"perfect matchings") AND (measurable|Borel) AND (regular|Konig)`: 16.
  - zbMATH: Marks 2016 reviewed (Zbl 1403.03088); Kun and BKS appear only as preprints.
  - OpenAlex title search "measurable Hall's theorem fails for treeings": 4677 total (W3171729199 first, 18 citations).
  - arXiv abstract pages of 1304.3830, 1611.02204, 2106.01988.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable; key difficulty=none;
  suggested angle=none.

### P061-Q4: Is the Cayley graph of ℤ the only Cayley graph without an FIID perfect matching?
- Statement: Let G be a Cayley graph of an infinite finitely generated group Γ, other than the standard Cayley graph of ℤ. Is there always a Γ-factor of i.i.d. labels that is almost surely a perfect matching of G?
- Status: PARTIALLY SOLVED. Read literally the answer is no: there are other two-ended bipartite exceptions. The non-amenable and bipartite cases are settled; the amenable non-bipartite case is open.
- Evidence:
  - E. Csóka, G. Lippner, "Invariant random perfect matchings in Cayley graphs", Groups Geom. Dyn. 11 (2017), arXiv:1211.2374: every Cayley graph of a non-amenable group has an FIID perfect matching.
  - Bowen–Kun–Sabok, arXiv:2106.01988, Theorem 1.4: a bipartite Cayley graph has an FIID perfect matching iff Γ is not of the form ℤ ⋉ Δ with Δ finite normal of odd order. For example, bipartite Cayley graphs of ℤ × C_3 are further exceptions.
  - Timár: the standard Cayley graphs of ℤ^d, d ≥ 2, have FIID perfect matchings (attribution of the source; the arXiv preprint 0909.1090 states two-colour matching theorems, and complete proofs for the lattices are in Weilacher, BKS Thm 1.4 and Bencs–Hrušková–Tóth Cor. 5.1).
  - F. Weilacher, "Borel edge colorings for finite-dimensional groups", Israel J. Math. 263 (2024), 737–780, arXiv:2104.14646, Theorem 2 and Proposition 1: abelian groups are settled for every generating set. Free rank ≥ 2: the Borel edge-chromatic number is |S|, so every Cayley graph has a Borel (hence FIID) perfect matching (e.g. the triangular lattice as a Cayley graph of ℤ²). ℤ × Δ: Borel perfect matchings for |Δ| even; for |Δ| odd no Cayley graph has a Baire-measurable perfect matching, and the same parity argument with the mixing of the Bernoulli shift excludes FIID ones (e.g. Cay(ℤ, {±1, ±2})). (Added in the recheck of 2026-12-20; the earlier version of this entry wrongly listed the triangular lattice as open.)
- Most recent confirmation of openness:
  - BKS Question 1.5: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?"
  - Recheck of the 19 works citing BKS since 2025 (see `catalog/attributed/lyons-nazarov-factor-iid-perfect-matchings.md`), and of all 26 OpenAlex citers on 2026-12-20: none answers it. The nearest are Kun–Tóth arXiv:2512.17071, Bernshteyn–Bowen–Weilacher arXiv:2606.11558, Murray arXiv:2501.07352 (fractional perfect matchings) and Bowen–Girão–Jardón-Sánchez–Terlov arXiv:2509.15000 (one-ended FIID spanning trees).
- Best known results now: yes for non-amenable groups, for abelian groups (every generating set; exceptions exactly ℤ × Δ with |Δ| odd) and in the bipartite case (complete characterization); open for non-bipartite Cayley graphs of amenable non-abelian groups, in particular one-ended ones such as the kagome lattice Cay(⟨a,b | a³ = b³ = (ab)³ = 1⟩, {a^±1, b^±1}) (Bencs–Hrušková–Tóth, Discrete Math. 347 (2024), construct FIID Schreier decorations of it but no perfect matching).
- Searches done (2026-12-06):
  - OpenAlex citing works of Lyons–Nazarov: 78 listed.
  - OpenAlex citing works of BKS since 2025: 19 (from the attributed note, rechecked).
  - arXiv abstracts of 2210.14300 and 2509.15000.
- Attack assessment: precision=precise (as BKS Question 1.5); tractability in a 2-day intense effort=low-medium; key difficulty=no measurable augmenting-path technology for non-bipartite amenable graphings;
  suggested angle=round a Borel fractional perfect matching (Murray 2025) to an integral FIID one using one-ended FIID spanning trees (BGJT 2025). The kagome lattice (a Cayley graph of a virtually ℤ² wallpaper group) is a natural first case.
- 2026-12-21 (23:59 PT): **solved by this project** (verified; the literature status stays PARTIALLY SOLVED). Cay(Γ,S), Γ infinite and finitely generated, has an FIID perfect matching iff Γ is not ℤ ⋉ Δ with |Δ| odd, for every S; so BKS Question 1.5 has the answer yes. New: non-bipartite Cayley graphs of amenable non-abelian groups (sheet N196, `targets/fiid-matching-exponential/AUDIT.md`). Added to the literature: the question is Problem 14.5 in the version of October 2020 of the Kechris–Marks survey; G. Kun, arXiv:2106.02013v3, Question 5.1 (every free p.m.p. ergodic action, every generating set; the amenable case is settled too); A. Kastner, C. Lyons, arXiv:2310.20047v3 (Baire measurable matchings, non-amenable vertex-transitive graphs). In the journal version of Csóka–Lippner the dichotomy for edge cuts is Lemma 2.6 with Corollary 2.7.
- 2026-12-22 (02:41 PT): status unchanged. Added to the sheet N196: Kun's Question 5.1 (arXiv:2106.02013v3: which groups have measurable perfect matchings in the Schreier graphs of all free ergodic p.m.p. actions, for all generating sets?) has the answer no for the free groups F_d, 2 ≤ d < ∞, with the standard generators: Z. Nie, "Measurable perfect matchings in Schreier graphs of free groups", preprint, version 2.0 (13 December 2026; unrefereed; automated assistance disclosed by the author), Corollary 2.2. This also answers Question 5.1 of Kun–Tóth (arXiv:2512.17071), asked by R. Thornton. Proof (Section 2, pp. 3–7) read line by line by two readers, no gap (`catalog/recheck/sweep3_C.md`, Section 1.2; `catalog/recheck/second_reading_N196_Nie.md`). Open: the question for non-amenable groups in general. The FIID question of N196 is not touched.

### P061-Q5: Limiting independence ratio of random regular graphs
- Statement: For fixed d ≥ 3, determine α_d* = lim α(G_{n,d})/n (in probability), where G_{n,d} is the uniform random d-regular graph on n vertices.
- Status: SOLVED (preprint), in the form of the Mézard–Parisi (full replica-symmetry-breaking) formula for every d ≥ 3, since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED (2026-12-21: a refereed, less explicit variational formula for every d ≥ 3; explicit formula for d ≥ d_0); UNCLEAR (re-check of 2026-12-20, because of the claim below); before that PARTIALLY SOLVED (large d solved, small d open).
- Claimed solution: D. Goel, "Mézard–Parisi's (2001) Spin-Glass Formula Holds and Gives Exact Max-Cut on Random Regular Graphs", Hexagon preprint 2612.02323v1 (15 Dec 2026), https://hexagonmath.org/abs/2612.02323v1; Zenodo DOI 10.5281/zenodo.25230913 (v2, 17 Dec 2026). Thm 1.2(iii): for every fixed d ≥ 3, α*_d equals the variational infimum (1.16); "setting p = 2 determines the exact independence ratio α*(d) ... for every fixed d ≥ 3". Record: "A mix of human-written and AI-generated text"; provenance: "This work was done overwhelmingly by AI models, steered by the author". Unrefereed. Found by re-check batch H1; PDF and record checked by the coordinator.
- Evidence:
  - J. Ding, A. Sly, N. Sun, "Maximum independent sets on random regular graphs", Acta Math. 217 (2016), arXiv:1310.4787: for d ≥ d_0 the limit equals the explicit 1RSB formula.
  - V. Harangi, "Improved replica bounds for the independence ratio of random regular graphs", arXiv:2204.01353 (v4, Dec 2022): rigorous r-RSB upper bounds for 3 ≤ d ≤ 19.
    - For d = 3: α_3* ≤ 0.45078521 (5-RSB), against the 1RSB bound 0.45085966. He conjectures α_3* = 0.45078….
    - Lower bounds: 0.4361 rigorous (Csóka–Gerencsér–Harangi–Virág 2015) and 0.4453 non-rigorous (Csóka 2016).
- Most recent confirmation of openness: Gerencsér–Harangi, arXiv:2510.12600 (Oct 2025): "Determining the asymptotic independence ratio of random regular graphs is a key challenge".
- Best known results now: exact for d ≥ d_0 (non-explicit d_0); 0.4361 ≤ α_3* ≤ 0.45078521; full RSB is expected for d ≤ 19.
- Searches done (2026-12-06):
  - arXiv `("independence ratio"|"independence number"|"maximum independent set") AND ("random regular"|"random cubic"|"random d-regular")`, 2016–2026: 12.
  - Texts of 2204.01353 and 2510.12600 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=small d needs full replica symmetry breaking, beyond current rigorous methods;
  suggested angle=none for a short effort (at most, computer-assisted improvement of FIID lower bounds for d = 3).
- 2026-12-21: UNCLEAR → **PARTIALLY SOLVED (refereed).** A. Coja-Oghlan, W. Perkins, "Spin systems on Bethe lattices", Comm. Math. Phys. 372 (2019), no. 2, 441–523, DOI 10.1007/s00220-019-03544-y, Theorem 1.4 and Corollary 1.5: for every d ≥ 3, α_d* = lim_{λ→∞} λ(Φ_{d,λ+1} − Φ_{d,λ}), where Φ_{d,λ} (the free energy density of the hard-core model) is an exact minimum over laws of random functions on [0,1]² (cite the journal version; arXiv:1808.03440 has a wrong sign in the functional). Match and deduction checked independently twice by this project (`catalog/recheck/sweep2_G.md`, block N197; `catalog/recheck/second_check_N197.md`). No number for any d follows from the formula, and the question asks for the value. The unrefereed claim above concerns a finer statement (hierarchical form of the formula); it was not checked and does not change the status. Open: the value of α_d* for 3 ≤ d < d_0, in particular α_3* ∈ [0.4361, 0.45078521]; whether α_d* is the infimum of the r-step bounds; whether the one-step formula is exact for 20 ≤ d < d_0.
- 2026-12-22: PARTIALLY SOLVED → **SOLVED (preprint), in the form of the Mézard–Parisi (full replica-symmetry-breaking) formula, for every d ≥ 3**; the lines above are older. D. Goel, "Mézard–Parisi's (2001) spin-glass formula holds and gives exact Max-Cut on random regular graphs", preprint of 15 December 2026, version 2 of 17 December 2026, DOI 10.5281/zenodo.25361155 (unrefereed; automated assistance disclosed by the author), Theorem 1.2(iii): α_d* is the infimum over all r of the explicit r-step upper bounds of Lelarge–Oulamara (J. Stat. Phys. 173 (2018), Theorem 3). The answer is a variational formula, an infimum of explicit upper bounds: no closed form and no certified numerical value for small d. The proof consists of two unrefereed texts, the preprint and "The Mézard–Parisi formula for diluted spin glasses" (manuscript without named human authors, 23 September 2026, DOI 10.83295/2rm5-8whp; Poisson degrees). All parts of both texts on which the theorem rests were read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N197_A.md`, whose Part II is a complete proof for graphs in one piece; `catalog/recheck/deep_check_N197_B.md`). The status does not rest on a computation or on a formalization. Read strictly ("its value"), the question is open as a number for 3 ≤ d < d_0. Further questions: precise values (0.4361 ≤ α_3* ≤ 0.45078521; a lower bound 0.445464 is claimed by T. Correia, DOI 10.5281/zenodo.25269244, 16 December 2026, unrefereed, computer-assisted, not checked); whether finitely many steps suffice for 3 ≤ d ≤ 19; whether the one-step formula is exact for 20 ≤ d < d_0.
- 2026-12-22 (second entry): status unchanged. Better lower bounds for small d, now checked twice: α_3* ≥ 0.445464, α_4* ≥ 0.400880, α_5* ≥ 0.365276, α_6* ≥ 0.336039 (T. Correia, "Certified local algorithms for independent sets and Max-Cut in large-girth regular graphs", version 1.0, 16 December 2026, DOI 10.5281/zenodo.25269244, Theorem 1; unrefereed, computer-assisted, automated assistance disclosed by the author). Two readers read Section 3 of the text completely and repeated the exact computation, each with an own program; no gap, all digits of Table 2 agree (`catalog/recheck/sweep3_D.md`, Section 1.1; `catalog/recheck/second_reading_N197_Correia.md`). So 0.445464 ≤ α_3* ≤ 0.45078521. For d = 4 a numerical solution of differential equations without error bound (Csóka 2016) gives the larger value 0.404073. Correction to the lines above: the best earlier proved bound for d = 3 is 0.43757 (C. Hoppen, N. Wormald, Combinatorica 38 (2018), 619–664, arXiv:1308.0266, Theorem 9.2; an explicit integral, recomputed here), not 0.4361.

### P061-Q6: Szegedy's conjecture: independent-set densities in G_{n,d} = FIID densities on T_d
- Statement: For each d, does the set of densities of independent sets achievable a.a.s. in G_{n,d} equal the set of densities P(o ∈ I) of factor-of-i.i.d. independent sets I on T_d?
- Status: SOLVED (false for all large d).
- Evidence:
  - D. Gamarnik, M. Sudan, "Limits of local algorithms over sparse random graphs", Ann. Probab. 45 (2017), arXiv:1304.1831: for large d, FIID (local) independent sets reach at most (1/2 + 1/(2√2) + o(1)) α_d*.
  - Rahman–Virág, Ann. Probab. 45 (2017), arXiv:1402.0485: at most (1/2 + o(1)) α_d*, while G_{n,d} contains independent sets of density α_d* ≈ 2 ln d/d. So the two sets differ for all large d.
  - B. Gerencsér, V. Harangi, arXiv:2510.12600v4 (10 December 2026, preprint), Theorem 12.1: the two sets differ for every d ≥ 403. Whether they differ for every d ("most notably for d = 3") is open, as they say.
- Most recent confirmation of openness: not applicable. The residual small-d question (does FIID reach α_d* for d = 3?) is open; Harangi (2022): "For small d, however, the independence ratio produced by local algorithms may be the same as (or very close to) α_d*."
- Best known results now: refuted for large d; for d = 3, FIID ≥ 0.4361 against α_3* ≤ 0.45078521.
- Searches done (2026-12-06): as for P061-Q5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (the small-d variant: low); key difficulty=none for the stated conjecture;
  suggested angle=none.
- 2026-12-22: status unchanged. The number 0.4361 above is outdated: for d = 3 there are FIID independent sets of density at least 0.445464 (T. Correia, preprint of 16 December 2026, DOI 10.5281/zenodo.25269244, Theorem 1, a local algorithm; checked twice, see the last line of P061-Q5), against α_3* ≤ 0.45078521. Earlier proved value: 0.43757 (Hoppen–Wormald 2018, Theorem 9.2).

### P066-Q1: Persistence Conjecture (weakly reversible mass-action systems are persistent)
- Statement: For a weakly reversible network with constant positive rates, does every solution of the mass-action ODE with positive initial data satisfy liminf_{t→∞} c_i(t) > 0 for all i?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by two unrefereed AI-generated preprints of Sep/Oct 2026, with a Lean formalization). The human preprint of Craciun (v3, Sep 2026) claims persistence only for bounded trajectories, and boundedness is part of the AI claim. The community states that these claims still await validation.
- Evidence:
  - Two unrefereed AI-generated preprints, "Boundedness and persistence of weakly reversible mass-action systems" (25 Sep 2026) and "Uniform permanence in weakly reversible mass-action systems" (5 Oct 2026), come with a Lean formalization.
    - I inspected the comparator statement. For every finite weakly reversible network (complexes in ℕ^d, weak reversibility as transitive reachability) with positive constant rates and every positive initial state, a global forward solution exists, and one ε ∈ (0,1) bounds every coordinate in [ε, 1/ε] for all t ≥ 0.
    - This is boundedness plus persistence, and it matches the conjecture. The second preprint claims classwise permanence.
  - G. Craciun, "Toric differential inclusions and a proof of the global attractor conjecture", arXiv:1501.02860 v3 (23 Sep 2026, "Version 3 is a major revision"), unrefereed. Its Theorem C ("Toric dynamical systems are persistent") covers complex-balanced systems, and it claims persistence for bounded trajectories of weakly reversible κ-variable systems.
- Most recent confirmation of openness: E. Feliu, arXiv:2610.11679 (Oct 2026): "Theorem A does not follow from the recently proposed proof of the GAC by Craciun [12] or the AI-generated proofs of the persistence and permanence conjectures [32, 33], all of which still await validation by the mathematical community."
- Best known results now: claimed in full (above). Refereed results cover two-dimensional networks (Craciun–Nazarov–Pantea 2013) and special classes (e.g. strongly endotactic networks, Gopalkrishnan–Miller–Shiu 2014).
- Searches done (2026-12-06):
  - OpenAlex arxiv:1501.02860: W1688598871 (126 citations). DOI 10.1137/100812355: W1991482214 (145 citations); 142 citing works listed (74 since 2021), titles scanned.
  - zbMATH `ti:"toric differential inclusions"`: 5; `ti:"global attractor conjecture"`: 4.
  - arXiv `abs:endotactic`: 20; `("persistence conjecture"|"global attractor conjecture"|"permanence conjecture")`: 26; `id_list=1501.02860` (v3 metadata).
  - WebSearch (paraphrased: 2026 release of AI-generated preprints on persistence and permanence of weakly reversible mass-action systems): 5.
  - Lean documentation and comparator file of the AI-preprint repository inspected.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification task); key difficulty=checking a long AI-generated proof (the formal statement matches; the axioms used should be checked);
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 Sep 2026 (public since 6 Oct 2026, version 1, DOI 10.83295/uqxj-jw3d; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: for every weakly reversible network (any number of species and of linkage classes) with constant positive rates, every positive solution exists for all t ≥ 0 and stays in [ε, 1/ε]^d. Permanence in every class: *Uniform permanence in weakly reversible mass-action systems* (same kind of manuscript, 5 Oct 2026, version 1, DOI 10.83295/22ah-eh9h), Theorem 1.1. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). Not part of the question and not settled: bounds of a realistic size. Sheet N199.

### P066-Q2: Extended Persistence Conjecture (endotactic κ-variable systems)
- Statement: For every d, is every endotactic network on d species persistent when its rates are κ-variable, κ(t) ∈ (η, 1/η)^R piecewise differentiable?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20; was PARTIALLY SOLVED: proved for subclasses, open in general for d ≥ 3).
- Claimed solutions (AI-generated or AI-assisted, unrefereed): T. Correia, Zenodo 10.5281/zenodo.25154257 (13 Dec 2026; "AI-assisted mathematical development, verification, and exposition"), claims constructive quantitative permanence for every finite ordinary endotactic mass-action network with measurable rates in a fixed positive interval, in every dimension; M. Mislan, Zenodo 10.5281/zenodo.23442568 (17 Oct 2026; Hexagon 2610.00321v1, "Primarily AI-generated text"), now with a claimed machine-checked formalization; K. Hu, Zenodo 10.5281/zenodo.25106401 (12 Dec 2026; human–AI collaboration), bounded trajectories only. Treated as N199 (P066-Q1). Found by re-check batch H1; records checked by the coordinator.
- Evidence:
  - The paper itself (Craciun–Nazarov–Pantea, SIAM J. Appl. Math. 73 (2013)): d = 2.
  - M. Gopalkrishnan, E. Miller, A. Shiu, "A geometric approach to the global attractor conjecture", SIAM J. Appl. Dyn. Syst. 13 (2014), arXiv:1305.5303: strongly endotactic κ-variable ("tempered") networks are permanent, hence persistent, in every dimension.
  - C. Xu, "First-order endotactic reaction networks", J. Math. Biol. 92 (2026), no. 5, 74, DOI 10.1007/s00285-026-02378-2 (arXiv:2409.01598v2, 30 Nov 2025): the permanence conjecture holds for first-order systems.
  - The 2026 claims (P066-Q1) concern weakly reversible networks only. Feliu (Oct 2026): "Nor would Theorem A follow from the extended permanence conjecture [14], which concerns endotactic networks".
- Most recent confirmation of openness:
  - Xu (Nov 2025): "To close the permanence conjecture, it suffices to study nonlinear endotactic but not strongly endotactic mass-action systems of more than two-species."
  - Xu, arXiv:2601.00176 (Jan 2026), restates the CNP conjecture "that every endotactic (κ-variable) mass-action system … is permanent".
- Best known results now: d = 2; strongly endotactic networks in all d; first-order networks. Open: nonlinear endotactic, not strongly endotactic, d ≥ 3.
- Searches done (2026-12-06): as for P066-Q1, plus the texts of 2409.01598v2 and 2601.00176 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=no Lyapunov-type function for endotactic but not strongly endotactic networks in d ≥ 3;
  suggested angle=study the smallest 3-species networks in Xu's "difference set" (endotactic but not strongly endotactic) and test the toric-differential-inclusion approach on them.
- 2026-12-21: **SOLVED (preprint), with permanence.** M. Mislan, "Endotactic permanence and quantitative recovery with vanishing reverse rates" (17 Oct 2026, version 1.0, DOI 10.5281/zenodo.23442568), Theorem 2.2; second, self-contained proof with explicit constants (same strategy, independent proof of the key lemma): T. Correia, "Constructive quantitative permanence, …" (13 Dec 2026, version 1.0, DOI 10.5281/zenodo.25154257), Theorem 1. Both unrefereed; automated assistance disclosed by the authors. Every endotactic network, any number of species, measurable rates with values in [η, 1/η]. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). So the statements above on what is open are superseded. Not part of the question and not settled: bounds of a realistic size; networks that are not endotactic. Sheet N200.

### P066-Q3: Extended Permanence Conjecture (endotactic κ-variable mass-action / power-law systems)
- Statement: In the setting of P066-Q2, is there for every stoichiometric compatibility class Σ an ε > 0 such that every trajectory starting in Σ ∩ ℝ^d_{>0} eventually satisfies ε < c_i(t) < 1/ε for all i? The same is asked for power-law systems with real exponents.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20; was PARTIALLY SOLVED: subclasses, as in P066-Q2).
- Re-check of 2026-12-20 (`catalog/recheck/H2.md`): the full statement (endotactic networks with arbitrary real complexes and measurable rates bounded above and away from 0, which covers the κ-variable and power-law versions) is claimed by M. Mislan (Zenodo DOI 10.5281/zenodo.23442568, Oct 2026; Hexagon 2610.00321v1, labelled primarily AI-generated; a Lean 4 formalization registered on 9 Oct 2026 in a public registry of machine-checked proofs) and, in a constructive quantitative form, by T. Correia (Zenodo DOI 10.5281/zenodo.25154258, 13 Dec 2026, AI-assisted, "Independent human specialist peer review remains pending"). Related: K. Hu (Zenodo DOI 10.5281/zenodo.25106402, 12 Dec 2026), persistence of bounded trajectories only. None is refereed; the refereed partial results below stand.
- Evidence:
  - Craciun–Nazarov–Pantea (2013): d = 2, including power-law systems.
  - Gopalkrishnan–Miller–Shiu (2014): strongly endotactic, all d.
  - Xu (J. Math. Biol. 92 (2026); arXiv:2409.01598v2): first-order endotactic systems.
  - For weakly reversible systems with constant rates, permanence is claimed in the unrefereed AI-generated preprint of 5 Oct 2026 (see P066-Q1). That class is neither contained in nor equal to the endotactic κ-variable class.
- Most recent confirmation of openness: Xu (Nov 2025 and Jan 2026), quoted under P066-Q2.
- Best known results now: as P066-Q2. Nothing beyond d = 2 for genuinely power-law (real-exponent) endotactic systems was found.
- Searches done (2026-12-06): as for P066-Q1 and P066-Q2.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=as P066-Q2;
  suggested angle=as P066-Q2.
- 2026-12-21: **SOLVED (preprint), also for power-law systems with arbitrary real exponents.** M. Mislan, "Endotactic permanence and quantitative recovery with vanishing reverse rates" (17 Oct 2026, version 1.0, DOI 10.5281/zenodo.23442568), Theorem 2.2 (complexes in ℝ^d_≥0), and, with a second, self-contained proof, T. Correia, "Constructive quantitative permanence, …" (13 Dec 2026, version 1.0, DOI 10.5281/zenodo.25154257), Theorem 1 (complexes in ℤ^d_≥0, explicit constants) and Proposition 6.1 (all real exponents). Both unrefereed; automated assistance disclosed by the authors. Every positive stoichiometric class contains one compact convex set that is invariant and absorbs all solutions, for all measurable rates with values in [η, 1/η] at the same time. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). The sentence above that nothing beyond d = 2 was found for real exponents was wrong: Gopalkrishnan–Miller–Shiu (2014) and Boros–Hofbauer (2020) allow real exponents. Not part of the question and not settled: bounds of a realistic size; networks that are not endotactic. Sheet N201 (condensed complete proof).

### P066-Q4: Global Attractor Conjecture (Horn 1974)
- Statement: For a mass-action system with a complex-balanced positive equilibrium, does the unique positive equilibrium of each stoichiometric compatibility class Σ attract every trajectory that starts in the relative interior of Σ?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by G. Craciun's unrefereed preprint, v3 of Sep 2026). This is borderline under the status policy; see the header. The AI-generated persistence claim of P066-Q1 would also imply it.
- Evidence:
  - Craciun, arXiv:1501.02860 v3 (23 Sep 2026). The comment says "Version 3 is a major revision that completes and clarifies the extension from the 3D and 4D cases to the general n-dimensional case". A first installment was published in SIAM J. Appl. Algebra Geom. (2019).
  - Persistence of complex-balanced (hence weakly reversible) systems implies the GAC (Siegel–MacLean; Sontag). So the Lean-formalized claim described in P066-Q1 would imply the GAC. Those preprints do not state the GAC explicitly.
- Most recent confirmation of openness:
  - Feliu, arXiv:2610.11679 (Oct 2026): "A proof of this conjecture was recently proposed in version 3 of Craciun's preprint [12], which completes the approach outlined in the 2015 version." Later in the same paper: "the recently proposed proof of the GAC by Craciun [12] or the AI-generated proofs of the persistence and permanence conjectures [32, 33], all of which still await validation by the mathematical community."
  - Feliu–Shiu survey, arXiv:2501.06354 (Jan 2025): Craciun "proposed an outline of a proof in 2015 … first installment … published [Cra19], and our community eagerly awaits the next one".
  - Xu, arXiv:2601.00176 (Jan 2026): "An arguably infamous open question is the so-called Global Attractor Conjecture (GAC)".
- Best known results now (refereed): single linkage class (Anderson 2011); stoichiometric subspace of dimension ≤ 3 (Pantea 2012); strongly endotactic networks (Gopalkrishnan–Miller–Shiu 2014).
- Searches done (2026-12-06): as for P066-Q1, plus the texts of 2501.06354, 2303.08781 (Kothari–Deshpande, J. Math. Chem. 2024: "The entire proof of the GAC has been proposed in 2015 by Craciun"), 2610.11679 and 2601.00176 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification of long claimed proofs); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** Consequence of *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 Sep 2026 (public since 6 Oct 2026, version 1, DOI 10.83295/uqxj-jw3d; unrefereed; automated assistance disclosed by the authors), Theorem 1.1 (every positive solution of a weakly reversible system with constant rates stays in a compact subset of the open orthant), since complex-balanced systems are weakly reversible, with the Lyapunov function of Horn and Jackson and LaSalle's principle (Remark 3.5 there; complete deduction on the sheet N202). Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). Craciun's v3 is not used: both readers found that for four or more species one step (Section 8, Step 2) is described but not proved there; the statement needed is true (Correia, DOI 10.5281/zenodo.25154257, Proposition 6.2). Not part of the question and not settled: the speed of convergence.

### P112-Q1: Sample complexity of worst-case trace reconstruction
- Statement: For fixed deletion probability q ∈ (0,1), what is the growth of T(n), the least number of i.i.d. traces from which every x ∈ {0,1}^n can be recovered with probability ≥ 1 − δ? In particular, is it polynomial?
- Status: PARTIALLY SOLVED; since 2026-12-21 the polynomial question is answered (no; preprint), see the last line of this block. Earlier (2026-12-06): a preprint of July 2026 brings the upper bound down to quasipolynomial, against a refereed lower bound Ω̃(n^{3/2}); polynomiality was undecided.
- Evidence:
  - Refereed:
    - Z. Chase, "New lower bounds for trace reconstruction", Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), arXiv:1905.03031: T(n) ≥ Ω̃(n^{3/2}).
    - Z. Chase, "Separating words and trace reconstruction", STOC 2021: T(n) ≤ exp(Õ(n^{1/5})).
  - Unrefereed:
    - A. Burudgunte, P. Valiant, H. Wang, "Quasipolynomial Trace Reconstruction", arXiv:2607.04073 (5 Jul 2026; no AI involvement stated): exp(p^{−7/3}(log₂ n)^c) traces suffice for retention probability p, with c an absolute constant. This is quasipolynomial for constant q.
    - AI-generated preprints (24 Sep and 5 Oct 2026) claim T(n) ≥ n^{Ω(log log n)} at every fixed q, with a Lean-formalized statement (sample complexity ≥ n^{c·log(q³ log n)} for every c < 1/(4 ln 2)). They also claim a uniform decoder using exp(O(log³ n (log log n)^6)) traces, not formalized.
  - Chen–De–Lee–Servedio, arXiv:2407.11177: local statistical-query lower bounds.
- Most recent confirmation of openness: Burudgunte–Valiant–Wang (Jul 2026): "For constant retention probability p, the best lower bound says that Ω̃(n^{3/2}) traces are necessary [Cha21a]; the best previously known upper bound is exponentially higher". Even with the AI-generated claims, n^{Ω(log log n)} ≤ T(n) ≤ exp((log n)^{O(1)}) leaves a gap.
- Best known results now:
  - Lower bound: Ω̃(n^{3/2}) (refereed).
  - Upper bound: exp(p^{−7/3}(log n)^c) (preprint; the refereed bound is exp(Õ(n^{1/5}))).
  - Claimed only in AI-generated preprints: n^{Ω(log log n)} ≤ T(n) ≤ exp(O(log³ n (log log n)^6)).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1145/3055399.3055494: W2564763601 (74 citations).
  - arXiv `(ti:"trace reconstruction" OR abs:"trace reconstruction")` restricted to 2021–2026: 48.
  - Keyword scan of the AI-preprint repository index (one family on trace reconstruction; its Lean statement file was inspected).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=closing the gap between polynomial lower bounds and a quasipolynomial upper bound; the superpolynomial lower bound is claimed only by AI-generated preprints (its formal statement looks faithful), so that part is excluded from attack;
  suggested angle=none for a short effort.
- 2026-12-21: status stays PARTIALLY SOLVED; **the polynomial question is answered: NO (preprint).** *Quantitative lower bounds for trace reconstruction*, manuscript without named human authors (24 Sep 2026, version 1, DOI 10.83295/x4x9-capg; not refereed; automated assistance disclosed), Theorem 1.1: for every fixed q ∈ (0,1), δ ∈ (0,1) and c < 1/(4 log 2), T(n) ≥ n^{c log log n} for all large n. Upper bound: Burudgunte–Valiant–Wang, arXiv:2607.04073v1 (preprint), Theorem 43: exp((1−q)^{−7/3}(log₂ n)^C) traces suffice for every q < 1. Both complete proofs were checked independently twice by this project (`catalog/recheck/deep_check_N203_A.md`, `catalog/recheck/deep_check_N203_B.md`); no gap in the lower bound, routine additions to the upper bound. The bound exp(O(log³ n (log log n)⁶)) of a second manuscript of the same family (5 Oct 2026, DOI 10.83295/argy-99np) has had one reading only and is not counted. Open: the order of growth of log T(n) between (log n)(log log n) and a power of log n.
- 2026-12-22: status stays PARTIALLY SOLVED; **a better upper bound now counts: log T(n) ≤ C_q (log n)³(log log n)⁶ for fixed q (manuscript).** *A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction*, manuscript without named human authors (5 Oct 2026, version 1, DOI 10.83295/argy-99np; not refereed; automated assistance disclosed), Theorem 1: exp(C(1−q)⁻¹(log n)³(1+log log(2n))⁶) traces suffice for every q < 1 (success probability 2/3). The complete proof was read independently twice by this project, no gap (`catalog/recheck/deep_check_N203_A.md`, Section 10; `catalog/recheck/deep_check_N203_B.md`, Part 2). The third manuscript of the family (decoding algorithm, DOI 10.83295/wutv-gb4e) has had one complete reading, no gap found; not counted. Open: the order of growth of log T(n) between (log n)(log log n) and (log n)³(log log n)⁶.
- 2026-12-22: status stays PARTIALLY SOLVED; remark of this project (verified; `targets/trace-reconstruction-worst-case/AUDIT.md`), nothing new for fixed q: for fixed n and retention probability p = 1 − q → 0 the number of traces is of the order p^{−κ(n)}, where κ(n) is the least k such that different words of length n have different k-decks; for p = n^{−a}, a > 0 fixed, it grows faster than every power of n.
- 2026-12-22: status stays PARTIALLY SOLVED; **the upper bound now counts without the factor (log log n)⁶: log T(n) ≤ C(1−q)⁻¹(log n)³ for fixed q and large n.** *Uniform quasipolynomial-time trace reconstruction*, manuscript without named human authors (5 Oct 2026, version 1, DOI 10.83295/wutv-gb4e; not refereed; automated assistance disclosed). Its proof was read completely by two readers of this project, independently, no gap (`catalog/recheck/deep_check_N203_B.md`, Section 18; `catalog/recheck/deep_check_N203_C.md`). The manuscript states the bound with the sixth power of 1+log log n; a short change of its last comparison removes it (`deep_check_N203_C.md`, Section 3). Open: the order of log T(n) between (log n)(log log n) and (log n)³.
- 2026-12-22: progress of this project on a restricted class (verified; `targets/trace-reconstruction-order/AUDIT.md`; N203 becomes partial), nothing new on T(n) for all estimators: for fixed q, large n and k ≤ log n/(100 log log n) there are two words of length n such that no [−1,1]-valued function of k letters of the trace, at arbitrary places, separates them by more than exp(−n^{1/(7k)}). For k = 2 this settles, in a strong form, a goal of Chen, De, Lee and Servedio (RANDOM 2024, LIPIcs 317, 52:1–52:24, Section 1.3).

### P117-Q1: Improved Beckner inequalities on the Hamming cube for p ∈ (1,2) \ {3/2}
- Statement: For p ∈ (1,2) \ {3/2}, does the improved Beckner inequality E M_p(f, |∇f|) ≤ M_p(Ef, 0) hold on {−1,1}^n uniformly in n? Here M_p is the Hermite-function majorant that Paata Ivanisvili and A. Volberg used in Gauss space. Equivalently, does M_p satisfy the paper's cube two-point inequality (8)?
- Status: STILL OPEN.
- Evidence:
  - On the cube only p = 3/2 is known: the paper, and Paata Ivanisvili, A. Volberg, "Poincaré inequality 3/2 on the Hamming cube", Rev. Mat. Iberoam. (2019), DOI 10.4171/rmi/1122.
  - Gauss space:
    - Paata Ivanisvili, A. Volberg, "Improving Beckner's bound via Hermite functions", Anal. PDE 10 (2017), all p ∈ (1,2).
    - Y. Hariya, arXiv:2604.12462 (Apr 2026): a different, stochastic improvement for 4/3 ≤ p < 2, with no discrete statement.
  - None of the citing works of these papers treats another p on the cube.
- Most recent confirmation of openness: no later paper restates the cube question; Hariya (2026) works only in Gauss space.
- Best known results now: cube: p = 3/2, with M(x,y) = Re(x + iy)^{3/2}; Gauss space: all p ∈ (1,2).
- Searches done (2026-12-06):
  - OpenAlex citing works of the paper W2763135263 (11 citations, 10 listed) and of P120 W2623512859 (7).
  - OpenAlex citing works of W2467125542 (6) and W2514589972 (8).
  - OpenAlex search "Beckner inequality Hamming cube": 147 (top 28 scanned).
  - OpenAlex full text `"Beckner" "Hamming cube" "Hermite functions"`: 3; `"Improving Beckner" "Hamming cube"`: 3.
  - arXiv API queries (Beckner AND cube; Bellman AND cube) failed with HTTP 429/503.
  - WebSearch "improved Beckner inequality Hamming cube all p in (1,2) discrete Hermite functions Ivanisvili Volberg 2026": 5.
  - Keyword scan of the AI-preprint repository and the AI-assisted-paper index: nothing on Beckner or Poincaré on the cube.
- Attack assessment: precision=semi (precise once M_p is fixed); tractability in a 2-day intense effort=medium; key difficulty=a two-point inequality for a transcendental special function; at p = 3/2 the dual Bellman function is a harmonic cubic, which has no analogue here;
  suggested angle=test the two-point inequality for M_p numerically at p = 4/3 and 5/4. A violation would show this route fails; robust positivity would suggest an interval-arithmetic proof.

### P117-Q2: Sharp constant in the L^p Poincaré inequality on the cube, 1 < p < 2
- Statement: For 1 < p < 2, what is the best constant κ_p with κ_p (E|f|^p − |Ef|^p)^{1/p} ≤ (E|∇f|^p)^{1/p} for all n and all real f on {−1,1}^n, and is κ_p = s_{p′} for p near 2?
- Status: STILL OPEN.
- Evidence: no work after 2018 gives new bounds for 1 < p < 2. The endpoint p = 1 (P120-Q1) is solved (two preprints of 2026; proof checked twice by this project, 2026-12-21). Durcik–Paata Ivanisvili–Roos–Xie (arXiv:2602.20462) prove the sharp L¹ inequality only for Boolean f.
- Most recent confirmation of openness: Durcik–Paata Ivanisvili–Roos–Xie (Feb 2026), for p = 1: "it is still open to determine the sharp constant in this inequality for real-valued f" (written before the solution of P120-Q1). Nothing newer for 1 < p < 2 was found.
- Best known results now: κ_p ≥ s_{p′} (Theorem 1.1 of the paper); κ_p^p = c_p ≥ (2/π)^p/2 (from T_p ≥ (2/π)^p and 2c_p ≥ T_p); κ_p is at most the Gaussian constant (CLT).
- Searches done (2026-12-06): as for P117-Q1, plus:
  - OpenAlex full text `"Lust-Piquard" "Poincare"` since 2025-06: 40 (nothing on 1 < p < 2).
  - T. Tao's table of optimization constants, entries 11a and 11b.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=there is no candidate extremizer for 1 < p < 2 (neither half-cubes nor Gaussian limits are known to be extremal);
  suggested angle=exact numerical optimization over small n to locate extremizers, then a Bellman two-point inequality.
- 2026-12-21: the status stays STILL OPEN for 1 < p < 2; p = 1 is settled (P120-Q1), and with it the lower bound of this project improves to κ_p^p = c_p ≥ (2/π)^{(4−3p)/2} for 1 < p ≤ 4/3, see the last line of P120-Q2.

### P120-Q1: Sharp L¹ Poincaré constant √(2/π) on the Hamming cube
- Statement: For every n and every f : {−1,1}^n → ℝ, is √(2/π) · E|f − Ef| ≤ E|∇f|, with |∇f| = (Σ_j ((f(x) − f(S_j x))/2)²)^{1/2}?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by a self-archived Oct 2026 preprint whose main theorems are machine-checked in Lean 4, and independently by an unrefereed AI-assisted Nov 2026 preprint). There is no refereed human-readable proof yet.
- Evidence:
  - Tomar, "The L1 Poincaré constant of the Hamming cube", preprint DOI 10.5281/zenodo.23524863 (21 Oct 2026). Proves that the optimal constant is √(π/2), i.e. the inequality above with sharp constant.
    - It comes with a public Lean 4 development (tag v3). Its README states that the main theorems use only the standard axioms and contain no `sorry`.
  - B.-X. Han, Y.-H. Wang, "Fourier positivity and sharp Poincaré inequalities on graphs", arXiv:2611.09620 (6 Nov 2026; AI tools acknowledged). An independent proof via a Beckmann-boundary relaxation and a Fourier positivity principle: "the optimal dimension-free constant in the classical L1-Poincaré inequality on the Hamming cube is √(π/2), answering a question of Ivanisvili et al."
  - T. Tao's table of optimization constants, entry 11a (fetched 2026-12-06): verified bounds √(π/2) ≤ C ≤ π/2 − 0.00013 (Paata Ivanisvili–Stone, arXiv:2407.04835). The value √(π/2) is listed as an unverified claim.
- Most recent confirmation of openness (before the claims): Durcik–Paata Ivanisvili–Roos–Xie, arXiv:2602.20462 (Feb 2026): "it is still open to determine the sharp constant in this inequality for real-valued f".
- Best known results now: claimed C = √(π/2). Verified: C ≤ π/2 − 0.00013. Preprint (no journal version found): C < π/2 (Paata Ivanisvili–D. Li–R. van Handel–A. Volberg, arXiv:1811.05584); Ben-Efraim–Lust-Piquard give C ≤ π/2.
- Searches done (2026-12-06):
  - OpenAlex search "sharp L1 Poincare inequality Hamming cube": 32 (found both preprints).
  - OpenAlex citing works of P120 (7) and P117 (11).
  - T. Tao's table (entries 11a, 11b).
  - Texts of 1811.05584, 2602.20462 and 2611.09620 read; README and theorem files of the Lean repository checked.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** First public proof: T. S. Tomar (October 2026, DOI 10.5281/zenodo.23524863), Theorem 1.1; independent proof of a stronger inequality: Han–Wang, arXiv:2611.09620v1 (6 Nov 2026), Corollary 6.1 with q = 2. Both unrefereed; automated assistance disclosed by the authors. E|f − Ef| ≤ √(π/2) E|∇f| for all n and all real f, sharp. Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`); the status does not rest on the public formalization, which was rebuilt in the second check. Condensed proof on the sheet N206. Not part of the question, and open: complex-valued f.

### P120-Q2: Best constants c_p, T_p in the L^p Poincaré/Sobolev inequalities on the cube, 1 ≤ p < 2
- Statement: For 1 ≤ p < 2, what are the optimal dimension-free constants c_p and T_p in c_p (E|f|^p − |Ef|^p) ≤ E|∇f|^p and T_p E|f − Ef|^p ≤ E|∇f|^p, over all n and all real f on {−1,1}^n?
- Status: PARTIALLY SOLVED. The endpoint p = 1 is solved (P120-Q1; two preprints of 2026, proof checked twice by this project, 2026-12-21); the earlier improvements of the classical bound at p = 1 are preprints as well (arXiv:1811.05584, arXiv:2407.04835; no journal version found on arXiv or Crossref, 2026-12-07); nothing new for 1 < p < 2.
- Evidence:
  - p = 1: T_1 = c_1 = √(2/π) (P120-Q1: Tomar, October 2026; Han–Wang, arXiv:2611.09620; preprints). Before: the L¹ constant is < π/2, i.e. T_1 > 2/π (arXiv:1811.05584; preprint, no journal version found).
  - 1 < p < 2: no new bounds were found.
- Most recent confirmation of openness: as P117-Q2.
- Best known results now: T_p ≥ c_p ≥ s_{p′}^p; T_p ≥ (2/π)^p; 2c_p ≥ T_p; for p = 1: c_1 = T_1 = √(2/π).
- Searches done (2026-12-06): as for P117-Q1, P117-Q2 and P120-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=as P117-Q2;
  suggested angle=test whether the Beckmann-boundary and Fourier-positivity method of Han–Wang (arXiv:2611.09620) extends from p = 1 to p ∈ (1,2).
- 2026-12-21: the status stays PARTIALLY SOLVED; p = 1 is settled (P120-Q1). Corollary, derived by two readers of this project (sheet N207, now item (5), with a complete proof since 2026-12-22): c_p, T_p ≥ (2/π)^{(4−3p)/2} for 1 < p ≤ 4/3, so c_p and T_p tend to √(2/π) as p → 1. It combines the bound ‖∇Δ^{−1}(g − Eg)‖_∞ ≤ √(π/2)‖g‖_∞ of Tomar and of Han–Wang with the quartic inequality of this project (N207, item (2), q = 4). Open: c_p and T_p for 1 < p < 4/3.
- 2026-12-22: the status stays PARTIALLY SOLVED. The bound (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1 for 1 ≤ p ≤ 4/3 now has a complete proof in this project (sheet N207, item (5), `targets/poincare-cube-lp-2/AUDIT.md`; hostile audit and blind reconstruction passed); it no longer rests on the two preprints. Exact values: √(2/π) at p = 1, and 1 for 4/3 ≤ p ≤ 2. Open: c_p and T_p for every p with 1 < p < 4/3. A search on 2026-12-22 found nothing new for 1 < p < 4/3.

### P120-Q3: Discrete surface-measure constant σ(p) (is σ(1) = 1?)
- Statement: Let σ(p) = inf E w_A^{p/2} over n and balanced A ⊂ {−1,1}^n (|A| = 2^{n−1}), where w_A(x) is the number of boundary edges of A at x. Is σ(1) = 1, i.e. E√(w_A) ≥ 1, and what is σ(p) for 1 ≤ p < 2?
- Status: SOLVED (preprint; affirmative: σ(p) = 1 for all p ≥ 1). The proof is an unrefereed, computer-assisted Feb 2026 preprint by established researchers. It states no AI involvement and nobody disputes it. The refereed predecessor gives σ(p) = 1 for p ≥ 1.00114 and its revised version points to the full result.
- Evidence:
  - P. Durcik, Paata Ivanisvili, J. Roos, X. Xie, "Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent", arXiv:2602.20462 (24 Feb 2026; computer-assisted with interval arithmetic; verification code public).
    - Theorem 1.1: E√(h_A) ≥ |A| √(log₂(1/|A|)) for |A| ≤ 1/2.
    - Consequence (1.4): E√(s_f) ≥ 1 for balanced Boolean f, which is exactly σ(1) = 1 (s_f = w_A).
    - Conflict of interest: the curator of this collection is a co-author of this preprint, of its refereed predecessor and of the source. Therefore two other readers of this project read the complete proof independently and redid all computations with their own programs (2026-12-22, `catalog/recheck/deep_check_N208_A.md`, `catalog/recheck/deep_check_N208_B.md`): the theorem is correct after additions of one line each. Two co-authors have published machine-checked formal proofs of Theorem 1.1 (November 2026); the two readings do not use them. The one of X. Xie was compiled here without error, and its statement is Theorem 1.1.
    - Independent later proofs of stronger inequalities by other authors (December 2026; unrefereed, computer-assisted, not checked by us): A. Javanmard, V. Mirrokni, D. P. Woodruff, arXiv:2612.11578v2, Theorem 1.1; J. Chen, S. Watanabe, L. Yu, arXiv:2612.13118v1, Theorem 1; Vu Khac Ky, arXiv:2612.22557v1, Theorem 1.1. The first two prove E[√(T_ρ g) + √(1 − T_ρ g)] ≥ √((1−ρ)/2) + √((1+ρ)/2) for balanced g: {−1,1}^n → {0,1}. With p = (1−ρ)/2 → 0 and n fixed, the left side is 1 + √p·E√(w_A) + O(p) for A = {g = 1}, and the right side is 1 + √p + O(p); so E√(w_A) ≥ 1.
  - Refereed: P. Durcik, Paata Ivanisvili, J. Roos, "Sharp isoperimetric inequalities on the Hamming cube near the critical exponent", Adv. Math. (2026), DOI 10.1016/j.aim.2026.111264, arXiv:2407.12674. Proves E h_A^β ≥ |A|(log₂(1/|A|))^β for β ≥ 0.50057, hence σ(p) = 1 for p ≥ 1.00114.
    - Its revised arXiv version (v2, Sep 2026, Remark 1.2) states that the full range β ≥ 0.5 is proved in the follow-up paper above.
  - Earlier: β ≥ log₂(3/2) ≈ 0.585 (Kahn–Park, Proc. Amer. Math. Soc. 148 (2020)); for half-size sets, β ≥ 0.53 (Beltran–Paata Ivanisvili–Madrid, Trans. Amer. Math. Soc. 2026, DOI 10.1090/tran/9743).
  - T. Tao's table of optimization constants, entry 11b (fetched 2026-12-06): it lists 0.50057 as the "current best published" bound and says the Feb 2026 preprint "solves the problem by establishing β=0.5". This sentence was added there by the curator of this collection himself (public commit of 25 February 2026), so it is no independent support.
- Most recent confirmation of openness: not applicable.
- Best known results now: σ(p) = 1 for all p ≥ 1 (preprint; refereed for p ≥ 1.00114); σ(p) = 0 for p < 1 (Hamming balls).
- Searches done (2026-12-06): OpenAlex citing works of P120 (7); texts of 2407.12674v2 and 2602.20462 read; T. Tao's table (entry 11b).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### P120-Q4: Is the two-point Bellman condition necessary for gradient inequalities on the cube?
- Statement: If E Õ(f, |∇f|) ≤ F(Ef) holds for all n and all real f on {−1,1}^n, must there be M ≥ Õ with M(·,0) ≤ F satisfying 2M(x,y) ≥ M(x+a, √(a²+(y+b)²)) + M(x−a, √(a²+(y−b)²)) for all x, a, b and y ≥ 0?
- Status: STILL OPEN.
- Evidence: no paper addresses necessity.
- Most recent confirmation of openness: none (the question has not been restated).
- Best known results now: sufficiency (the paper); for dyadic square functions the analogous conditions are necessary and sufficient (the paper's (24)–(25) and (27)).
- Searches done (2026-12-06):
  - OpenAlex full text `"Hamming cube" "two-point inequality" "necessary and sufficient"`: 1 (Paata Ivanisvili–Russell, Anal. PDE 2023, unrelated).
  - OpenAlex full text `"Hamming cube" "Bellman function" "necessary"` since 2018: 9 (none relevant).
  - Citing works of P117 and P120 (11 and 7).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=cube gradient inequalities lack the concatenation (dyadic) structure that makes Bellman functions necessary;
  suggested angle=look for a counterexample: a valid cube inequality (Õ, F) proved by other means (e.g. Talagrand-type isoperimetry) whose least two-point supersolution exceeds F.

### P121-Q1: Exponentially many maximal self-avoiding paths (non-directed case)
- Statement: For i.i.d. weights with values in a finite set Θ on ℤ^d (d ≥ 2), is there δ > 0 such that, for all large n, the number of weight-maximizing self-avoiding paths of length n from 0 is at most 2^{δn} with probability at most e^{−δn} (and similarly point to point)?
- Status: STILL OPEN.
- Evidence:
  - None of the 6 citing works of Duminil-Copin–Kesten–Nazarov–Peres–Sidoravicius (Ann. Probab. 48 (2020)) treats self-avoiding or undirected maximal paths. They include Benjamini–Tzalik arXiv:2311.10014, Fukushima–Junk (PTRF 2022), a survey and theses.
  - Closest analogue (first-passage percolation, minimization, no length constraint): S. Nakajima, "On properties of optimal paths in first-passage percolation", J. Stat. Phys. (2019), arXiv:1709.03647. "The number of optimal paths has an exponential growth if the distribution has an atom", proved by the van den Berg–Kesten resampling argument. See also Y. Zhang, arXiv:1905.12819.
- Most recent confirmation of openness: none since DKNPS (2020).
- Best known results now: directed last-passage percolation with finite Θ (DKNPS Theorems 1–2); first-passage percolation with atoms (Nakajima).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1214/19-AOP1419: W2783902639 (6 citations).
  - OpenAlex search "Properties of optimal paths in first passage percolation Nakajima": 138; citing works of Nakajima (W2755401333): 7.
  - OpenAlex search "number of maximal paths greedy lattice paths self-avoiding last passage percolation exponentially many": 50 (top 14 scanned).
  - WebSearch "number of maximal paths last-passage percolation exponentially many geodesics atomic weights unbounded OR countable OR self-avoiding … extension": 5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=local re-routings must preserve self-avoidance and the fixed length n, and maximal self-avoiding paths have no monotone (directed) structure;
  suggested angle=Nakajima-type resampling: show that a maximal path meets linearly many "switchable" local patterns (e.g. 2×2 squares with suitable weights) where an equal-length, equal-weight detour exists.
- 2026-12-22: literature status unchanged (STILL OPEN). Partial results of this project, hostile audits and blind reconstructions passed (sheet N210, Theorems 1–3; `targets/saw-maximal-paths-2/AUDIT.md`): in the plane the statement holds, with $2^{\delta n}$ paths and probability $1-e^{-\delta n}$, for every finite law with $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^2)$ (for example the fair coin; every maximal path can then be changed in linearly many disjoint squares) and for every finite law with $\mathbb P(\omega_0=\max)\ge1-q_0$, $q_0>0$ absolute, very small, not computed. For $d\ge3$ and $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^d)$ it follows from a deterministic re-linking statement for cubes, which is proved only for $d=2$. Open: the plane with $p_c^{\rm site}(\mathbb Z^2)\le\mathbb P(\omega_0=\max)<1-q_0$; every non-constant law in $d\ge3$; the point-to-point version. Searches of 22 December 2026 (36 arXiv queries, Crossref, OpenAlex, web): no paper on the number of maximal self-avoiding paths of fixed length; the source still has 6 citing works.
- 2026-12-22 (second entry): literature status unchanged (STILL OPEN). New partial result of this project, hostile audit and blind reconstruction passed (sheet N210, Theorems 1 and 4; `targets/saw-maximal-paths-2/AUDIT.md`, part 3): in the plane the statement holds for every finite law with $\mathbb P(\omega_0=\max)\ne p_c^{\rm site}(\mathbb Z^2)$. In particular, for site percolation with $p_c^{\rm site}(\mathbb Z^2)<p<1$ the number $N_n$ of open self-avoiding paths with $n$ sites from $0$ satisfies $\mathbb P(1\le N_n\le2^{\delta n})\le e^{-\delta n}$ for large $n$. This replaces the range $\mathbb P(\omega_0=\max)\ge1-q_0$ in the entry above. Open: the plane with $\mathbb P(\omega_0=\max)=p_c^{\rm site}(\mathbb Z^2)$; every non-constant law in $d\ge3$; the point-to-point version.

### P121-Q2: Countable value sets and unbounded weights
- Statement: Do DKNPS's results (exponentially many maximal directed paths with probability ≥ 1 − e^{−δn}) extend to i.i.d. weights with countably many values, and to unbounded atomic weights under moment conditions?
- Status: STILL OPEN.
- Evidence: none (same searches as P121-Q1).
- Most recent confirmation of openness: none since DKNPS (2020).
- Best known results now: finite Θ (DKNPS); for continuous distributions the maximizer is a.s. unique, so some atomic structure is necessary.
- Searches done (2026-12-06): as for P121-Q1.
- Attack assessment: precision=semi (the moment conditions are unspecified); tractability in a 2-day intense effort=medium; key difficulty=the DKNPS argument uses finiteness of Θ (a uniform gap between attainable weight differences and bounded influence of a single site);
  suggested angle=truncation: weights lie in a finite set except at sparse large sites, whose effect on maximal paths is controlled by greedy-lattice-animal bounds (Cox–Gandolfi–Griffin–Kesten; Martin), so that DKNPS's local modifications run away from them.

### P125-Q1: Weissler's conjecture on the Hamming cube (complex hypercontractivity, p < q)
- Statement: For 1 ≤ p ≤ q < ∞ and z ∈ ℂ, is T_z (multiplying the degree-k Walsh part by z^k) a contraction L^p → L^q on {−1,1}^n for all n iff |p − 2 − z²(q − 2)| ≤ p − |z|²q? The open cases were 2 < p < q < 3 and 3/2 < p < q < 2.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted 2026 preprint of Yi C. Huang and Paata Ivanisvili, a co-author of the paper). The authors state: "All mathematical arguments and proofs in the final manuscript were checked and written by the authors."
- Evidence: Yi C. Huang and Paata Ivanisvili, "The missing two-point inequality in Weissler's conjecture", arXiv:2607.19769 (v1 22 Jul 2026, v2 18 Sep 2026; AI tools acknowledged). From the abstract: "We prove the remaining strict off-diagonal cases through the corresponding two-point inequality. Our argument gives a self-contained proof for every 2 < p ≤ q < ∞ and, by duality, for every 1 < p ≤ q < 2". The proof is a flow argument. Related: Wu, arXiv:2611.00835 (the case p > q); Paata Ivanisvili–Kalantzopoulos (Proc. Amer. Math. Soc. 2026, Gaussian setting).
- Most recent confirmation of openness (before the claim): the paper (IMRN 2022) and the 2026 abstract: "remained open in the ranges 2 < p ≤ q < 3 and 3/2 < p ≤ q < 2".
- Best known results now: claimed complete. Refereed: everything except the two open ranges (Bonami, Beckner, Weissler 1979; the diagonal p = q in the paper).
- Searches done (2026-12-06):
  - OpenAlex citing works of W2965016153 (15).
  - OpenAlex search "heat smoothing conjecture Hamming cube": 254 (top 24 scanned).
  - arXiv abstract page of 2607.19769 (versions; no journal reference).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (checking the short flow argument would be quick); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** Huang–Ivanisvili, "The missing two-point inequality in Weissler's conjecture", arXiv:2607.19769v2 (18 Sep 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1 (2 < p ≤ q < ∞) and Step 5 (1 < p ≤ q < 2); with Weissler 1979, Theorem 2′ (p ≤ 2 ≤ q), and the trivial case p = 1 this is the full conjecture. Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N212; `catalog/recheck/second_check_N212.md`). Conflict of interest recorded: the curator is a co-author of the preprint; both checks were made by other readers.

### P125-Q2: Heat smoothing conjecture (Mendel–Naor), real-valued case
- Statement: For each p ∈ (1,∞), are there c, C > 0 such that ‖e^{−tΔ}f‖_p ≤ C e^{−cdt}‖f‖_p for all t ≥ 0, all n ≥ d and all real f on {−1,1}^n with Walsh spectrum in {|S| ≥ d}?
- Status: PARTIALLY SOLVED (preprints), since 2026-12-21; see the line of 2026-12-21 at the end of this block. Earlier: UNCLEAR (re-check of 2026-12-20), STILL OPEN (2026-12-06).
- Re-check of 2026-12-20 (`catalog/recheck/H2.md`): S. Heilman, P. Ivanisvili, "Markov–Bernstein inequalities and heat smoothing below L²" (note of 18 Nov 2026; its abstract states that the proofs were produced by AI; no arXiv version or DOI) claims failure for 1 < p < 2 in Gauss space and on the cube. A Hexagon preprint, 2612.03357v2 (17 Dec 2026; primarily AI-generated, no part checked by a human; machine-checked formalization), claims ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p with λ = (p−1)d/(256p²L(d)²), L(d) = 1 + ⌊log₂ d⌋, for 2 ≤ p < ∞. Both are unrefereed, so the problem is UNCLEAR and is not attacked further.
- Evidence:
  - K. Domelevo, P. Durcik, V. Fragkiadaki, O. Klein, D. Oliveira e Silva, L. Slavíková, B. Wróbel, "Dimension-free estimates for low degree functions on the Hamming cube", Studia Math. (2025), arXiv:2401.07699v2, Proposition 1.8.
    - ‖e^{−tΔ}f‖_p ≤ exp(−c(p,ε)td)‖f‖_2^{1−θ}‖f‖_{p_ε}^θ; in particular ‖e^{−tΔ}f‖_p ≤ e^{−ctd}‖f‖_{p+ε} for p ≥ 2.
    - They write that this "establishes a weaker version of the heat smoothing conjecture".
  - A. Volberg, "Tail spaces estimates on Hamming cube and Bernstein–Markov inequality", J. Math. Anal. Appl. (2023), arXiv:2208.00472: a result that "falls a bit short of the conjecture".
  - H. Zhang, Proc. Amer. Math. Soc. 151 (2023), arXiv:2205.12833: "the scalar case still remains open".
- Most recent confirmation of openness: DDFKOSW (Studia Math. 2025), as quoted. The heat-smoothing problems of the AIM problem list (2.1, 2.2) are still marked open.
- Best known results now:
  - The paper's Corollary 1.1: exponents t^{1/(2−α_p)} and d^{2−α_p}, with α_p = 1 + (2/π) arctan(|p−2|/(2√(p−1))) ∈ [1,2).
  - Meyer: ‖Δf‖_p ≥ C_p d^{1/2}‖f‖_p for p ≥ 2.
  - Exponential decay with a loss of integrability (DDFKOSW).
- Searches done (2026-12-06):
  - OpenAlex citing works of W2965016153 (15).
  - OpenAlex search "heat smoothing conjecture Hamming cube": 254 (top 24 scanned); full text `"heat smoothing conjecture"`: 6.
  - WebSearch `"heat smoothing conjecture" Mendel Naor Hamming cube solved OR resolved OR proof 2026`: 5.
  - Texts of 2401.07699 and 2208.00472 read.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=dimension-free L^p control of the heat semigroup on tail spaces, i.e. a d-linear Bernstein–Markov inequality for scalar functions; the paper's diagonal complex-hypercontractivity route only gives exponent 2 − α_p;
  suggested angle=feed the off-diagonal Weissler region (P125-Q1, p < q; proved in a preprint of 2026, see there) into the paper's sector argument, and see how much the exponent improves.
- 2026-12-21: **PARTIALLY SOLVED (preprints).** For 1 < p < 2 the conjecture is false, also in its weak form: Heilman–Ivanisvili, "Markov–Bernstein inequalities and heat smoothing below L²" (note of 18 Nov 2026, no arXiv version; unrefereed; automated assistance disclosed by the authors), Theorems 1 and 2: the supremum of ‖e^{−(u/d)Δ}f‖_p/‖f‖_p over all n ≥ d ≥ 1 and real f in the d-tail is 1 for every u > 0, and inf ‖Δf‖_p/(d‖f‖_p) = 0. For p ≥ 2: ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p with λ = ((p−1)/(256p²))·d/(1+⌊log₂ d⌋)² (Cortooms, Hexagon preprint 2612.03357v2, Theorem 1; unrefereed; automated assistance disclosed by the author). Both proofs checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N213; `catalog/recheck/second_check_N213.md`). Conflict of interest recorded: the curator is a co-author of the note. Still open: the conjecture for every p > 2 (the factor (log d)²); for 1 < p < 2 the best power of d and the levels d ≥ θn. For each fixed p the weak form, the form with C = 1 and the conjecture are equivalent (tensor powers).
- 2026-12-22 (04:16 PT): **partial result of this project for p > 2** (sheet N213, item (vii); hostile audit and blind reconstruction VALID, `targets/heat-smoothing-p-above-2/AUDIT.md`): for every p > 2 the conjecture follows from one inequality for nonnegative functions, which is open; the weak form holds for all tail functions whose modulus is a product of functions of one variable, with arbitrary signs; an equivalent approximation property for powers of functions of low degree; the tail spaces are not K-closed in (L², L^∞) uniformly in d. Literature status unchanged: PARTIALLY SOLVED; seven arXiv listings of 2026-12-22 gave nothing new on the conjecture. Added to the sheet: for {−1,0,1}-valued functions the conjecture is known for every d (Heilman–Mossel–Oleszkiewicz, Theorem 1.3). Open: the conjecture for every p > 2; for 1 < p < 2 as above.
- 2026-12-22 (07:15 PT): **further partial results of this project for p > 2** (sheet N213, items (vii)(e) and (viii); hostile audits and blind reconstructions VALID, `targets/heat-smoothing-p4/AUDIT.md`). (1) On the cube the conjecture for p is equivalent to a norming form: sgn(g)|g|^{2/p}, deg g ≤ k, has L^p distance at least c‖g‖₂^{2/p} from the tail functions of level D ≥ max(1, Ck). (2) Gauss space, all dimensions m (open for p > 2, m ≥ 2; follows from the cube): the analogue is equivalent to a comparison with one variable at a slower time; at the same time t this comparison is false on windows [d, D] of Hermite degrees for every p > 2 (exact example for p = 4, [4,6], m = 2). (3) p = 4: a criterion that does not depend on m, and exact certificates for E f³Lf ≥ λE f⁴ in all dimensions for eight windows, with λ ≥ 0.81d. The best constants depend on the dimension. Nothing follows for tails without an upper bound for the degree, and nothing for the cube. Literature status unchanged: PARTIALLY SOLVED; sixteen arXiv listings and web searches of 2026-12-22 gave nothing new on the conjecture. Open: the conjecture for every p > 2, also in Gauss space for m ≥ 2; for 1 < p < 2 as above.

### P131-Q1: Uniqueness of global solutions (one force, one solution) in weak disorder
- Statement: For ∂_tΦ + ½|∇Φ|² = ½ΔΦ − ξ^ω(x,t) (Z = e^{−Φ} solving the stochastic heat equation) with stationary forcing in weak disorder: is there, for each slope b, almost surely a unique (up to constants) global solution with ⟨∇Φ⟩ = b, attracting all solutions started from b·x + Ψ(x) with Ψ of sublinear growth?
- Status: PARTIALLY SOLVED (semi-discrete model, slope b = 0, small β).
- Evidence:
  - T. Hurth, K. Khanin, B. Navarro Lameda, "On global solutions to the semidiscrete stochastic heat equation", arXiv:2605.23222 (22 May 2026, unrefereed). Setting: ∂_t u = Δu + βuẆ on ℤ^d, d ≥ 3, small β, independent Wiener processes.
    - Ratios u(y,t)/u(0,t) converge in probability for all initial data of subexponential growth.
    - Time-stationary global solutions with subexponential growth are unique up to rescaling.
  - Earlier results: Kifer (1997) extended Sinai's diffusive-scale factorization to the continuous setting; in d = 1, uniqueness is known by different methods (Bakhtin–Cator–Khanin, Bakhtin–Li).
- Most recent confirmation of openness: HKNL (May 2026): "At present there are only few mathematical results supporting this conjecture." Also: "We certainly believe that our results and methods can be extended to the continuous-space setting, and plan to address this problem in the future. … we also consider only the case b = 0. Extension to all b ∈ ℝ^d is relatively straightforward and also will be done in the future."
- Best known results now: semi-discrete, b = 0, small β, Gaussian noise white in time. Open: continuous space (random Hamilton–Jacobi), b ≠ 0, the whole weak-disorder phase, non-Gaussian forcing.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1007/s10955-023-03172-w: W3186795253 (3 citations: arXiv:2605.09377, 2605.23222, 2611.02998).
  - OpenAlex search "global solutions stochastic heat equation weak disorder uniqueness … Khanin": 17.
  - Texts of 2605.23222 and 2605.09377 read.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=continuous-space factorization (P131-Q2) is the missing ingredient;
  suggested angle=the b ≠ 0 case in the semi-discrete model via a Girsanov tilt of the walk (the authors call it relatively straightforward).
- 2026-12-21: **partial result of this project** (sheet N214; hostile audit and blind reconstruction VALID, `targets/polymer-uniqueness-weak-disorder/AUDIT.md`): the conjecture in full for small coupling when the forcing is Gaussian, white in time and mollified in space by a bounded kernel of compact support, d ≥ 3: almost surely, for all b at once and for every fixed realization, one global solution up to constants, anticipating solutions included; almost sure attraction for data given at time −T, T → ∞; as t → ∞ in probability, and almost surely for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1, β small depending on σ. Earlier result of this project (`targets/global-solutions-she/AUDIT.md`): the whole L² region, each fixed b, in probability. Literature status unchanged: PARTIALLY SOLVED. Added from the second literature sweep: B. Navarro Lameda, Ph.D. thesis, University of Toronto, June 2020, https://hdl.handle.net/1807/101338, Theorems 1.6–1.9 (the results of arXiv:2605.23222 and 2605.09377 in an earlier version). Open: forcing correlated in time or not Gaussian; larger coupling for a fixed realization; ℤ^d with b ≠ 0.
- 2026-12-22 (01:49 PT): **solved by this project for Gaussian forcing that is white in time** (sheet N214; hostile audits and two blind reconstructions VALID, `targets/polymer-uniqueness-weak-disorder/AUDIT.md`). (a) The equation on ℝ^d, d ≥ 3, forcing mollified in space by a bounded kernel φ ≥ 0 of compact support, every β below the critical value β_c of weak disorder; (b) the parabolic Anderson model on ℤ^d with independent Brownian motions in the whole L² region. Almost surely, for all b at once and for every fixed realization, there is exactly one global solution up to constants, anticipating solutions included; every positive global solution of the stochastic heat equation is a unique mixture of these; almost sure attraction for data given at time −T, T → ∞; as t → ∞ in probability, and almost surely for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1, with one β for all σ. The same for Poissonian kicks in the L² region. This supersedes the line of 2026-12-21 above. Literature status unchanged: PARTIALLY SOLVED; no further literature on global solutions was found up to 2026-12-22. Open: forcing that is correlated in time (the general form, Bakhtin–Khanin 2018, Conjecture 1), β = β_c, the parabolic Anderson model outside the L² region, other forcing that is not Gaussian.
- 2026-12-22 (03:10 PT): credits on sheet N214; status unchanged. Z. He, both unrefereed and not checked: "Critical power tails of the continuum directed polymer in weak disorder" (10 December 2026, DOI 10.5281/zenodo.25031968, record removed; text WRS-P005435): P(Z_∞ > u) of order u^{−p*} for all β < β_c in continuous space; "A common-noise Martin representation …" (20 December 2026, WRS-P011387): conditional answer to Chen's Conjecture 1.16.

### P131-Q2: Factorization formula in the fully continuous setting
- Statement: For Brownian polymers in a space-time random field on ℝ^d × ℝ (d ≥ 3, weak disorder, fast-decaying correlations), is Z_{x,s}^{y,t} = p_{t−s}(y−x)(Z_{x,s}^∞ Z_{−∞}^{y,t} + δ) with δ → 0 (in L¹, at a polynomial rate) uniformly for ‖x − y‖ < (t−s)^σ, for every σ < 1?
- Status: PARTIALLY SOLVED (corrected 2026-12-08). The semi-discrete analogue is proved (HKNL 2026); for the continuous model with white-in-time mollified Gaussian noise (d ≥ 3, whole L² region), Cosco–Nakajima–Nakashima (Stochastic Process. Appl. 2022, arXiv:2005.12689, Thm B.1, Rem. B.2) give the factorization with a rate for |x−y| ≤ (t−s)^σ, σ < 3/4 (found by the project's hostile audit of `targets/continuous-factorization/`); an earlier version of this block said "continuous only at diffusive scale". A December 2026 preprint (Shmalo) treats the Poisson environment without rates.
- Evidence:
  - Hurth–Khanin–Navarro Lameda, "A factorization formula for the partition function in the semi-discrete parabolic Anderson model", arXiv:2605.09377 (10 May 2026). Continuous-time walk on ℤ^d, d ≥ 3, Wiener potentials, high temperature: the factorization is "valid up to any sub-ballistic scale".
  - Fully continuous: only the diffusive scale (Kifer 1997).
  - S. Junk, H. Lacoin, arXiv:2611.02998 (Nov 2026): a discrete local limit theorem in the full weak-disorder phase, at diffusive scale.
- Most recent confirmation of openness: HKNL, arXiv:2605.23222 (May 2026): "We certainly believe that our results and methods can be extended to the continuous-space setting, and plan to address this problem in the future."
- Best known results now: discrete space-time (the paper) and semi-discrete (HKNL 2026) up to sub-ballistic scales; continuous only at diffusive scale.
- Searches done (2026-12-06): as for P131-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=Brownian paths interact with a continuum of environment, so the discrete chaos/LLT estimates must be replaced by heat-kernel estimates for mollified noise;
  suggested angle=adapt HKNL's passage from discrete to continuous time to continuous space: discretize space at unit scale and control the error with mollifier and heat-kernel estimates.
- 2026-12-21 (23:38 PT): PARTIALLY SOLVED (the status line above is that of 2026-12-06). Added to the known results: V. Vargas, Ann. Inst. H. Poincaré Probab. Statist. 42 (2006), 521–534, Theorem 2.9 (Brownian polymers in a Poisson environment, diffusive scale, no rate, L² region), which with shear invariance gives |y−x| = o(t−s) without a rate; Cosco–Nakajima–Nakashima 2022, Theorem B.1 (Gaussian noise white in time, σ < 3/4, with a rate). This project: rates for every σ < 1 in the whole L² region for the Gaussian noise and now also for the Poisson environment (sheet N215). Open: fields correlated in time, other non-Gaussian fields, weak disorder outside the L² region.
- 2026-12-22 (01:49 PT): literature status unchanged: PARTIALLY SOLVED. New result of this project (sheet N215; `targets/polymer-uniqueness-weak-disorder/AUDIT.md`): for the Gaussian noise that is white in time and every β below the critical value β_c the factorization holds in L¹ with a polynomial rate at all endpoints, if the two infinite limits are replaced by partition functions with the velocity (y−x)/(t−s) on time windows of length √(t−s); with the two infinite limits, δ → 0 in probability for |x−y| ≤ (t−s)^σ, σ < 1. So in this form the last open item of the line above is answered for this noise, except at β = β_c. (In L¹ with the two infinite limits nothing is claimed outside the L² region.) Open: fields correlated in time, other non-Gaussian fields, β = β_c. For the Poisson environment outside the L² region an unrefereed preprint (Shmalo, December 2026) claims a version without a rate, with finite time windows, and that the L¹ form with the two infinite limits fails at some points of weak disorder.
- 2026-12-22 (03:32 PT): literature status unchanged: PARTIALLY SOLVED. New results of this project (sheet N215; `targets/factorization-coloured-noise/AUDIT.md`; both checks passed): for small β and every σ < 1 the factorization holds in L¹ with a polynomial rate for stationary fields that are correlated in time, in three classes: finite range in time (any law with an exponential moment), Gaussian with exponential decay in time, functionals of a space-time noise with exponential decay in time; the decay in space has to be faster than |x|^{−2}. The mean ⟨Z^{y,t}_{x,s}⟩ has to replace p_{t−s}(y−x), and the range is |y−x−m(t−s)| ≤ (t−s)^σ, m = 0 under x → −x or t → −t. So "Open: fields correlated in time" and "other non-Gaussian fields" in the lines above are answered for small β in these classes, and this project counts the question as printed as solved. Also new: for the Gaussian noise that is white in time and β strictly between the L² threshold and β_c the L¹ form with the two infinite limits is false (`targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md`, second reading VALID); the same holds for the lattice model of the source. Related remark in the literature, without proof: Hurth–Khanin–Navarro Lameda, arXiv:2605.23222, remark 3 after Theorem 3 (whiteness in time is a technical condition). Open: for fields correlated in time all β in the L² region, abstract mixing conditions in time, decay in time like a power; β = β_{L²} and β = β_c for the Gaussian noise.

### P131-Q3: Tails of Φ = −ln Z^∞ and growth of the moments of Z^∞
- Statement: In weak disorder (d ≥ 3, small β, compactly supported i.i.d. ξ), with Z = Z_{0,0}^∞ and Φ = −ln Z: does the density of Φ decay like exp(−c u^{1+d/2}) at −u and like exp(−c u^{1+d}) at +u, with ln⟨Z^l⟩ ≍ l^{1+2/d} as l → ∞?
- Status: PARTIALLY SOLVED. The left-tail/moment part is false; the right tail is open.
- Evidence: S. Junk, H. Lacoin, "The tail distribution of the partition function for directed polymer in the weak disorder phase", Comm. Math. Phys. 406 (2025), Paper No. 48, DOI 10.1007/s00220-025-05246-0, arXiv:2405.04335.
  - Theorem 2.1: throughout weak disorder, for environments with exponential moments (bounded ones included), P(W_∞ > u) ≍ u^{−p*(β)}, with p*(β) ∈ [1 + 2/d, ∞) (Corollary 2.8).
  - Hence ⟨Z^l⟩ = ∞ for l > p*(β), and P(Φ < −u) ≍ e^{−p*(β)u} is exponential, not exp(−c u^{1+d/2}). The paper's guess "only finitely many moments" for Gaussian ξ in fact holds for every such environment.
- Most recent confirmation of openness (right tail): no paper addresses the exp(−c u^{1+d}) right-tail prediction. HKNL (arXiv:2605.23222, Theorem 5) use only the Gaussian bound P(Z < e^{−u}) < c e^{−u²/c}, and mention general lower-tail estimates of Junk–Lacoin.
- Best known results now:
  - Left tail: an exact power law for Z with exponent p*(β), whose value is unknown except for special β.
  - Right tail: P(Φ > u) ≤ C e^{−u²/C} (Carmona–Hu 2002 type concentration; HKNL Theorem 5 in the semi-discrete case).
  - Heuristic lower bound exp(−C u^{1+d}): set the environment to its minimum on a space-time box of side ≍ u. Escaping a distance L in time s costs ≈ e^{−L²/2s}, so the polymer loses ≍ u.
- Searches done (2026-12-06):
  - OpenAlex citing works of W3186795253 (3).
  - OpenAlex search "Junk directed polymers weak disorder partition function tail moments": 53.
  - Texts of 2405.04335 (Theorem 2.1, Corollary 2.8) and 2605.23222 (Theorem 5) read.
- Attack assessment: precision=semi (log-scale statement, constants unspecified); tractability in a 2-day intense effort=medium for the lower bound, low for the upper bound; key difficulty=an upper bound exp(−c u^{1+d}) needs a lower-tail large-deviation estimate far beyond Talagrand-type concentration;
  suggested angle=prove P(Φ > u) ≥ exp(−C u^{1+d}) rigorously. Use the box construction and control the downstream partition functions at the ≍ u^{d+1} exit points by their power-law tails. Then try a multi-scale bad-box upper bound.
- 2026-12-22 (03:10 PT): credit on sheet N216; status unchanged. Z. He, "Critical power tails of the continuum directed polymer in weak disorder" (10 December 2026, DOI 10.5281/zenodo.25031968, record removed; text WRS-P005435; unrefereed, not checked): the power law of Junk and Lacoin for P(Z_∞ > u) in the continuum model. It concerns the left tail of Φ; nothing on P(Φ > u).

### P142-Q1: Monotonicity in p of the ε-consensus time (absolute constant)
- Statement: Is there an absolute constant C with E[τ_{p2}(ε)] ≤ C E[τ_{p1}(ε)] for every n > 1, every connected graph G on n vertices, every initial profile f_0, every ε > 0 and every 1 < p1 < p2 < ∞? Here the dynamics is asynchronous ℓ^p-relaxation and τ_p(ε) is the first time with max f_t − min f_t ≤ ε.
- Status: STILL OPEN in the literature. An elementary example (below, my own sketch, unpublished) appears to answer the literal question negatively, even for fixed p1 = 2 < p2 = 3 if ε may depend on n.
- Evidence:
  - The question is Question 6.1 of Amir–Nazarov–Peres (arXiv:2508.19411, which is still only at v1).
  - C. Gan, "Consensus time for asynchronous ℓp relaxation: graph dependence", arXiv:2609.03856 (3 Sep 2026), Corollary 4.6.
    - For p ≥ 2 and 0 < ε ≤ 1/2: T_p(G,ε) ≤ C_p log(en/ε) T_2(G,ε), where T_p is the supremum of E τ_p(ε) over initial profiles.
    - Gan states that this compares independently maximized worst-profile times and is not the same-profile comparison that the question asks for.
  - C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2 (3 Nov 2026), Section 6, pose the analogue for graphs with boundary: "As conjectured in [3] for the ϵ-consensus time of ℓp-energy minimizing dynamics, we also conjecture that the ϵ-approximation time should be approximately monotonically decreasing with respect to p." Their Question 6.1 is the worst-profile version T_{p2}(G,B,ε) ≤ C_{p1,p2} T_{p1}(G,B,ε).
  - No work treats the per-instance version.
  - My sketch. Take the star K_{1,n} and let f_0 = 1 at one leaf ℓ and 0 elsewhere; N = n + 1. Leaves copy the centre; the centre takes the p-mean of the leaves.
    - (a) p1 = 2. Until ℓ is first updated (mean time N), every other value is ≤ k/n after k centre updates. So E τ_2(ε) ≤ (1 + o(1))N whenever ε ≥ n^{−1/2}/4.
    - (b) p2: with probability 1/2 the centre updates before ℓ. While ℓ still holds 1, every centre value is then ≥ v_min = 1/(1 + (n−1)^{1/(p2−1)}). Leaves updated in this phase hold ≥ v_min, and the others hold 0.
    - Conditionally on (b), with probability about 0.38 (when the gap between the first centre update and the first update of ℓ lies in [N/2, 3N/2]) both groups have linear size. If ε < v_min, consensus requires every leaf of one group to be updated again: a coupon-collector time ≥ (1 − o(1)) N ln(cn). So E τ_{p2}(ε) ≥ (0.19 − o(1)) N ln n.
    - Two admissible choices: ε = 1/4 with p2 = 1 + 3 ln n (then v_min ≥ 0.41); or fixed p2 = 3 with ε = n^{−1/2}/4 (then v_min ≈ n^{−1/2}). Either way E τ_{p2}/E τ_{p1} ≥ c ln n → ∞.
  - Simulations of the star (own code, kept outside the repository), averaged over 16–400 runs:
    - p2 = 1 + 30 ln n, ε = 1/4: E τ_{p2}/N = 3.06, 3.42, 4.76, 4.81, 5.08 for n = 100, 400, 1600, 6400, 25600, while E τ_2/N ≈ 1.
    - p2 = 3, ε = n^{−1/2}/4: E τ_3/N = 3.75, 4.78, 5.60, 5.44, 5.24 (standard errors up to 1.5), against E τ_2/N = 0.73–1.10.
    - This is consistent with slow growth; the coupon-collector bound is the actual argument.
- Most recent confirmation of openness: C. Gan, arXiv:2609.03856 (3 Sep 2026), on Corollary 4.6: "This compares independently maximized worst-profile times. It is therefore a partial answer to [1, Question 6.1], which asks for a comparison for each common initial profile." Here [1] is Amir–Nazarov–Peres. Gan–Peres–Zuo (Nov 2026) state the boundary analogue as a conjecture.
- Best known results now: worst-profile comparison T_p ≤ C_p log(en/ε) T_2 for p ≥ 2 (Gan 2026); worst-case exponents β_p = max{2p/(p−1), 3}, non-increasing in p (Amir–Nazarov–Peres; Gan–Peres–Zuo). No per-instance results.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.48550/arxiv.2508.19411: not indexed.
  - OpenAlex search "Amir Nazarov Peres energy minimization graphs Lipschitz learning": 2; OpenAlex full text `"Amir, Nazarov" "Peres" "energy minimization"`: 3 (Gan–Peres–Zuo 2512.05424; Gan 2609.03856; Zuo 2605.08783, unrelated).
  - arXiv abstract page of 2508.19411: only v1 (26 Aug 2025).
  - Texts of 2512.05424v2 and 2609.03856 read.
  - Own simulations as above.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for the literal question (write up the coupon-collector argument), low-medium for the remaining versions; key difficulty=the star example does not touch the per-instance version with fixed ε and fixed p1 < p2, nor the worst-profile versions (without boundary, and with boundary as in Gan–Peres–Zuo Question 6.1);
  suggested angle=(1) a rigorous write-up of the star counterexample; (2) a cheap computer search over small graphs and profiles for E τ_{p2}(1/4) ≫ E τ_{p1}(1/4) with fixed p1 < p2.
- 2026-12-22 (02:57 PT): two texts of Z. He (first published on 21 December 2026, unrefereed) belong here; the status word does not change. (1) The boundary analogue (Gan–Peres–Zuo, Question 6.1) has the answer no: "Pinned p-mean relaxation on finite graphs", version 1.0, WRS-P011775, Section 5: p1 = 2 and every fixed p2 > 2, trees of maximal degree 3, ε a negative power of the size, ratio of the worst-profile times ≥ c·M²/log M for 2M vertices. Checked independently twice (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`). (2) "A star obstruction to comparing consensus times from the same initial profile", version 1.0, WRS-P011937, answers the question itself by the star example above (p1 = 2; p2 > 2 fixed and ε a negative power of n, or ε = 1/6 and p2 growing). Read, correct. It is later and weaker than the result on the sheet N217 (recorded on 5 December 2026), which also has a fixed triple (p1, p2, ε).

### P142-Q2: Convergence time to the p-harmonic extension with boundary
- Statement: For a connected graph with boundary B ≠ ∅ (values fixed) and n interior vertices updated uniformly at random by the ℓ^p rule, is E[τ*_p(ε)] ≤ C_p n^{β_p} log(1/ε) for p > 2, with β_p = max{2p/(p−1), 3}? More generally, what are the asymptotics for 1 < p < ∞?
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED. The conjecture is proved up to a log n factor, with n the total number of vertices.
- Evidence: Gan–Peres–Zuo, arXiv:2512.05424v2 (3 Nov 2026, unrefereed).
  - Theorem 1.2: with n = |V| (interior and boundary vertices) and ε ∈ (0, 1/2],
    - E τ_p(ε) ≤ C_p n^{β_p} ε^{−(2−p)/(p−1)} for 1 < p < 2;
    - E τ_p(ε) ≤ C_p n^{β_p} log(n/ε) for p ≥ 2.
  - Lower bounds: c_p N^{β_p} at fixed accuracy; jointly sharp size–degree–accuracy bounds for 1 < p < 2 (Theorem 4.8).
  - Average-degree refinements (Theorem 1.3), and log(1/ε) for 1 < p < 2 when the boundary data are constant (Corollary 1.4).
  - The authors: "in the regime |B| = O(|I|), we have n = Θ(|I|), and Theorem 1.2 verifies their conjectured polynomial exponent, with the logarithmic factor displayed above. We do not claim an |I|-only bound when the boundary can be arbitrarily larger than the interior."
  - AI use, per the v2 acknowledgement: almost all results were obtained without AI and appeared in v1 (Dec 2025). An AI tool was used only for a logarithmic improvement at p = 3 and for the ε-dependence of the lower bound for p ∈ (1, 2).
- Most recent confirmation of openness: Gan–Peres–Zuo (Nov 2026). After Theorem 1.2: "For p ≥ 2 and fixed ϵ, they match up to the logarithmic factor in the upper bound." End of Section 5: "This example does not settle whether the logarithmic factor in the coarser worst-case bound of Theorem 1.3(b) can be removed. The optimal graph-dependent approximation time on general graphs remains open."
- Best known results now: as above. Remaining for p ≥ 2: replace log(n/ε) by log(1/ε) at fixed ε, bound in terms of the interior size only, and obtain graph-dependent asymptotics.
- Searches done (2026-12-06): as for P142-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the log n comes from sup-norm control over all vertices; removing it needs a potential/energy argument with uniform control at a fixed accuracy;
  suggested angle=prove ℓ^p-energy decay at the rate n^{−β_p} per step up to a constant accuracy, then a local smoothing step that converts the energy bound into a sup-norm bound without a union bound.
- 2026-12-22 (02:52 PT): **SOLVED (preprint).** Z. He, "Pinned p-mean relaxation on finite graphs", version 1.0 (first published on 21 December 2026; unrefereed; 9 pp.), preprint WRS-P011775, https://worldresearchstate.com/research/papers/WRS-P011775/v/1/, formula (1), proves the conjecture for p > 2, with n the number of inner vertices, and determines the worst-case order in n and ε for every 1 < p < ∞ (large n, 0 < ε ≤ 1/2; for 1 < p < 2 the lower bound is Gan–Peres–Zuo, Theorem 4.8). Proof checked independently twice (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`): no gap. It also answers Question 6.1 and the second part of Question 6.2 of Gan–Peres–Zuo in the negative. An independent proof by a different method, one day later, with further statements: sheet N218 and `paper/p-harmonic-relaxation-times`. Still open: explicit bounds of the right order for a given graph if p ≠ 2.
