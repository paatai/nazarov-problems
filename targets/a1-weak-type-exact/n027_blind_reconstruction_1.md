Curated by Paata Ivanisvili

# N027 (b), exact Bellman function: blind reconstruction, reader 1 (Claims 3, 4, 1, 5, 6)

Started 2026-12-29 19:47 PT, last change 2026-12-29 21:00 PT. Level 1 (only the statements file `blind_inputs/n027_blind_statements.md` and the sheet were read).
No file of the target `a1-weak-type-exact` and no `n027*` file of another reader was opened.

## Status of the claims (updated after every step)

| claim | status | where |
|---|---|---|
| 3 (0) function r | PROVED | section 2 |
| 3 (a) formula for U\*, both classes of multipliers | PROVED | sections 3–8 (upper bound 5, lower bound 6–7, |ε_J| ≤ 1 in 8) |
| 3 (b) C\*(Q) = c\* | PROVED | Theorem 9.1 |
| 3 (c) affine segments | PROVED | Theorem 9.2 |
| 4 (a) | PROVED (lower bound slightly better: 2Q log(1/(1−e^{−1/Q}))) | Lemma 2.3, Prop. 10.3 |
| 4 (b), (c) | PROVED | sections 11, 12 |
| 1 (a)–(d) | PROVED (for |ε_J| ≤ 1 and for ±1) | sections 13, 14 |
| 5 | PROVED, in a stronger form: the convergence holds on all of Ω, and U^{(d)}(a,b,Q) < U\*(a,b,Q) for all 0 < a ≤ b, a < c\* (b > 2 not needed) | sections 15–19 |
| 6, formula for U and characterization of W_p | PROVED | Prop. 20.2, 21.2 |
| 6, characterization of g | FALSE AS STATED, PROVED WITH ONE MORE CONDITION: "g ≥ 0 on the ray a = b ≥ 2" must be added (counterexample without it: Prop. 21.4) | Prop. 21.3, 21.4 |

Level: 1 for all claims (no key lemmas were requested).

## 0. Idea for Claim 3

Legendre transform in s: W_t(z) = sup_s(U(z,s) − (1−t/Q)s), H_t = W_t − t + (a+b)/2. On trees with arbitrary probabilities a very
small piece may carry a finite part of the mass of ω; this gives ∂_sU(z,s) ≥ U(z′,Q)/Q for all z′ on the coordinate lines through z, i.e.
H_t(z) = H_Q(z) as soon as t > inf (Q − U(z′,Q)). This and the leaf condition H_t(b,b) ≥ b − (1+κt) determine everything. The lower
bound is a comparison principle for a linear Volterra system with these inequalities; the upper bound is a direct check of concavity in
a and in b (multipliers ±1); for |ε_J| ≤ 1 one needs in addition H_ab ≥ 0, which follows from the convexity of r.

---

# CLAIM 3

## 1. Trees, the main inequality, first properties of U

**Conventions.** κ = 1−1/Q, Q > 1. An (arbitrary) finite tree: the root is a probability space, every node J that is not a leaf is a disjoint
union of finitely many children J′ of positive probability; φ and ω > 0 are constant on the leaves; f_J = E[f|J], m_J = min_Jω;
[ω] ≤ Q means ω_J ≤ Q m_J for all nodes; ψ = ψ₀+Σ_J ε_J Σ_{J′}(φ_{J′}−φ_J)1_{J′}. z = (a,b), x = (b−a)/2, y = −(a+b)/2, so
|x| = |a−b|/2 = (a+b)/2 − min(a,b); y ≥ −|x| ⇔ min(a,b) ≤ 0; y ≥ 0 ⇔ a+b ≤ 0; x = 0 ⇔ a = b. A step of the tree moves z to points
z_j = z+(x_j−x)(−(1+ε), 1−ε): the z_j lie on one *admissible line* through z: a coordinate line if ε = ±1, a line with da·db ≤ 0 if |ε| ≤ 1.
U = U\* below is taken for one of the two classes of multipliers (ε_J = ±1, or |ε_J| ≤ 1); V = mU(z,w/m).

**Lemma 1.1.** (i) If z_j lie on an admissible line, p_j > 0, Σp_j = 1, z = Σp_jz_j, w = Σp_jw_j, m = min m_j, w ≤ Qm, m_j ≤ w_j ≤ Qm_j, then
V(z,w,m) ≥ Σp_jV(z_j,w_j,m_j) (*main inequality*). (ii) V(z,m,m) ≥ m(1_{y≥0}−|x|). (iii) If a finite function B satisfies (i) and (ii), then V ≤ B.
(iv) U(a,b,s) = U(b,a,s).
*Proof.* (i): put near-optimal trees for the data (z_j,w_j,m_j) below a new root; the root satisfies w ≤ Qm. (ii): a tree with one node.
(iii): by induction from the leaves, E[ω1_{ψ≥0}−|φ|ω | J] ≤ B(z_J,ω_J,m_J) for every node J, z_J the point of (φ_J,ψ_J). (iv): (φ,ε) → (−φ,−ε). ∎

**Lemma 1.2.** (a) −|x| ≤ U(z,s) ≤ s−|x|.
(b) U(z,s)/s does not decrease, U(z,s)−s does not increase in s.
(c) U(z,s) = s−|x| if min(a,b) ≤ 0.
(d) U is concave on λ×[1,Q] for every admissible line λ.
(e) U(z,·) is continuous on (1,Q].
(f) (*insertion of mass*) If z′ lies on an admissible line through z and 1 ≤ s < s+c ≤ Q, then U(z,s+c) ≥ U(z,s)+cU(z′,Q)/Q.
(g) U(z,s) does not decrease in s.

*Proof.* (a) Upper bound: E|φ|ω ≥ m|Eφ|, ω{ψ≥0} ≤ Eω. Lower bound: if a = b (x = 0) take φ ≡ 0; if a < b take the two leaves of the proof of (c) below
(for any sign of a): the value is ≥ −E|φ|ω = −p(N−a)/2 = −|x|. The case a > b follows from Lemma 1.1 (iv).
(b) V(z,w,m) does not increase in m: let m′ < m ≤ w ≤ Qm′ and take a tree for (z,w,m). New root with two children at the same z: with probability 1−q the
old tree with ω replaced by λω, with probability q a leaf with ω = m′, φ = x; λ = (w−qm′)/((1−q)w) ≥ 1. Root: mean w ≤ Qm′, min = m′. As q → 0 the value tends to
the old one. Since V = w·U(z,s)/s, s = w/m, this is the first statement. Second: replace ω by ω′ = min(ω,λ), m ≤ λ. Then [ω′] ≤ [ω] (if m_J ≥ λ, ω′ is constant on J;
if m_J < λ, the minimum on J is unchanged and the mean does not grow), min ω′ = m, and Eω′ takes all values in [m,w]. The value decreases by
E[(ω−ω′)(1_{ψ≥0}−|φ|)] ≤ Eω−Eω′.
(c) By (iv) let a ≤ b, a ≤ 0. If a = b, take φ ≡ 0: ψ ≡ −a ≥ 0. If a < b, take N > b, p = (b−a)/(N−a), and two leaves: (a,a) with probability 1−p, φ = 0, ψ = −a ≥ 0,
ω = (s−p)/(1−p) ≥ 1; and (a,N) with probability p, φ = (N−a)/2, ω = 1. Value ≥ (s−p)−p(N−a)/2 = s−p−|x|, p → 0 as N → ∞. With (a): equality.
(d) Main inequality with all m_j = 1.
(e) By (b) limsup_{s→Q}U(z,s) ≤ U(z,Q); by (d) U(z,·) is concave on [1,Q], so it is continuous inside and liminf_{s→Q}U(z,s) ≥ U(z,Q).
(f) For small q > 0 let z_q = z−(q/(1−q))(z′−z). Main inequality with the children (z′, c/q, c/(qQ)) of probability q and (z_q, s/(1−q), 1) of probability 1−q
(q ≤ c/Q and q ≤ 1−s/Q, so all constraints hold and the minimum is 1): U(z,s+c) ≥ cU(z′,Q)/Q+(1−q)U(z_q,s/(1−q)). The points (z_q,s/(1−q)) lie on one straight segment
starting at (z,s), on which U is concave; hence the lower limit of the last term as q → 0 is ≥ U(z,s).
(g) The point z′ = (b,b) lies on a coordinate line through z = (a,b), and U(z′,Q) ≥ 0 (φ ≡ 0). Use (f). ∎

## 2. The function r (Claim 3 (0), upper bound of Claim 4 (a))

Notation: R(m) = r(1+κm), ℓ(m) = R(m)−r(m), Φ(m) = ∫₀^m dm′/(R(m)−r(m′))², t₀ = 0, t_{k+1} = 1+κt_k. Since Q = 1+κQ, Q−t_k = κ^kQ, so t₁ = 1, t_k ↑ Q.

**Lemma 2.1.** There is exactly one continuous nondecreasing r on [0,Q) with r = 0 on [0,1] and ∫₀^m dm′/(R(m)−r(m′)) = ½, 0 < m < Q. Moreover R ∈ C¹([0,Q)),
R(m) = 2m on [0,1], and for 0 < m < Q: ℓ(m) > 0, R′ = 1/(ℓΦ) ≥ 2 (so R(m) ≥ 2m), and Φ ∈ C¹((0,Q)).

*Proof.* Let k ≥ 1 and let r be known on [0,t_k]: continuous, r = 0 on [0,1], C¹ with r′ > 0 on [1,t_k] if k ≥ 2; so r is Lipschitz on [0,t_k]. For m ∈ (0,t_k], ρ > r(m)
put G(m,ρ) = ∫₀^m dm′/(ρ−r(m′)). G is continuous and strictly decreasing in ρ, G → 0 as ρ → ∞, and G → ∞ as ρ ↓ r(m), because r(m)−r(m′) ≤ C(m−m′). So there is exactly
one R(m) ≥ r(m) with G(m,R(m)) = ½, and R(m) > r(m). As ∂_mG = 1/(ρ−r(m)), ∂_ρG = −∫₀^m(ρ−r)^{−2} < 0 are continuous, R ∈ C¹((0,t_k]) and R′ = 1/(ℓΦ) > 0. For m ≤ 1, G = m/ρ, R = 2m.
The equation forces r(1+κm) = R(m), 0 ≤ m ≤ t_k. This defines r on [1,t_{k+1}]; for k ≥ 2 it agrees with the old r on [1,t_k] by uniqueness; r is C¹ with r′ = R′/κ > 0 there. Induction gives
existence and uniqueness. ℓΦ ≤ ∫₀^m dm′/(R(m)−r(m′)) = ½, since ℓ(m) ≤ R(m)−r(m′). Φ is C¹ because R is and R(m)−r(m′) ≥ ℓ(m) > 0. ∎

**Lemma 2.2 (comparison).** Let ρ: [0,Q) → [0,∞) be nondecreasing.
(i) If ∫₀^m dm′/(ρ(1+κm)−ρ(m′)) ≤ ½ for all 0 < m < Q (1/0 = ∞), then r ≤ ρ.
(ii) If ρ = 0 on [0,1] and ∫₀^m dm′/(ρ(1+κm)−ρ(m′)) ≥ ½ for all m with ρ(1+κm) > 0 (1/0 = ∞), then r ≥ ρ.
*Proof.* Both hold on [0,t₁]. Let the claim be true on [0,t_k], m ∈ (0,t_k].
(i) ρ(1+κm) ≥ ρ(m) ≥ r(m). If ρ(1+κm) = r(m), then ρ(1+κm)−ρ(m′) ≤ r(m)−r(m′) ≤ C(m−m′) and the integral is ∞. So ρ(1+κm) > r(m), G(m,ρ(1+κm)) ≤ ∫₀^m dm′/(ρ(1+κm)−ρ(m′)) ≤ ½, hence ρ(1+κm) ≥ R(m).
(ii) If ρ(1+κm) ≤ r(m), then ρ(1+κm) ≤ R(m). If ρ(1+κm) > r(m) ≥ r(m′) ≥ ρ(m′), then ½ ≤ G(m,ρ(1+κm)), hence ρ(1+κm) ≤ R(m). ∎

**Lemma 2.3.** Let a > 1 and Σ_{n≥1}κ^n/(n−1/a) ≤ a (true for all large a, because the left side tends to −log(1−κ) = log Q as a → ∞). Then r ≤ 2Qa²/(a−1). So r is bounded, and
c\* := lim_{u→Q}r(u) satisfies 2Q ≤ c\* ≤ 2Qa²/(a−1). Moreover ∫₀^Q dm/(c\*−r(m)) ≤ ½.
*Proof.* γ = 1−1/a, c = 2Qa/γ = 2Qa²/(a−1), ρ(m) = c(1−(1−m/Q)^γ). Let q = Q−m, q′ = Q−m′; Q−(1+κm) = κq. So ρ(1+κm)−ρ(m′) = cQ^{−γ}(q′^γ−(κq)^γ). For x > κ: x^γ−κ^γ ≥ γx^{γ−1}(x−κ)
(mean value theorem). With q′ = qx, X = Q/q:
∫_q^Q dq′/(q′^γ−(κq)^γ) ≤ (q^{1/a}/γ)∫₁^X x^{1/a}dx/(x−κ) = (q^{1/a}/γ)Σ_{n≥0}κ^n∫₁^X x^{1/a−n−1}dx ≤ (q^{1/a}/γ)[a(X^{1/a}−1)+Σ_{n≥1}κ^n/(n−1/a)] ≤ (a/γ)Q^{1/a}.
Hence ∫₀^m dm′/(ρ(1+κm)−ρ(m′)) ≤ (Q^γ/c)(a/γ)Q^{1/a} = Qa/(cγ) = ½, and Lemma 2.2 (i) gives r ≤ ρ ≤ c. R(m) ≥ 2m gives c\* ≥ 2Q. Last statement: Fatou's lemma as m → Q in ½ = ∫₀^m dm′/(R(m)−r(m′)). ∎

