Curated by Paata Ivanisvili

# Large n: the inequalities behind hi248.py, hi_ind.py, joint.py, joint2.py, caps.py, avgtail.py

Notation of the text (Sections 15–16, 22–26 of arXiv:2612.41854v1). K = −K solves the equation and is not an ellipsoid. Balanced position of Section 16 (the text's maximizer, tr S = n):
t = ρ_K, I = ⟨t^(n−1)⟩, f = t^(n−1)/I, dμ = f dσ, X = √n θ, E_μ XX^T = Id, z = c/h_K = R f (section transform), ⟨z⟩ = 1, S = C_K, tr S = n, δ = −½ log det S ≥ 0,
A = e^(−a−δ), b = I/A ≥ 1, H = H_f = ⟨f log f⟩ ≤ a, p = (n/2) log⟨h_K²⟩ − log A. All of p, a, H refer to the same body in this one position.
T_i = trace-free part of E_μ X^(⊗i) (i even, T_2 = 0), e_i = |T_i|²/a, w_j = ℓ_j²⟨z_j²⟩/a, λ_j = ℓ_j/n, Q ≤ a ≤ P on a cell, L ≤ A^(1/n).

**Contradiction used in every program** (Prop. 17.1 and Section 23 of the text, re-derived): 1 ≤ y + log(1+0.965 r y)/(2r) for y = p/a, r = a/n (0.965 replaced by 2.92/3 for n ≥ 248). The left side is increasing in y, so an upper bound of p/a with "score" < 1 excludes the cell.

## 1. Scalar chain (hi248.py, hi_ind.py)

The printed steps of Sections 22, 24, 25 with own iteration, own meshes, ball arithmetic. Two changes:
- The parity constant K_e comes from the corrected test (`sec24_parity_error.py`), not from the printed one.
- The mixed determinant estimate of Section 25.3 is not used here.

## 2. Joint comparison (joint.py), used for n = 115–135

Variables: E_i = e_i/ē_i (i = 4,…,12; ē_i the bound of the scalar chain), the triple contractions τ_ijm = ⟨T_i,T_j,T_m⟩/a, a Gram matrix Ω, Fisher informations F_c on time cells, means of even slices, w_14 (all degrees ≥ 14), two support variables t_0, s_0, one cost θ. The program maximizes a linear bound of p/a under the following linear matrix inequalities. Each holds for the true values.

1. *Slices are Gram matrices.* D_ijk = a⁻¹E_μ⟨T_i[X^(i−k)],T_j[X^(j−k)]⟩ is a Gram matrix for fixed k, and D_iik ≤ A_(i−k) e_i, A_j = scalar bound of a j-th slice. The bounds A_4 and A_6 use the means of slices and hold only for tensors of order ≥ 6 and ≥ 8. For the full evaluation (k = 0, only in joint2.py) of T_4 and T_6 the larger constants A4f and A6f are used, with mean up to |T_4|² and |T_6|². (An earlier version used A_4, A_6 there; the runs for n ≤ 114 were repeated.) D_ijk is linear in e_i and τ_ijm (decomposition of a product of two harmonic forms, checked in `sec26_checks.py`; the part of degree 2 vanishes by balance).
2. *Contractions.* |τ_ijm| ≤ (flattening norm of one factor)·√(e_j e_m), as 2×2 matrices. Norms: T_4: 1|3 ≤ √A_3, 2|2 has spectrum in [−2,q_4], q_4 = max(2,A_2−2n/(n+2)); T_6: 1|5 ≤ √A_5'+5|T_4| (A_5' = bound for fifth-order evaluations of tensors of order 5), 2|4 ≤ √(A_2·A4f)+8√A_3, 3|3 ≤ max(A_3+18, 6+9q_4) (text, Section 26.3).
3. *Linear projections.* E_μ T_i[X^(i−1)]X^T = A_i+B_i, where A_i contracts T_i with T_i over i−1 indices and B_i = ((i−1)n/(n+2i−4))·(T_i contracted with T_(i−2) over i−2 indices). The inner products of all A_i, B_i form the Gram matrix Ω.
4. *Slice recurrence in matrix form.* The inequality of Section 24.2 holds for Σ_i λ_i T_i[X^(i−k)] for all real λ. So it is a matrix inequality in (i,j) with a common radial cutoff ℓ. For odd slices the mean is 0. For even slices of order ≥ 4 the mean is kept as a separate Gram matrix. For k = 1 also the version with H and the linear projection.
5. *Fisher information.* −d/ds⟨f_s log f_s⟩ = ⟨|∇f_s|²/f_s⟩, x = e^(−2ns). On each cell the Gram matrix of ∇log f_s/√n and of the fields x^(b_i+r) T_i[X^(i−1)] minus their projection to linear fields. The score is orthogonal to linear fields because f_s has no part of degree 2. ΣF_c ≤ 2H/a.
6. *Tails.* Σ_(j≥k) w_j ≤ tail bound of Section 25.1 for k = 10, 12, 14, nested.
7. *Support.* s_0 ≥ Q t_0²/n + (t_0−G_0)_+²/(nS_0) and tangents of G_0 ≥ t_0 b(s_0/t_0) (Section 26.8). The program has (t_0−G_0)² without the positive part. This is allowed: if t_0 < G_0 for the actual body, replace (t_0,s_0) by (G_0, QG_0²/n). This point satisfies all inequalities (b is convex and b(QG_0/n) ≤ 1), and the objective ξt_0−c_*s_0 does not decrease, because s_0 ≥ Qt_0²/n and ξt−c_*Qt²/n increases on [0,G_0].
8. *Determinant.* U(η min(d,1)) ≤ Yd²+Bdh+Xh²+Jdh²+Ph³+Ch⁴ for all real d, h (`rows.py`, every row proved), summed with the doubly stochastic overlap matrix of the eigenbases of D_S z and H_4; traces from Section 25.3; tr T_4⁴ ≤ (q_4−2) tr T_4³+2q_4|T_4|². θ is below every row cost.
9. *Final bound* of p/a as at the end of Section 26.8.

