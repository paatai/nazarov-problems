Curated by Paata Ivanisvili

# Blind reconstruction A — target `bandlimited-variance-lebesgue` (N094), level 1

Role: blind reconstructor (protocol `targets/ROLES.md`), **level 1**: I received the hypotheses and the claimed conclusions only
(brief `blind_statements_A.md`). No constructor report, audit, code or other file of this target was read, so the comparison with the
written proof is left to the coordinator. Started 2026-12-21 11:49 PT.

## Verdicts

| Claim | Verdict | Main route |
|---|---|---|
| P1 | **VALID** | Q=(P+c)^{1/2}. Split the indicator 1_{[0,λ]}(Q) into a smoothed part, whose multiplier has Fourier transform supported in \|t\|<ε, and a remainder concentrated within O(1) of λ. Remainder: Cauchy–Schwarz on M and the sharp spectral cluster bound (Hörmander 1968). Smoothed part: finite propagation speed (own energy proof) puts it in d(x,y)<ε; a second use of finite propagation speed shows that outside B(x,r) it coincides with a multiplier of size O(log(2/r)(1+r\|τ−λ\|)^{−k}), so its L² mass outside B(x,r) is O(log²(2/r)λ^{m−1}/r); Cauchy–Schwarz on dyadic shells and a geometric sum give λ^{(m−1)/2}. No parametrix, no hypothesis on geodesics. |
| P2 | **VALID** | Hörmander 1968, Theorem 5.1 (5.3) (equivalently Theorem 1.1) for the order-2 operator P+c gives the diagonal with remainder O(T^{m−1}); then \|K̃_T\| ≤ \|K_T\|/min K_T(x,x) and P1. |
| P3 | **VALID** (given the first bound of item (9), which the claim takes as its hypothesis) | P2 inserted in the first bound of (9). For Ω: a.s. 0 is a regular value (Sard), and deterministically 0 ≤ N−Ω+1 ≤ b_1(M;ℚ) (own proof), so Var Ω ≤ 2 Var N + 2b_1². |
| P4 | **VALID** | Own proof: the kernel is c_n P_n^{(m/2,m/2−1)}(x·y) (derived by orthogonality), c_n ≍ n^{m/2}; Darboux's formula (DLMF 18.15.4_5; DLMF gives Szegő's Theorem 8.21.8 as its proof, not read by me) on [π/4,3π/4] gives ∫\|K_T\| ≥ c n^{(m−1)/2}. Also an exact citation: Kushpel, arXiv:1505.00190, Theorem 1 (sharp asymptotics, S^d, d ≥ 2). |
| P5 | **P3 part confirmed; P1 part only partly confirmed** | P3: no published bound o(T^{2m}) with a rate for Var N(f_T) on a general closed manifold found (searches below). P1: bounds of order λ^{(m−1)/2} are verified in print only for special manifolds (Kushpel, Theorem 1: compact rank-one symmetric spaces; Gronwall 1914 for S², as cited there; Giulini–Travaglini 1986, compact Lie groups, abstract only). The general-manifold reference Colzani–Travaglini (JFA 96, 1991) could not be downloaded; its review says that its Theorems 1–2 give sharp estimates of the L¹ and L^∞ norms of Riesz means R^δ_Λ, δ ≥ 0, for positive self-adjoint elliptic second-order operators with smooth coefficients on compact manifolds without boundary. This covers P+c and is consistent with P1, but I could not read the exact statement, so no theorem number is certified. |

Nothing found contradicts P1–P4.

## Reading record

Repository files opened (all allowed by the brief):
- `targets/bandlimited-variance-lebesgue/blind_statements_A.md` (the brief);
- `targets/ROLES.md`;
- `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` (whole file).

Directory listings: `ls` of `targets/bandlimited-variance/` and `targets/trig-variance/` (file names only; no file in them was opened).
In `targets/bandlimited-variance-lebesgue/` I created only `code_blind_A/` and this file. One shell command ran
`ls targets/bandlimited-variance-lebesgue/ | head -0`, which prints nothing; no content of that folder was seen. Not opened: any other
file of this target, `targets/bandlimited-variance-upper/`, the in-flight folders, `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`;
no git command was run.

Third-party sources (copies in `/tmp/blindA_leb/`, none in the repository):
- L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218: the journal scan (26 pages); read pp. 193–196
  (introduction, Theorem 1.1) and pp. 214–215 (Section 5, Theorem 5.1), the theorem pages checked on the rendered page images.
- DLMF (online, Version 1.2.9, release 2026-12-15): §18.15 (formula 18.15.4_5 and its notes) and §18.6 (Table 18.6.1).
- A. Kushpel, *Lebesgue constants on compact manifolds*, arXiv:1505.00190 (HTML rendering fetched 2026-12-21): abstract, §1, §4 (Theorem 1).
- C. D. Sogge, *Eigenfunction and Bochner Riesz estimates on manifolds with boundary*, arXiv:math/0202032 (HTML; §1 and statements of §3).
- Abstract and zbMATH review (via the MaRDI portal) of L. Colzani, G. Travaglini, J. Funct. Anal. 96 (1991), 1–30; abstract of
  S. Giulini, G. Travaglini, J. Funct. Anal. 68 (1986), 106–116 ("On the asymptotics of the Bochner-Riesz kernel on compact Lie groups").
- For P3: search snippets and abstracts listed in the Literature section; OpenAlex metadata.

## Notation and conventions

- d = geodesic distance, B(x,r) geodesic balls, inj(M) > 0 the injectivity radius. By compactness there is C_M with
  vol B(x,r) ≤ C_M r^m for all x ∈ M and r > 0.
- c := 1 + max_M |V|. Then (P+c)u·u integrates to ∫(|∇u|² + (V+c)|u|²) ≥ ‖u‖², so μ_j + c ≥ 1. Put Q := (P+c)^{1/2} and
  ν_j := (μ_j+c)^{1/2} ≥ 1; Q has the same eigenfunctions φ_j.
