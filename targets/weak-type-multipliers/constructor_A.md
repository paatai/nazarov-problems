Curated by Paata Ivanisvili

# N026: multipliers |ε_J| ≤ 1 and ε_J = ±1 give the same weighted weak-type constant

**Problem:** N026 (arXiv:1506.04710, §3.4: "Suppose that we are allowed to transform the martingale not just by ε_J = ±1 but by any |ε_j| ≤ 1 (it is not clear whether this is the same for weak norm estimate, probably yes)").
**Times (PT):** started 21 December 2026, 21:53; proof found 22:30; this version 23:28.

**Status: PROVED** for the weak-type estimate as it is defined in both sources, i.e. for the level sets {T_εφ ≥ λ} (arXiv:1612.03958, (1.1); arXiv:1506.04710, (3.2)): **C_{[−1,1]}(Q) = C_±(Q) for every Q ≥ 1**, on a dyadic interval and on ℝ. More is true: the two Bellman functions coincide, and the replacement of |ε_J| ≤ 1 by ±1 can be done *weight by weight* (after inserting steps in which the mean of the weight does not change; this does not change [w]_{A_1}). In particular there is now a proof without any formula in the unweighted case (Corollary 2.7 of arXiv:1612.03958, "absolutely not evident").
**Not proved:** equality for the two-sided level sets {|T_εφ| ≥ λ} (the usual quasi-norm of L^{1,∞}(w)); there we prove C^{(2)}_{[−1,1]}(Q) ≤ 2C^{(2)}_±(Q) (the known factor was 4(1+log 2) ≈ 6.8), and lattice computations show no difference. **Not claimed:** equality of the norms for one fixed weight, any value of the constants, any formula for the Bellman function.

---

## 1. Claims (self-contained)

**Notation.** 𝒟(I): dyadic subintervals of a dyadic interval I; J_±: the halves of J; h_J: Haar function, ‖h_J‖_2 = 1; ⟨g⟩_J: mean over J; for a weight w > 0, w(E) = ∫_E w and [w]_{A_1(I)} = sup_{J∈𝒟(I)} ⟨w⟩_J/ess inf_J w. For φ ∈ L¹(I) and ε = (ε_J), T_ε^Iφ = Σ_{J∈𝒟(I)} ε_J(φ,h_J)h_J. "Step function on I": constant on the dyadic intervals of some generation.

For 𝓔 = {−1,1} or 𝓔 = [−1,1] let C_𝓔(Q) be the best constant in

w{t ∈ I: T_ε^Iφ(t) ≥ λ} ≤ (C/λ) ∫_I |φ| w for all dyadic I, [w]_{A_1(I)} ≤ Q, φ ∈ L¹(I,w), ε_J ∈ 𝓔, λ > 0,  (1)

and let C^ℝ_𝓔(Q) be the best constant in the same inequality on ℝ (all dyadic intervals of ℝ, [w]_{A_1} ≤ Q on ℝ, φ ∈ L¹(ℝ,w)). Write C_± for 𝓔 = {−1,1}.

> **Theorem 1 (weight by weight).** Let w > 0 and φ be step functions on I, |ε_J| ≤ 1, y_0 ∈ ℝ, ψ = y_0 + T_ε^Iφ. For every δ > 0 there are step functions w̃ > 0, φ̃ on I and signs ε̃_J ∈ {−1,1} such that, with ψ̃ = y_0 + T_ε̃^Iφ̃,
> (a) w̃ has the same distribution as w; ⟨φ̃⟩_I = ⟨φ⟩_I; for every J ∈ 𝒟(I) there is J′ ∈ 𝒟(I) with (⟨w̃⟩_J, min_J w̃) = (⟨w⟩_{J′}, min_{J′} w), and J′ = I for J = I; hence [w̃]_{A_1(I)} = [w]_{A_1(I)};
> (b) ⟨|φ̃|w̃⟩_I ≤ ⟨|φ|w⟩_I + δ;
> (c) w̃{ψ̃ ≥ 1} ≥ w{ψ ≥ 1} − δ.

> **Theorem 2.** C_{[−1,1]}(Q) = C_±(Q) = C^ℝ_{[−1,1]}(Q) = C^ℝ_±(Q) for every Q ≥ 1.

