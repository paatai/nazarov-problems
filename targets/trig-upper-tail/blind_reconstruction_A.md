Curated by Paata Ivanisvili.

# Blind reconstruction A (level 1) — target `trig-upper-tail`, problem N095(b), claims Z1–Z4

Started 2026-12-21 06:29 PT. **Level 1**: only the hypotheses and the claimed conclusions of the brief were given. The proofs
below are my own; cited results are listed in §2.2 with the exact statements used.

## 0. Verdicts

Level 1. **Z2: VALID** (all m ≥ 2, both cutoffs, speed L). **Z3: VALID** for outer probability (speed L² for m = 2,
L^{m/(m−1)} for m ≥ 3, both cutoffs). **Z1: VALID** (citing NS16 Theorems 1 and 3 and Appendix C.2; tameness checked for both
cutoffs). **Z4: NEW AS FAR AS WE CAN TELL** for Z2 and Z3; Z1 is KNOWN. Details and weakest points in §12; the slow, non-summable
decay of K_L is handled in Lemma 4.1, Lemma 6.2 and Lemma 3.1 (summary at the end of §7).

## 1. Reading record (every file opened, in order)

1. `targets/ROLES.md`
2. `targets/trig-upper-tail/blind_statements_A.md` (the brief)
3. `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`
4. Directory listings (names only) of the allowed folders `targets/nodal-concentration-bf/`, `targets/analytic-upper-tail/`,
   `targets/kostlan-upper-tail/`, `targets/kostlan-lower-tail/`, `targets/rm-lower-tail/`, `targets/trig-variance/`,
   `paper/nodal-concentration-bf/`.
5. `targets/kostlan-upper-tail/AUDIT.md`
6. `targets/trig-variance/AUDIT.md`
7. NS16 (arXiv:1507.02017v1), PDF downloaded to `/tmp/ns16/`, my own text extraction `/tmp/ns16/ns16_mine.txt`. Read: Theorem 1,
   §1.1.2, §1.2.2–§1.2.6 (Definitions 2–5), §1.3–§1.5 (Theorems 2, 3, §1.5.2, §1.5.4), §1.6.3, §2.1, §6.2.2, Appendix C.1–C.2.
   (A file `/tmp/ns16/ns16.txt` left there by another process was not opened.)
8. `targets/kostlan-upper-tail/blind_reconstruction_A.md`: the list of section headers (by grep) and §§4–7 (its Lemmas 4.1–4.3,
   Proposition 5.1, Proposition 6.1, Lemma 7.1). Only Lemma 7.1 is reused below (reproved in full as Lemma 3.5); the rest was read
   for comparison of structure.
9. My own outputs only: `/tmp/blindA_arxiv.txt` (arXiv API search results; copied to `code_blind_A/arxiv_search_out.txt`) and
   `/tmp/blindA_quadform.txt` (numerics; copied to `code_blind_A/quadform_check_out.txt`).
10. Re-read parts of item 3 (the sheet's previous-results section, its "still open" list and bibliography) for Z4.
11. Three web searches (results seen as the search tool's summaries and snippets only). The tool also saved the full result pages
    automatically in its own tool-output folder outside the repository; I did not open those files.
12. Also listed (names only): `problems/` filtered for N095, and `problems/N095-exponential-concentration-of-the-number-of-nodal/`.
13. To check this record: my own run's transcript (fetched to /tmp) and a list of its tool calls derived from it.

No file of `targets/trig-upper-tail/` other than the brief was opened or listed, apart from my own folder `code_blind_A/`; no
forbidden folder, planning note, `STATE.md`, `PROGRESS.md` or git history was opened. No git command of any kind was run.

## 2. Setting, notation, cited facts

### 2.1 Setting and notation

Λ is the cube [−1,1]^m (L ∈ ℕ) or the closed unit ball (L ≥ 1 real), m ≥ 2. Λ_L = ℤ^m ∩ LΛ, D = #Λ_L. There are 0 < a_Λ ≤ A_Λ
with a_Λ L^m ≤ D ≤ A_Λ L^m for L ≥ 1, and D/L^m → |Λ|. Every k ∈ Λ_L has |k_j| ≤ ⌊L⌋ for each j and |k| ≤ √m L.

Rescaled field. T_L = ℝ^m/2πLℤ^m with the flat distance d_L, V_L = (2πL)^m = vol T_L, and F(u) = f_L(u/L). In complex form
F(u) = D^{−1/2} Σ_{k∈Λ_L} ζ_k e^{ik·u/L}, with ζ_0 = ξ_0 and ζ_{±k} = (ξ_k ∓ iη_k)/√2 for k ∈ Λ_L^+; then
E[ζ_k conj(ζ_{k'})] = 1_{k=k'} for all k, k' ∈ Λ_L. F extends to an entire function on ℂ^m, 2πLℤ^m-periodic in Re z, and for
z = x + iy:
  (2.1)  E|Σ_j c_j ∂^{α_j} F(z_j)|² = D^{−1} Σ_{k∈Λ_L} |Σ_j c_j (ik/L)^{α_j} e^{ik·z_j/L}|²   (any finite family),
  (2.2)  E|F(x+iy)|² = D^{−1} Σ_k e^{−2k·y/L} ≤ e^{2√m|y|}.
(2.1) follows from E[ζ_k conj ζ_{k'}] = 1_{k=k'}. F is stationary: for v ∈ T_L, (ζ_k e^{ik·v/L})_k has the law of (ζ_k)_k.

Counts. For a continuous g on a space X and U ⊂ X open, N(g;U) is the number of components of Z(g) contained in U; N(g) = N(g;X).
N(f_L) = N(F), and the components of Z(f_L) of flat diameter ≥ δ/L are those of Z(F) of diameter ≥ δ; N^{≥δ}(F) is their number.
A function u ∈ C¹(U) is **μ-stable on U** if there is no x ∈ U with |u(x)| ≤ μ and |∇u(x)| ≤ μ.

Cubes. For a closed cube Q and a ≥ 0, Q^{(a)} is the open concentric cube of side side(Q) + 2a.

### 2.2 Cited facts (exact statements used; hypotheses checked where they are used)

- **[NS-T1]** NS16 Theorem 1: if the spectral measure ρ of a continuous Gaussian stationary F on ℝ^m satisfies (ρ1) ∫|λ|⁴dρ < ∞,
  (ρ2) no atoms, (ρ3) not supported on a linear hyperplane, then there is ν ≥ 0 with N_S(R;F)/vol S(R) → ν a.s. and in mean for
  every bounded open convex S ∋ 0; and ν > 0 provided (ρ4) holds. **[NS-C2]** NS16 Appendix C.2: if the interior of the convex
  hull of spt ρ contains a point of spt ρ, then (ρ4) holds; in particular if 0 ∈ spt ρ.
- **[NS-T3]** NS16 Theorem 3 (with Definitions 2–6 and §1.5.2): for a tame parametric Gaussian ensemble (f_L) on a compact
  manifold X and every choice of component counting measures n_L, E*|L^{−m}∫1 dn_L − n_∞(X)| → 0, where on every chart
  π: U → X, n_∞ = π_*(ν̄_π vol) and ν̄_π(x) is the NS constant of the local limit at x. Tame (Definition 5): (i) locally uniformly
  controllable — the kernels are C^{1,1} (we have C^∞), liminf_L inf_{x∈Q} det C_{x,L} > 0 with
  C_{x,L}(i,j) = L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x}, and limsup_L ‖K_L‖_{L,Q,2} < ∞ with
  ‖K‖_{L,Q,k} = max_{|α|,|β|≤k} max_{x,y∈Q} L^{−|α|−|β|}|∂_x^α∂_y^β K(x,y)|; (ii) for a.e. x the scaled kernels
  K_{x,L}(u,v) = K_L(x+u/L, x+v/L) converge pointwise to a continuous k_x(u−v) (Definition 2); (iii) the limiting spectral measure
  has no atoms. NS16 §2.1 verifies all of this for the cube ensemble.
- **[NS-M]** NS16 §6.2.2: on C¹_*(ℝ^m) = {G ∈ C¹: |G| + |∇G| ≠ 0 everywhere}, G ↦ N(G; B(r)) is lower semicontinuous, hence
  Borel. The argument (persistence of each component contained in an open set under small C¹ perturbations; Lemma 3.3 below is
  a quantitative form) applies verbatim to N(G;U) for any bounded open U, on tori and on coordinate subtori. All counts used below
  are of this form, for fields that are a.s. in C¹_* (Lemma 4.4), hence are measurable.
- **[Mil]** Milnor (Proc. AMS 15 (1964)): if V ⊂ ℝ^n is the zero set of real polynomials of degree ≤ k (k ≥ 1), the sum of the
  Betti numbers of V is ≤ k(2k−1)^{n−1}. We use only b_0(Z(P)) ≤ k(2k−1)^{n−1} for one real polynomial P ≢ 0 of degree ≤ k
  (if deg P = 0, Z(P) = ∅).
- **[BTIS]** Borell–TIS: if (X_s)_{s∈S} is a centred Gaussian family on a countable S with sup X_s < ∞ a.s., then E sup X_s < ∞
  and P{sup X_s − E sup X_s > u} ≤ exp(−u²/(2σ²)), σ² = sup_s Var X_s.
- **[Hoe]** Hoeffding: for independent X_1,…,X_n with values in [0,T], P{Σ(X_i − EX_i) ≥ s} ≤ exp(−2s²/(nT²)).
- **[Poi]** Poisson summation: for g ∈ C_c^∞(ℝ^m), Σ_{k∈ℤ^m} g(k) = Σ_{n∈ℤ^m} ĝ(2πn), ĝ(η) = ∫g(x)e^{−iη·x}dx.
- **[Cau]** Cauchy estimates on polydiscs and the sub-mean value property of |G|² for holomorphic G:
  |G(0)|² ≤ (πr²)^{−d}∫_{P(0,r)}|G|² (iterate the one-variable property), P(0,r) the polydisc of polyradius r in ℂ^d.
- **[Sob]** Sobolev: for an integer s_0 > m/2 + 1 there is C_S(m) with sup_{b̄}(|h| + |∇h|) ≤ C_S ‖h‖_{H^{s_0}(b)} for every cube b
  of side in [1/2, 1] and h ∈ C^∞(b̄), where ‖h‖²_{H^{s_0}(b)} = Σ_{|α|≤s_0} ∫_b |∂^α h|². We fix s_0 = m + 2.
- **Topology**: in a compact Hausdorff space, components coincide with quasi-components (Šura-Bura), i.e. a component is the
  intersection of the clopen sets containing it.

## 3. Deterministic lemmas [own proofs; Lemma 3.5 is the verified Kostlan Lemma 7.1, reproved]

**Lemma 3.1 (components of the zero set of a trigonometric polynomial).** Let d ≥ 1, L ≥ 1, and let g ≢ 0 be a real
trigonometric polynomial on 𝕋^d = ℝ^d/2πℤ^d of degree ≤ L in each variable: g(x) = Σ_{k∈ℤ^d, |k_j|≤L} c_k e^{ik·x},
c_{−k} = conj c_k. Then b_0(Z(g)) ≤ A_d L^d, with A_1 = 2 and A_d = 2d(4d)^{d−1} + dA_{d−1}.

*Proof.* Let L' = ⌊L⌋. d = 1: with z = e^{ix}, g = z^{−L'}p(z), p a polynomial of degree ≤ 2L', p ≢ 0; so g has at most 2L'
zeros on the circle, and the components of Z(g) are points. d ≥ 2: let Y = ∪_j {x_j = π} and W = 𝕋^d ∖ Y ≅ (−π,π)^d, and use
s_j = tan(x_j/2), a homeomorphism W → ℝ^d. Since e^{ix_j} = (1+is_j)/(1−is_j),
e^{ik_jx_j} = (1+is_j)^{L'+k_j}(1−is_j)^{L'−k_j}/(1+s_j²)^{L'}, so g = P(s)/∏_j(1+s_j²)^{L'} on W with
P(s) = Σ_k c_k ∏_j (1+is_j)^{L'+k_j}(1−is_j)^{L'−k_j}, a polynomial of total degree ≤ 2dL', real-valued on ℝ^d (hence with real
coefficients), and P ≢ 0 because g is real-analytic and ≢ 0. A component of Z(g) contained in W is a component of Z(g) ∩ W
(maximality), i.e. corresponds to a component of Z(P); by [Mil] there are ≤ 2dL'(4dL'−1)^{d−1} ≤ 2d(4d)^{d−1}L^d of them. A
component meeting Y meets some {x_j = π}; let g_j = g|_{x_j=π}, a real trigonometric polynomial on 𝕋^{d−1} of degree ≤ L in each
variable. If g_j ≢ 0, each such component contains a component of Z(g_j) (the component of Z(g) ∩ {x_j = π} through a meeting point
is a connected subset of Z(g)), and distinct components of Z(g) are disjoint; so there are ≤ b_0(Z(g_j)) ≤ A_{d−1}L^{d−1} of them. If
g_j ≡ 0, the torus {x_j = π} ⊂ Z(g) is connected, so at most one component meets it. Summing (L ≥ 1): b_0(Z(g)) ≤ A_d L^d. □

*Remark.* For our ensembles f_L has degree ≤ ⌊L⌋ in each variable (both cutoffs). The deterministic bound is of the order of the
typical count because the degree equals the frequency scale; this is what makes the boundary term trivial in §7 (for Kostlan's
ensemble the analogous bound on great circles is off by a factor √n).

**Lemma 3.2 (locality).** Let X be a locally compact Hausdorff space, Z ⊂ X closed, U ⊂ X open, and γ ⊂ U compact. Then γ is a
component of Z if and only if it is a component of Z ∩ U. Consequently, if Ū is compact and U' ⊃ Ū is open, the components of
Z(g) contained in U are exactly the components of Z(g) ∩ U' contained in U; so N(g;U) depends only on g|_{U'}.

