Curated by Paata Ivanisvili

# Audit record — target `kostlan-variance-limit` (N094: the limit of n^{−m/2} Var N for Kostlan's ensemble)

## Constructor A (bc-2dba8c15; eighth pass, rank 5; final 2026-12-21 06:47 PT)
`constructor_A.md` (md5 1d47310c…, 676 lines; no code). STATUS: PARTIAL.

**Claims:**
- Theorem A: lim n^{−m/2} Var N(f_n) = 2|𝕊^m| σ²_BF(m) for every m ≥ 2. σ²_BF(m) is the Bargmann–Fock constant of
  Beliaev–McAuley–Muirhead (Theorem 1.2), which equals McAuley's (arXiv:2601.04002 v2, Theorem 2.3(1)).
- Corollary A.1: the limit is positive (BMM24 Theorem 1.3), which gives a second proof of item (1)(b) with the constant identified.
- Corollary A.2: the same limit holds for nodal domains.
- Corollary A.3: for the ℝP^m count, n^{−m/2} Var → vol(ℝP^m)σ²_BF for m = 2 (all n) and for odd n (all m).
- Proposition C:
  - (a) N(𝕊^m) = 2N(ℝP^m) − N_self;
  - (b) N_self = 1 for odd n, and N_self = n mod 2 for m = 2;
  - (c) for m ≥ 3 and even n ≥ 4, P(N_self ≥ 2) > 0, which refutes the planner's claim. This agrees with K3 of
    `targets/algebraic-variance/`, found independently.
- Theorem B (the CLT, normalization n^{m/4}): NOT proved. The missing lemma is a stratified BV structure for block counts on
  coefficient space.

**Route:** the variance identity of `targets/kostlan-variance/` is rewritten as a signed two-point Kac–Rice integral whose weights
are the jumps at the two singular points. On a good event, a jump is twice the jump of a local count in a ball of fixed radius; the
factor 2 is the antipodal copy. The Palm local fields converge to Palm Bargmann–Fock fields, and the uniform two-point bounds give
dominated convergence. The good event has probability → 1 because a Palm Bargmann–Fock field has at most one unbounded nodal
component. This is Severo's uniqueness theorem (IMRN 2023, Corollary 1.2), transferred by Cameron–Martin (his Lemma 2.4) and a
flow-stability argument. No finite-range approximation is used.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (§12).
- The proposed sheet text is in §13. It also proposes N094 item (4), as do `trig-variance-lower` and `algebraic-variance`;
  items are numbered in the order they are verified.

**Checks launched 06:52 PT:**
- hostile audit A (bc-4e816bf1), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-8d69c466), level 1, from `blind_statements_A.md` (claims H1–H5).
