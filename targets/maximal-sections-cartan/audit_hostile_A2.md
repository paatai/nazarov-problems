Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A2.md` (uniqueness near the ball in the Hausdorff metric)

Object: `targets/maximal-sections-cartan/constructor_A2.md`, md5 0e0177aacc8d85c78c97429bca66650f, Theorem 5, Corollary 6, Lemmas 7–10. It uses `constructor_A.md`, md5 832951492ca7398cd0c36d4324e37073, which is audited in `audit_hostile_A.md`. Tuesday 22 December 2026, from 12:22 PT (end: last line).
I read the text line by line and re-derived every step by hand. Programs: `code_audit_A/`, my own, evidence only. No `blind_*` file belonging to this report was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 5 (invariant bodies with (1−ε)B ⊂ K ⊂ (1+ε)B, P_K and M_K constant, are balls; no smoothness; m = 1, 2, 4, 8) | **VALID** |
| Corollary 6 (the same for all groups with an orbit of codimension ≤ 1) | **VALID** |
| Lemma 7, Lemma 8, Lemma 9 and its corollary | **VALID** |
| Lemma 10 (m = 4, 8) | **VALID WITH FIX** G1 (the cited estimate is not quite the one that is used; a proof of the right one is given below) |
| Section 9 (text for the sheet) | replaced by Section 8 below |

Theorem 5 contains Theorem 3 of `constructor_A.md`, and Corollary 6 contains Corollary 4. The independent parts are the proofs of Lemmas 7 and 9.

## 2. Lemma 7 (mean values)

- The radial projection ∂K → S^n is bi-Lipschitz with the Jacobian cos α/|x|^n; the boundary has a normal almost everywhere, and there |∇ρ| = ρ tan α (Rademacher's theorem and the area formula). Correct for every convex body with 0 in the interior.
- P_K ≡ κ_n gives ℋ^n(∂K) = |S^n| by Cauchy's formula. Hence ∫(P_K−A_K)dσ = (κ_n/|S^n|)∫(1−cos α)dℋ^n: the mean value is an integral of a nonnegative function that needs no curvature. Correct.
- (2.3): |x|^{n−2} sin²α/cos α = |x|^{n−2}(1+1/cos α)(1−cos α), and cos α ≥ (1−ε)/(1+ε). Correct; the direction of the inequality is the one that is needed.
- Checked numerically for bodies with radius of curvature between 0.07 and 1.92, all m: both formulas in 8 digits.

## 3. Lemma 8 (the relation of Theorem 2 without smoothness)

- *Passage to the limit.* The regularization over SO(d) with a class function as kernel keeps the invariance. S_{K_i} → S_K weakly and f_1 is continuous; 1_{K_i} → 1_K almost everywhere and Δf_1 ∈ L¹_loc. So ∫f_1dS_K = ∫_KΔf_1dx **for every invariant convex body**. Correct. Checked for hulls of a single orbit, which have edges along orbits and flat pieces: 9 digits, all m.
- *What regularity is really proved.* P_K constant gives S_K(E)+S_K(−E) = c ℋ^n(E), so S_K has a bounded density. ρ_K is Lipschitz, as for every convex body, hence A_K ∈ H^{1+3m/2}_inv. Nothing else is proved and nothing else is used: K may have edges, and its radii of curvature may vanish on sets of positive measure.
- *Formulas (1.1).* The exponent t = 1+3m/2 satisfies t > m+½; near s = 0 this gives C^m, and C^{1,α} for m = 1, and H^{5/2}(S⁴) ⊂ C⁰. Correct (this also settles F1 of the first audit).
- N = c_1−A_K ≥ 0 vanishes at s = 0 because A(u,·) is even there. Correct.

## 4. Lemma 9 (one-sided bound for the second derivative)

This is the heart of the proof. For general convex bodies near the ball the statement is false (replace a zone |⟨x,u⟩| ≤ t_0 by a cylinder); the symmetry is essential.
- *(3.1).* X″⟨ω,N⟩ = −Q^{−1}(γ′,γ′); all other terms are o(1) because X′ = −⟨u,N⟩/⟨ω,N⟩ = o(1). Correct.
- *(3.2).* Away from the focal sets Q has the eigenvalue r_0 in the direction ν(N) and 1+o_κ(1) otherwise, because h′ = o(1). Correct.
- *(3.3).* The angle of the position is θ̂+arctan(h′/h), so 1/r_0 is, up to the factor 1+o(1), the derivative 1+ζ′ of the inverse map, with |ζ| = o(1) and 1+ζ′ > 0. Correct. So 1/r_0 may be large or small, but its mean over position intervals is nearly 1.
- *Integration by parts.* ∇^Cθ = ν−⟨ν,u⟩u has the square length 1−a. ω ↦ X_ω(t) is the radial function of a convex body near the ball, so its gradient is o(1). div V is bounded by C_κ uniformly in u. The sign 1+ζ′ > 0 is used to replace b by its upper bound. Correct.
- *Exceptional sets.* {|F| = 1} is null in C_u, because F is odd on C_u and so not a nonzero constant. ν(ω) = ±u forces ω into a flat through u; these ω form a set of dimension ≤ m < 3m = dim C_u, also for focal u. *Uniformity in u:* given τ, first choose κ_1 with |{θ ∉ (κ_1,π/3−κ_1)}| < τ for all u; the sets {θ ∈ [κ_1,π/3−κ_1], a ≥ 1−2κ} are closed and decrease as κ → 0, so Dini's theorem applies to both families. Correct.
- *Order of the choices:* κ, then ε and t_0. Correct. *Smooth case suffices:* A_{K_i}(u,t) → A_K(u,t) for |t| ≤ t_0, and concavity passes to the limit.
- *Corollary.* For almost every u, ρ is differentiable at almost every ω ∈ C_u, so A(u,·) is differentiable at t = 0 with the derivative ϰβ(u) (dominated convergence; X_ω is uniformly Lipschitz in t). Correct.
- *Test in the least averaged case m = 1* (the text tests m = 2 only): r_0 oscillates between 0.05 and 1.95, |h_K−1| ≤ 0.027, 0.0066, 0.0017, 0.0005; the smallest value of −A_tt(u,0)/ϰ over six directions, a focal one included, is 0.876, 0.979, 0.995, 0.984.

## 5. Lemma 10 (m = 4, 8)

- 1_K−1_B is o(1) in L² and bounded in BV ∩ L^∞, so it is o(1) in H^τ, τ < ½. Correct.
- **G1.** Theorem II.5.1 of [Nat86] bounds the norm of the Radon transform on S^n×ℝ *with derivatives in the offset variable t only*. Lemma 10 needs derivatives in u, too. The stronger estimate is true: with A_f(u,t) = ∫f(x)δ(t−⟨x,u⟩)dx for u ∈ ℝ^d∖0 one has ∂_{u_j}A_f = −∂_tA_{x_jf}. So for integers r ≥ 0 the full H^r norm of A_f is at most C Σ_{|J|≤r} of the norms of A_{x^Jf} with r derivatives in t, hence at most C‖f‖_{H^{r−n/2}} for f supported in a fixed ball. Interpolation between integers gives all real r ≥ 0. Add this remark or a reference for the version with angular derivatives.
- Embedding in the two variables (s,t): C^{m+1} needs τ+n/2 > m+2; for m = 4: τ+6.5 > 6, for m = 8: τ+12.5 > 10. Correct. (For m = 2 it would fail by an arbitrarily small amount; the text treats m = 2 separately.)
- a_t(s,0) = ϰβ(s) holds for almost all s, hence for all |s| < ½ by continuity. The orders C^m for t(s) and C^{m−2} for η and e are right. β²e = s²b²e with b = β/s; its Taylor polynomial of order m at 0 exists and needs only b²e ∈ C^{m−2}; N ∈ C^m by Lemma 8, so this polynomial gives the derivatives of N. Correct.

## 6. Theorem 5 and Corollary 6

- *Lower bound.* c_2−c_1 = ∫(P_K−A_K)−∫(M_K−A_K) ≥ (ϰ/2)(1−o(1))I. The errors are o(1)∫|∇Φ|², and I ≥ c∫|∇Φ|² since c_j ≥ (1−1/(n(m+1)))·9j(j+m)/n. Correct. This replaces the pointwise estimate of the first report.
- *Upper bound.* m = 1: N ≥ 0, the bound for almost every s, and Fatou's lemma for partial sums. m = 2: N″(0) = lim 2N/s². m = 4, 8: Lemma 10. For Φ ∈ H¹ only, the quantities β^{(i)}(0), i ≤ m−1, are still continuous, because j^{i−3m/2} is square summable. Correct.
- *Conclusion.* (1−o(1))I ≤ (Θ_m+o(1))I. Correct.
- *Corollary 6.* As in Section 7 of the first audit.

## 7. The points of attack named in the task

1. *Regularity of K:* Section 3; no regularity theorem is claimed or needed. 2. *Almost everywhere statements:* they occur in (2.2), in A_t(u,0) = ϰβ(u) and in the bound for N; they are used under integrals, or extended by continuity near s = 0 (m ≥ 2). 3. *Passage to the limit in Theorem 2:* Section 3. 4. *Convergence of the maximal section functions:* it is **not used**. M_K enters only through N = c_1−A_K and through the maximum of A(u,·) for K itself; for the approximating bodies only A_{K_i}(u,t) → A_K(u,t) is needed.

*Literature.* As in the first audit; no source for rough bodies with symmetry was found. New as far as I can tell.

## 8. Accepted wording for the sheet N110 (Part B), for both reports

It compiles in a copy of the sheet.

```latex
\item[(v)] \emph{Symmetry groups of cohomogeneity one.} Let $\Gamma\subset O(d)$, $d\ge3$, be a closed group that has an orbit of codimension at most one in $S^{d-1}$, and let $K\subset\R^d$ be a $\Gamma$-invariant convex body with
$M_K\equiv c_1$ and $P_K\equiv c_2$. If $d\notin\{5,8,14,26\}$, then $K$ is a ball. If $d\in\{5,8,14,26\}$, then $K$ is a ball provided that $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, where $B$ is the unit ball with
centre $0$, and $\varepsilon>0$ depends neither on $\Gamma$ nor on $K$. No smoothness of $K$ is assumed.

