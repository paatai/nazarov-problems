Curated by Paata Ivanisvili

# N027, bounds and certificates for C(Q): hostile audit of `constructor_D.md` and `constructor_F.md`

Started 29 December 2026, 22:56 PT. Audited: constructor_D.md md5 0e8132abe69f0212b3bb00c60b8b11d2; constructor_F.md md5 f1662a559766170d818ee1737033aa76. d = 1, multipliers ±1 (same function for |ε_J| ≤ 1: N026, Theorem 3). [N] = `constructor_A.md` of this target.

## Verdicts

| claim | verdict |
|---|---|
| **D1(a)** every certificate is an upper bound | **VALID** (one missing case in a sentence, issue 1, cosmetic) |
| **D1(b)** existence, error Q²/K+Qθ^N, rational entries | **VALID** |
| **D1(c)** certificates for every c > C(Q), rate O(K^{−1/2}) | **VALID** |
| **F1** upper bound | **VALID**; its hypothesis is equivalent to g ≤ F_φ (Section 3.1) |
| **F2** lower bound | **VALID** |
| formula (2), c = 2Q+2c²Var(φ′) | **VALID** |
| table of certified lower bounds | **VALID** for Q = 1.2, 1.5, 2, 3, 4; for Q = 1.05 and 1.1 **VALID WITH FIXES** (issue 2: the file has a slightly larger Q; the printed digits remain true) |
| F, Section 5 (numerical and formal part) | not a claim; not audited |

**New (Section 4, own proof): for every Q > 1 the lower bound F2 is attained in the limit with formula (2) exact:** there is a concave φ on [0,C(Q)], determined by the values of g on [0,C(Q)]², with φ(0)² = Q, φ(C) = 0, ∫φ′² = ½, so C(Q) = 2Q+2C(Q)²Var(φ′). Not proved: that a φ satisfies F1 (F_φ ≥ g everywhere) with c = C(Q).

## 1. Table: step – what I checked – result

| step | what I checked | result |
|---|---|---|
| D1(a)(i) | bilinear interpolation: concave on every line; X_k ≤ A_k−\|x\| also between the grid points, because −\|x\| is separately concave; slopes ±½ at the boundary of the box | correct |
| D1(a)(ii) | off-diagonal corners of a diagonal cell have the weight 2α(1−α) ≤ ½, loss ≤ h/4 = the reserve in (C2); A_ℓ ≥ Q outside | correct |
| D1(a)(iii) | all splittings: P outside; P inside with b₊ and/or b₋ outside (Δ is concave on each outer ray, the ends of the ray are b_± ∈ {0,B} or P on the boundary); then affine in a, jointly concave in (b₊,b₋), eight corners; a corner with X_ℓ > p_{ℓ−1}Q is a neighbour of all corners of I×J; every l | correct |
| D1(a), weights | w₊ = Q+D is not bounded by Q; this is inside [R], Theorem 10(a), where the family (F_p) replaces the weight variable | correct |
| D1(b), 3.1 | U^B = s−\|x\| outside (explicit data, also for a ≤ 0, b ≥ B); U^B does not decrease in s: at a leaf without gain every continuation has gain ≥ 0, so ε = ±1 suffices; slopes in [−½,½] | correct |
| 3.2 | X_q(P₊) ≥ qQ implies g^B(P₊) ≥ qQ and X_q(P₊) = g^B(P₊); q ≤ 0 separately | correct |
| 3.3 | (C1)–(C3); all constants also in exact rational arithmetic for K = 4, …, 59 and seven values of Q | correct |
| 3.4 | Lemma A (I is not selected; \|E∩J\| ≤ 4^{−(N−1)}\|J\| by the parent); cost ≤ s+\|x₀\|+ε; E(a⁺+b⁺) ≤ 2(a₀+b₀)+2Q+½ | correct |
| rational entries | the pattern M_ℓ makes the system linear with rational data; the objective is bounded below by (a); so the minimum is attained at a rational point | correct |
| D1(c) | t_i ≤ C+K^{−2}; X_0(i,i) ≤ (Q²+Q)/K < Q/2 for K > 2(Q+1); [N], Corollary 2 | correct |
| F, (P), Lemma 1 | X_p = W_p+pQ in Proposition "rec" of the paper; X_p[f] grows with p and f; p′ = 0; points with min(a,b) ≤ 0 | correct |
| F, Lemma 2 | (a) needs g(b,b) ≥ 0 and D = 0 beyond C; (b) K = C/b | correct |
| F, Lemma 3 | λ_i ≥ 0; (4); continuity on a = t_i and b = c_{i+1}; slope changes in a at t_i for b ≤ c_{i+1} and for c_{i+1} ≤ b ≤ c_i (minus a square); no jump of the slope in b; diagonal; a = 0 for b ≤ c₁ and b ≥ c₁ | correct |
| F2 | start i = 0; the point (t_i,c_i) from the step before; the line through β_i and c_i, also for β_i < t_i; λ(c) = λ_n = 0; contradiction with Lemma 2(b) for a < c = b | correct |
| (2) | ∫₀^c\|φ′\| = √Q, ∫φ′² = ½ | correct |
| check_F2.py | c_{i+1} = t_i+φ_i/q_{i+1}; q_n = σ/φ; c = t+φ²/σ; everything rational after division by √Q; equal slopes are harmless | correct |
| lowcert.cpp | each stored number is a lower bound: chords between lower bounds (a wrong choice of the chord only loses accuracy), X_q ≥ X_{q′}−(Q−1)(q′−q), diagonal, jump with the level q′−e; rounding margin 2·10⁻¹³ against < 9·10⁻¹⁴ | correct |

