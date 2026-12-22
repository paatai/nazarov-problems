Curated by Paata Ivanisvili

# N121, second target, part 5: the centroid and the circumcentre relative to the mean width

Problem id: N121. Constructor A. Started 22 December 2026, 10:05 PT.

**Status: PROVED** for all dimensions d ≥ 20, and for d ≥ 4 for the bodies with diam K = 2R (complete proofs below, by hand; not yet audited). For 3 ≤ d ≤ 19 and general bodies the same constant is a conjecture with numerical support.
* **Theorem 11** gives the sharp constant in |g−o| ≤ C·(mean width) in all large dimensions. It is attained in the limit by needles, not by the bodies that are extremal for the circumradius. This is a part of item (2) of "What remains open" on the sheet N121.

(The number 10 is left out to avoid a confusion with Theorem 10 of the target `centroid-circumcentre`.)

## 1. Claims

> **Notation.** K ⊂ R^d a convex body (compact, convex, with interior points), g its centroid, B(o,R) the smallest ball that contains K; w̄(K) the mean width; γ_d the mean width of a segment of length 1 (γ_d = ∫|⟨e,u⟩|dσ(u) for a unit vector e; σ the rotation invariant probability measure on the unit sphere).
>
> **Theorem 11.**
> (a) Let d ≥ 20. Then |g−o| < ((d−1)/(2(d+1)γ_d))·w̄(K) for every convex body K ⊂ R^d.
> (b) Let d ≥ 4. Then the same inequality holds for every convex body K ⊂ R^d with diam K = 2R (that is, K contains two antipodal points of the sphere ∂B(o,R)).
> (c) For no d ≥ 2 does the inequality hold for all K (with diam K = 2R) with a smaller constant. So the constant in (a) and (b) is optimal.

## 2. The functional V

For a compact convex set L ≠ ∅ let V(L) = w̄(L)/γ_d. We use: V is monotone under inclusion, and strictly monotone; V of a segment is its length; V of a plane convex set is half of its perimeter (for a polygon with the edge vectors a_k the width is ½Σ|⟨a_k,u⟩|); V(L) = (2/γ_d)∫h_L dσ.

**Lemma 6.** Let L be compact and convex, p a unit vector and x, x', y, y' ∈ L. Then
(2.1)  V(L) ≥ ½[⟨x+x',p⟩+|x−x'|] + ½[−⟨y+y',p⟩+|y−y'|].

