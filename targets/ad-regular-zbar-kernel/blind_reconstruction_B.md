# Blind reconstruction B — N053, claims S1–S5 (second pass)

Role: blind reconstructor B. Read: `targets/ROLES.md`, `blind_statements_B.md`, `NOTE.md` §§1–3 only, and published sources
(Chousionis–Mattila arXiv:1012.2281 = J. reine angew. Math. 691 (2014) ["CM"]; Chousionis–Urbański arXiv:1309.6242 =
Indiana Univ. Math. J. 64 (2015) 411–431 ["CU"]; Huovinen, Proc. AMS 129 (2001) 3345–3351 ["Hu"]). Not read: `constructor_A.md`,
`constructor_B.md`, `code_A/`, `code_B/`, any audit file, git history. No comparison with the constructors' proofs is
possible, so each claim gets a verdict on my own reconstruction. Scratch code: `code_blind_B/`.

## 0. Verdicts and level reached

| claim | my verdict | what is actually established here |
|---|---|---|
| S1 (sector criterion) | **[proved]** | §2. Cite CM Thm 2.3 + Cotlar, or use the self-contained Prop. 1. The "vertex" hypothesis is never used. |
| S2, rotation-free | **[failed]** (not reconstructed) | Proved when conv(E) has an angle ≤ π/3 (e.g. every triangular hull), Cor. 2.2. Computer-assisted: four-corner set, hexagonal set (§4). In this case the claim is *equivalent* to "some Φ(w) ≠ 0" (Prop. 4.1); I could not prove that in general. |
| S2, finite groups | **[failed]** | Same partial results; Cor. 2.3 covers any IFS whose hull is a polygon with an angle ≤ π/3. **CM Thm 2.3 cannot be cited as stated:** it assumes S_i = translation∘dilation. The needed extension to O(2) linear parts is Prop. 1. |
| S3, any group | **[failed]** (not reconstructed) | For irrational rotations no word has K∘L_w = K, so the CM fixed-point route is **void**. New rigorous criterion (Lemma A, Cor. 5.2) that works without invariant words. Computer-assisted proof that T_K is unbounded for one explicit irrational-rotation IFS (§5.3). |
| S4 | **[failed]** in general | Proved: (a) if the group contains an irrational rotation, S4 for E ⇔ S3 for E, and the C, C̄ components are always excluded (Prop. 6.1). (b) Rotation-free IFS: k_t is unbounded for t ∈ (−∞,−1] ∪ [0,∞), which includes Huovinen's k_{−1} (Prop. 6.2). Open here: k_t for t ∈ (−1,0) (which includes Re K) and mixed kernels for finite groups. S4 does not follow from S3 for finite groups. |
| S5 | **[proved]** | Huovinen's E is not an SSC self-similar set, and no positive-measure subset of it is one (§7). His L² bound holds only on an unspecified subset F (Hu, Cor. 3.8), not on E. There is no conflict with S4: Prop. 6.2 already shows that no rotation-free SSC set can carry a bounded k_{−1}. |

**Level reached: 1, partially.** S1 is proved. S2 for rotation-free IFS is not proved in general. I believe none of S1–S5 is
false. Two caveats concern the cited route rather than the truth of the claims: the CM citation in S2 has a hypothesis
mismatch (fixed by Prop. 1), and the CM route is unavailable for S3.

## 1. Setting and standing facts

E = ⋃ S_j(E) with S_j(z) = r_j L_j z + b_j, L_j ∈ O(2), SSC, Σ r_j = 1. μ = H¹|_E, D = diam E, and A_μ is the upper
AD-regularity constant. Words: S_u = S_{u_1}∘…∘S_{u_n}, r_u, L_u, and the fixed point v_w of S_w. K(z) = z̄/z². The fixed-point
integral is Φ(w) := ∫_{E∖S_w(E)} K(v_w − y) dμ(y). Note that v_w ∈ S_w(E), and by SSC S_w(E) is at positive distance from
E∖S_w(E).

**F1 (standard).** 0 < H¹(E) < ∞ and μ is AD-regular (Hutchinson; Schief; stated in CM §2). For Borel A ⊂ E,
μ(S_u(A)) = r_u μ(A), because H¹ scales under similarities; hence μ|_{S_uE} = r_u (S_u)_*μ. The cylinders {S_uE}_{|u|=n} are
disjoint and cover E, so μ/μ(E) is the image of the Bernoulli measure P with weights (r_j) under the coding map π.
**Cylinder separation** (CM, display after Thm 2.3): there is α_* ∈ (0,1] with dist(S_uE, E∖S_uE) ≥ α_* r_u D for all u.

