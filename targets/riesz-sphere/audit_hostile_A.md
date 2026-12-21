STATUS: COMPLETE (hostile auditor A). Opened 2026-12-21 01:05 PT, closed 02:18 PT. Theorem 9 VALID; Corollary 10
VALID; Proposition 11 VALID; Remark 12 VALID WITH FIXES (status only: its sphere-carried import is not doubly verified,
record the upper bound only); Remark 13 VALID. Novelty: NEW AS FAR AS WE CAN TELL.

# Hostile audit A of `constructor_A.md` (target `riesz-sphere`, N047)

Curated by Paata Ivanisvili

* Audited version: `targets/riesz-sphere/constructor_A.md`, md5 690123504140511abcda0e61ec7c146c, 454 lines
  (checked at 01:05 PT), and `code_A/` (check_identities.py, check_ratios.py, sphere_fields.py and outputs).
* Imports checked against: `paper/riesz-max-principle/main.tex` (762 lines): Lemma "kernel" (lem:kernel), Lemma
  "continuity" (lem:cont), Lemma "thickening" (lem:thick), Lemma "moments", Prop. "kernel identities" (I0)-(I2),
  Prop. "in-plane maximum principle" (prop:inplane), Theorem E(a) and its proof, Theorem D, (K3).
* Not read (independence): `blind_statements_A.md`, `blind_reconstruction_A.md`, and the target's `AUDIT.md`.
* Own checks: `code_audit_A/` (run with `nice -n 10`, at most 2 threads).

## Log

* 01:05 PT: read ROLES.md, constructor_A.md (454 lines, md5 as above), the paper (imports listed above).
* 01:08 PT: file created. First pass through Lemmas 0-8, Theorem 9, Proposition 11, Remark 13 found no error so far;
  details, Remark 12, literature and numerics to follow.
* 01:12 PT: Remark 12 provenance checked in `targets/riesz-max-principle/` (section below).
* 01:15 PT: literature and novelty section written.
* 01:16-02:16 PT: independent numerics (section below).
* 01:26 PT: line-by-line audit written; 01:35 PT: verdicts drafted; finalized after the numerics.
* 02:17 PT: terminal incident checked. The coordinator reported that another auditor had typed one command into the
  terminal session that ran the queued numerics. The session history shows that the foreign line (a `cd` into another
  target's audit directory followed by a script there) was echoed as type-ahead but never executed: no prompt line
  carries it, the prompt stayed in `code_audit_A`, and its completion marker never appeared. The commands that executed
  after it were `diag_lemma2_caseC.py`, `check_meridian.py` and the `check_prop11.py` rerun, once each, in that order,
  and each output file ends with its single DONE line. Two cases of `check_meridian_out.txt` were run directly with one
  thread outside that session (chordal radius 0.6, p = 4, s = 1.2 at 01:32 PT, before the queued run; p = 1, s = 1.85
  at 02:15 PT) and reproduce their lines digit for digit. The session was then closed.

## Remark 12: what was verified in `targets/riesz-max-principle/` (checked 01:12 PT)

* `targets/riesz-max-principle/AUDIT.md`, coordinator's verdict of 2026-12-07 16:57 PT: "VERIFIED (passed hostile audit
  and blind reconstruction): ... the curvature boost C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2} ... (Theorem 4.7 ...)". The VERIFIED
  status is for the inequality on C*(d,s) (the class 𝒜_d), not for a sphere class.
* Hostile audit there (`audit_hostile.md`, lines 148-163 and 209-228): re-derived constructor_A Thm 4.7 Steps 0-5, which
  is the **sphere-carried** variant (ν_ε = Φ_#(ε^{s−m}f_n(z/ε)dz) with Φ(z) = (z, −(1−|z|²)^{1/2}) the graph map onto the
  lower hemisphere, μ_ε = bσ + ν_ε). Verdict VALID WITH FIXES (F1 decimals, F6 Remark (b) unproved). Its numerics used the
  actual sphere-carried measure at s = 1 in ℝ³ (ratio 1.862025 at n = 8).
* Blind reconstruction there (`blind_reconstruction.md` §5, Theorem 5.1, lines 294-337): the profile is placed on the
  **tangent plane** L_p = p + ℝ^m×{0} (Φ(y) = p + r_0(y,0), "supp ν_ε ⊂ L_p ∩ B̄(p,ε)"), i.e. μ = σ + ν_ε with ν_ε off the
  sphere. That measure is NOT of the form fσ on a round sphere. This is the variant of the paper's Theorem C.
* Conclusion: the sphere-carried variant, which is what Remark 12 needs (a lower bound for the class fσ on round
  spheres), passed a hostile audit only (now two, counting this one; see below). It was **not** blind-reconstructed.
  The phrase "VERIFIED in that target's AUDIT.md" in the heading of Remark 12 is therefore inaccurate for the variant used.
  Under ROLES.md the lower bound C_sph(m,d,s) ≥ (1+ρ_m(s)²)^{1/2}, hence the sharpness of the order (m−s)^{−1}, is not
  doubly verified; only the upper bound (Theorem 9) can be recorded unless a blind reconstruction of the sphere-carried
  variant is run.
