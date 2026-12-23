Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `dini-threshold`, problem N180)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N180-*/problem.tex` (items (i)–(vii) with mechanisms, credits and "Also open");
- the verified paper behind items (i)–(vii), `paper/nonsmooth-decay/main.tex` (all of it; in particular Section `s:A`, Section `s:C1`
  with Lemmas `lem:local`, `lem:jet`, Corollary `cor:C1`, Remark `rem:C1`, and Section `s:holder` with Lemmas `lem:energy`,
  `lem:NZH1`, `lem:frozen`, `lem:frozenid`, `lem:diffeq` and Proposition `prop:Lp`), and the verified target files behind it,
  `targets/nonsmooth-decay/` (constructor, audit and blind files);
- the literature: Nazarov–Zumbrun (Kinet. Relat. Models 15 (2022), arXiv:2203.14862), Pogan–Zumbrun, Benedek–Calderón–Panzone,
  Campanato, Spanne, Dong–Kim, Y. Y. Li, Arendt–Batty–Bu, Bu, McIntosh, and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/dini-threshold/` (constructor report, code, audits, `AUDIT.md`);
- the in-flight folders `targets/highlevel-variance-order/`, `targets/bandlimited-upper-tail/`, `targets/bandlimited-variance-lebesgue/`,
  and any other folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/dini-threshold/blind_reconstruction_A.md` and code in `targets/dini-threshold/code_blind_A/`.

## Setting
- ℍ is a real separable Hilbert space (complexify when using Fourier transforms); A is a bounded self-adjoint operator on ℍ, with
  no other assumption (it may be degenerate, indefinite, non-injective); 0 ≤ γ < 1.
- (C¹_γ): G ∈ C¹(ℍ; ℍ) (Fréchet differentiable, DG continuous in operator norm), G(0) = 0, sup_z ‖DG(z)‖ ≤ γ.
- A modulus of continuity is a nondecreasing ω: [0, ∞) → [0, ∞); it is *Dini* if ∫_0^1 ω(r) dr/r < ∞ and *square-Dini* if
  ∫_0^1 ω(r)² dr/r < ∞.
- (Dini): for every R > 0 there is a Dini modulus ω_R with ‖DG(u) − DG(v)‖ ≤ ω_R(‖u − v‖) for ‖u‖, ‖v‖ ≤ R.
- A weak solution of (Ax)′ = −x + G(x) is x ∈ L²_loc((0, ∞); ℍ) with Ax ∈ H¹_loc and the equation a.e.; bounded means x ∈ L^∞.
- You may import the verified statements of the sheet (item (vii)) and of the paper's Section `s:holder` (continuous H¹_loc
  representative; y = x′ solves (Ay)′ = −y + P(t)y with P(t) = DG(x(t)); x′ ∈ L^p_loc for every p < ∞; bounds for the frozen symbol),
  stating exactly which statement you use.
- Constants may depend on γ and the stated data, never on A except through the stated quantities.

## Claims
**P1 (Dini moduli give C¹ solutions, any A).** Assume (C¹_γ) with γ < 1 and (Dini). Then the continuous representative of every bounded
weak solution x belongs to C¹((0, ∞); ℍ). Quantitatively, for [a, b] ⊂ (0, ∞) and θ ∈ (0, 1), with R := ‖x‖_{L^∞} and
L := max_{[a/2, b+a/2]} ‖x′‖, there are ρ_* > 0 and C < ∞, depending only on γ, θ, a, b, ω_R, L and ‖x′‖_{L²(a/2, b+a/2)}, such that
‖x′(t) − x′(s)‖ ≤ C [∫_0^{L|t−s|^{1/2}} ω_R(r) dr/r + |t − s|^{θ/2}] for s, t ∈ [a, b] with |t − s| ≤ ρ_*/2.
*Local form:* if, instead of (Dini), there are an open interval J with closure in (0, ∞) and a Dini modulus ω with
‖DG(x(t)) − DG(x(s))‖ ≤ ω(‖x(t) − x(s)‖) for all s, t ∈ J (a modulus along the trajectory only), then x ∈ C¹(J; ℍ).

**P2 (the Hölder endpoint).** Assume (C¹_γ), γ < 1, and that DG is α-Hölder on bounded sets. If 0 < α < 1, then x′ is locally
α-Hölder on (0, ∞) for every bounded weak solution x; if α = 1, x′ is locally θ-Hölder for every θ < 1.

**P3 (the commuting case, no modulus).** Assume (C¹_γ) with γ < 1 only. If x is a bounded weak solution and DG(x(t)) commutes with A for
a.e. t, then x is locally Lipschitz on (0, ∞); in fact ‖x′(t)‖² ≤ (2/h)∫_{t−h}^{t+h} ‖x′‖² for a.e. t > h > 0.

**P4 (example (v) is outside the Dini class).** Let x be the curve of sheet item (v) (paper Section `s:A`, run with the parameter
γ_0 of Corollary `cor:C1`).
(a) For every G ∈ C¹(ℓ²; ℓ²) with G(0) = 0 and sup‖DG‖ < 1 for which x is a solution of (Ax)′ = −x + G(x), there is no Dini modulus ω
with ‖DG(x(t)) − DG(x(s))‖ ≤ ω(‖x(t) − x(s)‖) for all s, t in a neighbourhood of t = 1.
(b) For the G of Corollary `cor:C1`, there are c > 0 and C_x < ∞ such that for every k ≥ 1 some t_k ∈ (1 − 2^{1−k}, 1 − 2^{−k}) has
‖x(t_k) − x(1)‖ ≤ C_x 2^{−k} k^{1/2} and ‖DG(x(t_k)) − DG(x(1))‖ ≥ c k^{−1/2}. Hence every modulus valid along the curve near x(1)
is neither Dini nor square-Dini, and (with Remark `rem:C1`(b)) the modulus of DG at x(1) along the curve is of exact order
(log(1/r))^{−1/2}.

**P5 (a frozen-coefficient square-function bound and its failure).** For A bounded self-adjoint and ‖P_0‖ ≤ γ < 1, let
m(ω) = (iωA + I − P_0)^{−1} and let K: ℝ∖{0} → 𝓛(ℍ_ℂ) be the kernel of the Fourier multiplier T_m (T_m u(t) = ∫K(t − s)u(s) ds for
a.e. t outside the support of every bounded compactly supported u ∈ L²). For A > 0 invertible this is K(σ) = e^{−σB}A^{−1}1_{σ>0},
B = A^{−1}(I − P_0).
(a) If P_0 = 0, then ∫_{ℝ∖0} |σ| ‖K(σ)^*u‖² dσ ≤ (1/4)‖u‖² for every bounded self-adjoint A and every u.
(b) Let 0 < γ < 1, N ≥ 2, and on ℂ^{2N} (basis e_0, …, e_{2N−1}) let A_ε e_n = ε^n e_n (0 < ε < 1); let Q have entries
Q_{2a, 2b+1} = (γ/π)(b − a + 1/2)^{−1} for 0 ≤ a, b < N and all other entries 0; P_0 := Q^*; u := N^{−1/2} Σ_{b<N} e_{2b+1}. Then
‖Q‖ ≤ γ, and with K_ε the kernel for (A_ε, P_0),
liminf_{ε→0} ∫_{ℝ∖0} |σ| ‖K_ε(σ)^*u‖² dσ ≥ (1/(4(1 + γ))) [1 + (γ/π)² (log(2N + 1) − 1)²].
In particular, for every γ ∈ (0, 1) there is no constant C(γ) with ∫|σ|‖K(σ)^*u‖² dσ ≤ C(γ)‖u‖² for all A and all ‖P_0‖ ≤ γ.

**P6 (literature).** P1 and P2 are not in print: [NZ] (Theorem 1.3, Remark 1.4) gives C^∞ for smooth G and C^{r−1} for G ∈ C^r,
so C¹ needs G ∈ C²; no published statement gives C¹ (or the α-Hölder endpoint of P2) for G ∈ C^{1,Dini} (or C^{1,α}) for this
degenerate equation with arbitrary A. Check in particular whether P2 follows from the C^α maximal-regularity theory of Arendt–Batty–Bu
(Studia Math. 160 (2004)) and Bu (Front. Math. China 10 (2015)) by a localization argument; and whether "square-Dini moduli of DG force
Lipschitz solutions" is known or refuted.

**P7 (optional, if time permits: a conditional reduction).** Assume (C¹_γ), γ < 1, and suppose that the bound of P5 holds with a
uniform constant C_W for all P_0 in {DG(z): ‖z‖ ≤ R}. If x is a bounded weak solution with ‖x‖_∞ ≤ R, J an open interval with closure
in (0, ∞), and ‖DG(x(t)) − DG(x(s))‖ ≤ ω(‖x(t) − x(s)‖) for s, t ∈ J with ω square-Dini, then ‖x′(t)‖ ≤ C/dist(t, ∂J) for a.e. t ∈ J.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step). P7 may be left NOT ATTEMPTED.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering (or label) of the version you
  read; for the paper, cite its labels.
- For P6: exact citations (theorem numbers and hypotheses, in the version you read) of anything that implies P1 or P2, or say that
  none was found, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
