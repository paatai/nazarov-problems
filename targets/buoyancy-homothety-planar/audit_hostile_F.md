Curated by Paata Ivanisvili

# Hostile audit F: Theorem D (affine images) and Theorem E (affine perimeter) for planar bodies of buoyancy

Object: `blind_reconstruction_C.md`, md5 `edf31c247f12f2c1295a436b4dcf2204`. Audit of 21 December 2026, 18:23-18:34 Pacific.

**Theorem D.** `K` convex body in `R^2`, `0 < delta < |K|`, `B_delta(K) = T K + a`, `T` linear invertible. Then `K` is an ellipse.

**Theorem E.** `h_K in C^2`, `R_K = h_K + h_K'' > 0`, `0 < delta < |K|`. Then `Omega(B_delta(K))^3/|B_delta(K)| >= Omega(K)^3/|K|`, `Omega = int R^{2/3} dtheta`; equality only if `K` is an ellipse.

## 1. Verdicts

| Step | Verdict | Remark |
|---|---|---|
| **Theorem D** | **VALID WITH FIXES** | true; the file asserts, but does not prove, the two facts needed for general `T`. Fixes 1, 2 (one or two lines each) |
| **Theorem E** | **VALID WITH FIXES** | the inequality is proved completely. Equality case: the last line of Section 4 uses the homothety, which is not available here. Fix 3 (two lines) |
| Homothety case (Claim V) | VALID | no gap found |
| Lemma 1, every convex body | VALID | re-derived; tested on a pentagon by clipping, errors `<= 3e-7` |
| Regularity of `K` for `lambda K + a` | VALID | |
| Regularity of `K` for `T K + a`, `det T` of any sign | VALID WITH FIXES | not written in the file; Fix 1 |
| Reduction to `delta <= \|K\|/2`, formula (1) | VALID | for `T`: `T' = -delta T/(\|K\|-delta)`, invertible, `det T'` has the sign of `det T` |
| Lemma 2 (`s -> 0`) | VALID | known identity: Zawalski, arXiv:2507.11850, Proposition 3.27; credit, Fix 4 |
| Lemma 3 | VALID | |
| Lemma 4 (Minkowski with `Phi_s`) | VALID | `Phi_s` is no support function, but `Phi + eps Phi_s` is one for small `eps > 0`; equality case correct |
| Lemma 5 (one critical point) | VALID | uses `D >= 0` at the zero of `a'` and Lemma 2; not circular |
| Lemma 6 (`G'`) | VALID | computer algebra: both formulas are identities |
| Lemma 7 (`G(0+)`) | VALID | computer algebra for the coefficients; uniformity in `theta` checked |
| `D = 0` gives an ellipse | VALID | every step checked, see Section 2 |
| Invariance of `Omega^3/\|K\|` under `T` | VALID WITH FIXES | true for both signs of `det T`; the file quotes it. Fix 2 |

No step is false, and no gap remains after the fixes. The sheet text contains the fixes.

## 2. What was attacked, and why it holds

- **Lemma 1.** With `S_tau = -l`, `S_theta = l m`, `P_tau = -tau l`, `P_theta = Q + tau l m`, `Q_tau = -l m`, `Q_theta = -P + int r^2 dr` the chain rule gives all formulas. The ends `r_-, r_+` are continuous on the set of lines that meet `int K`, for every convex body. No smoothness is used.
  `Phi/s` is the support function of `B_s`, since `C_s(theta)` maximises `int <y,e>` among the subsets of `K` of area `s`.
