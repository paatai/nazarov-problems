# Paper audit 1 — paper/saw-maximal-paths

Audited files: `main.tex` (md5 5c31c733159e8ee905f95747d78e1606), `main.pdf` (md5 618825c75d409b6e9ddd50380af7bc6a), 19 pp.
Scratch: `code_audit1/` (`check_examples.py` + `.out`, `longest.c`, `table1.sh` + `.out`). `AUDIT_paper_2.md` was not read.

## Verdict: PASS WITH FIXES

No mathematical error was found. Every result stated as proved is either verified in the target files (hostile audit and blind
reconstruction) or fully proved in the paper, and I checked every proof line by line. The withdrawn claim S15 does not appear as a
result. The quotation, scope statements, credits, bibliography, author line, acknowledgment and build are all correct. Two
one-sentence wording fixes are required: one sentence describes DKNPS Theorem 1 inaccurately, and one sentence about Table 1 is false
for h = 3.

## Required fixes

**Fix 1** — `main.tex` line 98 (§1.1 "The question", PDF p. 2), the second sentence of the line. Replace

    In the directed setting, the analogue of \Sat{} is the case of Bernoulli weights of \cite[Theorem~1]{DKNPS}; the point-to-point version is \cite[Lemma~9]{DKNPS}.

by

    In the directed setting, the analogue of \Sat{} is the case of \cite[Theorem~1]{DKNPS} with Bernoulli weights, restricted to the event that an open path exists; the point-to-point version is \cite[Lemma~9]{DKNPS}.

Reason: for Bernoulli weights, DKNPS Theorem 1 bounds P(|Π_max| ≤ 2^{δn}) also on the event that there is no open path (where the
maximal paths are those with the fewest closed sites; below the oriented-percolation threshold this event has probability tending
to 1). So it is strictly stronger than the directed analogue of (Sat), which is its restriction to {N_n ≥ 1}. The current wording
equates the two. The second half of the sentence is correct: DKNPS Lemma 9 (source lines 474–476) is exactly
P(W_max^{(x)} = ‖x‖+1, |Π_max^{(x)}| ≤ 2^{δ_1‖x‖}) ≤ e^{−δ_1‖x‖}.

**Fix 2** — `main.tex` line 848 (§9.2 "Exact enumerations", last paragraph, PDF p. 19). Replace

    On the other hand, at a fixed number of holes the minimum in Table~\ref{tab:enum} grows with the box.

by

    On the other hand, for a fixed number $h\le2$ of holes the minimum in Table~\ref{tab:enum} grows with the box; for $h=3$ it is $1$ in both the $5\times5$ and the $6\times6$ box.

Reason: the h = 3 column of Table 1 is 1 in all four 5×5 and 6×6 rows, and the 7×7 entry is blank, so "grows" is false for h = 3.
For h ≤ 2 it is true: 824 < 22144 < 1510446 and 456 < 12088 (h = 0); 40 < 590 < 24648 and 90 < 396 (h = 1); 1 < 40 and 4 < 36 (h = 2).

## Optional suggestions (not required)
- The paper cites code by relative paths (`code/enumeration/nham.c`, `code/surgery/check_B5.py`, …). All seven cited files exist in
  `paper/saw-maximal-paths/code/`. One could say once, e.g. at the first citation in Remark 5.2, that `code/` is the directory
  distributed with the source files.
- [Lac14a] works with bond percolation (p ∈ (1/2, 1)). "Supercritical percolation" in §1.4 is accurate; "bond" could be added.

## (1) Statements and proofs, line by line

### §1
- Normalisation, deficit identity (1.1), M_n ≤ n+1 with equality iff N_n ≥ 1, |Π_max| = N_n on {N_n ≥ 1}: correct.
- Corollary 1.3: immediate from Theorem B(b); correct. Its application to q > p_c^site and, in d = 2, to q ≥ 0.99 (Lemma 4.2): correct.
- Borel–Cantelli sentence after Theorem C: correct (Σ e^{−n/400} < ∞).
- "The three theorems fit together" paragraph: matches the proofs in §5–§6.