*Proof.* (⇒) is clear. (⇐) Let C be the component of Z containing γ; choose V open with γ ⊂ V ⊂ V̄ ⊂ U and V̄ compact. In the
compact Hausdorff space Y = C ∩ V̄ the component containing γ is a connected subset of Z ∩ U containing γ, hence equals γ. By
Šura-Bura, γ is the intersection of the clopen subsets of Y containing it; as Y ∖ V is compact and disjoint from γ, finitely many
of them have an intersection A (clopen in Y) with γ ⊂ A ⊂ V. A is closed in C, and open in C (A = A ∩ V = C ∩ V ∩ O for an open O).
C is connected, so C = A ⊂ V ⊂ U, and then C ⊂ Z ∩ U is connected and contains γ, so C = γ. For the consequence: a component of
Z(g) contained in U is closed and inside Ū, hence compact; a component γ of Z(g) ∩ U' with γ ⊂ U is closed in U' and its closure
lies in Ū ⊂ U', so it is compact. Apply the first part (with U' in place of U). □

**Lemma 3.3 (stability).** Let K ⊂ ℝ^d be compact, s ∈ (0,1], U ⊃ K + B̄(0,3s) open, u, v ∈ C²(U), h = v − u, μ > 0 and
0 < θ ≤ μ/2 with 2θ/μ ≤ s. Assume |h| ≤ θ and |∇h| ≤ θ on U, and that u is μ-stable on U. Then to every component Γ of
Z(v) = {x ∈ U: v(x) = 0} with Γ ⊂ int K corresponds a component Γ' of Z(u) = {x ∈ U: u(x) = 0} with Γ' ⊂ K + B̄(0,s), and Γ ↦ Γ'
is injective. In particular #{components of Z(v) contained in int K} ≤ #{components of Z(u) contained in K + B̄(0,s)}.

*Proof.* Put u_λ = u + λh (λ ∈ [0,1]). If |u(x)| < μ then |∇u(x)| > μ and |∇u_λ(x)| > μ − θ ≥ μ/2. On Z(u_λ), |u| = λ|h| ≤ θ < μ.
On the open set O = {(λ,x): ∇u_λ(x) ≠ 0} the field V(λ,x) = −h(x)∇u_λ(x)/|∇u_λ(x)|² is continuous and C¹ in x. For a solution of
ẋ = V(λ,x), d/dλ u_λ(x(λ)) = h + ∇u_λ·V = 0; so a solution starting on Z(u) stays on Z(u_λ), where |V| ≤ θ/(μ/2) ≤ s. A solution
started at x_0 ∈ Z(u) ∩ (K + B̄(0,2s)) at λ = 0 stays in the compact set (K + B̄(0,3s)) ∩ ∪_λ Z(u_λ), on which |∇u_λ| ≥ μ/2, so it
exists on [0,1] and moves by ≤ s; likewise backwards from points of Z(v) ∩ (K + B̄(0,2s)) at λ = 1. Let φ (forward) and ψ
(backward) be the resulting maps; they are continuous, injective (uniqueness), move points by ≤ s, and ψ∘φ = id, φ∘ψ = id where
defined. Let Γ ⊂ int K be a component of Z(v); Γ is compact (closed in Z(v) ∩ K). ψ(Γ) ⊂ K + B̄(0,s) is connected and lies in Z(u);
let Γ' be the component of Z(u) containing it and Γ'' the component of Γ' ∩ W containing ψ(Γ), W = {x: dist(x,K) < 2s}. φ is defined
on Γ'' and φ(Γ'') is a connected subset of Z(v) containing φ(ψ(Γ)) = Γ, so φ(Γ'') ⊂ Γ and Γ'' = ψ(φ(Γ'')) ⊂ ψ(Γ); hence
Γ'' = ψ(Γ), which is compact. Since u is μ-stable, ∇u ≠ 0 on Z(u), so Z(u) is a C² hypersurface, locally connected; Γ' is open in
Z(u) and Γ'' is open in Γ' ∩ W, hence in Γ'. Thus Γ'' is clopen in the connected Γ', and Γ' = ψ(Γ) ⊂ K + B̄(0,s). Injectivity:
ψ is injective and distinct Γ are disjoint. □

*Symmetric use.* If instead v is μ-stable on U and |h|, |∇h| ≤ θ ≤ μ/4 on U, then u is (μ/2)-stable on U (|u| ≤ μ/2 ⇒ |v| < μ ⇒
|∇v| > μ ⇒ |∇u| > μ/2), and Lemma 3.3 applies with level μ/2, the same θ, and any s ≥ 4θ/μ.

**Lemma 3.4 (minimal faces).** Let Q ⊂ T_L be a closed cube (side < 2πL) and 𝒦 a box complex on Q (the product of partitions of
the sides of Q into closed intervals); each face σ ∈ 𝒦 has a dimension, a relative interior relint σ, and σ ∖ relint σ is a union
of faces of smaller dimension; every point of Q lies in the relative interior of exactly one face. Let S_{m−1} be the union of the
faces of dimension ≤ m−1, Z ⊂ T_L closed and disjoint from the vertices of 𝒦, and 𝒢 a set of components of Z, each contained in
int Q and meeting S_{m−1}. Then #𝒢 ≤ Σ_{σ∈𝒦, 1≤dim σ≤m−1} #{components of Z ∩ σ contained in relint σ}. If Z = Z(g), each
component of Z ∩ σ contained in relint σ is a component of Z(g|_{E_σ}), where E_σ is the coordinate subtorus of dimension dim σ
through σ; so the summand is ≤ N_σ := N(g|_{E_σ}; relint σ).

*Proof.* For Γ ∈ 𝒢 let σ_Γ be a face of minimal dimension with Γ ∩ relint σ_Γ ≠ ∅ (it exists, as Γ meets S_{m−1}, and its
dimension is ≥ 1 because Z avoids vertices). If Γ met σ_Γ ∖ relint σ_Γ, it would meet the relative interior of a face of smaller
dimension (descend through the faces), contradicting minimality; so Γ ∩ σ_Γ ⊂ relint σ_Γ. Let K_Γ be the component of Z ∩ σ_Γ
through a point of Γ ∩ relint σ_Γ. K_Γ is connected in Z, so K_Γ ⊂ Γ ∩ σ_Γ ⊂ relint σ_Γ. Distinct Γ are disjoint, so Γ ↦ (σ_Γ,K_Γ)
is injective. For the last statement: K_Γ is a component of Z(g|_{E_σ}) ∩ relint σ (any connected subset of it containing K_Γ is a
connected subset of Z ∩ σ), and it is compact; apply Lemma 3.2 in E_σ with U = relint σ. □

