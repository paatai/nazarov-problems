Curated by Paata Ivanisvili

# N110: paper audit 1 of paper/constant-maximal-sections-symmetry (draft 1)

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 3, cosmetic 3). All theorems are VALID as printed; every proof was derived again, the programs were read and run.
main.tex md5 e7a0b8b9bc6c6bbd82f8df10e5105765 (commit d4617d178), main.pdf md5 e77bb23ce7521cda032b92d3f05ba1de. Started Wed 30 Dec 2026, 01:36 PT. Finished 01:58 PT. The report of the other auditor was not opened.

## 1. Statements
| Statement | Result |
|---|---|
| Lemmas 2.3, 2.5; facts (i)-(iii), Lemmas 3.2, 3.3 | VALID |
| **Theorem 1.1** (polar actions with -x in Gx) | VALID |
| Lemmas 4.4, 4.8; reduction of Theorem 1.2 to Proposition 4.9 | VALID |
| Lemmas 5.2, 5.4, 5.9 | VALID |
| Proposition 4.9 for SU(3) (Section 6, text new by the integrator) | VALID |
| Lemmas 7.6, 7.9, (7.1)-(7.8) | VALID |
| (Q3) for SO(3), Lemma 8.3, (8.1), (8.2) (read before only by the integrator) | VALID |
| Lemmas 9.3, 9.8; (Q2) for kappa <= 0.02 | VALID |
| Lemma 9.11 (computer-assisted) | VALID; both programs read, run, and compared with own floating-point checks |
| **Theorem 1.2**, Corollary 1.3 | VALID |
| Lemma 10.1, **Theorem 1.4** | VALID; one step of the proof needs a sentence (issue 1) |
| Introduction, credits, abstract | correct; issues 2-6 |