* My own re-check of the sphere-carried proof (riesz-max-principle constructor_A lines 570-612): class membership — the
  density of H_#(ε^{s−m}f_n(z/ε)dz) w.r.t. σ at y = H(z) is ε^{s−m}f_n(z/ε)(1−|z|²)^{1/2} (graph Jacobian
  J_H = (1−|z|²)^{−1/2} ≥ 1), continuous on S because it vanishes outside |z| ≤ εe^{2n} < 1; with b > 0 the total
  density b + (that) is continuous and > 0, so μ_ε = fσ with f ∈ C(S), f > 0 and supp μ_ε = S. Step 2:
  Φ(εy′) − x_ε = ε(y′,1) + (0, ψ(εy′)), |ψ| ≤ ε²e^{4n} ≤ ε|(y′,1)|/2, kernel Lemma (a) gives the error C_Kεe^{4n}‖f_n‖_1,
  the tangential part vanishes by radial symmetry, R^sσ(x_ε) → R^sσ(p) = B_s e; so R^sμ_ε(x_ε) = (bB_s + N_n)e + o(1).
  Step 3(i) |q−p| ≥ η: dist(q, supp ν_ε) ≥ η − √2 εe^{2n} ≥ η/2. Step 3(ii) |q−p| < η: q = Φ(εx′), |∇ψ| ≤ 2|z| ≤ 2η on
  B(0,η), |a − b| ≤ 2ηε|y′−x′| ≤ |b|/2 with b = ε(y′−x′,0), giving |R^sν_ε(q) − (E_n(x′),0)| ≤ 2C_KηΛ_n, and
  −bB_s q = bB_s e − bB_s(q−p) with (E_n,0) ⊥ e. These bound sup_{ℝ^d}|R^sμ_ε| from below and sup_{supp μ_ε}|R^sμ_ε|
  from above for μ_ε itself; Step 4 (thickening) is not needed for C_sph. I found no error: the sphere-carried lower bound
  is mathematically correct as far as this audit can tell, but it is hostile-audited only.

## Literature and novelty (searches 01:09-01:15 PT)

* **OpenAlex citing works** (queried 2026-12-21): ENV14 (W2143153065): `cites:` filter returns 38 works (cited_by_count
  field 41). All titles read. One appeared after the constructor's check: arXiv:2612.21895 (14 Dec 2026), "The
  David-Semmes problem in the Heisenberg group" (abstract read: Heisenberg Riesz kernels, strong geometric lemma; nothing
  on spheres or on a maximum principle). The rest: rectifiability, reflectionless measures, Wolff energy, single layer
  potentials, surveys (Volberg-Eiderman 2013, Tolsa ICM 2026). None treats measures on spheres or a maximum principle
  for them. EN18 (W2575906973, W4300538780): 0 citing works. Brauchart-Dragnev-Saff 2014 (W2002345383): 34 citing works,
  all titles read: energy problems, external fields, point configurations, Riesz gases, balayage; all scalar, none about
  the vector field R^sμ.
* **arXiv API** (abstract searches, sorted by date, through Dec 2026): "maximum principle" AND "Riesz transform(s)"
  (2 hits, both unrelated: quasi-geostrophic equation 2025, discrete Laplacian 2014); "maximum principle" AND Riesz AND
  sphere (1 hit: BDS arXiv:1310.2765); "Kelvin transform" AND Riesz (1 hit, Grushin-Choquard equation, unrelated);
  stereographic AND Riesz (3 hits: Choquard equation; arXiv:2509.19584 one-sided fractional integrals and inversion of
  Riesz potentials on a spherical cap — scalar inversion problem, abstract read; spherical ensemble); "vector Riesz"
  (8 hits, all two-weight/dimension-free inequalities); "s-Riesz transform" (4 hits, known); "sphere maximum principle"
  (0); au:Eiderman (11 entries; the only 2026 one is arXiv:2612.00562 on Cantor sets).
* **Web search** (4 queries, English and Russian): nothing beyond the above.
* **Constructor's citations verified at the source.**
  - EN18 Theorem 2.3 (arXiv text): "Let μ be a non-negative measure in ℝ^d with continuous density and compact support.
    Let 0 < s < 1. Then (1.1) holds with a constant C depending only on d and s." So C*(d,s) < ∞ for 0 < s < 1 on all
    of 𝒜_d, which is what Corollary 10 needs.
  - BDS Theorem 5 (Sphere Maximum Principle, arXiv:1310.2765): for d−2 ≤ s < d and a positive measure on S^d with
    U_s^μ ≤ M μ-a.e., U_s^μ ≤ M everywhere on S^d. With their (d, s) = our (m, s−1) this covers m−1 ≤ s < m+1, so the
    scalar half of Proposition 11 (sup_S U = sup_{supp μ} U) is a special case, as the constructor says. Their (54)-(57)
    (Kelvin transform of radius √2 centred at a ∈ S^d = stereographic projection; dν* = 2^{s/2}|x−a|^{−s}dν;
    U_s^{ν*}(x*) = 2^{s/2}|x*−a|^{−s}U_s^ν(x)) is Lemma 4(ii) + Lemma 5(b) with s replaced by s−1 (up to the constant
    2^{(s−1)/2} in the weight). The identity goes back to M. Riesz (1938) (Kelvin transform of Riesz potentials).
  - ENV14 §17 (arXiv text): the maximum principle is stated for vector measures "with compactly supported C^∞ density";
    ENV14 §5: the growth bound μ(D(c,r)) ≤ C_3r^s for every finite positive μ with ‖Rμ‖_{L^∞(m_2)} ≤ 1 (no compact
    support). Both as the constructor reports.
  - Eiderman, St. Petersburg seminar on operator theory and function theory, 7 Dec 2026 (mathnet.ru presentid=53008,
    abstract PDF): "this maximum principle is proved for 0 < s < 1 and d − 1 ≤ s < d and is an open problem in the
    general case; as far as I know the latest results ... were obtained in 2018" (Russian). Exists and says this.
* **Novelty verdict: NEW AS FAR AS WE CAN TELL** for the vector statements (Theorem 9, the sphere part of Corollary 10,
  the √3 bound of Proposition 11). KNOWN ingredients: the scalar sphere maximum principle (BDS 2014, Thm 5), the
  Kelvin/stereographic transformation of Riesz potentials (M. Riesz 1938; BDS (54)-(57)), the growth lemma (ENV14 §5,
  m = 2, unspecified constant), the in-plane maximum principle for compact support (ENV14 §17; paper Prop. "in-plane").
  The new step is (5.1) (pointwise control of the planar vector field by the sphere field) plus the extension of the
  in-plane principle to non-compact support and the use of (E).

