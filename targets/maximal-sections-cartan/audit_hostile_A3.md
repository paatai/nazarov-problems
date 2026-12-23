Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A3.md` (SU(3)-invariant bodies in ℝ⁸, no closeness to the ball)

Object: `targets/maximal-sections-cartan/constructor_A3.md`, md5 78b3e41c85d063d587dee40191745677, Theorems 11 and 12, Corollary 13. Tuesday 22 December 2026, from 12:33 PT (end: last line).
I read the text line by line and re-derived every formula by hand. Programs: `code_audit_A/r8_check.py`, `r8_hull.py`, my own. No `blind_*` file belonging to this report was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 12 (all invariant convex bodies: (P_K−A_K)″ = 9(P_K−A_K) at q; a_{tε}²/|a_tt| ≤ 4(P_K−A_K)(q)) | **VALID** |
| Theorem 11 (P_K and M_K constant near {det u = 0} ⟹ ball) | **VALID**; it is enough that P_K−M_K is constant there (Section 5) |
| Corollary 13 (dimension 8 is not exceptional) | **VALID** |
| Lemmas 14, 15, Propositions 16–18 | **VALID** |

No fix is required. The proof is elementary and complete; it uses neither of the first two reports, except for Corollary 13.

## 2. The formulas

- *Coordinates.* λ_1−λ_2 = (ξ−√3η)/√2, λ_2−λ_3 = (ξ+√3η)/√2, λ_1−λ_3 = √2ξ; so π = ξ(ξ²−3η²) = r³cos 3y. The images of u_ε under W have the angles kπ/3+(−1)^kε with the signs (−1)^k. Correct.
- *(2.1).* The constant: Σ sgn(w)⟨q,wq⟩³/6 = (2−½)/6 = ¼, so the factor is 4. Correct. The transition from exponentials to χ = |·| and χ = δ_t is by Fourier transform in λ; terms of degree ≤ 2 in ψ cancel. Correct.
- *Lemma 14.* The six terms: +cos⁴(y∓ε), −cos⁴(y−π/3±ε), −cos⁴(y+π/3∓ε). I get the bracket −3+8cos 2y cos 2ε+2cos 4y cos 4ε, the factor (2c−1)(2c+5) with c = cos 2y at ε = 0, f_* = (7ξ²+3η²)/(24ξ), and the second derivative 9f_*−(8/3)ξ. *Bound:* the second derivative of ε ↦ |⟨v,u_ε⟩| plus the function itself is 2⟨v,u_ε′⟩²δ_0(⟨v,u_ε⟩) ≥ 0, and p(x,u) is bounded because the antisymmetric sum vanishes on the walls to first order, like π. *Walls:* the limit is right; the second derivative at 0 is √3/6 for y = π/6, r = 1, and 9f_*−(8/3)ξ = √3/6, too. Correct.
- *Lemma 15.* q is the sum of the two inner normals (angles ±π/3) up to a factor, so x−τq ∈ conv(Wx) as long as it is in the closed chamber. Normals at points of the open chamber are in the closed chamber; hence |ξ′| ≤ 1/√3, no vertical segments, end points on the walls. Correct.
- *Proposition 16.* Each half of K gives ∫±⟨N,q⟩ = A_K(q). f_*(N)−⟨N,∇f_*(x)⟩ = (N_ξ/8)(N_η/N_ξ−η/ξ)²; π = ξz; ξξ′+η = z′/2+4η. Correct.
- *Proposition 18.* For x in the open chamber exactly the images with k = 0, 1, 5 have a positive product with x (signs +, −, −); their ε-derivatives are the unit vectors at the angles π/2, −π/6, −5π/6. a_t(0,0) = 0 by cos(y−π/3)+cos(y+π/3) = cos y; a_{tε} by cos(y−π/6)−cos(y+π/6) = sin y. Inner integral of π: z²/4. Correct.
- *(5.1).* ∫z²z′dη = 0, Cauchy–Schwarz. Correct. Equality only if ξξ′+η is constant.

## 3. The points of attack named in the task

1. **The identity for bodies without smoothness (Proposition 17).** For P_K: difference quotients of f^{(ε)} are bounded uniformly on |N| = 1 and converge for every N, walls included; the surface area of ∂K is finite; dominated convergence. This also covers bodies whose normals sit on the walls for sets of positive area. For A_K: the difference quotients of e^{(ε)}(x) are at most C|x|²/π(x), integrable against π². The term ∫_KΔf_1 = ∫_{∂K}f_1(N): the singular set has codimension 3.
 *An elementary proof of the same step (mine), without the divergence theorem in ℝ⁸.* From (2.1), a(ε,0) = (C_W/cos 3ε)∫_{L∩D^+}π r²(2cos 2y cos 2ε−1), so A_K″(q) = 9A_K(q)−8C_W∫_{L∩D^+}π(ξ²−η²)dξdη. As ∂_ξ(π²) = 6π(ξ²−η²) and π = 0 on the walls, ∫_{L∩D^+}6π(ξ²−η²) = ∫π(ξ(η),η)²dη, which is C_W^{−1}∫_{∂K}f_1(N)dℋ⁷. No regularity of K is used.
2. **Second derivative at one point from constancy near {det u = 0} only.** The curve u_ε, |ε| small, lies in this neighbourhood, so P_K(u_ε) = c_2 and M_K(u_ε) = c_1. a is C² near (0,0) because (·)_+² is C^{1,1} and the set {⟨x,wu_ε⟩ = t} is null in the plane; so A_K(u_ε) = a(ε,0) is C², and the Taylor argument is an identity of second-order coefficients. Correct.
3. **A_K = M_K at q.** −q ∈ Gq (k = 3), so a(0,·) is even; a(0,·)^{1/7} is concave on its support, and a_tt(0,0) = −C_W∫z² < 0. So t = 0 is the only maximum point, and the maximum points for ε → 0 converge to it. Correct.
4. **"Ball" from one point.** (P_K−A_K)(q) = 0 gives ξξ′+η = 0 for almost every η ∈ (η_−,η_+), because z > 0 there. ξ is Lipschitz, so ξ²+η² is constant on the whole arc, and the arc determines K. Correct. (One orbit of directions suffices because the integral in (3.1) runs over the complete arc.)

## 4. Tests

- *Exact, in ℚ(√3), no smoothness:* hulls of one orbit for v = q, q+⅓q′, 2q−(3/5)q′: (P_K−A_K)″−9(P_K−A_K) = 0 and P_K−A_K minus the right side of (3.1) = 0 identically; the quotient in Theorem 12 is 0, 2.92, 2.69 (≤ 4).
- *Direct geometry in ℝ⁸* (projections from fibre maxima, sections by root finding, no Harish-Chandra formula), five bodies h_K = polynomial in F: (P_K−A_K)(q) agrees with (3.1) in 4 to 7 digits, a_tt and a_{tε} with (4.1) up to the error of the difference quotients (0.1 to 1 per cent); (P_K−A_K)″/(P_K−A_K) between 8.89 and 8.96 with step 0.04; the quotient at most 3.85.

## 5. A stronger statement (mine; the proof is three lines)

**For every SU(3)-invariant convex body K ⊂ ℝ⁸ the function ε ↦ (P_K−M_K)(u_ε) has a second derivative at 0 in the sense of Taylor, and**
**(P_K−M_K)″(q) ≥ 5 (P_K−M_K)(q) ≥ 0, with (P_K−M_K)(q) = 0 only for balls.**
*Proof.* M_K(u_ε)−A_K(u_ε) = max_t[a(ε,t)−a(ε,0)] = ½(a_{tε}²/|a_tt|)ε²+o(ε²) for every invariant K; the constancy of M_K is not needed for this. As M_K(q) = A_K(q), Theorem 12 gives (P_K−M_K)″(q) = 9(P_K−A_K)(q)−a_{tε}²/|a_tt| ≥ 5(P_K−A_K)(q) = 5(P_K−M_K)(q). ∎
So if K is not a ball, P_K−M_K has a strict local minimum at q along the curve u_ε, and it is not constant in any neighbourhood of {det u = 0}. In particular Theorem 11 holds if only P_K−M_K is constant there. Numerically the quotient (P_K−M_K)″/(P_K−M_K) is 5.1 to 7.9 for the five bodies of Section 4.
*Remark on the first report:* in Theorem 3 of `constructor_A.md`, too, it is enough that P_K−M_K = c is constant: part (a) uses only P_K(u)−M_K(u) = c, and part (b) only ℓ_m(P_K−A_K) = 0 and P_K−A_K = c+N. (The blind reader of the first report noted this independently, according to the task.) For Theorem 5 of the second report the constancy of P_K is used in Lemma 8.

## 6. Literature and novelty

Web search on 22 December 2026 (unitarily invariant convex bodies, sections, Harish-Chandra–Itzykson–Zuber formula), and the searches of the first audit: nothing on this question. The formula of Harish-Chandra is standard. New as far as I can tell. That P_K−A_K satisfies a local linear relation at {det u = 0} is Theorem 2 of the first report for m = 2; here it is proved for all bodies.

## 7. Accepted wording for the sheet N110

With all three reports the text (v) of `audit_hostile_A2.md`, Section 8, changes: the exceptional dimensions are 5, 14, 26. In the first paragraph of (v) replace {5,8,14,26} by {5,14,26} (twice); replace "Only in the third case closeness to the ball is needed" by "Closeness to the ball is needed only in the third case, and not for d = 8, see (vi)"; and end with "Invariant bodies in dimensions 5, 14, 26 that are far from the ball are not excluded." New item:

```latex
\item[(vi)] \emph{A class without mirror hyperplanes in which the answer is positive for all bodies.} Let $SU(3)$ act by conjugation on the space $\R^8$ of traceless Hermitian $3\times3$ matrices with the norm $(\operatorname{tr}x^2)^{1/2}$, and let $K\subset\R^8$ be an
$SU(3)$-invariant convex body. If $P_K-M_K$ is constant in a neighbourhood of $\{u\in S^7:\det u=0\}$, then $K$ is a ball. In particular, no body of this class is a counterexample; no smoothness and no closeness to a ball is assumed.

