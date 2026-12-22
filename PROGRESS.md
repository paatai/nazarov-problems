# PROGRESS (timestamped log, Pacific Time)

> **Erratum (2026-12-06 04:04 PT).** From about 21:40 PT on Dec 5 until 04:00 PT on Dec 6, the timestamps in this log, in
> `targets/*/NOTE.md`, `targets/*/AUDIT.md`, `paper/*/STATUS.md` and `STATE.md` ran ahead of Pacific Standard Time (UTC−8): the drift grew
> from a few minutes to about one hour by 00:00 PT and stayed at about one hour (up to 75 min) afterwards. The git commit times are
> authoritative (`git log`); entries after this erratum use the correct time.

- 2026-12-05 19:53 PT — Run started. Read BRIEF.md. Plan: (1) catalogue all papers (zbMATH 148 docs for `nazarov.fedor-l`, arXiv 104 entries under "Fedor/F./Fyodor/F. L. Nazarov", archived MSU publication page, OpenAlex/Crossref for recent items); (2) extract every explicitly stated open problem/question/conjecture with exact quotes; (3) openness checks; (4) pick 4-8 targets and attack with independent roles; (5) problem collection + PDFs + papers + report.
- 2026-12-05 20:05 PT — Tooling: TeX Live install started (needed for problem PDFs); git configured to author commits as Paata Ivanishvili with no trailers; raw lists saved under `data/`.
- 2026-12-05 20:35 PT — Master list built: 144 distinct works (`data/master_list.json`; zbMATH 148 docs incl. translations, arXiv 104, OpenAlex 143). arXiv TeX sources for 104 papers downloaded (git-ignored) and keyword-scanned (`data/scan/`). Problem-collection tooling in place (`problems/template.tex`, `scripts/build.sh`, `scripts/build_index.py`).
- 2026-12-05 20:40 PT — Launched 7 cataloguing subagents (batches A–G by area, `catalog/batches/`) and 1 subagent searching later literature for problems attributed to Nazarov (`catalog/attributed/`).
- 2026-12-05 20:36 PT — Batch C (random zeros / nodal sets) catalogued: 16 papers, ~50 problem entries. Openness checks C1 (random zeros) and C2 (nodal/eigenfunctions) launched. Early lead: P037-Q3/Q5 (mean number of neighbouring basins = 8/3 and of basins at a maximum = 8 for the gradient flow of the GEF potential) — the paper's identification "N_z = number of saddles connected to the sink" seems to fail when a local maximum has degree 2; to be checked after the openness verdict.
- 2026-12-05 20:40 PT — Batch B (nonhomogeneous CZ / Riesz / rectifiability) catalogued: 23 papers, 37 entries (many restate the Mateu–Prat–Verdera conjecture, the David–Semmes problem, the maximum principle). Openness check B launched.
- 2026-12-05 20:52 PT — Batches D (convex geometry), E (complex/Fourier), F (operators/PDE), G (probability/combinatorics) catalogued; openness checks launched for each (D, E1, E2, F, G). Side observation (verified by hand): in P139 (centres of mass of a planar body and of its boundary) the authors' suspected sharp constant 1/12 in the auxiliary inequality (**) is false — trapezoids with ratio 2/√3−1 give (2−√3)/3 ≈ 0.0893 in the wide limit.
- 2026-12-05 21:13 PT — Openness check E2 done (P028–P138): 6 still open, 4 partially solved, 4 unclear, 1 solved (Tao, arXiv:2512.12455, lemniscate error term). Company names removed from openness notes; writing rule added to all subagent instructions.
- 2026-12-05 21:18 PT — Catalogue complete: all 144 papers (2 only via review/abstract: P003, P023, P093 partially). Openness B done (SOLVED 8, PARTIALLY 7, STILL OPEN 18, UNCLEAR 4 after reclassifying unrefereed machine-checked claims as UNCLEAR); C2 done (STILL OPEN 14, PARTIALLY 4, UNCLEAR 4, SOLVED 2). Openness A1/A2 launched. Raw API dumps untracked; company-name sanitizer runs before each commit. Draft locked note for target gef-basins written (attack waits for verdict C1).
- 2026-12-05 21:40 PT — Openness C1 done: P037-Q3/Q5 PARTIALLY SOLVED (densities by Abreu 2022; identities open). TARGET 1 `targets/gef-basins` launched with 6 roles: constructor A (no saddle connections via Cameron–Martin + mass transport), alternate constructor A2 (coefficient-Fubini + ergodic averages), constructor B (positive-probability loop/double-edge configuration ⇒ E N_z < 8/3), computation (GEF Monte Carlo of the Morse–Smale graph), killer (seeks an obstruction proving E N_z = 8/3), literature (novelty).
- 2026-12-05 21:45 PT — Attributed-problems search done: 26 problems attributed to Nazarov by others (12 solved, 4 partial, 9 open, 1 claimed); `catalog/ATTRIBUTED_INDEX.md`. It also recovered Nazarov's own archived "Unsolved problems" web page (11 problems, 2006–2010) — catalogued as source W001; launched W001 catalogue+openness and an independent openness check of the attributed problems.
- 2026-12-05 21:50 PT — Openness F done (STILL OPEN 12, PARTIALLY 2, SOLVED 5, UNCLEAR 1 after reclassifying an unrefereed claim). TARGET 2 `targets/backward-uniqueness` (P134-Q3, Nazarov–Zumbrun: can backward uniqueness fail for small-Lipschitz G?) launched: constructor A (geometric-eigenvalue spiral cascade + Kirszbraun), alternate constructor (different construction or obstruction), literature.
- 2026-12-05 22:10 PT — Openness D done (after policy: unrefereed AI-produced/machine-only claims → UNCLEAR; Reinhardt and symmetric Mahler claims thus UNCLEAR). TARGET 3 `targets/flotation-continuum` (P144-Q2: continuum of non-elliptic bodies homothetic to their bodies of flotation; constructors A = implicit function theorem, B = topological connected-zero-set route) and TARGET 4 `targets/nry-constant` (P139-Q2: the suspected constant 1/12 in NRY's auxiliary inequality is false; determine the sharp constant) launched.
- 2026-12-05 22:15 PT — Openness G done (STILL OPEN 12, PARTIALLY 13, UNCLEAR 5, SOLVED 5; P120-Q3 solved by Durcik–Ivanisvili–Roos–Xie 2026 preprint; Weissler's conjecture P125-Q1 UNCLEAR). TARGET 5 `targets/lp-consensus` (P142-Q1, Amir–Nazarov–Peres Question 6.1: monotonicity in p of the ε-consensus time) launched: constructor (star counterexample + fixed-ε stretch), computation (simulation + graph search).
- 2026-12-05 22:25 PT — Openness E1 done (STILL OPEN 16, PARTIALLY 2, UNCLEAR 5, SOLVED 1). Observation (checker + coordinator check of normalization): Nazarov's 1993 conjecture C(E,Σ) ≤ A_δ e^{(π/2+δ)|E||Σ|} in the Amrein–Berthier–Nazarov inequality is false for intervals — classical prolate asymptotics give exponent π. P005-Q1 recorded as STILL OPEN in corrected form; TARGET 6 `targets/abn-constant` (rigorous refutation + novelty check) launched.
- 2026-12-05 22:30 PT — backward-uniqueness: constructor A claims a complete proof of B1 (backward uniqueness fails for small-Lipschitz G; explicit spiral cascade with A = diag(q^n)). Status: claimed, audit pending. Hostile audit + blind reconstruction launched.
- 2026-12-05 22:35 PT — Openness of attributed problems done (STILL OPEN 7, PARTIALLY 7, UNCLEAR 2, SOLVED 10; verdicts made consistent with the paper-based blocks). problems.yaml generator ready (twins merged; stable ids).
- 2026-12-05 22:40 PT — gef-basins: constructor A claims Theorem A (no saddle connections a.s.; E S(a_0) = 8/3; Palm E deg = 8; densities). Status: claimed, audit pending. Hostile audit + blind reconstruction launched.
- 2026-12-05 22:50 PT — flotation-continuum: constructor B (route R2) claims continuum many affine classes (Poincaré–Miranda + Whyburn; fixes minor gaps of the paper); hostile audit + blind reconstruction launched. Openness A1 done (SOLVED 7, PARTIALLY 3, STILL OPEN 5, UNCLEAR 8; P018-Q1 solved by Vasyunin–Volberg 2006; Iwaniec and separated-bump claims only in AI-assisted preprints → UNCLEAR). Checker's elementary negative answer to P077-Q2 recorded as our observation O1 in `targets/mini-observations` (audit pending).
- 2026-12-05 23:05 PT — Openness A2 done. problems.yaml generated (226 entries: 185 non-solved, 41 solved; stable ids N001–N226; targets linked). README index built (PDFs pending). Launched 8 problem-PDF writer subagents (batches b1–b8, `problems/batches/`). TARGET 7 `targets/maximal-lower-bound` (P089-Q2/P107-Q2: sharpness of (p/(p-1))^{1/p} for uncentered maximal functions; n=1 argument by the checker) launched: constructor A (verify/prove n=1, explore n=2) and alternate constructor + literature (independent n=1 proof, novelty).
- 2026-12-05 23:15 PT — backward-uniqueness: blind reconstruction (level 1) VALID — independent construction succeeded and constructor A's proof re-derived. Literature: NEW as far as we can tell (closest Miller 1973/74, linear time-dependent). Hostile audit pending. gef-basins literature: Theorem A (rigorous, with multiplicity) and Theorem B new; densities known (Abreu 2022).
- 2026-12-05 23:20 PT — FIRST VERIFIED RESULT: backward-uniqueness B1 (P134-Q3 answered negatively: backward uniqueness fails for small-Lipschitz G) — hostile audit VALID + blind reconstruction VALID (targets/backward-uniqueness/AUDIT.md). problems.yaml N182 marked verified. Paper writer launched (paper/backward-uniqueness/).
- 2026-12-05 23:25 PT — flotation-continuum: constructor A claims the full statement (continuous Lipschitz family, pairwise affinely non-equivalent for distinct s); separate hostile audit + blind reconstruction launched for A (B's audits continue).
- 2026-12-05 23:30 PT — nry-constant: constructor claims K1 (explicit hexagon beating 1/12) and K2 (sharp constant κ ≈ 0.0902866, root of an explicit sextic; computer-assisted interval certificate). Hostile audit + blind reconstruction launched.
- 2026-12-05 23:50 PT — W001 (Nazarov's unsolved-problems page) catalogued and checked: 8 STILL OPEN, 2 UNCLEAR, 1 SOLVED (Q8: Körner 1983 / Lukashenko 1978). problems.yaml now 237 entries (N227–N237 from W001); PDF writer b9 launched. Observation O5 (W001-Q3 literal form false) added to mini-observations. TARGET 8 `targets/energy-chain` (W001-Q7: uniform L^∞ bound for Nazarov's forced energy-preserving chain) launched: constructor A (invariant regions), killer (search for unbounded growth). gef-basins: constructor A2 gives a second proof of Theorem A.
- 2026-12-06 00:00 PT — lp-consensus: constructor claims L1 (star) and L2 (broom graph: even for fixed (2,3,1/4) the ratio E τ_3/E τ_2 is unbounded) — answering Amir–Nazarov–Peres Question 6.1 negatively in a strong form. Audits launched. gef-basins Theorem A: blind reconstruction VALID (hostile audit pending). backward-uniqueness: constructor B adds indefinite-A counterexample and positive results (A ≤ 0; A ≥ 0 with linear or C² gradient G); audits launched.
- 2026-12-06 00:05 PT — SECOND VERIFIED RESULT: flotation-continuum F-B (P144-Q2: the ANRSY construction yields continuum many pairwise affinely non-equivalent convex non-elliptic planar bodies homothetic to their bodies of flotation) — hostile audit VALID with two minor fixes (applied) + blind reconstruction VALID. The stronger F-A (continuous family; distinct s non-equivalent) is under audit.
- 2026-12-06 00:10 PT — Paper `paper/backward-uniqueness/main.pdf` (10 pp., "Backward non-uniqueness for a degenerate evolution equation with a Lipschitz nonlinearity", author Paata Ivanisvili) written; two independent paper audits launched.
- 2026-12-06 00:32 PT — flotation-continuum F-A VERIFIED (complete answer to P144-Q2: Lipschitz family K_s, pairwise affinely non-equivalent; hostile audit VALID with fixes F1–F4 applied + blind reconstruction VALID with an independent proof of the key lemma). Paper writer launched (paper/flotation-continuum/). backward-uniqueness paper: audit 2 PASS WITH MINOR REVISIONS (audit 1 pending). Problem PDFs: batches b1–b4, b6–b8 done (194 PDFs linked).
- 2026-12-06 00:40 PT — All 195 non-solved problem PDFs built and linked in README. SECOND WAVE launched (note-writer + constructor A each, template targets/LAUNCH_TEMPLATE.md): gef-normality (P064-Q1/Q2/Q3), jlm-constants (P067-Q6), nodal-variance (P127-Q1), chemotaxis-bound (P126-Q2/Q1), nazarov-q11 (W001-Q11), cww-constant (P135-Q1/Q2).
- 2026-12-06 00:45 PT — gef-basins THEOREM A VERIFIED (hostile audit VALID WITH FIXES F1–F4 applied + blind reconstruction VALID): a.s. no saddle–saddle connections for the GEF potential; E S(a_0) = 8/3 with multiplicity; Palm E deg(max) = 8 (partial result toward NSV Q12.3; Theorem B on N_z pending). backward-uniqueness paper: both paper audits PASS WITH MINOR REVISIONS; revisions in progress. Problem PDFs batch b5 done (all batches complete).
- 2026-12-06 00:55 PT — gef-basins killer instead CONFIRMED Theorem B's mechanism: explicit robust double-adjacency configuration g_δ = (z²+1)e^{−(1/2+δ)z²+z⁴} (degree-2 maximum) ⇒ E N_0 < 8/3; corrected the M-part (needs skeleton loops, e.g. g = z e^{cz}, ~8% of maxima) ⇒ Palm E M < 8. Loop saddles remain open (not needed). nry-constant and abn-constant blind reconstructions VALID; lp-consensus hostile audit VALID (B with one fix applied).
- 2026-12-06 01:00 PT — lp-consensus VERIFIED (Amir–Nazarov–Peres Question 6.1 answered negatively, even for fixed (p_1,p_2,ε) = (2,3,1/4); hostile audit A VALID / B VALID with fix + blind reconstruction VALID for both). problems.yaml N217 verified. Paper writer launched (paper/lp-consensus/). backward-uniqueness paper revised; re-reviews running.
- 2026-12-06 00:50 PT — FIRST FINAL PAPER: paper/backward-uniqueness (10 pp.) passed two independent paper audits (both PASS after minor revisions). Problem PDF N182 "Our progress" filled with the verified theorem.
- 2026-12-06 00:58 PT — abn-constant: AB1 VERIFIED (Nazarov's π/2 conjecture false; sharp exponent π for intervals) — high folklore risk (cf. Kulikov 2026), to be presented as a remark; AB3 VERIFIED (exponent 2π+δ when one set is an interval). Hostile auditor points out the sharp π for one interval follows from Tikhonov–Yuditskii (Constr. Approx. 2020) — round-2 constructor writing it up. backward-uniqueness constructor B claims: blind reconstruction VALID (hostile pending).
- 2026-12-06 01:00 PT — nry-constant VERIFIED (sharp constant κ ≈ 0.0902866 in NRY's auxiliary inequality; 1/12 false; hostile audit K1, K2 VALID with an independent exact-rational certificate + blind reconstruction VALID with an independent proof). problems.yaml N120 verified. Paper writer launched (paper/nry-constant/).
- 2026-12-06 01:08 PT — Paper paper/flotation-continuum (12 pp., "A continuous family of pairwise affinely non-equivalent planar bodies homothetic to their convex bodies of flotation") written; two paper audits launched. energy-chain killer: no counterexample, numerical sup ≈ 1.446 (bounded), mechanism near the boundary.
- 2026-12-06 01:12 PT — backward-uniqueness: constructor B's further results VERIFIED (hostile + blind): counterexamples with A = multiplication by s, compact diagonal A, and the indefinite kinetic A = ξ₁/⟨ξ⟩; backward uniqueness for A ≤ 0 (any Lip < 1); for A ≥ 0 injective with small linear or C² gradient G (C¹ solutions). Paper v1 archived; v2 with these additions in preparation.
- 2026-12-06 01:18 PT — jlm-constants: constructor claims the exact JLM constant for α ∈ (1/2,1): lim R^{1−2α} log P(|n(R)−R²| > δR^α) = −δ²/(2c_1), c_1 = ζ(3/2)/(4√π) (Gaussian moderate deviations via a decoupling lemma + Gärtner–Ellis). Literature check, hostile audit, blind reconstruction launched (variance constant normalization flagged). lp-consensus computation: broom ratio ≈ n^0.79; reverse comparison also fails numerically.
- 2026-12-06 01:20 PT — gef-basins Monte Carlo (8,000 GEF samples): E S = 2.6668±0.0006 ✓ 8/3, E deg = 8.0003 ✓ 8; double edges ~1 per 10^6 saddles ⇒ 8/3 − E N ≈ 2e-6 (tiny but positive); E M = 7.9223 (deficit from skeleton loops/"bridges"). Theorem B proof awaits constructor B + killer's explicit configurations.
- 2026-12-06 01:25 PT — maximal-lower-bound: constructor A claims M1 (c_1(p) = p/(p−1): Lerner's constant sharp on R) and M2 (c_2(p) = p/(p−1) for rectangles in R² via diagonal strips) + c_n ≤ (p/(p−1))^{⌈n/2⌉}. Audits launched.
- 2026-12-06 01:28 PT — Paper paper/lp-consensus (14 pp., "Consensus times of asynchronous ℓ^p-energy minimization are not monotone in p") written; two paper audits launched. Flotation paper: audit 1 PASS WITH MINOR REVISIONS (audit 2 pending).
- 2026-12-06 01:30 PT — abn-constant: AB3′ claimed (sharp exponent π when one set is an interval, via Tikhonov–Yuditskii's sharp Remez inequality); audits launched. maximal-lower-bound: alternate constructor independently proves M1; literature NEW; same diagonal-band mechanism for n=2 (conditional), supporting constructor A's M2 claim.
- 2026-12-06 01:38 PT — Paper paper/nry-constant (13 pp., "The best constant in an auxiliary inequality of Nazarov, Ryabogin and Yaskin on centers of mass", with certificate code) written; two paper audits launched. jlm-constants blind reconstruction VALID (variance constant c_1 = ζ(3/2)/(4√π) confirmed by exact Bessel series). energy-chain: constructor A proved only global existence with linear growth bound; missing lemma ML1 isolated; round 2 launched.
- 2026-12-06 01:45 PT — chemotaxis-bound: constructor claims the γ-free L^∞ bound of KNRY Remark 6.3 is false (≳ γ^{1/2}/T for general data, γ^{1/4}T^{−1/2} radial) and a radial lower bound for Q1; audits launched. gef-basins Theorem B claimed by constructor B (computer-assisted robust configurations); audits launched. jlm-constants: moderate deviations NEW (literature).
- 2026-12-06 01:48 PT — nodal-variance: constructor claims Var N(f_n) ≤ C n^{7/2} for random spherical harmonics (improving n^{4−2/15}); audits launched.
- 2026-12-06 01:52 PT — nazarov-q11 (Nazarov's own problem 11): constructor claims a negative answer with an explicit counterexample on the circle (and on R); audits + literature launched.
- 2026-12-06 02:05 PT — abn-constant AB3′ VERIFIED (sharp exponent π in the Amrein–Berthier–Nazarov inequality when one set is an interval; corollary of Tikhonov–Yuditskii 2020; hostile + blind VALID). AB1 (π/2 conjecture false for intervals) is essentially known (Reznikov 2010) — credited, not claimed. Short note paper launched (paper/abn-constant/). Flotation paper: both audits PASS WITH MINOR REVISIONS → revising. lp-consensus paper audit 1 PASS WITH MINOR REVISIONS. backward-uniqueness paper v2 (20 pp.) written → two paper audits running.
- 2026-12-06 02:15 PT — jlm-constants VERIFIED (exact JLM constant −δ²/(2c_1), c_1 = ζ(3/2)/(4√π), for α ∈ (1/2,1): Gaussian moderate deviations for GEF zero counts; hostile VALID WITH FIXES (applied) + blind VALID; literature NEW). N076 updated; paper writer launched. nazarov-q11 blind VALID for the counterexamples. mini-observations blind: O1, O4, O5 VALID; O2 literal VALID, and stronger O2′ (even κ(c)|E|^c fails) found. Flotation paper revised; re-reviews running. nry paper audit 1 PASS WITH MINOR REVISIONS.
- 2026-12-06 02:25 PT — SECOND FINAL PAPER: paper/flotation-continuum (12 pp.) passed two independent paper audits (both PASS after minor revisions). N124 progress section filled. backward-uniqueness v2: paper audit 1 PASS WITH MINOR REVISIONS (audit 2 pending). lp-consensus paper revising (both audits PASS WITH MINOR REVISIONS; Table 1 re-run).
- 2026-12-06 02:33 PT — nazarov-q11 VERIFIED (Nazarov's problem 11 answered negatively: explicit f, g ∈ L^p (p<2) on the circle with complementary spectra, f\bar g ∈ L^∞, ∫ f\bar g = 1; also on R; f\bar g ≡ 1 families exist iff 1/p+1/q > 1; hostile + blind VALID). Equivalence with hereditary completeness and positive results: blind reconstruction launched. abn-constant note written (7 pp.); two paper audits running. backward-uniqueness v2: audit 2 PASS, audit 1 minor wording → revising.
- 2026-12-06 02:40 PT — nodal-variance VERIFIED (Var N(f_n) ≤ C n^{7/2} for random spherical harmonics, improving n^{4−2/15}; spherical adaptation of BMM; hostile VALID WITH FIXES (attribution) + blind VALID). N096 updated; note paper launched. chemotaxis-bound blind VALID (hostile pending). nry paper revising (certificate exactness fix). backward-uniqueness v2 revised; final confirmations running.
- 2026-12-06 02:47 PT — backward-uniqueness paper VERSION 2 FINAL (21 pp., "Backward uniqueness and non-uniqueness for a degenerate evolution equation"; two paper audits PASS). N182 updated. gef-basins Theorem B: hostile audit VALID WITH FIXES (independent interval re-certification in two libraries); blind pending.
- 2026-12-06 02:50 PT — mini-observations VERIFIED (hostile + blind): O1 (one-sided bump insufficient; folklore-level), O2′ (BNS "ideal" level-set bound fails even up to constants: κ(c)=0), O4 (Lerner-type inequality fails at p = n/(n−2) for balls), O5 (literal W001-Q3 false). N018, N023, N146, N231 updated. Combined short note launched (paper/mini-observations/).
- 2026-12-06 02:55 PT — nazarov-q11: claims (4) equivalence with hereditary completeness and (5) positive results also VERIFIED (blind VALID + hostile VALID). Paper writer launched (paper/nazarov-q11/). nry paper revised (exact certificate); re-reviews running.
- 2026-12-06 02:58 PT — gef-normality: constructor claims Q1, Q2 YES (cumulant bounds via new Lemma M: R^ασ → ∞ ⇒ normality for C^α, every Lipschitz h normal) and Q3 answers per interpretation (L^p yes; weak L^p sharp condition; Besov no); hostile audit (+literature) and blind reconstruction launched. maximal-lower-bound: hostile audit M1, M2 VALID (blind pending). abn note: audit 1 PASS WITH MINOR REVISIONS.
- 2026-12-06 03:02 PT — THIRD FINAL PAPER: paper/nry-constant (14 pp., exact certificate) passed two independent paper audits. N120 progress filled. jlm-constants paper written (16 pp.); two paper audits running.
- 2026-12-06 03:05 PT — cww-constant: constructor claims rigorous enclosure 1.286112477243 ≤ c ≤ 1.286114748407 for the CWW Bellman constant (previous 1.257–2.396; upper bound conditional on the paper's computer-assisted identity on [0,1]); 𝔹 within 3.72e-7 everywhere; √3 sharp. Hostile audit (+literature) and blind reconstruction launched.
- 2026-12-06 03:08 PT — energy-chain round 2: √t growth bound (sup u ≤ 3/4 + √(9/16 + 1.122t)) claimed; uniform bound needs a time-averaged lemma (ML-Ψ). Audits of the partial results + round-3 constructor launched.
- 2026-12-06 03:10 PT — maximal-lower-bound M1, M2 VERIFIED (Lerner's constant (p/(p−1))^{1/p} sharp on R and for rectangles in R²; hostile + blind VALID; blind used an independent "Swiss cheese" construction). N024 updated. Round-2 constructor for all n ≥ 3 launched (paper after it returns).
- 2026-12-06 03:20 PT — Papers: nodal-variance (12 pp.) and mini-observations (9 pp.) written, two paper audits each launched; jlm-constants audit 1 PASS WITH MINOR REVISIONS; abn-constant both audits PASS WITH MINOR REVISIONS → revising; lp-consensus revised (Table 1 corrected with 40,000 runs) → re-reviews running.
- 2026-12-06 03:33 PT — FOURTH FINAL PAPER: paper/abn-constant (7 pp. note) passed two independent paper audits. N131 progress filled. lp-consensus: audit 2 re-review PASS (audit 1 pending). gef-normality: hostile audit VALID, literature NEW (blind pending).
- 2026-12-06 03:36 PT — gef-basins THEOREM B VERIFIED (E N_z < 8/3 and E M < 8 via robust double edges and bridges, computer-assisted; hostile VALID WITH FIXES + blind VALID with independent configurations certified in 128-bit interval arithmetic). NSV Question 12.3 answered NEGATIVELY as stated; correct identities (Theorem A) proved. N065, N067 updated. Paper writer launched (paper/gef-basins/).
- 2026-12-06 03:38 PT — FIFTH FINAL PAPER: paper/lp-consensus (14 pp.) passed two independent paper audits. N217 progress filled.
- 2026-12-06 03:40 PT — chemotaxis-bound VERIFIED (KNRY Remark 6.3's γ-free L^∞ bound is false; radial Q1 lower bound; hostile + blind VALID, fixes applied; novelty NEW). N178, N179 updated. Paper writer launched.
- 2026-12-06 03:42 PT — SIXTH FINAL PAPER: paper/jlm-constants (16 pp.) passed two independent paper audits. N076 progress filled. energy-chain partial results: hostile audit VALID (blind pending). mini-observations note: audit 1 PASS WITH MINOR REVISIONS.
- 2026-12-06 03:46 PT — maximal-lower-bound round 2 claims c_n(p) = p/(p−1) for all n (two proofs); audits launched. nazarov-q11 paper (12 pp.) written; two paper audits launched.
- 2026-12-06 03:50 PT — energy-chain partial results VERIFIED (global existence/uniqueness; sup u ≤ 1+t; sup u ≤ 3/4 + √(9/16 + 1.122t)); uniform bound open (round 3 running). N235 updated. Paper revisions in progress: mini-observations, nodal-variance (both audits PASS WITH MINOR REVISIONS).
- 2026-12-06 04:00 PT — SEVENTH FINAL PAPER: paper/mini-observations (9 pp.) passed two independent paper audits. N018, N023, N146, N231 progress filled. cww-constant hostile audit VALID (blind pending).
- 2026-12-06 04:03 PT — THIRD WAVE launched (note-writer + constructor A each): smooth-backward-uniqueness (P134-Q2), basin-tails (P037-Q4), nazarov-q9 (W001-Q9), lp-boundary (P142-Q2), lpp-weights (P121-Q2), mps-inequality (P007-Q1).
- 2026-12-06 04:35 PT — gef-normality Q1, Q2 VERIFIED (asymptotic normality of GEF zero linear statistics for C^α test functions with R^ασ → ∞; every Lipschitz h normal; cumulant bounds; hostile + blind VALID, blind via a different mechanism). N070, N071 updated. Blind check of the Q3 items (weak-L^p sharpness, Besov counterexample) launched; paper after it. chemotaxis paper (13 pp.) written; two paper audits running. nodal-variance paper: audit 2 re-review PASS.
- 2026-12-06 04:40 PT — EIGHTH FINAL PAPER: paper/nodal-variance (12 pp.) passed two independent paper audits. N096 progress filled. nazarov-q11 paper revised (PRY credit narrows novelty); re-reviews incl. a novelty check running.
- 2026-12-06 04:42 PT — energy-chain round 3: site-wise all-time bound u_k ≤ 1 + 1.2√(k+5) and constant-forcing results (exponential convergence, boundedness for c+ℓ² data) claimed; audits launched. Uniform bound remains open.
- 2026-12-06 04:50 PT — maximal-lower-bound FULLY VERIFIED: c_n(p) = p/(p−1) for all n (Lerner/IJN constant sharp in every dimension; hostile + blind VALID for the n-dimensional Swiss cheese). N024 updated. Paper writer launched. gef-basins paper (22 pp.) written; two paper audits running. nazarov-q11: audit 2 re-review PASS WITH MINOR REVISIONS (cite Miamee 1993; novelty stands).
- 2026-12-06 04:55 PT — gef-normality FULLY VERIFIED (Q1, Q2 yes; Q3 answered per reading incl. sharp weak-L^p example and Besov counterexample). N072 updated. Paper writer launched. chemotaxis paper: audit 1 PASS WITH MINOR REVISIONS.
- 2026-12-06 04:57 PT — lp-boundary: partial results claimed (p=2 n^4 log(1/ε) bound without log n or |B|; degree ≤ 2 any p; pinned-cycle lower bound showing sharpness in n and ε for p ≥ 3; interior-only bound; reduction to a per-scale lemma); hostile audit (+literature vs Gan–Peres–Zuo) and blind reconstruction launched.
- 2026-12-06 04:10 PT — energy-chain C1–C4 VERIFIED (hostile: C1, C2, C4 VALID, C3 VALID WITH FIXES — cone wording F1 applied; blind: C2, C3, C4
  VALID): every site bounded for all time, u_k ≤ 1 + 1.2√(k+5) for any forcing; constant forcing: exponential relaxation on cones j ≤ vt,
  v < c/ln 2, and ℓ²(2^{−k}) contraction. Uniform bound still open. Launched: blind check of the hostile-only items (C2′, C4(c)(d), C5, C6,
  ML-T), literature check, paper writer (paper/energy-chain/), round-4 constructor D. N235 updated. nazarov-q11 paper: audit 1 re-review
  PASS (novelty confirmed; refutes PRY Remark 3.8); audit 2 re-review pending. Timestamp erratum added at the top of this log; STATE.md
  refreshed. Problem PDFs: "Our progress" header lines of the nine final-paper problems fixed (N018, N023, N076, N096, N120, N131, N146,
  N217, N231); sync of ten verified-but-unfilled problems launched (N024, N065, N067, N070–N072, N178, N179, N229, N235).
- 2026-12-06 04:14 PT — cww-constant: blind reconstruction (level 1) — lower bound VALID (independent c ≥ 1.286112477438929), "no αΦ+β piece on
  (0,√3)" VALID, upper bound c ≤ 1.286114748407 INCONCLUSIVE (no error found; not independently reproduced). ⇒ c ≥ 1.286112477243 and
  the structural proposition VERIFIED; N033, N034 updated. Level-2 blind reconstruction of the upper bound (own verifier) and the paper
  writer (paper/cww-constant/, upper bound in a separable section) launched. Repository: target computation logs/outputs (*.log, *.out,
  171 files, 0.45 MB) un-ignored as verification evidence; the CWW certificate rf2f.npz is now tracked.
- 2026-12-06 04:15 PT — chemotaxis paper: audit 2 PASS WITH MINOR REVISIONS (7 expository/numerics fixes; own solver matches the paper's peaks within 0.15%). Both audits minor; reviser launched (then confirmations).
- 2026-12-06 04:16 PT — maximal-lower-bound paper written (12 pp., "Sharpness of Lerner's lower bound for uncentered maximal functions in all dimensions"); two independent paper audits launched.
- 2026-12-06 04:16 PT — gef-basins paper: audit 1 PASS WITH MINOR REVISIONS (no mathematical error; all certification scripts reproduce; 7 local fixes incl. a missing ∇U ≠ 0 cover in check (d)). Revisions wait for audit 2.
- 2026-12-06 04:20 PT — gef-basins paper: audit 2 PASS WITH MINOR REVISIONS (independent Kac–Rice, Melnikov and Monte Carlo checks agree; walls regenerate bit for bit). Reviser launched for both lists (adding the missing ∇U ≠ 0 tube cover to cert_N.py).
- 2026-12-06 04:25 PT — lp-boundary blind reconstruction (level 1): T1 (p=2, 2n⁴⌈log₂(1/ε)⌉, no |B|), C1 (degree ≤ 2 in G; wording fixed — false with '≤ 2 interior neighbours' for p<2), Prop. L (cycle lower bound n³ log(1/ε)), T3 (reduction) VALID; T2, T4 INCONCLUSIVE (rest on unrefereed GPZ Prop. 3.9 and inequalities (U), (Br)). Hostile audit pending.
- 2026-12-06 04:26 PT — energy-chain: blind check of C2′, C4(c)(d), C5 (dam regress), C6 (no comparison principle), ML-T all VALID ⇒ every round-3 item verified; small missing steps recorded in AUDIT.md for the paper.
- 2026-12-06 04:29 PT — Problem PDFs synced with verified results (headers + Our progress sections, 'paper in preparation'): N024, N065, N067, N070, N071, N072, N178, N179, N229, N235; README index rebuilt.
- 2026-12-06 04:32 PT — lp-boundary hostile audit + literature: all six claims VALID (T1, C1, Prop. L, T2, T4, T3; novelty NEW except T3's technique); edits F1–F6. ⇒ T1, C1 (degree ≤ 2 in G), Prop. L (n ≥ 33), T3 VERIFIED (N218 updated). T2/T4 (blind inconclusive: GPZ inputs) → level-2 blind launched with the auditor's new corollaries F3(a) (p = 2: 4n³D⌈log₂(1/ε)⌉, removing the log asked about in GPZ Rem. 5.6) and F3(b). Paper writer launched (paper/lp-boundary/, pending items separable).
- 2026-12-06 04:45 PT — gef-normality paper written (18 pp.); two paper audits launched. Scope re-check: Lemma M (paper Thm 1.5) and Thm 1.3(a),(b) were hostile-verified but not reconstructed blind — level-1 blind check launched; AUDIT.md conclusion qualified.
- 2026-12-06 04:46 PT — maximal-lower-bound paper: audit 1 PASS WITH MINOR REVISIONS (proof correct and complete; quotations exact; no earlier answer; 6 local fixes). Revisions wait for audit 2.
- 2026-12-06 04:49 PT — nazarov-q9 (W001-Q9, fancy maximal function): constructor A claims the answer is NO (dyadic-digit partition with λ_t = 2^{−t}; |{M > A}| ≥ 1/2 with Σ‖f_t‖₁ = 1; c log log K − C′ ≤ C(K) ≤ C log K). Hostile audit + literature and blind reconstruction launched. N237: claimed, audit pending.
- 2026-12-06 05:35 PT — NINTH FINAL PAPER: paper/gef-basins (23 pp.) passed two independent paper audits (audit 2 re-review PASS; audit 1 PASS after one more wording fix on the bridge-rate denominator). The new ∇U ≠ 0 tube cover keeps check (d) valid for all f. N065, N067 progress updated (paper final).
- 2026-12-06 05:42 PT — Batch of results:
  - nazarov-q9 VERIFIED (hostile VALID; blind VALID with its own different counterexample): **Nazarov's problem 9 (fancy maximal function)
    has a negative answer**; c log log K − C′ ≤ C(K) ≤ C log K. New finding F1 (hostile auditor): C(K) ≍ log K — its own hostile audit and
    blind reconstruction launched; paper writer launched (F1 section separable). N237 verified.
  - cww-constant upper bound c ≤ 1.286114748407 VERIFIED (level-2 blind, independent verifier) ⇒ full enclosure verified (conditional on
    NVV's computer-assisted identity on [0,1]); paper written (17 pp.); two paper audits launched. N033, N034 updated.
  - lp-boundary T2, T4 VERIFIED (level-2 blind re-derived the GPZ inputs) and F3(a),(b) VERIFIED (p = 2: 4n³D⌈log₂(1/ε)⌉, settling GPZ
    Remark 5.6 at p = 2); paper written (21 pp.); two paper audits launched. N218 updated.
  - gef-normality: blind check of Lemma M, Thm 1.4(a),(b) VALID ⇒ all claims verified (N072 restored); paper audit 1 PASS WITH MINOR
    REVISIONS (misattributed Hölder step, a constant in Lemma 3.4, notation); audit 2 pending.
  - maximal-lower-bound: paper audit 2 PASS WITH MINOR REVISIONS; reviser launched for both lists.
  - energy-chain: paper written (21 pp.); literature check (C4(a)(b) known from Barbato–Flandoli–Morandin 2010; C1, C3 partially known; B1,
    B2, C2, C5, ML-T new); writer resumed to incorporate credits and finalize Section 6. Round-4 constructor D: front-stability reduction
    (ML-W), unaudited.
  - smooth-backward-uniqueness (P134-Q2): constructor A claims backward uniqueness for analytic 𝒢 (any self-adjoint A, incl. Boltzmann form)
    and for linear 𝒢; hostile audit + literature and blind reconstruction launched. N181: claimed.
  - mps-inequality (P007-Q1): open; partial claims (C(1) = lim C(Δ); C(Δ) ≤ 2/π² on [1,2); Nazarov's step fails at Δ = 1); hostile audit and
    blind reconstruction launched. N138: claimed.
- 2026-12-06 05:43 PT — chemotaxis paper: all 15 revisions applied (13 pp., new code/ folder); confirmations by both audits launched. gef-normality paper: audit 2 PASS WITH MINOR REVISIONS (Hölder-step credit; §7.1 is a sketch); reviser launched for both lists.
- 2026-12-06 05:53 PT — maximal-lower-bound paper: revisions from both audits applied (12 pp.); both auditors re-reviewing.
- 2026-12-06 05:54 PT — nazarov-q9 F1 (C(K) ≍ log K): blind reconstruction VALID (own proof: hindsight diagonal + linearity of expectation; also the span version ≍ log log Λ). Hostile audit of F1 pending.
- 2026-12-06 05:54 PT — energy-chain paper finalized for audit (23 pp.; literature credits added: BFM 2010 for the contraction and ratio-1/2 identity, CFP for ratio 1, Kamke condition; Section 6 integral); two independent paper audits launched.
- 2026-12-06 05:58 PT — gef-normality paper: revisions from both audits and the blind check applied (18 pp.); both auditors re-reviewing.
- 2026-12-06 06:00 PT — lpp-weights (P121-Q2) constructor timed out without output; relaunched (note first, incremental saves, time-boxed).
- 2026-12-06 06:01 PT — basin-tails (P037-Q4) constructor timed out without output; relaunched (lower bound first, time-boxed, incremental saves). maximal-lower-bound: audit 1 re-review PASS.
- 2026-12-06 06:05 PT — TENTH FINAL PAPER: paper/maximal-lower-bound (12 pp.) passed two independent paper audits (both re-reviews PASS; novelty re-confirmed against later work [PD], [Le2]). N024 updated (paper final).
- 2026-12-06 06:12 PT — ELEVENTH FINAL PAPER: paper/gef-normality (18 pp.) passed two independent paper audits (both re-reviews PASS). N070–N072 updated (paper final). smooth-backward-uniqueness: blind reconstruction VALID for Theorem A (analyticity in time), Cor. B/C (backward uniqueness for analytic 𝒢, Boltzmann form) and Theorem L (linear 𝒢); hostile audit pending.
- 2026-12-06 06:16 PT — Problem PDFs N033, N034, N218, N237 synced with verified results (paper in preparation); README index refreshed.
- 2026-12-06 06:20 PT — smooth-backward-uniqueness (P134-Q2) VERIFIED (hostile VALID, one remark wording fix; blind VALID): backward uniqueness for real-analytic 𝒢 with any bounded self-adjoint A (incl. indefinite; NZ's bilinear model for small solutions) via analyticity in time, and for linear 𝒢 with ‖L‖ < 1; general C^∞ case open (ML∞). Novelty NEW. N181 updated; paper writer launched.
- 2026-12-06 06:21 PT — nazarov-q9 paper written (19 pp.; F1 switchable). It contains unverified additions (ϑ^{±k} criterion, ℝ^d remark, second construction ≥ 3/4, sharpened submultiplicativity, explicit constants): hostile audit + blind reconstruction of these launched before the paper audits. cww paper: audit 1 PASS WITH MINOR REVISIONS (2 items); audit 2 pending.
- 2026-12-06 06:22 PT — nazarov-q9 F1 VERIFIED (hostile VALID WITH FIXES, cosmetic decimals; blind VALID): the best constant C(K) ≍ log K (span version ≍ log log Λ) — the order of growth is settled. N237 PDF/status updated. lp-boundary paper: audit 1 PASS WITH MINOR REVISIONS (attribution of the 4n³D bound to Thm A + trace bound).
- 2026-12-06 06:24 PT — cww paper: audit 2 PASS WITH MINOR REVISIONS (p = 22 decided: certified failure; reference issue; 'lower solution'; internal file reference in code). Reviser launched for both lists (adds a certified p = 22 failure script).
- 2026-12-06 06:28 PT — energy-chain paper: audit 1 PASS WITH MINOR REVISIONS (no mathematical error; scripts replay; 2 wording items). Revisions wait for audit 2.
- 2026-12-06 06:28 PT — TWELFTH FINAL PAPER: paper/chemotaxis-bound (13 pp.) passed two independent paper audits (both re-reviews PASS). N178, N179 updated (paper final).
- 2026-12-06 06:31 PT — mps-inequality blind reconstruction: P1, P2 (C(Δ) ≤ 2/π² on [1,2)), P3 (Nazarov's step fails at Δ = 1) VALID; hostile audit pending.
- 2026-12-06 06:33 PT — mps-inequality (P007-Q1) partial results VERIFIED (hostile VALID/VALID WITH FIXES + blind VALID): C(1) = lim C(Δ) (equivalence with Nazarov's constants), C(Δ) ≤ 2/π² on [1,2), Nazarov's step fails at Δ = 1 (bounded windows); credit Ingham 1950 (C_N(1) ≥ 1/(2H_N), uniform minimality). Question open. N138 updated. Check of the auditor's improvement C(Δ) ≤ 1/(2π) and the paper writer launched.
- 2026-12-06 06:34 PT — lpp-weights (P121-Q2) relaunch: constructor A claims the DKNPS theorems for countable atomic weights with exponential moments (Theorem A) and the necessity of an exponential upper tail for the e^{−δn} rate (Prop B). Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 06:45 PT — energy-chain paper: audit 2 PASS WITH MINOR REVISIONS (independent numerics reproduce the paper; [CFP2] λ = 2^{5/2}; a false heuristic sentence about θ < 1/2 cones). Both lists sent to the writer for revision.
- 2026-12-06 06:47 PT — nazarov-q9 paper additions: blind reconstruction VALID for all five (ϑ^{±k} criterion, ℝ^d, ≥ 3/4, exact submultiplicativity, explicit constants); hostile audit pending.
- 2026-12-06 06:48 PT — lp-boundary paper: audit 2 PASS WITH MINOR REVISIONS (independent simulations confirm all bounds; attribution/credit fixes; scaffolding comments). Both lists sent to the writer for revision.
- 2026-12-06 06:53 PT — mps-inequality: improvement C(Δ) ≤ 1/(2π) on [1,2) (and C_Z ≤ 1/π) VALID (independent blind proof + hostile check of the auditor's derivation, one minor fix). N138 updated.
- 2026-12-06 06:54 PT — nazarov-q9 paper additions VERIFIED (hostile VALID + blind VALID): negative answer also for λ_k = ϑ^{±k} (every ϑ > 1, previously open) and for approximate geometric progressions; negative in ℝ^d (balls, cubes); second construction (≥ 3/4); exact submultiplicativity; explicit constants. N237 updated. Writer applying pre-audit fixes; paper audits next.
- 2026-12-06 06:55 PT — lp-boundary and cww-constant papers: revisions applied (cww: p = 22 now certified to fail, code/p22_failure.py); four re-reviews by the original auditors launched.
- 2026-12-06 06:58 PT — smooth-backward-uniqueness paper written (15 pp., 'Analyticity in time and backward uniqueness for a degenerate evolution equation'); two paper audits launched.
- 2026-12-06 06:59 PT — energy-chain paper: revisions from both audits applied (23 pp.); both auditors re-reviewing.
- 2026-12-06 07:03 PT — nazarov-q9 paper ready (19 pp., all results verified; pre-audit fixes applied, checkers pass); two independent paper audits launched.
- 2026-12-06 07:06 PT — THIRTEENTH FINAL PAPER: paper/energy-chain (23 pp.) passed two independent paper audits (both re-reviews PASS). N235 updated (paper final).
- 2026-12-06 07:11 PT — basin-tails (P037-Q4) relaunch: lower bound exp(−½N² log N − 4N²) (robust flower configuration) and upper bound C exp(−c√N (log N)^{3/2}) (via NSV long gradient curves) claimed; exact order open. Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 07:13 PT — cww paper: audit 2 re-review PASS (audit 1 re-review pending). mps-inequality paper written (9 pp.); two paper audits launched.
- 2026-12-06 07:13 PT — cww paper: audit 1 re-review PASS WITH MINOR REVISIONS (state that 'p = 21 largest' is conditional on (N7)); applied; round-2 confirmation launched.
- 2026-12-06 07:15 PT — FOURTEENTH FINAL PAPER: paper/cww-constant (17 pp.) passed two independent paper audits (audit 2 re-review PASS; audit 1 PASS after round 2). N033, N034 updated (paper final).
- 2026-12-06 07:18 PT — lpp-weights hostile audit: Theorem A VALID WITH FIXES (cosmetic), Prop B VALID; novelty NEW. Blind reconstruction pending.
- 2026-12-06 07:21 PT — FIFTEENTH FINAL PAPER: paper/lp-boundary (21 pp.) passed two independent paper audits (both re-reviews PASS). N218 updated (paper final).
- 2026-12-06 07:25 PT — smooth-backward-uniqueness paper: audit 1 PASS WITH MINOR REVISIONS; Theorem L's method is classical (Lyubič; Agmon–Nirenberg) — novelty claim to be toned down; revisions after audit 2.
- 2026-12-06 07:42 PT — basin-tails hostile audit: lower bound VALID, upper bound VALID WITH FIXES (NSV Thm 1.4 numbering), Krishnapur remark VALID WITH FIXES; novelty NEW (modest). Blind reconstruction pending.
- 2026-12-06 07:51 PT — smooth-backward-uniqueness paper: audit 2 PASS WITH MINOR REVISIONS (Lemma 5.1 case M = 0); both lists sent to the writer (incl. Theorem L credit to Lyubič and Agmon–Nirenberg).
- 2026-12-06 07:51 PT — nazarov-q9 paper: audit 2 PASS WITH MINOR REVISIONS (state Thm 8.1/Cor 8.2 among the main results); both lists sent to the writer. mps paper: audit 2 PASS WITH MINOR REVISIONS (a false remark on jumps of C_N; wording); audit 1 pending.
- 2026-12-06 08:02 PT — basin-tails (P037-Q4) VERIFIED (hostile VALID/VALID WITH FIXES + blind VALID): exp(−½N² log N − 4N²) ≤ P(N_0 ≥ N) ≤ C exp(−c√N (log N)^{3/2}); exact order open. N066 updated; paper writer launched.
- 2026-12-06 08:04 PT — nazarov-q9 paper: revisions from both audits applied (Theorem C now states C(K) ≍ log K and log log Λ; 19 pp.); both auditors re-reviewing.
- 2026-12-06 08:11 PT — mps paper: audit 1 PASS WITH MINOR REVISIONS (false Remark 2.1, rounding direction in tables, references); both lists sent to the writer.
- 2026-12-06 08:12 PT — smooth-backward-uniqueness paper: revisions applied (16 pp.; Theorem L credited to Lyubič / Agmon–Nirenberg / companion paper); both auditors re-reviewing.
- 2026-12-06 08:17 PT — SIXTEENTH FINAL PAPER: paper/nazarov-q9 (19 pp.) — the negative answer to Nazarov's problem 9 (fancy maximal function), C(K) ≍ log K, ϑ^{±k}, ℝ^d — passed two independent paper audits (both re-reviews PASS). N237 updated (paper final).
- 2026-12-06 08:30 PT — SEVENTEENTH FINAL PAPER: paper/smooth-backward-uniqueness (16 pp.) passed two independent paper audits (both re-reviews PASS). N181 status updated.
- 2026-12-06 08:39 PT — lpp-weights (P121-Q2) VERIFIED (hostile + blind): DKNPS theorems extend to countable atomic weights with exponential moments; an exponential upper tail is necessary for the e^{−δn} rate. N211 updated; paper writer launched.
- 2026-12-06 08:40 PT — mps paper: revisions from both audits applied (10 pp.; Remark 2.1 replaced by a proved continuity bound; upper bounds rounded up); both auditors re-reviewing.
- 2026-12-06 08:45 PT — Problem PDFs N181, N138, N066 synced with verified results (N181 paper final; N138, N066 papers in preparation).
- 2026-12-06 08:49 PT — basin-tails paper written (13 pp.); two independent paper audits launched.
- 2026-12-06 08:59 PT — mps paper: audit 1 re-review PASS WITH MINOR REVISIONS (two table entries rounded to nearest instead of up); fixed (1.83239, 2.39406); round-2 confirmation launched.
- 2026-12-06 09:04 PT — EIGHTEENTH FINAL PAPER: paper/mps-inequality (10 pp.) passed two independent paper audits (both re-reviews PASS). N138 updated (paper final).
- 2026-12-06 09:08 PT — FOURTH WAVE launched (8 targets): salem-lp (W001-Q4), saw-maximal-paths (P121-Q1), beckner-cube (P117-Q1), gradient-curve-tail (P037-Q2), nonsmooth-decay (P134-Q1), nodal-concentration (P040-Q1), turan-constant (P004-Q5), five-conditions (P011-Q2). nazarov-q11 paper: the Miamee citation required by audit 2's re-review (left unapplied since 03:50 PT) applied with the optional wording fixes; round-2 confirmations launched. STATE.md refreshed.
- 2026-12-06 09:25 PT — lpp-weights paper written (20 pp.); two independent paper audits launched. basin-tails paper: audit 1 PASS WITH MINOR REVISIONS. nazarov-q11: audit 2 round 2 PASS.
- 2026-12-06 09:33 PT — nazarov-q11 paper: audit 1 round 2 PASS WITH MINOR REVISIONS — prior prediction-theory literature found (Urbanik 2000, Frank–Klotz 2002: interval cases of Theorem D); Theorem 6.4(a) appears to disprove the p = 2 case of Cheng–Miamee–Pourahmadi (PAMS 1998) Theorem 1 — independent blind + hostile check launched before adding it.
- 2026-12-06 09:39 PT — salem-lp (W001-Q4): constructor A finds the question already answered negatively by Bonami–Révész (arXiv:0707.3023; Amer. J. Math. 2009, Prop. 9, Rem. 15) — the openness check missed it; plus two possibly new variants. Hostile audit + literature launched to confirm before correcting the openness record.
- 2026-12-06 09:40 PT — beckner-cube (P117-Q1): constructor A claims the improved Beckner inequality on the Hamming cube for ALL p ∈ (1,2) (M_p satisfies the cube two-point inequality via a stochastic criterion + a Turán inequality for Hermite functions). Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 09:41 PT — basin-tails paper: audit 2 PASS WITH MINOR REVISIONS (1680 perturbed flowers confirmed; restrict a numerical robustness claim to N = 100; cite Lemma 5.1; quotation note); both lists sent to the writer.
- 2026-12-06 09:44 PT — turan-constant (P004-Q5): constructor A claims the sharp constant 4 when the frequency spread is small (Λ|I| = o(n)), A_2 = 2, and the exact Chebyshev conjecture near the polynomial limit; full question open (4 ≤ A_∞ ≤ 2e). Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 09:45 PT — nonsmooth-decay (P134-Q1): constructor A claims non-smooth bounded decaying solutions for every Lipschitz constant γ > 0 (A with non-closed range and some positive spectrum), dense non-differentiability, closed-range/A ≤ 0 dichotomy, L^p regularity thresholds; C¹ 𝒢 open. Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 09:52 PT — five-conditions (P011-Q2): constructor A proves (1.1) does not follow from the other four NTV conditions and realises 8 of 32 fail-patterns; N2, N3 open. Hostile audit + literature, blind reconstruction, and constructor B (N2, N3) launched.
- 2026-12-06 09:59 PT — nazarov-q11: the disproof of the p = 2 case of Cheng–Miamee–Pourahmadi (PAMS 1998) Theorem 1 VERIFIED (independent blind proof; product ≥ 1.0173 already for S = A★∖{0}); credits to Urbanik 2000 / Frank–Klotz 2002 / Miamee–Pourahmadi 1988 confirmed accurate. Reviser launched to add Remark rem:CMP, credits and references.
- 2026-12-06 10:00 PT — gradient-curve-tail (P037-Q2): constructor A proves P(ℓ_z > R) ≤ C R e^{−2R} (window 2R − log R ≤ Λ(R) ≤ C R^{8/5}), P(τ_z > t) = e^{−2t}, a Palm formula and sink-depth tail; spiral-crest improvement conditional. Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 10:04 PT — lpp-weights paper: audit 2 PASS WITH MINOR REVISIONS (simulations support both results; wording: order of the large weight, staircase corners, where the lower moment enters); both lists sent to the writer.
- 2026-12-06 10:08 PT — nonsmooth-decay blind reconstruction: N1, N2 (precise form), N3 VALID (singular set a dense G_δ). Hostile audit pending.
- 2026-12-06 10:13 PT — README links (request from Paata): our own papers now linked from the 'Our progress' column (29 rows → 21 committed paper PDFs, final / in preparation); scripts for verified literature links (scripts/check_links.py, scripts/merge_links.py; gen_problems_yaml.py preserves refs); six agents extracting and verifying DOI/arXiv links for the 42 SOLVED and 76 PARTIALLY SOLVED/UNCLEAR entries.
- 2026-12-06 10:14 PT — beckner-cube hostile audit: all claims VALID (Remark 7.3 with fixes), NEW for p ≠ 3/2; blind pending. five-conditions blind: N1 and the partial table VALID (sharper constants); hostile pending. nazarov-q11 round-3 revisions (14 pp.: prediction-theory credits, Remark 6.7 disproving CMP 1998 Thm 1 at p = 2) applied; final confirmations by both auditors launched.
- 2026-12-06 10:17 PT — W001-Q4 corrected to SOLVED: Bonami–Révész, Amer. J. Math. 131 (2009) 1065–1108 (DOI 10.1353/ajm.0.0065), found by the salem-lp target (our openness check had missed it). Openness block, OPEN_STATUS.md, problems.yaml (N232) and README updated.
- 2026-12-06 10:26 PT — NINETEENTH FINAL PAPER: paper/lpp-weights (21 pp.; DKNPS theorems for countable atomic weights with exponential moments; necessity of an exponential upper tail) passed two independent paper audits.
- 2026-12-06 10:27 PT — nodal-concentration (P040-Q1): constructor A claims c(ε) = c_γ ε^{3+γ} (from ε^15) and Var N ≤ C_γ n^{10/3+γ} (from our n^{7/2}). Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 10:31 PT — gradient-curve-tail blind reconstruction: (T) P(τ_z > t) = e^{−2t} and (L) P(ℓ_z > R) ≤ C R e^{−2R} VALID (own constant C < 34); hostile audit pending.
- 2026-12-06 10:32 PT — five-conditions hostile audit: N1, the gluing table and the necessary-features lemmas VALID (one published NTV proof gap repaired; the journal's 'one A_∞ weight suffices' remark found false); with the blind VALID ⇒ N1 and the partial table VERIFIED. N005 updated. Constructor B on N2/N3 running.
- 2026-12-06 10:33 PT — turan-constant hostile audit: TC1, Theorem A (lim_{κ→0} A_∞(κ) = 4), Theorem A′, Proposition 6.1 VALID; Theorem B VALID WITH FIXES; all NEW as far as we can tell. The exact conjecture M_n(r) = T_{n−1}(2r − 1) (only conjectural in the ledger) is FALSE for every n ≥ 3 (auditor's Proposition H, certified counterexamples; needs its own independent check). Blind reconstruction pending.
- 2026-12-06 10:38 PT — TWENTIETH FINAL PAPER: paper/basin-tails (13 pp.; exp(−½N² log N − 4N²) ≤ P(N_0 ≥ N) ≤ C exp(−c√N (log N)^{3/2}) for NSV Question 12.4) passed two independent paper audits (both re-reviews PASS).
- 2026-12-06 10:39 PT — nonsmooth-decay hostile audit: no fatal error; with the blind ⇒ Theorems 1–3, Prop 5, Lemma 5.2, Cor 6 VERIFIED (P134-Q1, Lipschitz version: bounded exponentially decaying solutions that are not Lipschitz, for every γ > 0 and every A with non-closed range and some positive spectrum; non-differentiable on a dense G_δ). Thm 7, Thm 9, Cor 10 and the auditor's C¹ extension (via Johanis–Zajíček 2025) hostile-only: second blind check launched; constructor applying fixes F1–F6.
- 2026-12-06 10:40 PT — Owner's instruction: every author line (papers, PDFs metadata, problem sheets, README paper links, citations of our own papers) now reads exactly "Curated by Paata Ivanisvili" (amsart via \NoCaseChange); 22 paper PDFs and 195 problem PDFs recompiled, page counts unchanged; rule added to targets/ROLES.md and STATE.md (commit 724d6d1). nazarov-q11: audit 2 round 3 PASS WITH MINOR REVISIONS (credit Urbanik's Theorems 3.1–3.2 in Remark 6.7; FK numbering = arXiv version); both applied, confirmation pending. Citation corrections from the link checks applied (Rahman–Virág arXiv:1402.0485; Aleksandrov–Peller Izv. Math. 84 (2020); H. Choi; Xu J. Math. Biol. 92 (2026); ILvHV arXiv:1811.05584 has no journal version).
- 2026-12-06 10:52 PT — Fifth wave: targets small-order-argument (P031-Q1 / N061, κ*(ρ) → 1 as ρ → 0 for coarse equidistribution of the argument; coordinator's route: flat window of H(t) = t∫_t^∞ n/τ², near/middle/far zero split, pointwise density bound on circles) and triangle-dissection (W001-Q2 / N230, equilateral triangle into 7 or other new numbers of congruent possibly disconnected pieces; exact-cover / SAT search with exact verification) launched.
- 2026-12-06 11:10 PT — README (owner's requests): (1) colored status disk at the end of every problem row (assets/status/*.svg; green 14 = solved by this project, half 18 = partial progress by this project, red 162 = open, yellow 43 = solved in the literature; green/half only for verified results; explicit `progress` field in problems.yaml; checked in a public code repository's rendering); (2) verified literature links merged: all 43 solved entries and 71/76 partial/unclear entries (225 links: 168 DOI, 55 arXiv, 3 other; 0 failing; authors cross-checked), 5 entries name no paper, 1 preprint left unlinked (only copy at a URL naming a company). Statuses N204 (green), N064 and N180 (half) updated after their audits. Citation fixes applied earlier (10:45).
- 2026-12-06 11:08 PT — TWENTY-FIRST FINAL PAPER: paper/nazarov-q11 (14 pp.; Parseval's identity for functions with disjoint spectra fails — negative answer to Nazarov's question W001-Q11, hereditary-completeness equivalence, and refutation of the p = 2 case of Cheng–Miamee–Pourahmadi 1998, Theorem 1) passed two independent paper audits (audit 2 round 4 PASS).
- 2026-12-06 11:08 PT — five-conditions constructor B: Theorem 1 (1.1) + (T0-1) ⇒ (1.2) with constant (16/3)Q + 3T (and symmetrically (1.3)), so the five NTV conditions are NOT independent; N3 reduced; 7 of 32 fail-sets impossible, 8 realised, 17 open. Unaudited — hostile audit and blind reconstruction launched.
- 2026-12-06 11:25 PT — Fifth wave extended: targets large-spaces (P014-Q3/Q4 / N141, N142; duality characterization of large spaces, believed false by the author; finite subsystems) and burgers-continuity (P046-Q4 / N171; continuity at t = 0 in H^r, 0 < r < 1/2, for critical fractal Burgers). saw-maximal-paths paused (unaudited reduction to a supercritical-percolation statement in d = 2). Citation fixes: N042 (the pivotal-condition counterexample is Lacey–Sawyer–Uriarte-Tuero, J. Funct. Anal. 263 (2012), arXiv:1001.4043, not arXiv:1108.2319), Sartori's locators (Theorem 4.3 / Appendix A).
- 2026-12-06 11:25 PT — nonsmooth-decay second blind (level 2): Theorem 7 (with the Hörmander-condition fix), Theorem 9, Corollary 10 and the C¹ corollary of Theorem 1 (Johanis–Zajíček) VALID ⇒ all nonsmooth-decay claims VERIFIED. gradient-curve-tail second blind: Lemma I (travel time independent of the sink environment) and E ℓ_0 = π/4 VALID, Theorem 1′ VALID WITH FIXES ⇒ VERIFIED: P(ℓ_z > R) ≤ C R⁴ e^{−4R}, window 4R − 4 log R − C ≤ Λ(R) ≤ C R^{8/5}; paper writer launched.
- 2026-12-06 11:47 PT — beckner-cube paper written (12 pp., 'Improved Beckner inequalities on the Hamming cube for all exponents between 1 and 2'); two paper audits launched, plus a blind check of the three statements the writer added beyond the verified list (cube Poincaré-type Corollary 1.2(b), direct p = 3/2 proof, Proposition 6.2 on the dual function).
- 2026-12-06 11:50 PT — small-order-argument (P031-Q1 / N061): constructor A claims the NS04 conjecture with a linear rate, κ*(ρ) ≥ 1 − 86ρ (per-circle counting lemma via bounded variation of 1/F′ and the rational structure of the middle zeros; averaging over log r), and κ*(ρ) < 1 for every ρ ∈ (0,1) (Fryntov-type example on the complementary sector, deficit ≥ exp(−3.85/ρ − 3.5)). Hostile audit + literature and blind reconstruction (level 2) launched.
- 2026-12-06 11:48 PT — N005 ANSWERED: five-conditions round 2 hostile audit VALID (with blind VALID) ⇒ the five Nazarov–Treil–Volberg conditions for two-weight Haar multipliers are NOT independent: (1.1) + (T0-1) ⇒ (1.2) with constant (16/3)Q + 3T (mirror for (1.3)); the list reduces to three mutually independent conditions. New as far as we can tell. Paper launched; auditor's extra table cells and the (N3) reductions sent to a blind check.
- 2026-12-06 12:05 PT — burgers-continuity (P046-Q4 / N171): constructor A claims YES — for H^r data on the circle, 0 < r < 1/2, the KNS rough solution is continuous at t = 0 in H^r, with a uniform seminorm bound K_r (rarefaction half of the Gagliardo seminorm non-increasing; compression half controlled by a subdivision lemma and the Oleinik bound). Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 12:10 PT — five-conditions blind check C: the auditor's extra fail-sets VALID (table now 13 realised / 7 impossible / 12 open), Lemma 3.1 and Proposition 3.3 VALID. Its 'INVALID' for Proposition 3.2 concerned a mis-specified quantity (the coordinator's prompt used a different V); Proposition 3.2 with constructor B's V is re-checked blind.
- 2026-12-06 12:12 PT — gradient-curve-tail paper written (12 pp., 'Tails of the length of the gradient curve to the sink for the Gaussian entire function potential': P(ℓ_z > R) ≤ 1.5·10⁶ R⁴ e^{−4R}; travel time Exp(2) independent of the landscape at the sink; E ℓ_z = π/4); two paper audits launched.
- 2026-12-06 12:19 PT — small-order-argument hostile audit: Theorem A (κ*(ρ) ≥ 1 − 86ρ, the NS04 conjecture) VALID WITH FIXES, new as far as we can tell (C_A = 85.19); Theorem B VALID (κ* < 1 implicit in NS04; explicit bound new). Blind reconstruction pending.
- 2026-12-06 12:22 PT — nonsmooth-decay paper written (18 pp.); writer resumed for the second blind reconstruction's fixes before the paper audits.
- 2026-12-06 12:36 PT — five-conditions: Proposition 3.2 (relative A_∞ makes (T0-2) imply (T0-1)) VERIFIED by a corrected blind check (inclusive reading I ⊆ J); every statement planned for the paper is verified.
- 2026-12-06 12:38 PT — burgers-continuity hostile audit: Theorem A (H^r continuity at t = 0 for the KNS rough solution, 0 < r < 1/2) VALID, no fixes; new as far as we can tell. Blind reconstruction pending.
- 2026-12-06 12:40 PT — turan-constant (P004-Q5 / N129) VERIFIED partial: the sharp Turán constant is 4 in the polynomial-like regime (lim_{κ→0} A_∞(κ) = 4), with the sharp growth rate for every fixed ratio, and A_2 = 2; full question open. Blind check launched for Theorem B, Proposition 6.1 and the auditor's Proposition H (exact Chebyshev–Remez conjecture false for n ≥ 3).
- 2026-12-06 12:43 PT — N061 SOLVED (P031-Q1): small-order-argument blind reconstruction VALID (independent proof) + hostile VALID WITH FIXES ⇒ Nazarov–Sodin's conjecture κ(ρ) → 1 as ρ → 0 is true, with the linear rate κ*(ρ) ≥ 1 − 86ρ; also κ*(ρ) < 1 for every ρ ∈ (0,1). New as far as we can tell. Paper next.
- 2026-12-06 12:50 PT — N171 SOLVED (P046-Q4): burgers-continuity blind reconstruction VALID (independent proof) + hostile VALID ⇒ for the critical fractal Burgers equation on the circle with H^r data, 0 < r < 1/2, the KNS rough solution converges to u_0 in H^r as t → 0 (u ∈ C([0,∞); H^r), sup_t [u(t)]_r² ≤ K_r [u_0]_r²). New as far as we can tell. Paper launched.
- 2026-12-06 13:15 PT — turan-constant: Theorem B (local exactness), Proposition 6.1 (corrected bound) and Proposition H (the exact Chebyshev–Remez conjecture fails for every n ≥ 3; corrected range of h) VERIFIED by a second blind check; paper launched.
- 2026-12-06 13:32 PT — TWENTY-SECOND FINAL PAPER: paper/nonsmooth-decay (19 pp., 'Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity') passed two independent paper audits (both re-reviews PASS).
- 2026-12-06 13:46 PT — nodal-concentration (N087) VERIFIED partial: Theorem A, c(ε) ≳ ε⁹/log²(e/ε) in Nazarov–Sodin's exponential concentration (from ε^15), passed the hostile audit and the (relaunched) blind reconstruction. The ε^{3+γ} result and Var N ≤ n^{10/3+γ} depend on Lemma 7 (local Bezout bound), now under its own blind check.
- 2026-12-06 14:08 PT — nodal-concentration: Lemma 7 (local Bezout bound) passed its own blind check ⇒ Theorem C VERIFIED: Nazarov–Sodin's exponential concentration of the number of nodal domains of random spherical harmonics holds with c(ε) = c_γ ε^{3+γ} (from ε^15), and Var N(f_n) ≤ C_γ n^{10/3+γ} (improving our n^{7/2}). N087, N096 updated (optimal exponent open). Paper launched.
- 2026-12-06 14:15 PT — large-spaces: the constructor timed out without saving any file; relaunched with strict instructions (note from local catalogue first, incremental saving, 2.5 h time box).
- 2026-12-06 14:15 PT — TWENTY-THIRD FINAL PAPER: paper/five-conditions (15 pp., 'The five conditions of Nazarov, Treil and Volberg for two-weight Haar multipliers are not independent') passed two independent paper audits (both re-reviews PASS).
- 2026-12-06 14:23 PT — triangle-dissection (W001-Q2 / N230): SAT searches (grid-aligned pieces, side 5–14, 30-60-90 refinements, tilted lattice triangles, all heptiamonds and 11-iamonds) found no new admissible n; certified (DRAT-checked) finite impossibility results for side 7 and side 11; the question (n = 7) remains open. Target paused (unaudited computational results recorded as 'claimed').
- 2026-12-06 14:46 PT — TWENTY-FOURTH FINAL PAPER: paper/beckner-cube (13 pp., 'Improved Beckner inequalities on the Hamming cube for all exponents between 1 and 2') passed two independent paper audits (both re-reviews PASS).
- 2026-12-06 14:48 PT — large-spaces (N141, N142): constructor (relaunch) gives an exact reduction Q3 ⟺ (finite-dimensional core) + Q4, positive cases of both, and a sections principle for Q4 (interval sections uniformly M-large ⇒ 8M-large); neither question settled. Hostile audit and blind reconstruction launched.
- 2026-12-06 14:55 PT — TWENTY-FIFTH FINAL PAPER: paper/burgers-continuity (14 pp., 'On a question of Kiselev, Nazarov and Shterenberg: continuity in H^r, 0 < r < 1/2, for the critical fractal Burgers equation') passed two independent paper audits (both re-reviews PASS).
- 2026-12-06 14:56 PT — TWENTY-SIXTH FINAL PAPER: paper/gradient-curve-tail (13 pp., 'Tails of the length of the gradient curve to the sink for the Gaussian entire function potential'; now with the matching depth-tail lower bound, Lemma 4.7, verified) passed two independent paper audits.
- 2026-12-06 14:58 PT — TWENTY-SEVENTH FINAL PAPER: paper/small-order-argument (13 pp., 'On the coarse equidistribution of the argument of entire functions of small order'; Nazarov–Sodin's conjecture κ(ρ) → 1 with κ*(ρ) ≥ 1 − 86ρ) passed two independent paper audits.
- 2026-12-06 15:31 PT — TWENTY-EIGHTH FINAL PAPER: paper/nodal-concentration (19 pp., 'Exponential concentration of the number of nodal domains of random spherical harmonics: from ε^15 to ε^{3+γ}') passed two independent paper audits.
- 2026-12-06 15:44 PT — TWENTY-NINTH FINAL PAPER: paper/turan-constant (16 pp., 'On the sharp constant in Turán's lemma for exponential sums') passed two independent paper audits.
- 2026-12-06 15:48 PT — 29 final papers. Sixth wave launched: exp-sum-zeros (N125), turan-small-sets (N234), skeleton-topology (N068), bernoulli-factory (N185), zygmund-union (N132).
- 2026-12-06 15:53 PT — STATE.md reconstructed: an automated edit at 14:55 PT (find-next-bullet slicing) had cut its later sections (open problems, next steps, standing author rule, README rules, git); restored from commit b14f10d and updated to the current state (29 final papers, sixth wave).
- 2026-12-06 16:04 PT — large-spaces VERIFIED partial (hostile + blind): the Banach-space duality question (N141) is equivalent to a finite-dimensional core plus N142; positive cases of both; a sections principle for N142 (new as far as we can tell); the normed-space reading of N141 is trivially false. Both questions remain open. Paper and sheet sync launched.
- 2026-12-06 16:18 PT — bernoulli-factory (N185): constructor A claims a full proof of Holtz–Nazarov–Peres Conjecture 34 (simulation of Zygmund-class f^{(r)} at the rate Δ_n^{r+1}, every r ≥ 0, with the fair-coin condition), via a log-free local quasi-interpolant plus HNP's barrier. Hostile audit + literature and blind reconstruction launched.
- 2026-12-06 16:49 PT — N185 SOLVED (P047-Q1): bernoulli-factory hostile audit VALID WITH FIXES + blind VALID WITH FIXES ⇒ Holtz–Nazarov–Peres Conjecture 34 holds: functions with f^{(r)} in the Zygmund class can be simulated by a Bernoulli factory at the rate Δ_n^{r+1}, for every integer r ≥ 0. New as far as we can tell. Paper launched.
- 2026-12-06 16:58 PT — large-spaces paper audit 1: PASS WITH MINOR REVISIONS (one missing compactness step in the proof of Prop. 5.1(b), statement true; two one-phrase precisions). Paper audit 2 still running; revisions after it.
- 2026-12-06 16:59 PT — large-spaces paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; one quotation-locator fix, same as audit 1's R2). Reviser (bc-a00bf235…) launched for both audits' required items.
- 2026-12-06 17:03 PT — zygmund-union (N132): constructor A did not settle the question; partial claims: weak ⇔ strong form; bound depending only on μ(E) for Λ2 ⊂ Λ1 + r uniformly in r and for J translates of one Zygmund set; anchored unions including any two lacunary sequences; sets E made of ≤ k arcs uniformly in the spectra; (S) ⇔ a uniform count of large singular values of the cross compression (equivalently k-uniformity). Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 17:14 PT — large-spaces paper revised (both audits' required items, safe optional items, 13 pp.); re-reviews by both paper auditors running.
- 2026-12-06 17:17 PT — large-spaces paper audit 2 re-review: PASS. Audit 1 re-review pending.
- 2026-12-06 17:19 PT — THIRTIETH FINAL PAPER: paper/large-spaces (13 pp., "On two questions of Nazarov about large spaces in the coefficient problem") passed two independent paper audits (both re-reviews PASS; auditor 1 re-derived the new flat-vector value blind). N141, N142 updated (paper final).
- 2026-12-06 17:33 PT — zygmund-union blind reconstruction (level 1): all VALID (weak ⇔ strong; translates and the shifted case; two lacunary sequences; k-arc sets uniformly in the spectra; essential spectrum, even ⊂ [μ − s, μ + s]; singular-value and arc-complexity reformulations). Hostile audit pending.
- 2026-12-06 17:41 PT — turan-small-sets (N234): constructor A did not settle Q6; partial claims: window bound with Q6 for spread·|E| = o(n) and the sharp rate log((1+√x)/(1−√x)) for spread o(n); any fixed number of polynomial-like clusters at arbitrary positions; any number of bounded-size clusters with comparable gaps (lattice and, condensed, non-lattice); sup form ⇔ L² form. Hostile audit and two blind reconstructions (level 1) launched.
- 2026-12-06 17:45 PT — N132 VERIFIED partial (P005-Q3; zygmund-union hostile audit: no fatal error, fixes F1–F6 minor; blind reconstruction: all VALID): weak ⇔ strong form; bound depending only on μ(E) for Λ2 ⊂ Λ1 + r uniformly in r (fixed r was known: Kovrijkine's 2000 thesis) and for finitely many translates; anchored unions incl. any two lacunary sequences; for every union on sets of ≤ k arcs, uniformly in the spectra; the question ⇔ a uniform singular-value count ⇔ k-uniformity of the optimal k-arc constants. Question open. Paper writer launched.
- 2026-12-06 17:47 PT — bernoulli-factory paper written (14 pp., "New coins from old at integer smoothness: a conjecture of Holtz, Nazarov and Peres"); two paper audits launched, with blind checks of the statements added beyond the verified list (Lemma 3.1, Proposition 2.4, Remarks 7.4 and 8.1).
- 2026-12-06 18:01 PT — turan-small-sets blind A (level 1): C1, T2 and E all VALID (C1 with constant 5.94 < 7.2; E needs Erdélyi's 2017 whole-interval Nikolskii inequality, not the interior-only 2006 one). Hostile audit and blind B pending.
- 2026-12-06 18:05 PT — exp-sum-zeros (N125): constructor A did not settle Problem 1; partial claims: n = 2 sharp (δ = π/2); N ≤ (1+ε)(n−1) + C(ε)r; HCIZ criterion for common zeros; every disc of radius 0.26 has ≤ n−1 zeros (Hayman 1973: 0.025); an (n−1)-fold zero repels other zeros to distance n/40 (n ≥ 120); cluster repulsion. Hostile audit and two blind reconstructions (level 1) launched.
- 2026-12-06 18:14 PT — bernoulli-factory paper audit 1: PASS WITH MINOR REVISIONS (no mathematical error; blind re-derivations of Lemma 3.1 and Proposition 2.4 match; three one-line fixes). Paper audit 2 running.
- 2026-12-06 18:24 PT — bernoulli-factory paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; Remarks 7.4, 8.1 confirmed blind; five small fixes, three shared with audit 1). Reviser (bc-fae7e035…) launched.
- 2026-12-06 18:34 PT — N234 VERIFIED partial (W001-Q6; turan-small-sets hostile audit: no claim invalid, fixes minor; blind A: VALID): Q6 holds whenever spread·|E| = o(n) (explicit window bound C1), with the sharp rate log((1+√x)/(1−√x)) when the spread is o(n); sup form ⇔ L² form. Theorem M (fixed number of polynomial-like clusters), P9, P10 (bounded-size clusters) hostile VALID WITH FIXES, awaiting blind B. Q6 open.
- 2026-12-06 18:45 PT — skeleton-topology (N068): constructor A did not settle Question 12.5; partial claims: faces of K = basins, isthmus = loop saddle, bridge vertices of degree ≥ 4 unless an isthmus; soft realisation principle; high-degree vertices, monogons and all finite patches of the three regular tilings occur with positive probability (computer-assisted); loop saddles reduced to a Neumann hot-spot lemma (with an open corner gap). Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 18:47 PT — SEVENTH WAVE launched (note-writer + constructor A each, ~3 h): bellman-bump (P087-Q3 / N022), respectable-interior (P045-Q1 / N152), green-potential (P011-Q3 / N006), polygon-lebesgue (P006-Q1 / N135).
- 2026-12-06 18:49 PT — exp-sum-zeros blind B (level 1): all VALID, with better constants (every disc of radius 0.3358 has ≤ n − 1 zeros, via the SU(n) log-Sobolev constant; repulsion radius n/40, even 0.15n, for n ≥ 120; cluster constant 0.0904). Hostile audit and blind A pending. bernoulli-factory revisions applied (both audits' required items; 14 pp.); re-reviews by both paper auditors running.
- 2026-12-06 18:52 PT — zygmund-union paper written (15 pp., "On Nazarov's question about unions of two Zygmund spectra"); two paper audits launched, with blind checks of the statements added beyond the verified list (Remarks 5.2, 5.5, 6.2–6.3; Corollary 1.4's direct proof).
- 2026-12-06 18:53 PT — N125 VERIFIED partial (P004-Q1; exp-sum-zeros hostile audit: no claim wrong; blind B: all VALID): every disc of radius 0.26 contains at most n−1 zeros of an n-term exponential sum with frequencies in the unit disc (Hayman 1973: 0.025); a zero of order n−1 repels all other zeros to distance n/40 (n ≥ 120); cluster repulsion with δ ≈ 0.15. Sharp n = 2 case, (1+ε) bound, HCIZ criterion, (n−1)-fold-zero bounds await blind A. Problem 1 open.
- 2026-12-06 18:57 PT — bernoulli-factory paper audit 1 re-review: PASS WITH MINOR REVISIONS (one wording fix at l. 620 about which n the Lemma 4.1 check covers). Waiting for paper audit 2's re-review before editing.
- 2026-12-06 18:58 PT — bernoulli-factory paper audit 2 re-review: PASS. Audit 1's remaining wording fix (RR1, l. 620) applied verbatim (round 2); confirmations requested from both auditors.
- 2026-12-06 18:59 PT — THIRTY-FIRST FINAL PAPER: paper/bernoulli-factory (14 pp., "New coins from old at integer smoothness: a conjecture of Holtz, Nazarov and Peres") passed two independent paper audits (round-2 confirmations PASS from both). N185 updated (paper final).
- 2026-12-06 19:05 PT — exp-sum-zeros blind A (level 1): A1, A4, A5, A6′ all VALID. All main claims for N125 now VERIFIED (hostile + blind); paper writer launched.
- 2026-12-06 19:21 PT — respectable-interior (N152): constructor A claims a FULL answer NO — weird matrix functions are dense in L^p(M_{m,n}) (Möbius concentration decouples a weird function from any fixed one; distances and Hankel norms add in p-th powers), so the respectable set has empty interior and diag(z̄, 0) is not interior. Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 19:28 PT — bellman-bump (N022): constructor A claims a FULL answer NO — no function satisfies (27) (weakest reading: local concavity) for any δ, P, c > 0 and δ₁ < 2c (the authors' application needs δ₁ < c); explicit dyadic chain argument; also thresholds K·uv with δ₁ < 3Kc/(K+½)². Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 19:29 PT — zygmund-union paper audits 1 and 2: both PASS WITH MINOR REVISIONS (no mathematical error; blind checks of Remarks 5.2, 5.5, 6.2–6.3 and Corollary 1.4 agree). Required: redo the §9 numerics with arithmetic-progression starts (several Table 1 values exceed provable bounds), two wording/rounding fixes. Reviser (bc-f14d3d27…) launched.
- 2026-12-06 19:56 PT — skeleton-topology hostile audit: no fatal error; C2, C5a (re-certified independently), C5b, C6 VALID; C1, C1′, C1″, C3, C4b VALID WITH FIXES (fully specified); C4a converse direction and C4d '⟺' INCOMPLETE (only one direction proved). Question 12.5 open. Blind reconstruction pending.
- 2026-12-06 20:02 PT — polygon-lebesgue (N135, N136): constructor A claims FULL answers: for α of irrationality exponent 2 (golden ratio included) lim I_λ(α)/log²λ = 2/π³ and L_λ(W_α)/log²λ → 8/π³; the limit exists iff μ(α) = 2; hence ω = Ω = 2/π³ (N136); limits for polygons with exponent-2 slopes. Hostile audit and two blind reconstructions (level 1) launched.
- 2026-12-06 20:02 PT — bellman-bump hostile audit: no fatal error; Theorem A (no B with (27) for any δ, P, c > 0 and δ₁ < 2c) answers P087-Q3 as posed; Theorem B, Prop. E VALID; smooth extension, Prop. C, Prop. D VALID WITH FIXES (fully specified); new as far as we can tell. Blind reconstruction pending. exp-sum-zeros paper written (15 pp.).
- 2026-12-06 20:03 PT — exp-sum-zeros: two paper audits launched (blind checks of the statements beyond the verified list split between them).
- 2026-12-06 20:06 PT — respectable-interior hostile audit: no fatal error; Theorem A (weird functions dense) VALID, Corollary B (respectable set has empty interior; diag(z̄, 0) not interior) VALID WITH FIXES (wording); all lemmas VALID; new as far as we can tell. Blind reconstruction pending.
- 2026-12-06 20:09 PT — N068 VERIFIED partial (P037-Q6; skeleton-topology hostile audit: no fatal error; blind reconstruction: all VALID): the GEF skeleton is a.s. a connected, locally finite plane multigraph with faces = basins; isthmus = loop saddle; degree-1 vertex ⇒ loop saddle with zero-free bulb; bridge vertices have degree ≥ 4 unless an isthmus; soft realisation principle; vertices of every degree, monogons and all finite patches of the three regular tilings occur with positive probability. Question 12.5 open. Paper writer launched.
- 2026-12-06 20:17 PT — README: counts table added near the top (owner request), computed from the disk classification: solved in the literature 43, solved in this repo 18 (10 solved, 8 disproved), partially solved in this repo 25, open 151 (literature still open 81, partially solved 33, unclear 37); total 237.
- 2026-12-06 20:24 PT — green-potential (N006): constructor A claims answer NO — only (8.1) is necessary; (8.2), (8.3), M ≤ Cw, N ≤ Cv fail for smeared atoms (also a.e.-positive weights); (8.4) fails for an a.c. Lacey–Sawyer–Uriarte-Tuero Cantor pair (arc-supported); (8.4) for a.e.-positive weights open. Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 20:29 PT — zygmund-union paper audit 2 re-review: PASS. Audit 1 re-review pending.
- 2026-12-06 20:30 PT — THIRTY-SECOND FINAL PAPER: paper/zygmund-union (16 pp., "On Nazarov's question about unions of two Zygmund spectra") passed two independent paper audits (both re-reviews PASS). N132 updated (paper final).
- 2026-12-06 20:38 PT — exp-sum-zeros paper audit 1: PASS WITH MINOR REVISIONS (mathematics correct; blind derivations of the 0.3358 radius and the quasi-polynomial extension agree; one expository fix at l. 691). Audit 2 running.
- 2026-12-06 20:39 PT — polygon-lebesgue blind A (level 1): exact rational formula, rational model, the irrational asymptotics and Corollary 3 (limit 2/π³ iff μ(α) = 2; ω = Ω = 2/π³, answering N136) all VALID. Hostile audit and blind B (polygons) pending.
- 2026-12-06 20:42 PT — turan-small-sets blind B timed out without saving a file; relaunched at level 2 (key lemma statements given) as two narrower blind checks: B1 (Theorem M) and B2 (P9), with incremental saving.
- 2026-12-06 20:45 PT — N136 SOLVED (P006-Q2; polygon-lebesgue hostile audit: no fatal error; blind A: VALID): ω = Ω = 2/π³ — for every irrational α of irrationality exponent 2 (a.e. α, golden ratio included) lim I_λ(α)/log²λ = 2/π³, and the limit exists iff the exponent is 2 (the 'only if' is Nazarov–Podkorytov's (4)). N135 verified partial (triangle form answered yes); the polygon limit 8/π³ awaits blind B.
- 2026-12-06 20:53 PT — N135 SOLVED (P006-Q1; polygon-lebesgue blind B VALID: formula (*) re-proved unconditionally): a polygon with an irrational slope whose Lebesgue constants satisfy lim L_λ/log²λ: the triangle W_α with α of irrationality exponent 2 (e.g. the golden ratio) has L_λ(W_α)/log²λ → 8/π³. General polygons without parallel sides ((2/π³)(s + s′)) verified conditionally on the inhomogeneous asymptotics (hostile only). Paper writer launched (N135 + N136).
- 2026-12-06 20:58 PT — exp-sum-zeros paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; four wording/precision fixes, one shared with audit 1; note: Hayman's method with Rahman–Stankiewicz gives 0.0359 rather than 0.025, so the comparison constant is restated). Reviser (bc-5f5a867f…) launched.
- 2026-12-06 21:11 PT — turan-small-sets blind B2 (level 2): (Nik), (Mar), period Parseval and P9 all VALID ⇒ P9 VERIFIED (any number of bounded-size clusters on a lattice, every spacing D, B = O(x^{1/6})). N234 status updated. Blind B1 (Theorem M) pending.
- 2026-12-06 21:15 PT — N022 SOLVED (P087-Q3; bellman-bump hostile audit: no fatal error; blind reconstruction: VALID): the Bellman function with properties (27) asked for by Nazarov–Reznikov–Volberg does not exist — no function satisfies (27), even in its weakest locally concave reading, for any δ, P, c > 0 and δ₁ < 2c (the authors' application needs δ₁ < c); also thresholds K·uv with δ₁ < 3Kc/(K+½)². New as far as we can tell. Paper writer launched.
- 2026-12-06 21:17 PT — turan-small-sets blind B1 (level 2): Lemma W, Lemma RF, Theorem M, m = 2 all VALID ⇒ Theorem M VERIFIED (Q6 for any fixed number of polynomial-like clusters at arbitrary positions). N234 status updated. Paper writer launched.
- 2026-12-06 21:19 PT — green-potential hostile audit: no fatal error; (8.1) necessary (known), A₂ case (known in substance), Theorems 3, 3+, 5, 6 VALID (some with fixes); N006 answered NO under NTV's measure formulation (weights may vanish), and for (8.2), (8.3), (8.5), (8.6) also under stricter readings; (8.4) for positive weights open. Blind reconstruction pending.
- 2026-12-06 21:25 PT — exp-sum-zeros paper revised (both audits' required items; comparison with Hayman stated as 0.025, or 0.0359 with Rahman–Stankiewicz); re-reviews by both paper auditors running.
- 2026-12-06 21:35 PT — exp-sum-zeros paper audit 1 re-review: PASS. Audit 2 re-review pending.
- 2026-12-06 21:40 PT — exp-sum-zeros paper audit 2 re-review: PASS WITH MINOR REVISIONS (R4′: with both refinements of Rahman–Stankiewicz, Hayman's method gives 0.0508, not 0.0359). Applied (round 2): the comparison now reads 0.025, or 0.0508 with Rahman–Stankiewicz (our 0.26 is about 5 times larger). Round-2 confirmations requested.
- 2026-12-06 21:41 PT — N152 SOLVED (P045-Q1; respectable-interior hostile audit: no fatal error; blind reconstruction: VALID): weird matrix functions are dense in L^p(M_{m,n}) (2 ≤ p < ∞, m, n ≥ 2), so the respectable set has empty interior and diag(z̄, 0) is not interior — both questions of Baratchart–Nazarov–Peller answered NO; their relative statement holds with radius 1/2. New as far as we can tell. Paper writer launched.
- 2026-12-06 21:54 PT — THIRTY-THIRD FINAL PAPER: paper/exp-sum-zeros (15 pp., "Zeros of exponential sums in discs: partial results on a problem of Nazarov") passed two independent paper audits (round-3 confirmations PASS from both; comparison with Hayman stated as 0.025, or 0.0508 with the refinements of Rahman–Stankiewicz). N125 updated (paper final).
- 2026-12-06 21:56 PT — EIGHTH WAVE launched (note-writer + constructor A each, ~3 h): weak-boundedness (P030-Q2 / N036), two-point-bellman (P120-Q4 / N209), dirichlet-convex (P006-Q3 / N137), random-sparse-zygmund (W001-Q5 / N233).
- 2026-12-06 21:59 PT — polygon-lebesgue paper written (20 pp., "On two questions of Nazarov and Podkorytov on Lebesgue constants of polygons with irrational slopes"; N135 and N136 answered yes); two paper audits launched, with blind checks of the statements beyond the verified list (general polygons, §6–§7, Theorem 1.6) split between them.
- 2026-12-06 22:06 PT — skeleton-topology paper written (25 pp., "On the topology of the skeleton of the gradient flow of the Gaussian entire function potential"); two paper audits launched, with blind checks of the five statements beyond the verified list split between them (Proposition H, previously unchecked, gets a blind derivation from audit 1 and a hostile check from audit 2).
- 2026-12-06 22:13 PT — bellman-bump paper written (13 pp., "Nonexistence of a Bellman function for one-sided bumps"); two paper audits launched (hostile check of the blind-derived Theorem 1.2, δ₁ < 4c/K; blind checks of the other added statements).
- 2026-12-06 22:34 PT — respectable-interior paper written (16 pp., "Weird matrix functions are dense in L^p: on a question of Baratchart, Nazarov and Peller"); two paper audits launched (blind checks of the three statements beyond the verified list split between them).
- 2026-12-06 22:36 PT — N006 SOLVED (P011-Q3; green-potential hostile audit: no fatal error; blind reconstruction: VALID): the Green-potential conditions of Nazarov–Treil–Volberg are not necessary — boundedness of the two-weight Hilbert transform forces only (8.1); (8.2), (8.3) and the Theorem 8.3 conditions fail for explicit pairs (also a.e.-positive weights), and (8.4) fails for an a.c. Lacey–Sawyer–Uriarte-Tuero Cantor pair (measure formulation). (8.4) alone for a.e.-positive weights open. Paper writer launched.
- 2026-12-06 22:39 PT — random-sparse-zygmund (N233): constructor A did not settle Q; partial claims (reduction to ≤ n−1 arcs; progressions force F(m) ≲ m^{2ℓ−1}; w.h.p. uniform bound for periodized k-arc sets up to k ≲ n^{1−p−ε}; sharp exponents for arcs/periodized arcs; large/fixed sets modulo Bourgain). Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 22:39 PT — skeleton-topology paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; blind checks of the hot-spot reduction, the gaps lemmas / theta proposition and the vector-field criterion VALID; hostile check of Proposition H VALID; six small fixes). Paper audit 1 pending.
- 2026-12-06 22:40 PT — polygon-lebesgue paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; blind checks of all of §7 incl. Theorem 1.6 — limit (2/π³)(s + s′) for polygons without parallel sides — VALID; three small fixes). Paper audit 1 pending.
- 2026-12-06 22:43 PT — two-point-bellman (N209): constructor A claims answer NO — explicit obstacles with the cube inequality valid for all n but no real two-point supersolution, including the source's L¹-Poincaré obstacle |x| − Λy (cube bound by Ben-Efraim–Lust-Piquard); least supersolution = relaxed cube value function. Hostile audit and blind reconstruction (level 1) launched.
- 2026-12-06 22:45 PT — turan-small-sets paper written (22 pp., "Turán's lemma with small exceptional sets: partial results on a question of Nazarov"); two paper audits launched (13 statements beyond the verified list split between them; hostile check of the constant 5.94).
- 2026-12-06 22:46 PT — skeleton-topology paper audit 1: PASS WITH MINOR REVISIONS (no error affects any stated result; blind checks of Prop. 3.3, the vector-field criterion and Proposition H VALID; eight small fixes, four shared with audit 2). Reviser (bc-b126c98b…) launched.
- 2026-12-06 22:48 PT — polygon-lebesgue paper audit 1: PASS WITH MINOR REVISIONS (blind checks of the general-polygon decomposition (§6) and Remark 5.2 VALID; three citation/wording fixes). With audit 2's blind checks of §7, every statement beyond the verified list has now been checked. Reviser (bc-71799e2d…) launched.
- 2026-12-06 22:55 PT — bellman-bump paper audit 1: PASS WITH MINOR REVISIONS; hostile check of the blind-derived Theorem 1.2 (no B for δ₁ < 4c/K) VALID with no fixes — so Theorem 1.2 now has both checks; three wording fixes. Paper audit 2 pending.
- 2026-12-06 22:58 PT — random-sparse-zygmund blind reconstruction (level 1): reduction to ≤ n−1 arcs, progression lower bound, uniform bound for periodized k-arc sets (with its constant) and the sharp exponents all VALID; the Bourgain-based statements valid at fixed confidence (enough for '≥ 0.99'). Hostile audit pending.
- 2026-12-06 23:00 PT — respectable-interior paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; blind check of the block family VALID; second readings of Props. 7.2, 8.2 VALID; two wording fixes). Paper audit 1 pending.
- 2026-12-06 23:02 PT — bellman-bump paper audit 2: PASS WITH MINOR REVISIONS (all beyond-the-list statements VALID). Both audits' wording fixes applied by the coordinator (13 pp.); re-reviews requested.
- 2026-12-06 23:04 PT — two-point-bellman blind reconstruction (level 1): Theorems A, D, C all VALID (answer NO; the π/2 normalisation confirmed by a self-contained semigroup proof). Hostile audit pending.
- 2026-12-06 23:06 PT — THIRTY-FOURTH FINAL PAPER: paper/bellman-bump (13 pp., "Nonexistence of a Bellman function for one-sided bumps") passed two independent paper audits (both re-reviews PASS); Theorem 1.2 (no B for δ₁ < 4c/K) verified via blind derivation + paper-audit hostile check. N022 updated (paper final).
- 2026-12-06 23:07 PT — N233 VERIFIED partial (W001-Q5; random-sparse-zygmund hostile audit: no fatal error; blind reconstruction: VALID): reduction to ≤ n−1 arcs; progressions in A_n force F(m) ≲ m^{2ℓ−1}; w.h.p. a uniform bound for all dilates of unions of up to ~n^{1−p−ε} arcs, with sharp exponents for arcs and periodized arcs; at fixed confidence large sets and fixed sets (Bourgain–Talagrand). Conjecture B (polynomial F) is false. Q open. Paper writer launched.
- 2026-12-06 23:09 PT — polygon-lebesgue paper revised (both audits' required items; 20 pp.); re-reviews by both paper auditors running.
- 2026-12-06 23:10 PT — respectable-interior paper audit 1: PASS WITH MINOR REVISIONS (no mathematical error; blind checks of Props. 7.2, 8.2 VALID; three small fixes). Reviser (bc-7e1eae7d…) launched for both audits' items.
- 2026-12-06 23:13 PT — skeleton-topology paper revised (both audits' required items; only Lemma 6.7 gains a hypothesis; 25 pp.); re-reviews by both paper auditors running.
- 2026-12-06 23:13 PT — N209 SOLVED (P120-Q4; two-point-bellman hostile audit: no fatal error; blind reconstruction: VALID): the two-point Bellman condition is not necessary for gradient inequalities on the Hamming cube — explicit obstacles (including the source's own L¹-Poincaré obstacle |x| − Λy) satisfy the cube inequality for all n while no real-valued two-point supersolution exists; the least supersolution is the value function of a relaxed cube problem. New as far as we can tell. Paper writer launched.
- 2026-12-06 23:18 PT — turan-small-sets paper audit 1: PASS WITH MINOR REVISIONS (hostile check of the constant 5.94 VALID; blind checks of PV, CC, P6 and three small items VALID; two fixes in the proof of Theorem C, results unaffected). Paper audit 2 pending.
- 2026-12-06 23:21 PT — polygon-lebesgue: paper audit 2 re-review PASS (after audit 1's PASS at 23:17 PT) → paper **FINAL** (paper 35; 20 pp.; N135, N136). The N135/N136 problem sheets now carry the verified answers (they still said "No progress yet"); the polygon extension (Theorem 1.6), hostile-checked earlier, was re-derived blind in the paper audits, so its "blind check pending" note is removed.
- 2026-12-06 23:24 PT — skeleton-topology: both paper re-reviews PASS (audit 2: R1–R6 and audit 1's R1–R8 correct, incl. the Gronwall fix and the Lemma 6.7 hypothesis; audit 1: the reworked Gronwall argument holds step by step, every use of Lemma 6.7 meets the new hypothesis) → paper **FINAL** (paper 36; 25 pp.; N068, partial result). Non-paper fix: "Crossref" replaced by "the DOI metadata" in its STATUS.md/REVISIONS.md.
- 2026-12-06 23:26 PT — dirichlet-convex (N137): constructor A claims answer NO — for axis-parallel centred ellipses lim L_λ/L̃_λ ≥ 0.0864 log(a/2b) → ∞ (Corollary C, via exact random-phase limit formulas, Theorem B), so no absolute upper constant; lower half with constant 1 − o(1) in several classes; general convex lower half open. Unaudited. Hostile audit (with literature duty) and level-1 blind reconstruction of Corollary C launched.
- 2026-12-06 23:35 PT — respectable-interior (N152): revisions applied (audit 1 R1–R3, audit 2 R1–R2; R3: the four programs set the thread variables before importing NumPy, all five rerun on one core with identical numbers); main.tex md5 bc7af58d…, main.pdf afcd0153… (16 pp.). Re-reviews by both paper auditors launched.
- 2026-12-06 23:46 PT — turan-small-sets paper audit 2: PASS WITH MINOR REVISIONS (all six beyond-the-list items blind-derived VALID; computations reproduce; same two required fixes as audit 1: wording in the proof of Theorem C, product range in Remark 7.3(a)). Reviser launched.
- 2026-12-06 23:51 PT — weak-boundedness (N036): constructor A claims that in ℝ² with d = 1 none of the 12 non-trivial implications between (W1)–(W4) holds, for every a > 1 (five explicit examples), plus equivalences for N = 1 and d > N−1. Unaudited. Launched two hostile audits (split §1–§4 with literature duty / §5–§6) and two level-1 blind reconstructions (P2, P3, E1, S / S′, R, R′).
- 2026-12-06 23:54 PT — Problem sheets synced: the 10 verified problems whose sheets still said "No progress yet" (N006, N022, N068, N125, N132, N152, N185, N209, N233, N234) now state the verified results; 5 sheets with a stale paper status (N141, N142, N180, N182, N204) now say "paper final". Index corrections found in the sync: N068 (vertices of every degree d ≥ 3; loop-vertex statement as in the final paper), N125 (n ≥ 117, as in the corrected audit and the final paper), N180 (what remains open is the source's question for the bilinear model; for the class (1.2) as a whole it is trivial, as the final paper says); N141 sheet notes that the Ball cotype-2 link is Proposition 1.8 of the final paper, checked by both paper audits; stale "awaiting confirmation" lines in two final papers' STATUS.md fixed.
- 2026-12-06 23:55 PT — green-potential (N006): paper written (18 pp.; (8.1) necessary by Treil's argument; Theorem C pair with H bounded and (8.2), (8.3), (8.5), (8.6) failing; smoothed LSUT Cantor pair with H bounded and ‖H₀‖ = ∞; open: (8.4) for weights positive a.e. or doubling). Paper audits 1 and 2 launched, with the 12 beyond-the-list items split for blind checks.
- 2026-12-06 23:57 PT — respectable-interior: both paper re-reviews PASS → paper **FINAL** (paper 37; 16 pp.; N152, answer NO: weird matrix functions are dense in L^p for 2 ≤ p < ∞, so Φ₀ is not an interior point). N152 sheet updated to "paper final".
- 2026-12-07 00:06 PT — two-point-bellman (N209): paper written (11 pp.; Theorems A–D: answer NO). Paper audits 1 and 2 launched; Theorem B and the remarks beyond the verified list split between them for blind checks.
- 2026-12-07 00:07 PT — dirichlet-convex (N137): level-1 blind reconstruction of Corollary C VALID in every part (lower bound with the same constant 0.0864 = π/(4√3 B(½,¼)), existence of the limit, ρ ≥ 1, a sharper upper bound; exact slope 0.169 as a supplement); same mechanism as constructor A. Waiting for the hostile audit before recording the answer NO as verified.
- 2026-12-07 00:14 PT — turan-small-sets (N234): revisions applied (R1 merged text in the proof of Theorem C, R2 product range; audit 1 O1–O4, O6 and audit 2 O1–O8 applied, audit 1 O5 declined); four strengthenings flagged for both auditors (rate 7.2v instead of 14.4v in Prop. 6.5 / Remark 6.6; Remark 6.6 for a single cluster; §11 case D ≥ e^{Cs} covered via Lemma 2.2; strict inequality in §11). main.tex md5 da9fe8b1…, main.pdf 08100088… (22 pp.). Re-reviews launched.
- 2026-12-07 00:17 PT — dirichlet-convex: hostile audit (with literature duty) finds no fatal error — Theorem B and Corollary C VALID, the reading with absolute constants faithful; with the VALID blind reconstruction ⇒ **N137 SOLVED: answer NO** (no absolute constants; axis-parallel ellipses give lim L_λ/L̃_λ ≥ 0.0864 log(a/2b)). Literature finding: for the disc Theorem B(ii) proves that lim L_λ/√λ exists for circular partial sums — the case m = 2, α = 0 of the Babenko (1971) / Shapiro (1975) problem, called open by Liflyand (2006, 2018); new as far as we can tell. Post-audit fixes A1 (Theorem A tag) and L1 (citations) recorded. problems.yaml, N137 sheet, README updated.
- 2026-12-07 00:19 PT — weak-boundedness (N036): hostile audit 1 (§0–§4, §7–§8) VALID WITH FIXES, no fatal error: F1, F2, P1–P3 and Examples E1, S VALID (7 of the 12 non-implications, pending the blind checks); two wording fixes applied as post-audit fixes; novelty of the counterexamples: new as far as we can tell (364 citing works screened). Waiting for hostile audit 2 (S′, R′, Lemma Q, R) and both blind reconstructions.
- 2026-12-07 00:24 PT — random-sparse-zygmund (N233): paper written (17 pp.; partial results, the question stays open; missing step: a bad-subspace bound for unstructured sets, Corollary 9.5). Paper audits 1 and 2 launched with the 8 beyond-the-list items split for blind checks.
- 2026-12-07 00:24 PT — green-potential paper audit 1: PASS WITH MINOR REVISIONS (all seven blind-checked items VALID; two wording fixes: a false class inclusion at l. 111, and the attribution of NTV97's formulation at ll. 103, 231). Paper audit 2 pending.
- 2026-12-07 00:26 PT — weak-boundedness (N036): hostile audit 2 (§5–§6) finds no fatal error — S′, R′, Lemma Q VALID; Example R VALID WITH FIXES ((W2)_a holds with A = a, not A = 1; one added bound for small blocks; one corrected sentence). With hostile audit 1, all 12 non-implications in ℝ², d = 1 are hostile-VALID; post-audit fixes applied. Waiting for the two blind reconstructions.
- 2026-12-07 00:26 PT — green-potential paper audit 2: PASS WITH MINOR REVISIONS (items 5, 7, 8, 9 blind-checked VALID, every constant exact; wording fixes on the attribution of the source's formulation, l. 100). With audit 1, all 12 beyond-the-list items are blind-checked VALID. Reviser launched.
- 2026-12-07 00:27 PT — turan-small-sets: both paper re-reviews PASS, the four flagged strengthenings re-derived VALID by both auditors → paper **FINAL** (paper 38; 22 pp.; N234, partial results, question open). N234 sheet updated to "paper final".
- 2026-12-07 00:34 PT — two-point-bellman paper audit 1: PASS WITH MINOR REVISIONS (Theorem B, Remarks 3.3, 4.2, Prop. 7.1 blind-checked VALID; §7.1(2) needs a fix: for bounded J, part (a) of Theorem D does not persist; novelty exception list to be completed). Paper audit 2 (rerun) pending.
- 2026-12-07 00:36 PT — two-point-bellman paper audit 2 (rerun): PASS WITH MINOR REVISIONS (all its beyond-the-list items blind-checked, VALID or VALID WITH FIXES; required: justify Remark 5.1(3), qualify §7.1(1) for Theorem A(b), Λ > 0 in l. 476, narrow the novelty sentence). Reviser launched.
- 2026-12-07 00:49 PT — green-potential (N006): revisions applied (class-inclusion sentence reworded; attribution of the source's formulation merged and corrected at ll. 103, 107, 231 and in Remark 5.5; l. 100); optional changes applied/declined per REVISIONS.md; two strengthenings flagged for both auditors (Prop. 4.2 with 2/d; Remark 7.6, Theorem E for weights bounded below). main.tex md5 a4c64725…, main.pdf 69db8f08… (19 pp.). Re-reviews launched.
- 2026-12-07 00:52 PT — random-sparse-zygmund paper audit 2: PASS WITH MINOR REVISIONS (items 5–8 blind-checked VALID, Prop. 1.5 VALID WITH FIXES; four wording/qualification fixes, one of which notes a stronger rate for Prop. 1.5). Paper audit 1 pending.
- 2026-12-07 00:56 PT — random-sparse-zygmund paper audit 1: PASS WITH MINOR REVISIONS (Theorem 1.10, Theorem 1.8(b) for k ≥ 2, Theorem 1.9(b) uniform in D blind-checked VALID; wording fixes; optional extension of Theorem 1.10 to ≈ n^{2(1−p)−ε} arcs proposed). With audit 2, all 8 beyond-the-list items are blind-checked. Reviser launched.
- 2026-12-07 01:00 PT — green-potential: both paper re-reviews PASS, the two flagged strengthenings re-derived VALID by both auditors → paper **FINAL** (paper 39; 19 pp.; N006). N006 sheet updated to "paper final".
- 2026-12-07 01:01 PT — green-potential follow-up: constructor B launched on Problem 8.3 of the final paper ((8.4) necessity for weights with w^{±1}, v^{±1} ∈ L¹), turning the unaudited sketch S3 of the hostile audit (graded positive perturbation U of the glued Cantor pair) into a full proof.
- 2026-12-07 01:02 PT — two-point-bellman (N209): revisions applied (audit 1 R1–R2, audit 2 R1–R4; novelty sentence merged); two strengthenings flagged for both referees (§7.1(1) for Theorem D with (29) only for |b| ≤ y; Remark 6.4 sharp bound). main.tex md5 04dc9894…, main.pdf dea74418… (12 pp.). Re-reviews launched.
- 2026-12-07 01:13 PT — two-point-bellman: both paper re-reviews PASS, the two flagged strengthenings re-derived VALID by both referees → paper **FINAL** (paper 40; 12 pp.; N209, answer NO). N209 sheet updated to "paper final".
- 2026-12-07 01:16 PT — NINTH WAVE launched (note-writer + constructor A each): sparse-matrix-weights (N031, positive sparse operators with matrix weights, α < 3/2?), schwartz-interpolation (N163, Schwartz-convergent interpolation formula for supercritical pairs), haar-lp-two-weight (N004, L^p two-weight bounds for the Haar multiplier family), dilation-transport (N105, transport proof of the sharp dilation inequalities). Target slugs recorded in problems.yaml.
- 2026-12-07 01:22 PT — dirichlet-convex (N137): paper written (19 pp., "Discrete and continuous Lebesgue constants for convex domains: an answer to a question of Nazarov and Podkorytov"; Theorem 1.3 and the disc corollary verified; other orientations, Thms 1.6, 1.7, Prop. 1.8 hostile-checked only). Paper audits 1 and 2 launched with the 10 beyond-the-list items split for blind checks.
- 2026-12-07 01:24 PT — random-sparse-zygmund (N233): revisions applied (all required changes, merged where they coincide; audit 2's O2 deterministic half declined as false); four strengthenings flagged for both referees (Theorem 1.10 to ≈ n^{2(1−p)−ε} arcs; Prop. 1.5 rate m^{−p/(1−p)}; new Prop. 9.4(b); expectation bound in §9.3(1)). main.tex md5 39af02b7…, main.pdf bab0a8db… (18 pp.). Re-reviews launched.
- 2026-12-07 01:46 PT — random-sparse-zygmund: round-2 confirmations PASS from both referees → paper **FINAL** (paper 41; 18 pp.; N233, partial results, question open). Index and N233 sheet now also record Theorem 1.10 of the paper (fixed confidence, dilates of unions of up to ≈ n^{2(1−p)−ε} arcs), labelled as checked by both paper audits.
- 2026-12-07 01:50 PT — schwartz-interpolation (N163): constructor A claims YES for every supercritical pair (s-independent Schwartz interpolation formula; complementedness via Vogt–Wagner splitting and (DN) of the quotient from two-level K-closedness), which would prove the Cassese–Ramos KNS-frame conjecture. Unaudited. Launched two hostile audits (architecture + literature; hard-analysis lemmas) and a level-1 blind reconstruction.
- 2026-12-07 01:51 PT — dilation-transport (N105): constructor A claims a model-transport proof of the sharp 1D dilation inequality (one monotone map per gap), extensions via localization/Knothe, and an obstruction for the Bourgain–Bobkov scheme (P7); unaudited. Hostile audit (with literature duty) and level-1 blind reconstruction (T1, P7) launched. dirichlet-convex paper audit 2: PASS WITH MINOR REVISIONS (all six beyond-the-list items blind-checked; two fixes in one sentence at l. 185).
- 2026-12-07 01:53 PT — haar-lp-two-weight (N004): constructor A did not settle the question; claims Theorems A–C (structure and a p > 2 characterization) and a reduction to two missing lemmas M1, M2; unaudited. Hostile audit (literature + killer duty on M1/M2) and constructor B (prove or refute M1, M2) launched.
- 2026-12-07 02:13 PT — green-potential constructor B claims a counterexample in class (R4) (w^{±1}, v^{±1} ∈ L¹): H bounded, ‖H₀‖ = ∞, and (8.2), (8.3), (8.5), (8.6) fail — answering the final paper's Problems 8.3 (classes R2–R5) and 8.4 negatively if verified; doubling case open. Hostile audit and level-1 blind reconstruction launched.
- 2026-12-07 02:15 PT — dirichlet-convex paper audit 1: PASS WITH MINOR REVISIONS (items 1, 2, 3, 6 blind-checked VALID; citation/wording fixes: finite-t remark, [LPS] location, Yudin's bound for balanced sets only (add Colzani–Soardi), cite Gutierrez Gonzales 1993). Reviser launched. sparse-matrix-weights (N031): constructor A — open; reduction to one cross-term inequality (X), linear bound for a class of weights containing the DPTV families, Q^{3/2} for the positive operator R ≤ 2L_S; unaudited. Hostile audit (literature + killer on (X)) and level-1 blind reconstruction launched.
- 2026-12-07 02:25 PT — schwartz-interpolation (N163): hostile audit 2 (hard-analysis lemmas A, B, 5.1, Theorem 5.2): all VALID, no fatal gap. Waiting for hostile audit 1 (splitting architecture + literature) and the blind reconstruction.
- 2026-12-07 02:31 PT — schwartz-interpolation (N163): hostile audit 1 (splitting architecture + literature): no fatal gap, main theorem VALID WITH FIXES (five minor citation/wording fixes, applied as post-audit fixes); the Cassese–Ramos counterexample is correctly avoided (the proof breaks there exactly at its two analytic inputs, which hold on ℝ); novelty: new as far as we can tell. Both hostile audits done; waiting for the level-1 blind reconstruction.
- 2026-12-07 02:31 PT — dilation-transport (N105): level-1 blind reconstruction VALID for T1 (sharp 1D inequality by model transport) and P7 (obstruction for the Bourgain–Bobkov scheme); same route as constructor A. Waiting for the hostile audit.
- 2026-12-07 02:33 PT — dilation-transport: hostile audit T1, P7, P8 VALID, P6 VALID WITH FIXES; with the VALID blind reconstruction ⇒ **N105 VERIFIED partial**: a model-transport proof of the sharp 1D dilation inequality of Bobkov–Nazarov (monotone maps to the extremal measure on each side of each gap; no localization or rearrangement) and an obstruction for the Bourgain–Bobkov scheme; novelty: new as far as we can tell. problems.yaml, N105 sheet, README updated (partial 27, still open 72).
- 2026-12-07 02:38 PT — haar-lp-two-weight (N004): hostile audit — all claims VALID (C2, C7 with minor fixes, applied as post-audit fixes); Theorems B, C and the reduction new as far as we can tell, Theorem A partly known; killer duty found no counterexample to M1, M2. Level-1 blind reconstruction of Theorems B, C and the reduction launched; constructor B on M1/M2 still running.
- 2026-12-07 02:39 PT — schwartz-interpolation (N163): level-1 blind reconstruction INCONCLUSIVE (reduction to (DN) via Vogt's splitting theorem reconstructed; its own Fredholm route needs an unproved Egorov-type lemma). Level-2 blind reconstruction launched with the statements of the key lemmas (level2_statements.md, proofs withheld). N163 stays unverified until it returns VALID.
- 2026-12-07 02:44 PT — dirichlet-convex (N137): revisions applied (all six required changes; [LPS] location merged in referee 2's wording; Colzani–Soardi and Gutierrez Gonzales added and checked against zbMATH/DOI; [Yu75] pages corrected); one strengthening flagged for both referees (Theorem 1.6(a): 0.45√(a/b) instead of 0.60, full proof; constants.py updated). main.tex md5 000ea833…, main.pdf eabbffc6… (19 pp.). Re-reviews launched.
- 2026-12-07 02:48 PT — green-potential constructor B: hostile audit VALID WITH FIXES (one wording fix, applied; every part of the (R4) counterexample VALID; novelty new as far as we can tell). Waiting for the blind reconstruction.
- 2026-12-07 02:52 PT — weak-boundedness (N036): blind reconstruction 2 (S′, R, R′) timed out without saving a file; resumed with instructions to write up its progress immediately, save every 20 minutes and finish within 90 minutes. Blind reconstruction 1 still running (no file saved yet).
- 2026-12-07 02:53 PT — weak-boundedness (N036): blind reconstruction 1 (P2, P3, E1, S) also timed out without saving; resumed with the same instructions (write up at once, save every 20 minutes, finish within 90 minutes).
- 2026-12-07 02:58 PT — dirichlet-convex: both paper re-reviews PASS (strengthened Theorem 1.6(a) re-derived by both referees) → paper **FINAL** (paper 42; 19 pp.; N137, answer NO). N137 sheet updated to "paper final".
- 2026-12-07 03:00 PT — sparse-matrix-weights (N031): level-1 blind reconstruction VALID for both claims (linear bound under the nested-averages condition, explicit constant 155√(1+C)Q; positive operator R over the DPTV stopping family with R ≤ 2L_S but norm ≳ Q^{3/2}). Waiting for the hostile audit.
- 2026-12-07 03:05 PT — sparse-matrix-weights: hostile audit — Gram identity, reduction and Theorem B VALID, Theorem C VALID WITH FIXES (symmetry of R₋₊/R₊₋ over DPTV's index set corrected); with the VALID blind reconstruction ⇒ **N031 VERIFIED partial**: linear matrix-weighted bound for positive sparse operators under a nested-averages condition covering the DPTV weights, and no transference from pointwise domination (R ≤ 2L_S with ‖R‖ ≳ Q^{3/2} while ‖L_S‖ ≲ Q). Literature: a Nov 2026 preprint shows Q√log Q for 2×2 vs Q^{3/2} for 3×3 multipliers. problems.yaml, N031 sheet, README updated (partial 28, still open 71).
- 2026-12-07 03:07 PT — haar-lp-two-weight: level-1 blind reconstruction VALID for Theorem B, Theorem C and the reduction; with the VALID hostile audit ⇒ **N004 VERIFIED partial** (the copied lists coincide and are necessary; for p > 2 the L^p estimate ⟺ copied list + quadratic A_p + Lai–Treil adjoint testing; the question reduces to two lemmas M1, M2). problems.yaml, N004 sheet, README updated (partial 29). Constructor B on M1/M2 still running.
- 2026-12-07 03:08 PT — dilation-transport (N105): paper written (15 pp., "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans"; Theorems 1.2, 1.3 verified; Cor. 7.2, Props. 8.1, 8.2 hostile-only; Cor. 8.3 by localization). Paper audits 1 and 2 launched with the 11 beyond-the-list items split for blind checks.
- 2026-12-07 03:10 PT — schwartz-interpolation: level-2 blind reconstruction VALID (every key statement reconstructed independently); with both hostile audits (VALID WITH FIXES, VALID) ⇒ **N163 SOLVED: answer YES** — every supercritical pair admits an s-independent, absolutely 𝒮-convergent Fourier interpolation formula with Schwartz dual functions (the Cassese–Ramos KNS-frame conjecture); non-constructive (Vogt–Wagner splitting); novelty: new as far as we can tell. problems.yaml, N163 sheet, README updated.
- 2026-12-07 03:14 PT — weak-boundedness (N036): resumed blind reconstruction 1 stopped with a service error, still without a saved file; replaced by two smaller fresh tasks, blind 1a (P2, P3) and blind 1b (E1, S), both required to create their files at once and save every 20 minutes. Blind 2 (resumed) still running.
- 2026-12-07 03:31 PT — weak-boundedness (N036): blind reconstruction 1a VALID for P2 (d > N−1 ⇒ (W1)⇔(W2)_a, (W3)⇔(W4)_a) and P3 (N = 1: all four equivalent); same mechanism as constructor A's Lemma P1. With hostile audit 1, the positive results P2, P3 are now verified. Blind 1b (E1, S) and blind 2 (S′, R, R′) pending.
- 2026-12-07 03:39 PT — dilation-transport paper audit 1: PASS WITH MINOR REVISIONS (items 1–4, 6, 7 VALID, item 5 VALID WITH FIXES; citations incl. Brenier/McCann/Fradelizi confirmed; seven precision fixes). Both audits in; reviser launched.
- 2026-12-07 03:48 PT — sparse-matrix-weights constructor B claims: for d ≥ 3 the exponent 3/2 is sharp for positive sparse operators with matrix weights (dyadic characteristic, which is the source's setting: P114 §5 uses dyadic A₂/A∞), via the 3×3 weight of a Nov 2026 preprint and its active family; for d = 2 a Q√log Q lower bound conditional on two lemmas of that preprint. Unaudited. Hostile audit (with literature duty: is it already in the preprint?) and level-1 blind reconstruction of the d = 3 bound launched.
- 2026-12-07 03:50 PT — green-potential constructor B: level-1 blind reconstruction VALID (independent perturbation u = min{1, κδ^{5/4}}) ⇒ **VERIFIED**: a pair with w^{±1}, v^{±1} ∈ L¹, H bounded, ‖H₀‖ = ∞ and (8.2), (8.3), (8.5), (8.6) failing — the final paper's Problems 8.3 (classes R2–R5) and 8.4 answered negatively; open: doubling weights. N006 index and sheet updated. Paper version 2 being written in paper/green-potential/v2/ (v1 remains the final version until v2 passes two paper audits).
- 2026-12-07 03:52 PT — haar-lp-two-weight constructor B: M1 proved ((b_p) ⇒ quadratic A_p via a maximal testing characterization and Sawyer's theorem); M2 reduced to a packing condition (P_a) for some a < 2/(p−2) (true at a = 2/(p−2)); partial M2 results; no counterexample. Unaudited. Hostile audit B, level-1 blind reconstruction of M1, and constructor C on (P_a) launched.
- 2026-12-07 03:53 PT — sparse-matrix-weights (N031): paper written (14 pp., Theorems B, C verified; 12 beyond-the-list items). Paper audits deferred until the verification of constructor B's d ≥ 3 result returns (if verified, the paper is revised first).
- 2026-12-07 03:54 PT — schwartz-interpolation (N163): paper written (20 pp., "Schwartz-convergent Fourier interpolation for all supercritical pairs"; 14 beyond-the-list items incl. explicit computations for the Cassese–Ramos counterexample). Paper audits 1 and 2 launched with the items split for blind checks.
- 2026-12-07 03:57 PT — dilation-transport (N105): revisions applied (all required changes; merged sentence at ll. 35, 93: obstruction for κ = 0, what fails is μ(A) ≥ φ(μ(C))); zero-warning build; one flagged statement change (Corollary 7.2: Ĉ = C×Ω, supporting set K×Ω). main.tex md5 1cb4b446…, main.pdf 2fae7698… (15 pp.). Re-reviews launched.
- 2026-12-07 04:02 PT — sparse-matrix-weights (N031): level-1 blind reconstruction of the d = 3 lower bound VALID (‖L_S ⊗ I₃‖ ≥ Q^{3/2}/11288 for Q ≥ 96, dyadic characteristic; same weight family and variance-positivity mechanism as constructor B). Waiting for hostile audit B.
- 2026-12-07 04:06 PT — dilation-transport: both paper re-reviews PASS (the changed Corollary 7.2 re-derived by both referees; zero-warning build) → paper **FINAL** (paper 43; 15 pp.; N105, partial). N105 sheet updated to "paper final".
- 2026-12-07 04:08 PT — haar-lp-two-weight (N004): level-1 blind reconstruction of M1 VALID ((b_p) ⇒ quadratic A_p with [w,v]_{p,p} ≤ √p·Λ, Λ explicit in C_{B1}, C_{B3}, C_{B5}); same architecture as constructor B. Waiting for hostile audit B.
- 2026-12-07 04:25 PT — sparse-matrix-weights: hostile audit B — main bound VALID WITH FIXES (wording; credit DP26 §4; correct a survey sentence), d = 2 result VALID as conditional (on DP26 Lemma 10); with the VALID blind reconstruction ⇒ **N031 SOLVED: answer NO for every d ≥ 3** (the exponent 3/2 is sharp for the positive sparse operator in the source's dyadic formulation); d = 2 keeps the earlier verified partial results and remains open. problems.yaml (partial → full; recorded date to be recomputed), N031 sheet, README updated (solved 27, partial 28).
- 2026-12-07 04:29 PT — haar-lp-two-weight (N004): hostile audit B — all items VALID (Prop. 7.1, Cor. 3.1, Rem. 4.6 with minor fixes, applied); with the VALID blind reconstruction ⇒ **M1 VERIFIED** (the copied list implies the quadratic A_p condition; N004 now hinges on M2 alone). Index and sheet updated. Constructor C claims the packing condition and hence M2 — a positive answer, which contradicts NTV's unproved 1999 sentence; hostile audit C and blind reconstruction launched.
- 2026-12-07 04:31 PT — schwartz-interpolation paper audit 1: PASS WITH MINOR REVISIONS (all proofs correct; four text fixes incl. the exact hypothesis of Vogt–Wagner's Satz 1.4 and the abstract's equivalence claim); both audits in, reviser launched. green-potential: version 2 written (27 pp., Theorem F = the (R4) counterexample in a new §8; Problem 9.3 for doubling weights); two paper audits of the changes launched.
- 2026-12-07 04:33 PT — weak-boundedness (N036): blind reconstruction 2 (resumed) — S′ VALID (independent construction), so the non-implications (W1)⇏(W3), (W2)⇏(W3), (W2)⇏(W4) are verified; R and R′ INCONCLUSIVE at level 1 ⇒ level-2 blind reconstruction launched with level2_statements_R.md (statements of the §4 calculus, Lemma Q, Lemmas R1, R2 and the claims; proofs withheld). Blind 1b (E1, S) still running.
- 2026-12-07 04:43 PT — schwartz-interpolation (N163): revisions applied (all six required changes; Pisier credited for "K-closed"); one flagged strengthening (new Remark 8.2: for separated pairs clause (i) alone implies (iii), by a closed-graph argument). Re-reviews launched.
- 2026-12-07 04:50 PT — weak-boundedness: blind reconstruction 1b VALID for E1 and S ⇒ with P2, P3 and S′, **N036 VERIFIED partial**: in ℝ² with d = 1 ten of the twelve non-trivial implications between (W1)–(W4) fail (explicit examples, smooth CZ kernels), and the cube/ball conditions are each equivalent when d > N−1; the remaining two non-implications ((W2)⇏(W1), (W4)⇏(W3)) are hostile-checked, level-2 blind running. problems.yaml, N036 sheet, README updated (partial 29, still open 70).
- 2026-12-07 04:53 PT — schwartz-interpolation: both paper re-reviews PASS (Remark 8.2 verified by both referees) → paper **FINAL** (paper 44; 20 pp.; N163, answer YES — the Cassese–Ramos conjecture). N163 sheet updated to "paper final".
- 2026-12-07 04:57 PT — haar-lp-two-weight (N004): hostile audit C — Lemma 1, M2 and Theorem 4 (the copied list characterizes the uniform L^p estimate for the Haar multiplier family, every 1 < p < ∞) VALID, one cosmetic fix; the result contradicts only NTV's unproved 1999 sentence (the known counterexamples concern a single multiplier, the Hilbert transform, or a paraproduct); no counterexample found; novelty new as far as we can tell; an expert reading is recommended before any public claim. Waiting for the blind reconstruction of M2.
- 2026-12-07 04:58 PT — haar-lp-two-weight: level-1 blind reconstruction of M2 VALID (independent route: maximal testing, a Carleson estimate, a bootstrap); with hostile audit C ⇒ M2 VERIFIED ⇒ **N004 SOLVED: answer YES** — for every 1 < p < ∞ the copied list characterizes the uniform two-weight L^p estimate for the Haar multiplier family (contrary to NTV's unproved 1999 remark; the known counterexamples concern other operators; novelty new as far as we can tell; expert reading recommended before any public claim). problems.yaml (partial → full), N004 sheet, README updated (solved 28, partial 28).
- 2026-12-07 05:06 PT — sparse-matrix-weights (N031): paper revised (23 pp.; Theorem 1: the exponent 3/2 is sharp for d ≥ 3 — verified; Theorem 2: d = 2, Q√log Q, conditional; Theorems 3, 4: the verified d = 2 results). Paper audits 1 and 2 launched with the 23 beyond-the-list items split for blind checks.
- 2026-12-07 05:10 PT — green-potential: both version-2 confirmations PASS → **version 2 FINAL** (27 pp.; Theorem F = the (R4) counterexample with full proof; Problem 9.3 for doubling weights; the first weight of Theorem C shown not doubling). Version 2 promoted to paper/green-potential/main.pdf; version 1 archived in v1/. N006 index and sheet now cite Theorem F of the final paper.
- 2026-12-07 05:24 PT — weak-boundedness: level-2 blind reconstruction of Examples R and R′ VALID (all statements reconstructed, better constants) ⇒ **N036 SOLVED**: in ℝ² with d = 1, for every a > 1, none of the twelve non-trivial implications between the four weak-boundedness conditions holds (explicit measures, smooth CZ kernels); plus the equivalences for d > N−1 and N = 1. problems.yaml (partial → full), N036 sheet, README updated (solved 29, partial 27).
- 2026-12-07 05:34 PT — sparse-matrix-weights paper: audit 2 PASS WITH MINOR REVISIONS (items 13–23 VALID by independent derivation, Theorem 4.6 line by line, code reproduced, all citations checked incl. TV); required R1: add "for N ≥ 400" to [W_N] ≤ 3.9N at line 114; optional O1–O9 (Λ_N ≥ N^{3/2}/3). Revisions wait for audit 1.
- 2026-12-07 05:36 PT — Tenth wave launched (note-writer + constructor A each, ~3 h): convex-body-domination (N032), dilation-lifting (N104), lattice-lebesgue (N223), rough-burgers (N170).
- 2026-12-07 05:42 PT — sparse-matrix-weights paper: audit 1 PASS WITH MINOR REVISIONS (items 1–12 VALID; R1 BCTW §§4.2–4.3, R2 DPTV Lemma 5.1 input stated at l. 124/156; O1–O4). Revision round 1 applied (all required + optional changes of both audits; Theorem 1 constant doubled to 0.043 via Λ_N ≥ N^{3/2}/3; code check updated and rerun); REVISIONS.md written; clean 23-page build. Re-reviews by both auditors launched.
- 2026-12-07 05:44 PT — haar-lp-two-weight (N004): paper written (16 pp., "Two-weight L^p inequalities for the Haar multiplier family: the copied list suffices"; clean build; 12 beyond-the-list items; code: 20 checks pass). Paper audits 1 (items 1–6) and 2 (items 7–12) launched.
- 2026-12-07 05:54 PT — sparse-matrix-weights paper (N031): round-2 checks PASS from both paper auditors ⇒ **paper FINAL** (23 pp.; Theorem 1 with constant 0.043). N031 sheet and README updated (paper final). Final papers: 45.
- 2026-12-07 06:12 PT — rough-burgers (N170): constructor A claims a NEGATIVE answer to the residual question: the explicit stationary solution V(x) = (2/π) log cot(πx/2) (½V² + H̃V = ½; in every L^p, unbounded) and the KNS solution S(·)V are two distributional solutions in C([0,T]; L^p) for every p; plus classification of L² stationary solutions (inner functions), uniqueness for oscillation < 4 and in the Oleinik class; open: the class bounded for t > 0 (Lemma M). Hostile audits A, B and blind reconstructions A, B (level 1) launched.
- 2026-12-07 06:14 PT — haar-lp-two-weight paper: audit 1 PASS WITH MINOR REVISIONS (items 1–6 VALID; R1, R2 small citation fixes; O1–O7). lattice-lebesgue (N223): constructor A — conjecture open; lattice reformulation (Q*_n) and descent; n = 2 for sets with a fat extreme (star-shaped w.r.t. a disc, Lipschitz domains, polygons, cusps); locally convex extreme in all n; removable protrusions on few hyperplanes. Hostile audit and blind reconstructions A, B launched.
- 2026-12-07 06:17 PT — haar-lp-two-weight paper: audit 2 PASS WITH MINOR REVISIONS (items 7–12 VALID; R1, R2 swapped I± labels in proofs of Lemmas 7.1/8.2, R3 abstract novelty wording, R4 title). Revision round 1 applied (all required + most optional), clean 16-page build; re-reviews by both auditors launched.
- 2026-12-07 06:21 PT — haar-lp-two-weight paper (N004): both round-1 re-reviews PASS ⇒ **paper FINAL** (16 pp., "Two-weight L^p inequalities for the Haar multiplier family: the copied list suffices"). N004 sheet and README updated. Final papers: 46. (Expert reading before any public claim still recommended.)
- 2026-12-07 06:25 PT — weak-boundedness (N036): paper written (21 pp., "The four weak boundedness conditions of Nazarov, Treil and Volberg are mutually independent"; clean build; 10 beyond-the-list items incl. Prop. 11.1 for N ≥ 3). Paper audits 1 (items 1, 3–6) and 2 (items 2, 7–10) launched.
- 2026-12-07 06:37 PT — Cleanup pass of problems/REVIEW_NOTES.md finished (cleanup editor): 41 items (33 done, 8 kept); 14 problem sheets, 25 catalog/papers and 12 openness files corrected; OPEN_STATUS.md regenerated. Coordinator follow-up: applied the 3 proposed yaml changes after checking the evidence (N063 STILL OPEN → PARTIALLY SOLVED: Elboim–Spinka–Yakir, IMRN 2026, DOI 10.1093/imrn/rnag034, solve the perturbed-lattice part; N177 author list; N125–N130 translation pages 195–198); fixed the reported inconsistencies (N066 sheet paper final; N076 our_status; N146 sheet; A2_weights and E1_uncertainty status lines; batch/attributed records; ATTRIBUTED_INDEX rows); regenerated CATALOG.md; removed the excluded company name from five audit reports. README counts: still open 69, partially solved (literature) 32; total 237.
- 2026-12-07 06:49 PT — rough-burgers: hostile audit A VALID (no fatal error; literature: V known formally as the steady inviscid Michelson–Sivashinsky flame slope — Thual–Frisch–Hénon 1985, Joulin–Denet 2008; map q classical; non-uniqueness at λ = 1 and the inner-function classification new AFAWCT) ⇒ with blind A, hostile B, blind B: **N170 SOLVED** (answer NO for distributional solutions in C([0,T];L^p), every p; positive results in the Oleinik and small-oscillation classes; open: bounded-for-t>0 class, energy class). problems.yaml, N170 sheet (and N171 pointer), README updated (solved in repo 30). Paper writer launched.
- 2026-12-07 06:53 PT — lattice-lebesgue: hostile audit — no fatal error (minor fixes F1–F7; literature: nothing settles (C); Yudin and polygon cases known; Theorem 1, Cor. 1.1, Theorem 4, Cor. 4.1(a),(b),(d), Theorem 5, Cor. 5.1 new AFAWCT) ⇒ with blind A, B: **N223 VERIFIED partial** (conjecture open). problems.yaml, N223 sheet, README updated (partial in repo 28). Paper writer and constructor B (open planar case (Q*_2)) launched.
- 2026-12-07 07:07 PT — weak-boundedness paper: audit 2 PASS WITH MINOR REVISIONS (R1 sign in Prop. 7.2; R2 constant at l. 176; R3 NTV's Λ in the quotation). Revision round 1 applied (all required + most optional; C_K = 4C kept via the integral argument), clean 21-page build; re-reviews by both auditors launched.
- 2026-12-07 07:16 PT — convex-body-domination (N032): constructor A — lower bounds γ^{1,1}_n ≥ cn and γ^{pw}_n ≥ c√n for the sibling Haar shift and the Hilbert transform (the factor n of convex body domination for forms is necessary); Dini CZOs: γ^{pw}_n ≲ n, γ^{1,1}_n ≲ n log n; pointwise question for general T open. Hostile audit and blind reconstructions A (lower bounds), B (upper bounds) launched.
- 2026-12-07 07:17 PT — weak-boundedness paper (N036): both round-1 re-reviews PASS ⇒ **paper FINAL** (21 pp., "The four weak boundedness conditions of Nazarov, Treil and Volberg are mutually independent"). N036 sheet and README updated. Final papers: 47.
- 2026-12-07 07:40 PT — dilation-lifting (N104): constructor A — formalization of "deduce" (Cyl, Lin, Push, 1D+); cylinder lifts exact; Jensen barrier: no linear-mixture derivation of (K_κ), κ > 0 (so not of the sharp (1.3)); κ < 0: gamma mixture lossless at the model, naive mixture lemma false, n = 1 derivation conditional on Lemma M′. Hostile audit and blind reconstruction launched.
- 2026-12-07 07:43 PT — rough-burgers (N170): paper written (18 pp., "Non-uniqueness of rough-data solutions of the critical fractal Burgers equation"; clean build; 42 numerical checks pass; 16 beyond-the-list items). Paper audits 1 (items 1–8) and 2 (items 9–16) launched.
- 2026-12-07 07:48 PT — lattice-lebesgue (N223): paper written (15 pp.; clean build; 17 beyond-the-list items; writer's ledger corrections: Liflyand item 4.2 on p. 38, Liflyand (6.1) two-sided lnⁿN for polyhedra — to be confirmed by the paper audits). Paper audits 1 (items 1–9) and 2 (items 10–17) launched.
- 2026-12-07 08:01 PT — convex-body-domination: hostile audit — no fatal error (fixes F1–F3; the "(H6) follows from pointwise sparse domination" remark refuted by a counterexample for H at n = 1, so R6 stays conditional; literature: R2–R5 new AFAWCT) ⇒ with blind A, B: **N032 VERIFIED partial** (γ^{1,1}_n ≍ n up to log for H; γ^{pw}_n between √n and n for CZOs; pointwise question open). problems.yaml, N032 sheet, README updated (partial in repo 29). Paper writer launched.
- 2026-12-07 08:12 PT — rough-burgers paper: audit 1 PASS WITH MINOR REVISIONS (items 1–8 VALID; R1 heuristic wording + "in L²", R2 journal numbering). Revision round 1 applied (all required + almost all optional changes of both audits), clean 18-page build; re-reviews by both auditors launched.
- 2026-12-07 08:16 PT — dilation-lifting: hostile audit — FATAL: Lemma M′ false (numerical counterexample) ⇒ the κ < 0 derivation withdrawn; A1–A5 VALID (A1 known: Bobkov–Melbourne 2016; Jensen barrier and naive-lemma counterexample new AFAWCT; formalization narrow) ⇒ **N104 VERIFIED partial (modest)**; yaml/sheet/README updated (partial in repo 30). Constructor B for N104 (broader classes; κ < 0) launched. Eleventh wave launched: sphere-skeletons (N069), gef-deviations (N078), centers-mean-width (N121), polymer-tails (N216).
- 2026-12-07 08:18 PT — rough-burgers paper (N170): both round-1 re-reviews PASS ⇒ **paper FINAL** (18 pp.). Final papers: 48. lattice-lebesgue paper: audit 1 PASS WITH MINOR REVISIONS (R1–R4; ledger corrections confirmed: Liflyand §4.2 is on p. 38 — N223 sheet fixed — and (6.1) is two-sided). Index: target fields added for N032, N104, N170, N223 (README paper links).
- 2026-12-07 08:35 PT — lattice-lebesgue paper: audit 2 PASS WITH MINOR REVISIONS (items 10–16 VALID; R1 Table 1 rows N = 256, 384 grid factor 4 → rerun; R2 single-point minima; R3 Travaglini). Revision round 1: numerics rerun by the coordinator (f = 8 for all N; minima 0.245, 0.248 at two grid sizes; rows rounded once), all required + most optional text changes; clean 16-page build; re-reviews launched.
- 2026-12-07 08:38 PT — lattice-lebesgue: constructor B — Example O (the paper's "smallest open case") satisfies the conjecture by localization at a corner of the square (in substance Travaglini 1993); the conjecture for planar sets with piecewise-C² boundary (cusps allowed); multiscale perturbation theorem (sparse protrusions); quasi-periodic dithering (cubic α); (Q*_2) still open. Unaudited: hostile audit B and blind reconstructions C, D launched. Paper finalization deferred until these results are verified and incorporated (paper v2).
- 2026-12-07 08:53 PT — convex-body-domination (N032): paper written (17 pp., "On the dimension dependence of convex body domination"; clean build; 32 numerical checks pass; (H6)/Thm 4.1 omitted; blind constants marked unverified; 14 beyond-the-list items). Paper audits 1 (items 1–7) and 2 (items 8–14) launched.
- 2026-12-07 09:05 PT — polymer-tails (N216): constructor A claims the conjectured right-tail exponent: exp(−Cu^{1+d}) ≤ Q(Φ > u) ≤ 2exp(−cu^{1+d}) for bounded environments in the L² region (Thm A any β; Thm D with collision lemmas and Talagrand); (L), (M) false (known sharper, Junk–Lacoin 2025). Hostile audit and blind reconstructions A, B launched.
- 2026-12-07 09:11 PT — centers-mean-width (N121): constructor A — S_d = (d−1)/d for every d (Steiner point vs centroid, width normalization; wedges extremal, not attained), S_2 = B_2 = 1/2, bounds for B_d (open lemma MLB), mean width M_d = D_d/γ_d (upper bound conditional on an unrefereed preprint), M_d ≍ √d. Hostile audit and blind reconstructions A, B launched.
- 2026-12-07 09:18 PT — lattice-lebesgue: hostile audit B VALID WITH FIXES (no fatal error; C2 refutes "Example O open"; literature: C2 ≈ Travaglini 1993 remark, C3 curved case = Liflyand–Ramm–Zaslavsky 1996, C4(ii) = Kolomoitsev–Lomako 2018; new AFAWCT: Theorem C′, multiscale A/B, B1–B4, D, E) ⇒ constructor B's results VERIFIED. N223 sheet/yaml corrected (Example O no longer called open; localization and multiscale results added); NOTE C9 and AUDIT open-case lines corrected. Paper version 2 commissioned (writer resumed).
- 2026-12-07 09:21 PT — sphere-skeletons (N069): constructor A — structure theorem on the sphere; M ≤ 2N − 4 via anti-holomorphic fixed points (Fatou), sharp for N = 3, 4, 6, 12; 𝒯₁, 𝒯₂ exact; figure-eight and theta in 𝒯₃. gef-deviations (N078): constructor A — t ≍ r: order r²; r ≪ t ≪ r³: sharp −4rt/‖Δh‖_∞; exponential-moment threshold; Gaussian asymptotics fail at t = Kr. polymer-tails: blind A VALID (Thm A, Prop. C). Hostile audits and blind reconstructions launched for N069 and N078.
- 2026-12-07 09:28 PT — convex-body-domination paper: audit 2 PASS WITH MINOR REVISIONS (items 8–13 VALID; R1 display pointer, R2 Remark 4.11, R3 restated LL bound, R4 scope). Revision round 1 applied (all required + most optional of both audits), clean 17-page build; re-reviews launched.
- 2026-12-07 09:37 PT — polymer-tails: hostile audit — all VALID, no fixes needed (literature: earlier lower-tail bounds have exponent ≤ 2; Theorem D and infinite-horizon Theorem A new AFAWCT) ⇒ with blind A, B: **N216 SOLVED** (right-tail exponent 1+d confirmed on the log scale in the L² region with bounded environment; (L), (M) false, known sharper). problems.yaml, N216 sheet, README updated (solved in repo 31). Paper writer launched.
- 2026-12-07 09:43 PT — centers-mean-width: blind reconstruction A — A1–A4 all VALID (own proofs; refined form valid with widths, false with support functions — constructor uses widths). Both blinds done; hostile audit pending.
- 2026-12-07 09:47 PT — gef-deviations: blind reconstruction — G1, G2, G3 VALID (sharp slope uses the published Seip–Wallstén theorem, unconditional factor 0.991 otherwise; G3 valid for θ > 0, exactly the constructor's statement — the blind statement's "all θ" was a wording slip). Hostile pending.
- 2026-12-07 09:47 PT — convex-body-domination paper: re-review round 1 — audit 1 RR1 (real-form use of [LL, Thm A]) and audit 2 RR1 (name 𝖲, H before use); both applied in round 2 (reduction paragraph added to Remark 4.12; merged l. 121 sentence); clean 17-page build; both auditors confirming.
- 2026-12-07 09:50 PT — centers-mean-width: hostile audit — no fatal error (A1–A3, A5, B1–B6, B8 VALID; A4, B7 VALID WITH FIXES: surface-area statement only for d ≥ 3, B_3 ≤ 0.8501701 not strict) ⇒ with blinds A, B: **N121 PARTIAL** (S_d = (d−1)/d all d; B_2 = 1/2; mean-width constant D_d/γ_d, conditional for d ≥ 3). problems.yaml, N121 sheet, README updated (partial in repo 31). Paper writer launched.
- 2026-12-07 09:51 PT — convex-body-domination paper: re-reviews round 2 — audit 1 PASS, audit 2 PASS (real-to-complex reduction checked against LL and LoN) ⇒ **Paper 49 FINAL** (17 pp.). STATUS.md, N032 sheet, STATE.md, README updated; REVISIONS.md lemma-number slip fixed.
- 2026-12-07 09:55 PT — gef-deviations: hostile audit — no fatal error (19 items VALID / VALID WITH FIXES; Seip–Wallstén hypotheses verified ⇒ sharp constants unconditional by policy) ⇒ with the blind: **N078 PARTIAL** (t ≍ r order r²; r ≪ t ≪ r³ exact asymptotics 4rt/A_±; open: rate function at t ≍ r, t ≫ r³). problems.yaml, N078 sheet, README updated (partial in repo 32). Paper writer launched.
- 2026-12-07 10:03 PT — dilation-lifting: constructor B finished (κ > 0 barrier Thm 3.3 for the gap-level certificate class (Mix⁺); κ < 0 partial positive results — Lemma T, Combination Lemma, level splitting, two-piece V, half-line reduction; open Conjecture H). Hostile audit B and blind reconstruction B (D1–D6) launched.
- 2026-12-07 10:05 PT — sphere-skeletons: blind reconstruction — S1, S2, S4 VALID; S3 VALID with a correction (Lemma 3.2's "local max iff |R′| < 1" holds only for nondegenerate maxima; bounds unaffected). Disclosed accidental view of nine NOTE §6 lines after the proofs were written; judged harmless. Hostile pending.
- 2026-12-07 10:11 PT — lattice-lebesgue: paper version 2 written (29 pp.; Example O satisfies the conjecture by Travaglini localization; constructor B's localization, multiscale and open-case structure with full proofs; Proposition E proved for cubic θ only; 24 new beyond-the-list items). Clean build, metadata and hygiene checked. Version-2 audits launched (both original paper auditors, full audits).
- 2026-12-07 10:26 PT — polymer-tails: paper written ("The right tail of the free energy of directed polymers in weak disorder", 16 pp.; D3 via blind B's Fourier/binomial-moment route; 15 beyond-the-list items; densities not treated). Clean build and hygiene checked. Two paper audits launched (citations taken from the hostile literature check to be re-verified).
- 2026-12-07 10:28 PT — gef-deviations: paper written ("Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire function", 16 pp.; Seip–Wallstén stated exactly; Gershgorin-only version within 0.991; Krishnapur remark marked as relying on his theorem). Clean build and hygiene checked. Two paper audits launched (bibliographic data of six references to be verified).
- 2026-12-07 10:29 PT — dilation-lifting: blind reconstruction B — D1 (κ > 0 barrier, Thm 3.3), D2, D3 (Combination Lemma), D4 (Lemma T) VALID; D5, D6 VALID with wording fixes of the blind statements (normalization; b < 0 via the monotone part, as in the constructor). Hostile B pending.
- 2026-12-07 10:38 PT — lattice-lebesgue paper v2: audit 1 PASS WITH MINOR REVISIONS (R6 rounding of a constant; R7 wording of the open case); all earlier required changes resolved; citations, numerics and build checked. Waiting for audit 2 before the revision round.
- 2026-12-07 10:42 PT — lattice-lebesgue paper v2: audit 2 PASS WITH MINOR REVISIONS (R1 open-case wording, R2 = audit 1 R6, R3 Remark 7.10(b)). Revision round applied (merged open-case texts of both audits; optional attribution fixes; page-1 layout fix); clean 29-page build. Both auditors confirming the inserted text.
- 2026-12-07 10:43 PT — centers-mean-width: paper written ("The Steiner point, the centroid and the boundary centroid of a convex body: sharp width bounds", 18 pp.; MRTY-dependent results labelled conditional in their statements; F1–F3 applied; 11 beyond-the-list items). Clean build and hygiene checked. Two paper audits launched (seven references written from memory to be verified).
- 2026-12-07 10:46 PT — twelfth wave launched (note-writer + constructor A each, ~3 h): disc-capacity (N147), sqg-gradient-growth (N165), intersection-twisted (N107), leja-complex (N162).
- 2026-12-07 10:47 PT — lattice-lebesgue paper v2: both version-2 re-reviews PASS ⇒ **Paper 50 FINAL** (29 pp.). STATUS.md, N223 sheet, STATE.md, README updated.
- 2026-12-07 10:52 PT — dilation-lifting: hostile audit B — no fatal error; Theorem 3.3 (κ > 0 barrier for all gap-level linear certificates from (LC)) VALID and new AFAWCT; Remark 3.4(e) INVALID (withdrawn); Prop. 5.5 title overclaim fixed. With blind B: second-pass results VERIFIED; N104 remains partial (open: Conjecture H). Index, sheet, README updated; paper writer launched (both passes).
- 2026-12-07 10:53 PT — polymer-tails paper: audit 2 PASS WITH MINOR REVISIONS (R1 Remark 4.3 hypotheses; R2 Remark 5.7 scope); proofs, D3 route, constants, citations, numerics checked. Waiting for audit 1.
- 2026-12-07 10:55 PT — gef-deviations paper: audit 2 PASS WITH MINOR REVISIONS (R1 literature: GN19 §8.5 states without proof an unconditional bound giving e^{−c′r⁴} at t = cr³ — missed by the openness check and the hostile audit; R2 compact square; R3 Gershgorin threshold digit). N078 sheet "Previous results" and AUDIT.md corrected; the main theorems remain new AFAWCT. Waiting for audit 1.
- 2026-12-07 10:57 PT — polymer-tails paper: audit 1 PASS WITH MINOR REVISIONS (same R1, R2 as audit 2; all citations incl. the seven "not re-read" checked). Revision round 1 applied (R1 non-degenerate ξ in Remark 4.3; R2 scope of w ≥ e^{−D} in Remark 5.7; five optional wording/citation fixes); clean 16-page build. Both auditors confirming.
- 2026-12-07 10:59 PT — polymer-tails paper: both round-1 re-reviews PASS ⇒ **Paper 51 FINAL** (16 pp.). STATUS.md, N216 sheet, STATE.md, README updated.
- 2026-12-07 11:06 PT — gef-deviations paper: audit 1 PASS WITH MINOR REVISIONS (R1 notation N, R2 γ → τ, R3 Problem 7.2 constant, R4 Gershgorin scope, R5 GN19 §8.5 — not independent of audit 2). Revision round 1 applied with merged texts of both audits (GN19 cited in §1.3, §5.5, Problem 7.3; compact square; exact Gershgorin threshold for square lattices; optional wording); clean 17-page build. Both auditors confirming.
- 2026-12-07 11:08 PT — sphere-skeletons: hostile audit — no fatal error (fixes F1–F6 minor; Theorem 4 partly known for N = 3, 4 via Kidambi–Newton, new for N ≥ 5) ⇒ with the blind: **N069 PARTIAL** (structure theorem, M ≤ 2N − 4, small-N skeletons). Index, sheet, README updated (partial in repo 33). Paper writer launched.
- 2026-12-07 11:11 PT — centers-mean-width paper: both audits PASS WITH MINOR REVISIONS (abstract wording for bodies of revolution; Lemma 4.1 likely folklore; Steiner-point attribution corrected to Shephard 1968 + Schneider 1971; Cauchy–Schwarz step in Prop. 7.3). Revision round 1 applied with merged texts; clean 18-page build. Both auditors confirming.
- 2026-12-07 11:13 PT — gef-deviations paper: audit 2 PASS (round 1), audit 1 PASS (round 2, one digit) ⇒ **Paper 52 FINAL** (17 pp.). STATUS.md, N078 sheet, STATE.md, README updated.
- 2026-12-07 11:14 PT — centers-mean-width paper: both round-1 re-reviews PASS ⇒ **Paper 53 FINAL** (18 pp.). STATUS.md, N121 sheet, STATE.md, README updated.
- 2026-12-07 11:19 PT — leja-complex (twelfth wave): constructor A finished (Möbius transfer; polynomial Lebesgue constants for subsets of circles, τ-Leja on 𝕋, disc with interior x_0; AN Key Lemma fails in ℂ). Hostile audit and blind reconstruction (L1–L5) launched.
- 2026-12-07 11:38 PT — intersection-twisted (twelfth wave): constructor A claims a full answer to Lutwak's question for star bodies modulo MSY (Busemann ratio monotone along I-orbits by Lutwak's identity + Hölder ⇒ periodic/twisted points are ellipsoids), plus global attraction for convex bodies and a dichotomy for star bodies. Hostile audit (with careful novelty check) and blind reconstruction (T1–T6) launched.
- 2026-12-07 11:40 PT — dilation-lifting: paper written ("Deriving dimensional dilation inequalities from the log-concave one: liftings, barriers and gap certificates", 21 pp.; both passes; withdrawn items excluded; Conjecture H open). Coordinator fixed a duplicate-destination hyperref warning (no text change). Two paper audits launched.
- 2026-12-07 11:49 PT — leja-complex: hostile audit — no fatal error (15 VALID, 6 VALID WITH FIXES: q ≥ 2 in Prop. 4.1, citations, wording; the AN-form failure is numerical). Literature: polynomial bounds on subsets of circles, τ-Leja on 𝕋 and the disc with interior x_0 new AFAWCT. Blind pending.
- 2026-12-07 11:54 PT — leja-complex: blind reconstruction — L1, L2, L4 VALID, L3 VALID WITH FIXES (q ≥ 2), L5 identity VALID (I_1 unbounded modulo Hauke's computer-assisted bound) ⇒ with the hostile: **N162 PARTIAL** (polynomial Lebesgue constants on subsets of circles and the disc with interior start). Index, sheet, README updated (partial in repo 34). Paper writer launched.
- 2026-12-07 12:03 PT — intersection-twisted: blind reconstruction — T1 (monotone Busemann ratio), T2 (periodic/twisted points are ellipsoids, modulo MSY), T3, T5 (convex bodies converge), T6 (dichotomy, strong form) VALID; T4 VALID with a fix (solution set: volume pinned by λ). Hostile pending.
- 2026-12-07 12:13 PT — sphere-skeletons: paper written ("Skeletons of gravitational allocation for random points on the sphere", 21 pp.; Lemma P as a conjecture; 13 beyond-the-list items). Clean build and hygiene checked. Two paper audits launched (numerics to be re-run by the auditors).
- 2026-12-07 12:14 PT — dilation-lifting paper: audit 2 PASS WITH MINOR REVISIONS (R1 attainment scope; R2 Fradelizi–Guédon hypothesis; R3 leftover F8 sentence); no mathematical error; numerics reproduced. Waiting for audit 1.
- 2026-12-07 12:27 PT — dilation-lifting paper: audit 1 PASS WITH MINOR REVISIONS (R1–R6: right-truncation route not a Mix⁺ certificate, numerical labels, §1.5 and Theorem D(b) wording, FGu hypothesis). Revision round 1 applied with merged texts of both audits; clean 21-page build. Both auditors confirming.
- 2026-12-07 12:30 PT — intersection-twisted: hostile audit — no fatal error (Theorem A, Props 4.1–4.2, Theorems B–D VALID; §6.5(c)–(d) retagged heuristic); literature: Lemma 1 known in substance (Wei–Wang–Lu 2015; Lin 2026), scalar periodic case = Lin + MSY, full answer not stated anywhere AFAWCT, Theorems B–D new AFAWCT. With the blind: **N107 SOLVED** (answer yes; credit recorded). Index, sheet, README updated (solved in repo 32). Paper writer launched.
- 2026-12-07 12:35 PT — dilation-lifting paper: audit 1 PASS (round 1), audit 2 PASS (round 2, abstract range) ⇒ **Paper 54 FINAL** (21 pp.). STATUS.md, N104 sheet, STATE.md, README updated.
- 2026-12-07 12:40 PT — leja-complex: paper written ("Polynomial Lebesgue constants for Leja points on circles and discs via a Moebius transfer", 15 pp.; Hauke-dependent result conditional). Clean build and hygiene checked. Two paper audits launched (four potential-theory citations to be checked).
- 2026-12-07 12:48 PT — sphere-skeletons paper: audit 2 PASS WITH MINOR REVISIONS (R1–R8, attribution/precision); no mathematical error; numerics reproduced. Waiting for audit 1.
- 2026-12-07 12:57 PT — sphere-skeletons paper: audit 1 PASS WITH MINOR REVISIONS (R1 "if and only if" in Thm 1.7(b)/Lemma 5.2; R2 Corollary 3.2 proof; R3 honest statement on Conjecture 3.1; R4 Kidambi Prop. 4.3; R5 LSL gap). Revision round 1 applied with merged texts of both audits; clean 21-page build. Both auditors confirming.
- 2026-12-07 13:06 PT — leja-complex paper: audit 2 PASS WITH MINOR REVISIONS (R1 Hauke numbering, R2 Pouchol conditional, R3 published versions, R4 novelty restricted to Leja/τ-Leja — Irigoyen 2017 proved polynomial bounds for conformal images of disc Leja points). N162 sheet "Previous results" and AUDIT.md corrected; main theorems remain new AFAWCT. Waiting for audit 1.
- 2026-12-07 13:08 PT — sphere-skeletons paper: both audits PASS (round 2: hypothesis r(∞) ≠ ∞ in the Khavinson–Neumann sentence) ⇒ **Paper 55 FINAL** (21 pp.). STATUS.md, N069 sheet, STATE.md, README updated.
- 2026-12-07 13:12 PT — leja-complex paper: audit 1 PASS WITH MINOR REVISIONS (R1 Prop. 5.2(a) chain split; R2 hedge; R3 Hauke numbering; R4 Calvi–Phung conformal-image bound; R5 AN example). Revision round 1 applied with merged texts of both audits (novelty restricted to Leja/τ-Leja; Calvi–Phung and Irigoyen credited; published versions; Pouchol conditional); clean 15-page build. Both auditors confirming (incl. the Calvi–Phung attribution).
- 2026-12-07 13:14 PT — disc-capacity (twelfth wave): constructor A finished (precise formulation Q-δ₀ open; Green-capacity ideal bound exact; log-capacity interior bounds; Möbius counterexamples to uniform/fixed-δ versions). Hostile audit and blind reconstruction (P1–P4) launched.
- 2026-12-07 13:18 PT — intersection-twisted: paper written ("Periodic and twisted fixed points of the intersection body operator, and its dynamics on convex bodies", 16 pp.; honest credit section — Lemma 1 known in substance, scalar case Lin + MSY; Theorems B–D and the twisted case claimed new AFAWCT). Clean build and hygiene checked. Two paper audits launched.
- 2026-12-07 13:22 PT — leja-complex paper: both round-1 re-reviews PASS ⇒ **Paper 56 FINAL** (15 pp.). STATUS.md, N162 sheet, STATE.md, README updated.
- 2026-12-07 13:24 PT — sqg-gradient-growth (twelfth wave): constructor A finished (G_𝕋(M) → ∞ via rescaling + vanishing viscosity + Drivas–Elgindi–Jeong; small-data rigidity; explicit G > 1 for M > 32/3; conditional polynomial rate). Hostile audit and blind reconstruction (S1–S4) launched.
- 2026-12-07 13:47 PT — intersection-twisted paper: audit 1 PASS WITH MINOR REVISIONS (R1–R5: bibliography title, cross-reference, scope of Lin's result, §8.2 wording, abstract phrasing); no mathematical error; credit matches the hostile audit. Waiting for audit 2.
- 2026-12-07 13:49 PT — intersection-twisted paper: audit 2 PASS WITH MINOR REVISIONS (R1–R6: bibliography title, Lin's scope, Spektor timing, §8.2 numerics and discretization caveat, abstract rotation statement). Revision round 1 applied with merged texts of both audits (abstract: "it does … the class of the ball is the only fixed and the only periodic point"); clean 17-page build. Both auditors confirming.
- 2026-12-07 13:54 PT — sqg-gradient-growth: blind reconstruction — S1 (G_𝕋 → ∞), S2 (small data, larger threshold 0.112), S3 (exact rate M/8 − 4/3) VALID; S4 VALID WITH FIXES. Caveat: DEJ's published Thm 1.1 is false as stated (arXiv v3 correction); Thm 3.10 re-proved there, so Theorem 1 rests on v3. Hostile pending.
- 2026-12-07 14:01 PT — disc-capacity: blind reconstruction — P2 (log capacity interior/boundary-distance), P4 (one atom) VALID; P1 (Green capacity, exact) and P3 (Möbius family) VALID WITH FIXES (equality case; two-sidedness of the loss). Q-δ₀ judged faithful and still open. Hostile pending.
- 2026-12-07 14:06 PT — intersection-twisted paper: both re-reviews asked for the same one-symbol fix (I^{2m} → I^{2r}) and PASS once applied; applied verbatim ⇒ **Paper 57 FINAL** (17 pp.). STATUS.md, N107 sheet, STATE.md, README updated.
- 2026-12-07 14:08 PT — thirteenth wave launched: riesz-max-principle (N047), rademacher-exponent (N080), quasisymmetry-scale (N083) (note-writer + constructor A each), and sphere-skeletons constructor B (Conjecture C, N = 3).
- 2026-12-07 14:15 PT — disc-capacity: hostile audit — no fatal error (14 minor fixes; ledger C3(ii) false as stated, corrected); Q-δ₀ faithful; Theorem A known in substance, Theorem B routine, Möbius obstruction and Lemma S new AFAWCT ⇒ with the blind: **N147 PARTIAL (modest)**, open in the precise form. Index, sheet, README updated (partial in repo 35). Short paper writer launched.
- 2026-12-07 14:40 PT — rademacher-exponent (thirteenth wave): constructor A claims κ* ≤ 4 (from 6) via a new dimension lemma (Hanson–Wright). Hostile audit and blind reconstruction (R1–R4) launched.
- 2026-12-07 14:42 PT — sqg-gradient-growth: hostile audit — no fatal error (17 VALID, 3 VALID WITH FIXES); Theorem 1 (G_𝕋 → ∞) rests on DEJ arXiv v3 (unrefereed, step sketched) ⇒ recorded as conditional; Theorem 3 (G > 1 for M > 32/3) unconditional, first lower bound AFAWCT. With the blind: **N165 PARTIAL**. Index, sheet, README updated (partial in repo 36). Paper writer launched.
- 2026-12-07 14:48 PT — disc-capacity: paper written ("Capacity of sublevel sets of logarithmic potentials in the disc: an exact Green-capacity bound and Möbius obstructions", 11 pp.; honest credit). Clean build and hygiene checked. Two paper audits launched.
- 2026-12-07 15:01 PT — rademacher-exponent: blind reconstruction — R1 (dimension lemma), R2 (sharpness), R3 (κ* ≤ 4, exponent exactly 4, with two repairs of the naive NNS substitution), R4 VALID. Hostile pending.
- 2026-12-07 15:07 PT — quasisymmetry-scale (thirteenth wave): constructor A claims question (b) YES (the C/log λ asymmetry at wavelength scale, for every c < j_{0,1}) via an exact transmutation formula; obstruction beyond j_{0,1}. Hostile audit and blind reconstruction (Q1–Q3) launched.
- 2026-12-07 15:10 PT — rademacher-exponent: hostile audit — no fatal error; Theorem A (κ* ≤ 4) and the dimension lemma VALID; no improvement of 6 in the literature ⇒ with the blind: **N080 PARTIAL** (2 ≤ κ* ≤ 4). Index, sheet, README updated (partial in repo 37). Paper writer launched.
- 2026-12-07 15:13 PT — disc-capacity paper: audit 1 PASS WITH MINOR REVISIONS (R1–R3: equality-case condition, sharpness of the order only, m ≤ 1 in the one-atom bound). Waiting for audit 2.
- 2026-12-07 15:16 PT — disc-capacity paper: audit 2 PASS WITH MINOR REVISIONS (same two fixes as audit 1 + [BGZ] publication data). Revision round 1 applied (merged; seven optional wording fixes); clean 11-page build. Both auditors confirming.
- 2026-12-07 15:19 PT — disc-capacity paper: both round-1 re-reviews PASS ⇒ **Paper 58 FINAL** (11 pp.). STATUS.md, N147 sheet, STATE.md, README updated.
- 2026-12-07 15:23 PT — sqg-gradient-growth: paper written ("Lower bounds for gradient growth in the critical surface quasi-geostrophic equation", 15 pp.; Theorem A unconditional, Theorem D conditional on DEJ v3). Clean build and hygiene checked. Two paper audits launched (new Remark 5.3 to be checked with care).
- 2026-12-07 15:45 PT — sphere-skeletons constructor B finished: Conjecture C reduced to one statement (no saddle connection on the two-maxima region Ω); proved Lemma P for N = 3, the dumbbell excluded (𝒯₃ within five maps), M = 1 ⇒ figure-eight. Hostile audit B and blind reconstruction B (K1–K5) launched.
- 2026-12-07 15:46 PT — quasisymmetry-scale: blind reconstruction — question (b) YES confirmed for every c < j_{0,1} (u depending on r; ratio ≤ 3/log n); Proposition B valid (Cor. B′ needs r ≤ π/2); the Q1/Q3 "false as written" points were transcription errors of the blind statements (constructor's Lemma 6.1 is the corrected version). Hostile pending.
- 2026-12-07 15:50 PT — quasisymmetry-scale VERIFIED (hostile audit: no fatal error, Theorem A valid, new as far as we can tell; blind reconstruction: valid in the constructor's form): question (b) of NPS §7.2 is YES for every c < j_{0,1} — the 1/log λ sign asymmetry occurs at the wavelength scale. N083 → PARTIAL in repo (question (a), the optimal decay, open). Counts: 43 / 32 / 38 / 64 / 25 / 35 = 237.
- 2026-12-07 15:54 PT — rademacher-exponent paper drafted (paper/rademacher-exponent/, 16 pp., "An improved exponent in the distributional inequality for Rademacher Fourier series"); two independent paper audits launched (they check the 14 items beyond the verified list and the citations).
- 2026-12-07 16:00 PT — riesz-max-principle constructor A finished: not refuted; sharp planar constant ρ_m(s); lower bounds C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m (so the Eiderman–Nazarov constant is unbounded near s = 1); curvature boost C*(3,1) ≥ 1.862; s = 1 on spheres. Hostile audit and blind reconstruction (R1–R6) launched.
- 2026-12-07 16:02 PT — fourteenth wave launched (note-writer + constructor A each): wat-conjecture (N166 + N228), tsirelson-moderate (N077), hinf-large (N140).
- 2026-12-07 16:20 PT — rademacher-exponent paper audit 2: PASS WITH FIXES (no mathematical error; 4 small fixes: the example f_N must use ξ_{2n}, one scope sentence, two citation details, one wording). Waiting for audit 1 before revising.
- 2026-12-07 16:21 PT — sqg-gradient-growth paper audit 2: PASS WITH MINOR REVISIONS (all statements hold; 7 changes: one formula, one re-attribution, conditional wording for G_𝕋 → ∞ and DEJ Theorem 3.10, two sentences, a divergence-free field). Waiting for audit 1 before revising.
- 2026-12-07 16:23 PT — sphere-skeletons blind B (level 1): K1 (gradient formula, conjugacy to 1/w²) and K5 (positions of critical points; Ω open, connected) valid; K2 valid with a fix (w = 0, ∞); K3 (dumbbell excluded) and K4 (Lemma P for N = 3) inconclusive → level-2 blind launched with the key lemmas.
- 2026-12-07 16:25 PT — rademacher-exponent paper audit 1: PASS WITH FIXES (scope sentence in the abstract and §1.2; §1.3 sentence). Revision 1 applies all required fixes of both audits (REVISIONS.md); rebuilt clean, 16 pp. Sent to both auditors for confirmation.
- 2026-12-07 16:29 PT — riesz-max-principle hostile audit: no fatal error; sharp planar constant, blow-up lower bounds and curvature boost valid (minor fixes) and new as far as we can tell; the Menger identity is known. Blind reconstruction pending.
- 2026-12-07 16:30 PT — rademacher-exponent paper FINAL (paper 59; both paper auditors PASS on revision 1; 16 pp.; "An improved exponent in the distributional inequality for Rademacher Fourier series"). README links it as final.
- 2026-12-07 16:38 PT — quasisymmetry-scale paper drafted (paper/quasisymmetry-scale/, 14 pp., "Logarithmic sign asymmetry of spherical harmonics at the wavelength scale"); two independent paper audits launched.
- 2026-12-07 16:40 PT — tsirelson-moderate constructor A claims a full YES to P067-Q7 (Gaussian moderate deviations of smooth linear statistics of GEF zeros under t/r → 0, via block decoupling by Gaussian interpolation; unaudited). Hostile audit and blind reconstruction (T1–T4) launched.
- 2026-12-07 16:55 PT — hinf-large constructor A claims a full YES to P014-Q2 (H^∞ is large in H², ‖F‖_∞ < 143β^{−4}; the disc algebra too; unaudited). Hostile audit and blind reconstruction (H1–H5) launched.
- 2026-12-07 16:55 PT — sphere-skeletons hostile audit B: no fatal error; Theorem A, Theorem 8.3 (dumbbell excluded), Theorem P3 (Lemma P for N = 3) and Proposition 10.1 valid (minor fixes) and new as far as we can tell; the gradient formula/conjugacy known in substance (Laguerre, Bôcher). Level-2 blind pending.
- 2026-12-07 16:57 PT — riesz-max-principle VERIFIED (blind: all six claims valid): sharp planar constant ρ_m(s); C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m (the Eiderman–Nazarov constant blows up as s ↑ 1); C*(3,1) ≥ 1.8620; s = 1 on spheres. N047 → PARTIAL in repo (the maximum principle itself open).
- 2026-12-07 16:59 PT — sphere-skeletons second pass VERIFIED (hostile B + blind B levels 1–2): for N = 3, almost every configuration is Morse–Smale (Conjecture P for N = 3), the dumbbell never occurs (𝒯₃ within five maps), one maximum ⇒ figure-eight. N069 stays partial (stronger); Conjecture C open. Paper version 2 next.
- 2026-12-07 17:02 PT — quasisymmetry-scale paper audit 1: PASS WITH FIXES (no mathematical error; local text fixes: §8 scope sentence, NPS citation numbers and hypotheses, a proof for Remark 6.1, Corollary B′ only for r ≤ π/2, wording). Waiting for audit 2.
- 2026-12-07 17:05 PT — sqg-gradient-growth paper audit 1: PASS WITH MINOR REVISIONS. Revision 1 applies all required changes of both audits (Lemma 4.1 formula; Wu 1997 re-attribution; conditional wording for G_𝕋 → ∞ and DEJ Theorem 3.10; the false §7 sentence replaced; divergence-free field; "in the proof of Theorem C"); rebuilt clean, 15 pp. Sent to both auditors for confirmation.
- 2026-12-07 17:09 PT — tsirelson-moderate blind reconstruction: all four claims VALID with independent proofs (linear response uniform in r; the MDP under t/r → 0; t = κr limits ½; the decoupling inequality). Hostile audit pending.
- 2026-12-07 17:09 PT — sqg-gradient-growth paper FINAL (paper 60; both paper auditors PASS on revision 1; 15 pp.; "Lower bounds for gradient growth in the critical surface quasi-geostrophic equation"). README links it as final.
- 2026-12-07 17:11 PT — quasisymmetry-scale paper audit 2: PASS WITH FIXES (main results correct; local fixes incl. two short proofs supplied by the auditor, NPS v2 numbering, scope sentences). Revision 1 delegated to the paper writer (both audits' fixes merged).
- 2026-12-07 17:18 PT — tsirelson-moderate VERIFIED (hostile audit: valid, no fixes, new as far as we can tell; blind: all valid): P067-Q7 answered YES — Gaussian moderate deviations of smooth linear statistics of GEF zeros hold whenever t/r → 0. N077 → SOLVED in repo; N078 entry notes the small-κ follow-up.
- 2026-12-07 17:24 PT — hinf-large hostile audit: no fatal error; H^∞ large in H² (‖F‖_∞ < 143β^{−4}), the disc algebra large, and the non-uniform version valid; fixes expository (the exponent-2 reading of §6.2 withdrawn); new as far as we can tell. Blind reconstruction pending.
- 2026-12-07 17:25 PT — quasisymmetry-scale paper revision 1 (all 23 required fixes of both audits; proofs added to Remarks 3.10 and 6.1; no theorem or constant changed; 14 pp.). Sent to both auditors for confirmation.
- 2026-12-07 17:29 PT — hinf-large VERIFIED (blind: all five claims valid, H1 with 121.7β^{−4}): P014-Q2 answered YES — H^∞(𝔻) is large in H²(𝔻) with C(β) < 143β^{−4}; the disc algebra too. N140 → SOLVED in repo (sharp exponent open, between 1 and 4).
- 2026-12-07 17:30 PT — quasisymmetry-scale paper FINAL (paper 61; both paper auditors PASS on revision 1; 14 pp.; "Logarithmic sign asymmetry of spherical harmonics at the wavelength scale"). README links it as final.
- 2026-12-07 17:43 PT — wat-conjecture constructor A claims a complete proof of the WAT conjecture and Shapiro's question (absolute continuity of ψ_*(m|_E) for every non-rotation; unaudited). Hostile audit (maximally skeptical) and blind reconstruction (W1–W4) launched.
- 2026-12-07 17:44 PT — riesz-max-principle paper drafted (paper/riesz-max-principle/, 16 pp., "The maximum principle for Riesz transforms below codimension one: sharp planar constants and lower bounds"); two independent paper audits launched (the 19.2 sphere constant, taken from the blind reconstruction, is checked in full).
- 2026-12-07 18:01 PT — sphere-skeletons paper version 2 drafted (33 pp.; new §8 "Three points": positions of critical points, the dumbbell never occurs, Conjecture P for N = 3; Conjecture C open). Two independent v2 paper audits launched (diff against v1 = ceb7129; items beyond the verified lists checked in full).
- 2026-12-07 18:03 PT — hinf-large paper drafted (paper/hinf-large/, 15 pp., "On the largeness of H^∞ in H²: an answer to a question of Nazarov"); two independent paper audits launched.
- 2026-12-07 18:05 PT — tsirelson-moderate paper drafted (paper/tsirelson-moderate/, 15 pp., "Moderate deviations of smooth linear statistics of zeros of the Gaussian entire function in the full range t = o(r)"); two independent paper audits launched (the strengthened uniform form of Theorem 1 and other beyond-list items checked in full).
- 2026-12-07 18:11 PT — riesz-max-principle paper audit 1: PASS WITH FIXES (every proof correct, including the 19.2 sphere proof and the new Cauchy–Schwarz proof; fixes: one hypothesis, scope wording, appendix decimals rounded down, citation). Waiting for audit 2.
- 2026-12-07 18:12 PT — wat-conjecture blind reconstruction: all four claims valid with independent proofs (W4 wording fix) — absolute continuity of ψ_*(m|_E) for every non-rotation, hence WAT and Shapiro's question. Hostile audit pending.
- 2026-12-07 18:20 PT — riesz-max-principle paper audit 2: PASS WITH FIXES (no mathematical error; the 19.2 sphere theorem confirmed; local fixes). Revision 1 delegated to the paper writer (both audits' fixes merged).
- 2026-12-07 18:24 PT — hinf-large paper audit 2: PASS WITH FIXES (no mathematical gap; the real-part form is proved; fixes: a conjugation slip, unproved constants reworded, λ = 0 wording, bibliographic ids). Waiting for audit 1.
- 2026-12-07 18:27 PT — riesz-max-principle paper revision 1 (all 15 required fixes of both audits; 16 pp.). Sent to both auditors for confirmation.
- 2026-12-07 18:30 PT — sphere-skeletons v2 paper audit 1: PASS WITH FIXES (§8 correct, all second-pass fixes applied, new references verified; fixes: a proof for Theorem 1.10(c), one wording, the Kidambi count, a step reference, one justification). Waiting for v2 audit 2.
- 2026-12-07 18:31 PT — wat-conjecture VERIFIED (hostile audit: Main Theorem valid, minor wording fixes, new as far as we can tell; blind: all valid): the WAT conjecture of Nazarov–Shapiro holds and Shapiro's question [z^n]φ^n → 0 has a positive answer. N166 and N228 → SOLVED in repo.
- 2026-12-07 18:31 PT — hinf-large paper audit 1: PASS WITH FIXES (main theorems correct; local fixes). Revision 1 delegated to the paper writer (both audits merged).
- 2026-12-07 18:35 PT — riesz-max-principle paper FINAL (paper 62; both paper auditors PASS on revision 1; 16 pp.). sphere-skeletons v2 audit 2: PASS WITH FIXES (Proposition 8.1, case ∞ ∈ A) → v2 revision 1 delegated to the writer. tsirelson-moderate paper audit 1: PASS WITH FIXES (proofs, including the strengthened uniform Theorem 1, check out; four local fixes).
- 2026-12-07 18:36 PT — tsirelson-moderate paper audit 2: PASS WITH FIXES (mathematics complete, incl. the uniform Theorem 1). Revision 1 applies all required fixes of both audits (pages 8–9; [BG17] credit; "very large" only for C; the 3% threshold 7·10⁻²⁵); 15 pp. Sent to both auditors for confirmation.
- 2026-12-07 18:37 PT — hinf-large paper revision 1 (all required fixes of both audits; unproved constants worded as unproved; real-part sentence; 15 pp.). Sent to both auditors for confirmation.
- 2026-12-07 18:41 PT — tsirelson-moderate paper FINAL (paper 63; both paper auditors PASS on revision 1; 15 pp.; "Moderate deviations of smooth linear statistics of zeros of the Gaussian entire function in the full range t = o(r)"). README links it as final.
- 2026-12-07 18:41 PT — sphere-skeletons v2 revision 1 (all six required fixes of both v2 audits: proof of Theorem 1.10, the case ∞ ∈ A, wording, Kidambi count, a step reference, one justification; 34 pp.). Sent to both v2 auditors for confirmation.
- 2026-12-07 18:44 PT — hinf-large paper FINAL (paper 64; both paper auditors PASS on revision 1 and confirm the cosmetic revision 2; 15 pp.; "On the largeness of H^∞ in H²: an answer to a question of Nazarov"). README links it as final.
- 2026-12-07 18:45 PT — fifteenth wave launched (note-writer + constructor A each): sat-composition (N167, building on the verified WAT proof) and zygmund-exponent (N133, building on the rademacher-exponent dimension lemma).
- 2026-12-07 18:50 PT — sphere-skeletons paper version 2 FINAL (both v2 paper auditors PASS on revision 1; 34 pp.; supersedes version 1). Hygiene sweep: the search-term lists in ten earlier paper-audit reports that spelled out company and AI-lab names were rewritten as "a list of company, product and AI-lab names"; no paper, PDF or other file contains such names (BRIEF.md excepted).
- 2026-12-07 19:09 PT — wat-conjecture paper drafted (paper/wat-conjecture/, 12 pp., "The WAT conjecture for composition operators"); two independent paper audits launched (13 beyond-list items and book theorem numbers checked).
- 2026-12-07 19:21 PT — sat-composition constructor A claims the characterization of SAT composition operators (SAT ⟺ β < 1 a.e. on {|φ| = 1}; limit formula; unaudited). Hostile audit and blind reconstruction (S1–S4) launched.
- 2026-12-07 19:26 PT — zygmund-exponent constructor A: no β* < 2 in general; the exponent 2 explained (1 + 1), the dimension-lemma route shown to fail; exponent 1 (up to logs) for unions of K arcs and for spectra of bounded span, conditional on a statement inside Nazarov's proof (N93-P). Constructor B launched to prove (N93-P) and attack the Swiss-cheese case.
- 2026-12-07 19:41 PT — wat-conjecture paper audit 1: PASS WITH FIXES (all proofs and beyond-list items correct; 12 citation/presentation fixes). Waiting for audit 2.
- 2026-12-07 19:44 PT — wat-conjecture paper audit 2: PASS WITH FIXES (Theorem A and Corollary B re-derived from the paper alone, no gap; minor citation fixes and one proof sentence). Revision 1 delegated to the paper writer (both audits merged).
- 2026-12-07 19:52 PT — wat-conjecture paper revision 1 (all required fixes of both audits; Example 7.5 keeps "Blaschke product" with the auditor's proof; 12 pp.). Sent to both auditors for confirmation.
- 2026-12-07 19:54 PT — sat-composition blind reconstruction: the limit formula, the characterization (SAT ⟺ β < 1 a.e. on {|φ| = 1}) and the inner-function bound valid with independent proofs; the arc corollary valid once rotations are excluded. Hostile audit pending.
- 2026-12-07 19:55 PT — sat-composition VERIFIED (hostile: Theorems A, B valid, wording fixes, new as far as we can tell; blind: valid): strongly asymptotically Toeplitz composition operators characterized — for φ ≠ id, SAT ⟺ β < 1 a.e. on {|φ| = 1}. N167 → SOLVED in repo.
- 2026-12-07 20:11 PT — wat-conjecture paper FINAL (paper 65; both paper auditors PASS on revision 1 and confirm revision 2; 12 pp.; "The WAT conjecture for composition operators"; covers N166 and N228). README links it as final.
- 2026-12-07 20:35 PT — sat-composition paper drafted (paper/sat-composition/, 13 pp., "Strongly asymptotically Toeplitz composition operators"); two independent paper audits launched.
- 2026-12-07 20:36 PT — sixteenth wave launched (note-writer + constructor A each): semi-one-sided (N134) and density-zero-spectrum (N161).
- 2026-12-07 20:53 PT — zygmund-exponent constructor B: (N93-P) proved, so exponent 1 (up to logs) for unions of K arcs and for spectra of bounded span is unconditional; exponent 1 on periodic Swiss-cheese sets (Theorem B9); β* < 2 in general open. Hostile audit and blind reconstruction (Z1–Z6) launched.
- 2026-12-07 21:00 PT — sat-composition paper audit 1: PASS WITH FIXES (all proofs correct; missing hypotheses in the abstract and §1.3, one citation to add, wording). Waiting for audit 2.
- 2026-12-07 21:03 PT — sat-composition paper audit 2: PASS WITH FIXES (no mathematical error or gap; wording and credit fixes). Revision 1 delegated to the paper writer (both audits merged).
- 2026-12-07 21:13 PT — sat-composition paper revision 1 (all required fixes of both audits; 13 pp.). Sent to both auditors for confirmation.
- 2026-12-07 21:19 PT — sat-composition paper FINAL (paper 66; both paper auditors PASS on revision 1; 13 pp.; "Strongly asymptotically Toeplitz composition operators"). README links it as final.
- 2026-12-07 21:32 PT — zygmund-exponent hostile audit: no fatal error; all main claims valid (14 wording/bookkeeping fixes); new as far as we can tell: the K-arc and bounded-span bounds and the Swiss-cheese theorem (the arc case is known in stronger form). Blind reconstruction pending.
- 2026-12-07 21:46 PT — zygmund-exponent blind reconstruction: the one-step bound, exponent 1 (up to logs) for unions of K arcs and for bounded-span spectra, the B₂ lower bound, the failure of the dimension route and the implications all valid; the Swiss-cheese theorem inconclusive → level-2 blind launched. N133 → PARTIAL in repo (verified parts).
- 2026-12-07 21:59 PT — density-zero-spectrum constructor A: main question open; negative partial results (no indicator on separated Riesz skeletons; no function on fast lacunary spectra; no zero divisors). Hostile audit and blind reconstruction (D1–D4) launched.
- 2026-12-07 22:05 PT — zygmund-exponent: blind level 2 confirms the Swiss-cheese theorem (exponent 1 on periodic multi-scale Swiss cheese, uniformly in the scale ratio; jump lemma with ≤ n frequencies). All six N133 claims verified; paper writer next.
- 2026-12-07 22:07 PT — semi-one-sided constructor A: Q5 open; partial results (C > π necessary; log-free under actual-tail or monotone-majorant hypotheses; Theorem 2.4 with 64 + ε; log log for polynomially close spectra; the missing lemma (L*) implies Q5). Hostile audit and blind reconstruction (P1–P5) launched. zygmund-exponent paper writer launched.
- 2026-12-07 22:41 PT — density-zero-spectrum blind reconstruction: all four claims valid, three in stronger forms (no growth or independence hypotheses needed; Benedicks periodization). Hostile audit pending.
- 2026-12-07 22:47 PT — zygmund-exponent paper drafted (paper/zygmund-exponent/, 17 pp., "On the optimal exponent in Nazarov's quantitative Zygmund theorem"); two independent paper audits launched.
- 2026-12-07 22:51 PT — final deliverables prepared: scripts/build_report.py (REPORT.md draft committed: 237 problems, 77 with verified results, 66 final papers, 1101 pp.) and scripts/build_combined.py (paper.pdf; tested: 1104 pp., ≈ 20 MB, author metadata "Curated by Paata Ivanisvili"); paper.pdf to be built at the end.
- 2026-12-07 22:52 PT — semi-one-sided hostile audit: no fatal error; all claims valid (nine minor fixes; the missing lemma (L*) must be stated for n ≥ 1); Theorem A new as stated but of low novelty, Theorems C, D and Corollaries D.1–D.2 genuinely new. Blind reconstruction pending.
- 2026-12-07 22:55 PT — semi-one-sided VERIFIED (hostile + blind): C > π necessary; log-free under actual-tail / monotone-majorant hypotheses; Nazarov's theorem with 64 + ε; log log for polynomially close spectra and log-free for boundedly many scales; (L*) ⇒ Q5. N134 → PARTIAL in repo.
- 2026-12-07 22:57 PT — density-zero-spectrum VERIFIED (hostile + blind): no indicator on separated Riesz skeletons (which can have density zero) and no zero divisors on them (support recurrent) — new as far as we can tell; the lacunary exclusion is known (Nazarov 1993). N161 → PARTIAL in repo.
- 2026-12-07 23:19 PT — zygmund-exponent paper audit 2: PASS WITH FIXES (no gap in any proof; eight local text changes). Waiting for audit 1.
- 2026-12-07 23:20 PT — zygmund-exponent paper audit 1: PASS WITH FIXES (all proofs correct; overlapping local fixes). Revision 1 delegated to the paper writer (both audits merged).
- 2026-12-07 23:34 PT — zygmund-exponent paper revision 1 (all required fixes of both audits; 18 pp.). Sent to both auditors for confirmation.
- 2026-12-07 23:35 PT — semi-one-sided paper drafted (paper/semi-one-sided/, 16 pp., "On the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem"); two independent paper audits launched.
- 2026-12-07 23:38 PT — zygmund-exponent paper FINAL (paper 67; both paper auditors PASS on revision 1; 18 pp.; "On the optimal exponent in Nazarov's quantitative Zygmund theorem"). README and REPORT updated.
- 2026-12-07 23:49 PT — density-zero-spectrum paper drafted (paper/density-zero-spectrum/, 14 pp., "Spectra on separated skeletons and a question of Nazarov and Olevskii"); two independent paper audits launched.
- 2026-12-07 23:50 PT — semi-one-sided constructor B launched on the missing lemma (L*) (which would settle Q5).
- 2026-12-08 00:02 PT — semi-one-sided paper audit 1: PASS WITH FIXES (no error affecting any result; the beyond-list Propositions 4.3 and 5.4 check out; four local fixes). Waiting for audit 2.
- 2026-12-08 00:13 PT — semi-one-sided paper audit 2: PASS WITH FIXES (no mathematical error or gap; citation and naming fixes). Revision 1 delegated to the paper writer (both audits merged).
- 2026-12-08 00:22 PT — semi-one-sided paper revision 1 (all required fixes of both audits; 16 pp.). Sent to both auditors for confirmation.
- 2026-12-08 00:26 PT — density-zero-spectrum paper audit 2: PASS WITH FIXES (no mathematical error); scope correction: the known density-zero skeletons are already excluded for all functions by periodization, so Theorem 1 is new only in its generality. Waiting for audit 1; the N161 status wording will be toned down.
- 2026-12-08 00:28 PT — semi-one-sided paper FINAL (paper 68; both paper auditors PASS on revision 1; 16 pp.; "On the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem"). README and REPORT updated.
- 2026-12-08 00:32 PT — density-zero-spectrum paper audit 1: PASS WITH FIXES (all proofs correct; the same scope correction via Nazarov's partition condition). N161 status wording toned down (Theorem 1 new only in its generality; the zero-divisor theorem new). Revision 1 delegated to the paper writer.
- 2026-12-08 00:48 PT — density-zero-spectrum paper revision 1 (all required fixes of both audits; one consistent scope statement; 15 pp.). Sent to both auditors for confirmation.
- 2026-12-08 00:58 PT — density-zero-spectrum paper FINAL (paper 69; both paper auditors PASS on revision 1; 15 pp.; "Spectra on separated skeletons and a question of Nazarov and Olevskii"). README and REPORT updated.
- 2026-12-08 00:59 PT — problem-sheet sync launched for the ten verified problems whose sheets still said "No progress yet." (N047, N077, N083, N133, N134, N140, N161, N166, N167, N228).
- 2026-12-08 01:27 PT — problem sheets synced: the ten verified problems whose sheets said "No progress yet." now have full "Our progress" sections (answer, proof in brief, credit, still open, audit record, final paper); PDFs rebuilt (author metadata checked).
- 2026-12-08 01:27 PT — follow-up constructors B launched: quasisymmetry-scale (N083 question (a), beyond j_{0,1}) and hinf-large (N140, the sharp exponent of 1/β); semi-one-sided (L*) still running.
- 2026-12-08 01:52 PT — semi-one-sided constructor B: (L*) proved for every head (lacunary included) when F contains an arc of length 1/2 or a comb; consequence: Q5 log-free for interval concentration sets and for radially decreasing majorants of |f| (unaudited). Hostile audit B and blind reconstruction B (S1–S5) launched.
- 2026-12-08 02:10 PT — hinf-large constructor B claims exponent 2: C_*(β) ≤ 27.1β^{−2} (from 143β^{−4}), with the real-part form shown to be exactly of order β^{−2} (unaudited). Hostile audit B and blind reconstruction B (E1–E4) launched.
- 2026-12-08 02:25 PT — semi-one-sided blind reconstruction B: all five second-pass claims valid, with much stronger constants; the radially-decreasing-majorant case also follows classically. Hostile audit B pending.
- 2026-12-08 02:27 PT — semi-one-sided second pass VERIFIED (hostile B + blind B): (L*) for every head when the small set contains an arc or a comb; Q5 log-free for concentration sets made of ≤ q intervals (new for q ≥ 2; q = 1 and the radial-majorant case also follow from Paley–Wiener and Kovrijkine's Remez lemma). N134 stays partial (stronger); paper version 2 next.
- 2026-12-08 02:38 PT — hinf-large blind reconstruction B: exponent 2 confirmed with the better constant π√6 ≈ 7.7 (C_*(β) ≤ 7.7β^{−2}); non-uniform version, disc algebra and the real-part sharpness valid. Hostile audit B pending (constants to be checked).
- 2026-12-08 02:45 PT — hinf-large second pass VERIFIED (hostile B + blind B): exponent 2, C_*(β) ≤ 27.1β^{−2} (from 143β^{−4}; blind: π√6 ≈ 7.7), the disc algebra too; the real-part form is exactly of order β^{−2}. N140 stays solved; the sharp exponent for the modulus form is open in [1, 2]. Paper version 2 next.
- 2026-12-08 03:02 PT — semi-one-sided paper version 2 drafted (21 pp.; new §9: (L*) for arcs and combs, Q5 for interval concentration sets, the classical route for q = 1, limits of the method). Two independent v2 paper audits launched (v1 = e1a545c).
- 2026-12-08 03:24 PT — semi-one-sided v2 paper audit 1: PASS WITH FIXES (no mathematical error; every §9 proof holds with the stated, stronger constants; three local fixes). Waiting for v2 audit 2.
- 2026-12-08 03:26 PT — quasisymmetry-scale constructor B: the 1/log λ asymmetry at a zero for every radius c/n, c > 0 (fixed constant up to c < j_{1,1}; constant ≍ c beyond), ratio → 0 at growing radii, sharp star obstructions (unaudited). Hostile audit B and blind reconstruction B (W1–W5) launched.
- 2026-12-08 03:28 PT — semi-one-sided v2 paper audit 2: PASS WITH FIXES (no error; scope: arcs only with constants depending on the length). Version 2 revision 1 applies all required fixes of both v2 audits (21 pp.). Sent to both auditors for confirmation.
- 2026-12-08 03:32 PT — hinf-large paper version 2 drafted (22 pp.; Theorem 1.8 27.09β^{−2} in the disc algebra; Theorem 1.9 π√6β^{−2}; Proposition 1.10 real-part sharpness). Two independent v2 paper audits launched (v1 = 87ee307).
- 2026-12-08 03:32 PT — semi-one-sided paper version 2 FINAL (both v2 paper auditors PASS on revision 1; 21 pp.; supersedes version 1). README and REPORT updated.
- 2026-12-08 03:52 PT — hinf-large v2 paper audit 1: PASS WITH FIXES (no mathematical, scope or citation error; Theorem 1.9 with π√6 checks out; three presentation fixes). Waiting for v2 audit 2.
- 2026-12-08 03:55 PT — hinf-large v2 paper audit 2: PASS WITH FIXES (all new mathematics re-derived, no error; presentation fixes only). Version 2 revision 1 delegated to the writer (both audits merged).
- 2026-12-08 04:01 PT — quasisymmetry-scale blind reconstruction B: all five second-pass claims valid (the asymmetry at every radius c/n; growing radii; star obstructions; fixed backgrounds). Hostile audit B pending.
- 2026-12-08 04:10 PT — seventeenth wave launched: saw-maximal-paths (N210) hostile audit + two level-1 blind reconstructions of the 2026-12-06 claims, constructor B on (ML-Sat); new targets phi-symmetric-measures (N059), reflectionless-growth (N055), homogeneous-czo-wolff (N056), packing-cantor-sums (N191).
- 2026-12-08 04:13 PT — hinf-large (N140): both confirmations of v2 revision 1 PASS → paper version 2 FINAL (22 pp.). quasisymmetry-scale (N083): hostile audit B VALID WITH FIXES (no fatal error) → second pass VERIFIED: the wavelength-scale asymmetry for every c > 0 (C ≍ c), ratio → 0 at radii c_n/n → ∞, sharp star obstructions; N083 stays partial.
- 2026-12-08 04:30 PT — saw-maximal-paths blind reconstruction A: S1–S8 and S14 all valid (independent proofs; stronger constants in S1 and S14(a)).
- 2026-12-08 04:40 PT — saw-maximal-paths blind reconstruction B: surgery lemma, end reservoir, combs, tree no-go valid; Example E2's "not a switch" sub-claim false; hypothesis (ML-B) of the conditional assembly false as stated (exhaustive counterexample). The dominant-top reduction (S14) is unaffected.
- 2026-12-08 04:53 PT — homogeneous-czo-wolff (N056): first pass — not solved; structural lemmas and no-go facts; the question would follow (in a weaker form) from an unproved rigidity statement; target paused.
- 2026-12-08 04:57 PT — reflectionless-growth (N055): constructor A — no power lower bound; virial identities, isolated-cluster bounds, lacunary-shell rigidity; LAL ⇒ power growth along a sequence. Hostile audit, blind reconstruction and constructor B (LAL) launched.
- 2026-12-08 04:59 PT — saw-maximal-paths (N210): hostile audit — no fatal error. Verified: the DKNPS transfers, the surgery lemmas, the obstructions (combs, E1, tree no-go) and the dimension-2 reduction Q1 ⟺ (Sat); the conditional assembly withdrawn ((ML-B) false). No case of Q1 proved, so N210 stays red; a blind check of the strengthening S14' (any d, top weight percolates) follows.
- 2026-12-08 05:07 PT — phi-symmetric-measures (N059): constructor A — the JNT expectation holds on the line (complete classification) and fails in every dimension ≥ 2 (honeycomb and three-coset lattices); planar Gaussian growth ⇒ Mattila symmetry. Hostile audit and two blind reconstructions launched.
- 2026-12-08 05:09 PT — saw-maximal-paths: S14' verified (blind check): in every dimension, when the top weight percolates, the question is equivalent to the percolation statement (Sat).
- 2026-12-08 05:15 PT — packing-cantor-sums (N191): constructor A — positive packing measure for almost every pair (Theorem A); the critical case s = 1 is negative for every pair; the fixed-pair case reduces to a shrinking-target statement for the rotation by log a/log b. Hostile audit, blind reconstruction and constructor B (badly approximable ratios) launched.
- 2026-12-08 05:16 PT — reflectionless-growth blind reconstruction: all eight claims valid (virial identities, isolated-cluster bounds and flatness, lacunary-shell rigidity, LAL ⇒ growth along a sequence).
- 2026-12-08 05:19 PT — reflectionless-growth (N055): hostile audit — no fatal error (fixes F1–F5). VERIFIED → N055 partial (modest): isolated clusters are light and nearly flat, empty annuli force density growth, lacunary thin shells are rigid; no power lower bound.
- 2026-12-08 05:24 PT — saw-maximal-paths constructor B: (ML-Sat) proved away from the confined case; stretched-exponential bound; a weak form of the question (at least 2^{c√n/ln n} maximal walks) for every law with top value of probability ≥ 0.99 in d = 2. Hostile audit B and blind reconstruction D launched.
- 2026-12-08 05:27 PT — phi-symmetric-measures blind reconstruction A: the one-dimensional classification, the honeycomb / three-coset counterexamples (and their higher-dimensional versions), the discrete-measure equivalence and the bounded-support lemma all valid.
- 2026-12-08 05:34 PT — phi-symmetric-measures (N059): hostile audit — no error. VERIFIED → N059 SOLVED: the expected structure of phi-symmetric measures holds on the line and fails in every dimension ≥ 2 (honeycomb and three-coset lattices).
- 2026-12-08 05:48 PT — phi-symmetric-measures blind reconstruction B: open-pieces lemma, half-space/segment lemmas, the growth threshold s < 2 and Theorem P (planar Gaussian growth ⇒ Mattila symmetry) all valid; all N059 results now verified.
- 2026-12-08 05:48 PT — packing-cantor-sums hostile audit: no fatal error; Theorem A (positive packing measure for almost every pair) valid, new as far as we can tell but routine (Peres–Solomyak + Peres–Simon–Solomyak); minor fixes in §6.
- 2026-12-08 05:50 PT — packing-cantor-sums (N191): blind reconstruction — Theorem A, finiteness, the critical case and the density criterion valid; the Liouville obstruction inconclusive (level-2 check next). VERIFIED → N191 partial: positive packing measure for almost every pair; zero on the critical line for every pair.
- 2026-12-08 05:52 PT — saw-maximal-paths hostile audit B: constructor B's results valid (cosmetic fixes); the weak form of the question (≥ 2^{c√n/ln n} maximal walks) new as far as we can tell. Blind D pending.
- 2026-12-08 06:06 PT — packing-cantor-sums blind reconstruction E (level 2): the fixed-pair section (exact decomposition, corner spike, shrinking-target bound, Liouville obstruction) valid; all N191 claims now verified.
- 2026-12-08 06:16 PT — quasisymmetry-scale (N083): both confirmations of v2 revision 1 PASS → paper version 2 FINAL (28 pp.).
- 2026-12-08 06:40 PT — reflectionless-growth (N055): both confirmations of revision 1 PASS → paper FINAL (13 pp.). 70 final papers.
- 2026-12-08 06:42 PT — eighteenth wave launched: reflectionless-products (N060, product sub-case), flotation-homothety (N123, continuation from the N124 limit solutions), factory-moments (N186, moment conditions, building on N185).
- 2026-12-08 07:20 PT — flotation-homothety (N123): constructor A — no counterexample; rigidity theorem: C² limits of symmetric solutions with D → 1/2 are ellipses (the continuation route from non-elliptic Radon bodies fails). Hostile audit and blind reconstruction launched.
- 2026-12-08 07:20 PT — phi-symmetric-measures (N059): both confirmations of revision 1 PASS → paper FINAL (19 pp.). 71 final papers.
- 2026-12-08 07:31 PT — reflectionless-products (N060): constructor A — reflectionless product measures for R^s, s ∈ (d−1,d), are far richer than the known examples (two-weight lattices, non-equally-spaced periodic hyperplanes, (N+1)-parameter families); finite ones are single hyperplanes. Hostile audit and blind reconstruction launched.
- 2026-12-08 07:38 PT — factory-moments (N186): constructor A — the Besov condition suffices for uniformly finite α-th moments but is not necessary (separated bumps), and for 0 < α < 1 no condition on the approximation numbers alone characterises the property (cusp). Hostile audit and blind reconstruction launched.
- 2026-12-08 07:47 PT — flotation-homothety hostile audit: no gap; the rigidity theorem (C² limits with D → 1/2 are ellipses) valid and new as far as we can tell; minor fixes.
- 2026-12-08 07:48 PT — flotation-homothety (N123): blind reconstruction — all six claims valid. VERIFIED → N123 partial: C² limits of symmetric flotation homotheties with D → 1/2 are ellipses.
- 2026-12-08 07:53 PT — saw-maximal-paths (N210): blind reconstruction D — constructor B's results valid. VERIFIED → N210 partial: at least 2^{c√n/ln n} maximal self-avoiding walks for laws with dominant top value in d = 2, plus the verified reduction and obstructions.
- 2026-12-08 07:59 PT — reflectionless-growth constructor B: Light Annulus Lemma for 1 < s < 2 and a power lower bound µ(B(0,R)) ≥ cR^b for every s > 1 (exponents below s/2), unaudited; hostile audit and two blind reconstructions launched.
- 2026-12-08 08:00 PT — packing-cantor-sums (N191): both confirmations of revision 1 PASS → paper FINAL (15 pp.). 72 final papers.
- 2026-12-08 08:09 PT — reflectionless-products (N060): hostile audit — nothing invalid. VERIFIED → N060 partial (modest): reflectionless measures for R^s, s ∈ (d−1,d), include two-weight and non-equally-spaced periodic hyperplane families, with no finite list; catalogue wording ("conjectural list") corrected.
- 2026-12-08 08:18 PT — factory-moments hostile audit: all results valid (minor fixes); the bump and cusp examples (no characterisation of finite moments by approximation numbers alone) new as far as we can tell.
- 2026-12-08 08:23 PT — reflectionless-growth hostile audit B: no gap in the power lower bound (cosmetic fixes); new as far as we can tell. Two blind reconstructions pending.
- 2026-12-08 08:24 PT — factory-moments (N186): blind reconstruction — all valid. VERIFIED → N186 partial. reflectionless-growth blind B1: the power lower bound for 1 < s < 2 verified (blind B2 for all s > 1 pending).
- 2026-12-08 08:33 PT — reflectionless-growth (N055): blind B2 valid → second pass VERIFIED: the first power lower bound µ(B(0,R)) ≥ cR^b for every nonzero reflectionless measure for R^s, every s ∈ (1, d−1) (exponents below s/2; Question 10.4 itself open).
- 2026-12-08 09:08 PT — nineteenth wave launched (2.5 h time box): nodal-concentration-bf (N095), continuous-factorization (N215).
- 2026-12-08 09:35 PT — nodal-concentration-bf (N095): constructor A — lower tail of the nodal component count at the optimal speed R² for Bargmann–Fock and white-noise fields (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-08 09:40 PT — continuous-factorization (N215): constructor A — the factorization formula for Brownian polymers in white-in-time mollified noise (d ≥ 3, L² region) for every σ < 1 with a polynomial rate, sharp along ballistic rays (unaudited); audits launched. flotation-homothety: paper audit 1 PASS WITH FIXES; revision 1 launched.
- 2026-12-08 09:51 PT — flotation-homothety (N123): both confirmations of revision 1 PASS → paper FINAL (13 pp.). 73 final papers.
- 2026-12-08 09:54 PT — nodal-concentration-bf blind reconstruction: the lower tail at speed R², its optimality and the upper-tail obstruction all valid. Hostile audit pending.
- 2026-12-08 09:56 PT — nodal-concentration-bf (N095): hostile audit — valid with minor fixes. VERIFIED → N095 partial: the lower tail of the planar nodal component count at the optimal speed R² (Bargmann–Fock and white-noise fields).
- 2026-12-08 09:59 PT — continuous-factorization blind reconstruction: the tilted factorization, the HKLN form for every σ < 1 (even with a better exponent) and the ballistic sharpness (for β > 0) all valid. Hostile audit pending.
- 2026-12-08 10:03 PT — continuous-factorization (N215): hostile audit — valid; novelty incremental (σ < 3/4 already in Cosco–Nakajima–Nakashima 2022). VERIFIED → N215 partial (modest); literature status corrected to PARTIALLY SOLVED (openness block and problems.yaml).
- 2026-12-08 10:10 PT — reflectionless-growth (N055): both confirmations of v2 revision 1 PASS → paper version 2 FINAL ("Power growth of reflectionless measures for Riesz transforms", 25 pp.).
- 2026-12-08 10:18 PT — reflectionless-products (N060): both confirmations of revision 1 PASS → paper FINAL (20 pp.). 74 final papers. Stale "awaiting" lines removed from the status sections of four final papers.
- 2026-12-08 10:20 PT — nodal-concentration-bf (N095): paper drafted (15 pp.); two independent paper audits launched.
- 2026-12-08 10:22 PT — problem sheets synced: N055 (second pass; version 2 final), N060, N123, N186, N210.
- 2026-12-08 10:26 PT — saw-maximal-paths (N210) and factory-moments (N186): both confirmations of revision 1 PASS → papers FINAL (19 and 18 pp.). 76 final papers. Sheets of N060, N186, N210 marked paper final.
- 2026-12-08 10:28 PT — continuous-factorization (N215): paper drafted (11 pp.); two independent paper audits launched.
- 2026-12-08 10:35 PT — twentieth wave launched (2 h time box): bounded-onb-exponentials (N187), boundary-doubling-lipschitz (N099).
- 2026-12-08 10:49 PT — continuous-factorization paper audit 2: PASS WITH FIXES (5 wording/citation fixes, no mathematical error; CNN Remark B.2 is not implied by the bound of their Theorem B.1).
- 2026-12-08 10:54 PT — nodal-concentration-bf paper audits 2 and 1: PASS WITH FIXES (4 wording/citation fixes each, two of them shared; no mathematical error). Revision 1 launched.
- 2026-12-08 10:55 PT — The owner extended the project: new hard deadline Fri 2026-12-11 11:00 PT (PST). Continue from the current state; do not finalize on Dec 8. Only problems verified STILL OPEN are attacked. The repository is being made public, and its README intro becomes "A public collection of open problems found in Fedor Nazarov's papers, assembled by Grok Bot" with smaller status disks.
- 2026-12-08 11:00 PT — twenty-first wave launched (~3 h): bilipschitz-factorization (N082), spherical-harmonic-components (N089), barker-larman-planar (N116), bm-energy-real-variable (N151); all STILL OPEN.
- 2026-12-08 11:02 PT — nodal-concentration-bf (N095): revision 1 applied (15 pp.); confirmations by both paper auditors launched.
- 2026-12-08 11:03 PT — continuous-factorization paper audit 1: PASS WITH FIXES (5 wording/credit fixes, none affecting a theorem). Revision 1 launched.
- 2026-12-08 11:11 PT — nodal-concentration-bf (N095): both confirmations of revision 1 PASS → paper FINAL (15 pp.). 77 final papers. Sheet sync for N095 and N215 launched.
- 2026-12-08 11:11 PT — Public README format landed (commit 2121ef03: intro "A public collection of open problems found in Fedor Nazarov's papers, assembled by Grok Bot.", 20 px status disks, tables fit the README width; generated by scripts/build_index.py).
- 2026-12-08 11:13 PT — continuous-factorization (N215): revision 1 applied (12 pp.); confirmations by both paper auditors launched. README rebuilt with the new generator (N095 paper final).
- 2026-12-08 11:19 PT — boundary-doubling-lipschitz (N099): constructor A — d = 2 any Lipschitz constant; exact-cone vertex monotonicity; polyhedral Lipschitz graphs in every dimension; LMNN Lemma 4 at one scale (Dini-flat boundaries, explicit growth for C¹ moduli); cones with Dini-flat sides (unaudited). Hostile audit and blind reconstruction launched.
- 2026-12-08 11:23 PT — Owner request: the bare work-domain word removed from STATE.md (normal commit, no history rewrite); nzsanitize.py now redacts that word in any case as well as such addresses, on every line.
- 2026-12-08 11:27 PT — continuous-factorization (N215): both confirmations of revision 1 PASS → paper FINAL (12 pp.). 78 final papers.
- 2026-12-08 11:30 PT — Problem sheets N095 and N215 synced (both papers final; N215 previous results corrected for Cosco–Nakajima–Nakashima 2022; N095 reference author corrected).
- 2026-12-08 11:28 PT — README: the other agent replaced <wbr> by zero-width spaces and adapted math for the hosting site's renderer (commit 2a347c30, README.md and scripts/build_index.py).
- 2026-12-08 11:30 PT — bounded-onb-exponentials (N187): constructor A — bounded orthonormal bases for all arithmetic progressions (C ≈ 1.35, Geronimus polynomials), separated frequencies, coarse lattices, polynomials, clusters with large gaps (unaudited). Hostile audit and blind reconstruction launched.
- 2026-12-08 11:48 PT — bilipschitz-factorization (N082): constructor A — the factorization map of Nazarov–Polterovich–Sodin is not uniformly bi-Lipschitz (already for constant q); exact bi-Lipschitz models; residue formula (unaudited). Hostile audit and blind reconstruction launched.
- 2026-12-08 11:50 PT — spherical-harmonic-components (N089): constructor A — near separable harmonics the Eremenko–Jakobson–Nadirashvili count is exactly optimal; a two-scale construction gives limsup ≥ 1/4 + 0.001 conditional on a tube lemma (unaudited). Lemma T completion, hostile audit and blind reconstruction launched.
- 2026-12-08 11:53 PT — Second-pass candidates ranked (targets/SECOND_PASS_CANDIDATES.md; 39 STILL OPEN candidates, top 12 detailed).
- 2026-12-08 11:58 PT — twenty-second wave (second passes, ~3 h): N146 (BNS sublevel bound), N064 (Lemma RS), N078 (huge deviations), N181 (quasi-analytic nonlinearities), N211 (Lemma M).
- 2026-12-08 12:00 PT — boundary-doubling-lipschitz hostile audit: no fatal error; Theorem C known in substance (Cai–Zhuge, polytopes), D.3 equivalent to the known C^{1,Dini} case; cones with Dini-flat sides and the log-spiral reduction new but elementary. Blind reconstruction pending.
- 2026-12-08 12:04 PT — bounded-onb-exponentials blind reconstruction (level 1): all five statements valid, with better constants (arithmetic progressions C ≈ 1.03; clusters with gaps 8n²). Hostile audit pending.
- 2026-12-08 12:12 PT — boundary-doubling-lipschitz (N099): blind reconstruction — all five statements valid. VERIFIED → N099 partial (modest): bounded boundary doubling index at conical points of Lipschitz cones with Dini-flat sides (any dimension, any Lipschitz constant) and in the plane; polytopes credited to Cai–Zhuge (added to the openness record).
- 2026-12-08 12:12 PT — bounded-onb-exponentials hostile audit: no fatal error; the arithmetic-progression theorem new as far as we can tell; the cluster theorems unconditional (Landau; Watson). bilipschitz-factorization blind reconstruction: all five statements valid (H1 needs F ≠ cφ). 
- 2026-12-08 12:16 PT — bounded-onb-exponentials (N187): VERIFIED → N187 partial: bounded orthonormal bases of exponentials, after a bounded change of density, for every arithmetic progression (uniform constant).
- 2026-12-08 12:19 PT — spherical-harmonic-components blind reconstruction (level 1): nonsingular maximisers and the near-separable bound m(n−m+1) both valid. Hostile audit and Lemma T pending.
- 2026-12-08 12:25 PT — gef-deviations (N078) constructor B: sharp log-asymptotics of huge deviations of smooth linear statistics of GEF zeros at polynomial scales, uniform version with a rate, and large-c asymptotics at t = cr³ (unaudited). Hostile audit B and blind reconstruction B launched.
- 2026-12-08 12:27 PT — mini-observations (N146) constructor B: the |E|^{c+ε} sublevel bound of Borichev–Nazarov–Sodin proved; the dependence on δ_0 is necessary; the log-corrected form is false (unaudited). Hostile audit and blind reconstruction launched.
- 2026-12-08 12:29 PT — spherical-harmonic-components hostile audit: no fatal error; the near-separable optimality theorem new as far as we can tell; the two-scale construction still conditional on Lemma T; Leydold's 1993 conjecture (1/4 optimal for nonsingular harmonics) must be cited — the construction would disprove it.
- 2026-12-08 12:34 PT — spherical-harmonic-components (N089): interim verdict — VERIFIED → N089 partial (modest): the 1/4 construction is exactly optimal near separable harmonics.
- 2026-12-08 12:33 PT — bilipschitz-factorization hostile audit: no fatal error (fixes: φ bounded above and below; L² holomorphy); the NPS-map result new as far as we can tell; the one-sided Lipschitz route stays open.
- 2026-12-08 12:38 PT — bilipschitz-factorization (N082): VERIFIED → N082 partial (modest): the quasiconformal factorization map of Nazarov–Polterovich–Sodin is not uniformly bi-Lipschitz, already for constant potentials.
- 2026-12-08 12:36 PT — smooth-backward-uniqueness (N181) constructor B: backward uniqueness extended from analytic to quasi-analytic Denjoy–Carleman nonlinearities (composition condition M_l/l! log-convex); time regularity with Gevrey bonus (unaudited). Hostile audit B and blind reconstruction B launched.
- 2026-12-08 12:43 PT — gef-deviations blind reconstruction B (level 1): the uniform huge-deviation asymptotics, the polynomial-scale corollary and the t = cr³ large-c asymptotics all valid. Hostile audit B pending.
- 2026-12-08 12:48 PT — gradient-curve-tail (N064) constructor B: the first pass's Lemma RS is false as stated; a corrected robust-spiral theorem RS′ gives Λ(R) ≤ 26R^{3/2}(log R)^{1/4} (unaudited). Hostile audit B and blind reconstruction B (including the tentacle lemma) launched.
- 2026-12-08 12:56 PT — gef-deviations (N078) second pass: hostile audit B valid with fixes, blind B valid → VERIFIED: sharp log-asymptotics of huge deviations λ ≫ r², uniformly in r (N078 stays partial, stronger). Paper version 2 next.
- 2026-12-08 12:54 PT — barker-larman-planar (N116) constructor A: structure results (first variation, equal rotation numbers, uniqueness near discs with odd denominator, at most three intersection components force equality), an exact reduction, and a numerical near-counterexample (chord defect 2·10⁻¹³ for K and its quarter rotation near the disc of radius √2); missing an existence lemma (unaudited). Phase 2 (computer-assisted existence), hostile audit and blind reconstruction launched.
- 2026-12-08 12:58 PT — smooth-backward-uniqueness blind reconstruction B (level 1): time regularity, backward uniqueness for quasi-analytic classes, and the example class all valid. Hostile audit B pending.
- 2026-12-08 12:59 PT — mini-observations N146 hostile audit: valid with fixes (attributions), no gap; the |E|^{c+ε} theorem new as far as we can tell. Blind reconstruction pending.
- 2026-12-08 13:00 PT — spherical-harmonic-components (N089): Lemma T proved in full by constructor A; the two-scale construction claims c_N ≥ 0.2510821 unconditionally (would disprove Leydold's 1993 conjecture). Hostile audit of Lemma T and Theorem 4, and blind reconstructions at levels 1 and 2 (in parallel) launched.
- 2026-12-08 13:03 PT — mini-observations N146 blind reconstruction: all valid, by a different route that gives a stronger sharp-order bound (Theorem S, one proof).
- 2026-12-08 13:04 PT — N146: VERIFIED → SOLVED in this repository: the |E|^{c+ε} bound of Borichev–Nazarov–Sodin holds (with the ideal and log-corrected bounds failing). Theorem S (sharp order |E|^c (log 1/|E|)^{−2(1−c)}) under hostile audit and an independent blind reconstruction.
- 2026-12-08 13:08 PT — Checkpoint: nothing stalled. Tier-B second passes launched (N231, N123, N068, N210); sheet sync for N078, N082, N089, N099, N146, N187.
- 2026-12-08 13:09 PT — lpp-weights (N211) constructor B: Lemma (M) and (M′) under a heavy lower tail by zigzag detour families; Question q:lower of the published paper answered positively (unaudited). Hostile audit B and blind reconstruction B launched.
- 2026-12-08 13:12 PT — smooth-backward-uniqueness (N181) second pass: hostile audit B valid with fixes, blind B valid → VERIFIED: backward uniqueness for quasi-analytic Denjoy–Carleman nonlinearities (N181 stays partial, stronger). Paper version 2 next.
- 2026-12-08 13:14 PT — barker-larman-planar blind reconstruction (level 1): first-variation kernel, equal rotation numbers and the intersection counts all valid. Hostile audit and phase 2 pending.
- 2026-12-08 13:22 PT — boundary-doubling-cones (N099): paper drafted (13 pp.); two independent paper audits launched.
- 2026-12-08 13:25 PT — gradient-curve-tail hostile audit B: valid with minor fixes; the corrected robust-spiral theorem and Λ(R) ≤ 26R^{3/2}(log R)^{1/4} new as far as we can tell. Blind reconstruction B pending.
- 2026-12-08 13:25 PT — bounded-onb-exponentials (N187): paper drafted (13 pp.); two independent paper audits launched.
- 2026-12-08 13:28 PT — N146 Theorem S hostile audit: valid (sharp order |E|^c (log 1/|E|)^{−2(1−c)} at every fixed δ, with wording fixes); independent blind reconstruction pending.
- 2026-12-08 13:34 PT — gradient-curve-tail (N064) second pass: blind B valid, hostile B valid with minor fixes → VERIFIED: Λ(R) ≤ 26R^{3/2}(log R)^{1/4}, the length tail of gradient curves is heavier than the distance tail (N064 stays partial, stronger). Paper version 2 next.
- 2026-12-08 13:35 PT — barker-larman-planar hostile audit: no fatal error; the near-counterexample confirmed at 40 digits (and improved). Problem sheets N078, N082, N089, N099, N146, N187 synced.
- 2026-12-08 13:36 PT — barker-larman-planar (N116): interim verdict VERIFIED → N116 partial (modest): rigidity results near odd-denominator discs; numerical near-counterexamples near the disc of radius √2 (exact solution open, phase 2 running).
- 2026-12-08 13:38 PT — lpp-weights hostile audit B: all valid; Lemma (M) and (M′) under a heavy lower tail, Question q:lower answered positively (new as far as we can tell). Blind reconstruction B pending.
- 2026-12-08 13:40 PT — lpp-weights (N211) second pass: blind B valid, hostile B valid → VERIFIED → N211 SOLVED: the DKNPS theorems hold for countable value sets and unbounded integrable weights exactly under an exponential upper tail.
- 2026-12-08 13:43 PT — N146 Theorem S: independent blind reconstruction valid → VERIFIED: the sharp order |E|^c (log 1/|E|)^{−2(1−c)} of the minimal sublevel length.
- 2026-12-08 13:42 PT — N089 Theorem 4: blind reconstruction (level 1, statement only) VALID with an independent construction; c_N ≥ 0.2510807 certified. Hostile audit of Lemma T pending.
- 2026-12-08 13:44 PT — mini-observations N231 constructor B: the natural bounded version of Nazarov's almost-periodicity question answered yes (boundary spectra a.e. in one countable set; sharp log⁺ majorant; Weyl and Besicovitch versions), unaudited. Hostile audit and blind reconstruction launched.
- 2026-12-08 13:46 PT — gef-deviations (N078): paper version 2 (25 pp., new section on huge deviations); two version-2 paper audits launched.
- 2026-12-08 13:50 PT — N089 Theorem 4: blind reconstruction level 2 VALID (Lemma T, count, c_N ≥ 0.25108207); hostile audit of Lemma T pending.
- 2026-12-08 13:50 PT — flotation-homothety (N123) constructor B: Problem local of the paper answered positively (C⁹-close symmetric solutions with D near ½ are ellipses), unaudited. Hostile audit B and blind reconstruction B launched.
- 2026-12-08 13:52 PT — bilipschitz-factorization (N082): paper drafted (14 pp.); two independent paper audits launched.
- 2026-12-08 13:58 PT — **N089 Theorem 4 VERIFIED** (hostile audit of Lemma T + blind reconstructions at levels 1 and 2): the maximal number of nodal components of degree-n spherical harmonics is at least (1/4 + 0.00108)n² asymptotically; for every n ∈ 28ℕ with n ≥ 2128 there are nonsingular harmonics of degree n = 2k with more than k² + k + 1 nodal domains, disproving the conjecture in Leydold's 1993 thesis. N089 → partial (substantial). Paper writer launched.
- 2026-12-08 14:13 PT — smooth-backward-uniqueness (N181): paper version 2 (26 pp.; quasi-analytic Denjoy–Carleman nonlinearities); two independent paper audits launched.
- 2026-12-08 14:20 PT — gef-deviations (N078) paper version 2 FINAL (both v2 paper audits PASS, 0 required fixes; 25 pp.).
- 2026-12-08 14:20 PT — skeleton-topology (N068) constructor B: computer-assisted certification that configuration Θ occurs with positive probability (answers the project's own earlier Question 12.4 negatively; NSV Question 12.5 stays open), unaudited; hostile audit and independent re-certification launched.
- 2026-12-08 14:20 PT — N231 (almost periodicity at the centre): hostile audit of constructor B VALID WITH FIXES (Theorem A answers the natural bounded version positively); blind reconstruction pending.
- 2026-12-08 14:27 PT — lpp-weights (N211): paper version 2 (29 pp.; DKNPS properties iff exponential upper tail for integrable atomic laws); two independent paper audits launched.
- 2026-12-08 14:39 PT — bounded-onb-exponentials (N187): both confirmations of revision 1 PASS → paper FINAL (13 pp.). 79 final papers. scripts/build_index.py now links a paper PDF only once it is tracked by git (no dead links to drafts).
- 2026-12-08 14:41 PT — spherical-harmonic-components (N089): paper drafted (22 pp., "Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold"); two independent paper audits launched.
- 2026-12-08 14:43 PT — sublevel-logarithmic-potentials (N146): standalone paper drafted (12 pp., "Sublevel sets of logarithmic potentials on an interval: the sharp order"); two independent paper audits launched. problems.yaml: optional `paper` field (paper directory when it differs from the target).
- 2026-12-08 14:47 PT — gradient-curve-tail (N064): paper version 2 (23 pp.; Theorem D, Λ(R) ≤ 26R^{3/2}(log R)^{1/4} via a robust spiral); two independent paper audits launched.
- 2026-12-08 14:49 PT — boundary-doubling-cones (N099): both confirmations of revision 1 PASS → paper FINAL (13 pp.). 80 final papers.
- 2026-12-08 14:52 PT — **N123 second pass VERIFIED** (hostile B + blind B): Problem local of the flotation-homothety paper answered positively (C⁹-close symmetric solutions with D ∈ (23/50, ½) are ellipses; uniform neighbourhood on [D_0, ½) with ANRSY). N123 partial (stronger); paper v2.
- 2026-12-08 14:52 PT — **N231 SOLVED** (hostile + blind): the natural bounded (Bohr) version of almost periodicity at the centre holds; sharp log⁺ size condition; bounded Weyl/Besicovitch versions. Standalone paper writer launched.
- 2026-12-08 15:10 PT — boundary-doubling-lipschitz (N099) constructor B: Problem 2 of the paper (conical almost monotonicity, the first pass's smallest missing lemma) answered positively, and S(h) < ∞ for stratified uniformly Dini-conical domains; unaudited; hostile audit and blind reconstruction launched.
- 2026-12-08 15:12 PT — bm-energy-real-variable (N151) constructor A: Theorem A (new one-sided class beyond V_β), Proposition B (the existing real-variable two-step method cannot prove the energy theorem), Theorem D (quantized test), missing lemma (QN); unaudited; hostile and blind launched. Problem sheets N123 and N231 synced.
- 2026-12-08 15:15 PT — smooth-backward-uniqueness (N181): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (26 pp.; quasi-analytic Denjoy–Carleman nonlinearities).
- 2026-12-08 15:17 PT — **N068 second pass VERIFIED** (hostile + independent re-certification): configuration Θ occurs with positive probability in the GEF gradient-flow skeleton (computer-assisted, rigorous), answering the project's own earlier Question 12.4 negatively; NSV Question 12.5 open. Paper v2 launched.
- 2026-12-08 15:26 PT — rademacher-exponent (N080) constructor B: κ* ≤ 3 claimed (improving the verified κ* ≤ 4), via a sharper count of the spreading gain; unaudited; hostile audit and blind reconstruction launched.
- 2026-12-08 15:27 PT — lpp-weights (N211): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (29 pp.; DKNPS properties iff exponential upper tail for integrable atomic laws). N068 problem sheet synced (Θ result).
- 2026-12-08 15:28 PT — flotation-homothety (N123): paper version 2 (22 pp.; answer to Problem local); two independent paper audits launched.
- 2026-12-08 15:33 PT — barker-larman-planar (N116) phase 2 VERIFIED (hostile + independent re-certification): rigorous ε-counterexamples to the planar Barker–Larman problem (a body at distance ≥ 0.16 from its quarter rotation with tangent-chord defect ≤ 2.4·10⁻⁹⁰); an exact counterexample remains unproved.
- 2026-12-08 15:39 PT — almost-periodic-centre (N231): standalone paper drafted (15 pp.); two independent paper audits launched.
- 2026-12-08 15:49 PT — **N099 second pass VERIFIED** (hostile + blind): conical almost monotonicity (the paper's Problem 2) and uniform boundedness of the doubling index for stratified uniformly Dini-conical domains. N099 partial (stronger). Paper v2 and sheet sync launched.
- 2026-12-08 15:49 PT — gradient-curve-tail (N064): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (23 pp.; Theorem D). N080 blind reconstruction B VALID (κ* ≤ 3).
- 2026-12-08 15:55 PT — **N151 VERIFIED, partial (modest, negative)**: the two-step real-variable method cannot prove the Beurling–Malliavin energy theorem (finite-energy weights without the required majorants; new as far as we can tell); a one-sided extension of Vasilyev's class (known in substance).
- 2026-12-08 15:56 PT — sublevel-logarithmic-potentials (N146): both confirmations of revision 1 PASS → paper FINAL (12 pp.). 81 final papers.
- 2026-12-08 15:58 PT — **N080 second pass VERIFIED** (hostile B + blind B): κ* ≤ 3 for the distributional inequality for Rademacher Fourier series (previously ≤ 4; answers the paper's Problem 8.1); 2 ≤ κ* ≤ 3 now. Paper v2 and sheet sync launched.
- 2026-12-08 16:02 PT — checkpoint: N116 paper writer and N089 constructor B (better constant) launched.
- 2026-12-08 16:06 PT — skeleton-topology (N068): paper version 2 (33 pp.; configuration Θ certified); two independent paper audits launched.
- 2026-12-08 16:17 PT — flotation-homothety (N123): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (22 pp.; local rigidity, C⁸).
- 2026-12-08 16:20 PT — **spherical-harmonic-components (N089): paper FINAL** (22 pp., "Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold"; both confirmations of revision 2 PASS; interval-certified constants). 82 final papers.
- 2026-12-08 16:28 PT — almost-periodic-centre (N231): both confirmations of revision 1 PASS → paper FINAL (16 pp.). 83 final papers.
- 2026-12-08 16:30 PT — boundary-doubling-cones (N099): paper version 2 (22 pp.; conical almost monotonicity, stratified Dini-conical domains); two independent paper audits launched.
- 2026-12-08 16:36 PT — bilipschitz-factorization (N082): both confirmations of revision 2 PASS → paper FINAL (14 pp.). 84 final papers.
- 2026-12-08 16:39 PT — rademacher-exponent (N080): paper version 2 (25 pp.; κ* ≤ 3); two independent paper audits launched.
- 2026-12-08 16:47 PT — mini-observations: version 2 (correction) pointing to the N231 and N146 standalone papers; two correction audits launched.
- 2026-12-08 16:52 PT — barker-larman-planar (N116): paper drafted (14 pp., rigidity near odd discs and rigorous near-counterexamples); two independent paper audits launched.
- 2026-12-08 17:03 PT — mini-observations: version 2 (correction) FINAL (both correction audits PASS); it now cites the N231 and N146 standalone papers.
- 2026-12-08 17:28 PT — skeleton-topology (N068): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (33 pp.; configuration Θ certified).
- 2026-12-08 17:32 PT — checkpoint: report and combined-PDF dry runs OK (84 final papers, 1496 pp.); N123 constructor C (lower m) and a sheet-consistency QA launched.
- 2026-12-08 17:33 PT — rademacher-exponent (N080): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (25 pp.; κ* ≤ 3).
- 2026-12-08 17:46 PT — boundary-doubling-cones (N099): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (22 pp.; conical almost monotonicity, stratified Dini-conical domains).
- 2026-12-08 17:47 PT — new first pass launched on N053 (AD-regular purely unrectifiable measure with bounded z̄/z² singular integral; STILL OPEN).
- 2026-12-08 17:50 PT — barker-larman-planar (N116): paper revision 1 done (14 pp.); confirmations by both paper auditors launched.
- 2026-12-08 18:00 PT — barker-larman-planar (N116): both confirmations of revision 1 PASS → paper FINAL (14 pp.; rigidity near odd discs, rigorous near-counterexamples near the disc of radius √2). 85 final papers.
- 2026-12-08 18:29 PT — ad-regular-zbar-kernel (N053): first pass done (unaudited; not solved; reflectionless 60° line arrangements, self-similar criterion, four-corner set unbounded); constructor B launched (no-go for self-similar candidates).
- 2026-12-08 18:30 PT — rademacher-exponent (N080): third pass launched (Problem DL: exponent exactly 3; attempts below 3).
- 2026-12-08 18:32 PT — flotation-homothety (N123): constructor C proves local rigidity at C⁴ for D ∈ (7/18, ½) with explicit γ (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-08 19:00 PT — rademacher-exponent (N080): constructor C proves power 2 for product sets (new Turán lemma for distances to subspaces; unaudited); DL still open; hostile audit and blind reconstruction launched.
- 2026-12-08 19:02 PT — checkpoint; bounded-onb-exponentials (N187): second pass launched on the two-cluster problem.
- 2026-12-08 19:19 PT — flotation-homothety (N123): third pass VERIFIED (hostile VALID WITH FIXES + blind level 2) — uniform local rigidity near ellipses in C⁴ for D ∈ (7/18, ½) with explicit γ; N123 stays partial (stronger).
- 2026-12-08 19:27 PT — rademacher-exponent (N080): third pass VERIFIED (hostile + blind) — exponent 2, sharp, for product sets via a new Turán lemma for distances to a subspace; N080 stays partial (stronger).
- 2026-12-08 19:45 PT — ad-regular-zbar-kernel (N053): constructor B claims no SSC self-similar counterexample exists (any similarities; all kernels in the span, incl. all k_t); hostile audit and blind reconstruction launched.
- 2026-12-08 20:00 PT — bounded-onb-exponentials (N187): constructor B proves a 3.31-good pair for a point of multiplicity n plus one point (unaudited); hostile audit and blind reconstruction launched; two-cluster problem still open.
- 2026-12-08 20:31 PT — checkpoint; bounded-onb-exponentials (N187): third pass launched on the separated two-cluster regime.
- 2026-12-08 20:43 PT — rademacher-exponent (N080): both confirmations of version 3, revision 1 PASS → paper version 3 FINAL (33 pp.; exponent 2 for product sets).
- 2026-12-08 20:50 PT — bounded-onb-exponentials (N187): second pass VERIFIED (hostile + blind) — a point of multiplicity n plus one point has a 3.31-good pair (Theorem B1), new Jacobi–Anger partial-sum bound; N187 stays partial (stronger).
- 2026-12-08 20:53 PT — flotation-homothety (N123): both confirmations of version 3, revision 1 PASS → paper version 3 FINAL (27 pp.; uniform local rigidity in C⁴ with explicit constants).
- 2026-12-08 21:16 PT — ad-regular-zbar-kernel (N053): blind B proved the sector criterion and the Huovinen check but not Theorem B; level-2 blind reconstruction launched with the lemma chain.
- 2026-12-08 21:47 PT — ad-regular-zbar-kernel (N053): VERIFIED (hostile + level-2 blind) → N053 PARTIAL (modest): no self-similar SSC set supports a bounded z̄/z² operator (any similarities), nor any non-zero kernel of the span (all k_t).
- 2026-12-08 21:52 PT — second passes launched on N060 (reflectionless measures on a half-line) and N234 (progressions of clusters).
- 2026-12-08 22:35 PT — reflectionless-products (N060): constructor B answers the paper's half-line problem negatively (power density and atomic examples) and the mixed problem positively (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-08 23:07 PT — bounded-onb-exponentials (N187): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (18 pp.; one point plus a cluster).
- 2026-12-08 23:15 PT — reflectionless-products (N060): second pass VERIFIED (hostile + blind) — half-spaces with power density and atomic accumulating hyperplanes are reflectionless; rigidity results; N060 stays partial (stronger).
- 2026-12-08 23:17 PT — turan-small-sets (N234): constructor B proves Problem Q for progressions of clusters with s = o(n), including the paper's open configuration (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-08 23:31 PT — checkpoint; second passes launched on N161 (density-zero spectrum, Problem dioph) and N178 (chemotaxis, γ-uniform kernel bound).
- 2026-12-08 23:36 PT — ad-regular-zbar-kernel (N053): both confirmations of revision 2 PASS → paper FINAL (18 pp.; "Singular integrals with kernel z̄/z² on self-similar sets"). 86 final papers.
- 2026-12-08 23:57 PT — turan-small-sets (N234): second pass VERIFIED (hostile + blind) — Problem Q for progressions of clusters of size o(n) at every spacing, including the paper's open configuration; N234 stays partial (stronger).
- 2026-12-09 00:06 PT — density-zero-spectrum (N161): constructor B answers the paper's Problem dioph positively (non-Pisot geometric skeletons; unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 00:36 PT — density-zero-spectrum (N161): second pass VERIFIED (hostile + blind) — Problem dioph answered positively via Berend's criterion (credited); class of Problem 1 non-empty; N161 stays partial.
- 2026-12-09 00:38 PT — reflectionless-products (N060): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (30 pp.; half-line and mixed problems answered).
- 2026-12-09 01:01 PT — checkpoint; second passes launched on N132 (Zygmund for unions) and N138 (Nazarov's L¹ inequality at Δ → 1).
- 2026-12-09 01:24 PT — chemotaxis-bound (N178): constructor B proves the paper's Problem kernel (γ-uniform rim bound) and the plateau rate γ^(1/4) (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 01:42 PT — turan-small-sets (N234): both confirmations of version 2, revision 1 PASS → paper version 2 FINAL (30 pp.; progressions of clusters).
- 2026-12-09 01:45 PT — mps-inequality (N138): constructor B proves Nazarov's L¹ inequality at the critical length for two-block sets and k lattice runs (constant 1/(260k); unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 01:49 PT — density-zero-spectrum (N161): both confirmations of version 2, revision 2 PASS → paper version 2 FINAL (22 pp.; Problem dioph answered).
- 2026-12-09 02:25 PT — zygmund-union (N132): constructor B (reduction lemma, a new class of sets E, computer-assisted bounds; Question 9.1 open; unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 02:31 PT — checkpoint; second passes launched on N223 (lattice Lebesgue constants, ML-B) and N233 (random sparse Zygmund).
- 2026-12-09 02:36 PT — mps-inequality (N138): second pass VERIFIED (hostile + blind) — Nazarov's L¹ inequality at the critical length for two-block sets and k lattice runs; N138 stays partial (stronger).
- 2026-12-09 02:56 PT — zygmund-union (N132): second pass VERIFIED (hostile + blind) — reduction of the test case, a new class of sets E, computer-assisted bounds on the constants; N132 stays partial.
- 2026-12-09 03:12 PT — random-sparse-zygmund (N233): constructor B proves the question for fixed sets and for bounded-rank Bohr-type sets, incl. the paper's open test family (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 03:22 PT — chemotaxis-bound (N178): second pass VERIFIED (hostile + blind) — the paper's Problem kernel answered; plateau rate exactly γ^(1/4) for radial data; N178 stays partial (stronger).
- 2026-12-09 03:24 PT — lattice-lebesgue (N223): constructor B2 refutes the paper's missing lemma ML-B and proves the ln²N bound for unions of convex sets and rectilinear sets (unaudited); hostile audit and blind reconstruction launched.
- 2026-12-09 03:47 PT — random-sparse-zygmund (N233): second pass VERIFIED (hostile + blind) — fixed sets uniformly, polynomial families, bounded-rank Bohr-type sets (the paper's open test family settled); N233 stays partial (stronger).
- 2026-12-09 03:52 PT — mps-inequality (N138): paper version 2 FINAL (17 pp.; two-block sets, protected lattice runs) after two independent paper audits and one revision round.
- 2026-12-09 03:58 PT — zygmund-union (N132): paper version 2 FINAL (22 pp.; Lemma D, Proposition F, Proposition C) after two independent paper audits and one revision round.
- 2026-12-09 04:17 PT — lattice-lebesgue (N223): third round VERIFIED (hostile + blind) — the paper's missing lemma ML-B answered negatively; the lattice statement uniformly for unions of convex sets and rectilinear sets; N223 stays partial.
- 2026-12-09 04:56 PT — chemotaxis-bound (N178): paper version 2 FINAL (24 pp.; γ-uniform rim kernel bound, plateau supremum of exact order γ^(1/4)) after two independent paper audits and one revision round.
- 2026-12-09 04:58 PT — random-sparse-zygmund (N233): paper version 2 FINAL (26 pp.; fixed sets uniformly without Bourgain, polynomial families, bounded-rank Bohr-type sets) after two independent paper audits and one revision round.
- 2026-12-09 05:14 PT — bonnesen-constant-sections (N110): VERIFIED partial (hostile + blind) — no body with a mirror hyperplane (no body of revolution) answers Bonnesen's question; second-order reduction near the ball and rigidity for support functions of bounded degree.
- 2026-12-09 05:26 PT — lattice-lebesgue (N223): paper version 3 FINAL (39 pp.; ML-B answered negatively, uniform bounds for unions of convex sets and rectilinear sets) after two independent paper audits and one revision round.
- 2026-12-09 06:09 PT — dilation-transport (N105): second pass VERIFIED (hostile + blind) — in dimension one the sharp Bobkov–Nazarov dilation inequality follows from one global transference plan, answering the case singled out in the source; N105 stays partial (n ≥ 2 by plans open).
- 2026-12-09 06:14 PT — poincare-cube-lp (N205): VERIFIED partial (hostile + blind) — in every fixed dimension the sharp L^p Poincaré constant on the cube equals 1 near p = 2 (not the INV constant); the coordinate function is locally extremal uniformly in n; κ_p < 1 on [1, 1.1122].
- 2026-12-09 06:43 PT — bonnesen-sections (N110): paper FINAL (Paper 87, 16 pp.; mirror symmetry excludes bodies of revolution, second-order rigidity near the ball) after two independent paper audits and one revision round.
- 2026-12-09 07:08 PT — bonnesen-klee-uniqueness (N109): VERIFIED partial (hostile + blind) — second-order and finite-dimensional local uniqueness from maximal sections and projections near the ball (up to reflection); partners of bodies of revolution are bodies of revolution (d ≥ 4; d = 3 up to an odd horizontal term).
- 2026-12-09 07:24 PT — dilation-transport (N105): paper version 2 FINAL (24 pp.; one global transference plan gives the sharp dilation inequality in dimension one) after two independent paper audits and one revision round.
- 2026-12-09 07:28 PT — central-section-perimeters (N114, N115): VERIFIED partial (hostile + blind) — constant section perimeters force a ball, and equal perimeters force equality, for bodies C²-close to the ball; convex bodies of revolution with constant perimeters are balls; non-convex counterexamples near the ball show convexity is needed.
- 2026-12-09 07:32 PT — mps-inequality (N138): third round VERIFIED (hostile + blind) — Nazarov's inequality at the critical length for sets whose twist varies logarithmically (absolute constant); slowly twisted segments protected; a negative answer needs unboundedly many fast twist changes.
- 2026-12-09 07:35 PT — poincare-cube-lp (N205): paper FINAL (Paper 88, 14 pp.; the L^p Poincaré constant on the cube is 1 near p = 2 in every fixed dimension; κ_p < 1 on [1, 1.1122]) after two independent paper audits and one revision round.
- 2026-12-09 08:45 PT — bonnesen-klee-uniqueness (N109): paper FINAL (Paper 89, 15 pp.; second-order and local uniqueness from maximal sections and projections; partners of bodies of revolution) after two independent paper audits and one revision round.
- 2026-12-09 08:56 PT — central-section-perimeters (N114, N115): paper FINAL (Paper 90, 18 pp.; rigidity and uniqueness for perimeters of central sections in C² near the ball, convex bodies of revolution, non-convex examples) after two independent paper audits and one revision round.
- 2026-12-09 09:14 PT — mps-inequality (N138): paper version 3 FINAL (25 pp.; slowly twisted sets and segments; a negative answer needs unboundedly many fast twist changes) after two independent paper audits and two revision rounds.
- 2026-12-09 10:01 PT — bergman-angular-mass (N062): VERIFIED partial (modest, incremental) — explicit Bergman constants C < 5.0543 and the angular-mass inequality without univalence for every sector of half-angle above 83.70° (Ortel–Smith argument; previously 85.91°).
- 2026-12-09 10:13 PT — bounded-onb-exponentials (N187): fourth pass VERIFIED (hostile + blind, levels 1–2) — the two-cluster space P_(n−1) ⊕ e_D P_(m−1) has a good pair with a constant depending only on m (explicitly 8.88 for m = 2), uniformly in n and D.
- 2026-12-09 10:33 PT — flotation-homothety (N123): fourth pass VERIFIED (incremental) — explicit C³ and C² local rigidity near ellipses with neighbourhoods proportional to (1/2 − D) and (1/2 − D)²; chord identities; an obstruction for uniform results below C⁴.
- 2026-12-09 11:43 PT — reflectionless-products (N060): third pass VERIFIED (hostile + blind) — concentric spheres Σ_j λ^(jκ*) σ_(λ^j) are reflectionless for exactly one κ*(λ): a reflectionless measure that is not a product measure; every growth exponent in (d, d+β) occurs; self-similar half-line measures need exponent ≥ 1+β/2 (equality only for t_+^(β/2) dt).
- 2026-12-09 11:52 PT — heat-smoothing-real (N213): VERIFIED partial (modest; hostile + blind) — the weak form of the heat smoothing conjecture is equivalent to the conjecture; for levels d ≥ θn the weak form, the constant-one form and a dimension-dependent Bernstein inequality are equivalent; top tails, narrow spectra in any Banach space; at p = 6 the weak-form constant is at most 0.3673 (exact arithmetic).
- 2026-12-09 11:57 PT — bergman-angular-mass (N062): paper FINAL (Paper 91, 11 pp.; explicit Bergman constants C < 5.0543 and the angular-mass inequality without univalence for every sector of half-angle above 83.6969°) after two independent paper audits and one revision round.
- 2026-12-09 12:07 PT — rademacher-exponent (N080): fourth pass VERIFIED (hostile + blind) — band-limited Rademacher Fourier series satisfy the inequality on every set with exponent 2 (N polynomial in 1/μ(E)), so a counterexample needs exponentially large spectral spread; few-section, varying-sign and threshold sets; twisted fat Cantor sets defeat the product method. 2 ≤ κ* ≤ 3 unchanged.
- 2026-12-09 12:09 PT — bounded-onb-exponentials (N187): paper version 3 FINAL (29 pp.; two-cluster spaces P_(n−1) ⊕ e_D P_(m−1) have good pairs with constants depending only on m — 8.88 for m = 2, 5266 for m = 3 — uniformly in n and D) after two independent paper audits and one revision round.
- 2026-12-09 13:01 PT — boundary-doubling-lipschitz (N099): third pass VERIFIED (hostile + blind) — at log-spiral vertices the doubling index is bounded unless the function vanishes to infinite order, and it is bounded for moderate twist |β| m_X < 1 (any Lipschitz constant); gauge extension (|β| ≤ 1.15 certified for one profile); non-monotone doubling at spiral vertices.
- 2026-12-09 13:18 PT — heat-smoothing-real (N213): paper FINAL (Paper 92, 12 pp.; weak form equivalent to the heat smoothing conjecture, proportional-level equivalence, top tails, narrow spectra, certified p = 6 bounds) after two independent paper audits and one revision round.
- 2026-12-09 13:28 PT — reflectionless-products (N060): paper version 3 FINAL (42 pp.; non-product reflectionless measures on concentric spheres, all growth exponents in (d, d+β), the self-similar half-line bound) after two independent paper audits and one revision round.
- 2026-12-09 13:34 PT — rademacher-exponent (N080): paper version 4 FINAL (48 pp.; band-limited Rademacher Fourier series on every set, few-section and threshold sets, obstructions to the product method) after two independent paper audits and one revision round.
- 2026-12-09 13:52 PT — uncentered-maximal-dimension (N029): VERIFIED partial (modest; hostile + blind) — for cubes the lower-bound constant cannot grow with the dimension (≤ the one-dimensional value, non-increasing in n), and a fractional form of the Bennett–Sharpley tiling problem would give the sharp dimension-free value; for balls every tested family grows with n; small-λ bound (n−2)λ + O(n²λ²) for balls.
- 2026-12-09 14:27 PT — boundary-doubling-lipschitz (N099): paper version 3 FINAL (36 pp.; log-spiral vertices — Mellin–Floquet dichotomy, bounded doubling for moderate twist, gauge extension) after two independent paper audits and one revision round.
- 2026-12-09 14:40 PT — projection-body-fixed-points (N108): VERIFIED partial (modest; hostile + blind) — structure of non-strictly-convex fixed points of the projection body operator in ℝ³ (prisms or narrow mixed types; Z+C, Z+I, Z+C+I excluded); bodies of revolution are cylinders or strictly convex; the cylinder repels strictly convex perturbations.
- 2026-12-09 15:17 PT — ad-regular-zbar-kernel (N053): third pass VERIFIED (hostile + blind) — the z̄/z² singular integral is unbounded on every uniformly separated finitely-patterned Moran set (any pattern sequence), and for all kernels of the span on periodic and random Moran sets; touching cells at outline level (bounded iff the set lies in a line).
- 2026-12-09 15:49 PT — uncentered-maximal-dimension (N029): paper FINAL (Paper 93, 12 pp.; no growth for cubes, a fractional form of the Bennett–Sharpley tiling problem giving the sharp dimension-free value, growth for balls, small-λ bound) after two independent paper audits and one revision round.
- 2026-12-09 16:14 PT — projection-body-fixed-points (N108): paper FINAL (Paper 94, 15 pp.; structure of non-strictly-convex fixed points in ℝ³, exclusions, bodies of revolution, cylinder repulsion) after two independent paper audits and one revision round.
- 2026-12-09 16:37 PT — uncentered-maximal-dimension (N029): second pass VERIFIED (hostile + blind, three independent exact checkers) — the fractional tiling lemma with constant 1 is false (a 128×128 square with two unit holes; every n ≥ 2), as are the level-set and restricted inequalities for cubes; constant 2^(n/2) holds, giving a lower bound for squares when p < 2. The conjectured sharp value is not refuted.
- 2026-12-09 16:43 PT — busemann-petty-5-8 (N112): VERIFIED partial (modest; hostile + blind) — faces of solutions of the fifth Busemann–Petty problem are points or strictly convex facets; bodies of revolution are strictly convex (n ≥ 4); in ℝ⁴ real-analytic bodies of revolution are ellipsoids. N113 (eighth problem): no progress claimed.
- 2026-12-09 17:07 PT — ad-regular-zbar-kernel (N053): paper version 2 FINAL (33 pp.; z̄/z² singular integrals on self-similar and Moran sets — every uniformly separated Moran set, periodic/random Moran sets for the span, touching cells) after two independent paper audits and two revision rounds.
- 2026-12-09 19:16 PT — uncentered-maximal-dimension (N029): paper version 2 FINAL (20 pp.; the fractional tiling statement with constant 1 is false in every dimension n ≥ 2 by an exact certificate; covering constant 2^(n/2)) after two independent paper audits and two revision rounds.
- 2026-12-09 20:06 PT — busemann-petty-5 (N112): paper FINAL (Paper 95, 15 pp.; faces of solutions of the fifth Busemann–Petty problem, bodies of revolution, the ℝ⁴ results; Conjecture S numerics corrected) after two independent paper audits and three revision rounds.
- 2026-12-09 21:37 PT — projection-body-fixed-points (N108): Paper 94 version 2 FINAL (28 pp.; type (C_n) excluded; zonoids of revolution: scalar equation, Jensen inequality, regularity, near-ball, monotone and polynomial uniqueness theorems) after two independent paper audits and two revision rounds.
- 2026-12-09 22:31 PT — one-sided-morgan-distribution (N130): paper FINAL (Paper 96, 20 pp.; sharp one-sided Morgan theorem with one condition in distribution; doubly distributional problem open) after two independent paper audits and two revision rounds.
- 2026-12-10 01:24 PT — busemann-petty-5 (N112): Paper 95 version 2 FINAL (25 pp.; bodies of revolution in higher dimensions: Radon meridians in every dimension, r_e r_p = RZ, jet count; attribution corrections) after two independent paper audits and two revision rounds.
- 2026-12-10 02:40 PT — projection-body-fixed-points (N108): Paper 94 version 3 FINAL (36 pp.; types (𝒫₃) and (𝒫₄) excluded by exact positivity certificates, so fixed points ΠK = TK with at most four atoms are strictly convex or prisms; the (𝒫ₙ) systems for every n; slice certificates for (𝒫₅)) after two independent paper audits and one revision round.
- 2026-12-10 02:45 PT — projection-body-fixed-points (N108): sixth pass VERIFIED (hostile + blind) — one uniform exact certificate excludes the near-pencil type for every number of atoms, so every fixed point ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism (Lemma M of Paper 94 proved); N108 stays PARTIAL (stronger); Paper 94 version 4 writer launched.
- 2026-12-10 02:50 PT — busemann-petty-5-8 (N112): third pass VERIFIED (hostile + blind) — in every even dimension n ≥ 4, a body of revolution solving the fifth Busemann–Petty problem whose radial function crosses the same-axes ellipsoid finitely often is that ellipsoid (no smoothness); real-analytic solutions of revolution in even dimensions are ellipsoids; crossing lemma for planar convex bodies; N112 stays PARTIAL (stronger); Paper 95 version 3 writer and constructor D launched.
- 2026-12-10 03:47 PT — projection-body-fixed-points (N108): Paper 94 version 4 FINAL (41 pp.; new title '… in R³: finitely many atoms, bodies of revolution and a scalar equation'; Lemma M proved: fixed points ΠK = TK in ℝ³ with finitely many atoms are strictly convex or prisms, by one uniform exact certificate for every number of atoms) after two independent paper audits and two revision rounds.
- 2026-12-10 03:56 PT — busemann-petty-5 (N112): Paper 95 version 3 FINAL (33 pp.; crossing lemma for planar convex bodies; in every even dimension a solution of revolution crossing the same-axes ellipsoid finitely often is that ellipsoid; analytic solutions of revolution in even dimensions are ellipsoids) after two independent paper audits and one revision round.
- 2026-12-10 04:10 PT — bm-energy-real-variable (N151): paper FINAL (Paper 97, 14 pp.; an obstruction to the two-step real-variable proof of the Beurling–Malliavin energy theorem: a finite-energy train of logarithmic spikes defeats the majorant step) after two independent paper audits and two revision rounds.
- 2026-12-10 04:15 PT — flotation-homothety (N123): paper version 4 FINAL (37 pp.; explicit local rigidity near ellipses in C³ and C² with radii 3.3·10⁻⁶(½ − D) and 1.37·10⁻³(½ − D)², the exact chord identities, the C³ forms of (E3), (E4) with sharp order λ, and a quadratic-level obstruction) after two independent paper audits and one revision round.
- 2026-12-10 04:30 PT — triangle-dissection (N230): VERIFIED partial (modest; hostile + blind) — no new admissible n; certified impossibility for grid-aligned dissections of the side-7 triangle (7 cell-made; 7, 14, 42 tile-made; 21 by one pass) and the side-11 triangle (11 cell-made); no grid-aligned heptiamond tiling of side ≤ 42; literature: public unrefereed heptiamond tilings give 7j² ∈ S for j ≥ 36. Paper writer launched.
- 2026-12-10 04:35 PT — flotation-homothety (N123): fifth pass VERIFIED (hostile + blind + level-2 blind for the high-frequency inversion) — uniform local rigidity in C³: symmetric bodies with K^D = λK, D ∈ (7/18, ½), C³-close to an ellipse (1.87·10⁻⁹ after an affine map) are ellipses, uniformly in D; the tame estimate holds; N123 stays PARTIAL (stronger); paper version 5 writer launched.
- 2026-12-10 04:42 PT — heat-smoothing-real (N213): second pass VERIFIED (hostile + blind) — power trick: Problem prob:L1 (hence the symmetric problem) at p = 6, 10, 14, …; the conjecture on tails of level d ≥ θn for every θ > 1 − 2/p at these p; transfer to odd multiples, so 1 < p ≤ 3 decides; N213 stays PARTIAL (stronger); literature: an unrefereed Nov 2026 note claims failure for 1 < p < 2; paper version 2 writer launched.
- 2026-12-10 04:46 PT — reflectionless-products (N060): fourth pass VERIFIED (hostile + blind) — half-line classification c·t_+^{β/2}; under (H1) every bounded gap has an atom at an endpoint (prob:gaps); finitely-many-gaps structure and growth R^{1+β/2}; two-atom threshold r_* > 2 and every number of gaps; N060 stays PARTIAL (stronger); paper version 4 writer launched.
- 2026-12-10 05:02 PT — chemotaxis-bound (N178): third pass VERIFIED (hostile + blind) — radial L¹→L∞ bound of order γ^{1/4} at every radius (exact order; Problem prob:radial), Bessel-density bounds and conj:F proved, conj:L(ii) false as stated; N178 stays PARTIAL (stronger); paper version 3 writer launched (with an erratum for a false numerical remark of version 2).
- 2026-12-10 05:13 PT — triangle-dissection (N230): paper FINAL (Paper 98, 10 pp.; certified impossibility for grid-aligned congruent dissections of the side-7 and side-11 triangles; heptiamond tilings; literature: 7j² for j ≥ 36 and squarefree parts 11, 17, 19 occur) after two independent paper audits and one revision round.
- 2026-12-10 05:22 PT — poincare-cube-lp (N205): second pass VERIFIED (hostile + blind + level-2 blind) — Problem prob:gauss answered positively: the Gaussian L^p Poincaré inequality with constant 1 holds in every dimension for p close to 2; N205 stays PARTIAL (stronger); paper version 2 writer launched.
- 2026-12-10 05:30 PT — bilipschitz-factorization (N082): second pass VERIFIED (hostile + blind) — the local scale factor of the NPS map is bounded below uniformly in N without a derivative bound, so the one-sided Lipschitz bound fails for the NPS construction (Problem prob:lip negative); N082 stays PARTIAL (stronger); paper version 2 writer launched.
- 2026-12-10 05:40 PT — flotation-homothety (N123): paper version 5 FINAL (46 pp.; uniform local rigidity in C³ for D ∈ (7/18, ½)); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 05:50 PT — heat-smoothing-real (N213): paper version 2 FINAL (19 pp.; power trick: Problem prob:L1 at p ∈ {6, 10, 14, …}; transfer q → mq); both paper audits PASS WITH FIXES, revisions 1–2 confirmed by both.
- 2026-12-10 06:00 PT — reflectionless-products (N060): paper version 4 FINAL (57 pp.; half-line classification HL, Theorem GAP, finite-gap structure G, two-atom threshold AH); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 06:08 PT — busemann-petty-5-8 (N112): fourth pass VERIFIED (hostile + blind) — every origin-symmetric convex body of revolution solving the fifth Busemann–Petty problem in every even dimension n ≥ 6 is an ellipsoid, no smoothness (new as far as we can tell); N112 stays PARTIAL (stronger); Paper 95 version 4 writer launched.
- 2026-12-10 06:16 PT — uncentered-maximal-dimension (N029): third pass VERIFIED (hostile + blind) — dimension-free level-set inequality for M_λ over every symmetric convex body; for 1 < p < 2 the uncentered maximal function has a lower bound > 1 independent of the dimension (the source's Question (a) answered for p < 2); C^cov_n < 2 for every n; N029 stays PARTIAL (stronger); paper version 3 writer launched.
- 2026-12-10 06:18 PT — chemotaxis-bound (N178): paper version 3 FINAL (31 pp.; radial bound of exact order γ^{1/4} at every radius, Conjecture F, item (ii) of conj:L false); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 06:28 PT — bilipschitz-factorization (N082): paper version 2 FINAL (20 pp.; the NPS map's local scale factor is bounded below, so it is not uniformly Lipschitz; Problem prob:lip negative); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 06:33 PT — chemotaxis-bound (N178): fourth pass VERIFIED (hostile + blind) — non-radial data in a fixed ball keep the radial order γ^{1/4}; the L¹→L∞ norm is ≲ γ^{3/4} for all data (t ≥ 2), so the non-radial exponent lies in [1/2, 3/4]; the proposed lemma (M2D) is false as stated; N178 stays PARTIAL (stronger); paper version 4 writer launched.
- 2026-12-10 06:35 PT — poincare-cube-lp (N205): paper version 2 FINAL (21 pp.; Gaussian L^p Poincaré inequality with constant 1 for p ∈ [p₀, 2), all dimensions); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 06:59 PT — reflectionless-products (N060): fifth pass VERIFIED (hostile + blind) — under (H1), Lemma AC on every atom-free interval of the support (continuous positive density) by displacement convexity; non-atomic case classified; prob:full under (H1) when the closure of the atoms is Lebesgue-null; open: interior atoms; N060 stays PARTIAL (stronger); paper version 5 writer launched.
- 2026-12-10 07:13 PT — uncentered-maximal-dimension (N029): paper version 3 FINAL (26 pp.; dimension-free lower bounds for 1 < p < 2 for every symmetric convex body; covering constant below 2); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 07:20 PT — busemann-petty-5 (N112): Paper 95 version 4 FINAL (39 pp.; every (BP5) body of revolution in even dimension n ≥ 6 is an ellipsoid); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 07:33 PT — chemotaxis-bound (N178): paper version 4 FINAL (37 pp.; non-radial bounds: γ^{1/4}(1+ρ) for data in a disk, γ^{3/4} for all data, exponent in [1/2, 3/4]); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 07:35 PT — busemann-petty-5-8 (N112): fifth pass VERIFIED (hostile + blind) — every origin-symmetric convex body of revolution solving the fifth Busemann–Petty problem in ℝ⁴ is an ellipsoid (no smoothness); with the fourth pass, in every even dimension n ≥ 4; N112 stays PARTIAL (stronger); Paper 95 version 5 writer launched.
- 2026-12-10 07:38 PT — uncentered-maximal-dimension (N029): fourth pass VERIFIED (hostile + blind) — Question (a) of Ivanisvili–Jaye–Nazarov answered for every p > 1: the uncentered maximal function satisfies ||Mf||_p ≥ (1 + c(p))||f||_p with c(p) > 0 independent of the dimension, for every symmetric convex body (centred transport + Bourgain's theorem); N029 stays PARTIAL (substantially stronger); paper version 4 writer launched.
- 2026-12-10 07:40 PT — chemotaxis-bound (N178): fifth pass VERIFIED (hostile + blind) — ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all data (t ≥ 2), so the non-radial exponent is exactly 1/2; N178 stays PARTIAL (substantially stronger); paper version 5 writer launched.
- 2026-12-10 07:51 PT — reflectionless-products (N060): paper version 5 FINAL (65 pp.; Lemma AC on atom-free intervals, non-atomic classification, prob:full under (H1) for a Lebesgue-null closure of the atoms); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 08:28 PT — uncentered-maximal-dimension (N029): paper version 4 FINAL (32 pp.; Question (a) answered for every p: dimension-free lower bounds for the uncentered maximal function over every symmetric convex body); both paper audits PASS WITH FIXES, revisions 1–2 confirmed by both.
- 2026-12-10 08:34 PT — busemann-petty-5 (N112): Paper 95 version 5 FINAL (45 pp.; every (BP5) body of revolution in every even dimension n ≥ 4 is an ellipsoid); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 08:40 PT — chemotaxis-bound (N178): paper version 5 FINAL (43 pp.; ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all data, non-radial exponent exactly 1/2); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-10 09:40 PT — chemotaxis-bound (N178): sixth pass VERIFIED (hostile + blind) — the factor log γ is needed (‖P_Tρ₀‖_∞ ≥ cγ^{1/2}T⁻¹log γ for 1 ≤ T ≤ γ^{1/2}) and the upper bound Cγ^{1/2}log γ holds from t ≥ 1, so ‖P_t‖_{1→∞} ≍ γ^{1/2}log γ for every t ∈ [1,2]; N178 stays PARTIAL (substantially stronger); paper version 6 writer launched.
- 2026-12-10 09:50 PT — reflectionless-products (N060): sixth pass VERIFIED (hostile + blind) — under (H1) every atom of a k-reflectionless measure is an isolated point of its support; hence Lemma AC in full and the paper's Problem prob:full under (H1) (full support ⟹ ν = b·m₁), half-line support ⟹ b·t_+^{β/2}dt, and every bounded gap has an isolated endpoint; a clean confirmation blind of the main theorem launched; N060 stays PARTIAL (stronger); paper version 6 writer launched.
- 2026-12-10 11:20 PT — reflectionless-products (N060): paper version 6 FINAL (72 pp.; isolated atoms under (H1), Lemma AC in full, the full-support problem answered under (H1)); both paper audits PASS WITH FIXES, revision 1 (12 replacements) confirmed by both.
- 2026-12-10 11:31 PT — chemotaxis-bound (N178): paper version 6 FINAL (51 pp.; the factor log γ is needed (Theorem N), Theorem L from t ≥ 1, exact order γ^{1/2}log γ on [1,2] (Corollary M), the (∗) caveat removed); both paper audits PASS WITH FIXES, revision 1 (14 replacements) confirmed by both.
- 2026-12-10 11:40 PT — chemotaxis-bound (N178): seventh pass VERIFIED (hostile + blind, clean access) — two-sided bounds for the half-time: under (1.6) (data supported in {L/2 ≤ |x| ≤ L}, supp η ⊂ B₂) τ_C ≤ C(L²/max{γ, log(εM₀)} + 1), with no additive log γ (known in substance from KNRY Thm 7.3), and τ_C ≥ cL²/max{γ, log(εM₀) + min{2 log L, log⁺(1/(εθ))}}; so τ_C ≍ L²/max{γ, log(εM₀)} in the polynomial regime; N178 stays PARTIAL (substantially stronger); N179(b) half answered; paper version 7 writer launched.
- 2026-12-10 12:12 PT — reflectionless-products (N060): seventh pass VERIFIED (hostile + blind, clean access) — the window arguments need no (H1): for every k-reflectionless measure, atoms are isolated, every bounded gap has an atom at an endpoint (prob:gaps), intervals of the support carry continuous positive densities, and full support forces b·m₁ (prob:full answered for all reflectionless product measures); (H1) holds away from accumulation points of atoms; N060 stays PARTIAL (substantially stronger); paper version 7 writer launched.
- 2026-12-10 13:18 PT — chemotaxis-bound (N178): paper version 7 FINAL (60 pp.; two-sided half-time bounds: Theorems O, P, Corollary Q; trapping lemma; no additive log γ, credited to KNRY Thm 7.3); both paper audits PASS WITH FIXES, revision 1 (12 replacements) confirmed by both.
- 2026-12-10 14:20 PT — reflectionless-products (N060): paper version 7 FINAL (86 pp.; the window identity and the main results without (H1): atoms isolated, gaps, intervals of the support, full support ⟹ b·m₁, half-lines; (H1) off accumulation points of atoms); both paper audits PASS WITH FIXES, revision 1 (15 replacements) confirmed by both.
- 2026-12-10 14:52 PT — chemotaxis-bound (N178): eighth pass VERIFIED (hostile + blind, clean access) — Lemma T (trapped mass keeps reacting at rate ≳ θ/γ) and the two-sided half-time τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}} in all regimes (radial); the formula of the problem holds in the polynomial regime and fails in the gap regime. **N178 → ANSWERED for radial data (progress full; result disproved).** Paper version 8 writer launched.
- 2026-12-10 16:31 PT — uncentered-maximal-dimension (N029): sixth pass VERIFIED (hostile + backup blind, clean access) — (OM_C) holds; for Euclidean balls and cross-polytopes the gain of the uncentered maximal function is bounded below independently of the dimension for every λ ∈ (0,1] and every p > 1 (question (a) for these bodies at every λ); every body: dimension-free for λ close to 1; N029 stays PARTIAL (substantially stronger); paper version 5 writer launched.
- 2026-12-10 16:46 PT — chemotaxis-bound (N178): paper version 8 FINAL (72 pp.; the answer for radial data: Theorem R (two-sided τ_C in all regimes), Corollary S (the formula of the source fails in the gap regime), Theorem T (trapped reaction)); both paper audits PASS WITH FIXES, revision 1 (12 replacements, [AKY] cited, three output files force-added) confirmed by both.
- 2026-12-10 18:24 PT — uncentered-maximal-dimension (N029): paper version 5 FINAL (42 pp.; Theorem F and Section 8: the outside mass, question (a) for balls and cross-polytopes at every λ, every body for λ near 1); both paper audits PASS WITH FIXES, revision 1 (14 replacements) confirmed by both.
- 2026-12-10 20:40 PT — reflectionless-products (N060): tenth pass VERIFIED (hostile + blind, clean access) — statement (NS) without (H1) is FALSE: periodic k-reflectionless measures with nowhere dense support and a non-atomic part carried by two-sided limits of atoms (variational construction over monotone rearrangements); reflectionless product measures can charge accumulation hyperplanes; periodic atom + slab measures for every weight; N060 stays PARTIAL (substantially stronger); paper version 8 writer launched.
- 2026-12-10 21:36 PT — reflectionless-products (N060): paper version 8 FINAL (96 pp.; Theorem ND: (NS) without (H1) is false — periodic reflectionless measures with nowhere dense support and a non-atomic part on two-sided limits of atoms; Theorem PS: atom + slab measures; (NS) under (H1) open); both paper audits PASS WITH FIXES, revision 1 (10 replacements) confirmed by both.
- 2026-12-10 23:56 PT — reflectionless-products (N060): eleventh pass VERIFIED (hostile + blind): (NS) under (H1) reduced to the explicit gap law (LG) for finite periodic equilibria (stress characterization, convergence of discrete minimizers, discrete maximum principle); paper version 9 FINAL (104 pp.; both paper audits PASS WITH FIXES, two revision rounds confirmed).
- 2026-12-11 00:20 PT — reflectionless-products (N060): twelfth pass VERIFIED (hostile + blind): every discrete periodic reflectionless configuration has gaps ≥ κ_β²(c_r+c_{r+1})/Σc (monotone harmonic measure; merging never shrinks the other gaps), so with the eleventh-pass reduction the statement (NS) of the paper is FALSE even under (H1): reflectionless measures with (H1) whose non-atomic part (bounded density) sits on two-sided limits of atoms and whose support is nowhere dense.
- 2026-12-11 01:20 PT — reflectionless-products (N060): paper version 10 FINAL (114 pp.; Section 17: gap law for all discrete periodic equilibria, Theorem 17.18: (NS) fails under (H1)); both paper audits PASS WITH FIXES, two revision rounds confirmed.
- 2026-12-11 01:45 PT — OPEN_STATUS.md: summary table and entries now show our verified progress (from problems.yaml; 107 problems, 114 catalogue entries); literature verdicts unchanged (121 still open, 47 partially solved, 40 unclear, 48 solved). N060 thirteenth pass launched (structure of all periodic reflectionless measures).
- 2026-12-11 01:58 PT — reflectionless-products (N060): thirteenth pass VERIFIED (hostile + blind): every periodic reflectionless measure minimizes the interaction energy among its monotone rearrangements (and conversely), is a limit of finite periodic equilibria, satisfies (H1) with explicit linear growth, and has a bounded-density non-atomic part; so for periodic measures (H1) holds near accumulation points of atoms and singular parts are purely atomic.
- 2026-12-11 02:45 PT — reflectionless-products (N060): paper version 11 FINAL (121 pp.; Section 18: all periodic reflectionless measures); both paper audits PASS WITH FIXES (both removed the two former ‡ marks, verified by both thirteenth-pass checks), revision 1 confirmed by both.
- 2026-12-11 03:48 PT — reflectionless-products (N060): fourteenth pass VERIFIED (hostile + blind): for every reflectionless measure on the line, periodic or not, the non-atomic part is absolutely continuous (locally bounded density near points charged on both sides) — no reflectionless measure has a singular continuous part, answering a question of the paper; (H1) near such points is equivalent to the local finiteness of the atom–atom energy.
- 2026-12-11 04:24 PT — reflectionless-products (N060): paper version 12 FINAL (131 pp.; Section 19: no reflectionless measure has a singular continuous part); audit 2 PASS, audit 1 PASS WITH FIXES (one false clause), revision 1 confirmed by both.
- 2026-12-11 05:12 PT — reflectionless-products (N060): fifteenth pass VERIFIED (hostile + blind): every reflectionless measure satisfies the energy condition (H1) near every accumulation point of atoms strictly inside the convex hull of its support (one-sided gap law; one side suffices); in particular (H1) holds for every reflectionless measure whose support is unbounded on both sides. Open: a finite end of the support that is a limit of atoms; the full description.
- 2026-12-11 05:44 PT — reflectionless-products (N060): paper version 13 FINAL (139 pp.; Section 20: (H1) near accumulation points of atoms inside the support); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-11 05:52 PT — FINAL ASSEMBLY: REPORT.md regenerated (237 problems; 42 solved and 65 partially solved in this repository; 98 final papers), combined paper.pdf built (2140 pp.), README, OPEN_STATUS.md and CATALOG.md current; STATE.md final summary.
- 2026-12-11 06:33 PT — reflectionless-products (N060): sixteenth pass VERIFIED (hostile + blind): (H1) also at a finite end of the support that is a limit of atoms, so EVERY reflectionless measure on the line satisfies the energy condition (H1); the results of the paper assuming (H1) for reflectionless measures hold unconditionally. Open: the full description.
- 2026-12-11 07:08 PT — reflectionless-products (N060): paper version 14 FINAL (143 pp.; Section 21: every reflectionless measure satisfies (H1)); both paper audits PASS WITH FIXES, revision 1 confirmed by both.
- 2026-12-11 07:12 PT — RE-ASSEMBLY after paper v14: REPORT.md regenerated, combined paper.pdf rebuilt (98 final papers, 2144 pp.), STATE.md final summary updated.
- 2026-12-11 07:47 PT — reflectionless-products (N060): seventeenth pass VERIFIED (hostile + blind): a measure on the line is reflectionless if and only if it satisfies the window identity, equivalently minimizes the confined window energy, on every good window (one constant); a reflectionless measure that is not a single atom is determined by its restriction outside any compact set.
- 2026-12-11 08:12 PT — reflectionless-products (N060): paper version 15 FINAL (148 pp.; Section 22: variational characterization and rigidity); both paper audits PASS WITH FIXES, revision 1 confirmed by both. Re-assembly follows.
- 2026-12-11 08:15 PT — RE-ASSEMBLY after paper v15: REPORT.md regenerated, combined paper.pdf rebuilt (98 final papers, 2149 pp.), STATE.md final summary updated.
- 2026-12-11 08:46 PT — reflectionless-products (N060): eighteenth pass VERIFIED (hostile + blind): a reflectionless measure on a half-line whose mass grows regularly with index below 1+beta/2, or comparably to a power R^kappa with beta <= kappa < 1+beta/2, is a single atom; vague limits with uniformly small tails stay reflectionless. Open: irregular growth.
- 2026-12-11 09:10 PT — reflectionless-products (N060): paper version 16 FINAL (152 pp.; Section 23: half-line growth), drafted separately and copied into place after both paper audits confirmed; re-assembly follows.
- 2026-12-11 09:14 PT — RE-ASSEMBLY after paper v16: REPORT.md regenerated, combined paper.pdf rebuilt (98 final papers, 2153 pp.), STATE.md final summary updated.
- 2026-12-11 09:55 PT — reflectionless-products (N060): paper version 17 FINAL (154 pp.; the half-line growth conjecture), drafted separately and copied into place after both paper audits confirmed; re-assembly follows.
- 2026-12-11 09:58 PT — RE-ASSEMBLY after paper v17: REPORT.md regenerated, combined paper.pdf rebuilt (98 final papers, 2155 pp.), STATE.md final summary updated.
- 2026-12-11 10:24 PT — FINAL REFRESH: all 195 problem PDFs rebuilt (0 failures); README index, OPEN_STATUS.md, CATALOG.md, REPORT.md regenerated (already current); paper.pdf content unchanged (98 final papers, 2155 pp.).

## Continuation run (24 hours from Sun Dec 20, 2026 ~19:05 PT)

Owner request: continue from the current state (no restart of the catalogue); work on the problems that are still open or only
partial; search the literature for problems already resolved; check issue #1 (a manuscript on moments of nonadaptive Bernoulli
factories, proposed as relevant to N186) without commenting on or closing the issue. Rules unchanged (status disks; author line
"Curated by Paata Ivanisvili"; no constant chasing; commit author Paata Ivanishvili, no trailers; no company e-mail), plus: every
new PDF states that the proof was generated using Grok Bot using Grok Build. Work goes to the branch of
pull request #2 (https://github.com/paatai/nazarov-problems/pull/2), not merged into main.

- 2026-12-20 19:05 PT — Run started. Read STATE.md, REPORT.md, targets/ROLES.md, targets/THIRD_PASS_CANDIDATES.md. State at start:
  237 problems; 43 solved in the literature (yellow), 42 solved here (green), 65 partial here (half), 87 open (red).
- 2026-12-20 19:10 PT — Tooling on the new machine: TeX Live, latexmk, poppler, qpdf, pypdf, numpy/scipy/sympy/mpmath installed;
  commit helper recreated (author and committer Paata Ivanishvili; hooks limited to the secret scanners, so no trailer is added;
  refuses staged text containing a company e-mail). Test build of the N186 sheet OK.
- 2026-12-20 19:20 PT — Literature re-check launched for all 152 open or partial problems in 9 batches
  (`catalog/recheck/INSTRUCTIONS.md`, log `catalog/recheck/LOG.md`).
- 2026-12-20 19:25 PT — Issue #1 (N186): read the nonadaptive manuscript line by line. Verdict: it does NOT resolve N186. Its
  Theorem M is for budgets fixed in advance (nonadaptive), as the manuscript itself says; our verified item (2) gives adaptive
  factories for functions that have no nonadaptive one. Written up in `targets/factory-moments/ISSUE1_VERDICT.md`. Nothing posted
  on the issue.
- 2026-12-20 19:30 PT — N186 attack (coordinator): an elementary "tilt inequality" for Bernoulli factories (write the stopping
  probabilities in the logistic coordinate and apply Jensen): |∫ f(x_v) dμ(v) − f(x0)| ≤ P_{x0}(N > n) + (σ²/8) E_{x0}[N; N ≤ n]
  for every mean-zero μ with variance σ². Consequences claimed for 0 < α < 1: the cusp ½ + c|x−½|^{2α} fails even the pointwise
  version (P) (open item of the sheet), and the "only if" half of the sheet's local-characterization conjecture holds pointwise
  and on compact subintervals. Claims in `targets/factory-moments/constructor_B.md`; hostile audit (bc-d2dec446) and level-1 blind
  reconstruction (bc-ed386823) launched; constructor C (bc-1e268f7f) attacks sufficiency, endpoints and α ≥ 1.
- 2026-12-20 19:30 PT — N196 (FIID perfect matchings): our sheet lists "non-bipartite Cayley graphs of Z² such as the triangular
  lattice" as open, but every Cayley graph Cay(Γ,S) containing a sub-Cayley graph Cay(⟨T⟩,T), T ⊆ S, with an FIID perfect matching
  inherits one (glue over cosets); with Timár's theorem this settles all Cayley graphs of Z^d, d ≥ 2. Claim in
  `targets/fiid-matchings/constructor_A.md`; hostile audit (bc-aca1ab91), blind reconstruction (bc-04d42338) and constructor B
  (bc-f0a8bb23: kagome lattice = (3,3,3) von Dyck group, virtually-Z^d groups, two-ended groups) launched.
- 2026-12-20 19:30 PT — Planner (bc-9fb7ef42) launched to rank the next attack targets (`targets/FOURTH_PASS_CANDIDATES.md`).
- 2026-12-20 19:35 PT — Prior art found for N186: the Lean archive [TT] cited by the issue #1 manuscript (the-omega-institute/
  trureturing, committed 2026-10-12, automated, unrefereed, not compiled by us) states E_{p0} N^{β/2} = ∞ at a one-sided
  non-integer power singularity, for every non-integer β, pointwise. This anticipates our cusp results (item (3) of the sheet,
  and constructor B's Corollary 7) and, if correct, covers the open orders β ≥ 2. Constructor C asked to write a full proof;
  the hostile auditor asked to assess novelty against [TT].
- 2026-12-20 19:40 PT — Planner done: `targets/FOURTH_PASS_CANDIDATES.md` (15 ranked candidates). Coordinator decisions: N194, N084
  and N227 are not attacked (their only solution claims are AI-assisted unrefereed manuscripts; policy of 2026-12-05); N177 is not
  attacked (a human preprint claims the full answer and an earlier check of its upper bound found no gap). Constructor D for N186
  (bc-34046d64) attacks the sufficiency half of the local characterization for 0 < α < 1.
- 2026-12-20 19:41 PT — Wave 2 launched (constructors): N100 Lin's boundary uniqueness for the domains of our N099 doubling theorem
  (bc-9eb6fd29, `targets/lin-boundary-uniqueness/`); N191 packing measure for explicit (badly approximable) pairs (bc-4aa15d2b,
  `targets/packing-cantor-sums/constructor_C.md`); N213 Bernstein inequality prob:L1 at p = 4 (bc-fedb23c3,
  `targets/heat-smoothing-real/constructor_D.md`). Next batch candidates: N145/N143/N144 (Bang degree readings), N180, N069.
- 2026-12-20 19:50 PT — N196 verdict: the spanning-subgraph observation passed the blind reconstruction (bc-04d42338; one fix: the
  generating subset T must be nonempty) and the hostile audit (bc-aca1ab91: VALID WITH FIXES), but it is NOT NEW: Weilacher
  (Israel J. Math. 263 (2024), Thm 2) already gives Borel, hence FIID, perfect matchings for every Cayley graph of an abelian group of
  free rank ≥ 2, and the gluing is folklore. No status change (N196 stays red). Literature correction applied: our sheet and the
  openness catalogue wrongly listed the triangular lattice as open; now Weilacher and Bencs–Hrušková–Tóth are cited and the kagome
  lattice (a Cayley graph of the wallpaper group ⟨a,b | a³ = b³ = (ab)³ = 1⟩) is the example of an open case. Also recorded: every
  Cayley graph of Z × Δ with |Δ| odd is an exception (Weilacher Prop. 1 plus mixing). `targets/fiid-matchings/AUDIT.md`.
  Constructor B redirected to the kagome lattice.
- 2026-12-20 19:50 PT — Literature batch B reported (N037–N060 range): proposed SOLVED (preprint) for N044 (direct proof
  A₂ ⇒ Helson–Szegő, Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922); second check commissioned (bc-e02a7e3a,
  `catalog/recheck/second_check_N044.md`) before any status change. N038: a new AI-assisted claim (would move STILL OPEN → UNCLEAR).
- 2026-12-20 19:55 PT — N038 STILL OPEN → UNCLEAR applied (disk stays red): Peng–Tang–Zheng, Hexagon preprint 2612.01998v2
  (14 Dec 2026), claims Fav(K_n) ~ C log n/n; the record declares mixed human-written and AI-generated text; unrefereed. N040, N046,
  N047 sheets updated (second claim; reception; Eiderman's 7 Dec 2026 confirmation of openness). Report saved as
  `catalog/recheck/B.md`; ledger in `catalog/recheck/LOG.md`.
- 2026-12-20 19:56 PT — N186: blind reconstruction B (bc-ed386823, `targets/factory-moments/blind_reconstruction_B.md`) rates all
  six claims of constructor B (I1 tilt inequality, I2 local linear approximation, I3 dyadic sum, I4 both cusps for every
  0 < α < 1 pointwise, I5 necessity half of Conjecture D on compact subintervals, I6 C^{1,1} in the logistic variable when
  sup E_p N < ∞) VALID, with independent proofs. Waiting for the hostile audit (bc-d2dec446) before any verdict.
- 2026-12-20 19:58 PT — Bang degree (N145, with N143, N144): locked note `targets/bang-degree/NOTE.md`; constructor A launched
  (bc-560ea44f). N180 not attacked: by NZ Theorem 1.3 a bilinear nonlinearity satisfies (1.2) near 0, so bounded solutions that
  stay small are C^∞ (the planner's small-amplitude route cannot work), and for an arbitrary bilinear B the question is trivial
  (B = 0, as for 𝒢 = 0); only the specific Boltzmann B remains, which is out of reach. N069 (audit of constructor C) deferred:
  it cannot move the disk (N ≥ 4 stays open).
- 2026-12-20 20:01 PT — Literature batch C reported (random zeros, attributed problems, Nazarov's web page; `catalog/recheck/C.md`).
  N234 STILL OPEN → PARTIALLY SOLVED (disk stays half): R. Zhang, arXiv:2607.10501 (accepted at SODA 2027), Theorem 1.1, gives the
  sharp extrapolation bound e^{4k√δ} for k-term sums with real frequencies, which answers the question when E is an interval
  (B(x) = 9√x, ε_n = O(log n)); checked by the coordinator in the PDF. N079: proposed SOLVED (preprint) by Nishry–Paquette
  (arXiv:2403.19380, Theorem 1.4); second check commissioned (bc-61a27149). N230: the cited Beeson preprint [Bee3] was withdrawn
  (corrected). N063: a removed repository claim noted.
- 2026-12-20 20:07 PT — Literature batches A, D, E reported (`catalog/recheck/A.md`, `D.md`, `E.md`). Applied, after coordinator
  checks of the records: N086 STILL OPEN → UNCLEAR (AI-generated October 2026 preprints claim Yau's upper bound on surfaces and
  counterexamples in dimensions ≥ 3; missed by the Dec 6 check); N122 STILL OPEN → UNCLEAR (AI-assisted claim of Meissner's
  conjecture, n = 3; n ≥ 4 open); N032 PARTIALLY SOLVED → UNCLEAR (v2 of an AI-assisted preprint claims both versions with sharp
  dimension dependence; disk stays half; its pointwise sub-question is dropped from the attack list). Corrections: N101 (the
  "independent human proofs" also declare AI involvement), N028/N030/N031 (the matrix A_2 counterexample is now in Invent. Math.),
  N010 (quote). No new literature solutions in A, D, E.
- 2026-12-20 20:13 PT — N186 second pass: the hostile audit of constructor B (`targets/factory-moments/audit_hostile_B.md`) found no
  error (VALID WITH FIXES); with the blind reconstruction (all six statements VALID) the tilt inequality and its consequences are
  VERIFIED (`AUDIT.md`, coordinator's verdict). Novelty: the audit found C. D. Long, Hexagon 2612.01357v1 (12 Dec 2026; primarily
  AI-generated, unrefereed), written in response to our 8 Dec manuscript, which claims stronger forms of Corollaries 5–9, a
  characterization of the moment budgets and the failure of our Conjecture D. New on our side: the tilt inequality itself and the
  explicit second-difference bound. Applied: N186 literature status PARTIALLY SOLVED → UNCLEAR (disk stays half); sheet rebuilt with
  the second-pass results, credit to [L] and [TT], the issue #1 manuscript as related work, and the Grok Build sentence. Constructors
  C (bc-1e268f7f) and D (bc-34046d64) told at 20:09 to stop and write up (policy: no attacks on AI-claimed items).
- 2026-12-20 20:14 PT — Literature batch G reported (`catalog/recheck/G.md`). N169 (inviscid SQG blow-up) STILL OPEN → UNCLEAR:
  L. Silvestre's manuscript of 14 Dec 2026 (produced using AI, machine-checked formalization, not to be submitted) claims a C^∞
  zero-mean datum on 𝕋² with finite-time blow-up; PDF and Hexagon record checked by the coordinator. No other change in batch G.
- 2026-12-20 20:28 PT — Literature batches F and H1 processed (`catalog/recheck/F.md`, `H1.md`; details in `catalog/recheck/LOG.md`).
  Status changes: N189, N190 STILL OPEN → PARTIALLY SOLVED (Shmerkin, GAFA 2014, Thm 1.3: absolute continuity / positive measure
  whenever a ∉ E or b ∉ E, dim_H E = 0); N197, N200 PARTIALLY SOLVED → UNCLEAR (AI-assisted unrefereed claims). N188: Shmerkin–Usuki
  (2026) added. Credit corrections to our own verified results: N125 Theorem D is Tijdeman's (1971) Theorem 1, and Voorhoeve's 1/8
  for l = 1 (as reported by van der Poorten) is now cited (our 0.26 still improves it); N141's framework is partly in Lust-Piquard
  (JFA 1997); N131's Gan–Yang quote is v1 only. Papers `exp-sum-zeros` and `large-spaces` revised accordingly (credit only, no
  mathematical change, not re-audited; acknowledgments now carry the Grok Build sentence).
- 2026-12-20 20:28 PT — N044 UNCLEAR → SOLVED (preprint), yellow disk: the second check (`catalog/recheck/second_check_N044.md`)
  confirms Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922, a direct (not constructive) proof that A₂ implies Helson–Szegő.
- 2026-12-20 20:35 PT — N100 (Lin's boundary uniqueness): constructor A reported (`targets/lin-boundary-uniqueness/constructor_A.md`,
  unaudited); hostile audit (bc-cf89123d, `audit_hostile_A.md`) and blind reconstruction (bc-209e8916, `blind_reconstruction_A.md`)
  launched. Literature batch H2 reported (`catalog/recheck/H2.md`): N201 PARTIALLY SOLVED → UNCLEAR (a registry formalization and
  AI-assisted Zenodo preprints claim permanence of endotactic networks in every dimension; disk stays red); N213 STILL OPEN → UNCLEAR
  (an AI-produced note claims failure for 1 < p < 2, a primarily AI-generated Hexagon preprint claims an almost linear rate for
  p ≥ 2; disk stays half). The heat smoothing constructor D (bc-fedb23c3) was told to stop and write up.
- 2026-12-20 20:41 PT — N079 UNCLEAR → SOLVED (preprint), yellow disk: the second check (`catalog/recheck/second_check_N079.md`)
  confirms Nishry–Paquette, arXiv:2403.19380, Theorem 1.4 (every unbounded critical-regular Gaussian analytic function covers the
  plane a.s.), including the endpoint β = 1/2; the sheet now states the critical-regular reading of "decaying regularly". Sheet
  fixes from H2: N205 (a quote cut by a misplaced section, repaired), N215 (Shmalo's preprint labelled AI-generated), N212 (Wu's
  second claimed proof), N202 (formalization-only and special-class claims). Dates normalized to Pacific time; the 33 sheets rebuilt
  in this run were rebuilt again in Pacific time (their "Status as of" line had shown the UTC date), and the Grok Build sentence was
  added to N031, N032, N047, N230, N234.
- 2026-12-20 20:45 PT — Wave 3 launched: N177 deep proof check of the student preprint arXiv:2607.22306 (bc-0c55e125,
  `catalog/recheck/second_check_N177.md`; the policy blocks attacks only on AI-claimed items, and N177 is UNCLEAR only because the
  authors are students); N162 constructor B (bc-bdecf922, `targets/leja-complex/constructor_B.md`: the separated complex Key Lemma for
  uniformly perfect sets, else new classes); N116 constructor F (bc-ced3458f, `targets/barker-larman-planar/constructor_F.md`: an exact
  counterexample by Newton–Kantorovich in analytic norms from the certified near-solution). Not launched: N069 (needs the fold lemma
  first; cannot move the disk), N227 and N194 (AI-assisted claims: not attacked under the policy), N032 (now UNCLEAR).
- 2026-12-20 20:49 PT — Heartbeat: 8 workers running (N100 audit and blind; constructors on N191, N196, Bang degree, N162, N116;
  N177 proof check). Machine lightly loaded, so two more constructors were launched: N095 constructor B (bc-629442a9, Lemma U, the
  upper tail at speed R² for Bargmann–Fock) and N138 constructor D (bc-f47a4d02, the L¹ junction estimate at twist jump ½, or a
  numerical search for a negative answer). N186: Taylor's preprint relabelled AI-assisted (batch H1 caveat).
- 2026-12-20 21:04 PT — N100 (Lin's boundary uniqueness): **both checks passed**, so the disk goes red → half.
  - Hostile audit (bc-cf89123d): R1, R3(a), (c), (d), (e) VALID; R2 and R3(b) VALID WITH FIXES F1–F2; R5 VALID for flat
    faces (wording fix F3).
  - Blind reconstruction (bc-209e8916, level 1): S1–S4 all VALID.
  - Recorded as a modest partial result: Lin's conjecture holds whenever σ(U ∩ K_τ0) = 0 (a localization of Tolsa's local
    theorem). Classes: C¹ off a closed null set (non-convex polyhedra), quasiconvex (Cai's theorem by another route),
    DC + C¹ graphs (exteriors of convex bodies), max or min of C¹ graphs; a flat piece needs no Tolsa.
  - Credit: AEWZ 2014 and Chen–Liu–Liu 2026 for the mechanism; Ngai–Luc–Théra, Daniilidis–Georgiev and Zajíček for the
    open-set case of the flatness lemma.
  - Records: sheet, `problems.yaml` (recorded_commit ab8e599a), README, OPEN_STATUS, `targets/lin-boundary-uniqueness/AUDIT.md`.
  - Disks now 45 yellow, 42 green, 66 half, 84 red.
- 2026-12-20 21:04 PT — N196 constructor B (bc-f0a8bb23) final report.
  - Main claim: every Cayley graph of p3 has an FIID perfect matching (Theorem 6.4, Corollary 6.5).
  - Further claims:
    - Theorem 3.1: two finite subgroups with an infinite join;
    - Corollary 3.5: groups generated by two elements of order 3;
    - two-ended groups, Propositions 4.1–4.2;
    - the slab criterion, Proposition 4.3.
  - Committed as version 4 (commit 28ed27d4, md5 1b017d35).
  - Launched a hostile audit B (bc-17a415fc, `audit_hostile_B.md`, with novelty checks against BKS, Weilacher, the Borel
    asymptotic-dimension papers, etc.).
  - Launched a blind reconstruction B (bc-8dad3de0, level 1, claims M1–M5 in `blind_statements_B.md`).
- 2026-12-20 21:24 PT — N177: UNCLEAR → SOLVED (preprint), red → yellow.
  - Basis: the deep proof check (bc-0c55e125, `catalog/recheck/second_check_N177.md`) CONFIRMED Czemerinski–Mikheyenko–Tannas–Yao,
    arXiv:2607.22306. Both Theorem 1.1 (the upper bound for every admissible f) and Theorem 1.2 (the matching lower bound) were
    checked line by line; there are no gaps.
  - The authors are undergraduates. The work is a summer research project supervised by Gordon and Nazarov, two of the source's
    three authors.
  - Policy: clarified in `catalog/INSTRUCTIONS_openness.md`. A supervised, human-written, undisputed student preprint whose proofs we
    checked completely counts as SOLVED (preprint).
  - Records: sheet (reason and caveats stated), `problems.yaml`, `F_operators_pde.md`, `ATT_attributed.md`, `catalog/recheck/LOG.md`,
    README, OPEN_STATUS.
  - Disks now 46 yellow, 42 green, 66 half, 83 red.
- 2026-12-20 21:26 PT — N191 constructor C (bc-4aa15d2b) final report. No explicit pair: positivity for the golden pair
  a = 1/8, b = 8^(−φ) is still open. The missing lemma is liminf_N (1/N) Σ_{n≤N} E(8^(−n)) < ∞.
  - Claimed [proved]:
    - Theorem C1: the paper's transversality bound holds for Ahlfors-regular parameter measures of dimension > σ₊.
    - Corollaries C1' and C1'': H^{δ_K}-a.e. ratio with partial quotients ≤ K, in a range, has P^s > 0; the b with badly
      approximable ratio and P^s > 0 have Hausdorff dimension 1. These would be the first badly approximable pairs.
    - Corollary C1‴: a computable badly approximable ratio with P^s > 0.
    - Theorem C1-box.
    - The SNR analysis: SNR is equivalent to the scale-averaged target, so it is not a reduction.
  - Committed at 5aa1e80d (md5 f778a567).
  - Launched a hostile audit C (bc-0b6a4264, `audit_hostile_C.md`) and a blind reconstruction C (bc-6c499663, level 1,
    claims R1–R4 in `blind_statements_C.md`). The disk stays half either way; if both pass, the result is added to
    the sheet's partial result.
- 2026-12-20 21:48 PT — N095 constructor B continuation (bc-629442a9) report. Target (U), the speed-R² upper tail, is still open.
  - Claimed [proved, audit pending]:
    - Theorem B: the unconditional upper tail at speed R for Bargmann–Fock. With the verified lower tail, this gives
      two-sided exponential concentration at speed R (previous best: super-polynomial, McAuley 2026).
    - Theorem B′: speed R² for components of diameter ≥ δ.
    - Proposition 3.1: A's proposed lemma (LB2) is false.
    - Lemma T; Propositions E and J; Lemmas H and H′.
    - The reduction of target (U) to (MEP_joint), an exponential joint tail for extrema with tiny values.
  - Committed at d2e3d5ae (md5 2df879f5).
  - Launched a hostile audit B (bc-2e0ddd20, `audit_hostile_B.md`) and a blind reconstruction B (bc-f5a614c5, level 1,
    R1–R5 in `blind_statements_B.md`; the verified paper is allowed reading). N095 stays half; if both pass, the
    result is added to the partial result.
- 2026-12-20 21:55 PT — N162 constructor B (bc-bdecf922) report: a negative finding.
  - Claim (conditional on the paper's (H)): the separated complex Key Lemma CKL_sep, the paper's Problem prob:ckl,
    FAILS on the closed unit disc for every τ and all A, C. The construction is "concentric golden rings" with
    Δ = 3 and D/Δ = 3^L, giving log I_1 ≥ cL² − L log 3.
  - The reduction I_1 ≥ 3^(−L) ∏ g(N_i) is unconditional; exact numerics give log I_1 ≈ 0.47 L² through L = 11.
  - Consequence: the route "CKL_sep ⟹ (P)" is dead. (P) itself, Problem prob:2c (two circles) and Problem prob:curve
    (analytic curves) are untouched.
  - Committed at e0131aab (md5 0f43b510).
  - Launched a hostile audit B (bc-7c5f1124, `audit_hostile_B.md`) and a blind reconstruction B (bc-d29aa395, level 1,
    R1–R3 in `blind_statements_B.md`). N162 stays half.
- 2026-12-20 22:02 PT — Heartbeat. Disks unchanged: 46 yellow, 42 green, 66 half, 83 red.
  - Audits finished:
    - N196 hostile audit B: VALID; Theorem 6.4 / Corollary 6.5 (every Cayley graph of p3) NEW; attribution fixes F1–F6 sent
      to constructor B for version 5.
    - N191 hostile audit C: no claim invalid; the badly approximable results are NEW as far as we can tell; fixes R1–R4 for
      Corollary C1‴ sent to constructor C for version 2.
  - Running: blind reconstructions for N196 (bc-8dad3de0), N191 (bc-6c499663), N095 (bc-f5a614c5) and N162 (bc-d29aa395);
    hostile audits for N095 (bc-2e0ddd20) and N162 (bc-7c5f1124); constructors on N138 (bc-f47a4d02), N116 (bc-ced3458f) and
    Bang degree (bc-560ea44f).
  - New:
    - N196 constructor C (bc-d5e30055, `targets/fiid-matchings/constructor_C.md`): the auditor's remark that b₁(Γ) ≥ 2 gives
      FIID perfect matchings for every Cayley graph (Csóka–Lippner for non-amenable Γ; BKS for a bipartite one-ended
      subgroup plus J1 for amenable Γ); then b₁ ≤ 1 wallpaper groups.
    - Fifth-pass planner (bc-d37c7cc8, `targets/FIFTH_PASS_CANDIDATES.md`): red → half candidates among the unranked red problems.
- 2026-12-20 22:15 PT — N191 (packing measure of C_a + C_b): constructor C's badly approximable results VERIFIED (hostile audit C + blind
  reconstruction C). Half disk, stronger.
  - Verified:
    - Theorem C1: transversality for Ahlfors-regular parameter measures of dimension > σ₊.
    - C1': H^{δ_K}-a.e. ratio with partial quotients ≤ K in (0, δ_K/d_a − 1); for a = 1/8, a.e. α ∈ E₃.
    - C1'': a set of b of Hausdorff dimension 1 with badly approximable ratio and P^s > 0.
    - C1‴: a computable such ratio (version 2 algorithm).
    - C1-box.
  - These are the first pairs with badly approximable ratio known to have positive packing measure (new as far as we can tell;
    the closest result is Peres–Simon–Solomyak 2000, Prop. 1.3).
  - The blind proved δ₃ ≥ 3/5 in exact rationals for the a = 1/8 instance. My brief omitted C1‴'s nonempty-range hypothesis; the
    constructor's statement has it.
  - Records: sheet item (7), header, credit, "still open" (now: explicitly given pairs, e.g. the golden pair), Grok Build
    sentence; `problems.yaml` (recorded_commit de1c85cf); README; AUDIT.md.
  - The auditor confirmed the version 2 algorithm text (2026-12-20 22:19 PT): C1‴ VALID. No other mathematics changed.
- 2026-12-20 22:28 PT — Fifth-pass planner (`targets/FIFTH_PASS_CANDIDATES.md`): of 33 red entries, two realistic short targets.
  - Launched N052 constructor (bc-d00c9f49): reflectionless measure on a Lipschitz graph in codimension one is flat, by two-sided
    reflection + Liouville. Novelty check against Chen–Liu–Liu first. Plus radial case of (a).
  - Launched N094 constructor (bc-b203b854): Kostlan ensemble on S^m, Var N(f_n) ≤ C n^{m/2}, transplanting the verified N096 proof.
  - Deferred N225 (too long for the remaining window). Skipped N063: its only solution claim is an unrefereed manuscript of
    unknown origin, posted 15 Dec and withdrawn 18 Dec.
- 2026-12-20 22:33 PT — N162 (Leja, separated Key Lemma): blind B returned R1–R3 VALID, and found an UNCONDITIONAL proof: binary Leja
  blocks stacked on concentric circles give I_1 = (2/3)^{p−1}2^{p²} against D/Δ = 2^p3^{p−1}, so CKL_sep fails on D̄ for
  every τ, A, C without (H). Launched hostile audit C (bc-7c5f1124) and a fresh blind B2 (bc-53d8f326) on the unconditional
  claims. Constructor B v2 (golden rings, (H)) in progress.
- 2026-12-20 22:45 PT — N095 (nodal component count, Bargmann–Fock): constructor B VERIFIED (hostile audit B + blind B, both independent).
  Half disk, stronger.
  - Unconditional upper tail at speed R; hence two-sided concentration at speed R (previously only super-polynomial,
    McAuley 2026).
  - Components of diameter ≥ δ above (ν+ε)vol at speed R².
  - (LB2) refuted.
  - Conditional route (MEP_joint) ⇒ speed R².
  - Records: sheet items (5)–(7), header, credit (BDFZ, Kostlan rarefaction literature), "still open", Grok Build sentence;
    `problems.yaml` (recorded_commit e1de65d3, new short title); README; AUDIT.md.
  - Constructor B version 2 (wording and credits) in progress.
- 2026-12-20 22:55 PT — **N196 (FIID perfect matchings): red → half.** Constructor B VERIFIED (hostile audit B + blind B).
  - Every Cayley graph of the wallpaper group p3 has an FIID perfect matching. This is new and answers BKS Question 1.5
    for p3; the blind found a second, independent proof.
  - The two-finite-subgroups criterion settles the kagome lattice and the triangular lattice over the (3,3,3) triangle
    group (the sheet's two open examples), plus the Fabrykowski–Gupta and Gupta–Sidki groups. This is a short consequence
    of one-ended FIID spanning forests.
  - Two-ended dichotomy (known in substance) and a slab criterion with a new Z × A₄ example.
  - Records: sheet (header, Our progress, credit, "still open", Grok Build sentence, references checked against sources);
    `problems.yaml` (recorded_commit 6eb85a0a); README; OPEN_STATUS.
  - Disks now: half 67, red 82.
- 2026-12-20 22:57 PT — N162 (Leja, complex Key Lemma): the separated complex Key Lemma is FALSE on the disc and in ℂ, unconditionally,
  for every τ, A, C.
  - Verified by hostile audits B and C plus blind reconstructions B and B2.
  - Binary Leja blocks stacked on concentric circles: I_1 = (2/3)^{p−1}2^{p²} vs D/Δ = 2^p3^{p−1}. The proof was found by
    blind B; the golden-rings proof of constructor B is a second proof under (H).
  - Half disk, stronger.
  - Records:
    - sheet: header; disc clause clarified to Leja with an interior start; the new paragraph with scope, proof and credit;
      "still open"; Grok Build sentence;
    - `problems.yaml` (recorded_commit a3dc90b7);
    - README;
    - AUDIT.md;
    - NOTE C6 and constructor_A §6.4/§7 marked superseded.
  - Paper update (the prob:ckl paragraph and the localization remark) is still to do.
- 2026-12-20 22:59 PT — Workers:
  - Bang degree constructor A (bc-560ea44f) ended with an error before saving anything. It was relaunched as
    bc-dbc0465b, with incremental saving required.
  - N162 paper revision launched (bc-4e2592b0): a new section on the failure of the separated Key Lemma; prob:ckl, prob:disc
    and the localization remark updated. A paper audit follows.
  - PR #2 description updated.
- 2026-12-20 23:00 PT — N225 Q2 constructor A launched (bc-9f840f3a), rank 3 of the fifth-pass plan:
  - target: beat the R^{7/2} variance bound for the random plane wave;
  - route: transplant the verified N087 ε-dependence to the plane, then integrate as for N096;
  - literature first: Priya 2026 and McAuley 2026;
  - about 5 hours, incremental saving.
- 2026-12-20 23:01 PT — N138 constructor D (bc-f47a4d02) finished.
  - No sheet change; the question is not decided and no counterexample was found.
  - New numerical obstruction: the q:junction + MPS-combination route fails on the q:dyadic sets at jump ½. The missing
    lemma (non-local) is identified.
  - Coordinator's note added to `targets/mps-inequality/AUDIT.md`.
- 2026-12-20 23:04 PT — N196 constructor C (bc-d5e30055) finished.
  - Claims:
    - a (Z/2)² quotient ⇒ every Cayley graph has an FIID perfect matching;
    - the nilpotent dichotomy;
    - the odd-coset contraction theorem C4;
    - every Cayley graph of all 17 wallpaper groups;
    - 8 of the 10 flat 3-manifold groups.
  - Hostile audit C (the auditor of B) and a fresh blind reconstruction C (brief `blind_statements_C.md`) launched.
- 2026-12-20 23:06 PT — Heartbeat. Nine workers running:
  - N162 paper revision;
  - N095 auditor (v2 confirmation);
  - N196 hostile audit C and blind C;
  - constructors on N052, N094, N116, Bang degree and N225.
  - Save reminders sent to the N052, N094 and N116 constructors; the N052 and N094 reports did not exist yet, and N116 was
    last saved at 21:24.
- 2026-12-20 23:10 PT — N095: the auditor confirmed constructor B version 2 for the mathematics.
  - Two citation errors in the credit were checked against the arXiv sources.
  - The N095 sheet's credit sentence for the low-degree mechanism is now precise: Diatta–Lerario Theorem 8 and Ancona Theorem
    1.5, with Gayet–Welschinger Theorem 1 as the first rarefaction result.
  - PDF rebuilt; no change to the results.
- 2026-12-20 23:16 PT — N094 constructor A (bc-b203b854) claims Var N(f_n) ≤ C_m n^{m/2} for Kostlan on S^m, every m ≥ 2.
  - This is the volume order, red → half if verified.
  - Method: a transplant of N096 with a new jump lemma, a new time-integral lemma and Kostlan non-degeneracy.
  - Fresh hostile audit A and blind reconstruction A (brief `blind_statements_A.md`) launched.
- 2026-12-20 23:23 PT — N052 constructor A (bc-d00c9f49) claims:
  - reflectionless h·H^{d−1} on a two-sided UR domain boundary is flat (Lipschitz graphs, chord-arc and NTA domains);
  - rotation-invariant reflectionless measures vanish for 0 < s ≤ d−1.
  - Red → half if verified.
  - Fresh hostile audit A and blind A (brief `blind_statements_A.md`) launched.
- 2026-12-20 23:29 PT — N162 paper revision 2 done (bc-4e2592b0).
  - `paper/leja-complex/main.pdf` is now 20 pp., md5 c0b04691…; main.tex md5 21b81314…
  - New §8 "The separated Key Lemma fails in the plane", which opens with the attribution sentence.
  - prob:ckl is rewritten as a Key Lemma restricted to τ-Leja configurations; prob:disc and the localization remark are corrected;
    the abstract and introduction are updated.
  - STATUS: revision 2, paper audit pending. Two independent paper audits launched.
- 2026-12-20 23:36 PT — N225 Q2 constructor A done (bc-9f840f3a). It claims, for the random plane wave,
  P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R) and Var N(R) ≤ C_γ R^{10/3+γ}, improving R^{7/2} (BMM25, Cor. 2).
  - Method: a transplant of verified N087 to discs (isoperimetry on ℓ², Agmon–Hörmander, grid-zero Lemma G, boundary-layer Lemma B).
  - Committed with AUDIT.md and the blind brief (W1–W6). Hostile audit A (bc-5bbd016f) and blind A (bc-0443e231) launched.
  - No sheet change until verified.
- 2026-12-20 23:37 PT — N196 blind C done (bc-bf9dbcd7). V1–V10 are VALID, except that V8(b) (lamplighters B ≀ Z) needs B ≠ 1;
  the B = 1 case is Cay(Z,{±1}). Committed; the verdict waits for hostile audit C (bc-17a415fc).
- 2026-12-20 23:45 PT — N196 constructor C VERIFIED (hostile audit C bc-17a415fc + blind C bc-bf9dbcd7), with fixes F1–F7
  (F4: lamplighters need B ≠ 1).
  - Verified: every Cayley graph of all 17 wallpaper groups; Γ ↠ (Z/2)² ⇒ every Cayley graph; the nilpotent dichotomy;
    odd-coset contraction.
  - Sheet item (4), problems.yaml and README updated. N196 stays half (Question 1.5 open: BS(1,2), tricosm, hexacosm).
- 2026-12-20 23:58 PT — Bang degree constructor A done (bc-dbc0465b), with claims on N143–N145.
  - N145: under a real-analytic change of variables the threshold e changes to κe = e·max|φ′|, sharp in both directions.
    So the linear bound holds for analytic-type classes and fails for every admissible class when A(j)/j → ∞.
  - N143: an exact Chebyshev formula for polynomials. N144: product and derivative rules.
  - Committed with AUDIT.md and the blind brief (B1–B10). Hostile audit A (bc-c4c28f54) and blind A (bc-8140629d) launched.
- 2026-12-21 00:01 PT — Heartbeat.
  - Running: 10 checks and constructors (the Bang degree audit and blind; the N225, N094 and N052 hostile audits; the N225
    and N094 blinds; Leja paper audits 3 and 4; the N116 constructor).
  - N052 blind A: all VALID (recorded in AUDIT.md).
  - N063 ruled out under the AI-claim rule (`targets/FIFTH_PASS_CANDIDATES.md`).
  - Sixth-pass planning launched (bc-22e39506, `targets/SIXTH_PASS_CANDIDATES.md`), covering half-disk next steps and the
    remaining red problems.
  - PR #2 body updated.
- 2026-12-21 00:16 PT — **N052 red → half; N051 red → half (cross-record).**
  - Hostile audit A (bc-4e6a7583): Theorem A and the corollaries VALID; Theorem C VALID (s = d−1) and VALID WITH FIXES
    (0 < s < d−1, d = 2 step F4). No error and no gap; F1–F7 are editorial.
  - Blind A (bc-afdb36ec): R1–R3 VALID by independent proofs.
  - Records:
    - the N052 sheet: progress items (1)–(3), proofs in brief, credit (Kenig–Toro and Kenig–Preiss–Toro gluing, HMT/MMMMM22,
      the MMM22 §5.10 half-space lemma, JN19 §10), JN14 Proposition 8.5 (F6) and the L² hypothesis of PT15 (F5);
    - the N051 sheet: the case n = d−1 for supports bounding UR domains, pointing to N052;
    - problems.yaml (recorded_commit 60374fc0), README, OPEN_STATUS and AUDIT.md.
  - Also this hour:
    - Kostlan (N094) hostile audit A: VALID WITH FIXES (credit only); blind A pending.
    - Leja paper audit 3: PASS WITH MINOR REVISIONS; audit 4 pending.
  - Disks: 46 yellow, 42 green, 69 half, 80 red.
- 2026-12-21 00:19 PT — Leja paper (N162) revision 2: paper audit 4 PASS WITH MINOR REVISIONS (bc-1fd6cbe1).
  - Every §8 proof re-derives. Required: scope wording R1.1–R1.5, and R2, a proof of the (H) sentence.
  - New claim F1 (R1.6): the stacks are tails of τ-Leja sequences of finite unions of discs, so Problem 10.1 with
    K-independent constants fails for τ < 1.
  - Plan:
    - blind check T1–T3 of F1 (bc-a22b74a9, brief `paper/leja-complex/blind_T1_statements.md`);
    - revision 3 by bc-4e2592b0 applies audit 3 R1–R6 and audit 4 R1.1–R1.5 and R2, merged, without R1.6;
    - R1.6 is added if T1 is VALID; then both auditors confirm.
- 2026-12-21 00:25 PT — **N094 red → half.**
  - Blind A (bc-319b9f16) proved K1–K4 VALID independently. It found that the N096 Minkowski near-diagonal step works only
    for m = 2, and replaced it, like the constructor, with a time-integral lemma.
  - Together with hostile audit A (VALID WITH FIXES, credit only), the coordinator verdict is VERIFIED.
  - Records:
    - the N094 sheet: Var N ≤ C_m n^{m/2} for Kostlan's ensemble on S^m, all m ≥ 2, and the nodal-domain corollary;
    - credit to Beliaev–McAuley–Muirhead's route and the prior bounds derivable from Diatta–Lerario and Nazarov–Sodin (≈ n^m
      up to logarithms);
    - problems.yaml (recorded_commit 4a06fabd), README, OPEN_STATUS and AUDIT.md.
  - N225 Q2 hostile audit A (bc-5bbd016f): Theorem C′ VALID WITH FIXES (M1, measurability wording only), Corollary V VALID.
    Blind A running.
  - Disks: 46 yellow, 42 green, 70 half, 79 red.
- 2026-12-21 00:31 PT — Leja paper revision 3 committed (c787679b).
  - It applies the required fixes of paper audits 3 and 4, merged. R1.6, audit 4's new claim, waits for its blind check.
  - Both auditors were asked to confirm. STATUS.md now reads "revision 3, confirmation pending".
- 2026-12-21 00:31 PT — Sixth pass: the planner (bc-22e39506) ranked five candidates (`targets/SIXTH_PASS_CANDIDATES.md`).
  - Launched four constructors:
    - N067(b), tails of the number of basins at a typical maximum, transplanting N066 (bc-c9c35db9);
    - N095(b), the Kostlan lower tail at the optimal speed, transplanting N095 (1) (bc-a53d650e);
    - N047, the maximum principle on round spheres for 1 < s < 2, by stereographic projection and ENV14 (bc-5bbed882);
    - the N094 follow-up, the variance for the trigonometric ensemble on T^m, transplanting the verified Kostlan proof
      (bc-644584fa).
  - N196 (tricosm and hexacosm) and N180 (the C^{1,α} threshold) are grade B and held.
- 2026-12-21 00:49 PT — **N145 red → half; N143 red → green** (Bang degree, `targets/bang-degree/`).
  - Hostile audit A (bc-c4c28f54): no INVALID result. F1 is one proof step of the N144 product rule: NSV Theorem B as printed
    fails at 𝔫_f = 0. F2–F4 are wording and citation fixes.
  - Blind A (bc-8140629d): B1–B9 and B10(b) VALID, with B3 reproved by a different method. B10(a), the N144 product rule, is
    not reconstructed as stated: the blind finds NSV's proof of Theorem B covers only the ceiling degree, and proves the rule
    in the Cauchy class and for the ceiling degree.
  - Records:
    - N145: the sharp threshold e ↦ κe and the dichotomy;
    - N143: the exact Chebyshev formula and the two-sided Bernstein-degree bound (elementary; answered under both natural
      normalizations);
    - problems.yaml (recorded_commit b9032ddf), README, OPEN_STATUS and AUDIT.md.
  - N144 waits for the hostile auditor's adjudication of the product rule.
  - Leja paper: audit 4 confirmed revision 3; audit 3 confirmed with one verbatim fix, applied as revision 3.1. The R1.6 blind
    check is still running.
  - Disks: 46 yellow, 43 green, 71 half, 77 red.
- 2026-12-21 00:55 PT — **N225 Q2 red → half** (random plane wave, `targets/plane-wave-variance/`).
  - Blind A (bc-0443e231): W1–W6 all VALID, each with its own proof. Its findings:
    - Gaussian isoperimetry on the infinite product space is valid;
    - all the sets used are measurable (this covers hostile fix M1 independently);
    - without the multiplicity lemma the method gives only ε⁹, i.e. R^{34/9}.
  - Coordinator verdict VERIFIED, recorded:
    - for every γ > 0, P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R) and Var N(R) ≤ C_γ R^{10/3+γ}, improving
      ε^{16} (Priya, AIHP 62 (2026), Theorem 1.6) and R^{7/2} (BMM25, Corollary 2) at the nodal level;
    - sheet (Priya's theorem added to the literature, with bibitems Pri26 and NS09), problems.yaml (recorded_commit
      e42cac5a), README and OPEN_STATUS.
  - Disks: 46 yellow, 43 green, 72 half, 76 red.
- 2026-12-21 00:55 PT — N116 constructor F (bc-ced3458f) stopped at 00:46 PT by an automated content filter (a false positive).
  - Its partial report is committed with a coordinator note in AUDIT.md (72887334):
    - F1 [proved]: the true Newton method closes in an analytic scale despite a multiplicative loss of width. This corrects
      phase 2 §3(b) and constructor E's E7, which hold only for a fixed inverse.
    - F2 [proved]: the quadratic estimate near the M256 body.
    - F3 [conditional on (H_F), a right inverse at every body near ρ̄]: an exact counterexample to (BL).
    - F4 [proved; elementary]: ellipse rigidity.
  - No sheet change.
- 2026-12-21 00:55 PT — Launched three constructors (neutral prompts):
  - rank 4, N196 tricosm and hexacosm (bc-4d58070e);
  - rank 5, N180 C^{1,α} threshold (bc-778eef81);
  - N116 constructor G on (H_F) (bc-6be64b4e).

  Ranks 4 and 5 are told to report a precise obstruction if the new idea does not appear. Running: 9 workers.
- 2026-12-21 00:57 PT — Leja paper: the blind check of R1.6 (bc-a22b74a9, `paper/leja-complex/blind_T1.md`, committed 70d31070) is done.
  - T1 is VALID. Its threshold τ < ∏_{j≤L−2}(1 − 3^{−jN}) is exact, and sharp for the family. T2 is VALID.
  - T3: the examples bear on none of these: Question 1.1, τ = 1, or Problem 10.1 with K-dependent constants.
  - T3 also shows that the examples satisfy the inequality that the proof of Proposition 7.2 uses, with A = 1 and
    C = 1/τ. This independently confirms audit 4's optional O2.
  - The reviser (bc-4e2592b0) is making revision 3.2:
    - R1.6, with "constants depending only on N, L and τ" (the blind's proof needs τ);
    - the two deferred pieces of R1.3 and R1.5;
    - O2.
  - Then both paper auditors confirm, and the paper is marked FINAL.
- 2026-12-21 01:00 PT — Heartbeat. Nothing finished since the last entry.
  - Running (9):
    - the N144 adjudication (bc-c4c28f54);
    - Leja revision 3.2 (bc-4e2592b0);
    - the sixth-pass constructors for N067(b), N095(b), N047 and the N094 trigonometric follow-up (reports 46–436 lines, all
      still in progress);
    - the constructors for N196 tricosm and hexacosm, N180 C^{1,α}, and N116 G (just started).
  - Disks unchanged: 46 yellow, 43 green, 72 half, 76 red.
- 2026-12-21 01:05 PT — **N047 constructor A (bc-5bbed882) reports PROVED:** the maximum principle for s-Riesz transforms of surface
  measures fσ on round m-spheres in ℝ^d, for m−1 ≤ s < m with s > 1. This includes round spheres in ℝ³ for 1 < s < 2, an open
  item on the sheet.
  - With (D) and EN18, every 0 < s < 2 is covered for round spheres in ℝ³. The constant is of order (m−s)^{−1}.
  - Route: normal component −U/2, then stereographic projection, then the in-plane maximum principle without compact
    support and a growth lemma, then pull-back from two poles and (E).
  - Hostile audit A (bc-b4be13c2) and blind A (bc-fc189656, brief `blind_statements_A.md`, B1–B7) launched.
- 2026-12-21 01:10 PT — **N067(b) constructor A (bc-c9c35db9) reports PROVED:**
  exp(−CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}) for the number M of basins at a typical maximum of the GEF potential.
  - Upper bound: the area-π lemma, then N066 Lemma U2 (NSV Theorem 1.4), then the Palm conversion, with the second moment
    from Gass–Stecconi.
  - Lower bound: a deterministic robust star of radius up to √N/3, which beats the planned ½N² log N, then a small ball.
  - Hostile audit A (bc-9942a56a) and blind A (bc-1392fc9b, brief `blind_statements_A.md`, G1–G6) launched. Running: 13
    workers.
- 2026-12-21 01:27 PT — **N180 constructor B (bc-778eef81) reports PROVED, direction (ii):** for any bounded self-adjoint A and
  sup‖D𝒢‖ ≤ γ < 1:
  - 𝒢 ∈ C¹ gives x′ ∈ L^p_loc for all p < ∞;
  - 𝒢 ∈ C^{1,α} gives x ∈ C¹, hence locally Lipschitz.

  So the open item "non-Lipschitz examples with 𝒢 ∈ C^{1,α}" has a negative answer, and the verified C¹ example (v) is
  sharp. Also H¹_loc for all Lipschitz γ < 1, where NZ has γ ≤ 1/4.
  - Hostile audit B (bc-f579f63e) and blind B (bc-47166326, brief `blind_statements_B.md`, D1–D5) launched.
  - Leja revision 3.2 amended in place (a further commit): ε₂ ≪ 1 (an L = 2 gap found by the reviser), "can fail", and
    the level index renamed to ℓ. Both paper auditors were asked to confirm.

- 2026-12-21 01:35 PT — **N144 VERIFIED (partial): red → half** (disks 46/43/73/75; commit 26e6b600). The hostile auditor's
  adjudication (bc-c4c28f54) agrees with blind A: NSV's proof of Theorem B (Claim 4.10) treats log(1/‖f‖) as an integer,
  and its intermediate bound fails for f = 0.99e^{−2}(1 + x + x²/2), A ≡ 1/e. So Proposition 5.4 as stated (floor degree,
  constant depending only on γ) is open.
  - Recorded: the derivative rule; the product rule fg ∈ C_{2A} for the ceiling degree in every regular class; the linear
    floor-degree rule in the Cauchy classes (C = 13C_1).
  - Not recorded (hostile audit only): the K_A comparison, the j log(j+e) bullet, the (1 + 1/j)A variant.
  - N143's remark on Theorem B was replaced by the adjudicated wording (the Theorem A point is attributed to one check). N145
    gets a pointer to it; no N145 result uses Theorems A or B.
- 2026-12-21 01:35 PT — Leja paper: audit 4 CONFIRMED revision 3.2 as amended (`AUDIT_paper_4.md`, "Round 3.2 confirmation",
  md5 daba61ab…; commit a35f3a4a). It reproduces the L = 2 failure without ε₂ ≪ 1, and nothing else changed. Its optional O3
  is deferred unless audit 3 requires changes. Awaiting audit 3 (bc-eab44888).
- 2026-12-21 01:40 PT — **N095(b) constructor A** (bc-a53d650e) reports PROVED. Theorem A: for Kostlan's ensemble on 𝕊^m,
  every m ≥ 1, P{N(f_n) < (ν_BF − ε) vol(𝕊^m) n^{m/2}} ≤ C e^{−cn^{m/2}}. Proposition B: the speed is optimal along even n
  (association). Previous best for m ≥ 2: speed n^{m/(m+2)} (BMR20, Cor. 2.18); m = 1 is not new (Aguirre–Nguyen–Wang).
  - The new ingredient is an exact finite-range decomposition from the white-noise representation f(x) = W(φ_x) on
    L²(ℂ^{m+1}, γ) with an eigenvector cut-off. The assembly is transplanted from the verified planar proof.
  - Committed f8fd70c5, with the blind brief `blind_statements_A.md` (K0–K4).
  - Launched hostile audit A (bc-009f636f) and blind A (bc-6b665fa9).
- 2026-12-21 01:40 PT — N116 constructor G (bc-6be64b4e), interim, no exact counterexample yet:
  - (H_F) is equivalent to an analytic drift-inversion problem (P), with no end conditions.
  - Smooth annihilators are excluded: the image of the linearized map is dense in the smooth category. Hyperfunction
    annihilators are open.
  - F3's strip-norm defect was corrected with a repair: ε₀ = 1e-81 on |Im θ| ≤ 0.02.
  - It continues.
- 2026-12-21 01:42 PT — Leja paper: audit 3 (bc-eab44888) confirms revision 3.2 conditional on one verbatim scope fix, N2.
  The K-dependence of the constants after Problem 10.1 is claimed for τ < 1 only, since the configurations of Remark 8.9(4)
  are never 1-Leja.
  - Audit 3 re-derived Remark 8.9(4): the threshold is exact and sharp, and the amendments and the O2 sentences are correct.
  - N2 was applied verbatim as revision 3.3 (commit a40d4b95). main.tex md5 bfd8307b… is identical to audit 3's patched
    copy; main.pdf md5 bbb21ad8…, 20 pp. The build is clean, and the text differs only in that sentence.
  - Audit 4 was asked to check N2; then FINAL. Optional O3 (audit 4) and O5 (audit 3) are not applied.
- 2026-12-21 01:43 PT — **Leja paper FINAL (revision 3.3).** Audit 4 (bc-1fd6cbe1) CONFIRMED N2 (`AUDIT_paper_4.md`,
  "Round 3.3 check", md5 d19af67c…). The diff is the single hunk, and the sentence is correct and consistent with §10. Both
  paper audits have now confirmed revision 3.3. STATUS.md is set to FINAL.
  - N162 sheet: the τ-Leja tails of Remark 8.9(4) are recorded. For τ < 1 the stacks are tails of τ-Leja sequences of
    finite unions of discs, so a Key Lemma restricted to τ-Leja configurations fails with K-independent constants.
  - Verification: found by audit 4, blind T1 VALID, re-derived by audit 3. Coordinator verdict in
    `targets/leja-complex/AUDIT.md`.
  - The paper line is updated (20 pp., four paper audits). N162 stays half (commit 74b249f2).
- 2026-12-21 01:51 PT — **N047 blind A** (bc-fc189656): B1–B7 all VALID, by an independent inversion method (radius 2
  about a point of the sphere, transfer identities for the potential, field and tangential part). B3 holds with √2 in place
  of √3. The potential half of B3 is known (Brauchart–Dragnev–Saff 2014, Thm 5); B1 and the field half are new as far as
  it found. Recorded in `targets/riesz-sphere/AUDIT.md`. Awaiting hostile audit A (bc-b4be13c2).
- 2026-12-21 01:55 PT — **N067(b) hostile audit A** (bc-9942a56a): nothing INVALID. Upper bound (Thm 4.3) and robust star
  (Prop 5.8) are VALID WITH FIXES (editorial and 4th-decimal fixes U-a, U-b, S-1, S-2, L-1). The small-ball lemmas and the
  lower bound (Thm 6.4) are VALID. Main theorem: exp(−CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}). No prior tail bound
  for M was found. Recorded in `targets/maxima-basin-tails/AUDIT.md`; awaiting blind A (bc-1392fc9b).
- 2026-12-21 01:59 PT — **N067(b) VERIFIED** (blind A bc-1392fc9b: G1–G6 VALID, with its own proofs; hostile audit A had passed with
  fixes only). Recorded on the N067 sheet: exp(−Cm²) ≤ P⁰{M > m} ≤ C exp(−c√m (log m)^{3/2}) for m ≥ 2, and the order of
  decay is open. The N067 disk stays half (half+); disks unchanged at 46/43/73/75. Commit a863d12a. Coordinator verdict in
  `targets/maxima-basin-tails/AUDIT.md`.
- 2026-12-21 02:00 PT — All five sixth-pass candidates are launched or verified, so a **seventh-pass planner** (bc-fe9b5e00) was
  started. It writes only `targets/SEVENTH_PASS_CANDIDATES.md` (same format as the sixth pass), looking first for
  transplants of this run's verified proofs and the next steps on half sheets. Still running: checks for N047, N095(b)
  and N180, and constructors for N094 (trigonometric ensemble), N196 (tricosm and hexacosm groups) and N116 (G).
- 2026-12-21 02:01 PT — **N180 blind B** (bc-47166326): D1–D5 all VALID, each with its own proof. D4 settles the sheet's open question:
  no non-Lipschitz bounded solutions when 𝒢 ∈ C^{1,α} with sup‖D𝒢‖ < 1, for any bounded self-adjoint A. It flags a
  wording point in the paper's remark after Theorem 7. Recorded in `targets/nonsmooth-decay/AUDIT.md`; awaiting hostile
  audit B (bc-f579f63e).
- 2026-12-21 02:07 PT — **N094 trigonometric ensemble, constructor A** (bc-644584fa): PROVED claimed, for every m ≥ 2 and L ≥ 1:
  Var N(f_L) ≤ C_m L^m (1 + L^m ‖K_L‖₁) (Theorem A), hence C_m L^m (1 + log L)^m for the NS16 cube cutoff and
  C_m L^{(3m−1)/2} for the ball cutoff. It transplants the verified Kostlan proof and adds a two-point non-degeneracy bound
  that is uniform in L. Monte Carlo (m = 2) suggests the truth is of order L^m. Launched hostile audit A (bc-102882b0) and
  blind A (bc-88530cfb, brief `blind_statements_A.md`, claims T1–T5).
- 2026-12-21 02:13 PT — **N180 (vii) VERIFIED** (hostile audit B bc-f579f63e: no mathematical error, attribution fix H1; blind B
  bc-47166326: D1–D5 VALID). Recorded on the N180 sheet as item (vii): for every bounded self-adjoint A and γ < 1, C¹
  nonlinearities with sup‖D𝒢‖ ≤ γ give x′ ∈ L^p_loc for every p < ∞, and C^{1,α} ones give C¹ solutions. γ = 1 fails, and
  example (v) is sharp in the Hölder scale. N180 stays half; disks unchanged at 46/43/73/75. Commit 085695dd.
- 2026-12-21 02:14 PT — Paper revision 2 of `paper/nonsmooth-decay/` launched (bc-807e24b9): new section with N180 (vii), the
  corrected remark after Theorem 7, fix H1, the answered open problem and the disclosure sentence. Two paper audits will
  follow.
- 2026-12-21 02:20 PT — **N047 (F) VERIFIED** (hostile audit A bc-b4be13c2: Theorem 9, Corollary 10, Proposition 11, Remark 13 VALID;
  Remark 12 VALID WITH FIXES, status only; blind A bc-fc189656: B1–B7 VALID). Recorded on the N047 sheet as item (F): the
  maximum principle for fσ on round m-spheres (m−1 ≤ s < m, s > 1; constant O((m−s)^{−1})), and in ℝ³ for every
  0 < s < 2. N047 stays half; disks unchanged. Commit 7bf65e32. The sphere-class lower bound (blind B6) has been sent to
  the hostile auditor for adjudication.
- 2026-12-21 02:24 PT — N095(b) hostile audit A (bc-009f636f) done: no mathematical error; credit fix F1 (Muirhead–Wigman Prop. 3.5
  finite-range approximation), citation fix F2, numerics wording F3. Awaiting blind A (bc-6b665fa9).
- 2026-12-21 02:24 PT — N116 constructor G (bc-6be64b4e) done: PARTIAL, obstruction Lemma M (necessary and sufficient for (H_F) on the
  iterate set, given (Fin)); G0 repairs the ε₀ of the unaudited F3. No audit, no sheet change; attack paused.
- 2026-12-21 02:29 PT — N047 (F) sharpness recorded: the hostile auditor (bc-b4be13c2) adjudicated blind B6 (Theorem 7.1) as a
  correct and complete proof of the lower bound (1+ρ_m(s)²)^{1/2} in the sphere class, so it is doubly verified. The best
  constant is of exact order (m−s)^{−1}. Commit 3e1d172c.
- 2026-12-21 02:35 PT — Seventh-pass plan received (bc-fe9b5e00; `targets/SEVENTH_PASS_CANDIDATES.md`, six candidates). Launched
  rank 1, N094 Kostlan variance lower bound (bc-3bdd1a35, `targets/kostlan-variance-lower/`), and rank 4, N196
  two-ended groups with |Δ| even (bc-7815b580, `targets/fiid-matchings/constructor_E.md`). Rank 2 waits for the N095(b)
  lower-tail verdict; rank 3 for rank 1's big-bump lemma.
- 2026-12-21 02:39 PT — **N095(b) lower tail VERIFIED** (hostile audit A bc-009f636f: no mathematical error, fixes F1–F3 on credit and
  wording; blind A bc-6b665fa9: K0–K4 VALID). Recorded on the N095 sheet as item (8): Kostlan on S^m, every m ≥ 1, lower
  tail at speed n^{m/2}, optimal along even n; Muirhead–Wigman credited. N095 stays half; disks unchanged. Commit 9f14c26c.
- 2026-12-21 02:40 PT — Launched rank 2, the N095(b) upper tail for Kostlan (bc-af724f07, `targets/kostlan-upper-tail/`), and the two
  checks of the blind's odd-n Proposition 6.1: hostile audit A2 (bc-009f636f) and a fresh blind B (bc-7a5e5959, from
  `blind_statements_B.md`, claim K5).
- 2026-12-21 02:57 PT — paper/nonsmooth-decay revision 2 DONE (bc-807e24b9; 25 pp.; commit adc1efd3): new Section 12 (N180 (vii)), fix H1,
  corrected remark after Theorem 7, answered open problem; the Acknowledgments now read exactly the disclosure sentence, per
  ROLES.md lines 7–9, like exp-sum-zeros and large-spaces. Paper audits 3 (bc-fa278117) and 4 (bc-35341f02) launched.
  Leja paper: revision 3.4 requested (bc-4e2592b0), acknowledgments only, for the same rule.
- 2026-12-21 02:58 PT — Leja paper revision 3.4 committed (cad35b78; acknowledgments only). N094 trigonometric ensembles: blind A
  (bc-88530cfb) T1–T5 VALID (T3(a),(b) for L ≥ 2 as stated); awaiting hostile audit A (bc-102882b0).
- 2026-12-21 02:59 PT — N095(b) odd-n optimality (K5): hostile audit A2 (bc-009f636f) VALID WITH FIXES (cosmetic constants 0.4299,
  0.0965, a cross-reference). Credit added to the sheet's item (8): for m = 1 the even-degree optimality is Dembo–Mukherjee,
  Ann. Probab. 43 (2015), Remark 1.9 (reference checked). Awaiting blind B (bc-7a5e5959).
- 2026-12-21 03:05 PT — Heartbeat: 8 workers running (paper audits 3–4, blind K5, trig-variance audit A, constructors on Kostlan
  variance lower bound, Kostlan upper tail, two-ended FIID, tricosm/hexacosm). Launched the seventh-pass fillers:
  rank 6 (N225, random plane wave at ℓ ≠ 0; bc-38dbfcfa, `targets/plane-wave-level/`) and rank 5 (N095(a), upper tail
  for analytic q*W; bc-0b578ce3, `targets/analytic-upper-tail/`), both due 08:30 PT. Rank 6 prompt flags that the
  Faber–Krahn count survives only on the side opposite the peaks.
- 2026-12-21 03:09 PT — N095(b) K5 VERIFIED and recorded (commit f71a23a3): blind B (bc-7a5e5959) VALID by an independent route (sigmoid
  Cameron–Martin shift plus the Gaussian correlation inequality, every odd n ≥ 9). With hostile A2 (VALID WITH FIXES), item (8)
  now reads: the lower-tail speed n^{m/2} is optimal along every sequence of degrees; for odd n, Z(f_n) ≅ S^{m−1} with
  probability ≥ e^{−C′n^{m/2}}. Credit: GCI (Royen; Latała–Matlak); DPSZ02 Theorem 1.2 (Kac analogue); no novelty for m = 1.
- 2026-12-21 03:20 PT — paper/nonsmooth-decay Revision 2: paper audit 4 (bc-35341f02) PASS WITH FIXES (R1 abstract sentence, R2 [Zu] threshold
  qualifier; no mathematical error). Waiting for paper audit 3 (bc-fa278117) to apply both lists in one revision.
- 2026-12-21 03:23 PT — paper/nonsmooth-decay Revision 2: paper audit 3 (bc-fa278117) PASS WITH FIXES (Remark 12.10: > → ≥). Both audits pass
  with three required one-line fixes in total; the writer (bc-807e24b9) is making Revision 2.1, then both auditors confirm.
- 2026-12-21 03:26 PT — N094 item (3) VERIFIED and recorded (commit 8dc1c316): trigonometric ensembles on T^m, Var N ≤ C_m L^m (1+log L)^m
  (NS16 cube) and ≤ C_m L^{(3m−1)/2} (ball). Hostile audit A (bc-102882b0): no gap; sheet fixes F1–F5 applied (scope of the
  natural guess, the uniformity statement, "at most", Rozenshein's ARW d ≥ 5 consequence, bibliography). Blind A: T1–T5 VALID.
- 2026-12-21 03:34 PT — N094 lower bound (seventh pass, rank 1): constructor A done, STATUS PROVED — Var N(f_n) ≥ c_m n^{m/2} for Kostlan on
  𝕊^m, m ≥ 2 (with the verified upper bound, Var N ≍ n^{m/2}), via a Gershgorin decomposition, a Hoeffding projection and a
  big-bump lemma (deterministic accounting inequality + first-moment Kac–Rice terms). Hostile audit A (bc-bcece81a) and blind
  reconstruction A, level 1 (bc-e62fdc82), launched. Rank 3 (BMM25 Question 1, positivity of the volume-order variance for
  q*W without ∫q > 0) launched: bc-a860b72b, `targets/whitenoise-variance-lower/`, due 10:00 PT.
- 2026-12-21 03:38 PT — N196 constructor D (tricosm and hexacosm) done: Theorem A gives Borel (hence FIID) perfect matchings for
  S = {t^{±1}, e₁^{±1}} in both groups, the smallest open examples on the sheet, via the asymptotic separation index (CJMST) and
  a new column-pairing switching lemma; further families B, B″, C′, D‴ (every S ∋ t^{±2}) and F (automorphisms); the rest
  reduced to one missing lemma (O2). Hostile audit D (bc-58f728db) and blind reconstruction D, level 1 (bc-10b05b70), launched.
- 2026-12-21 03:38 PT — nonsmooth-decay paper revision 2.1 done and committed (22ebdbca; 25 pp.): the three required fixes of paper audits 3
  and 4 plus optional wording and citation items. Confirmation requested from both paper auditors.
- 2026-12-21 03:42 PT — N095(b) upper tail (seventh pass, rank 2): constructor A done, STATUS PARTIAL. Claimed: for Kostlan's
  ensemble the upper tail at speed √n on 𝕊² (Theorem A₊; with item (8), two-sided concentration at speed √n) and in every
  dimension m ≥ 2 (Theorem C); large components at full speed n on 𝕊² (Theorem B′_K) and at speed n^{m/(2(m−1))} for m ≥ 3
  (Theorem B″); full speed for m ≥ 3 reduced to a Kostlan analogue of Lemma U. Hostile audit A (bc-d9ad4f6d) and blind
  reconstruction A, level 1 (bc-7c0f4b39), launched.
- 2026-12-21 03:46 PT — `paper/nonsmooth-decay/` (N180): both paper audits confirm revision 2.1 (audit 4 at 03:41 PT, audit 3 at
  03:45 PT; no required fixes; exactly the ten agreed lines changed, and a fresh build gives identical text). The paper is FINAL
  as revision 2.1 (25 pp.), covering items (i)–(vii) of the N180 sheet; the sheet's paper line is updated and rebuilt.
- 2026-12-21 03:51 PT — N196 two-ended groups (seventh pass, rank 4): constructor E done, claims PROVED. For Γ with a finite
  normal subgroup Δ and quotient ℤ, the slabs of length ℓ have perfect matchings for all large ℓ iff |Δ| is even and some
  generator has even level (Theorem 9), which proves B's conjecture; with B's verified slab criterion and Bowen–Kun–Sabok,
  a Cayley graph of a two-ended group has an FIID perfect matching iff the group is not ℤ ⋉ Δ with |Δ| odd, for every
  generating set (Corollary 11), and Borel perfect matchings exist in the same cases (Corollary 12). Hostile audit E
  (bc-0825d6dc) and blind reconstruction E, level 1 (bc-d4712279), launched.
- 2026-12-21 03:57 PT — N095(a) upper tail beyond Bargmann–Fock (seventh pass, rank 5): constructor A done, claims proved. For
  white-noise fields q*W with q holomorphic in a tube and decaying like |x|^{−β}, β > 2 (power-law kernels included): the upper
  tail at speed R, large components at speed R², and two-sided concentration at speed R; for Gevrey kernels, including
  finite-range fields, the upper tail at speed R^{1/𝔰} and large components at speed R^{2/𝔰}. Hostile audit A (bc-f5e9a055)
  and blind reconstruction A, level 1 (bc-e35ea72a), launched.
- 2026-12-21 04:00 PT — Heartbeat: 12 workers running, none finished since the last entries. Checks (hostile audit + blind each):
  N094 variance lower bound, N196 tricosm/hexacosm (constructor D), N095(b) Kostlan upper tail, N196 two-ended groups
  (constructor E), N095(a) analytic upper tail. Constructors: N225 levels ℓ ≠ 0 (due 08:30 PT), N225 variance positivity for
  white-noise fields (due 10:00 PT). Since the 03:05 PT heartbeat: four constructors received and sent to checks, and the
  nonsmooth-decay paper (N180) became FINAL as revision 2.1.
- 2026-12-21 04:21 PT — N094 lower bound VERIFIED (`targets/kostlan-variance-lower/`, rank 1 of the seventh pass): hostile audit A
  (bc-bcece81a; Theorem 1 VALID, fixes F1–F4 on credit and notation, no mathematical gap) and blind reconstruction A, level 1
  (bc-e62fdc82; L1, L2 VALID by an independent route: conditioning on the background field, index-0 crossings that create or
  remove one oval with its antipodal copy, and a two-point bound uniform in n) both passed. For Kostlan's ensemble on S^m,
  m ≥ 2, Var N(f_n) ≥ c_m n^{m/2} for n ≥ n_0(m) (ineffective constants); with the verified upper bound, Var N ≍ n^{m/2}, and
  the same for nodal domains. Recorded on the N094 sheet as item (1)(b) and in problems.yaml (commit d6f9c15a); the sheet stays
  half (open: an asymptotic formula, a CLT, spherical harmonics, the trigonometric gaps). Credit: the mechanism of
  Beliaev–McAuley–Muirhead's positivity proof (2024, Theorem 1.3) and Nazarov–Sodin's blinking circles (2020); for m = 2 a
  bound n^σ probably adapts from Nazarov–Sodin 2020 §13 (the blind's assessment). The constructor's version 2 (fixes F1–F4)
  is pending.
- 2026-12-21 04:22 PT — N094 lower bound: the constructor's version 2 of `targets/kostlan-variance-lower/constructor_A.md` is in (md5
  e4199606…, 747 lines; fixes F1–F4 and recommendations R1–R3 of hostile audit A, nothing else). Confirmation requested from the
  hostile auditor (bc-bcece81a).
- 2026-12-21 04:26 PT — N225 Q2, positivity of the volume-order variance (seventh pass, rank 3): constructor A done, claims PROVED. For
  white-noise fields q*W on ℝ^d, d ≥ 2, with q ∈ C³, q ≢ 0 and decay |∂^α q| ≲ (1 + |x|)^{−β}, β > d, and no condition on ∫q
  (∫q = 0 allowed): Var N(R) ≥ cR^d in cubes, at every level and for level-set and excursion-set components (Theorem A); with
  [BMM25, Theorem 3], σ² > 0, a positive answer to Question 1 of Beliaev–McAuley–Muirhead for this class (Corollary B). New
  ingredients: a plane-wave bump in place of the level shift, which needs ∫q ≠ 0, and a tangency count in place of the
  critical-point count. Hostile audit A (bc-f66ed789) and blind reconstruction A, level 1 (bc-2d359117), launched.
- 2026-12-21 04:27 PT — N094 lower bound: the hostile auditor confirmed the constructor's version 2 (exactly fixes F1–F4 and R1–R3, no new
  mathematics); the verified record is unchanged and the target is closed.
- 2026-12-21 04:28 PT — N095(a) analytic upper tail: blind reconstruction A, level 1 (bc-e35ea72a), final. Y1 (upper tail at speed R), Y2
  (components of diameter ≥ δ at speed R²), Y3 (two-sided concentration at speed R) and Y4 (Gevrey kernels, including finite-range
  fields, at speeds R^{1/𝔰} and R^{2/𝔰}) all VALID; Y5 NEW AS FAR AS WE CAN TELL. Its Gevrey route at 𝔰 = 1 gives a second proof of
  Y1 and Y2 without complex analysis. Recorded in `targets/analytic-upper-tail/AUDIT.md`; the coordinator verdict waits for hostile
  audit A (bc-f5e9a055).
- 2026-12-21 04:34 PT — N196 tricosm/hexacosm (constructor D): hostile audit D (bc-58f728db) final, no item INVALID. Theorem A (Borel, hence
  FIID, perfect matchings for S = {t^{±1}, e₁^{±1}} in both groups) VALID, and so are Theorems B, B″, D, D′, D″, Lemma 6.1 and
  Corollaries D‴, F; Corollaries C, C′ (known, credited) need wording fixes. Nine minor fixes, none touching a proof: literature
  wording (Weilacher's Problem 4), the scope of Proposition 6.3, the sheet text, and two further open generating sets of size 4.
  Fixes sent to the constructor for version 2; the coordinator verdict waits for blind reconstruction D (bc-10b05b70).
- 2026-12-21 04:38 PT — N095(b) Kostlan upper tail: blind reconstruction A, level 1 (bc-7c0f4b39), final. U1 (m = 2, speed √n), U2 (m = 2, large
  components at speed n), U3 (every m ≥ 2, speed √n) and U4 (m ≥ 3, large components at speed n^{m/(2(m−1))}) all VALID; U5 NEW AS
  FAR AS WE CAN TELL. Same outline as the constructor (the Bargmann–Fock mechanism on the lower-tail cells, complexified charts,
  refined Bézout), with its own uniform estimates. Recorded in `targets/kostlan-upper-tail/AUDIT.md`; the coordinator verdict waits
  for hostile audit A (bc-d9ad4f6d).
- 2026-12-21 04:42 PT — N095(a) upper tail beyond Bargmann–Fock VERIFIED (`targets/analytic-upper-tail/`, rank 5 of the seventh pass): hostile
  audit A (bc-f5e9a055; VALID WITH FIXES, no mathematical gap; F1–F4 are a typo in an unused remark, the finite-range wording,
  literature details and one credit sentence) and blind reconstruction A, level 1 (bc-e35ea72a; Y1–Y4 VALID) both passed. For
  kernels q holomorphic in a tube with |q(x+iy)| ≤ A(1+|x|)^{−β}, β > 2 (power-law kernels such as (1+|x|²)^{−γ}, γ > 1, included):
  the upper tail at speed R, large components at speed R², and two-sided concentration at speed R; for Gevrey kernels of order 𝔰
  (including the finite-range fields with a compactly supported Gevrey kernel) the speeds R^{1/𝔰} and R^{2/𝔰}. Recorded as item (9)
  of the N095 sheet and in problems.yaml (commit 56da91c8); the disk stays half (speed R² is open). Fixes sent to the constructor
  (bc-0b578ce3) for version 2.
- 2026-12-21 04:44 PT — N095(b) Kostlan upper tail VERIFIED (`targets/kostlan-upper-tail/`, rank 2 of the seventh pass): hostile audit A
  (bc-d9ad4f6d; no gap; F1 a dependency statement, F2 a constant depending only on m, F3 citations) and blind reconstruction A,
  level 1 (bc-7c0f4b39; U1–U4 VALID) both passed. For Kostlan's ensemble on S^m, every m ≥ 2: the upper tail at speed √n, so
  with item (8) two-sided concentration at speed √n; components of diameter ≥ δ/√n at speed n for m = 2 and n^{m/(2(m−1))} for
  m ≥ 3. Recorded as item (10) of the N095 sheet and in problems.yaml (commit aacf8582); the disk stays half (the natural speed
  n^{m/2} is open). Fixes sent to the constructor (bc-af724f07) for version 2. Also: constructor D version 2 (N196) confirmed by
  hostile audit D; analytic constructor A version 2 (N095(a)) received, confirmation requested from its auditor.
- 2026-12-21 04:46 PT — N196 two-ended groups (constructor E): hostile audit E (bc-0825d6dc) FINAL, no item INVALID. Theorem 9, Corollaries 10
  and 11 VALID; Corollary 12 VALID WITH FIXES; novelty NEW AS FAR AS WE CAN TELL for non-abelian groups with non-bipartite
  generating sets (the abelian case is Weilacher's Theorem 2). Five minor fixes (wording, citations) sent to the constructor
  (bc-7815b580) for version 2. The coordinator verdict waits for blind reconstruction E (bc-d4712279).
- 2026-12-21 04:47 PT — N095(a) analytic upper tail: constructor version 2 confirmed by its hostile auditor (bc-f5e9a055; version 2 reproduced
  byte for byte from version 1 plus the audit's fixes); target closed. N095(b) Kostlan upper tail: constructor version 2 (fixes
  F1–F3) committed; confirmation requested from its hostile auditor (bc-d9ad4f6d).
- 2026-12-21 04:50 PT — N196 two-ended groups: the constructor applied the five audit fixes (`constructor_E.md` "version 4", commit d35c4274);
  confirmation requested from the hostile auditor (bc-0825d6dc). Blind reconstruction E still running.
- 2026-12-21 04:50 PT — N095(b) Kostlan upper tail: constructor version 2 confirmed by its hostile auditor (bc-d9ad4f6d); target closed.
- 2026-12-21 04:52 PT — N196 two-ended groups: constructor E version 4 confirmed by its hostile auditor (bc-0825d6dc); all four results VALID.
  Recording waits for blind reconstruction E (bc-d4712279).
- 2026-12-21 05:04 PT — Heartbeat. Running: blind D and blind E (N196), hostile audit and blind for N225 positivity, constructor for N225 at
  levels ℓ ≠ 0. The seventh-pass list is used up, so the eighth pass starts: two constructors for N095(a) in every dimension
  m ≥ 3 — the lower tail at the optimal speed R^m for q*W (bc-b8c20a3b, `targets/rm-lower-tail/`) and the upper tail at speed
  R for Bargmann–Fock and analytic kernels (bc-5f99e869, `targets/rm-upper-tail/`) — and a planner for further targets
  (bc-83e49025, `targets/EIGHTH_PASS_CANDIDATES.md`).
- 2026-12-21 05:14 PT — N225 positivity (`targets/whitenoise-variance-lower/`, rank 3): hostile audit A (bc-f66ed789) FINAL, no fatal error.
  Theorem A and Corollary B VALID WITH FIXES (F1: a citation-scope fix, BMM25 Lemma 1 is proved only for C² functions); seven
  optional precision items. Novelty: ∫q = 0 NEW AS FAR AS WE CAN TELL; ∫q ≠ 0 known for β > 9d (BMM24) and partially known in
  d = 2 (BMM22), new otherwise. Fixes sent to the constructor (bc-a860b72b) for version 2; the verdict waits for blind A
  (bc-2d359117).
- 2026-12-21 05:20 PT — N196 tricosm and hexacosm VERIFIED (`targets/fiid-matchings/`, constructor D): hostile audit D (bc-58f728db; no item
  INVALID; nine minor fixes, version 2 confirmed) and blind reconstruction D, level 1 (bc-10b05b70; W1–W7 VALID with its own
  perfect-matching version of Weilacher's gluing lemma and its own switches and gadgets) both passed. Recorded as item (5) of the
  N196 sheet and in problems.yaml (commit 90bd2933): Borel, hence FIID, perfect matchings for the tricosm and hexacosm groups with
  generators t^{±1}, e₁^{±1}, and for many other generating sets; open examples with |S| = 4 listed. The disk stays half.
- 2026-12-21 05:22 PT — N225 positivity (`targets/whitenoise-variance-lower/`): constructor A version 2 (bc-a860b72b; md5 0f985615…, 655
  lines, commit c84a4d0d) applies the required fix F1 and the optional items R1–R7 of hostile audit A. Confirmation requested
  from the auditor (bc-f66ed789). The blind reconstruction (bc-2d359117) is still running; nothing recorded yet.
- 2026-12-21 05:30 PT — N225 white-noise positivity VERIFIED (`targets/whitenoise-variance-lower/`): hostile audit A (bc-f66ed789; Theorem A and
  Corollary B valid with one citation-scope fix) and blind reconstruction A, level 1 (bc-2d359117; P1 and P2 VALID by its own
  proof, in which resampling one coefficient moves an isolated concave local maximum across the level) both passed. Recorded as
  items (3)–(4) of the N225 sheet and in problems.yaml (commit 215d5cc5): for short-range white-noise fields q*W in every
  dimension d ≥ 2 with no condition on ∫q, the number of level-set or excursion-set components in a cube has variance at least
  cR^d at every level, so σ² > 0 in Beliaev–McAuley–Muirhead's Theorem 3 (their Question 1 for this class). New for ∫q = 0 as far
  as we can tell. The disk stays half.
- 2026-12-21 05:36 PT — Eighth-pass plan received (bc-83e49025; `targets/EIGHTH_PASS_CANDIDATES.md`, five candidates, all transplants of
  results verified today). The new angle for ranks 1–3 is to use smooth spectral cutoffs instead of Dirichlet-kernel sections: their
  Gram matrix decays like a Schwartz function, and the smooth part of the trigonometric ensemble is exactly a white-noise field on a
  large flat torus. All five launched as constructors:
  - rank 1, N094 trigonometric variance lower bound L^m (bc-89a2f881, `targets/trig-variance-lower/`);
  - rank 2, N095(b) trigonometric lower tail at speed L^m (bc-b8691219, `targets/trig-lower-tail/`);
  - rank 3, N095(b) trigonometric upper tail at speed L and large components (bc-d873605b, `targets/trig-upper-tail/`);
  - rank 4, N094 Var N_d ≍ d^{m/2} for every real algebraic ensemble (bc-a30cd328, `targets/algebraic-variance/`);
  - rank 5 (grade B), N094 variance limit and CLT for Kostlan (bc-2dba8c15, `targets/kostlan-variance-limit/`).
- 2026-12-21 05:36 PT — N225 white-noise positivity: constructor version 2 (md5 0f985615…) CONFIRMED by the hostile auditor (bc-f66ed789; 05:32 PT):
  exactly F1 and R1–R7, nothing else. Target closed; the record on the sheet is unchanged.
- 2026-12-21 05:48 PT — N225 plane wave at ℓ ≠ 0 (`targets/plane-wave-level/`): constructor A (bc-38dbfcfa) DONE 05:44 PT, PARTIAL. Proved
  (audit pending): Theorem A (pits at ℓ ≥ 0, i.e. N_ES at ℓ ≤ 0: concentration ε^{3+γ} at speed R, Var ≤ R^{10/3+γ}); Theorem C
  (Var N_ℓ ≤ R^{10/3+γ} at every level, through N^> − N^< = χ(E_R) − P_R and a Kac–Rice bound Var χ_int ≤ R³); Corollaries A′, C′
  (BMM's counts on boxes and rectangles; R³ lower bounds from BMM22); Theorem D (lower tail of N_ℓ at speed R, exponent 8);
  Proposition O (obstruction). Open: (a) for N_ℓ (equivalent to concentration of χ_int). AUDIT.md started; hostile audit A
  (bc-9fd207ed) and blind A (bc-4ac6b6fb, level 1, claims L1–L6) launched.
- 2026-12-21 05:51 PT — N095(a) in ℝ^m (`targets/rm-lower-tail/`): constructor A (bc-b8c20a3b) DONE 05:43 PT, PROVED: lower tail at speed R^m for
  q*W in every m ≥ 2 and at every level (β > m, three L² derivatives), optimality for Bargmann–Fock, ν(ℓ) ∈ (0, C(q)], and
  sharpness of β > m (Proposition D). AUDIT.md started; hostile audit A (bc-5a94a7f4) and blind A (bc-2abe4b95, level 1, claims
  T1–T7) launched.
- 2026-12-21 06:00 PT — N095(a) in ℝ^m, upper tail (`targets/rm-upper-tail/`): constructor A (bc-5f99e869) DONE 05:57 PT, PROVED: Theorem U (speed R,
  Bargmann–Fock and the tube class 𝒜_m, m ≥ 3), Theorem L (diameter ≥ δ, speed R^{m/(m−1)}), Corollary 2S(a) (two-sided at speed R for
  Bargmann–Fock, with BMR20's lower tail); speed R^m conditional on joint k-face tails. AUDIT.md started; hostile audit A (bc-4a8a12b2)
  and blind A (bc-61f4e6e8, level 1, claims V1–V5) launched.
- 2026-12-21 06:02 PT — Heartbeat. Running: three audit/blind pairs (plane-wave-level, rm-lower-tail, rm-upper-tail; due 07:30–08:00 PT), the five
  eighth-pass constructors (due 09:30–11:00 PT), blind E of fiid-matchings (two-ended groups; partial verdicts so far, still
  writing). Load is low, so a ninth-pass planner was launched (bc-81fbcffc); it evaluates first the two candidates the eighth pass
  deferred (N225 long-range positivity, N196 lemma O2).
- 2026-12-21 06:08 PT — N196 two-ended groups (constructor E): blind E level 1 FINAL (bc-d4712279, md5 dc3885d4…). X1(i), X1(iii), the "only if"
  of the gcd criterion and X2 VALID; X1(ii), X3, X4 VALID except in one case, B′ (S ∩ Δ = ∅ and no even π-value coprime to an odd
  one), where the blind could not exclude one-vertex-per-level clusters; nothing INVALID. Both checks agree wherever the blind
  reconstructed. Level 2 (statements of the constructor's Lemmas 1–8 and Steps 1–4, no proofs; `blind_statements_E2.md`) sent to
  the same blind; the verdict waits for it.
- 2026-12-21 06:17 PT — rm-lower-tail (N095(a), lower tail in ℝ^m, every level): blind A FINAL (bc-2abe4b95, md5 5087fb98…). T1–T6 VALID with
  independent proofs (T4 conditional on McAuley's Theorem 2.2, as in the constructor), T7 new as far as we can tell (caveat: for
  compactly supported q a speed-R^m bound may be folklore); nothing INVALID. Verdict waits for hostile audit A.
- 2026-12-21 06:24 PT — **rm-lower-tail VERIFIED (N095(a), sheet item (11)).** Hostile audit A (bc-5a94a7f4, md5 2f1017d6…) found everything
  VALID. Its two must-fix items (novelty framing; "for R ≥ R_0" and "can fail" in the sheet text) are applied in the sheet
  wording. Blind A had already proved T1–T6 independently. Recorded: in every dimension m ≥ 2 and at every level, white-noise
  fields with three L² derivatives and decay β > m have the lower tail at speed R^m; β > m is sharp; the speed is optimal for
  Bargmann–Fock. New as far as we can tell when the covariance is not compactly supported; folklore for finite range. The planar
  item (1) credit now carries the same caveat (flagged for the paper in the final rebuild). N095 stays half.
- 2026-12-21 06:33 PT — Five workers finished at 06:19–06:24 PT, all processed.
  - Two constructors are done; each now has a hostile audit and a level-1 blind (launched 06:30 PT):
    - N095(b) trigonometric lower tail (`targets/trig-lower-tail/`), PROVED: speed L^m for every m ≥ 2, cube and ball, and
      optimality. Hostile audit bc-9817fdc6; blind bc-2a0ca797 (claims Y1–Y4).
    - N095(b) trigonometric upper tail (`targets/trig-upper-tail/`), PROVED: speed L, and speed L^{m/(m−1)} for components of
      diameter ≥ δ/L. Hostile audit bc-2aa6367e; blind bc-dbff938c (claims Z1–Z4).
  - N225 plane wave at ℓ ≠ 0: hostile audit A is final, with no item INVALID. One attribution fix (Di Bernardino–Shevchenko–Todino
    already have Lemma K's ingredient for squares) and five minor ones were sent to the constructor for version 2. The verdict
    waits for blind A.
  - Ninth-pass planner done (`targets/NINTH_PASS_CANDIDATES.md`). Four constructors launched:
    - N225 long-range white-noise positivity (`targets/whitenoise-longrange/`);
    - N196 lemma O2 (`targets/fiid-o2/`);
    - N095(b) lower tail for real algebraic ensembles (`targets/kodaira-lower-tail/`);
    - N196 flat mapping tori with det(I−ρ) odd (`targets/fiid-mapping-tori/`).
- 2026-12-21 06:32 PT — **N196 two-ended groups VERIFIED (sheet item (6)).**
  - Blind E at level 2 (from the statements of the constructor's lemmas, without proofs) proved everything, including case B′,
    which level 1 had left open. The hostile audit had passed version 4 at 04:51 PT.
  - Recorded: for Γ/Δ ≅ Z, the slabs have perfect matchings for all large lengths iff |Δ| is even and some generator has even
    level. Hence a Cayley graph of a two-ended group has an FIID perfect matching iff the group is not Z ⋉ Δ with |Δ| odd,
    whatever the generating set, and then every free Borel action has a Borel perfect matching.
  - New as far as we can tell for non-abelian groups with non-bipartite Cayley graphs (bipartite: BKS; abelian: Weilacher).
  - The "complete characterisation for two-ended groups" is removed from the open list. N196 stays half.
- 2026-12-21 06:40 PT — Three more workers reported.
  - N094 trigonometric variance lower bound (`targets/trig-variance-lower/`): the constructor finished at 06:25 PT, well before it
    was due. It claims Var N(f_L) ≥ c_mL^m for every m ≥ 2, cube and ball. With item (3) this gives two-sided bounds, up to
    (log L)^m for the cube. It also claims N ≤ V ≤ N + 1 for nodal domains, and a general one-bump theorem that needs no decay of
    correlations. Hostile audit (bc-06e3eeac) and level-1 blind (bc-a902751e) launched.
  - N225 plane wave at ℓ ≠ 0: the constructor's version 2 (audit fixes only) is done, and the auditor was asked to confirm it.
  - Blind A, level 1: Theorem A, the lower tail (Theorem D) and the obstruction (Proposition O) are VALID, and novelty is confirmed.
    The variance at every level (Theorem C) was not reconstructed: the blind's multiplicity route for islands at ℓ > 0 fails
    because of the obstruction. Level 2 was sent to the same blind; it gives the statements of the constructor's
    Euler-characteristic route (Lemmas E, MF, K, ∂).
- 2026-12-21 06:46 PT — Three more workers reported.
  - N095(a) upper tail in dimensions m ≥ 3 (`targets/rm-upper-tail/`): both checks passed.
    - The hostile audit found no fatal error. It asked for two one-sentence fixes: the outer-probability convention for large
      components, and a cross-reference.
    - The blind reconstruction proved every claim from the statements alone by its own route. It also proved that the
      large-component count is measurable.
    - Item (11), verified at 06:24 PT, gives the lower tail at speed R^m in every dimension. If its hypotheses hold for every
      kernel in the analytic class, the count concentrates at speed R in both directions for that whole class in every
      dimension. Both checkers were asked to confirm this hypothesis check before the verdict.
  - N094 real algebraic ensembles (`targets/algebraic-variance/`): the constructor finished at 06:36 PT. It claims
    Var N_d ≍ d^{m/2} on every real projective manifold with a positive line bundle, the same for nodal domains, and, for m = 2,
    Var N(𝕊²) = 4 Var N(ℝP²) for Kostlan. Hostile audit (bc-991be565) and level-1 blind (bc-6aa19ef9) launched.
- 2026-12-21 06:52 PT — **N095(a) upper tail in dimensions m ≥ 3 VERIFIED (sheet item (12)).**
  - The result: for every kernel holomorphic in a tube with power decay faster than |x|^{−m} (the Bargmann–Fock field among
    them), the count exceeds (ν + ε)vol(RS) with probability at most Ce^{−cR}. Components of diameter ≥ δ do so with
    probability at most Ce^{−cR^{m/(m−1)}}.
  - With the lower tail of item (11), the count concentrates at speed R in both directions for that whole class, in every
    dimension. Both checkers confirmed independently that item (11) applies to the class.
  - The hostile audit asked for two one-sentence fixes to the constructor's file; they went to the constructor for a version 2.
  - The plane-wave constructor's version 2 was confirmed by its auditor; that verdict waits only for blind level 2.
  - N094 Kostlan variance limit (`targets/kostlan-variance-limit/`): the constructor proved, pending checks, that
    n^{−m/2} Var N(f_n) → 2|𝕊^m|σ²_BF(m), the Bargmann–Fock constant, for every m ≥ 2. The central limit theorem was not
    proved, and the missing lemma is named. Hostile audit (bc-4e816bf1) and level-1 blind (bc-8d69c466) launched.
- 2026-12-21 07:06 PT — **Trig lower tail: the blind passed** (`targets/trig-lower-tail/`).
  - It proved Y1–Y3 from the statements alone, Y3 in a stronger form, by a route different from the constructor's: the
    lower-deviation half of Nazarov–Sodin 2009, Gaussian isoperimetry on the coefficient vector.
  - Novelty: new as far as we can tell, with credit to that mechanism.
  - The verdict waits for the hostile audit.
- 2026-12-21 07:06 PT — **Credit check launched** (`targets/ns09-lower-tail/`, bc-eef35e70).
  - The same short argument may also give the lower tails at the volume speed that we already recorded: N095 items (1), (8) and
    (11), and the main theorem of the planar paper.
  - The constructor checks this, searches the literature, and proposes credit changes. Nothing recorded changes until the
    check is verified.
- 2026-12-21 07:11 PT — **N095(b) trigonometric lower tail VERIFIED (sheet item (13)).**
  - The result: for the trigonometric ensembles on 𝕋^m, every m ≥ 2, with the cube or the ball cutoff, the count falls below
    (ν_B − ε)(2πL)^m with probability at most Ce^{−cL^m}, and this speed is optimal.
  - Nazarov–Sodin wrote that they could not prove concentration for these ensembles.
  - The hostile audit found no mathematical error; its fixes narrow the credit (MW26 §3.3) and complete the sheet text. The
    blind passed by the shorter route, the lower-deviation step of NS09. The credit line names that route and claims no new
    method.
  - The trigonometric upper tail: its hostile audit passed with minor fixes, sent to the constructor; the blind is still running.
- 2026-12-21 07:14 PT — **N095(b) trigonometric upper tail VERIFIED (sheet item (14)).**
  - The result: for the trigonometric ensembles on 𝕋^m, every m ≥ 2, cube and ball cutoffs, the count exceeds (ν_B + ε)(2πL)^m
    with probability at most Ce^{−cL}. Components of diameter at least δ/L do so with probability at most Ce^{−cL^{m/(m−1)}},
    which is the natural speed L² when m = 2.
  - With item (13), the count concentrates at speed L in both directions. Only the upper tail at the natural speed L^m stays open.
  - The hostile audit asked for one measurability step, now in the proof in brief, and wording fixes, sent to the constructor
    for a version 2. The blind proved everything by its own route, with no covariance sums at all.
- 2026-12-21 07:16 PT — **N094 trigonometric variance lower bound VERIFIED (sheet item (4)).**
  - The result: Var N(f_L) ≥ c_mL^m for the trigonometric ensembles on 𝕋^m, every m ≥ 2, cube and ball. With item (3), the order
    of the variance for the cube is pinned down up to (log L)^m. The same lower bound holds for nodal domains, because almost
    surely N ≤ V ≤ N + 1 on the torus.
  - No lower bound of any power of L was known on the torus.
  - There are two independent proofs. The constructor used ovals that blink at near-zero local minima, with a one-bump theorem
    that needs no decay of correlations. The blind used large band-limited bumps, with no estimate at two distant points.
  - The audit's credit fixes are on the sheet: the Nazarov–Sodin section is §14, not §13 (an older slip on the sheet, also
    fixed), and the random plane wave bounds exclude the nodal level. Its two fixes to the constructor's file went to the
    constructor for a version 2.
- 2026-12-21 07:22 PT — **N225 random plane wave at every level VERIFIED (sheet items (5)–(7)).**
  - The results, for the random plane wave at any level ℓ:
    - the pits (bounded components below ℓ ≥ 0, equivalently the excursion components at ℓ ≤ 0) concentrate at speed R;
    - every component count, including the level-set count, has variance at most R^{10/3+γ}, improving R^{7/2};
    - with the R³ lower bound of Beliaev–McAuley–Muirhead, the variance exponent lies between 3 and 10/3 at most levels;
    - the level-set count has a lower tail at speed R.
  - The key step is an exact identity: islands minus pits equals the Euler characteristic of the excursion set minus a boundary
    count. The Euler characteristic is a signed count of critical points, whose variance is R³, because the spectral measure lives
    on a circle. So the variance passes from the pits to every level curve.
  - The blind's second round, given only the four lemma statements, proved each by its own argument. The variance of the signed
    count is credited to Di Bernardino–Shevchenko–Todino for squares.
  - The upper tail of the level-set count at speed R stays open. A recorded example shows why the cell-by-cell method cannot
    reach it.
- 2026-12-21 07:27 PT — **N196 flat mapping tori: constructor finished** (`targets/fiid-mapping-tori/`).
  - The claim covers every group Zⁿ ⋊_ρ Z with ρ of finite order, no eigenvalue 1 and det(I − ρ) odd. These are exactly the
    cases left open by the sheet's mod-2 homology criterion; examples include n = 4 and n = 6.
  - The claim: a generating set with an element of t-exponent ±1 and an even element outside its cyclic group is
    Borel-matchable, hence has a factor-of-iid perfect matching; so is a set with an odd element and a translation.
  - The new idea: switch the matching on groups of four columns at once. Pairs of columns, which worked for the two
    3-dimensional groups, provably fail for some of these groups.
  - Hostile audit and level-1 blind launched.
- 2026-12-21 07:29 PT — **N094, real algebraic ensembles: the blind reconstruction passed.** It proved all four mathematical claims
  (Var N_d ≍ d^{m/2} on every real projective manifold, nodal domains, and the Kostlan comparison) by its own proofs, and found the
  result new as far as it could tell. The verdict waits for the hostile audit. The trigonometric lower bound (N094 item (4)) has its
  version 2 with the audit's fixes; the auditor is checking it.
- 2026-12-21 07:34 PT — **N094 item (5) verified: the variance on every real projective manifold.** For random real algebraic
  hypersurfaces of a real projective manifold of dimension m ≥ 2, the number of components has variance of order d^{m/2}, the
  order of its mean, and so does the number of nodal domains. Both Kostlan proofs carry over with Bergman-kernel asymptotics.
  - Hostile audit: no gap; five fixes, three changing constants only (one corrects the distance used for the kernel decay when
    the real locus is disconnected) and two to the sheet text.
  - Blind reconstruction: all claims proved independently, including the two-point non-degeneracy and the nodal-domain bound.
  - New as far as we can tell; only the expectation (Gayet–Welschinger) and the variance of the volume (Letendre) were known.
- 2026-12-21 07:37 PT — **N095(b), real algebraic ensembles: constructor finished** (`targets/kodaira-lower-tail/`).
  - The claim: on every real projective manifold, the number of components of a random real algebraic hypersurface of degree d
    falls below (1 − ε) times its mean with probability at most e^{−c d^{m/2}}, and this speed is optimal along every sequence of
    degrees. Kostlan's ensemble (item (8)) is the special case of projective space.
  - The proof of item (8) carries over with Bergman-kernel asymptotics. The optimality argument needs no sign condition, which matters
    because the covariance can be negative for metrics close to Fubini–Study.
  - Hostile audit and level-1 blind launched.
- 2026-12-21 07:40 PT — **N225, long-range white-noise fields: constructor finished** (`targets/whitenoise-longrange/`).
  - The claim: for q*W in every dimension d ≥ 2 with q decaying only like |x|^{−β}, β > d/2 (so the covariance need not be integrable),
    the number of level-set or excursion-set components in a cube or a ball has variance at least cR^d at every level, under a condition
    on one derivative of q. Examples include q = (1 + |x|²)^{−β/2} and the Cauchy covariances.
  - The new idea is a derivative bump, whose effect on the field decays like the derivative of q, which is integrable although q is not.
  - New as far as the constructor can tell for d ≥ 3; in the plane a stronger published bound applies at levels where its conditions
    are verified, which the constructor did not find for any field of this class.
  - Hostile audit and level-1 blind launched.
- 2026-12-21 07:50 PT — **N094 item (6) verified: the variance limit for Kostlan's ensemble.** For every m ≥ 2,
  n^{−m/2} Var N(f_n) → 2|𝕊^m| σ²_BF(m), where σ²_BF(m) > 0 is the Beliaev–McAuley–Muirhead constant of the Bargmann–Fock field. The
  same limit holds for nodal domains. For Kostlan's hypersurfaces of ℝP^m the limit is vol(ℝP^m) σ²_BF(m), for m = 2 along all degrees
  and for m ≥ 3 along odd degrees.
  - The proof localizes the jumps of N at the two singular points, with an antipodal factor 2, and passes to Bargmann–Fock fields
    conditioned to be singular at two points. The good event has probability close to 1 because such a field has at most one unbounded
    nodal component, which is Severo's uniqueness theorem carried over by Cameron–Martin.
  - Hostile audit: no gap; three local repairs (a quantifier and two measurability statements), §11 wording on the CLT (not claimed),
    and the sheet text. It also found that the remark after item (5) was too broad: for odd degree, N(𝕊^m) = 2N(ℝP^m) − 1 holds in every
    dimension. The remark is corrected.
  - Blind reconstruction: all claims proved by its own arguments, including the transfer of uniqueness and a tree argument for odd
    degree.
  - Two independent Monte Carlo runs of the planar Bargmann–Fock field match the sphere data through the factor 8π.
  - New as far as we can tell; McAuley anticipated limit theorems on manifolds. The CLT remains open.
- 2026-12-21 07:59 PT — **Tenth pass launched.** The planner found three candidates, all transplanting verified proofs to ensembles
  on compact manifolds with no exact symmetry:
  - N092 (red), the clusters of −Δ+V on the round sphere: the law of large numbers and an exponential lower tail for random
    combinations in one eigenvalue cluster, for every smooth potential V (this is reading (i) of N092 for a potential);
  - N094, band-limited ensembles of −Δ_g+V on every closed manifold: a variance lower bound of volume order, through the one-bump
    theorem of the trigonometric lower bound (item (4));
  - N095(b), the same ensembles: a lower tail at the optimal speed, the Beliaev–Muirhead–Wigman conjecture in exponential form.
  - A literature second check of the planner's note on Sarnak–Wigman (1.4) for N092 runs in parallel; the N092 sheet changes only
    after it.
- 2026-12-21 08:01 PT — Heartbeat. 14 workers running, none overdue:
  - checks (hostile audit + blind each) for N196 flat mapping tori, N095(b) real algebraic lower tail and N225 long-range white noise;
  - the Euclidean credit check (`ns09-lower-tail`, due 09:45 PT) and the N092 literature second check (due 09:45 PT);
  - constructors: N196 tricosm/hexacosm (due 10:30 PT), Kostlan variance limit version 2 (N094 item (6)), the three tenth-pass
    constructors (due 11:15 PT), and a bookkeeping note for the real algebraic variance (N094 item (5)), whose version 2 the auditor
    confirmed at 07:57 PT.
- 2026-12-21 08:15 PT — **Credit check delivered (N095), sent to checks.** The lower-deviation half of Nazarov–Sodin's 2009
  argument works for general stationary fields without its exceptional set. One counts only components "witnessed" by a set on whose
  boundary |F| > μ and inside which F changes sign; such components survive every perturbation of sup norm at most μ. Then one
  condition on the Cameron–Martin space (Σ over unit cubes of sup|h|² ≤ C‖h‖²) gives the lower tail at the volume speed, at every level,
  with no decay of correlations.
  - It reproves the lower tails of items (1), (8) and (11) under weaker hypotheses. None of them turns out to be known, and none of
    their proofs is wrong; their credit lines would name this route.
  - New claims: the criterion; Kostlan's ensemble at every level and on every open set; the band-limited limit fields of
    Beliaev–Muirhead–Wigman; and a converse (no bounded spectral density ⇒ no volume speed, conditional on a Kac–Rice bound).
  - Hostile audit and blind reconstruction launched. The deferred tenth-pass candidate (the lower-tail speed R^{2β−m} for
    long-range fields) was launched at the same time, by the scale-dependent form of the criterion.
- 2026-12-21 08:26 PT — **N196: a claim that settles the tricosm and hexacosm groups, sent to checks.** The constructor for lemma
  O2 claims that in both groups every finite symmetric generating set is Borel-matchable, so no generating set is left in (5)(d).
  With item (4)(a), every Cayley graph of each of the ten closed flat 3-manifold groups would then have an FIID perfect matching.
  - Part (a): for c = (w,2), c³ = t⁶ is central, so the cosets of ⟨c⟩ are helices, and the verified four-phase argument for t²
    goes through when an odd element does not commute with c. This settles the hexacosm example of (5)(d).
  - Part (b): switches between adjacent phases, glued along a Borel family of finite regions; routes through the passive columns
    for elements of t-exponent ±2m with 3 ∤ m (this settles the tricosm example); for the tricosm, a pairing of columns that uses
    Gallai's lemma on a finite Cayley graph; for the hexacosm, conjugating an odd element to a power of t by a translation.
  - Hostile audit A and blind reconstruction A (level 1, claims Q0–Q8) launched. Also: the Kostlan variance limit version 2 was
    confirmed by its auditor (two editorial remarks; version 2.1 requested), the N196 mapping-tori blind passed, and the real
    algebraic variance file was closed.
- 2026-12-21 08:31 PT — **N095(b): the lower tail for every real algebraic ensemble, verified (sheet item (15)).** Random real sections
  of L^d over a real projective manifold of dimension m have fewer than (ν_BF − ε) vol(ℝX) d^{m/2} real nodal components with probability
  at most Ce^{−cd^{m/2}}; the speed is optimal along every sequence of degrees. Kostlan's ensemble, item (8), is the case of projective
  space.
  - Hostile audit: no gap; VALID WITH FIXES. One stated variance constant was false (only a uniform bound is used) and one cited
    hypothesis is a strict inequality. The proposed sheet text had dropped the double-cover form, which the equivalence with (8) needs.
  - Credit corrected by the audit: the mean is Nazarov–Sodin's (NS16 Theorem 3; for curves, Gayet–Welschinger), and the shortest proof
    is the lower-deviation step of Nazarov–Sodin 2009 with a sub-mean-value inequality for holomorphic sections. No new probabilistic
    method is claimed; the statement is new as far as we can tell outside Kostlan's ensemble.
  - Blind reconstruction: all claims proved by its own arguments, the lower tail by the same 2009 route.
  - Also: the N196 mapping-tori blind passed, the Kostlan variance limit (N094 item (6)) and the real algebraic variance (item (5))
    files were closed, and the tricosm/hexacosm claim went to checks.
- 2026-12-21 08:47 PT — **N196: finite-order mapping tori with det(I − ρ) odd, verified (sheet item (7)).** These groups ℤⁿ ⋊_ρ ℤ are
  exactly the mapping tori of finite order that the (ℤ/2)² criterion leaves open; the tricosm and hexacosm groups are the case n = 2.
  - Result: a generating set with an element of t-exponent ±1 and an even element outside its cyclic group, or with an odd element
    and a translation, has a Borel perfect matching for every free Borel action, hence an FIID perfect matching. Example:
    {t^±1, e^±1} for a cyclic vector e, as for the companion matrices of Φ₅ and Φ₁₂.
  - Method: cosets are switched in groups of four, because pairs provably do not suffice for Φ₁₂.
  - Hostile audit: all mathematics valid, with fixes in placement. One corollary is the existing item (4)(b), and the proposed
    "uncovered" example is covered through a subset. The audit supplied an uncovered replacement for Φ₃ ⊕ Φ₆, which the
    coordinator re-checked by hand, and the exact "still open" criterion.
  - Blind reconstruction: all claims proved by its own route.
  - Also: N225 long-range hostile audit done (valid; the planar novelty is partly known at high levels), blind running.
- 2026-12-21 08:54 PT — **N092: literature second check applied (status stays UNCLEAR).** Reading (i) for long spectral windows
  (width → ∞, o(T)) on every smooth metric of the sphere is in print: Sarnak–Wigman (2019), (1.4), from Nazarov–Sodin's 2016
  theorem, in probability and in mean. Unit windows for generic metrics are said in words only (Canzani–Hanin). Single clusters,
  potentials and any exponential lower tail were not found. The sheet now says so in two separate items.
  - Also: two tenth-pass constructors finished (both claim complete proofs) and went to checks at 08:53 PT. N094: Var N ≥ cT^m for
    the band-limited ensembles of −Δ+V on every closed manifold, also for nodal domains. N095(b): the lower tail at speed
    #(band) for bands and long windows on every closed manifold, optimal at α = 0. With the mean, this gives the lower
    concentration property that Beliaev–Muirhead–Wigman left open, and the window reading of N092(i) with an exponential lower tail.
- 2026-12-21 09:04 PT — **N225: long-range white-noise fields, verified (sheet item (8)).** For F = q∗W in every dimension
  d ≥ 2, the kernel and three derivatives need only decay like |x|^(−β) with β > d/2, together with integrable decay of one
  even-order directional derivative of q. Then the number of level-set or excursion-set components in a cube or a ball has
  variance at least cR^d at every level, although the covariance need not be integrable. Examples: q = (1+|x|²)^(−β/2), and the
  Cauchy fields, where cR^d ≤ Var ≤ CR^{2d−a}.
  - Method: the short-range proof of item (3), with derivatives moved from the resampled bump onto q, so that each bump's
    influence decays integrably although q does not.
  - Novelty: new for d ≥ 3 as far as we can tell. In the plane, the hostile audit found an earlier bound of larger order at high
    levels for isotropic kernels with a spectral singularity (Beliaev–McAuley–Muirhead); the blind found that the Bargmann–Fock
    field lies in the class. The sheet claims planar novelty only for non-integrable covariance at the other levels or kernels.
  - Blind reconstruction: all claims proved by its own route (a small differentiated bump and its own topological lemmas).
  - Also: checks launched for two more tenth-pass constructors (the lower-tail speed R^{2β−m} for long-range fields, N095; random
    combinations in the clusters of −Δ+V on the sphere, N092); the NS09 lower-tail credit audit asked for a version 2.
- 2026-12-21 09:41 PT — **N095: lower tails by Nazarov–Sodin's 2009 route, verified (sheet items (16)–(18)); credit of (1), (8),
  (11) updated.** The check asked whether the recorded lower tails at the volume speed follow from the lower-deviation half of
  Nazarov–Sodin's 2009 argument. They do, and the route gives more.
  - (16): every stationary field whose Cameron–Martin space satisfies a restriction estimate (sup of |h|² summed over unit cubes
    bounded by the squared norm), with a mild moment condition, has the lower tail at the volume speed at every level. Examples:
    q∗W with q continuous and sup-integrable, and spectral densities with summable local suprema. For the band-limited limit
    fields this gives the nodal lower concentration property of Beliaev–Muirhead–Wigman with an exponentially small bound.
  - (17): Kostlan's ensemble at every level and on every open subset of the sphere, at speed n^(m/2).
  - (18): a converse. Spectral mass concentrated at the origin gives e^{−o(R^m)} for having no component; for m ≥ 2 and C² paths,
    a lower tail at the volume speed forces a locally bounded spectral density (new in this generality as far as we can tell).
  - Credit: no new method. Nazarov–Sodin's step is run without its exceptional set, as in the shorter proofs of (13) and (15).
    Hegde (arXiv:2612.12353, Dec 2026) uses the same architecture for critical-point holes, and his Theorem 1.3 gives special cases
    of (18)(b); Lakshmi Priya's Lemma 5.1 is a restriction estimate of the same kind. The credits of (1), (8) and (11) now name
    the route; their novelty statements stand. Item (15) is unchanged.
  - Hostile audit: valid with fixes (nine), including a converse step made unconditional. The revised version was confirmed with
    four corrections to the sheet text. Blind reconstruction: all claims proved by its own routes.
  - Also: the tricosm/hexacosm audit is valid but restricts the Borel claim (a level-2 blind now checks it); two more blinds
    passed (band-limited lower tail; clusters of −Δ+V on the sphere, with a Zoll-metric caveat on novelty); three eleventh-pass
    constructors launched (real algebraic upper tail and variance limit; long-range variance order in d ≥ 3).
- 2026-12-21 09:45 PT — **N094: volume-order variance for band-limited ensembles on every closed manifold, verified (sheet item (7)).**
  - Result: for the band-limited ensembles of −Δ_g + V on a closed Riemannian manifold of dimension m ≥ 2 (eigenvalues μ_j in
    [α²T², T²], 0 ≤ α < 1; Sarnak–Wigman's ensembles when V = 0), Var N(f_T) ≥ cT^m for large T, with ineffective constants; the
    same for nodal domains, since Ω − 1 ≤ N ≤ Ω − 1 + b_1(M; ℚ).
  - Method: the one-bump theorem behind the trigonometric lower bound (item (4)), applied on (M, (4T)²g). Its hypotheses come from the
    small-time heat kernel expansion and finite propagation speed; far two-point non-degeneracy, including antipodal-type points,
    from splitting the band into a smooth multiplier and two thin edge windows.
  - Credit: for V = 0 the kernel inputs are of local Weyl law type (Sarnak–Wigman §2.1), so only the volume order on general
    manifolds, the potential, all m ≥ 2, and the verification of the one-bump hypotheses are new. On the round S² a bound T^σ of
    Nazarov–Sodin 2020 appears to apply but is not stated there.
  - Hostile audit: valid with four fixes to the sheet text; at our request it also re-checked the proof of the one-bump theorem line
    by line on manifolds and found it holds. Blind reconstruction: all five claims proved, the hypotheses by its own route.
- 2026-12-21 09:50 PT — **N095(b) and N092: exponential lower tail for band-limited ensembles on every closed manifold, verified
  (N095 item (19)); N092 red → half.**
  - Result: for the band-limited ensembles of −Δ_g + V on a closed Riemannian manifold of dimension m ≥ 2 (eigenvalues in
    [α²T², T²], 0 ≤ α < 1), and for spectral windows of width η → ∞, η = o(T), the number of nodal components falls below
    (ν_α vol − ε)T^m with probability at most e^{−cD_T}, D_T the number of terms, at every level; optimal for α = 0. For V = 0 this is
    Beliaev–Muirhead–Wigman's nodal lower concentration property for the ensembles; item (16) already gave it for their limit
    fields, so both halves of their belief now hold for α < 1.
  - N092: on the sphere with any metric and any potential, windows of growing width have an exponential lower tail (the law of
    large numbers was known for V = 0). Single clusters, the reading of the question, stay open.
  - Method: Nazarov–Sodin's 2009 lower-deviation step; the only kernel input is Hörmander's pointwise Weyl law at order zero, so
    every potential and window width are allowed. No new method is claimed.
  - Hostile audit: valid with four scope and credit fixes (Beliaev–Muirhead–Wigman's open question is about the limit field; the law
    of large numbers for V = 0 is in print; cite Muirhead–Wigman's sign-balance paper, which uses Gaussian isoperimetry for a
    different functional). Blind reconstruction: all claims proved on its own.
  - Also: N094 item (7) recorded (the variance companion, 09:45 PT, entry above).
- 2026-12-21 09:57 PT — **N095: the lower-tail speed for long-range fields, verified (sheet item (20)).**
  - Result: for F = q*W with the derivatives of q up to order 3 at most A(1+|x|)^{−β}, m/2 < β ≤ m (so neither q nor the covariance need
    be integrable), the number of nodal components (and of excursion components) in RS falls below κ·vol(RS), κ < ν, with
    probability at most e^{−cR^{2β−m}} (e^{−cR^m/log²R} for β = m), in every dimension m ≥ 1 and at every level. When moreover
    q ≥ a(1+|x|)^{−β}, e.g. q = (1+|x|²)^{−β/2}, this speed is exact; the same two-sided statement holds for spectral densities
    comparable to |λ|^{2β−2m} near 0. The event {N = 0} is pinned down within a factor log R.
  - Credit: new as far as we can tell for fields with a spectral singularity at the origin, where only polynomial bounds were
    available (Beliaev–McAuley–Muirhead's variance bound plus Chebyshev, an observation of the blind reconstruction). The exponential
    lower tails known for non-integrable covariances (random plane wave; m = 1 with bounded spectral density) concern oscillating
    covariances. No new method: the Nazarov–Sodin 2009 lower-deviation step on the white-noise coordinates, and a Cameron–Martin shift.
  - Hostile audit: valid with five credit and wording fixes. Blind reconstruction: all seven mathematical claims proved on its own,
    the upper bound by a different route (the block scheme of item (11)); the novelty claim restricted as above.
  - Sheet: N095 item (20), Answer box clause, Still-open clause replaced (commit 2bfe4313).
- 2026-12-21 10:01 PT — **N092 and N095(b): single eigenvalue clusters of −Δ+V on the round sphere, verified (N092 items (1)–(4),
  N095 item (21)).**
  - Result: for every smooth real potential V on the round sphere (not necessarily small) and n > ‖V‖_∞, the n-th cluster of −Δ+V has
    exactly 2n + 1 eigenvalues. The number N of nodal components of its Gaussian combination satisfies E|N/n² − a| → 0, where a is the
    constant of random spherical harmonics, and P{N < (a − ε)n²} ≤ e^{−cn}; the same holds for nodal domains. The key step is a C^r
    comparison of the cluster kernel with the spherical-harmonic kernel, uniform on the sphere, with relative error O(1/n).
  - Credit: the law of large numbers is new as a written statement for non-constant V but known in substance (Nazarov–Sodin's
    theorem for tame ensembles plus the Weinstein–Guillemin averaging; for Zoll metrics, Canzani–Galkowski–Keeler). The lower tail
    is new as far as we can tell; no new method (the lower half of Nazarov–Sodin 2009 via a coupling to spherical harmonics, or
    stable counts and Gaussian isoperimetry). It complements item (19) (windows of growing width), which does not reach single
    clusters. The upper tail stays open: the nodal-length and Faber–Krahn bounds of Nazarov–Sodin fail on the cluster spaces.
  - Hostile audit: valid with nine textual fixes, with sheet text rebased on items (19) and (20). Blind reconstruction: every claim
    proved on its own; it found the Zoll law of large numbers in Canzani–Galkowski–Keeler, which the audit confirmed.
  - Sheets: N095 item (21) and Answer sentence; N092 header, merged quote, items (1)–(4), credit, and three Previous-results
    sentences (commit 8133dd70). N092 and N095 stay half.
- 2026-12-21 10:27 PT — **N196: every Cayley graph of the tricosm and hexacosm groups, verified (N196 item (8)).**
  - Result: in both groups every Cayley graph has an FIID perfect matching, and the Schreier graphs of free Borel actions have
    Borel perfect matchings whenever the odd elements of the generating set generate a subgroup of infinite index. This covers the
    whole class left open in item (5)(d), including {(e₁t³)^{±1}, (t⁴)^{±1}} (tricosm) and {(e₁t³)^{±1}, (e₁t²)^{±1}} (hexacosm).
    With item (4)(a), every Cayley graph of each of the 10 closed flat 3-manifold groups has an FIID perfect matching, which answers
    Bowen–Kun–Sabok's Question 1.5 for these one-ended groups.
  - Method: rung matchings in several phases, switched one step at a time and spliced; helical columns (c³ is central); odd column
    generators (in the tricosm group a pairing from Gallai's lemma, in the hexacosm group the 2q phases of t^q-rungs switched along
    b^{±L}); gluing along the Borel partitions of Conley–Jackson–Marks–Seward–Tucker-Drob, as in item (5).
  - Credit: new as far as we can tell, except the FIID statement for generating sets whose odd elements generate a subgroup of
    finite index, which is item (5)(c), a consequence of Bowen–Kun–Sabok Theorem 1.4. Open: Borel matchings for such sets when no
    Borel statement applies, for example {t^{±1}, (e₁t)^{±1}}.
  - Hostile audit: valid with four fixes (the Borel claim restricted to infinite index, a credit, a citation, the sheet text),
    confirmed on version 2. Blind reconstruction A (statements only) proved (a) and the first sentence of (b); blind reconstruction
    B (level 2, given the intermediate statements) proved the rest of (b) and (c). Blind B also refuted an over-broad scope sentence
    in its brief (some sets whose odd elements generate a subgroup of finite index are Borel through the new theorems); the sheet
    never claimed it.
  - Sheet: N196 item (8); header, Answer box, (4)(a), (5)(d), (7)(c) and its proof, credit and Still open updated (commit
    90897b68). N196 stays half.
- 2026-12-21 10:43 PT — **N225: variance of order R^(2d−α) for long-range white-noise fields in every dimension, verified (N225 item (9)).**
  - Result: for F = q∗W on ℝ^d, d ≥ 2, with q and three derivatives decaying like |x|^(−β), β > d/2, and covariance regularly varying
    with index α ∈ (0, 2), the number of level-set or excursion-set components in a cube of side 2R has variance at least
    cR^(2d−α)L(R) at every level where the mean component density has a non-zero one-sided Dini derivative; such levels form sets of
    positive measure in every half-line. With the upper bound of Beliaev–McAuley–Muirhead this is the exact order; for
    q = (1+|x|²)^(−β/2), d/2 < β < d/2 + 1, the variance is of order R^(3d−2β).
  - Method: shift the level by an almost constant Cameron–Martin vector at scale κR, and compare first moments only (the
    Hammersley–Chapman–Robbins form of the Cameron–Martin bound plus a sensitivity bound for the count under deterministic
    perturbations); no second moments of critical points.
  - Credit: expected, and stated as known by specialists, who cite only the planar case (Beliaev–McAuley–Muirhead 2022, which it
    essentially recovers in the plane). For fields on ℝ^d, d ≥ 3, no written proof was found: new as far as we can tell. The lattice
    analogue is proved: McAuley–Muirhead (arXiv:2501.14707) give the exact order R^(d+2) for the lattice Gaussian free field and a
    lower bound for lattice fields with an independent i.i.d. component; the N225 credit for item (8) was corrected accordingly.
    Open: α ≥ 2, the remaining levels (presumably including the nodal level), explicit levels in d ≥ 3.
  - Hostile audit: valid with three fixes (the lattice credit, a false parenthetical, the sheet normalisation). Blind reconstruction:
    every mathematical claim proved on its own route (regression on the low-frequency average, a tangency count for the mean); it
    found the lattice paper independently.
  - Sheet: N225 item (9), header sentence, Previous results clause, credit for (8), What remains, bibliography (commit d3960dc8).
    N225 stays half.
- 2026-12-21 10:54 PT — **N095(b): the upper tail for every real algebraic ensemble, verified (N095 item (22)).**
  - Result: for the random real sections s_d of L^d over a real projective manifold X of dimension m (positive real Hermitian
    line bundle, Kostlan's normalisation in general), the number N_d of components of the real zero set satisfies
    P{N_d > (ν_BF + ε)V_d} ≤ C exp(−c√d), V_d = vol(ℝX) d^(m/2), for every m ≥ 1. Components of diameter at least δd^(−1/2) have the
    upper tail at speed d for m = 2 and d^(m/(2(m−1))) for m ≥ 3; the same holds on the double cover. With the lower tail of item (15),
    N_d concentrates at speed √d in both directions; for m = 1 (real zeros on a real curve) this speed is optimal.
  - Method: the proof of item (10) (Kostlan's ensemble) run on the cells and local estimates of item (15), with the exponential
    off-diagonal decay of the Bergman kernel (Ma–Marinescu) in place of the Gaussian decay of Kostlan's kernel, after a real
    holomorphic frame is normalised to second order at a real centre; cells cover ℝX chart by chart, no antipodal symmetry.
  - Credit: new as far as we can tell for m ≥ 2 outside Kostlan's ensemble, and for real zeros on real curves outside Kostlan's
    ensemble. For one-variable Kostlan polynomials, Aguirre–Nguyen–Wang (EJP 2025, Thm 2.9) had the two-sided bound with a loss of a
    power of log n; (22) removes it for Gaussian coefficients. Gayet–Welschinger and Ancona's rarefaction results concern counts far
    above the mean; Ancona's 2021 bound near the mean is super-polynomial, not exponential (its Remark 1.2 calls the exponential bound
    work in progress). No new probabilistic method.
  - Hostile audit: valid with four local fixes (an inference in the m = 1 stability step, two citations, the list of replaced
    symmetries). Blind reconstruction: P1–P5 proved by a different route in the two main steps (Gaussian isoperimetry for the bulk of
    the cells; a Gaussian quadratic form, with on-diagonal kernel asymptotics only, at complex points); P6 confirmed by its own search.
  - Sheet: N095 header, Answer box, item (22), proof in brief, credit, Previous results (m = 1 Kostlan: ANW25 settled), Still open,
    bibitems ANW25 and Anc20 completed (commit 80d5bc74). N095 stays half.
- 2026-12-21 11:10 PT — **N094: the variance limit on every real projective manifold, verified (N094 item (8)).**
  - Result: for the random real sections s_d of L^d over a real projective manifold X of dimension m ≥ 2 (positive real Hermitian
    line bundle), d^(−m/2) Var N_d → vol_g(ℝX) σ²_BF(m), with g the metric defined by the curvature of L and σ²_BF(m) > 0 the
    Bargmann–Fock constant; the same for nodal domains, and 4 vol_g(ℝX) σ²_BF(m) on the double cover of ℝX by the unit vectors of
    ℝL. For Kostlan's hypersurfaces of ℝP^m the limit ½|S^m| σ²_BF(m) now holds along all n for every m ≥ 2 (before: m = 2, or odd n),
    and the number of self-antipodal components on S^m has variance o(n^(m/2)).
  - Method: the proof of item (6) run on ℝX with an integral over the base point in place of rotation invariance: the signed
    two-point Kac–Rice formula behind item (5), weighted by the jumps of the count; localisation of the jumps with factor 1 (one
    singular point per crossing); the near-diagonal expansion (Dai–Liu–Ma) and exponential decay (Ma–Marinescu) of the Bergman kernel.
  - Credit: new as far as we can tell for m ≥ 2 (for m = 1 the variance asymptotics of the number of real zeros are known: Dalmao,
    Letendre–Puchol, Ancona–Letendre); McAuley anticipated limit theorems on manifolds.
  - Hostile audit: valid with four minor fixes (a false summary inequality for nodal domains, the reduction to connected X, the
    bibliography, the sheet text). Blind reconstruction: P1–P5 proved as one theorem for N_d, the double-cover count and the count of
    components with connected preimage, with weights 1, 2, 0 (the jump of the last count vanishes by equivariance under the deck
    involution); P6 confirmed by its own search.
  - Sheet: N094 item (8) (placed after (7)), top summary, remark after (5), item (6), proof in brief with the blind's route, credit,
    What remains, numerics, audit record, bibitems LP19, AL21, Dal15 (commit 30493f94). N094 stays half.

2026-12-21 11:33 PT — **N094: a power-saving upper bound for band-limited ensembles on every closed manifold, verified (N094 item (9)).**
For the band-limited ensembles of item (7), Var N(f_T) ≤ C T^m (1 + T^m ∬|K̃_T|) ≤ C T^{3m/2}, the first power saving over the trivial
T^{2m}; on round spheres and flat tori ∬|K̃_T| ≤ C T^{−(m+1)/2}, so Var N(f_T) ≤ C T^{(3m−1)/2}; the same for nodal domains. The proof
carries the pivotal-identity route of the trigonometric upper bound to closed manifolds (a truncation in place of an almost-sure bound,
full two-point rank, two-point bounds uniform in T); the Euclidean counterpart of the first bound is Beliaev–McAuley–Muirhead's
Theorem 4. Hostile audit A (bc-52b8030f): VALID WITH FIXES (sheet text only). Blind A (bc-6f47321a, level 1): P1–P5 VALID with its own
proofs. Recorded in commits 49c21f51 (sheet, files) and the following one (problems.yaml, README). The order of the variance (between
T^m and T^{3m/2}) stays open; the upgrade to T^{(3m−1)/2} on every closed manifold is a follow-up target under construction.

2026-12-21 11:46 PT — **N095: high-frequency spectral spikes give nodal holes, verified (N095 item (23)).**
For a stationary Gaussian field on R^m, m ≥ 2, with 2+2a moments, P{N_S(R) = 0} ≥ ⅛exp(−C log R/ρ^♯(c/R)), where ρ^♯(r) is the largest
spectral mass of a radius-r ball at frequency at least 1: with positive probability the field imitates a strong plane wave, which
has no compact nodal component. Consequences: a lower tail at speed R^m forces ρ(B(λ, r)) ≲ r^m log(1/r) at high frequencies and, for
C² fields, a density p = O(log(2+|λ|)); smooth positive densities with all moments finite can have holes of probability ≥ e^{−R^ε};
for planar monochromatic waves Lakshmi Priya's speed is sharp up to log R for every atomless spectral measure. New as far as we can
tell; the mechanism is Feldheim–Feldheim–Lakshmi Priya's for m = 1. Hostile audit A (bc-2b012092): VALID WITH FIXES (sheet wording and
credit). Blind A (bc-dc5c0378, level 1): P1–P6 VALID with its own proofs. Recorded in commits 8522c49c (sheet, files) and the
following one (problems.yaml, README).

- 2026-12-21 12:00 PT — Heartbeat. Five workers running, none overdue; nothing waiting to be processed:
  - checks (fresh hostile audit + blind) for `bandlimited-variance-lebesgue` (N094: Lebesgue constants of band projectors, hence
    T^{(3m−1)/2} on every closed manifold; would upgrade item (9)), due 13:15 PT;
  - thirteenth-pass constructors: `highlevel-variance-order` (N225, explicit high levels in every dimension, due 13:10 PT) and
    `bandlimited-upper-tail` (N095(b), tori first, then spheres, due 13:35 PT); the N180 `dini-threshold` constructor (due 13:15 PT).
  - Since the 11:00 PT heartbeat: N094 items (8) and (9) and N095 item (23) verified and recorded; pull request #2 merged by the
    owner at 11:20 PT, work continues in pull request #3.
- 2026-12-21 12:08 PT — `bandlimited-variance-lebesgue` (N094): blind reconstruction A delivered. P1–P4 VALID with its own proofs
  (the L¹ bound by smoothing, finite propagation speed and Hörmander's cluster bound; sharpness on spheres by Darboux's formula);
  the novelty of the variance bound is confirmed; that the L¹ bound itself is classical on every closed manifold could not be
  certified from a primary source (Colzani–Travaglini 1991 not obtainable). Waiting for the hostile audit.
- 2026-12-21 12:16 PT — **N180: a Dini modulus of DG forces C¹ solutions for every A, sent to checks.** The constructor for
  `dini-threshold` (twelfth-pass reserve) proves that if DG is Dini continuous on bounded sets (and sup‖DG‖ ≤ γ < 1), every bounded
  weak solution is C¹, with an explicit modulus, for every bounded self-adjoint A. The key is an exact identity for the kernel of
  the frozen operator, K′(t)A = −K(t)(I − P_0), which gives an interior estimate that does not see A; an L² Campanato iteration then
  closes with the Dini sum. Also: the α-Hölder endpoint left open in item (vii); Lipschitz solutions with no modulus when DG(x(t))
  commutes with A; example (v) has modulus of exact order (log 1/r)^{−1/2} at its singular point, so the Lipschitz question is open
  only for (log 1/r)^{−β}, 1/2 < β ≤ 1. The square-Dini conjecture is not claimed: the natural frozen square-function bound that
  would give it is false (a Hilbert-type coupling of well-separated scales). Hostile audit and blind reconstruction launched.
- 2026-12-21 12:21 PT — Both constructors of the thirteenth pass delivered (read and spot-checked by the coordinator; nothing recorded yet):
  - **N225, `highlevel-variance-order`:** Morse theory gives the sign of the jump of each component count at a critical level, and
    Kac–Rice with heights and Hessian indices turns this into inequalities between mean densities. At high levels the conditioned
    Hessian is negative definite with overwhelming probability, so both mean densities strictly decrease there, in every dimension and
    without isotropy. With the first-moment shift of item (9) this gives Var N ≥ cR^{2d−α}L(R) at every level beyond an explicit
    threshold. A comparison of mean counts at finite R with an error proportional to the level shift removes the restriction α < 2
    of item (9), so every 0 < α < d is covered; the lower bound also holds for balls.
  - **N095(b), `bandlimited-upper-tail`:** the upper tail at the level of the mean for the band-limited ensembles on round spheres of every
    dimension and on flat tori (annular bands), at speed T, with speeds T² (m = 2) and T^{m/(m−1)} (m ≥ 3) for components of
    diameter ≥ δ/T; two-sided concentration with item (19). New on the sphere: a smooth spectral split with an independent thin shell,
    and a tube integral on the complexified sphere that is diagonal in the coefficients.
- 2026-12-21 12:33 PT — Settings of the run changed at the owner's request at 12:17 PT. The two running checks for `dini-threshold` were
  continued under the new settings with their context kept, and four fresh checks were launched: a hostile audit and a level-1 blind
  reconstruction for each of the two targets above (due about 13:45–13:50 PT).
- 2026-12-21 12:36 PT — **N094: Var N(f_T) ≤ C T^{(3m−1)/2} for band-limited ensembles on every closed manifold, verified (item (9) upgraded).**
  - Result: the band projector satisfies sup_x ∫|K_T(x,y)| dV(y) ≤ C T^{(m−1)/2} on every closed manifold, for every smooth potential
    and every 0 ≤ α < 1; with the first bound of item (9), Var N and Var Ω are at most C T^{(3m−1)/2} (before: T^{3m/2} in
    general, this exponent only on round spheres and flat tori). The lower bound of item (7) is T^m.
  - Method: smoothing of the even indicator at every scale r, finite propagation speed for cos(tQ), the sharp local Weyl law, and
    Cauchy–Schwarz on dyadic shells. No hypothesis on the geodesic flow.
  - Credit: the kernel bound is classical (Hörmander 1968–69; stated by Seeger 1991, p. 472); the variance bound is new as far as we
    can tell.
  - Hostile audit: valid with six fixes, all to the proposed sheet text. Blind reconstruction: P1–P4 proved, with a different arrangement
    of the same method; on 𝕊^m with V = 0, α = 0 the kernel bound is sharp, so this route stops at (3m−1)/2 there.
  - Sheet: N094 header, item (9), proof in brief, credit, What remains, audit record, bibliography (commit 294bb15b). N094 stays half.
- 2026-12-21 12:49 PT — **Fourteenth pass launched** (`targets/FOURTEENTH_PASS_BRIEF.md`): fresh constructors on open sheets that earlier planners had screened but
  nobody had attacked. Two have a fixed target and a proof sketch from the coordinator: N155 (structure of the extremal entire function in
  Bernstein's problem for |x|^p, `targets/bernstein-extremal-structure/`) and N194 (invariant random colourings of Cayley graphs: an
  unbounded gap between the chromatic number and its invariant version, `targets/invariant-colouring-gap/`). Six choose their own target
  within one area each (weighted inequalities; Riesz transforms; convex geometry; uncertainty and lacunary series; probability and the
  cube; analytic functions and evolution equations). Reports due 13:45–14:45 PT; nothing is recorded before a fresh hostile audit and a
  blind reconstruction.
- 2026-12-21 12:52 PT — **N180: a Dini modulus of D𝒢 forces C¹ solutions for every bounded self-adjoint A, verified (new item (viii)).**
  - Result: if sup‖D𝒢‖ ≤ γ < 1 and D𝒢 is Dini continuous on bounded sets, every bounded weak solution of (Ax)′ = −x + 𝒢(x) is C¹ on (0, ∞),
    with an explicit modulus for x′; if D𝒢 is α-Hölder, 0 < α < 1, then x′ is locally α-Hölder (the endpoint of item (vii)). The C¹ example of
    item (v) has modulus of exact order (log 1/r)^{−1/2} at its singular point, so for Lipschitz solutions the open window is
    (log 1/r)^{−β} with 1/2 < β ≤ 1.
  - Method: freeze D𝒢(x(t)); the kernel identity K′A = −K(I − P₀) gives an interior estimate that does not see ‖A‖ or its sign; an L²
    Campanato iteration closes with the Dini sum.
  - Hostile audit: valid with fixes, all to the sheet text and the credits. Blind reconstruction: all claims proved, with a different key
    lemma. Credits corrected: the Hölder statements, also in the old item (vii), and the case A ≥ 0 follow from known theorems (Tanabe 1960;
    Campanato 1975; Acquistapace–Terreni 1985; Muramatu–Tojima 2001; Arendt–Batty–Bu 2004). New as far as we can tell: the Dini case for
    indefinite A.
  - Sheet: N180 header, item (viii), mechanism, "Also open", credits, bibliography; paper revision 2.2 (credits only); commit aa578254. N180
    stays half: the bilinear model of the source is untouched.
- 2026-12-21 13:34 PT — **N095(b): upper tail for band-limited ensembles on spheres and tori, verified (new item (24)).**
  - Result: for combinations of eigenfunctions of −Δ with frequencies between αT and T on the unit sphere 𝕊^m or on ℝ^m/2πℤ^m, m ≥ 2, more than
    (ν_α vol + ε)T^m nodal components occur with probability at most Ce^{−cT}; components of diameter ≥ δ/T at speed T² (m = 2) and
    T^{m/(m−1)} (m ≥ 3). With item (19) the count, and the number of nodal domains, concentrate at speed T in both directions.
  - Hostile audit: no gap, six fixes to the sheet text and one credit. Blind reconstruction: all claims proved by another route (isoperimetry
    from the law of large numbers, harmonic extension, deterministic boundary counts). New as far as we can tell on the sphere.
- 2026-12-21 13:34 PT — **N225: variance of order R^{2d−α} at every high level for all 0 < α < d, verified (new item (10)).**
  - Result: Morse inequalities for the mean number of excursion-set and level-set components in every dimension; so both mean densities are
    strictly decreasing above an explicit crude level, and for regularly varying covariance of index α ∈ (0, d) the variance is at least
    cR^{2d−α}L(R) at those levels, also in balls. Item (9) needed α < 2 and did not give explicit levels in d ≥ 3.
  - Hostile audit: no gap; fixes to credit (the lattice analogue at high levels is in McAuley–Muirhead) and sheet text. Blind
    reconstruction: all claims proved from one inequality.
- 2026-12-21 13:32 PT — **New attack: the upper tail of the nodal count at natural speed (N095).** A new plan (`targets/NATURAL_SPEED_BRIEF.md`,
  unverified) aims at the speed R² for Bargmann–Fock and analytic fields, n for Kostlan and T² for band-limited ensembles in every dimension
  m ≥ 2, which is the natural speed for m = 2. Four constructors launched.
- 2026-12-21 13:38 PT — **Three constructors of the fourteenth pass claim complete answers; checks launched, nothing recorded yet.**
  - **N081 and N083(a)** (`targets/local-asymmetry-sharp/`): the local asymmetry bound of Nazarov–Polterovich–Sodin without the √(log log λ)
    loss on every smooth closed surface, and radii of asymmetry of order 1/log λ are at most of the order of the wavelength. Method: a
    first-order system for the solution and its conjugate function, the similarity principle, and the sector theorem of Nazarov–Sodin.
  - **N155** (`targets/bernstein-extremal-structure/`): Conjecture 7.1 on the extremal entire function in Bernstein's |x|^p problem, for every
    p > 0 that is not an even integer, with the right-hand side x of the printed equation replaced by sgn(x)|x|^p (no change for p = 1);
    classification of all symmetric solutions.
  - **N194** (`targets/invariant-colouring-gap/`): the free group of rank two has Cayley graphs with chromatic number k and invariant chromatic
    number K for all 3 ≤ k ≤ K; an infinite generating set with chromatic number 3 and no invariant colouring with countably many colours.
  - Each claim now has a fresh hostile auditor and a fresh level-1 blind reconstructor (due 14:50–14:55 PT).
- 2026-12-21 14:16 PT — **Five more constructors of the fourteenth pass report proofs; checks launched, nothing recorded yet.**
  - **N207 and N205** (`targets/cube-poincare-duality/`): the sharp constant in the L^p Poincaré inequality on the discrete cube is 1 in every dimension for
    4/3 ≤ p ≤ 2, for real functions. Method: duality, an exact sum-of-squares certificate at the dual exponent 4, and interpolation.
  - **N118** (`targets/busemann-k-intersection/`): the Busemann-type inequality for k-intersection bodies for all origin-symmetric star bodies when k divides n
    and k < n/2, with the equality case; for other k a version with a factor that tends to 1 as n → ∞. Open: k not dividing n.
  - **N054** (`targets/cauchy-pv-zero-density/`): positive measures without atoms whose principal-value Cauchy transform vanishes almost everywhere are rectifiable
    and absolutely continuous with respect to arc length. Open: the full characterization for complex measures.
  - **N127** (`targets/lambda-p-log-integrability/`): both directions of the conjecture reduce to uniform statements for finite sets, and log-integrability implies
    the Λ(2) property. The conjecture stays open.
  - **N002** (`targets/strong-ap0-infinite/`): in infinite dimensions the strong (A_{p,0}) condition does not give the imbedding theorem; the loss is a power of the
    number of scales with a sharp exponent.
  - Each has a fresh hostile auditor and a fresh level-1 blind reconstructor (due 15:25–15:40 PT).
- 2026-12-21 14:16 PT — **Fifteenth and last pass launched** (`targets/FIFTEENTH_PASS_BRIEF.md`): N149 (a Jacobi counterpart of Simon's conjecture), the second direction of
  N127, and N139 (is the space of uniformly convergent Fourier series large?). Reports due 15:35 PT.
- 2026-12-21 14:21 PT — **N194 (Lyons and Schramm): answered in the negative, in a strong form, verified.**
  - Question: does every Cayley graph have an invariant random proper colouring with as few colours as its chromatic number? Result: on the free group of rank two the pairs (chromatic number, least
    number of colours of an invariant random proper colouring) of the finite generating sets are exactly (2, 2) and all (k, K) with 3 ≤ k ≤ K. An infinite generating set with chromatic number 3 has no
    invariant proper colouring even with countably many colours; this answers Question 4.3 C of Bergelson and McCutcheon. Also: a graph version that answers Problem 4.9 of Abrishami et al. on periodic colourings.
  - Method: a pigeonhole argument along a line forces extra "virtual" edges in every invariant colouring; a single colouring avoids them, built coset by coset along the tree of the free group.
  - Credit: the first negative answer, one group with torsion, is in Ferudun's unrefereed 2026 preprint; our result is independent of it and stronger.
  - Hostile audit: valid, minor fixes (credits, wording). Blind reconstruction: all claims proved. Sheet: commit 3baaf633. Red → green.
- 2026-12-21 14:21 PT — **N155 (Conjecture 7.1 of Nazarov, Peherstorfer, Volberg and Yuditskii): true with a corrected right-hand side, verified.**
  - Result: for every p > 0 that is not an even integer the extremal entire function of Bernstein's |x|^p problem is z^p ± μ(p)cos φ(z) with a conformal map φ onto the region above a curve given by
    L sin v sinh u = sgn(x)|x|^p. For p = 1 this is the printed equation; for p ≠ 1 the printed right-hand side x is impossible. The map is unique if v → π; every larger L has one more symmetric solution.
  - By-product: the alternation conditions in Lubinsky's 2007 paper do not characterize the extremal function; they do with a condition of Akhiezer (1965).
  - Hostile audit: valid, fixes to one misprint and to credits. Blind reconstruction: all claims proved by a different route. Sheet: commit 3baaf633. Red → green.
- 2026-12-21 14:21 PT — **N095 at natural speed: two of the four constructors report proofs; checks launched, nothing recorded yet.** Kostlan's ensemble (speed n in every dimension, natural on 𝕊²;
  `targets/natural-upper-tail-kostlan/`) and white-noise fields with kernels holomorphic in a tube and a lower bound on the spectral density (speed R², natural in the plane;
  `targets/natural-upper-tail-tube/`). The Bargmann–Fock and band-limited reports are still being written.
- 2026-12-21 14:27 PT — **N081 (local asymmetry of Laplace eigenfunctions): solved, answer yes, verified. N083(a): solved, so both questions of N083 are answered.**
  - N081: Nazarov, Polterovich and Sodin (2005) proved that on a smooth closed surface the positivity set of an eigenfunction occupies at least a/(log λ · sqrt(log log λ)) of every disc in which it comes near the centre, and asked to remove
    the double logarithm. Result: the bound a/log λ holds. The order is sharp by their examples.
  - Method: they pass to a harmonic function by a quasiconformal map, which distorts areas. We use instead φu + iv/φ, which is e^s times a holomorphic function with |s| ≤ 1/2 (similarity principle), so nothing is
    moved; a theorem of Nazarov and Sodin (2004) on sectors finishes the proof. The proof is short.
  - N083(a): the wavelength is the slowest scale at which an asymmetry of order 1/log λ is possible. On discs of radius R ≥ λ^(-1/2) the fraction is at least (b/log λ)(1 + log min(R sqrt λ, log λ)).
  - Hostile audit: valid, no gap; one-word fix, two credits (Kenig–Silvestre–Wang 2015; Nazarov–Sodin 2004). Blind reconstruction: all claims proved by a different route (counting solutions of u + iv = ic; length–area).
  - Sheets N081, N083 and one remark on N082: commit 89e7b929. N081 red → green, N083 half → green.
- 2026-12-21 14:27 PT — **Two extensions of N081/N083 go to a separate audit and blind check** (nothing on the sheets yet): the sharp bound for all planar equations div(A∇u) = 0 with measurable coefficients, and log² in place of log on larger discs.
- 2026-12-21 14:27 PT — **N095 at natural speed: all four constructors report proofs.** New: Bargmann–Fock (speed R² for every m ≥ 2, every level, exact for m = 2) and band-limited ensembles on tori, spheres and ℝ^m (speed T²).
  Hostile audits and blind reconstructions of both launched 14:25 PT. For m ≥ 3 the speed of the volume stays open in all four classes. Nothing recorded yet.
- 2026-12-21 14:29 PT — **N149: the sheet is corrected; a planned claim of the fifteenth pass is already known.** For A = U_l² the Jacobi counterpart of Simon's conjecture (the quadratic condition together with dj ∈ ℓ⁴) is Theorem 6.4 of the
  source paper itself; the sheet had overlooked it. The constructor found this and goes on with the remaining polynomials. Status of N149 unchanged (no result of this project).
- 2026-12-21 14:35 PT — **N207/N205: hostile audit passed**, no fatal error; the finite certificate was re-verified with independent code in exact arithmetic. The blind reconstruction is pending, so nothing is recorded yet.
- 2026-12-21 14:35 PT — **Sixteenth pass launched** (`targets/SIXTEENTH_PASS_BRIEF.md`): the area constructors of the fourteenth pass take a second target each. One target is fixed: the sharp constant 1 on the discrete cube for p below 4/3
  (N207/N205), through the dual inequality at q = 6 and q = 8. Reports due 15:50 PT, checks until about 17:20 PT.
- 2026-12-21 14:41 PT — **N118 verified (red → half): Busemann's inequality for k-intersection bodies.** Hostile audit and blind reconstruction both passed. The conjecture of Koldobsky, Paouris and Zymonopoulou holds for all origin-symmetric star bodies when k divides n, with equality only for
  centred ellipsoids; for all k < n/2 it holds up to a factor 1 + O((log n/n)^(2/3)) in the volume radius; for even n and bodies with a transitive symmetry in both halves it holds for every k. Two classes of invariant bodies were known (Saroglou–Wannerer 2025) and are credited. Open: k not dividing n, first
  case n = 5, k = 2. A paper is being written.
- 2026-12-21 14:43 PT — **N054 verified (red → half): positive measures with vanishing principal-value Cauchy transform.** Hostile audit and blind reconstruction both passed. If a finite positive measure without atoms has C(μ) = 0 μ-almost everywhere, it is carried by countably many rectifiable curves and is
  absolutely continuous with respect to arc length. For every finite positive μ, the points of zero linear density where the principal value vanishes (or equals a given holomorphic function) form a null set. Credits corrected: the log identity and the strategy go back to Carleson and to Jones–Wolff. Open: general
  complex measures. A paper is being written.
- 2026-12-21 14:45 PT — **N127 verified (red → half): Λ(p)-sets and uniform log-integrability.** Hostile audit and blind reconstruction both passed. Each direction of the conjecture is equivalent to a uniform statement for finite sets; uniform log-integrability for some p > 2 implies the Λ(2) property,
  which links the second direction with the open Λ(2)-set problem; necessary conditions for progressions and Hilbert cubes; the second direction fails for general orthonormal systems. The conjecture itself stays open. Hare's random sets of 1988 are now credited as a precedent of the test family.
- 2026-12-21 14:45 PT — **N002, hostile audit passed** ("answer", no mathematical change); the blind reconstruction is nearly complete. **Paper on invariant colourings (N194):** draft 1 complete (15 pages), two paper audits launched. N149: the constructor reports proofs for every nonnegative weight
  polynomial with interior double zeros; report due 15:35 PT.
- 2026-12-21 15:03 PT — **N095: exponential concentration at the speed of the area for a class of planar fields; verified.** Hostile audit and blind reconstruction both passed (`targets/natural-upper-tail-tube/`). For white-noise fields whose kernel is holomorphic in a tube and whose Fourier transform is not
  smaller than an exponential, for example (1+|x|²)^(−γ), γ > 1, the number of nodal components in RS exceeds its mean by εR² with probability at most C exp(−cR²), at every level; with the lower tail this is part (a) of the problem for these fields. The order R² is exact. In dimension m ≥ 3 the upper tail holds at
  speed R² (before: R), and at the speed of the volume R³ for components of diameter at least δ when m = 3. Three additions of the audit (S1–S3) were proved again by the blind reconstructor. Item (25) of the sheet. The disk stays half: Bargmann–Fock, Kostlan and band-limited ensembles are still being checked, and
  the speed of the volume is open for m ≥ 3.
- 2026-12-21 15:35 PT — **N095: exponential concentration at the natural speed in dimension two for the main examples; verified.** Three more hostile audits and blind reconstructions passed (`targets/natural-upper-tail-bf/`, `-kostlan/`, `-bandlimited/`). The upper tail has the speed R² for the
  Bargmann–Fock field and all spectral densities between two Gaussians (every level), n for Kostlan's ensemble on 𝕊^m, and T² for trigonometric and band-limited ensembles on 𝕋^m and 𝕊^m, in every dimension m ≥ 2. For m = 2 this is the speed asked for, exact for Bargmann–Fock and Kostlan. Lemma U of the paper
  `nodal-concentration-bf` is proved, so its Problem 1.4 has a positive answer. Items (26)–(28) of the sheet; header and answer box rewritten. The disk stays half: for m ≥ 3 the natural speed of the upper tail is open, and in the plane the finite-range fields are open.
- 2026-12-21 15:35 PT — **Eleven more claims are under hostile audit and blind reconstruction** (launched 15:20–15:30 PT, due about 17:00 PT; nothing on the sheets): N127 direction (ii), N128, N139, N214, N013, N084/N227, N108/N112/N113, N149, N041/N045/N056, N156, and N205/N207 for exponents below 4/3.
  Five new papers (N155, N207/N205, N118, N054, N081/N083) have two paper audits each. The N194 paper passed both of its audits with fixes.
- 2026-12-21 15:36 PT — **N081 and N083 strengthened; verified.** Hostile audit B and blind reconstruction B passed. N081: the bound c/log(3 + growth exponent) for the area of {u > 0} holds for every planar equation div(A∇u) = 0 with bounded measurable, uniformly elliptic coefficients.
  N083: on discs of radius R ≥ λ^(-1/2) the fraction is at least (b/log λ)(1 + (log min(R sqrt λ, log λ))²); before, the logarithm was not squared. The counting step is known on the square grid (optimal channel networks) and is credited.
- 2026-12-21 15:39 PT — **N002 verified (red → green): the strong (A_{p,0}) condition in infinite dimensions.** Hostile audit and blind reconstruction both passed (`targets/strong-ap0-infinite/`). The condition gives a dimension-free part of the A_∞ theory (reverse Hölder, its dual form, a weighted Carleson imbedding theorem), but not the imbedding theorem for which
  Nazarov and Treil introduce it: for p = 2 the constant over N generations can grow like N^β, β = (2/π) arccos(1/C), and the exponent is sharp. The tool is the sharp exponent 1 − (2/π) arcsin(1/b) for unconditional constants of bases of Hilbert spaces, whose order in b Nikolski (2014) had called unclear. For matrix weights the norm of the Hilbert transform
  can grow like a power of the dimension. The question was not posed precisely; both precise versions on the sheet are answered.
- 2026-12-21 15:55 PT — **N190(b): two unrefereed preprints of December 2026 (Branch; Anonymous) answer the question for multiplicatively independent integers 1/a, 1/b ≥ 3**, in particular for a = 1/4, b = 1/3: the sum C_a + λC_b has measure zero for a dense G_δ set of λ. The short proof was checked and is on the
  sheet with the citation. The problem stays half: part (a) for the exceptional pairs and part (b) for Pisot numbers that are not both integers remain.
- 2026-12-21 15:55 PT — **N054, an extension to all complex measures** (a localized Radó theorem) was found by the blind reconstructor of the first result. It has its own hostile audit and its own blind reconstruction (brief `targets/cauchy-pv-zero-density/blind_statements_B.md`), due about 17:00 PT. Not on the sheet yet.
- 2026-12-21 15:55 PT — **Four more papers are being drafted while their results are under check:** Busemann–Petty problems 5 and 8 for bodies of revolution (N112, N113, N108); log-integrability and lacunary spectra (N127, N128); almost intertwining operators (N013); the volume of positivity sets on real-analytic manifolds (N084, N227).
  A paper is dropped if its results do not pass. Two papers on N095 (planar stationary fields; ensembles) are being drafted from verified results.
- 2026-12-21 15:58 PT — **N139 verified (red → half): the space of uniformly convergent Fourier series and the coefficient problem.** Hostile audit and blind reconstruction both passed. U(𝕋) is large, without loss, for systems whose spectra lie in disjoint frequency blocks with boundedly many arbitrary functions per block, and for Bessel systems that are uniformly
  minimal in L^q for some q < 2. The question for all Bessel systems stays open, already for finite systems with a bound that depends only on β. Kislyakov's results of 1988 are credited.
- 2026-12-21 15:58 PT — **N041 and N045 verified (red → half, modest): Riesz transforms of non-integer dimension on Cantor-type sets with large branching.** Hostile audit and blind reconstruction both passed. If every cell has many well-spread children and the measure is balanced, boundedness of the s-Riesz transform implies the Wolff energy bound of the
  Mateu–Prat–Verdera conjecture, for all 0 < s < d; new for 1 < s < d − 1. N056 gets a remark only.
- 2026-12-21 16:03 PT — **N013 verified (red → half): operators that almost intertwine two singular unitary operators.** Hostile audit and blind reconstruction both passed. The question of the source is open-ended; the precise conjecture that Kapustin later made about it is false for every rank ≥ 3 (for rank ≤ 2 it is a theorem of Bessonov). There is also an example of rank 4
  in which the averaged wave operator of the future exists and that of the past does not.
- 2026-12-21 16:13 PT — **N128 verified (red → green, negative answer): Havin's question on log-integrability for lacunary spectra.** Hostile audit and blind reconstruction both passed. There are a set Λ of integers with all differences distinct and a smooth f ≠ 0 with spectrum in Λ and ∫log|f| = −∞. Two proofs. The same phenomenon occurs for Λ(p)-sets, for every
  p > 2, with the exponent (p − 2)/2 of the logarithm.
- 2026-12-21 16:13 PT — **N127, two new items (stays half): Λ(p)-sets and uniform log-integrability.** Hostile audit and blind reconstruction both passed. Direction (ii) of the conjecture is false for every p > 4 (for every ε > 0 there is a Λ(4)-set that is not a Λ(4+ε)-set and has uniform integrability of all powers of the logarithm; the set depends on ε). In direction (i) the loss of ε is necessary, for every p > 2.
- 2026-12-21 16:13 PT — **N156 verified (red → half): the Bernstein constant as a function of the exponent.** Hostile audit and blind reconstruction both passed. Behaviour as p → 0, real-analyticity, the exact exponentially small correction as p → ∞, and consequences for possible closed forms. A closed form for the constant stays open.
- 2026-12-21 16:13 PT — **N084 (red → half) and N227 (red → green) verified: the volume of positivity sets.** Hostile audit and blind reconstruction both passed. On a compact real-analytic manifold of dimension n ≥ 3 the positivity set of an eigenfunction fills at least a(log λ)^(1−n) of every ball in which it comes near the centre. For harmonic functions the order was claimed
  first in an unrefereed preprint of Zhehui Wang (September 2026); the proof here is complete and independent of it. N084(b) stays open for smooth metrics that are not real-analytic.
- 2026-12-21 16:13 PT — **N113 verified (red → half): the eighth Busemann–Petty problem for bodies of revolution.** Hostile audit and blind reconstruction both passed. In every dimension n ≥ 3 the solutions of revolution, and all solutions invariant under O(p) × O(q), are ellipsoids. The proof is elementary and fits on one page.
- 2026-12-21 16:13 PT — **N108, new item (stays half): fixed points of revolution of the projection body operator.** Same target, same checks. In every dimension n ≥ 3 they are exactly the ellipsoids of revolution and the circular cylinders. The corresponding result for the fifth problem (N112) waits for an addendum of the auditor.
- 2026-12-21 16:20 PT — **N205 (half → green) and N207 (red → half) verified: the L^p Poincaré inequality on the discrete cube.** Hostile audit and blind reconstruction (level 2) both passed. For 4/3 ≤ p ≤ 2, every dimension and every real f: E|f|^p − |Ef|^p ≤ E|∇f|^p, with the sharp constant 1. So the constant s_{p'} of Ivanisvili, Nazarov and Volberg is not sharp for any p in (1,2),
  which answers the question of N205; the value of the constant for 1 < p < 4/3 stays open. In Gauss space the constant is 1 for 8/7 ≤ p ≤ 2.
- 2026-12-21 16:20 PT — **N214 verified (red → half): global solutions of the stochastic heat equation in dimension d ≥ 3.** Hostile audit and blind reconstruction both passed, also for four supplements. In the L² region every solution with data b·x + o(|x|) approaches one global solution in probability, and this global solution is unique among those that do not anticipate the noise.
  For some data of sublinear growth almost sure attraction as t → ∞ fails.
- 2026-12-21 16:20 PT — **Last pass: six new claims are in their two checks** (due 17:25–17:30 PT): N148 (Beurling's theorem, a constructive and quantitative form), N190(b) (sums of Cantor sets for Pisot numbers), N097/N098 (Landis' conjecture for potentials that split off one variable), N174 (a probabilistic proof of the reverse Jensen inequality), N095 (upper tail at the natural speed for fields of finite smoothness),
  N073 (zeros of the Gaussian entire function as a weakly correlated perturbation of the lattice).
- 2026-12-21 16:23 PT — **Two papers FINAL after two paper audits each.** `paper/local-asymmetry-sharp` (N081, N083; 21 pages; the lower bound a/log λ on smooth surfaces, now also for solutions of div(A∇u) = 0 with measurable coefficients, and log² in the bound on larger discs) and `paper/invariant-colouring-gap` (N194; 17 pages; with two added statements, on periodic colourings of Cayley graphs and on a question of Simon and Tomkowicz,
  each verified by its own hostile audit and blind reconstruction). A note in `paper/quasisymmetry-scale` says that its Question (a) is answered. Small corrections on the sheets N045, N155 and N194 (references and credits).
- 2026-12-21 16:25 PT — **N112 verified (half, much stronger): the fifth Busemann–Petty problem for bodies of revolution in every dimension.** Hostile audit (with an addendum) and blind reconstruction both passed. In every dimension n ≥ 3 every solution that is a body of revolution, or that is invariant under O(p) × O(q), p + q = n, is an ellipsoid; no smoothness is assumed. Before: real-analytic bodies of revolution in R⁴ and some even dimensions.
- 2026-12-21 16:25 PT — **Last pass, second group: three more claims are in their two checks** (due 17:40 PT): N123 (homothety conjecture for one density for bodies with rotational symmetry), N051/N052 (AD-regular reflectionless measures near a plane are flat), N012 (when the interpreted Bellman equation is necessary and sufficient).
- 2026-12-21 16:27 PT — **Two more papers FINAL after two paper audits each:** `paper/bernstein-extremal-structure` (N155; 18 pages) and `paper/busemann-k-intersection` (N118; 20 pages). No error in a theorem or proof was found; credits were added. The sheet N118 now says that the question as printed has a negative answer for every k > n/2 (Yaskin's local theorem and duality), and credits Rogers, Grinberg, and Milman–Shabelman–Yehudayoff.
- 2026-12-21 16:29 PT — **N149 verified (red → half): a Jacobi counterpart of Simon's higher-order Szegő conjecture.** Hostile audit and blind reconstruction (level 1) both passed. If all zeros of the weight A in [−2, 2] are double, the sum-rule functional is finite if and only if the quadratic condition of the source holds and dj ∈ ℓ⁴. For an interior zero of multiplicity at least 4 no condition of this form is a characterization.
  On the circle Simon's conjecture is true when all multiplicities are 1. Literature status: UNCLEAR → PARTIALLY SOLVED (the case A = U_l² is Theorem 6.4 of the source, A = (4 − x²)² is due to Kupin).
- 2026-12-21 16:30 PT — **Paper FINAL after two paper audits:** `paper/cube-poincare-duality` (N205, N207; 18 pages). No error in a theorem or proof was found. Credits were added to Ben Efraim–Lust-Piquard, Hytönen–Naor and Naor–Schechtman.
  Part (b) of Proposition 1.3 is now stated for both constants c_p and T_p, with a complete proof.
- 2026-12-21 16:36 PT — **N123: a claim that would answer the question is under check.** Theorem 3 of `targets/flotation-homothety-revolution/`: an origin-symmetric planar convex body that is homothetic to one of its convex bodies of flotation is an ellipse (one density, no smoothness, no closeness to the disc).
  Hostile audit and two blind reconstructions launched 16:33 PT, due 17:40–17:45 PT. Not recorded.
- 2026-12-21 16:38 PT — **N054 extended to all complex measures; paper FINAL.** For every finite complex measure ν the points of zero linear density at which the principal-value Cauchy transform exists and is 0 form a ν-null set. So every solution is carried by a set of σ-finite length, and no solution has dimension greater than one;
  Melnikov, Poltoratski and Volberg (2008) had left this open. Complex solutions of finite upper density are rectifiable, like the positive ones. The new tool is a localized Radó theorem: if f is continuous and ∂̄f is a measure, then this measure does not charge {f = 0}. Hostile checks (two paper audits) and a second blind reconstruction passed.
  `paper/cauchy-pv-zero-density` is final (20 pages, two paper audits). N054 stays half: complex solutions with infinite upper density are open.
- 2026-12-21 16:40 PT — **N174 solved, in the sense of a supermartingale argument.** Frazier, Nazarov and Verbitsky (2014) asked for a probabilistic proof of their upper bound E[e^A] ≤ e^{C E[A]} for the conditional gauge ("reverse Jensen"). There is now an explicit supermartingale of the conditioned process that starts below e^{C E[A]} and ends at e^A: Khas'minskii's lemma with a scale, the scale being
  the logarithm of the quasi-distance to the starting point after inversion at the end point. The audit found no error (six small fixes, applied). The blind reconstruction gave a second probabilistic proof by a different method (Hölder's inequality and shells). The method needs no symmetry, and an example shows that the geometric hypothesis cannot be dropped.
- 2026-12-21 16:55 PT — **N148: a proof of Beurling's theorem by constructive function theory (red → half).** Borichev, Nazarov and Sodin (2004) asked for another proof of Beurling's quasianalyticity theorem by constructive methods and for a sharp quantitative version. The first request is met for arbitrary sequences: the proof uses only the inequalities of Bernstein and Remez and Taylor's formula.
  It also gives a double-logarithmic bound for the measure of the set {|f| ≤ e^(−Λ)}, which is sharp for large level sets and, for small ones, among bounds in terms of the partial sums. For a single regular sequence and small level sets it is not sharp; a second target, `beurling-sharp`, attacks this and is in its two checks.
- 2026-12-21 17:06 PT — **N123 solved (yes).** An origin-symmetric planar convex body that is a multiple of its body of flotation for one density D in (0, 1/2) is an ellipse; no smoothness, no closeness to an ellipse. One hostile audit and two blind reconstructions, each with its own complete proof. Also recorded on the sheet: in R^n, convex bodies invariant under O(p) × O(q) (in particular origin-symmetric bodies of revolution) that are homothetic to a body of flotation or of buoyancy are ellipsoids (hostile audit and blind reconstruction). Target `targets/flotation-homothety-revolution/`. The earlier local results for N123 are special cases.
- 2026-12-21 17:08 PT — **N190(b), partial.** For Pisot numbers 1/a, 1/b with irrational log b/log a and Λ(1/a) + Λ(1/b) < 1 the sum C_a + λC_b is a null set for a dense G_δ set of λ; infinitely many pairs are not both integers. For other Pisot pairs a known theorem gives intervals for every λ, so the answer to (b) depends on the pair. Hostile audit and blind reconstruction (level 1) passed. Target `targets/cantor-sums-pisot/`.
- 2026-12-21 17:10 PT — **N073 solved; N063 parts (i) and (ii) solved (N063 stays partial: the Ginibre process is open).** The zeros of the Gaussian entire function are the lattice √π Z² shifted by a stationary field with tails C exp(−cR⁴) (no logarithm) and with exponentially decaying correlations (covariances and total variation). Hostile audit and blind reconstruction (level 1) passed; both found their claims for the final version of the report. Target `targets/weakly-correlated-lattice/`.
- 2026-12-21 17:10 PT — **N097, N098: a verified remark on both sheets, status unchanged.** Potentials V_1(x_1) + V_2(x'): the exponential form holds with explicit constants, and there is no superexponential decay if the potential splits only in a half-space; also for complex potentials and decay in one direction. Hostile audit and blind reconstruction passed. For real potentials the proof is a direct application of the spectral theorem, so this is not counted as progress on the questions. The sheet N097 now mentions the private communication of A. Logunov and F. Nazarov (2024), reported in the survey arXiv:2412.00788: a real planar example with decay exp(−c|x|√log|x|). Target `targets/landis-split-potentials/`.
- 2026-12-21 17:10 PT — **N095, item (29), stays partial.** For stationary fields whose spectral density is bounded and comparable to |ξ|^(−2s) at infinity, s > 3m/2 (Matérn fields, some fields of finite range), part (a) holds in every dimension m ≥ 2, at every level and at the exact speed R^m; first upper tail at the natural speed in dimension m ≥ 3. Hostile audit and blind reconstruction (level 1) passed. Target `targets/upper-tail-finite-smoothness/`.
- 2026-12-21 17:11 PT — **N012 solved, for the reading proposed in the source.** With the Bellman equation read in the viscosity sense (supremum attained at a non-zero control): on convex state spaces with additive gains it is solvable if and only if the estimate holds, and the Bellman function is the least solution; in general a solution need not give the estimate, and the Bellman function need not be a solution (examples, one of them the inverse Hölder problem of the source). Hostile audit and blind reconstruction (level 1) passed. Target `targets/bellman-equation-solvability/`.
- 2026-12-21 17:14 PT — **N052 and N051, extended (stay partial).** An s-AD-regular reflectionless measure for the s-Riesz transform whose support lies in a slab lies in a hyperplane; for integer s = n, a support within bounded distance of an n-plane that projects onto it is an n-plane with constant density, in every codimension. Hostile audit and blind reconstruction (level 1) passed. The third claim (non-integer s) turned out to be known for AD-regular measures (Jaye–Nazarov I with Vihtilä 1996) and is recorded as literature. A half-space theorem found by the auditor is in a separate audit. Target `targets/reflectionless-liouville/`.
- 2026-12-21 17:21 PT — **N148 solved, in the following sense (half → green).** Borichev, Nazarov and Sodin (2004) asked for a constructive proof of Beurling's theorem and for a quantitative version "in a sharp form" (not defined there). There is now, besides the constructive proof for all sequences, an inequality between two level sets of f, valid for all sequences. It contains Theorem A of the source with a rate, it has the order of Theorem B of part I for regular sequences, and there it is two-sided up to the value of a constant. For irregular sequences and small level sets no matching lower bound is claimed. Hostile audit and blind reconstruction (level 1) passed. Target `targets/beurling-sharp/`.
- 2026-12-21 17:21 PT — **Correction to the wording on N127** in the entry of 16:13 PT and in the text of pull request #3: the set in the counterexample depends on ε. The sheet and the index always said this correctly. One set that works for every ε is not claimed.
- 2026-12-21 17:26 PT — **Paper `paper/nodal-upper-tail-plane` (N095, part (a)) is final** after two paper audits: exponential concentration of the number of nodal components of planar Gaussian fields, 22 pages. The index can now link several papers to one problem.
- 2026-12-21 17:27 PT — **Four more papers are final, each after two independent paper audits (no fatal and no major issue in any of them):**
  - `paper/log-integrability-spectra` (N127, N128; 18 pages): two counterexamples on small values of functions with lacunary spectrum;
  - `paper/positivity-volume-analytic` (N084, N227; 17 pages): the sharp local asymmetry bound for eigenfunctions on real-analytic manifolds of dimension at least three;
  - `paper/busemann-petty-revolution` (N108, N112, N113; 14 pages): the fifth and eighth Busemann–Petty problems and fixed points of the projection body operator for bodies of revolution;
  - `paper/nodal-upper-tail-ensembles` (N095, part (b); 23 pages): exponential concentration for Kostlan's ensemble and for band-limited ensembles. It contains three statements that go beyond the sheet; see the next entries.
- 2026-12-21 17:28 PT — **Paper `paper/almost-intertwiners-singular` (N013; 15 pages) is final** after two paper audits: Kapustin's conjecture on averaged wave operators of singular unitary operators fails for every rank at least three. With it, 12 papers were completed since the merge of pull request #2.
- 2026-12-21 17:32 PT — **Sheets N084, N095, N108, N127, N128, N227:** small corrections of credits and references found while the papers were merged (joint work announced by Logunov and Nazarov on N084; unrefereed 2026 preprints on Petty's projection inequality on N108; the publisher of Mandelbrojt's 1937 book). No statement changed.
- 2026-12-21 17:32 PT — **N123, planar body of buoyancy: the hostile audit passed** (`targets/buoyancy-homothety-planar/audit_hostile_A.md`; all statements valid, wording fixes only). The blind reconstruction is still running, so nothing is recorded yet.
- 2026-12-21 17:43 PT — **N123, body of buoyancy in the plane: recorded.** A planar convex body, symmetric or not, that is a multiple of its body of buoyancy for one density, with the centre of homothety at the centroid, is an ellipse. No smoothness and no closeness to the disc is assumed. This answers a question of Zawalski (2025) for such homotheties. The hostile audit passed at 17:29 PT;
  the blind reconstruction from the statements alone passed with a different proof, and a second one with the lemmas passed too. Target `targets/buoyancy-homothety-planar`. Counts unchanged (N123 was already solved).
- 2026-12-21 17:45 PT — **N052 and N051, a half-space theorem for reflectionless measures (both stay partial).** For an n-AD-regular measure on R^d that is reflectionless for the n-Riesz transform, a linear function that is bounded below on the support is constant there. So the closed convex hull of the support is an affine subspace, and the measure is flat if this subspace has dimension n.
  In particular the measure is flat if n = d − 1 and the support lies in a half-space, and for every n if the support stays within bounded distance of an n-plane. New for n ≥ 2 as far as we can tell. Two independent proofs; a second hostile audit confirmed both. Open: supports with a larger convex hull. Target `targets/reflectionless-liouville`.
- 2026-12-21 17:47 PT — **N123, bodies of buoyancy in every dimension: recorded for unconditional bodies.** A convex body in R^n with an unconditional linear image that is a multiple of its body of buoyancy for one density is an ellipsoid; no smoothness is assumed. For density 1/2 (centroid bodies) this is in an unrefereed preprint of S. Chen, whose method is used and credited.
  Hostile audit and blind reconstruction (level 1) passed. Counts unchanged.
- 2026-12-21 17:48 PT — **N013, extended (stays partial): one averaged wave operator without the other in rank three, for a Rajchman measure.** For every r ≥ 3 there is a bounded X with rank(XU − UX) = r on L²(μ), μ singular with Fourier coefficients tending to zero, for which the averages of the future converge and those of the past do not. Rank three is the smallest possible, by a theorem of Bessonov.
  So the stronger version of Kapustin's conjecture for Rajchman measures, suggested by Bessonov and Kapustin, is false as well. Hostile audit and blind reconstruction (level 1, by a different construction) passed.
- 2026-12-21 17:50 PT — **N095, two extensions (stays partial).** (1) Item (29), the natural speed R^m in every dimension for both tails, now covers all fields with C² paths whose spectral density is comparable to a power |ξ|^(−2s) at infinity (s > m/2 + 2; before s > 3m/2). (2) For the trigonometric and band-limited ensembles on the torus and the sphere the upper tail at speed T² and the lower tail at speed T^m hold at every level, and the joint tails need no separation.
  Both passed a hostile audit (for (2): both audits of the paper) and a blind reconstruction (level 1). Counts unchanged.
- 2026-12-21 17:52 PT — **All twelve papers finished after the merge of #2 have been read by a third reader.** Five CONFIRMED, seven CONFIRMED WITH CORRECTIONS (wording, credits, lists of open problems, one factor 2 in a quoted definition on N054 and in its paper); no theorem or proof was changed. All corrections are applied.
  `paper/almost-intertwiners-singular` now contains the new theorem on Rajchman measures; a note in `paper/nodal-concentration-bf` says that its Lemma U has been proved.
- 2026-12-21 17:57 PT — **Paper `paper/flotation-homothety-symmetric` is FINAL (N123; 16 pages).** Theorems: symmetric planar bodies homothetic to their body of flotation, planar bodies that are multiples of their body of buoyancy (centre at the centroid), and O(p) x O(q)-invariant bodies in R^n, each for one density. Both paper audits ACCEPT WITH FIXES, all fixes applied.
  The earlier paper `paper/flotation-homothety` now says that three of its open questions are answered.
- 2026-12-21 17:59 PT — **N127, one set for all exponents (stays partial).** There is one Λ(4)-set of positive integers that satisfies the uniform log-integrability condition for every exponent and is not a Λ(q)-set for any q > 4; before, the set depended on q. Hostile audit passed (two routes to the main estimate, one through a published theorem of Demeter, Jung and Ryou).
  The blind reconstruction from the statement alone failed (missing: a small-ball estimate that is uniform in the size of the alphabet); with the statement of one lemma on random subsets of the cube given (level 2) it succeeded. Open: the same with a bounded number of representations. `paper/log-integrability-spectra`, Section 1.7, item (4), says this now.
- 2026-12-21 18:01 PT — **N123, bodies of buoyancy with fewer reflections: recorded.** If K = −K is a multiple of its body of buoyancy for one density and the normals of the hyperplane reflections that preserve some linear image of K span R^n, then K is an ellipsoid. This contains the theorem on unconditional bodies; it is stronger for n ≥ 4 (example of a body in the larger class: the difference body of a regular simplex).
  Two independent proofs, both confirmed by a third worker. For density 1/2 this is known (unrefereed preprint of S. Chen). Counts unchanged.
- 2026-12-21 18:06 PT — **N063: solved (green).** Part (iii) for the infinite Ginibre process: there is a translation-invariant matching with the lattice √π Z² with tails C·exp(−cR⁴), the optimal order, and a transportation of m/π with the same tails.
  Hostile audit VALID without a mathematical fix; blind reconstruction of level 1 VALID by a different proof. The same statement was claimed in a manuscript that was removed from its repository, so no priority is claimed. Parts (i), (ii) were recorded before; the perturbed lattice is a theorem of Elboim, Spinka and Yakir.
  Counts: 57 solved here (45 solved, 12 disproved), 85 partial, 49 open, 46 solved in the literature.
- 2026-12-21 18:14 PT — **N123, bodies of buoyancy in the plane, any centre of homothety: recorded.** If K is a convex body in the plane and its body of buoyancy for one density in (0, 1) is homothetic to K, with any centre and with a positive or negative factor, then K is an ellipse. No symmetry and no smoothness is assumed.
  This answers Question 2 of Zawalski (arXiv:2507.11850) for n = 2; before, we had it only for homotheties centred at the centroid. Hostile audit VALID, blind reconstruction of level 2 (two intermediate inequalities given) VALID; at 18:21 PT the blind reconstruction from the statement alone came in, VALID with a third and shorter proof. Counts unchanged.
- 2026-12-21 18:30 PT — **Last four papers final:** `gef-zeros-weakly-correlated-lattice` (N073, N063), `reverse-jensen-gauge` (N174), `beurling-constructive-sharp` (N148), `bellman-equation-viscosity` (N012), each after two paper audits. That makes 17 papers since the merge of #2.
- 2026-12-21 18:30 PT — **Final read of the 41 sheets that were changed since the merge, and of the index**, by six readers. No theorem was found wrong or stronger than what was audited. 129 corrections applied: missing hypotheses in summaries (N084, N083, N095, N180, N012, N118, N205, N112, N113), open points that other items settle (N095, N190, N178, N179), credits (N083, N084, N227, N149), and index texts that could not be understood without the sheet (26 entries). Status and counts unchanged.
- 2026-12-21 18:35 PT — **N123, stronger theorem recorded** (counts unchanged): if for one density the body of buoyancy of a planar convex body K is an affine image of K, then K is an ellipse; and Omega^3/area (Omega = affine perimeter) does not decrease from K to its body of buoyancy, with equality only for ellipses. Hostile audit F: VALID WITH FIXES (one line each, applied); blind reconstruction E, level 2: VALID. `targets/buoyancy-homothety-planar/AUDIT.md`.
- 2026-12-21 18:37 PT — **Combined volume rebuilt:** `paper.pdf` in the repository root contains the 115 final papers (2469 pages); the version before was of December 11 with 98 papers.
- 2026-12-21 18:39 PT — **End of the 24-hour run.** 57 problems answered here (45 solved, 12 disproved), 85 partial results, 46 solved in the literature, 49 open; at the start 42, 65, 43 and 87. 17 papers became final after the merge of #2. Pull request #3 is up to date, without conflicts, and has not been merged. No check is running. Statements with one check only are listed in the final status block of STATE.md.
- 2026-12-21 18:49 PT — **3 statement(s) that had been checked only once passed the second check** (started 18:41 PT; status and counts unchanged): N012: if all internal moves are admissible, the Bellman equation has a solution whenever the estimate holds, so solvability is necessary also outside Theorem 1; N063: matchings and transportations with tails exp(-cR^4) for every translation-invariant simple process with sub-Gaussian smooth statistics at all scales >= 1; N123, body of buoyancy, K = -K, n >= 4: it is enough that the normals of the reflections span a hyperplane. Records in the `AUDIT.md` files of the targets.
- 2026-12-21 18:55 PT — **N012: the hypotheses of the late Proposition were weakened** (finite bonus and finite Bellman function are enough; no local bounds), after hostile audit C and blind reconstruction C; 18:57 PT: one sentence added on what the equation decides (found independently in audit B and in blind reconstruction B). Status and counts unchanged.

## Third run (24 hours from Mon Dec 21, 2026, 19:00 PT)

- 2026-12-21 19:00 PT — **Start of the third run**, until Tuesday, December 22, 2026, about 19:00 PT. Same rules as before; work goes on in pull request #3, which is not merged. Counts at the start: 57 solved here (45 solved, 12 disproved), 85 partial, 46 solved in the literature, 49 open.
- 2026-12-21 21:15 PT — **Second literature sweep** of all 134 open and partial problems (nine batches; `catalog/recheck/INSTRUCTIONS_2.md`, reports `catalog/recheck/sweep2_*.md`), this time also through reformulations in the language of neighbouring fields. It found about a dozen literature solutions that nobody had recorded and a number of complete derivations of new results.
  Nothing is recorded yet: every literature solution gets a second independent check (`catalog/recheck/INSTRUCTIONS_second_check.md`), every own derivation a hostile audit and a blind reconstruction.
- 2026-12-21 21:15 PT — **Eighteenth pass of attacks** (`targets/EIGHTEENTH_PASS_BRIEF.md`). In their two checks: N181 (`smooth-backward-nonuniqueness`), N180 (`bounded-not-h1`), N023 (`centered-lerner-inequality`), N188 (`correlation-dimension-nonhomogeneous`), N049 (`local-tb-unbuffered`), an exact square-function identity for the Riesz transforms (`riesz-square-function`). N032 (`scalar-to-convex-body`): our proof is correct, but the theorem is in a preprint of Laukkarinen and Lorist, so it will be recorded as a literature solution.
- 2026-12-21 21:28 PT — **N032: solved in the literature (yellow).** Scalar sparse domination of a linear operator implies convex body domination, pointwise and for forms, with a constant linear in the vector dimension: Laukkarinen–Lorist, arXiv:2608.24802v2 (preprint), Theorem A; proofs checked by two readers. Before: partial result of this project (half disk).
  Our own proof of the pointwise case (`targets/scalar-to-convex-body/`, hostile audit and blind reconstruction VALID) is a second write-up that uses their randomization lemma. New as far as we can tell and on the sheet: the converse of Lerner's criterion (sparse domination implies the weak type (1,1) of the grand maximal truncation).
  One check only, not on the sheet: linear growth for the Hilbert transform at fixed sparseness; the one-lattice version for arbitrary measures.
- 2026-12-21 21:29 PT — **N180: solved (green).** The question of Nazarov and Zumbrun on bounded decaying solutions of (Ax)′ = −x + 𝒢(x) that are not small in H¹: under their condition (1.2) every bounded solution is in H¹(0,∞) if and only if the positive part of A has closed range; otherwise there are arbitrarily small, exponentially decaying solutions with ∫₀¹|x′|² = ∞. For 𝒢(x) = B(x,x), any bounded bilinear B, the same holds for solutions that are small in L^∞; large solutions are not covered, and for them the criterion fails.
  Hostile audit VALID (fixes in the wording only), blind reconstruction of level 1 VALID by a different proof (time weights instead of fractional Sobolev spaces). Also on the sheet: for some bounded B and arbitrarily small data there is no bounded solution, so no full stable manifold in general (example proved twice; general A checked once, marked as such).
  The Lipschitz results (i)–(viii) stay on the sheet. The paper `nonsmooth-decay` no longer calls the question open (revision 2.3, three sentences). Counts: solved here +1, partial −1. `targets/bounded-not-h1/AUDIT.md`.
- 2026-12-21 22:03 PT — **Checks under way.** Twenty targets are in their two checks (list in STATE.md, section "Third run"). The new ones since 21:57 PT: a factor-of-IID proper 3-colouring of the 4-regular tree (N193), a bump condition for arbitrary measures (N019), corollaries of the two-weight T1 theorem (N017), a limit for large deviations of smooth linear statistics of the zeros of the Gaussian entire function (N078), a superlinear bound for the length of gradient curves (N064), a lower bound for the gradient growth in critical SQG (N165), the factorization formula for polymers in a Poisson environment (N215).
  Second checks of literature solutions with a positive result so far: N015, N016, N206, N212, N040, N097; they are being put on record. First deep checks of large unrefereed claims started: N106, N046, N086, N203 (and N197), N169, N199–N202.
- 2026-12-21 21:52 PT — **N023: solved (green).** Lerner's inequality for the centered maximal function: for n ≥ 3, every 1 < p < n/(n−2) and every centrally symmetric convex body K, ‖f‖_p ≤ C(n,p)‖M₀f − f‖_p for all 0 ≤ f ∈ L^p, with C independent of K; for balls the range is sharp. The cases n = 1, 2 were known (Pérez Lázaro, Zbarsky); the same proof covers them.
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID, for balls by a shorter version of the main step (heat kernel), which is the proof on the sheet. Before: only the failure at p = n/(n−2). The paper `mini-observations` no longer calls the range open (version 2.1, one sentence). Sheet N029, question (b): for p < n/(n−2) the gain does not decay as λ → 0.
  One check only, not on a sheet: the critical exponents of general bodies K, and a cylinder in high dimension for which the inequality fails although there are no fixed points (`constructor_A2.md`). Counts: solved here +1, open −1. `targets/centered-lerner-inequality/AUDIT.md`.
- 2026-12-21 22:10 PT — **N188: disproved (red → green, negative answer).** Nazarov, Peres and Shmerkin asked whether their theorem D(μ ∗ S_λμ′) = min(D(μ) + D(μ′), 1) on the correlation dimension holds for non-homogeneous self-similar measures. It does not, if "without resonance" means that log λ_i/log λ′_j is irrational for some pair of contraction ratios (the condition that suffices for sets and for the Hausdorff dimension), and it does not even if all these quotients are irrational; in both cases already for λ = 1 and normalized Hausdorff measures on strongly separated sets. The L^q version fails for every q > 1.
  Reason: a part of exponentially small mass that is in exact resonance dominates the L² norm. All examples contain an exact relation ∏λ_i^{n_i} = ∏(λ′_j)^{m_j}. For systems without such a relation the question stays open (true under a Diophantine condition: Shmerkin–Usuki, 2026 preprint).
  Hostile audit VALID (fixes in the wording only), blind reconstruction of level 1 VALID with own proofs. Also on the sheet: planar self-similar measures for which the correlation dimension drops under a projection, a question in Shmerkin's survey of 2015 (q = 2; proved twice, with different examples). One check only, not on the sheet: the second file of the target (general resonances; every q in the plane).
  Counts: solved here +1 (disproved), open −1. `targets/correlation-dimension-nonhomogeneous/AUDIT.md`.
- 2026-12-21 22:03 PT — **N040: solved in the literature (yellow); N038: the exponent is settled.** For the n-th stage of the four-corner Cantor set the average length of the projections is at most C (log(n+2))^A / n: Marshall–Uriarte-Tuero, arXiv:2612.32861v1 (preprint of 20 December), Theorem 1.1; the complete proof was checked by two readers, no gap.
  So every power n^{−p} with p < 1 is an upper bound (N040 asked for one p > 1/4), and with the lower bound c log n / n of Bateman and Volberg the decay is n^{−1+o(1)} (N038).
  Open in N038: the power of the logarithm. An unrefereed preprint of Peng, Tang and Zheng claims the order log n / n; it was not checked here, so the status word of N038 stays UNCLEAR.
- 2026-12-21 22:08 PT — **N181: disproved (green).** Backward uniqueness for (Ax)′ = −x + 𝒢(x) fails in general under the smoothness condition (1.2) of Nazarov and Zumbrun: for every γ ∈ (0, 1/4] and s > 1 there are a compact, injective, positive A and a C^∞ map 𝒢 of Gevrey order s with 𝒢(0) = 0, sup‖D𝒢‖ ≤ γ, and two bounded C^∞ solutions that coincide from some time on and differ at all earlier times. The linear version answers Problem 3.4 of Lions and Malgrange (1960) in the negative.
  Hostile audit VALID (fixes in the wording only), blind reconstruction of level 1 VALID by two different proofs. The sheet contains a short explicit example with proof, one scalar parabolic equation with complex coefficients on the circle, found while recording (a third proof; checked once so far). Checked once, marked as such: every Denjoy–Carleman class that is not quasi-analytic; which operators A admit counterexamples.
  The earlier results (uniqueness for analytic and quasi-analytic 𝒢, small solutions of the bilinear model) stay on the sheet. The papers `smooth-backward-uniqueness` and `backward-uniqueness` no longer call the question open (status sentences only); sheets N182 and N183 corrected. Counts: solved here (disproved) +1, partial −1. `targets/smooth-backward-nonuniqueness/AUDIT.md`.
- 2026-12-21 22:16 PT — **N015: solved in the literature (yellow).** Iwaniec's conjecture is true: the norm of the Beurling–Ahlfors transform on L^p(ℂ) is p* − 1 for every 1 < p < ∞. Agazzi, Astala, Bañuelos and 17 coauthors, arXiv:2609.28311v2 (preprint of 8 October), Theorem 1 (quasiconvexity of the Burkholder–Šverák integrand on 2×2 matrices) and Corollary 2; the two-page proof was checked by two readers, no gap.
  The second check also searched for counterexamples numerically (none), compared the result with the known failures of quasiconvexity in other sizes (no conflict), supplied the omitted details, and rebuilt the public formalization. The sheet has an outline of the proof and one consequence not stated in the preprint (weak type (1,1) bound with the constant 2 for complex-valued functions). Counts: solved in the literature +1, open −1.
- 2026-12-21 22:16 PT — **N016: solved in the literature as to its aim (yellow).** The same preprint (Corollary 2) uses Burkholder's function b for the pair (Bφ, φ) without subordination and without heat extensions: ∫ b(Bφ, φ) ≤ 0 for p ≥ 2, which removes the factor 2 of the source. A composition with heat extensions is not carried out there and is not needed.
  One check only, on the sheet and marked as such: a short proof that along the heat flow the integral of Burkholder's function of the pair (Bφ, φ) is in general not monotone, so the most direct "Bellman function on heat extensions" proof is impossible. Counts: solved in the literature +1, open −1.
- 2026-12-21 22:16 PT — **N206: solved in the literature (yellow).** The sharp constant in the L¹ Poincaré inequality on the Hamming cube is √(2/π), as in Gauss space: Tomar (self-archived preprint, October 2026, first public proof) and Han–Wang, arXiv:2611.09620v1 (preprint of 6 November), Corollary 6.1; the complete proof was checked by two readers, no gap. A condensed complete proof is on the sheet.
  Consequence for N205 and N207 (not yet recorded there): with √(π/2) in place of π/2 the bound of N207 becomes c_p ≥ (2/π)^{(4−3p)/2} for 1 < p < 4/3. The curator is a co-author of the source, not of the solutions. Counts: solved in the literature +1, open −1.
- 2026-12-21 22:16 PT — **N212: solved in the literature (yellow).** Weissler's conjecture (1979) holds for all 1 ≤ p ≤ q < ∞; the last cases 2 < p < q < 3 and 3/2 < p < q < 2 are in Huang–Ivanisvili, arXiv:2607.19769v2 (preprint of 18 September), Theorem 1.1 and Step 5. The proof is short, without computer; it was checked by two readers, no gap.
  The curator is a co-author of the preprint; both checks were made by other readers, and the sheet says so. The case p ≤ 2 ≤ q (Weissler) has a short proof on the sheet. Counts: solved in the literature +1, open −1.
- 2026-12-21 22:17 PT — **N097: solved in the literature, negative answer (yellow).** Landis' conjecture for real potentials in the plane is false in its exponential form: a nonzero real solution of Δu + Vu = 0 with |V| ≤ 1 can decay like exp(−c|x|√log|x|). Kukavica–Xu, arXiv:2611.33801v1 (preprint of 25 November), Theorem 4; the proof was checked by two readers, no gap.
  The weak form (decay exp(−|x|^{1+ε}) forces u = 0) is the theorem of Logunov, Malinnikova, Nadirashvili and Nazarov, and by the same theorem the rate is optimal up to the constant. Counts: solved in the literature +1, open −1.
- 2026-12-21 22:17 PT — **N098: solved in the literature, negative answer (yellow).** Landis' conjecture for real potentials is false in every dimension n ≥ 3, in the strong and in the weak form: a nonzero real solution with bounded real potential can decay like exp(−c|x|^{4/3}), the fastest rate that Meshkov's theorem allows. Frank–Ivanisvili, arXiv:2608.00802v1 (preprint of 1 August), Theorem 1; the proof was checked by two readers, no gap.
  The curator is a co-author of the preprint; both checks were made by other readers, and the sheet says so. Counts: solved in the literature +1, open −1.
- 2026-12-21 22:17 PT — **N213: partially solved in the literature.** The heat smoothing conjecture of Mendel and Naor for real functions on the Hamming cube is false for 1 < p < 2 (Heilman–Ivanisvili, preprint of 18 November) and true for p ≥ 2 up to a factor (log d)² in the rate (Cortooms, preprint of 17 December). Both proofs were checked by two readers, no gap. For p > 2 the conjecture itself is open.
  The curator is a co-author of the first preprint; both checks were made by other readers, and the sheet says so. The results of this project stay on the sheet (status partial, half disk unchanged); one sentence was corrected: the usual three forms of the conjecture are equivalent for each fixed p. Counts unchanged.
- 2026-12-21 22:29 PT — **N181: the explicit example on the sheet (Theorem 4, one scalar parabolic equation on the circle) passed a second, independent check** (22:27 PT; no fix; status and counts unchanged). The reader saw only `explicit_example.md` and also proved that the solution has no zeros before the time of extinction. `targets/smooth-backward-nonuniqueness/audit_explicit_example.md`.
- 2026-12-21 22:32 PT — **N157: d = 2 solved in the literature (red disk, status word unchanged).** A bounded radial function m on the plane is a multiplier of L^p(ℝ²), 1 < p < 4/3, if and only if the obvious test on the dilates of one Schwartz function holds: Lai, Hexagon preprint 2612.04146v2 (19 December), Theorem B; the proof was checked by two readers, no gap. For d ≥ 3 a companion preprint is conditional on two unrefereed inputs and is not counted. Counts unchanged.
- 2026-12-21 22:32 PT — **N159: d = 2 complete (red disk, status word unchanged).** The weak-type endpoint for cone multipliers, part (b), holds in ℝ^{2+1} for all 1 < p < 4/3, by Corollary 1.3 of the source and Lai's theorem on Sph(p, 2) (proof checked twice); part (a) for d = 2 was known. A new unrefereed claim of part (a) in all dimensions is named on the sheet and not counted. Counts unchanged.
- 2026-12-21 22:32 PT — **N160: d = 2 solved in the literature (STILL OPEN → PARTIALLY SOLVED, red disk).** The convolution inequality for spherical measures, Hypothesis Sph(p, d) of Heo, Nazarov and Seeger, holds in the plane exactly for 1 ≤ p < 4/3, as conjectured (same preprint of Lai, (13.1); proof checked twice). Open: d = 3 and part of the range for d ≥ 4. Counts unchanged.
- 2026-12-21 22:46 PT — **N205: status sentences updated after N206** (stays solved, green). The case p = 1 is settled in the literature; the better lower bound of N207 is quoted. Paper `poincare-cube-lp` is now version 2.1 (status sentences and references only).
- 2026-12-21 22:46 PT — **N207: better lower bound for 1 < p < 4/3 by a corollary** (stays partial, half disk). With the literature result for p = 1 (Tomar; Han–Wang; N206) the verified argument of the sheet gives c_p, T_p ≥ (2/π)^((4−3p)/2) in place of (2/π)^(4−3p); so both constants tend to √(2/π) as p → 1. Derived by two readers, not audited separately. Paper `cube-poincare-duality` is now version 1.1 (two status sentences).
- 2026-12-21 22:32 PT — **N219: d = 2 solved in the literature (STILL OPEN → PARTIALLY SOLVED, red disk).** The endpoint of local smoothing for the wave equation in the plane holds for all 4 < p < ∞: Lai's inequality for circular measures (proof checked twice) with the summation argument of Heo, Nazarov and Seeger. Open: d = 3 and part of the range for d ≥ 4. Counts unchanged.
- 2026-12-21 22:50 PT — **N134: the missing lemma holds for low coefficients with arithmetic structure, the lacunary pattern included (half disk unchanged).** The question whether the factor log(ab) in Nazarov's semi-one-sided uniqueness theorem can be removed had been reduced to a lemma on H² functions h with few coefficients below a position N that are small on a set F with |F| ≥ 1/2. If the distances k₁ < … < k_n of these coefficients from N are such that gcd(k_{j+1}, …, k_n) never divides k_j, then |ĥ(N)| ≤ 4n^{1/8}ρ^{1/64} for every such F. In the reduction, sets F with |F| ≥ 1 − δ for one fixed δ suffice.
  Hostile audit (fixes in credits and wording) and two blind reconstructions of level 1, all VALID. The theorem for all |F| ≥ 1/2 was found in the audit and then reconstructed independently. The translation argument for the spectrum {−2ⁿ} ∪ ℤ₊ is due to Kozma and Olevskii (2013), who also quote a related question that Nazarov considered in the early 1990s; both are now on the sheet.
  Open: the question itself (no new case follows) and the lemma for patterns such as k_j = ⌊θ^j⌋. Counts unchanged. `targets/semi-one-sided-2/AUDIT.md`.
- 2026-12-21 22:50 PT — **N096, N088: a conditional lower bound for the variance of the number of nodal components (disks unchanged; no new unconditional bound).** Let D_n(s) be the change of the mean number of components when the zonal harmonic sP_n(⟨·,e⟩) is added to the random spherical harmonic f_n. Then Var N(f_n) ≥ n²D_n(s)²/(C s⁸e^{s²} log n). So the lower half Var N(f_n) ≥ n^{2−o(1)} of the conjecture of Bogomolny and Schmit would follow from a weak lower bound for |D_n(s)|, and |D_n(s)| ≥ c log n for a fixed s would disprove the exact order n². Neither condition is known.
  Hostile audit and blind reconstruction of level 1: VALID as an inequality with a conditional consequence. Both ingredients are known (Chapman–Robbins inequality for orbits: Abbe, Pereira and Singer 2018; vanishing of the chaoses of order 1 and 2: Gass, Marinucci, Peccati, Pistolato and Stecconi 2025); the combination is new as far as we can tell.
  Remark with proof on N096, short remark on N088. Counts unchanged. `targets/nodal-variance-lower/AUDIT.md`.
- 2026-12-21 22:51 PT — **N188, second part: both checks passed** (status and counts unchanged). Blind reconstruction of level 1 (22:38 PT) VALID without correction: general exact relations (commensurable ratios: one scaling at which the L^q dimension of the convolution drops for every q > 1 and all weights), and planar self-similar measures, which answer a question of Shmerkin's 2015 survey in the negative for every q > 1; the blind reader's sharper planar bound log(2^q − 1)/(2(q − 1) log(1/λ)) was confirmed by a second reader. All of this is on the sheet, where no statement has one check only any more. `targets/correlation-dimension-nonhomogeneous/AUDIT.md`.
- 2026-12-21 23:20 PT — **N019: solved in the form of the precise restatement (the source fixes no notion of bump).** Nazarov, Reznikov, Treil and Volberg asked how one can bump general measures in the two-weight A_2 condition. Answer: by a logarithm of the averages. For arbitrary measures, sup_Q ⟨μ⟩_Q⟨ν⟩_Q(1 + |log⟨μ⟩_Q| + |log⟨ν⟩_Q|)^(1+ε) < ∞ with ⟨μ⟩_Q = μ(Q)/|Q| and one ε > 0 implies that T_μ: L²(μ) → L²(ν) is bounded for every Calderón–Zygmund operator; this is false for ε = 0. A second condition also contains the Orlicz bumps of the source.
  Hostile audit (fixes in credits and wording only) and two blind reconstructions of level 1, all VALID. The result is a short combination of published theorems: the bumps are due to Rahm–Spencer, Lerner, Rahm and K. Li, for sparse operators or for densities; new as far as we can tell are only the statements for T_μ and singular measures.
  Literature status UNCLEAR → PARTIALLY SOLVED. No paper. `targets/bumps-for-measures/AUDIT.md`.
- 2026-12-21 23:02 PT — **N080: solved (green).** The sharp exponent in the distributional inequality of Nazarov, Nishry and Sodin for Rademacher Fourier series is κ* = 2, and it is attained: ∫_Q|f|² ≤ exp(C log²(2/μ(E)))∫_E|f − b|² for all f, all sets E of positive measure and all random constants with ‖b‖_∞ < ‖f‖₂/20 (the source has log⁶; the project had log³ up to a double logarithm). Hence ∫_Q|log|f||^p ≤ (Cp)^{2p}; both bounds are sharp up to the constant.
  Two complete independent proofs. The first claim (exponent 2 with a double logarithm) passed its hostile audit; the auditor removed the double logarithm by allowing 2n + 1 instead of n frequencies in the approximate spectrum, and this proof passed its own hostile audit. The blind reconstructor (level 1) found the same final statement independently, with random shifts and a sampling inequality.
  The theorem answers the question of the sheet completely, and also an open problem in A. Nishry's thesis (arXiv:1310.7542, Section 6). Open: the variant after discarding an event of small probability; the bilinear bound for twisted product sets. The paper `rademacher-exponent` (version 4) is outdated in its statements of openness; list for the writer of the new paper: `/tmp/coord/outdated_N080.md`. Counts: solved here +1, partial −1. `targets/rademacher-exponent-2/AUDIT.md`.
- 2026-12-21 23:08 PT — **N064: the exponent is settled (stays partial, half disk).** For the length ℓ_z of the gradient curve from a point z to the zero of the Gaussian entire function at which it ends, P(ℓ_z > R) = exp(−R^(3/2+o(1))); precisely, −log P(ℓ_z > R) lies between c·R^(3/2)/log R (new) and 26·R^(3/2)·(log R)^(1/4) (second pass). This answers Question 12.2 of Nazarov, Sodin and Volberg up to a power of the logarithm. Before: between 4R and R^(3/2+o(1)).
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID by a different proof (thin strips where the gradient is small, instead of the curve of slowest points on level lines).
  Open: the power of log R. Paper `gradient-curve-tail` (version 2) still gives the lower bound 4R − 4 log R − C and calls the exponent a heuristic. Counts unchanged. `targets/gradient-curve-tail-3/AUDIT.md`.
- 2026-12-21 22:51 PT — **N078: the limit at t = cr³ exists (stays partial, half disk).** For every continuous compactly supported h ≠ 0 and every fixed c > 0 (for h ≤ 0: every c for which the event is possible), r⁻⁴ log P{r·n̄(r,h) > cr³} converges to −J(c), where n̄(r,h) is the centred sum of h(a/r) over the zeros a of the Gaussian entire function and J(c) is the infimum of a convex variational problem of obstacle type. This was one of the two open points of the sheet; with the earlier passes the first-order asymptotics are known in all three regimes with t/r → ∞.
  Hostile audit VALID with one repaired step (the competitor for h ≤ 0) and more credits; blind reconstruction of level 1 VALID. Both readers also proved the probabilistic step directly from the joint density of the zeros, so the result does not depend on the large deviation principle quoted from an unpublished thesis chapter. New as far as we can tell, by known tools.
  Open: the exact rate function for t ≍ r. Counts unchanged. `targets/gef-linear-statistics-2/AUDIT.md`.
- 2026-12-21 22:46 PT — **N092: reading (ii) has a negative answer for an open cone of small smooth potentials (half disk unchanged).** Nazarov and Sodin found it tempting to expect that the number of nodal components of random spherical harmonics also describes the eigenfunctions of the Laplacian for a generic metric close to the round one, and named −Δ + V with a small potential V as an equally hard variant. For a non-empty C²-open set of V, invariant under multiplication by t > 0, a positive proportion of the eigenfunctions of −Δ + V have at most (2a/3)λ_j nodal components, so N(φ_j) = (a + o(1))λ_j fails along every subsequence of density one.
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID by a different proof. The mechanism (two plane waves with different amplitudes have no closed nodal line) is due to Kurlberg and Wigman; its use for individual eigenfunctions is new as far as we can tell. Later texts of Sodin (2016, 2020) show that individual eigenfunctions are meant.
  Open: metrics; the version "at least some portion of them" of 2020. In its two checks, not on the sheet: a stronger theorem for all but a δ-portion of the eigenfunctions. Counts unchanged. `targets/nodal-count-small-potentials/AUDIT.md`.
- 2026-12-21 23:05 PT — **N193: the 4-regular tree has a proper 3-colouring that is a factor of i.i.d. labels; the 6-regular tree needs exactly 4 colours (partial; new half disk).** Lyons and Nazarov asked for the least number χ_IID(T_d) of colours of such colourings of the d-regular tree. Now χ_IID(T_4) = 3, χ_IID(T_6) = 4 and χ_IID(T_5) ∈ {3, 4}. So the Bernoulli shift of the free group F₂ has measurable chromatic number 3; this answers Problem 4.1 of Thornton (2024) and Problem 1.1 of the AIM list "Descriptive graph theory" ("It is either 3 or 4").
  Hostile audit (fixes in credits and wording, one missing sentence) and blind reconstruction of level 1, both VALID. The blind reader found a shorter proof: all vertices are treated in one uniformly random order, and the condition is a polynomial inequality that can be checked by hand (1 − 12x² + 20x³ > 0 for d = 4). The lower bounds are known in substance (Molloy–Reed; Aronesty, December 2026); the exact colourings are new as far as we can tell.
  Open: the value for d = 5 and the exact values for d ≥ 7. Upper bounds for 7 ≤ d ≤ 13 are in their check. Counts: one more partial result. `targets/fiid-three-colouring/AUDIT.md`.
- 2026-12-21 22:29 PT — **N181: the explicit example on the sheet (Theorem 4, one scalar parabolic equation on the circle) passed a second, independent check** (22:27 PT; no fix; status and counts unchanged). The reader saw only `explicit_example.md` and also proved that the solution has no zeros before the time of extinction. `targets/smooth-backward-nonuniqueness/audit_explicit_example.md`.
- 2026-12-21 23:22 PT — **N016: remark on the heat flow verified; status unchanged (yellow).** Hostile audit of the first proof: VALID WITH FIXES (presentation only). Blind reconstruction: VALID by a different proof with a stronger conclusion (one explicit Lipschitz f for all p ≠ 2; the integral of Burkholder's function is 0 at t = 0, of one sign for every t > 0, and tends to 0). Audit of the second proof: VALID.
  The sheet now has the stronger statement with a complete proof of one page. So the sharp inequality cannot be proved by monotonicity along the heat flow, the method used by Bruno–Pasqualotto (August 2026) for quartic functions. Records: `targets/burkholder-heat-flow/AUDIT.md`. Counts unchanged.
- 2026-12-21 23:31 PT — **N046: solved in the literature (yellow).** The David–Semmes problem in codimension > 1 has a positive answer: for 2 ≤ n ≤ d − 2, an n-AD-regular measure on ℝ^d with L²-bounded n-Riesz transform is uniformly n-rectifiable. *Riesz transforms and uniform rectifiability in higher codimension*, DOI 10.83295/x64v-efgw (preprint of September 2026, no human author named), Theorem 1.3; the complete proof was read by two readers, no gap.
  The new step: near a flat place the normal part of the Riesz kernel is linear in the height over the plane, so testing with the height gives a positive energy, and flatness passes to smaller scales without a maximum principle.
  Consequences noted on the sheets: N050 (sets of finite ℋⁿ measure) stays open but is reduced to sets of vanishing lower density; in N051 and N052, reflectionless AD-regular measures that are flat at infinity are flat; in N037 the criterion holds for AD-regular measures. Counts: solved in the literature +1, unclear −1.
- 2026-12-21 23:33 PT — **N086: Yau's upper bound for nodal sets is settled in the literature (yellow): true on closed smooth surfaces, false for smooth metrics in every dimension n ≥ 3.** Three preprints without named human authors (public since 6 October 2026; automated assistance disclosed by the authors); every proof was read line by line by two readers, no gap. On surfaces the mean doubling exponent at the wavelength scale is bounded, as asked for by Nazarov, Polterovich and Sodin, with a constant that has to depend on the metric.
  For n ≥ 3 the counterexamples include metrics on S³ arbitrarily close to the round one; for n ≥ 5 even λ^{1/2+ε₀} is exceeded. By-product: a repair of one step in the printed proof of Roy-Fortin's local length bound (2015), and a second proof of this bound.
  Open for smooth metrics, n ≥ 3: the optimal power of λ, Gevrey metrics, generic metrics. `catalog/recheck/deep_check_N086_A.md`, `catalog/recheck/deep_check_N086_B2.md`, `catalog/recheck/deep_check_N086_B3.md`.
- 2026-12-21 23:30 PT — **N106: solved in the literature (yellow).** Mahler's conjecture for symmetric convex bodies (1939) is true in every dimension: |K||K°| ≥ 4ⁿ/n!, with equality exactly for linear images of Hanner polytopes. Manuscript without named human authors of 22 September 2026 (DOI 10.83295/35f2-3xu3), Theorem 1.1; the complete proof was read by two readers, no gap.
  The proof is short: a conformal map of the disc onto a convex lens whose boundary points have uniformly distributed height, the classical lower bound for the volume of an analytic set at a multiple point, and simplices inside the polar body. The first report has a second derivation of the inequality; the second one tests it to high precision near the square and searches for counterexamples (none). Not settled by it: bodies without symmetry (claimed for all n, not checked here) and explicit stability constants. Counts: solved in the literature +1, open −1.
- 2026-12-21 23:32 PT — **N197: UNCLEAR → PARTIALLY SOLVED (red disk).** For every d ≥ 3 the limiting independence ratio of random d-regular graphs is given by an exact variational formula: Coja-Oghlan–Perkins (Comm. Math. Phys. 2019, refereed), Corollary 1.5; two readers checked the match with the question and the deduction. No numerical value for any d is known from it.
  Open: the value for 3 ≤ d < d_0, in particular for d = 3 (between 0.4361 and 0.45078521), and the hierarchical form of the formula (claimed in an unrefereed preprint, not checked). Counts: unclear −1, partially solved in the literature +1.
- 2026-12-21 23:32 PT — **N203: polynomially many traces do not suffice for trace reconstruction (answered in the literature; red disk, status word unchanged).** For every fixed deletion probability q ∈ (0,1) and every c < 1/(4 log 2), at least n^{c log log n} traces are needed for large n: manuscript without named human authors of 24 September, Theorem 1.1. In the other direction exp((1−q)^{−7/3}(log₂ n)^C) traces suffice: Burudgunte–Valiant–Wang, arXiv:2607.04073 (preprint of July), Theorem 43. Both proofs were read completely by two readers, no gap (routine additions to the second one).
  Open: the order of growth of log T(n), between a multiple of (log n)(log log n) and a power of log n. A better upper bound from the same family of three manuscripts has had one reading only and is not counted. Counts unchanged.
- 2026-12-21 23:27 PT — **N193: an explicit upper bound for all degrees (status and counts unchanged).** The d-regular tree has a factor-of-i.i.d. proper colouring with k ≥ 3 colours whenever d ≤ 1 + k ln k. So χ_IID(T_d) ∈ {4, 5} for 7 ≤ d ≤ 9 and, with a separate certificate for d = 13, χ_IID(T_d) ∈ {5, 6} for 10 ≤ d ≤ 13. A necessary condition for k colours is k ln k > d/2.
  Two independent proofs and a second check of the certificates (`targets/fiid-three-colouring/audit_extension_B.md`, `AUDIT.md`). The asymptotic form of the bound is Bernshteyn's theorem, and it is optimal by Rahman and Virág. The paper `paper/fiid-three-colouring` contains a short proof.
- 2026-12-21 23:33 PT — **N023: addition on other convex bodies (stays green).** For n ≥ 3 and every centrally symmetric convex body K let p₀(K) be the supremum of the exponents for which Lerner's inequality holds, and q₀(K) the infimum of the exponents with nonzero fixed points of M₀ in L^p. Then the inequality holds if and only if p < p₀(K), and 1 + (2/n)q₀(K) ≤ p₀(K) ≤ q₀(K). So for the cube and the cross-polytope the range is strictly larger than for balls. For the cylinder B^{n−1}×[−1,1], n ≥ 20000, p₀(K) ≤ (n−1)/(n−3) < q₀(K): there are no fixed points on an interval of exponents, but the inequality fails. Hostile audit VALID, blind reconstruction of level 1 VALID.
  Corrections: for n = 2 a constant independent of K follows from Zbarsky's theorem by compactness, so it is no longer called new; credits to Fiorenza, Koosis, Wang–Yan and to lower bounds for other maximal operators; the poster is undated. Counts do not change. `targets/centered-lerner-inequality/AUDIT.md`.
- 2026-12-21 23:33 PT — **N188: paper `correlation-dimension-nonhomogeneous` final** (17 pp.; non-homogeneous self-similar measures for which the correlation and L^q dimensions of the convolution are smaller than expected, also for normalized Hausdorff measures and if all quotients of logarithms of the ratios are irrational; exact relations in general; planar projections with the closed-form bound log(2^q−1)/(2(q−1)log(1/λ)), exact for q = 2, λ ≤ 1/40 and almost every rotation angle; both paper audits: ACCEPT WITH FIXES, all fixes applied). Still open: systems without exact relations between the ratios. Sheet N188: stronger form of the planar statement, link to the paper.
- 2026-12-21 23:40 PT — **N023: paper `centered-lerner-inequality` final** (13 pp.; Lerner's inequality for the centered maximal function of every symmetric convex body for n ≥ 3 and 1 < p < n/(n−2), and for n ≤ 2 and all p, with a constant independent of the body; sharp for balls; for general bodies the inequality holds beyond n/(n−2) if and only if there are no fixed points slightly beyond n/(n−2); products, and cylinders in high dimension without fixed points for which the inequality fails; both paper audits: ACCEPT WITH FIXES, all fixes applied). Added after the paper audits and read only by the writer: Remark 8.4 (failure at p = n/(n−2) if p₀(K) = n/(n−2), and a mean value criterion for this case); the statements passed both checks of the target. Sheet N023: link to the paper.
- 2026-12-21 23:43 PT — **N180: paper `bounded-not-h1` final** (17 pages; small bounded solutions of (Ax)′ = −x + 𝒢(x) outside the H¹ stable manifold exist exactly if the positive part of A has non-closed range, the manifold in H^s for 1/2 < s < 1, no full stable manifold in general; both paper audits: ACCEPT WITH FIXES, all fixes applied). New since the draft: Proposition 6.1, the parameter κ fails for s close to 1/2 if D𝒢(0) ≠ 0 (two independent proofs). Sheet N180: credits, the new proposition, link to the paper.
- 2026-12-21 23:37 PT — **N147: solved in the precise form of the sheet (half disk → green).** Borichev, Nazarov and Sodin suggested to ask their question on sublevel sets of logarithmic potentials also for the unit disc, "with capacity instead of linear measure". Let u be a logarithmic potential of mass at most 1, minus a constant, with u ≤ 0 on the disc and u ≤ −δ on E. Then cap{u ≤ −cδ} ≥ k (cap E)^c min{1, δ/log(1/cap E)}^(1−c) for all c in (0,1) and all δ > 0, with an absolute constant k; so the bound (cap E)^(c+ε) holds for δ ≥ δ₀ and small cap E. The exact order of the best bound is determined up to a factor that depends only on c. The ideal bound (cap E)^c fails even up to constants.
  Hostile audit VALID (fixes in wording and credits only), blind reconstruction of level 1 VALID with a different proof of the main step. A complete proof (about one page, classical tools) is on the sheet. New as far as we can tell.
  Open: the best constants. The earlier paper `disc-capacity` calls this question open (update prepared; two of its sentences are false, see AUDIT.md), and `sublevel-logarithmic-potentials` asks for the disc version. Counts: solved here +1, partial −1. `targets/disc-capacity-2/AUDIT.md`.
- 2026-12-21 23:39 PT — **N199–N202: solved in the literature (yellow).** The Persistence Conjecture, the Extended Persistence and Extended Permanence Conjectures of Craciun–Nazarov–Pantea and the Global Attractor Conjecture (Horn 1974) are true. N199, N202: manuscript of 25 September 2026 without named human authors, Theorem 1.1. N200, N201 (endotactic networks, rates that vary between two positive constants, also real exponents): Mislan (17 October 2026), Theorem 2.2, and, with a second proof, Correia (13 December 2026), Theorem 1 and Proposition 6.1.
  All are preprints. The complete proofs were read line by line by two readers, no gap; no formalization was used. The sheet of N201 has a condensed complete proof, the sheet of N202 the complete deduction. Our own work on the planar case was stopped, since it is contained in these theorems. Counts: solved in the literature +4, open −4.
- 2026-12-21 23:43 PT — **N049: Hofmann's local Tb problem without a buffer, solved for d = 1 and d = 2, partial for d ≥ 3 (partial; new half disk).** Let every cube Q support test functions b¹_Q ∈ L^p, b²_Q ∈ L^q of mean one with T b¹_Q ∈ L^{q′} and T*b²_Q ∈ L^{p′} on Q itself. Then the singular integral operator T is bounded on L², for all 1 < p, q < ∞ if d = 1, 2, and for 1/p + 1/q ≤ d/(d − 1) if d ≥ 3. Hytönen and Nazarov (2020) needed the testing conditions on 2Q.
  Hostile audit (fixes in wording and credits only) and blind reconstruction of level 1, both VALID. The blind reader found the same range by a shorter proof, which is on the sheet: a cut-off that is constant where b_Q is concentrated makes the test functions buffered. The theorems of Hytönen and Nazarov are used as black boxes. New as far as we can tell; for d = 1 the gain is small.
  Open: d ≥ 3 and 1/p + 1/q > d/(d − 1). Counts: one more partial result. `targets/local-tb-unbuffered/AUDIT.md`.
- 2026-12-21 23:38 PT — **N215: the factorization formula with rates also holds for Brownian polymers in a Poisson environment (stays partial).** For d ≥ 3, in the whole L² region: L¹ error ≤ C(t−s)^{−(d−2)/(d+2)} + C(|y−x|/(t−s))^{(d−2)/d} for |y−x| ≤ t−s, so a polynomial rate for |y−x| ≤ (t−s)^σ, every σ < 1; with tilted limits the first term alone at every endpoint; failure along every ballistic ray. It is the second environment after white-in-time Gaussian noise, and the first one that is not Gaussian.
  Hostile audit VALID (fixes in scope and credits only), blind reconstruction of level 1 VALID with different tools. Without a rate the formula follows from a theorem of Vargas (2006), now on the sheet. The sheet has a complete proof of one page.
  Open: fields correlated in time, other non-Gaussian fields, weak disorder outside the L² region. Counts unchanged. `targets/polymer-factorization-poisson/AUDIT.md`.
- 2026-12-22 00:06 PT — **N017: two-weight bounds for singular integrals, p = 2 — the T1 theorem for the Riesz transforms is proved in a preprint, and it gives characterizations for further kernels (partial; new half disk).** Li, Shen, Volberg and Wick (arXiv:2612.32079, 19 December 2026, unrefereed) prove that for the vector of Riesz transforms and arbitrary measures the two tests on indicators of cubes are enough; the complete proof was read by two readers, no gap. From its Theorem 3.1 we get, conditionally: A₂ and tests characterize boundedness for every smooth kernel with |k(x,y)| ≥ c|x−y|^(−n) (tests on polynomials; for n = 1 on indicators of intervals, without the gradient ellipticity needed before), and for doubling measures and every smooth Stein elliptic kernel (tests on cubes; announced in 2023 by Alexis, Sawyer and Uriarte-Tuero and weakened by a corrigendum in 2024).
  Unconditional: A₂ is necessary for these kernels; it is not necessary if a homogeneous kernel vanishes in some direction (known in substance for one Riesz transform); for general smooth kernels all tests on polynomials together do not suffice without A₂. Hostile audit (fixes in credits and wording only) and blind reconstruction of level 1, both VALID.
  Open: p ≠ 2; tests on indicators for elliptic kernels other than the Riesz vector in ℝⁿ, n ≥ 2; one Riesz transform with arbitrary measures; an analogue of the Cotlar–Sadosky criterion. Counts: one more partial result; literature status unchanged. `targets/two-weight-t1-corollaries/AUDIT.md`.
- 2026-12-22 00:01 PT — **N020 and N021: the one-sided (separated) bump conjecture is proved for all Φ (two problems, full).** Nazarov, Reznikov and Volberg (2013) asked whether the two conditions sup ‖u‖_{Φ,Q}⟨v⟩_Q < ∞ and sup ⟨u⟩_Q‖v‖_{Φ,Q} < ∞ imply ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)} for every Calderón–Zygmund operator T whenever ∫^∞ dt/Φ(t) < ∞, and whether the additional ε-condition of their Theorem 3.1 can be removed; they suspected that both answers are no. Both answers are yes, without any regularity of Φ, for all 1 < p < ∞ (two Young functions), and one of the two conditions alone gives the weak type (p,p) bound.
  The theorem belongs to Y. Zhou (arXiv:2610.35949v2, November 2026, unrefereed), who proves it for a class of doubling Φ and outlines the rest. New here as far as we can tell: the first complete proof for all Φ and p, and the weak type bound. Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID with a second, shorter proof; that proof (about a page and a half) is on the sheet N020.
  Literature status UNCLEAR → PARTIALLY SOLVED for both. Counts: solved here +2, unclear −2. A paper is being written (`paper/separated-bumps/`). `targets/separated-bumps/AUDIT.md`.
- 2026-12-22 00:03 PT — **N051, N052(b): AD-regular reflectionless measures of codimension one are flat (both stay partial).** Jaye and Nazarov asked whether every n-AD-regular measure μ on ℝ^d that is reflectionless for the n-Riesz transform is c·ℋⁿ on an n-plane; this was known for n = 1. It is now proved for n = d − 1 and every d ≥ 3, without assuming a bound on L²(μ). For every n the same holds if one blow-down of μ is close to an n-plane.
  Hostile audit VALID (fixes in wording and credits only), blind reconstruction of level 1 VALID with own proofs. Main step: where the slope of the potential u of μ is almost maximal, u stays close to c + m|x·e − a| at all larger scales, by the maximum principle for |∇h|², where u = c + |h| and h is harmonic. No theorem on uniform rectifiability is used. New for d ≥ 3 as far as we can tell; it also gives another proof of the theorem of Nazarov, Tolsa and Volberg. The improvement of flatness is also in the preprint on N046.
  The solution of N046 does not settle the rest: it gives uniform rectifiability of these measures, not flatness, and the implication is known only in the other direction (now stated on both sheets). Open: 2 ≤ n ≤ d − 2 without a nearly flat blow-down; measures without a lower mass bound; N052(a). Counts unchanged. `targets/constant-potential-flat/AUDIT.md`.
- 2026-12-21 23:56 PT — **N076: the exact constant is now known for every α in [1/2, 2] except α = 1 (stays partial, half disk).** For the number n(r) of zeros of the Gaussian entire function in the disc of radius r, both log P{n(r) − r² > δr^α} and log P{n(r) − r² < −δr^α} are −((2/3)δ³ + o(1)) r^(3α−2) for all 1 < α < 2 and δ > 0. New as far as we can tell for 1 < α ≤ 4/3, where Ghosh and Nishry had called the result plausible; for 4/3 < α < 2 the constant is theirs.
  For α = 2 the limit is −Z_(1+δ) for every δ > 0 (for large r an excess of zeros is more likely than a deficiency of the same size); this is contained in Ghosh–Nishry 2019, so nothing new is claimed there. The method works for all deviations t with t/(r√(log r)) → ∞ and t = O(r²).
  Hostile audit VALID (fixes in credits, wording and one simplification), blind reconstruction of level 1 VALID without corrections; complete proof of one page on the sheet. Corrections on the sheet: the tail version at α = 2 was in print; at α = 1 the rate function of the Ginibre ensemble is explicit.
  Open: α = 1. Paper `jlm-constants` (range 1/2 < α < 1) says that the cases α > 1 are open. Counts unchanged. `targets/jlm-constants-2/AUDIT.md`.
- 2026-12-22 00:01 PT — **N196: the question of Lyons and Nazarov on factor-of-i.i.d. perfect matchings is solved (half disk → green).** A Cayley graph of an infinite finitely generated group Γ has an FIID perfect matching if and only if Γ is not ℤ ⋉ Δ with Δ finite of odd order; the generating set does not matter. So every Cayley graph of every one-ended group has one (Question 1.5 of Bowen, Kun and Sabok), and ℤ is not the only exception. The new case is that of non-bipartite Cayley graphs of amenable groups, e.g. BS(1,2) and lamplighter groups; it follows from a theorem on all hyperfinite one-ended graphings that are transitive and not bipartite, whatever their growth.
  Hostile audit VALID (references and wording only), blind reconstruction of level 1 VALID with a different construction in the main step (sparse joins of the unmatched points); both checks also contain their own short proofs for two-ended groups. For subexponential growth there is a second, local proof (`targets/fiid-matching-subexponential`, both checks VALID). New as far as we can tell; non-amenable groups are due to Csóka and Lippner, bipartite graphs to Bowen, Kun and Sabok, abelian groups to Weilacher. The sheet was rewritten (8 pages instead of 12); the earlier results on Borel matchings stay, shortened.
  Open: Borel perfect matchings at every point for one-ended amenable groups in general. Counts: solved here +1, partial −1. `targets/fiid-matching-exponential/AUDIT.md`.
- 2026-12-22 00:01 PT — **N214: for small coupling and Gaussian forcing that is white in time and of finite range in space, the conjecture "one force, one solution" is proved in full (stays partial, because other forcings are open).** d ≥ 3; almost surely, for all average velocities b at once and for every fixed realization of the noise, there is exactly one global solution up to constants, also among solutions that anticipate the noise; every positive global solution of the stochastic heat equation is a unique mixture of these (a Martin–Widder representation in a random environment). Data b·x + Ψ, Ψ sublinear, given at time −T are attracted almost surely as T → ∞; as t → ∞ in probability, and almost surely if |Ψ| ≤ A(1+|x|)^σ, σ < 1, β small depending on σ. Exactly one one-sided infinite polymer for every end point and velocity.
  Hostile audit VALID (no error in a proof; six fixes in the surrounding text), blind reconstruction of level 1 VALID with a partly different proof (reverse hypercontractivity for negative moments). New as far as we can tell. Method: factorization of partition functions in L^p by hypercontractivity, a union bound over all parameters, then a deterministic argument for each realization.
  Open: forcing correlated in time or not Gaussian; larger coupling for a fixed realization (two further reports, `constructor_A2.md` on the whole L² region and `constructor_A3.md` on the whole weak-disorder phase, are not checked yet); ℤ^d with b ≠ 0. Counts unchanged. `targets/polymer-uniqueness-weak-disorder/AUDIT.md`.
- 2026-12-21 23:59 PT — **N218: the conjecture of Amir, Nazarov and Peres on asynchronous ℓ^p-relaxation with boundary values, solved: true.** For every p > 2 (and p = 2) the expected time to come ε-close in the maximum norm to the p-harmonic extension is at most C_p n^{β_p} log(1/ε), β_p = max{3, 2p/(p−1)}, for all graphs with n inner vertices, all boundary sets and data, 0 < ε ≤ 1/2; the order is attained jointly in n and ε. For 1 < p < 2 the worst-case order is n^{2p/(p−1)} ε^{−(2−p)/(p−1)}. Also: the exact order n(t_B + log n) for every graph at p = 2 and fixed ε, the same bounds for cyclic order, consensus without the factor log n.
  Hostile audit VALID (one missing range of ε and wording), blind reconstruction of level 1 VALID with other proofs. The sheet has a condensed complete proof for p ≥ 2 that combines the two. Known before (Gan–Peres–Zuo, unrefereed): log(n/ε) with n the number of all vertices, and the order for p < 2. New as far as we can tell.
  Open: bounds in terms of the given graph for p ≠ 2. The earlier paper `lp-boundary` calls the conjecture open (list of outdated sentences in the recorder's report). Counts: solved here +1, partial −1. `targets/p-harmonic-relaxation-2/AUDIT.md`.
- 2026-12-21 23:51 PT — **N223: quasi-periodic halos (stays partial).** If F is a Lipschitz function on the plane with compact support, 0 ≤ F ≤ 1, F = 1 on a disc, and θ is a Diophantine vector, then the sets of lattice points k with {k·θ} < F(k/N) have Lebesgue constants ≥ c (log N)², the order of Nazarov's conjecture; c depends only on the Diophantine exponent. No concavity is needed; no fixed set W is settled, and for θ = 0 the statement would be the conjecture for all bounded open sets.
  Hostile audit VALID (credits and wording corrected: part of the first proof is Ohrysko's method for Kahane's conjecture), blind reconstruction of level 1 VALID with a different, elementary proof, which is on the sheet (McGehee–Pigno–Smith across suitable lattice lines and on each line). Counts unchanged. `targets/quasiperiodic-halos/AUDIT.md`.
  Lead, not checked: `targets/quasiperiodic-halos/lead_level_sets.md` (the conjecture for almost every superlevel set of a Hölder function, in every dimension).
- 2026-12-22 00:20 PT — **N068: Question 12.5 of Nazarov, Sodin and Volberg is answered: yes, the skeleton of the gradient flow obeys a topological restriction almost surely (half disk → green).** The boundaries of the basins of the zeros of the Gaussian entire function form a plane graph with the local maxima of log|f| − |z|²/2 as vertices. Almost surely every vertex has degree at least two. So a finite set of basins with a vertex of degree one never occurs, for example a loop with a pendant edge inside, although no elementary reason excludes it. The source does not define "finite part"; the answer is for finite sets of basins with the graph of their boundaries. If one forgets which faces are basins, there is no restriction: every finite plane multigraph occurs.
  The reason is a theorem of independent interest: on a simply connected plane domain of finite area the solution of ΔV = −2 with zero normal derivative and one point sink on the boundary has no critical point (short proof: a sum of squares in the coefficients of the conformal map). Also new: isthmuses occur, which refutes one half of Conjecture 1.10 of the paper `skeleton-topology`; vertices of degree exactly two occur.
  Hostile audit VALID (fixes in the reading, credits and wording), blind reconstruction of level 1 VALID with own proofs; complete proofs of these results are on the sheet, a sketch for the version without faces. New as far as we can tell.
  Open: a complete description of the configurations that occur. The earlier paper needs a new version (list of sentences in AUDIT.md). Counts: solved here +1, partial −1. `targets/skeleton-topology-2/AUDIT.md`.
- 2026-12-22 00:13 PT — **N158: solved in the literature (yellow).** Sogge's local smoothing conjecture (1991) for the Euclidean wave equation is true in every dimension d ≥ 2: ‖e^{it√−Δ}f‖_{L^q(ℝ^d×[1,2])} ≤ C‖f‖_{L^q_α} for every q > 2d/(d−1) and every α > d(1/2 − 1/q) − 1/2. *Local smoothing for the Euclidean wave equation*, manuscript without named human authors of 25 October 2026 (not refereed; automated generation disclosed by the authors), Theorem 1.1; the complete proof was read line by line by two readers, no gap.
  The proof builds from the wave a positive tensor with divergence-free columns, solves a quaternionic Monge–Ampère equation on fibres over ℝ³ and shows that an energy is superharmonic up to an exponentially small flux; two logarithms are lost at the critical exponent. The first report contains a self-contained version of the proof, the second one a short completion of the only citation that is used in a local form, and tests of the key identities in dimensions 2 and 3.
  Not covered: the endpoint (N219). Results for d ≥ 3 on N157, N159, N160 and N219 that are relative to this theorem now rest on a manuscript that was checked twice. Counts: solved in the literature +1, unclear −1. `catalog/recheck/second_check_N158.md`, `catalog/recheck/deep_check_N158_B.md`.
- 2026-12-22 00:09 PT — **N037: necessary and sufficient conditions for the m-dimensional Riesz transform in ℝⁿ, with β-numbers and of Menger curvature type, for all 1 < m < n if n ≤ 11, and in every dimension for min(m,n−m) ≤ 3 (red → half).** Open: necessity of the β-number condition for the other pairs, measures that are not AD-regular.
- 2026-12-22 00:09 PT — **N041: the Mateu–Prat–Verdera conjecture proved for all non-integer s if d ≤ 11, and in every dimension for min(s,d−s) ≤ 3 (half; before: Cantor-type sets only).** Exact range for d ≥ 12: min(s,d−s) ≤ s_d, s_12 = 5.35…, s_d → 3. The L² norm of the s-Riesz transform of a measure is a sum of non-negative square functions, by an exact identity. All seven formulations, measure and capacity form.
  Open: d ≥ 12, s_d < s < d−s_d (work in `riesz-square-function-all-pairs`). Hostile audit, blind reconstruction and third reading positive: `targets/riesz-square-function/AUDIT.md`. The older Cantor-type result stays on the sheet, shortened.
- 2026-12-22 00:09 PT — **N045: for non-integer s no nonzero s-dimensional measure has a bounded s-Riesz transform, if d ≤ 11, and in every dimension for min(s,d−s) ≤ 3 (half).** Same range and proof as N041; both forms of the question.
- 2026-12-22 00:09 PT — **N050: sets of finite ℋⁿ measure with bounded n-Riesz transform are n-rectifiable, for all 1 < n < d−1 if d ≤ 11, and in every dimension for min(n,d−n) ≤ 3 (red → half).** No assumption on the lower density. With the solution of N046 the open rest is: other pairs (first n = 6, d = 12), sets with vanishing lower density.
- 2026-12-22 00:09 PT — **N056: the Wolff energy bound follows already from the Riesz kernels, if d ≤ 11, and in every dimension for min(s,d−s) ≤ 3 (red → half).** Same range as N041.
- 2026-12-22 00:12 PT — **N162: Lebesgue constants of τ-Leja points on the disc grow polynomially for every τ; an explicit rate for every uniformly perfect plane set (partial result, N162 stays half).** For every compact K between a circle and its closed disc, every τ ∈ (0,1] and every starting point, Λ_n ≤ n^(C_τ) with an exponent that depends only on τ (before: τ = 1, with an exponent that depended on the start). For every compact K ⊂ ℂ with a Hölder continuous Green function, Λ_n ≤ exp(C√n log n), where only Λ_n^(1/n) → 1 was known, and ‖w_m‖_K ≤ (cap K)^m exp(C log² m).
  Hostile audit (two wording fixes, credits) and blind reconstruction, all VALID; new as far as we can tell. Open: polynomial growth for general uniformly perfect K ⊂ ℂ.
  The theorem for the disc answers Problem 10.4 and the second question of Problem 10.5 of `paper/leja-complex` (paper not changed yet). `targets/leja-complex-2/AUDIT.md`.
- 2026-12-22 00:10 PT — **N189: a computable pair of Cantor measures with absolutely continuous convolution (new partial result; the question itself stays open).** Nazarov, Peres and Shmerkin ask whether μ_a ∗ μ_b is absolutely continuous whenever d_a + d_b > 1 and log b/log a is irrational. Shmerkin (2014) proved this for all a outside a small set E, but no specific number outside E was known. An algorithm now computes such a number a* ∈ (0.4608, 0.4832); so μ_{a*} ∗ (μ_b ∘ S_λ^{−1}) has an L² density for every λ ≠ 0, for example with b = 1/3 or 1/4.
  Hostile audit VALID (fixes in credit and wording, one heuristic remark removed), blind reconstruction of level 1 VALID with a different and shorter algorithm and a proof without computer, which is on the sheet. The counting argument is due to Erdős and Kahane, the passage to a computable point to Schnorr; new as far as we can tell is only that a computable number lies outside E. The word is partial because the source asks about all pairs, not for an explicit pair.
  Open: all pairs of reciprocals of Pisot numbers, e.g. (1/4, 1/3), and any pair in closed form. One sentence added to N190 (status unchanged). Counts: one more partial result. `targets/cantor-convolution-explicit-pair/AUDIT.md`.
- 2026-12-22 00:14 PT — **N134: paper `semi-one-sided` final, version 3** (24 pp.; new: the lemma to which Nazarov's question was reduced holds for every small set of measure at least 1/2 when the low coefficients have the arithmetic structure of Theorem G, the lacunary pattern included; for the question it is enough to know the lemma for sets of measure close to 1, and the constant in the reduction is four times smaller; both paper audits: ACCEPT WITH FIXES, all fixes applied). The question itself stays open, and Theorem G gives no new case of it. Sheet N134: link to version 3. N096 and N088 do not refer to this paper. Counts unchanged.
- 2026-12-22 00:15 PT — **N051, N052: third reading of the second proof; the sheets now follow it.** The steps on which the classification of codimension-one reflectionless measures rests in `blind_reconstruction_A.md` (measures on a plane, decay of flatness, harmonic continuation across the support, flatness at all larger scales) were checked line by line: no gap, no change of any statement. The reader also wrote the hostile audit of the first proof.
  The second proof is shorter. Its end is written out on the sheet N051: |∇u|² is subharmonic outside a closed subset of the support of measure zero, so the strong maximum principle applies. `AUDIT.md` says in three lines how the two proofs differ. Status and counts unchanged.
- 2026-12-22 00:14 PT — **N062: the angular-mass inequality of Marshall and Smith holds without univalence (half disk → green).** For every ε in (0, π) there is δ(ε) > 0 such that every holomorphic f in the unit disc with f(0) = 0 has at least the part δ(ε) of ∫|f|dA in f⁻¹{|arg w| < ε} (question of Marshall–Smith 1999 and Nazarov–Sodin 2004; known for univalent f and for wide sectors). With |f|^p(1−|z|²)^β in place of |f| this holds if and only if p(2−2ε/π) < 2+β. Consequence: the conjecture of Ortel and Smith (1988), the arguments of an extremal dilatation that is not of the form k|φ|/φ with integrable holomorphic φ are dense in the circle.
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID with a different proof of the main step; a complete proof of about one page is on the sheet. Main step: a function without values in the sector is a power α = 2−2ε/π < 2 of a function with positive real part, so its mass cannot sit near the circle, and normal families with an average over all points and scales extend this to functions with small mass in the sector. New as far as we can tell; the failure half for p ≥ 1 was stated by Pérez-González and Ramos Fernández (2004), whose two questions of 2009 are answered.
  Open: the order of the best constant as ε → 0 (at most 24ε²). The earlier paper `bergman-angular-mass` calls the question open; its explicit constants for wide sectors stay. Counts: solved here +1, partial −1. `targets/bergman-angular-mass-2/AUDIT.md`.
- 2026-12-22 00:16 PT — **N151: solved (yes). The energy theorem of Beurling and Malliavin has a real-variable proof.** Mashreghi, Nazarov and Havin (2005) proved the Beurling–Malliavin multiplier theorem with the Hilbert transform only and wrote that they had not managed to do the same for the more general energy theorem (finite logarithmic integral and finite energy of Ω/x, no regularity). The new proof has the pattern of theirs: an explicit majorant Ω₁, a test for its Hilbert transform, the same formula for the function. The derivative of hΩ₁ is bounded from below only; the first pass had shown that a bound from above is impossible for some weights. It gives 1 ≤ p < ∞ and all regularized weights ω_ε, and the multiplier theorem for Lipschitz Ω as a corollary.
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID with different proofs of both steps (the one-sided condition applied to −log|f|; a monotone iteration for the majorant). Known before: one-sided majorants in potential-theoretic form (Koosis 1983; Makarov–Poltoratski 2010).
  The proof of the test is complete on the sheet, the rest in brief; full proofs in the target folder. The earlier paper `bm-energy-real-variable` calls the question open (the outdated sentences are listed in `AUDIT.md`). Counts: solved here +1, partial −1. `targets/beurling-malliavin-real-variable/AUDIT.md`.
- 2026-12-22 00:17 PT — **N169: solved in the literature (yellow).** The inviscid surface quasi-geostrophic equation has smooth periodic data whose solution becomes singular in finite time: L. Silvestre, preliminary version of 14 December 2026 (preprint, unrefereed), Theorem 1.1. The complete proof (56 pages) was read line by line by two readers, no gap; the public formalization was not needed. The datum is not explicit, and the place and the profile of the singularity are not determined.
  Compactly supported data on the plane are claimed in two further manuscripts (Xu; Wang), which are not checked. Consequence for N165: a second route to G_𝕋(M) → ∞, without a rate; the supercritical dissipative problem N164 stays open. Counts: solved in the literature +1, open −1.
- 2026-12-22 00:21 PT — **N092: paper `nodal-count-small-potentials` final** (18 pages; for every δ in (0, 1) there is an open cone of arbitrarily small smooth potentials on the round sphere for which at least a (1−δ)-portion of the eigenfunctions have at most δλ nodal domains, uniformly for tV with t in (0, T]; explicit potentials of degree four with a positive proportion; a criterion in terms of the means over great circles; both paper audits: ACCEPT WITH FIXES, all fixes applied). New since the draft: Remark 9.3 (the criterion never gives o(λ); proof by paper auditor 1, checked by the writer) and one corrected sentence in Remark 9.2. Still open: perturbations of the metric; whether a small portion of the eigenfunctions has about aλ nodal components; limsup N(φ_j) = ∞. Sheet N092: link to the paper. The sheet itself still states the weaker theorem (a positive proportion); the text prepared in `targets/nodal-count-small-potentials/sheet_wording_B.md` has not been applied, both checks of Theorem B are VALID.
- 2026-12-22 00:22 PT — **N187: solved in the form in which the source asks the question (partial → solved).** Nazarov, Oberlin and Thiele ask for a perturbation of the inner product of the span H of N exponentials with an orthonormal basis that is bounded independently of N. Yes, for every finite set of real frequencies, multiplicities allowed: there are an inner product between C^{-1}‖·‖²_{L²(I)} and C‖·‖²_{L²(3I)} and an orthonormal basis for it bounded by C on I, with one absolute constant C (existence, no explicit basis).
  Two theorems are behind it: N arbitrary frequencies can be cut into groups with sum of diameters at most CN/ε and two-sided L² control with an absolute constant (the cuts come from an obstacle problem for subharmonic functions); and every N-dimensional subspace of ℂ^n has an orthonormal basis with all coordinates at most CN^{-1/2}. For frequencies in k intervals of total length at most KN the inner product of L²(3I) works, in particular for two polynomial clusters of any sizes at any distance, the test case of the earlier paper. Hostile audits and blind reconstructions (levels 1 and 2) VALID; new as far as we can tell.
  Open: an inner product given by a weight for general frequency sets. The source does not mention weights, so the word is solved; the quotations are in `targets/flat-orthonormal-bases/AUDIT.md`. Counts: partial −1, solved +1.
- 2026-12-22 00:20 PT — **N010: operator measures that embed the vector Hardy space H²(H): an abstract characterization (new; partial).** For every positive operator measure μ on the disc, dim H ≤ ∞, the embedding ∫(dμ f, f) ≤ C‖f‖² for analytic f holds if and only if the averages (1−|z|²)^(−3)μ(D(z)) are dominated by Ψ′*Ψ′ for a bounded analytic operator function Ψ; if and only if the curvature inequality ∂∂̄φ ≥ (∂φ)*(∂φ) + c(1−|z|²)^(−3)μ(D(z)) has a bounded solution; if and only if all H-valued conformal martingales are embedded. The constants do not depend on dim H; for discrete measures the first condition holds with constant 1.
  Hostile audit VALID (credit, status and wording corrected: the necessity of the first condition is a short consequence of commutant lifting, close to a remark of Treil of 1989), blind reconstruction of level 1 VALID with an explicit Ψ. The sheet has a complete proof of about a page and a half. New as far as we can tell: the curvature criterion with an explicit solution, and the equivalence with conformal martingales.
  Why partial: the conditions ask for an auxiliary function, like the theorem of Nehari and Page, and give no test for μ. Open: a testable condition on μ, already for the Carleson measures of H² of the bidisc. Counts: partial +1, open −1. `targets/operator-carleson-curvature/AUDIT.md`.
- 2026-12-22 00:19 PT — **N066: exponential bound for the number of neighbouring basins (stays partial).** For the number N_z of neighbours of the basin of a point z, P(N_z ≥ N) ≤ C·exp(−c·N). Before: C·exp(−c·√N·(log N)^(3/2)). The lower bound exp(−½N² log N − 4N²) is unchanged, so Question 12.4 of Nazarov, Sodin and Volberg stays open; even the power of N in the exponent is not known.
  Same proof and same checks as N067(b): a connected set of gradient curves with many zeros has to cross many large cells, and each crossing is unlikely. The paper `basin-tails` still has the older upper bound. Counts unchanged. `targets/basin-counts-chains/AUDIT.md`.
- 2026-12-22 00:19 PT — **N067(b): the tail of the number of basins that meet at a local maximum has the exponent m^(1+o(1)) (stays partial).** For the number M of basins of the Gaussian entire function that meet at a typical local maximum of the potential, exp(−C·m·log m) ≤ P⁰(M ≥ m) ≤ C·exp(−c·m) for m ≥ 2. Before: exp(−C·m²) and C·exp(−c·√m·(log m)^(3/2)). Nazarov, Sodin and Volberg suggested to study this tail. For the lower bound one uses that all basins have area π: M is at least the area of the set of points that flow up to the maximum, divided by π.
  Hostile audit VALID (fixes in credits and wording only), blind reconstruction of level 1 VALID by a different proof (another function for the lower bound, another treatment of deep places).
  Open: the factor log m. Counts unchanged. `targets/basin-counts-chains/AUDIT.md`.
- 2026-12-22 00:20 PT — **N144 and N145: calculus of the Bang degree and its behaviour under real-analytic changes of variables, both solved in the natural reading (the source formulates directions, no statements).** N144: in regular classes log(1/‖fg‖) ≤ C(𝔫_f + 𝔫_g + 1) with the degree exactly as in the source; quotients in all classes closed under division; derivatives in both directions; linear combinations through the Wronskian. N145: the degree of f∘φ is always bounded in terms of that of f; a linear bound holds for algebra weights exactly if A(j)/j is bounded; for other weights both cases occur, for every φ.
  Hostile audit: all theorems valid; one alleged converse (Wronskian) was the same inequality rewritten and is deleted; credits added (Novikov–Yakovenko 1997, Rainer 2026). Blind reconstruction of level 1: all eleven theorems VALID with other proofs and two better constants, which are on the sheet.
  Open: quotients in classes not closed under division; for N145 a criterion for weights with oscillating A(j)/j. Counts: solved here +2, partial −2. N143: one sentence on Theorem B completed. `targets/bang-degree-2/AUDIT.md`.
- 2026-12-22 00:45 PT — **N064: solved.** For the length ℓ_z of the gradient curve from a point z to the zero of the Gaussian entire function at which it ends, P(ℓ_z > R) = exp(−Θ(R^(3/2)·(log R)^(1/4))). This answers Question 12.2 of Nazarov, Sodin and Volberg (2007) as printed. Before: −log P(ℓ_z > R) was between c·R^(3/2)/log R and 26·R^(3/2)·(log R)^(1/4).
  New is the upper bound for the probability, with two independent proofs. Where the curve is slow, f′/f is nearly a rational function of degree O(log R) in discs of radius √(log R); by complex dynamics (Fatou; Khavinson and Neumann, the theorem on gravitational lenses) the curve cannot pass often through such a disc. Both proofs passed the hostile audit, and each author checked the other proof: VALID, fixes of wording only. The second proof takes the place of the blind reconstruction.
  Not determined, and not asked: the constant. Paper `gradient-curve-tail` (version 2.1) still has weaker upper bounds for the probability. Counts: solved here +1, partial results −1. `targets/gradient-curve-tail-3/AUDIT.md`.
- 2026-12-22 00:42 PT — **N157: the characterization of radial L^p multipliers is solved in every dimension (red disk → green).** For every d ≥ 2, every 1 < p < 2d/(d+1) and every bounded radial m on ℝ^d the L^p norm of the multiplier operator is comparable to the test on the dilates of one Schwartz function; for m supported in an annulus it is comparable to the L^p norm of the kernel (question of Heo, Nazarov and Seeger, Acta Math. 2011; Conjectures III and IV of Seeger's notes). The plane, and for d ≥ 3 the case of an annulus, are due to X. Lai (December 2026, both proofs checked twice). New here: the passage from one annulus and one exponent to all bounded radial multipliers, in every dimension, and for d ≥ 3 and p < 2(d+1)/(d+3) (p < 4/3 for d = 3) a proof whose only deep input is the ℓ² decoupling theorem of Bourgain and Demeter.
  For p ≥ 2(d+1)/(d+3), d ≥ 3, the result rests on the 2026 manuscript of N158 and on a square function estimate of F. Temur deduced from it; both are not refereed and were checked at least twice here; the sheet says so. Two constructors with different proofs; three hostile audits VALID (textual fixes only), blind reconstruction VALID with another proof, complete third reading.
  Counts: solved here +1. `targets/radial-multipliers-decoupling/AUDIT.md`.
- 2026-12-22 00:42 PT — **N159: cone multipliers, partial result; only the weak-type endpoint for d = 3 remains.** Part (a), L^p bounds for (1 − |ξ|²/τ²)₊^λ on ℝ^{d+1} for all λ > d(1/p − 1/2) − 1/2, holds for every d ≥ 2; part (b), the weak-type endpoint, for every d ≥ 4 (d = 2: Lai), both in the whole range 1 < p < 2d/(d+1). For p < 2(d+1)/(d+3) from refereed theorems only; beyond, on the basis of the manuscript of N158 (for (b) also of Temur's estimate).
  A short complete proof of "local smoothing implies (a)" is on the sheet; D. Goel claimed (a) from the same input on 14 December (not checked). Open: (b) for d = 3. Counts: partial +1. `targets/radial-multipliers-decoupling/AUDIT.md`.
- 2026-12-22 00:42 PT — **N160: Hypothesis Sph(p, d) holds exactly in the conjectured range 1 ≤ p < 2d/(d+1) for every d ≥ 4 (partial result; only d = 3 remains).** Known before: p < 2(d−1)/(d+1) (Heo–Nazarov–Seeger 2011); d = 2: Lai. For p < 2(d+1)/(d+3) the only deep input is ℓ² decoupling; beyond, the result rests on the manuscript of N158 and on Temur's estimate. The scheme is Lai's, for coefficients of product form; for d ≥ 4 no structure of the coefficients is needed.
  Consequences for d ≥ 4: N159(b) and N219. Open: d = 3 and 1 < p < 3/2. Counts: partial +1. `targets/radial-multipliers-decoupling/AUDIT.md`.
- 2026-12-22 00:42 PT — **N219: endpoint local smoothing for the wave equation, without ε-loss, for every d ≥ 4 and all p > 2d/(d−1) (partial result; only d = 3 remains).** Known before: d ≥ 4 and p > 2(d−1)/(d−3) (Heo–Nazarov–Seeger 2011); d = 2: from a theorem of Lai. For p > 2(d+1)/(d−1) the only deep input is ℓ² decoupling, which itself loses ε; below, the result rests on the manuscript of N158 and on Temur's estimate. Proof: N160 with a gain for large radii, then the argument of Heo, Nazarov and Seeger.
  Open: d = 3 and p > 3. Counts: partial +1. `targets/radial-multipliers-decoupling/AUDIT.md`.
- 2026-12-22 00:42 PT — **N027: an explicit supersolution of the sharp size Q log Q (partial; new half disk).** One explicit function of the five variables (F, f, λ, w, m) satisfies the one-step inequality of the weighted weak-type (1,1) problem for all multipliers |ε_J| ≤ 1 and is at most 174 Q log(1+Q) F/λ. This answers the question at the end of the first source and the weak form of the problem; it proves C(Q) ≤ CQ log Q by one Bellman function, without extrapolation.
  Hostile audit (fixes in wording and references only; the inequality also certified at 640 000 rational splittings with ball arithmetic) and blind reconstruction of level 1, both VALID. The bound itself is known (Lerner–Ombrosi–Pérez; Osękowski); the function is new as far as we can tell. The sheet has a complete proof of one page, and a misprint of the source in the condition on the splittings is corrected there.
  Open: the exact Bellman function and the exact constant. Counts: one more partial result. `targets/weak-type-supersolution/AUDIT.md`.
