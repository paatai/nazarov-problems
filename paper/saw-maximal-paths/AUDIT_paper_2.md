# Paper audit 2 — `paper/saw-maximal-paths/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` was not read).
Version audited: `main.tex` md5 `5c31c733159e8ee905f95747d78e1606`, `main.pdf` md5 `618825c75d409b6e9ddd50380af7bc6a`
(both confirmed at the start of the audit), 19 pp.
Scratch code and outputs: `paper/saw-maximal-paths/code_audit2/` (`check_examples.py`, `exact_thmB.c`, `exact_thmB.py`,
`check_constants.py`, `table1.c`, `run_table1.sh`, and the `*.out` files).

## Verdict: PASS WITH FIXES

No mathematical error was found in any theorem, lemma, proposition or proof. Theorems A, B and C, and all supporting
results, were re-derived independently and are correct as stated. The scope statements are accurate: Q1 is declared open
for every law, and the withdrawn conditional assembly S15 does not appear as a result. Two sentences outside the proofs
are false as written and must be corrected. Both are numerical statements in remarks, and neither affects any result.

### Required fixes

**F1. Remark 8.2 (`main.tex` line 742, last sentence of `rem:combs`): a threshold rounded the wrong way.**
The root of I(μ) = ln φ, with I(μ) = ln 2 − H(μ), is μ* = 0.94536765… . Since I is increasing on (½, 1), I(μ) > ln φ
for μ ∈ (μ*, 0.94537); for example I(0.94537) − ln φ = +6.7·10⁻⁶. So "smaller than ln φ for every μ < 0.94537" is false
on that interval.
- Replace `is smaller than $\ln\varphi$ for every $\mu<0.94537$.`
- by `is smaller than $\ln\varphi$ for every $\mu\le0.94536$.`

(The same rounding appears in `STATUS.md`, item 3 of "Items flagged", as "μ < 0.94537". It should be changed to
"μ ≤ 0.94536" when the paper is revised.)

**F2. §9.2, paragraph after Table 1 (`main.tex` line 848): a claim that the paper's own table contradicts.**
For h = 3 the minimum in Table 1 is 1 for both 5×5 and 6×6, with both sources, so it does not grow with the box.
Constructor B's original statement covered only h = 1 and h = 2.
- Replace `On the other hand, at a fixed number of holes the minimum in Table~\ref{tab:enum} grows with the box.`
- by `On the other hand, for $h\le2$ and a fixed source the minimum in Table~\ref{tab:enum} grows with the box, while for $h=3$ it equals $1$ in both box sizes.`

### Optional suggestions (not required)
- O1. §1.1, line 67: "whose common law $\nu$ is supported on a finite set $\Theta\subset\R$ with at least two elements"
  → "whose common law $\nu$ has a finite support $\Theta\subset\R$ with at least two elements". The normalisation
  q := ν({1}) ∈ (0,1) on line 80 is automatic only when Θ = supp ν; otherwise it is an extra assumption. The definition
  c_Θ := 1 − max(Θ∖{1}) also refers to Θ.
- O2. Lemma 3.4, line 323: "; equivalently, if $|\Pimax|\le2^{\delta n}$" → "; in particular, if
  $|\Pimax|\le2^{\delta n}$". The second statement follows from the first, but the converse loses the ceiling, so the
  two are not equivalent.
- O3. Remark 6.1: one could add that the sharper bound Σ_{j≤K} C(n+1, j) ≤ (e(n+1)/K)^K gives a cost of only
  e^{(1/2+o(1))√n} for the positions, so any exponent larger than ½ in Theorem C(c) would suffice. As written, the remark
  is correct for the argument actually given.
- O4. §6, first line: "n ≥ 3" could be "n ≥ 4", because the step (√n/ln n)·(2/n) ≤ 1 hidden in the display fails at
  n = 3 (it equals 1.051 there). This is harmless, because the display is used only for n ≥ n_2, which is above 3·10⁵.
- O5. §1.4, line 162: Nakajima's result also assumes that the passage-time distribution is "useful". One could replace
  "when the weight distribution has an atom" by "when the weight distribution is useful and has an atom".

## 0. Build, metadata, writing rule

