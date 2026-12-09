# Paper audit 2 — version 2

- Paper: `paper/boundary-doubling-cones/main.tex` / `main.pdf`, "The boundary doubling index at conical points of
  Lipschitz domains", **version 2** (22 pp.), commit b7df0563 (problem N099, still open).
- md5 checked at the start (2026-12-09 00:31 UTC): `main.tex` 44561ad7b87ee5e028187219172e07c3, `main.pdf`
  566d5337b04a5246301d9a16e2586f61 — both as stated in the task and in `STATUS.md` ("Version 2: files").
- Independent of paper audit 1 v2 (not read): `AUDIT_paper_1_v2.md` and `code_audit1_v2/` were not opened, and there was
  no coordination with the first auditor.
- **Status: COMPLETE** (2026-12-09).

**Verdict: PASS WITH FIXES — 2 required fixes** (R1, R2 in section H), plus 9 optional suggestions.

- **Main results.** All new main results are correct: Theorems E, F and G, Corollary F.1 and Corollaries G.2–G.4. I
  re-derived them independently, including all constants (c_F = 33.456 < 33.46 < 34). The numerical spot checks found
  no counterexample.
- **R1 (abstract and §1.1).** These present Theorem G as a consequence of Theorem F, which its proof does not use.
- **R2 (Remark 9.13).** Its reading of quasiconvexity omits the uniformity of the modulus. That uniformity is what
  supports the claim, in the sentence after Theorem G, that nonconvex profiles are not covered by the
  quasiconvex-domain results.
- **Everything else** passes: the build, metadata, author line, acknowledgment, bibliography, credits, numbering, name
  scan and `STATUS.md`.

---

## A. Build, metadata, author line, acknowledgment

- **Fresh build.** I copied `main.tex` to `/tmp/audit2v2_build/` and ran four passes of
  `pdflatex -interaction=nonstopmode -halt-on-error`. Every pass exited with code 0.
- **Log.** The final log has no overfull or underfull boxes, no undefined or multiply defined references or citations,
  and no rerun request (`main.out` unchanged). The only line that matches "warning" is the identification line of a
  package whose name contains that word.
- **PDF identity.** After masking `/CreationDate`, `/ModDate` and `/ID`, the fresh PDF and the committed `main.pdf` are
  byte-identical: both are 544817 bytes, with masked md5 42d5b4731114b5832e0d7693a915cd50
  (`code_audit2_v2/pdf_compare.py`, output in `pdf_compare_output.txt`). I compared only the masked bytes and did not
  diff the PDF.
- **Metadata.** 22 pages. The title is "The boundary doubling index at conical points of Lipschitz domains", the author
  field is "Curated by Paata Ivanisvili", and the creator and producer fields are empty.
- **Author line.** "Curated by Paata Ivanisvili", on p. 1 under the title. It is correct.
- **Acknowledgment.** It is the single line at `main.tex` l. 863–864. The name scan (section F) confirms that it is the
  only mention of software tools in the paper. I do not repeat the names here.
- **`code/` rerun** (Python 3.12.3, standard library):

  | Script | Script md5 | Output md5 (stored and fresh) |
  |---|---|---|
  | `constants_check.py` | 35e6280ae780de647a356df71af5eafc (as in STATUS, unchanged) | 7f9aff7989f2554a7d965c3684b2569b |
  | `constants_check_v2.py` | 35b529fd5a655fafd859c8babcaa4f50 (as in STATUS) | 6ecc950a8234b7c62d496f73fbb2f0b4 (as in STATUS) |

  Both fresh outputs are byte-identical to the stored ones. In section C I recomputed every constant of §9 by hand and
  did not rely on the script. Remark 9.8(ii) correctly says that no proof depends on the script.

**A: PASS.**

## B. Literature, credit and bibliography

**B.1 Bibliography (15 items; [Ho] is new).** I checked all 14 DOIs against Crossref and the 7 arXiv identifiers
against the arXiv API (`code_audit2_v2/bib_check_v2.py`, output in `bib_check_v2_output.txt`).
- Authors, titles, journals, volumes, issues, pages or article numbers, and years all match.
- New or updated records:
  - [Ho]: J. Res. Nat. Bur. Standards 49(4), 263–265, 1952.
  - [ZZ]: Adv. Math. 502, article 111150, 2026.
  - [KL]: Rev. Mat. Iberoam. 41(3), 837–866.
  - [KZ2]: La Matematica 5(2), article 34, 2026.
  - [Vi]: arXiv v4, which carries the journal reference and DOI cited.
- Every other cited arXiv version is the current one.
- No entry is missing, and no entry is cited without being used.

**B.2 Hoffman's error bound [Ho], checked against an accessible copy.** I used the scan in the journal's public
archive.
- The header reads "Journal of Research of the National Bureau of Standards Vol. 49, No. 4, October 1952, Research
  Paper 2362", pp. 263–265, under the title cited in the paper.
- Its theorem: for a consistent system Ax ≤ b and norms on the two spaces, there is a constant c with
  dist(x, {Ax ≤ b}) ≤ c‖(Ax − b)₊‖ for all x.
- Lemma 9.12 uses exactly this, for the homogeneous system M₁y ≤ 0, M₂y ≤ 0, which is consistent because y = 0 solves it.
  It then uses ‖(M_i y)₊‖ ≤ ‖M_i‖ dist(y, {M_i z ≤ 0}). That inequality is elementary: with y₀ the nearest point,
  (M_i y)₊ ≤ (M_i(y − y₀))₊.
- The citation and its use are correct.

**B.3 Credits for the new material, against the sources.**
- **Zhu–Zhuge [ZZ].** I compiled the arXiv source (2303.02046v1) and read §§1 and 3.
  - Definition 1.1 (quasiconvexity) requires φ(x′) ≥ −|x′|ω(|x′|) for |x′| < r₀, with ω and r₀ the same for all
    boundary points.
  - Proposition 3.1 is the monotonicity of the frequency under star-shapedness, and (3.6) is the three-ball
    inequality.
  - Lemma 3.3 moves the centre to a point x₀ + tn and uses the domain only through (3.16), (x₀ − 0)·n ≥ −tω(t),
    derived "by the definition of the quasiconvexity centered at x₀".
  - Lemma 3.4 is the almost monotonicity, and Remark 3.6 treats the Dini case.
  - Remark 9.2 translates (3.16) into E_F(Y′) ≤ √(1+|∇F|²) t ω(t). I re-derived the identity
    (Y − ce_d)·ν = (c − E_F(Y′))/√(1+|∇F|²), so the translation is correct.
  - The statements "Theorem E is known in substance", "Corollary 9.5 … [ZZ, Remark 3.6]" and "Theorem G with m = 0 is
    known in substance from [ZZ, Remark 3.6]" are fair. The constants in [ZZ] depend only on the structural data, so the
    m = 0 case is uniform in the point.
  - One phrase in §1.4 is slightly inaccurate (optional suggestion O3).
- **LMNN Lemma 4.** "The case of small slope is [LMNN, Lemma 4]" is fair: a τ-Lipschitz F has E_F ≤ 2τ|w′| by Lemma
  9.1(b), so Theorem E(b) with θ = 2τ recovers the one-scale lemma, up to the constant. The text on LMNN, KN, AE, AEK, CZ
  Lemmas 2.3 and 4.1, and KL is unchanged from version 1, where both version-1 audits checked it.
- **Kukavica–Nyström [KN] and Adolfsson–Escauriaza [AE].** They are credited exactly as in version 1. The proof of
  Theorem E applies the KN inequality (Lemma 4.2, unchanged) in the smoothed component U_n^*, as in the proof of
  Proposition 4.3.
- **Felli–Ferrero [FF, (7)].** The source (equations are numbered globally) states the two-sided bound
  |φ(x′) − ∇φ(x′)·x′| ≤ C₀|x′|^{1+δ}, as cited.
