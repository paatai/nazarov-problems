Curated by Paata Ivanisvili

# Separated bump theorem: blind reconstruction A (level 1)

Status: FIRST VERSION, 21 December 2026, 22:05 PT. The proof below is complete in outline; sources and numerics still to be checked.

## 0. Verdict table

| Claim | Verdict | Route |
|---|---|---|
| Theorem 1 (p = 2) | VALID (own proof, being re-checked) | sparse domination + two-weight testing + Proposition 1 with ρ = 2, used twice |
| Theorem 2 (1 < p < ∞) | VALID (own proof, being re-checked) | the same, Proposition 1 with ρ = p and ρ = p′ |
| Theorem 3 (weak type) | VALID (own proof, being re-checked) | the same, Proposition 1 with ρ = p′ and the weak-type testing theorem |

## 1. Main proposition

Let 1 < ρ < ∞, Φ(t) = tφ(t) a Young function with ∫^∞ φ(t)^{−(ρ−1)} dt/t < ∞. Let S be a finite family of cubes of one dyadic lattice with Σ_{Q∈S, Q⊂P}|Q| ≤ Λ|P| for all dyadic P. Let σ, w be weights with ⟨σ⟩_Q ‖w‖_{Φ,Q}^{ρ−1} ≤ 1 for Q ∈ S. Then for all dyadic R

  ∫_R (Σ_{Q∈S, Q⊂R} ⟨w⟩_Q 1_Q)^ρ σ dx ≤ C(ρ, Λ, Φ) w(R).

## 2. Proof in outline

Write w_Q = ⟨w⟩_Q, σ_Q = ⟨σ⟩_Q, κ(Q) = ‖w‖_{Φ,Q}/w_Q, a(Q) = σ_Q w_Q^{ρ−1} ≤ κ(Q)^{−(ρ−1)}. Then w_Q^ρ σ(Q) = a(Q) w(Q).

1. F = principal cubes of w (the average more than doubles from F to its child); π(Q) = smallest F ∈ F containing Q; w_Q ≤ 2w_{π(Q)}.
2. Lemma A: Σ_{F∈F} κ(F)^{−(ρ−1)} w(F) ≤ C w(R). (Fix κ(F) ≈ 2^k. On a quarter of the w-mass of F one has w_F/4 < w(x) ≤ 2^{k+1}φ^{−1}(2^{k+2}) w_F, so each x is counted at most N_k ≈ k + log φ^{−1}(2^{k+2}) times, and Σ 2^{−(ρ−1)k} N_k < ∞.)
3. Lemma B (no return): if Q_1 ⊋ F ⊋ Q_2 with κ(Q_i) < 2^{l+1}, κ(F) ≥ 2^{l+3}, F ∈ F and w_F ≥ w_{Q_1}, then the union of such F has w-measure at most w(Q_1)/2. So the cubes at which κ has dropped from ≥ 2^{l+3} to < 2^{l+1} form a w-Carleson family with constant 2.
4. Lemma C: in a class of cubes in which, inside each F, w_Q ≈ 2^{−j}w_F and σ_Q are constant up to a factor, only the maximal cubes count.
5. Split S by j, by the level l of a(Q) ≈ 2^{−(ρ−1)l} and by k(π(Q)); use Lemma A if l ≥ k−2 and Lemma B if l ≤ k−3; sum the L^ρ(σ) norms (geometric series).
