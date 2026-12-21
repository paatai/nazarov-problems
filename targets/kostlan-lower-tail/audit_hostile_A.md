# Hostile audit A — kostlan-lower-tail (N095(b)), Constructor A

Curated by Paata Ivanisvili.

Audited version: `constructor_A.md`, md5 `317702ad7f0a316f333cdd450516d71b`, 668 lines (md5 re-checked at the end of the audit), and
`code_A/` (check_truncation.py, check_derivative.py and their outputs). Protocol: `targets/ROLES.md` (hostile auditor). I did not open
`blind_statements_A.md` or `blind_reconstruction_A.md`. Executable checks are in `code_audit_A/` (run with `OMP_NUM_THREADS=1 nice -n 10`).

Timestamps (from `TZ=America/Los_Angeles date`): started Mon Dec 21 01:36 AM PST 2026; saves at 01:38, 01:59 and 02:12 AM PST; final
version 02:21 AM PST, after re-checking every number and quotation against the script outputs, the constructor text and the sources.

**Status of this file: COMPLETE.**

## TL;DR

- **No mathematical error found.** I checked every lemma line by line, every quantifier and every imported theorem against its
  hypotheses (all 11 focus items, §1–§4 below). Theorem A (§12) and Proposition B (§12′) are **VALID**. Every lemma is **VALID**.
- The only **required fixes** are in the report's credit, literature and numerics statements, not in the mathematics (fixes F1–F3, §6).
  - **F1, the main one:** a finite-range approximation of Kostlan's ensemble already exists. Muirhead–Wigman (arXiv:2406.09659,
    PTRF 2025), Proposition 3.5, gives one for m = 2, on compact subsets of the open positive orthant. The "new" claim for §6 must
    credit it and be narrowed.
  - **Optional wording clarifications:** O1–O4.
- **Novelty:** Theorem A for m ≥ 2 is new as far as I can tell. No source gives a lower tail for Kostlan component counts faster than
  BMR20's speed n^{m/(m+2)}, and recent papers (RV19, McAuley 2026) still describe the problem as open or only weakly solved.
  - The global exact white-noise representation on L²(ℂ^{m+1}, γ) with the eigenvector cut-off also appears new. It differs from
    the Muirhead–Wigman truncation of the monomial basis.
  - Proposition B is elementary (Pitt plus Esary–Proschan–Walkup). I found no explicit statement of it for Kostlan.
  - For m = 1 no novelty is claimed, and correctly so: it is a log-free form of Aguirre–Nguyen–Wang, Theorem 2.9.

## 0. Sources read
- `targets/ROLES.md`; `constructor_A.md` (all 668 lines); `code_A/*`.
- `paper/nodal-concentration-bf/main.tex` (the verified planar paper; Lemmas 2.1 `lem:wn`, 2.3 `lem:morrey`, 2.5 `lem:hoeffding`,
  2.6 `lem:convex`, 3.1 `lem:stab`, 3.2 `cor:count`, 4.1 `lem:fewbad`, 5.1 `prop:mean`, Proposition 1.2 `prop:optimal`).
- The N095 sheet (`problems/N095-.../problem.tex`), `targets/nodal-concentration-bf/AUDIT.md`, `targets/kostlan-variance/AUDIT.md`.
- Literature sources, downloaded to /tmp only:
  - arXiv sources of BMR20 (1811.08169 v1 and v3), RV19 (1711.05009 v3) and McAuley (2601.04002 v2);
  - the full texts of Muirhead–Wigman (2406.09659), NS16 (1507.02017) and Aguirre–Nguyen–Wang (2402.08773);
  - abstracts (arXiv API) of Diatta–Lerario (1812.10137), Lerario–Lundberg (1309.5661), Fyodorov–Lerario–Lundberg (1404.5349),
    Gayet–Welschinger (1303.3035), Beliaev–McAuley–Muirhead (2205.09085), BMW (1709.08961, Kostlan RSW), Ancona–Letendre
    (1911.12182) and Nguyen (2111.10875);
  - OpenAlex lists of the works citing BMR20 and RV19.

### Progress log (save 2, 01:59 AM PST; kept for the record)
- Lemmas 6.1–6.4, 7.1–7.4, 8.1–8.4, 9.1–9.6, 10.1–10.2 and 11.1–11.4, §12 and Proposition B were read line by line once; no mathematical
  error was found. Numerics completed by then: `check_eigvec.py` and `check_representation.py`.
- Literature finding (affects credit, not truth): Muirhead–Wigman, Proposition 3.5 (see F1).
- BMR20 numbering: the Kostlan lower-concentration result is Corollary 2.18 in arXiv **v3** and Corollary 2.19 in v1.

## 1. Section-by-section check

Notation as in the constructor. A "re-derived" step means I redid the computation independently; "numerics" refers to §2.

### §6 Representation and truncation (focus items 1 and 2)
- **Lemma 6.1 — VALID.**
  - The vectors z̄^α/√α! are orthonormal in L²(γ). Taking real parts keeps them orthonormal for the real inner product Re⟨·,·⟩, so the
    ξ_α = W(z̄^α/√α!) are i.i.d. N(0,1).
  - φ_x = Σ_{|α|=n}(n!/α!)^{1/2} x^α z̄^α/√α! has **real** coefficients. Since W is real-linear, f(x) = Σ(n!/α!)^{1/2} ξ_α x^α a.s.
  - Independent check: complex Wick gives E[Ū^nV^n] = n!(E ŪV)^n for U = x·z and V = y·z, so ⟨φ_x, φ_y⟩ = Re (x·y)^n = (x·y)^n.
  - Numerics: R1 checks the covariance identity by Monte Carlo (largest z-score 2.47 over all cases, m = 1, 2, 3), the multinomial
    expansion (relative error 4.5e−16) and the Gram matrix (largest entry error 0.007 at 2·10⁶ samples).
  - Real versus complex inner product: using Re⟨·,·⟩ is essential and correct. With the complex inner product W would not be a real
    isonormal process. Because the coefficients are real, nothing is lost.
