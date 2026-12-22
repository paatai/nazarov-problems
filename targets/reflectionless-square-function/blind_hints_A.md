Curated by Paata Ivanisvili

# Hints for level 2 (only if level 1 fails): the steps of the argument, without details

Notation of `blind_statements_A.md`. χ_R is a smooth cut-off (1 on B(0,R), 0 off B(0,2R)), ν = χ_Rμ, ν_ε = ν*φ_ε a mollification at scale ε, m = ν(R^d), θ_ν(x,r) = ν(B(x,r))/r^s, Φ(r) = ∫θ_ν(x,r)^2dν(x), H_κ(ε) = ∫_ε^∞Φ(r)r^{-κ}dr/r. All constants must be uniform as κ -> 0.

**H1 (Theorem 4).** Two different exponents s and s' = s+κ are used in one trilinear form ∫R^sρ·R^{s'}ρ dρ. (a) is an antisymmetry argument: subtract a multiple of w(y)-w(x). For (b) put x = 0 and use y = e^τω: the form becomes a convolution form in τ, which is diagonalized by the Fourier transform in τ (that is, the Mellin transform) and spherical harmonics. The multiplier comes from one classical integral for |y-z|^{1-s'}; the subtraction of w(x) corresponds to moving the line of integration over one pole for l = 0. For (c) study arg k_l(ξ) as a sum of four values of Im log Γ and show that it is in (0,π).

**H2 (upper bound for reflectionless measures).** Apply (a) to ρ = ν_ε. If μ is reflectionless, the left side is, up to an error Cε^{-κ}∫_0^∞Φ(r)ω(r/ε)dr/r with ω(t) = t for t <= 1 and ω(t) = t^{-a} for t >= 1, a > κ, only a boundary term, bounded by C(H_κ(ε)mR^{-κ})^{1/2}+CmR^{-κ}. The point is a Lipschitz type estimate, uniform in δ, for K_δ*ν - χ_R·(-T̄_{μ,δ}(1)) at two points at distance ϱ >= δ, with the gain ϱ/R; it uses (3.16), (3.18) and Lemma 7.1 of [JN18].

**H3 (lower bound by compactness).** By H1 the integral ∫Q_x dν_ε(x) controls square functions ∬|r^{-s}∫ψ((y-x)/r)dν(y)|^2r^{-κ}(dr/r)dν(x) for functions ψ(u) = φ(|u|)Y(u/|u|) with one moment condition ∫φ(t)t^{σ-1}dt = 0, σ = s+κ/2. A measure for which all of them vanish is σ-homogeneous about every point of its support, so it is a point mass, or σ is an integer and it is a multiple of H^σ on a σ-plane. If [s,s+κ/2] contains no integer, a selection of good pairs (x,r) and compactness give H_κ(ε) <= C(square functions + the error term of H2).

**H4 (small scales).** H2 and H3 give an inequality H_κ(ε) <= C{ε^{-κ}∫Φ(r)ω(r/ε)dr/r + mR^{-κ}} for 0 < ε <= R. It does not contain a priori finiteness of H_κ(0+). This is proved by induction on κ in small steps, starting with κ near 0 and the trivial bound Φ <= m. Result: ∬_0^∞θ_ν(x,r)^2r^{-κ}(dr/r)dν(x) <= CmR^{-κ} for all κ < 2(⌈s⌉-s).

**H5 (Theorems 1 and 2).** The left side in H4 is bounded below as R -> ∞ if μ != 0, and m <= CR^s. When can one take κ > s? For Theorem 2 do not estimate m by CR^s, and make the boundary term in H2 smaller when m is much smaller than R^s; for (b) use in addition that T̄_{μ,δ}(1) can be controlled by densities when μ grows slowly.

**H6 (Theorem 3).** The compactness argument of [EN18, proof of Theorem 2.3], with Theorem 1 instead of the non-existence theorem for s < 1.

**H7 (Theorem 5(b)).** The constants in H3 blow up as κ -> κ_c = 2(2-s), because of 2-planes. Replace θ_ν by the distance δ_ν to 2-planes. Two ingredients, both for weights r^{2τ}dr/r with τ = (κ_c-κ)/2 -> 0: (A) ∬(r^{-2}ν(B(x,r)))^2r^{2τ}(dr/r)dν <= (C/τ)∬δ_ν^2r^{2τ}(dr/r)dν, proved with the heat kernel of a 2-plane, extended to R^d, and a trilinear form in which the centre is not the middle point; (B) ∬δ_ν^2r^{2τ}(dr/r)dν is bounded by the square functions for κ = κ_c, uniformly in τ, by compactness and linearization at a plane (the linearized problem has only constants and linear maps as solutions). The change from κ to κ_c in the moment condition costs a factor τ^2, against the factor 1/τ in (A).

**H8 (Theorem 5(a)).** For s = 4/3 one has κ_c = s, so the right side in (b) is bounded as R -> ∞. Blow-downs of μ, together with the scaling of δ_ν, show that it tends to 0. For s > 4/3 near 4/3: the set of s for which every nice reflectionless measure is zero is open, by (L3), (L4) and compactness.
