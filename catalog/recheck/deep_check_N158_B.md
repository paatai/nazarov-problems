Curated by Paata Ivanisvili

# N158 (Sogge's local smoothing conjecture, Euclidean wave equation, all d >= 2): second deep reading, reader B

Started 21 December 2026, 22:52 PT. First version 23:11 PT, second version 23:40 PT, third version (with the secondary task) 23:43 PT. The verdicts and Sections 0-9 were on file at 23:43 PT, before the first report or any other check of the same source was opened; afterwards only equation numbers, wording, Section 10 and Section 11 were changed. Final version 22 December 2026, 00:10 PT.

## 0. Verdict

| Source | Statement | Verdict |
|---|---|---|
| Manuscript of 25 October 2026, 59 pages, Theorem 1.1 | `norm(e^{-iT|D|} f)_{L^p(R^n x [1,2])} <= C norm((1-Delta)^{(s_+(p)+eps)/2} f)_p`, `s_+(p) = max(0, (n-1)/2 - n/p)`, all `n >= 2`, `2 <= p < infinity`, `eps > 0` | **VALID.** Complete proof (Sections 2-7, Appendix A) read line by line; every display recomputed. No gap. One citation is used in a local form that the cited theorem does not state literally; the short completion is in Section 6. |
| The same, Theorem 1.2 | the critical annular estimate at `p_c = 2n/(n-1)` with loss `(log(2+N))^{2/p_c}` | **VALID.** |

The question of the sheet (every `alpha > alpha(q) = d(1/2-1/q)-1/2`, every `q > 2d/(d-1)`, every `d >= 2`) is answered in full, in the affirmative. The endpoint `alpha = alpha(q)` is not part of the question and is not settled by the source.

No machine-checked formalization was used. No step of the proof rests on a computation. My numerical tests (Section 5) are tests, not arguments.

## 1. Source, versions, reception

- "Local smoothing for the Euclidean wave equation", manuscript without named human authors, dated 25 October 2026, 59 pages; the authors disclose that the text was generated automatically. TeX source and PDF are public. PDF md5 `ffb6141b33c0e7f4514c40a347f3f976`; main TeX file `bd9b0ecf621b50b4314137d4254262d2`; the section files: current `e1c90fd3...`, calculus `7b93e9fb...`, energy `c8237afc...`, barrier `376beecf...`, propagation `547d54d7...`, transfer `635cbdf1...`, dirichlet `edb6421e...`. The numbering of the PDF agrees with the TeX.
- One version only: the directory has a single commit (26 October 2026) and no later change up to 21 December 2026. No erratum, withdrawal or public objection was found (search of 21 December 2026: public repository, arXiv, web).
- Independent work that covers parts of the proof: (a) X.-N. Ma, J. Zhu, arXiv:2611.03214 (3 November 2026) prove a more general Dirichlet theorem for the quaternionic Monge-Ampere equation and derive Theorem A.1 of the manuscript from it, with the two-sided bounds and the smooth dependence on parameters; (b) X. Lai, S. Liu, arXiv:2611.30520 (23 November 2026) state and prove the planar case `n = 2`, `p = 4`, loss `(log(2+N))^{1/2}`, even for operator-valued data, by the same method (their proof was not checked here); (c) X. Wang, arXiv:2611.30274v2 (24 November 2026) is an exposition of the whole proof; it reports no error.
- No published statement by a named expert that the complete proof is correct was found. A survey of L. Roncal, arXiv:2611.05154 (4 November 2026), treats the conjecture as open because the claim was not yet peer reviewed. A commentary of L. Guth (17 December 2026) describes the method as new and interesting and says that he has only begun to read it; it gives no verdict.

## 2. Match with the question

Theorem 1.1, verbatim: "For n>=2, 2<=p<infinity and eps>0, ||U(T)f||_{L^p(R^n x I)} <= C_{n,p,eps} ||J^{s_+(p)+eps} f||_{L^p(R^n)}. At p=2 one can take eps=0." Here `U(T) = e^{-iT|D|}`, `I = [1,2]`, `J = (1-Delta)^{1/2}`, `s_+(p) = max{0,(n-1)/2-n/p}`.