- A copy of `main.tex` was compiled in `/tmp/audit2_build` with four `pdflatex` passes, and each pass exited with code 0.
  The log has no LaTeX or package warnings, no undefined references or citations, and no over- or underfull boxes (the
  only match for "warning" is the `infwarerr` package banner). The result has 19 pages and 499555 bytes, like `main.pdf`.
  `pdftotext -layout` gives identical text for the two PDFs, while the binary md5 differs, as expected from embedded
  timestamps. This agrees with STATUS.md ("Build" and "Paper").
- PDF metadata of `main.pdf`: Title is the paper's title, Author is "Curated by Paata Ivanisvili", Creator and Producer are
  empty, and the file contains no engine banner string. The tex has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
  and `pdfauthor={Curated by Paata Ivanisvili}`. The running heads show the same mixed-case line. There is no
  affiliation, address or e-mail.
- The required acknowledgment sentence appears exactly once (`main.tex` line 860, in the unnumbered section
  "Acknowledgments"), verbatim in the required wording. It is the only such mention: a case-insensitive grep of `main.tex`,
  the PDF text, `STATUS.md` and `code/` for company, product and AI-lab names finds nothing else.
- The self-citation [Iva26] has the author line "Curated by Paata Ivanisvili" and the exact title of
  `paper/lpp-weights/main.tex`.

## 1. Probabilistic core, re-derived

Every proof in §§2–9 was read line by line and re-derived independently.

### 1.1 Multi-valued map principle (Lemma 2.4) and its use with n-dependent parameters (Lemma 3.8, §6)
- Lemma 2.4 is exactly [DKNPS, Lemma 6] (source line 394 ff.), with the implicit conditions made explicit: 𝒮(ω) is finite
  and nonempty, 𝓔 ≠ ∅ and ε > 0. The proof is correct: it regroups the pairs (ω, F) by (T(ω,F), F) and then applies (2.4).
- Lemma 3.8 is a non-asymptotic inequality, valid for every n, every u > 0 and every real L ≥ 1. So using it in §6 with
  u = m = ⌈t_n⌉ and L = 2^{t_n}, both depending on n, is legitimate, and no uniformity issue is hidden. I re-derived its
  three ingredients.
  - T maps 𝓔 into 𝓔′. An open path π″ of ω′ satisfies W_{π″}(ω) = n+1 − Σ_{A∩π″}(1−ω_z) ≥ W_π(ω), so π″ ∈ Π_max(ω) and
    N_n(ω′) ≤ |Π_max(ω)| ≤ L. Correct.
  - Condition (2.4). The preimages of (ω′, (π, A)) agree with ω′ off A and differ from 1 on A, so their total mass is at
    most P(ω′)((1−q)/q)^{|A|}, where |A_π| < u/c_Θ, i.e. |A_π| ≤ K_u. Correct. For q ≥ ½ the factor
    max(1, ((1−q)/q)^{K_u}) equals 1 (STATUS item 2: confirmed). This is sharper than DKNPS's ε = p^{δn/c+1}.
  - The count |𝒯(ω′)| ≤ L Σ_{j≤K_u} C(n+1, j) holds because π is one of the at most L open paths of ω′ and A ⊂ π. Correct.
- §6, exponent bookkeeping (STATUS item 2).
  - 92^{−m} ≤ 92^{−t_n} = e^{−4.5218 t_n} ≤ e^{−4.52 t_n}.
  - K_u < m/c_Θ and the second bound of (2.2) give Σ_{j≤K_u} C(n+1, j) ≤ (n+2)^{m/c_Θ}.
  - With m/c_Θ < √n/ln n + 1/c_Θ and ln(n+2) ≤ ln n + 2/n, one gets
    (m/c_Θ) ln(n+2) ≤ √n + 2/(√n ln n) + ln(n+2)/c_Θ, and 2/(√n ln n) ≤ 1 for n ≥ 4 (see O4).
  - Hence the second event has probability at most exp(−√n + t_n ln 2 + 1 + ln(n+2)/c_Θ) ≤ e^{−4t_n} for n ≥ n_0(c_Θ),
    and e^{−4.52t_n} + e^{−4t_n} ≤ e^{−3t_n} once t_n ≥ ln 2.
  - Checked numerically for c_Θ ∈ {1, 0.5, 0.1}: for every tested n ≥ 4 the exact exponent is below the displayed bound.
  The bookkeeping is correct, and n_0 depends only on c_Θ.
