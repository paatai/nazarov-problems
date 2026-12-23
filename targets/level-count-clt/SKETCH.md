Curated by Paata Ivanisvili

# Sketch: components of level sets and excursion sets of the random plane wave (N225 Q2, levels different from 0)

Started Tuesday 22 December 2026, 01:14 PT. Third target of this session (after nodal-small-components-clt and nodal-variance-cubic).

Known: Var >= c R^3 at most levels l != 0 (Beliaev-McAuley-Muirhead 2022, Theorem 2.15); Var <= C R^{10/3+gamma} (this project). Open there: Conjecture 2.22 (Var ~ c_var(l) R^3 off a finite set), Question 2.24 (is c_var(l) proportional to (l c'(l))^2?), Question 2.25 (Gaussian fluctuations?).

## Ideas
1. (survives) Split the count by the length of the curves, L = 1, 2, 4, ... <= sqrt R, as for the nodal level. Curves of length about L in a disc of radius L: o(L) of them, because the length per unit area carried by curves of length about L is square summable over dyadic L. So the chaoses of order >= 3 contribute o(R^3), and so do the curves longer than sqrt R.
2. (survives) The second chaos of the part of size L is (s_L/2) int (g^2 - 1) up to o. The sum over L of s_L is -l nu'(l), by scaling. Convergence of the sum: Kac-Rice for saddles whose level component is long, and the theorem of Muirhead-Rivera-Vanneuville that level lines at l != 0 are bounded.
3. Hence N - E N = -(l/2) nu'(l) int (g^2-1) + o(R^{3/2}): exact variance asymptotics, and a central limit theorem because int (g^2-1) is asymptotically normal.
4. (difficulty, solved) No Faber-Krahn bound for small islands. Moments of order < 3 of the number of small level curves in a unit disc follow from Jensen's formula and a first-moment Kac-Rice bound.
