# Paper audit 2 of version 2 — `paper/quasisymmetry-scale/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v2.md` not read).
Version audited: main.tex md5 8980155f1b81fc4c17b6fa508e216ef5 (1190 lines), main.pdf md5 62a9038816bc6bf38d777a3aa66d0d2a (28 pp.).
Version 1 for comparison: main.tex at commit 44ccab1 (identical to the FINAL commit f51d002; 642 lines).
Scratch: `paper/quasisymmetry-scale/code_audit2_v2/` (`compare_v1_v2.py`, `constants.py` + `constants_output.txt`, `bg_zero.py`).

## Verdict: PASS WITH FIXES

The mathematics of version 2 is correct. I checked every new statement and proof by hand and recomputed every key
constant. The version-1 mathematics is unchanged. Scope, credits, bibliography, author line, required acknowledgment
line and build are all in order. Two required fixes, both wording-level and neither affecting a theorem:

1. **Appendix A(h), paragraph after Table 2 (tex line 1133).** The claim that the k = 1 sign-change interval
   (3.82, 3.83) contains j_{1,1} is false: j_{1,1} = 3.83171 > 3.83. The preceding sentence ("negative below the Bessel
   zero") is contradicted by two table entries, of which the text excuses only one. The rim-background value "about
   −0.002" is too large in absolute value by a factor of 2 to 4.
2. **Remark 10.10 (tex line 1006).** "The hypothesis b ∈ C²(B_K) cannot be dropped from Proposition 10.8" is not what the
   example shows when read literally. The kinked limit b₁ does not satisfy Δb + b = 0 on B_K in any sense, so it is not a
   counterexample to the proposition with only "b ∈ C²(B_K)" removed. What it shows is that the hypothesis cannot be
   weakened to b ∈ C(B_K) ∩ C²(B_K∖V) with Δb + b = 0 on B_K∖V.

The exact replacement texts are in §12.

## 0. Reading log
- Read `targets/ROLES.md` (writing rule) first.
- Read main.tex in full (lines 1–1190), the version-2 part of STATUS.md (items 1–10 and fixes F1–F8), `AUDIT.md`,
  `constructor_B.md`, `audit_hostile_B.md` (§§1–5, including the literature in §4), `blind_reconstruction_B.md` (W1–W5),
  and `blind_statements_B.md`.

## 1. Build, metadata, writing rule (all pass)
- **Build.** A fresh copy of main.tex compiled in /tmp with four pdflatex passes: exit 0, no warnings, no undefined
  references, no over- or underfull boxes. The PDF has 28 pages and 590405 bytes, the same size as the committed PDF.
  `pdftotext -layout` gives byte-identical text for my build and for the committed main.pdf, so the PDF matches main.tex
  and the STATUS.md record (md5 values and "four passes, no warnings").
- **PDF metadata.** The Title matches the tex, the Author is "Curated by Paata Ivanisvili", and Creator and Producer are
  empty.
- **Author line.** The tex has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 50) and
  `pdfauthor={Curated by Paata Ivanisvili}` (line 5). The PDF title page and running heads show it in mixed case.
- **Acknowledgment.** The required acknowledgment line sits under the unnumbered subsection "Acknowledgments" (tex lines
  1135–1136). Its wording is exactly as required and byte-identical to the version-1 line. It is the only mention of a
  company or software agent in main.tex and in the PDF text; a scan for company, product and lab names found no others.

## 2. Version-1 material unchanged in substance (pass)
`code_audit2_v2/compare_v1_v2.py` compares every labelled environment of version 1 with version 2.
- **Identical.** Theorems A and A′, Definition 3.1, Lemmas 3.3, 3.5 and 3.8, Remarks 3.9 and 3.10, Lemmas 4.1–4.3,
  Corollary 4.11, Remarks 4.13, 5.1 and 5.2, Lemma 5.3, Remark 9.4, Proposition 10.8 (v1 7.2), and Problems 1 and 2 (v1
  Problems 2 and 3).
- **Identical after renaming I₀(2c) from A to I.** Proposition 4.8 (all steps and constants) and Proposition 10.1 (v1
  7.1).
- **Moved.** Proposition 9.1, Corollary 9.2 and Lemma 9.3 (v1 B, B′ and C) have identical statements and identical
  proofs. The proofs now follow the statements directly and the letters were dropped.