- **Lemma 2, `s -> 0`.** `F = (1/2) int (t^2 - t_theta^2)` and `t_theta = m`. So uniform convergence of `t` and `m` is enough; nothing is needed about `t_{theta theta}`. The chords shrink uniformly to the contact points `x(theta)`, since `h_K in C^2` makes `K` strictly convex.
- **Lemma 4.** `t in C^3`, so `t + t_{theta theta}` is bounded, and `Phi + eps Phi_s` has positive radius of curvature. `(a + eps p)^2 >= a(a + 2 eps p + eps^2 F)` is `eps^2 (p^2 - aF) >= 0`. Equality means homothetic bodies, that is `Phi + eps Phi_s = mu Phi + <w,e>`.
- **Lemma 5.** `a' = 0` gives `-aF = D >= 0`, `F <= 0`, `J >= 8|K|`, `a'' <= -2|K|/3`. Between two strict local maxima there would be a local minimum. `a'(|K|/2) = 0` by (1); `a > 0` and `a(0+) = 0` fix the sign.
- **Lemma 7.** The ends of the caps of depth `H` satisfy `H >= (min R_K)(1 - cos u)`, so `u -> 0` uniformly. `R_K` is uniformly continuous and bounded below, so all `o(1)` are uniform. `a(0+) = a'(0+) = 0` by `a = (1/24) int Phi l^3`, `a' = (1/12) int t l^3`. The asymptotics of `a''` is integrated twice and never differentiated.
- **Section 4, inequality.** `-(1/4) 12^{2/3} Omega(B_delta)|B_delta|^{-1/3} <= G(delta) <= G(0+) = -(1/4) 12^{2/3} Omega(K)|K|^{-1/3}`. This needs only `h_K in C^2`, `R_K > 0`, not the homothety. `delta = |K|/2` is allowed (`a' = 0` only at the end point).
- **Equality case.** `G` is constant on `(0,delta]` and `a' > 0` on `(0,delta)`, so `D = 0` there. `c = a'/(2a)`, because `<<Phi,<z,e>>> = 0`. `<Z(s),e> = Phi/b - H` is `C^2` in `s` for each `theta`, since `Phi_ss = -1/l` and `a'' = 2|K| - J/3` are continuous. `int H dtheta > 0` gives `q > 0`.
  Then `f^3(f + f'') = 1/(12 b q^3)`, `(f^2)'' = 4E - 4f^2`, `f^2 = <Qe,e> > 0` for all `e`, so `Q` is positive definite.

## 3. Exact fixes

**Fix 1 (regularity for `T`; add to "Regularity of K").** "If `B_delta(K) = T K + a`, then the 1-homogeneous function `h_{TK}(u) = h_K(T^t u)` is `C^2` on `R^2 \ {0}`, hence so is `h_K(u) = h_{TK}(T^{-t} u)`. Let `v(theta) = T^{-t} e(theta)`. Then `det(v, v') = 1/det T` and
`R_K(theta) = <D^2 h_K(e) e', e'> = R_{TK}(v/|v|) / ((det T)^2 |v|^3) > 0`. The sign of `det T` plays no role."

**Fix 2 (invariance; add to Section 0).** "The angle `phi` of `v(theta)` satisfies `|dphi| = dtheta/(|det T| |v|^2)`. So `Omega(TK) = int R_K^{2/3} |det T|^{4/3} |v|^2 dtheta/(|det T| |v|^2) = |det T|^{1/3} Omega(K)`, and `Omega^3/|.|` is invariant under all invertible affine maps, `det T < 0` included."
For Theorem D read `T' = -delta T/(|K|-delta)` in "Reduction" and `K = T^{-1}(B_delta(K) - a_0)` in the last line of Section 4.

**Fix 3 (equality in Theorem E; add at the end of Section 4).** "By (2) every `B_s(K)`, `0 < s < delta`, is homothetic to the ellipse with support function `f`. Since `t(s,.) <= h_{B_s} <= h_K` and `t(s,.) -> h_K` uniformly, `B_s(K) -> K` as `s -> 0`; and `|K| > 0`. So `K` is homothetic to the same ellipse.
If `delta > |K|/2`, then by (1) `B_delta(K)` is homothetic, with a negative ratio, to `B_{|K|-delta}(K)`, so the claim for `delta` is the claim for `|K|-delta < |K|/2`."

**Fix 4 (credit for Lemma 2).** "`|K| - F(s) = J(s)/8 = (1/2)(3s/2)^{2/3} Omega(B_s(K))` is Proposition 3.27 of B. Zawalski, arXiv:2507.11850 (there `F(s)` is the area of the body of flotation, `K` with boundary of class `C^1`)."

## 4. Tests (`code_audit_F/`, with logs)

