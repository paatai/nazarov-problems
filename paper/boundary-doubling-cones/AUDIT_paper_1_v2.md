# Paper audit 1 (version 2) — boundary-doubling-cones (N099)

- Paper: `paper/boundary-doubling-cones/main.tex` / `main.pdf`, version 2 (22 pp.), commit b7df0563.
- md5 checked at start: `main.tex` 44561ad7b87ee5e028187219172e07c3 (matches), `main.pdf` 566d5337b04a5246301d9a16e2586f61 (matches).
- Independent of paper audit 2 v2 (not read; `AUDIT_paper_2_v2.md` and `code_audit2_v2/` not opened; no coordination).
- Sources: `STATUS.md` (Version 2 sections); in `targets/boundary-doubling-lipschitz/`: `AUDIT.md` ("Coordinator's verdict, second pass"),
  `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`; version 1 = `main.tex` at commit 0982f6da (md5
  9800061bec7e0d5c7fbe40650ff6d6fa); the arXiv TeX sources of [ZZ] and [FF]; a scan of [Ho].
- Scratch files: `code_audit1_v2/` (`constants_recheck.py` with `constants_recheck_output.txt`, `build_check.txt`, `code_rerun.txt`,
  `doi_check.txt`). All builds were done in `/tmp`.
- Status: COMPLETE

## Verdict: PASS WITH FIXES

The new mathematics is correct.
- I checked line by line:
  - Theorems E, F and G, Corollary F.1, and Lemmas 9.1–9.12, including the writer's proof of Lemma 9.9;
  - the localizations in Remark G.1 and Corollaries G.2–G.4, including the fan lemma via Hoffman's bound and the constants of
    Corollary G.4, where c₂ is now fully specified;
  - Remark 9.13 and Remark 10.1.
- Every numerical constant re-derives: c_F = 33.456 < 33.46 ≤ 34, and also 2.1, 68, 49 and 5.76.
- The seven fixes of the hostile audit are applied, or not applicable because the claims are omitted.
- Citations, theorem and equation numbers, and all 14 DOIs are correct.
- §§2–8 are byte-identical to version 1, and the version-1 numbering is unchanged.
- A fresh four-pass build has a clean log and is identical to the committed PDF up to dates and /ID: 22 pp., correct metadata.
- The scripts in `code/` reproduce their outputs byte for byte.

There is one required fix. The sentence after Corollary F.1 says that Ω "need not have a tangent cone at p". Under the hypothesis
of the corollary this is false (R1). No theorem depends on that sentence.

## Required fixes

**R1.** §1.3, `main.tex` l. 197 (PDF p. 4): the first sentence of the paragraph after Corollary F.1.
- Old: `The cones $T_j$ may vary with $j$, and the maps $\Theta_j$ need not converge to a linear map, so $\Omega$ need not have a tangent cone at $p$.`
- New: `The cones $T_j$ and the maps $\Theta_j$ may vary with $j$.`
- Reason. Put p = 0 and β_j = Lip(Θ_j − id). Each representation holds on the whole ball B(0,17·2^{−j}), down to the vertex.
  - Since T_j is a cone, for every k ≥ j we have 2^kΩ ∩ B(0,17) = Φ_{j,k}(T_j) ∩ B(0,17), where Φ_{j,k}(y) = 2^kΘ_j(2^{−k}y).
    Here Φ_{j,k}(0) = 0 and |Φ_{j,k}(y) − y| ≤ β_j|y|.
  - So every blow-up of Ω at p at a scale ≤ 2^{−j} lies within Hausdorff distance of order β_j of the single cone T_j on B(0,16).
    This includes the boundaries, since Φ_{j,k} is a homeomorphism.
  - As β_j → 0, the T_j form a Cauchy sequence there, and the blow-ups converge to their limit. That limit is a cone, and by
    compactness of frames and profiles it is an L-Lipschitz graph cone. So Ω has a unique tangent cone at p as soon as β_j → 0,
    in particular when Σ_j β_j < ∞.
  - Moreover Θ_j → id locally uniformly, since |Θ_j(y) − y| ≤ β_j|y|. So the clause about linear maps is false as well.
  - The paper's own proof of Corollary F.1 (l. 713) uses the same restriction of a representation to smaller balls.
  - The claim does not come from the upstream files. `constructor_B.md` says only that the cones may vary with j, and
    Example F.3 of the hostile audit has a tangent cone (approached at a non-Dini rate).
  - A copy with this change compiles cleanly at 22 pp.

## Optional suggestions

