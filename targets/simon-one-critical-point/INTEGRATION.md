Curated by Paata Ivanisvili

# INTEGRATION: target `simon-one-critical-point` (problem N149; 29 December 2026, PT)

Contents: (a) proposed fields for `problems.yaml`; (b) line for `catalog/openness/E2_approx_fourier.md`; (c) files changed or created; (d) what was not done; (e) the by-product in Section 12 of the blind reconstruction.

## (a) Proposed fields for `problems.yaml`, entry N149

The status is not changed here (`progress: partial`, `result: partial`, `literature_status: PARTIALLY SOLVED`).

`our_status` (complete new field; the old text is kept, with a third case, one sentence on the circle, one credit and a new list of open cases):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the question is when the sum rule functional Λ_A(J) of a Jacobi matrix is finite, for a polynomial weight A ≥ 0. It is answered for all J in three cases. (1) If A(±2) ≠ 0 and all zeros of A in (−2, 2) have multiplicity 2 or 4, at arbitrary points, then Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶ and the quadratic condition ⟨A(J_0)dj, dj⟩ < ∞ holds with dj replaced by dj − B(dj), where B(dj) is an explicit quadratic expression of finite range; if there are double zeros as well, one more condition, in ℓ⁴, is added. Eigenvalues outside [−2, 2] are allowed. For one zero 2c of multiplicity 4 the condition is written out in p_n and q_n; for c = 0, for example A = x⁴, it is p_n − 1, q_n ∈ ℓ⁶, q_{n−1} + 2q_n + q_{n+1} ∈ ℓ² and p_n + 2p_{n+1} + p_{n+2} − 4 + q_n²/2 ∈ ℓ². (2) If all zeros of A in [−2, 2] are double, also at ±2, the condition is the quadratic condition together with dj ∈ ℓ⁴. (3) If the zeros of A in [−2, 2] are exactly 2 and −2, both of multiplicity 2k, for example A = (4 − x²)^(2k), the condition is dj ∈ ℓ^(2k+2) together with the quadratic condition, which says here that the 2k-th differences of p_n and of q_n are in ℓ²; for k = 1 and compact J − J₀ this is a theorem of Kupin (2004), and for k ≥ 2 it answers a question of Kupin (2005) for the weights (4 − x²)^(2k+1/2). The assumption on the zeros matters: if 0 is a third zero of the same multiplicity 2k ≥ 4, the same condition is not sufficient. If A(±2) ≠ 0, zeros of every multiplicity in (−2, 2) are covered under the single assumption dj ∈ ℓ⁶: then Λ_A(J) < ∞ if and only if the quadratic condition holds with dj replaced by dj − Q(dj), Q an explicit quadratic expression of finite range, together with one condition in ℓ⁴ if there are double zeros. If A has an interior zero of multiplicity at least 4 (apart from one exceptional configuration of zeros), then no condition of the form ''quadratic condition and dj ∈ ℓ^r'' is a characterization. For every A, if dj ∈ ℓ⁴, the functional is finite if and only if the quadratic condition holds. On the circle, Lukic''s modification of Simon''s conjecture (the condition is a decomposition of the Verblunsky coefficients into pieces that oscillate at the critical points) is true whenever all critical points have multiplicity at most 2, and for all multiplicities if the coefficients are in ℓ⁶, in both cases for complex coefficients; ℓ⁶ cannot be replaced by the intersection of all ℓ^p, p > 6. Simon''s conjecture itself is true for one critical point of any order m: ∫(1 − cos(θ − θ₀))^m log w > −∞ if and only if (S − e^(−iθ₀))^m α ∈ ℓ² and α ∈ ℓ^(2m+2), and more generally for critical points that are the vertices of a regular polygon and have equal multiplicities. If multiplicity 3 is allowed, the decomposition is in general neither sufficient (Yan 2026, preprint) nor necessary, also for real coefficients and for Jacobi matrices with spectrum [−2, 2], for example for A = (x − √2)⁶ and for A = (2 − x)²(x − 1)⁴. For zeros of every multiplicity there are exact conditions in two classes of slowly varying coefficients: if the first differences of p_n and q_n are in ℓ², the condition is 2(p_n − 1) ± q_n ∈ ℓ^(μ± + 2), where μ± is the multiplicity of ±2 as a zero of A; if the coefficients are of bounded variation modulo a period N, it is a sum over the gaps and the band edges of the local N-periodic matrices. A two-sided estimate of the functional for block Jacobi matrices with the weight x⁴ gives a second form of the condition for some of the weights in (1). Known before: A = U_l² (Theorem 6.4 of the source) and A = (4 − x²)² with compact J − J₀ (Kupin 2004); on the circle the case that the multiplicities add up to at most 2 (Simon; Simon and Zlatoš 2005) and conditional or one-sided results (Yan 2018 for one critical point of any order, sufficiency; Golinskii and Zlatoš 2007 for coefficients in ℓ⁴; Lukic 2013 and Du 2023, preprint, for coefficients in ℓ⁶ with additional assumptions on differences; Breuer, Simon and Zeitouni 2018). New as far as we can tell. Open: dj not in ℓ⁶ if A has a zero of multiplicity at least 6 in (−2, 2); all J if A has a zero at 2 or −2 and a zero of multiplicity at least 4 in [−2, 2], except when the zeros in [−2, 2] are exactly ±2 with equal multiplicities (simplest open case: A = (2 − x)⁴); on the circle, the right condition for several critical points with some multiplicity at least 3, other than regular polygons with equal multiplicities, and coefficients not in ℓ⁶'
```

`short_title` (complete new field):

```yaml
  short_title: 'Jacobi counterpart of Simon''s higher-order Szegő conjecture: exact if A(±2) ≠ 0 and interior zeros have order ≤ 4 or dj ∈ ℓ⁶, and if the zeros are ±2 with equal order; on the circle, Simon''s conjecture is true for one critical point of any order, and Lukic''s for multiplicities ≤ 2 or α ∈ ℓ⁶'
