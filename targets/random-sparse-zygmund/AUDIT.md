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

## Second pass (constructor B, finished 2026-12-09 03:10 PT; `constructor_B.md`, md5 9d645f439a1733754243df5db805cf07, commit af77248f)
Target: Question q:main of the final paper for larger classes of sets E. Claims: Lemma 2.1 (random principal submatrices: decoupling and rectangular
matrix Bernstein), Lemma 2.2 (clusters); **Theorem B1** (every fixed E, independent of A_n, with μ(E) ≥ m: P[C(E, A_n) ≥ 2/c_s(m)] ≤
s!(256L_n³/c_s(m)²)^s n^{p−s(1−p)} + n^{−B} + e^{−N/4}, uniformly in E; exponent 2s_1 − 1 sharp (arc) when 1/(1−p) ∉ ℤ); **Corollaries B2, B2′**
(deterministic families of ≤ n^{A_0} sets; Boolean combinations of boundedly many periodized arcs with moduli ≤ n^{C_0}); Lemma B3 (GAP clusters
uniformly in D ∈ ℤ^K), Lemma B4.0 (Fejér approximation); **Theorem B4, Corollary B4′** (rank-K Bohr-type sets {x : (D_jx) ∈ B}, B a k-grid set with
k ≲ n^{(1−p−ε)/K}/log n, all D, every confidence level < 1; modulo Bourgain/Talagrand as in the paper; settles the paper's §11 test family);
Corollary B5 (shape of a counterexample); Proposition 6.1 (pseudorandom sublevel sets); numerics. Gap: adaptive sets with ≫ n^{2(1−p)} arcs.
- Hostile audit B (bc-b401d7f4…, `audit_hostile_B.md`, md5 7dcc3539135238d6c45adb0099342f56), finished 03:43 PT: no fatal error. Lemmas 2.1, 2.2, B1,
  B2, B3, B4.0, B5, Proposition 6.1(a),(b) VALID; B4 VALID WITH FIXES and B4′ VALID (modulo Bourgain/Talagrand); B2′'s main statement VALID WITH
  FIXES; the §11 claim accurate (B2′ also settles §11's literal family without Bourgain). **Serious:** (1) B1's novelty is overstated — "every fixed
  set" is the paper's Theorem 1.9(b) modulo Bourgain; B1 adds uniformity in E, no Bourgain, an explicit polynomial rate and the exponent s_1;
  (2) B2′'s last sentence (Question q:main on ∪_n B_n) is INVALID as stated, since moduli above n^{C_0} are not covered.
- Blind reconstruction B, level 2 (bc-e3436861…, `blind_reconstruction_B.md`, md5 f6f8f4eccba945798f17f2586cf3d09a), finished 03:45 PT, from
  `blind_statements_B.md`: R1 (Theorem B1, failure probability ≤ s!(1024L³/c_s(m)²)^s n^{p−s(1−p)} + n^{−B} + e^{−N/4}; the sharpness remark) proved;
  R2 proved for fixed m, uniformly for m ≥ n^{−θ}, and for Boolean combinations; R3 (Theorem B4, B4′) proved with Bourgain–Talagrand as in the
  paper, uniformly over all D via a lattice-point count, κ ≍ n^{(1−p−ε)/K} without log loss; the §11 test family is settled. **Believed false:**
  R2's "for every m at once" if it means all m ∈ (0, 1]: for every N-subset, arcs of length ≤ n^{−(1−p)−ε′} exceed 2/c_s(m) (the paper's Prop. 1.5).

## Coordinator's verdict, second pass (03:47 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem B1** — for every fixed measurable E (chosen independently of A_n) with μ(E) ≥ m,
C(E, A_n) ≤ 2/c_s(m) with probability 1 − O(n^{p−s(1−p)} polylog n), uniformly in E, without Bourgain's theorem; with s = s_1 = ⌊1/(1−p)⌋ the exponent
2s_1 − 1 is sharp (the arc) when 1/(1−p) ∉ ℤ (the qualitative statement "every fixed set" was known, the paper's Theorem 1.9(b) via Bourgain; new
are the uniformity, the rate and the exponent); **Corollary B2** — simultaneously for every deterministic family of ≤ n^{A_0} sets; **Corollary B2′** —
for Boolean combinations of boundedly many periodized arcs with moduli ≤ n^{C_0} (and boundedly many fixed sets), for fixed m or uniformly for
m ≥ n^{−θ} — NOT "for every m ∈ (0, 1] at once" (false: short arcs, the paper's Prop. 1.5); **Theorem B4 and Corollary B4′** — Question q:main holds
on the class of rank-K Bohr-type sets with up to ≍ n^{(1−p−ε)/K} arcs per coordinate, uniformly in the dilation vector D, at every confidence level
below one (modulo Bourgain/Talagrand, as in the paper); in particular the paper's open test family of §11 (rank 2, boxes) is settled positively.
NEW AS FAR AS WE CAN TELL (with B1 as qualified). **N233 stays PARTIAL (stronger):** adaptive sets E (chosen after A_n) with ≫ n^{2(1−p)} arcs
remain open. Paper: version 2 of `paper/random-sparse-zygmund/`.
