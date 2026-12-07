# Paper audit 1 — paper/dilation-transport

Referee: paper auditor 1 (of two independent referees). Audited files: `main.tex` md5 6f24414e7b71a8e40f8cc98910e6951e,
`main.pdf` md5 a9f5bea754e6f686de9204cd40b48072 (both checked at the start of the audit; 15 pages).
Inputs: `STATUS.md`, `code/p7_check.py`, `targets/dilation-transport/{AUDIT,NOTE,constructor_A,audit_hostile,blind_reconstruction}.md`,
and the sources (kept in /tmp only).
Scratch: `paper/dilation-transport/code_audit1/` and /tmp.

Status of this report: FINAL (2026-12-07).

**Verdict: PASS WITH MINOR REVISIONS** (required changes R1–R7 in §8). Items 1–4, 6, 7: VALID; item 5: VALID WITH FIXES
(R3). Theorem 1.2, Theorem 1.3 and all other proofs: VALID.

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
τ = ε/(2(½+ε)) = 0.01758561. Condition (7.1) needs no numerics: the margin δh − N is 0 at y₀ and at every c_j by
construction, increases on each empty part (N constant, h increasing) and decreases to 0 on each block of B′, so it is ≥ 0
with equality exactly at y₀ and the c_j. Independent script `code_audit1/item6_independent.py` (y₀ by `findroot`, B′ summed
to z = 60 with the rigorous tail bound 0 ≤ omitted ≤ e^{−60}):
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
| 6 | Remark 7.1, line 490 | All numbers agree with my independent computation and with a rerun of the paper's script (§1, item 6); the description of the script (truncation at z = 80, omitted part positive, grid check of (7.1)) is accurate. | **VALID** |
| 7 | §7.3(a), line 494 | Same argument, B ⊃ [x₀ − y₀, x₀) stated explicitly. The first sentence (via Theorem 1.2: μ(A_δ) < μ(C), hence C ⊄ A_δ) is also correct. | **VALID** |

## 3. Verified core, line by line

### Theorem 1.2 (lines 105–110) and its proof (§§2–6)
- (1.2), lines 49–53: definition for μ(X)μ(Y) > 0 with inner measure; the remark that the restriction is immaterial for
  κ ≤ 0 is right (M₀(u,0) = 0, convention for κ < 0). Homogeneity of M_κ: yes.
- Lemma 2.1 (lines 138–153). φ′ = δ(φ/u)^{1−κ} and φ/u = (δ + (1−δ)u^{−κ})^{1/κ}: checked; φ/u nonincreasing for κ ∈ (0,1)
  and κ < 0 (base and exponent signs as stated); κ ∈ {0,1} separately. Continuity at 0 from the definition of φ(0). (b): the
  chord argument χ(u) ≤ (u/U)χ(U) and the countable limit are right.
- Lemma 2.2 (lines 162–179). (a)–(c) checked, including κ = 1 (p₁ ≡ 1) and κ < 0. (d): the ratio (z−a)/(z−y) increases in
  y and z, infimum (x−a)/x over 0 < y < a (not attained, since segments lie in (0,c_κ)), hence A_δ = [a/δ, c_κ), and
  a < δc_κ gives a/δ < c_κ. Equality from (c) with ξ = a/δ. Correct.
- Lemma 2.3 (lines 190–212). (a) π-system argument; (b) t(a,β) + (1−t)(b,β) = (ta+(1−t)b, β) and the chain of
  (in)equalities, G decreasing; (c) standard facts on concave functions, w > 0 by strict monotonicity; (d) absolute
  continuity on compact subintervals and uniqueness of Radon measures. All correct. The remark after the lemma (T(δξ) ≥ δT(ξ)
  when T(0+) = 0 gives [BN, (6.2)]) is right; "only intervals (η,ξ₀) with η > 0 are used" is true (Prop. 4.4).
- Lemma 2.4 (lines 218–232): the inclusion tX′+(1−t)Y′ ⊂ (tX+(1−t)Y) ∩ J and inner measures handled correctly; (b) trivial.
- Lemma 3.1 (lines 241–255). (a) with the convention of [BN, p. 57] for degenerate segments; (b) the endpoint case with
  Δ_j = [min{x_j, y}, z] is right; (c) uses the two-sided intervals [x−r, x+r] and Lebesgue's density theorem: correct.
