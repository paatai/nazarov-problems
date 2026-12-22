Curated by Paata Ivanisvili

# N017, second pass: blind reconstruction A (level 1)

Statements file: `blind_statements_A.md` (md5 825265a867afb723dedfa0690f53e796), read 10:21 PT, 22 December 2026. Also read: the sheet `problems/N017-*/problem.tex` (md5 69524e7335b605109ff9052074e58801). The hint file and all other files of the folder were not opened. All times are Pacific time. **First version, 11:20 PT; the proofs are written out below in the next version.**

## Verdicts (first version)

| Statement | Verdict | Where |
|---|---|---|
| 1 | **Proved for σ, w of finite total mass**, more generally whenever the separated A_p quantity (Section 3) stays bounded at large scales. For arbitrary locally finite σ, w one step is open: excluding that this quantity tends to ∞ along scales → ∞ while 𝒯 + 𝒯^t < ∞ | Sections 1–4 |
| 2 | (ii) ⇒ (iii) and (iii) ⇒ (i) proved. (i) ⇒ (ii) follows from Statement 1, so it has the same restriction | Section 5 |
| 3 | **VALID**, proved; each of the two tests alone is enough | Section 6 |
| 4 | **VALID**, proved (from Statement 3) | Section 7 |

*Route.* The key is a lemma on measures that no cube test sees (Section 1): if ∫_Qχ(|y−x_0|/a)dμ(y) = 0 for all a > 0 and all cubes Q ∋ x_0, then μ = 0 off x_0. (The truncations separate the spheres around x_0; on one sphere the corners of suitable cubes isolate every point.) By compactness this gives a quantitative dichotomy: if a cube P carries w-mass and the test is small, then almost all σ-mass near P lies in a fixed dilate of P. Two such statements for a pair of separated cubes contradict each other, and this gives the separated A_p condition; a concentration argument gives the pieces near ∂Q, and grouping of the scales 2^jQ by the growth of σ(2^jQ) gives the tails. For doubling measures the limit measures have full support, so the key lemma contradicts ellipticity directly.