- **Cai–Zhuge [CZ, §1].** The introduction contains the remark that the approach may apply to piecewise smooth or convex
  domains. "Anticipated extensions of this kind" is fair.
- **Novelty claims.** "Theorem F with Corollary F.1 and Theorem G for m ≥ 1 with Corollaries G.2–G.4 are new; all …
  elementary combinations of known tools" matches two sources:
  - the coordinator's credit in `targets/boundary-doubling-lipschitz/AUDIT.md`, second pass: Theorem F′ (= Theorem E)
    and Corollary F.2 (= Corollary 9.5) known in substance; F new (elementary); G with m ≥ 1 new but modest;
  - `STATUS.md`, which credits Corollary F.1 as new and elementary.

**B.4 Own search** (`code_audit2_v2/lit_search_v2.py`, output in `lit_search_v2_output.txt`).
- I ran 10 arXiv abstract queries: conical or cone points with doubling index or frequency; almost monotonicity on
  perturbed cones; bi-Lipschitz perturbations of cones with unique continuation; stratified, polyhedral, curvilinear or
  twisting cones with doubling; Euler defect or star-shapedness with frequency.
- I also listed the OpenAlex works citing [ZZ] and [CZ].
- No hit states Problem 2 of version 1, a conical almost-monotonicity inequality under maps Θ with small Lip(Θ − id), or
  a bound for stratified Dini-conical domains.
- The nearest hits are interior results with Dini coefficients and works citing [ZZ] or [CZ] on nodal sets and on
  unique continuation for other operators.
- The "as far as we can tell" claims are therefore consistent with what I could find.

**B: PASS** (one optional precision, O3).

## C. Independent re-derivation of the new results

I re-derived each statement from the definitions before comparing it with the paper's proof. Numbering follows the
build (`.aux`): Lemma 9.9 is the compactness lemma, (9.10) is the small-scales estimate, Lemma 9.11 is the
nearest-point lemma, Lemma 9.12 is the fan lemma, and Remark 9.13 is the scope remark.

**C.1 Definitions 1.3 and 1.4, Lemma 9.1, Remark 9.2, Lemma 9.3.**
- **Lemma 9.1.**
  - (a): at a point of differentiability, the left derivative of λ ↦ ℓ(λw′) at λ = 1 is ℓ(w′).
  - (b): |r(w′)| ≤ λ|w′| and |w′·∇r| ≤ λ|w′|.
  - (c): E_F(w′) = ∫₀¹ w′·(∇F(τw′) − ∇F(w′)) dτ.

  All three are correct.
- **η_D ≥ 0.** Lemma 9.1(b) at radius δ gives η_D ≥ 0 after letting δ → 0. The text leaves this limit implicit, which
  is harmless.
- **Remark 9.2.** I re-derived the identity (Y − ce_d)·ν = (c − E_F)/√(1+|∇F|²) and its reading of [ZZ, (3.16)].
- **Lemma 9.3.** χ(t) = (G(ty′) − c)/t has χ′(t) = t⁻²(c − E_G(ty′)) > 0. Hence G(ty′) < c + t(y_d − c), so the segment
  from ce_d to y stays above the graph, and it stays in the ball by convexity. Also G(0) = E_G(0) < c. Correct.

**C.2 Theorem E** (proof l. 623–650). I re-derived every step.
- **Smoothing.** F_n = F∗φ_ε + Λε satisfies F ≤ F_n ≤ F + 2Λε. Writing w′ = (w′ − z′) + z′ inside the convolution gives
  E_{F_n}(w′) ≤ ess sup_{B(w′,ε)} E_F + 2Λε, using |z′·∇F| ≤ Λε. Hence E_{F_n} < aρ on B(0,σ), because σ + ε < s and
  2Λε < aρ − ℰ(s).
- **Star-shapedness about the shifted centre x₁ = aρe_d.** Lemma 9.3 applies with c = aρ.
- **The component U_n^*.** It coincides with U_n in every ball B(x₁, r) with r ≤ σ, because a star-shaped set is
  connected. Also ∂U_n^* ⊂ ∂U_n, since a component of an open set has boundary inside the set's boundary. The cylinder
  argument (|F_n − z_d| < Λδ on |w′ − z′| < δ, cylinder height 2(Λ+1)δ) shows that U_n^* is locally the epigraph of F_n.
- **Exterior spheres.** They exist at points of ∂B(0,16ρ) and, below the smooth graph, at points of Γ_n. So [GT,
  Theorem 2.14 with (2.34)] gives the Dirichlet solution u_n with boundary values sgn(u)(|u| − δ_n)₊, which vanish on
  Γ_n because δ_n = sup_{Γ_n}|u|.
- **The H-estimate.** |H̃_n(r) − H_u(x₁,r)| ≤ 2M₀δ_n|B| + 2Λε_n M₀²|B^{d−1}(0,16ρ)|. The first term holds since
  |u² − u_n²| ≤ 2M₀|u − u_n|. The second holds because the strip F < y_d ≤ F_n has height at most 2Λε_n.
- **Lemma 4.2 (KN).** z_n = (0, F_n(0)) ∈ ∂U_n^*, because 0 ≤ F_n(0) = E_{F_n}(0) < aρ. Then
  B(x₁,σ) ⊂ B(z_n, 8ρ) ⊂ B(0,16ρ), since σ + aρ < 5ρ < 8ρ and |z_n| < ρ.
- **Radii.** r₁ = (1−a)ρ, r₂ = (2+a)ρ, r₃ = (4−a)ρ < σ. The inclusions B(x₁,r₁) ⊂ B(0,ρ), B(0,2ρ) ⊂ B(x₁,r₂) and
  B(x₁,r₃) ⊂ B(0,4ρ) hold.
- **Conclusions.**
  - (a): let a ↓ η, using the continuity of κ.
  - (b): for a > a_θ we have (4−a)θ < a, so s ∈ ((4−a)ρ, 4ρ) with θs < aρ exists. Then let a ↓ a_θ.
  - (c): κ(a) ≤ 1 + 3.99a on [0, 4/33]. I recomputed (95/58 + 97/128)/0.6012 = 3.98494 < 3.99. Also θ ≤ 1/32 implies
    a_θ = 4θ/(1+θ) ≤ 4/33, and 3.99a_θ ≤ 15.96θ.
- **No bound on Lip F is used:** Λ enters only through ε_n → 0. Correct.
- **Remark 9.4 and Corollary 9.5** (iteration, with 3.99/log 2 = 5.756 < 5.76; the dyadic comparison uses monotonicity
  of η̄) are correct.

**C.3 Theorem F** (Lemmas 9.6 and 9.7, proof l. 695–697). This is the key new estimate.
- **Lemma 9.6.**
  - |Θ(Y) − Θ(Z)| ≥ (1−β)|Y − Z|. Together with invariance of domain, this makes Θ a homeomorphism, and A one as well,
    with |A(y′) − A(z′)| ≥ (1−β₁)|y′ − z′|.
  - Lip G ≤ √(1+L²), so a and b are β₁-Lipschitz.
  - Lip F ≤ (L+β₁)/(1−β₁) = Λ.
  - Θ maps the graph of g onto the graph of F, so Θ(T) is a component of the complement of that graph.
  - Orientation: Θ(te_d)_d − F(Θ(te_d)′) ≥ (1 − β(1+Λ))t > 0. I re-derived this from |φ(te_d)| ≤ βt and F(0) = 0.

  Correct.
