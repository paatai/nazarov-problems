Curated by Paata Ivanisvili

# Hostile audit: local minimizers of the renormalized Riesz energy (N060), Theorem M (constructor_R5.md)

Started 30 December 2026, 1:03 AM PST; finished 30 December 2026, 1:08 AM PST. Object: `targets/reflectionless-full-description/constructor_R5.md`, md5 ea428db85449c7676fc1723ee3f844bb. No blind report and no other audit of this target was opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem M**, (i) ⇔ (ii) ⇔ (iii) | **VALID** |
| Convexity of V−ℓ (Section 4), Lemma 1, Lemma 2 | VALID |
| Use of Theorem 4.1 of Caffarelli, Ros-Oton, Serra | VALID (hypotheses checked against the source) |
| "These measures are reflectionless"; Corollary | VALID |
| "Reflectionless measures are the critical points of the energy under displacements" | VALID WITH FIXES (issue 1: condition ∫X dμ = 0 and a proof added) |
| Proposed sheet text | VALID WITH FIXES (issues 1–3) |

No gap in the theorem and no fatal issue.

## 2. Step table (read line by line, every step derived again)

| Step | What I checked | Result |
|---|---|---|
| Sec. 1, V | expansion of u(x−y) with remainder O(\|x\|²\|y\|^{−1−s}); V ∈ L¹_loc(dx), and L¹_loc(μ) because μ is diffuse; independence of the affine normalization | correct |
| (ii) ⇒ (i) | η^− ≤ μ, so ∫(V−ℓ)dη^− = 0; ∫V dη = ∫(V−ℓ)dη^+ ≥ 0; positive definiteness of u for 0 < s−1 < d | correct |
| (i) ⇒ (ii) | the set of moment vectors is a convex cone; admissibility of qη (qt ≤ 1, finite energy of μ\|_B); weak separation in ℝ^{d+2}; λ > 0; a.e. → everywhere by means, μ-a.e. → supp μ by lower semicontinuity | correct |
| V locally bounded | u∗μ\|_{B_R} ≤ C_R on supp μ, weak maximum principle with 2^{s−1} | correct |
| Sec. 4, extension | a = s−d ∈ (−1,0), \|X\|^{1−s} is the fundamental solution (d+1+a = s+1); (1) for bounded test functions, since bounded potentials give no mass to polar sets | correct |
| \|Ũ\| subsolution; (2) | test φψ_j(Ũ), Ũ = 0 on supp μ; ∫_{B_{2R}}\|y\|^a\|X−z\|^{1−s}dX ≤ CR²; all terms o(R²) from restricted growth alone (∫\|z\|^{−1−s}dμ < ∞) | correct |
| D_hŨ | on supp μ^h D_hv = −v ≤ 0, on supp μ D_hv = v(·+h) ≥ 0, so c_0∫η²D_hv d(μ^h−μ) ≤ 0; powers R^{s−1}m², R^{s−3}\|h\|²m², R^{s−3}\|h\|⁴m² | correct |
| w^− subsolution, convexity | sign of ∫φψ_j(w^−)d(μ^h+μ^{−h}) ≥ 0, no contribution of μ; sup w^− ≤ C\|h\|²R^{−2}m(2R) → 0; midpoint convex, locally bounded, so convex | correct |
| Lemma 1 | Λ unbounded; k_h < 0 for \|y\| ≥ r_0 in both ranges of t = H/\|y\|, uniformly in H; near part → −2∫_{B_{r_0}}u dμ < 0; Λ+Λ_∞ ⊂ Λ | correct |
| Lemma 2 | mean value over spheres in Λ; W_ρ(r) ≥ r^{1−s}+a_1ρ²r^{−1−s}; averaging over x; B(z,2ρ) ⊂ B_R, {\|y\| > R} ⊂ {\|y−z\| > 2ρ}; differential inequality; dyadic sums with c < 1 | correct |
| Sec. 6, density, C¹ | second differences of V_1 ≥ −C min(\|h\|²,1); duality with (−Δ)^σ; ∇u ∈ L¹_loc | correct |
| (3) | five error terms, each tends to 0 since 2σ > 1; constant O(R) against ∫(−Δ)^σφ = 0 | correct |
| Case Λ = ℝ^d | μ^h = μ for all h, so μ = c·m_d | correct |
| Case Λ ≠ ℝ^d, quoted theorem | read in arXiv:1601.05843, Theorem 4.1: Ω closed convex, 0 ∈ ∂Ω, u ∈ C¹, L(∇u) = 0 and L(u−u(·−h)) ≥ 0 outside of Ω, D²u ≥ 0, u = 0 in Ω, u ≥ 0, ‖∇u‖_{L^∞(B_R)} ≤ R^{s+α}, α ∈ (0,s), 1+s+α < 2 | quoted correctly |
| its hypotheses | L = −(−Δ)^σ: L(v−v(·−h)) = c_1(μ(·−h)−μ) ≥ 0 off Λ; D_hv/\|h\| → ∇v locally uniformly with the bound C(1+\|x\|)^{1−c}, so L(∇v) = 0 off Λ; γ < 1−σ with σ+γ ≥ 1−c exists and γ < σ, because σ > ½ | satisfied |
| μ from v | μ_1 satisfies (R) (total exponent −β/2 < 0); homogeneity exponent β/2+2σ = 1+σ; g(−1) > 0 from ∫_0^∞[r^{−β}−(r+t)^{−β}]r^{β/2}dr > 0; μ−qμ_1 translation invariant and 0 on a half-space | correct |
| (iii) ⇒ (ii) | for m_d D_hV is constant, V affine | correct |
| Status, sheet text: "critical points under displacements of mass" | stated without proof and without the condition ∫X dμ = 0 | to be fixed (issue 1) |