**Consequences and notation.** R: [0,Q) → [0,c\*) is an increasing C¹ bijection; let τ be its inverse; τ(b) ≤ b/2. As r(1+κm) = R(m), the inverse of r on [1,Q) is A = 1+κτ, A(0) = 1. So a(t) = R(t), M(b) = τ(b) for b < c\*, as in the claim;
I also write τ(b) = Q for b ≥ c\*, i.e. M = τ on (0,∞). A(a) > τ(a) for a < c\*. b₁(a) := R(A(a)) > a (0 ≤ a < c\*); b₁ is increasing, ℓ(A(a)) = b₁(a)−a, and A(a) ≤ M(b) ⇔ b ≥ b₁(a). If b < c\*, then ℓ(M(b)) = b−r(M(b)).

## 3. The functions S and h

Domain 𝒟 = {0 ≤ a ≤ b, a < c\*, b > 0} = 𝒟₁∪𝒟₂, 𝒟₁ = {A(a) ≤ M(b)} = {b ≥ b₁(a)}, 𝒟₂ = {A(a) ≥ M(b)} = {b ≤ b₁(a)} (so b < c\* on 𝒟₂, and (b,b) ∈ 𝒟₂ for b < c\*; if b ≤ 2 then M(b) = b/2 ≤ 1 ≤ A(a)
and the whole segment 0 ≤ a ≤ b is in 𝒟₂). Subscripts a, b are partial derivatives (one-sided on the boundary of 𝒟).

**Lemma 3.1.** S, S_a, S_b are continuous on 𝒟, and with M = M(b):
(1) S = ½ on 𝒟₁∩𝒟₂, S ≥ ½ on 𝒟₁, S ≤ ½ on 𝒟₂; S(0,b) = b/4 for b ≤ 2, S(0,b) = 1−1/b for b ≥ 2; so S ≤ 1.
(2) S_a = −A′(a)/(b−a) on 𝒟₁, S_a = −A′(a)(b−a)/ℓ(A(a))² on 𝒟₂. So S_a ≤ 0, and S_a(b,b) = 0.
(3) S_b = ∫₀^{A(a)}dm/(b−r(m))² on 𝒟₁, S_b = Φ(M)−∫_M^{A(a)}dm/ℓ(m)² on 𝒟₂.
(4) S_bb = −2∫₀^{A(a)}dm/(b−r(m))³ on 𝒟₁; S_bb = s₂(b) := (2/ℓ(M))∫₀^M (r(M)−r(m))dm/(b−r(m))³ ≥ 0 on 𝒟₂.
(5) (I1) h+(b−a)S = b−A(a) on 𝒟₁.  (I2) h_b+(b−a)S_b = S on 𝒟₂.  In particular h_b(b,b) = S(b,b) for b < c\*.
(6) F(a,b) := (a+b)/2−h(a,b) ≥ τ(b) on 𝒟.

*Proof.* If b ∈ (0,c\*), then b = R(M), ½ = ∫₀^M dm/(b−r(m)), so both formulas for S give ½ if A(a) = M. For A(a) ≤ M: S ≥ ½; for b ≥ c\*: ∫₀^{A(a)}dm/(b−r) ≤ ∫₀^Q dm/(c\*−r) ≤ ½ (Lemma 2.3).
S(0,b): for b ≥ 2, A(0) = 1, S = 1−1/b; for b ≤ 2, M = b/2, ℓ(m) = 2m on [M,1], S = ½−(b/4)(2/b−1) = b/4. (2) follows from r(A(a)) = a; on 𝒟₁∩𝒟₂ the two values agree, because there b = b₁(a) = a+ℓ(A(a)).
(3) On 𝒟₂: S_b = M′(b)(b−r(M))/ℓ(M)²−∫_M^{A(a)}dm/ℓ², b−r(M) = ℓ(M), M′ = 1/R′(M) = ℓ(M)Φ(M). On 𝒟₁∩𝒟₂ both formulas give Φ(M).
(4) On 𝒟₂: Φ′(m) = ℓ(m)^{−2}−2R′(m)Φ₃(m), Φ₃(m) = ∫₀^m(R(m)−r)^{−3}. So S_bb = M′(b)(Φ′(M)+ℓ(M)^{−2}) = 2Φ(M)/ℓ(M)−2Φ₃(M) = (2/ℓ(M))∫₀^M (b−r(m)−ℓ(M))(b−r(m))^{−3}dm, and b−ℓ(M) = r(M).
(5) (I1): if (a,b) ∈ 𝒟₁, then (a′,b) ∈ 𝒟₁ for a′ ≤ a; at a = 0: bS(0,b) = b−1 = b−A(0); the a-derivative of the left side is (b−a)S_a = −A′(a).
(I2): h_b(a,b) = ∫₀^aS_b(a′,b)da′. Let first b ≥ 2 and a₁ ∈ [0,b) with A(a₁) = M(b). Differentiating (I1) in b at (a₁,b) (from the right): h_b+S+(b−a₁)S_b = 1, S = ½: (I2) at (a₁,b). For b ≤ 2, at a = 0:
h_b = 0, S(0,b) = b/4, S_b(0,b) = ¼. In 𝒟₂ the a-derivative of h_b+(b−a)S_b−S is (b−a)S_ab−S_a = 0, since S_ab = −A′(a)/ℓ(A(a))² by (3).
(6) F_a = ½−S. If b ≤ 2: F increases in a, F ≥ F(0,b) = b/2 = τ(b). If 2 ≤ b < c\*: F(·,b) has its minimum at a₁; there h = b−A(a₁)−(b−a₁)/2 by (I1), so F = A(a₁) = τ(b).
If b ≥ c\*: F does not increase in a ∈ [0,c\*), and by (I1) F(a,b) = A(a)+(b−a)(S−½) ≥ A(a). So F(a,b) ≥ sup_{a′<c\*}A(a′) = Q = τ(b). ∎

## 4. The functions H_t

For 0 ≤ t < Q, α = R(t), 0 < a ≤ b, c = min(a,α): H_t(a,b) = h(c,b)+(a−c)S(c,b), H_t(b,a) = H_t(a,b). Let N_t = H_t on {a,b > 0} and N_t(a,b) = min(a,b) if min(a,b) ≤ 0 (N_t is continuous on ℝ²).

**Lemma 4.1.** N_t is concave in a and concave in b, N_t ∈ C¹ in {0 < a < b}, and for a < b: N_a = S(c,b), N_b = h_b(c,b)+(a−c)S_b(c,b), and N_b ≤ N_a at a = b (limits from a < b).
*Proof.* By symmetry consider a ↦ N_t(a,b) with b fixed; if b ≤ 0 it is min(a,b). Let b > 0. For a ≤ 0 the slope is 1. For 0 < a < b the slope is S(min(a,α),b), it does not increase (S_a ≤ 0) and is ≤ S(0,b) ≤ 1.
For a > b let c = min(b,α); N_t(a,b) = g(a) := h(c,a)+(b−c)S(c,a), c ≤ b < a. If (c,a) is inside 𝒟₂, then h_b = S−(b−a)S_b (I2) gives h_bb(c,a) = −(a−c)s₂(a), so g″ = −(a−c)s₂(a)+(b−c)s₂(a) = −(a−b)s₂(a) ≤ 0. If (c,a) is
inside 𝒟₁, then by (I1) g(a) = a−A(c)−(a−b)S(c,a), g″ = −2S_b(c,a)−(a−b)S_bb(c,a) = −2∫₀^{A(c)}(b−r(m))(a−r(m))^{−3}dm ≤ 0, since r(m) ≤ r(A(c)) = c ≤ b. g′ is continuous (Lemma 3.1), so g is concave. At a = b: the slope from the right is
g′(b) = h_b(c,b)+(b−c)S_b(c,b); if (c,b) ∈ 𝒟₂ this is S(c,b) by (I2); if (c,b) ∈ 𝒟₁ it is 1−S(c,b) by (I1), and 1−S ≤ S there. The slope from the left is S(c,b). So the slopes do not increase, and the last statement is the same inequality. ∎

**Lemma 4.2.** (i) H_t(b,b) ≥ b−(1+κt), with equality for b ≥ R(1+κt); H_t(a,b) ≥ min(a,b)−(1+κt). (ii) H_t ≥ 0, S ≥ 0.
(iii) For fixed a, b > 0 t ↦ H_t(a,b) is nonincreasing, convex, Lipschitz with constant κ, and constant for t ≥ τ(min(a,b)). So H_Q = lim_{t→Q}H_t exists, H_Q = h if min(a,b) < c\*, and N_Q is concave in a and in b.
(iv) H_t(a,b) ≤ (a+b)/2−t for t ≤ τ(min(a,b)).  (v) H_Q(a,b) ≤ (a+b)/2−τ(max(a,b)).

*Proof.* (i) Let b ≥ α. If b ≥ b₁(α) = R(1+κt), (I1) gives H_t(b,b) = b−A(α), A(α) = 1+κt. If α ≤ b < b₁ := b₁(α), then for β ∈ (b,b₁) by (I2) (d/dβ)H_t(β,β) = h_b+S+(β−α)S_b = 2S(α,β) ≤ 1, so
H_t(b,b) ≥ H_t(b₁,b₁)−(b₁−b) = b−(1+κt). If b < α: H_t(b,b) = h(b,b) = H_{τ(b)}(b,b) ≥ b−(1+κτ(b)) ≥ b−(1+κt). For a < b: N_t(·,b) is concave on [0,b], ≥ −(1+κt) at 0, ≥ b−(1+κt) at b.
(ii) N_t(·,b) is concave on ℝ and by (i) bounded below as a → ∞; so it does not decrease, S ≥ 0, H_t ≥ N_t(0,b) = 0.
(iii) Let a ≤ b. If R(t) ≥ a, H_t(a,b) = h(a,b). If α = R(t) < a: ∂_αH_t = (a−α)S_a(α,b), and A′(α)dα/dt = κ, so ∂_tH_t(a,b) = −κμ(α), where μ(α) = (a−α)/(b−α) on 𝒟₁, μ(α) = (a−α)(b−α)/ℓ(A(α))² on 𝒟₂.
μ is continuous, μ ≥ 0, and μ does not increase in α ∈ [0,min(a,c\*)): (a−α)/(b−α) does not increase; on 𝒟₂ μ = ((a−α)/(b−α))·((b−α)/ℓ(A(α)))² and ℓ(A(α))/(b−α) = 1+(b₁(α)−b)/(b−α) does not decrease, because b₁(α)−b ≥ 0 and b₁ increases.
At α = 0: μ ≤ 1 (on 𝒟₂, b ≤ 2 = ℓ(1)). So −κ ≤ ∂_tH_t ≤ 0 and ∂_tH_t does not decrease. Also μ → 0 as α → a, if a < c\*; so H_t is convex in t on [0,Q).
(iv) Let a ≤ b, α = R(t) ≤ a. The function a′ ↦ (a′+b)/2−H_t(a′,b) is affine on [α,b]. At a′ = α it is F(α,b) ≥ τ(b) ≥ t. At a′ = b it is b−H_t(b,b): on 𝒟₁ it is 1+κt ≥ t; on 𝒟₂ S(α,b) ≤ ½, so it is ≥ b−h(α,b)−(b−α)/2 = F(α,b) ≥ t. (t = Q: limit.)
(v) If min(a,b) < c\*, this is Lemma 3.1 (6); if min(a,b) ≥ c\*, let t → Q in (iv). ∎

## 5. Upper bound

Û(z,s) := min_{0≤t≤Q}[s(1−t/Q)+t−(a+b)/2+N_t(z)], z ∈ ℝ², 1 ≤ s ≤ Q. If min(a,b) ≤ 0, the bracket is s−|x|+t(1−s/Q), so Û = s−|x|. If a, b > 0, Û is the right side of Claim 3 (a).
A minimizer can be chosen with t ≤ τ(min(a,b)) if a, b > 0 (Lemma 4.2 (iii)), and t = 0 if min(a,b) ≤ 0.

**Proposition 5.1.** Suppose that N_t is concave on every admissible line, for every t ∈ [0,Q]. Then U\* ≤ Û. In particular U\* ≤ Û for multipliers ±1 (Lemmas 4.1, 4.2 (iii)).

*Proof.* I check (i), (ii) of Lemma 1.1 for B(z,w,m) = mÛ(z,w/m).
(ii) If min(a,b) ≤ 0, Û(z,1) = 1−|x|. If a, b > 0 (so y < 0), Lemma 4.2 (i) gives for every t: 1−t/Q+t−(a+b)/2+H_t ≥ 1+κt−(a+b)/2+min(a,b)−(1+κt) = −|x|.
(i) *Step 1: Û(z,s)/s does not decrease in s.* Clear if min(a,b) ≤ 0. If a, b > 0, then Û/s = min over t ∈ [0,τ(min(a,b))] of (1−t/Q)+(t−(a+b)/2+H_t(z))/s, and the last numerator is ≤ 0 by Lemma 4.2 (iv).
*Step 2: let z, z′ lie on an admissible line, t ≤ τ(min(a,b)) if min(a,b) > 0, t = 0 if min(a,b) ≤ 0. Then Û(z′,Q) ≤ Q−t.* If z′ = (a′,b′) has a′, b′ > 0, then Û(z′,Q) = Q−(a′+b′)/2+H_Q(z′) ≤ Q−τ(max(a′,b′)) by Lemma 4.2 (v); this
is ≤ Q, and if a, b > 0, then (a′−a)(b′−b) ≤ 0 implies a′ ≥ a or b′ ≥ b, so max(a′,b′) ≥ min(a,b) and τ(max(a′,b′)) ≥ t. If min(a′,b′) ≤ 0, then Û(z′,Q) = Q−|x′| ≤ Q; and if a, b > 0, say a′ ≤ 0 < a, then b′ ≥ b and
|x′| = (b′−a′)/2 ≥ b/2 ≥ τ(b) ≥ t (τ(b) ≤ b/2 for b < c\*, and b/2 ≥ c\*/2 ≥ Q for b ≥ c\*).
*Step 3.* Let z = Σp_jz_j, w = Σp_jw_j, min m_j = 1 (homogeneity), w ≤ Q, w_j ≤ Qm_j, all z_j on the admissible line λ. Let t be a minimizer for Û(z,w) as above, W(z′) = t−(a′+b′)/2+N_t(z′), and let L be an affine function on λ with
L ≥ W, L(z) = W(z). I claim that m_jÛ(z_j,w_j/m_j) ≤ w_j(1−t/Q)+L(z_j) for all j. If w_j ≤ Q, then by Step 1 (m_j ≥ 1) m_jÛ(z_j,w_j/m_j) ≤ Û(z_j,w_j) ≤ w_j(1−t/Q)+W(z_j). If w_j > Q, then m_j ≥ w_j/Q, and by Steps 1 and 2
m_jÛ(z_j,w_j/m_j) ≤ (w_j/Q)Û(z_j,Q) = Û(z_j,Q)+(w_j/Q−1)Û(z_j,Q) ≤ Q(1−t/Q)+W(z_j)+(w_j/Q−1)(Q−t) = w_j(1−t/Q)+W(z_j).
Summation with the weights p_j gives Σp_jB(z_j,w_j,m_j) ≤ w(1−t/Q)+W(z) = Û(z,w) = B(z,w,1). ∎

