Curated by Paata Ivanisvili

# AUDIT — target `boltzmann-shock-profiles` (N183: shock profiles at every Mach number; 22 December 2026, PT)

**Result: the existence question of N183 is solved.** The Boltzmann equation ξ∂ₓf = Q(f,f) of hard spheres has a shock profile at every Mach number > 1; the profile is smooth in (x,v), has Gaussian tails and converges exponentially with all derivatives. Existence at every Mach number also for |v−v_*|^γ b(cosθ), 0 ≤ γ ≤ 1, b ≥ 0 bounded, b not zero a.e. This file covers the parts A (BGK model, finite systems) and 2–5 of this folder and the second folder `targets/boltzmann-shock-profiles-2/`, whose results are used in part 5.

## Files (md5)

| file | audited version | with "Errata after the audit" |
|---|---|---|
| `constructor_A.md` (BGK, finite systems) | b511e44d9949eb1b91339e7752fcdb05 | 64828a200904bbf791d64a00c727ae0e |
| `constructor_A2.md` (part 2: hard spheres, existence) | c901abeb73a17991e7e731b71d69dcaa | 4282ec49ebe131ef9577d7495038e12d |
| `constructor_A3.md` (part 3: cut-off hard potentials, Maxwell molecules) | 7f5aa000f9332ac1f1e448bb27e1e33e | 3f89320e316f4e086b8511000e00ca0e |
| `constructor_A4.md` (part 4: density, strong convergence) | 7f2f00c56f6e506a2bceca98f9e74e59 | 36d89fcf06254f335fdc2baf06c2f3cd |
| `constructor_A5.md` (part 5: smoothness, exponential rate) | a647a4b5f42e72ae7c30cf7bf1473820 | 5c3d53c6babda92bb02176d4b6f75529 |
| `../boltzmann-shock-profiles-2/constructor_A.md` (second proof; Gaussian tails) | 6b3b9005842b86e9eec846691e6308a6 | 4a82449eecad89f3768375c382912ed0 |

| file | md5 |
|---|---|
| `audit_hostile_A.md` | 7ea836831363eebb466f2b888bb5d39f |
| `audit_hostile_A2.md` | 384460dcd867750ce32aa8b07576b3e8 |
| `audit_hostile_B2.md` | 24fba681dd878d62ffc2f6399afff927 |
| `audit_hostile_A3.md` | fd00307084daadffd698832be874fea7 |
| `audit_hostile_A4.md` | 1abe88ff5d865441368d6e733da6fba0 |
| `audit_hostile_A5.md` | 0db9a693c80ef0bd43c2e91aa77843e4 |
| `../boltzmann-shock-profiles-2/audit_hostile_A.md` | 53251ff1807eb81f8f2ae6fcd9750612 |
| `blind_statements_A.md`, `_A2`, `_A3`, `_A4`, `_A5` | 3a7bcda908002a5618bc4d324437f3c7, c364fdaca58e62d7a8b304ddf9fa529f, af3d55f7cade1cd5eb06f9bafbdfeb57, 21eec9d856b118d2d527a49a0eac4498, ec0b35a964eb238c9fb98bf179e918e1 |
| `../boltzmann-shock-profiles-2/blind_statements_A.md` | 71662f47c9f2f824bc5416cbae4ce222 |
| `blind_hints_A.md`, `blind_hints_A2.md` (not opened by the blind reconstructions listed below) | 7668552b281d73a9af1a2b5c9223177f, f9239c1ac03929c0d2f627d18bc1e5aa |
| `blind_reconstruction_A.md` | c8678e6638b5522f4fbabbc526375a02 |
| `blind_reconstruction_B2.md` (part 2) | 8b9bd71ed0e541c118eed3aab784cba8 |
| `blind_reconstruction_A3.md` | 939e946c9ad95563a250df9e2744817f |
| `blind_reconstruction_A4.md` | 01d99bccbec72d1d37024a6fbb21e623 |
| `blind_reconstruction_A5.md` | aaadf5a3c9906c159165e032856d2648 |
| `../boltzmann-shock-profiles-2/blind_reconstruction_A.md`, version of 07:27 PT, the one that was read for this record (its Section 7, numerical checks, was still empty); in git | 59725f2497044f6985321e2e1d49df3d |
| the same file, final version of 07:31 PT (new: 6.1(b), Section 7), see "Correction" at the end | 42d3f073b0d4ba517e970cd54aaa75c3 |
| `literature_A2.md` | 23a7a881d77b6cde378b843676f0bfda |

