**STATUS (2026-12-07 15:58 UTC): COMPLETE.** No fatal error. All proofs of §§1–3 re-derived; one side claim of §4 (that hypothesis (H6) follows from pointwise sparse domination) is refuted by an explicit counterexample; three minor fixes required (§8).

# Hostile audit (with literature check) — target convex-body-domination (N032 = P114-Q3)

Audited version: `constructor_A.md` as of 2026-12-07 15:12 UTC (33552 bytes).
Sources checked against: P114 TeX (`data/src/P114/main.tex`: Lemma 3.2 = `lemma_scalar_to_vector`, Thm 3.4, Lemma 3.5 = Lerner,
NYJM 22 (2016) Lemma 3.2, §3.3 big Haar shifts, Thm 3.7); Hytönen arXiv:2301.00617 (TeX) and Laukkarinen–Lorist arXiv:2608.24802
(TeX), both downloaded to `/tmp/cbd_host/` (outside the repository). All cross-references used by Constructor A were checked
against the TeX numbering: Hytönen Lemma 4.1, Prop. 4.6, Cor. 5.4, Ex. 5.7 (Dini CZOs), Ex. 5.10 (Banach-valued CZOs); LL Lemma 2.1
(Auerbach), Lemma 2.4 (randomization), Thm 2.6, Prop. 2.7, §3; P114 Lemmas 3.2, 3.5, Thms 3.4, 3.7 — all correct.
Own code: `code_audit/` (single-threaded, total 52 KB, outputs `*.out`).

## 0. Verdicts

| item | verdict |
|---|---|
| Prop. 1.1 | VALID |
| Prop. 1.2 | VALID WITH FIXES (F1: delete an unproved side remark) |
| Lemmas 2.1–2.9 + Prop. 2.7 (block) | VALID |
| Thm 2.10 (R2) | VALID |
| Thm 2.11 (R3) | VALID |
| Lemma 3.1 (with cited input (CZ1)) | VALID (optional precision O1) |
| Thm 3.2 (R4) | VALID |
| Thm 3.3 (R5) | VALID (optional O3) |
| Thm 4.1 (R6), as a conditional statement | VALID |
| "Status of (H6)" paragraph and the "general T" wording of R6/C6 | INVALID: (H6) fails for the Hilbert transform already for n = 1 (§4); F2 |
| Prop. 5.1 | VALID WITH FIXES (F3: its side remark omits hypothesis (iii) of P114 Lemma 3.2) |

**Fatal errors: none.** The (H6) failure does not affect any proved theorem: Thm 4.1 is stated conditionally, and no other
result uses (H6). It does remove the suggested route to R6 for non-dyadic operators (H, Riesz transforms, CZOs).

## 1. Section 1

* **Prop. 1.1** — correct: a.e. absolute convergence of the Minkowski series (sparse operator bounded on L²), K_x compact convex
  symmetric with h_{K_x}(θ) = CΣ_{Q∋x}⟨|θ·f|⟩_Q, θ·Tf = T(θ·f), separation theorem; θ-independent null set via a countable dense
  set of θ and continuity of both sides in θ (finite sublinear functions).
* **Prop. 1.2** — correct, constant √(π/2)n: (b) applied with θ = g(x) (legitimate because of the θ-independent null set);
  h_K(b) = h_{AK}(A^{−T}b) ≤ √n|A^{−T}b| in John position; ⟨|A^{−T}g|⟩_Q = c_n^{−1}∫h_{A^{−T}L}dσ ≤ c_n^{−1} sup_{θ∈AK}h_{A^{−T}L}(θ)
  = c_n^{−1}K·L (because S^{n−1} ⊂ AK); degenerate K ⊂ V handled by projecting g (both sides unchanged; dimension m ≤ n);
  c_n^{−1} = √πΓ((n+1)/2)/Γ(n/2) ≤ √(πn/2) by Gautschi (numerically max ratio 0.99995 for n ≤ 5000).
  **F1:** the sentence after the proof, "The factor n is sharp up to constants in general", is unproved. The quoted example
  (fine coordinates) only shows that pointwise → form loses at least c√n. (Note P^pw(Q) := ⟨h_K(g)⟩_Q ≥ K·L always, by Jensen,
  and ≤ √(π/2)n·K·L; whether n is attained for pairs of L¹-bodies (zonoids) is open as far as this audit can tell.) Delete or
  tag [open]; it is "not used below", so nothing else changes.