## 6. Lower bound: the inequalities

Here U = U\* for multipliers ±1 (the other class is larger). For 0 ≤ t ≤ Q, z ∈ ℝ²:
w_t(z) = sup_{1≤s≤Q}[U(z,s)−(1−t/Q)s], Ñ_t(z) = w_t(z)−t+(a+b)/2, k(z) = U(z,Q)−Q+(a+b)/2, T(z) = inf{(a′+b′)/2−k(z′) : z′ on a coordinate line through z}.

**Lemma 6.1.** (F1) Ñ_t and k are concave in a and concave in b, symmetric, and continuous in {a,b > 0}. (F2) Ñ_t = k = min(a,b) if min(a,b) ≤ 0. (F3) Ñ_t(z) ≥ min(a,b)−(1+κt).
(F4) t ↦ Ñ_t(z) is nonincreasing and Lipschitz with constant κ. (F5) Ñ_t ≥ k, and Ñ_t(z) = k(z) if t > T(z). (F6) 0 ≤ k ≤ min(a,b) if a, b > 0.
*Proof.* (F1) If z = θz₁+(1−θ)z₂ on a coordinate line and s₁, s₂ are nearly optimal for z₁, z₂, then U(z,θs₁+(1−θ)s₂) ≥ θU(z₁,s₁)+(1−θ)U(z₂,s₂) (Lemma 1.2 (d)). Functions that are concave in each variable and locally bounded (Lemma 1.2 (a))
are locally Lipschitz. (F2) Lemma 1.2 (c): sup_s[ts/Q]−|x| = t−|x|. (F3) U(z,1) ≥ −|x| gives w_t ≥ −|x|−(1−t/Q). (F4) Ñ_t(z)−(a+b)/2 = sup_s[U(z,s)−s−t(1−s/Q)], 0 ≤ 1−s/Q ≤ κ.
(F5) s = Q gives Ñ_t ≥ k. Let t > T(z): there is z′ on a coordinate line through z with (a′+b′)/2−k(z′) = Q−U(z′,Q) < t, i.e. U(z′,Q)/Q > 1−t/Q. By Lemma 1.2 (f), U(z,s)−(1−t/Q)s increases in s ∈ [1,Q], so the supremum is attained at s = Q
and w_t(z) = U(z,Q)−Q+t. (F6) U ≤ s−|x|, so k ≤ min(a,b). By U ≥ −|x|, k(a,b) ≥ min(a,b)−Q; so the concave function k(·,b) is bounded below as a → ∞, hence nondecreasing, and k(0,b) = 0. ∎

**Lemma 6.2.** T(a,b) ≤ τ(min(a,b)) if a, b > 0, min(a,b) < c\*. Hence Ñ_t(a,b) = k(a,b) if 0 ≤ t < Q and 0 < min(a,b) ≤ R(t). Moreover k(b,b) ≥ b−A(b) for 0 < b < c\*.
*Proof.* Let T₁(b) = inf_{a′}[(a′+b)/2−k(a′,b)]; by symmetry T(a,b) ≤ min(T₁(a),T₁(b)). I show T₁ ≤ τ on (0,R(t_j)] by induction on j ≥ 1. For b ≤ R(1) = 2 take a′ = 0: T₁(b) ≤ b/2 = τ(b). Let it be true for j, let R(t_j) < b ≤ R(t_{j+1}), n = τ(b) ∈ (t_j,t_{j+1}],
a₁ = r(n) = R((n−1)/κ) ≤ R(t_j); a₁ < R(n) = b. Let 0 < a < a₁, t > τ(a). For a₂ near a, T(a₂,b) ≤ T₁(a₂) ≤ τ(a₂) < t, so Ñ_t(·,b) = k(·,b) near a. As Ñ_t(·,b) is concave, k(a,b)+(b−a)k_a(a+,b) ≥ Ñ_t(b,b) ≥ b−(1+κt). With t ↓ τ(a):
k(a,b)+(b−a)k_a(a+,b) ≥ b−A(a), 0 < a < a₁.
So the right derivative of the locally Lipschitz function k(a,b)/(b−a) is ≥ (b−A(a))/(b−a)², while the derivative of h(a,b)/(b−a) is equal to (b−A(a))/(b−a)² for a ≤ a₁ by (I1) (A(a) ≤ A(a₁) = n = M(b)). Both functions vanish at a = 0. So k(a₁,b) ≥ h(a₁,b), and
T₁(b) ≤ (a₁+b)/2−h(a₁,b) = n = τ(b) (proof of Lemma 3.1 (6)). As R(t_j) ↑ c\*, T₁ ≤ τ on (0,c\*).
If t > τ(min(a,b)), then Ñ_t(a,b) = k(a,b) by (F5); for t = τ(min(a,b)) use (F4). The last statement: k(b,b) = Ñ_{τ(b)}(b,b) ≥ b−(1+κτ(b)). ∎

**Lemma 6.3.** For 0 ≤ a < b, a < c\* let D̃(a,b) = Ñ_{τ(a)}(b,b) (τ(0) = 0). Then
(6.1) k(a,b) ≥ (b−a)∫₀^a D̃(a′,b)da′/(b−a′)²;  (6.2) D̃(a,b)/(b−a)² ≥ D̃(a,b′)/(b′−a)²+∫_b^{b′}2k(a,β)dβ/(β−a)³ for b < b′;  (6.3) D̃(a,b) ≥ b−A(a).
*Proof.* (6.3) is (F3). (6.1): as in the last proof, for t > τ(a), a > 0: k(a,b)+(b−a)k_a(a+,b) ≥ Ñ_t(b,b) → D̃(a,b) as t ↓ τ(a); so the right derivative of k(a,b)/(b−a) is ≥ D̃(a,b)/(b−a)². D̃ does not increase in a (F4), so it is measurable.
(6.2): t = τ(a), δ > 0, x = b−a. By concavity in the first variable on [a,b+δ] and in the second variable on [a,b+δ]:
Ñ_t(b,b) ≥ [δÑ_t(a,b)+xÑ_t(b+δ,b)]/(x+δ), Ñ_t(b+δ,b) ≥ [δÑ_t(b+δ,a)+xÑ_t(b+δ,b+δ)]/(x+δ). Here Ñ_t(a,b) = k(a,b), Ñ_t(b+δ,a) = k(a,b+δ) (Lemma 6.2; both are 0 if a = 0). Division by x² gives
Ñ_t(b,b)/x² ≥ Ñ_t(b+δ,b+δ)/(x+δ)²+δ[k(a,b)/(x²(x+δ))+k(a,b+δ)/(x(x+δ)²)]. Sum over a partition of [b,b′] and let the mesh tend to 0 (k is continuous). ∎

## 7. Lower bound: comparison, and the formula for multipliers ±1

**Lemma 7.1.** For 0 ≤ a < b, a < c\* let D(a,b) = H_{τ(a)}(b,b) = h(a,b)+(b−a)S(a,b). Then (7.1) h(a,b) = (b−a)∫₀^a D(a′,b)da′/(b−a′)²; (7.2) D(a,b)/(b−a)² = D(a,b₁(a))/(b₁(a)−a)²+∫_b^{b₁(a)}2h(a,β)dβ/(β−a)³ for b ≤ b₁(a);
(7.3) D(a,b) = b−A(a) for b ≥ b₁(a).
*Proof.* ∂_a(h/(b−a)) = [(b−a)S+h]/(b−a)². For b < b₁(a), D_b = h_b+S+(b−a)S_b = 2S by (I2), so ∂_b(D/(b−a)²) = 2S/(b−a)²−2D/(b−a)³ = −2h/(b−a)³. (7.3) is (I1). ∎

**Proposition 7.2.** k ≥ h on {0 < a ≤ b, a < c\*} and D̃ ≥ D on {0 ≤ a < b, a < c\*}.
*Proof.* Let e = h−k, E = D−D̃. From (6.1)–(6.3), (7.1)–(7.3):
(7.4) e(a,b) ≤ (b−a)∫₀^a E(a′,b)da′/(b−a′)²; (7.5) E(a,b) ≤ (b−a)²∫_b^{b₁(a)}2e(a,β)dβ/(β−a)³ for b < b₁(a); (7.6) E(a,b) ≤ 0 for b ≥ b₁(a).
Fix a₀ ∈ (0,c\*). K = {0 ≤ a ≤ a₀, a ≤ b ≤ b₁(a)} is compact, e is continuous on K, e(0,b) = 0 (0 ≤ h, k ≤ a). Let σ = max_K e and suppose σ > 0. By (7.5), (7.6), for a ≤ a₀, b > a: E(a,b) ≤ σ(b−a)²[(b−a)^{−2}−(b₁(a)−a)^{−2}]₊ ≤ σ. By (7.4)
(7.7) e(a,b) ≤ σ(b−a)[(b−a)^{−1}−b^{−1}] = σa/b for 0 < a < b, a ≤ a₀.
So e < σ for a < b, and the maximum is attained at a point (a\*,a\*), 0 < a\* ≤ a₀. Consider e(·,a\*) near a\*, where h, k (and so e) are extended by symmetry. By (7.7) (e(a\*,a\*)−e(a,a\*))/(a\*−a) ≥ σ/a\* for a < a\*, so the left derivative at a\* is ≥ σ/a\* > 0.
The function h(·,a\*) is differentiable at a\*: its left derivative is S(a\*,a\*), its right derivative is h_b(a\*,a\*), and they are equal by (I2). The function k(·,a\*) is concave on ℝ. So the right derivative of e(·,a\*) at a\* is ≥ the left derivative ≥ σ/a\* > 0, and
e(a\*,a\*+δ) = e(a\*+δ,a\*) > σ for small δ > 0. But (a\*,a\*+δ) ∈ K: contradiction. So e ≤ 0 on K; by (7.5), (7.6) E ≤ 0 for all a ≤ a₀, b > a; by (7.4) e ≤ 0 for all a ≤ a₀, b > a. a₀ is arbitrary. ∎

**Theorem 7.3.** U\* = Û for multipliers ±1. Moreover Ñ_t = N_t for all t ∈ [0,Q].
*Proof.* *Step 1: Ñ_t ≥ N_t.* It is enough to take a ≤ b, a > 0, t < Q (for t = Q use (F4) and Lemma 4.2 (iii)). Let α = R(t). If a ≤ α: Ñ_t(a,b) = k(a,b) ≥ h(a,b) = H_t(a,b). If a > α: Ñ_t(·,b) is concave on [α,b], so
Ñ_t(a,b) ≥ [(b−a)k(α,b)+(a−α)D̃(α,b)]/(b−α) ≥ [(b−a)h(α,b)+(a−α)D(α,b)]/(b−α) = h(α,b)+(a−α)S(α,b) = H_t(a,b) (k(0,b) = 0 = h(0,b) if α = 0).
*Step 2: U ≥ Û.* If min(a,b) ≤ 0, both are s−|x|. Let a, b > 0. For 1 < s < Q let p be a supergradient of the concave function U(z,·) at s. By Lemma 1.2 (b), (g) 0 ≤ p ≤ 1; so p = 1−t/Q, 0 ≤ t ≤ Q, and
U(z,s) = ps+w_t(z) = s(1−t/Q)+t−(a+b)/2+Ñ_t(z) ≥ Û(z,s). For s = Q use Lemma 1.2 (e) and the continuity of Û in s. For s = 1: ν(z) = U(z,1)−1+(a+b)/2 is concave in a and in b, equal to min(a,b) if min(a,b) ≤ 0, and
≥ min(a,b)−1. The argument for (6.2) with k = 0, a = 0 gives ν(b,b)/b² ≥ ν(2,2)/4 ≥ ¼ for b ≤ 2; so ν(b,b) ≥ bS(0,b) for all b > 0 and ν(a,b) ≥ (a/b)ν(b,b) ≥ aS(0,b) = H₀(a,b) for a ≤ b. So U(z,1) ≥ 1−(a+b)/2+H₀(z) ≥ Û(z,1).
*Step 3.* With Proposition 5.1: U = Û. By the definition of Û: U(z,s)−(1−t/Q)s ≤ t−(a+b)/2+N_t(z), i.e. Ñ_t ≤ N_t. ∎

## 8. Multipliers |ε_J| ≤ 1

