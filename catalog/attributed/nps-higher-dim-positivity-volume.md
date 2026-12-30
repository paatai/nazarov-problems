# Optimal positivity volume of harmonic functions in higher dimensions (Nazarov–Polterovich–Sodin)

**Status: SOLVED (preprint) for harmonic functions** (updated 2026-12-22; see sheets N084 and N227): Zhehui Wang, arXiv:2609.11444v2, 22 September 2026, unrefereed; the complete proof was read by two readers of this project. For eigenfunctions see sheet N084: the logarithmic bound holds for real-analytic metrics and is false for smooth metrics in every dimension n ≥ 3 (this project, 2026-12-29); the best exponent for smooth metrics is open. The sections below describe the state before this check.

## Origin
F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005). arXiv:math/0402412.

In dimension two they prove a reciprocal-logarithmic lower bound for the positivity area in terms of the doubling exponent (their Theorem 2.2) and show it is sharp (their Theorem 6.1). §7.4, "What happens in higher dimensions?", verbatim:
> "It would be interesting to extend Theorem [thmsymmet] and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds. This problem has the following counterpart for harmonic functions on the unit ball \(\mathbb B\subset \R^n\), \(n\ge 3\). Let \(u\) be a non-zero harmonic function on \(\mathbb B\) vanishing at the origin. What is the optimal bound for \(\mathrm{Vol}(\{u>0\})\) in terms of its doubling exponent \(\beta(\mathbb B, u)\)? Using Carleman's method or otherwise, one can easily show that \(\mathrm{Vol}(\{u>0\}) \ge \frac{c}{(\beta(\mathbb B, u))^{n-1}}\). However, we believe that this estimate is very far from being sharp."

## Citing work
Zhehui Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, arXiv:2609.11444 (2026).

## Attributing text (verbatim)
Wang, §1:
> "In [NazarovPolterovichSodin2005, Section 7.4], the same authors explicitly asked for the optimal lower bound, in terms of the doubling index, for the volume of the positivity set of a harmonic function in higher dimensions. For \(n\ge3\) and a non-zero harmonic function \(u\) in the unit ball \(B\subset\R^n\) vanishing at its center, they established \(\HH^n(\{u>0\}\cap B) \ge c_n\beta(B,u)^{1-n}\) ... They noted, however, that this estimate should be far from sharp."

Wang, abstract:
> "The second estimate extends the planar result of Nazarov, Polterovich, and Sodin to higher dimensions, and the logarithmic order is optimal."

## Restatement
Let \(n\ge3\) and let \(u\neq0\) be harmonic in \(B=B(p,1)\subset\mathbb R^n\) with \(u(p)=0\). Let \(\mathcal N=\log_2(\sup_B|u|/\sup_{B/2}|u|)\) be the doubling index. What is the optimal function \(\phi_n\) with \(\mathcal H^n(\{u>0\}\cap\tfrac12B)\ge\phi_n(\mathcal N)\)?

## Claimed answer (Wang 2026)
- **Lower bound:** \(\mathcal H^n(\{u>0\}\cap\frac12B)\ge c_n(\log(1+\mathcal N))^{1-n}\) (Wang's second main theorem, §1).
- **Sharpness:** the order is optimal up to constants. The examples adapt the NPS planar construction by spherical averaging and contour deformation.
- **Additional claims in the same paper:** the "folklore" linear lower bound \(\mathcal H^{n-1}(\{u=0\}\cap2B)\ge c_n\mathcal N(\tfrac12B)\) when \(u(p)=0\), and a new proof of Nadirashvili's conjecture. These are strong claims for a single-author preprint and deserve scrutiny.

## Related: Nazarov's own polynomial version
Nazarov's "Unsolved problems" web page (archived 2008, `web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html`), problem 1, verbatim:
> "1) Set of positive values of a harmonic polynomial cannot be too small. Let P be a harmonic polynomial of degree N>0 in R^3 such that P(0)>0. Is it true that, for every d>0, there exists c_d>0 such that the measure of the set of points x in the unit ball satisfying P(x)>0 is at least c_d N^{-d}?"

For harmonic polynomials of degree \(N\) the doubling index on comparable balls is \(O(N)\). Wang's claimed bound \(c(\log N)^{-2}\) (in \(\mathbb R^3\)) therefore appears to answer this affirmatively, in a much stronger form, at least when \(P\) vanishes well inside the ball. This consequence was not checked in detail.

## Assessment
- **Precision:** precise.
- **Difficulty:** hard. In dimension two it rests on quasiconformal and complex-analytic tools that are unavailable for \(n\ge3\).
- **Status:** closed for harmonic functions; the proof was checked on 22 December 2026 (`catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`).
