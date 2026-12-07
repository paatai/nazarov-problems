# AUDIT — target random-sparse-zygmund (W001-Q5; problem N233)

Claims (constructor_A.md, unaudited; Q itself is not settled): A0 (reductions; Q ⇔ a uniform bad-subspace count via Nazarov's scheme; bathtub: Q ⇔ Q for
unions of ≤ n−1 arcs); A1 (w.h.p. Λ_q(A_n) ≤ C_q for 2 < q < 2/p, modulo Bourgain 1989 / Talagrand 1995; large sets); A2 (ℓ-term APs w.h.p. when ℓ(1−p) < 2;
any admissible F satisfies F(m) ≤ γ m^{2ℓ₂−1}, ℓ₂ = ⌈2/(1−p)⌉ − 1 ≥ 4); A3 (local sparsity of A_n in residue classes); A4.1–A4.2 (on one event of probability
→ 1: C(E, A_n) ≤ 4·28^{2s−2}m^{−(2s−1)} for every periodized k-arc set with k ≲ n^{1−p−ε}/log n; Q for periodized k-arc sets for every k); A4.3 (sharp exponents
for arcs and periodized arcs); A4.4 (up to n^{3(1−p)/2−ε} arcs, modulo Nazarov's Theorem 3.6 and Bourgain); A5 (Fourier-tail criterion; every fixed E and
every L¹-compact family, modulo Bourgain); A6 (general E open; missing lemma equivalent to Q). Numerics (n ≤ 16000): minima at periodized arcs on short
progressions, no trend in n.

## Hostile audit (+ literature)
- Launched 2026-12-06 22:39 PT (bc-0c049617…, `audit_hostile.md`).
- Finished by 23:06 PT (`audit_hostile.md`; code in `code_audit/`): **no fatal error.** VALID: A0.1–A0.5, A2, A3, A4.0–A4.3, A5.3; A4.4 and A5.1–A5.2 VALID
  modulo Bourgain/Talagrand (A4.4 also uses Nazarov's Theorem 3.6). VALID WITH FIXES: A1 (cite Talagrand's (2.7) and add a real-to-complex reduction for
  the exponentials; only constants change); A6 '(ML) ⇔ Q' true only up to the probability level (0.995 vs 0.99); NOTE §2: the quantile '⟺' is only '⟹'.
  INVALID (used nowhere): Conjecture B's 'Q holds with a polynomial F' — an arc of length ≈ 1/n deterministically gives
  λ_min ≤ m((2πnm)^{N−1}/(N−1)!)², so no admissible F is polynomial (numerics confirm). Cosmetic: A0.1(b), A0.5's arc count, NOTE §5.
- Novelty: Q still open as far as we can tell; A1 KNOWN in substance (Iosevich–Mayeli; Iosevich–Jaming–Mayeli, 2025); A2.3, A4, A5 NEW AS FAR AS WE CAN TELL.

## Blind reconstruction (level 1)
- Launched 2026-12-06 22:39 PT (bc-d127a49a…, `blind_reconstruction.md`): R1 (= A0.5), R2 (= A2), R3 (= A4.1–A4.2), R4 (= A4.3), R5 optional (= A1, A5).
- Finished by 22:58 PT: **R1–R4 VALID (level 1)**; R5(ii) VALID; R5(i) VALID at a fixed confidence level (Bourgain's theorem is a moment bound, so it gives
  probability ≥ 1 − η for fixed η, which is what the question's '≥ 0.99' needs) but INCONCLUSIVE as literally stated ('with high probability').
  R1: the optimal set is a sublevel set of |f|², a trigonometric polynomial of degree ≤ n − 1, hence ≤ n − 1 arcs. R2: second-moment count of progressions;
  the polynomial (e₁ − 1)^{ℓ−1} on a short periodized arc forces F(m) ≤ γ m^{2ℓ₂−1}. R3 (with the constant 4·28^{2s−2}m^{−(2s−1)}): w.h.p. every progression of
  length n^{1−p−ε} holds at most s points of A_n; Turán's lemma for each cluster, a Schur test for the cross terms. R4: the same scheme with clusters of size
  ℓ₁ or ℓ₂. Hostile audit pending.

## Verdict (23:07 PT)
- **VERIFIED (hostile + blind), partial — Q stays open:** (1) Q is equivalent to its restriction to unions of at most n − 1 arcs (A0.5 / R1); (2) with
  probability → 1, A_n contains the arithmetic progressions forcing every admissible F to satisfy F(m) ≤ γ m^{2ℓ₂−1}, ℓ₂ = ⌈2/(1−p)⌉ − 1 ≥ 4 (A2 / R2);
  (3) on one event of probability → 1, C(E, A_n) ≤ 4·28^{2s−2}m^{−(2s−1)} for every dilate {Dx ∈ F} of every union F of at most κ(m,n) ≥ c n^{1−p−ε}/log n arcs,
  so Q holds for periodized k-arc sets for every fixed k (A4.1–A4.2 / R3); (4) sharp exponents for arcs and periodized arcs (A4.3 / R4); (5) at a fixed
  confidence level, large sets and every fixed set / L¹-compact family (A1, A5 via Bourgain 1989 / Talagrand 1995, with fix; R5).
- Hostile-only: A4.4 (up to n^{3(1−p)/2−ε} arcs, modulo Nazarov's Theorem 3.6 and Bourgain) and the auditor's observation that no admissible F is polynomial;
  both need a blind check before use as results. Conjecture B is false.