**Lemma 8.1.** (i) R′ does not decrease on [0,Q), and R″ > 0 on (1,Q). So R and r are convex. (ii) Φ(m) > ∫_m^{1+κm}dm′/ℓ(m′)² for 0 < m < Q. (iii) S_b ≥ 0 on 𝒟, and S_b(c,c) > 0 for 0 < c < c\*.
*Proof.* (i) Let m ∈ (0,Q), m ≠ 1, ℓ = ℓ(m), Φ = Φ(m), z(s) = R(m)−r(m−s) for 0 ≤ s ≤ m; z(0) = ℓ, z′(s) = r′(m−s) (r′ = 0 on [0,1)), Φ = ∫₀^m z^{−2}, Φ₃ = ∫₀^m z^{−3}. From R′ = 1/(ℓΦ), ℓ′ = R′−r′, Φ′ = ℓ^{−2}−2R′Φ₃ one gets
R″(m)ℓ²Φ³ = r′(m)Φ²−(2/ℓ)(Φ−ℓΦ₃) = r′(m)Φ²−(2/ℓ)∫₀^m (z−ℓ)z^{−3}ds. Here Φ² = ∫₀^m 2z(σ)^{−2}∫₀^σ z(s)^{−2}ds dσ and (z(σ)−ℓ)/(ℓz(σ)) = 1/ℓ−1/z(σ) = ∫₀^σ z′(s)z(s)^{−2}ds. Hence
(8.1) R″(m)ℓ²Φ³ = ∫₀^m 2z(σ)^{−2}∫₀^σ [r′(m)−r′(m−s)]z(s)^{−2}ds dσ.
If r′ does not decrease on [0,t_k] (true for k = 1), then R″ ≥ 0 on (0,t_k], so r′(1+κm) = R′(m)/κ does not decrease on [1,t_{k+1}], and r′ = 0 on [0,1). By induction r′, R′ do not decrease. For m > 1, r′(m) ≥ 2/κ > 0 = r′(m′), m′ < 1, so (8.1) gives R″(m) > 0.
(ii) Let m₁ = 1+κm, m′ = (1−θ)m+θm₁, 0 < θ < 1. By convexity R(m′) ≥ R(m)+θ(m₁−m)R′(m), r(m′) ≤ (1−θ)r(m)+θr(m₁) = (1−θ)r(m)+θR(m), so ℓ(m′) ≥ (1−θ)ℓ(m)+θ(m₁−m)R′(m); the inequality is strict for m′ > 1, and m₁ > 1. Since ∫₀¹dθ/((1−θ)A+θB)² = 1/(AB),
∫_m^{m₁}dm′/ℓ(m′)² < (m₁−m)/(ℓ(m)(m₁−m)R′(m)) = 1/(ℓ(m)R′(m)) = Φ(m).
(iii) On 𝒟₁ see Lemma 3.1 (3). On 𝒟₂, S_bb = s₂(b) ≥ 0, so S_b(a,b) ≥ S_b(a,a) for a ≤ b ≤ b₁(a), a > 0 (and S_b(0,b) = ¼ for b ≤ 2). By Lemma 3.1 (3) S_b(c,c) = Φ(m)−∫_m^{1+κm}dm′/ℓ² with m = τ(c), which is > 0 by (ii). ∎

*Remark (another proof of S_b(c,c) ≥ 0).* Replacing (φ,ψ) by (cφ,cψ) one sees that U\*(c,c,Q) = sup{E[ω1_{ψ≥0}]−cE|φ|ω : Eφ = 0, ψ₀ = −1, Eω = Q, min ω = 1} is convex in c. By Theorem 7.3 it is Q−c+h(c,c), and (d/dc)²h(c,c) = 2S_b(c,c).

**Theorem 8.2.** N_t is concave on every line with da·db ≤ 0, 0 ≤ t ≤ Q. Hence U\* = Û also for multipliers |ε_J| ≤ 1. (This is Claim 3 (a).)
*Proof.* Let t < Q (t = Q: limit), direction (1,−λ), λ > 0. In {min(a,b) ≤ 0} N_t = min(a,b) is concave. In {0 < a < b}, N_t is C¹ (Lemma 4.1), and with c = min(a,α):
N_aa ≤ 0, N_bb ≤ 0 (Lemma 4.1), N_ab = S_b(c,b) ≥ 0 off the curves a = α, A(c) = M(b). (N_a = S(c,b); on {a > α} N_ab = S_b(α,b).) So the second derivative N_aa−2λN_ab+λ²N_bb along the line is ≤ 0. A line of negative slope meets the vertical line a = α, the graph of
the increasing function b = b₁(a) and the horizontal line b = b₁(α) at most once each, and the derivative along the line is continuous there. The region {0 < b < a} is symmetric.
*Crossing the diagonal* at (b,b), b > 0: let p = N_a, q = N_b be the limits from {a < b}; from {a > b} they are q, p. The derivative along the line changes from p−λq to q−λp; the difference is (1+λ)(q−p) ≤ 0 (Lemma 4.1).
*Crossing the axis* a = 0, b > 0: the derivative changes from 1 to S(0,b)−λ·0 ≤ 1 (N_b(0+,b) = 0). The axis b = 0 is symmetric; a line through the origin stays in {min(a,b) ≤ 0}.
So N_t is concave on the line. Proposition 5.1 gives U\* ≤ Û for |ε_J| ≤ 1, and U\* for |ε_J| ≤ 1 is ≥ U\* for ±1, which is Û. ∎

## 9. Claim 3 (b), (c)

**Theorem 9.1.** C\*(Q) = c\*.
*Proof.* (φ,ψ) → (λφ,λψ), λ > 0, does not change the set {ψ ≥ 0}. So C\*(Q) is the infimum of all C > 0 such that E[ω1_{ψ≥0}] ≤ E|φ|ω for all trees with ψ₀ = −C (if x₃ = 0, then φ ≡ 0 and 𝐁 = 0 for x₂ < 0). Let a+b = 2C, C ≥ c\*. If min(a,b) ≤ 0, then |x| ≥ |y| = C ≥ 2Q and
U\* = s−|x| < 0. If 0 < a ≤ b, then b ≥ c\*, and by Lemma 1.2 (g) and Lemma 4.2 (v) U\*(z,s) ≤ U\*(z,Q) = Q−(a+b)/2+H_Q(z) ≤ Q−τ(b) = 0. So C\*(Q) ≤ c\*. If C < c\*, then by Lemma 6.2 U\*(C,C,Q) = Q−C+h(C,C) ≥ Q−A(C) > 0; so there is a tree with ψ₀ = −C and
E[ω1_{ψ≥0}] > E|φ|ω; here E|φ|ω > 0, since φ ≡ 0 would give ψ ≡ −C < 0. So C\*(Q) > C. ∎

**Theorem 9.2.** Let 0 ≤ α < b, α < c\*. On the segment from (α,b,Q) to (b,b,s₁) in the plane b = const, U\* is affine, where s₁ = 1 if A(α) ≤ M(b), s₁ = Q−(Q−1)(b−α)²/ℓ(A(α))² if A(α) ≥ M(b).
*Proof.* t = τ(α), α ≤ a ≤ b. The points of the segment are (a,b,s) with Q−s = (Q−1)μ_a(α), μ_a(α) = (a−α)/(b−α), resp. (a−α)(b−α)/ℓ(A(α))². The function G(t′) = t′(1−s/Q)+H_{t′}(a,b) is convex in t′ ∈ [0,Q), and for a > α its derivative at t′ = t is
(1−s/Q)−κμ_a(α) = 0 (Lemma 4.2 (iii); κQ = Q−1). So t′ = t is a minimizer; for a = α, s = Q, G(t′) = H_{t′}(α,b) is constant for t′ ≥ t, and t is a minimizer again. Hence U\*(a,b,s) = s(1−t/Q)+t−(a+b)/2+h(α,b)+(a−α)S(α,b) on the segment. ∎ (α = 0, b → 0 trivial.)

---

# CLAIM 4

By Theorem 9.1 C\*(Q) = c\*. The upper bound of (a) is Lemma 2.3.

## 10. Two properties of r, and the lower bound of (a)

**Lemma 10.1.** R(m)/m does not decrease on (0,Q). Hence R(m) ≤ c\*m/Q, r(m) ≤ c\*(m−1)/(Q−1) for 1 ≤ m < Q, and r(m)/(m−1) = R(m₂)/(κm₂), m₂ = (m−1)/κ, does not decrease on (1,Q).
*Proof.* Let 0 < λ < 1. I show r(λm) ≤ λr(m) for m ≤ t_k by induction; for k = 1 both sides are 0. Let it hold for m ≤ t_k, and let m ≤ t_k. Then λR(m) > λr(m) ≥ r(λm), and
½ = ∫₀^m dm′/(R(m)−r(m′)) = ∫₀^{λm} dm″/(λR(m)−λr(m″/λ)) ≥ ∫₀^{λm} dm″/(λR(m)−r(m″)), so R(λm) ≤ λR(m). For m̂ = 1+κm: if λm̂ ≤ 1, r(λm̂) = 0; if λm̂ > 1, then λm̂ = 1+κm₃ with m₃ = λm−(1−λ)/κ < λm, so
r(λm̂) = R(m₃) ≤ R(λm) ≤ λR(m) = λr(m̂). So the claim holds for m ≤ t_{k+1}. As a by-product R(λm) ≤ λR(m) for all m < Q. ∎

**Lemma 10.2.** c\*/2 = ∫₀^Q log[(c\*−r(m))/ℓ(m)]dm.
*Proof.* c\*/2 = ∫₀^Q R′(m)∫₀^m dm′/(R(m)−r(m′)) dm = ∫₀^Q dm′∫_{m′}^Q R′(m)dm/(R(m)−r(m′)) = ∫₀^Q log[(c\*−r(m′))/(R(m′)−r(m′))]dm′ (Tonelli). ∎

**Proposition 10.3.** C\*(Q) ≥ 2Q log(1/(1−e^{−1/Q})) > 2Q log Q.
*Proof.* w(m) = c\*−r(m), L = log(c\*/w) ≥ 0, L = 0 on [0,1]. By Lemma 10.1 w(m) ≥ c\*(Q−m)/(Q−1) on [1,Q), so ∫₁^Q L ≤ ∫₁^Q log((Q−1)/(Q−m))dm = Q−1. As ℓ(m) = w(m)−w(1+κm), the integrand in Lemma 10.2 is f(λ(m)), f(λ) = −log(1−e^{−λ}),
λ(m) = log(w(m)/w(1+κm)) = L(1+κm)−L(m) > 0, and ∫₀^Q λ(m)dm = (1/κ−1)∫₁^Q L = (1/(Q−1))∫₁^Q L ≤ 1. f is convex and decreasing, so by Jensen's inequality c\*/(2Q) ≥ f(1/Q) = −log(1−e^{−1/Q}) > log Q (1−e^{−x} < x). ∎

## 11. Claim 4 (b): Q → ∞

**Lemma 11.1.** (i) c\* ≤ 2Q(log Q+4) for all Q > 1. (ii) r(m) ≥ 2(1+log m₀)(m−m₀) for 4 ≤ m₀ < Q, m₀ ≤ m < Q. (iii) ℓ(m) ≥ (1−m/Q)·max{2, r(m)/m} for 1 < m < Q.
*Proof.* (i) For a ≥ 2, Σκ^n/(n−1/a) ≤ Σκ^n/n+a^{−1}Σ_{n≥1}1/(n(n−½)) = log Q+(4 log 2)/a. So a = log Q+2 is admissible in Lemma 2.3 (4 log 2 < 4), and a²/(a−1) = a+1+1/(a−1) ≤ log Q+4.
(ii) C = 2(1+log m₀), ρ(m) = C(m−m₀)₊. Let x = 1+κm−m₀ > 0. If m ≥ m₀, then ∫₀^m dm′/(ρ(1+κm)−ρ(m′)) = C^{−1}[m₀/x+log(x/(1−m/Q))] ≥ C^{−1}min_x(m₀/x+log x) = C^{−1}(1+log m₀) = ½. If m < m₀, then x < 1, m > m₀−1 ≥ 1+log m₀, and the integral is
m/(Cx) ≥ ½. By Lemma 2.2 (ii), r ≥ ρ. (iii) ℓ(m) = ∫_m^{1+κm}r′, r′ = R′(m₂)/κ ≥ 2 (Lemma 2.1), and r′(m) ≥ r(m)/(m−1) because r(m)/(m−1) does not decrease; for the same reason r(m′)/(m′−1) ≥ r(m)/m for m′ ≥ m. The interval has length 1−m/Q. ∎

**Proposition 11.2.** C\*(Q) = 2Q log Q+o(Q), Q → ∞.
*Proof.* Lower bound: 10.3. Upper bound: put δ = 1/log Q and split the integral of Lemma 10.2.
[0,1]: ∫₀¹log(c\*/(2m))dm = O(log Q). [1,δQ]: ℓ ≥ 2(1−δ) ≥ 1, contribution ≤ δQ log c\* ≤ δQ log Q+δQ log(2 log Q+8) = δQ log Q+o(Q).
[δQ,Q): by Lemma 11.1 (ii) with m₀ = m/log Q (≥ 4 for large Q) and (i), for m ≥ δQ: r(m)Q/(c\*m) ≥ (log Q−2 log log Q)(1−1/log Q)/(log Q+4) =: 1−δ′, δ′ → 0. The function (c\*−r)/(r/m) decreases in r, so with x = m/Q and (iii)
(c\*−r(m))/ℓ(m) ≤ (c\*−(1−δ′)c\*x)/((1−x)(1−δ′)c\*/Q) = (Q/(1−δ′))(1+δ′x/(1−x)). So the contribution is ≤ (1−δ)Q[log Q+log(1/(1−δ′))]+Q∫₀¹log(1+δ′x/(1−x))dx = (1−δ)Q log Q+o(Q)
(dominated convergence with the majorant log(1/(1−x))). The sum is Q log Q+o(Q) = upper bound for c\*/2. ∎

## 12. Claim 4 (c): Q → 1+

