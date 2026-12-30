Curated by Paata Ivanisvili

# AUDIT — target `riesz-all-dimensions-3` (constructor C; problems N041, N045, N055, N060, also N052; 29 December 2026, PT)

**Subject.** For the pairs (s,d) that are open in N041 and N045 (d ≥ 58, s > 14, d−s > 14) the positive square function identity of the project is not available. The text looks for facts on reflectionless measures that hold for all 1 < s < d.

## Verdict (29 December 2026): VERIFIED (hostile audit and blind reconstruction passed), with one exception named in item 3

K(x) = x|x|^{−s−1}; "reflectionless" is the weak definition of Jaye and Nazarov (Part II, Section 2.3); "Λ-nice" means μ(B(x,r)) ≤ Λr^s for all balls.

1. **Theorem 1 (virial inequality).** For the field |x−p|^{−κ}(x−p) the form Q_p(μ) is at least η𝓔_p(μ): for signed measures if κ ≤ 4, κ < s−1; for positive measures if κ = (s+1)/2, s ≥ 7. η does not depend on d.
2. **Theorem 2.** A nonzero reflectionless measure has infinite Wolff energy, for all 1 < s < d.
3. **Theorem 3.** If μ ≠ 0 is nice and reflectionless and s > 2, then limsup R^{−g}μ(B(0,R)) = ∞ for all g < g_s, with g_s = s−1 (2 < s ≤ 5), (s+3)/2 (5 < s < 7), (3s−1)/4 (s ≥ 7). Always g_s > s/2. *Exception:* the blind reader proved this for g < min{4, s−1} (2 < s < 7) and for g < G*_s with (s+1)/2 ≤ G*_s ≤ s/2+1 (s ≥ 7). This is enough for "g_s > s/2". The larger exponents for s > 5 have passed the hostile audit only.
4. **Theorem 4.** If the Wolff energy bound fails for (s,d), then there is a random reflectionless measure whose law is invariant under dilations and under change of the base point, with the weight (density)²; its Wolff energy is infinite.

Nothing here settles a new pair of N041, N045, N050 or N058, or Question 10.4 of Jaye and Nazarov as printed (N055, all large R).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_C.md`, version 1 | 46b67c5984487c3c15a1c8483a12514a | the audited text (19:24 PT) |
| version 2 | 36d6f606947c04d24ca1c3929f95f02a | new Section 4.6 with the larger exponents; audited in Section 9 of the audit |
| version 3 | dbf21b72f3127dd09f64ef05f7c801c9 | only the heuristic Section 5.3 changed; not audited |
| `blind_statements_C.md` | 7c0e845a0445356c17fc1ee7bd67e494 (version 1), e26ca1a02d444e29e1a281faac1620e0 (version 2) | statements for the blind reader |
| `n041C_audit_hostile.md` | b8bb63912db0751893615525d609de7b | hostile audit |
| `n041C_blind_reconstruction.md` | 9153fb5f3eff695f03cb0ee3c055cd63 (final, 20:24 PT); 12155784857b05646ef34ba0fb317b8d (first complete version) | blind reconstruction, level 1 |

## Checks

- **Hostile audit** (19:37 to 20:07 PT): Theorem 1 VALID (the computer-assisted inequality was confirmed with an own program in ball arithmetic); Theorem 2 VALID for s > 3 and VALID WITH FIX F1 for s ≤ 3; Theorem 3 VALID in both versions; Theorem 4 VALID WITH FIX F2. No fatal error.
- **Blind reconstruction** (level 1, statements only; 19:37 to 20:24 PT): all four theorems PROVED, with improvements: η = 1/5 in Theorem 1(ii); some η(s) > 0 without any computer; Theorem 2 without "Λ-nice" for s ≤ 3; a larger range of κ (Proposition G1).
- All checks were made by automated readers. Numerical tests are evidence only.
- **The integrator of the paper was the hostile auditor of this text.** So the paper is not an independent third reading of this target. A paper auditor should not have taken part in it.

## Fixes of the audit, and where they were carried out

(`paper` = `paper/reflectionless-all-dimensions/main.tex`)

| Fix | Content | Carried out |
|---|---|---|
| F1 | strong convergence of the truncations for s ≤ 3 | paper, Lemma 4.2 (proof of the blind reader) |
| F2 | no atoms of the limit measure in Theorem 4 | paper, Lemma 6.2 and Section 6.2, "Admissibility" (blind reader, Part E) |
| A1 | "Λ-nice" is not needed in Theorem 2 | paper, Theorem 1.1; sheets N041, N055, N060 |
| F3 | only one implication is proved in Theorem 4 | paper, after Theorem 1.4 ("We do not claim the converse"); sheet N041 |
| F4 | which cases of N055 were open: s = 2, d ≥ 4, and a part of 8 < s < d−7, d ≥ 23 (not "8 ≤ s < d−7, d ≥ 20") | paper, Section 1.3; sheet N055 |
| F5 | rounding in `check_weight.py` | not needed: the paper has a proof without computer |
| F6 | the exponents of version 1 must not replace those of the sheet | version 2 is used |
| F7 | credit to Balodis and Córdoba (2007) | paper, Section 1.4; sheet N055 |
| F8 | finite Wolff energy is the weaker condition only at large scales | paper, Section 1.3; sheet N055 |
| F9 | cosmetic | not relevant for the paper |

## Differences between the paper and the text

1. Theorem 1(ii) = Theorem 1.3(b): the kernel lemma is that of the blind reader, simplified by the integrator (product formula for the Gamma function). The pointwise Lemma 3.4 is the integrator's: elementary, no computer, but the constant η(s) is not explicit and tends to 0 as s → ∞. The uniform constants 0.028 (constructor) and 1/5 (blind reader) are only mentioned.
2. Remark 3.5: the larger range of κ (blind reader, Proposition G1; checked by the integrator). It gives exponents of at most 3s/4 in Theorem 3 and shows, together with Section 10 of the paper, that s/2 is the right order of the largest admissible κ for all dimensions at once.
3. The fields are regularized by adding one dimension (blind reader); no "almost every p", no cut-off at p.
4. Theorem 3: the proof was reorganized around E(R), the energy in B(0,R), and its upper growth exponent.
5. Theorem 4: Part E of the blind report, with W = ∞ for all s.
6. The heuristic parts of the text (Section 5) were not used.

## Known and new

Known: a nonzero reflectionless measure has infinite Riesz energy (Jaye–Nazarov II, Proposition 10.2); positivity of the form for signed measures if s ≤ 5 and κ = s−1 (Eilertsen 2001), and its failure for large d; positivity on functions of constant sign for a similar form (Balodis–Córdoba 2007); almost monotone scaled energies (stationary harmonic maps). New as far as we can tell: Theorem 1(ii), Theorem 2 for 1 < s ≤ d−1, Theorem 3 for a part of 8 < s < d−7, Theorem 4.

## Status of the problems

All stay partial. N055: for sequences of radii only s = 2, d ≥ 4, remains; for all large R nothing changes. *(Added on 30 December 2026: for all large R the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`.)*
