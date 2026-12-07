**STATUS (2026-12-07 15:50 UTC): NEARLY COMPLETE — all verdicts final; one numerical run (Example H, n = 3, int M) still running, its line in §6 will be filled in.**

# Hostile audit (with literature check) — target convex-body-domination (N032 = P114-Q3)

Audited version: `constructor_A.md` as of 2026-12-07 15:12 UTC (33552 bytes; finished 07:16 PT per `AUDIT.md`).
Sources checked against: P114 TeX (`data/src/P114/main.tex`: Lemma 3.2 `lemma_scalar_to_vector`, Thm 3.4, §3.2.2 with Lemma 3.5 =
Lerner NYJM 2016 Lemma 3.2, §3.3 big Haar shifts, Thm 3.7), Hytönen arXiv:2301.00617 (TeX), Laukkarinen–Lorist arXiv:2608.24802
(TeX); both downloaded to `/tmp/cbd_host/` (not in the repository). Own code: `code_audit/` (single-threaded, outputs `*.out`).

## 0. Verdicts

| item | verdict |
|---|---|
| Prop. 1.1 | VALID |
| Prop. 1.2 | VALID WITH FIXES (F1: an unproved side remark) |
| Lemmas 2.1–2.9 + Prop. 2.7 (block) | VALID |
| Thm 2.10 (R2) | VALID |
| Thm 2.11 (R3) | VALID |
| Lemma 3.1 (with input (CZ1)) | VALID WITH FIXES (F2 measurability of the local grand maximal truncation, F3 justification of the weak (1,1) bound of the ℓ²_n-valued maximal truncation) |
| Thm 3.2 (R4) | VALID |
| Thm 3.3 (R5) | VALID (cosmetic: make the MM*-reference precise, F4) |
| Thm 4.1 (R6) | VALID as a conditional statement; but hypothesis (H6) is FALSE for the Hilbert transform already for n = 1 (§4 below), so the "Status of (H6)" paragraph and the summary bullet "R6 … general T" are wrong as written (F5) |
| Prop. 5.1 | VALID WITH FIXES (F6: side remark omits hypothesis (iii) of P114 Lemma 3.2) |

**No fatal error found.** Every inequality and constant in §§1–3 was re-derived by hand; the constants of §2 were also checked
numerically by independent code (exact rational Gram matrices for n ≤ 10, exact zonotope evaluation of P_{1,1} for n = 2, 3, exact
kernel antiderivatives for the Hilbert pairing). All fixes are minor and listed in §8.

## 1. Section 1

* **Prop. 1.1.** Absolute convergence of the Minkowski series for a.e. x (sparse operator bounded on L²), compactness, support
  function h_{K_x}(θ) = C Σ_{Q∋x} ⟨|θ·f|⟩_Q, linearity θ·Tf = T(θ·f), separation theorem; the θ-independent null set via a countable
  dense set of θ and continuity of both sides (h_{K_x} is a finite sublinear function). Correct.
* **Prop. 1.2.** Checked: (b) with θ = g(x) (allowed because (b) holds for all θ off one null set); degenerate case (replace g by
  P_V g; K·⟨⟨P_V g⟩⟩ = K·⟨⟨g⟩⟩ since K ⊂ V); John position B ⊂ AK ⊂ √n B in V; h_K(b) = h_{AK}(A^{-T}b) ≤ √n|A^{-T}b|;
  |v| = c_n^{-1}∫|θ·v|dσ; h_{A^{-T}L}(θ) = ⟨|θ·A^{-T}g|⟩_Q; ∫h_{A^{-T}L}dσ ≤ sup_{θ∈AK} h_{A^{-T}L}(θ) = K·L;
  c_n^{-1} = √π Γ((n+1)/2)/Γ(n/2) ≤ √(πn/2) (Gautschi; numerically max ratio 0.99995 for n ≤ 5000). Correct, with factor √(π/2)n.
  **F1:** the sentence after the proof, "The factor n is sharp up to constants in general", is not proved: the quoted fine-coordinate
  example shows only that the passage pointwise → form loses at least c√n (P^pw ≈ √n while K·L ≲ 1). Delete or tag [open].

## 2. Section 2 (lower bounds)

* **Test functions, (S1)–(S4):** verified for both patterns (F_k, G_k ∈ [0, s_k/4], vanish on s_kℤ; supports are s_k-periodic of
  density 1/2).