**Proposition 12.1.** C\*(Q) = 2Q+(2+o(1))(Q−1)log(1/(Q−1)), Q → 1+.
*Proof.* Let ε = Q−1, κ = ε/Q; κ ~ ε, log(1/κ) ~ log(1/ε).
*Lower bound.* By Lemma 2.3, r(1+κy) = R(y) ≥ 2y and r = 0 on [0,1]:
½ ≥ ∫₀^Q dm/(c\*−r(m)) = 1/c\*+κ∫₀^Q dy/(c\*−R(y)) ≥ 1/c\*+κ∫₀^Q dy/(c\*−2y) = 1/c\*+(κ/2)log(c\*/(c\*−2Q)) (so c\* > 2Q). Let X = c\*−2Q. As ½−1/c\* = (c\*−2)/(2c\*), c\* ≥ 2: 2κ log(2/X) ≤ κc\*log(c\*/X) ≤ c\*−2 = X+2ε.
If X ≤ (2−η)ε log(1/ε) for a sequence ε → 0 and some η > 0, then log(2/X) ≥ (1−o(1))log(1/ε) and (2−o(1))ε log(1/ε) ≤ (2−η)ε log(1/ε)+2ε, a contradiction. So liminf X/(ε log(1/ε)) ≥ 2.
*Upper bound.* Let η > 0, B = (2+η)κ log(1/κ). Define ρ = 0 on [0,1], ρ(1+κy) = 2y for 0 ≤ y ≤ 1, ρ(1+κy) = 2Q+B+κ(1−(p_y/κ)^{1/2}) for 1 < y < Q, p_y = 1−y/Q ∈ (0,κ). ρ is nondecreasing. I check Lemma 2.2 (i). Let P(m) = ρ(1+κm).
For m ≤ 1: ∫₀^m dm′/(2m) = ½. Let 1 < m < Q, q = p_m ∈ (0,κ), m₂ = (m−1)/κ; then p_{m₂} = q/κ, and
∫₀^m dm′/(P(m)−ρ(m′)) = 1/P(m)+κ∫₀^{m₂}dy/(P(m)−P(y)).
Here P(m) ≥ 2Q+B. For y ≤ 1: P(m)−P(y) ≥ 2Q+B−2y, so this part of the last integral is ≤ ½log((2Q+B)/B). For 1 < y ≤ m₂: q ≤ κp_y, so P(m)−P(y) = κ^{1/2}(p_y^{1/2}−q^{1/2}) ≥ κ^{1/2}(1−κ^{1/2})p_y^{1/2}, and this part is
≤ Q∫₀^κ dp/(κ^{1/2}(1−κ^{1/2})p^{1/2}) = 2Q/(1−κ^{1/2}). So it is enough that
(κ/2)log((2Q+B)/B)+2κQ/(1−κ^{1/2}) ≤ ½−1/(2Q+B). The right side is ≥ B/(2(2Q+B)) = (½+η/4+o(1))κ log(1/κ); the left side is ≤ (½+o(1))κ log(1/κ), because B ≥ κ for small κ. So the condition holds for Q close to 1, and
c\* ≤ sup ρ = 2Q+B+κ. Hence limsup X/(ε log(1/ε)) ≤ 2+η for every η > 0. ∎

---

# CLAIM 1

## 13. The unweighted problem

𝐁 is homogeneous of degree 1 in (x₃,x₄,x₅) (replace ω by λω); so let x₅ = 1, x = x₁, y = x₂, f = x₃ ≥ |x|, w = x₄ ∈ [1,Q], 𝐁 = 𝐁(x,y,f,w). In the coordinates a = −(y+x), b = x−y: y²−x² = ab; let v = −(f+y) = (a+b)/2−f; f ≥ |x| ⇔ v ≤ min(a,b); f+y < 0 ⇔ v > 0;
β = 1 if v ≤ 0, β = 1−v²/(ab) if v > 0 (then a, b ≥ v > 0). β is continuous and nondecreasing in f. All statements below hold for all d ≥ 1 and for arbitrary trees, both for ε_J = ±1 and for |ε_J| ≤ 1.
A dyadic tree in dimension d is a dyadic tree in dimension d+1 (functions that do not depend on the last variable) and an arbitrary tree. So *lower bounds* are needed only for d = 1, ε_J = ±1, and *upper bounds* only for arbitrary trees, |ε_J| ≤ 1.

**Concavity.** For every class: 𝐁(P) ≥ ½(𝐁(P₊)+𝐁(P₋)) if P = ½(P₊+P₋) in all coordinates except x₅, x₅ = min(x₅⁺,x₅⁻), P₊−P₋ has |Δx₂| = |Δx₁|, and P, P_± ∈ Ω (use half of the children for P₊, half for P₋). On a segment where this holds for all pairs of points
and where the function is bounded below, midpoint concavity implies concavity (a midpoint concave function bounded below on an interval is continuous inside; at the end points iterate with dyadic weights). The same holds for other functionals of trees that are obtained by averaging over the children.

**Lemma 13.1.** For all finite trees with |ε_J| ≤ 1: P(ψ ≥ 0) ≤ β(φ₀,ψ₀,E|φ|).
*Proof.* Let ω ≡ 1. By Theorem 8.2 at s = 1 (minimum at t = 0, because κt+H_t does not decrease in t, Lemma 4.2 (iii)) U\*(z,1) = 1−(a+b)/2+H₀(z), H₀(a,b) = ab/4 if 0 < a, b ≤ 2. Let v > 0, c = 2v/(ab); then c·max(a,b) = 2v/min(a,b) ≤ 2. Apply this to (cφ,cψ):
P(ψ ≥ 0) ≤ cf+1−c(a+b)/2+c²ab/4 = 1−cv+c²ab/4 = 1−v²/(ab). ∎

**Lemma 13.2.** Let d = 1, ε_J = ±1, f ≥ |x|, η > 0. There is a finite dyadic tree with φ₀ = x, ψ₀ = y, E|φ| = f, P(φ ≠ 0) ≤ η and P(ψ ≥ 0, φ = 0) ≥ β(x,y,f)−η.
*Proof.* For K > 0 let 𝐁_K(x,y,f) = sup[P(ψ ≥ 0, φ = 0)−K·P(φ ≠ 0)] over all these trees with E|φ| = f. −K ≤ 𝐁_K ≤ 1, and 𝐁_K is concave on segments in {f ≥ |x|} with |dy| = |dx| (f moves linearly); a leaf with φ = 0 gives 𝐁_K(0,y,0) = 1_{y≥0}. I show 𝐁_K ≥ β; then a tree with value
≥ β−η/2 has P(φ ≠ 0) ≤ (1+η)/K, and K is arbitrary. I write 𝐁_K(a,b;v).
(1) Let min(a,b) ≤ 0, f = |x|; by symmetry a ≤ b, a ≤ 0. On the line a = const from (a,a), where φ = 0, ψ = −a ≥ 0, value 1, to (a,N), f = |x| is linear; so 𝐁_K ≥ 1−p−pK with p = (b−a)/(N−a) → 0: 𝐁_K = 1.
(2) Let 0 < a ≤ b (or b ≤ a), f = |x|, i.e. v = min(a,b): between (0,b) (value 1) and (b,b) (value 0) on the line b = const: 𝐁_K ≥ 1−a/b = β.
(3) Let 0 < v < min(a,b), ρ = v/a < 1, a₁ = b/ρ > b. On the line b = const consider the points (a′,b) with v = ρa′: a′ = 0: v = 0, f = b/2 = |x|, value 1 by (1); a′ = a₁: v = b, f = |x|, value ≥ 1−b/a₁ = 1−ρ by (2). So at a′ = a: 𝐁_K ≥ 1−(a/a₁)ρ = 1−v²/(ab) = β.
(4) Let v ≤ 0 (β = 1). For fixed (x,y) 𝐁_K is concave in f ∈ [|x|,∞) and ≥ −K. If min(a,b) ≤ 0, use (1); if a, b > 0, use the values 1−v′²/(ab) for small v′ > 0 from (3); comparing with f → ∞ we get 𝐁_K(x,y,·) nondecreasing, hence = 1 at f. ∎

## 14. Proof of Claim 1

Put w\* = 1+(Q−1)β.

**(a), inequality.** ω{ψ≥0} = w−E[ω1_{ψ<0}] ≤ w−P(ψ < 0) ≤ w−1+β(x,y,E|φ|) ≤ w−1+β(x,y,f), because ω ≥ 1, E|φ| ≤ E|φ|ω = f and β is nondecreasing in f.

**Lemma 14.1 (lower bounds).** 𝐁(x,y,f,w) ≥ w−1+β if w ≤ w\*, and 𝐁(x,y,f,w) ≥ Qβ if w ≥ w\*.
*Proof.* d = 1, ε_J = ±1. *Case A: w < Q.* If f = 0, then x = 0, φ ≡ 0, ω{ψ≥0} = w1_{y≥0}, β = 1_{y≥0}: the claim is true (for y < 0, w\* = 1 and the bounds are ≤ 0). Let f > 0. Take the tree of Lemma 13.2 with a small η; G = {ψ ≥ 0, φ = 0}, Z = {φ ≠ 0}, R = {ψ < 0, φ = 0} with
probabilities β′ ≥ β−η, π ∈ (0,η], 1−β′−π. Let ω = 1 on Z, ω = g on G, ω = h on R with 1 ≤ g, h ≤ Q, Eω = w. As 1 ≤ ω ≤ Q, [ω] ≤ Q; min ω = 1; E|φ|ω = E|φ| = f. If w−1 ≤ (Q−1)β′, choose h = 1, g = 1+(w−1)/β′ (g = 1 if w = 1): ω{ψ≥0} ≥ gβ′ = w−1+β′.
If w−1 > (Q−1)β′, choose g = Q and h with (h−1)(1−β′−π) = w−1−(Q−1)β′ > 0; h ≤ Q means w ≤ Q−(Q−1)π, which holds for small η; ω{ψ≥0} ≥ Qβ′. As η → 0 both cases together give 𝐁 ≥ min(w−1+β,Qβ), and this is w−1+β for w ≤ w\*, Qβ for w ≥ w\*.
(If w ≤ 1+(Q−1)β, then w−1+β ≤ Qβ.)
*Case B: w = Q, f > |x|.* For small ξ > 0 use two halves with the same (x,y) and the data (f,w,m) = ((1−ξ)f,(1−ξ)Q,1) and ((1+ξ)f,(1+ξ)Q,1+ξ). By homogeneity 𝐁(x,y,f,Q) ≥ ½𝐁(x,y,(1−ξ)f,(1−ξ)Q)+½(1+ξ)𝐁(x,y,f,Q), that is, 𝐁(x,y,f,Q) ≥ 𝐁(x,y,(1−ξ)f,(1−ξ)Q)/(1−ξ).
By Case A the right side is ≥ min((1−ξ)Q−1+β_ξ, Qβ_ξ)/(1−ξ), β_ξ = β(x,y,(1−ξ)f) → β. So 𝐁(x,y,f,Q) ≥ min(Q−1+β,Qβ) = Qβ (and = Q−1+β if β = 1).
*Case C: w = Q, f = |x|.* By symmetry a ≤ b, and x = 0 is trivial (φ ≡ 0). Let g(a,b) = 𝐁(x,y,|x|,Q) for a < b, g(b,b) = Q1_{b≤0} (leaf φ = 0, ω ≡ Q). g ≥ 0, and g is midpoint concave, hence concave, on the lines a = const and b = const inside {a ≤ b}: if one of the two halves is a point with a = b, it is a leaf
with φ = 0, ω ≡ Q, and all other points have the data w = Q, m = 1 (f = |x| is linear in {a ≤ b}). For a ≤ 0 compare (a,a) (value Q) with (a,N), N → ∞: g(a,b) = Q = Qβ. For a > 0 compare (0,b) (value Q) with (b,b): g(a,b) ≥ (1−a/b)Q = Qβ. ∎

**(b)** is contained in Lemma 14.1.

**(c)** Let f = |x|. "≥" is Lemma 14.1. "≤": w−1+β by (a). For Qβ: if min(a,b) ≤ 0, β = 1 and 𝐁 ≤ w ≤ Q. Let 0 < a ≤ b (symmetry), so f = (b−a)/2, β = 1−a/b. For c > 0, t < Q, by the definition of U\* and Theorem 8.2 (applied to (cφ,cψ))
𝐁 ≤ cf+U\*(ca,cb,w) ≤ w−ca+t(1−w/Q)+H_t(ca,cb). Let α = R(t), c so large that ca > α, cb ≥ b₁(α). By (I1), H_t(ca,cb) = cb−A(α)−(cb−ca)S(α,cb) = ca−A(α)+(cb−ca)∫₀^{A(α)}dm/(cb−r(m)), A(α) = 1+κt. As c → ∞: 𝐁 ≤ w+t(1−w/Q)−(a/b)(1+κt).
As t → Q: 𝐁 ≤ Q−(a/b)Q = Qβ. ∎

**(a), equality.** If w ≤ w\*: Lemma 14.1. Let w > w\*. Then β < 1, v > 0 (w ≤ Q). If v = min(a,b), then f = |x|, and by (c) 𝐁 ≤ Qβ < w−1+β. Let 0 < v < min(a,b), c = 2v/(ab), (a′,b′) = (ca,cb) ∈ (0,2]². For small t (α = R(t) < min(a′,b′), and (α,max) ∈ 𝒟₂ because b₁(α) > b₁(0) = 2)
𝐁 ≤ cf+U\*(a′,b′,w) ≤ cf+w−(a′+b′)/2+t(1−w/Q)+H_t(a′,b′), with equality in the first computation of Lemma 13.1 at t = 0: the right side is w−1+β for t = 0. Its derivative at t = 0+ is (1−w/Q)−κμ(0), μ(0) = a′b′/ℓ(1)² = c²ab/4 = v²/(ab) = 1−β (Lemma 4.2 (iii)).
Q times this is Q−w−(Q−1)(1−β) = w\*−w < 0. So 𝐁 < w−1+β. ∎