- **Extended.** Remark 4.12 gains one correct closing sentence: the kinked constructions avoid the zonal term.
- **Removed.** Version-1 Problem 1 (radii K/n with K ≥ j_{0,1}) is gone; Corollary C answers it.
- **Rewritten.** A sentence-level diff shows that every other version-1 sentence missing from version 2 lies in the
  abstract, §1, section headings, the version-1 heuristics subsection, or the open-problem commentary, all of which
  version 2 rewrites. The Muirhead–Wigman paragraph and the Wang sentence are verbatim from version 1.

## 3. New analysis, item by item (all checked by hand)
| Item | Verdict | Notes |
|---|---|---|
| Lemma 2.8 (Mehler–Heine for F_{n,k}) | correct | Majorant Σ(c²(1+1/n)/4)^m/(m!)² = I₀(c√(1+1/n)) ≤ I₀(√2c); termwise limit gives Λ_k(y) = k!(2/y)^kJ_k(y); Λ_k > 0 on [0, j_{k,1}). |
| Lemma 2.9 (erfc bounds) | correct | (i) path Z + τ: \|erfc Z\| ≤ e^{−Re Z²}/(√π Re Z); (ii) crude bound used in (S3). |
| Lemma 6.7 (jump function S), (S1)–(S4), oddness | correct | Oddness: s is odd and χ even, so g(−w) = g(w) and v is odd. Constants in §4. Gluing layer length 2π/3 > 1, so a cut-off with \|χ′\| ≤ 1 exists (F3). |
| Proposition 7.3 (two-sided bound, k = 1) | correct | \|u − b\| ≤ 5πμ₁/16 with b = −2\|Im ζ₁\|F_{n,1}(ξ); the ⅝\|b\| of §1.4 follows since \|b\| ≥ πμ₁/2. |
| Theorem B, (A1), (A2), (B1)–(B4) | correct | ω_n = 6.4ρ(27/32)^n, 6.4 = 1/(1 − 27/32); ratio ≤ 4(1+ε²)/log n ≤ 4.04/log n ≤ 8.1/log λ_n. |
| Remark 7.5 (size of u; F6) | correct | \|f(ε)\| = ρ\|S(ρ)\| = exp((1+o(1))A²√n) since 4A²sinh²(ρ/2) = A²(√n − 2 + 1/√n). \|F_{n,j}\| ≤ I₀(√2c) ≤ I, plus Cauchy at radius ρ + 1/log n and (S3), gives exp((4+o(1))A²√n). The max of \|u\| is stated as expected, not proved. |
| Lemma 8.1 (geometry: s₀, P_j, T_j, O) | correct | k ≤ s₀ = (π/2)/sin(π/2k) ≤ πk/2; points with r < s₀ lie in a strip. |
| Lemma 8.2 (S_k), product identity | correct | ∏ sin(θ − πl/k) = (−1)^{k−1}2^{1−k} sin kθ; S_k(ζ̄) = −conj S_k(ζ) uses oddness; telescoping bound gives η′_A = η_A(1+η_A)^{k−1}. |
| Proposition 8.6, Theorem B_k, (A_k), (B1_k)–(B5_k) | correct | Path [0,P_j] ∪ [P_j,ζ₁] ⊂ D̄(0,r₁); length ≤ 3ρ; ¼ + ⅛ + ⅛; 27·1.0074/32 < 0.85; ω_{k,n} = 7ρ^k0.85^{n−k+1} (7 > 1/0.15). |
| Corollary C, Remark 8.7 | correct | j_{k,1} > k ≥ c for k = ⌈c⌉ (DLMF 10.21.3); k(c) = c − ac^{1/3} + O(1) via DLMF 10.21.40 and j_{k,1} − j_{k−1,1} = O(1). |
| Corollary D (F2) | correct | 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n; k_n → ∞ and c_n = j_{k_n,1} − 1 → ∞. |
| Remark 8.8 (M₁, M₂, k ≥ 3) | correct | M₁ ≤ 1 + 0.88e^{−3} = 1.044 ≤ 1.05; M₂ ≤ (2 + 0.88e^{−3})² = 4.18 ≤ 2.05² = 4.2025 < 4.3; cosh x cos x ≤ 1 on [0, π/2]; k = 3 value about 1.15 recomputed (1.1519). The k ≥ 3 claim is correctly labelled "expect, but have not proved". |
| Remark 10.2 (Theorem B construction fails beyond j_{1,1}) | correct | Parallel to Proposition 10.1. |
| Lemma 10.3 (Barta), 10.4 (metric, a_n), 10.5 (sector) | correct | Ground-state substitution; a_n ≤ sin t/t ≤ 1 gives Rayleigh quotients ≤ a_n^{−2} times Euclidean; test function J_ν(j_{ν,1}t/R)cos νθ with ν = π/α, including the slit disc α = 2π. |
| Proposition E (F1, F4) | correct | Sector W of opening α* = min{α, π} ⊂ largest gap; Q + W disjoint from N_w; sector V of radius c − \|Q\| at vertex Q; n² < λ_n ≤ (n²/a_n²)(j_{π/α*,1}/(c − \|Q\|))². |
| Corollary 10.6 (i)–(v), Remark 10.7 | correct | (ii): sin(α*/2) ≥ sin(π/m), π/α* ≤ m/2; (iv): j_{1/2,1} = π (DLMF 10.16.1); (v): Y = h(\|z\|)z, h ≤ 2n, nε_n ≤ c since tan τ ≤ 2τ on [0,1]. Remark 10.7 is labelled heuristic. |
| Proposition 10.9 (L¹ limits; F7) | correct | Weak form in exponential coordinates; Weyl's lemma for b(Y)e^{y₃}; (ii) area factor in [n^{−2}a_n, n^{−2}] gives liminf ≥ β/(2πc²); (iii) Green's identity against J₀(\|Y\|) on {\|Y\| < j_{0,1}}. |
| Remark 10.10 (kinked limits) | correct except one sentence | b₁ = −(2/c)\|Im Y\|Λ₁(\|Y\|) = −(4/c)J₁(\|Y\|)\|sin φ\|; jump of ∂_{y₂}b₁ is ∓(4/c)J₁(\|Y₁\|)/\|Y₁\|. The claim about Proposition 10.8 needs rewording (fix 2). The B_k limit −2^{k+1}k!c^{−k}J_k(\|Y\|)\|sin kφ\| is correct. |
| §10.4 heuristics, §11 problems | fine | All labelled heuristic or open. Problem 3: m_n(K) uses 1 ≤ K ≤ n, so caps lie within the injectivity radius and [NPS, Thm 1.4] applies for all K and n ≥ 2. |

