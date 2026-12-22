Curated by Paata Ivanisvili

# N164, plan of `SKETCH.md`: kill tests

Time: 22 December 2026, 00:10-02:40 PT. Literature search repeated first (arXiv, two preprint servers, web, four phrasings): since 14 December 2026 no claim of blow-up for
`theta_t + u.grad theta + Lambda^{2 alpha} theta = 0`, `alpha > 0`, was found. The two manuscripts for the plane treat `alpha = 0`.

Nothing below is a theorem except Lemma R in Section 5. "Dies" means: the argument proposed in the sketch cannot be completed; it does not mean that blow-up is false.

## 0. Result

1. **The plan as written dies at two places** (Sections 2 and 3):
   - (K1) *Parameters.* With `kappa = C_1 alpha` and a fixed `q > 1` the plateau of strip `j-1` is not flat enough. The curvature produced by the dissipation, compressed by the flow, is itself a strip of amplitude much larger than `a_j`. It becomes active first and strip `j` never acts.
   - (K2) *Forward evolution only.* Strip `j+1` leaves the almost periodic class when it becomes active, except in its own small box. From then on only `|a_{j+1} q_{j+1}| <= a_{j+1}` is known. This field excites the wave numbers `0 < k < 1` of strip `j`, and in the remaining time these grow by `exp(c alpha l^a)`, `a > 1`, `l = log(R_j/R_{j-1})`. This is far more than `a_j/a_{j+1} = e^{(1-kappa) l}`.
2. **(K1) can be repaired by another choice of exponents:** `kappa` a fixed small constant (not `~ alpha`) and `q = 1 + eta alpha`. Then all exponent tests are passed (table in Section 1). In this regime the dissipation acts on the active strip only with relative size `D_j^{-4}`, below everything that N169 has to resolve.
3. **(K2) can be repaired by a hybrid scheme:** the claim in Section 2 of the sketch that coefficients cannot be prescribed at the final time is not correct. A correction needed at wave number `k` at a late time has to be multiplied at time 0 by `exp(G_j(k) - int sigma_k)`, not by `exp(G_j)`, and `int sigma_k >= c mu^3 Q_j >> G_j` for all `k` that must be prescribed. Only sources that act *before* the growth has compensated `G_j` have to be tiny (`<= e^{-2 G_j}`), and at those times all strips `>= j` are still straight.
4. **What is left is not a matter of exponents.** Three propositions are needed that are not in N169 (Section 4): (E) the early phase, in which the strips have widths of comparable size and are strongly diffused; (Y) the younger strips during the growth phase of strip `j`; (S) the strip proposition with prescribed coefficients at time 0 and with a small dissipative field. I regard each of them as true and provable. Together with the changes in Sections 4, 5, 9-13 of N169 this is a proof of the length of the N169 manuscript.

## 1. Table of exponents

Base `X = R_{j-1}` (total stretching before strip `j` acts), `L = log X`, `w_j = L_j^{-A}`, `T` fixed, powers of `L` omitted. `C_0` = number of powers of `Q_j` lost in the strip problem (a constant that does not depend on `alpha`).

| Quantity | Formula | Sketch: `kappa = C_1 alpha`, `q` fixed | Repaired: `kappa` fixed, `q = 1 + eta alpha` |
|---|---|---|---|
| stretching by strip `j` | `R_j/R_{j-1}` | `X^{q-1}` | `X^{eta alpha}` |
| rate `H_j = R_j^kappa` | | `X^{q C_1 alpha}` | `X^{q kappa}` |
| `Q_j = H_j/H_{j-1}` | `X^{(q-1) kappa}` | `X^{(q-1) C_1 alpha}` | `X^{eta kappa alpha}` |
| final separation of scales `delta_{j-1}/delta_j` | `X^{1-1/q}` | `X^{1-1/q}` | `X^{eta alpha/q}` |
| box `D_j` (power `c_6 < 1` of the separation) | | `X^{c_6 (1-1/q)}` | `X^{c_6 eta alpha}` |
| amplitude ratio `a_j/a_{j-1}` | `X^{-(1-1/q)+(q-1) kappa}` | `X^{-(1-1/q)+O(alpha)}` | `X^{-eta alpha (1-kappa)}` |
| dissipation against the active strip `eps_j = delta_j^{-2 alpha}/H_j` | `X^{2 alpha - q kappa}` | `X^{-(q C_1-2) alpha}` | `X^{-(kappa - 2 alpha)}`, less than `D_j^{-4}` |
| damping of strip `j+1` during its compression | `R_j^{2 alpha - kappa}` | small if `C_1 > 2` | small |
| late curvature of the plateau of strip `j-1` | `R_{j-2}^{2 alpha - kappa}` | `X^{-(C_1-2) alpha/q}` | `X^{-(kappa-2 alpha)/q}` |
| damping exponent of the wave from time 0, `G_j` | `T (X^2/w_j)^{2 alpha}` | `X^{4 alpha}` | `X^{4 alpha}` |
| growth exponent available | `mu^3 Q_j` | `X^{(q-1) C_1 alpha}` | `X^{eta kappa alpha}` |
| diffusion of strip `j` before its compression | `T w_j^{-2 alpha}` | `L^{2 alpha A}` | `L^{2 alpha A}`, `2 alpha A ~ 2 log(3/gamma)/eta` |