## 2. Section 2 (lower bounds)

All items re-derived by hand; the following points were checked specifically.
* (S1)–(S4) for both quarter patterns; supports s_k-periodic of density 1/2.
* **Lemma 2.1** (splitting: products of bodies living in complementary coordinate blocks add) — correct.
* **Lemma 2.2** — correct (scalar bodies, Hölder duality; α^{1/r}(1−α)^{1/s} ≤ (α(1−α))^{1/2} ≤ 1/2 for r, s ≤ 2; non-straddled
  coarse k: J lies in one closed quarter cell, α ∈ {0,1}, and one of f_k, g_k vanishes there).
* **Lemma 2.3** — correct: L^r-body ⊂ L²-body (r ≤ 2); L²-bodies are ellipsoids G^{1/2}B, product ‖G^{1/2}H^{1/2}‖; diagonal
  ⟨f_k²⟩_J ≤ 1/2 + s_k/(4t); off-diagonal |∫_J f_jf_k| ≤ |F_k(a)| + |F_k(b)| ≤ s_k/2 because every interior cell endpoint of the
  coarser coordinate j is a multiple of s_j/4, hence of s_k (needs 2^{L(k−j)−2} ∈ ℕ: L ≥ 3); Schur's test, row k: diagonal
  ≤ 3/4, coarser fine coordinates ≤ m2^{−Lm}/2 ≤ 2^{−L−1}, finer ones ≤ Σ_{i≥1}2^{−Li}/2 = 1/(2(2^L−1)); ρ_3 = 0.88393.
* **Cor. 2.4** (fine block ρ_L; at most one transition coordinate since 2^L > 4; β per straddled coordinate; 0 and 1 lie on every
  grid, so N(J) = ∅ for J touching ∂[0,1)) and
  **Lemma 2.5** (P(I) = (|J|/|I|)^σP(J): optimal φ vanishes off J) — correct.
* **Lemma 2.6** — correct: (i) the minimal j ∈ N(J) has δ_j(x) < t < s_k/4 for all k ∈ N(J); (ii) #{m ≥ 0 : 2^{−Lm}s_j > 4δ_j}
  ≤ 1 + log₂(s_j/(4δ_j))/L, and the maximum over j is ≤ the sum because every summand is ≥ 1 (δ_j ≤ s_j/8); (iii) δ_j/h is
  uniform on [0,1/2] cellwise, E log₂(2/V) = 1 + 1/ln 2.
* **Prop. 2.7** — correct: (1,1), L = max(n,3): 0.8839 + ¼(2 + 2.4427) + 2(0.8839 + ¼)/1 = 4.2625 ≤ 4.27; general r, s ∈ [1,2]:
  3.1055 + 2.768/(σ−1). Measurability of M_{r,s} is harmless (P(I) depends only on the closure of I, so M is lower
  semicontinuous; the proof in any case only integrates the measurable majorant ρ_L + β(1 + N*)).
* **Lemma 2.8** — correct. J ↦ J^s is an involution on dyadic intervals, so S permutes the Haar basis. S = 2S', S' has kernels
  K_K = ½[h_{K+}⊗h_{K−} + h_{K−}⊗h_{K+}], |K_K| ≤ 1/|K|, constant on R×S for R, S ∈ ch²(K), T_K1_K = T_K^*1_K = 0: a big Haar shift
  of complexity 1 (P114 §3.3); P114 Thm 3.7 applies to each of its two 1-separated pieces (vector dimension 1), giving scalar
  pointwise sparse bounds with absolute constants. |P_−|^{1/2}h_{P_−} has quarter pattern (1,−1,0,0), so Sf_k = g_k.