- Lemma 3.2 (lines 261–272): the endpoints of a gap that lie in K belong to Ã; (P_a), (S_b) from Δ = [a,x], [x,b]. Correct.
- Lemma 3.3 (lines 274–284): μ(B∩Ã) = 0 and Lemma 2.1(b); the translation of [BN, Lemma 4.2] (u − ψ(u) = χ(u)) is right
  (checked against [BN, pp. 63–64]).
- Lemma 4.1 (lines 289–309): f = 1/w positive, bounded by 1/w(ξ₀), nondecreasing, right-continuous on [η, ξ₀]; σ finite;
  Tonelli; W(X ∩ [ζ,ξ₀)) = W(E ∩ (ζ,ξ₀)) since W has no atoms; the bracket equals |(η,ξ₀)| by (4.2) for X = (η,ξ₀); limit
  η ↓ 0. Correct. Remark 4.2: item 1.
- Lemma 4.3 (lines 317–323): correct (if ∫₀^ℓ ρ = ∞ the claim is trivial; otherwise all integrals in the proof are finite;
  in the application ρ = p_κ ≤ 1).
- Proposition 4.4 (lines 327–347): T maps (η,ξ₀) onto (T(η),x₀); (4.1) from (4.4) with y = T(η) and Lemma 2.3(d);
  bathtub with ℓ = δξ₀ < c_κ; S(ξ₀) = μ((x₀,β)). Symmetric part via μ̌, −x₀, −B′: the conditions transform correctly.
  Equality case: |(0,δx₀) ∩ (y,x₀)| = (δx₀ − y)₊ ≤ δ(x₀ − y). Correct. Remark 4.5: correct ([BN, Lemma 6.1] for the complement).
- Proposition 5.1 (lines 355–374): F(b) = 1 − v > u/s ⟺ v(1−u−v) > 0; G(z) = v/s; μ_R((b,β)) = v/(v/s) = s and
  μ_L((α,a)) = s; the right half is a boundary gap of type (inf K_R, b) for μ_R (main part of Prop. 4.4), the left half
  of type (a, sup K_L) for μ_L (symmetric part, i.e. the map from ν_κ to the reflection of μ_L); μ(B′) = (u/s)μ_L(B_L) +
  (v/s)μ_R(B_R) because μ(K_L) = u/s, μ(K_R) = v/s and μ({z}) = 0, and u/s + v/s = 1, so the bound is
  1 − φ(s) = χ(μ(J)). Correct. Remark 5.2: items 2 and 3.
- §6 (lines 384–396): the three gap types are exhaustive because J ≠ K; Lemma 3.3 concludes. Correct.
**Verdict on Theorem 1.2 and its proof: VALID.** No gap; the proof is complete for every κ ∈ (−∞,1], δ ∈ (0,1) and Borel A.

### Theorem 1.3 (lines 118–124) and its proof (lines 433–487)
Step 1: T(x) = log((e^x − m)/(1−m)) maps (x₀,0) increasingly onto (−∞,0), pushes μ_C to μ, T(x) < x ⟺ x < 0. Step 2: for
T(x) < x₀, e^{T(x)} = me^{−y}, x = x₀ + log(1+(1−m)e^{−y}), x − T(x) = h(y), B ∩ [T(x),x] = x₀ − (B′ ∩ (0,y]). Step 3:
μ(B) = m∫_{B′}e^{−z}. Step 4: h′ = 1/(1+(1−m)e^{−y}) ∈ (0,1), g = δh − id strictly decreasing with g(0) = δlog(2−m) > 0;
0 < r_j < δτ; N(c_j) = δh(c_j). Step 5: three cases, using h increasing and 1-Lipschitz. Step 6: the comparison
e^{−c_j} ≥ e^{−τ}e^{−z} on [c_{j−1}, c_j]; I = ∫M′e^{−z} = ∫Me^{−z} (boundary terms vanish, M ≤ z); M = δz + D;
log(1+(1−m)v) ≥ log(1+v/2) ≥ v/2 − v²/8 ≥ 3v/8 ≥ 3/(8e) on [0,1]; ∫₀¹ze^{−z} = 1 − 2/e. Step 7: Taylor with
(1−θ)^{δ−2} ≤ 2^{2−δ} ≤ 4; 2δ(1−δ)m ≤ ε_δ/4; e^{−τ} ≥ 1 − τ = (δ + ε_δ/2)/(δ + ε_δ); the final chain is strict.
(H_T) is required for μ_C-a.e. x (line 423) and is proved for every x ∈ (x₀,0). The scope (C ⊄ A_δ, so only arguments
that use (H_T) alone are excluded) is stated in the theorem's discussion (line 124) and in §7.3.
**Verdict on Theorem 1.3 and its proof: VALID.** Independent numerics: §1, item 6.

