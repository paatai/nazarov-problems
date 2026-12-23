Curated by Paata Ivanisvili

# N164: finite-time blow-up for the SQG equation with weak supercritical dissipation (plan, 22 December 2026, 00:30 PT)

**Aim.** There is `alpha_0 > 0` such that for every `0 < alpha < alpha_0` some `theta_0` in `C^infty(T^2)` has a finite maximal time for
`theta_t + u.grad theta + Lambda^{2 alpha} theta = 0`, `u = nabla^perp Lambda^{-1} theta`. This would be the first singularity for any `alpha > 0`.
Nothing here is proved. The numbers below are heuristics; test them first.

Starting point: the cascade of strips of L. Silvestre's manuscript (N169, `alpha = 0`), read twice for this project without a gap. Notation as there: strip `j` has
amplitude `a_j`, initial width `w_j`, final width `delta_j = w_j/R_{j-1}`, rate `H_j = a_j/delta_j`, `Q_j = H_j/H_{j-1}`; `R_j` is the total stretching at the origin after strip `j` has acted; `L_j ~ log R_j`.

## 1. Why the scenario is not excluded by a small power
Reading A of N169 says "the scenario dies for every alpha > 0". This is true for the parameters of the manuscript (`log H_j ~ (log L_j)^2`), not for the scenario.
Take instead `log R_j = q log R_{j-1}` with a constant `q > 1`, and `H_j = R_j^kappa`, `kappa = C_1 alpha`. Then:

* (A) *Strip `j+1` survives its compression by strip `j`:* total damping `~ (R_j/w_{j+1})^{2 alpha} / (sqrt(r_j) H_j) = R_j^{-(C_1-2) alpha}` up to logarithms. Small. Moreover it is smaller than any fixed negative power of `Q_{j+1} = R_j^{C_1 (q-1) alpha}` if `q-1` is small.
* (B) *The wave of strip `j` survives from time 0.* Its wave number at time 0 is `R_{j-1}^2/w_j`, so it loses the factor `exp(-G_j)`, `G_j = T (R_{j-1}^2/w_j)^{2 alpha} ~ R_{j-1}^{4 alpha}`. The near-marginal growth available before `T` is `exp(h^3 Q_j L^{C})`-like, so `C_1 (q-1) > 4` is enough.
* (C) *Room:* the box in which the older flow is linear has size `D_j ~ (R_{j-1}/R_{j-2}) = R_{j-1}^{1-1/q}` in units of `delta_j`; it must exceed `Q_j^{C_0}`, where `C_0` is the (large) number of powers lost in the strip problem. This is `alpha < c(q)/(C_0 C_1)`: the smallness of `alpha_0`.
* (D) *Stretching:* `mu = L_j^{-a}`, `r_0 = L_j^{2-2a}` as in N169; needs only `L_j = log R_j`.
* (E) *Time:* `sum L_j^C/H_j < infinity`.
* (F) *Finite smoothness is enough.* For `alpha > 0` a solution that starts in `H^m`, `m >= 2`, is `C^infty` for `t > 0` as long as it exists. So a datum in `H^m` with `T_* < infinity` gives a `C^infty` datum (restart at a small positive time). Hence `L_j/L_{j-1}` need not tend to infinity: this is what makes a constant `q` possible. Check: `a_j w_j^{-m}` and `a_j r_j(0) (R_{j-1}^2/w_j)^m` tend to 0.
* First strip: amplitude `A` large; after rescaling the dissipation has coefficient `1/A`.

## 2. The real new difficulty and the proposed way out
In N169 the unstable components (all wave numbers `0 < k < 1` grow faster than the wave) are prescribed at the final time and computed backwards; the corrections enter the data. With dissipation this is impossible: a correction needed at wave number `k ~ 1` and of size `R_j^{-c}` at a late time would have to be multiplied by `exp(+G_j)` at time 0.

**Idea: go forward only, in a class in which the dangerous wave numbers are never excited.** Relative to strip `j` everything is periodic in `X` with the period of its wave, up to slow modulations:
- the older strips and the far ends give fields that vary at scale `D_j` (X-frequencies near 0, with tails `exp(-D_j^{1/2})`, Gevrey kernels);
- the wave has frequencies near `+-1`, its harmonics are near the integers;
- the younger strips are, inside the box, passive horizontal lines carried by a periodic flow, so their velocity has X-frequencies near the integers too (their own waves have much larger frequencies `K_i`; these generate only `n + m K_i`).

