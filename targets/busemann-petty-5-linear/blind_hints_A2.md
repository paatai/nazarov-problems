Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 1 of part A2. No proofs.

Notation: φ = log ρ, ψ = log h, y = |∇φ|², z = |∇ψ|², s = ⟨∇φ,∇ψ⟩, D = 1−ρ/h, R = mean over great subspheres, p = ρ^{n−1}, b = Rp, W = ρ^{n+2}.

1. *Position.* Isotropic position, then a dilation with Ep = 1. The equation becomes h = c/b. W has no part of degree 2. c ≥ 1 by the inequality of Blaschke and Santaló.
2. *A priori bounds.* f_u(0)h(u) is constant (f_u = density of ⟨X,u⟩, X uniform in K), f_u^{1/(n−1)} is concave, and the variance of ⟨X,u⟩ is constant. For concave functions with given integral of the power n−1 the second moment has two explicit extremal functions. This gives r ≤ h ≤ R with R/r ≤ 1.588 for n = 6, depending on c, v₀ = Eρⁿ and EW.
3. *Pointwise.* s ≥ D (polarity at one direction), y ≤ ρ²/r²−1, and an upper bound for h in terms of ρ, r, R (two balls and one supporting plane).
4. *Proposition 2* is the convexity of the gauge of K, tested with (t−ρ)₊.
5. *Quadratic forms.* Take g = (p−1, W−1, ρ^{−3}−1, ρ^{12}−1) and b−1. Means of quadratic expressions in g, b−1 and in their gradients are sums over the even degrees l of 4×4 forms M_l; only l = 2 (use that W has no degree 2, and squares (p−αW−κ)²) and l = 0 are special.
6. *Certificate.* Look for multipliers such that all M_l are positive definite, while the integrand (including the terms of Proposition 2 with weights k_j ≥ 0) is negative at every admissible (ρ,h,y,z,s). For fixed (ρ,h) eliminate y, z, s with one auxiliary number θ ≥ 0. Such multipliers are found by a semidefinite programme; 124 sets of numbers are enough for n = 6. They are listed in `code_A2/certs_n6.txt` (format: head of `code_A2/verify.cpp`).
7. *Near the ball* (c ≤ 1.008) the integrand vanishes at ρ = h = c = 1. Let the linear multipliers be proportional to c−1, leave out the quadratic form in the gradients of g, and keep a small multiple of ⟨∇b,∇g⟩ with the sign that makes the coefficient of D negative. Then the integrand is ≤ 0 with equality only at this point; check a Hessian.
