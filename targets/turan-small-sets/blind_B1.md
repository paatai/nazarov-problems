# Blind reconstruction B1 (level 2) — Theorem M (finitely many clusters with small spread)

Reconstructor: blind B1. **Level 2** (statements of C1, NT, Ing, Kol, Lemma W, Lemma RF given without proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3, `paper/turan-constant/main.tex`. Not read: `constructor_A.md`, `code_A/`,
`NOTE.md` §§4–7, `audit_hostile.md`, `AUDIT.md`, other blind files.
Started 2026-12-07 04:42 UTC.

## 0. Claims to reconstruct
- **Lemma W.** Q polynomial of degree N, K>0: |{s∈R : |Q'(s)| ≥ K|Q(s)|}| ≤ C_Z N/K; the set is a union of ≤ N+1 closed intervals.
- **Lemma RF** (relative freezing; statement as in the task).
- **Theorem M** (m clusters, each with spread ≤ κ(n_c−1), arbitrary cluster shifts ω_c): sup_I|P| ≤ C_m e^{B_m(x)n} sup_{I\E}|P|, B_m(0+)=0.
- **m = 2** sanity check.

## 1. Plan
1. Lemma W: write |Q'/Q| = |Σ 1/(s−z_j)|, use Kolmogorov weak (1,1) for the Cauchy/Hilbert transform of the counting measure of
   zeros (handle the real part = Hilbert transform of Poisson-smoothed measure, imaginary part = Poisson integral); interval count by
   real-algebraic counting of the set {|Q'|² − K²|Q|² ≥ 0} (a real polynomial of degree 2N in s).
2. Lemma RF: factorization of each h_g (Theorem A of the paper), freezing on windows of length 4π/γ, Ingham + Nazarov–Turán.
3. Theorem M: induction on m; scale selection for the gaps; groups; one group → C1; ≥2 groups → RF on good set + induction.
4. m = 2 check.

## 2. Progress log
- 04:45 skeleton created.
- 04:52 Read paper Thm A (factorization p = C e^{βz} Q R, Langer (a),(b), far-zero lemma, Re β bound). Reconstruction plan fixed:
  * Lemma W: Re(Q'/Q) = π·H(μ), μ = Σ P_{|b_j|}(·−a_j) + Σ_{real zeros} δ_{a_j}, ‖μ‖ = N  ⇒ Kolmogorov; |Im(Q'/Q)| ≤ π·(Poisson sum),
    Chebyshev. Gives C_Z = 2π(1+C_H) (H normalized as (1/π) p.v.∫). Interval count: {|Q'|² − K²|Q|² ≥ 0}, a real polynomial of
    degree exactly 2N with negative leading coefficient ⇒ ≤ N components (better than N+1).
  * RF: per group, factor h_g at centre 1/2 with W = 1 (θ = 1/2). Need |β| fully (not only Re β): **Im β bounded by the argument
    change along a horizontal segment** (Langer count applied to Im(ξ̄ p(x+iy_0)), a (2n−1)-term sum of spread 2σ). With η = 1/2:
    |Re β| + |Im β| + sup_I |R'/R| ≤ 13.584(n_g−1) + 3.802σ_g — this reproduces the stated K_0 = 13.6(n_g−1)+3.81σ_g exactly.
    Lemma W threshold K = ε_0γ/(8π) ⇒ total log-derivative ≤ ε_0/ℓ on good windows, ℓ = 4π/γ ⇒ relative freezing error ≤ e^{ε_0}−1.
    Then NT on J∩S (|J∩S| ≥ |J|/2) + Ingham ⇒ Σ|a_g| ≤ (Γ_k/2)(m_S + δΣ|a_g|). Window count with a shift-averaged grid
    reproduces the stated measure bound (even slightly better).
  * Thm M: scales Γ^{(i)} = n x^{−i/(2m)}, i = 0..m; ≤ m−1 gaps of the band union, m windows ⇒ an empty window [Γ^{(i*)},Γ^{(i*+1)}).
    Merge gaps < Γ^{(i*)}. One group ⇒ C1 (spread ≤ κn + (m−1) n x^{−(m−1)/(2m)}). ≥ 2 groups ⇒ RF with γ = Γ^{(i*+1)}, then
    induction hypothesis on each group with exceptional set I\G, |I\G| ≲ x^{1/(2m)}.

## 3. Verdicts (to be filled)
- (1) Lemma W: pending
- (2) Lemma RF: pending
- (3) Theorem M: pending
- (4) m = 2: pending
