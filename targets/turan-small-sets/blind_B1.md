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

## 3. Verdicts (to be filled)
- (1) Lemma W: pending
- (2) Lemma RF: pending
- (3) Theorem M: pending
- (4) m = 2: pending
