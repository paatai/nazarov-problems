# Paper audit 1 — paper/saw-maximal-paths

Audited files: `main.tex` (md5 5c31c733159e8ee905f95747d78e1606), `main.pdf` (md5 618825c75d409b6e9ddd50380af7bc6a), 19 pp.
Scratch: `code_audit1/`.

**Status: in progress.**

## Line-by-line notes (running)

### §1
- Normalisation, deficit identity (1.1), M_n ≤ n+1 with equality iff N_n ≥ 1: correct.
- Corollary 1.3: immediate from Theorem B(b); correct.
- Borel–Cantelli sentence after Theorem C: correct (Σ e^{−n/400} < ∞).

### §2
- (2.2) binomial bounds: both proofs correct.
- Lemma 2.4 (multi-valued map principle): proof correct, hypotheses (S finite nonempty, E ≠ ∅, ε > 0) stated.
- Lemma 2.7 (BFS encoding, a(s) ≤ C(8s, s−1) ≤ e(8e)^{s−1}, P(|K(x)| ≥ s) ≤ λ^s/8): correct.
- Lemma 2.9 (i)–(iv), Corollary 2.10: correct, including Σ_{ℓ≥r} ℓλ^ℓ = λ^r(r(1−λ)+λ)/(1−λ)^2 and the monotonicity of (t+1)λ^t for λ < 1/e.
- Lemma 2.11 (BK for decreasing events; A □ C decreasing): correct.

### §3
- Lemma 3.8: E maps into E′ (injection of open paths of ω′ into Π_max(ω)), ε = 1/max(1, ((1−q)/q)^{K_u}), |A_π| ≤ K_u, counting: all correct. For q ≥ 1/2, (1−q)/q ≤ 1 and K_u ≥ 0, so the max equals 1.
- Corollary 3.9: exponent bookkeeping correct ((n+1)H(s) ≤ 2nH(s); K_u < 2δn/c_Θ for n ≥ 1/δ; δ_2 = min(δ, δ_1/2)).

### §4
- Theorem 4.1, Steps 1–3, Claims 1–2: correct. Theorem B(b): correct.
- Lemma 4.2: numerics rechecked (ep λ^3(2−λ)/(1−λ)^2 = 0.00081376 at p = 0.01; 1/92 = 0.0108696).

