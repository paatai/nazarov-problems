Curated by Paata Ivanisvili

# Deep check of a claimed earlier solution of N123 — reader A

Tuesday 22 December 2026, first version 16:41 PT, final version 16:42 PT.
**Text:** A. Vázquez, `PLANAR-ALL.md`, 164 lines, md5 78077818b086d21a6eb189a1ed8d1b08 (commit 0d535c921, pushed 14 December 2026, 04:15 PT). The first version (commit af7a17066, pushed 04:03 PT, md5 c3e193bc1d92247c10eeba5720729824) differs only in line 11, a paragraph on the literature. Theorem and proof are identical.
**Independence:** I had no part in the project's own proof of N123. On 22 December, 02:30 PT, I read the head lines and the question of the sheet during a literature screening; I have not seen any step of the project's proof and no other report on this text.

## 1. Verdict

**VALID.** The proof is complete and correct for every centrally symmetric convex body in the plane and every δ ∈ (0,|K|/2). No step needs a repair; Section 4 writes out three small points that the text leaves to the reader. The proof uses no computation and no cited theorem (the regularity quoted from Werner and Ye is proved in the text).

| Part of the text | Verdict | Own derivation |
|---|---|---|
| §1: reduction to K_δ = cK, 0 < c < 1; converse | correct | A1 |
| §2: formula (2), convexity of the threshold function, strict convexity, C¹, midpoint cz for every supporting line | correct, complete | 3.1 |
| §3: λ_k, common derivative, interior contact in all three cases, (3) | correct, complete | 3.2 |
| §4: equal caps, (4), (5), (6), end points on ∂K | correct, complete | 3.3 |
| §5: (7), (8), r′ and α constant on J, (9), length inequality, conclusion | correct, complete | 3.4 |

## 2. Notation

P = π/2. After the last shear and scaling, K has over x the vertical fibre [m(x)−F(x), m(x)+F(x)], |x| ≤ R; m is odd, F even and strictly concave. Z = {x ∈ (0,R): m(x) = 0} (contacts). D = {|y| ≤ F(x)}.

## 3. Own derivation of the steps

**3.1 (§2).** Let A(a,t) be the area of K ∩ {Y+aX ≥ t}. Then ∂_aA = ∫X dX over the projection [X₋,X₊] of the chord and ∂_tA = −(X₊−X₋), both continuous. So the threshold g(a) is C¹ and g′ = (X₋+X₊)/2. Shear so that a = 0; let [L(y),R(y)] be the horizontal chords, w = R−L (even, concave), t = g(0) > 0. For small a > 0 the left end of the new chord has the height t+aw/2+o(a), the right end t−aw/2+o(a). So g′ has the right derivative
(w/4)(L′₊(t)−R′₋(t)) ≥ −(w/4)w′₋(t) ≥ 0, because L is convex and w is even and concave.
g′ is continuous, so this gives monotonicity: for ε > 0 the function g′+εa has a positive right derivative everywhere and cannot attain its maximum over [α,β] before β; let ε → 0. Hence the threshold function G is convex on every line of functionals that avoids 0, and on lines through 0 because G(sℓ) = |s|G(ℓ). So G is convex and G = h_{K_δ}: every cut is active.
G is C¹ off 0, so K_δ and K are strictly convex; so w is not affine on any interval and w′₋(t) < 0; so the right derivative of g′ is positive and g is not affine on any interval; so K_δ has no corner, and ∂K is C¹. Finally G = c h_K, so g′(a) is c times the X-coordinate of the supporting point z, and the chord at the level G has the midpoint cz. This holds in all coordinates, so for every supporting line.

**3.2 (§3).** In the frame (X+tY, Y) the upper and lower graphs are C¹ in (x,t) for |x| < R_t (no vertical tangent there), and R_t = h_K(1,t) is C¹. So q_t(ξR_t), q_t = m_t(x)/x, is C¹ on [1/k,1−1/k] × compact, and λ_k is locally Lipschitz. For almost every t all λ_k are differentiable; fix one. If x₁, x₂ ∈ (0,R) are maximizers of q_t, then for large k we have λ_k(t) = λ(t) and q_s(x_i) ≤ λ_k(s) for s near t, with equality at s = t. So ∂_t q_t(x₁) = λ_k′(t) = ∂_t q_t(x₂).
The shear moves a graph U with the speed −UU′ at fixed x. With U = m ± F: ∂_t m = −(mm′+FF′), and at an interior maximizer (m = λx, m′ = λ) ∂_t q_t = −λ²−FF′/x. So FF′/x has the same value at all interior maximizers, that is, at all contacts after y ↦ y−λx.
*A contact exists.* Maximum at 0: then m′(0) = 0 = F′(0), the supporting line at (0,F(0)) is horizontal, and the chord at the height η = cF(0) > 0 has the ends (±x,η). Here x < R, because the fibres over ±R are points of opposite heights. η is an end of the fibres over x and −x: η = m(x)±F(x) and η = −m(x)±F(x). Equal signs give m(x) = 0; opposite signs give 2η = 0, impossible. Maximum at R: m(R) = 0, and the vertical chord at cR has the midpoint (cR,0), so m(cR) = 0. These contacts are interior maximizers too, so the common value applies to them.
F′ < 0 on (0,R), so the common value of −FF′/x is some k₀ > 0, and x ↦ √k₀·x makes it 1: FF′ = −x and m′ = 0 on Z.

