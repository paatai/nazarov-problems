# Hostile audit B (second pass) — boundary-doubling-lipschitz (P132-Q1 / N099), 2026-12-08

Auditor role: hostile referee (`targets/ROLES.md`). No git writes. Scratch code: `code_hostile_B/`.

## 0. Version audited
- `targets/boundary-doubling-lipschitz/constructor_B.md`, md5 `b036598258fc2d1542795346d85337d3` (verified with `md5sum`), committed in
  `8dab3c34` (verified with `git log`; `git diff 8dab3c34 -- constructor_B.md` is empty, so the working tree equals the commit).
- Compared against `paper/boundary-doubling-cones/main.tex` (Lemma 2.1–2.6, Prop. 3.1, Lemma 4.1 `lem:star`, Lemma 4.2 `lem:KN`,
  Prop. 4.3 `prop:onescale`, Cor. 4.5 `cor:iter`, Prop. 5.1 `prop:unit`, Theorem A, Theorem C, Theorem 6.3, Problem 2 `prob:ML1`), with
  LMNN Lemmas 3–4 checked in `data/src/P132/DnodalArxiv.tex` (TeX l. 168–181, 238–292).

(Sections below are written incrementally; the verdict table is in §9.)

Scratch code (all run with `nice -n 10 timeout 600`, single thread):
- `code_hostile_B/constants_check.py` → `constants_check_output.txt`: every numerical constant of the file is recomputed in exact rationals or
  at 50 digits (0 failures).
- `code_hostile_B/lemma_B2_check.py` → `lemma_B2_check_output.txt`: an independent implementation of Lemmas B.1–B.2. F is built from its
  definition F = B∘A⁻¹ (A⁻¹ by fixed-point iteration), ∇F is taken by finite differences of that F, and the result is compared with the claimed
  identity and the bound. An adversarial perturbation tests sharpness.
- `code_hostile_B/example_F3_check.py` → `example_F3_check_output.txt`: the Euler-defect formula of Example F.3 and the Hessian formulas
  of G.2, at 40 digits.

Line numbers "l. n" refer to `constructor_B.md` at the audited md5.

## 1. Constructor §1 (star-shapedness about the vertex versus about aρe_d)

- **Identity (l. 46–50).** For the epigraph {y_d > F}, the outward unit normal is ν = (∇F, −1)/√(1+|∇F|²). Then
  √(1+|∇F|²)(Y − ce_d)·ν = Y'·∇F − F + c = c − E_F(Y′) and √(1+|∇F|²)Y·ν = −E_F(Y′). Checked by hand; correct.
- **Consequences (l. 51–56).**
  - Exact cones have E_g = 0 at every point of differentiability (Euler), hence a.e. So the claim (Y − x₁)·ν ≥ |ν_d|(c − Cβ|Y′|) > 0 for
    |Y′| < c/(Cβ) follows from Lemma B.2.
  - Prop. 4.3 needs star-shapedness only on B(x₁, σ) with σ < 4ρ (paper l. 271–305; constructor Step 2).
  - The paper's auxiliary star-shapedness of U_n about (0, 8ρ) needs E_F < 8ρ on |w′| < 16ρ, i.e. 16Cβ < 8, as stated.
- **Who is right.** Constructor A's heuristic is about the vertex, where Y·ν = 0 is marginal. It is irrelevant for an interior centre
  aρe_d, which is the centre that LMNN Lemma 4, paper Prop. 4.3 and Theorem F′ use. Paper audit 1 (R3) is right. The tag [failed] for the heuristic is
  appropriate.

**Verdict §1: VALID.**

## 2. Graph lemmas (constructor §2)

**Lemma B.1 (l. 66–79).** Each step was checked.
- Θ is injective, since |Θx − Θy| ≥ (1−β)|x−y|. It is onto, since x ↦ z − φ(x) is a contraction, and its inverse is (1−β)⁻¹-Lipschitz.
- Lip G ≤ √(1+L²), so Lip(a,b) ≤ β₁ < 1. Hence A is a bi-Lipschitz bijection of ℝ^{d−1} with |A(y′)| ≥ (1−β₁)|y′|, and
  Lip F ≤ (L+β₁)/(1−β₁) = Λ.
- ∂Θ(T) = Θ(∂T) because Θ is a homeomorphism of ℝ^d, and this set is graph F.
- The connectedness argument is correct:
  - ℝ^d ∖ graph F = E⁺ ⊔ E⁻, both open, connected and nonempty.
  - Θ(T) and Θ(ℝ^d∖T̄) are connected, disjoint, and cover ℝ^d ∖ graph F, because Θ is a bijection. So each lies in one of E±, and not both in the same one.
- Orientation: |Θ(e_d)′| ≤ β gives F(Θ(e_d)′) ≤ Λβ < 1 − β ≤ Θ(e_d)_d, and the middle inequality is the hypothesis β(1+Λ) < 1.
- Numerics: in the sign test "x ∈ T ⟺ Θ(x) ∈ epi F", there were 0 mismatches in 2700 random points (three cone types, L up to 11).

**Verdict B.1: VALID.**

**Lemma B.2 (l. 81–98).**
- *Null sets.* Lipschitz maps send null sets to null sets, and A⁻¹ and F are Lipschitz, hence differentiable a.e. The chain rule is applied
  only at points where both factors are differentiable. Correct.
- *Euler.* G(y′) = DG(y′)y′ holds at points of differentiability of g.
- *Identity.*
  - D(Θ∘G)(y′)y′ = (My′, ∇B·y′) is orthogonal to n = (−∇F(Y′), 1), since ∇F(Y′) = M^{−T}∇B(y′).
  - Hence E_F(Y′) = n·Y = n·w.
- *Bound.*
  - |w| ≤ |φ(G y′)| + ‖D(φ∘G)‖|y′| ≤ 2β₁|y′|.
  - |n| ≤ √(1+Λ²) and |y′| ≤ |Y′|/(1−β₁).
- *Constant.*
  - 63²(1+Λ²) ≤ 3970 + 128L + 4096L² ≤ 65²(1+L²), because 129L² − 128L + 255 has discriminant −115196 < 0.
  - Hence C ≤ 2·(65/63)·(64/63)(1+L²) = (8320/3969)(1+L²) = 2.096246(1+L²) < 2.1(1+L²). Recomputed exactly.
