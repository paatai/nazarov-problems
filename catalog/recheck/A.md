# Literature re-check, batch A (worker bc-1da8b6d1-7f16-5432-a4d8-1c25e9195439)

Verbatim final report of the batch worker (received 2026-12-20 20:01 PT). Verdicts are proposals; status changes are applied only after the coordinator's checks recorded in `LOG.md`.

Batch A literature recheck: complete report (18 problems). Read-only throughout: no repository writes, no git commands that modify state, no pull requests or comments.

N002: NO CHANGE - no work studies the strong (A_{p,0}) condition when dim E = ∞; the 2026 operator-weighted papers use other conditions.
N010: NO CHANGE - no checkable characterization of operator Carleson embedding measures for H^2(H), dim H = ∞, found after Rydhe (GAFA 2017).
N012: NO CHANGE - methodological; no paper addresses necessity/sufficiency of solvability of the interpreted Bellman equation in general.
N013: NO CHANGE - nothing new on operators almost intertwining two singular unitaries (even up to rank one).
N015: CLAIMED (unrefereed AI-assisted claim) - Iwaniec's conjecture is claimed in arXiv:2609.28311 v2 (key ideas AI-generated, "preliminary version", unrefereed); other support is only a machine-checked formalization; no dispute found.
N016: NO CHANGE - stays UNCLEAR (methodological); three Sept 2026 preprints use Burkholder's function where pathwise subordination fails (discrete/Dunkl settings), all with AI-use disclosures.
N017: NO CHANGE - stays PARTIALLY SOLVED; no real-variable characterization for general CZOs; nothing after the JLMS 2026 failure result for Riesz transforms at p ≠ 2.
N019: NO CHANGE - no bump-type condition for general (non-absolutely continuous) measures found.
N020: CLAIMED (unrefereed AI-assisted claim) - Zhou, arXiv:2610.35949 v2, claims the L^2 separated bump theorem (doubling Young functions with Φ(t)/(t log t) increasing; general case only outlined); unrefereed, AI-use disclosure.
N021: CLAIMED (unrefereed AI-assisted claim) - the same Zhou preprint claims the ε-integrability restriction can be dropped (same regularity caveat); unrefereed, AI-use disclosure.
N023: NO CHANGE - stays PARTIALLY SOLVED: n = 1, 2 settled in refereed work; n ≥ 3 with 1 < p < n/(n−2) still known only for p near 1.
N026: NO CHANGE - no paper compares C_{[-1,1]}(Q) with C_±(Q) exactly; both remain ≍ Q log Q.
N027: NO CHANGE - order Q log Q known, but no Bellman function or exact constant found; 2026 weak-type papers treat other operators.
N028: NO CHANGE - programmatic; new: the matrix A_2 counterexample is now refereed (Invent. Math., Dec 2026), plus two 2026 sparse-domination refinements.
N029: NO CHANGE - no sharp dependence on n (or λ) found; the project's partial results are not anticipated.
N032: CLAIMED (unrefereed AI-assisted claim) - Laukkarinen–Lorist, arXiv:2608.24802 v2 (10 Dec 2026), now claim both the form and the pointwise versions with sharp dependence on the vector dimension; AI-use disclosure; refereed partial result remains Hytönen (JMAA 2024).
N033: NO CHANGE - c still unknown; the source (St. Petersburg Math. J. 2022) has no citing work; the project's bounds are not anticipated.
N034: NO CHANGE - 𝔹 on (1, √3) still unknown; the project's partial result is not anticipated.

### N002 (P009-Q2): Is the strong (A_{p,0}) condition sufficient for anything when dim E = ∞?
- Verdict: NO CHANGE
- Citations: No paper answers the question. New related work (none uses strong (A_{p,0})):
  (a) A. Limani, S. Pott, "The Bergman projection via averages of dyadic sparse operators", arXiv:2612.24981 (v1, 15 Dec 2026), unrefereed preprint, no DOI. Writes the Bergman projection and its maximal version as averages of dyadic sparse model operators and proves operator-weighted L^p bounds (1 < p < ∞) for them and for sparse operators, extending Aleman–Constantin.
  (b) C. Xu, J. Dong, "The Bergman projection with operator weights", arXiv:2609.28521 (v1, 22 Sep 2026), unrefereed preprint. Characterizes boundedness of the Bergman projection on operator-weighted L^p over a separable Hilbert space (under directional integrability conditions) by uniform boundedness of averages over Carleson squares.
  (c) Already in the sheet: T. Hytönen, J. Li, D. Yang, W. Yuan, arXiv:2604.18303 (operator-valued A_p weights; sufficiency for sparse operators, failure for the Hilbert transform).
- Match check: The question concerns the strong (A_{p,0}) condition of Nazarov–Treil (1996) for operator weights with dim E = ∞. All new works use operator A_p-type, Bergman/Carleson-square or directional-integrability conditions; none mentions (A_{p,0}), so nothing settles even part of the open-ended question.
- Link check: https://arxiv.org/abs/2612.24981 → HTTP 200, "The Bergman projection via averages of dyadic sparse operators", Adem Limani, Sandra Pott. https://arxiv.org/abs/2609.28521 → HTTP 200, "The Bergman projection with operator weights", Xu Chunxu, Dong Jianxiang. https://arxiv.org/abs/2604.18303 → HTTP 200, "Real-variable theory of function spaces with operator-valued A_p weights in Banach spaces".
- Most recent confirmation of openness (general area; the exact question is not restated anywhere): HLYY, arXiv:2604.18303, abstract: "the majority of previous results in the infinite-dimensional operator-valued setting deal with "no go" theorems, showing the impossibility of some prospective generalizations."
- Searches done (Dec 20-21, 2026): abs:"operator weights" OR abs:"operator weight", arXiv API, 78 hits (15 newest screened); title/abstract "operator weights" OR "operator-valued weights" from 2026-01-01, OpenAlex, 74 (mostly off-topic); works citing Nazarov–Treil 1996 ("The hunt for a Bellman function"), OpenAlex, 3; web search on operator-valued A_p weights in infinite dimensions, 5 results.