*Proof.* Let H = {u: ⟨u,p⟩ > 0}. ∫_H⟨w,u⟩dσ = (γ_d/2)⟨w,p⟩ and ∫_H|⟨w,u⟩|dσ = (γ_d/2)|w| for every vector w. Since max(α,β) = (α+β)/2+|α−β|/2, ∫_Hh_L dσ ≥ ∫_Hmax(⟨x,u⟩,⟨x',u⟩)dσ = (γ_d/4)(⟨x+x',p⟩+|x−x'|). The same for −H with y, y'. Add and multiply by 2/γ_d. ∎

**Setting.** Let o = 0, R = 1; B is the unit ball. Let p_1, …, p_k ∈ K, |p_j| = 1, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0; Q = conv{p_j} ⊂ K; N = Σλ_jp_j⊗p_j. N is positive semidefinite with trace 1, and NB ⊂ Q, because Nx = Σλ_j(1+⟨p_j,x⟩)p_j for x ∈ B. Let 1−η be the largest eigenvalue of N and p a unit eigenvector, Np = (1−η)p. So 0 ≤ η < 1 and ±(1−η)p ∈ Q. Put c_j = ⟨p_j,p⟩; then Σλ_jc_j = 0 and Σλ_jc_j² = 1−η.

**Lemma 7 (V > 2).** V(K) > 2.

*Proof.* Let t_j = ⟨p_j,u⟩, A = max t_j, B' = −min t_j, and let Λ be the sum of the λ_j with t_j > 0. Σλ_jt_j = 0 gives Σλ_j|t_j| ≤ 2min(AΛ,B'(1−Λ)) ≤ 2AB'/(A+B') ≤ (A+B')/2 ≤ w_K(u)/2. Integration gives V(K) ≥ 2. If V(K) = 2, then for every u all these inequalities are equalities; so |t_j| = A = B' for all j and w_K(u) = 2|⟨p_1,u⟩|, and K is a segment, a contradiction. ∎

**Lemma 8 (contact points).**
(i) If η ≥ .12, then V(Q) > 2.112.
(ii) If η ≤ 1/4, then V(Q) ≥ 2+½min(f(η/(1+η)),f(1)), where f(δ) = √(2(1−η)δ+η²)−δ−η.

*Proof.* (i) With A, B' as above, Σλ_j(A−t_j)(B'+t_j) ≥ 0 gives AB' ≥ Σλ_jt_j² = ⟨Nu,u⟩. So w_Q(u) = A+B' ≥ 2⟨Nu,u⟩^{1/2} and V(Q) ≥ (2/γ_d)∫⟨Nu,u⟩^{1/2}dσ(u). The right side depends only on the eigenvalues ν_1, …, ν_d of N; it is a concave symmetric function of them. The vector (ν_i) lies in the convex polytope {0 ≤ ν_i ≤ .88, Σν_i = 1}, whose extreme points are the permutations of (.88,.12,0,…,0). So the minimum is at N_0 = diag(.88,.12,0,…,0). ⟨N_0u,u⟩^{1/2} is the support function of a plane ellipse with the semi-axes √.88 and √.12. So V(Q) ≥ V(ellipse) = half of the perimeter of this ellipse. The inscribed 16-gon with the vertices (√.88cos(kπ/8),√.12sin(kπ/8)) has half of the perimeter > 2.112.
(ii) Let J_+ = {j: c_j ≥ 0}, J_− = {j: c_j < 0}. Both are nonempty, and Σ_{J_+}λ_j|c_j| = Σ_{J_−}λ_j|c_j| = ½Σλ_j|c_j| ≥ ½Σλ_jc_j² = ½(1−η). So Σ_{J_±}λ_j ≥ ½(1−η), hence Σ_{J_±}λ_j ≤ ½(1+η). Let κ_± = max{1−c_j²: j ∈ J_±}. Then η = Σλ_j(1−c_j²) ≤ ½(1+η)(κ_++κ_−). Let j_± ∈ J_± be indices where the maxima are attained, and δ_± = 1−|c_{j_±}| ∈ [0,1]. Since κ_± = δ_±(2−δ_±) ≤ 2δ_±,
(2.2)  δ_++δ_− ≥ δ_0 := η/(1+η).
Apply (2.1) to L = Q with x = p_{j_+}, x' = (1−η)p, y = p_{j_−}, y' = −(1−η)p. We have ⟨x+x',p⟩ = 2−δ_+−η and |x−x'|² = 1+(1−η)²−2(1−η)(1−δ_+) = 2(1−η)δ_++η². So the first bracket is 2+f(δ_+), and the second one is 2+f(δ_−). Hence V(Q) ≥ 2+½(f(δ_+)+f(δ_−)). The function f is concave, f(0) = 0, and f(δ) ≥ 0 for 0 ≤ δ ≤ 2−4η, in particular on [0,1]. If one of δ_± is at least δ_0, then f(δ_+)+f(δ_−) ≥ min_{[δ_0,1]}f = min(f(δ_0),f(1)). If both are smaller than δ_0, then f(δ_±) ≥ (δ_±/δ_0)f(δ_0) by concavity, and the sum is at least f(δ_0) by (2.2). ∎

## 3. The centroid

By the theorem of Minkowski and Radon, −(K−g)/d ⊂ K−g; so
(3.1)  ((d+1)g−x)/d ∈ K for every x ∈ K.
Let g ≠ 0, v = g/|g|, G = (d+1)|g|/(d−1), s = ⟨p,v⟩. We choose the sign of p such that s ≥ 0. Since |g| = (d−1)G/(d+1), Theorem 11 (a), (b) say that V(K) > 2G. If G ≤ 1 (or g = 0), this follows from Lemma 7. So let G > 1 and y = G−1 > 0. By Theorem `t:go` (c) of the sheet, |g| < √((d−1)/(d+1)), so
(3.2)  G² < (d+1)/(d−1), and therefore y < 1/(d−1).

**Lemma 9 (trapezoid).** Let a = 1−η and Σ = |ap−Gv|+|ap+Gv|. Then V(K) ≥ a(1+1/d)+((d−1)/(2d))Σ.

*Proof.* ±ap ∈ K, and by (3.1) z_± = ((d−1)Gv∓ap)/d ∈ K. The points ap, z_−, z_+, −ap are the vertices of a trapezoid (possibly degenerate), because z_−−z_+ = 2ap/d. The sides are 2a, 2a/d, |ap−z_−| = ((d−1)/d)|ap−Gv| and |ap+z_+| = ((d−1)/d)|ap+Gv|. V of the trapezoid is half of its perimeter. ∎

