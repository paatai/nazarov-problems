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

