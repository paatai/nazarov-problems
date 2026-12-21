# Literature re-check log (continuation run, Dec 20-21, 2026)

Resume point for the literature part of the continuation run. Instructions and batch lists: `catalog/recheck/INSTRUCTIONS.md`.
Each batch report is saved verbatim as `catalog/recheck/<batch>.md` when it arrives. A proposed SOLVED verdict changes
`literature_status` in `problems.yaml` (yellow disk) only after a second, independent check of the cited theorem against the
problem as stated; the outcome of that check is recorded below. Times are Pacific (PST).

## Batches
| Batch | Area | Problems | Worker | Status |
|---|---|--:|---|---|
| A | Weighted inequalities, Bellman functions | 18 | bc-1da8b6d1-7f16-5432-a4d8-1c25e9195439 | done 20:01 → `A.md`: 5 CLAIMED (N015, N020, N021 unchanged; N032 upgraded claim), 13 NO CHANGE; corrections N028 (refereed), N010 (quote) |
| B | Nonhomogeneous harmonic analysis, Riesz transforms | 18 | bc-d7ea033b-a730-52df-84de-54a7c4695ee9 | done 19:47 → `B.md`: 1 SOLVED (preprint) proposal (N044), 3 CLAIMED (N038 new; N040, N046 unchanged), 14 NO CHANGE |
| C | Random zeros; attributed problems; Nazarov's own page | 20 | bc-6cafdab9-0941-5db8-a53d-1c2a643a097e | done 19:58 → `C.md`: 1 SOLVED (preprint) proposal (N079), 1 new partial result (N234), 2 CLAIMED (N063 removed claim; N227 unchanged), 16 NO CHANGE; sheet correction N230 |
| D | Nodal sets, eigenfunctions, unique continuation | 18 | bc-244e38ba-8b4c-5acd-a605-76d99b4a3b7f | done 20:01 → `D.md`: 5 CLAIMED (N084, N097, N098 unchanged; N086 newly found), 15 NO CHANGE |
| E | Convex and geometric analysis | 16 | bc-33c564f9-5fbb-5e51-877f-416f1e42e274 | done 20:01 → `E.md`: 4 CLAIMED (N101 correction, N106 unchanged, N122 new), 12 NO CHANGE |
| F | Uncertainty principles, exponential sums | 18 | bc-a717dea2-7b53-59b5-81b0-9fe9dc2d752b | launched 19:20 |
| G | Approximation theory; operators and PDE | 20 | bc-596916fd-a88a-5c37-90dd-f2ae85b0bf0e | done 20:08 → `G.md`: 3 CLAIMED (N153, N158 unchanged; N169 newly found), 17 NO CHANGE |
| H1 | Probability and combinatorics (part 1) | 12 | bc-b118d386-9ded-5ef5-b487-b2a496a441ae | launched 19:20 |
| H2 | Probability, combinatorics, Hamming cube (part 2) | 12 | bc-22147e24-5af9-5962-b39e-46c80572d694 | launched 19:20 |

## Second checks of proposed SOLVED verdicts
- N044 (batch B: SOLVED (preprint), Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922, direct proof A₂ ⇒ Helson–Szegő):
  second check commissioned 19:50 (bc-e02a7e3a, `second_check_N044.md`: full reading of the proof, provenance, reception).
  Status unchanged (UNCLEAR) until it reports.
- N079 (batch C: SOLVED (preprint), Nishry–Paquette, arXiv:2403.19380, Thm 1.4: F(𝔻) = ℂ a.s. for every unbounded critical-regular GAF):
  second check commissioned 20:00 (bc-61a27149, `second_check_N079.md`). Status unchanged (UNCLEAR) until it reports.
- N234 (batch C: new partial result): coordinator check 20:00. Zhang, arXiv:2607.10501v2, Theorem 1.1 read in the PDF (complex
  coefficients, arbitrary real frequencies, |g(1+δ)| ≲ k e^{4k√δ}‖g‖_{L²[−1,1]}); acknowledgments thank the SODA reviewers; AI assistance
  disclosed, author-verified. The interval case of the question follows by an affine map of the longer component of I∖[a,a+η] onto
  [−1,1] (δ ≤ 4η/(1−η) ≤ 4.6η, so 4k√δ ≤ 9k√η). Refereed venue, so it counts as literature.
- N038 (batch B: CLAIMED): coordinator check 19:55. The Hexagon record 2612.01998v2 (Peng–Tang–Zheng, 14 Dec 2026) exists (HTTP
  200), states Theorem 1.1 (Fav(K_n) ~ C log n/n; c log n/n ≤ Fav(K_n) ≤ B log n/n), and declares "a mix of human-written and
  AI-generated" text with AI tools used for derivations, certificates and the Lean formalization. Under the policy: UNCLEAR.

## Status changes applied
- N038: STILL OPEN → UNCLEAR (19:55; disk stays red). Sheet (claim paragraph, bibliography), `problems.yaml` (status_refs),
  `catalog/openness/B_riesz.md` (P052-Q1 block and summary table). N040 (already UNCLEAR): the same preprint recorded as a second claim.

- N234: STILL OPEN → PARTIALLY SOLVED (20:01; disk stays half, our verified partial result is unchanged and not anticipated).
  Sheet (new bullet, best known results, bibliography), `problems.yaml` (status_refs), `catalog/openness/W001_unsolved_page.md`.
