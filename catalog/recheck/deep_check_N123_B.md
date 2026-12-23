Curated by Paata Ivanisvili

# Deep check B of a claimed earlier solution of N123 (planar, centrally symmetric)

Reader B. Started 16:33 PT, 22 December 2026. Verdict on file at 16:40 PT, before the sheet was opened (md5 a596d27f07b22b4cdb8e1887dfdfa65f at that time); final version 16:42 PT: Sections 7 and 8 added.
Text: Adrián Vázquez, "Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse" (164 lines, md5 78077818b086d21a6eb189a1ed8d1b08; "Research draft. Proposed proof, pending independent review"). I had no part in the project's own proof of N123. Before this verdict was written I did not open the report of the other reader, nor any file in `targets/` or `paper/` on N123, nor the section on our progress of the sheet.

## 1. Verdict: **VALID**
The proof is complete and correct. Every step was derived again (Section 3). No repair is needed; four half-sentences that I would add are in Section 4. The proof is elementary and self-contained: it uses only convexity, the implicit function theorem, differentiability almost everywhere of Lipschitz functions of one variable, and equality of two areas. The references in the text are not used in the argument.

## 2. Provenance and versions
- Public repository `aadrianvv/kiwi-math-slopdrop` (created 9 December 2026, 23:17 PT), branch `dot-research`, file `research/floating-homothety-higher/PLANAR-ALL.md`. The repository describes itself as a curated collection of research with automated assistance.
- First version: commit `af7a17066e2aec48f0e4e1a80a6aaf4683909334`, 14 December 2026, 04:03 PT. The push is also recorded by the server: 04:03:18 PT, `38ca0f061 → af7a17066`. Second version: commit `0d535c921`, 04:15 PT (push 04:15:39 PT). The text that I was given is the second version. The two versions differ only in the paragraph on related results (Section 1); **the statement and the proof are identical.**
- Later versions: none. No erratum, withdrawal, objection or published review by a person was found (branches, integration records, issues). The file is not on the branch `main`: the project page there (state of 22 December) lists two other results (small caps; block symmetries) and says that "local symmetric priority questions are outside this packet".
- I cannot verify since when the repository has been public (the public event archive for that hour is incomplete and does not contain the push).
- Related, new: A. Stancu, arXiv:2612.31613 (18 December 2026): the same conclusion for centrally symmetric planar bodies **with an axis of reflection**, and for centrally symmetric bodies of revolution in `ℝⁿ`, `n ≥ 3`. The text checked here needs no axis.

## 3. What I derived
| Part | Verdict | Own derivation |
|---|---|---|
| Reduction to `K_δ = cK`, `0 < c < 1` | VALID | `K_δ = −K_δ`. If `K_δ = p+cK`, then also `K_δ = −p+cK`, so `2p` is a period of a bounded set and `p = 0`. `c < 1`, because an exposed point of `K` is cut off. |
| (2) `g′ = (X_-+X_+)/2` | VALID | `V(a,t) = \|K∩{Y+aX ≥ t}\|`, `V_a = ∫_{X_-}^{X_+}X dX`, `V_t = −(X_+−X_-)`; both continuous, since the line crosses the interior |
| convexity of the threshold | VALID | see 3.1 |
| strict convexity, `C¹`, midpoint identity for every supporting line | VALID | see 3.1 |
| common value of `−FF′/x` on contacts | VALID | see 3.2 |
| an interior contact exists | VALID | see 3.2, three cases |
| (4), (5), (6) | VALID | see 3.3 |
| (7), (8), (9), conclusion | VALID | see 3.4 |
| converse for ellipses | VALID | affine covariance and the disk |

**3.1 Section 2 of the text.** Shear so that the slope is 0; `t = g(0) ∈ (0, h)`. By (2) the new end points have the heights `g(a)−aX_±(a) = t ∓ aw(t)/2 + o(a)`. They lie on the graphs of `L` (convex) and `R` (concave), so `X_-(a)−L(t) = L′_+(t)·aw/2+o(a)`, `X_+(a)−R(t) = −R′_-(t)·aw/2+o(a)`, and the right derivative of `g′` is `(w/4)(L′_+−R′_-) ≥ −(w/4)w′_-(t) ≥ 0`, because `w` is concave and even and `t > 0`. `g′` is continuous by (2), so the test applies: if `φ` is continuous with `φ′_+ > 0` everywhere, its maximum on `[α,β]` can only be at `β`; add `εa` and let `ε → 0`. So the threshold `G` is convex on every line that misses 0; on lines through 0 it is `|s|G`. A finite, positively homogeneous, convex function is the support function of `⋂{ℓ ≤ G(ℓ)} = K_δ`. As `G` is `C¹` off 0, all faces of `K_δ` are points: `K_δ` is strictly convex, hence so is `K` (here `K_δ = cK` is used for the first time). Then `R` and `−L` are not both affine on any interval, `w` is strictly concave, `w′_-(t) < 0`, and `g′` is strictly increasing. A corner of `K_δ` would make `g` affine on an interval; so `K` is `C¹`. Finally `g(a) = ch_K(a,1)` and `g′(a) = c·z_X`: the midpoint has the first coordinate `cz_X`, and it lies on the line `Y+aX = c(z_Y+az_X)`; so it is `cz`. This holds for every direction, thus for every supporting line.