- The asymptotic estimates of the source (constructor B) were also re-derived. With s_n := m/c_Θ ~ √n/ln n,
  s_n ln(e(n+1)/s_n) = (√n/ln n)(½ ln n + ln ln n + 1 + o(1)) = ½√n + o(√n), and the cost q^{−s_n} is e^{O(√n/ln n)}.
  The paper instead uses the cruder (n+2)^{m/c_Θ} = e^{(1+o(1))√n} and the exact factor 1 in place of q^{−s_n}. Both are
  valid, and e^{−2√n} absorbs e^{(1+o(1))√n}.
- Corollary 3.9 re-derived (δ is chosen with δ ln 2 + 2H(2δ/c_Θ) + (2δ/c_Θ) ln(1/q) ≤ δ_1/2; K_u ≤ s(n+1) with
  s = 2δ/c_Θ ≤ ½; (n+1)H(s) ≤ 2nH(s)). Theorem B(b) re-derived (m = ⌊δ_2 n⌋ + 1, δ = ½ min(δ_2, cδ_2)). Both correct.

### 1.2 Theorem B(a) / Theorem 4.1 (Peierls via van den Berg–Kesten)
- Step 1 is correct: W_π ≥ n+1 − c(π), since 0 ≤ 1 − ω_z ≤ 1. Step 2 is correct: take the loop erasure of an optimal γ
  and its first n steps; c can only decrease.
- Step 3, re-derived.
  - On {D_n ≥ m}, the level sets L_k = {x closed, D(x) = k}, 1 ≤ k ≤ m, are pairwise disjoint and consist of closed sites.
  - Each L_k meets every path in Λ_n from 0 to S_n. Take the first index i with D(γ_i) ≥ k. The case i = 0 forces k = 1 and
    0 ∈ L_1. The recursion D(γ_{i+1}) ≤ D(γ_i) + 1{γ_{i+1} closed} uses only paths inside Λ_n.
  - The induction E_k = A □ E_{k−1}, with witnesses J = Γ_1 and J′ = Γ_2 ∪ … ∪ Γ_k, is correct. Being a cutset is a
    geometric property, so every configuration that agrees with η on Γ_2 ∪ … ∪ Γ_k keeps those closed cutsets.
  - A = {D_n ≥ 1} is decreasing, and P(A) = 1 − θ_n, because an open path stopped at its first visit to S_n stays in Λ_n.
  - Lemma 2.11 is proved correctly: BK for decreasing events follows via η ↦ 1 − η, and decreasing events are closed
    under □.
  - Everything lives on the finite space {0,1}^{Λ_n}, as BK requires, and θ_n ≥ θ_d(q) is correct.
- Exact check (`exact_thmB.c`). I enumerated all 2^5, 2^13 and 2^25 configurations of Λ_1, Λ_2 and Λ_3 ⊂ ℤ². T_n ≤ D_n
  holds pointwise. P(T_n ≥ m) ≤ P(D_n ≥ m) ≤ (1 − θ_n)^m holds as exact rational functions at q = i/200, i = 1, …, 199,
  for every m. Equality occurs only at m = 1, as it must.
- Lemma 4.2. At p = 0.01 the series Σ_{ℓ≥4}(ℓ−2)e(8e)^{ℓ−1}p^ℓ equals epλ³(2−λ)/(1−λ)² = 0.00081372…, so
  1 − θ_2(q) ≤ 0.0108137 < 1/92 = 0.0108696. Correct, and Corollary 4.3 follows.
- Remark 4.4 (subcritical (Sat)) is correct; for [AV08] see §2.

### 1.3 Theorem C (unconfined case and confining circuit)
- Lemma 2.7 is correct: the breadth-first encoding uses 8s bits with s − 1 ones, binom(8s, s−1) ≤ e(8e)^{s−1}, and
  P(|K(x)| ≥ s) ≤ λ^s/8.
