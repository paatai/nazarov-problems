# Blind reconstruction A — target `algebraic-variance` (problem N094), claims G1–G5

Curated by Paata Ivanisvili.

**Level 1** (statements only). Brief: `targets/algebraic-variance/blind_statements_A.md`.

## Reading record
Files opened, in order (repository paths unless marked /tmp):
1. `targets/algebraic-variance/blind_statements_A.md` (the brief).
2. `targets/ROLES.md`.
3. `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`.
4. `problems/N096-order-of-growth-of-var-n-f-n-bogomolny-schmit-n/problem.tex`.
5. `targets/kostlan-variance/AUDIT.md`.
6. `targets/kostlan-variance-lower/AUDIT.md`.
7. `targets/kostlan-variance/blind_reconstruction_A.md`, lines 1–437 (§§1–4 and the start of §5); cited below as **[KV]**.
8. `targets/kostlan-variance-lower/blind_reconstruction_A.md`, lines 1–330 (§§1–4); cited below as **[KVL]**.
9. Literature for the Bergman inputs, saved in /tmp only (`/tmp/blindA_src/`): Letendre, arXiv:1608.05658v5 (§3 and the
   bibliography); Dai–Liu–Ma, arXiv:math/0404494v2 (Proposition 3.1, Theorems 3.18 and 3.18′); Ma–Marinescu, arXiv:1310.3776 (§0 and
   §3.1, Theorems 0.1 and 3.1) and the preprint of the same paper in Math. Ann. 362 (2015) (introduction, Theorems 1 and 5,
   bibliography). A first download under a wrong arXiv number was a different paper and was not used.