- For λ ≥ 0: E(λ)(x,y) := Σ_{ν_j ≤ λ} φ_j(x)φ_j(y) and E(λ⁻)(x,y) := Σ_{ν_j < λ} φ_j(x)φ_j(y) (finite sums; independent of the choice of
  the orthonormal basis inside eigenspaces). E(λ) = 0 for λ < 1.
- Λ_1 := (T²+c)^{1/2}, Λ_0 := (α²T²+c)^{1/2}. Then α²T² ≤ μ_j ≤ T² ⇔ Λ_0 ≤ ν_j ≤ Λ_1. Hence K_T = E(Λ_1) − E(Λ_0⁻) if α > 0, and at α = 0
  K_T = E(Λ_1) for the band {μ_j ≤ T²} and K_T = E(Λ_1) − E(√c⁻) for the band {0 ≤ μ_j ≤ T²} (Λ_0 = √c at α = 0). In every case
  E(Λ_0⁻) = E(s) with s := max({ν_j : ν_j < Λ_0} ∪ {0}) < Λ_1.
- W(Λ) := (2π)^{−m} ω_m Λ^m. Fourier transform ĥ(t) = ∫ h(τ)e^{−itτ}dτ. C, C_k denote constants depending on (M,g,V,α) and k only.

## Imported results (exact statements and hypothesis checks)

**[H68]** L. Hörmander, Acta Math. 121 (1968), 193–218, journal version.
*Setting (p. 193):* Ω a paracompact C^∞ manifold of dimension n; P an elliptic differential operator of order m with C^∞
coefficients, formally positive: (Pu,u) ≥ c(u,u) for u ∈ C_c^∞(Ω), with c > 0 and (u,v) = ∫u v̄ dx for a fixed positive C^∞ density dx;
P̂ a self-adjoint extension of P with positive lower bound, {E_λ} its spectral resolution, e(x,y,λ) the kernel of E_λ; p the principal
symbol; dξ the Lebesgue measure on the fibres of T*Ω defined by dx.
*Theorem 5.1, inequality (5.3) (p. 215):* |e(x,x,λ) − (2π)^{−n} ∫_{p(x,ξ)<λ} dξ| ≤ C(1+|λ|)^{(n−1)/m}, uniformly on compact subsets of Ω.
(Theorem 1.1, p. 194, states the same as R(x,λ) = O(λ^{−1/m}), R(x,λ) = λ^{−n/m}e(x,x,λ) − (2π)^{−n}∫_{p<1}dξ.)
*Check.* Ω = M (compact, so the bound is uniform on M); P_c := −Δ_g + V + c is elliptic of order 2 with C^∞ coefficients; with dx = dV,
(P_c u,u) = ∫(|∇u|² + (V+c)|u|²)dV ≥ (u,u). On a closed manifold P_c is essentially self-adjoint on C^∞(M); its unique self-adjoint
extension has spectrum {μ_j + c} and eigenbasis (φ_j), so e(x,y,λ) = Σ_{μ_j+c ≤ λ} φ_j(x)φ_j(y) (or the strict inequality, depending on
the normalization of E_λ; the bound passes to one-sided limits because the main term is continuous in λ). The principal symbol is
p(x,ξ) = g^{ij}(x)ξ_iξ_j and the fibre measure dual to dV = √(det g) dx is dξ_Lebesgue/√(det g), so
(2π)^{−n}∫_{p(x,ξ)<λ}dξ = (2π)^{−m} ω_m λ^{m/2}. With λ = Λ² this gives, for all Λ ≥ 0 and x ∈ M:

- **(W)** |E(Λ)(x,x) − W(Λ)| + |E(Λ⁻)(x,x) − W(Λ)| ≤ C_W (1+Λ)^{m−1};
- **(CL)** (cluster bound) for a ≥ 0: Σ_{a ≤ ν_j < a+1} φ_j(x)² = E((a+1)⁻)(x,x) − E(a⁻)(x,x) ≤ W(a+1) − W(a) + 2C_W(2+a)^{m−1} ≤ C_1(1+a)^{m−1};
- **(D)** E(Λ)(x,x) ≤ C_1(1+Λ)^m, hence ‖φ_j‖_∞ ≤ C_1^{1/2}(1+ν_j)^{m/2} and #{j : ν_j ≤ Λ} = ∫E(Λ)(x,x)dV ≤ C(1+Λ)^m.

Standard facts used without further comment: elliptic regularity and Sobolev embedding give ‖φ_j‖_{C^k} ≤ C_k(1+ν_j)^{s_k}; so for
every rapidly decreasing h the series Σ_j h(ν_j)φ_j(x)φ_j(y) converges absolutely with all derivatives, and defines a C^∞ kernel; and
for f ∈ C^∞(M) the coefficients ⟨f,φ_j⟩ decay faster than any power of ν_j.

**[DLMF]** (online, Version 1.2.9.)
- (J1) Definition (§18.3, not re-read): for a,b > −1, P_n^{(a,b)} is a polynomial of exact degree n, orthogonal on (−1,1) to all
  polynomials of degree < n for the weight (1−t)^a(1+t)^b. Hence a polynomial of degree ≤ n orthogonal to all polynomials of degree
  < n for this weight is a constant multiple of P_n^{(a,b)}.
- (J2) Table 18.6.1: P_n^{(a,b)}(1) = (a+1)_n/n! = Γ(n+a+1)/(Γ(a+1)Γ(n+1)).
- (J3) Formula 18.15.4_5 (Darboux; DLMF's proof reference is Szegő 1975, Theorem 8.21.8, and Ismail 2009, Theorem 4.3.1, which I did not
  read): for a, b ∈ ℝ, as n → ∞, uniformly for θ ∈ [δ, π−δ],
  (sin θ/2)^{a+1/2}(cos θ/2)^{b+1/2} P_n^{(a,b)}(cos θ) = π^{−1/2} n^{−1/2} cos(½(2n+a+b+1)θ − ¼(2a+1)π) + O(n^{−3/2}).

