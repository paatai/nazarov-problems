# Paper audit 2 — `paper/rademacher-exponent/main.tex`

**Status: PASS WITH FIXES.** I found no mathematical error in any stated result. I re-derived every lemma, proposition and
theorem with its constants. The 14 items beyond the verified list are all fully proved, and the only heuristic (Heuristic 7.7)
is labelled as one. The scope (2 ≤ κ* ≤ 4 proved; κ* open; κ* ≤ 3 only conditional) is the same in the abstract, the
introduction and Section 8. Hygiene and compilation pass. Four local fixes are required:
- a notational slip in the lower-bound example, inherited from NNS;
- one overstatement in §1.3;
- the Tao–Vu attribution;
- one categorical wording in §7.

None of them changes a statement.

- Auditor: paper auditor 2, 2026-12-07/08. I did not open `AUDIT_paper_1.md`.
- Order of work:
  1. I read `main.tex` and `main.pdf` in full as a referee, from the paper alone.
  2. Then I read `STATUS.md` (the 14 items).
  3. Then I checked the sources (NNS TeX in `data/src/P090/`; downloads in `/tmp/audit2`).
  4. Only at the end did I read `targets/rademacher-exponent/AUDIT.md`, `NOTE.md` and the fix list of `audit_hostile.md`.
- Scripts: `code_audit2/spot_checks.py` (single-threaded, numpy) produced 26 of 26 PASS. Its output is in
  `code_audit2/spot_checks.txt`.

## 1. Required fixes

Line numbers refer to `main.tex`, page numbers to the compiled PDF (16 pp.).

### Mathematical

| # | Location | Problem | Fix |
|---|---|---|---|
| M1 | §1.5, "The bounds 2 ≤ κ* ≤ 6" (l. 136, p. 3), and Remark 7.6(iii) (l. 725, p. 15) | f_N = Σ_{\|n\|≤N} ξ_n a_n e(2nθ) is not in L²_RF under the paper's own basis φ_k = ξ_k e(kθ). The sign at frequency 2n must be ξ_{2n}; for example ξ_1 e(2θ) is orthogonal to L²_RF. The slip is copied from [NNS, §4], which writes the same formula. All computations survive the fix, because (ξ_{2n})_{\|n\|≤N} has the same law as (ξ_n)_{\|n\|≤N}. | Write f_N = Σ_{\|n\|≤N} a_n φ_{2n} (= Σ ξ_{2n} a_n e(2nθ)), and let X_N be the event ξ_{2n} = 1 for all \|n\| ≤ N. Optionally add "([NNS] write ξ_n)". μ(E_N), ‖f_N‖ and the ratio are unchanged. |

### Scope

| # | Location | Problem | Fix |
|---|---|---|---|
| S1 | §1.3, last sentence (l. 130, p. 3) | "Since Theorem 1.3 is sharp up to the constant, the bad subspace cannot be taken smaller, and a further improvement has to come from a larger gain per step." This is too strong in two ways. First, the sharpness of Proposition 3.3 concerns the threshold μ(E)/2 (more generally, thresholds ≍ μ(E)). Second, the end of §7 (l. 743) names a second route, "a cost per step of order exp(O(n)) instead of exp(O(n log 1/μ))", and Proposition 7.5(c) is a cost statement. As written, §1.3 contradicts §7. | "Since Theorem 1.3 is sharp up to the constant, the bad subspace for the threshold μ(E)/2 cannot in general be taken smaller, and within this scheme a further improvement has to come from a larger gain per step or a cheaper step; this is discussed in Section 7." |

### Citation

