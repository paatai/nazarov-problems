Curated by Paata Ivanisvili

# Blind reconstruction C — the version with a weight (problem N187), level 3

SECOND VERSION, 22 December 2026, 01:30 PT. Section 1 (absolute constant) is complete; Section 2 (Theorem 9 as stated) is being written.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem W** (new, stronger in the constant): every finite Ξ ⊂ ℝ has a C-good pair (w,(u_j)) with an ABSOLUTE constant C and a weight w = 1_J, J an interval, [−½,3/2] ⊂ J ⊂ [−1,2] | **proved** (Section 1) |
| Theorem 9 (one weight w_N for all Ξ with N points, loss (1+log(1+log N))^4) | valid, even with the exponent ½ (proof in Section 2, being written) |

## 1. An absolute constant for a weight

**Theorem W.** *There is an absolute constant C_W with the following property. For every finite multiset Ξ of N ≥ 1 real numbers there are an interval J = [a,b] with −1 ≤ a ≤ −½ and 3/2 ≤ b ≤ 2 and a basis u_1,…,u_N of H(Ξ) which is orthonormal in L²(J) and satisfies sup_{x∈[0,1]}|u_j(x)| ≤ C_W for all j.*

The weight w = 1_J satisfies 1_I ≤ w ≤ 1_{3I}. So the question of the sheet in the weighted form has a positive answer.

*Idea.* On H = H(Ξ) ⊂ L²(J) the operator D = −i d/dx differs from a self-adjoint operator only by boundary terms of rank two. The eigenfunctions of a suitable self-adjoint operator A_s = Re D + s(boundary terms), 0 ≤ s ≤ 1, form an orthonormal basis. On I they are plane waves up to an error that is a truncated Fourier integral of two fixed functions, evaluated at the eigenvalue. Averaging over s turns the sum over the eigenvalues into an integral ∫dλ; the Carleson–Hunt theorem bounds this integral. So the average of sup_I|v_j|² over the basis is bounded, and absorption (Theorem 2 of part A) gives the uniform bound.

(Full proof: see the next version of this file; steps: (1) choice of J by averaging the identity ∂_aK^{[a,b]}(x,x) = |K^{[a,b]}(x,a)|²; (2) D − D* = −i(Q_b − Q_a), Q_pf = f(p)k_p; (3) spectral averaging, λ_j'(s) = |v_j(a)|²+|v_j(b)|² and at most two eigenvalues cross a given λ; (4) v' = iλv − i[(s+i/2)v(b)k_b+(s−i/2)v(a)k_a]; (5) Carleson–Hunt; (6) absorption.)
