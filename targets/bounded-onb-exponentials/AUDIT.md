# AUDIT — bounded-onb-exponentials (P054-Q1 / N187)

Question (Nazarov–Oberlin–Thiele, Math. Res. Lett. 17 (2010)): is there an absolute C such that for all N and real ξ_1 < … < ξ_N the space
H = span{e^{iξ_j x}} on I = [0,1] has a weight w with C^{−1}1_I ≤ w ≤ C1_{3I} and an L²(w)-orthonormal basis bounded by C on I? STILL OPEN.
Interpretation fixed in NOTE §2 (Problem A; weaker B and stronger A(w_0) recorded).

## Claims under audit (constructor A, finished 2026-12-08 11:30 PT; `constructor_A.md`, md5 3a1b2ea576b92794fbd0b369f482336a, commit ab08ea2)
Lemmas 1.1–1.4, Corollary 1.5, Remark 1.6 (implications, rescaling, invariances, closure under limits, reduction to lattice subsets); Proposition 2.1
(polynomials, C = 1); Proposition 3.1 (subsets of a lattice of step ≥ 2π/3, C = 1); Lemma 4.1, Corollary 4.2, Theorem 4.3 (separated frequencies,
γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2}); **Theorem 5.1** with Lemmas 5.2–5.5 (every arithmetic progression, every step and length, C = (π/√3)^{1/2},
via the Geronimus measure with constant Verblunsky coefficients transplanted to 3I); Proposition 6.1 (gluing), Lemma 6.2, Theorem 6.3 (polynomial
clusters with gaps ≥ 7n_*^{9/4}, C = 1.03, via Landau's Bessel bound), Lemma 6.4, Theorem 6.3′ (gaps ≥ 4.6n_*², conditional on a Bessel inequality (W)),
Remark 6.6 (Christoffel barrier). Open: the two-cluster space P_{n−1} ⊕ e^{iDx}P_{n−1}, D ≍ n.

## Launched (2026-12-08 11:31 PT)
- Hostile audit (all claims, cited facts, literature): bc-6f689991… → `audit_hostile.md` (+ `code_hostile/`).
- Blind reconstruction, level 1 (H1 = Theorem 5.1, H2 = Theorem 4.3, H3 = Proposition 3.1, H4 = Lemma 1.4 + Proposition 2.1, H5 = Theorem 6.3):
  bc-ba2680bb… → `blind_reconstruction.md` (+ `code_blind/`).

## Blind reconstruction, level 1 (bc-ba2680bb…, `blind_reconstruction.md`), finished 2026-12-08 12:04 PT — recorded by the coordinator
All five statements **VALID** with complete independent proofs, two with better constants: H1 (arithmetic progressions) with C = (9/8)^{1/4} ≈ 1.030,
the weight depending only on δ (Geronimus measure with all Verblunsky coefficients −cos(3δ/4), supported exactly on the image arc, explicit
orthonormal polynomials bounded on the middle third); H2 exactly as claimed (triangle weight, ℓ¹ column sums ≤ 1/2, ‖G^{−1/2}‖ ≤ √2); H3 with C = 1;
H4 (ODE parametrisation of H(ξ) and weak compactness of admissible weights; polynomials with C = 1 via Legendre polynomials on 3I and the
Bernstein–Szegő inequality); H5 with gaps g ≥ 8n_*² and C = (9/8)^{1/4} (semicircle weight, Chebyshev-U blocks, exact Bessel cross terms, a van der
Corput bound; Landau's bound gives exactly the claimed 7n_*^{9/4}).

## Hostile audit (bc-6f689991…, `audit_hostile.md`), finished 2026-12-08 12:12 PT — recorded by the coordinator
No fatal error. VALID: Lemmas 1.2–1.4, Remark 1.6, Proposition 3.1, Lemma 4.1 / Corollary 4.2, Theorem 4.3, **Theorem 5.1 with Lemmas 5.2–5.5**
(re-derived and tested), Proposition 6.1, Lemma 6.2, Theorem 6.3, Lemma 6.4 / Corollary 6.5, Remark 6.6. VALID WITH FIXES: Lemma 1.1 ("A(w_0) ⟹ A with
the same C" needs w_0 C-admissible; F1), Corollary 1.5 (the arc reformulation holds up to absolute factors, not "up to C"; F2), Proposition 2.1 (citation
number of the Legendre inequality; F3). Theorem 6.3 and **Theorem 6.3′ are VALID and unconditional**: Landau (2000) is a published theorem (F4: retag),
and (W) is Watson, *Treatise on the Theory of Bessel Functions*, §13.74, inequality (1) (F5: retag and cite). The §7 numerics were reproduced.
Novelty: **Theorem 5.1 NEW AS FAR AS WE CAN TELL** as a statement about the question (the source covers progressions only for δ ≲ C_εN^{−ε} — its
localized case — or above its separation threshold); Lemmas 5.2–5.3 are classical (Geronimus; Golinskii–Nevai–Van Assche 1995; Simanek, Thm 3.1), and
the arc-uniform bound of Lemma 5.4 was not found in the literature (a short corollary of the known formula). Theorem 4.3 is the source's own separated
case ("easy"); only its explicit constants are new. Propositions 2.1, 3.1, Lemma 4.1 / Corollary 4.2, Proposition 6.1, Remark 6.6 known. Theorems 6.3 /
6.3′ new as far as we can tell but modest (gap scale n_*² far above the critical scale). Lemma 1.4 / Corollary 1.5 routine, new only in context.

## Coordinator's verdict (2026-12-08 12:16 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem 5.1 (every arithmetic progression ξ_0 + jδ, 0 ≤ j < N, every δ > 0 and N, has a
C-good pair with an absolute C; C = (π/√3)^{1/2} ≈ 1.347 as written, C = (9/8)^{1/4} ≈ 1.030 by the blind reconstruction's choice of parameter — the
better constant has one independent proof only and needs a check by the paper audits); Theorem 4.3 (separated frequencies, explicit γ_0 and C);
Proposition 3.1; Lemma 1.4 with Proposition 2.1 (closure under limits; polynomials); Theorem 6.3 (polynomial clusters with gaps ≥ 7n_*^{9/4};
unconditional). Theorem 6.3′ (gaps ≥ 4.6n_*², unconditional by Watson's inequality) and the blind's version with gaps ≥ 8n_*² each have one proof plus
the hostile check of 6.3′. Fixes F1–F5 to be applied.
Credit: Theorem 4.3 is the source's separated case (constants new); Propositions 2.1, 3.1 and the gluing tools are known; Lemmas 5.2–5.3 classical
(Geronimus measures); new as far as we can tell: Theorem 5.1 (with the arc-uniform bound of Lemma 5.4) and Theorems 6.3 / 6.3′ (modest).
**N187 PARTIAL.** Open: the general case; the smallest open test case is the two-cluster space P_{n−1} ⊕ e^{iDx}P_{n−1} with D ≍ n (numerically
optimised bases for w = 1_{3I} stay near the Christoffel lower bound, which favours a positive answer).

## Second pass (constructor B, finished 2026-12-08 19:59 PT; `constructor_B.md`, md5 023a6f14f732e6adfde739d9aebb81e0, commit 741cf5b7)
Target: Problem `prob:two` of the final paper (two clusters P_{n−1} ⊕ e_D P_{n−1}); not solved. Claims: **Theorem B1** — for every n ≥ 1 and every
real D, H = P_{n−1} ⊕ span{e_D} (0 with multiplicity n plus one point D; the configuration the paper names as not covered) has a 3.31-good pair:
Gram–Schmidt of 1, x, …, x^{n−1}, e_D under a semicircle weight W_L, L = 1.24 for D ≤ 1.17(n+1) (positivity of J_μ(Λ) for μ ≥ n+1 by a Sturm
argument, ratio bound by downward induction, geometric tail) and L = 3 above (Lemma 3.2 identity, Lemma 3.3, Watson's inequality, an integral
comparison for Σ|c_k|²); **Lemma 3.3** (uniform bound for partial sums of the Jacobi–Anger expansion under condition (3.1), by a contour shift);
**Proposition B2** (L = 3, D ≥ 1.56n: every second-cluster remainder r_l, l < n, is bounded by b_3(1 + a(0.2)) < 4.6 on I). Numerics N1, N2.
Missing: orthonormalising the remainders for D ≥ 1.56n (M1), the regime D ≤ n (M2), the window n ≲ D ≲ 3n.
- Blind reconstruction B, level 2 (bc-0a5776c0…, `blind_reconstruction_B.md`, md5 2d5c77a63b8673fee546a440f62528a7), finished 20:25 PT, from
  `blind_statements_B.md` only: R1 (Theorem B1) proved with C = 2.86 using R2 as stated (2.64 with a sharper R2), constants certified by interval
  arithmetic; R2 (Lemma 3.3) proved by a contour deformation, in the slightly sharper form (2/π)[log cot(δ/4) + 2 + δ]; R3 (Proposition B2)
  proved via an exact projection formula. None false. Numerically the construction's true constant is about 1.503.
- Hostile audit B (bc-a3ed64aa…, `audit_hostile_B.md`, md5 30b8ee51d975cf9c17f56c5a005c1bf5), finished 20:48 PT: nothing fatal; two serious
  issues. **Theorem B1 VALID WITH FIXES**, C = 3.31 survives: S1 — δ = 0.625 violates hypothesis (3.1) of Lemma 3.3 (sin(φ₀ − 0.625) = 0.56955 <
  0.5698), so step (i) of the "above" regime fails for n ≥ 4565 near D = 1.17(n+1); fix δ = 0.62 (a(0.62) = 2.85996 < 2.86); three intermediate
  bounds (3.673, 0.1754, 5.147) are also false as stated; corrected, C < 3.3048. Lemmas 3.1–3.3 and Proposition B2 VALID. Numerics: N1's n^{1/6}
  growth confirmed to n = 4096, but "the switched bases are ≤ 1.4" INVALID (1.69 on I, C ≈ 1.50); S2 — N2's "flat for D ≥ 3n, sup ≤ 1.33"
  comes from a too-coarse grid: resolved 1.354 at n = 256, still rising. Novelty: new as far as we can tell.

## Coordinator's verdict, second pass (20:50 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem B1** — for every n ≥ 1 and every real D, the space P_{n−1} ⊕ span{e_D} has a
C-good pair with C = 3.31 (with the hostile's fix δ = 0.62 and corrected intermediate bounds, C < 3.3048; the blind reconstruction independently
gives C = 2.86); **Lemma 3.3** (uniform bound for Jacobi–Anger partial sums); **Proposition B2** (bounded second-cluster remainders for
D ≥ 1.56n). The numerical claims N1, N2 are corrected as above and are not part of the verified statements. NEW AS FAR AS WE CAN TELL.
**N187 stays PARTIAL (stronger):** the general case and the two-cluster problem (D ≍ n) remain open. Paper: version 2 of
`paper/bounded-onb-exponentials/` after the third pass (constructor C, running) reports.

## Fourth pass (constructor D; `constructor_D.md`, md5 196a27c1d657a1a8e3b2a535fc985988, commit 70abe7d4)
Target: the open two-cluster test case 𝓗(Ξ_{n,m,D}) = P_{n−1} ⊕ e_D P_{m−1}. Claims: **Theorem 1** (m = 2: a C-good pair with C = 8.88 for all n and
D); **Theorem 2** (fixed m, |D| ≥ (1+ε)(n+m)/√2: explicit C(m, ε)); **Theorem 3** (m = 3: C = 5266 for all n and D); **Theorem 4** (every fixed m: a
C(m)-good pair for all n and D, C(m) not explicit) and **Corollary 4′** (a C(min(n,m))-good pair, by the symmetry of the two clusters); the
structure lemma S, node spacing (R1), Lemma H (dual-vector criterion), Lemma E, Proposition HD₃, Lemma A (Bessel ratio as an analytic function of
the order via a continued fraction and Worpitzky's theorem), Lemma T, Lemma Z, Proposition HD_m; numerics (sups ≤ 1.69 for m ≤ 8; slow growth for
m = n).
- Hostile audit D (bc-d9027b48…, `audit_hostile_D.md`, md5 3b66114bb23a250bfa21946cb8ff4618), finished 08:56 PT: **no fatal or serious error**, every
  constant reproduced in ball arithmetic. VALID: Lemma S, R1/R2 and node spacing, Theorem 1, Theorem 2, Lemma E / HD₃ / Theorem 3. VALID WITH FIXES:
  §6.4 / Theorem 4 / Corollary 4′ / the swap, and the numerics (cite DLMF 10.10.2, Worpitzky's theorem and Muldoon's monotonicity theorem; the L = 3
  kernel-density range is [0.60, 0.79]; numerical remarks understate the near-sharpness of the Bessel bounds). Novelty: Theorems 1–4 new as far as
  we can tell. (It also noted that `blind_statements_D.md` wrote e^{2πiDx} for the paper's e_D = e^{iDx}.)
- Blind reconstruction D (bc-32463230…, `blind_reconstruction_D.md`, md5 11b286d6b1cc31cd53effcbb7661796d): **level 1** (09:55 PT): R1 (Theorem 1)
  proved with C = 177 (qualitative), R4 (Theorem 2) proved qualitatively, in the paper's e^{iDx} normalisation (which implies the e^{2πiDx} reading;
  explicit constant for large D, and C = 10.72 for m = 2, ε ≥ 0.6541); R2, R3 not reconstructed (missing ℓ¹ bound on remainder coefficients for
  D ≲ n). **Level 2** (10:12 PT; statements of Lemmas S, R1, H, E, HD₃, A, T, Z, HD_m from `blind_statements_D_level2.md`): every lemma proved
  (Lemma A with the extra hypothesis ρ ≤ (1−θ)/2 = 0.1373, satisfied by the constructor's choice ρ = (1−θ)/3; Worpitzky gives convergence, a
  contraction argument identifies the limit as the Bessel ratio; HD₃ with T_i ≤ 2.62, 13.39, 18.57); R2 proved with C = 2190 (the above-regime part
  for n ≥ 25168, smaller n via the paper's (BE)); R3 proved (qualitative).

## Coordinator's verdict, fourth pass (10:13 PT)
**VERIFIED (hostile audit + blind reconstruction, levels 1–2), with the fixes of `audit_hostile_D.md` and the explicit hypothesis ρ ≤ (1−θ)/2 in
Lemma A:** **Theorem 4 / Corollary 4′ — for every fixed m, the two-cluster space P_{n−1} ⊕ e_D P_{m−1} has a C(m)-good pair uniformly in n and D;
hence a C(min(n,m))-good pair** (so a uniform bound can fail only when both clusters are large); Theorem 1 (m = 2, explicit C = 8.88; blind 177);
Theorem 3 (m = 3, explicit C = 5266; blind 2190); Theorem 2 (fixed m, separated clusters, explicit C(m, ε)). NEW AS FAR AS WE CAN TELL. Open: the
equal-cluster case m ≍ n (missing: a bounded orthonormal basis of the remainder space for m ≍ n; coefficient ℓ¹ norms grow like √n, so a proof must
exploit cancellation; numerically slow growth). **N187 stays PARTIAL (stronger).** Paper: version 3 of `paper/bounded-onb-exponentials/`.