**[Sard]** Morse–Sard theorem: the critical values of a C^∞ map between C^∞ manifolds form a Lebesgue null set.

**[Item (9)]** The first bound of N094 item (9) (`problem.tex`, item (9)): there are C, T_0 with
Var N(f_T) ≤ C T^m (1 + T^m ∬_{M×M} |K̃_T| dV dV) for T ≥ T_0. This is the hypothesis of P3 as the brief states it; I did not verify it.
Item (7) also states Ω−1 ≤ N ≤ Ω−1+b_1(M;ℚ) almost surely; I do not import this, it is re-proved below (Lemma 4).

## Proofs

### Lemma 1 (finite propagation speed)
Let 0 < r < inj(M) and a ∈ C_c^∞(ℝ) with supp a ⊂ [−r, r]. Put m_a(τ) := ∫ a(t) cos(tτ) dt (a Schwartz function of τ) and
A(x,y) := Σ_j m_a(ν_j) φ_j(x)φ_j(y). Then A(x,y) = 0 whenever d(x,y) > r.

*Proof.* For f ∈ C^∞(M) let u(t,x) := Σ_j cos(tν_j)⟨f,φ_j⟩φ_j(x). By the facts after (D), u ∈ C^∞(ℝ×M) and
∂_t²u − Δ_g u + (V+c)u = 0, u(0) = f, ∂_tu(0) = 0. *Energy step:* let x_0 ∈ M, R < inj(M), and suppose f = 0 on B(x_0,R). For
0 ≤ t < R put F := ½(u_t² + |∇u|² + (V+c)u²) and e(t) := ∫_{B(x_0,R−t)} F dV. The ball has smooth boundary (R−t < inj(M)) and
shrinks with unit normal speed (geodesic polar coordinates), so e'(t) = ∫_B ∂_tF dV − ∫_{∂B} F dσ; and ∂_tF = u_t u_tt + ⟨∇u,∇u_t⟩ +
(V+c)u u_t = div(u_t∇u) by the equation, so by the divergence theorem e'(t) = ∫_{∂B}(u_t ∂_νu − F) dσ ≤ 0 (since
|u_t∂_νu| ≤ ½(u_t²+|∇u|²) and V+c ≥ 1). As
e(0) = 0, e ≡ 0 on [0,R), so u(t,·) = 0 on B(x_0,R−t) (here V+c ≥ 1 is used); u is even in t. *Kernel step:* let d(x_1,y_1) > r and
δ := (d(x_1,y_1) − r)/3 > 0, reduced so that R := r + δ < inj(M). Take f ∈ C^∞ supported in B(y_1,δ). Then f = 0 on B(x_1,R) (points z of
B(y_1,δ) have d(x_1,z) > d(x_1,y_1) − δ > R), so u(t,·) = 0 on B(x_1, δ) for |t| ≤ r. By absolute convergence and Fubini,
∫A(x,y)f(y)dV(y) = ∫a(t)u(t,x)dt = 0 for x ∈ B(x_1,δ). As f is arbitrary and A is continuous, A = 0 on B(x_1,δ)×B(y_1,δ). ∎

### Proof of P1
*Step 0 (reduction).* By the conventions, K_T = E(Λ_1) − E(s) (or K_T = E(Λ_1)) with s < Λ_1 ≤ (1+c)^{1/2}T, and E(s) = 0 if s < 1. So P1
follows, with C = 2C_*(1+c)^{(m−1)/4}, from

(★) sup_x ∫_M |E(λ)(x,y)| dV(y) ≤ C_* λ^{(m−1)/2} for all λ ≥ 1.

Fix ε := min(1, inj(M)/2) and an even real ρ ∈ 𝒮(ℝ) with ρ̂ ∈ C_c^∞((−ε,ε)) even and ρ̂(0) = 1 (so ∫ρ = 1). Fix an integer k with
2k ≥ m+1.

*Step 1 (splitting).* Let s_λ := 1_{[−λ,λ]} * ρ and r_λ := 1_{[−λ,λ]} − s_λ. On [0,∞), 1_{[0,λ]} = s_λ + r_λ. Since ρ is even with
∫ρ = 1: for 0 ≤ τ ≤ λ, r_λ(τ) = ∫_{ℝ∖[τ−λ,τ+λ]} ρ, so |r_λ(τ)| ≤ ∫_{|u|≥λ−τ}|ρ|; for τ > λ, |r_λ(τ)| = |∫_{τ−λ}^{τ+λ}ρ| ≤ ∫_{u≥τ−λ}|ρ|. Hence
(1a) |r_λ(τ)| ≤ C_k(1+|τ−λ|)^{−k} for τ ≥ 0; (1b) |s_λ| ≤ ‖ρ‖_1, and |s_λ(τ)| ≤ C_k(1+τ−λ)^{−k} for τ ≥ λ;
(1c) since the transform of 1_{[−λ,λ]} is 2 sin(λt)/t and ρ̂ is even, s_λ(τ) = π^{−1}∫ (sin λt / t) ρ̂(t) cos(tτ) dt.
So E(λ)(x,y) = S_λ(x,y) + R_λ(x,y) with S_λ := Σ_j s_λ(ν_j)φ_j(x)φ_j(y), R_λ := Σ_j r_λ(ν_j)φ_j(x)φ_j(y), both absolutely convergent by (1a),
(1b), (D).

*Step 2 (the remainder).* Split [0,∞) into I_i := [λ+i, λ+i+1), i ∈ ℤ. On I_i, |τ−λ| ≥ (|i|−1)_+, and by (CL)
Σ_{ν_j∈I_i} φ_j(x)² ≤ C_1(1+λ+|i|)^{m−1} ≤ C_1(1+λ)^{m−1}(1+|i|)^{m−1}. By Cauchy–Schwarz in y and Parseval,
∫|R_λ(x,y)|dV(y) ≤ vol(M)^{1/2}(Σ_j r_λ(ν_j)²φ_j(x)²)^{1/2} ≤ vol(M)^{1/2}(Σ_i C_k²(1+(|i|−1)_+)^{−2k} C_1(1+λ)^{m−1}(1+|i|)^{m−1})^{1/2} ≤ C λ^{(m−1)/2}.

