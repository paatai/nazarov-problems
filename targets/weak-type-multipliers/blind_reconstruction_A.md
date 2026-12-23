Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target weak-type-multipliers (N026)

Read for this task: the statements files of this target and of weak-type-supersolution, and the common rules. Started 21 December 2026, 23:35 PT. The proofs below were written
before any literature search.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, complete proof | Sections 1–3 |
| Theorem 2 | **VALID**, complete proof | Section 4 |
| Theorem 3 | **VALID**, complete proof | Section 5 |
| Corollary 4 | **VALID** | Section 6 |
| Corrections | none (one remark on the word "hence" in (a), Section 3) | |

**Route.** Move the level to 0. The event {ψ ≥ 0} is invariant under (φ, ψ) → (λφ, λψ), λ > 0, and the cost ⟨|φ|w⟩ is multiplied by λ. Let a
split with ε ∈ (−1,1) lead from P = (⟨φ⟩, ψ) to P_+ and P_−. Replace P_± by λP_+ and μP_−. For two choices (λ_1,μ_1), (λ_2,μ_2) the split is a
±1 split, (1,1) is a convex combination of the two choices, and the two midpoints lie with P on one line of slope ±1. So a ±1 random walk
(with the weight not yet split) followed by ±1 splits has exactly the same cost and the same reward. Only the case where P_+ or P_−
can win with probability one needs a separate (easy) argument.

## 1. Conventions

Every function is transplanted between dyadic intervals by affine maps. For a step function w > 0 on I let m = m(w) = min_I w, and let w_± be
the restrictions to I_±. *Delayed copies.* 𝒜(w) is the smallest family of step functions on I such that: w ∈ 𝒜(w); if w̃_+ ∈ 𝒜(w_+) and
w̃_− ∈ 𝒜(w_−), then the function equal to w̃_± on I_± is in 𝒜(w); if w̃_1, w̃_2 ∈ 𝒜(w), then the function equal to (transplanted) w̃_1 on I_+
and w̃_2 on I_− is in 𝒜(w).

**Lemma 0.** Let w̃ ∈ 𝒜(w). Then w̃ and w have the same distribution on I. The set of pairs {(⟨w̃⟩_J, min_J w̃) : J ∈ 𝒟(I)} is equal to the
set {(⟨w⟩_J, min_J w) : J ∈ 𝒟(I)}. In particular [w̃]_{A_1(I)} = [w]_{A_1(I)}.
Proof. Induction over the construction. Equal distribution is clear in all three cases, and it gives the same pair for J = I. For the
second rule the other pairs are those of w̃_± , i.e. those of w_±. For the third rule they are those of w̃_1 and w̃_2, i.e. those of w. ∎

*States.* P = (x, y) ∈ ℝ². Coordinates u = x+y, v = x−y. Two points R_+, R_− form a *±1 pair* if |y(R_+)−y(R_−)| = |x(R_+)−x(R_−)|, i.e. if they have
the same u or the same v.

**Definition.** 𝒮_w(P), P = (x,y), is the set of (A,B) ∈ ℝ² such that for every δ > 0 there are w̃ ∈ 𝒜(w), a step function φ̃ on I and signs
ε̃_J ∈ {−1,1} with ⟨φ̃⟩_I = x and, with ψ̃ = y + T_ε̃^I φ̃,

    ⟨w̃ 1_{ψ̃ ≥ 0}⟩_I ≥ A − δ,    ⟨|φ̃| w̃⟩_I ≤ B + δ.

By definition 𝒮_w(P) is closed, and (A,B) ∈ 𝒮_w(P), A′ ≤ A, B′ ≥ B imply (A′,B′) ∈ 𝒮_w(P). Since ⟨w̃⟩ = ⟨w⟩ and min w̃ = m,

    (A,B) ∈ 𝒮_w(P)  ⟹  A ≤ ⟨w⟩_I and B ≥ |x| m.      (1)