## 3. The points that decide the validity (own derivation)

**(a) Restricted growth alone gives convexity.** The only input is ∫_{|z|>1}|z|^{−1−s}dμ < ∞. It gives R²a(4R) = o(R²), R^{1−s}μ(B_{4R}) = o(R²) and ∫_{1<|z|<4R}(|z|^{1−s}+R|z|^{−s})dμ = o(R²), so v = o(|x|²). Two Caccioppoli inequalities, each with the good sign because v ≥ 0 and v = 0 on supp μ, give ‖second difference‖ ≤ C|h|²R^{−2}sup_{B_{2R}}|v| → 0 for its negative part. This is where measures with quadratic growth of v (compact or paraboloid contact sets) are excluded.
**(b) Hyperplanes are excluded in Lemma 1.** For y nearly orthogonal to e and h = He, |h±y| ≥ |y| up to small errors, so u(h−y)+u(h+y)−2u(y) < 0 for every H; the second difference of v at a contact point would be negative.
**(c) The energy is convex in η.** ½∬u dηdη ≥ 0. So a measure that is critical for all admissible linear changes η is already a minimizer, and minimality for small changes is the same as for all compactly supported ones. Reflectionless measures are critical only for displacements. This is the whole difference between the two notions: for a reflectionless measure only the force is constant on the support in the weak sense, and V−ℓ may have different values on different pieces; a minimizer has V = ℓ on the whole support and V ≥ ℓ off it.
**(d) Consistency with the sheet.** For a minimizer v is C¹, so the field is continuous. This agrees with item (33): there the same two measures appear under the condition (G). Theorem M needs no condition (G), but it needs minimality.

## 4. Issues, with replacement text (no fatal issue, no gap in Theorem M)

**1. (to be fixed) "Reflectionless measures are the critical points of the energy under displacements of mass"** (Status, Section 7, sheet text) has no proof, and the condition on the displacement is missing. Add at the end of Section 1:
"**Remark (critical points).** Let mu be diffuse with restricted growth, X in Lip_0(R^d;R^d), int X dmu = 0, and eta_eps = (id+eps X)_# mu - mu. For small eps, eta_eps is admissible in the definition above: int d eta_eps = 0, int x d eta_eps = eps int X dmu = 0, |x-y+eps(X(x)-X(y))| >= |x-y|/2 gives finite energy, and int|V|d|eta_eps| < infinity by the Cauchy-Schwarz inequality for the positive definite kernel u. The energy change is E(eps) = (1/2)int int [u(x-y+eps(X(x)-X(y)))-u(x-y)]dmu dmu, where the pairs with one point far from supp X are taken last. For |eps| Lip(X) <= 1/2 the integrand is bounded by C eps|x-y|^{1-s}, and after integration in x the far part is eps int grad u(x-y).X(x)dmu(x)+O(eps^2|y|^{-1-s}) = O(eps|y|^{-1-s}). So E'(0) = (1/2)int int grad u(x-y).(X(x)-X(y))dmu dmu = (s-1)sum_i<R(X_i mu),1>_{mu,i}, the i-th component of the pairing of the sheet. Taking X = f e_i one sees: mu is reflectionless if and only if E'(0) = 0 for all X in Lip_0 with int X dmu = 0. In particular every local minimizer is reflectionless."
In the Status and on the sheet write "under displacements x -> x+eps X(x) of mass with int X dmu = 0".

