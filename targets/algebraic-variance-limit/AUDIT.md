Curated by Paata Ivanisvili

# Audit record — target `algebraic-variance-limit` (N094, eleventh pass, rank 2)

## Constructor A (bc-15d967da; eleventh pass, rank 2; final 2026-12-21 10:07 PT)
`constructor_A.md` (md5 d34579c4…, 566 lines). No numerics; `code_A/` is empty.
STATUS: PROVED (constructor's claim) for all four parts of Theorem V_X; no missing lemma.

**Setting:** as in N094 item (5): a real projective manifold X of dimension m ≥ 2 with ℝX ≠ ∅, a positive real Hermitian line
bundle (L, h), g the metric of (i/2)R^L on ℝX; N_d the number of components of Z(s_d) ∩ ℝX for the standard Gaussian real section.

**Claims:**
- C1, Theorem C (part (c), the fallback): Kostlan on ℝP^m, m ≥ 2, along all n: n^{−m/2} Var N'_n → ½|𝕊^m|σ²_BF(m). C2: the
  self-antipodal count has variance o(n^{m/2}), exactly the condition in N094's "What remains"; C3: n^{−m/2}|Var N(f_n) − 4 Var N'_n|
  → 0; C4: the same limit for the nodal domains of ℝP^m. C5–C6: the BV identity, the signed two-point formula and localisation for
  N' and N_self.
- C7–C12: Theorem P of the verified `algebraic-variance` rewritten as an integral over base points with a frame-free jump weight
  (handles a non-trivial ℝL^d); d^{−m/2} Var N_d = ∫ I_d dV_g with sup_{p,d}|I_d| < ∞ (off-diagonal decay [MM15, Thm 0.1]);
  localisation on ℝX with factor 1 (the good event uses only B(p, R); uniqueness of the unbounded component is a statement about the
  Bargmann–Fock field only); Palm regularity; Palm convergence at a fixed base point from the near-diagonal expansion
  [DLM06, Thm 4.18′] through explicit chart transitions; dominated convergence in p instead of uniform Palm convergence.
- C13, Theorem V_X(a): lim d^{−m/2} Var N_d = vol_g(ℝX)σ²_BF(m). C14, V_X(b): the same for nodal domains ([AV] Cor. D).
  C15, V_X(d): the double cover, Var Ñ_d ~ 4 vol_g(ℝX)σ²_BF d^{m/2}, and Var N^conn_d = o(d^{m/2}); for X = ℂP^m this recovers item
  (6) and C2.
- Literature (§11): NEW AS FAR AS WE CAN TELL (m = 1 known: Letendre–Puchol, Ancona–Letendre, Dalmao); two items seen only through
  metadata (a 2026 monograph of Armentano–Azaïs–Dalmao–De Castro–Delmas–León; a 2025 lecture-notes chapter of Estrade–Fournier).

**Not claimed:** a central limit theorem; Palm convergence uniform in p; effective constants.

**Other notes:** the method is that of N094 items (5) and (6); McAuley (McA26 §2.5) anticipated manifold limit theorems. The proposed
sheet text is §13 (item (N), optional edits to the top summary, item (6) and the remark after (5), a proof-sketch bullet, a novelty
bullet, a "What remains" replacement, bibitems LP19 and AL21); the attack list is §12.

**Launched 10:13 PT:**
- hostile audit A: bc-a58f5bea;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims P1–P6): bc-a7fa2ee4.

**Open:** hostile audit A (bc-a58f5bea); blind A (bc-a7fa2ee4).