The folders `code_*` are evidence only; no proof uses a computation. `SKETCH.md` and `MAIN_READY*.txt` contain plans and announcements.

## Claims

*Part A.*
- **Theorem 1 (BGK model).** ξ∂ₓf = ν(ρ,u,T)(M[f] − f) on ℝ × ℝ^d, d ≥ 1, ν > 0 continuous, has for every Mach number > 1 a positive shock profile between the two Maxwellians with the same fluxes; Gaussian bounds; entropy flux nonincreasing; ρ ≥ ρ₋u₋/a, 0 < u ≤ a, T ≤ a²/4 with a = u₋ + T₋/u₋; f ∈ C^∞ if ν is constant.
- **Theorem 2 (finite systems).** ξ_k f_k′ = N_k(f), quasi-positive, with conserved fluxes in a bounded polytope and a Lyapunov function: every hyperbolic rest point is joined to another rest point.
- **Theorem 3.** Discrete velocities with BGK term: shock profile for every admissible flux J with exactly two Maxwellians, one of them nondegenerate. **Theorem 4.** The same for the discrete Boltzmann equation, if no boundary equilibrium with flux J has an entropy flux between those of the two Maxwellians (condition (E)).

*The Boltzmann equation.* M_± are Maxwellians with the jump conditions, u₋ > 0, u₋² > (5/3)T₋; j, P, E are the fluxes of mass, momentum, energy; a = P/j = u₋ + T₋/u₋.
- **Part 2, Theorem 5 (hard spheres).** Mild solution f, f > 0 a.e., axisymmetric, such that (a) the fluxes are (j,P,E) for a.e. x; (b) ∫|v|²f ≤ C₀P for a.e. x with an absolute C₀, j²/P ≤ ρ < ∞ a.e., ρ ∈ L¹_loc, finite total entropy production; (c) f(x,·) → M_± weakly on {ξ ≠ 0} and in L¹(ℝ³) in measure with respect to x.
- **Part 3, Theorem 7 (kernels |v−v_*|^γ b(cosθ), 0 ≤ γ ≤ 1, b ≥ 0 bounded, measurable, not zero a.e.).** The same with, instead of the first bound in (b): ∫_{λ≤|v|<4λ}|v|²f ≤ C₀P for all λ > 0, ∫|v|²f ≤ C₀(P/j)²ρ, ∫|v|^p f ≤ C_p for all p > 2, C₀ = C₀(γ,b).
- **Part 4, Theorem 6 (hard spheres).** ρ bounded; x ↦ f(x,·) uniformly continuous with values in L¹((1+|v|²)dv), f(x,·) → M_± in this space; ∫∫f|log f| locally finite in x; equation in the mild sense and in the sense of distributions on ℝ×ℝ³. This is entry 378 of "AIM — Open Applied Problems" (= OP-00577).
- **Second folder, Theorems 5–7 (hard spheres).** Another existence proof (lattice in (ξ,|v|²) with exact collisions); (d) ∫|v|^s f ≤ C_sPa^{s−2}, s ≥ 2; (e) ∫_Iρ ≤ C(1+|I|), ∫ρlog₊(ρ/R₁) ≤ C; (g) ∫(e^{b₀|v|²}−1)f ≤ Cj²/P, b₀ = c₄/a², c₄ and C absolute; (h) ρ ≤ R₂, bounded marginal in ξ, ν(f) ≥ c(1+|v|); (i) f ∈ C^{1/2}(ℝ;L¹), convergence with weight e^{b|v|²}, b < b₀; (j) local entropy.
- **Part 5, Theorem 8 (hard spheres).** f ∈ C^∞(ℝ×ℝ³), and for every b < b₀ there is δ > 0 with |∂ₓ^i∂_v^β(f−M_±)| ≤ C_{i,β,b}e^{−δ|x|−b|v|²} for ±x ≥ 0 and all i, β.

