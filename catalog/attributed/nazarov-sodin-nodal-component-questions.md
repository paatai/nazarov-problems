# Large components of random nodal sets (questions from the Nazarov–Sodin program)

**Status: OPEN** as stated in the source, as far as checked; parts may since have been resolved, see below. Borderline attribution: the source is the coauthor's lecture notes on joint work.

## Citing work
M. Sodin, *Lectures on random nodal portraits*, St. Petersburg Summer School in Probability and Statistical Physics (2012). Lecture notes, arXiv/IMS version about 2016. The abstract says: "The results presented in these lectures were obtained in joint works with Fedor Nazarov."

## Attributing text (verbatim)
§1.5 "Some questions":
> "Question 2. Find the asymptotics of the variance of N(R; F) as R → ∞. It is likely that under some assumptions, similar to those of Theorem 1, the variance of the random variable N(R; F) also grows as vol B(R)."

§4 (monochromatic waves):
> "Question 4. Reveal "a hidden universality law" that provides a rigorous foundation for the Bogomolny-Schmit work. ... We do not have answers to the following, much more basic questions: Question 5. Show that with probability one the zero set Z(F) has no infinite component. Question 6. Show that for each ε > 0, the probability that the set {x: F(x) > ε, |x| < R} has a component of diameter bigger than εR tends to zero as R → ∞."

## Restatement
Let \(F\) be the random plane wave on \(\mathbb R^2\): the Gaussian field with spectral measure uniform on the unit circle. Let \(N(R;F)\) be the number of nodal components inside \(B(R)\).

- **Q2:** \(\operatorname{Var}N(R;F)\asymp R^d\)? This is asked for general fields satisfying the Nazarov–Sodin conditions.
- **Q5:** almost surely \(Z(F)\) has no unbounded component.
- **Q6:** \(\mathbb P\big(\{F>\varepsilon\}\cap B(R)\text{ has a component of diameter}>\varepsilon R\big)\to0\).

## Later work (not exhaustively checked)
- Percolation for smooth Gaussian fields has advanced a lot (Beffara–Gayet; Rivera–Vanneuville; Muirhead–Rivera–Vanneuville). However, those results assume positive correlations or fast decay, which the random plane wave does not have.
- For the random plane wave, partial results exist on the variance of \(N(R)\) and of nodal length (e.g. Nazarov–Sodin exponential concentration; Beliaev–McAuley–Muirhead on component counts).
- Q5 and Q6 for the random plane wave were, to my knowledge, still open as of the mid-2020s.

## Assessment
Q5 and Q6 are precise and hard: they are the core "no percolation for the random plane wave" problems, which lack positive association. Q2 is precise and hard. These are borderline attributions (coauthor's own notes), not citations by independent authors.