**(d)** Let f > |x|, w > w\*. Then β < 1 and 0 < v < min(a,b). As in Case B, for small ξ > 0: 𝐁(x,y,f,w) ≥ ½𝐁(x,y,(1−ξ)f,(1−ξ)w)+½(1+ξ)𝐁(x,y,f,w), i.e. 𝐁(x,y,f,w) ≥ 𝐁(x,y,(1−ξ)f,(1−ξ)w)/(1−ξ). Since (1−ξ)w > w\* ≥ 1+(Q−1)β(x,y,(1−ξ)f) for small ξ, (b) gives
𝐁(x,y,f,w) ≥ Qβ(x,y,(1−ξ)f)/(1−ξ) = Q[β+ξ(β−f∂_fβ)+O(ξ²)], and β−f∂_fβ = 1−v²/(ab)−2fv/(ab) = (ab−(a+b)v+v²)/(ab) = (a−v)(b−v)/(ab) > 0. So 𝐁 > Qβ. ∎

---

# CLAIM 5

Everything in this part holds for |ε_J| ≤ 1 and for ε_J = ±1.

## 15. The limit d → ∞

**Proposition 15.1.** 𝐁^{(d)} ≤ 𝐁^{(d+1)} ≤ 𝐁\*, and sup_d 𝐁^{(d)} = 𝐁\* on all of Ω (also for x₃ = |x₁|x₅). Hence C^{(d)}(Q) ↑ C\*(Q) and U^{(d)} ↑ U\*.
*Proof.* The inequalities: section 13. Every class is non-empty for every X ∈ Ω: for d = 1, x₅ = 1 let φ = φ₁, ω = 1 on one half and φ = φ₂, ω = 2w−1 on the other half, φ₁+φ₂ = 2x; the root satisfies w ≤ Q, and E|φ|ω = ½(|φ₁|+(2w−1)|φ₂|) takes all values ≥ |x|. So 𝐁^{(d)} ≥ 0.
Let 𝐁^∞ = sup_d𝐁^{(d)}. Take an arbitrary finite tree with [ω] ≤ Q; for a node J let X_J = (φ_J, ψ_J, E[|φ|ω|J], ω_J, m_J) ∈ Ω. I show by induction from the leaves that 𝐁^∞(X_J) ≥ E[ω1_{ψ≥0}|J]. For a leaf take constants. Let J have the children J₁,…,J_N with
probabilities p_j and data X_j = (x_j,y_j,f_j,w_j,m_j), X_J = (x,y,f,w,m), y_j = y+ε(x_j−x).
*If f = |x|m*, then 𝐁^∞(X_J) = 𝐁\*(X_J) by Claim 1 (c), and 𝐁\*(X_J) ≥ E[ω1_{ψ≥0}|J].
*Let f > |x|m.* Fix a small θ > 0, and for large n let p_j′ be multiples of 2^{−n} with (1−θ)p_j−2^{−n} < p_j′ ≤ (1−θ)p_j. Let q = 1−Σp_j′ ≥ θ, λ_j = (p_j−p_j′)/q; Σλ_j = 1, and λ_j → p_j as n → ∞. Put (x₀,y₀,f₀,w₀) = Σλ_j(x_j,y_j,f_j,w_j),
m₀ = max(m,w₀/Q). Then y₀ = y+ε(x₀−x), w₀ ≥ m₀ ≥ m, w₀ ≤ Qm₀, and since (x₀,f₀,w₀) → (x,f,w), m₀ → m, we have f₀ > |x₀|m₀ for large n: X₀ ∈ Ω. Further X_J = Σp_j′X_j+qX₀ in the first four coordinates and m = min(m₀,m₁,…,m_N). All p_j′ and q are multiples of 2^{−n}, so for d ≥ n
the 2^d children of a cube can be distributed: 𝐁^{(d)}(X_J) ≥ Σp_j′𝐁^{(d)}(X_j)+q𝐁^{(d)}(X₀) ≥ Σp_j′𝐁^{(d)}(X_j). Let d → ∞, n → ∞, θ → 0: 𝐁^∞(X_J) ≥ Σp_j𝐁^∞(X_j) ≥ Σp_jE[ω1_{ψ≥0}|J_j].
At the root: 𝐁^∞ ≥ 𝐁\*. The statements on C and U follow by exchanging suprema (U^{(d)}(z,s) = sup_f[𝐁^{(d)}(x,y,f,s,1)−f]). ∎

## 16. Strict inequality: general pairs (r̂,R̂)

**Definition.** r̂: [0,Q) → [0,∞) is continuous, r̂ = 0 on [0,1], r̂ ∈ C¹([1,Q)) with r̂′ > 0. R̂(m) is defined by ∫₀^m dm′/(R̂(m)−r̂(m′)) = ½, R̂(0) = 0 (existence, uniqueness, R̂ ∈ C¹, R̂ = 2m on [0,1], R̂′ = 1/(ℓ̂Φ̂) ≥ 2 as in Lemma 2.1, ℓ̂ = R̂−r̂).
Suppose r̂(1+κt) ≤ R̂(t) for 0 ≤ t < Q and lim_{m→Q}r̂ = lim_{m→Q}R̂ = ĉ < ∞. Put α̂(t) = r̂(1+κt); τ̂ = R̂^{−1} on [0,ĉ), τ̂ = Q on [ĉ,∞); Â = the inverse of r̂ on [1,Q), a function on [0,ĉ); τ̌ = (Â−1)/κ = α̂^{−1}; so τ̌ ≥ τ̂ on [0,ĉ).
Define Ŝ, ĥ, Ĥ_t, N̂_t, F̂, Û, b̂₁(a) = R̂(Â(a)) by the formulas of sections 3–5 with r̂, R̂, Â, M̂ = τ̂, α = α̂(t).

**Lemma 16.1.** (i) Lemma 3.1, Lemma 4.1, and Lemma 4.2 (i), (ii), (v) hold with hats ((v) for min(a,b) ≥ ĉ only under the condition (♣) of (ii), because it is the limit t → Q of (ii)). Ĥ_t(a,b) is nonincreasing in t, constant for t ≥ τ̌(min(a,b)), Ĥ_Q = ĥ for min(a,b) < ĉ.
(ii) Suppose (♣): F̂(α,b) ≥ τ̌(α) for 0 ≤ α ≤ b, α < ĉ, b > 0. Then Ĥ_t(a,b) ≤ (a+b)/2−t for t ≤ τ̌(min(a,b)) (τ̌ = Q on [ĉ,∞)).
(iii) If Ŝ_b ≥ 0 on the diagonal, then N̂_t is concave on all admissible lines.
*Proof.* (i) In section 3 only the following facts were used: the integral equation that defines R (with M = R^{−1}, M′ = 1/R′ = ℓΦ); r(A(a)) = a; ∫₀^Q dm/(c\*−r) ≤ ½ (Fatou, since R → c\*); A(b) > M(b) for b < c\* (now Â(b) = 1+κτ̌(b) ≥ 1+κτ̂(b) > τ̂(b)); sup A = Q.
The relation r(1+κm) = R(m) was not used. In Lemma 4.1 and in 4.2 (i), (ii), (v) one uses in addition Â(α̂(t)) = 1+κt; in 4.2 (i), for b < α̂(t), Ĥ_t(b,b) = Ĥ_{τ̌(b)}(b,b) with τ̌(b) ≤ t. Monotonicity: ∂_αĤ_t = (a−α)Ŝ_a(α,b) ≤ 0 for α = α̂(t) < a ≤ b.
(ii) Let a ≤ b, α = α̂(t) ≤ a. a′ ↦ (a′+b)/2−Ĥ_t(a′,b) is affine on [α,b]. At α it is F̂(α,b) ≥ τ̌(α) = t; at b it is Â(α) = 1+κt ≥ t if (α,b) ∈ 𝒟̂₁, and ≥ F̂(α,b) if (α,b) ∈ 𝒟̂₂ (Ŝ ≤ ½). (iii) This is the proof of Theorem 8.2 (Ŝ_bb ≥ 0 on 𝒟̂₂ gives Ŝ_b ≥ 0 on 𝒟̂). ∎

## 17. The choice of r̂

Fix 0 < t₁ < t₂ < min(Q,1+κt₁), a function χ ≥ 0, χ ≢ 0, χ ∈ C_c^∞((t₁,t₂)), and for small η ≥ 0 let
r̂(1+κt) = R(t)−ηχ(t) for 0 ≤ t ≤ t₂, r̂(1+κt) = R̂(t) for t₂ ≤ t < Q.
This defines r̂ step by step: r̂ = r on [0,1+κt₁], so R̂ = R on [0,1+κt₁] ∋ t₂; and R̂(t) depends only on r̂ on [0,t]. For η = 0, r̂ = r. "Small η" means η ≤ η₀(Q,t₁,t₂,χ).

**Lemma 17.1.** For small η: (i) r̂ ≤ r, R̂ ≤ R, ĉ ≤ c\*; for every M < Q, r̂ → r in C([0,M]) and in C¹([1,M]), R̂ → R in C¹([0,M]), R̂″ → R″ uniformly on [1,M], as η → 0.
(ii) R̂″ ≥ 0 on (0,1)∪(1,Q); r̂′ does not decrease on [1+κt₂,Q). (iii) Ŝ_b(c,c) ≥ 0 for 0 < c < ĉ. (iv) (♣) holds.
*Proof.* (i) r̂(1+κm) ≤ R̂(m), so ∫₀^m dm′/(r̂(1+κm)−r̂(m′)) ≥ ½ and r̂ ≤ r by Lemma 2.2 (ii); then R̂ ≤ R. The convergence follows step by step on [0,1+κt₁], [1+κt₁, 1+κ(1+κt₁)], … (finitely many steps up to M) from the implicit function theorem; R̂″ is given by (8.1),
R̂″ℓ̂²Φ̂³ = r̂′(m)Φ̂²−(2/ℓ̂)∫₀^m(ẑ−ℓ̂)ẑ^{−3}ds.
(ii) Fix M₂ ∈ (1+κ max(1,t₂), Q). On (1,M₂], R″ ≥ c > 0 (Lemma 8.1; R″(1+) = 2/κ), so R̂″ > 0 on (1,M₂] for small η. Hence r̂′(m) = R̂′((m−1)/κ)/κ does not decrease on [1+κt₂,1+κM₂]. As R′ increases strictly on (1,Q), r′(M₂) > max_{m≤1+κt₂}r′(m); so
r̂′(M₂) ≥ r̂′(m′) for all m′ ≤ M₂ (small η). Now if R̂″ ≥ 0 on (0,m̄], m̄ ≥ M₂, then r̂′ does not decrease on [1+κt₂,1+κm̄], so r̂′(m′) ≤ r̂′(m) for m′ ≤ m, M₂ ≤ m ≤ 1+κm̄, and (8.1) gives R̂″ ≥ 0 on (0,1+κm̄]. Iterate.
(iii) Let c = R̂(m), m₁ = Â(c) ≥ 1+κm. By Lemma 3.1 (3), Ŝ_b(c,c) = Φ̂(m)−∫_m^{m₁}dm′/ℓ̂². If r̂ is convex on [m,m₁], the proof of Lemma 8.1 (ii) applies (r̂(m₁) = R̂(m), R̂ convex) and gives ≥ 0. This is the case if m ≥ 1+κt₂, and if m ≤ t₁ (then m₁ = 1+κm ≤ 1+κt₁ and r̂ = r there).
For m in the compact set [t₁,1+κt₂] the function Φ(m)−∫_m^{1+κm}dm′/ℓ² has a positive minimum (Lemma 8.1 (ii)), so Ŝ_b(c,c) > 0 for small η by (i).
(iv) If χ(τ̌(α)) = 0, then τ̌(α) = τ̂(α) ≤ τ̂(b) ≤ F̂(α,b). Otherwise α ∈ [α₁,α₂] := [½R(t₁),R(t₂)] for small η. For b ≥ ĉ, F̂(α,b) ≥ τ̂(b) = Q. For η = 0: F(α,b) > τ(α) for α ∈ [α₁,α₂], b ≥ α: if b > α, F ≥ τ(b) > τ(α); if b = α, F(·,α) has its minimum τ(α) only at a₁ = r(τ(α)) < α
(or at 0, if α ≤ 2), because S_a < 0. By continuity F ≥ τ(α)+g₀, g₀ > 0, for α ∈ [α₁,α₂], α ≤ b ≤ c\*; and F̂ → F, τ̌ → τ uniformly there. ∎

## 18. Û^{r̂} is a supersolution for trees with probabilities ≥ δ

Let 0 < δ < 1. A *δ-tree* is a finite tree in which every child has conditional probability ≥ δ; dyadic trees in dimension d are δ-trees with δ = 2^{−d}. U_δ is defined as U\*, but only with δ-trees, |ε_J| ≤ 1.
Let W_t(z) = t−(a+b)/2+N̂_t(z), ϑ(η) = sup_{0≤a<ĉ}(τ̌(a)−τ̂(a)). ϑ(η) → 0 as η → 0 (τ̌ = τ̂ outside α̂((t₁,t₂)), and R(τ̌(a))−a = ηχ(τ̌(a)), R′ ≥ 2). Û = Û^{r̂}, and Û(z′,Q) = Q−F̂_Q(z′), F̂_Q = (a′+b′)/2−Ĥ_Q if a′, b′ > 0, F̂_Q = |x′| if min(a′,b′) ≤ 0.