## 2. Issues

**1 (cosmetic). D1(a), proof of (iii), moving b₊.** If b₊ > B and b₋ ≤ −B, then P reaches the side b = 0 before b₊ = B. Replace "so we may move b₊ towards the square until b₊ ∈ {0,B}, or away until P is on the boundary" by:

> *so, for fixed b₋, Δ is at least the minimum of its values at the two ends of the interval of those b₊ on this side of the square for which P is in the closed square; at each end P is on the boundary of the square, where Δ ≥ 0, or b₊ ∈ {0,B};*

**2 (to be fixed; table of F). Q = 1.05 and Q = 1.1.** The certificate files contain Q as a binary number: Q′ = 1.05+4.4·10⁻¹⁷ and 1.1+8.9·10⁻¹⁷. The exact check proves C(Q′) ≥ 2.1077845511 and C(Q′) ≥ 2.2220957906, and Q′ > Q, so monotonicity goes in the wrong direction. (For Q = 1.2 the file has Q′ < Q; there it is right.) Add after the table:

> *For Q = 1.05 and 1.1 the computation was made with a number Q′ > Q, Q′−Q < 10⁻¹⁶. By [N], Corollary 4, C(Q) ≥ C(Q′)(1−(2(Q′−Q)/Q′)^{1/2})² ≥ C(Q′)(1−3·10⁻⁸), and the values found for C(Q′) are ≥ 2.1077845 and ≥ 2.2220957. So the printed digits hold for Q itself.*

`check_F2.py` should print Q exactly, not with 12 digits.

**3 (cosmetic). F1.** S ≤ g by (P); so "F_φ ≥ S" and "g ≤ F_φ" are equivalent. The text should say that F1 is a criterion: to use it one needs an upper bound of S.

**4 (cosmetic). F2.** "Slopes 0 < q₁ < … < q_n" can be weakened to ≤ (the checker admits equality), and (3) is needed only at nodes where the slope changes.

**5 (cosmetic). D1, last paragraph of Section 1.** "C(Q) > c if and only if there are finite data …" is correct because D(c) > 0 exactly for c < C(Q); add this reason.

## 3. The points that decide the validity

**3.1. Where the gain S is needed in F1.** Only in Lemma 1, for h = min(f,g): the inequality of (P) for h at z is ≤ S(z), so one needs S(z) ≤ h(z), that is S(z) ≤ F_φ(z), at every z with a,b > 0 that is the start of a jump with g(z₊) > 0. At points with max(a,b) ≥ C and a,b > 0 only jumps with a fixed smaller coordinate a < C occur; for a,b ≥ C there is none (Lemma 2(a)). So S matters in zone b and in the part a < C of zone a.
**3.2. F2** uses values of g only through concavity; no jump and no upper bound enters. That is why n−1 numbers are enough.

## 4. An exact form of F2 for every Q (own result; nobody else has read it)

Notation: D(a) = g(a,a), C = C(Q); σ(a) = ∫_a^C φ′².