## Checks

| Part | Check | Time (PT) | Verdict |
|---|---|---|---|
| A | hostile audit A | 04:00–04:55 | Theorems 1–4 VALID, every step derived again; F1–F6, text only |
| A | blind reconstruction A, level 1 (statements only) | 03:59–04:45 | Theorems 1–4 VALID, own complete proofs |
| 2 | hostile audit A2 | 05:07–05:38 | Theorem 5 VALID; W1–W5, wording only |
| 2 | hostile audit B2 | 05:08–05:35 | Theorem 5 VALID; F1–F3 (sense of convergence, open points, reference in Lemma 6.4) |
| 2 | blind reconstruction, level 1: complete proof in `blind_reconstruction_A3.md`, Section 12.2 (case γ = 1, b ≡ 1 of its Sections 1–11, with Lemma 13 for the energy) | 05:38–06:35 | Theorem 5, S1, S2 VALID |
| 2 | blind reconstruction B2, level 1 | 05:08–08:02 | Theorem 5, S1, S2 VALID, complete proof of its own (velocity lattice in the variables (ξ,\|v_⊥\|²) with exact conservation laws, Conley index by raising E at fixed j, P, limit for fixed s), no correction |
| 3 | hostile audit A3 | 05:38–06:19 | Theorem 7 VALID; W1–W5, wording only |
| 3 | blind reconstruction A3, level 1 | 05:38–06:35 | Theorem 7 VALID, own complete proof |
| 4 | hostile audit A4 | 05:39–05:58 | Theorem 6 VALID; W1–W5, wording only |
| 4 | blind reconstruction A4, level 1 | 05:38–06:32 | Lemmas 1–5 and Theorem 6 proved under the hypotheses (T1)–(T6); compared with part 2 below |
| 5 | hostile audit A5 | 06:26–06:43 | Theorem 8 VALID, conditional on (g); F1, F2 (small additions), W1–W4 |
| 5 | blind reconstruction A5, level 1 | 06:27–06:54 | Theorem 8 VALID, other proofs of all steps |
| second folder | hostile audit A | 06:59–07:09 | Theorems 5–7, Lemma S VALID; F1 (one sentence in a remark), W1, W2 |
| second folder | blind reconstruction A, level 1 | 06:59–07:27 | Theorems 6, 7 and Proposition A PROVED, partly for every solution of Theorem 5 |
| second folder | paper audits 1 and 2 of draft 1 of `paper/boltzmann-shock-profiles` (same existence proof) | until 06:50 | proofs complete and correct as printed |

The condition in the audit of part 5 is removed: (g) has passed an audit and a blind reconstruction. The dedicated blind reconstruction B2 of part 2 was finished while this record was written (final version 08:02 PT; I read it once, not line by line). A further one, `blind_reconstruction_A2.md`, did not exist at 08:09 PT; this record does not depend on it.

**The two proofs of Theorem 1 (part A).** Both pass from finite systems (Theorem 2) to continuous velocities and use the maximum principle for the transverse temperature. The bound for the density is different: `constructor_A.md` excludes a dense layer by the entropy production per particle; `blind_reconstruction_A.md` replaces ξ by ξ + σ sgn ξ and uses the identity ∫ξ f log f = ∫ξMℓ(f/M) + α·J.

## The hypotheses (T1)–(T6) of `blind_reconstruction_A4.md`, compared with part 2

I am the recorder and the author of the audits A2 and A4. I compared Section 2 of `blind_reconstruction_A4.md` with `constructor_A2.md` line by line (07:27–07:45 PT).

