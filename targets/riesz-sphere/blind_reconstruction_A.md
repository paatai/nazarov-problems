# Blind reconstruction A — target `riesz-sphere` (problem N047)

Curated by Paata Ivanisvili

Role: BLIND RECONSTRUCTOR, level 1 (statements only, brief `blind_statements_A.md`).

Reading record (kept to the brief's allowed list):
- read: `targets/riesz-sphere/blind_statements_A.md`, `targets/ROLES.md`, `problems/N047-*/problem.tex`,
  `paper/riesz-max-principle/main.tex`;
- not read: any other file in `targets/riesz-sphere/`, and `targets/SIXTH_PASS_CANDIDATES.md`.

Log:
- 2026-12-21 01:05 PT — file created; work in progress. Sections below are appended as they are completed.
- 2026-12-21 01:17 PT — literature check done (Section L below); proof strategy fixed: inversion centred at a point of the sphere.

## L. Literature check (done first, so that every imported statement is quoted with its hypotheses)

L1. Eiderman–Nazarov, arXiv:1701.04500 (EN18), **Theorem 2.3** (verbatim): "Let μ be a non-negative measure in ℝ^d with
continuous density and compact support. Let 0<s<1. Then (1.1) holds with a constant C depending only on d and s", where (1.1) is
sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ|. (EN18 states the conjecture for "a nonnegative finite Borel measure with compact support
and continuous density with respect to the Lebesgue measure in ℝ^d".) Used only in B2.

L2. Brauchart–Dragnev–Saff, Potential Anal. 41 (2014) 647–678, arXiv:1310.2765, **Theorem 5 (Sphere Maximum Principle)**
(verbatim, their d is the sphere dimension and their s is the exponent of |x−y|^{−s}): "Let d−2 ≤ s < d. Suppose μ is a positive
measure with supp(μ) ⊂ 𝕊^d such that for some M>0, the relation U_s^μ(x) ≤ M holds μ-almost everywhere on 𝕊^d. Then U_s^μ(x) ≤ M
holds everywhere on 𝕊^d." Their proof: Kelvin transform centred at a point of the sphere, then the principle of domination for
Riesz potentials in ℝ^d (Landkof, Thm. 1.29) and the Frostman maximum principle (Landkof, Thm. 1.10: for p−2 ≤ s < p, if
U_s^μ ≤ M μ-a.e. in ℝ^p then everywhere).
- Our U_μ has kernel |x−y|^{1−s} = |x−y|^{−(s−1)} on the m-sphere, i.e. BDS exponent s−1 and BDS dimension m. The BDS range
  m−2 ≤ s−1 < m contains our range m−1 ≤ s < m, and s−1 > 0. So **the second half of B3 is known** (BDS Theorem 5 applied with
  M = sup_{supp μ}U_μ; U_μ is continuous, so the hypothesis holds everywhere on supp μ). A self-contained proof is given below anyway.

L3. Vector Riesz transform on spheres (B1, first half of B3). Searches (arXiv / web, Dec 21 2026): "maximum principle" with
"Riesz transform" and "sphere"; "vector Riesz potential" and sphere; Kelvin transform with s-Riesz transform; the Russian title of
Eiderman's talk. Findings:
- EN18 and the problem sheet: the vector maximum principle is known only for 0<s<1, d−1 ≤ s<d, radial densities, and (sheet item
  (D), this project) round spheres in ℝ³ at s=1.
- Eiderman, abstract of the talk of 7 Dec 2026 (mathnet.ru, present 53008; read through the search snippet): "proved for 0<s<1
  and d−1 ≤ s<d, and is an open problem in the general case. As far as I know, the latest results related to this problem were
  obtained in 2018" (translated). No mention of spheres.
- "Riesz transforms on spheres" (Math. Res. Lett. 1997) concerns singular integrals intrinsic to the sphere, not this problem.
- Verdict: B1 and the first half of B3 are **NEW AS FAR AS WE CAN TELL**. Their tools are classical: the Kelvin transform
  (inversion) of Riesz potentials (as in BDS §6 and Landkof), the Caffarelli–Silvestre extension kernel, and the in-plane
  maximum principle of Eiderman–Nazarov–Volberg (ENV14) in the extension form of the verified paper.

Log:
- 2026-12-21 01:33 PT — Sections 0 and 1 appended (setting, imports, planar lemmas; complete proofs of B4 and B5).

## 0. Setting and imported results

0.1 Normalisation. A similarity x ↦ c + aOx (a > 0, O orthogonal) maps 𝒮(m,d) onto itself (the density f∘(similarity)^{−1}·a^{−m}
is continuous), maps supports to supports, multiplies |R^s| at corresponding points by a^{−s}, and multiplies Λ and θ by a^{−s}.
Every statement in B1–B7 is invariant, so **S is the unit sphere centred at 0 of the linear subspace V = ℝ^{m+1}×{0} ⊂ ℝ^d**
(V = ℝ^d if d = m+1). N := m+1, e_N is the last basis vector of V, σ is the surface measure of S, K(z) = z|z|^{−s−1}.
For μ = fσ ∈ 𝒮: μ(B(x,r)) ≤ ‖f‖_∞ σ(S∩B(x,r)) ≤ c_m‖f‖_∞ r^m for all x ∈ ℝ^d, r > 0 (if S∩B(x,r) ∋ ξ then
S∩B(x,r) ⊂ S∩B(ξ,2r); chordal distance < 2r means geodesic distance 2 arcsin(·/2) < πr, so this is a cap of geodesic radius
< πr, of area ≤ |S^{m−1}|(πr)^m/m).
We say that a finite positive Borel measure ν on ℝ^n has **growth β** if ν(B(x,r)) ≤ A r^β for all x ∈ ℝ^n, r > 0, some A < ∞.

0.2 Imported results (all from allowed sources; hypotheses quoted and checked at each use).
From the verified paper `paper/riesz-max-principle/main.tex`, whose Sections 2–3 have the standing hypotheses **m ≥ 1, 0 < s < m**,
α = m+1−s, P_t(v) = c_{m,α} t^α (|v|²+t²)^{−(m+α)/2} on ℝ^m, k(u) = u|u|^{−s−1} on ℝ^m:
- **[I] Prop. "kernel identities".** For w ∈ ℝ^m, t > 0, with absolutely convergent integrals:
  (I0) ∫P_t(v)|w−v|^{1−s}dv = (|w|²+t²)^{(1−s)/2};  (I1) ∫P_t(v)k(w−v)dv = w(|w|²+t²)^{−(s+1)/2};
  (I2) ∫P_t(v) v·k(w−v)dv = −t²(|w|²+t²)^{−(s+1)/2}.
- **[Mo] Lemma "moments".** P_t > 0, P_t(v) = t^{−m}P_1(v/t), ∫P_t = 1, ∫P_1(v)|v|dv = ρ_m(s), and for m ≥ 2
  ∫P_1(v)|v|^{−1}dv = ρ_m(s)(m−s)/(m−1).
- **[Θ] Cor. "duality bound", second half** (a statement about P_1 only; its proof uses only [Mo] and Cauchy–Schwarz):
  if **m ≥ 2 and s ≥ 1**, then ∫P_1(u)|a+bu|du ≤ ρ_m(s) for all a ∈ ℝ^m, b ∈ ℝ with |a|²+b² ≤ 1 (seminorm in (a,b)).
- **[ρ] Lemma "the constants ρ_m(s)"** (m ≥ 1): ρ_m is increasing on (0,m), ρ_m(0+) = 1 (so ρ_m > 1), and
  ρ_m(s) ~ 2Γ((m+1)/2)/(√π Γ(m/2)) · (m−s)^{−1} as s ↑ m.
- **[Th] Lemma "thickening"** (hypothesis: ν ≠ 0 finite positive Borel on ℝ^d **with compact support**, ν(B(x,r)) ≤ Λr^β for all
  x ∈ ℝ^d, r > 0, with some **β ∈ (s,d]**): with φ ∈ C_c, φ ≥ 0, ∫φ = 1, supp φ ⊂ B̄(0,1), ν_δ = ν*φ_δ: ν_δ ∈ 𝒜_d,
  R^sν_δ → R^sν uniformly, sup|R^sν_δ| → sup|R^sν|, limsup_δ sup_{supp ν_δ}|R^sν_δ| ≤ sup_{supp ν}|R^sν|.
- **[H], [Tr], [Sh]** (B6 only; these are the ingredients of the paper's proof of Theorem C; hypotheses m ≥ 1, 0 < s < m,
  ambient ℝ^{m+1} ⊃ ℝ^m×{0}): Lemma H (a)–(e) for H(x) = lim_R ∫_{|w|<R}|w|^{s−m}K((w,0)−x)dw; Lemma "log-scale truncation"
  (f_ε(y) = |y|^{s−m}g(ε log|y|), g(τ) = (1−|τ|)_+, μ_ε = f_ε dH^m, R^sμ_ε(0) = 0,
  η(ε) = sup_{x≠0}|R^sμ_ε(x) − g(ε log|x|)H(x)| → 0); Prop. "sharpness"(a): c_F = N_0/ρ_m(s) > 0, where
  N_0 = ∫|w|^{s−m}(1+|w|²)^{−(s+1)/2}dw and H(y,0) = −c_F(y/|y|,0), H(e_N) = −N_0 e_N.
- **[D] Theorem D = sheet item (D)** (B2 only): S ⊂ ℝ³ a round sphere, f ≥ 0 continuous, f ≢ 0, μ = fσ ⟹
  sup_{ℝ³}|R^1μ| ≤ 19.2·sup_{supp μ}|R^1μ|.
- **[EN] EN18 Theorem 2.3** (B2 only), quoted in L1.
- Not imported but re-proved below in the generality needed (finite measures with growth, possibly unbounded support): the paper's
  Lemma "continuity", Theorem "representation formula", first half of Cor. "duality bound", Prop. "in-plane maximum principle".

## 1. Planar lemmas for finite measures with growth (proofs of B4 and B5)

**Lemma 1.1 (regularity).** Let n ≥ 1, 0 < s < n, ν finite positive Borel on ℝ^n with growth β > s (constant A).
(a) ∫_{B(x,r)}|y−x|^{−s}dν(y) ≤ ε(r) := Aβ(β−s)^{−1} r^{β−s} for all x, r.
(b) R^sν(x) converges absolutely for every x; R^sν is bounded and uniformly continuous on ℝ^n; R^sν(x) → 0 as |x| → ∞.
(c) If s > 1: U_ν is finite, bounded, U_ν(x) → 0 as |x| → ∞, U_ν ∈ C¹(ℝ^n) and ∇U_ν = (s−1)R^sν.

*Proof.* (a) Layer cake: ≤ A r^{β−s} + ∫_{r^{−s}}^∞ A λ^{−β/s}dλ = Aβ(β−s)^{−1}r^{β−s}.
(b) As in the paper's Lemma "continuity": K^{(r)}(z) = z·max(|z|,r)^{−s−1} is bounded and Lipschitz, ν is finite, so
x ↦ ∫K^{(r)}(y−x)dν(y) is bounded and Lipschitz, and it differs from R^sν by at most 2ε(r) everywhere (|K−K^{(r)}| ≤ 2|z|^{−s}
on |z| < r, 0 elsewhere). Hence R^sν is a uniform limit of bounded Lipschitz functions. Decay (no compact support needed): for
0 < r < R, |R^sν(x)| ≤ ε(r) + r^{−s}ν(B(x,R)) + R^{−s}ν(ℝ^n), and ν(B(x,R)) ≤ ν({|y| > |x|−R}) → 0 as |x| → ∞ because ν is
finite; let |x| → ∞, then R → ∞, then r → 0.
(c) |x−y|^{1−s} ≤ 1 + |x−y|^{−s}, so U_ν ≤ ν(ℝ^n) + ε(1) + ν(ℝ^n); decay as in (b). Fix x, h. The segment [x,x+h] is ν-null
(cover it by N balls of radius |h|/N: ν ≤ N·A(|h|/N)^β → 0 since β > s > 1). For y off the segment,
|x+h−y|^{1−s} − |x−y|^{1−s} = (s−1)∫_0^1 K(y−x−τh)·h dτ, and ∫∫_0^1|y−x−τh|^{−s}dτ dν(y) ≤ sup_z∫|y−z|^{−s}dν < ∞ by (a).
By Fubini, U_ν(x+h) − U_ν(x) = (s−1)∫_0^1 R^sν(x+τh)·h dτ, and (b) gives U_ν ∈ C¹ with ∇U_ν = (s−1)R^sν. ∎

For μ ∈ 𝒮, Lemma 1.1 applies with n = d and β = m > s.

**Lemma 1.2 (extension formulas, finite measures).** Let m ≥ 1, 0 < s < m, ν finite positive Borel on ℝ^m with growth β > s,
regarded also as a measure on ℝ^m×{0} ⊂ ℝ^n (n > m); F = F_ν := R^sν on ℝ^m (the in-plane field, ℝ^m-valued). Let
x = (x',x'') ∈ ℝ^m×ℝ^{n−m}, t = |x''| > 0. Then
- (E0) if s > 1: U_ν(x) = ∫P_t(v)U_ν(x'+v)dv; hence sup_{ℝ^n}U_ν = sup_{ℝ^m}U_ν;
- (E1) R^sν(x) = ( ∫P_t(v)F(x'+v)dv , (x''/t²)∫P_t(v) v·F(x'+v)dv );
- (E2) if m ≥ 2 and s ≥ 1: |R^sν(x)| ≤ ρ_m(s)·sup_{ℝ^m}|F|.

*Proof.* (E0): U_ν(x) = ∫(|z−x'|²+t²)^{(1−s)/2}dν(z); insert (I0) with w = z−x' and use Tonelli (positive integrands).
(E1): R^sν(x) = ∫(z−x', −x'')(|z−x'|²+t²)^{−(s+1)/2}dν(z). In the first component insert (I1) with w = z−x'; in the second
use (I2) in the form (|w|²+t²)^{−(s+1)/2} = −t^{−2}∫P_t(v)v·k(w−v)dv; then exchange the integrals. Fubini applies because ν is
finite and sup_{w∈ℝ^m}∫P_t(v)|v|^j|w−v|^{−s}dv < ∞ for j = 0,1: on |w−v| < 1 use P_t(v)|v|^j ≤ C_t and ∫_{|u|<1}|u|^{−s}du < ∞
(s < m); on |w−v| ≥ 1 the integrand is ≤ P_t(v)|v|^j, integrable by [Mo]. (This uniform bound replaces the compact support used
in the paper's Theorem "representation formula".) (E2): for a unit vector e = (a,e'') let b = e''·x''/t, so |a|²+b² ≤ 1;
by (E1) and v = tu, e·R^sν(x) = ∫P_1(u)(a+bu)·F(x'+tu)du, so |e·R^sν(x)| ≤ sup|F|·∫P_1|a+bu| ≤ ρ_m(s)sup|F| by [Θ]. ∎

**Lemma 1.3 (P0: potential maximum principle in the plane).** Let m ≥ 2, m−1 ≤ s < m, s > 1, ν ≠ 0 finite positive Borel on
ℝ^m with growth β > s. Then sup_{ℝ^m}U_ν = sup_{supp ν}U_ν. (This is Frostman's maximum principle, Landkof Thm 1.10, for the Riesz
kernel |x|^{−(s−1)} = |x|^{α'−m} with α' = m+1−s ∈ (1,2]; a self-contained proof follows.)

*Proof.* U_ν is continuous, positive and → 0 at infinity (Lemma 1.1(c)), so M := sup U_ν > 0 is attained. Suppose M is attained
at x0 ∉ supp ν; δ0 := dist(x0, supp ν) > 0. We show sup_{supp ν}U_ν ≥ M (and for s > m−1 we get a contradiction outright).
*Case m−1 < s < m (α ∈ (1,2)).* Put W(t) = ∫P_t(v)U_ν(x0+v)dv = ∫(|z−x0|²+t²)^{(1−s)/2}dν(z) by (E0). Since
0 ≤ a^{(1−s)/2} − (a+t²)^{(1−s)/2} ≤ ((s−1)/2)a^{−(s+1)/2}t² and |z−x0| ≥ δ0 on supp ν, M − W(t) ≤ ((s−1)/2)δ0^{−s−1}ν(ℝ^m)t².
On the other hand M − W(t) = ∫P_t(v)(M − U_ν(x0+v))dv, the function M − U_ν(x0+·) is continuous, ≥ 0 and ≢ 0 (it tends to
M > 0 at infinity); choose R_1 with κ := ∫_{|v|≤R_1}(M − U_ν(x0+v))dv > 0; for 0 < t ≤ 1, |v| ≤ R_1,
P_t(v) ≥ c_{m,α}t^α(R_1²+1)^{−(m+α)/2}; so M − W(t) ≥ c_1t^α, c_1 > 0. Since α < 2 this is impossible for small t.
*Case s = m−1 (then m ≥ 3).* U_ν = ∫|x−y|^{2−m}dν(y) is harmonic on Ω = ℝ^m∖supp ν (differentiate under the integral on compact
subsets of Ω; ν finite). By the strong maximum principle U_ν ≡ M on the component Ω_0 ∋ x0. Ω_0 unbounded contradicts U_ν → 0.
If Ω_0 is bounded, ∅ ≠ ∂Ω_0 ⊂ supp ν and U_ν = M on ∂Ω_0 by continuity, so sup_{supp ν}U_ν = M. ∎

**Theorem 1.4 (B4).** Let m ≥ 2, m−1 ≤ s < m, s > 1, ν ≠ 0 finite positive Borel on ℝ^m with growth β > s (no compact support).
Then sup_{ℝ^m} e·F ≤ max{0, sup_{supp ν} e·F} for every unit e ∈ ℝ^m, and sup_{ℝ^m}|F| = sup_{supp ν}|F|.

*Proof* (the paper's argument, with Lemmas 1.1–1.2 replacing compact support). G := e·F is continuous and G → 0 at infinity
(Lemma 1.1(b), n = m). Suppose M := sup G > max{0, sup_{supp ν}G}. Then M > 0 is attained at some x0 ∉ supp ν;
δ0 := dist(x0, supp ν) > 0.
*Case m−1 < s < m.* W(t) := ∫P_t(v)G(x0+v)dv = ∫e·(z−x0)(|z−x0|²+t²)^{−(s+1)/2}dν(z) by (E1). By the mean value theorem,
|(a+t²)^{−(s+1)/2} − a^{−(s+1)/2}| ≤ ((s+1)/2)a^{−(s+3)/2}t²; with a = |z−x0|² ≥ δ0² and |e·(z−x0)| ≤ |z−x0| we get
|W(t) − M| = |W(t) − G(x0)| ≤ ((s+1)/2)δ0^{−s−2}ν(ℝ^m)t². As in Lemma 1.3, M − W(t) = ∫P_t(v)(M − G(x0+v))dv ≥ c_1t^α with
c_1 > 0 (M − G(x0+·) is continuous, ≥ 0, → M > 0 at infinity). Contradiction for small t, since α < 2.
*Case s = m−1 (m ≥ 3).* For fixed z, y ↦ k(z−y) = (m−2)^{−1}∇_y|z−y|^{2−m} has harmonic components on ℝ^m∖{z}; so G is harmonic
on Ω = ℝ^m∖supp ν and the argument of Lemma 1.3 (strong maximum principle on the component of x0; unbounded component
contradicts G → 0 < M; bounded component has boundary in supp ν where G = M) gives a contradiction.
Finally, if F(y) ≠ 0 take e = F(y)/|F(y)|: |F(y)| = e·F(y) ≤ max{0, sup_{supp ν}e·F} ≤ sup_{supp ν}|F|. ∎

**Theorem 1.5 (B5).** Let m ≥ 1, 0 < s < m (this contains B5's range m ≥ 2, 1 < s < m), ν finite positive Borel on ℝ^m with growth β > s,
L := sup_{ℝ^m}|F_ν|. Then L < ∞ and ν(B̄(ξ,r)) ≤ 2^{(s+1)/2}ρ_m(s)·L·r^s for all ξ ∈ ℝ^m, r > 0. So c(m,s) = 2^{(s+1)/2}ρ_m(s)
= O(ρ_m(s)) works.

*Proof.* L < ∞ by Lemma 1.1(b). Put x = (ξ, r e_N) ∈ ℝ^{m+1}. Directly, e_N·R^sν(x) = −r∫(|z−ξ|²+r²)^{−(s+1)/2}dν(z). By (E1)
(x'' = r e_N, t = r), e_N·R^sν(x) = r^{−1}∫P_r(v) v·F(ξ+v)dv, whose modulus is ≤ r^{−1}L∫P_r(v)|v|dv = Lρ_m(s) by [Mo]. Hence
r∫(|z−ξ|²+r²)^{−(s+1)/2}dν(z) ≤ ρ_m(s)L, and the left side is ≥ r(2r²)^{−(s+1)/2}ν(B̄(ξ,r)) = 2^{−(s+1)/2}r^{−s}ν(B̄(ξ,r)). ∎

## 2. The inversion centred at a point of the sphere

Fix p ∈ S and put x0 := −p, ι(x) := p + 4(x−p)/|x−p|² on ℝ^d∖{p} (inversion of radius 2 about p),
L := {z ∈ V : z·x0 = 1} (the tangent m-plane of S at x0), Π := {v ∈ V : v·x0 = 0} (its direction space).

**Lemma 2.1 (geometry).**
(i) ι is a smooth involution of ℝ^d∖{p}, |ι(x)−p| = 4/|x−p|, and Dι(x) = λ(x)(I − 2nn^T) with λ(x) = 4/|x−p|², n = (x−p)/|x−p|.
(ii) |ι(x)−ι(y)| = 4|x−y|/(|x−p||y−p|).
(iii) ι maps S∖{p} bijectively onto L, ι(x0) = x0, and |z−p|² = |z−x0|² + 4 ≥ 4 for z ∈ L.
(iv) ι|_L : L → S∖{p} is a conformal diffeomorphism with factor λ(z) = 4/|z−p|² ∈ (0,1]: Dι(z) maps Π = T_zL onto T_{ι z}S and
    σ(ι(E)) = ∫_E λ^m dH^m for Borel E ⊂ L. Since I−2nn^T is a symmetric orthogonal involution mapping Π onto T_{ι z}S, it also
    maps T_{ι z}S onto Π and the normal line ℝ·ι(z) onto ℝ·x0 (orthogonal complements within V).
(v) For y ∈ S: |y−p|² + |y−x0|² = 4 and |ι(y)−x0| = 2|y−x0|/|y−p|. For z ∈ L: |ι(z)−x0| = 2|z−x0|/|z−p| ≤ |z−x0|.

*Proof.* (i) ι(ι(x)) = p + 4(ι(x)−p)/|ι(x)−p|² = p + (x−p); the derivative of v ↦ 4v/|v|² is (4/|v|²)(I − 2v̂v̂^T).
(ii) With u = x−p, w = y−p: |u/|u|² − w/|w|²|² = (|w|² − 2u·w + |u|²)/(|u|²|w|²) = |u−w|²/(|u|²|w|²).
(iii) For y ∈ S∖{p}: ι(y)·p = 1 + 4(y·p − 1)/|y−p|² = 1 − 2 = −1, because y·p − 1 = −|y−p|²/2; so ι(y)·x0 = 1, ι(y) ∈ L. For
z ∈ L: |ι(z)|² = 1 + (8p·(z−p) + 16)/|z−p|² = 1 + 8(p·z + 1)/|z−p|² = 1 because p·z = −1; so ι(L) ⊂ S∖{p}; ι is an involution,
hence a bijection S∖{p} → L. |z−p|² = |(z−x0) + 2x0|² = |z−x0|² + 4 as z−x0 ⊥ x0.
(iv) From (i) and (iii); the area formula. (v) |y−p|² + |y−x0|² = 2|y|² + 2 − 2y·(p+x0) = 4; the rest is (ii) with ι(x0) = x0,
|x0−p| = 2, and |z−p| ≥ 2. ∎

**Lemma 2.2 (decomposition on S).** Let s > 1 and μ a finite positive measure on S with growth β > s (e.g. μ ∈ 𝒮). For y ∈ S,
y·R^sμ(y) = −U_μ(y)/2. Hence R^sμ(y) = T_μ(y) − (U_μ(y)/2)y with T_μ(y) ∈ T_yS := {v ∈ V : v·y = 0},
|R^sμ(y)|² = |T_μ(y)|² + U_μ(y)²/4, and T_μ(y) = (s−1)^{−1}·(tangential gradient of U_μ|_S at y).
*Proof.* For w, y ∈ S, (w−y)·y = w·y − 1 = −|w−y|²/2; integrate against |w−y|^{−s−1}dμ(w). R^sμ(y) ∈ V because μ lives in V.
The last formula is the projection of ∇U_μ(y) = (s−1)R^sμ(y) (Lemma 1.1(c)) onto T_yS. ∎

In particular U_μ > 0 everywhere, so |R^sμ| ≥ U_μ/2 > 0 on S; and if U_σ := U_σ(y) (constant on S by rotation invariance) and
A_σ := U_σ/2, then T_σ ≡ 0 (tangential gradient of a constant), i.e. **R^sσ(y) = −A_σ y on S**.

**Definition 2.3 (transfer).** For μ ∈ 𝒮 (or μ = fσ with f ≥ 0 bounded Borel) and p ∈ S let ν = ν_{μ,p} be the measure on L with
∫h dν = ∫_{S∖{p}} h(ι y)|ι(y)−p|^{s−1}dμ(y) = 4^{s−1}∫_{S∖{p}} h(ι y)|y−p|^{1−s}dμ(y)   (h ≥ 0 Borel on L),
i.e. ν = |z−p|^{s−1}·ι_#(μ|_{S∖{p}}).

**Lemma 2.4 (properties of the transfer).** Let s > 1, μ = fσ ∈ 𝒮, ν = ν_{μ,p}.
(a) ν = g dH^m|_L with g(z) = 4^m f(ι z)|z−p|^{s−1−2m}, continuous, 0 ≤ g ≤ 2^{s−1}‖f‖_∞; hence ν(B(x,r)) ≤ 2^{s−1}‖f‖_∞ω_m r^m
    for all x ∈ ℝ^d, r > 0 (growth β = m > s, both as a measure on ℝ^d and on L ≅ ℝ^m).
(b) ν(L) = 4^{s−1}U_μ(p) < ∞; ν ≠ 0; supp ν = ι(supp μ ∖ {p}) (closure in L). The support may be unbounded (if p ∈ supp μ).
(c) For Borel A ⊂ S∖{p}: μ(A) = ∫_{ι(A)}|z−p|^{1−s}dν(z) ≤ 2^{1−s}ν(ι(A)).
(d) Conversely, if ν = g dH^m|_L with g ≥ 0 continuous, compactly supported in L and ≢ 0, then μ := ι_#(|z−p|^{1−s}ν) belongs to
    𝒮, its density vanishes near p, and ν_{μ,p} = ν.
*Proof.* (a) Change variables y = ι(z) with dσ(y) = λ(z)^m dH^m(z) (Lemma 2.1(iv)): ∫h dν = ∫_L h(z)|z−p|^{s−1}f(ι z)4^m|z−p|^{−2m}dH^m(z).
g ≤ 4^m 2^{s−1−2m}‖f‖_∞ because s−1−2m < 0 and |z−p| ≥ 2. B(x,r)∩L is an m-disc of radius ≤ r.
(b) Take h ≡ 1; U_μ(p) < ∞ by Lemma 1.1(c); μ(S∖{p}) = μ(S) > 0. {g > 0} = ι({f > 0}∖{p}) and ι: L → S∖{p} is a homeomorphism;
the closure in S∖{p} of the open set {f > 0}∖{p} is supp μ ∖ {p}.
(c) Take h = 1_{ι(A)}|z−p|^{1−s}; then use |z−p| ≥ 2 and 1−s < 0.
(d) By the same change of variables μ = f̃σ with f̃(y) = g(ι y)|ι(y)−p|^{1−s}λ(ι y)^{−m} on S∖{p}, f̃(p) = 0; ι(supp g) is a compact
subset of S∖{p}, so f̃ is continuous on S, ≥ 0, ≢ 0. Then ∫h dν_{μ,p} = ∫_L h(z)|z−p|^{s−1}|z−p|^{1−s}dν(z). ∎

**Lemma 2.5 (inversion identities).** Let s > 1, μ ∈ 𝒮 (or μ as in 2.4(d)), p ∈ S, ν = ν_{μ,p}. For every x' ∈ ℝ^d∖{p}:
- (U)  U_μ(ι x') = 4^{1−s}|x'−p|^{s−1}U_ν(x');
- (★)  (I − 2nn^T) R^sμ(ι x') = 4^{−s}|x'−p|^{s+1}[ R^sν(x') + |x'−p|^{−2}(x'−p)U_ν(x') ],  n = (x'−p)/|x'−p|;
- (★') for every x ∈ ℝ^d∖{p}: |R^sμ(x)| ≤ 4|x−p|^{−s−1}|R^sν(ι x)| + |x−p|^{−s}U_ν(ι x).
For z ∈ L put y = ι(z) ∈ S∖{p}, F_ν(z) := R^sν(z) (∈ Π, since ν lives on L), Q_z := (I−2nn^T)|_{T_yS} : T_yS → Π (an isometry
onto, Lemma 2.1(iv)). Then
- (T)  F_ν(z) = 4^s|z−p|^{−1−s}[ Q_z T_μ(y) − (1/4)U_μ(y)(z−x0) ];
- (T') |F_ν(z)| ≤ 2^{s−1}(1 + |z−x0|²/4)^{−s/2}|R^sμ(ι z)|, and F_ν(x0) = 2^{s−1}Q_{x0}T_μ(x0), so |T_μ(x0)| = 2^{1−s}|F_ν(x0)|.

*Proof.* (U): by Lemma 2.1(i),(ii), |x'−ι y| = |ι(ι x') − ι(y)| = 4|ι x' − y|/(|ι x' − p||y−p|), |ι(y)−p| = 4/|y−p| and
|ι x' − p| = 4/|x'−p|. Hence |x'−ι y|^{1−s}|ι y − p|^{s−1} = |ι x' − y|^{1−s}|ι x' − p|^{s−1} = 4^{s−1}|x'−p|^{1−s}|ι x' − y|^{1−s}.
Integrate in dμ(y) over S∖{p} (μ({p}) = 0): U_ν(x') = 4^{s−1}|x'−p|^{1−s}U_μ(ι x').
(★): both sides of (U) are C¹ in x' ∈ ℝ^d∖{p} (Lemma 1.1(c) for μ and ν; ι smooth). The gradient of the left side is
Dι(x')^T∇U_μ(ι x') = (s−1)(4/|x'−p|²)(I−2nn^T)R^sμ(ι x'); that of the right side is
4^{1−s}(s−1)[ |x'−p|^{s−3}(x'−p)U_ν(x') + |x'−p|^{s−1}R^sν(x') ]. Divide by (s−1)·4|x'−p|^{−2}.
(★'): take norms in (★) (I−2nn^T is orthogonal), put x' = ι x and |x'−p| = 4/|x−p|.
(T): restrict (U) to L. For v ∈ Π, the derivative of z ↦ U_μ(ι z) along v is ∇U_μ(y)·Dι(z)v = (s−1)λ(z)[(I−2nn^T)R^sμ(y)]·v,
and (I−2nn^T)R^sμ(y) = Q_zT_μ(y) − (U_μ(y)/2)(I−2nn^T)y with (I−2nn^T)y ⊥ Π (Lemma 2.1(iv)); so the L-gradient is
(s−1)λ(z)Q_zT_μ(y). The L-gradient of the right side is 4^{1−s}(s−1)[|z−p|^{s−3}(z−x0)U_ν(z) + |z−p|^{s−1}F_ν(z)], since the
projection of z−p onto Π is z−x0 and the projection of R^sν(z) is R^sν(z) itself. Equate, solve for F_ν(z), and substitute
U_ν(z) = 4^{s−1}|z−p|^{1−s}U_μ(y) from (U).
(T'): with τ = |z−x0|/2, |z−p| = 2(1+τ²)^{1/2} and 4^s|z−p|^{−1−s} = 2^{s−1}(1+τ²)^{−(1+s)/2}; by Cauchy–Schwarz
|T_μ| + τU_μ/2 ≤ (1+τ²)^{1/2}(|T_μ|² + U_μ²/4)^{1/2} = (1+τ²)^{1/2}|R^sμ(y)| (Lemma 2.2). At z = x0, τ = 0. ∎

The identities (U), (★), (T) were checked numerically to relative error ≤ 7·10^{−14} for discrete measures on S^m ⊂ ℝ^d,
(m,d,s) ∈ {(2,3,1.3),(2,3,1.7),(2,4,1.5),(3,4,2.0),(3,5,2.6),(4,6,1.4),(3,4,1.2)} (`code_blind_A/check_inversion.py`, `.txt`);
the algebra in them does not use m−1 ≤ s, only s > 1.

## 3. B3 — the maximum principle on the sphere itself

**Theorem 3.1 (B3, with √2 in place of √3).** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m, s > 1, μ ∈ 𝒮(m,d), Λ = Λ(μ). Then
(a) sup_S U_μ = sup_{supp μ}U_μ ≤ 2Λ;  (b) sup_S|T_μ| ≤ Λ;  (c) sup_S|R^sμ| ≤ √2·Λ ≤ √3·Λ.

*Proof.* On supp μ, U_μ/2 = |y·R^sμ(y)| ≤ |R^sμ(y)| ≤ Λ (Lemma 2.2), so sup_{supp μ}U_μ ≤ 2Λ.
(a) U_μ|_S is continuous on the compact S; suppose its maximum is attained at x0 ∈ S with U_μ(x0) > sup_{supp μ}U_μ (so
x0 ∉ supp μ). Take p = −x0 and ν = ν_{μ,p}. For z ∈ L, by (U), U_ν(z) = 4^{s−1}|z−p|^{1−s}U_μ(ι z), and |z−p| ≥ 2 = |x0−p|,
1−s < 0. Hence U_ν(z) ≤ 4^{s−1}2^{1−s}U_μ(x0) = U_ν(x0) for all z ∈ L, and for z ∈ supp ν (so ι z ∈ supp μ, Lemma 2.4(b))
U_ν(z) ≤ 2^{s−1}sup_{supp μ}U_μ < U_ν(x0). Thus sup_{supp ν}U_ν < sup_L U_ν, contradicting Lemma 1.3 applied on L ≅ ℝ^m
(hypotheses: m ≥ 2, m−1 ≤ s < m, s > 1, ν ≠ 0 finite with growth m > s — Lemma 2.4(a),(b)).
(b) Let x0 ∈ S, p = −x0, ν = ν_{μ,p}. By Theorem 1.4 on L ≅ ℝ^m (same hypotheses), sup_L|F_ν| = sup_{supp ν}|F_ν|, and by (T')
|F_ν(z)| ≤ 2^{s−1}|R^sμ(ι z)| ≤ 2^{s−1}Λ for z ∈ supp ν. So |T_μ(x0)| = 2^{1−s}|F_ν(x0)| ≤ Λ.
(c) |R^sμ|² = |T_μ|² + U_μ²/4 ≤ Λ² + Λ² on S. ∎

(The potential half (a) is BDS 2014 Theorem 5 with BDS exponent s−1; see L2. The proof above is the same Kelvin-transform idea,
with the planar Frostman principle Lemma 1.3 in place of Landkof's domination principle.)

## 4. B1 — the maximum principle on round spheres, with constant O((m−s)^{−1})

**Theorem 4.1 (B1).** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m, s > 1, μ ∈ 𝒮(m,d), Λ = Λ(μ). Then
(i) 0 < Λ < ∞;
(ii) μ(S) ≤ 2^sΛ and θ_μ ≤ 2^{2s+1/2}ρ_m(s)·Λ;
(iii) sup_{ℝ^d}|R^sμ| ≤ (2^{s+1}ρ_m(s) + 2^s)·Λ. Hence C_sph(m,d,s) ≤ 2^{s+1}ρ_m(s) + 2^s ≤ 3·2^sρ_m(s) = O((m−s)^{−1}) by [ρ].

*Proof.* (i) Λ < ∞ by Lemma 1.1(b); Λ > 0 because supp μ ≠ ∅ and |R^sμ| ≥ U_μ/2 > 0 on S (Lemma 2.2).
(ii) For y ∈ supp μ, 2Λ ≥ U_μ(y) ≥ 2^{1−s}μ(S) (|y−w| ≤ 2 on S). For the density bound fix ξ ∈ S, take p = −ξ (so x0 = ξ) and
ν = ν_{μ,p}. By Theorem 1.4 and (T') (as in 3.1(b)), L_ν := sup_L|F_ν| ≤ 2^{s−1}Λ. Let 0 < r ≤ √2. For y ∈ S∩B(ξ,r),
Lemma 2.1(v) gives |y−p|² = 4 − |y−ξ|² > 2 and |ι(y) − ξ| = 2|y−ξ|/|y−p| < √2·r; also p ∉ B(ξ,r). By Lemma 2.4(c) and
Theorem 1.5 on L ≅ ℝ^m:
  μ(B(ξ,r)) ≤ 2^{1−s}ν(B̄_L(ξ,√2 r)) ≤ 2^{1−s}·2^{(s+1)/2}ρ_m(s)L_ν(√2 r)^s ≤ 2^{s+1/2}ρ_m(s)Λ r^s.
For r > √2, μ(B(ξ,r)) ≤ μ(S) ≤ 2^sΛ ≤ 2^{s/2}Λ r^s ≤ 2^{s+1/2}ρ_m(s)Λr^s (ρ_m > 1). For arbitrary x ∈ ℝ^d: if
B(x,r)∩S ∋ ξ then B(x,r) ⊂ B(ξ,2r), so μ(B(x,r)) ≤ 2^{s+1/2}ρ_m(s)Λ(2r)^s. Hence θ_μ ≤ 2^{2s+1/2}ρ_m(s)Λ.
(iii) Let x ∈ ℝ^d. Choose p ∈ S with |x−p| = max_{q∈S}|x−q|; writing x = x_V + x_⊥ (x_V ∈ V), this maximum is
((|x_V|+1)² + |x_⊥|²)^{1/2} ≥ 1, so x ≠ p. Let ν = ν_{μ,p}, x' = ι(x). By (★'),
  |R^sμ(x)| ≤ 4|x−p|^{−s−1}|R^sν(x')| + |x−p|^{−s}U_ν(x').
- |R^sν(x')| ≤ ρ_m(s)·sup_L|F_ν| ≤ ρ_m(s)2^{s−1}Λ: for x' ∉ L this is (E2) (m ≥ 2, s ≥ 1; after a rigid motion L = ℝ^m×{0});
  for x' ∈ L it is Theorem 1.4 + (T') directly (ρ_m > 1).
- U_ν(x') ≤ sup_L U_ν by (E0), and for z ∈ L, U_ν(z) = 4^{s−1}|z−p|^{1−s}U_μ(ι z) ≤ 2^{s−1}sup_S U_μ ≤ 2^sΛ by Theorem 3.1(a).
So |R^sμ(x)| ≤ (2^{s+1}ρ_m(s)|x−p|^{−s−1} + 2^s|x−p|^{−s})Λ ≤ (2^{s+1}ρ_m(s) + 2^s)Λ. ∎

Remarks. (1) Points far from S are handled by |x−p| large; the bound is uniform in d. (2) Only (★') at one well-chosen centre
is needed off S; on S, Theorem 3.1 gives the better √2. (3) Numerically (Section 8) the off-sphere ratio stays ≤ 2.27 for
s ≤ 1.95 in all tested densities, far below 2^{s+1}ρ_2(s) + 2^s (163.7 at s = 1.95); we do not chase constants.

Log:
- 2026-12-21 01:38 PT — Sections 2–4 appended (inversion identities with proofs; B3 with √2; B1 with C_sph ≤ 2^{s+1}ρ_m(s)+2^s);
  Sections 5–7 (B2, B7, B6) appended right after.

## 5. B2 — transfer from absolutely continuous measures

**Theorem 5.1 (B2).** (a) For m ≥ 2, d ≥ m+1, 0 < s < m: C_sph(m,d,s) ≤ C*(d,s). (b) C_sph(m,d,s) < ∞ for 0 < s < 1, and for
m−1 ≤ s < m with s > 1. (c) C_sph(2,3,s) < ∞ for every 0 < s < 2.

*Proof.* First, Λ(μ) > 0 for every μ ∈ 𝒮 and every 0 < s < m: the computation of Lemma 2.2 gives y·R^sμ(y) = −U_μ(y)/2 with
U_μ(y) = ∫|y−w|^{1−s}dμ(w) > 0 (absolutely convergent by Lemma 1.1(a)); so ratios are well defined.
(a) Let μ ∈ 𝒮(m,d). It is a nonzero finite positive Borel measure with compact support and μ(B(x,r)) ≤ c_m‖f‖_∞r^m with
β = m ∈ (s,d] (s < m ≤ d−1). These are exactly the hypotheses of [Th]. So μ_δ = μ*φ_δ ∈ 𝒜_d (continuous density, compact
support, ≢ 0 — admissible both for C*(d,s) and for EN18 Thm 2.3), sup|R^sμ_δ| → sup|R^sμ| and
limsup_δ sup_{supp μ_δ}|R^sμ_δ| ≤ Λ(μ). If C*(d,s) < ∞, then sup|R^sμ_δ| ≤ C*(d,s)·sup_{supp μ_δ}|R^sμ_δ| for each δ, and
δ → 0 gives sup|R^sμ| ≤ C*(d,s)Λ(μ). (This is the transfer asked for in the brief; it uses only that β = m > s.)
(b) For 0 < s < 1 and d ≥ 3: [EN] (hypotheses: non-negative measure in ℝ^d with continuous density and compact support,
0 < s < 1) gives C*(d,s) < ∞, so C_sph(m,d,s) < ∞ by (a). For m−1 ≤ s < m, s > 1: Theorem 4.1.
(c) (m,d) = (2,3): 0 < s < 1 by (b); s = 1 by [D], whose hypotheses (round sphere in ℝ³, f ≥ 0 continuous, f ≢ 0) are
exactly μ ∈ 𝒮(2,3), giving C_sph(2,3,1) ≤ 19.2; 1 < s < 2 by Theorem 4.1 (m−1 = 1 ≤ s < 2 = m). ∎

## 6. B7 — reduction to the flat problem in ℝ^m

**Theorem 6.1 (B7).** Let m ≥ 2, 1 < s < m, d > m (this contains B7's range m ≥ 3, 1 < s < m−1), and assume
C* := C*(m,s) < ∞. Then for every μ ∈ 𝒮(m,d), with Λ = Λ(μ) and ρ = ρ_m(s):
(a) for every p ∈ S and ν = ν_{μ,p}: sup_L|F_ν| ≤ C*·sup_{supp ν}|F_ν| ≤ 2^{s−1}C*Λ;
(b) sup_S|T_μ| ≤ C*Λ;  (c) θ_μ ≤ 2^{2s+1/2}ρC*Λ;  (d) sup_S U_μ ≤ K_UΛ with K_U = 2^s + s·2^{2s+1/2}ρC*;
(e) sup_{ℝ^d}|R^sμ| ≤ (2^{s+1}ρC* + 2^{s−1}K_U)Λ. Hence C_sph(m,d,s) < ∞.

*Proof.* (a) Truncation (ν may have unbounded support). The density g of ν is continuous with g(z) ≤ 4^m‖f‖_∞|z−p|^{s−1−2m} → 0
at infinity (Lemma 2.4(a)). Let χ_R(z) = min{1, (R+1−|z−x0|)_+} and ν_R = χ_Rν: its density χ_Rg is continuous, ≥ 0, compactly
supported in L, and ≢ 0 for large R (ν ≠ 0); identifying L with ℝ^m by an isometry, ν_R is admissible for C*(m,s), so
sup_L|F_{ν_R}| ≤ C*·sup_{supp ν_R}|F_{ν_R}|, and supp ν_R ⊂ supp ν. Moreover, for every z ∈ L,
|F_{ν_R}(z) − F_ν(z)| ≤ ∫_{|w−x0|>R}|w−z|^{−s}g(w)dH^m(w) ≤ γ_R∫_{|u|<1}|u|^{−s}du + ν(L∖B(x0,R)) =: τ_R → 0,
with γ_R = sup_{|w−x0|>R}g(w) → 0 and ν finite. Hence sup_L|F_ν| ≤ τ_R + C*(sup_{supp ν}|F_ν| + τ_R) for all large R; let
R → ∞. The second inequality is (T') on supp ν (ι(supp ν) ⊂ supp μ).
(b) (T') at z = x0 with p = −x0: |T_μ(x0)| = 2^{1−s}|F_ν(x0)| ≤ C*Λ.
(c) As in Theorem 4.1(ii), with Theorem 1.5 (valid for all 0 < s < m) and L_ν ≤ 2^{s−1}C*Λ: μ(B(ξ,r)) ≤ 2^{s+1/2}ρC*Λr^s for
ξ ∈ S, 0 < r ≤ √2; for r > √2, μ(B(ξ,r)) ≤ μ(S) ≤ 2^sΛ ≤ 2^{s/2}Λr^s (μ(S) ≤ 2^sΛ uses only Lemma 2.2); C* ≥ 1, ρ > 1; then
B(x,r) ⊂ B(ξ,2r).
(d) For y ∈ S, U_μ(y) ≤ ∫_{B(y,1)}|y−w|^{1−s}dμ(w) + μ(S) ≤ sθ_μ + 2^sΛ (layer cake, as in the paper's Lemma "kernel"(c): for
s > 1, ∫_{B(y,t)}|y−w|^{1−s}dμ ≤ t^{1−s}μ(B(y,t)) + ∫_{t^{1−s}}^∞ μ(B(y,λ^{−1/(s−1)}))dλ ≤ θ_μ t + (s−1)θ_μ t).
(e) As in Theorem 4.1(iii) with p ∈ S farthest from x: (E2) (m ≥ 2, s ≥ 1) and (a) give |R^sν(x')| ≤ ρ·2^{s−1}C*Λ;
(E0) and (U) give U_ν(x') ≤ sup_L U_ν ≤ 2^{s−1}sup_S U_μ ≤ 2^{s−1}K_UΛ; then (★') with |x−p| ≥ 1. ∎

Remark. For m−1 ≤ s < m the paper's in-plane maximum principle gives C*(m,s) = 1, and Theorem 6.1 then reproves B1 except
for the potential half of B3, which Theorem 6.1 replaces by the cruder (d).

## 7. B6 — sharpness of the order, inside the sphere class

**Theorem 7.1 (B6).** For m ≥ 2, d ≥ m+1 and 1 < s < m: C_sph(m,d,s) ≥ (1 + ρ_m(s)²)^{1/2}. With Theorem 4.1, for m−1 ≤ s < m,
s > 1: (1+ρ_m(s)²)^{1/2} ≤ C_sph(m,d,s) ≤ 2^{s+1}ρ_m(s) + 2^s, so C_sph(m,d,s) ≍ ρ_m(s) ≍ (m−s)^{−1} as s ↑ m ([ρ]).

The paper's Theorem C puts the flat log-truncated profile on the tangent plane at the pole of a uniformly charged sphere; that
measure is not in 𝒮. Here the profile is **inverted onto the sphere** by ι, which keeps it in 𝒮 and, by Lemma 2.5, changes its
fields on S only by the factor 2^{1−s}(1+o(1)) near the pole.

*Construction.* p := −e_N, x0 := e_N, ι, L = x0 + Π with Π = ℝ^m×{0} ⊂ V = ℝ^{m+1}. Let ρ = ρ_m(s), c_F, N_0 = ρc_F, f_ε, μ_ε, η
be as in [H], [Tr], [Sh] (all in V ≅ ℝ^{m+1}), and A := U_σ/2 > 0, so R^sσ = −Ay on S (Section 2). For 0 < ε < 1/4 let
r0 = εe^{−1/ε}, Φ(y) = x0 + r0(y,0) for y ∈ ℝ^m, and ν_ε := r0^sΦ_#μ_ε: a measure on L with continuous density
r0^{s−m}f_ε((z−x0)/r0), ≢ 0, supported in L∩B̄(x0, r0e^{1/ε}) = L∩B̄(x0,ε). Since K(r0w) = r0^{−s}K(w),
R^sν_ε(x0 + r0ξ) = R^sμ_ε(ξ) and U_{ν_ε}(x0 + r0ξ) = r0U_{μ_ε}(ξ) for ξ ∈ V. Let κ_ε := ι_#(|z−p|^{1−s}ν_ε). By Lemma 2.4(d),
κ_ε ∈ 𝒮 and ν_{κ_ε,p} = ν_ε, so Lemma 2.5 applies to the pair (κ_ε, ν_ε); supp κ_ε = ι(supp ν_ε) ⊂ S∩B̄(x0,ε) by Lemma 2.1(v).
Fix b > 0 (chosen at the end) and put μ^ε := σ + bκ_ε ∈ 𝒮. Its density is ≥ 1, so supp μ^ε = S and Λ(μ^ε) = sup_S|R^sμ^ε|.

*Step 1: a_ε := sup_S U_{κ_ε} → 0, and κ_ε(S) → 0.* κ_ε(S) = ∫|z−p|^{1−s}dν_ε ≤ 2^{1−s}r0^s∫f_ε ≤
2^{1−s}r0^s∫_{|y|≤e^{1/ε}}|y|^{s−m}dy = 2^{1−s}|S^{m−1}|ε^s/s. On L: f_ε ≤ |y|^{s−m}1_{|y|≤e^{1/ε}}, a symmetric decreasing
function, and the symmetric decreasing rearrangement of y ↦ |ξ'−y|^{1−s} is |y|^{1−s} (s > 1), so by the Hardy–Littlewood
rearrangement inequality (Lieb–Loss, *Analysis*, Thm 3.4; both functions ≥ 0 and vanish at infinity)
U_{μ_ε}(ξ',0) ≤ ∫_{|y|≤e^{1/ε}}|y|^{s−m}|y|^{1−s}dy = |S^{m−1}|e^{1/ε}; hence sup_L U_{ν_ε} ≤ |S^{m−1}|r0e^{1/ε} = |S^{m−1}|ε.
Let y ∈ S∖{p}, z = ι(y) ∈ L. If |z−x0| ≤ 2 then |z−p| ≤ √8 and, by (U) at x' = z, U_{κ_ε}(y) = 4^{1−s}|z−p|^{s−1}U_{ν_ε}(z)
≤ 2^{(1−s)/2}|S^{m−1}|ε. If |z−x0| > 2, or y = p, then |y−x0| ≥ √2 (Lemma 2.1(v); u ↦ 2u/(u²+4)^{1/2} is increasing and equals
√2 at u = 2), so dist(y, supp κ_ε) ≥ √2 − 1/4 > 1 and U_{κ_ε}(y) ≤ κ_ε(S), |R^sκ_ε(y)| ≤ κ_ε(S).

*Step 2: sup_S|T_{κ_ε}| ≤ 2^{1−s}c_F + β_ε with β_ε → 0.* In the far region of Step 1, |T_{κ_ε}| ≤ |R^sκ_ε| ≤ κ_ε(S). If
|z−x0| ≤ 2, (T) gives Q_zT_{κ_ε}(y) = 4^{−s}|z−p|^{1+s}F_{ν_ε}(z) + (1/4)U_{κ_ε}(y)(z−x0), so
|T_{κ_ε}(y)| ≤ 4^{−s}|z−p|^{1+s}|F_{ν_ε}(z)| + a_ε/2. By scaling, F_{ν_ε}(x0 + r0(ξ',0)) = F_ε(ξ') (the in-plane field of μ_ε),
and by [Tr] and [H](c) (|H| = c_F on the plane), |F_{ν_ε}(z)| ≤ c_F·g(ε log(|z−x0|/r0)) + η(ε) (and F_{ν_ε}(x0) = 0). If
|z−x0| ≥ ε then ε log(|z−x0|/r0) ≥ 1 and g = 0. Hence: for |z−x0| < ε, |T_{κ_ε}(y)| ≤ 2^{1−s}(1+ε²/4)^{(1+s)/2}(c_F + η(ε)) + a_ε/2;
for ε ≤ |z−x0| ≤ 2, |T_{κ_ε}(y)| ≤ 4^{−s}8^{(1+s)/2}η(ε) + a_ε/2.

*Step 3: upper bound for Λ(μ^ε).* On S, by Lemma 2.2 for σ and for κ_ε, R^sμ^ε(y) = bT_{κ_ε}(y) − (A + bU_{κ_ε}(y)/2)y with
T_{κ_ε}(y) ⊥ y, so Λ(μ^ε)² ≤ b²(2^{1−s}c_F + β_ε)² + (A + ba_ε/2)².

*Step 4: lower bound at an exterior point.* Let x'_ε := x0 − r0e_N ∈ V∖L and x_ε := ι(x'_ε) = p + 4(2−r0)^{−1}e_N
= ((2+r0)/(2−r0))e_N, a point outside S with x_ε → x0. Apply (★) to (κ_ε, ν_ε) at x'_ε, where n = e_N and |x'_ε − p| = 2−r0, and
take the e_N-component: −e_N·R^sκ_ε(x_ε) = 4^{−s}(2−r0)^{s+1}[e_N·R^sν_ε(x'_ε) + (2−r0)^{−1}U_{ν_ε}(x'_ε)]. By scaling,
R^sν_ε(x'_ε) = R^sμ_ε(−e_N), and by [Tr] (g(0) = 1) |R^sμ_ε(−e_N) − H(−e_N)| ≤ η(ε). The reflection J: x_N ↦ −x_N fixes the
plane and K(Jw) = JK(w), so H(Jx) = JH(x) and, by [H](d), H(−e_N) = +N_0e_N. With U_{ν_ε} ≥ 0:
−e_N·R^sκ_ε(x_ε) ≥ 4^{−s}(2−r0)^{s+1}(N_0 − η(ε)). Also −e_N·R^sσ(x_ε) → −e_N·R^sσ(x0) = A (R^sσ is continuous, Lemma 1.1(b)).
So |R^sμ^ε(x_ε)| ≥ −e_N·R^sμ^ε(x_ε) ≥ A + b2^{1−s}N_0 − o(1).

*Step 5.* With B := b2^{1−s}c_F and N_0 = ρc_F, Steps 3–4 give
C_sph(m,d,s) ≥ |R^sμ^ε(x_ε)|/Λ(μ^ε) → (A + ρB)/(A² + B²)^{1/2} as ε → 0. Choose b so that B = ρA: the limit is (1+ρ²)^{1/2}. ∎

Remarks. (1) Outside is the right side: at the corresponding interior point the profile's field points away from the centre
and cancels against σ. (2) The fields of σ and κ_ε on S are orthogonal except for the normal parts, which have the same sign
(both −y): this is why Step 3 has no cross term and why the inverted profile cannot raise Λ by more than o(1) through U_{κ_ε}.
(3) The construction uses s > 1 only through Lemma 2.5 (C¹ potentials); it does not need m−1 ≤ s.

## 8. Numerics (evidence only; `code_blind_A/`, 1 core each, `nice -n 10`)

8.1 `check_inversion.py` → `check_inversion.txt`: random atomic measures on S^m ⊂ ℝ^d, random p ∈ S and random x'. Max relative
errors of the identities (on-plane property of ι, (U), (★), (T) with the normal component) are ≤ 6.6·10^{−14} for all
(m,d,s) listed in Section 2. (Atoms do not have growth β > s, but (U), (★), (T) are pointwise algebraic identities away from
the atoms, so this checks the algebra.)

8.2 `sphere_tests.py` → `sphere_tests.txt` (s = 1.2, 1.5) and `sphere_tests_b.txt` (s = 1.8, 1.95): m = 2, d = 3, μ = fσ with
f ∈ {one cap of angular radius 0.5; two caps with weights 1 and 6; a ring 0.6 ≤ θ ≤ 0.9; a near-hemisphere cap; 6 random caps},
caps of profile (1−(θ/a)²)_+^4. Fields and potentials by geodesic polar quadrature about each target point (graded Gauss panels
plus a singular substitution ψ = h v^{2/(2−s)} in the first panel; 256 nodes in angle; the distance |y−x| is computed without
cancellation). Targets: 1500 Fibonacci points on S, and 300 points on each of the spheres of radius 1±δ,
δ ∈ {0.02,0.05,0.1,0.2,0.35,0.6} and 1+δ, δ ∈ {1,2}.

| s | max_S \|R\| / Λ | max_S \|T\| / Λ | max_S U / max_supp U | off-S max / Λ | normal-component error | 2^{s+1}ρ_2(s)+2^s |
|---|---|---|---|---|---|---|
| 1.20 | 1.0000 (all 5) | 0.877–0.997 | 1.00000 (all 5) | 1.04–1.25 | ≤ 6·10^{−13} | 10.75 |
| 1.50 | 1.0000 (all 5) | 0.884–0.998 | 1.00000 (all 5) | 1.06–1.47 | ≤ 6·10^{−13} | 17.66 |
| 1.80 | 1.0000 (all 5) | 0.890–0.998 | 1.00000 (all 5) | 1.05–1.85 | ≤ 5·10^{−9} | 42.91 |
| 1.95 | 1.0000 (all 5) | 0.892–0.999 | 1.00000 (all 5) | 1.01–2.26 | ≤ 4·10^{−8} | 163.71 |

"Normal-component error" is max_S|y·R^sμ(y) + U_μ(y)/2| / max U_μ (Lemma 2.2), a quadrature-accuracy check; the |R| values were
stable to about 10^{−6} under grid refinement at s = 1.8. Consistent with Theorem 3.1 (a), (b) (max_S|T| ≤ Λ, max of U on S
attained on the support) and with Theorem 4.1. The largest off-sphere ratio comes from the near-hemisphere cap and grows slowly
as s ↑ 2, consistent with (though not a test of) the order (m−s)^{−1}.
Observation, not proved: in every test max_S|R^sμ| = Λ to four digits (on the sampled points), i.e. B3 may hold with constant 1.

8.3 `b6_check.py` → `b6_check.txt`: a direct computation of the B6 measures μ^ε = σ + bκ_ε on S² ⊂ ℝ³ (Theorem 7.1, with the
same b, r0 = εe^{−1/ε}, and the exterior point x_ε). It does **not** use the identities (U), (★), (T): the density of κ_ε is
written in the polar angle θ, f̃(θ) = r0^{s−2}f_ε(2tan(θ/2)/r0)(2/cos(θ/2))^{1−s}cos(θ/2)^{−4}, the azimuthal integrals are
Gauss hypergeometric functions (checked against brute-force quadrature to 3·10^{−15}), and the polar integral uses graded
Gauss–Legendre panels (towards the pole, the kinks of f̃ and the target) with a singular substitution at the target; all
differences are formed from half-angle sines, so targets within 10^{−30} of nodes are safe. Λ is the maximum over ≥ 360 log-spaced
polar angles plus two rounds of local refinement (gain ≤ 4·10^{−5}). Checks: R^sσ = −Ay on S to ≤ 6·10^{−12}; the normal-component
identity on S to ≤ 5·10^{−16}; Gauss–Legendre order 12 and 24 agree to all printed digits.

| s | ρ_2(s) | (1+ρ²)^{1/2} | ratio at ε = 0.5 | 0.25 | 0.1 | 0.05 | 0.03 | 0.02 | 0.015 |
|---|---|---|---|---|---|---|---|---|---|
| 1.2 | 1.8395 | 2.0938 | 1.604 | 1.816 | 1.979 | 2.037 | 2.060 | 2.071 | 2.077 |
| 1.5 | 2.6221 | 2.8063 | 1.614 | 2.088 | 2.484 | 2.642 | 2.707 | 2.740 | 2.756 |
| 1.8 | 5.6615 | 5.7492 | 1.512 | 2.574 | 3.994 | 4.748 | 5.114 | 5.314 | 5.418 |

The two halves of the proof are visible separately: Λ(μ^ε)/A decreases to (1+ρ²)^{1/2} (s = 1.5: 3.200, 3.040, 2.891, 2.846,
2.829, 2.822, 2.818 → 2.806; Step 3) and |R^sμ^ε(x_ε)|/A increases to 1+ρ² (s = 1.5: 5.165, …, 7.766 → 7.875; Step 4). The
convergence in ε is slow, as for the planar profile; the ratio already exceeds the planar constant ρ_2(s) for s = 1.2 (from
ε = 0.1) and s = 1.5 (from ε = 0.05), i.e. inside the sphere class the planar bound ρ_m(s) is beaten, as B6 asserts.

## 9. Verdicts, comparison, weakest points

Comparison with the constructor's written proof: not possible under this brief (every other file in `targets/riesz-sphere/` is
forbidden reading); left to the coordinator. All proofs above are my own, from the statements in the brief, the verified paper
(as imported in 0.2) and the literature in L1–L3.

| Claim | Verdict | Where | Comment |
|---|---|---|---|
| B1 | **VALID** | Thm 4.1 | C_sph(m,d,s) ≤ 2^{s+1}ρ_m(s) + 2^s; θ_μ ≤ 2^{2s+1/2}ρ_m(s)Λ; μ(S) ≤ 2^sΛ. |
| B2 | **VALID** | Thm 5.1 | C_sph ≤ C*(d,s) for all 0<s<m by [Th]; then [EN] for 0<s<1, [D] for s = 1 in ℝ³, B1 for s>1. |
| B3 | **VALID** | Thm 3.1 | Even sup_S \|R^sμ\| ≤ √2·Λ. The potential half is known (BDS 2014 Thm 5, exponent s−1). |
| B4 | **VALID** | Thm 1.4 | Paper's proof plus Lemmas 1.1–1.2 (decay at infinity and Fubini without compact support). |
| B5 | **VALID** | Thm 1.5 | c(m,s) = 2^{(s+1)/2}ρ_m(s); holds for all m ≥ 1, 0<s<m. |
| B6 | **VALID** | Thm 7.1 | Full (1+ρ_m(s)²)^{1/2} inside 𝒮, via the profile inverted onto the sphere; with B1, C_sph ≍ (m−s)^{−1}. |
| B7 | **VALID** | Thm 6.1 | Truncation of the (possibly unboundedly supported) transferred measure; works for all 1<s<m, m ≥ 2. |

Literature (Section L): the potential half of B3 is BDS 2014 Theorem 5; B1 and the field half of B3 appear new as far as we can
tell (no result on vector Riesz transforms of measures on spheres found beyond the sheet's item (D) at s = 1).

Weakest points of my own proofs (in decreasing order of concern):
1. **B6 imports** [H], [Tr] (η(ε) → 0) and [Sh](a) (c_F = N_0/ρ_m(s)) from the verified paper's Section 4 (the ingredients of its
   Theorem C), plus the Hardy–Littlewood rearrangement inequality for sup U_{ν_ε} ≤ |S^{m−1}|ε. The ε → 0 bookkeeping (near region
   |z−x0| < ε, middle region ε ≤ |z−x0| ≤ 2, far region |y−x0| ≥ √2, the exterior point x_ε) is mine and checked by hand; a direct
   computation that does not use the inversion identities (8.3) shows both halves converging to the predicted limits, but slowly
   (at s = 1.8 the ratio is 5.42 at ε = 0.015 against the limit 5.75), so the numerics confirm the trend, not the limit itself.
2. **B2** for 0<s<1 is exactly as strong as EN18 Theorem 2.3 (used as a black box, hypotheses checked), and at s = 1 rests on
   Theorem D of the verified paper.
3. **Unbounded supports.** When p ∈ supp μ the transferred ν has unbounded support and density ~ |z|^{s−1−2m}; B4, (E0)–(E2) and
   B7 were re-proved for finite measures with growth (decay of R^sν at infinity from finiteness; Fubini via
   sup_w∫P_t|v|^j|w−v|^{−s}dv < ∞; truncation in B7). These are the places where the paper's compact-support proofs had to change.
4. **(★) by differentiation of (U).** Needs U_μ, U_ν ∈ C¹ with ∇U = (s−1)R^s (Lemma 1.1(c), via ν-null segments since β > 1);
   this is also why everything requires s > 1.
5. The endpoint s = m−1 (m ≥ 3) of Lemma 1.3 and Theorem 1.4 uses the harmonic strong maximum principle (standard).

Log:
- 2026-12-21 01:48 PT — Sections 8–9 appended (numerics incl. the direct B6 computation 8.3; verdicts; weakest points). Final.

**Final verdicts:** B1 VALID · B2 VALID · B3 VALID (with √2 in place of √3) · B4 VALID · B5 VALID · B6 VALID · B7 VALID.

