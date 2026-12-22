Curated by Paata Ivanisvili

# N112, n = 3: the inequality (I), and Problem 5 for bodies with the symmetries of a regular polytope (note, 22 December 2026, PT)

Nothing in this note is claimed as a theorem except what is quoted from `constructor_A2.md` and `constructor_A3.md`. [num] = floating point.

**Notation** as in `NOTE.md`: φ = log ρ, ψ = log h, a = log|K∩u^⊥|, H = ψ+a = log A_K, m_k = 2P_k(0), D_φ = 𝔼|∇φ|², D_ψ = 𝔼|∇ψ|², e = 𝔼(ψ−φ) = 𝔼 log(h/ρ).

## 1. The inequality (I): result of two hours

**Near ellipsoids (I) is proved in every dimension n ≥ 3** (`constructor_A3.md`, Theorem G: closeness only in the Banach–Mazur distance, equality only for ellipsoids). **For arbitrary bodies no proof was found, and no counterexample.** What is clear now for n = 3:

1. *Form for small amplitude* (bodies uniformly close to the ball, gradients and curvature not small). Put A_ψ = Id+∇²ψ ≥ 0 and C = (tr A_ψ)Id−A_ψ ≥ 0. To leading order

   𝔼_{ν°}w − 𝔼_νw = ½𝔼⟨(Id+C)∇ψ,∇H⟩, and for the part of ψ alone ½𝔼⟨(Id+C)∇ψ,∇ψ⟩ = e+½D_φ.

   So (I) says: ½𝔼⟨(Id+C)∇ψ,∇(2𝖥φ)⟩ ≥ −(e+½D_φ), 𝖥 = mean over great circles. (This was derived from the transport map u ↦ direction of the boundary point; for general amplitude there are weights.)
2. *Where the difficulty is.* For harmonics of degree 6 the two sides have the ratio 0.625, so there is room. But the left side is −𝔼[a·det A_ψ]+𝔼a, a cubic expression, in which the second derivatives are only bounded from one side. Cauchy–Schwarz loses the sign for the degrees 4, 8, 12, …; the bound ∇²a ≤ Id alone leads to the sufficient condition −Σm_kk(k+1)‖φ_k‖² ≤ e, which fails for the degree 6 (0.625 against 1/2). In Theorem G both tools are combined (low degrees: exact multipliers; high degrees: ∇²a ≤ C only on the last part of the segment). This works if the amplitude tends to 0; for amplitudes such as R_max/r_min = 1.1 the two regimes are not separated.
3. *For solutions of Problem 5 one needs less.* The new inequalities of `constructor_A2.md` (the positive curvature term A ≥ 0 is used by completing the square with a smooth test field) replace (I): they give a contradiction for every solution of small amplitude, with much room in every degree (F₄, F₆, F₈, F₁₀ = 1.0, 1.0, 6.7, 1.3 at the ball). They do not give (I) itself.

## 2. Bodies with the symmetry group of the icosahedron or of the cube: a finite problem with room

Let K be a solution that is invariant under the rotation group of the icosahedron (class I) or of the cube (class O). Such a body is automatically in isotropic position. Normalize C = π and put g = 1/ρ. The following is exact:

- (L1) g(v)+2𝖥g(v) ≥ 3 for all v, and ⟨θ,v⟩(3−2𝖥g(v)) ≤ g(θ) (remark 3 in Section 5 of `constructor_A2.md`);
- (L2) g is convex: ∇²g+g·Id ≥ 0;
- (L3) on every axis p of the group h(p) = ρ(p), so g(p) = 𝖥(g^{−2})(p) ≤ 3−2𝖥g(p)+O(𝖥((g−1)²)(p));
- (E) e ≤ D_ψ, better e = D_ψ − 𝔼[⟨A∇h,∇h⟩/(hR(R+h))] (Theorem E).

(L1)–(L3) are linear up to small quadratic terms, and they alone force the body to be close to the ball. (E) then contradicts them:

| [num], linear model, harmonics up to degree K | class I | class O |
|---|---|---|
| log(R_max/r_min) of the extremal function of the next line | 0.055, 0.062, 0.067 | 0.060, 0.062 |
| max of D_ψ/e under (L1)–(L3) | 0.64, 0.73, 0.77 (K = 48, 72, 96) | 0.72, 0.82 (K = 36, 54) |
| (D_ψ − ½𝔼⟨A_ψ∇ψ,∇ψ⟩)/e at the extremal function | 0.32, 0.37, 0.39 | 0.36, 0.40 |

A solution would need the value ≥ 1 in the second line and the value 1 in the third line. The numbers increase with K (extrapolation for class I: about 0.9 and 0.45), so the second line alone may not suffice, but with the curvature term there is a factor of about 2. (The maxima come from a local search with few starts, not from a proof.) In class I with K = 60, (L1)–(L3) allow only −0.031 ≤ log ρ−mean ≤ 0.045.

*Relaxation of the exact system* [num]: with the values of g at 77 mesh points as unknowns, (L1)–(L3) with the quadratic terms and the interpolation errors included (the errors of quadrature and the range of g between mesh points only approximately), and iteration of the bounds from 0.858 ≤ g ≤ 1.166, linear programming gives 0.9475 ≤ g ≤ 1.0666, that is **max ρ/min ρ ≤ 1.126** in class I. Floating point, no verified dual certificates; so this is not claimed.

*One quadratic certificate* [num]: in the linear model the semidefinite relaxation with products of the constraints (L1)×(L2), (L1)×(L1), (L2)×(L2) gives D_ψ ≤ 0.7e for K = 24 and D_ψ ≤ 0.8e for K = 36 in class I at once, without subdivision (coarse sets of points). These numbers will also get worse with K. For class O it just fails at K = 24.

**What a complete proof for class I still needs:** (1) all error terms on the safe side and exact verification of the dual certificates for a bound like max ρ/min ρ ≤ 1.13; (2) a finer mesh or the quadratic certificate for D_ψ − ½𝔼⟨A_ψ∇ψ,∇ψ⟩ < e when e is not too small, with explicit bounds for the harmonics of high degree; (3) for small e: Proposition F′ with the constants of the class (only the degrees 6, 10, 12, 16, … occur; F₄ and F₈ are not needed, max|G₆| is one number). This looks realistic, but it was not done.

## 3. General bodies

Without symmetry the critical points of ρ are not known, and (L3) is only available at two of them (maximum and minimum of ρ). Without (L3) the quotient D_ψ/e reaches 1.3 in class I [num], so the curvature term, that is the cubic part, is indispensable. In the quadratic part only the degree 6 is delicate; the cubic terms with G₆ (degree 6 part of 1/h) decide. A rough count: the argument of `constructor_A2.md` with sharp constants for the triple products should reach ‖log ρ − mean‖_{L²} of about 0.02, that is R_max/r_min of about 1.05. The a priori bound is 1.285. To close this gap one needs either better a priori bounds (for instance from (L1), (L2) by linear programming around the farthest point) or a treatment of the 13-dimensional space of harmonics of degree 6.

A structural remark: in a solution with large D_φ/D_ψ the gradient of ψ lives near the minima z of h, and h can only have a sharp minimum at z if ρ has a ridge along the whole great circle z^⊥. So one would need an arrangement of great circles whose poles are the centres of its cells. For N circles in general position there are N(N−1)+2 cells, but only 2N poles. The best arrangements are degenerate: the 6 mirror-type circles of the icosidodecahedron (class I) and, for bodies near a cylinder structure, N odd meridians. This explains the near-solutions in `NOTE.md`.
