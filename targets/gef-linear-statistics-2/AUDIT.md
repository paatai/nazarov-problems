Curated by Paata Ivanisvili

# AUDIT — target `gef-linear-statistics-2` (problem N078; follow-up of `gef-deviations`; December 2026, PT)

**Claim.** For every real continuous compactly supported h ≢ 0 and every c > 0 (for h ≤ 0: c < (1/π)‖h‖_{L¹}), lim_{r→∞} r^{−4} log P{r n̄(r,h) > cr³} = −J_h(c), where J_h(c) is the infimum of (1/2π)∫|∇v|² + (2/π)∫|v| over compactly supported v ∈ W^{1,2}(ℂ) with v ≤ 0, Δv ≥ −2 and (1/2π)∫hΔv ≥ c. J_h is positive, convex, continuous and strictly increasing. For the other sign replace h by −h.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | abf1530900e87e14ed9f5289fd57317e (e1c971e79e1df46f02fd19a202817ade before the errata) | statement and proof; section "Errata after the audit" added by the recorder |
| `constructor_A2.md` | e68f8b9e3facf7dc82fb14c1deac22ab | notes on the source of the large deviation principle |
| `audit_hostile_A.md` | 4f0e8a2ef777245200135dacf97cac29 | hostile audit; Section 3.2: own proof of the two probabilistic bounds |
| `blind_statements_A.md` | c1e673ad6780bcc71e8ac06f7faf33b5 | statements given to the blind reader (level 1) |
| `blind_reconstruction_A.md` | e56df6c1dc46476258c68c2f70b70789 (9ae58837df179be16e326e47de613472 when I checked Section 9; since then one reference was added, nothing else) | blind reconstruction; Section 9: own proof of the two probabilistic bounds |
| `code_audit_A/` | | numerical checks (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (21 December 2026, 21:58–22:38 PT): VALID WITH FIXES. Lemmas 1–5, Theorem 1(b), (c), Corollary 2 and the explicit variational formula VALID; Theorem 1(a) VALID after F1.
- **Blind reconstruction A** (level 1; on file 22:27 PT, 21 December 2026): all claims VALID with own complete proofs, no correction of the statements. Differences from the constructor's proof: potentials in the plane instead of the sphere; localization by mollification and a comparison lemma instead of the choice of an annulus; one inequality in each direction instead of the exact energy identity. Its competitor for h ≤ 0 is correct from the start (see F1).

## Fixes
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet.
- F1 (a wrong step, repaired): in Section 8, for h ≤ 0, the competitor with m = 2κ² violates the obstacle condition; m = 4κ² is correct. No statement changes.
- F2, F3 (source of the large deviation principle; credits), F4 (wording): applied.

## The theorem does not depend on the unpublished thesis chapter
The constructor quotes the large deviation principle for zeros of Weyl polynomials from a chapter of R. Butez's thesis (2017, Theorem 5.2) that is not published and sketches the lower bound. Two readers proved the two bounds that are needed directly from the joint density of the zeros, f = A·∏_{i≠j}|w_i−w_j|·(∫∏|x−w_j|²dγ(x))^{−(N+1)}. The recorder (who is the hostile auditor) compared the two proofs, 22:40–22:50 PT, 21 December 2026:
- *Density and constant.* The same formula with the same constant, in two normalizations (scale √N in the audit, scale r in the reconstruction): log A = −¾N² + O(N log N) for the scale √N. The audit also tested it numerically for N ≤ 4.
- *Lower bound.* The same proof, found independently: Jensen's inequality with respect to independent points with the law of the optimal measure (after smoothing), the law of large numbers for the truncated logarithm on a finite net, and a trivial upper bound on the exceptional set. Agreement in every step.
- *Upper bound.* Two different proofs of the same bound. Audit: the logarithmic kernel of the sphere, the Bernstein–Markov inequality, a cut-off of the kernel and compactness of the space of measures. Reconstruction (9.4): zeros far away are few (Blaschke products and Cauchy's inequalities), and the remaining configuration is compared with the energy after smearing each zero over a circle of radius r^{−4}.
- *Reading.* I checked Section 9 of the reconstruction line by line and found no error. My own Section 3.2 has not been read by a second person; it is not needed.

**Conclusion:** they agree in substance. Theorem 1 follows from the joint density of the zeros and standard potential theory; the thesis is cited for priority only.

## Known / new
- *Known:* the large deviation principle (Zeitouni–Zelditch 2010; Butez 2016, 2017); truncation at degree αr² and the functional I_α (Ghosh–Nishry 2019, §§2, 8.3); its obstacle form (Nishry–Wennman 2024; Dinh–Ghosh–Wu, preprint 2024); an upper bound e^{−c'r⁴} for the probability, stated without proof (Ghosh–Nishry 2019, §8.5); the asymptotics of the rate as c → 0 and c → ∞ (this project, `gef-deviations`).
- *New as far as we can tell:* existence of the limit for unconditioned smooth linear statistics, its value as a variational problem on ℂ, continuity and strict monotonicity of J_h. In depth the result is a consequence of known tools.

## Open
The rate function for t ≍ r. No closed formula for J_h; existence and uniqueness of minimizers were not studied. For h ≤ 0 the behaviour at the endpoint c = (1/π)‖h‖_{L¹} is not described.

Recorded on the sheet N078 (stays partial), 21 December 2026.

## Outdated sentences in an earlier paper (not changed)
`paper/gef-deviations/main.tex` (version 2): line 1033 ("Problems … remain open") and the problem "Macroscopic deviations", lines 1043–1044, which this result answers.