| Hypothesis | Text of part 2 | Result |
|---|---|---|
| (T1) V_n = {\|v\| ≤ n, \|ξ\| ≥ 1/n}; collisions are kept iff v, v_*, v′, v_*′ ∈ V_n; ξ∂_s f = ρ⁻¹Q_n(f,f), f ∈ C¹(ℝ;L¹(V_n)) | 3.3: the same V_n and the same cut-off, b_n = \|v−v_*\|·1{v,v_*,v′,v_*′ ∈ V_n}; (3.7) there is (2.1) of the blind, with τ = x₀. But (E_n) contains in addition the relaxation term κ_n(M_n[f] − f), κ_n = n^{−10}. Regular orbits are Lipschitz in s with values in L^{5/2}(V_n); the right side is continuous in L¹(V_n) and \|ξ\| ≥ 1/n, so f ∈ C¹(ℝ;L¹(V_n)) | **not identical**: one additional term, treated below |
| (T2) symmetry; f_n → M^n_± in L¹(V_n) | Proposition 7.1: axisymmetric; limits in L²(V_n), V_n bounded | holds |
| (T3) constant fluxes that converge to (j,P,E) | 3.3: the fluxes are equal to J = (j,P,E) for every n | holds |
| (T4) ∫D_n ds ≤ H(J) for the collision part | Proposition 7.1 with H = h(M₋) − h(M₊) + 1; the D_n of part 2 is the collision part plus the nonnegative term with κ_n | holds |
| (T5) ∫\|v\|²f_n dv ≤ C₀P for all s and n ≥ n₀(J) | **Lemma 4.1, word for word**: for every regular orbit of (E_n), n ≥ n₀(J), C₀ absolute | holds |
| (T6) f is the limit of f_{n_k}(s_k + ·) at least in the sense of distributions on ℝ × {ξ ≠ 0}, and has (a)–(c) of Theorem 5 | 8.3 (narrow convergence for a.e. s; masses on {\|ξ\| ≥ r} are at most P/r²) and Theorem 5 | holds |

*The relaxation term in the blind proof.* With κ = κ_n = n^{−10} the gain becomes G_n + κM_n and the loss rate α_n + κ. We have ∫M_n dv = ρ_n ≤ n²P, ∫|v|²M_n dv = m₂ ≤ C₀P and |v| ≤ n on V_n. I went through all places where the equation is used.
- *2.1–2.3, 3.1, 3.3, 4.3:* pure statements on the kernel, the entropy production or the fluxes; unchanged (the lower bounds of the loss rate only improve).
- *2.4 (tails):* κ∫|v|^q(M_n + f_n)dv ≤ 2κn^{q−2}m₂ ≤ Cn^{q−12}P in the inequalities for y′ and z′. So (2.4) holds for 2 < q ≤ 12. The proof of Theorem 6 uses q = 5/2 and q = 3. (The stronger remark "moments of every order" needs a smaller κ_n, for example e^{−n} as in part 3.)
- *2.5:* one more term ≤ 2κρ_n/r ≤ 2n^{−8}P/r. *3.2:* in (3.2) the additional gain is ≥ 0 and is dropped, κ ≤ 1 goes into C_J.
- *4.1, 4.2 (density):* with α_n ≥ c₁/X_n, X_n = sup ρ_n, the term κM_n adds to ρ_n(s) at most Cκ(log n)X_n²/c₁ ≤ C(log n)n^{−8}(P/c₁)X_n, which is absorbed for n ≥ n₁(J).
- *4.4:* at most Cκ(log n)sup_s∫|v|^{p−1}M_n dv → 0 for p = 7/2. *4.5:* the first estimate is trivial for r < 1/n, and for r ≥ 1/n the additional term is ≤ Cκ log n ≤ r; the third one gets the term 2κρ_n.
- *4.6 (uniform integrability):* for n ≥ n₁(J) M_n[f_n(s,·)] ≤ C_J on V_n. (By Lemmas 4, 5 the moments of f_n(s,·) stay in a compact set, and a limit cannot be a Dirac mass since Ej > P²; so the parameters of M_n stay in a compact set.) With α_n ≥ α₀ the relaxation term contributes at most κC_J/α₀ pointwise. The estimates keep their form.
- *5.1:* κ(M_n − f_n) → 0 in L¹(dv), uniformly in s; so (5.2) and (5.3) are unchanged.