- **Lemma 6.2 — VALID.**
  - For fixed z ∈ Ω₀, the x-derivatives of κ_x(z) = (n/r²)(1 − (x̂·ℓ(z))²) are bounded uniformly in z on annuli, because ℓ is a unit
    vector. The x-derivatives of φ_x(z) are ≤ C(1+|z|)^n, which lies in L²(γ).
  - Dominated convergence therefore gives x ↦ Ξ_x ∈ C^∞(ℝ^{m+1}∖{0}, H).
  - Kolmogorov–Chentsov in dimension m+1, plus the integral identity for derivatives, gives C³ versions with ∂^αW(Ξ) = W(∂^αΞ).
  - f = F_r + G_r everywhere a.s.: the identity holds at each point, hence on a countable dense set, hence everywhere by continuity.
  - Homogeneity and parity follow from Ξ_{tx} = t^nΞ_x and Ξ_{−x} = (−1)^nΞ_x.
  - The complement of Ω₀ lies in {|Re z| = |Im z|, Re z ⊥ Im z}. This is a proper real-algebraic set, so it is γ-null.
  - On Ω₀ the top eigenprojector ℓℓᵀ is real-analytic, so κ is Borel and its sign ambiguity is irrelevant.
- **Lemma 6.3 — VALID.**
  - supp Ψ_x ⊂ {κ_x < 4} = {δ(x, ℓ(z)) < θ₀}. Here sin is increasing on [0, π/2] and δ is the projective angle.
  - Z(E) = {δ(ℓ(z), E) ≤ θ₀} is relatively closed in Ω₀, hence Borel.
  - Disjointness of Z(E_a) and Z(E_b) when δ(E_a, E_b) > 2θ₀ follows from the triangle inequality for the projective metric, which is
    a metric on ℝP^m.
  - Kernels with disjoint z-supports are orthogonal in H. The generated Gaussian families are jointly Gaussian and pairwise
    uncorrelated, hence mutually independent.
  - Derivatives on E: E is the closure of its interior, so the C¹ data on E is determined by the values on E.
  - Numerics (R2): for δ/(2θ₀) = 1.01 and 1.2 the product χ(κ_x)χ(κ_y) is **exactly 0** on every sample. For δ/(2θ₀) = 0.99 it is
    not, so the range 2θ₀ is sharp.
  - Projective versus geodesic distance: Lemma 8.3(d) uses δ(C_j, C_k) = min(d(C_j, C_k), d(C_j, −C_k)), which is the right
    notion. 2θ₀ = 2 arcsin(2r/√n) ≤ 2πr/√n because arcsin x ≤ πx/2.
- **Lemma 6.4 — VALID.** M(Rz) = RM(z)Rᵀ, ℓ(Rz) = ±Rℓ(z), and φ_{Rx}(Rz) = φ_x(z). The map U: φ ↦ φ∘R^{−1} is a real-linear isometry
  of H, so W∘U is again isonormal.

### §7 Remainder bounds (focus items 3 and 4)
- **Lemma 7.1 — VALID.**
  - (a) The tilting density |w|^{2n}/n! depends only on w, so ζ keeps its law and stays independent of w, and |w|² ~ Gamma(n+1).
  - (b) Re-derived: |w| ≤ |ℓ·z| ≤ cos δ|w| + sin δ|ζ|, hence tan(δ/2) ≤ |ζ|/|w|, and sin δ ≤ 2 tan(δ/2).
  - Numerics: an adversarial search for the worst case (`check_eigvec.py`: 20000 random samples plus 60 Nelder–Mead restarts) gives
    sup sin δ/(2|ζ|/|w|) = 0.5117 (m = 1), 0.5131 (m = 2) and 0.5000 (m = 3, 5). The bound with constant 1 holds with room to spare.
    The constructor's sentence "never exceeded 0.50" is true only for its random samples (see F3).
  - (c) Re-derived the Chernoff bounds: e^{n/2}2^{−n−1} ≤ e^{−n/6} ≤ e^{−r²/16} when r² ≤ n, and E e^{Gamma(m)/2} = 2^m.
- **Lemma 7.2 — VALID.**
  - Re-derived the first two derivatives of q at x = c for a, b ⊥ c: ∂_a q = 2(c·ℓ)(a·ℓ) and
    ∂_a∂_b q = 2(a·ℓ)(b·ℓ) − 2(a·b)(c·ℓ)². Also |a·ℓ| ≤ sin θ.
  - Support: χ^{(j)}(κ_c) ≠ 0 with j ≥ 1 forces 1 ≤ κ_c ≤ 4, i.e. √n sin θ ≤ 2r. This gives |n^{−1/2}∂κ| ≤ 4/r,
    |n^{−1}∂²κ| ≤ 4/r² and |n^{−3/2}∂³κ| ≤ C₀/r² (in fact ≤ C₀n^{−1/2}/r²).
  - Faà di Bruno and Leibniz give |n^{−k/2}∂^kΦ_c| ≤ 2^kB|φ_c| Σ_j (√n|ζ|/|w|)^j 1{κ_c ≥ 1}, using that ω = 1 − χ(κ) and all its
    derivatives vanish on {κ_c < 1}.
  - Moments: E|w|^{−4j} = Π_{i<2j}(n−i)^{−1} ≤ (2/n)^{2j} for n ≥ 4j, so n ≥ 12 covers j ≤ 3. Cauchy–Schwarz with Lemma 7.1(c) then
    gives e^{−r²/32}.
  - **Numerics:** exact Taylor jets of orders 0–3 (no finite differences; `check_derivatives.py`, D1 and D2).
    - The sampler is validated against the exact full-kernel values: k!·n(n−1)⋯/n^k in the ambient form, and the kernel derivatives
      in chart form (exact, cross-checked with sympy).
    - Every jet coefficient of Φ vanishes on {κ_c < 1}, up to 2e−15.
    - V_k(Φ) is **uniform in n ∈ {12, 30, 300, 3000, 10⁵}** for m = 2, 3, 5. For m = 2, the range of max_{k≤3} V_k over these n is:
      1.2e2–2.5e2 at r = 1, 9.6e−3–4.4e−2 at r = 2, ≤ 2.6e−6 at r = 3 and ≤ 4e−32 (round-off level) at r = 4, in the ambient form of
      Lemma 7.2. In the chart form of Cor. 7.3 the ranges are 1.4e2–2.7e2, 1.4e−2–5.4e−2, ≤ 3.0e−6 and ≤ 1e−31. The values stop
      changing by n = 300.
    - The Ψ values are bounded uniformly in n (the largest is V₃ ≈ 288 at r = 1). These values agree with the constructor's own
      finite-difference numbers: V₁ ≈ 0.21 and V₂ ≈ 3.4 at r = 1, m = 2.
