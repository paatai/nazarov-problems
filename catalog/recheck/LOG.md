# Literature re-check log (continuation run from Dec 20, 2026)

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
| F | Uncertainty principles, exponential sums | 18 | bc-a717dea2-7b53-59b5-81b0-9fe9dc2d752b | done by 20:15 → `F.md`: no status change, nothing CLAIMED; credit corrections N125 (Tijdeman 1971; Voorhoeve via van der Poorten), N141 (Lust-Piquard 1997), N131 (Gan–Yang quote is v1 only) |
| G | Approximation theory; operators and PDE | 20 | bc-596916fd-a88a-5c37-90dd-f2ae85b0bf0e | done 20:08 → `G.md`: 3 CLAIMED (N153, N158 unchanged; N169 newly found), 17 NO CHANGE |
| H1 | Probability and combinatorics (part 1) | 12 | bc-b118d386-9ded-5ef5-b487-b2a496a441ae | done by 20:15 → `H1.md`: N189, N190 → PARTIALLY SOLVED (Shmerkin 2014); N197, N200 → UNCLEAR; new partial results N188 (Shmerkin–Usuki 2026); CLAIMED unchanged N186, N194, N199; NO CHANGE N187, N191, N193, N196 |
| H2 | Probability, combinatorics, Hamming cube (part 2) | 12 | bc-22147e24-5af9-5962-b39e-46c80572d694 | done by 20:30 → `H2.md`: N201 PARTIALLY SOLVED → UNCLEAR and N213 STILL OPEN → UNCLEAR (AI-generated or AI-assisted claims); CLAIMED unchanged N202 (new claims), N206, N212 (a second claimed proof); NO CHANGE N203, N205, N207, N210, N214, N215, N218; corrections N205 (sheet glitch), N215 (an AI-generated preprint) |

## Second checks of proposed SOLVED verdicts
- N044 (batch B: SOLVED (preprint), Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922, direct proof A₂ ⇒ Helson–Szegő):
  second check commissioned 19:50 (bc-e02a7e3a, `second_check_N044.md`: full reading of the proof, provenance, reception).
  Reported 20:20: CONFIRMED SOLVED (preprint). Every lemma and Propositions 2.8, 3.1 checked line by line, no gap (typos only); direct (no
  weighted norm inequality for H), quantitative, not constructive (Hahn–Banach); circle-to-line transfer routine; authors are harmonic
  analysts with refereed work in the area; no disclosure of automated tools; only v1, no citing work or dispute. Applied 20:28.
- N079 (batch C: SOLVED (preprint), Nishry–Paquette, arXiv:2403.19380, Thm 1.4: F(𝔻) = ℂ a.s. for every unbounded critical-regular GAF):
  second check commissioned 20:00 (bc-61a27149, `second_check_N079.md`). Reported by 20:35: CONFIRMED SOLVED (preprint). Theorem 1.4
  covers the whole critical-regular class, both endpoints β = 1/2 and β = 1 included (at β = 1/2 Lemma 4.6 and two displayed
  asymptotics are stated only for β > 1/2, but the route the proof takes there does not use them); for this class (1.1) is exactly
  Remark 1.5 and implies unboundedness; established authors (Nishry co-authored the source), talks in May and Oct 2024, no dispute,
  no journal version, no citing work. Caveat: the source does not define "decaying regularly"; the sheet now states the
  critical-regular reading and lists a regular-looking sequence outside the class as open. Applied 20:40.
- N177 (UNCLEAR since the openness check of Dec 6: a single unrefereed student preprint, Czemerinski–Mikheyenko–Tannas–Yao,
  arXiv:2607.22306, lower bound unchecked): deep proof check commissioned 20:45 (bc-0c55e125, `second_check_N177.md`). Reported
  21:22: CONFIRMED. Theorem 1.1 (u*_α(0) ≤ cA, f′(A) = C log α, every admissible f, no growth-regularity hypothesis) and
  Theorem 1.2 (matching lower bound) checked line by line, no gap: typos, swapped cross-references, a factor 2 in Lemma 4.2 that
  changes only a constant, and three one-line omissions. A numerical check covered four nonlinearities, α up to 10¹². Provenance:
  - v1 only, unrefereed, undisputed, no citing work;
  - human-written, with no AI statement;
  - an undergraduate summer research project supervised by Gordon and Nazarov, two of the three source authors. The
    acknowledgement, the conference programme of the talk and the programme page document this.
  Coordinator decision 21:24: the supervision by the source's authors plus our complete independent check meets the purpose of
  the policy's "established researchers" clause. Clarification added to `catalog/INSTRUCTIONS_openness.md`.
- N234 (batch C: new partial result): coordinator check 20:00. Zhang, arXiv:2607.10501v2, Theorem 1.1 read in the PDF (complex
  coefficients, arbitrary real frequencies, |g(1+δ)| ≲ k e^{4k√δ}‖g‖_{L²[−1,1]}); acknowledgments thank the SODA reviewers; AI assistance
  disclosed, author-verified. The interval case of the question follows by an affine map of the longer component of I∖[a,a+η] onto
  [−1,1] (δ ≤ 4η/(1−η) ≤ 4.6η, so 4k√δ ≤ 9k√η). Refereed venue, so it counts as literature.
- N038 (batch B: CLAIMED): coordinator check 19:55. The Hexagon record 2612.01998v2 (Peng–Tang–Zheng, 14 Dec 2026) exists (HTTP
  200), states Theorem 1.1 (Fav(K_n) ~ C log n/n; c log n/n ≤ Fav(K_n) ≤ B log n/n), and declares "a mix of human-written and
  AI-generated" text with AI tools used for derivations, certificates and the Lean formalization. Under the policy: UNCLEAR.