- *Independent numerics* (`lemma_B2_check_output.txt`):
  - Setup: three cone types (a wedge, a smooth-profile cone, and a piecewise-linear cone with a reentrant wall), L ∈ [0.5, 11.2], β ∈ {10⁻³, 10⁻², β₀(L)}, and random trigonometric and log-periodic perturbations, with |Y′| ∈ [10⁻⁶, 1].
  - The finite-difference E_F agrees with the claimed identity to ≤ 6·10⁻⁴ in units of β|Y′| (finite-difference noise).
  - The bound is never violated; max |E_F|/(Cβ|Y′|) = 0.33. There is no loss as |Y′| → 0.
  - **Sharpness:** a radial zigzag perturbation φ(x) = βe·ζ(|x|), with ζ(r) = min(r, 2r₀ − r) and e the unperturbed normal, sampled just outside |x| = r₀ on the
    steep face, gives |E_F|/(β|Y′|) = 4.000, 20.00, 202.0 for L = 1, 3, 10. That is 97.9–99.96% of C.
  - So C = 2√(1+L²)√(1+Λ²)/(1−β₁) is sharp to first order in β, and the (1+L²) order is genuine for this lemma. This is stronger than
    the constructor's Remark (iii), which observed ratios of only 1.07 and 5.6. It also means the (1+L²) in Theorem F cannot be improved
    *by this route* (it might be by another).

**Verdict B.2: VALID.** Remarks (i)–(ii) are correct: for linear φ, w = φ(G) − Dφ·DG·y′ = φ(G) − Dφ·G = 0.

**Lemma B.3 (l. 105–108).**
- Linearity of E is correct, and E_ℓ = 0 a.e. by Euler.
- |r(w′)| ≤ λ_r|w′| holds on the convex ball because r(0) = 0, and |w′·∇r| ≤ λ_r|w′|. So |E_r| ≤ 2λ_r|w′|.

**Verdict B.3: VALID.**

## 3. Theorem F′ (constructor §3, l. 110–179)

Checked step by step against paper Prop. 4.3 (`prop:onescale`, l. 271–305 of `main.tex`) and LMNN Lemma 3 (TeX l. 238–243).
- *Statement.* 𝓔_F(s) ≥ 0, since |E_F(w′)| ≤ 2Λ|w′|. The hypothesis is 𝓔_F(s) < aρ with s > (4−a)ρ and a < 1; the conclusion uses
  κ(a) = log((2+a)/(1−a))/log((4−a)/(2+a)). This is well defined and ≥ 1 on [0,1), because 4−a > 2+a.
- *Step 1 (smoothing).*
  - F ≤ F_n ≤ F + 2Λε_n and ∇F_n = (∇F)∗φ_ε.
  - The displayed formula for E_{F_n} is obtained by writing w′ = (w′−z′) + z′ inside the convolution. It gives
    E_{F_n}(w′) ≤ ess sup_{B(w′,ε_n)}E_F + 2Λε_n.
  - For |w′| < σ one has B(w′, ε_n) ⊂ B(0, s), since ε_n < s − σ. The domain B^{d−1}(0, 17ρ − ε_n) contains the closure of B^{d−1}(0,16ρ), since ε_n < ρ.
  - Correct.
- *Step 2 (Lemma B.4).*
  - χ′(t) = t⁻²(c − E_G(ty′)) > 0 gives G(ty′) < c + t(y_d − c), i.e. star-shapedness about ce_d inside B(ce_d, σ). Also ce_d lies in the set, since G(0) = E_G(0) < c.
  - B(x₁, σ) ⊂ B(0, 5ρ) ⊂ B(0,16ρ).
  - Correct.
- *Step 3 (component).*
  - (1) holds because U_n∩B(x₁,σ) is connected and contains x₁.
  - (2): V∩{y_d > F_n} is connected, since all its vertical fibres are nonempty intervals meeting the slab {z_d+Λδ < y_d < z_d+2(Λ+1)δ}. If z ∈ ∂U_n*, this connected subset of U_n meets U_n*, hence lies in it.
  - Correct; this replaces the paper's global star-shapedness of U_n about (0, 8ρ).
- *Step 4 (approximation).*
  - |y − ŷ| ≤ 2Λε_n, and ŷ ∈ graph F ∩ B(0,17ρ) = ∂D ∩ B(0,17ρ). The latter holds by (i), since the boundary of a strict epigraph inside an open ball is the graph.
  - Uniform continuity gives δ_n → 0.
  - Exterior balls exist at all points of ∂U_n*: the outer ball at |z| = 16ρ, and a small ball under the C² graph otherwise. So these points are regular, and the Dirichlet problem is solvable [GT, Thm 2.14 and §2.8].
  - The maximum principle gives |u − u_n| ≤ δ_n.
  - The estimate of |H̃_n(r) − H_u(x₁,r)| uses (1) and the measure of {F < y_d ≤ F_n}.
  - Correct.
- *Step 5 ([KN]).* The hypotheses of LMNN Lemma 3, as stated in the source, are checked:
  - Ω = U_n*; B₁ = B(z_n, 8ρ) is centred on ∂U_n* (z_n is the bottom of the vertical segment to x₁); ∂U_n* ∩ B₁ is C^∞ by (2).
  - B(x₁, σ) ⊂ B₁, since aρ + 2Λε_n + 4ρ < 8ρ, and U_n* ∩ B(x₁,σ) is star-shaped about x₁.
  - u_n ∈ C(Ū_n*) is harmonic, vanishes on ∂U_n* ∩ B₁, and is ≢ 0 for large n.
  - The radii are r₁ = (1−a)ρ < r₂ = (2+a)ρ < r₃ = (4−a)ρ < σ = R.
  - LMNN's H is the solid integral over B(x,r)∩Ω, the same as the paper's.
  - Correct.
- *Step 6 (limit; back to 0).*
  - The three inclusions are exact: |x₁| + r₁ = ρ, |x₁| + 2ρ = r₂, |x₁| + r₃ = 4ρ.
  - The limits are positive by Lemma 2.1 (D is a domain, x₁ ∈ D).
  - Monotonicity is used only about the interior centre x₁. The passage back to 0 involves no domain geometry.
  - Correct.
- *Consequences.*
  - (a) and (b) are correct. In (b), a > 4θ/(1+θ) ⟺ a > θ(4−a), which makes the interval for s nonempty.
  - (c): both logarithmic inequalities, 0.601291 ≥ 0.6012, and (95/58 + 97/128)/0.6012 = 3.98494 < 3.99 were recomputed exactly.
  - A 20 000-point grid gives sup_{(0,4/33]}(κ(a)−1)/a = 3.7955, attained at a = 4/33; κ′(0) = (9/4)/log 2 = 3.246.
  - 4θ/(1+θ) ≤ 4/33 ⟺ θ ≤ 1/32, and 4·3.99 = 15.96.