**Conclusion:** the blind proof of Theorem 6 applies to the truncated equations of part 2 as they are written, with κ_n = n^{−10}. Theorem 6 has passed both checks.

## Statements for every solution

`blind_reconstruction_A.md` of the second folder proves more than was asked. Let f be **any** mild solution for hard spheres with (a)–(c) of Theorem 5 (axisymmetric; fluxes (j,P,E) and ∫|v|²f ≤ C₀P for a.e. x; ρ ∈ L¹_loc; finite total entropy production; convergence (c)).
1. Without further hypothesis: (d) and (g) for all x with constants of the same kind; ν(f)(x,v) ≥ c(1+|v|) for a.e. x and all v, c = c(j,P,E) > 0; (e), where C₁ depends also on the total entropy production; (f), which is trivial, since E ≤ ∫|v|³f.
2. If ρ ∈ L²_loc(ℝ), equivalently if ρ is bounded: all of (d)–(j) with constants that depend only on (j,P,E) (and absolute ones where stated); the total entropy production is at most ∫ξM₋log M₋ − ∫ξM₊log M₊. The solutions constructed in part 2 and in the second folder have bounded density. (The hypothesis on ρ is not needed; see "Correction" at the end.)
3. In case 2 the hypotheses (1.1), (1.2) of part 5 hold, so Theorem 8 holds for f (audit A5, W2; the blind reconstruction A5 also starts from these hypotheses only).

*(Outdated since 22 December 2026, 17:21 PT: see "Statement F" at the end.)* *Status of 1 and 2.* One proof (the blind reconstruction), no separate hostile audit. I read its Sections 1–6 line by line as second reader (07:31–07:45 PT) and derived every estimate again, in particular 1.2(iii), 1.3, 1.4; the concave weights in 3.1; (3.2)–(3.7) and the argument with D ≥ 0 at both ends; 3.4; the recursion (4.1), (4.2) and the induction; 5.2, 5.3; the open set {ρ > K} in 6.1; 6.5. I found no gap. Numerical tests of (3.2), (3.5), (3.6) with random pairs, evidence only: `../boltzmann-shock-profiles-2/code_record/` (no violation; the constant in (3.6) is about 3). The sheet says that this theorem has one proof and one reader. (Remark, mine, not on the sheet: it is enough to assume that ∫|v|²f is bounded in x; Section 2 there then gives the bound C₀P with an absolute C₀.)

## Fixes

All fixes concern wording, references or one-line additions; no step of a proof changes. They are listed in the sections "Errata after the audit" at the end of the constructor files: A: F1–F6 (F7, the credit for Vasseur 2001, stands only here and on the sheet). A2: sense of the convergence, "f > 0 almost everywhere", reference and short proof for the equality case of the H-theorem, open points, credits (Krook, Cercignani, Arkeryd 2004, Erbar, Mischler–Wennberg). A3: scope of the kernels (bounded b, product form), sense of the convergence, open points. A4: quotation, Remark 2, constants. A5: F1 (case β = 0 in Proposition 6.2), F2 (polynomial weights), condition removed. Second folder: F1 (equation on ℝ×ℝ³ in the sense of distributions). The sheet uses the corrected wording.

## Relation to the question

- *Source* (F. Nazarov, K. Zumbrun, arXiv:2203.14862, §4 and §5; read again at 07:29 PT): the equation is ξ₁f_z = Q(f,f) "with hard-sphere collision operator Q"; "[t]he global problem of existence and structure of large-amplitude Boltzmann shocks […] is one of the fundamental open problems in Boltzmann theory"; "[e]xistence of large Boltzmann shocks […] is a major open problem". Existence is answered completely. "Structure" is not a precise question there; Theorems 6 and 8 answer a part of it.
- *Sheet:* "hard spheres, or more generally hard cutoff potentials". Covered: product kernels with bounded b. Not covered: b only integrable, kernels that are not products.
- *A sentence of the source that is restricted:* "the tail of any (small- or large-amplitude) Boltzmann shock or boundary layer is C^∞ and lies in the H¹ stable manifold constructed in [8]". The theorems behind it are for solutions that are small in L²(M_±^{−1}dv). For T₊ > 2T₋ (Mach number > √((9+4√6)/5) ≈ 1.939) the profile is not in L²(M₋^{−1}dv) at any x (supplement S2 of `audit_hostile_A4.md`; checked by both paper audits as Proposition 11.1 of draft 1). So the upstream tail does not lie in that manifold; it is smooth and decays exponentially by Theorem 8.

