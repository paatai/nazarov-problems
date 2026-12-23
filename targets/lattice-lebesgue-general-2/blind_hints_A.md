Curated by Paata Ivanisvili

# Second-level hints (statements of key lemmas, no proofs), N223, slug lattice-lebesgue-general-2

To be opened only if the reconstruction from `blind_statements_A.md` alone fails. Record which hints were used. Notation as there; $m(x)=\min\{1,Ax^{-4}\}$, $A=(8/\pi)^4$, so $\hat\beta^2\le m$.

**H1 (multiscale localization, known).** For $f\in\ell^1(\mathbb Z^2)$ and any centres $v_{a,d}\in\mathbb Z^2$: $\int_{\mathbb T^2}\lvert\sum_kf(k)e(k\cdot t)\rvert dt\ge\frac14\sum_{a,d\ge1}\int_{D_{a,d}}\lvert\sum_kf(k)w_{a,d}(k-v_{a,d})e(k\cdot t)\rvert dt$. (The windows are Fourier transforms of probability measures supported in a small box, and the enlarged boxes overlap at most 4 times.)

**H2 (the windowed plane is invisible, quadrants are visible).** $\sum_{k\in\mathbb Z^2}w_{a,d}(k-v)e(k\cdot t)=0$ on $D_{a,d}$; for a quadrant the integral over $D_{a,d}$ is at least $0.1321^2$ ($a,d\ge3$).

**H3 (matched edge).** After the changes $u=L_1\sigma$, $y=L_2\rho$, the windowed half-plane with slope $\kappa L_2/L_1$ becomes, up to an error whose integral over $D_{a,d}$ is $O(1/L_2+1/L_1^2)$, the function $L_1L_2\Theta(L_1t_1,L_2t_2)$ with
$$\Theta(\xi,\eta)=\frac i{2\pi}\int\beta(\eta-q)\beta(\xi+\kappa q)e(qc')\frac{dq}q\quad(\lvert\eta\rvert\ge\tfrac12),\qquad\int_{\frac12\le\lvert\xi\rvert,\lvert\eta\rvert<1}\lvert\Theta\rvert\ge\cos\bigl(\tfrac{\pi c'}4\bigr)\frac1\pi\int_0^\infty\Psi(q)\Psi(\kappa q)\frac{dq}q,$$
$\Psi(y)=\int_{y-1}^{y-1/2}\beta$, $\Psi=1$ on $[\frac58,\frac78]$. (Columns: Euler–Maclaurin in $k_2$, so the integer rounding of the edge costs $O(1)$ per column; Poisson summation in $k_1$.)

**H4 (perturbation).** Replacing the model $S$ by $R$ changes the integral over $D_{a,d}$ by at most $\delta_{a,d}(R\triangle S,v)^{1/2}$ (Cauchy–Schwarz and Parseval on a box of measure $1/(L_1L_2)$).

**H5 (Theorem Y(a), which pairs and which places).** Use the pairs with $j=a-d\ge j_0$ and $2^{a+j}\le\theta N$. Near $p_0$ the arc has the tangent slope $\kappa2^{-j}$, $\kappa\in[\frac56,\frac65]$, on an arc of horizontal length $\asymp2^{-j}$. The centre is a lattice point next to the scaled arc, the model is the half-plane bounded by the tangent. The curvature costs $\lesssim\Lambda L_1^2/(NL_2)\le\Lambda\theta$ in weighted density. Everything at distance $\gtrsim N$ and all junk at horizontal distance $\gtrsim2^{-j}N$ costs little by the decay of $m$.

**H6 (averaging over the place).** Average over the $\asymp2^{-j}N$ possible centres $v$ on the matched part of the arc. For a junk point $k$ at the vertical distance $\lvert d_k\rvert$ from the scaled arc,
$$\sum_vm\Bigl(\frac{k_1-v_1}{L_1}\Bigr)m\Bigl(\frac{k_2-v_2}{L_2}\Bigr)\le4000\,L_1\min\Bigl\{1,\Bigl(\frac{L_2}{\lvert d_k\rvert}\Bigr)^3\Bigr\},$$
because along the arc the height of the centre changes monotonically by $\asymp L_2/L_1$ per column. Then sum over dyadic bands $B(x,h)$ with $h\ge8L_2/N$; use the hypothesis for $h\le x^2$ and the trivial count of lattice points for $h>x^2$.

**H7 (Theorem Y(b)).** One fixed centre, the lattice point next to the corner, for all pairs with $L\ln^2N\le2^a,2^d\le\theta N$; layer-cake formula for $m$ and the hypothesis on rectangles.

**H8 (Corollary Z).** The junk is contained in the vertical boxes $\lvert\xi-x_i\rvert\le\varphi(h_i)$, $\lvert\eta-Y_i\rvert\le h_i$. In a band $B(x,h)$ only the $x_i\in[\frac x9,9x]$ matter. Cusps with $h_i<\frac1N$ have all their lattice points within distance $2$ of the scaled arc. For $h_i\in(2^{-l-1},2^{-l}]$ count columns times points per column, use (C1) for the number of cusps and (C2) to see that $2^l>\frac1{18x}$, so that $e^{-2^l}$ is small.
