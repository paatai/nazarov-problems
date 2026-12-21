Curated by Paata Ivanisvili.

# Blind reconstruction A, LEVEL 2 — statements of the key lemmas for L2 and L4 (target `plane-wave-level`, N225)

You are the same BLIND RECONSTRUCTOR, now at level 2. At level 1 you proved L1, L3 and L5, and parts of L4. L2 (the variance at every
level) and the rest of L4 were not reconstructed: your route needed a multiplicity bound for islands at ℓ > 0, which L5 rules
out. Below are the statements, without proofs, of the lemmas on which the constructor's proof of L2 and L4 rests. Prove each one
yourself, or find the failing step or a counterexample. Then decide L2 and L4.

**Allowed reading:** everything allowed at level 1 (`blind_statements_A.md`), your own level-1 file `blind_reconstruction_A.md`, and
your own code `code_blind_A/`.

**Forbidden, as before:**
- every other file in `targets/plane-wave-level/`: `constructor_A.md`, `code_A/`, `audit_hostile_A.md`, `code_audit_A/` and
  `AUDIT.md`;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of these files.

**Write only:**
- `targets/plane-wave-level/blind_reconstruction_A2.md`; do not edit your level-1 file;
- new code in `targets/plane-wave-level/code_blind_A/`, with names ending in `_l2.py`.

## Notation
- F, ℓ, D(R), N_ℓ, N^<_ℓ (pits) and N^>_ℓ (islands) are as in the level-1 brief.
- For a function u on ℝ², E_R(u) := {x ∈ D̄(R) : u(x) ≥ ℓ}, and P_R(u) is the number of connected components of E_R(u) that meet
  ∂D(R).
- A hole of a compact set Q ⊂ ℝ² is a bounded component of ℝ² ∖ Q. ∂_τ is the unit-speed derivative along ∂D(R), and ∂_r the
  radial derivative.
- χ_int(R) := Σ sgn det ∇²F(x), over the critical points x ∈ D(R) of F with F(x) > ℓ.
- χ_∂(R) := Σ ε(y), over the critical points y of F|_{∂D(R)} with ∂_rF(y) > 0 and F(y) > ℓ. Here ε(y) = +1 if y is a local
  maximum of F|_{∂D(R)}, and −1 if it is a local minimum.

## Statements (proofs omitted)
- **E (topological identity).** Let u be a real-analytic solution of Δu + u = 0 on ℝ². Assume ℓ is a regular value of u, and no
  y ∈ ∂D(R) has u(y) = ℓ and ∂_τu(y) = 0. Then E_R(u) is a compact region bounded by finitely many piecewise smooth Jordan curves,
  and
  N^>_ℓ(R;u) − N^<_ℓ(R;u) = χ(E_R(u)) − P_R(u).
  More precisely:
  - the components of E_R(u) that miss ∂D(R) are exactly the closures of the islands U with Ū ⊂ D(R);
  - the holes of the components of E_R(u) correspond bijectively to the pits;
  - each component Q has χ(Q) = 1 − (number of holes of Q).
- **MF (Morse formula).** Almost surely:
  - (g1) no x ∈ ℝ² has ∇F(x) = 0 and F(x) = ℓ;
  - (g2) every critical point of F is non-degenerate;
  - (g3) no y ∈ ∂D(R) has F(y) = ℓ and ∂_τF(y) = 0;
  - (g4) every critical point of F|_{∂D(R)} is non-degenerate;
  - (g5) ∇F ≠ 0 on ∂D(R).

  Consequently, almost surely χ(E_R(F)) = χ_int(R) + χ_∂(R).
- **K (the signed count).** Var χ_int(R) ≤ C_ℓR³ for all R ≥ 1. (For squares [−N,N]² in place of D(R), Di Bernardino, Shevchenko and
  Todino, arXiv:2406.01725, ALEA 23 (2026), give the exact variance asymptotics of this quantity. You may use their result for
  squares after checking its hypotheses, but give your own proof for discs.)
- **∂ (boundary terms).** For R ≥ R_0: E[χ_∂(R)²] + E[P_R(F)²] ≤ C_ℓR².
- **Assembly.** By E and MF, almost surely
  - N^>_ℓ = N^<_ℓ + χ_int + χ_∂ − P_R, and
  - N_ℓ = 2N^<_ℓ + χ_int + χ_∂ − P_R.

  For ℓ ≥ 0, combine this with L1 for the pits. For ℓ < 0, apply L1 to −F for the islands, and use the same identity for the pits.
  Together these give L2.
- **Rectangles (for L4).** The same statements hold with D(R) replaced by an open rectangle RD centred at 0, or by BMM's boxes:
  - in E, transversality is required on the four open sides, and the level is not crossed at the corners;
  - in MF, the strata are the interior, the four open sides and the four corners, and the corners contribute at most 4 in absolute
    value;
  - in K, D(R) is replaced by RD;
  - in ∂, the boundary is the four sides.

  With L1 for rectangles, this gives L4.

## What to deliver
- For each of E, MF, K, ∂, the assembly and the rectangle version: VALID (your own complete proof), INVALID (the failing step or a
  counterexample), or NOT RECONSTRUCTED (the precise missing step). Then give your verdicts on L2 and L4. Record that this is a level-2
  reconstruction.
- Check the hypotheses of every external theorem you use: Kac–Rice with marks, finiteness of moments of the number of critical points,
  Morse theory on a manifold with boundary or corners, and duality in the plane. Check also the measurability of the counts.
- Say where K uses the specific structure of the random plane wave, beyond stationarity and smoothness.
- Your stronger power in L3 passed only your check and will not be recorded; you need not revisit it.
- Numerics are evidence only: at most 2 cores, `nice -n 10`, files < 1 MB. Constants are not to be chased.
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands. COPY (never move or delete) files from the shared tool-output folder of this session.
