STATUS (2026-12-07 21:58 UTC, v0.2): hostile audit (with literature check) of `constructor_A.md` v1.0 in progress. Interim findings
recorded below; verdict table not final.

# Hostile audit — target sqg-gradient-growth (P039-Q2, problem N165)

Audited version: `constructor_A.md` v1.0 (STATUS line 2026-12-07 21:22 UTC) and `code_A/` as of 21:20 UTC.

## Interim findings (to be expanded)
- **(F7) citation is out of date.** Drivas–Elgindi–Jeong, arXiv:2305.09582, has a v3 dated 2 Dec 2026 (5 days old) with an appendix
  "Correction": Theorem 1.1 of the published paper is false as stated (explicit counterexample), and for Theorem 2.2 the authors "do not know
  whether it is true as precisely stated". The original proof of Thm 3.10 (SQG) used the stability-of-twisting theorem. v3 replaces it by a
  new proof (winding of trajectories around a fixed point) of an existential statement: there exist $\omega_0\in C^\infty(\mathbb T^2)$, arbitrarily
  close to $\sin x_2$ in $L^2$ and in a more specific symmetry class, whose SQG solution either blows up in finite time or has
  $\|\nabla\omega(t)\|_{L^1}\ge c_0t$. The existential form is all Theorem 1 needs, but F7 must cite v3 and its class.
- Lemmas 2.2–2.3: the $L^2$ inviscid limit with rate $O(\kappa)$ before $T^*$ is classical (J. Wu, Indiana Univ. Math. J. 46 (1997), Thm 2.3,
  all $0\le\alpha\le1$, on $\mathbb R^2$ and $\mathbb T^2$).
- Theorem 2 is known in substance: Constantin–Vicol, GAFA 22 (2012), Thm 3.2 and its proof, with the only-small-shocks length $L=\infty$
  (allowed when $\mathrm{osc}\,\theta_0\le\delta_0(\|\theta_0\|_\infty)$, i.e. for small $\|\theta_0\|_\infty$), gives $\|\nabla\theta(t)\|_\infty\le\|\nabla\theta_0\|_\infty$.
