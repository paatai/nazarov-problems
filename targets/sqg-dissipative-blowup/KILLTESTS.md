Curated by Paata Ivanisvili

# N164, plan of `SKETCH.md`: kill tests

Written 22 December 2026, 00:10-02:45 PT (third version; the version of 02:14 PT had missed Section 4, the one of 02:38 PT had a wrong repair there).
Literature search repeated first (arXiv, two preprint servers, web, four phrasings): since 14 December 2026 no claim of blow-up for
`theta_t + u.grad theta + Lambda^{2 alpha} theta = 0`, `alpha > 0`, was found. The two manuscripts for the plane treat `alpha = 0`.

Only Lemma R (Section 7) is a theorem. Everything else is a test of exponents with heuristic reasons. "Dies" means: the argument proposed in the sketch cannot be completed. It does not mean that blow-up is false.

## 0. Result

**The plan as written dies, for every `alpha > 0`, at three independent places.**

- (K1) *Flatness.* With `kappa = C_1 alpha` and a fixed `q > 1` the plateau of strip `j-1` is not flat enough. The curvature produced by the dissipation, compressed by the flow, is itself a layer of amplitude much larger than `a_j`. It becomes active first.
- (K2) *Forward evolution only.* Strip `j+1` leaves the almost periodic class when it becomes active, except in its own small box. After that only the size of its field is known, and this field excites wave numbers `0 < k < 1` of strip `j` which grow by `exp(c kappa l^2)`, `l = log(R_j/R_{j-1})`. This is far more than `a_j/a_{j+1} <= e^{2l}`.
- (K3) *Width of the region that is compressed.* A growing wave which stretches by `e^l` compresses in a linear way only the labels `|y| <= C/l^2` (in units of the width of its own strip). The dissipation before the first stage forces `w_{j+1}/w_j >= const` on average. So strip `j+1` does not lie in the region that is compressed, once `l_j` is large.

**Each of the three has a repair at the level of exponents** (Sections 2-4), and the three repairs are compatible (table in Section 1): `kappa` a fixed small constant, `q = 1 + eta alpha`; coefficients prescribed at the final time and realized by tiny initial data; the missing factor `l^{-2}` in the ratio of the widths is produced by the preceding stages, because labels are captured gradually by a growing wave.

**The repaired plan is not a modification of N169.** Its strip problem is close to N169, but the repairs need new propositions with nonlinear flow maps, strongly diffused strips and function-valued unknowns (Section 6 and `SKELETON.md`). None of them is proved. I do not see a contradiction in any of them.

If one insists on the N169 geometry (each strip in a large box in which the older flow is linear, from time 0 on), then no choice of parameters works for any `alpha > 0` (Section 5).

## 1. Table of exponents

Base `X = R_{j-1}` (total stretching before strip `j` acts), `L = log X`, `l = log(R_j/R_{j-1})`, `T` fixed; powers of `L` omitted unless they matter. `C_0` = number of powers of `Q_j` lost in the strip problem (independent of `alpha`), `c_6 < 1` = exponent of the size of the box.

| Quantity | Formula | Sketch: `kappa = C_1 alpha`, `q` fixed | Repaired: `kappa` fixed, `q = 1 + eta alpha` |
|---|---|---|---|
| stretching by strip `j` | `R_j/R_{j-1}` | `X^{q-1}` | `X^{eta alpha}` |
| rate `H_j = R_j^kappa` | | `X^{q C_1 alpha}` | `X^{q kappa}` |
| `Q_j = H_j/H_{j-1}` | `X^{(1-1/q) q kappa}` | `X^{(q-1) C_1 alpha}` | `X^{eta kappa alpha}` |
| final separation of scales `delta_{j-1}/delta_j` | `X^{1-1/q}` | `X^{1-1/q}` | `X^{eta alpha/q}` |
| box `D_j` | power `c_6` of the separation | `X^{c_6 (1-1/q)}` | `X^{c_6 eta alpha/q}` |
| amplitude ratio `a_j/a_{j-1}` | `X^{-(1-1/q)+(q-1) kappa}` | `X^{-(1-1/q)+O(alpha)}` | `X^{-eta alpha (1-kappa)}` |
| dissipation against the active strip, `delta_j^{-2 alpha}/H_j` | `X^{2 alpha - q kappa}` | `X^{-(q C_1-2) alpha}` | `X^{-(kappa - 2 alpha)}`, less than `D_j^{-4}` |
| damping of strip `j+1` during its compression | `R_j^{2 alpha - kappa}` | small if `C_1 > 2` | small |
| late curvature of the plateau of strip `j-1` | `R_{j-2}^{2 alpha - kappa}` | `X^{-(C_1-2) alpha/q}` | `X^{-(kappa-2 alpha)/q}` |
| damping exponent of the wave from time 0, `G_j` | `T (X^2/w_j)^{2 alpha}` | `X^{4 alpha}` | `X^{4 alpha}` |
| growth exponent available | `mu^3 Q_j` | `X^{(q-1) C_1 alpha}` | `X^{eta kappa alpha}` |
| diffusion of strip `j` before the first stage (`x_j` = thickness of its fronts at time 0) | `T x_j^{-2 alpha}` | `x_j = w_j`: `L^{2 alpha A}` | `x_j ~ C_*^{-j}`: `L^{eps}`, `eps = 2 log C_*/eta` |

