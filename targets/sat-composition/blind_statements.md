# Blind reconstruction — statements only (target sat-composition, problem N167)

Allowed reading: `NOTE.md` §§1–5 (source quotes, precise statement, known results, case split, false routes — NOT §6, the claim ledger); the VERIFIED work on the
WAT conjecture in this repository (`targets/wat-conjecture/constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, and the paper
`paper/wat-conjecture/main.tex`) — you may cite its lemmas; the published literature (download to /tmp only). Forbidden: `targets/sat-composition/constructor_A.md`,
`targets/sat-composition/code_A/`, NOTE §6, every audit file of this target, `targets/sat-composition/AUDIT.md`.

Notation. φ: 𝔻 → 𝔻 holomorphic; C_φ f = f∘φ on H²; S the shift; T_n := S^{*n} C_φ S^n, so T_n f = P_+(ψ^n · (f∘φ)) on 𝕋, where ψ = ζ̄φ (P_+ the Riesz projection).
E := {ζ ∈ 𝕋 : |φ(ζ)| = 1}; J(z) := (1 − |φ(z)|)/(1 − |z|); β(ζ) := liminf_{z→ζ, z∈𝔻} J(z) (UNRESTRICTED lim inf); O_> := {ζ ∈ 𝕋 : β(ζ) > 1}; E_fin := {ζ ∈ E : β(ζ) < ∞}.
C_φ is strongly asymptotically Toeplitz (SAT) if T_n converges in the strong operator topology (then necessarily to 0 when φ ≠ id).

## Claims to reconstruct (prove or refute each, with your own proof)

**S1 (limit formula).** If φ is not a rotation, then for every g ∈ H²: ‖P_+(ψ^n g) − 1_{E∩O_>} ψ^n g‖_2 → 0, hence lim_n ‖P_+(ψ^n g)‖_2² = ∫_{E∩O_>} |g|² dm. In particular
lim_n ‖T_n f‖² = ∫_{E∩O_>} |f∘φ|² dm for every f ∈ H².

**S2 (characterization).** For φ ≠ id: C_φ is SAT ⟺ m(E ∩ {β ≥ 1}) = 0 (β < 1 a.e. on E) ⟺ for a.e. ζ ∈ E the angular derivative exists with |φ′(ζ)| < 1.

**S3 (inner functions).** If φ is inner and not a rotation, a = φ(0), then lim_n ‖T_n 1‖² = m(O_>) ≥ arccos(|a|)/π, with equality when φ is a disc automorphism.

**S4 (arcs; converse of Nazarov–Shapiro Theorem 3.4).** If φ extends continuously to an open arc V ⊂ 𝕋 with |φ| = 1 on V, |φ| < 1 a.e. off V, then C_φ is SAT
⟺ |φ′| ≤ 1 a.e. on V (state the precise regularity you need).

Decide each claim. Pay particular attention to: the two mechanisms (where β > 1, φ/z maps a region adjacent to the boundary into 𝔻, so the mass of ψ^n g on
E ∩ O_> should stay in H²; where β < 1, z/φ does, so the mass should leave H²); the use of Cauchy's theorem on sawtooth/truncated regions and Carleson-measure
bounds; uniformity over n; the null sets ({β = 1} ∩ E is null for non-rotations by the WAT work); the case φ(0) = 0 (consistency with the known answer).

## Output
Write `targets/sat-composition/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the
key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