- *Lipschitz-free constants.* This is correct, and the reason is that the defect is measured vertically (non-unit normal (∇F, −1)). In the unit-normal
  formulation of Zhu–Zhuge, the same computation produces their factor 9Λ(1+L). This is a normalization, not an extra gain; see §8.

**Verdict F′: VALID.**

## 4. Theorem F (constructor §4, l. 181–200)

- *Reduction to Q = I.* Lip(Q⁻¹ΘQ − id) = Lip(Θ − id), and doubling indices are rotation invariant. Correct.
- *Applicability of B.1.*
  - β₁ ≤ 1/(68√(1+L²)) ≤ 1/68 < 1/64, and Λ ≤ (64L+1)/63.
  - β(1+Λ) ≤ 64(1+L)/(63·68(1+L²)) ≤ 64√2/(63·68) = 0.0211 < 1, since (1+L)/(1+L²) ≤ (1+√2)/2 ≤ √2.
  - Correct.
- *Hypotheses of F′.* (i) holds, since Θ(T) is globally the epigraph of F, F(0) = 0. (ii) is assumed.
- *Constants.*
  - θ = Cβ ≤ 8320/(3969·68) = 0.030827 < 1/32.
  - F′(b),(c) give κ(4θ/(1+θ)) ≤ 1 + 15.96θ ≤ 1 + c_F(1+L²)β with c_F = 15.96·8320/3969 = 33.456 < 33.46 ≤ 34.
  - The least integer allowed by this proof in β₀ = 1/(N(1+L²)) is N = 68; the exact threshold is 67.08.
- *Uniformity.*
  - Only L enters, through B.1–B.2. No dimension enters: [KN] in the form used, B.1, B.2 and B.4 are dimension-free. The radius ρ is scaled out.
  - Compactness of 𝒯 is not used: each cone is handled individually.
  - Problem 2 as posed (paper l. 516–518) assumes Θ is a homeomorphism; B.1 shows this is automatic. The theorem answers Problem 2 positively, with
    C = 34(1+L²) and β₀ = 1/(68(1+L²)), for every family with a uniform Lipschitz bound L. That is more than the "compact family" of the problem.
- *Remarks.*
  - (1) (β = 0, and L = 0 versus Prop. 4.3) is correct.
  - (2) (Kirszbraun) is correct: the vector-valued Kirszbraun theorem holds in Euclidean spaces, and Θ̃⁻¹(B(0,17ρ)) ⊂ B(0,17ρ/(1−β)) ⊂ B(0,18ρ) iff β ≤ 1/18.
  - (3) is correct.
- *Cosmetic.* The statement says "Let L > 0" but Remark (1) uses L = 0, and nothing in the proof needs L > 0. Write L ≥ 0.

**Verdict F: VALID** (cosmetic wording only).

## 5. Consequences at one boundary point (constructor §5, l. 202–255)

*Definitions (l. 204–210).*
- β^L_Ω(p,·) is nondecreasing and t ↦ tε_Ω(p,t) is nondecreasing, because a representation at scale t restricts to t′ < t, and the ess sup over a
  smaller ball is smaller. ε_Ω ≥ 0.
- (4): for β′ ∈ (β^L_Ω(p,t), β₀(L)], the frame of Lemma B.1 (rotated by Q⁻¹, centred at p) represents Ω∩B(p,17t) as an epigraph with F(0) = 0 and
  E_F ≤ Cβ′|w′|, so ε_Ω(p,t) ≤ 4Cβ′. Then 4·8320/3969 = 8.385 ≤ 8.4. Correct.

**Cor. F.1 (l. 212–224).**
- *Chaining.* For j < k, Theorem F at ρ = 2^j r (with 2^j r ≤ ρ₀/2) uses a representation at scale 2^j r with any β′ ∈ (β(2^j r), β₀], and
  h = 0 on ∂Ω∩B(p,17·2^j r).
- *Sum.* The factors are positive, and Σ_{j<k}β(2^j r) ≤ (log 2)⁻¹∫_r^{ρ₀}β dt/t by monotonicity. Then c_F/log 2 = 48.267 < 48.3 < 49.
- *Dyadic version.* At scale 2^i r ∈ (2^{−(j−i)−1}, 2^{−(j−i)}], the map Θ_{j−i} represents Ω in B(p,17·2^{−(j−i)}) ⊃ B(p,17·2^i r). The chain ends in
  (2^{−j₀}, 2^{1−j₀}], and the maximum there is finite by Lemma 2.1.
- Correct.

**Verdict F.1: VALID.**

**Cor. F.2 (l. 226–237).**
- *Main statement* (factor exp(12∫ε dt/t)).
  - For η′ > ε(t), some admissible frame has t⁻¹ ess sup_{|w′|<4t}E_F ≤ η′. F′(a) then gives N_h(p,t) ≤ κ(η′)N_h(p,2t).
  - Let η′ ↓ ε(t), using that κ is continuous and increasing, then apply (c), since ε(t) ≤ 4/33.
  - Since tε(t) is nondecreasing, ε(2^j r) ≤ 2ε(t) on [2^j r, 2^{j+1}r], and 3.99·2/log 2 = 11.513 < 11.6 < 12.
  - Correct.
- *Fixed-frame statement* (factor exp(23.1∫e_F(4t)dt/t)).
  - F′(b) holds with θ = e_F(4t) ≤ 1/32, at each scale t ≤ ρ₀ (the representation restricts).
  - e_F is nondecreasing, and 15.96/log 2 = 23.025 < 23.1.
  - Correct.

Issues (all minor, wording or scope only):
- **(F.2-i) Wrong logical link (l. 228).** "In particular this holds if … e_F(4ρ₀) ≤ 1/32" is not justified. The fixed-frame hypothesis gives
  ε(t) ≤ 4e_F(4t) ≤ 1/8, and 1/8 > 4/33, so the hypothesis ε ≤ 4/33 of the main statement need not hold. The fixed-frame bound is
  nevertheless proved independently (via F′(b)) in the next sentence and in the proof.
  *Fix:* replace "In particular this holds if, in one fixed frame …" by "Fixed-frame variant: if, in one fixed frame …". No mathematical change.
