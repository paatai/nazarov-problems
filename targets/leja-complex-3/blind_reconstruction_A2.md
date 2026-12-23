Curated by Paata Ivanisvili

# Blind reconstruction, level 1: Theorems A, B and the Corollary (problem N162, tau-Leja sequences on flat convex arcs)

Final version, 22 December 2026, 05:15 PT (first version 05:08 PT). Read in this task: only `blind_statements_A2.md` (md5 `d0dd8389f5cd64f0a585fe8bc44dbe6c`), the rules, and the paper [AN] = arXiv:2111.04607, which is allowed there. No hints file was opened. *Disclosure:* in an earlier task on 22 December 2026 (third literature sweep) I had printed the first part of the problem sheet N162 (at most 4200 characters). I have no notes on its content and used nothing from it. The files of the constructor and of other `leja-*` folders were never opened.

## Verdict

| Claim | Verdict | Proof |
|---|---|---|
| Theorem A | **VALID** | complete, Sections 1 and 2; I get I_τ ≤ 4τ^{−2}(D/Δ)^{7.52+15 log(1/τ)}, so C_0 = 8 is admissible |
| Theorem B, statements 1 and 2 | **VALID** | complete, Section 3 |
| Theorem B, polynomial bounds under g ≤ A dist^b | **VALID** | complete, Section 3 |
| "this holds for every uniformly perfect K" | **VALID** | known; a short proof is in Section 4 |
| Corollary (a)–(d) | **VALID** | complete, Section 5 |

No correction is necessary. **Everything holds, with the same constants, for all convex arcs of turning at most π/4** instead of θ_0 = arctan(1/6); I prove it in this form.

**Route.** As in [AN], one fixes a switching strategy for the reference point in I_τ and averages over a family of strategies with a left reference point P and a right reference point Q. The new point is the choice of the weights, |Q|/(|P|+|Q|) for P and |P|/(|P|+|Q|) for Q (origin at x_0). The weighted mean Z of P and Q is then the foot of the angle bisector at x_0. For points x of the arc beyond P or Q the function log|x−p| is concave on the segment [P,Q] if the turning is at most π/4, and convexity of the arc gives |x−Z| ≤ |x|. So the averaged factor of every such point is at most 1, without any loss. All other points are treated with crude estimates.

## 0. Conventions

I_τ and all other quantities depend only on distances. So we may take M = id, that is, Γ = {t+ih(t) : t ∈ J} with h convex, and we may replace Γ by its image under z ↦ −z̄ (the graph of the convex function h(−t)). Let the turning of Γ be at most θ, where **0 ≤ θ ≤ π/4**.

For u, v ∈ Γ write u ≺ v if Re u < Re v, and then v−u = |v−u|e^{iψ(u,v)} with ψ(u,v) = arctan of the chord slope. All angles ψ(u,v) lie in one interval Ψ = [arctan σ_1, arctan σ_2] of length at most θ, and convexity of h means

(0.1) ψ(u,v) ≤ ψ(v,w) for u ≺ v ≺ w.

In Sections 1 and 2 we translate so that x_0 = 0. A point x ≠ 0 of Γ is *right* if 0 ≺ x and *left* if x ≺ 0. The directions of right points are in Ψ, those of left points in Ψ+π. Put **λ = 2/15**. Then e^λ < 1.1427 and e^{2λ} < 1.3057.

## 1. Two geometric lemmas

**Lemma 1.** Let x, y ∈ Γ be both right or both left.
(a) |x−y| ≤ max{|x|,|y|}.
(b) If x lies between 0 and y on Γ and x ≠ y, then |x| < |y|.
(c) If |x| ≤ |y| ≤ e^λ|x|, then |x−y| ≤ κ|x| with κ = 0.217.

*Proof.* (a) The angle φ between the vectors x and y is at most π/4. Let |x| ≤ |y|. Then |x−y|² = |y|²+|x|(|x|−2|y|cos φ) ≤ |y|², because 2cos φ ≥ √2 > 1. (b), (c) Let x lie between 0 and y. The vectors x and y−x have both directions in Ψ, or both in Ψ+π, so the angle between them has a cosine ≥ 1/√2, and |y|² ≥ |x|²+√2|x||y−x|. This is (b), and |y−x| ≤ (|y|²−|x|²)/(√2|x|) ≤ |x|(e^{2λ}−1)/√2 < 0.217|x| in the situation of (c). In (c) we may assume x ≠ y; by (b) and |x| ≤ |y| the point x lies between 0 and y. ∎