## 4. The other proofs
- Corollary 7.2 (lines 502–515): μ̂ log-concave [Bor75]; Knothe map by induction over the coordinates (the conditional laws
  of x do not depend on y); T̂ = ∇Φ with Φ convex; uniqueness of the monotone (convex-gradient) map. The uniqueness needs
  no moment assumption in McCann's form ([McC], Main Theorem, p. 310: the gradient of a convex function pushing μ forward to
  ν is unique μ-a.e. when μ vanishes on Borel sets of Hausdorff dimension d−1); here μ̂_Ĉ is absolutely continuous, and
  μ̂ is log-concave, so all moments are finite and Brenier's setting is also available.
  Segments [z, T̂(z)] = [T(x),x] × {y}. **VALID.** (Optional O2: cite [McC, Main Theorem].)
- Proposition 8.1, Proposition 8.2 and Corollary 8.3 (lines 521–583): checked; the endpoint-form lifting of bad intervals
  and the inclusion P^{-1}(tA′+(1−t)B′) ⊇ tP^{-1}A′+(1−t)P^{-1}B′ (the hostile audit's two fixes) are in the text;
  Prop. 8.2's second-order expansion and Cor. 8.3's citation of [BN, Lemma 3.3] are right. **VALID.**
- Remark 8.4 (line 587): matches [Kla, Theorem 1.2] (smooth positive density on a weighted manifold, finite first moment of
  f) and [Tsu, Remark 4.2]; "κ ≤ −1 may have no first moment" is right (ν_κ, tail ξ^{1/κ}).

## 5. Wording versus status (`targets/dilation-transport/AUDIT.md`, coordinator's conclusion)
- Verified results: Theorem 1.2 (T1) and Theorem 1.3 (P7) are the two verified claims; the title and §1.5 claim exactly
  T1 and P7. Hostile-only results (Cor. 7.2, Prop. 8.1, Prop. 8.2): grouped as "Further results … complete but elementary"
  (line 128); the audit labels are in `STATUS.md`, as in the other papers of the project. Cor. 8.3 is labelled as a
  consequence of localization by citation. Acceptable.
- **Overstatement (R2):** the abstract (line 35) and the end of §1.3 (line 93) say that the plan information "together with
  κ-concavity" does not imply the sharp inequality; this is proved only for κ = 0 (Theorem 1.3; Problem 9.3 asks for other
  κ). The coordinator's conclusion says "for κ = 0".
- Sense of "proof by transport": (MT) (lines 96–98), line 100 and Remark 6.3 (line 415) state clearly that the proof uses
  one monotone map per side of each gap and not a global plan. Two inaccuracies in this description: R4 (the claim that
  every transport map in 1D is the monotone rearrangement) and R7 (the maps for right boundary gaps and for the left halves
  of interior gaps go to reflections).
- n ≥ 2 by localization, not transport: line 128, §8.3, Remark 8.4. OK.
- Credits to [BN] for the reduction to single gaps (Lemma 3.3, line 112–113) and for the half-line step (remark after
  Lemma 2.3, Remark 4.5, line 113): OK. Integration by parts credited to [NSV, Appendix] and [BN, (4.6)–(4.7)]: OK (see O3).
