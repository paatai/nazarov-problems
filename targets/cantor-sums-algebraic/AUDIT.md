Curated by Paata Ivanisvili

# AUDIT — target `cantor-sums-algebraic` (problems N189 and N190; 29 December 2026, PT)

**Subject.** Let C_a be the central Cantor set of ratio a < 1/2, μ_a its natural measure, d_a = log 2/log(1/a). Let d_a + d_b > 1 and log b/log a be irrational. Peres and Shmerkin asked whether |C_a + C_b| > 0 (N190, part (a)); Nazarov, Peres and Shmerkin (Israel J. Math. 187 (2012), arXiv:0905.3850, Sections 4 and 5) left open whether μ_a ∗ μ_b is absolutely continuous (N189). This target answers both questions for all pairs of algebraic numbers.

## Verdict (29 December 2026, 19:16 PT): both checks passed (hostile audit and blind reconstruction, level 1)

1. **Theorem 1.** Let β, γ > 2 be real algebraic, log β/log γ irrational, log 2/log β + log 2/log γ > 1, and λ ≠ 0 real. Assume (Alg) λ is algebraic, or (NP) β or γ is neither an integer nor a Pisot nor a Salem number. Then the Fourier transform of the law of Σω_jβ^{-j} + λΣω'_kγ^{-k} (fair bits) is in L^{p_*} for some p_* < 2 that depends only on β and γ. So this law has a density in L^t for some t > 2.
2. **Corollary 2(a).** Let a, b be algebraic with d_a + d_b > 1 and log b/log a irrational. For every real algebraic λ ≠ 0, in particular λ = 1, the measure μ_a ∗ (μ_b∘S_λ^{-1}) has a density in L^t, t > 2, and |C_a + λC_b| > 0.
3. **Corollary 2(b).** The same for every real λ ≠ 0 if 1/a or 1/b is not an integer, not a Pisot number and not a Salem number.

| claim | hostile audit | blind reconstruction |
|---|---|---|
| Theorem 1 under (Alg) | VALID | PROVED |
| Theorem 1 under (NP) | VALID | PROVED |
| Corollary 2(a) | VALID | PROVED |
| Corollary 2(b) | VALID | PROVED |

No statement was corrected.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | c0c19ad639745a671029135bc7d45270 | the audited text (17:14 PT) |
| `blind_statements_A.md` | 8baaf89368d349b5f068eaba7c2a1903 | statements given to the blind reader |
| `BRIEF.md` | 13df0b92189b6d5e3a98fe9391b89bdd | description of the target |
| `audit_hostile_A.md` | b9d4e8238352ee359be2594f384fbb40 | hostile audit, 17:15–18:07 PT |
| `blind_reconstruction_A.md` | 28e70fe05b6dae1d5d20bb0ed0396424 | blind reconstruction, 17:16–19:16 PT |

`writer1_notes.md`, `writer2_notes.md` and `MAIN_READY.txt` are notes of the constructor.

## Checks

- **Hostile audit.** All sections of the constructor's text were read line by line. The use of the quantitative Subspace Theorem was derived again, the quoted theorem was compared with the source of Evertse and Ferretti, and the transfer from the preprint of S. Hokanson was compared lemma by lemma. The counting lemmas were tested numerically for (5/2,5), (7/3,9), (3,2+√3), (3,√10). No error in the mathematics. Four points on credits and references (C1–C4), see below.
- **Blind reconstruction** (only the statements and the preprint of Hokanson were used). Own complete proof relative to the lemmas of the preprint that are taken over without change. It is shorter than the constructor's proof.
- **The paper** `paper/cantor-sums-algebraic` (version 0.1, 29 December, 20:23 PT) was written from the blind reconstruction. The lemmas of the preprint that both texts take over are proved there completely, so the paper depends only on two published theorems (Matveev; Evertse–Ferretti). **It has not been audited yet.**
- The paper and the sheets were written by the hostile auditor of this target. So this is not a third independent reading, and the paper audit should be done by somebody else.
- Numerical tests are evidence only; no proof depends on them. All checks were made by automated readers.

## Fixes required by the hostile audit, and where they were carried out

| Fix | Content | Carried out |
|---|---|---|
| C1 | The lemma on lattices ("reserved digits") of the constructor is Lemma 7.1 of Hokanson's preprint on algebraic digit series (folder `papers/algebraic-digit-laws`) | No longer needed: the paper has no digit blocks. That preprint is credited for the device of the recurrence (Section 1.3) |
| C2 | (NP) is the condition M(θ) > θ on the Mahler measure, which plays a similar role in the same preprint | Paper, Remark 1.3; sheet N189, credits |
| C3 | Pairs that have powers in Z but are not both integers, for example (√10, 3), are covered at every real λ ≠ 0 by Hokanson's second preprint (folder `papers/cantor-several-bases`) | Paper, Section 1.3 and Remark 1.4; sheet N189, credits; sheet N190, part E |
| C4 | Two wrong locators in the preprint | The paper uses the numbers of the PDF of commit c0dc6d1b50 |

## Which proof is in the paper

At each step the shorter proof was taken; it is that of the blind reconstruction in almost all cases.

- Masks: single digits with the inequality |cos πu|^{p_*} ≤ φ_τ(u) (blind reader), instead of blocks of digits with lattice coordinates (constructor).
- Corrections and prefixes: recurrence of the minimal polynomial (blind reader), instead of rounding in a lattice (constructor).
- Initial and local bounds: deterministic (blind reader); the mass bound is Lemma 7.1 of the paper.
- Near-coincidences (Subspace Theorem): the two texts agree in substance; the paper follows the blind reader, with the places at which q_β and q_γ are not units.
- Transport: no random environment, window of stages, two endings of the growth lemma (blind reader). Under (NP) the ending uses Liouville's inequality at a second place; the idea is the same in both texts.
- Written out in the paper, and taken over by reference in the blind text: splitting, comparison, path energy, count in the tree, coding lemma, entropy of a span, sum of many copies, conditional records, discarding. These proofs follow Hokanson's preprint.
- Added by the integrator: the proof that the first coefficient α of an integer recurrence lies in Q(ρ) (Lemma 3.4).

## Known and new

Known: for pairs with a ∉ E or b ∉ E, E a set of dimension 0 that is not explicit, both answers are yes for every λ ≠ 0 (Shmerkin, GAFA 24 (2014)). For all pairs of integers 1/a, 1/b and algebraic λ: S. Hokanson, unrefereed preprint of 22 December 2026; the whole scheme of the proof is his. Pairs that have powers in Z and are not both integers, at every real λ ≠ 0: his second preprint. New as far as we can tell: all pairs of algebraic numbers that are not covered by these results, and every real λ under (NP).

## What remains open

- **N189:** pairs (a, b) ∈ E × E of which at least one number is transcendental. No explicit pair of this kind is known to us.
- **N190, part (a):** the same pairs, if (1/a − 2)(1/b − 2) > 1. **Part (b)** (null scalings of Pisot pairs): not changed by this target, except that every null scaling of a pair of algebraic numbers is transcendental.
- Transcendental λ: if each of 1/a and 1/b is an integer or a Pisot number, the measures are singular for a dense set of λ (Nazarov, Peres and Shmerkin). If one of them is a Salem number and the other one an integer, a Pisot or a Salem number, we do not know whether this can happen.

## Status of N189 and N190

Not decided by this record. The sheets keep the header "partial". The integrator does not propose a header "solved": the question of N189 was asked for all real a and b, and the pairs named above are open. A status panel may see it differently, because no explicit pair is left open.