- N086: STILL OPEN → UNCLEAR (20:07; disk stays red). Three AI-generated preprints of 6 Oct 2026 (organizational author; DOIs
  10.83295/hjra-nn68, /duty-da3s, /pfjx-26d3) claim Yau's upper bound on closed surfaces and counterexamples in every dimension ≥ 3;
  DataCite record checked by the coordinator (organizational creator, preprint, 2026-10-06). The openness check of Dec 6 had missed
  them. Sheet, `problems.yaml`, `C2_nodal.md` (P034-Q6 / P067-Q13 / P132-Q3), `ATT_attributed.md` (ATT-nps-doubling-index-conjecture).
- N122: STILL OPEN → UNCLEAR (20:07; disk stays red). M. Liu, Zenodo 10.5281/zenodo.25122121 (12 Dec 2026), claims Meissner's
  conjecture (n = 3); record checked (Hexagon page: "A mix of human-written and AI-generated" text, human understanding "some
  parts"); n ≥ 4 open. Same treatment as N084 (claim covering part of the question). Sheet, `problems.yaml`, `D_convex.md`.
- N032: PARTIALLY SOLVED → UNCLEAR (20:07; disk stays half). Laukkarinen–Lorist v2 (10 Dec 2026) claims both the form and the
  pointwise versions with sharp dependence on the vector dimension; AI-use disclosure; unrefereed. Policy of 2026-12-05 ("AI-assisted
  unrefereed preprints": UNCLEAR), as for N020/N021. Consequence: the pointwise sub-question (planner rank 9) is not attacked.
  Sheet, `problems.yaml`, `A2_weights.md` (block and summary table).
- N186: PARTIALLY SOLVED → UNCLEAR (20:13; disk stays half). Found by the hostile audit of our own claim (not by a batch):
  C. D. Long, Hexagon 2612.01357v1 (12 Dec 2026), written in response to our 8 Dec manuscript, claims a characterization of the
  attainable moment budgets, the cusp at every non-integer order, and that our local conjecture is false (necessity fails for α ≥ 1,
  sufficiency for every α). Record checked by the coordinator ("Primarily AI-generated text", "Independent review of the proofs is
  pending"). Sheet (status, claimed-solution, Lean-archive and nonadaptive-manuscript bullets; second-pass progress with credit),
  `problems.yaml`, `G_prob_comb.md` (P047-Q2 block and summary table). The attack on N186 stops (constructors C and D told to write up).
- N169: STILL OPEN → UNCLEAR (20:14; disk stays red). L. Silvestre, "Formation of singularities for the surface quasi-geostrophic
  equation" (preliminary version, Dec 2026; https://math.uchicago.edu/~luis/sqg.pdf; Hexagon 2612.02082v1, 14 Dec 2026), Theorem 1.1:
  a C^∞ zero-average datum on 𝕋² with finite maximal time of smooth existence. Coordinator check: PDF downloaded (front page "This
  article was produced using AI"; §1.3 "I have no intention to submit this paper for publication to a peer-reviewed journal");
  Hexagon record "Primarily AI-generated text". Sheet (claim bullet, bibliography), `problems.yaml` (status_refs),
  `F_operators_pde.md` (P046-Q2 / P071-Q1 block and result line). N164 (α > 0) is not affected.

## Other sheet updates from the re-check (no status change)
- N230: correction — Beeson's arXiv:2607.19572 (cited as [Bee3]) was withdrawn on 24 Sep 2026; the statement is now claimed in an
  unrefereed manuscript (Bonfioli, Zenodo 2026) with proof-assistant checks.
- N063: a removed repository manuscript (posted 15 Dec 2026, removed 18 Dec 2026) claimed the GEF and Ginibre parts; noted, not counted.
- N101: correction — Xue's and Schmutz's proofs were called "independent human proofs"; both declare substantial AI involvement.
  Hales' streamlining note (Hexagon 2611.01057) added.
- N028, N031, N030: Domelevo–Petermichl–Treil–Volberg, "The matrix A_2 conjecture fails", is now refereed (Invent. Math., online
  15 Dec 2026, DOI 10.1007/s00222-026-01466-w); citations updated (N030 is yellow; the "preprint" qualifier dropped).
- N010: the Rydhe quote is in the abstract of the arXiv PDF (the arXiv metadata abstract differs); symbol corrected to BMOA_NP.
- Not applied (minor; details kept in the batch reports): new confirmations of openness for N114 (Gardner, update V3.0, Sep 2026),
  N116 (Fish–Ryabogin–Sun–Yaskin, Oct 2026), N081/N083 (Muirhead–Wigman 2026); reception notes for N097, N098, N106; an older related
  example for N121.
- N046: reception of the claimed solution (Hoffman, arXiv:2610.32534v2; Cao, arXiv:2612.21895); no independent check exists.
- N047: new confirmation of openness (Eiderman, St. Petersburg seminar abstract, 7 Dec 2026).
- Batch G, not applied (minor): N165 remark (if the N169 claim is correct, a rescaling argument would give G_𝕋(M) → ∞; conditional on
  an unverified claim, no rate); confirmations of openness for N174, N183 and others (details in `G.md`).
- N196 (from the hostile audit of our own claim, not from a batch): literature correction citing Weilacher (Israel J. Math. 2024,
  Thm 2: all abelian groups settled) and Bencs–Hrušková–Tóth (2024); the triangular lattice was wrongly listed as open.