- Novelty "as far as we can tell" (lines 113, 124): OK. Open problems stated as open (line 100, §9): OK.
- Remark 6.1 (line 399), last sentence, says that only the one-sided conditions (P_a), (S_b) of the δ-property are used;
  Lemma 3.1(c) also uses the two-sided condition on [x−r, x+r] for x ∈ Ã (R5).

## 6. Citations and quotations
Checked against the sources (texts in /tmp and git-ignored `data/`):
- The question, quoted verbatim, is in [BN, §1, p. 56] (Zapiski pagination): checked word for word. [BN] Theorem 1.1 p. 55,
  (1.4) p. 55, conventions and measurability p. 57, δ ∈ {0,1} pp. 57–58, B^δ, (2.1), (2.2) and Theorem 2.1 p. 58, the
  equivalence of (1.5) with (2.2) and Borell's description p. 59, Lemma 3.1 p. 59, Lemmas 3.2–3.3 pp. 60–62, Prop. 4.1
  p. 63, Lemma 4.2 and ψ pp. 63–64, (4.6)–(4.7) pp. 64–65, §5 (rearrangement), (6.1) p. 71, A_δ = [a/δ,c) and Lemma 6.1,
  (6.2) p. 72: all as cited. English translation: J. Math. Sci. 152 (2008) no. 6, 826–839 (OpenAlex).
- [NSV] (arXiv:math/0108212v2): Remark and Claim in §1, the invitation on p. 4, Appendix (regular/exceptional intervals,
  surgery, decreasing rearrangement): as cited. Bibliographic data as given.
- [Bob03] pp. 151–175, Theorem 2.1, Remark 2.2 (Brenier map), Remark 2.3 quote p. 156: verbatim. [Bob07] EJP 12 (2007),
  paper no. 39, 1072–1100: Theorem 4.1, quote and tensorization remark p. 1080, (4.4)–(4.7) p. 1081, "with y = T(x)" p. 1082.
- [Fra] EJP 14 (2009) 2068–2090 (OpenAlex, Crossref, HAL, zbMATH); "no. 71" confirmed only through the bibliography of
  [Tsu] (the journal pages block automated access). Content as described (localization by extreme points for s ≤ ½, NSV for
  the rest).
- [Bre] CPAM 44 (1991) no. 4, 375–417; [McC] Duke 80 (1995) no. 2, 309–323 (both via OpenAlex; McCann's Main Theorem read
  in the author's PDF); [Kla] Mem. AMS 249 (2017) no. 1180, Theorem 1.2 (arXiv:1408.6322); [Kno] Michigan Math. J. 4
  (1957) 39–52; [LS] RSA 4 (1993) 359–412; [Bor74], [Bor75]; [FG] Adv. Math. 204 (2006) no. 2, 509–529; [Bou] LNM 1469
  (1991) 127–137: all correct.
- [Tsu] AGMS 9 (2021): correct but incomplete (no. 1, 219–253; O5). [Bob07]: "paper no. 39" may be added (O5).
- All 15 bibliography items are cited and all citations resolve.

## 7. Build and metadata
- Three pdflatex passes of a copy of `main.tex` (in /tmp): exit 0, no undefined references or citations, no over/underfull
  boxes. **But every pass prints** `pdfTeX warning (ext4): destination with the same identifier (name{equation.7.1}) has
  been already used, duplicate ignored`. Cause: the display (H_T) (lines 422–424) is a numbered `equation` with `\tag`, so
  hyperref creates the anchor `equation.7.1` there, and the display (7.1) (line 443, `eq:Ncond`) creates it again; links
  to (7.1) therefore jump to (H_T). Tested fix: `equation*` at lines 422 and 424 (R1): no warnings, identical text
  (pdftotext diff empty), labels unchanged. `STATUS.md`'s "no warnings" is inaccurate until this is fixed.
- The committed `main.pdf` is current: identical to my rebuild after removing /CreationDate, /ModDate and /ID (same size,
  same text).
- pdfinfo: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 15 pages. Author line on p. 1: "Curated by
  Paata Ivanisvili". Acknowledgment (line 606, p. 15): character for character the project's standard closing line (as in
  `BRIEF.md` and the other papers); no other company or product names in the text or metadata.