## Known and new

*Known:* weak shocks for the Boltzmann equation (Nicolaenko–Thurber 1975, Caflisch–Nicolaenko 1982, Liu–Yu 2004, 2013, Métivier–Zumbrun 2009, Pogan–Zumbrun 2018, and for other kernels Wynter 2024, Duan–Li–Zhang 2026, Albritton–Bedrossian–Novack 2026), for general discrete velocity models (Bose–Illner–Ukai 1998, Bernhoff–Bobylev 2007) and for the BGK model (Cuesta–Hittmeir–Schmeiser 2009). Every amplitude: some models with few velocities (Broadwell 1964, Gatignol 1975, Caflisch 1979), kinetic models of scalar conservation laws (Golse 1998, Cuesta–Schmeiser 2007), one time-discrete kinetic scheme for isentropic gas dynamics with γ = 3 (Vasseur 2001). Large data on bounded intervals: Arkeryd–Cercignani–Illner 1991, Arkeryd–Nouri 1995–2000.

*Known tools:* the variable s (Krook 1955; Cercignani 1998; Arkeryd–Nouri 2000) and compactness from the entropy production (Arkeryd–Nouri 1995, 2000); the alternative "density or Dirac mass" is stated in words by Arkeryd 2004, parts of its proof are in Mischler–Wennberg 1999 and Erbar 2024; Povzner's inequality (Povzner, Desvillettes, Wennberg, Mischler–Wennberg) and the summation of moments (Bobylev 1997, Bobylev–Gamba–Panferov 2004); smoothing of the gain term (Lions 1994, Wennberg 1994, Bouchut–Desvillettes 1998); linearized operator (Hilbert, Grad 1963), splitting L = A + (L−A) (Mouhot, Gualdani–Mischler–Mouhot 2017); equality case of the H-theorem (Carleman, Arkeryd, Cercignani–Illner–Pulvirenti); index arguments (Ważewski, Conley; Kaźmierczak–Piechór 2000, 2002 for a model with four velocities).

*New as far as we can tell:* Theorems 1, 3, 4 of part A for strong shocks; Theorems 5, 6, 7 and 8 and the theorem for every solution. Not found: the energy bound ∫|v|²f ≤ C∫ξ²f at every x (reservation: Cercignani, Comm. Math. Phys. 197 (1998), could not be opened), the bounds shell by shell for γ < 1, the convergence proof without L²(M^{−1}dv). Searches: `literature_A2.md` (05:08–06:00 PT) and the literature sections of the audits.

## What stays open

Hard spheres: uniqueness up to translation, monotonicity, temperature overshoot, width, stability, values for the rate, infinite Mach number; whether for weak shocks the profile is that of Caflisch–Nicolaenko. Kernels of part 3 with γ < 1 (and γ = 1 with b not constant): uniform bound of ρ, strong convergence for every x, Gaussian tails, smoothness, rates. Not covered at all: unbounded b, kernels that are not products, no cut-off, soft potentials, Landau equation. BGK: uniqueness, monotonicity, stability, collision frequencies that depend on v, necessity of (E).

*Not recorded* because they have only one check: supplement S1 of `audit_hostile_A4.md` (superseded by Theorem 8); convergence for every x with the weights ξ²(1+|v|^q), γ < 1 (`audit_hostile_A3.md`, 4(A)); kernels that are not products (4(B) there, a remark); one rate δ for all b < b₀ (`blind_reconstruction_A5.md`, 9.1); the Gaussian lower bound and the exact value of the total entropy production (`../boltzmann-shock-profiles-2/optional_lower_bound_and_entropy.tex`).

## Record