## 4. Constants recomputed (`code_audit2_v2/constants.py`, `constants_output.txt`)
| Quantity | Recomputed | Paper |
|---|---|---|
| 1/(2√(3π)) | 0.162868 | < 0.16288 |
| ‖g‖₁ coefficient (4π/3)·0.16288·√(2π) | 1.71020 | 1.72 (valid; STATUS notes the script prints 1.71) |
| ‖wg‖∞ coefficient 0.16288(e^{−1/2} + 4π/3) | 0.78106 | 0.782 |
| ‖wg‖₁ coefficient | 8.52820 | 8.53 |
| sup\|v\| coefficient 2·0.163 + 1.72/π | 0.87349 | 0.88 |
| sup\|ζv\| coefficient 1.72/π + 2·0.782 + 8.53/π | 4.82668 | 4.9 |
| 2 max u/cosh u | 1.23479 | < 1.3255 (valid) |
| (S1) coefficient (1.3255 + 4π/3)/√(2π) | 2.19988 | 2.2 |
| (S3): 4/√π + 1.05 | 3.3068 | ≤ 5 ≤ 5A |
| max\|χ′\| of the `jump_S.py` cut-off: 2/(2π/3) | 0.9549 | 0.955 ≤ 1 |
| ∫₀^∞ y erfc y dy | 0.25 | used in (A2)/X_A |
| 1/(1 − 27/32) | 6.4 | 6.4 |
| 27·1.0074/32 | 0.849994 | < 0.85 |
| 4.04 log λ_n ≤ 8.1 log n | holds exactly for n ≥ 51 | (B1): n log n ≥ 202, i.e. n ≥ 52 — sufficient |
| M₁ bound | 1.0438 | ≤ 1.05 |
| M₂ bound | 4.1772 (2.05² = 4.2025) | < 4.3 |
| k = 3: max of 2(cosh x′ cos y′ − 1) on [0, P₀] | 1.1519 | about 1.15 |
| k = 4, 5 (same quantity) | 4.60, 12.78 | (not in the paper; it grows with k, as Remark 8.8 says) |
| \|v\| bound at A = 1.5: 0.88e^{−3A²}/A | 6.87×10⁻⁴ | 6.9×10⁻⁴ |
| \|ζv\| bound at A = 1.5: 4.9e^{−3A²}/A | 3.82×10⁻³ | 3.8×10⁻³ |