**3.3 (§4).** Let x₀ ∈ Z, a = −F′(x₀) > 0, H = F(x₀)+ax₀, T = cH. The mirror image K* (y ↦ −y) satisfies K*_δ = cK*. K and K* have the common point (x₀,F(x₀)) and there the common supporting line ax+y = H. So by 3.1, applied to both, the caps ax+y ≥ T of K and of K* have the area δ.
Compare fibres. For x > 0 put s = −m(x) ≥ 0. The centre moves from −s to s, and the length above p = T−ax grows by D_x(p) = |[−s,s] ∩ [p−F,p+F]|. Over −x the centre moves from s to −s, and the length above T+ax drops by D_x(T+ax). So ∫₀^R (D_x(T−ax)−D_x(T+ax))dx = 0. D_x is even and nonincreasing in |p|, and |T−ax| < T+ax. So the continuous integrand is ≥ 0, hence 0 for every x. For s > 0, D_x is constant for |p| ≤ |F−s|, strictly decreasing up to F+s, and 0 beyond. This is (4).
*(5).* Let x ∈ Ω, s > 0. As |T−ax| < F, the second alternative of (4) holds, and with F < T+ax it gives s ≥ F+T+ax. So the upper graph u = F+m is negative at x. u is concave and positive at 0 and at x₀, so x > x₀. The concave function φ(ξ) = F(ξ)−|T−aξ| is positive at x, and at x₀: T−ax₀ < H−ax₀ = F(x₀) and ax₀−T < ax−T < F(x) ≤ F(x₀). So φ > 0 on [x₀,x]. u changes its sign in (x₀,x), so there is ξ with s(ξ) = F(ξ) > 0. At ξ, (4) says |T−aξ| ≥ 2F(ξ) or T+aξ ≤ 0. Both are false. So m = 0 on Ω.
*(6).* {φ > 0} = (x₋,x₊) is the projection of the open chord of D. It contains cx₀ (φ(cx₀) = F(cx₀)−cF(x₀) > 0), so x₊ > 0. For 0 < x < R the condition F(x) < T+ax is φ(−x) < 0, that is, −x < x₋. So Ω = (|x₋|,x₊). If x₋ < 0, then φ(|x₋|) > F(x₋)−(T+a|x₋|) = φ(x₋) = 0, so |x₋| < x₊; if x₋ ≥ 0 this is clear. By continuity and oddness m(x₋) = m(x₊) = 0. So the ends of the chord of D are on ∂K, and as the line meets the interior of K, they are the ends of the chord of K. Its midpoint is cz.

**3.4 (§5).** E ⊂ (0,P) is the set of polar angles of the contacts. At a contact z = r(cos θ, sin θ) the tangent has the slope −x/F, so it is orthogonal to z. The cut chord is orthogonal to z with the midpoint cz, so its ends have the same radius r′ and the angles θ±α, cos α = cr/r′ ∈ (0,1). As cos²(θ−α)−cos²(θ+α) = sin 2θ sin 2α > 0, the end θ−α has the larger |abscissa|. Folding into the first quadrant gives the angles |θ−α| and P−|P−θ−α|, and 3.3 says that the whole interval I_θ = (|θ−α|, P−|P−θ−α|) lies in E. (It is not empty for 0 < θ, α < P, also if θ < α or θ+α > P.)
Let J = (a,b) be a longest component of int E. On J, F²+x² is constant, so r is constant. The radius of D is constant on I_θ for the same reason and equals r′ at its ends. The ends of I_θ depend continuously on θ, so I_θ and I_θ′ overlap for θ′ near θ, and r′ is locally constant on J, hence constant. So α is constant on J.
∪_{θ∈J} I_θ is the interval with the ends dist(α,J) and P−dist(P−α,J). With d = min(α,P−α) and ψ(t) = (t−d)₊+(t−P+d)₊ the two distances add up to ψ(a)+ψ(P−b). For 0 < t < P: ψ(t) is 0, t−d, t−P+d or 2t−P, always < t; ψ(0) = 0. So the union is longer than J unless a = 0 and b = P. It lies in one component of int E, so J = (0,P). Then m ≡ 0 and x²+F² is constant: K is a disc in this frame, and an ellipse in the original one. ∎