- **(F.2-ii) "By (4), Cor. F.2 implies Cor. F.1 with a worse constant" (l. 237).** By (4), F.2 applies only when 4Cβ ≤ 4/33, i.e.
  β ≤ 3969/(33·8320(1+L²)) = 1/(69.18(1+L²)). That is strictly below F.1's hypothesis β < 1/(68(1+L²)). The constant becomes 12·8.4 = 100.8 in place of 49.
  *Fix:* add "provided β^L_Ω(p,t) ≤ 1/(70(1+L²)) for t ≤ ρ₀ (which holds after shrinking ρ₀ when ∫β dt/t < ∞, since β is nondecreasing)".
- **(F.2-iii) "Strictly more general" / "strictly weaker" (l. 27, l. 237) rests on Remark F.4, which is a [sketch].** §7 item 4 (l. 417)
  already flags the dependence ("Remark F.4, [sketch]"); l. 27 and l. 237 do not.
  Containment up to constants is proved by (4). Strictness needs the lower bound β^L_Ω(0,t) ≳ osc_{(0,17t)}ϑ, which is not proved.
  *Fix:* append "[sketch, Remark F.4]" to the strictness claims, or prove the lower bound for one explicit ψ.

**Verdict F.2: VALID WITH FIXES** (F.2-i, F.2-ii, F.2-iii; none affects the displayed estimates).

**Example F.3 (l. 239–249).**
- *Formula.* F = rψ(θ−ϑ(r)) gives F_r = ψ − rϑ′ψ′ and E_F = F − rF_r = r²ϑ′(r)ψ′(θ−ϑ(r)). This was verified at 40 digits for ϑ = 1/log(1/r) and for the log-spiral
  (`example_F3_check_output.txt`, error ≤ 2·10⁻⁴⁰).
- *Hypotheses of F.2.*
  - F is Lipschitz: it is continuous, with bounded gradient off 0.
  - e_F(s) ≤ ‖ψ′‖_∞μ(s). Cor. F.2 (fixed frame) applies once ρ₀ is small enough that ‖ψ′‖_∞μ(4ρ₀) ≤ 1/32; this is possible because μ is nondecreasing and Dini, so μ(0+) = 0. The file says "near 0", which covers this.
- *Twist claims.*
  - ∫|ϑ′| ≤ ∫μ ds/s, and the two are equivalent when r|ϑ′| is nondecreasing.
  - For ϑ = 1/log(1/r), rϑ′ = log⁻²(1/r) is Dini while |ϑ(r) − ϑ(0+)| = 1/log(1/r) is not.
  - For the log-spiral, E_F/r = −cψ′ has constant size; 0.603 in the numerical example.
- All correct.
- "This is the paper's Prop. D setting" refers to the excluded log-spiral, which is correct (paper l. 128–132, Problem 3 at l. 522).

**Verdict F.3: VALID.**

**Remark F.4** is labelled [sketch] and is not used in any [proved] item, apart from the strictness wording of F.2-iii above. It stays a sketch.

## 6. Stratified Dini-conical domains (constructor §6, l. 257–391)

**Lemma K (l. 261–284).** Scaled to z = 0, λ = 1.
- *Geometry.* I = ⌈log₂(10L+46)⌉ gives 2^{I−1} ≥ 5L+23, so ρ₁ = 2^{I−1} − 2 ≥ 5L+21 ≥ max{K₁, 21}. Also K > 20, and
  U₀ ⊂ B(0, K₁) since √(25 + (5L+6)²) ≤ 5L+11. Checked on a grid L ∈ [0,100] and by hand.
- *(a) Bound.* H(0,2^{I−1}) ≤ e^{(I−1)A}H(0,1) uses B(0, 2^{i+1}) ⊂ B(0,K) for i ≤ I−2. Since B(y,2) ⊂ B(0,2^{I−1}) for |y| < ρ₁,
  Lemma 2.4 (zero extension of v² is subharmonic) gives sup_{B(y,1)∩D}v² ≤ H(0,2^{I−1})/|B₁|. Correct.
- *(b) Connectivity.*
  - U₀ ⊂ D, since f(y′) ≤ 5L < y_d.
  - The vertical segments from D∩B(0,5) to U₀ stay in the epigraph and in B(0,K₁).
  - q + se_d ∈ D∩B(0,5) for q ∈ D̄∩B̄(0,4) and 0 < s < 1.
  - Unique continuation in the component W gives H(q,r) > 0. This needs no connectedness hypothesis on D∩B, as claimed.
  - Correct.
- *(c) Compactness.*
  - Arzelà–Ascoli applies to f_n. Compact subsets of D_∞ are eventually inside D_n at a uniform distance from ∂(D_n∩B(0,ρ₁)), using uniform convergence and the slope bound L.
  - Interior estimates and the bound c_A from (a) give local uniform convergence to a harmonic v_∞.
  - 1_{D_n}v_n² → 1_{D_∞}v_∞² a.e.: points below graph f_∞ eventually leave D_n, and graph f_∞ is null.
  - Dominated convergence applies inside B(0,20) ⊂ B(0,ρ₁).
  - (b) applied to (D_∞, v_∞) gives H_{v_∞}(q,r) > 0. The contradiction is legitimate, and Ψ depends only on (d, L, A, c).
- No novelty is claimed; agreed.

**Verdict K: VALID.**

**Setting (G), (DC), Theorem G (l. 286–327).**
- *Admissibility of ε_Ω in (DC).* For q ∈ ∂Ω∩B̄(0,R/2) and t ≤ c₁s(q) ≤ R/34, we have 17t ≤ R/2, so B(q,17t) ⊂ B. The frame of (H), translated to q, is admissible
  in the definition of ε_Ω. The paper's Lip(L) is a single-frame graph condition (paper l. 71–74), so this matches (H).
- *Hypotheses of F′.* Under paper (H), Ω is a domain and h ∈ C(Ω̄). So F′ (which needs D a domain and u ∈ C(D̄)) applies with D = Ω, as in
  Cor. F.2. There is no issue with Ω∩B(0,R) being disconnected (possible for large L).
- *Iteration (5).*
  - For i < k: t = 2^i r ≤ τ/2 < c₁s(x₀), and ε̄(t/s) ≤ 4/33, so F′(a),(c) apply at every scale.
  - The upper limit of the sum is 2^k r/s ≤ c₁, so Σ_{i<k}ε̄(2^i r/s) ≤ I_ε/log 2.
  - Λ_ε = e^{3.99I_ε/log 2} does not depend on x₀.
  - Correct.
