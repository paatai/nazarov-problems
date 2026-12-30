Curated by Paata Ivanisvili

# N027, Theorem E (d = 1): blind reconstruction (reader 2)

Statement file: `blind_inputs/n027_E_blind_statement.md` (md5 5473e460…). Read besides it: only my own report `n027_blind_reconstruction_2.md`. Level 1. Used from the list: (K1)–(K4), (K6); (K5) is not needed.

## Status table (updated after every step)

| claim | status | where |
|---|---|---|
| 1 (existence) | **PROVED** | §3 |
| 2 (formula) | **PROVED** (an identity for every element of 𝒯(c)) | §1 |
| 3 (converse) | **PROVED** | §2 |

Notation: for φ ∈ 𝒯(c), a ∈ [0,c]: ℓ_a(b) := φ(a)²−(b−a)σ(a). C := C(Q). E := {a ∈ (0,c): φ is not affine in any neighbourhood of a}; E is closed in (0,c).

## 1. Claim 2
*For every c > 0 and φ ∈ 𝒯(c): c = 2Q+2c²Var(φ′).* Indeed ∫₀^cφ′ = −√Q and ∫₀^cφ′² = ½ (φ is concave and continuous, hence absolutely continuous), so 2c²Var(φ′) = 2c·½−2Q = c−2Q. For c = C this is Claim 2. ∎

## 2. Claim 3
Let φ ∈ 𝒯(c). **c ≥ C:** (i) with a = b = c gives D(c) ≤ φ(c)² = 0, so c ≥ C by (K3). **c ≤ C:** suppose c > C.
*(1) φ′ < 0 on (0,c).* Otherwise φ = √Q on a maximal interval [0,τ], 0 < τ < c; then τ ∈ E, φ(τ)² = Q, σ(τ) = ½, and (ii) gives β ≥ τ with g(τ,β) = Q−(β−τ)/2 = Q−|x|, which contradicts (K2).
*(2) E ≠ ∅, a\* := sup E < c.* If E = ∅, φ is affine, ½ = ∫φ′² = Q/c, c = 2Q < C, a contradiction. Let a ∈ E, a > C, and let β be as in (ii). If β > a, (K4) gives −½(1−C/β)(β−a) ≥ g(a,β) = φ(a)²−(β−a)σ(a) ≥ −(β−a)σ(a), so σ(a) ≥ ½(1−C/a); if β = a, then 0 = D(a) = φ(a)² > 0, impossible. As σ(a) → 0 for a → c, a stays away from c. So a\* < c, a\* ∈ E, and φ is affine on [a\*,c] with a slope −q\* < 0; φ(a\*) = q\*(c−a\*), σ(a\*) = q\*²(c−a\*), so ℓ_{a\*}(b) = q\*²(c−a\*)(c−b).
*(3) At a\* the number β\* of (ii) is ≤ C.* If C < β\* < c, then g(a\*,β\*) ≤ 0 < ℓ_{a\*}(β\*) by (K4) (for β\* = a\* > C use D = 0). If β\* = c, then g(a\*,c) < 0 = ℓ_{a\*}(c).
*(4) Polygons.* Let E_n ⊂ E be finite, a\* ∈ E_n, E_n ⊂ E_{n+1}, ∪E_n dense in E; 0 = t₀ < t₁ < … < t_{N−1} = a\* the points of E_n∪{0}. Let φ_n = φ at t₀,…,t_{N−1}, affine between, and let φ_n be affine on [a\*,c_n] with φ_n(c_n) = 0, where c_n ≤ c is determined by ∫₀^{c_n}φ_n′² = ½, i.e. φ(a\*)²/(c_n−a\*) = ½−∫₀^{a\*}φ_n′² ≥ ½−∫₀^{a\*}φ′² = σ(a\*) = φ(a\*)²/(c−a\*) (the inequality by Cauchy–Schwarz on every [t_{i−1},t_i]). Since φ is affine on the components of (0,c)∖E and |φ′| ≤ q\* on [0,a\*], φ_n′ → φ′ a.e. on [0,a\*] boundedly; so c_n → c.
*(5) (K6) applies to φ_n.* The slopes −q_i satisfy 0 < q₁ (by (1)), q_i < q_{i+1} because t_i ∈ E and φ is concave (for i = N−1: q_N ≥ q\* > q_{N−1}). For i ≤ N−1 let β_i ∈ [t_i,c] be as in (ii) at t_i. The number σ_i of (K6) is ½−∫₀^{t_i}φ_n′² ≥ ½−∫₀^{t_i}φ′² = σ(t_i), so g(t_i,β_i) = φ(t_i)²−(β_i−t_i)σ(t_i) ≥ φ_n(t_i)²−(β_i−t_i)σ_i. Finally β_i ≤ c_{i+1} (the zero of the extension of the piece on [t_i,t_{i+1}]): for i+1 ≤ N−1 the extension of a chord of the concave function φ lies above φ to the right of t_{i+1}, so its zero is ≥ c ≥ β_i; for i = N−1 it is c_n, and β\* ≤ C < c_n for large n by (3).
So C ≥ c_n for large n, C ≥ c, a contradiction. Hence c = C. ∎