- **Corollary 7.3 — VALID.**
  - ϱ(u) = (1+|u|²/n)^{−n/2} has derivatives 1, 0, −δ_ij, 0 at 0, so ∂^β g^{c,O}(0) is a fixed integer combination of the
    n^{−|β′|/2}∂^{β′}g(c).
  - Example: ∂₁³ g^{c,O}(0) = n^{−3/2}∂³g(c) − 3n^{−1/2}∂g(c). That is "four terms ±" only when counted with multiplicity (O1).
  - (f, ∇f)^{c,O}(0) ~ N(0, I) re-derived from ∂_x∂_y (x·y)^n.
- **Lemma 7.4 — VALID.**
  - |x·z||y·z| = |α²P² − β²Q²| ≤ α²|P|² + β²|Q|² gives ∫|φ_x||φ_y| ≤ S_n = Σ_j a^j b^{n−j}.
  - Both cases re-derived. The case δ ≤ π/3 gives 2e^{−nδ²/π²}. The case δ > π/3 uses max_n (n+1)(3/4)^n e^{n/8} ≈ 2.66 ≤ 3.
  - **Exact check without Monte Carlo** (`check_lemma74_exact.py`). For even n there is a closed form,
    I_{2p} = Σ_k C(p,k)² a^{2k}b^{2p−2k}(2k)!(2p−2k)!/(2p)!, obtained by averaging over the uniform phase. It gives
    max I_n/S_n = 0.99992 ≤ 1 (tight as δ → 0) over even n ≤ 800 and δ ∈ (0, π/2]. Also max S_n/(3e^{−nδ²/(2π²)}) = 0.378 over
    n ≤ 10⁴.
  - The Monte Carlo ratio 1.003 seen in R5 is therefore sampling noise. The actual remainder covariance is ≤ 0.039 of the bound (R5).
  - Use in Borell–TIS (§12(ii)): for x ∈ C_j and y ∈ C_k, δ(x, y) ≥ δ(C_j, C_k), so the row sums are bounded by 3S_m (Lemma 8.3(e)),
    uniformly in n. Correct.

### §8 Charts, cells, colouring (focus item 5)
- **(8.1)–(8.2)** re-derived. The singular values of Dy_i lie in [ϱ^{−2}, ϱ^{−1}] and the Jacobian is ϱ^{−(m+1)}. The faces ±F_i
  cover 𝕊^m with disjoint interiors and null boundaries.
- **Lemma 8.1 — VALID.**
  - (a) and (d) checked by substitution, and numerically to 5e−16 and 7e−15 (T1).
  - (b) Numerically, min sv(L)·ϱ₀² = 1.000000, max sv(L)·ϱ₀ = 1.000000, and |det L|·ϱ₀^{m+1} = 1 to 4e−11.
  - (c) T(u₀+h) = (Ah)Σ_k(−b·h)^k with |A| ≤ 1 and |b| ≤ 1/(ϱ₀√n). The symmetrised j-th derivative has norm ≤ j!|A||b|^{j−1}.
    So in fact |D^jT(u₀)| ≤ j! n^{−(j−1)/2}, which is sharper than claimed. Numerically the largest values of |D^jT|/j! are 0.094
    (j = 2) and 0.012 (j = 3).
  - (e) Uniform convergence on compact sets of both formulas.
- **Corollary 8.2 — VALID.**
  - Faà di Bruno with |D^jT| ≤ j! for j ≤ 3 transfers Corollary 7.3 to every point of [−√n, √n]^m.
  - The density bound for (f^{(i)}, ∇f^{(i)}) ~ N(0, diag(1, LᵀL)) is (2π)^{−(m+1)/2}ϱ^{m+1} ≤ (2π)^{−(m+1)/2}(1+m)^{(m+1)/2}
    ≤ D_m.
  - **Numerics (D3):** exact jets in face charts at the centre, an edge midpoint, near-corner and corner points, along 3 directions,
    for m = 2, 3 and n ∈ {12, 300, 10⁵}.
    - The Monte Carlo agrees with the exact kernel values to ≤ 1.3% everywhere.
    - max_{k≤3, e} Var ∂^k G_r^{(i)} ≤ 0.086 at r = 2 and ≤ 1.3e−5 at r = 3, with no growth in n, at corners as well as centres.
      The full field has Var ∂^k f^{(i)} ≤ 15.
- **Lemma 8.3 — VALID.**
  - (a) and (b) re-derived. Numerically (C1, m = 2, 3, n ∈ {256, 1000, 4096}): Σ vol_n(C_j)/(½ vol(𝕊^m)n^{m/2}) lies between 1.00001
    and 1.00017 (quadrature error), and the volume bounds hold.
  - (c) Volume comparison in the geodesic ball B(x_j, (t + 2√m s′)/√n). Here ω_m bounds vol B(ρ)/ρ^m on 𝕊^m, and the σ_kC_k are
    distinct members of the family {±C_j}.
    - The stated constant 2√m needs the lower bound vol_n(C_k) ≥ (1+m)^{−(m+1)/2}s′^m from the *proof* of (b). That gives
      A_m(t/s′ + 2√m)^m ≤ A_m(2t/s + 2√m)^m. The bound (1+m)^{−(m+1)/2}(s/2)^m as stated in (b) would give 4√m instead (O4).
      The constant is immaterial.
  - (d) The conflict graph has degree ≤ A_m(4πr/s + 2√m)^m, and greedy colouring finishes the argument.
  - (e) Finite S_m.
  - Numerics (C2, m = 2, n = 4096) use conservative **lower** bounds for δ. Neighbour counts are ≤ 52 against bounds ≥ 130. Greedy
    colourings are valid with 5, 11 and 17 colours against P ≈ 214–583. Row sums are ≤ 9.8 against S₂ ≈ 7300.