* **Lemma 2.1** (splitting; cross terms vanish in complementary coordinate subspaces) — correct.
* **Lemma 2.2** — correct (Hölder duality for scalar bodies; α^{1/r}(1−α)^{1/s} ≤ (α(1−α))^{1/2} for r, s ≤ 2; coarse
  non-straddled k: J inside one closed cell of mesh s_k/4, so α ∈ {0,1}).
* **Lemma 2.3** — correct: L^r-body ⊂ L²-body for r ≤ 2; L²-body = G^{1/2}B; product of ellipsoids = ‖G^{1/2}H^{1/2}‖;
  diagonal |J∩E| ≤ t/2 + s/4 (checked min(ρ', s/2) ≤ ρ'/2 + s/4); off-diagonal |∫_J f_j f_k| ≤ |F_k(a)| + |F_k(b)| ≤ s_k/2 because all
  interior cell endpoints are multiples of s_j/4, hence of s_k (needs 2^{L(k−j)−2} ∈ ℕ, true for L ≥ 3); row sums
  m2^{−Lm}/2 ≤ 2^{−L−1} (monotone in m) and Σ_i 2^{−Li}/2 = 1/(2(2^L−1)); Schur. ρ_3 = 0.88393 < 0.884.
* **Cor. 2.4** (|T| ≤ 1 since 2^L > 4; endpoint 0 or 1 lies on every grid) and **Lemma 2.5** (P(I) = (|J|/|I|)^σ P(J): optimal φ
  vanishes off J and is rescaled by (|I|/|J|)^{1/r'}) — correct.
* **Lemma 2.6** — correct: (i) minimal j ∈ N(J) gives δ_j(x) < t and s_k > 4t for all k ∈ N(J); (ii) count of m ≥ 0 with
  2^{−Lm}s_j > 4δ_j, each summand ≥ 1/L since δ_j ≤ s_j/8; (iii) δ_j/h uniform on [0, 1/2] on each cell, E log₂(2/V) = 1 + 1/ln 2.
* **Prop. 2.7** — correct; arithmetic: (1,1), L = max(n,3): 0.8839 + 0.25(2 + 2.443) + 2(1.1339) = 4.2625 ≤ 4.27; general
  r, s ∈ [1,2]: 0.884 + 0.5·4.443 + 2·1.384/(σ−1) = 3.1055 + 2.768/(σ−1). Measurability: M_{r,s} is lower semicontinuous (P(I)
  depends only on the closure of I, so open intervals suffice); in any case the proof only needs the measurable majorant
  ρ_L + β(1 + N*).
* **Lemma 2.8** — correct. J ↦ J^s is an involution of the dyadic intervals, so S permutes the Haar basis (unitary). S = 2S', where
  S' has kernels K_K = ½[h_{K+}⊗h_{K−} + h_{K−}⊗h_{K+}], |K_K| ≤ 1/|K|, constant on R×S for R, S ∈ ch²(K), T_K1_K = T_K^*1_K = 0:
  a big Haar shift of complexity 1 in the sense of P114 §3.3, so P114 Thm 3.7 (vector dimension 1) gives scalar pointwise sparse
  bounds with absolute constants. f_k = Σ_{P∈D_k}|P_−|^{1/2}h_{P_−}, hence Sf_k = g_k (confirmed numerically to 2e-16).
* **Lemma 2.9** — correct. Fourier coefficients, χ(m), c_H = 4G/π² = 0.3712268727 re-derived; independently, Σ_{|j|≤400} κ(j)
  computed from the exact antiderivative Ψ(u) = u log|u| − u equals 4G/π² to 8e-11. Decay |κ(j)| ≤ 1/(32π(|j|−1)³): the constant is
  asymptotically sharp (κ(j) ~ −1/(32πj³); observed max ratio 0.994). Boundary error bound 1 + (ζ(2)+ζ(3))/(16π) = 1.0566; the true
  error is −0.0694 for all N ≥ 8 (so the bound is very loose but valid). Λ_H(n) ≥ 0.37n − 0.16 confirmed for (n,L) up to (20,20).
* **Thm 2.10** — correct: Σ_{I∈S}|I|P(I) ≤ η^{−1}Σ|E_I| inf_{E_I}M ≤ η^{−1}∫M; κ_S = 1/2, κ_H = 0.37 − 0.16/n ≥ 0.21; n/8.54,
  0.21/4.27 = 0.0492, 0.37/4.27 = 0.0867. (The summary bullets n/8.6, n/20.5, n/11.5 are weaker but consistent.) Sign flips g_k → −g_k
  preserve (S1)–(S4) and P, so Remark (1) is right.
* **Thm 2.11** — correct: P^pw(Q) = |Q|^{−2}∫∫|g(x)·f(y)| arises from Prop 1.2's first step; fine block by Cauchy–Schwarz,
  tr(HG) ≤ ‖G‖ tr H ≤ 0.884·(3/4)n, √0.663 = 0.814; coarse non-straddled coordinates give 0 on J×J; integral 3(0.815√n + ¼) +
  ¼(1 + 2.443) ≤ 2.45√n + 1.62 ≤ 4.07√n; 0.5/4.07 = 1/8.14, 0.21/4.07 = 0.0516.

## 3. Section 3 (upper bounds for Dini CZOs)

* **(CZ1).** n-independence is correct: T⊗I_n is an ℓ²_n-valued CZO whose kernel constants (in operator norm) and L² norm equal the
  scalar ones, and Hilbert-space-valued CZ theory has constants depending only on these and d. Lerner's pointwise bound (NYJM 22
  (2016) Lemma 3.2 = P114 Lemma 3.5(2): M_T f ≤ C(‖ω‖_Dini + C(T))Mf + T^♯f) holds verbatim with Euclidean norms. Hytönen's Example
  5.10 is the Banach-valued CZO example (correctly cited). **F3:** "T^* is of weak type (1,1) by Cotlar's inequality" — the classical
  Cotlar inequality T^*f ≲ M(Tf) + Mf gives L^p bounds only; weak (1,1) needs the form T^*f ≲ M(|Tf|^ν)^{1/ν} + Mf, 0 < ν < 1 (or a
  direct CZ decomposition), which is equally dimension-free. Also M_{T,Q_0}(F1_{3Q_0}) ≤ M_T(F1_{3Q_0}) pointwise, so its weak type
  follows (no extra factor).
* **Lemma 3.1** — correct (E has measure ≤ 2^{−d−1}ε|Q_0| for C = 2^{d+1}3^d C_w; Q_0 itself is not selected; maximal cubes have
  |P_j∖E| ≥ |P_j|/2 > 0; |E∖∪P_j| = 0 by Lebesgue differentiation; on P_j the difference equals T(F1_{3Q_0∖3P_j}), bounded by
  M_{T,Q_0}(F1_{3Q_0})(ξ) ≤ α for ξ ∈ P_j∖E). **F2:** take the sup in M_{T,Q_0} over dyadic P ⊂ Q_0 (only dyadic P_j are used), so
  that E is a countable union of measurable sets.
* **Thm 3.2** — correct: ⟨|Af|⟩_{3Q} = c_n^{−1}∫h_{AK} ≤ c_n^{−1}√n ≤ √(π/2)n; A r_Q ∈ 2C_1√(π/2)nB ⊂ 2C_1√(π/2)nAK; degenerate
  case; partition of ℝ^d into cubes R with supp f ⊂ 3R (non-central subcubes of 3^kQ_0 are adjacent to 3^{k−1}Q_0); generation m
  has measure ≤ 2^{−m}|R| so a.e. x lies in finitely many generations; E_Q disjoint, |E_Q| ≥ |Q|/2; passage 1_Q → 1_{3Q} allowed
  since all bodies contain 0; {3Q} is 3^{−d}/2-sparse. Constant 4√(π/2)3^dC_1n.
* **Thm 3.3** — correct: L ⊂ tK° (t = K·L); A^{−T}L ⊂ t(AK)°; M*((AK)°) = M(AK); 2C_1c_n^{−2}tM(AK)M*(AK) ≤ πC_0C_1 n log(n+1) t;
  invariance r_Q·g = (Ar_Q)·(A^{−T}g); degenerate case (project g onto V, K·L unchanged); ⟨⟨g⟩⟩_Q ⊂ 3^d⟨⟨g⟩⟩_{3Q}; remainder at
  generation m ≤ ‖T‖‖f‖_∞‖g‖_∞3^{d/2}2^{−m}|Q_0|. The MM*-estimate is stated correctly (symmetric K, linear position, absolute C_0;
  for n = 1, MM* = 1). **F4 (cosmetic):** give a precise theorem reference (Figiel–Tomczak-Jaegermann ℓ-position + Pisier's
  K(X) ≲ log(1 + d(X, ℓ²_n)), e.g. as stated in Pisier's 1989 book or in Artstein-Avidan–Giannopoulos–Milman, Asymptotic Geometric
  Analysis I). Remark worth adding: the argument gives n·ℓ_n with ℓ_n := sup_K inf_T M(TK)M*(TK) ∈ [c√log n, C log n]; a recent
  preprint of P. Bizeul ("Optimal MM* bounds for convex bodies") conjectures ℓ_n ≍ √log n for symmetric bodies (cube/cross-polytope
  extremal), which would give n√log n here.
* **"Comparison" paragraph** — fair: LL themselves present their Auerbach lifting (Lemma 2.1) as sharper in n than Hytönen's
  Lemma 4.1.

## 4. Section 4: (H6) is false for the Hilbert transform (n = 1)

Let D be any dyadic lattice, Q ∈ D, c its midpoint; by translation and dilation take Q = [0,1), c = 1/2. For 0 < δ < 1/2 let
F = 1_{[1/2−δ,1/2)}, v = 1_{[1/2,1/2+δ)}. Then ∫|HF|v = (1/π)∫_0^δ log((u+δ)/u)du = (2 log 2/π)δ (checked by quadrature,
`code_audit/check_H6.out`). Every P ∈ D(Q) with ⟨|F|⟩_P⟨v⟩_P ≠ 0 meets both [1/2−δ,1/2) and [1/2,1/2+δ), so P = Q; hence the
right side of (H6) is ≤ C'|Q|⟨F⟩_Q⟨v⟩_Q = C'δ². As δ → 0 this contradicts (H6) for every C', η'. The same example works for any
CZO with a non-degenerate kernel near the diagonal. Consequences:
* Thm 4.1's proof is correct as a conditional statement (re-derived: stopping Σ_{F_Q}|R| ≤ |Q|/2 from two scalar conditions; LL
  randomization: E[m_ω n_ω] = 0 on each R and 1 elsewhere, and for each ω one of m_ω, n_ω vanishes on R, so terms with P ⊂ R drop;
  ⟨|m_ωF|⟩_P ≤ 8⟨|F|⟩_Q for the others; 64(π/2) = 32π; L^p-boundedness used for the remainder).
* But the "Status of (H6)" paragraph is wrong: for n = 1, (H6) is **not** a consequence of pointwise sparse domination for
  non-dyadic operators, and "every operator with a pointwise (or absolute (1,1)) scalar sparse bound has γ^{1,1}_n ≲ n log(n+1)" is
  unsupported. R6 can at most cover operators for which (H6) holds in the given lattice (dyadic operators); covering CZOs requires a
  different hypothesis (e.g. several lattices with dilated cubes, as in LL §3), and then the proof of Thm 4.1 must be redone with the
  asymmetric randomization (LL Lemma 3.3). **F5.**
* Citation: "Nieraeth's Theorem 1.1 (Math. Z. 2022)" is Lorist–Nieraeth, *Sparse domination implies vector-valued sparse
  domination*, Math. Z. 301 (2022), arXiv:2003.02233.

## 5. Section 5

* **Prop. 5.1** — correct (Thm 3.2's proof with generation measures (1−ε_0)^m, |E_Q| ≥ ε_0|Q|, {3Q} 3^{−d}ε_0-sparse).
  **F6:** the side remark "the scalar version of (ML) with a free parameter ε gives γ^pw_n ≲ n², by P114 Lemma 3.2, whose hypotheses
  are of this type" omits hypothesis (iii) of P114 Lemma 3.2 (the estimate must hold for every disjoint dyadic family covering G).
* "(ML) holds … for Haar shifts (the proof of P114 Theorem 3.7)": plausible, not written out; should be tagged [cited, not checked].
* The remark that c_n^{−1}M*(AK)/r(AK) ≍ n for the cube in every position is correct (M*(AK) ≥ vrad(AK) and r(AK) ≤ vrad of the John
  ellipsoid; vrad(cube)/vrad(B) ≈ √(2n/(πe))).
* The pointwise randomization identity E[n_ω T(m_ωF)] = T(F1_Q) − Σ_R T(F1_R)1_R holds (same expectation computation) and the
  stated reason why it does not give (ML) is correct.

## 6. Independent numerics (`code_audit/`, single core, total runtime < 15 min)

* `check_pairings.py` → `check_pairings.out`: (A) c_n^{−1} ≤ √(πn/2) for n ≤ 5000; (B) Hilbert pairing from exact antiderivatives:
  Σκ(j) = 4G/π² (8e-11), decay constant ratio ≤ 0.994, |⟨HW,V⟩ − Nc_H| ≤ 0.0694 (claimed ≤ 1.06), Λ_H ≥ 0.37n − 0.16 for
  (n,L) ∈ {(1,3),…,(20,20)}; (C) explicit Haar transform: Sf_k = g_k to 2e-16, Λ_S = n/2.
* `check_geometry.py` → `check_geometry.out`: (D) exact rational Gram matrices (any n, no grid) for 1500/600 adversarial random
  intervals per (example, n), n ∈ {2,3,4,6,8,10}, L = max(n,3): fine-block Gram norms ≤ 0.663 (< ρ_L), P_{2,2}(J) ≤ ρ_L + ½(1+|N(J)|)
  with margin ≥ 0.75 in all cases, and max (P_{2,2} − |N(J)|/2) ≈ 0.50–0.59, so the |N(J)| term is genuinely needed and the
  integrability of N* (Lemma 2.6) carries the proof. (E) exact P_{1,1}(J) (maximum over zonotope vertices) for n = 2 (all 131328
  intervals with endpoints on the half-cell grid) and n = 3 (40000 random intervals): max P_{1,1} = 0.5 (n = 2), 0.75 (n = 3), no
  violation of Cor. 2.4; P^pw(J) never exceeds 0.815√n + ¼(1+|N(J)|). (G) Lemma 2.6: no violation of |N(J)| ≤ N*(x) in 1500
  adversarial tests per n; Monte Carlo ∫N* = 1.47, 1.34, 1.16, 1.05 for n = 3, 4, 6, 8 (bound 3.44).
* `check_maxfun.py` → `check_maxfun_n2.out`, `check_maxfun_n3.out`: grid lower estimates of ∫_ℝ M_{1,1}: n = 2: 1.025 (S), 1.070 (H);
  n = 3: 1.107 (S), [H: pending]; proved bounds 4.06 (n = 2) and 4.26 (n = 3). Hence for n = 2 the certified constant is
  C/η ≥ Λ/∫M ≈ 0.97 (S), consistent with (and much better than) Thm 2.10's 2/8.54.
* `check_H6.py` → `check_H6.out`: the (H6) counterexample of §4.

Numerics are evidence only; they agree with every proved inequality and found no counterexample.

## 7. Literature check

Queries (web search, arXiv listings, OpenAlex API):
1. OpenAlex `filter=cites:W2577805260` (P114; 93 citing works 2017–2026, all titles screened) and `filter=cites:W4383558677`
   (Hytönen JMAA 2024; 9 citing works); OpenAlex `search=convex body domination`, from 2023 (top 50 screened).
2. "convex body domination" + {"linear in n", "order n", "dimension", "John ellipsoid", "Hilbert space valued", "ℓ²-valued",
   "independent of n", "sharp"}; "convex body domination" arXiv 2026; "matrix weighted Hilbert transform norm growth in the matrix
   dimension lower bound"; author-specific queries for Isralowitz–Pott–Rivera-Ríos, Bownik–Cruz-Uribe, Kakaroumpas–Treil,
   Lerner–Lorist–Ombrosi, Hytönen's lecture-notes version (HNotes Cor. 2.3.18, not located); "MM* estimate ℓ-position".

Opened and read (relevant parts): P114; Hytönen arXiv:2301.00617 (lifting n^{3/2}, Lemma 4.1; localization at ε_n = nε, Cor. 5.4;
Ex. 5.10); Laukkarinen–Lorist arXiv:2608.24802 (n^{1+1/r+1/s}; Auerbach lifting; no lower bounds or sharpness claims in n);
Laukkarinen arXiv:2311.10442 and arXiv:2411.02078 (constants n^{3/2+1/p_1+1/p_2}, "≲_{d,n}"); Cruz-Uribe–Isralowitz–Moen–Pott–
Rivera-Ríos arXiv:1905.06436 Thm 2.2 and Isralowitz–Pott–Rivera-Ríos arXiv:1905.13684 Thm 3 (c_{d,n} unspecified; hypotheses on the
scalar T and M_T); Muller–Rivera-Ríos arXiv:2103.13345 Thm 11 (coordinatewise stopping in the John basis, c_{n,d}); Cruz-Uribe–
Laukkarinen–Moen arXiv:2607.18175; Claro–Muller–Nowak–Perini–Rivera-Ríos (Rend. Circ. Mat. Palermo 2026); Benito-de la Cigoña–
Borges–D'Emilio–Pasquariello–Wagner (AIM 2026, arXiv:2506.15570; NPTV method); Kakaroumpas–Nguyen–Vardakis (Math. Ann. 2026,
arXiv:2404.02246); Isralowitz–Rivera-Ríos–Sáez-Rivas arXiv:2603.09628; Nieraeth, Math. Ann. 2025 (arXiv:2408.14666; constants
"depending only on n"); Lerner–Lorist–Ombrosi (Forum Math. Sigma; scalar/Banach-valued sparse principle, no convex bodies);
Lorist–Nieraeth Math. Z. 2022; surveys: Cruz-Uribe arXiv:2508.13352, Petermichl "The matrix A₂ conjecture" (9ECM proceedings
2026); matrix-weight lower bounds Domelevo–Petermichl–Treil–Volberg arXiv:2402.06961, arXiv:2605.19637, Bu–Yang–Yuan
arXiv:2609.33560, Nazarov–Petermichl–Škreb–Treil (AIM 2022) — all about the [W]-exponent or unboundedness, not the vector
dimension; arXiv:2610.29118 lists the sharp dimension dependence of matrix-weighted constants as open; an unrefereed 2026 preprint
(arXiv:2610.40820) proves "sharp" convex body sparse bounds where "sharp" refers to the (r,s)-range. MM*: Figiel–Tomczak-Jaegermann,
Lewis, Pisier (classical log n); Paouris–Pathak 2026 (mean width vs volume radius, √log n; does not bound the MM*-product);
Bizeul (MM* ≲ log n in isotropic position; √log n conjectured for symmetric bodies).

Findings: no work found that (a) proves any lower bound on the n-dependence of convex body domination constants (pointwise or
forms, for any operator), or (b) gives an explicit n-rate below n² for Dini CZOs (best explicit rates found: n² pointwise from the
P114 proof; n^{5/2} via Hytönen's Cor. 5.4 + Lerner; n³ via LL Thm A; n^{3/2+2} in Laukkarinen's rough-kernel paper), or (c) uses the
ℓ-position/MM*-estimate in convex body domination.

Conclusions per claim:
* R1 (Props 1.1, 1.2): Prop. 1.1 KNOWN in substance (support-function description of the convex-body inclusion, implicit in P114
  and Hytönen §2); Prop. 1.2 PARTLY KNOWN (routine John-ellipsoid passage; the explicit factor √(π/2)n not found).
* R2 (Thm 2.10, forms ≳ n for S and H, γ^{r,s}_n ≳_σ n): NEW AS FAR AS WE CAN TELL.
* R3 (Thm 2.11, pointwise ≳ √n): NEW AS FAR AS WE CAN TELL.
* R4 (Thm 3.2, pointwise ≲ n for Dini CZOs): NEW AS FAR AS WE CAN TELL as a stated result; it is a short combination of standard
  ingredients (dimension-free ℓ²-valued CZ theory, Lerner's localization, John), so experts may regard it as folklore, but no written
  record was found.
* R5 (Thm 3.3, forms ≲ n log(n+1)): NEW AS FAR AS WE CAN TELL.
* R6 (Thm 4.1): conditional on (H6), which is false for non-dyadic operators; no literature counterpart; Prop. 5.1 elementary, not
  found in the literature.

## 8. Consolidated list of required fixes (all minor)

* F1 (§1): delete or tag [open] "The factor n is sharp up to constants in general"; the example shows only a √n loss.
* F2 (Lemma 3.1): take the sup in M_{T,Q_0} over dyadic P ⊂ Q_0 (measurability of E).
* F3 ((CZ1)): justify weak (1,1) of the ℓ²_n-valued maximal truncation by the M(|Tf|^ν)^{1/ν}-form of Cotlar's inequality (or a CZ
  decomposition), not by the classical Cotlar inequality.
* F4 (Thm 3.3): precise theorem reference for the MM*-estimate (optional remark: n·ℓ_n, conjecturally n√log n).
* F5 (§4, summary R6): state that (H6) fails for the Hilbert transform (example of §4 above); restrict R6 to operators satisfying
  (H6) (dyadic ones), remove "for n = 1 it follows from pointwise sparse domination" and the sentence "every operator with a
  pointwise (or absolute (1,1)) scalar sparse bound has γ^{1,1}_n ≲ n log(n+1)"; correct the attribution to Lorist–Nieraeth.
* F6 (Prop. 5.1 remark): add hypothesis (iii) of P114 Lemma 3.2.
* Optional: tag "(ML) holds for Haar shifts" as [cited, not checked]; harmonize the constants of the summary bullet R2 with Thm 2.10.