* **Lemma 2.9** — correct: Fourier/χ(m) computation of c_H = 4G/π² = 0.3712268727; decay |κ(j)| ≤ 1/(32π(|j|−1)³) (sharp
  asymptotically: κ(j) ~ −1/(32πj³)); boundary error ≤ 1 + (ζ(2)+ζ(3))/(16π) = 1.0566 < 1.06; Σ_k s_k ≤ 1/(2^L−1) ≤ 1/7;
  Λ_H ≥ 0.3712n − 0.152 ≥ 0.37n − 0.16.
* **Thm 2.10** — correct: |Λ| ≤ CΣ_{I∈S}|I|P(I) ≤ Cη^{−1}Σ_I∫_{E_I}M ≤ Cη^{−1}∫_ℝ M (arbitrary, non-dyadic sparse families allowed);
  Λ_S = Σ‖g_k‖² = n/2; n/(2·4.27) = n/8.54; 0.21/4.27 = 0.0492; 0.37/4.27 = 0.0867; general (r,s): κn/(3.11 + 2.77/(σ−1)).
  The summary bullets (n/8.6, n/20.5, (1−o(1))n/11.5) are weaker and consistent. Sign flips g_k → −g_k preserve (S1)–(S4) and P.
* **Thm 2.11** — correct: from (PW_n), |Λ| ≤ CΣ_Q|Q|P^pw(Q) with P^pw(Q) = |Q|^{−2}∫∫|g(x)·f(y)|; fine block by Cauchy–Schwarz,
  tr(HG) ≤ ‖G‖ tr H ≤ 0.884·(3/4)n, √0.663 = 0.8142; non-straddled coarse coordinates contribute 0; straddled ones ≤ ¼ each;
  P^pw(I) = (|J|/|I|)²P^pw(J) off [0,1); ∫ sup ≤ 3(0.815√n + ¼) + ¼(1 + 2.443n/L) ≤ 2.45√n + 1.62 ≤ 4.07√n;
  (½)/4.07 = 1/8.14 ≥ 1/8.2, 0.21/4.07 = 0.0516 ≥ 0.051.

## 3. Section 3 (upper bounds for Dini CZOs)