- 22 December 2026, 05:49 PT: part A on the sheet N183 (progress partial).
- 22 December 2026, 07:47 PT: parts 2–5 and the second folder on the sheet N183 (12 pages); progress full, result solved; literature status unchanged (STILL OPEN: no published solution was found). The paper `paper/boltzmann-shock-profiles` is written by others; it is final since 22 December 2026, 10:16 PT.

## Correction (22 December 2026, 09:46 PT)

- The table of files gave the md5 of the final version of `blind_reconstruction_A.md` of the second folder for the version of 07:27 PT, which is the one that I had read. Both are listed now.
- The final version proves in 6.1(b) that ρ is bounded for **every** solution with (a)–(c) of Theorem 5, without the hypothesis ρ ∈ L²_loc: on a short interval the solution is equal to the minimal solution of the linear equation, because the flux of particles is the same at both ends. I read this step line by line on 22 December 2026, 09:33–09:40 PT (and its version for the paper, `../boltzmann-shock-profiles-2/every_profile_without_L2.diff`): complete and correct. So item 2 of "Statements for every solution" holds without its hypothesis, and item 3 for every solution. Status: one proof, two readers.
- The sheet N183 (Theorem 2(b) there) and `our_status` still have the hypothesis. They are correct, but weaker than what is proved. In the idea of the proof on the sheet, item (vii), "whose derivative is this flux" must be "whose derivative is minus this flux" (a sign in the description; the proof is not concerned).

## Statement F: every profile for hard spheres (added 22 December 2026, 17:21 PT)

This is Theorem 2 of the sheet N183 = Theorem 5 of `paper/boltzmann-shock-profiles` (`thm:every`; proof in Appendix A, `s:every`; `main.tex` md5 35ac5ed83a4d203fe4a6a0a50ecfb7c5), that is, items 1 and 2 of "Statements for every solution" above. Until today it had one proof and readings only.

| Check | Time (PT) | Verdict |
|---|---|---|
| hostile audit F | 16:21–16:35 | Theorem 5(a), 5(b) and Lemma A.1 VALID; no gap, no repair; C1–C3, wording only |
| blind reconstruction F1, level 1 (hints not opened) | 16:20–17:14 | F1–F5 VALID, own complete proofs, no correction; addition: Theorem 14, ρ is bounded without the hypothesis ρ ∈ L²_loc |
| blind reconstruction F2, level 1 (hints not opened) | until 17:02 (approach fixed in writing at 16:43) | F1–F5 VALID, own complete proofs, no correction |

**Status: proved; hostile audit and two independent blind reconstructions passed.**

| file | md5 |
|---|---|
| `audit_hostile_F.md` | 6eed70490da3a1cc9b82c084e5594c04 |
| `blind_statements_F.md`, `blind_hints_F.md` (not opened) | 155e0d97f6aedf95437cec119e8be710, 9f6d822dd467f3278dab96ea44f8a2d9 |
| `blind_reconstruction_F1.md` | 40c72e9476ec98d7cba40177354fddd8 |
| `blind_reconstruction_F2.md` | 6f1e2b9b89a316fc847c99453c03396b |

*Independence.* According to their reports neither reader opened the hints, the sheet, the paper or another file of the two target folders. F1 discloses that its reader had printed, at about 10:51 PT and for another task, the first 14 lines of `STATUS.md` of the paper (title, status, list of targets; no formulas, no proofs), and reported this at 16:23 PT, before the work on the proofs. I see no trace of it in the proofs.

**How the two blind proofs differ from ours.** Ours takes first the moment of order 5/2 and treats the critical order 3 with a truncation level that moves with the position and a functional ∫ξ²χf dv ≥ 0 whose derivative is minus the energy flux of the fast particles. F1 and F2 use neither: they follow the energy flux above fixed levels over long intervals (F1: by contradiction, then comparison of the levels n and 2n; F2: averages over intervals of length R_n², R_n = 4^(n−1)R_1) and get a decay faster than every power, hence all moments. The Gaussian bound comes from partial sums of the exponential series and continuity in the exponent, not from a recursion for the moments; ρ is bounded at a point of maximal weighted density, not by iteration in the variable y.

