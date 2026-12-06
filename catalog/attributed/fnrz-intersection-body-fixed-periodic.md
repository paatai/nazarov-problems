# Fixed and periodic points of the intersection body operator (Fish–Nazarov–Ryabogin–Zvavitch)

**Status: fixed points SOLVED and period 2 SOLVED (Milman–Shabelman–Yehudayoff 2024). Higher periods are partially answered; the general periodic-point question is formally OPEN.**

## Origin
A. Fish, F. Nazarov, D. Ryabogin, A. Zvavitch, *The unit ball is an attractor of the intersection body operator*, Adv. Math. 226 (2011). They prove that iterates \(I^mK\), suitably normalized, converge to the ball for \(K\) close to the ball. They then ask for all fixed points and all periodic points.

## Citing work
E. Milman, S. Shabelman, A. Yehudayoff, *Fixed and periodic points of the intersection body operator*. arXiv:2408.08171 (2024).

## Attributing text (verbatim)
Abstract:
> "We show that when \(n\geq 3\), \(I^{2}K=cK\) iff \(K\) is a centered ellipsoid, and hence \(IK=cK\) iff \(K\) is a centered Euclidean ball, answering long-standing questions by Lutwak, Gardner, and Fish–Nazarov–Ryabogin–Zvavitch."

§1:
> "This provides a complete answer to questions of Gardner [26, Open Problem 8.7, Case \(i=n-1\)] and Fish–Nazarov–Ryabogin–Zvavitch [23, Question], who asked what are the fixed points of the intersection body operator \(I:\mathcal{S}_{n}\rightarrow\mathcal{S}_{n}\) when \(n\geq 3\). The authors of [23] also asked what the periodic points of \(I\) are, and Theorem 1.1 provides a partial answer in this direction."

## Restatement
For a star body \(K\subset\mathbb R^n\), the intersection body \(IK\) has radial function \(\rho_{IK}(\theta)=\mathrm{vol}_{n-1}(K\cap\theta^\perp)\).

- **Fixed points:** if \(IK=cK\) and \(n\ge3\), must \(K\) be a centered ball? Yes (MSY).
- **Periodic points:** if \(I^mK=cK\) for some \(m\ge1\), what can \(K\) be?
  - \(m=2\): exactly the centered ellipsoids (MSY).
  - Every centered ellipsoid satisfies \(I^2E=cE\), so ellipsoids are periodic points of every even period.
  - Open: does \(I^mK=cK\) for some \(m\ge3\) force \(K\) to be an ellipsoid? MSY call their Theorem 1.1 only "a partial answer" to the periodic-point question. Only the abstract and introduction were read here.

## Later work (2026): \(m\ge3\) still open for the classical operator
- **S. Spektor**, *Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy*, arXiv:2607.09412 (July 2026). §1:
  > "We make no claim on the global periodic problem \(\IB^m K = cK\) for \(m\ge 3\), which remains open and appears to require non-perturbative, geometric methods in the spirit of [MSY2025]"

  §"The global periodic problem":
  > "Resolving \(\IB^mK=cK\) for \(m\ge3\) therefore appears to require a global, variational argument in the spirit of [MSY2025]; the self-adjointness of \(\Rad\) that makes the functional \(\abs{\IB K}\) tractable for \(m=2\) does not obviously survive iterating \(\IB\) three or more times"

  Spektor gives an explicit, dimension-uniform stability rate near the ball. He also notes that the linearisation at the ball cannot tell period 2 apart from higher even periods.
- **Youjiang Lin**, *Fixed and periodic points of bi-dual intersection operators*, arXiv:2611.23812 (November 2026). This classifies the periodic points of the different operators \(\mathbb I_m=\mathbb I_{m,m+1}\), \(1\le m\le n-2\), as balls. The method is a strict Lyapunov inequality, \(\mathcal E_m(\mathbb I_mK)\ge\mathcal E_m(K)\), with equality iff \(\mathbb I_mK=cK\), so every periodic point is a fixed point.
- **Lin–Xiong** (2025): \(I_i^2K=cK\) forces a ball for the lower-order operators \(I_i\), \(1\le i\le n-2\).

## Assessment
The residual question is precise: if \(I^mK=cK\) for some \(m\ge3\), must \(K\) be an ellipsoid? Difficulty: hard.

A natural route is a functional that is monotone along the iteration of \(I\) and strict off ellipsoids, which would reduce periodic points to the solved period-2 case. This is the approach that works for Lin's \(\mathbb I_m\). Spektor identifies finding such a functional as the obstacle. Possibly tractable for a specialist.