> **Theorem E.** For every Q > 1 there is a concave, nonincreasing φ: [0,C] → ℝ with φ(0)² = Q, φ(C) = 0, ∫₀^C φ′² = ½ and
> (i) g(a,b) ≤ φ(a)²−(b−a)σ(a) for 0 ≤ a ≤ b ≤ C;
> (ii) for every a ∈ (0,C) in the support of φ″ there is β ∈ [a,C] with equality in (i) at b = β.
> Hence **C(Q) = 2Q+2C(Q)²Var(φ′)**, and C(Q) is the supremum of the bounds of Theorem F2. Conversely, if φ on [0,c] has these properties (also: concave and nonincreasing) with c in place of C, then c = C(Q).

*Step 1 (taut string on a grid).* Let 0 < C′ < C and let 0 < s₁ < … < s_M = C′ be nodes, mesh h. A state is (t,φ_t,σ_t,q_t), t = 0 or a node, φ_t, σ_t > 0, q_tφ_t ≤ σ_t; start (0,√Q,½,0). For q ∈ [q_t,σ_t/φ_t] continue with φ^q(s) = φ_t−q(s−t), σ^q(s) = σ_t−q²(s−t), and require at every node s > t

g(s,b) ≤ φ^q(s)²−(b−s)σ^q(s), s ≤ b ≤ C′.  (a)

The right side has the q-derivative −2(s−t)[φ^q(s)−q(b−s)], which is < 0 as long as E(q) := t+φ_t/q > C′; and if E(q) ↓ C′, then φ^q(C′) → 0, so (a) fails at s = b = C′ (D(C′) > 0). So the admissible q form an interval [q_t,q̂] with E(q̂) > C′. At the start q̂ > 0, since g(s,b) < Q−(b−s)/2 for s > 0 (by U ≤ U\* and Theorem 3 of [A]). If q̂ < σ_t/φ_t, there is equality in (a) for some node s and some b = β; take the largest such s as the next state, with slope q̂; there φ > 0 and σ ≥ q̂φ > 0, and the next slope is > q̂. If q̂ = σ_t/φ_t, or if t = C′, go straight with the slope σ_t/φ_t to its zero c_M = t+φ_t²/σ_t > C′. The result is a φ_M ∈ 𝒫_Q with (a) at all nodes, and at each kink t_i there is an anchor β_i ≤ C′ < c_M ≤ c_{i+1}. By Theorem F2, C′ < c_M ≤ C.

*Step 2 (limit).* Let C′ → C, h → 0. By ∫φ_M′² = ½ the φ_M are equicontinuous; a subsequence converges uniformly to a concave φ on [0,C], φ(0) = √Q, φ(C) = 0. On [0,a], a < C, the slopes are bounded by √Q/(C′−a) and converge a.e.; so σ_M(a) → σ(a) := ½−∫₀^aφ′², and σ(C−) =: ϱ ≥ 0, ∫₀^Cφ′² = ½−ϱ. By continuity of g, (i) holds with this σ for a < C, and (ii) holds because kinks and anchors converge.

*Step 3 (g on [C,∞)²).* **Lemma E1.** For b > C the function g(·,b) is affine on [C,b]; so g(a,b) = g(C,b)(b−a)/(b−C) there. *Proof.* Let f be this expression in the open square (C,∞)² (symmetric in a, b) and f = g elsewhere; f ≤ g by concavity and g(b,b) = 0. f is biconcave: in the smaller variable this is clear; in the larger one let G(u) = g(C,C+u), concave, G(0) = 0; then f = G(u)(1−β/u), β = a−C ≤ u, and f″ = G″(1−β/u)+2β(uG′−G)/u³ ≤ 0; at the diagonal the slope jumps from λ ≥ 0 to −λ; at the sides of the square f ≤ g with equality outside. By Lemma 2(a) no jump starts in the square, so f ≥ S, and Lemma 1 gives g ≤ f. ∎

*Step 4 (ϱ = 0).* Suppose ϱ > 0. Let ε(a) = ∫_a^Cφ′²; then ε(a) → 0 and φ(a)² ≤ (C−a)ε(a) by Cauchy–Schwarz. Fix c\* < C with ε(c\*) ≤ ϱ/4, let c₀ ∈ (c\*,C) and δ = φ(c₀)², c₀ so close to C that 2δ ≤ (ϱ/4)(c₀−c\*). *Claim:* if b ≥ c₀, then for all real a

g(a,b) ≤ 2δ−(ϱ/4)|b−a|.  (b)

