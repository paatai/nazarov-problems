Curated by Paata Ivanisvili

# N066, blind reconstruction of D2: Theorem 4 (regular separatrices), Theorem 5 (lower bound), Corollaries 7 and 8

Started 2026-12-30 04:42 PST, finished 2026-12-30 06:26 PST. Statements: blind_inputs/n066_D2_blind_statements.md (md5 e4138edaa09e4f672ba151803f401b31).

| Statement | Verdict | Level |
|---|---|---|
| Claim 3 = Theorem 5, P{D_z >= R} >= exp(-C R^{8/5}) | PROVED (section 1) | 1 |
| Claim 1 = Theorem 4 (long regular separatrices) | PROVED at level 2, given [A] and Proposition 25 (received as a statement; NOT proved here) | 2 |
| Claim 2 = Corollary 7, P{D_z >= R} <= C exp(-R^{1+c}) | PROVED at level 2 from Theorem 4 (section 3), so also given Proposition 25 | 2 |
| Claim 4 = Corollary 8 (order 8/5 under (SB)) | PROVED (as a conditional statement: if (SB) holds) at level 2, given [A] (section 4); Proposition 25 not used | 2 |

**What the verdicts rest on.** Theorem 5 uses only the permitted facts and [AT]. Theorem 4 and Corollary 7 rest on two things that I did not prove: the text [A] (read completely; I re-derived the parts that change, not every line of its Sections 4, 6 and 7) and Proposition 25, which I received as a bare statement. If Proposition 25 fails, Theorem 4 and Corollary 7 are not proved here. Corollary 8 rests on [A] and Theorem 5 only.

**What was read.** Level 1 (Theorem 5 and a first attempt at Theorem 4): the sheet problems/N066-*/problem.tex; paper/allocation-tails/main.tex (cited as [AT]); the first lines of targets/neighbour-tail-upper/blind_statements_A.md (statements of an older target). After my level 2 request, with the permission of the coordinator: n066_T3_audit_version.md (cited as [A], md5 257a6de7a7a50af42cd113b8e9d35d25) and the statement of Proposition 25. Not opened: n066_D2_audit_hostile.md, n066_D2_audit_version.md, targets/neighbour-tail-order-2, other n066_T3_* files.

**Numerics.** None is used. A floating-point test of the construction in Theorem 5 was started and stopped by its time limit without output, so it confirms nothing.

## Plan

* **Theorem 5.** One crest of length about R and slope g = R^{-3/5} between a zero a (lower end) and a fork of bounded size (upper end, model of [AT, Section 5.2]). Along the crest f has to be prescribed only up to e^{-D}/poly, D = gR = R^{2/5}; this costs R D^{3/2} = R^{8/5}. The position of the fork is *not* prescribed: in a one-parameter family F_lambda the inner separatrix of the saddle moves from one side of the crest to the other, so by the intermediate value theorem it enters the basin of a, whose width at the fork is e^{-O(R/g)} = e^{-O(R^{8/5})}, for a set of parameters of measure at least e^{-O(R^{8/5})}. The measure of the parameters is turned into a probability by the Cameron–Martin formula and the Cauchy–Schwarz inequality.
* **Corollary 7.** Theorem 4 with T = R^{2-c'}, M = R^{c'}, the Cauchy–Schwarz inequality along the flow, and [NSV, Theorem 4.3].

## 1. Theorem 5 (Claim 3): PROVED

[AT] = paper/allocation-tails/main.tex. [g](z) = |g(z)|e^{−|z|²/2}, U_g = log[g], ‖F‖² = Σ|F_k|² for F = ΣF_kz^k/√k!. *Ascending curves* are trajectories run backwards: ż = ∇U. The law of D_z does not depend on z, and D_z ≥ R holds if some saddle has one descending separatrix that ends at a_z and one that ends at a zero b with |b−a_z| ≥ R (fact (1)). It is enough to consider R ≥ R_0 with an absolute R_0: for 1 ≤ R < R_0, P{D_z ≥ R} ≥ P{D_z ≥ R_0} > 0, and C is enlarged.

### 1.1 From a set of parameters to a probability

**Lemma 1.** Let E be an event for the random function f, let F_λ, |λ| ≤ λ_0, be a continuous family of entire functions with ‖F_λ‖² ≤ V, 𝓑 an event, δ > 0, and suppose that for almost every h ∈ 𝓑 the set {λ ∈ [−λ_0,λ_0] : F_λ + h ∈ E} has measure at least δ. Then P(E) ≥ (δP(𝓑)/(2λ_0))² e^{−2V}.

*Proof.* The density of the law of f+F_λ with respect to the law of f is w = exp(2Re Σξ_k conj((F_λ)_k) − ‖F_λ‖²), and E w² = e^{2‖F_λ‖²}. By the Cauchy–Schwarz inequality P(f+F_λ ∈ E) = E[1_E(f)w] ≤ P(E)^{1/2}e^V. Integrate over λ and use Fubini's theorem: δP(𝓑) ≤ ∫P(f+F_λ ∈ E)dλ ≤ 2λ_0e^VP(E)^{1/2}. ∎

So the proof of Theorem 5 is reduced to the following deterministic statement. Let g = R^{−3/5}, R_1 = R+1.

> **Proposition 2.** There are absolute constants λ_0, C, R_0 such that for R ≥ R_0 there are entire functions F_λ, |λ| ≤ λ_0, with ‖F_λ‖² ≤ CR, and two rectangles S_0, S_1 and numbers ε_0, ε_1 with: S_0 and ε_0 are absolute; S_1 = [−R_1−4,1]×[−3,3], ε_1 = g⁴e^{−gR_1}; if h is entire, [h] ≤ ε_0 on S_0 and [h] ≤ ε_1 on S_1, then for all λ in a set of measure ≥ exp(−CR^{8/5}) the function f = F_λ+h has zeros a, b with |a−b| ≥ R, −R_1 ∈ B(a), and U_f has a saddle with one descending separatrix that ends at a and one that ends at b.

