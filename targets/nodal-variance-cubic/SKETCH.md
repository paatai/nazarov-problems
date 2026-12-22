Curated by Paata Ivanisvili

# Sketch: the variance of the number of all nodal components (N096, N088, N225 Q2)

Started Tuesday 22 December 2026, 01:05 PT, after `targets/nodal-small-components-clt/` (same method).

Known before: Var N(f_n) <= C_gamma n^{10/3+gamma} and Var N(R;F) <= C_gamma R^{10/3+gamma} (this project, from concentration), n^{7/2} and R^{7/2} before that.

## Ideas
1. (survives) Split the components by diameter, L = 1, 2, 4, ... (unit 1/n). The number N_L of components of diameter about L is the integral of a local functional of range L. Such a functional depends on about L modes of the field at a point, so two of them at distance D are correlated in the chaos of order q by at most (C L D^{-1/2})^q. After the second chaos is removed (invariance), regions at distance > L^2 are independent for practical purposes. A disc of radius 3L contains at most C L components of diameter about L (length). Hence Var N_L <= C n^2 L^2 for L <= sqrt n, and the components of diameter > sqrt n are at most C n^{3/2} in number. Total: C n^3.
2. (survives, plane) The length of the nodal lines in a unit disc that belongs to components of diameter about L is square summable over dyadic L. So "at most C L" becomes o(L), and the variance is o(R^3) for the random plane wave, without any percolation input.
3. (survives) What is missing for n^{2+o(1)}: a bound L^{o(1)} for the number of components of diameter about L in a disc of radius 3L (second moment). This is a form of problem N091.
4. (opposite direction) Could n^3 be the true order? At levels different from 0 it is (separate target). At level 0 the second chaos vanishes, and in the plane idea 2 excludes it.