> **Theorem 3 (Bellman functions).** For x ∈ ℝ⁵ with x_3 > |x_1|x_5, 0 < x_5 ≤ x_4 ≤ Qx_5 let 𝐁_𝓔(x) = sup |I|^{−1}w{ψ ≥ 0} over all step functions φ, w and multipliers ε_J ∈ 𝓔 with [w]_{A_1(I)} ≤ Q, ψ = x_2 + T_ε^Iφ and ⟨φ⟩_I = x_1, ⟨|φ|w⟩_I = x_3, ⟨w⟩_I = x_4, min_I w = x_5. Then 𝐁_{[−1,1]} = 𝐁_±.

> **Corollary 4 (two-sided sets).** Let C^{(2)}_𝓔(Q) be the best constant in (1) with {|T_ε^Iφ| ≥ λ} instead of {T_ε^Iφ ≥ λ}. Then C^{(2)}_±(Q) ≤ C^{(2)}_{[−1,1]}(Q) ≤ 2C_±(Q) ≤ 2C^{(2)}_±(Q).

**Remark (generality).** The proof does not use A_1. If the cost is ⟨|φ|v⟩_I with a second step weight v, Theorem 1 holds for the pair (w,v) with the same proof (min_J v replaces min_J w in the proof, both weights are transported together). So the constants for |ε_J| ≤ 1 and ε_J = ±1 agree for L¹(v) → L^{1,∞}(w) over *every* class of pairs of dyadic weights that is defined by conditions on the laws of (w,v) on single dyadic intervals (all A_p classes, A_∞, two-weight A_1 classes, a fixed bound for v = Mw, …).

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorems 1, 2, 3, Corollary 4 | [proved] §3 |
| Constructive version of Theorem 1 on 4000 random trees (737 151 steps, each checked to be an exact ±1 step; cost never larger, loss of level set ≤ 3·10⁻⁸ for waiting depth 26) | [numerical check of the proof] `code_A/replace_eps_by_signs.py`, `code_A/checks.log` |
| Bellman functions on lattices, one-sided: |ε| ≤ 1 moves gain nothing (≤ 10⁻¹³), Q = 1, 1.5, 2, 3, 4 | [numerical] `code_A/lattice_bellman.c`, `checks.log` |
| Two-sided level sets: the same on lattices (one coarse lattice, Q = 5, N = 24, shows 0.006; it disappears for N = 32, 40, 48) | [numerical], equality **not proved** |

## 3. Proof

### 3.1 Coordinates
For a state (x,y) (x = value of φ, y = value of ψ) put p = (1−y−x)/2, q = (1−y+x)/2, i.e. **x = q−p, 1−y = p+q**; P = (p,q) ∈ ℝ². If φ moves by ±d on J_± and ψ by ±εd, then p moves by ∓(1+ε)d/2 and q by ±(1−ε)d/2. So

* ε = ±1: exactly one of the coordinates p, q moves (*axis-parallel step*);
* |ε| ≤ 1: Δp·Δq ≤ 0 for Δ = P_{J_+}−P_{J_−}, and conversely.

ψ ≥ 1 means p+q ≤ 0; then P lies in **R = {p ≤ 0 or q ≤ 0}**.

### 3.2 Stretched copies and the minimal cost
Let w be constant on the intervals of generation N of I. A *node* is J ∈ 𝒟(I) of generation ≤ N, a *leaf* a node of generation N; w_J = ⟨w⟩_J, m_J = min_J w. For a node J define a family 𝒞_J of step weights w̃ on dyadic intervals L together with labels (each terminal interval of L carries the name of a leaf n ⊂ J, and w̃ = w_n there) by the rules
 (L) if J is a leaf, the constant w_J on L, one terminal interval with label J, belongs to 𝒞_J;
 (S) *split*: if J is not a leaf and the restrictions to L_+, L_− belong to 𝒞_{J_+}, 𝒞_{J_−}, then the weight on L belongs to 𝒞_J;
 (W) *waiting*: if both restrictions to L_± belong to 𝒞_J, the weight on L belongs to 𝒞_J.