- N092 (UNCLEAR; the sheet called reading (i) "plausibly known but not written up"): literature second check 07:59–08:45
  (bc-090bf2ba, `second_check_N092.md`). CONFIRMED UNCLEAR, with three precisions:
  - reading (i) for long windows (η → ∞, η = o(T)) on every smooth metric is in refereed print: Sarnak–Wigman, CPAM 72 (2019),
    (1.1)–(1.4), from Nazarov–Sodin 2016, Theorem 3 (in probability and in mean; no potential, no rate);
  - unit windows for generic metrics (Canzani–Hanin 2020, Remark 3, with Canzani–Hanin 2018 and Sogge–Zelditch 2002, Lemma 6.1):
    the conclusion is said in words, not stated; single clusters and potentials: not found;
  - no exponential (or o(λ^{−1})) lower tail for any window ensemble on a surface (BMW 2021, §2.1.3, and Eswarathasan–Greenleaf–
    Keeler 2026, §1.4.2, list it as open).
  Sheet ("Why UNCLEAR", the reading (i) bullet split in two, eight bibitems, CH20 pages) and `C2_nodal.md` updated 08:54.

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

- N189, N190: STILL OPEN → PARTIALLY SOLVED (by 20:25; disks stay red: no progress of ours). Batch H1 found P. Shmerkin, "On the
  exceptional set for absolute continuity of Bernoulli convolutions", Geom. Funct. Anal. 24 (2014) 946–958, Theorem 1.3: there is a set
  E with dim_H E = 0 such that μ_a ∗ μ_b (resp. C_a + λC_b, λ ≠ 0) is absolutely continuous with L² density (resp. has positive measure)
  whenever a ∉ E or b ∉ E. Coordinator check: the theorem matches the sheets' questions outside E×E; open on E×E (e.g. 1/4, 1/3, all
  Pisot pairs) and for every explicit pair; N190 part (b) untouched. Jin–Sahlsten (2026) confirms openness. Sheets, `problems.yaml`,
  `G_prob_comb.md` (P058-Q2, P058-Q3, summary).
- N197: PARTIALLY SOLVED → UNCLEAR (by 20:25; disk stays red). D. Goel (15 Dec 2026) claims the Mézard–Parisi formula for α*_d for
  every d ≥ 3; the preprint states the work was "done overwhelmingly by AI models"; unrefereed. Sheet, `problems.yaml`, `G_prob_comb.md`
  (P061-Q5).
- N200: PARTIALLY SOLVED → UNCLEAR (by 20:25; disk stays red). AI-assisted Zenodo deposits (Correia; Mislan, with a claimed Lean
  formalization; Shimizu; Hu, 12–13 Dec 2026) claim the full statement or its bounded-trajectory version; unrefereed. Same treatment as
  N199. Sheet, `problems.yaml`, `G_prob_comb.md` (P066-Q2).
- N044: UNCLEAR → SOLVED (preprint) (20:28; disk turns yellow). Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922 (23 Oct 2026),
  Theorem 1, Proposition 3.1, confirmed by the second check above. Sheet (status line, bullets), `problems.yaml` (solution_citation,
  solution_refs), `B_riesz.md` (P069-Q3 block, summary table).

- N201: PARTIALLY SOLVED → UNCLEAR (by 20:35; disk stays red). Batch H2: a Lean formalization in a public registry of machine-checked
  proofs (Mislan, registered 9 Oct 2026; AI-reviewed) with its primarily AI-generated Hexagon write-up 2610.00321v1, and an AI-assisted
  Zenodo preprint (Correia, 13 Dec 2026, DOI 10.5281/zenodo.25154258), claim permanence of endotactic networks with measurable rates
  bounded above and away from 0, in every dimension; Hu (Zenodo, 12 Dec 2026) claims the related persistence of bounded trajectories.
  Same treatment as N200. Refereed partial results (d = 2; strongly endotactic; first order) kept. Sheet, `problems.yaml`,
  `G_prob_comb.md` (P066-Q3).
- N213: STILL OPEN → UNCLEAR (by 20:35; disk stays half: our verified partial results are unchanged and not anticipated). Batch H2:
  the Heilman–Ivanisvili note of 18 Nov 2026, already listed on the sheet, states "The proofs in this paper were produced by AI." It
  claims that the conjecture fails for 1 < p < 2. A primarily AI-generated Hexagon preprint (2612.03357v2, 17 Dec 2026, with a Lean
  development) claims λ = (p−1)d/(256p²L(d)²) for p ≥ 2, i.e. linear up to log² d. Policy: UNCLEAR. The heat smoothing
  constructor D (bc-fedb23c3; prob:L1 at p = 4) was told to stop and write up. Sheet, `problems.yaml`, `G_prob_comb.md` (P125-Q2).
- N079: UNCLEAR → SOLVED (preprint) (20:40; disk turns yellow). Nishry–Paquette, arXiv:2403.19380v2, Definition 1.3, Theorem 1.4,
  Remark 1.5, confirmed by the second check above, under the critical-regular reading of "decaying regularly". Sheet (status line,
  precise restatement, bullets, bibliography), `problems.yaml` (solution_citation, solution_refs), `C1_random_zeros.md` (P090-Q1).

- N177: UNCLEAR → SOLVED (preprint) (21:24; disk turns yellow). Czemerinski–Mikheyenko–Tannas–Yao, arXiv:2607.22306v1,
  Theorems 1.1 and 1.2, confirmed by the deep check above. Updated: the sheet (status line, solution bullet, the reason it counts,
  caveats, best bounds including the L^p consequence not stated in the preprint), `problems.yaml` (solution_citation,
  solution_refs), `F_operators_pde.md` (P124-Q1), `ATT_attributed.md` (ATT-gmn-gelfand-jet-extremal-bound).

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
- N188 (batch H1): Shmerkin–Usuki, arXiv:2611.00962 (Oct 2026), prove the identity for every L^q dimension and every r ≠ 0, with
  arbitrary weights, under the open set condition (or strong exponential separation) plus a Diophantine condition on the ratios;
  sheet bullet, new confirmation of openness and remaining open part added. Status stays PARTIALLY SOLVED.
- N125 (batch F): credit correction. Tijdeman, Indag. Math. 33 (1971), Theorem 1, (2.2) (checked through Waldschmidt's restatement,
  Numdam STNB_1971____A4_0), with s = t large gives (1+ε)(n−1) + C(ε)RΔ zeros, i.e. our Theorem D. Van der Poorten (Enseign. Math.
  1977, p. 29) reports Voorhoeve's δ = 1/8 for l = 1, n > 4 (our 0.26 still improves it). Sheet, `problems.yaml`, `E1_uncertainty.md`,
  and the paper `paper/exp-sum-zeros` (abstract, §1, Theorem D header, novelty, bibliography; see its `REVISIONS.md`; 20:24).