## 5. Bessel facts (pass)
- j_{0,1} = 2.404826, j_{1,1} = 3.831706, j_{2,1} = 5.135622, j_{3,1} = 6.380162, j_{4,1} = 7.588342,
  j_{0,2} = 5.520078, j_{1,2} = 7.015587, j_{1/2,1} = π. These agree with the paper and its Table 2 caption.
- j_{ν,1} > ν holds at ν = ½, 1, 2, 5, 10, 50, 100, 1000 (DLMF 10.21.3 is cited for this). (j_{ν,1} − ν)/ν^{1/3} decreases
  to 1.866 at ν = 1000, consistent with a = 1.8557571 in DLMF 10.21.40.
- k(c) for c = 10, 30, 100, 300 is 7, 25, 92, 288, against c − ac^{1/3} = 6.0, 24.2, 91.4, 287.6, consistent with
  Remark 8.7.
- **Mehler–Heine step** (Lemma 2.8): F_{n,k}(sin²(y/2n)) → Λ_k(y) uniformly on bounded sets, by the majorant above and
  termwise convergence (−n)_m(n+1)_m(sin²(y/2n))^m → (−1)^m(y/2)^{2m}. Λ_k(y) = Σ(−1)^m k!(y/2)^{2m}/(m!(k+m)!) =
  k!(2/y)^kJ_k(y) is correct. As a by-product, the finite-n zero of the k = 1 background F_{n,1}(sin²(c/2n)) lies at
  c = 3.82852 (n = 600) and 3.83075 (n = 2000). Both are ≈ n j_{1,1}/(n+½) and both are above 3.83 and 3.82 respectively
  (`bg_zero.py`).

## 6. STATUS items 1–10
1. **Two-sided error bounds.** Correct (Propositions 7.3 and 8.6). The ⅝|b| claim in §1.4 is correct.
2. **Barta part.** (a)–(e) correct (§3 above).
3. **M_k.** Correct; the k ≥ 3 claim is properly hedged.
4. **Remark 8.7.** Correct.
5. **Remark 10.2.** Correct.
6. **Remark 7.5.** Correct as stated: proved for |f(ε)|; for max|u| it is stated as expected.
7. **Proposition 10.9 and Remark 10.10.** Correct, except the one sentence of fix 2.
8. **Text.** Abstract, §§1.2–1.8, §10.4 and §11 are consistent with the proved results; heuristics are labelled. One
   optional wording suggestion for the abstract is in §13.
9. **Appendix A(g), (h), Table 2.**
   - All numbers in (g) match `jump_S_A1.5_output.txt`: 4.34×10⁻¹¹ ≤ 5×10⁻¹¹; 6.774×10⁻⁶; 2.282×10⁻⁵; 7.05×10⁻¹⁰;
     3.07×10⁻⁶; 3.22×10⁻²⁰; ratio 0.211 ≤ 0.22; 0.9993; 8.119×10⁻⁶; 5.429×10⁻⁵.
   - All 24 entries of Table 2, the truncation degrees N = 518, 1242, 520, 1248, 1294, the cross-check 1.7×10⁻⁵⁵ < 2×10⁻⁵⁵,
     and the tail ≤ 2.9×10⁻¹⁵ < 3×10⁻¹⁵ match the `sign_check_*` outputs.
   - The `kinked_sign.py` claims (sign changes in (3.75, 4.0), (3.8, 3.9), (5.0, 5.4); strips cover 51–92 per cent) match
     its outputs.
   - "Off the strips |u − b| ≤ 0.18" holds (max 0.1786). The fraction range 0.19–0.42 holds (0.1867–0.4246).
   - **Errors in the text after Table 2 (fix 1):**
     - (a) "these intervals contain j_{1,1}" is false for k = 1. The interval is (3.82, 3.83) and j_{1,1} = 3.83171; even
       the finite-n zero of the background at n = 2000 (3.83075) lies outside it.
     - (b) "negative below the Bessel zero" is contradicted by +0.0072 (c = 3.82, A = 1.5) and +0.0018 (c = 3.83, A = 2.5),
       both below j_{1,1}. Only the first is declared unresolved.
     - (c) For k = 1, n = 2000, c = 3.83 the rim background off the strips lies between −0.00049 and −0.00094, not
       "about −0.002". The value −0.002 is the n → ∞ value −2ρΛ₁(3.83) = −0.00215.
     - The k = 2 statement is correct: j_{2,1} = 5.1356 ∈ (5.12, 5.16).