## 8. Verdict: PASS WITH MINOR REVISIONS

### Required changes
- **R1 (build; lines 422, 424).** Replace `\begin{equation}\label{eq:HT}\tag{H$_T$}` by
  `\begin{equation*}\label{eq:HT}\tag{H$_T$}` and `\end{equation}` (line 424) by `\end{equation*}`. Rebuild, recommit the
  PDF and update the md5s in `STATUS.md`.
- **R2 (scope of Theorem 1.3; lines 35 and 93).** Line 35: replace "together with $\kappa$-concavity, does not imply the
  sharp inequality:" by "together with $\kappa$-concavity, does not imply the sharp inequality for $\kappa=0$:". Line 93:
  replace "and show that it does not imply \eqref{eq:main}." by "and show that for $\kappa=0$ it does not imply
  \eqref{eq:main} (Theorem~\ref{thm:P7}; other values of $\kappa$ are open, Problem~\ref{prob:other-kappa})."
- **R3 (Remark 6.2, line 407).** Replace "This class is strictly larger than the class of $\kappa$-concave measures." by
  "For $\kappa=1$ it coincides with the class of $1$-concave measures, because then \eqref{eq:tails} says that $F$ and
  $G=1-F$ are both concave, so that $\mu$ is uniform; for $\kappa=0$ it is strictly larger than the class of log-concave
  measures." (Optionally add that the same perturbation argument works for every κ < 1, see §2, item 5.)
- **R4 (lines 100 and 415).** "every transport (map) between atomless measures is (a/the) monotone rearrangement" is false
  (x ↦ 2x mod 1 preserves the uniform measure on (0,1)). Line 100: replace "in dimension one every transport between
  atomless measures is a monotone rearrangement of the line, so a one-dimensional proof by transport is also a proof by a
  change of variables" by "in dimension one the increasing transport map between two atomless measures is the monotone
  rearrangement, which is also the Knothe map and the Brenier map, so a one-dimensional proof by such maps is also a proof by
  a change of variables". Line 415: replace "every transport map between atomless measures is the monotone rearrangement"
  by "the increasing transport map between two atomless measures is the monotone rearrangement".
- **R5 (Remark 6.1, line 399, last sentence).** Replace "Only part of the $\delta$-property is used, namely the one-sided
  conditions (P$_a$) and (S$_b$) at the endpoints of the gaps, for intervals contained in the closures of the gaps." by
  "Only part of the $\delta$-property is used: the one-sided conditions (P$_a$) and (S$_b$) at the endpoints of the gaps,
  for intervals contained in the closures of the gaps, and, in Lemma~\ref{lem:core}(c), the condition for the intervals
  $[x-r,x+r]$, $x\in\Ac$, which shows that $\Ac\setminus A$ is a null set."
- **R6 (§7.3(c), line 498).** "For a point $x\in C$ close to $x_0$ … about $\log(2-m)$ for small $y$" is self-contradictory
  (x close to x₀ means large y = x₀ − T(x), and then x − x₀ is small). Replace the first sentence by "For a point $x\in C$
  with $T(x)<x_0$, the transport segment $[T(x),x]$ contains the piece $[x_0,x]\subset C\subset A$, whose length
  $\log(1+(1-m)e^{-y})$, $y=x_0-T(x)$, is about $\log(2-m)$ when the segment reaches only slightly beyond $x_0$."
- **R7 (reflections; lines 35, 98, 112, 399, 415).** Right boundary gaps and the left halves of interior gaps use the
  increasing maps from ν_κ to the reflections μ̌ and μ̌_L (Prop. 4.4, symmetric part; Prop. 5.1), and these use the other
  tail inequality. Line 35: "forward to $\mu$ or to normalized restrictions of $\mu$" → "forward to $\mu$, to normalized
  restrictions of $\mu$, or to the reflections of these measures under $x\mapsto-x$". Line 98: "by means of monotone maps
  between $\nu_\kappa$ and $\mu$, or between $\nu_\kappa$ and normalized restrictions of $\mu$ to subintervals" → "by means
  of the increasing maps from $\nu_\kappa$ to $\mu$, to normalized restrictions of $\mu$ to subintervals, or to the
  reflections of these measures". Line 112: after "the increasing map $T$ that pushes $\nu_\kappa$ forward to $\mu$" add
  "(for a gap at the right end of $K$, to the reflection $\check\mu$ of $\mu$)". Line 399, item (c): "to $\mu$, to $\mu_L$ or
  to $\mu_R$" → "to $\mu$, to $\check\mu$, to $\mu_R$ or to $\check\mu_L$". Line 415: "or to a normalized restriction of
  $\mu$" → "to a normalized restriction of $\mu$, or to the reflection of one of these measures".