- N141 (batch F): credit correction. Lust-Piquard, J. Funct. Anal. 149 (1997), last section: Example (c) restates condition (D) as
  ℓ² ⊂ E₀(X); Proposition 15 and her question (ii) give the per-space form of our finite-dimensional question; not the reduction
  theorem, the construction, the sections principle or the link to Ball's question. Sheet, `problems.yaml` (status_ref),
  `E1_uncertainty.md`, and the paper `paper/large-spaces` (novelty paragraph, bibliography; 20:27).
- N131 (batch F): the Gan–Yang quote is in v1 of arXiv:2611.11361 only; the sheet and `E1_uncertainty.md` now say so and give v2's wording.
- Rebuilt sheets with our proofs now carry "The proofs in this section were generated using Grok Bot using Grok Build." (N125, N131,
  N141); the two revised papers carry the same sentence in their acknowledgments.
- N205 (batch H2): the sheet's openness quote had been cut by a misplaced insertion of our progress section (earlier run);
  repaired: the full Durcik–Ivanisvili–Roos–Xie quote is restored, our progress sits in its own section, and the empty duplicate is gone.
- N215 (batch H2): Shmalo's Zenodo preprint (4 Dec 2026, DOI 10.5281/zenodo.24847035) is labelled AI-generated (its declaration says AI
  agents proposed the theorems and proofs and wrote the paper).
- N212 (batch H2): a second claimed proof of the two-point inequality for every p ≤ q (D. Wu, arXiv:2612.29479, Theorem 1.2 with
  Remark 1.3; AI tools acknowledged for parts of the proof). Status stays UNCLEAR.
- N202 (batch H2): a formalization-only claim of the full Global Attractor Conjecture (Shah–Guo, Nov 2026, Lean 4; AI-written,
  unrefereed, resting on an AI-generated persistence proof) and AI-assisted claims for special classes (Liu–Huang, Lv–Ni–Wang–He,
  Wiuf, Fischetti) recorded. Status stays UNCLEAR.
- N186 (batch H1, applied 20:47): Taylor's arXiv:2610.38964, on which the sheet's two-sided uniform tail bounds rest, discloses AI
  assistance; sheet, `problems.yaml` and `G_prob_comb.md` now say so, and the refereed basis (HNP, Theorem 8) is named.
- Dates: report dates written in UTC (Dec 21) were changed to the Pacific date (Dec 20) in this log, the batch reports and the sheets.
  All 33 sheets rebuilt in this run were rebuilt again in Pacific time so that their "Status as of" line shows December 20; the
  Grok Build sentence was added to the rebuilt sheets with our proofs that lacked it (N031, N032, N047, N230, N234; also N205, N215).
- N190(b) (2026-12-21, found by a constructor of the sixteenth pass): two unrefereed preprints of December 2026 (Branch; Anonymous, AI assistance disclosed) give λ with Leb(C_a + λC_b) = 0 for
  multiplicatively independent integers 1/a, 1/b ≥ 3. Sheet, `problems.yaml` and `G_prob_comb.md` updated; status stays PARTIALLY SOLVED (part (a) for E × E and non-integer Pisot pairs remain).
- N019 (2026-12-21, found by a constructor of the seventeenth pass): a MathOverflow post (496561, June 2025, not refereed) states with a sketch of a proof a necessary and sufficient condition for positive dyadic operators and arbitrary measures
  (factorization into two Carleson sequences). Remark added to the sheet; status stays UNCLEAR, because the question on bumps for Calderón–Zygmund operators and singular measures has no precise form.
- N032: UNCLEAR → SOLVED (preprint) (21:28; disk turns yellow). Laukkarinen–Lorist, arXiv:2608.24802v2 (10 Dec 2026), Theorem A (i) forms, (ii) pointwise, linear in the vector dimension, optimal for fixed sparseness (Remark 4.6);
  proofs checked line by line by two readers (`catalog/recheck/second_check_N032.md`; the second reader had read the first check before writing the verdict). The authors disclose automated assistance. Sheet (status, solution, earlier partial results shortened, converse of Lerner's criterion added),
  `problems.yaml` (solution_citation, solution_refs, papers; progress and result removed), `A2_weights.md` (P114-Q3), `targets/scalar-to-convex-body/AUDIT.md`.
- N040 and N038 (22:03 PT; found by batch A of the second sweep). C. Marshall, I. Uriarte-Tuero, *The Favard length of the four-corner Cantor set*, arXiv:2612.32861v1 (20 Dec 2026), Theorem 1.1: Fav(K_n) ≤ C (log(n+2))^A / n.
  N040: UNCLEAR → SOLVED (preprint), every exponent p < 1 (red disk turns yellow). N038: status word stays UNCLEAR; the exponent is settled (p = 1, with the lower bound c log n / n of Bateman–Volberg), the exact order is only claimed (Peng–Tang–Zheng, unrefereed, not checked here).
  Complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N040; `catalog/recheck/second_check_N040.md`; the second reader opened the first check only after writing the verdict). The authors disclose automated assistance; the proof does not rest on a formalization or a computation.
  Sheets N040 and N038 (status, solution with an outline of the proof, superseded bounds), `problems.yaml` (both entries), `B_riesz.md` (P052-Q1, P052-Q3).
- N015: UNCLEAR → SOLVED (preprint) (22:16 PT, 2026-12-21; red disk turns yellow). Agazzi–Astala–Bañuelos and 17 coauthors, arXiv:2609.28311v2 (8 Oct 2026), Theorem 1 and Corollary 2: ‖B‖_p = p* − 1 for every 1 < p < ∞.
  Complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N015; `catalog/recheck/second_check_N015_N016.md`; the second reader opened the first check only after writing the verdict). The authors disclose automated assistance; the status does not rest on the formalization (rebuilt in the second check) or on a computation.
  Correction to the first check: the notice "preliminary version" is in version 1 only. Sheet (status, theorem, outline of the proof, remarks), `problems.yaml` (solution_citation, solution_refs; status_refs removed), `A1_bellman.md` (P032-Q1).