10. **Renaming and moves.** Confirmed (§2).

## 7. Fixes F1–F8 of hostile audit B (all applied correctly)
- **F1.** a_n = (n/c)sin(c/n) is used in Lemma 10.4, Proposition E, Corollary 10.6 and Proposition 10.9(ii).
- **F2.** Corollary D, statement and proof, read ≤ 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n.
- **F3.** Lemma 6.7 states and proves the oddness of S, and Lemma 8.2 uses it. The gluing layer has length 2π/3 > 1, and
  (g) reports max|χ′| = 0.955 (recomputed as 3/π).
- **F4.** α* = min{α, π} is used in Proposition E. Corollary 10.6(ii) and (iii) cover gaps larger than π, and (iv) handles
  the slit disc.
- **F5.** The `kinked_sign.py` docstring states that the code uses the surrogate s, gives |S − s| ≈ 8×10⁻⁶ and 5×10⁻⁵, and
  says the result is not the harmonic of the theorems. Appendix A(h) says the same.
- **F6.** Remark 7.5.
- **F7.** Proposition 10.9(i), the paragraph after it, and Remark 10.10.
- **F8.** Appendix A(h) ends with "evidence for k = 1 and k = 2 only", and Remark 8.8 explains why k ≥ 3 differs.
- **Cosmetic.** n log n ≥ 202 appears in both (B1) and (B1_k).

## 8. Scope (pass)
- No claim about Question (a) with a fixed constant. The abstract, §1.7 and §11 say so explicitly. Corollary C's
  constant 8.1k(c) grows linearly in c, and Corollary D has no fixed C.
- The NPS lower bound a/(log λ √(log log λ)) is cited as [NPS, Theorem 1.4], for discs below the injectivity radius
  whose concentric half-disc meets the positivity set. This is correct, and it applies to caps centred at zeros.
- "Sharp up to the factor √(log log λ) and the value of the constant" is correct for Theorems A–B_k at fixed c and k.

## 9. Credits and literature (pass; matches `audit_hostile_B.md` §4)
- Theorems B and B_k and Corollaries C and D are claimed new "as far as we know". The ∂̄-gluing is credited to
  [NPS, §6.1] and the transplantation to [NPS, §6.2]. The paper states that it did not find the jump function
  erf(−2iA sinh(ζ/2)) or the product S_k in the literature.
- Lemma 10.3 is credited to Barta [Bar], in the positive-supersolution form of [Al, Pi, MP]. Proposition E and
  Corollary 10.6 are described as "new, but routine". Proposition 10.9 is described as standard ingredients combined
  by the mechanism of Proposition 10.8.
- **Muirhead–Wigman.** The paragraph is unchanged from version 1 and describes [MW, Proposition 5.4(b)] as an O(1)
  sign imbalance at radii C/ℓ < r < 1/(C√ℓ) on caps not necessarily centred at zeros, which is accurate. The arXiv
  abstract page confirms the title, authors, v2 of 21 May 2026, and math.PR.
- **Wang.** [Wa] concerns harmonic functions in ℝⁿ, n ≥ 3, which the arXiv abstract confirms; v2 is dated 22 Sep 2026.
- Proposition 9.1 is called folklore, and Lemma 9.3 and Corollary 9.2 elementary consequences of it.

## 10. Bibliography (pass)
- Sixteen items. Crossref confirms titles, authors, journals, volumes, issues, pages and years for [Al] (Pacific J. Math.
  55 (1974), no. 2, 319–328), [MP] (Pacific J. Math. 75 (1978), no. 1, 219–226), [Pi] (J. Differential Equations 15
  (1974), 541–550) and [NPS] (Amer. J. Math. 127 (2005), no. 4, 879–910).