**Lemma 2 (two reference points).** Let P ∈ Γ be left and Q ∈ Γ be right, and let

  α = |Q|/(|P|+|Q|),  β = |P|/(|P|+|Q|).

Let x ∈ Γ be right with |x| ≥ e^{−λ}|Q|, or left with |x| ≥ e^{−λ}|P|. Then |x−P|^α|x−Q|^β ≤ |x|.

*Proof.* By the reflection z ↦ −z̄ we may assume that x is right.

*Case 1: |x| ≤ |Q|.* Then |x−Q| ≤ κ|x| by Lemma 1(c). Let r = |P|/|Q|, so |P| ≤ re^λ|x| and |x−P| ≤ (1+re^λ)|x|. Since α = 1/(1+r) and β = r/(1+r),

  |x−P|^α|x−Q|^β/|x| ≤ ((1+re^λ)κ^r)^{1/(1+r)} ≤ (e^{e^λ}κ)^{r/(1+r)} < 1,

because e^{e^λ} < e^{1.1427} < 3.14 and 3.14·0.217 < 0.69.

*Case 2: |x| > |Q|.* By Lemma 1(b), P ≺ 0 ≺ Q ≺ x.

*Step (i).* Let p(s) = (1−s)P+sQ, 0 ≤ s ≤ 1. The numbers x−P, x−Q and Q−P have directions in Ψ. So x−p(s) = (1−s)(x−P)+s(x−Q) is not 0 and has a direction in Ψ, and the angle ω(s) between x−p(s) and Q−P is at most θ ≤ π/4. The function s ↦ log|x−p(s)| = Re log(x−p(s)) has the second derivative

  −Re[(Q−P)²/(x−p(s))²] = −|Q−P|²|x−p(s)|^{−2}cos 2ω(s) ≤ 0.

So it is concave, and with Z = αP+βQ = p(β)

  α log|x−P| + β log|x−Q| ≤ log|x−Z|.

*Step (ii): |x−Z| ≤ |x|.* Let ψ_P = ψ(P,0), ψ_Q = ψ(0,Q), ψ = ψ(Q,x). By (0.1), ψ_P ≤ ψ_Q ≤ ψ, and all three are in Ψ. We have P = −|P|e^{iψ_P}, Q = |Q|e^{iψ_Q} and α|P| = β|Q| =: k. With m = (ψ_P+ψ_Q)/2,

  Z = k(e^{iψ_Q}−e^{iψ_P}) = 2k sin((ψ_Q−ψ_P)/2) · i e^{im}.

Hence Re(Z̄e^{iψ}) = 2k sin((ψ_Q−ψ_P)/2) sin(ψ−m) ≥ 0, since 0 ≤ ψ−m ≤ π/4. Moreover |Q−Z| = α|Q−P| ≤ α(|P|+|Q|) = |Q|, that is, 2Re(Z̄Q) ≥ |Z|². Since x = Q+|x−Q|e^{iψ}, we get 2Re(Z̄x) ≥ 2Re(Z̄Q) ≥ |Z|², that is, |x−Z| ≤ |x|. ∎

## 2. Proof of Theorem A

**2.1. Reference points.** To a chain 0 = n_0 < … < n_m = q belong the reference points X_j = x_{n_{l+1}} for n_l ≤ j < n_{l+1}. So X_{q−1} = x_q, and for j = q−1, …, 1 we have either X_{j−1} = X_j ("keep") or X_{j−1} = x_j ("switch"); every sequence of such decisions belongs to exactly one chain, and m−1 is the number of switches. Since x_0 = 0,

(2.1) I_τ(x_0,…,x_q) = min τ^{−m} Π,  Π = (|X_0|/|x_q|) ∏_{j=1}^{q−1} |X_j−x_j|/|x_j|,

where the minimum is over all sequences of decisions. By reflection we may assume that x_q is right. Let q' be the largest index in {1,…,q−1} for which x_{q'} is left, and q' = 0 if there is none.