| # | Location | Problem | Fix |
|---|---|---|---|
| C1 | §1.5 "Tools" (l. 138, p. 3) and Remark 3.6 (l. 376, p. 8) | **Statement.** "The projection lemma of Tao and Vu [TV]" names no statement of [TV]. The relevant one is [TV, Lemma 2.2]: concentration of dist(X, W) near √(n − d) for a fixed subspace W of **R**ⁿ, 1 ≤ d ≤ n − 4, X a random ±1 vector. **Real subspaces.** [RV, Corollary 3.1] is also about a subspace of **R**ⁿ. Remark 3.6 says that the concentration of projections onto a d-dimensional *complex* subspace "is the subject of" these results, which reads more into both sources than they state. **Talagrand.** [TV] prove Lemma 2.2 with Talagrand's inequality as given in Talagrand, *A new look at independence*, Ann. Probab. 24 (1996) 1–34 (their ref. [12]), not with [Ta] (IHÉS 1995). Citing [Ta] is acceptable as the original source of the inequality, but "derived there from … [Ta]" suggests it is TV's reference. **Priority.** "Bounds of this kind go back to" is a priority claim that we cannot support. | In §1.5: "bounds of this kind for real subspaces appear, for example, in [TV, Lemma 2.2] (distance from a random sign vector to a fixed subspace, proved there with Talagrand's convex-distance inequality, see [Ta]) and in [RV, Corollary 3.1], where they are deduced from the Hanson–Wright inequality". In Remark 3.6, add "for real subspaces" and the pointer "[TV, Lemma 2.2]". Optionally add the 1996 Talagrand paper as a reference. |

### Presentation

| # | Location | Problem | Fix |
|---|---|---|---|
| P1 | After the proof of Lemma 7.3 (l. 686, p. 14) | "The structure of E assumed in Lemma 7.3 is not preserved by the step, so the lemma cannot be iterated" is stated as a fact but is not proved. What is true and evident is that it *need not* be preserved: the white intervals can merge arcs and break the "lengths in [ℓ, 2ℓ], gaps ≥ ℓ" structure. | "The structure of E assumed in Lemma 7.3 need not be preserved by the step, so the lemma cannot be iterated as it stands." |

### Optional (recommended, not required)

| # | Location | Suggestion |
|---|---|---|
| O1 | Remark after Definition 2.3 (l. 193, p. 4) | "the function D of [NNS, §2.16]": D is *defined* in [NNS, §2.9] and only recalled in §2.16. Use "[NNS, §2.9] (recalled in §2.16)". |
| O2 | Abstract (l. 54) | "the corresponding subspace in the original argument has dimension of order log²(2/μ(E))": [NNS] only *bound* its dimension by C′p²μ^{−1/p}, which is ≍ log² at best. §1.2 (l. 123) says this correctly. Suggest "whose dimension in the original argument is bounded by a quantity of order log²(2/μ(E))". |
| O3 | Remark 3.6 (l. 376) | "tr Re M = d" holds for the untruncated matrix M_{kℓ} = Σ_j a_{jk}e(kθ)·conj(a_{jℓ}e(ℓθ)), k, ℓ ∈ ℤ (the orthogonal projection onto the span of the vectors (a_{jk}e(kθ))_k). In the proof of Lemma 3.1, M = UU^* is the truncated matrix (\|k\| ≤ N), with trace d_N. Say which matrix is meant. |
| O4 | Lemma 5.3 and Proposition 5.5(a) | When D(min{ψ(x), 9/10}) = ∞ and ∫_E\|f − b\|² = 0, the displayed inequality is of the form ∞·0. State that (a) is trivial when the right-hand D is infinite. (b) is unaffected: backward induction from D(9/10) ≤ 2 gives finiteness. |
| O5 | Proposition 7.5(b), proof (l. 711) | Note that ν_{j+1}/ν_j ≥ 1 + c log^{−α}(12/ν), so the first s with ν_s ≥ 9/10 exists. Also note that the last interval [ν_{s−1}, ν_s] lies below 9/8, where log(12/ν_j) ≤ 2 log(12/x) still holds. |

## 2. Details

### 2.1 Compilation and hygiene: PASS

- **Compilation.** Three `pdflatex` runs in a `/tmp/audit2` copy give 16 pages and no warnings: no undefined references or
  citations, and no overfull or underfull boxes (`grep -c "Overfull\|Underfull\|undefined" main.log` returns 0). The text of the
  fresh PDF is identical to the committed `main.pdf`.
- **Author line and metadata.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no `\address`, `\email` or `\thanks`.
  - PDF Author field (fresh and committed PDFs): "Curated by Paata Ivanisvili". Creator and Producer are empty.
  - The running heads show the same string.