**Lemma 18.1 (room).** There are c₀ > 0, η₀ > 0 (depending on Q, t₁, t₂, χ) such that for 0 < η ≤ η₀: if z = (a,b), a, b > 0, t ≤ τ̌(min(a,b)), z′ lies on an admissible line λ through z, Û(z′,Q) > Q−t, and L is affine on λ, L ≥ W_t on λ, L(z) = W_t(z), then L(z′) ≥ c₀.
*Proof.* As in Step 2 of Prop. 5.1, F̂_Q(z′) ≥ τ̂(min(a,b)). So τ̂(e) ≤ F̂_Q(z′) < t ≤ τ̌(e), e = min(a,b); hence χ(τ̌(e)) > 0 and e stays in a compact subset of (0,c\*). Also L(z′) = W_t(z′)+g, where W_t(z′) ≥ t−F̂_Q(z′) > 0 (Ĥ_t ≥ Ĥ_Q) and g = L(z′)−W_t(z′) ≥ 0. It suffices to
bound g from below. Suppose g_n → 0 for a sequence η_n → 0, z_n = (a_n,b_n), t_n, z_n′ = (a_n′,b_n′). By symmetry a_n ≤ b_n, so e_n = a_n → e ∈ (0,c\*), t_n → τ(e), α̂(t_n) → e. Put ē = r(τ(e)) < e.
*Position of z_n′.* (α) Let a_n′ ≥ a_n, b_n′ ≤ b_n. If b_n′ > 0, then τ̂(max(a_n′,b_n′)) ≤ F̂_Q(z_n′) < t_n, so a_n ≤ a_n′ < R̂(t_n) → e, b_n′ < R̂(t_n). For a limit point b′ of b_n′: F(b′,e) ≤ τ(e), b′ ≤ e; F(·,e) has the minimum τ(e) only at ē (section 3; ē = 0 if e ≤ 2), so b_n′ → ē. If b_n′ ≤ 0, then
(a_n′−b_n′)/2 < t_n → τ(e) ≤ e/2 and a_n′ ≥ a_n → e give b_n′ → 0, a_n′ → e, τ(e) = e/2, i.e. e ≤ 2, ē = 0. So z_n′ → (e,ē), while b_n ≥ a_n → e. (β) Let a_n′ ≤ a_n, b_n′ ≥ b_n. Then b_n′ ≥ b_n ≥ a_n, and in the same way b_n′, b_n → e, a_n′ → ē.
*Lower bound of g_n.* Let ζ = (e−ē)/4. In case (α) the segment from z_n to z_n′ becomes vertical, and it contains points (a″,b″) for all b″ ∈ [ē+ζ,e−ζ], with a″ → e. There b″ < a″ and b″ < α̂(t_n), so N̂_{t_n}(a″,b″) = ĥ(b″,a″). Along the unit direction (p_n,−q_n), q_n → 1, the second derivative of W is
≤ q_n²N̂_bb = q_n²Ŝ_a(b″,a″) → S_a(b″,e) (N̂_aa ≤ 0, N̂_ab ≥ 0), and S_a(·,e) ≤ −2c₁ < 0 on [ē+ζ,e−ζ]. For a concave function f on [0,ℓ₀] (0 ↔ z_n, ℓ₀ ↔ z_n′) and an affine L ≥ f with L(0) = f(0) one has L(ℓ₀)−f(ℓ₀) ≥ ∫₀^{ℓ₀}(ℓ₀−x)(−f″(x))dx (−f″ as a measure).
So g_n ≥ c₁·(ζ/2)·ζ for large n: contradiction. Case (β) is the same with the roles of the variables exchanged. ∎

**Proposition 18.2.** Given δ > 0, for all sufficiently small η > 0: U_δ(z,s) ≤ Û^{r̂}(z,s) for all z, s.
*Proof.* Take η so small that Lemmas 17.1, 18.1 hold and ϑ(η) ≤ δc₀. I repeat the proof of Prop. 5.1 for B = mÛ^{r̂}(z,w/m) and splittings with p_j ≥ δ. By Lemmas 16.1, 17.1 the functions N̂_t are concave on admissible lines. (ii) and Step 1 are unchanged (Lemma 4.2 (i) with hats; Lemma 16.1 (ii)).
Step 2 now says: if t ≤ τ̌(min(a,b)) (t = 0 if min(a,b) ≤ 0) and z′ is on an admissible line through z, then Û(z′,Q) ≤ Q−τ̂(min(a,b)) ≤ Q−t+ϑ(η), and Û(z′,Q) ≤ Q = Q−t if min(a,b) ≤ 0.
Step 3: let t be a minimizer for Û(z,w), t ≤ τ̌(min(a,b)) or t = 0, and L as there. For w_j ≤ Q nothing changes. Let w_j > Q; then m_jÛ(z_j,w_j/m_j) ≤ (w_j/Q)Û(z_j,Q). If Û(z_j,Q) ≤ Q−t, the old estimate works. If Û(z_j,Q) > Q−t, then a, b > 0, and since w_j ≤ w/p_j ≤ Q/δ,
(w_j/Q)Û(z_j,Q)−w_j(1−t/Q) = (w_j/Q)(Û(z_j,Q)−Q+t) ≤ ϑ(η)/δ ≤ c₀ ≤ L(z_j) by Lemma 18.1. So m_jÛ(z_j,w_j/m_j) ≤ w_j(1−t/Q)+L(z_j) in all cases, and summation gives the main inequality. By induction from the leaves V ≤ B for δ-trees. ∎

## 19. The strict inequalities

**Lemma 19.1.** For small η: ĥ(a,b) < h(a,b) whenever R(t₂) ≤ a ≤ b, a < ĉ.
*Proof.* For 0 ≤ a < b, a < ĉ put D(a,b) = H_{τ(a)}(b,b) = h+(b−a)S, D̂(a,b) = Ĥ_{τ̌(a)}(b,b) = ĥ+(b−a)Ŝ, e = ĥ−h, E = D̂−D. As in Lemma 7.1: ĥ = (b−a)∫₀^a D̂(a′,b)da′/(b−a′)², the same for h, D. For b ≥ b̂₁(a), D̂ = b−Â(a), while D ≥ b−A(a) always (Lemma 4.2 (i)); Â ≥ A because r̂ ≤ r.
For b < b̂₁(a): ∂_b(D̂/(b−a)²) = −2ĥ/(b−a)³. For all b > a: ∂_b(D/(b−a)²) ≤ −2h/(b−a)³ (equality on 𝒟₂; on 𝒟₁ D_b = 1 ≤ 2S). Therefore
(19.1) e(a,b) = (b−a)∫₀^a E(a′,b)da′/(b−a′)²; (19.2) E(a,b) ≤ −(Â−A)(a) for b ≥ b̂₁(a); (19.3) E(a,b)/(b−a)² ≤ −(Â−A)(a)/(b̂₁(a)−a)²+∫_b^{b̂₁(a)}2e(a,β)dβ/(β−a)³ for a < b < b̂₁(a).
*e ≤ 0:* exactly as in the proof of Prop. 7.2 (with b̂₁ instead of b₁): a positive maximum σ of e on {0 ≤ a ≤ a₀, a ≤ b ≤ b̂₁(a)} can only be attained at a point (a\*,a\*), and there the left derivative of e(·,a\*) is ≥ σ/a\* > 0; now both ĥ(·,a\*) and h(·,a\*) (extended by symmetry) are differentiable at a\* by (I2),
so e(a\*+δ,a\*) > σ for small δ > 0: contradiction. *Strictness:* let Z = {a: Â(a) > A(a)}, an open non-empty subset of (R(t₁),R(t₂)) (for η small, since Â(a) > A(a) ⇔ χ(τ̌(a)) > 0). By (19.2), (19.3), e ≤ 0: for every B there is a function ν > 0 on Z with E(a′,b)/(b−a′)² ≤ −ν(a′), a′ ∈ Z, a′ < b ≤ B, and E ≤ 0 elsewhere.
By (19.1) e(a,b) ≤ −ν₁(b−a) with ν₁ = ∫_Zν > 0 for R(t₂) ≤ a < b ≤ B. If a = b and e(a,a) = 0, then for a′ < a close to a (a′ > sup Z) e(a′,a) ≤ −ν₁(a−a′), so the derivative of e(·,a) at a is ≥ ν₁ > 0 and e(a+δ,a) > 0 for small δ, a contradiction (if a = R(t₂), use a′ > sup Z, which exists since supp χ is compact in (t₁,t₂)). ∎

**Lemma 19.2.** For small η ≥ 0: ∫₀^Q dm/(ĉ−r̂(m)) = ½ (for η = 0: ∫₀^Q dm/(c\*−r) = ½).
*Proof.* v(q) = ĉ−r̂(Q−q), I(q) = ∫₀^q dq′/v; I(Q) ≤ ½ by Fatou. Suppose I(Q) = ½−ν₀, ν₀ > 0. Near 0 v is increasing and concave (Lemma 17.1), v(0+) = 0, v′(0+) = ∞ (otherwise I = ∞). For q ≤ q₀ = Q−t₂ let V = v(κq) = ĉ−R̂(Q−q). With M = Q−q and Tonelli:
V/2 = ∫_M^Q R̂′(m)∫₀^m dm′/(R̂(m)−r̂(m′))dm = ∫_q^Q −log(1−V/v(q′))dq′+J(q), J(q) = ∫₀^q log[v(q′)/(v(q′)−v(κq′))]dq′.
Let v(q₂) = 2V. *Part v ≥ 2V of the first integral:* −log(1−x) ≤ x+x² for x ≤ ½; ∫V/v ≤ V·I(Q); ∫_{q′≥q₂}V²/v² ≤ V[½I(p)+VQ/v(p)²] for every fixed p, i.e. o(V) as q → 0. *Part q ≤ q′ ≤ q₂ (if q < q₂):* v(q′)−V ≥ (q′−κq)v′(q′) ≥ (1−κ)q′ for small q (concavity, v′ ≥ 1), so the
integrand is ≤ log(C/q′), and this part is ≤ λ(q₂), λ(p) := ∫₀^p log(C/q′)dq′ = p(1+log(C/p)). In the same way J(q) ≤ λ(q). Hence for small q: ν₀V ≤ o(V)+λ(q)+λ(q₂)1_{q₂>q}, and so
(19.4) v(κq) ≤ (4/ν₀)max{λ(q), λ(q₂)1_{q₂>q}}.
Let K₁ = 8/(κν₀), 𝒜 = {p small: v(p) ≤ K₁λ(p)} (closed). As λ(q) ≤ λ(κq)/κ, (19.4) says: for small p = κq either p ∈ 𝒜, or q₂ > q > p and q₂ ∈ 𝒜, where v(q₂) = 2v(p). (If q₂ > q, then v(q₂) = 2v(κq) ≤ (8/ν₀)λ(q₂).)
Let p ∉ 𝒜, (p₋,p₊) ∋ p the component of the complement of 𝒜, p₊ ∈ 𝒜. For p′ ∈ (p₋,p₊) the corresponding q₂ is ≥ p₊, so v(p′) ≥ v(p₊)/2. Hence p₋ > 0 (v(0+) = 0), p₋ ∈ 𝒜, v(p) ≤ v(p₊) ≤ 2v(p₋) ≤ 2K₁λ(p₋) ≤ 2K₁λ(p). So v(p) ≤ 2K₁p(1+log(C/p)) for all small p, and I = ∞: contradiction. ∎

**Theorem 19.3.** For every Q > 1 and d ≥ 1 (|ε_J| ≤ 1, hence also ε_J = ±1): C^{(d)}(Q) < C\*(Q), and U^{(d)}(a,b,Q) < U\*(a,b,Q) for *all* 0 < a ≤ b with a < c\* (the hypothesis b > 2 is not needed).
*Proof.* δ = 2^{−d}. *U:* choose 0 < t₁ < t₂ < min(τ(a),1+κt₁) and then η small, so that ĉ > a (R̂ → R on compact sets). By 18.2 and 19.1: U^{(d)}(a,b,Q) ≤ Û^{r̂}(a,b,Q) = Q−(a+b)/2+ĥ(a,b) < Q−(a+b)/2+h(a,b) = U\*(a,b,Q).
*C:* any t₁, t₂, η small. If ĉ = c\*, then Lemma 19.2 for r̂ and for r, r̂ ≤ r and r̂ ≠ r give a contradiction; so ĉ < c\*. Let a+b = 2C, C ≥ ĉ. Then Û^{r̂}(z,Q) ≤ 0: if min(a,b) ≤ 0, it is Q−|x| ≤ Q−C ≤ 0 (ĉ ≥ 2Q); if 0 < a ≤ b, then b ≥ ĉ and it is ≤ Q−τ̂(b) = 0. As Û^{r̂}(z,s)/s does not decrease in s,
U^{(d)}(z,s) ≤ Û^{r̂}(z,s) ≤ 0 for all s. As in Theorem 9.1, C^{(d)}(Q) ≤ ĉ < c\* = C\*(Q). ∎

---

# CLAIM 6

## 20. The function U^{(1)} (d = 1, ε_J = ±1)

In this part U = U^{(1)}, V = mU(z,w/m), g = U(·,Q), trees are dyadic (two halves), ε_J = ±1. The main inequality is
(20.1) V(z,w,m) ≥ ½V(z₊,w₊,m₊)+½V(z₋,w₋,m₋), z = ½(z₊+z₋) on a coordinate line, w = ½(w₊+w₋) ≤ Qm, m = min(m₊,m₋), m_± ≤ w_± ≤ Qm_±.