- arXiv confirms [MW] (arXiv:2604.22567v2) and [Wa] (arXiv:2609.11444v2, author Z. Wang).
- [Bar] (C. R. Acad. Sci. Paris 204 (1937), 472–473, "Sur la vibration fondamentale d'une membrane") agrees with the
  standard citation of Barta's note. The DLMF entry is a release-dated URL.
- Items unchanged from version 1 were checked in the version-1 audits.

## 11. Appendix numerics
See item 9 of §6: every number was traced to an output file in `code/`; the only errors are in the prose after Table 2.

## 12. Required fixes (exact text)

**Fix 1 — Appendix A(h), the paragraph after Table 2, tex line 1133.** Replace the first three sentences:

> For $k=1$ and $k=2$ the maximum of $u$ off the strips is negative below the Bessel zero and positive above it, and off the strips $u$ differs from the background $b$ by at most $0.18$. For $A=2.5$ the sign changes between $c=3.82$ and $c=3.83$ for $k=1$ and between $c=5.12$ and $c=5.16$ for $k=2$; these intervals contain $j_{1,1}$ and $j_{2,1}$. Near the threshold the background is small on the rim (about $-0.002$ at $c=3.83$ for $k=1$), so values of $u$ within $\max|u-b|$ of $0$ are not resolved; this applies to the entry $+0.0072$ at $c=3.82$ for $A=1.5$.

by:

> For $k=1$ and $k=2$ the maximum of $u$ off the strips is negative at the tabulated values $c\le j_{k,1}-0.03$ and positive at those with $c\ge j_{k,1}+0.03$, and off the strips $u$ differs from the background $b$ by at most $0.18$. For $A=2.5$ the sign changes between $c=3.82$ and $c=3.83$ for $k=1$, just below $j_{1,1}\approx3.8317$, and between $c=5.12$ and $c=5.16$ for $k=2$, an interval that contains $j_{2,1}$. Near the threshold the background is small on the rim (less than $10^{-3}$ in absolute value at $c=3.83$ for $k=1$ and $n=2000$), so values of $u$ within $\max|u-b|$ of $0$ are not resolved; this applies to the entries $+0.0072$ at $c=3.82$ for $A=1.5$ and $+0.0018$ at $c=3.83$ for $A=2.5$, both below $j_{1,1}$.

The rest of the paragraph, from "For $k=1$, $\rho=3$ and $c$ near $j_{1,1}$, …", is unchanged. Check of the new first
sentence against Table 2:
- k = 1: c ≤ 3.8017 gives 2.00, 3.00, 3.50, 3.75 (A = 1.5) and 3.50, 3.80 (A = 2.5), all negative; c ≥ 3.8617 gives
  4.00, 4.30 and 3.90, all positive.
- k = 2: c ≤ 5.1056 gives 4.00, 5.00, 5.10 and 4.80, all negative; c ≥ 5.1656 gives 5.20, 5.40, 5.80 and 5.25, all
  positive.

The rim bound comes from F_{2000,1}(sin²(3.83/4000)) = 1.57×10⁻⁴ and π/2 ≤ |Im ζ₁| ≤ 3 on the rim off the strips, which
gives |b| ≤ 9.4×10⁻⁴. No other file needs to change; STATUS.md item 9 quotes the old sentences and could be updated by
the paper's maintainers.

**Fix 2 — Remark 10.10, tex line 1006.** Replace:

> If $c>\jo$, this example also shows that the hypothesis $b\in C^2(B_K)$ cannot be dropped from Proposition~\ref{prop:limit}, with $K=c$ and $V=D(0,c)\cap\R$.

by:

> If $c>\jo$, this example also shows, with $K=c$ and $V=D(0,c)\cap\R$, that in Proposition~\ref{prop:limit} the hypothesis that $b\in C^2(B_K)$ satisfies $\Delta b+b=0$ on $B_K$ cannot be weakened to $b\in C(B_K)\cap C^2(B_K\setminus V)$ with $\Delta b+b=0$ on $B_K\setminus V$.

