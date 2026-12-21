# AUDIT — target `kostlan-variance` (problem N094)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-20 23:16 PT)
`constructor_A.md` (md5 6030a210…, 682 lines) and `code_A/`.

**Claims:**
- **Theorem 1:** Var N(f_n) ≤ C_m n^{m/2} for Kostlan's ensemble on S^m, every m ≥ 2 and n ≥ 1, with an effective C_m. This is
  the volume order, the natural guess named on the sheet; before, only the trivial bound n^{2m} was known.
- **Corollary 2:** the same bound for nodal domains.
- **Method:** a transplant of the verified N096 BV / heat-flow identity. New ingredients:
  - a jump bound |J| ≤ 2 in every dimension and Morse index (an antipodal pair of events);
  - a null singular discriminant set;
  - a new near-diagonal time-integral lemma, since N096's Minkowski step fails for m ≥ 3;
  - explicit Kostlan two-point non-degeneracy, uniform in n ≥ 3.
- **Numerics:** Monte Carlo on S² gives Var N / n ≈ 0.35–0.40, flat for n = 16 … 1024.
- **Novelty, by the constructor:** new as far as it can tell. The closest results are Beliaev–McAuley–Muirhead (Euclidean)
  and Beliaev–Muirhead–Rivera.
- **Stretch:** a lower bound on S² is open; Nazarov–Sodin 2020 does not apply as stated.

**Next:** a fresh hostile audit (`audit_hostile_A.md`) and a fresh blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims K1–K4).