So use a weight such as `exp((dist(k, Z)/eps)^{1/2})`, `eps = Q^C/D` (submultiplicative, hence a Banach algebra, invariant under multipliers in `k`), or, in physical space and local in boxes, iterated differences `Delta_P^n` over the period of the wave. Growth near the integers: near `0` the rate is `O(|k| log)`, total growth harmless since `eps Q^C << 1`; near `+-1` it is the near-marginal rate; `|k| >= 2` is stable. In the band away from the integers the growth `exp(C Q_j L^C)` is beaten by `exp(-(c/eps)^{1/2})` if `D_j >= Q_j^{C_0}`.
Then only finitely many scalars per strip have to be adjusted (amplitude of the wave and its wave number, so that `lambda_f` and `r_0` are right at time `T`): shooting by Brouwer / Poincare-Miranda or Schauder on a product of intervals.

Younger strips `i > j` in this class: up to the time `t_{i-1}` at which strip `i-1` starts to act, strip `i` is a passive scalar up to `R^{-c}`, so norms lose only powers of `R_i`; this is fine for `i - j <= C log R_{j-1}`; the strips beyond have amplitude below `exp(-R_{j-1}^c)` and do not matter. After `t_{i-1}` with `i >= j+2` the remaining time is `<< 1` in the units of strip `j`, so nothing can grow. For `i = j+1` the own growth `exp(C Q_{j+1} L^C)` is again beaten by the weight.

## 3. Other changes against N169
1. *Dissipation inside the box.* `Lambda^{2 alpha} q = Lambda^{2 alpha}_{loc} q + c_d q - k_far * q`. The last term comes from the true `q_j` and is a given slow source (treat it like `V_0`; constants in `theta` do not matter for the velocity). The local part has relative size `Q_j^{-P}`; good sign at top order. The weight `1/|b'|` of the energy in N169 (Section 7) is not preserved by dissipation: treat the term as a forcing in unweighted norms.
2. *Preparation at the start of stage `j-1`.* `w_j` can only decrease geometrically (`w_j = e^{-C_2 j}` or `(log R_{j-1})^{-A}`, `A < 1/(2 alpha)`), and `T w_j^{-2 alpha}` tends to infinity slowly, so the strip is damped by `exp(-C T w_j^{-2 alpha})` before it is needed. This is allowed as long as it is `>= a_j^{1/2}`: prescribe the strip as a nice (Gevrey) function of the labels at time `t_{j-1}` and solve backwards to time 0. For `2 alpha < s < 1` the backward equation is well posed in Gevrey classes with weight `exp(rho(t) |xi|^s)` (the commutator with a transport term costs only `rho |xi|^s`). The same for the wave, whose size at `t_{j-1}` is `exp(-2 G_j)`.
3. *Comparison with the true solution* (Section 4 of N169): the nested rectangles must also absorb the kernel of `Lambda^{2 alpha}`; hence the source in item 1. The older scalars are no longer constant in the box, but they enter only through the velocity.
4. *End.* If all data of the compact set had smooth solutions on `[0,T]`, the fixed point would give partial sums with velocity gradient `>= c H_j` at the origin (small disc omitted), while all partial sums solve one linear equation with a smooth velocity and are bounded in `C^2`.

## 4. Order of work
1. **Kill tests (first 60-90 minutes).** Go through (A)-(F) and Sections 2-3 as a hostile referee with real exponents, including: total growth in the band `eps < |k -+ 1| < 1/2`; whether the k = +-1 component forced by the younger strips is proportional to the wave amplitude; damping of the wave in the stages before `t_{j-1}`; the crossing of marginal stability forwards in time; compatibility of all exponents (write one table). If something kills the plan, write `NOTE.md` with the exact obstruction and stop, or repair it.
2. **Skeleton.** Main theorem, list of propositions with exact hypotheses and conclusions, parameter table. Mark which statements can be quoted from the N169 manuscript word for word (Sections 7 and 8, parts of 6, 9-12), which need changes, which are new.
3. **Proofs.** New parts in full. Quoted parts with exact reference; every changed estimate written out.

The claim depends on nothing unproved: results of the N169 manuscript that are used must be quoted with number and were checked twice by this project.
If the full result is out of reach, the following would still be worth recording: (i) a complete theorem conditional on one clearly stated proposition about a single strip; (ii) the same scheme for `alpha = 0` with forward evolution only (a second proof of N169).
