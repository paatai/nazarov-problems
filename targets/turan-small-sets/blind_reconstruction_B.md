# Blind reconstruction B (second pass) — target turan-small-sets, problem N234, Problem Q

Role: blind reconstructor B. Read: `targets/ROLES.md`, `targets/turan-small-sets/blind_statements_B.md`,
`paper/turan-small-sets/main.tex` (whole file), `NOTE.md` §§1–3. **Not read**: `constructor_A.md`, `constructor_B.md`, `code_A/`,
`code_B/`, any audit file, any earlier blind file, their git history. All proofs below are my own; the cited tools are used only
within their exact hypotheses as stated in `main.tex`. Scratch code and outputs: `code_blind_B/` (numerics are evidence only).

## Verdict summary

| claim | status | remark |
|---|---|---|
| R1 (Lemma G) | **[proved]** | Exact computation: failure probability ≤ 1/101, so the probability is ≥ 100/101 > 0.98; sharp when a ⊥ b. |
| R2 (Theorem VW) | **[proved]**, arbitrary frequency sets | Polynomial approximation of each h_j with relative error, then a Gaussian combination (R1) and the paper's Lemma W. C_V absolute. |
| R3 (Theorem P) | **[proved]** as stated | Constant √2·e^{1/4} ≈ 1.82 in place of √8; D_1 = 128πC_V(s+Λ+1) with any admissible C_V ≥ 1. |
| R4 (Corollary Q-prog) | **[proved]** | Includes the paper's open configuration s ≍ m ≍ √n for every D > 0 (so the whole window s/x ≪ D ≪ e^{Cs} is covered). |
| R5 (Theorem G) | **[proved]** as stated | Constant 1.50 in place of 2.6. |
| R5 (Corollary G) | **[proved] with a scope restriction** | Proved (a) on classes that include the hypothesis γ ≥ γ_1(s,w), and (b) for every γ > 0 under "strongly comparable" gaps plus density (this covers the paper's configuration with arbitrary cluster centres). **Not established** for the literal class "Λ(P) ≤ κ″(n−1)γ, every γ > 0" with s+w unbounded: there Theorem A does not cover γ < γ_1. Not refuted either. |

**Level reached: Level 2** (R1–R4 in full, R2 for arbitrary frequency sets; R5 with the scope caveat on Corollary G, §5.3).
I believe no claim is false. The only overstatement risk is reading Corollary G as covering every γ > 0 under the weak spread
hypothesis Λ(P) ≤ κ″(n−1)γ.

---

## 0. Conventions and the tools used

‖·‖ is the Euclidean norm on ℂ^m; for a vector function h = (h_j)_{j<m}, ‖h(t)‖² = Σ_j |h_j(t)|², and h′ = (h_j′)_j.
I = [0,1]. Problem Q, 𝓔_n, n(P), Λ(P) are as in `main.tex` §1.1. In particular, **Problem Q holds on a class 𝒦 of pairs (P,E)** if
there are x_0 ∈ (0,1], B: (0,x_0) → [0,∞) with B(0+) = 0, and ε_n ≥ 0 with ε_n = o(n), independent of P and E, such that
sup_{I∖E}|P| ≥ e^{−B(|E|)n−ε_n} sup_I|P| for every pair in 𝒦 with 0 < |E| < x_0 and **every n with P ∈ 𝓔_n** (so every n ≥ n(P)).
When I prove a bound with n = n(P) and with ε_n nondecreasing in n, it holds for all n ≥ n(P) as well.

Tools from `main.tex`, used exactly as stated there:
- **Lemma NT** (Turán–Nazarov): sup_J|P| ≤ (A_N|J|/|F|)^{n−1} sup_F|P| for P ∈ 𝓔_n, F ⊂ J measurable, |F| > 0.
- **Theorem A**: n ≥ 2, P ∈ 𝓔_n with spread Λ, |E| ≤ x, u = max{√x, (Λx/(n−1))^{1/3}} ≤ 1/2 ⇒ sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P|.
- **Lemma F** (factorisation) with parts (i)–(v), applied at a centre a via p(a+·). Part (iii) holds for complex z with |Re z| ≤ W′ < W:
  its proof uses only |z − z_j| ≥ |Re z_j| − |Re z|.
- **Lemma W**: Q ≢ 0 a polynomial of degree N, K > 0 ⇒ {s ∈ ℝ: |Q′(s)| ≥ K|Q(s)|} is a union of at most N compact intervals and has
  measure ≤ C_W N/K, where C_W = 2π(1+C_H) is absolute.
- **Lemma PP**: T = 2π/D, W = [a, a+T], h_j ∈ C¹(W), P = Σ_j e^{ijDt}h_j ⇒ |∫_W|P|² − ∫_W‖h‖²| ≤ 2T∫_W‖h′‖‖h‖.
- **Lemma hilbert** (b), (c): for ω_1 < … < ω_k with gaps ≥ γ, |Σ_{g≠l} u_g v̄_l/(ω_g−ω_l)| ≤ (3π/(2γ))‖u‖‖v‖, and
  |∫_a^{a+T}|Σ_g b_g e^{iω_g t}|² dt − T‖b‖²| ≤ (3π/γ)‖b‖².

Elementary facts used repeatedly:
- **(Count)** The periods W_i = [iT, (i+1)T] are consecutive closed intervals of length T, so an interval of length ℓ meets at most
  ℓ/T + 2 of them: it meets W_i iff α/T − 1 ≤ i ≤ β/T.
- **(Grönwall)** If ‖h′‖ ≤ K‖h‖ on an interval W of length T, then φ = ‖h‖² satisfies |φ′| = |2 Re⟨h′,h⟩| ≤ 2Kφ. Hence
  φ(t_2) ≤ e^{2K|t_2−t_1|}φ(t_1) for t_1, t_2 ∈ W. So either h ≡ 0 on W, or ‖h‖ > 0 on W and max_W‖h‖ ≤ e^{KT}min_W‖h‖.
  An exponential sum that vanishes on an interval vanishes identically, so for h ≢ 0 the first case is impossible.

---

## 1. R1 (Lemma G) — [proved], with the sharp constant 100/101

**Claim.** u = (u_j)_{j<m} i.i.d. standard complex Gaussians, X = Σ a_j ū_j, Y = Σ b_j ū_j, ‖b‖ ≥ K‖a‖ with K > 0. Then
P(|Y| ≥ (K/10)|X|) ≥ 100/101 > 0.98.

*Proof.* If a = 0, then X = 0 and the event is certain. Let a ≠ 0. Then ‖b‖ ≥ K‖a‖ > 0. Put â = a/‖a‖, b̂ = b/‖b‖,
X′ = X/‖a‖ and Y′ = Y/‖b‖. Since (K/10)|X| = (K‖a‖/10)|X′| ≤ (‖b‖/10)|X′|,
{|Y| < (K/10)|X|} ⊂ {|Y′| < c|X′|} with c = 1/10.

Let v = ū. Circular symmetry gives u_j ≐ ū_j, so v is again a vector of i.i.d. standard complex Gaussians, and X′ = Σ â_j v_j,
Y′ = Σ b̂_j v_j. Choose orthonormal e_1 = â and e_2 (in the Hermitian inner product) with b̂ = αe_1 + βe_2, |α|²+|β|² = 1.
G_i = Σ_j e_{i,j} v_j satisfy E G_1Ḡ_2 = (e_1,e_2) = 0, E|G_i|² = 1 and E G_1G_2 = 0. So (G_1,G_2) is a circular complex Gaussian
vector with identity covariance, i.e. G_1, G_2 are i.i.d. standard complex Gaussians, and X′ = G_1, Y′ = αG_1 + βG_2.

If β = 0, then |Y′| = |G_1| and P(|G_1| < c|G_1|) = P(G_1 = 0) = 0. Let β ≠ 0. Then
|Y′|² − c²|X′|² = G*MG with the Hermitian matrix M = [[|α|²−c², ᾱβ],[αβ̄, |β|²]], tr M = 1 − c², det M = −c²|β|² < 0.
So M has eigenvalues λ > 0 > −μ with λ − μ = 1 − c² and λμ = c²|β|². Diagonalising M = U diag(λ,−μ) U*, the vector G̃ = U*G is again
standard, and G*MG = λ|G̃_1|² − μ|G̃_2|², where |G̃_1|², |G̃_2|² are i.i.d. Exp(1). For independent E_1, E_2 ~ Exp(1),
P(λE_1 < μE_2) = ∫_0^∞ e^{−y}(1 − e^{−μy/λ})dy = μ/(λ+μ). With λ = μ + 1 − c² this equals μ/(2μ + 1 − c²), which is increasing
in μ. The positive root μ of μ(μ+1−c²) = c²|β|² is increasing in |β|² ≤ 1, and for |β| = 1 it equals c². Hence
P(|Y′| < c|X′|) ≤ c²/(1+c²) = 1/101, so P(|Y| ≥ (K/10)|X|) ≥ 100/101. ∎

*Sharpness.* For a ⊥ b with ‖b‖ = K‖a‖ the failure probability is exactly 1/101.
`code_blind_B/r1_gauss.py`: the exact formula on a grid of |r| = |(â,b̂)| has maximum 1/101 at r = 0; Monte Carlo with
2·10⁶ samples agrees to 4 digits.

---

## 2. R2 (Theorem VW, vector Lemma W) — [proved] for arbitrary frequency sets

**Claim.** h = (h_0, …, h_{m−1}) ≢ 0, each h_j ∈ 𝓔_s with all frequencies in [0,Λ] (no relation between the frequency sets).
For K > 0 and 0 < θ ≤ 1/4 let T = θ/K, W_i = [iT, (i+1)T] for 0 ≤ i < ⌊1/T⌋, and call W_i irregular if ‖h′(τ)‖ > K‖h(τ)‖
for some τ ∈ W_i. Then #{irregular W_i} ≤ C_V(s+Λ+1)/θ with C_V absolute.

The proof has three steps. First, a vector of **polynomials** satisfies the claim, by a Gaussian combination (R1) and Lemma W
(Lemma VP). Second, each h_j is, on I, a polynomial of degree O(s+Λ+1) up to a **pointwise relative** error in value and
derivative (Lemma AP). Third, an irregular point of h is an irregular point (with K/2) of the approximating polynomial vector.

### 2.1 Lemma VP (vector polynomials)

**Lemma VP.** Let q = (q_j)_{j<m} ≢ 0 be a vector of complex polynomials of degree ≤ d, L > 0, and let τ_1, …, τ_r be points
in distinct cells W_{i_1}, …, W_{i_r} of a partition into closed intervals of length T (as above), with ‖q′(τ_k)‖ ≥ L‖q(τ_k)‖
for each k. Then r ≤ (101/100)(10C_W d/(LT) + 2d).

*Proof.* Let u be a standard complex Gaussian vector in ℂ^m and f_u = Σ_j ū_j q_j, a polynomial of degree ≤ d. Pick t_0 with
q(t_0) ≠ 0. Then f_u(t_0) is a nondegenerate complex Gaussian, so f_u ≢ 0 almost surely. Apply R1 at τ_k with a = q(τ_k),
b = q′(τ_k) (so X = f_u(τ_k), Y = f_u′(τ_k)) and the constant L: P(τ_k ∈ Z_u) ≥ 100/101, where
Z_u = {t ∈ ℝ: |f_u′(t)| ≥ (L/10)|f_u(t)|}. Summing over k, E_u #{k: τ_k ∈ Z_u} ≥ (100/101) r. For every u with f_u ≢ 0,
Lemma W (with the constant L/10) shows that Z_u is a union of at most deg f_u ≤ d compact intervals of total length
≤ 10C_W d/L. By (Count) these intervals meet at most 10C_W d/(LT) + 2d cells, and τ_k ∈ Z_u forces W_{i_k} ∩ Z_u ≠ ∅.
So #{k: τ_k ∈ Z_u} ≤ 10C_W d/(LT) + 2d almost surely. ∎

### 2.2 Lemma AP (relative polynomial approximation)

Constants (depending only on s, Λ):
N_0 = s − 1 + 2Λ/π, Σ_* = (s−1)/4 + Λ/π, K_1 = 6.72(s−1) + 5.56Λ, a_* = 1.5K_1/ln 2, D = ⌈2a_*⌉ + 12, d = D + ⌊N_0⌋.
Note d ≤ 4.3281K_1 + 13 + N_0 ≤ 30.09(s−1) + 24.7Λ + 13 ≤ 31(s+Λ+1).

**Lemma AP.** Let f ∈ 𝓔_s have all frequencies in [0,Λ]. There is a polynomial f̃ of degree ≤ d such that on I
(P1) |f − f̃| ≤ ε|f|, and (P2) |f′ − f̃′| ≤ ε|f′| + ε(K_1+1)|f|, with ε = 1/10.

*Proof.* If f ≡ 0 take f̃ = 0. Otherwise let μ ∈ [0,Λ] be the smallest active frequency and f_0 = e^{−iμt}f. Then f_0 has
smallest active frequency 0, n′ = n(f) ≤ s active frequencies and spread Λ′ ≤ Λ. If n′ = 1, put Q = 1 and g(z) = f(1/2+z);
then g′/g ≡ iμ, |g′/g| ≤ Λ ≤ K_1. If n′ ≥ 2 (so s ≥ 2), apply Lemma F to p(z) = f_0(1/2+z) with m_F = s − 1 ≥ n′ − 1 and W = 2:
f_0(1/2+z) = Ce^{βz}Q(z)R(z), and put g(z) = e^{iμ(1/2+z)}Ce^{βz}R(z), so f(1/2+z) = g(z)Q(z). By Lemma F:
- (i): deg Q ≤ s − 1 + 2Λ′/π ≤ N_0.
- (ii): Σ_2 ≤ (s−1)/4 + Λ′/π ≤ Σ_*.
- (iii) with W′ = 1, for complex |z| ≤ 1 (so |Re z| ≤ 1): |R′/R(z)| ≤ 2|z|Σ_2 ≤ 2Σ_* = 0.5(s−1) + 0.637Λ.
- (iv): |Re β| ≤ (π(s−1+N_0)Σ_*)^{1/2}. Here π(s−1+N_0)Σ_* = (π/2)(s−1+Λ/π)(s−1+4Λ/π) ≤ (π/2)(s−1+4Λ/π)², so
  |Re β| ≤ 1.2534(s−1) + 1.5958Λ.
- (v) with η = 1 < W: |Im β| ≤ Λ + (π/2)(2(s−1)+N_0) + Σ_* = (3π/2 + 1/4)(s−1) + (2+1/π)Λ ≤ 4.9625(s−1) + 2.3184Λ.

g is analytic and zero-free on the strip |Re z| ≤ 2 (R has no zeros there), and on |z| ≤ 1
|g′/g| = |iμ + β + R′/R| ≤ Λ + |Re β| + |Im β| + 2Σ_* ≤ 6.716(s−1) + 5.551Λ ≤ K_1.

On the disc |z| < 2 write g(z) = g(0)e^{ψ(z)} with ψ analytic and ψ(0) = 0. Since ψ′ = g′/g, we get |ψ(z)| ≤ K_1|z| for |z| ≤ 1.
Expand e^{ψ(z)} = Σ_{k≥0} a_k z^k. Cauchy's estimate on |z| = 1 gives |a_k| ≤ max_{|z|=1}|e^{ψ}| ≤ e^{K_1}.
Let T_D = Σ_{k≤D} a_k z^k. For real |z| ≤ 1/2:
|e^ψ − T_D| ≤ e^{K_1}Σ_{k>D}2^{−k} = e^{K_1}2^{−D},
|(e^ψ − T_D)′| ≤ e^{K_1}Σ_{k>D}k2^{1−k} = 2(D+2)e^{K_1}2^{−D},
|e^{ψ(z)}| ≥ e^{−K_1|z|} ≥ e^{−K_1/2}.
So the relative errors are at most e^{1.5K_1}2^{−D} = 2^{a_*−D} and 2(D+2)2^{a_*−D}. Since D ≥ 2a_* + 12, we have
D − a_* ≥ D/2 + 6. Hence 2^{a_*−D} ≤ 2^{−6} < ε, and 2(D+2)2^{a_*−D} ≤ (D+2)2^{−D/2}/32 ≤ 2.13/32 < ε, using
max_{y≥0}(y+2)2^{−y/2} < 2.13.

Put f̃(1/2+z) = g(0)T_D(z)Q(z), a polynomial in t = 1/2 + z of degree ≤ D + ⌊N_0⌋ = d. For t ∈ I (real |z| ≤ 1/2):
(P1): f − f̃ = g(0)(e^ψ − T_D)Q, so |f − f̃| ≤ ε|g(0)e^ψ Q| = ε|f|.
(P2): f′ − f̃′ = g(0)[(e^ψ − T_D)′Q + (e^ψ − T_D)Q′]. The first term is ≤ ε|f|. The second is ≤ ε|gQ′|, and
gQ′ = f′ − (g′/g)f gives |gQ′| ≤ |f′| + K_1|f|. Adding: |f′ − f̃′| ≤ ε|f′| + ε(K_1+1)|f|. ∎

### 2.3 Proof of R2

If T > 1 there are no periods. Let T ≤ 1.

*Case K < K_1 + 1.* The number of periods is ⌊1/T⌋ ≤ K/θ < (K_1+1)/θ ≤ 7(s+Λ+1)/θ.

*Case K ≥ K_1 + 1.* Let h̃ = (h̃_j) with h̃_j the polynomial of Lemma AP for h_j. Componentwise (P1), (P2) and Minkowski's
inequality give, on I,
‖h − h̃‖ ≤ ε‖h‖ and ‖h′ − h̃′‖ ≤ ε‖h′‖ + ε(K_1+1)‖h‖.
In particular h̃ ≢ 0, since h ≢ 0 on I and ‖h‖ ≤ ‖h̃‖/(1−ε). Let τ ∈ I with ‖h′(τ)‖ > K‖h(τ)‖. If h(τ) = 0, then h̃(τ) = 0 and
trivially ‖h̃′(τ)‖ ≥ (K/2)‖h̃(τ)‖. Otherwise
‖h̃′(τ)‖ ≥ (1−ε)‖h′(τ)‖ − εK‖h(τ)‖ > (1−2ε)K‖h(τ)‖ ≥ ((1−2ε)/(1+ε))K‖h̃(τ)‖ ≥ (K/2)‖h̃(τ)‖,
since (0.8/1.1) > 1/2. For each irregular W_i choose such a τ_i ∈ W_i. Lemma VP with q = h̃, L = K/2 and degree ≤ d gives
#irregular ≤ (101/100)(20C_W d/(KT) + 2d) = (101/100)(20C_W/θ + 2)d ≤ (101/100)(20C_W + 1/2)d/θ, since 2 ≤ 1/(2θ).

With d ≤ 31(s+Λ+1), both cases give #irregular ≤ C_V(s+Λ+1)/θ with
**C_V = 31·1.01·(20C_W + 1/2)**, an absolute constant (it exceeds 7 because C_W ≥ 2π). C_V does not depend on m, K or θ. ∎

### 2.4 The Level-1 case (common frequency set): a shorter proof

If ∪_j freq(h_j) has at most s elements, then f_u = Σ ū_j h_j ∈ 𝓔_s with frequencies in [0,Λ], and Lemma AP is not needed.
Corollary K, applied to e^{−iλ_1t}f_u at centre 1/2, gives f_u = GQ on I with deg Q ≤ s−1+Λ/π and
|G′/G| ≤ K_0′ := 13.6(s−1) + 4.81Λ. For K ≥ 20K_0′, |f_u′(τ)| ≥ (K/10)|f_u(τ)| implies |Q′(τ)| ≥ (K/20)|Q(τ)|. Lemma W and
(Count) then give, exactly as in Lemma VP, #irregular ≤ (101/100)(20C_W/θ + 2)(s−1+Λ/π). For K < 20K_0′ the trivial bound K/θ
applies.

### 2.5 Remarks
- The form (s+Λ+1)/θ cannot be improved beyond the constant. For m = 1 and h = e^{iΛt} − 1, h has ≈ Λ/2π real zeros in I, and
  |h′/h| ≈ 1/|t − t_k| near each zero, so for large K there are ≈ Λ/(πθ) irregular periods. Polynomial limits with s−1 real
  zeros behave in the same way.
- `code_blind_B/r2_irregular.py` (evidence only). For random, near-polynomial (zeros within 10⁻³ of I), two-term and
  "simultaneous-zero" families, with m ∈ {1, 10, 100, 400}, the quantity max_K #irregular·θ/(s+Λ+1) stays in [0.23, 1.43].
  It does not grow with m; m = 1 is the worst case.
- `code_blind_B/r2_approx.py` (evidence only). For lattice frequencies, where zeros are computable from a polynomial in
  e^{iδz} at 50 digits: the number of strip zeros is ≤ N_0, max|g′/g| on |z| ≤ 1 is ≈ 0.1K_1, and the smallest Taylor degree
  giving relative error ≤ 1/10 in (P1), (P2) is ≈ Λ. That is far below the proof's D.

---

## 3. R3 (Theorem P, progressions of clusters) — [proved]

**Claim.** P(t) = Σ_{j<m} e^{ijDt}h_j(t), D > 0, h_j ∈ 𝓔_s with frequencies in [0,Λ], n = n(P) ≥ 2, m − 1 ≤ κ′(n − 1),
|E| ≤ x, D_1 = 128πC_V(s+Λ+1) with C_V ≥ 1 admissible in R2.
(a) If D ≥ D_1 and u_1 = max{√(8x), ((16πκ′ + 1/8)x)^{1/3}} ≤ 1/2, then
sup_I|P| ≤ √8 · m · (2A_N)^{s−1} e^{7.2u_1(n−1)} sup_{I∖E}|P|.
(b) If D < D_1, then Λ(P) ≤ (m−1)D_1 + Λ and Theorem A applies with this spread.

*Proof of (b).* The frequencies of P are jD + λ with 0 ≤ j ≤ m−1 and λ ∈ [0,Λ]. So Λ(P) ≤ (m−1)D + Λ ≤ (m−1)D_1 + Λ. ∎

*Proof of (a).* We may assume x > 0 (if |E| = 0 the two suprema coincide). n(P) ≥ 2 gives P ≢ 0, so h ≢ 0. Let T = 2π/D,
W_i = [iT, (i+1)T] for 0 ≤ i < N_T := ⌊1/T⌋, θ = 1/4 and K = θ/T = D/(8π). Note T ≤ 2π/D_1 = 1/(64C_V(s+Λ+1)) ≤ 1/64.

**Step 1 (a large set where one cluster is large).** Choose j_0 with M_0 := sup_I|h_{j_0}| = max_j sup_I|h_j| > 0, and put
λ = (2A_N)^{−(s−1)} and G_0 = {t ∈ I: |h_{j_0}(t)| ≥ λM_0}. Then |G_0| ≥ 1/2. If n(h_{j_0}) ≤ 1, |h_{j_0}| is constant and
G_0 = I. Otherwise s ≥ 2. If F = I∖G_0 had |F| > 1/2, Lemma NT for h_{j_0} ∈ 𝓔_s would give
M_0 ≤ (A_N/|F|)^{s−1}sup_F|h_{j_0}| < (2A_N)^{s−1}λM_0 = M_0, which is absurd. Moreover sup_I|P| ≤ Σ_j sup_I|h_j| ≤ mM_0.

**Step 2 (a good regular period meeting G_0).** Call W_i *bad* if |E ∩ W_i| > 8xT. The W_i overlap only at endpoints, so
#bad ≤ x/(8xT) = 1/(8T). By R2 (with this K and θ), #irregular ≤ 4C_V(s+Λ+1). Since N_T T > 1 − T,
|G_0 ∩ [0, N_T T]| ≥ 1/2 − T, and these points are covered by the periods meeting G_0. So at least (1/2 − T)/T periods meet G_0.
Now (1/2−T)/T − 1/(8T) − 4C_V(s+Λ+1) = 3D/(16π) − 1 − 4C_V(s+Λ+1) ≥ 24C_V(s+Λ+1) − 1 − 4C_V(s+Λ+1) > 0.
So some W = W_i meets G_0 and is neither bad nor irregular.

**Step 3 (L² on W).** W is regular: ‖h′‖ ≤ K‖h‖ on W. By (Grönwall), ‖h‖ > 0 on W and max_W‖h‖ ≤ e^{θ}min_W‖h‖. By Lemma PP,
∫_W|P|² ≥ ∫_W‖h‖² − 2T∫_W‖h′‖‖h‖ ≥ (1 − 2KT)∫_W‖h‖² = ½∫_W‖h‖² ≥ ½Te^{−1/2}max_W‖h‖².

**Step 4 (Theorem A on W).** Let P_W(v) = P(iT + vT) for v ∈ I. P_W ∈ 𝓔_n, and its spread is
TΛ(P) ≤ 2π(m−1) + TΛ ≤ 2πκ′(n−1) + 1/64, because TΛ ≤ Λ/(64C_V(s+Λ+1)) ≤ 1/64. Its exceptional set
E_W = {v: iT+vT ∈ E} has |E_W| = |E ∩ W|/T ≤ 8x. Theorem A with x replaced by 8x has parameter
u = max{√(8x), (TΛ(P)·8x/(n−1))^{1/3}} ≤ max{√(8x), ((16πκ′ + 1/8)x)^{1/3}} = u_1 ≤ 1/2, because 8x/(64(n−1)) ≤ x/8.
Hence sup_W|P| ≤ e^{7.2u_1(n−1)} sup_{W∖E}|P| ≤ e^{7.2u_1(n−1)} sup_{I∖E}|P|.

**Step 5 (conclusion).** Steps 3 and 4 give ½Te^{−1/2}max_W‖h‖² ≤ ∫_W|P|² ≤ T sup_W|P|², so
max_W‖h‖ ≤ √2 e^{1/4} e^{7.2u_1(n−1)} sup_{I∖E}|P|. Since W meets G_0, max_W‖h‖ ≥ max_W|h_{j_0}| ≥ λM_0 ≥ λ sup_I|P|/m.
Therefore
sup_I|P| ≤ √2 e^{1/4} · m(2A_N)^{s−1} e^{7.2u_1(n−1)} sup_{I∖E}|P|, and √2 e^{1/4} = 1.8160 < √8. ∎

*Remarks.* (1) Only one good regular period is used. The losses m and (2A_N)^{s−1} come from sup_I|P| ≤ mM_0 and from Lemma NT
for a single cluster. They enter the constant, not the smallness condition on x: u_1 ≤ 1/2 depends only on κ′, not on s, Λ or m.
(2) The hypothesis m − 1 ≤ κ′(n − 1) is used only in Step 4.
(3) `code_blind_B/r3_r5_windows.py` checks Step 3 numerically (evidence only): on all regular periods,
∫_W|P|²/((1−2θ)∫_W‖h‖²) ≥ 1.25 (θ = 0.1) and ≥ 1.998 (θ = 1/4).

---

## 4. R4 (Corollary Q-prog) — [proved]

**Class.** Fix κ > 0, c_d ∈ (0,1] and φ: ℕ → [0,∞) with φ(n) = o(n). WLOG φ is nondecreasing: replace it by
φ*(n) = max_{k≤n} φ(k), which is still o(n). 𝒦 = 𝒦(κ, c_d, φ) is the set of pairs (P,E) such that
P = Σ_{j<m} e^{ijDt}h_j for some m ≥ 1, D > 0 and s ≥ 1, with h_j ∈ 𝓔_s having frequencies in [0, κs] (Λ = κs), and
n = n(P) ≥ c_d·ms and s ≤ φ(n).

**Claim.** Problem Q holds on 𝒦, for every D > 0, with B(x) = O(x^{1/3}) and ε_n = log(√8 n/c_d) + φ(n) log(2A_N).

*Proof.* If n(P) ≤ 1, |P| is constant and the ratio is 1. Let n = n(P) ≥ 2 and x = |E| > 0. From ms ≤ n/c_d and n ≤ 2(n−1),
m − 1 < m ≤ n/(c_d s) ≤ (2/c_d)(n−1), so R3 applies with κ′ = 2/c_d and Λ = κs, and D_1 = 128πC_V((1+κ)s+1).
- **D ≥ D_1.** By R3(a), the ratio is ≤ √8 m(2A_N)^{s−1}e^{7.2u_1(n−1)}, with u_1 = max{√(8x), ((32π/c_d + 1/8)x)^{1/3}}.
  Moreover √8 m ≤ √8 n/(c_d s) ≤ √8 n/c_d and (2A_N)^{s−1} ≤ (2A_N)^{φ(n)}.
- **D < D_1.** By R3(b), Λ(P) ≤ (m−1)·128πC_V((1+κ)s+1) + κs ≤ 128πC_V(2+κ)ms + κs ≤ (128πC_V(2+κ) + κ)n/c_d ≤ K_b(n−1),
  with K_b = 2(128πC_V(2+κ) + κ)/c_d. Theorem A gives the ratio ≤ e^{7.2 max{√x,(K_b x)^{1/3}}(n−1)} whenever this maximum is
  ≤ 1/2.

Put x_0 = min{1/32, 1/(8(32π/c_d + 1/8)), 1/(8K_b)} and
B(x) = 7.2 max{√(8x), ((32π/c_d + 1/8)x)^{1/3}, (K_b x)^{1/3}} = O(x^{1/3}).
For 0 < |E| < x_0 all the parameters above are ≤ 1/2, and in both cases the ratio is ≤ exp(B(|E|)(n(P)−1) + ε_{n(P)}). Since B ≥ 0
and ε_n is nondecreasing, the ratio is ≤ exp(B(|E|)n′ + ε_{n′}) for every n′ ≥ n(P). Also ε_n ≥ 0 and ε_n = O(log n) + O(φ(n)) = o(n).
The bound holds for every D > 0. ∎

**The paper's open configuration.** `main.tex` §"An open instance": P = Σ_{j<m} e^{ijDt}h_j, h_j ∈ 𝓔_s with frequencies in [0,κs],
s ≍ m ≍ √n, with the window s/x ≪ D ≪ e^{Cs}. If s, m ≤ a√n, then ms ≤ a²n, so the pair lies in 𝒦(κ, a^{−2}, a√n).
Problem Q therefore holds there with B(x) = O(x^{1/3}) and ε_n = log(√8 a² n) + a√n log(2A_N) = O(√n), **for every D > 0**,
so in particular on the whole window. (The lower bounds in "≍" are not needed.)
Why Theorem D did not give this: its constants C_2, M_0 = e^{O(s)} entered x_9 and D_*, so it needed x ≤ e^{−O(s)}. Here the
e^{O(s)} loss goes into ε_n, and the threshold D_1 = O(s+Λ+1) is harmless: below it, Λ(P) = O(ms) = O(n) and Theorem A applies
with an x-range independent of s.

---

## 5. R5 (Theorem G and Corollary G)

### 5.1 Window estimate (vector form of the argument in Proposition P10)

**Lemma MVR.** Let ω_1 < … < ω_k have gaps ≥ γ, T = 15π/γ, W = [a, a+T] ⊂ I, h_g ∈ C¹(W), P = Σ_g e^{iω_g t}h_g, and suppose
‖h′‖ ≤ K‖h‖ on W with θ := KT. Then ∫_W|P|² ≥ (0.8 − 1.6θe^θ) T‖h(a)‖².

*Proof.* Write P = F + Δ on W with F(t) = Σ_g h_g(a)e^{iω_g t}, Δ = Σ_g δ_g e^{iω_g t} and δ = h − h(a). By Lemma hilbert(c) and
3π/γ = T/5, 0.8T‖h(a)‖² ≤ ∫_W|F|² ≤ 1.2T‖h(a)‖². By (Grönwall) from a, ‖h(t)‖ ≤ e^θ‖h(a)‖ on W. So ‖δ′(t)‖ = ‖h′(t)‖ ≤ M
and ‖δ(t)‖ ≤ M(t−a), with M := Ke^θ‖h(a)‖.

Expand ∫_W|Δ|². The diagonal part is ∫_W‖δ‖² ≤ M²T³/3. For each off-diagonal pair g ≠ l, integrate by parts with the primitive
e^{i(ω_g−ω_l)t}/(i(ω_g−ω_l)):
- the boundary term at a vanishes, since δ(a) = 0;
- the boundary term at a+T is −iΣ_{g≠l}U_gŪ_l/(ω_g−ω_l) with U_g = δ_g(a+T)e^{iω_g(a+T)}, which is ≤ (3π/(2γ))‖δ(a+T)‖²
  ≤ (T/10)M²T² by Lemma hilbert(b);
- the remaining integral involves two bilinear forms in (δ′, δ) of the same type, bounded by (3π/γ)∫_W‖δ′‖‖δ‖ ≤ (T/5)M²T²/2.

Hence ∫_W|Δ|² ≤ (1/3 + 1/10 + 1/10)M²T³ = (8/15)θ²e^{2θ}T‖h(a)‖². Finally
∫_W|P|² ≥ ∫_W|F|² − 2‖F‖_{L²(W)}‖Δ‖_{L²(W)} ≥ T‖h(a)‖²(0.8 − 2√(1.2·8/15)θe^θ) = T‖h(a)‖²(0.8 − 1.6θe^θ). ∎

### 5.2 Theorem G — [proved] as stated (constant 1.50 ≤ 2.6)

**Claim.** P = Σ_{g=1}^k e^{iω_g t}h_g with h_g ≢ 0 in 𝓔_s having frequencies in [0,w], ω_{g+1} − ω_g ≥ γ, n = n(P) ≥ 2,
Λ(P) ≤ κ″(n−1)γ, γ ≥ γ_1 = 3840πC_V(s+w+1) (C_V ≥ 1 admissible in R2), u_3 = max{√(8x), (120πκ″x)^{1/3}} ≤ 1/2, |E| ≤ x.
Then sup_I|P| ≤ 2.6 n(2A_N)^{s−1}e^{7.2u_3(n−1)} sup_{I∖E}|P|.

*Proof.* Let x > 0 and T = 15π/γ ≤ 15π/γ_1 ≤ 1/256. Take θ = 1/8, K = θ/T = γ/(120π), and windows W_i = [iT, (i+1)T] for
0 ≤ i < ⌊1/T⌋.
1. Since γ ≥ γ_1 > w, the bands [ω_g, ω_g + w] are pairwise disjoint. So each h_g ≢ 0 contributes an active frequency to P,
   and k ≤ n.
2. As in R3, Step 1: with g_0 maximising M_0 = sup_I|h_g| and λ = (2A_N)^{−(s−1)}, the set G_0 = {|h_{g_0}| ≥ λM_0} has
   |G_0| ≥ 1/2, and sup_I|P| ≤ kM_0 ≤ nM_0.
3. Counting: #bad (|E ∩ W_i| > 8xT) ≤ 1/(8T). By R2 (with Λ = w), #irregular ≤ 8C_V(s+w+1). At least (1/2 − T)/T windows
   meet G_0. And 3/(8T) − 1 − 8C_V(s+w+1) = γ/(40π) − 1 − 8C_V(s+w+1) ≥ 96C_V(s+w+1) − 1 − 8C_V(s+w+1) > 0.
   So some W = [a, a+T] meets G_0 and is neither bad nor irregular.
4. By Lemma MVR, ∫_W|P|² ≥ 0.5734T‖h(a)‖² ≥ 0.5734e^{−1/4}T max_W‖h‖², using ‖h(a)‖ ≥ e^{−θ}max_W‖h‖ (Grönwall).
5. Theorem A on the rescaled window: the spread is TΛ(P) ≤ 15πκ″(n−1), the exceptional set has measure ≤ 8x, and the
   parameter is max{√(8x), (15πκ″·8x)^{1/3}} = u_3 ≤ 1/2. So sup_W|P| ≤ e^{7.2u_3(n−1)}sup_{I∖E}|P|.
6. Combining: max_W‖h‖ ≤ (0.5734)^{−1/2}e^{1/8}e^{7.2u_3(n−1)}sup_{I∖E}|P| ≤ 1.4965e^{7.2u_3(n−1)}sup_{I∖E}|P|. Since
   max_W‖h‖ ≥ λM_0 ≥ λ sup_I|P|/n, we get sup_I|P| ≤ 1.50 n(2A_N)^{s−1}e^{7.2u_3(n−1)}sup_{I∖E}|P|. ∎

(Numerical check of Lemma MVR on regular windows: all ratios ≥ 1.28, `code_blind_B/r3_r5_windows.txt`.)

### 5.3 Corollary G — [proved] for the classes below; one reading not established

Fix κ″ > 0 and a nondecreasing φ(n) = o(n).

**(a) Classes that include γ ≥ γ_1.** Let 𝒦_G be the set of pairs (P,E) where P satisfies the hypotheses of Theorem G for some
s, w, γ with γ ≥ γ_1(s,w), and s ≤ φ(n(P)). Problem Q holds on 𝒦_G with
x_0 = min{1/32, 1/(960πκ″)}, B = 7.2u_3 = O(x^{1/3}), and ε_n = log(1.5n) + φ(n)log(2A_N). This follows directly from Theorem G
and the monotonicity remark in §0. **[proved]**

**(b) The paper's configuration "cluster centres at arbitrary positions with comparable gaps", for every γ > 0.**
Formalise strongly comparable gaps as follows: h_g ≢ 0 in 𝓔_s with frequencies in [0, κs], gaps ≥ γ, ω_k − ω_1 ≤ κ_g(k−1)γ,
density ks ≤ n/c_d, and s ≤ φ(n). This includes s ≍ k ≍ √n.
- If γ ≥ γ_1 := γ_1(s, κs), then Λ(P) ≤ κ_g(k−1)γ + κs ≤ (κ_g+1)(n−1)γ, because κs < γ, k ≤ n and n ≥ 2. Theorem G applies
  with κ″ = κ_g + 1.
- If γ < γ_1, then Λ(P) ≤ κ_g(k−1)·3840πC_V((1+κ)s+1) + κs ≤ (3840πC_Vκ_g(2+κ) + κ)ks ≤ K_G(n−1), with K_G independent of s,
  and Theorem A applies.

So Problem Q holds on this class for every γ > 0, with B(x) = O(x^{1/3}) and ε_n = O(log n) + φ(n)log(2A_N). **[proved]**

**(c) Caveat: the literal weak class.** Take the class defined only by the hypotheses printed in R5 (Λ(P) ≤ κ″(n−1)γ), with
**every** γ > 0 allowed and s (or w) unbounded. Then the step "hence Problem Q" is **not established** by Theorem G together with
Theorem A. On γ < γ_1, the hypothesis allows Λ(P)/(n−1) up to κ″γ_1 ≍ κ″C_V(s+w+1), which is unbounded. Theorem A then needs
x ≲ 1/(s+w), so no fixed x_0 and no B with B(0+) = 0 result.

Example in the class with γ < γ_1 and Λ(P)/(n−1) → ∞: k−1 polynomial-like clusters at spacing γ = 2s (w = s), followed by
one more cluster at distance ≈ κ″(n−1)γ/2. Here Λ(P)/(n−1) ≈ κ″s. This particular example is still covered by a different route
(Lemma RF with two groups, then Theorem A in each group). But deeper multi-scale versions inside the weak class, with up to
≈ log s levels, are not covered by any result I know.

I found neither a proof nor a counterexample for this reading. It should not be claimed. If the intended class is (a) or (b),
the corollary is correct.

---

## 6. Numerics (evidence only; float64 unless stated; `code_blind_B/`)

| script | what it checks | result |
|---|---|---|
| `r1_gauss.py` (+ `.txt`) | exact failure probability of R1 over the correlation (40-digit mpmath) and Monte Carlo (2·10⁶ samples) | max = 1/101 at r = 0; Monte Carlo agrees to 4 digits; random a, b in ℂ^5, ℂ^50, ℂ^200 give ≈ 0.990 |
| `r2_irregular.py` (+ `.txt`) | number of irregular periods, 5 families, m ∈ {1,10,100,400}, θ ∈ {1/4, 1/16}, 25 values of K, grid of 2·10⁵ points with local refinement | #irregular·θ/(s+Λ+1) ≤ 1.43; no growth with m |
| `r2_approx.py` (+ `.txt`) | ingredients of Lemma AP (strip zeros ≤ N_0, max\|g′/g\| ≤ K_1 on the unit disc, Taylor degree for 10% relative error), zeros at 50 digits | all hold with large margins; the needed degree is ≈ Λ, far below the proof's D |
| `r3_r5_windows.py` (+ `.txt`) | Step 3 of R3 (Lemma PP on regular periods) and Lemma MVR on regular windows | all ratios ≥ 1 (min 1.25 and 1.28) |

The numerics do not test the sup over E in Problem Q and say nothing about n → ∞. They only test the intermediate inequalities.

## 7. Notes for the coordinator

1. The crux, R2, holds **for arbitrary frequency sets** with an absolute C_V. My proof: Lemma F gives each h_j as a
   polynomial of degree O(s+Λ+1) times a zero-free factor, which a Taylor polynomial approximates with **pointwise relative**
   error. A Gaussian combination of the resulting polynomial vector (R1) then reduces the vector problem to the scalar Lemma W.
   R1 is used at finitely many points only, so no measurability issue arises.
2. R3 and R4 follow as claimed. The paper's "simplest open case" (s ≍ m ≍ √n, every D) is covered, with B(x) = O(x^{1/3}) and
   ε_n = O(√n). If R2–R4 survive the audit, `main.tex` §1.5, §"An open instance" and the abstract's description of what
   remains open need updating.
3. In Corollary G, "hence Problem Q holds on such classes" must refer to classes that contain the hypothesis γ ≥ γ_1, or must
   assume strongly comparable gaps with density (§5.3(b)). With the weak hypothesis Λ(P) ≤ κ″(n−1)γ and every γ > 0, it is
   unproved.
4. The constants are of the stated form. The statements' constants √8, 2.6, 128π and 3840π are all achieved; I get 1.82 and 1.50
   in place of √8 and 2.6, using any R2 constant C_V ≥ 1.