## Line-by-line audit (written 01:26 PT)

Each step below was redone by hand. "OK" means I reproduced it and found no gap.

### Lemma 0 (regularity without compact support): OK
* Layer cake: ∫_{B(x,r)}|x−y|^{−s}dν = ∫_0^∞ν({y ∈ B(x,r): |x−y|^{−s} > λ})dλ ≤ r^{−s}ν(B(x,r)) + ∫_{r^{−s}}^∞ν(B(x,λ^{−1/s}))dλ,
  and with (G_β): Λ_0r^{β−s}(1 + s/(β−s)) = Λ_0β(β−s)^{−1}r^{β−s} = ε(r). Uniform in x; compact support is not used.
  No atoms: ν({x}) ≤ Λ_0r^β → 0.
* (a) Boundedness by ε(1) + ν(ℝ^n). For |z| < r, K and K^{(r)} are parallel and |K − K^{(r)}| = |z|^{−s} − |z|r^{−s−1} ≤ |z|^{−s}
  (the paper has the cruder 2|z|^{−s}); so ‖R^sν − R^{(r)}ν‖_∞ ≤ ε(r), and R^{(r)}ν is Lipschitz because K^{(r)} is
  bounded Lipschitz and ν is finite. Decay for |x| > 2R: three pieces ≤ R^{−s}ν(ℝ^n), ≤ ε(δ), ≤ δ^{−s}ν(|y| ≥ R); correct.
* (b) κ_r: continuous across |z| = r (both sides r^{1−s}), gradients (1−s)zr^{−s−1} on both sides, so κ_r ∈ C¹ with
  ∇κ_r = (1−s)K^{(r)}. For |z| < r: 0 < κ_r ≤ (s+1)r^{1−s}/2 ≤ (s+1)|z|^{1−s}/2, hence
  |κ_r − |z|^{1−s}| ≤ ((s+3)/2)|z|^{1−s} ≤ ((s+3)/2)r|z|^{−s}, and ‖U_r − U_ν‖_∞ ≤ ((s+3)/2)rε(r). ∇U_r = (s−1)R^{(r)}ν
  (differentiation under the integral: ∇κ_r bounded continuous, ν finite; K^{(r)} odd). Uniform convergence of U_r and of
  ∇U_r gives U_ν ∈ C¹ with ∇U_ν = (s−1)R^sν. Decay of U_ν: same three pieces with |x−y|^{1−s}. OK.
* Application: S ∩ B(x,r) ⊂ S ∩ B(x_0,2r), geodesic radius 2arcsin(min(r,1)) ≤ πr (arcsin is convex on [0,1]),
  σ(cap of geodesic radius ψ) ≤ σ_{m−1}ψ^m/m = ω_mψ^m. So (G_m) with constant ‖f‖_∞ω_mπ^m, β = m ∈ (s, d].

### Lemma 1: OK
(y−x)·x = −|y−x|²/2 on the unit sphere; T_xS = x^⊥ ∩ (ℝ^{m+1}×{0}) contains the tangential part because
R^sμ(x) ∈ ℝ^{m+1}×{0}; |x−y| ≤ 2 and 1−s < 0 give U ≥ 2^{1−s}μ(S).

### Lemma 2 (in-plane maximum principle, unbounded support allowed): OK (checks 1 and 2 of the task)
* G = e·R^s_mν is continuous and → 0 at ∞ by Lemma 0(a) (n = m, β > s, s < m). If M = sup G > max{0, sup_{supp ν}G},
  then {G ≥ M/2} is compact, so M is attained at some x_0, x_0 ∉ supp ν, δ_0 > 0 (supp ν closed).
* Fubini: ∫∫P_t(v)|z−x_0−v|^{−s}dv dν(z) ≤ ν(ℝ^m)sup_w(‖P_t‖_∞∫_{|u|<1}|u|^{−s}du + 1) < ∞, uniform in w, so only
  finiteness of ν is used; (I1) is the paper's identity for 0 < s < m and every w. Unbounded support plays no role.
* h(τ) = ∫e·(z−x_0)(|z−x_0|²+τ)^{−(s+1)/2}dν for |τ| ≤ δ_0²/2: |z−x_0|² + τ ≥ |z−x_0|²/2 on supp ν, the τ-derivative is
  ≤ ((s+1)/2)2^{(s+3)/2}|z−x_0|^{−s−2} ≤ C(s)δ_0^{−s−2}, so h ∈ C¹ by dominated differentiation; h(0) = G(x_0) = M and
  |W(t) − M| ≤ C_0t² for t² ≤ δ_0²/2.
* Lower bound: M − W(t) = ∫P_t(v)(M − G(x_0+v))dv (∫P_t = 1); M − G ≥ 0, continuous, not ≡ 0 (G → 0 < M); for t ≤ 1 and
  |v| ≤ R_1, P_t(v) ≥ c_{m,α}t^α(R_1²+1)^{−(m+α)/2}. So c_1t^α ≤ C_0t² for small t, impossible for α < 2. The comparison
  is between t^α and t² with α = m+1−s ∈ (1,2) exactly when m−1 < s < m. OK.
* Harmonic endpoint s = m−1 (m ≥ 3): K(z−ξ) = ∇_ξ[|ξ−z|^{2−m}/(m−2)] (checked sign); G harmonic on Ω = ℝ^m∖supp ν;
  strong maximum principle on the component Ω_0 ∋ x_0; if Ω_0 is unbounded it contains points tending to ∞ where G → 0;
  if bounded, ∂Ω_0 ≠ ∅ and ∂Ω_0 ∩ Ω = ∅ (a boundary point in Ω would lie in an open component meeting Ω_0), so
  ∂Ω_0 ⊂ supp ν and G = M there. OK.