- *Induction (Q_j).*
  - Case 0 is correct (r ≤ r_j < r_{j+1}).
  - Case 1 is correct. The remark "using ε̄(t/s(x₀)) ≤ ε̄(t/σ_j)" is harmless but not needed. A_j is finite by continuity of N_h on the compact
    Σ_j × [c₁σ_j/2, r_j] (Lemma 2.1), with c₁σ_j/2 < r_j.
  - Case 2 is correct. s > 0 because Σ_{j+1} is compact, and the minimum is attained at some q₁. The conditions for Lemma K hold:
    - Kλ = Ks/4 < 4r_{j+1} ≤ R/4, so B(q₁,Kλ) ⊂ B(0,3R/4) ⊂ B, and Ω∩B(q₁,Kλ) is the epigraph of f(q₁′+·) − f(q₁′), defined because |q₁′| ≤ R/2 and Kλ ≤ R/4.
    - 2^{I−2}λ = Ks/16 < r_{j+1}, so N_h(q₁,2^iλ) ≤ M_{j+1} for i ≤ I−2.
    - Quantities computed in Ω∩B(q₁,Kλ) equal those computed in Ω, because the balls lie in B(q₁,20λ).
    - |x₀ − q₁| = 4λ.
  - In Case 2, the three ranges (i) r ≤ c₁s, (ii) c₁s < r ≤ 2s, (iii) 2s < r ≤ r_j cover (0, r_j]:
    - (i) 2^k r ∈ (c₁s/2, c₁s] ⊂ [c₁s/2, 2s].
    - (iii) Lemma 2.3 with |x₀ − q₁| = s ≤ r/2 gives B(q₁,r/2) ⊂ B(x₀,r) and B(x₀,2r) ⊂ B(q₁,4r), and 2r ≤ r_{j+1}.
- *Transitions between strata and uniformity in the point.* Points of Σ_j close to Σ_{j+1} are handled by:
  - Lemma K at the nearest deeper point, at scales comparable to s;
  - the Dini iteration below c₁s;
  - the change of centre above 2s.
  All bounds (Λ_ε, Ψ_j, A_j, M_{j+1}) are uniform in x₀ ∈ Σ_j. Nestedness of the strata is indeed not used.
- *Final claim.* B(p,R_p) ⊂ B; G_p ⊃ ∂Ω∩B(p,δ_p) with δ_p = R_p/(2√(1+L²)); then Lemma 2.2 (localization, non-uniform δ_p and r_p allowed) concludes. Correct.
- *Remark (3).* Shrinking c₁ is legitimate: a nondecreasing Dini function tends to 0 at 0.

**Verdict G: VALID.**

**Elementary facts (l. 330–337).**
- (E1): E_{F_q}(w′) = ∫₀¹w′·(∇f(q′+τw′) − ∇f(q′+w′))dτ, which is ≤ |w′|ω(|w′|) in absolute value.
- (E2) follows from B.3.
- Nearest-point fact: projection onto a closed convex cone does not increase the norm, since Π(x)·(x − Π(x)) = 0. This gives (6).
- All correct.

**G.1 (l. 349–355).**
- Spine points: T − q = T, so ε = 0.
- Off the spine: ∂T ∈ Lip(τ) in a frame centred at q for every τ > τ_T(q,t). B.3 gives ε ≤ 8τ_T ≤ 8ω̄(t/dist(q,V_T)).
- Also s(q) = min{dist(q,V_T), R}, since the projection onto V_T has norm ≤ |q| ≤ R/2.
- Correct; Lemma K replaces `prop:unit`.

**Verdict G.1: VALID.**

**G.2 (l. 356–361).**
- The polar second derivatives were verified at 40 digits.
- The Cartesian Hessian satisfies |∇²F| ≤ C₂/|y′|. Numerically, r|∇²F| stays ≤ 3.25 for the log-spiral and ≤ 2.1 for the Dini twist; the bound uses r|ϑ′| ≤ M₁ and r²|ϑ″| ≤ M₂.
- On B(q′,|q′|/2), ∇F has modulus 2C₂δ/|q′|. By (E1), ε ≤ 32C₂t/|q′| for t ≤ |q′|/8. The conditions follow from t ≤ c₁s(q), with s(q) = |q| ≤ √(1+L²)|q′| and c₁ ≤ 1/(8√(1+L²)).
- At the vertex, ε ≤ 4‖ψ′‖_∞μ(4t) ≤ ε̄(t/R).
- ε̄ is nondecreasing and Dini.
- Correct.

**Verdict G.2: VALID.**

**G.3 (l. 363–373).**
- *Strata.* Strata are defined by cone dimension. q ∈ Σ_j∖Σ_{j+1} ⟺ q′ ∈ relint σ with dim σ = d−1−j, and L_σ = P_{j+1}. Correct, because the relative boundary of σ is the union of its proper faces, which are lower-dimensional cones of the fan.
- *Fan lemma.*
  - In a polyhedral fan, τ∩σ is a common face. If q′ ∈ σ∖τ, it is a proper face of σ, hence ⊂ L_σ.
  - Use of Hoffman's bound: for polyhedral convex sets A, B with A∩B ≠ ∅ there is κ such that dist(x, A∩B) ≤ κ(dist(x,A) + dist(x,B)) for all x. This is Hoffman's error bound, or bounded linear regularity of polyhedral sets; for cones it is global by homogeneity. It is applied with x = q′ ∈ σ, so dist(q′,σ) = 0. Hence dist(q′,τ) ≥ dist(q′,τ∩σ)/κ ≥ dist(q′,L_σ)/κ.
  - There are finitely many pairs, so c_𝓕 is uniform. **The use of Hoffman's bound is correct, and the constants are uniform** in q, t and the stratum.
- *Euler defect.*
  - If 4t ≤ c_𝓕 dist(q′,P_{j+1}), the open ball B(q′,4t) meets only cones containing q′. On those cones g(q′+·) − g(q′) is linear, so E = 0 a.e.
  - (E1) for φ gives ε ≤ 4ω(4t) ≤ 4ω(4Rt/s(q)).
  - (6) turns the condition into t ≤ c₁s(q) with c₁ ≤ c_𝓕/(4√(1+L²)).
  - The deepest stratum (the lineality space) is contained in every cone of a complete fan, so the condition is void there.
- *Local structure ("From G to S(h)", l. 338–346).* The local fan at p′ ∈ relint σ coincides with {τ − p′} on B(0, c_𝓕 dist(p′,L_σ)). There is one local fan per σ, hence finitely many Hoffman constants. Correct.