By induction: the mean and the minimum of w̃ over L are w_J, m_J; the terminal intervals with label n occupy the fraction |n|/|J| of L; every dyadic subinterval of L that contains a terminal interval is in 𝒞_{J′} for some node J′ ⊂ J (and on smaller intervals w̃ is constant = w_n). So any member of 𝒞_I satisfies (a) of Theorem 1.

Let T be the set of leaves on which ψ ≥ 1. A *±plan* at a node J from P is a member of 𝒞_J on some L with a step function φ̃ on L (subordinate to the terminal intervals) with mean x, and signs ±1, ψ̃ = y + T_ε̃^Lφ̃, P ↔ (x,y). Its *cost* is ⟨|φ̃|w̃⟩_L, its *defect* is the relative measure in L of the terminal intervals with label in T and ψ̃ < 1. For δ > 0 let g_J^δ(P) be the infimum of the costs of ±plans at J from P with defect ≤ δ, and **g_J(P) = lim_{δ→0} g_J^δ(P) = sup_δ g_J^δ(P)**.

**Properties.** (|x| = |q−p|.)

(P1) g_J(tP) = t g_J(P), t > 0. *(φ̃ and 1−ψ̃ can be multiplied by t; the sign of 1−ψ̃ does not change.)*

(P2) g_J(P) ≥ m_J|x|. If P ∈ R, or if no leaf in J belongs to T, then **g_J(P) = m_J|x|**.
*Proof.* The lower bound: ⟨|φ̃|w̃⟩_L ≥ m_J|⟨φ̃⟩_L|. *Upper bound:* choose a leaf n ⊂ J with w_n = m_J; by (W) there is a member of 𝒞_J with a terminal interval E of label n of relative measure η as small as we like. Let φ̃ = x/η on E and 0 elsewhere. The cost is m_J|x|. If there is no leaf of T in J, the defect is 0 for any signs. Let P ∈ R. If x ≥ 0, then p = min(p,q) ≤ 0; take all ε̃ = −1 (only q moves), so 1−ψ̃ = 1−y+φ̃−x = 2p+φ̃, and 1−ψ̃ = 2p ≤ 0 off E. If x < 0, then q ≤ 0; take all ε̃ = +1, so 1−ψ̃ = 1−y−φ̃+x = 2q−φ̃ = 2q ≤ 0 off E. In both cases the defect is ≤ η. ∎

(P3) *(split)* If J is not a leaf, P = ½(P_++P_−) and p_+ = p_− or q_+ = q_−, then g_J(P) ≤ ½(g_{J_+}(P_+)+g_{J_−}(P_−)).
(P4) *(waiting)* If P = ½(P_++P_−) and p_+ = p_− or q_+ = q_−, then g_J(P) ≤ ½(g_J(P_+)+g_J(P_−)).
*Proof.* Put near-optimal ±plans from P_± on L_±; the first step is axis-parallel, i.e. a ±1 step, and costs and defects are averaged. ∎

(P5) g_J(P) ≤ m_J(p+q) if p, q ≥ 0.
*Proof.* If pq = 0 this is (P2). Let p, q > 0. Use k waiting steps (p,q) → (0,q) or (2p,q) → (0,q) or (4p,q) → …. We are at (0,q) with probability 1−2^{−k}: continue with cost ≤ m_Jq+δ and defect ≤ δ/2; and at (2^kp,q) with probability 2^{−k} ≤ δ/2: continue with the plan of (P2) which ignores T, cost m_J|2^kp−q|. The total defect is ≤ δ, the total cost at most m_Jq+δ+m_J(p+2^{−k}q). Let k → ∞, then δ → 0. ∎

(P6) *g_J is convex and positively homogeneous of degree one on {q > 0} and on {p > 0}; hence g_J(A+B) ≤ g_J(A)+g_J(B) if A, B are both in {q > 0}, or both in {p > 0}.*
*Proof.* By (P4) p ↦ g_J(p,q) is midpoint convex on ℝ for each q, and it is locally bounded by (P2), (P5); so it is convex (Bernstein–Doetsch). For q > 0, (P1) gives g_J(p,q) = q·k(p/q), k(r) = g_J(r,1) convex on ℝ. This is the perspective of a convex function, so it is jointly convex on {q > 0}: with q = θq_1+(1−θ)q_2, k((θp_1+(1−θ)p_2)/q) ≤ (θq_1/q)k(p_1/q_1)+((1−θ)q_2/q)k(p_2/q_2). The half-plane {p > 0} is treated in the same way. ∎

