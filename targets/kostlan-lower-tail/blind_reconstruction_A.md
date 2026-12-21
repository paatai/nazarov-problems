# Blind reconstruction A — target `kostlan-lower-tail` (N095(b), lower tail for Kostlan's ensemble)

Curated by Paata Ivanisvili.

Role: blind reconstructor, level 1 (statements only, from `blind_statements_A.md`). Read: the brief, `targets/ROLES.md`, the
sheets N095 and N094, `paper/nodal-concentration-bf/`, `targets/nodal-concentration-bf/`, `targets/kostlan-variance/`, and the
literature. Not read: any other file in `targets/kostlan-lower-tail/`, `targets/SIXTH_PASS_CANDIDATES.md`.

Started: Mon Dec 21 01:48 PST 2026.

## Status log
- 01:48 PST — file created. Plan: (1) literature (NS16 tameness hypotheses and Theorems 1, 3; BMR20 Cor. 2.18; ANW Thm 2.9;
  RV19; McAuley 2026); (2) a finite-range decomposition of Kostlan's field (K3) — my planned route is a white-noise
  representation of Kostlan's field on C^{m+1} with Gaussian intensity, truncated to a cone around the complex line through x;
  (3) transfer of the planar lower-tail argument (K1) to the sphere, with the Nazarov–Sodin integral-geometric sandwich in
  place of a tiling; (4) K2 by Pitt's theorem; (5) K0 via NS16 Theorem 3 (and the exact Edelman–Kostlan count for m = 1);
  (6) numerics as evidence only.
- 02:05 PST — literature check done (§2); K3 written with complete proofs (§3). Next: K1 (§5), K0 (§4), K2 (§6).
- 02:19 PST — §4 (K0), §5 (K1) and §6 (K2, including odd n) written and re-checked. Numerics (evidence only) running in
  `code_blind_A/`: K3 checks done, m = 2 persistence done, m = 1 counts running. Next: §7 numerics, §8 verdicts.
- 02:26 PST — §7 (numerics) and §8 (verdicts, weakest points) written; larger m = 1 runs (n = 576, 1024 lower tail;
  n = 100 persistence) still running, to be added to §7.
- 02:35 PST — larger m = 1 runs added to §7. Done. Verdicts: K0 VALID, K1 VALID, K2 VALID (odd n: §6.2), K3 VALID,
  K4 VALID (as far as a literature search goes).

## 0. Conventions

- S^m ⊂ R^{m+1}; vol = Riemannian volume; d(x,y) = arccos(x·y) (geodesic distance); δ(x,y) = arccos|x·y| =
  min(d(x,y), d(x,−y)) (projective angle). B(x,ρ) = open geodesic ball, V_m(ρ) = vol B(x,ρ), ω_m = Lebesgue measure of
  the unit ball of R^m. Since 2t/π ≤ sin t ≤ t on [0,π/2]: V_m(a) ≤ ω_m a^m for all a ≥ 0 and V_m(b) ≥ (2/π)^{m−1}ω_m b^m
  for 0 ≤ b ≤ π/2.
- f = f_n is Kostlan's field, K_n(x,y) = (x·y)^n. For a continuous u and an open U, Z(u) = u^{−1}(0), N(u) = number of
  components of Z(u), N(u;U) = number of components of Z(u) contained in U. Crit_μ(u;K) = {p ∈ K : |u(p)| ≤ μ and
  |∇u(p)| ≤ μ}. B_R = {u ∈ R^m : |u| < R}.
- Scaled gnomonic charts. For x ∈ S^m and an orthonormal frame e = (e_1,…,e_m) of x^⊥ put
  ψ_{x,e}(u) = (x + n^{−1/2} Σ u_i e_i)/(1 + |u|²/n)^{1/2}, u ∈ R^m.
  It is a diffeomorphism of R^m onto the open hemisphere H_x = {y : x·y > 0}, ψ_{x,e}(B_R) = B(x, arctan(R/√n)), and
  dψ_{x,e}(0) = n^{−1/2}·(isometry). The covariance of f∘ψ_{x,e} is, for all x and e,
  K^♯_n(u,v) = ((1 + u·v/n) / ((1+|u|²/n)(1+|v|²/n))^{1/2})^n.
  "n^{−k/2}∂_{v_1}…∂_{v_k}H(x)" means ∂_{v_1}…∂_{v_k}(H∘ψ_{x,e})(0) (the brief allows charts adapted to the scale 1/√n).
- F_BF = Bargmann–Fock field on R^m, covariance e^{−|u−v|²/2}; ν_BF its Nazarov–Sodin constant (NS16 Thm 1, S = unit ball).

## 1. Imported results, with the exact hypotheses that are checked where they are used