**2.2. First stage: j = q−1, …, q'+1.** Here x_j and X_j are right. Keep if |x_j| ≥ e^{−λ}|X_j|, and switch if |x_j| < e^{−λ}|X_j|. Then

(2.2) |X_j−x_j|/|x_j| ≤ |X_j|/|X_{j−1}|.

If we switch, then |X_j−x_j| ≤ |X_j| by Lemma 1(a), and |x_j| = |X_{j−1}|. If we keep, the right side is 1, and |X_j−x_j| ≤ |x_j| by Lemma 1(a) if |x_j| ≥ |X_j|, and by Lemma 1(c) if e^{−λ}|X_j| ≤ |x_j| < |X_j|. If s_1 is the number of switches in this stage, then

(2.3) ∏_{q'<j<q}|X_j−x_j|/|x_j| ≤ |x_q|/|X_{q'}|,  e^{λs_1} ≤ |x_q|/|X_{q'}|.

**2.3. The case q' = 0.** By (2.3) Π ≤ 1. If s_1 = 0, then m = 1. If s_1 ≥ 1, then X_0 = x_j for some 1 ≤ j ≤ q−1, so |X_0| ≥ Δ, and s_1 ≤ λ^{−1}log(D/Δ). So I_τ ≤ τ^{−1}(D/Δ)^{7.5 log(1/τ)}.

**2.4. Second stage, q' ≥ 1.** Let Q_1 = X_{q'} (right) and P_1 = x_{q'} (left). At j = q' we allow both decisions, so X_{q'−1} ∈ {P_1,Q_1}. The factor of j = q' in (2.1) is

(2.4) |Q_1−P_1|/|P_1| ≤ (|P_1|+|Q_1|)/|P_1|.

For j = q'−1, …, 1 we have a current pair (P_s,Q_s), P_s left and Q_s right, with X_j ∈ {P_s,Q_s}.
- If x_j is left and |x_j| ≥ e^{−λ}|P_s|, or right and |x_j| ≥ e^{−λ}|Q_s|, we keep the reference point and the pair.
- If x_j is left and |x_j| < e^{−λ}|P_s|, the pair changes to P_{s+1} = x_j, Q_{s+1} = Q_s. If X_j = P_s, we switch; if X_j = Q_s, both decisions are allowed.
- If x_j is right and |x_j| < e^{−λ}|Q_s|, the pair changes to P_{s+1} = P_s, Q_{s+1} = x_j. If X_j = Q_s, we switch; if X_j = P_s, both decisions are allowed.

Let l be the final value of s. The sequence of pairs does not depend on the decisions. Let α_s, β_s be the weights of Lemma 2 for (P_s,Q_s).

*Random decisions.* Take X_{q'−1} = P_1 with probability α_1 and Q_1 with probability β_1. When P_s is replaced by P_{s+1}, then |P_{s+1}| < |P_s| and so α_{s+1} > α_s; if X_j = Q_s, we switch to P_{s+1} with the probability (α_{s+1}−α_s)/β_s ∈ (0,1), independently of the past. When Q_s is replaced, we do the same with the roles of P, α and Q, β exchanged. By induction, while the pair is (P_s,Q_s), the reference point is P_s with probability α_s and Q_s with probability β_s: for instance α_s+β_s·(α_{s+1}−α_s)/β_s = α_{s+1}. (This is the averaging over paths of [AN] in another form.)

Hence for 1 ≤ j < q', if (P_s,Q_s) is the pair before the step j,

  E log(|X_j−x_j|/|x_j|) = α_s log(|P_s−x_j|/|x_j|) + β_s log(|Q_s−x_j|/|x_j|) =: e_j,  E log|X_0| = α_l log|P_l|+β_l log|Q_l|.

(If one of these logarithms is −∞, then, all weights being positive, Π = 0 for one of the sequences of decisions, so I_τ = 0 and there is nothing to prove.)

*Steps without a change of the pair:* e_j ≤ 0 by Lemma 2.

*Steps with a change of the pair.* Let x_j = P_{s+1}; the other case is symmetric. By Lemma 1(a) |P_s−x_j| ≤ |P_s|, and |Q_s−x_j| ≤ |Q_s|+|P_s|. Since (|P_s|+|Q_s|)/|P_s| = 1/β_s,

  e_j ≤ log(|P_s|/|P_{s+1}|)+β_s log(1/β_s) ≤ log(|P_s|/|P_{s+1}|)+1/e ≤ 3.76 log(|P_s|/|P_{s+1}|),

because log(|P_s|/|P_{s+1}|) > λ = 2/15 and 1/e < 2.76·2/15. So the sum of all e_j is at most 3.76 log T with

  T = |P_1||Q_1|/(|P_l||Q_l|).

*The last reference point.* By Jensen's inequality E log|X_0| ≤ log(α_l|P_l|+β_l|Q_l|) = log(2|P_l||Q_l|/(|P_l|+|Q_l|)) ≤ log(2 min{|P_l|,|Q_l|}) ≤ log(2μ), μ = min{|P_1|,|Q_1|}.

*The product.* At least one sequence of decisions has a value of |X_0|∏_{j<q'}|X_j−x_j|/|x_j| that is at most the exponential of the expectation of the logarithm. For this sequence we get, with (2.3) and (2.4),

  Π ≤ (1/|x_q|) · (|x_q|/|Q_1|) · ((|P_1|+|Q_1|)/|P_1|) · 2μT^{3.76} ≤ (2/μ)·2μT^{3.76} = 4T^{3.76}.

*Sizes.* All P_s are among x_1, …, x_{q−1}, so |P_1|/|P_l| ≤ D/Δ. If the right reference point was never changed, in both stages, then Q_l = Q_1 = x_q. Otherwise Q_l is one of x_1, …, x_{q−1}, and |Q_l| ≥ Δ. In both cases |x_q|/|Q_l| ≤ D/Δ and |Q_1|/|Q_l| ≤ D/Δ. So T ≤ (D/Δ)² and Π ≤ 4(D/Δ)^{7.52}. (No lower bound for |x_q| was used.)

*Number of switches.* There are s_1 switches in the first stage, at most one at j = q', and at most l−1 later, since they occur only when the pair changes. Every change multiplies |P_s||Q_s| by less than e^{−λ}. So by (2.3)

  λ(s_1+l−1) ≤ log(|x_q|/|Q_1|)+log T = log(|x_q|/|Q_l|)+log(|P_1|/|P_l|) ≤ 2 log(D/Δ),

and m ≤ 2+15 log(D/Δ). Together with 2.3 we have in all cases

(2.5) **I_τ(x_0,…,x_q) ≤ 4τ^{−2}(D/Δ)^{7.52+15 log(1/τ)}** for all convex arcs of turning at most π/4.

Since D/Δ ≥ 1 and τ ≤ 1, Theorem A holds with C_0 = 8. ∎

## 3. Proof of Theorem B

Let K be an infinite, regular, compact subset of a convex arc of turning at most π/4, let (x_j) be a τ-Leja sequence of K, and D = diam K > 0. Since K is infinite, ‖w_j‖_K > 0, so w_j(x_j) ≠ 0 and the points x_j are distinct. Let C_0 = 8, or any constant for which Theorem A holds. (Such a constant is at least 1: take q = 1, τ = 1, D = Δ = |x_1−x_0|.)

**3.1. Lagrange polynomials and I_τ (as in [AN, Section 3]).** Let 0 ≤ k < n, x ∈ K, x ≠ x_k, and put x_n := x for the moment. For k ≤ n' < n the τ-Leja property (trivial for n' = 0, since w_0 = 1) gives

  |w_{n'}(x)| ≤ τ^{−1}|w_{n'}(x_{n'})|.

For a chain k = n_0 < … < n_m = n we apply it with n' = n_{m−1}, …, n_0:

  |w_n(x)| = |w_{n_{m−1}}(x)| ∏_{n_{m−1}≤j<n}|x−x_j| ≤ τ^{−1}|w_{n_{m−1}}(x_{n_{m−1}})| ∏_{n_{m−1}≤j<n}|x_{n_m}−x_j| ≤ … ≤ τ^{−m}|w_k(x_k)| ∏_{l=0}^{m−1}∏_{n_l≤j<n_{l+1}}|x_{n_{l+1}}−x_j|.

Since L_{k,n}(x) = w_n(x)/((x−x_k)w_n′(x_k)) and |w_n′(x_k)| = |w_k(x_k)|∏_{k<j<n}|x_k−x_j|, we get, after division by |w_k(x_k)|∏_{k<j≤n}|x_k−x_j|,

(3.1) |L_{k,n}(x)| ≤ I_τ(x_k, x_{k+1}, …, x_{n−1}, x).

**3.2. Separation (as in [AN, Lemma 1]).** For all δ > 0 and 0 ≤ j < k < n, |x_k−x_j| ≥ Δ := τδe^{−nG(δ)}. Indeed, let M = ‖w_k‖_K. The function log(|w_k|/M)−kg is subharmonic in the unbounded component Ω of C∖K, bounded near ∞, and its upper limits on ∂Ω are ≤ 0 because K is regular. So |w_k| ≤ Me^{kg} in Ω. In the bounded components of C∖K and on K we have |w_k| ≤ M. Hence |w_k(z)| ≤ Me^{nG(δ)} if dist(z,K) ≤ 2δ. By Cauchy's estimate |w_k′| ≤ Me^{nG(δ)}/δ on the disc |z−x_k| ≤ δ. If |z−x_k| < Δ (≤ δ), then |w_k(z)| > |w_k(x_k)|−τM ≥ 0. So no zero x_j, j < k, of w_k has a distance less than Δ from x_k.

**3.3. Statements 1 and 2.** Let 0 ≤ k < n. If x = x_k, then |L_{k,n}(x)| = 1 ≤ C_0τ^{−3} ≤ B. Let x ∈ K∖{x_k}.

*Case De^{nG(δ)} ≥ τδ,* that is, Δ ≤ D. Apply Theorem A to the points x_k, …, x_{n−1}, x (so q = n−k): all distances from x_k are at most D, and |x_j−x_k| ≥ Δ for k < j ≤ n−1 by 3.2. No condition on x is necessary. By (3.1)

  |L_{k,n}(x)| ≤ C_0τ^{−3}(D/Δ)^{C_0+15 log(1/τ)} = B.

*Case De^{nG(δ)} < τδ,* that is, Δ > D. By 3.2 this is impossible for n ≥ 2. For n = 1 we have L_{0,1} = 1 ≤ B.

So ‖L_{k,n}‖_K ≤ B and Λ_n = max_{x∈K}Σ_k|L_{k,n}(x)| ≤ nB. This is statement 1. For x ∈ K

  |w_n(x)| = |x−x_k||w_n′(x_k)||L_{k,n}(x)| ≤ DB|w_n′(x_k)|,

and the maximum over x gives statement 2.

**3.4. Polynomial bounds.** Let g(z) ≤ A dist(z,K)^b if dist(z,K) ≤ δ_1. Put δ = δ(n) = ½ min{δ_1, (An)^{−1/b}}. Then nG(δ) ≤ nA(2δ)^b ≤ 1, and D e^{nG(δ)}/(τδ) ≤ eD/(τδ(n)) ≤ C(K,τ)n^{1/b}. So B ≤ Cn^{C} with C = C(K,τ); statements 1 and 2 give Λ_n ≤ Cn^C and |w_n′(x_k)| ≥ C^{−1}n^{−C}‖w_n‖_K for all n ≥ 1 and 0 ≤ k < n, with another C. ∎

## 4. Uniformly perfect sets

A compact set K ⊂ C with more than one point is uniformly perfect if there is γ ∈ (0,1) such that K∩{γr ≤ |z−x| ≤ r} ≠ ∅ for all x ∈ K and 0 < r < diam K.

**Lemma 3 (known).** If K is uniformly perfect, then K is infinite and regular, and there are A, b > 0 with g(z) ≤ A dist(z,K)^b if dist(z,K) < diam K.

This is contained in the literature (Pommerenke, Arch. Math. 32 (1979), 192–199; Carleson and Totik, Acta Sci. Math. (Szeged) 70 (2004), 557–608, the reference in [AN]). A short proof:

*Step 1: a measure.* Let D = diam K, x ∈ K, 0 < r < D, r_k = (γ/8)^kr. Starting with x we choose points of K: if a point y ∈ K of generation k is given, its two successors are y and a point y′ ∈ K with γr_k/2 ≤ |y′−y| ≤ r_k/2. The discs of radius r_{k+1} around the two successors lie in the disc of radius r_k around y, and their distance is at least γr_k/2−2r_{k+1} = γr_k/4. So the 2^k discs of generation k shrink to a compact set E ⊂ K∩{|z−x| ≤ r}, and there is a probability measure ν on E that gives the mass 2^{−k} to each disc of generation k. If z ∈ E, the points of E that are in the same disc as z in generation k, but not in generation k+1, have the mass 2^{−k−1} and a distance ≥ γr_k/4 from z. Therefore

  ∫log(1/|z−w|)dν(w) ≤ Σ_{k≥0}2^{−k−1}log(4/(γr_k)) = log(1/r)+c_γ for z ∈ E,  c_γ = log(4/γ)+log(8/γ).

For z ∉ E let z* ∈ E be nearest to z; then |z*−w| ≤ 2|z−w| for w ∈ E, and the integral is at most log(1/r)+c_γ+log 2.

*Step 2: decay.* Let R = 8r, U = {|z−x| < R}, M(ρ) = max{g(z) : |z−x| ≤ ρ}, and p(z) = ∫log|(R²−(z−x)(w̄−x̄))/(R(z−w))|dν(w), the Green potential of ν in U. p is harmonic in U∖E, and it is continuous and equal to 0 on ∂U. By step 1, 0 ≤ p ≤ log(2R)+log(1/r)+c_γ+log 2 = c_γ+log 32 =: s in U. If |z−x| ≤ r, then p(z) ≥ log((R²−r²)/(2rR)) = log(63/16) > 1. The function g−M(R)(1−p/s) is harmonic and bounded above in U∖K. Its upper limits at ∂(U∖K) are ≤ 0, except possibly at the irregular points of K, which form a polar set. By the extended maximum principle g ≤ M(R)(1−p/s) in U∖K. Hence M(r) ≤ (1−1/s)M(8r) for 0 < r < D.

*Step 3.* If 0 < r < D and k = ⌈log_8(D/r)⌉, then 8^{k−1}r < D, and k steps give M(r) ≤ (1−1/s)^kM(8D) ≤ A_1(r/D)^b with b = −log_8(1−1/s) > 0 and A_1 = max{g(z) : dist(z,K) ≤ 8D}. For z with r = dist(z,K) ∈ (0,D) take x ∈ K with |z−x| = r. The estimate also shows g(z) → 0 as z → K, so K is regular. ∎

A union of two uniformly perfect compact sets K_1, K_2 is uniformly perfect: for x ∈ K_1 and 0 < r < diam(K_1∪K_2) use the property of K_1 with the radius r·diam K_1/(2 diam(K_1∪K_2)).

## 5. The Corollary

By Theorem B and Lemma 3 it is enough to show that each set is a uniformly perfect compact subset of a convex arc of turning at most θ_0. Closed segments, the Cantor set 𝒞 and their images under similarities are uniformly perfect, and so are unions of two such sets (Section 4).
- (a) The curve from e^{iβ} to 0 to 1 consists of two segments with the direction angles β−π ∈ [−θ_0,0] and 0. The slopes do not decrease, so this is the graph of a convex function on [cos β,1], and the turning is π−β ≤ θ_0.
- (b) 𝒞∪e^{iβ}𝒞 is a compact subset of the arc in (a).
- (c) The first part is Theorem B with Lemma 3. For h(t) = εΣ2^{−k}|t−r_k| we have |h(v)−h(u)| ≤ ε|v−u|, because Σ_{k≥1}2^{−k} = 1. So h is convex, its chord slopes are in [−ε,ε], and the turning is at most 2arctan ε ≤ θ_0. (That (r_k) is dense is not used; it shows that the arc may have a dense set of corners.)
- (d) [0,2]∪{2+te^{iφ} : 0 ≤ t ≤ 1} is a polygonal convex arc with the direction angles 0 and φ, so its turning is φ ≤ θ_0. ∎

## 6. Remarks

1. *A stronger form.* Sections 1–5 prove all statements with π/4 in place of θ_0, with the same C_0 and the same 15. So the Corollary holds for 3π/4 ≤ β ≤ π in (a), (b), for turning at most π/4 and ε ≤ tan(π/8) in (c), and for 0 < φ ≤ π/4 in (d). Moreover τ^{−3} can be replaced by τ^{−2}.
2. *Why π/4.* Lemma 2 is false for turning greater than π/4, for any choice of weights α, β > 0, α+β = 1. Let P = −p, Q = 1, and let Γ go from 1 on in a direction e^{iψ}, π/4 < ψ < π/2. Points x = −X, X → ∞, and x = 1+de^{iψ}, d → ∞, both require −αp+β = 0, by the first-order term of log|1−P/x| and log|1−Q/x|. For these weights

  α log|1−P/x|+β log|1−Q/x| = −(αp²+β)Re(x^{−2})/2+O(|x|^{−3}),

 and Re(x^{−2}) < 0 for x = 1+de^{iψ}, d large. So the averaged factor of such a point is greater than 1, and many points of this kind give an exponential factor for this family of strategies. This concerns the method; I do not claim that Theorem A fails for larger turning.
3. *Where convexity is used.* Only in step (ii) of Lemma 2. If 0 were above the chord [P,Q] and x far away on a branch that goes up, then Re(Z̄x) < 0, and the factor of x would be 1+c/|x|.
4. *Only the ratio D/Δ matters.* The proof uses for x_1, …, x_{q−1} only Δ ≤ |x_j| ≤ D, for x_q only |x_q| ≤ D; coincidences x_i = x_j with i, j ≥ 1 are allowed.
5. *An idea for general planar sets (not worked out, not used).* For arbitrary points of C let E_j be the union of small disjoint discs around x_{j+1}, …, x_q, and let X_j be the centre of the disc of E_j that a Brownian path started at x_0 meets first. If the disc around x_j is added, the path either meets it before E_j, and then X_{j−1} = x_j, or X_{j−1} = X_j. So this is a random switching strategy in the sense of 2.1. If g_E denotes the Green function of the complement of E in the sphere, then E log(|X_j−x_j|/|x_j−x_0|) = g_{E_j}(x_j,x_0) − g_{E_j}(∞,x_0), up to an error that tends to 0 with the radius of the discs. So on every planar set a point x_j has an averaged factor less than 1 if the later points screen it from x_0 better than they screen ∞. If the later points lie on one side only, the strategy of Section 2 is much better. I did not examine whether a combination of both gives a bound for general sets.

## 7. Numerical checks (evidence only, not used in the proofs)

Folder `code_blind_A2/`; each output file has the name of its program.
- `check_two_points.py`: Lemma 2 for 400,000 random quadruples P, 0, Q, x for each of the turning angles 0, arctan(1/6), π/8, π/4: the logarithm of the quotient of the two sides is ≤ 0 up to rounding (< 10^{−14}). For the angles 0.26π, 0.3π, 0.4π, 0.5π it becomes positive (Remark 2). I_τ was computed exactly (dynamic programming over all chains) for random sequences and for sequences that alternate between the two arms with geometrically growing distances: after division by 4τ^{−2} the exponent of D/Δ was at most 0.55 for τ = 1, 1.2 for τ = 0.5 and 3.2 for τ = 0.1; (2.5) allows 7.5, 17.9 and 42.
- `check_leja.py`: τ-Leja sequences (τ = 1, 0.5, 0.1) on discretisations of the sets (a) and (b), for β = π−arctan(1/6) and β = 3π/4: Λ_n ≤ 33 for τ = 1 and n ≤ 160; log Λ_n/log n is between 0.5 and 0.9 for τ = 1 and below 1.8 for all τ.

## 8. Literature (searched only after the proofs had been written down, 22 December 2026)

arXiv, 7 queries on Leja points and Leja sequences. I found no polynomial bound for general Leja sequences on non-real sets except for the disc and sets derived from it. C. Pouchol, arXiv:2607.01836v2 (25 September 2026), improves [AN] on the real line, among other things the exponent of D/Δ in the Key Lemma (from 9/8 to about 0.63), and describes the state of the art: for planar compact sets of positive capacity Λ_n is subexponential (Taylor and Totik 2010; Totik, J. Approx. Theory 287 (2023), 105863). [AN] says that the Key Lemma fails for complex points and that no good substitute is known. So Theorems A and B seem to be new. This was a short check, not a complete search. No page of a copy of this repository appeared.

## 9. Corrections to the statements

None. Theorem A, Theorem B and the Corollary are correct as stated. Optional improvements that follow from the proof: turning at most π/4 instead of arctan(1/6) everywhere, with the same constants; τ^{−2} instead of τ^{−3}.