**F2 (elementary).** E is not contained in a line. If it were, its hull would be a segment I with Σ|S_j I| = |I|; the S_j(I)
would then tile I and adjacent tiles would meet, contradicting SSC. E is also not contained in a union of two lines
ℓ_1 ∪ ℓ_2. Indeed, take x ∈ E∖(ℓ_1∩ℓ_2), say x ∈ ℓ_1∖ℓ_2. A cylinder S_u(E) ∋ x inside B(x, dist(x,ℓ_2)) lies in ℓ_1, so E lies
in the line S_u^{-1}(ℓ_1), contradicting the first statement. Every nonempty relatively open subset of E has positive
μ-measure, since supp μ = E.

**F3 (twisting identity).** For each u define the ℝ-linear isometry Λ_u of ℂ by Λ_u(ζ) = e^{−3iα}ζ if L_u = R_α (rotation)
and Λ_u(ζ) = e^{−3iα}ζ̄ if L_u = R_α∘(conj). Then K(λ L_u ζ) = λ^{−1} Λ_u(K(ζ)) for λ > 0, and u ↦ Λ_u is multiplicative. For
Borel A ⊂ E and x' ∈ ℂ, changing variables y = S_u(y') with F1 gives
  ∫_{S_u(A)} K(S_u x' − y) dμ(y) = Λ_u( ∫_A K(x' − y') dμ(y') ).
Moreover K∘L = K holds iff L ∈ {I, R_{2π/3}, R_{4π/3}}; a reflection never satisfies it.