**3.2 Section 3.** `U_t` (top) satisfies `Φ(x−tU,U) = 0` with a `C¹` function `Φ`, and `Φ_Y−tΦ_X ≠ 0` for `|x| < R_t` (no vertical tangent). So `U_t(x)` is `C¹` in `(x,t)`, and `∂_tU = −UU_x`; the same for the bottom. With `m = (U+B)/2`, `F = (U−B)/2`: `∂_tm = −(mm′+FF′)`. The function `(ξ,t) ↦ q_t(ξR_t)` has a continuous `t`-derivative on `[1/k,1−1/k]×(compact)`; so `λ_k` is locally Lipschitz, and almost every `t` is good for all `k ≥ 3`. If `x_1, x_2 ∈ (0,R)` are maximizers, take `k` with both `x_i/R` strictly inside. Then `λ_k(t) = λ(t)`, and `s ↦ λ_k(s)−q_s(x_i) ≥ 0` vanishes at `s = t`; both functions are differentiable there, so `∂_tq_t(x_i) = λ_k′(t)`. As `x_i` is an interior maximum of `q_t`, `m_0(x_i) = λx_i` and `m_0′(x_i) = λ`; hence `∂_tq_t(x_i) = −λ²−F F′/x_i`. *Contact:* (i) maximum at 0: `m′(0) = 0 = F′(0)`, top point `(0,F(0))`; the chord at the height `η = cF(0) > 0` has the end points `(±x,η)`; `x = R` would give `η = −η`. At `x` and `−x`: `η = m±F = −m±F`; opposite signs give `2η = 0`, so `m(x) = 0`. (ii) maximum at `R`: `m(R) = 0`, the point `(R,0)` has the supporting line `x = R`, so the vertical chord at `cR` has the midpoint `(cR,0)`. (iii) trivial. `k_0 > 0`, because `F` is even, `C¹` and strictly concave.

**3.3 Section 4.** `K*` = reflection of `K` in the `x`-axis; it has the midline `−m`, the same `F`, and `K*_{δ} = cK*`. At `x_0` both upper graphs have the value `F(x_0)` and the slope `F′(x_0) = −a`. So both bodies have the same supporting line `y+ax = H` at the same point, and Section 2 for `K` **and** `K*` gives two caps in the same direction, cut by the same line `ax+y = T`, both of area `δ`. For `x > 0` the fibre of `K*` is higher by `2s`, at `−x` it is lower by `2s`; so `|cap K*|−|cap K| = ∫_0^R[D_x(T−ax)−D_x(T+ax)]dx`. `D_x(p) = |{b ∈ [−s,s] : |p−b| < F}|` is `2min(s,F)` for `|p| ≤ |F−s|`, `F+s−|p|` for `|F−s| ≤ |p| ≤ F+s`, and 0 beyond. As `|T−ax| < T+ax`, the integrand is `≥ 0`; it is continuous, so it is 0 for every `x`, and this is (4).
*(5):* let `x ∈ Ω`, `s > 0`. The first alternative contradicts `|T−ax| < F`. The second one with `s ≤ F` contradicts `F < T+ax`; so `s ≥ F+T+ax` and `U(x) = F−s < 0`. For `x ≤ x_0` this contradicts the concavity of `U` (`U(0) = F(0) > 0`, `U(x_0) = F(x_0) > 0`). For `x > x_0`: `F−|T−aξ|` is concave and positive at `x` and at `x_0` (`T−ax_0 = cH−ax_0 < F(x_0)`; `ax_0−T < ax−T < F(x) ≤ F(x_0)`), hence on `[x_0,x]`. `U` changes sign there, so `s(ξ) = F(ξ) > 0` for some `ξ ∈ (x_0,x)`. At `ξ` the first alternative reads `|T−aξ| ≥ 2F(ξ)`, the second one `T+aξ ≤ 0`: both are false.
*(6):* the line meets the interior of `D`, since `D` has the support height `H > T > 0` in the direction `(a,1)`. `c(x_0,F(x_0))` lies on it inside `D`, so `x_+ > cx_0 > 0`. If `x_- < 0`, `z = −x_-`, then `F(z) = T+az > |T−az|`; so `z` is inside the projection of the chord, and `x_+ > z`. For `x > 0`: `x ∈ Ω` if and only if `x ∈ (x_-,x_+)` and `−x ∉ [x_-,x_+]`, that is `|x_-| < x < x_+`. By continuity and oddness `m(x_±) = 0`; so the fibres of `K` and `D` at `x_±` agree, both end points are on `∂K`, and a line through the interior of `K` meets `∂K` in exactly two points. If `x_+ = R`, the end point is `(R,0)`, and `m(R) = 0` by continuity.

