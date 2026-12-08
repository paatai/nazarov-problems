# AUDIT — riesz-max-principle (N047)

## Constructor A (bc-e1e1e6bf…, `constructor_A.md`, finished 2026-12-07 15:59 PT) — claims under audit
Main question (MP(3,s) for s ∈ [1,2)) NOT claimed; not refuted. Claims: sharp planar constant ρ_m(s) (L19); lower bounds C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m
for every integer m ≤ d−1 and C*(d,s) ≥ ρ_1(s) for 0 < s < 1 (so the Eiderman–Nazarov constant is unbounded near s = 1) (L14, L17); curvature boost
C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2}, C*(3,1) ≥ 1.8621 (L20); s = 1 on spheres (L12); (V3) and MP ⟺ density form (L1–L3); ∫|R^1μ|²dμ = c²(μ)/6 (L15).
Open: (ML_s) = N052(a) in ℝ³ for non-integer s (+ compactness), (ML_1) instability of the line. Numerics: all ratios bounded (caps 1.84 at s = 1; max 2.98).

## Launched (2026-12-07 15:59 PT)
- Hostile audit (all [proved] claims + literature): bc-12c0dcc5… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: R1 = L19, R2 = L14/L17, R3 = L20, R4 = L12, R5 = L1–L3, R6 = L15): bc-f3961d04… →
  `blind_reconstruction.md`.

## Hostile audit (bc-12c0dcc5…, `audit_hostile.md`), finished 2026-12-07 16:29 PT — recorded by the coordinator
No fatal error; every [proved] claim holds. VALID: L1–L7, L13, L17; L15 valid but known (Melnikov–Verdera 1995; Farag 2000). VALID WITH FIXES:
L19/Theorem 2.6 (ρ_m(s) is a supremum, approached but never attained); L14 and L20 (decimal lower bounds rounded the wrong way, e.g. 1.8621 → 1.8620;
Remark (b) of Theorem 4.7 unproved); L12/Theorem 4.1 (the thickening profile must be continuous); L16 (1.1997 → 1.19967). L9 (conditional) and L11 (open)
correctly tagged; L10, L18 support no proof; NOTE §5 states two numerical/heuristic claims without tags.
Independent numerics (evidence only): all planar constants match the closed forms to 12 digits; a direct ℝ³ computation of Theorem 4.7 at s = 1 gives
ratio 1.862025 (limit 1.862096).
Literature: sharp planar constant (Thm 2.6), blow-up lower bounds (Thm 4.5) and curvature boost (Thm 4.7) new as far as we can tell (EN18 has no citing
works); L15 known; the sphere result partly known.
Status: hostile passed; blind reconstruction (bc-f3961d04…) running.

## Blind reconstruction, level 1 (bc-f3961d04…, `blind_reconstruction.md`), finished 2026-12-07 16:57 PT — recorded by the coordinator
From `blind_statements.md` and NOTE §§1–5 only, own proofs. **All six claims VALID**: R1 (the off-plane field is an exact positive-kernel average of the
in-plane field ⇒ bound ρ_m(s); approached by truncated |y|^{s−m} profiles, never attained; also for signed f); R2 (for all 0 < s < m ≤ d − 1 — s ≥ 1 not
needed; ρ_1(s) ~ 2/(π(1 − s)), so the Eiderman–Nazarov constant blows up as s ↑ 1); R3 (sphere + rescaled profile at the pole: C*(3,1) ≥ 1.8620957…);
R4 (normal component −M/(2a) for the outward normal; constant C < 19.2, better than the claimed 2121); R5 ((V3) for all 0 < s < d with coefficient
exactly 1 and explicit C_1; MP ⟺ density form for s < d − 1); R6 VALID and KNOWN (Melnikov; Melnikov–Verdera 1995; exact untruncated for continuous
densities).
Blindness: the reconstructor disclosed that a keyword search displayed five lines of the forbidden NOTE §6 ledger AFTER all verdicts were final (status
line of the file). The verdicts were fixed before the exposure and the proofs are independent; accepted.

## Coordinator's verdict (2026-12-07 16:57 PT)
**VERIFIED (passed hostile audit and blind reconstruction):** the sharp planar constant ρ_m(s) for m − 1 ≤ s < m (supremum, not attained; Theorem 2.6);
C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m for every integer m ≤ d − 1, all 0 < s < m (Theorem 4.5; in particular the EN18 constant blows up as s ↑ 1); the curvature
boost C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2}, C*(3,1) ≥ 1.8620 (Theorem 4.7, decimals rounded down; Remark (b) unproved — drop or label); s = 1 on round spheres in
ℝ³ (Theorem 4.1, continuous thickening; constant ≤ 2121, blind: < 19.2); (V3) and MP ⟺ density form (L1–L3); far-field and two-point bounds (L4, L13).
Known: the Menger identity L15 (Melnikov–Verdera 1995; Farag 2000); the sphere result partly known. Open: MP(d,s) for 1 ≤ s < d − 1 (main instance d = 3,
s ∈ [1,2)); missing lemmas (ML_s), (ML_1). **N047 = PARTIAL in repo.** Paper next (apply the hostile fixes; cite L15 as known).