| Test | Condition | Sketch | Repaired |
|---|---|---|---|
| (A) next strip survives | `kappa > 2 alpha` | yes | yes |
| (B) wave survives | `(q-1) kappa > 8 alpha` | `C_1 (q-1) > 8` | `eta > 8/kappa` |
| (C) room `D_j >= Q_j^{C_0}` | | `alpha < c/(C_0 C_1)` | `kappa < c_6/C_0` |
| (D) stretching | `mu = l^{-a}`, `r_0 = l^{2-2a}`, `l = log(R_j/R_{j-1})` | yes | yes |
| (E) time | `sum l^C/H_j < infinity` | yes | yes |
| (F) smooth data | `a_j w_j^{-m} -> 0`, waves `<= exp(-Q_j^{1/2})` | yes | yes |
| (G) flat plateau (missing in the sketch) | late curvature `<< a_j/a_{j-1}`: `(kappa - 2 alpha)/q > (1 - 1/q)(1 - q kappa)` | **no** | yes: `kappa > 2 eta alpha` |
| (H) dissipation below the resolution | `eps_j <= D_j^{-4}` | no (only `Q_j^{-P}`) | yes: `kappa > 6 eta alpha` |
| (I) widths `w_j/w_{j-1} = q^{-A} <= gamma/3` and `2 alpha A < 1` | | `log q > 2 alpha log(3/gamma)` | `eta > 2 log(3/gamma)` |
| (J) forward evolution after strip `j+1` is active | `c alpha l^a << l` | **no** | **no** (needs prescribed coefficients) |
| (K) prescribed coefficients are tiny at time 0 | `G_j << mu^3 Q_j` | same as (B) | same as (B) |

Order of the choices in the repaired regime: `C_0`, then `c_6`, then `kappa`, then `eta`, then `alpha_0`.

## 2. (K1): the plateau of the older strip

On `|Y| < 1` (units of the width of strip `j-1`) the profile `b` of N169 is constant, and `-Lambda^{2 alpha} b = c_0 + c_2 Y^2 + ...` with `c_2 != 0` of size `alpha`. The constant is harmless; the curvature is not.
In the labels of strip `j-1` the curvature is created mainly before the region near `Y = 0` is compressed. Its total is `eps' ~ alpha R_{j-2}^{2 alpha - kappa}` (damping during the compression by strip `j-2`; everything earlier has to be compensated in the data anyway, see (E)).
At the label scale of strip `j` this gives a variation `a_{j-1} eps' (w_j/w_{j-1})^2`, and `w_j/w_{j-1}` is a constant. Compare with `a_j = a_{j-1} (w_j/w_{j-1}) Q_j R_{j-2}/R_{j-1}`: one needs `eps' << Q_j R_{j-2}/R_{j-1}`.
With `kappa = C_1 alpha` and fixed `q` the left side is `X^{-O(alpha)}` and the right side `X^{-(1-1/q)+O(alpha)}`. So the test fails for every small `alpha`.
Consequence for the dynamics: the layer `|Y| <= y` of the plateau, compressed by `rho`, has the rate `H_{j-1} eps' y rho`; it exceeds `H_{j-1}` as soon as `rho > 1/eps' = X^{O(alpha)}`, long before `rho = X^{1-1/q}` is reached.
In N169 (`alpha = 0`) the plateau is exactly flat, so this effect does not occur there. The remark in the sketch that older scalars "enter only through the velocity" is correct, but the velocity produced by this curvature is the dominant one.
Repair: `q - 1 = eta alpha` small against `kappa`.

## 3. (K2): forward evolution only