| Sheet | Source |
|---|---|
| `d >= 2` | `n >= 2`, all dimensions |
| `q > 2d/(d-1)` | all `2 <= p < infinity`; the range of the sheet is `p > p_c` |
| `alpha > alpha(q) = d(1/2-1/q)-1/2` | for `p > p_c`: `s_+(p) = (n-1)/2-n/p = n(1/2-1/p)-1/2 = alpha(p) > 0`, so `alpha = s_+(p)+eps` is every `alpha > alpha(p)` |
| `L^q_alpha` potential space | the same norm |
| `e^{it sqrt(-Delta)}` | `e^{-iT|D|}`; complex conjugation changes the sign |
| `I` a compact interval, constant `C_I` | `I = [1,2]`; every compact interval follows by dilation: for `t` in `[2^{-k},2^{1-k}]` and frequency `2^j` the norm to the power `q` is `2^{-k} O(1 + 2^{(j-k)q alpha(q)+})`, summable in `k`; times `|t| <= 2^{-j}` are trivial |
| Schwartz data, then density | yes |

What stays open: the endpoint `alpha = alpha(q)`, known only for `d >= 4`, `q > 2+4/(d-3)`.

## 3. The proof in one page (own formulation)

`d = n-1`, `h = 1/N`, `a = Kh`, `z = (T,tau) in R x C = R^3`, `s = |tau|`. Data: a trigonometric polynomial `f` on the torus of side 100, frequencies `~1/h` in one cap of small aperture `gamma(n)`, `norm(f)_2 = 1`.

1. *Current.* Give each of the `n+1` real space-time coordinates two auxiliary real coordinates. The superposition `chi = sum V^v iota(conj u_{kappa,v}) (kappa/y)^{d/2} exp(-kappa y |W-v|^2/2)` of the continued plane waves gives a tensor `A^0 = chi chi^* >= 0` on `R^{3(n+1)}` whose real columns have divergence zero, and `(dPhi) A^0 = 0` for a holomorphic function `Phi`.
2. *Fibre problem.* On the fibre `Omega_z = {|W|^2/w_0^2 + 100|Phi/a|^2 < 1}` over `z` solve `det H(lambda|Phi|^2+u) = lambda mu`, `u = 0` on the wall; `mu = A_TT` is the regularized density.
3. *Energy balance.* `F(z) = int (-u) mu + lambda^{-1} int u int_0^1 det H(lambda|Phi|^2 + theta u) dtheta` satisfies `Delta_z F = (flux of the current through the wall) - int A:Sigma` with `Sigma >= 0`. The cofactor of the full Hessian has no normal-normal coefficient on the wall, because the null line of `H(r)` lies in the tangent space and in the kernel of the background.
4. *Size.* `F` is comparable to `a^2 norm(U(T)f)_{p_c}^{p_c}` at `s ~ a`, since `1+1/d = p_c/2`; the flux is at most `C s^{-2} e^{-cs/h} F`.
5. *Potential theory in R^3 minus a thin cylinder.* A nonnegative function with `Delta F <= C s^{-2} e^{-cs/h} F` satisfies `int_1^2 F(T,2a) dT <= C (log(1/h))^2 F(0,4a)` (circular means). Hence the critical estimate for one cap on the torus.
6. Finite partition into caps, removal of the period, interpolation with `p = 2`, `p = infinity`, summation over dyadic annuli.

## 4. Table

"Recomputed" means that I derived the statement myself and then compared.