- **Lemma 9.7: the Euler defect up to the vertex.**
  - Rademacher's theorem and the fact that A maps null sets to null sets (A is Lipschitz) justify working at a.e. Y′.
  - Euler's identity g(y′) = ∇g(y′)·y′ holds at every point of differentiability, including points arbitrarily close
    to 0. So no restriction near the vertex is needed.
  - I re-derived E_F(Y′) = E_g(y′) + w_d − w′·∇F(Y′) = (−∇F(Y′), 1)·w(y′). The steps are F∘A = B,
    ∇B = DA^T∇F, and A = DA·y′ + (a − Da y′).
  - Next, |w| ≤ |φ(G(y′))| + |D(φ∘G)y′| ≤ β|G(y′)| + β₁|y′| ≤ 2β₁|y′|, and |y′| ≤ |Y′|/(1−β₁). Both use only
    φ(0) = 0 and the global Lipschitz bound, so the estimate is uniform up to the vertex.
  - The constant: for β₁ ≤ 1/64, Λ ≤ (64L+1)/63. Then 63²(1+Λ²) ≤ 3970 + 128L + 4096L² ≤ 65²(1+L²), because
    65²(1+L²) − (3970 + 128L + 4096L²) = 129L² − 128L + 255, whose discriminant is −115196 < 0. Hence
    C ≤ 2·(65/63)·(64/63)(1+L²) = (8320/3969)(1+L²) = 2.096246(1+L²) < 2.1(1+L²).
- **Proof of Theorem F.**
  - β₁ ≤ β√(1+L²) ≤ √(1+L²)/(68(1+L²)) ≤ 1/68.
  - β(1+Λ) ≤ 64(1+L)/(63·68(1+L²)) ≤ 64(1+√2)/(2·63·68) = 0.018033 < 0.02. This uses
    max_{L≥0} (1+L)/(1+L²) = (1+√2)/2.
  - θ = (8320/3969)(1+L²)β ≤ 8320/(3969·68) = 0.030827 < 1/32.
  - Theorem E(c) gives the factor 1 + 15.96θ = 1 + c_F(1+L²)β with c_F = 15.96·8320/3969 = 33.456085 < 33.46.
  - The reduction to standard coordinates by an orthogonal Q is correct, since Lip(Q⁻¹ΘQ − id) = Lip(Θ − id).
  - D ∩ B(0,17ρ) is the epigraph of F restricted to B^{d−1}(0,17ρ), as Theorem E requires.
- **The constant 34 versus 33.46.** STATUS and the hostile audit recorded the audited constant as 34. The paper states
  c_F < 33.46 in Theorem F and uses C = 34(1+L²) in the abstract, after Theorem F (l. 183) and in §10. This is
  consistent, since 33.46 < 34. The sharper value is the one actually proved.
- **Star-shapedness about the shifted centre in Theorem F.** It is supplied inside Theorem E (Lemma 9.3 applied to the
  mollified F_n). With θ ≤ 0.0308 we get a_θ ≤ 0.1196, so the centre is aρe_d with a ∈ (a_θ, 1).
- **"For β = 0 it reduces to Proposition 3.1"**: Θ = id. Correct.
- **Remark 9.8(i)** (Θ linear ⇒ w = 0): correct.
- **Verdict on Theorem F:** correct, with the stated constants.

**C.4 Corollary F.1.**
- At each dyadic scale t = 2^j r ≤ ρ₀/2, approximate with β′ ↓ β(t) and apply Theorem F to Θ − p.
- Multiplying the factors gives exp(c_F(1+L²) Σ β(2^j r)).
- The dyadic comparison β(2^j r) log 2 ≤ ∫ over [2^j r, 2^{j+1} r] of β(t) dt/t holds because β is nondecreasing.
- c_F/log 2 = 48.267 < 49.
- **Last statement.** For j ≥ j₀ and 2^{−j−1} < t ≤ 2^{−j}, restriction gives β(t) ≤ β_j. Then
  ∫₀^{ρ₀} β(t) dt/t ≤ log 2 · Σ_{j≥j₀} β_j, and Lemma 2.1 covers [2^{−j₀}, 2^{−j*}].
- The function β^L_Ω(p,·) is nondecreasing as stated, because a representation at scale t restricts to smaller scales.
- Correct.