- N016: UNCLEAR → SOLVED (preprint) as to its aim (22:16 PT, 2026-12-21; red disk turns yellow). The question is methodological; Corollary 2 of arXiv:2609.28311v2 composes Burkholder's function with (∂f, ∂̄f) = (Bφ, φ) without subordination and gives ‖B‖_p = p − 1. Same two checks as N015.
  The sheet says what is and is not answered (no composition with heat extensions) and contains a remark of this project with a short proof (non-monotonicity along the heat flow; one check only, marked as such). `problems.yaml`, `A1_bellman.md` (P032-Q2).
- N206: UNCLEAR → SOLVED (preprints) (22:16 PT, 2026-12-21; red disk turns yellow). T. S. Tomar, self-archived preprint (October 2026, DOI 10.5281/zenodo.23524863), Theorem 1.1 (first public proof); B.-X. Han, Y.-H. Wang, arXiv:2611.09620v1 (6 Nov 2026), Corollary 6.1 with q = 2.
  Complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`; the second reader opened the first check only after writing the verdict). Automated assistance disclosed by the authors; the status does not rest on the formalization (rebuilt in the second check). Priority corrected: Tomar's proof was public first.
  Sheet (status, theorem, condensed proof, relation of the curator to the source), `problems.yaml`, `G_prob_comb.md` (P120-Q1). Outdated sentences on N205, N207 and in `paper/cube-poincare-duality`, `paper/poincare-cube-lp` were listed for the coordinator, not changed.
- N212: UNCLEAR → SOLVED (preprint) (22:16 PT, 2026-12-21; red disk turns yellow). Yi C. Huang, P. Ivanisvili, arXiv:2607.19769v2 (18 Sep 2026), Theorem 1.1 (2 < p ≤ q < ∞) and Step 5 (1 < p ≤ q < 2); with Weissler 1979, Theorem 2′, the full conjecture.
  Complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N212; `catalog/recheck/second_check_N212.md`; the second reader opened the first check only after writing the verdict). The authors disclose automated assistance; no computer-assisted step. Conflict of interest recorded on the sheet and in `problems.yaml`: the curator is a co-author; both checks were made by other readers.
  Sheet (status, theorem, outline of the proof, short proof for p ≤ 2 ≤ q), `problems.yaml`, `G_prob_comb.md` (P125-Q1).
- N097: UNCLEAR → SOLVED (preprint), negative answer (22:17 PT, 2026-12-21; red disk turns yellow). I. Kukavica, Q. Xu, *The sharp logarithmic loss in vanishing order for real planar Schrödinger equations*, arXiv:2611.33801v1 (25 Nov 2026), Theorem 4: a nonzero real solution of Δu + Vu = 0 in the plane, V real, |V| ≤ 1, with |u(x)| ≤ exp(−c|x|√log|x|).
  The exponential form of Landis' conjecture is false for every constant C; the weak form is Theorem 1.1 of Logunov, Malinnikova, Nadirashvili and Nazarov.
  Complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_C2.md`, block N097; `catalog/recheck/second_check_N097.md`; the second reader opened the first check only after writing the verdict). The authors disclose automated assistance; the proof does not rest on a formalization or a computation.
  Sheet (status, theorem, outline of the construction; the remark on potentials V₁(x₁)+V₂(x₂) stays), `problems.yaml`, `C2_nodal.md` (P128-Q1).
- N098: UNCLEAR → SOLVED (preprint), negative answer (22:17 PT, 2026-12-21; red disk turns yellow). R. L. Frank, P. Ivanisvili, *Counterexamples to the Landis conjecture in dimensions three and higher*, arXiv:2608.00802v1 (1 Aug 2026), Theorem 1: for every n ≥ 3 a nonzero real solution of −Δu + Vu = 0 in ℝⁿ, V real and bounded, with |u(x)| ≤ C exp(−c|x|^{4/3}).
  The strong form is false for every C, the weak form for every ε < 1/3; for ε > 1/3 it is Meshkov's theorem.
  Complete proof read line by line by two readers, no gap, one cosmetic correction in Lemma 10 (`catalog/recheck/sweep2_C2.md`, block N098; `catalog/recheck/second_check_N098.md`; the second reader opened the first check only after writing the verdict). The authors disclose automated assistance. A machine-checked proof of Theorem 1 was rebuilt in addition; the status does not rest on it. Conflict of interest recorded on the sheet and in `problems.yaml`: the curator is a co-author; both checks were made by other readers.
  Sheet (status, theorem, outline of the construction; the remark on potentials V₁(x₁)+V₂(x′) stays), `problems.yaml`, `C2_nodal.md` (P128-Q2).
- N213: UNCLEAR → PARTIALLY SOLVED (preprints) (22:17 PT, 2026-12-21; the disk stays half). For 1 < p < 2 the heat smoothing conjecture is false, also in the weak form: S. Heilman, P. Ivanisvili, *Markov–Bernstein inequalities and heat smoothing below L²* (18 Nov 2026, web page of the second author, no arXiv version), Theorems 1 and 2. For p ≥ 2 the rate c_p·d/(log d)² holds: B. Cortooms, Hexagon preprint 2612.03357v2 (17 Dec 2026), Theorem 1. Open: the full rate for every p > 2; for 1 < p < 2 the best power of d and the levels d ≥ θn.
  Both proofs read line by line by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N213; `catalog/recheck/second_check_N213.md`; the second reader opened the first check only after writing the verdict). Read once only, and marked so on the sheet: the loss of a power of d for p < 2, the low-degree statements of the note, the upper bound 2/p for the constant. Automated assistance disclosed by the authors of both texts; neither status rests on a formalization. Conflict of interest recorded on the sheet and in `problems.yaml`: the curator is a co-author of the note; both checks were made by other readers.
  Correction of the sheet: for each fixed p the weak form, the conjecture and its form with C = 1 are equivalent (tensor powers); the sheet had called the last one a priori stronger. Added: the negative answer to the vector-valued question of Mendel and Naor for X = ℓ_q, 1 < q < 2, and every p. Sheet, `problems.yaml`, `G_prob_comb.md` (P125-Q2).
