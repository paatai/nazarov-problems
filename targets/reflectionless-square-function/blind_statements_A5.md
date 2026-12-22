Curated by Paata Ivanisvili

# Statements only: an explicit null correction (Theorem A5.1)

No proofs and no indication of the method. This file is self-contained. The proofs are in `constructor_A5.md`.

## 1. Definitions

1 < s < 3/2, κ_c = 2(2-s), 2-s < κ < 3-s, and
      σ = s+κ/2,  τ = σ-2 = (κ-κ_c)/2,  e = 1-s-κ,  ζ = |e|/2,  ψ_0 = (1-κ/2)/|e|,  B = B(σ-ζ,ζ) (Beta function).
W'(r) = r^{-s-κ}, K_W(z) = W'(|z|)z/|z|,
      h_κ(x) = ψ_0x^e + (τ/(|e|B)) ∫_0^∞ y^{σ-ζ-1} tanh(½τ log(1+y)) (y+x^2)^{-σ} dy   (x > 0),   Ψ_κ(p,u) = p^{-2σ}h_κ(u/p),
      𝒦_κ(y,z) = ½[ |y|^{-s-1}y·K_W(y-z) + |z|^{-s-1}z·K_W(z-y) ] + ½[ Ψ_κ(|y|,|y-z|) - Ψ_κ(|y|,|z|) + Ψ_κ(|z|,|y-z|) - Ψ_κ(|z|,|y|) ]
for y,z in R^d\{0}, y != z.

## 2. Statements to be proved

**Theorem A5.1.** For all unit vectors ω != ω' in R^d (d >= 2)
      ∫_0^∞ 𝒦_κ(rω,ω') r dr = ½Δ(κ),    Δ(κ) = -(τ/((σ-1)|e|B)) ∫_0^∞ y^{-ζ} [(1+y)^τ-y^τ]/(1+(1+y)^τ) dy,
with absolutely convergent integrals. Moreover Δ(κ_c) = 0 and Δ(κ) < 0 for κ != κ_c.

**Corollary A5.2.** Let d >= 3 and g in C(S^{d-1}). Then ∫𝒦_κ(y,z)|y|^{2-d}g(y/|y|)dy = ½Δ(κ)|z|^{2-2σ}∫_{S^{d-1}}g for all z != 0. In particular this is 0 if ∫g = 0.

## 3. Not claimed

The positivity of the Mellin multipliers of 𝒦_κ in the degrees l >= 1 (numerical observation), and anything about N052(a).