```

`status_refs` (complete new field; the first twelve entries are the present ones, with one word changed in the entry for Kupin 2005, the last three are new):

```yaml
  status_refs:
  - label: the source itself — A = U_l² (Chebyshev weights)
    url: https://arxiv.org/abs/math/0311469
    locator: Thm 6.4
  - label: S. Kupin, Proc. Amer. Math. Soc. 132 (2004) — A = (4 − x²)²
    url: https://doi.org/10.1090/S0002-9939-03-07244-7
    locator: Thm 0.1
  - label: M. Lukic, Constr. Approx. 38 (2013) — disproves Simon's OPUC conjecture, which the question imitates, and proposes a modified one, with doubts
    url: https://doi.org/10.1007/s00365-013-9197-z
    locator: Thm 1.3, Cor. 1.4, Conj. 1.2
  - label: A. Laptev, S. Naboko, O. Safronov, Comm. Math. Phys. 241 (2003) — characterization for A = x², and for A = U_l² if dj ∈ ℓ³
    url: https://doi.org/10.1007/s00220-003-0924-3
    locator: Thm 1.2, Thm 1.1
  - label: S. Kupin, J. Funct. Anal. 227 (2005) — weights (4 − x²)^(m − 1/2), sufficient conditions; asks for necessary and sufficient ones
    url: https://doi.org/10.1016/j.jfa.2005.04.016
    locator: Thm 3, Cor. 4, Section 6.2
  - label: M. Lukic, Constr. Approx. 44 (2016) — on the circle, one critical point of any order, if the differences of the coefficients are in ℓ²
    url: https://doi.org/10.1007/s00365-015-9320-4
    locator: Thm 1.1
  - label: J. Breuer, B. Simon, O. Zeitouni, Duke Math. J. 167 (2018) — on the circle, sufficiency for multiplicities 2, 1 and real coefficients
    url: https://doi.org/10.1215/00127094-2018-0027
    locator: Thm 9.1
  - label: J. Yan, arXiv 2026 — on the circle, Lukic's modified condition is not sufficient for multiplicities (3, 3) (preprint)
    url: https://arxiv.org/abs/2607.26419
    locator: Thm 1.1
  - label: M. Lukic, Comm. Math. Phys. 306 (2011) — new exceptional points from combinations of critical frequencies
    url: https://arxiv.org/abs/1008.3844
    locator: Thm 1.1, Thm 1.2
  - label: Z. Du, arXiv 2023 — on the circle, several multiplicities if α ∈ ℓ⁶ and the differences of α are in ℓ³; Theorem 5.9 for all even weights with a zero of order at least 4 at θ = 0 (preprint)
    url: https://arxiv.org/abs/2312.01323
    locator: Thm 4.19, 4.52, 5.9, 5.12
  - label: D. Damanik, R. Killip, B. Simon, Ann. of Math. 171 (2010) — sum rule for block Jacobi matrices with weight 1
    url: https://arxiv.org/abs/math/0702388
    locator: Thm 10.1
  - label: L. Golinskii, A. Zlatoš, Constr. Approx. 26 (2007) — on the circle, all multiplicities if α ∈ ℓ⁴
    url: https://arxiv.org/abs/math/0509192
    locator: Thm 1.4
  - label: B. Simon, A. Zlatoš, J. Approx. Theory 134 (2005) — on the circle, multiplicities that add up to 2
    url: https://doi.org/10.1016/j.jat.2005.02.003
    locator: Thm 1.3, Thm 1.4
  - label: J. Yan, Constr. Approx. 48 (2018) — on the circle, one critical point of any order, sufficiency of Simon's conditions
    url: https://arxiv.org/abs/1706.07925
    locator: Thm 4
  - label: D. Piao, arXiv 2026 — on the circle, one critical point of any order, claims the necessity of Simon's conditions; the statement is true, but Proposition 8.4, on which the proof rests, does not hold as stated (preprint)
    url: https://arxiv.org/abs/2605.06722
    locator: Thm 1.1, Prop. 8.4
