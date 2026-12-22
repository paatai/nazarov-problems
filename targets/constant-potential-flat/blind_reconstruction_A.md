Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): reflectionless measures for the Riesz transform, codimension one

Version 0 (outline), December 21, 2026, about 23:00 PT. Input: `blind_statements_A.md` only. The proofs are being written out; this version contains the preliminary verdicts and the route.

## 0. Preliminary verdicts

| Statement | Preliminary verdict | Status of the write-up |
|---|---|---|
| Theorem 1 | VALID (complete route found) | outline below |
| Theorem 2 | VALID (complete route found) | outline below |
| Theorem 3 | VALID (complete proof found) | outline below |
| Proposition 4 | VALID (route standard) | outline below |

## Outline

**Theorem 3.** Put u(x_0) = 0, x_0 = 0. With D(r) = ∫_{B_r}|∇u|², h(r) = ∫_{∂B_r}u², a(r) = w_d∫_{B_r}u dμ ≥ 0, the identity (S) with X = η(|x|)x and Δu = w_dμ show that the frequency N = rD/h is non-decreasing, N' ≥ 2b(N+b)/r with b = ra/h. The Lipschitz bound gives N ≤ 1 (from r → ∞) and N(0+) = 1 (from r → 0). So N ≡ 1, a ≡ 0, u is 1-homogeneous and vanishes on supp μ. The same holds at every other point of supp μ; so supp μ is a linear subspace V and u depends only on the variable orthogonal to V; dim V = d−1 because u is Lipschitz.

**Theorem 2.** Compactness and linearization. If the flatness E is small at one large scale, a tail-weighted flatness is small at a smaller scale. The normalized heights over the best plane converge strongly in L² (energy estimate of order 1/2) to a function h on R^n with (−Δ)^{1/2}h = const and growth |x|^{1+α}, α < 1. Hence h is affine. So the tail-weighted flatness decays; from R_j → ∞ the support lies in a plane, and there the density is constant by Fourier analysis.

**Codimension one, regular points.** At a point where E is small, supp μ is a C^{1,α} graph, u = c on it, and u = c + |v| with v harmonic across it. So F = |∇u|² = |∇v|² extends across the regular part as a continuous subharmonic function.

**Theorem 1.** Let M = sup F. Take y_j with F(y_j) → M, z_j a nearest point of supp μ, ρ_j = |y_j−z_j|. Limits of rescalings satisfy F ≤ M with equality at a point; the strong maximum principle and the smallness of the singular set (porosity, obtained with the structure theorem for sets of finite perimeter) show that they are flat. An exit-scale argument shows that E(z_j,R) stays small for all R ≥ ρ_j, for j large. Theorem 2 finishes the proof.
