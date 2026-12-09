# AUDIT_paper_2 — paper/spherical-harmonic-components (N089)

- **Paper:** "Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold", 22 pp., commit 634bdbc9
- **md5 checked at start:** `main.tex` 0f062806d0c0de11eaf099c02b1d602a (matches), `main.pdf` 48c6e199fd0bc269cc271523a44cd054 (matches)
- **Independence:** independent of paper audit 1 (not read; `AUDIT_paper_1.md` and `code_audit1/` not opened)
- **Status:** COMPLETE
- **Verdict:** **PASS WITH FIXES** — 5 required fixes (R1–R5, §G), none affecting a main result

Scratch files: `code_audit2/` (small scripts and their `.txt` outputs).

---

## A. Build, metadata, author line, acknowledgment

- **Fresh build.** `main.tex` copied to `/tmp/a2build` and compiled with four TeX passes in nonstop mode (the engine STATUS names; nice 10, timeout 900), all exit 0. Final `main.log`: no warnings, no overfull/underfull boxes, no undefined references or citations (the only pattern hit is the package name `rerunfilecheck`); pass 2 had the usual "Label(s) may have changed", gone in passes 3–4. Output: 22 pages, 484 823 bytes.
- **PDF identity.** Byte comparison of the fresh PDF with the committed `main.pdf` (same length): exactly 10 differing runs, all inside `/CreationDate`, `/ModDate` and the two `/ID` strings. So the committed PDF is the compiled `main.tex`, identical up to dates and `/ID`.
- **Metadata.** Title = paper title; Author = "Curated by Paata Ivanisvili"; Creator, Producer, Subject, Keywords empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; rendered on p. 1 and as the even-page running head. Correct.
- **Acknowledgment.** One unnumbered subsection "Acknowledgments", one sentence, the last text before the bibliography (p. 21), identical in wording and placement to the project's other papers (checked against ten other `paper/*/main.tex`). No other mention of AI or agent tools anywhere in `main.tex` (see §E). The arbitrary-precision library used by the scripts is named once in §9 ("They use the … library"), as in about fifteen other papers of the project. This is a reproducibility statement, not a tool credit, and the replacement text of R5 drops the name (O1).
- **Scripts.** All five scripts in `code/` (`constants.py`, `band.py`, `caps.py`, `count.py`, `tradeoff.py`) rerun from a `/tmp` copy: all exit 0, empty stderr, and every output is **byte-identical** to the committed `.txt` (`cmp`). Total run time about 6 s. (They were launched together, so for those few seconds more than two cores were in use; all later runs used at most two.)

**A: PASS.**

---

## B. Literature, quotation, credit

**B1. Nazarov–Sodin quotation.** Checked against the arXiv:1003.4237v1 text (`data/pdf/P067.txt`, header "arXiv:1003.4237v1 [math.PR] 22 Mar 2010"). The block quote in §1.1 is verbatim (including "Pleijel [41]" and "(½ + o(1))n²", and it stops exactly before "H. Lewy [26] gave …"). The parenthetical "the number N(g) of connected components (which is one less than the number of nodal domains)" is verbatim from §5.1. Location: §5.2 "The number of connected components"; the quoted passage begins at the foot of p. 22 ("There are few classical facts … yields") and continues on p. 23 (Theorem 5.6 and the key sentence). The paper's "just after Theorem 5.6 (p. 23 of arXiv:1003.4237v1)" is accurate for the key sentence (optional: "pp. 22–23"). The paper correctly notes that N = D − 1 needs nonsingularity.

**B2. Leydold's thesis.** I obtained the thesis myself (department report 93-01-01, PostScript, 131 pp.; printed page = PDF page − 14) and read printed pp. 63–66.
- p. 63, chapter "Non-singular curves", **Theorem 1 (i)**: "If ℓ = 2k, k ∈ ℕ, then there exists a non-singular spherical harmonic of degree ℓ with k² + k + 1 nodal domains." Matches the paper's "[Ley93, Theorem 1, p. 63]".
- p. 66, **Remark**: "After making a lot of numerical experiments we can conjecture that (i) gives the maximal number of nodal domains for non-singular spherical harmonics of even degree. …" Matches the paper's "[Ley93, Remark, p. 66]". This is a conjecture about nonsingular harmonics only; the paper's Corollary 1.3 contradicts exactly this statement for n ∈ 28ℕ, n ≥ 2128 (given Theorem 1.1).
- **Leydold 1996 (Topology)** conjectures ½(ℓ+1)² (odd ℓ), ½ℓ(ℓ+2) (even ℓ) for all harmonics, proved for ℓ ≤ 6 (confirmed by the zbMATH review on the author's server and by Bérard–Helffer). The paper keeps the two conjectures apart correctly, and its examples (≈ 0.2511 n² domains) do not touch the 1996 one.
- **Credit point (required fix R2).** Leydold's proof of Theorem 1(i) (pp. 63–64) perturbs u₁ = P_ℓ^k(cos θ) sin kφ by ε₂(u₂ + ε₁u₃) with **u₂ = P_ℓ^ℓ(cos θ) cos ℓφ**, the *unrotated* sectoral harmonic (∝ sin^ℓθ cos ℓφ), and a zonal u₃ = P_ℓ(cos θ) to make the poles positive. So the paper's band term Y + εE (E = −sinⁿθ cos nφ) is Leydold's u₁ + ε₂u₂ up to a phase shift in φ and a sign. The sentence in §1.4 "our band construction … follows them, with a sectoral resolver sinⁿθ cos nφ in place of a rotated sectoral harmonic" presents the unrotated resolver as a change, which is accurate only relative to EJN. See R2.

**B3. Eremenko–Jakobson–Nadirashvili (2007).** Checked against arXiv:math/0611627. Theorem 2.1(ii) and case iii) of its proof (n = 2m): Y_{2m}^m + ε·Y_{2m}^{2m}∘R̃ with R̃ a rotation (first about the NS axis, then "adjusted slightly" so that the perturbation is nonzero at N and S), giving m(m+1) ovals. So "perturbing P_n^m(cos θ)cos mφ by a small multiple of a rotated sectoral harmonic" is accurate. The quotation "It seems difficult to determine the largest possible number of components of the nodal set of a spherical harmonic of given degree." is verbatim; it is in Remark 1.2 (§1), not §2 (the paper does not locate it; optional: add "Remark 1.2"). EJN's Remark 2.2 also says that the nodal sets of the separable harmonics are connected, consistent with the paper.

**B4. Upper bounds.** Courant: the eigenvalue n(n+1) first occurs at index Σ_{k<n}(2k+1) + 1 = n² + 1, so D ≤ n² + 1 and N ≤ n² (with Prop. 1.5); CH53 Vol. I Ch. VI §6 is the right place. Pleijel constant 4/j₀,₁² = 0.691660… (j₀,₁ = 2.404826): "0.6916…" correct. Bourgain (arXiv abstract): "A slight improvement of Pleijel's estimate … is obtained" (planar Dirichlet); Steinerberger (arXiv abstract): "an (unspecified) improvement of Pleijel's estimate"; Donnelly (zbMATH review, Zbl entry for AGAG 46): improves the Bérard–Meyer manifold bound γ(n) to γ(n) − ε(n), ε(n) > 0, for relatively compact domains in complete manifolds, which includes closed surfaces. The paper's summary ("lowered … for planar domains"; "extended such an improvement to closed manifolds"; "c_N ≤ 0.691 − δ for some tiny δ > 0") is fair. Bourgain's IMRN locator "2015, no. 6, 1601–1612" (flagged unverified in STATUS) is **confirmed** by zbMATH (Zbl 1317.35145). zbMATH also lists a *retraction notice* (IMRN 2013, no. 18, p. 4348) for an earlier publication with DOI 10.1093/imrn/rns272; the paper cites the later, valid article (DOI …/rnt241), which is correct. Optional: cite Peetre or Bérard–Meyer for Pleijel's bound on closed surfaces (the paper says "Pleijel's method", which is acceptable).