**Lemma 1.** Let w > 0 be a step function on I and P = (x,y).
(S1) If λ > 0 and (A,B) ∈ 𝒮_w(P), then (A, λB) ∈ 𝒮_w(λP).
(S2) If (R_+,R_−) is a ±1 pair with midpoint P and (A_±,B_±) ∈ 𝒮_{w_±}(R_±), then ½(A_++A_−, B_++B_−) ∈ 𝒮_w(P).
(S3) Let P = θP^1+(1−θ)P^2, θ ∈ [0,1], (P^1,P^2) a ±1 pair, (A_i,B_i) ∈ 𝒮_w(P^i). Then θ(A_1,B_1)+(1−θ)(A_2,B_2) ∈ 𝒮_w(P).
(S4) (0, |x|m) ∈ 𝒮_w(P). If y+|x| ≥ 0 (that is, u ≥ 0 or v ≤ 0), then (⟨w⟩_I, |x|m) ∈ 𝒮_w(P).
(S5) If P and P′ differ only in u, or only in v, by d, and (A,B) ∈ 𝒮_w(P′), then (A, B+½|d|m) ∈ 𝒮_w(P).

Proof. (S1) Replace φ̃ by λφ̃. Then ψ̃ is replaced by λψ̃, and {λψ̃ ≥ 0} = {ψ̃ ≥ 0}.

(S2) Put w̃ = w̃_±, φ̃ = φ̃_±, ε̃_J = ε̃^±_J on I_± (data for R_± and δ). Then ⟨φ̃⟩_I = x. On I_± the first term of T^I_ε̃ φ̃ is ε̃_I·(x(R_±)−x). Choose
ε̃_I ∈ {−1,1} with ε̃_I(x(R_+)−x(R_−)) = y(R_+)−y(R_−). Then ψ̃ = y(R_±)+T^{I_±}φ̃_± on I_±. Take averages.

(S3) For θ = ½ this is the proof of (S2) with two members of 𝒜(w) on I_+ and I_−. Let P_τ = τP^1+(1−τ)P^2. If τ ≤ ½, then P_τ is the midpoint of
P_0 = P^2 and P_{2τ}. If τ > ½, it is the midpoint of P_1 = P^1 and P_{2τ−1}. After n such steps, starting with τ = θ, P is written as an average
of P^1, P^2 and one point P_{τ_n} with weight 2^{-n}, where the weights of P^1 and P^2 differ from θ and 1−θ by at most 2^{-n}. At P_{τ_n} use the
element (0,|x(P_{τ_n})|m) of (S4). These elements are bounded. Let n → ∞ and use that 𝒮_w(P) is closed.

(S4) Let K ⊊ I be a dyadic interval on which w = m, as small as we like. Let φ̃ = x(|I|/|K|)1_K, w̃ = w. Then ⟨φ̃⟩ = x and ⟨|φ̃|w⟩ = |x|m. This is the
first claim. Let I = K_0 ⊃ K_1 ⊃ … ⊃ K_n = K be the dyadic chain. ⟨φ̃⟩_{K_i} = 2^i x, and φ̃ = 0 on K_i∖K_{i+1}. So for a suitable sign ε̃_{K_i} the
term of K_i is +2^i|x| on K_i∖K_{i+1} and −2^i|x| on K_{i+1}. All other terms vanish. On K_j∖K_{j+1} we get ψ̃ = y−(1+2+…+2^{j−1})|x|+2^j|x| = y+|x|. So
ψ̃ ≥ 0 on I∖K, and ⟨w1_{ψ̃≥0}⟩ ≥ ⟨w⟩−m|K|/|I|.

(S5) Let 0 < η < 1 and P″ = P′+(P−P′)/η. Then P = (1−η)P′+ηP″, and |x(P″)| ≤ |x(P′)|+|d|/(2η), because x = (u+v)/2. By (S3) and (S4)
((1−η)A, (1−η)B+½|d|m+η|x(P′)|m) ∈ 𝒮_w(P). Let η → 0. ∎ (In (S3) only the first claim of (S4) was used, so there is no circle.)

## 2. The main lemma