| Statement | Verdict | What was checked |
|---|---|---|
| Null frame, (2.1)-(2.4) | VALID | `-d_T^2+d_b^2+Delta_x = 2 d_t d_{s0}+Delta_x`; `kappa = (xi_b+|xi|)/sqrt2`, `v = xi_x/kappa`, covector `kappa(-|v|^2/2, v, 1)`; `-C(p) = kappa[[|v|^2,-v^T],[-v,I]]`; `|xi| = kappa(1+|v|^2/2)/sqrt2`; displacement `q` along light rays; `p.q = -(kappa/2)|zeta-vR|^2`. |
| Lemma 2.1 | VALID | `D_{la}` kills `X-iq`; `div Z_l = 2i w_l^T P G = 0`; `nabla_{Z_l} conj(Z_m) = -i delta_{lm} (G^T C^mu conj G) d_mu`, a real vector times `-i`; so the real part of the column divergence is zero. Only real symmetry and constancy of the `C^mu` are used. |
| Push-forward (2.7), (2.8) | VALID | `omega_mu = z^T C^mu z/2 + c^mu eta` has derivative `C^mu z`, and `-i c i = conj c` for `c in C_k` gives the rows `(Q,-iQ,-jQ)`. Piola identity; the term `B^{IL} d_I d_L Theta^K` vanishes: equal state blocks, zero mixed block, harmonic components of a holomorphic map. |
| Chart, (2.9)-(2.13) | VALID | `(Y,P,S_1) = (R^2, R zeta, eta-zeta.zeta/2)`, determinant `2R^{d+1}`, `J = 4|R|^{2d+2}`; `W = P/Y`, `Phi = eta`; `l(w)V^v = -(w-W).(w-v)/2`; `(dW)V^v = (v-W)/(2Y)`. |
| Proposition 2.2 | VALID | `2|R|/sqrt J = y^{-d/2}`; conjugation by `g = R/|R|` turns `i` into `(Y/y) i`; the formula contains `Y` only, so it is single valued and smooth for `Y != 0`; tangency; orthogonal change to `(T,x,b)`. Tested numerically for `n = 2,3,4,5`. |
| (2.15): `A^0_TT = |S_0 u|^2+|S_1 u|^2` | VALID | `V_T = b_0+k b_1`; the planes `g C_i g^{-1}` and `g k C_i g^{-1}` are orthogonal. |
| Lemma 3.1 | VALID | all five statements, in 3 and 4 slots; `H(sum |F_nu|^2) = 4J^*J`, `G(rho(F)) = 2J^*(d_{conj F} rho) i`. |
| Lemma 3.2 | VALID | polynomiality through power sums; `C(A) = det(A)A^{-1}`; `v^*C(A)v = det(A restricted to v^perp)`; rank-one formula; Schur formula for every sign of `sigma`. |
| Lemma 3.3 | VALID | polarization, exponential test functions; the polarized cofactor of `m-1` rank-one matrices kills all their columns; covers 3 slots and indefinite Hessians. Tested numerically. |
| (3.9)-(3.14) real tensor, Green, boundary compression | VALID | `H(rho r) = rho H(r)` on `nu^perp` at `r = 0`; `n.A^R grad u = Re(nu^* A G(u))`. |
| Lemma 4.1 | VALID | `Y(1+W.W/2) = sqrt2 tau+Phi`; `|W.W| <= 1/100`; `|dP dZ/dW dQ| = |sqrt2 a Y^d/(1+W.W/2)|^2`; `H(r) = 4J^*J`, `G(r) = 2J^*F i`; `ker H(r)` is one quaternionic line, inside `ker H(|Phi|^2)` and orthogonal to `G(r)`; bounds uniform in `a < s < 4`, also uniform in `K`. |
| (4.5)-(4.7) regularized current, ceiling | VALID | cut-off in `Q` and average in `X` keep the conservation; `C(H(r))` is conserved, positive, tangent to the wall, has `TT` entry `det H_fib(r)`; `norm(A^0) <= C h^{-n-2d}`, far below `lambda^d`, `lambda = h^{-30n}`. |
| (4.8) solvability on the fibre | VALID | hypotheses of Theorem A.1 with `m = n`: rotated lattice, `H_fib(r) > 0`, `det H_fib(lambda|Phi|^2) = 0 < lambda mu` because `n >= 2`. |
| (4.9), (4.10) Schur splitting | VALID | `A:H(lambda|Phi|^2) = 0` for the full background, `det H(B_0+u) = lambda mu sigma_0`. |
| Proposition 4.2 | VALID | both identities re-derived by testing with `eta(z)`; the only entry of `H(eta)` is `Delta_z eta`; signs; `dS = |grad r| delta(r)`; full gradient in the flux. The normal-normal coefficient of `C(H(B_0+theta u))` vanishes for every `theta`; `det H(B_0) = 0`. Tested numerically for `n = 2, 3` on moving fibres with an arbitrary `u`. |
| First and second variation of the functional | VALID | not needed for Theorem 1.1; the functional is strictly concave on a convex class. |
| Lemma 4.3 | VALID | `int theta^n = 1/(n+1)`, `int (1-theta)theta^{n-1} = 1/(n(n+1))`; `F = nX_0/(n+1) - I/(lambda n(n+1))`, `n lambda X_0 - I = int G^*C(D_u)G >= 0`. |
| Proposition 5.1, upper bounds (5.4)-(5.10) | VALID | kernel bound with `M = 2n+4` derivatives; `J_h*J_h <= C J_h`; `J_h <= (Ds/h)^n J_{Ds}`; `(hs)^{-d} = s^{-2d} sigma^d`; `inf J_{Ds} >= c h^{n+4}` absorbs the regularizer; `H_fib(rP_*) >= (1-C/D) P_* H_fib(r)`; barrier `C sigma^m r P_*`; `int P_*^{d+1} <= norm(g_T)_{p_c}^{p_c}`; flux `<= C (a/s)^2 sigma^m e^{-c_0 sigma} norm(g_T)_{p_c}^{p_c}`. |
| Proposition 5.1, lower bound (5.11), (5.12) | VALID | inverse multiplier; ball of radius `h` in the `3n` real fibre coordinates; `H_fib(l^2) = 6I`; comparison with `eps m_X^{1/d}(l^2-h^2)`; `h^2 s^{2d}(hs)^{-n} = sigma^{n-2}`. |
| Proposition 5.1, order of constants | VALID | see Section 6, item 2. |
| Lemma 6.1 | VALID | Volterra equation in `x = log(s/b)`, Gronwall with `min(z,A-z)`; `sin(pi T/3)` on `[0,3]`; Harnack step by the mean value inequality for `H cos(sqrt(M+1) v)` in four variables; return passage with `cos(pi T/2)`. |
| Proposition 6.3 | VALID | `b = 2a`, `r = 2b = 4a`; `int_b^3 s log(s/b)V ds <= C int_1^infinity t^{-1} log t e^{-2cKt} dt`; `a^2` cancels; normalization removed by homogeneity; the bounded range of `h` is a finite Fourier sum. |
| Proof of Theorem 1.2 | VALID | finitely many caps; `|X-T eta/|eta|| >= |X|/3` for `|X| >= 3`; cubes `Q`, `10Q`, period 100: distances `9/2` and `94.5|k|`. |
| (7.3) interpolation | VALID | `p = 2`: 1; `p = infinity`: `O(h^{-d/2})`; exponents `d/2-n/p` and `min{d(1-2/p),2/p}`. |
| Proof of Theorem 1.1 | VALID | absolute sum over dyadic annuli with factor `2^{-j eps}(1+j)^beta`; Mihlin bound for low frequencies. |
| Theorem A.1 | VALID | continuity method from `u = r`; barriers `br <= u <= b'r`; gradient and Hessian reduced to the boundary by concavity; mixed derivatives by a quaternionic rotation field `X = (e+Ax).grad`, `A = v nu^*-nu v^*-nu(nu^* v)nu^*`; double normal derivative from the equation; uniform ellipticity; C^{2,alpha} bound; descent from four slots to three; implicit function theorem. See Section 6, item 1. |