* **(CZ1)** — the n-independence is correct: T⊗I_n is an ℓ²_n-valued CZO whose kernel constants (operator norm) and L²(ℓ²_n)
  norm equal the scalar ones, and Hilbert-space-valued CZ theory (weak (1,1) of T⊗I_n, Cotlar, maximal truncations) has
  constants depending only on these and d. Lerner's pointwise bound M_TF ≤ C(‖ω‖_Dini + C(T))MF + T^♯F (P114 Lemma 3.5(2)) holds
  verbatim with Euclidean norms; M_{T,Q_0}(F1_{3Q_0}) ≤ M_T(F1_{3Q_0}) pointwise. **O1 (optional precision):** the weak (1,1)
  bound for T^♯ follows from Cotlar's inequality in the form T^♯F ≲ M(|TF|^ν)^{1/ν} + MF (0 < ν < 1), not from the
  L^p-form T^♯F ≲ M(TF) + MF; cite the ν-form. (Measurability of E is not an issue: unions of cubes are Lebesgue measurable, and
  E may anyway be replaced by the measurable superset given by Lerner's bound.)
* **Lemma 3.1** — correct: |E| ≤ 2C_wα^{−1}3^d|Q_0|⟨|F|⟩_{3Q_0} ≤ 2^{−d−1}ε|Q_0| for C ≥ 2^{d+2}3^dC_w; Q_0 is not selected;
  |P_j∩E| ≤ 2^d·2^{−d−1}|P_j| = ½|P_j| (parent not selected); Σ|P_j| ≤ 2^{d+1}|E| ≤ ε|Q_0|; |E∖∪P_j| = 0 (dyadic Lebesgue
  differentiation); on P_j the difference is T(F1_{3Q_0∖3P_j}) ≤ M_{T,Q_0}(F1_{3Q_0})(ξ) ≤ α for ξ ∈ P_j∖E (positive measure).
* **Thm 3.2** — correct: ⟨|Af|⟩_{3Q} = c_n^{−1}M*(AK) ≤ c_n^{−1}√n ≤ √(π/2)n; A r_Q ∈ 2C_1√(π/2)nB ⊂ 2C_1√(π/2)nAK; degenerate case
  (f ∈ V a.e. on 3Q, T commutes with P_V); partition of ℝ^d into cubes R with supp f ⊂ 3R (each non-central subcube of
  3^kQ_0 is adjacent to 3^{k−1}Q_0 ⊃ supp f); generation m has measure ≤ 2^{−m}|R| (Borel–Cantelli: a.e. x in finitely many
  generations, telescoping); E_Q = Q∖∪P_j(Q) disjoint, |E_Q| ≥ ½|Q|; 1_Q ≤ 1_{3Q} and 0 ∈ every body; {3Q} is 3^{−d}/2-sparse
  (3Q determines Q). γ^pw_n ≤ 4√(π/2)3^dC_1n.
* **Thm 3.3** — correct: L ⊂ tK° (t = K·L); A^{−T}L ⊂ t(AK)°; M*((AK)°) = M(AK); 2C_1c_n^{−2}tM(AK)M*(AK) ≤ πC_0C_1 n log(n+1)t;
  r_Q·g = (Ar_Q)·(A^{−T}g); degenerate case (project g onto V; K·L unchanged); |Q|⟨⟨g⟩⟩_Q ⊂ |3Q|⟨⟨g⟩⟩_{3Q}; remainder of
  generation m ≤ ‖T‖‖f‖_∞‖g‖_∞3^{d/2}2^{−m}|Q_0|; γ^{1,1}_n ≤ 2π3^dC_0C_1 n log(n+1). The MM*-estimate is stated correctly
  (symmetric bodies — convex-body averages are symmetric — linear position, absolute C_0, log(n+1) also covers n = 1).
  **O3 (optional):** give a theorem-level reference for the MM*-estimate. Remark: the route gives n·ℓ_n with
  ℓ_n := sup_K inf_T M(TK)M*(TK) over symmetric K; ℓ_n ≳ √log n (cube), ℓ_n ≲ log n (Pisier); P. Bizeul, "Optimal MM* bounds for
  convex bodies" (2026 preprint), Conjecture 1.8, conjectures ℓ_n ≲ √log n, which would give n√log n; this route cannot do
  better than n√log n.
* **"Comparison" paragraph** — fair (LL present their Auerbach lemma as sharper than Hytönen's Lemma 4.1). Side check: with the
  n-free Euclidean localization, the John position costs c_n^{−2}√n ≈ n^{3/2} and the Auerbach position (B_1^n ⊂ AK, (AK)° ⊂ B_∞^n,
  M*(B_∞^n) ≈ √(2n/π)) costs ≈ n², so the ℓ-position is the best of the three.

## 4. Section 4: (H6) is false for the Hilbert transform (n = 1)

Let D be any dyadic lattice and Q ∈ D; after an affine change, Q = [0,1) with children [0,1/2), [1/2,1). For 0 < δ < 1/2 let
F = 1_{[1/2−δ,1/2)}, v = 1_{[1/2,1/2+δ)}. Then
  ∫|HF|v = (1/π)∫_0^δ log((u+δ)/u) du = (2 log 2/π)·δ
(by hand, and by quadrature in `code_audit/check_H6.out` for δ = 10^{−1},…,10^{−8}). Every P ∈ D(Q) with P ≠ Q lies in one
child, so ⟨|F|⟩_P⟨v⟩_P = 0; hence for every sparse S ⊂ D(Q) the right side of (H6) is ≤ C'|Q|⟨F⟩_Q⟨v⟩_Q = C'δ². Letting δ → 0
contradicts (H6) for every C', η'. The same two-box construction across a face of a dyadic child refutes (H6) for the Riesz
transforms in every dimension (kernel of constant sign on the two boxes; left side ≍ δ^d, right side ≲ δ^{2d}).
* **Thm 4.1** (conditional) — proof re-derived and correct: A from the ℓ-position of A⟨⟨f⟩⟩_Q; two scalar stopping conditions,
  Σ_{F_Q}|R| ≤ |Q|/4 + |Q|/4; LL Lemma 2.4 randomization (E[m_ω⊗n_ω] = 1 off ∪R×R, and for each ω one of m_ω, n_ω vanishes on
  each R, so terms P ⊂ R drop); P not inside any R is not a stopping cube, so ⟨|m_ωF|⟩_P ≤ 8⟨|F|⟩_Q, ⟨|n_ωG|⟩_P ≤ 8⟨|G|⟩_Q;
  64·(π/2) = 32π; L^p-boundedness for the remainder.
* **Error:** "For n = 1 it [(H6)] is the uniform local dyadic form of the absolute sparse bound …, which follows from pointwise
  sparse domination" is false for non-dyadic T (pointwise sparse bounds for H need several lattices or arbitrary intervals; the
  restriction S ⊂ D(Q) is what fails). Consequently the conditional conclusion "every operator with a pointwise (or absolute
  (1,1)) scalar sparse bound has γ^{1,1}_n ≲ n log(n+1)" and the "general T" wording of R6/C6 are unsupported. (H6) is plausible
  for operators localized to the lattice D (e.g. Haar shifts in their own lattice), not checked. **F2.**
