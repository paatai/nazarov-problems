Curated by Paata Ivanisvili

# N064, sharp order (work in progress, NOT yet a proof; do not audit)

Plan (Tuesday 22 December 2026, about 00:15 PT). Aim: P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}), which matches the verified lower bound exp(−26R^{3/2}(log R)^{1/4}).

1. Cost functional S = ∫_G(b−V)dm over the deep region; P{S ≥ S_0} ≤ e^{−cS_0} (union bound over lattice animals with integer profiles).
2. Comparison without loss: ∫(b−U)dλ ≤ C∫_G(b−V)dm for measures λ with a growth condition (Poisson–Jensen, n(D(z,ϱ(z))) ≤ Cϱ(z)²).
3. Take λ = √(log R)·(length on the slow part of the curve). The growth condition follows from the packing lemma: the slow part has length ≤ Cs in every disc D(z,s), s ≤ c√log R, with at most κ log R zeros in D(z,Ks).
4. Packing lemma: on the slow part f'/f = z̄+O(R^{−0.1}); f'/f is within R^{−5} of a rational function r of degree ≤ κ log R; a perturbation r+c·((z−z')/2s)^q has a fixed point z̄ = r(z)+… near every robust sign change of a phase along the curve, about q per pass; the theorem of Khavinson and Neumann (at most 5n−5 solutions of z̄ = r(z)) bounds the number of passes and the length at resolution s/log R; a few iterations and the regularity of the curve at scale (distance to the zeros)/(log R)^5 finish the proof.
5. Balance: time R²/M, depth M·R·√log R, M = R^{1/2}(log R)^{−1/4}.