*Theorem 5 follows.* Let 𝓑 be the event that [f] ≤ ε_j on S_j, j = 0,1. S_1 is covered by CR/ϱ_1 discs of radius ϱ_1, ϱ_1² = log(1/ε_1) = gR_1 + 4log(1/g) ≤ CR^{2/5}, and S_0 by a bounded number of discs of bounded radius. By [AT, Lemma 2.1] (with F = 0) P(𝓑) ≥ exp(−C(1+Rϱ_1³)) ≥ exp(−CR·R^{3/5}) = exp(−CR^{8/5}). Let E = {D_{−R_1} ≥ R}. For every λ the law of f+F_λ is absolutely continuous with respect to that of f, so the generic properties (fact (1)) hold for F_λ+h for almost all (h,λ). Lemma 1 with δ = exp(−CR^{8/5}), V = CR gives P(E) ≥ exp(−C'R^{8/5}). ∎

*The point of this argument:* the position of the fork relative to the thin basin, which needs the precision e^{−cR/g} = e^{−cR^{8/5}}, is paid once (one real parameter), while the prescription along the crest needs only the precision ε_1 = e^{−O(R^{2/5})}. In [AT, Theorem 5.1] both are paid in the whole region.

### 1.2 The functions F_λ

*Constants, in this order:* λ_0, C_1 from [AT, Lemma 5.3]; Y_1 = 1 and X_1 ≥ C_1; X_2, η_0, C_4 from [AT, Lemma 5.3]; g_1 large, g_0 = 2^{−1/10}g_1; X_3 ≥ 2g_1, δ_2, κ_* (they depend on g_1); L_1 large; ε_0 small; R_0 large. In the end all are absolute. C is independent of all of them (except λ_0), 𝖢 may depend on g_1, C_* on all of them. p_1 = L_1 − 2g_1, Φ_1 = the normal distribution function.

p(w) = g_1w (w ≥ 0), p(w) = gw + (g_1−g)(e^w−1) (w < 0): a convex C¹ function with g ≤ p' ≤ g_1;
Γ(ζ) = (2π)^{−1/2}∫_{−2R_1}^{L_1}e^{p(w)−(ζ−w)²/2}dw, 𝒯(ζ) = e^{−g_1²/2}e^{ζ²/2}Γ(ζ);
𝓔(ζ) = e^{ζ²/2+g_0ζ}[Φ_1(L_1−ζ) − Φ_1(−3g_1−ζ)], E_± = exp(g_1(L_1−g_1)+3g_1² ∓ 2ig_1g_0)·𝒯_{L_1,±i}𝓔 ([AT, (2.2)]);

**F_λ = (1 + ζ/R_1)𝒯 + e^λE_+ + e^{−λ}E_−.**

U_𝒯 = −y² + log|Γ| + const: a crest on the real axis whose slope is g for x ≪ 0 and rises to g_1 at x ≈ 0. The slope rises *exponentially* (e^w), because for x < 0 the tails of the side edges E_± are of the order e^{−(L_1+|x|)²/2}, which is not small compared with g for bounded x; it has to be small compared with the slope. [𝒯](ζ) ≤ C_*∫_{−2R_1}^{L_1}e^{−|ζ−w|²/2}dw, |1+ζ/R_1| ≤ 3+|ζ−w| and [𝓔] ≤ 2e^{g_0x−dist(ζ,[−3g_1,L_1])²/2} ([AT, (5.8)]) give ‖F_λ‖² ≤ C_*R.

### 1.3 Estimates

Let 𝔰 = Γ'/Γ, σ(x) = 𝔰(x) for real x.

**Lemma 3.** Let −R_1−4 ≤ x ≤ p_1+1. (a) c_0(g+g_1e^{min(x,0)}) ≤ σ(x) ≤ g_1+1 with c_0 = 1/10, and σ'(x) ≥ −1/50. (b) With δ_1 = 1/(8(g_1+2)): |Γ(x+iy)| ≥ ½Γ(x) for |y| ≤ δ_1; and for |y| ≤ δ_2: sgn(y)Im 𝔰(x+iy) ≥ −¼|y|, |Re 𝔰(x+iy) − σ(x)| ≤ σ(x)/10. (c) If x ≤ −X_3, |y| ≤ 3, then |𝔰(ζ)−g| ≤ 𝖢e^x ≤ 1/100, |Im 𝔰(ζ)| ≤ |y|/100 and |Γ(ζ)| ≥ ½e^{−g_1+gx}.

*Proof.* (a) Let W have the density proportional to e^{p(w)−(x−w)²/2} on [−2R_1,L_1], mean values E_x. Then ∂_xE_xψ(W) = Cov_x(ψ(W),W), σ(x) = E_x(W−x), and integration by parts gives σ(x) = E_xp'(W) + B(x), where B consists of the two boundary terms. As p' is non-decreasing, (E_xp'(W))' = Cov_x(p'(W),W) ≥ 0. Boundary terms: Γ(x) ≥ ½e^{g_1x+g_1²/2} for 0 ≤ x ≤ p_1+1 and Γ(x) ≥ ½e^{−g_1+gx} for x ≤ 0 (p(w) ≥ gw−g_1). The upper end contributes at most 2e^{−v²/2} with v = L_1−x−g_1 ≥ g_1−1 for x ≥ 0, and at most 2e^{g_1+g_1L_1+|x|−(L_1+|x|)²/2} for x ≤ 0; the lower end at most e^{−R²/4}; the derivative B' has an additional factor ≤ L_1+|x|+2g_1+2. So |B|+|B'| ≤ 1/100, and |B|+|B'| ≤ e^{−L_1²/8+x} + e^{−R²/8} for x ≤ 0. Since e^p is increasing, W dominates a normal variable N(x,1) restricted to the interval, so P(W ≥ x−1) ≥ 3/4, and p'(w) ≥ g+(g_1−g)e^{min(w,0)} gives E_xp'(W) ≥ g + 0.2g_1e^{min(x,0)}. This proves (a).
(b) |Γ(x+iy)| = e^{y²/2}Γ(x)|E_xe^{iy(W−x)}| and E_x|W−x| ≤ g_1+2 (W lies stochastically between N(x,1) and N(x+g_1,1)). So |E_xe^{iy(W−x)}−1| ≤ 1/8 and |𝔰| ≤ 2(g_1+3) for |y| ≤ δ_1. 𝔰 is real on R; by Taylor's formula and Cauchy's estimates Im 𝔰(x+iy) = yσ'(x)+O(𝖢|y|³), Re 𝔰(x+iy) = σ(x)+O(𝖢y²). With (c) for x ≤ −X_3 the last error is O(𝖢y²e^x). Choose δ_2 small.
(c) e^{p(w)} = e^{−(g_1−g)}(e^{gw}+r(w)) with 0 ≤ r(w) ≤ g_1e^{g_1}e^w for w < 0 and r(w) ≤ e^{g_1+g_1w} for w ≥ 0. So Γ(ζ) = e^{−(g_1−g)}e^{gζ+g²/2}(1+ϑ(ζ)), |ϑ| ≤ 𝖢e^x for x ≤ −2g_1, |y| ≤ 4 (the lower end of the interval contributes O(e^{−R})). Choose X_3 such that 𝖢e^{−X_3+2} is small and use Cauchy's estimate; ϑ is real on R. ∎

**Lemma 4.** Let κ_* > 0 (depending on g_1), L_1 large, ε_0 small, R large; let |λ| ≤ λ_0, let h be as in Proposition 2 with S_0 = [−1,L_1+1]×[−3,3], and f = F_λ+h.
(a) In {|ζ+R_1| ≤ 3} f has exactly one zero a, it is simple and |a+R_1| ≤ g². On the region 𝓡 = {−R_1−2 ≤ x ≤ −X_3, |y| ≤ 2} ∪ {−X_3 ≤ x ≤ 0, |y| ≤ δ_2}

f(ζ) = R_1^{−1}𝒯(ζ)(ζ−a)k(ζ), |∇log|k|| ≤ κ_*(g+g_1e^x), and |∂_λa|, |∂_λk|, |∇∂_λk| ≤ 1.

(b) On {0 ≤ x ≤ p_1−X_1/g_1, |y| ≤ δ_1/2}: f = R_1^{−1}𝒯(ζ)(ζ−a)k(ζ) with |∇log|k|| ≤ C_5g_1(e^{−g_1(p_1−x)/2}+ε_0) and |∂_λ∇log|k|| ≤ 𝖢; C_5 is absolute (independent of g_1, X_1).
(c) For ζ = p_1+ω/g_1, ω in the 1-neighbourhood of the box 𝔅 = [−X_1,X_2]×[−1,1]: f(ζ) = e^{g_1p_1}e^{ζ²/2}(P_λ(ω)+η̂(ω)), |η̂| ≤ ½η_0, |∂_λη̂| ≤ C, with P_λ as in [AT, (5.1)]. So U_f = const + log|P_λ+η̂| − (Im ω)²/g_1² there.

*Proof.* On x ≤ 1 we have by Lemma 3 [𝒯](ζ) ≥ 𝖢^{−1}e^{gx} if x ≤ −X_3, |y| ≤ 3, and [𝒯] ≥ 𝖢^{−1} if −X_3−1 ≤ x ≤ 1, |y| ≤ δ_1. The point ζ has a distance ≥ L_1−x from the segments that carry E_±, so by [AT, (5.8)] and because (L_1+|x|)²/2 ≥ L_1²/2+L_1|x|,

(1.1) |E_±/𝒯| ≤ 𝖢e^{g_1L_1+L_1+|x|−(L_1+|x|)²/2} ≤ e^{−L_1²/4−2|x|} for x ≤ 1; |h/𝒯| ≤ 𝖢ε_1e^{gR_1} = 𝖢g⁴.

Write f = R_1^{−1}𝒯·(ζ+R_1+H), H = R_1(e^λE_++e^{−λ}E_−+h)/𝒯. As R_1 ≤ 2g^{−5/3}, the part of H that comes from h is ≤ 𝖢g^{7/3} ≤ ½g².
(a) For |ζ+R_1| ≤ 3 also R_1|E_±/𝒯| ≤ e^{−R}; so |H| ≤ g², and Rouché's theorem gives a. Put k = (ζ+R_1+H)/(ζ−a). For |ζ+R_1| ≥ 1 in the δ_1/2-neighbourhood of 𝓡, |k−1| = |(a+R_1+H)/(ζ−a)| ≤ 4g²+8e^{−L_1²/4−2|x|} (for x ≤ −R_1/2 because R_1e^{−2|x|} is tiny, for x ≥ −R_1/2 because |ζ−a| ≥ R_1/3), and for |ζ+R_1| ≤ 1 by the maximum principle. In particular f has no other zero in 𝓡. Cauchy's estimate in discs of radius δ_2/2 gives |∇log|k|| ≤ 𝖢(g²+e^{−L_1²/4−2|x|}) ≤ κ_*(g+g_1e^x) if L_1 and R are large. ∂_λH = R_1(e^λE_+−e^{−λ}E_−)/𝒯 is estimated in the same way.
(b) Let u = p_1−x > 0, |y| ≤ 2/g_1, and compare with A = e^{ζ²/2+g_1ζ}. As in the proof of [AT, Lemma 5.7 (a), (3), (4)]: 𝒯 = A(1+O(e^{−g_1u}+e^{−g_1²/4})) (here the terms with w < 0 in Γ contribute e^{−g_1²/2−g_1x}), and |E_±/A| ≤ C e^{−g_1u/2}, because E_±/A = e^{(3∓ir)ω−ω²/g_1²}·(bracket), ω = g_1(ζ−p_1), r = 2^{−1/10}, and the bracket is at most min(2e^{(2g_1+u)²/2}, 1+2e^{(2g_1+u)²/2−(3g_1−|y|)²/2}). Moreover |h/A| ≤ ε_0e^{y²} and |(ζ+R_1)/(ζ−a)−1| ≤ g². So |k−1| ≤ C(e^{−g_1u/2}+ε_0) ≤ ½ in the neighbourhood of radius 1/(20g_1), if X_1 is large; use Cauchy's estimate.
(c) With A = e^{g_1p_1}e^{ζ²/2}e^ω the three main terms are e^{g_1p_1+ζ²/2} times e^ω and e^{±λ}e^{(4∓ir)ω−ω²/g_1²} ([AT, Lemma 5.4]). The brackets differ from 1 by at most e^{−g_1²/4}, the factor 1+ζ/R_1 by C_*/R, e^{−ω²/g_1²} by C(X_1,X_2)/g_1², and h contributes ≤ 3ε_0. So |η̂| ≤ ½η_0 for g_1 large, ε_0 small, R large. ∎

### 1.4 The ascending curves that leave a

Let f = F_λ+h as in Lemma 4, a = x_a+iy_a, v = y−y_a, w = x−x_a, ϱ = |ζ−a|. For |θ| ≤ π/4 let γ_θ be the ascending curve that starts at a in the direction e^{iθ} ([AT, Lemma 2.2]). By Lemma 4, as U_f = const−y²+log|Γ|+log|ζ−a|+log|k|,

(1.2) ẋ = Re 𝔰(ζ) + w/ϱ² + e_1, ẏ = −2y − Im 𝔰(ζ) + v/ϱ² + e_2, |e_1|,|e_2| ≤ e(x),

with e(x) = κ_*(g+g_1e^x) on 𝓡 and e(x) = C_5g_1(e^{−g_1(p_1−x)/2}+ε_0) for 0 ≤ x ≤ p_1−X_1/g_1.

**Lemma 5.** *All γ_θ, |θ| ≤ π/4, reach the line x = p_1−X_1/g_1, that is the side Re ω = −X_1 of the box, at a height with |Im ω| ≤ λ_0/8, after a time ≤ T_1 := C_*R^{8/5}, and x increases along them after they have left {w ≤ 1}. Moreover −R_1 ∈ B(a).*

*Proof.* *Phase A: w ≤ 1.* Near a, |𝔰| ≤ 2g and e ≤ 2κ_*g, so ẇ = w/ϱ²+O(g), v̇ = v/ϱ²−2v+O(g). Hence (v/w)˙ = −2v/w + O(g(1+|v/w|)/w). While |v| ≤ 1.1w ≤ 1.1 we have ẇ ≥ 1/(2.3w), so ∫g dt/w = O(g), and |v/w| ≤ 1+O(g) persists (at the start v/w → tan θ). The line w = 1 is reached in a time ≤ 3 with |v| ≤ 1.1.
*Phase B: from w = 1 to x = −X_3.* By Lemma 3(c), and since ϱ² ≥ 1+v², |v|˙ ≤ −2|v|+|v|/(1+v²)+0.01|v|+e+4g² ≤ −0.98|v|+e+4g². So |v| ≤ 1.1 persists. For x ≤ −R_1/2, 𝔰 = g+O(e^{−R/3}), so 0.9g ≤ ẋ ≤ 2g+1/w, and this part takes a time ≥ cR^{8/5}; at its end |y| ≤ 2κ_*g. For −R_1/2 ≤ x ≤ −X_3 we have |y|˙ ≤ −1.9|y|+e(x)+4g², where e increases along the curve and e ≥ κ_*g, so |y| ≤ 3e(x) ≤ δ_2, and ẋ ≥ 0.9σ(x)−e(x) ≥ ½σ(x) by Lemma 3.
*Phase C: −X_3 ≤ x ≤ 0.* By Lemma 3(b) |y|˙ ≤ −1.7|y|+e(x)+4g², so |y| ≤ 4κ_*g_1 ≤ δ_2 persists if κ_* is small, and ẋ ≥ ½σ(x).
*Phase D: 0 ≤ x ≤ p_1−X_1/g_1.* Here 𝔰 = g_1+O(g_1e^{−g_1²/8}), so 0.8g_1 ≤ ẋ ≤ 1.2g_1 if X_1 is large and ε_0 small, and |y|˙ ≤ −1.7|y|+e(x)+4g². Hence at the end |y| ≤ 4κ_*g_1+4g²+(0.8g_1)^{−1}∫e dx ≤ 4κ_*g_1+4g²+1.25C_5(2e^{−X_1/2}/g_1+ε_0L_1) ≤ λ_0/(8g_1): choose X_1 with 2.5C_5e^{−X_1/2} ≤ λ_0/40, then κ_* and ε_0 small.
*Time:* in B and C ẋ ≥ ½c_0g, so the time is ≤ 3+(R_1+2)/(½c_0g)+2L_1/g_1 ≤ C_*R^{8/5}.
*Last claim:* for ϱ ≤ ¼ the descending flow satisfies ϱ̇ ≤ −1/ϱ+2ϱ+4g ≤ −1/(2ϱ), so D(a,¼) ⊂ B(a), and |a+R_1| ≤ g². ∎

**Lemma 6.** *Let y(θ) be the height Im ω at which γ_θ arrives, and y_± = y(±π/4). Then y is continuous and strictly increasing, y_+−y_− ≥ (π/4)e^{−2T_1}, and |dy_±/dλ| ≤ e^{C_*T_1}.*

*Proof.* As in [AT, proof of Prop. 5.12, Claim 1]: by [AT, Lemma 2.2 (ii)] det(∂_tγ_θ,∂_θγ_θ) = e^{−2t}; at the crossing of the vertical line this gives ∂_xU·dy/dθ = e^{−2t(θ)} in the coordinate ζ, 0 < ∂_xU ≤ 2g_1. In the coordinate ω this is y'(θ) ≥ ½e^{−2T_1}.
*Dependence on λ.* In polar coordinates (ϱ,α) about a, ∇U_f = ϱ^{−1}e^{iα}+𝖲(ζ) with 𝖲 of class C¹, |𝖲| ≤ 2ϱ+4g for ϱ ≤ ½, so dα/dϱ and dt/dϱ are C¹ functions of (ϱ,α,λ) for 0 ≤ ϱ ≤ ½ with bounds C_*, and the curves start at (0,θ). So the position and the time at ϱ = ½ are C¹ in λ with bounds C_*. After that the curves stay in the set where |D²U_f| ≤ C_* and |∂_λ∇U_f| ≤ C_* (Lemma 4; the zero a is at a distance ≥ ⅓, Γ and k are bounded below on the scale δ_2). By Gronwall's inequality |∂_λγ_θ(t)| ≤ C_*e^{C_*t}; at the end the line is crossed with ẋ ≥ 0.8g_1. ∎

### 1.5 End of the proof of Proposition 2

Let h be as in Proposition 2. By Lemma 4(c) and [AT, Lemma 5.3] (with g = g_1, g_1^{−2} ≤ η_0, |η̂| ≤ η_0), for every λ ∈ [−λ_0,λ_0] U_f has a saddle s̃ in the box whose outer descending separatrix ends at a zero b, |g_1(b−p_1)−x_b| ≤ 1/10, and whose inner descending separatrix leaves the box through the side Re ω = −X_1 at a height ỹ(λ), with

ỹ(−λ_0) ≥ ½λ_0, ỹ(λ_0) ≤ −½λ_0.

ỹ is Lipschitz in λ with an absolute constant: write P_{λ'}+η̂_{λ'} = P_λ+(η̂_{λ'}+P_{λ'}−P_λ), where |η̂_{λ'}−η̂_λ+P_{λ'}−P_λ| ≤ C|λ'−λ| in the 1-neighbourhood of 𝔅, and use the last sentence of [AT, Lemma 5.3(c)] for small |λ'−λ|.

Let Δ(λ) = ỹ(λ) − ½(y_+(λ)+y_−(λ)). By Lemma 5 |y_±| ≤ λ_0/8, so Δ(−λ_0) > 0 > Δ(λ_0). By Lemma 6 Δ is Lipschitz with a constant ≤ 2e^{C_*T_1}. Let Δ(λ*) = 0. For all λ ∈ [−λ_0,λ_0] with |λ−λ*| ≤ e^{−(C_*+2)T_1}/8 we get |Δ(λ)| ≤ ¼e^{−2T_1} < ½(y_+(λ)−y_−(λ)), that is

y_−(λ) < ỹ(λ) < y_+(λ).

The measure of these λ is at least e^{−(C_*+2)T_1}/8 ≥ exp(−C'_*R^{8/5}). For such λ there is by Lemma 6 a θ ∈ (−π/4,π/4) with y(θ) = ỹ(λ): the inner separatrix of s̃ and the curve γ_θ (traversed downwards) pass through the same point, so they coincide, and the inner separatrix ends at a. The outer one ends at b. Re b ≥ p_1 > 0 and |a+R_1| ≤ g², so |a−b| ≥ R_1−g² ≥ R. By Lemma 5 −R_1 ∈ B(a). The norm bound was shown in 1.2. ∎

**Theorem 5 is proved.** Used from [AT]: Lemma 2.1 (closeness), Lemma 2.2 (areas), Lemma 5.3 (box of a fork), Lemma 5.4 and the bounds for edge functions. The one parameter that is paid with e^{−O(R^{8/5})} is λ; the balance R/g = R(gR)^{3/2} gives g = R^{−3/5}.

## 2. Theorem 4 (Claim 1): proof at level 2

**2.0. What was received and what is used.** My own attempt (level 1) ended with a gap: a small-ball estimate for the first variation of the separatrix; I sent a level 2 request. Answer: (a) the text [A] = `n066_T3_audit_version.md` (md5 257a6de7…) counts as known; its lemmas and formulas are quoted with the letter A (Lemma A14, (A7.5)); (b) one new statement, without proof:

> **Proposition 25 (received).** Let f be in the good event G_T, γ a separatrix with descending clock as in Theorem 4 with a leg [r_a,r_2] as in Lemma A15, and let 𝔇 = {t_1,…,t_k} be the bad times as in A7.2, t_{k+1} = r_a, t_{k+2} = r_2. There is an entire function g_1 of Fock norm 1 with V_{g_1}(t_i) = 0 for all i and |φ''_{f,γ,g_1}(0)| ≥ exp(−Λ⁵).

**Proposition 25 is a premise of this section. I have not seen its proof.** Everything else is proved here or in [A]. The event G_T was not defined in the message; the proof below uses the event 𝒢_T of 2.1 and needs Proposition 25 for f ∈ 𝒢_T (or for f ∈ 𝒢_T ∩ G_T, if P*(G_T^c) ≤ C exp(−T/M^C)).

**2.1. Conventions and the good event.** M is large, K = C_1M², ϱ_0 = K^{−5}, η = K^{−20}, m_0 = K^{44}, and Y_0, L_1, D_1, m, Λ are the powers of K in (A7.1), with absolute exponents C_1' ≪ … ≪ C_5'. Now T is *any* number with M^{C_4} ≤ T ≤ e^M, and

Δ = T/K^{60}, G = e^{Δ/100}, κ = G^{−1/1000}, H = e^{3M}.

C_4 is chosen last, so large that e^{100M}, 2^{100m_0}, T^{100} and exp(Λ⁶) are ≤ G^{10^{−6}}. (Possible: T ≤ e^M gives T^{100} ≤ e^{100M}, and Δ ≥ M^{C_4}/(C_1M²)^{60} exceeds any given power of M.)

𝒢_T is the event that (1) |f_w(ζ)| ≤ e^M for |w| ≤ e^{2M}, |ζ| ≤ 8, and (2) ||F(s)|−1| ≥ κ for every critical point s ∈ D(0,2) of U.

**Lemma 7.** P(𝒢_T^c) ≤ Ce^{−T}+Cκ² ≤ C exp(−T/M^{C_4}).

*Proof.* (1) In one unit disc of points w the bound fails with probability ≤ C exp(−ce^{2M}) (proof of Lemma A1), and Ce^{4M} discs suffice; Ce^{4M}exp(−ce^{2M}) ≤ C exp(−e^M) ≤ Ce^{−T}. (2) By the Rice formula (proof of Lemma A1) the expected number of critical points in D(0,2) with ||F|−1| ≤ κ is ≤ Cκ². Finally κ² = exp(−T/(5·10⁴K^{60})). ∎

The events (g2), (g3), (g4) of A6.1 have complements of probability about e^{−cM}. This is too much here, and they are not used. We call γ *regular* if it is as in Theorem 4: U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, clock at ϱ_0.

**Lemma 8 (replaces Lemma A7 and (A7.2)).** Let f satisfy (1), γ regular, s ∈ D(0,1), −∞ ≤ r ≤ T, w = γ(r) (w = s for r = −∞). Then |w| ≤ e^M, −M ≤ U(w) ≤ M, |f_w(ζ)| ≥ ½|f_w(0)| for |ζ| ≤ 2/K, and |X| ≤ K, |D^jX| ≤ K^{j+1} (j = 1,2,3) in D(w,1/K). Moreover ∫_{−∞}^T|X|²dr ≤ 2M.

*Proof.* U decreases along γ, so U(w) ≥ U(γ(T)) ≥ −M. As long as γ stays in D(0,e^{2M}), U ≤ M by (1), so ∫|X|²dr ≤ 2M, and the length of γ([0,r]) is ≤ (2MT)^{1/2} ≤ e^M−2; hence γ((−∞,T]) ⊂ D(0,e^M). Let E be the closure of γ([r,τ(γ))): it is connected, diam E ≥ 1/2, U ≤ U(w) on E. The function v(ζ) = log|f_w(ζ)/f_w(0)| = U(w+ζ)−U(w)+|ζ|²/2 is subharmonic, ≤ 1 on (E−w) ∩ D(0,1/4) and ≤ 2M in D(0,1/4). E−w joins 0 to ∂D(0,1/4), so v(ζ) ≤ 1+6M|ζ|^{1/2} by the projection theorem of Beurling and Nevanlinna. From here on the proof of Lemma A7 applies word for word. ∎

**2.2. Near the saddle.** For entire g let ‖g‖_* = sup{|g_w(ζ)| : |w| ≤ e^{2M}, |ζ| ≤ 8} and V_g(r) = ∫_{−∞}^r e^{−2u}d[(g/f)(γ(u))]. As in A7.1, x = |X(γ)|, ρ(r) = r−log x(r).

**Lemma 9.** Let f ∈ 𝒢_T, γ regular, λ = 1+|F(s)| ≥ 2+κ, −λ' = 1−|F(s)| ≤ −κ.
(i) As long as |γ−s| ≤ 10ϱ_0: d|γ−s|/dr ≥ (3/2)|γ−s| and |X(γ)| ≥ |γ−s|. Moreover |γ(r)−s| ≤ 2ϱ_0e^{λr} for r ≤ 0.
(ii) If ‖g‖_* ≤ e^M, then h = g/f, h', h'' are ≤ H in the discs D(γ(r),1/K), r ≤ T, and |V_g(0)| ≤ H/κ. If g is a GEF, V_g(r) has a standard deviation ≤ H/κ for 0 ≤ r ≤ T.
(iii) Any other critical point of U has a distance ≥ κ² from s.
(iv) Let ‖g_1‖_*, ‖g_2‖_* ≤ e^M, f_ϑ = f+ϑ_1g_1+ϑ_2g_2, ϑ ∈ ℂ². The saddle s_ϑ near s and the point where its separatrix γ_ϑ crosses the normal line of γ at γ(0) (complexified as in A7.3) are analytic in |ϑ| ≤ κ³. With the notation (A7.6), e^{−2ρ(0)}ω_ϑ(0) = ϑ·Im V(0)+O(|ϑ|²κ^{−7}) for |ϑ| ≤ κ⁴.

*Proof.* (i) The first part is Lemma A9(i); its proof uses only |DX| ≤ K², |D²X| ≤ K³ in D(s,1/K) and K³ϱ_0 = K^{−2}, i.e. Lemma 8 for w = s. It also gives |u_2| ≤ 15K^{−2}|u_1| for the components of u = γ−s in the unstable and the stable eigendirection. So (log|u_1|)' = λ+O(K³|u|), and ∫_{−∞}^0K³|u|dr ≤ K³ϱ_0∫e^{3r/2}dr ≤ K^{−2}; integrate.
(ii) |f_w| ≥ ½e^{−M} in D(0,2/K), so |h| ≤ 2e^{2M} there; Cauchy's estimates give the first claim. As X(s) = 0, |X(γ(r))| ≤ 4K²ϱ_0e^{λr} for r ≤ 0, and |V_g(0)| ≤ 4HK²ϱ_0/(λ−2) ≤ H/κ. For a GEF g and w = γ(u), h'(w) = g_w'(0)/f_w(0)−g_w(0)f_w'(0)/f_w(0)² has a standard deviation ≤ CM²e^M; use Minkowski's inequality in V_g(r) = ∫e^{−2u}h'Xdu.
(iii) For |z−s| ≤ cκ/K³ DX(z) differs from DX(s) by at most κ/4, so X is injective in this disc.
(iv) For |ϑ| ≤ e^{−3M} the complexified field X_ϑ is analytic in the 1/(2K)-neighbourhoods of the points of γ, with the bounds of Lemma 8 doubled, and |∂_ϑX_ϑ| ≤ CH. By (iii) and the theorem on implicit functions, X_ϑ = 0 has exactly one solution s_ϑ with |s_ϑ−s| ≤ cκ/K³ if |ϑ| ≤ cκ²/(K³H), in particular if |ϑ| ≤ κ³ (H is ≤ κ^{−1/100}); it is analytic. The unstable manifold is the fixed point of the integral equation of A4.5 in the space with the weight e^r; its contraction constant is ≤ CK³ϱ_0(1/(λ−1)+1/(1+λ')) ≤ CK^{−2}, *without any lower bound for λ'* (as in the proof of Lemma A11). So it is analytic in ϑ. It crosses the normal line at γ(0) transversally, as |X(γ(0))| ≥ ϱ_0. So ω_ϑ(0) is analytic and bounded by a constant in |ϑ| ≤ κ³. The linear part of e^{−2ρ(0)}ω_ϑ(0) is ϑ·Im V(0) by (A4.3), and Cauchy's estimate bounds the rest by C|ϑ|²κ^{−6}. ∎

**2.3. Lemmas A14–A18 for regular separatrices.** Put ℓ = e^{−Y}G^{−10}; the box B = B(f,γ,𝔇) is (A7.4), and φ_{f,γ,g} is (A7.10).

**Lemma 10.** Let f ∈ 𝒢_T and γ regular, M^{C_4} ≤ T ≤ e^M. Then Lemmas A14, A15, A16, the bound (A7.5) and Lemmas A17, A18 hold, with the condition ‖g‖_* ≤ M replaced by ‖g‖_* ≤ e^M, and with 0 ≤ Y ≤ T².

*Proof.* I went through the proofs in [A]. They use f only through the bounds (A7.2) at the points γ(r), r ≤ T (now Lemma 8), and through four other facts, which are replaced as follows.

1. *A14(iv), the budget of U.* U decreases along γ by at most 2M (Lemma 8). So there are ≤ 1+9MK²η^{−2} ≤ m_0 slow intervals, and the rest of [0,T] has length ≤ 2M/η² ≤ K^{41}. The position of γ in the plane is not used.
2. *A15, the size of T.* The proof needs (T−21 log K−K^{41})/m_0 ≥ 4K^{15}Δ+2. As K^{15}Δ = T/K^{45} and m_0 = K^{44}, this holds for every T ≥ K^{50}. (A7.3) gives |ρ'| ≤ 2K², so Y ≤ T²; and Y ≥ 0, since ρ(0) ≥ −log K.
3. *A16(c).* The length of γ([0,T]) is ≤ (2MT)^{1/2}, so ∫_0^{r_2}(1+x+|c_I|)dr ≤ T² as before.
4. *A17, the initial value.* In [A] it is taken from ||F(s)|−1| ≥ e^{−M}. Now Lemma 9(iv) gives q(0) = ϑ·Im V(0)+O(|ϑ|²κ^{−7}), and κ^{−7} ≤ G^{1/100}. So (A7.8) holds with its error O(|ϑ|²G^{1/2}). The domain |ϑ| ≤ 4ℓ ≤ 4G^{−10} lies in |ϑ| ≤ κ⁴. The two clocks (at ϱ_0, and σ_ϑ(0) = 0) differ by ≤ C|ϑ|κ^{−3} ≤ G^{−9}, as in Remark (2) after A17.

In A17 and A18 the numbers H, Λ, T, K occur only in factors K^CH^CΛ^CT^C, which are ≤ G^{1/100} by the choice of C_4. In A17, A18(a), (c) nothing else changes. For A18(b) I give a shorter proof.

*A18(b): let ϑ be real, |ϑ| ≤ 2ℓ, and let γ_ϑ be regular for f_ϑ ∈ 𝒢_T (up to a constant factor of f_ϑ), with a leg [r_a',r_2'] as in A15 with the same Y. Then |φ(ϑ)| ≤ Ge^{−2(Y+Δ)}.* On [r_a,r_2] both ω_ϑ and ω^W_ϑ solve (A7.7) with the same ϑ. As long as |ω_ϑ| ≤ K^{−10}, their difference D satisfies D' = (2c_R+O(K⁷|D|+G^{−8}))D with c_R ≥ 0.9; so |D| grows at least like e^{1.7u}, and |D(r)| = e^{2ρ(r)}|φ(ϑ)|(1+O(K^{−3})). Suppose |φ(ϑ)| > Ge^{−2(Y+Δ)}. As |D(r_a)| ≤ G^{−7}, there is r_4 ∈ (r_a,r_2) with e^{2ρ(r_4)}|φ(ϑ)| = K^{−11}, and then Y+3 < ρ(r_4) < Y+Δ−½log G. Let r̃ = r_4+σ_ϑ(r_4) be the corresponding time of γ_ϑ. There X_ϑ/X = 1+iω(1+conj c)+O(K³ω²x+G^{−8}), so the quantities of γ_ϑ satisfy

|c_I^ϑ(r̃)| ≥ 2·1.9·0.9|ω|−O(K^{−16}+K⁶ω²+K³|ω|x+G^{−7}) ≥ K^{−11},   ρ_ϑ(r̃) = ρ(r_4)+O(K^{−8}).

Hence Y < ρ_ϑ(r̃) and ρ_ϑ < Y+Δ on [0,r̃], because ρ ≤ Y on [0,r_a] and ρ increases on [r_a,r_4]. As ρ_ϑ ≤ Y on [0,r_a'] and ρ_ϑ(r_2') = Y+Δ, we get r_a' < r̃ < r_2'. So r̃ belongs to the leg of γ_ϑ, where |c_I^ϑ| ≤ K^{−16} by A15(c). This is a contradiction. ∎

**2.4. End of the proof of Theorem 4 (as in A7.5).** For integers Y, a ≥ 0 let 𝓔(Y,a) be the set of the f ∈ 𝒢_T that have a regular separatrix γ of a saddle s ∈ D(0,1) with a leg as in A15 with this Y, such that e^{−a−1} < P_g(B(f,γ,𝔇)) ≤ e^{−a}; P_g is the law of a GEF g, 𝔇 the set of all stops in (0,r_a) with x ≤ x_d. By Lemma 10 every f ∈ 𝒢_T with a regular separatrix lies in some 𝓔(Y,a), Y ≤ T². By Lemma 9(ii) and Šidák's inequality P_g(B) ≥ (ce^{−T²}κ/H)^{m_0+1} ≥ e^{−T³}. So there are ≤ T⁶ classes. Fix one.

*(a) Good directions.* Let B^{good} be the set of the g ∈ B with ‖g‖_* ≤ e^M and max(ℓ|φ'(0)|, ℓ²|φ''(0)|) ≥ G^{−25}e^{−2Y}, φ = φ_{f,γ,g}. **Then P_g(B^{good}) ≥ 0.1·P_g(B).** Let g_1 be as in Proposition 25 *(the only place where it is used)*, g = yg_1+g', y = Re⟨g,g_1⟩. So y is a real Gaussian variable of variance ½, independent of g'. As V_{g_1}(t_i) = 0, g ∈ B ⇔ g' ∈ B. By the Gaussian correlation inequality P(g' ∈ B, ‖g'‖_* ≤ e^M/2) ≥ ½P(B). Also ‖g_1‖_* ≤ e^{32}. For such g', Lemma A17 for f+ϑ_1g_1+ϑ_2g' shows that φ''(0) is a quadratic polynomial in y with leading coefficient A = φ''_{f,γ,g_1}(0). So |φ''(0)| ≥ |A|/50 ≥ e^{−Λ⁵}/50 for y ∈ [−1,1] outside a set of length ≤ 0.6, and ℓ²e^{−Λ⁵}/50 ≥ G^{−25}e^{−2Y}. The density of y is ≥ 0.2 on [−1,1]; and ½·0.2·1.4 > 0.1.

*(b) Rotation.* Let 𝓗 be the set of the pairs (f,g) with f ∈ 𝓔(Y,a) and g ∈ B^{good}(f,γ,𝔇) for one of the curves γ in the definition of 𝓔(Y,a). By Fubini's theorem (measurability as in A4.6) and (a), P(𝓗) ≥ 0.1e^{−a−1}P*(𝓔(Y,a)). With F_θ, G_θ as in (AF4), P(𝓗) = ℓ^{−1}E|{θ ∈ [0,ℓ] : (F_θ,G_θ) ∈ 𝓗}|. If (F_θ,G_θ) ∈ 𝓗, the saddle and the separatrix continue to θ = 0 (Lemma 9(iv)). We label them by the saddle of f = F_0 and one of its two branches. By the proof of Lemma 9(iii) two such saddles of f have a distance ≥ κ²/2, also if they come from different g. So for fixed f there are ≤ Cκ^{−4} ≤ G^{1/200} labels b. Let 𝒯_b be the set of the θ ∈ [0,ℓ] for which the pair with label b shows (F_θ,G_θ) ∈ 𝓗. Then P(𝓗) ≤ ℓ^{−1}EΣ_b|𝒯_b|.

*(c) |𝒯_b| ≤ ℓe^{−Δ/2}.* Let θ_0 ∈ 𝒯_b, f_0 = F_{θ_0}, g_0 = G_{θ_0}, φ = φ_{f_0,γ_{θ_0},g_0}. As F_θ = cos(θ−θ_0)(f_0+tan(θ−θ_0)g_0), Lemma A18(b) gives |φ(tan(θ−θ_0))| ≤ Ge^{−2(Y+Δ)} for all θ ∈ 𝒯_b. The function φ̃(τ) = e^{2Y}φ(ℓτ) is analytic and ≤ 1 in |τ| ≤ 2, real for real τ, and max(|φ̃'(0)|,|φ̃''(0)|) ≥ G^{−25} =: κ_4. By Cauchy's estimates |φ̃'| or |φ̃''| is ≥ κ_4/2 on |τ| ≤ cκ_4, so {|τ| ≤ cκ_4 : |φ̃| ≤ Ge^{−2Δ}} has length ≤ C(Ge^{−2Δ}/κ_4)^{1/2}. Cover [0,ℓ] by C/κ_4 intervals of length cκ_4ℓ/2 and use this in each interval that contains a point θ_0 ∈ 𝒯_b: |𝒯_b| ≤ Cℓκ_4^{−3/2}G^{1/2}e^{−Δ} = CℓG^{38}e^{−Δ} ≤ ℓe^{−Δ/2}, as G^{38} = e^{0.38Δ}.

*(d) For fixed f and b: P_g{𝒯_b ≠ ∅} ≤ 2^{8m_0}e^{−a}.* Let θ_0 ∈ 𝒯_b and f_0, g_0 as in (c), 𝔇_0 the stops of f_0. Up to a constant factor, f = F_0 is f_0−tan(θ_0)g_0. By Lemma A18(c) the separatrix γ of f with the label b has near the times of 𝔇_0 and near r_a a set 𝔇 of stops t_i and a time r_a' with ρ = Y. As G_0 = G_{θ_0}/cos θ_0+tan(θ_0)F_0 and V^f_{F_0} = 0 (F_0/f is constant), V^f_g = V^f_{g_0}/cos θ_0, and A18(c) gives g ∈ 2B(f,γ,𝔇). Again by A18(c), ½B(f,γ,𝔇) ∩ {‖·‖_* ≤ e^M} ⊂ B(f_0,γ_{θ_0},𝔇_0). So by the correlation inequality P_g(½B(f,γ,𝔇)) ≤ 2e^{−a}. A box given by n real linear functionals satisfies P(tB) ≤ t^nP(B) for t ≥ 1, because the Gaussian density decreases on rays; with n = k+1 ≤ m_0+1 and t = 4: P_g(2B(f,γ,𝔇)) ≤ 2·4^{m_0+1}e^{−a}.
The pair (𝔇,r_a') depends on g, but for fixed f and b it takes few values: all these times lie in maximal intervals with x ≤ 2.1η that contain a point with x ≤ 2.01η. As in A14(iv) there are ≤ m_0 of them. Each contains at most one stop and at most one time with ρ = Y, c_R > 0. So there are ≤ m_02^{m_0} pairs, and the claim follows by summation.

*(e) Sum.* P(𝓗) ≤ e^{−Δ/2}EΣ_b1{𝒯_b ≠ ∅} ≤ e^{−Δ/2}G^{1/200}2^{8m_0}e^{−a}. With (b), P*(𝓔(Y,a)) ≤ 30e^{−Δ/2}G^{1/200}2^{8m_0} ≤ e^{−Δ/3}; *the factor e^{−a} has cancelled.* The sum over ≤ T⁶ classes is ≤ e^{−Δ/4}. With Lemma 7 the outer probability in Theorem 4 is at most

Ce^{−T}+Cκ²+e^{−Δ/4} ≤ C exp(−T/(5·10⁴K^{60})) ≤ C exp(−T/M^{C_4}), since K = C_1M² and C_4 is large. ∎ (given Proposition 25)

**2.5. Order of the constants.** C_1 (Lemma 8); then C_1' ≪ C_2' ≪ … ≪ C_5' as in (A7.1), which fix Y_0, …, Λ as powers of K; then C_4; then M ≥ C. T is free in [M^{C_4},e^M]; it enters only through Δ, G, κ.

**2.6. What this proof does and does not show.** It shows: Proposition 25 for f ∈ 𝒢_T ⇒ Theorem 4. Proposition 25 replaces Proposition A20, which is proved in [A] for curves in D(0,M). The proof of A20 does not carry over word for word: in Lemma A22 (Z1) the convex function Ψ(ζ) = max_r(Re(ζ(γ(r)−s))−r) has the Lipschitz constant 2M because |γ−s| ≤ 2M. A regular curve only satisfies |γ(r)−s| ≤ ϱ_0+(2Mr)^{1/2}. So near-maximal times go up to about MΛ², the Lipschitz constant becomes about MΛ, and the bad area in (Z1) is no longer small. This is the point at which Proposition 25 contains new work.

**2.7. What I checked in [A].** *Re-derived line by line, because Theorem 4 depends on it with the new constants:* the identities (A7.3); Lemma A14 (i)–(iv); Lemma A15; Lemma A16; the bound (A7.5); the equations (A7.7) of the moving frame, their linear part and the error estimate (A7.9); Lemma A17; Lemma A18 (a)–(c), with a new proof of (b); all of A7.5. For Corollary 8: the proof of Corollary A5. *Read, but not re-derived in every line:* A4 (proof of Theorem A1), which enters only Corollary 8; A6.1–A6.5; Lemma A19 and the proof of Proposition A20 (A7.6–A7.9). Lemma A19 and Proposition A20 are not used here, because Proposition 25 takes their place.

**Status of Proposition 25.** Not proved, not refuted. I tried to adapt A7.6–A7.9 to curves that travel far and did not succeed. For such curves the near-maximal times of Re(ζ(γ−s))−r may lie on several slow strands at mutual distances between K^{−6} and K², and I could not show that Im(ζX) has the same sign on all of them; the positivity of the form 𝔔 in A7.8 needs this. So this blind check covers the whole chain *except* Proposition 25, which needs its own independent check.

## 3. Corollary 7 (Claim 2): proved from Theorem 4 (so: level 2, given [A] and Proposition 25)

Let C_4 be the constant of Claim 1, ε = min(1/10, 1/(2(1+C_4))), M = R^ε. We show P{D_z ≥ R} ≤ C exp(−R^{1+ε}). The law of D_z does not depend on z; let z = 0. We may assume that R is large. All probabilities are outer probabilities, Q(w,ρ) are squares, trajectories run downwards.

**Step 1 (localization).** By [NSV, Theorem 1.4], applied with R², 2R², 4R², outside an event of probability ≤ C exp(−cR²) no gradient curve joins ∂Q(0,ρ) with ∂Q(0,2ρ) for ρ = R², 2R², 4R². Let D_0 ≥ R, a = a_0, and let b be a zero with |b−a| ≥ R whose basin is a neighbour of B(a). By fact (1) there is a saddle s with descending separatrices that end at a and at b. The trajectory from 0 to a gives a ∈ Q(0,2R²); the separatrix from s to a gives s ∈ Q(0,4R²); the separatrix from s to b gives b ∈ Q(0,8R²), and all these curves lie in Q(0,8R²).

**Step 2 (two more exceptional events).** (i) U > M somewhere in Q(0,8R²+1): probability ≤ CR⁴exp(−ce^{2M}) ≤ C exp(−R²) ([NSV, Lemma 4.1]). (ii) In Q(0,8R²) there is a curve of diameter ≥ R/8 on which U < −M: by [NSV, Theorem 4.3] (log²R ≤ M ≤ R²), applied to at most CR² translated squares of side R, the probability is ≤ CR²exp(−cRM^{3/2}) = CR²exp(−cR^{1+3ε/2}). We assume that neither event occurs.

**Step 3 (a long separatrix lives long).** As |a−s|+|s−b| ≥ R, one of the two separatrices, γ, ends at a zero e with |e−s| ≥ R/2. Let the clock be at K^{−5}, K = C_1M², and let τ be the time at which γ reaches e. U decreases along γ, so {U < −M} is a terminal piece of γ; by (ii) its diameter is < R/8. So γ reaches the circle |w−s| = R/4 for the first time at a time r_2 at which U ≥ −M. Between the times 0 and r_2 the length of γ is at least R/4−K^{−5} ≥ R/5. By the Cauchy–Schwarz inequality

(R/5)² ≤ r_2∫_0^{r_2}|∇U(γ)|²dr = r_2(U(γ(0))−U(γ(r_2))) ≤ 2Mr_2, so r_2 ≥ T := R²/(50M).

Hence U(γ(T)) ≥ U(γ(r_2)) ≥ −M, and diam γ([T,τ)) ≥ |e−γ(r_2)| ≥ R/2−R/4 ≥ 1/2.

**Step 4 (Claim 1).** There is w ∈ Z[i] ∩ Q(0,4R²+1) with s ∈ D(w,1). By fact (2) and Claim 1 the probability that such a saddle and separatrix exist in a given D(w,1) is at most C exp(−T/M^{C_4}). The conditions M ≥ C and M^{C_4} ≤ T ≤ e^M hold for large R, because ε(1+C_4) ≤ ½. Moreover T/M^{C_4} = R^{2−ε(1+C_4)}/50 ≥ R^{3/2}/50. Adding everything,

P{D_0 ≥ R} ≤ C exp(−cR²) + C exp(−R²) + CR²exp(−cR^{1+3ε/2}) + CR⁴exp(−R^{3/2}/50) ≤ C'exp(−R^{1+ε}). ∎

*Remark.* The same computation with a bound exp(−cT) in place of Claim 1 and with M = R^{2/5}, T = R^{8/5}/50 gives exp(−cR^{8/5}): both terms RM^{3/2} and R²/M are then R^{8/5}. This is the form in which a small-ball hypothesis would give Corollary 8.

## 4. Corollary 8 (Claim 4): proved, level 2, given [A]; Proposition 25 is not used

*Upper bound.* Assume (SB) (text in Section 1 of [A]). Corollary A5(a) gives P{D_z ≥ R} ≤ C exp(−cR^{8/5}) for R ≥ 1. I checked its proof; the main line is this. Let z = 0, M = R^{2/5}. Outside an event of probability ≤ C exp(−cR^{8/5}) ([NSV] Theorems 1.4, 4.3 and Lemma 4.1), D_0 ≥ R gives a saddle s ∈ Q(0,4R²) with a separatrix γ that covers a distance ≥ R/4 while |U| ≤ M; by Cauchy–Schwarz it lives longer than R²/(32M) = R^{8/5}/32. Put v = exp(−R^{8/5}/(32K)), K = K(p,q) with p, q from (SB). Then τ(γ) > K log(1/v). Theorem A1 bounds the probability of such a separatrix with (i) and (ii) by Cv per unit disc, (SB) bounds the probability of one that violates (i) or (ii) by Cv^c, and there are ≤ CR⁴ unit discs.

*Lower bound.* P{D_z ≥ R} ≥ exp(−CR^{8/5}) is Theorem 5 (Section 1). It needs no hypothesis.

*All R ≥ 1.* For R ≥ R_0 the two bounds give exp(−Θ(R^{8/5})). For 1 ≤ R ≤ R_0 the upper bound C exp(−cR^{8/5}) may exceed 1; there we need P{D_z ≥ 1} < 1.

**Lemma 11.** P{D_0 < 1} > 0.

*Proof.* Let f_0(z) = z(z−p), p = ½, U_0 = log|f_0|−|z|²/2, X_0 = z−1/conj z−1/conj(z−p). *Critical points.* X_0 = 0 implies |z|² = 1+z/(z−p); so z/(z−p) is real, and z is real. On each of the intervals (−∞,0), (0,p), (p,∞) the function 1/x+1/(x−p) decreases and x increases, so there is exactly one solution: x_−, x_m, x_+. With F_0 = (f_0'/f_0)', a = 1/x, b = 1/(x−p) and a+b = 1/a we have |F_0| = a²+b² = 1+b(b−a). At x_m b < 0 < a, and at x_+ b > a > 0; so |F_0| > 1: saddles. At x_− a < b < 0, so |F_0| < 1: a maximum. All three are nondegenerate. *Separatrices.* The real axis is invariant. The descending separatrices of x_m end at 0 and at p. Those of x_+ run along the axis: one ends at p, the other goes to the right. On |z| = 2, Re(conj(z)X_0) = 3−Re(z/(z−p)) ≥ 3−4/3 > 0, so no trajectory enters D(0,2) from outside.
All this is stable: if sup_{|z| ≤ 3}|f−f_0| ≤ δ and δ is small, then f has in D(0,2) exactly two zeros a_0, a_1 (near 0 and p), exactly two saddles and one maximum near x_m, x_+, x_−, X is directed outwards on |z| = 2, 0 lies in the basin of a_0, the separatrices of the first saddle end at a_0 and a_1, and those of the second one end at a_1 and leave D(0,2). A saddle outside D(0,2) has no separatrix that ends at a_0. So by fact (1) a_1 is the only neighbour of B(a_0), and D_0 = |a_1−a_0| < 1. The event sup_{|z| ≤ 3}|f−f_0| ≤ δ has a positive probability, because the ξ_k are independent with a positive density and the tail of the series is small with positive probability. ∎

So P{D_z ≥ R} ≤ min(C exp(−cR^{8/5}), 1−δ_0) ≤ exp(−c'R^{8/5}) for all R ≥ 1, with δ_0 = P{D_0 < 1} > 0 and a suitable c' > 0. Together with Theorem 5: P{D_z ≥ R} = exp(−Θ(R^{8/5})) for R ≥ 1, if (SB) holds. ∎