* Citation: "Nieraeth's Theorem 1.1 (Math. Z. 2022)" is Lorist–Nieraeth, *Sparse domination implies vector-valued sparse
  domination*, Math. Z. 301 (2022), arXiv:2003.02233.

## 5. Section 5

* **Prop. 5.1** — correct (Thm 3.2's proof with Σ|P_j| ≤ (1−ε_0)|Q_0|: generation measures ≤ (1−ε_0)^m|R|, |E_Q| ≥ ε_0|Q|,
  {3Q} 3^{−d}ε_0-sparse, γ ≤ √(π/2)3^dC'ε_0^{−1}n). **F3:** the side remark "the scalar version of (ML) with a free parameter ε
  gives γ^pw_n ≲ n², by P114 Lemma 3.2, whose hypotheses are of this type" omits hypothesis (iii) of P114 Lemma 3.2 (the
  localization estimate must hold for every disjoint dyadic family Ḡ covering G). Add it.
* "(ML) holds … for Haar shifts (the proof of P114 Theorem 3.7)": plausible, not written out; tag [cited, not checked] (O4).
* c_n^{−1}M*(AK)/r(AK) ≳ n for every linear image of the cube: correct (Urysohn M* ≥ vrad, r(AK) ≤ vrad of the John ellipsoid,
  (|cube|/|B|)^{1/n} ≈ √(2n/(πe)), c_n^{−1} ≈ √(πn/2)); ≍ n in John position.
* Pointwise randomization identity E[n_ω(x)T(m_ωF)(x)] = T(F1_Q)(x) − Σ_R T(F1_R)(x)1_R(x): correct; the reason it does not give
  (ML) (unbounded multiplicity of non-stopped cubes) is correct.

## 6. Independent numerics (`code_audit/`, single core)

* `check_pairings.py` → `.out`: c_n^{−1} ≤ √(πn/2) (n ≤ 5000); exact Hilbert pairings from Ψ(u) = u log|u| − u: Σ_{|j|≤400}κ(j) =
  4G/π² to 8·10^{−11}; max |κ(j)|·32π(|j|−1)³ = 0.994; |⟨HW,V⟩ − Nc_H| ≤ 0.0694 for all N (proved bound 1.06);
  Λ_H ≥ 0.37n − 0.16 for (n,L) up to (20,20); explicit Haar transform: Sf_k = g_k to 2·10^{−16}, Λ_S = n/2.
* `check_geometry.py` → `.out`: (D) exact rational Gram matrices for 1500 (n ≤ 6) / 600 (n = 8, 10) adversarial intervals per
  example, n ∈ {2,3,4,6,8,10}, L = max(n,3): fine-block Gram norms ≤ 0.663 < ρ_L; P_{2,2}(J) ≤ ρ_L + ½(1+|N(J)|) with margin
  ≥ 0.75; max(P_{2,2} − |N(J)|/2) = 0.50–0.59, so the |N(J)| term and Lemma 2.6 are genuinely needed. (E) exact P_{1,1}
  (maximum over zonotope vertices) and P^pw for n = 2 (all 131328 half-cell-grid intervals) and n = 3 (40000 random):
  max P_{1,1} = 0.5 / 0.75; no violation of Cor. 2.4 or of P^pw ≤ 0.815√n + ¼(1+|N|) (margins ≥ 0.72, ≥ 0.93). (G) Lemma 2.6: no
  violation of |N(J)| ≤ N*(x) in 1500 tests per n; Monte Carlo ∫N* = 1.47, 1.34, 1.16, 1.05 (n = 3, 4, 6, 8; bound 3.44).
