# Blind reconstruction B2 (level 2) — Proposition P9 (block-structured exponential sums)

Role: blind reconstructor, **level 2** (statements of the key lemmas C1, NT, Nik, Mar, PP given without proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3, `paper/turan-constant/main.tex`. NOT read: `constructor_A.md`, `code_A/`,
`NOTE.md` §§4–7, `audit_hostile.md`, `AUDIT.md`, other blind files.

Started: 2026-12-07 04:42 UTC.

## 0. Claims to reconstruct
- (Nik) For f ∈ E_{s0} with frequencies in [0, Λ0]: sup_I|f| ≤ N ‖f‖_{L²(I)}, N = √2 (2A_N)^{s0−1}, C_2 = N².
- (Mar) sup_I|f'| ≤ M_0 sup_I|f| with M_0 = M_0(s0, Λ0).
- (PP) |∫_W |P|² − ∫_W ‖h‖²| ≤ c_4 T² H, c_4 = 5 C_2 max{M_0, M_0²}, T = 2π/D ≤ 1/4, W = [a, a+T] ⊂ I.
- (P9) sup_I|P| ≤ C √m e^{B_9(x)(n−1)} sup_{I\E}|P|, B_9(0+) = 0 (claimed O(x^{1/6})), constants depending only on s0, Λ0, κ.
- (C1) used as established (verified).

## 1. Plan
1. (Nik) from (NT) with F = {|f| ≤ ‖f‖₂ /√(something)} via Chebyshev.
2. (Mar) via factorization or via a compactness/normal-family style argument; record which constant.
3. (PP) expand |P|² = Σ_{j,k} e^{i(j−k)Dt} h_j \bar h_k over one period; integrate by parts once; bound the off-diagonal
   sum with Hilbert's inequality.
4. (P9) large-D: good periods, sum (PP), compare ∫_G |P|² with H; C1 on each good period; sup_I|P| ≤ √(m C_2 H).
   small-D: C1 directly (spread ≤ (m−1)D + Λ0 ≤ ...).
5. Check constants depend only on (s0, Λ0, κ).

## 2. Progress log
- 04:4x — skeleton written. Next: read `paper/turan-constant/main.tex` for the precise form of NT / C1-like statements.
