Curated by Paata Ivanisvili

# Blind reconstruction: N131, Theorem L (short components of T cost nothing)

Start: Thu Dec 31 04:45 AM PT 2026. Read: blind_inputs/N131_layers_level1.md (md5 d2c7f0f8ae78c2c1f10b2e270415c9bb) and the rules read earlier. No other file about this statement was opened.

| statement | verdict | level |
|---|---|---|
| Theorem L, every N ≥ 2 | PROVED, even with ½(l_1+l_2) instead of |T| in the last term | 1 |
| consequence (a) | PROVED | 1 |
| consequence (b) | PROVED WITH CHANGES: needs |J| ≥ del, or |J| replaced by max(|J|,del); FALSE without it (Section 5) | 1 |
| N = 2, last term halved | PROVED, and for every N | 1 |

**Plan.** V_j = limit of (1/πt)log|F_j| for the parts F_j of an almost extremal F; M = max(V_1,…,V_N,0). (i) |D|V_j ≤ l_j (exponential type). (ii) Off S the maximum is attained by two components a, b, and −|D|M ≥ dist(T_a,T_b) there (gluing across a gap of T). (iii) Layers E_k = points where M is attained by some T_i, i ≤ k, and by no shorter one; M ≤ Σ(l_k−l_{k+1})u_{E_k}. (iv) Balance ∫|D|M = 0 bounds Σ g^(k)|E_k∖E_{k−1}|.

## 0. Result

ρ := max_{2≤k≤N}l_k/g^(k). **Proved (stronger than Theorem L):** for every N ≥ 2 and every finite union S
 (*) 2A(S,T) ≤ |S|·{l_1 + ½(l_1+l_2)ρ}.
As ½(l_1+l_2) ≤ |T|/2, Theorem L follows, and the last term may be halved for every N (for N = 2 this is exactly the remark in the statement).

**Notation.** |S| > 0. T_j = (α_j,β_j), c_j = its centre. P_y = Poisson kernel, 𝓟w(x+iy) := P_{|y|}*w(x). |D| = (−d²/dx²)^{1/2}. avg_r = mean over the circle |z−x_0| = r; avg_r|y| = 2r/π. For a bounded density ϱ with compact support let w(x) = −(1/π)∫log|x−s|ϱ(s)ds; then |D|w = ϱ and
 (MV) avg_r𝓟w = w(x_0)−(1/π)∫_{|s−x_0|<r}log(r/|s−x_0|)ϱ(s)ds, ∫_{|s|<r}log(r/|s|)ds = 2r.
For a finite union O: 𝓟u_O+|y| is harmonic across O, so avg_r𝓟u_O = u_O(x_0)−2r/π if (x_0−r,x_0+r) ⊂ O. For a bounded open set O let u_O be the increasing limit of the u of finite unions of its components: u_O is lower semicontinuous, 0 ≤ u_O ≤ |O|/2, with the same mean value formula in O.

## 1. The limit functions

A := A(S,T) ≤ A(S,hull T) < ∞ by (1); let A > 0. Choose t = t_ν → ∞ with (1/2πt)log(1/ε(S,tT)) → A, and minimisers F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² = 1, ‖F‖² = 1/ε. F = ΣF_j, F_j^ = F^1_{tT_j}. By Cauchy–Schwarz |F_j(x+iy)|e^{2πtc_jy} ≤ (tl_j)^{1/2}‖F‖e^{πtl_j|y|}. For every partial sum G of the F_j (over any set of indices) the functions (1/πt)log|G| are subharmonic and locally bounded above. By (2) we pass to a subsequence such that for each of these finitely many G they converge in L¹_loc(ℂ) and a.e. to a subharmonic function [G], or to [G] := −∞ locally uniformly.
(R) If ΣG_i = 0 for such sums, then [G_1] ≤ max_{i≥2}[G_i] (true a.e., hence everywhere, since values are limits of means over discs).
Put v_j(z) := [F_j](z)+2c_jy, V_j := v_j|_ℝ (upper semicontinuous), V_j ≤ A. v_j−l_j|y| ≤ A, so by Phragmén–Lindelöf in the half planes
 (1.1) v_j(x+iy) ≤ P_{|y|}*V_j(x)+l_j|y|, i.e. [F_j](x+iy) ≤ P_yV_j−2α_jy (y > 0), ≤ P_{|y|}V_j+2β_j|y| (y < 0).