If $\Gamma$ is not transitive on the sphere, there are three cases, by the theorems of M\"unzner \cite{Mun80} and Cartan \cite{Car39} on isoparametric hypersurfaces: $K$ is centrally symmetric, and Aleksandrov's projection theorem applies; or $K$ is a body of
revolution, see (i); or, up to an isometry, $K$ is invariant under $SO(3)$, $SU(3)$, $Sp(3)$ or $F_4$, acting on the traceless Hermitian $3\times3$ matrices over $\R$, $\C$, the quaternions or the octonions ($d=3m+2$, $m=1,2,4,8$). Only in the third case
closeness to the ball is needed; such a body need not have a mirror hyperplane or a centre of symmetry. For this class also the equation of second order has only the trivial solution: if $\varphi$ is an odd invariant function of class $C^{1,1}$ on $S^{d-1}$ and the variance of $\partial_u\varphi$ on
$S^{d-1}\cap u^\perp$ is the same for all $u$, then $\varphi=0$.

\emph{Idea of the proof in the third case.} Let $f(x)=\lambda_{\max}(x)-\lambda_{\min}(x)$. This function is linear on each Weyl chamber, and a boundary point of an invariant convex body and its outer normal lie in the same chamber. So the divergence theorem gives
$\int f\,dS_K=\int_K\Delta f\,dx$, where $S_K$ is the surface area measure. This is a linear relation between $P_K$ and the central sections $A_K$. If $P_K$ and $M_K$ are constant, it expresses $c_2-c_1$ by the behaviour of $M_K-A_K$ in the variable
$s=\sqrt6\operatorname{tr}u^3\in[-1,1]$: for $d=5$ it says $c_2-c_1=\int_0^1(M_K-A_K)\,s^{-2}\,ds$, for $d=8$ it says that $c_2-c_1$ is the second derivative of $M_K-A_K$ at $s=0$, and for $d=14,26$ derivatives of higher order occur, too. On the other hand, $c_2-c_1$ is the mean value of
$P_K-M_K$. Near the ball both expressions are compared with one quadratic form $I\ge0$ in the gradient of the radial function, which vanishes only for balls. The mean value is at least $(1-o(1))I$, and by an estimate in spherical harmonics the first expression is at most
$(\Theta+o(1))I$, with $\Theta=0.71$ for $d=5$ and $\Theta<\frac12$ for $d=8,14,26$. Hence $I=0$. For bodies without smoothness this uses an exact formula for the mean value of $P_K-A_K$, and a one-sided bound for the second derivative of
$t\mapsto\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$, which holds because of the symmetry.