**O1.** §1.4, l. 217 (credit to [ZZ]): make the wording more precise.
- Old: `their proofs use the quasiconvexity of the domain at the base point only through the inequality \cite[(3.16)]{ZZ}`
- New: `their proofs use the quasiconvexity of the domain, centred at the boundary points near the base point, only through the inequality \cite[(3.16)]{ZZ}`
- Reason. In [ZZ, proof of Lemma 3.3], (3.16) is obtained "by the definition of quasiconvexity centered at x₀", for
  x₀ ∈ ∂Ω ∩ B_{2r}(0), and is then applied to the base point 0. The hostile audit (§8) also reads it this way. The current wording
  can be read as quasiconvexity centred at the base point. The substance of the credit is right.

**O2.** Proof of Theorem E, smoothing step, l. 636: replace `$|F_n(w')-z_d|<\Lambda\delta$` by `$|F_n(w')-z_d|\le\Lambda\delta$`.
The strict inequality fails when Λ = Lip F = 0, and the argument only needs a bound below 2(Λ+1)δ.

**O3.** Abstract, l. 52: it has about 390 words, against about 263 in version 1. It does not hide the main results, but it is long.
A trimming that keeps all results:
- delete `The proof combines the monotonicity of the doubling index at the vertex of an exact cone, the almost monotonicity lemma of Logunov, Malinnikova, Nadirashvili and Nazarov at a single scale with an explicit constant, and a compactness argument at the intermediate scales.`
- delete `The key estimate is a bound, uniform up to the vertex, for the one-sided Euler defect $F-y'\cdot\nabla F$ of the perturbed cone.`
- replace `As a consequence, the doubling index is bounded for stratified domains that are Dini-close in this sense, at every point of every stratum, to domains that are star-shaped with respect to nearby interior points;`
  by `We also prove that the doubling index is bounded for stratified domains whose one-sided Euler defect $F-y'\cdot\nabla F$ is Dini small at every point of every stratum;`

This gives about 320 words. It also removes "As a consequence": Theorem G and its examples rest on Theorem E, Corollary 9.5 and
Lemma 9.9, not on the conical inequality of Theorem F.

**O4.** Remark 9.13, l. 818: the second claim about Corollary G.3 holds under the weaker hypothesis "φ not linear".
- Suppose ∂Ω ∩ B lies in finitely many hyperplanes. Then f = g + φ is affine on each of finitely many open polyhedral pieces.
- So the C¹ function φ is affine on each piece, with matching gradients across common walls and φ(0) = 0. Hence φ is linear.
- The current statement is correct as it stands, so this is only a simplification.

**O5.** Optional, after R1: if the writer wants to keep a remark at l. 197, a correct one is
`Since each representation holds down to $p$, the cones $T_j$ converge, and $\Omega$ has a tangent cone at $p$.`
This places Corollary F.1 next to [KL, Theorem 1.3], which concerns points with a Lipschitz graph tangent cone and gives a limit
that may be infinite. §1.4 already describes [KL] accurately.

## 1. New sections, line by line

### 1.1 Definitions 1.3–1.4 and the statements in §1.3 (l. 112–208)
- **E_F and η_D (l. 112–124).** η_D ≥ 0 follows from Lemma 9.1(b). The star-shaped reading follows from Remark 9.2. Both are correct.
- **Definition 1.4.**
  - Σ₀ ⊂ ∂Ω ∩ closure(B(0,R/2)), because |y| ≤ √(1+L²)|y′|.
  - s_j(q) ≤ R.
  - c₂ ≤ 1/34 gives 17c₂s ≤ R/2.
  - η̄ ≤ 4/33 is exactly the range of Theorem E(c).
- **Statements versus proofs.** The statements of Theorems E, F and G and Corollary F.1 match their proofs: L ≥ 0, balls of
  radius 17ρ, β ≤ β₀(L), and R_p ≤ 3R/4 in G(b).
- **κ.** κ(a) ≤ 1 + 3.99a holds on [0,4/33]. There max (κ(a) − 1)/a = 3.7955, and κ′(0) = 9/(4 log 2) = 3.246.
  κ is increasing on [0,1).

### 1.2 Theorem E, Remark 9.4, Corollary 9.5 (§§9.1–9.2, l. 588–668)
- **Lemma 9.1 (a)–(c).** Euler's identity from the left derivative at λ = 1. The bound |E_F| ≤ 2 Lip F·|w′| for F(0) = 0. The
  formula E_F(w′) = ∫₀¹ w′·(∇F(τw′) − ∇F(w′))dτ, with the bound |w′|ω(|w′|). All correct.
- **Remark 9.2.** (Y − ce_d)·ν = (c − E_F(Y′))/√(1+|∇F|²), with ν the outer normal. [ZZ, (3.16)] translates to
  E_F(Y′) ≤ √(1+|∇F|²) tω(t). Correct.