### 3.3 The key lemma
> **Lemma 5.** Let J be a node, not a leaf, P = ½(P_++P_−), and (p_+−p_−)(q_+−q_−) ≤ 0. Then g_J(P) ≤ ½(g_{J_+}(P_+)+g_{J_−}(P_−)).

*Proof.* Write g = g_J, g_± = g_{J_±}. By symmetry (exchange the names of J_+ and J_−) let **p_+ ≤ p_− and q_+ ≥ q_−**. By (P2), and since m_J = min(m_{J_+},m_{J_−}): for P_± ∈ R, g(P_±) = m_J|x_±| ≤ m_{J_±}|x_±| = g_±(P_±). (2)

*Case 1: P_+, P_− ∈ R.* If P ∈ R, then g(P) = m_J|x| ≤ ½m_J(|x_+|+|x_−|). If P ∉ R, then p, q > 0, so p_− > 0 and q_+ > 0, hence p_+ ≤ 0 and q_− ≤ 0, and by (P5) g(P) ≤ m_J(p+q) ≤ ½m_J(p_−+q_+) ≤ ½m_J(|x_−|+|x_+|). Use (2).

*Case 2: exactly one of P_± is in R.* Let P_+ ∈ R, P_− ∉ R. Then q_+ ≥ q_− > 0, so p_+ ≤ 0. Put A = ½(P_+/q_++P_−/q_−). Then

P = q_−·A + (1−q_−/q_+)·½P_+,  q_− > 0, 1−q_−/q_+ ≥ 0,  (3)

and A, P_+ ∈ {q > 0}. By (P6), (P1), by (P3) for A (both points have second coordinate 1) and by (2),

g(P) ≤ q_−·½(g_+(P_+)/q_++g_−(P_−)/q_−) + (1−q_−/q_+)·½g_+(P_+) = ½g_+(P_+)+½g_−(P_−).

If P_− ∈ R, P_+ ∉ R, exchange the roles of p and q (and of + and −): p_− ≥ p_+ > 0, q_− ≤ 0, and P = p_+·½(P_+/p_++P_−/p_−)+(1−p_+/p_−)·½P_− in {p > 0}.

*Case 3: P_+, P_− ∉ R*, so all four coordinates are positive. Let u = p_−/p_+ ≥ 1, v = q_+/q_− ≥ 1. If u = v = 1, use (P3). Otherwise uv > 1; put

A = ½(P_+/q_++P_−/q_−), B = ½(P_+/p_++P_−/p_−), α = q_+(u−1)/(uv−1) ≥ 0, β = p_+u(v−1)/(uv−1) ≥ 0.

Then α/q_++β/p_+ = 1 and α/q_−+β/p_− = (v(u−1)+(v−1))/(uv−1) = 1, so **P = αA+βB**. The two points defining A have equal second coordinates, those defining B equal first coordinates. By (P6), (P1), (P3),

g(P) ≤ αg(A)+βg(B) ≤ ½(α/q_++β/p_+)g_+(P_+) + ½(α/q_−+β/p_−)g_−(P_−) = ½(g_+(P_+)+g_−(P_−)). ∎

(In words: the step with |ε| < 1 is replaced by waiting steps on a line q = const to two points; from one of them a +1 split, from the other a −1 split leads to *rescaled copies* of the two old positions; the random scaling factors have mean 1 on each half, and cost and level set are compatible with scaling. The condition Δp·Δq ≤ 0 is exactly what makes (1,1) a positive combination of (1/q_+,1/q_−) and (1/p_+,1/p_−).)