- `algebra_F.py`: Lemma 1 (chain rule, vertex of the wedge), Lemmas 2, 3 (integrands), Lemma 6, Lemma 7 (coefficients of `s^2` and `s^{8/3}`), the first integral, `f^2 = <Qe,e>`, the identities of Fixes 1 and 2. All differences are 0.
- `numerics_F.py`: six random bodies without symmetry (modes 2 to 6, `min R_K` from 0.15 to 0.77), 21 values of `s/|K|` from 0.002 to 0.97. `G` is non-increasing on `(0,|K|/2]` and below the predicted `G(0+)`; `D > 0`; Lemma 2 up to `2e-12`; `G'` agrees with Lemma 6 to 4 digits. Left side over right side of Theorem E is `>= 1.0006` in all 126 cases.
- `stress_F.py`: 60 more random bodies, 12 values of `s` each: quotient `- 1 >= 4e-5`, `G` strictly decreasing. For `h = 1 + eps cos(n theta)` the coefficient of `eps^2` in the quotient is positive for `n = 3, 4, 5, 6, 8, 11, 15` and 0 for `n = 2` (to first order an ellipse). Ellipses: quotient `- 1` and `D` are 0 up to `1e-15`.
- `direct_F.py`: does not use Lemma 1. Clipped polygons and the curve of centroids give the same quotients up to `2e-5` (three bodies, four `delta`). `Omega(TK) = |det T|^{1/3} Omega(K)` up to `1e-15` for three `T` with `det T < 0`.

## 5. Novelty (short search)

Theorem D for homotheties is the result already on the sheet. For linear images, and for Theorem E in general, no source was found: **new as far as we can tell**, with three credits. (i) For `K = -K`, `delta = |K|/2`, where `B_delta(K)` is the centroid body `Gamma K`, Theorem E (and so Theorem D) is **known in substance**: `Omega(Gamma K)^3 = (128/9)|K|`, so the claim is `Omega(K)^3 |Gamma K| <= (128/9)|K|^2`, and this is the product of `Omega(K)^3 <= 8 |K|^2 |K°|` and `|Gamma K| |K°| <= 16/9`. The second inequality is `|Lambda L| <= |L|` for the curvature image of `L` = `K°` rotated by a right angle, because `Gamma K` is a translate of `(4/(3|K°|)) Lambda L`; both are in Lutwak, *On some affine isoperimetric inequalities*, J. Differential Geom. 23 (1986), 1-13 (Lemma AB; p. 7, after Lemma 3), and are recalled in Ivaki, arXiv:1911.04534, Section 1. I checked the derivation by hand and numerically. (ii) For `delta -> 0`, `h_{B_delta} = h_K - c delta^{2/3} R_K^{-1/3} + o(delta^{2/3})`, so Theorem E corresponds to the monotonicity of `Omega^3/|K|` under affine curve shortening (Sapiro-Tannenbaum, J. Funct. Anal. 119 (1994), 79-120; Andrews, J. Differential Geom. 43 (1996)). (iii) Lemma 2 is Zawalski's Proposition 3.27. The inequalities for centroid bodies in Lutwak's paper (Theorem E there, Corollary E2, and the Busemann-Petty affine centroid inequality `Omega(K)^3 <= c |Gamma K|`) bound `|Gamma K|` or mixed volumes with `Gamma K` from below and do not give Theorem E; the scan used had some unreadable formulas (Lemma AB, Theorem D* there), and Lemma AB was re-derived from Hoelder's inequality and compared with Ivaki. Huang-Slomka-Werner (arXiv:1803.08224) has the limit formula for the affine surface area as `delta -> 0`, but no inequality of this type; Zawalski's paper has no statement on linear images. Not opened: the full texts of the two papers in Acta Math. Sci. 45 (2025) (Alfonseca-Ryabogin-Stancu-Yaskin; Liu-Werner-Ye), of Sapiro-Tannenbaum, and Petty's papers of 1955 and 1961.

## 6. Remark (not claimed in the object, not needed)

The inequality of Theorem E, without the equality case, extends to every planar convex body, if `Omega(K) = int (R_K^{ac})^{2/3}` with the density of the absolutely continuous part of the measure `h + h''`. Take `h_n = h * rho_n + 1/n` with even mollifiers. Then `R_n -> R_K^{ac}` almost everywhere and `int R_n` is bounded, so `R_n^{2/3}` is uniformly integrable and `Omega(K_n) -> Omega(K)`. The chords at level `delta` converge uniformly, so `Omega(B_delta(K_n)) -> Omega(B_delta(K))` and the areas converge. This remark was checked by me only, so it is not in the sheet text.

## 7. Sheet text

`code_audit_F/n123_text_F.tex` (one `quote` block, at most 16 lines), to be inserted after the block "The body of buoyancy in the plane, one density". It compiles in a copy of the sheet (sheet md5 `7e27b5d2653c43d936e235480337e184`) without warnings; no new macros, no new bibliography items.