**Lemma 3.5 (truncated sums with joint stretched-exponential tails).** (The verified Lemma 7.1(i) of
`targets/kostlan-upper-tail/blind_reconstruction_A.md`; proof re-derived here.) Let a ∈ (0,1], C ≥ 1, c > 0, P ∈ ℕ, η > 0. Let
(S_j)_{j∈J} be ℤ_{≥0}-valued random variables, J = J_1 ⊔ … ⊔ J_P, such that for every l, every B ⊂ J_l and all integers k_j ≥ 1,
P{S_j ≥ k_j ∀j ∈ B} ≤ ∏_{j∈B} C e^{−ck_j^a}. Then there is M_0 = M_0(C,c,a,η,P) such that for every integer T ≥ M_0,
P{Σ_{j∈J}(S_j − T)_+ ≥ η|J|} ≤ P exp(−(c/8)(η|J|/P)^a).

*Proof.* Let Y_j = (S_j − T)_+, x = η|J|/P, θ = (c/4)x^{a−1}. If Σ_J Y_j ≥ Px, then Σ_{J_l} min(Y_j, x) ≥ x for some l (otherwise
each Y_j < x, so min(Y_j,x) = Y_j and Σ_J Y_j < Px). For an integer y ≥ 0, e^{θ min(y,x)} = 1 + Σ_{k≥1} w_k 1_{y≥k} with
w_k = e^{θ min(k,x)} − e^{θ min(k−1,x)} ∈ [0, θe^{θ min(k,x)}], and w_k = 0 for k > x + 1. For k ≤ x+1, θ min(k,x) ≤ (c/4)k^a
(if k ≤ x: x^{a−1}k = k^a(k/x)^{1−a} ≤ k^a; if x < k: θx = (c/4)x^a ≤ (c/4)k^a). Expanding the product over j ∈ J_l and using the
hypothesis with k_j' = T + k_j: E∏_{J_l} e^{θ min(Y_j,x)} ≤ (1+β)^{|J_l|}, β = Σ_{k≥1} θ e^{(c/4)k^a} C e^{−c(T+k)^a}. Since
(T+k)^a ≥ 2^{a−1}(T^a + k^a) and 2^{a−1} ≥ 1/2, β ≤ θ A_T with A_T = C e^{−cT^a/2} Σ_k e^{−(c/4)k^a} → 0; let M_0 be such that
A_T ≤ η/(2P) for T ≥ M_0. Chebyshev: P{Σ_{J_l} min(Y_j,x) ≥ x} ≤ e^{−θx}(1+β)^{|J|} ≤ e^{−θx + θη|J|/(2P)} = e^{−θx/2} = e^{−(c/8)x^a};
sum over l. □

(Saved 06:54 PT.)

## 4. Quadratic forms of the field: where the slow decay of K_L is handled [own proofs]

K_L(u/L) → k_Λ(u) = |Λ|^{−1}∫_Λ e^{iξ·u}dξ, which decays like |u_j|^{−1} (cube) or |u|^{−(m+1)/2} (ball): the covariance is not
summable over a lattice, so row-sum (Schur/Gershgorin) bounds applied to the covariance itself fail. Nothing below sums the
covariance. Instead, in the exact identity (2.1) the sharp spectral weight 1_{Λ_L}(k) is replaced by a smooth majorant or minorant
and Poisson summation is applied to the smooth weight only. Fix once and for all even functions w^± ∈ C_c^∞(ℝ^m) with
w^+ ≥ 0, w^+ = 1 on Λ, and 0 ≤ w^− ≤ 1, supp w^− ⊂ int Λ, w^− = 1 on ½Λ.

**Lemma 4.1 (quadratic forms).** (i) For s_1 ∈ ℕ and b ≥ 0 there is C_+ = C_+(m,Λ,s_1,b) such that for all L ≥ 1, all finite
families of points z_j = x_j + iy_j ∈ ℂ^m with |y_j| ≤ b whose real parts are pairwise at d_L-distance ≥ 1, and all coefficients
c_{j,α} ∈ ℂ (|α| ≤ s_1):  E|Σ_j Σ_α c_{j,α}∂^αF(z_j)|² ≤ C_+ Σ_{j,α}|c_{j,α}|².
(ii) There are D_Q ≥ 1, L_Q and c_− > 0 (depending on m, Λ) such that for L ≥ L_Q, real points x_j ∈ T_L pairwise at distance
≥ D_Q, and c_{j,α} ∈ ℂ (|α| ≤ 1):  E|Σ_j Σ_{|α|≤1} c_{j,α}∂^αF(x_j)|² ≥ c_− Σ_{j,α}|c_{j,α}|². Hence the covariance matrix of
the real vector (F(x_j), ∇F(x_j))_j has smallest eigenvalue ≥ c_−, and so has that of every sub-vector (a principal submatrix);
every sub-vector of dimension n has a density bounded by (2πc_−)^{−n/2}.

*Proof.* Put p_j(ξ) = Σ_α c_{j,α}(iξ)^α and ‖c_j‖² = Σ_α|c_{j,α}|². By (2.1) the left sides equal D^{−1}Σ_{k∈Λ_L}|A_k|²,
A_k = Σ_j p_j(k/L)e^{ik·z_j/L}. For an even w ∈ C_c^∞ and ω ∈ ℂ^m, [Poi] applied to x ↦ w(x/L)P(x/L)e^{ix·ω/L} (P a polynomial)
gives Σ_{k∈ℤ^m} w(k/L)P(k/L)e^{ik·ω/L} = L^m Σ_{n∈ℤ^m} Φ(ω − 2πLn), Φ(ω) = ∫w(ξ)P(ξ)e^{iξ·ω}dξ. For |Im ω| ≤ 2b, N integrations
by parts give |Φ(ω)| ≤ C_N(1 + |Re ω|)^{−N}·(size of the coefficients of P), with C_N depending on w, b, N, deg P. Choosing n_0
with |a − 2πLn_0|_∞ ≤ πL, the other n satisfy |a − 2πLn|_∞ ≥ πL|n − n_0|_∞, so for N ≥ m+1
  (4.1)  Σ_n (1 + |a − 2πLn|)^{−N} ≤ C'_N (1 + d_L(a,0))^{−N}   (L ≥ 1).
Packing: if points of T_L are pairwise ≥ D ≥ 1 apart, then for each j, Σ_{l≠j}(1 + d_L(x_j,x_l))^{−N} ≤ C''_{m,N} D^{m−N}
(group the l by d_L(x_j,x_l) ∈ [2^iD, 2^{i+1}D): at most (2^{i+3})^m of them by disjointness of the balls of radius D/2).
(i) Since w^+ ≥ 1_{Λ_L}(k) at k/L, Σ_{k∈Λ_L}|A_k|² ≤ Σ_{k∈ℤ^m} w^+(k/L)|A_k|² = Σ_{j,l} Σ_k w^+(k/L)p_j(k/L)conj(p_l(k/L))
e^{ik·(z_j − conj z_l)/L} = L^m Σ_{j,l} Σ_n Φ_{jl}(z_j − conj z_l − 2πLn), Φ_{jl}(ω) = ∫w^+ p_j conj(p_l) e^{iξ·ω}dξ. Here
|Im(z_j − conj z_l)| ≤ 2b, so by (4.1) the (j,l) entry is ≤ C‖c_j‖‖c_l‖(1 + d_L(x_j,x_l))^{−N}, and Schur's test with the packing
bound (D = 1) gives Σ_{k∈Λ_L}|A_k|² ≤ C L^m Σ_j‖c_j‖². Divide by D ≥ a_Λ L^m.
(ii) Since 0 ≤ w^− ≤ 1_Λ, Σ_{k∈Λ_L}|A_k|² ≥ Σ_k w^−(k/L)|A_k|² = L^m Σ_{j,l} M_{jl} with M_{jl} = Σ_n Φ^−_{jl}(x_j − x_l − 2πLn),
Φ^−_{jl}(ω) = ∫w^− p_j conj(p_l)e^{iξ·ω}dξ. Diagonal: M_{jj} ≥ ∫w^−|p_j|² − C_N L^{−N}‖c_j‖² ≥ (c_w − C_NL^{−N})‖c_j‖², where
c_w = min_{‖c‖=1}∫w^−(ξ)|Σ_{|α|≤1}c_α(iξ)^α|²dξ > 0 (w^− > 0 on the open set ½Λ, where a nonzero polynomial of degree ≤ 1 cannot
vanish identically). Off-diagonal: |M_{jl}| ≤ C_N‖c_j‖‖c_l‖(1 + d_L(x_j,x_l))^{−N}, and by Schur and packing the off-diagonal part
has norm ≤ C_N C''D_Q^{m−N}. Take N = m+1, then D_Q and L_Q with C_N L_Q^{−N} + C_NC''D_Q^{−1} ≤ c_w/2. Then the quadratic form is
≥ (L^m/D)(c_w/2)Σ‖c_j‖² ≥ (c_w/(2A_Λ))Σ‖c_j‖² =: c_−Σ‖c_j‖². For real coefficients this is the stated eigenvalue bound. □

*Where this is used.* Lemma 4.1(i) bounds the variance in every Borell–TIS step (Lemma 4.3), and Lemma 4.1(ii) gives every joint
density at separated points (Proposition 5.1). These are the two places where a stationary-field proof would sum covariances; the
sharp cutoff enters only through 1_{Λ_L} ≤ w^+ and w^− ≤ 1_{Λ_L}. The third place, the remainder of the finite-range
decomposition, is handled by exact Fourier diagonalisation on the torus (Lemma 6.2).

**Lemma 4.2 (uniform suprema).** For d ∈ {1,…,m}, ρ ≥ 1, a real point c ∈ T_L and coordinate directions e_{i_1},…,e_{i_d}, let
Ψ = max{|F(c + Σ_r ζ_r e_{i_r})|: ζ ∈ ℂ^d, |ζ_r| ≤ 4ρ}. Then EΨ² ≤ m_Ψ(ρ)² := (4ρ+1)^{2d} e^{2√(md)(4ρ+1)} for all L ≥ 1.

*Proof.* By [Cau] with r = 1, Ψ² ≤ π^{−d}∫_{P(0,4ρ+1)}|F(c + Σζ_re_{i_r})|²dA(ζ); take expectations and use (2.2) with
|Im| ≤ √d(4ρ+1). □