## 3. Claim 1
**Idea.** F(a,b) = φ(a)²−(b−a)σ(a) (a ≤ b) is a majorant of g with parameters (φ(a),σ(a)) that are determined from the right end c. We impose F ≥ g only at finitely many points; then c may be smaller than C, there is a least φ for every c, it is a polygon with contact at its vertices, and by continuity in c the normalization φ(0) = √Q, ∫φ′² = ½ is reached. (K6) bounds this c by C. Then the finite sets become dense. The only danger is that a part of ∫φ′² concentrates at C; this is excluded by a supersolution for (K1).

**Notation and Lemma 2 (lattice property).** For a continuous, concave, nonincreasing φ: [0,c] → ℝ with φ(c) = 0 and ∫φ′² < ∞ put σ(a) = ∫_a^cφ′², F(a,b) = φ(a)²−(b−a)σ(a), 0 ≤ a ≤ b ≤ c. *Let φ = min(φ₁,φ₂). If φ(a) = φ₁(a), then σ(a) ≤ σ₁(a), hence F(a,b) ≥ F₁(a,b) for a ≤ b ≤ c.* Proof. φ is again of this kind. The open set {φ₂ < φ₁}∩(a,c) consists of intervals (α,β) with φ₁ = φ₂ at both ends. On such an interval let P be a polygon inscribed in φ₂ with the same end values. Then P ≤ φ₁, P′ is bounded with negative jumps ΔP′(t_i), and
∫_α^β(φ₁′²−P′²) ≥ 2∫_α^βP′(φ₁′−P′) = −2ΣΔP′(t_i)(φ₁−P)(t_i) ≥ 0.
The supremum over P is ∫_α^βφ₂′². So replacing φ₁ by φ₂ there does not increase σ(a). ∎