- **Lemma 9.3.** Correct.
- **Proof of Theorem E.**
  - Smoothing F_n = F∗φ_{ε_n} + Λε_n, with Λ = Lip F. This gives F ≤ F_n ≤ F + 2Λε_n and E_{F_n} ≤ 𝓔(s) + 2Λε_n < aρ on |w′| < σ.
  - The component U_n^*, and the cylinder argument showing that U_n^* is locally the epigraph of F_n near Γ_n.
  - The exterior sphere condition, with [GT, Theorem 2.14 and (2.34)].
  - Lemma 4.2 on U_n^* ∩ B(x₁,σ), which is star-shaped with respect to x₁ = aρe_d.
  - The limit n → ∞, with the boundary point ŷ ∈ ∂D ∩ B(0,33ρ/2).
  - (b) and (c): a_θ = 4θ/(1+θ) equals 4/33 at θ = 1/32, and 4 × 3.99 = 15.96.
  - All correct. The only blemish is O2.
- **Remark 9.4.** Each one-scale inequality is frame-independent, so admissible frames may change from scale to scale. Correct.
- **Corollary 9.5** (nondecreasing majorant η̄): η̄(2^j r) log 2 ≤ ∫ η̄ dt/t over [2^j r, 2^{j+1} r], and 3.99/log 2 = 5.7564 < 5.76.
  Correct.

### 1.3 Theorem F and Corollary F.1 (§§9.3–9.4, l. 669–716)
- **Lemma 9.6.**
  - Θ is a bi-Lipschitz homeomorphism (by invariance of domain).
  - A is a homeomorphism with |A(y′) − A(z′)| ≥ (1 − β₁)|y′ − z′|.
  - F = B∘A^{−1} is Λ-Lipschitz.
  - The side is identified through Θ(te_d): Θ(te_d)_d − F(Θ(te_d)′) ≥ (1 − β(1+Λ))t > 0.
  - All correct.
- **Lemma 9.7.**
  - E_F(Y′) = (−∇F(Y′),1)·w(y′), with |w| ≤ 2β₁|y′|. This gives C = 2√(1+L²)√(1+Λ²)/(1−β₁).
  - For β₁ ≤ 1/64: Λ ≤ (64L+1)/63 and 63²(1+Λ²) ≤ 3970 + 128L + 4096L² ≤ 65²(1+L²). The quadratic 129L² − 128L + 255 has
    discriminant −115196 < 0.
  - Hence C ≤ 2·(65/63)·(64/63)(1+L²) = (8320/3969)(1+L²) = 2.0962(1+L²) < 2.1(1+L²). Correct.
- **Proof of Theorem F.**
  - β₁ ≤ 1/68.
  - β(1+Λ) ≤ 64·max_L((1+L)/(1+L²))/(63·68) = 0.01803 < 0.02.
  - θ = (8320/3969)(1+L²)β ≤ 8320/(3969·68) = 0.030827 < 1/32.
  - c_F = 15.96·8320/3969 = 33.456085 < 33.46. Correct.
- **Remark 9.8.** For linear Θ, w = 0 and E_F = 0. Correct.
- **Corollary F.1.**
  - The β′ ↓ β(t) step is correct.
  - c_F/log 2 = 48.267 < 48.3 < 49.
  - In the dyadic statement, restricting a representation gives β(t) ≤ β_j, and ∫₀^{ρ₀} β dt/t ≤ log 2·Σ_{j≥j₀} β_j.
  - All correct.
- **The sentence after Corollary F.1** is false (R1).
- **Blind reconstruction.** Its constants (β₀ = 1/(100√(1+L²)), C = 41√(1+L²)) depend better on L but are not used. The paper
  claims no optimality, so nothing is needed.

### 1.4 Lemma 9.9 (writer's proof, l. 718–726)
- **Radii.** ρ₁ = 2^{I−1} − 2 ≥ 5L + 21, so B(q,2r) ⊂ B(0,20) ⊂ B(0,ρ₁).
- **Bound on |v|.** H_v(0,2^{I−1}) ≤ e^{(I−1)A}. Then Lemma 2.4 on the balls B(y,2) ⊂ B(0,2^{I−1}) gives |v| ≤ c_A on D ∩ B(0,ρ₁).
- **The set W.** W = {|y′| < 5, f < y_d < 5L+6} is connected and contains D ∩ B(0,1). It lies in D ∩ B(0,5L+11), because
  25 + (5L+6)² ≤ (5L+11)² is equivalent to 50L + 60 ≥ 0, and 5L + 11 < 2^I. Also q + εe_d ∈ W for q ∈ closure(D) ∩ closure(B(0,4)).
  Analyticity then gives H_v(q,r) > 0.