Why this is needed: b₁ is continuous, smooth off V and solves Δb + b = 0 there, but across V its normal derivative
jumps, so Δb₁ + b₁ is a nonzero measure on V. Removing only "b ∈ C²(B_K)" would leave "Δb + b = 0 on B_K", which b₁
does not satisfy, even distributionally, and distributional solutions are analytic anyway. The other hypotheses of
Proposition 10.8 hold for this example: V is relatively closed and null; |{F_n > 0}| → 0 by Theorem B; and F_n → b₁
locally uniformly on B_K∖V.

## 13. Optional suggestions (not required)
- **Abstract (tex line 56).** "we transplant instead an entire function that is close to the sign of $\Im\zeta^k$
  outside $k$ thin strips" describes S_k, while the function transplanted is iζ^kS_k(ζ). A more precise wording:
  "we transplant instead $i\zeta^k$ times an entire function that is close to the sign of $\Im\zeta^k$ outside $k$ thin
  strips".
- In Appendix A(h), the ratio 0.1018/0.0334 = 3.05 against (2.5/1.5)² = 2.78 is fairly described as "roughly"; no
  change is needed.

## 14. Scratch files (`code_audit2_v2/`)
- `compare_v1_v2.py`: compares version 1 and version 2 environment by environment.
- `constants.py`, `constants_output.txt`: the constants of §§4–5 (mpmath and scipy, single-threaded).
- `bg_zero.py`: the finite-n zeros of the k = 1, 2 backgrounds and the rim background values used in fix 1.

Status: COMPLETE.

## Re-review of version 2, revision 1

**Verdict: PASS.**

Audited draft: commit d746bf2 (main.tex md5 8980155f…). Revision: main.tex md5 ba78288bd008a1f1d3719bb80039b0c3
(1190 lines) and main.pdf md5 8592ac02a074bf792f73fe5448fa506b (28 pp.). `AUDIT_paper_1_v2.md` was not read.

- **Scope of the changes.** `git diff d746bf2 -- paper/quasisymmetry-scale/main.tex paper/quasisymmetry-scale/code/`
  touches three lines of main.tex (1006, 1133, 1177), one line of `code/jump_S.py` and one line of
  `code/jump_S_A1.5_output.txt`. No statement, proof, constant, table entry, author line or acknowledgment line changed.
- **Fix 1 (Appendix A(h), line 1133).** Applied exactly. The replacement text of §12 occurs verbatim once, the old text
  is gone, and the paragraph continues unchanged with "For $k=1$, $\rho=3$ and $c$ near $j_{1,1}$, …".
- **Fix 2 (Remark 10.10, line 1006).** Applied exactly. The replacement text of §12 occurs verbatim once, the old text is
  gone, and the surrounding sentences are unchanged.
- **[Pi] (line 1177).** "J. Differential Equations 15 (1974), no. 3, 541–550" is correct: Crossref metadata for
  doi:10.1016/0022-0396(74)90072-2 gives volume 15, issue 3, pages 541–550, 1974.
- **`code/jump_S.py` and its output.** The printed reference bound for ‖g‖₁ is now `1.72*e3/A` = 1.72e^{−3A²}/A², the
  constant of (6.8). At A = 1.5 this is 8.951×10⁻⁴, as printed; the measured 3.573×10⁻⁵ is far below it, and main.tex
  does not quote the number.
  - I re-ran `python3 jump_S.py 1.5 0.01` in a /tmp copy. Its stdout is byte-identical to the committed
    `jump_S_A1.5_output.txt`.
  - The run also writes NumPy divide-by-zero warnings to stderr. They come from the scalar branch of the cut-off `chi`
    at the layer boundary, where the affected values are discarded; that code is unchanged since d746bf2, and the
    warnings do not affect any printed value.
- **Build.** A fresh /tmp copy of main.tex compiled with four pdflatex passes:
  - exit 0, with no warnings, undefined references, or over- or underfull boxes;
  - 28 pages and 590848 bytes, with Author "Curated by Paata Ivanisvili" and empty Creator and Producer;
  - `pdftotext -layout` output byte-identical to that of the committed main.pdf.
- **STATUS.md.** The recorded md5 values match the files: main.tex ba78288b…, main.pdf 8592ac02…, `jump_S.py`
  d4c37c4b…, and `jump_S_A1.5_output.txt` f6428187….