Let `sigma_s = c sqrt(r_0)` be the strain rate of the wave of strip `j` in its own time `s`. In N169 the wave grows at the rate `mu`, and the stretching is `sqrt(r_0)/mu`; it must be at least `l = log(R_j/R_{j-1})`. The nonlinear theory needs `r_0 <= mu`. Hence `sigma_s <= C/l` for *every* choice of exponents, and `sigma_s = c l^{1-a}`, `a >= 2`.
Strip `j+1` has the rate `Q_{j+1} e^{-sigma_s tau}` at the distance `tau` from the final time. It is active during the last `tau_1 = sigma_s^{-1} log Q_{j+1} ~ kappa l^a` units of `s`.
*Before* `tau_1` it is a passive scalar and the almost periodic class is preserved; I see no problem there. *After* `tau_1` its own instabilities (rate up to `.06 Q_{j+1}`) act everywhere along the strip, also at points where no approximate solution is known. The difference of the solution and its translate by one period satisfies a linear equation whose coefficient is the gradient of the *true* `q_{j+1}`, for which there is no a priori bound outside the box of strip `j+1`. So the class is lost; only the size `a_{j+1}/a_j = e^{-(1-kappa) l}` of the field is known, with arbitrary dependence on `X`.
The fast wave numbers of strip `j` then grow by up to `exp(.06 tau_1) = exp(c kappa l^a)`, `a >= 2`. The product is not small.
What would save a forward scheme: a wave whose strain rate stays bounded from below, that is a nonlinear steady wave of fixed small amplitude (supercritical bifurcation at the end point of the band). Then `tau_1 <= C kappa l` and `kappa` small is enough. This needs the sign of the cubic coefficient and an adiabatic capture theorem for the passage through the bifurcation; neither is available.

I also looked for a base profile without fast unstable wave numbers. For even profiles made of two or three pairs of fronts the largest growth rate, divided by the shear `U'(0)`, is at least `.072` and `.067` in a numerical minimization (`.0995` for one pair). So a marginally stable even profile does not seem to exist. (Monotone profiles are stable, but then there is no amplification and no fixed hyperbolic point at the origin.)

**Repair (hybrid).** Prescribe the growing components at the final time as in N169, but realize the corrections by *initial data* `sum_k c_k E_k` with explicit smooth `E_k`, not by solving backwards. For a wave number `k` that has to be prescribed (`sigma_f(k) > h`, so `k >= l^{-6}`, `1-k >= 0`):
- damping before the instability sets in: `G_j(k) <= G_j`; growth afterwards: `int sigma_k ds >= c (mu^2 + (1-k))^{3/2} Q_j` near `k = 1`, `>= c k^{1/2} Q_j` for small `k`. Both are `>= 4 G_j` by (B).
- A source that acts after the growth has reached `e^{2 G_j}` may be as large as `X^{-c alpha}`: it is compensated by `c_k = O(e^{-G_j})`. This covers all sources on the last interval, in particular the uncontrolled field of strip `j+1`.
- A source that acts earlier must be `<= e^{-2 G_j}` at the wave numbers `k > l^{-6}`. At these times the wave of strip `j` is smaller than `e^{-2 G_j}`, the younger strips are straight, and the exterior fields are smooth on the scale `delta_j lambda_j^{-1/2}` with `lambda_j(t) = (X/g)^2`; Gevrey tails give `exp(-lambda_j^{1/4})`, which is enough as long as `lambda_j >= Q_j^{C}`.

## 4. What is missing after the repairs