- **Contradiction argument.**
  - Arzelà–Ascoli for the f_n.
  - Compact subsets of D_∞ lie in D_n for large n.
  - Interior estimates and a diagonal argument give a harmonic limit v_∞.
  - The graph of f_∞ is null, and dominated convergence with the bound c_A² on B(0,20) gives convergence of H.
  - W_∞ gives H_{v_∞}(q,r) > 0.
  - All correct.
- **Conclusion.** The simplification is valid. I is used consistently in Theorem G: 2^I ≥ 46 gives τ_j < σ_j < r_j.

### 1.5 Theorem G (l. 728–748)
- **(a) Downward induction.**
  - 17c₂s ≤ R/2, so h = 0 on ∂Ω ∩ B(q,17c₂s), and Corollary 9.5 gives (9.10) with Λ_η = exp(5.76 I_η̄).
  - Case 1: c₂s/2 ≥ τ_j and c₂s ≤ R/34.
  - Case 2:
    - Σ_{j+1} ≠ ∅ and s = dist(q,Σ_{j+1}) < σ_j; λ = s/4.
    - 2^Iλ < 4r_{j+1} ≤ R/4, so B(q₁,2^Iλ) ⊂ B.
    - 2^iλ < r_{j+1} for i ≤ I − 2.
    - Lemma 9.9 with c = 2c₂ gives the bound on [c₂s/2, 2s], since |q − q₁| = 4λ.
    - Lemma 2.3 applies for r > 2s, with 2r ≤ r_{j+1}.
  - The bound for r_0 < r < R/16 follows from Lemma 2.1.
  - All correct.
- **(b)** The set Σ₀ of B(p,R_p) contains ∂Ω ∩ B(p,δ_p), with δ_p = R_p/(2√(1+L²)). Lemma 2.2 then applies with δ_p and r_p = R_p/16.
  Correct.

### 1.6 Examples (§9.7, l. 751–823), including the writer-only localizations
- **Lemma 9.11.** The nearest point z′ in a closed convex cone satisfies (w′ − z′)·z′ = 0, so |z′| ≤ |w′|. Correct.
- **Remark G.1.**
  - η_Ω ≤ 8τ_T by Lemma 9.1(b).
  - Case p ∉ V_T: for q ∈ Σ₀, |q − p| ≤ R_p/2 ≤ dist(p,V_T)/4, so dist(q,V_T) ≥ (3/4) dist(p,V_T) ≥ R_p = s₀(q).
  - Case p ∈ V_T: f_q = g for q ∈ V_T, since T + v = T. Lemma 9.11 applies with the subspace P = (V_T)′.
  - All correct.
- **Corollary G.2.**
  - The polar derivatives are right, and |∇²f| ≤ C₂/|y′|.
  - At the vertex, E_f = r²ϑ′ψ′, so η_Ω(0,t) ≤ 4‖ψ′‖μ(4t).
  - Off the vertex (t ≤ |q′|/8), the modulus is 2C₂δ/|q′| on B(q′,4t) ⊂ {|y′| ≥ |q′|/2}, so η_Ω ≤ 32C₂t/|q′|.
  - Localization at p = 0: s₀(q) = |q|, and t ≤ c₂|q| implies t ≤ |q′|/8.
  - Localization at p ≠ 0: |q| ≥ (3/4)|p| ≥ R_p, and |q′| < R/2.
  - All correct.
- **Lemma 9.12 (fan lemma).**
  - τ ∩ σ is a proper face of σ, so τ ∩ σ ⊂ L_σ.
  - Hoffman's bound is applied to the consistent homogeneous system M₁y ≤ 0, M₂y ≤ 0. This is the classical statement: in [Ho] the
    constant depends only on the matrix, and any norms may be used.
  - |(M_i y)₊| ≤ ‖M_i‖ dist(y,{M_i z ≤ 0}).
  - The degenerate case, where σ_x is the lineality space and L_σ = ∅, is vacuous.
  - All correct.
