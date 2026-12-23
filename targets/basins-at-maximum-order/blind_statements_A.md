Curated by Paata Ivanisvili

# Blind statements, target `basins-at-maximum-order` (problem N067, part (b))

Definitions, hypotheses and conclusions only.

**Setting.** Let ξ_0, ξ_1, … be independent standard complex Gaussian variables (density π^{−1}e^{−|u|²} on ℂ), f(z) = Σ_{k≥0}ξ_kz^k/√k!, 𝒵_f the zero set of f, and U(z) = log|f(z)| − ½|z|². A gradient curve is a maximal trajectory of dZ/dτ = −∇U(Z) in ℂ∖𝒵_f. For a zero a, the basin B(a) consists of a and of all points whose gradient curve converges to a forwards in time. For a local maximum p of U let

- M(p) = the number of zeros a such that p lies in the closure of B(a);
- A(p) = the set of points whose gradient curve converges to p backwards in time; |A(p)| is its area.

Known facts that may be used (Nazarov–Sodin–Volberg, Geom. Funct. Anal. 17 (2007), Theorem 1.2 and Lemmas 2.4–2.6, 7.2): the law of U is invariant under translations and rotations; almost surely all zeros are simple, all critical points of U are nondegenerate, every basin has area π, and the basins cover ℂ up to a null set. The local maxima of U form a stationary point process of intensity 1/(3π). Its Palm probability P⁰ is defined by

 P⁰{M ≥ m} = 3π·E #{p ∈ [0,1)² : p a local maximum of U, M(p) ≥ m},

and in the same way for the events {|A(p)| ≥ a}.

**Statement 1.** There is an absolute constant C such that P⁰{M ≥ m} ≥ e^{−Cm} for all integers m ≥ 1.

**Statement 2.** There is an absolute constant C such that P⁰{|A(p)| ≥ a} ≥ e^{−Ca} for all a ≥ 1.

(It is known, and not part of the statements, that P⁰{M ≥ m} ≤ Ce^{−cm}. Together with Statement 1 this gives the exact order of −log P⁰{M ≥ m}.)

---

*The next statement is deterministic and independent. It should be read only after Statement 1 has been attempted.*

**Statement 3.** For all h ∈ [1,3] and δ > 0 there are an integer n and a real polynomial p such that the entire function J(z) = e^{z²/2} + e^{−h−z²/2} + p(z²) and u(z) = log|J(z)| − ½|z|² satisfy

 |u(x)| + |∂_xu(x)| ≤ δe^{−x²/4} for all real x,
 |u(iy) − (1/n)log(e^{−ny²} + e^{−nh})| ≤ δe^{−y²/4} for all real y.