| Test | Condition | Sketch | Repaired |
|---|---|---|---|
| (A) next strip survives | `kappa > 2 alpha` | yes | yes |
| (B) wave survives | `(q-1) kappa > 4 alpha` (I take 8) | `C_1 (q-1) > 8` | `eta > 8/kappa` |
| (C) room `D_j >= Q_j^{C_0}` | | `alpha < c/(C_0 C_1)` | `kappa < c_6/C_0` |
| (D) stretching | `mu = l^{-a}`, `r_0 = l^{2-2a}`, `a >= 2` | yes | yes |
| (E) time | `sum l^C/H_j < infinity` | yes | yes |
| (F) smooth data | `a_j w_j^{-m} -> 0`, waves `<= exp(-Q_j^{1/2})` | yes | yes |
| (G) flat plateau (missing in the sketch) | `(kappa - 2 alpha)/q > (1 - 1/q)(1 - q kappa)` | **no** (K1) | yes: `kappa > 2 eta alpha` |
| (H) dissipation below the resolution of the strip problem | `<= D_j^{-4}` | no (only `Q_j^{-P}`) | yes: `kappa > 6 eta alpha` |
| (I) strips survive the time before the first stage | `T x_j^{-2 alpha} << L_j` | `2 alpha A < 1` | `eta > 2 log C_*` |
| (I') strip `j+1` lies in the compressed region of strip `j` | ratio of the widths `<= C log l/l^2` when strip `j` acts | **no** (K3) | only with gradual capture, Section 4 |
| (J) forward evolution after strip `j+1` is active | `c kappa l^2 << l` | **no** (K2) | **no**: needs prescribed coefficients |
| (K) prescribed coefficients are tiny at time 0 | `G_j << mu^3 Q_j` | same as (B) | same as (B) |

Order of the choices in the repaired regime: `C_0`, `c_6`, `kappa`, `C_*`, `eta`, then `alpha_0`.

## 2. (K1): the plateau of the older strip

On the plateau `|Y| < 1` (units of the width of strip `j-1`) the profile `b` is constant, and `-Lambda^{2 alpha} b = c_0 + c_2 Y^2 + ...` with `c_2 != 0` of size `alpha`. The constant is harmless; the curvature is not.
In the labels of strip `j-1` the curvature is created mainly before the region near `Y = 0` is compressed. Its total is `eps' ~ alpha R_{j-2}^{2 alpha - kappa}` (damping during the compression by strip `j-2`; everything earlier has to be compensated in the data anyway).
At the label scale of strip `j` this gives a variation `a_{j-1} eps' (w_j/w_{j-1})^2`, and `w_j/w_{j-1}` is only a power of `l`. Compare with `a_j = a_{j-1} (w_j/w_{j-1}) Q_j R_{j-2}/R_{j-1}`: one needs `eps' << Q_j R_{j-2}/R_{j-1}` up to powers of `l`.
With `kappa = C_1 alpha` and fixed `q` the left side is `X^{-O(alpha)}` and the right side is `X^{-(1-1/q)+O(alpha)}`. The test fails for every small `alpha`.
In N169 (`alpha = 0`) the plateau is exactly flat, so this effect does not occur. The curvature depends on time (the plateau is not flat for the generator), so it cannot be removed by a change of the data for all times of the next stage.
Repair: `q - 1 = eta alpha` small against `kappa`. Then all curvature produced after the start of stage `j-1` is `<= X^{-(kappa-2 alpha)/q}`, a large negative power of the separation of scales.

## 3. (K2): forward evolution only

Let `sigma_s = c sqrt(r_0)` be the strain rate of the wave of strip `j` in its own time `s`. In N169 the wave grows at the rate `mu`, the stretching is `sqrt(r_0)/mu`, and the nonlinear theory needs `r_0 <= C mu`. With `l = sqrt(r_0)/mu` this gives `sqrt(r_0) <= C/l` for *every* choice of exponents.
Strip `j+1` has the rate `Q_{j+1} e^{-sigma_s tau}` at the distance `tau` from the final time. It is active during the last `tau_1 = sigma_s^{-1} log Q_{j+1} >= c kappa l^2` units of `s`.
*Before* `tau_1` it is a passive scalar and the almost periodic class is preserved. *After* `tau_1` its own instabilities (rate up to `.06 Q_{j+1}`) act everywhere along the strip, also where no approximate solution is known. The difference of the solution and its translate by one period satisfies a linear equation whose coefficient is the gradient of the *true* `q_{j+1}`, for which there is no bound outside the box of strip `j+1`. Only the size `a_{j+1}/a_j` of the field remains, with arbitrary dependence on `X`. The fast wave numbers of strip `j` then grow by up to `exp(.06 tau_1) = exp(c kappa l^2)`.
Would a base profile without fast unstable wave numbers help? For even profiles made of two or three pairs of fronts the largest growth rate, divided by the shear `U'(0)`, was at least `.072` and `.067` in a numerical minimization (`.0995` for one pair). I found none.

**Repair (hybrid).** The claim in Section 2 of the sketch, that coefficients cannot be prescribed at the final time when there is dissipation, is not correct. Prescribe the growing components at the final time as in N169, but realize the corrections by *initial data* `sum c_k E_k` with explicit smooth `E_k`; nothing is solved backwards at high frequency.
- For a wave number `k` that has to be prescribed (`sigma_f(k) > h`): damping before the instability sets in `G_j(k) <= C G_j`; growth afterwards `int sigma_k ds >= c (mu^2 + (1-k))^{3/2} Q_j` near `k = 1` and `>= c k^{1/2} Q_j` for small `k >= mu^2`. Both are `>= 4 G_j` by (B). So a correction needed at a late time is multiplied by `exp(G_j(k) - int sigma_k) << 1` at time 0.
- A source that acts after the growth has reached `e^{2 G_j}` may be as large as a small negative power of `e^l`. This covers all sources of the last interval, in particular the uncontrolled field of strip `j+1`.
- A source that acts earlier must be `<= e^{-2 G_j}` at these wave numbers. At those times the younger strips are still straight, so this is a statement about structure, not about size (item (Y) in Section 6).

## 4. (K3): which labels are compressed

Near the origin the flow of strip `j` is `X' = Y, Y' = r(s) sin X` (units of its width, `k = U'(0) = 1`), `r = r_0 e^{2 mu s}`, `s <= 0`, `l = sqrt(r_0)/mu`. Follow a horizontal line `Y = y` from `s = -infinity` and let `d(y)` be the distance from the origin at which it meets the `Y`-axis at `s = 0`.
- For `|y| << mu` the problem is linear: `d = y/I_0(l)`, compression by about `e^l`.
- For `mu << y < c sqrt(r_0)` the line moves with speed `y` until the eye `|Y| <= 2 sqrt(r)` has grown to this height; by adiabatic invariance this happens when `y = (4/pi) mu xi`, `xi = sqrt(r)/mu`. After that it is compressed by the remaining stretching only: `d ~ 2 mu sqrt(l xi) e^{-(l - xi)}`.
- For `y > (4/pi) sqrt(r_0)` it is not compressed.

(A model computation for `l = 20, 40` agrees: for `xi = 4, 8, 16` it gives `y/mu = 6.27, 11.8, 22.4`; the formula gives `5.1, 10.2, 20.4`.)
In N169 `w_{j+1}/w_j = exp(-sqrt{l})`, far below `mu`, so this plays no role there.
With dissipation: strip `j` has to survive a time `t_1 > 0` (the time that the first strip needs) at its initial width, so `w_j >= c (t_1/L_j)^{(1-2 alpha)/(2 alpha)}`. By (A) and (C), `L_j` grows at most like `C(alpha)^j`. So `w_{j+1}/w_j` is bounded below by a constant on average, while `mu <= C/l_j^2 -> 0`.
Without a new idea the cascade stops at `log L_j ~ C(alpha)`: from `w_{j+1} <= C w_j/l_j^2` and `l_j >= c alpha L_j` one gets `log(1/w_j) >= c_alpha (log L_j)^2`, against `log(1/w_j) <= (1/2 alpha) log L_j + C`.

**Repair (gradual capture).** Two labels `y > y'` in the range `mu << y < c sqrt(r_0)` are compressed by factors whose quotient is about `exp((pi/4)(y - y')/mu)`. So the wave of strip `i` itself separates the strips `i+1` and `i+2`, if the fronts of strip `i+1` sit at `xi = 2 log l + O(log log l)` and those of the later strips at `xi = xi_* = O(1)`. After stage `i` the ratio of the widths of the strips `i+2` and `i+1` is about `log l/l^2`, which is what stage `i+1` needs.
This can be done in the same way in every stage. The later strips then have to accumulate: in stage `i` all strips `j >= i+2` have their fronts near the boundary of one common core `|y| <= (4/pi) mu xi_*`, and in each stage the relative gap between the front of strip `j` and the core grows by a factor `<= C_*` (about `1 + xi_*`), until it is `O(1)` in stage `j-3` and `log l` in stage `j-1`. So at time 0 *all strips have comparable widths*; what separates them is the thickness `x_j ~ C_*^{-j}` of their fronts, which accumulate at the two lines `|z_2| = w_infinity`. The data near these lines look like `const - exp(-(|z_2| - w_infinity)_+^{-sigma})`, `sigma = log q/log C_*`.
I iterated the label maps backwards numerically in the model (`q = 1.05`, 160 stages, `xi_* = 0.5`): the pattern closes up, with the rate `1.83` per stage.
(A constant ratio `w_{j+1}/w_j = gamma < 1` at time 0 does not fit a pattern in which all stages are alike. It would need stages of different kinds.)
Price: every strip lies in the nonlinear region of the flow of the preceding strips. Its profile at time 0 has to be computed from the flow map, and the plateau of strip `j` has to be flat right up to its own fronts.

## 5. No parameters work in the geometry of N169

Assume: (a) all strips are present at time 0 with widths `w_j`; (b) each strip carries one growing wave with `r_0 <= C mu`; (c) strip `j` stays, during its active time `s ~ Q_j`, in the linear part of the flow of strip `j-1`, hence `Q_j <= R_{j-1}/R_{j-2}`; (d) the wave of strip `j` is present at time 0, hence `G_j ~ R_{j-1}^{4 alpha} <= C Q_j L_j^C`; (e) strip `j+1` survives the compression by strip `j`, hence `R_j^{2 alpha} <= C H_j L_j^C`; (f) strip `j+1` lies in the linear label region of strip `j`, hence `w_{j+1} <= C w_j/l_j^2`.
From (c), (d): `l_{j-1} >= 4 alpha L_{j-1} - C log L_j`. From (c), (e): `H_j <= R_{j-1}` and `L_j <= (1/2 alpha)(L_{j-1} + C log L_j)`. So `L_j` grows exactly exponentially in `j`, and (f) contradicts the survival of the strips, as in Section 4. The cascade has boundedly many steps, `log L_j <= C(alpha)`.
For a dissipation `m(Lambda)` in place of `Lambda^{2 alpha}` the same six conditions are compatible if `m` grows more slowly than every power, for example like a power of the logarithm. For those the obstacle is (K1).
*(K1) with the parameters of N169* (`L_{j+1} = L_j^{5/4}`, `w_{j+1} = exp(-sqrt{L_j})`, `a_{j+1}/a_j = Q_{j+1} (w_{j+1}/w_j) e^{-c L_j}`) is violated by *every* non-constant symbol, also a bounded one. Example: `m(Lambda) = 1 - (1 - Delta)^{-1}`. The plateau of strip `j` gets curvature at the rate `a_j`. During the action of strip `j+1` (time about `L_{j+1}^C/H_j`) the variation across the label width of strip `j+1` changes by `a_j w_{j+1}^2 L_{j+1}^C/H_j`, and `a_{j+1}` is smaller than this by the factor `e^{-c L_j + O(sqrt{L_j})}`. This change happens while strip `j+1` acts, so it cannot be compensated in the data. So the cascade of N169 uses the exact conservation of `theta` along trajectories in an essential way. The exponents of the repaired regime (`H_j >= e^{2 l_{j+1}}`, `l_{j+1} = log(R_{j+1}/R_j)`) are needed for any dissipation at all.

## 6. What is missing after the repairs

- (P) *Preparation.* For every `j` the data have to be such that at the start of the active time of strip `j` the solution near the origin is `const + a_j b(Y) + (prescribed tiny waves)` up to a factor `1 + O(e^{-C l})`. Before that time strip `j` has passed the nonlinear label maps of all stages `< j`; for `j` large it is strongly diffused (exponent `L_j^{eps}`) during the first stages. The profile at time 0 is a function-valued unknown.
- (Y) *Younger strips before the last interval.* Their field at the fronts of strip `j` has to be (slow in `X`) + `O(e^{-2 G_j})`.
- (S) *One strip.* Proposition 2.1 of N169 with the weight `exp(-min(Gamma, h(s_e - s)))`, `Gamma = 2 G_j`, instead of `alpha L`; with `S = K log Q/h` instead of `(log Q)^2/h`; with prescribed coefficients realized at the start of the interval; the dissipation enters only as an additional given field if one writes `q_j = q_j^{tr} + Upsilon_j`, where `q_j^{tr}` is transported by the full velocity and `(partial_t + u.grad) Upsilon_j = -Lambda^{2 alpha} q_j`.
- (C) *Comparison and fixed point*, Sections 4 and 5 of N169 with (Y), (P) and local regularity of the true solution in the boxes.

## 7. A reduction that is proved

**Lemma R.** Let `0 < alpha < 1/2`, `m >= 3` an integer. Suppose that every mean-zero `theta_0` in `C^infty(T^2)` has a global smooth solution of `theta_t + u.grad theta + Lambda^{2 alpha} theta = 0`. Then for all `A, T`
`sup { ||theta(t)||_{H^m} : 0 <= t <= T, theta_0 in C^infty, mean zero, ||theta_0||_{H^m} <= A } < infinity.`

*Proof.* Energy estimate: `d/dt ||theta||_{H^m}^2 + 2 ||Lambda^alpha theta||_{H^m}^2 <= C_m ||theta||_{H^m}^3` (commutator estimate; `H^{m-1}` embeds in `L^infty` for `m >= 3`). So there is `tau = tau(A, m) in (0, T)` with `||theta(t)||_{H^m} <= 2A` on `[0, tau]`, and `int_0^tau ||theta||_{H^{m+alpha}}^2 dt <= C(A)`. Hence some `t_1 in [0, tau/2]` has `||theta(t_1)||_{H^{m+alpha}} <= C(A)`. At order `s > m` the right side of the energy estimate is `C_s ||theta||_{H^m} ||theta||_{H^s}^2`. Repeating the argument at the orders `m + alpha, m + 2 alpha, ...` on successive subintervals of `[0, tau]` gives `||theta(tau)||_{H^{m+2}} <= C'(A)`.
Suppose the supremum is infinite: there are data `theta_0^n` with `||theta_0^n||_{H^m} <= A` and `sup_{[0,T]} ||theta^n||_{H^m} -> infinity`. For large `n` the supremum is attained after `tau`. The functions `theta^n(tau)` are bounded in `H^{m+2}`; a subsequence converges in `H^{m+1}` to some `phi in H^{m+2}`.
The solution `Phi` with datum `phi` exists for a short time and is smooth for positive times; by hypothesis, applied to the smooth datum `Phi(t)` for a small `t > 0`, it is global. On `[0,T]` it is bounded in `H^{m+1}`: near 0 by the local theory, later because it is smooth.
The difference `f = theta^n(tau + .) - Phi` satisfies `d/dt ||f||_{H^m} <= C (||Phi||_{H^{m+1}} + ||f||_{H^m}) ||f||_{H^m}` and `||f(0)||_{H^m} -> 0`. So `sup_{[0,T]} ||f||_{H^m} -> 0`, which bounds `theta^n` in `H^m`. Contradiction. QED

*Use.* To get a singularity for a given `alpha > 0` it is enough to construct *finite* cascades: for every `J` a datum with `J` strips, bounded in `H^3` uniformly in `J`, whose solution, if it is smooth on `[0,T]`, has `||grad theta|| >= c H_J` at some time `<= T`. No infinite sum of strips and no limit `j -> infinity` in the fixed point theorem are needed. (The equivalence of regularity and a priori bounds is standard for equations with smoothing; compare the work of T. Tao on the periodic Navier-Stokes equations.)
