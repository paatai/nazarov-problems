# Blind reconstruction B, level 2 — lemma statements only (target ad-regular-zbar-kernel, problem N053)

Allowed reading: `NOTE.md` §§1–3, the source `data/src/P094/`, `blind_statements_B.md` (the claims S1–S5), the previous blind reconstruction
`blind_reconstruction_B.md` with `code_blind_B/` (it proved S1 and S5, and stalled on S2 at "the fixed-point field is not a coboundary"),
this file, and published literature (Chousionis–Mattila arXiv:1012.2281 = CM; Mattila–Melnikov–Verdera 1996 = MMV; Hurewicz–Wallman;
Cotlar's inequality for non-homogeneous CZ operators, e.g. Tolsa's book). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`,
`code_B/`, `audit_hostile_B.md`, `code_hostile_B/`, and their git history.

Setting as in `blind_statements_B.md`: S_j(z) = r_j L_j z + b_j, SSC, Σ r_j = 1, μ = H¹|_E normalised (μ(E) = 1), E not in a line,
K(z) = z̄/z². For a word w: S_w, E_w = S_w(E), fixed point x_w, r_w, L_w, and the "twist" ε_w defined by K(S_w a − S_w b) = r_w^{−1} ε_w(K(a − b))
(ε_w is multiplication by ω^{−3} if L_w is the rotation by ω, composed with complex conjugation if L_w is a reflection). W_0 = {w : ε_w = id}.
CM fixed-point integral: Φ(w) = ∫_{E∖E_w} K(x_w − y) dμ(y).

## Level 2: Theorem B (finite linear group G = ⟨L_j⟩) — prove each statement

**L1 (CM criterion for words in W_0).** If w ∈ W_0 and Φ(w) ≠ 0, then ‖T*_K 1‖_{L²(μ)} = ∞, hence (Cotlar) sup_ε ‖T_{K,ε}‖ = ∞. Rotations and
reflections are allowed in the IFS. (Check which steps of CM's proof of their Theorem 2.3 use the absence of rotations, and replace them; only
moduli are needed in the cylindrical maximal operator.)

Assume from now on, for contradiction, that Φ(w) = 0 for every w ∈ W_0, and let J, J′ be two words such that S_J, S_{J′} are positive
homotheties (S_J(z) = v_J + r_J(z − v_J), and likewise J′) with centres v_J ≠ v_{J′} (e.g. J = j^{|G|}, J′ = k^{|G|}, j ≠ k).

**L2 (cone fields).** Put F_J(q) = ∫_{E∖E_J} K(q − y) dμ(y) and G_J(q) = Σ_{l≥1} [F_J(S_J^l q) − Φ(J)] for q ∈ E (uniformly convergent).
Then (a) G_J(S_u v_J) = −∫_{E∖E_u} K(S_u v_J − y) dμ(y) for every u ∈ W_0; (b) G_J − G_{J′} is constant on E.

**L3 (cone measure and bianalytic extension).** With μ_0 = μ|_{E∖E_J}, ν_J := Σ_{m∈ℤ} r_J^m (S_J^m)_* μ_0 is a positive measure with
ν_J|_E = μ, of linear growth at v_J, supported on C_J ∪ {v_J}, C_J = ∪_{n≥0} S_J^{−n}(E); C_J^ext := C_J ∖ E is closed and at positive distance
from E; and G̃_J(z) := ∫_{C_J^ext} [K(z − y) − K(v_J − y)] dν_J(y) converges for z ∉ C_J^ext, equals G_J on E, is bianalytic
(A(z) + z̄ B(z), A, B holomorphic) on ℂ ∖ C_J^ext, and is in L¹_loc(ℂ).

**L4 (rigidity).** A real-analytic function on an open set U ⊃ E that vanishes on E (E self-similar, not in a line) vanishes on every
component of U meeting E; and ℂ ∖ (C_J^ext ∪ C_{J′}^ext) is connected.

**L5 (recovering the measure).** ∂²_{z̄} K = −π ∂_z δ_0 in D′(ℂ). Consequently, if G̃_J − G̃_{J′} is a.e. constant on ℂ, then ν_J = ν_{J′}.

**L6 (the cones differ).** ν_J ≠ ν_{J′} (e.g. via the commutator S_J S_{J′} S_J^{−1} S_{J′}^{−1}, a translation, and H¹(E ∩ ℓ) = 0 for every
line ℓ; or via an exposed point of conv E fixed by a homothety word).

**Theorem B** follows: some w ∈ W_0 has Φ(w) ≠ 0, so T_K is unbounded (L1). Also prove the real-kernel version for finite G: every
Re(aK + bC) ≠ 0 is unbounded (Corollary B′; the analogue of L1 for real kernels uses words with L_w = id).

## Level 3: Theorem B∞ (any linear group) and all kernels in span{K, K̄, C, C̄}

**M1.** For x ∈ E let T^{(n)}1(x) = ∫_{E∖E_{x|n}} K(x − y) dμ(y). If T_K is bounded on L²(μ) then B := sup_{x,n} |T^{(n)}1(x)| < ∞; and
T^{(n)}1 = F + U T^{(n−1)}1 with F(x) = ∫_{E∖E_{x_1}} K(x − y) dμ, (Ug)(x) = ε_{x_1}(g(σx)).

**M2 (Livšic step).** If B < ∞, there is a Lipschitz h̃ on E with h̃ = F + U h̃ everywhere on E (bounded measurable solution from Cesàro means
and weak-* limits; then Lipschitz regularity along backward orbits, using Lusin's theorem and ergodicity of the natural extension).

**M3 (spiral cones).** For a word J with L_J a rotation by ω_J (S_J(z) = v_J + r_J ω_J (z − v_J), χ_J = ω_J^{−3}):
Σ_{l≥1} χ_J^{−l}[F_J(S_J^l z) − Φ(J)] = h̃(v_J) − h̃(z) on E, and L3 holds verbatim with the same positive ν_J. Taking J = j², J′ = k² (j ≠ k),
L4–L5 give ν_J = ν_{J′}, and a translation-subgroup argument (commutators and their conjugates by S_J^n) gives a contradiction.

**M4 (rotation averaging).** If G is infinite and T_k is bounded for k = aK + bC + cK̄ + dC̄, then T_{aK}, T_{bC}, T_{cK̄}, T_{dC̄} are bounded;
MMV excludes b, d ≠ 0 (E is purely unrectifiable), and M1–M3 exclude a, c ≠ 0. Hence every non-zero kernel in the span is unbounded.