- **Lemma 8.4 — VALID.** Purely topological: Y is a homeomorphism of V onto an open set, Ū ⊂ V is compact, and closure of Y(U) is
  Y(Ū), combined with the locality fact 9.2(a).

### §9 Transplanted tools (checked against the planar paper)
- **9.1 (stability) — VALID**, including m = 1. The flow-box argument needs only a compact embedded C² hypersurface Γ ⊂ {u = 0} with
  ∇u ≠ 0. Ψ(p, s) is an injective local diffeomorphism of Γ × (−μ, μ), hence open. Steps 2–3 of the planar Lemma 3.1 do not depend on
  dimension.
- **9.2 (counting facts) — VALID.** Locality, superadditivity, lower semicontinuity and measurability transfer verbatim. Locality and
  superadditivity are stated on 𝕊^m, which is all the assembly uses.
- **9.3 (Morrey, p = 2m) — VALID.**
  - GT Lemma 7.16 holds on a unit cube with constant (√m)^m/m.
  - The Hölder exponent works: (m−1)p/(p−1) = 2m(m−1)/(2m−1) < m.
  - It is applied to ∂^αg^{(i)} with |α| ≤ 2, which is C¹ because the fields are C³. This matches the planar audit fix ("bound
    sup|∇G_r| by Morrey", `targets/nodal-concentration-bf/AUDIT.md`).
- **9.4 (Hoeffding over classes, unequal means) — VALID.** Re-derived: Chernoff, then Hölder across the P classes, then
  independence and Hoeffding's lemma within each class, with θ = 4t/(PM²). This gives exponent −2t²|J|/(PM²).
- **9.5 (few bad cells, Borell–TIS) — VALID.**
  - Checked against planar Lemma 4.1 (`lem:fewbad`). There, Φ = (Σ_j sup_{Q_j}H²)^{1/2} is the supremum of a countable centred
    Gaussian family. Its variance proxy is bounded by the Schur test for the symmetric matrix (K_H(t_j, t_k)), and EΦ ≤ √|J| m_H.
  - Stationarity is never used, so the transplant to compact E_j ⊂ 𝕊^m with the row-sum proxy σ_H² is correct.
- **9.6 (convex sets) — VALID.** per{x ∈ K: dist ≤ τ} ≤ τ·per K by the coarea formula and monotonicity of perimeter. The count of
  cubes follows.

### §10 Uniform one-cell estimates (focus item 6)
- **Lemma 10.1 — VALID.**
  - Q_j (side s′ ∈ [s/2, s], s ≥ 16) is covered by ⌈s′⌉^m ≤ 2^m s^m closed unit cubes contained in Q_j (overlaps allowed).
  - Then Morrey, Fubini, E|Y|^p = c_p(Var Y)^{p/2}, and Corollary 8.2 at every point of Q_j ⊂ [−√n, √n]^m.
  - (a) (E sup G²)^{1/2} ≤ (E sup|G|^p)^{1/p} ≤ C s^{m/p}e^{−r²/64} = C s^{1/2}e^{−r²/64}.
  - (b) and (c) follow from Markov's inequality.
  - All bounds are uniform in n ≥ max(12, s²) and in j.
- **Lemma 10.2 — VALID.**
  - Net argument: at most ((s+1)/μ)^m cubes of side ≤ μ. On {sup|∇f| ≤ A, sup‖∇²f‖ ≤ A}, a point of Crit_μ in a small cube forces
    |f(u_l)| ≤ (1 + A√m)μ and |∇f(u_l)| ≤ (1 + A√m)μ. Each such event has probability ≤ D_m(2(1 + A√m)μ)^{m+1} by Corollary 8.2.
  - The order of choices is legitimate: choose A first so that C_m s^mA^{−p} ≤ ε′/2, then μ_*.
  - The a.s. absence of singular zeros holds for every n ≥ 1. For n < max(12, s²) the constructor reruns the argument with
    n-dependent constants, which is fine because (f, ∇_S f) has covariance diag(1, nI) at every point. For F_BF see NS16, Lemma 6.

### §11 Local limit and means (focus item 7)
- **Lemma 11.1 — VALID.**
  - c²_{n,β} = n!/((n−|β|)! n^{|β|}) = Π_{i<|β|}(1 − i/n) ∈ (0, 1], and it tends to 1 for each β.
  - Re-derived the covariance identity Σ_{|β|≤n} c²_{n,β}u^βu′^β/β! = Σ_k C(n,k)(u·u′/n)^k = (1 + u·u′/n)^n. With the factor
    (1+|u|²/n)^{−n/2}(1+|u′|²/n)^{−n/2} this is exactly the chart covariance of f_n^{(0)}.
  - Domination: |ξ_β| ≤ K(1 + |β|) a.s. by Borel–Cantelli, and Σ_k (k+1)^{m+2}(R√m)^k/√(k!) < ∞. This gives a.s. C² convergence on
    every ball by dominated convergence.
  - General (c, O): there is R ∈ O(m+1) with Re₀ = c and R|_{e₀⊥} = O. Then Lemma 6.4 applies.
- **Lemma 11.2 — VALID.**
  - NS16 Theorem 1 is stated for every m ≥ 1, under (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) no atoms and (ρ3) support not in a hyperplane. It is
    stated for bounded open convex S containing the origin; S = Λ°(0, 1) qualifies. I checked the statement in the source; the
    worry about m = 1 is unfounded.
  - per L(Λ°(0, t)) ≤ 2m t^{m−1} because ‖L‖ ≤ 1 and the cube has 2m faces.
  - Then 9.6, superadditivity and stationarity.
  - t₀ = 8m√m aν(1+m)^m/η works because |det L| ≥ (1+m)^{−m}.
- **Proposition 11.3 — VALID.**
  - The negation of the uniform statement yields n_l → ∞ and cells j_l. Compactness applies to (i, v, O, s′), with O in a Stiefel
    manifold; the limit O_* is an isometry onto c_*^⊥.
  - Step (1): the density converges uniformly on Q_{j_l}.
  - Step (2): Lemma 8.4 is applied twice. Q̄^{−−} ⊂ B(u_l, √n_l) ⊂ H holds for large l. The law equality comes from Lemma 11.1(a).
  - Step (3): T_l^{−1}(p) − u_l → L_*^{−1}p uniformly on Ū_*, with margin 1/4. Hence Ū_* ⊂ T_l(Q^{−−}_{j_l}).
  - Step (4): the coupled h_{n_l} converge to F_BF in C² a.s. F_BF has no singular zeros a.s. Then 9.2(c) and Fatou, applied to the
    bounded min(·, M).
  - Step (5): U_* ⊂ B(0, √m s); t = s′_* − 5 ≥ s/2 − 5 ≥ t₀; (1 − 5/s′_*) ≥ (1 − 10/s); |det L_*| s′_*^m ≥ (1+m)^{−(m+1)/2}(s/2)^m.
    This gives a strict inequality and hence the contradiction.
  - M₀(s) is chosen before n, and the final statement is uniform over all j and all n ≥ n₁.
- **Proposition 11.4 — VALID.**
  - On B_j: Crit_μ(F_r) = ∅, because F = f − G with |G|, |∇G| < μ.
  - 9.1 applies with u = f^{(i)} (C^∞), g = −G_r^{(i)}, thresholds 2μ and 2μ, and ℓ = 1. W_Γ ⊂ Q_j^− because the Euclidean
    1-neighbourhood of a cube of side s′−4 lies in the concentric cube of side s′−2.
  - Hence X_j ≥ min(N(f^{(i)}; Q^{−−}_j), M) on B_j, with P(B_j^c) ≤ ηv_min/M.
  - X_j is a function of F_r|_{C_j}, by 9.2(a) and because Q_j is the closure of its interior.

### §12 Assembly, Theorem A (focus item 8)
- **VALID.**
- **Order of parameters.** (P1) s, then (P2) M, then (P3) n₁, μ, δ, then (P4) r, then (P5) P, σ_*², then (P6) n₀ and c. Every choice
  depends only on m, ε and earlier choices. Proposition 11.4 and Lemma 10.1(a) are uniform in r ≥ r₀ and in n ≥ max(12, s²), so
  choosing r after μ and δ is legitimate. P depends only on r and s. n₀ ≥ 4r² ensures Lemmas 6.3 and 8.3(d).
- **Deterministic step.** Re-derived.
  - For a good cell, 9.1 applies with u = F_r^{(i)} (C³), g = G_r^{(i)}, thresholds μ and μ, and ℓ = 1. It gives
    N(f; int C_j) ≥ X_j.
  - A bad cell contributes N ≥ 0 ≥ X_j − M. If Crit_μ ≠ ∅ then X_j = 0.
  - Superadditivity over the 2|J| disjoint open sets ±int C_j, together with Z(f) = −Z(f) (which holds for odd and even n, since
    f(−x) = (−1)^n f(x)), gives (12.1): N(f) ≥ 2(Σ_J X_j − MD).
- **Probabilistic step.** (i) The X_j are independent within each class (Lemma 6.3) and satisfy E X_j ≥ (ν − 3η) vol_n(C_j), so 9.4
  applies. (ii) For 9.5 with H = G_r, m_H = m_r(s) ≤ μ√δ/2 and σ_H² ≤ 3S_m.
- **Conclusion.** Outside both events, N(f) > (ν − 3η) vol(𝕊^m)n^{m/2} − 4t|J|, with 4t|J| = 2ηv_min|J| ≤ η vol(𝕊^m)n^{m/2}.
  Hence N(f) > (ν − ε) vol(𝕊^m)n^{m/2}.
  - |J| ≥ vol(𝕊^m)n^{m/2}/(2s^m) gives the exponent c n^{m/2}.
  - Small n are absorbed into C. Counts are measurable for every n (9.2(d) and Lemma 10.2), so "P ≤ 1" makes sense.
  - The reduction to ε ≤ ν/2 is correct by monotonicity in ε.

### §12′ Proposition B (focus item 9)
- **VALID.**
- **Containment.** Take s = 16 and n ≥ 256m. For h in the centred cube of side s′, |h| ≤ √m s′/2 ≤ √n/2. By Lemma 8.1(c)'s
  formula, |T(u₀+h)| ≤ |h|/(ϱ₀ − |h|/√n) ≤ |h|/(1 − |h|/√n) ≤ 2|h| ≤ √m s. Numerics (T2): the worst ratio is ≤ 0.50 of the bound.
- **Step 1.** p₀ > 0: the coefficient ξ₀ is large, finitely many coefficients are small, and the tail is controlled uniformly
  (domination from Lemma 11.1).
- **Step 2.** For every j, P(min_{C_j} f > 0) ≥ P(min_{B̄} h_n > 0), a bound independent of j. By a.s. uniform convergence and Fatou,
  liminf_n of the right side is ≥ p₀. So p₀/2 holds uniformly over cells for n ≥ n_*.
- **Step 3.**
  - Pitt (1982): a Gaussian vector with nonnegative covariances is associated. For even n, (x·y)^n ≥ 0.
  - Esary–Proschan–Walkup: increasing events of an associated vector are positively correlated.
  - The nets Δ_L increase with L and their union is dense in each C_j.
  - Limits: L → ∞ gives P(f ≥ η′ on 𝒟) ≥ Π_j P(min_{C_j} f > η′). Then η′ ↓ 0 by monotone convergence, over finitely many j.
- **Final count.** min_{𝕊^m} f = min_𝒟 f for even n, and |J| = (m+1)K^m ≤ (m+1)(3√n/s)^m for n ≥ s². So
  P(N = 0) ≥ (p₀/2)^{(m+1)(3/s)^m n^{m/2}}.

### Answers to the 11 focus items (one line each)
1. The covariance is exactly (x·y)^n, the ξ_α are i.i.d. N(0,1), C³ versions exist and derivatives commute with W. Correct (§6).
2. ℓ(z) is unique up to sign on the full-measure open set Ω₀ and measurable. Supports are disjoint, the families are independent, and
   the projective distance is the right one. Correct (§6, §8).
3. Lemma 7.1(b), the Faà di Bruno/Leibniz bookkeeping and the support claim are correct; the moment bound holds for n ≥ 4j. Exact
   numerics confirm uniformity in n from 12 to 10⁵ and r ≥ 1 (§7).
4. Lemma 7.4 is correct, with an exact check, and its use in the row sums is correct (§7, §12).
5. |D^jT| ≤ j! holds (in fact ≤ j! n^{−(j−1)/2}), as do the derivatives up to order 3 on all of [−√n, √n]^m, the cells, the
   colouring and the chart invariance (§8).
6. The density D_m is correct, its use at net points is correct, and the order A then μ is legitimate (§10).
7. The coefficients c_{n,β}, the domination and the C² convergence hold. NS16 Theorem 1 covers all m. The compactness argument and
   M₀(s) before n are correct (§11).
8. The parameter order, absorption of small n and the antipodal bookkeeping for both parities are correct (§12).
9. Pitt, Esary–Proschan–Walkup, the limits, the uniform p₀/2 and |J| ≍ n^{m/2} are correct (§12′).
10. No contradiction with the record (§3).
11. Literature and novelty: §4. One omission in credit (F1). One version detail (F2).

## 2. Executable checks (`code_audit_A/`, all at most 1 core, `nice -n 10`)

| Script | What it tests | Result |
|---|---|---|
| `common.py` | independent helpers: χ, tilted sampler, ℓ(z), κ | — |
| `check_representation.py` | R1: ⟨φ_x, φ_y⟩ = (x·y)^n (Monte Carlo, m = 1–3, n ≤ 40), multinomial expansion, Gram matrix. R2: exact finite range. R3: Cov F_r against (x·y)^n. R4: Var G_r uniform in n. R5: Lemma 7.4 chain | R1: z ≤ 2.47. R2: product exactly 0 beyond 2θ₀, nonzero at 0.99·2θ₀. R3: Cov F_r = 0 beyond 2θ₀√n and ≈ (x·y)^n for r ≥ 2. R4: Var G_r flat for n ∈ [12, 10⁵]. R5: \|Cov G_r\| ≤ 0.039 × bound |
| `check_eigvec.py` | adversarial worst case of sin δ/(2\|ζ\|/\|w\|) and tan(δ/2)/(\|ζ\|/\|w\|) | 0.512, 0.513, 0.500, 0.500 for m = 1, 2, 3, 5 (claim ≤ 1) |
| `check_derivatives.py` | D1: Lemma 7.2 and Cor. 7.3 by **exact** Taylor jets, orders 0–3, n ∈ {12, …, 10⁵}, r ∈ {1, …, 4}, m = 2, 3, 5. D2: support on {κ_c ≥ 1}. D3: Cor. 8.2 at face centres, edges and corners, checked against exact kernel derivatives (log/exp series, cross-checked with sympy) | D1: sampler matches exact values; V_k(Φ) uniform in n. D2: violations ≤ 2e−15. D3: Monte Carlo vs exact ≤ 1.3%; Var ∂^kG_r^{(i)} ≤ 0.086 (r = 2), ≤ 1.3e−5 (r = 3), no growth in n |
| `check_lemma74_exact.py` | ∫\|φ_x\|\|φ_y\| ≤ S_n (exact closed form for even n) and S_n ≤ 3e^{−nδ²/(2π²)}, in high precision | max ratios 0.99992 and 0.378 |
| `check_cells.py` | T1: Lemma 8.1(a)–(d). T2: Prop. B containment. C1: Lemma 8.3(a)–(b). C2: Lemma 8.3(c)–(e) with lower bounds for δ | all pass (§1, §8) |

Two bugs in my own scripts were found and fixed during the audit. Both were caught by the built-in validations: a support check that
came out nonzero, and Monte Carlo disagreeing with the exact values.
- An affine jet operation added constants to every Taylor coefficient.
- A binomial expansion cancelled catastrophically at n = 10⁵ and was replaced by a log/exp series.

The outputs listed above are from the corrected scripts.

## 3. Consistency with the verified record (focus item 10)
- **N095 sheet and planar theorem (1).** Theorem A is the spherical analogue of the planar lower tail for F_BF. Its local limit is
  F_BF with the same ν = ν_BF, and E N(f_n) ~ ν vol(𝕊^m)n^{m/2} (NS16, Theorem 3 and §2.2). No contradiction.
  - The sheet's part (b) asks for a two-sided bound. Only the lower half is proved, as the constructor says in §13.2.
  - Random trigonometric polynomials are not addressed.
- **Planar audit fix.** `targets/nodal-concentration-bf/AUDIT.md` required bounding sup|∇G_r| by Morrey because of the
  regularity of the field. Here Morrey (p = 2m) is applied only to C¹ functions ∂^αg^{(i)}, |α| ≤ 2, of C³ fields, with derivative
  variances up to order 3 (Corollary 8.2). Consistent.
- **Planar open problem (2).** It says that the white-noise truncation "is not available for these ensembles in the same form". This
  is not a contradiction: the constructor uses a different white noise (on L²(ℂ^{m+1}, γ), not on ℝ^m) and a different cut-off.
- **N094** (`targets/kostlan-variance/`, verified Var N(f_n) ≤ C_m n^{m/2}). Consistent: Theorem A is a lower-tail large-deviation
  statement at the same volume scale. Proposition B (P(N = 0) ≥ e^{−C′n^{m/2}} for even n) does not conflict with the variance
  bound.

## 4. Literature and novelty (focus item 11)
- **BMR20** (Beliaev–Muirhead–Rivera, arXiv:1811.08169; Ann. Probab. 48(6) (2020) 2845–2893; arXiv v3 is a correction of the
  published version).
  - In arXiv **v3**: Cor. 2.16 (Kostlan mixing) and **Cor. 2.18** (Kostlan lower concentration). Cor. 2.18 states
    P[N_n(B)/(n^{d/2} Vol B) ≤ c_NS − ε] ≤ c₁e^{−c₂n^{d/(d+2)}}, using NS16 for the law of large numbers.
  - In arXiv v1 these are Cor. 2.17 and 2.19.
  - I did not check the published numbering. The constructor's "Cor. 2.18, arXiv numbering" is right for v3 (F2: say "v3").
- **RV19** (Rivera–Vanneuville, arXiv:1711.05009, "Quasi-independence for nodal lines").
  - Its Theorem 1.4 proves lower concentration for stationary planar fields with Gaussian decay. The speed is s on squares of side s,
    i.e. the square root of the area.
  - It states that for Kostlan the concentration "is not known (neither from below nor from above)". It hopes its proof can be
    adapted to give the lower half for Kostlan with n = √d.
  - It mentions Letendre's Cor. 1.10 (polynomial decay of the probability of no components in a region) and Gayet–Welschinger.
- **McAuley** (arXiv:2601.04002 v2, 2026): "For general Gaussian fields, somewhat weaker lower concentration bounds were proven
  [RV19, BMR20]." It does not mention a Kostlan exponential lower tail.
- **NS16** (arXiv:1507.02017).
  - Theorem 1 covers all m ≥ 1; Theorem 3 covers ensembles; Kostlan is in §2.2.
  - §1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here."
- **Muirhead–Wigman** (arXiv:2406.09659; PTRF 2025 as cited by the constructor).
  - Main results: giant component of excursion sets, volume concentration at speed n^{1/2}, upper deviations e^{−cn}, for m = 2.
    Not component counts.
  - **However, Proposition 3.5 is a finite-range approximation of Kostlan's ensemble.** On compact subsets of 𝕊² ∩ (open positive
    orthant), for n ≥ 1 and r ≥ 1/√n, it couples f_n with a smooth r-range-dependent field f_n^{(r)}. The covariance error is
    ≤ c₁e^{−c₂n·max(r², d(x,y)²)} and the gradient error is ≤ c₁ne^{−c₂nr²}.
  - The construction truncates the monomial basis √C(n,J) x^J near its localisation point (√(j_i/n))_i.
  - The constructor cites this paper only for the giant component (§3 of the report). This is the omission behind fix F1.
  - Their method is orthant-local, written for m = 2, and controls derivatives only to first order. It is not the constructor's
    global representation W(φ_x) on L²(ℂ^{m+1}, γ) with the eigenvector cut-off, which is valid for all m, has projective range
    2θ₀ on the whole sphere, and gives derivative bounds to order 3.