By symmetry of g it is enough to treat a ≤ b (for a > b the smaller coordinate b is ≥ c₀, and this is the first case with the names exchanged). *a ∈ [c₀,C), b ≤ C:* (i) with σ ≥ ϱ and φ(a)² ≤ δ. *a ∈ [c\*,C), b > C:* D(a) ≥ 0 and concavity in b give g(a,b) ≤ ((b−a)/(C−a))g(a,C) ≤ (b−a)(ε(a)−ϱ). *a ≥ C:* Lemma E1 and the last bound for a → C. *a ∈ [c\*,c₀), b ≤ C:* φ(a)² ≤ 2δ+(ϱ/2)(c₀−a): if c₀−a ≤ C−c₀, use φ(a) ≤ φ(c₀)+q(c₀−a), q = |φ′(c₀−)|, and q²(C−c₀) ≤ ε(c₀) ≤ ϱ/4; if c₀−a > C−c₀, use φ(a)² ≤ (C−a)ϱ/4. So (i) gives g(a,b) ≤ 2δ−(ϱ/2)(b−a). *a < c\*:* by the cases before, g(c\*,b) ≤ 2δ−(ϱ/2)(b−c\*); as g(b,b) ≥ 0, the mean slope of g(·,b) on [c\*,b] is ≥ ϱ/2−2δ/(b−c\*) ≥ ϱ/4, and by concavity the slope on [a,c\*] is not smaller. This proves (b).

By U(z,s) ≤ (s/Q)g(z), (b) gives V(z_i,w_i,m_i) ≤ (w_i/Q)·2δ−θm_i|x_i|, θ = ϱ/(2Q), for every point z_i on a horizontal or vertical line through a point z with both coordinates ≥ c₀. So for every splitting of such a root (z,w,m)

½ΣV(z_i,w_i,m_i) ≤ (w/Q)·2δ−θm·½Σ|x_i|, and V(z,w,m) ≤ (w/Q)·2δ−θm|x|.  (c)

These are (4) and (5) of [N] with 2δ and this θ, which does not depend on c₀. Now Steps 3 to 5 of [N] (with the short form of Step 4 in my report `n027_constant_audit_hostile.md`, Section 3.1) hold for A = 4δ/Q, ν = θ/A, p = (c₀,c₀): V ≤ A·V(ν(z−p),w,m) for a,b > c₀, and therefore C ≤ c₀+C/ν, that is C−c₀ ≤ 8Cδ/ϱ. But δ = φ(c₀)² ≤ (C−c₀)ε(c₀), so ε(c₀) ≥ ϱ/(8C) for all c₀ close to C, a contradiction. Hence ϱ = 0.

*Step 5 (conclusions).* With ϱ = 0, ∫₀^Cφ′² = ½ and ∫₀^C|φ′| = √Q; this is C = 2Q+2C²Var(φ′). By Step 1 the bounds c_M of Theorem F2 tend to C.

*Converse.* Let φ on [0,c] have the properties with c in place of C. By (i) with b = a → c, D(c) ≤ 0, so c ≥ C. For c ≤ C we extend Theorem F2 to this φ. For b > c let q_b = max_{0≤a<c}φ(a)/(b−a), let A(b) be the largest maximum point, and λ(b) = σ(A)−φ(A)²/(b−A) = σ(A)−q_b²(b−A), A = A(b). Here q_b is continuous and decreasing in b, A(b) does not increase, A(b) = 0 or A(b) ∈ supp φ″, and λ′(b) = q_b². *Claim:* g(a,b) ≥ −λ(b)(b−a) for b > c, A(b) ≤ a ≤ b. If A(b) = 0, this is concavity in a between (0,b) and (b,b). For the other b take a partition b⁰ > b¹ > … > bⁿ = b with A(b⁰) = 0, and let the claim hold at b^k with an error η_k (η_0 = 0). (If φ′(0+) = 0, then A(b) > 0 for all b; then take b⁰ large: ½−Q/b⁰−λ(b⁰) = ∫₀^A(φ/(b⁰−a)−|φ′|)²da ≤ AQ/(b⁰−A)², A = A(b⁰), so η_0 ≤ b⁰AQ/(b⁰−A)² → 0.) Let t = A(b^{k+1}), β ≤ c its anchor, ℓ(y) = φ(t)²−(y−t)σ(t). The function y ↦ −λ(y)(y−t) equals ℓ at y = b^{k+1}, and for y ≥ b^{k+1} its derivative is

