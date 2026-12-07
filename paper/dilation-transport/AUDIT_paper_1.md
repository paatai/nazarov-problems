# Paper audit 1 — paper/dilation-transport

Referee: paper auditor 1 (of two independent referees). Audited files: `main.tex` md5 6f24414e7b71a8e40f8cc98910e6951e,
`main.pdf` md5 a9f5bea754e6f686de9204cd40b48072 (both checked at the start of the audit; 15 pages).
Inputs: `STATUS.md`, `code/p7_check.py`, `targets/dilation-transport/{AUDIT,NOTE,constructor_A,audit_hostile,blind_reconstruction}.md`,
and the sources (kept in /tmp only).
Scratch: `paper/dilation-transport/code_audit1/` and /tmp.

Status of this report: IN PROGRESS.

## 0. Method
For items 1–7 of `STATUS.md` ("Statements beyond the verified list") I read only the statement (from `STATUS.md` and the
statement part of the paper), wrote my own derivation below, and only then read the paper's proof and compared.
Before writing §1 I had read only the paper's lines 1–310 (introduction, §2, §3, Lemma 4.1 with its proof) and lines
317–375 (Lemma 4.3, Proposition 4.4, Remark 4.5, Proposition 5.1 with proofs), which give the notation; I had not read
Remark 4.2, Remark 5.2, §6, §7 or later.

## 1. Independent derivations of items 1–7 (written before reading the paper's arguments)

### Item 1 (Remark 4.2(b)): own derivation
Data: ξ₀ = 2, δ = 1/2, w = 1/10 on (0,1), w = 1 on [1,2], E = (0, 21/20). The weight is positive and right-continuous
(w(1) = 1 = w(1+)) but nondecreasing, so only the monotonicity hypothesis of Lemma 4.1 fails.
- W((η,2)) = (1−η)/10 + 1 for 0 < η < 1, and = 2 − η for 1 ≤ η < 2.
- W(E ∩ (η,2)) = (1−η)/10 + 1/20 for 0 < η < 1; = 21/20 − η for 1 ≤ η < 21/20; = 0 for η ≥ 21/20.
- (4.1) for 0 < η < 1: (1−η)/10 + 1/20 ≤ ½ + (1−η)/20 ⟺ (1−η)/20 ≤ 9/20, true. For 1 ≤ η < 21/20:
  21/20 − η ≤ 1 − η/2 ⟺ η ≥ 1/10, true. For η ≥ 21/20 trivial.
- |E| = 21/20 > 1 = δξ₀ (and |E ∩ (η,2)| ≤ δ(2−η) fails for every η < 1/10).
Exact rational check (`code_audit1/items_1_3_5.py`): the margin of (4.1) is positive on a grid of step 1/4000 and at the
breakpoints. Conclusion: the statement is correct; the example shows that "nonincreasing" cannot be replaced by
"nondecreasing" in Lemma 4.1.

### Item 2 (Remark 5.2(b)): own derivation
Notation of Proposition 5.1: u = F(a), v = G(b), s = u+v, F(z) = u/s, G(z) = v/s, μ_L, μ_R normalized restrictions to
K_L = (α,z), K_R = (z,β). Let ν̌_κ be the image of ν_κ under ξ ↦ −ξ and ρ = (u/s)ν̌_κ + (v/s)ν_κ on (−c_κ, c_κ). Its
distribution function H(ξ) = ρ((−c_κ, ξ)) is (u/s)S(−ξ) for ξ ≤ 0 and 1 − (v/s)S(ξ) for ξ ≥ 0; it is continuous and strictly
increasing (positive density on both sides), a homeomorphism of (−c_κ, c_κ) onto (0,1), with H(0) = u/s. So the increasing
map is Φ = F⁻¹∘H, and Φ(0) = F⁻¹(u/s) = z.
- ξ > 0: G(Φ(ξ)) = 1 − H(ξ) = (v/s)S(ξ), i.e. G_R(Φ(ξ)) = S(ξ) with G_R = G/G(z) = μ_R((·,β)) on K_R. Hence
  Φ|(0,c_κ) = G_R⁻¹∘S, the map of Lemma 2.3 for μ_R.