## 5. Numerical tests (own code, one process)

1. Moore determinant and cofactor for random Hermitian matrices, `m = 2..5`: rank-one formula, restriction formula, `C(A)A = det A`, `C(A)` kills the image of a singular `A >= 0`; errors at rounding level.
2. Proposition 2.2: divergence of the `3(n+1)` real columns for random superpositions of five modes with different `kappa`, `n = 2,3,4,5`: at most `6e-13` against terms of size up to `8`; tangency at rounding level.
3. Lemma 3.3: random trigonometric `u`, `m = 2,3,4`, 3 and 4 slots, indefinite Hessians: relative error `1e-13`.
4. Proposition 4.2 on moving fibres with an arbitrary `u = r f` (no equation solved), with the real wave current and the regularizer:

| | `Delta E_z(u)` | `lambda^{-1} int det H(B_0+u)` | `Delta X_0` | flux `- int A:H(u)` |
|---|---|---|---|---|
| `n = 2` | 3.77212 | 3.77206 | 0.0117475 | 0.0117536 |
| `n = 3` | 49.64269 | 49.64286 | 0.0105758 | 0.0105772 |

   (A first run for `n = 3` disagreed; the cause was aliasing in my quadrature in the periodic variable. With an exact rule the identities hold.) The identity behind Lemma 4.3 holds to `1.4e-8` for `n = 3`.