- [NS1] NS16 (arXiv 1507.02017) Theorem 1. F continuous Gaussian translation-invariant on R^m, spectral measure ρ with
  (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) no atoms, (ρ3) not supported on a linear hyperplane. Then there is ν ≥ 0 such that for every
  bounded open convex S ∋ 0, N_S(R;F)/vol S(R) → ν a.s. and in L¹; ν > 0 under (ρ4). For F_BF: ρ has the density
  (2π)^{m/2} e^{−2π²|λ|²} (NS16's convention Fμ(t) = ∫e^{2πiλ·t}dμ), so (ρ1)–(ρ3) hold, and 0 ∈ spt ρ gives (ρ4)
  (NS16 App. C.2). So ν_BF > 0, and E N(F_BF; B_R)/(ω_m R^m) → ν_BF.
- [NS3] NS16 Definitions 1–6 and Theorem 3 (tame ensembles on manifolds). Checked chart by chart in §4.
- [NS7] NS16 Lemmas 6–7 (§5.3–5.4). For a normalized continuous Gaussian f on an open U ⊃ B̄_{R+1} ⊂ R^m with
  (i) K ∈ C^{2,2}(U×U), max_{|α|≤2} max_{x∈B̄_{R+1}} ∂_x^α∂_y^αK(x,y)|_{y=x} ≤ M_* and (ii) inf_{B̄_{R+1}} det C_x ≥ κ_*
  (C_x = covariance of ∇f(x)): a.s. 0 is not a critical value of f (Lemma 6), and for every δ > 0 there is τ > 0, depending
  only on δ, R, M_*, κ_*, with P{min_{B̄_R} max(|f|,|∇f|) < τ} < δ (Lemma 7).
- [BT] Borell–TIS (Adler–Taylor 2007, Thm 2.1.1): for a centred Gaussian family (X_t)_{t∈T}, T countable, sup X_t < ∞
  a.s.: E sup X_t < ∞ and P{sup X_t − E sup X_t > u} ≤ exp(−u²/(2 sup_t Var X_t)).
- [Hf] Hoeffding's lemma: X ∈ [0,M] ⇒ E e^{λ(X−EX)} ≤ e^{λ²M²/8}.
- [Pitt] Pitt (Ann. Probab. 10 (1982) 496–499): a Gaussian vector with nonnegative covariances is associated;
  [EPW] Esary–Proschan–Walkup (Ann. Math. Statist. 38 (1967)): for associated vectors and increasing events A_1,…,A_k,
  P(∩A_i) ≥ ∏P(A_i).
- [GCI] Royen's Gaussian correlation inequality (2014; exposition Latała–Matlak 2017): for a centred Gaussian measure μ on
  R^d and symmetric convex closed K, L: μ(K∩L) ≥ μ(K)μ(L). Used only for odd n (§6.3).
- [CM] Cameron–Martin with symmetry: for a centred Gaussian measure μ with Cameron–Martin space H, h ∈ H and a symmetric
  Borel set B: μ(B + h) ≥ e^{−‖h‖²_H/2} μ(B) (write μ(B+h) = e^{−‖h‖²/2}∫_B e^{−ℓ_h}dμ and average x ↦ ±x:
  ∫_B cosh(ℓ_h)dμ ≥ μ(B)).
- [Mo] Morrey: for p > m there is C_{m,p} with sup_Q|φ| ≤ C_{m,p}(‖φ‖_{L^p(Q)} + ‖∇φ‖_{L^p(Q)}) for every C¹ function
  on a neighbourhood of a closed unit cube Q ⊂ R^m. I use p = 2m+2.
- [KC] Kolmogorov–Chentsov (continuity and tightness criteria), Prokhorov, Skorokhod's representation (Polish spaces).
- [P] The planar paper `paper/nodal-concentration-bf/main.tex`: Lemma 3.1 (stability), Corollary 3.2 (locality,
  superadditivity, lower semicontinuity, measurability), Lemma 4.1 (few bad boxes), Lemma 2.6 (Hoeffding over residue
  classes), Proposition 5.1 (mean). They are restated below in the form used (R^m, weights, non-lattice index sets) with the
  points where the planar proofs need a change.

## 2. Literature check (K4)

What I looked at (arXiv full texts in /tmp, plus searches):
- BMR20 = Beliaev–Muirhead–Rivera, arXiv 1811.08169 v3 (Ann. Probab. 48 (2020), no. 6, 2845–2893). Corollary 2.18 (lower
  concentration for super-additive topological counts of the Kostlan ensemble on S^d that satisfy an LLN, e.g. the number
  of components of {f_n = 0}): P{N_n(B)/(n^{d/2}Vol B) ≤ c_N − ε} ≤ c_1 e^{−c_2 n^{d/(d+2)}} for all n ≥ 1. Confirmed:
  speed n^{d/(d+2)} (n^{1/2} for d = 2), strictly below n^{d/2} for every d ≥ 1.
- RV19 = Rivera–Vanneuville, arXiv 1711.05009 (Quasi-independence for nodal lines): "The analogue of Theorem 1.2 is known
  for these polynomials (see [NS16]), but the concentration inequality (1.1) is not known (neither from below nor from
  above)"; they only hope that their method gives the lower concentration "with n = √d".
- NS16 §2 (after the spherical-harmonics example): "We were unable to prove the exponential concentration for other
  ensembles considered here … Even in the univariate case, the question about the exponential concentration in Theorem 1
  remains open".
- McAuley, arXiv 2601.04002: for general Euclidean fields only "somewhat weaker lower concentration bounds" [55, 12].
- Muirhead–Wigman, "The giant component of excursion sets of spherical Gaussian ensembles" (arXiv 2406.09659, PTRF 194
  (2026)): concentration of the volume of the giant excursion component for Kostlan on S² (speeds n^{1/2} and n), not of
  nodal component counts. Relevant to K3: their Proposition 3.5 is a finite-range approximation of Kostlan's ensemble on S²,
  but only on compact subsets of the open positive orthant (truncated monomials b_{n,J}, localized at v_{n,J} =
  (√(j_i/n))), with bounds of the type (b) for k ≤ 1 and (c); it is neither global nor O(3)-invariant. K3 below is a
  global, invariant version in every dimension (different construction).
- ANW = arXiv 2402.08773, Theorem 2.9 (elliptic = Kostlan univariate polynomials, ξ with bounded density and a log-Sobolev
  inequality, so Gaussian included): for I = [−C_E√n, C_E√n] and n^{−c} ≤ ε ≤ 1,
  P(|N_I − EN_I| ≥ ε√n) ≤ exp(−(ε^{D_1}/log^{D_2} n)√n). Since E N_{R∖I} = O(1/C_E) (density of real roots
  √n/(π(1+t²))) and N(f_n) on S¹ equals 2N_R ≥ 2N_I, this gives the lower tail of N(f_n) for m = 1 at speed √n/log^{D_2} n
  for fixed ε. Persistence for m = 1: Dembo–Mukherjee give P(no real roots) = exp(−Θ(√n)) (cited by ANW as [16]).
- Also checked: Gayet–Welschinger 2011 and Diatta–Lerario / Ancona (exponential rarefaction of near-maximal
  configurations: upper deviations far from the mean), Lerario's survey "What is … random algebraic geometry", the
  2012.10302 concentration paper (Laplace eigenfunctions, not Kostlan), Letendre's polynomial bound on vanishing
  probabilities (cited by RV19).

Conclusion for K4: I found no lower-tail bound at speed n^{m/2} (or at any speed better than n^{m/(m+2)}) for the nodal
component count of Kostlan's ensemble in any dimension m ≥ 2; for m = 1 the best previous lower tail is ANW's √n/polylog,
and the exact speed √n for m = 1 persistence (Dembo–Mukherjee) is known. The brief's K4 description is accurate.

## 3. K3 — a global, invariant finite-range decomposition (complete proof)

**Theorem K3.** Let m ≥ 1, n ≥ 12, r ≥ 1, 2r ≤ √n. There are centred Gaussian fields F_r, G_r on S^m, jointly Gaussian
with f_n, with C^∞ (in particular C³) paths and f_n = F_r + G_r, such that (a) holds with C_m = 2π, (b) holds for every
k ≥ 0 (in particular 0 ≤ k ≤ 3) with constants depending on m, k only (c_m = 1/8 for k ≤ 3), (c) holds with c_m = 1/10 and
C_m independent of r, and (d) holds.

**3.1 Complex white-noise representation.** Let V = C^{m+1} with γ(dw) = π^{−m−1}e^{−|w|²}dλ(w), and let W be an
isonormal Gaussian process on the real Hilbert space L²(V,γ) (E W(φ)W(ψ) = ∫φψ dγ). For x ∈ R^{m+1} put
⟨w,x⟩ = Σ_j w_j x_j (= the Hermitian product of w with the real vector x), and
  k(x,w) = (2/n!)^{1/2} Re(⟨w,x⟩^n).
Under γ the monomials satisfy ∫w^α \overline{w^β}dγ = α! δ_{αβ} and ∫ w^α w^β dγ = 0 unless α = β = 0 (polar coordinates
in each w_j). With A = ⟨w,x⟩^n = Σ_{|α|=n}(n!/α!)x^αw^α and B = ⟨w,y⟩^n: ∫A\bar B dγ = n!(x·y)^n and ∫AB dγ = 0 (n ≥ 1).
Since Re A Re B = ½Re(A\bar B) + ½Re(AB),
  ∫ k(x,w)k(y,w) dγ(w) = (x·y)^n.                                                                              (3.1)
Moreover Re⟨w,x⟩^n = Σ_α (n!/α!)x^α Re(w^α) for real x, and ∫Re(w^α)Re(w^β)dγ = ½α!δ_{αβ} (|α| = |β| = n ≥ 1). Hence
ξ_α := (2/α!)^{1/2}W(Re w^α) are i.i.d. N(0,1) and f(x) := W(k(x,·)) = Σ_α (n!/α!)^{1/2}ξ_α x^α: f is exactly Kostlan's
f_n (a given f_n is realized this way after enlarging the probability space by an independent white noise on the
orthogonal complement of span{Re w^α}).

**3.2 The cutoff.** For x ∈ S^m and w ≠ 0 let s(x,w) = 1 − |⟨w,x⟩|²/|w|² ∈ [0,1]. With the Fubini–Study distance
d_FS([a],[b]) = arccos(|(a,b)_{herm}|/(|a||b|)) on CP^m (a metric with values in [0,π/2]) we have s(x,w) =
sin²d_FS([x],[w]) and, for x, y ∈ S^m, d_FS([x],[y]) = arccos|x·y| = δ(x,y). Fix χ ∈ C^∞(R;[0,1]) with χ = 1 on (−∞,1] and
χ = 0 on [4,∞), put χ_r(x,w) = χ(n s(x,w)/r²) and
  F_r(x) = W(k(x,·)χ_r(x,·)),   G_r(x) = W(k(x,·)(1−χ_r(x,·))).
They are centred, jointly Gaussian with f, and F_r(x) + G_r(x) = f(x) a.s. for each x.

**3.3 Regularity.** Lemma 3.2. Let U ⊂ R^m be open and h : U × (V∖{0}) → R be such that u ↦ h(u,w) is C^∞ for each w
and sup_{u∈Q}|∂_u^α h(u,w)| ≤ C_{α,Q}(1+|w|)^n for all α and compact Q ⊂ U. Then u ↦ W(h(u,·)) has a version with C^∞
paths whose derivatives are W(∂_u^α h(u,·)).
Proof. By dominated convergence u ↦ ∂^αh(u,·) ∈ L²(γ) is continuous and its difference quotients converge in L² to
∂^{α+e_j}h. Hence E|W(∂^αh(u)) − W(∂^αh(u'))|^{2p} ≤ c_p C|u−u'|^{2p} locally; with 2p > m, Kolmogorov–Chentsov gives
continuous versions Z_α. For fixed u, t the identity Z_α(u+te_j) − Z_α(u) = ∫_0^t Z_{α+e_j}(u+τe_j)dτ holds a.s. (L²
calculus), hence for all rational (u,t) simultaneously and then for all by continuity. So ∂_jZ_α = Z_{α+e_j}. ∎
For any smooth chart φ: U → S^m, h(u,w) = k(φ(u),w)χ_r(φ(u),w) satisfies the hypothesis: k is a polynomial of degree n in
w with coefficients smooth in u, and s(φ(u),w) is a smooth function of (u, w/|w|) with w/|w| in the (compact) unit sphere
of V, so all u-derivatives of χ_r(φ(u),w) are bounded uniformly in w ≠ 0. So F_r has C^∞ paths, and so has G_r = f − F_r
(f is a polynomial); f = F_r + G_r then holds identically, a.s.

**3.4 Proof of (a) (finite range).** χ_r(x,w) ≠ 0 forces s(x,w) < 4r²/n, i.e. w ∈ T_r(x) := {w ≠ 0 :
sin d_FS([x],[w]) < 2r/√n}, an open cone. As 2r/√n ≤ 1, T_r(x) = {d_FS([x],[w]) < arcsin(2r/√n)}. If w ∈ T_r(x) ∩ T_r(y),
the triangle inequality for d_FS gives δ(x,y) < 2 arcsin(2r/√n) ≤ 2π r/√n (arcsin t ≤ πt/2 on [0,1]). So if
δ(E_i,E_j) > 2πr/√n for i ≠ j, the open sets U_i = ∪_{x∈E_i}T_r(x) are pairwise disjoint. Each F_r(x), x ∈ E_i, equals
W(φ) with φ = 0 off U_i; the Gaussian families {W(φ) : φ = 0 off U_i} are uncorrelated across i, hence independent. The
continuous paths make the statement one about countably many coordinates. So (a) holds with C_m = 2π. ∎

**3.5 Proof of (d) (invariance).** For g ∈ O(m+1) extended C-linearly, g is unitary on V, so γ∘g = γ, and
⟨gw,gx⟩ = wᵀgᵀgx = ⟨w,x⟩, |gw| = |w|. Hence k(gx,w) = k(x,g^{−1}w) and χ_r(gx,w) = χ_r(x,g^{−1}w). With the white noise
W^g(φ) := W(φ∘g^{−1}) (again isonormal, by invariance of γ) we get (f(gx),F_r(gx),G_r(gx))_x = (the same formulas with
W^g)_x, so the triple (f∘g, F_r∘g, G_r∘g) has the law of (f, F_r, G_r). ∎ (Also F_r(−x) = (−1)^nF_r(x), since
k(−x,w) = (−1)^n k(x,w) and s(−x,w) = s(x,w).)

**3.6 Proof of (b) (the remainder is small, with derivatives).** Fix x, a frame e, and write ψ = ψ_{x,e}. Decompose
w = ζx + Σ_i η_i e_i with ζ = ⟨w,x⟩, η_i = ⟨w,e_i⟩; since (x,e_1,…,e_m) is a real orthonormal basis, ζ, η_1,…,η_m are
i.i.d. standard complex Gaussians, |ζ|² ~ Gamma(1), |η|² ~ Gamma(m). Then ⟨w,ψ(u)⟩ = (ζ + n^{−1/2}η·u)ρ(u)^{−1},
ρ(u) = (1+|u|²/n)^{1/2}, η·u = Σ η_iu_i, and
  k(ψ(u),w) = (2/n!)^{1/2} Re[(ζ + n^{−1/2}η·u)^n] ρ(u)^{−n},  s(ψ(u),w) = 1 − |ζ + n^{−1/2}η·u|²/(ρ(u)²|w|²).
Derivatives at u = 0, unit vectors v_1,…:
- ∂_{v_1}…∂_{v_j}(ζ + n^{−1/2}η·u)^n|_0 = (n!/(n−j)!) n^{−j/2} ζ^{n−j} ∏(η·v_i), of modulus ≤ n^{j/2}|ζ|^{n−j}|η|^j;
  the derivatives of ρ^{−n} = (1+|u|²/n)^{−n/2} at 0 of order ≤ 3 are bounded by an absolute constant (∂ρ^{−n}(0) = 0,
  ∂_v∂_{v'}ρ^{−n}(0) = −v·v', ∂³ρ^{−n}(0) = 0).
- With a(u) = |ζ + n^{−1/2}η·u|²ρ(u)^{−2}: ∂_va(0) = 2n^{−1/2}Re(\barζ η·v), |∂²a(0)| ≤ 2|w|²/n, |∂³a(0)| ≤ 12n^{−3/2}|ζ||η|.
  So |∂s(0)| ≤ 2n^{−1/2}|ζ||η|/|w|² ≤ 2n^{−1/2}s_0^{1/2}, where s_0 = s(x,w) = |η|²/|w|², and |∂^js(0)| ≤ C n^{−j/2},
  j = 2,3.
- Faà di Bruno: ∂^k[χ(ns/r²)](0) is a sum of terms χ^{(p)}·∏_{blocks}(n/r²)∂^{j_b}s(0). On the support of χ^{(p)},
  p ≥ 1, we have 1 ≤ ns_0/r² ≤ 4, so s_0^{1/2} ≤ 2r/√n, (n/r²)|∂s(0)| ≤ 4/r ≤ 4, and for blocks of size j ≥ 2
  (n/r²)|∂^js(0)| ≤ C n^{1−j/2}/r² ≤ C. So |∂^k_u χ_r(ψ(u),w)|_{u=0}| ≤ C_k for all w ≠ 0.
Every term of ∂^k_u[k(ψ(u),w)(1−χ_r(ψ(u),w))]_{u=0} contains the factor 1−χ_r or a derivative of χ_r, both of which vanish
unless n s_0/r² ≥ 1. Therefore, for 0 ≤ k ≤ 3,
  |∂_{v_1}…∂_{v_k}[k(1−χ_r)](ψ(u),w)|_{u=0}| ≤ C_k (2/n!)^{1/2} Σ_{j≤k} n^{j/2}|ζ|^{n−j}|η|^j 1{s_0 ≥ r²/n},
and by Lemma 3.2 the variance in (b) is the squared L²(γ) norm of this derivative:
  Var ∂_{v_1}…∂_{v_k}(G_r∘ψ)(0) ≤ C'_k Σ_{j≤k} (n^j/n!) E[|ζ|^{2(n−j)}|η|^{2j}; s_0 ≥ r²/n].
Since r²/n ≤ 1/4, {s_0 ≥ r²/n} ⊂ {|η|² ≥ (r²/n)|ζ|²} ⊂ {|ζ|² ≤ n/2} ∪ {|η|² ≥ r²/2}. With n^j(n−j)!/n! ≤ 2^j (n ≥ 12,
j ≤ 3) and independence of ζ, η:
- (n^j/n!)E[|ζ|^{2(n−j)}; |ζ|² ≤ n/2]E|η|^{2j} ≤ 2^j (m)_j P{Gamma(n−j+1) ≤ n/2} ≤ C e^{−n/10} ≤ C e^{−2r²/5}
  (Chernoff: P{Gamma(N) ≤ 0.6N} ≤ e^{−0.11N}; n ≥ 4r²);
- (n^j/n!)E|ζ|^{2(n−j)}E[|η|^{2j}; |η|² ≥ r²/2] ≤ 2^j (E Gamma(m)^{2j})^{1/2} P{Gamma(m) ≥ r²/2}^{1/2} ≤ C e^{−r²/8}
  (P{Gamma(m) ≥ t} ≤ 2^m e^{−t/2}).
So Var(n^{−k/2}∂_{v_1}…∂_{v_k}G_r(x)) ≤ C_m e^{−r²/8} for 0 ≤ k ≤ 3, uniformly in x, e, the unit vectors, n ≥ 12 and
1 ≤ r ≤ √n/2. ∎ (The same argument gives every k, with constants depending on k.)

**3.7 Proof of (c) (Gaussian decay of the remainder covariance, uniform in r).** By (3.1)-type calculus and 0 ≤ 1−χ_r ≤ 1,
  |E G_r(x)G_r(y)| ≤ ∫|k(x,w)||k(y,w)|dγ ≤ (2/n!) E|A|^n|B|^n,  A = ⟨w,x⟩, B = ⟨w,y⟩.
By AM–GM, |A|^n|B|^n ≤ 2^{−n}(|A|²+|B|²)^n, and |A|²+|B|² = w^*(xxᵀ+yyᵀ)w. The real symmetric matrix xxᵀ+yyᵀ has
eigenvalues 1 ± t (t = |x·y| = cos δ(x,y)) and 0, with real eigenvectors, so |A|²+|B|² has the law of
(1+t)E_1 + (1−t)E_2 with E_1, E_2 i.i.d. Exp(1), and
  E[((1+t)E_1+(1−t)E_2)^n] = n! Σ_{j=0}^n (1+t)^j(1−t)^{n−j}.
Hence |E G_r(x)G_r(y)| ≤ 2((1+t)/2)^n min(n+1, (1+t)/(2t)) (geometric series for the second bound). Since
(1+t)/2 = cos²(δ/2) ≤ e^{−δ²/4}: for t ≥ 1/2 the bound is ≤ 3e^{−nδ²/4}; for t < 1/2 (π/3 < δ ≤ π/2) it is
≤ 2(n+1)(3/4)^n ≤ C e^{−0.247n} ≤ C e^{−nδ²/10}. So |E G_r(x)G_r(y)| ≤ C e^{−nδ(x,y)²/10} for all x, y, n, r. ∎

**3.8 Which form of K3 does K1 need?** The proof of K1 (§5) uses: C² paths; (a) as stated; (d) only for the law of F_r
(to get a common mean of the local counts — a lower bound on the means uniform in the centre would do); (b) only for
k ≤ 2 (sup of G_r and of its gradient on balls of radius O(1/√n), via Morrey); (c) only through the row sums
max_i Σ_j sup_{E_i×E_j}|E G_r G_r| = O(1) over a 1/√n-net, so a bound C(1+√n δ)^{−m−β}, β > 0, would suffice. So K1
needs a slightly weaker form of K3; K3 as stated is true (above).

## 4. K0 — the mean (proof via NS16 Theorem 3, tameness checked in every chart)

Parameter L = √n (n ∈ N: a countable set accumulating only at ∞). f_n is continuous and normalized (K_n(x,x) = 1).

**Tameness (NS16 Definitions 2–6), checked directly in an arbitrary C² chart.** Let π : U → S^m be a C² chart and
P(a,b) = π(a)·π(b), so K_L(a,b) = P(a,b)^n ∈ C^{2,2}(U×U). Since P ≤ 1 = P(a,a), the first derivatives ∂_aP, ∂_bP vanish
on the diagonal. Let g_a(i,j) = ∂_iπ(a)·∂_jπ(a) (pulled-back metric, positive definite, continuous).
- Non-degeneracy (Def. 3): C_{a,L}(i,j) = L^{−2}∂_{a_i}∂_{b_j}P^n|_{b=a} = n^{−1}[nP^{n−1}∂_iπ·∂_jπ +
  n(n−1)P^{n−2}(∂_iπ·π)(π·∂_jπ)] = g_a(i,j) (as π·∂_jπ = 0). So inf_Q det C_{a,L} = inf_Q det g_a > 0 on every compact Q.
- Uniform smoothness (Def. 4): by Cauchy–Schwarz ‖K_L‖_{L,Q,2} is attained on the diagonal (NS16 §1.2.3). There,
  ∂_a^α∂_b^αP^n with |α| ≤ 2 is a sum over k of n(n−1)…(n−k+1)P^{n−k}∏_{blocks}∂^{block}P with k blocks; blocks of total
  order 1 vanish on the diagonal, so k ≤ |α| and n^k ≤ L^{2|α|}. Hence limsup_L ‖K_L‖_{L,Q,2} ≤ C(Q) < ∞.
- Translation-invariant limit at every a ∈ U (Def. 2): Λ(a,b) = log P(a,b) is C² near the diagonal, Λ(a,a) = 0,
  ∇Λ(a,a) = 0; Λ(a,a) ≡ 0 and the symmetry Λ(a,b) = Λ(b,a) force the Hessian at (a,a) to be (h,k) ↦ −g_a(h−k,h−k) (the
  form A(h,h)+2C(h,k)+A(k,k) with C symmetric and A + C = 0, and A = −½g_a from Λ(a,a+k) = log cos d = −½g_a(k,k)+o(|k|²)).
  So K_{a,L}(u,v) = exp(nΛ(a+u/√n, a+v/√n)) → exp(−½g_a(u−v,u−v)) =: k_a(u−v) for all u, v.
- The limiting spectral measure is a non-degenerate Gaussian density: no atoms (Def. 5(iii)), (ρ1), (ρ3).
So (f_n∘π) is tame on U for every chart (Def. 5), i.e. (f_n) is tame on S^m (Def. 6). (The §1.4.1 shortcuts of NS16 are
not needed.)

**Identification of n_∞.** In the chart π at a, the local limit F_a has covariance e^{−g_a(w,w)/2}, i.e. F_a =_d F_BF∘A with
A = g_a^{1/2}. For a bounded open convex S ∋ 0, N_S(R; F∘A) = N_{AS}(R;F), so ν(F_BF∘A) = |det A| ν_BF = (det g_a)^{1/2}ν_BF
(NS1 applied with the convex set AS). The density of π_*(Lebesgue) with respect to vol is (det g_a)^{−1/2}. Theorem 3(iii)
gives n(x) = ν̄_π(a)(det g_a)^{−1/2} = ν_BF at every x = π(a), in every chart, so n_∞ = ν_BF vol (Theorem 3(ii) gives
the same directly on each chart).

**Conclusion.** Theorem 3(i) with φ ≡ 1 ∈ C_0(S^m) and n_L = one Dirac mass per component (a.s. there are finitely many
components: 0 is a.s. a regular value, see §5.0) gives E|N(f_n)/n^{m/2} − ν_BF vol(S^m)| → 0, in particular
E N(f_n) = (ν_BF + o(1)) vol(S^m) n^{m/2}. This is also what NS16 §2.2 states for Kostlan (they skip the verification;
their chart (u,√(1−|u|²)) is isometric at 0, so their local limit is F_BF with spectral density (2π)^{m/2}e^{−2π²|λ|²}).

**Check m = 1.** On S¹ the components are the zeros; E N(f_n) = 2·E#{real roots of the elliptic polynomial} = 2√n
(Edelman–Kostlan). For m = 1, ν_BF = (1/π)(−k''(0))^{1/2} = 1/π (Rice), and ν_BF vol(S¹)√n = 2√n. Exact agreement.

**Verdict K0: VALID.**

## 5. K1 — the lower tail at speed n^{m/2} (complete proof, every m ≥ 1)

### 5.0 Regular zeros
For each x ∈ S^m the m+1 linear functionals ξ ↦ f_ξ(x), ∂_{e_i}f_ξ(x) on the coefficient space R^D of P_n are linearly
independent (at x = e_{m+1} they read off the coefficients of x_{m+1}^n and x_i x_{m+1}^{n−1}; rotate). So
{(x,ξ) : f_ξ(x) = 0, ∇_S f_ξ(x) = 0} is a smooth manifold of dimension D − 1, and its projection to R^D is Lebesgue-null.
Hence a.s. 0 is a regular value of f_n on S^m, Z(f_n) is a compact smooth hypersurface with finitely many components, and
N(f_n) (locally constant on the open set of regular ξ) is a random variable. The same holds for f_n∘ψ_{x,e} on R^m.

### 5.1 Deterministic tools in R^m (from the planar paper)
**Lemma 5.1 (stability, R^m).** Planar Lemma 3.1 with R² replaced by R^m, word for word: u ∈ C²(R^m), g ∈ C(R^m),
μ, λ > 0, ℓ = μ/λ, Γ a compact component of Z(u), W_Γ = {dist(·,Γ) < ℓ}, (a) |u| > μ or |∇u| > λ on W_Γ,
(b) sup_{W_Γ}|g| < μ. Then Z(u+g) has a component C_Γ ⊂ A_Γ ⊂ W_Γ, and Γ ↦ C_Γ is injective.
Proof: the planar proof (flow of X = ∇u/|∇u|², flow box Ψ : Γ × (−μ,μ) → W_Γ, Steps 1–3) is dimension-free except
for one sentence: here Γ is a compact connected C² hypersurface (|∇u| > λ on Γ), and dΨ(p,s) is invertible because the
time-s flow map Φ_s is a local C¹ diffeomorphism with u∘Φ_s = u + s, so dΦ_s maps T_pΓ ⊂ ker du(p) injectively into
ker du(Ψ(p,s)), while ∂_sΨ = X has du(X) = 1; so dΨ(p,s) is onto R^m. (For m = 1, Γ is a point.) Only sup|g| enters.
**Corollary 5.2.** Planar Corollary 3.2 (a) locality, (b) superadditivity, (c) lower semicontinuity (if u ∈ C² and
|u|+|∇u| > 0 on Ū, U bounded open, then N(u;U) < ∞ and N(v;U) ≥ N(u;U) whenever sup_Ū|v−u| < τ(u)), (d) measurability
— proofs verbatim in R^m (near a regular zero, Z(u) is a single C² hypersurface piece by the implicit function theorem).
Locality also holds on S^m and in the charts: ψ_{x,e} is a homeomorphism of R^m onto H_x, so the components of
Z(v∘ψ_{x,e}) contained in B_R correspond bijectively to the components of Z(v) contained in B(x, arctan(R/√n)), whose
closure lies in H_x.

**Lemma 5.3 (integral-geometric sandwich, discrete form).** Z ⊂ S^m closed, x_i ∈ S^m (i ∈ I finite), w_i ≥ 0, ρ > 0:
Σ_i w_i N(Z; B(x_i,ρ)) ≤ N(Z)·max_{y∈S^m} Σ_{i : d(x_i,y) < ρ} w_i.
Proof: a component γ of Z contained in B(x_i,ρ) contributes w_i to the left side; pick y_γ ∈ γ, then d(x_i,y_γ) < ρ for
each such i. So the left side ≤ Σ_γ Σ_{i : d(x_i,y_γ)<ρ} w_i. ∎

**Net and weights.** For 0 < ρ ≤ π/4 and 0 < κ ≤ 1 let {x_i}_{i∈I} be a maximal (κρ/2)-separated subset of S^m and P_i
its Voronoi cells (ties broken by index). Then B(x_i,κρ/4) ⊂ P_i ⊂ B̄(x_i,κρ/2); put w_i = vol P_i, W = Σw_i = vol S^m,
w_max ≤ ω_m(κρ/2)^m. If d(x_i,y) < ρ then P_i ⊂ B̄(y,(1+κ/2)ρ), so max_y Σ_{d(x_i,y)<ρ}w_i ≤ V_m((1+κ)ρ) ≤
ω_m(1+κ)^mρ^m. Disjointness of the balls B(x_j,κρ/4) gives, for a ≥ 0 and every y,
  #{j : δ(x_j,y) ≤ a} ≤ 2V_m(a+κρ/4)/V_m(κρ/4) ≤ 2(π/2)^{m−1}(1 + 4a/(κρ))^m.                                   (5.1)

### 5.2 Probabilistic tools (weighted versions of planar Lemmas 2.6 and 4.1)
**Lemma 5.4 (weighted Hoeffding over colour classes).** X_i ∈ [0,M] (i ∈ I) with common mean EX, weights w_i ≥ 0,
W = Σw_i, and I = I_1 ⊔ … ⊔ I_P with (X_i)_{i∈I_a} independent for each a. Then for t > 0
  P{Σ_i w_iX_i ≤ W(EX − t)} ≤ exp(−2t²W/(PM²w_max)).
Proof: S = Σw_i(X_i − EX), S_a the part over I_a. By Hölder, E e^{−θS} ≤ ∏_a(E e^{−θPS_a})^{1/P}, and [Hf] with
independence gives E e^{−θPS_a} ≤ exp(θ²P²M²Σ_{I_a}w_i²/8). So P{S ≤ −tW} ≤ exp(−θtW + θ²PM²Σw_i²/8); take
θ = 4tW/(PM²Σw_i²) and use Σw_i² ≤ w_maxW. ∎
**Lemma 5.5 (few bad cells, weighted).** H centred Gaussian with continuous paths on S^m, E_i compact (i ∈ I), weights
w_i > 0, W = Σw_i, m_H² = max_i E sup_{E_i}H², σ_H² = max_i Σ_j sup_{x∈E_i, y∈E_j}|E H(x)H(y)|. If μ > 0, δ ∈ (0,1] and
μ√δ ≥ 2m_H, then P{Σ_i w_i 1[sup_{E_i}|H| ≥ μ] ≥ δW} ≤ exp(−μ²δW/(8w_maxσ_H²)).
Proof: Φ = (Σ_iw_i sup_{E_i}H²)^{1/2} is the supremum of the countable centred family Σ_i a_iw_i^{1/2}H(t_i) (a in a
countable dense subset of the unit ball of R^I, t_i in countable dense subsets of E_i). By the Schur test for the symmetric
nonnegative matrix (w_i^{1/2}w_j^{1/2}|K_H(t_i,t_j)|), every variance is ≤ max_iΣ_jw_i^{1/2}w_j^{1/2}|K_H(t_i,t_j)| ≤
w_maxσ_H². EΦ ≤ (EΦ²)^{1/2} ≤ (Wm_H²)^{1/2} ≤ ½μ(δW)^{1/2}, and on the event Φ² ≥ μ²δW. Apply [BT]. ∎ No independence is
used.

### 5.3 The local limit and the remainder in the charts
**Lemma 5.6 (local limit).** K^♯_n(u,v) = exp(nΛ(u/√n, v/√n)) with Λ(a,b) = log(1+a·b) − ½log(1+|a|²) − ½log(1+|b|²),
analytic for |a|,|b| < 1, and Λ(a,b) = −½|a−b|² + Λ_4(a,b) with Λ_4 = O(|(a,b)|⁴) analytic. For |u|,|v| ≤ ρ and n ≥ 4ρ²,
∂^k[nΛ_4(u/√n,v/√n)] = n^{1−k/2}(∂^kΛ_4)(u/√n,v/√n) = O_{k,ρ}(1/n). Hence K^♯_n → e^{−|u−v|²/2} in C^k(B̄_ρ×B̄_ρ) for every
k. Consequences for Φ_n := f_n∘ψ_{x,e} (law independent of x, e): (i) Var ∂^αΦ_n(u) is bounded uniformly in n ≥ 4ρ²,
u ∈ B̄_ρ, |α| ≤ 2; (ii) the gradient covariance C_u → I uniformly on B̄_ρ, so for n ≥ n(ρ) the hypotheses (i),(ii) of
[NS7] hold on B̄_{ρ+1} with M_* = M_*(ρ), κ_* = 1/2; (iii) Φ_n → F_BF in law in C¹(B̄_ρ): finite-dimensional laws of
(Φ_n,∇Φ_n) converge (Gaussian, converging covariances), and E|∂^αΦ_n(u) − ∂^αΦ_n(u')|^{2p} ≤ C|u−u'|^{2p} (|α| ≤ 1,
2p > m, uniformly in n) gives tightness in C¹(B̄_ρ) [KC].
**Lemma 5.7 (sup of the remainder).** Let R' ≥ 1, R'' = R'+√m, p = 2m+2. There is C = C(m,R') such that for all
n ≥ max(12, 16R''²), 1 ≤ r ≤ √n/2, x, e: E sup_{B̄_{R'}}|G_r∘ψ_{x,e}|^p + E sup_{B̄_{R'}}|∇(G_r∘ψ_{x,e})|^p ≤ Ce^{−pr²/16}.
Proof. Variances at off-centre points: for u_0 ∈ B̄_{R''}, put a_0 = u_0/√n (|a_0| ≤ 1/4), y = ψ_{x,e}(u_0), e' any frame
at y, and T = π_{y,e'}^{−1}∘π_{x,e} for the unscaled gnomonic charts π_{x,e}(a) = (x+Σa_ie_i)/|x+Σa_ie_i|:
b_j(a) = ((x+Σa_ie_i)·e'_j)/((x+Σa_ie_i)·y), smooth on B(0,1/2) (denominator > 0.8), with derivatives of orders 1, 2
bounded by A_m (compact parameter set). Then τ(u) = √nT(u/√n) satisfies τ(u_0) = 0, ψ_{y,e'}∘τ = ψ_{x,e} near u_0, and
|∂^βτ(u_0)| = n^{(1−|β|)/2}|∂^βT(a_0)| ≤ A_m (1 ≤ |β| ≤ 2). By the chain rule ∂^α(G_r∘ψ_{x,e})(u_0) (|α| ≤ 2) is a
combination, with coefficients bounded by C(A_m), of the ∂^β(G_r∘ψ_{y,e'})(0), |β| ≤ |α|; by K3(b) (§3.6) its variance is
≤ C e^{−r²/8}. Morrey [Mo] on the unit grid cubes Q meeting B̄_{R'} (they lie in B̄_{R''}), applied to φ = G_r∘ψ_{x,e} and
φ = ∂_j(G_r∘ψ_{x,e}), gives E sup_Q|φ|^p ≤ C sup_{u∈Q}(E|φ(u)|^p + E|∇φ(u)|^p) ≤ C e^{−pr²/16} (Gaussian moments); sum
over ≤ (2R'+2)^m cubes. ∎

### 5.4 The mean of the truncated local count
Fix x_0, e_0, ψ = ψ_{x_0,e_0}. For R ≥ 4, M ∈ N, μ ∈ (0,1], r ≥ 1 put
  Y = 1[Crit_μ(F_r∘ψ; B̄_R) = ∅]·N(F_r∘ψ; B_{R−1}),  X = min(Y, M).
By Corollary 5.2 (and C³ paths of F_r), X is a [0,M]-valued random variable, a function of F_r on ψ(B̄_R).
**Proposition 5.8.** Let 0 < η ≤ ν_BF/8. There are R ≥ 4, M ∈ N with M ≥ ηω_mR^m, μ ∈ (0,1], r_0 ≥ 1 and n_1, depending
only on m and η, such that E X ≥ (ν_BF − 3η)ω_mR^m for all r ≥ r_0 and n ≥ max(n_1, 4r²).
Proof. Choices in the order R, M, n_1, μ, r_0; write ν = ν_BF, N_0 = N(F_BF; B_{R−2}).
(1) By [NS1] (L¹ convergence, S = unit ball) there is R ≥ 4 with E N_0 < ∞ and E N_0 ≥ (ν − η/2)ω_mR^m.
(2) Monotone convergence: M ≥ ηω_mR^m with E min(N_0,M) ≥ (ν − η)ω_mR^m.
(3) Skorokhod: by Lemma 5.6(iii) there are Φ̃_n → F̃ a.s. in C¹(B̄_R) with Φ̃_n =_d Φ_n, F̃ =_d F_BF. A.s. F̃ has no
critical zero in B̄_R ([NS7] Lemma 6), so Corollary 5.2(c) gives N(Φ̃_n;B_{R−2}) ≥ N(F̃;B_{R−2}) for all large n, a.s.;
by Fatou liminf_n E min(N(Φ_n;B_{R−2}),M) ≥ E min(N_0,M). Choose n_1 ≥ max(12, 16(R+√m)², n(R)) such that
E min(N(Φ_n;B_{R−2}),M) ≥ (ν − 3η/2)ω_mR^m for n ≥ n_1.
(4) Let δ_0 = ηω_mR^m/(4M). By [NS7] Lemma 7 (hypotheses from Lemma 5.6(ii), uniformly in n ≥ n_1) there is τ > 0 with
P{min_{B̄_R}max(|Φ_n|,|∇Φ_n|) < τ} < δ_0 for all n ≥ n_1; put μ = min(1,τ/4), so P{Crit_{2μ}(Φ_n;B̄_R) ≠ ∅} < δ_0.
(Alternative without Lemma 7: {v : Crit_{2μ}(v;B̄_R) ≠ ∅} is closed in C¹(B̄_R); use the portmanteau theorem and
P{Crit_{2μ}(F_BF;B̄_R) ≠ ∅} ↓ 0 as μ ↓ 0.)
(5) By Lemma 5.7 (R' = R) and Chebyshev, there is r_0 with P{sup_{B̄_R}|G_r∘ψ| ≥ μ} + P{sup_{B̄_R}|∇(G_r∘ψ)| ≥ μ} ≤
2μ^{−p}Ce^{−pr²/16} ≤ δ_0 for r ≥ r_0, n ≥ max(n_1,4r²).
Let B = {Crit_{2μ}(Φ_n;B̄_R) = ∅} ∩ {sup_{B̄_R}|G_r∘ψ| < μ} ∩ {sup_{B̄_R}|∇(G_r∘ψ)| < μ}; P(B^c) ≤ 2δ_0 = ηω_mR^m/(2M).
On B: (i) Crit_μ(F_r∘ψ;B̄_R) = ∅ (|Φ_n| > 2μ ⇒ |F_r∘ψ| > μ; |∇Φ_n| > 2μ ⇒ |∇(F_r∘ψ)| > μ); (ii) Lemma 5.1 with
u = Φ_n, g = −G_r∘ψ, thresholds 2μ, 2μ, ℓ = 1 applies to every component Γ of Z(Φ_n) in B_{R−2} (W_Γ ⊂ B_{R−1}),
giving distinct components of Z(F_r∘ψ) in B_{R−1}. So Y ≥ N(Φ_n;B_{R−2}) on B and
E X ≥ E min(N(Φ_n;B_{R−2}),M) − MP(B^c) ≥ (ν − 2η)ω_mR^m. ∎
As in the planar paper, ν(F_r) is never used, and the control of near-critical points of F_r is uniform in r ≥ r_0 —
and here also in n ≥ n_1.

### 5.5 Proof of K1
If ε ≥ ν_BF the event is empty. Let 0 < ε < ν_BF, η = min(ε/10, ν_BF/8), and fix κ ∈ (0,1] with
(1+κ)^{−m}(ν_BF − 5η) ≥ ν_BF − ε. Take R, M, μ, r_0, n_1 from Proposition 5.8; δ := ηω_mR^m/M ∈ (0,1]. Enlarge r_0 so
that (Lemma 5.7) m_H := (sup_{x,e}E sup_{B̄_R}|G_r∘ψ_{x,e}|²)^{1/2} ≤ μ√δ/2 for n ≥ max(n_1,4r²), and FIX r := r_0
(a function of m and ε only). Let n ≥ n_2 := max(n_1, 4r², R², 16) and ρ = arctan(R/√n) ∈ [πR/(4√n), R/√n].

Net: {x_i}, P_i, w_i as in §5.1 with these ρ, κ. Frames: e_i = g_ie_0 with g_i ∈ SO(m+1), g_ix_0 = x_i, so that
ψ_i := ψ_{x_i,e_i} = g_i∘ψ. E_i := ψ_i(B̄_R) = B̄(x_i,ρ). Let X_i be X computed for F_r∘g_i, i.e. with ψ_i in place of ψ;
by K3(d) all X_i have the law of X, so E X_i = E X ≥ (ν_BF − 3η)ω_mR^m.

Colouring: join i ≠ j when δ(E_i,E_j) ≤ 2πr/√n. Then δ(x_i,x_j) ≤ 2ρ + 2πr/√n ≤ (2R+2πr)/√n, so by (5.1) every vertex
has degree ≤ D_0 := 2(π/2)^{m−1}(1 + 16(2R+2πr)/(πκR))^m, independent of n. A greedy colouring gives classes
I_1,…,I_P, P ≤ D_0+1, inside which the sets E_i are pairwise at projective distance > 2πr/√n, so by K3(a) (C_m = 2π) the
X_i, i ∈ I_a, are independent (each is a function of F_r on E_i).

Row sums: by K3(c) and (5.1) (grouping j by k = ⌊√n δ(E_i,E_j)⌋, so δ(x_i,x_j) < (2R+k+1)/√n),
σ_H² for H = G_r and the sets E_i is ≤ σ_*² := Σ_{k≥0} 2(π/2)^{m−1}(1 + 16(2R+k+1)/(πκR))^m C e^{−k²/10} < ∞,
independent of n.

Deterministic step: if Crit_μ(F_r∘ψ_i;B̄_R) = ∅ and sup_{E_i}|G_r| < μ, Lemma 5.1 (u = F_r∘ψ_i, g = G_r∘ψ_i, thresholds
μ, μ, ℓ = 1) maps the components of Z(F_r∘ψ_i) in B_{R−1} injectively to components of Z(f∘ψ_i) in B_R, i.e. (Corollary
5.2, locality) to components of Z(f) in B(x_i,ρ). Hence N(f;B(x_i,ρ)) ≥ X_i − M·bad_i with bad_i = 1[sup_{E_i}|G_r| ≥ μ],
and by Lemma 5.3 and the net bound,
  N(f) ≥ (Σ_iw_iX_i − M Σ_i w_i bad_i) / (ω_m(1+κ)^mρ^m).                                                        (5.2)
Probabilistic step: by Lemma 5.4 (t = ηω_mR^m) and Lemma 5.5 (H = G_r, μ√δ ≥ 2m_H),
  P{Σw_iX_i ≤ W(EX − ηω_mR^m)} ≤ exp(−2η²ω_m²R^{2m}W/(PM²w_max)),  P{Σw_i bad_i ≥ δW} ≤ exp(−μ²δW/(8w_maxσ_*²)),
and W/w_max ≥ vol(S^m)(2/(κR))^m n^{m/2}/ω_m. Outside both events, (5.2), Mδ = ηω_mR^m and ρ ≤ R/√n give
  N(f) ≥ vol(S^m)(ν_BF − 5η)ω_mR^m/(ω_m(1+κ)^mρ^m) ≥ (ν_BF − ε) vol(S^m) n^{m/2}.
So P{N(f_n) < (ν_BF−ε)vol(S^m)n^{m/2}} ≤ 2e^{−cn^{m/2}} for n ≥ n_2, with c = c(m,ε) > 0; for n < n_2 the bound
C e^{−cn^{m/2}} holds with C = e^{cn_2^{m/2}}. All constants depend only on m and ε. ∎

**Verdict K1: VALID** (for every m ≥ 1, both parities of n, all n ≥ 1). It uses K3 in the weaker form of §3.8.

## 6. K2 — optimality of the speed (even n by Pitt; what happens for odd n)

### 6.1 Even n (the claim as stated)
**Theorem.** For every m ≥ 1 there are C', n_* with P{N(f_n) = 0} ≥ exp(−C'n^{m/2}) for all even n ≥ n_*.
Proof. (i) Positivity on one cap, uniformly in n. Let p_BF = P{min_{B̄_1}F_BF > 0}. The Cameron–Martin space of F_BF = q∗W
(q = (2/π)^{m/4}e^{−|x|²}, q∗q = e^{−|x|²/2}) contains g = q∗1_{B(0,1)}, which is > 0 on B̄_1. The support of the
centred Gaussian law of F_BF on C(B̄_1) is the closure of its Cameron–Martin space (Bogachev, Gaussian Measures, Thm 3.6.1),
and {v : min_{B̄_1}v > 0} is an open neighbourhood of g; so p_BF > 0 (this is the planar paper's Prop. 5, Step 1, in R^m).
By Lemma 5.6(iii) and the portmanteau theorem (open set), liminf_n P{min_{B̄_1}Φ_n > 0} ≥ p_BF, so
p_n := P{min_{D̄}f_n > 0} ≥ p_BF/2 for n ≥ n_*, where D̄ = ψ_{x,e}(B̄_1) = B̄(x, arctan(1/√n)) (independent of x by
invariance).
(ii) Covering. A maximal ρ_1-separated set {x_j}, ρ_1 = arctan(1/√n) ≥ π/(4√n), gives closed caps D̄_j = B̄(x_j,ρ_1)
covering S^m, with J ≤ vol(S^m)/V_m(ρ_1/2) ≤ C_m n^{m/2}.
(iii) Association. For even n, K_n(x,y) = (x·y)^n ≥ 0 everywhere, so for every finite T ⊂ S^m the vector (f(t))_{t∈T} is
associated [Pitt], and by [EPW] (the events {f > 0 on T∩D̄_j} are increasing)
P{f > 0 on T} ≥ ∏_jP{f > 0 on T∩D̄_j} ≥ ∏_jP{min_{D̄_j}f > 0} = p_n^J.
Let T increase to a countable dense set T_∞: P{f > 0 on T_∞} ≥ p_n^J. On {f > 0 on T_∞} we have f ≥ 0 on S^m, and a zero
of f would be a minimum, hence a critical zero, which has probability 0 (§5.0). So
P{N(f_n) = 0} = P{Z(f_n) = ∅} ≥ p_n^J ≥ (p_BF/2)^{C_m n^{m/2}} = exp(−C'n^{m/2}). ∎
**Consequence.** For 0 < ε < ν_BF and large even n, {N = 0} ⊂ {N < (ν_BF−ε)vol(S^m)n^{m/2}}. If K1 held with a speed g(n),
g(n)/n^{m/2} → ∞, along even n, then e^{−C'n^{m/2}} ≤ Ce^{−cg(n)} for all large even n, which is false. ∎

### 6.2 Odd n
- f_n(−x) = −f_n(x), so f_n takes both signs on the connected S^m (or vanishes identically): Z(f_n) ≠ ∅, N(f_n) ≥ 1 and
  P{N(f_n) = 0} = 0 for every odd n. So K2's restriction to even n is necessary for the event {N = 0}, and Pitt is not
  available (K_n changes sign).
- The speed n^{m/2} is nevertheless optimal along odd n as well:

**Proposition 6.1.** For every m ≥ 1 there are C'', n_* such that for all odd n ≥ n_*:
P{N(f_n) ≤ 2} ≥ exp(−C''n^{m/2}) (on the event constructed, N(f_n) = 1 if m ≥ 2 and N(f_n) = 2 if m = 1).
Hence, for every ε < ν_BF, P{N(f_n) < (ν_BF−ε)vol(S^m)n^{m/2}} ≥ exp(−C''n^{m/2}) for all large n of either parity.
Proof. Let e = e_{m+1}, σ(y) = sgn(y·e), c_n = (∫_{S^m}|y·e|^n dy)^{−1}, T = 16 and
  h(x) = T c_n ∫_{S^m} σ(y)(y·x)^n dy  (a Bochner integral of the kernels K_n(y,·): h ∈ P_n|_{S^m}, the Cameron–Martin
  space of f_n).
(1) Norm: ‖h‖²_H = T²c_n²∫∫σ(y)σ(z)(y·z)^n ≤ T²c_n²∫∫|y·z|^n = T²c_n vol(S^m) = T²/E_unif|y_{m+1}|^n, and
E_unif|y_{m+1}|^n = Γ((n+1)/2)Γ((m+1)/2)/(√π Γ((n+m+1)/2)) ≥ c_m n^{−m/2}; so ‖h‖²_H ≤ C_mT²n^{m/2}.
(2) Shape. h is zonal and odd, and h = 0 on the equator (the reflection in e^⊥ fixes x ⊥ e and flips σ). For x at latitude
φ on the meridian through u ∈ S^{m−1} (x = cosφ u + sinφ e), write n odd: σ(y)(y·x)^n = ±|y·x|^n according as sgn(y·e) =
sgn(y·x) or not, so h/T = 1 − 2c_n∫_{D_x}|y·x|^n with D_x = {sgn(y·e) ≠ sgn(y·x)}. In Gaussian coordinates (g standard in
R^{m+1}, X = g·x, Y = g·x', e = sinφ x + cosφ x'), c_n∫_{D_x}|y·x|^n = Ẽ[Φ̄(|X|tanφ)] with X² ~ χ²_{n+1} under the
tilted law. For φ ≥ 1/(4√n) this is ≤ Φ̄(1/(4√2)) + P{χ²_{n+1} < n/2} ≤ 0.4298 + e^{−0.0966(n+1)}, so h ≥ 0.13T > 2 for
n ≥ 71. Slope: d/dφ h(x(φ)) = Tc_n n∫σ(y)(y·x)^{n−1}(y·x')dy; rotating x ↦ e and reflecting, this equals
Tc_n n∫sgn(a sinφ + b cosφ) a^{n−1} b dz with a = z·e, b = z·u; a^{n−1} ≥ 0 (n−1 even) and sgn(a sinφ + b cosφ)b ≥
|b| − 2|a|tan|φ|, so d/dφ h ≥ Tn[c_n∫|z_e|^{n−1}|z_u|dz − 2tan|φ|] = Tn[M_{n−1}M_1/M_n − 2tan|φ|], M_p = E|N(0,1)|^p.
M_{n−1}M_1/M_n = Γ(n/2)/(√πΓ((n+1)/2)) ≥ (2/(πn))^{1/2} (Wendel). For |φ| ≤ 1/(4√n): d/dφ h ≥ T√n(0.797 − 0.508) ≥
0.28T√n > 4√n.
(3) The event. Let ‖v‖_n = sup_{S^m}max(|v|, |∇_Sv|/√n) and E = {‖f_n − h‖_n ≤ 1}. On E: f_n ≥ h − 1 > 0 at latitudes
≥ 1/(4√n); f_n < 0 at latitudes ≤ −1/(4√n) (oddness); in the band, ∂_φf_n ≥ ∂_φh − √n > 0. So each meridian meets Z(f_n)
exactly once, at a latitude φ_0(u) depending continuously on u (implicit function theorem + uniqueness), and Z(f_n) is
homeomorphic to S^{m−1}: N(f_n) = 1 for m ≥ 2, N(f_n) = 2 for m = 1.
(4) Small ball [GCI]. With the caps D̄_j of §6.1(ii) (J ≤ C_mn^{m/2}), {‖v‖_n ≤ 1} = ∩_jB_j, B_j = {sup_{D̄_j}max(|v|,
|∇_Sv|/√n) ≤ 1} symmetric convex closed in the coefficient space; so P{‖f_n‖_n ≤ 1} ≥ ∏_jP(B_j) = q_n^J. Since the
singular values of √n dψ_{x,e}(u), |u| ≤ 1, lie in [0.8,1] (n ≥ 4), q_n ≥ P{‖Φ_n‖_{C¹(B̄_1)} < 0.8}, and by Lemma 5.6(iii),
the portmanteau theorem and the support theorem (0 is in the support of the law of F_BF on C¹(B̄_1)),
liminf q_n ≥ P{‖F_BF‖_{C¹(B̄_1)} < 0.8} =: q_BF > 0.
(5) [CM] with the symmetric set {‖v‖_n ≤ 1}: P(E) ≥ e^{−‖h‖²_H/2}P{‖f_n‖_n ≤ 1} ≥ exp(−C_mT²n^{m/2}/2)(q_BF/2)^{C_mn^{m/2}}. ∎
(For even n the same argument with h ≡ T (then c_n∫(y·x)^ndy = 1) gives an alternative proof of §6.1.)

**Verdict K2: VALID** (even n, as stated). For odd n: P{N = 0} = 0, but the speed n^{m/2} is still optimal
(Proposition 6.1), so K1's speed is optimal along every subsequence.

## 7. Numerics (evidence only, never used in a proof)

Code and outputs in `code_blind_A/` (each run with `nice -n 10`, one thread, at most two processes at a time).

- `k3_checks.py` → `k3_checks_output.txt` (the construction of §3, m = 2):
  - (N1) identity (3.1) by Monte Carlo over w (n = 6, four random pairs x, y, 2·10⁶ samples): agreement within 1–2
    standard errors (e.g. (x·y)^n = 0.5291 vs 0.5360 ± 0.0183).
  - (N2) Var G_r(x) = Ẽ[(1 − χ(nB/(r²(A+B))))²] (A ~ Gamma(n+1), B ~ Gamma(m)) and Var ∂_v(G_r∘ψ_{x,e})(0) by importance
    sampling under the same tilted law (χ a C^∞ step from 1 on (−∞,1] to 0 on [4,∞)); sanity value 1.00 for the derivative
    of the full field. For n = 1024: Var G_r = 2.4·10⁻¹, 1.8·10⁻², 5.0·10⁻⁴, 6.7·10⁻⁶, 4.1·10⁻⁸ at r = 1, 1.5, 2, 2.5, 3;
    log Var/r² stays in [−2.31, −1.41] (and in [−2.07, −0.66] for the derivative) for every n ∈ {64, 256, 1024, 4096} and
    1 ≤ r ≤ 3 (r = 4 is below Monte Carlo resolution): Gaussian decay in r, uniform in n, as in (b).
  - (N3) the bound 2·2^{−n}Σ_j(1+t)^j(1−t)^{n−j} of §3.7 divided by e^{−nδ²/10}, over n ∈ {12, 50, 200, 1000, 5000} and
    δ ∈ [10⁻⁴, π/2]: supremum 2.000 (as δ → 0), consistent with C = 3 in (c).
- `m1_counts.py` → `m1_counts_output.txt` (m = 1; exact harmonic sampler, covariance cos(p−q)^n reproduced to 10⁻¹⁵;
  zeros = sign changes on a grid of ≥ 48(n+1) points):
  - E N/(2√n) = 1.000 ± 0.001 for every n ∈ {4, 16, …, 4096} (K0 for m = 1, exact value 2√n).
  - Lower tail at half the mean, P{N ≤ √n}. For even n, N = 2·#(real roots) and #(real roots) ≡ n mod 2, so N ≡ 0 mod 4
    and the threshold is exact when √n ≡ 0 mod 4: n = 16, 64, 144, 256, 400, 1024 give P = 0.243, 0.0695, 0.0225,
    0.0075, 0.0027, 2.0·10⁻⁴ (8 events) and −log P/√n = 0.354, 0.333, 0.316, 0.306, 0.296, 0.266. Exponential in √n, with
    a slowly drifting ratio (prefactors); see the larger runs below. Numerics alone cannot separate √n from √n/log n — the
    proof in §5 does.
  - Persistence P{N = 0}, n even: n = 4, 16, 36, 64 give 0.136, 9.5·10⁻³, 7.4·10⁻⁴, 5.0·10⁻⁵ and −log P/√n = 1.00, 1.16,
    1.20, 1.24 (speed √n, as K2 and Dembo–Mukherjee say).
  - `m1_extra.py` (larger samples) → `m1_extra_tail_output.txt`, `m1_extra_persist_output.txt`: P{N ≤ √n} =
    9.9·10⁻⁴ (397 events) at n = 576 and 1.0·10⁻⁴ (40 events; the 8-event value above was noise) at n = 1024, both with
    −log P/√n = 0.288. So −log P/√n = 0.354, 0.333, 0.316, 0.306, 0.296, 0.288, 0.288 for n = 16, 64, 144, 256, 400, 576,
    1024: it levels off at about 0.29, as speed √n predicts. n = 100 (3·10⁶ samples): P{N = 0} = 1.7·10⁻⁶ (5 events),
    −log P/√n = 1.33.
- `m2_persistence.py` → `m2_persistence_output.txt` (m = 2, even n; sign test on Fibonacci grids of the closed upper
  hemisphere at two resolutions, which agree; n = 2 checked against the probability that a 3×3 GOE matrix is definite,
  (π − 2√2)/(2π) = 0.0498, Monte Carlo 0.0494 and 0.0501): P{N = 0} = 5.0·10⁻², 2.13·10⁻³, 9.1·10⁻⁵, 4.4·10⁻⁶ (35 events)
  for n = 2, 4, 6, 8, i.e. −log P/n = 1.50, 1.54, 1.55, 1.54: linear in n = n^{m/2}, as K2 predicts (and as K1 allows).
- Context from the allowed material `targets/kostlan-variance/` (Monte Carlo on S²): E N/n = 0.2735, 0.2602, 0.2400,
  0.2297, 0.2232 for n = 25, 50, 100, 200, 400 — a slow approach to a positive limit 4πν_BF, consistent with K0.

## 8. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| K0 | VALID | §4 (NS16 Thm 3, tameness checked in every C² chart; local limit F_BF∘g_a^{1/2}; m = 1 exact) |
| K1 | VALID, every m ≥ 1, all n ≥ 1, both parities | §5 (needs only the weaker K3 of §3.8) |
| K2 | VALID for even n as stated | §6.1 (Pitt + EPW + one-cap positivity); odd n in §6.2 |
| K3 | VALID (n_0 = 12, C_m = 2π in (a), c_m = 1/8 in (b) for k ≤ 3, c_m = 1/10 in (c), C^∞ paths) | §3 |
| K4 | VALID as far as a literature search can establish it | §2 |

Odd n (K2): f_n is odd, so N(f_n) ≥ 1 and P{N(f_n) = 0} = 0; Pitt is unavailable. The speed n^{m/2} is still optimal
along odd n: P{N(f_n) ≤ 2} ≥ exp(−C″n^{m/2}) (Proposition 6.1: a Cameron–Martin shift by an odd zonal polynomial whose zero
set is the equator, plus the Gaussian correlation inequality for the small ball), and N(f_n) = 1 on that event when m ≥ 2.

**Weakest points of my own proofs.**
1. Black boxes: NS16 Theorem 3 (for K0) and NS16 Theorem 1 and Lemmas 6–7 (for K1, Proposition 5.8) are used, not
   re-proved. Their hypotheses are checked: tameness of Kostlan's ensemble in every C² chart, ν_BF > 0, and the local
   limit with C^k convergence of the covariance (Lemma 5.6).
2. The stability lemma and its corollary (Lemma 5.1, Corollary 5.2) are transferred from the planar paper with the claim
   that the planar proofs are dimension-free except for the invertibility of the flow-box map, which is written out; the
   rest is not re-written for R^m.
3. Proposition 5.8 (mean of the truncated local count, uniform in n ≥ n_1 and r ≥ r_0) is soft: C¹ convergence in law of
   f_n∘ψ_{x,e} to F_BF, Skorokhod and Fatou. It gives the bound but no rate in n.
4. Lemma 5.7 (sup of the remainder off the chart centre) uses transition maps between scaled gnomonic charts; their
   derivative bounds A_m come from compactness and are not computed.
5. Odd n (Proposition 6.1, not needed for the claims as stated) uses Royen's Gaussian correlation inequality and explicit
   numerical margins valid for n ≥ 71.
6. K4 rests on a literature search, which cannot be exhaustive.