### 3.1 Step A: finitely many conditions
Let Z ⊂ {0 < a ≤ b < C} be finite, B = max{b: (a,b) ∈ Z} > 2Q, (B,B) ∈ Z (possible, as C > 2Q). For c > B let 𝒰_c be the set of φ as in Lemma 2 (on [0,c]) with
(1) F(z) ≥ g(z) for z ∈ Z; (2) P−bs ≥ Q−b/2 for 0 ≤ b ≤ c, where P = φ(0)², s = σ(0). [(2) means P ≥ Q and P−cs ≥ Q−c/2.]
**(A1)** *𝒰_c has a least element φ_c.* For large q, φ = q(c−a) ∈ 𝒰_c, because then F = q²(c−a)(c−b), P−cs = 0 > Q−c/2. By Lemma 2 𝒰_c is closed under min. So there is a decreasing sequence φ^k ∈ 𝒰_c with the pointwise limit φ_c := inf 𝒰_c; φ_c is concave, φ_c ≤ φ¹ is continuous at c, φ^k′ → φ_c′ a.e., so σ_c(a) ≤ liminf σ^k(a) by Fatou, and (1), (2) pass to the limit.
**(A2)** *φ_c is a polygon; at every vertex t ∈ (0,c) there is (t,β) ∈ Z with F(t,β) = g(t,β).* Suppose that φ_c is not affine near t, but F > g at all points of Z with first coordinate t. For small h > 0 replace φ_c by its chord on [t−h,t+h]. The new function φ̃ is concave, φ̃ ≤ φ_c, ≠ φ_c, σ̃ ≤ σ outside (t−h,t+h) and at t (the chord slope is at most the mean slope on [t,t+h]). So (1) holds at the points of Z with a ≠ t (no such a in (t−h,t+h)), and at a = t by continuity for small h; (2) holds, as φ̃(0) = φ_c(0), σ̃(0) ≤ σ(0). This contradicts (A1).
**(A3)** *φ_c is not constant near 0.* Otherwise let t be the first vertex (it exists, since φ_c(c) = 0 < P); φ_c(t)² = P, σ(t) = s, and by (A2), (K2) P−(β−t)s = g(t,β) < Q−(β−t)/2. As P ≥ Q, s > ½; so P−cs < Q−(β−t)/2−(c−β+t)/2 = Q−c/2, against (2).
**(A4)** *If s ≤ ½ then P = Q.* If P > Q and P−cs > Q−c/2, lower the slope of φ_c slightly on a small interval [0,τ] (possible by (A3)), where τ is smaller than all first coordinates of Z: (1) is unchanged, (2) remains true, and φ_c is not least. So P = Q or P−cs = Q−c/2; in the second case s = ½+(P−Q)/c.
**(A5)** *c ↦ σ_c(0) is continuous on (B,∞).* Let c_k → c. For a fixed large q, φ_{c_k} ≤ q(c_k−a), so all slopes are ≤ q; a subsequence converges uniformly to some φ with φ_{c_k}′ → φ′ a.e. boundedly, and φ ∈ 𝒰_c, φ ≥ φ_c. Conversely let φ̃ = (1−ϵ)φ_c+ϵK(c−a). A direct computation gives
F̃(a,b) = (1−ϵ)²F(a,b)+2ϵ(1−ϵ)Kφ_c(a)(c−b)+ϵ²K²(c−a)(c−b), P̃−cs̃ = (1−ϵ)²(P−cs).
For large K and small ϵ > 0 all inequalities in (1), P̃ > Q and P̃−cs̃ > Q−c/2 are strict (P−cs ≤ 0 by Cauchy–Schwarz, Q−c/2 < 0). The dilated function ψ_k(a) = φ̃(ac/c_k) has F_{ψ_k}(z) = F̃(zc/c_k) and P−c_ks = P̃−cs̃; so ψ_k ∈ 𝒰_{c_k} for large k, φ_{c_k} ≤ ψ_k, φ ≤ φ̃; ϵ → 0: φ = φ_c. Hence σ_{c_k}(0) → σ_c(0).
**(A6)** *There is c\* ∈ (B,C] such that φ_{c\*}(0) = √Q, ∫₀^{c\*}φ_{c\*}′² = ½.* For large c the affine function √Q(1−a/c) is in 𝒰_c [F → Q > g on Z by (K2)]; it is then the least element (P ≥ Q and concavity), so σ_c(0) = Q/c < ½. For c → B+, σ_c(0) ≥ φ_c(B)²/(c−B) ≥ D(B)/(c−B) → ∞. By (A5) σ_{c\*}(0) = ½ for some c\*, and P = Q by (A4). By (A2), (A3) φ_{c\*} is a polygon with slopes 0 > −q₁ > −q₂ > … and contacts (t_i,β_i), β_i ≤ B < c\* ≤ c_{i+1} (concavity). (K6) gives c\* ≤ C. ∎

### 3.2 Step B: the limit
Let Z_n be increasing finite sets as in Step A, B_n → C, ∪Z_n dense in {0 < a ≤ b < C}; let c_n ∈ (B_n,C] and φ_n be the number c\* and the function of (A6); c_n → C. Put φ_n = 0 on [c_n,C]. As ∫φ_n′² = ½, the φ_n are equicontinuous; pass to a subsequence with φ_n → φ uniformly on [0,C]. φ is concave, nonincreasing, φ(0) = √Q, φ(C) = 0. On [0,C−h] the slopes are ≤ √Q/(h/2) for large n and φ_n′ → φ′ a.e.; so ∫₀^aφ_n′² → ∫₀^aφ′² locally uniformly on [0,C), and with σ(a) = ∫_a^Cφ′²,
σ_n(a) = ½−∫₀^aφ_n′² → σ(a)+μ, **μ := ½−∫₀^Cφ′² ∈ [0,½]**.
By (1) for Z_n, density and continuity of g:
(3) g(a,b) ≤ φ(a)²−(b−a)(σ(a)+μ) for 0 ≤ a ≤ b ≤ C.
Let a ∈ (0,C) and let φ be not affine near a. Then there are vertices t_n of φ_n with t_n → a (for a subsequence), because otherwise φ_n would be affine on a fixed neighbourhood of a. By (A2) there are β_n ∈ [t_n,C) with g(t_n,β_n) = φ_n(t_n)²−(β_n−t_n)σ_n(t_n); if β_n → β ∈ [a,C], then
(4) g(a,β) = φ(a)²−(β−a)(σ(a)+μ).
**So φ ∈ 𝒯(C) if μ = 0.** Step C shows that μ > 0 is impossible.