We note that
(3.3)  Σ² = 2(a²+G²)+2√((G²−a²)²+4a²G²(1−s²)).

**Lemma 10 (tilt).** Let s_* = (d+1−(d−1)G²)/(2G). Then ⟨p_j,v⟩ ≥ −s_* for all j, s_* ≤ 1−(d−1)y, and √(1−s) ≥ √((d−1)y)−√η.

*Proof.* By (3.1), z = ((d−1)Gv−p_j)/d ∈ K, so |z| ≤ 1, that is (d−1)²G²+1−2(d−1)G⟨p_j,v⟩ ≤ d². This is the first claim. Next, s_* = (2−2(d−1)y−(d−1)y²)/(2(1+y)); the numerator is at most 2−2(d−1)y, which is nonnegative by (3.2); so s_* ≤ 1−(d−1)y. Let λ_j' = λ_j(1−c_j) ≥ 0. Then Σλ_j' = 1 and Σλ_j'p_j = −Np = −(1−η)p. So Σλ_j'|p_j+p|² = 2−2(1−η) = 2η. By the first two claims |p_j+v|² = 2+2⟨p_j,v⟩ ≥ 2(d−1)y for all j. Minkowski's inequality in L²(λ') gives √(2(d−1)y) ≤ (Σλ_j'|p_j+v|²)^{1/2} ≤ √(2η)+|v−p| = √(2η)+√(2−2s). ∎

## 4. Proof of Theorem 11 (a)

Let d ≥ 20, G > 1, t = √((d−1)y). By (3.2), 0 < t < 1, and 2y = 2t²/(d−1) ≤ (2/19)t². We show V(K) > 2+2y. Let φ(η) = f(η/(1+η)), f as in Lemma 8.

*(i) η ≥ .12.* V(K) ≥ V(Q) > 2.112 > 2+2/19 > 2+2y.

*(ii) .055 ≤ η ≤ .12.* φ(η) = √ψ−η/(1+η)−η with ψ(η) = 2η(1−η)/(1+η)+η² = 4−2η−4/(1+η)+η². On (0,.12] we have ψ' > 0, ψ'' = 2−8/(1+η)³ < −3.6 and √ψ ≤ √ψ(.12) < .451; so (√ψ)'' ≤ ψ''/(2√ψ) < −3.9, while the second derivative of −η/(1+η)−η is 2/(1+η)³ < 2. So φ is concave on (0,.12]. φ(.055) > .2115 and φ(.12) > .223; so φ > .2115 on [.055,.12]. f(1) = √(1+(1−η)²)−1−η decreases in η and is > .2120 at η = .12. By Lemma 8 (ii), V(K) ≥ 2+½·.2115 > 2+2/19 > 2+2y.

*(iii) η < .055 and √η ≥ .234t².* φ is concave on (0,.055] and φ'(.055) > 0; so φ(η) ≤ φ(.055) < .212 < f(1) for these η, and Lemma 8 (ii) gives V(K) ≥ 2+½φ(η). The function φ(η)/√η = √(2(1−η)/(1+η)+η)−√η/(1+η)−√η decreases on (0,.055], and its value at .055 is > .902. So V(K) ≥ 2+.45√η ≥ 2+.1053t² > 2+(2/19)t² ≥ 2+2y.

*(iv) √η < .234t².* Then √η < .234t, and Lemma 10 gives √(1−s) ≥ t−√η > .766t; so √(1−s²) ≥ √(1−s) > .766t. Let a = 1−η; a > .945, and G < 1+1/19. By (3.3),
Σ² ≥ (a+G)²+4aG√(1−s²) ≥ (a+G)²+3.064aGt.
With a/G ≥ .897 we have aG/(a+G)² ≥ .249. So Σ ≥ (a+G)√(1+.76t) ≥ (a+G)(1+.326t); the last step holds for 0 ≤ t ≤ 1, because the square root is concave and √1.76 > 1.326. By Lemma 9
V(K)−2G ≥ a(1+1/d)+((d−1)/(2d))(a+G)(1+.326t)−2G = −(3/2+1/(2d))(G−a)+.326t·((d−1)/(2d))(a+G).
Here (d−1)/(2d) ≥ .475, a+G ≥ 1.945, 3/2+1/(2d) ≤ 1.525 and G−a = y+η < t²/19+.0548t⁴ ≤ .1075t². So V(K)−2G ≥ .30t−.17t² > 0. ∎

## 5. Proof of Theorem 11 (b)

Let d ≥ 4 and p, −p ∈ K, |p| = 1. We take p_1 = p, p_2 = −p, λ_1 = λ_2 = ½; so N = p⊗p, η = 0. As before let G > 1 and s = ⟨p,v⟩ ≥ 0. Lemma 10 for the contact point −p gives s ≤ s_*; so s_* ≥ 0. With X = G² and a = 1, (3.3) reads Σ² = 2(1+X)+2√((1+X)²−4Xs²); this decreases in s. So Σ² ≥ 2(1+X)+2Δ with
Δ² = (1+X)²−(d+1−(d−1)X)² = d(X−1)(d+2−(d−2)X).
By Lemma 9 it suffices to show Σ > (2d/(d−1))(2G−1−1/d) = 2+4dy/(d−1). With X = (1+y)² and after squaring this becomes Δ > y(6d+2)/(d−1)+y²(7d²+2d−1)/(d−1)², that is (square again and divide by y)
(5.1)  d(2+y)(4−(d−2)y(2+y)) > y·[(6d+2)/(d−1)+y(7d²+2d−1)/(d−1)²]².
The right side increases in y > 0. The derivative of the left side is d[4−(d−2)((2+y)²+2y(2+y))] ≤ d(4−4(d−2)) < 0. So it suffices to check (5.1) at an upper bound y_0 for y.

*d ≥ 5.* By (3.2) we can take y_0 = √((d+1)/(d−1))−1. There d+1−(d−1)X = 0, so Δ = 1+X, Σ = 2√(1+X), and (5.1) is equivalent to 1+1/d+((d−1)/d)√(1+X) > 2√X with X = (d+1)/(d−1), that is
1+1/d+√(2−2/d) > 2√((d+1)/(d−1)).
For d = 5: 1.2+√1.6 > 2.4649 and 2√1.5 < 2.4495. For d ≥ 6: √(1−τ) ≥ 1−τ/2−τ²/2 for 0 ≤ τ ≤ 1 gives, with τ = 1/d, the lower bound 1+√2+τ(1−(1+τ)/√2) > 2.414 for the left side; the right side is at most 2√1.4 < 2.367.
*d = 4.* By Theorem `t:anti` of the sheet, |g| < c_4 < .68965; so G < (5/3)·.68965 and y < y_0 := .1495. At y_0 the left side of (5.1) is > 28.8 and the right side is < 17. ∎

## 6. The constant is optimal

Let 0 < ε < 1 and K_ε = conv({±e_1}∪{(√(1−ε²),z): z ∈ R^{d−1}, |z| ≤ ε}). K_ε ⊂ B and ±e_1 ∈ K_ε; so o = 0, R = 1, diam K_ε = 2. For ε → 0, K_ε converges to the segment [−e_1,e_1], and w̄(K_ε) → 2γ_d. The substitution z → εz turns K_ε into bodies that converge to the cone with the apex −e_1 and the base {(1,z): |z| ≤ 1}. The distance from the centroid of this cone to the hyperplane {x_1 = −1} is 2d/(d+1). So ⟨g(K_ε),e_1⟩ → 2d/(d+1)−1 = (d−1)/(d+1), and |g(K_ε)−o|/w̄(K_ε) → (d−1)/(2(d+1)γ_d). ∎

## 7. Remarks

1. *Why needles.* For K with circumradius R the mean width is at least 2γ_dR, with equality only for segments. The bodies that are extremal for |g−o|/R (thin bodies around a plane figure) have |g−o| → c_dR, but their mean width is larger by a factor that is not compensated: for d = 3 the ratio |g−o|/w̄ is .4704/(2γ_3) for them and .5/(2γ_3) for needles.
2. *Dimensions 3 to 19.* A random optimization over polytopes with affine densities (d = 3, 4, 5) always ended at needles, with the values .5000, .6000, .6667 for |g−o|·2γ_d/w̄ (= (d−1)/(d+1)). So we conjecture Theorem 11 (a) for all d ≥ 3. In floating-point arithmetic the bounds of Lemmas 8, 9, 10 suffice for d ≥ 14, and for d ≥ 10 if |g−o| < c_dR is used instead of (3.2); this is not proved here. For every d for which |g−o| < c_dR is known, Lemma 7 gives |g−o| < (c_d/(2γ_d))w̄(K); this is not sharp.
3. *d = 2.* The constant is larger in the plane: for the convex hull of the segment [−1,1]×{0} and the arc of the unit circle of half-angle .73 about (0,1), |g−o|/w̄(K) = .3353/(2γ_2), and .3353 > 1/3.
4. *d = 3, (b).* Lemma 9 is not strong enough: at G = 4c_3/2 the bound is 2.340 < 2G = 2.388.

## 8. Match with the question

The sheet lists in item (2) of "What remains open": "The sharp bounds for the centroid and the circumcentre relative to the diameter, if d ≥ 3, and relative to the mean width." Theorem 11 settles the mean width for d ≥ 20 and, for bodies with two antipodal contact points, for d ≥ 4. The printed sources name the pair (centroid, circumcentre) with the diameter and the circumradius; "other notions of linear size" is their general phrase. *Open:* the mean width for 2 ≤ d ≤ 19 (general bodies), and the diameter.

## 9. Numerical checks (not used in the proof)

`code_A/check_mean_width.py`, output `check_mean_width_output.txt`: Lemma 8 for random contact sets in R³, Lemmas 9 and 10 for random bodies in R³ (also for bodies with G > 1), the one-variable inequalities of Section 4 and (5.1). The numerical constants of Sections 2, 4 and 5 are confirmed in ball arithmetic at the end of the program (last two lines of the output).

## 10. Literature and novelty

Known: V(K) ≥ 2R (the mean width of a body with circumradius R is at least that of a segment of length 2R); the inequality of Minkowski and Radon. We know no result on the distance between the centroid and the circumcentre relative to the mean width. Theorem 11 is new as far as we can tell.

## 11. Where an auditor should attack

1. Lemma 6: the integrals over the half-sphere; (2.1) needs only that x, x', y, y' ∈ L.
2. Lemma 8 (ii): (2.2), and that (1−η)p = Np ∈ Q. The direction of p in Lemma 8 is irrelevant; in Section 3 the sign of p is fixed by s ≥ 0.
3. Lemma 10: the weights λ_j' and Minkowski's inequality.
4. Section 4: the four cases cover all (η,t), 0 < t < 1; the numerical constants. (ii) and (iii) use .2115/2 > 2/19 and .45·.234 > 2/19, with small margins.
5. Section 5: the two squarings; for d = 4 Theorem `t:anti` is used.

## 12. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[centroid and circumcentre, mean width]\label{t:gom}
Let $K\subset\R^d$ be a convex body. If $d\ge20$, or if $d\ge4$ and $\diam K=2R$, then
\[
|g-o|<\frac{d-1}{2(d+1)\gamma_d}\,\overline w(K).
\]
The constant is sharp in both cases (thin cones that converge to a segment).
\end{theorem}
```
In "What remains open", item (2): "the sharp bounds for the centroid and the circumcentre relative to the diameter, if d ≥ 3, and relative to the mean width, if d < 20 (for d ≥ 3 we expect the constant of Theorem `t:gom`)".

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`, Part 5). No statement was changed. R1–R3 are from `audit_hostile_A_part5.md`.