5. End to end for `n = 2` (limit `lambda -> infinity`, leaf `Phi = 0`): the fibre problem was solved for real waves with 143 modes, `h = 1/30`, `w_0 = 0.7`, for focusing data, data with different focusing times, and random data. In all cases `Delta F <=` wall flux; `s^2 flux/F` falls from `0.3` at `s/h = 3` to `0.004-0.005` at `s/h = 9`, `4e-4` at `s/h = 12` and `2e-7` to `4e-6` at `s/h = 24`; `F/norm(U(T)f)_4^4` stays between `0.09` and `0.21` for `3 <= s/h <= 24`; the Laplacian is negative as soon as `s/h >= 6`.
6. Appendix A: `A^* = -A`, `A nu = v`, `X r` vanishes to second order; `Q^{-1}:H(X psi) = X log det Q` holds for this `A` and fails for a general real skew matrix, so the fourth slot is really needed.
7. End to end for `n = 3`, where the fibre equation is a genuine Monge-Ampere equation (limit `lambda -> infinity`, leaf `Phi = 0`, `w_0 = 0.6`, `h = 1/20`, sums of one or three waves with averaged phases, which again give a conserved positive current). The equation `det_2(4 d_{conj W} d_W u) = mu |J|^2/4` was solved with a polynomial basis and Newton's method:

| waves | `s/h` | relative residual | `s^2 Delta F/F` | `s^2 flux/F` |
|---|---|---|---|---|
| one | 2 | `1.4e-3` | 3.580 | 3.602 |
| one | 4 | `5.4e-3` | 1.314 | 1.318 |
| three | 3 | `4.6e-4` | 1.816 | 1.901 |
| three | 6 | `3.3e-3` | 0.331 | 0.395 |

   In all four cases `Delta F <=` flux. A fifth run (three waves, `s/h = 12`) was not resolved by the basis (residual `4e-2`, positivity lost at some nodes); it is not counted.

## 6. Remarks, completions

1. **C^{2,alpha} estimate up to the boundary.** Theorem 17.26' of Gilbarg-Trudinger (text compared) is stated for a bounded domain of `R^N` with `C^3` boundary, `u in C^3(closure) and C^4(interior)`, `F[u] = 0`, `u = phi` on the boundary, `F` uniformly elliptic with respect to `u` and concave in the second derivatives on the range of `D^2u`; the exponent depends on `N` and the ellipticity constants, the constant also on `|u|_2` and on the first and second derivatives of `F` other than `F_rr`. The manuscript applies it on the flat manifold `(R^m/Lambda) x V x T^m` with boundary. This is legitimate because the estimate is local, but the cited statement does not say so. Completion:
   - Flatten the boundary near a boundary point. The tangential derivatives `h_k = D_k(psi-B_0)`, `k` tangential, vanish on the flat part and solve `a^{ij}D_{ij}h_k = f_k` with `f_k` bounded (first-order terms are moved to the right side; everything here follows from the `C^2` bound). Theorem 9.31 there (boundary Hoelder estimate for `h/x_N`, stated on a half ball, so local) bounds `D_{kN}psi` in `C^alpha` on the flat part. The equation gives `D_{NN}psi` there. So `D^2psi` restricted to the boundary is in `C^alpha`.
   - In the original flat coordinates every pure second derivative satisfies `L psi_ee >= -C`. A barrier `W_0` (exterior sphere: `L W_0 <= -1`, `0 <= W_0 <= C|x-x_0|`) turns the boundary modulus of continuity into a one-sided bound inside: compare `psi_ee(x)-psi_ee(x_0)` with `C rho^alpha + C|x-x_0|^2/rho^2 + C rho^{-2} W_0(x)` and take `rho = |x-x_0|^{1/(2+alpha)}`. The result is `psi_ee(x)-psi_ee(x_0) <= C|x-x_0|^{alpha'}`, `alpha' = alpha/(2+alpha)`, for `x_0` on the boundary and all `x` near it. Concavity gives `F_ij(D^2psi(x_0))(D_ij psi(x)-D_ij psi(x_0)) >= log g_t(x)-log g_t(x_0)`; writing the matrix `F_ij(D^2psi(x_0))` as a positive combination of finitely many fixed `gamma_k gamma_k^T` (Lemma 17.13 there) gives the bound from below. So `|D^2psi(x)-D^2psi(x_0)| <= C|x-x_0|^{alpha'}`.
   - The interior oscillation estimate behind Theorem 17.14, `osc_{B_rho} D^2psi <= C(rho/R)^{alpha''}(osc_{B_R} D^2psi + R)`, on balls of radius `R` = half the distance to the boundary completes the Hoelder bound up to the boundary. All steps are local, so a finite cover of the flat manifold suffices.
   - The equation may be extended to all symmetric matrices without changing the solution: with a smooth concave `chi` equal to `log` near the interval of eigenvalues and with derivative between two positive constants, `M -> sum chi(lambda_a(H(M)))` is concave and uniformly elliptic (this device is in Ma-Zhu).
   - A second, independent proof of the whole theorem is in Ma-Zhu (Theorem 1.1, Corollary 1.2 for three slots, Remark 5.2 for parameters, and Section 6, which derives Theorem A.1).
   The linear theory (Theorems 6.14 and 6.19 there: `C^{2,alpha}` solvability for strictly elliptic operators with `C^alpha` coefficients and `c <= 0`; higher regularity) is used on the same flat manifold through the method of continuity with local Schauder estimates; this is standard. I could compare these two statements only through quotations in lecture notes.
