# Blind reconstruction — statements only (target wat-conjecture, problems N166 and N228)

Allowed reading: `NOTE.md` §§1–5 (source quotes, precise statement, known results, case split, false routes — NOT §6, the claim ledger), the published
literature (download to /tmp only; e.g. Nazarov–Shapiro 2007, Shayya 2011, standard texts on boundary behaviour: Julia–Carathéodory, Löwner's lemma,
Lusin–Privalov, Shapiro's book on composition operators). Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file, `AUDIT.md`.

Notation. φ: 𝔻 → 𝔻 holomorphic; boundary values φ(ζ) (nontangential limits, a.e.); E := {ζ ∈ 𝕋 : |φ(ζ)| = 1}; m normalized arc length; ψ(ζ) := ζ̄ φ(ζ) on E;
λ_k := ψ_*(ζ^k 1_E dm) (a complex measure on 𝕋; λ_0 ≥ 0). Julia quotient J(z) = (1 − |φ(z)|)/(1 − |z|); β(ζ) := liminf_{z→ζ, z∈𝔻} J(z) ∈ [0, ∞] (the
UNRESTRICTED lim inf); E_fin := {ζ ∈ E : β(ζ) < ∞}; O_> := {ζ ∈ 𝕋 : β(ζ) > 1}. "Rotation": φ(z) = ωz with |ω| = 1.
WAT conjecture (Nazarov–Shapiro 2007): if φ is not a rotation, then \widehat{φ^n}(n − k) = ∫_𝕋 φ^n ζ̄^{n−k} dm → 0 as n → ∞ for every fixed k ∈ ℤ.
Shapiro's question: the case k = 0, [z^n] φ(z)^n → 0.

## Claims to reconstruct (prove or refute each, with your own proof)

**W1 (main theorem).** If φ is not a rotation, then λ_0 is absolutely continuous with respect to m. Consequently λ_k ≪ m for every k, every λ_k is a
Rajchman measure, and the WAT conjecture and Shapiro's question hold for every non-rotation φ. (Check carefully the reduction \widehat{φ^n}(n − k) → 0 ⟺
Rajchman property of λ_k, including the contribution of 𝕋 ∖ E.)

**W2 (the critical set).** If φ is not a rotation, then m({ζ ∈ E_fin : β(ζ) = 1}) = 0.

**W3 (finite angular derivative).** If φ is not a rotation, then ψ_*(m|_{E_fin}) ≪ m.

**W4 (the part where β > 1).** For every φ, ψ_*(m|_{E ∩ O_>}) ≪ m, with locally bounded density. (Note E ∖ E_fin ⊂ O_>.)

Decide each claim. Pay particular attention to: the precise form of the Julia–Carathéodory theorem you use (unrestricted lim inf vs nontangential limits;
existence of angular limits of φ′ where β < ∞); the uniqueness theorem you use for functions with angular limit 0 on a set of positive measure
(Lusin–Privalov for meromorphic/holomorphic functions, its exact hypotheses); the passage from nontangential information to differentiability of the
boundary map relative to a compact set (Lusin/Egorov arguments); harmonic-measure subordination (Löwner's lemma) on a subdomain whose boundary contains an
arc of 𝕋, including the treatment of tangential approach and of Borel versus open sets. If W1 is false, give a counterexample.

## Output
Write `targets/wat-conjecture/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with
the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
