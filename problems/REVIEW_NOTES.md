# Review notes from problem-PDF writers (to check in a cleanup pass)

## b4 (nodal)
- N091: catalog's n^{2-2α} corrected to n^{2α+o(1)} per C2_nodal.md. MRV arXiv listing has a fourth author (Köhler-Schindler) — N091, N093. — DONE: catalog P067-Q18 heuristic and note changed to n^{2α+o(1)}; MRV now cited as Muirhead–Rivera–Vanneuville "with an appendix by L. Köhler-Schindler" (arXiv comment; Crossref lists all four), Ann. Probab. 51 (2023) 1785–1829, in N091, N093 and C2_nodal.md.
- N089: the paper's ½ lower bound is for nodal domains; for components it is ¼. — DONE: sheet N089 already separated the two; catalog P067-Q14 restatement corrected (½ for nodal domains, ¼ for nodal-set components: Eremenko–Jakobson–Nadirashvili, ovals ~ n²/4); checked in the NS10 TeX and the EJN source.
- N081–N084: theorem numbers follow arXiv v2. — DONE: confirmed against the arXiv v2 text (Thms 1.4, 1.5, 1.8, 2.2, 3.2, 6.1; Lemmas 3.3, 3.4, 3.9); catalog P034 and C2_nodal.md renumbered from 1.1/1.2/1.3/2.1/3.1/L3.2/L3.3 to these; sheets already correct.
- N084: Wang's hypothesis "harmonic on 4B" (openness file) vs "B(p,1)" (ATT file) — check arXiv:2609.11444. — DONE: arXiv:2609.11444v2 TeX: the positivity bound is Theorem 1.6 with u harmonic on B=B(p,1); "4B" comes from the abstract and the nodal-volume Theorem 1.4 (≥ c𝒩 when u(p)=0). Fixed in C2_nodal.md, W001_unsolved_page.md, N084, N227.
- N086: doubling-index conjecture not found in NPS 2005 itself; attributed through a later review. — DONE: confirmed (NPS v2 §7.3 has only the reformulation (7.1); covering conjecture and weak form are in Logunov–Malinnikova arXiv:1908.01639 §3.5); clarifying sentence added to N086 and the ATT block.
- N092: reading (i) unverified. N093: source uses \bar\nu for ν. N097: Landis survey author order differs. N100: attribution to Lin unconfirmed. — DONE: N092 KEPT (sheet already says reading (i) is plausible, not written up, hypotheses unchecked); N093 KEPT (\bar\nu is verbatim from the TeX and the sheet explains it); Landis survey order is Fernández-Bertolin–Stan–Roncal (arXiv) — N097 was right, C2_nodal.md fixed; Lin attribution confirmed by Tolsa (CPAM 2023, §1) — quote added to N100, P132 hints and C2_nodal.md.

## b3 (random zeros)
- ICM hole constant misprint 3e²/4 → e²/4 used with footnote (N063, N076). — DONE: confirmed against Nishry, arXiv:0903.4970 abstract (−e²/4·r⁴); N063/N076 footnotes already correct; catalog/papers/P067.md Q4–Q6 now flag the printed 3e²/4 as a misprint, typo flag in catalog/openness/C1_random_zeros.md updated.
- Catalog theorem numbers for NSV are one lower than arXiv v3 (cited); P031 "Theorem 4" is Theorem 1.5. — DONE: renumbered to arXiv v3 in catalog/papers/P037.md (Theorem 1.k → 1.(k+1)) and in C1_random_zeros.md; P031 renumbered to arXiv v1 (Theorems 1.1, 1.2, 1.5) in catalog/papers/P031.md.
- N063: yaml STILL OPEN vs openness block UNCLEAR (the 𝒮 part is solved) — CHECK status. — DONE: settled — 𝒮 part solved (Elboim–Spinka–Yakir, IMRN 2026, no. 5, arXiv:2506.16873, Theorem 1.1), 𝒵 and 𝒢 parts open (same paper, §4.2); proposed literature_status PARTIALLY SOLVED in CLEANUP_YAML_CHANGES.md #1; C1 block status line made parseable; N063 quote location corrected to §4.2.
- ICM Theorem 1.4 omits the centring (noted by Tsirelson). N076: uniformity of constants for α=2, α∈(4/3,2) not stated anywhere. — DONE: centring slip confirmed in Tsirelson, arXiv:1909.03238, §1, footnote 4; N077 sheet already correct, source quote added to catalog/papers/P067.md (Q7). N076 already says the tail versions need uniformity (in b, resp. p); no change.
- N065/N067/N066 (gef-basins problems): "Our progress" sections must be rewritten by the coordinator from AUDIT.md — currently
  Theorem A is under audit and Theorem B is NOT yet claimed; do not state E N_z < 8/3 as a result until verified. — KEPT: report only (not rewritten). N065/N067 agree with paper/gef-basins/STATUS.md (FINAL; Theorems A and B verified), so the note is outdated; N066 still says 'paper in preparation' although paper/basin-tails/STATUS.md is FINAL — recorded in CLEANUP_REPORT.md.
- N080: source misprints the example's θ-set. Nishry's 2025 survey chapter not accessed. — KEPT: misprint confirmed in data/src/P090/section_Two-examples_v1_1.tex (T_N=[-e^{CN},e^{CN}] vs (eq:g_N) |θ|≤e^{-CN}) and already footnoted in N080. Nishry's chapter (Complex Gaussian zeros and eigenvalues, LNM 2365, 2025, pp. 133–180) is paywalled; its abstract does not cover Rademacher series; not accessed.