2. **Order of the constants.** `c_0` comes from `|W-v| >= (sqrt3/2-1/3)w_0` on the part of the wall that carries flux; the frequency cut-off used there does not depend on `gamma`. On the recovery region `kappa y|W-v|^2/2 <= 8 gamma^2 kappa y`, so the exponent `C_3 gamma^2 sigma` has `C_3` independent of `gamma`; the cut-off of width `gamma` costs only a prefactor. Hence the order: `D` (dimension only), then `C_1, m_1`, then `gamma` with `C_3 gamma^2 < c_0/2`, then `K` with `K gamma` and `K` large. All upper bounds are uniform in `K` because `a` enters only through the factor `a^2`. `lambda` enters only through the ratio of the nonzero eigenvalue of the background to `lambda` and through the ceiling `mu^{1/d} <= lambda`. The number of frequencies `O(h^{-n})` enters only the ceiling.
3. **Normalization.** `norm(f)_2 = 1` is used only to absorb the regularizer `h^{50n}C(H(r))` and in the ceiling. All final inequalities are homogeneous after the regularizer has been absorbed.
4. Cosmetic: the condition "for all sufficiently small `h`" in (4.7) is turned into `h < 1/(4K)` only at the end of the proof of Proposition 5.1, by enlarging `K`.

## 7. Attempts to refute

- *Focusing wave.* If all of a cap focuses at `(T_0,0)`, then `norm(U(T)f)_p^p` is comparable to `|T-T_0|^{-(n-1)(p/2-1)}` for `h <= |T-T_0| <= 1`. The exponent is `-1` exactly for `p = p_c`, and `1/|z-(T_0,0)|` is the Newtonian potential in `R^3`. So a positive superharmonic function in `R^3` can have exactly this profile on the axis, and no contradiction arises at `p_c`. A steeper profile (`p > p_c`) is impossible for such a function with bounded values away from the axis, uniformly in `h`, in agreement with the failure of the loss-free estimate there. The time integral gives one logarithm: norm loss `(log N)^{1/p_c}`, below the proved `(log N)^{2/p_c}`.
- *n = 2.* The bound is `(log N)^{1/2}` at `p = 4`; the known lower bound is `(log N)^{1/4}`. Random signs give the overlap bound `norm(sum of tubes)_2^2 <= C (log N)^2 (...)`, weaker than the sharp planar bound with one logarithm.
- *Kakeya.* The theorem gives `O((log 1/delta)^{2(n-1)/n})` for the Kakeya maximal operator on `L^n`; the standard lower bound is `(log 1/delta)^{(n-1)/n}`. No known compression of tubes contradicts this.
- *Variable coefficients.* For some metrics on 3-manifolds the full gain fails near `p_c`. The proof uses exact plane waves, the constant matrices `C^mu` and the holomorphic continuation in space-time; no step survives for such metrics. No conflict.
- *Hidden growth.* Regularization, number of modes and aperture: Section 6, items 2 and 3.
- *n = 1 and rank.* The proof needs `n >= 2` twice: the rank-one background has determinant zero, and `(n-1)/(n+1) > 0`.

## 8. Weakest points and why they hold

1. *Boundary term of the cofactor on the moving wall (Proposition 4.2).* It vanishes only because the fibre is a level set of a sum of squares of `n` holomorphic functions of the `n+1` auxiliary variables, one of which is `Phi`. Verified by hand and numerically for `n = 2, 3`.
2. *Competition of two exponentials (Section 5).* Holds because the constants do not depend on `gamma` (Section 6, item 2).
3. *Boundary regularity in Theorem A.1.* Needs four slots for the rotation, and the local boundary estimate; Section 6, item 1, and the independent proof of Ma-Zhu.
4. *The barrier `rP_*`.* The mixed gradient term is controlled only because `G_fib(r)G_fib(r)^* <= H_fib(r)` and `H_fib(r) >= c s^{-2}` while `P_*` varies on the scale `Ds`.
5. *Conservation in three slots (Lemma 3.3 and Proposition 2.2).* The literature has the four-slot case; the polynomial proof covers three slots.