**3.4 Section 5.** At a contact `z` of radius `r` and angle `θ` the normal is `(a,1) ∥ z` by (3). So the chord of `D` is orthogonal to `z` with the midpoint `cz`: end points at the angles `θ±α`, common radius `r′`, `r′cos α = cr > 0`, `α ∈ (0,π/2)`. Folding into the quadrant: `θ−α ↦ |θ−α|` (abscissa `x_+`), `θ+α ↦ P−|θ+α−P|` (abscissa `|x_-|`). The angle is a strictly decreasing function of `x` on `∂D`; so (6) is (8). (Independent check that (8) is not empty: `|θ−α|+|θ+α−P| = max(|2θ−P|,|2α−P|) < P`.) On `J`: `r` is constant by (3). `a = x_0/F(x_0)` and `T = cr²/F(x_0)` are continuous, so the end points, `r′` and `α` are continuous in `θ`. On the interval (8) all points are contacts, so the radius of `∂D` is constant there, and by continuity equal to its value `r′(θ)` at the two ends. The intervals for neighbouring `θ` intersect; so `r′` is locally constant on `J`, hence constant, and so is `α`. The set `{(θ,y) : θ ∈ (a,b), y in (8)}` is open and connected, so the union of the intervals is one interval, with the ends (9). *Length:* with `d = min(α,P−α)`, the four terms are `f(a)+f(P−b)`, `f(t) = (t−d)_++(t−P+d)_+`. If both terms are positive, `f(t) = 2t−P < t`; if only one is, it is the first one (`d ≤ P−d`), and `f(t) = t−d < t`; else `f(t) = 0`. So `f(t) ≤ t` for `0 ≤ t < P`, with equality only for `t = 0`, and the length of (9) is at least `P−a−(P−b) = b−a`, with equality only if `a = 0`, `b = P`. The interval (9) is open and contained in `E`, so in one component of the interior of `E`; as `J` is a longest one, `J = (0,P)`. Then `m = 0` and `x²+F² = const`: `K` is a disk in this frame.

## 4. Half-sentences that I would add (no gaps)
1. Centre of the homothety: the argument with the period `2p` above. (The text says "hence".)
2. Section 4: the reflected body satisfies (1) with the same `δ` and `c`; this is why Section 2 can be used for both caps.
3. In (5): the case `s ≤ F` of the second alternative is excluded by `F < T+ax`.
4. In (9): the union is connected, because the intervals vary continuously and are not empty.

## 5. Weakest points, and why they hold
1. *The common derivative* (Section 3). Danger: differentiability of a maximum. It is used only for the truncated maxima `λ_k`, at a point `t` that is good for all `k`, and only for maximizers strictly inside. No statement about `λ` itself is needed.
2. *Equality of the two caps* (Section 4). Danger: a wrong direction for the reflected body. The direction is the same, `(a,1)`, because `m(x_0) = m′(x_0) = 0`.
3. *Large displacement* `s > F` in (4)–(5). It is excluded by a point where `U = 0`; I checked both alternatives there.
4. *Isolated contacts.* (3) and `m′ = 0` hold at every contact, isolated or not; the step from one contact to an interval uses only `m(x_0) = m′(x_0) = 0`.
5. *Does the proof prove too much?* Central symmetry is used in: `K_δ = cK` with the centre 0, `w` even, `m` odd, `F` even. Without it the theorem is false (Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin, Theorem 1.2), and the proof does not apply. Linearization at the disk: frequency `k` survives only if `sin kα = k sin α cos α`; for even `k ≥ 4`, `|sin kα| < k sin α cos α` on `(0,π/2)`; so symmetric bodies have no further solutions at first order, in agreement with the theorem. For odd `k` there are solutions near `α = π/2`, in agreement with the counterexamples.