**2. (to be fixed) Item numbers.** "The undulated layers of (36)" collides with R4, where (36) is the item on products. With the numbering proposed in my report on R4 ((36) products, (37) undulated layers, (38) Theorem E′, (39) minimizers) write "(37)".

**3. (to be fixed) Sheet text, hypotheses.** "the only local minimizers with restricted growth" must be "the only nonzero diffuse local minimizers with restricted growth" (μ = 0 is a trivial minimizer; diffuseness is needed for V ∈ L¹_loc(μ)), and "compactly supported change" must be "compactly supported change of finite energy".

**4. (cosmetic) Section 4, last step.** From w ≥ 0 almost everywhere in ℝ^{d+1} to "for all x": add "since U(x,y) increases to V(x) as y -> 0, up to the affine terms".

**5. (cosmetic) Section 7, second bullet.** "On a layer … the potential has a strict local maximum across the layer" is proved nowhere and is used only as an explanation; write "for a smooth layer with bounded density". The Corollary does not need it: it follows from (i) ⇔ (iii).

## 5. Proposed text for the sheet (corrected)

\item[(39)] \emph{Minimizers}. A diffuse measure $\mu$ with restricted growth is reflectionless if and only if it is a critical point of the renormalized Riesz energy $\frac12\iint|x-y|^{1-s}\,d\mu\,d\mu$ under all displacements $x\mapsto x+\varepsilon X(x)$, $X\in\operatorname{Lip}_0$, with $\int X\,d\mu=0$. Call $\mu$ a local minimizer if no compactly supported change of $\mu$ of finite energy that keeps mass and centre of mass lowers the energy. Up to rigid motions and positive factors the only nonzero diffuse local minimizers with restricted growth are $m_d$ and the half-space measure $(x_d)_+^{(s-d+1)/2}\,m_d$ of (8). So of the three examples in the source only $m_d$ is a minimizer; one hyperplane, equally spaced hyperplanes, and all other reflectionless measures, for instance concentric spheres and the undulated layers of (37), are critical points whose energy can be lowered. \emph{Idea:} a local minimizer solves the obstacle problem for $(-\Delta)^{(d-s+1)/2}$ with an affine obstacle. Restricted growth implies that the difference of the potential and the obstacle is convex, that the contact set contains a cone with interior, and that the difference is $O(|x|^{2-c})$; then the classification of convex global solutions by Caffarelli, Ros-Oton and Serra (Invent. Math. 208 (2017), Theorem~4.1) applies. New as far as we can tell.

## 6. Relation to the question of the sheet

The sheet asks for a description of all diffuse reflectionless measures with restricted growth; the source lists three examples: m_d, one hyperplane ℋ^{d−1}|_L, and the equally spaced family Σ_jℋ^{d−1}|_{L+jv}.
- Theorem M is a complete classification **under an additional hypothesis** (local minimality, which is stronger than reflectionless). It singles out exactly one of the three examples of the source, **m_d**, and one measure that is not in the source, the half-space measure of sheet item (8). The hyperplane and the equally spaced family are reflectionless but not minimizers.
- It does not describe reflectionless measures without this hypothesis, and it does not make the open part of the question smaller: the measures without a (d−1)-dimensional symmetry stay unclassified. It says that none of them is a minimizer.
- For the purpose named in the source (a simpler proof of its Theorem 4.1) it gives nothing directly: there the reflectionless measures arise from a compactness argument, and no minimality is known for them.
- Relation to item (33): the same two measures, there under a continuous field and condition (G), here under minimality.

## 7. Novelty and credit

The obstacle formulation for minimizers, convexity by the extension, and the classification theorem are known and quoted (Carrillo–Delgadino–Mellet; Caffarelli–Salsa–Silvestre; Caffarelli–Ros-Oton–Serra). New as far as I can tell: the equivalence for infinite measures under restricted growth alone, in particular Lemmas 1 and 2. I read Theorem 4.1 of Caffarelli–Ros-Oton–Serra in the arXiv version. Not opened: Fabes–Kenig–Serapioni (local maximum principle for A_2 weights), Caffarelli–Silvestre; they are used in their standard form. I did not run `halfspace.py`; the scaling t^{1−β/2} = t^σ of the field outside follows from the formula in Section 6.