*Step 3 (support of S_λ).* By (1c), S_λ is the kernel A of Lemma 1 for a(t) = π^{−1}(sin λt/t)ρ̂(t) ∈ C_c^∞, supported in [−r',r'] for
some r' < ε. Hence S_λ(x,y) = 0 when d(x,y) ≥ ε.

*Step 4 (near the diagonal).* By (1b), (D), (CL): Σ_j s_λ(ν_j)²φ_j(x)² ≤ ‖ρ‖_1² E(λ)(x,x) + Σ_{i≥0} C_k²(1+i)^{−2k} C_1(1+λ+i)^{m−1} ≤ Cλ^m.
By Cauchy–Schwarz on B(x,1/λ): ∫_{d(x,y)≤1/λ}|S_λ(x,y)|dV(y) ≤ (C_Mλ^{−m})^{1/2}(Cλ^m)^{1/2} = C.

*Step 5 (L² mass outside a ball).* Claim: for 1/λ ≤ r ≤ ε, ∫_{d(x,y)>r}|S_λ(x,y)|²dV(y) ≤ C L_r² λ^{m−1}/r, with L_r := log(2/r).
Let χ ∈ C^∞(ℝ) be even, 0 ≤ χ ≤ 1, χ = 0 on [−½,½], χ = 1 outside (−1,1), and χ_r(t) := χ(t/r). Write a = (1−χ_r)a + χ_r a. The first
part is supported in [−r,r], so by Lemma 1 its kernel vanishes on {d > r}; hence on {d(x,y) > r}, S_λ(x,y) = S_λ^{(r)}(x,y) :=
Σ_j m_r(ν_j)φ_j(x)φ_j(y), m_r(τ) := ∫χ_r(t)a(t)cos(tτ)dt. By Parseval, ∫_{d>r}|S_λ(x,y)|²dV(y) ≤ Σ_j m_r(ν_j)²φ_j(x)².
*Symbol bound.* Since sin(λt)cos(τt) = ½[sin((λ+τ)t) + sin((λ−τ)t)], m_r(τ) = (2π)^{−1}[G_r(λ+τ) + G_r(λ−τ)] with G_r(σ) := ∫b_r(t)sin(σt)dt and
b_r := χ_r ρ̂/t, smooth and supported in r/2 ≤ |t| ≤ ε. By Leibniz, |χ_r^{(i)}| ≤ C_ir^{−i} (supported in r/2 ≤ |t| ≤ r for i ≥ 1) and
|(1/t)^{(l)}| = l!|t|^{−l−1}, so ∫|b_r^{(j)}| ≤ C_j r^{−j} L_r for j ≥ 0 (the case j = 0: ∫_{r/2≤|t|≤ε}dt/|t| ≤ 2L_r). Integrating by parts
j times, |G_r(σ)| ≤ C_j L_r min(1, (r|σ|)^{−j}) ≤ C_j' L_r (1+r|σ|)^{−j}. For τ ≥ 0 we have λ+τ ≥ |λ−τ|, so both terms are bounded by
the one at σ = λ−τ, and (with j = k) |m_r(τ)| ≤ C_k L_r (1+r|τ−λ|)^{−k} for all τ ≥ 0.
*Summation.* On I_i, 1 + r|τ−λ| ≥ 1 + r(|i|−1)_+ ≥ (1+r|i|)/2 (as r ≤ 1). For i ≥ 0, 1+λ+i ≤ (1+λ)(1+ri) because r ≥ 1/λ ≥ 1/(1+λ); for i < 0,
1+λ+i ≤ 1+λ. With (CL):
Σ_j m_r(ν_j)²φ_j(x)² ≤ C L_r² (1+λ)^{m−1} Σ_{i∈ℤ} (1+r|i|)^{−2k+m−1} ≤ C L_r² (1+λ)^{m−1}(1 + 2∫_0^∞(1+rs)^{−2}ds) ≤ C L_r² λ^{m−1}/r.

*Step 6 (dyadic shells).* Let r_k := 2^k/λ for 0 ≤ k ≤ K, K := max{k ≥ 0 : 2^k/λ ≤ ε} (no shells if 1/λ > ε). The shells
{r_k < d ≤ 2r_k} cover {1/λ < d < ε}, and S_λ vanishes on {d ≥ ε} (Step 3). By Cauchy–Schwarz and Step 5,
∫_{r_k<d≤2r_k}|S_λ| ≤ (C_M(2r_k)^m)^{1/2}(C L_{r_k}² λ^{m−1}/r_k)^{1/2} = C L_{r_k} λ^{(m−1)/2} r_k^{(m−1)/2}.
Since sup_{0<r≤1} log(2/r) r^{(m−1)/4} < ∞ and r_{K−j} = 2^{−j}r_K ≤ 2^{−j}, Σ_k L_{r_k} r_k^{(m−1)/2} ≤ C Σ_{j≥0} 2^{−j(m−1)/4} = C (m ≥ 2).
With Step 4: ∫|S_λ(x,y)|dV(y) ≤ C + Cλ^{(m−1)/2}.

Steps 2 and 6 give (★) with C_* depending on (M,g,V) only, hence P1 for all T ≥ 1. ∎

*Remarks.* (i) The only deep input is the cluster bound (CL), i.e. the O(λ^{m−1}) remainder in the local Weyl law, which holds on every
closed manifold (no condition on closed geodesics); finite propagation speed is used twice, to localize S_λ and to identify it off
B(x,r) with a multiplier smoothed at scale 1/r. (ii) The log(2/r) loss in Step 5 comes from the 1/t singularity cut at |t| ≈ r and is
harmless because of the geometric decay in Step 6. (iii) The same proof gives sup_x ∫|E(λ)(x,y)| ≤ C λ^{(m−1)/2} for the spectral
projectors E(λ) themselves, uniformly in λ ≥ 1 (not only along the band edges used for K_T).