**B5. Other citations.** Lewy 1977 (1 or 2 components) matches NS10 and EJN. Badger–Jeznach quotation: verbatim against arXiv:2401.07268 **except** the reference label inside the quotation, which the source prints "[Ley96]" and the paper "[Leydold96]" (required fix R3, trivial). Bérard–Helffer 2016 is correctly described (Stern-type constructions with few domains). DLMF locators checked online: 14.2.2 is the Legendre equation (in x; the θ-form follows by x = cos θ), 14.5.1 the value P_ν^μ(0) (reduces to (n+μ−1)!!/(n−μ)!! in absolute value for n − μ even; I checked n ≤ 3 by hand), 14.10.5 gives (1−x²)P′ = (ν+μ)P_{ν−1}^μ − νxP_ν^μ, i.e. P′(0) = (n+μ)P_{n−1}^μ(0). Hatcher Thm 3.44 is Alexander duality; Gilbarg–Trudinger Thm 3.5 is the strong maximum principle (used correctly with c = 0, Lg ≤ 0 and an interior minimum) and Lemma 7.7 is "Du = 0 a.e. on level sets", which is what the step ∇u = 1_Ω∇g needs; Maehara 1984 contains the square-crossing lemma; Milnor 1964 gives finiteness of components; Szegő §7.31 (Sonin–Pólya) and Hartman Ch. XI (Prüfer, Sturm) are the standard places. Books not opened page by page: CH53, GT01, Har82, Hat02, Sze75, Zyg02 (locators consistent with my knowledge of these books).