**C.5 Lemma 9.9 (compactness over L-Lipschitz epigraphs; the writer's simplified proof).**
- **Constants.** 2^I ≥ 10L + 46 and ρ₁ = 2^{I−1} − 2 ≥ 5L + 21. For q ∈ B̄(0,4) and r ≤ 8 we have
  B(q,2r) ⊂ B(0,20) ⊂ B(0,ρ₁).
- **Sup bound.** H_v(0, 2^{I−1}) ≤ e^{(I−1)A}, and the subharmonicity bound (Lemma 2.4) gives |v| ≤ c_A on
  D ∩ B(0,ρ₁).
- **The connected set W** = {|y′| < 5, f < y_d < 5L+6}. It is connected, being the region between two graphs over a
  disc. It contains D ∩ B(0,1), since |f| ≤ L on B^{d−1}(0,1) and 1 < 5L + 6. It lies in D ∩ B(0, 5L+11), because
  f ≤ 5L on the disc and 25 + (5L+6)² ≤ (5L+11)² ⟺ 50L + 60 ≥ 0. Every B(q,r) with q ∈ D̄ ∩ B̄(0,4) meets W, at the
  points q + εe_d. Real analyticity of v in W then gives H_v(q,r) > 0.
- **Compactness.**
  - Arzelà–Ascoli applies to the f_n, every compact subset of D_∞ lies in D_n for large n, and the interior estimates
    with the diagonal argument give v_∞.
  - Almost every point of B(0,20) is in D_∞ or strictly below the graph of f_∞, since the graph is null.
  - Dominated convergence applies with |v_n| ≤ c_A, and the symmetric difference of the balls has measure tending to 0.
  - The argument for W_∞ gives H_{v_∞}(q,r) > 0.
- Correct, and simpler than the constructor's version. It also does not need the domain to be connected outside W.

**C.6 Theorem G** (proof l. 730–748): Lemma 9.9 ("Lemma K"), strata transitions, uniformity in the point.
- **Parameters.** With r_{m+1} = R/16, r_j = r_{j+1}/2, σ_j = 16 r_{j+1}/2^I and τ_j = c₂σ_j/2: σ_j/r_j = 32/2^I ≤ 32/46
  < 1. So τ_j < σ_j < r_j.
- **Small scales, (9.10).**
  - |q| ≤ R/2, because |w′| ≤ R/(2√(1+L²)) in Σ₀, and 17c₂s ≤ R/2, so h = 0 on ∂Ω ∩ B(q, 17c₂s).
  - Corollary 9.5 applies with ρ₀ = c₂s and the function t ↦ η̄(t/s), which is nondecreasing with values ≤ 4/33, and
    ∫ η̄(t/s) dt/t ≤ I_η̄.
- **Case 1 (s ≥ σ_j).** c₂s/2 ≥ τ_j and c₂s ≤ R/34, so A_j (finite by Lemma 2.1 on the compact set Σ_j × [τ_j, R/16])
  covers both [c₂s/2, c₂s] and (c₂s, r_j].
- **Case 2 (s < σ_j): the strata transition.**
  - s < σ_j < R forces s = dist(q, Σ_{j+1}), with a nearest point q₁ in the compact set Σ_{j+1}. Set λ = s/4.
  - 2^I λ < 2^I σ_j/4 = 4r_{j+1} ≤ R/4, so B(q₁, 2^I λ) ⊂ B(0, 3R/4) and the epigraph hypothesis of Lemma 9.9 holds.
  - 2^{I−2} λ < 2^I σ_j/16 = r_{j+1}, so N_h(q₁, 2^i λ) ≤ M_{j+1} for i ≤ I−2. These indices use balls inside
    B(q₁, 2^{I−1}λ), so they agree with those computed in the truncated domain.
  - Lemma 9.9 with c = 2c₂ ≤ 8 covers t ∈ [cλ, 8λ] = [c₂s/2, 2s], since |q − q₁| = 4λ. Its balls B(q, 2t) lie in
    B(q₁, 20λ) ⊂ B(q₁, 2^I λ).
  - (9.10) covers r ≤ c₂s. The range c₂s < r ≤ 2s is covered directly by Lemma 9.9; the text leaves this implicit
    (optional O6).
  - For 2s < r ≤ r_j, Lemma 2.3 gives N_h(q,r) ≤ N_h(q₁,r/2) + N_h(q₁,r) + N_h(q₁,2r) ≤ 3M_{j+1}, because
    |q − q₁| = s < r/2 and 2r ≤ r_{j+1}.
  - Points of Σ_{j+1} are covered by M_{j+1}, since r_j < r_{j+1}.
- **Uniformity in the point.** Λ_η, A_j, Ψ_j and M_{j+1} do not depend on q. The final range r₀ < r < R/16 is covered
  by Lemma 2.1 on Σ₀ × [r₀, R/16].
- **Part (b).**
  - B(p,R_p) ⊂ B, because |p| ≤ R/4 and R_p ≤ 3R/4.
  - The Σ₀ of B(p,R_p) contains ∂Ω ∩ B(p, δ_p) with δ_p = R_p/(2√(1+L²)).
  - Lemma 2.2 (localization) applies with r_p = R_p/16.
- Correct.

**C.7 The examples (§9.7): the writer's own arguments.**
- **Preamble (localization for G.1–G.4).**
  - Each q ∈ Σ₀ has |q − p| ≤ √(1+L²)ρ_p = R_p/2.
  - For t ≤ R_p/34, B(q,17t) ⊂ B(p, R_p/2 + R_p/2) ⊂ B, so the translated (H) coordinates are admissible for η_Ω(q,t)
    with F = f_q.
  - c₂ ≤ 1/34 and s_j ≤ R_p ensure t ≤ R_p/34.
  - Correct.
- **Lemma 9.11.** The projection z′ onto a closed convex cone satisfies (w′ − z′)·z′ = 0, so |z′| ≤ |w′|. The bound
  √(1+L²)|w′ − z′| follows. Correct.
- **Remark G.1** (Theorem G contains Theorem A).
  - η ≤ 8τ_T(q,t) by Lemma 9.1(b) on B(0,4t).
  - η̄(u) = 8ω̄(√(1+L²)u) and the choice of c₂.
  - p ∉ V_T: dist(q, V_T) ≥ dist(p, V_T) − |q − p| ≥ (3/4)dist(p, V_T), since |q − p| ≤ R_p/2 ≤ dist(p, V_T)/4.
  - p ∈ V_T: f_p = g, because T + p = T and p ∈ ∂T. Then Σ₁ = Σ₀ ∩ V_T has the stated form, f_q = g for q ∈ Σ₁, and
    η = 0 there.
  - Lemma 9.11 gives s₀(q) ≤ √(1+L²)dist(q′, P) ≤ √(1+L²)dist(q, V_T).
  - Correct.
- **Corollary G.2** (twisting cones).
  - I recomputed all polar derivatives, E_f = r²ϑ′ψ′, η(0,t) ≤ 4‖ψ′‖_∞ μ(4t), and the off-vertex bound
    η ≤ 32C₂t/|q′| via Lemma 9.1(c) on B(q′,4t) ⊂ {|y′| ≥ |q′|/2}.
  - Both choices of R_p are correct (p = 0 with Σ₁ = {0}; p ≠ 0 with m = 0 and R_p = |p|/2).
  - D6a confirms E_f numerically.
- **Lemma 9.12 (fan lemma, via Hoffman).** τ ∩ σ is a face of σ, and a proper one since x ∉ τ, so it lies in L_σ.
  Applying Hoffman's bound to the homogeneous system gives dist(x, L_σ) ≤ dist(x, τ ∩ σ) ≤ C‖M₁‖dist(x, τ) for x ∈ σ.
  The edge cases also work: when x = 0 every cone contains x; when dim σ = 0, L_σ = ∅ but then x = 0. Correct.
- **Corollary G.3** (the fan argument).
  - Every cone meeting B(p′, r_p) contains p′ (Lemma 9.12).
  - (τ − p′) ∩ B(0, r_p) = T_τ ∩ B(0, r_p) by the exit-face argument: the exit face {(My)_i = 0} ∩ τ is a cone of ℱ
    that meets the ball but misses p′.
  - Hence P_j − p′ = P_j^p locally.
  - For q ∈ Σ_j ∖ Σ_{j+1}: dim σ_{q′} = d − 1 − j and L_σ = P_{j+1}.
  - The claim 4t ≤ c_ℱ dist(q′, P_{j+1}) holds in both sub-cases. When P^p_{j+1} = ∅, dist ≥ r_p − ρ_p ≥ R_p/2. When it
    is non-empty, the nearest point y′ either lies in the ball, or |q′ − y′| ≥ r_p − ρ_p ≥ |q′ − p′| and 0 ∈ P^p_{j+1}.
  - g_q is homogeneous on B(0,4t), so E_{f_q} = E_{φ_q} and η ≤ 4ω(4t) ≤ η̄(t/s).
  - Correct.
- **Corollary G.4** (constants; hostile fix G.4-i).
  - C_ψ = π(‖ψ‖_∞ + 2‖ψ′‖_∞) and ω_ϱ(δ) = C_ψδ/ϱ + ω₀(πδ/ϱ) are justified by |∇g(y′) − ∇g(z′)| ≤ (‖ψ‖ + 2‖ψ′‖)α + ω₀(α)
    together with |y′ − z′| ≥ (ϱ/2) sin α ≥ ϱα/π.
  - Face estimate: 4ω_ϱ(4t). Edge estimate: the one-sided gradients share the radial component ψ(θ_i), so ℓ is
    continuous and homogeneous, r is ω_ϱ(4t)-Lipschitz, and η ≤ 8ω_ϱ(4t).
  - η̄(u) = 8[4C_ψ√(1+L²)u + ω₀(4π√(1+L²)u)] with the three conditions on c₂, and ω_ϱ(4t) ≤ η̄(t/s)/8 when
    ϱ ≥ s/√(1+L²).
  - Cases (i)–(iii) hold. In (ii), ρ_p = c_Δ|p′|/(4√(1+L²)) ≤ |p′|/8, and the paper's "≤ |p′|/4" is true but weaker.
    The other rays are at distance ≥ 2c_Δ|p′| − ρ_p. In (iii), dist(q′, P) ≥ (3/2)R_p.
  - k = 1 (a single ray, one sector of angle 2π, c_Δ = ½) also works.
  - Correct. D5 confirms the modulus, edge and face estimates numerically.
- **Remark 9.13.**
  - The cone statements are correct.
    - G.3: a C¹ function that is positively homogeneous near 0 is linear. The "not in finitely many hyperplanes" claim
      holds.
    - G.4: the spine is {0}, because a line in V_T would force g to be linear on each sector, and τ_T ↛ 0 on a ray where
      ψ′ jumps.
    - G.2: Ω coincides with no cone near 0. Otherwise ϑ(λr) − ϑ(r) would be a period of ψ for all small r, forcing ϑ
      to be constant near 0 when ψ is nonconstant.
  - The reading of [ZZ, Definition 1.1] as "the boundary lies above a hyperplane through that point up to o(|y′|)" is
    correct as a necessary condition. However, it omits that the modulus ω is the same at all points.
  - Without uniformity, the remark covers only reentrant edges (G.3) and reentrant corners (G.4). It does not justify
    the claim, in the sentence after Theorem G, that nonconvex profiles in general escape [ZZ]. Examples it misses:
    smooth nonconvex ψ in G.2, or a concave side in G.4. That claim is true, but the reason is uniformity. By scaling,
    at q with |q′| = ϱ the deviation below the tangent plane at scale ϱ/2 is a fixed positive multiple of ϱ wherever
    the profile is strictly concave, so no modulus with ω(0+) = 0 works near the vertex. For G.2 this holds up to the
    twist error o(1). More generally, uniform quasiconvexity passes to the blow-ups at 0 with ω ≡ 0, and these must
    then be convex; see R2.
  - This is required fix **R2**.
- **Remark G.5** is explicitly labelled "[sketch]" and says "we expect, but have not proved". This is adequate.

**C.8 Remark 10.1 (hostile only).**
- The formula E_g = β|y′|ψ′(θ − β log|y′|) follows from g_r = ψ − βψ′. D6b confirms it numerically.
- Hence E_g ≤ b_β|y′| with b_β = max(βψ′)₊, the correct one-sided constant.
- If b_β ≤ 1/32, Theorem E(c) applies at every ρ ≤ R/32 (17ρ < R, h = 0 on ∂Ω ∩ B(0,17ρ)).
- For 0 < r ≤ R/16, take k with 2^k r ∈ (R/32, R/16]. Then 2^k ≤ R/(16r) and every intermediate scale 2^j r with j < k
  is at most R/32. This gives N_h(0,r) ≤ A(R/(16r))^{log₂(1+15.96 b_β)}.
- ψ′ has mean zero, so b_β > 0 unless β = 0 or ψ is constant. The remark therefore correctly says that it does not
  answer Problem 3. Correct.
- **Labelling.** In `STATUS.md` it is labelled as resting on the hostile audit only: flagged item 1, "rests only on the
  hostile audit's observation O2, which is not in the coordinator's verified list". In the paper it is a remark in §10,
  not among the results of §1.3 or the abstract.
- The words "hostile only" do not appear in the STATUS results list (optional O8).

**C: all new results are correct.** No mathematical error in Theorems E, F, G, Corollary F.1, Lemmas 9.6, 9.7, 9.9,
9.11 and 9.12, or Corollaries G.2–G.4. Two statements about scope and logic need fixes: R1 (abstract and §1.1, which
describe how Theorem G depends on Theorem F) and R2 (Remark 9.13 and the sentence after Theorem G).

## D. Own numerical spot checks

**Setup.**
- Script `code_audit2_v2/spot_checks_v2.py` (md5 30f3afe438abae92101be7145e80a383); output
  `spot_checks_v2_output.txt` (md5 3e0ced3a8b3d0c8fed5e99a248681582).
- Run with Python 3.12.3 and numpy, single-threaded at nice 10, under `timeout 600`. The run took about 8 minutes.
- A failure is reported only if a proven inequality is violated.
- **Bug in my first run.** It reported a violation of the G.4 modulus check, which was a bug in my test: points clipped
  exactly onto a sector edge got a floating-point angle on the wrong branch. After fixing the angle mapping, the check
  passes. The edge and face estimates were unaffected, since they choose the branch correctly.

**D1. Lemmas 9.6–9.7 on random nonconvex perturbed cones** (Euler defect up to the vertex).
- **Dimensions:** d = 3 and d = 4.
- **Cones T = {y_d > g(y′)}, L from 0.6 to 7.0:**
  - random smooth homogeneous g, nonconvex, with a midpoint-convexity violation found in each case;
  - nonconvex piecewise linear g = max(min(ℓ₁, ℓ₂), min(ℓ₃, ℓ₄)), which has reentrant edges;
  - the complement of a circular cone, with a tilt;
  - a reentrant edge −k|y₁| plus a linear term.
- **Perturbations φ = Θ − id with Lip φ ≤ β:**
  - smooth Fourier sums with frequencies up to 10³;
  - log-periodic maps (R(log|Y|) − I)Y + b|Y| sin(k log|Y| + c)u, where R is a rotation. These have structure at every
    scale down to the vertex.
  - piecewise linear zigzags, including kinks through the vertex;
  - mixtures of the above.
- **Perturbation sizes:** β = β₀(L) (Theorem F), and β₁ = 1/64, 0.2 and 0.5.
- **Method:** 6000 points per case, with |Y′| log-uniform in [10⁻⁷, 10]. F = B∘A⁻¹ is computed by fixed-point iteration
  for A(y′) = Y′, and ∇F from ∇F^T = ∇B^T DA⁻¹.
- **Results:** 192 cases, 0 failures.
  - max |E_F|/(β|Y′|) ≤ 0.304·C(L,β) in every case.
  - For β₁ ≤ 1/64 it is ≤ 0.292·(8320/3969)(1+L²).
  - **Uniformity up to the vertex:** for the log-periodic perturbations, the maximum over |Y′| < 10⁻⁵ alone reaches
    0.2985·C. So the defect does not decay at the vertex, and the bound holds there.
  - max |∇F|/Λ = 0.9988 ≤ 1 (Lemma 9.6).
  - The orientation Θ(T) = {Y_d > F(Y′)} was tested at 500 points per case, with 0 failures.

**D2. The identity E_F = (−∇F, 1)·w(y′).** It holds to 4·10⁻¹⁰ relative to β|Y′|. Central finite differences of F
reproduce E_F to a median relative error of 4·10⁻⁸ in all smooth cases.

**D3. Star-shapedness about the shifted centre** (Lemma 9.3, as used in Theorem E).
- **Centre and radius:** x₁ = aρe_d with a = 1.001a_θ, and σ = min(0.9999aρ/θ, 3.999ρ). This is always above (4−a)ρ.
- **Two choices of θ:**
  - the proven θ = (8320/3969)(1+L²)β ≈ 0.0308 at β = β₀(L), giving a ≈ 0.1197;
  - 1.1 times the observed supremum of E_F/|Y′|, giving a much smaller a and a larger σ.
- **Scales:** ρ = 1, 10⁻³ and 10⁻⁶.
- **Coverage:** 96 configurations in d = 3, 4, with logper and mixed perturbations; 13.26 million points on segments
  from x₁ to random points of {y ∈ B(x₁,σ) : y_d > F(y′)}, biased towards the graph.
- **Result:** 0 points below the graph.

**D4. Lemma 9.11** (brute force over a fine sampling of Σ, 40 random unions of sectors and rays, random L-Lipschitz f,
200 points each). The maximum of (distance − grid error)/(√(1+L²) dist(w′, P)) is 0.893 ≤ 1.

**D5. Corollary G.4.** I used 30 random curvilinear polygons with k = 1–6 sides and a piecewise quadratic ψ whose
derivative jumps at the corners, so ω₀(u) = ‖ψ″‖u.
- The ratio |∇g(y′) − ∇g(z′)|/ω_ϱ(|y′−z′|) on closed sectors, with |y′|,|z′| ≥ ϱ/2 and angular distance ≤ π/2, is at
  most 0.330.
- Edge estimate: |E_{g_q}|/(2ω_ϱ(4t)|w′|) ≤ 0.042, with q′ on a ray and 4t ≤ c_Δϱ.
- Face estimate: |E_{g_q}|/(ω_ϱ(4t)|w′|) ≤ 0.082, with 4t ≤ dist(q′, P)/2.

**D6. Closed forms, by finite differences.**
- E_f = r²ϑ′(r)ψ′(θ − ϑ(r)) for a Dini twist ϑ(r) = K/(1 + log²(1/r)) (Corollary G.2): maximum error 7·10⁻¹⁰·r.
- E_g = βrψ′(θ − β log r) (Remark 10.1): maximum error 1.6·10⁻⁹·r.

**D: PASS.** No counterexample to any stated inequality. The constant in Lemma 9.7 is not sharp: the observed maximum
is about 30% of C.

## E. Consistency with version 1

I compared version 1 (commit 0982f6da, `main.tex` md5 9800061bec7e0d5c7fbe40650ff6d6fa, as in STATUS) with version 2,
using a word-level summary of the changes (`code_audit2_v2/v1v2_hunks.py`, output in `v1v2_hunks_output.txt`) and the
`.aux` file.

- **Numbering.**
  - All version-1 numbers in §§1–8 are unchanged: Definition 1.1, (1.2), Theorems A and C, Corollary B, Proposition D,
    Lemmas 2.1–2.6, Proposition 3.1, Corollary 3.2, 4.1–4.9, 5.1–5.3, 6.1–6.3, (7.1), 8.1 and 8.2.
  - Problems 1–4 keep their numbers.
  - Version-1 §9 is now §10, retitled "Open problems".
  - The new items are exactly those in the STATUS numbering map.
- **Cross-references.**
  - Nothing is undefined.
  - Each new reference points to the intended item: Lemma 2.1 continuity, 2.2 localization, 2.3 change of centre, 2.4 sup
    bound; Proposition 3.1 vertex monotonicity; Lemma 4.1 star-shapedness; Lemma 4.2 KN; Proposition 4.3 one-scale lemma;
    Theorem 6.3 polyhedral case.
  - Remark G.5 [sketch] is referenced nowhere, so nothing depends on it.
- **§10.**
  - Problem 2 is stated verbatim as in version 1, headed "answered by Theorem F". The paragraph after it gives C = 34(1+L²)
    and β₀ = 1/(68(1+L²)), and says that L bounds the Lipschitz constants and that compactness is not needed (optional
    O4).
  - The version-1 sentence that the proof of Proposition 4.3 "may extend" has been replaced.
  - Problems 1, 3 and 4 remain open and are stated as open. Remark 10.1 says that it does not answer Problem 3.
  - The constraints paragraph adds Theorem G correctly: if S(h) = ∞, then the point p given by Lemma 2.2 cannot have a
    ball B(p,R_p) in which Ω is stratified uniformly Dini-conical, because Theorem G(a) would give a local bound there.
- **Abstract.**
  - The version-1 sentence posing the conical problem was removed.
  - The new Theorem F sentence is accurate: β ≤ 1/(68(1+L²)), the factor 1 + 34(1+L²)β, and constants independent of d.
  - The "key estimate … uniform up to the vertex" sentence is accurate.
  - The next sentence ("As a consequence, …") misstates the logical dependence (R1).
  - Length: 376 words, against 260 in version 1 (optional O5).
- **Introduction.**
  - §1.1, last paragraph: "use it to treat" has the same problem as the abstract (R1).
  - §1.3: the statements of E, F, F.1 and G agree with the proofs in §9. "Theorem E is known in substance" is stated
    plainly.
  - §1.4: method and credit are accurate, apart from optional O3.
  - §1.5: the new scope sentences are correct. Theorem G needs a Dini-small Euler defect, and for C¹ boundaries Theorem E
    gives only growth bounds.
  - §1.6: updated correctly.
- **Credits** agree with section B. No result is claimed beyond what is proved, except the wording addressed by R1 and
  the precision points O1 and O4.

**E: PASS WITH FIXES** (R1; optional O1, O4, O5).

## F. Name scan

**Scope.** I searched case-insensitively for about 45 company, product and software names, and for e-mail addresses
with a regular expression, in:
- `main.tex` and the text of `main.pdf`;
- `code/` (4 files);
- `STATUS.md`;
- this report and every file in `code_audit2_v2/`.

**Paper (`main.tex` and PDF).**
- The only line that names software tools is the acknowledgment line (`main.tex` l. 864, p. 22). It is identical to
  version 1's line, and I do not repeat its names here.
- The other hits are the publisher field of the two cited monographs [GT] and [Po], which is standard bibliographic data
  unchanged since version 1 and not a mention of software, and false positives inside the word "Mathematical".
- Remarks 4.4 and 9.8(ii) name only script paths in `code/`.
- No e-mail addresses.
- Author line: "Curated by Paata Ivanisvili" in `\author` and in `pdfauthor`. Correct.

**`code/` and `STATUS.md`.**
- `code/`: only the interpreter line of the scripts.
- `STATUS.md`: the same publisher in two reference notes, and the interpreter name in the reproducibility section.
- No e-mail addresses.

**My files.**
- No company names and no e-mail addresses.
- The scripts and section A name only the interpreter and the numerical library.
- The HTTP User-Agent in `bib_check_v2.py` contains the placeholder "mailto:none", which is not an address.

**F: PASS.**

## G. `STATUS.md` "Version 2", item by item

1. **Files.**
   - Title, author line and acknowledgment are unchanged. Correct.
   - 22 pp. and both md5 values are correct.
   - Build claims (four passes, clean log, metadata) are correct (A).
   - Script and output md5 values are correct.
   - The listed checks agree with my hand computations (C.2–C.6): grid maximum of (κ(a)−1)/a = 3.7955, below my proof
     bound 3.985 < 3.99; 8320/3969; discriminant −115196; c_F < 33.46; 8320/(3969·68) < 1/32; β(1+Λ) < 0.02;
     c_F/log 2 < 48.3; 3.99/log 2 < 5.76; Lemma 9.9 geometry; Theorem G bookkeeping.
   - "No proof depends on it" is correct, and the version-1 files in `code/` are unchanged (A).
2. **Status line** "awaiting two independent paper audits": correct at the time of the audit.
3. **New results and sources.**
   - The md5 values of `constructor_B.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md` match.
   - The coordinator's second-pass verdict in `AUDIT.md` is as quoted: VERIFIED for F, F.1, G and G.2–G.4; N099 stays
     PARTIAL.
   - The summaries of Theorem F, Corollary F.1 and Theorem G match the paper.
   - "Problem 2 is answered positively, with C = 34(1+L²)" is correct for families with a common Lipschitz bound
     (optional O4).
   - The credits, the "known in substance" list, the sketch label of Remark G.5, the "still open" list and the list of
     updated text all match the paper and the version-1 to version-2 diff.
4. **Fixes applied 1–7.**
   - Items 1–3 ("not applicable as worded"): the omitted claims are absent.
   - Item 4 (G.4-i): the three conditions on c₂ are present.
   - Item 5 (S-i): d ≥ 3, "φ not linear" and "nonconvex profiles" are present, but see R2.
   - Item 6: "L ≥ 0" is present in Theorem F, Corollary F.1 and Lemma 9.9.
   - Item 7: Corollary 9.5 is credited as known in substance.

   All are present.
5. **Writer's deviations.**
   - The notation changes are consistent throughout.
   - Nested stratifications are harmless: all examples are nested, and the proof only needs Σ₀ to be the union of the
     sets Σ_j ∖ Σ_{j+1} together with the covering by M_{j+1}.
   - Corollary F.1 is stated for r ≤ ρ₀/2. Correct.
6. **Numbering map:** correct, checked against the `.aux` file. The source correspondence table agrees with the sources
   where I checked it: F′ → E, Lemma K → 9.9, B.1 → 9.6, B.2 → 9.7, O2 → Remark 10.1.
7. **Flagged items.**
   1. Remark 10.1 is correct (C.8). It is labelled hostile-only in substance, and I suggest the explicit words (O8).
   2. The writer's arguments are all correct (C.5–C.7), apart from the reading of [ZZ, Definition 1.1] in Remark 9.13
      (R2).
   3. Citations: I confirmed the [ZZ] and [FF] numbers against the sources (B.3). I checked [Ho] against the paper itself,
      which goes beyond the DOI record, and it is correct (B.2).
   4. The blind reconstruction's constants are recorded for information only and are not used in the paper. Correct.
   5. Length (optional O5).
   6. Remark 9.8(ii) mentions only the script path, as Remark 4.4 does. Acceptable.

**G: PASS** (optional O8).

## H. Required fixes and optional suggestions

### Required

**R1. Abstract (`main.tex` l. 52) and §1.1, last paragraph (l. 74): Theorem G is described as a consequence of
Theorem F.**

The proofs of Theorem G (Corollary 9.5, Lemma 9.9, Lemmas 2.1–2.3) and of Remark G.1 and Corollaries G.2–G.4 (Lemmas
9.1, 9.11, 9.12) use neither Theorem F nor Lemmas 9.6–9.7. Only the unproved sketch G.5 mentions them. Theorem G rests on
the Euler-defect criterion, Theorem E, which the paper itself calls known in substance, iterated and combined with
compactness. The two sentences should say so.

- l. 52, old: "As a consequence, the doubling index is bounded for stratified domains that are Dini-close in this sense,
  at every point of every stratum, to domains that are star-shaped with respect to nearby interior points;"
- l. 52, new: "Iterating the one-sided Euler defect criterion behind this inequality, we show that the doubling index is
  bounded for stratified domains that are Dini-close in this sense, at every point of every stratum, to domains that are
  star-shaped with respect to nearby interior points;"
- l. 74, old: "We then prove a conical almost monotonicity inequality for bi-Lipschitz perturbations of cones
  (Theorem~\ref{thm:F}) and use it to treat stratified domains that are Dini-close, at every point of every stratum, to
  domains that are star-shaped with respect to nearby interior points (Theorem~\ref{thm:G})."
- l. 74, new: "We then prove a conical almost monotonicity inequality for bi-Lipschitz perturbations of cones
  (Theorem~\ref{thm:F}), and, by iterating the one-sided Euler defect criterion on which it rests
  (Theorem~\ref{thm:E}), we treat stratified domains that are Dini-close, at every point of every stratum, to domains
  that are star-shaped with respect to nearby interior points (Theorem~\ref{thm:G})."

If the writer also adds the remark of O1, a sentence linking Theorem G to Lemma 9.7 becomes correct for the β-version of
the hypothesis. The new wording above is needed in either case, because the examples G.2–G.4 are verified directly
through η.

**R2. Remark 9.13 (`main.tex` l. 818): the reading of [ZZ, Definition 1.1] omits the uniformity of the modulus.**

[ZZ, Definition 1.1] requires φ(x′) ≥ −|x′|ω(|x′|) with one modulus ω and one radius r₀ for all boundary points (source
checked). The remark's "up to o(|y′|)" reads as a pointwise condition. As written, it justifies the exclusion only at
reentrant edges (G.3) and reentrant corners (G.4). The sentence after Theorem G (l. 206) excludes the
quasiconvex-domain results "for nonconvex profiles" in general, "under the qualifications stated in Remark 9.13". For
G.2 with a smooth nonconvex ψ, or G.4 with a concave side and convex corners, the pointwise condition can hold at every
point. The exclusion is still true, but only because ω must be uniform: uniform quasiconvexity passes to the blow-up limits at
the vertex with ω ≡ 0, and these limits must then be convex.

- Old: "The results for convex domains \cite{AEK} and quasiconvex domains \cite{ZZ} apply only if, at each boundary
  point, the boundary lies above a hyperplane through that point up to $o(|y'|)$ \cite[Definition~1.1]{ZZ}; this fails
  at points of a reentrant edge, for instance for $g(y')=-|y_1|$ in Corollary~\ref{cor:polypert}, or at a reentrant
  corner in Corollary~\ref{cor:curvi}. For convex profiles these results may apply."
- New: "The results for convex domains \cite{AEK} and quasiconvex domains \cite{ZZ} apply only if, at each boundary
  point, the boundary lies above a hyperplane through that point up to $|y'|\,\omega(|y'|)$, where $\omega(0+)=0$ and
  $\omega$ does not depend on the point \cite[Definition~1.1]{ZZ}. This fails at points of a reentrant edge, for
  instance for $g(y')=-|y_1|$ in Corollary~\ref{cor:polypert}, and at a reentrant corner in Corollary~\ref{cor:curvi}.
  Since $\omega$ does not depend on the point, the condition passes, with $\omega\equiv0$, to the blow-up limits of
  $\Omega$ at $0$. Every boundary point of these limits other than the vertex then has a local supporting hyperplane,
  so the limits are convex. Hence the condition fails whenever the profile is not convex, for instance if
  $\psi+\psi''<0$ somewhere in Corollary~\ref{cor:twist}. For convex profiles these results may apply."

  Justification of the new sentence:
  - For the cones of G.3 (blow-up g + ∇φ(0)·y′) and G.4 (the cone itself), and for G.2 along subsequences with
    ϑ(λ) → ϑ* mod 2π (blow-up {y₃ > |y′|ψ(θ − ϑ*)}), rescaling by λ → 0 turns the modulus ω(·) into ω(λ·) → 0.
  - The hyperplanes through the rescaled points converge along subsequences, so every boundary point other than the
    vertex of the limit has an exact local supporting hyperplane.
  - A Lipschitz function with a local affine minorant touching it at every point of a segment is convex there, by the
    open-closed argument at a maximum of u − chord. So the limiting g is convex on every line avoiding 0, and hence
    convex.

### Optional

- **O1 (after Corollary F.1, or at the start of §9.7): link β to η.** Lemmas 9.6 and 9.7 give the following. If
  β^L_Ω(q,t) < 1/(64√(1+L²)), the frame of T translated to q is admissible, and η_Ω(q,t) ≤ 4·(8320/3969)(1+L²)
  β^L_Ω(q,t) < 8.39(1+L²)β^L_Ω(q,t). Hence (1.5) holds whenever β^L_Ω(q,t) ≤ β̄(t/s_j(q)) with β̄ nondecreasing, Dini and
  ≤ 1/(69.2(1+L²)). One sentence stating this would make two existing sentences literally applicable in the β-setting of
  Corollary F.1: l. 197 ("The last theorem gives uniformity over p for stratified domains") and l. 837 ("Theorem G
  supplies uniformity in p for stratified domains").
- **O2 (Corollary G.4(ii)):** ρ_p = c_Δ|p′|/(4√(1+L²)) ≤ |p′|/8. The stated "≤ |p′|/4" is true but weaker.
- **O3 (§1.4, l. 217):** "their proofs use the quasiconvexity of the domain at the base point only through the inequality
  [ZZ, (3.16)]". In [ZZ], (3.16) is derived "by the definition of quasiconvexity centered at x₀", a nearby boundary
  point. Suggested wording: "and, at a given base point, their proofs use the quasiconvexity of the domain only through
  the inequality [ZZ, (3.16)] at nearby boundary points".
- **O4 (§10, l. 831 and the heading of Problem 2):** "answered by Theorem F" holds for families with a common bound L on
  the Lipschitz constants, which includes the example in Problem 2. A family that is compact in the uniform topology need
  not have such a bound: for example, g_n(y′) = n⁻¹|y′| sin(n²θ) together with g = 0. Suggested wording for l. 831:
  "The following problem is answered by Theorem~\ref{thm:F} for families whose Lipschitz constants are bounded by a
  common $L$, as in its example; we state it in its original form."
- **O5 (abstract):** 376 words. Consider trimming, for instance by condensing the sentence on the proof of Theorem A and
  the final "We also record …" sentence.
- **O6 (proof of Theorem G, Case 2):** add that Lemma 9.9 also covers c₂s < r ≤ 2s directly. This range is currently
  implicit between (9.10) and the change-of-centre step.
- **O7 (l. 125):** "so $\eta_D(p,t)\ge0$" could become "and letting $\delta\to0$ gives $\eta_D(p,t)\ge0$".
- **O8 (`STATUS.md`):**
  - add the explicit label "hostile only" to Remark 10.1 in the results list, as version 1 does for such items;
  - record the md5 of `targets/boundary-doubling-lipschitz/AUDIT.md`, currently 28fbfe078bdaf442100427a8885ee531;
  - record this audit's verdict.
- **O9 (cosmetic):** lettered labels (Remark G.1, Corollaries G.2–G.4, Remark G.5) are interleaved with numbered ones
  (Lemmas 9.11 and 9.12, Remark 9.13) in §9.7. This is acceptable, but a sentence in §9.7 saying that the lettered items
  continue the numbering of Theorem G would help readers.

## Verdict

**PASS WITH FIXES — 2 required fixes (R1, R2).** No main result is false.

- **Theorem F** answers version 1's Problem 2 for uniformly Lipschitz families of cones. Its key estimate, the one-sided
  Euler defect bound for perturbed cones up to the vertex, is correct with the stated constants, and so are Corollary
  F.1 and Theorem G with its examples.
- **R1** corrects how the abstract and §1.1 describe the dependence of Theorem G on Theorem F.
- **R2** makes Remark 9.13 support the scope claim made after Theorem G.
- Both fixes are wording changes and need no new mathematics.

## Confirmation round (version 2, revision 1)

**Verdict: PASS.**

Checked on 2026-12-09:
- Revision 1, commit 768c7c96: `main.tex` md5 e1ffcea020c515360c462c42a796fa00 and `main.pdf` md5
  c3157a38172092712c46212567e50904, as stated in the brief, in `REVISIONS.md` and in `STATUS.md`; 22 pp. The base is
  version 2 as audited above (commit b7df0563).
- Read: `REVISIONS.md`, section "Version 2, revision 1"; the diff `git diff b7df0563 768c7c96` of `main.tex` (10 changed
  lines, 915 lines before and after) and of `STATUS.md`, both as text files. I read nothing of the other audit beyond what
  `REVISIONS.md` quotes.

### 1. Required fixes R1 and R2
- **R1 (abstract, l. 52; §1.1, l. 74): applied correctly**, with my texts verbatim.
  - The abstract now says "Iterating the one-sided Euler defect criterion behind this inequality, we show that …", and
    §1.1 says "… (Theorem F), and, by iterating the one-sided Euler defect criterion on which it rests (Theorem E), we
    treat stratified domains …".
  - Both descriptions are accurate. The proof of Theorem F rests on Theorem E(c). The proofs of Lemma 9.9, Theorem G,
    Remark G.1 and Corollaries G.2–G.4 (l. 716–820) cite Corollary 9.5, the iteration of Theorem E, and never cite
    Theorem F or Lemmas 9.6–9.7. I rechecked this on revision 1: after §9.3, Lemmas 9.6–9.7 are cited only in the sketch
    Remark G.5, which neither the abstract nor §1.1 mentions.
- **R2 (Remark 9.13, l. 818): applied correctly**, with my text verbatim. I re-derived the argument:
  - the blow-ups of Ω at 0 exist (for Corollary G.2, the limit ϑ₀ of the twist exists by the Dini condition);
  - a modulus that does not depend on the point passes to the blow-ups with ω ≡ 0, which gives a local supporting
    half-space at every boundary point other than the vertex. It cannot be vertical, so the profile has a local affine
    minorant at every point;
  - a function with a local affine minorant at every point of an interval is convex there, and |y′|ψ(θ) is convex exactly
    when ψ + ψ″ ≥ 0, since its Hessian is ((ψ + ψ″)/r) e_θ ⊗ e_θ.

  The scope sentence after Theorem G (l. 206) is now supported.

### 2. Other changes
I checked each change against the version-2 text and my own derivation. None introduces an error or an overclaim.
- **l. 197 (the other audit's R1).** The clause "… the maps Θ_j need not converge to a linear map, so Ω need not have a
  tangent cone at p" is removed, and the sentence now reads "The cones T_j and the maps Θ_j may vary with j." I had not
  flagged this clause. It was false under the hypotheses of Corollary F.1; take p = 0:
  - |Θ_j(y) − y| ≤ β_j|y| with β_j → 0, so Θ_j → id locally uniformly;
  - both representations describe Ω on B(0, 2^{−j}), so the sections T_j ∩ S^{d−1} and T_{j+1} ∩ S^{d−1} are within
    O(β_j + β_{j+1}) of each other in Hausdorff distance. Since Σβ_j < ∞, the cones T_j converge, and the blow-ups of Ω
    at p converge to the limit cone.

  The new sentence makes no claim.
- **Abstract, l. 52 (the other audit's O3 and my O5, in part).** The sentence on the proof of Theorem A is deleted, and
  every result is still named. The abstract now has 343 words by my count (376 in version 2); the reviser's 344 counts
  whitespace-separated tokens of the source.
- **l. 126 (my O7, verbatim).** "… letting δ → 0 gives η_D(p,t) ≥ 0" is correct.
- **l. 217 (my O3, in the other audit's wording).** The new text says the proofs "use the quasiconvexity of the domain,
  centred at the boundary points near the base point, only through the inequality [ZZ, (3.16)]". This has the same
  content as my O3 and is correct.
- **l. 636 (the other audit's O2).** "|F_n(w′) − z_d| ≤ Λδ" replaces "<". This is correct, since the strict form fails
  when Λ = 0, and the connectedness step needs only Λδ < 2(Λ + 1)δ.
- **l. 744 (my O6).** "In particular N_h(q,r) ≤ Ψ_j for c₂s < r ≤ 2s" is correct, since Lemma 9.9 and (9.10) cover
  (c₂s, 2s] ⊂ [c₂s/2, 2s]. As Λ_η ≥ 1, the final bound M_j ≤ max{M_{j+1}, Λ_η Ψ_j} is unchanged.
- **l. 753 (my O9).** The new sentence on the numbering is accurate: G.1–G.5 are Remark G.1, Corollaries G.2–G.4 and
  Remark G.5, and Lemmas 9.11 and 9.12 and Remark 9.13 are numbered within §9.
- **l. 831 (my O4, verbatim).** Correct. The heading of Problem 2 still says "answered by Theorem F", but the qualifying
  sentence now directly precedes it, which is acceptable.
- **`STATUS.md`.** Accurate, with no overclaim. I checked:
  - the md5 values;
  - my O8 items: the label "hostile only" on Remark 10.1, the md5 of `AUDIT.md`, and the verdicts of both audits;
  - the dependence bullet for Theorem G. It lists the direct citations; Lemma 2.4 enters only through the proof of
    Lemma 9.9;
  - the §9 page range "pp. 14–21". Remark G.5 prints on p. 21 in both revisions. In version 2 its label recorded p. 20
    only because the label falls before the page break.
- **Nothing else changed.** No statement of a theorem, proposition, lemma, corollary or problem changed. All 79 labels
  keep their numbers (I compared `main.aux` with that of my version-2 build), and only the label page of Remark G.5 moves,
  from 20 to 21. The suggestions not adopted were optional, and the reasons given are acceptable.

### 3. Build, metadata and code
- **Fresh build.** Revision 1 was built in `/tmp` with four pdflatex passes, each with exit code 0. The log has no
  undefined or multiply defined references or citations, no LaTeX warnings and no underfull boxes, and `main.out` is
  stable.
- **One overfull box,** on p. 1: `Overfull \vbox (3.21811pt too high) has occurred while \output is active`. It is new in
  revision 1 and is disclosed in `REVISIONS.md` and `STATUS.md`. I measured p. 1 at 300 dpi against version 2:
  - the first-page footnotes sit about 3.1pt lower, and the page number does not move;
  - the clearance between the last footnote line and the page number is about 2.6pt, against about 5.8pt in version 2.

  Nothing overlaps and nothing is visible at reading size, so I treat the box as cosmetic and not blocking.
- **PDF.** The fresh PDF is identical to the committed `main.pdf` after masking /CreationDate, /ModDate and /ID (545820
  bytes each). It has 22 pages, letter size. Its metadata show the title and the author "Curated by Paata Ivanisvili";
  Subject, Keywords, Creator and Producer are empty. The text contains no "??".
- **Author line and acknowledgment.** `pdfauthor` (l. 5) and `\author` (l. 47) are unchanged. The acknowledgment line
  (l. 864) is unchanged and is still the only mention of software tools. The name scan gives the same hits as for
  version 2: the acknowledgment line and two publisher names in the bibliography. There are no e-mail addresses.
- **`code/`.** Unchanged since version 2. I reran both scripts on copies in `/tmp` (Python 3.12.3, `nice -n 10`), and
  both outputs are byte-identical to the stored ones (md5 7f9aff7989f2554a7d965c3684b2569b and
  6ecc950a8234b7c62d496f73fbb2f0b4).

### Verdict
**PASS.**
- R1 and R2 are applied with my exact texts and are correct.
- The other changes, including the other audit's required fix at l. 197, are correct and add no claim.
- The build is reproducible. Its only log item is the disclosed 3.2pt overfull box on p. 1, which is cosmetic.