### N010 (P013-Q4): Characterize the measures that embed analytic vector functions (dim H = ∞)
- Verdict: NO CHANGE
- Citations: None new. The latest relevant result remains E. Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", Geom. Funct. Anal. 27 (2017), no. 2, 427–451, DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. It characterizes boundedness of D^α Γ_φ (α > 0) by an anti-analytic Carleson embedding condition and shows that this fails at α = 0 and that analytic and anti-analytic embeddings are not equivalent; it gives no checkable characterization of operator measures.
- Match check: The sheet asks for a checkable characterization of operator measures μ with ∫(dμ f, f) ≤ C‖f‖²_{H²(H)} for analytic f, dim H = ∞. No 2017–2026 work gives one. The 2026 operator-weighted Bergman papers (N002) concern absolutely continuous operator weights on Bergman spaces, not Hardy-space embeddings of general operator measures.
- Link check: https://doi.org/10.1007/s00039-017-0400-4 → HTTP 200; Crossref record HTTP 200: "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", Eskil Rydhe, GAFA 27(2) 427–451. https://arxiv.org/abs/1604.05505 → HTTP 200, same title, Rydhe, Eskil (v4, DOI field matches).
- Most recent confirmation of openness: Rydhe (2017), arXiv abstract: "Nehari-Page BMOA is not characterized by the natural anti-analytic Carleson embedding condition ... boundedness of an analytic Carleson embedding does not imply that the anti-analytic ditto is bounded." Flag: the sheet's quote ("Obtaining concrete characterizations ... has proven to be notoriously hard") is not in the arXiv abstract. It could not be confirmed on the publisher page or in the Crossref record (no abstract there). Please re-verify it against the published version or replace it.
- Searches done (Dec 20-21, 2026): works citing Nazarov–Treil–Volberg 1997 (C. R. Acad. Sci. counterexample), OpenAlex, 45; abs:"Carleson embedding" AND abs:operator, arXiv API, 51 (15 newest screened); web search on the infinite-dimensional Carleson embedding and operator measures, 5 results.

### N012 (P018-Q2): Is solvability of the interpreted Bellman equation necessary or sufficient?
- Verdict: NO CHANGE
- Citations: None new. The closest work is already in the sheet: P. Ivanisvili, D. M. Stolyarov, V. Vasyunin, P. B. Zatitskii, "Bellman functions on simple non-convex domains in the plane", Mem. Eur. Math. Soc. (2026), DOI 10.4171/mems/30, arXiv:2305.03523. It builds minimal locally concave Bellman functions on a class of non-convex plane domains; that is a theory for one class, not a general necessity/sufficiency statement.
- Match check: The question (Nazarov–Treil–Volberg 2001, §5) is methodological, with no fixed class of problems; no paper poses or answers it in general.
- Link check: https://doi.org/10.4171/mems/30 → HTTP 200; Crossref HTTP 200: "Bellman Functions on Simple Non-Convex Domains in the Plane", Ivanisvili, Stolyarov, Vasyunin, Zatitskii, Memoirs EMS, issued 2026-07-07. https://arxiv.org/abs/2305.03523 → HTTP 200, same title.
- Most recent confirmation of openness: none found (not restated after the source).
- Searches done (Dec 20-21, 2026): works citing Nazarov–Treil–Volberg 2001 ("Bellman function in stochastic control and harmonic analysis"), OpenAlex, 101; abs:"Bellman function" AND abs:viscosity, arXiv API, 1 (irrelevant); title/abstract "Bellman function" "non-convex" from 2026-01-01, OpenAlex, 1 (the Memoir).

### N013 (P024-Q1): Operators that almost intertwine two singular unitary operators
- Verdict: NO CHANGE
- Citations: None new. Screened: Z. J. Jabłoński, P. Pietrzycki, J. Sarkar, J. Stochel, "Normal rank-one perturbations of compressed shifts", arXiv:2612.00229 (30 Nov 2026), preprint. It classifies normal rank-one perturbations of S_φ on model spaces and identifies the Clark model of the complementary unitary; it does not study operators that (almost) intertwine two singular unitaries.
- Match check: The open-ended question asks what can be said about an operator Z that almost intertwines two singular unitaries (e.g. up to rank one). Apart from the Liaw–Treil Clark-model papers already in the sheet, no work addresses it.
- Link check: https://arxiv.org/abs/2612.00229 → HTTP 200, "Normal rank-one perturbations of compressed shifts", Jabłoński, Pietrzycki, Sarkar, Stochel.
- Most recent confirmation of openness: none found.
- Searches done (Dec 20-21, 2026): works citing Nazarov–Volberg 2002 (J. Anal. Math. 87), OpenAlex, 77; abs:intertwining AND abs:singular AND abs:unitary, arXiv API, 9; title/abstract "rank one perturbations" unitary from 2026-01-01, OpenAlex, 7; web search on rank-one perturbations, the Clark model and singular unitaries, 5 results.

### N015 (P032-Q1): The Iwaniec conjecture ‖B‖_{L^p→L^p} = p* − 1
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations: A. Agazzi, K. Astala, R. Bañuelos, G. Bruno, G. Cassese, D. Faraco, A. Guerra, M. Hormozi, B. Kirchheim, A. Koski, V. Kovač, J. Kristensen, F. Pasqualotto, I. Prause, E. Saksman, V. Šverák, L. Székelyhidi, R. Tione, A. Volberg, H. Yang, "Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform", arXiv:2609.28311 (v1 23 Sep 2026, v2 8 Oct 2026); no journal reference, no DOI. Theorem 1: the explicit integrand L on R^{2×2} is quasiconvex. Corollary 2: the Burkholder integrands B_p are quasiconvex for every 1 < p < ∞ and ‖S‖_{L^p(C)→L^p(C)} = p* − 1.
  - AI-use disclosure on the abstract page: "The key ideas of this paper were generated by [an AI model], without substantial human assistance." It also says "This is a preliminary version of the paper." The arXiv comment describes it as part of a collaborative effort to incorporate AI-generated proofs.
  - Context that does not count under the policy:
    - A third-party machine-checked formalization of all results of the paper exists; its maintainer states that no person has reviewed the formal proofs.
    - A public claims-tracking website lists the claim as not yet checked.
    - A co-author presented the proof in a seminar on 19 Nov 2026.
    - OpenAlex lists 8 citing works, none disputing the claim.
  - Earlier partial result, already in the sheet: A. Guerra, "Quasiconvexity of the Burkholder function on symmetric matrices", arXiv:2608.23388 (the Hessian case).
