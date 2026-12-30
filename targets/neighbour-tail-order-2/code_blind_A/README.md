Curated by Paata Ivanisvili

# Code for n066_T3_blind_reconstruction.md (numerical evidence only)

| File | What it tests | Result |
|---|---|---|
| second_variation.py | leading term (E3) of the second variation for h' = exp(n zeta z), seven random trajectories | ratio 1+O(1/n) |
| exact_formula.py | exact formula (H7) against (E2), six cases | agreement to 8 digits |
| finite_difference_H7.py | (H7) against second differences of the true flow of f+theta g and f+i theta g, six cases | ratio 1.000000 (once 0.999999) |
| corner_definite.py | H.13 (c), (d) in the exact linear model of a corner: eigenvalues of the localized form relative to the predicted leading term | corner_definite_output.txt |

Run: python3 file.py (numpy, scipy). finite_difference_H7.py needs about 3 minutes, the others less than one minute each.