- **Corollary G.3** (writer's local fan structure).
  - Cones that do not contain p′ miss B(p′,r_p).
  - (τ − p′) ∩ B(0,r_p) = T_τ ∩ B(0,r_p), by the segment argument.
  - For q′ ∈ P_j∖P_{j+1}: dim σ_{q′} = d − 1 − j and L_σ = P_{j+1}.
  - The claim 4t ≤ c_𝓕 dist(q′,P_{j+1}) holds in both cases. This includes dist(q′ − p′, P^p_{j+1}) ≤ dist(q′,P_{j+1}), which uses
    r_p − ρ_p ≥ ρ_p ≥ |q′ − p′| and 0 ∈ P^p_{j+1}.
  - g_q is homogeneous on B(0,4t), so E_{f_q} = E_{φ_q}, and η ≤ 4ω(4t) ≤ η̄(t/s).
  - I_η̄ = 4∫₀^{4Rc₂} ω(v)dv/v < ∞, since 4Rc₂ < 2R.
  - All correct.
- **Corollary G.4: constants.**
  - C_ψ = π(‖ψ‖ + 2‖ψ′‖) and ω_ϱ(δ) = C_ψδ/ϱ + ω₀(πδ/ϱ). These follow from ∇g = ψe_r + ψ′e_θ and from |y′ − z′| ≥ ϱα/π
    (sin α ≥ 2α/π). The relevant points have angular distance ≤ π/3.
  - Face estimate: η ≤ 4ω_ϱ(4t).
  - Edge estimate: η ≤ 8ω_ϱ(4t). Here ℓ is continuous because both one-sided gradients have radial component ψ(θ_i).
  - η̄ is explicit.
  - **c₂ is specified:** c₂ ∈ (0,1/34], c₂ ≤ c_Δ/(4√(1+L²)), c₂ ≤ 1/(8√(1+L²)), and η̄ ≤ 4/33 on (0,c₂]. The last choice is possible
    because a nondecreasing Dini modulus has ω₀(0+) = 0. This settles the coordinator's "c₁ to be specified".
  - Cases (i)–(iii) all check:
    - s = |q| ≤ √(1+L²)ϱ;
    - R_p = c_Δ|p′|/2 ≤ (3/4)|p′| ≤ ϱ;
    - the other rays are farther than 2c_Δ|p′| − ρ_p;
    - dist(q′,P) ≥ (3/2)R_p in case (iii);
    - B(q,17t) ⊂ B(p,R_p) ⊂ B.
  - All correct.
- **Remark 9.13.** All claims are correct:
  - d ≥ 3, because Theorem C covers d = 2.
  - In G.3, a C¹ function that is homogeneous near 0 is linear. "Not affine on any open set" excludes finitely many hyperplanes (see O4).
  - In G.4, a jump of ψ′ together with a nonlinear sector gives spine {0} and τ_T ↛ 0 on the ray.
  - In G.2, ψ nonconstant has discrete periods and ϑ is continuous, so a cone with vertex 0 would force ϑ to be constant near 0.
  - The convex and quasiconvex results are excluded only for nonconvex profiles, which matches [ZZ, Definition 1.1].
- **Remark G.5** is labelled [sketch], and nothing uses it.

### 1.7 Remark 10.1 (l. 845–851; it rests only on the hostile audit's observation O2)
- E_g = g − rg_r = βrψ′(θ − β log r), because g_r = ψ − βψ′.
- Theorem E(c) applies in the vertex frame of Proposition D at every ρ ≤ R/32 (17ρ ≤ R suffices).
- Iterating from (R/32, R/16] gives the exponent log₂(1 + 15.96b_β), for example 0.584 at b_β = 1/32.
- b_β > 0 unless β = 0 or ψ is constant, because ψ′ has mean zero.
- The remark correctly says that this does not answer Problem 3.
- The proof is complete and uses only Theorem E. No [sketch] or [formal] label is needed, and I recommend keeping the remark.

### 1.8 c_F < 33.46 versus the audited 34
The hostile audit (§4) computes c_F = 15.96·8320/3969 = 33.456 and rounds the constant up to 34. The paper states c_F < 33.46 in
Theorem F. It uses C = 34(1+L²) after Theorem F, in the abstract and in §10, and β₀ = 1/(68(1+L²)). These are consistent, since
33.46 ≤ 34, and the recheck script confirms all values.

### 1.9 The seven fixes of the hostile audit
| Fix | Status in version 2 |
|---|---|
| 1 (F.2-i) | Not applicable: the "one fixed frame" sentence is absent. Theorem E is in a fixed frame; Remark 9.4 and Corollary 9.5 handle frames that change from scale to scale. |
| 2 (F.2-ii) | Not applicable: there is no claim that F.2 implies F.1. Corollary F.1 is proved from Theorem F. |
| 3 (F.2-iii) | Not applicable: there is no "strictly weaker/more general" claim, and Remark F.4 is omitted. |
| 4 (G.4-i) | Applied: the conditions on c₂ in the proof of Corollary G.4 (l. 814). |
| 5 (S-i) | Applied: Remark 9.13 (d ≥ 3, "φ not linear", nonconvex profiles) and the last sentence of the paragraph after Theorem G (l. 206). |
| 6 (cosmetic) | Applied: "L ≥ 0" in Theorem F (l. 179), Corollary F.1 (l. 190) and Lemma 9.9 (l. 719). |
| 7 (novelty) | Applied: Corollary 9.5 is "known in substance" (l. 667), and so is Theorem E (l. 176, 217). |

## 2. Consistency with version 1
- **Unchanged parts.**
  - §§2–8 are byte-identical to version 1 (45 680 characters).
  - Version-1 §9 is now §10, retitled from "The remaining problem" to "Open problems".
  - The subsections 1.1–1.6 are unchanged.
- **Numbering.**
  - The version-1 numbers are unchanged: Definition 1.1, (1.2), Theorems A and C, Corollary B, Proposition D, and all items of
    §§2–8. The new Definitions 1.3 and 1.4 and (1.5) follow (1.2).
  - The compiled label list agrees with the STATUS numbering map: Lemma 9.1 to Remark G.5, (9.10) and Remark 10.1.
  - Subsection 9.7 and Lemma 9.7 share a number, as subsection 1.3 and Definition 1.3 do. This is the class convention and is harmless.
- **Cross-references.** All resolve: there are no "??" in the PDF text and no undefined references in the log.
- **§10.**
  - Problem 2 is stated in its original form and marked "answered by Theorem F" (l. 831, 833).
  - The paragraph after it gives C = 34(1+L²) and β₀ = 1/(68(1+L²)). It notes that compactness is not needed and that the
    constants do not depend on d.
  - Problems 1, 3 and 4 are open. Remark 10.1 says explicitly that it does not answer Problem 3.
  - The version-1 sentence that the proof of Proposition 4.3 "may extend" is gone.
  - The constraints paragraph adds Theorem G correctly: Theorem G(a) applied in B(p,R_p) gives a local bound at p.
- **Abstract.** See O3.
- **STATUS only (no change to the paper).** The numbering map calls version-1 §9 "(Open problems)". Its version-1 title was
  "The remaining problem".

## 3. Credits and novelty
- **The paper's credits** (l. 208, 215–219 and 667) match the coordinator's second-pass verdict and the hostile audit's §8:
  - Theorem E is known in substance ([LMNN, Lemma 4]; [ZZ, Proposition 3.1, (3.6), Lemmas 3.3 and 3.4, (3.16)]; [FF, (7)]).
  - Corollary 9.5 is known in substance ([ZZ, Lemmas 3.3 and 3.4, Remark 3.6]).
  - Theorem G with m = 0 is known in substance ([ZZ, Remark 3.6]). For m ≥ 1 it is "new as far as we can tell, but modest", with
    the anticipation in [CZ, §1] credited.
  - Theorem F with Corollary F.1, and Corollaries G.2–G.4, are new as far as we can tell and elementary.
  - The m = 0 credit is accurate. The uniform one-sided Euler-defect condition at all base points is, after swapping the roles of
    base point and boundary point, a Dini quasiconvexity condition.
  - Wording: see O1.
- **My own search** (9 Dec 2026):
  - I ran eight arXiv abstract queries:
    - "doubling index" with cone and boundary, with Lipschitz and boundary, and with polyhedral;
    - "almost monotonicity" with "doubling index";
    - "frequency function" with conical and boundary;
    - "boundary unique continuation" with cone;
    - doubling with bi-Lipschitz, harmonic and boundary;
    - "star-shaped" with "doubling index".
  - Hits: arXiv:2609.17224 (Dini coefficients, interior), 2307.10517 (= [KL]), 2309.08089 (Hölder coefficients, interior),
    2503.06417 (unrelated) and 2611.31091 (Nov 2026: harmonic functions on subanalytic sets with an isolated singularity, for the
    intrinsic metric; not about the boundary doubling index).
  - I also scanned the titles of works citing [ZZ] (8), [CZ] (3) and [LMNN] (19) since 2025, using OpenAlex.
  - None states a conical almost monotonicity inequality under bi-Lipschitz perturbations, Problem 2, or a stratified Dini-conical
    bound. The novelty statements stand.
- **After R1.** The points of Corollary F.1 have tangent cones. [KL] (a limit that may be infinite at a single point) and
  [KL, Theorem 1.6] (a Hölder Hausdorff rate, as the hostile audit notes) give no bound, so the comparison in §1.4 stays accurate.
  See O5.

## 4. Bibliography
- **Coverage.** There are 15 items. All 14 DOIs resolve in Crossref to the cited works with matching authors, title, journal,
  volume, issue, pages or article number, and year (`code_audit1_v2/doi_check.txt`). Some examples:
  - [ZZ]: Adv. Math. 502 (2026), 111150.
  - [KZ2]: La Matematica 5(2), art. 34.
  - [Vi]: Bull. LMS 58(5), e70356.
  - [Ho]: J. Res. Nat. Bur. Standards 49(4) (1952); Crossref gives only the first page, 263, and the scan shows pp. 263–265, as cited.
- **[CZ].** It is cited as arXiv:2403.00279v1. It has only a v1, and Crossref has no journal version.
- **[ZZ] and [FF] versions.** arXiv:2303.02046 and arXiv:1107.4518 have only a v1, so "numbers cited refer to this version" is
  unambiguous.
- **New numbers, checked in the arXiv TeX sources.**
  - [ZZ]: Definition 1.1, Proposition 3.1, (3.6) (the three-ball inequality), (3.16), Lemmas 3.3 and 3.4, Remark 3.6.
  - [FF]: (7), the two-sided bound |F − x′·∇F| ≤ C₀|x′|^{1+δ}.
  - When counting the equations of [ZZ, §3], one equation that is commented out in the source must be skipped. With that, (3.16)
    is (x₀ − 0)·n ≥ −tω(t), as the paper says.
- **[Ho].** Checked against the scanned article: for a consistent system Ax ≤ b there is c = c(A) with
  dist(x, solution set) ≤ c‖(Ax − b)₊‖. Lemma 9.12 uses exactly this.
- **Version-1 entries.** These are unchanged and were checked in the version-1 audits.

## 5. Author line, acknowledgment, writing rule
- **Author line.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5).
  - The PDF metadata: Author "Curated by Paata Ivanisvili"; Title as in the paper; Creator and Producer empty.
  - There is no `\address`, `\email`, `\thanks`, `\curraddr` or `\urladdr`.