* `check_maxfun.py` → `check_maxfun_n2.out`, `check_maxfun_n3.out`: grid lower estimates of ∫_ℝ M_{1,1}: 1.025 (S, n = 2),
  1.070 (H, n = 2), 1.107 (S, n = 3), 1.163 (H, n = 3), against the proved upper bounds 4.06 (n = 2) and 4.26 (n = 3) —
  consistent; Prop. 2.7 appears to lose a factor ≲ 4.
* `check_H6.py` → `.out`: the counterexample of §4.

Numerics are consistency checks only; all agree with the proved inequalities.

## 7. Literature check

**Queries.** OpenAlex: `filter=cites:W2577805260` (P114; 93 citing works, all titles screened), `filter=cites:W4383558677`
(Hytönen's JMAA paper; 9 citing works), `search=convex body domination` from 2023 (1703 hits, top 50 screened). Web/arXiv:
"convex body domination" with each of "linear in n", "order n", "dimension", "John ellipsoid", "Hilbert space valued", "ℓ²-valued",
"independent of n", "sharp"; "convex body domination" arXiv 2026; "matrix weighted Hilbert transform norm growth in the matrix
dimension lower bound"; author-targeted queries (Isralowitz–Pott–Rivera-Ríos, Bownik–Cruz-Uribe, Kakaroumpas–Treil,
Lerner–Lorist–Ombrosi, Hytönen lecture notes); "MM* estimate ℓ-position log n"; "Gillespie Pott Treil Volberg logarithmic growth";
"Nazarov Treil Volberg counterexample infinite dimensional Carleson embedding".

**Read (relevant parts).** P114; Hytönen arXiv:2301.00617 (n^{3/2} lifting, Lemma 4.1; Cor. 5.4 gives sparseness 1 − nε and
constant cn^{3/2}, so the scalar single-scale estimate is needed at ε < 1/n);
Laukkarinen–Lorist arXiv:2608.24802 (n^{1+1/r+1/s}, Thm A; no lower bounds, no sharpness claim in n); Laukkarinen
arXiv:2311.10442 (multi-scale operators, n^{3/2+1/p+1/q'}) and arXiv:2411.02078 (rough singular integrals, n^{3/2+1/p_1+1/p_2},
final bounds "≲_{d,n}"); Cruz-Uribe–Isralowitz–Moen–Pott–Rivera-Ríos arXiv:1905.06436 (Thm 2.2) and Isralowitz–Pott–Rivera-Ríos
arXiv:1905.13684 (Thm 3): constants c_{d,n} unspecified; Muller–Rivera-Ríos arXiv:2103.13345 (John-basis coordinatewise
argument; no explicit rate below n²); Cruz-Uribe–Laukkarinen–Moen arXiv:2607.18175; Claro–Muller–Nowak–Perini–Rivera-Ríos
(Rend. Circ. Mat. Palermo 2026); Benito-de la Cigoña–Borges–D'Emilio–Pasquariello–Wagner arXiv:2506.15570 (nonhomogeneous Haar
shifts); Kakaroumpas–Nguyen–Vardakis arXiv:2404.02246; Isralowitz–Rivera-Ríos–Sáez-Rivas arXiv:2603.09628; Nieraeth
arXiv:2408.14666; Lorist–Nieraeth arXiv:2003.02233; Lerner–Lorist–Ombrosi (operator-free sparse domination; scalar/Banach, no
convex bodies); surveys by Cruz-Uribe (arXiv:2508.13352) and Petermichl ("The matrix A₂ conjecture", 9ECM proceedings);
an unrefereed 2026 preprint (arXiv:2610.40820), whose "sharp" convex-body sparse bounds concern the (r,s)-range;
Hong–Yin arXiv:2610.29118 (a new noncommutative matrix-weight theory; the sharp dependence of their constants on the matrix
dimension is posed as open). Matrix-weight lower bounds: Domelevo–Petermichl–Treil–Volberg arXiv:2402.06961, arXiv:2605.19637,
Bu–Yang–Yuan arXiv:2609.33560, Nazarov–Petermichl–Škreb–Treil (AIM 2022) — all about the [W]-exponent or unboundedness at fixed
matrix dimension. Dimension growth of weighted norms: Nazarov–Treil–Volberg, C. R. Acad. Sci. Paris 325 (1997) (matrix Carleson
embedding constant between c√log n and C log n); Gillespie–Pott–Treil–Volberg, J. London Math. Soc. 64 (2001) and J. Operator
Theory 52 (2004) (martingale transforms / Hilbert transform on L²(W) with [W]_{A_2} ≤ A: norms ≥ a√log n). These concern
weighted norms at fixed [W], not domination constants; since the matrix-weighted bound of the convex-body sparse operator itself
depends on n, they neither imply nor contradict R2/R3. MM*: Figiel–Tomczak-Jaegermann, Lewis, Pisier (log n); Paouris–Pathak
2026 (mean width vs volume radius; does not improve the MM*-product); Bizeul (above).

