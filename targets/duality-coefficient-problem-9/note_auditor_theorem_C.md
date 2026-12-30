Curated by Paata Ivanisvili

# N141, FD-Q3: does Theorem C of target 9 give a bounded L(K)? Answer: I see no way at present.
STATUS: SHORT NOTE, 2:48 AM PT, 30 December 2026. No proof of FD-Q3 here. Tags: [proved], [heuristic].

**1. What would be enough [proved, elementary].** Fix c. Suppose there are V_0 ∈ (0,1), δ > 0, A < ∞ and a function η: (0,V_0] → [0,½] with Σ_rη(V_r) < ∞ for V_r = V_0^{(1+δ)^r} such that for all m, all K with d(K) ≥ c, all z ∈ R^m, all a with a_j > 0, |a| ≤ 1, and all V = V_r:
(S) if Σ{a_j²: |z_j| < a_j} ≤ V, then some F ∈ AV^δK has Σ{a_j²: |z_j+F_j| < (1−η(V))a_j} ≤ V^{1+δ}.
Then L(K) ≤ C(c) for all K with d(K) ≥ c. *Proof.* Let |a| ≤ 1. Replace a_j by ½max(a_j,m^{−1/2}); so |a| ≤ 1 and a_j² ≥ 1/(4m), at the cost of a factor 2 at the end. Start with Theorem B of target 7 for V = V_0: norm Cc^{−6}ln(e/V_0). Then use (S) with V_0, V_1, … and the targets a^{(0)} = a, a^{(r+1)} = (1−η(V_r))a^{(r)}. The norms of the corrections add up to at most AΣV_r^δ < ∞, the targets stay ≥ c_0a with c_0 = Π(1−η(V_r)) > 0, and as soon as V_r < c_0²/(4m) no exceptional index is left. Divide by c_0. ∎
So the loss of level per stage must tend to 0 (summably) when the exceptional mass V tends to 0. The known proofs have η(V) = const·ε. By Theorem B of target 9 a constant loss cannot be avoided by successive corrections against an opponent who sees z.

**2. What Theorem C contributes.** It shows that in (S) the *repair* of the exceptional set is not the problem: a vector of the norm AV^δ, δ < ½, repairs it up to the mass exp(−V^{−δ'}). The problem is only the damage: this vector may have an ℓ²-energy ≥ V on the other coordinates and may lower a mass ≥ V of them that had no margin.

**3. Why the obvious combinations fail.**
(a) Random coefficients, x = Σt_iv^i, t_i ∈ [−1,1]: each index fails (|x_j| < κa_j) with a probability up to κ, and the number of indices is not bounded by a function of the number log*(m) of vectors. One gets |x_j| ≥ κ_ja_j with Σκ_j < 1; this also follows from Ball's plank theorem.
(b) Proposition 7 needs *lower* bounds for L that multiply. Theorem C is an upper bound for a weaker quantity (covering by several vectors), so it gives no input for the tensor power argument.
(c) Entropy (Section 6.2 of the text) [heuristic]: a target b supported on a set of the mass V carries up to ≈ V ln(e/V) nats per unit of mass about the state. To know a dangerous set of the mass V an opponent needs only this order. So the entropy bound alone does not exclude the damage in (S); it would have to be better by a factor of the order ln(1/V).

**4. Where I would look.** Prove or refute (S) for one fixed c with a loss η(V) → 0. A refutation for a body (answers depend on b only) would be the first step to a counterexample; the scheme and its gaps are in `n141_E_second_reader_notes.md`.