- **Bargmann–Fock structure.** That Kostlan's reproducing-kernel space is the degree-n part of the Bargmann–Fock space is classical.
  The Bombieri–Weyl inner product on degree-n forms is, up to the factor n!, the Fischer (Bargmann–Fock) inner product
  π^{−(m+1)}∫ p q̄ e^{−|z|²}.
  - What I did not find anywhere is the observation used here: put the white noise on **all** of L²(γ), not only on the
    anti-holomorphic subspace, so that the multiplier χ(κ_x) may leave the Fock subspace.
- **Other works checked** (none proves a Kostlan lower tail faster than n^{m/(m+2)}):
  - Aguirre–Nguyen–Wang (arXiv:2402.08773), Theorem 2.9: elliptic polynomials (m = 1), two-sided, for roots in [−C√n, C√n], with
    exponent (ε^{D₁}/log^{D₂}n)√n. Theorem A for m = 1 is the log-free lower half, and the constructor rightly claims no novelty
    there.
  - Diatta–Lerario (arXiv:1812.10137): low-degree approximation. As a corollary, rich topology (for example deep nests of ovals)
    has exponentially small probability. These are events far from typical.
  - Gayet–Welschinger: exponential rarefaction (upper extreme). In 1303.3035, lower bounds on expected Betti numbers (expectations
    only) and positive probability of any affine type in balls of radius O(d^{−1/2}).
  - Lerario–Lundberg (1309.5661): gap probabilities of random matrices and Betti numbers of random Kostlan quadrics.
  - Fyodorov–Lerario–Lundberg (1404.5349): expected component counts.
  - Letendre: no components in a region, polynomial decay.
  - Lakshmi Priya (arXiv:2012.10302): concentration of nodal component counts for Gaussian Laplace eigenfunctions on Euclidean space
    and the torus; not Kostlan.
  - Ancona–Letendre (1911.12182) and Nguyen (2111.10875): moments, CLT and LLN for real roots (m = 1); no deviation bounds.
  - Targeted arXiv searches (Dec 2026) for "Kostlan" with positive, nonnegative, empty, "no real zeros", "large deviations" or
    persistence found no bound on P(N(f_n) = 0) (relevant to Proposition B).
  - Beliaev–McAuley–Muirhead (arXiv:2205.09085): CLT for counts of stationary fields.
  - BMW (1709.08961, Kostlan RSW): crossing estimates.
  - Ancona's rarefaction of maximal hypersurfaces concerns the upper extreme; I did not re-read it in this audit.
  - OpenAlex lists of works citing BMR20 (23 listed) and RV19 (34 listed): none on Kostlan lower tails.
  - Web searches (Dec 2026) for Kostlan exponential or lower concentration, lower deviations of component counts, and
    white-noise or finite-range representations of Kostlan's ensemble found nothing further.
