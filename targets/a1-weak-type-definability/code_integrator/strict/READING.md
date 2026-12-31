Curated by Paata Ivanisvili

# The final form of the second number: a reading and a repeated run by the integrator (30 December 2026, 20:38 PT)

**What was read.** Sections 2 and 6 of the paper `paper/a1-weak-type-definability/main.pdf`, in the version before its audits (Section 6 completely, sentence by sentence, first in the state of 15:30 PT, then all changes up to the frozen version 2, 16:59 PT) and the programs `upper_outer.cpp` (version 4, md5 6f67741dc07783575ae7242be54e1e1c, line by line; then the changes in version 5, md5 742e8192d24ff215659b532ef01b4aca) and `upper_inner.cpp` (md5 d5a092e6f99ea594c94af3d64856e706). This is the text with the repairs X1 to X8, which the two auditors of the working texts had not seen. The reader is not one of the constructors, but he knew their texts; so this is neither a hostile audit nor a blind reconstruction. The final version 1.0 of the paper and its programs came later: of them only the list of the changes (`REVISIONS.md` there) was read, and the final `upper_inner.cpp` was run once more (`upper_inner_final.log`): P(log₂(7/4)) ≤ 1.26914523.

**Result: no error found in this version, except for the points below.** Checked by hand: the comparison lemma; the exact growth of Φ for all real u and Φ ≤ F; the two criteria for functions on the lattice; the scaling lemma for level functions, both kinds, with all overlaps; Steps 1 to 3 of the main proposition (also between the nodes, both conditions for the curved cells, and the special case of neighbouring cells); the argument for the exceptional pairs; the four kinds of identities; the lemma for small u; the lemma for the limit problem from above, with the values of η above the top octave; the tail. The programs test the hypotheses that are stated in the text.

**What was overlooked.** (1) The two paper auditors (reports of 18:44 and 18:49 PT, after this reading) found the four remarks below too, and a gap that I had not seen: `upper_inner.cpp` compares the slopes with the last evaluation only at the end of a step; at the beginning the inequality is missed on 2696 of the 15886 steps, by at most 7.3·10⁻⁹. It costs 5·10⁻¹¹ in G₀ (3·10⁻¹⁰ in P), and the repaired program gives the same digits (`AUDIT.md`, N4; also N5). So the sentence above "The programs test the hypotheses that are stated in the text" is not true at this place.

(2) In the first reading (state of 15:30 PT) I noticed that the interval 0 ≤ v ≤ 2⁻²⁵ was not treated, but I took this for a missing sentence. The constructors found at 16:07 PT that the text was wrong there: with the function ϑ as it was defined, the jump inequality fails for extremely small v₋ (X7). The program was right, the text was changed (ϑ′ in place of ϑ, new proof of part (b) of the lemma on functions on the lattice). I have checked the new passage: ϑ′ is biconcave, has the scaling relation, is affine on [0, 2⁻²⁵] and is not larger than the function that the program adds; f ≥ Φ next to the axes.

**Four small remarks** (none of them changes a digit; all are taken care of in version 1.0 of the paper and in its programs):

1. *Rounding in the pair condition (√g+√g′)² ≥ μ.* The text says that the error of one evaluation is < 10⁻¹⁷p. This is true for g, g′, μ, but not for (√g+√g′)² if g is much smaller than g′. For example, if g = 10⁻¹⁵p and g′ = 10⁻⁹p, an error 10⁻¹⁷p in g changes 2√(gg′) by 10⁻¹⁴p. Safe is the same condition for g−10⁻¹⁷p, g′−10⁻¹⁷p, μ+10⁻¹⁷p, taken before the square roots. This stricter form was tested in a second evaluation of all conditions (`upper_outer_add.cpp`, lines marked ADD): it holds in all cases, see the table.
2. *The contact function W at t\* and at the eight points where V changes.* There the slope condition is nearly an identity; the program allows a defect of 3·10⁻¹⁷p, and the text speaks of a margin. The measured defect is at most 9.2·10⁻¹⁸·p; if W is raised at these nodes by about this amount, the condition holds, and at the neighbouring nodes there is room (at least 1.5·10⁻¹⁶·p).
3. *Pairs whose product is closer than 10⁻⁵ to a level.* For them W is used with a larger weight λ, and the program says that the margin becomes smaller in proportion. More exactly it is θ·(margin)−(1−θ)·(slope defect of the level function), θ = distance/10⁻⁵. There are 52 such pairs, the smallest distance is 1.6·10⁻⁶; the number is positive for all of them (at least 1.8·10⁻¹⁷·p).
4. *Contact sets for neighbouring v₊.* The check of the curved cells uses that the contact set does not become smaller if v₊ decreases. This is clear for the exact functions; it was tested for the computed ones: no exception.

