Curated by Paata Ivanisvili.

# Blind reconstruction A — target `kodaira-lower-tail` (problem N095(b)), level 1

Role: BLIND RECONSTRUCTOR (protocol `targets/ROLES.md`). Level 1: only the hypotheses and the claimed conclusions L0–L6 of
`targets/kodaira-lower-tail/blind_statements_A.md` were given. Everything below is my own reconstruction, saved incrementally;
complete as of the last row of the reading record.

## Reading record (Pacific time, Dec 21, 2026)

| PT time | file / action |
|---|---|
| 07:37:38 | directory listings only (`ls targets/`, `ls targets/kodaira-lower-tail/`); no file content opened |
| 07:37:41 | opened `targets/kodaira-lower-tail/blind_statements_A.md` (the brief) |
| 07:37:44 | opened `targets/ROLES.md`; directory listings of `targets/kostlan-lower-tail/`, `paper/nodal-concentration-bf/`, `targets/nodal-concentration-bf/`, `problems/` |
| 07:37:48 | created this file and `code_blind_A/` |
| 07:37:55 | opened `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` |
| 07:47:10 | opened `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` |
| 07:47:24 | downloaded arXiv sources to `/tmp/lit/` (outside the repository): math/0404494 (Dai–Liu–Ma), 1310.3776 (Ma–Marinescu), 1507.02017 (NS16), 0706.2409 (NS09), 1608.05658 (Letendre), 1806.10481 (Ancona), 1005.3228 (Gayet–Welschinger), 1408.1028 (Royen), 1512.08776 (Latała–Matlak) |
| 07:47–07:55 | read in `/tmp/lit/`: DLM Thms 0.1, 0.3, Prop. 3.1, Thm 3.17, Thm 3.18′, model kernel (3.62); NS16 §1 (Thms 1–3, tameness), Lemmas 4.1–4.4; NS09 §§2.2, 4 (concentration near the median) |
| 07:55:30 | opened `targets/kostlan-lower-tail/AUDIT.md` (allowed by the brief) |
| 07:56–08:01 | read in `/tmp/lit/`: NS16 §1.4 ("how to verify tameness"), §5.3 (Bulinskaya lemma); Ancona 1806.10481 abstract, Thms 1–5 and the remark after Thm 1; Letendre 1608.05658 abstract; Gayet–Welschinger 1005.3228 Thms 1–2; Latała–Matlak abstract (statement of the correlation inequality) |
| 08:01–08:16 (exact minutes not logged) | re-read in `/tmp/lit/`: DLM §4.1 (eq. (d1)), Thm 0.1, Thm 0.3, Thm 3.17/3.18′ (exact form, factor κ^{−1}(Z')); NS16 Thm 1 statement (ρ1–ρ4), definition of parametric Gaussian ensembles |
| ≤ 08:16 | wrote and ran `code_blind_A/l5_negative_covariance.py` (final version 08:13:14, output 08:13:38) and `code_blind_A/m1_sanity_check.py` (final version 08:15:32, output 08:16:07); nice -n 10, 2 cores |
| 08:16–08:18 | web searches (queries: lower-tail / exponential concentration of components of random real algebraic hypersurfaces; Ancona exponential rarefaction; Aguirre–Nguyen–Wang concentration of real roots; Beliaev–Muirhead–Rivera covariance formula; McAuley concentration; large deviations for Betti numbers of real holomorphic sections; hole probability for real sections; concentration beyond Kostlan; Ancona–Gass–Letendre–Stecconi cumulants; follow-ups of Ancona 1806.10481). Pages read (texts saved by the search tool): arXiv 2009.11951 (Ancona, JEMS 2024) Thms 1.2–1.3; 2402.08773 (Aguirre–Nguyen–Wang) §2 theorem list; 1811.08169 v3 (Beliaev–Muirhead–Rivera) §§1.3, 2.2.2, Cor. 2.18; 2212.02343 (sub-Gaussian maximal curves) abstract/Thm 1.1; 0805.2598 (Shiffman–Zelditch–Zrebiec) abstract; 2501.10226 (Ancona–Gass–Letendre–Stecconi) Thm 1.7, Cor. 1.11–1.12; Ancona's habilitation survey (grep for concentration/deviation); abstracts of 1404.5349, 1212.3823, 1303.3035, 1409.5679, 2303.07823, 2205.09085, 2012.10302, 1901.09000 |
| 08:18–08:19 | while locating the search-tool text files in the tool-output folder (outside the repository) in order to move them to `/tmp/lit/web/`, I printed the first 160 characters of every file in that folder. Some of these files were not written by me (other processes on this machine); two of the printed snippets referred to another target (a one-line commit-log entry and a one-line status line, both about the variance problem N094 for Kostlan). I opened none of those files and used nothing from them; they do not concern L0–L6. My own 40 search texts were moved to `/tmp/lit/web/` at 08:19 |
| 08:19–08:23 | read in `/tmp/lit/web/` (my search texts): Ancona's habilitation survey (grep), Ancona–Gass–Letendre–Stecconi Cor. 1.11–1.12, Aguirre–Nguyen–Wang Thms. 2.5–2.10 headings, Ancona–Letendre Cor. 1.15, first page of arXiv 2212.02343 |
| 08:24–08:26 | re-opened the brief (claims L0–L6 and "What to deliver", to check quantifiers); listed the names in `/tmp/lit/` (it also holds files of other processes on this machine; none of those opened); re-read NS16 Thm. 3 (manifold version) and the remarks after it in my copy `/tmp/lit/1507.02017.tex` |

Files of `targets/kodaira-lower-tail/` other than the brief (constructor report, `AUDIT.md`, `code_A/`) were NOT opened.

## 0. Verdicts (summary; proofs in §§3–9)

| claim | verdict | where |
|---|---|---|
| L0 | VALID | §3 |
| L1 | VALID (proof by the NS09 lower-deviation route; no finite-range decomposition, no sign or decay condition on the covariance) | §4 |
| L2 | VALID | §5 |
| L3 | VALID | §6 |
| L4 | VALID | §7 |
| L5 | VALID for every even d ≥ 2 (d = 0 is trivially excluded: the kernel is then constant and positive) | §8 |
| L6 | VALID as a literature statement, to the extent a search can establish a negative (no counterexample found; only Kostlan has published exponential/stretched-exponential lower tails, other real curves only polynomial bounds) | §9 |

## 1. Conventions and standing facts

**Notation.** m = dim_ℂ X. g_ω := ω(·,J·) is the Kähler metric of ω and 𝐠 = π g_ω; on ℝX, dist, dvol, ∇, |·| refer to 𝐠
unless said otherwise. dV := ω^m/m! (Riemannian volume of g_ω). ⟨s,t⟩ := ∫_X h^d(s,t) dV. D_d := dim_ℝ ℝH⁰_d;
(S_j)_{j≤D_d} is a real orthonormal basis and s_d = Σ ξ_j S_j with ξ ~ N(0, I_{D_d}) (the law does not depend on the basis).
P_d(x,y) := Σ_j S_j(x) ⊗ S_j(y)^* ∈ L^d_x ⊗ (L^d_y)^*, B_d(x) := Σ_j |S_j(x)|²_{h^d}. ν := ν_BF; V_d := vol_𝐠(ℝX) d^{m/2}.
F is the Bargmann–Fock field: the centred Gaussian field on ℝ^m with E F(u)F(v) = e^{−|u−v|²/2}; it is a.s. real analytic.
For f ∈ C¹ near Q̄ (Q ⊂ ℝ^m bounded open), N(f;Q) := number of connected components of Z(f) contained in Q.
For a real section s of L^d and a real unit frame e of ℝL^d on W ⊂ ℝX, s/e denotes the real function h^d(s,e) on W.
Curvature convention: if e is a local holomorphic frame of L with |e|²_h = e^{−φ}, then R^h = ∂∂̄φ and ω = (i/2π)∂∂̄φ
(for Fubini–Study, φ = log(1+|z|²) in an affine chart).

**F1 (c_X reverses ω and is a g_ω-isometry).** For a local holomorphic frame e on U, e^c := c_L∘e∘c_X is a holomorphic frame on
c_X(U) (composition of two antiholomorphic maps), and |e^c|²_h = |e|²_h∘c_X because h(c_L a, c_L b) = conj h(a,b). So on c_X(U)
R^h = ∂∂̄(φ∘c_X), while pull-back by the antiholomorphic c_X swaps ∂ and ∂̄: c_X^*(∂∂̄φ) = ∂̄∂(φ∘c_X) = −∂∂̄(φ∘c_X). Hence
c_X^*R^h = −R^h and c_X^*ω = −ω. With dc_X∘J = −J∘dc_X: g_ω(dc_X u, dc_X v) = −ω(dc_X u, dc_X Jv) = −(c_X^*ω)(u,Jv) = g_ω(u,v).
Consequences: (a) ℝX = Fix(c_X) is a closed totally geodesic submanifold of (X,g_ω) (fixed set of an isometry), of real
dimension m, T_xℝX = ker(dc_X − 1), J T_xℝX = ker(dc_X + 1) = (T_xℝX)^⊥; (b) ω|_{TℝX} = 0; (c) if (f_1,…,f_m) is a g_ω-orthonormal
basis of T_xℝX then (f_1,…,f_m,Jf_1,…,Jf_m) is a g_ω-orthonormal basis of T_xX (g_ω(f_i,Jf_j) = −ω(f_i,f_j) = 0);
(d) exp^{ℝX} = exp^X on TℝX, so 𝐠-normal coordinates of ℝX at x are the restrictions to T_xℝX of g_ω-normal coordinates of X at
x, up to the constant factor √π between 𝐠 and g_ω.

**F2 (the Chern connection is real; parallel transport along ℝX preserves ℝL).** Put s^c := c_L∘s∘c_X and define
(∇'_v s)(x) := c_L[(∇_{dc_X v} s^c)(c_X x)]. ∇' is a connection on L (c_L is antilinear and conj is applied twice in the Leibniz
rule), it is h-compatible (c_L is antiunitary) and its (0,1)-part is ∂̄ (s is holomorphic iff s^c is). By uniqueness of the Chern
connection, ∇' = ∇. If γ is a C¹ curve in ℝX and s is ∇-parallel along γ, then, since c_X∘γ = γ and dc_X γ̇ = γ̇,
∇_γ̇(c_L s) = ∇'_γ̇(c_L s) = c_L(∇_γ̇ s) = 0, so c_L s is parallel too; if s(0) ∈ ℝL then c_L s(0) = s(0) and c_L s ≡ s along γ.
The same holds for L^d with the induced structures.

**F3 (real orthonormal bases; covariance = Bergman kernel).** c_X preserves dV (F1), and h^d(s,t)∘c_X = conj h^d(s,t) for
s,t ∈ ℝH⁰_d, so ⟨s,t⟩ ∈ ℝ. The map s ↦ s^c is an antilinear involution of H⁰_d with fixed space ℝH⁰_d, so
H⁰_d = ℝH⁰_d ⊕ iℝH⁰_d and a real orthonormal basis of ℝH⁰_d is a complex orthonormal basis of H⁰_d. Therefore P_d is the
Schwartz kernel (w.r.t. dV) of the orthogonal projection L²(X,L^d) → H⁰_d, and for x,y ∈ ℝX and real unit vectors
e_x ∈ ℝL^d_x, e_y ∈ ℝL^d_y:
E[(s_d/e_x)(s_d/e_y)] = Σ_j h^d(S_j(x),e_x) h^d(S_j(y),e_y) = h^d(P_d(x,y)e_y, e_x) ∈ ℝ, and Var(s_d/e_x) = B_d(x).

## 2. Imported results: exact statements and hypothesis checks

**I1 (Dai–Liu–Ma, arXiv:math/0404494 = J. Differential Geom. 72 (2006)).** DLM setting: (X,ω) compact symplectic of real
dimension 2n, (L,h^L,∇^L) Hermitian line bundle with connection and (√−1/2π)R^L = ω, g^{TX} a Riemannian metric, J an almost
complex structure with g^{TX}(J·,J·) = g^{TX} and ω(J·,J·) = ω, 𝐉 defined by ω(u,v) = g^{TX}(𝐉u,v), (E,h^E) Hermitian;
P_p(x,x') is the smooth kernel w.r.t. dv_X (Riemannian volume of g^{TX}) of the orthogonal projection onto Ker D_p.
- (§4.1, eq. (d1)) If (X,ω) is Kähler and 𝐉 = J (i.e. g^{TX} = ω(·,J·)), E, L holomorphic and ∇^L the Chern connection, then
  Ker D_p = H⁰(X, L^p⊗E) for p large; so P_p is the Bergman kernel of H⁰(X,L^p⊗E) for the L² product built from h^{L^p}, h^E, dv_X.
- (Prop. 3.1) For every l, k ∈ ℕ and ε > 0 there is C with |P_p(x,x')|_{C^k(X×X)} ≤ C p^{−l} whenever d(x,x') ≥ ε.
- (Thm. 3.18′) Fix ε ∈ (0, a^X/4). For x_0 ∈ X identify B^{T_{x_0}X}(0,ε) with B^X(x_0,ε) by exp_{x_0}, and L_Z, E_Z with
  L_{x_0}, E_{x_0} by parallel transport along u ↦ exp_{x_0}(uZ); use coordinates given by an orthonormal basis of T_{x_0}X;
  κ is defined by dv_X(Z) = κ(Z) dv_{T_{x_0}X}(Z), κ = (det g_{ij})^{1/2}, κ(0) = 1. Then for all k, q there are C, N such that
  for |α|+|α'| ≤ q, all |Z|,|Z'| ≤ ε, all x_0 ∈ X and all p ≥ 1:
  |∂^α_Z ∂^{α'}_{Z'}( p^{−n}P_p(Z,Z') − Σ_{r=0}^k P^{(r)}(√p Z, √p Z') κ^{−1}(Z') p^{−r/2} )|
  ≤ C p^{−(k+1−q)/2} (1+|√pZ|+|√pZ'|)^N exp(−√(C″μ_0)√p|Z−Z'|) + O(p^{−∞}),
  with P^{(0)} = P the model kernel (3.62); in the Kähler case with E = ℂ (a_j = 2π, §4.1)
  P(Z,Z') = exp(−(π/2)|Z−Z'|² − π√−1 g^{TX}(JZ,Z')).
  [DLM state the bound even for the C^{m'}(X)-norm in x_0; I use only k = 0, q ≤ 2 and the supremum over x_0 ∈ X, i.e. the
  uniformity in the base point, which is part of the statement (X compact). Only κ(0) = 1 and the smoothness of κ in (x_0, Z) enter.]
- (Thm. 0.1/0.3) p^{−n}B_p(x) = 1 + O(1/p) uniformly on X (b_0 = Id), in the Kähler case.

Hypothesis check for our data: X is compact Kähler with Kähler form ω = (i/2π)R^h; g^{TX} := g_ω, J = complex structure, so
𝐉 = J; L holomorphic with Chern connection ∇ of h, so (√−1/2π)R^L = ω; E = ℂ; dv_X = ω^m/m! = dV; n = m, p = d. So P_d of F3 is the
DLM kernel. For Z, Z' ∈ T_{x_0}ℝX (x_0 ∈ ℝX), g_ω(JZ,Z') = ω(JZ,JZ') = ω(Z,Z') = 0 (F1(b)), hence
P(Z,Z') = exp(−(π/2)|Z−Z'|²_{g_ω}). The DLM frame (parallel transport of a vector of ℝL^d_{x_0} along radial geodesics, which stay
in ℝX by F1(a)) is a real unit frame of ℝL^d on B_ℝX(x_0,ε) by F2.

**I2 (Nazarov–Sodin, arXiv:1507.02017 = J. Math. Phys. Anal. Geom. 12 (2016)).**
- Thm. 1: let F be a continuous stationary centred Gaussian field on ℝ^m whose spectral measure ρ satisfies (ρ1) ∫|λ|⁴dρ < ∞,
  (ρ2) ρ has no atoms, (ρ3) ρ is not supported on a linear hyperplane. Then there is ν ≥ 0 such that for every bounded open
  convex S ∋ 0, N(F;RS)/vol(RS) → ν a.s. and in L¹ as R → ∞; ν > 0 under (ρ4), which holds whenever 0 ∈ spt ρ (NS16, App. C).
  Under a linear change of variables, ν(F∘T) = |det T| ν(F) for T ∈ GL_m(ℝ) (immediate from Thm. 1 applied with S and T S).
  For F = BF, ρ is the standard Gaussian measure: (ρ1)–(ρ4) hold and ν_BF > 0.
- Thm. 2 (local version, parametric Gaussian ensembles): let f_L, L ∈ ℒ ⊂ (0,∞) unbounded, be continuous centred Gaussian
  functions on an open U ⊂ ℝ^m with covariance K_L, normalized (K_L(x,x) = 1) and tame: for every compact Q ⊂ U,
  (a) liminf_L inf_{x∈Q} det C_{x,L} > 0, C_{x,L}(i,j) = L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x};
  (b) limsup_L max_{|α|≤2} sup_{x∈Q} L^{−2|α|}|∂^α_x∂^α_y K_L(x,y)|_{y=x}| < ∞;
  and for a.e. x ∈ U: (c) K_{x,L}(u,v) := K_L(x+u/L, x+v/L) → k_x(u−v) pointwise, and (d) the spectral measure of k_x has no atoms.
  Then ν̄(x) := ν(k_x) is measurable and locally bounded, and for every connected-component counting measure n_L of Z(f_L)
  (a Borel measure on U carried by Z(f_L) giving mass 1 to each component) and every φ ∈ C_c(U):
  lim_L E*| L^{−m}∫φ dn_L − ∫φ ν̄ dx | = 0 (E* = upper expectation).
- Thm. 3 (manifold version; re-read in `/tmp/lit/1507.02017.tex` at 08:26): X an m-dimensional C² manifold without boundary
  covered by countably many charts, (f_L) a parametric Gaussian ensemble of *functions* on X that is tame in every chart
  (equivalently, in the charts of one atlas). Then (i) there is a locally finite measure n_∞ with
  lim_L E*|L^{−m}∫φ dn_L − ∫φ dn_∞| = 0 for every φ ∈ C_0(X) and every choice of counting measures n_L; (ii) on each chart
  π : U → X, n_∞ = π_*(ν̄_π dx); (iii) for a volume vol_X compatible with the smooth structure, dn_∞ = 𝔫 dvol_X with
  𝔫(x) = ν̄_π(π^{−1}(x)) (dπ_*dx/dvol_X)(x), independent of the chart.
  How I use it: s_d is a section, not a function, and for d odd with ℝL non-trivial there is no global real frame; therefore §5
  applies Thm. 2 chart by chart with local real unit frames, which is exactly the content of Thm. 3 (ii)–(iii) and avoids the global
  trivialization. Identification of the local limit: in chart coordinates y the scaled covariance tends to e^{−|A_y(u−v)|²/2},
  A_y = G(y)^{1/2} (G = matrix of 𝐠), i.e. to the covariance of F_BF∘A_y; hence ν̄(y) = ν_BF det G(y)^{1/2}, 𝔫 ≡ ν_BF with respect
  to vol_𝐠, and n_∞ = ν_BF vol_𝐠. When ℝL^d is trivial (d even, or ℝL trivial), Thm. 3 itself applies to s_d/e for a global real
  unit frame e and gives E N_d = (ν_BF + o(1)) vol_𝐠(ℝX) d^{m/2} directly (φ ≡ 1, X = ℝX compact).
- Bulinskaya lemma (NS16 §5.3): for a C^{1+} centred Gaussian field with non-degenerate (f(x),∇f(x)) on an open set, a.s. 0 is not
  a critical value.

**I3 (Gaussian tools).**
- (G1, Gaussian isoperimetry; Sudakov–Tsirelson 1974, Borell 1975; NS09 Claim 9.) For the standard Gaussian measure γ on ℝ^D and
  a Borel set A with γ(A) ≥ Φ(a): γ({x : dist(x,A) < ρ}) ≥ Φ(a+ρ) for every ρ > 0.
- (G2, Cameron–Martin for symmetric sets.) If B = −B is Borel and a ∈ ℝ^D, then γ(a+B) ≥ e^{−|a|²/2}γ(B).
  Proof: γ(a+B) = e^{−|a|²/2}∫_B e^{⟨a,x⟩}dγ(x) = e^{−|a|²/2}∫_B cosh⟨a,x⟩ dγ(x) ≥ e^{−|a|²/2}γ(B).
- (G3, Gaussian correlation inequality; Royen arXiv:1408.1028, Latała–Matlak arXiv:1512.08776, Thm. 1.) For every centred Gaussian
  measure μ on ℝ^D and closed symmetric convex K_1, K_2 ⊂ ℝ^D: μ(K_1∩K_2) ≥ μ(K_1)μ(K_2); by induction μ(∩_{k≤M}K_k) ≥ Π_k μ(K_k).
- (G4, small balls.) A centred Gaussian measure μ on a separable Banach space E gives positive mass to every ball B(0,η):
  E = ∪_k B(x_k,η) for a countable dense set, so μ(B(x_k,η)) > 0 for some k, and by Anderson's inequality (valid for centred
  Gaussian measures on separable Banach spaces by finite-dimensional approximation) μ(B(0,η)) ≥ μ(B(x_k,η)).
  Applied below to E = C¹(B̄) (B a closed ball of ℝ^m) and the law of BF on it.
- (G5, convergence in law from convergence of covariances.) Let V ⊂ ℝ^m be a bounded open ball, k ≥ 0, s := k+⌊m/2⌋+1. Let f_j be
  centred Gaussian fields with C^∞ paths near V̄ whose covariances satisfy sup_j max_{|α|≤s} sup_{V×V}|∂^α_u∂^α_vK_j| < ∞ and
  K_j → K pointwise. Then f_j → f in law in C^k(V̄), where f is the centred Gaussian field with covariance K. Proof:
  E‖f_j‖²_{H^s(V)} = Σ_{|α|≤s}∫_V ∂^α_u∂^α_vK_j(u,u)du is bounded, so (Chebyshev and the compact embedding H^s(V) ⊂⊂ C^k(V̄),
  s > k+m/2) the laws are tight in C^k(V̄); finite-dimensional distributions converge (Gaussian vectors with converging
  covariances), and they determine laws on C^k(V̄).
- (G6, Portmanteau for lower semicontinuous functionals.) If X_j → X in law in a metric space and Ψ is lower semicontinuous and
  bounded below, then liminf E Ψ(X_j) ≥ E Ψ(X).

## 3. L0 (normalization and local limit) — VALID

*Proof.* Fix x_0 ∈ ℝX and a 𝐠-orthonormal basis (ε_1,…,ε_m) of T_{x_0}ℝX. Then f_j := √π ε_j is g_ω-orthonormal and, by F1(c),
(f_1,…,f_m,Jf_1,…,Jf_m) is a g_ω-orthonormal basis of T_{x_0}X; use it as the coordinate basis in I1. Put
x_u := exp_{x_0}(Σ_j u_jε_j/√d) (u ∈ ℝ^m; rescaled 𝐠-normal coordinates). By F1(d) this point has DLM coordinates
Z(u) = (u/√(πd), 0) ∈ ℝ^m × ℝ^m. Let e be the DLM frame built from a unit vector of ℝL^d_{x_0}; by F2 it is a real unit frame of
ℝL^d on B_ℝX(x_0,ε), and any real unit frame on a connected neighbourhood of x_0 is ±e, which does not change the covariance
c_d(u,v) := d^{−m}E[(s_d/e)(x_u)(s_d/e)(x_v)]. By F3, c_d(u,v) = d^{−m}P_d(Z(u),Z(v)) (P_d read in the DLM trivialization).

Fix R > 0 and q ∈ ℕ; for d ≥ R²/(πε²), |Z(u)| ≤ ε when |u| ≤ R. Apply I1 (Thm. 3.18′, k = 0). Since ∂_u = (πd)^{−1/2}∂_Z on these
directions, for |α|+|α'| = j ≤ q and |u|,|v| ≤ R:
|∂^α_u∂^{α'}_v[c_d(u,v) − P(√d Z(u), √d Z(v)) κ^{−1}(Z(v))]| ≤ (πd)^{−j/2}[C d^{−(1−j)/2}(1+2R)^N + C_l d^{−l}] ≤ C'(1+2R)^N d^{−1/2}.
Here P(√dZ(u),√dZ(v)) = exp(−(π/2)·|u−v|²/π) = e^{−|u−v|²/2} (no phase on T_{x_0}ℝX, I1), and κ^{−1}(Z(v)) − 1 = O(R/√d) together
with its v-derivatives, uniformly in x_0 (κ is smooth in (x_0,Z) and κ(0) = 1). Hence
sup_{x_0∈ℝX} ‖c_d − e^{−|u−v|²/2}‖_{C^q(B_R×B_R)} ≤ C(R,q) d^{−1/2} → 0.
With the normalization √(B_d(x_u)B_d(x_v)) instead of d^m: B_d(x_u)/d^m = c_d(u,u) → 1 in C^q(B_R) uniformly in x_0, so the
limit is the same. ∎

*Kostlan case.* X = ℂP^m, L = O(1), h_FS. In an affine chart the Kähler form of 𝐠 = πg_ω is (i/2)∂∂̄log(1+|z|²); at real points
and real directions its metric is ds² = [|dx|²(1+|x|²) − (x·dx)²]/(1+|x|²)², which is the pull-back of the round metric of 𝕊^m
under x ↦ (1,x)/√(1+|x|²). So 𝐠|_{ℝP^m} is the round metric of 𝕊^m/{±1} and vol_𝐠(ℝP^m) = vol(𝕊^m)/2. Consistency check: the
Kostlan covariance of two points at round distance θ is cos^d θ, and cos^d(|u−v|/√d) → e^{−|u−v|²/2}.

## 4. L1 (lower tail at speed d^{m/2}) — VALID

The proof is the lower-deviation half of the NS09 concentration argument, localized at scale d^{−1/2}. Ingredients: a
deterministic "stable tube" count that survives sup-norm perturbations (4.1); a localized Parseval–Bernstein inequality for
holomorphic sections (4.2); a uniform lower bound for the mean of the truncated stable count, from L0 and NS16 Thm. 1 (4.3–4.4);
Gaussian isoperimetry (4.5).

### 4.1 Stable tubes (deterministic)

For Q ⊂ ℝ^m bounded open and f ∈ C(Q̄), N(f;Q) is the number of components of Z(f)∩Q̄ contained in Q. (If f is defined on an open
U ⊃ Q̄, these are exactly the components of Z(f) contained in Q: a component C of Z(f)∩Q̄ with C ⊂ Q is compact, hence — components
of a compact space being quasi-components — contained in a set E clopen in Z(f)∩Q̄ with E ⊂ Q; such E is clopen in Z(f), so the
component of Z(f) through C lies in E ⊂ Q and therefore equals C. The converse is clear. The same holds on a manifold.)

**Definition.** Let f ∈ C¹(Q̄) and μ, κ > 0. A *(μ,κ)-tube* of f in Q is a connected component W of {x ∈ Q : |f(x)| < μ} with
(T1) W̄ ⊂ Q, (T2) |∇f| > κ on W̄, (T3) Z(f)∩W ≠ ∅. N^st_{μ,κ}(f;Q) := number of (μ,κ)-tubes (in ℕ∪{∞}).

**Lemma 4.1.** Let W be a (μ,κ)-tube of f in Q.
(a) |f| = μ on ∂W.
(b) If g ∈ C(Q̄) and sup_{W̄}|g| < μ, then Z(f+g)∩W ≠ ∅, and every component of Z(f+g)∩Q̄ meeting W̄ is contained in W. Hence, if
sup_{Q̄}|g| < μ, distinct tubes of f contain disjoint non-empty families of components of Z(f+g)∩Q̄ contained in Q, and
N(f+g;Q) ≥ N^st_{μ,κ}(f;Q). In particular N(f;Q) ≥ N^st_{μ,κ}(f;Q).
(c) (Monotonicity) N^st_{μ',κ'}(f;Q) ≥ N^st_{μ,κ}(f;Q) for μ' ≤ μ, κ' ≤ κ.
(d) (Lower semicontinuity) If f_j → f in C¹(Q̄), then liminf_j N^st_{μ,κ}(f_j;Q) ≥ N^st_{μ,κ}(f;Q).
(e) (Exhaustion) If f is C¹ near Q̄ and 0 is a regular value of f on Q̄, then N(f;Q) < ∞ and N^st_{μ,μ}(f;Q) = N(f;Q) for all
small μ > 0.

*Proof.* (a) A point y ∈ ∂W lies in Q (T1); if |f(y)| < μ, a small ball around y lies in {|f| < μ}∩Q and meets W, so y ∈ W,
impossible for an open W. So |f(y)| = μ by continuity.

(b) V := ∇f/|∇f|² is continuous on an open O with W̄ ⊂ O ⊂ Q (T1, T2). Take x_0 ∈ Z(f)∩W (T3). By Peano's theorem ẋ = V(x),
x(0) = x_0 has a solution, along which d/dt f(x(t)) = 1, i.e. f(x(t)) = t. While |t| < μ the trajectory is a connected subset of
{|f| < μ}∩Q containing x_0, hence lies in W ⊂ W̄ (compact in O), so it extends to t ∈ (−μ,μ). For sup_{W̄}|g| < μ' < μ,
(f+g)(x(±μ')) has the sign ±, so f+g vanishes on the trajectory, inside W. By (a), |f+g| ≥ μ − sup|g| > 0 on ∂W; so for a component C
of Z(f+g)∩Q̄ meeting W̄, C∩W̄ = C∩W is closed and open in C, whence C ⊂ W. Tubes are disjoint, which gives the rest.

(c) For a (μ,κ)-tube W pick x_0 ∈ Z(f)∩W and let W' be the component of {|f| < μ'}∩Q containing x_0. Then W' ⊂ W, so W' satisfies
(T1)–(T3) for (μ',κ'), and distinct W give distinct W'.

(d) Let W be a tube of f and F_μ := {x ∈ Q̄ : |f(x)| ≤ μ}. *Claim: W̄ is relatively open in F_μ.* At points of W this is clear. At
y ∈ ∂W we have |f(y)| = μ (say f(y) = μ) and ∇f(y) ≠ 0, so by the implicit function theorem there is an open box B ∋ y, B ⊂ Q, in
which (after a rotation) {f < μ}∩B = {x_m < ψ(x')}∩B with ψ ∈ C¹, and f > −μ on B; thus F_μ∩B is the closure in B of the connected
set {f < μ}∩B, which is contained in {|f| < μ}∩Q and meets W, hence lies in W; so F_μ∩B ⊂ W̄. Therefore F' := F_μ∖W̄ is closed and
3δ_0 := dist(W̄, F'∪∂Q) > 0. Other tubes W'' of f lie in F' (they avoid ∂W by (a)). By compactness there are η > 0 and
δ ∈ (0,δ_0) with |f| ≥ μ+2η on K_δ := {x ∈ Q̄ : dist(x,W̄) = δ} (K_δ ∩ F_μ = ∅) and |∇f| ≥ κ+2η on N̄_δ := {dist(·,W̄) ≤ δ}. Let j be so
large that ‖f_j − f‖_{C¹(Q̄)} < min(η, μ). By (b) (g = f_j − f) there is x_j ∈ Z(f_j)∩W; let W_j be the component of
{|f_j| < μ}∩Q containing x_j. W_j is connected, meets {dist(·,W̄) < δ} and misses K_δ (there |f_j| > μ+η), so W_j ⊂ {dist(·,W̄) < δ};
hence W̄_j ⊂ N̄_δ ⊂ Q, |∇f_j| > κ+η on W̄_j, x_j ∈ Z(f_j)∩W_j: W_j is a (μ,κ)-tube of f_j. Doing this simultaneously for finitely
many distinct tubes of f (with δ smaller than half their mutual distances, which are ≥ 3δ_0 > 0) produces distinct tubes of f_j.

(e) Choose an open U' ⊃ Q̄ on which f is C¹ with 0 a regular value; Z(f)∩U' is a C¹ hypersurface. If there were infinitely many
components Γ_i ⊂ Q of Z(f), points x_i ∈ Γ_i would accumulate at some x ∈ Z(f)∩Q̄; near x, Z(f) is a single connected C¹ graph
(implicit function theorem), so two of the x_i would lie in the same component — contradiction. So N(f;Q) < ∞. Each component
Γ ⊂ Q is compact and open in Z(f)∩U', so (Z(f)∩Q̄)∖Γ is closed and at positive distance from Γ. Choose δ > 0 such that the sets
N̄_{2δ}(Γ) := {dist(·,Γ) ≤ 2δ} are pairwise disjoint, contained in Q, disjoint from (Z(f)∩Q̄)∖Γ, and |∇f| ≥ 2κ_Γ > 0 on N̄_{2δ}(Γ).
f has no zero on the compact set {dist(·,Γ) = δ}, so |f| ≥ 2μ_Γ > 0 there. For μ < min(2μ_Γ, 2κ_Γ), the component of {|f| < μ}∩Q
containing Γ cannot cross {dist(·,Γ) = δ}, so its closure lies in N̄_δ(Γ) ⊂ Q, and it is a (μ,μ)-tube; different Γ give different
tubes. Hence N^st_{μ,μ}(f;Q) ≥ N(f;Q) for small μ, and (b) gives equality. ∎

### 4.2 Localized Parseval–Bernstein inequality

**Lemma 4.2 (sub-mean-value at scale d^{−1/2}).** There are C_0, d_0 depending only on (X,L,h) such that for d ≥ d_0, every
h ∈ H⁰(X,L^d) and every x ∈ X: |h(x)|²_{h^d} ≤ C_0 d^m ∫_{B_X(x,d^{−1/2})} |h|²_{h^d} dV (B_X: g_ω-geodesic ball).

*Proof.* Cover X by finitely many holomorphic charts z_a : V_a → ℂ^m with holomorphic frames e_a of L, |e_a|²_h = e^{−φ_a}, and
compact K_a ⊂ V_a with ∪K_a = X; there are r_1 > 0, A, c_g, C_g, c_V > 0 such that for x ∈ K_a the coordinate ball
{|z_a − z_a(x)| < r_1} lies in V_a, ‖φ_a‖_{C³} ≤ A on it, c_g|dz|² ≤ g_ω ≤ C_g|dz|² and dV ≥ c_V dλ there. For x ∈ K_a and
w = z_a − z_a(x), let Q_x(w) := φ_a(x) + 2Σ_j∂_jφ_a(x)w_j + Σ_{j,k}∂_j∂_kφ_a(x)w_jw_k (a holomorphic polynomial). Taylor's formula
gives |φ_a(x+w) − Re Q_x(w)| ≤ C_1|w|² for |w| < r_1 (the remaining quadratic part is the Hermitian form Σ∂_j∂̄_kφ_a w_jw̄_k). Write
h = F e_a^{⊗d} with F holomorphic and put G := F e^{−dQ_x/2}, holomorphic, with |G|² = |h|²_{h^d} e^{d(φ_a − Re Q_x)} and
|G(0)|² = |h(x)|². Since |G|² is plurisubharmonic, for ρ := d^{−1/2}/√C_g (≤ r_1 for d ≥ d_0):
|h(x)|² ≤ (λ(B_ρ))^{−1}∫_{B_ρ}|G|²dλ ≤ (λ(B_ρ))^{−1}e^{C_1dρ²}∫_{B_ρ}|h|²_{h^d}dλ ≤ C_0 d^m ∫_{B_X(x,d^{−1/2})}|h|²_{h^d}dV,
because the coordinate ball B_ρ lies in B_X(x,d^{−1/2}), λ(B_ρ) = c_m C_g^{−m} d^{−m} and dλ ≤ dV/c_V. ∎

**Corollary 4.3 (localized Parseval–Bernstein).** Let 0 < a ≤ b. There are C_1' and d_0' such that for d ≥ d_0' and every family 𝒬 of
pairwise disjoint subsets of ℝX, each containing a 𝐠-ball of radius a d^{−1/2} and contained in a 𝐠-ball of radius b d^{−1/2}:
Σ_{Q∈𝒬} sup_{x∈Q̄}|h(x)|²_{h^d} ≤ C_1' d^m ‖h‖² for every h ∈ H⁰(X,L^d).

*Proof.* Pick x_Q ∈ Q̄ with |h(x_Q)| = sup_{Q̄}|h|. By Lemma 4.2, Σ_Q|h(x_Q)|² ≤ C_0d^m M ‖h‖², where M bounds the number of balls
B_X(x_Q,d^{−1/2}) containing a given point y ∈ X. If y lies in such balls for Q ∈ 𝒬_y, all x_Q (Q ∈ 𝒬_y) are within g_ω-distance
2d^{−1/2} of each other, hence (ℝX is a compact embedded submanifold, so its intrinsic distance is ≤ C × the ambient one at small
scales) within 𝐠-distance C'd^{−1/2} on ℝX; so all Q ∈ 𝒬_y lie in one 𝐠-ball of ℝX of radius (C'+2b)d^{−1/2}, and they are disjoint
and contain balls of radius ad^{−1/2}. Volume comparison on ℝX at small scales gives #𝒬_y ≤ C((C'+2b)/a)^m =: M. ∎

In NS09 the corresponding inputs are the L²-normalization (Parseval) and the Bernstein-type inequality for spherical harmonics; here
Corollary 4.3 says that a holomorphic section of unit L² norm can be large (in the normalization d^{−m/2}|·|) on only O(1) cells of
size d^{−1/2}. Nothing about the Bergman kernel beyond the local Kähler potential is used.

### 4.3 Cells and the uniform local limit

Fix charts φ_i : U_i → ℝ^m of ℝX (1 ≤ i ≤ I) with φ_i(U_i) ⊃ [−2,2]^m such that the compact sets C_i := φ_i^{−1}([−1,1]^m) cover
ℝX. Put P_i := C_i∖∪_{i'<i}C_{i'}, P_i° its interior in ℝX, G_i(y) the matrix of 𝐠 in the chart φ_i at φ_i^{−1}(y), and
𝒜 := {G_i(y)^{1/2} : i ≤ I, y ∈ [−1,1]^m}, a compact set of positive definite matrices. For K ≥ 1 let Q_K := (−K/2,K/2)^m.
A *cell of degree d* is a set Q = φ_i^{−1}(c + d^{−1/2}Q_K) with c ∈ d^{−1/2}Kℤ^m and φ_i^{−1}(c + d^{−1/2}Q̄_K) ⊂ P_i°; 𝒬_d is the set
of cells (pairwise disjoint). For Q ∈ 𝒬_d put p_Q := φ_i^{−1}(c), A_Q := G_i(c)^{1/2} ∈ 𝒜, and
f_Q(u) := d^{−m/2}(s_d/e_Q)(φ_i^{−1}(c + u/√d)) (u near Q̄_K), with e_Q the DLM real unit frame at p_Q (§3), which covers Q̄ for d large;
another real unit frame gives ±f_Q. Elementary facts, for fixed K and d → ∞:
(i) #𝒬_d ≤ C_4K^{−m}d^{m/2}; (ii) each cell contains a 𝐠-ball of radius a_K d^{−1/2} and lies in one of radius b_K d^{−1/2};
(iii) vol_𝐠(ℝX∖∪𝒬_d) → 0; (iv) d^{m/2}vol_𝐠(Q) = det(A_Q)K^m(1+o(1)) uniformly in Q ∈ 𝒬_d.
For (iii): ∂P_i ⊂ ∪_{i'}φ_{i'}^{−1}(∂[−1,1]^m) is null, and a point of P_i° whose image avoids the (null) union over d of the grid
hyperplanes lies in a cell of degree d for all large d (the grid cube through it shrinks into the open set φ_i(P_i°)); dominated
convergence. (iv) is continuity of G_i.

**Lemma 4.4 (uniform local limit on cells).** If d_j → ∞, Q_j ∈ 𝒬_{d_j} and A_{Q_j} → A, then f_{Q_j} → F∘A in law in C²(Q̄_K).

*Proof.* Let E_p(w) := exp_p(Σ_j w_jε_j(p)), with (ε_j(p)) the 𝐠-Gram–Schmidt orthonormalization of the chart vectors ∂/∂y_j at p;
(y,p) ↦ E_p^{−1}(φ_i^{−1}(y)) is smooth near the diagonal. For a cell Q put Θ_Q(y) := E_{p_Q}^{−1}(φ_i^{−1}(y)) and
Ψ_Q(u) := √d Θ_Q(c + u/√d) = B_Q u + d^{−1/2}R_Q(u), where B_Q := DΘ_Q(c) and ‖R_Q‖_{C^q(|u|≤K√m)} ≤ C uniformly in Q (bounded
second and higher derivatives). Since dE_p(0) is a 𝐠-isometry, B_Q^T B_Q = G_i(c) = A_Q², so |B_Q w| = |A_Q w|. The covariance of
f_Q is k_Q(u,v) = c_d^{(p_Q)}(Ψ_Q(u),Ψ_Q(v)), where c_d^{(p)} is the normalized covariance of §3 at the base point p. By L0 (uniform in
the base point) and the chain rule, ‖k_Q(u,v) − e^{−|Ψ_Q(u)−Ψ_Q(v)|²/2}‖_{C^q(Q̄_K×Q̄_K)} → 0 uniformly in Q ∈ 𝒬_d, and
e^{−|Ψ_Q(u)−Ψ_Q(v)|²/2} − e^{−|A_Q(u−v)|²/2} → 0 in C^q, uniformly. Along the sequence, k_{Q_j} → e^{−|A(u−v)|²/2} in C^q, the
covariance of F∘A. Apply G5 on a ball V ⊃ Q̄_K with q ≥ 2(⌊m/2⌋+3) and restrict to Q̄_K. ∎

### 4.4 The mean of the truncated stable count

**Lemma 4.5.** For every ε ∈ (0,ν) there are K, μ, T, d_1 such that for d ≥ d_1:
E S_d ≥ (ν − ε)V_d, where S_d := Σ_{Q∈𝒬_d} min(N^st_{μ,μ}(f_Q;Q_K), T).

*Proof.* Step 1 (choice of K). N(F∘A;Q_K) = N(F;AQ_K) and AQ_K = K·(AQ_1) with AQ_1 bounded, open, convex, ∋ 0; by I2 (Thm. 1),
E N(F;AQ_K) = (ν + o(1))det(A)K^m as K → ∞ for each A. Uniformity over the compact 𝒜: if B(0,r) ⊂ S ⊂ B(0,R) with S convex and
‖T^{−1} − I‖ ≤ θr/R, then TS ⊃ (1−θ)S (for x ∈ S, (1−θ)T^{−1}x ∈ (1−θ)S + θB(0,r) ⊂ S). Applying this to S = A_0Q_1 and T = AA_0^{−1}
for A near A_0 gives N(F;AQ_K) ≥ N(F;(1−θ)K·A_0Q_1), and det A ≤ (1+θ')^m det A_0; covering 𝒜 by finitely many such
neighbourhoods yields K_0 with E N(F;AQ_K) ≥ (ν − ε/4)det(A)K^m for all A ∈ 𝒜 and K ≥ K_0. Fix such a K.

Step 2 (choice of μ, T). For A ∈ 𝒜 let g_{μ,T}(A) := E min(N^st_{μ,μ}(F∘A;Q_K), T). (F∘A, ∇(F∘A)) is non-degenerate, so a.s. 0 is a
regular value of F∘A (Bulinskaya, I2), and by Lemma 4.1(c),(e), N^st_{μ,μ}(F∘A;Q_K) ↑ N(F∘A;Q_K) a.s. as μ ↓ 0. Monotone convergence
in μ and then in T gives sup_{μ,T} g_{μ,T}(A) = E N(F;AQ_K) ≥ (ν − ε/4)det(A)K^m, so there are μ_A, T_A with
g_{μ_A,T_A}(A) > (ν − ε/2)det(A)K^m. Each g_{μ,T} is lower semicontinuous on 𝒜: if A_j → A then F∘A_j → F∘A in C¹(Q̄_K) for every
sample, and Lemma 4.1(d) with Fatou's lemma applies. So {A' : g_{μ_A,T_A}(A') > (ν − ε/2)det(A')K^m} is an open neighbourhood of A;
extract a finite subcover A_1,…,A_r and put μ := min μ_{A_k}, T := max T_{A_k}. By Lemma 4.1(c), g_{μ,T}(A) > (ν − ε/2)det(A)K^m for
all A ∈ 𝒜.

Step 3 (transfer to degree d). There is d_1' such that E min(N^st_{μ,μ}(f_Q;Q_K),T) ≥ (ν − 3ε/4)det(A_Q)K^m for all d ≥ d_1' and
Q ∈ 𝒬_d. Otherwise there are d_j → ∞ and Q_j ∈ 𝒬_{d_j} violating it, and, after extraction, A_{Q_j} → A ∈ 𝒜. The functional
Ψ(f) := min(N^st_{μ,μ}(f;Q_K),T) is lower semicontinuous and bounded on C¹(Q̄_K) (Lemma 4.1(d)); by Lemma 4.4 and G6,
liminf_j E Ψ(f_{Q_j}) ≥ E Ψ(F∘A) = g_{μ,T}(A) > (ν − ε/2)det(A)K^m, contradicting E Ψ(f_{Q_j}) < (ν − 3ε/4)det(A_{Q_j})K^m.

Step 4 (summation). By Step 3 and facts (iii), (iv) of §4.3, E S_d ≥ (ν − 3ε/4)K^m Σ_Q det(A_Q) =
(ν − 3ε/4)(1+o(1))d^{m/2}vol_𝐠(∪𝒬_d) ≥ (ν − ε)V_d for d ≥ d_1. ∎

### 4.5 Conclusion: the NS09 lower-deviation step

Identify ℝH⁰_d with ℝ^{D_d} through the basis (S_j); s_d corresponds to a standard Gaussian vector ξ. Fix ε ∈ (0,ν) and take
K, μ, T, d_1 from Lemma 4.5. For ξ ∈ ℝ^{D_d} let S(ξ) := Σ_Q min(N^st_{μ,μ}(f_Q(ξ);Q_K),T), where f_Q(ξ) depends linearly and
continuously on ξ with values in C¹(Q̄_K). By Lemma 4.1(d), S is lower semicontinuous, so 𝒜_d := {ξ : S(ξ) > (ν − 2ε)V_d} is open.

(1) *Mass of 𝒜_d.* S ≤ T·#𝒬_d, so (reverse Markov) (ν − ε)V_d ≤ E S ≤ (ν − 2ε)V_d + T·#𝒬_d·γ(𝒜_d); with (i),
γ(𝒜_d) ≥ εV_d/(T#𝒬_d) ≥ ε vol_𝐠(ℝX)K^m/(TC_4) =: p_0 > 0, independent of d.

(2) *Robustness.* Let ρ² := εμ²V_d/(T C_1''), with C_1'' the constant of Corollary 4.3 for the cells (a = a_K, b = b_K) in the form
Σ_Q sup_{Q̄_K}|h_Q|² ≤ C_1''‖h‖², where h_Q(u) := d^{−m/2}(h/e_Q)(φ_i^{−1}(c+u/√d)) (note |h_Q| = d^{−m/2}|h|_{h^d}). Let ξ ∈ 𝒜_d and
|η| < ρ, and let h be the section with coefficients η, so ‖h‖ = |η|. The set of "bad" cells {Q : sup_{Q̄_K}|h_Q| ≥ μ} has at most
C_1''|η|²/μ² < εV_d/T elements. For every other cell, Lemma 4.1(b) (applied to f_Q(ξ) and g = h_Q) shows that the cell contains at
least min(N^st_{μ,μ}(f_Q(ξ);Q_K),T) distinct components of Z(s_d(ξ+η))∩ℝX contained in it (via the chart homeomorphism
Q̄_K → Q̄ and the remark at the start of §4.1). Cells are disjoint, so
N_d(ξ+η) ≥ S(ξ) − T·#{bad cells} > (ν − 2ε)V_d − εV_d = (ν − 3ε)V_d.

(3) *Isoperimetry.* Thus {N_d < (ν − 3ε)V_d} ⊂ ℝ^{D_d}∖(𝒜_d)_ρ, where (𝒜_d)_ρ := {dist(·,𝒜_d) < ρ} is open; this complement is
closed, so the bound below is a bound for the outer probability. By G1, γ((𝒜_d)_ρ) ≥ Φ(Φ^{−1}(p_0) + ρ), hence
P*{N_d < (ν − 3ε)V_d} ≤ 1 − Φ(Φ^{−1}(p_0) + ρ) ≤ exp(−(ρ − |Φ^{−1}(p_0)|)²/2) ≤ exp(−c d^{m/2})
for d large, since ρ² = c_2d^{m/2} with c_2 = εμ²vol_𝐠(ℝX)/(TC_1'') > 0. Replacing ε by ε/3 and enlarging C to cover the finitely many
small d gives L1 for all d ≥ 1. ∎

**Remarks.** (a) No sign, decay or finite-range property of the covariance is used; from the kernel only L0 (leading-order
near-diagonal behaviour in C^q, uniform in the base point, including d^{−m}B_d → 1) enters, through Lemma 4.4. Corollary 4.3 uses
only holomorphy and the local Kähler potential. (b) The speed is the number of cells, d^{m/2}, not the dimension D_d ≍ d^m: in
the coefficient norm, the admissible perturbation radius is ρ ≍ d^{m/4} = √(#cells) (equivalently ≍ d^{−m/4} in the normalized L²
norm ‖·‖/√D_d); a naive transcription of NS09 with a radius of order √D_d would claim speed d^m, which L3 shows to be false.
(c) The constants depend on (X,c_X,L,c_L,h) and ε only.

## 5. L2 (mean) — VALID

*Measurability.* For d ≥ d_0, L0 shows that in rescaled normal coordinates the covariance of (f(0), ∇_u f(0)), f = d^{−m/2}s_d/e,
tends to I_{m+1} uniformly in the base point; so (f, ∇f) is non-degenerate and, by Bulinskaya (I2) in finitely many charts, the set
R_d := {ξ : 0 is a regular value of s_d(ξ)|_ℝX} has full measure. R_d is open (ℝX compact), and on R_d the isotopy type of
Z(s_d(ξ))∩ℝX, hence N_d, is locally constant. So N_d is a.s. finite and measurable (completed measure); outer and ordinary
probabilities agree for d ≥ d_0.

*Lower bound.* By L1, E N_d ≥ (ν − ε)V_d (1 − Ce^{−cd^{m/2}}), so liminf_d E N_d/V_d ≥ ν.

*Upper bound (NS16, Thm. 2, chart by chart).* Take finitely many charts φ_i : U_i → ℝ^m of ℝX with U_i contractible (geodesic balls)
and a partition of unity (χ_i), χ_i ∈ C_c(U_i). On U_i fix a real unit frame ε_i of ℝL (U_i contractible) and put, with L := √d
(d ≥ d_0 — a countable set accumulating only at +∞, as NS16 require),
f_{L,i} := [(s_d/ε_i^{⊗d})/√B_d]∘φ_i^{−1} on φ_i(U_i) ⊂ ℝ^m.
These are normalized continuous Gaussian functions (B_d > 0 for d ≥ d_0 by I1). Tameness on every compact Q ⊂ φ_i(U_i): exactly as in
Lemma 4.4 (with c := y ∈ Q, and the normalization √B_d, which changes nothing in the limit by §3), the scaled kernels
K_{y,L}(u,v) = K_L(y+u/L, y+v/L) converge in C^q on compacts, uniformly in y ∈ Q, to k_y(u−v) := e^{−|A_y(u−v)|²/2}, A_y := G_i(y)^{1/2}.
Hence (a) C_{y,L} = (∂_{u_i}∂_{v_j}K_{y,L}(0,0)) → G_i(y), whose determinant is ≥ c_Q > 0 on Q; (b) the second-order quantities in
‖K_L‖_{L,Q,2} converge, so they are bounded; (c) holds at every y; (d) the spectral measure of k_y is a non-degenerate Gaussian
measure, without atoms. So I2 (Thm. 2) applies, with ν̄_i(y) = ν(F∘A_y) = ν det G_i(y)^{1/2} (I2, Thm. 1 and the GL_m-rule).
For ξ ∈ R_d choose one point x_Γ on each component Γ of Z(s_d)∩ℝX and let n_d := Σ_Γ δ_{x_Γ}. For chart i, each component Γ' of
Z(f_{L,i}) lies in a unique Γ (Z(f_{L,i}) = φ_i(Z(s_d)∩U_i)); put y_{Γ'} := φ_i(x_Γ) if x_Γ ∈ φ_i^{−1}(Γ'), and any point of Γ'
otherwise. Then n_{L,i} := Σ_{Γ'}δ_{y_{Γ'}} is a connected-component counting measure of f_{L,i} (components cannot accumulate at
interior points where 0 is a regular value), and (φ_i)_*(n_d|_{U_i}) ≤ n_{L,i}. Hence
N_d = Σ_i ∫χ_i dn_d ≤ Σ_i ∫(χ_i∘φ_i^{−1}) dn_{L,i}, and by I2 (Thm. 2) and subadditivity of E*,
limsup_d d^{−m/2}E N_d ≤ Σ_i ∫ (χ_i∘φ_i^{−1})(y) ν det G_i(y)^{1/2} dy = ν Σ_i ∫_{ℝX} χ_i dvol_𝐠 = ν vol_𝐠(ℝX).
So E N_d = (ν + o(1))vol_𝐠(ℝX)d^{m/2}.

*The relative form.* Given ε ∈ (0,1), put η := εν/3, so (1−ε)(ν+η) ≤ ν − η. For d ≥ d_3, E N_d ≤ (ν+η)V_d, hence
{N_d < (1−ε)E N_d} ⊂ {N_d < (ν−η)V_d}, whose probability is ≤ C exp(−c d^{m/2}) by L1. ∎

## 6. L3 (exponential lower bounds for minimal topologies; no sign condition) — VALID

Let τ be a smooth section of ℝL transversal to 0 and Σ := Z(τ) (possibly empty). For d odd the claim is
P{Z(s_d)∩ℝX ≅ Σ} ≥ e^{−C″d^{m/2}}; for d even, P{N_d = 0} ≥ e^{−C″d^{m/2}}; if ℝL is trivial, take τ nowhere zero (Σ = ∅) and the
odd-d case gives P{N_d = 0} too. I prove more: with probability ≥ e^{−C″d^{m/2}}, Z(s_d)∩ℝX is a normal graph over Σ inside the
tube of radius A d^{−1/2}, in particular isotopic to Σ (d odd), resp. empty (d even or Σ = ∅).

### 6.1 The target section σ_d

*Profile.* Let t_0 > 0 be such that the normal exponential map of Σ is a diffeomorphism from {|v| < 2t_0} ⊂ NΣ onto the tube
T_{2t_0} := {dist(·,Σ) < 2t_0}. On T_{2t_0} there is a smooth section ϑ of ℝL with |ϑ| = dist(·,Σ) and ϑ/τ > 0 off Σ: in a local
real unit frame e with τ = a e, put ϑ := t e with t the signed normal coordinate, positive on the side where a > 0 (a vanishes on
T_{2t_0} only on Σ, transversally); ϑ does not depend on the sign of e. For odd d put ϑ_d := ϑ⊗e^{⊗(d−1)}, u_d := (τ/|τ|)⊗e^{⊗(d−1)}
off Σ (both independent of the local frame), and let χ ∈ C^∞(ℝ) be odd, non-decreasing, χ = sign on {|s| ≥ 1}, χ' > 0 on (−1,1).
Define the smooth real section Π_d of ℝL^d by Π_d := (χ(√d|ϑ_d|)/|ϑ_d|)ϑ_d on T_{2t_0} (smooth because χ(s)/s is smooth and even)
and Π_d := u_d off T_{t_0} (the two definitions agree on T_{2t_0}∖T_{t_0} once d ≥ t_0^{−2}). For even d (or Σ = ∅) let Π_d := e^{⊗d}
for any local real unit frame e (well defined). Always |Π_d| ≤ 1, and |Π_d| = 1 off the band T_{d^{−1/2}}.

*Bergman smoothing.* σ_d := ∫_{ℝX} P_d(·,y)Π_d(y) dvol_𝐠(y) ∈ ℝH⁰_d, i.e. σ_d = Σ_j a_jS_j with a_j = ∫_{ℝX} h^d(Π_d,S_j)dvol_𝐠 ∈ ℝ.

(E1) ‖σ_d‖² ≤ C_8 d^{m/2}. Indeed ‖σ_d‖² = Σ_ja_j² = ∫∫ h^d(P_d(y',y)Π_d(y),Π_d(y'))dvol(y)dvol(y') ≤ vol(ℝX)·sup_{y'}∫_{ℝX}|P_d(y',y)|dvol(y),
and for fixed y', |P_d(y',y)| ≤ C_l d^{−l} for dist(y,y') ≥ ε (I1, Prop. 3.1), while for y = exp_{y'}(Z) ∈ ℝX, |Z| ≤ ε, I1 (Thm. 3.18′
at x_0 = y', k = q = 0) gives d^{−m}|P_d(0,Z)| ≤ C e^{−(π/2)d|Z|²} + C d^{−1/2}(1+√d|Z|)^N e^{−c√d|Z|} + C_l d^{−l}; integrating over the
m-dimensional ball gives ∫|P_d(y',y)|dvol(y) ≤ C d^m·d^{−m/2}.

(E2) Local profile. For x ∈ ℝX let x_v := exp_x(Σv_jε_j/√d) (§3), e the DLM real frame at x, π_x(v) := (Π_d/e)(x_v) ∈ [−1,1],
F_σ(u) := d^{−m/2}(σ_d/e)(x_u) and M_x(u) := ∫_{|v|≤ε'√d} e^{−|u−v|²/2}π_x(v)dv. Then
sup_{x∈ℝX} sup_{|u|≤1}(|F_σ(u) − M_x(u)| + |∇F_σ(u) − ∇M_x(u)|) ≤ C d^{−1/2}.
Proof: split ∫_{ℝX}P_d(x_u,y)Π_d(y)dvol(y) into y ∉ B(x,ε') (contributes O(d^{−l}) with one derivative, I1 Prop. 3.1) and
y = x_v, |v| ≤ ε'√d, where dvol = d^{−m/2}J_x(v/√d)dv with J_x = 1 + O(|·|) and, by I1 (k = 0, q ≤ 1),
d^{−m}P_d(x_u,x_v) = e^{−|u−v|²/2}κ^{−1}(v/√(πd)) + E_d(u,v), |E_d| + |∇_uE_d| ≤ Cd^{−1/2}(1+|u|+|v|)^N e^{−c|u−v|} + C_ld^{−l}.
The errors integrate to O(d^{−1/2}) (take l > m/2 for the last term over the ball |v| ≤ ε'√d).

(E3) Profile estimates. Let A ≥ 2 be such that ∫_{|v|>A−1}e^{−|v|²/2}dv ≤ (2π)^{m/2}/4, and c_A := (2π)^{(m−1)/2}e^{−(A+1)²/2}/2.
(i) If dist(x,Σ) ≥ A d^{−1/2} (always, for d even or Σ = ∅): for |v| ≤ A−1, dist(x_v,Σ) ≥ d^{−1/2}, so π_x(v) = s_x ∈ {±1} is
constant there, and s_xM_x(0) ≥ ∫_{|v|≤A−1}e^{−|v|²/2} − ∫_{|v|>A−1}e^{−|v|²/2} ≥ (2π)^{m/2}/2.
(ii) If dist(x,Σ) < Ad^{−1/2} (d odd): let t be the signed distance to Σ (sign convention of e) and n := ∇t(x). Then
√d t(x_v) = t_* + ⟨n,v⟩ + O(|v|²/√d) with t_* := √d t(x) ∈ (−A,A), and π_x(v) = χ(√d t(x_v)). Hence
⟨n, ∇M_x(0)⟩ = ∫⟨n,v⟩e^{−|v|²/2}χ(t_*+⟨n,v⟩)dv + O(d^{−1/2}) = (2π)^{(m−1)/2}∫_ℝ e^{−s²/2}χ'(t_*+s)ds + O(d^{−1/2}) ≥ 4c_A − O(d^{−1/2})
(Gaussian integration by parts; χ' ≥ 0, ∫χ' = 2, spt χ' ⊂ [−1,1], |s| ≤ A+1 there).
With (E2): for d ≥ d_4, s_xF_σ(0) ≥ (2π)^{m/2}/4 in case (i) and ⟨n,∇F_σ(0)⟩ ≥ 2c_A in case (ii), uniformly in x.

### 6.2 The event and its topology

Let c_1 := min((2π)^{m/2}/8, c_A) and
𝔅_d := {s ∈ ℝH⁰_d : |s(x)|_{h^d} ≤ c_1 d^{m/2} and |∇(s/e)(x)|_𝐠 ≤ c_1 d^{(m+1)/2} for all x ∈ ℝX}
(|∇(s/e)| does not depend on the real unit frame e). 𝔅_d is closed, convex and symmetric in coefficient space. Let s_d ∈ σ_d + 𝔅_d and
write F := d^{−m/2}(s_d/e)(x_·), so F(0) = F_σ(0) + O(c_1) and ∇_uF(0) = ∇F_σ(0) + d^{−(m+1)/2}∇_𝐠(·)(x) with ∇_u = d^{−1/2}∇_𝐠 at u = 0.
In case (i), |F(0) − F_σ(0)| ≤ c_1 < (2π)^{m/2}/4, so s_d(x) ≠ 0 with sign s_x. In case (ii), ∂_n F(0) ≥ 2c_A − c_1 ≥ c_A > 0.
So Z(s_d)∩ℝX ⊂ T_{Ad^{−1/2}}. For y ∈ Σ let γ_y(r) := exp_y(r n_y), |r| ≤ Ad^{−1/2}; along γ_y, γ̇_y = ∇t, so r ↦ (s_d/e)(γ_y(r)) is
strictly increasing, and at r = ±Ad^{−1/2} (case (i)) it has the sign ±. Hence it has exactly one zero r = g(y), g is smooth
(implicit function theorem), Z(s_d)∩ℝX = {γ_y(g(y)) : y ∈ Σ}, and y ↦ γ_y(g(y)) is a homeomorphism (indeed an embedding isotopic to
the inclusion through y ↦ γ_y(λg(y)), λ ∈ [0,1]) from Σ onto Z(s_d)∩ℝX. For d even or Σ = ∅ only case (i) occurs and Z(s_d)∩ℝX = ∅.

### 6.3 Probability of the event

By G2, P{s_d ∈ σ_d + 𝔅_d} ≥ e^{−‖σ_d‖²/2}P{s_d ∈ 𝔅_d} ≥ e^{−C_8d^{m/2}/2}P{s_d ∈ 𝔅_d}. Cover ℝX by M'_d ≤ C_9d^{m/2} caps
B_k := B̄_ℝX(x_k, d^{−1/2}); 𝔅_d = ∩_k 𝔅_{d,k} with 𝔅_{d,k} the same constraints on B_k, each closed, convex and symmetric. By G3,
P{s_d ∈ 𝔅_d} ≥ Π_k P{s_d ∈ 𝔅_{d,k}}. *Uniform one-cap bound:* there are p_1 > 0 and d_5 with P{s_d ∈ 𝔅_{d,k}} ≥ p_1 for all d ≥ d_5 and
all k. Indeed, in rescaled normal coordinates at x_k the event contains {sup_{|u|≤1}|F_k| < c_1, sup_{|u|≤1}|∇_uF_k| < c_1/2}
(F_k := d^{−m/2}(s_d/e)(x_{k,u}); the metric distortion of the coordinates is 1 + O(1/d)), an open set of C¹(B̄_1); by L0 + G5,
F_k → F (Bargmann–Fock) in law in C¹(B̄_1) uniformly in the base point (argue along sequences as in Lemma 4.5, Step 3), and by G6
(for the indicator of an open set) and G4, liminf ≥ P{‖F‖_{C⁰(B̄_1)} < c_1, ‖∇F‖_{C⁰(B̄_1)} < c_1/2} =: 2p_1 > 0.
Therefore, for d ≥ d_* (d odd, resp. even),
P{Z(s_d)∩ℝX ≅ Σ}, resp. P{N_d = 0}, ≥ exp(−(C_8/2 + C_9 log(1/p_1)) d^{m/2}) =: exp(−C″d^{m/2}).
Nothing about the sign of E s_d(x)s_d(y) was used (only G2, G3 and the kernel asymptotics), so the bound holds without any sign
condition, as claimed. ∎

## 7. L4 (real curves, m = 1) — VALID

For m = 1, ℝX is a finite disjoint union of circles, ℝL restricted to each circle is trivial or a Möbius bundle, and for ξ ∈ R_d the
components of Z(s_d)∩ℝX are simple zeros. ν_BF = 1/π (Kac–Rice for the stationary process with covariance e^{−t²/2}: expected
number of zeros per unit length = (1/π)√(λ_2/λ_0) = 1/π). So L2 gives E N_d = (π^{−1} + o(1)) length_𝐠(ℝX)√d, L1 gives the lower
tail at speed √d. On a Möbius circle every real section with transversal zeros has an odd number of them when d is odd (a non-trivial
real line bundle over a circle has no nowhere-vanishing section, and transversal zeros change the sign of the local coordinate), so
for d odd N_d ≥ n_M := number of circles on which ℝL is non-trivial, and for d even N_d ≥ 0. Take τ with exactly one transversal zero
on each Möbius circle and none elsewhere; L3 gives P{N_d = n_M} ≥ e^{−C″√d} for odd d and P{N_d = 0} ≥ e^{−C″√d} for even d. So the
minimal possible number of real zeros occurs with probability ≥ exp(−C″√d). ∎

## 8. L5 (negative covariances occur for even d) — VALID for every even d ≥ 2

*Construction.* X = ℂP¹ with c_X(z) = z̄ in the affine coordinate z = Z_1/Z_0, L = O(1) with its standard real structure. Fix
χ ∈ C_c^∞((0,∞)), χ ≥ 0, χ ≢ 0, put ψ(z) := Re(z^d)χ(|z|²) (smooth on ℂP¹, supported in a compact annulus of ℂ^*) and
h_t := h_FS e^{−tψ}. Then: h_t is real (ψ∘c_X = ψ); its curvature form is ω_t = (1/π)[(1+|z|²)^{−2} + (t/4)Δψ]dA, positive for
|t| < t_0 := inf (1+|z|²)^{−2}/(|Δψ|/4) > 0; h_t → h_FS in C^∞ as t → 0.

*Kernel.* Sections of O(d) ↔ polynomials P(z) = Σ_{k≤d} c_k z^k, and ⟨P,Q⟩_t = ∫ P Q̄ (1+|z|²)^{−d}e^{−dtψ} ω_t. The Gram matrix
G_t := (⟨z^j,z^k⟩_t) is real symmetric (ψ is c_X-invariant) and smooth in t, G_0 = diag(1/((d+1)C(d,j))) (Beta integrals). The real
Gaussian section has c ~ N(0, G_t^{−1}). For d even, ℝL^d has a canonical positive unit frame, and at x = [1:0], y = [0:1] the
covariance E s_d(x)s_d(y) in these frames has the sign of (G_t^{−1})_{0d}.

*First variation.* ψ has angular frequency d, so at first order only the (0,d) and (d,0) entries move, and
d/dt⟨1,z^d⟩_t|_{t=0} = ∫ z̄^d (1+|z|²)^{−d}[−dψ ω_FS + (1/4π)Δψ dA] = −d I_χ − d(d+1) I_χ = −d(d+2) I_χ,
I_χ := ∫_0^∞ r^{2d+1}χ(r²)(1+r²)^{−d−2}dr > 0.
(First term: ∫_0^{2π}e^{−idθ}cos(dθ)dθ = π. Second term: Green's formula and ∂_z∂_{z̄}[z̄^d(1+zz̄)^{−d}] = −d(d+1)z̄^d(1+zz̄)^{−d−2}.)
Hence (G_t^{−1})_{0d} = −t(G_0^{−1}Ġ_0G_0^{−1})_{0d} + O(t²) = t·d(d+2)(d+1)²I_χ + O(t²), which is < 0 for small t < 0. So for
every even d ≥ 2 there are real metrics of positive curvature, arbitrarily C^∞-close to h_FS, with E s_d(x)s_d(y) < 0. ∎

(For odd d the sign of the covariance depends on the frames and is not defined; for d = 0 the kernel is a positive constant.)

*Numerical confirmation* (`code_blind_A/l5_negative_covariance.py`, output `code_blind_A/l5_output.txt`; 2D quadrature, bump χ
supported in (0.25, 2.25)): the finite-difference value of dG_{0d}/dt at t = 0 agrees with −d(d+2)I_χ to 6–7 digits for
d = 2, 4, 6, 8 (e.g. −0.2806883 vs −0.2806883 for d = 2; −0.0918210 vs −0.0918210 for d = 8). At t = −t_0/2 and t = −t_0/10
(min ω_t/ω_FS = 0.50 and 0.90, so the curvature is positive) (G_t^{−1})_{0d} < 0 and agrees with the first-order prediction
(d = 2, t = −t_0/2: −1.381028e−3 vs −1.381032e−3); the correlation between [1:0] and [0:1] is −4.6e−4 (d = 2), −3.3e−4 (d = 4),
−1.4e−4 (d = 6), −5.0e−5 (d = 8), and it is the minimum of the correlation over a grid of pairs in ℝP¹. The effect is small for this
particular χ (|t| must stay below t_0 ≈ 10^{−3}), but its sign is all L5 asserts.

## 9. L6 (novelty; literature check) — VALID as far as a literature search can establish a negative

Searches and readings are listed in the reading record (rows 08:16–08:23 and the `/tmp/lit/` sources). Findings, by type of result:

*Lower-tail / concentration bounds at exponential or stretched-exponential speed for the number of components (or real zeros):*
- Kostlan only, m ≥ 1: Beliaev–Muirhead–Rivera (arXiv 1811.08169, Ann. Probab. 2020), Cor. 2.18 of v3 (Cor. 2.19 in the journal
  version): lower concentration for super-additive topological counts of the Kostlan ensemble on 𝕊^m at speed n^{m/(m+2)}; the
  manifold part is explicitly restricted ("Rather than work in full generality, here we work only with the Kostlan ensemble").
- Kostlan (elliptic), m = 1: Aguirre–Nguyen–Wang (arXiv 2402.08773, EJP 2025), Thm. 2.9, speed √n/polylog(n); persistence of
  order exp(−Θ(√n)) cited there.
- Not real algebraic in the sense of the brief (not real sections of L^d with the L² structure of a positive real metric):
  spherical harmonics (NS09, speed n), arithmetic random waves (Rozenshein), monochromatic waves and small balls (arXiv
  2012.10302), trigonometric polynomials (Nguyen–Zeitouni), orthogonal polynomials on an interval and Weyl polynomials
  (Aguirre–Nguyen–Wang Thms. 2.8, 2.10), stationary processes on ℝ (Basu et al., quoted in 2402.08773 Thm. 2.5).

*General real algebraic ensembles (X, L, h arbitrary): only the following kinds of tail results were found.*
- Upper tails / rarefaction of many components: Gayet–Welschinger (Publ. Math. IHÉS 2011): Thm. 2, real curves,
  P{N_d ≥ ε(d)√d} ≤ Cd^{3/2}e^{−Dε(d)²}; Thm. 1, maximal-type curves on surfaces. Ancona (arXiv 2009.11951, J. Eur. Math. Soc. 2024):
  Thm. 1.2 (b_* ≥ ad^n has probability O(d^{−∞})), Thm. 1.3 (near-maximal: O(e^{−c√d log d}), O(e^{−cd}) for analytic metrics).
  Bayraktar–Karaca (arXiv 2212.02343): maximal curves are exponentially rare for sub-Gaussian coefficients. All are upper tails.
- Polynomial deviation bounds: Letendre (arXiv 1608.05658, Trans. AMS 2019): hole probability O(d^{−m/2}) and variance-based
  concentration of linear statistics of the volume; Ancona (arXiv 1806.10481, IMRN 2021), real curves:
  P{|#Z − E#Z| > c(d)√d} = O(c(d)^{−k}d^{−(1+α)/2}), with the explicit remark that an exponential bound for real-analytic metrics was
  "work in progress"; Ancona–Letendre (Ann. Henri Lebesgue 2021), real sections of E⊗L^d over real curves: Cor. 1.15, hole
  probability O(d^{−p/2}) for every p, and an upper-tail bound for Card(Z_d) > ε_d√d with ε_d → ∞;
  Ancona–Gass–Letendre–Stecconi (arXiv 2501.10226): cumulant asymptotics for each fixed order and, Cor. 1.11, deviation
  probabilities O(R^{−pd}) for each p (polynomial, moment-based); Ancona's habilitation survey lists the same kinds of results.
- Expectations/variances only: Gayet–Welschinger 2014–2016 (e.g. arXiv 1303.3035), Fyodorov–Lerario–Lundberg (arXiv 1404.5349,
  invariant ensembles), Lerario–Lundberg (arXiv 1212.3823), Letendre–Puchol.
- Complex zeros (not the real locus): Shiffman–Zelditch–Zrebiec (arXiv 0805.2598), large deviations at speed N^{m+1}; irrelevant
  for N_d.

No published lower-tail bound at speed d^{m/2}, or at any exponential or stretched-exponential speed, for the number of real
components of a non-Kostlan real algebraic ensemble was found; for m = 1 and (X,h) ≠ (ℝP¹, FS) the published deviation bounds are
polynomial. This is consistent with L6. Caveat: a search cannot prove absence; in particular very recent preprints may be missed.

## 10. Answer on the NS09 lower-deviation route

Yes: the lower-deviation half of the NS09 argument (concentration of the Gaussian coefficient vector) gives L1 directly, and §4 is
exactly that argument. Its three steps here: (a) a functional of the coefficient vector that is robust under perturbations —
the truncated count of stable tubes in disjoint cells of size d^{−1/2} (Lemma 4.1); (b) a lower bound for its mean, which gives a
set of coefficient vectors of measure ≥ p_0 > 0 uniformly in d (Lemma 4.5 and §4.5(1)); (c) Gaussian isoperimetry with a
perturbation radius ρ fixed by a localized Parseval–Bernstein inequality (Corollary 4.3): a perturbation with coefficient norm |η|
spoils at most C|η|²/μ² cells, so ρ ≍ √(#cells) ≍ d^{m/4} and the speed is ρ² ≍ d^{m/2} (not the dimension D_d ≍ d^m).
What it needs from the kernel: only L0, i.e. the leading term of the near-diagonal expansion (DLM Thm. 3.18′ with k = 0, in C^q
on balls of radius R/√d, uniformly in the base point, including d^{−m}B_d → 1), which identifies the local limit as BF in 𝐠-normal
coordinates. Not needed: off-diagonal decay (DLM Prop. 3.1 is used only in L3), any sign or finite-range property of the
covariance, higher-order terms, or real analyticity of h. The localized Bernstein inequality uses only holomorphy and the local
Kähler potential. NS16 enters L1 only through Thm. 1 for the limiting field F∘A.

## 11. Weakest points of this reconstruction

1. Lemma 4.1(d) (lower semicontinuity of the stable-tube count under C¹ convergence) and the identification of components of
   Z(f)∩Q̄ contained in Q with components of Z(f) contained in Q: deterministic topology written by me; I believe it is complete,
   but it is the most delicate step of L1.
2. Uniformity in the base point: taken from the statement of DLM Thm. 3.18′ (constants independent of x_0 ∈ X); its transfer to
   arbitrary charts (Lemma 4.4) uses smooth dependence of normal coordinates on the base point, sketched rather than written out.
3. G4 (small balls have positive mass) relies on Anderson's inequality for centred Gaussian measures on a separable Banach space,
   and G5 on Sobolev compact embeddings; both standard, both only sketched.
4. L2's upper bound applies NS16 Thm. 2 as a black box, chart by chart; the component-counting measures may have infinitely many
   atoms accumulating at chart boundaries, which NS16's definition (Borel measure, mass 1 per component) allows.
5. L3: the profile estimates use a uniform Taylor expansion of the signed distance in normal coordinates and the Gauss lemma
   (γ̇ = ∇t along normal geodesics) inside the tubular neighbourhood; the one-cap probability bound is uniform in the base point by
   a short argument along sequences.
6. L5: the remainder O(t²) is controlled only qualitatively (small t); the first variation was confirmed numerically to 6–7 digits.
7. L6 is a literature statement; my search cannot be exhaustive.
8. No statement from `targets/kostlan-lower-tail/` (I read only its `AUDIT.md`, for orientation) or from the planar paper is used.

## 12. Numerics (evidence only; `code_blind_A/`, nice -n 10, at most 2 cores)

- `l5_negative_covariance.py` → `l5_output.txt`: see §8.
- `m1_sanity_check.py` → `m1_output.txt`: m = 1, X = ℂP¹, real radial metric h = h_FS e^{−tψ}, ψ = e^{−|z|²}, t = 0.5
  (ω_t/ω_FS ≥ 1/2; 𝐠-length of ℝP¹ = 2.957730 instead of π), Kostlan (t = 0) as control; 4000 samples per degree.
  E N_d / (π^{−1} length_𝐠 √d): Kostlan 0.9975, 1.0032, 0.9983, 0.9965; perturbed 0.9978, 1.0011, 0.9968, 1.0015 for
  d = 16, 64, 256, 1024 (all within 1.7 standard errors; zeros are counted as sign changes on a grid of 12000 points), supporting
  L2 with ν_BF = 1/π and 𝐠 = πg_ω for a non-Kostlan ensemble. Var N_d/√d ≈ 0.51–0.58 throughout.
  Persistence for even d (2·10^5 samples): −log P{N_d = 0}/√d = 0.93, 1.07, 1.12, 1.20, 1.15 (perturbed) and 1.00, 1.16, 1.19,
  1.25 (Kostlan) for d = 4, 16, 36, 64, 100 (Kostlan d = 100: no event observed; perturbed d = 64, 100: 14 and 2 events), consistent
  with the speed √d of L1 and L3 (two-sided bounds e^{−C″√d} ≤ P{N_d = 0} ≤ Ce^{−c√d}).