- ξ < 0: F(Φ(ξ)) = (u/s)S(−ξ), i.e. F_L(Φ(ξ)) = S(−ξ) with F_L = F/F(z) = μ_L((α,·)). For the reflection μ̌_L (supporting
  interval (−z,−α)), Ǧ_L(y) = μ̌_L((y,−α)) = F_L(−y), and the map of Lemma 2.3 for μ̌_L is Ť_L = Ǧ_L⁻¹∘S, i.e.
  F_L(−Ť_L(η)) = S(η). With η = −ξ: Φ(ξ) = −Ť_L(−ξ).
Conclusion: correct, provided Ť_L denotes the map of Lemma 2.3 for the reflection of μ_L (the map used in the symmetric part
of Proposition 4.4). Remark (not an error): ρ has a jump of its density at 0 unless u = v, and Φ is concave on (0,c_κ) and
convex on (−c_κ,0), so Φ is in general neither concave nor convex; one should not claim more than "one map".

### Item 3 (Remark 5.2(c)): own derivation
For z′ ∈ (a,b) let μ_{L′}, μ_{R′} be the normalized restrictions to (α,z′), (z′,β) (κ-concave by Lemma 2.4(a)). The sets
B′∩(z′,b) and B′∩(a,z′) satisfy the one-sided conditions of Proposition 4.4 with x₀ = b in (z′,β), resp. x₀ = a in (α,z′).
Proposition 4.4 gives μ(B′∩(z′,b)) ≤ G(z′)[1 − φ(v/G(z′))] = G(z′) − M_κ(v, G(z′); δ) (homogeneity:
G·M_κ(v/G,1;δ) = M_κ(v,G;δ)), and likewise μ(B′∩(a,z′)) ≤ F(z′) − M_κ(u, F(z′); δ). Since F(z′)+G(z′) = 1 and μ{z′} = 0,
the bound from the split at z′ is 1 − M_κ(u,F(z′);δ) − M_κ(v,G(z′);δ). Write M(x,y) = y φ(x/y) for 0 < x ≤ y (perspective of φ).
With F = F(z′), G = G(z′): M(u,F) + M(v,G) = (F+G)[(F/(F+G))φ(u/F) + (G/(F+G))φ(v/G)] ≤ φ((u+v)/(F+G)) = φ(s), by concavity of
φ on [0,1] (Lemma 2.1(a)); u/F, v/G ∈ (0,1). Hence the bound is ≥ 1 − φ(s) = χ(μ(J)), with equality when u/F(z′) = v/G(z′),
i.e. F(z′) = u/s, i.e. z′ = z. For κ < 1, φ is strictly concave on (0,1] (φ′ = δ(φ(u)/u)^{1−κ} strictly decreasing), so z is the
unique optimal split; for κ = 1 all splits give δμ(J) = χ(μ(J)). Random numerical test (20000 cases, κ ∈ {−3,…,1}): no
violation. Conclusion: correct; only concavity of φ on [0,1] and homogeneity are needed (equivalently: M_κ(·,·;δ) is concave
and 1-homogeneous on the positive quadrant for κ ≤ 1, hence superadditive).

### Item 4 (sentence after the proof of Theorem 1.2): own derivation
Claim: μ(A) ≥ φ(μ(Ã)) whenever Ã ≠ ∅; so for κ > 0 and μ(Ã) = 0, μ(A) ≥ φ(0) = (1−δ)^{1/κ}.
The chain Lemma 3.2 (needs Ã ≠ ∅ only: no gap is K, so each gap has one or two endpoints in K and satisfies (P_a) and/or
(S_b)) → Propositions 4.4/5.1 (no hypothesis on μ(Ã)) → Lemma 3.3 (needs Ã ≠ ∅ only) gives μ(A) ≥ φ(μ(Ã)); the hypothesis
μ(A_δ) > 0 of Theorem 1.2 is not used anywhere in this chain, and φ(0) is defined as the limit, consistent with
Lemma 2.1. The case Ã ≠ ∅ with A_δ = ∅ (Ã ⊄ A) is covered too. The hypothesis Ã ≠ ∅ cannot be dropped: A = ∅ has Ã = ∅
and μ(A) = 0 < (1−δ)^{1/κ}. Sharpness check (κ = 1, uniform on (0,1), x₀ ∈ (0,1), A = [δx₀, x₀ + (1−δ)(1−x₀)]): Ã = {x₀}
and μ(A) = 1−δ = φ(0); and for ν_κ, A = (δc_κ, c_κ): Ã = ∅ and ν_κ(A) = (1−δ)^{1/κ}. Conclusion: correct.

