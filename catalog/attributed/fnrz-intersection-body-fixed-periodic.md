# Fixed and periodic points of the intersection body operator (Fish–Nazarov–Ryabogin–Zvavitch)

**Status: PARTIALLY SOLVED in the literature** (updated 2026-12-22; see sheet N107). Fixed points and period 2: Milman–Shabelman–Yehudayoff 2024. Every period, \(I^mK=cK\): Lin–Tang, preprint of 15 December 2026. The full question modulo \(GL(n)\), that is \(I^mK=TK\) with \(T\in GL(n)\), is answered on sheet N107 (7 December 2026): only ellipsoids.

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
  - \(m\ge3\): \(I^mK=cK\) forces \(K\) to be a centered ellipsoid (Lin–Tang 2026, below; sheet N107). MSY call their Theorem 1.1 only "a partial answer" to the periodic-point question.

## Later work (2026)
- **S. Spektor**, *Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy*, arXiv:2607.09412 (July 2026). §1:
  > "We make no claim on the global periodic problem \(\IB^m K = cK\) for \(m\ge 3\), which remains open and appears to require non-perturbative, geometric methods in the spirit of [MSY2025]"

  §"The global periodic problem":
  > "Resolving \(\IB^mK=cK\) for \(m\ge3\) therefore appears to require a global, variational argument in the spirit of [MSY2025]; the self-adjointness of \(\Rad\) that makes the functional \(\abs{\IB K}\) tractable for \(m=2\) does not obviously survive iterating \(\IB\) three or more times"

  Spektor gives an explicit, dimension-uniform stability rate near the ball. He also notes that the linearisation at the ball cannot tell period 2 apart from higher even periods.
- **Youjiang Lin, Zhongwen Tang**, *Fixed and periodic shapes of bi-dual intersection operators with integer indices*, arXiv:2611.23812v2 (15 December 2026, unrefereed). Theorem 1.1 with \(m=n-1\), \(q=n\) and formula (7.31): \(I^{2r}K=cK\) for some \(r\ge1\) only if \(K\) is a centered ellipsoid.
- **Youjiang Lin**, *Fixed and periodic points of bi-dual intersection operators*, version 1 of the same preprint (18 November 2026). This classifies the periodic points of the different operators \(\mathbb I_m=\mathbb I_{m,m+1}\), \(1\le m\le n-2\), as balls. The method is a strict Lyapunov inequality, \(\mathcal E_m(\mathbb I_mK)\ge\mathcal E_m(K)\), with equality iff \(\mathbb I_mK=cK\), so every periodic point is a fixed point.
- **Lin–Xiong** (2025): \(I_i^2K=cK\) forces a ball for the lower-order operators \(I_i\), \(1\le i\le n-2\).

## A further question of the four authors (2010)
A. Zvavitch, *The iterations of intersection body operator*, slides of a talk, Workshop on Probability and Geometry in High Dimensions, Marne-la-Vallée, 17–21 May 2010 (https://djalil.chafai.net/archives/marne2010workshop/talks/Zvavitch.pdf), slide 30:
> "A. Fish, F. Nazarov, D. Ryabogin, A.Z.: Consider a star body K ⊂ Rⁿ, n ≥ 3, is it true that d_BM(I^m K, B₂ⁿ) → 1, as m → ∞, i.e. iterations of intersection body operator of a star body K will converge to B₂ⁿ in d_BM?"

- Near the ball: yes (their theorem of 2011).
- Origin-symmetric convex bodies: yes (sheet N107, 7 December 2026; convergence in fixed coordinates with the exact rate: A. Vázquez Velasco, 18 December 2026, unrefereed).
- Star bodies: open. The distance tends either to 1 or to infinity (sheet N107).

## Assessment
Settled: sheet N107 (every \(m\ge1\) and every \(T\in GL(n)\)). The functional that Spektor asks for is \(|IK|/|K|^{n-1}\) (its monotonicity is known in substance from Wei, Wang and Lu 2015): it is invariant under \(GL(n)\), it does not decrease along orbits, and it keeps its value only if \(I^2K=cK\). What stays open concerns the dynamics: whether the orbit of some star body leaves every bounded set in the Banach–Mazur distance.
