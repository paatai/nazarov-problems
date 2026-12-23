Curated by Paata Ivanisvili

# SKETCH A2 (ideas and state, 22 December 2026)

* 10:25 PT. Question left open by `constructor_A.md`: hyperplanes in $\mathbb R^3$. The proof for $\mathbb R^4$ (invariant curve of a plane map) is special for $d=4$. General frame: latitude of the normal, free odd part of $p^{d-1}$ (as in `constant-sections-projections`), rescaled equation $M_K=\kappa_{d-1}+\varepsilon^2\Psi(\varepsilon,w)$ with $\Psi$ smooth up to $\varepsilon=0$.
* Limiting problem $\operatorname{Var}_tg(St)=(1-S^2)^{-1}$. For $d=3$: inverse Abel transform gives $W^2+\int D^2k'=q_2$; differentiated: $W\cdot zg'=\frac12\theta q_2+\iint v v\,d\mu$, all terms positive. So no zero of $W$, and global existence on $(0,1)$.
* $d=5,6$: $W^2=q_2+$ (squares). $d=4$: $W^2=q_2$. For $d\ge7$ no sign is visible; numerically $W^2\ge q_2$ for $d=8,\dots,20$ (even).
* $\varepsilon W$ is the lag between the two ends. Linearized exact equation = difference equation with step $\varepsilon\lambda$, $\lambda\ge c>0$: contraction in $\sup e^{-Lz}|E|$ with a factor $1-c'(1-e^{-\varepsilon Lc_1/2})$, right side $\varepsilon f$; so bounds uniform in $\varepsilon$, for all derivatives.
* Nash–Moser with uniform constants (Saint Raymond 1989) for each fixed $\varepsilon>0$: no smoothness in $\varepsilon$ of the inverse is needed.
* Numerical example in $\mathbb R^3$: $\varepsilon=0.02$, $P_K=\pi$, $M_K=\pi(1-\varepsilon^2)$ up to $10^{-6}\varepsilon^2$ for $0.35\le\sin\angle(u,e)\le0.8$.
* Not solved: Lemma V, N110, and the limiting problem with a sign for all $d\ge7$.
