Curated by Paata Ivanisvili

# DRAFT (work in progress, 21 December 2026, 21:50 PT) — N116, planar Barker–Larman problem: uniqueness fails

Status: DRAFT. Plan only; nothing here is proved yet.

Target: a C^∞ centrally symmetric strictly convex K near √2B with B ⊂ int K, K ≠ R_{π/2}K and equal chords on all tangent lines of B.

Plan.
1. Exact reduction to a π/2-periodic f such that both separatrix loops of the exact symplectic twist map F_f(u,S) = (u − g(S+f(u)), S+f(u)), g(S) = 2arctan S − π/2, at its hyperbolic fixed point P are unsplit.
2. f₀ = −δ² sin 4u: both loops are split by O(δ^N) for every N (modified Hamiltonian, near-invariant function).
3. New idea: correct f only near P, separately on its two sides (left side: lower loop, right side: upper loop). On each side the outgoing curve is prescribed through its generating function b (compactly supported change), so it does not change outside; this
   changes f, and the incoming curve is moved by Σ_n [b(ψ(x+n)+1) − b(ψ(x+n+1))] to first order. With the drift a₁(x) = ψ(x+1) − ψ(x) − 1 ≈ const·κ·e^{−κx} this is solved to leading order by b'(s+1) = χ(s)(E(s)+c)/a₁(s), explicitly, for every E.
   The relative error is O(e^{−κx}) with a loss of two derivatives. Repeating this at places x_j → ∞ gives factors that tend to 0, which beats the loss of derivatives in a Gevrey norm. No right inverse at high frequencies and no Nash–Moser theorem is needed.
4. f is C^∞ and flat-perturbed at P, both loops close exactly, and the two loops, taken alternately, give R and K.