* Lemma 2′: same, with (I0) (Tonelli, positive integrands) and V → 0 (Lemma 0(b)). OK.

### Lemma 3 (growth from a bounded field): OK (check 4)
* V is (s−1)L-Lipschitz (C¹ with |∇V| ≤ (s−1)L). Tonelli + (I0) with w = z−ξ (nonnegative integrands, no support
  hypothesis): V(ξ) − P_t∗V(ξ) = ∫[|z−ξ|^{1−s} − (|z−ξ|²+t²)^{(1−s)/2}]dν(z), both terms finite.
* Lower bound: the integrand is ≥ 0, and ≥ (t/2)^{1−s} − t^{1−s} = (2^{s−1}−1)t^{1−s} on B̄(ξ,t/2) (ν has no atoms, so
  the point z = ξ is irrelevant). Upper bound: |∫P_t(v)(V(ξ) − V(ξ+v))dv| ≤ (s−1)L t∫P_1|v| = (s−1)Ltρ_m(s), using
  P_t = t^{−m}P_1(·/t); ρ_m(s) < ∞ iff α > 1 iff s < m. With t = 2r: ν(B̄(ξ,r)) ≤ 2^s(s−1)ρ_m(s)(2^{s−1}−1)^{−1}Lr^s
  = c_gLr^s. Valid for all 1 < s < m, as claimed. ρ_m(s) closed form = ∫P_1|v| checked (Beta integral; numerically
  below).

### Lemma 4: OK (classical; checked numerically for m = 2, 3, 5, see below)
(v): the columns of dΦ_ξ span T_xS, so dΦ_ξ^T annihilates the normal part of ∇U(x).

### Lemma 5: OK (check 3)
* (a) Density: area formula with h = 1_{Φ(A)}|·−N|^{1−s}f; |Φ(η)−N|^{1−s}λ^m = 2^{1−s}(1+|η|²)^{(s−1)/2}2^m(1+|η|²)^{−m}.
  Exponent (s−1)/2 − m < 0, so g ≤ 2^{m+1−s}‖f‖_∞; ν(ℝ^m) = ∫|y−N|^{1−s}dμ < ∞ as s−1 < m.
* Support: supp(g dη) = closure{g > 0} for continuous g; {g > 0} = Ψ({f > 0}∖{N}); Ψ is a homeomorphism of S∖{N}
  onto ℝ^m, so closure_{ℝ^m}Ψ(A) = Ψ(closure_S(A)∖{N}); and closure_S({f>0}∖{N}) = closure_S{f>0} = supp μ because
  {f > 0} is open and S has no isolated points. Correct, including the case N ∈ supp μ (unbounded supp ν).
  Proposition 6 indeed needs only supp ν ⊂ Ψ(supp μ∖{N}).
* (b): Lemma 4(ii) plus μ({N}) = 0. (c): V = a·(U∘Φ), a = (1+|ξ|²)^{(1−s)/2}, ∇a = (1−s)ξ(1+|ξ|²)^{−(s+1)/2},
  ∇(U∘Φ) = (s−1)dΦ_ξ^TT; dividing ∇V = (s−1)R^s_mν by s−1 gives (5.1). The bounds |ξ|(1+|ξ|²)^{−(s+1)/2} ≤ (1+|ξ|²)^{−s/2},
  |dΦ_ξ^TT| = λ|T|, U + 2|T| ≤ 2√2(U²/4 + |T|²)^{1/2} = 2√2|R^sμ| are correct. U ∈ C¹(ℝ^d) uses s < m (Lemma 0(b),
  β = m > s), as the constructor says.
* (d): (h∘Ψ)·w = 1_E for h = 1_{Ψ(E)}|Φ(·)−N|^{s−1}; the bound uses |Φ(η)−N| ≤ 2 and s > 1. OK.
* Consistency check (mine): for f ≡ 1, g = 2^{m+1−s}(1+|η|²)^{(s−1)/2−m} = U_σ·P_1 exactly, because
  (m+α)/2 = m + (1−s)/2 and U_σ(S^m) = 2^{m+1−s}/c_{m,α} (verified symbolically for m = 2 and numerically for m = 2, 3, 4, 6).
  Then Lemma 5(b) and (5.1) for f ≡ 1 are exactly the paper's (I0) and (I1) at t = 1, w = −ξ.

### Proposition 6: OK
ν ≠ 0 (ν(ℝ^m) = ∫|y−N|^{1−s}f dσ > 0), finite, (G_m) with m > s; each η ∈ supp ν is Ψ(x) with x ∈ supp μ∖{N}.

### Proposition 7: OK (check 5)
* Case 1 (r ≥ 1/8): μ(S) ≤ 2^{s−1}U(x_1) ≤ 2^s|R^sμ(x_1)| ≤ 2^sΛ ≤ 2^s(8r)^sΛ.
* Case 2 (r < 1/8, x_0·N ≤ 0): |x_0−N|² = 2 − 2x_0·N ≥ 2; for y ∈ E = S ∩ B(x_0,2r), |y−N| ≥ √2 − 2r > √2 − 1/4 > 1, so
  E ⊂ S∖{N} and |Ψy − Ψx_0| < 2·2r/(1·√2) = 2√2r < 4r. B(x,r) ⊂ B(x_0,2r) and μ lives on S, so
  μ(B(x,r)) ≤ μ(E) ≤ 2^{s−1}ν(Ψ(E)) ≤ 2^{s−1}ν(B̄(Ψx_0,4r)) ≤ 2^{s−1}4c_gΛ(4r)^s = 2^{3s+1}c_gΛr^s.