- Lemma 2.9 is correct.
  - (i) The first-entrance argument into U(C) is correct.
  - (ii) Within each family, the 2h row sites and the 2w column sites are distinct, and each site of Γ is at most one of
    each, so |Γ| ≥ h + w ≥ 2√|C|.
  - (iii) |Γ| ≥ 4, and (−j, 0) ∈ Γ with 1 ≤ j ≤ min(w, |Γ| − 2), because a *-path in Γ from L_0 to R_0 has at least j + 1
    steps.
  - (iv) is immediate.
- Corollary 2.10 (the confining circuit) is correct.
  - On {0 open, |C(0)| < ∞, h + w ≥ r}, Γ = ∂^out C(0) is a closed *-connected set of size ℓ ≥ max(r, 4) through some
    (−j, 0) with 1 ≤ j ≤ ℓ − 2. This gives the bound Σ_ℓ (ℓ−2)a(ℓ)p^ℓ.
  - The identity Σ_{ℓ≥r} ℓλ^ℓ = λ^r(r(1−λ)+λ)/(1−λ)² holds, and (t+1)λ^t is decreasing for λ < 1/e.
  - On {N_n ≥ 1, |C(0)| < ∞} one has |C(0)| ≥ n + 1, hence |Γ_0| ≥ h + w ≥ 2√(n+1).
  - The bound is at most e^{−3√n} for n ≳ 1.35·10⁴ (checked), with ln(1/λ) ≥ 1.5257 uniformly in q ≥ 0.99.
- Lemma 5.1 (switches and bumps): Claims 1 and 2 re-derived, correct. The key point is that the support of a switch
  contains π_{j±1}. Then the path parts are disjoint intervals, the first difference occurs at time
  τ + 1 ≤ ⌊n/2⌋ + 2(⌊n/4⌋ − 1) ≤ n − 2, and the prefixes are distinct.
- Remark 5.2 (smaller supports fail) reproduced independently: N_12 = 7, with five paths reaching (2,2) at step 4 and two
  at step 6.
- Lemma 5.3 (U-turn shortcuts) is correct: the spacing i_{j+1} ≥ i_j + 3 keeps the deleted pairs disjoint from all i_{j′}
  and i_{j′} + 3.
- Lemmas 5.4 and 5.5: constants verified. λe^θ = 0.326194, G ≤ 0.172912, ln(1+G) = 0.159490, θ/2 = 0.202733, so the
  difference is 0.043243 ≥ 0.0432; (ln 5 − 1)/20 = 0.030472 > 0.03047. The union bound over disjoint closed *-connected
  sets in Lemma 5.4 is legitimate.
- Walk construction and Lemmas 5.6, 5.7 (STATUS item 1).
  - Validity items (a)–(e) re-derived. In (b), C(0) ⊂ U(K_i) because C(0) is infinite, connected and disjoint from K_i.
    In (c), a closed site *-adjacent to K_i would lie in K_i. Δ(K_i) is connected by (T2) and consists of open sites, and
    |Δ(K_i)| − 1 ≤ 8|K_i|.
  - Lemma 5.6: for x, x+1 ∉ ⋃I_{K_i}, every I_{K_l} lies in (−∞, x−1] (for l < i) or in [x+2, ∞) (for l ≥ i). This gives
    (i)–(iii).
  - Lemma 5.7: the first k with σ_k ≥ τ has σ_k = τ by (ii). Then LE_{k+1} = r_{x+1} with σ_{k+1} = τ + 1, and
    k + 1 ≤ σ_{k+1}.
  - All correct.
- §5.4 (STATUS item 1: do (H), (g1)–(g4) and the constants give (a) as stated for n ≥ 10⁴?): confirmed.
  - (g1) implies (H).
  - Item 1 (far clusters) is correct: min_x K_i ≥ c_i − s_0 + 2 ≥ ℓ + 5.
  - Item 2 is correct: a cluster excludes at most |K| + 3 positions, at most Z_0 clusters meet the initial segment, and a
    closed site (x′,1) excludes at most 2 positions.
  - Item 3 gives τ + 1 ≤ ℓ + 8S < 5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋.
  - With exact integer arithmetic, for every n from 10⁴ to 2·10⁶, I checked: ℓ ≥ 0.096n − 4.3; N_2 ≥ 0.101n − 1.3;
    5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋; the chain ending in #clean ≥ 0.02075n − 3.8; k ≥ n/100 and ⌊n/4⌋ ≥ n/100. The exact
    four-term bound for P(𝒢^c) is at most 0.019·e^{−n/400}. All correct.