- **Acknowledgment.** The block at l. 863–864, immediately before the bibliography, is identical to version 1 (same hash). It is
  the only mention of software tools.
  - A search of `main.tex`, the PDF text and `code/` for company, lab and product names found only that line, plus false
    positives: the citation key [AIM], a DOI fragment, and the running head.
  - There are no e-mail addresses.
- **This report and `code_audit1_v2/`** contain no such names and no e-mail addresses.

## 6. Compilation and code rerun
- **Build.** A fresh copy in `/tmp` was compiled with four LaTeX passes.
  - The log is clean: 0 LaTeX warnings, 0 overfull or underfull boxes, no undefined references, no errors.
  - The result is identical to the committed `main.pdf` after masking /CreationDate, /ModDate and /ID: masked md5
    e9f4b02990b18ea6e04d4b4159287536 for both files.
  - 22 pages, and the metadata as in §5 (`code_audit1_v2/build_check.txt`).
- **Build with R1.** A copy with R1 applied also compiles cleanly at 22 pp.
- **`code/`.** The md5s match STATUS:
  - `constants_check.py` 35e6280ae780de647a356df71af5eafc, output 7f9aff7989f2554a7d965c3684b2569b;
  - `constants_check_v2.py` 35b529fd5a655fafd859c8babcaa4f50, output 6ecc950a8234b7c62d496f73fbb2f0b4.
  - Both reruns are byte-identical to the committed outputs (`code_audit1_v2/code_rerun.txt`).