* Case 3: ρ(x) = x − 2x_{m+1}e_{m+1} is a linear isometry of ℝ^d with ρS = S, ρ_*σ = σ, ρ_*μ = (f∘ρ)σ;
  R^sμ′(ρz) = ρR^sμ(z) since K(ρw) = ρK(w); supp μ′ = ρ supp μ, so Λ′ = Λ; μ′(B(ρx,r)) = μ(B(x,r)); (ρx_0)·N < 0.
  Case 2 for μ′ (with its own projected measure from N and Proposition 6 for μ′ with Λ′ = Λ) gives the bound.
* 2^{3s+1} ≤ 2^{4s} for s ≥ 1. The balls B(x,r) are in ℝ^d with x arbitrary (not necessarily on the (m+1)-plane);
  the argument only uses x_0 ∈ S ∩ B(x,r). OK.

### Lemma 8 (thickening): OK (check 6)
The paper's Lemma "thickening" (main.tex lines 189-199) assumes exactly the hypotheses of Lemma "continuity" (finite,
compact support, (G_β) with β ∈ (s,d]); for μ = fσ this holds with β = m and is listed explicitly there. It gives
ν_δ ∈ 𝒜_d, ‖R^sν_δ − R^sν‖_∞ ≤ ω(δ), sup|R^sν_δ| → sup|R^sν|, and sup_{supp ν_δ}|R^sν_δ| ≤ sup_{supp ν}|R^sν| + 2ω(δ).
θ_{ν_δ} ≤ θ_ν by Tonelli (ν_δ(B(x,r)) = ∫φ_δ(z)ν(B(x−z,r))dz). Theorem E(a) (main.tex line 129-133: 0 < s < d,
μ ∈ 𝒜_d) applied to ν_δ, then δ → 0. OK.

### Theorem 9: OK
Λ < ∞ (Lemma 0(a), n = d, β = m); Λ > 0 because |R^sμ(x)| ≥ U(x)/2 ≥ 2^{−s}μ(S) > 0 on supp μ; Proposition 7;
Lemma 8 with ν = μ, β = m ∈ (s,d]. The statement "s ≥ m−1 is used only in Lemma 2 (and 2′)" is accurate.

### Corollary 10: OK (check 7)
* (a) s = 1: the paper's Theorem D (main.tex lines 121-127) is stated for exactly this class (round S ⊂ ℝ³, f ≥ 0
  continuous, f ≢ 0, μ = fσ), constant 19.2.
* 0 < s < 1: EN18 Thm 2.3 (quoted above) gives C*(d,s) < ∞ on 𝒜_d for every d. μ = fσ satisfies the hypotheses of
  Lemma "continuity" with β = m ∈ (s,d] (listed there), so the "Consequently" clause of Lemma "thickening" gives
  C*(d,s) ≥ sup|R^sμ|/Λ provided Λ > 0. Λ > 0: for x ∈ S, (y−x)·x = −|y−x|²/2 holds for every s, so
  x·R^sμ(x) = −U(x)/2 with U(x) = ∫|x−y|^{1−s}dμ > 0 (here 1−s > 0 and μ ≠ 0 has no atoms); the integral defining
  R^sμ(x) converges absolutely (s < 1 < m). So |R^sμ| ≥ U/2 > 0 on supp μ. OK.
* (b) as (a) without (D); s = 1 is not claimed for m ≥ 3 or d ≥ 4, correctly.

### Proposition 11: OK
Rotate x to −N (orthogonal maps of ℝ^{m+1}, extended by the identity, preserve the class and Λ). Ψ(−N) = 0, λ(0) = 2,
(5.1) at ξ = 0 gives |R^s_mν(0)| = 2|T(x)|; Lemma 2 and Lemma 5(a),(c) give 2|T(x)| ≤ 2√2Λ. Lemma 5(b) at x = −N:
U(x) = V(0); Lemma 2′; V(Ψy) = 2^{1−s}|y−N|^{s−1}U(y) ≤ U(y) (|y−N| ≤ 2, s > 1); U ≤ 2|R^sμ| on S. Hence
|R^sμ(x)|² ≤ 2Λ² + Λ² = 3Λ², and U(x) ≤ sup_{supp μ}U for every x ∈ S. OK. The scalar part is BDS Theorem 5 (above).

### Remark 13: OK
* The replacement for Lemma 2: χ_Rν ∈ 𝒜_m for large R, supp χ_Rν ⊂ supp ν, so C*(m,s) applies; the tail density is
  ≤ A(1+R)^{−γ} on {|η| ≥ R}, and |R^s_mτ_R| ≤ A(1+R)^{−γ}σ_{m−1}/(m−s) + τ_R(ℝ^m) → 0 uniformly (split at distance 1).
  Then sup|R^s_mν| ≤ C*(sup_{supp ν}|R^s_mν| + o(1)) + o(1).
* The projected density is ≤ 2^{m+1−s}‖f‖_∞(1+|η|²)^{(s−1)/2−m} ≤ A(1+|η|)^{−(2m+1−s)}, and γ = 2m+1−s > m.
* Lemmas 0, 1, 3, 4, 5, 8 and Proposition 7 hold for 1 < s < m (Lemma 3 needs only α > 1; for α > 2 nothing in it
  changes). Proposition 6 becomes sup|R^s_mν| ≤ 4C*Λ, ν(B̄(ξ,r)) ≤ 4C*c_gΛr^s; Proposition 7 gives
  θ_μ ≤ max(2^{4s}, 2^{3s+1}C*c_g)Λ ≤ 2^{4s}(1 + C*c_g)Λ, which is the stated constant. OK.

