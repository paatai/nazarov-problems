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

## Assessment
The residual question ("are all periodic points ellipsoids?") is precise. Difficulty: hard. MSY's method (non-linear harmonic analysis / Radon transform of \(\rho^{n-1}\)) might extend. Possibly tractable for a specialist; check the full MSY text for what they prove about \(m\ge3\) before working on it.