**Verdict G.3: VALID.** The "modulo Hoffman's bound (classical)" tag is fair; it is a classical theorem, correctly applied.

**G.4 (l. 375–386).** The computations are correct:
- The two adjacent sectors are separated by the line ℝq′ inside B(q′,4t) when 4t ≤ c_Δρ.
- ℓ is continuous, because the radial derivative ∇g_±(q′)·q′/|q′| = ψ(θ_i) on both sides.
- The modulus of the 0-homogeneous ∇g on {|y′| ≥ ρ/2} is ω_ρ(δ) ≤ C_ψδ/ρ + ω₀(Cδ/ρ).
- Edge points: s(q) = |q| ≤ √(1+L²)ρ.
- Face points: ρ := |q′| ≥ dist(q′, rays) ≥ s(q)/√(1+L²) by (6), and B(q′,4t) ⊂ {|y′| ≥ |q′|/2}.

Issue (minor, fully specified):
- **(G.4-i)** c₁ is not specified. The proof needs 4t ≤ c_Δρ at edge points and 4t ≤ ½dist(q′, rays) at face points, both for t ≤ c₁s(q). Also c₁ ≤ 1/34, and ε̄ ≤ 4/33.
  *Fix:* add "with c₁ := min{1/34, c_Δ/(4√(1+L²)), 1/(8√(1+L²))}, shrunk so that ε̄ ≤ 4/33 on (0,c₁]". With this, c_Δ ≤ 1/2 also gives
  B(q′,4t) ⊂ {|y′| ≥ ρ/2}.

**Verdict G.4: VALID WITH FIXES** (G.4-i).

**G.5 (l. 388–391)** is labelled [sketch] in §0, in §6.3, in §8(c) ("in sketch") and in ledger row G.5, and no [proved] item uses it. **It must stay a sketch.**
- Missing: the uniform graph-cone constant of AW_q̃, and the bookkeeping of strata under Φ.
- A further point to check when it is written: Lip(Θ − id) ≲ ω(Ct) needs DΦ(q̃) = A to be used as the linearization at q̃, not at 0. As written it is.

**G0 (l. 398–401).** "(3.16)" of Zhu–Zhuge is (x₀ − 0)·n ≥ −tω(t), the label `cond.qc-x0-0`. The equation number was checked by counting the
numbered displays of their §3, discounting one commented-out display. The citation is correct.
- With t ≤ |x₀ − q| ≤ √(1+L²)|w′| and the identity of §1: E_{F_q}(w′) = −√(1+|∇F_q|²)(x₀ − q)·n ≤ (1+L²)|w′|ω(√(1+L²)|w′|). Correct.
- Convex F has E_F ≤ 0: the tangent plane at w′ lies below F at 0. Correct.

**Verdict G0: VALID** (known in substance).

**Scope: are G.2–G.4 outside the paper's Theorems A/C/6.3, Cai–Zhuge and quasiconvexity?** Yes for d ≥ 3, under the following
qualifiers, which the file should state (issue **(S-i)**, wording only):
- Paper Theorem C covers **every** planar case. G.2 and G.4 are three-dimensional by definition, but G.3 includes d = 2, where it is covered.
  Restrict the claims in §0 (l. 39) and §6.3 (l. 363) to d ≥ 3.
- G.3 is outside Theorem A/6.3/Cai–Zhuge only if φ is **not linear**. If the graph of g+φ lay in finitely many hyperplanes, φ would be affine on each
  full-dimensional cone and C¹ across walls, hence linear. "With φ ≠ 0" (l. 373) should read "with φ not linear".
- Quasiconvexity: G.2 with a convex profile (rψ(θ) convex, small twist) is locally convex, hence quasiconvex, and is covered by convexity
  results. Similarly, G.4 cones with only convex corners and convex sides are convex. "None of G.2–G.4 is covered by … quasiconvexity" (l. 39) holds
  only for nonconvex profiles, i.e. reentrant corners or edges, or ψ + ψ″ < 0 somewhere.
  - Reason: at boundary points at distance |q′| from the vertex, a concave part of the profile produces deviations of order |x′| at scale |x′| ~ |q′|. So no modulus ω with ω(0+) = 0 exists.
  - The file says this correctly for G.3 ("for nonconvex g") and G.4 ("at reentrant edges"), but not in §0.
- Within these qualifiers, the claim is correct:
  - G.2 is not conical. It is also outside Felli–Ferrero (single-point asymptotics for C^{1,δ} perturbations of regular cones; no uniform bound) and outside Kriventsov–Li (single point; no bound).
  - G.3 (φ nonlinear) and G.4 (curved sides, with corners) are neither polyhedral nor Dini-flat at their edges.

## 7. Constructor §7 (open problems)

- **O2 (log-spiral, polynomial growth; l. 411–412).**
  - E_F = −c r ψ′(θ−ϑ) ≤ θ_c|w′| gives F′(b) at every scale with 17ρ ≤ R, hence N(0,r) ≤ (1+15.96θ_c)^k A with 2^k ≤ ρ₀/r.
  - Therefore N(0,r) ≤ A(ρ₀/r)^{log₂(1+15.96θ_c)}.
  - F′(b) is Lipschitz-free, so any L is allowed.
  - **VALID.**
- Item 1 (Problem 1 untouched), item 3 (Problem 4 open), the conjecture O3, and items 4–5 (sketches) are correctly tagged. Item 4 states its dependence on Remark F.4 [sketch].
- The diagnosis in item 1 is accurate: one-sidedness helps only for convex-like configurations, and an oscillating reentrant boundary defeats
  (DC). Nothing in the file bears on Problem 1.

## 8. Literature and novelty (searches of 2026-12-08)

*Searches done by this audit.*
- Citing works (OpenAlex `filter=cites:`): LMNN (W3153145902; 35 works), Zhu–Zhuge (W4323323536; 13), Kukavica–Nyström
  (W1487943478; 67), Cai–Zhuge (W4392426193; 3), Felli–Ferrero (W2029480991; 27), Kriventsov–Li (W4405475754; 5). Titles and abstracts from 2019–2026 were scanned for
  cone/conical/corner/polyhedral/piecewise/star-shaped/doubling/frequency/almost monotonicity/quasiconvex/vertex/edge/wedge.