### Optional suggestions
- O1 (§7.3(b), line 496): "which are not transport segments of the plan T: μ_Ã → μ" is not literally true: for
  Ã = K∖(a,b) one has T(a) = z, so [a,z] is the transport segment of a. Suggest "which are in general not transport
  segments …; moreover the gap endpoints form a countable, hence μ_Ã-null, set, so (H_T) says nothing about them".
- O2 (line 512): cite "[McC, Main Theorem]" for the uniqueness (no moment assumption needed).
- O3 (line 113, Remark 4.2(a) line 312): the integration by parts is written out in [BN, (4.6)–(4.7)]; [NSV, Appendix]
  only states that monotonicity "is enough to ensure the desired estimate". Suggest "[BN, (4.6)–(4.7)] (implicit in
  [NSV, Appendix])".
- O4 (Problem 9.1, line 594): "By Theorem 1.3" → "By Theorem 1.3 (at least for κ = 0)".
- O5 (bibliography): [Tsu] add "no. 1, 219–253"; [Bob07] add "paper no. 39".
- O6 (line 100 vs Remark 5.2(b)): add a cross-reference: the two maps of an interior gap are the restrictions of one
  increasing map from a two-sided model (Remark 5.2(b)); that map is concave on (0,c_κ) and convex on (−c_κ,0).
- O7 (Remark 5.2(c)): for κ < 1 the split at z is the unique optimal split (strict concavity of M_κ(·,·;δ) off rays);
  for κ = 1 every split gives the same bound.
- O8 (`code/p7_check.py`, line 9): the docstring calls the grid-checked condition N(y) ≤ δh(y) "condition (7.2) of the
  paper"; in the paper it is (7.1) (`eq:Ncond`). The committed output file does not mention the number.

## Re-review (round 1)

Re-reviewed files: `main.tex` md5 1cb4b446291fb7ff155a27298c0f71fb and `main.pdf` md5 2fae769811e112e16974f1b6c09cbb2c
(15 pp.), both checked. Inputs: `REVISIONS.md`, the updated `STATUS.md`, `AUDIT_paper_2.md`. The audited version is the
file in commit c804da4 (md5 6f24414e…). A word diff against it (read-only `git diff`) changes exactly 24 source lines:
35, 93, 98, 100, 112, 114, 312, 399, 403, 407, 415, 422, 424, 490, 494, 496, 498, 503, 505, 511, 549, 594, 614, 638. Both
versions have 642 lines. Every changed line is listed in `REVISIONS.md`, and no change is unlisted.

**Verdict: PASS.** No required change remains.

### Corollary 7.2 (flagged statement change, ll. 503–511): VALID
Checked step by step:
- *Ω exists and is unique.* λ is absolutely continuous and log-concave on ℝ^{n−1}. So by [BN, Lemma 3.1] (p. 59; stated in
  ℝⁿ for every −∞ ≤ κ ≤ 1/n, here with κ = 0 and dimension n−1) it is concentrated on an open convex set and has there a
  positive density satisfying (3.1), which for κ = 0 is log-concavity. Uniqueness: if an open convex U carries λ with a
  positive density, then supp λ = cl U, so U = int(cl U) = int(supp λ). The definite article "the open convex set" is
  therefore justified.
- *μ̂ = μ⊗λ.* It is concentrated on K×Ω (open, convex) with the positive density eˣq(y), which is log-concave there.
  By the converse half of the same lemma, μ̂ is log-concave. Its supporting convex set is K×Ω, since
  supp μ̂ = (−∞,0]×cl Ω has interior K×Ω. This is new assertion (c), and it is correct.