- **Novelty assessment.**
  - **Theorem A, m ≥ 2:** new as far as I can tell. It improves the speed n^{m/(m+2)} (BMR20, arXiv v3 Cor. 2.18) to the optimal
    n^{m/2}, which is optimal along even n by Proposition B.
  - **§6 representation and cut-off:** new in this form, but the idea of a finite-range approximation of Kostlan's ensemble is not.
    It must be credited to Muirhead–Wigman (Prop. 3.5).
  - **§7 uniform remainder bounds, §8, §10, §11:** new but technical. The derivative bounds to order 3 in √n-charts, uniform in n,
    go beyond what Muirhead–Wigman state.
  - **Proposition B:** an elementary consequence of Pitt and Esary–Proschan–Walkup. I found no explicit statement for Kostlan with
    m ≥ 2. For m = 1 I did not search the persistence literature for Gaussian processes and polynomials exhaustively, and an
    e^{−C√n} lower bound there may be known.
  - **m = 1:** no novelty, as the constructor says.

## 5. Verdicts

| Item | Verdict |
|---|---|
| Lemma 6.1 (representation) | VALID (report-level credit fix F1 for §6; no change to the proof) |
| Lemma 6.2 (smooth versions) | VALID |
| Lemma 6.3 (finite range) | VALID (credit fix F1, as for 6.1) |
| Lemma 6.4 (invariance) | VALID |
| Lemma 7.1 (tilted law, eigenvector bound) | VALID (report-level fix F3 to the numerics remark; the proved bound is unaffected) |
| Lemma 7.2 (derivatives of the kernels) | VALID |
| Corollary 7.3 (centred charts) | VALID (optional wording O1) |
| Lemma 7.4 (remainder covariance) | VALID |
| Lemma 8.1 (transition maps) | VALID (optional remark O2: the sharper bound j! n^{−(j−1)/2} holds) |
| Corollary 8.2 (face-chart bounds) | VALID |
| Lemma 8.3 (cells, colouring) | VALID (optional clarification O4) |
| Lemma 8.4 (chart invariance of counts) | VALID |
| 9.1 stability lemma in ℝ^m | VALID |
| 9.2 counting facts | VALID |
| 9.3 Morrey, p = 2m | VALID |
| 9.4 Hoeffding over colour classes | VALID |
| 9.5 few bad cells (Borell–TIS) | VALID |
| 9.6 convex sets | VALID |
| Lemma 10.1 (suprema) | VALID |
| Lemma 10.2 (uniform Bulinskaya) | VALID |
| Lemma 11.1 (coefficient coupling) | VALID |
| Lemma 11.2 (BF counts on linear images of cubes) | VALID |
| Proposition 11.3 (uniform means) | VALID |
| Proposition 11.4 (truncated means) | VALID |
| §12 assembly — **Theorem A** | **VALID** (report-level literature fix F2 to the statement of prior work; no mathematical fix) |
| §12′ **Proposition B** | **VALID** |

