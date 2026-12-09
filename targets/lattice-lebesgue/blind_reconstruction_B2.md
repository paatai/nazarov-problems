# Blind reconstruction B2 — target lattice-lebesgue (N223), claims R1–R4

Author: Curated by Paata Ivanisvili. Role: blind reconstructor B2 (third pass).

**Read:** `targets/ROLES.md`, `targets/lattice-lebesgue/blind_statements_B2.md`, `NOTE.md` §§1–3, and the final paper
`paper/lattice-lebesgue/main.tex` (definitions and results only). **Not read:** any `constructor*` file or constructor code, any
audit or blind file of this target, the other files of the paper folder (audit, status, revision notes), git history.
Scratch code and outputs: `code_blind_B2/` (evidence only).

## Verdicts

| Claim | Status | What is proved (constants) |
|---|---|---|
| R1 (ML-B fails for the diamond) | **[proved]**; hence Problem `prob:MLB` as posed is **[refuted]** | Any family of pairs with pieces ≥ c₀ and K-bounded overlap has at most (2⌈log₂(112/c₀²)⌉ − 1 + 8K(1 + 4/c₀))·(⌊log₂N⌋ − 2) members. ML-B fails for every C > 1 (diamond for C ≥ 3/2, octagons for 1 < C < 3/2); for C = 1 it holds for large N (Remark 1.9). |
| R2 (unions of m convex sets) | **[proved]** | c = C₀²/(1728·9^m) (same as stated), N₀ = (500 m√C)^{4·3^{m+1}} (smaller than stated) |
| R3 (rectilinear sets) | **[proved]** | c = 0.00243 (absolute), C(m) = 3 + (m−1)(27 + log₂(m−1)) ≤ the stated 3 + (m−1)(2log₂m + 35.3) |
| R4 (thin frame on one side) | **[proved]** | exactly the stated bound; the hypothesis R ⊂ [−CN, CN]² is not needed |

**Level reached: 2** (all of R1–R4, with constants at least as good as those stated). No claim R1–R4 is false. Two remarks on
the formulation of ML-B (Section 1.1, Remark 1.9): read literally ("for every N") it fails trivially for 2 ≤ N ≤ 7; and for C = 1
its large-N form is true, so the refutation needs C > 1.