## b1 (weights)
- N024: upper bound written as ((p+1)/(p−1))^n — openness file says (p/(p−1))^n for rectangles (product examples) — CHECK against
  P107 and fix; n=1 sharpness is a project claim (maximal-lower-bound target), not yet verified.
- P087 reference [Le] points to Lerner's A₂ paper (possibly a wrong reference in the source; quoted as printed).
- Openness-file citation fixes: Rahm–Spencer is 2018 (not 2017); P109's "Stein–Weiss" should be N. J. Weiss, TAMS 140 (1969) 35–54.
- N020, N021, N031, N032 rely on unrefereed preprints (UNCLEAR). N005: "five conditions" is an interpretation.

## b8 (probability)
- FIXED: Constr. Approx. volume 333 → 33 (master list + yaml; PDFs N185/N186 used the correct volume per writer).
- FIXED: "O. Amir" → "G. Amir" (Gideon Amir) in targets/lp-consensus/NOTE.md.
- Catalog P047 lemma numbers should be 4 and 9; catalog P054 equation should be (9); catalog P120 writes T_p ≥ 2/π but correct is (2/π)^p.
- P121 "non-degenerate" hypothesis unnecessary. Rahman–Virág is arXiv:1402.0485 (not 1402.0258). arXiv:1811.05584 called refereed —
  no journal version found.
- N194 UNCLEAR though Ferudun's argument looks correct; N200/N201 PARTIALLY SOLVED despite unverified AI-assisted Zenodo claims.

## b6 (uncertainty)
- PDFs use published translation data for P004–P007, P014 (yaml has Russian-original/draft titles) — fine.
- N125 (P005-Q1): STILL OPEN in corrected form; the summary table at the top of catalog/openness/E1_uncertainty.md still says
  "SOLVED 2" (stale) — fix the table in cleanup. The π/2 refutation is project target abn-constant (audit running).
- N146 (P026-Q1): literal |E|^c fails by factor 2^{c−1} (mini-observation O2, unaudited).
- Sartori theorem numbering differs between versions; Tijdeman "Indag. Math. 74" is volume 33; P026 misprints P022's arXiv number.

## b7 (approximation / operators / PDE)
- Catalog corrections (PDFs follow the papers): P046 F(t) = (∫_0^t G)^{-1}; P096 equations (1.7)–(1.10); arXiv:2112.06416 is by
  Hyungjun Choi; arXiv:2405.02607 is Chen–He–Li–Yan; arXiv:2512.18677 has five authors; P044 Abi-Khuzam constant log(16/|φ(0)|^4),
  Shayya bound C/log(N/π); P048 bound 2π(n−1+√n) conflated with 2π(2n−1); P057 trigeq is (7.7), Bernstein Acta Math. vol. 37.
- P038, P062 openness restatements differ from the papers (check).
- N153, N158, N177 rest on unrefereed 2026 preprints (UNCLEAR). N170 partial status: supported by published entropy/kinetic theory
  (Alibaud 2007; Alibaud–Andreianov–Ouédraogo 2020) — OK.

## b2 (Riesz / nonhomogeneous)
- P030-Q2 dates NTV to IMRN 1997; it is Acta Math. 190 (2003). P049 swaps titles of arXiv:2106.00303 and 2106.00680.
- P091 calls codimension 1 "settled" — openness file and Tolsa say still open (check wording).
- Summary table at top of catalog/openness/B_riesz.md still marks P052-Q3, P082-Q1, P110-Q1 SOLVED (stale; blocks + yaml say UNCLEAR).
- Hunt–Muckenhoupt–Wheeden is 1973 (P069). N053's Math. Z. paper is vol. 294 (2020). N058's Tolsa citation: Publ. Mat. 48 (2004).
- Several theorem/section numbers in catalog P104, P083 wrong (PDFs follow sources). N054: positive-measure sub-question answered
  negatively by the arcsine measure (2008).

## b9 (Nazarov's unsolved-problems page)
- P004 English translation: J. Math. Sci. 78 (1996) 195–198 (Crossref), not pp. 117–123 (that is the Russian original).
- Shayya's bound: C/log(N/π) (as quoted by Abi-Khuzam) vs C/log N in another openness file (N228 uses the quoted form).
- N235: nets.tex assumes a close to A, "Selected papers" page says a > A^{2/3}; both quoted.
- N230 cites the Q&A thread by title/number only.

## b5 (convex)
- Summary table at top of catalog/openness/D_convex.md marks P001-Q1, P055-Q1 SOLVED (stale; yaml/blocks say UNCLEAR).
- Openness-file errors: Reuter is Chase (not J.); arXiv:2605.09334 is the non-symmetric 3D Mahler case; Werner–Ye need no smoothness;
  "2611.01240" is not an arXiv id (it is an id on an AI-preprint server).
- Unverified/omitted: Weil's classification (N108); Hales 2011 journal ref and Fejes Tóth 1950 (N101); two Barker–Larman special cases (N116).
- Planar BP Problem 8: ANRY cite Petty 1955, Zawalski calls the proof unpublished. Eggleston 0.2140d vs root 0.2139d (N121).
  KPZ bound c·min{log n, k log k} vanishes at k = 1 as printed (N118).