**Lemma 2.** Let P_± = (x_±,y_±) with |y_+−y_−| ≤ |x_+−x_−|, P = ½(P_++P_−) = (x,y), and (A_±,B_±) ∈ 𝒮_{w_±}(P_±). Then

    (A,B) := ½(A_++A_−, B_++B_−) ∈ 𝒮_w(P).

Proof. Let m_± = min w_±, so m = min(m_+,m_−). By symmetry x_+ ≥ x_−. Then u_+ ≥ u_− and v_+ ≥ v_−. If one of these is an equality, use (S2). So let
u_− < u_+ and v_− < v_+.

*Case 0: u ≥ 0 or v ≤ 0.* By (S4) (⟨w⟩,|x|m) ∈ 𝒮_w(P). By (1) A ≤ ½(⟨w_+⟩+⟨w_−⟩) = ⟨w⟩ and B ≥ ½(|x_+|m_++|x_−|m_−) ≥ |x|m.

*Case 1: u_− < u_+ < 0 < v_− < v_+.* Here v = ½(v_++v_−). Put

    λ_1 = v/v_+,  μ_1 = v/v_−;    λ_2 = κ|u_−|,  μ_2 = κ|u_+|,  κ = 2v/(|u_−|v_+ + |u_+|v_−);    Q_i = ½(λ_iP_+ + μ_iP_−).

λ_1P_+ and μ_1P_− have the same v-coordinate, namely v. λ_2P_+ and μ_2P_− have the same u-coordinate −κ|u_+||u_−|. So both are ±1 pairs, and by (S1)
and (S2)

    (½(A_++A_−), ½(λ_iB_++μ_iB_−)) ∈ 𝒮_w(Q_i),   i = 1, 2.

Both pairs satisfy λ_iv_++μ_iv_− = 2v, so Q_1 and Q_2 have v-coordinate v, and (Q_1,Q_2) is a ±1 pair. The points (λ_1,μ_1), (1,1), (λ_2,μ_2) lie on the
line λv_++μv_− = 2v, and λ_1 < 1 < λ_2, because v < v_+ and (v_++v_−)|u_−| > |u_−|v_++|u_+|v_−. So (1,1) = θ(λ_1,μ_1)+(1−θ)(λ_2,μ_2) with θ ∈ (0,1). By
linearity P = θQ_1+(1−θ)Q_2, and (S3) gives (A,B) ∈ 𝒮_w(P).

*Case 2: u < 0 < v, and u_+ ≥ 0 or v_− ≤ 0.* Always u_− < u < 0 and v_+ > v > 0. Let η > 0 be small.
If u_+ < 0, put P′_+ = P_+, (A′_+,B′_+) = (A_+,B_+). If u_+ ≥ 0, put P′_+ = (u = −η, v = v_+), (A′_+,B′_+) = (⟨w_+⟩, ½(v_++η)m_+). This belongs to 𝒮_{w_+}(P′_+)
by (S4) at the point (u,v) = (0,v_+), where x = ½v_+, and by (S5). By (1) A_+ ≤ A′_+ and B_+ ≥ ½(u_++v_+)m_+, so

    ½B′_+ + ¼|u_+−u′_+|m ≤ ½B_+ − ¼(u_+−η)m_+ + ¼(u_++η)m ≤ ½B_+ + ½ηm_+.      (2)

If v_− > 0, put P′_− = P_−, (A′_−,B′_−) = (A_−,B_−). If v_− ≤ 0, put P′_− = (u = u_−, v = η), (A′_−,B′_−) = (⟨w_−⟩, ½(|u_−|+η)m_−). In the same way this
belongs to 𝒮_{w_−}(P′_−), A_− ≤ A′_−, and ½B′_− + ¼|v_−−v′_−|m ≤ ½B_− + ½ηm_−.
For small η Case 1 applies to P′_±. So ½(A′_++A′_−, B′_++B′_−) ∈ 𝒮_w(P′), P′ = ½(P′_++P′_−). P and P′ differ by ½|u_+−u′_+| in u and by ½|v_−−v′_−| in v.
Apply (S5) twice and (2): (A, B+½η(m_++m_−)) ∈ 𝒮_w(P). Let η → 0. ∎