## 4. Points written out (not gaps)

- **A1 (centre of the homothety).** Let K_δ = cK+v. The family of half-planes that defines K_δ is symmetric, so K_δ = −K_δ; it is bounded and contains a neighbourhood of 0, because the thresholds are positive and continuous on the circle. cK+v has the centre v. A bounded set has only one centre of symmetry, so v = 0. As K = −K, a negative ratio gives nothing new. c < 1, because every threshold is < h_K.
- **A2 (ends of the chord of D).** φ(−R) = −(T+aR) < 0, so x₋ > −R. φ(R) = −|T−aR| ≤ 0, so φ(x₊) = 0 also if x₊ = R; then the end is (R,0) and m(R) = 0 by continuity.
- **A3 (longest component).** The components of int E are disjoint intervals in (0,P); only finitely many are longer than a given positive number.

## 5. Weakest points, and why they hold

1. *One-sided derivative test in §2.* g′ is continuous by (2), and the right derivative is computed at every slope. Nothing is needed about left derivatives.
2. *One t for all λ_k in §3.* λ(t) itself is not shown to be differentiable, and this is not needed. Contacts that appear only through §2 are also maximizers.
3. *(5) for x > x₀ and large s.* A sheared body can lie below the axis near x = R. The sign change of u excludes this inside Ω.
4. *α constant on J.* This needs that the whole interval I_θ consists of contacts, not only its ends.
5. *Does the argument prove too much?* No. For c = 0 (δ = |K|/2) we have T = 0 and (4) is empty, as it must be: Radon curves. Without symmetry w need not be even and m need not be odd, so §2 and the comparison of caps break down, in accordance with the counterexamples of Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin (Theorem 1.2).

*Numerical test of the signs* (300 random symmetric polygons, evidence only): formula (2), the one-sided second derivative and the cap difference of §4 agree with direct computation to 10⁻⁵ or better; the union (9) agrees with its formula in 20 000 random cases.

## 6. Match with the question of the sheet

| Sheet N123, Question | Text |
|---|---|
| "Let K ⊂ ℝ² be an origin-symmetric convex body" | "Let K be centrally symmetric" (convex body in ℝ²; centre moved to 0) |
| K^D = ∩_θ W⁻(θ,t(θ)), cut-off area D·vol(K) | intersection of all closed half-planes omitting area at most δ: the same set with δ = D·vol(K) |
| "with K^D = λK for some D ∈ (0,½) and λ > 0" | "If K_δ is homothetic to K for a single such δ", 0 < δ < \|K\|/2 |
| "with no closeness to the disc assumed" | none assumed, also no smoothness |
| "Must K be an ellipse?" | "then K is an ellipse" |

The Question is answered completely (yes). The other statements on the sheet (body of buoyancy; ℝⁿ, n ≥ 3) are not in this text.
**To be checked separately:** `BLOCKS.md` in the same folder (commit 179835ddf, pushed 14 December 2026, 04:30 PT) claims the same theorem in ℝⁿ, n ≥ 3, for bodies invariant under O(d₁)×…×O(d_q) with at most two d_ℓ < 3. This contains the statement of the sheet for O(p)×O(q). I have not checked its proof.

## 7. Provenance and reception

Research draft with a named author in a public collection; automated assistance disclosed by the author; "Proposed proof, pending independent review". The log of the server shows the push of af7a17066 on 14 December 2026, 04:03:18 PT. The collection calls itself a public release since 10 December; I could not confirm from an independent archive that the file was visible to everybody on 14 December. The file has not changed since 04:15 PT of that day. I found no erratum, withdrawal, objection or published check. The text is only in the research branch. The main part of the collection has other texts of the same folder, not this one, and gives no reason. A. Stancu's preprint of 18 December 2026 (bodies with an axis of symmetry) does not mention it.

## 8. Proposed text for the sheet

```
\item \textbf{Solution in the literature.} A.~V\'azquez \cite{Vaz26} (public draft of 14~December 2026, unrefereed; automated assistance disclosed by the author)
proves: if a centrally symmetric convex body $K\subset\R^2$ is homothetic to $K_\delta$ for a single $\delta\in(0,|K|/2)$, then $K$ is an ellipse. This is the Question
above, without further assumptions. Every cut of area $\delta$ parallel to the supporting line at $z$ has the midpoint $cz$; after an extremal shear, $K$ and its mirror
image have common boundary points, and comparing caps of equal area extends the common arcs, which are circular, to a whole quadrant. The proof was read completely by
independent readers of this project and found correct. The proof in the section \emph{Our progress} is later (21~December 2026) and uses another method.
\bibitem[Vaz26]{Vaz26} A.~V\'azquez, \emph{Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse}, research draft, 14~December 2026,
04:03 PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md}.
```