## 2. Section by section (notes, saved as I go)
- **Sections 1.1-1.2, statements:** read; hypotheses of Theorem 1.1 checked on examples (SO(p)xSO(q), p != q: singular values with signed permutations, -1 in W because of the extra column; adjoint representations with -1 in W). Comment (1) for d <= 4: checked (SU(2), U(2) on R^4 have the orbits of SO(4)).
- **Section 2:** (2.1), (2.2) re-derived; coarea factor |N| = (1-|N_F|^2)^{1/2} OK; Lemma 2.3 (a)-(c), Lemma 2.5 OK.
- **Section 3 (Theorem 1.1):** facts (i)-(iii) re-derived; Lemma 3.2 (a), (b) OK (unique maximum in W xi, gradient eta); Lemma 3.3 OK (cosine transform also for e = 2; smoothing by rotations, Rockafellar 25.5); the end of the proof OK: c_0 = 0 from f_1, then f = |v|. **Theorem 1.1: VALID.**
- **Section 4.3 and the proof of Theorem 1.2 from Prop. 4.9:** (4.6) (average over g, joint law of X and Y), (4.7), Lemma 4.8 (angle |theta'-theta| <= pi/3, density of theta proportional to cos^m 3 theta, constant uniform in y), Steps 1-3 (Fatou with the bound C kappa^{-3/2}(1+|x|^{-2}), integrable because m >= 1; strict maximum at t = 0; upper semicontinuity; eps_* != 0 because c > 0) re-derived. OK, given Prop. 4.9.
- **Section 5:** (5.1), Lemma 5.2 (critical values cos(theta - k pi/3), none is 0 for |theta| < pi/6), Lemma 5.4 (c, b, D, all signs), (5.7), (5.8), Lemma 5.9 re-derived. OK.
- **Section 6, first lines:** the Harish-Chandra formula (6.1) with the factor 4 = 2/(1/sqrt 2)^2 checked (U(3) formula with 1! 2! = 2, Delta(x(theta)) = cos(3 theta)/sqrt 2). OK.
- **Section 6 (SU(3)):** (6.2), (6.3), mu, 2h, (6.4), cD-b^2, b^2/(cD) = 4/9 re-derived by hand; Section 6.2 (T is C^3, the reflection theta -> pi/3 - theta permutes the angles with sign change, f is C^2 in eps up to the wall) OK; Section 6.3 (exponent -1) OK. **Theorem 1.2 for SU(3): VALID.**
- **Section 7.1-7.3 (SO(3)):** (7.1)-(7.5) re-derived by hand (sphero-conal coordinates, Legendre identity (7.4), K(k)K(k')); (7.7), h''+h = 9mu/(2c^2) re-derived; Lemma 7.9 (wall, logarithmic growth) OK. (Polynomial identities in Lemma 7.6: confirmed symbolically.)
- **Section 8 ((Q3) for SO(3)):** 8.1 (E R_0^{-1/2} <= C, exponent 1/2), 8.2 (vector field V, second derivatives of R), Lemma 8.3 (variance formula for |zeta|^2, (8.4), (8.5)), 8.4 (the conditional law M_11-M_22 = B cos chi given w; (8.6); the two ranges of l_1; monotonicity of varsigma) re-derived. OK, exponent -3/2.
- **Section 9.1-9.2:** (9.1) N_c, J = (2/9)D, the equivalence (9.2); mu_0 = 2/(sqrt 3 pi); Lemma 9.3 (a)-(d) with (9.4) and the sign argument for eta; positivity of c; alpha > 0: concavity of N_c, 0.22 and 0.17 against 0.1622. OK.
- **Section 9.3-9.5:** Lemma 9.8 (J_1, J_2, J_3, (9.9)); for kappa <= 0.02 every constant recomputed: k'^2 <= 0.0231, 1.0242, 0.1883, 14.02, 0.1414, eta <= 0.001, 0.5523, 0.1562, 0.1411, 0.037; v <= -0.389a; 4/9 on both sides; Theta' >= Lambda-0.43, L <= Lambda-2.58, Theta' >= 6.1; H-estimates for Z <= 1, 1 <= Z <= 5, Z >= 5 (0.62, 0.0032, 0.369 kappa against 0.00136). OK.
- **Section 10:** Lemma 10.1; all level sets of Phi are single orbits (equivariant normal map); j even, j = 1 (SO(E_2)), j = 3 (Cartan; tr x^3 determines the eigenvalues). OK. **Theorem 1.4: VALID given Theorem 1.2.**
- **Programs (all run here):** `verify_bulk.py` (4083 kappa-intervals, 219503 boxes, 8 s) and `pair_inequality.cpp` (6532, 375623, 0.6 s) reproduce the printed numbers; both were read line by line: they check exactly (9.10) with J_1, J_2, J_3 of Lemma 9.8, cover [0.02, pi/6] x (0, pi/3-kappa] without gaps, and enclose A, B, mu by the formulas in the proof of Lemma 9.11 (K, E as functions of the parameter k^2; AGM bounds for K and K-E monotone). `check_identities.py`: Lemma 7.6 and (7.7) hold symbolically. `check_su3.py`, `check_expansion.py`: agree.
- **Own checks** (`n110_paper_audit_symmetry_1_code/own_checks.py`): (6.1), (6.2) against 10^7 random elements of SU(3) (within 1.2 sigma); mu for SO(3) by Monte Carlo; cD/b^2 >= 1.0004 on a grid of all (theta,theta') (tends to 1 at the walls for fixed theta', as the last remark of Section 9 says); margin of (9.10) for kappa >= 0.02: exact minimum 3.593 percent at kappa = 0.02, a = pi/3-kappa (paper: at least 3.5 percent), `margin.py`; mu_0 J_i <= J confirmed by quadrature.
- **Section 4.1-4.2:** entries, roots, det x(theta) = -sin(3 theta)/(3 sqrt 6), (4.3), Lemma 4.4 re-derived. OK.

## 3. Necessary changes (old text, new text)

**1 (minor). Section 10, proof of Theorem 1.4 (main.tex, line 868).** The conclusion "So the orbits of $\Gamma_0$ in $S(E)$ are the level sets of $\Phi$" needs a reason why a level set is a *single* orbit; connectedness alone does not give it.
Old: "and all level sets of $\Phi$ in $S(E)$ are connected. So the orbits of $\Gamma_0$ in $S(E)$ are the level sets of $\Phi$."
New:
> and all level sets of $\Phi$ in $S(E)$ are connected. Along the normal geodesic $\gamma$ from the proof of Lemma~\ref{l:cohom} we have $\Phi(\gamma(s))=\cos(js-s_0)$ with some $s_0$ \cite{Mun80}. The same holds for $g\gamma$, $g\in\Gamma_0$, because $g$ maps $O$ onto itself and $\Gamma_0$ is connected. By the proof of Lemma~\ref{l:cohom} every $v\in S(E)$ lies on some $g\gamma$. So each level set is a union of finitely many orbits $\{g\gamma(s):g\in\Gamma_0\}$. These are compact, and since the level set is connected, it is one orbit. So the orbits of $\Gamma_0$ in $S(E)$ are the level sets of $\Phi$.

**2 (minor, citation). Section 3.1, after (3.1) (line 194).** That an orbit meets $\Sigma$ in one $W$-orbit is Theorem~5 of Dadok; Proposition~6 and the sentence after it give that $W$ is a reflection group. (Checked in the text of the article.)
Old: "see \cite[Proposition~6 and the remark after it]{Dad85} and \cite[Chapter~5]{PT88}."
New: "see \cite[Theorem~5, Proposition~6 and the sentence after it]{Dad85} and \cite[Chapter~5]{PT88}."

**3 (minor). Section 1.4 (line 133).** For $SO(3)$ the ratio $b^2/(cD)$ tends to $1$ only for fixed $\theta'$. If $\theta'$ lies between $\theta$ and the wall, it tends to $0$ (since $A\to\infty$); numerically $0.11$ at $\kappa=10^{-4}$, $\theta'=\theta+\kappa/2$.
Old: "and the ratio tends to $1$ if $\theta$ tends to a wall of the chamber."
New: "and the ratio tends to $1$ if $\theta$ tends to a wall of the chamber and $\theta'$ is fixed inside the chamber."

**4 (cosmetic). Sections 4.3 (line 302) and Lemma 9.3 (b).** "$E$ is irreducible" → "the action of $G$ on $E$ is irreducible"; "by the irreducibility of $E$" → "by the irreducibility of the action of $G$ on $E$".

**5 (cosmetic). Proof of Lemma 9.11, last sentence (line 784 ff.).** The margin is meant for the best $i$.
Old: "shows that the left side of \eqref{e:final} exceeds the right side by at least $3.5$ percent in this range."
New: "shows that, for the best choice of $i$, the left side of \eqref{e:final} exceeds the right side by at least $3.5$ percent in this range; the smallest value, about $3.59$ percent, occurs at $\kappa=0.02$, $a=\frac\pi3-\kappa$."
(My minimization: 1.03593.)

**6 (cosmetic). Abstract.** "We prove that $K$ is then invariant under all rotations of $E$." → "We prove that $K$ is then invariant under all orthogonal transformations of $E$."

No statement, constant or program has to be changed.

## 4. Optional improvements
1. Section 1.2, after the examples: "Invariant convex sets in polar representations were studied by Biliotti, Ghigi and Heinzner (Israel J. Math. 213 (2016), arXiv:1411.6041), with respect to their faces." (Related, not overlapping.)
2. In (9.10) and Lemma 9.11 say once that $\mathcal J_i$ are the functions of Lemma 9.8.

## 5. Sheet N110, credits, sources
- **Sheet** (problem.tex md5 c9413371da76a520bf6480e59fe2c8d4): items (ix) and (v), the credits, the paragraph on how (ix) was checked and "What remains open" agree with the paper. Theorem (ix) (1), (2) = Theorems 1.1, 1.2; the consequence = Theorem 1.4 with (vi) for F = {0}. No change needed.
- **Companion papers:** the cited statements exist with these numbers: \cite{CPMS} Theorems 1, 3, 4, Section 8, (8.2); \cite{CS} Theorems A, D; \cite{RAP} Theorem 1.4. Their content is described correctly.
- **Comment (4)** (Sp(3), F_4): `check_other_groups_out.txt` shows D < 0 for some pairs, e.g. m = 4 from y = 15 degrees on.
- **Opened by me:** Dadok 1985 (text), Gardner–Ryabogin–Yaskin–Zvavitch (Section 4, Bonnesen's question = Problem 8.9 (ii)), the survey of Ryabogin–Yaskin–Zvavitch (Question 10 and the remark on equal constants), Nazarov–Ryabogin–Zvavitch 2013 (quotation on p. 2). **Not opened:** Alfonseca et al. 2023 (quotation compared with the sheet), Bonnesen 1926, Gardner 2006 and 2026, Schneider, Rockafellar, Groemer, Humphreys, Palais–Terng, Münzner, Cartan, Harish-Chandra, Itzykson–Zuber, Johansson.
- **Formal points:** first page, pdfauthor and the acknowledgments sentence are as required; no other names of companies or AI products, no e-mail addresses; three runs of pdflatex give no warnings.
- **Novelty:** a short search (30 December 2026) found no earlier result of this kind.