## 3. Proof of Theorem 1

**Proposition 3.** Let w > 0, φ be step functions on I, ε_J ∈ [−1,1], y ∈ ℝ, ψ = y+T_ε^Iφ. Then (⟨w1_{ψ≥0}⟩_I, ⟨|φ|w⟩_I) ∈ 𝒮_w(⟨φ⟩_I, y).

Proof. Induction on the number n of generations after which w and φ are constant. n = 0: φ = x is constant, ψ = y, and φ̃ = φ, w̃ = w will do. Step
n−1 → n: on I_± the first term of T_ε^Iφ is ε_I(x_±−x), x_± = ⟨φ⟩_{I_±}, x = ⟨φ⟩_I. So ψ = y_±+T_ε^{I_±}φ on I_± with y_± = y+ε_I(x_±−x). Then
|y_+−y_−| = |ε_I||x_+−x_−| ≤ |x_+−x_−|, and (x,y) is the midpoint of (x_±,y_±). Apply the induction hypothesis on I_± and Lemma 2. ∎

Theorem 1 follows with y = y_0−1 (then ψ−1 ≥ 0 means ψ ≥ 1), with δ replaced by δ·min(1,1/|I|), and with Lemma 0. ∎

*Remark on (a).* The property "for every J there is J′" alone gives [w̃] ≤ [w]. The equality uses that all pairs of w occur for w̃, which
Lemma 0 contains. *Where one-sidedness is used:* only in (S1) and (S4). For {|ψ| ≥ 1} there is no scaling invariance.

## 4. Proof of Theorem 2

Clearly C_{{−1,1}} ≤ C_{[−1,1]} and C^ℝ_{{−1,1}} ≤ C^ℝ_{[−1,1]}. Let C = C_{{−1,1}}(Q), which is finite.

**C_{[−1,1]} ≤ C.** Let [w]_{A_1(I)} ≤ Q, φ ∈ L¹(I,w), ε_J ∈ [−1,1], λ > λ′ > 0. As ess inf_I w ≥ ⟨w⟩_I/Q > 0, φ ∈ L¹(I). Let E_n be the averaging over the dyadic
intervals of generation n, w_n = E_nw, φ_n = E_nφ. Then [w_n]_{A_1(I)} ≤ Q, because ⟨w_n⟩_J = ⟨w⟩_J and min_J w_n ≥ ess inf_J w for J of generation ≤ n, and
w_n is constant on smaller intervals. By the A_1 condition w_n ≤ Qw a.e., and w_n → w a.e. Since |φ_n| ≤ E_n|φ|,

    ∫|φ_n|w_n ≤ ∫(E_n|φ|)w_n = ∫|φ|w_n → ∫|φ|w      (dominated convergence).

ψ_n := T_εφ_n is the sum of the terms of T_εφ with J of generation < n, so ψ_n → T_εφ a.e. by Burkholder's theorem. {ψ_n ≥ λ′} is a union of intervals of
generation n, so w{ψ_n ≥ λ′} = w_n{ψ_n ≥ λ′}. By Theorem 1 for φ_n/λ′, w_n, y_0 = 0, by the definition of C for w̃, φ̃ and by δ → 0, w_n{ψ_n ≥ λ′} ≤ (C/λ′)∫|φ_n|w_n.
A.e. point of {T_εφ ≥ λ} lies in {ψ_n ≥ λ′} for all large n. By Fatou's lemma w{T_εφ ≥ λ} ≤ liminf w{ψ_n ≥ λ′} ≤ (C/λ′)∫|φ|w. Let λ′ → λ.

**T_ε on ℝ is well defined.** Let t ∈ ℝ, J_0 ∋ t dyadic, J_k its k-th ancestor. Then w(J_k∖J_{k−1}) ≥ ½|J_k| ess inf_{J_k}w ≥ w(J_k)/(2Q), so w(J_{k−1}) ≤ (1−1/(2Q))w(J_k), and
|J_k|^{-1}∫_{J_k}|φ| ≤ (|J_k| ess inf_{J_k}w)^{-1}∫|φ|w ≤ Q w(J_k)^{-1}∫|φ|w. So the terms of the J_k, k ≥ 1, form an absolutely convergent series, and each of them is
constant on J_0. The terms with J ⊂ J_0 are handled by Burkholder's theorem on J_0.