## 6. Fixes (exact)

Required fixes. They concern the report's claims of credit, literature and numerics; none changes a proof.
- **F1 (credit for §6).** Make this change in three places: the Muirhead–Wigman entry of §3 (line 102); the §6 heading
  "[proved; new]" (line 160); and the §13.1 rows "White-noise representation …, eigenvector cut-off (§6) | — | new" and
  "Remainder bounds uniform in n (Lemmas 7.1–7.3) | — | new". Add the following text and narrow the "new" claim accordingly:
  "A finite-range approximation of Kostlan's ensemble on 𝕊² is due to Muirhead–Wigman (arXiv:2406.09659, PTRF 2025, Prop. 3.5). It
  works on compact subsets of the open positive orthant, by truncating the localised monomial basis, with covariance error
  c₁e^{−c₂n·max(r², d²)} and gradient error c₁ne^{−c₂nr²}. New here: the exact global white-noise representation on
  L²(ℂ^{m+1}, γ), the eigenvector cut-off with projective range 2 arcsin(2r/√n) on all of 𝕊^m and for all m, and the derivative
  bounds to order 3, uniform in n ≥ 12."
- **F2 (BMR20 numbering).** Write "BMR20, arXiv v3, Cor. 2.18 (Cor. 2.19 in v1; published numbering not checked)" wherever
  "Cor. 2.18" appears: the header table (line 11), §3 (line 87), §5 (line 154) and §13.2 (line 631).