- N203 (second sweep, batch G; 22:44 PT, 2026-12-21; status unchanged): the erratum of Holden–Lyons (Ann. Appl. Probab. 32 (2022), 3201–3203) is cited: it repairs the proof of Lemma 3.1, the results stand. The manuscripts with the claimed superpolynomial lower bound and the claimed better upper bound are now cited with title and DOI (claimed, unrefereed; three manuscripts, not two). B. Green's list, Problem 92, added. Sheet only.
- N157: status word stays PARTIALLY SOLVED, now with d = 2 solved (preprint) (22:32 PT, 2026-12-21; red disk). X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint 2612.04146v2 (19 Dec 2026), Theorems A and B: for all bounded radial m on ℝ² and all 1 < p < 4/3 the norm of T_m on L^p is comparable to sup_t t^{2/p}‖T_m[η(t·)]‖_p; for a fixed annulus, to the L^p norm of the kernel.
  Complete proof read line by line by two readers, no gap (`catalog/recheck/second_check_N157_plane_A.md`, `catalog/recheck/second_check_N157_plane_B.md`; both opened the first check, `catalog/recheck/sweep2_F.md`, only after writing their verdicts). Automated assistance disclosed by the author; the proof uses two refereed theorems (Guth–Wang–Zhang, Bourgain–Demeter) and no unrefereed one. For d ≥ 3 the companion preprint 2612.04130v2 (fixed annulus, full range) is on the sheet as conditional on two unrefereed inputs and is not counted.
  Sheet (status, theorem, conditional result, what remains, six references), `problems.yaml`, `E2_approx_fourier.md` (P062-Q1).
- N159: status word stays PARTIALLY SOLVED (22:32 PT, 2026-12-21; red disk); d = 2 is now complete. Part (b), the weak-type endpoint, for d = 2 and all 1 < p < 4/3 follows from Corollary 1.3 of the source, because its hypothesis Sph(p₁, 2) holds for all p₁ < 4/3 (X. Lai, Hexagon preprint 2612.04146v2, (13.1); two independent checks of the complete proof, no gap: `catalog/recheck/second_check_N157_plane_A.md`, `catalog/recheck/second_check_N157_plane_B.md`).
  New claim named on the sheet as claimed, unrefereed, and not counted: part (a) for every d (D. Goel, Hexagon preprint 2612.02023v1, 14 Dec 2026; Theorem 1.1; it uses the unrefereed local smoothing claim of N158). Sheet, `problems.yaml`, `E2_approx_fourier.md` (P065-Q1).
- N160: STILL OPEN → PARTIALLY SOLVED (preprint) (22:32 PT, 2026-12-21; red disk): d = 2 is solved, Sph(p, 2) holds exactly for 1 ≤ p < 4/3. X. Lai, Hexagon preprint 2612.04146v2 (19 Dec 2026), inequality (13.1); two independent checks of the complete proof, no gap (`catalog/recheck/second_check_N157_plane_A.md`, `catalog/recheck/second_check_N157_plane_B.md`). The failure for p ≥ 2d/(d+1), in every dimension, is on the sheet with its two-line example.
  Correction of the sheet: the version with an ε-loss in the weight is known for d = 2 and all 1 ≤ p ≤ 4/3 by Guth–Wang–Zhang (the sheet had p ≤ 6/5), and for d ≥ 3 in the range of Gan–He–Li–Wu. Sheet, `problems.yaml`, `E2_approx_fourier.md` (P065-Q2).
- N169 (second sweep, batch F; 22:47 PT, 2026-12-21; status stays UNCLEAR): two more claims named on the sheet (claimed, unrefereed), both of 21 December 2026 and both for the plane with compactly supported smooth data: X. Xu, DOI 10.5281/zenodo.25499189, Theorem 1, and Z. Wang, DOI 10.5281/zenodo.25473357, Theorem 1.1. Both rest on the strip estimates of Silvestre's manuscript; not checked here. Sheet, `problems.yaml` (status_refs).
- N186 (second sweep, batch G; 22:33 PT, 2026-12-21): the local condition on polynomial approximation that the sheet proposed as a characterization (Conjecture D of `paper/factory-moments`) is false in both directions: not necessary for α ≥ 1, because of the endpoint 0 (x^α with the obvious factory), and not sufficient for any α > 0 (Long, Hexagon preprint 2612.01357v1, Theorems 2.2 and 2.5; both proofs re-derived here). The sheet now says so, with the short example for the first statement.
  Older literature added: Le Cam 1955 (dual characterization), Hoeffding 1960 (Lipschitz bound for α = 1), Abraham 1969 / Berk 1975 (differentiability for α = 1), Farrell 1964 and Robbins–Siegmund 1974 (iterated logarithm); warning about Bhandari–Bose 1990, whose Theorem 2 is false as stated (corrigenda 1993, not seen by us). Status stays UNCLEAR (claimed, unrefereed; not judged). Sheet, `problems.yaml`.