### Proof of P2
If α > 0 or (α = 0 and B_T = {0 ≤ μ_j ≤ T²}): K_T(x,x) = E(Λ_1)(x,x) − E(Λ_0⁻)(x,x) (at α = 0, Λ_0 = √c and E(√c⁻) is the fixed finite sum over the
negative eigenvalues). If α = 0 and B_T = {μ_j ≤ T²}: K_T(x,x) = E(Λ_1)(x,x) and Λ_0 plays no role (set W(Λ_0) := 0 below). By (W),
K_T(x,x) = W(Λ_1) − W(Λ_0) + O((1+Λ_1)^{m−1}), uniformly in x. For 0 ≤ a ≤ T² and m ≥ 2, the mean value theorem gives
0 ≤ (a+c)^{m/2} − a^{m/2} ≤ (m/2)c(T²+c)^{m/2−1} ≤ C T^{m−2}; with a = T² and a = α²T², W(Λ_1) − W(Λ_0) = (2π)^{−m}ω_m(1−α^m)T^m + O(T^{m−2})
(for the first α = 0 convention, W(Λ_1) = (2π)^{−m}ω_mT^m + O(T^{m−2}) directly; for the second, W(√c) = O(1)). Since 1+Λ_1 ≤ C T, uniformly in x,

K_T(x,x) = (2π)^{−m} ω_m (1−α^m) T^m + O(T^{m−1}).

Let κ := (2π)^{−m}ω_m(1−α^m) > 0 (α < 1) and C_2 the O-constant; for T ≥ T_1 := max(1, 2C_2/κ), min_x K_T(x,x) ≥ (κ/2)T^m > 0. Then
|K̃_T(x,y)| ≤ |K_T(x,y)|/min_z K_T(z,z) ≤ (2/κ)T^{−m}|K_T(x,y)|, and by P1
∬|K̃_T| dV dV ≤ (2/κ)T^{−m} vol(M) sup_x ∫|K_T(x,y)|dV(y) ≤ C T^{(m−1)/2−m} = C T^{−(m+1)/2} for T ≥ T_1. ∎