- Match check: Corollary 2 is exactly the sheet's statement (all 1 < p < ∞, constant p* − 1, S on L^p(C)). Only the status policy prevents SOLVED: the key ideas are AI-generated, the paper is unrefereed and self-described as preliminary, and the formalization does not count.
- Link check: https://arxiv.org/abs/2609.28311 → HTTP 200, title as above, authors Agazzi, Astala, Bañuelos, …, Volberg, Yang; latest v2 8 Oct 2026. https://arxiv.org/abs/2608.23388 → HTTP 200, "Quasiconvexity of the Burkholder function on symmetric matrices". https://arxiv.org/abs/2609.12238 → HTTP 200. https://arxiv.org/abs/2609.13573 → HTTP 200 (titles in N016).
- Most recent confirmation of openness (just before the claim): F. D'Emilio, arXiv:2609.12238 (10 Sep 2026): "The optimal constants for the Euclidean Riesz vector and the Beurling transform remain unknown." K. Domelevo, S. Petermichl, arXiv:2609.13573 (v2 15 Sep 2026): "the conjectured estimate for the Lp norms of the Beurling–Ahlfors transform remains a fascinating open question". After 23 Sep 2026, no statement was found that calls the problem open or disputes the claim.
- Searches done (Dec 20-21, 2026):
  - Works citing arXiv:2609.28311, OpenAlex: 8.
  - Works citing Volberg–Nazarov 2004 ("Heating of the Ahlfors–Beurling operator"), OpenAlex: 70.
  - Title/abstract "Beurling-Ahlfors" from 2026-01-01, OpenAlex: 11.
  - all:"Beurling-Ahlfors", abs:"Iwaniec conjecture" and ti:"Sharp Higher Integrability", arXiv API: result lists reviewed; totals not reliably logged because of rate limiting.
  - Three web searches (claim status and co-author pages; discussion on a research-level Q&A site; seminar listings): 5 results each.
  - "Beurling-Ahlfors py:2026", zbMATH Open API: HTTP 502 (unavailable).

### N016 (P032-Q2): How to use Burkholder's function without subordination
- Verdict: NO CHANGE
- Citations: The three new related results are unrefereed and carry AI-use disclosures, so they are reported as claims:
  (a) K. Domelevo, S. Petermichl, "The sharp L^p bound for the imaginary part of the Beurling-Ahlfors operator on the lattice", arXiv:2609.13573 (v2 15 Sep 2026). Theorem 1 gives the sharp ℓ^p bound p* − 1 for second-order discrete Riesz transforms on Z^N, including the imaginary part of the discrete Beurling–Ahlfors operator on Z²; Theorem 2 extends this to all dimensions. Method: "We reroute the jumps in such a way that the Burkholder functional can still be used, albeit indirectly."
  (b) F. D'Emilio, B. D. Wick, "Martingale Transforms and Compensated Bellman Estimates for Dunkl Riesz Transforms", arXiv:2609.12117 (10 Sep 2026). It applies Burkholder's Bellman function directly although differential subordination fails, compensating the drift defect with the reflection jumps.
  (c) F. D'Emilio, "Predictable subordination, sharp martingale inequalities and applications", arXiv:2609.12238 (10 Sep 2026). It introduces a weaker "predictable subordination" under which sharp Burkholder-type constants persist where pathwise subordination fails.
  Also related (no AI disclosure found; with subordination or another setting):
  - K. Domelevo, P. Ivanisvili, S. Petermichl, A. Volberg, arXiv:2606.20289 (Bellman-function proof for Riesz transforms on the Hamming cube).
  - R. Bañuelos, A. Osękowski, arXiv:2611.00932.
  - R. Bañuelos, M. Hormozi, A. Volberg, arXiv:2611.11788.
- Match check: The sheet asks how to compose Burkholder's function with heat extensions of second-order Riesz transforms in R^n when subordination is absent; the implicit aim is to improve ‖B‖ ≤ 2(p − 1). Items (a)–(c) give such methods in discrete and Dunkl settings, not for continuous heat extensions, and do not remove the factor 2 for the continuous operator. By the policy they are claims, not results. The main aim (the sharp norm of B) is separately claimed by a different route (N015).
- Link check:
  - https://arxiv.org/abs/2609.13573 → HTTP 200, title as above, Domelevo, Komla; Petermichl, Stefanie.
  - https://arxiv.org/abs/2609.12117 → HTTP 200, title as above, D'Emilio, Francesco; Wick, Brett D.
  - https://arxiv.org/abs/2609.12238 → HTTP 200, title as above, D'Emilio, Francesco.
  - https://arxiv.org/abs/2606.20289 → HTTP 200, "Dimension-free bounds for Riesz transforms on the Hamming cube via a Bellman function", Domelevo, Ivanisvili, Petermichl, Volberg.
  - https://arxiv.org/abs/2611.00932 → HTTP 200, "A dual approach to L^p estimates for orthogonal martingales satisfying the differential subordination", Bañuelos, Osękowski.
  - https://arxiv.org/abs/2611.11788 → HTTP 200, "On the sharp weak-type inequality for Riesz transforms", Bañuelos, Hormozi, Volberg.
- Most recent confirmation of openness: none (the question is not restated). Related: Domelevo–Petermichl (2026) note that 2(p* − 1) "is the best currently available for the full discrete Beurling–Ahlfors operator".
- Searches done (Dec 20-21, 2026): works citing Volberg–Nazarov 2004, OpenAlex, 70; title/abstract "differential subordination" from 2026-01-01, OpenAlex, 82 (mostly geometric function theory, off-topic); web search on discrete Beurling–Ahlfors and Burkholder's function without subordination, 5 results; abs:"differential subordination", arXiv API, rate-limited (not completed).

### N017 (P043-Q1, P077-Q1): Real-variable two-weight characterization for Calderón–Zygmund operators
- Verdict: NO CHANGE
- Citations: All already in the sheet; nothing newer.
  - M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, I. Uriarte-Tuero, "The scalar T1 theorem for pairs of doubling measures fails for Riesz transforms when p not 2", J. London Math. Soc. 113(1) (2026), DOI 10.1112/jlms.70385, arXiv:2308.15739. For p ≠ 2, the scalar testing conditions together with A_p-type conditions do not characterize two-weight boundedness of Riesz transforms for doubling measures.
  - M. Alexis, E. T. Sawyer, I. Uriarte-Tuero, "A T1 theorem for general smooth Calderón-Zygmund operators with doubling weights, and optimal cancellation conditions, II", J. Funct. Anal. 285(11) (2023) 110139, DOI 10.1016/j.jfa.2023.110139: a T1 theorem for p = 2 and doubling measures.
  - E. T. Sawyer, arXiv:2302.13920 (v14, 6 Dec 2026): Hilbert transform only.