- N189 (second sweep, batch G; 22:43 PT, 2026-12-21; status unchanged): two 2026 preprints added. K. D. Nguyen, arXiv:2604.18875, Theorem 1.6 (Salem's third problem): for Pisot 1/a, 1/b with log b/log a ∉ ℚ the Fourier transform of μ_a ∗ (μ_b∘S_λ⁻¹) tends to 0 for every algebraic λ ≠ 0; so the singular set of Theorem 4.1 of the source, as constructed there, contains no algebraic number. Jiang–Xi, arXiv:2612.30267, Theorem 1.2: L² densities at every real algebraic irrational λ for two factors of the same base. Sheet, `problems.yaml` (status_refs).
- N190 (second sweep, batch G; 22:43 PT, 2026-12-21; status unchanged): refereed results that the sheet had missed. Part (a): Solomyak 1997 (almost every pair) and Pourbarat, Commun. Contemp. Math. 2015, Theorem 2 and Proposition 3 (an open set of pairs beyond the thickness range). Part (b) for the source's example (1/4, 1/3): the theorem of Tsoukalas et al., Science 394 (2026), 234–239, on Erdős problem 125 implies measure zero for a dense G_δ set of λ (short derivation on the sheet).
  The statement on what remains open in (a) is corrected accordingly; remark that the method of our theorem cannot reach algebraic λ (from Nguyen, arXiv:2604.18875). Sheet, `problems.yaml` (status_refs).
- N191 (second sweep, batch G; 22:43 PT, 2026-12-21; status unchanged): Anttila–Fraser, arXiv:2610.26119, Theorem 2.1 (Assouad dimension 1 for sums of multiplicatively independent self-similar sets) added, with the consequence that sup r^{−s}ν(B(x,r)) = ∞ for every irrational pair; so a positive answer has to use typical points and selected scales. Sheet, `problems.yaml` (status_refs).
- N199 (second sweep, batch G; 22:39 PT, 2026-12-21; status stays UNCLEAR, claimed, unrefereed): refereed partial results added: Pantea 2012 (two-dimensional stoichiometric subspace: bounded trajectories; faces of codimension two), Gopalkrishnan–Miller–Shiu 2014, Corollary 8.9, one-dimensional subspace, the siphon criteria of Angeli–De Leenheer–Sontag 2007 and 2011 and of Gopalkrishnan 2011, Anderson–Shiu 2010, the reduction to the origin (2013). A wrong proof of the full conjecture in a 2010 proceedings paper (August–Barahona, Theorem 6) is named, with a counterexample to its step (11). Corrected: N200 and N201 do not "stay open even if the 2026 claims are correct" (they are claimed as well). Sheet, `problems.yaml` (status_refs).
- N200 (second sweep, batch G; 22:39 PT, 2026-12-21; status stays UNCLEAR, claimed, unrefereed): correction: Craciun's 2026 revision is not restricted to constant rates; the final remark of its Section 8 claims persistence of all bounded trajectories of κ-variable weakly reversible systems, and a footnote extends this to endotactic ones (embedding theorem of Craciun–Deshpande 2020). Xu's theorem on first-order networks is for constant rates only (the sheet did not say so). Added: Pantea 2012, Theorem 5.1, with its exact hypothesis; one-dimensional stoichiometric subspace; Angeli–De Leenheer–Sontag 2011 (time-dependent rates). Sheet, `problems.yaml` (status_refs).
- N201 (second sweep, batch G; 22:39 PT, 2026-12-21; status stays UNCLEAR, claimed, unrefereed): two wrong sentences corrected. (i) Real exponents beyond two species are covered in refereed work: strongly endotactic networks (Gopalkrishnan–Miller–Shiu 2014, Theorem 1.1 with Section 3.1) and weakly reversible networks with one linkage class (Boros–Hofbauer 2020, Theorem 4.2). (ii) Weakly reversible networks with constant rates are a subclass of the systems of the conjecture. Xu's theorem is marked as a statement on constant rates; the one-dimensional case is added. Sheet, `problems.yaml` (status_refs).
- N202 (second sweep, batch G; 22:39 PT, 2026-12-21; status stays UNCLEAR, claimed, unrefereed): refereed partial results added: Anderson–Shiu 2010 in every dimension (boundary equilibria at vertices or inside facets; the sheet had only dimension two), Pantea 2012, Theorems 6.2 and 6.3, siphon criteria (Angeli–De Leenheer–Sontag, Gopalkrishnan, Johnston–Siegel), concordant networks (Shinar–Feinberg 2012), the reduction by one species (Gopalkrishnan–Miller–Shiu 2013). First open case: dimension four, relative interiors of edges. Sheet, `problems.yaml` (status_refs).
- N205 (22:46 PT, 2026-12-21; no change of status): the endpoint p = 1 is no longer called "claimed" (N206: Tomar; Han–Wang); improved lower bound κ_p^p ≥ (2/π)^((4−3p)/2), 1 < p < 4/3, quoted from N207. Sheet, `problems.yaml` (our_status), `G_prob_comb.md` (P117-Q2); paper `paper/poincare-cube-lp` version 2.1 (two status sentences, references [Tom26], [HW26], prescribed acknowledgment sentence).
- N207 (22:46 PT, 2026-12-21; no change of status): p = 1 is settled (N206: Tomar, Theorem 1.1 and Appendix A of version 4; Han–Wang, arXiv:2611.09620v1, Theorem 2.4 and Corollary 6.1). New item (6), a corollary with this credit, derived by two readers (`catalog/recheck/sweep2_G.md`, block N207, and the second reader of N206): c_p, T_p ≥ (2/π)^((4−3p)/2) for 1 < p ≤ 4/3. Sheet, `problems.yaml` (our_status, status_refs), `G_prob_comb.md` (P120-Q2, P125-Q2), `catalog/papers` P032, P120, P125 and `CATALOG.md`; paper `paper/cube-poincare-duality` version 1.1 (two status sentences).
- N210 (second sweep, batch F; 22:46 PT, 2026-12-21; status unchanged): A. Jacquet, Electron. J. Probab. 28 (2023), Theorem 1.4, and Stochastic Process. Appl. 179 (2025), 104496, Theorem 1.4, added: the exact analogue of the conjecture, with exponential probability bound, for optimal paths in first-passage percolation; with the reason why it does not settle the fixed-length problem. Sheet, `problems.yaml` (status_refs).
- N214 (second sweep, batch F; 22:46 PT, 2026-12-21; status unchanged): credit correction. The semi-discrete results that the sheet dated to May 2026 (arXiv:2605.23222, 2605.09377) are in the Ph.D. thesis of B. Navarro Lameda (Toronto, June 2020), Theorems 1.6–1.9; it also says that b ≠ 0 in continuous space follows from shear invariance. Vargas 2006, Theorem 2.9 (factorization at the diffusive scale for a Poisson environment), added. Sheet, `problems.yaml` (our_status, status_refs).
- N219: STILL OPEN → PARTIALLY SOLVED (preprint) (22:32 PT, 2026-12-21; red disk): the endpoint of local smoothing holds for d = 2 and all 4 < p < ∞. Input: X. Lai, Hexagon preprint 2612.04146v2 (19 Dec 2026), Theorem C and Lemma 13.1; the preprint states the version for one dyadic frequency, the sum over all frequencies follows from Section 10 of Heo–Nazarov–Seeger (Acta Math. 2011) and is written out in both check reports (`catalog/recheck/second_check_N157_plane_A.md`, `catalog/recheck/second_check_N157_plane_B.md`, Sections 6.5 and 4.4). Open: d = 3; d ≥ 4 with 2d/(d−1) < p ≤ 2(d−1)/(d−3).
  The quotation of Roos and Seeger (May 2026) on dimensions two and three is marked as outdated for d = 2. Sheet, `problems.yaml`, `ATT_attributed.md` (ATT-hns-endpoint-local-smoothing).
- N134 (22:50 PT, 2026-12-21; no change of status): G. Kozma, A. Olevskii, "Perturbing PLA", J. Anal. Math. 121 (2013), 279–298 (arXiv:1202.5538), end of §4, added: {−2ⁿ : n ≥ 1} ∪ ℤ₊ is a "Privalov spectrum", and the question how sparse Q must be for −Q ∪ ℤ₊ to be one, "considered by F. Nazarov in the early 90s in an unpublished work (private communication)". T. Nakazi (1984) added for the exact solution of the prediction problem behind the lemma when the low coefficients fill a block. Corrected on the sheet: Lemma 2.5 of Nazarov (1993) had been called sharp in general; this is proved only for n = 1. Sheet, index snippet (our_status, status_refs, keywords), `E1_uncertainty.md` (P005-Q5).
- N096 (22:50 PT, 2026-12-21; no change of status): added E. Abbe, J. M. Pereira, A. Singer, IEEE ISIT 2018 (arXiv:1801.04366), Theorem III.2, and L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076, Corollaries 2.18–2.20 (credits of the conditional remark), and I. Wigman, Comm. Math. Phys. 298 (2010), with its erratum 309 (2012), 293–294 (the constant in the variance of the nodal length is 1/32, not 65/32). Sheet, index snippet (our_status, keywords), `C2_nodal.md` (P127-Q1).
- N088 (22:50 PT, 2026-12-21; no change of status, "No progress yet" unchanged): conditional remark with a reference to N096 (a change of the mean number of components by c log n under one fixed zonal shift would disprove the exact order n²); the erratum to I. Wigman, Comm. Math. Phys. 298 (2010), namely 309 (2012), 293–294, added to the reference. Links to Beliaev (2023), Conjecture 6.5, and Cammarota–Wigman (2017), Theorem 1.1, proposed for the index. Sheet, index snippet (status_refs), `C2_nodal.md` (P040-Q2 / P067-Q16).
- N088 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Remark on the statement: the exact form of (a) is not certain, a logarithmic factor is possible (Beliaev, Probab. Surv. 20 (2023), Conjecture 6.5; Beliaev–McAuley–Muirhead 2022, Question 2.23); theorems for critical points (Cammarota–Wigman 2017, Theorem 1.1) and nodal length (Wigman 2010, Theorem 1.1; Gass, arXiv:2501.07356, Theorem 1.10); the bounds of this collection (N087, N096, N225) mentioned. Sheet, `problems.yaml` (status_refs).
- N188 (22:51 PT, 2026-12-21): literature status unchanged (PARTIALLY SOLVED). The question at the end of Section 4.1 of P. Shmerkin's survey (arXiv:1501.00875; L^q dimensions of projections of planar self-similar measures of irrational type) is answered in the negative for every q > 1 by this project (Theorem E of `targets/correlation-dimension-nonhomogeneous/constructor_A2.md`; hostile audit and blind reconstruction of level 1 VALID); no answer found in the literature. Sheet, `AUDIT.md`, index text.
- N010 (second sweep; 22:51 PT, 2026-12-21; status unchanged): A scalar special case that is open added: the Carleson measures of H² of the bidisc (Chalmoukis–Dayan, J. Geom. Anal. 35 (2025): “a complete characterization … has yet to emerge”); Chang 1979 (sufficient condition); Limani–Perfekt–Rydhe, arXiv:2612.24626, Theorems 1.1, 1.2 (the condition is not necessary; preliminary announcement, unrefereed, not checked here). Confirmation of openness updated. Sheet, `problems.yaml` (status_refs).
- N013 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Known results on the question of the source added: Poltoratski, Pacific J. Math. 194 (2000), Theorem 1 (rank one: a unitary Z exists for cyclic singular unitary operators with spectrum 𝕋); Gamal', Studia Math. 251 (2020), Theorems 3.5, 3.6 (rank one: multipliers between model spaces); Kapustin, Publ. Inst. Math. (Beograd) 97 (2015), Theorem 1.1, Corollary 1.1 (criterion for every finite rank). The paragraphs on the status and on what the results say, and the open question (c), are adapted. Sheet, `problems.yaml` (our_status, status_refs).
- N026 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Credit added: Osękowski, Mathematika 63 (2017), Theorem 5.3, proves the upper bound Q log Q with explicit Bellman functions directly for multipliers with values in [−1, 1]. Title of Nazarov–Reznikov–Vasyunin–Volberg 2018 corrected. Sheet, `problems.yaml` (status_refs).
- N027 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Correction: the sheet said that the sharp order Q log Q was known only by non-Bellman methods; Osękowski, Mathematika 63 (2017), Theorem 5.3, proves it with explicit Bellman functions (an L^p bound by duality, then stopping times and extrapolation), but not with one function of the form asked for in (a). Restatement (a) and the section on previous results adapted; title of the 2018 paper corrected. Sheet, `problems.yaml` (status_refs).
- N028 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: Honzík–Lerner, arXiv:2612.32143, Theorem 1 and Section 7 (unrefereed; automated assistance disclosed by the authors), and Kakaroumpas, Trans. Amer. Math. Soc. 375 (2022), Proposition 1.8. The item “No loss” now says that only the power of the characteristic is meant, for Calderón–Zygmund operators; pointer to N017. Sheet, `problems.yaml` (status_refs).
- N033 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Credit added: the Bellman inequality for Φ on [√3, ∞) is in Bobkov–Götze–Houdré, Bernoulli 7 (2001), proof of Theorem 4.2; the best constant for constant weights (Bentkus–Dzindzalieta, Bernoulli 21 (2015), Theorem 1.1) is smaller than c. Sheet, `problems.yaml` (status_refs).
- N034 (second sweep; 22:51 PT, 2026-12-21; status unchanged): The same credits as on N033 (Bobkov–Götze–Houdré 2001; Bentkus–Dzindzalieta 2015). Sheet, `problems.yaml` (status_refs).
- N053 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added as an analogue: Chousionis–Li–Zhang, arXiv:2605.17680, Theorem 1.6 (a 1-Ahlfors regular, purely 1-unrectifiable set in the Heisenberg group with an L²-bounded singular integral with non-negative kernel). Sheet, `problems.yaml` (status_refs).
- N054 (second sweep; 22:51 PT, 2026-12-21; status unchanged): The conjecture of Martínez-Finkelshtein and Rakhmanov is also Problem 5.1 of the list of a workshop of 2008, with a weaker form; DOI of the unrefereed preprint of Koide; two neighbouring conditions distinguished (Cauchy-flat measures: Jaye–Wang, arXiv:2606.24461, Proposition 7.10; reflectionless measures of spectral theory: L. Li, arXiv:2609.27133, Theorem 1.1). Sheet, `problems.yaml` (status_refs).
- N058 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Neighbouring result added: Jaye–Wang, arXiv:2606.24461, Theorems A, D (square function without AD-regularity). Sheet, `problems.yaml` (status_refs).
- N066 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Outdated sentences corrected: “nothing is proved about the tails”, “no upper bound is known” and the mean 8/3 now refer to the literature, with pointers to our results (N065, N066). Sheet, `problems.yaml` (status_refs).
- N067 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Outdated sentences of the section on previous results corrected (“what remains”, “nothing is proved”, “no upper bound is known”; pointers to our results). Added: the same count for real Gaussian fields gives the mean 4, known in cosmology as the connectivity of the cosmic web (Codis–Pogosyan–Pichon, Mon. Not. R. Astron. Soc. 479 (2018), §3.1.2). Sheet, `problems.yaml` (status_refs).
- N069 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: the skeleton is the Weinstein skeleton of ℂP¹ minus N points (Tyurin, arXiv:1508.06804; Izv. Math. 87 (2023); Russian Math. Surveys 80 (2025)). His statement that for a generic section of O(3) it is the theta graph (2023, §4, Example) holds only for a part of the configurations. Sheet, `problems.yaml` (status_refs).
- N082 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Credit added: the factorization u = U∘h is due to Alessandrini–Magnanini, SIAM J. Math. Anal. 25 (1994), Theorem 2.1, for all bounded measurable coefficients; the reduction with a positive solution is in Alessandrini 1998 and 2012, (1.5)–(1.6). No Lipschitz bound there. Sheet, `problems.yaml` (status_refs).
- N084 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Wording on the claimed solution only (unrefereed; automated assistance disclosed by the author). Sheet, `problems.yaml` (status_refs).
- N086 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Corrections: the bound for Gevrey metrics is Cλ^{s/2} in Hezari 2023, Theorem 1.1, and Cλ^{p_s/2} in L. Li, arXiv:2611.37097, Theorem 2.1 (the sheet attributed the second to both); the sharp order up to a power of log λ is proved for some quasianalytic classes only. The manuscripts of October 2026 are called claimed, unrefereed; a further manuscript (Goel, surfaces with boundary) added. Xie–Zhang, arXiv:2610.28391v2, Theorem 1.1, is the analogous bound for Steklov eigenfunctions and does not imply Yau's bound; their introduction relies on the claimed counterexamples for d ≥ 4. The claims are not judged. Sheet, `problems.yaml` (status_refs).
- N089 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: Arnold's Problem 1 (list of 1989) as the origin; Karpushkin's upper bounds for every n (1989; Russian Math. Surveys 57 (2002)) and their form for components (Eremenko–Jakobson–Nadirashvili 2007, Remark 1.2); Bérard–Helffer, Monatsh. Math. 180 (2016), Conjecture 2. Sheet, `problems.yaml` (status_refs).
- N093 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Correction: Alexander, Ann. Probab. 24 (1996), Theorem 3.4, needs no symmetry. Added: Theorem 3.10 and Conjecture 3.11 there; Rivera 2021 (monochromatic waves in high dimension: unbounded component); Muirhead 2022, Theorems 1.2, 1.5 (additive fields, covariance of any sign); Dewan–Muirhead 2023, Theorem 1.2, Corollary 1.9 (lower bound for the tail); Muirhead–Rivera–Vanneuville 2023, Theorem 1.3 (only level 0 is in doubt). “What remains” adapted. Sheet, `problems.yaml` (status_refs).
- N094 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: what is known for local functionals on manifolds, with the remark that component counts are not treated (Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226, Theorems 1.15, 1.16; Stecconi–Todino, arXiv:2607.09946, Theorem A). Sheet, `problems.yaml` (status_refs).
- N095 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Credit of item (18) completed: Hegde, arXiv:2612.12353, Example 1.6 (monochromatic waves: hole probability at least exp(−CR^{m−1} log R)). Sheet, `problems.yaml` (status_refs).
- N099 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: Kriventsov–Li, Rev. Mat. Iberoam. 41 (2025), Theorem 1.3 (at conical points the doubling index has a limit, possibly infinite), and Z. Li, arXiv:2612.29179 (Neumann data). Sheet, `problems.yaml` (status_refs).
- N100 (second sweep; 22:51 PT, 2026-12-21; status unchanged): Added: the name “modified Bers conjecture” and the class known in 1997, convex plus C^{1,α} graphs (Escauriaza, Current Developments in Mathematics 1997), a sub-case of our result; quotation of Vita 2026 on openness. Sheet, `problems.yaml` (status_refs).
- N210 (22:52 PT, 2026-12-21): the papers of A. Jacquet are cited on the sheet only; the entry is taken out of the index, because an analogue is not a result on the problem.