**C^ℝ_𝓔 ≤ C_𝓔.** Let J_k = [0,2^k). On J_k we have T_εφ = T_ε^{J_k}φ+c_k with a constant c_k, and c_k → 0 as the tail of an absolutely convergent series. So
w{t ∈ J_k : T_εφ ≥ λ} ≤ C_𝓔(λ−|c_k|)^{-1}∫_{J_k}|φ|w for large k. Let k → ∞, do the same on (−∞,0), and add.

**C_𝓔 ≤ C^ℝ_𝓔.** Let w, φ, ε be data on I. If I is not a dyadic interval of ℝ, transplant. Extend w to ℝ with period |I|. For dyadic J ⊋ I′, I′ a translate of
I, J is a union of translates of I. So [w]_{A_1} on ℝ is equal to [w]_{A_1(I)}. Extend φ by 0. With x = ⟨φ⟩_I the k-th ancestor of I contributes the constant
±ε2^{-k}x on I. Choose its ε ∈ {−1,1} ⊂ 𝓔 such that this is 2^{-k}|x| ≥ 0. Then T_εφ ≥ T_ε^Iφ on I, and w{t ∈ I : T_ε^Iφ ≥ λ} ≤ w{T_εφ ≥ λ} ≤ (C^ℝ_𝓔/λ)∫_I|φ|w. ∎

## 5. Proof of Theorem 3

𝐁_{{−1,1}} ≤ 𝐁_{[−1,1]} is trivial. Let φ, w, ε be admissible for 𝐁_{[−1,1]}(x) and A = |I|^{-1}w{ψ ≥ 0}. Let 0 < δ < 1. Proposition 3 with y = x_2 gives w̃, φ̃, ε̃_J ∈ {−1,1} with
⟨φ̃⟩ = x_1, ⟨w̃⟩ = x_4, min w̃ = x_5, [w̃] ≤ Q, |I|^{-1}w̃{ψ̃ ≥ 0} ≥ A−δ and X := ⟨|φ̃|w̃⟩ ≤ x_3+δ. Only ⟨|φ̃|w̃⟩ = x_3 has to be corrected.

*Lowering the cost.* Let 2^{-n} be the smallest power of 2 with 2^{-n} ≥ δ/(x_3−|x_1|x_5) (δ small). Divide I into 2^n equal intervals. On one of them put a copy of w and
the function x_1(|I′|/|K|)1_K of (S4). On the others put copies of w̃ and φ̃. All these functions have mean x_1, so the terms of the first n generations vanish.
The new weight is in 𝒜(w). The new cost is X−2^{-n}(X−|x_1|x_5) ≤ x_3 if X > x_3, because then X−x_3 ≤ δ ≤ 2^{-n}(x_3−|x_1|x_5). If X ≤ x_3, change nothing. In both
cases the cost is now ≤ x_3, and the reward is ≥ (1−2^{-n})(A−δ) → A as δ → 0.

*Raising the cost.* Let K be a dyadic interval with w(K) ≤ δ|I| (w now the new weight) on which the new w and φ are constant. Add c(1_{K_+}−1_{K_−}) to φ. The cost is a continuous
function of c and tends to ∞, so it is exactly x_3 for some c ≥ 0. The mean x_1 is not changed, and ψ is changed only on K. The reward changes by at most δ.

So 𝐁_{{−1,1}}(x) ≥ A−o(1) as δ → 0. ∎

## 6. Proof of Corollary 4

{|T_εφ| ≥ λ} = {T_εφ ≥ λ} ∪ {T_ε(−φ) ≥ λ}, so C^{(2)}_{[−1,1]} ≤ 2C_{[−1,1]} = 2C_{{−1,1}} by Theorem 2. {T_εφ ≥ λ} ⊂ {|T_εφ| ≥ λ} gives C_{{−1,1}} ≤ C^{(2)}_{{−1,1}}. ∎