- arXiv API, 14 abstract queries: "doubling index" combined with cone, conical, polyhedral, piecewise, or Lipschitz plus boundary; "frequency function"
  plus conical plus boundary; "almost monotonicity" plus doubling; "boundary unique continuation" plus cone; "Lipschitz cone"; nodal sets plus piecewise smooth;
  curvilinear polyhedra; Almgren plus conical plus Lipschitz; star-shaped plus doubling index; doubling plus quasiconvex.
- Two web searches: conical almost monotonicity on perturbed cones; nodal sets and the doubling index in piecewise-smooth or curvilinear
  polyhedral domains.
- Full texts read:
  - Zhu–Zhuge, arXiv:2303.02046: Definition 1.1, §3 including the proof of Lemma 3.3, Lemma 3.4, Remarks 3.5–3.6, and App. A.2.
  - Cai–Zhuge, arXiv:2403.00279: Theorem 1.1, Lemma 4.1, and the piecewise-smooth remark.
  - Felli–Ferrero, arXiv:1107.4518: (7).
  - Kriventsov–Li, arXiv:2307.10517: Thm 1.3, Assumption 1.5, Thm 1.6, and l. 109 of their introduction.
  - LMNN Lemmas 2–4 (`data/src/P132`).
- The publisher copy of Kukavica–Nyström could not be fetched. The [KN] inequality is used only through LMNN Lemma 3, as in the paper, and
  Zhu–Zhuge (3.6) with App. A.2 gives an independent proof of the same three-ball inequality for star-shaped Lipschitz domains.

*Hits not listed by the constructor (none affects the verdicts):*
- "Unique continuation from conical boundary points for fractional equations" (SIAM J. Math. Anal. 2025): Almgren monotonicity after smoothing
  the corner, at a single point, in a Felli–Ferrero-type class.
- "Unique continuation at the boundary for divergence form elliptic equations on quasiconvex domains" (J. Math. Phys. 2025): quasiconvex, no cones.
- "Geometric sets of elliptic equations with Dini coefficients" (arXiv:2609.17224): almost monotonicity of the doubling index for Dini *coefficients*
  (interior).
- "Stability of the L^p Dirichlet problem under small bi-Lipschitz transformations of domains" (arXiv:2602.08115): bi-Lipschitz deformations, but for
  L^p solvability.
- "A note on unique continuation from the edge of a crack with no star-shapedness condition" (2025): crack edges, using a straightening diffeomorphism.
- "Singular set estimates … in higher codimension" (2026): cones used in quantitative stratification; a different problem.

None of them states Problem 2, a bi-Lipschitz conical almost-monotonicity inequality, or a stratified Dini-conical bound like Theorem G.

*Verdicts.*
- **Theorem F′: KNOWN IN SUBSTANCE** (agrees with the constructor).
  - Zhu–Zhuge Lemma 3.3 at a base point x₀ uses only their (3.16), (x − x₀)·n(x) ≥ −tω(t) for x ∈ ∂Ω∩B_{2r}(x₀). This is quasiconvexity *centred at x*,
    applied to the point x₀, i.e. exactly the one-sided Euler defect relative to x₀ in unit-normal form.
  - (3.6) and their App. A.2 give the three-ball inequality, and Lemma 3.4 the passage back to x₀. LMNN Lemma 4 is the small-slope case.
  - The explicit κ(a), 3.99, and the Lipschitz-free normalization are new but routine.
- **Theorem F: NEW AS FAR AS WE CAN TELL** (modest, elementary; agrees with the constructor).
  - It is F′ plus Lemma B.2. No statement of Problem 2 or of a bi-Lipschitz conical almost-monotonicity inequality was found.
  - Within the project, both the route and the key estimate are stated without proof in the paper's §9 (l. 520) and in paper audit 1 (R3/O2). Theorem F is their completion, with sharp constants for this route (§2).
- **Cor. F.1: NEW AS FAR AS WE CAN TELL as a statement**, but it is the standard Dini iteration of F (as in paper Cor. 4.5/4.7), with no independent novelty.
- **Cor. F.2: KNOWN IN SUBSTANCE — disagrees with the constructor's "NEW AS FAR AS WE CAN TELL in this generality" (l. 436).**
  - Read pointwise, Zhu–Zhuge Lemma 3.3 + Lemma 3.4 give N(x₀,r) ≤ (1 + Cω(16r))N(x₀,2r) + Cω(16r), with C = C(L), under the one-sided condition (3.16) relative to x₀ alone.
  - Their Remark 3.6 states that a Dini ω gives sup_{s<r}N(x₀,s) ≤ C(N(x₀,r)+1). That is a two-line iteration, and it is the fixed-frame Cor. F.2, with an additive error and C(L) in place of 23.1.
  - The frame-optimized ε_Ω adds nothing of substance: each one-scale inequality is frame-independent, so frames may change from scale to scale, and the Lipschitz-free constants come from measuring the defect vertically.
  - Felli–Ferrero ((7): a two-sided power-rate defect, with much stronger conclusions) and Kukavica–Nyström/Adolfsson–Escauriaza (C^{1,Dini}) are special cases.
  - Kriventsov–Li Thm 1.6 uses a Hausdorff (C⁰) Hölder rate and a C^{1,Dini} or semiconvex cone, and leaves finite versus infinite order open. This is a different hypothesis, so it is no obstacle in either direction.
  - What is new in F.2: the explicit constants, the purely multiplicative form, and the explicit pointwise formulation. This does not justify a novelty claim.
- **Example F.3: NEW AS FAR AS WE CAN TELL as an example** (twisting cones with Dini twist, converging to the tangent cone at a non-Dini rate). It is an application of the
  known mechanism; modest.
- **Theorem G, m = 0: KNOWN IN SUBSTANCE** (Zhu–Zhuge Lemma 3.4 + Remark 3.6, for Dini-quasiconvex domains; agrees with the constructor).
- **Theorem G, m ≥ 1, with G.2–G.4 (d ≥ 3, under the qualifiers S-i): NEW AS FAR AS WE CAN TELL** (modest; agrees with the constructor).
  - The induction over strata is the paper's Theorem A/6.3 scheme, with Lemma K in place of `prop:unit`, combined with the Euler-defect iteration.
  - Cai–Zhuge explicitly anticipate extensions to "piecewise smooth/convex domains" without pursuing them. G.3 and G.4 are instances of that remark for
    (perturbed) conical configurations; G.2 is of a different kind.
- **Lemma K:** no novelty claimed; agreed.

## 9. Verdict table