### 3.4 Proof of Theorem 1
For a node J let y_J be the value on J of y_0+Σ_{J′⊋J}ε_{J′}(φ,h_{J′})h_{J′}, x_J = ⟨φ⟩_J, P_J ↔ (x_J,y_J). By 3.1, P_J = ½(P_{J_+}+P_{J_−}) with (p_{J_+}−p_{J_−})(q_{J_+}−q_{J_−}) ≤ 0. Lemma 5 and induction over the generations give

g_I(P_I) ≤ 2^{−N} Σ_{leaves n} g_n(P_n).

(We may assume that φ is constant on the leaves, by increasing N.) If n ∈ T, then 1−y_n = p_n+q_n ≤ 0, so P_n ∈ R; if n ∉ T, there is no leaf of T in n. In both cases g_n(P_n) = m_n|x_n| by (P2). Hence **g_I(P_I) ≤ ⟨|φ|w⟩_I**. Let δ′ = δ/(1+|I|max w). By the definition of g_I there is a ±plan at I from P_I, with L = I after an affine change of variable, with cost ≤ ⟨|φ|w⟩_I+δ′ and defect ≤ δ′. (a) and (b) hold; (c): the terminal intervals with label in T have total w̃-measure w{ψ ≥ 1}, and those of them with ψ̃ < 1 have w̃-measure at most δ′|I|max w ≤ δ. ∎

### 3.5 Proof of Theorem 2
C_± ≤ C_{[−1,1]} < ∞ (Lerner–Ombrosi–Pérez; or Corollary 2 of `targets/weak-type-supersolution/constructor_A.md`).

*Step functions.* Let φ, w be step functions, [w]_{A_1(I)} ≤ Q, |ε_J| ≤ 1, λ = 1 (replace φ by φ/λ). Theorem 1 with y_0 = 0 and (1) for w̃, φ̃, ε̃ give w{T_ε^Iφ ≥ 1} ≤ w̃{T_ε̃^Iφ̃ ≥ 1}+δ ≤ C_±(Q)(∫_I|φ|w+δ|I|)+δ; let δ → 0.

*General φ, w.* Let w_n = E_nw, φ_n = E_nφ be the averages over the intervals of generation n. Then [w_n]_{A_1(I)} ≤ Q. (φ ∈ L¹(I) because w ≥ ⟨w⟩_I/Q a.e.) On J of generation n, |φ_n|w_n ≤ ⟨|φ|⟩_J·Q ess inf_J w ≤ Q⟨|φ|w⟩_J, so |φ_n|w_n ≤ Q E_n(|φ|w) is uniformly integrable; it converges a.e. to |φ|w, hence ∫_I|φ_n|w_n → ∫_I|φ|w. ψ_n = T_ε^Iφ_n is the partial sum of ψ = T_ε^Iφ, it is constant on intervals of generation n, and ψ_n → ψ a.e. (Burkholder). So for 0 < δ < λ, by Fatou,

w{ψ ≥ λ} ≤ liminf_n w{ψ_n ≥ λ−δ} = liminf_n w_n{ψ_n ≥ λ−δ} ≤ (C_±(Q)/(λ−δ)) ∫_I|φ|w.

Let δ → 0: C_{[−1,1]}(Q) ≤ C_±(Q).

*The line.* We show C^ℝ_𝓔(Q) = C_𝓔(Q) for both 𝓔. "≥": let I, w, φ, ε be as in (1); we may take I = [0,|I|). Extend w periodically with period |I| and φ by 0. If J ∈ 𝒟, |J| ≥ |I|, then ⟨w⟩_J = ⟨w⟩_I and ess inf_J w = ess inf_I w, so [w]_{A_1} ≤ Q on ℝ. Let x_0 = ⟨φ⟩_I and let J_k be the k-th dyadic ancestor of I. On I the term of J_k in T_εφ is ε_{J_k}x_02^{−k}. With ε_{J_1} = 1, ε_{J_k} = −1 for k ≥ 2 the sum of these terms is x_0(½−½) = 0, so T_εφ = T_ε^Iφ on I. "≤": let φ ∈ L¹(ℝ,w), I_N = [0,2^N). The sibling of I_{k−1} in I_k has w-measure ≥ ½|I_k| ess inf_{I_k} w ≥ w(I_k)/(2Q), so w(I_k) ≥ (1−1/(2Q))^{−1}w(I_{k−1}) grows geometrically, and |⟨φ⟩_{I_k}| ≤ ⟨|φ|w⟩_{I_k}/ess inf_{I_k} w ≤ Q∫|φ|w/w(I_k) is summable. So T_εφ = T_ε^{I_N}φ+r_N on I_N with constants r_N → 0, and (1) gives w{t ∈ I_N: T_εφ ≥ λ} ≤ C_𝓔(Q)(λ−|r_N|)^{−1}∫_{I_N}|φ|w. Let N → ∞; treat (−∞,0) in the same way and add. ∎

