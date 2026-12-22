Curated by Paata Ivanisvili

# N093 (a), second attack: bounded nodal domains without positive correlations

Started 00:15 PT, 22 December 2026, after `nodal-domain-tail`. The sheet lists as open: planar fields whose covariance changes sign and tends to 0.
A revised version (June 2026) of Beffara-Gayet, "Percolation without FKG", says that the earlier version, which claimed box-crossing estimates for lattice Gaussian fields without positive association, was "crucially flawed", and that
level lines of smooth Gaussian fields "might be amenable to similar methods ... beyond what we were able to do". So nothing is known for decaying sign-changing covariances.

## Idea (survives)
Write F = F_1 + F_2 with independent F_1, F_2, where F_1 has a nonnegative covariance and F_2 is small in the spectral sense, rho_2 <= (1-theta) rho.
1. Given F_2, the field F is a positively correlated field plus a fixed function. So the FKG inequality holds exactly for the conditional law.
2. Gaussian maximal correlation: for EVERY event A of F, Var P(A|F_2) <= (1-theta) Var 1_A. No scale appears. So the conditional probabilities are almost deterministic, uniformly in the scale and in the event.
3. Together: P(A and B) >= P(A)P(B) - (1-theta)(Var 1_A Var 1_B)^{1/2} for all increasing A, B. An approximate FKG inequality, uniform over all scales.
4. Zhang's argument (four arms to infinity) needs only finitely many uses of FKG, for events of probability near 1. It works for 1-theta < 1/9. Uniqueness of unbounded components without positivity is a theorem of Severo (2024), if the spectral density is positive near 0.
   No symmetry is needed (choose the four boundary arcs by an intermediate value argument).
5. Tassion's box-crossing argument uses FKG finitely many times per scale, for events with universal lower bounds. So it works for 1-theta <= universal constant, and gives polynomial tails.

## Tried and rejected
- Replacing FKG by comparison of pivotal intensities at near and far pairs (covariance formula): needs local surgery uniformly in the scale; heavy.
- Coupling F with a nearby positively correlated field: the sup distance on a box of side n is of order eps*sqrt(log n), much larger than the critical window; useless at large scales. The point of step 2 is that the comparison is made for probabilities given F_2, not for the fields.
- Any theta > 0 instead of 8/9: the constraints used in Zhang's argument are consistent with a model in which F_2 decides the direction of infinity as soon as theta is below about 0.78; a new idea is needed.
- The random plane wave: a nonnegative covariance has spectral mass near 0 (at least of order r^2 in the disc of radius r), so no part of a measure on the circle can serve as rho_1.