### §2
- (2.2) binomial bounds: both proofs correct.
- Lemma 2.4 (multi-valued map principle): proof correct; hypotheses (S finite and nonempty, E ≠ ∅, ε > 0) stated.
- Lemma 2.7 (BFS encoding, a(s) ≤ C(8s, s−1) ≤ e(8e)^{s−1}, P(|K(x)| ≥ s) ≤ λ^s/8): correct.
- Lemma 2.8 (Timár, Lemma 2 and Theorem 4): matches the source as recorded by hostile audit B.
- Lemma 2.9 (i)–(iv), Corollary 2.10: correct, including Σ_{ℓ≥r} ℓλ^ℓ = λ^r(r(1−λ)+λ)/(1−λ)^2 and the monotonicity of (t+1)λ^t
  for λ < 1/e.
- Lemma 2.11 (vdBK for decreasing events; A □ C is decreasing): correct.

### §3
- Propositions 3.1–3.2, Corollary 3.3, Lemma 3.4 (degree ≤ 2d), Definition 3.5, Remark 3.6, Lemma 3.7: correct (the counting in
  Proposition 3.2 uses C(n−1, j) ≤ C(n, j)).
- Lemma 3.8: E maps into E′ (injection of the open paths of ω′ into Π_max(ω)); ε = 1/max(1, ((1−q)/q)^{K_u}); |A_π| ≤ K_u; the
  counting is correct. For q ≥ 1/2, (1−q)/q ≤ 1 and K_u ≥ 0, so the max equals 1.
- Corollary 3.9: exponent bookkeeping correct ((n+1)H(s) ≤ 2nH(s); K_u < 2δn/c_Θ for n ≥ 1/δ; δ_2 = min(δ, δ_1/2)).

### §4
- Theorem 4.1 (Steps 1–3, Claims 1–2), Theorem B(b): correct.
- Lemma 4.2: numerics rechecked (epλ^3(2−λ)/(1−λ)^2 = 0.00081376 at p = 0.01, so 1 − θ_2 ≤ 0.010814 < 1/92 = 0.0108696).
- Corollary 4.3, Remark 4.4 (the elementary bound for (2d−1)q < 1; [AV08] for q < p_c^site): correct.

### §5
- Lemma 5.1 (Claims 1–2, τ+1 ≤ n−2), Remark 5.2, Lemma 5.3, Lemmas 5.4–5.5 (numerics rechecked), the axis walk (validity (a)–(e)),
  Lemmas 5.6–5.7: correct.
- Theorem C(a): every constant rechecked. With s_0 = ⌈n/200⌉ and ℓ = ⌊(⌊n/2⌋−4s_0−12)/5⌋ I get ℓ ≥ 0.096n − 4.1 and N_2 ≥ 0.101n − 1.1,
  which is slightly better than the paper's 0.096n − 4.3 and 0.101n − 1.3. The four exponents (0.00762, 0.00436, 0.00307, 0.00292 and
  the additive constants) are correct, and their sum is ≤ e^{−n/400} for n ≥ 10^4 (at n = 10^4 it is ≈ 3·10^{−13} < e^{−25}). The
  clean count ℓ − 0.65N_2 − 0.1(ℓ+1) ≥ 0.25ℓ − 0.00325n − 2.7 ≥ 0.02075n − 3.8 is correct. So is k ≥ 0.010375n − 1.9 ≥ n/100,
  which holds for n ≥ 5067. Finally τ + 1 < ℓ + 4N_2 = 5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋.
- Theorem C(b), (c): correct (δ_1 ≤ 10^{−3} < 1/400; ln(1/λ) ≥ 1.5257 > 1; P(N_n ≥ 1, |C(0)| < ∞) ≤ e^{−3√n} by Corollary 2.10).

### §6–§9
- Theorem A (§6): correct. 92^{−m} ≤ e^{−4.52 t_n} (ln 92 = 4.5218); Lemma 3.8 with u = m, L = 2^{t_n}; K_u < m/c_Θ;
  Σ_{j≤K_u} C(n+1, j) ≤ (n+2)^{K_u}; the max factor is 1 for q ≥ 1/2; Theorem C(c) applies once t_n ≤ n/1000 and n ≥ n_2.
  The "+1" in the display needs 2/(√n ln n) ≤ 1, i.e. n ≥ 4 (it fails at n = 3). This is immaterial, since the display is only
  used for n ≥ n_2 ≥ 10^4. n_0 depends only on c_Θ (all other inputs are uniform in q ≥ 0.99).
