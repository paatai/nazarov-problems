# exp-sum-zeros — Hostile audit (with literature duty) of constructor_A.md (save 14)

Auditor: hostile auditor (fresh agent). Version audited: `constructor_A.md` as of 2026-12-07 02:02 (status line "save 14"),
`code_A/` as of the same time. Status of this file: IN PROGRESS (save 2).

## Summary
(to be written)

## FINAL VERDICT per claim
(to be written)

## Detailed checks
(in progress)

### Sources verified against the original texts (save 2)
- Hayman, *Differential inequalities and local valency*, Pacific J. Math. 44 (1973) 117–137 (scan text in /tmp/hayman.txt).
  Theorem 7 (p. 123): "If y(z) is the exponential polynomial (1.3) then y(z) has at most n − 1 zeros in
  |z − z_0| < Δ^{−1} max{0.025, 0.15 n^{−1/2}}", where (1.3) is y = Σ p_ν(z) e^{ω_ν z}, Σ(deg p_ν + 1) = n, Δ = max|ω_ν|.
  The quote in NOTE.md §3 is CORRECT (and it covers quasi-polynomials, i.e. repeated frequencies). Proof: n > 36 from
  Theorem 6, n ≤ 36 from Kim's Theorem C / Theorem E.
- Tijdeman, *On the number of zeros of general exponential polynomials*, Indag. Math. 33 (1971) 1–7 (= Nederl. Akad.
  Wetensch. Proc. Ser. A 74). Verified only as quoted by Hayman (p. 118): N_R ≤ 3(n − 1) + 4RΔ for the disc of radius R,
  and [Tijdeman, Thm 2] = Hayman's Theorem A: N_R ≤ n − 1 if RΔ ≤ min{n^{−2}, 24^{−2}} (exponent −2 read from the scan of
  Theorem B, "(n+1)^{−2}, (24)^{−2}"). The original Tijdeman paper was not accessible; the NOTE quote agrees with Hayman's.
- Meckes–Meckes, *Spectral measures of powers of random matrices*, Electron. Commun. Probab. 18 (2013), arXiv:1210.2681
  (source in /tmp/ha_esz/powers.tex). Appendix, Theorem 15: U(N) with uniform measure and the Hilbert–Schmidt metric
  satisfies LSI with constant 6/N, where LSI with constant C means Ent(f²) ≤ 2C ∫|∇f|², |∇g|(x) = limsup |g(y)−g(x)|/d(y,x).
  Corollary 17: for M = U(N_1)×…×U(N_k) with the L²-sum of HS metrics, F: M → ℝ L-Lipschitz, independent Haar U_j:
  P[F ≥ EF + t] ≤ e^{−Nt²/(12L²)}, N = min N_j (Herbst argument). Numbering (shared counter thm/cor/lemma/prop) checked:
  T:LSI is item 15, T:unitary-concentration is item 17. So (C_12) as used in A6/A7 is EXACTLY the cited statement (k = 1).
- Khovanskii–Yakovenko, *Generalized Rolle theorem in ℝ^n and ℂ*, J. Dynam. Control Systems 2 (1996) 103–123 (scan from
  the first author's web page, /tmp/ha_esz/ky.pdf). Theorem 1: f meromorphic in an open neighbourhood of Γ ⇒
  V_Γ(f) ≤ V_Γ(f′) + κ(Γ)/2π + (θ_0 − θ_1)/2π; Corollary 2: "If Γ is the boundary of a convex bounded plane domain, then
  V_Γ(f) ≤ V_Γ(f′) + 1" (V extended by continuity to functions with zeros on Γ). Theorem 2: for a bounded convex domain
  U, Chebyshev excess s(d, Λ, U) ≤ (1/π)ℒ_U(Λ) ≤ (1/π)ℒ_ℂ(Λ) diam U, with ℒ_ℂ(Λ) the shortest polyline through Λ, and
  ℒ_ℂ(Λ) < 2(√#Λ + 1) diam Λ (Corollary of Lemma 4). For a disc ‖w‖_U = 2r|w|, so ℒ_U = 2rℒ_ℂ: exactly A3.
  KY §3.3 also quotes Voorhoeve (Math. Z. 151 (1976) 277–294): in a circular disc, N ≤ 2(d−1) + (1/π) diam Λ · diam U
  ((3.4) of KY; the scan of the preceding sentence is garbled).
- Nazarov, Algebra i Analiz 5:4 (1993), archived AMS-TeX draft (/tmp/paper.tex, 5506 lines). Lemma 4.2 (lines 4632–4683),
  Turán interval lemma (lines 4590–4598), Turán's power-sum lemma (1.2) (lines 628–702), Langer's Lemma 1.3 (lines 888–893,
  proof 1046–1093). Details in the per-claim checks below.

## Literature
(in progress)

## Required fixes
(to be written)