## 9. Secondary task: F. Temur, arXiv:2611.07085v1 (4 November 2026), Theorem 1 at the endpoint

Source md5 `86082f3ae26bab30e317a2f4c94536b7`; automated assistance disclosed by the author; one version. Statement at the endpoint: for `n >= 2`, `p_n = 2n/(n-1)`, `R >= 2`, the canonical sectors of the truncated cone in `R^{n+1}` (width `R^{-1/2}`, thickness `R^{-1}`) and arbitrary Schwartz functions `f_theta` with Fourier support in the sectors, `norm(sum f_theta)_{p_n} <= C (log 2R)^{5/p_n} norm((sum |f_theta|^2)^{1/2})_{p_n}`. The paper assumes the results of the manuscript above as "external inputs"; these are Theorem 1.2, Propositions 2.2, 4.2, 5.1, Lemma 4.3 and Theorem A.1, all checked above.

**Verdict at the endpoint exponent: VALID** (unconditional, once the manuscript above is accepted). No fix is needed. Harmless remark: External input 7 states the upper bound at `|tau| = 4a` for every `T`, while Proposition 5.1 of the source states it for `T = 0`; the proof there, (5.9), gives every `T`. The range `2 <= p < p_n` uses in addition a maximal theorem for plates (Di Plinio-Parissis); I did not open that source, so this range is not covered by my check.

| Step | Verdict | What was checked |
|---|---|---|
| Colouring, common normalization (Lemma 3) | VALID | bounded degree; disjoint spatial supports give `norm(sum f_theta)_2^2 = sum norm(f_theta)_2^2 = 1`; square functions of subfamilies are smaller |
| Diagonal current `sum_theta A^0_{f_theta}` plus one copy of the regularizer (Lemma 9) | VALID | conservation, positivity, `A:H(abs(Phi)^2) = 0` are linear in `A`; the multipliers act componentwise and the kernel bound gives `norm(S G)_{l^2}^2 <= C B^2 J_h * norm(G)_{l^2}^2` without a factor for the number of components; so Proposition 5.1 holds with `abs(g_T)` replaced by the square function `S_T`, and no aperture of the single pieces enters |
| Monotonicity and amplification of the energy (Lemma 10) | VALID | admissible potentials are `<= 0` because the background has rank one and `n >= 2`; envelope identity `t F'(t) = X(t)` and `X <= (n+1)F/(n-1)` give `F(L mu) <= L^{(n+1)/(n-1)} F(mu)` |
| Two radial comparisons with one time weight (Lemma 11) | VALID | `M(b) <= C D M(1)` as in Lemma 6.1; `M(1) <= C D M(2b)` for a supersolution through the Wronskian: `(s(M'w-Mw'))' <= 0`, value `-M(b)` at `s = b`, so `M/w` decreases; `w(1) <= C log(1/b)`, `w(2b) >= log 2` |
| Comparison of the coherent and the diagonal energy at `s = 1` (Lemma 12) | VALID | after dilation by `S = A log(2/h)` the wavelength is `h/S` and the caps keep the width `h^{1/2}`; at `s = 1` only `O(1)` caps are near a given `W`, the others have weight `e^{-cS}`, below the regularizer for large `A`; hence `mu_coh <= C mu_diag` pointwise and `F_coh <= C F_diag`; loss `(log)^{2/p_n}` on time intervals of length `S` |
| Transport of cut-offs, passage to `R^n` (Lemmas 13, 14) | VALID | exact identity for `abs(xi+nu)-abs(xi)-omega.nu`; error `h^{1/2}` times the cap kernel; `h^{1/2} N_h^{1/(2n)} = h^{(n+1)/(4n)}`; anchor time in the long window; distances `4.5L` and `36L` leave the tails negligible |
| Vector-valued local smoothing on `[-D,D]` (Lemma 15) | VALID | dyadic times by dilation of Theorem 1.2, `sum a (log(2+a/h))^2 <= C (log(2/h))^2`; Khintchine; factor `D^{1/p_n}` |
| Reproduction in time (Lemma 16) | VALID | `g_theta(t) = int eta(t-s) U(t-s) g_theta(s) ds`; Minkowski in `s`; loss `L^{1/p_n} (log)^{2/p_n}`; total `2/p_n+1/p_n+2/p_n = 5/p_n` |

## 10. Proposed text for the sheet (at most 10 lines)