(1.2) *If x_0 ∉ S̄, then [F](z) ≤ C|y| near x_0.* Let (x_0−δ,x_0+δ)∩S = ∅ and let ω_z be the harmonic measure of a half disc of radius δ at x_0. On the diameter it has a density ≤ 1/(π|y|), so by Jensen ∫(1/πt)log|F|dω_z ≤ (1/2πt)·O(1+log(1/|y|)) → 0 for fixed z, and the arc has ω_z-measure ≤ C|y|/δ for |z−x_0| < δ/2.
(1.3) M := max(V_1,…,V_N,0) satisfies max M = A. "≤" is clear. ∫_S|F|² = ‖F‖²−1, so for some j and points x_ν ∈ S̄: (1/πt)log|F_j(x_ν)| ≥ A−o(1); at a limit point x_* of (x_ν), V_j(x_*) ≥ A (Hartogs' lemma).

## 2. The local inequalities

**Lemma 1.** (i) *(type)* Let w be lower semicontinuous and bounded below, 𝓟w finite, V_j ≤ w+m_0 on ℝ with equality at x_0. Then w(x_0) ≤ avg_r𝓟w+(2r/π)l_j for all r > 0.
(ii) *(gap)* Let x_0 ∉ S̄, M(x_0) > 0, J := {j : V_j(x_0) = M(x_0)}, k := max J. Then |J| ≥ 2. Let T_a be the leftmost component with a ∈ J. Let w, u be continuous with continuous 𝓟w, 𝓟u, u ≥ 0, u(x_0) = 0, θ_j ∈ ℝ, and V_j ≤ w+θ_ju+m_0 on ℝ for j ∈ J, with equality at x_0. Then for all small r > 0
 w(x_0) ≤ avg_r𝓟w+½(θ_a+θ')avg_r𝓟u−(2r/π)g^(k), θ' := max{θ_m : m ∈ J, m ≠ a}.
*Proof.* (i) V_j(x_0) = v_j(x_0) ≤ avg_rv_j ≤ avg_r𝓟V_j+l_j(2r/π) by (1.1), and 𝓟V_j ≤ 𝓟w+m_0.
(ii) If J = {a}, then (R) for F_a = F−Σ_{m≠a}F_m and (1.2) give V_a(x_0) ≤ max(0,max_{m≠a}V_m(x_0)) < M(x_0), a contradiction. Let T_b be the next component on the right of T_a with b ∈ J. All indices in J are ≤ k, so between T_a and T_b (ends included) there are two neighbours among T_1,…,T_k, and
 D := α_b−β_a ≥ (sum of the gaps of T between T_a and T_b) ≥ g^(k).
Choose a gap of T between T_a and T_b and a point μ in it. Let L and R be the sums of the F_m on the left and on the right of μ, L+R = F. Put κ := C_1|y|, C_1 so large that [F]+2μy ≤ κ near x_0 (by (1.2)). By (R) [R] ≤ max([L],[F]) and [L] ≤ max([R],[F]). Hence near x_0
 h := max([R]+2μy,κ) = max([L]+2μy,κ),
and h is subharmonic. On the left of μ the only index of J is a, so (R) for F_a = L−Σ(other F_m on the left) gives [L](x_0) ≥ V_a(x_0), and h(x_0) ≥ M(x_0) = w(x_0)+m_0.
*Upper half plane.* By (R) and (1.1) [R]+2μy ≤ max_m(P_yV_m−2(α_m−μ)y), m on the right of μ. For m ∈ J we have α_m ≥ α_b, so the term is ≤ B^+ := m_0+𝓟w+θ'𝓟u−2(α_b−μ)y. For m ∉ J limsup_{z→x_0}P_yV_m ≤ V_m(x_0) < M(x_0) by upper semicontinuity; κ → 0 < M(x_0); and B^+ → m_0+w(x_0) = M(x_0). So h ≤ B^+ on the upper half of the circle |z−x_0| = r, r small.
*Lower half plane.* In the same way, with [L]: h ≤ B^− := m_0+𝓟w+θ_a𝓟u−2(μ−β_a)|y|.
𝓟w, 𝓟u are symmetric in y, avg_ry^± = r/π. So w(x_0)+m_0 ≤ h(x_0) ≤ avg_rh ≤ m_0+avg_r𝓟w+½(θ'+θ_a)avg_r𝓟u−(2r/π)D. ∎

**Lemma 2.** M has compact support.
*Proof.* Let g := min_kg^(k). There is ψ ∈ C_c(ℝ), ψ ≥ 0, with |D|ψ bounded, |D|ψ ≥ −g/4 on ℝ and |D|ψ ≥ l_1+1 on a neighbourhood of S̄: with q(x) = (1−x²)_+^{3/2} (|D|q = (3/2)(1−2x²) on [−1,1]; −3/2 ≤ |D|q < 0 and O(x^{−2}) outside) take ψ(x) = c∫_{X_0}^{X_1}q(x/s)ds; then |D|ψ(x) = c∫(|D|q)(x/s)ds/s is ≥ −Cc everywhere and ≥ (3/2)c(log(X_1/X_0)−1) for |x| ≤ X_0. Choose c small, then X_1 large.
Let 0 < η < min(1/4,g/16), w := ψ+η log(1+x²) (𝓟 of the logarithm is log((1+|y|)²+x²), so it adds at most 2η to −|D|). M−w is upper semicontinuous and → −∞. Suppose its maximum m_0 is > 0, at x_0; then M(x_0) > 0, and all V_j ≤ w+m_0. If x_0 ∈ S̄, Lemma 1(i) for some j with V_j(x_0) = M(x_0) and (MV) give 0 ≤ (2r/π)(−l_1−1+2η+l_j)+o(r) < 0. If x_0 ∉ S̄, Lemma 1(ii) with θ = 0 gives 0 ≤ (2r/π)(g/4+2η−g)+o(r) < 0. So M ≤ ψ+η log(1+x²), and η → 0 gives M ≤ ψ. ∎

## 3. Layers

M_k := max(V_k,…,V_N,0), M_{N+1} := 0, l_{N+1} := 0. Ω_k := {V_k > M_{k+1}}, E_k := Ω_1∪…∪Ω_k (Borel, bounded by Lemma 2).
(3.1) If M(x) > 0 and k = max{j : V_j(x) = M(x)}, then x ∈ E_k∖E_{k−1}; if M(x) = 0, x lies in no E_k. *Proof:* V_k(x) = M(x) > V_j(x) for j > k, so x ∈ Ω_k; for i < k: V_i(x) ≤ M(x) = V_k(x) ≤ M_{i+1}(x), so x ∉ Ω_i. If M(x) = 0, V_k(x) ≤ 0 ≤ M_{k+1}(x) for all k.
(3.2) E_1 ⊂ S̄: for x ∉ S̄ with M(x) > 0 at least two components attain M(x) (Lemma 1(ii)), so k ≥ 2.

**Lemma 3.** 2 max M ≤ Σ_{k=1}^N(l_k−l_{k+1})|E_k| = l_1|E_1|+Σ_{k=2}^Nl_k|E_k∖E_{k−1}|.
*Proof.* Let δ > 0. Choose bounded open sets O_1 ⊂ … ⊂ O_N, E_k ⊂ O_k, |O_k| ≤ |E_k|+δ, and
 w_k := Σ_{i=k}^N(l_i−l_{i+1}+δ)u_{O_i}, w_{N+1} := 0.
Claim: M_k ≤ w_k. Induction from k = N+1 down to k = 1. Let M_{k+1} ≤ w_{k+1} and suppose m_0 := sup(M_k−w_k) > 0. M_k is upper semicontinuous with compact support, w_k ≥ 0 is lower semicontinuous, so m_0 is attained at some x_0. There M_k(x_0) > w_k(x_0) ≥ w_{k+1}(x_0) ≥ M_{k+1}(x_0). Hence V_k(x_0) = M_k(x_0) > M_{k+1}(x_0), i.e. x_0 ∈ Ω_k ⊂ E_k ⊂ O_k ⊂ O_i for all i ≥ k. So for small r
 avg_r𝓟w_k = w_k(x_0)−(2r/π)Σ_{i≥k}(l_i−l_{i+1}+δ) ≤ w_k(x_0)−(2r/π)(l_k+δ).
V_k ≤ M_k ≤ w_k+m_0 with equality at x_0, so Lemma 1(i) gives w_k(x_0) ≤ w_k(x_0)−(2r/π)δ, a contradiction. For k = 1 and u_{O_i} ≤ |O_i|/2: 2M ≤ Σ(l_i−l_{i+1}+δ)(|E_i|+δ); δ → 0. The second form is summation by parts. ∎

## 4. The balance

**Lemma 4.** With λ := ½(l_1+l_2): Σ_{k=2}^Ng^(k)|(E_k∖E_{k−1})∖S̄| ≤ λ|S|.
*Proof.* Let δ ∈ (0,1), S_δ ⊃ S̄ a finite union of open intervals, |S_δ| ≤ (1+δ)|S|, and Q_k ⊂ (E_k∖E_{k−1})∖closure(S_δ) compact (2 ≤ k ≤ N). Suppose
 (4.1) (1−δ)Σ_kg^(k)|Q_k| > (1+δ)λ|S_δ|.
Let w be the potential with |D|w = (1+δ)λ1_{S_δ}−(1−δ)Σ_kg^(k)1_{Q_k}. Its total mass is < 0, so w(x) → +∞ for |x| → ∞. Let u := (1+δ)u_{S_δ}, θ_j := l_j−λ, w_j := w+θ_ju. Then
 (4.2) |D|w_j = (1+δ)l_j on S_δ, w_j = w off S_δ, θ_i+θ_j ≤ θ_1+θ_2 = 0 for i ≠ j.
m_0 := max{sup(−w), sup(V_1−w_1), …, sup(V_N−w_N)} is attained at some x_0.
*(A) By some V_j−w_j, x_0 ∈ S_δ.* Lemma 1(i) with w_j: 0 ≤ (2r/π)(−(1+δ)l_j+l_j) < 0, a contradiction.
*(B) x_0 ∉ S_δ, M(x_0) > 0.* All w_i(x_0) = w(x_0), so max_iV_i(x_0) = M(x_0) > 0 shows that the maximum is attained by those V_j with V_j(x_0) = M(x_0), not by −w. All V_i ≤ w_i+m_0. x_0 ∉ S̄, so Lemma 1(ii) applies; θ_a+θ' ≤ 0 by (4.2), and so w(x_0) ≤ avg_r𝓟w−(2r/π)g^(k), k = max J, x_0 ∈ E_k∖E_{k−1}. The Q_i are compact and disjoint, and Q_i ⊂ E_i∖E_{i−1}. So x_0 has a neighbourhood that meets no Q_i except possibly Q_k; there −|D|w ≤ (1−δ)g^(k), and by (MV) avg_r𝓟w ≤ w(x_0)+(2r/π)(1−δ)g^(k): a contradiction.
*(C) M(x_0) = 0 and x_0 ∉ S_δ, or the maximum is attained by −w at x_0 ∈ S_δ.* If x_0 ∉ S_δ, then all V_i(x_0)−w_i(x_0) ≤ −w(x_0), so in both cases w(x_0) = −m_0 and w+m_0 ≥ 0 on ℝ. x_0 lies in no Q_i (M > 0 there), so −|D|w ≤ 0 near x_0 and avg_r(𝓟w+m_0) ≤ w(x_0)+m_0 = 0. But 𝓟(w+m_0) > 0 off ℝ, a contradiction.
So (4.1) is false for all such data. Inner regularity, |S_δ| → |S| and δ → 0 give the lemma. ∎

## 5. Conclusion, consequences

By (1.3), Lemma 3, (3.2) and l_k ≤ l_1 (the sets E_1, E_k∖E_{k−1} are disjoint):
 2A = 2max M ≤ l_1|S|+Σ_{k≥2}l_k|(E_k∖E_{k−1})∖S̄| ≤ l_1|S|+ρΣ_{k≥2}g^(k)|(E_k∖E_{k−1})∖S̄| ≤ l_1|S|+½(l_1+l_2)ρ|S|,
the last step by Lemma 4. This is (*). ∎

**(a)** If l_k|T| ≤ (|T|−l_1)g^(k) for k = 2,…,N, then |T|ρ ≤ |T|−l_1, and (*) gives 2A ≤ |S|(l_1+|T|−l_1) = |S||T|. ∎ (By (*) the weaker condition ½(l_1+l_2)l_k ≤ (|T|−l_1)g^(k), k = 2,…,N, is sufficient.)

**(b) is false as written if J is shorter than some interval of R.** Example: J = (0,1/10), R = (10,11), del = 1, d = 9.9, |T| = 1.1, S an interval. PW_{tR} ⊂ PW_{tT}, so 2A(S,T) ≥ 2A(S,R) = |S|, but (|J|+del|T|/d)|S| = (0.1+0.111…)|S| < 0.22|S|.
**(b) corrected.** Let m := max(|J|,del). Then l_1 ≤ m, all l_k (k ≥ 2) are ≤ del if |J| ≥ del, and ≤ del also if |J| < del; g^(k) ≥ d; so ρ ≤ del/d and
 2A(S,T) ≤ (m+del|T|/(2d))|S|, and also 2A(S,T) ≤ m(1+del/d)|S| (because ½(l_1+l_2) ≤ m).
For |J| ≥ del (in particular if J is the longest component) this contains the statement (b) of the input; the second bound does not depend on the number of intervals of R nor on |T|.

## 6. Remarks and checks

**Where the gain comes from.** The balance is made for the single function M = max V_j, not for ΣV_j. On S the type of M is at most l_1, off S −|D|M is at least the distance of two components that attain M; the shorter components enter only through their size V_m(x_0) < M(x_0), not through their type. The pair trick (4.2) (different comparison functions w_j on S, equal off S) replaces l_1 by ½(l_1+l_2).

**What was used.** (1): A(S,hull T) < ∞ and the properties of u_O for finite unions (0 ≤ u_O ≤ |O|/2, continuous, 0 off O, |D|u_O = 1 on O). (2): compactness in L¹_loc, Hartogs' lemma. Phragmén–Lindelöf in a half plane, Jensen's inequality. The choice of the sets O_k in Lemma 3: O_k := ∩_{i≥k}O'_i with open O'_i ⊃ E_i, |O'_i| ≤ |E_i|+δ.

**Numerical checks (not part of the proof).** For an interval S we have A(S,T) = |S|max u_T (S and T may be exchanged), computed by collocation. 6000 random T with 2 ≤ N ≤ 7: 2A never exceeded the bound (*), largest quotient 0.9962; a local search for a violation ran into the trivial limit (all but one component of length → 0 or gaps → ∞), quotient 1.0000. 150 random pairs of unions (2–4 intervals each), slope of log 1/ε in t at log 1/ε ≈ 22: quotient ≤ 0.52 (rough, finite t). The example against (b): 2A/|S| = 1.000, right side 0.211.

No hint was used (level 1). End: Thu Dec 31 04:56:53 AM PST 2026