- Parts (b) and (c) are correct.
  - (b): h + w ≥ R + 2 on F ∩ {|C(0)| < ∞}; (R+3)λ^{R+2} ≤ (εn+2)λ^{εn+1}; δ_1 = min(ε, 10⁻³) is below 1.5257ε and
    below 1/400.
  - (c): e^{−n/400} + e^{−3√n} ≤ e^{−2√n} holds from about n = 3.1·10⁵. So n_2 is absolute but large; the paper does not
    claim a value.
  - Remark 5.8 (any exponent up to 3.05) is correct.
- The Borel–Cantelli sentence after Theorem C is correct, since Σ e^{−n/400} < ∞.

### 1.4 Transfers (§3), surgery (§7), obstructions (§8), the gap (§9)
- Propositions 3.1, 3.2, Corollary 3.3, Lemma 3.4 (conflict degree ≤ 2d, greedy colouring), Definition 3.5, Remark 3.6 and
  Lemma 3.7 (exponent 2d + 3 + log₂K): re-derived, correct. In Proposition 3.2 the count Σ_{j<κn} C(n−1, j) ≤ e^{nH(κ)}
  follows from (2.2) with N = n.
- Lemma 7.1, Lemma 7.4 (a)–(f) and Lemma 7.6: re-derived, correct. In particular ρ(π) = g − ω_y; in (e),
  D(σ̃) = ω_{y*} − 𝓛(σ) ≤ 0; in Lemma 7.6, b − a = 2 would force σ_{a+1} ∈ {y, y*}.
- Independent exhaustive enumerations with my own code (`check_examples.py`, which reproduces the SAW counts c_8 = 5916,
  c_10 = 44100 and c_12 = 324932):
  - Example 7.3: M_8 = 7 and |Π_max(ω)| = 19. For both choices of V, Φ^D changes only ω_{y*}, |Π_max(ω′)| = 2, and σ
    beats π.
  - Example 7.5: 230 and 364 = 210 + 138 + 16. Properties (d) and (e) hold for all paths of those classes. σ is of class
    (f) with W_σ = 5, D = 1, 𝓛 = 0, and σ = τ^y for exactly three ω-maximal τ, with corners (2,−1), (4,−1), (4,1).
  - Example 7.5, the other class-(f) paths: 15 pass through y*, none with π_2, y*, π_4 consecutive. Exactly 14 are not τ^z
    for any maximal τ and free turn z, and the displayed example is one of them. Every class-(f) path has ω-weight 5 and
    misses exactly y.
  - Remark 7.7: in each of the 15, the subpath between the visits of π_2 and π_4 contains y* and sites of π in its
    interior; Lemma 7.6 maps σ to π (s = 2).
  - Example 7.8: confirmed for (a, R, n) = (3,2,8), (3,3,10), (3,4,12), and also for (1,2,5) and (2,2,7).
  - The comparison with DKNPS Definition 7, item 2 (excursion weight 0 versus π(z_0, z_1) weight 1, excursion ≠ {y*})
    matches the source definition.
- Lemma 8.1 (combs; bijection with V/H words without HH, so G_n = F_n), Proposition 8.3 (tree; Chernoff upper bound and a
  Galton–Watson lower bound with block length L) and Remark 8.4: re-derived, correct.
- Remark 8.2: ln φ = 0.481212 and μ = 17/32 are correct. The threshold sentence is false as written; see F1.
- Proposition 9.1 (a)–(c): re-derived, correct. The constant in (b) is (λ⁴/8)(2/(1−λ) + λ/(1−λ)²) = 0.000814 ≤ 0.00082.
  Remark 9.2 is correct (ln(1/0.99) = 0.01005 ≤ 0.0101).