- §7: Lemma 7.1, (7.2), Lemma 7.4 (a)–(f), Lemma 7.6 (step count a + 2 + (n − b) + 2s = n, weight comparison), Remark 7.7,
  Examples 7.3, 7.5, 7.8: correct (numbers recomputed, see below).
- §8: Lemma 8.1 (comb self-avoidance, blocked turns, V/H-word bijection, G_n = F_n, F_n ≥ φ^{n−2}); Remark 8.2 (μ = 17/32 for
  Bernoulli(1/2); the root of ln 2 − H(μ) = ln φ is μ* ≈ 0.94537); Proposition 8.3 (Chernoff upper bound, Galton–Watson lower bound,
  n ≥ 2a(j+L)/ε, the limit n → ∞ then j → ∞): correct. Remark 8.4 is correctly limited to a class of arguments.
- §8.3 items (i)–(v): each matches the DKNPS source (Lemma 8 proof: 2δn bifurcations give 2^{δn} paths; Lemma 9: y* → 1,
  shield → 0; Lemma 12: slabs T_j; the remark after Lemma 12 (Remark 14): point-to-point; Claim 2: the excursion is replaced by the
  piece of π).
- §9: Proposition 9.1 (a)–(c) correct, including Σ_{ℓ≥4}(ℓ−2)λ^ℓ/8 = 0.000814 ≤ 0.00082 and the constants min(δ, 1/400)/2 and
  min(δ, η, 1/200)/4. Remark 9.2 correct. (NM) is stated as open. The ladder remark is consistent with (Fat): a closed circuit around
  a width-two region carrying a path of n steps has more than ηn sites.

## (2) Results stated as proved, and their verification

Sources: `targets/saw-maximal-paths/AUDIT.md`, `audit_hostile.md`, `audit_hostile_B.md`, `blind_reconstruction_A`–`D.md`.

