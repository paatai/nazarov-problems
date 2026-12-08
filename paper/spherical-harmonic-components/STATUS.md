# STATUS — paper/spherical-harmonic-components (N089, P067-Q14)

- **Title:** Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold
- **Author line:** Curated by Paata Ivanisvili
- **Pages:** 22
- **md5(main.tex):** `0f062806d0c0de11eaf099c02b1d602a`
- **md5(main.pdf):** `48c6e199fd0bc269cc271523a44cd054`
- **Build:** `pdflatex` four passes; log clean (no undefined references, no warnings, no overfull or underfull boxes).
- **Status:** **awaiting two independent paper audits**

Files: `main.tex`, `main.pdf`, `STATUS.md`, `code/` (`constants.py`, `band.py`, `caps.py`, `count.py`, `tradeoff.py`,
each with its `.txt` output; Python 3 + mpmath; total 60 KB). All five scripts were rerun at the end and reproduce their
`.txt` files byte for byte.

## Results and verification sources

All target files are in `targets/spherical-harmonic-components/`.

| Paper | Statement | Verified in |
|---|---|---|
| Theorem 1.1 | For n ∈ 28ℕ, n ≥ N₀(η) (N₀ = 1008, 2268, 6188 for η = 0.005, 0.002, 0.001), g_n = p_n^{n/2} cos(nφ/2) − n⁻⁶ sinⁿθ cos nφ + 2⁻ⁿn⁻¹⁰ p_n^{n/28} cos(nφ/28) satisfies N(g) ≥ m(m−1) + 2m′(ρ_n−1)⁺ for all g near g_n; ρ_n ≥ ⌈ρ_n⁻⌉ | target Theorem 4, Lemma T, Proposition C: `audit_hostile_lemmaT.md` (hostile, all parts VALID after F1, F2, C1–C3); `blind_reconstruction_T4_L2.md` (level-2 blind: Lemma T(a), T(b), certification lemma, Proposition C, Theorem 4); `blind_reconstruction_T4_L1.md` (level-1 blind, independent construction with c_N > 1/4); `AUDIT.md`, "Coordinator's verdict on Theorem 4" |
| Corollary 1.2 | liminf N(g_n)/n² ≥ 1/4 + c₀(1/28), hence c_N ≥ 0.2510820722616943… | same sources; c₀(1/28) interval-certified in `code/constants.txt` |
| Corollary 1.3 | For n = 2k ∈ 28ℕ, n ≥ 2128: N(g_n) ≥ k(k+1) + n/14 and a nonsingular g with D(g) > k² + k + 1 (n = 2128: D ≥ 1 133 313; n = 2268: D ≥ 1 287 577); Leydold's 1993 thesis conjecture (Remark, p. 66) is false; Leydold 1996 unaffected | `audit_hostile_lemmaT.md` (instances 2128, 2268; threshold 2128 with η = 0.005); `blind_reconstruction_T4_L2.md` (asks for the explicit degree); `code/count.txt` |
| Theorem 1.4 | Near Y_{n,m} (and its rotations), N(g) ≤ m(n − m + 1) | target Theorem 3: `audit_hostile.md` (VALID WITH FIXES); `blind_reconstruction.md` §2 (H2); `AUDIT.md`, "Coordinator's verdict (interim)" |
| Proposition 1.5 | N lower semicontinuous; D = N + 1 for nonsingular g; max N attained by a nonsingular harmonic, ≤ n² | target Proposition 1: `audit_hostile.md`; `blind_reconstruction.md` §1 (H1) |

## Fixes applied (location in main.tex)

