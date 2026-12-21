# N052: reflectionless measures in codimension one (two-sided supports) and rotation-invariant measures

**STATUS: PROVED.** Claims 1a and 1a′ are proved (Theorem A, in the generality of UR domains). Claim 1b is proved (Theorem C, for 0 < s ≤ d−1). This is the constructor's claim; hostile audit and blind reconstruction are still pending.

Pacific timestamp: Sun Dec 20 11:21:57 PM PST 2026 (`TZ=America/Los_Angeles date`).

File history:

- 11:06 PM: checkpoint of the state, written at the coordinator's request.
- 11:13 PM: append 1, Theorem A in full.
- ~11:17 PM: append 2, Theorem C in full, comparison with [CLL26], numerics, audit guide, references.
- 11:18 PM: header and ledger updated.
- 11:21 PM: proofreading fixes (CLL hypotheses stated exactly, cutoff radius in Theorem C, sign in the summary).

## Claims ledger

| # | Claim | Status | Depends on |
|---|---|---|---|
| A | **Theorem A.** d ≥ 2, Ω ⊂ ℝ^d a UR domain (open, ∂Ω uniformly rectifiable, H^{d−1}(∂Ω∖∂_*Ω) = 0), σ = H^{d−1}\|_{∂Ω}, μ = hσ with h Borel, 0 < h ≤ C σ-a.e. If μ is reflectionless for the (d−1)-Riesz transform (Jaye–Nazarov sense), then Ω is an open half-space, ∂Ω is a hyperplane and h is constant. | [proved] | Lemma A.4, Lemma A.5, Weyl's lemma, gradient estimate for harmonic functions, De Giorgi structure theorem; boundary singular-integral facts for UR sets (MMMMM22 Prop. 3.4: (3.79), (3.81), (3.83)) |
| 1a | **Corollary A.1 (Claim 1a).** d ≥ 2 (in particular d ≥ 3), Γ the graph of a Lipschitz φ: ℝ^{d−1} → ℝ, μ = hH^{d−1}\|_Γ, 0 < h ≤ C a.e. (no lower bound c needed). Reflectionless ⇒ φ affine and h constant. | [proved] | Theorem A; Lipschitz graph domains are UR domains (CMM82/David) |
| 1a′ | **Corollary A.2 (Claim 1a′).** Same conclusion for two-sided chord-arc domains, NTA domains with AD-regular boundary, two-sided corkscrew domains with AD-regular boundary (these are UR domains: DJ90, recorded in MMMMM22 (2.48)). | [proved] | Theorem A; DJ90 |
| A.4 | Pointwise form: reflectionless ⇔ the renormalized principal value R̃μ equals a constant vector A σ-a.e. on Γ (direction ⇒ used). | [proved] | JN pairing, localization, (3.79), (3.81) |
| A.5 | Weak two-sided identities for E = W − A on Ω_± (divergence and curl tested against χ ∈ C_c^∞(ℝ^d)), with the jump term −(ω_d/2)∫χ dμ only in the divergence identity. | [proved] | smooth excision, Gauss–Green for sets of locally finite perimeter, De Giorgi blow-up, (3.81), (3.83) |
| C | **Theorem C (Claim 1b, extended).** d ≥ 2, 0 < s ≤ d−1, μ ≥ 0 rotation-invariant (SO(d)-invariant) with μ(B(x,r)) ≤ C_0 r^s. If μ is reflectionless for the s-Riesz transform, then μ = 0. | [proved] | polar disintegration (§4.2), Lemma C.1 (bounds), Lemma C.2 (shell lemma, s < d−1: div K_s = (d−1−s)\|z\|^{−s−1} > 0), Lemma C.2′ (s = d−1: Newton's shell theorem), dominated convergence. s ∈ (0,1) is already [PT15] (all measures); new for 1 ≤ s ≤ d−1. The requested range 1 < s < d−1 is part (i). |
| C.2 | Shell lemma: J(r,ρ) = −(d−1−s)ρ^{2−d}∫_0^ρ t^{d−1}F_r(t)dt < 0 for 0 < s < d−1; for s = d−1, J(r,ρ) = −ρ^{2−d}1_{ρ>r} (r ≠ ρ). | [proved] | flux identity for E_r = K_s∗σ_r; Vitali at t = r |
| N | Numerical checks: shell lemma (formula, sign, diagonal, control s ∈ (d−1,d)); endpoint s = d−1; weak identity of Lemma A.5(a) on an ellipsoid; flat constant ω_d/2. | [numerical] | `code_A/` (§6) |
| X | Not claimed: supports whose complement has one component (half-hyperplanes, one-sided pieces) or three or more components (Y-junctions), general UR sets, h vanishing on a set of positive measure, unbounded h, codimension ≥ 2. | — | — |

**Hypotheses actually used in Theorem A:** h ≤ C and h > 0 σ-a.e. (no positive lower bound); ∂Ω UR (only through the three boundary singular-integral facts listed and lower AD-regularity); two-sidedness in the sense H^{d−1}(∂Ω∖∂*Ω) = 0. No nontangential limits, no connectivity, no NTA/corkscrew condition, no Lipschitz-graph structure, no energy or L² deviation hypothesis, no large-scale lower mass bound.

## Novelty verdict: NEW AS FAR AS WE CAN TELL (Theorem A in codimension one; Theorem C for 1 ≤ s ≤ d−1)

- **Chen–Liu–Liu, arXiv:2609.32179 (Sep 2026), "Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs".** Read the introduction and main theorems. All of them assume 1 ≤ n < d, reflectionlessness in the JN13 class, upper growth (1.2) and a lower mass bound at large scales (1.3).
  - Thm 1.1: finite orthogonal energy E_P^⊥(μ) < ∞ ⇒ supp μ lies in a translate of P.
  - Thm 1.2: μ = (X_φ)_#(a dx) with φ globally Lipschitz, [φ]_{Ḣ^{1/2}} < ∞, 0 < c_0 ≤ a ≤ C_0, a − a_∞ ∈ L² ⇒ μ is flat.
  - Thm 1.3: μ flat outside a compact ball ⇒ μ flat.
  - Method: energy cutoff estimates and Fourier anti-locality.
  - They state explicitly (citing Tolsa's ICM 2026 survey) that the AD-regular codimension-one case is open.
  - In codimension one, Theorem A needs no energy, no L² deviation, no lower bound c_0 and no large-scale lower mass bound, only 0 < h ≤ C a.e. It covers every two-sided UR boundary, not just graphs.
  - CLL cover all n (including codimension ≥ 2), supports with finite orthogonal energy, and the "flat outside a compact set" class with arbitrary support inside the ball; Theorem A does not.
- **Tolsa, arXiv:2512.14534 (v. Feb 2026):** "It is not known if they are all n-flat even in the n-Ahlfors regular case with n = d−1." **Tolsa, ICM 2026 survey (Proc. ICM 2026, Vol. 2), Question 4.10:** classification known only for n = 1; 2 ≤ n ≤ d−1 open.
- **Jaye–Nazarov:**
  - [JN13]: the definition with uniform L² bounds; Question 1.2; Proposition 1.3, no nonzero reflectionless measures for s ∈ (d−1,d).
  - [JN19]: the renormalized pairing for infinite measures; Proposition 3.3, the same statement for s ∈ (d−1,d), as quoted on the sheet.
  - [JN14]: s = 1, AD-regular reflectionless measures are flat (Prop. 9.1).
  - Nothing on two-sided codimension-one supports, or on rotation-invariant measures for 1 ≤ s ≤ d−1.
- **Prat–Tolsa [PT15]:** no nonzero reflectionless measures for 0 < s < 1 (all measures), so Theorem C is new only for 1 ≤ s ≤ d−1.
- **Two-phase harmonic-measure literature** (Kenig–Toro 2006, Kenig–Preiss–Toro 2009, Badger 2011, Azzam–Mourgoglou–Tolsa–Volberg 2019, Prat–Puliatti–Tolsa 2021): about harmonic measure / Riesz transform of harmonic measure on two-sided boundaries; no statement "R̃μ constant on a two-sided boundary ⇒ flat" found.
- **Marín–Martell–D. Mitrea–I. Mitrea–M. Mitrea [MMMMM22] (2022 monograph on singular integrals, quantitative flatness and UR domains):** characterizes half-spaces via constancy of the normal and related operator identities; no reflectionless statement. We use its Proposition 3.4 and (2.48) as tools. **Mitrea–Mitrea–Verdera, Anal. PDE 9 (2016), Theorems 1.1 and 1.4:** regularity (C^{1+α}, VMO normal) of *compact-boundary* domains characterized via the boundary Riesz transforms R_j1; for compact boundaries R_j1 is never constant, and our unbounded-support/variable-density setting is not covered.
- **Web searches (rotation-invariant / radial reflectionless measures; codimension-one two-sided rigidity):** nothing found. An unrefereed September 2026 preprint on the higher-codimension David–Semmes problem (2 ≤ n ≤ d−2) uses reflectionless limits supported on planes (density rigidity on a plane) only; it does not address non-flat supports or codimension one.
- **Caveat:** the core argument of Theorem A (gluing ±(W − A) into a harmonic vector field) is short; it could be regarded as folklore by experts. We found no written source.

## Readings (done)

Problem sheet N052 (Question 1.2 verbatim, known cases); `targets/ROLES.md`; `targets/FIFTH_PASS_CANDIDATES.md` §1 (lines 59–168: the sketch, KPT-cone remark, risks); JN19 §2 (renormalized pairing for infinite measures), JN13 definition; PT15; CLL26 intro/main theorems; Tol25 intro; Tol26 §4; MMMMM22 Prop. 3.4 and (2.48); Verchota 1984 (nontangential jump relations on Lipschitz domains, used only as an alternative route); MMV16 statements.

## Summary of the arguments (full details in §§1–4 below)

Notation: ω_d = H^{d−1}(S^{d−1}); K(x) = x/|x|^d = ∇Φ, div K = ω_d δ_0; Ω_+ = Ω, Ω_− = ℝ^d∖Ω̄, Γ = ∂Ω; ν = outer unit normal of Ω_+ on the reduced boundary ∂*Ω_+ (the outer normal of Ω_− is −ν).

**Renormalized field.** R̃μ(x) = lim_{ε→0} ∫_{|x−y|>ε} [K(x−y) − K(−y)1_{|y|>1}] dμ(y) on Γ; W(x) = ∫ [K(x−y) − K(−y)1_{|y|>1}] dμ(y) off Γ (converges by the growth bounds (G1) ∫_{1<|y|<R}|y|^{1−d}dμ ≤ C(1+log R), (G2) ∫_{|y|≥R}|y|^{−d}dμ ≤ C/R). Localization on B(0,M): μ = μ_1 + μ_2, μ_1 = μ\|_{B(0,2M)}, W = W_1 − a_1 + W_2 with W_2 smooth, divergence- and curl-free on B(0,2M), a_1 a constant vector.

**Lemma A.4.** For mean-zero Lipschitz f with compact support, the JN pairing satisfies ⟨T(fμ),1⟩ = −∫ f · R̃μ dμ. Hence reflectionless ⇒ R̃μ = A σ-a.e. for a constant vector A.

**Lemma A.5.** With E = W − A and χ ∈ C_c^∞(ℝ^d):
- ∫_{Ω_±} E·∇χ dx = ±∫_Γ χ ν·(R̃μ − A) dσ − (ω_d/2) ∫ χ dμ;
- ∫_{Ω_±} (E_k ∂_jχ − E_j ∂_kχ) dx = ±∫_Γ χ [ν_j (R̃μ − A)_k − ν_k (R̃μ − A)_j] dσ.

Key pointwise input, for σ-a.e. y ∈ ∂*Ω_+: Θ^±(y) := ∫_{Ω_±} K(x−y)·∇χ(x) dx = ±P(y) − (ω_d/2)χ(y), where P(y) = p.v.∫_Γ χ(x)K(x−y)·ν(x) dσ(x); proved with the smooth excision η_ε(x) = η(|x−y|/ε), Gauss–Green on Ω_±, the De Giorgi blow-up to a half-space, and ∫_{half-space} η′(|z|)|z|^{1−d} dz = ω_d/2. The curl analogue has no jump term. Then (3.83) (antisymmetry of the p.v. operators) moves the principal value onto h.

**Step 3.** G := E on Ω_+, G := −E on Ω_−. By Lemma A.5 and R̃μ = A: div G = 0 and curl G = 0 in D′(ℝ^d); G ∈ L^1_loc; ΔG_k = ∂_k div G + Σ_j ∂_j(∂_jG_k − ∂_kG_j) = 0; Weyl's lemma: G is harmonic on ℝ^d.

**Step 4.** ⨍_{B_R}|G| ≤ C(1 + log R): the near part is ≤ ω_d R μ(B_{2R}) in L¹(B_R), the far part is bounded by (G1)–(G2). The gradient estimate |∇G_k(x)| ≤ C_d R^{−1} ⨍_{B(x,R)}|G_k| → 0 then gives G ≡ b, a constant.

**Step 5.** E = b on Ω_+. Lemma A.5 with R̃μ = A gives b·ν = −(ω_d/2)h and b_kν_j = b_jν_k σ-a.e. Since h > 0, b ≠ 0, so ν = −b/|b| σ-a.e. and h = 2|b|/ω_d is constant. Dχ_{Ω_+} = (b/|b|)σ, so χ_{Ω_+} depends only on x·b, monotonically, and Ω_+ is a.e. a half-space H. Then Γ = supp σ = ∂H, and openness of Ω_+ gives Ω_+ = H exactly.

**Theorem C.** Disintegrate μ = ∫ σ_r dν(r) (σ_r the normalized surface measure on the sphere of radius r) and test with f_i = x_i φ(|x|) (mean zero by symmetry). Let J(r,ρ) := ∬ (x−y)·y |x−y|^{−s−1} dσ_r(x) dσ_ρ(y).

- Shell lemma C.2 (s < d−1): J(r,ρ) = −(d−1−s) ρ^{2−d} ∫_0^ρ t^{d−1} F_r(t) dt < 0, where F_r is the spherical average of |·|^{−s−1}∗σ_r. Then Σ_i ⟨T^i(f_iμ),1⟩ = ∬ φ(ρ) J(r,ρ) dν(r) dν(ρ) < 0.
- For s = d−1, Newton's theorem gives J(r,ρ) = −ρ^{2−d}1_{ρ>r}, and with the diagonal treated directly, Σ_i ⟨T^i(f_iμ),1⟩ = −½∬ φ(max(r,ρ)) max(r,ρ)^{2−d} dν dν < 0.

Either way this contradicts reflectionlessness unless μ = 0. Numerics: see §6.

---

# Detailed proofs (append 1, Sun Dec 20 11:13 PM PST 2026: Theorem A in full)

## 1. Setting, conventions and cited tools

### 1.1 Kernel facts

d ≥ 2, K(z) = z/|z|^d, ω_d = H^{d−1}(S^{d−1}).

- (K1) K = ∇Φ with Φ(z) = −|z|^{2−d}/(d−2) (d ≥ 3), Φ(z) = log|z| (d = 2). In D′(ℝ^d): div K = ω_d δ_0. On ℝ^d∖{0}: div K = 0 and ∂_jK_k = ∂_kK_j.
- (K2) |K(z)| = |z|^{1−d}; ‖DK(z)‖ ≤ (d−1)|z|^{−d}; hence for |y| ≥ 2|x|: |K(x−y) − K(−y)| ≤ d2^d |x| |y|^{−d} (mean value theorem; |tx − y| ≥ |y|/2 on the segment).
- (K3) For η as in §3.3 below (η ∈ C^∞(ℝ), η = 0 on (−∞,1], η = 1 on [2,∞)) and any open half-space H through 0: ∫_H η′(|z|)|z|^{1−d} dz = ½ω_d ∫_0^∞ η′(t) dt = ω_d/2 (polar coordinates; a half-space through 0 contains exactly half of every sphere centred at 0).
- (K4) K(z)·z/|z| = |z|^{1−d}.

### 1.2 Reflectionless measures (Jaye–Nazarov)

Let μ ≥ 0 be a Radon measure on ℝ^d with μ(B(x,r)) ≤ C_1 r^{d−1} for all x ∈ ℝ^d, r > 0. Then (dyadic decomposition):

- (G1) ∫_{1<|y|<R} |y|^{1−d} dμ(y) ≤ C(1 + log R) for R > 1;
- (G2) ∫_{|y|≥R} |y|^{−d} dμ(y) ≤ C/R for R > 0;
- (G3) ∫_{B(x,r)} |x−y|^{2−d} dμ(y) ≤ C r.

For f, ψ Lipschitz with compact support (scalar), the pairing [JN19 §2]

  ⟨T(fμ), ψ⟩ := ½ ∬ K(x−y) [f(y)ψ(x) − ψ(y)f(x)] dμ(x) dμ(y)

is absolutely convergent (the bracket is O(|x−y|) and vanishes unless x or y lies in supp f ∪ supp ψ; use (G3)). It is the antisymmetrization of ∫ψ(x) ∫K(x−y) f(y) dμ(y) dμ(x). If moreover ∫ f dμ = 0, supp f ⊂ B(0,ρ_0), and ψ = 1 on B(0,2ρ_0), then for |x| ≥ 2ρ_0, T(fμ)(x) := ∫K(x−y)f(y)dμ(y) = ∫[K(x−y) − K(x)] f(y) dμ(y) = O(|x|^{−d}), and

  ⟨T(fμ), 1⟩ := ⟨T(fμ), ψ⟩ + ∫ T(fμ)(x)(1 − ψ(x)) dμ(x)

converges absolutely by (G2) and does not depend on ψ. **μ is reflectionless** if ⟨T(fμ),1⟩ = 0 (a vector in ℝ^d) for every such f.

The JN13 definition additionally assumes that the regularized operators are bounded on L²(μ) uniformly in the regularization δ and defines the pairing as the limit of the regularized pairings. For μ as in Theorem A the uniform L² bound holds (Γ is UR, h ≤ C; see (S1) below), and for any standard regularization (K_δ odd, K_δ = K on |z| ≥ δ, |K_δ(z)| ≤ C|z|^{1−d}) the regularized pairings converge to the one above by dominated convergence: the antisymmetrized integrands are dominated by C|x−y|^{2−d}, and the tail term is unchanged once δ < ρ_0. So both definitions give the same class here.

### 1.3 Geometric measure theory

For a Lebesgue measurable E ⊂ ℝ^d: ∂_*E is the measure-theoretic boundary (points where neither E nor its complement has density 0), ∂*E the reduced boundary, ν_E the measure-theoretic outer unit normal.

- (F1) Federer's criterion [EG §5.11, Thm 1]: if H^{d−1}(∂_*E ∩ K) < ∞ for each compact K, then E has locally finite perimeter.
- (F2) De Giorgi structure theorem [EG §5.7–5.8; Maggi Thms 15.5, 15.9]: if E has locally finite perimeter, then Dχ_E = −ν_E H^{d−1}|_{∂*E} and |Dχ_E| = H^{d−1}|_{∂*E}. Hence Gauss–Green: ∫_E div F dx = ∫_{∂*E} F·ν_E dH^{d−1} for F ∈ C_c^1(ℝ^d;ℝ^d). Blow-up: for y ∈ ∂*E, (E − y)/r → {z : z·ν_E(y) < 0} in L¹_loc(ℝ^d) as r → 0.
- (F3) [EG §5.8, Lemma 1 and Thm 2; Federer 4.5.6]: ∂*E ⊂ ∂_*E and H^{d−1}(∂_*E ∖ ∂*E) = 0.

### 1.4 Singular integrals on UR sets [MMMMM22, Proposition 3.4]

Let Σ ⊂ ℝ^d be a closed UR set (Ahlfors regular and uniformly rectifiable), σ = H^{d−1}|_Σ, and k ∈ C^N(ℝ^d∖{0}) odd and positively homogeneous of degree 1−d (N = N(d) large). For f ∈ L¹(Σ, σ(x)/(1+|x|^{d−1})) set T_εf(x) = ∫_{Σ, |x−y|>ε} k(x−y) f(y) dσ(y), T_*f = sup_{ε>0}|T_εf|. Then (we use p = 2 and the trivial weight):

- (S1) [(3.79)] ‖T_*f‖_{L²(σ)} ≤ C‖f‖_{L²(σ)};
- (S2) [(3.81)] for every f ∈ L¹(Σ, σ(x)/(1+|x|^{d−1})) the limit Tf(x) = lim_{ε→0} T_εf(x) exists for σ-a.e. x, and T is bounded on L²(σ);
- (S3) [(3.83)] the real transpose of T on L²(σ) is −T: ∫(Tf) g dσ = −∫ f (Tg) dσ for f, g ∈ L²(σ).

We apply this with k = K_j (j = 1, …, d); T_j denotes the p.v. operator with kernel K_j(x−y), and T = (T_1, …, T_d). (These facts go back to David–Semmes for UR sets; Hofmann–Mitrea–Taylor [HMT10] for the domain versions.)

### 1.5 UR domains [MMMMM22, Definition 2.6]

An open, nonempty, proper Ω ⊂ ℝ^d is a **UR domain** if ∂Ω is a UR set and H^{d−1}(∂Ω∖∂_*Ω) = 0. Examples: Lipschitz graph domains; bounded Lipschitz domains; every open set satisfying a two-sided corkscrew condition with Ahlfors regular boundary [MMMMM22 (2.48), from David–Jerison 1990, Thm 1], in particular NTA domains with Ahlfors regular boundary, two-sided chord-arc domains; also disconnected examples such as slabs.

## 2. Statements

**Theorem A.** Let d ≥ 2, Ω ⊂ ℝ^d a UR domain, Γ := ∂Ω, σ := H^{d−1}|_Γ, h: Γ → [0,∞) Borel with 0 < h ≤ C σ-a.e., μ := hσ. If μ is reflectionless for the (d−1)-Riesz transform (§1.2, either definition), then there are a unit vector e and c ∈ ℝ with Ω = {x : x·e > c}. Consequently Γ = {x·e = c} and h is σ-a.e. equal to a positive constant.

**Corollary A.1 (Claim 1a).** Let d ≥ 2, φ: ℝ^{d−1} → ℝ Lipschitz, Γ = {(x′, φ(x′))}, μ = h H^{d−1}|_Γ with 0 < h ≤ C a.e. If μ is reflectionless for the (d−1)-Riesz transform, then φ is affine and h is a.e. constant.

*Proof.* Ω := {x_d > φ(x′)} is open with ∂Ω = Γ; Γ is Ahlfors regular and UR (it is the image of ℝ^{d−1} under the bi-Lipschitz map x′ ↦ (x′, φ(x′)), which serves as the Lipschitz map in the UR definition at every location and scale). At every point of Γ both Ω and ℝ^d∖Ω̄ contain a truncated open cone with vertex at that point and aperture depending only on Lip φ, so neither has density 0 there: Γ ⊂ ∂_*Ω. Thus Ω is a UR domain; Theorem A gives Ω = {x·e > c}; since Γ = {x·e = c} is the graph of φ, e·e_d ≠ 0 and φ is affine. ∎

**Corollary A.2 (Claim 1a′).** The conclusion of Theorem A holds when Ω is any open set satisfying a two-sided corkscrew condition with Ahlfors regular boundary, in particular for NTA domains with Ahlfors regular boundary and two-sided chord-arc domains in the sense of [HMT10]. *Proof.* These are UR domains [MMMMM22 (2.48)]. ∎

## 3. Proof of Theorem A

Throughout, Ω_+ := Ω, Ω_− := ℝ^d∖Ω̄, and ν := ν_{Ω_+} on ∂*Ω_+.

### 3.1 Preliminaries

**(P1) Geometry.** Γ is Ahlfors regular, so |Γ| = 0 and σ(B(x,r)) ≤ C r^{d−1} for all x ∈ ℝ^d, r > 0 (for x ∉ Γ use a ball of radius 2r centred on Γ; if Γ is bounded and r > diam Γ, use σ(Γ) ≤ C(diam Γ)^{d−1}). Every point of Γ lies in supp σ (lower Ahlfors regularity), so supp σ = Γ. Since ∂_*Ω_+ ⊂ Γ, Ω_+ has locally finite perimeter by (F1). By (F3) and H^{d−1}(Γ∖∂_*Ω_+) = 0, also H^{d−1}(Γ∖∂*Ω_+) = 0; by (F2), Dχ_{Ω_+} = −νσ and |Dχ_{Ω_+}| = σ. Since χ_{Ω_−} = 1 − χ_{Ω_+} a.e., Dχ_{Ω_−} = νσ: Ω_− has locally finite perimeter, ∂*Ω_− = ∂*Ω_+, with outer normal −ν. Gauss–Green: for F ∈ C_c^1(ℝ^d;ℝ^d),

  ∫_{Ω_±} div F dx = ± ∫_Γ F·ν dσ.  (3.1)

Blow-ups at y ∈ ∂*Ω_+: (Ω_+ − y)/r → H_y^− := {z·ν(y) < 0} and (Ω_− − y)/r → H_y^+ := {z·ν(y) > 0} in L¹_loc.

**(P2) Growth.** μ(B(x,r)) ≤ C_1 r^{d−1} for all x, r; μ has no atoms; supp μ = Γ (h > 0 a.e.); μ ≠ 0. (G1)–(G3) hold.

**(P3) The field off Γ.** For x ∉ Γ let W(x) := ∫[K(x−y) − K(−y)1_{|y|>1}] dμ(y). This converges absolutely (no singularity since dist(x,Γ) > 0; for |y| ≥ max(1, 2|x|) use (K2) and (G2)), and locally uniformly with all x-derivatives on compact subsets of ℝ^d∖Γ. Hence W ∈ C^∞(ℝ^d∖Γ) with div W = 0 and ∂_jW_k = ∂_kW_j there (by (K1)).

**(P4) Localization.** Fix M ≥ 1. Put μ_1 := μ|_{B(0,2M)}, μ_2 := μ − μ_1, h_1 := h 1_{B(0,2M)}. For x ∈ B(0,2M)∖Γ,

  W(x) = W_1(x) − a_1 + W_2(x),  W_1(x) := ∫K(x−y) dμ_1(y),  a_1 := ∫K(−y)1_{|y|>1} dμ_1(y),  W_2(x) := ∫[K(x−y) − K(−y)] dμ_2(y)

(1_{|y|>1} = 1 on supp μ_2 since 2M ≥ 2). a_1 is a finite constant vector (|K(−y)| ≤ 1 on |y| > 1, μ_1 finite). Since dist(x, supp μ_2) ≥ 2M − |x| > 0 for |x| < 2M, W_2 ∈ C^∞(B(0,2M)) with div W_2 = 0 and curl W_2 = 0 on B(0,2M).

**(P5) Local integrability.** For every y and R, ∫_{B(0,R)}|x−y|^{1−d} dx ≤ ∫_{B(y,R)}|x−y|^{1−d} dx = ω_d R (rearrangement). Hence ∫_{B(0,R)}|W_1| ≤ ω_d R μ(B(0,2M)), and W ∈ L¹_loc(ℝ^d) (on B(0,M), W = W_1 − a_1 + W_2 with W_2 bounded).

### 3.2 Lemma A.4: the pointwise form of reflectionlessness

Renormalized principal value on Γ: R̃_εμ(x) := ∫_{|x−y|>ε}[K(x−y) − K(−y)1_{|y|>1}] dμ(y) (absolutely convergent for each ε > 0) and R̃μ(x) := lim_{ε→0} R̃_εμ(x) where the limit exists.

**Lemma A.4.** Under the hypotheses of Theorem A (here only h ≤ C, UR and μ ≠ 0 are used):

1. For M ≥ 1 and σ-a.e. x ∈ Γ ∩ B(0,M), R̃μ(x) exists and R̃μ(x) = T(h_1)(x) − a_1 + W_2(x). Moreover sup_{0<ε<M} |R̃_εμ(x)| ≤ m_M(x) := T_*(h_1)(x) + μ(B(0,2M)) + sup_{B(0,M)}|W_2|, and m_M ∈ L²(σ|_{B(0,M)}) ⊂ L¹(σ|_{B(0,M)}).
2. For every Lipschitz f with compact support and ∫f dμ = 0: ⟨T(fμ), 1⟩ = −∫ f R̃μ dμ.
3. If μ is reflectionless, there is a constant vector A ∈ ℝ^d with R̃μ = A σ-a.e. on Γ.

*Proof of 1.* For x ∈ Γ∩B(0,M) and 0 < ε < M, every y ∈ supp μ_2 has |x−y| ≥ M > ε and |y| > 1, so

  R̃_εμ(x) = T_ε(h_1)(x) − a_1(x,ε) + W_2(x),  a_1(x,ε) := ∫_{|x−y|>ε} K(−y)1_{|y|>1} dμ_1(y).

Each piece converges absolutely. As ε → 0, a_1(x,ε) → a_1 (dominated convergence; μ_1({x}) = 0) and |a_1(x,ε)| ≤ μ(B(0,2M)); T_ε(h_1)(x) → T(h_1)(x) σ-a.e. by (S2) (h_1 is bounded with compact support) and |T_ε(h_1)| ≤ T_*(h_1) ∈ L²(σ) by (S1).

*Proof of 2.* Let supp f ⊂ B(0,ρ_0), ρ_0 ≥ 1, choose ψ Lipschitz with compact support, 0 ≤ ψ ≤ 1, ψ = 1 on B(0,2ρ_0), and M > ρ_0 with supp ψ ⊂ B(0,M). Write ⟨T(fμ),1⟩ = I_1 + I_2 with I_1 = ⟨T(fμ),ψ⟩, I_2 = ∫T(fμ)(1−ψ)dμ.

- *I_1.* By dominated convergence (majorant from (G3)), I_1 = lim_{ε→0} ½∬_{|x−y|>ε} K(x−y)[f(y)ψ(x) − ψ(y)f(x)] dμ dμ. On {|x−y| > ε} both terms are absolutely integrable, and swapping x ↔ y (K odd) shows that they contribute equally, so I_1 = −lim_{ε→0} ∫ f(x) T_ε(ψμ)(x) dμ(x), where T_ε(ψμ)(x) := ∫_{|x−y|>ε} K(x−y)ψ(y) dμ(y).
- *I_2.* For y ∈ supp f and x ∈ supp(1−ψ), |x| ≥ 2ρ_0 ≥ 2|y|, so |K(x−y) − K(x)| ≤ d2^d ρ_0 |x|^{−d}; by (G2) the double integral of (1−ψ(x))|K(x−y) − K(x)||f(y)| is finite. Using ∫f dμ = 0 for each fixed x and then Fubini and the oddness of K:
  I_2 = ∬(1−ψ(x))[K(x−y) − K(x)] f(y) dμ(y) dμ(x) = −∫ f(y) G̃(y) dμ(y),  G̃(y) := ∫[K(y−x) − K(−x)](1−ψ(x)) dμ(x).
- *Comparison.* For y ∈ supp f and 0 < ε < ρ_0: if 1−ψ(x) ≠ 0 then |y−x| ≥ ρ_0 > ε and |x| > 1. Splitting absolutely convergent integrals,
  T_ε(ψμ)(y) + G̃(y) − R̃_εμ(y) = ∫_{|y−x|>ε} K(−x)1_{|x|>1} ψ(x) dμ(x) =: c_ψ(y,ε),
  and |c_ψ(y,ε) − c_ψ| ≤ μ(B(y,ε)) ≤ C_1 ε^{d−1}, where c_ψ := ∫K(−x)1_{|x|>1}ψ(x) dμ(x).
- *Conclusion.* −∫f T_ε(ψμ) dμ − ∫f G̃ dμ = −∫f R̃_εμ dμ − ∫f c_ψ(·,ε) dμ. As ε → 0 the left side tends to I_1 + I_2; ∫f c_ψ(·,ε) dμ → c_ψ ∫f dμ = 0; and ∫f R̃_εμ dμ → ∫f R̃μ dμ by dominated convergence with majorant C‖f‖_∞ m_M (item 1; dμ = h dσ, h ≤ C).

*Proof of 3.* R̃μ ∈ L¹_loc(μ) by item 1. Fix η Lipschitz with compact support and ∫η dμ = 1 (possible since μ ≠ 0), and put A := ∫η R̃μ dμ. For any Lipschitz g with compact support, f := g − (∫g dμ)η is admissible, so item 2 and reflectionlessness give ∫ g (R̃μ − A) dμ = 0. Hence (R̃μ − A)μ = 0 as a vector measure, i.e. R̃μ = A μ-a.e., i.e. σ-a.e. on Γ because h > 0 σ-a.e. ∎

(Item 2 also gives the converse: R̃μ = A σ-a.e. implies reflectionless. Not needed.)

### 3.3 Lemma A.5: weak two-sided identities

Fix χ ∈ C_c^∞(ℝ^d). For y ∈ Γ put

  P_r(y) := ∫_{Γ, |x−y|>r} χ(x) K(x−y)·ν(x) dσ(x),  P(y) := lim_{r→0} P_r(y),
  P_{jk}(y) := lim_{r→0} ∫_{Γ, |x−y|>r} χ(x)[ν_j(x)K_k(x−y) − ν_k(x)K_j(x−y)] dσ(x).

Since K(x−y) = −K(y−x), (S2) applied to the bounded compactly supported functions χν_j shows that these limits exist σ-a.e. and

  P = −Σ_j T_j(χν_j),  P_{jk} = −T_k(χν_j) + T_j(χν_k)  σ-a.e.  (3.2)

**Lemma A.5(a) (pointwise identities).** Let y ∈ ∂*Ω_+ be a point where P(y) and all P_{jk}(y) exist (σ-a.e. y ∈ Γ). Then

  Θ^±(y) := ∫_{Ω_±} K(x−y)·∇χ(x) dx = ±P(y) − (ω_d/2) χ(y),
  Θ^±_{jk}(y) := ∫_{Ω_±} [K_k(x−y)∂_jχ(x) − K_j(x−y)∂_kχ(x)] dx = ±P_{jk}(y).

*Proof.* The integrals converge absolutely (|K(x−y)| = |x−y|^{1−d} is locally integrable). Fix η ∈ C^∞(ℝ), 0 ≤ η ≤ 1, η = 0 on (−∞,1], η = 1 on [2,∞), and put η_ε(x) := η(|x−y|/ε). Then η_ε ∈ C^∞(ℝ^d), η_ε = 0 near y, η_ε → 1 on ℝ^d∖{y}; by dominated convergence Θ^±(y) = lim_{ε→0} ∫_{Ω_±} η_ε K(x−y)·∇χ dx.

*Divergence identity.* F_ε(x) := χ(x)η_ε(x)K(x−y) belongs to C_c^∞(ℝ^d;ℝ^d), and by (K1), div F_ε = η_ε K(x−y)·∇χ + χ K(x−y)·∇η_ε. By (3.1),

  ∫_{Ω_±} η_ε K(x−y)·∇χ dx = ± ∫_Γ χ η_ε K(x−y)·ν dσ(x) − ∫_{Ω_±} χ(x) K(x−y)·∇η_ε(x) dx.

- *Excision term.* ∇η_ε(x) = ε^{−1}η′(|x−y|/ε)(x−y)/|x−y|, so by (K4) and the substitution x = y + εz,
  ∫_{Ω_±} χ K(x−y)·∇η_ε dx = ∫_{(Ω_±−y)/ε} χ(y+εz) η′(|z|)|z|^{1−d} dz → χ(y) ∫_{H_y^∓} η′(|z|)|z|^{1−d} dz = (ω_d/2) χ(y).
  This uses the L¹_loc convergence of the blow-ups (P1), the fact that η′(|z|)|z|^{1−d} is bounded and supported in {1 ≤ |z| ≤ 2}, the uniform continuity of χ, and (K3).
- *Boundary term.* For x ≠ y, η_ε(x) = ∫_1^2 η′(t) 1_{|x−y|>εt} dt. Fubini on Γ × [1,2] (integrand bounded by ε^{1−d}|χ||η′|) gives ∫_Γ χ η_ε K(x−y)·ν dσ = ∫_1^2 η′(t) P_{εt}(y) dt → P(y), because sup_{t∈[1,2]}|P_{εt}(y) − P(y)| → 0 and ∫_1^2 η′ = 1.

Hence Θ^±(y) = ±P(y) − (ω_d/2)χ(y).

*Curl identity.* F^{jk}_ε := χη_ε[K_k(x−y)e_j − K_j(x−y)e_k] has

  div F^{jk}_ε = η_ε[K_k∂_jχ − K_j∂_kχ] + χ[K_k∂_jη_ε − K_j∂_kη_ε] + χη_ε[∂_jK_k − ∂_kK_j](x−y).

The last bracket vanishes off y by (K1). The middle bracket vanishes because ∇η_ε(x) and K(x−y) are both parallel to x−y. By (3.1) and the same smooth-truncation argument, ∫_{Ω_±} η_ε[K_k∂_jχ − K_j∂_kχ] dx = ±∫_Γ χη_ε[ν_jK_k − ν_kK_j](x−y) dσ(x) → ±P_{jk}(y). There is no excision term. ∎

**Lemma A.5(b) (integrated identities).** Let A ∈ ℝ^d be a constant vector and E := W − A on ℝ^d∖Γ. For every χ ∈ C_c^∞(ℝ^d):

  (A.5a) ∫_{Ω_±} E·∇χ dx = ± ∫_Γ χ ν·(R̃μ − A) dσ − (ω_d/2) ∫ χ dμ;
  (A.5b) ∫_{Ω_±} (E_k∂_jχ − E_j∂_kχ) dx = ± ∫_Γ χ [ν_j(R̃μ − A)_k − ν_k(R̃μ − A)_j] dσ.

*Proof.* Choose M ≥ 1 with supp χ ⊂ B(0,M) and use (P4): on B(0,2M)∖Γ, E = W_1 + F with F := W_2 − a_1 − A ∈ C^∞(B(0,2M)), div F = 0, curl F = 0 on B(0,2M).

- *Smooth part.* (3.1) applied to χF (extended by 0), together with div F = 0 and curl F = 0 on supp χ, gives
  ∫_{Ω_±} F·∇χ dx = ±∫_Γ χ ν·F dσ  and  ∫_{Ω_±}(F_k∂_jχ − F_j∂_kχ) dx = ±∫_Γ χ(ν_jF_k − ν_kF_j) dσ.
- *Singular part.* Fubini applies: by (P5), ∫|K(x−y)||∇χ(x)| dx ≤ C_χ uniformly in y, and μ_1 is finite. With Lemma A.5(a),
  ∫_{Ω_±} W_1·∇χ dx = ∫ Θ^±(y) dμ_1(y) = ± ∫ P h_1 dσ − (ω_d/2) ∫ χ h_1 dσ,  and  ∫χh_1 dσ = ∫χ dμ.
- *Moving the p.v. onto h_1.* By (3.2) and (S3), ∫ P h_1 dσ = −Σ_j ∫ T_j(χν_j) h_1 dσ = Σ_j ∫ χν_j T_j(h_1) dσ = ∫_Γ χ ν·T(h_1) dσ.
- *Conclusion.* By Lemma A.4(1), T(h_1) = R̃μ + a_1 − W_2 σ-a.e. on Γ∩B(0,M) ⊃ Γ∩supp χ. Adding the smooth part:
  ∫_{Ω_±} E·∇χ = ±∫_Γ χν·(R̃μ + a_1 − W_2) dσ ± ∫_Γ χν·(W_2 − a_1 − A) dσ − (ω_d/2)∫χ dμ, which is (A.5a).
- The curl identity is identical: ∫_{Ω_±}(W_{1,k}∂_jχ − W_{1,j}∂_kχ) = ±∫P_{jk}h_1 dσ = ±∫χ[ν_jT_k(h_1) − ν_kT_j(h_1)] dσ by (3.2) and (S3), then add the smooth part. ∎

*Consistency checks.*

- Adding the two signs in (A.5a) gives ∫_{ℝ^d} E·∇χ = −ω_d∫χ dμ, i.e. div W = ω_dμ in D′(ℝ^d) (Gauss's law). Adding the two signs in (A.5b) gives curl W = 0 in D′(ℝ^d).
- Flat case: Γ = {x_d = 0}, h ≡ c, Ω_+ = {x_d > 0}, ν = −e_d, R̃μ = 0 = A, W = (ω_d/2)c sgn(x_d)e_d; then (A.5a) on Ω_+ reads −(ω_d/2)c∫_{x_d=0}χ = −(ω_d/2)∫χ dμ.
- Numerics: `code_A/weak_jump_check.py` confirms Lemma A.5(a) on an ellipsoid to 10 digits; `code_A/flat_constant_check.py` confirms (K3)/the plane field ω_d/2.

### 3.4 Step 3: the glued field is harmonic on ℝ^d

Assume μ is reflectionless; let A be as in Lemma A.4(3), so R̃μ = A σ-a.e., and E := W − A. Define G := E on Ω_+ and G := −E on Ω_− (a.e. defined since |Γ| = 0). Then G ∈ L¹_loc(ℝ^d) by (P5), and subtracting the "−" versions of (A.5a), (A.5b) from the "+" versions gives, for all χ ∈ C_c^∞(ℝ^d),

  ∫ G·∇χ dx = 2∫_Γ χ ν·(R̃μ − A) dσ = 0,  ∫ (G_k∂_jχ − G_j∂_kχ) dx = 2∫_Γ χ[ν_j(R̃μ−A)_k − ν_k(R̃μ−A)_j] dσ = 0.

So div G = 0 and ∂_jG_k = ∂_kG_j in D′(ℝ^d), whence ΔG_k = ∂_k(div G) + Σ_j ∂_j(∂_jG_k − ∂_kG_j) = 0 in D′(ℝ^d). By Weyl's lemma each G_k agrees a.e. with a harmonic function on ℝ^d; we use that representative.

(The jump term −(ω_d/2)∫χ dμ appears with the same sign for Ω_+ and Ω_− and cancels in the difference; this is exactly why the *odd* gluing ±E is the right one, while the tangential/normal p.v. terms appear with opposite signs and add up to 2∫χν·(R̃μ−A), which vanishes because R̃μ is constant.)

### 3.5 Step 4: growth bound and Liouville

**Claim.** ⨍_{B(0,R)} |G| ≤ C(1 + log R) for R ≥ 2.

*Proof.* For x ∈ B(0,R)∖Γ split μ = μ′ + μ″ with μ′ := μ|_{B(0,2R)}:

  W(x) = ∫K(x−y)dμ′(y) − ∫K(−y)1_{|y|>1}dμ′(y) + ∫[K(x−y) − K(−y)]dμ″(y) =: I(x) − II + III(x).

- ∫_{B(0,R)}|I| ≤ ω_d R μ(B(0,2R)) ≤ C R^d by (P5) and (P2), so ⨍_{B(0,R)}|I| ≤ C.
- |II| ≤ ∫_{1<|y|<2R}|y|^{1−d}dμ ≤ C(1 + log R) by (G1).
- |III(x)| ≤ d2^d |x| ∫_{|y|≥2R}|y|^{−d}dμ ≤ C by (K2) and (G2).

Finally |G| = |W − A| a.e. ∎

For x ∈ ℝ^d and R ≥ 2(|x|+1), B(x,R) ⊂ B(0,2R), so the gradient estimate for harmonic functions [Evans, PDE, §2.2, Thm 7] gives |∇G_k(x)| ≤ C_d R^{−1} ⨍_{B(x,R)}|G_k| ≤ C_d 2^d R^{−1} ⨍_{B(0,2R)}|G| ≤ C(1 + log 2R)/R → 0. Hence ∇G ≡ 0, and G ≡ b for a constant vector b. This is the only place where the size of μ at large scales enters.

### 3.6 Step 5: identification of Ω

Now E = b a.e. on Ω_+. Insert this into (A.5a), (A.5b) for Ω_+ with R̃μ = A σ-a.e. and apply (3.1) to χb:

  ∫_Γ χ (b·ν) dσ = ∫_{Ω_+} b·∇χ = −(ω_d/2)∫χ h dσ,  ∫_Γ χ(ν_jb_k − ν_kb_j) dσ = ∫_{Ω_+}(b_k∂_jχ − b_j∂_kχ) = 0

for all χ ∈ C_c^∞(ℝ^d). Hence, σ-a.e. on Γ:

  b·ν = −(ω_d/2) h  and  ν_jb_k = ν_kb_j for all j, k.

Since h > 0 σ-a.e. and σ ≠ 0, b ≠ 0. Put e := b/|b|. Then ν ∥ e and b·ν < 0 force ν = −e σ-a.e., and h = 2|b|/ω_d σ-a.e.: **h is constant**.

*Shape.* Dχ_{Ω_+} = −νσ = eσ. For v ⊥ e, ∂_vχ_{Ω_+} = 0, and ∂_eχ_{Ω_+} = σ ≥ 0 in D′. Mollify: u_δ := χ_{Ω_+} ∗ ρ_δ is smooth with ∂_vu_δ = 0 (v ⊥ e) and ∂_eu_δ ≥ 0, so u_δ(x) = g_δ(x·e) with g_δ nondecreasing and valued in [0,1]. By Helly's selection theorem a subsequence g_δ converges pointwise to a nondecreasing g, while u_δ → χ_{Ω_+} a.e. along a further subsequence. So χ_{Ω_+}(x) = g(x·e) for a.e. x, g ∈ {0,1} a.e., and |Ω_+ Δ H| = 0 for H := {x·e > c} with c ∈ [−∞, ∞]. Since Dχ_{Ω_+} = eσ ≠ 0, c is finite.

*From a.e. to exact.* Dχ_{Ω_+} = Dχ_H implies σ = |Dχ_H| = H^{d−1}|_{∂H}, so Γ = supp σ = ∂H (P1). Ω_+ is open and disjoint from Γ = ∂H. Ω_+ ∩ H is open and relatively closed in H (a limit in H of points of Ω_+ lies in Ω̄_+ ∖ ∂H ⊂ Ω_+), so Ω_+ ∩ H ∈ {∅, H}; likewise Ω_+ ∩ {x·e < c} ∈ {∅, {x·e < c}}. Since |Ω_+ Δ H| = 0, Ω_+ = H. ∎

### 3.7 Hypotheses actually used in Theorem A

| Hypothesis | Where used |
|---|---|
| h ≤ C | growth (P2) and (G1)–(G3); L² bounds via (S1); majorant in Lemma A.4; Step 4 |
| h > 0 σ-a.e. (no lower bound) | Lemma A.4(3) (μ-a.e. ⇒ σ-a.e.); Step 5 (b ≠ 0, ν determined σ-a.e.) |
| Γ UR | only through (S1)–(S3) |
| Γ Ahlfors regular | upper growth; supp σ = Γ (lower bound) |
| H^{d−1}(Γ∖∂_*Ω) = 0 (two-sidedness) | (P1): Gauss–Green with σ, blow-ups at σ-a.e. point, Ω_− with normal −ν |

Not used: nontangential limits or nontangential maximal functions, connectivity of Ω_±, corkscrew or Harnack chain conditions, graph structure, d ≥ 3 (d = 2 is included), finite energy, L² density deviation, large-scale lower mass bounds, and the uniform L² bound beyond (S1).

If h = 0 on a set Z ⊂ Γ with σ(Z) > 0, Lemma A.4(3) gives R̃μ = A only off Z, and the identities (A.5) acquire an uncontrolled term ∫_Z χν·(R̃μ − A)dσ: the argument breaks.

### 3.8 Remarks

- **(R1) Potential formulation.** G is curl-free, so G = ∇w with w = ±(V − A·x) on Ω_±, where V(x) = ∫[Φ(x−y) − Φ(−y)1_{|y|>1} − K(−y)·x 1_{|y|>1}] dμ(y) is a renormalized single-layer potential (∇V = W). This is the "V constant on Γ, odd reflection" route of the planning sketch. The vector-field version avoids discussing traces of V and continuity of V across Γ: everything is encoded in (A.5a), (A.5b).
- **(R2) Nontangential alternative (not used).** For UR domains, [MMMMM22 (3.85)–(3.86)] give nontangential jump relations. For Lipschitz graphs they follow from Verchota (1984), Lemma 1.3 and Theorems 1.6/1.11, applied on bounded Lipschitz pieces D = {|x′| < ρ, φ(x′) − 1 < x_d < φ(x′)}. In our normalization, W|^{n.t.}_{Ω_±} = R̃μ ∓ (ω_d/2) h ν σ-a.e. Check on the flat case: W_+ = (ω_d/2)c e_d = −(ω_d/2)cν. This is the sketch's W_± = R̃μ ± (ω_d/2)h n with n = −ν pointing into Ω_+. The weak identities (A.5) are the distributional form of these relations and suffice.
- **(R3) d = 2.** K(x) = x/|x|² is the conjugated Cauchy kernel; Theorem A then says that a reflectionless measure for the Cauchy transform with bounded positive density on the boundary of a planar UR domain is flat. This is consistent with [JN14] (s = 1, AD-regular reflectionless measures are flat), which covers a different class.
- **(R4) Compact boundaries.** If Ω is a UR domain with compact boundary, then no μ = hσ with 0 < h ≤ C is reflectionless.
- **(R5) Equivalent form.** Since Lemma A.4(2) is an equivalence, Theorem A says: on the boundary of a UR domain, the renormalized p.v. Riesz transform of hσ (0 < h ≤ C) is σ-a.e. constant only for a half-space with constant density.
- **(R6) Examples covered beyond graphs.**
  - Slabs (two parallel hyperplanes). For h ≡ 1, R̃μ takes two different constant values on the two planes (they differ by ω_d e_d), so the measure is not reflectionless, consistent with Theorem A.
  - Boundaries of bounded Lipschitz or chord-arc domains.
  - Boundaries of two-sided NTA domains with Ahlfors regular boundary.

### 3.9 What Theorem A does not cover

- Supports whose complement has one component: half-hyperplanes, one-sided pieces, sets with H^{d−1}(Γ∖∂_*Ω) > 0. Here the gluing ±E is undefined.
- Supports whose complement has three or more components meeting along Γ (Y-junctions × ℝ^{d−2}, books of half-planes): no single Ω has the whole support as a two-sided boundary.
- General UR or non-UR sets.
- Densities vanishing on a set of positive measure, or unbounded densities.
- Codimension ≥ 2.

---

# Detailed proofs (append 2, Sun Dec 20 ~11:17 PM PST 2026: Theorem C in full, numerics, audit guide)

## 4. Theorem C (Claim 1b): rotation-invariant reflectionless measures

### 4.1 Setting and statement

d ≥ 2, 0 < s ≤ d−1, K_s(z) = z/|z|^{s+1}. Let μ ≥ 0 be a Radon measure with μ(B(x,r)) ≤ C_0 r^s for all x, r, rotation-invariant: μ(QE) = μ(E) for all Q ∈ SO(d) and Borel E. Reflectionlessness is defined as in §1.2 with K replaced by K_s. The pairing ⟨T(fμ),ψ⟩ converges absolutely because the antisymmetrized integrand is O(|x−y|^{1−s}) on compact sets and ∫_{B(x,R)}|x−y|^{1−s}dμ(y) < ∞ by the growth bound. The tail term converges because |T(fμ)(x)| ≤ C_f|x|^{−s−1} for |x| ≥ 2ρ_0 and ∫_{|x|≥R}|x|^{−s−1}dμ ≤ C/R. Write T = (T^1, …, T^d).

**Theorem C.** If μ is rotation-invariant, satisfies μ(B(x,r)) ≤ C_0 r^s, and is reflectionless for the s-Riesz transform with 0 < s ≤ d−1, then μ = 0.

- (i) 0 < s < d−1: via the shell lemma C.2 (the requested Claim 1b is the range 1 < s < d−1).
- (ii) s = d−1: via Newton's shell theorem.

*Known parts.* s ∈ (0,1) is contained in [PT15] (all measures). s ∈ (d−1,d) is not part of Theorem C; there no nonzero reflectionless measures exist at all [JN19, Prop. 3.3; JN13, Prop. 1.3], and the sign argument below fails there (numerics). *New:* 1 ≤ s ≤ d−1 for rotation-invariant measures (for d = 2, s = 1 this is a small addition to [JN14], which treats AD-regular measures).

### 4.2 Polar disintegration

μ({0}) = 0 by the growth bound. Let ν be the image of μ under x ↦ |x| (a Radon measure on (0,∞)) and σ_r the normalized surface measure on S_r := {|x| = r}. Then

  ∫ F dμ = ∫_{(0,∞)} ∫ F dσ_r dν(r)  for Borel F ≥ 0 and for F ∈ L¹(μ),

and likewise ∬ F d(μ×μ) = ∬∬ F d(σ_r×σ_ρ) dν(r)dν(ρ). *Proof.* For F ∈ C_c(ℝ^d∖{0}) and dQ the Haar probability on SO(d): ∫F dμ = ∫∫_{SO(d)} F(Qx) dQ dμ(x) by invariance and Fubini, and ∫_{SO(d)} F(Qx) dQ = ∫F dσ_{|x|} because SO(d) acts transitively on S_{|x|} (d ≥ 2) and the invariant probability measure on a sphere is unique. Extend by monotone classes; the product statement is the same argument on (ℝ^d∖{0})². ∎

### 4.3 Shell quantities and bounds

For r, ρ > 0:

- E_r(y) := ∫ K_s(y−x) dσ_r(x) (the field of the shell);
- J(r,ρ) := ∬ (x−y)·y |x−y|^{−s−1} dσ_r(x) dσ_ρ(y) = −∫ E_r(y)·y dσ_ρ(y) (when absolutely convergent);
- D_s(r) := ∬ |x−y|^{1−s} dσ_r dσ_r ∈ (0,∞).

**Lemma C.1.** Let 0 < s < d−1. There is C = C(d,s) such that:

- (a) ∫|x−y|^{−s} dσ_r(x) ≤ C r^{−s} for all y ∈ ℝ^d, r > 0;
- (b) |J(r,ρ)| ≤ C ρ r^{−s}, and |J(r,ρ)| ≤ ρ(ρ−r)^{−s} if r < ρ;
- (c) |J(r,ρ)| ≤ C ρ² r^{−s−1} if r ≥ 2ρ;
- (d) sup_{y*∈S_r} ∫_{|x−y*|<δ} |x−y*|^{−s} dσ_r(x) ≤ C r^{1−d} δ^{d−1−s} (uniform integrability).

*Proof.*

- (a) Let y* := r y/|y| (any point of S_r if y = 0). For x ∈ S_r, |x−y*| ≤ |x−y| + dist(y,S_r) ≤ 2|x−y|, so the integral is at most 2^s ∫|x−y*|^{−s}dσ_r(x) = 2^s r^{−s} ∫_{S^{d−1}}|ξ−e_1|^{−s}dσ_1(ξ), which is finite since s < d−1.
- (b) |(x−y)·y||x−y|^{−s−1} ≤ ρ|x−y|^{−s}; integrate with (a). If r < ρ then |x−y| ≥ ρ−r.
- (c) E_r(0) = 0 by symmetry, and |∇K_s(w)| ≤ max(1,s)|w|^{−s−1}. For |y| = ρ ≤ r/2 and |z| ≤ ρ we have |z−x| ≥ r/2 on S_r, so |E_r(y)| ≤ ρ max(1,s)(r/2)^{−s−1}, and |J| ≤ ρ|E_r|.
- (d) σ_r(B(y*,t)) ≤ C(t/r)^{d−1}; sum over dyadic shells. ∎

**Lemma C.2 (shell lemma, 0 < s < d−1).** Let U_r(z) := ∫|z−x|^{−s−1}dσ_r(x) ∈ (0,∞] and F_r(t) := ∫U_r dσ_t. Then ∫_0^ρ t^{d−1}F_r(t)dt = ω_d^{−1}∫_{B_ρ}U_r < ∞ and, for all r, ρ > 0,

  J(r,ρ) = −(d−1−s) ρ^{2−d} ∫_0^ρ t^{d−1} F_r(t) dt < 0.

On the diagonal, J(r,r) = −½ D_s(r), since (x−y)·y = −½|x−y|² on S_r × S_r.

*Proof.*

1. *Divergence without point mass.* div K_s = (d−1−s)|z|^{−s−1} in D′(ℝ^d). Off 0 this is the classical computation. For φ ∈ C_c^∞, the sphere term of Gauss–Green on {|z| > δ} is O(δ^{d−1−s}) → 0 since s < d−1.
2. *The shell field.* E_r = K_s ∗ σ_r is bounded, |E_r| ≤ C r^{−s} by C.1(a), and div E_r = (d−1−s)U_r in D′, with U_r ∈ L¹_loc because s+1 < d. By rotation equivariance, E_r(Qy) = QE_r(y), so E_r(y) = e_r(|y|)ŷ (for y ≠ 0, E_r(y) is fixed by the stabilizer of y, hence parallel to y). Hence J(r,ρ) = −ρ e_r(ρ).
3. *Continuity of e_r on (0,∞).* Off t = r this is clear (E_r is smooth off S_r). At t = r: |K_s(y−x)| ≤ 2^s|y*−x|^{−s} with y* = rŷ (proof of C.1(a)), and these majorants are uniformly integrable by C.1(d). Vitali's theorem gives continuity of E_r at points of S_r.
4. *Flux identity.* Test div E_r = (d−1−s)U_r against θ(|z|), θ ∈ C_c^∞([0,∞)) constant near 0. In polar coordinates, with Φ(t) := t^{d−1}e_r(t) and Ψ(t) := (d−1−s)∫_0^t τ^{d−1}F_r(τ)dτ, this reads −∫_0^∞ Φ θ′ dt = ∫_0^∞ Ψ′θ dt = −∫_0^∞ Ψ θ′ dt. Since θ′ ranges over all of C_c^∞((0,∞)), Φ − Ψ is a.e. constant. The constant is 0 because Φ(t), Ψ(t) → 0 as t → 0 (|e_r| ≤ Cr^{−s}). Both functions are continuous, so Φ = Ψ everywhere.
5. Hence J(r,ρ) = −ρe_r(ρ) = −ρ^{2−d}Ψ(ρ). Since U_r > 0, F_r > 0 and J < 0. ∎

**Lemma C.2′ (s = d−1, Newton).** For r ≠ ρ, E_r(y) = 0 if |y| < r and E_r(y) = y/|y|^d if |y| > r. Hence J(r,ρ) = −ρ^{2−d} 1_{ρ>r}. Also D_{d−1}(r) = r^{2−d}, the shell potential evaluated on the shell.

*Proof.* div E_r = ω_dσ_r in D′ (from div K_{d−1} = ω_dδ_0). For t ≠ r the integral defining E_r converges absolutely, and e_r is continuous on (0,∞)∖{r}. Testing against θ(|z|) as in step 4 gives −∫_0^∞Φθ′dt = θ(r) = −∫_r^∞θ′dt. So Φ − 1_{(r,∞)} is a.e. constant, and the constant is 0 because E_r is smooth near 0 with E_r(0) = 0. Hence Φ(t) = 1_{t>r} for all t ≠ r. The value of D_{d−1} is Newton's theorem for the potential |·|^{2−d}∗σ_r, which is continuous and equals r^{2−d} on S_r; for d = 2, D_1 ≡ 1 trivially. ∎

### 4.4 Proof of Theorem C

Suppose μ ≠ 0. Choose 0 < a < b with ν([a,b]) > 0 and φ ∈ C_c^∞((0,∞)) with φ ≥ 0, φ > 0 on [a,b], supp φ ⊂ [a/2, 2b]. Put f_i(x) := x_i φ(|x|), i = 1, …, d. These are Lipschitz with compact support, and ∫f_i dμ = 0 (apply a rotation by π in a coordinate plane containing e_i). Reflectionlessness gives S := Σ_i ⟨T^i(f_iμ),1⟩ = 0. We show S < 0.

**Step 1 (radial cutoffs).** Let Ψ ∈ C_c^∞([0,∞)), 0 ≤ Ψ ≤ 1, Ψ = 1 on [0,1], supp Ψ ⊂ [0,2], and ψ_R(x) := Ψ(|x|/R). Put ρ_0 := 3b, so supp f_i ⊂ B(0,ρ_0). For R ≥ 2ρ_0 = 6b, ψ_R = 1 on B(0,2ρ_0), so by §1.2

  ⟨T^i(f_iμ),1⟩ = ⟨T^i(f_iμ),ψ_R⟩ + ∫T^i(f_iμ)(1−ψ_R)dμ,

and the last term is O(1/R). Hence S = lim_{R→∞} S_R with S_R := Σ_i⟨T^i(f_iμ),ψ_R⟩ = ½∬k_R dμ dμ, where

  k_R(x,y) := K_s(x−y)·g_R(x,y),  g_R(x,y) := yφ(|y|)Ψ(|x|/R) − xφ(|x|)Ψ(|y|/R).

g_R is antisymmetric and Lipschitz in each variable, and vanishes unless x, y ∈ B(0,2R). So |k_R| ≤ L_R|x−y|^{1−s}1_{B(0,2R)²}, which is μ×μ-integrable.

**Step 2 (shell form).** By §4.2, S_R = ½∬ I_R(r,ρ) dν(r)dν(ρ) with I_R(r,ρ) := ∬k_R d(σ_r×σ_ρ). On S_r × S_ρ the cutoffs are constants. If the two terms of k_R are separately σ_r×σ_ρ-integrable (always when s < d−1, by C.1(a); when s = d−1, for r ≠ ρ since then |x−y| ≥ |r−ρ|), then

  I_R(r,ρ) = Ψ(r/R)φ(ρ) J(r,ρ) + φ(r)Ψ(ρ/R) J(ρ,r),

using ∬(x−y)·x|x−y|^{−s−1}dσ_r dσ_ρ = −J(ρ,r). On the diagonal r = ρ, directly k_R(x,y) = −φ(r)Ψ(r/R)|x−y|^{1−s}, so I_R(r,r) = −φ(r)Ψ(r/R)D_s(r). For s < d−1 this agrees with the general formula, by Lemma C.2's diagonal identity.

**Step 3 (domination).** Uniformly in R ≥ 6b:

- *s < d−1.* |Ψ(r/R)φ(ρ)J(r,ρ)| ≤ m(r,ρ) := ‖φ‖_∞ 1_{[a/2,2b]}(ρ) M(r), with M(r) := C_{a,b} for r < 4b and M(r) := C(2b)²r^{−s−1} for r ≥ 4b. The bound uses C.1(b) for a/4 ≤ r < 4b, |J| ≤ ρ(ρ−r)^{−s} ≤ 2b(a/4)^{−s} for r < a/4, and C.1(c) for r ≥ 4b ≥ 2ρ.
- *Integrability of m.* ∫M dν ≤ C_{a,b}μ(B(0,4b)) + C∫_{|x|≥4b}|x|^{−s−1}dμ < ∞ and ν([a/2,2b]) < ∞, so m ∈ L¹(ν×ν); the second term is dominated by m(ρ,r).
- *s = d−1.* Every term is bounded by ‖φ‖_∞ max((a/2)^{2−d}, (2b)^{2−d}) times the indicator of {ρ ∈ [a/2,2b], r < 2b} ∪ {r ∈ [a/2,2b], ρ < 2b} ∪ {r = ρ ∈ [a/2,2b]}, a set of finite ν×ν measure.

**Step 4 (limit and sign).** By dominated convergence (Ψ(·/R) → 1):

- *s < d−1.* After symmetrizing (legitimate since each term is ν×ν-integrable),
  S = lim S_R = ∬ φ(ρ) J(r,ρ) dν(r) dν(ρ).
  The integrand is ≤ 0 everywhere (J < 0, φ ≥ 0) and < 0 on (0,∞) × [a,b], a set of measure ν((0,∞))·ν([a,b]) > 0. So S < 0.
- *s = d−1.* By Lemma C.2′, off the diagonal I_∞(r,ρ) = −φ(ρ)ρ^{2−d}1_{ρ>r} − φ(r)r^{2−d}1_{r>ρ}, and on it I_∞(r,r) = −φ(r)r^{2−d}. Hence for all (r,ρ), with m := max(r,ρ),
  I_∞(r,ρ) = −φ(m) m^{2−d},  so  S = −½ ∬ φ(max(r,ρ)) max(r,ρ)^{2−d} dν(r) dν(ρ) < 0,
  because the integrand is < 0 on [a,b]², which has measure ν([a,b])² > 0.

In both cases S < 0, contradicting S = 0. Hence μ = 0. ∎

*Remarks.*

- **Each component fails.** Coordinate permutations (with signs) are realized by rotations, so each ⟨T^i(f_iμ),1⟩ = S/d < 0 separately.
- **Where s ≤ d−1 enters.** In the sign of div K_s = (d−1−s)|z|^{−s−1} (respectively ω_dδ_0 for s = d−1), and in the integrability of |·|^{−s} on spheres. For s ∈ (d−1,d), div K_s has the opposite sign off 0 and J changes sign (numerics); the argument fails, as it must, since a different mechanism is needed there [JN19].
- **Interpretation (heuristic, not used).** S is formally the first variation of the s-Riesz interaction under the radial deformation x ↦ x(1 + tφ(|x|)). For s ≤ d−1 the interaction between shells is "repulsive" in the averaged sense of Lemma C.2.

## 5. What is new relative to Chen–Liu–Liu [CLL26]

| | [CLL26] | This file |
|---|---|---|
| Dimension of μ | all 1 ≤ n < d | n = d−1 only (Theorem A) |
| Standing assumptions | upper growth (1.2) and lower mass bound at large scales (1.3) | upper growth only (implied by h ≤ C) |
| Support | any support with finite orthogonal energy (Thm 1.1: then contained in a plane); Lipschitz graph (Thm 1.2); flat outside a compact ball, arbitrary inside (Thm 1.3) | boundary of any UR domain (graphs, chord-arc, two-sided NTA with AR boundary, slabs, …) |
| Density (graph case) | 0 < c_0 ≤ a ≤ C_0 and a − a_∞ ∈ L² | any Borel h with 0 < h ≤ C a.e. |
| Graph regularity | [φ]_{Ḣ^{1/2}} < ∞ | none beyond Lipschitz (or UR) |
| Method | energy cutoffs, Fourier anti-locality | two-phase gluing of ±(W − A) into a harmonic field, Liouville with log growth |
| Rotation-invariant (Claim 1b) | not treated | Theorem C, 0 < s ≤ d−1 |

So in codimension one, Theorem A removes the finite-energy, L²-deviation, density lower bound (c_0) and large-scale lower-mass hypotheses of [CLL26], and replaces "graph" by "two-sided UR boundary". [CLL26] remains stronger in codimension ≥ 2, and for supports that are flat outside a compact set but arbitrary (not two-sided) inside. The AD-regular codimension-one classification (Question 1.2(b) for n = d−1, and [Tol26, Question 4.10]) remains open for supports that are not boundaries of UR domains.

## 6. Numerical checks (`code_A/`, evidence only)

| Script | What it checks | Result |
|---|---|---|
| `shell_lemma_check.py` | Lemma C.2: direct angular integral for J vs flux formula; sign of J on a grid; diagonal identity; homogeneous example; control s ∈ (d−1,d) | agreement 2.7e−10 relative; all J < 0 for s < d−1; diagonal identity to 1e−8; control: J(1.03,1) = +1.2855 for d = 3, s = 2.5 |
| `shell_endpoint_check.py` | Lemma C.2′ (s = d−1): J(r,ρ) = −ρ^{2−d}1_{ρ>r} off the diagonal, and D_{d−1}(ρ) = ρ^{2−d} | max error 4.4e−16 (d = 3, 4, 5) |
| `weak_jump_check.py` | Lemma A.5(a) on an ellipsoid (semi-axes 1.5, 1, 0.7) with a Gaussian χ, at two boundary points, interior and exterior | Θ^± = ±P − (ω_3/2)χ(y) to 10 digits |
| `flat_constant_check.py` | (K3): the plane field ω_d/2 | exact to 12 digits for d = 2..7 |

## 7. Audit guide: steps to attack hardest

1. **Lemma A.4(2).** Check the bookkeeping in T_ε(ψμ) + G̃ − R̃_εμ = c_ψ(·,ε): supp(1−ψ) versus {|y−x| > ε}, and the indicator 1_{|x|>1}. Check the dominated convergence with majorant m_M, which needs (S1) for T_*(h_1).
2. **Lemma A.5(a).** Check the excision term (sign; the value ω_d/2 via the blow-up to H_y^∓), the smooth-versus-sharp truncation identity η_ε = ∫_1^2 η′(t)1_{|x−y|>εt}dt, and that the curl identity has no excision term. Check that the evaluation points (reduced boundary ∩ p.v. existence set) have full σ-measure.
3. **Lemma A.5(b).** Check the sign conventions in (3.2) (K(x−y) = −K(y−x)), the use of the transpose identity (S3) to move the principal value from χν_j onto h_1, and the identification T(h_1) = R̃μ + a_1 − W_2 from Lemma A.4(1).
4. **Step 3.** Check that the jump terms cancel in the odd gluing and the p.v. terms double. G ∈ L¹_loc and Weyl's lemma.
5. **Step 4.** G is not bounded a priori: the renormalization constant II grows like log R. Check that the gradient estimate still kills it.
6. **Step 5.** Check the passage from the distributional identities to σ-a.e. identities, constant normal ⇒ half-space a.e. (mollification + Helly), and a.e. ⇒ exact (supp σ = Γ).
7. **Cited facts.** Check the hypotheses of [MMMMM22, Prop. 3.4] (closed UR set; kernel C^N, odd, homogeneous of degree 1−d; f ∈ L¹(σ/(1+|x|^{d−1})) for a.e. p.v.), Definition 2.6 versus our use of the reduced boundary (F3), and that our JN pairing matches [JN19] (and [JN13] via the uniform L² bound).
8. **Theorem C.** Check:
   - the polar disintegration;
   - the separate integrability of the two J-terms (s < d−1; or r ≠ ρ when s = d−1);
   - the domination as R → ∞ (small r via |J| ≤ ρ(ρ−r)^{−s}, large r via C.1(c));
   - continuity of e_r at t = r (uniform integrability);
   - the diagonal term and Newton's theorem for s = d−1.
9. **Novelty.** Is the two-phase gluing argument known (for example as a remark in the layer-potential literature characterizing half-spaces, or in two-phase free-boundary work)? We found no written source.

## References

- [AMTV19] J. Azzam, M. Mourgoglou, X. Tolsa, A. Volberg, On a two-phase problem for harmonic measure in general domains, Amer. J. Math. 141 (2019).
- [Bad11] M. Badger, Harmonic polynomials and tangent measures of harmonic measure, Rev. Mat. Iberoam. 27 (2011).
- [CLL26] L. Chen, H. Liu, H. Liu, Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs, arXiv:2609.32179 (September 2026), unrefereed.
- [CMM82] R. Coifman, A. McIntosh, Y. Meyer, L'intégrale de Cauchy définit un opérateur borné sur L² pour les courbes lipschitziennes, Ann. of Math. 116 (1982).
- [DJ90] G. David, D. Jerison, Lipschitz approximation to hypersurfaces, harmonic measure, and singular integrals, Indiana Univ. Math. J. 39 (1990), 831–845.
- [DS91] G. David, S. Semmes, Singular integrals and rectifiable sets in ℝ^n: Au-delà des graphes lipschitziens, Astérisque 193 (1991); [DS93] Analysis of and on uniformly rectifiable sets, Math. Surveys Monogr. 38, AMS (1993).
- [EG] L. C. Evans, R. F. Gariepy, Measure Theory and Fine Properties of Functions, CRC Press.
- [Eva] L. C. Evans, Partial Differential Equations, 2nd ed., AMS (2010).
- [Fed] H. Federer, Geometric Measure Theory, Springer (1969).
- [HMT10] S. Hofmann, M. Mitrea, M. Taylor, Singular integrals and elliptic boundary problems on regular Semmes–Kenig–Toro domains, Int. Math. Res. Not. IMRN (2010).
- [JN13] B. Jaye, F. Nazarov, Reflectionless measures for Calderón–Zygmund operators, arXiv:1309.6661 (2013).
- [JN14] B. Jaye, F. Nazarov, Reflectionless measures and the Mattila–Melnikov–Verdera uniform rectifiability theorem, GAFA Seminar, Lecture Notes in Math. 2116, Springer (2014), 199–229.
- [JN19] B. Jaye, F. Nazarov, Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability, J. Eur. Math. Soc. 21 (2019), 549–583.
- [KT06] C. Kenig, T. Toro, Free boundary regularity below the continuous threshold: 2-phase problems, J. Reine Angew. Math. 596 (2006).
- [KPT09] C. Kenig, D. Preiss, T. Toro, Boundary structure and size in terms of interior and exterior harmonic measures in higher dimensions, J. Amer. Math. Soc. 22 (2009).
- [Mag] F. Maggi, Sets of Finite Perimeter and Geometric Variational Problems, Cambridge Univ. Press (2012).
- [MMMMM22] J. J. Marín, J. M. Martell, D. Mitrea, I. Mitrea, M. Mitrea, Singular Integral Operators, Quantitative Flatness, and Boundary Problems, Progr. Math. 344, Birkhäuser (2022): Definition 2.6, (2.47)–(2.48), Proposition 3.4 ((3.79), (3.81), (3.83)), (3.85)–(3.86).
- [MMV16] D. Mitrea, M. Mitrea, J. Verdera, Characterizing regularity of domains via Riesz transforms on their boundaries, Anal. PDE 9 (2016), 955–1018.
- [NToV14] F. Nazarov, X. Tolsa, A. Volberg, On the uniform rectifiability of AD-regular measures with bounded Riesz transform operator: the case of codimension 1, Acta Math. 213 (2014), 237–321.
- [PPT21] L. Prat, C. Puliatti, X. Tolsa, L²-boundedness of gradients of single layer potentials and uniform rectifiability, Anal. PDE 14 (2021).
- [PT15] L. Prat, X. Tolsa, Non-existence of reflectionless measures for the s-Riesz transform when 0 < s < 1, Ann. Acad. Sci. Fenn. Math. 40 (2015), 957–968.
- [Tol25] X. Tolsa, New criteria for the rectifiability of Radon measures in terms of Riesz transforms, arXiv:2512.14534 (v2 February 2026).
- [Tol26] X. Tolsa, Interactions between quantitative rectifiability, singular integrals, and boundary value problems for harmonic functions, Proc. ICM 2026, Vol. 2, 313–340.
- [Ver84] G. Verchota, Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains, J. Funct. Anal. 59 (1984), 572–611.