| Paper | Target item | Status |
|---|---|---|
| Theorem A | B10 (weak Q1) | VERIFIED: hostile B (fixes F1, F2 applied) + blind D (C3); same statement and constants |
| Theorem B(a), Theorem 4.1 | S14′ | VERIFIED: hostile A + blind C; the paper states blind C's stronger form (1 − θ_n)^m ≤ (1 − θ_d(q))^m |
| Theorem B(b) | S14′(b) | VERIFIED: hostile A + blind C |
| Corollary 1.3 | — | fully proved in the paper (two lines from Theorem B(b)) |
| Theorem C(a) | intermediate step of blind D's proof of C1 | blind D Proposition 4.1 (lines 196–197) is the same statement with an unspecified absolute n_*, and its deterministic items hold for n ≥ 10^4 (line 298); the paper's explicit n ≥ 10^4 is fully proved in §5.4 (I rechecked the probability bound at n = 10^4) |
| Theorem C(b) | B1 (C1) | VERIFIED: hostile B + blind D; general ε as in blind D §4.5 ("C1 holds with R = ⌊εn⌋ for every ε > 0") |
| Theorem C(c) | B2 (C2) | VERIFIED: hostile B + blind D |
| Lemma 2.4, Props 3.1–3.2, Cor 3.3, Lemmas 3.4, 3.7, 3.8, Cor 3.9 | S1–S8 | VERIFIED: hostile A + blind A, B (the form of Lemma 3.8 with general u, used for Theorem A, is B10's (G1), (G2): hostile B + blind D) |
| Lemma 2.7 | — | fully proved in the paper |
| Lemma 2.9, Corollary 2.10 | the finite-cluster bound inside B2 (C2) | VERIFIED with B2 (blind D: "the finite-cluster bound even gives exponent ≈ 3.05√n"); fully proved in the paper |
| Lemma 2.11 | — | standard; proved in the paper |
| Lemma 4.2 | — | fully proved in the paper (numerics rechecked) |
| Corollary 4.3 | S14 (92^{−m}, blind A) | VERIFIED |
| Lemma 5.1, Remark 5.2 | B9 with supports including π_{k±1}; blind D's n = 12 counterexample for smaller supports | VERIFIED |
| Lemma 5.3 | B11 | VERIFIED |
| Lemmas 5.4–5.7 | ingredients of blind D's proof of C1 | fully proved in the paper |
| Lemmas 7.1, 7.4, 7.6, Remark 7.7 | S9–S11 with F2, F3 | VERIFIED |
| Examples 7.3, 7.5, 7.8 | E1, E2 (F3 wording), H1 | VERIFIED; recomputed below |
| Lemma 8.1, Proposition 8.3 | S12, S13 | VERIFIED as statements; the paper's proofs are the writer's own, and I checked them completely |
| Proposition 9.1 | B8 | VERIFIED |

- S15 / C7b (withdrawn) does not appear. Its hypothesis (ML-B) occurs only in Example 7.8, as an approach that "fails already for a
  single turn" (line 721). Nothing conditional on it is stated.
- (Sat), (Conf), (Fat), (NM) and Q1 are stated as open throughout (§1.5, §9, §10). Table 1 and §9.2 are labelled "evidence only".

## (3) DKNPS quotation and scope
- The quotation in §1.1 (lines 74–76) is verbatim, character for character, the first three of the four sentences of line 290 of
  `data/src/P121/exponentially-many-paths-finite5.tex` (arXiv:1801.05777v1). That paragraph is in Section 1 (Introduction). It
  follows the outline of the proof ("Let us discuss briefly the strategy of the proof…", line 257), separated from it by one short
  paragraph on independence. The synctex file shipped with the source puts line 290 on p. 2. So "After the outline of their proof
  they write, in Section 1 on p. 2" is correct.
- Footnote 1 (numbering and length convention): correct. The source uses a single counter: Theorems 1–2, Propositions 3–4,
  Corollary 5, Lemma 6, Definition 7, Lemmas 8–10, Definition 11, Lemma 12, Remarks 13–14. Claim 1 is in the proof of Lemma 9 and
  Claim 2 in the proof of Theorem 2. DKNPS count the length of a path in sites.
- Scope: the abstract ("We do not prove this for any law of the weights … The exponential count remains open for every law of the
  weights"), §1.1 ("We do not know the answer for any law ν"), §1.5 (Q1 open for every law; what is proved is a reduction, a weak
  form and transfers, examples and obstructions) and §10 all state that Q1 is open for every law. Nothing in the paper contradicts
  this.

## (4) Credits and related work
- §1.4: "The results of Section 3 are routine transfers of [DKNPS]"; Theorem B(a) is credited as vdBK "applied to disjoint closed
  cutsets, a standard device"; Theorem B(b) is credited to that combined with the transfer of DKNPS Lemma 10. Theorems A and C, the
  surgery lemmas and examples, and the obstructions are "new as far as we can tell, but each of them is modest". This matches the
  novelty assessments of hostile A and B.
- Descriptions checked against the sources:
  - [GK94] (abstract): M_n over self-avoiding paths, M_n/n → M a.s.
  - [Nak19]: exponential growth of the number of optimal paths when the distribution has an atom, using the vdBK flipping argument.
  - [Zha19] (arXiv:1905.12819): a phase transition for the number of optimal paths.
  - [Lac14a] (abstract): the quenched connective constant is a.s. non-random, and strictly smaller than the annealed one for every
    p ∈ (1/2, 1) in d = 2.
  - [Lac14b] (abstract): strict inequality for p ∈ (p_c, p_c^{(2)}) when d is large, i.e. "for parameters close to the critical
    point".
  - [GGM17] (abstract): N_n^{1/n} converges a.s. to a positive deterministic constant on the percolation event.
  - [FJ22] (abstract): the zero-temperature limit of the free energy equals the growth rate, and "Our proof is based on rate of
    convergence results which hold uniformly in the temperature".
  - [AV08] (abstract): exponential decay of the cluster size in the regime where all clusters are finite, "for both edge and site
    percolation".
  - [Tim13]: Lemma 2 and Theorem 4 (hostile B).
  - [Hoe63] Theorem 2, [DZ98] §2.2, [AN72] Chapter I: as used.

  All are accurate. The one inaccurate description of prior work is the sentence of Fix 1.
- Companion paper: [Iva26] = "Curated by Paata Ivanisvili, Exponentially many maximal paths in directed last-passage percolation
  with countable or unbounded weights, companion preprint, 2026". Its title is identical to that of `paper/lpp-weights/main.tex`.
  "The other extension proposed in [DKNPS]" is correct: the fourth sentence of the quoted paragraph (source line 290) proposes
  countable Θ and unbounded weights.

## (5) Bibliography
All 17 entries are cited. Each was checked against publisher records (Crossref, or OpenAlex where Crossref was rate-limited) or the
arXiv API: authors, title, journal, volume, issue, pages and year.
- AV08 (J. Stat. Phys. 130 (2008) no. 5, 983–1009), BK85, vdBK93, DKNPS (Ann. Probab. 48 (2020) no. 5, 2176–2188), FJ22
  (PTRF 183 (2022) no. 3-4, 1119–1151), GK94, GGM17 (Ann. Probab. 45 (2017) no. 6A, 4071–4100), Hoe63, Lac14a (PTRF 159 (2014)
  no. 3-4, 777–808), Lac14b (J. Stat. Phys. 154 (2014) no. 6, 1461–1482), Nak19 (J. Stat. Phys. 174 (2019) no. 2, 259–275; the
  published title has "First-Passage" with a hyphen, as in the paper), Tim13 (PAMS 141 (2013) no. 2, 475–480; arXiv:0711.1713 is
  this paper): correct.
- Zha19: arXiv only; correct as "preprint".
- AN72, DZ98, Gri99 (standard monographs, series numbers 196, 38, 321): correct.
- Iva26: see (4).

## (6) Author line and acknowledgment
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`; no affiliation, address or
  e-mail. PDF metadata: Author "Curated by Paata Ivanisvili", Title as in the paper, Creator and Producer empty.
- The prescribed acknowledgment line appears once, verbatim. It is the only line of the unnumbered "Acknowledgments" section before
  the bibliography (`main.tex` line 860), and it is identical to the line used in six other papers of the project. A case-insensitive
  word grep of `main.tex` and of the PDF text for company, product and lab names matches only that line.
- [Iva26] is cited with the author line "Curated by Paata Ivanisvili".

## (7) Build
- Fresh copy in a unique `/tmp` directory, four pdflatex passes: exit 0, no warnings, no undefined references or citations, no
  over/underfull boxes, 19 pages.
- With the creation date pinned to that of the committed PDF (SOURCE_DATE_EPOCH for 2026-12-08 17:27:39 UTC, FORCE_SOURCE_DATE=1),
  the rebuilt PDF is byte-identical to the committed one: md5 618825c75d409b6e9ddd50380af7bc6a, as in STATUS.md.
  `main.tex` md5 5c31c733159e8ee905f95747d78e1606, as in STATUS.md.
- Process note: my first scratch directory, `/tmp/audit1_build`, was taken over during this audit by a concurrent audit of a
  different paper, and one of my rebuilds ran on that paper's file there. I removed my own log files from it and redid the build in a
  uniquely named `mktemp` directory. Nothing in the repository was affected.

## Independent recomputation

### Examples (own code, `code_audit1/check_examples.py`, output `check_examples.out`)
- #SAW_8 = 5916, #SAW_10 = 44100, #SAW_12 = 324932.
- Example 7.3:
  - M_8(ω) = 7 and |Π_max(ω)| = 19.
  - Φ^D changes only ω_{(2,1)}, both for V = the 3×3 box and for V = the ℓ¹-ball of radius 2.
  - M_8(ω′) = 8, |Π_max(ω′)| = 2 and π ∉ Π_max(ω′); the displayed σ has W′ = 8.

  Confirmed.
- Example 7.5:
  - |Π_max(ω)| = 230 and |Π_max(ω′)| = 364 = 210 (through y) + 138 (π_2, y*, π_4 consecutive) + 16 (class (f)).
  - Every path of type (d) is ω-maximal, and every path of type (e) is a switch of an ω-maximal path.
  - σ is in class (f) with W_σ = 5, and σ = τ^y for exactly three ω-maximal τ (corners (2,−1), (4,−1), (4,1)); the displayed τ is
    one of them.
  - Exactly 2 of the 16 class-(f) paths are single switches of ω-maximal paths (σ and one other), so 14 are not; the displayed
    example is one of the 14. All 16 have ω-weight 5 and miss exactly y among the sites with ω = 1.
  - 15 paths pass through y*: 14 enter y* from (2,0), and one enters from (1,1), namely
    ((0,0),(0,−1),(1,−1),(2,−1),(2,0),(1,0),(1,1),(2,1),(3,1),(3,2),(3,3)). So the paper's corrected wording in Remark 7.7 is right
    and the original parenthesis of hostile A's F3 was wrong. For all 15, the subpath between the visits to π_2 and π_4 contains y*
    and sites of π in its interior. Only σ satisfies the hypothesis of Lemma 7.6 on γ°.

  Confirmed.
- Example 7.8 (a = 3; R = 2, 3, 4; n = 8, 10, 12): π, σ ∈ Π_max(ω), M_n(ω) = n, g = 1, ω_{y*} = 0, W′_σ − W′_π = 1,
  π ∉ Π_max(ω′). Confirmed.
- Remark 5.2: π_1*, π_2*, π_3* = (0,1), (2,0), (1,2); N_12 = 7 (5 paths reach (2,2) at step 4, 2 at step 6). Confirmed.

### Table 1 and §9.2 (own C enumerator `code_audit1/longest.c`, driver `table1.sh`, output `table1.out`)
`longest.c` is written independently of `code/enumeration/`. It runs a depth-first search from the source with a reachability prune
and counts the paths with L_max, L_max − 1 and L_max − 2 steps. The h-hole minima are taken over all hole sets with L_max ≥ 8 (for
h = 3 the search stops at the first hole set with N = 1, which is the least possible value).

| box, source | h = 0 | h = 1 | h = 2 | h = 3 |
|---|---|---|---|---|
| 5×5, (0,0) | 824 (L_max 24) | 40, at (1,1) | 1, e.g. (2,0),(1,4) | 1 |
| 5×5, (2,2) | 456 | 90, at (2,0) | 4, e.g. (1,0),(1,1) | 1 |
| 6×6, (0,0) | 22144 (L_max 35) | 590, at (5,4) | 40, e.g. (4,0),(4,3) | 1 |
| 6×6, (2,2) | 12088 | 396, at (5,4) | 36, e.g. (5,1),(2,5) | 1 |
| 7×7, (0,0) | 1510446 (L_max 48) | 24648, at (1,1) (L_max 47) | not computed | not computed |

Every entry of Table 1 is reproduced. The two blank 7×7 cells are blank in the paper as well, and no claim depends on them.
- §9.2 examples: 5×5, source (0,0), holes (2,0),(1,4): L_max = 22 and N_22, N_21, N_20 = 1, 14, 140. 6×6, source (0,0), holes
  (2,0),(2,3),(5,4), and source (2,2), holes (0,2),(5,2),(1,0): L_max = 32, N_32 = 1.
- Ladders {0,…,L−1}×{0,1}: N_{L_max} = 4, 8, 12, N_{L_max−1} = 7, 29, 67 and N_{L_max−2} = 10, 70, 242 for L = 4, 8, 12.

All confirmed. The section is correctly labelled as evidence only. The one false sentence in it is the one corrected by Fix 2.

## Re-review of revision 1

**Verdict: PASS.**

Revision 1: `main.tex` md5 1dbbd7794ca89ec00846f2ab12c8ccb0 (951 lines, 101977 bytes), `main.pdf` md5
2098c6ab4a5c947960aea04965b8824f (19 pp., 499831 bytes). It was compared with the audited draft in commit ce28f89, whose `main.tex`
md5 is 5c31c733159e8ee905f95747d78e1606. I read `REVISIONS.md`, but not `AUDIT_paper_2.md`.

### Scope of the diff
`git diff ce28f89 -- paper/saw-maximal-paths/main.tex` changes exactly six lines, each within one source line. A word-level diff
shows nothing else.

| Line | Passage | Source of the change |
|---|---|---|
| 67 | §1.1, first sentence: "is supported on a finite set $\Theta$" → "has a finite support $\Theta$" | audit 2, O1 |
| 98 | §1.1, the DKNPS sentence | my Fix 1 |
| 162 | §1.4: "when the weight distribution has an atom" → "… is useful and has an atom" | audit 2, O5 |
| 323 | Lemma 3.4: "equivalently," → "in particular," | audit 2, O2 |
| 742 | Remark 8.2: "for every $\mu<0.94537$" → "for every $\mu\le0.94536$" | audit 2, F1 |
| 848 | §9.2: the Table 1 remark, restricted to h ≤ 2 | my Fix 2 (same point as audit 2, F2) |

These are exactly the passages listed in `REVISIONS.md`. The author line, the PDF metadata, the acknowledgment line (line 860) and
the bibliography are untouched, and the changed lines add no company, product or lab name.

### My two fixes
- Fix 1: line 98 now contains my replacement sentence character for character, and the old sentence is gone.
- Fix 2: line 848 now contains my replacement sentence character for character, and the old sentence is gone.

### The other changes: accurate, and no statement or constant changed
- **Remark 8.2 (F1).** I recomputed the root with 40-digit arithmetic: the root of ln 2 − H(μ) = ln φ in (1/2, 1) is
  μ* = 0.94536764883…. I(0.94536) − ln φ = −2.18·10⁻⁵ and I(0.94537) − ln φ = +6.70·10⁻⁶. The remark restricts μ to
  (Eω_0, 1) = (1/2, 1), where I is increasing, so the new sentence "smaller than ln φ for every μ ≤ 0.94536" is true. The old
  sentence was false on [μ*, 0.94537). My first audit called this remark correct, which was a mistake: I had checked μ* ≈ 0.94537
  without noticing that the bound was rounded the wrong way. Nothing else in the paper uses this number; μ = 17/32 lies far below
  it.
- **§1.1, first sentence (O1).** With Θ = supp ν (finite, at least two elements), the affine normalisation gives min Θ = 0 and
  max Θ = 1. It also gives q = ν({1}) ∈ (0, 1), since both 0 and 1 are atoms, and c_Θ ∈ (0, 1]. So the "therefore" before the
  normalisation display is now literally valid. The class of laws is unchanged: every non-degenerate law with finite support. Every
  later use of Θ is consistent with Θ = supp ν: the product space Θ^Λ, the bound c_Θ|A_π| ≤ Σ(1 − ω_z), and Θ = {0, 1} in
  Examples 7.3, 7.5 and 7.8 with q ∈ (0, 1). The abstract's "gap between the two largest values" is the same quantity.
- **Lemma 3.4 (O2).** The second statement follows from the first: 2^{⌈k/(2d+1)⌉} ≤ |Π_max| ≤ 2^{δn} gives k ≤ (2d+1)δn. The
  converse only gives |Π_max| ≥ 2^{k/(2d+1)}, without the ceiling. So "in particular" is right, and the lemma still asserts both
  statements.
- **§1.4, Nakajima (O5).** In the source of arXiv:1709.03647v3 (read in `/tmp`, not stored), Theorem `thm:number` assumes "d ≥ 2
  and F is useful and there exists α ∈ [0, ∞) such that P(τ_e = α) > 0". "Useful" is the van den Berg–Kesten definition, credited
  there to [BK], i.e. [vdBK93], which the same sentence of the paper cites. The new wording is accurate.

### Build and md5
- Fresh copy of `main.tex` in a unique `/tmp` directory, four pdflatex passes, each exiting with code 0. The log has no warnings, no
  undefined references or citations, and no over- or underfull boxes; its only match for "warning" is the banner of the infwarerr
  package. The PDF has 19 pages and `pdftotext` shows no "??".
- PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- With the creation date pinned to that of the committed PDF (SOURCE_DATE_EPOCH for 2026-12-08 18:11:08 UTC, FORCE_SOURCE_DATE=1),
  the rebuilt PDF is byte-identical to the committed `main.pdf`: md5 2098c6ab4a5c947960aea04965b8824f.
- `STATUS.md` lists main.tex 1dbbd7794ca89ec00846f2ab12c8ccb0 and main.pdf 2098c6ab4a5c947960aea04965b8824f. Both match, as do the
  line and byte counts.
- Numbering and layout: I also rebuilt revision 0. All 73 `\newlabel` entries (numbers and pages) are identical in the two
  versions. Every page of the two committed PDFs ends with the same text line. All six new passages appear in the PDF text.