**B6. DOI / arXiv check** (`code_audit2/bibcheck.py` → `bibcheck.txt`): all 12 DOIs resolve (DOI-registry metadata) to the cited title and authors, with matching volume, issue and pages (the registry gives online-first years 2015 for BH16, 2013 for Ste14 and Bou15, 2011 for the ICM proceedings volume; the paper's print years are right). All 6 arXiv identifiers match title and authors. Book and thesis entries have no DOI; the thesis entry is complete (Universität Wien, 1993).

**B7. Own literature search.** Web searches ("maximal number of nodal components spherical harmonic … n²/4 improved"; "non-singular spherical harmonic even degree more than k²+k+1 nodal domains Leydold conjecture counterexample") and an arXiv API query for all papers matching "spherical harmonics" with "nodal" or "ovals", newest first (`code_audit2/arxiv_recent.txt`, 32 hits through Jan 2026). Hits: EJN, Sodin's Ascona slides ("likely ½n²"), Leydold's abstracts, Bérard–Helffer's survey of Stern's results, random-wave papers. Nothing improves ¼ for components or disproves Leydold's nonsingular conjecture. The "to our knowledge" novelty claims are supported (together with the upstream searches in `audit_hostile.md` §7).

**B: PASS WITH FIXES** (R2 credit sentence, R3 quotation label).

---

## C. Independent re-derivation of the core

**Method.** For each statement I first derived the step myself from the definitions, recomputing every constant by hand, and only then compared with the paper's proof. Numerical inequalities used in proofs were recomputed in 50-digit interval arithmetic by my own script `code_audit2/ia_check.py` (written from the formulas in the paper, not from `code/`; output `ia_check.txt`). The Ferrers-function lemmas were also spot-checked on the actual functions (§D). **I found no mathematical error; every main result holds as stated in the body.** The abstract overstates the range of n (R1).

**C1. Preliminaries (Proposition 1.5, Lemmas 2.1–2.2, Corollary 2.3).**
- Lemma 2.1: at x = e₃, the map g ↦ (g(x), d_xg) is onto because of P_n(x₃), x₁P_n′(x₃), x₂P_n′(x₃) (P_n(1) = 1, P_n′(1) = n(n+1)/2), and by rotation this holds at every x. So the incidence set is a 2n-dimensional manifold, and its image Σ_n ⊂ ℝ^{2n+1} is a closed null set. Correct.
- Proposition 1.5. (ii): 0 is a regular value, and Alexander duality gives N + 1 complementary components. (i): every nodal point is a sign change. If g ≥ 0 near x₀, then Δg = −n(n+1)g ≤ 0 with an interior minimum 0, so the strong maximum principle gives g ≡ 0 locally and hence globally. The components have disjoint neighbourhoods U_i, |g| ≥ c off their union, and one sign change inside each U_i survives small perturbations; so N(g′) ≥ N(g). (iii) follows with Courant. Correct.
- Lemma 2.2 (counting lemma for closed topological discs): by invariance of domain, int D_k is path connected and every boundary point is a limit of interior points. A path from x_k to an interior point where s_kG > 0 contains a zero. The component of Z(G) through that zero misses ∂D_k, so it lies in int D_k, and different discs give different components. The hypotheses are open in sup norm. Correct, and the boundary does not need to be smooth. Corollary 2.3 follows from Lemma 2.1 and Proposition 1.5(ii).

**C2. Theorem 1.4 (§3).** I re-derived the following.
- **Pieces and structure.** The pieces satisfy (δ1)–(δ4) and (G1)–(G4). Properties (S0)–(S4) follow from the signs and monotonicity of Y, which survive C¹-small perturbations on {δ ≤ θ ≤ π − δ}.
- **(S5).** This uses Lemma 3.1 and the crossing lemma. My constant for Lemma 3.1 is π²cos(½)/4 = 2.1653 ≥ 2.16, so π²cos ρ/(4ρ²) > n(n+1) for ρ ≤ 1/(n+1). A box lies within √2δ < 2δ < 1/(n+1) of its crossing.
- **Count.** Σ_γ ℓ(γ) = 2m(n−m). For m < n: (A) every oval has an L-piece; (B) an oval with exactly one L-piece contains polar M-pieces on two different meridians. Hence N₁ ≤ 4m/2 = 2m and N ≤ m(n−m) + N₁/2 ≤ m(n−m+1). For m = n, every oval uses at least 2 of the 2n M-pieces, so N ≤ n.
- **Extension to all of U.** This follows from (i) and density.

All correct. The paragraph after Theorem 1.4 is also correct: ‖g_n − Y‖ ≤ n⁻⁶ + 2⁻ⁿn⁻¹⁰ω < 2n⁻⁶, while N(g_n) > m(m+1) for n ≥ 2128.

**C3. One-dimensional lemmas (§4).** All re-derived.
- **Lemma 4.1.** (a) Rolle's theorem and parity. (b) Reproducing kernel: |p|² ≤ (2n+1)/(4π)·2π. (c) Bernstein's inequality on latitude circles and on meridians (great circles), using that ∂_φ maps H_n to itself. (d) The substitution u = √(sin θ)·p.
- **Lemmas 4.2 and 4.3.** Lemma 4.2 is a Riccati comparison (w > s on (0, θ_c]). For Lemma 4.3 I checked:
  - n²σ² − s² = 1/(4 sin²t) + n + ¼;
  - ∫₀^{π/6} dt/σ = arccosh(2/√3) = log √3;
  - ∫_θ^{π/6} dt/(4 sin²t·σ) = ½ arccosh(cot θ/√3);
  - σ(θ_c)² = (4n+5)/(4(n²−1));
  - ½ − sin θ_c ≤ 1/(2(2n−1)), which reduces to 1 − 1/n ≥ 0.

  So Δ_n is right.
- **Lemma 4.4.** The barrier V = 1/sin θ works on (0, 0.1]: the numerical inequality is 1.345 > 0 at n = 4 and increases with n. The proof gives the factor (n+2)/(2 sin θ); the statement's (n+4) is weaker, and it is what §7 uses (in V_c). Harmless (the STATUS flag; O9).
- **Lemma 4.6 (Sonin–Pólya).** F′ = −u′²Q′/Q². For F(π/2) ≥ 1/π I re-derived p(π/2)² = ((2n+1)/2)W_aW_b and p′(π/2)² = ((2n+1)/2)(2a+1)(2b+1)W_aW_b from DLMF 14.5.1 and 14.10.5, and used the Wallis bound.
- **Lemmas 4.7–4.9.**
  - 4.7 (Prüfer angle): ψ′ = Q^{1/2} + (Q′/4Q) sin 2ψ, and parts (a)–(c).
  - 4.8 (zero spacing): Sturm comparison with sin(k(θ − ϑ)), k = n + ½; it needs μ ≥ 1 (F1).
  - 4.9 (first zero): τ₁ − θ_c ≥ π/(2√K) and K ≥ (π/2)Q′(τ₁)/√K.
- **Lemma 4.10.**
  - (1): √K(π/4 − arcsin 0.6) = 3.3446 > π at n = 41 (recomputed), and Q′(π/4) = n² − 1.
  - (2): the symmetry uses that n − m = m is even (C1).
  - (3): |p′(τ_i)| ≥ |u′(τ_i)| = F^{1/2}Q^{1/2} ≥ π^{−1/2}Q(τ₁)^{1/2} ≥ β_*.
  - (4): Prüfer (c) with d ≥ r/2 gives c₁ = (1 − 1/(2π))/π = 0.2676492.
- **Lemma 4.11.** |Q′|/(4Q^{3/2}) ≤ 2m′²/(4 sin³θ·n³q^{3/2}) ≤ 1/(2nμ′q₂^{3/2}) = 14/(nq₂^{3/2}) = κ_h.
- **Lemma 4.12.** I differentiated both closed forms by hand (S′ = −σ, and G_μ′ = √(1 − μ²/sin²t)) and checked the boundary values. (b) follows from σ ≤ cot. (c) is the tangent line of the convex function S at θ₁.

**C4. Certification lemma and octagons (§5; flagged as rewritten).** Re-derived in full.
- **Lemma 5.1.** On the diagonal z = (ξ, sξ), Mr ≤ σ/20 and |ξ| < r/√2 give sF ≥ σξ² − (√2/3)M|ξ|³ ≥ (59/60)σξ², and sP ≥ π₀ − √2γ|ξ|. Minimising over |ξ|: s(F+P) ≥ π₀ − (30/59)γ²/σ ≥ (1 − 30/472)π₀ = 0.9364π₀ > (7/8)π₀. This holds on the whole ball (F2).
- **Derivatives at a crossing.** In the chart, F, ∇F, ∂²_{z₁}F and ∂²_{z₂}F vanish at c. The mixed derivative is ∂_{z₁}∂_{z₂}F(c) = −Ans_c a′(ϑ_i) sin νφ_j, of modulus σ_c = An|a′(ϑ_i)| (using λν = n). Third derivatives are at most An³ω, so |D³F[h,h,h]| ≤ An³ω(|h₁|+|h₂|)³ ≤ M|h|³.
- **Octagon geometry.** The corner triangles lie in squares of side r and are disjoint, because both cell sides (π/(n+½) and π/n) exceed 2r ≤ π/(2(n+1)). The diagonal edges lie within r/√2 of the corner, hence inside B_c. The φ-extent is π/ν + λr < 2π, so D_R is a closed disc.
- **Signs on the boundary.**
  - Straight edges: |cos νφ| ≥ sin(nr/2) ≥ nr/π, and |a| ≥ α_P (parallel edges) or α_M (meridian edges). So (K4) and (K5) give |F| > π₁ ≥ |P|. Exactly one factor of F has changed sign (this is where (Z) enters), so G has sign s.
  - Diagonal edges: Λ_{R,c} = {z₂ = −ε₁ε₂s_c z₁}. The sign of F in R near c is the sign of σ_cε₁ε₂s_c, and it equals −s. Hence ε₁ε₂s_c = −s, so Λ_{R,c} ⊂ {z₂ = sz₁}, where Lemma 5.1 gives sG > 0.
  - Centre: |F(x_R)| ≥ Aα_M > π₁.
- **Disjointness.** Cells of the same sign are never side-adjacent (there are 2ν columns, so the checkerboard closes up around the circle). Cells that are not diagonal neighbours have enlarged rectangles separated by gaps > r. Diagonal neighbours are separated by opposite half-planes at their common corner.
- **Slope lemma.** (r/2)β(1 − 1/(160√2)) = 0.4978βr ≥ 0.495βr, and Mr = Anβ/20.

§5 is correct. There are two wording points (optional O5, O6).

**C5. Band (§6).**
- **Lemma 6.1.** I re-derived the closed forms of the ratios and their monotonicity in n. For example, for (B3), β_*³ = (n²−1)/(2√π) and r_b² = β_*²/(3200n⁴ω²) give the ratio (6400π^{3/2}/0.495)(1 + 2⁻ⁿn⁻⁴ω)(n+½)/(n³(n²−1)), as printed.
- **Lemma 6.2.** sin τ_i > √(n²−1)/(2n+1) ≥ (n−1)/(2n) (equivalent to 4n² + 3n + 1 ≥ 0), (1 − 1/n)ⁿ ≥ ¼, and tω ≤ εE(c)/8 by (B1).
- **Lemma 6.3.** On B_c: sin θ ≥ 0.49, |cot θ| < 2, sinⁿθ ≤ E(c)e^{2nr_b} and |sin nφ| < 2nr_b. Also |∇_z(th)| ≤ 3tnω with t ≤ 4n⁻⁴εE(c). Together these give γ_c ≤ εnE(c)g_b.
- **Proposition 6.5.**
  - (Z): all m zeros of p_n^m are listed, their spacing is ≥ π/(n+½), and (B0) bounds r.
  - (K1): slope lemma with A = 1.
  - (K2): Lemma 6.2.
  - (K3): from (B2) and E(c) ≤ 1.
  - (K4), (K5): from (B3), (B4), with α_M ≥ c₁β_*r_b.

  There are m − 1 rows with m cells each where Y < 0, giving m(m−1) ovals. Correct.

**C6. Caps (§7).**
- **Lemma 7.1 (formulas).** r_c = q^{1/2}/(40√(2π)nω). The right-hand sides of (C5) and (C6) are as printed. Λ_n = (1+ε)√(7(2n+1))·e^{Δ_n}·n^{10}·e^{−σ₁√n}·e^{σ₁nr_c}, using 1/(4μ′) = 7. The (C4) ratio is 8√π·V_c²(1/s̲ + 784nr_c)²·Λ_n/q^{1/2}.
- **Lemma 7.1 (monotonicity; flagged).** Every factor is monotone in n in the right direction. ε, Δ_n, nr_c, r_c(n+4), V_c and κ_h decrease, and s̲ increases. The logarithmic derivative of √(2n+1)(n+½)n^{10}e^{−σ₁√n} is at most 11.5/n − σ₁/(2√n) < 0 for √n > 23/σ₁ ≈ 4.5. So the flagged (C4) monotonicity is correct.
- **Lemma 7.2.** mφ′_j = 7(2j+1)π and nφ′_j = 14(2j+1)π, so P_cap(c) = −(p_n^m + ε sinⁿθ) < 0. This is where 14 = 2·7 with 7 odd is used.
- **Lemma 7.3.** Lemma 4.3 at sin θ > μ′ (with Δ_n(·) decreasing), and Lemma 4.12(b), (c).
- **Lemma 7.4.** (n+4)/2 ≤ n, |sin mφ| ≤ 28mr_c, |sin nφ| ≤ 28nr_c, and ∂_{z₂} = 28s_c∂_φ (so 784 = 28²). V_c bounds both growth factors.
- **Proposition 7.5.**
  - (K1) needs |p_h′| ≥ β′_*, which is Lemma 4.11(2) under (C1).
  - (K3) follows from (C4) and π₀(c) ≤ π₁^c.
  - (K4), (K5) are (C5), (C6), with r_c ≤ min(η, π/(4(n+1))) from (C0) and (C3).
  - Southern cap: p_n^m∘ι = p_n^m (n − m = n/2 is even), p_n^{m′}∘ι = (−1)^{m′}p_n^{m′}, and E∘ι = E. So the southern cells used are again those with h > 0, and for m′ odd they mirror the northern cells with h < 0, as the paper says.

  Correct.

**C7. Counting, Theorem 1.1 and the corollaries (§8).**
- **Proposition 8.1.** The Prüfer count on I_n ⊂ J_h, with Q increasing, gives ρ_n ≥ (1/π)∫Q^{1/2} − 1 − (1/4π)log(Q(θ_b)/Q(θ_a)). Since 0 ≤ G′ ≤ 1, ∫_{I_n}Q^{1/2} ≥ n(G(θ_b) − G(θ_a)) ≥ n(I(η) − n^{−1/2}). Also Q(θ_b)/Q(θ_a) ≤ (n+½)²/(n²q) ≤ (1+1/n)²/q. Rounding to an integer gives ⌈ρ_n^-⌉ (C3). Expanding m(m−1) + (n/14)(ρ_n^- − 1) gives n²(¼ + I/(14π)) − n^{3/2}/(14π) − n(9/14 + (1/(56π))log(…)), as printed.
- **Theorem 1.1.** The band octagons lie in τ₁ − r_b ≤ θ ≤ π − τ₁ + r_b, with τ₁ > θ_c(m) > 0.52. The cap octagons lie in θ < 0.1 or θ > π − 0.1. So all K octagons have disjoint interiors. Lemma 2.2 then gives N(g) ≥ K whenever ‖g − g_n‖ < δ_n, which is the stability claim. Here δ_n = min |g_n| over the octagon boundaries and centres, which is positive by compactness. The case ρ_n ≤ 1 is covered by the ⁺ in (ρ_n − 1)⁺.
- **Corollary 1.2 (flagged liminf).** For fixed η the error term is O(n^{3/2}), with a constant depending on η. So the liminf along 28ℕ is at least ¼ + I(η)/(14π) for every η, and I(η) → G_{μ′}(θ₁) as η → 0. Since 1/(14π) = 2μ′/π, the limit is c₀(1/28). Stating a liminf, not a limit, is exactly what the proof gives.
  - Recomputed: c₀(1/28) = 0.001082072261694334397979295 (interval enclosure from the closed form, equal to the quadrature value).
  - ¼ + c₀ = 0.2510820722616943344…, matching the paper.
- **Corollary 1.3.**
  - *Threshold.* The guaranteed count exceeds m(m+1) exactly when (n/14)(⌈ρ^-⌉ − 1) > n. That is, ⌈ρ^-⌉ ≥ 16, or ρ^- > 15.
  - *Monotonicity.* η = 0.005 is admissible for all n ≥ 1008. Then ρ_n^- increases in n for n > 1/(4I²) ≈ 118.5, and the logarithmic term also increases. So ρ_n^- ≥ ρ_{2128}^- = 15.31083348 > 15 for all n ≥ 2128. For comparison, ρ_{2100}^- = 14.9983947 < 15 (interval values).
  - *Bound.* N(g_n) ≥ m(m−1) + 2m′·15 = m(m+1) + n/14, because 15n/14 = 2m + n/14.
  - *n = 2128:* 1 131 032 + 152·15 = 1 133 312, so D ≥ 1 133 313 > 1 133 161 = k² + k + 1.
  - *n = 2268* (η = 0.002, ρ^- = 17.7038914 > 17): 1 284 822 + 162·17 = 1 287 576, so D ≥ 1 287 577 > 1 287 091.
  - *Nonsingular harmonics.* The passage via Corollary 2.3 is correct: a nonsingular g within δ of g_n has N(g) ≥ K and D(g) = N(g) + 1. The conclusion contradicts exactly Leydold's thesis conjecture (nonsingular harmonics, even degree), not the 1996 conjecture.

**C8. Interval verification of the numerical inputs (flagged: floating point, tightest ratio 0.992).** The paper's `band.py`, `caps.py` and `count.py` compute Tables 1–3 in 30- or 40-digit floating point; only `constants.py` uses interval arithmetic. I recomputed everything in 50-digit interval arithmetic from the closed forms. Inverse trigonometric functions are bracketed and then confirmed with interval sin/tan; arccosh, artanh and cube roots are written with logarithms. Results (`ia_check.txt`):
- **θ₁ and σ₁.** θ₁ = 0.0970632485134102288184519244857 ± 10⁻⁴⁰ (S is decreasing, and S(lo) > log 2 > S(hi) in interval arithmetic). σ₁ = 5.0615392251009269434… ≥ 5.061539225.
- **Band (Table 1), n = 1008.** All five ratios are below 1.3·10⁻⁷. Also g_b = 2.0411106 ≤ 2.042, sin θ_c = 0.499751861 ≥ 0.4997, and r_b = 3.61·10⁻⁸ < 10⁻⁷. The same holds at n = 2268.
- **Caps (Table 2).** At (1008, 0.005), (2268, 0.002) and (6188, 0.001), and also at (2128, 0.005), all seven ratios are below 1.
  - Binding condition (C1): ratios 0.617516, **0.99212283944** and **0.997362886701**.
  - At n = N₀ − 28, (C1) fails: 1.00452437493 at (2240, 0.002) and 1.00189635437 at (6160, 0.001), as the caption of Table 2 says.
  - All other ratios are at most 0.63 ((C2)) or below 2·10⁻⁴.
- **ρ^- values.** 3.513997592 (n = 1008), 15.31083348 (2128), 17.7038914 (2268), 67.16306144 (6188), 14.9983947 (2100). All agree with the paper's printed digits.
- **Remark 8.2 instances** (2044, 0.00214), (2072, 0.00212), (2100, 0.0021). (C0)–(C6) hold, with (C1) ratios 0.99885856, 0.99872904 and 0.99891509. ρ^- = 15.084812, 15.410143, 15.736227 > 15.

So every numerical inequality used in a proof holds rigorously, and Remark 8.2 is true. The smallest margin is 0.26 %, which is many orders of magnitude above floating-point error, so the paper's tables are right. But the paper itself contains no rigorous verification of these inequalities, and §9 ("certified statements use its interval arithmetic") does not say that Tables 1–3 are floating point. This needs R4 and R5.

**C: PASS WITH FIXES** (R1, R4, R5; no mathematical error).

---

## D. Own numerical spot checks

Scripts: `code_audit2/ferrers_spot.py` → `ferrers_spot.txt` (nice 10, 131 s), plus `ia_check.txt` for the constants. The Ferrers functions are computed with the normalised three-term recurrence in the degree. I checked the recurrence against the library's associated Legendre function (n = 12, μ = 5: agreement to 10⁻¹⁵) and checked the normalisation, ∫p² sin θ = 1.0000000000 for (n, μ) = (1008, 36) and (1008, 504).

| check | result |
|---|---|
| zeros of p_n^{n/28} in I_n vs ⌈ρ_n^-⌉ | 6 ≥ 4 (1008, 0.005); 18 ≥ 16 (2128, 0.005); 20 ≥ 18 (2268, 0.002); 71 ≥ 68 (6188, 0.001) |
| min \|p_h′\| at these zeros / β′_* (Lemma 4.11(2)) | 10.5, 10.1, 14.5, 17.6 |
| spacing of cap zeros ≥ π/(n+½) (Lemma 4.8) | holds in all four cases |
| band, n = 1008: zeros of p_n^{n/2} (Lemmas 4.9, 4.10(1)) | 504 = m; τ₁ = 0.538811 ∈ (θ_c(m) = 0.523312, π/4) |
| band slopes, spacing, size between zeros (Lemma 4.10(3), (4)) | min \|p′(τ_i)\| = 537.6 ≥ β_* = 65.93; min spacing 0.003596 ≥ 0.003115; min \|p\| on [τ_i + r_b/2, τ_{i+1} − r_b/2] = 9.7·10⁻⁶ ≥ c₁β_*r_b = 6.4·10⁻⁷ |
| Lemma 4.3, n = 1008, 12 points in (0, 0.1] | p / bound ≤ 0.0060 |
| Lemma 4.4, same points | \|p′\|/p · 2 sin θ/(n+4) ≤ 0.9960 (tends to n/(n+4) at the pole; with n+2 in place of n+4: 0.998) |
| Lemma 7.3, n = 1008, η = 0.005, 41 points of Ω_c | sup(p_n^m + ε sinⁿθ) = 4.0·10⁻³⁸⁹ ≤ π₁^c = 1.2·10⁻³⁷¹ |
| Lemma 4.6: F(π/2) ≥ 1/π | 0.735, 0.637, 0.637, 0.637 at (1008, 504), (1008, 36), (2268, 81), (1009, 36) |
| Table 3 | all seven rows recomputed; every printed digit agrees (e.g. ρ^-_{28000} = 368.28792, ρ^-_{100800} = 1419.7297) |
| Tables 1 and 2 | every printed entry agrees with my interval values |

**D: PASS.**

---

## E. Name scan

I ran a case-insensitive scan over `main.tex`, `STATUS.md`, `code/*`, this report and `code_audit2/*`. It looked for AI and technology company names, chat and agent product names, software and library names, publisher names, and e-mail addresses. The pattern list was kept in `/tmp`, not in the repository.
- **E-mail addresses:** none in any file.
- **`main.tex`:**
  - Company and product names occur only in the mandated acknowledgment sentence. That sentence is an unnumbered "Acknowledgments" subsection immediately before the bibliography, as in the project's other papers.
  - The only other software name is the arbitrary-precision library in the first sentence of §9; the replacement text in R5 removes it.
  - Publisher names appear only as bibliographic data in two book entries.
  - The remaining hits are false positives (the label `lem:Ai`, journal and book titles).
- **Author line:** "Curated by Paata Ivanisvili", on the title page, in the running head and in the PDF metadata.
- **`STATUS.md` and `code/`:** no company names. The scripting language, the library and the TeX engine are named, which is expected in a status file and in source code.
- **This report and `code_audit2/`:** no company names and no e-mail addresses. Software names occur only in my scratch sources (imports, docstrings). The public DOI-registry metadata API appears only as a URL inside `bibcheck.py`.

**E: PASS.** After R5, the acknowledgment line is the only mention of software tools in the paper.

---

## F. STATUS.md item by item

**Header.** The title, author line, 22 pages, both md5 sums, the build description and the clean log are all confirmed (§A). "All five scripts … reproduce their .txt files byte for byte" is also confirmed.

**Results table.** The statements of Theorem 1.1, Corollaries 1.2–1.3, Theorem 1.4 and Proposition 1.5 match `main.tex`, and my re-derivation confirms each (§C). I did not rely on the upstream audit files listed there, except for the upstream literature search mentioned in B7.

**Fixes applied:**
- **F1:** confirmed. Lemma 4.8 (line 399) is stated and proved for 1 ≤ μ ≤ n, with Remark 4.9 at line 408. It is used only for μ = n/2 (Proposition 6.5) and μ = n/28 (Proposition 7.5).
- **F2:** confirmed. Lemma 5.1 (lines 484–503) holds on the whole diagonal of B, since the proof uses only |z| = √2|ξ| < r. The remark is at line 503.
- **C1:** confirmed. Lemma 4.10 (line 412) assumes n ≡ 0 (mod 4), and part (2) uses that n − m = m is even.
- **C2:** confirmed. The macro `\sbar` is defined at line 31 and used in §7 (lines 699–711) and Lemma 7.4; s and s_c are signs only.
- **C3:** confirmed. One rounding convention, ⌈ρ_n^-⌉, is used in Proposition 8.1 (line 803), at line 818, in Theorem 1.1 (line 105), in Table 3 and in the proof of Corollary 1.3.
- **Tube widths:** moot, confirmed. Ovals are certified in octagons with disjoint interiors (Definition 5.2, Proposition 5.3), and §3 uses pieces with explicit widths (δ1)–(δ4).
- **Theorem 3 wording:** confirmed, in the paragraph after Theorem 1.4 (lines 141–143) and open problem 4 (line 899).
- **Remark 4(b) and §7 item 2 omitted:** confirmed; nothing of that kind is in `main.tex`.
- **Remark 5.4(2) → Remark 8.3:** confirmed at line 858, with the gain ≈ 3.6·10⁻⁷ at s ≈ ½ + 1.3·10⁻⁴ and an explicit "heuristic" label. I checked it only through the byte-identical rerun of `tradeoff.py`.
- **Explicit degree 2128:** confirmed in Corollary 1.3 (lines 121–128), its proof (line 829), the abstract and Table 3, and recomputed in interval arithmetic.
- **Southern-cap ovals for m′ odd:** confirmed in the proof of Proposition 7.5 (line 798; see §C6).
- **γ_c ≤ 2.1εnE(c):** confirmed in Lemma 6.3 (line 655) and Remark 6.4.

**Flagged items:**
1. *Rewritten arguments.*
   - The §§5–7 certification scheme is correct (§C4–C6).
   - The closed forms of Lemma 4.12 are correct: hand differentiation, and the interval closed form and quadrature agree to 2·10⁻⁶⁷.
   - The "every n ≥ 2128" argument (§C7) and the (C4) monotonicity are correct.
   - Stating Corollary 1.2 as a liminf is correct and appropriate.
   - The rewritten proofs of Proposition 1.5 and Theorem 1.4 are correct (§C1–C2).
   - The Lemma 4.4 factor, (n+2) versus (n+4), is harmless (O9).
2. *Numerical-only items.*
   - Remark 8.2 is true by my interval check, but it must be labelled numerical (R4).
   - The condition ratios are computed in floating point. All of them hold in interval arithmetic with the margins that STATUS reports: 0.9921 is 0.99212283944, and 0.9974 is 0.997362886701. The paper still needs a rigorous verification statement (R5).
   - Remarks 8.3 and 8.4 are labelled as heuristic or numerical: confirmed.
3. *Citations.* I have now checked them against the sources (§B). The Leydold page numbers are correct, the Pleijel improvements are fairly described, and the Bourgain page range is confirmed. The Badger–Jeznach quotation needs R3, and the credit for the band construction needs R2.
4. *Placement of the mandated sentence:* confirmed (§A).

**Scope.** The paper claims only the lower bound c_N ≥ 0.2510820…. It states that the value of c_N is open (§10, problem 1), and likewise better constants, upper bounds, the size of U in Theorem 1.4, and Leydold's 1996 conjecture. There is no overclaim in the body; the abstract's range of n needs R1.

**F: PASS WITH FIXES.** R1–R5 are not recorded in STATUS; everything STATUS does claim is accurate.

---

## G. Fixes

### Required

**R1 — abstract (line 46): range of n.**
- *Why.* Theorem 1.1 is proved only for n ≥ 1008: §§6–8 assume it, Lemma 6.3 uses sin θ_c(m) ≥ 0.4997 and g_b ≤ 2.042 for n ≥ 1008, and Lemmas 6.1 and 7.1 start at n = 1008. For smaller n the abstract's claim is not proved. For n = 28, for instance, I_n is empty and ρ_n = 0, so the abstract would assert N(g₂₈) ≥ 180.
- Old: `For every $n$ divisible by $28$ we write down a spherical harmonic $g_n$ of degree $n$,`
- New: `For every $n\ge1008$ divisible by $28$ we write down a spherical harmonic $g_n$ of degree $n$,`
- With n ≥ 1008 we have ρ_n ≥ 4, so the abstract's (ρ_n − 1) does not need the ⁺.

**R2 — §1.4 (line 155): credit for the band construction.**
- *Why.* Leydold's proof of his thesis Theorem 1(i) (pp. 63–64; ℓ = 2k) takes u₁ = P_ℓ^k(cos θ) sin kφ and the *unrotated* sectoral harmonic u₂ = P_ℓ^ℓ(cos θ) cos ℓφ, which is positive at every crossing, then adds a smaller zonal term u₃. Up to a rotation about the polar axis and positive factors, u₁ + ε₂u₂ is the first two terms of (1.3). The current sentence presents the unrotated resolver as the paper's own change.
- Old: `our band construction (the first two terms of \eqref{eq:gn}) follows them, with a sectoral resolver $\sin^n\theta\cos n\varphi$ in place of a rotated sectoral harmonic.`
- New: `our band construction (the first two terms of \eqref{eq:gn}) is Leydold's: up to a rotation about the polar axis and positive factors, these two terms are his perturbation of $P_n^{n/2}(\cos\theta)\sin\frac n2\varphi$ by a small multiple of the unrotated sectoral harmonic $P_n^n(\cos\theta)\cos n\varphi$, a multiple of $\sin^n\theta\cos n\varphi$ \cite[pp.~63--64]{Ley93}; he then adds a smaller zonal term, which we do not need. Eremenko, Jakobson and Nadirashvili use a rotated sectoral harmonic instead.`

**R3 — §1.2 (line 76): label inside the Badger–Jeznach quotation.**
- *Why.* The source (arXiv:2401.07268) prints "[Ley96]".
- Old: `is also open [Leydold96].''`
- New: `is also open [Ley96].''`

**R4 — Remark 8.2 (lines 854–856): label it numerical.**
- Old: `\begin{remark}[smaller degrees]\label{rem:smaller}` followed by `Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better. The binding cap condition (C1) allows $\eta=0.00214$, $0.00212$, $0.0021$ for $n=2044$, $2072$, $2100$, and (C0)--(C6) hold there (\texttt{code/caps.txt}).`
- New: `\begin{remark}[smaller degrees; numerical]\label{rem:smaller}` followed by `This remark is a numerical observation (40-digit floating point, \texttt{code/caps.txt} and \texttt{code/count.txt}) and is not used elsewhere. Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better. The binding cap condition (C1) allows $\eta=0.00214$, $0.00212$, $0.0021$ for $n=2044$, $2072$, $2100$, and (C0)--(C6) hold there numerically.`
- The rest of the remark is unchanged. If these three instances are added to the interval script of R5, "numerically" may become "in interval arithmetic"; my interval check confirms them (§C8).

**R5 — §9 (line 868): rigorous verification of the numerical inputs.**
- *Why.* Several proofs rest on numbers computed only in floating point:
  - the proofs of Lemmas 6.1 and 7.1 end with "Table 1/2 shows that they are less than 1";
  - Lemma 6.3 uses g_b ≤ 2.042;
  - Corollary 1.3 uses ρ^-_{2128} > 15 and ρ^-_{2268} > 17.

  These values come from `band.py`, `caps.py` and `count.py`, which use 30–40-digit floating point. Yet §9 says "certified statements use its interval arithmetic", and the abstract says "All proofs are complete".
- *(a) New script.* Add to `code/` an interval-arithmetic script, e.g. `verify_ia.py` with output `verify_ia.txt` (`code_audit2/ia_check.py` can be ported). It should verify:
  - the ratios of (B0)–(B4) at n = 1008, together with g_b ≤ 2.042, sin θ_c(n/2) ≥ 0.4997 and r_b < 10⁻⁷;
  - the ratios of (C0)–(C6) at (1008, 0.005), (2268, 0.002) and (6188, 0.001);
  - ρ^-_{2128} > 15 and ρ^-_{2268} > 17;
  - optionally, the instances of Remark 8.2.
- *(b) Text of §9.* Replace the second sentence of §9:
  - Old (the whole second sentence of §9, line 868; the library name is elided here): `They use the \texttt{…} library; certified statements use its interval arithmetic.`
  - New: `They use an arbitrary-precision library. Every numerical inequality used in a proof is verified in interval arithmetic: the brackets of \texttt{constants.py}, and, in \texttt{verify\_ia.py}, the ratios of (B0)--(B4) at $n=1008$ together with $g_b\le2.042$, $\sin\theta_c(n/2)\ge0.4997$ and $r_b<10^{-7}$ (Lemmas~\ref{lem:Bcheck} and~\ref{lem:gradband}), the ratios of (C0)--(C6) at $(n,\eta)=(1008,0.005)$, $(2268,0.002)$, $(6188,0.001)$ (Lemma~\ref{lem:Ccheck}; the smallest margin is that of (C1) at $(2268,0.002)$, ratio $0.99212\ldots$), and $\rho^-_{2128}>15$, $\rho^-_{2268}>17$ (Corollary~\ref{cor:leydold}). The other entries of Tables~\ref{tab:band}--\ref{tab:count}, the scans up to $n=2\cdot10^5$ and Remarks~\ref{rem:smaller} and~\ref{rem:tradeoff} are floating-point evaluations with 30 or 40 digits and are not used in any proof.`
- *(c) Script table.* Add the row `\texttt{verify\_ia.py} & interval verification of the inequalities listed above\\` to the table of scripts.

### Optional

- **O1.** This is moot if R5's text is used. Otherwise, the library name in §9 is the only software name outside the acknowledgment line.
- **O2.** Line 57: change `(p.~23 of arXiv:1003.4237v1)` to `(pp.~22--23 of arXiv:1003.4237v1)`, because the quoted passage starts at the foot of p. 22.
- **O3.** Line 75: give the location of the EJN quotation by changing `hence $\cN\ge\frac14$, and wrote:` to `hence $\cN\ge\frac14$, and wrote \cite[Remark~1.2]{EJN07}:`.
- **O4.** Line 74: Pleijel's paper treats planar domains. For closed surfaces, add Peetre (1957) or Bérard–Meyer (1982), or write "Pleijel's method, which extends to closed surfaces".
- **O5.** Proof of Proposition 7.5 (line 795): change "no further zeros within distance $\pi/(n+\frac12)>r_c$ of $I_n$" to "… of $\vth_1$ or $\vth_\rho$". That is what (Z) needs and what Lemma 4.8 gives.
- **O6.** §5.2 fixes A > 0, but the southern cap uses A = t′ = (−1)^{m′}t. Replace "(the sign of $A\,a$ plays no role in \S\ref{sec:cert})" with "(if $t'<0$, replace $(A,a)$ by $(-A,-a)$, which changes neither $F$ nor (Z), (K1)--(K5))".
- **O7.** Line 112: change "for every $\eta>0$ and $n$ satisfying" to "for every $n\in28\N$ with $n\ge1008$ and every $\eta>0$ satisfying". §§6–8 assume n ≥ 1008, and Lemma 6.3 uses it.
- **O8.** Script labels. `caps.py` and `count.py` print "Remark 8.3" for the smaller-degree check, which is Remark 8.2 in the PDF. The `tradeoff.py` docstring says "Remark 8.4", which is Remark 8.3. Correct the labels and regenerate the outputs.
- **O9.** Lemma 4.4 (line 360): the proof gives (n+2)/(2 sin θ). Either state that factor or add "(the proof gives $n+2$)".
- **O10.** Remark 4.9 (line 408): "$Q>k^2$" uses the k defined inside the proof of Lemma 4.8; write $Q>(n+\frac12)^2$.
- **O11.** After R5, the proofs of Lemmas 6.1 and 7.1 could point to the interval verification, e.g. "Table~\ref{tab:band} (verified in interval arithmetic, \S\ref{sec:numerics})".

---

## Verdict

**PASS WITH FIXES — 5 required fixes (R1–R5).**

Theorem 1.1, Corollaries 1.2 and 1.3, Theorem 1.4 and Proposition 1.5 are correct. I re-derived every proof, including the rewritten certification and counting arguments of §§5–8. I also confirmed in interval arithmetic every numerical inequality those proofs use; the tightest is (C1) at (2268, 0.002), with ratio 0.99212283944.

The five required fixes are:
- R1: the abstract's range of n;
- R2: the credit for the band construction;
- R3: one label inside a quotation;
- R4: labelling Remark 8.2 as numerical;
- R5: an interval-arithmetic verification statement and script for the numerical inequalities.

None of them affects the truth of a main result.

---

## Confirmation round (revision 1)

**Verdict: PASS.**
- Revision 1 applies all five required fixes correctly.
- The new script `code/certify_intervals.py` rigorously verifies every numerical inequality used in the proofs. The paper's verification statement matches what it checks.
- The other changes are correct and introduce no error or overclaim.
- The fresh build and all six scripts reproduce the committed files.

One non-blocking recommendation remains. A helper in the new script mishandles signs, but this affects no result (CR-1; recommendation CR-O1).

**Files checked.**

| file | md5 | result |
|---|---|---|
| `main.tex` | `ce328ecf0a8d1824abc97c69d980093f` | as stated |
| `main.pdf` | `bb2f2701b1716cc2a0f94e0993d9d63c` | as stated; 22 pages |
| `code/certify_intervals.py` | `ac3eb5370fad434c16752de6e7b75467` | as in `REVISIONS.md` |
| `code/certify_intervals.txt` | `90b7adffb4881244a660bd1c2713d50a` | identical to my rerun |

I read the following:
- `REVISIONS.md`;
- the word diff of `main.tex` between 634bdbc9 and 836347e1;
- the diff of `code/`.

I did not read the other auditor's report beyond what `REVISIONS.md` quotes. All scratch work for this round is in `/tmp`. The only change to the repository is this appended section.

### CR-1. Required fixes, and the certification script

**R1–R5.** All are applied as specified.
- R1: the abstract now says "For every $n\ge1008$ divisible by $28$".
- R2: my credit text for the band construction is used verbatim. It matches Leydold's thesis, pp. 63–64, as checked in round 1.
- R3: the label inside the Badger–Jeznach quotation is now "[Ley96]".
- R4: Remark 8.2 is titled "smaller degrees; numerical", opens with my sentence, and says that (C0)–(C6) hold "numerically".
- R5: §9 now states that every numerical inequality used in a proof is verified in interval arithmetic, and it lists what is verified. The proofs of Lemmas 6.1 and 7.1 and of Corollary 1.3 point to the script, and the script table has a new row.
  - The reviser departs from my text in two acceptable ways. First, a single new script certifies everything, instead of my pairing of `constants.py` with a second script. Second, §9 keeps the name of the arbitrary-precision library. My O1 was optional, and the name is a reproducibility statement, as in the project's other papers.
  - The margin clause was corrected (see CR-2).

**Running the script.** I ran it from a `/tmp` copy at nice 10. It exits 0 with empty stderr. Its output is byte-identical to the committed `certify_intervals.txt`. There are 61 proof checks and 54 supplementary checks, all PASS, as `REVISIONS.md` and the paper say.

**Agreement with my own interval computation.** My computation is `code_audit2/ia_check.txt`, done independently in round 1. The script's enclosures agree with my values to every digit printed by either computation:
- θ₁ = 0.0970632485134102288184519244857, σ₁ = 5.0615392251009269434 and c₀(1/28) = 0.001082072261694334397979295.
- Band ratios at n = 1008: (B0) 4.641·10⁻⁵, (B1) 9.843·10⁻¹⁰, (B2) 5.551·10⁻¹⁶, (B3) 6.977·10⁻⁸ and (B4) 1.29·10⁻⁷. Also g_b = 2.0411106, sin θ_c(n/2) = 0.499751861 and r_b = 3.61219536·10⁻⁸.
- Cap ratios:
  - at (1008, 0.005), (C1) 0.617516 and (C2) 0.62108;
  - at (2268, 0.002), (C1) 0.99212283944 and (C2) 0.495915;
  - at (6188, 0.001), (C1) 0.997362886701 and (C2) 0.435347.
- ρ⁻: the two values used in proofs are 15.31083348 at n = 2128 and 17.7038914 at n = 2268. The others are 14.9983947 at 2100, 3.513997592 at 1008 and 67.16306144 at 6188.
- The instances of Remark 8.2: (C1) ratios 0.99885856, 0.99872904 and 0.99891509; ρ⁻ = 15.084812, 15.410143 and 15.736227.

**Why the method is rigorous.**
- Each inequality is decided by comparing exact rational conversions of the endpoints of outward-rounded enclosures. Exact claims are checked in rational arithmetic.
- Every decimal literal (0.1, 0.49, 0.495, 0.52, 0.4997 and the values of η) is converted to an interval that contains the exact decimal. I tested each one.
- arcsin and arctan are bracketed, and each bracket is confirmed with interval sine or tangent, which are monotone on the ranges used. artanh and arccosh are computed with interval logarithms.
- θ₁ is enclosed by a sign change of S − log 2, which is decreasing by Lemma 4.12(a).
- I spot-checked the library's interval exp, log, sqrt, sin, cos and tan against 150-digit point values. All 5,400 values lie inside their enclosures.

**Coverage.** My round-1 inventory of numerical inequalities used in proofs is:
- Lemmas 3.1, 4.4, 4.10(1), 5.1, 5.4, 6.3, 7.1 and 7.3;
- θ₁ < 0.1, and the admissibility of the three values of η;
- θ_c(n/2) > 0.52, used in the proof of Theorem 1.1;
- 2^{−n}n^{−4}√(n+½) < 1, used after Theorem 1.4;
- (B0)–(B4), g_b ≤ 2.042, sin θ_c(n/2) ≥ 0.4997 and r_b < 10⁻⁷;
- (C0)–(C6) at N₀(η), and s̲ > 1/28;
- 1/(4I(0.005)²) < 1008, ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17;
- the integer arithmetic of Corollary 1.3.

The script checks all of them; nothing is missing. In each case, the reduction from all n to the checked point is a monotonicity argument proved in the paper, which I re-derived in round 1. The §9 statement and the new table row describe exactly script groups [1]–[5]. The supplementary group [6] is correctly described as confirming printed digits.

**A latent defect in the script (non-blocking).** The helper `frac`, which underlies `LO` and `HI`, builds a rational number from the endpoint's `man_exp`. In the installed library version (1.3.0), that mantissa is unsigned. So `LO` and `HI` return the absolute value of a negative endpoint, and they map an infinite endpoint to 0. This has two consequences:
- the guards `assert LO(b) > 0` in `band()` and `cap()`, and the lower range test in `iv_asin` and `iv_atan`, can never fail;
- a ratio whose enclosure blew up to [−∞, +∞] would print as "ratio <= 0" and pass.

Neither happens in the committed run. I ran two modified copies of the script:
- a copy that logs every negative or non-finite endpoint passed to `frac` recorded none;
- a copy whose `frac` keeps the sign and rejects non-finite endpoints produced byte-identical output (md5 `90b7adff…`). In that copy the positivity and range assertions are genuinely in force, and they pass.

So every certified inequality stands. The paper's statement that the script "decides each inequality from the endpoints of outward-rounded enclosures" is true. The fix is recommended so that the script guards itself (CR-O1).

### CR-2. The margin correction and 17.7038…

**My error.** My round-1 report named the wrong point as the tightest margin, in three places:
- the heading of §C8 ("tightest ratio 0.992");
- the proposed text of R5;
- the Verdict ("the tightest is (C1) at (2268, 0.002), with ratio 0.99212283944").

It is the same quantity, (C1), at a different point. (C1) at (6188, 0.001) has ratio 0.997362886701, a margin of 0.26 %. That is tighter than the ratio 0.99212283944 at (2268, 0.002), a margin of 0.79 %. Both values were already in my `ia_check.txt`, and the body of §C8 gives the correct margin of 0.26 %. The error was in naming the location. The reviser's correction is right.

**The paper's new statements.**
- The proof of Lemma 7.1 gives "at most 0.99213" and "at most 0.99737". Both are valid upper bounds.
- §9 gives "0.99212…" and "0.99736…". Both are correct truncations.
- "The smallest margin is that of (C1)" is true over all checked points. Among the 26 checked ratios, the next largest is (C2) at (1008, 0.005), at 0.621.

**17.7038….** The script's enclosure is ρ⁻₂₂₆₈ ∈ [17.70389139, 17.7038914], and my value is 17.7038914. The paper uses "…" after truncated digits (as in 15.3108… and 0.25108207…), so 17.7038… is correct. The old 17.7039… was rounded. The inequality the proof uses, ρ⁻₂₂₆₈ > 17, is unaffected.

### CR-3. The other changes

The diff contains exactly the changes that `REVISIONS.md` lists. I checked each one against the definitions in the paper.
- **Proposition 7.5, condition (Z).** The new text says "no further zeros within distance π/(n+½) > r_c of the ϑ_i". This is what Lemma 4.8 gives, because consecutive zeros are at least π/(n+½) apart. Condition (C3) gives r_c ≤ π/(4(n+1)) < π/(n+½), and the ϑ_i are all the zeros in I_n. Together these give (Z) as stated in §5.2. The old text ("of I_n") did not follow from Lemma 4.8.
- **Lemma 7.3.**
  - The bound θ ≤ θ₁ − n^{−1/2} + r_c holds because Ω_c = [θ_a − r_c, θ₁ − n^{−1/2} + r_c] × ℝ/2πℤ.
  - The formula r_c = q^{1/2}/(40√(2π)nω) follows from r_c = β′_*/(40√2 n²ω) and β′_* = n q^{1/2}/√π.
  - Then r_c < n^{−1/2}, because q ≤ 1 and 40√(2π) > 100; the second inequality is certified by the script.
  - The lower bound θ ≥ arcsin μ′ + η/2 follows from (C0).
- **Southern cap.** In §5.2, F = A a cos νφ. Condition (aBern), condition (Z) and all quantities in (K1)–(K5) depend only on |A|, |a|, |a′|, the zeros of a, and P. So when t′ < 0, replacing (A, a) by (−A, −a) restores A > 0 and changes nothing else, as the new text says.
- **Proposition titles.** The internal labels "Lemma T(a)", "Lemma T(b)" and "Proposition C" are gone.
- **§1.3.** The statement after Theorem 1.1 now restricts to n ∈ 28ℕ with n ≥ 1008, which §§6–8 assume. This removes a slight overstatement.
- **Lemma 4.4.** The new clause is correct. The proof bounds p′/p between −1/(2 sin θ) and (√A + 1)/sin θ ≤ (n+2)/(2 sin θ).
- **Remark 4.9.** "Q > (n+½)²" is correct for μ = 0. It no longer uses the k that is defined only inside a proof.
- **Remark 8.4.** "numerically," is appropriate, because the comparison of c₀(1/(4k)) over odd k is numerical.
- **Proofs of Lemmas 6.1 and 7.1 and Corollary 1.3.** The new pointers to the script are accurate.
- **Bibliographic edits.** All four agree with the sources as I checked them in round 1 (§B1, §B3, §B4):
  - "pp. 22–23" for the Nazarov–Sodin passage;
  - "[Remark 1.2]" for the Eremenko–Jakobson–Nadirashvili quotation;
  - the clause on Pleijel's method;
  - the description of Donnelly's scope.
- **Code diff.** The changes are label-only. The remark numbers 8.2 and 8.3 now match the PDF, and the "Threshold" line printed by `count.py` is corrected. All outputs reproduce.

I found no new error or overclaim.

### CR-4. Build, metadata, scripts

- **Build.** I ran four passes in a fresh `/tmp` directory, and all four exit 0. The log is clean: there are no warnings, no overfull or underfull boxes, and no undefined references or citations. The only lines that match a warning pattern are package-loading and information lines.
- **PDF.** The result has 22 pages and the same size as the committed file (488,568 bytes). It is byte-identical to the committed `main.pdf` except for /CreationDate, /ModDate and /ID. The md5 of my build is `345c59286ed8bf4cad9ee95389d7ad70`.
- **Metadata.** Title is the paper's title and Author is "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, unchanged.
- **Acknowledgment.** Unchanged. It is an unnumbered subsection "Acknowledgments" of one sentence and is the last text before the bibliography.
- **Name and e-mail scan.** A rescan of the revised `main.tex` found no company or product names outside the acknowledgment sentence, and no e-mail addresses. The other hits are:
  - the library name in §9 (see CR-1);
  - a publisher's name in an unchanged bibliography entry;
  - two false positives inside the word "Mathematical" in book titles.

  The new script and its output name only the scripting language and the library.
- **Scripts.** I reran all six scripts (`constants`, `band`, `caps`, `count`, `tradeoff`, `certify_intervals`) one at a time at nice 10, in about 12 s in total. Each exits 0 with empty stderr and reproduces its committed `.txt` file byte for byte.

### Recommendation (non-blocking)

- **CR-O1.** In `code/certify_intervals.py`, make `frac` keep the sign and reject non-finite endpoints, so that the positivity and range assertions take effect. For example:

```
def frac(x):
    sign, man, exp, bc = x._mpf_
    if not man and exp:
        raise ValueError("non-finite endpoint")
    v = Fraction(int(man)) * Fraction(2) ** int(exp)
    return -v if sign else v
```

With this change the output is byte-identical (md5 `90b7adffb4881244a660bd1c2713d50a`), so neither the paper nor `certify_intervals.txt` needs to change.

### Verdict (confirmation round)

**PASS.**
- All five required fixes are correctly applied.
- Every numerical inequality used in a proof is rigorously certified by the new script, which I ran and compared with my own interval computation. The paper's verification statement matches the script.
- The margin correction is right: my round-1 location was wrong, and (C1) at (6188, 0.001), at 0.99736, is the tighter margin.
- 17.7038… is correct.
- The other changes are correct, and the build and scripts reproduce.

CR-O1 is recommended but does not block acceptance.

---

## Confirmation round (revision 2)

**Verdict: PASS.**
- Revision 2 corrects the stated upper bound for c_N, and the corrected statements are right and consistent throughout the paper.
- The new Bérard–Meyer citation is correct.
- The `frac` fix is correct, and the script still certifies every numerical inequality used in the proofs.
- The fresh build is clean, and all six scripts reproduce the committed files.

**Files checked.**

| file | md5 | result |
|---|---|---|
| `main.tex` | `e76c8c302e3a933465bfd4e5ceb220d0` | as stated |
| `main.pdf` | `a956cf46d2c8026b444b5809291cd1f8` | as stated; 22 pages |
| `code/certify_intervals.py` | `6b260839c81315de5331b7ef0ab2ae89` | as in `REVISIONS.md` |
| `code/certify_intervals.txt` | `90b7adffb4881244a660bd1c2713d50a` | unchanged; identical to my rerun |
| `AUDIT_paper_2.md`, before this section | `82f0b71d8e6200ce5e31e5d3cc566947` | the version `REVISIONS.md` quotes |

I read the following:
- the "Revision 2" section of `REVISIONS.md`;
- the word diff of `main.tex` between 836347e1 and 05a62445;
- the diff of `code/`.

The diffs contain exactly the changes that section lists: the five bound statements, the citation and its bibliography entry, and in the code only the helper `frac`. I did not read the other auditor's report beyond what `REVISIONS.md` quotes. All scratch work is in `/tmp`, and the only change to the repository is this appended section.

### CR2-1. The upper bound for c_N

**My miss.** In round 1 (§B4) I called the paper's summary of the upper bounds fair, and I passed revision 1 without flagging it. That was wrong. Three statements claimed more than is known, because each rounds an upper bound down:
- "Pleijel's method gives c_N ≤ 0.69", in the abstract;
- "N(g) ≤ (0.69 + o(1))n²", in §1.2;
- "c_N ≤ 0.691 − δ for some tiny δ > 0", in §1.2 and in items 1 and 3 of §10.

The other auditor's finding is correct.

**What is known.** This combines my round-1 source checks (§B4) with the article read this round (CR2-2):
- Pleijel (1956) proves the bound for planar domains, with the constant 4/j₀,₁².
- Bérard and Meyer (1982, Theorem II.7) extend it to compact Riemannian manifolds with or without boundary. In dimension 2 their constant is γ(2) = 4/j₀,₁².
- Bourgain and Steinerberger lower the constant for planar domains, by a slight and an unspecified amount respectively.
- Donnelly improves the manifold constant γ(n) to γ(n) − ε(n), with ε(n) > 0 unspecified, for relatively compact domains in complete manifolds; these include closed surfaces.
- In 40-digit arithmetic, j₀,₁ = 2.40482555769577276862… (J₀ changes sign across it) and 4/j₀,₁² = 0.69166027612257970767….

So the best known bound is c_N ≤ 4/j₀,₁² − δ = 0.69166… − δ for some unspecified tiny δ > 0. No known result gives a bound below 0.6916.

**The corrected statements are right.**
- The abstract (l. 46) now says "Pleijel's method gives c_N ≤ 0.6917". This is valid, since 0.69166… < 0.6917.
- In §1.2 (l. 73):
  - "N(g) ≤ (0.6917 + o(1))n²" is valid;
  - the unchanged clause "the constant is 4/j₀,₁² = 0.6916…" is a correct truncation;
  - "c_N ≤ 4/j₀,₁² − δ = 0.6916… − δ for some tiny δ > 0" is exactly the known bound.
- Items 1 and 3 of §10 (l. 897, 899) now use "0.6916… − δ". This agrees with §1.2, where "…" marks truncated digits of 4/j₀,₁².
- The passage from the manifold theorem to N(g) is the reduction the paragraph already uses for Courant's bound:
  - on S², the eigenvalue n(n+1) first appears at position n² + 1, so D(g) ≤ ν(n² + 1) ≤ (4/j₀,₁² + o(1))(n² + 1) for every g ∈ Hₙ;
  - Proposition 1.5 gives a nonsingular g′ with N(g) ≤ N(g′) = D(g′) − 1;
  - hence N(g) ≤ (4/j₀,₁² + o(1))n².

**Consistency.** I searched the revised `main.tex` for every Pleijel-type constant and every upper bound for c_N or N(g). The only remaining "0.69" is inside the verbatim Nazarov–Sodin quotation on l. 63. That is their wording, and the next paragraph gives the precise constant. Every other statement agrees with the bound above. The text extracted from my fresh PDF shows the same statements, and no citation is unresolved.

### CR2-2. The Bérard–Meyer citation

- **DOI metadata.** The DOI-registry record for 10.24033/asens.1435 gives:
  - authors Pierre Bérard and Daniel Meyer;
  - the title "Inégalités isopérimétriques et applications";
  - Ann. Sci. École Norm. Sup., vol. 15, no. 3, pp. 513–541, 1982.

  This matches the new entry, including the series "(4)".
- **The article.** I read the scan from the journal archive that the DOI resolves to, in `/tmp`; it is not saved in the repository.
  - The introduction (p. 514) announces "théorème II.7": a numerical constant γ(n) < 1, depending only on the dimension, with lim sup ν(k)/k ≤ γ(n).
  - Part II is titled "Généralisation du théorème de Pleijel-Courant". Its §1 covers a compact manifold whose boundary may be empty, with either the Dirichlet problem or the problem without boundary.
  - Its Théorème 7 (p. 524) reads "Soit N une variété riemannienne compacte à bord (éventuellement vide)" and states lim sup ν(k)/k ≤ γ(n) < 1.
  - §II.8 (p. 525) gives γ(2) = 4/j₀² ≈ 0.692.
- **Conclusion.** `\cite[Theorem~II.7]{BM82}` supports "which extends to closed surfaces". The entry follows the format of the other entries. The list stays ordered by first author ([BH16], [BM82], [Bou15]), and the citation resolves in the PDF.

### CR2-3. The `frac` fix and the certification

- **The change.** Only `frac` changed, and the new helper is my CR-O1 text verbatim.
- **Unit tests** (run in `/tmp`):
  - `frac(−0.75)` is −3/4, `frac(0)` is 0, and `LO`, `HI` of [−2, 3] are −2 and 3;
  - +∞, −∞ and NaN raise `ValueError`;
  - a denominator enclosure [−1, 1] now fails the guard `LO(b) > 0`;
  - the ratio 1/[−1, 1] = [−∞, +∞] now raises an error instead of passing.

  So the guards in `band()`, `cap()`, `iv_asin` and `iv_atan` now take effect.
- **Rerun.** I ran the script from a `/tmp` copy at nice 10. It exits 0 with empty stderr, in 0.6 s. All 61 proof checks and all 54 supplementary checks PASS. The output is byte-identical to the committed file (md5 `90b7adff…`), which is the output I compared in detail with my own interval computation in the revision-1 round. An instrumented copy saw no negative endpoint, and the run raised no error, so there was no non-finite endpoint either.

So the script still certifies every numerical inequality used in the proofs, and it now guards itself.

### CR2-4. Build, metadata, scripts

- **Build.** I ran four passes in a fresh `/tmp` directory, and all four exit 0. The log is clean: the only lines that match a warning pattern are package-loading and information lines.
- **PDF.** The result has 22 pages, letter size, and the same size as the committed file (488,755 bytes). It is byte-identical to the committed `main.pdf` except for /CreationDate, /ModDate and /ID. The md5 of my build is `77597d74565f43ff56187ada54e269a1`.
- **Metadata.** Title is the paper's title and Author is "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Author line and acknowledgment.** Both are unchanged. The acknowledgment is still the last text before the bibliography.
- **Name and e-mail scan.** The revised `main.tex` has the same hits as revision 1, shifted by the three inserted lines, and the new entry has none. There are no company names outside the acknowledgment sentence and no e-mail addresses.
- **Scripts.** I reran all six scripts one at a time at nice 10, in about 13 s in total. Each exits 0 with empty stderr and reproduces its committed `.txt` file byte for byte.

### Verdict (confirmation round 2)

**PASS.**
- The upper bound for c_N is now stated correctly and consistently: 0.6917, and 4/j₀,₁² − δ = 0.6916… − δ. My round 1 missed this overstatement.
- The Bérard–Meyer citation, Theorem II.7, is correct.
- The `frac` fix is correct, and the certification is unchanged and complete.
- The build is clean, with 22 pages and correct metadata.

No problem remains.