- **Independent recheck.** `code_audit1_v2/constants_recheck.py` recomputes the constants of §9 and Remark 10.1 independently,
  in exact arithmetic where possible. All of them hold.

## Confirmation round (version 2, revision 1)

- **Revision checked.** Commit 768c7c96.
  - `main.tex` md5 e1ffcea020c515360c462c42a796fa00 (matches) and `main.pdf` md5 c3157a38172092712c46212567e50904 (matches);
    22 pp.
  - This report as committed: md5 58d4f13cc2314db4f06b1be1f671581a, as cited in `REVISIONS.md`.
- **Sources read.** `REVISIONS.md` ("Version 2, revision 1") and the text diff of `main.tex` between b7df0563 and 768c7c96. I did
  not read the other audit beyond the quotations in `REVISIONS.md`.
- **Lines changed.** Exactly ten: l. 52, 74, 126, 197, 217, 636, 744, 753, 818 and 831. No line was added or removed.

### Verdict: PASS

**1. R1 is applied verbatim.**
- L. 197 now reads "The cones $T_j$ and the maps $\Theta_j$ may vary with $j$.", followed by the unchanged sentence on uniformity
  over p.
- "Tangent cone" now occurs only in the description of [KL] in §1.4 and in Remark G.5 [sketch]. No false claim remains.