10. `problems/N094-…/problem.tex` again (07:07 PT, for the wording of G5), and the brief again (grep only, setting and G5).
11. Literature for G5, saved in /tmp only (`/tmp/blindA_src/web/`, copied, never moved, from this session's tool-output folder):
    texts of Gayet–Welschinger arXiv:1207.1579, arXiv:1303.3035, arXiv:1307.5287 (and journal versions of the first and third);
    Fyodorov–Lerario–Lundberg arXiv:1404.5349; Lerario–Lundberg arXiv:1212.3823; Basu et al. arXiv:1911.13256; Letendre–Puchol
    (variance, r = n); M. Ancona's habilitation; D. Gayet's course notes; Lerario arXiv:2411.04705; Ancona–Gass–Letendre–Stecconi
    arXiv:2501.10226; McAuley arXiv:2601.04002; Nazarov–Sodin arXiv:2006.07730 and arXiv:1507.02017; Kişisel–Bayraktar
    arXiv:2604.18350; Chingangbam arXiv:2507.06255; Wigman arXiv:2206.10020; Beliaev–Muirhead–Wigman arXiv:1709.08961; Beliaev
    arXiv:2207.13448; and OpenAlex metadata and abstracts (`openalex_q1.json`, `abstracts_check.txt`, `kostlan_variance_check.txt`,
    `citers.tsv`). Searches: §8.2.
12. My own outputs: this file, `code_blind_A/tp_kostlan_check.py`, `code_blind_A/g5_openalex_citers.py`, and their outputs in /tmp.

Directory listings only (`ls`, no file opened): `targets/{kostlan-variance, kostlan-variance-lower, trig-variance, nodal-variance,
nodal-concentration}/` and `targets/algebraic-variance/`. The last listing shows `constructor_A.md`, `AUDIT.md` and
`audit_hostile_A.md`, none of which I opened. No other file under `targets/` was opened, and no planning note, `STATE.md`, `PROGRESS.md`
or git history was read. At 07:25 PT a read-only `git status --short` (to confirm that I wrote only my two paths) printed the names of
untracked files of other targets; none was opened.

## Status log (Pacific time)
- 06:45 start; brief, ROLES, sheets, audits of the two Kostlan targets read.
- 06:55 [KV] §§1–4 and [KVL] §§1–4 read; the plan is fixed (below).
- 07:00 Bergman-kernel statements checked in Letendre v5 §3 and Dai–Liu–Ma v2; writing begins.
- 07:01 §§0–2 saved; 07:02–07:06 §§3–7 (G1, G2, G3, G4) saved.
- 07:07–07:12 G5 searches and citation screen (§8.2); 07:13 numerics for Proposition TP (§9); 07:14–07:15 §§8–11 saved.
- 07:16–07:17 (B2) checked in the original Ma–Marinescu paper; §1 and TP(i) changed to the distance of X.
- 07:17–07:19 self-check of §§3–5 (no error found); Dai–Liu–Ma journal numbering confirmed; §10 revised.
- 07:22 reading record completed from the session log; §8.3 corrected (one paper had been listed twice under a wrong author) and
  completed (Muirhead–Wigman).
- 07:25 second pass over §2 and §§6–7: proof of Lemma A(a) corrected (apply (B1) with p = j for each order j; the statement is
  unchanged), and the wording of (B1) annotated. No other change.

## 0. Plan and verdict summary
The Kostlan proofs [KV] (upper bound) and [KVL] (lower bound, blinking ovals) are finite-dimensional arguments in which only three
inputs are specific to Kostlan's ensemble: (a) the explicit kernel near the diagonal (Bargmann–Fock limit in charts), (b) decay of
the kernel away from the diagonal, and (c) two-point non-degeneracy of (f, ∇f) uniform in the degree, down to the diagonal. For a real
projective manifold, (a) and (b) are supplied by Bergman-kernel asymptotics (§1), and I prove (c) from (a) and (b) (§2, Proposition
TP). The rest is redone with the changes forced by the general setting: the one-point covariance is only asymptotically the identity,
the real line bundle may be non-orientable, there is no antipodal pairing (so the jump is ≤ 1, not ≤ 2), and N_d must be shown to be
bounded for each fixed d by semialgebraic geometry instead of Milnor's bound.

| claim | verdict (level 1) |
|---|---|
| G1 | VALID (§§3–4) |
| G2 | VALID (§5), constants non-effective |
| G3 | VALID (§6), by a duality inequality \|Ω_d − N_d − b_0(ℝX)\| ≤ b_1(ℝX; 𝔽₂) |
| G4(a) | VALID (§7) |
| G4(b) | VALID (§7) |
| G5 | NEW AS FAR AS WE CAN TELL (§8) |

---

## 1. Setting, normalisation, Bergman-kernel inputs

**Notation.** M := ℝX, a compact smooth m-manifold without boundary (non-empty, possibly disconnected, possibly non-orientable); it is
the fixed set of the anti-holomorphic involution c_X, hence a totally real submanifold of real dimension m. g is the Kähler metric of
ω = (i/2)R^L, restricted to M; dV its volume. For x, y ∈ M, ρ_g(x, y) := d_X(x, y), the distance in X (this is the distance in (B2),
and it is finite also between different components of M). Since M is a compact embedded submanifold, there are δ_M > 0 and C such that
d_X(x, y) ≤ δ_M forces x, y into one component of M with d_X ≤ d_M ≤ d_X(1 + C d_X²), d_M the intrinsic geodesic distance of (M, g); so
at scales O(1/√d) (charts, Lemma A) the two distances agree up to a factor 1 + O(1/d). V_d := ℝH^0(X, L^d), D = D_d := dim V_d. E_d(x, y) is the
Bergman kernel of H^0(X, L^d) for the inner product ∫_X h^d(s, t) dV_X.

**(R1) Covariance.** Let (S_j) be an orthonormal basis of V_d. Since c_X^*dV_X = ±dV_X (as measures they agree) and c_L^*h = h̄, the
inner product of two real sections is real, H^0 = V_d ⊕ iV_d, and V_d ⊥ iV_d for Re⟨·,·⟩; so (S_j) is also a complex orthonormal basis
of H^0(X, L^d). Hence for x, y ∈ M, E[s_d(x) ⊗ s_d(y)] = Σ_j S_j(x) ⊗ S_j(y) = E_d(x, y), restricted to the real fibres ℝL^d_x ⊗ ℝL^d_y
(real sections take real values on M). This is Letendre's setting [Let, §2.3] with E the trivial line bundle.

**(R2) Real normal charts and frames** ([Let, §3.1], proofs there, which I read). c_X is an isometry of g, so exp_x maps T_xM to M for
x ∈ M; the Chern connection of (L, h) is real [Let, Lemma 3.4]; parallel transport along radial geodesics gives, for x ∈ M, a *real
unitary* local frame ζ_x of L over B_X(x, 2R_0) (R_0 > 0 fixed, 2R_0 below the injectivity radius) whose restriction to M is a unit
section of the real line bundle ℝL|_M. A remark used repeatedly: *on M, every real unit section ζ of ℝL is parallel in real
directions* (for v ∈ TM, ∇_vζ = a(v)ζ with a(v) real because the connection is real, and 0 = v|ζ|² = 2a(v)). Hence for a real section s,
writing s = φ ζ^d near x, ∇s = dφ ⊗ ζ^d along M, and the covariant Hessian is Hess_g φ ⊗ ζ^d. At a singular zero (s(p) = 0, ∇s(p) = 0)
the Hessian is intrinsic up to the sign of the frame.

**Bergman inputs** (hypotheses: X compact Kähler with Kähler form ω equal to (i/2) times the curvature of a positive real Hermitian line
bundle (L, h) with compatible real structures; E := trivial line bundle with trivial metric and real structure. All hold here).
- **(B1) Near-diagonal expansion.** [Let, Theorem 3.5 and Corollary 3.7], which is a weak form of Dai–Liu–Ma, J. Differential Geom. 72
  (2006) 1–41, Theorem 4.18′ (= Theorem 3.18′ of arXiv:math/0404494v2, which I read), and of Ma–Marinescu, *Holomorphic Morse
  inequalities and Bergman kernels* (Progress in Mathematics 254, 2007), Theorem 4.2.1. Statement used: there is C′ > 0, and for every p there is C_p,
  such that for all x ∈ M, k ≤ p, d ≥ 1 and z, w ∈ B_{T_xM}(0, R_0), read in the real normal chart and trivialisation at x,
  ‖D^k_{(z,w)}[E_d(z, w) − (d/π)^m e^{−d|z−w|²/2} κ(z)^{−1/2} κ(w)^{−1/2}]‖ ≤ C_p d^{m+p/2−1}(1 + √d(|z| + |w|))^{2m+6+p} e^{−C′√d|z−w|} + O(d^{−∞}),
  where κ is the density of dV_X in normal coordinates, κ(z) = 1 + O(|z|²) uniformly in x [Let, (3.6)], and O(d^{−∞}) is uniform in
  x, z, w. (For real z, w, |z|² + |w|² − 2⟨z, w⟩ = |z − w|².) This is Letendre's wording, with p in the exponent for every k ≤ p;
  for a derivative of order exactly k it is used with p = k, as in [Let, Corollary 3.7], giving the factor d^{m+k/2−1}.
- **(B2) Global exponential decay.** X. Ma, G. Marinescu, *Exponential estimate for the asymptotics of Bergman kernels*, Math. Ann.
  362 (2015) 1327–1347, Theorem 5 (holomorphic case of their Theorem 1) = Theorem 3.1 of arXiv:1310.3776 (with Theorem 0.1 there), which
  I read; also quoted as [Let, Theorem 3.9]. Hypotheses: (X, J, g^{TX}) complete Hermitian with bounded geometry (automatic for compact
  X), √−1 R^L(·, J·) > ε g^{TX}; the kernel is that of the projection onto H^0_{(2)}(X, L^d) = H^0(X, L^d) with respect to dv_X of g^{TX}.
  Take g^{TX} = the Kähler metric of ω = (i/2)R^L, so dv_X = ω^m/m! = dV_X and the kernel is exactly E_d. Statement: there are C′ > 0 and
  d_B such that for every k there is C_k with ‖E_d(x, y)‖_{C^k} ≤ C_k d^{m+k/2} e^{−C′√d d_X(x,y)} for all d ≥ d_B and x, y ∈ X, where
  ‖·‖_{C^k} is the sum of the norms of the derivatives of order ≤ k at (x, y) for the Chern and Levi-Civita connections. Restricted to
  M × M, derivatives along M are combinations of these with coefficients bounded by the second fundamental form of M, so the same bound
  holds with C^k(M × M) and ρ_g = d_X.
- **(B3) Diagonal.** [Let, Corollary 3.8]: E_d(x, x) = (d/π)^m (1 + O(1/d)) uniformly on M (also a consequence of (B1)).

[Let] = T. Letendre, *Variance of the volume of random real algebraic submanifolds*, Trans. Amer. Math. Soc. 371 (2019) 4129–4192,
arXiv:1608.05658v5 (Dec. 2019). One constant C′ > 0 serves in (B1) and (B2) (take the minimum).

**Rescaled chart.** For x ∈ M fix an orthonormal frame of T_xM ≅ ℝ^m and put E_x(v) := exp_x(v/√d). For a real section s let
F^x_s(v) := (π/d)^{m/2} ⟨s(E_x v), ζ_x^d(E_x v)⟩_{h^d} (frame sign fixed). The **normalised 1-jet** at x is
Û_s(x) := (π/d)^{m/2} (⟨s(x), ζ^d⟩, d^{−1/2}⟨∇_{e_i}s(x), ζ^d⟩)_{i ≤ m} ∈ ℝ^{m+1} (any real unit frame ζ at x and orthonormal frame (e_i);
changes of frames act by diag(±1, O), O orthogonal). By (R2), Û_s(x) = (F^x_s(0), ∇F^x_s(0)). The normalised Hessian is
Ĥ_s(x) := (π/d)^{m/2} d^{−1}⟨∇²s(x)(e_i, e_j), ζ^d⟩ = ∇²F^x_s(0) (normal coordinates, parallel frame). For y ∈ M write
ρ := ρ_d(x, y) := √d ρ_g(x, y) (rescaled distance).

---

## 2. Uniform local lemmas (my proofs)

**Lemma A (Bargmann–Fock limit in charts).** Let κ_{d,x}(v, w) := E[F^x(v) F^x(w)] for the Gaussian section s_d, and
κ_BF(v, w) := e^{−|v−w|²/2}. For every k and R′ ≥ 1 there are C = C(k, R′) and d_A(k, R′) such that for d ≥ d_A and all x ∈ M:
(a) ‖κ_{d,x} − κ_BF‖_{C^k(B̄(0,R′)²)} ≤ C/d;
(b) E_x is a diffeomorphism of B̄(0, R′) onto its image, the metric d·E_x^*g equals δ + O(|v|²/d) with all derivatives, so
    |v − w|(1 − C/d) ≤ ρ_d(E_x v, E_x w) ≤ |v − w|(1 + C/d) for |v|, |w| ≤ R′/2, and E_x(B(v, s)) ⊃ B_{ρ_d}(E_x v, s/2) for |v| ≤ R′/2, s ≤ 1;
(c) for y = E_x(w_0), |w_0| ≤ R′/2: (F^x(w_0), ∇F^x(w_0)) = T Û(y) with T = diag(±1, Q), ‖Q − O‖ ≤ C/d for an orthogonal O; in particular
    ‖T‖, ‖T^{−1}‖ ≤ 2.

*Proof.* (a) By (R1), κ_{d,x}(v, w) = (π/d)^m E_d(v/√d, w/√d) in the real normal trivialisation. For each order j ≤ k apply (B1)
with p = j (so the bound is the one for derivatives of order exactly j), z = v/√d, w = w/√d (admissible once R′/√d ≤ R_0). A
derivative of order j in (v, w) is d^{−j/2} times a derivative of order j in (z, w), so the error term contributes
≤ π^m C_j d^{−j/2} d^{j/2−1}(1 + 2R′)^{2m+6+j} + O(d^{−∞}) ≤ π^m (max_{j≤k} C_j) d^{−1}(1 + 2R′)^{2m+6+k} + O(d^{−∞}). Moreover e^{−|v−w|²/2}(κ(v/√d)^{−1/2}κ(w/√d)^{−1/2} − 1) is O(1/d)
in C^k(B̄(0, R′)²): κ is smooth with derivatives bounded uniformly in x (compactness), κ − 1 = O(|z|²), ∂κ = O(|z|), and each
v-derivative brings d^{−1/2}. (b) Normal coordinates: g_{ij}(z) = δ_{ij} + O(|z|²) with |z| ≤ R′/√d, uniformly in x; standard.
(c) F^x(w_0) = ±(π/d)^{m/2}⟨s(y), ζ_y^d⟩ because ζ_x(y) = ±ζ_y(y) (two real unit vectors of the line ℝL_y). Since ζ_x is parallel on
M (R2), ∂_{v_i}F^x(w_0) = (π/d)^{m/2} d^{−1/2}⟨∇_{u_i}s(y), ζ_x^d⟩ with u_i := d(exp_x)_{w_0/√d} e_i, and g(u_i, u_j) = δ_{ij} + O(1/d) by (b). ∎

Consequences (for d ≥ d_A(4, 4)): Â(x) := Cov Û(x) satisfies ‖Â(x) − I_{m+1}‖ ≤ C/d ≤ 1/2 (the BF values are Var F = 1,
Cov(F, ∇F) = 0, Cov(∇F) = I); the entries of Ĥ(x) have variance ≤ 4 (BF value ≤ 3); in particular the 1-jet map s ↦ Û_s(x) is onto
ℝ^{m+1} for every x ∈ M.

**Lemma B (normalised kernel and peak sections).** For d ≥ d_B and all x, y ∈ M:
(a) |k_d(x, y)| ≤ C e^{−C′ρ_d(x,y)}, where k_d(x, y) := E_d(x, y)/(E_d(x, x)E_d(y, y))^{1/2} (in unit frames; well defined up to sign);
(b) the cross-covariance B̂(x, y) := Cov(Û(x), Û(y)) satisfies ‖B̂(x, y)‖ ≤ C e^{−C′ρ_d(x,y)};
(c) for the normalised peak section φ_q := E_d(·, q)ζ^d(q)/E_d(q, q)^{1/2} (a unit vector of V_d, see §5) and every a:
    sup_{|v| ≤ 4, |α| ≤ a} |∂^α_v F^x_{φ_q}(v)| ≤ C_a e^{−C′(ρ_d(x,q) − 5)_+}.
*Proof.* (a) (B2) with k = 0 and (B3). (b) Each entry is (π/d)^m d^{−(|α|+|β|)/2} times a derivative of E_d of order |α| ≤ 1 in x and
|β| ≤ 1 in y; apply (B2) with k = |α| + |β|. (c) (B2) for E_d(·, q) and (B3) for the normalisation give
|∇^b φ_q(y)| ≤ C_b d^{b/2}(d/π)^{m/2} e^{−C′ρ_d(y,q)}; v-derivatives of F^x_{φ_q} are combinations of d^{−b/2}(π/d)^{m/2}∇^b φ_q
(b ≤ |α|) with coefficients bounded uniformly (Christoffel symbols in normal coordinates, R2), and ρ_d(E_x v, q) ≥ ρ_d(x, q) − 5 for
|v| ≤ 4 by Lemma A(b). ∎

**Packing.** There are c_M, C_M with c_M r^m ≤ Vol(B_M(p, r)) for r ≤ r_M and Vol(B_M(p, r)) ≤ C_M r^m for all r > 0, p ∈ M (compactness).
In rescaled units: if ρ_d(p_i, p_j) ≥ R ≥ 1 for i ≠ j and R/√d ≤ r_M, then #{j : ρ_d(x, p_j) < l} ≤ C(1 + l/R)^m for all x and l ≥ 0.
With Lemma B this gives, as in [KVL, (3.1)], for d ≥ d(R):
Σ_j |k_d(x, p_j)| ≤ C, Σ_j ‖φ_{p_j}‖_{(x)} ≤ C, and Σ_{j : ρ_d(p_j, p_i) ≥ R} ‖F^{p_i}_{φ_{p_j}}‖_{C^3(B̄(0,4))} ≤ C e^{−C′R/4} (R ≥ R_0),   (2.1)
where ‖μ‖_{(x)} := |Û_μ(x)| + ‖Ĥ_μ(x)‖ (normalised 2-jet norm). Also, for decreasing h ≥ 0 (layer-cake formula and the upper volume
bound): ∫_M h(ρ_d(p, q)) dV(q) ≤ m C_M d^{−m/2} ∫_0^∞ h(ρ) ρ^{m−1} dρ.   (2.2)

**Proposition TP (two-point non-degeneracy of (s_d, ∇s_d), uniform in d, down to the diagonal).** Put Σ̂(x, y) := Cov(Û(x), Û(y))
(a (2m+2)×(2m+2) matrix) and Ŝ(x, y) := Cov(Û(y) | Û(x)) = Â(y) − B̂^T Â(x)^{−1} B̂ (an (m+1)×(m+1) matrix).
(i) (*away from the diagonal*) For every r ∈ (0, 1] there are c(r) > 0 and d(r) such that λ_min Σ̂(x, y) ≥ c(r) whenever d ≥ d(r) and
    ρ_d(x, y) ≥ r.
(ii) (*near the diagonal*) There are ρ_0 ∈ (0, 1], c_0 > 0, d_1 such that for d ≥ d_1 and 0 < ρ_d(x, y) =: ρ ≤ ρ_0:
    λ_2(Ŝ(x, y)) ≥ c_0 ρ² and det Σ̂(x, y) ≥ c_0 ρ^{2m+6}.
(iii) Consequently there are c_* > 0 and d_* such that for d ≥ d_* and all x ≠ y in M: Σ̂(x, y) is positive definite and
    λ_2(Ŝ(x, y)) ≥ c_* min(ρ_d(x, y), 1)².

*Proof.* (i) Three ranges.
*Far range, ρ ≥ R_1.* By Lemma A, ‖Â(x) − I‖, ‖Â(y) − I‖ ≤ C/d, and by Lemma B(b), ‖B̂(x, y)‖ ≤ C e^{−C′ρ}. Hence
λ_min Σ̂ ≥ 1 − C/d − C e^{−C′R_1} ≥ 1/2 once R_1 and d are large (fixed R_1, depending only on (X, L, h)). This covers in particular
all pairs with ρ_g(x, y) ≥ R_1/√d, whatever their actual distance.
*Middle range, r ≤ ρ ≤ R_1.* Use the chart at x with R′ := 2R_1 + 2: for d large, d_X(x, y) ≤ R_1/√d ≤ δ_M puts y in the component of
x with d_M(x, y) ≤ (R_1 + 1)/√d (§1), so y = E_x(w_0) with r/2 ≤ |w_0| ≤ R_1 + 1 (Lemma A(b)). The chart
jets J := (F(0), ∇F(0), F(w_0), ∇F(w_0)) have covariance Σ^{ch}_d(w_0), a matrix of derivatives of κ_{d,x} of order ≤ 1 in each
variable, so ‖Σ^{ch}_d(w_0) − Σ^{BF}(w_0)‖ ≤ C(R_1)/d by Lemma A(a). Σ^{BF}(w) is continuous in w and positive definite for w ≠ 0:
the BF field has spectral measure N(0, I_m) (full support), and a vanishing combination a f(0) + b·∇f(0) + c f(w) + e·∇f(w) forces
a + i b·λ + (c + i e·λ) e^{iλ·w} ≡ 0 on ℝ^m; restricted to the lines λ = tŵ + μ (μ ⊥ w) the functions 1, t, e^{it|w|}, t e^{it|w|} are
linearly independent, which gives b·ŵ = e·ŵ = 0 and a + i b·μ = c + i e·μ = 0 for all μ ⊥ w, hence a = b = c = e = 0. So
λ_min Σ^{BF} ≥ c_1(r) > 0 on the compact annulus r/2 ≤ |w| ≤ R_1 + 1, and λ_min Σ^{ch}_d(w_0) ≥ c_1(r)/2 for d ≥ d(r). Since
(Û(x), Û(y)) = diag(I, T^{−1}) J with ‖T^{−1}‖ ≤ 2 (Lemma A(c)), λ_min Σ̂ ≥ c_1(r)/8.
So (i) holds with c(r) := min(1/2, c_1(r)/8).
(ii) Use the chart at x, y = E_x(w_0), w_0 = ρ′e, |e| = 1, ρ′ ∈ [ρ/2, 2ρ] (Lemma A(b)); F := F^x; Lemma A(a) with k = 8 and R′ = 4.
Uniform moment bounds: E|∂^αF(u)|² ≤ C for |α| ≤ 4 and |u| ≤ 1 (from ‖κ_{d,x}‖_{C^8} ≤ C).
*λ_2.* Let S^{ch} := Cov(J_{w_0} | J_0), J_0 := (F(0), ∇F(0)) = Û(x), J_{w_0} := (F(w_0), ∇F(w_0)) = TÛ(y). Then Ŝ = T^{−1}S^{ch}T^{−T},
so λ_2(Ŝ) ≥ λ_2(S^{ch})/‖T‖² ≥ λ_2(S^{ch})/4 (Ostrowski). By Cauchy interlacing, λ_2(S^{ch}) ≥ λ_min(S^{ch}_{∇∇}), with
S^{ch}_{∇∇} = Cov(∇F(w_0) | J_0). For a unit β ∈ ℝ^m, β^T S^{ch}_{∇∇} β is the squared L²-distance of β·∇F(w_0) to span J_0, which equals
that of β·(∇F(w_0) − ∇F(0)) = ρ′ β·Γ, Γ := ∫_0^1 ∇²F(τw_0) e dτ. Now ‖β·Γ − β·∇²F(0)e‖_{L²} ≤ C_3ρ′ (third derivatives), and
dist²(β·∇²F(0)e, span J_0) = Var(β·∇²F(0)e | F(0), ∇F(0)). For BF: Cov(∂_{ab}F, ∂_{cd}F) = δ_{ab}δ_{cd} + δ_{ac}δ_{bd} + δ_{ad}δ_{bc},
Cov(∂_{ab}F, F) = −δ_{ab}, Cov(∂_{ab}F, ∂_cF) = 0, so with e = e_1 (isotropy): Var(Σ_a β_a ∂_{a1}F) = |β|² + 2β_1², the covariance
with F is −β_1, with ∇F is 0; the conditional variance is |β|² + β_1² ≥ 1. By Lemma A this conditional variance (a continuous function of the
covariance of the 2-jet at 0, near the BF one, where Cov J_0 ≈ I is invertible) is ≥ 1/2 for d ≥ d_1. Hence
dist(β·Γ, span J_0) ≥ 2^{−1/2} − C_3ρ′ ≥ 1/2 for ρ′ ≤ (2^{−1/2} − 1/2)/C_3, and β^T S^{ch}_{∇∇} β ≥ ρ′²/4. So λ_2(Ŝ) ≥ ρ′²/16 ≥ ρ²/64.
*Determinant.* Divided differences: ψ := (F(0), ∇F(0), Θ, Γ) with Γ as above and
Θ := ρ′^{−3}[F(w_0) − F(0) − (ρ′/2) e·(∇F(0) + ∇F(w_0))]. The map J ↦ ψ is block-triangular with determinant ±ρ′^{−(m+3)}, so
det Cov(J) = ρ′^{2m+6} det Cov(ψ). With G(τ) := F(τe): Θ = −(2ρ′³)^{−1}∫_0^{ρ′} τ(ρ′ − τ) G‴(τ) dτ (Peano kernel of the trapezoid rule) and
∫_0^{ρ′} τ(ρ′ − τ)/2 dτ = ρ′³/12, so ‖Θ + G‴(0)/12‖ ≤ Cρ′ and ‖Γ − ∇²F(0)e‖ ≤ Cρ′ (fourth derivatives). Thus ψ = ψ⁰ + O(ρ′) in L² with
ψ⁰ := (F(0), ∇F(0), −∂_e³F(0)/12, ∇²F(0)e). Write V(·) for the Gram volume (so det Cov = V²). Under BF, the 2m+2 functionals in ψ⁰
correspond (with e = e_1) to the distinct monomials 1, λ_1, …, λ_m, λ_1³, λ_1λ_1, …, λ_1λ_m, linearly independent in L²(N(0, I_m)); so
V_BF(ψ⁰) =: V_0 > 0, independent of e by isotropy. By Lemma A, V_d(ψ⁰) ≥ V_0/2 for d ≥ d_1; by multilinearity and Hadamard's
inequality |V(ψ) − V(ψ⁰)| ≤ C′ρ′; so V(ψ) ≥ V_0/4 for ρ′ ≤ V_0/(4C′). Then det Cov(J) ≥ (V_0²/16)ρ′^{2m+6}, and
det Σ̂ = det Cov(J)/det(T)² ≥ c ρ^{2m+6}. Take ρ_0 := min of the two thresholds, divided by 2.
(iii) For ρ ≥ ρ_0, (i) with r = ρ_0 gives λ_min Σ̂ ≥ c(ρ_0), hence λ_min Ŝ ≥ c(ρ_0) (a Schur complement of a positive definite
matrix dominates λ_min of the matrix: (Ŝ)^{−1} is a diagonal block of Σ̂^{−1}). For ρ < ρ_0, use (ii). So c_* := min(c(ρ_0), c_0) and
d_* := max(d(ρ_0), d_1, d_A, d_B). ∎

*How the uniformity down to the diagonal is obtained*, in one sentence: away from the diagonal by exponential decay (B2) plus the
compactness of the Bargmann–Fock annulus (B1), and near the diagonal by Taylor expansion in the rescaled chart, where (B1) controls the
remainders uniformly and the Bargmann–Fock limit gives the needed one-point 2-jet and 3-jet non-degeneracy; λ_2 needs only the
conditional variance of the Hessian column ∇²F(0)e (Cauchy interlacing), while the determinant needs the 3-jet (divided differences).

---

## 3. The finite-dimensional structure (discriminant, jumps, variance identity)

This is [KV] §3 (itself the N096 scheme) redone for (X, L). I list each statement with the changes; where the [KV] proof applies
verbatim I say so (I checked those proofs line by line; they are dimension-free and use only the properties named).

**Coefficient space.** Fix an orthonormal basis (S_j) of V_d and put s_ξ := Σ_j ξ_j S_j, ξ ∈ ℝ^D; s_d = s_X with X ~ N(0, I_D). For
p ∈ M, with a local real unit frame ζ and an orthonormal frame (e_i) of T_pM, U_ξ(p) := (⟨s_ξ(p), ζ^d⟩, ⟨∇_{e_i}s_ξ(p), ζ^d⟩) =: M(p)ξ
(unnormalised 1-jet), A(p) := M(p)M(p)^T = Cov U_X(p), m_0(p) ∈ ℝ^D the first row of M(p) (so |m_0(p)|² = E_d(p, p) and
⟨m_0(p), m_0(q)⟩ = E_d(p, q) in the frames), Γ(p) := Cov(∇s_X(p) | s_X(p)) (the Schur complement A_{∇∇} − A_{∇0}A_{00}^{−1}A_{0∇}),
L_p := ker M(p), C_0(ξ) := {p ∈ M : U_ξ(p) = 0} (singular zeros), Δ := {ξ : C_0(ξ) ≠ ∅}, H_ξ(p) := (⟨∇²s_ξ(p)(e_i, e_j), ζ^d⟩) at
p ∈ C_0(ξ). N(ξ) := number of components of Z(s_ξ) ∩ M. Frame changes act by diag(±1, O) on U and by ±O^T(·)O on H; nothing below
depends on them. *Standing assumption in §§3–4: d ≥ d_* of Proposition TP*, so A(p) > 0 for all p (Lemma A) and [M(p); M(q)] has full
rank 2(m+1) for p ≠ q (TP(iii)).

**3.0 Boundedness of N for each fixed d (every d ≥ 1).** sup_ξ N(ξ) =: B(d) < ∞.
*Proof.* X is projective with an anti-holomorphic involution and L is ample with a compatible real structure, so (GAGA and Galois
descent; e.g. embedding by a real basis of ℝH^0(X, L^{k_0}) for k_0 with L^{k_0} very ample) X, L and c are algebraic and defined over
ℝ, and M = X(ℝ) is a compact real algebraic set. For x ∈ M pick k and a real section t ∈ ℝH^0(X, L^k) with t(x) ≠ 0 (real sections span
each fibre since H^0 = V ⊗ ℂ, and L^k is globally generated for large k). U_t := X ∖ Z(t) is affine and c-invariant; for s ∈ V_d,
s^k/t^d is a regular function on U_t, real on real points, and Z(s) ∩ U_t = Z(s^k/t^d). Since ξ ↦ s_ξ^k/t^d is a polynomial of degree k
in ξ whose coefficients are regular functions, i.e. restrictions of polynomials in affine coordinates of U_t, the set
{(ξ, y) ∈ ℝ^D × (M ∩ U_t) : s_ξ(y) = 0} is real algebraic. Finitely many U_t cover M, so 𝒵 := {(ξ, y) ∈ ℝ^D × M : s_ξ(y) = 0} is
semialgebraic. By Hardt's semialgebraic triviality theorem (Bochnak–Coste–Roy, *Real Algebraic Geometry*, Thm 9.3.2) there is a finite
partition of ℝ^D into semialgebraic sets over each of which the projection 𝒵 → ℝ^D is semialgebraically trivial; so the fibres
Z(s_ξ) ∩ M take finitely many homeomorphism types, each a semialgebraic set with finitely many components. ∎
(Only finiteness is used. If V_d = {0}, N is constant.)

**Lemma 3.1′.** W := {(p, ξ) ∈ M × ℝ^D : ξ ∈ L_p} is a smooth vector bundle of rank D − m − 1 over M, closed in M × ℝ^D; Δ = π(W) is a
closed cone; for ξ ∉ Δ, Z(s_ξ) ∩ M is a smooth closed hypersurface with finitely many components. *Proof:* [KV] Lemma 3.1, using
A(p) > 0 (constant rank) instead of A(p) = I.

**Lemma 3.2′ (area formula).** For every Borel g ≥ 0 on M × ℝ^D,
∫_{ℝ^D} Σ_{p ∈ C_0(ξ)} g(p, ξ) dH^{D−1}(ξ) = ∫_M ∫_{L_p} g(p, ξ) |det H_ξ(p)| (det Γ(p))^{−1/2} dH^{D−m−1}(ξ) dV(p).
*Proof.* As in [KV] Lemma 3.2, with F(p, z) := Σ_j z_j b_j(p), (b_j(p)) a local smooth orthonormal frame of L_p. At ξ = F(p, z):
∂_{z_j}F = b_j(p), and differentiating M(p)F(p, z) = 0 along v ∈ T_pM gives M(p)∂_vF = −(∂_v M)(p)ξ = −(0, H_ξ(p)v) (the derivative
of p ↦ U_ξ(p) at a singular zero; the frame-derivative terms vanish because U_ξ(p) = 0). So the L_p^⊥-component of ∂_vF is
X v := −M^T A^{−1}(0, H_ξ(p)v), and in the orthogonal splitting ℝ^D = L_p ⊕ L_p^⊥, DF = [[Y, I′], [X, 0]] with I′ an isometry onto
L_p; hence det(DF^T DF) = det(X^T X) (Schur complement), and X^T X = H (A^{−1})_{∇∇} H = H Γ^{−1} H by the block-inverse formula. So
the Jacobian is |det H_ξ(p)| (det Γ(p))^{−1/2}; conclude with the area formula exactly as in [KV]. ∎

**Corollary 3.3′.** (a) H^{D−1}(Δ ∩ B_R) ≤ C_d R^{D−1}; Δ is Lebesgue-null. (b) Δ_deg := {ξ : det H_ξ(p) = 0 for some p ∈ C_0(ξ)} is
closed and H^{D−1}-null. *Proof:* [KV] Cor. 3.3 (Γ(p) ≥ c_d > 0 on the compact M).

**Lemma 3.4′.** Δ_reg := {ξ ∈ Δ : C_0(ξ) = {p} is one point and det H_ξ(p) ≠ 0}, Δ_sing := Δ ∖ Δ_reg. Then H^{D−1}(Δ_sing) = 0.
*Proof.* [KV] Lemma 3.4 without the antipodal pairing: a point of Δ_sing ∖ Δ_deg has two distinct singular zeros p ≠ q (C_0 is finite
and non-empty), so it lies in π_3(W_2), W_2 := {(p, q, ξ) : p ≠ q, ξ ∈ L_p ∩ L_q}, a smooth vector bundle of rank D − 2(m+1) over the
2m-manifold {p ≠ q} by TP(iii); dim W_2 = D − 2, and a locally Lipschitz image of it is H^{D−1}-null. ∎

**Lemma 3.5′ (local structure).** Let ξ_0 ∈ Δ_reg, C_0(ξ_0) = {p_0}. There are a neighbourhood 𝒰 of ξ_0, a smooth p : 𝒰 → M with p(ξ)
the unique critical point of the local function ⟨s_ξ, ζ^d⟩ near p_0 (non-degenerate), and c(ξ) := ⟨s_ξ(p(ξ)), ζ^d⟩ such that
Δ ∩ 𝒰 = {c = 0} ⊂ Δ_reg, ∇c(ξ) = m_0(p(ξ)) ≠ 0, the unit normal is ν(ξ) := m_0(p(ξ))/|m_0(p(ξ))|, and 𝒰_± := 𝒰 ∩ {±c > 0} are
connected. *Proof:* [KV] Lemma 3.5 (implicit function theorem; ∇c = m_0(p(ξ)) + Dp^T·(gradient at a critical point) = m_0(p(ξ))),
with one point instead of an antipodal pair. Replacing ζ by −ζ multiplies c and ν by (−1)^d.

**Lemma 3.6 (isotopy).** [KV] Lemma 3.6, verbatim (a compact manifold with boundary, a smooth one-parameter family with 0 a regular
value of F_s and of F_s|_∂; the proof builds the vector field −(∂_sF)∇F/|∇F|² in charts and needs no dimension restriction). It applies
to the real line bundle case because all statements are local in charts where ℝL^d is trivialised by ζ^d.

**Lemma 3.7′ (jumps).** (a) N is locally constant on ℝ^D ∖ Δ. (b) Let ξ_0 ∈ Δ_reg with Morse index i at p_0 (in the frame ζ). Then
N ≡ N_± on 𝒰_±, and |N_+ − N_−| ≤ 1. If i = 0, then N_− = N_+ + 1 exactly (and if i = m, N_+ = N_− + 1). Jν is well defined on Δ_reg,
where J := N_+ − N_−.
*Proof.* (a) [KV] Lemma 3.7(a). (b) Put v_0 := m_0(p_0), k_0 := s_{v_0} (so ⟨k_0(p_0), ζ^d⟩ = |m_0(p_0)|² > 0) and
f_κ := s_{ξ_0} + κk_0. Then c(ξ_0 + κv_0) = κ|m_0(p_0)|² + o(κ), so N_± = N(f_{±κ}) for small κ > 0. Near p_0, ⟨k_0, ζ^d⟩ > 0 and
Z(f_κ) = {g = −κ} with g := ⟨s_{ξ_0}, ζ^d⟩/⟨k_0, ζ^d⟩, which has a non-degenerate critical zero of index i at p_0. Now follow [KV]
Lemma 3.7, Steps 1–3, with the single ball E := {|x| ≤ δ} in Morse coordinates (g = −|x′|² + |x″|², x′ ∈ ℝ^i) and M′ := M ∖ int E:
N(f_κ) = c_P + c_Q(κ) + |π_P ∨ π_Q(κ)|, where c_P and the partition π_P of the boundary labels induced by P_κ := Z(f_κ) ∩ M′ do not
depend on κ (Lemma 3.6 on M′), and c_Q(κ), π_Q(κ) are the corresponding data of Q_κ := Z(f_κ) ∩ E. Changing the sign of κ: for
i ∈ {0, m} only c_Q changes, by exactly 1 (for i = 0, Q_κ = {|x|² = −κ} is a small sphere for κ < 0 and empty for κ > 0, and there are no
boundary labels); for 2 ≤ i ≤ m − 2 nothing changes; for i ∈ {1, m − 1}, m ≥ 3, π_Q changes by one merge of two blocks; for i = 1,
m = 2, both pairings of the four boundary points are one split of the one-block partition. By the partition lemma (merging two blocks of
σ changes |τ ∨ σ| by 0 or 1), |N(f_κ) − N(f_{−κ})| ≤ 1 in all cases, and for i = 0, N(f_{−κ}) = N(f_κ) + 1, i.e. N_− = N_+ + 1. The
sign rule for ζ ↦ −ζ swaps 𝒰_± and multiplies ν by (−1)^d, so Jν is well defined. ∎

**Lemma 3.8′ (BV) and Theorem 3.9′ (variance identity).** N ∈ BV_loc(ℝ^D) with ∇N = Jν H^{D−1}⌊Δ_reg and
|∇N|(B_R) ≤ H^{D−1}(Δ ∩ B_R) ≤ C_d R^{D−1}. With X, X̃ independent standard Gaussian in ℝ^D, X^t := tX + (1 − t²)^{1/2}X̃, γ_t the
density of (X, X^t) and Φ(t) := E[N(X)N(X^t)]: Var N = ∫_0^1 Φ′(t) dt, Φ′ ≥ 0 on (0, 1), and for 0 < t < 1
Φ′(t) = ∬_{Δ_reg × Δ_reg} J(ξ)J(η) ⟨ν(ξ), ν(η)⟩ γ_t(ξ, η) dH^{D−1}(ξ) dH^{D−1}(η), with ⟨ν(ξ), ν(η)⟩ = ±k_d(p(ξ), p(η))
(the sign being absorbed by the sign rule for Jν).
*Proof:* [KV] Lemma 3.8 and Theorem 3.9 verbatim. They use only: sup N < ∞ (§3.0), Cor. 3.3′(a), Lemmas 3.4′, 3.5′, 3.7′, the heat
equation ∂_tγ_t = Σ_i ∂_{ξ_i}∂_{η_i}γ_t for the Mehler density, and Mehler's formula for Φ′ ≥ 0. The inner product of normals is
⟨m_0(p), m_0(q)⟩/(|m_0(p)||m_0(q)|) = E_d(p, q)/(E_d(p, p)E_d(q, q))^{1/2}. ∎

---

## 4. G1: Var N_d ≤ C d^{m/2}

**Lemma 4.0 (time integral; [KV] Lemma 2.5, elementary, proof checked).** If 0 ≤ λ_1 ≤ … ≤ λ_{m+1} ≤ 1 and
P(t) := Π_i(1 − t² + t²λ_i), then ∫_0^1 P(t)^{−1/2} dt ≤ 2^{m/2+1}(1 + λ_2^{−(m−1)/2}) (m ≥ 2). (On [0, 2^{−1/2}] every factor is ≥ 1/2;
on [2^{−1/2}, 1] substitute u = 1 − t²: the first factor is ≥ u, the others ≥ u + λ_2/2, and
∫_0^∞ u^{−1/2}(u + μ)^{−m/2} du ≤ (2 + 2/(m − 1))μ^{−(m−1)/2}.) Only λ_2 enters; the smallest eigenvalue costs the integrable u^{−1/2}.

**Proposition 4.1′ (Kac–Rice bound).** For d ≥ d_* and 0 < t < 1,
Φ′(t) ≤ (2π)^{−(m+1)} d^m ∬_{M×M} |k_d(p, q)| (Â_{00}(p)Â_{00}(q))^{1/2} det Σ̂_t(p, q)^{−1/2} Ê_t(p, q) dV(p) dV(q),
where Σ̂_t(p, q) := Cov(Û_X(p), Û_{X^t}(q)) = [[Â(p), tB̂], [tB̂^T, Â(q)]] and
Ê_t(p, q) := E[|det Ĥ_X(p)| |det Ĥ_{X^t}(q)| | Û_X(p) = 0, Û_{X^t}(q) = 0].
*Proof.* By Theorem 3.9′, |J| ≤ 1 and H^{D−1}(Δ_sing) = 0,
Φ′(t) ≤ ∬_{Δ×Δ} Σ_{p ∈ C_0(ξ)} Σ_{q ∈ C_0(η)} |k_d(p, q)| γ_t(ξ, η) dH^{D−1} dH^{D−1} (on Δ_reg each sum has exactly one term). Lemma 3.2′
in each variable (Tonelli) turns this into ∬_{M²} |k_d(p, q)| (det Γ(p) det Γ(q))^{−1/2} [∫_{L_p × L_q} |det H_ξ(p)||det H_η(q)| γ_t] dV dV.
Disintegration along the linear surjection T(ξ, η) := (M(p)ξ, M(q)η) (coarea formula for a linear map, as in [KV] Prop. 4.1):
∫_{ker T} φ γ_t dH = (det TT^*)^{1/2} p_{T(X, X^t)}(0) E[φ(X, X^t) | T(X, X^t) = 0], with det TT^* = det A(p) det A(q) and
p_{T(X,X^t)}(0) = (2π)^{−(m+1)} det Σ_t^{−1/2}, Σ_t := Cov(U_X(p), U_{X^t}(q)), non-degenerate for t < 1 (Cov(U(q) | U(p)) ≥ 0 gives
det Σ_t ≥ (1 − t²)^{m+1} det A(p) det A(q)). Since det A = A_{00} det Γ, the prefactor is (A_{00}(p)A_{00}(q))^{1/2}. Finally pass to
normalised quantities, Û = N_d U with N_d := diag((π/d)^{m/2}, (π/d)^{m/2}d^{−1/2}I_m) and Ĥ = (π/d)^{m/2}d^{−1}H: the factors are
A_{00} = (d/π)^m Â_{00}, det Σ_t^{−1/2} = (det N_d)² det Σ̂_t^{−1/2} with (det N_d)² = (π/d)^{m(m+1)} d^{−m}, and
|det H| = (d/π)^{m²/2} d^m |det Ĥ| at each point; the powers of d and π multiply to d^m. ∎

**Lemma 4.2′ (Hessian factor).** Ê_t(p, q) ≤ C_H := (2m − 1)!!(4m²)^m for d ≥ d_*, all p, q and t ∈ [0, 1).
*Proof.* [KV] Lemma 4.2: Cauchy–Schwarz, |det Ĥ| ≤ ‖Ĥ‖_F^m, conditional covariance ≤ unconditional (centred Gaussian conditioning),
E|G|^{2m} ≤ (2m − 1)!!(tr Cov G)^m, and Var Ĥ_{ij} ≤ 4 (Lemma A); X^t is standard Gaussian as well. ∎

**Theorem 4.3′ (G1 for d ≥ d_*).** Var N_d ≤ C_1 d^{m/2} with C_1 = C_1(X, L, h).
*Proof.* det Σ̂_t = det Â(p) det Â(q) P(t) with P(t) = Π_i(1 − t² + t²λ_i(S̃)), S̃ := Â(q)^{−1/2} Ŝ(p, q) Â(q)^{−1/2}, 0 ≤ S̃ ≤ I
(because 0 ≤ Ŝ ≤ Â(q)). As ‖Â − I‖ ≤ 1/2: det Â ≥ 2^{−(m+1)}, Â_{00} ≤ 3/2, and λ_2(S̃) ≥ (2/3)λ_2(Ŝ) (Ostrowski). By TP(iii),
λ_2(Ŝ(p, q)) ≥ c_* min(ρ_d(p, q), 1)². Lemma 4.0 then gives
∫_0^1 det Σ̂_t^{−1/2} dt ≤ 2^{m+1} 2^{m/2+1}(1 + (2c_*/3)^{−(m−1)/2} min(ρ_d, 1)^{−(m−1)}).
With Lemma B(a), Lemma 4.2′, Tonelli and Theorem 3.9′:
Var N_d = ∫_0^1 Φ′ ≤ C d^m ∬_{M×M} h(ρ_d(p, q)) dV(p) dV(q), h(ρ) := e^{−C′ρ}(1 + min(ρ, 1)^{−(m−1)}).
h is decreasing and ∫_0^∞ h(ρ)ρ^{m−1} dρ < ∞ (near 0 the integrand is ≤ 2), so by (2.2) the inner integral is ≤ C d^{−m/2}
uniformly in p, and Var N_d ≤ C d^m · Vol(M) · C d^{−m/2}. ∎
The near-diagonal region costs ∫_0 ρ^{m−1}ρ^{−(m−1)} dρ < ∞ in every dimension m ≥ 2, exactly as in [KV]; there is no antipodal region.

**4.4 All d ≥ 1.** For d < d_*, Var N_d ≤ B(d)² < ∞ by §3.0. Hence Var N_d ≤ C d^{m/2} for every d ≥ 1 with
C := max(C_1, max_{d < d_*} B(d)²). **G1: VALID.** (The constant is not effective: d_* comes from (B1), (B2) and the compactness in
TP(i), and B(d) from Hardt's theorem.)

---

## 5. G2: Var N_d ≥ c d^{m/2} for d ≥ d_0

**Route.** The blinking-oval proof of [KVL] §4 (Steps 1–8), transplanted. I state each step in the general setting; where the [KVL]
argument applies verbatim after the substitutions below, I say so (I checked [KVL] Steps 1–8 line by line). Substitutions:
- work on (M, g_d), g_d := d·g, with distance ρ_d, volume dV_d := d^{m/2}dV, orthonormal frames of g_d; the field is the normalised
  local function f := (π/d)^{m/2}⟨s, ζ^d⟩, so U_f = Û, H_f = Ĥ (§1); the chart at p is E_p(v) = exp_p(v/√d), F^p as in §1;
- [KVL] F1 (Cov U = I) becomes ‖Â − I‖ ≤ C/d ≤ 1/2 (Lemma A); F2 becomes Var Ĥ_{ij} ≤ 4; F3 (antipodal symmetry) is absent — every
  "pair ±p" of [KVL] becomes a single point and every jump "±2" becomes "±1"; F4 (N bounded) is §3.0; F5 (rotation invariance) is not
  needed (all bounds are uniform through Lemma A and compactness);
- [KVL] Lemma 3.1 → Lemmas 3.1′, 3.5′; Lemma 3.4′ → Lemma 3.4′ here; Lemma 3.5′ and (3.5′α) → Lemma 3.7′ (index 0: N_− = N_+ + 1);
  [KVL] Lemma A → Lemma A here (error C/d in C^k(B̄(0, 4)²)); Lemma B → Lemma B(c) (exponential instead of Gaussian decay); packing
  (3.1) → (2.1); Lemma C → TP(i) (det Σ̂ ≥ c(r)^{2m+2} for ρ_d ≥ r); ∫|φ_q| dV ≤ C → ∫_M |k_d(x, q)| dV_d(x) ≤ C, by Lemma B(a) and (2.2).
- Kac–Rice tools (KR), as in [KVL] §3: for fields that are, conditionally on finitely many auxiliary variables, Gaussian with C^∞ paths
  on finite-dimensional manifolds with boundary and with non-degenerate one-point laws with densities bounded on compacts: a.s. no
  degenerate zeros (Bulinskaya; Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, 2009, Prop. 6.5), and the Rice
  formula with equality, also with marks that are bounded and lower semicontinuous in the point and the path (ibid., Thms 6.2–6.4,
  applied in charts). [Theorem numbers of that book quoted from memory, as in [KVL].]

**Peak vectors.** For q ∈ M let Y(q) := m_0(q)/|m_0(q)| ∈ ℝ^D (sign fixed by a frame at q), so φ_q := s_{Y(q)} = E_d(·, q)ζ^d(q)/E_d(q, q)^{1/2},
‖φ_q‖ = 1, ⟨Y(p), Y(q)⟩ = ±k_d(p, q), and the normalised function of φ_q at x is ±k_d(x, q). In the chart at q,
Φ_q(v) := F^q_{φ_q}(v) = κ_{d,q}(v, 0)/κ_{d,q}(0, 0)^{1/2} → e^{−|v|²/2} in C^k(B̄(0, 4)) (Lemma A); so for d large, Φ_q ≥ 1/2 on B(0, 1),
Φ_q > 0 on B̄(0, 4), and C_Φ := sup ‖Φ_q‖_{C^3(B̄(0,4))} < ∞, uniformly in q.

**Step 1 (sites).** For R ≥ R_0 and d ≥ d(R), let p_1, …, p_k be a maximal family with ρ_d(p_i, p_j) ≥ R (i ≠ j). The balls B_{ρ_d}(p_j, R)
cover M, so k C_M (R/√d)^m ≥ Vol(M): k ≥ c′ R^{−m} d^{m/2}.

**Step 2 (exact decomposition).** 𝐘 := [Y(p_1) ⋯ Y(p_k)], 𝐘^T𝐘 = G with |G_{ij}| = |k_d(p_i, p_j)|; by Lemma B(a) and packing,
‖G‖ ≤ max_i Σ_j |G_{ij}| ≤ 1 + C e^{−C′R/2} ≤ 5/4 for R ≥ R_0. For δ ∈ (0, 1/2], Γ_1 := I − δ²𝐘𝐘^T ≥ I/2; X_1 ~ N(0, Γ_1),
ζ ~ N(0, I_k), ζ′_1, …, ζ′_k i.i.d. N(0, 1), all independent; X := X_1 + δ𝐘ζ ~ N(0, I_D), i.e. s = s_{X_1} + δΣ_j ζ_j φ_{p_j}.
Property (P): ½TT^T ≤ Cov(TX_1) ≤ TT^T for every linear T. (Verbatim [KVL] Step 2.)

**Step 3 (variance reduction).** Verbatim [KVL] Step 3 (law of total variance and first-order Hoeffding projections in the independent
ζ_j, conditionally on X_1; N is bounded by §3.0): with 𝓗_i := σ(X_1, ζ_i, ζ′_i), D_i := N(X) − N(X^{(i)}),
X^{(i)} := X + δ(ζ′_i − ζ_i)Y(p_i) ~ N(0, I_D):
Var N ≥ ½ Σ_i E[(E[D_i | 𝓗_i])²].   (5.1)

**Step 4 (path and jumps).** ξ(t) := X + tδ(ζ′_i − ζ_i)Y(p_i), g_t := s_{ξ(t)}, M_tot := #{(t, x) ∈ [0, 1] × M : U_{g_t}(x) = 0}.
*Claim 4.1′.* A.s. M_tot < ∞, ξ(·) meets Δ at finitely many times, each in Δ_reg (one singular zero), and |D_i| ≤ M_tot.
*Proof.* Condition on (ζ, ζ′_i); X has a density. (1) Lines meeting Δ_sing start in π^{−1}(π(Δ_sing)) (π the projection along the
direction of the line), Lebesgue-null because H^{D−1}(Δ_sing) = 0 (Lemma 3.4′). (2) Conditionally, (t, x) ↦ U_{g_t}(x) is a Gaussian
field on [0, 1] × M (an (m+1)-manifold) with values in ℝ^{m+1}, C^∞ paths, and one-point covariance ≥ ½Â(x) ≥ ¼I (Property (P)); by
(KR), E[M_tot | ζ, ζ′_i] = ∫∫ E[|δ(ζ′_i − ζ_i)k_d(x, p_i)| |det H_{g_t}(x)| | U_{g_t}(x) = 0] p_{U_{g_t}(x)}(0) dt dV_d(x) < ∞ (the
Jacobian of (t, x) ↦ U_{g_t}(x) at a zero is block-triangular with determinant ∂_t g_t(x) · det H_{g_t}(x)). So M_tot < ∞ a.s., and
the set of crossing times, each of which carries at least one singular zero, is finite. (3) At a crossing time ξ(t_k) ∈ Δ_reg, so by
Lemma 3.5′ the two one-sided pieces of the path lie in 𝒰_+ or 𝒰_−, and by Lemma 3.7′(b) the jump of N(ξ(t)) is 0 or ±1; between
crossing times N(ξ(t)) is constant (Lemma 3.7′(a)). ∎ (This replaces the semialgebraic argument of [KVL] Claim 4.1(3).)

**Step 5 (events).** Fix i, write E := E_{p_i}, F := F^{p_i}_{s_{X_1}} (a Gaussian function of X_1 on B̄(0, 4)), Φ := Φ_{p_i},
κ_0 := 3C_Φ + 1. Define T_i^0, v*, τ*, S_i, T_i, σ, L_i and M_out exactly as in [KVL] Step 5 (with "E_{p_i}(B(v*, r)) ∪ −E_{p_i}(B(v*, r))"
replaced by "E(B(v*, r))"). In particular L_i := {Σ_{j≠i} |ζ_j| ‖F^{p_i}_{φ_{p_j}}‖_{C^3(B̄(0,3))} > 1/4} is independent of 𝓗_i and
P(L_i) ≤ 4C e^{−C′R/4} by (2.1) and Markov; and P(S_i | X_1) ≥ c_S := 2P(Z ∈ [2, 3])² on T_i^0.
*Lemma D′ (local positive probability).* There are λ, Λ, c_T, δ_D > 0 and d_D (depending only on m and (X, L, h)) such that
P(T_i^0) ≥ c_T δ for δ ≤ δ_D, d ≥ d_D, all R ≥ R_0 and all i.
*Proof.* [KVL] Lemma D, (D0)–(D3), verbatim, with: in (D0), Σ_2(v) := Cov(F(v), ∇F(v), ∇²F(v)) satisfies
|Σ_2(v) − Σ_2^{BF}| ≤ C/d + Cδ² for |v| ≤ 1 by Lemma A (the BF 2-jet law does not depend on v) and by (2.1) (the correction
−δ² Σ_j J_2(F^{p_i}_{φ_{p_j}})(v)^{⊗2} coming from Γ_1); in (D2), the kernel derivatives of order ≤ 2(3 + s), s := ⌊m/2⌋ + 1, are bounded by
Lemma A and Lemma B(c) with (2.1). The BF computation in (D0) (given (F, ∇F) = (u, 0), ∇²F ~ −uI + W, W a non-degenerate Gaussian
symmetric matrix) is unchanged. ∎

**Step 6 (deterministic local analysis on T_i ∩ L_i^c).** Verbatim [KVL] Step 6 (a)–(c) for G_t := F^{p_i}_{g_t} = F + Ψ_t (strict
convexity on B(v*, r), the unique critical point v_t, c(t) := G_t(v_t) strictly monotone in the direction σ, exactly one zero t* of c).
(d) becomes: C_0(g_t) ∩ E(B(v*, r)) = {E(v_{t*})} if t = t* and ∅ otherwise (no antipodal copy). Consequences: on T_i ∩ L_i^c,
(i) M_tot = 1 + M_out; (ii) if M_out = 0 then D_i = σ.
*Proof of (ii).* If M_out = 0, the only singular zero along the path is p_0 := E(v_{t*}) at t = t*, with positive definite Hessian; so
ξ(t*) ∈ Δ_reg with Morse index 0 (in the frame ζ_{p_i}). Near ξ(t*), Lemma 3.5′ gives p(ξ(t)) = E(v_t) and c(ξ(t)) = c(t) (up to the
positive factor (d/π)^{m/2}). If σ = +1, ξ(t) ∈ 𝒰_− just before t* and ∈ 𝒰_+ just after, and N(ξ(t)) is constant on [0, t*) and on
(t*, 1]; by Lemma 3.7′, N_− = N_+ + 1, so D_i = N(ξ(0)) − N(ξ(1)) = 1. The case σ = −1 gives D_i = −1. (Geometrically: a small oval
around the background's local minimum near p_i disappears or appears.) ∎

**Step 7 (errors).** (E1) E[M_out 1_{T_i}] ≤ C_1 δ², C_1 = C_1(r); (E2) E[M_tot 1_{L_i}] ≤ C_2 δ P(L_i)^{1/2}. *Proof:* [KVL] Step 7
verbatim, with 𝒟 := {(v, t, x) ∈ B̄(0, 1) × [0, 1] × M : ρ_d(E v, x) ≥ r/2} and the non-degeneracy
det Cov(F(v), Ξ(v, t, x)) ≥ c_1(r) > 0 on 𝒟, Ξ := (∇F(v), U_{g_t}(x)), obtained from (P), Lemma A(c) (chart jets at E v versus Û) and
TP(i) with r/2 (λ_min Cov(Û_{X}(E v), Û_{X}(x)) ≥ c(r/2)); if x ∉ E(B(v*, r)) then ρ_d(E v*, x) ≥ r/2 by Lemma A(b). The factor
|∂_t g_t(x)| = δ|ζ′_i − ζ_i||k_d(x, p_i)| is integrated with ∫_M |k_d(x, p_i)| dV_d(x) ≤ C. ∎

**Step 8 (conclusion).** On T_i: on L_i^c ∩ {M_out = 0}, D_i = σ; on L_i^c ∩ {M_out ≥ 1}, |D_i − σ| ≤ 1 + M_tot = 2 + M_out ≤ 3M_out; on L_i,
|D_i − σ| ≤ 1 + M_tot. Since L_i is independent of 𝓗_i: |E[D_i | 𝓗_i] − σ| ≤ P(L_i) + Q_i on T_i, with
Q_i := 3E[M_out | 𝓗_i] + E[M_tot 1_{L_i} | 𝓗_i]. On T′_i := T_i ∩ {Q_i ≤ 1/4}, if P(L_i) ≤ 1/4, then |E[D_i | 𝓗_i]| ≥ 1/2. By Markov,
(E1), (E2): P(T_i ∖ T′_i) ≤ 4E[Q_i 1_{T_i}] ≤ 12 C_1 δ² + 4 C_2 δ P(L_i)^{1/2}.
Order of constants: λ, Λ, c_T, δ_D, d_D (Lemma D′); r := λ/(4Λ); κ_0, δ_6 (Step 6); C_1(r) (E1); c_S; δ := min{1/2, δ_D, δ_6, c_S c_T/(48 C_1)};
C_2 (E2); then R ≥ R_0 with 4Ce^{−C′R/4} ≤ min{1/4, (c_S c_T/(16 C_2))²}; finally d_0 above all thresholds (d_A for k ≤ 2(m + 4),
d(r/2) of TP(i), d_*, d_D, d(R) of Step 1 and of (2.1)). None of C_1, c_T, C_2 depends on R or on δ ≤ δ_D. Then
P(T_i ∖ T′_i) ≤ ¼c_S c_T δ + ¼c_S c_T δ ≤ ½P(T_i) (as P(T_i) ≥ c_S P(T_i^0) ≥ c_S c_T δ), so P(T′_i) ≥ ½c_S c_T δ, and by (5.1)
Var N_d ≥ ½ Σ_i ¼ P(T′_i) ≥ (1/16) c_S c_T δ k ≥ (1/16) c_S c_T δ c′ R^{−m} d^{m/2} =: c d^{m/2}   (d ≥ d_0).
**G2: VALID** (level 1), with non-effective constants (compactness in TP(i) and Lemma D′). With Gayet–Welschinger's
E N_d ≍ d^{m/2} (checked in §8.1), Var N_d ≍ d^{m/2} ≍ E N_d.

*Checks.* (Level symmetry s ↦ −s.) As in [KVL]: the sign of D_i is +σ at a local minimum and would be −σ at a local maximum; (5.1)
squares after conditioning on the background X_1, so these signs are not averaged. (Non-orientable ℝL^d.) Every argument in Steps 5–7 is
inside one chart, where ζ_{p_i}^d trivialises ℝL^d, or is a count of singular zeros (frame-free). (Uniformity in d.) Every local constant
comes from Lemma A (error C/d), Lemma B (exponential decay), (2.1), TP(i) and the one-point bounds; the number of sites is
≥ c′R^{−m}d^{m/2} with R independent of d.

---

## 6. G3: nodal domains

On ℝX the identity "domains = N + 1" of the sphere fails in general, but a deterministic bounded-difference inequality holds.

**Lemma 6.1.** Let M be a closed smooth manifold and Z ⊂ M a smooth closed hypersurface (possibly empty, components possibly one-sided)
with N components. Then Ω := b_0(M ∖ Z) satisfies Ω = N + b_0(M) − β with 0 ≤ β ≤ b_1(M; 𝔽₂).
*Proof.* Let G be the graph with one vertex per component of M ∖ Z and one edge per component Z_j of Z, joining the domains on the two
sides of Z_j (a loop if both sides lie in the same domain, in particular if Z_j is one-sided). Two domains lie in the same component of
M iff they are joined by a walk in G (follow a path in M transverse to Z; conversely adjacent domains are in one component of M), and
every component of M contains a domain; so b_0(G) = b_0(M). Euler's formula for graphs gives Ω − N = b_0(G) − b_1(G), i.e. β = b_1(G).
For a closed curve γ in M transverse to Z, the vector of mod-2 intersection numbers (#(γ ∩ Z_j) mod 2)_j ∈ 𝔽₂^N depends only on the
class of γ in H_1(M; 𝔽₂) (mod-2 intersection theory with a closed submanifold; no orientability is needed), and it is the edge set mod 2
of the closed walk of G traced by γ, hence a cycle of G. Conversely every cycle of G is traced by a closed walk, which lifts to a closed
curve in M crossing Z_j once per traversal of the edge j (domains are connected; a loop edge is traversed by a short arc crossing Z_j
once, closed up inside the domain). So H_1(M; 𝔽₂) maps onto the cycle space of G, and b_1(G) ≤ b_1(M; 𝔽₂). ∎

**G3.** Apply Lemma 6.1 to Z = Z(s_d) ∩ M for s_d ∉ Δ (a.s.): Ω_d = N_d + b_0(ℝX) − β_d, 0 ≤ β_d ≤ b_1 := b_1(ℝX; 𝔽₂), a constant of
(X, c_X). Hence Var β_d ≤ b_1²/4 and, by Minkowski's inequality in L²,
(Var N_d)^{1/2} − b_1/2 ≤ (Var Ω_d)^{1/2} ≤ (Var N_d)^{1/2} + b_1/2.
With G1, Var Ω_d ≤ 2 Var N_d + b_1²/2 ≤ C″ d^{m/2} for d ≥ d_*. For d < d_* (where Z(s_d) ∩ M need not be a hypersurface), Ω_d is
bounded by a deterministic constant: the complement {(ξ, y) ∈ ℝ^D × M : s_ξ(y) ≠ 0} of the semialgebraic set 𝒵 of §3.0 is semialgebraic,
and Hardt's theorem bounds the number of components of its fibres. So Var Ω_d ≤ C d^{m/2} for every d ≥ 1. With G2,
Var Ω_d ≥ (c^{1/2}d^{m/4} − b_1/2)² ≥ (c/4) d^{m/2} for d ≥ max(d_0, (b_1²/c)^{2/m}). **G3: VALID.**
(For ℝP^m, b_0 = b_1 = 1 and β_d = 1 exactly when Z has a one-sided component, i.e. for odd degree; on 𝕊^m, b_1 = 0 recovers
"domains = N + 1".)

---

## 7. G4: comparison with Kostlan's ensemble on 𝕊^m

Let π : 𝕊^m → ℝP^m be the double cover, f_n Kostlan's ensemble on 𝕊^m and Z_n ⊂ ℝP^m the zero set of the same form, so
Z(f_n) = π^{−1}(Z_n) (f_n(−u) = (−1)^n f_n(u)). Almost surely the form is outside the discriminant ([KV] Cor. 3.3(a); equally §3 here
with (X, L) = (ℂP^m, 𝒪(1))), so Z(f_n) and Z_n are smooth closed hypersurfaces. For a component C of Z_n, π^{−1}(C) → C is a double
cover, trivial (two components) iff the restriction to C of the generator a ∈ H^1(ℝP^m; 𝔽₂) (= w_1 of the tautological bundle)
vanishes, and connected otherwise. Hence, almost surely,
N(f_n) = 2N_n − P_n, P_n := #{components of Z_n with connected preimage}.   (7.1)

**(a) m = 2.** A component C is an embedded circle; π^{−1}(C) is connected iff [C] ≠ 0 in H_1(ℝP²; 𝔽₂) = π_1(ℝP²) = ℤ/2 (a loop lifts to a
loop iff it is trivial in π_1). Two disjoint circles cannot both be non-trivial, since the mod-2 intersection form of ℝP² has a·a = 1.
And Σ_C [C] = [Z_n] = n[ℝP¹]: Z_n is the transverse zero set of a section of the real line bundle γ^{⊗n} (γ tautological), whose
mod-2 Poincaré dual is w_1(γ^{⊗n}) = n·a. So P_n = 1{n odd} and N(f_n) = 2N_n − 1{n odd} a.s.; hence Var N(f_n) = 4 Var N_n.
**G4(a): VALID.**

**(b) m ≥ 3, n even ≥ 4.** Write x = (x′, x″), x′ = (x_0, x_1), x″ = (x_2, …, x_m), and for ε > 0 let Q_ε := |x″|² − ε|x′|². Its zero set
on 𝕊^m is T_ε := {|x′|² = 1/(1+ε), |x″|² = ε/(1+ε)} ≅ S^1 × S^{m−2}, connected because m − 2 ≥ 1, antipodally invariant, and regular
(on T_ε, ⟨∇Q_ε, x⟩ = 2Q_ε = 0, so ∇Q_ε ≠ 0 is tangent to 𝕊^m). Let F_0 := Q_1 Q_4 |x|^{n−4}, a form of degree n. Its zero set on 𝕊^m is
T_1 ⊔ T_4, and it is regular there (on T_1, ∇F_0 = Q_4∇Q_1 with Q_4 = −3|x′|² ≠ 0; similarly on T_4). So F_0 is off the discriminant,
Z(F_0) ⊂ 𝕊^m has two components and π(Z(F_0)) ⊂ ℝP^m has two components, each with connected preimage. For even n a form is an even
function, hence a function on ℝP^m, and the isotopy Lemma 3.6 applies on 𝕊^m and on ℝP^m alike; so the pair (N, N_n) is locally constant
off the discriminant and equals (2, 2) on a neighbourhood 𝒪_0 of F_0. Similarly F_1 := (x_1² + … + x_m² − εx_0²)|x|^{n−2} has zero set two small spheres around ±e_0 (one oval in ℝP^m, with
disconnected preimage), so (N, N_n) = (2, 1) on a neighbourhood 𝒪_1 of F_1. Kostlan's coefficient vector is a non-degenerate Gaussian
on the space of forms, so P(f_n ∈ 𝒪_0) > 0 and P(f_n ∈ 𝒪_1) > 0. On 𝒪_0 at least two (exactly two) components in ℝP^m have connected
preimage and 2N_n − N(f_n) = 2; on 𝒪_1 it is 0. So 2N_n − N(f_n) is not almost surely constant. **G4(b): VALID.**
(By (7.1), for m ≥ 3 the defect P_n is a genuinely random quantity; G1 and G2 for (ℂP^m, 𝒪(1)) and [KV], [KVL] give
Var N_n ≍ n^{m/2} ≍ Var N(f_n) separately, but not a fixed ratio.)

---

## 8. G5: novelty

**Verdict: NEW AS FAR AS WE CAN TELL.** I found no bound of order d^{m/2}, upper or lower, for Var N_d on a real projective manifold
of dimension m ≥ 2, nor for Kostlan hypersurfaces of ℝP^m. (For m = 1, N_d counts real zeros and Var N_d ≍ d^{1/2} is classical:
Dalmao, C. R. Math. 2015, for Kostlan; Ancona–Letendre, Ann. Henri Lebesgue 4 (2021), on real curves. The brief's setting has m ≥ 2,
where N_d is not a local functional.)

### 8.1 The Gayet–Welschinger input E N_d ≍ d^{m/2} (checked)
- *Upper.* D. Gayet, J.-Y. Welschinger, *Betti numbers of random real hypersurfaces and determinants of random symmetric matrices*,
  J. Eur. Math. Soc. 18 (2016) 733–772, arXiv:1207.1579, Theorem 1 of the arXiv text (Theorem 1.1 of the journal version): X a smooth
  real projective manifold of dimension n > 0, (L, h) a real holomorphic Hermitian line bundle of positive curvature; then for every i,
  limsup_d d^{−n/2} E(m_i) ≤ Vol_h(ℝX) e_ℝ(i, n−1−i)/√π, where m_i(ℝC_σ) is the i-th Morse number (≥ b_i). The Gaussian measure μ_ℝ
  comes from the L²-product built with h^d and a normalised volume form dx, and the authors state that the result does not depend on dx.
  With i = 0: E N_d ≤ E m_0 ≤ C d^{m/2} for d ≥ d_1.
- *Lower.* D. Gayet, J.-Y. Welschinger, *Lower estimates for the expected Betti numbers of random real hypersurfaces*, J. London Math.
  Soc. (2) 90 (2014) 105–120, arXiv:1303.3035, Corollary 1.0.3 (from Theorem 1.0.2), same hypotheses, μ_ℝ built with "any volume form
  dx": liminf_d d^{−n/2} E(b_i) ≥ exp(−2e^{70n}) Vol_h(ℝX). With i = 0: E N_d ≥ c d^{m/2} for d ≥ d_1.
- *Same ensemble.* Their density is π^{−D/2}e^{−‖σ‖²}; ours is the standard Gaussian for ∫_X h^d(s, t) dV_X. The two differ by the factor
  √2 and a constant normalisation of the volume form, which do not change the law of the zero set; the curvature normalisation only
  rescales Vol_h(ℝX). So E N_d ≍ d^{m/2} for our s_d (d ≥ d_1), and with G1–G2, Var N_d ≍ d^{m/2} ≍ E N_d.

### 8.2 Searches (Dec. 21, 2026, 07:07–07:12 PT)
- General web search, queries: "variance of the number of connected components random real algebraic hypersurface real projective
  manifold"; "Kostlan polynomial nodal components variance d^{m/2} Betti numbers random real hypersurface variance arXiv"; "Gayet
  Welschinger variance Betti numbers random real algebraic submanifolds"; "central limit theorem number of connected components random
  real algebraic hypersurfaces Kostlan variance 2025 2026"; "Nazarov Sodin Fluctuations in the number of nodal domains …"; "variance of
  the number of ovals of a random real plane curve Kostlan degree d"; plus look-ups of McAuley 2026, Wigman's survey and the
  Beliaev–Muirhead–Wigman RSW paper. (One search summary claimed that arXiv:1207.1579 proves a variance bound for Betti numbers; the full
  text contains "variance" only inside "invariance", so the claim is false.)
- OpenAlex: "variance number of connected components random real algebraic hypersurfaces" (first 25 of 1260 by relevance); from
  2023-01-01 on: "Kostlan variance connected components", "variance Betti numbers random real algebraic", "variance number of nodal
  domains real algebraic" (first 25 each); a fourth query hit the rate limit (HTTP 429) and was not retried.
- Citation screen, `code_blind_A/g5_openalex_citers.py`: all 218 works in OpenAlex citing at least one of Nazarov–Sodin 2016
  (asymptotic laws) and four Gayet–Welschinger papers (JLMS 2014, JEMS 2016, J. Inst. Math. Jussieu 2015, Crelle 2014). 79 of them
  have a title or abstract matching variance / fluctuation / second moment / central limit / concentration; I screened all 79 titles and
  read 12 abstracts and 4 full texts among them (the candidates that could concern component counts on compact or algebraic spaces).
- The arXiv API returned no entries from this machine (not counted as evidence).
- Full texts grepped for "variance": both Gayet–Welschinger papers above and their *Expected topology* paper (J. Inst. Math. Jussieu 14
  (2015)); Fyodorov–Lerario–Lundberg (J. Geom. Phys. 95 (2015)) and Lerario–Lundberg (IMRN 2015); M. Ancona's habilitation *Topology and
  geometry of random projective submanifolds* (defended Feb. 7, 2025; variance results only for volumes, and its list of open questions
  asks only whether lim d^{−n/2}E(b_i) exists); A. Lerario, *What is… random algebraic geometry?*, arXiv:2411.04705 (Remark 11 lists
  variances and CLTs only for volumes and real zero counts); M. McAuley, arXiv:2601.04002 (stationary fields on ℝ^d; manifolds named only
  as a possible route); Nazarov–Sodin, J. Math. Phys. 61 (2020) (𝕊² only, Var ≥ L^σ with an unquantified σ > 0); Beliaev–Muirhead–
  Wigman, arXiv:1709.08961 (RSW for Kostlan, no variance result); D. Beliaev, arXiv:2207.13448 (variance lower bounds only for planar
  Euclidean fields); I. Wigman, arXiv:2206.10020 (local functionals); Kişisel–Bayraktar, arXiv:2604.18350 (expectations; its
  "variance" hits are "invariant"); P. Chingangbam, arXiv:2507.06255 (cosmology, heuristic).

### 8.3 What is in print (closest results)
- *Expectations of N_d (b_0):* Gayet–Welschinger (above); Fyodorov–Lerario–Lundberg 2015; Wigman, Anal. PDE 14 (2021) 1797–1816
  (refines the Gayet–Welschinger lower bound for Kostlan).
- *Second moments of local quantities on real projective manifolds:* Letendre, Trans. AMS 371 (2019) (variance of the volume, of order
  d^{r−n/2}, 1 ≤ r < n); Letendre–Puchol, Indiana Univ. Math. J. 68 (2019) (r = n); Ancona–Letendre 2021 (m = 1); Armentano–Azaïs–
  Dalmao–León (Kostlan systems); Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226 (cumulants of zero-set volumes and of critical-point
  counts for stationary fields on ℝ^d; by Ancona's habilitation, Chapter 4, they give the moments of the volume of random real
  algebraic submanifolds).
- *Second moments of component counts:* order-of-volume results exist only for stationary fields on ℝ^d (Beliaev–McAuley–Muirhead:
  Probab. Math. Phys. 3 (2022), Ann. Probab. 2024, Ann. Inst. Henri Poincaré 61 (2025); McAuley 2026). On compact manifolds there are
  only Nazarov–Sodin 2020 (𝕊², Var ≥ L^σ), the exponential concentration of Nazarov–Sodin 2009 for spherical harmonics (giving
  Var ≲ n^{4−2/15}), and concentration results for arithmetic waves (Rozenshein 2017) and Laplace eigenfunctions (Priya, Ann. Inst.
  Henri Poincaré 2026). For Kostlan's ensemble on the sphere, Muirhead–Wigman (Probab. Theory Related Fields, 2025) bound the volume
  fluctuations of the giant component of supercritical excursion sets, which is not a component count at level 0. None of these
  concerns N_d on real projective manifolds, and none is of order d^{m/2}. Bounds of type o((E N_d)²) or
  O(d^m (log d)^C) may be derivable (law of large numbers; low-degree approximation), but these are not of order d^{m/2} either.
- In-house and not in print: [KV] and [KVL] (Kostlan's ensemble on 𝕊^m). G1–G2 here cover ℝP^m directly, as (ℂP^m, 𝒪(1)).

*Limits of the search:* OpenAlex lags on 2026 preprints, I had no arXiv full-text search, and one query was rate-limited. A result in
a paper whose abstract does not mention variance could have been missed.

---

## 9. Numerics (evidence only), `code_blind_A/`

`tp_kostlan_check.py` (run with `nice -n 10`, one thread): Proposition TP for (ℂP^m, 𝒪(1)), i.e. Kostlan's ensemble on ℝP^m, whose
two-point covariance of (f, n^{−1/2}∇f) is explicit (K = ⟨x, y⟩^n). Minima over ρ-bins (200 points per bin, ρ = √n·dist ≤ √n π/2):

| m | n | ρ ∈ [0.02, 0.1) | [0.1, 0.5) | [0.5, 1) | [1, 3) | [3, 10) |
|---|---|---|---|---|---|---|
| 2 | 16 / 100 / 10⁴ | λ₂(Ŝ)/ρ² ≥ 0.93 / 0.99 / 0.99 | ≥ 0.84 / 0.88 / 0.88 | ≥ 0.61 / 0.63 / 0.63 | λ_min Σ̂ ≥ 0.016 / 0.018 / 0.019 | λ_min Σ̂ ≥ 0.91 / 0.90 / 0.90 |
| 2 | 16 / 100 / 10⁴ | det Σ̂/ρ^{10} ≥ 0.059 / 0.078 / 0.064 | ≥ 0.043 / 0.055 / 0.058 | ≥ 0.016 / 0.019 / 0.020 | | |
| 3 | 16 / 100 / 10⁴ | λ₂(Ŝ)/ρ² ≥ 0.93 / 0.99 / 0.99 | ≥ 0.84 / 0.88 / 0.88 | ≥ 0.61 / 0.63 / 0.63 | λ_min Σ̂ ≥ 0.016 / 0.018 / 0.019 | λ_min Σ̂ ≥ 0.91 / 0.90 / 0.90 |
| 3 | 16 / 100 / 10⁴ | det Σ̂/ρ^{12} ≥ 0.055 / 0.077 / 0.064 | ≥ 0.036 / 0.048 / 0.051 | ≥ 0.010 / 0.012 / 0.013 | | |

For ρ ≥ 10, λ_min Σ̂ = 1.000 (up to 10⁻³), and λ₂(Ŝ)/min(ρ, 1)² ≥ 0.61 over the whole range for every n tested. This agrees with TP(i)–(iii)
uniformly in n (the constants c_0 = 1/64 etc. of §2 are far from sharp). `g5_openalex_citers.py` is the citation screen of §8.2
(output kept in /tmp).

---

## 10. Weakest points
1. **Far-range estimates rest on (B2).** I checked (B2) in the original (Ma–Marinescu, arXiv:1310.3776, Theorems 0.1 and 3.1). Two
   steps are routine but are mine: passing from derivatives on X to derivatives along M (second fundamental form), and using the
   distance of X instead of the intrinsic distance of ℝX (§1; it matters only when ℝX is disconnected, where the intrinsic distance is
   infinite). Every far-range estimate (TP(i), Lemma B, (2.1), the off-diagonal part of G1, the decoupling of bumps in G2) uses (B2)
   with derivatives up to order 3 in each variable.
2. **Adapting the verified Kostlan machinery.** §3 reuses [KV]'s finite-dimensional lemmas where they do not involve the kernel. The
   changes I made and proved myself are: the area formula with the factor (det Γ)^{−1/2}, which after disintegration gives Â_00^{1/2};
   the jump bound 1 (no antipodal pairs, possibly non-orientable ℝL^d); and boundedness of N_d at fixed d via Hardt triviality. By
   07:19 PT I had re-derived the Jacobian of Lemma 3.2′, the coarea step and the power count d^m of Proposition 4.1′, the factorisation
   of det Σ̂_t used in Theorem 4.3′, and the case analysis of Lemma 3.7′, and found no error. An independent check of these steps is still
   the most useful next step.
3. **G2 is the longest chain:** [KVL] Steps 1–8 with the substitutions listed in §5. Claim 4.1′ (finitely many discriminant crossings
   along the switching path, via E M_tot < ∞) replaces a semialgebraic argument; it needs the one-point 2-jet of s_d to be onto, which
   Lemma A gives for d ≥ d_A. Constants are non-effective (d_0 comes from compactness in TP(i) and from Lemma D′).
4. **TP(ii) uses (B1) in C⁸ on balls of radius 4/√d.** The Dai–Liu–Ma expansion gives every order, uniformly in the base point. I
   read the statement in arXiv v2 (Theorem 3.18′). The journal numbering (Theorem 4.18, 4.18′) is confirmed by Ma–Marinescu's
   citation "[7, Theorem 4.18]", where [7] is Dai–Liu–Ma, J. Differ. Geom. 72 (2006) 1–41.
5. **G5 is a search result, not a proof.** It is limited as described at the end of §8.3.
6. G3 and G4 are elementary (mod-2 intersection theory, coverings, explicit examples); I see no risk beyond routine checking.

---

## 11. Final verdicts (level 1)

| claim | verdict |
|---|---|
| G1 | **VALID**: Var N_d ≤ C d^{m/2} for all d ≥ 1 (§§2–4) |
| G2 | **VALID**: Var N_d ≥ c d^{m/2} for d ≥ d_0, constants non-effective (§5); with §8.1, Var N_d ≍ d^{m/2} ≍ E N_d |
| G3 | **VALID**: \|Ω_d − N_d − b_0(ℝX)\| ≤ b_1(ℝX; 𝔽₂) deterministically, so G1–G2 transfer (§6) |
| G4(a) | **VALID**: N(f_n) = 2N_n − 1{n odd} a.s. for m = 2 (§7) |
| G4(b) | **VALID**: explicit open sets of forms with 2N_n − N(f_n) = 2 and = 0, for m ≥ 3, even n ≥ 4 (§7) |
| G5 | **NEW AS FAR AS WE CAN TELL** (§8) |

Two-point non-degeneracy of (s_d, ∇s_d), uniformly in d down to the diagonal, is Proposition TP (§2). Far from the diagonal it comes
from exponential decay (B2). In the middle range it comes from positive definiteness of the Bargmann–Fock two-point matrix on a
compact annulus plus (B1). Near the diagonal it comes from Taylor expansion in rescaled charts under (B1), using the Bargmann–Fock
2-jet (for λ₂) and 3-jet (for the determinant).
