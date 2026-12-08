# Paper audit 2 — `paper/saw-maximal-paths/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` was not read).
Version audited: `main.tex` md5 `5c31c733159e8ee905f95747d78e1606`, `main.pdf` md5 `618825c75d409b6e9ddd50380af7bc6a`
(both confirmed at the start of the audit), 19 pp.
Scratch code: `paper/saw-maximal-paths/code_audit2/`.

**Status of this file: in progress.**

## Verdict

(pending)

## 0. Build, metadata, writing rule

- A copy of `main.tex` was compiled in `/tmp/audit2_build` with four `pdflatex` passes: exit code 0 each time; the log has no
  LaTeX or package warnings, no undefined references or citations, and no over- or underfull boxes (the only match for
  "warning" is the `infwarerr` package banner). The result has 19 pages and 499555 bytes, like `main.pdf`;
  `pdftotext -layout` of the two PDFs is identical (the md5 differs only through the creation date).
- PDF metadata of `main.pdf`: Title = the paper's title, Author = "Curated by Paata Ivanisvili", Creator and Producer empty,
  no engine banner string in the file. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` in the tex; the running head
  shows the same mixed-case line. No affiliation, address or e-mail.
- The required acknowledgment sentence appears exactly once (`main.tex` line 860, unnumbered section "Acknowledgments"),
  verbatim in the required wording, and it is the only mention of companies, products or software agents: a
  case-insensitive grep of `main.tex`, the PDF text, `STATUS.md` and `code/` for company, product and AI-lab names finds
  nothing else.
- The self-citation [Iva26] has the author line "Curated by Paata Ivanisvili", as required.

## 1. Probabilistic core, re-derived

Every proof in §§2–9 was read line by line and re-derived independently. Numerical checks are in `code_audit2/`
(`check_examples.py`, `exact_thmB.c` + `exact_thmB.py`, `check_constants.py`, outputs `*.out`).

### 1.1 Multi-valued map principle (Lemma 2.4) and its use with n-dependent parameters (Lemma 3.8, §6)
- Lemma 2.4 is exactly [DKNPS, Lemma 6] (source line 394 ff.), with the implicit conditions made explicit (𝒮(ω) finite and
  nonempty, 𝓔 ≠ ∅, ε > 0). The proof (regroup the pairs (ω, F) by (T(ω,F), F), then apply (2.4)) is correct.
- Lemma 3.8 is a non-asymptotic inequality valid for every n, every u > 0 and every real L ≥ 1, so using it with
  u = m = ⌈t_n⌉ and L = 2^{t_n} depending on n (§6) is legitimate; there is no hidden uniformity issue. I re-derived its
  three ingredients:
  - T maps 𝓔 into 𝓔′: an open path π″ of ω′ satisfies W_{π″}(ω) = n+1 − Σ_{A∩π″}(1−ω_z) ≥ W_π(ω), so π″ ∈ Π_max(ω), and
    N_n(ω′) ≤ |Π_max(ω)| ≤ L. Correct.
  - Condition (2.4): the preimages of (ω′, (π, A)) agree with ω′ off A and are ≠ 1 on A, so their total mass is
    P(ω′)((1−q)/q)^{|A|}; with |A_π| < u/c_Θ, i.e. |A_π| ≤ K_u = ⌈u/c_Θ⌉ − 1. Correct. For q ≥ 1/2 the factor
    max(1, ((1−q)/q)^{K_u}) is 1 (STATUS item 2: confirmed). This is sharper than DKNPS's ε = p^{δn/c+1}.
  - |𝒯(ω′)| ≤ L Σ_{j≤K_u} C(n+1, j): π is one of the ≤ L open paths of ω′ and A ⊂ π. Correct.
- §6, exponent bookkeeping (STATUS item 2): 92^{−m} ≤ 92^{−t_n} = e^{−4.5218 t_n} ≤ e^{−4.52 t_n}; K_u < m/c_Θ and the
  second bound of (2.2) give Σ_{j≤K_u} C(n+1, j) ≤ (n+2)^{m/c_Θ}; with m/c_Θ < √n/ln n + 1/c_Θ and
  ln(n+2) ≤ ln n + 2/n one gets (m/c_Θ) ln(n+2) ≤ √n + 2/(√n ln n) + ln(n+2)/c_Θ, and 2/(√n ln n) ≤ 1 for n ≥ 4 (at n = 3
  it is 1.051, harmless because the display is used only for n ≥ n_2, which is above 3·10^5). Hence the second event has
  probability ≤ exp(−√n + t_n ln 2 + 1 + ln(n+2)/c_Θ) ≤ e^{−4t_n} for n ≥ n_0(c_Θ), and e^{−4.52t_n} + e^{−4t_n} ≤ e^{−3t_n}
  once t_n ≥ ln 2. Checked numerically for c_Θ ∈ {1, 0.5, 0.1} (the exact exponent is below the displayed bound for every
  tested n ≥ 4). Correct.
- The asymptotics of the source (constructor B) were also re-derived: with s_n := m/c_Θ ~ √n/ln n,
  s_n ln(e(n+1)/s_n) = (√n/ln n)(½ ln n + ln ln n + 1 + o(1)) = ½√n + o(√n), and the cost q^{−s_n} = e^{O(√n/ln n)}. The
  paper uses the cruder (n+2)^{m/c_Θ} = e^{(1+o(1))√n} and the exact factor 1 instead of q^{−s_n}; both are valid, and
  e^{−2√n} absorbs e^{(1+o(1))√n}. Remark 6.1 ("the argument needs the exponent 2 > 1") is accurate for the argument as
  written (with the sharper binomial estimate any exponent > ½ would do; optional remark, not a required fix).
- Corollary 3.9 (δ chosen with δ ln 2 + 2H(2δ/c_Θ) + (2δ/c_Θ) ln(1/q) ≤ δ_1/2; K_u ≤ s(n+1) with s = 2δ/c_Θ ≤ ½;
  (n+1)H(s) ≤ 2nH(s)) and Theorem B(b) (m = ⌊δ_2 n⌋ + 1, δ = ½ min(δ_2, cδ_2)) re-derived: correct.

### 1.2 Theorem B(a) / Theorem 4.1 (Peierls via van den Berg–Kesten)
- Step 1 (W_π ≥ n+1 − c(π), since 0 ≤ 1 − ω_z ≤ 1) and Step 2 (loop erasure of an optimal γ, first n steps, c can only
  decrease) are correct.
- Step 3, re-derived: on {D_n ≥ m} the level sets L_k = {x closed, D(x) = k}, 1 ≤ k ≤ m, are pairwise disjoint, consist of
  closed sites, and each meets every path in Λ_n from 0 to S_n (first index i with D(γ_i) ≥ k; the case i = 0 forces k = 1
  and 0 ∈ L_1; the recursion D(γ_{i+1}) ≤ D(γ_i) + 1{γ_{i+1} closed} uses paths inside Λ_n). The induction E_k = A □ E_{k−1}
  with witnesses J = Γ_1 and J′ = Γ_2 ∪ … ∪ Γ_k is correct; being a cutset is a geometric property, so every configuration
  agreeing with η on Γ_2 ∪ … ∪ Γ_k keeps those closed cutsets. A = {D_n ≥ 1} is decreasing and P(A) = 1 − θ_n (an open path
  stopped at its first visit to S_n stays in Λ_n). Lemma 2.11 (BK for decreasing events via η ↦ 1 − η, and closure of
  decreasing events under □) is proved correctly. Everything lives on the finite space {0,1}^{Λ_n}, as BK requires.
  θ_n ≥ θ_d(q) is correct.
- Exact check (`exact_thmB.c`): all 2^5, 2^13, 2^25 configurations of Λ_1, Λ_2, Λ_3 ⊂ ℤ²; T_n ≤ D_n pointwise, and
  P(T_n ≥ m) ≤ P(D_n ≥ m) ≤ (1 − θ_n)^m as exact rational functions at q = i/200, i = 1, …, 199, all m (equality only at
  m = 1, as it must be).
- Lemma 4.2: the series Σ_{ℓ≥4}(ℓ−2)e(8e)^{ℓ−1}p^ℓ = epλ³(2−λ)/(1−λ)² = 0.00081372… at p = 0.01, so 1 − θ_2(q) ≤ 0.0108137
  < 1/92 = 0.0108696. Correct. Corollary 4.3 follows.
- Remark 4.4 (subcritical (Sat)) is correct; see §2 for [AV08].

### 1.3 Theorem C (unconfined case and confining circuit)
- Lemma 2.7 (breadth-first encoding: 8s bits with s − 1 ones; binom(8s, s−1) ≤ e(8e)^{s−1}; P(|K(x)| ≥ s) ≤ λ^s/8): correct.
- Lemma 2.9: (i) the first-entrance argument into U(C) is correct; (ii) the 2h row sites and 2w column sites are distinct
  within each family and each site of Γ is at most one of each, so |Γ| ≥ h + w ≥ 2√|C|; (iii) |Γ| ≥ 4 and
  (−j, 0) ∈ Γ with 1 ≤ j ≤ min(w, |Γ| − 2) (a *-path in Γ from L_0 to R_0 has ≥ j + 1 steps); (iv) trivial. Correct.
- Corollary 2.10 (confining circuit): on {0 open, |C(0)| < ∞, h + w ≥ r}, Γ = ∂^out C(0) is a closed *-connected set of
  size ℓ ≥ max(r, 4) through some (−j, 0), 1 ≤ j ≤ ℓ − 2, giving Σ_ℓ (ℓ−2)a(ℓ)p^ℓ. The identity
  Σ_{ℓ≥r} ℓλ^ℓ = λ^r(r(1−λ)+λ)/(1−λ)² and the monotonicity of (t+1)λ^t for λ < 1/e are correct; on {N_n ≥ 1, |C(0)| < ∞}
  one has |C(0)| ≥ n + 1, hence h + w ≥ 2√(n+1), and the bound is ≤ e^{−3√n} for n ≥ about 1.35·10^4 (checked), with
  ln(1/λ) ≥ 1.5257 uniformly in q ≥ 0.99. Correct.
- Lemma 5.1 (switches and bumps): Claims 1 and 2 re-derived. The key point is that the support of a switch contains
  π_{j±1}; then path parts are disjoint intervals, the first difference occurs at time τ + 1 ≤ ⌊n/2⌋ + 2(⌊n/4⌋ − 1) ≤ n − 2,
  and the prefixes are distinct. Correct. Remark 5.2 (smaller supports fail): reproduced independently, N_12 = 7 with five
  paths reaching (2,2) at step 4 and two at step 6.
- Lemma 5.3 (U-turn shortcuts): correct (the spacing i_{j+1} ≥ i_j + 3 keeps the deleted pairs disjoint from all i_{j′},
  i_{j′} + 3).
- Lemmas 5.4, 5.5: constants verified (λe^θ = 0.326194, G ≤ 0.172912, ln(1+G) = 0.159490, θ/2 = 0.202733, difference
  0.043243 ≥ 0.0432; (ln 5 − 1)/20 = 0.030472 > 0.03047). The union bound over disjoint closed *-connected sets in
  Lemma 5.4 is legitimate.
- Walk construction and Lemmas 5.6, 5.7 (STATUS item 1): validity items (a)–(e) re-derived (in (b), C(0) ⊂ U(K_i) because
  C(0) is infinite, connected and disjoint from K_i; in (c), a closed site *-adjacent to K_i would lie in K_i; Δ(K_i) is
  connected by (T2) and open, |Δ(K_i)| − 1 ≤ 8|K_i|). Lemma 5.6: for x, x+1 ∉ ⋃I_{K_i}, every I_{K_l} lies in (−∞, x−1]
  (l < i) or [x+2, ∞) (l ≥ i), which gives (i)–(iii). Lemma 5.7: the first k with σ_k ≥ τ has σ_k = τ by (ii), then
  LE_{k+1} = r_{x+1} with σ_{k+1} = τ + 1, and k + 1 ≤ σ_{k+1}. Correct.
- §5.4 (STATUS item 1, "(H), (g1)–(g4) and the constants give (a) as stated for n ≥ 10^4"): confirmed. (g1) implies (H);
  item 1 (far clusters: min_x K_i ≥ c_i − s_0 + 2 ≥ ℓ + 5) and item 2 (a cluster excludes ≤ |K| + 3 positions, ≤ Z_0
  clusters meet the initial segment, a closed (x′,1) excludes ≤ 2 positions) are correct, and item 3 gives
  τ + 1 ≤ ℓ + 8S < 5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋. I checked with exact integer arithmetic, for every n from 10^4 to 2·10^6, the
  inequalities ℓ ≥ 0.096n − 4.3, N_2 ≥ 0.101n − 1.3, 5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋, the chain ending in #clean ≥ 0.02075n − 3.8,
  k ≥ n/100 and ⌊n/4⌋ ≥ n/100, and that the exact four-term bound for P(𝒢^c) is at most 0.019·e^{−n/400}. Correct.
- Parts (b), (c): h + w ≥ R + 2 on F ∩ {|C(0)| < ∞}; (R+3)λ^{R+2} ≤ (εn+2)λ^{εn+1}; δ_1 ≤ min(ε, 10^{−3}) < 1.5257ε and
  < 1/400. Correct. For (c), e^{−n/400} + e^{−3√n} ≤ e^{−2√n} holds from about n = 3.1·10^5, so n_2 is absolute but large
  (the paper does not claim a value). Remark 5.8 (exponent up to 3.05) is correct.

### 1.4 Transfers (§3), surgery (§7), obstructions (§8), the gap (§9)
- Propositions 3.1, 3.2, Corollary 3.3, Lemma 3.4, Definition 3.5, Remark 3.6, Lemma 3.7: re-derived, correct. (In
  Proposition 3.2 the count Σ_{j<κn} C(n−1, j) ≤ e^{nH(κ)} follows from (2.2) with N = n; fine.)
- Lemma 7.1, Lemma 7.4 (a)–(f), Lemma 7.6: re-derived, correct (ρ(π) = g − ω_y; (e): D(σ̃) = ω_{y*} − 𝓛(σ) ≤ 0; in Lemma 7.6,
  b − a = 2 would force σ_{a+1} ∈ {y, y*}).
- Independent exhaustive enumerations (own code, SAW counts c_8 = 5916, c_10 = 44100, c_12 = 324932 reproduced):
  Example 7.3: M_8 = 7, |Π_max(ω)| = 19, Φ^D changes only ω_{y*} for both choices of V, |Π_max(ω′)| = 2, σ beats π.
  Example 7.5: 230 and 364 = 210 + 138 + 16; (d) and (e) hold for all paths of those classes; σ is of class (f) with
  W_σ = 5, D = 1, 𝓛 = 0; σ = τ^y for exactly three ω-maximal τ (corners (2,−1), (4,−1), (4,1)); 15 class-(f) paths
  pass through y*, none with π_2, y*, π_4 consecutive; exactly 14 are not τ^z for any maximal τ and free turn z; the
  displayed example is one of them; every class-(f) path has ω-weight 5 and misses exactly y. Remark 7.7: in each of the
  15, the subpath between the visits of π_2 and π_4 contains y* and sites of π in its interior; Lemma 7.6 maps σ to π.
  Example 7.8: confirmed for (a, R, n) = (3,2,8), (3,3,10), (3,4,12), and also (1,2,5), (2,2,7).
- Lemma 8.1 (combs), Proposition 8.3 (tree; Galton–Watson lower bound, Chernoff upper bound) and Proposition 9.1:
  re-derived, correct. Prop. 9.1(b) constant (λ⁴/8)(2/(1−λ) + λ/(1−λ)²) = 0.000814 ≤ 0.00082.
- **Remark 8.2, a false numerical statement (fix F1 below).** The paper says that I(μ) = ln 2 − H(μ) "is smaller than ln φ
  for every μ < 0.94537". The root of I(μ) = ln φ is μ* = 0.94536765…, and I(μ) − ln φ > 0 on (μ*, 0.94537)
  (e.g. +6.7·10^{−6} at μ = 0.94537, +1.5·10^{−7} at 0.9453677). The threshold was rounded to nearest instead of down.
  Harmless for the argument (μ = 17/32 is far below), but the sentence is false as written.
