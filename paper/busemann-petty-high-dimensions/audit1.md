Curated by Paata Ivanisvili

# Paper audit 1: `paper/busemann-petty-high-dimensions`

Audited file: `main.tex`, md5 3a29b9c0edab567d86f652893188bf0f (the same at the start and at the end). 22 December 2026, from 13:36 PT.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10.** Theorems 1–4 are correct as printed, and their proofs are complete. All fixes concern the introduction, credits, one reference, and three clarifying half-sentences. `code_audit1/fixes.diff` (md5 929475ca3a48dd925705e39fd0ede523) contains them all; it applies with `patch -p1` and compiles without warnings (17 pages instead of 16).

*Disclosure.* Earlier today I read `targets/volume-product-global/constructor_A.md` and checked a sketch of the direct proof of Problem 8 (`targets/busemann-petty-8-large-n/CHECK_sketch.md`). That direct proof is not in this draft. I had not seen the proof of Theorem 4 before.

## 1. Statements

"Correct" means: I re-derived every line, with constants and hypotheses.

| Statement | Result |
|---|---|
| (2.1)–(2.3), Lemmas 2.1–2.3 | correct |
| Proposition 3.1 (position) | correct. The three cases in (3.1); s₁² ≤ V/2 by contradiction; the pairs (2j−1,2j) for a ≤ CV^(−1/2) (also for odd n); the lower bound by Lemma 2.2 with p = 6 |
| Lemma 3.2 | correct. (f): the Cauchy–Schwarz step gives the lower bound; k may be taken larger than the degree, and this is used for s = −6, −10 |
| Lemmas 4.1–4.3 | correct. −ℒH = c_n(1−t²)^(−3/2)((n−3)t²−1), b_j = c_n((n−3)a_{j−1}−a_j) > 0, no boundary terms, γ_{k,j} ≥ 0. (4.3) also confirmed by quadrature |
| Lemma 4.4, Proposition 4.5 | correct. The position (i) is used only for the mean of \|x\|⁻³P_kl; the traces of \|∇P_kl\|², \|∇V_i\|² are 4q̂ and 9N² |
| Lemma 5.1, Proposition 5.2, **Theorem 3** | correct. The absorption for b > 𝓔 needs Λ^(3/4)n^(−1/4) → 0 |
| Remark 5.3(a) | **not checked twice before: proof complete and correct.** The formal constant: 𝒟 ≈ n(n+4)μ₄²‖r₄‖² gives 9·(36/25)/24 = 0.54 |
| Remark 5.3(b) | **not checked twice before: correct.** ε < 1/3 is needed twice: in Proposition 5.2 and for the factor n^(3ε−1) in Theorem 4; δ → 0 needs only ε < 1/2 |
| Lemma 6.1, Proposition 6.2, **Theorem 1** | correct. No transport map is used |
| Lemma 7.1 (coupling) | **new in this form: proof complete and correct**, see Section 2 |
| Proposition 7.2 | **new: proof complete and correct**, see Section 2 |
| **Theorem 4** with (log n)³, (1.3) | **new exponent (the problem sheet has 5): proof complete and correct** |
| **Theorem 2** | correct, as a consequence of Theorem 4 |
| Remark 7.3 | correct. (c) re-derived: 𝒟(IK) ~ 9n(n+4)/(n+1)², 𝒟(K,(IK)°) ~ (3n(n+3)/2)·((n+4)/(n+1))², times ε²‖Q‖²; the quotient is 6/((n+3)(n+4)) |
| Proposition 8.1 with its last two sentences, the remark on n = 2 | correct. For the hexagon h_KA_K = √3 with circumradius 1 |

## 2. The parts I attacked hardest

**Section 7.2, Step 1.** f is bounded, so (4.5) applies, and (7.2) in both variables gives a⁻²E D. In (7.4) I checked the four cases |X−X′| ≶ 1, |Y−Y′| ≶ 1 separately. The case that is only sketched ("by symmetry") is right: the difference in y is bounded by 2|x|⁻¹ζ′β[P+β(P+P′)](t_*), and ζ = 1. For the mixed second difference, ⟨v_s,w_t⟩ is a convex combination of the four scalar products, so its modulus is at most t_*. ζ depends on (X,X′) and ζ′ on (Y,Y′); so (E ζ²ζ′²)^(1/2) = τ², although ζ and W are dependent. Each term of W has the size n^(ℓ−m−1), and a⁻² ≤ Cn gives (7.3).

**Step 2.** The second bound uses Lemma 6.1 for L: E|X′|⁻⁹Q(X′)² = E|X′|⁻¹·∫r_LQ². The Taylor terms are V, N, q̂^(1/2), ‖q‖ in this order. Powers: √n·Λn²(n^(−5/2)+n^(−3)n^(1/2)) = 2Λ.

**Lemma 7.1.** E y ≤ n(e^(θ/n)−1) ≤ 2θ for θ ≤ 2, n ≥ 3. Oddness gives the median 0 for ⟨U,e⟩, and the Gaussian mean over e turns |DU e| into the Hilbert–Schmidt norm. The bound for |∇F| has the factor F^(1/2) only in front of y^(1/2), and this is what makes τ² ≤ Cθ log n possible. The passage to general bodies is right: the constants for K_i converge, and min(|x−x′|,1)² is bounded and continuous.

