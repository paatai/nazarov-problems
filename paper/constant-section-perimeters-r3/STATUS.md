Curated by Paata Ivanisvili

# STATUS — paper/constant-section-perimeters-r3

Status: draft 1, before the paper audits (22 December 2026, 14:09 PT)

- **Title:** *Origin-symmetric convex bodies with constant perimeters of central sections are balls*. 15 pages, 12 references, `amsart`.
- **Problem:** N114 (existence form of Gardner's Problem 7.6), solved. **Target:** `targets/central-section-perimeters-3`, part 4 (`AUDIT.md`, record of 13:57 PT: Theorem 10 and Corollary 11 are verified).
- **Results:** Theorem 1 = Theorem 10 of the target = Main Theorem of the sheet. Corollary 2 = Corollary 11 (sections by two-dimensional subspaces of ℝⁿ). Nothing else is claimed.

| File | md5 |
|---|---|
| `main.tex` | `1be22960086bfe55fde1dfd396fed972` |
| `main.pdf` | `94faec6866bf19e8f250e678f4112400` |
| `anc/run_all.sh` | `3d255585ad26c8b0fb29e869aecfde0d` |
| `anc/gen_tables.py` | `496bca9d8ea4a9897da64b8e0980fb38` |
| `anc/iv.h` | `9a2f4317aa8d450f581fd60fa4c5c37b` |
| `anc/verify_lower.cpp` | `a9e6498d946f0b6488f803e67a9c6102` |
| `anc/verify_point.cpp` | `88177c7b8a252b317304e575fc4a6587` |
| `anc/certificate.txt` | `cb831e0789ef12df5b11adf1e14a6c8e` |
| `anc/lower_table.txt` | `2366fb249fd15b5c218753d976824384` |
| `anc/mu_table.txt` | `0c7d0d5587556b83b2d4e97da57d08de` |
| `anc/gen_tables.out` | `ed34b0aff6525c3783ab6e9a93cc6dc7` |
| `anc/verify_lower_1.out` | `540406bd41581d21e6007e9932de29a5` |
| `anc/verify_lower_2.out` | `183b4ea7902025862a94e485cb1235ec` |
| `anc/verify_point.out` | `f3a457e54a673279b1b1b8eb69fd85cf` |
| `anc/README.md` | `7f6b058f8adf41620d8f0cd7c48b8fb9` |
| `anc/tests/check_formulas.py` | `a3dbd80f8b8652c429bc5db443f905c1` |
| `anc/tests/check_formulas.out` | `2bba5a6dfd40b5a61cce9b9bdc7b96bc` |
| `anc/tests/verify_point_2.py` | `0629919757a243a15315595789f83af5` |
| `anc/tests/verify_point_2_a.out` | `ddf76b0c8c22309023c862aee50c14cc` |
| `anc/tests/verify_point_2_b.out` | `907e0f5f3a192e7d0d2aef5bb5243bc0` |
| `checks/planar_cells.out` | `e6e50417054bae84953c7dc1699ddd84` |
| `checks/planar_cells.txt` | `a8c5b590dc75a0483ea44ef28e52b5a6` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes.

## Which proof is in the paper

The paper follows the proof of the second blind reader, `blind_reconstruction_B4.md` (md5 `a26bee870d7a559f6c84655d0f895ada`), not the one of `constructor_A4.md`. Reasons:

1. *Shorter reduction.* The upper planar bound is one calibration without cases (Lemma 5.1). In the lower planar bound two vertices on one circle are enough (Lemma 5.2, one page); the constructor's version needs polygons with many vertices, two kinds of exceptional corners and a rounding of all angles (`PLANAR_LOWER.md`, Sections 2–5).
2. *Safer computation.* Both finite verifications are interval arithmetic with directed rounding, about 2 minutes of processor time in total. The constructor's lower bound uses double precision with rounding errors estimated by hand.
3. The a priori bound ρ ≥ 0.577 is proved by hand; the constructor's ρ ≥ 0.56 needs a third computation.
4. Fewer numbers: 42 nonzero multipliers (Table 1), instead of 66.

**H1 and H2** (the two sentences required by `audit_hostile_A4.md`) are *not* in the paper, because they do not apply: both repair the constructor's lower planar bound (H1: an edge on the line s = −ρ₀ − z in `PLANAR_LOWER.md`, Proposition 2, Step 4; H2: arcs of type (C) in the rounding of the angles). Lemma 5.2 has no point P, no arcs of type (C) and no rounding of angles. F1–F3 of the same report are respected: A_θ is treated as a continuous function, the local factor is exchanged before anything is divided by X, and the inequalities are used up to o(1) (Section 7).

## Who has checked what

| Statement | Author | Checked by |
|---|---|---|
| Lemma 2.1, Section 3, Lemmas 5.1 and 5.2, Section 7 | reader B4 | recorder of the target (author of the hostile audit), line by line (`AUDIT.md`, "Third reading"); the writer of this paper, line by line, all formulas derived again |
| explicit formulas (4.5)–(4.7) | reader B4 | the writer: derived again by hand, and compared with the definitions (4.2), (4.3) by a separate program, difference 4·10⁻¹⁵ (`anc/tests/check_formulas.py`, part 1); Proposition 4.1 for a body without further symmetry, 9 digits (part 2) |
| Proposition 5.3 (computation) | reader B4 | the writer: program read line by line, rewritten for legibility, run again (same 68,684 rectangles). *Second proof of the same table:* the program of `PLANAR_LOWER.md` (audited; other reduction, other arithmetic) accepts it on all 458 cells, `checks/planar_cells.out` |
| Proposition 6.1 (computation) | reader B4 | the writer: program read line by line, rewritten, run again (same 36,715 rectangles); left sides at 4000 random points by separate code: at least 0.0110, 0.0154, 0.0200 (part 3). *Second rigorous verification by the writer with another method:* `anc/tests/verify_point_2.py`, all 127 intervals, 109,410 cells, lower bounds 0.0090 (needed 2⁻⁹), 0.0119, 0.0180. Negative control: with one multiplier changed both programs report NOT VERIFIED |
| the theorem itself | | two further complete proofs with other multipliers, other planar bounds and other programs: `constructor_A4.md` (hostile audit VALID) and `blind_reconstruction_A4.md` |

## Changes with respect to `blind_reconstruction_B4.md`

- Self-contained: the facts that B4 quotes from [A1], [A2], [A3] are proved in the paper: multiplier of the kernels |t|^s and R⁻¹ = −𝒯₋₂/(8π²) (Lemmas 3.2(a), 3.3), Hessian of the cosine transform (Lemma 3.2(b)), Laplacian of a section integral (Lemma 3.1), mollification (Section 7). β_j(−2) = −4π(−1)^j j is proved by a recursion instead of the Gamma function.
- Notation: δ_d, δ_q → ν_d, ν_q; D(d) → ι(d); D(μ,a) → 𝒟(μ,a); P₀, V₀ → E₁, E₂; ℓ_V, ℓ_P → ℓ₊, ℓ₋; in Lemma 5.1 the names Y₁, Y₂ are exchanged.
- `checks/`: the second proof of the table of Proposition 5.3 mentioned above (input and output of the program `targets/central-section-perimeters-3/code_PL/lower.cpp`, compiled with `-DMUSTAR=0.577`). It is not part of the paper, because its reduction is not explained there.
- Programs: same algorithms, new layout and comments. Changed: the lower bound of β − α is rounded downwards explicitly; the program stops if an angle below 10⁻⁹ could be possible (it cannot); the partition and M₀ are checked in the program too; X ≤ 2.94 is asserted; 1 − cos(π/64) is taken from the table; the multipliers are stored as integers. The numbers of rectangles and boxes did not change.

## Points that a referee should check first

1. Lemma 5.2: the list of end points in Step 1, the concavity in (ii) and (iii), the inequality in Step 2.
2. Proposition 6.1: that Steps 1–5 describe `anc/verify_point.cpp`, and the program itself.
3. Section 7: the order of the limits, (7.4), and that the limit data are admissible.
4. Lemma 3.3: the factor (−1)^j and the constant 1/4π.
5. Section 1.2: credits (taken from the sheet N114 and from `paper/central-section-perimeters`, version 2; both papers of the project are cited as companion papers).

## Not in the paper, on purpose

- Stability and the remarks on hyperplane sections in ℝ⁴ (`NOTE_A5.md`): one author, not checked.
- The comparison problem for two bodies and the results on largest sections (sheet N114, "Previous results"): other questions.
- The other two proofs. They are mentioned here only.

No git command that writes was run.