*Rigour.* The solver proposes dual matrices. They are made positive definite and this is proved by ball LDLᵀ. The bound is recomputed from them in ball arithmetic; the residual is multiplied by proved bounds of the variables. So solver errors can only make the bound worse.

## 3. Long rays restricted by isoperimetry (caps.py), used for n ≤ 114

Idea of Section 26.9 of the text, own version. Assume p/a ≤ u and n²⟨(z−1)²⟩/a ≤ V are already proved.
1. ⟨z^(−2)⟩ ≥ 1, so n log c ≤ p−a−δ ≤ (u−1)a and c ≤ c_+ := exp((u−1)Q/n) (P for Q if u > 1).
2. Let E_r = {t ≥ r}. A direction at distance d < π/2 from E_r has h_K ≥ r cos d, so z ≤ c_+/(r cos d).
3. Hence ∫ ψ(d(θ,E_r)) dσ ≤ ⟨(z−1)²⟩ ≤ V a/n² with ψ(d) = (1−c_+/(r cos d))_+². By Lévy's inequality σ(E_r) ≥ C(β) implies ∫ψ ≥ Σ_j (ψ(s_j)−ψ(s_(j+1))) C(β+s_j) =: S(β), C = measure of a cap. So S(β) > V a/n² gives σ(E_r) < C(β).
4. log C is concave, so S(β)/C(β) decreases in β. Therefore the bound for a = P, multiplied by a/P, holds for every a ≤ P, at every radius where it is nontrivial (< 1). In the first cell (from a = 0) only such radii are used. In the other cells the bound μ/a ≤ 1/Q is used as well.
5. f ≤ t^(n−1)/L^n and layer integration give bounds M_i of μ(t ≥ r_i) and of μ(t ≥ r_i)/a.