### 3.6 Proof of Theorem 3
𝐁_± ≤ 𝐁_{[−1,1]} is trivial. As a function of x_3 ∈ (|x_1|x_5,∞), 𝐁_± is midpoint concave (put functions with data x_3±a on the two halves of I; the first Haar coefficient of φ is 0) and 0 ≤ 𝐁_± ≤ x_4, so it is concave, hence continuous. Let (φ,ψ,w) be admissible for 𝐁_{[−1,1]}(x). Theorem 1 (applied to ψ+1, level 1) gives a triple with multipliers ±1 and with the data x_1, x_2, x_4, x_5, x_3′ ≤ x_3+δ and w̃{ψ̃ ≥ 0} ≥ w{ψ ≥ 0}−δ. Choose a dyadic interval E of measure ≤ δ|I| on which φ̃, w̃ are constant, and add to φ̃ the function A(1_{E_+}−1_{E_−}): the mean of φ̃ does not change, ⟨|φ̃|w̃⟩_I grows continuously from x_3′ to ∞ as A goes from 0 to ∞, and ψ̃ changes only on E. For a suitable A the third datum is x_3+δ. So 𝐁_±(x_1,x_2,x_3+δ,x_4,x_5) ≥ |I|^{−1}w{ψ ≥ 0}−δ/|I|−δ max w. Let δ → 0 and take the supremum. ∎

### 3.7 Proof of Corollary 4
{|T_ε^Iφ| ≥ λ} = {T_ε^Iφ ≥ λ} ∪ {T_{−ε}^Iφ ≥ λ}, so C^{(2)}_{[−1,1]} ≤ 2C_{[−1,1]} = 2C_± ≤ 2C^{(2)}_±. ∎

## 4. What this means for the sheet, and what stays open

* The source asks whether transforms by |ε_J| ≤ 1 and by ε_J = ±1 are "the same for weak norm estimate, probably yes". In the source the estimate is the one for w{Σε_J(φ,h_J)h_J > λ} ((3.2) there, (1.1) in arXiv:1612.03958), and the coincidence known in the unweighted case (Corollary 2.7 of arXiv:1612.03958) is the coincidence of the corresponding Bellman functions. In this sense the answer is **yes, for every Q**, also for the Bellman functions themselves.
* **Open:** the two-sided quasi-norm sup_λ λw{|T_εφ| > λ}. Where the proof stops: homogeneity. For one level the set of positions with ψ ≥ 1 is a cone in (φ,1−ψ), and a rescaled copy of a strategy is a strategy. With two levels ±1 only enlarging copies is allowed. For *prescribed* disjoint sets T^±, on which ψ ≥ 1 resp. ψ ≤ −1 is required, the minimal costs for ±1 and |ε| ≤ 1 differ (numerically, on trees with one split; differences up to 0.08 that are stable under refinement of the lattice); so a proof has to use the freedom to choose which leaves go up and which go down. The numerical evidence (Bellman functions for Q ≤ 5 on lattices; random fixed weights) is for equality. The two-sided constant is strictly larger than the one-sided one (Q = 2: about 4.69 against about 4.55 on comparable lattices, numerical), so the two-sided case cannot be reduced to Theorem 2.

## 5. Literature