## 7. Tests

1. *Q = 1.* Then w is constant, and for w = 1, x_2 < 0 one has 𝐁(x) = 1−(x_2+x_3)²/(x_2²−x_1²) if x_2+x_3 < 0 and 𝐁(x) = 1 otherwise ([NRVV], Theorem 2.4). This function is concave
in all directions |Δx_2| ≤ |Δx_1|, because s²/r is convex and decreasing in r > 0, and x_2²−x_1² is concave in these directions. This agrees with Theorem 3.
2. *φ has to be changed.* E(x²−y²) is preserved by ±1 steps, while a step with |ε| < 1 increases it. So a ±1 walk from P cannot end exactly at P_+ and P_− (with a
bounded walk). The scaling (S1) avoids this: the end points are λ_iP_+ and μ_iP_−.
3. *Where the argument stops for {|ψ| ≥ 1}.* (S1) fails, because {|ψ| ≥ 1} is not invariant under scaling. This agrees with the list "Not claimed".
4. *Exact check of Case 1.* All identities and inequalities of Case 1 of Lemma 2 were verified in rational arithmetic for 20000 random pairs P_+, P_−: no failure.
5. *Check of the whole construction.* The proof of Theorem 1 was implemented literally (dyadic halving with n steps in (S3), η in (S5), small K in (S4)), for random
w (lognormal), φ (Gaussian), ε_J (uniform in [−1,1]), y < 0. The mean of φ̃, the signs ε̃_J ∈ {−1,1} and the inclusion of the pairs (⟨w̃⟩_J, min_J w̃) in the pairs of w
were checked in every case. One generation, 40 data: the cost never increased, and the largest loss of reward was 2.6·10^{-2}, 1.6·10^{-3}, 9.8·10^{-5} for n = 8, 14, 20.
Two generations, 6 data outside the win region with ⟨w1_{ψ≥0}⟩ between 0.1⟨w⟩ and 0.9⟨w⟩: again no increase of the cost, and the largest loss of reward, divided by
⟨w⟩, was 0.158, 0.045, 0.012 for n = 4, 6, 8. The code is not stored in the repository, since no code folder was named for this task. These checks are not part
of the proof.
6. *A property which is false.* For a fixed tree of the weight the value function is in general not convex in x_2 (seen numerically for weights with four values), so a
proof by convexity in ε for fixed φ does not work for a fixed w. Convexity along rays, which is (S1), is what is needed.

## 8. Literature (searched on 22 December 2026 from 00:47 PT, after Sections 1–6 were on file at 00:35 PT)

* [NRVV] F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg, *On weak weighted estimates of the martingale transform and a dyadic shift*, Anal. PDE 11 (2018), 2089–2109,
  arXiv:1612.03958. The inequality (1) is studied for |ε_J| ≤ 1. For w = 1 the coincidence of the constants for ±1 and [−1,1] is Corollary 2.7. It is deduced from the explicit
  formula of Theorem 2.4, and the text says that the coincidence "is absolutely not evident". No statement about the coincidence for A_1 weights was found there.
* A. Reznikov, A. Volberg, *The weak type estimates of two different martingale transforms coincide*, in: Analysis of Operators on Function Spaces, Trends in Mathematics (2019),
  259–274. Only the abstract was accessible: the unweighted case, by the precise form of the Bellman function.
* A. K. Lerner, S. Ombrosi, C. Pérez, Math. Res. Lett. 16 (2009), 149–156: the black box C_{[−1,1]}(Q) < ∞, as quoted in [NRVV], Theorem 1.2.

Searches of titles and abstracts on arXiv (martingale transform with weak type and weights, A_1 conjecture, Muckenhoupt–Wheeden, Bellman functions) gave no paper with the
weighted statements. **Verdict:** Theorems 1–3 were not found for Q > 1; for Q = 1 Theorems 2 and 3 are known. No result from a web copy of this repository appeared.
