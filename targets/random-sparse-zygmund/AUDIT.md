# AUDIT — target random-sparse-zygmund (W001-Q5; problem N233)

Claims (constructor_A.md, unaudited; Q itself is not settled): A0 (reductions; Q ⇔ a uniform bad-subspace count via Nazarov's scheme; bathtub: Q ⇔ Q for
unions of ≤ n−1 arcs); A1 (w.h.p. Λ_q(A_n) ≤ C_q for 2 < q < 2/p, modulo Bourgain 1989 / Talagrand 1995; large sets); A2 (ℓ-term APs w.h.p. when ℓ(1−p) < 2;
any admissible F satisfies F(m) ≤ γ m^{2ℓ₂−1}, ℓ₂ = ⌈2/(1−p)⌉ − 1 ≥ 4); A3 (local sparsity of A_n in residue classes); A4.1–A4.2 (on one event of probability
→ 1: C(E, A_n) ≤ 4·28^{2s−2}m^{−(2s−1)} for every periodized k-arc set with k ≲ n^{1−p−ε}/log n; Q for periodized k-arc sets for every k); A4.3 (sharp exponents
for arcs and periodized arcs); A4.4 (up to n^{3(1−p)/2−ε} arcs, modulo Nazarov's Theorem 3.6 and Bourgain); A5 (Fourier-tail criterion; every fixed E and
every L¹-compact family, modulo Bourgain); A6 (general E open; missing lemma equivalent to Q). Numerics (n ≤ 16000): minima at periodized arcs on short
progressions, no trend in n.

## Hostile audit (+ literature)
- Launched 2026-12-06 22:39 PT (bc-0c049617…, `audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 22:39 PT (bc-d127a49a…, `blind_reconstruction.md`): R1 (= A0.5), R2 (= A2), R3 (= A4.1–A4.2), R4 (= A4.3), R5 optional (= A1, A5). Pending.