### Remark 12: VALID AS MATHEMATICS, status misstated (check 8; details in the section "Remark 12" above)
The asymptotics ρ_m(s) ~ 2Γ((m+1)/2)/(√πΓ(m/2)(m−s)) (Γ((m−s)/2) ~ 2/(m−s), Γ((m+1−s)/2) → √π) and c_g → π/ln 2 as
s ↓ 1 (m = 2) are correct. The lower bound C_sph ≥ (1+ρ_m(s)²)^{1/2} rests on the sphere-carried variant of
riesz-max-principle constructor_A Thm 4.7, which is hostile-audited only.

## Independent numerics in `code_audit_A/` (evidence only; started 01:16 PT, section written 01:33 PT, completed 02:17 PT)

Method (`audit_lib.py`), chosen to be independent of `code_A/`: sphere integrals at x ∈ S subtract f(x) and add
f(x) times the exact field of σ (R^sσ(x) = −B_sx, B_s = π2^{3−s}/(3−s), U_σ = 2B_s), composite Gauss-Legendre on
geometric panels in the geodesic radius, trapezoid in the azimuth; planar integrals are computed **directly in ℝ²** from
the explicit density g of Lemma 5(a) (nothing is pulled back to S), in polar coordinates about ξ with a smooth
partition of unity (polar about 0 for the far part) so that points with |ξ| up to 300 are resolved. Calibration with
f ≡ 1, where everything is known in closed form ((I0), (I1) at t = 1): sphere side exact by construction, planar side
relative error ≤ 2.4·10^{−8} (|ξ| ≤ 300). A first planar version without the partition of unity had 10% errors at
|ξ| = 60 (mass near the origin unresolved in the azimuth); it was fixed before any test run.

* `check_stereo.py` → `check_stereo_out.txt`: Lemma 4 (ii) identity, Φ∘Ψ = id, λ = |x−N|²/2 and conformality
  dΦ^TdΦ = λ²I on S^m for m = 2, 3, 5 (4000 random pairs): max errors 2.3·10^{−13}, 4.7·10^{−15}, 8.9·10^{−16},
  2.5·10^{−9} (central differences, step 10^{−6}). Area formula (iv) on S²: 1.1·10^{−16}. U_σ(S^m) = 2^{m+1−s}/c_{m,α}
  for m = 2, 3, 4, 6 and 6 or 7 distinct values of s each: worst relative error 8.6·10^{−16}.
* `check_lemma5.py` → `check_lemma5_out.txt` (densities: von Mises-Fisher κ = 4 about a generic axis; a C³ bump whose
  support contains N, so supp ν is unbounded; vMF near N + bump near −N + equatorial bump; s ∈ {1.25, 1.5, 1.75}; 23
  points per case: 14 random ξ in [−2.5, 2.5]², and |ξ| ∈ {5, 12, 40} in three directions, i.e. x within 0.05 of N):
  - Lemma 5(a), ν(ℝ²) = ∫|y−N|^{1−s}dμ: relative error ≤ 1.2·10^{−9};
  - Lemma 5(b): max relative error ≤ 7.8·10^{−8}; (5.1): max |LHS − RHS|/((1+|ξ|²)^{−s/2}(U + 2|T|)) ≤ 6.4·10^{−8};
  - normal component |x·R^sμ + U/2|/U ≤ 5.7·10^{−14};
  - Lemma 5(c): max |R^s_2ν|/(U + 2|T|) = 0.53 (claimed ≤ 1), max |R^s_2ν(ξ)|/|R^sμ(Φξ)| = 1.49 (claimed ≤ 2√2).