**Read:** arXiv:1506.04710v1 and arXiv:1612.03958v1 (complete); A. Reznikov, A. Volberg, *The weak type estimates of two different martingale transforms coincide*, 2019, DOI 10.1007/978-3-030-14640-5_11 (abstract: unweighted; "The proof uses the precise form of the Bellman function"); the published version of the source, Anal. PDE 11 (2018), 2089–2109, §2.
**Searched (21 December 2026):** arXiv abstracts "martingale transforms" & coincide (4, unrelated), "martingale transform" & "weak type" (8), & weighted (1), "differentially subordinate" & weighted (4, unrelated); web (2 queries); all works citing arXiv:1506.04710 (22 records) and arXiv:1612.03958 (20 records), Reznikov–Volberg 2019 (1) and Osękowski 2017, 2021 (Semantic Scholar, OpenAlex; titles checked, close ones opened, e.g. Ivanisvili–Volberg, arXiv:1711.10578: C(Q) ≥ cQ log Q for ±1 transforms, no comparison of the two classes). No statement about equality with weights was found. A machine-written web summary says that the 2018 paper "extends this to the weighted A_1 case"; this is wrong: Corollary 2.7 is in the unweighted §2, and the first source calls the weighted statement unclear.
**Verdict.** Theorems 1–3: NEW AS FAR AS WE CAN TELL. The unweighted case of Theorem 3 is known (by the explicit formula); the proof here is new as far as we can tell.
**Credit.** The question and the coordinates y_1, y_2 are from Nazarov–Reznikov–Vasyunin–Volberg. The perspective-function argument and the use of extra steps ("waiting") are standard tools of the Bellman/laminate method.

## 6. Where an auditor should attack

1. **(P2)** for P ∈ R: which coordinate has to move in which case (x ≥ 0, x < 0), and that the exceptional set E is counted in the defect.
2. **(P6)**: midpoint convexity plus local boundedness; the perspective argument needs convexity of r ↦ g_J(r,1) on all of ℝ (also r ≤ 0), used in Case 2.
3. **Lemma 5, Case 3**: the algebra α/q_−+β/p_− = 1; Case 2: (3) and the use of (2) at the node J itself (positions in R are paid with m_J before the split).
4. The defect: g_J is a limit δ → 0 of infima; it is not claimed that the infimum is attained.
5. Section 3.5: w̃ is a different weight with the same A_1 constant; only the supremum over weights is compared. In the general case the passage from φ_n, w_n to φ, w.
6. The definition of the constants: one-sided level sets, as in the sources.

## 7. Proposed text for the sheet (LaTeX)

```latex
\textbf{Our progress:} solved for the weak-type estimate as defined in the source (level sets $\{T_\varepsilon\varphi\ge\lambda\}$): equality for every $Q$. Two-sided level sets: open (factor $2$).

\begin{theorem*}
For $Q\ge1$ let $C_{\mathcal E}(Q)$ be the best constant in
$w\{t\in I:\sum_{J\subset I}\varepsilon_J(\varphi,h_J)h_J(t)\ge\lambda\}\le\frac{C}{\lambda}\int_I|\varphi|w$ over all dyadic $I$,
$[w]_{A_1}\le Q$, $\varphi$, $\lambda>0$, $\varepsilon_J\in\mathcal E$. Then $C_{[-1,1]}(Q)=C_{\{-1,1\}}(Q)$, and the same holds on $\mathbb R$.
The Bellman functions $\mathbf B_{\pm}$ and $\mathbf B_{\varepsilon}$ of \cite{NRVV18}, \S3, coincide on $x_3>|x_1|x_5$.
\end{theorem*}
\begin{proof}[Proof in brief]
Let $p=(1-\psi-\varphi)/2$, $q=(1-\psi+\varphi)/2$; $\pm1$ steps move one of $p,q$, steps with $|\varepsilon|\le1$ have $\Delta p\,\Delta q\le0$.
Fix a finite tree for $w$ and the set $T$ of leaves with $\psi\ge1$; allow extra steps in which $\langle w\rangle$ does not change (they do not
change $[w]_{A_1}$). Let $g_J(p,q)$ be the infimum of $\langle|\varphi|w\rangle_J$ over $\pm1$ strategies that start at $(p,q)$ and reach $\psi\ge1$ on
$T\cap J$ up to a small set. Then $g_J$ is homogeneous of degree one and convex in $p$, so $g_J(p,q)=q\,g_J(p/q,1)$ is jointly convex on
$q>0$. If $P=\frac12(P_++P_-)$, $p_+\le p_-$, $q_+\ge q_-$, all positive, then $P=\alpha\cdot\frac12(P_+/q_++P_-/q_-)+\beta\cdot\frac12(P_+/p_++P_-/p_-)$
with $\alpha,\beta\ge0$, $\frac\alpha{q_\pm}+\frac\beta{p_\pm}=1$; the two midpoints are midpoints of axis-parallel segments, so
$g_J(P)\le\frac12(g_{J_+}(P_+)+g_{J_-}(P_-))$. (If $P_+$ or $P_-$ has a nonpositive coordinate, $g=\min w\,|\varphi|$ there and a similar
decomposition works.) By induction the cost of any strategy with $|\varepsilon_J|\le1$ is at least $g_I$.
\end{proof}
\textbf{Two-sided sets.} For $\{|T_\varepsilon\varphi|\ge\lambda\}$ the theorem gives
$C^{(2)}_{[-1,1]}(Q)\le2\,C^{(2)}_{\pm}(Q)$ (before: $4(1+\log2)$). Equality is open; computations on lattices show no difference.

\textbf{Novelty.} As far as we know the weighted statement is new; for $w\equiv1$ it is Corollary 2.7 of \cite{NRVV18} (see also \cite{RV}), proved
there from the exact formula; the proof above uses no formula.
```

