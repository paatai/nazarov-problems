Curated by Paata Ivanisvili

# N164: skeleton of what can be proved now, and what is missing for the full problem

22 December 2026, 03:05 PT; note added 04:30 PT. Status: this was the plan. The proof of Theorem 1 and the final form of all statements and constants are in `constructor_A.md` (some constants differ from the ones below). Nothing in the present file is claimed as proved here.

`KILLTESTS.md` shows that the plan of `SKETCH.md` (unforced problem) dies as written, and that its repair needs several long new propositions. All serious obstacles come from one source: every strip has to be present at time 0, so it must survive the dissipation, and it must keep its structure through all earlier stages.
A force removes this: strips and waves can be inserted late, and small errors of localization can be absorbed. The resulting theorem is the analogue for SQG of the theorem of D. Cordoba, L. Martinez-Zoroa and F. Zheng for hypodissipative Navier-Stokes (Arch. Ration. Mech. Anal. 250 (2026), 38; arXiv:2407.06776). I found no such result for SQG: forced generalized SQG with a more singular velocity, without dissipation, is in arXiv:2608.17192.

## 1. Main theorem (target of today)

Notation: `T^2 = (R/2 pi Z)^2`, `Lambda = (-Delta)^{1/2}`, `U = grad^perp Lambda^{-1}`, `grad^perp = (-d_2, d_1)`.

**Theorem 1.** There is `alpha_0 > 0` such that for every `alpha in (0, alpha_0)` there are `T > 0`, `eps > 0` and
`theta in C^infty([0,T) x T^2)`, `f in C^infty([0,T) x T^2) cap C([0,T]; C^{1,eps}(T^2))`, both even in `x`, with
`theta_t + U theta . grad theta + Lambda^{2 alpha} theta = f` on `[0,T)`, and `int_0^T ||grad theta(t)||_infty dt = infinity`.

With `f in C([0,T]; C^{1,eps})` the equation is well posed in `C^{1,eps}`, and a solution can be continued as long as `int ||grad theta||_infty dt` is finite. So the singularity is not put in by the force.
The unforced problem N164 stays open.

## 2. The construction in one paragraph

`theta = sum_j theta_j`. Strip `j` has amplitude `a_j`, width `delta_j(t)`, rate `nu_j = a_j/delta_j <= H_j`, `H_j -> infinity`. Near the origin it moves in the linear flow of the strips `< j`, which stretches it by a factor `R_j >= H_j^6` between its insertion and the final time `T`. When it is inserted, `a_j w_j^{-1-eps} H_j <= H_j^{-3}`; at time `T` its gradient is `H_j`. During the last `S_j` units of its own time it carries the slowly growing wave of N169, inserted with amplitude `H_j^{-8}`. This wave stretches the strips `> j`. Each `theta_j` is an explicit approximate solution with relative error `<= H_j^{-5}`; the force is the error.

## 3. Parameters

| Symbol | Value | Condition used |
|---|---|---|
| `h_j`, `H_j` | `h_j = h_1 (1+w)^{j-1}`, `H_j = e^{h_j}` (`w` = small fixed number, called `varpi` below) | |
| `Q_j = H_j/H_{j-1}` | `e^{varpi h_{j-1}}` | `L_j^C << Q_j` |
| `L_j` | `K_1 varpi h_j` | stretching by strip `j` is `e^{c L_j}...e^{C L_j}`, a fixed power of `Q_j` |
| `mu_j, r_{0,j}, h` | `L_j^{-12}, L_j^{-22}, lambda_f mu_j` | as in N169 |
| `S_j` | `8 h_j/h` , at most `L_j^{14}` | wave inserted with amplitude `<= H_j^{-8}` |
| `D_j` | `H_j^8` | errors of truncation `D_j^{-1} log D_j` |
| `I_j` | `[T - tau L_j^{12}/H_j, T]` | strip `j` stretches at the rate `H_j/L_j^{11}` |
| `i(j)` | largest `i < j` with `h_i <= h_j/2` (or 1) | strip `j` is inserted at the start of `I_{i(j)}` |
| `R_j` | in `[H_j^6, H_j^{C_1}]` for `j >= j_0` | `C_1` does not depend on `varpi` |
| `w_j` (width at insertion) | `delta_{j-1}(T) H_j^{-C_3}` | strip `j` stays in the linear part of the flow of the strips `< j` |
| `delta_j(T)^{-1}` | `<= exp(C_4 h_j/varpi)` | |
| `alpha`, `eps` | `<= c varpi` | `delta_j^{-2 alpha} + delta_j^{-eps} <= H_j^{1/100}` |
| `eps_*` | `H_j^{-1/3}` | bounds the total dissipation of strip `j`, since it is inserted at time `T - L^{12}/H_{i(j)}`, `H_{i(j)} >= H_j^{0.45}` |

Order of choices: constants of the shear; `tau`; `K_1`; `C_1`; `C_3`; number `k` of derivatives and the constants `K_k`; `varpi`; `alpha_0`, `eps`; `h_1`.

**Kill tests for this scheme.** (1) *Survival:* total dissipation of strip `j` is `<= H_j^{-1/3}`. (2) *Damping of the wave:* it is inserted on the last interval; none. (3) *Fast wave numbers:* the approximate solution is exactly periodic in the variable of the wave, so only the wave number 1 grows; the errors go into the force and are never amplified. (4) *Flat plateau:* the strips are thin (`w_{j+1}/w_j` is a negative power of `H_j`), so the curvature of the older plateau is harmless; its size is `H_j^{-1/3} e^{C L_j}`, `e^{C L_j} = H_j^{C K_1 varpi}`. (5) *Width of the compressed region:* thin strips. (6) *Smoothness of the force:* `C^{1,eps}` norm of the contribution of strip `j` is `<= nu_j^2 delta_j^{-eps} x (relative error) <= H_j^{2.01 - 5}`.