**Repeated run** (another machine, 2 threads, version 4 of the program with the additional tests; the levels in six parts, logs in this folder; version 5 has one more test, of the band between the nodes, which is only in the run of the constructors):

| function | levels | conditions (pairs) | with W | curved cells (second method) | smallest slack /p | stricter form: failures, smallest value /p | violations |
|---|---|---|---|---|---|---|---|
| Φ | 0..123 | 50,310,363 | 33,515 | 0 (0) | 3.4e-15 | 0, 3.4e-15 | 0 |
| Φ | 123..246 | 133,281,746 | 96,000 | 28,963,469 (38,205) | 3.4e-15 | 0, 3.4e-15 | 0 |
| Φ | 246..369 | 199,832,366 | 157,525 | 74,787,541 (98,135) | 2.4e-12 | 0, 2.4e-12 | 0 |
| Φ | 369..492 | 250,213,466 | 217,884 | 114,995,183 (157,521) | 6.0e-13 | 0, 6.0e-13 | 0 |
| Φ | 492..615 | 285,329,804 | 278,275 | 147,808,858 (210,443) | 3.6e-13 | 0, 3.6e-13 | 0 |
| Φ | 615..738 | 301,378,380 | 334,587 | 150,657,503 (215,732) | 2.1e-10 | 0, 2.1e-10 | 0 |
| F | 0..123 | 48,025,312 | 0 | 0 (0) | -9.0e-17 | 0, 3.4e-15 | 2 |
| F | 123..246 | 128,222,795 | 0 | 0 (0) | 3.4e-15 | 0, 3.4e-15 | 0 |
| F | 246..369 | 193,509,712 | 0 | 0 (0) | 2.4e-11 | 0, 2.4e-11 | 0 |
| F | 369..492 | 244,177,896 | 0 | 0 (0) | 1.2e-11 | 0, 1.2e-11 | 0 |
| F | 492..615 | 279,556,139 | 0 | 0 (0) | 1.2e-11 | 0, 1.2e-11 | 0 |
| F | 615..738 | 295,944,206 | 0 | 0 (0) | 1.2e-11 | 0, 1.2e-11 | 0 |
| F, 2^{-k/320} | 0..12 | 9,505 | 0 | 0 (0) | 4.8e-08 | 0, 4.8e-08 | 0 |
| **Φ, sum** | | 1,220,346,125 | 1,117,786 | 517,212,554 (720,036) | 3.4e-15 | 0, 3.4e-15 | 0 |
| **F, sum** | | 1,189,445,565 | | | -9.0e-17 | 0, 3.4e-15 | 2 |

Left to the function F: 92 entries (50 different pairs), 9 of them from the condition with W; all of them are on levels 0 to 527. The function F is used for these pairs only.

The only lines "VIOLATED" (function F, one pair next to the point (1,1)); this pair is settled by the finer levels 2^{-k/320}, where there is no violation:

* F, levels 0..123: `VIOLATED (C) jump, fam 0 1 times, worst 9.027e-17: u=9.921875e-01 v+=1.000000 v-=0.992188 g/p 0.00e+00 0.00e+00 m/p -1.15e-24 j-l=1 cm=1600`
* F, levels 0..123: `VIOLATED (D) contact at the adjacent node, level p(1+DEL) 1 times, worst 1.000e+00: u=9.921875e-01 v+=1.000000 fam=0`

`upper_inner` with the datum of this run: G₀(2⁻¹¹) ≤ 0.3460788320 and **P(log₂(7/4)) ≤ 1.26914523**, the same digits as the constructors'.