Results of the paper used (all with the paper's numbering; I checked their proofs, and Lemma Q and Lemma W numerically):
(mps-sets), Lemma `lem:levels` (Hanson's fibre inequality from a level), Lemma `lem:count`(c), Lemma `lem:coset`, Lemma `lem:free`,
the Fejér/ρ_L facts of §8 (the identity P_L = ρ_L in the proof of Lemma `lem:Q`), Theorem `thm:A0`, Theorem `thm:A`, Lemma
`lem:Q`, Theorem `thm:B`, Lemma `lem:W`, and the two-dimensional case of the proof of Lemma `lem:yudin-step` (re-proved below,
in the superset form needed). From the literature: Minkowski's lattice point theorem, and Blaschke's theorem w ≤ 3r for planar
convex bodies (or the weaker w ≤ 4r from John's theorem, which gives the same final constants).

---

## 0. Conventions

e(t) = exp(2πit); 𝕋 = ℝ/ℤ with Haar probability measure; ‖s‖ = dist(s, ℤ). For f ∈ ℓ¹(ℤ²), F_f(t) = Σ_k f(k)e(k·t) and
‖f‖ = ∫_{𝕋²}|F_f|; ‖R‖ = ‖1_R‖ for finite R. Q_N = {0, …, N−1}². For A ⊂ ℤ² and m ∈ ℤ, A_m = {y : (m, y) ∈ A} (column) and
A^m = {x : (x, m) ∈ A} (row).

β(x) = 8(1 − 8|x|)₊, β̂(ξ) = (sin(πξ/8)/(πξ/8))² ∈ [0, 1], even. ρ_L(s) = Σ_{m∈ℤ} Lβ(L(s + m)): a probability density on 𝕋,
0 ≤ ρ_L ≤ 8L, ρ_L(s) = 0 for ‖s‖ > 1/(8L), with Fourier coefficients β̂(j/L); and (paper, proof of Lemma `lem:Q`)

  (F1) Σ_{j∈ℤ} β̂(j/L) e(js) = ρ_L(s) (absolutely convergent).

For integers a, b ≥ 3: L₁ = 2^a, L₂ = 2^b, S_a = {s : 2^{−a−1} ≤ ‖s‖ < 2^{−a}} (two half-open intervals of length 2^{−a−1}),
D_{a,b} = S_a × S_b, S′_a = {s : (3/8)2^{−a} ≤ ‖s‖ < (9/8)2^{−a}}, E_{a,b}(θ) = θ + S′_a × S′_b, and
w_{a,b}(k) = β̂(k₁/L₁)β̂(k₂/L₂). The **dyadic piece** is

  Π_{a,b}(f; v, θ) = ∫_{θ + D_{a,b}} | Σ_k f(k) w_{a,b}(k − v) e(k·t) | dt   (f ∈ ℓ¹(ℤ²), v ∈ ℤ², θ ∈ 𝕋²),

which is the quantity in Theorem `thm:A` and in condition (i) of ML-B. The weighted density of E ⊂ ℤ² (possibly infinite) is
δ_{a,b}(E, v) = (L₁L₂)^{−1} Σ_{k∈E} w_{a,b}(k − v)². Finally n_N = #{a ∈ ℤ : a ≥ 3, 2^a ≤ N} = ⌊log₂N⌋ − 2 ≥ log₂N − 3 (N ≥ 8).

Elementary facts used repeatedly.

* (F2) (Cauchy–Schwarz and Parseval, as in the proof of Theorem `thm:B`.) If g ∈ ℓ¹(ℤ²) and Ω ⊂ 𝕋² is measurable, then
  ∫_Ω|F_g| ≤ |Ω|^{1/2}‖g‖_{ℓ²}. Hence if |η| ≤ 1_E then ∫_{θ+D_{a,b}}|F_{η w_{a,b}(·−v)}| ≤ δ_{a,b}(E, v)^{1/2} for every θ,
  because |θ + D_{a,b}| = 2^{−a−b} = 1/(L₁L₂).
* (F3) Π_{a,b}(1_R; v, θ) ≤ 16/3 for every finite R: by (F2) and Lemma `lem:W`(a), δ_{a,b}(ℤ², v) = (16/3)².
* (F4) S′_a ⊇ S_a + [−2^{−a−3}, 2^{−a−3}] (a ≥ 2): if 2^{−a−1} ≤ ‖s‖ < 2^{−a} and |y| ≤ 2^{−a−3}, then
  (3/8)2^{−a} ≤ ‖s‖ − |y| ≤ ‖s + y‖ ≤ ‖s‖ + |y| < (9/8)2^{−a}.
* (F5) Lemma `lem:W`: (a) Σ_j β̂(j/L)² = 16L/3; (b) Σ_{|j|≥T} β̂(j/L)² ≤ 28.04(1 + 3/T)L⁴T^{−3} (T ≥ 1);
  (d) Σ_j β̂(j/L)²|j| ≤ 14L² (L ≥ 8). Numerically (d) holds with 8.99L² (`check_lemmas.txt`).

---

## 1. R1: ML-B fails (the diamond, and all doubly Lipschitz sets)

### 1.1 The statement refuted

Problem `prob:MLB` (ML-B), verbatim in substance: *for each C ≥ 1, are there c, K > 0 such that for every N and every R with
Q_N ⊂ R ⊂ [−CN, CN]² there are at least c ln²N pairs (a, b) with 8 ≤ 2^a, 2^b ≤ N and, for each of them, v_{a,b} ∈ ℤ² and
θ_{a,b} ∈ 𝕋² with (i) Π_{a,b}(1_R; v_{a,b}, θ_{a,b}) ≥ c and (ii) Σ_{(a,b)} 1_{E_{a,b}(θ_{a,b})} ≤ K on 𝕋²?*

Quantifiers: c and K are fixed before N and R; one pair of centres per pair (a, b); (ii) is a joint condition on the whole family.

*Literal reading.* For 2 ≤ N ≤ 7 there is no pair with 8 ≤ 2^a ≤ N, while c ln²N > 0; so ML-B as literally written fails for
every C. This is an artefact, and I refute the substantive form:

  (ML-B_∞) for each C ≥ 1 there are c, K > 0 and N₀ such that the conclusion holds for every N ≥ N₀ and every admissible R,

and even its weakest form, with "for every N ≥ N₀" replaced by "for infinitely many N".

**Corollary 1.7 below:** for every C ≥ 3/2, every c > 0 and every K > 0 there is N₁ such that for **every** N ≥ N₁ the diamond
R_N satisfies Q_N ⊂ R_N ⊂ [−CN, CN]² and admits no family as in ML-B. (For 1 < C < 3/2 the same holds for octagons, Remark 1.8.)
So ML-B and ML-B_∞ are false. This does not touch (Q*₂): ‖R_N‖ ≥ a₂ ln²((N − 1)/(64√2)), a₂ = C₀²/12, for N − 1 ≥ 64√2, by the
paper's Corollary `cor:yudin` (R_N is the set of lattice points of a convex set containing a disc of radius (N − 1)/√2).

### 1.2 Doubly Lipschitz sets

**Definition 1.1.** Let Λ ≥ 1. A finite R ⊂ ℤ² is *Λ-doubly Lipschitz* if every column R_{k₁} and every row R^{k₂} is a
(possibly empty) set of consecutive integers, and |R_{k₁} △ R_{k₁′}| ≤ 2Λ|k₁ − k₁′|, |R^{k₂} △ R^{k₂′}| ≤ 2Λ|k₂ − k₂′| for all
integers k₁, k₁′, k₂, k₂′.

**Lemma 1.2 (the diamond).** Let N ≥ 1, c = (N − 1)/2 and R_N = {k ∈ ℤ² : |k₁ − c| + |k₂ − c| ≤ N − 1}. Then
Q_N ⊂ R_N ⊂ [−(N−1)/2, 3(N−1)/2]² ⊂ [−CN, CN]² for every C ≥ 3/2, and R_N is 1-doubly Lipschitz.

*Proof.* If k ∈ Q_N then |k_i − c| ≤ (N−1)/2, so k ∈ R_N. If k ∈ R_N then |k_i − c| ≤ N − 1. The column is
R_{k₁} = {x ∈ ℤ : |x − c| ≤ h(k₁)}, h(k₁) = N − 1 − |k₁ − c|, a set of consecutive integers. Since 2c ∈ ℤ, h(k₁) − h(k₁′) =
|k₁′ − c| − |k₁ − c| is an integer of modulus ≤ |k₁ − k₁′|. Let h ≥ h′ be two such values. If h′ ≥ 0, the symmetric difference
of {|x − c| ≤ h} and {|x − c| ≤ h′} is ℤ ∩ ((c + h′, c + h] ∪ [c − h, c − h′)), two half-open intervals of integer length h − h′,
so it has at most 2(h − h′) points. The values of h lie in ½ℤ (integers if N is odd, half-integers if N is even), so h′ < 0
implies h′ ≤ −1/2; then the smaller set is empty and the larger has at most 2h + 1 ≤ 2(h − h′) points. If both are negative,
both sets are empty. Rows are identical by the symmetry (k₁, k₂) ↦ (k₂, k₁). ∎

(Checked by brute force for N = 7, 8, 31, 64 in `check_lemmas.txt`.)

### 1.3 A large piece pins the frequency box

**Lemma 1.3 (frozen columns).** Let R be Λ-doubly Lipschitz, a, b ≥ 3, v ∈ ℤ², θ ∈ 𝕋², B = R_{v₁}, and
G_B(s) = Σ_{x∈B} β̂((x − v₂)/L₂) e(xs). Then

  Π_{a,b}(1_R; v, θ) ≤ ( ∫_{θ₁+S_a} ρ_{L₁} ) · ( ∫_{θ₂+S_b} |G_B| ) + (28Λ L₁/L₂)^{1/2}.

*Proof.* Write w(k) = w_{a,b}(k − v); w ∈ ℓ¹ since Σ_k w = ρ_{L₁}(0)ρ_{L₂}(0) by (F1). Split 1_R w = 1_{ℤ×B} w + ηw with
η = 1_R − 1_{ℤ×B}, so |η| = 1_E, E = R △ (ℤ × B); both terms lie in ℓ¹. By (F1), summing first over k₁ ∈ ℤ,

  F_{1_{ℤ×B} w}(t) = e(v₁t₁) ρ_{L₁}(t₁) G_B(t₂),

whose modulus integrated over the product box (θ₁ + S_a) × (θ₂ + S_b) is the first term. By (F2) the second part contributes at
most δ_{a,b}(E, v)^{1/2}. For each k₁ the column E_{k₁} = R_{k₁} △ B has at most 2Λ|k₁ − v₁| points, and β̂ ≤ 1, so

  Σ_{k∈E} w(k)² ≤ Σ_{k₁} β̂((k₁ − v₁)/L₁)² · 2Λ|k₁ − v₁| = 2Λ Σ_j β̂(j/L₁)²|j| ≤ 28ΛL₁²

by (F5)(d). Dividing by L₁L₂ gives δ_{a,b}(E, v) ≤ 28ΛL₁/L₂. ∎

**Lemma 1.4 (windowed interval).** Let B be a (possibly empty) set of consecutive integers, L₂ = 2^b ≥ 8 and v₂ ∈ ℤ. Then
|G_B(s)| ≤ 1/(2(‖s‖ − 1/(8L₂))) whenever ‖s‖ > 1/(8L₂). Consequently, if θ₂ ∈ 𝕋 and d := inf_{s∈θ₂+S_b}‖s‖ ≥ 2^{−b−2}, then
∫_{θ₂+S_b}|G_B| ≤ 2^{−b}/d.

*Proof.* Let D_B(y) = Σ_{x∈B} e(xy). Expanding and using that the Fourier coefficients of ρ_{L₂} are β̂(j/L₂) (β̂ even),
G_B(s) = ∫_𝕋 D_B(s − u) e(v₂u) ρ_{L₂}(u) du. As ρ_{L₂} ≥ 0 has integral 1 and vanishes for ‖u‖ > 1/(8L₂),
|G_B(s)| ≤ sup_{‖u‖≤1/(8L₂)} |D_B(s − u)|. For B = {α, …, α + ℓ − 1} and y ∉ ℤ, |D_B(y)| = |sin πℓy|/|sin πy| ≤ 1/(2‖y‖), and
‖s − u‖ ≥ ‖s‖ − 1/(8L₂) > 0. For the second claim, every s ∈ θ₂ + S_b has ‖s‖ ≥ d ≥ 2/(8L₂), so ‖s‖ − 1/(8L₂) ≥ ‖s‖/2 ≥ d/2
and |G_B(s)| ≤ 1/d; and |θ₂ + S_b| = 2^{−b}. ∎

(Numerical check of the first bound on 60 000 random instances: maximal ratio 0.984, `check_lemmas.txt`.)

**Lemma 1.5 (pinning).** Let R be Λ-doubly Lipschitz, 0 < c₀ ≤ 16/3, A = ⌈log₂(112Λ/c₀²)⌉, and let 3 ≤ a ≤ b − A,
v ∈ ℤ², θ ∈ 𝕋² with Π_{a,b}(1_R; v, θ) ≥ c₀. Then

 (α) θ₁ + S_a contains a point x with ‖x‖ ≤ 2^{−a−3};
 (β) d := inf_{s∈θ₂+S_b}‖s‖ ≤ 2^{1−b}/c₀;
 (γ) E_{a,b}(θ) ⊇ I × J, where I is one of [0, 2^{−b−3}], [−2^{−b−3}, 0] (as subsets of 𝕋) and J is an interval of length
   2^{−b−1} contained in Y_b := {t ∈ 𝕋 : ‖t‖ ≤ (2/c₀ + 1/2)2^{−b}}.

The same holds with the roles of the coordinates exchanged when 3 ≤ b ≤ a − A (rows instead of columns).

*Proof.* Since 2^{a−b} ≤ 2^{−A} ≤ c₀²/(112Λ), the error term in Lemma 1.3 is at most (28Λc₀²/(112Λ))^{1/2} = c₀/2. Hence
(∫_{θ₁+S_a}ρ_{L₁})(∫_{θ₂+S_b}|G_B|) ≥ c₀/2. The first factor is at most 1, so ∫_{θ₂+S_b}|G_B| ≥ c₀/2; and the first factor is
positive, so θ₁ + S_a meets the support {‖t‖ ≤ 1/(8L₁) = 2^{−a−3}} of ρ_{L₁}: this is (α). If d ≥ 2^{−b−2}, Lemma 1.4 gives
c₀/2 ≤ 2^{−b}/d, i.e. d ≤ 2^{1−b}/c₀; if d < 2^{−b−2}, then d < 2^{1−b}/c₀ because c₀ ≤ 16/3 < 8. This is (β).

(γ): Let x = θ₁ + s with s ∈ S_a be as in (α). By (F4), θ₁ + S′_a ⊇ x + [−2^{−a−3}, 2^{−a−3}]. Representing x by
x̃ ∈ (−1/2, 1/2], |x̃| ≤ 2^{−a−3}, this interval contains [0, 2^{−a−3}] if x̃ ≥ 0 and [−2^{−a−3}, 0] if x̃ < 0; as a ≤ b, it
contains I = [0, 2^{−b−3}] or [−2^{−b−3}, 0]. Next, s ↦ ‖θ₂ + s‖ attains its infimum d over the closure of S_b at some s₁; let J
be the component of θ₂ + S_b (a half-open interval of length 2^{−b−1}) whose closure contains θ₂ + s₁. Every point of J is within
2^{−b−1} of θ₂ + s₁, hence J ⊂ Y_b by (β); and J ⊂ θ₂ + S_b ⊂ θ₂ + S′_b. So E_{a,b}(θ) = (θ₁ + S′_a) × (θ₂ + S′_b) ⊇ I × J.
The exchanged case is the same proof applied with rows: B′ = R^{v₂}, model B′ × ℤ, and Lemma 1.3 with the coordinates swapped
(the definition of Λ-doubly Lipschitz and of the pieces are symmetric under (k₁, k₂) ↦ (k₂, k₁), which maps D_{a,b}, S′_a × S′_b
and w_{a,b} to D_{b,a}, S′_b × S′_a and w_{b,a}). ∎

### 1.4 Counting under bounded overlap

**Theorem 1.6 (R1, general form).** Let R be Λ-doubly Lipschitz, N ≥ 8, 0 < c₀ ≤ 16/3, K ≥ 1 and A = ⌈log₂(112Λ/c₀²)⌉.
Let P be a set of pairs (a, b) with a, b ≥ 3 and 2^a, 2^b ≤ N, and for (a, b) ∈ P let v_{a,b} ∈ ℤ², θ_{a,b} ∈ 𝕋² satisfy
Π_{a,b}(1_R; v_{a,b}, θ_{a,b}) ≥ c₀ and Σ_{(a,b)∈P} 1_{E_{a,b}(θ_{a,b})} ≤ K on 𝕋². Then

  |P| ≤ ( 2A − 1 + 8K(1 + 4/c₀) ) · n_N ≤ ( 2log₂(112Λ/c₀²) + 1 + 8K + 32K/c₀ ) · log₂N.

(If c₀ > 16/3, P = ∅ by (F3).)

*Proof.* Split P = P₀ ∪ P₁ ∪ P₂ with P₀ = {|a − b| < A}, P₁ = {a ≤ b − A}, P₂ = {b ≤ a − A}. For each of the n_N values of a
there are at most 2A − 1 values of b with |a − b| < A, so |P₀| ≤ (2A − 1)n_N.

Fix b and let 𝒜_b = {a : (a, b) ∈ P₁}. Put Ω_b = [−2^{−b−3}, 2^{−b−3}] × Y_b ⊂ 𝕋²; its measure is at most
2^{−b−2}·(4/c₀ + 1)2^{−b}. For a ∈ 𝒜_b, Lemma 1.5(γ) gives E_{a,b}(θ_{a,b}) ∩ Ω_b ⊇ I_a × J_a, a set of measure
2^{−b−3}·2^{−b−1} = 2^{−2b−4}. Integrating Σ_{a∈𝒜_b} 1_{E_{a,b}} ≤ K over Ω_b,

  |𝒜_b| · 2^{−2b−4} ≤ K (4/c₀ + 1) 2^{−2b−2},  i.e.  |𝒜_b| ≤ 4K(1 + 4/c₀).

Summing over the n_N values of b gives |P₁| ≤ 4K(1 + 4/c₀)n_N, and |P₂| ≤ 4K(1 + 4/c₀)n_N in the same way (fix a, use the
exchanged form of Lemma 1.5). Finally 2A − 1 ≤ 2log₂(112Λ/c₀²) + 1 and n_N ≤ log₂N. ∎

The proof bounds the number of *family members* with |a − b| ≥ A, not only of distinct pairs; it uses neither v_{a,b} nor any
property of R beyond Definition 1.1.

**Corollary 1.7 (ML-B is false).** Let C ≥ 3/2, c > 0 and K > 0, and let R_N be the diamond of Lemma 1.2. Put c₀ = min{c, 16/3},
K′ = max{K, 1} and Γ = 2log₂(112/c₀²) + 1 + 8K′ + 32K′/c₀. If N ≥ 8 and log₂N > Γ/(c ln²2), then Q_N ⊂ R_N ⊂ [−CN, CN]²,
and every family of pairs (a, b) with 8 ≤ 2^a, 2^b ≤ N and centres satisfying (i) and (ii) of ML-B has at most Γ log₂N <
c(ln²2)log₂²N = c ln²N members. Hence, for this C, no c, K satisfy the conclusion of ML-B for any such N; so ML-B, ML-B_∞ and
the "infinitely many N" form are all false.

*Proof.* (i) with constant c implies Π ≥ c₀ if c ≤ 16/3; if c > 16/3, (i) never holds by (F3) and the family is empty. Overlap
at most K implies overlap at most K′. Apply Lemma 1.2 and Theorem 1.6 with Λ = 1. ∎

### 1.5 Remarks on R1

**Remark 1.8 (every C > 1).** For 1 < C < 3/2 take λ = 2(C − 1) ∈ (0, 1), c = (N − 1)/2, H = (1 + λ)(N − 1)/2 and the octagon
R = {k : |k₁ − c| + λ|k₂ − c| ≤ H, λ|k₁ − c| + |k₂ − c| ≤ H}. For k ∈ Q_N both left sides are at most (1 + λ)(N−1)/2 = H, so
Q_N ⊂ R; and |k_i − c| ≤ H gives R ⊂ [−λ(N−1)/2, (1 + λ/2)(N−1)]² ⊂ [−CN, CN]². Columns are {x : |x − c| ≤ h(k₁)} with
h(k₁) = min{(H − |k₁ − c|)/λ, H − λ|k₁ − c|}, a (1/λ)-Lipschitz function; the count in the proof of Lemma 1.2 without the
integrality of h − h′ gives |R_{k₁} △ R_{k₁′}| ≤ 2|h(k₁) − h(k₁′)| + 2 ≤ 2(1 + 1/λ)|k₁ − k₁′| for k₁ ≠ k₁′; rows likewise. So R is
(1 + 1/λ)-doubly Lipschitz and Theorem 1.6 refutes ML-B for this C as in Corollary 1.7.

**Remark 1.9 (C = 1: ML-B_∞ holds).** If Q_N ⊂ R ⊂ [−N, N]², let v = (N − 1, N − 1) and S = S(v, (−1, −1)) =
{k₁ ≤ N − 1, k₂ ≤ N − 1}. A point k ∈ S with |k − v| < N has k₁ > −1 and k₂ > −1, so k ∈ Q_N ⊂ R; and a point of R ∖ S has
k₁ = N or k₂ = N. Hence (R △ S) ∩ B(v, N) lies on two lines, and the proof of the paper's Corollary `cor:B2` (m = 2, r = N) gives
δ_{a,b}(R △ S, v) < 7.2·10^{−5} for all pairs with 3·10⁵ ≤ 2^a, 2^b ≤ 3.4·10^{−3}N. At these pairs, with θ = 0 (overlap ≤ 4 by
Theorem `thm:A`), the proof of Theorem `thm:B` gives Π_{a,b}(1_R; v, 0) ≥ τ₀ − δ^{1/2} > 0.0089. Their number is
(log₂N − O(1))², which exceeds c ln²N for c = 0.0089 and N ≥ N₀. So the dichotomy is exactly C = 1 versus C > 1: for C = 1 there
is no room for slowly varying boundary on the top and right sides.

**Remark 1.10 (condition (ii) is what matters).** Without (ii), (i) is satisfiable at almost every pair: for v = (⌊c⌋, ⌊c⌋) the
centre of R_N and θ = (−(3/4)2^{−a}, −(3/4)2^{−b}), the box θ + D_{a,b} contains [−2^{−a−2}, 2^{−a−2}) × [−2^{−b−2}, 2^{−b−2}),
hence the support of ρ_{L₁} ⊗ ρ_{L₂}; writing 1_R w = w − 1_{ℤ²∖R}w and using (F1), (F2),
Π ≥ 1 − δ_{a,b}(ℤ² ∖ R_N, v)^{1/2}. Since |v − (c, c)|₁ ≤ 1, ℤ² ∖ R_N ⊂ {|k₁ − v₁| > T} ∪ {|k₂ − v₂| > T} with T = (N − 2)/2,
so by (F5)(a),(b) δ ≤ (16/3)·28.04(1 + 3/T)[(L₁/T)³ + (L₂/T)³]; for N ≥ 1000 and 2^a, 2^b ≤ N/100 this is below 2.5·10^{−3},
so Π ≥ 0.95. All these boxes contain the origin, so (ii) fails badly. Numerically the maximal piece is ≈ 0.94–1.25 at every pair, attained at exactly these θ (Section 5).

**Remark 1.11 (what is not covered).** ML-B allows one pair of centres per pair (a, b). A variant with several centres per pair
(still K-overlapping) would equally imply (Q*₂) through Theorem `thm:A0`. Theorem 1.6 bounds the members with |a − b| ≥ A in that
variant too, but not the members with |a − b| < A; I do not claim the variant is false. The order log N in Theorem 1.6 is not
shown to be attained; numerically the diagonal pairs at θ = 0 have pieces ≈ 0.3 (Section 5), consistent with order log N.

---

## 2. R2: (Q*₂) for unions of m convex sets

**Lemma 2.1 (thin convex sets lie on few lattice lines).** Let K ⊂ ℝ² be convex with diameter at most D, and suppose that K
contains no closed disc of radius ρ′ > 0. Then ℤ² ∩ K lies on at most 4√(ρ′D) + 1 parallel lattice lines
{x : ξ·x = h} (ξ ∈ ℤ² primitive, h ∈ ℤ).

*Proof.* If int K = ∅, then K, hence K̄, lies in a line ℓ; the lattice points of ℓ lie on one lattice line. Let int K ≠ ∅. Then
int K̄ = int K (convexity). If K̄ ⊇ B̄(x, r) with r > ρ′, then B(x, r) ⊂ int K̄ = int K, so B̄(x, ρ′) ⊂ K, which is excluded.
So the inradius r of the convex body K̄ is at most ρ′. By John's theorem there is an ellipse E with E ⊂ K̄ ⊂ x₀ + 2(E − x₀); if
e is the minor semi-axis of E, then K̄ contains a disc of radius e, so e ≤ ρ′, and the minimal width w of K̄ is at most
width(2E) = 4e ≤ 4ρ′. (Blaschke's theorem w ≤ 3r gives 3ρ′; the weaker bound suffices.) Let u be a unit vector with
max_{K̄}u·x − min_{K̄}u·x = w > 0. The rectangle {λu + μu^⊥ : |λ| ≤ (D/w)^{1/2}, |μ| ≤ (w/D)^{1/2}} is compact, convex,
symmetric and of area 4, so by Minkowski's theorem it contains some ξ ∈ ℤ² ∖ {0}. For x, y ∈ K̄,
|ξ·(x − y)| ≤ |λ||u·(x − y)| + |μ||u^⊥·(x − y)| ≤ (D/w)^{1/2}w + (w/D)^{1/2}D = 2(wD)^{1/2}. Dividing ξ by the gcd of its
coordinates keeps this bound and makes ξ primitive. Hence ξ·k, k ∈ ℤ² ∩ K, takes integer values in an interval of length at most
2(wD)^{1/2} ≤ 4(ρ′D)^{1/2}, so at most 4(ρ′D)^{1/2} + 1 values h. ∎

**Lemma 2.2 (Yudin's step in the plane, superset fibres).** Let K ⊂ ℝ² be bounded and convex with B̄(x₀, ρ) ⊂ K, ρ ≥ 64,
and u = inf_K x₁. Let A ⊂ ℤ² be finite with k₁ ≥ u for every k ∈ A, and A_m ⊇ ℤ ∩ K_m for every integer m < x_{0,1}. Then
‖A‖ ≥ (5C₀²/32) ln²(ρ/4) ≥ (C₀²/12) ln²(ρ/64).

*Proof.* (This is the paper's proof of Lemma `lem:yudin-step` for n = 2; the only change is that fibres may be supersets, which
is harmless because one-dimensional fibres are bounded below through their cardinality.) Pick w ∈ K with w₁ < u + 1/2 and put
D′ = x_{0,1} − w₁. As x₀ − ρe₁ ∈ K, u ≤ x_{0,1} − ρ, so D′ > ρ − 1/2 ≥ ρ/2, and D′ > 63.

*Sections.* For 0 ≤ s ≤ D′ and θ = s/D′, the points (1 − θ)w + θz, z ∈ {x_{0,1}} × [x_{0,2} − ρ, x_{0,2} + ρ] ⊂ K, lie in K,
have first coordinate w₁ + s, and fill a closed segment of length 2ρs/D′.

*Levels.* A_m = ∅ for integers m < u; with m₀ = ⌈u⌉ Lemma `lem:levels` gives ‖A‖ ≥ C₀ Σ_{i≥0}‖A_{m₀+i}‖/(i + 1). For
m = m₀ + i put s = m − w₁; since w₁ − 1/2 < u ≤ m₀ < u + 1 ≤ w₁ + 1, s ∈ (i − 1/2, i + 1). If 1 ≤ i ≤ D′ − 1, then s < D′, so
m < x_{0,1}, A_m ⊇ ℤ ∩ K_m, and K_m contains a closed segment of length 2ρs/D′ ≥ ρi/D′ = 2r_i, r_i := ρi/(2D′). A closed segment
of length 2r_i ≥ 2 contains at least ⌊2r_i⌋ ≥ r_i integers, so by (mps-sets) ‖A_m‖ ≥ C₀ ln(1 + r_i) ≥ C₀ ln r_i when r_i ≥ 1.

*Summation.* Let i₀ = ⌈2D′/ρ⌉ ≥ 1 (so r_i ≥ 1 for i ≥ i₀) and I = ⌊D′⌋ − 1. As ρ ≥ 64 and D′ > 63,
i₀ + 1 ≤ 2D′/ρ + 2 ≤ D′/32 + 2 ≤ D′ − 2 ≤ I. With g(t) = ln(ρt/(2D′)), nonnegative and nondecreasing on [i₀, ∞), Lemma
`lem:count`(c) gives

  ‖A‖ ≥ C₀² Σ_{i=i₀+1}^{I} g(i)/(i + 1) ≥ (C₀²/3)∫_{i₀}^{I} g(t)dt/t = (C₀²/6)[ln²(ρI/(2D′)) − ln²(ρi₀/(2D′))].

Here 1 ≤ ρi₀/(2D′) < 1 + ρ/(2D′) < 2, and ρI/(2D′) ≥ ρ(D′ − 2)/(2D′) ≥ ρ/4 ≥ 16, so ln²2 ≤ ln²(ρ/4)/16 and
‖A‖ ≥ (C₀²/6)(15/16)ln²(ρ/4) = (5C₀²/32)ln²(ρ/4). ∎

**Theorem 2.3 (R2).** Let m ≥ 1, C ≥ 1, N ≥ N₀ := (500 m√C)^{4·3^{m+1}}, and let K₁, …, K_m ⊂ [−CN, CN]² be convex with
Q_N ⊂ R := ℤ² ∩ (K₁ ∪ ⋯ ∪ K_m). Then ‖R‖ ≥ C₀² ln²N / (1728 · 9^m).

*Proof.* Put D = 2√2 CN (a bound for the diameter of each K_j), β = 3^{−(m+1)} and ρ_k = N^{1 − 3^{k−1}β} for
k = 1, …, m + 2; thus ρ₁ > ρ₂ > ⋯ > ρ_{m+2} = 1.

*Step 1 (a gap in fatness).* Let P_j(k) be the statement "K_j contains a closed disc of radius ρ_k". As ρ_k decreases in k,
P_j(k) implies P_j(k + 1). Call k ∈ {1, …, m + 1} bad for j if P_j(k + 1) holds and P_j(k) fails; each j has at most one bad k.
There are m sets and m + 1 values of k, so some k* is bad for no j. Let F = {j : P_j(k*)} and T = {j : not P_j(k* + 1)}. If
j ∉ F, then P_j(k*) fails, so P_j(k* + 1) fails (k* is not bad for j); hence F ∪ T = {1, …, m}.

*Step 2 (thin sets on few lines).* For j ∈ T, Lemma 2.1 with ρ′ = ρ_{k*+1} ≥ 1 shows that ℤ² ∩ K_j lies on at most X + 1 lattice
lines, X = 4(ρ_{k*+1}D)^{1/2}. So ℤ² ∩ ⋃_{j∈T}K_j lies on p ≤ m(X + 1) lines. Put q = p + 1 ≤ m(X + 2). Since D ≥ 2√2N₀, X ≥ 100,
so q ≤ 1.02mX ≤ 6.87 m√C (Nρ_{k*+1})^{1/2} (as 4.08·(2√2)^{1/2} < 6.87).

*Step 3 (some set is fat).* A lattice line meets Q_N in at most N points, so Q_N does not lie on fewer than N lattice lines. As
ρ_{k*+1} ≤ ρ₂ = N^{1−3β}, p < q ≤ 6.87 m√C N^{1−3β/2} < N, because N^{3β/2} ≥ N₀^{3β/2} = (500m√C)^6. So Q_N ⊄ ⋃_{j∈T}K_j;
since Q_N ⊂ ⋃_j K_j and F ∪ T = {1, …, m}, F ≠ ∅.

*Step 4 (coset).* By Lemma `lem:free` (q > p) there is a ∈ ℤ² such that a + qℤ² meets none of the p lines. Then every point of
R ∩ (a + qℤ²) lies in some K_j with j ∈ F, so R ∩ (a + qℤ²) = ℤ² ∩ (a + qℤ²) ∩ ⋃_{j∈F}K_j. By Lemma `lem:coset`,
‖R‖ ≥ ‖R ∩ (a + qℤ²)‖ = ‖A‖ with A = {k′ ∈ ℤ² : a + qk′ ∈ R} = ℤ² ∩ ⋃_{j∈F}K′_j, K′_j = q^{−1}(K_j − a). Each K′_j is bounded
and convex, and for j ∈ F it contains a closed disc of radius ρ* := ρ_{k*}/q.

*Step 5 (an extreme set).* Choose j* ∈ F minimizing inf_{K′_j}x₁ and put K = K′_{j*}, u = inf_K x₁. Every k ∈ A lies in some
K′_j, j ∈ F, so k₁ ≥ u; and A_m ⊇ ℤ ∩ K_m for every m because K ⊂ ⋃_{j∈F}K′_j. By Lemma 2.2 (ρ* ≥ 64 is checked in Step 6),
‖R‖ ≥ ‖A‖ ≥ (C₀²/12)ln²(ρ*/64).

*Step 6 (arithmetic).* 64q ≤ 440 m√C (Nρ_{k*+1})^{1/2} ≤ 500 m√C (Nρ_{k*+1})^{1/2}, and

  ρ_{k*}/(Nρ_{k*+1})^{1/2} = N^{(1 − 3^{k*−1}β) − 1/2 − (1 − 3^{k*}β)/2} = N^{3^{k*−1}β/2} ≥ N^{β/2}.

So ρ*/64 ≥ N^{β/2}/(500m√C). As N ≥ (500m√C)^{4/β}, ln(500m√C) ≤ (β/4)ln N, hence ln(ρ*/64) ≥ (β/4)ln N > 0 (so ρ* ≥ 64)
and ‖R‖ ≥ (C₀²/12)(β/4)²ln²N = C₀²ln²N/(192·9^{m+1}) = C₀²ln²N/(1728·9^m). ∎

*Remarks.* (a) The constant is exactly the stated one, and N₀ = (500m√C)^{4·3^{m+1}} ≤ (1344m√C)^{4·3^{m+1}}, so the statement of
R2 follows. (b) Only one lattice direction (e₁) is used, after the coset restriction; a thin set preceding the fat ones in that
direction is exactly what the coset removes, and the scale gap of Step 1 is what makes the coset cheap relative to the fat sets.
(c) The loss 9^{−m} comes from the pigeonhole over m + 1 scales; I did not try to improve it.

---

## 3. R3: (Q*₂) for rectilinear sets, with an absolute constant

**Definition 3.1.** For a finite X ⊂ ℤ + ½ and integers x, x′ write x ∼_X x′ if no element of X lies between x and x′. The
classes (X-cells) are sets of consecutive integers; if |X| = p ≥ 1 there are p + 1 of them and the two extreme ones are unbounded.
A finite R ⊂ ℤ² is *rectilinear with at most m cuts per axis* if there are X, Y ⊂ ℤ + ½ with |X|, |Y| ≤ m such that k ∈ R,
k₁ ∼_X k′₁ and k₂ ∼_Y k′₂ imply k′ ∈ R. Equivalently, R is a union of products of an X-cell and a Y-cell; since R is finite, only
bounded cells occur, so R ≠ ∅ forces |X|, |Y| ≥ 2 and m ≥ 2.

**Theorem 3.2 (R3).** Let N ≥ 8, m ≥ 2, and let R be rectilinear with at most m cuts per axis and Q_N ⊂ R (no containment in a
box is assumed). Put b_m = (m − 1)(27 + log₂(m − 1)). Then

  ‖R‖ ≥ 0.00243 (n_N − b_m)₊² ≥ 0.00243 (log₂N − C(m))₊²,  C(m) = 3 + (m − 1)(27 + log₂(m − 1)).

As 27 + log₂(m − 1) < 2log₂m + 35.3 and 0.00243 > 0.00218, this contains the statement of R3. For N ≥ 2^{2C(m)} it gives
‖R‖ ≥ 0.00243(log₂N)²/4 ≥ 0.00126 ln²N.

*Proof.* Let M = 2⁸ and ε = 2^{−18}/(m − 1). Write X = {x₁ < ⋯ < x_p} (p ≤ m) and g_i = x_{i+1} − x_i ∈ ℤ_{≥1}, 1 ≤ i < p.

*Step 1 (good scales).* Call a (with a ≥ 3, 2^a ≤ N) *X-good* if every gap satisfies g_i ≤ ε2^a or g_i ≥ M2^a. A gap g spoils a
only if log₂(g/M) < a < log₂(g/ε), an open interval of length log₂(M/ε) = 26 + log₂(m − 1), which contains at most
27 + log₂(m − 1) integers. So all but at most (p − 1)(27 + log₂(m − 1)) ≤ b_m of the n_N admissible a are X-good. Define Y-good b
in the same way; all but at most b_m of the n_N admissible b are Y-good.

*Step 2 (a clean convex corner at every good pair).* Fix an X-good a and a Y-good b; L₁ = 2^a, L₂ = 2^b. We find v ∈ ℤ² with
δ_{a,b}(R △ S(v, (1, 1)), v) ≤ 5.86·10^{−5}, where S(v, (1, 1)) = {k₁ ≥ v₁, k₂ ≥ v₂}.

(2a) *Clusters.* Group X into maximal runs x_s < ⋯ < x_t of consecutive cuts with all gaps inside the run at most εL₁ (the
X-clusters 𝒞₁, …, 𝒞_P, P ≥ 1, from left to right). The gap between consecutive clusters is not ≤ εL₁, hence (a is X-good) it is
≥ ML₁. The strip of 𝒞_i = {x_s, …, x_t} is Σ_i = ℤ ∩ (x_s, x_t); it has x_t − x_s ≤ (p − 1)εL₁ ≤ 2^{−18}L₁ points. The
*effective intervals* are Ĩ₀ = ℤ ∩ (−∞, min 𝒞₁), Ĩ_i = ℤ ∩ (max 𝒞_i, min 𝒞_{i+1}) for 1 ≤ i < P, and Ĩ_P = ℤ ∩ (max 𝒞_P, ∞);
for 1 ≤ i < P, Ĩ_i has exactly min 𝒞_{i+1} − max 𝒞_i ≥ ML₁ points (an open interval between two half-integers at integer distance
g contains exactly g integers). ℤ is the disjoint union Ĩ₀ ⊔ Σ₁ ⊔ Ĩ₁ ⊔ ⋯ ⊔ Σ_P ⊔ Ĩ_P. Do the same for Y at scale L₂: clusters
𝒟_j, strips Σ′_j (at most 2^{−18}L₂ points), effective intervals J̃₀, …, J̃_Q, the bounded ones with ≥ ML₂ points.

(2b) *Effective cells.* No cut lies inside Ĩ_i or J̃_j, so Ĩ_i × J̃_j lies in a product of an X-cell and a Y-cell, and 1_R is
constant on it, with value χ_{ij} ∈ {0, 1}. If i ∈ {0, P} or j ∈ {0, Q}, that product of cells is unbounded, so χ_{ij} = 0
(R is finite).

(2c) *Some effective cell lies in R.* The strips Σ₁, …, Σ_P together contain at most (p − 1)εL₁ ≤ 2^{−18}N < N integers, so some
k₁ ∈ {0, …, N − 1} lies in some Ĩ_i; likewise some k₂ ∈ {0, …, N − 1} lies in some J̃_j. As (k₁, k₂) ∈ Q_N ⊂ R, χ_{ij} = 1.

(2d) *The corner.* Among the (i, j) with χ_{ij} = 1 choose one with j minimal and then i minimal: (i*, j*). By (2b),
1 ≤ i* ≤ P − 1 and 1 ≤ j* ≤ Q − 1, and by minimality χ_{i*−1, j*} = χ_{i*−1, j*−1} = χ_{i*, j*−1} = 0. Let v₁ = min Ĩ_{i*},
v₂ = min J̃_{j*} and S = S(v, (1, 1)).

(2e) *Where R and S differ.* Let k ∈ ℤ² with k₁ ∈ Ĩ_{i*−1} ∪ Ĩ_{i*} and k₂ ∈ J̃_{j*−1} ∪ J̃_{j*}. By (2d), k ∈ R iff
k₁ ∈ Ĩ_{i*} and k₂ ∈ J̃_{j*}, iff k₁ ≥ v₁ and k₂ ≥ v₂ (the strip Σ_{i*} and Ĩ_{i*−1} lie to the left of v₁), iff k ∈ S. Every other
k has k₁ ∈ Σ_{i*}, or k₂ ∈ Σ′_{j*}, or k₁ outside Ĩ_{i*−1} ∪ Σ_{i*} ∪ Ĩ_{i*}, or k₂ outside J̃_{j*−1} ∪ Σ′_{j*} ∪ J̃_{j*}. In the third
case |k₁ − v₁| ≥ ML₁: to the right, k₁ ≥ v₁ + |Ĩ_{i*}| ≥ v₁ + ML₁; to the left, Ĩ_{i*−1} is either unbounded (i* = 1) or has at
least ML₁ points, all lying in [k₁ + 1, v₁ − 1]. Likewise in the fourth case |k₂ − v₂| ≥ ML₂. Hence

  R △ S ⊂ (Σ_{i*} × ℤ) ∪ (ℤ × Σ′_{j*}) ∪ {|k₁ − v₁| ≥ ML₁} ∪ {|k₂ − v₂| ≥ ML₂}.

(2f) *Weighted density.* δ is monotone and subadditive. Using β̂ ≤ 1 and (F5)(a),
δ_{a,b}(Σ_{i*} × ℤ, v) ≤ |Σ_{i*}|·(16/3)L₂/(L₁L₂) ≤ (16/3)2^{−18}, and the same for ℤ × Σ′_{j*}. Using (F5)(b) with T = ML₁,
δ_{a,b}({|k₁ − v₁| ≥ ML₁}, v) ≤ 28.04(1 + 3/(ML₁))L₁⁴(ML₁)^{−3}·(16/3)L₂/(L₁L₂) ≤ 149.8·2^{−24}, and the same for the last set.
In total δ_{a,b}(R △ S, v) ≤ (32/3)2^{−18} + 299.6·2^{−24} < 4.07·10^{−5} + 1.79·10^{−5} < 5.86·10^{−5}.

*Step 3 (Theorem `thm:B`).* Let 𝒢 be the set of pairs (a, b) with a X-good and b Y-good, with the centres of Step 2 and
S_{a,b} = S(v_{a,b}, (1, 1)). Theorem `thm:B` gives ‖R‖ ≥ (1/4)Σ_{(a,b)∈𝒢}[τ₀ − δ_{a,b}^{1/2}]₊ ≥ (1/4)(0.0174 − 0.00766)|𝒢| >
0.00243|𝒢|, and |𝒢| ≥ (n_N − b_m)₊². Finally n_N ≥ log₂N − 3. ∎

*Remarks.* (a) Only the corner of Step 2 is used; it is a convex corner of the "coarse-grained" picture of R at the scales
(L₁, L₂), which exists at every pair of good scales by the extremal choice (2d). Close cuts are merged into thin strips, far cuts
are pushed into the window tails. (b) The count of bad scales, (m − 1)·O(log m), is the only place where m enters; c is the
constant of Theorem `thm:B`.

---

## 4. R4: a thin frame on one side

**Theorem 4.1 (R4).** Let N ≥ 1, w ∈ ℝ, and let R ⊂ ℤ² be finite with Q_N ⊂ R and R ∩ {k₁ < −w} = ∅. Then w ≥ 0 and

  ‖R‖ ≥ C₀² ln(N + 1) ln((N + w + 1)/(w + 1)).

*Proof.* (0, 0) ∈ R forces 0 ≥ −w. The columns R_m vanish for integers m < −w, so Lemma `lem:levels` with μ = −w and
m₀ = ⌈−w⌉ = −W, W = ⌊w⌋, gives ‖R‖ ≥ C₀ Σ_{i≥0}‖R_{−W+i}‖/(i + 1). For 0 ≤ k₁ ≤ N − 1 (that is, i = W + k₁) the column
R_{k₁} contains {0, …, N − 1}, so ‖R_{k₁}‖ ≥ C₀ ln(1 + |R_{k₁}|) ≥ C₀ ln(N + 1) by (mps-sets). Dropping the other terms,

  ‖R‖ ≥ C₀² ln(N + 1) Σ_{j=W+1}^{W+N} 1/j ≥ C₀² ln(N + 1) ln((W + N + 1)/(W + 1)) ≥ C₀² ln(N + 1) ln((w + N + 1)/(w + 1)),

using Σ_{j=W+1}^{W+N}1/j ≥ ∫_{W+1}^{W+N+1}dt/t, W ≤ w, and that t ↦ (t + N + 1)/(t + 1) decreases on [0, ∞). ∎

*Remarks.* The hypothesis R ⊂ [−CN, CN]² is not needed. If w ≤ N^{1−η} then ‖R‖ ≥ C₀² ln(N + 1)(η ln N − ln 2). By the
reflections k ↦ (N − 1 − k₁, k₂) and the swap of coordinates (which preserve ‖·‖ and Q_N), the same holds for a thin frame on
any one of the four sides.

---

## 5. Numerics (evidence only; nothing above depends on them)

All scripts are in `code_blind_B2/` and were run with `nice -n 10 timeout 600` on at most 2 cores:

    python3 check_lemmas.py > check_lemmas.txt
    python3 diamond_pieces.py 64 2048 > diamond_pieces_N64.txt
    python3 diamond_pieces.py 256 4096 3,3 3,4 3,5 3,6 3,7 3,8 4,8 5,8 8,3 > diamond_pieces_N256.txt
    python3 norms_examples.py > norms_examples.txt

**Lemmas used (`check_lemmas.txt`).** Lemma `lem:W`(a) holds to relative accuracy 10^{−7}; the tail bound (b) holds with T = ML
for L ∈ {8, 64, 512}, M ∈ {1, 4, 32, 256}, with room factor 1.6–11; Σβ̂(j/L)²|j| ≈ 8.99L² (≤ 14L² is all that Lemma 1.3 needs).
Lemma `lem:Q`: ∫_{S_L}|g_L| ≈ 0.222 for L = 8 … 4096 (the paper proves ≥ 0.1321). The bound of Lemma 1.4 holds on 60 000 random
instances (largest ratio 0.984). The diamond columns satisfy Lemma 1.2 for N = 7, 8, 31, 64, and (F4) holds for a = 3, …, 8.

**Dyadic pieces of the diamond (`diamond_pieces_N*.txt`).** For R_N (c = (N − 1)/2), seven centres v (the centre, the two corners
(0, 0) and (0, N − 1) of Q_N on the boundary, the left and bottom vertices, a point three steps inside an edge, a point outside),
and every θ on the M × M grid, the script computes Π_{a,b}(1_R; v, θ) by FFT. P0 is the largest piece at θ = 0, Pmax the largest
piece overall, and Pout the largest piece over θ outside the exceptional set of Lemma 1.5 (for a < b: θ₁ + S_a meets
[−2^{−a−3}, 2^{−a−3}] and dist(θ₂ + S_b, ℤ) ≤ 2^{1−b}/c₀, for c₀ = 0.02 and 0.05, which gave identical values). For N = 256, a = 3:

| b | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| P0 | 0.336 | 0.100 | 0.029 | 0.014 | 0.007 | 0.004 |
| Pmax | 1.19 | 1.08 | 1.07 | 1.24 | 1.25 | 0.94 |
| Pout | — | 0.220 | 0.150 | 0.074 | 0.043 | 0.023 |

Also (4, 8): P0 = 0.008, Pout = 0.046; (5, 8): P0 = 0.016, Pout = 0.087; (8, 3) agrees with (3, 8) by symmetry. For N = 64 the
diagonal pairs have P0 ≈ 0.31–0.40, and Pout for |a − b| = 1, 2, 3 is 0.22–0.26, 0.18–0.19 and 0.09. Reading: (1) the key
inequality of Lemma 1.3 (piece ≤ frozen-column model + δ^{1/2}) holds at every grid point and centre, with margin 0.05–1.3;
(2) off the exceptional set, pieces roughly halve for each unit of |a − b|, faster than the proven (L₁/L₂)^{1/2}; (3) large pieces
(≈ 1) exist at every pair, at θ ≈ (∓(3/4)2^{−a}, ∓(3/4)2^{−b}), so only the overlap condition (ii) defeats them (Remark 1.10).

**Norms (`norms_examples.txt`, FFT on an 8× oversampled grid).**
* R4: Q_N plus a random half-density frame in [−w, −1] × [−N/2, 3N/2): ‖R‖/(ln(N + 1)ln((N + w + 1)/(w + 1))) ranges over
  0.33–43 for N = 32 … 256 and 0 ≤ w ≤ N, far above C₀² ≈ 1.1·10^{−3}; the ratio is smallest at w = 0, where R = Q_N.
* R3: Q_N plus random unions of grid cells with 6 cuts per axis: ‖R‖/ln²N between 0.63 and 0.97.
* R2: Q_N plus one or three random thin needles (width 0.8, length N/2–2N): ‖R‖/ln²N between 0.46 and 0.72.

These ratios are of the size of ‖Q_N‖/ln²N; the proven constants are much smaller and the proven thresholds much larger than these
N, so the computations only show consistency.

---

## 6. Assessment

* **R1 [proved]; ML-B as posed [refuted].** The precise statement proved: for every Λ-doubly Lipschitz R (in particular the
  diamond, Λ = 1), every c₀ > 0 and K ≥ 1, any family of pairs (a, b) with 8 ≤ 2^a, 2^b ≤ N carrying centres (v_{a,b}, θ_{a,b})
  with pieces ≥ c₀ and overlap ≤ K has at most (2⌈log₂(112Λ/c₀²)⌉ − 1 + 8K(1 + 4/c₀))(⌊log₂N⌋ − 2) members (Theorem 1.6). Hence
  for every C ≥ 3/2 (diamond) and every 1 < C < 3/2 (octagons, Remark 1.8), for all c, K > 0, the conclusion of ML-B fails for
  every large N. This refutes ML-B in each reading of "for every N" (Section 1.1). The diamond itself satisfies (Q*₂): Theorem 1.6
  says nothing about ‖R_N‖, and R_N is covered by R2 with m = 1. Two points about the formulation: literally, ML-B already fails at
  N ≤ 7 (no admissible pairs), which is presumably not intended; and for C = 1 the large-N form holds (Remark 1.9), so "ML-B fails"
  should be read as "fails for every C > 1".
* **R2 [proved]** with c = C₀²/(1728·9^m), the stated constant, and N₀ = (500m√C)^{4·3^{m+1}}, smaller than the stated threshold.
* **R3 [proved]** with c = 0.00243 and C(m) = 3 + (m − 1)(27 + log₂(m − 1)), both at least as good as the stated 0.00218 and
  3 + (m − 1)(2log₂m + 35.3); no containment in [−CN, CN]² is needed.
* **R4 [proved]** exactly as stated; the hypothesis R ⊂ [−CN, CN]² is not needed.

**Level reached: 2.** I believe none of R1–R4 is false. The constructor's proofs are forbidden reading, so I could not compare
arguments; the agreement is in the statements and the form of the constants only. Points an auditor may want to check in any
write-up: (a) which quantifier form of ML-B is refuted (Section 1.1, Corollary 1.7); (b) that R1 refutes ML-B with one centre per
pair, and that the variant with several centres per pair is not refuted for |a − b| < A (Remark 1.11); (c) in R2, superset fibres
are needed in the Yudin step, because the coset-restricted set contains the other fat sets as well (Lemma 2.2).