- Match check: The sheet asks for a real-variable necessary and sufficient two-weight condition for general CZOs. Known cases are the Hilbert transform, T1 theorems for doubling measures at p = 2, and the failure of the scalar T1 for Riesz transforms at p ≠ 2. There is still no general characterization.
- Link check:
  - https://doi.org/10.1112/jlms.70385 → HTTP 403 (publisher blocks scripted access). Crossref record HTTP 200: title as above, Alexis, Luna‐Garcia, Sawyer, Uriarte‐Tuero, JLMS 113(1), 2026.
  - https://arxiv.org/abs/2308.15739 → HTTP 200, same title.
  - https://doi.org/10.1016/j.jfa.2023.110139 → HTTP 200. Crossref HTTP 200: title as above, Alexis, Sawyer, Uriarte-Tuero, JFA 285(11) 110139.
  - https://arxiv.org/abs/2302.13920 → HTTP 200, "An optimal reprise of the NTV conjecture for the Hilbert transform".
- Most recent confirmation of openness: Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero, JLMS 113 (2026): "In the case that σ and ω are doubling measures, this result was extended to vector Riesz transforms in [LaWi], and partial progress towards a T1 theorem for Calderón-Zygmund operators was made in [SaShUr7, AlSaUr]."
- Searches done (Dec 20-21, 2026): works citing Nazarov–Treil–Volberg 2008 (individual Haar multipliers), OpenAlex, 87; works citing Nazarov–Reznikov–Treil–Volberg 2013 (L² bump), OpenAlex, 36; abs:"two weight" AND abs:"Riesz transform", arXiv API, 19; title/abstract "two weight" "Calderon-Zygmund" doubling from 2026-01-01, OpenAlex, 0; web search on two-weight T1 theorems for doubling measures, 5 results.

### N019 (P077-Q3): How can one bump general (non-absolutely-continuous) measures?
- Verdict: NO CHANGE
- Citations: None. Screened: S. Bortz, K. Moen, A. Olivo, C. Pérez, E. Rela, arXiv:2603.05382 (5 Mar 2026), on weighted Sobolev inequalities with measures in the Meyers–Ziemer framework; it does not give two-weight CZO bump conditions for singular measures.
- Match check: The sheet asks for a bump-type sufficient condition for two-weight CZO bounds when μ, ν may be singular. Every bump result found, including the 2026 separated-bump claims (N020), assumes absolutely continuous weights.
- Link check: https://arxiv.org/abs/2603.05382 → HTTP 200, "Weighted Sobolev Inequalities via the Meyers--Ziemer Framework: Measures, Isoperimetric Inequalities, and Endpoint Estimates", Bortz, Moen, Olivo, Pérez, Rela.
- Most recent confirmation of openness: none found (not restated after the source, Nazarov–Reznikov–Treil–Volberg 2013).
- Searches done (Dec 20-21, 2026): works citing Nazarov–Reznikov–Treil–Volberg 2013, OpenAlex, 36; abs:"two weight" AND abs:measures AND abs:bump, arXiv API, 2; title/abstract "two weight" bump measures singular from 2026-01-01, OpenAlex, 0.

### N020 (P087-Q1): The one-sided separated bump conjecture
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations: Y. Zhou, "The Separated Orlicz Bump Theorem in L^2", arXiv:2610.35949 (v1 24 Oct 2026, v2 8 Nov 2026), unrefereed, with an AI-use disclosure.
  - Theorem 2.5 covers positive operators given by Carleson sequences on a filtered probability space, including sparse operators. For doubling Young functions Φ_1, Φ_2 with ∫^∞ dt/Φ_i(t) < ∞ and Φ_i(t)/(t log t) increasing for large t, the two separated bump conditions imply L^2(u) → L^2(v) boundedness.
  - Theorem 2.5 follows from the separated entropy bump Theorem 2.6, which uses the first power of the entropy penalty.
  - Remark 7.2 transfers the result to CZOs (and maximal truncations) through Lerner's domination theorem.
  - The final section only "describes a direct Orlicz argument" that would remove the doubling and monotonicity assumptions.
  - Citing works: Cen, arXiv:2611.22097, uses Zhou's L^2 theorem as an upper estimate. Y. Wu, arXiv:2612.24322 (15 Dec 2026), shows that a different strengthening with Li's local quotients fails even for p = 2; this does not affect the conjecture.
- Match check: If correct, Theorem 2.5 with Remark 7.2 gives the conjecture in L^2 for regular Young functions (doubling, Φ(t)/(t log t) increasing). The conjecture as stated, for all Young functions satisfying the integrability condition, depends on the final section, which is only outlined. Because the preprint is unrefereed and AI-assisted, this stays CLAIMED (UNCLEAR). No dispute was found.
- Link check:
  - https://arxiv.org/abs/2610.35949 → HTTP 200, "The Separated Orlicz Bump Theorem in L^2", Zhou Yuekai; v2 8 Nov 2026.
  - https://arxiv.org/abs/2611.22097 → HTTP 200, "A counterexample to the one-supremum conjecture and sharp logarithmic weighted bounds for Calderón–Zygmund operators".
  - https://arxiv.org/abs/2612.24322 → HTTP 200, "Sharp logarithmic thresholds in two-weight quotient estimates", Yuhao Wu.
  - https://doi.org/10.1090/proc/15712 → HTTP 403 (publisher blocks scripted access). Crossref HTTP 200: "On separated bump conditions for Calderón-Zygmund operators", Andrei Lerner, Proc. AMS 150(3) 1197–1208.
  - https://arxiv.org/abs/2008.05866 → HTTP 200, same title, Lerner.