What the program does with this:
- *Truncated L² bound.* |T_i| = E_μ(1−1/f) U[X^i] for the unit tensor U = T_i/|T_i|, because U[X^i] has mean 0 under σ. With w = 1+η/f, Cauchy gives (e_i)_i ∈ the matrix inequality [[J(η)/a, e^T],[e, (D_ij0+η s_i e_i δ_ij)]] ⪰ 0, J(η) = E_μ(1−1/f)²/w, s_i = ⟨U[X^i]²⟩. J is bounded by (f−1)²/(f+η) ≤ C·(f log f−f+1) for f ≤ F_0 and by the tail M_i for f > F_0. The same with the kernel: Σ_(j≥k) w_j ≤ (J(η)/a)(T_k+η ω_k).
- *Radial linear programs.* Upper bounds of E_μF(t) over all laws of t with E(t³−t) = 0, E t(t²−1)² ≤ V_t, E φ(t)(t−1)² ≤ d_s, μ(t≤l) ≤ l^(n−1)/L^n, μ(t≥r_i) ≤ M_i. The bound is recomputed from the multipliers (weak duality), cell by cell.
- *Fourth cumulant.* The body with gauge (1−c)|·|_K+c|·|, c = 3/(n+2) or 3.3/(n+2), has an exponential law with fourth cumulant ≤ √(28.223n)·(norm of the covariance)² (Prop. 14.1). This bounds the trace-free part of E_μU_4X^(⊗4), and |E_μ(1−U_4)T_4[X⁴]| ≤ |T_4|·√(J_4(η)(A4f+ηs_4)). In joint2.py the same with D_440 as a variable.
- *Averaged tails (avgtail.py).* aΣ_(j≥k) w_j ≤ E_ξE_X B_k(X·ξ/√n), ξ, X independent with law μ, B_k the positive kernel of Section 25.1. For fixed ξ the inner integral is at most E φ(y²), y = marginal of the tilted law in direction ξ, φ(u) = e^(1.5u/n) g(u/(nl²)). φ″ ≥ 0 and φ‴ ≥ 0 (exact polynomial signs). Among even log-concave densities with the same second and fourth moment the density ∝ exp(−(|x|/s−r)_+) has the largest E φ: the difference has the signs +,−,+,− at most, and φ minus its interpolating quadratic in u has the sign of φ‴(u−u_1)(u−u_2)(u−u_3). The value increases with the standardized fourth moment M ∈ [9/5,6], because for the family with fixed variance the density difference has the signs −,+,−. Mean and standard deviation of M(ξ) over ξ ∼ μ are bounded by the fourth cumulant, |T_4| and A4f. A quadratic majorant of the value as a function of M (linear program, then verified on each step) gives the average. If the true mean of M is smaller than the bound used, replace M by M+const.
- *Extra matrix inequalities (joint2.py).* Slices with k = 0; Fisher fields minus their normal projection, or minus P_I+(P_N+P_L−2P_I)/(1+c_h) (Section 26.4 of the text: c_h bounds the cosine of the angle between normal and trace-free linear fields).

*Loop.* Bounds (u,V) → caps → new bounds (u,V). Every step uses only bounds proved before, so the loop may stop at any time. The formal starting values u = 3, V = 0.2 are never used: the program asserts that the first proved bounds are smaller.

*D_W.* The constants .012, .043, .020 are proved for cutoffs A ≤ 1.16 (`sec24_DW.py`); the program lowers the cutoff accordingly. The first run for n = 115–117 used A up to 1.167 in the three narrowest cells; these were repeated (`close_115_117.py`).

## 4. Checks of the programs

Another helper program, which had not seen the proof before, reviewed Sections 1–3 and the programs line by line. It found one error (the constants A_4, A_6 in Section 2, item 1, used only for n ≤ 114) and five formal points. All are corrected in this version.

- Two versions of the program that builds the matrices gave the same coefficients (relative difference < 10⁻³⁰).
- `test_joint_zonal.py`: end-to-end test of joint.py and joint2.py. For smooth bodies of revolution in dimension 104 and 120 all variables of the semidefinite program are computed from their definitions. The program's formulas agree with direct integration (relative error < 10⁻⁹) and all 168–185 matrix inequalities without support variables hold.
- `test_lp_balls.py`, `test_parallel_body.py`, `test_caps.py`: the inequalities that do not need the section equation, on explicit bodies.
- Double precision is used only for sums of positive terms, with a relative allowance 10⁻⁹ (true rounding errors < 10⁻¹²), and for proposals of multipliers. Everything else is ball arithmetic (python-flint).