* `check_growth_pole.py` → `check_growth_pole_out_s150.txt` (s = 1.5; s = 1.2 and 1.85 in
  `check_growth_pole_out_s120_s185.txt`): caps centred at N (supp ν = {|η| ≥ 3.18} and {|η| ≥ 9.95}), an off-centre cap
  containing N, and a cap containing N plus an equatorial bump. ρ_2(s) closed form = ∫P_1|v| to 10 digits.
  12 runs (4 measures × s ∈ {1.2, 1.5, 1.85}):
  - Proposition 6: sup over the planar grid of |R^s_2ν|/Λ ≤ 0.264 (claimed ≤ 4).
  - Lemma 2′: sup_hole V − sup_{supp ν} V < 0 in all 12 runs.
  - Lemma 2 (16 directions): negative excess in the 9 runs with a single cap. For the cap + equatorial bump the coarse
    polar grid gave +0.078, +0.089, +0.085 (s = 1.2, 1.5, 1.85); `diag_lemma2_caseC.py` shows this is a sampling
    artifact (the bump's planar image, radius ≈ 0.3, held only a few grid points): at s = 1.5, sampling supp ν finely
    there gives sup_{supp ν} e·F = 0.368 against a locally maximized sup_hole e·F = 0.184 for the worst direction.
    With 809 sample points in supp ν and 536 in the hole, max over 16 directions of
    [sup_hole e·F − max(0, sup_{supp ν} e·F)] = −0.079, −0.185, −0.484 at s = 1.2, 1.5, 1.85
    (`diag_lemma2_caseC_out.txt`).
  - Lemma 3: both inequalities hold at every sampled (ξ, t) (lower: max of (2^{s−1}−1)t^{1−s}ν(B̄(ξ,t/2)) − D is
    ≤ −1.5·10^{−9}; upper: D ≤ 0.47·(s−1)Ltρ_2(s)); max ν(B̄(ξ,r))/r^s ≤ 0.18·c_gL (claimed ≤ c_gL).
  - Sphere level (grid lower bounds): θ_est/Λ ∈ [0.90, 0.98], sup_{grid in ℝ³}/Λ ∈ [1.07, 1.77] (C_θ = 186, 637, 4900
    and 1 + C_1C_θ > 10^5).
  - The coarse cap grid gave sup_S/Λ ∈ [1.0000, 1.0053]. `check_meridian.py` (fine meridian scan with the cap edge
    included, local refinement) gives, for the cap at N with chordal radius 0.6 at s = 1.2, Λ = 0.758514 at θ = 0.290
    (inside the cap) and sup_S = Λ: the excess was a coarse-grid underestimate of Λ (grid Λ = 0.755399).
* `check_meridian.py` → `check_meridian_out.txt`: caps at N (chordal radius 0.2, 0.6, 1.2; profile (1 − |y−N|²/r_0²)_+^p
  with p = 4, and p = 1, a Lipschitz edge), s ∈ {1.05, 1.2, 1.5, 1.85}: in every case the maximum of |R^sμ| over S is
  attained inside the cap and sup_S = Λ to 6 digits. Two of the 16 lines were reproduced by direct runs (Log, 02:17 PT).
* `check_prop11.py` → `check_prop11_out.txt` (non-axisymmetric: two caps 100° apart, two unequal antipodal caps, three
  small caps on the coordinate axes, a thin band; s ∈ {1.2, 1.5, 1.85}; Λ maximized over supp μ and sup_S over S with
  Fibonacci grids plus local refinement; final run 02:01-02:13 PT): sup_S|R^sμ|/Λ = 1.000000 and
  sup_S U/sup_{supp μ}U = 1.000000 in all 12 runs (proved: ≤ √3 and = 1). Where a refined maximizer over S was found it has f > 0, i.e. lies in supp μ. This is
  evidence that √3 might be replaced by 1 (the constructor's open question), nothing more.

## Remarks that need no fix

* `code_A`'s Lemma 5(b) check (agreement 2.3·10^{−15}) computes V by pulling the planar integral back to S² at the same
  nodes as U (`sphere_fields.py`, `potential_nu`), so it holds term by term through Lemma 4(ii) and does not test the
  density formula of Lemma 5(a). Its (5.1) check is a genuine integral test. The independent planar quadrature above
  tests Lemma 5(a), (b), (5.1), (c) directly. Numerics are evidence only and no proof uses them.
* Remark 14 (duality proof of the growth lemma) is correctly tagged [conditional]; nothing depends on it.
* Lemma 0(a) has the sharper |K − K^{(r)}| ≤ |z|^{−s} where the paper writes 2|z|^{−s}; both are correct.
* Constants were not chased.

## Verdicts (final, 02:03 PT)

* **Theorem 9: VALID.** No gap found in Lemmas 0-5, Propositions 6-7, Lemma 8 or the assembly; all imports (I0), (I1),
  Lemma "moments", Lemma "continuity", Lemma "thickening", Theorem E(a) are used within their stated hypotheses.
* **Corollary 10: VALID.** (D) covers exactly the class at s = 1; EN18 Thm 2.3 covers all of 𝒜_d for 0 < s < 1, and the
  transfer to fσ via Lemma "thickening" is legitimate (β = m ∈ (s,d], Λ > 0 from the normal component for every s).
* **Proposition 11: VALID.** Both the √3 bound and sup_S U = sup_{supp μ}U.
* **Remark 12: VALID WITH FIXES** (status, not mathematics). The sphere-carried lower bound has passed hostile audits only;
  it is not doubly verified, so only the upper bound should be recorded. Exact fixes:
  1. Remark 12 heading: replace "[proved, importing riesz-max-principle constructor_A Thm 4.7, VERIFIED in that target's
     AUDIT.md]" by "[proved, importing the sphere-carried proof of riesz-max-principle constructor_A Thm 4.7, which
     passed the hostile audit of that target and of this one but no blind reconstruction (that target's blind
     reconstruction used the tangent-plane variant; its AUDIT.md verifies the bound for C*(d,s) only); not doubly
     verified]".
  2. Ledger row R12: tag "[proved]" → "[proved; import hostile-audited only, not doubly verified]".
  3. §8, item (F): replace "The constant is of order (m−s)^{−1} as s ↑ m, which is the right order: the sphere-carried
     curvature-boost measures of riesz-max-principle constructor_A Thm 4.7 give the lower bound (1+ρ_m(s)²)^{1/2} for this
     class (the paper's proof of (C) uses a tangent-plane variant)." by "The constant is O((m−s)^{−1}) as s ↑ m." Until
     a blind reconstruction of the sphere-carried variant exists, the sheet records the upper bound only.
  With these fixes Remark 12 reads: the upper bound C_sph(m,d,s) = O((m−s)^{−1}) (from Theorem 9) is part of the
  verified claim; the matching lower bound (1+ρ_m(s)²)^{1/2} is correct as far as two hostile audits can tell but is
  not recorded.
* **Remark 13: VALID.**
* **Novelty: NEW AS FAR AS WE CAN TELL** (section "Literature and novelty"): no prior vector maximum principle for R^sμ
  on spheres was found (works citing ENV14, EN18, BDS 2014 through Dec 2026; arXiv; Eiderman's talk of 7 Dec 2026 still
  lists the general case as open). Known ingredients, to be credited: BDS 2014 Theorem 5 (scalar sphere maximum
  principle, which contains the scalar half of Proposition 11), the Kelvin/stereographic transform of Riesz potentials
  (M. Riesz 1938; BDS (54)-(57)), ENV14 §5 (growth lemma, m = 2) and §17 (in-plane maximum principle, compact support).

## Adjudication of blind A on B6 (2026-12-21 02:28 PT)

Read at the coordinator's request, after this audit closed: `blind_statements_A.md` (B6, line 68),
`blind_reconstruction_A.md` (md5 29c99fd3a55d1733181db3caa2a50e78) §0.2, Lemma 1.1, §2 (Lemmas 2.1-2.5, used by §7),
§7, §8.3, §9; `code_blind_A/b6_check.py` and `b6_check.txt`; the paper's Section 4 (main.tex lines 332-399).

**1. Theorem 7.1 is a correct and complete proof** of C_sph(m,d,s) ≥ (1+ρ_m(s)²)^{1/2} for m ≥ 2, d ≥ m+1, 1 < s < m,
inside the sphere class. No gap, no fix required. Checked by hand:
* Imports: [H](c),(d), [Tr] and [Sh](a) hold for m ≥ 1, 0 < s < m in ℝ^{m+1} ⊃ ℝ^m×{0} (main.tex line 334) and are used
  there (V ≅ ℝ^{m+1}, Π = ℝ^m×{0}); c_F > 0 is [Sh](a). H(−e_N) = N_0e_N uses H∘J = J∘H for J: x_N ↦ −x_N; this is not
  in [H](b) as stated but follows from the definition of H (J fixes the plane, K∘J = J∘K), as the blind shows inline.
* Class: ν_ε has a continuous compactly supported density on L, so Lemma 2.4(d) gives κ_ε ∈ 𝒮 and ν_{κ_ε,p} = ν_ε
  (ι∘ι = id); σ + bκ_ε has density ≥ 1, so its support is S.
* Lemma 2.5 (U), (★), (T) re-derived: |x'−ιy|^{1−s}|ιy−p|^{s−1} = |ιx'−y|^{1−s}|ιx'−p|^{s−1}; Dι = λ(I−2nn^T) is
  symmetric; the Π-part of z−p is z−x0. The C¹ potentials come from Lemma 1.1(c) (segments are null since β = m > 1).
* Step 1: κ_ε(S) ≤ 2^{1−s}|S^{m−1}|ε^s/s; sup_L U_{ν_ε} ≤ |S^{m−1}|ε is a correct use of the Hardy-Littlewood inequality
  (|ξ'−y|^{1−s} has rearrangement |y|^{1−s} because s > 1); far region |y−x0| ≥ √2. Step 2: (T) solved for Q_zT, with
  |F_{ν_ε}(z)| ≤ c_F·g(ε log(|z−x0|/r0)) + η(ε) and g = 0 for |z−x0| ≥ ε. Step 3: T_{κ_ε} ⊥ y on S, so there is no
  cross term. Step 4: x_ε = ι((1−r0)e_N) = ((2+r0)/(2−r0))e_N lies outside S; the e_N-component of (★) with n = e_N
  gives −e_N·R^sκ_ε(x_ε) ≥ 4^{−s}(2−r0)^{s+1}(N_0 − η(ε)) (U_{ν_ε} ≥ 0), and −e_N·R^sσ(x_ε) → A. Signs correct.
  Step 5: B = b2^{1−s}c_F is fixed, and the limit (A+ρB)/(A²+B²)^{1/2} equals (1+ρ²)^{1/2} at B = ρA.
* §9 weakest points: 1 (imports, ε bookkeeping) and 4 (C¹ potentials for (★)) are covered above; 2, 3 and 5 do not
  concern B6 (B2; unbounded supports, whereas ν_ε has compact support; the endpoint s = m−1 of Lemma 1.3).
* Numerics: the §8.3 table agrees with `b6_check.txt` to all printed digits, and the code implements the stated density
  f̃(θ) = (2tan(θ/2))^{s−2}g(ε log(2tan(θ/2)/r0))(2/cos(θ/2))^{1−s}cos(θ/2)^{−4} (re-derived here) and the point x_ε.
  A scratch check (nested adaptive quadrature in (θ,φ), with neither the closed forms nor the inversion identities;
  not saved, because only this section may be written) reproduces Λ/A, |R^sμ^ε(x_ε)|/A and the ratio to all printed
  digits at (s,ε) = (1.5,0.5): 3.19975, 5.16490, 1.61416; (1.5,0.25): 3.04027, 6.34844, 2.08811; (1.8,0.1): 7.49111,
  29.91853, 3.99387; (1.2,0.05): 2.06219, 4.20110, 2.03720. The convergence in ε is slow; this is evidence only.

**2. Doubly verified: yes.** The lower bound C_sph(m,d,s) ≥ (1+ρ_m(s)²)^{1/2} for 1 < s < m (the range claimed in
Remark 12) now has a hostile-audited proof (the sphere-carried variant of riesz-max-principle constructor_A Thm 4.7:
that target's hostile audit and my re-check above) and an independent blind reconstruction (blind A Thm 7.1, a
different construction made from the statements only), which I have also checked line by line. The upper bound
C_sph(m,d,s) = O((m−s)^{−1}) is Theorem 9 (C_θ = O(ρ_m(s)) and C_1(d,s) explicit and bounded in s; VALID above) and
B1 of the same blind reconstruction (C_sph ≤ 2^{s+1}ρ_m(s) + 2^s; not audited by me). So **C_sph(m,d,s) ≍ (m−s)^{−1}
as s ↑ m (fixed m ≥ 2, d ≥ m+1) can be recorded**, with the explicit lower bound (1+ρ_m(s)²)^{1/2} for all 1 < s < m.

**Effect on my Remark 12 verdict.** It stays VALID WITH FIXES, but the fixes now concern provenance only, and "record
the upper bound only" (STATUS line and Verdicts above, left unchanged) is withdrawn. Fixes 1-3 above are replaced by:
1. Remark 12 heading: replace "[proved, importing riesz-max-principle constructor_A Thm 4.7, VERIFIED in that target's
   AUDIT.md]" by "[proved, importing the sphere-carried proof of riesz-max-principle constructor_A Thm 4.7
   (hostile-audited there and here); independently reconstructed in this target's blind reconstruction A,
   Theorem 7.1]".
2. Ledger row R12: keep "[proved]"; in the source column replace "(passed hostile audit; see the caution in
   Remark 12)" by "(passed hostile audits); blind reconstruction A Thm 7.1 (independent proof)".
3. §8, item (F): no change needed; its sentence on the order (m−s)^{−1} is now correct as written.