- **F3 (numerics statements).** Two places: Lemma 7.1's [numerical] note (line 247, "never exceeded 0.5") and §13.4(1) (line 658,
  "never exceeded 0.50"). Replace each with: "never exceeded 0.50 on random samples; an adversarial optimisation gives a supremum
  ≈ 0.513 for m = 1, 2 (code_audit_A/check_eigvec.py), still below the proved 1."

Optional clarifications (no effect on correctness):
- **O1 (Cor. 7.3).** Replace "a sum of at most four terms ±n^{−|β′|/2}∂…" with "an integer combination, with coefficients of total
  absolute value ≤ 4, of the terms n^{−|β′|/2}∂_{Oe_{β′}}g(c), |β′| ≤ |β|". For example, β = 3e₁ gives ∂³ − 3∂.
- **O2 (Lemma 8.1(c)).** The proof gives |D^jT(u₀)| ≤ j! n^{−(j−1)/2}, which is sharper.
- **O3 (Remark 12.2(c)).** One may add that NS16 Theorem 1 is stated for every m ≥ 1, so Lemma 11.2 needs no separate m = 1 input.
- **O4 (Lemma 8.3(c), proof).** Replace "compare volumes using (b) and s′ ≥ s/2" with "compare volumes using
  vol_n(C_k) ≥ (1+m)^{−(m+1)/2}s′^m (proof of (b)) and t/s′ ≤ 2t/s". The stated form of (b), with (s/2)^m, gives only
  A_m(2t/s + 4√m)^m. No later step changes, because only the finiteness of P and S_m matters.

md5 of this file: reported in the final message (it cannot be contained in the file itself).