- **Acknowledgment** (l. 760): character for character the prescribed sentence. It is the paper's only occurrence of any company,
  AI-lab or product name. A grep for the usual names finds nothing else in `main.tex`.
- **Rendering.** The title page, Table 1 and the reference page render cleanly at 70 dpi.
- **Paper's own script.** `code/check_constants.py`, run in a `/tmp` copy, reproduces `code/check_constants.txt` byte for byte
  (ALL PASS).

### 2.2 Referee pass: statement-by-statement verification

Every item below was re-derived by hand. "✓" means the proof is complete and the constants as printed are correct.

**§2 Preliminaries**
- **Lemma 2.1, Lemma 2.2, Definition 2.3** ✓.
  - The identities (1_E)_t = 1_{E−t} and ∫_{E−t}\|g_t\|² = ∫_E\|g\|² hold.
  - μ(E \ (E − t)) = Δ_t(E).
  - D is non-increasing, and (Q, φ_0, 0) gives D ≥ 1.
  - D coincides with the D of [NNS, §2.9].
- **Lemma 2.4** ✓. ‖A_E‖ ≤ (ν′ − ν′²)^{1/2} ≤ 0.3 and \|⟨f, 1_E b⟩\| < ‖f‖²/20, so ∫_E\|f − b\|² ≥ (0.9 − 0.3 − 0.1)‖f‖². (The
  "‖b‖‖f‖²" typo that the hostile audit flagged in the constructor's note does not occur in the paper.)
- **Theorems 2.5 and 2.6** are faithful (§2.4).
- **Theorem 2.7** is exactly [RV, Theorem 1.1].
- **Hoeffding (2.4)** ✓. Take a_k = −\|v_k\|, b_k = \|v_k\|; [Ho, Theorem 2] gives exp(−s²/(2Σv²)) per side. The passage to infinite
  sums through s′ ↑ s is correct.
- **Lemma 2.8** ✓.
  - (a): each of Re f and Im f is a Rademacher sum with variance proxy ≤ ‖f‖², at level λ‖f‖/√2, giving 2e^{−λ²/4} each.
  - (b): ηs_0 + 16e^{−s_0/4} with s_0 = 4 log(4/η) equals 4η(1 + log(4/η)).

**§3 Dimension lemma**
- **Lemma 3.1** ✓. Truncate to \|k\| ≤ N and set M = UU^*. Then:
  - 0 ≤ U^*U ≤ I, ‖M‖ ≤ 1 and ‖M‖²_HS = tr(U^*U)² ≤ d;
  - K^N = ξᵀ(Re M)ξ, because Im M is antisymmetric;
  - ‖Re M‖ ≤ ‖M‖, ‖Re M‖_HS ≤ ‖M‖_HS, and E = tr Re M = d_N ↑ d.

  With t = d/4 − 2δ, the event K^N < 3d/4 + δ implies \|K^N − d_N\| > t. The L¹ truncation error vanishes, and as δ → 0,
  min(d/(16K⁴), d/(4K²)) ≥ d/(16K_1). Hence c_0 = min{1, c_HW/(16K_1)} works.
- **Theorem 1.3, upper bound** ✓. For any d-dimensional W ⊂ W_E, ∫_E K_W = Σ⟨T_E g_j, g_j⟩ < dν/2. The inequality is strict
  because the spectral measure lives on [0, ν/2). Also ∫_E K_W ≥ (3d/4)(ν − 2e^{−c_0 d}). Together these give ν/4 < (3/2)e^{−c_0 d},
  i.e. d < c_0^{−1} log(6/ν). This applies to every finite-dimensional W ⊂ W_E, so dim W_E is finite.
- **Corollary 3.2** ✓. V = W_E + span{P(1_E b)}. For g ⊥ V the cross term vanishes, so ∫_E\|g − cb\|² ≥ (ν/2)‖g‖². An integer
  below x is at most ⌊x⌋.
- **Proposition 3.3 (sharpness)** ✓. On A_d, g = Σc_j ξ_{2j} e(2jθ)(1 − e(θ)), and given A_d the signs ξ_{2j} are still i.i.d. Then
  ∫_{−1/4}^{1/4}\|1 − e(θ)\|² dθ = 1 − 2/π and ‖g‖² = 2Σ\|c_j\|², so ∫_E\|g\|² = (1 − 2/π)ν‖g‖² exactly, with ν = 2^{−d−1}. By min–max,
  dim W_E ≥ d, and hence c_0^{−1} ≥ 1/log 2. Exact enumeration over 2^{2d} sign patterns (d ≤ 4) gives a ratio of 0.3633803
  against 1 − 2/π.
- **Remark 3.4** ✓. The factor is 1 − sin(2πε)/(2πε) ≤ 1 − 2/π for ε ≤ 1/4.
- **Remark 3.5** ✓. K_H = d − cos(2πθ)Σξ_{2j}ξ_{2j+1}, and the bound ⅓·2^{−d} holds (it is crude: the numerical values are much
  larger for small d).
- **Remark 3.6**: see C1 and O3.

**§4 Machinery**
- **Definition 4.1 and Lemmas 4.2–4.4** match [NNS, Lemmas 2.1–2.3] (see §2.4).
- **Remark 4.5** is a correct reading of the NNS appendices.

**§5 Proof of Theorem 1.1**
- **Lemma 5.1** ✓ (N1)–(N4). (N3) at B = 2000: 160(1 + log 8000)/2.59 + 240 = 856.97 < 857. On a log-grid of x ∈ [e^{−2000}, 0.9)
  the minimum slack is about 3.5·10³. (N4) BL ≤ n ≤ 2BL holds since L ≥ log(40/3) > 1.
- **Lemma 5.2** ✓.
- **Lemma 5.3** ✓.
  - The choice of s_0 and τ = s_0/n is correct.
  - The union bound gives μ(⋂_k(E − kt)) ≥ x/2.
  - Lemma 4.4 applies with Δ ≥ x/(2n), giving μ(Ẽ) ≥ x + x/(4n) = ψ(x).
  - For L_1(x), I checked (4C_S n⁵/x²)^{2n+1}(1 + 4(n+1)/x) and then log L_1 ≤ 6Bβ L².
  - The ε-limit is legitimate: the right-hand side does not depend on Ẽ.
- **Lemma 5.4** ✓.
  - P(Ω_1) > x/2 comes verbatim from NNS §2.14, valid for n ≥ 2.
  - Lemma 2.8(b) controls the short-section part, and (N3) gives the bookkeeping 0.45 − 0.002 − 0.1 ≥ 1/3.
  - (19/20)² ≥ 0.9.
  - The result ‖f‖² ≤ (3/x)∫_E\|f − b\|² holds.
- **Proposition 5.5** ✓.
  - (a): admissible sets of measure y ≥ x are handled through n(y) ≤ n(x) and monotonicity of D.
  - (b): each step contributes ≤ C_L L(x_j)² ≤ 80B C_L ∫_{x_j}^{x_{j+1}} L³ dx/x, which sums to ≤ 20B C_L log⁴(12/ν).
  - Simulating the actual recursion for ν = 10^{−2}, 10^{−4}, 10^{−8} gives a sum of about 5% of the bound.
- **Theorem 1.1** ✓. C = 4 + 3.6⁴·20BC_L, using log 12/log 2 = 3.585 ≤ 3.6 and (log 2)^{−3} = 3.003 ≤ 4.
- **Corollary 1.2** ✓.
  - (a) follows with b = 0.
  - (b) uses E = {\|f − b\| < e^{−λ}‖f‖}, with c = (2/C)^{1/4}.
  - (c) uses the layer-cake formula with Γ(y) ≤ 2(2y)^{y−1} and (log u)^p ≤ (p/(2e))^p u². The constant is C′ = 16/c + 1.
  - The bound C exp(−cλ^{1/6}) that (b) improves does follow from [NNS, Corollary 2.2] by Chebyshev's inequality.
- **Table 1** matches NNS §§2.3–2.16. Khinchin is used in NNS only in §§2.10, 2.11 (where NNS call it "not essential") and 2.15,
  all of which are replaced here.

**§6 Few frequencies**
- **Proposition 6.1** ✓.
  - p_ω = f(ω,·) − b(ω) has at most N + 1 frequencies.
  - ‖p_ω‖_{L²(T)} ≥ ‖f‖ − \|b(ω)\| ≥ (19/20)‖f‖, by Lemma 2.1(a).
  - The L² Turán lemma on [0, 1) with n = N + 1 terms gives the exponent 2n − 1 = 2N + 1.
  - Jensen's inequality for u ↦ u^{2N+1} finishes the proof; A ≥ 2 keeps u ≤ 1.
- **Remark 6.2** ✓. With b = 0 the problem is spectral. f = f_1 + f_2 with f_1 ∈ W_E and f_2 ⊥ W_E gives
  (ν/2)‖f_2‖² ≤ ⟨T_E f_2, f_2⟩ ≤ ⟨T_E f, f⟩ ≤ δ‖f‖², using orthogonality of the spectral pieces. The coefficient count follows
  from Proposition 6.1.

**§7 Towards κ* ≤ 3**
- **Lemma 7.1** ✓. Both n ≥ n_σ(μ) and n ≤ 2σB log(12/μ) are compatible, since n_σ ≤ σBL + 1. β′ = log C_S + 3 log(2B) + 6.5 and
  C_9 = 5Bβ′ + β′.
- **Example 7.2** ✓.
  - (a) Δ_s(E) ≤ ημ(E) for all s.
  - (b) ⋂_{k≤n}(E − kt) = ∅ when {qt} ∈ [2/n, η/2), because the progression has gaps < η/2 and covers a hole of length η/2.
  - t = 2/(nq) is admissible, and n ≥ 9 is forced by η ∈ (4/n, 1/2].
  - The paragraph after the example (n ≥ 10, η = 5/n) is correct.
- **Lemma 7.3** ✓. The disjoint intervals after the arcs give Δ_{ℓ/2} ≥ μ/4. The progression condition holds. μ ≤ 2/3 ensures
  9μ/8 ≤ 1. The constant (16C_S n³/μ²)^{2n+1}(1 + 4(n+1)/μ) gives C_10.
- **Problem 7.4 / (7.1)** is labelled open. The reduction from the spreading statement (with A_0 enlarged) is correct.
- **Proposition 7.5** ✓.
  - (a): s ≤ log(1/ν)/log(1 + c) + 1, so the total is ≤ C log³.
  - (b): c ≤ 1/4, x ≤ (5/4)ν_j, and log(12/ν_j) ≤ 2 log(12/x) for x ≤ 9.6. The sum is ≤ 5·2^α/(c(3+α)) log^{3+α}.
  - (c): s ≤ log_2(1/ν) + 1, so the total is ≤ C log².
- **Remark 7.6** ✓.
  - (i) and (ii) follow from Proposition 6.1 and Lemma 7.3.
  - (iii): \|sin 4πu\| ≤ 2\|sin 2πu\| gives the factor 2^{4N+1} ≤ μ(E)^{−2} for s ≤ 1/8 (after fix M1).
  - (iv): for Gaussian coefficients, \|f(·,θ)\|² ~ Exp(mean ‖f‖²). The bathtub principle gives ∫_E\|f\|² ≥ ‖f‖²∫_0^ν log(1/(1−u)) du
    ≥ (ν²/2)‖f‖².
- **Heuristic 7.7** is clearly labelled "a heuristic discussion, not a proof", and its conclusions are stated conditionally.

**§8 Open problems** are consistent with the above.

### 2.3 The 14 items beyond the verified list (`STATUS.md`)

All 14 are fully proved, or are a correct reading of a source.

| # | Item | Verdict |
|---|---|---|
| 1 | Lemma 5.4 / 5.1 hybrid long-sections argument; (N3) with 857; 0.45 − 0.002 − 0.1 | proved ✓ (numerics in `spot_checks.txt`) |
| 2 | ε-limit device and the y ≥ x case (Lemma 5.3, Prop 5.5(a)) | proved ✓ (O4 optional) |
| 3 | Remark 6.2 and its uses in §1.4 and Problem 8.2 | proved ✓ |
| 4 | Example 7.2 and the paragraph after it | proved ✓ |
| 5 | Remark 7.6(iv), Gaussian analogue | proved ✓ |
| 6 | Remark 7.6(iii), doubling of the NNS example | proved ✓ (after M1) |
| 7 | Prop 7.5(b), (c) | proved ✓ (O5 optional) |
| 8 | Remark 3.5 | proved ✓ |
| 9 | Remark 3.4 and c_0^{−1} ≥ 1/log 2 | proved ✓ |
| 10 | Cor 1.2 / §5.6 constants | proved ✓ |
| 11 | Lemma 7.1 constants C_9, β′ and the D-forms (also C_10 in Lemma 7.3) | proved ✓ |
| 12 | Lemma 2.8, with Hoeffding for infinite sums | proved ✓ |
| 13 | Remark 4.5 (NNS slips) and the §1.5 misprint | correct reading of NNS ✓ (see §2.4) |
| 14 | C_L = 6Bβ, 20BC_L, 3.6, (log 2)^{−3} ≤ 4, (19/20)² | proved ✓ |

### 2.4 Sources and citations

**NNS: arXiv:1301.0529 v1, the only version; TeX in `data/src/P090/`.**
- The quotation of Theorem 1.1 and the remark after it is verbatim from §1.2, p. 3.
- Theorem 2.1 is in §2.2, p. 6, with b ∈ L^∞(Ω) and ‖b‖_∞ < ‖f‖_2/20.
- Corollaries 1.2 and 2.2 give (Cp)^{6p}.
- Theorem 1.3 and Kahane's question "[4, p. xii]" are reproduced faithfully.
- The subsection numbers used in the paper (§2.8 Zygmund's premise, §2.9 large sets and D, §2.10 HS, §2.11 V_{E,b}, §2.12 (C_τ),
  §2.13 (C_E), §2.14, §2.15, §2.16) match the arXiv PDF.
- §4 prints T_N = [−e^{CN}, e^{CN}], so the paper's parenthetical is correct. §4 also writes ξ_n (M1).
- Lemmas 2.1–2.3 are stated with the constants used in Lemmas 4.2–4.4.
- The appendices impose no relation between n, τ, ε and μ(E).
- Lemma C.1 states M^{2n+1} where the proof gives M^{2n}, and M ≤ 16n/Δ.
- §2.12 is non-strict ("≤ ϰ").
- The (II_a) step of §2.15 uses n ≳ p²μ^{−1/p}.

All of Remark 4.5 is therefore a fair reading.

**Nazarov 1993** (mathnet full text; pages rendered from the scan):
- Theorem 1.5 is the Turán lemma with (316/μ(E))^{n−1} on [−½, ½], followed by the linear-substitution remark.
- Ch. III, Lemma 3.3 is the L² form with (Aμ(I)/μ(e))^{n−½}.
- Theorems 2.5 and 2.6 of the paper are faithful.

**Other cited statements:**
- [RV]: Theorem 1.1 is exactly the paper's Theorem 2.7. Corollary 3.1 concerns the distance to a subspace of **R**ⁿ and is derived
  through their Theorem 2.1 from HW (see C1).
- [TV]: Lemma 2.2 is for real W with 1 ≤ d ≤ n − 4. It is proved through Talagrand's inequality, citing Ann. Probab. 1996. The
  name "projection lemma" does not appear (C1).
- [Ni]: the thesis (Tel Aviv University, 2013) contains "(probably) not the best possible".
- [NNS16]: §2.3, Lemma 1 gives (Cp)^{6p} and C exp(−cλ^{1/6}) "by Chebyshev's inequality".
- [LWYY]: the log⁶ T(r, f) terms are present.
- [Ho, Theorem 2] is the bound for a_i ≤ X_i ≤ b_i, which is what is used.
- [Ka, p. xii] could not be checked against the book itself (no access). It agrees with NNS's citation.

**Bibliographic data.**
- Crossref confirms all eight DOIs with the stated volume, issue and pages: NNS, NNS16, LWYY, HW, Ho, RV, Ta and TV.
- Mathnet confirms NNS (Algebra i Analiz 25:3 (2013) 147–184) and Nazarov (Algebra i Analiz 5:4 (1993) 3–66; St. Petersburg
  Math. J. 5:4 (1994) 663–717).
- The arXiv identifiers 1301.0529, 1507.02340, 1310.7542 and 2012.07453 resolve to the stated works.
- No reference is invented.

### 2.5 Scope and novelty: PASS (after S1)

- **Abstract**: power 4 proved; the doubling lemma "would give the power 3".
- **Corollary 1.2(a)**: 2 ≤ κ* ≤ 4.
- **§7**: (7.1) is posed as Problem 7.4, and Proposition 7.5 is conditional.
- **§8**: Problem 8.1 ("Is κ* ≤ 3?") and Problem 8.2 are open.
- **Novelty** is hedged: "as far as we can tell from the works citing [NNS] (about thirty)" and "we have not found Theorem 1.3 …
  in the literature". Lemma 3.1 is credited as "known in substance".
- **Literature check.** Two independent web searches (2026-12-07) found no improvement of the exponent 6.
- **Remaining inconsistency**: the §1.3 sentence fixed by S1.

### 2.6 Comparison with the target folder (done after the referee pass)

`targets/rademacher-exponent/AUDIT.md` (coordinator, 2026-12-07) records the verified results:
- κ* ≤ 4 with random constants, together with the log-integrability corollaries;
- the dimension lemma, with its sharpness;
- exponent 2 for few frequencies;
- N080 recorded as PARTIAL.

The paper claims exactly this, plus the 14 proved additions. The two fixes of the hostile audit are already in the paper:
- the range of n in the relaxed lemma is now Lemma 7.1(ii), with n ≤ 2σB log(12/μ);
- the ‖b‖‖f‖ typo does not occur in Lemma 2.4.

The blind reconstruction's two repairs (the bad subspace defined through T_E, and the long-sections step redone with n ≳ log(2/μ))
are the paper's Corollary 3.2 and Lemmas 5.1/5.4. `NOTE.md` uses a shifted NNS subsection numbering (for example "§2.7 Zygmund's
premise"). The paper uses the correct arXiv numbering.

### 2.7 Numerics (`code_audit2/`)

`spot_checks.py` is single-threaded. It covers:
- the (N3) constant and grid;
- the Lemma 5.4 bookkeeping, and 3.6 and (log 2)^{−3};
- the Prop 5.5(b) recursion against its bound (three values of ν);
- Prop 3.3 by exact enumeration (d ≤ 4), and the Remark 3.4 factor;
- Remark 3.5 (d = 4, 8, 12);
- a Monte Carlo of Lemma 3.1 for random W (a sanity check only; c_0 is not estimated);
- Example 7.2(b), and the Lemma 7.3 progression and gain on random arc configurations;
- Remark 7.6(iii) and (iv);
- the Γ and log-power bounds of Cor 1.2(c), the Lemma 2.8(b) integral, and log(15/x) ≤ 2 log(12/x).

Result: 26/26 PASS. The numerics are evidence only; every item above was also checked by hand.

## Re-review of revision 1

**Verdict: PASS** (2026-12-08). All four required fixes are applied correctly. The two added scope sentences are correct.
The paper builds cleanly from `main.tex`, and every md5 value matches. No required fix remains.

I read `REVISIONS.md`, `STATUS.md` and the revised `main.tex`/`main.pdf` (commit ac22af1, which equals the working tree). I did
not open `AUDIT_paper_1.md`.

### Required fixes of this audit

| Fix | Location in revised `main.tex` | Check |
|---|---|---|
| M1 | §1.5, l. 136; Remark 7.6(iii), l. 725–729 | **New text.** f_N = Σ_{\|n\|≤N} a_n φ_{2n} = Σ ξ_{2n} a_n e(2nθ), with the note "(in [NNS] the sign at the frequency 2n is written ξ_n)". X_N is the event ξ_{2n} = 1 for all \|n\| ≤ N. **Why it is right.** f_N is now in L²_RF, and f_N = g_N on X_N × T. P(X_N) = 2^{−(2N+1)}, since the indices 2n are 2N + 1 distinct integers. So μ(E_N) ≥ e^{−C′N}, ‖f_N‖² = ∫\|g_N\|², and the ratio are unchanged. **Remark 7.6(iii)** uses only f_N = g_N on X_N × T and μ(X_N × [−s, s]) = 2^{−2N−1}·2s. Both still hold, so the remark remains consistent. ✓ |
| S1 | §1.3, last sentence, l. 130 | The suggested wording is used verbatim: "the bad subspace for the threshold ½μ(E) cannot in general be taken smaller, and within this scheme a further improvement has to come from a larger gain per step or a cheaper step". This is now consistent with the end of §7 (l. 743) and with Proposition 7.5(c). ✓ |
| C1 | §1.5 "Tools", l. 138; Remark 3.6, l. 376 | **§1.5.** It cites [TV, Lemma 2.2] and says "for real subspaces". Talagrand's convex-distance inequality is cited as "see [Ta]". "Appear, for example, in" makes no priority claim, and "projection lemma" is gone. **Remark 3.6.** It now reads "For real subspaces, concentration of the norm of such projections around √d (equivalently, of the distance to the orthogonal complement) is proved in [TV, Lemma 2.2] … and in [RV, Corollary 3.1]". The equivalence ‖P_V ξ‖ = dist(ξ, V^⊥) is correct. [TV, Lemma 2.2] with W = V^⊥ gives concentration near √d. Its hypothesis 1 ≤ dim W ≤ n − 4, i.e. d ≥ 4, is harmless in a credit remark. ✓ |
| P1 | After Lemma 7.3, l. 686 | Now reads "need not be preserved by the step, so the lemma cannot be iterated as it stands". ✓ |

### Other changes

- **Abstract.** "Thus the optimal power κ* in this inequality satisfies 2 ≤ κ* ≤ 4; its exact value remains open." This is
  correct. The lower bound is the NNS remark quoted in the preceding sentence, and the upper bound is Theorem 1.1.
  - Note (not a required fix): "this inequality" is the version with random constants, while §1.1 defines κ* through (DI_κ)
    with b = 0.
  - b = 0 is admissible, and Theorem 1.1 covers every admissible b. So both optimal powers lie in [2, 4] and both are open, and
    the sentence is true under either reading.
- **§1.2.** "The exact value of κ* remains open; see Section 8." This is correct. `\ref{sec:open}` resolves to Section 8
  ("Open problems").
- **Nothing else changed.** The diff d5460f6..ac22af1 of `main.tex` consists of exactly these seven edits (14 changed lines).
  The optional suggestions O1–O5 were not taken. They remain optional and do not affect the verdict.

### Build, hygiene and md5

- **Build.** I ran `pdflatex` three times on a fresh copy in `/tmp/audit2_rev1`.
  - Each pass exits 0, giving 16 pages and 529,783 bytes.
  - `main.log` has no LaTeX warnings, no undefined references or citations, and no overfull or underfull boxes. The only grep
    hit for "warning" is the description line of the `infwarerr` package.
  - `pdftotext` of the fresh PDF is identical to that of the committed `main.pdf`.
- **Hygiene.**
  - PDF Author is "Curated by Paata Ivanisvili", and `\author` and `pdfauthor` are unchanged.
  - The acknowledgment (l. 760) is unchanged and is still the only company or product name in the paper.
  - No auxiliary files are left in the folder.
- **md5.**
  - `main.tex` c574e09b60128e598950c026fe1cf650 and `main.pdf` 79d41c836bcb14544c94456786dc4ac1 match `STATUS.md`,
    `REVISIONS.md` and commit ac22af1.
  - The first-draft values recorded in `STATUS.md` (75375672d5fe631c98704b7c693df767 and cd1cfc0d919a9a687c49dddf1a798265)
    match commit d5460f6.
  - `STATUS.md`'s summary of this audit (M1, S1, C1, P1) is accurate.

**Remaining required fixes: none.**