- *Normalized restriction and push-forward.* μ̂(Ĉ) = μ(C)λ(Ω) = μ(C), and μ̂_Ĉ(X×Y) = μ_C(X)λ(Y), so μ̂_Ĉ = μ_C⊗λ.
  T̂ is defined on (log m,0)×Ω, which has full μ̂_Ĉ-measure, and maps into K×Ω. T̂_#(μ_C⊗λ) = (T_#μ_C)⊗λ = μ̂ (check
  on rectangles).
- *Knothe map for every ordering.* The argument is unchanged. Under both measures x is independent of y, and the y-marginal
  is λ, whatever the shape of Ω. The x-component is T. The y-components are increasing maps from an atomless conditional
  law of λ to itself, hence the identity a.e.
- *Brenier map.* Ψ(x) = ∫_{x₁}^x T on [log m,0] is finite, because T(s) ~ log(m(s−log m)/(1−m)) is integrable at log m.
  Ψ is convex there, since Ψ′ = T is increasing and negative. The extension (+∞ on (−∞,log m), Ψ(0) on (0,∞)) is convex
  as an ℝ∪{+∞}-valued function, because T(0−) = 0 ≤ 0 = Ψ′ on (0,∞). So Φ = Ψ(x) + ½|y|² is convex on ℝⁿ, and
  ∇Φ = (T(x),y) on the open set (log m,0)×ℝ^{n−1}. This set contains (log m,0)×Ω and has full μ̂_Ĉ-measure.
  μ̂_Ĉ is absolutely continuous, so it vanishes on sets of Hausdorff dimension n−1, and McCann's Main Theorem (p. 310)
  gives uniqueness μ̂_Ĉ-a.e.
- *Segments and masses.* For z = (x,y) ∈ (log m,0)×Ω: [z,T̂z] = [T(x),x]×{y} ⊂ K×Ω and Â∩[z,T̂z] = (A∩[T(x),x])×{y}.
  So the estimate follows from Theorem 1.3. Ĉ ⊂ Â, and μ̂(Â) = μ(A) < μ(C)^δ = μ̂(Ĉ)^δ.
- *Instance of (H_T) (l. 421).* Ĉ, Â ⊂ K×Ω are Borel. T̂ is defined off the μ̂_Ĉ-null set {log m}×Ω, as T is in
  Theorem 1.3, and the segment condition holds there.

### (a) Required changes of both reports: all applied correctly and completely
| Item | Line(s) | Check |
|---|---|---|
| A1 R1 = A2 R1 | 422, 424 | `equation*`. Anchors now: (H_T) → AMS.1, (7.1) → equation.7.1, (7.2) → equation.7.2. Duplicate warning gone (see (d)). |
| A1 R2 + A2 R2(a),(b) merged | 35, 93 | Both sentences restricted to κ = 0, and what fails is μ(A) ≥ φ_{0,δ}(μ(C)) (Theorem 1.3; §7.1 states the needed implication). "Log-concavity" in the abstract is consistent with κ = 0. l. 93 cites Problem 9.3 for κ ≠ 0. Correct. |
| A2 R2(c) | 494 | Correct. |
| A1 R3 | 407 | Correct, and more precise than my text. "With a supporting interval" is needed, since point masses are κ-concave for every κ but have no density. For κ = 1, (6.1) gives F, G concave, hence F affine, K bounded, μ uniform; conversely uniform measures satisfy (6.1). For κ = 0 the inclusion follows from (1.2) for intervals sharing an endpoint, and the example shows it is strict. |
| A1 R4 | 100, 415 | Correct (increasing map = monotone rearrangement = Knothe = Brenier in 1D). |
| A1 R5 | 399 | Correct. The reviser's prefix "Apart from the closedness of Ã (Lemma 3.1(b))" is right: that proof uses the defining property of x_j ∈ Ã for arbitrary intervals, and closedness is needed for the gaps. |
| A1 R6 | 498 | Correct (x − x₀ = log(1+(1−m)e^{−y}) → log(2−m) as y ↓ 0). |
| A1 R7 | 35, 98, 112, 399, 415 | Correct and complete. Each statement now matches the proof: ν_κ → μ (left boundary gaps), μ̌ (right boundary gaps), μ_R and μ̌_L (halves of interior gaps). Dropping "to μ" at ll. 35 and 415 is a correct consequence. |
| A2 R3 | 403, 112 | Correct: t(x,β)+(1−t)(y,β) = (tx+(1−t)y,β) and the same for (α,·). The consistency edit at l. 112 is right (Prop. 5.1 uses the tails of μ_R, μ_L, i.e. these intervals for μ, cf. Remark 6.2). |