**F4 (reduction to μ).** Let μ' be AD-regular with supp μ' = E. By the 5r-covering lemma for the doubling measure μ (and
symmetrically for μ'), μ' = gμ with c ≤ g ≤ C. Then T_{μ',ε}f = T_{μ,ε}(fg). Multiplication by g is an isomorphism, so
sup_ε‖T_{μ',ε}‖_{L²(μ')} < ∞ ⇔ sup_ε‖T_{μ,ε}‖_{L²(μ)} < ∞. It therefore suffices to treat μ.

**F5 (Cotlar; cited).** Let μ have linear growth (μ(B(x,r)) ≤ Cr), and let k satisfy |k(z)| ≤ C/|z| and |∇k(z)| ≤ C/|z|².
If the truncations T_{k,ε} are uniformly bounded on L²(μ), then T_*f = sup_ε|T_{k,ε}f| is bounded on L²(μ). References:
Nazarov–Treil–Volberg, IMRN 1998 no. 9, 463–487 (Cotlar inequality on nonhomogeneous spaces); Tolsa, *Analytic capacity,
the Cauchy transform, and non-homogeneous Calderón–Zygmund theory*, Birkhäuser 2014, Ch. 2. For AD-regular μ the classical
homogeneous-space version also applies. K satisfies the hypotheses: |K| = 1/|z| and |∂K| + |∂̄K| = 3/|z|².

## 2. The fixed-point criterion with arbitrary linear parts; S1

**Proposition 1 [proved].** Let w be a word with K∘L_w = K, i.e. L_w ∈ {I, R_{±2π/3}}, and suppose Φ(w) ≠ 0. Then T_*1 = ∞
μ-a.e. Consequently T_K is unbounded on L²(μ') for every AD-regular μ' with supp μ' = E.

For rotation-free IFS this is CM Thm 2.3 (whose conclusion concerns T^*) followed by F5; CU Thm 4.1 gives the a.e. form.
The proof below allows any L_j ∈ O(2) and, more generally, proves the quantitative Lemma A (§5).

*Proof.* Write v = v_w, ρ = r_w, λ = Λ_w; here λ = id. Constants: δ = dist(v, E∖S_wE) ≥ α_*ρD, and
n_0 = 1 + ⌈log(2/α_*)/log(1/r_max)⌉. With this choice ρ^{n_0−1} ≤ α_*/2, uniformly in w.

(i) *Annuli at v.* By F3 with u = w^n and x' = v, using S_w^n v = v and S_w^n(E∖S_wE) = S_{w^n}(E∖S_wE):
∫_{S_w^n(E∖S_wE)} K(v−y)dμ(y) = λ^nΦ(w).

(ii) *Points near v.* Let x ∈ S_w^N(E) with N ≥ M + n_0. For y ∈ S_w^n(E∖S_wE) with n < M we have |y−v| ≥ ρ^nδ and
|x−v| ≤ ρ^N D ≤ ρ^{n+1}D·ρ^{n_0−1} ≤ |y−v|/2. On the segment between the two arguments |ζ| ≥ |y−v|/2, and |∇K| ≤ 3/|ζ|².
Hence
|K(x−y) − K(v−y)| ≤ 12|x−v|/|y−v|² ≤ 12 ρ^{N−2n}D/(α_*ρD)².
Integrate against mass ≤ ρ^nμ(E), sum over n < M, and use E∖S_w^M E = ⊔_{n<M} S_w^n(E∖S_wE):
|∫_{E∖S_w^ME} K(x−y)dμ − Σ_{n<M}λ^nΦ(w)| ≤ C_1 := 12μ(E)/(α_*²D(1−r_max)).
C_1 does not depend on w.

(iii) *Truncation vs cylinder.* Put ε_M = α_*ρ^MD/2. Since x ∈ S_{w^M}(E), F1 gives E∖S_w^ME ⊂ {|x−y| > ε_M} and
S_w^ME ⊂ B(x, ρ^MD). Therefore |T_{ε_M}1(x) − ∫_{E∖S_w^ME}K(x−y)dμ| ≤ A_μρ^MD/ε_M = 2A_μ/α_* =: C_2.

(iv) *Transport.* Let u be any word and x = S_u(x') with x' ∈ S_w^N(E). Because r_uε_0 < α_*r_uD, F1 gives
{y ∈ E: r_uε_M < |x−y| ≤ r_uε_0} ⊂ S_u(E). F3 then gives T_{r_uε_M}1(x) − T_{r_uε_0}1(x) = Λ_u[T_{ε_M}1(x') − T_{ε_0}1(x')],
and Λ_u is an isometry. With (ii)–(iii), for M ≤ N − n_0:
  2T_*1(x) ≥ |Σ_{n<M} λ^nΦ(w)| − 2(C_1+C_2) = M|Φ(w)| − 2(C_1+C_2).

(v) *Full measure.* Let G_N = ⋃_u S_u(S_w^N E) = π{sequences containing the block w^N}. Cut a sequence into consecutive
blocks of length N|w|. These blocks are independent under P, and each equals w^N with probability r_w^N > 0. Hence
P(w^N never occurs) = 0 and μ(E∖G_N) = 0. So T_*1 ≥ ½[(N−n_0)|Φ(w)| − 2(C_1+C_2)] μ-a.e., for every N; that is,
T_*1 = ∞ a.e.

(vi) If sup_ε‖T_ε‖_{L²(μ)} < ∞, F5 gives T_*1 ∈ L²(μ), which is finite a.e., a contradiction. F4 transfers the conclusion
to μ'. ∎

**S1 [proved].** Hypotheses: L_j = I, S_j(v) = v, and E∖S_j(E) ⊂ v + {ρe^{iφ}: φ ∈ [φ_0, φ_0+β]} with β ≤ π/3, not
contained in the two boundary rays. Take y ∈ E∖S_jE and write y − v = ρe^{iφ}. Then
K(v−y) = −e^{−3iφ}/ρ, so Im(e^{3iφ_0}K(v−y)) = sin(3(φ−φ_0))/ρ ≥ 0, because 3(φ−φ_0) ∈ [0, π].
Equality holds only on the boundary rays. The set U of points of E∖S_jE off the rays is relatively open in E (each S_iE is
relatively clopen by SSC) and nonempty, so μ(U) > 0 by F2. Hence Im(e^{3iφ_0}Φ(j)) > 0, and Proposition 1 applies with w = j.

Purely by citation: CM Thm 2.3 hypotheses are a separated set, maps τ_q∘δ_r, a real kernel Ω(y−x)/|y−x| with Ω continuous on
ℂ∖{0} and 0-homogeneous, and a nonzero fixed-point integral. They hold for k(x,y) = Im(e^{3iφ_0}K(x−y)). CM yields T^*_k
unbounded on L²(H¹|_E). If T_K were bounded, then T_{k,ε}f = Im(e^{3iφ_0}T_{K,ε}f) for real f would be uniformly bounded,
and F5 would contradict CM. The vertex-of-conv(E) hypothesis is never used.

**Cor. 2.2 [proved].** If the IFS is rotation-free and P = conv(E) has an interior angle ≤ π/3 at some vertex, then T_K is
unbounded. In particular this holds whenever P is a triangle.
*Proof.* Rotation-free gives support function h(θ) = max_j⟨b_j/(1−r_j), e^{iθ}⟩, so P = conv{v_j} and every vertex is some
v_j. Moreover E∖S_jE ⊂ E ⊂ v_j + (tangent cone of P) and E∖S_jE contains a cylinder, so it is not contained in two
lines (F2). Apply S1. ∎

**Cor. 2.3 [proved].** Allow any L_j ∈ O(2). If conv(E) is a polygon with an interior angle ≤ π/3, then T_K is unbounded.
*Proof.* Let X be the set of vertices. For x ∈ X let j(x) be the unique index with x ∈ S_{j(x)}E, and set
β(x) = S_{j(x)}^{-1}x. Then β(x) ∈ X: if β(x) = (a+b)/2 with a, b ∈ conv E, then x = (S_ja+S_jb)/2 with
S_j(conv E) ⊂ conv E. Write T_x for the closed tangent cone of P at x. S_j(E) ⊂ P gives L_{j(x)}T_{β(x)} ⊂ T_x, so the
angle is non-increasing along β. Since X is finite, the β-orbit of a vertex with angle ≤ π/3 reaches a cycle
y = β^p(y) = S_w^{-1}(y), and θ(y) ≤ π/3. Along the cycle L_w T_y ⊂ T_y, and L_w is orthogonal, so L_wT_y = T_y. A cone of
opening < π is preserved only by I or by the reflection in its bisector, so L_{ww} = I and S_{ww}(y) = y. Now
E∖S_{ww}E ⊂ y + T_y and it contains a cylinder (F2). The S1 computation gives Φ(ww) ≠ 0; apply Proposition 1. ∎

[sketch] For finite groups conv(E) is always a polygon. The sets {g(E)}_{g∈G} form a rotation-free graph-directed IFS,
since gS_j = T_{g,j}∘(gL_j) with T_{g,j}(ζ) = r_jζ + gb_j. For a fixed direction the extremal path is given by a stationary
policy on the finite graph, so it is eventually periodic, and only finitely many extreme points occur.

## 3. Published theorems used, with the hypotheses checked

- **CM Thm 2.3** (arXiv:1012.2281 v-final, §2). Hypotheses: an IFS S_i = τ_{q_i}∘δ_{r_i} (rotation-free in ℂ) whose
  pieces S_i(C) are pairwise disjoint; a real kernel Ω(x^{−1}y)/d(x,y)^s, with Ω continuous and 0-homogeneous (on ℂ∖{0};
  the paper's wording "Ω: G → ℝ continuous" must be read away from 0); and ∫_{C∖C_w}K_Ω(x_w,y)dH^s ≠ 0. Conclusion:
  T^*_{K_Ω} is unbounded on L²(H^s|_C), and ‖T^*1‖_∞ = ∞. Used for S1 and Prop. 6.2, both rotation-free and with real k.
  **Not applicable as stated to IFS with rotations or reflections** (S2 with groups, S3); there Prop. 1 is used.
- **CU Thms 3.5, 3.6, 4.1** (arXiv:1309.6242). Rotation-free, real-analytic Ω: principal values fail a.e., and T^* is
  unbounded on L^∞. Neither statement implies L²-unboundedness. Thm 4.1 is the a.e. form of CM Thm 2.3. Cited only for
  context.
- **Cotlar / maximal theorem** (F5): checked for μ AD-regular and K, k smooth, homogeneous of degree −1.
- **MMV** (Ann. Math. 144 (1996)): if μ is AD-regular and the Cauchy integral is L²(μ)-bounded, then supp μ is uniformly
  rectifiable. Used in Prop. 6.1 together with pure unrectifiability, i.e. Mattila's rigidity theorem for OSC self-similar
  sets not contained in a line (Ann. Acad. Sci. Fenn. 7 (1982); quoted as CU Thm 3.2, whose quoted wording is garbled:
  the intended alternative is "E lies in a line").
- **Livšic theorem** (full shift, Hölder potentials): used only in the [sketch] direction of Prop. 4.1.
- **Huovinen** (PAMS 129 (2001)): Thm 3.1, Cor. 3.8, and the construction facts listed in §7, read from the published
  paper.

## 4. S2 — what I can and cannot prove

**Prop. 4.1 (the CM route is exactly the claim) [⇒ proved, ⇐ sketch].** Let the IFS be rotation-free, and define
f(x) = ∫_{E∖S_{x_1}E} K(x−y)dμ(y) on the shift. Then T_K is bounded on L²(μ) ⇔ Φ(w) = 0 for every w ⇔ f = G − G∘σ with G
Hölder.
(⇒) is Proposition 1. For (⇐): f∘π is Lipschitz in the symbolic metric. By F3 the periodic sums are
Σ_{k<|w|} f(σ^kv_w) = Φ(w). Livšic's theorem (full shift; e.g. Parry–Pollicott, Astérisque 187–188, Ch. 3) then gives G.
Next, Σ_{k<n}f(σ^kx) = ∫_{E∖S_{x|n}E}K(x−y)dμ(y) = G(x) − G(σ^nx), and steps (ii)–(iii) give sup_ε‖T_ε1‖_∞ < ∞. The
kernel is antisymmetric, so the T(1) theorem on the AD-regular space (E, μ) gives L²-boundedness. The (⇐) direction is not
used anywhere else.
Hence S2 for rotation-free IFS is equivalent to the following lemma.

**Missing Lemma N (smallest form).** For every rotation-free SSC IFS with Σr_j = 1, f is not a continuous coboundary.
Equivalent forms: some periodic sum Φ(w) ≠ 0; some σ-invariant measure m has ∫f dm ≠ 0 (periodic-orbit measures are
weak-* dense).

I could prove Lemma N only under the sign condition of §2, i.e. a periodic vertex of angle ≤ π/3. CM (§5, concluding
comments) say that checking their condition "could be technically very complicated", and that "even the simple kernel
z³/|z|⁴" (= K̄) is not trivial. CU prove only failure of principal values and L^∞-unboundedness of T^*. Neither yields
Lemma N.

What I tried, and why it stops:
- Vertex blow-ups. If Φ(j) = 0 at a vertex v_j, then Φ(j^Nu) → T_Kν(S_uv_j) − T_Kν(v_j), where ν is the cone (tangent)
  measure at v_j. So "all Φ = 0" says that ν is K-reflectionless on a dense set. I know no Liouville theorem for
  discretely homogeneous K-reflectionless measures in a sector of opening ∈ (π/3, π). For a quick check I computed the
  two-ray measure at angle π/3. Its logarithmic terms cancel, but the constants differ: Re = −3/2 on one ray and +3/2 on
  the other. So it is not reflectionless.
- Bernoulli measures. F(p) = ∫f dm_p is real-analytic on the simplex, F(r) = 0 by antisymmetry, F(δ_j) = Φ(j), and
  ∂F(r)[q] = Σ_{n≥0}⟨f, h∘σ^n⟩ with h = Σ(q_k/r_k)1_{[k]}. All of these vanish if f is a coboundary, so no sign is forced.
- Half-plane signs. On a supporting half-plane, e^{−3iφ} changes sign; only sectors of opening ≤ π/3 give a sign.

**Computer-assisted cases [numerical, rigorous error bounds].** Run `code_blind_B/phi_fixed.py`. Each cylinder of
E∖S_wE at depth n is replaced by a point mass, with error ≤ Σ μ(C)·3 diam C/(|v−c_C| − diam C)². The table gives
certified nonzero values. The four-corner and hexagon sets are rotation-free with hull angles π/2 and 2π/3, so S1 does not
apply to them; Prop. 1 does.

| set | w | Φ(w) | rigorous error |
|---|---|---|---|
| four-corner, r = 1/4 | (0) | 5.177·10⁻³ (1+i) | ≤ 2.2·10⁻⁴ |
| four-corner | (1,0,2) | −6.80·10⁻² + 6.09·10⁻² i | ≤ 1.0·10⁻³ |
| hexagon, r = 1/6 | (0) | −0.18357 | ≤ 1.3·10⁻⁵ |
| triangle, r = 1/3 (S1 case) | (0) | 0.24554 i (sign as S1 predicts) | ≤ 1.6·10⁻³ |

At the four-corner vertex the value is small (≈ 1% of the Cauchy analogue) but certified.

**Finite groups, reflections allowed.** Words with L_w = I always exist (powers of any word). If L_w is a reflection then
Λ_w² = id, and Lemma A gives (I+Λ_w)Φ(w) = 0. So only the component of Φ(w) along the fixed line of Λ_w matters, and
Φ(ww) = (I+Λ_w)Φ(w). Partial results: Cor. 2.3 and the examples. The general claim is [failed], for the same reason as
Lemma N.

## 5. S3 — irrational rotations

**5.1 The CM route is void.** Suppose all L_j = R_α with α/π irrational. Then L_w = R_{|w|α}, and K∘L_w = K would need
3|w|α ∈ 2πℤ, which never happens. Livšic periodic data are also vacuous: for Λ_w ≠ id a rotation, I − Λ_w is invertible, so
the twisted equation f = G − Λ_{x_1}G∘σ imposes no condition at any single periodic orbit. Any proof of S3 therefore needs
a different mechanism.

**Lemma A [proved].** Suppose T_K is bounded on L²(μ). Then there is M_1 < ∞ such that, for every word w:
|Φ(w)| ≤ M_1|1−λ_w| if Λ_w is multiplication by λ_w, and (I+Λ_w)Φ(w) = 0 if Λ_w is antilinear.
*Proof.* Rerun Proposition 1 with a general Λ_w; the constants C_1, C_2, n_0 are uniform in w. This gives
2T_*1 ≥ |Σ_{n<M}Λ_w^nΦ(w)| − 2(C_1+C_2) on a full-measure set, for every M. By F5, ‖T_*1‖_{L²} ≤ B, so
|Σ_{n<M}Λ_w^nΦ(w)| ≤ M_1' for all M and w. For a rotation λ ≠ 1 this sum equals Φ(1−λ^M)/(1−λ), and
sup_M|1−λ^M| ≥ √2. For an antilinear Λ_w, Λ_w² = id and the sum grows like (M/2)(I+Λ_w)Φ. ∎

**Cor. 5.2 (criterion without invariant words) [proved].** Let L_j = R_α with λ = e^{−3iα} not a root of unity, and let
u be a word with Λ_u = R_{θ_u} (rotation type). Choose N_k → ∞ with λ^{N_k} → Λ_u^{−1} =: ℓ; this is possible because λ^ℕ is
dense. Then Φ(j^{N_k}u) → Θ(u), where
Θ(u) = f(v_j)(ℓ−1)/(λ−1) + ℓ[Σ_{m≥1}λ^{−m}(f(S_j^mp) − f(v_j)) + Σ_{k<|u|}Λ_{u|k}f(σ^kp)],  p = S_u(v_j).
The series converges geometrically because f is Lipschitz on S_jE. Since |1 − Λ_{j^{N_k}u}| → 0, Lemma A forces Θ(u) = 0.
**Hence Θ(u) ≠ 0 implies that T_K is unbounded.** For u = k (one letter) one gets Θ(k) = λ^{−1}Ξ(k), with
Ξ(k) = f(p) − f(v_j) + Σ_{m≥1}λ^{−m}(f(S_j^mp) − f(v_j)).
*Derivation.* Split Φ(j^Nu) = Σ_l Λ_{w|l}f(σ^lv_w) into l < N (twist λ^l, points S_j^{N−l}q_N with q_N = v_{uj^N} → p) and
l ≥ N (twist λ^NΛ_{u|k}). Summing the geometric part gives the formula. I checked it against the exact symbolic sums
(`check_theta_limit.py`); they agree to 10⁻⁶.

**5.3 Computer-assisted instance [numerical, rigorous error bounds].** Take S_i(z) = (1/3)e^{i}z + e^{2πii/3}, i = 0,1,2,
with α = 1 radian. The pieces lie in the disjoint discs B(b_i, 1/2) ⊂ B(0, 3/2), so SSC holds; Σr = 1, and no word is
K-invariant. `theta_irrational.py` gives Ξ(1) = 0.21233 − 0.04236 i with total rigorous error ≤ 5.0·10⁻³ (discretization
plus series tail). Ξ(2) = −0.15810 − 0.03953 i, also certified. **Therefore T_K is unbounded on this irrational-rotation
self-similar set.** Irrational rotations are thus not an obstruction in principle, but I have no general proof.

Evidence only: `twisted_variance.py` (Monte Carlo, 3000 samples) estimates E|S_n|² for the symbolic truncations
S_n = Σ_{k<n}Λ_{x|k}f(σ^kx) = T_{ε≈r^n}1 + O(1). The growth is linear in n: 0.0089n (α = 1), 0.0073n (α = √2),
0.0065n (rotation-free). This is consistent with ‖T_ε1‖²_{L²} ≍ log(1/ε). For constant twist, boundedness of T_K would
amount (sketch) to vanishing of the spectral density of f at frequency 3α; Lemma N's analogue for S3 is its positivity.

## 6. S4

**Prop. 6.1 [proved].** Suppose some word has L_v an irrational rotation, and let k = aK + bK̄ + cC + dC̄. If T_k is
bounded on L²(μ), then so are T_{aK}, T_{bK̄}, T_{cC} and T_{dC̄}.
*Proof.* T_k is bounded on L²(μ|_{S_uE}) with the same norm. Rescaling (F1, degree −1 homogeneity) gives
‖T_{k∘L_u,ε}‖_{L²(μ)} ≤ sup_ε‖T_{k,ε}‖ for all u and ε. The rotations L_{v^n} are dense in SO(2), and for fixed ε the map
θ ↦ T_{k∘R_θ,ε} is norm-continuous (bounded kernel, dominated convergence in L²(μ×μ)). So the bound holds for every R_θ.
Since k(R_θz) = ae^{−3iθ}K + be^{3iθ}K̄ + ce^{−iθ}C + de^{iθ}C̄, we have
T_{aK,ε} = (2π)^{−1}∫e^{3iθ}T_{k∘R_θ,ε}dθ, and similarly for the other three terms. ∎
Consequences. E is purely unrectifiable (F2 and the rigidity theorem of Mattila 1982, as quoted in CU Thm 3.2). By MMV
(Ann. Math. 144, 1996), the Cauchy integral is unbounded on such AD-regular sets, which excludes c ≠ 0 or d ≠ 0. Also
T_{K̄}f = conj(T_K f̄). So under such groups S4 ⇔ S3. For the IFS of §5.3, S4 therefore holds in full.

**Prop. 6.2 [proved].** Suppose the IFS is rotation-free and k(z) = Ω(arg z)/|z| is real and odd, with Ω ≥ 0 (or ≤ 0) on a
closed half-circle {|arg z − ψ| ≤ π/2}. Suppose further that the zero set of Ω there is contained in finitely many
directions. Then T_k is unbounded. In particular this covers every k_t with t ∈ (−∞,−1] ∪ [0,∞),
since k_t = cos θ(cos²θ + t)/r. Huovinen's kernel k_{−1} = −xy²/|z|⁴ is included.
*Proof.* Let v_j be the vertex of P extreme in direction −e^{iψ}; then E ⊂ v_j + {Re(e^{−iψ}ζ) ≥ 0}. The integrand of
Φ_k(j) = −∫_{E∖S_jE} k(y−v_j)dμ(y) has a fixed sign, and it vanishes only on finitely many rays from v_j. E∖S_jE contains a
cylinder, so by the F2 argument it is not contained in finitely many lines. The set where the integrand is nonzero is
relatively open in E and nonempty, so Φ_k(j) ≠ 0. Apply CM Thm 2.3 (k is real, Ω continuous) together with F5. ∎

For t ∈ (−1, 0), which includes t = −3/4 (Re K), no half-plane sign exists, and this is Lemma N again. For finite groups,
frequencies cannot be separated: averaging over a rotation subgroup of order n separates frequencies only mod n, and for
R_{2π/3}, K and K̄ stay coupled. Thus S4 is not a corollary of S3 there, and I do not reconstruct it.

## 7. S5 — Huovinen's set [proved]

Construction (Hu, proof of Thm 3.1). I_0 = {[0,1]}. For odd n, I_n = I_{n−1} ∪ {J + i·diam(J)/m_n}. For even n, each
J ∈ I_{n−1} is replaced by m_n intervals of length |J|/(2m_n), separated by gaps of the same length. E is the Hausdorff
limit of E_n = ⋃I_n, and m_k → ∞ super-exponentially, with m_{k+1} > (16^{k+4}m_0⋯m_k)². Hu records:
λ_{2n} = λ_{2n+1}; d_n = λ_n for even n; dist(x, E_n) ≤ d_n for x ∈ E_{n−1}; dist_H(E, E_n) ≤ 2d_{n+1}; d_{k+1} ≤ d_k/2.
Hu proves that E is compact, AD-regular and purely unrectifiable, with μ = H¹|_E. Principal values exist a.e. on E for
every kernel satisfying (2.1)–(2.4), and K(z) = xy²/|z|⁴ = −k_{−1} is one of them. **L²-boundedness is proved only on some
F ⊂ E with H¹(F) > 0** (Cor. 3.8, via Tolsa PAMS 128 (2000), Thm 2.2). AD-regularity of F is not claimed. The NOTE §2
table should therefore say "p.v. a.e. on an AD-regular set; L²-bounded on a positive-measure subset".

**Lemma U.** An SSC self-similar set (any O(2) parts) is uniformly disconnected. There is c > 0 such that for every x and
every ρ ≤ D there is a relatively clopen A ∋ x with diam A ≤ ρ and dist(A, E∖A) ≥ cρ. Take the cylinder with
r_uD ≤ ρ < r_{u^-}D and use F1; c = α_*r_min.

**Lemma H.** No Borel F ⊂ E with H¹(F) > 0 is uniformly disconnected, and in particular E itself is not.
*Proof for E.* Fix even k, J ∈ I_{k−1} (length λ_{k−1}), and x ∈ E within τ = 2d_k of the midpoint of J. Every z ∈ J has
dist(z, E) ≤ d_k + 2d_{k+1} ≤ τ. Let A ∋ x be relatively clopen with η = dist(A, E∖A) > 2τ. Pick points of J at spacing
s < η − 2τ, together with E-points within τ of each. This chain of E-points has steps < η, so it lies entirely in A.
Hence diam A ≥ λ_{k−1} − 2τ > λ_{k−1}/2 =: ρ, using 4τ = 8λ_k = 4λ_{k−1}/m_k < λ_{k−1} once m_k > 4. So every clopen
A ∋ x with diam A ≤ ρ has
dist(A, E∖A) ≤ 2τ = 4λ_k = (4/m_k)ρ → 0.
*For F.* Let x be a μ-density point of F with μ(B(x,s)∖F) ≤ ημ(B(x,s)) for small s. Suppose F were uniformly
disconnected with constant c_F. Take ρ = λ_{k−1}/8 and the segment J ∈ I_{k−1} within 2d_k of x. For k large, every point of
J ∩ B(x, 2ρ) lies within c_Fρ/3 of F. Otherwise B(x, 3ρ)∖F would contain an E-ball of measure ≥ c_Fρ/(6A_0), which
contradicts density once η < c_F/(18A_0²). The same chain argument then gives diam A ≥ 2ρ − 2d_k − 2c_Fρ/3 > ρ, a
contradiction. ∎

By Lemma U, neither E nor any positive-measure subset of it (in particular F) is an SSC self-similar set; nor is either
bi-Lipschitz equivalent to one. Hu's example therefore does not contradict S4. Independently, Prop. 6.2 shows directly
that k_{−1} is unbounded on every rotation-free SSC set with Σr_j = 1. The failure is visible in the construction itself:
the scale ratios 1/(2m_n) → 0 destroy the gap-at-every-scale property of SSC sets. Hu's mechanism also needs exact flatness
(horizontal segments, K = 0 on ℝ, by (2.3)) and an exact mirror symmetry (2.4) at all small scales, and SSC Cantor sets
with Σr = 1 have neither.

## 8. Files
`code_blind_B/phi_fixed.py`: certified Φ(w) values (§4). `code_blind_B/theta_irrational.py`: certified Ξ(k) (§5.3).
`code_blind_B/check_theta_limit.py`: consistency check of Cor. 5.2; direct physical-coordinate sums lose precision once
3^{−N} < 10⁻¹⁶, the symbolic sums do not. `code_blind_B/twisted_variance.py`: Monte Carlo evidence (§5.3). Runs used ≤ 2
cores at nice 10 and take seconds each. Floating-point rounding is not bounded rigorously; it is negligible, of order
10⁻¹³ relative, against the certified margins.