| Item (ledger ID) | Verdict | Novelty | Notes |
|---|---|---|---|
| §1 identity; B0 (heuristic [failed]) | VALID | — | paper audit 1 (R3) is right |
| Lemma B.1 (B1) | VALID | — | 0/2700 numerical mismatches |
| Lemma B.2 (B2) | VALID | elementary, new input of F | C ≤ 2.0962(1+L²); **sharp** to first order in β (zigzag reaches 97.9–99.96% of C) |
| Lemma B.3 (B3), Lemma B.4 (B4) | VALID | — | |
| Theorem F′ | VALID | KNOWN IN SUBSTANCE | Zhu–Zhuge Lemma 3.3 [(3.16)] + (3.6) + Lemma 3.4; LMNN Lemma 4 |
| Theorem F (answer to Problem 2) | VALID | NEW AS FAR AS WE CAN TELL (modest, elementary) | constants 2.1(1+L²), 34, 68 confirmed; 68 is the least integer for this proof; cosmetic: "L ≥ 0" |
| Cor. F.1 | VALID | new as a statement (immediate) | 49 confirmed (c_F/log 2 = 48.27) |
| Cor. F.2 | VALID WITH FIXES (F.2-i, ii, iii) | **KNOWN IN SUBSTANCE** (constructor: new) | 12 and 23.1 confirmed (11.513, 23.025) |
| Example F.3 | VALID | new as an example (known mechanism) | formula checked at 40 digits |
| Remark F.4 | [sketch], stays | — | strictness claims depend on it (F.2-iii) |
| Lemma K | VALID | none claimed | |
| Theorem G | VALID | m = 0 KNOWN IN SUBSTANCE; m ≥ 1 NEW AS FAR AS WE CAN TELL (modest) | transitions and uniformity in the point checked |
| G.1 | VALID | (paper's Theorem A) | |
| G.2 | VALID | new as far as we can tell | |
| G.3 | VALID | new as far as we can tell (anticipated by Cai–Zhuge's remark) | Hoffman's bound correctly used; constants uniform |
| G.4 | VALID WITH FIXES (G.4-i) | new as far as we can tell (anticipated by Cai–Zhuge's remark) | specify c₁ |
| G.5 | [sketch], stays | — | correctly labelled everywhere |
| G0 | VALID | KNOWN IN SUBSTANCE | Zhu–Zhuge (3.16) citation correct |
| Scope claims (§0 l. 39, §6.3, §8) | VALID WITH FIXES (S-i) | — | d ≥ 3; φ not linear; nonconvex profiles for the quasiconvexity claim |
| O2 (log-spiral, polynomial growth) | VALID | — | |
| Novelty row L (§8, ledger) | needs revision | — | downgrade F.2 to KNOWN IN SUBSTANCE |

**Consolidated list of fixes (all minor and fully specified; none changes a displayed estimate):**
1. (F.2-i) l. 228: "In particular this holds if, in one fixed frame …" → "Fixed-frame variant: if, in one fixed frame …".
2. (F.2-ii) l. 237: after "By (4), Cor. F.2 implies Cor. F.1 with a worse constant", add "provided β^L_Ω(p,t) ≤ 1/(70(1+L²)) for t ≤ ρ₀
   (true after shrinking ρ₀ when ∫β dt/t < ∞); the constant becomes 100.8(1+L²)".
3. (F.2-iii) l. 27 and l. 237: mark "strictly weaker / strictly more general" as "[sketch, Remark F.4]".
4. (G.4-i) l. 385: "So (DC) holds with ε̄(u) = … with c₁ := min{1/34, c_Δ/(4√(1+L²)), 1/(8√(1+L²))}, shrunk so that ε̄ ≤ 4/33 on (0, c₁]".
5. (S-i) l. 39 and l. 363: "for d ≥ 3" (paper Theorem C covers d = 2). At l. 373, "with φ ≠ 0" → "with φ not linear". At l. 39: "nor, for
   nonconvex profiles, by quasiconvexity".
6. Cosmetic, l. 183: "Let L > 0" → "Let L ≥ 0".
7. Novelty (l. 41, l. 434–437, ledger row L): Cor. F.2 → "KNOWN IN SUBSTANCE (pointwise reading of Zhu–Zhuge Lemmas 3.3–3.4 and Remark 3.6;
   explicit constants new)".

## 10. Overall verdict and recommendation

**Overall: VALID WITH FIXES.** No fatal error was found and no item is INVALID.
- Theorem F gives a positive answer to Problem 2 (`prob:ML1`), with C = 34(1+L²) and β₀ = 1/(68(1+L²)). These depend only on the Lipschitz bound L, not on d, ρ or compactness. The proof is
  complete: Lemma B.1 (graph representation), Lemma B.2 (Euler defect of a perturbed cone, O((1+L²)β)|w′| down to the vertex), and the
  Prop. 4.3 scheme re-run in Theorem F′ with star-shapedness about the interior point aρe_d and the component U_n*.
- Theorem G, with the soft compactness Lemma K, correctly extends the paper's Theorem A to stratified uniformly Dini-conical domains. Examples
  G.1–G.4 verify (DC); G.3's use of Hoffman's bound is correct, with uniform constants.
- The fixes are wording, scope qualifiers, one unspecified constant (G.4), and one novelty downgrade (Cor. F.2).

**Recommendation.**
1. Apply fixes 1–7. With them, Theorem F (with F′, B.1, B.2, B.4) and Theorem G (with Lemma K and G.1–G.4) can be recorded as [proved], once the
   blind reconstruction B (launched per `AUDIT.md`) also rates them VALID, as the protocol requires.
2. The material is suitable for a revised version of `paper/boundary-doubling-cones/`:
   - Problem 2 becomes a theorem (Theorem F, with the sharp-constant remark that (1+L²) is optimal for Lemma B.2).
   - Theorem A is generalized by Theorem G, with G.2–G.4 as new examples.
   - Attribution: F′ and F.2 to the Zhu–Zhuge mechanism (known in substance), and G with m = 0 to Zhu–Zhuge Remark 3.6. G.3/G.4 should be framed as instances of the extension anticipated by Cai–Zhuge.
   - The main question (Q)/Problem 1 (d ≥ 3, general Lipschitz or C¹) and Problem 3 (log-spiral vertices) remain open, and the revision must say so.
3. Optional:
   - Prove the lower bound of Remark F.4 for one explicit ψ, to support the "strictly more general" claim; otherwise drop it.
   - Write G.5 in full, or keep it as a remark.