- Most recent confirmation of openness (refereed literature): Lerner, Proc. AMS 150 (2022): "This conjecture is still open. In the particular case when A(t) = t^p/log^{1+ε}(e+t) it was confirmed in [2, 5, 6]; in general, (5.1) and (5.2) represent the currently best known bounds towards this conjecture."
- Searches done (Dec 20-21, 2026):
  - Works citing, OpenAlex: Nazarov–Reznikov–Volberg 2013 (one-sided bumping) 7; Lacey 2016 (Hokkaido) 23; Cruz-Uribe–Reznikov–Volberg 2014 (log bumps) 43; Zhou 2026 2.
  - Title/abstract searches from 2026-01-01, OpenAlex: "separated bump" 3 (the other two concern fractional commutators); "Orlicz bump" 2.
  - Two web searches (the separated bump conjecture; status of Zhou's preprint): 5 results each.

### N021 (P087-Q2): Can the ε-integrability restriction in Theorem 3.1 be removed?
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations: The same Zhou preprint, arXiv:2610.35949 v2. Theorems 2.5–2.6 replace the ε-integrability conditions of Nazarov–Reznikov–Volberg's Theorem 3.1 with doubling of Φ and monotonicity of Φ(t)/(t log t); the final section outlines removing those assumptions too. Refereed background: M. T. Lacey, "On the Separated Bumps Conjecture for Calderón-Zygmund Operators", Hokkaido Math. J. 45(2) (2016) 223–242, DOI 10.14492/hokmj/1470139402, arXiv:1310.3507, which proves separated estimates with an additional penalty.
- Match check: Same setting as Theorem 3.1 (L^2, positive dyadic/sparse operators, then CZOs). Zhou claims the conclusion without the ε-conditions for regular Φ, which would answer "yes" in that case; the general case is only outlined. AI-assisted and unrefereed, so CLAIMED.
- Link check: https://arxiv.org/abs/2610.35949 → HTTP 200 (as above). https://doi.org/10.14492/hokmj/1470139402 → HTTP 200; Crossref HTTP 200: "On the Separated Bumps Conjecture for Calderón-Zygmund Operators", Michael T. Lacey, Hokkaido Math. J. 45(2) 223–242. https://arxiv.org/abs/1310.3507 → HTTP 200, same title, Lacey.
- Most recent confirmation of openness: as for N020 (Lerner, Proc. AMS 2022).
- Searches done (Dec 20-21, 2026): shared with N020.

### N023 (P089-Q1): Lerner's inequality for the centered maximal function
- Verdict: NO CHANGE
- Citations: Refereed results, already in the sheet:
  - F. J. Pérez Lázaro, "Lower bounds for the centered Hardy-Littlewood maximal operator on the real line", J. Math. Anal. Appl. 486(2) (2020) 123928, DOI 10.1016/j.jmaa.2020.123928, arXiv:1908.08425: the case n = 1.
  - P. Ivanisvili, S. Zbarsky, "Centered Hardy–Littlewood maximal operator on the real line: lower bounds", C. R. Math. 357(4) (2019) 339–344, DOI 10.1016/j.crma.2019.03.003, arXiv:1807.04399: the case n = 1.
  - S. Zbarsky, "Lower bounds and fixed points for the centered Hardy–Littlewood maximal operator", J. Geom. Anal. 31(1) (2021) 817–824, DOI 10.1007/s12220-019-00301-4, arXiv:1908.08487, Theorem 1: n = 1, 2.
  - For n ≥ 3 only p near 1 is known (sheet).
  New in 2026: nothing relevant. Screened: V. Ciccone, M. Hormozi, J. Madrid, J. Niksiński, B. Wróbel, "On L^p norms of maximal operators", arXiv:2610.10247, on exact maximal L^p norms for sub-Markovian semigroups (not Lerner-type lower bounds).
- Match check: Of the sheet's three cases, n = 1 and n = 2 (all p) are settled by the refereed papers above. The case n ≥ 3 with 1 < p < n/(n−2) remains open beyond p near 1; no new work treats it.
- Link check:
  - https://doi.org/10.1016/j.jmaa.2020.123928 → HTTP 200; Crossref: Pérez Lázaro, JMAA 486(2) 123928.
  - https://arxiv.org/abs/1908.08425 → HTTP 200.
  - https://doi.org/10.1016/j.crma.2019.03.003 → HTTP 200; Crossref: Ivanisvili, Zbarsky, C. R. Math. 357(4) 339–344.
  - https://arxiv.org/abs/1807.04399 → HTTP 200.
  - Crossref 10.1007/s12220-019-00301-4 → HTTP 200: Zbarsky, JGA 31(1) 817–824 (doi.org timed out).
  - https://arxiv.org/abs/1908.08487 → HTTP 200.
  - https://arxiv.org/abs/2610.10247 → HTTP 200.
- Most recent confirmation of openness: Zbarsky (JGA 2021), as quoted in the sheet: "It is natural to ask what is the maximal p_0(K) for which if 1<p<p_0(K) then [Lerner's inequality] holds." No later work treats d ≥ 3.
- Searches done (Dec 20-21, 2026):
  - Works citing, OpenAlex: Ivanisvili–Zbarsky 2019 3; Zbarsky 2021 2; Ivanisvili–Jaye–Nazarov 2017 5.
  - arXiv API: abs:"maximal function" AND abs:"lower bound" 21; abs:"uncentered maximal" 14.
  - Title/abstract "centered maximal" "lower bound" from 2026-01-01, OpenAlex: 1 (a numerical weak-type-constant record on a public data repository; unrelated).
  - Two web searches (centered maximal lower bounds; fixed points): 5 results each.

### N026 (P099-Q2): Does allowing multipliers |ε_J| ≤ 1 instead of ±1 change the weighted weak-type constant?
- Verdict: NO CHANGE
- Citations: None new; the comparability C_{[-1,1]}(Q) ≍ C_±(Q) ≍ Q log Q recorded in the sheet stands, and exact equality with weights is open. Screened: F. Bu, D. Yang, W. Yuan, "Sharp Weak-Type Inequalities for Scalar and Matrix Weights", arXiv:2611.22671 (17 Nov 2026). It proves a mixed multiplier weak-type inequality with [w]_{A_p}^{1/p}[w]_{A_∞}^{max(1/p,1/p')} for Dini CZOs (sharp pure exponent max{1, 2/p}) and sharpness of the exponent for the matrix-weighted Hilbert transform. These are different operators and weights (A_p, not dyadic A_1 martingale transforms).
- Match check: No work compares the two suprema (multipliers in [−1, 1] versus ±1) of the weighted weak (1,1) norm over dyadic A_1 weights with [w]_{A_1} ≤ Q.
- Link check: https://arxiv.org/abs/2611.22671 → HTTP 200, "Sharp Weak-Type Inequalities for Scalar and Matrix Weights", Bu, Fan; Yang, Dachun; Yuan, Wen.
- Most recent confirmation of openness: none found after the source (Nazarov–Reznikov–Vasyunin–Volberg, arXiv:1506.04710, §3.4, which poses the question).
- Searches done (Dec 20-21, 2026): works citing Nazarov–Reznikov–Vasyunin–Volberg 2015, OpenAlex, 22; abs:"martingale transform" AND abs:"weak type", arXiv API, 8; abs:Bellman AND abs:"weak type" AND abs:weight, arXiv API, 3; web search on weighted weak-type bounds for martingale transforms via Bellman functions, 5 results.

### N027 (P099-Q3, P109-Q2): A Bellman function for the weighted weak-type estimate
- Verdict: NO CHANGE
- Citations: No construction found. New related preprints:
  - A. Osękowski, "On the weighted weak-type constant for the dyadic square function", arXiv:2609.14430 (13 Sep 2026): explicit examples showing that ‖S‖_{L^2(w)→L^{2,∞}(w)} ≲ ([w]_{A_2} log(1+[w]_{A_2}))^{1/2} is sharp. This concerns the square function, not the Bellman function for martingale transforms with A_1 weights.
  - Bu–Yang–Yuan, arXiv:2611.22671 (see N026).
- Match check: The sheet asks for the Bellman function (the sharp supersolution / Monge–Ampère solution) for the weighted weak-type estimate of martingale transforms with [w]_{A_1} ≤ Q, or at least the sharp C(Q). The order Q log Q is known (sheet); nothing new on the function or the exact constant.
- Link check: https://arxiv.org/abs/2609.14430 → HTTP 200, title as above, Osekowski, Adam. https://arxiv.org/abs/1612.03958 → HTTP 200, "On weak weighted estimates of martingale transform", Nazarov, Reznikov, Vasyunin, Volberg (journal-ref Anal. PDE 11 (2018) 2089–2109). https://doi.org/10.2140/apde.2018.11.2089 → HTTP 200; Crossref: "On weak weighted estimates of the martingale transform and a dyadic shift", Anal. PDE 11(8) 2089–2109.
- Most recent confirmation of openness: Nazarov–Reznikov–Vasyunin–Volberg, Anal. PDE 11 (2018): "However for now this task is too difficult for us." No later statement or construction found.
- Searches done (Dec 20-21, 2026): works citing Nazarov–Reznikov–Vasyunin–Volberg 2018, OpenAlex, 18; works citing Nazarov–Reznikov–Vasyunin–Volberg 2015, OpenAlex, 22; arXiv API queries as for N026 (8 and 3); title/abstract "weak type" "martingale transform" weight from 2026-01-01, OpenAlex, 1 (Walsh–Carleson operators; unrelated); web search, 5 results.

### N028 (P103-Q1): What information is lost when Calderón–Zygmund operators are replaced by sparse operators?
- Verdict: NO CHANGE
- Citations (new since Dec 6):
  (a) K. Domelevo, S. Petermichl, S. Treil, A. Volberg, "The matrix A_2 conjecture fails" (arXiv title "…, i.e. 3/2>1"), Invent. Math. (online 15 Dec 2026), DOI 10.1007/s00222-026-01466-w, arXiv:2402.06961. The sheet still lists it as a 2024 preprint; it is now refereed. It shows that the Hilbert transform's matrix A_2 norm grows like [W]^{3/2}, matching the convex-body sparse bound, so there is no loss for this operator.
  (b) A. K. Lerner, "Sparse domination of Calderón–Zygmund operators by mean oscillations", arXiv:2605.25919 (v3 7 Jun 2026), preprint, no AI disclosure found. For Dini CZOs with T(1) = 0, local averages in the sparse bound can be replaced by local mean oscillations. Application: a pointwise Sobolev-type inequality holds if and only if T(1) ∈ L^∞, which is cancellation information that a refined sparse bound retains.
  (c) F. Di Plinio, "Sparse domination modulo polynomials", arXiv:2610.09771 (v2 3 Nov 2026), AI-assisted (writing, revising, checking). Its sparse bounds keep local polynomial approximation and cancellation. In the inhomogeneous setting, the weighted inequalities are "strictly weaker than pointwise sparse domination from the second derivative order onward". Linear A_∞ dependence detects a BMO-versus-L^∞ testing transition "that qualitative weighted estimates cannot recover".
  Already in the sheet: Domelevo–Petermichl, arXiv:2611.29784 (2×2 real weights, CQ√(1+log Q)); Conde-Alonso–Lorist–Rey, arXiv:2603.08446.
- Match check: The question is programmatic, with no precise target. These items add precise instances of what sparse bounds keep or lose, but the status stays UNCLEAR.
- Link check:
  - https://doi.org/10.1007/s00222-026-01466-w → HTTP 200; Crossref: "The matrix A2 conjecture fails", Domelevo, Petermichl, Treil, Volberg, Inventiones mathematicae, issued 2026-12-15.
  - https://arxiv.org/abs/2402.06961 → HTTP 200, "The matrix A_2 conjecture fails, i.e. 3/2>1".
  - https://arxiv.org/abs/2605.25919 → HTTP 200, title as above, Lerner, Andrei K.
  - https://arxiv.org/abs/2610.09771 → HTTP 200, "Sparse domination modulo polynomials", Di Plinio, Francesco.
  - https://arxiv.org/abs/2611.29784 → HTTP 200.
  - https://arxiv.org/abs/2603.08446 → HTTP 200, "Cancellative sparse domination", Conde Alonso, Lorist, Rey.
- Most recent confirmation of openness: not applicable (programmatic).
- Searches done (Dec 20-21, 2026): works citing Lerner–Nazarov 2019 ("Intuitive dyadic calculus"), OpenAlex, 286 retrieved (Oct 2025 – Dec 2026 entries screened); abs:"sparse domination", arXiv API, 125 (30 newest screened); title/abstract "sparse domination" from 2026-01-01, OpenAlex, 45.

### N029 (P107-Q1): The true dependence of A(n,p,λ) − 1 on the dimension
- Verdict: NO CHANGE
- Citations: No new result on the question. Screened (related, but not lower bounds of this type):
  - M. Mukherjee, "A sharp covering theorem and Solyanik estimates for Euclidean balls", arXiv:2609.07880 (7 Sep 2026): a covering theorem and Solyanik (upper) estimates for balls.
  - Ciccone–Hormozi–Madrid–Niksiński–Wróbel, arXiv:2610.10247: exact maximal L^p norms for semigroups.
- Match check: The sheet asks for the true dependence on n (and λ) of ε(n,p,λ) = A(n,p,λ) − 1 in ‖M_λ f‖_p ≥ A(n,p,λ)‖f‖_p (Ivanisvili–Jaye–Nazarov 2017). No paper improves the Besicovitch-based exponential decay or quantifies λ → 0.
- Link check:
  - https://arxiv.org/abs/2609.07880 → HTTP 200, title as above, Mukherjee, Mayukh.
  - https://arxiv.org/abs/2610.10247 → HTTP 200, "On L^p norms of maximal operators".
  - https://arxiv.org/abs/1602.05895 → HTTP 200, "Lower bounds for uncentered maximal functions in any dimension".
  - https://doi.org/10.1093/imrn/rnw106 → HTTP 200; Crossref: Ivanisvili, Jaye, Nazarov, IMRN.
  - https://doi.org/10.1112/blms.70419 → HTTP 403 (publisher blocks scripted access); Crossref HTTP 200: "On an improved restricted reverse weak-type bound for the maximal operator", Andrei K. Lerner, BLMS 58(6), 2026.
  - https://arxiv.org/abs/2601.19272 → HTTP 200, same title.
- Anticipation: not found. None of the following items of "Our progress" appears in Ivanisvili–Jaye–Nazarov 2017, Lerner 2026, Mukherjee 2026, or the 2026 maximal-norm papers:
  - (i) No growth for cubes: c_cube(n+1,p) ≤ c_cube(n,p) ≤ p/(p−1).
  - (ii) The fractional-tiling criterion, the 2^{n/2}-coverable bound and the counterexample to C = 1.
  - (iii) The dimension-free classes.
  - (v) M_λ f ≥ ((1+λ)/2)^n M_1 f and ε*(n,p,λ) ≤ (n−2)λ + O(n²λ²) for balls.
  - (vi) The γ_n(λ) transport/covering bound and the dimension-free bound ε* ≥ (p/(2(p−1)))^{1/p} − 1 for λ = 1, p < 2.
  - (vii) ε*_K(n,p,1) ≥ 1/(66A_0²p³) via Bourgain's dimension-free theorem and a Boman-type covering.
  - (viii) inf_n ε*(n,p,λ) > 0 for balls and cross-polytopes.
- Most recent confirmation of openness: Ivanisvili–Jaye–Nazarov (IMRN 2017): "This dependence is a direct consequence of our use of the Besicovitch covering lemma, and we do not know what the true dependence should be." Lerner (BLMS 2026), as quoted in the sheet: "Observe that the constant B_n in Lemma … comes from the Besicovitch covering theorem."
- Searches done (Dec 20-21, 2026): works citing Ivanisvili–Jaye–Nazarov 2017, OpenAlex, 5; abs:"uncentered maximal", arXiv API, 14; abs:"maximal function" AND abs:"lower bound", arXiv API, 21; title/abstract "uncentered maximal" "lower bound" from 2026-01-01, OpenAlex, 0; two web searches (uncentered maximal lower bounds in any dimension; L^p norms of maximal operators), 5 results each.

### N032 (P114-Q3): Does scalar sparse domination imply convex body domination?
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations:
  (a) A. Laukkarinen, E. Lorist, "Sparse domination implies convex body domination", arXiv:2608.24802 (v1 25 Aug 2026, v2 10 Dec 2026), unrefereed.
    - AI-use disclosure: proof strategies were prototyped with an AI tool, and "a rough version of the proof of Theorem 3.5 was found in collaboration with" it. The authors state that the final proof was developed, verified and written by them.
    - Theorem A(i): an (r,s)-sparse form bound with constant C_Sp implies, for C^n-valued f, g, an (r,s) convex-body sparse form bound with constant ≲_{d,r,s} n η^{-1} C_Sp (for a 1/(2·3^d)-sparse family).
    - Theorem A(ii), new in v2: if s = 1 and Λ(f,g) = ∫ Tf·g, then T f(x) ∈ c_{d,r} n^{max{1/r,1/2}} η^{-1} C_Sp Σ_Q ⟪f⟫_{L^r(Q)} 1_Q(x) a.e. That is, (r,1)-sparse form domination, and in particular scalar pointwise sparse domination, implies pointwise convex body domination.
    - Remark 4.6: the dependence on n in both parts is sharp already for d = 1 (cancellative dyadic shift of complexity two).
  (b) Refereed partial result, the basis of the current PARTIALLY SOLVED status: T. Hytönen, "Some remarks on convex body domination", J. Math. Anal. Appl. 529(2) (2024) 127565, DOI 10.1016/j.jmaa.2023.127565, arXiv:2301.00617, Prop. 4.6 / Cor. 5.4. In an abstract framework, a localized scalar sparse estimate implies convex body domination with a dimensional loss.
  Related:
  - Cen, arXiv:2610.40820 (sharp convex body sparse bounds for Hilbert transforms along curves).
  - A multilinear extension, "Multilinear sparse domination implies multilinear convex body domination", posted 11 Dec 2026 on a preprint website outside arXiv (AI-assisted provenance).
- Match check: Theorem A(ii) is exactly the pointwise question and Theorem A(i) the form version, both with explicit and claimed-sharp dependence on the vector dimension (n in Laukkarinen–Lorist, d in the sheet). The sheet's line from the Dec 6 check, that Laukkarinen–Lorist do "not claim a pointwise-to-pointwise statement", is outdated by v2. Because the paper is unrefereed and AI-assisted, both parts are CLAIMED; the refereed state is Hytönen (2024). Recommended status wording: "PARTIALLY SOLVED (refereed: Hytönen 2024, with dimensional loss); form and pointwise versions with sharp n-dependence claimed in an unrefereed AI-assisted 2026 preprint".
- Link check:
  - https://arxiv.org/abs/2608.24802 → HTTP 200, "Sparse domination implies convex body domination", Laukkarinen, Lorist; v2 10 Dec 2026.
  - https://doi.org/10.1016/j.jmaa.2023.127565 → HTTP 200; Crossref: "Some remarks on convex body domination", Tuomas P. Hytönen, JMAA 529(2) 127565.
  - https://arxiv.org/abs/2301.00617 → HTTP 200, same title.
  - https://doi.org/10.1016/j.aim.2017.08.001 → HTTP 200; Crossref: "Convex body domination and weighted estimates with matrix weights", Nazarov, Petermichl, Treil, Volberg, Adv. Math. 318, 279–306.
  - https://arxiv.org/abs/1701.01907 → HTTP 200.
  - https://arxiv.org/abs/2610.40820 → HTTP 200, "Sharp convex body sparse bounds and quantitative matrix weighted estimates for Hilbert transforms along curves".
- Anticipation: partly, by the claimed Laukkarinen–Lorist v2 (posted 10 Dec 2026).
  - (i) The project's linear lower bound for forms (γ^{1,1}_n ≥ cn for the sibling Haar shift and the Hilbert transform) parallels Remark 4.6, which gives a linear lower bound for a different operator (a complexity-two cancellative shift). For that shift, Laukkarinen–Lorist's pointwise lower bound (≳ √n for r ≥ 2, ≳ n^{1/r} for 1 ≤ r < 2, hence ≳ n at r = 1) exceeds the project's √n bounds for S and H. Being for a different operator, it leaves the CZO-specific pointwise gap √n versus n open.
  - (ii) The project's upper bounds for CZOs (pointwise C_T n; forms C_T n log(n+1)) are matched or superseded by the claimed bounds. Forms: ≲ n for every operator with a scalar sparse form bound, removing the logarithm. Pointwise: ≲ n^{max(1/r,1/2)}, which equals n at r = 1.
  - (iii) The equivalence of pointwise convex body domination with scalar domination of all θ·f by one sparse family is in substance in Nazarov–Petermichl–Treil–Volberg (2017) and is used in Laukkarinen–Lorist (formulas (4.7)–(4.8)).
- Most recent confirmation of openness: none independent; Hytönen (2024) and Laukkarinen–Lorist are the only works on the question, and no statement after 10 Dec 2026 was found.
- Searches done (Dec 20-21, 2026):
  - Works citing, OpenAlex: Nazarov–Petermichl–Treil–Volberg 2017 98; Hytönen 2024 11; Laukkarinen–Lorist 2026 2.
  - Title/abstract "convex body domination" from 2026-01-01, OpenAlex: 8.
  - ti:"convex body domination" and abs:"convex body" AND abs:sparse, arXiv API: result lists reviewed (up to 25 shown); totals not reliably logged because of rate limiting.
  - "convex body domination", zbMATH Open API: unavailable (HTTP 502/timeout).

### N033 (P135-Q1): The exact constant c in 𝔹 = cΦ on [√3, ∞) (Chang–Wilson–Wolff Bellman function)
- Verdict: NO CHANGE
- Citations: None new. Source: F. Nazarov, V. Vasyunin, A. Volberg, "On a Bellman function associated with the Chang–Wilson–Wolff theorem: a case study", St. Petersburg Math. J. 33(4) (2022) 633–659, DOI 10.1090/spmj/1719, arXiv:2204.01336; §2.6 shows 𝔹 = cΦ on [√3, ∞) with c unknown. Screened 2026 Chang–Wilson–Wolff works (none determines c):
  - Y. Han, J. Li, B. D. Wick, L. Wu, arXiv:2611.39778 (flag square functions).
  - J. Li, J. Pipher, L. Wu, arXiv:2611.39239 (multi-parameter square functions, non-sharp constants).
  - J. Li, L. Wu, arXiv:2611.39248 (one-parameter and Zygmund square functions, non-sharp constants).
  - G. Karagulyan, "On the best constants in Khintchine type inequalities for martingales", Proc. AMS 154 (2026) 267–281, DOI 10.1090/proc/17420.
- Match check: No work determines c or 𝔹(√3).
- Link check:
  - https://doi.org/10.1090/spmj/1719 → HTTP 403 (publisher blocks scripted access); Crossref HTTP 200: title as above, Nazarov, Vasyunin, Volberg, SPMJ 33(4) 633–659.
  - https://arxiv.org/abs/2204.01336 → HTTP 200, same title.
  - https://arxiv.org/abs/2611.39778 → HTTP 200, "Chang--Wilson--Wolff and Hoeffding inequalities for flag square functions", Han, Li, Wick, Wu.
  - https://arxiv.org/abs/2611.39239 → HTTP 200, "Chernoff--Hoeffding inequalities, almost orthogonality and bounded multi-parameter square functions", Li, Pipher, Wu.
  - https://arxiv.org/abs/2611.39248 → HTTP 200, "Aperture and kernel dependence of reverse estimates for one-parameter and Zygmund square functions", Li, Wu.
  - https://doi.org/10.1090/proc/17420 → HTTP 403 (publisher blocks scripted access); Crossref HTTP 200: title as above, Grigori Karagulyan, Proc. AMS.
- Anticipation: not found. The project's 1.286112 ≤ c ≤ 1.286115 (upper bound conditional) appears nowhere. OpenAlex lists 0 works citing the source, and the 2026 Chang–Wilson–Wolff papers work in other settings with non-sharp constants.
- Most recent confirmation of openness: Nazarov–Vasyunin–Volberg (2022), §1: "There exists a positive constant c (whose exact value remains unknown to us) such that 𝔹(x)=cΦ(x) for all x≥√3".
- Searches done (Dec 20-21, 2026): works citing Nazarov–Vasyunin–Volberg 2022, OpenAlex, 0; abs:"Chang-Wilson-Wolff", arXiv API, 9; title/abstract "Chang-Wilson-Wolff" from 2026-01-01, OpenAlex, 4; web search on the Chang–Wilson–Wolff Bellman function, 5 results; "Chang-Wilson-Wolff Bellman", zbMATH Open API, HTTP 502 (unavailable).

### N034 (P135-Q2): What is 𝔹 on (1, √3)?
- Verdict: NO CHANGE
- Citations: None new (same source and screened works as N033).
- Match check: No formula and no description of extremal splittings for 1 < x < √3 exist in the literature.
- Link check: as for N033.
- Anticipation: not found. The project's result that 𝔹 has no piece of the form αΦ + β on (0, √3) does not appear anywhere (no work cites the source, and no other work studies this function).
- Most recent confirmation of openness: Nazarov–Vasyunin–Volberg (2022), §1: "we know 𝔹 exactly for x≤1, know it up to an absolute constant factor for x≥√3 and do not have any clear idea about what 𝔹 may be between 1 and √3."
- Searches done (Dec 20-21, 2026): shared with N033.

Notes for the coordinator:
- arXiv API was rate-limited (HTTP 429) for part of Dec 21; zbMATH Open API returned HTTP 502 throughout. OpenAlex, Crossref and arXiv abstract pages were used instead.
- Nothing was written to the repository; no git commands that modify state; no pull requests or comments.