**2. The other changes are correct and add no error or overclaim.**
- **Abstract (l. 52) and §1.1 (l. 74).** Theorem G is now attributed to iterating the one-sided Euler defect criterion
  (Theorem E). That is what §9.6 does: Corollary 9.5, with Lemma 9.9 and Lemma 2.3.
  - Neither §9.6 nor §9.7 uses Theorem F or Lemmas 9.6–9.7, except Remark G.5 [sketch].
  - "As a consequence" is gone.
  - "Dini-close in this sense" still refers to the kept sentence that introduces E_F.
  - The deleted sentence on the method of Theorem A is not needed in the abstract, since §1.4 describes the method.
- **L. 126.** Correct. In each admissible frame and for δ ≤ 4t, ess sup over B(0,4t) ≥ ess sup over B(0,δ) ≥ −2δ Lip F.
  Letting δ → 0 gives ≥ 0, so the infimum is ≥ 0.
- **L. 217.** This is my O1 wording, and it matches [ZZ, proof of Lemma 3.3].
- **L. 636.** "≤Λδ" is correct, including for Λ = 0.
- **L. 744.** Correct, since (c₂s, 2s] ⊂ [c₂s/2, 2s].
- **L. 753.** The numbering note is accurate. G.1–G.5 are Remark G.1, Corollaries G.2–G.4 and Remark G.5, and Lemmas 9.11, 9.12
  and Remark 9.13 are numbered within §9.
- **L. 818 (Remark 9.13).** Checked against [ZZ, Definition 1.1] in the arXiv source: φ(x′) ≥ −|x′|ω(|x′|) for |x′| < r₀, with ω
  and r₀ the same at every boundary point.
  - Rescaling by λ → 0, the condition holds at the boundary points of λ⁻¹Ω, on balls of radius r₀/λ, with ω(λ·) → 0.
  - So every boundary point of a blow-up limit has a supporting hyperplane. The hyperplane is not vertical, because the limit is a
    Lipschitz epigraph.
  - An open set with a supporting hyperplane at each boundary point is convex.
  - The blow-up limits are:
    - {y_d > g + ∇φ(0)·y′} in G.3;
    - T itself in G.4;
    - {y₃ > |y′|ψ(θ − ϑ₀)} in G.2, where ϑ₀ = lim_{r→0} ϑ(r) exists because ∫₀ μ(s)ds/s < ∞.
  - |y′|ψ(θ) is convex if and only if ψ + ψ″ ≥ 0.
  - The new text is correct.
  - Optional precision: the passage to the limit also uses that r₀ does not depend on the point, which [ZZ, Definition 1.1]
    provides. With radii that depend on the point, a nonconvex cone with ψ > 0 would satisfy the paraphrased condition with
    ω(ρ) = √ρ. To say so, replace `where $\omega(0+)=0$ and $\omega$ does not depend on the point` by
    `for $|y'|<r_0$, where $\omega(0+)=0$ and $\omega$ and $r_0$ do not depend on the point`, and replace
    `Since $\omega$ does not depend on the point` by `Since $\omega$ and $r_0$ do not depend on the point`.
    This is not required, because the cited definition contains it and the conclusion is right.
- **L. 831.** The qualification is correct and consistent with l. 183 and l. 837. The family {g_n} ∪ {0} with
  g_n = n⁻¹|y′| sin(n²θ) is compact, but Lip g_n ≥ n.
- **Suggestions not adopted.** These choices are reasonable. The reviser's objection to my O4 is correct: if
  {y′ : (y′, f(y′)) ∈ B} is disconnected, φ can be linear on the component containing 0 and affine on another.

**3. Build and checks.**
- **Build.** A fresh /tmp build with four passes; every pass exited with status 0.
  - The log has no LaTeX warnings, no undefined references or citations, no underfull boxes and no rerun request.
  - It has one `Overfull \vbox (3.21811pt too high) has occurred while \output is active`, on p. 1, under 10pt. On the rendered
    p. 1 the first-page footnotes sit just below the quotation, with no overlap.
- **Reproducibility.** The build is identical to the committed `main.pdf` after masking /CreationDate, /ModDate and /ID (masked md5
  aa9edbfabce1c9c1d3b7b986e1e14fab).
- **PDF.** 22 pp., letter size. Title as in the paper, Author "Curated by Paata Ivanisvili", and Subject, Keywords, Creator and
  Producer empty. There are no "??".
- **Labels.** All 79 labels have the same numbers as in version 2. Only the page of Remark G.5 changes, from 20 to 21.
- **Author line and acknowledgment.** The author line (l. 47), `pdfauthor` (l. 5) and the acknowledgment (l. 863–864) are
  unchanged. The name search finds only the acknowledgment line, and there are no e-mail addresses.
- **`code/`.** It is unchanged (md5s as in §6), and both reruns are byte-identical to the committed outputs.