Invariant bodies in dimensions $5,8,14,26$ that are far from the ball are not excluded.
```

*Head line of the sheet, item (2):* add "Near the ball there is also no counterexample whose symmetry group has an orbit of codimension at most one in the sphere."
*What remains open:* replace "also near the ball for general smooth bodies" by "also near the ball, except for bodies with a symmetry group as in (v)"; add "bodies with the symmetry of (v), third case, that are far from the ball".
*Credits:* "The statements in (v) are new as far as we can tell (searches of 22 December 2026); the geometry of the orbits is due to Cartan and M\"unzner."
*Bibliography:* [Car39] É. Cartan, *Sur des familles remarquables d'hypersurfaces isoparamétriques dans les espaces sphériques*, Math. Z. 45 (1939), 335–367, DOI 10.1007/BF01580289. [Mun80] H. F. Münzner, *Isoparametrische Hyperflächen in Sphären*, I, Math. Ann. 251 (1980), 57–71, DOI 10.1007/BF01420281; II, Math. Ann. 256 (1981), 215–232, DOI 10.1007/BF01450799.
*Status of N110:* unchanged (partial; the question stays open).

## 9. Required fixes

- **G1:** Lemma 10, Section 5 above. No other fix is needed. For the sheet use Section 8.

This version @@TIME@@ PT, 22 December 2026.