**Comparison of the statements.** The hypotheses H1–H4 of `blind_statements_F.md` are those of the sheet and of the paper, with C₂ absolute. On the sheet one phrase was missing and is added: the weak convergence is meant for the representative of f(·,ξ) that is continuous in x. F1–F3 are part (a). F4 and F5 are, in part (b), the bound of ρ by a constant that depends only on (j,P,E), the bound of the marginal in ξ, the Hölder continuity in x with values in L¹, and the convergence with the weight e^(b|v|²). F5 also bounds the total entropy production by the difference of the entropy fluxes of M_− and M_+; this is in the proof in the paper, not on the sheet.

**Not covered by F1 and F2.** (Items 1 and 3 are marked on the sheet, items 1 and 2 in `STATUS.md` of the paper.)
1. *Smoothness, the exponential rate of all derivatives and f > 0 for f in (b).* The statements file gives them as input (K). (K) is Theorem 8 above = Theorem 3 of the paper in the form of Remark 10.8(i), for every symmetric mild solution with these fluxes and bounds. It has its own checks: hostile audit A5 (W2: the construction of f is not used) and blind reconstruction A5, which starts from these bounds only. A5 takes f > 0 as given; that f > 0 everywhere is the short argument after Theorem 1 of the sheet and in Section 10.6 of the paper.
2. *Theorem 2(d) of the paper for f* (local entropy, gain and loss bounded in L¹, equation in the sense of distributions): the paper deduces it from 1. Read in audit F and in the paper audits.
3. *That ρ ∈ L²_loc is not needed* (see "Correction"): `blind_statements_F.md` lists it as not claimed. It has two independent proofs now: 6.1(b) of the final version of `../boltzmann-shock-profiles-2/blind_reconstruction_A.md` (the minimal solution on a short interval has the same particle flux at both ends; three readers: recorder, writer of draft 3, paper auditor 2), and Theorem 14 in Section 8 of `blind_reconstruction_F1.md` (written 17:13 PT; the density is split according to the speed, |v| ~ 2^(−k/2); each part is bounded by the energy, and the gain term moves mass to small speeds only with a factor 2^(−(k−i)/6)). I read both line by line today and found them correct. There is no hostile audit of this statement. So the sheet keeps the hypothesis in Theorem 2(b) and names both proofs below the theorem; the text for the paper without the hypothesis exists (`final_to_stronger_1.diff`). The other stronger forms in the paper folder keep their status; they are not on the sheet.

**A remark that is not on the sheet (C3 of audit F).** The hypothesis on the energy flux of f is redundant: our proof uses for f only the fluxes of mass and momentum, and E enters as the energy flux of M_±; that ∫ξ|v|²f dv = E for every x follows from Lemma A.1 and the bound of m_(13/4). Remark 2 of F2 ends with "The constancy of E is needed as well". That remark is heuristic, and this sentence does not apply here: the truncated flux is nondecreasing in x up to small errors and has the same limits at −∞ and +∞, because M_− and M_+ have the same energy flux; so no energy can enter at a finite x. C3 has one proof and no second check.

**Literature.** The searches of audit F, F1 and F2 (22 December 2026) found no result of this kind for every profile; closest is Pogan–Zumbrun (arXiv:1607.03028), where boundedness of the profile in a weighted L² space is assumed. "New as far as we can tell" stays.

**Recorder.** I am the author of audit F. I read both blind reports from beginning to end (F1 in the version listed above) and derived again: in F1 Lemmas 2–4, Proposition 5 and Step B of Section 6; in F2 Lemmas 1 and 2 and Proposition 5. I found no gap. I also read 6.1(a), (b) of `../boltzmann-shock-profiles-2/blind_reconstruction_A.md` and Section 8 of F1 (item 3 above): both correct.

Changed for this record: this file, one line in `../boltzmann-shock-profiles-2/AUDIT.md`, sheet N183 (one paragraph and one phrase in Theorem 2), `STATUS.md` of the paper. No theorem, no status and no page of the paper changed.