**Findings.** No work found that (a) proves a lower bound on the n-dependence of convex body domination constants (pointwise
or forms, any operator); (b) states an n-rate below n² for Dini CZOs (explicit or derivable rates found: n² pointwise from P114's
proof; n^{5/2} forms via Hytönen Cor. 5.4 + Lerner; n³ via LL Thm A; other papers leave c_{d,n} unspecified); (c) uses the
ℓ-position/MM*-estimate in convex body domination.

**Conclusions per claim.**
* R1: Prop. 1.1 KNOWN in substance (support-function description of convex-body inclusion, implicit in P114 and Hytönen §2);
  Prop. 1.2 PARTLY KNOWN (routine John-ellipsoid passage; explicit factor √(π/2)n not found).
* R2 (forms ≳ n for S and H; γ^{r,s}_n ≳_σ n): NEW AS FAR AS WE CAN TELL.
* R3 (pointwise ≳ √n): NEW AS FAR AS WE CAN TELL.
* R4 (pointwise ≲ n for Dini CZOs): NEW AS FAR AS WE CAN TELL as a stated result; short combination of standard ingredients
  (dimension-free ℓ²-valued CZ theory, Lerner's localization, John), so possibly folklore, but no written record found.
* R5 (forms ≲ n log(n+1)): NEW AS FAR AS WE CAN TELL.
* R6: conditional; no literature counterpart; its hypothesis fails for non-dyadic operators (§4). Prop. 5.1: elementary, not
  found in the literature.

## 8. Fixes

Required (minor, fully specified):
* **F1** (§1, after Prop. 1.2): delete "The factor n is sharp up to constants in general …" or tag it [open]; the example shows
  only a √n loss.
* **F2** (§4 "Status of (H6)", summary R6, ledger C6): insert the counterexample of §4; delete "For n = 1 it is … which follows
  from pointwise sparse domination" and "If (a)–(b) hold, every operator with a pointwise (or absolute (1,1)) scalar sparse bound
  has γ^{1,1}_n ≲ n log(n+1)"; replace "general T" by "operators satisfying (H6) in a fixed lattice (e.g. lattice-adapted dyadic
  operators)"; a version for CZOs would need a multi-lattice/asymmetric hypothesis as in LL §3 and a redone proof (LL Lemma 3.3).
  Correct the attribution to Lorist–Nieraeth, Math. Z. 301 (2022).
* **F3** (§5, side remark to Prop. 5.1): add hypothesis (iii) of P114 Lemma 3.2.

Optional: O1 (cite the ν-form of Cotlar's inequality in (CZ1)); O2 (Lemma 2.8: say that P114 Thm 3.7 is applied to the two
1-separated pieces of S'); O3 (theorem-level MM* reference; n√log n remark); O4 (tag "(ML) holds for Haar shifts" as
[cited, not checked]); O5 (harmonize the R2 bullet constants with Thm 2.10).