## 4. Propositions

**(Q) Quoted from N169** (L. Silvestre's manuscript; numbers of its sections): Lemma 6.1 (variation of the graph equation), Lemma 6.2 and Remark 6.3 (kernels), Lemmas 7.1, 7.2 and Corollary 7.3 (linearization at the shear), Section 8.1 and Lemma 8.1 (sign of the perturbation, approximate wave), and the arguments of Proposition 10.2 and Section 11.2 for period one. The exact numbers are checked in the final text.

**Proposition 2 (one strip on the cylinder).** `b` = profile of N169, `x in R/2 pi Z`, `Y in R`, `grad_lambda = (lambda d_x, d_Y)`, `V_lambda = grad_lambda^perp (-Delta_lambda)^{-1/2}`, `r(s) = L^{-22} e^{hs}`. For every `k` there is `K_k` such that for `L >= L(k)` the following holds. Let `1 <= S <= L^{14}`; `lambda, B, e` smooth on `[-S,0]`, `|lambda - lambda_f| + |B| <= L^{-A(k)}`, `0 <= e <= eps_*`, `eps_* <= e^{-K_k L}`; let `b~(s,Y)` solve `b~_s = -e(s) |D_Y|^{2 alpha} b~` with `b~(-S) = exp(-t_0 |D_Y|^{2 alpha}) b`, `0 <= t_0 <= eps_*`. Then there is a smooth `W(s,x,Y;a)`, `a in [0,1]`, even in `(x,Y)`, with
- (i) `W(.;0) = b~`;
- (ii) all derivatives of order `<= k` in `(x,Y)` and `<= 3` in `a` are bounded by `e^{K_k L} <Y>^{-1-2 alpha}`, with an additional factor `r(s)` if at least one derivative is in `x` or `a`;
- (iii) the error `E = W_s + lambda B Y W_x + V_lambda[W].grad_lambda W + e (-Delta_lambda)^alpha W` and its derivatives of the same orders are bounded by `eps_*^{16} e^{K_k L} r(s) <Y>^{-1-2 alpha}`;
- (iv) at `a = 1` the matrix `D_{X,Y} V_lambda[W](0)`, `x = lambda X`, is `((A, B'), (Z, -A))` with `c <= B' <= C`, `|A| <= C r(s)`, `c r(s) <= Z <= C r(s)`; for every `a` the entry `B'` is in `[c, C]`.

*Proof plan.* Write `W = theta_Z + Y'` with a graph part `theta_Z` that is transported by the full velocity and a small remainder. Step 1: linear estimate for the graph equation in the weight `e^{hs}` with loss `L^C` (N169, 10.2 for one period; `S <= L^{14}` is enough because the bound for the pair is `min(t, 1/mu)`). Step 2: exact wave without dissipation in the slowly varying linear flow, smooth in `a`. Step 3: 16 corrections for the dissipation; each gains `eps_* e^{K L}` and loses finitely many derivatives. The factor `e^{KL}` is the growth of derivatives of the flow map near the hyperbolic points.

**Lemma 3 (truncation).** Let `W` be as in Proposition 2 at a fixed `s`, `G(X,Y) = rho(X/L_1) rho(Y/D) W(lambda X, Y; A(X/D))`, `L_1 >= D^2`. Then in the plane, for derivatives of order `<= 2`, `V[G].grad G - rho rho (V_lambda[W].grad_lambda W)|_{a=A(X/D)}` and the corresponding difference for `(-Delta)^alpha` are `O(e^{2 K L} (log D)/D)`, also outside the support of `G` for the second one; and `D V[G](0) = D V_lambda[W(.;1)](0) + O(e^{KL} (log D)/D)`.

**Lemma 4 (stretching).** The frames, `R_j`, `w_j`, `a_j` and the functions `lambda_j, B_j, e_j` of strip `j` are determined by the strips `< j`, satisfy the hypotheses of Proposition 2 on the last `S_j` units of time, and
`e^{c L_j} <= |v_{j+1}(T)| <= e^{C L_j}` for the vector `v_{j+1}` tangent to strip `j+1` in the frame of strip `j`; on `I_j` the logarithmic rate is comparable to `H_j/L_j^{11}`. (N169, Lemma 3.1 with explicit strips instead of a comparison.)

**Proposition 5 (the force).** `f = theta_t + U theta . grad theta + Lambda^{2 alpha} theta` is the sum of the contributions: error of strip `j` in the linear flow of the strips `< j`; nonlinear part of the older velocity on strip `j`; velocity of the younger strips on strip `j`; insertion. The contribution of strip `j >= j_0` has `C^{1,eps}` norm `<= H_j^{-1}`, uniformly on `[0,T]`.

## 5. What is missing for the unforced problem

In the notation of `KILLTESTS.md`, Section 6: (P) preparation of all strips from time 0 through nonlinear label maps and strong diffusion; (Y) structure of the younger strips while the wave of strip `j` is still tiny; (S) the strip proposition with fast wave numbers and prescribed coefficients; (C) comparison with the true solution and a fixed point for function-valued unknowns. By Lemma R only finite cascades are needed. A force of the same kind but tending to zero with the number of strips would not help, because the stability constant of a hypothetical regular flow is not known in advance.
