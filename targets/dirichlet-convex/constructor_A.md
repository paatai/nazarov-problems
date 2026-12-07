# Constructor A — N137 / P006-Q3 (dirichlet-convex)

Author: Curated by Paata Ivanisvili. Version 0 (2026-12-07, incremental save; proofs being written). Tags follow `targets/ROLES.md`.

## 0. Results (planned / in progress)

Notation as in `NOTE.md`: $Q=[-\frac12,\frac12]^2$, $L_\lambda=\iint_Q|\mathcal D_\lambda|$, $\widetilde L_\lambda=\iint_Q|\widetilde{\mathcal D}_\lambda|$.

**Answer (claimed): NO.** The upper inequality $L_\lambda\le C\widetilde L_\lambda$ fails with any absolute $C$, already for ellipses.
The lower inequality holds with $c=1-\varepsilon$ for convex polygons and for centred ellipses.

- **Theorem A (convex polygons).** $(1-o(1))\widetilde L_\lambda\le L_\lambda\le(5+o(1))\widetilde L_\lambda$. [conditional on the project's polygon lemmas; §1]
- **Theorem B (centred ellipses, exact asymptotics).** For an ellipse $E$ centred at $0$ (any orientation), with
  $h=h_E$ its support function and $A(\eta)=\frac{|E|}{\pi^2}\,h(\eta)^{-3/2}$:
  $\lim_{\lambda\to\infty}\lambda^{-1/2}\widetilde L_\lambda=\frac2\pi\int_QA$ and $\lim_{\lambda\to\infty}\lambda^{-1/2}L_\lambda=\int_Q\mathbb E\big|\sum_{n\in\mathbb Z^2}A(\xi+n)\cos2\pi\theta_n\big|\,d\xi$
  ($\theta_n$ i.i.d. uniform). Hence $\lim L_\lambda/\widetilde L_\lambda\ge1$, and $\ge\frac{\pi}{2\sqrt6}\int_Q(\sum_nA(\xi+n)^2)^{1/2}/\int_QA$. [proof being written; §2]
- **Corollary C (axis-parallel ellipses).** For $E_{a,b}=\{x_1^2/a^2+x_2^2/b^2\le1\}$, $a\ge b$:
  $c_1(1+\log\frac ab)\le\lim_\lambda L_\lambda/\widetilde L_\lambda\le C_1(1+\log\frac ab)$. So (P+) fails. [proof being written; §3]
- **Remark D (other orientations).** For badly approximable orientations the ratio grows like $(a/b)^{1/4}$ [numerical + heuristic].

## Numerical evidence so far [numerical]

Code `code_A/lebesgue.py` (row-by-row FFT, oversampling 4–8, agreement 0.1%), `code_A/ellipse_scan.py`, `code_A/rotated.py`;
outputs `code_A/scan1.txt`, `scan2.txt`, `rot1.txt`. Lattice units $X=\lambda a$, $Y=\lambda b$.

Axis-parallel centred ellipses: $L/\sqrt Y\approx2.00+0.511\log(X/Y)$ for $Y=50,100,200,400$ and $X/Y$ up to $1024$
(e.g. $Y=200$, $X/Y=1024$: $L=78.95$, $\widetilde L=41.45$, ratio $1.90$), while $\widetilde L/\sqrt Y\to\approx2.95$. The slope $0.511$ matches the real-Gaussian
model value $2\sqrt2/\pi^{3/2}=0.508$ (centred ellipse: $\mathcal D_\lambda$ is real). Off-centre $(0.31,0.17)$: slope $0.565$ vs complex-Gaussian $0.508\cdot\frac{\sqrt\pi/2}{\sqrt{2/\pi}}=0.563$.

Rotated ellipses ($Y=60$, centre $(0.31,0.17)$), ratio $L/\widetilde L$ for $X/Y=1,4,16,64,256$: angle $0$: $1.14,1.21,1.38,1.59,1.83$; angle $\arctan\frac12$:
$1.14,1.23,1.47,1.76,2.10$; angle $\pi/4$: $1.14,1.20,1.33,1.51,1.72$; angle $0.618$ rad: $1.14,1.22,1.49,1.98,2.66$ (increments of $L/\sqrt Y$
growing by $\approx\sqrt2$ per factor $4$, i.e. $\propto(X/Y)^{1/4}$).