−σ(A(y))+q_y²(t−A(y)) ≥ −σ(t)−(t−A(y))(q²_{b^{k+1}}−q_y²),

because |φ′| ≤ q_{b^{k+1}} on [A(y),t]. So at y = b^k it is ≥ ℓ(b^k)−e_k, e_k = c(b^k−b^{k+1})(q²_{b^{k+1}}−q²_{b^k}). As g(t,β) = ℓ(β), concavity in y gives g(t,b^{k+1}) ≥ ℓ(b^{k+1})−η_k−e_k, and concavity in a between (t,b^{k+1}) and the diagonal gives the claim at b^{k+1} with η_{k+1} = η_k+e_k. By the continuity of q_b the sum of the e_k tends to 0 for finer partitions. This proves the claim. For b ↓ c, λ(b) → 0 (σ(A(b)) → 0 if A(b) → c; if φ is linear near c, then λ(c) = 0). If c > C, Lemma 2(b) gives λ(b) ≥ ½(1−C/b) ≥ ½(1−C/c) > 0, a contradiction. ∎

**What Theorem E says.** C(Q) is described by one concave function: it is the only c for which the taut string over g closes with ∫φ′² = ½. It uses g only on the square [0,C]². It is not an equation without g, and it does not give new numbers: Theorem F2 is what one computes with.

**What is missing for "F1 = F2".** One wants (i) for all b up to B(a) = a+φ/|φ′|, not only b ≤ C; then F_φ ≥ g in zone b. The construction above works for this larger range too, if the line at a touches g(a,·) only at points β < B(a). If β = B(a), the anchor is lost at the next change of the slope. In the numbers of F β is clearly smaller than B(a). In addition one needs g ≤ F_φ in zone a, that is, S ≤ F_φ there; Lemma E1 proves this for a ≥ C. I did not find a proof of these two points. The φ of Theorem E is in general not the φ of F's computation: its anchors are at β ≤ C, the anchors in the files are mostly at β > C.

## 5. Own computations (`n027_DF_audit_code/`, one core)

- `low2.cpp`, `run_low2.py`: an independent program for lower bounds of g (80-bit arithmetic, margin 2·10⁻¹⁶, other code structure, no use of F's code) on the grid of the certificate for Q = 2, 1000 levels. All 104 anchors satisfy (3) with **my** values, in exact rational arithmetic: C(2) ≥ 4.5716772555. My values exceed the numbers G_i of the file by 6·10⁻¹³ to 9.5·10⁻¹². The other six files were checked with `check_F2.py` and with an own exact evaluation, not with an own recomputation of g.
- `taut_square.py`: the construction of Theorem E on my lower bounds of g (Q = 2, 200 levels; an illustration): C′ = 4.396, 4.500, 4.548, 4.566 give c = 4.5247, 4.5524, 4.5656, 4.5700 and the rest σ = 0.076, 0.047, 0.025, 0.0096 at the last kink. This agrees with C′ < c ≤ C and ϱ = 0.
- Constants of D1, 3.3: exact rational check for K = 4, …, 59 and Q = 1.01, 1.1, 1.5, 2, 3.5, 10, 50.

## 6. The question of the sheet; novelty

(1) D1 and F1, F2 are statements about how C(Q) can be bounded; with [N] they show that C(Q) is computable with certificates from both sides. F2 gives certified lower bounds (C(2) ≥ 4.571677). No certified upper bound near these numbers is claimed in the two texts. Theorem E gives a structural formula, C = 2Q+2C²Var(φ′), for every Q; φ depends on the function g. A closed equation for C(Q) is still not known.
(2) I made no new literature search for these two texts (the one of 29 December for [N] found nothing on two-sided bounds). Finite linear certificates for a least supersolution are a standard idea; the class (C1)–(C3) and the functions F_φ are specific to this problem.

## 7. Not checked

F, Section 5 (formal derivation, "the two theorems meet"), `NOTE_*`, `constructor_E.md`, D's and F's other programs, log files. The rounding analysis of `lowcert.cpp` was read, not proved formally; for Q = 2 it is confirmed by my own program. Theorem E and Lemma E1 have been read by nobody else.

Finished 29 December 2026, 23:40 PT. Corrected 23:46 PT: the word "nonincreasing" in Theorem E (the φ constructed in Step 1 has it; the converse uses it).
