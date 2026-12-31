Curated by Paata Ivanisvili

# The level 2 proof of the second number by the blind reader: repeated runs, and why his program gave 1.26917 for the function of the constructors (30 December 2026, 19:55 PT, integrator)

**1. Repeated runs** (`blind_code_U/README.txt`; `Z14.bin` from `data/`). `ver.cpp`: 1,173,697,260 pairs in five ranges of levels, 0 violated conditions; all counts and all smallest values are those of `blind_code_U/ver_log.txt` (`ver_repeat.log`). `lpub2.cpp` with the step h/t = 10⁻⁴, 128 values of ρ per octave, C = 100: P(log₂(7/4)) ≤ 1.26914242, in his report 1.269143. The proofs in Section 5L2 of his report (Proposition 10, Lemmas 9 and 11) were read, but not derived again. The arithmetic is double precision with a tolerance, not interval arithmetic (L2.10 of his report).

**2. The value that he did not reproduce (L2.1).** For the first function F~ of the constructors his program gave 1.26923 and 1.26917 (two choices of V) in place of 1.26914. The reason is a cut-off in his program: ρ runs up to 2¹⁰ only (`Ur=10` in `lpub2.cpp`), and for larger ρ the number K_ρ is replaced by K at the end point. K_ρ decreases in ρ; so the values become too large, by about 1.4·10⁻⁴ in the six tests below. This is the safe side for an upper bound. The programs of the constructors use ρ up to 2²². `lpub2_ur.cpp` is his program with this end point as a parameter (one line changed). Results for θ = log₂(7/4), h/t = 2·10⁻⁴, 128 values of ρ per octave, C = 100:

| datum | ρ ≤ 2¹⁰ (his program) | ρ ≤ 2¹⁴ | ρ ≤ 2²² | other programs |
|---|---|---|---|---|
| test: S = 0 | 1.073925 | 1.073798 | 1.073790 | 1.07379 (paper audit 1) |
| test: S = t·log₂(1/t) | 3.237967 | 3.237840 | 3.237832 | 3.23783 (the same) |
| F~, V as in (F2) of his input | 1.269251 | | 1.269114 | 1.26911 (the same) |
| F~, twice this V | 1.269234 | | 1.269097 | 1.26909 (the same) |
| Φ, the final function of the constructors | 1.269281 | 1.269152 | 1.269144 | ≤ 1.26914523 (constructors, directed rounding) |
| Z, the function of the blind reader | 1.269145 | 1.269017 | 1.269009 | |

So the value 1.26914 of the constructors is confirmed also by his program, his own bound 1.269143 is correct but not sharp, and with the larger range the same proof would give about 1.26901. Data files: `mktest.py`, `mkF.py` (they need `h64.bin`, and `phi.bin` written by `upper_outer.cpp` with DUMP, both in `paper/a1-weak-type-definability/certificates/`).