**(E) Early phase.** At time 0 the widths satisfy only `w_j/w_{j-1} = const`: thinner strips would be destroyed, since `T w_j^{-2 alpha} <= log(1/a_j)` is necessary. So for a long time strip `j` does *not* lie in a large box in which the older flow is linear, which is the standing assumption of Sections 2, 4, 5 and 13.2 of N169. Moreover the diffusion of strip `j` in this phase is `L^{2 alpha A} >> 1`, so its datum has to be `exp(+L^{2 alpha A} |D|^{2 alpha})` of a nice profile, corrected for the nonlinear part of the older flow, with an accuracy better than `X^{-eta alpha}` (flatness of the plateau).
A way to do it: for every `j` separately work with the near kernel of radius `r_j(t) = delta_j lambda_j(t)^{-1/2}` and take everything farther away from the true solution. This field is smooth at the relevant wave numbers without any separation of scales, and the self-interaction of the strips `>= j` has total size `Q_j^{-C}` until `lambda_j = Q_j^{C}`. The datum of strip `j` is then a function-valued unknown, found by solving a linear advection-diffusion equation backwards in a Gevrey class of order `< 1/(2 alpha)`.
**(Y) Younger strips while the wave of strip `j` grows.** Since `q - 1` is small, `a_{j+1}/a_j = X^{-O(alpha)}` is much larger than the wave (`e^{-2 G_j}`) at the beginning of the growth phase. In N169 the ratio is `e^{-c L_j}`, below everything, and the field of the younger strips needs no structure. Here one has to prove that this field is (slow in `X`) + (size of the wave), up to the start of the last interval. This is a perturbation argument, because the younger strips are passive at that time, but it has to be done in coordinates that follow the lines vertically, for infinitely many strips and with dissipation.
**(S) One strip.** Proposition 2.1 of N169 with (i) the weight `exp(-min(Gamma, h(s_e - s)))`, `Gamma = 2 G_j`, instead of `alpha L`; (ii) `S = K log Q/h` instead of `(log Q)^2/h`; (iii) data at time 0 of the form `strip + wave + sum c_k E_k`, with a transmission estimate from time 0 through the stable interval to the crossing; (iv) an additional field of size `D^{-4}` from the dissipation. For (iv) use the exact splitting `q_j = q_j^{tr} + Upsilon_j`, where `q_j^{tr}` is transported by the full velocity and `(partial_t + u.grad) Upsilon_j = -Lambda^{2 alpha} q_j`: then the level set formulation of N169 survives and the dissipation enters only through the velocity of `Upsilon_j`.
**(C) Comparison and fixed point.** Section 4 of N169 with (Y) in the class of admissible fields; local regularity of the true solution in the boxes, to control `Lambda^{2 alpha} q_j`.

## 5. A reduction that is proved

**Lemma R.** Let `0 < alpha < 1/2`, `m >= 3` an integer. Suppose that every mean-zero `theta_0` in `C^infty(T^2)` has a global smooth solution of `theta_t + u.grad theta + Lambda^{2 alpha} theta = 0`. Then for all `A, T`
`sup { ||theta(t)||_{H^m} : 0 <= t <= T, theta_0 in C^infty, mean zero, ||theta_0||_{H^m} <= A } < infinity.`

*Proof.* Energy estimate: `d/dt ||theta||_{H^m}^2 + 2 ||Lambda^alpha theta||_{H^m}^2 <= C_m ||theta||_{H^m}^3` (commutator estimate, `H^{m-1}` in `L^infty` for `m >= 3`). So there is `tau = tau(A, m) in (0, T)` with `||theta(t)||_{H^m} <= 2A` on `[0, tau]`, and `int_0^tau ||theta||_{H^{m+alpha}}^2 dt <= C(A)`. Hence some `t_1 in [0, tau/2]` has `||theta(t_1)||_{H^{m+alpha}} <= C(A)`. Repeating the estimate at the orders `m + alpha, m + 2 alpha, ...` on successive subintervals of `[0, tau]` (at order `s > m` the right side is `C_s ||theta||_{H^m} ||theta||_{H^s}^2`) gives `||theta(tau)||_{H^{m+2}} <= C'(A)`.
Suppose the supremum is infinite: there are data `theta_0^n` with `||theta_0^n||_{H^m} <= A` and `sup_{[0,T]} ||theta^n||_{H^m} -> infinity`. The supremum is attained after `tau`. The functions `theta^n(tau)` are bounded in `H^{m+2}`; a subsequence converges in `H^{m+1}` to some `phi in H^{m+2}`.
The solution `Phi` with datum `phi` exists for a short time and is smooth for positive times; by hypothesis, applied to the smooth datum `Phi(t)` for small `t > 0`, it is global. On `[0,T]` it is bounded in `H^{m+1}`: near 0 by the local theory, later because it is smooth.
The difference `f = theta^n(tau + .) - Phi` satisfies `d/dt ||f||_{H^m} <= C (||Phi||_{H^{m+1}} + ||f||_{H^m}) ||f||_{H^m}` and `||f(0)||_{H^m} -> 0`. So `sup_{[0,T]} ||f||_{H^m} -> 0`, which bounds `theta^n` in `H^m`. Contradiction. QED

*Use.* To get a singularity for a given `alpha > 0` it is enough to construct *finite* cascades: for every `J` a datum with `J` strips, bounded in `H^3` uniformly in `J`, whose solution has `||grad theta|| >= c H_J` at some time `<= T`. No infinite sum of strips, no compact set of infinite sequences and no limit `j -> infinity` in the fixed point theorem are needed, and the number of scalar unknowns becomes finite (except for the profiles in (E)). This removes (F) of the sketch as well: data in `H^3` are enough.