### Proof of P3
For T ≥ T_2 := max(T_0, T_1), the first bound of item (9) and P2 give
Var N(f_T) ≤ C T^m (1 + C' T^m T^{−(m+1)/2}) = C T^m + C C' T^{(3m−1)/2} ≤ C'' T^{(3m−1)/2}, since T^m ≤ T^{(3m−1)/2} for T ≥ 1, m ≥ 1.

For Ω I use two lemmas.

**Lemma 3 (regular value).** If K_T(x,x) > 0 for all x (true for T ≥ T_1 by P2), then almost surely 0 is a regular value of f_T.
*Proof.* Let D := #B_T and F(ξ,x) := Σ_{j∈B_T} ξ_jφ_j(x) on ℝ^D × M. Since ∂_ξF(ξ,x) = (φ_j(x))_j ≠ 0 (its squared norm is K_T(x,x)), 0 is a
regular value of F and Z := F^{−1}(0) is a C^∞ manifold. By [Sard], almost every ξ is a regular value of the projection π: Z → ℝ^D. If ξ is
one and F(ξ,x) = 0, then T_{(ξ,x)}Z = {(η,v) : Σ_jη_jφ_j(x) + d_xF(ξ,x)v = 0} and dπ is onto, so for η with Σ_jη_jφ_j(x) ≠ 0 there is v with
d_xF(ξ,x)v ≠ 0; thus d_xF(ξ,x) ≠ 0. The law of ξ is absolutely continuous. ∎

**Lemma 4 (deterministic).** Let M be closed and connected and f ∈ C^∞(M) with 0 a regular value; let N, Ω be the numbers of components of
Z := f^{−1}(0) and of M∖Z. Then N, Ω < ∞ and 0 ≤ N − Ω + 1 ≤ b_1(M;ℚ).
*Proof.* Z is a compact hypersurface, so N < ∞. Each component Z_i has a collar Φ_i: Z_i×(−δ,δ) → M with f(Φ_i(z,s)) = s (flow of ∇f/|∇f|²),
the collars being disjoint. The half collars Φ_i(Z_i×(0,δ)) and Φ_i(Z_i×(−δ,0)) are connected, lie in {f>0} and {f<0}, hence in single
components U_i^+ ≠ U_i^− of M∖Z (f has a constant sign on each component). Let G be the bipartite multigraph with vertices the components of
Z and of M∖Z and, for each i, the two edges e_i^−: U_i^− → Z_i and e_i^+: Z_i → U_i^+. *G is connected:* if its vertices split into two
classes with no edge between them, the unions A_1, A_2 of the corresponding subsets of M are disjoint, cover M and are open (a point of
Z_i has the neighbourhood Φ_i(Z_i×(−δ,δ)) ⊂ Z_i ∪ U_i^+ ∪ U_i^−, all in one class), contradicting connectedness; in particular every
component of M∖Z is adjacent to some Z_i if N ≥ 1, so Ω ≤ 2N (and Ω = 1 if N = 0). Hence b_1(G) = #edges − #vertices + 1 = 2N − (N+Ω) + 1 =
N − Ω + 1 ≥ 0. *Upper bound:* a 1-cycle c of G with rational coefficients satisfies the flow condition at Z_i, so its coefficients on e_i^−
and e_i^+ are equal, say a_i(c), and c ↦ (a_i(c))_i is injective on H_1(G;ℚ). Choose base points in the components outside all collars
and b_i ∈ Z_i, and realize e_i^− (resp. e_i^+) by a path in U_i^− (resp. U_i^+) from the base point to Φ_i(b_i,−δ/2) (resp. from Φ_i(b_i,δ/2))
followed by (resp. preceded by) the fibre segment through b_i. This is a chain map and induces Γ: H_1(G;ℚ) → H_1(M;ℚ). Let
h_i: M → ℝ/ℤ be ψ(s) on Φ_i(z,s), with ψ smooth, ψ = 0 near −δ and ψ = 1 near δ, and 0 elsewhere; it is smooth. For a path σ let I_i(σ) be the
increment of a real lift of h_i∘σ, so that ⟨[h_i^*dθ], Σc_eσ_e⟩ = Σc_eI_i(σ_e) for 1-cycles. On M∖Z_i, h_i has the continuous real lift
h̃_i equal to ψ(s) on the negative half collar, ψ(s) − 1 on the positive half collar and 0 elsewhere; so I_i(σ) = h̃_i(σ(1)) − h̃_i(σ(0)) = 0
for a path in M∖Z_i with both ends outside the collar of Z_i. This applies to the realized edges e_j^± with j ≠ i (they stay in
Z_j ∪ U_j^± and the collars are disjoint). For e_i^− the path in U_i^− contributes ψ(−δ/2) and the fibre segment ψ(0) − ψ(−δ/2); for e_i^+ the
fibre segment contributes ψ(δ/2) − ψ(0) and the path in U_i^+ contributes 1 − ψ(δ/2). Hence ⟨[h_i^*dθ], Γ(c)⟩ = a_i(c)(ψ(0) + 1 − ψ(0)) = a_i(c).
If Γ(c) = 0 then all a_i(c) = 0 and c = 0. So Γ is injective and b_1(G) ≤ b_1(M;ℚ). ∎

*Ω.* For T ≥ T_2, almost surely (Lemma 3) N(f_T) − Ω(f_T) + 1 =: D_T ∈ [0, b_1(M;ℚ)] (Lemma 4), so Ω = N + 1 − D_T and
Var Ω(f_T) ≤ 2 Var N(f_T) + 2 Var D_T ≤ 2C''T^{(3m−1)/2} + 2 b_1(M;ℚ)² ≤ C T^{(3m−1)/2}. Both bounds hold for all T ≥ T_2, on every closed
connected (M,g) and every real V ∈ C^∞(M). ∎

### Proof of P4 (round S^m, V = 0, α = 0)
*Spherical harmonics (own short proofs).* Let H_l be the space of restrictions to S^m ⊂ ℝ^{m+1} of harmonic homogeneous polynomials of
degree l, and Π_n the restrictions of polynomials of degree ≤ n.
(S1) In polar coordinates Δ_{ℝ^{m+1}} = ∂_r² + (m/r)∂_r + r^{−2}Δ_{S^m}; for harmonic p = r^lY this gives −Δ_{S^m}Y = l(l+m−1)Y. The H_l are mutually
orthogonal (distinct eigenvalues of a symmetric operator), and ⊕_lH_l ⊃ Π_n for all n by (S2), which is dense in C(S^m) (Stone–Weierstrass)
and so in L². Hence the spectrum of −Δ_{S^m} is {l(l+m−1) : l ≥ 0} (injective in l), with eigenspaces exactly H_l.
(S2) Every homogeneous polynomial of degree l is Σ_k |x|^{2k}h_{l−2k} with h_j harmonic homogeneous of degree j (the orthogonal complement of
|x|²·(degree l−2) for the Fischer product is ker Δ, Δ being the adjoint of multiplication by |x|²). So Π_n = ⊕_{l≤n}H_l.
Thus μ_j ≥ 0, both α = 0 conventions coincide, and K_T is the kernel K of the orthogonal projection onto Π_n, n = n(T) := max{l : l(l+m−1) ≤ T²}.
Since l(l+m−1) ≤ (l+(m−1)/2)², n(T) ≥ T − (m+1)/2, and n(T) ≤ T; so n(T) ≥ T/2 for T ≥ m+1.
(S3) Π_n is O(m+1)-invariant, so K(Rx,Ry) = K(x,y). For fixed x, K(x,·) = P|_{S^m} for a polynomial P of degree ≤ n, invariant under the
stabilizer O(m) of x. Write y = tx + ω', ω' ⊥ x, |ω'| = (1−t²)^{1/2}; averaging P(tx+ω') over O(m) replaces each part homogeneous of degree k
in ω' by (1−t²)^{k/2} times its mean over the unit sphere of x^⊥, which vanishes for odd k. So K(x,y) = F_n(x·y) with F_n a polynomial of
degree ≤ n, independent of x.
(S4) Polar coordinates around x: ∫_{S^m} G(x·y)dσ(y) = |S^{m−1}| ∫_{−1}^{1} G(t)(1−t²)^{(m−2)/2}dt for G ∈ C[−1,1].

**Lemma 5.** F_n = c_n P_n^{(m/2, m/2−1)} with c_n ≍ n^{m/2}.
*Proof.* For a polynomial r of degree ≤ n−1, q(t) := (1−t)r(t) gives q(x·y) ∈ Π_n and q(1) = 0, so by the reproducing property and (S4),
0 = q(1) = ∫K(x,y)q(x·y)dσ(y) = |S^{m−1}|∫_{−1}^1 F_n(t) r(t)(1−t)^{m/2}(1+t)^{m/2−1}dt. By (J1) with a = m/2, b = m/2−1 (> −1 as m ≥ 2),
F_n = c_nP_n^{(a,b)}, and c_n = F_n(1)/P_n^{(a,b)}(1) = K_T(x,x)/P_n^{(a,b)}(1). By P2, K_T(x,x) ≍ T^m ≍ n^m for large T; by (J2),
P_n^{(a,b)}(1) = Γ(n+a+1)/(Γ(a+1)n!) ≍ n^a = n^{m/2}. (Check: (S2) gives K(x,x) = dim Π_n/|S^m| = (C(n+m,m)+C(n+m−1,m))/|S^m| ≍ n^m.) ∎