### 3.3 Step C: no loss of mass at C
Suppose μ > 0. Let h > 0 be small, ω := σ(C−h). As φ > 0 on [0,C) (φ(a)² ≥ D(a) > 0), ω > 0; and ω → 0 for h → 0. By Cauchy–Schwarz φ(a)² ≤ (C−a)σ(a) ≤ ωh on [C−h,C]. Put c₁ = C−h/2, c₂ = C−h/4.
**(C1)** *g(a,b) ≤ ωh−μ(b−a) for C−h ≤ a ≤ b ≤ C, and g(a,b) ≤ ωh−(μ−4ω)(b−a) for a < c₁ ≤ b.* The first is (3). Let a < c₁ ≤ b ≤ C. For a ≥ C−h it is the first bound. For a < C−h: g(·,b) is concave, g(b,b) ≥ 0, g(C−h,b) ≤ ωh−μ(b−C+h), and b−C+h ≥ h/2; so its slope between C−h and b is ≥ μ−2ω, hence also to the left of C−h, and g(a,b) ≤ ωh−(μ−2ω)(b−a). Let b > C, a < c₁: g(a,·) is concave, its slope between b′ = a (if a ≥ 0; value D(a) ≥ 0; for a < 0 take b′ = a too, g(a,a) = Q) and C is ≤ −(μ−2ω)+ωh/(C−a) ≤ −(μ−4ω), as C−a ≥ h/2; so g(a,b) ≤ g(a,C)−(μ−4ω)(b−C).
**(C2)** *The family.* Let N′ = {a,b ≥ c₁}, Z′ = {max(a,b) ≥ c₁}; a horizontal or vertical line through a point of N′ stays in Z′. Let κ = 1−1/Q, κ₂ = (1+κ)/2, μ₁ = μ/8 ≤ 1/16, p₀ = 4ωh/((1−κ₂)Q). For r ≥ c₁, 0 < p ≤ p₀ let
k(r) = μ₁(2−h/(h+r−c₁)) ∈ [μ₁,2μ₁), s_p = (h/8)·4/(4+log(p₀/p)) ∈ (0,h/8], e_p(r) = (μ₁/(2h))((c₂−s_p−r)₊)²,
W_p(a,b) = κ₂pQ−|b−a|k(r)+e_p(r), r = max(a,b); V_p(z,w,m) = m(W_p(z)−pQ)+pw.
**(C3)** *W_p is concave on every horizontal or vertical line through a point of N′.* Let a = a₀ ≥ c₁. For b ≤ a₀, W_p is affine in b with slope k(a₀) > 0. For b ≥ a₀ put t = b−c₁ ≥ b−a₀; then ∂_b²W_p = −2k′−(b−a₀)k″+e_p″ ≤ −2μ₁h/(h+t)²+2μ₁ht/(h+t)³+(μ₁/h)1_{t<h/4} = −2μ₁h²/(h+t)³+(μ₁/h)1_{t<h/4} ≤ 0, since 2(5/4)^{−3} > 1. At b = a₀ the right slope is −k(a₀)+e_p′(a₀) ≤ −k(a₀).
**(C4)** *Claim: let z ∈ Z′, p ∈ (0,p₀], 1 ≤ w ≤ 2Q−1, m ≥ 1, w/Q ≤ m ≤ w. Then, with Ṽ := min{V,inf_{0<p′≤p₀}V_{p′}} for z ∈ N′ and Ṽ := V otherwise,* **Ṽ(z,w,m) ≤ W_p(z)+p(w−Q)** (5). (h, hence ω, is small.)
By (K2) V(z,w,m) = mU(z,w/m) ≤ max{g(z),2g(z)}: for w ≤ Q, mU(z,w/m) ≤ U(z,w) ≤ g(z); for w > Q, mU(z,w/m) ≤ (w/Q)g(z). And W_p(z)+p(w−Q) ≥ W_p(z)−p(Q−1) ≥ e_p(r)−2μ₁|b−a|. So (5) follows from
(6) g(z) ≤ ωh−(μ−4ω)|b−a| and e_p(r)+(μ/2)|b−a| ≥ 2ωh,
because 2μ₁+μ/2 ≤ μ−4ω. *z ∈ Z′∖N′:* the first part is (C1). Here |b−a| ≥ t := r−c₁ and e_p(r) ≥ (μ₁/(2h))((h/8−t)₊)²; the function (μ₁/(2h))((h/8−t)₊)²+(μ/2)t increases in t ≥ 0, and at t = 0 it is μ₁h/128 ≥ 2ωh. *z ∈ N′, e_p(r) ≥ 2ωh:* then r < c₂ < C, and (6) holds by (C1). *z ∈ N′, W_p(z) ≤ pQ:* V_p(z,w,m) = m(W_p(z)−pQ)+pw ≤ W_p(z)−pQ+pw. *z ∈ N′, W_p(z) > pQ, e_p(r) < 2ωh = ½(1−κ₂)p₀Q:* as e_{p₀} ≤ e_p, W_{p₀}(z) < p₀Q; so there is p″ ∈ (p,p₀) with W_{p″}(z) = p″Q, and Ṽ ≤ V_{p″}(z,w,m) = p″w = W_{p″}(z)+p″(w−Q). Now (5) follows from W_p ≥ W_{p″} if w ≤ Q, and for Q < w ≤ 2Q−1 from
(7) W_p(z)−W_{p″}(z) ≥ κQ(p″−p).
*Proof of (7).* e_{p″}(r) = (1−κ₂)p″Q+|b−a|k ≥ (1−κ₂)p″Q, so c₂−s_{p′}−r ≥ (2h(1−κ₂)p″Q/μ₁)^{1/2} for p′ ≤ p″. With L = log(p₀/p′), ds_{p′}/dp′ = (h/2)/(p′(4+L)²), and p′(4+L)² and p′^{1/2}(4+L)² increase in p′ ∈ (0,p₀]. Hence for p′ ∈ [p,p″]
−∂_{p′}e_{p′}(r) ≥ (μ₁/h)(2h(1−κ₂)p″Q/μ₁)^{1/2}·(h/2)/(p″(4+log(p₀/p″))²) ≥ (μ₁h(1−κ₂)Q/2)^{1/2}/(16p₀^{1/2}) = ((1−κ₂)Q/16)(μ₁/(8ω))^{1/2} ≥ 2Q
for small ω. So W_p−W_{p″} ≥ (2−κ₂)Q(p″−p). ∎(C4)
**(C5)** *End.* Ṽ has the terminal property of (K1): for z ∈ N′ (y < 0) W_p−p(Q−1) ≥ −2μ₁|b−a| ≥ −|x|. *Ṽ satisfies the inequality of (K1):* if z ∉ N′ or Ṽ = V at the parent, use Ṽ ≤ V. If z ∈ N′, let min(m₁,m₂) = 1 by homogeneity; then w_i ≤ 2w−1 ≤ 2Q−1, z_i ∈ Z′, and for every p ∈ (0,p₀], by (5) and (C3), ½ΣṼ(z_i,w_i,m_i) ≤ ½ΣW_p(z_i)+p(w−Q) ≤ W_p(z)+p(w−Q) = V_p(z,w,1). Take the infimum over p. As V is the least such function, V ≤ Ṽ. At z = (c₂,c₂), e_p = 0, so D(c₂) ≤ κ₂pQ for all p ∈ (0,p₀], D(c₂) ≤ 0 although c₂ < C. This contradicts (K3). **Hence μ = 0, φ ∈ 𝒯(C), and Claim 1 is proved.** ∎

## 4. Remarks
* No part of the statement is false, and no further hypothesis is needed. Claim 2 is an identity for every φ ∈ 𝒯(c) (any c); the content of the theorem is in Claims 1 and 3.
* In Claim 3 only (i) at a = b = c is used for c ≥ C, and only (ii) for c ≤ C.
* Only d = 1 enters through the factor 2 in w_i ≤ 2Q−1 (Step C) and through the facts (K1), (K6).
* No numerical test was made for Theorem E.