- Table 1 and §9.2, recomputed with my own unpruned enumerator (`table1.c`):
  - All 5×5 and 6×6 entries for h = 0, 1, 2 match: 824/40/1, 456/90/4, 22144/590/40, 12088/396/36.
  - The minimising hole sets agree with STATUS (7×7 not included): (1,1) for 5×5 corner, h = 1; (2,0), (1,4) for h = 2.
  - h = 3: the 5×5 minima are 1 for both sources (my exhaustive search). The 6×6 entries are 1 by the two explicit
    examples, both reproduced: L_max = 32 and N_32 = 1.
  - The 5×5 example gives L_max = 22 and N_22, N_21, N_20 = 1, 14, 140.
  - Ladders L = 4, 8, 12: N_{L_max} = 4, 8, 12; N_{L_max−1} = 7, 29, 67; N_{L_max−2} = 10, 70, 242.
  - The 7×7 row is reproduced: h = 0 gives 1510446 (L_max = 48), and the hole (1,1) gives L_max = 47 and
    N_47 = 24648. I did not recheck that (1,1) minimises over the other 47 single holes; that minimality rests on the
    writer's recheck (STATUS item 5).
  - The sentence about growth with the box is false for h = 3; see F2.

## 2. Literature, scope and credit

- **DKNPS quote.** The quote is verbatim: it is identical to line 290 of `data/src/P121/exponentially-many-paths-finite5.tex`.
  It sits in Section 1, right after the outline of the proof ("Let us discuss briefly the strategy of the proof…").
- **DKNPS numbering.** The source has one counter for all results (`\newtheorem{lemma}[theorem]` etc.). It gives
  Theorems 1–2, Propositions 3–4, Corollary 5, Lemma 6 (multi-valued map principle), Definition 7, Lemma 8, Lemma 9
  (saturated case), Lemma 10 (nearly saturated; its first part treats x ∉ C_β), Definition 11 (R-good turns), Lemma 12
  (slabs) and Remarks 13–14, and Claims 1–2 are in the proofs of Lemma 9 and Theorem 2. This matches footnote 1.
- **Paper's descriptions of DKNPS.** Every description in the paper matches the source:
  - "length = number of sites" (source line 229);
  - the shield as the set of neighbours of y* off π (line 306);
  - the 2^{k/2} fact in Lemma 8;
  - the Theorem 2 surgery inside the ℓ¹-ball of radius R (lines 686–691);
  - the comparison in Claim 2 of the excursion with π(z_0, y_0);
  - the slabs of Lemma 12;
  - the point-to-point remark (Remark 14, which follows Lemma 12);
  - the companion extension to countable Θ and unbounded weights (line 290).