*Lower bound.* Fix δ := π/4 and put g(θ) := (sin θ/2)^{−a−1/2}(cos θ/2)^{−b−1/2} sin^{m−1}θ, continuous and positive on [δ, π−δ], with
g_0 := ∫_δ^{π−δ} g > 0. By (J3), uniformly on [δ, π−δ], P_n^{(a,b)}(cos θ) = π^{−1/2}n^{−1/2}(sin θ/2)^{−a−1/2}(cos θ/2)^{−b−1/2}cos(Nθ+γ) + O(n^{−3/2}),
N := n + (a+b+1)/2, γ := −(2a+1)π/4. Using |cos u| ≥ cos²u = ½(1+cos 2u) and the Riemann–Lebesgue lemma,
∫_δ^{π−δ} g(θ)|cos(Nθ+γ)|dθ ≥ ½g_0 + ½∫ g(θ)cos(2Nθ+2γ)dθ ≥ g_0/4 for n ≥ n_0. Hence, for n ≥ n_1,
∫_{S^m}|K_T(x,y)|dσ(y) ≥ |S^{m−1}| c_n ∫_δ^{π−δ} |P_n^{(a,b)}(cos θ)| sin^{m−1}θ dθ ≥ |S^{m−1}| c_n (π^{−1/2}n^{−1/2} g_0/4 − C n^{−3/2}) ≥ c n^{(m−1)/2}.
With n = n(T) ≥ T/2 for large T and the rotation invariance of x ↦ ∫|K_T(x,y)|dσ(y), sup_x ∫|K_T(x,y)|dV(y) ≥ c T^{(m−1)/2} for large T. ∎

*Exact citation (P4 is also in print).* Kushpel, arXiv:1505.00190 (version read: HTML rendering fetched 2026-12-21), Theorem 1: for
𝕄^d = 𝕊^d, P^d(ℂ), P^d(ℍ), P^{16}(Cay), d ≥ 2, the Fourier projections S_n onto ⊕_{k≤n}H_k (H_k the Laplace eigenspaces, ν the normalized
volume) satisfy ‖S_n‖_{C(𝕄^d)→C(𝕄^d)} = 𝒦(𝕄^d)n^{(d−1)/2} + O(1) for d = 2, 3 and + O(n^{(d−3)/2}) for d ≥ 4, with
𝒦(𝕄^d) = 4π^{−3/2}Γ(d/2)^{−1}∫_0^{π/2}(sin η)^{(d−3)/2}(cos η)^{χ}dη > 0, χ = (d−1)/2 for 𝕊^d. *Check:* the round 𝕊^m with V = 0, α = 0 is the case
𝕄^d = 𝕊^d, d = m ≥ 2; S_n is the operator with kernel K_T (n = n(T)); the C→C norm of an integral operator with continuous kernel is
sup_x ∫|K(x,y)|dν(y), and ∫|K_T(x,y)|dV(y) does not depend on whether the kernel is written with respect to ν or dV. So
sup_x ∫|K_T(x,y)|dV(y) = 𝒦(𝕊^m)n(T)^{(m−1)/2}(1+o(1)), which is P4 (and the sharp form of P1 on round spheres).

## Literature (P5)

**P1 — searches and findings.**
1. Web search "Colzani Travaglini 'Estimates for Riesz kernels of eigenfunction expansions of elliptic differential operators on compact
   manifolds' Lebesgue constants": abstract (BOA Milano-Bicocca), zbMATH review (MaRDI portal), Giulini–Travaglini 1986.
2. Web search for Hörmander 1968: the paper itself (read, see [H68]).
3. Web search "Lebesgue constants eigenfunction expansions compact Riemannian manifold (n−1)/2 spectral projection L1 norm kernel sharp
   Riesz means order zero": Colzani–Travaglini again, Giulini–Travaglini 1986, Sogge arXiv:math/0202032.
4. Web search "Kushpel Lebesgue constants … compact manifold …": Kushpel arXiv:1505.00190 (read), and, seen only as search snippets showing
   the same main formula, a 2008 technical report and an Ukr. Mat. Zh. paper by the same author; a 2021 Turkish J. Math. paper on projective
   spaces (snippet).
5. Download attempts for Colzani–Travaglini: publisher page and PDF endpoint (HTTP 403), OpenAlex (open-access "bronze", no PDF link), CORE
   (no hit). Not read.

Findings. (a) Colzani–Travaglini, J. Funct. Anal. 96 (1991), 1–30: by its zbMATH review, M is a smooth connected compact N-manifold without
boundary, {λ²} and {φ_λ} the eigenvalues and eigenfunctions of "a positive elliptic second order differential operator on M, with smooth
coefficients and self-adjoint with respect to a positive density dμ", R^δ_Λ the Riesz means of order δ ≥ 0, and "Theorems 1 and 2 contain
sharp estimates for the norms of the operators R^δ_Λ on the spaces L¹(M), L^∞(M) and L^p(M), 1 ≤ p ≤ 2(N+1)/(N+3)". These hypotheses cover
P+c, and R^0_Λ is the spectral projector Σ_{λ<Λ}, from which K_T is a difference of two; so if Theorem 1 includes δ = 0 with the bound
Λ^{(N−1)/2} (what "sharp" would mean, by the sphere), it implies P1. I could not read the theorem, so I certify no exact statement or number.
(b) Hörmander's 1969 Riesz-means paper (Yeshiva conference proceedings) is not available online; not read. (c) Verified special cases:
Kushpel, Theorem 1 (above; compact rank-one symmetric spaces with their Laplacian, V = 0, α = 0, two-sided); Gronwall 1914 for 𝕊² (as
cited by Kushpel; not read); Giulini–Travaglini 1986 (abstract: on an n-dimensional compact connected Lie group the Lebesgue constants of
Bochner–Riesz means of order δ are of order R^{(n−1)/2−δ} for 0 ≤ δ < (n−1)/2). None of these covers a general (M,g) or a potential V.
(d) Sogge (arXiv:math/0202032, §3) uses the same two ingredients as my proof of P1 (unit-band cluster bounds and finite propagation speed) to
bound Bochner–Riesz means of order δ > (n−1)/2 on manifolds with boundary; it does not state the δ = 0 bound.
Conclusion: "P1 is classical" is plausible and its proof is short given [H68], but I found no general-manifold theorem I could read and
quote; the proof above stands on its own.