- **F1** (Fact Z only for μ ≥ 1): Lemma 4.8 `lem:FactZ` (line 399, stated and proved for 1 ≤ μ ≤ n) and Remark 4.9 (line 408: not available for μ = 0, where Q > (n+½)²; used only for μ ∈ {n/2, n/28}).
- **F2** (diagonal estimate on the full ball width): Lemma 5.1 `lem:diag` (lines 484–503) is proved for every z on the diagonal of the whole ball B; remark at line 503.
- **C1** ("m even"): Lemma 4.10 `lem:Pstar` (line 412 ff.; proof uses n − m = m even).
- **C2** (rename s_c): the lower bound sin(θ_a − r_c) is now `\sbar` = s̲ (macro line 31; §7 lines 699–711, Lemma 7.4); s, s_c denote signs only.
- **C3** (one rounding convention for ρ_n): Proposition 8.1 `prop:C` (line 803: ρ_n ≥ ⌈ρ_n⁻⌉), line 818, Theorem 1.1 (line 105), Table 3.
- **Tube widths** (first hostile audit, Lemma 3.1 / Proposition 2): moot. Proposition 2 is not in the paper; ovals are certified in octagons with pairwise disjoint interiors (Definition 5.2, Proposition 5.3, lines 536–575), and §3 uses pieces with explicit widths (δ1)–(δ4).
- **Theorem 3 wording** (m = 1; unquantified neighbourhood): paragraph after Theorem 1.4 (lines 141–143); open problem 4 in §10 (line 899).
- **Remark 4(b) and §7 item 2** (false): omitted.
- **Remark 5.4(2)** (off by 3.6·10⁻⁷): Remark 8.3 `rem:tradeoff` (line 858) states the gain ≈ 3.6·10⁻⁷ at s ≈ 1/2 + 1.3·10⁻⁴ (`code/tradeoff.txt`).
- **Explicit degree 2128**: Corollary 1.3 (lines 121–128), its proof (line 829 ff.), abstract, Table 3.
- **Southern-cap ovals for m′ odd come from cells with h < 0**: proof of Proposition 7.5 `prop:caps` (line 798).
- **Local band gradient γ ≤ 2.1εnE(p_ij)**: Lemma 6.3 `lem:gradband` (line 655) and Remark 6.4.

## Flagged items

1. **Rewritten or added arguments (not seen by any verifier in this form).**
   - Lemma T is presented through a general certification scheme: Lemma 5.1, Definition 5.2 (octagons), Proposition 5.3 with conditions (K1)–(K5), Lemma 5.4 (slope lemma), and the band and cap conditions repackaged as (B0)–(B4) and (C0)–(C6) (§§5–7). The level-2 blind check also used octagonal discs, but this formulation is new.
   - Closed forms for S(θ) and G_μ(θ) (Lemma 4.12) were added; they are checked against quadrature in `code/constants.txt`.
   - The argument that the count exceeds m(m+1) for every n ≥ 2128 (§8: equivalence with ⌈ρ_n⁻⌉ ≥ 16, monotonicity of ρ_n⁻, check at 2128) is written here; the audits state only the result.
   - Monotonicity of the (C0)–(C6) ratios (Lemma 7.1): the (C4) ratio is written exactly as 8√π V_c²(1/s̲ + 784 n r_c)² Λ_n / q^{1/2}, a product of nonincreasing factors.
   - Corollary 1.2 is stated as a liminf along n ∈ 28ℕ, because the O(n^{3/2}) error is uniform only for fixed η.
   - Proposition 1.5 and Theorem 1.4 proofs are rewritten from `blind_reconstruction.md`: counting lemma for closed topological discs via invariance of domain (Lemma 2.2), Lemma 3.1 (no small nodal domains), Lemma 3.2 (crossing lemma).
   - Lemma 4.4: the proof gives the factor (n + 2); the statement keeps the audited (n + 4).
2. **Single-source or numerical-only items.**
   - Remark 8.2 (with η adapted to n, the count already exceeds m(m+1) at n = 2044, 2072, 2100): code only (`code/caps.txt`, `code/count.txt`); not used in any theorem.
   - Condition ratios are computed in 40-digit floating point, not interval arithmetic; only θ₁, σ₁ and c₀(1/28) are interval-certified. The tightest margins are (C1): 0.9921 at (n, η) = (2268, 0.002) and 0.9974 at (6188, 0.001).
   - Remarks 8.3 and 8.4 are heuristic or numerical and are labelled as such.
3. **Citations not fully checked.**
   - Leydold thesis page numbers (Theorem 1 p. 63, Remark p. 66) are taken from `audit_hostile_lemmaT.md`; the writer did not see the thesis.
   - The description of the Pleijel improvements (Bourgain, Steinerberger, Donnelly) and the Badger–Jeznach quotation are taken from the repository catalog. The Bourgain IMRN page range is unverified.
   - Checked only at section or chapter level, or from memory: Zygmund (Bernstein inequality, Vol. II Ch. X §3), Hartman Ch. XI, DLMF 14.2.2 / 14.5.1 / 14.10.5, Gilbarg–Trudinger Thm 3.5 and Lemma 7.7, Hatcher Thm 3.44, Szegő §7.31, Courant–Hilbert Ch. VI §6, Maehara 1984.
   - The Nazarov–Sodin quotation was checked against the arXiv v1 text in `data/pdf/P067.txt`.
4. **Placement of the mandated final sentence.** Following the repository convention (e.g. `paper/nodal-concentration`), it is the only line of an unnumbered Acknowledgments subsection placed just before the bibliography. It is the last line of the text, but the reference list follows it in the PDF.