### Item 5 (Remark 6.2): own derivation
(i) Extension. Suppose μ is a probability measure with density p > 0 a.e. on the open interval K = (α,β) (so F, G are
homeomorphisms of K onto (0,1)) and with κ-concave tails: G(ta+(1−t)b) ≥ M_κ(G(a),G(b);t) and the same for F, for all
a,b ∈ K, t ∈ (0,1). Where κ-concavity of μ enters the proof of Theorem 1.2: (1) Lemma 2.3(b), only through (2.1) for pairs
of half-lines (x,β), i.e. through the right tail G; (2) the symmetric part of Proposition 4.4 via the reflection, i.e. the
left tail F; (3) Lemma 2.4(a) in Proposition 5.1, where μ_R is used only through Proposition 4.4 first part (right tail
G_R = G/G(z) on K_R: κ-concave by homogeneity of M_κ) and μ_L only through the symmetric part (left tail F_L = F/F(z):
κ-concave by homogeneity). The left tail of μ_R and the right tail of μ_L, which are not inherited, are never used.
Lemmas 3.1–3.3 use only absolute continuity. So the extension holds provided the remark's (6.1) is exactly the
two-tail condition and the positivity a.e. gives the homeomorphism property. (To be compared with the paper's wording.)
(ii) Example p = c(1 + sin(5x)/10) on (0,1), κ = 0. c = 1/(1 + (1−cos 5)/50) ≈ 0.985876 ≥ 1/1.04 > 10/11.
(log G)″ = −(p′G + p²)/G² and (log F)″ = (p′F − p²)/F². Since 0 < F, G < 1, both are < 0 as soon as |p′| < p².
|p′| = (c/2)|cos 5x| ≤ c/2 < (81/110)c ≤ (81/100)c² ≤ p² (the middle inequality is c ≥ 10/11). (log p)″ = (pp″ − p′²)/p²; at
x = 3π/10 ∈ (0,1): sin 5x = −1, cos 5x = 0, so (log p)″ = p″/p = (5c/2)/(9c/10) = 25/9 > 0. Not unimodal: p has a local max at
π/10 (p = 1.1c), a local min at 3π/10 (p = 0.9c), and increases on (3π/10, 1) (p(1) ≈ 0.904c). In fact μ is not κ-concave for
any κ ∈ [−∞,1] (at a strict interior local minimum p^{κ/(1−κ)} fails to be convex for κ < 0, and the density is not
quasi-concave). Numerical check (`code_audit1/items_1_3_5.py`): min(p′G + p²) ≈ 0.772, min(p² − p′F) ≈ 0.655 on a grid;
(log p)″(3π/10) = 25/9. Conclusion: correct.

### Item 6 (Remark 7.1): own computation
Closed forms: ε_{1/2} = (1 − 2/e)·min{1/2, 3/(16e)} = (3/(16e))(1 − 2/e) = 0.0182266640; m = ε/(8·¼) = ε/2 = 0.009113332;
τ = ε/(2(½+ε)) = 0.01758561. Independent script `code_audit1/item6_independent.py` (y₀ by `findroot`, B′ summed to z = 60 with the
rigorous tail bound 0 ≤ omitted ≤ e^{−60}, exact check of (7.2) at the right end of every empty interval):
δ = ½, explicit parameters: y₀ = 0.47868516, μ(C)^δ = 0.9954329, μ(A) = 0.99434364, gap = 1.0892626·10⁻³, proof bound
m e^{−τ}(δ+ε) − (1−(1−m)^δ) = 7.3349646·10⁻⁵. δ = ½, m = 0.3, τ = 0.002: μ(C)^δ = 0.83666003, μ(A) = 0.82024551 (gap 0.0164).
δ = 0.2 and 0.8 also agree with `code/p7_check_output.txt` (gaps 3.7267·10⁻⁴, 2.2099·10⁻³).
Rerun of `code/p7_check.py` with `taskset -c 0`: 29.0 s, output byte-identical to the committed `code/p7_check_output.txt`.

### Item 7 (§7.3(a)): own derivation (notation checked against the proof of Theorem 1.3, see §3)
If B ⊃ (x₀ − y₀, x₀) (a "greedy prefix" of length y₀ just left of x₀ = log m) and x ∈ C = [x₀,0), then the closed segment
Δ = [x₀ − y₀, x] ⊂ K contains x, and |A ∩ Δ| = x − x₀ (since A ∩ Δ = [x₀, x] up to the null set {x₀ − y₀}), |Δ| = x − x₀ + y₀.
x ∈ A_δ would require x − x₀ ≥ (1−δ)(x − x₀ + y₀) ⟺ x − x₀ ≥ (1−δ)y₀/δ. So every x ∈ C with x − x₀ < (1−δ)y₀/δ (there are
such x, e.g. x = x₀, since x₀ < 0) is not in A_δ, and C ⊄ A_δ.
(Checked afterwards against Step 4 of the proof of Theorem 1.3: B′ ⊃ (0, y₀], so B = x₀ − B′ ⊃ [x₀ − y₀, x₀), as assumed.)

## 2. Comparison with the paper and verdicts on items 1–7

| Item | Paper's text | Comparison | Verdict |
|---|---|---|---|
| 1 | Remark 4.2(b), lines 313–314 | Same three ranges of η and the same bounds (the paper bounds the middle range by 1/20 < ½·19/20). Agrees with §1. | **VALID** |
| 2 | Remark 5.2(b), line 379 | Same statement, no proof given; my derivation (§1, item 2) supplies it, with Ť_L the map of Lemma 2.3 for the reflection of μ_L, exactly as the paper defines it. | **VALID** |
| 3 | Remark 5.2(c), line 381 | Same argument (homogeneity + concavity + 1-homogeneity ⇒ superadditivity of M_κ(·,·;δ)); also μ_L((α,a)) = μ_R((b,β)) = s, checked. The concavity of M_κ on [0,∞)² for κ ≤ 1 is stated without proof; it is standard and also follows from Lemma 2.1(a) by the perspective argument in §1. | **VALID** |
| 4 | Sentence after the proof of Theorem 1.2, line 396 | Same. The proof of Theorem 1.2 uses μ(A_δ) > 0 only to get Ã ≠ ∅ (line 387). | **VALID** |
| 5 | Remark 6.2, lines 402–412 | (i) The paper's list of uses (Lemma 2.3(b): first inequality of (6.1); symmetric part of Prop. 4.4: second; Prop. 5.1: G/G(z) on K_R and F/F(z) on K_L; Lemma 3.1(c): absolute continuity) is the same as mine. (ii) Example: same computation, including the bound c ≥ 10/11 (immediate from 1 + sin(5x)/10 ≤ 11/10). **But** the sentence "This class is strictly larger than the class of κ-concave measures" (line 407) is false for κ = 1: for κ = 1 the two inequalities (6.1) say that G and F = 1 − G are both concave, so G is affine on K, K is bounded and μ is uniform, i.e. 1-concave. For every κ < 1 the sentence is true (perturbations p = c(1 + ε sin Nx) with |p′| ≤ (1−κ)p² have κ-concave tails, since (G^κ)″ and (log G)″ have the sign of (κ−1)p² − Gp′ up to the factor κ, and fail κ-concavity at an interior strict local minimum of p); the paper only gives κ = 0. See R3. | **VALID WITH FIXES** (R3) |
| 6 | Remark 7.1, line 490 | All numbers agree with my independent computation and with a rerun of the paper's script (§1, item 6); the description of the script (truncation at z = 80, omitted part positive, grid check of (7.2)) is accurate. | **VALID** |
| 7 | §7.3(a), line 494 | Same argument, B ⊃ [x₀ − y₀, x₀) stated explicitly. The first sentence (via Theorem 1.2: μ(A_δ) < μ(C), hence C ⊄ A_δ) is also correct. | **VALID** |
