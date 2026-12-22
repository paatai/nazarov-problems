Curated by Paata Ivanisvili

# AUDIT — target `nodal-half-plane` (N093, part (a), m = 2; 22 December 2026, PT)

**Question.** As for `nodal-slit-plane`: are the nodal domains of a planar stationary Gaussian field, in particular of the random plane wave, bounded almost surely? Here: complements for half-planes.

## Verdict (22 December 2026, 02:48 PT): VERIFIED — two complements
- **Theorem 1, Corollary 2.** Let ∫|ω|⁶dρ < ∞, let ρ not be carried by a line through 0, ρ{ω₁ = c} = 0 for all c, and suppose that almost surely only finitely many nodal domains are unbounded. Then almost surely all nodal domains and level lines in all half-planes {x₂ ≥ t}, {x₂ ≤ t} are bounded, and for fixed t every unbounded nodal domain or nodal line meets {x₂ = t} in an unbounded set. No symmetry is assumed.
- **Theorem 3 (rates).** F isotropic, spectral measure in an annulus {a ≤ |ω| ≤ b}, for instance the random plane wave; H a half-plane. A unit segment of ∂H meets a component of Z(F) ∩ H of diameter > R with probability ≤ CR^(−c). The component of {x ∈ H : F(x) ≠ 0} that contains a given point of ∂H has diameter > R with probability ≤ C(log R)^(−c). c, C depend only on a, b.

Theorem 3 uses 𝔼M_R² ≤ CR^(2−2c) for the number of long nodal arcs (`nodal-large-components`, Theorem 2; verified, sheet N091).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | d61fce5eb3e6cece34faaae83a71a647 (audited), ac30a5b4e99368f3a68d65c5278fc1b3 (now) | only "Errata after the audit" was added |
| `audit_hostile_A.md` | 4acd4af37e4018dc2498b96529eb4e04 | hostile audit |
| `blind_statements_A.md` | a0ebf16701d2ead398446480532aa908 | statements given to the reconstruction (version of 01:28 PT). The reconstruction names the md5 of the version of 01:01 PT (196a6ca0…), but its statements, hypothesis (G) and numbering are those of the present version; compared one by one |
| `blind_reconstruction_A.md` | dad41587549ad712074b70a6ac459ad1 | blind reconstruction, level 1 |

`code_audit_A/`, `code_blind_A/`: simulations for the random plane wave; no proof uses them.

## Checks
- **Hostile audit A** (final 02:10 PT): Theorem 1, the example by Severo's theorem, Corollary 2 and Theorem 3 VALID; two small fixes. It also checked the earlier longer version (fields with a rotation symmetry), which is now contained in `nodal-slit-plane`.
- **Blind reconstruction A** (level 1; complete 02:13 PT, final 02:15 PT): all statements VALID with own proofs.
- **Third reading** (02:18–02:21 PT) by the recorder, who is the hostile auditor of `nodal-slit-plane` and had no part in the two checks here: both proofs of Theorem 1 and of Theorem 3 read line by line; no gap.

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Theorem 1, components that meet ∂H | finitely many half-lines, so none by stationarity; at most one domain, its sign is invariant under shifts | infinitely many domains with alternating signs on ∂H would force infinitely many in the plane |
| Theorem 3 (ii), idea | the two signs do not coexist near a long boundary segment; many distant places; halving a(R^A) ≤ ½a(R) + CR^(−1/2) | each interval of ∂H has a sign, which small shifts do not change; signs on scales s_k are almost independent fair signs |
| Theorem 3 (ii), mixing | Beliaev–Muirhead–Rivera 2020, Corollary 1.2 | own proof with angular modes and maximal correlation |

## What was checked twice and what once
All statements above were checked twice and are on the sheet: Theorem 3 as Theorem B; Theorem 1 as a remark after Theorem A.

## Fixes
F1, F2 of the audit and three remarks: errata at the end of `constructor_A.md`.

## Known and new
- New as far as we can tell: the rates in Theorem 3 (the qualitative statement follows from Muirhead–Rivera–Vanneuville 2023, Corollary 4.11).
- Theorem 1 is an adaptation of the theorem of Klausen and Kravitz (arXiv:2602.12261, Theorem 1.2) for percolation on ℤ² to smooth fields; new as a statement, not as an idea. For fields with the symmetries of the square, components that meet ∂H: Muirhead–Rivera–Vanneuville.

## Open
A power of R in Theorem 3 (ii); any rate for the plane cut along a ray; half-planes without symmetry if infinitely many nodal domains may be unbounded (then the statement can be false: F(x) = f(x₂)).

## Recorded
22 December 2026, 02:48 PT: sheet N093 (Theorem B), together with `nodal-slit-plane`; see the last section of `targets/nodal-slit-plane/AUDIT.md`.

## Credits added after the paper audits (22 December 2026, 04:33 PT)
Paper: `paper/nodal-domains-bounded` (final). Found in `AUDIT_paper_2.md` (m7) of the paper; the source was opened; the paper and the sheet N093 are corrected. No verdict changes.
- **Theorem 1.** Besides Theorem 1.2 (no coexistence) also Corollary 1.3 of Klausen and Kravitz (arXiv:2602.12261) is to be credited: no infinite cluster in a half-plane for translation-invariant, ergodic, self-dual laws with finitely many infinite clusters. It is the lattice analogue of Theorem 1.