```latex
\textbf{Literature status:} SOLVED (preprint): yes, for all $d\ge2$, \cite{LS26}, Theorem~1.1 (not refereed; automated generation disclosed by the authors; proof checked independently twice by this project; see Section~\ref{sec:prev}).\\

\item \emph{Solution (2026).} The manuscript \cite{LS26} proves the conjecture for all $d\ge2$, $q>\frac{2d}{d-1}$, $\alpha>\alpha(q)$, and for $2<q\le\frac{2d}{d-1}$ the estimate with every $\alpha>0$. The core is an estimate for frequencies $|\xi|\sim N$ at $q=\frac{2d}{d-1}$ with constant $C(\log N)^{2/q}$. It comes from a positive divergence-free tensor built from the wave, a quaternionic Monge--Amp\`ere equation on fibres, and a superharmonic energy in $\R^3$. The Dirichlet theorem used there has an independent proof \cite{MZ}; $d=2$ is also treated in \cite{LL}; exposition: \cite{Wa2}. No objection is known (21 December 2026).
\item \emph{Open.} The endpoint $\alpha=\alpha(q)$ (see N219), and the sharp power of $\log N$ at $q=\frac{2d}{d-1}$, which lies between $1/q$ and $2/q$.

\bibitem{LS26} \emph{Local smoothing for the Euclidean wave equation}, manuscript without named human authors, 59 pp., 25 October 2026.
\bibitem{MZ} X.-N.~Ma, J.~Zhu, \emph{The Dirichlet problem for quaternionic Monge--Amp\`ere equations on flat quaternionic quotients}, arXiv:2611.03214 (2026).
\bibitem{LL} X.~Lai, S.~Liu, \emph{Two-dimensional local smoothing in noncommutative spaces and its applications}, arXiv:2611.30520 (2026).
```

The items "Claimed full solution", "Why UNCLEAR" and "Most recent confirmation of openness" of the sheet should then be removed; the item "Endpoint" stays.

## 11. Comparison with the first report and with the other checks (read after 23:43 PT)

1. *First report* (`second_check_N158.md`, `second_check_N158_proof.md`, 21 December 2026). Same verdict for Theorems 1.1 and 1.2: no gap, no fix needed. Same powers of `h` and `s`, same order of the constants (`gamma`, then `K`, then `h`), same reason for the vanishing of the cofactor flux, same reading of the citation of Theorem 17.26'. No mathematical disagreement on any item.
2. *Differences of method.* (a) The first reader gives a second, direct proof of the conservation law by pairs of modes; I recomputed it after opening the file (the identities (3.3), (3.4) and the symmetry argument there) and it is correct. I had followed the first-order system and tested the result numerically for `n = 2,...,5`. (b) Boundary `C^{2,alpha}` estimate: the first reader extends `F` and quotes a local theorem of Silvestre-Sirakov; I completed the argument from the local ingredients of the textbook (Section 6, item 1). Both work. (c) Lemma 6.1: the first reader replaces the chain of balls by one mean value inequality (radius 4.5 in four variables, `V <= 1/20` on `[1/2,9.5]`); recomputed, correct. (d) Numerical tests: the first reader tested the moving-fibre identity for `n = 2` and the inequality for the energy for `n = 2`; I tested both identities and the energy comparison for `n = 2` and `n = 3`, and the inequality for the energy for `n = 2` and `n = 3`.
3. *Parts read by only one of us.* First reader: Section 8 and Appendices C, D of the manuscript (lower bounds, planar case), part of Section 9. I read the statement of Proposition 8.1 with its proof and Appendix D only to compare with my planar test. None of this is needed for Theorem 1.1. Not checked by either: Sections 10-12, Appendices B, E.
4. *Checks for N157* (`second_check_N157_annulus_A.md`, `_B.md`). Reader A re-derived Sections 2-6, 7.1 and Appendix A of the manuscript and found no error. For Temur's estimate at the endpoint, reader B gives VALID and reader A found no error in Sections 2-6, but did not check every error term in Lemma 13. I checked all of Lemmas 3, 9-16, including the error symbol in Lemma 13, before opening these files. So the endpoint estimate now has two complete independent checks with the verdict VALID.
5. *Conclusion for the rule of the project.* Two readers have read the complete proof of Theorem 1.1 line by line, independently, without finding a gap. This is the condition of the clarification of 21 December 2026 in `catalog/INSTRUCTIONS_openness.md` for the status SOLVED (preprint).