### §5
- Lemma 5.1 (Claims 1–2, τ+1 ≤ n−2), Remark 5.2 (N_12 = 7 by hand: 5 paths with j = 4, 2 with j = 6), Lemma 5.3, Lemmas 5.4–5.5 (numerics rechecked), the axis walk (validity (a)–(e)), Lemmas 5.6–5.7: correct.
- Theorem C(a): constants rechecked (ℓ ≥ 0.096n − 4.1, N_2 ≥ 0.101n − 1.1, the four exponents, #clean ≥ 0.02075n − 3.775, k ≥ n/100 for n ≥ 5067). Correct for n ≥ 10^4.
- Theorem C(b), (c): correct.

### §6–§10
- Theorem A (§6): correct. 92^{−m} ≤ e^{−4.52 t_n} (ln 92 = 4.5218); Lemma 3.8 with u = m, L = 2^{t_n}; K_u < m/c_Θ;
  Σ_{j≤K_u} C(n+1, j) ≤ (n+2)^{K_u}; the max factor is 1 for q ≥ 1/2; Theorem C(c) applies once t_n ≤ n/1000 and n ≥ n_2.
  The "+1" in the display needs 2/(√n ln n) ≤ 1, i.e. n ≥ 4 (false at n = 3); immaterial, since the display is only used for
  n ≥ n_2 ≥ 10^4. n_0 depends only on c_Θ (all other inputs are uniform in q ≥ 0.99).
- §7: Lemma 7.1, (7.2), Lemma 7.4 (a)–(f), Lemma 7.6 (step count a + 2 + (n − b) + 2s = n, weight comparison), Remark 7.7,
  Example 7.8 (i)–(iv): correct.
- §8: Lemma 8.1 (comb self-avoidance, blocked turns, V/H-word bijection, G_n = F_n, F_n ≥ φ^{n−2}); Remark 8.2 (μ = 17/32 for
  Bernoulli(1/2); root of ln 2 − H(μ) = ln φ is μ* ≈ 0.94537); Proposition 8.3 (Chernoff upper bound, Galton–Watson lower bound,
  n ≥ 2a(j+L)/ε, the limit n → ∞ then j → ∞): correct. Remark 8.4 correctly limited to a class of arguments.
- §8.3 items (i)–(v): each matches the DKNPS source (Lemma 8 proof: 2δn bifurcations ⇒ 2^{δn} paths; Lemma 9: y* → 1, shield → 0;
  Lemma 12: slabs T_j; Remark 14: point-to-point; Claim 2: excursion replaced by the piece of π).
- §9: Proposition 9.1 (a)–(c) correct, including Σ_{ℓ≥4}(ℓ−2)λ^ℓ/8 = 0.000814 ≤ 0.00082 and the constants min(δ,1/400)/2 and
  min(δ,η,1/200)/4. Remark 9.2 correct. (NM) is stated as open.

## Independent recomputation (own code, `code_audit1/check_examples.py`, output `check_examples.out`)
- #SAW_8 = 5916, #SAW_10 = 44100, #SAW_12 = 324932.
- Example 7.3: M_8(ω) = 7, |Π_max(ω)| = 19; Φ^D changes only ω_{(2,1)}, for V = 3×3 box and for the ℓ¹-ball of radius 2;
  M_8(ω′) = 8, |Π_max(ω′)| = 2, π ∉ Π_max(ω′); the displayed σ has W′ = 8. Confirmed.
- Example 7.5: |Π_max(ω)| = 230, |Π_max(ω′)| = 364 = 210 (through y) + 138 (π_2, y*, π_4 consecutive) + 16 (class (f)); every
  path of type (d) is ω-maximal, every path of type (e) is a switch of an ω-maximal path. σ is in class (f), W_σ = 5, and σ = τ^y for
  exactly three ω-maximal τ (corners (2,−1), (4,−1), (4,1)); the displayed τ is one of them. Exactly 2 of the 16 class-(f) paths are
  single switches of ω-maximal paths (σ and one other), so 14 are not; the displayed example is one of the 14. All 16 have ω-weight 5
  and miss exactly y among the ω-ones. 15 pass through y*: 14 enter y* from (2,0), one from (1,1)
  ((0,0),(0,−1),(1,−1),(2,−1),(2,0),(1,0),(1,1),(2,1),(3,1),(3,2),(3,3)) — so hostile A's F3 parenthesis was wrong and the paper's
  corrected wording is right: for all 15, the subpath between the visits to π_2 and π_4 contains y* and sites of π in its interior;
  only σ satisfies the hypothesis of Lemma 7.6 on γ°. Confirmed.
- Example 7.8 (a = 3; R = 2, 3, 4; n = 8, 10, 12): π, σ ∈ Π_max(ω), M_n(ω) = n, g = 1, ω_{y*} = 0, W′_σ − W′_π = 1, π ∉ Π_max(ω′). Confirmed.
- Remark 5.2: π_1*, π_2*, π_3* = (0,1), (2,0), (1,2); N_12 = 7 (5 paths reach (2,2) at step 4, 2 at step 6). Confirmed.

## DKNPS source (`data/src/P121/exponentially-many-paths-finite5.tex`)
- The quote (paper §1.1) is verbatim line 290, in §1 (Introduction), directly after the outline "Let us discuss briefly the strategy
  of the proof…". The next sentence of the source proposes countable Θ and unbounded weights, which is what [Iva26] treats.
- Single counter confirmed: Theorems 1–2, Propositions 3–4, Corollary 5, Lemma 6, Definition 7, Lemmas 8–10, Definition 11, Lemma 12,
  Remarks 13–14; Claim 1 is in the proof of Lemma 9, Claim 2 in the proof of Theorem 2. The remark after Lemma 12 (Remark 14) is the
  point-to-point remark. DKNPS define the length of a path as its number of sites (footnote 1 correct). Theorem 1 has exactly the
  form of Question 1.1. The page number "p. 2" was not checked by me against the arXiv PDF (see below).

## Build (item 7)
- Fresh copy in a unique `/tmp` directory, four pdflatex passes: exit 0, no warnings, no undefined references, no over/underfull
  boxes, 19 pages; metadata Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- With the creation date pinned to that of the committed PDF (SOURCE_DATE_EPOCH for 2026-12-08 17:27:39 UTC, FORCE_SOURCE_DATE=1)
  the rebuilt PDF is byte-identical to the committed one: md5 618825c75d409b6e9ddd50380af7bc6a, as in STATUS.md.
- `main.tex` md5 5c31c733159e8ee905f95747d78e1606, as in STATUS.md.
- (Process note: my first scratch directory `/tmp/audit1_build` was taken over by another agent working on a different paper during
  this audit; one of my rebuilds ran on their file there. I removed my own log files from it and redid the build in a uniquely named
  `mktemp` directory. Nothing in the repository was affected.)

## Author line and acknowledgment (item 6)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; no affiliation, address, e-mail.
- The prescribed acknowledgment line appears once, verbatim, as the only line of the unnumbered "Acknowledgments" section before the
  bibliography; a case-insensitive grep of `main.tex` for company, product and lab names finds no other occurrence.
- [Iva26] is cited with the author line "Curated by Paata Ivanisvili" and the exact title of `paper/lpp-weights/main.tex`.