**Order of the constants.** Position (absolute c, C) → Λ → c₀ and the constants in (ii) for L in Lemma 7.1(b), which depend on neither n nor θ → η₄, η₆ for L → n₀. There is no circle. The paper leaves this to the reader (fix 10).

**Theorem 4 → Problems 5 and 8.** For (P5) the right side is 0. For (P8), Hölder's inequality gives C₀ⁿ|IK|^(n+1) ≤ |K|ⁿ|K°|, so 𝒟(K,(IK)°) ≤ 𝒟(IK)−𝒟(K); with a factor < 1 all deficits vanish. No position, and no linear invariance of (P8), is needed. The equality cases are used correctly.

## 3. Quoted theorems

| Source | Opened | Result |
|---|---|---|
| Klartag 2023, Theorem 1.2, (1.4) | yes | ψ_n ≤ C(log n)^(1/2) and ¼ ≤ ψ²/C_P ≤ π. This is (K); the L¹ form with the median is the usual equivalent form |
| Carbery–Wright, Theorem 8 | yes | for all 0 < q < ∞, log-concave μ and α > 0; with d = k, q = kp it is the inequality quoted in (CW) |
| Lovász–Vempala, Theorem 5.14 | yes | part (e) is the upper bound for isotropic densities; (D) follows by a linear map |
| Hensley, Fradelizi: 1/12 ≤ vf(0)² ≤ 1/2 | through Klartag (1.1) | agrees |
| Alfonseca–Kim, Theorem 2, Remark 3 | yes | as described |
| Milman–Shabelman–Yehudayoff, Section 9.2 | yes | the quotation is exact; the text also confirms Lutwak's Open Problem 12.6 |
| Alfonseca–Nazarov–Ryabogin–Yaskin 2021 | Sections 1, 2, 4 in part | invariance and isotropic position as described |
| Eldan–Klartag; Klartag 2007 | text search only | Brenier map and a Poincaré-type inequality are used in the first |
| the three KLS preprints | abstracts | they exist, see fix 9 |
| Caffarelli, Borell, Schneider, Lutwak, Day, Petty, Balestro–Martini–Shonoda, Ivaki | not opened | standard, or cited as in the companion papers |

All DOIs in the bibliography except two were compared with Crossref: they agree. Reuter's entry is wrong (fix 4). Klartag's DOI is not in Crossref, but it is printed on the paper. The arXiv listings for "Busemann–Petty" up to 20 December 2026 contain nothing on Problems 5 or 8 for general bodies.

## 4. Issues, all MINOR (exact replacements in `fixes.diff`)

1. **Section 1.4, energy inequality.** The contribution of the high degrees is called "very small". The paper proves only Cn⁻² for it, the same order as the bound for 𝓔. (Earlier versions had an arbitrarily small error.)
2. **Section 1.4, Problem 5.** "δ ≤ Cn𝓔" is not proved. Proposition 5.2 has 𝒩(r) in place of 𝓔.
3. **Section 1.5, last sentence.** The list of bodies for which (1.1) is open is right only for large n. For small n Theorem 3 gives nothing.
4. **[Reu26].** The paper has appeared: Trans. Amer. Math. Soc. 379 (2026), no. 5, 3043–3061 (zbMATH; the companion paper on flotation has the same data).
5. **Section 1.3, [OMN26].** The cited folder `bp5-complex-polarity-rigidity` claims, for every n ≥ 3 and without closeness, that a solution of (P5) whose section function has finitely many harmonics is a ball. This is the result there that is closest to Section 8, and it is not mentioned.
6. **Novelty sentence.** House style: "as far as we can tell".
7. **(1.3).** By Theorem 3 it says something new only if log(C₂/C₁) is below a constant times 1/(n log n). The reader should be told.
8. **Two places:** "cannot be smaller than of the order n⁻²" → "cannot be of smaller order than n⁻²".
9. **Remark 5.3(b).** The preprints state bounds for the isoperimetric or the Poincaré constant, one of them only for the latter. (K) follows by (1.4) of Klartag 2023.
10. **Section 7, two half-sentences.** (7.2) is stated for bounded Φ but used for the unbounded P (monotone convergence, as P ≥ 0); the constants of L, hence η₄ and η₆, are absolute.

## 5. For the merger

- **Problem 8 for n = 5.** `targets/busemann-petty-8-small-n/constructor_A2.md` claims a proof (13:01 PT); it is still in checks. "5 ≤ n < n₀" is right today. If n = 5 is recorded, change the abstract, Section 1.3 ("For n = 3 and n = 4 …"), Section 1.5, the title of [Iv3], and `STATUS.md`.
- The sheets have Theorem 4 with (log n)⁵. After this audit the exponent 3 has a complete proof in the paper, read by one auditor.
- `code/` of the paper was not rerun.

## 6. Own checks

`code_audit1/check1.py`, output `check1_output.txt` (floating point, evidence only, no common code with the paper): (4.3) for n = 8, 15, 40 to 5·10⁻¹²; the bounds of Lemma 4.2 for n = 20, 200, 2000; Lemma 5.1 on random polytopes in ℝ³ and ℝ⁵ (equality up to rounding occurs, no violation); (7.4) on 2400 random quadruples (largest quotient 0.018); the identities behind Lemma 4.4 for a random trace-free tensor; Remark 7.3(c) for n = 3, 7, 50.