### (b) Applied optional changes: correct, no other claim added
- A1 O1 first part = A2 O3 (l. 496), A1 O2 (l. 511), A1 O4 (l. 594), A1 O5 (ll. 614, 638), and A1 O8 (rerun on one core:
  byte-identical output; script md5 34141ee7…) are all correct.
- A1 O3 (ll. 114, 312) is correct per the sources.
- A1 O6 (l. 100, "up to reflections"): accurate, since Ť_L(η) = −Φ(−η) for the two-sided map Φ of Remark 5.2(b).
- A2 O2 (l. 549): the remainder bound uses only 0 ≤ s ≤ L. Correct.
- A2 O1, O5: see Corollary 7.2 above.
- A2 O4 (l. 490): correct. Steps 2–6 need only 0 < m ≤ ½ and τ > 0. For m = 0.3, τ = 0.002 the final bound of Step 6
  gives m e^{−τ}(δ+ε_δ) = 0.155157 < 1 − (1−m)^δ = 0.163340 (mpmath).
  - Optional clarification (not required): Step 6 contains two lower bounds. The intermediate one,
    ∫_{B′}e^{−z} ≥ e^{−τ}I with I evaluated numerically (I = 0.599344), would give m e^{−τ}I = 0.179444 > 0.163340.
  - In context (the preceding sentence names m e^{−τ}(δ+ε_δ) as "the lower bound … of the proof"), the sentence is
    correct. Writing "the bound $\int_{B'}e^{-z}\,dz\ge e^{-\tau}(\delta+\eps_\delta)$ of Step 6" would remove the
    ambiguity.

### (c) Declined items: reasons sound
- The κ < 1 add-on of A1 R3, the concavity sentence of A1 O6, and A1 O7 are new claims that are not needed. Declining is
  right.
- A1 O1, second part: the reviser is right, and my suggested sentence was inaccurate. T: μ_Ã → μ is continuous. If a gap
  endpoint a is a limit of points where (H_T) holds, then (H_T) passes to the limit at a. So "(H_T) says nothing about the
  endpoints" is false in general.

### (d) Build, PDF, metadata, writing rule
- Clean three-pass `pdflatex` build of the current `main.tex` in /tmp: each pass exits 0.
  - Pass 1 shows only the usual undefined references; pass 2 shows only "Label(s) may have changed".
  - Pass 3 and the final `main.log` have zero warnings of any kind, no undefined references or citations, and no over- or
    underfull boxes.
  - The duplicate-destination warning appears in no pass.
  - Auxiliary files removed afterwards. The paper directory contains no auxiliary files.
- The committed `main.pdf` is current: it equals my rebuild after removing /CreationDate, /ModDate and /ID (433535 bytes
  each), with identical `pdftotext` output.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 15 pages. The author line on p. 1 is exact.
  The acknowledgment line (l. 606) is unchanged character for character.
- Writing rule (`targets/ROLES.md`): no company, product or e-mail-domain names in `main.tex` (apart from the sanctioned
  acknowledgment line), `STATUS.md`, `REVISIONS.md` or `code/`.

### Notes for the coordinator (not changes to the paper)
- `STATUS.md`, [Tsu] entry, still says "no pages given". The bibliography now gives no. 1, 219–253 (A1 O5).
- `STATUS.md`, Cor. 7.2 row and item 8, still say "needs a blind check by the paper audits". Audit 2 did it (VALID), and the
  revised statement is re-checked here (VALID).