---

## Errata after the audit (22 December 2026)

Required by `audit_hostile_A.md` (F1–F6) and by the blind reconstructions. No change in the mathematics of §§1–3.

* **E1 (F1).** The two-sided level sets {|T_εφ| ≥ λ}, i.e. the usual quasi-norm of L^{1,∞}(w), are settled in `constructor_A_twosided.md` (Theorems 5–7: equality for every Q); that file has passed the hostile audit and an independent reconstruction (22 December 2026, 02:01 PT). It supersedes "Not proved: equality for the two-sided level sets …" in the status line, Corollary 4, the last line of the claim ledger, the item "Open" of §4 and the corresponding sentences of §7.
* **E2 (F2).** "Corollary 2.7", "§2.6", "(1.1)", "Lemma 3.1", "Remark 2.5" are numbers of arXiv:1612.03958v1. The published version (Anal. PDE 11 (2018), 2089–2109) is organized differently and does not compare the two classes; there the one-step inequality is Theorem 2.7 and the exact unweighted function is Theorem 2.14.
* **E3 (F3).** Theorem 3 defines 𝐁 by step functions φ, w; in the source φ has finitely many Haar coefficients and w is any A_1 weight. The two definitions agree for x_3 > |x_1|x_5: for φ of generation N and n ≥ N replace w by its averages E_nw over the intervals of generation n; the mean of w, the cost and the measure of the level set are unchanged, [E_nw]_{A_1} ≤ [w]_{A_1}, and min E_nw decreases to ess inf w; and the supremum over step functions is nonincreasing in x_5 (put data that differ only in x_5 on the two halves of I).
* **E4 (F4).** Credits. The coordinates in which ±1 steps are parallel to the axes are those of Burkholder's zigzag martingales (Ann. Probab. 12 (1984), 647–702, §3). For w ≡ 1 the equality of the two *constants* is classical: both are 2 (Burkholder 1984, Theorem 1.3 and §8, for all |ε_J| ≤ 1; sharp for ±1 transforms of dyadic martingales); what is new in arXiv:1612.03958 is the coincidence of the Bellman functions.
* **E5 (F5).** The remark on pairs of weights in §1 is meant for step weights; for general weights the approximation depends on the class. It is not used.
* **E6 (F6).** arXiv:1711.10578 (quoted in §5) uses multipliers with values −1 and 0 ((3.2) there), so it gives a lower bound for the class |ε_J| ≤ 1; by Theorem 2 and Theorem 6 of the second file it holds for ±1 transforms with the same constant. An explicit bound for ±1 transforms: Osękowski, Math. Z. 298 (2021).
* **E7.** Theorem 1(a): "for every J there is J′" gives only [w̃]_{A_1(I)} ≤ [w]_{A_1(I)}. Equality holds because, by the construction of 𝒞_I, every node J′ also occurs for some J.