**Lemma 4.3 (joint large suprema).** Let ρ ≥ 1, d_σ ∈ {1,…,m}, and let (c_σ, e_{i_1(σ)},…,e_{i_{d_σ}(σ)})_{σ∈B} be a finite family
with the real points c_σ pairwise at distance ≥ 8ρ√m + 1; let Ψ_σ be as in Lemma 4.2. If t_σ ≥ 2m_Ψ(ρ) for all σ, then
P{Ψ_σ > t_σ ∀σ ∈ B} ≤ ∏_{σ∈B} exp(−t_σ²/(8C_+)), with C_+ = C_+(m,Λ,0,4ρ√m) of Lemma 4.1(i).

*Proof.* Let T = (Σt_σ²)^{1/2}, β_σ = t_σ/T and Υ = Σ_σ β_σΨ_σ, the supremum of the centred Gaussian family
Σ_σ β_σ Re(e^{iφ_σ}F(z_σ)) over φ_σ ∈ ℝ and z_σ in the polydiscs (a countable dense set of parameters suffices by continuity).
Each member has variance ≤ E|Σ_σ β_σ e^{iφ_σ}F(z_σ)|² ≤ C_+ Σβ_σ² = C_+ by Lemma 4.1(i): |Im z_σ| ≤ 4ρ√m, and the real parts of
z_σ, z_{σ'} are ≥ 1 apart by the separation of the centres. EΥ ≤ Σβ_σ EΨ_σ ≤ m_Ψ Σβ_σ ≤ ½Σβ_σt_σ = T/2, and Υ > Σβ_σt_σ = T on
the event. [BTIS] gives P{Υ − EΥ > T/2} ≤ e^{−T²/(8C_+)} = ∏_σ e^{−t_σ²/(8C_+)}. □

**Lemma 4.4 (a.s. regularity; Bulinskaya-type bound).** Let G be a centred Gaussian field with C² paths on an open set of a
d-dimensional flat torus or ℝ^d, U a cube of side ≤ ℓ, and U_1 the concentric closed cube of side ℓ + 2, contained in the domain.
Suppose that for every y ∈ U_1 the vector (G(y), ∇G(y)) has a density bounded by β_0 and that E sup_{U_1}(|∇G| + ‖D²G‖) ≤ κ. Then
for 0 < μ ≤ 1 and K ≥ 1, P{G is not μ-stable on Ū} ≤ (2√d(ℓ+2)K/μ + 1)^d β_0(4μ)^{d+1} + κ/K. In particular (μ → 0, then K → ∞)
a.s. G has no point of Ū with G = 0 = ∇G, i.e. G|_U ∈ C¹_*.

*Proof.* On {sup_{U_1}(|∇G| + ‖D²G‖) ≤ K}, if x ∈ Ū has |G(x)| ≤ μ and |∇G(x)| ≤ μ, the nearest point y of the grid (μ/(K√d))ℤ^d has
|x − y| ≤ μ/(2K) ≤ ½, so y and the segment [x,y] lie in U_1, and |∇G(y)| ≤ 3μ/2, |G(y)| ≤ 3μ/2: an event of probability
≤ β_0(4μ)^{d+1} for each of the ≤ (2√d(ℓ+2)K/μ + 1)^d grid points in U_1. Add P{sup > K} ≤ κ/K (Markov). □

For G = F (or F restricted to a coordinate subtorus, with the tangential gradient), Lemma 4.1(ii) (one point) gives β_0, and
Lemma 4.2 with [Cau] gives κ; for G = F_r see Lemma 6.1(d).

## 5. Joint tails of face counts [own proof; the mechanism is that of the verified box-count bounds]

A **face** is a closed box σ ⊂ T_L parallel to a coordinate d_σ-plane (1 ≤ d_σ ≤ m), with centre c_σ, directions
e_{i_1},…,e_{i_{d_σ}} and all sides ≤ ρ_0; E_σ is the coordinate subtorus of dimension d_σ through σ, and
N_σ = N(F|_{E_σ}; relint σ) (for d_σ = m, N_σ = N(F; int σ); for d_σ = 1, N_σ is the number of zeros of F in the open segment).

**Proposition 5.1.** Let ρ_0 ≥ 1. There are D_J, L_J, C_J and c_J > 0, depending only on m, Λ, ρ_0, such that for L ≥ L_J, every
finite family B of faces with sides ≤ ρ_0 whose centres are pairwise at distance ≥ D_J (dimensions may differ), and all integers
k_σ ≥ 1:  P{N_σ ≥ k_σ ∀σ ∈ B} ≤ ∏_{σ∈B} C_J exp(−c_J k_σ^{1/d_σ}).

*Proof.* Let ρ = ρ_0 + 6 and D_J = max(8ρ√m + 1, D_Q + 2√m(ρ_0 + 5)); L_J ≥ max(L_Q, ρ). Measurability: by Lemma 4.4 and
Lemma 4.1(ii), a.s. each F|_{E_σ} is in C¹_*, so N_σ is measurable by [NS-M].
*Chart.* For σ ∈ B with d = d_σ let u_σ(y) = F(c_σ + Σ_r y_r e_{i_r}) (y ∈ ℂ^d), K_σ = {y ∈ ℝ^d: c_σ + Σy_re_{i_r} ∈ σ} ⊂
[−ρ_0/2, ρ_0/2]^d and U_σ = K_σ + B(0,4) ⊂ (−ρ,ρ)^d. As 2πL > 2ρ, y ↦ c_σ + Σy_re_{i_r} is an isometry of (−ρ,ρ)^d into E_σ, and by
Lemma 3.2, N_σ is the number of components of Z(u_σ|_{U_σ}) contained in int K_σ.
*Reduction.* It suffices to prove the bound when every k_σ ≥ k_0 = k_0(m,Λ,ρ_0) (fixed below): indices with k_σ < k_0 can be
dropped from the event, and C_J ≥ e^{c_J k_0}.
*Taylor step.* Let d'_σ = ⌊(k_σ/2^d)^{1/d}⌋ (≥ 2 for k_σ ≥ k_0), P_σ the Taylor polynomial of u_σ at 0 of degree ≤ d'_σ − 1, and
Ψ_σ = max_{|ζ_r|≤4ρ}|u_σ(ζ)| (as in Lemma 4.2). By [Cau], |∂^αu_σ(0)|/α! ≤ Ψ_σ(4ρ)^{−|α|}, so on [−ρ,ρ]^d
|u_σ − P_σ| + |∇(u_σ − P_σ)| ≤ Ψ_σ Σ_{n≥d'}(n+1)^{d}(1 + n)4^{−n} ≤ C_d 2^{−d'_σ}Ψ_σ, and ‖D²u_σ‖ ≤ dΨ_σ (Cauchy on polydiscs of
radius 3ρ ≥ 3 around real points of [−ρ,ρ]^d).
*Parameters.* t_σ = 2^{d'_σ/(4(d+1))}, μ_σ = 4C_d 2^{−d'_σ/2}, θ_σ = C_d 2^{−d'_σ}t_σ ≤ μ_σ/4, ϑ_σ = μ_σ/(d^{3/2}t_σ).
*Events.* α_σ = {Ψ_σ > t_σ}; γ_σ = {u_σ is not μ_σ-stable on U_σ}; γ'_σ = {∃y ∈ ϑ_σℤ^d ∩ (K_σ + B̄(0,5)): |u_σ(y)| ≤ 2μ_σ and
|∇u_σ(y)| ≤ 2μ_σ}.
*Inclusion {N_σ ≥ k_σ} ⊂ α_σ ∪ γ'_σ (a.s.).* Off α_σ ∪ γ_σ: u_σ is μ_σ-stable on U_σ and ‖u_σ − P_σ‖_{C¹(U_σ)} ≤ θ_σ ≤ μ_σ/4. By
the symmetric use of Lemma 3.3 (K = K_σ, U = U_σ ⊃ K_σ + B̄(0,3), s = 1 ≥ 4θ_σ/μ_σ; P_σ is μ_σ/2-stable, in particular
P_σ ≢ 0), N_σ ≤ #{components of Z(P_σ) ∩ U_σ contained in K_σ + B̄(0,1)}; these are compact, hence by Lemma 3.2 (X = ℝ^d) components
of Z(P_σ), and by [Mil] there are ≤ (d'−1)(2d'−3)^{d−1} ≤ 2^{d−1}d'^d ≤ k_σ/2 < k_σ of them. So {N_σ ≥ k_σ} ⊂ α_σ ∪ γ_σ. Off α_σ, if
x ∈ Ū_σ has |u_σ(x)| ≤ μ_σ and |∇u_σ(x)| ≤ μ_σ, the nearest y ∈ ϑ_σℤ^d has |y − x| ≤ ϑ_σ√d/2 = μ_σ/(2dt_σ) ≤ ½ (μ_σ ≤ 1 ≤ t_σ), hence
|∇u_σ(y)| ≤ μ_σ + dt_σ|y−x| ≤ 2μ_σ and |u_σ(y)| ≤ μ_σ + 2μ_σ|y − x| ≤ 2μ_σ; so γ_σ ∖ α_σ ⊂ γ'_σ.
*α-events.* For A ⊂ B, Lemma 4.3 (centres ≥ 8ρ√m + 1 apart; t_σ ≥ 2m_Ψ(ρ) once k_0 is large) gives
P(∩_A α_σ) ≤ ∏_A exp(−t_σ²/(8C_+)).
*γ'-events.* For G ⊂ B and a choice of grid points y_σ (σ ∈ G), put x_σ = c_σ + Σ_r(y_σ)_re_{i_r}; then |x_σ − c_σ| ≤ √m(ρ_0 + 5),
so the x_σ are pairwise ≥ D_Q apart, and (u_σ(y_σ), ∇u_σ(y_σ))_{σ∈G} = (F(x_σ), (∂_{i_r}F(x_σ))_r)_{σ∈G} is a sub-vector of
(F(x_σ), ∇F(x_σ))_{σ∈G}. By Lemma 4.1(ii) its density is ≤ ∏_σ(2πc_−)^{−(d_σ+1)/2}, so the probability that
|u_σ(y_σ)| ≤ 2μ_σ, |∇u_σ(y_σ)| ≤ 2μ_σ for all σ ∈ G is ≤ ∏_σ (2πc_−)^{−(d_σ+1)/2}(4μ_σ)^{d_σ+1}. There are
≤ ∏_σ(2(ρ_0+5)/ϑ_σ + 1)^{d_σ} choices, so P(∩_G γ'_σ) ≤ ∏_G C t_σ^{d_σ}μ_σ ≤ ∏_G C' 2^{d'_σ(d/(4(d+1)) − 1/2)} ≤ ∏_G C'2^{−d'_σ/4},
with C' = C'(m,Λ,ρ_0).
*Combination.* ∩_B(α_σ ∪ γ'_σ) = ∪_{B = A⊔G}(∩_Aα_σ ∩ ∩_Gγ'_σ), and P(U ∩ V) ≤ (P(U)P(V))^{1/2}. Hence
P{N_σ ≥ k_σ ∀σ} ≤ ∏_σ (e^{−t_σ²/(16C_+)} + C'^{1/2}2^{−d'_σ/8}) ≤ ∏_σ C'' 2^{−d'_σ/8} (t_σ² = 2^{d'_σ/(2(d+1))} grows exponentially in
d'_σ), and 2^{−d'_σ/8} ≤ 2^{1/8} exp(−(log 2/8)(k_σ/2^{d_σ})^{1/d_σ}). This is the claim with c_J = (log 2)/16 and a suitable C_J. □

*Remarks.* (1) For d_σ = 1 this gives exponential tails for zeros on separated segments (no Jensen formula needed: the Taylor
polynomial has ≤ d' − 1 real zeros). (2) Within one family the faces must be D_J-separated; faces of one tile are handled below by a
union over the choice of one face per tile. (3) Constants depend on ρ_0; for tiles of side t we take ρ_0 = t, which is fixed before
the other parameters in §7.

(Saved 06:55 PT.)

## 6. Finite-range decomposition on T_L [own construction]

**White noise on T_L.** Let e_k(u) = (2πL)^{−m/2}e^{ik·u/L} (k ∈ ℤ^m), an orthonormal basis of L²(T_L), and let (ω_k), (ω'_k) be two
independent families of standard Gaussians with ω_{−k} = conj ω_k, ω_0 real N(0,1), and ω_k = (a_k + ib_k)/√2 (a_k, b_k i.i.d. N(0,1))
for k in a half-space; similarly ω'_k. For a real g ∈ C^∞(T_L) put (g⋆W)(u) = Σ_k ω_k (g⋆e_k)(u) = (2πL)^{−m/2}Σ_k ĝ(k)ω_k e^{ik·u/L},
ĝ(k) = ∫_{T_L} g(x)e^{−ik·x/L}dx. It is a centred stationary Gaussian field with C^∞ paths (ĝ decays rapidly) and
  (6.1)  E[(g⋆W)(u)(g⋆W)(v)] = ∫_{T_L} g(u−x)g(v−x)dx,   E|∂^α(g⋆W)(u)|² = ‖∂^αg‖²_{L²(T_L)}.

**Spectral split.** For w ∈ (0, ½] fix an even φ_w ∈ C_c^∞(ℝ^m) with 0 ≤ φ_w ≤ 1, φ_w = 1 on (1−w)Λ, supp φ_w ⊂ (1 − w/2)·int Λ, and
put ψ_w = φ_w². Since ψ_w = 1 on ½Λ for every w ≤ ½, ψ_w ≥ w_0 for a fixed w_0 ∈ C_c(int ½Λ), 0 ≤ w_0 ≤ 1, w_0 ≢ 0. Define
  q(u) = (2πL)^{−m/2}D^{−1/2}Σ_{k∈ℤ^m}φ_w(k/L)e^{ik·u/L} = a_L Σ_{n∈ℤ^m}Φ_w(u − 2πLn),
  Φ_w(v) = ∫φ_w(ξ)e^{iξ·v}dξ, a_L = (2π)^{−m/2}(L^m/D)^{1/2} ≤ (2π)^{−m/2}a_Λ^{−1/2}
(the second form by [Poi]); Φ_w is real, even and Schwartz. Let χ ∈ C_c^∞(ℝ^m) be radial, 0 ≤ χ ≤ 1, χ = 1 on B(0,½), supp χ ⊂ B(0,1),
χ_r = χ(·/r), and for 1 ≤ r < πL/2 regard qχ_r as a function on T_L supported in the embedded ball B(0,r). Set
  F^{(1)} = q⋆W,  F^{(2)}(u) = D^{−1/2}Σ_{k∈Λ_L}(1 − ψ_w(k/L))^{1/2}ω'_k e^{ik·u/L},  F = F^{(1)} + F^{(2)},
  F_r = (qχ_r)⋆W,  H = F − F_r = (q(1 − χ_r))⋆W + F^{(2)}.

**Lemma 6.1.** (a) F has the law of u ↦ f_L(u/L). (b) F_r is stationary, and F_r|_A, F_r|_{A'} are independent whenever
d_L(A, A') > 2r; more generally restrictions to sets pairwise more than 2r apart are mutually independent. (c) H is stationary and
  ε_H := Σ_{|α|≤s_0}E|∂^αH(0)|² ≤ C_1 w + C_2(w)(r^{−1} + L^{−1}),
with C_1 = C_1(m,Λ). (d) There are c_1 > 0 (depending on m, Λ only) and, for each w, r_1(w) and L_1(w) such that for w ≤ ½,
r ≥ r_1(w), L ≥ L_1(w): the covariance matrix of (F_r(y), ∇F_r(y)) has smallest eigenvalue ≥ c_1 (so its density is
≤ β_0 := (2πc_1)^{−(m+1)/2}); and for every cube Q' of side ≤ ℓ (ℓ ≥ 1), E sup_{Q'}(|∇F_r| + ‖D²F_r‖) ≤ κ(ℓ), with κ independent of
w ≤ ½, r ≥ 1 and L ≥ 1.

*Proof.* (a) supp φ_w ⊂ int Λ, so φ_w(k/L) ≠ 0 only for k ∈ Λ_L, and q̂(k) = (2πL)^{m/2}D^{−1/2}φ_w(k/L); hence
F = D^{−1/2}Σ_{Λ_L}ζ_k e^{ik·u/L} with ζ_k = φ_w(k/L)ω_k + (1 − ψ_w(k/L))^{1/2}ω'_k. These satisfy ζ_{−k} = conj ζ_k, are independent over
{k, −k} pairs, ζ_0 is real N(0,1) and, for k ≠ 0, ζ_k is circular with E|ζ_k|² = ψ_w + 1 − ψ_w = 1: the law of the ζ_k of §2.1.
(b) Stationarity from (6.1). x ↦ (qχ_r)(u − x) is supported in the ball B(u,r), so by (6.1) the covariance vanishes when
d_L(u,v) ≥ 2r; restrictions of a jointly Gaussian field with vanishing cross-covariances are independent.
(c) The two summands of H are independent and stationary. By (6.1), E|∂^α(q(1−χ_r))⋆W(0)|² = ‖∂^α(q(1 − χ_r))‖²_{L²(T_L)}. On the
fundamental domain [−πL, πL)^m, q = a_LΦ_w + R with |∂^βR| ≤ C_N(w)L^{−N} (the terms n ≠ 0), |∂^βΦ_w(u)| ≤ C_N(w)(1 + |u|)^{−N}, and
1 − χ_r vanishes on B(0, r/2) and has bounded derivatives; with N = m + 1 this gives ‖∂^α(q(1−χ_r))‖²_{L²} ≤ C(w)(r^{−1} + L^{−1}).
Next, E|∂^αF^{(2)}(0)|² = D^{−1}Σ_{Λ_L}(1 − ψ_w(k/L))|(k/L)^α|² ≤ m^{|α|}D^{−1}#(Λ_L ∖ L(1−w)Λ), and
#(ℤ^m ∩ LΛ) − #(ℤ^m ∩ L(1−w)Λ) = |Λ|L^m(1 − (1−w)^m) + O(L^{m−1}) (lattice points in dilates of a convex body), which is
≤ D(C mw + CL^{−1}).
(d) For a unit c = (c_0, c') ∈ ℝ^{1+m}, by (6.1), Var(c_0F^{(1)}(0) + c'·∇F^{(1)}(0)) = D^{−1}Σ_kψ_w(k/L)(c_0² + (c'·k/L)²)
≥ D^{−1}Σ_k w_0(k/L)(c_0² + (c'·k/L)²) → |Λ|^{−1}∫w_0(ξ)(c_0² + (c'·ξ)²)dξ uniformly in c (equicontinuous Riemann sums); the limit
has a positive minimum 4c_1 over the unit sphere. So for L ≥ L_1 the variance is ≥ 2c_1. For F_r = F^{(1)} − (q(1−χ_r))⋆W the triangle
inequality in L²(P) and (c) give Var(c·(F_r, ∇F_r)(0))^{1/2} ≥ (2c_1)^{1/2} − C(w)(r^{−1} + L^{−1})^{1/2} ≥ c_1^{1/2} for r ≥ r_1(w),
L ≥ L_1(w). For the sup bound: ‖∂^βq‖²_{L²(T_L)} = D^{−1}Σ_kφ_w(k/L)²|(k/L)^β|² ≤ m^{|β|} (φ_w ≤ 1, supp φ_w ⊂ Λ), hence
‖∂^α(qχ_r)‖_{L²} ≤ C_α uniformly in w, r ≥ 1, L. Cover Q' by ≤ (2ℓ + 2)^m cubes b of side in [½, 1]; by [Sob] applied to each ∂_jF_r,
sup_b(|∇F_r| + ‖D²F_r‖) ≤ C‖F_r‖_{H^{s_0+1}(b)}, and E‖F_r‖²_{H^{s_0+1}(b)} = vol(b)Σ_{|α|≤s_0+1}‖∂^α(qχ_r)‖²_{L²} ≤ C. Sum the
second moments and use Cauchy–Schwarz. □

**Lemma 6.2 (chi-square tail of the remainder; exact diagonalisation).** There is A_w (depending on m, Λ, w only) such that for
1 ≤ r ≤ L/2 and all η > 0:  P{‖H‖²_{H^{s_0}(T_L)} ≥ ηV_L} ≤ exp(−(η − 2ε_H)V_L/(4A_w)).

*Proof.* H = Σ_k h_k e^{ik·u/L} with h_k = (2πL)^{−m/2}ĝ(k)ω_k + D^{−1/2}(1 − ψ_w(k/L))^{1/2}1_{Λ_L}(k)ω'_k, g = q(1 − χ_r) (real and
even, so ĝ is real and even). Thus h_{−k} = conj h_k, the h_k are independent over pairs {k, −k}, h_0 is real, and for k ≠ 0, h_k is
circular with E|h_k|² = σ_k². By Parseval, ‖H‖²_{H^{s_0}} = (2πL)^mΣ_k p(k/L)|h_k|², p(ξ) = Σ_{|α|≤s_0}ξ^{2α}. Grouping k with −k:
‖H‖² = Σ_j a_jX_j with independent X_j, each Exp(1) (pairs k ≠ 0, a = 2(2πL)^mp(k/L)σ_k²) or χ²_1 (k = 0), and Σ_ja_j = E‖H‖² = V_Lε_H
(stationarity). Weights: (2πL)^mσ_k² ≤ |ĝ(k)|² + (2π)^m/a_Λ; |ĝ(k)| ≤ ‖g‖_{L¹(T_L)} ≤ 2a_L‖Φ_w‖_{L¹(ℝ^m)}; and for |k/L| ≥ 2√m (outside
supp φ_w, where ĝ(k) = −(qχ_r)^(k)), integration by parts gives |(k/L)^γ||ĝ(k)| ≤ ‖∂^γ(qχ_r)‖_{L¹} ≤ C(w) for |γ| ≤ s_0 (the factor
r^m from vol B(0,r) is absorbed by the L^{−N} decay of R since r ≤ L). Hence p(k/L)|ĝ(k)|² ≤ C(w) for all k and a_j ≤ A_w. With
λ = 1/(4A_w), λa_j ≤ ¼ and log Ee^{λa_jX_j} ≤ 2λa_j for both laws (−log(1−x) ≤ 2x and −½log(1−2x) ≤ 2x for 0 ≤ x ≤ ¼). Chernoff:
P{Σa_jX_j ≥ ηV_L} ≤ exp(−ληV_L + 2λV_Lε_H). □

**Lemma 6.3 (bad cubes for H).** Let θ > 0, and let 𝒬 be a tiling of T_L by congruent closed cubes of side t_L ≥ 8. Then
#{Q ∈ 𝒬: sup_{Q^{(3)}}(|H| + |∇H|) > θ} ≤ 3^m C_S²‖H‖²_{H^{s_0}(T_L)}/θ², and for each Q,
P{sup_{Q^{(3)}}(|H| + |∇H|) > θ} ≤ (2t_L + 14)^m C_S² ε_H/θ².

*Proof.* Tile T_L by cubes b of side 2πL/⌈2πL⌉ ∈ [½, 1]. By [Sob], b is bad (sup_{b̄}(|H| + |∇H|) > θ) only if
‖H‖²_{H^{s_0}(b)} > θ²/C_S², so #{bad b} ≤ C_S²‖H‖²/θ². If sup_{Q^{(3)}} > θ, some bad b̄ meets Q^{(3)}; a given b̄ meets Q^{(3)} for at
most 2^m ≤ 3^m tiles Q (b̄ + [−3,3]^m has side ≤ 7 < t_L). For the second bound, Q^{(3)} meets ≤ (2t_L + 14)^m cubes b, and
P{‖H‖_{H^{s_0}(b)} > θ/C_S} ≤ C_S²vol(b)ε_H/θ² (Markov and stationarity). □

**Lemma 6.4 (instability of F_r on a tile).** For w ≤ ½, r ≥ r_1(w), L ≥ L_1(w), μ ∈ (0,1] and every closed cube Q of side
≤ ℓ: P{F_r is not μ-stable on Q^{(3)}} ≤ p(μ;ℓ) := (2√m(ℓ + 8)μ^{−1−1/(2m)} + 1)^m β_0(4μ)^{m+1} + κ(ℓ+8)μ^{1/(2m)}, and
p(μ;ℓ) → 0 as μ → 0, uniformly in w, r, L. Also, a.s. F_r ∈ C¹_* on T_L.

*Proof.* Lemma 4.4 with G = F_r, the constants β_0, κ of Lemma 6.1(d), and K = μ^{−1/(2m)}; the first term is O(μ^{1/2}). □

The point of Lemma 6.1(d) and Lemma 6.4 is that the non-degeneracy and the instability probability of F_r do not depend on w: this
lets μ be fixed before w (the order of parameters in §7 is therefore not circular).

(Saved 07:03 PT.)

## 7. Proofs of Z2 and Z3 (all m ≥ 2, both cutoffs)

### 7.1 Tiles, colourings and the boundary term

Fix t ≥ 16 (chosen in §7.4). For L ≥ L_0 let n_L = ⌈2πL/t⌉, t_L = 2πL/n_L ∈ [t/2, t], and tile T_L by the M = n_L^m closed cubes
Q_i = ∏_j[i_j t_L, (i_j + 1)t_L] (i ∈ {0,…,n_L − 1}^m); t_L^mM = V_L, and M ≤ 2^mV_L/t^m.

*Colourings.* For p ∈ ℕ with n_L ≥ 2p write n_L = pq + ρ' (0 ≤ ρ' < p), and colour an index i ∈ {0,…,n_L−1} by c(i) = i mod p if
i < pq and c(i) = p + (i − pq) otherwise; the colour of Q_i is (c(i_1),…,c(i_m)) ∈ {0,…,2p−1}^m. If two distinct tiles have the same
colour, then in some coordinate j, i_j ≠ i'_j, c(i_j) = c(i'_j) < p, so i_j ≡ i'_j (mod p), both < pq, and the cyclic index distance is
≥ min(p, n_L − (pq − p)) = p; so the tiles are at flat distance ≥ (p−1)t_L and their centres at distance ≥ pt_L. A colour class is
*regular* if all its c_j are < p; there are p^m regular classes, each with exactly q^m tiles; the other tiles number ≤ mpn_L^{m−1}.

*Boundary term.* Every component of Z(F) either meets the grid 𝒢 = ∪_i∂Q_i or lies in int Q_i for exactly one i. 𝒢 is the union of
the m·n_L hyperplane subtori {u_j = l t_L}. In the coordinates x = u/L, f_L restricted to {x_j = 2πl/n_L} is a real trigonometric
polynomial on 𝕋^{m−1} of degree ≤ ⌊L⌋ in each variable; if it is ≢ 0, at most b_0 of its zero set ≤ A_{m−1}L^{m−1} components of Z(F)
meet that subtorus (each contains a component of the restricted zero set; Lemma 3.1), and if it is ≡ 0 at most one does. Hence,
for every sample, with B the number of components meeting 𝒢:
  (7.1)  B ≤ m n_L A_{m−1}L^{m−1} ≤ (4πmA_{m−1}/((2π)^m t)) V_L   (L ≥ t/(2π)).
For m = 2 this reads: each of the 2n_L grid circles carries ≤ 2⌊L⌋ zeros of F (A_1 = 2), so B ≤ 4n_LL.

This is deterministic, so the boundary term needs no probability at all: the trigonometric degree equals the frequency scale.

### 7.2 Good tiles and the main term

Let μ ∈ (0,1], θ = μ/8, and Good(Q) = {F_r is μ-stable on Q^{(3)}} ∩ {sup_{Q^{(3)}}(|H| + |∇H|) ≤ θ}; Bad(Q) its complement. On Good(Q)
(Q^{(3)} embeds isometrically in ℝ^m since t_L + 6 < 2πL):
- Lemma 3.3 with u = F_r, v = F, h = H, K = Q, s = ¼ = 2θ/μ, U = Q^{(1)} ⊃ Q + B̄(0, ¾), together with Lemma 3.2:
  N(F; int Q) ≤ N(F_r; Q^{(1/2)}).
- The symmetric use of Lemma 3.3 with v = F_r (μ-stable), u = F, θ = μ/8 ≤ μ/4, s = ½ = 4θ/μ, K = cl Q^{(1/2)},
  U = Q^{(3)} ⊃ K + B̄(0, 3/2), together with Lemma 3.2: N(F_r; Q^{(1/2)}) ≤ N(F; Q^{(2)}).
Let T ∈ ℕ and X_Q = min(N(F_r; Q^{(1/2)}), T). Since min(N(F; int Q), T) ≤ X_Q on Good(Q) and ≤ T always,
  (7.2)  N(F) ≤ B + Σ_Q X_Q + T·#{Q: Bad(Q)} + Σ_Q (N(F; int Q) − T)_+,
and, by the second bullet, E X_Q ≤ E N(F; Q^{(2)}) + T·P(Bad(Q)).
*Mean of N on a cube.* Let n' = ⌊2πL/(t_L + 4)⌋ and s' = 2πL/n' ≥ t_L + 4. The n'^m disjoint open cubes of a tiling of T_L by cubes of
side s' each contain a translate of Q^{(2)}, and components contained in different ones are different; by stationarity,
n'^m E N(F; Q^{(2)}) ≤ E N(F), i.e. E N(F; Q^{(2)}) ≤ E N(F) s'^m/V_L. By Z1 (§8), E N(F) ≤ (ν_Λ + o(1))V_L, and s'/t_L → 1 + 4/t.
Hence M·E N(F; Q^{(2)}) ≤ (ν_Λ + o(1))(1 + 5/t)^m V_L for L ≥ L_0.
*Measurability.* F, F_r ∈ C¹_* a.s. (Lemmas 4.4, 6.4), F|_{E_σ} ∈ C¹_* a.s. for all coordinate subtori; all counts above are
measurable by [NS-M]. Good(Q) is measurable: exhaust Q^{(3)} by compact cubes and use that the minimum of the continuous function
max(|F_r|, |∇F_r|) over a compact set is the infimum over a countable dense subset (likewise for sup(|H| + |∇H|)).

### 7.3 The three random terms

(A) *Hoeffding for X_Q.* Choose p_H with (p_H − 1)t_L ≥ 2r + 8 (p_H = ⌈(2r+8)/(t/2)⌉ + 1). X_Q depends only on F_r|_{Q^{(1)}}
(Lemma 3.2), and for two tiles of one colour the sets Q^{(3)} are more than 2r apart; by Lemma 6.1(b), the X_Q in one class are
independent. All X_Q have the same law (stationarity of F_r). [Hoe] in each regular class (q_H^m tiles, q_H = ⌊n_L/p_H⌋), and X_Q ≤ T
on the ≤ mp_Hn_L^{m−1} other tiles:
  P{Σ_Q X_Q > M·EX_{Q_0} + η_1M + Tmp_Hn_L^{m−1}} ≤ p_H^m exp(−2η_1²q_H^m/T²).
(B) *Bad tiles.* Bad(Q) ⊂ {F_r not μ-stable on Q^{(3)}} ∪ {sup_{Q^{(3)}}(|H| + |∇H|) > θ}. The indicators Y_Q of the first event are
independent within each class of the p_H-colouring, with EY_Q ≤ p(μ;t) (Lemma 6.4), so
  P{Σ_QY_Q > (p(μ;t) + η_2/8)M + mp_Hn_L^{m−1}} ≤ p_H^m exp(−η_2²q_H^m/32).
By Lemma 6.3 and Lemma 6.2, #{Q: sup_{Q^{(3)}}(|H| + |∇H|) > θ} ≤ 3^mC_S²η_3V_L/θ² outside an event of probability
≤ exp(−(η_3 − 2ε_H)V_L/(4A_w)).
(C) *Excess.* By Proposition 5.1 with ρ_0 = t (tiles are faces of dimension m with side t_L ≤ t), for tiles in one class of the
p_J-colouring, where p_J = ⌈2D_J/t⌉ + 1 (so (p_J − 1)t_L ≥ D_J), every subfamily satisfies the joint tail hypothesis of Lemma 3.5 with
a = 1/m, C = C_J, c = c_J, P = (2p_J)^m (all classes, regular or not, qualify). Lemma 3.5 with η = η_1: for T ≥ M_0,
  P{Σ_Q(N(F; int Q) − T)_+ ≥ η_1M} ≤ (2p_J)^m exp(−(c_J/8)(η_1M/(2p_J)^m)^{1/m}).
For Z3: by Lemma 3.4 with the box complex 𝒦_δ(Q) obtained by cutting each side of Q into n_δ = ⌈2√m t_L/δ⌉ equal intervals (mesh
h ≤ δ/(2√m)), every component of Z(F) of diameter ≥ δ contained in int Q meets the (m−1)-skeleton (an open m-box has diameter
≤ δ/2), and a.s. Z(F) avoids the finitely many vertices; so N^{≥δ}(F; int Q) ≤ S_Q := Σ_{σ∈𝒦_δ(Q), 1≤dim σ≤m−1}N_σ. Let n_f ≤ (2n_δ + 1)^m
be the number of these faces. For tiles Q in one p_J-class and k_Q ≥ 1, {S_Q ≥ k_Q ∀Q} ⊂ ∪ over choices of one face σ_Q per tile of
{N_{σ_Q} ≥ ⌈k_Q/n_f⌉ ∀Q} (n_f^{|B|} choices); the chosen faces have sides ≤ t, dimensions in [1, m−1] and centres
≥ (p_J − 1)t_L ≥ D_J apart. Proposition 5.1 and ⌈x⌉^{1/d} ≥ x^{1/(m−1)} (x > 0, d ≤ m−1) give
P{S_Q ≥ k_Q ∀Q} ≤ ∏_Q n_fC_J exp(−c_J n_f^{−1/(m−1)}k_Q^{1/(m−1)}). Lemma 3.5 with a = 1/(m−1): for T ≥ M_0',
  P{Σ_Q(S_Q − T)_+ ≥ η_1M} ≤ (2p_J)^m exp(−(c_J n_f^{−1/(m−1)}/8)(η_1M/(2p_J)^m)^{1/(m−1)}).
Since N^{≥δ}(F; int Q) ≤ min(N(F; int Q), T) + (S_Q − T)_+, (7.2) holds for N^{≥δ}(F) with S_Q in place of N(F; int Q).
For m = 2 the faces are the edges of a grid in each tile, N_σ is the number of zeros of F on an open segment, and a = 1.

### 7.4 Choice of parameters and conclusion

Given ε > 0 (we may assume ε ≤ 1), choose in this order:
1. t ≥ 16 with 4πmA_{m−1}/((2π)^mt) ≤ ε/16 and (ν_Λ + ε/64)(1 + 5/t)^m ≤ ν_Λ + ε/32;
2. η_1 = εt^m2^{−m}/16 (so η_1M ≤ εV_L/16) and p_J (depends on t only, via D_J);
3. T ∈ ℕ with T ≥ max(M_0, M_0') (Lemma 3.5 for both exponents, with δ fixed for Z3);
4. η_2 = εt^m2^{−m}/(16T) (so Tη_2M ≤ εV_L/16);
5. μ ∈ (0,1] with p(μ;t) ≤ η_2/4 (Lemma 6.4; independent of w, r, L), and θ = μ/8;
6. η_3 = η_2θ²/(2·3^mC_S²t^m) (so 3^mC_S²η_3V_L/θ² ≤ η_2M/2);
7. w ≤ ½ and then r ≥ r_1(w) with C_1w + C_2(w)r^{−1} ≤ ½min(η_3/4, η_2θ²/(4(2t+14)^mC_S²)); then p_H;
8. L_0 so large that for L ≥ L_0: L ≥ L_Q, L_J, L_1(w), r ≤ L/2, t + 6 < πL, n_L ≥ 2max(p_H, p_J), C_2(w)L^{−1} ≤ the same bound as in 7
   (so ε_H ≤ min(η_3/4, η_2θ²/(4(2t+14)^mC_S²))), E N(F) ≤ (ν_Λ + ε/64)V_L, s'/t_L ≤ 1 + 5/t, and
   Tmax(p_H, p_J)mn_L^{m−1} ≤ min(η_1, η_2/8)M.
Then P(Bad(Q)) ≤ η_2/4 + η_2/4 (Lemmas 6.4, 6.3), so M·EX_{Q_0} ≤ (ν_Λ + ε/32)V_L + TMη_2/2 ≤ (ν_Λ + ε/32 + ε/32)V_L. Outside the union
of the exceptional events in (A), (B), (C):
- B ≤ εV_L/16 by (7.1);
- Σ_QX_Q ≤ (ν_Λ + ε/16)V_L + 2η_1M ≤ (ν_Λ + ε/16 + ε/8)V_L;
- #{Bad} ≤ (η_2/4 + η_2/8 + η_2/8)M + η_2M/2 = η_2M, so T#{Bad} ≤ εV_L/16;
- the excess term is ≤ η_1M ≤ εV_L/16.
By (7.2), N(F) ≤ (ν_Λ + 3ε/8)V_L < (ν_Λ + ε)V_L there, and likewise N^{≥δ}(F). The exceptional probabilities are
p_H^m e^{−2η_1²q_H^m/T²} + p_H^me^{−η_2²q_H^m/32} + e^{−η_3V_L/(8A_w)} (as ε_H ≤ η_3/4) — all ≤ Ce^{−cL^m}, since
q_H ≥ n_L/(2p_H) ≥ πL/(tp_H) and V_L = (2πL)^m — plus the excess term: (2p_J)^m e^{−c'(η_1M)^{1/m}} ≤ Ce^{−c''L} for Z2, and
(2p_J)^me^{−c'(η_1M)^{1/(m−1)}} ≤ Ce^{−c''L^{m/(m−1)}} for Z3 (M = n_L^m ≥ (2πL/t)^m). Since m ≥ m/(m−1) ≥ 1, this gives, for L ≥ L_0,
  P{N(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL},   P*{N^{≥δ}(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL^{m/(m−1)}},
and for 1 ≤ L < L_0 the bounds hold after enlarging C. For Z3 the event {N^{≥δ} > (ν_Λ + ε)V_L} is contained in the measurable
exceptional event above (union with the null event where F vanishes at a vertex or leaves C¹_*), which proves the bound for the
outer probability P*; I do not claim measurability of N^{≥δ} (components of diameter exactly δ break semicontinuity). For Z2,
N(f_L) is measurable ([NS-M]), so the bound is for P itself. This proves Z2 and Z3 for every m ≥ 2, for the cube (L ∈ ℕ) and the
ball (L ≥ 1), with the speeds L and L^{m/(m−1)} (= L² for m = 2). □

*Where the slow, non-summable decay of K_L is handled* (as the brief asks): (1) Lemma 4.1 — majorant/minorant w^± of the sharp
cutoff plus Poisson summation of the smooth weight — gives the variance bound in Borell–TIS (Lemma 4.3) and the joint densities
(Proposition 5.1), i.e. the excess term (C); (2) the finite-range decomposition puts the sharp cutoff entirely into H through
F^{(2)} and controls H by exact Fourier diagonalisation on T_L (Lemma 6.2), never by summing a covariance; (3) the boundary term
is deterministic (Lemma 3.1). Nowhere is Σ_x|K_L(x)| or a mixing coefficient used.

(Saved 07:04 PT.)

## 8. Proof of Z1 (citing NS16; hypotheses checked)

*ν_Λ > 0.* F_Λ is stationary with spectral measure ρ = |Λ|^{−1}1_Λ(ξ)dξ (k_Λ(w) = ∫e^{iξ·w}dρ). (ρ1): spt ρ = Λ is compact, so
∫|ξ|⁴dρ < ∞; (ρ2): ρ is absolutely continuous, no atoms; (ρ3): Λ has interior, so ρ is not carried by a hyperplane. By [NS-T1] the NS
constant ν_Λ exists. The convex hull of spt ρ is Λ and 0 ∈ int Λ ∩ spt ρ, so (ρ4) holds by [NS-C2], and ν_Λ > 0 by [NS-T1].

*E N(f_L) = (ν_Λ + o(1))V_L.* Apply [NS-T3] with X = 𝕋^m (flat metric; charts are the translates of the identity on (−π,π)^m) and
f_L of the brief, whose covariance is K_L(x,y) = K_L(x − y) = D^{−1}Σ_{Λ_L}e^{ik·(x−y)}. Tameness:
- smoothness: K_L is a trigonometric polynomial, C^∞;
- C_{x,L}(i,j) = L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x} = D^{−1}Σ_{Λ_L}k_ik_j/L² → |Λ|^{−1}∫_Λξ_iξ_jdξ = c_Λδ_{ij}, c_Λ > 0 (Λ is symmetric under
  each reflection ξ_j ↦ −ξ_j and under permutations of coordinates; Riemann sums over (1/L)ℤ^m of a continuous function on the
  Jordan-measurable set Λ, and D/L^m → |Λ|), independently of x; so liminf_L inf_x det C_{x,L} = c_Λ^m > 0;
- ‖K_L‖_{L,Q,2} ≤ max_{|α|,|β|≤2}D^{−1}Σ_{Λ_L}|(k/L)^{α+β}| ≤ 1, since |k_j| ≤ L for k ∈ Λ_L;
- local limits: K_L(x + u/L, x + v/L) = D^{−1}Σ_{Λ_L}e^{i(k/L)·(u−v)} → |Λ|^{−1}∫_Λe^{iξ·(u−v)}dξ = k_Λ(u − v) for every x, with all
  derivatives and uniformly for u, v in compact sets (Riemann sums of ξ^αe^{iξ·w}, equicontinuous in w on compacts), so the limit is
  continuous in u − v whatever mode of convergence Definition 2 requires;
- the limiting spectral measure ρ has no atoms.
So the ensemble is tame, for the cube (where this is also NS16 §2.1, which treats the same ensemble on ℝ^m/ℤ^m with e^{2πiν·x},
|ν|_∞ ≤ L, up to the change of variables x ↦ 2πx and a constant factor, neither of which changes the count) and for the ball. The
local NS constant is ν̄(x) = ν_Λ for every x, so n_∞(𝕋^m) = ν_Λ(2π)^m. Taking the component counting measure (mass one per component),
∫1dn_L = N(f_L), which is measurable ([NS-M]: f_L ∈ C¹_* a.s. by Lemma 4.4) and bounded by A_mL^m (Lemma 3.1, f_L ≢ 0 a.s.). Hence
|E N(f_L)/L^m − ν_Λ(2π)^m| ≤ E*|L^{−m}N(f_L) − n_∞(𝕋^m)| → 0, i.e. E N(f_L) = (ν_Λ + o(1))V_L. This proves Z1 (for the cube along
L ∈ ℕ, for the ball along real L → ∞). □

(Saved 07:05 PT.)

## 9. Z4: novelty

**Verdict: NEW AS FAR AS WE CAN TELL** (negative evidence only), for Z2 and Z3 (Z1 is KNOWN: NS16 Theorem 3, with §2.1 for the
cube; my contribution there is only the tameness check for the ball).

Searches done:
- arXiv API, 15 queries (script `code_blind_A/arxiv_search.py`, output `code_blind_A/arxiv_search_out.txt`), e.g. "nodal components"
  AND trigonometric (0 hits); "nodal components" AND concentration; "Nazarov-Sodin" AND concentration; "upper tail" AND "nodal
  domains" (0); "number of nodal" AND "upper tail" (0); "random band-limited functions" AND nodal; "stretched exponential" AND nodal.
  Relevant hits: Lakshmi Priya, arXiv:2012.10302 (eigenfunction ensembles: monochromatic planar waves, spherical harmonics on
  geodesic balls, arithmetic random waves on 𝕋²); arXiv:1604.00638 (number of nodal components of arithmetic random waves, the
  sheet's [Roz]); NS09
  (arXiv:0706.2409, spherical harmonics); Rivera–Vanneuville (arXiv:1711.05009, lower-tail quasi-independence); band-limited
  papers (arXiv:1510.08500, 1606.05766, 1910.10784, 2102.11689) on topology, volume and direction distribution and expected nodal
  volume, not tails.
- Web searches (3 queries): exponential concentration of nodal component counts of random trigonometric polynomials on the torus
  (dimension ≥ 2, upper tail); large deviations for nodal counts of multivariate trigonometric ensembles (2025–2026); concentration
  for band-limited non-eigenfunction fields. Only the eigenfunction results above, the one-variable result of Nguyen–Zeitouni
  (arXiv:1912.12051), McAuley (arXiv:2601.04002, law of large numbers and limit theorems via quasi-association) and a 2018 thesis with
  lower-tail bounds for planar fields came up.
- NS16 §1.6.3 (read in my extraction): "We were unable to prove the exponential concentration for other ensembles considered here",
  i.e. beyond eigenfunction ensembles; the problem sheet's previous-results section and its "still open" list (both allowed
  reading) list "both tails for the trigonometric ensemble on the torus" as open, and quote McAuley (Jan. 2026) that the known
  concentration results rely on properties of Laplace eigenfunctions.
Nothing found gives an exponential or stretched-exponential upper tail for N(f_L) or N^{≥δ}(f_L) of the trigonometric ensemble
(cube or ball) for any m ≥ 2. Caveats: Z2 is an upper tail at speed L, far below the natural speed L^m = dim of the ensemble; Z3 is
at the natural speed L² only for m = 2; neither is two-sided concentration (that needs the lower tail, a separate target I did not
open). The eigenfunction arguments (NS09, Rozenshein, Lakshmi Priya) use the absence of small components (Faber–Krahn), which fails
here; so they do not cover these ensembles.

## 10. Numerics (evidence only)

`code_blind_A/quadform_check.py` (output `code_blind_A/quadform_check_out.txt`; numpy, 2 BLAS threads, nice -n 10, under 3 s) computes,
for m = 2 and both cutoffs, the eigenvalues of the covariance of (F, ∇F) at the points of an n × n grid of spacing D in T_L, from
the exact formula (2.1).
- Lemma 4.1(i): λ_max of Cov(F) on a spacing-1 grid stays bounded as the grid grows despite the non-summable covariance: for L = 32 and
  n = 4, 8, 12, 16: cube 7.69, 9.52, 9.57, 9.57; ball 9.08, 12.43, 12.59, 12.60 (similar for L = 16).
- Lemma 4.1(ii): λ_min of Cov(F, ∇F) is tiny for D ≤ 4 (oversampling of a band-limited field) and, for D = 6 < 2π, still decreasing in
  n for the ball (0.050, 0.012, 0.0024, 0.0004 for n = 4, 6, 8, 10), as expected: for D < 2π some frequencies have only one alias in
  [−1,1] and the (F, F') symbol is rank one there. For D ≥ 8 it is stable in n and of order 0.1–0.3 (L = 32: cube D = 8: 0.107,
  0.093, 0.092, 0.092; ball D = 8: 0.122, 0.120, 0.119, 0.118; cube D = 12 levels off at 0.109 for n = 12, 14, 16), and essentially
  independent of L ∈ {8, 16, 32}. This is consistent with Lemma 4.1(ii) with a moderate D_Q; the proof's D_Q and c_− are not
  effective and were not computed.

## 11. Comparison with the constructor

Not possible under the brief: `constructor_A.md`, `code_A/` and every audit file in `targets/trig-upper-tail/` were not opened. The
coordinator should compare in particular: (a) how the constructor handles the slow decay (here: smooth majorant and minorant with
Poisson summation, plus a finite-range decomposition whose remainder is controlled by exact Fourier diagonalisation); (b) the
boundary term (here deterministic, Lemma 3.1); (c) the joint tails for face counts (here Proposition 5.1, a Taylor-degree, Milnor
and grid argument with Borell–TIS); (d) the measurability conventions (outer probability for Z3).

(Saved 07:08 PT.)

## 12. Verdicts and weakest points

Level 1 (hypotheses and conclusions only). Verdicts:
- **Z2: VALID**, for m = 2 and for every m ≥ 2, cube (L ∈ ℕ) and ball (L ≥ 1): P{N(f_L) > (ν_Λ+ε)V_L} ≤ Ce^{−cL}, C, c depending on
  m, Λ, ε. Own proof (§§3–7), citing NS16 only for E N(f_L) ≤ (ν_Λ + o(1))V_L (Z1) and for measurability.
- **Z3: VALID** (stated for outer probability P*, since measurability of N^{≥δ} is not claimed), for m = 2 at speed L² and for every
  m ≥ 3 at speed L^{m/(m−1)}, both cutoffs. Own proof (§7.3(C) with Lemma 3.4 and Proposition 5.1 on faces of dimension 1,…,m−1).
- **Z1: VALID**, by citation: ν_Λ > 0 from NS16 Theorem 1 and Appendix C.2; E N(f_L) = (ν_Λ + o(1))V_L from NS16 Theorem 3, with the
  tameness hypotheses checked here (§8) for both cutoffs (for the cube also NS16 §2.1).
- **Z4: NEW AS FAR AS WE CAN TELL** for Z2 and Z3 (searches in §9); Z1 is KNOWN (NS16).

Where the slow decay of K_L is handled: Lemma 4.1 (smooth majorant and minorant of the sharp cutoff plus Poisson summation, giving
the Borell–TIS variance bound and the joint densities without summing covariances), Lemma 6.2 (the remainder H of the finite-range
decomposition contains the sharp cutoff and is controlled by exact Fourier diagonalisation on T_L), and Lemma 3.1 (deterministic
boundary term); see the paragraph at the end of §7.

Weakest points (for the coordinator and auditors):
1. Z1, and through it the mean bound used in Z2/Z3, rests on NS16 Theorem 3 as cited; the tameness check for the ball is mine and
   was made against my reading of NS16 Definitions 2–5 in my own text extraction.
2. Measurability ([NS-M]) is NS16 §6.2.2 for balls in ℝ^m, extended without proof to open cubes in tori and coordinate subtori.
   Z3 is proved for outer probability only.
3. Proposition 5.1 (joint stretched-exponential tails of face counts at separated faces of mixed dimensions) is the most intricate
   step. It combines the Taylor degree d' ≈ (k/2^d)^{1/d}, Milnor's bound, Borell–TIS for joint suprema of the holomorphic extension,
   a grid and density bound for joint near-critical points, and the split P(A∩B) ≤ √(P(A)P(B)). It was written from scratch; the
   constants t_σ, μ_σ, θ_σ, ϑ_σ deserve a hostile check.
4. The parameter order relies on Lemma 6.1(d): non-degeneracy of (F_r, ∇F_r) and the sup bound for F_r are uniform in the split
   parameter w (via w_0 ≤ ψ_w, since ψ_w = 1 on ½Λ). If that uniformity failed, μ would depend on w and the order would be circular.
5. The constants of Lemma 4.1(ii) (D_Q, L_Q, c_−) are not effective. Numerics (§10) are consistent with it and show that a
   separation above 2π is needed for (F, ∇F).
6. Lemma 3.5 is the verified Kostlan Lemma 7.1(i), reproved here, not merely cited.
7. No comparison with the constructor was possible (forbidden by the brief). The novelty verdict rests on negative evidence only.

(Saved 07:11 PT.)