- **Scope.** Q1 is declared open for every law in the abstract (last sentence), in §1.1 ("We do not know the answer for
  any law ν"), in §1.5 (Scope) and in §10, item 1. The withdrawn conditional assembly S15 is not stated anywhere. Its
  false hypothesis (ML-B) appears only as the cautionary last sentence of Example 7.8, which says that such an attempt
  fails. Theorem A is called a weak form of Q1, and no overclaim was found. (Sat) is said to hold for q < p_c^site and to
  be open for q > p_c^site; both statements are consistent with the results.
- **Credits and closest works.** Each was checked against its abstract or source:
  - Nakajima [Nak19] (arXiv:1709.03647; J. Stat. Phys. 174 (2019) 259–275): exponential growth of the number of optimal
    FPP paths when the distribution has an atom, by the resampling argument of [vdBK93]. Accurate; see O5 for the
    "useful" hypothesis.
  - Zhang [Zha19] (arXiv:1905.12819; title as cited): the number of optimal paths between two distant points on the square
    lattice, with a phase transition between the subcritical and critical cases. Accurate, and correctly called a
    preprint.
  - Lacoin [Lac14a, Lac14b]: the quenched connective constant is a.s. non-random, and it is strictly below the annealed
    one in the planar case and, in high dimensions, for p ∈ (p_c, p_c^{(2)}) with p_c^{(2)} > p_c. Accurate.
  - Garet–Gouéré–Marchand [GGM17]: N_n^{1/n} → constant > 0 a.s. on the percolation event. Accurate.
  - Fukushima–Junk [FJ22] (PTRF 183 (2022), no. 3–4, 1119–1151): the zero-temperature limit of the free energy, with
    rates uniform in the temperature. Accurate.
  - Antunović–Veselić [AV08] (J. Stat. Phys. 130 (2008), no. 5, 983–1009; arXiv:0707.1089v3): exponential decay of the
    cluster size in the regime where all clusters are finite, for site percolation as well. Correctly used in Remark 4.4.
  - Timár [Tim13]: the "in particular" clauses of Lemma 2 and Theorem 4 of arXiv:0711.1713v2 are exactly (T1) and (T2).
  - Gandolfi–Kesten [GK94]: M_n is their greedy path functional and M_n/n → M a.s. Accurate.
  - [BK85], [Hoe63, Theorem 2], [DZ98, §2.2], [AN72, Chapter I] and [Gri99] are used for standard facts, correctly.
  - The novelty claims are hedged ("new as far as we can tell, but each of them is modest"), and the transfers are
    credited to DKNPS.
- **Bibliography.**
  - Confirmed against the publisher or the authors' pages: [DKNPS] (Ann. Probab. 48 (2020), no. 5, 2176–2188), [Nak19],
    [FJ22] and [AV08].
  - Confirmed against arXiv: [Tim13] (arXiv:0711.1713), [Zha19] (arXiv:1905.12819) and [Lac14b] (arXiv:1212.4641, title).
  - [GGM17]: its DOI 10.1214/16-AOP1158 is an Annals of Probability DOI, consistent with Ann. Probab. 45 (2017).
  - Not re-verified online: the page ranges of [BK85], [vdBK93], [GK94], [GGM17], [Lac14a], [Lac14b] and [Hoe63], and the
    book series numbers of [AN72], [DZ98] and [Gri99]. They agree with the standard references as I know them.
  - [Iva26] carries the companion's exact title.
  - Every \cite key resolves, and the build log has no undefined citations.

## 3. STATUS.md flagged items

1. Theorem C follows blind D's route: checked in full (§1.3 above), including (H), (g1)–(g4) and the constants for
   n ≥ 10⁴. Correct.
2. Assembly of Theorem A: the factor max(1, ((1−q)/q)^{K_u}) equals 1 for q ≥ ½, and the exponent bookkeeping is right
   (§1.1). Corollary 4.3 follows from Theorem 4.1 and Lemma 4.2. Correct.
3. Writer's additions:
   - Corollary 1.3: correct.
   - The Borel–Cantelli sentence: correct.
   - The terminology "free/blocked turn": fine.
   - Remark 3.6: correct. The construction needs Π_max(ω) ≠ ∅ and an integer K, and both hold.
   - Example 7.3 with the ℓ¹-ball: reproduced.
   - The proof of Lemma 2.7 (BFS encoding): correct.
   - The proof of Lemma 8.1 (V/H words): correct.
   - The self-contained Galton–Watson proof of Proposition 8.3: correct.
   - Remark 9.2: correct.
   - Remark 8.2: the threshold must be rounded down (F1).
4. Citations: all checked (§2).
5. Numerics: every Table 1 entry and every §9.2 example was rechecked independently. The one exception is the minimality
   of the hole (1,1) in the 7×7, h = 1 entry; its value is reproduced. One sentence must be corrected (F2).
6. Example 7.5 and Remark 7.7 wording about the class-(f) paths: verified exactly by enumeration.

## Re-review of revision 1

**Verdict: PASS.**

Version re-reviewed: `main.tex` md5 `1dbbd7794ca89ec00846f2ab12c8ccb0` (951 lines, 101977 bytes) and `main.pdf` md5
`2098c6ab4a5c947960aea04965b8824f` (19 pp., 499831 bytes), compared with the audited draft in commit ce28f89 (`main.tex`
md5 `5c31c733…`). I read `REVISIONS.md` and the diff of `STATUS.md`, but not `AUDIT_paper_1.md`.

**What changed in `main.tex`.** `git diff ce28f89 -- paper/saw-maximal-paths/main.tex`, read at word level, shows exactly
six edited passages. Each lies within one source line: lines 67, 98, 162, 323, 742 and 848.
- **F1 (Remark 8.2, line 742): applied with my exact text,** `for every $\mu\le0.94536$.` The remark fixes the range
  μ ∈ (Eω_0, 1) = (½, 1), and I is increasing there. The root of I(μ) = ln φ is 0.9453676488…, with
  I(0.94536) − ln φ = −2.2·10⁻⁵, so the new sentence is true. The figures in `REVISIONS.md` agree with my 30-digit
  recomputation. `STATUS.md`, item 3 of "Items flagged", now reads "μ ≤ 0.94536 (the root … is 0.9453676…)".
- **F2 (§9.2, line 848): applied with audit 1's text, which is correct.** The new text reads "for a fixed number
  $h\le2$ of holes the minimum in Table~\ref{tab:enum} grows with the box; for $h=3$ it is $1$ in both the $5\times5$ and
  the $6\times6$ box". Against Table 1, which I recomputed in the first audit:
  - Each column h ≤ 2 grows for each source: 824 < 22144 < 1510446, 456 < 12088, 40 < 590 < 24648, 90 < 396, 1 < 40
    and 4 < 36.
  - It also grows across sources: every 6×6 entry exceeds every 5×5 entry in the same column.
  - All four h = 3 entries are 1, and the 7×7, h = 3 entry is blank.
  The sentence still fits its paragraph.
- **The other change (§1.1, line 98) is correct.** The new text reads "the analogue of \Sat{} is the case of
  \cite[Theorem~1]{DKNPS} with Bernoulli weights, restricted to the event that an open path exists".
  - On {N⃗_n ≥ 1} the directed maximal paths are exactly the open ones. So the Bernoulli case of DKNPS Theorem 1, restricted
    to that event, is P(1 ≤ N⃗_n ≤ 2^{δn}) ≤ e^{−δn}, the directed (Sat).
  - The unrestricted theorem is stronger, so the old wording was imprecise.
  - The second clause, "the point-to-point version is [DKNPS, Lemma 9]", is accurate. Lemma 9 (source line 474) bounds
    P(W_max^{(x)} = ‖x‖+1 and |Π⃗_max^{(x)}| ≤ 2^{δ_1‖x‖}), the same restriction to the existence of an open path, now from
    0 to x.
- **Optional suggestions O1, O2 and O5 are applied exactly as I intended.**
  - O1 (line 67): "has a finite support $\Theta$". It is consistent with the abstract ("taking finitely many values") and
    with every later use of Θ.
  - O2 (line 323): "; in particular, if".
  - O5 (line 162): "is useful and has an atom".
- **O3 and O4 are not applied.** Remark 6.1 is unchanged, and §6 still says n ≥ 3. That is acceptable: both are optional,
  and the display concerned is asserted only for n ≥ n_2.
- **Nothing else changed.** Apart from these six passages, no statement, proof, constant, label, citation or bibliography
  entry changed. `code/` is unchanged.
  - The PDF word diff against revision 0 contains only the six revisions, plus superscripts and subscripts that pdftotext
    extracts in a different order where lines reflowed.
  - All 19 pages end with the same line as in revision 0.

**Build and metadata.** A copy of `main.tex` was compiled in `/tmp/audit2_rev1_build` with four `pdflatex` passes.
- Each pass exited with code 0.
- The log has no warnings (the only match is the `infwarerr` banner), no over- or underfull boxes and no undefined
  references or citations, and the text has no `??`.
- The result has 19 pages and 499831 bytes, and its `pdftotext -layout` output is identical to that of the committed
  `main.pdf`. The binary md5 differs because of timestamps.
- Metadata: Author "Curated by Paata Ivanisvili", Title as in the paper, Creator and Producer empty, and no engine banner.

**STATUS.md.** It now lists both md5 values of revision 1 (with line count and sizes), and they match the files. The md5
values of revision 0 are kept for reference.

**Other checks.** The required acknowledgment sentence is unchanged: line 860, the only such mention. Each proper name in
it occurs exactly once in `main.tex` and once in the PDF text. A grep of `main.tex`, the PDF text, `STATUS.md`,
`REVISIONS.md` and `code/` finds no company, product or AI-lab name. No file in the paper directory exceeds 1 MB.