## 6. Numerical checks (evidence only)
Random symmetric polygons: (2) with an error below `2·10^{-8}`; the formula for the right derivative of `g′` with a relative error below `3·10^{-5}` (300 cases, never negative); the difference of the two cap areas against `∫(D_x(T−ax)−D_x(T+ax))dx` for 400 bodies, without the assumption `m ≤ 0`, relative error below `5·10^{-5}`; the length of (9) for 250000 triples `(α,a,b)`: always larger than `b−a`.

## 7. Match with the question of the sheet
(The sheet was opened after the verdict was on file; only the sections "Statement" and "Previous results" and the head were read.)
*Question (sheet):* "Let `K ⊂ ℝ²` be an origin-symmetric convex body with `K^D = λK` for some `D ∈ (0,½)` and `λ > 0`, with no closeness to the disc assumed. Must `K` be an ellipse?"
*Theorem (text):* "Let `K` be centrally symmetric. If `K_δ` is homothetic to `K` for a single such `δ`, then `K` is an ellipse." ("such": `0 < δ < |K|/2`; `K ⊂ ℝ²` a convex body.)

| Question | Text | Same? |
|---|---|---|
| convex body in `ℝ²` | convex body in `ℝ²` | yes |
| origin-symmetric | centrally symmetric (centre moved to 0) | yes |
| `K^D = ⋂_θ W^-(θ,t(θ))`, the cap has exactly the area `D\|K\|` | intersection of all closed half-planes that omit area `≤ δ` | yes, `δ = D\|K\|`: a half-plane that omits less contains `W^-` of its direction |
| one `D ∈ (0,½)` | one `δ ∈ (0,\|K\|/2)` | yes |
| `K^D = λK`, `λ > 0` | homothetic, any centre | yes, the text assumes less |
| no closeness, no smoothness | none assumed | yes |
| must `K` be an ellipse? | `K` is an ellipse | yes: **positive answer** |

Nothing of the Question stays open. So the sheet's sentence that the first global result for a single `D` is arXiv:2612.31613 (18 December 2026) has to be changed: the text is four days older and has no axis of symmetry in its hypothesis.
**Not covered by the text:** the results of the sheet on the body of buoyancy and in `ℝⁿ`.
**Attention (not checked by me):** the same collection has the file `BLOCKS.md` (commit `179835ddf`, 14 December 2026, 04:30 PT). It claims the theorem for one `δ` and all bodies in `ℝⁿ`, `n ≥ 3`, with the symmetry `O(d_1)×…×O(d_q)`, at most two `d_ℓ < 3`. This contains the symmetry `O(p)×O(q)` of the sheet. `PLANAR.md`, `SYMMETRIC.md`, `SMALL-CAPS.md` and `UNIFORM.md` (03:39–03:54 PT the same day) claim results that are close to the older partial results of the sheet (`D → ½`, uniform local rigidity). These files need their own reader before the sheet calls the corresponding results new.

## 8. Proposed text for the sheet
*Head line:* `\textbf{Literature status:} SOLVED (unrefereed text, proof read completely by two readers of this project): yes; V\'azquez \cite{Vaz26} (see Section~\ref{sec:prev}).\\`
*Item in "Previous results":*
```latex
\item \textbf{One $\delta$, all symmetric planar bodies (14 December 2026).} V\'azquez \cite{Vaz26} (text in a public collection, unrefereed, called ``proposed
proof, pending independent review'' by its author; automated assistance disclosed): if $K\subset\R^2$ is a centrally symmetric convex body and $K_\delta$ is
homothetic to $K$ for one $\delta\in(0,\frac12\mathrm{vol}_2(K))$, then $K$ is an ellipse. This is the Question above. We read the complete proof and found no gap.
Idea: for almost every direction one takes the shear that maximizes the slope of the midpoints of the vertical chords; two caps of $K$ and of its reflection have
equal area, and this spreads every contact of the two boundaries to an interval, on which $\partial K$ is an arc of one fixed conic.
\bibitem[Vaz26]{Vaz26} A.~V\'azquez, \emph{Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse}, 14 December 2026, 04:03 PT,
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066/research/floating-homothety-higher/PLANAR-ALL.md}.
```
("two readers": only if reader A agrees.) The project's own proof of 21 December can stay on the sheet as a second, later proof.