* **Extension.** `../centroid-circumcentre-3/blind_reconstruction_A2.md` (Theorem A and Section 4) proves Theorem 11 (a) for every d ≥ 7. For 7 ≤ d ≤ 19 this is the only proof; it has been checked by one other person and is not counted as verified.
* **R1.** Header: part (b) for d = 4 is not entirely by hand; it uses Theorem 7 of `../centroid-circumcentre/constructor_A2.md`, whose proof contains a computation in interval arithmetic for 3 ≤ d < 100.
* **R2.** Section 7, item 2: the statement on d ≥ 14 (d ≥ 10) was not proved here; see the extension above.
* **R3 (credit), Section 10.** V(K) ≥ 2R, with equality only for segments: J. Linhart, Arch. Math. (Basel) 29 (1977), 558–560. A stability theorem with constants that depend on the dimension: K. J. Böröczky, D. Hug, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, Theorem 1.4.
* **References to the sheet** (added 11:51 PT). The sheet N121 was rewritten on 22 December 2026, 11:50 PT, and its labels changed. The two theorems of the old sheet that the proof uses are: "Theorem `t:go` (c)" (Section 3), |g−o| < √((d−1)/(d+1))R, which is Theorem 4 of `../centroid-circumcentre/constructor_A.md`; and "Theorem `t:anti`" (Section 5, d = 4), |g−o| < c_dR if diam K = 2R, which is Theorem 7 of `../centroid-circumcentre/constructor_A2.md`. Both are verified, with complete proofs there.
* **Note (12:32 PT).** The inequality of Theorem 11 (a) is now verified for every d ≥ 4: `AUDIT.md`, Part 6 (`IDEA_mean_width.md`). So the remark "not counted as verified" above and the open cases in Sections 7, 8 and 12 are out of date, except d = 2 and d = 3.
