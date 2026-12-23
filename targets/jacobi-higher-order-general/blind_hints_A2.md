Curated by Paata Ivanisvili

# Hints for `blind_statements_A2.md` (read only if stuck)

1. *Circle, quartic part.* For finitely supported α on ℤ let H(α) = ∫V log(1+|φ|²)dm, φ the off-diagonal entry of the product of the normalized transfer matrices, V the weight. The part of degree 4 is 2Re∫V\bar 𝒜(ℬ−¼|𝒜|²𝒜), 𝒜 = Σα_nz^n. Compute its symbol: ⅛{Σa(φ_j)+cot(d/2)cot(d'/2)[a(φ_1)−a(φ_2)+a(φ_3)−a(φ_4)]}, d = φ_1−φ_2, d' = φ_1−φ_4, a(φ) = V(−φ). For slow waves z_k at the critical frequencies it gives D|z|⁴ for m = 1 and D(6|z|²|z'|²+((|z|²)')²) for m = 2.
2. *Sizes.* Work with N = Σ_{m_k=1}(‖z_k'‖_2²+‖z_k‖_4^4)+Σ_{m_k=2}(‖z_k''‖_2²+‖z_k‖_6^6) and ‖z'‖_3² ≤ 2‖z‖_6‖z''‖_2. Products of three waves are in ℓ²: they can be moved into the non-resonant part v by completing the square.
3. *Sextic part.* After completing the square, the remaining form of degree 6 at the points with m = 2 is ≥ 2ΣD_k|ζ_k|⁶: insert constant amplitudes times a long cut-off, scale, and compare with the growth of the transfer matrices near the critical points.
4. *Line, no eigenvalues.* The Geronimus relations x = Γ(α) give H_A(Γ(α)) = ½H(α) with V = 4sin²θA(2cos θ). The quadratic part of Γ divided by the linear part is exactly B.
5. *Line, general.* Write x = Γ(α)+r with α without frequencies near 0, π and r with frequencies near 0, π only (contraction). Show that ∇H_A(Γ(α)) is small near these frequencies: differentiate the identity in 4 and compare the terms of degree 2 and 3; the symbol of Γ_1 has a simple zero at 0 and π, and the right sides vanish to higher order at critical frequencies.