**Lemma 20.1.** (a) −|x| ≤ U(z,s) ≤ s−|x|. (b) U is concave on λ×[1,Q] for every coordinate line λ. (c) U(z,s)/s does not decrease and U(z,s)−s does not increase in s; so V does not increase in m. (d) U(z,·) is continuous on [1,Q]. (e) U(z,s) = s−|x| if min(a,b) ≤ 0.
(f) U(z,s) does not decrease in s. (g) U(b,b,s) ≥ 0. (h) If a, b > 0 and (a+b)/2 > C(Q), then g(a,b) ≤ −(1−2C(Q)/(a+b))|x|.
*Proof.* (g): φ ≡ 0. Upper bound in (a): as in Lemma 1.2. *(c), first part:* let m′ < m ≤ w ≤ Qm′ and take a tree for (z,w,m). Let K be a dyadic interval of length q = 2^{−n}; put ω = m′, φ = x on K, and on each of the n maximal dyadic intervals of I∖K a copy of the tree with ω multiplied by
λ = (w−qm′)/((1−q)w) ≥ 1. The intervals that contain K have φ-mean x, minimum m′, and ω-mean (1−q_i)λw+q_im′ with q_i ≥ q, which is ≤ (1−q)λw+qm′ = w ≤ Qm′. So the new tree is admissible for (z,w,m′); its value tends to the old one as n → ∞. Second part: truncation, as in Lemma 1.2 (b).
*(b)* By (20.1) with m_± = 1, U is midpoint concave on λ×[1,Q]. It is bounded below on bounded sets: φ ≡ x with a two-valued weight gives U ≥ −|x|s. So it is concave on every segment. *(d)* At s = Q as in Lemma 1.2 (e). At s = 1: U(z,s) ≤ U(z,1)+s−1 by (c), and concavity gives liminf_{s→1}U(z,s) ≥ U(z,1).
*(e) and lower bound in (a).* By symmetry a < b (a = b: φ ≡ 0). For s < Q, N large, p = (b−a)/(N−a), s₁ = (s−p)/(1−p) ∈ [1,Q] concavity between ((a,a),s₁) and ((a,N),1) gives U(z,s) ≥ (1−p)s₁1_{a≤0}−p(N−a)/2 = (s−p)1_{a≤0}−|x| → s1_{a≤0}−|x|. For s = Q use (d).
*(f)* Let s < s′ ≤ Q and take a tree for (z,s,1). A leaf L with ω = ω_L has the value ω_L(1_{y≥0}−|x|) (at its point z_L), and by (a), (e) V(z_L,θω_L,ω_L) ≥ ω_L(1_{y≥0}−|x|) for 1 ≤ θ ≤ Q (y ≥ 0 implies min(a,b) ≤ 0). So the leaf can be replaced by a tree with mean θ_Lω_L, minimum ω_L,
without a loss (up to an arbitrarily small error). Increase the numbers θ_L continuously from 1 as long as ω_J ≤ Qm_J for all nodes J of the old tree and θ_L ≤ Q. The process stops only if every leaf lies in a node J (possibly the leaf itself) with ω_J = Qm_J; the maximal such nodes form a partition of I, so then
Eω = Σ|J|Qm_J/|I| ≥ Q. Hence every mean s′ ≤ Q is reached. So U(z,s′) ≥ U(z,s).
*(h)* By scaling and the definition of C(Q), with c = −y = (a+b)/2: E[ω1_{ψ≥0}] ≤ (C(Q)/c)E|φ|ω; so the value is ≤ −(1−C(Q)/c)E|φ|ω ≤ −(1−C(Q)/c)|x|. ∎

**Proposition 20.2.** W_p(z) = max_{1≤s≤Q}(U(z,s)−ps) exists for 0 ≤ p ≤ 1, and U(z,s) = min_{0≤p≤1}(W_p(z)+ps).
*Proof.* The maximum exists by (d). "≤" is clear. U(z,·) is concave and continuous on [1,Q], and its one-sided derivatives lie in [0,1] by (c), (f). So for every s ∈ [1,Q] there is p ∈ [0,1] with U(z,s′) ≤ U(z,s)+p(s′−s) for all s′ ∈ [1,Q] (at s = 1 take the right, at s = Q the left derivative), i.e. W_p(z)+ps = U(z,s). ∎

## 21. The characterizations of W_p and g

For a function g̃ on ℝ² and p ∈ [0,1] let 𝒲_p[g̃] be the set of all w: ℝ² → ℝ that are concave in a and in b, equal to Q(1−p)−|x| for min(a,b) ≤ 0, ≥ g̃−pQ everywhere and ≥ −p on the ray {a = b ≥ 2}.

The properties are stable under pointwise infima, and w = Q(1−p)−|x| belongs to 𝒲_p[g̃] if g̃ ≤ Q−|x|; so in this case 𝒲_p[g̃] has a least element (bounded below by Lemma 21.1).

**Lemma 21.1.** Let w be concave in a and in b, w = Q(1−p)−|x| for min(a,b) ≤ 0, w ≥ −p on {a = b ≥ 2}. Then w(z)+pω ≥ ω(1_{y≥0}−|x|) for all z and 1 ≤ ω ≤ Q.
*Proof.* If min(a,b) ≤ 0: Q(1−p)−|x|+pω ≥ ω−|x| ≥ ω(1_{y≥0}−|x|). Let 0 < a ≤ b (so y < 0); I show w ≥ −p−|x|. ν = w−Q(1−p)+(a+b)/2 is concave in a and in b and vanishes on the axes; as in Theorem 7.3 (s = 1) ν(b,b) ≥ (b²/4)ν(2,2) for b ≤ 2. With X = p+Q(1−p) ≥ 1:
w(b,b)+p ≥ X−b+(b²/4)(2−X) = X(1−b²/4)−b+b²/2 ≥ (1−b/2)² ≥ 0. So w(b,b) ≥ −p for all b > 0, and by concavity between (0,b) and (b,b): w(a,b) ≥ −(1−a/b)b/2−(a/b)p ≥ −|x|−p. ∎

**Proposition 21.2.** W_p is the least element of 𝒲_p[g] (0 ≤ p ≤ 1).
*Proof.* *W_p ∈ 𝒲_p[g]:* concavity as in Lemma 6.1 (F1); max_s(s−|x|−ps) = Q(1−p)−|x|; s = Q gives ≥ g−pQ; s = 1 and U(b,b,1) ≥ 0 give ≥ −p. (21.1) Moreover, if g(z₊) ≥ 0, p = g(z₊)/Q, then 2g(z) ≥ 2g(z₊)+W_p(z₋) for z = ½(z₊+z₋) on a coordinate line:
(20.1) with w = Q, w₋ = s, w₊ = 2Q−s ≥ Q, m₊ = w₊/Q, m₋ = 1 gives 2g(z) ≥ (2Q−s)g(z₊)/Q+U(z₋,s) for all s; take the maximum over s.
*Minimality.* Let w ∈ 𝒲_p[g]. I show by induction on the depth: if T is a tree with root data (z,w₀,m), 1 ≤ m ≤ w₀ ≤ Q, then value(T) ≤ w(z)+pw₀. (With m = 1 this gives U(z,s) ≤ w(z)+ps, W_p ≤ w.) Leaf: Lemma 21.1. Let T have the halves T_± with data (z_±,w_±,m_±), m_± ≥ m ≥ 1.
If w_± ≤ Q, the induction hypothesis and concavity suffice. Otherwise let w₊ > Q > w₋ (w₊+w₋ = 2w₀ ≤ 2Q). By Lemma 20.1 (c) value(T₊) ≤ (w₊/Q)g(z₊). If g(z₊) ≤ pQ, then value(T₊) ≤ g(z₊)+(w₊−Q)p ≤ w(z₊)+pw₊, and we are done as before.
If p′ := g(z₊)/Q > p, then value(T₋) ≤ U(z₋,w₋) ≤ W_{p′}(z₋)+p′w₋ and by (21.1) 2·value(T) ≤ p′(w₊+w₋)+W_{p′}(z₋) = 2p′Q+W_{p′}(z₋)−2p′(Q−w₀) ≤ 2g(z)−2p(Q−w₀) ≤ 2w(z)+2pw₀. ∎

**Proposition 21.3 (corrected form of the last statement).** g is the least function g̃ with the properties: (1) g̃ = Q−|x| for min(a,b) ≤ 0; (2) g̃ is concave in a and in b; (3) 2g̃(z) ≥ 2g̃(z₊)+w_{p}(z₋), p = g̃(z₊)/Q, whenever z = ½(z₊+z₋) on a coordinate line and g̃(z₊) ≥ 0, where w_p is the least element
of 𝒲_p[g̃]; (4) **g̃ ≥ 0 on the ray {a = b ≥ 2}.**
*Proof.* g has these properties ((21.1), 21.2, 20.1 (g)). Let g̃ have them. By (1), (2) g̃(a,b) ≤ Q−|x| (for b > 0 the slope in a is ≤ ½, etc.), so p ∈ [0,1] in (3). By (4), g̃ ∈ 𝒲₀[g̃], so w₀ = g̃. Lemma 21.1 with p = 0 gives g̃ ≥ −|x| for a, b > 0. I show by induction on the depth of T with root data (z,w,m):
(A) value(T) ≤ w_p(z)+pw for all p ∈ [0,1] if 1 ≤ m ≤ w ≤ Q; (B) value(T) ≤ (w/Q)g̃(z). For T with s = Q, (B) gives g ≤ g̃.
*Leaves:* (A) is Lemma 21.1; (B): Q(1_{y≥0}−|x|) ≤ g̃(z), by (1) and g̃ ≥ −|x|. *Step (A):* literally as in 21.2, with g̃ and w_p instead of g and W_p; value(T₊) ≤ (w₊/Q)g̃(z₊) is (B), value(T₋) ≤ w_{p′}(z₋)+p′w₋ is (A), and (21.1) is (3).
*Step (B):* let w = Q (homogeneity), so m ≥ 1, w₊+w₋ = 2Q. If w_± = Q, use (B) for T_± and (2). Let w₊ > Q > w₋. If g̃(z₊) ≥ 0, p = g̃(z₊)/Q: 2·value(T) ≤ pw₊+w_p(z₋)+pw₋ = 2g̃(z₊)+w_p(z₋) ≤ 2g̃(z). If g̃(z₊) < 0: value(T₊) ≤ (w₊/Q)g̃(z₊) ≤ g̃(z₊), and (A) with p = 0:
value(T₋) ≤ w₀(z₋) = g̃(z₋); so value(T) ≤ ½(g̃(z₊)+g̃(z₋)) ≤ g̃(z). ∎

**Proposition 21.4 (condition (4) cannot be omitted).** Without (4) there is no least function: for every L ≥ max(2Q,2C(Q)) and every ϵ > 0 the function g̃ = g−ϵ(a−L)₊(b−L)₊ has the properties (1)–(3), and g̃(b,b) = −ϵ(b−L)² < 0 = g(b,b) for b > L.
*Proof.* (1) is clear. (2): for fixed b, −ϵ(b−L)₊(a−L)₊ is concave in a. (3): 𝒲_p[g] ⊂ 𝒲_p[g̃], so w_p ≤ W_p; and p ↦ 2pQ+W_p(z₋) increases (W_p is a maximum of functions with slopes ≥ −Q in p). If z ∉ {a,b > L}, then g̃(z) = g(z), and g̃(z₊) ≥ 0 implies g(z₊) ≥ g̃(z₊) ≥ 0, so by (21.1)
2g̃(z) = 2g(z) ≥ 2g(z₊)+W_{g(z₊)/Q}(z₋) ≥ 2g̃(z₊)+w_{g̃(z₊)/Q}(z₋). If z ∈ {a,b > L}, then no z₊ with g̃(z₊) ≥ 0 lies on a coordinate line through z: let z₊ = (a₊,b), b > L (the other case is symmetric). If a₊ ≤ 0, g̃(z₊) = Q−(b−a₊)/2 < 0. If a₊ > 0, then (a₊+b)/2 > L/2 ≥ C(Q), so
g(z₊) < 0 for a₊ ≠ b by Lemma 20.1 (h), and g̃(b,b) ≤ −ϵ(b−L)² < 0 (g(b,b) = 0 for b > C(Q): ≥ 0 by (g) and ≤ 0 by the definition of C(Q)). ∎

---

## 22. Order of the choices, numerical checks, remarks

**Order of the constants.** Claim 3: none (exact computation). Section 11: Q → ∞, then δ = 1/log Q, δ′ = δ′(Q). Section 12: η, then Q close to 1. Claim 1: tree of Lemma 13.2: η, then K; Case B and (d): ξ after x. Claim 5: Q, d (δ = 2^{−d}), then the point (a,b), then t₁ < t₂, χ, then c₀, η₀ (Lemma 18.1), and last η with
ϑ(η) ≤ δc₀. In 15.1: θ, then n, then d; the limits are taken in the order d → ∞, n → ∞, θ → 0.

**Numerical checks (evidence only, nothing in the proofs depends on them).** (1) r was computed from the integral equation (Q = 1.05, …, 30): R″ ≥ 0, Φ(m)−∫_m^{1+κm}ℓ^{−2} > 0, ∫₀^Q dm/(c\*−r) = 0.5000. c\*(1.5) ≈ 4.363, c\*(2) ≈ 6.765, c\*(3) ≈ 12.07, c\*(5) ≈ 24.15.
(2) The main inequality for the function Û of Claim 3 (a) was tested on 20,000 random splittings each for Q = 1.3, 2, 4 (|ε| ≤ 1, small probabilities and heavy children included): smallest slack −5·10^{−6}, the size of the discretization error.
(3) Independent of the formula, the inequalities of section 6 (concavity in a, b, s, insertion of mass, leaves) were iterated from below on a grid for Q = 2 (step 0.1); the limit lies below the formula by at most 0.008 at 135 test points (a,b,s).
(4) The perturbed function of Prop. 18.2 (Q = 2) passes the test for splittings with probabilities ≥ 0.05, and fails, as it should, for probability 10^{−5} with a heavy child.

**Where the result differs from the statements file.**
* Claim 6, last statement: the condition "g ≥ 0 on the ray a = b ≥ 2" is missing; without it there is no least function (Prop. 21.4), with it the statement is true (Prop. 21.3).
* Claim 5: true in a stronger form (all of Ω; no hypothesis b > 2).
* Claim 4 (a): slightly stronger lower bound.

**By-products that may be useful.** r and R are convex, R(m)/m does not decrease; S_b > 0 on the diagonal; c\*/2 = ∫₀^Q log[(c\*−r)/ℓ]dm; ∫₀^Q dm/(c\*−r) = ½; c ↦ U(cz,s) is convex for every class (scaling), U(z,s) does not decrease in s, for arbitrary trees (Lemma 1.2 (g)) and for dyadic trees (Lemma 20.1 (f), written for d = 1, ε_J = ±1; the proof works for every d and for |ε_J| ≤ 1).

**Not checked.** Claims 2, 7, 8, 9 (other reader). Novelty was not checked. The only external results used are standard (Fatou, Tonelli, Jensen, implicit function theorem, continuity of midpoint concave functions that are bounded below); the unweighted function of the source is proved here (Lemma 13.1, 13.2).