**P3 — searches.**
6. Web search "variance number of nodal components band-limited random functions compact Riemannian manifold upper bound": Wigman's survey
   (J. Appl. Comput. Topol., 2023), Nazarov–Sodin 2020 (lower bound L^σ), Stecconi–Todino arXiv:2607.09946 (variance of the nodal *volume*),
   Beliaev–Wigman arXiv:1910.10784 and the volume distribution of nodal domains (laws of large numbers).
7. Web search "Sarnak Wigman band-limited ensembles nodal domains variance fluctuations compact manifold arXiv 2025 2026": Stecconi–Todino,
   Sarnak–Wigman arXiv:1510.08500, arXiv:1901.09000, the sign-balance paper arXiv:2604.22567 (none bounds Var N).
8. Web search "'number of nodal domains' OR 'number of nodal components' variance upper bound power saving Gaussian band-limited closed
   manifold Kac-Rice pivotal 2026": same results plus arXiv:2012.10302 (concentration for planar random waves).
9. Text search of Wigman's survey for "variance of the number": only nodal intersections.
10. OpenAlex: the 111 works citing Nazarov–Sodin 2016 (W2964120864) that match "variance"; titles of the first 50 checked. Relevant ones
    concern planar or Euclidean fields (BMM24, BMM25, McAuley 2026, fluctuations of excursion sets of planar fields, two-energy planar
    random waves), the nodal volume (Stecconi–Todino), or lower bounds (Nazarov–Sodin 2020). The same query for works citing Sarnak–Wigman
    failed (API error) and the remaining 61 titles were not checked.
Conclusion: no upper bound o(T^{2m}) with a rate for Var N(f_T) on a general closed manifold was found in print, consistent with P5.

## Numerics (evidence only; `code_blind_A/`)

`sphere_lebesgue.py` (single core, `nice -n 10`, output `sphere_lebesgue.out`): on the round 𝕊^m, V = 0, α = 0, it evaluates
F_n = c_nP_n^{(m/2,m/2−1)} with c_n from Lemma 5 and integrates in θ by composite Gauss–Legendre quadrature.
- The reproducing identity ∫|K(x,·)|² = K(x,x) holds to 6 digits for n = 8,…,256, m = 2, 3 (a check of Lemma 5).
- ∫|K_T(x,·)| / n^{(m−1)/2}: m = 2: 1.486, 1.499, 1.517, 1.535, 1.550, 1.562 (n = 8,…,256), increasing towards Kushpel's 𝒦(𝕊²) = 1.596;
  m = 3: 0.948, 0.880, 0.845, 0.828, 0.819, 0.815, decreasing towards 𝒦(𝕊³) = 0.811.
- The part over θ ∈ [0.3, π−0.3] alone is already ≈ 1.01·n^{1/2} (m = 2) and ≈ 0.68·n (m = 3), as in the proof of P4.

`torus_potential_lebesgue.py` (2 threads, `nice -n 10`, output `torus_potential_lebesgue.out`): a case without symmetry and with a
potential, M = ℝ²/2πℤ² flat, V(x) = 2cos x_1 + cos(x_1+2x_2) (two negative eigenvalues, −1.17 and −0.51). P is diagonalized exactly in the
Fourier basis |k|_∞ ≤ 30 (3721 modes; the band eigenvalues μ ≤ 400 are far from the truncation, |k|² ≥ 900, with coupling ≤ 1), K_T(x_0,·)
is evaluated on a 256×256 grid by FFT, and ∫|K_T(x_0,y)|dy is computed at 4 points x_0 (band {α²T² ≤ μ_j ≤ T²}).
- α = 0: max_{x_0} L¹/T^{1/2} = 1.964, 1.959, 1.953, 1.946, 1.960, 1.961, 1.970, 1.966, 1.967 for T = 4, 6, …, 20; fitted exponent on
  T ∈ [10,20]: 0.515 (P1: 1/2).
- α = 0.5: max_{x_0} L¹/T^{1/2} = 2.03, 2.08, 2.08, 2.11, 2.13, 2.15, 2.17, 2.17, 2.19; fitted exponent 0.555. The slow increase is
  pre-asymptotic: the band kernel is the difference of the kernels of {μ_j ≤ T²} and {μ_j < α²T²}, so by the triangle inequality its L¹
  norm is at most the sum of the α = 0 values at T and at αT, i.e. ≤ 1.97(1+α^{1/2})T^{1/2} ≈ 3.36T^{1/2} in this range
  (at T = 20: 9.80 ≤ 8.80 + 6.15).
These numbers are consistent with P1 and are not used in any proof.

## Progress log (PT)
- 2026-12-21 11:49 PT — started; read the brief, `targets/ROLES.md`, the N094 problem sheet.
- 11:54 PT — skeleton written.
- 11:55–12:02 PT — Hörmander 1968 (Theorem 1.1, Theorem 5.1/(5.3)) read and checked; DLMF 18.15.4_5 and Table 18.6.1 read; Kushpel arXiv:1505.00190
  Theorem 1 read; Colzani–Travaglini not obtainable (review only); P3 searches and OpenAlex query; sphere numerics run.
- 12:02 PT — proofs of P1–P4 written (route of P1: cluster bound + finite propagation speed + dyadic L² shells).
- 12:05 PT — torus-with-potential numerics run (2 threads, `nice -n 10`); numerics section completed; Lemma 4 argument tightened.
- 12:08 PT — second attempt to obtain Colzani–Travaglini (Semantic Scholar, Unpaywall, DOI resolver): the only open copy is the publisher's,
  which blocks automated access; P1 part of P5 left uncertified. File finalized: P1–P4 VALID; P5 as in the table.