\emph{Proof in brief.} Let $q=\operatorname{diag}(1,0,-1)/\sqrt2$, $q'=\operatorname{diag}(-1,2,-1)/\sqrt6$, $u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$, and let ${}''$ be the second derivative in $\varepsilon$ at $\varepsilon=0$. Since $-q$ is conjugate to $q$, the
largest section orthogonal to $q$ passes through the centre: $M_K(q)=A_K(q)$. In the Weyl chamber $\{\xi\ge\sqrt3|\eta|\}$ of the plane $\{\xi q+\eta q'\}$ the boundary of $K$ is a graph $\xi=\xi(\eta)$ over an interval; put $z=\xi^2-3\eta^2$, which vanishes at its end points.
By Weyl's integration formula and Harish-Chandra's formula there is an absolute constant $C>0$ such that
\[
(P_K-A_K)(q)=\frac C{16}\int z^2\bigl(\tfrac12z'+4\eta\bigr)^2d\eta,\qquad(P_K-A_K)''=9\,(P_K-A_K)(q),
\]
and for $a(\varepsilon,t)=\mathrm{vol}_7(K\cap(u_\varepsilon^\perp+tu_\varepsilon))$ one finds $a_t=0$, $a_{tt}=-C\int z^2d\eta$, $a_{t\varepsilon}=-2C\int z^2\eta\,d\eta$ at $(0,0)$. Hence $(M_K-A_K)''=a_{t\varepsilon}^2/|a_{tt}|=4C(\int z^2\eta\,d\eta)^2/\int z^2d\eta$. As
$\int z^2z'd\eta=0$, the Cauchy--Schwarz inequality gives $(M_K-A_K)''\le4(P_K-A_K)(q)$. So $(P_K-M_K)''\ge5(P_K-M_K)(q)\ge0$. If $P_K-M_K$ is constant near $q$, then $(P_K-A_K)(q)=0$, so $\frac12z'+4\eta=\xi\xi'+\eta=0$ and $\xi^2+\eta^2$ is constant: $K$ is a ball. $\square$
```

*Head line:* "(2) … no body in ℝ⁸ with the symmetry of the group SU(3) acting on traceless Hermitian matrices …". *Bibliography:* [HC57] Harish-Chandra, *Differential operators on a semisimple Lie algebra*, Amer. J. Math. 79 (1957), 87–120. *Status:* unchanged (partial).

## 8. Required fixes

None. Recommended: state Theorem 11 with "P_K−M_K constant" (Section 5).

This version 12:41 PT, 22 December 2026.