```

Other fields: `papers` add `simon-one-critical-point`; `target: simon-one-critical-point` (the older targets are named on the sheet); new keywords: "one critical point", "Zakharov–Shabat system", "Korteweg–de Vries equation".

## (b) Line for `catalog/openness/E2_approx_fourier.md`, block P028-Q1

> - Update 2026-12-29 (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 16–18; `targets/simon-one-critical-point/AUDIT.md`; `paper/simon-one-critical-point`): on the circle Simon's conjecture is true for one critical point of any order m, ∫(1−cos(θ−θ₀))^m log w > −∞ ⇔ (S−e^{−iθ₀})^mα ∈ ℓ², α ∈ ℓ^{2m+2}, and for the vertices of a regular polygon with equal multiplicities; for all J in the class, if the zeros of A in [−2,2] are exactly ±2, both of multiplicity 2k, Λ_A(J) < ∞ ⇔ (r2) and dj ∈ ℓ^{2k+2} (k = 1 and compact J−J₀: Kupin 2004; k ≥ 2 answers the question in Kupin, J. Funct. Anal. 227 (2005), Section 6.2, for odd m); if 0 is a third zero of the same multiplicity 2k ≥ 4, this is not sufficient. Known: "⇐" for one critical point, J. Yan, Constr. Approx. 48 (2018), Theorem 4. Correction to the lines above: D. Piao, arXiv:2605.06722, claims "⇒" for one critical point; the statement is true, but Proposition 8.4 there, on which the proof rests, does not hold as stated (own check of 29 December 2026). Open: A(±2) ≠ 0 with a zero of multiplicity ≥ 6 in (−2,2) and dj ∉ ℓ⁶; A(2)A(−2) = 0 with some zero of multiplicity ≥ 4, except for zeros exactly at ±2 with equal multiplicities (simplest case A = (2−x)⁴); on the circle several critical points with some multiplicity ≥ 3, other than regular polygons with equal multiplicities, for α ∉ ℓ⁶.

## (c) Files changed or created

| File | What |
|---|---|
| `targets/simon-one-critical-point/AUDIT.md` | new |
| `targets/simon-one-critical-point/INTEGRATION.md` | new (this file) |
| `targets/simon-one-critical-point/code_integration/` | new: `preprint_prop_8_4.py` (counterexample to Proposition 8.4 of arXiv:2605.06722), `check_sumrule_geronimus.py` (Lemmas 2.3 and 2.6 of the paper), `check_energies.py` (normalization of the limit energies), `check_third_wave.py` (Proposition 11.1), `check_one_edge.py` (Proposition 11.2), `check_byproduct.py` (Section (e) below), each with its output; evidence only |
| `paper/simon-one-critical-point/main.tex`, `main.pdf`, `STATUS.md` | new paper, draft, paper audit pending |
| `problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.tex`, `problem.pdf` | "Our progress" with the corrected "Open" sentence; Section 2 (Piao, Kupin); Theorems 16, 17, 18; outlines; credits; "What remains"; audit record; third paper |

Not touched: `constructor_A.md`, `audit_hostile_A.md`, `blind_*`, the first two papers, `problems.yaml`, the catalog and all other files.

## (d) What was not done, and open points

1. The paper audit is pending. Points to attack: `paper/simon-one-critical-point/STATUS.md`, Section 4.
2. Propositions 11.1 and 11.2 of the paper (Theorem 18(c), (b) on the sheet) come from Remarks (c), (b) of the constructor. The first was checked by the hostile auditor and by the integrator, the second was proved by the hostile auditor and checked by the integrator. They were not in the blind statements. The sheet and STATUS.md say so. The paper auditors should treat them as new.
3. Not integrated: Remark (a) of the constructor (a heuristic), the numerical minima of the quotients, the statement that for A = (2−x)⁴ the condition "should be right" (only a scaling test).
4. The introduction of the first two papers still says that the necessity for one critical point is "claimed in the unrefereed preprint". This is not wrong, and no change was asked for. A dated note there could refer to the new paper.
5. Kupin's question for the weights (4−x²)^{m−1/2} with even m stays open for general J.
6. Not opened: see STATUS.md, Section 6.

## (e) The by-product in Section 12 of the blind reconstruction

*Statement there (Theorem D).* Let W ≥ 0, W ≢ 0, be any trigonometric polynomial of degree ≤ L. Then ∫W log w > −∞ if and only if α_n → 0 and Σ_n|α_{n+L} − Ψ_W(α_n,…,α_{n+L−1})|² < ∞, where Ψ_W is a function of L variables that is defined by W: write W + |B|² = |A_B|² (Fejér–Riesz) and choose the polynomial B of degree ≤ L−1 such that f_B = B/A_B has the first L Schur parameters α_n,…,α_{n+L−1}; then Ψ_W is the next Schur parameter of f_B. For W = 1 − cos θ one gets Ψ_W(a) = a/(1+|a|).

*Is it correct?* As far as I can see, yes. I derived every step of Lemmas 12.1, 12.2 and of Theorem D again and found no gap. My own numerical test (four weights with L = 2, 3, random parameters) agrees with the two-sided bound of Lemma 12.2, including the explicit lower constant |D(0)|². It has not been audited, so it is in the paper and on the sheet nowhere.

*Is it new?* Its two ingredients are known.
- That for every W there is a criterion with a local density of one sign is Theorem 2.3 of Denisov and Kupin (J. Approx. Theory 139 (2006), arXiv:math/0404506), the translation of Section 3 of Nazarov–Peherstorfer–Volberg–Yuditskii to the circle. The statement for the line at the end of Section 12 is Corollaries 3.3 and 3.4 of the latter paper.
- The minimizer of −∫W log(1−|f|²) with prescribed first Taylor coefficients is known in systems theory: Byrnes, Georgiou, Lindquist, IEEE Trans. Automat. Control 46 (2001), 822–839 (generalized entropy criterion; interpolation with a degree constraint), and for all log-integrable W Karlsson's thesis (KTH), Theorem A.3 in Paper A. This is Lemma 12.1(a); part (b) is close to the parametrization theorems there.

I did not find the combination: the explicit density, comparable to |α_{n+L} − Ψ_W|², and Theorem D itself. The search was short (two web searches, four arXiv queries). A proper search must include the literature on rational covariance extension.

*What it would give for the open part.*
- On the circle: an exact condition for all critical points with all multiplicities and for all α, without α ∈ ℓ⁶. It says that α is, up to ℓ², an orbit of a fixed nonlinear recursion whose linear part is ∏(S−e^{−iθ_k})^{m_k}. This is the condition that is missing in the last paragraph of "What remains" on the sheet, but in an implicit form, without ℓ^p conditions.
- By the Geronimus relations: the same for all Jacobi matrices with spectrum [−2,2] and all polynomial weights A ≥ 0, also with zeros at ±2.
- For general J ∈ 𝒥 (eigenvalues outside [−2,2]) it gives nothing beyond the known existence statement: the minimizers on the line are not computed. So it would not finish N149, whose question is the role of the quadratic condition (r2) for all J.
- It could be a tool for ℓ^p conditions at critical points with different multiplicities, by expanding Ψ_W near 0. Ψ_W is not analytic at 0 (see a/(1+|a|)), so this is not automatic.

*Proposal.* A separate target with its own hostile audit and literature search. The proof is two pages long.
