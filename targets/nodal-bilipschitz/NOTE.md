Curated by Paata Ivanisvili

# NOTE (no theorem): can the map $h$ in $F=\varphi\,(U\circ h)$ be bi-Lipschitz? N082, question (Q2-int)

- **Status.** Nothing is proved here. The note records a reduction to a linear problem, its dual form, the cases that can be solved, and the smallest missing lemma. The reduction is a sketch that nobody has checked. Tuesday 22 December 2026, PT.
- **Known** (`targets/bilipschitz-factorization`): the map of Nazarov, Polterovich and Sodin is not uniformly bi-Lipschitz; all admissible maps have the Beltrami coefficient $\kappa\,\overline{u_z}/u_z$ with a free amplitude $\kappa$. The examples I tried (Section 3) speak for a positive answer for a better choice of $\kappa$.

## 1. The linear problem

Let $u$ be harmonic in $\mathbb D$, $f=2\partial_zu$. For a vector field $V$ (a complex function), $V\cdot\nabla u=\operatorname{Re}(Vf)$. Move from $\varphi=1$ to the given $\varphi$ along a path $\varphi_s$ and look for $h_s$ as a flow, $\partial_sh_s=V_s\circ h_s$. The equation for $V$ is

**(LIN)** *given $\rho$ real with $|\rho|\le|f|$, find $V$ with* $4\operatorname{Re}\partial_z(V_{\bar z}f)=\rho$ *and* $\|V_{\bar z}\|_\infty+\|\operatorname{Re}V_z\|_\infty\le C$, *$C$ independent of $f$.*

Only the strain of $V$ is needed; the rotation $\operatorname{Im}V_z$ may be unbounded, because a rotation does not change $\|dh\|,\|dh^{-1}\|$. Along the path $u_s$ is not harmonic but $f_s$ is a generalized analytic function with small coefficients; the lower order terms should be absorbed by iteration (not checked). So a uniform solution of (LIN), stable under such perturbations, would answer (Q2-int) positively.

*Dual form (Hahn–Banach; the compatibility condition of the pair $(V_{\bar z},\operatorname{Re}V_z)$ gives the potential $\Theta$).* (LIN) with constant $C$ is equivalent, up to an absolute factor, to
$$\int_{\mathbb D}|f||\psi|\,dA\ \le\ C\bigl(\|\Delta\Theta\|_{L^1}+\|f\,\partial_z\psi-\partial_z^2\Theta\|_{L^1}\bigr)\qquad\text{for all real }\psi,\Theta\in C_c^\infty(\mathbb D).\tag{1}$$
A negative answer to (LIN) needs functions $f$, $\psi$, $\Theta$ that violate (1) for every $C$.

## 2. What comes for free

- *$V_{\bar z}$ bounded.* The field $\tau^w(z)=\overline{f(z)}\big/\bigl(\pi\,\overline{f(w)}\,(\bar z-\bar w)\bigr)$ satisfies $\partial_z\tau^w=\delta_w$ and $|\tau^w|/|f|=1/(\pi|f(w)||z-w|)$, which is integrable in $w$ against $|\rho(w)|\le|f(w)|$. Superposition gives $V$ with $V_{\bar z}=\frac{\bar f}f\,\bar a$, $\partial_{\bar z}a=\rho/(4f)$; this is the linearization of the map of Nazarov, Polterovich and Sodin. Its $V_z$ is only in BMO: for $f=(z^N-1)/(z-1)$ it is of size $\log N$ at $z=1$.
- *Gauge freedom.* One may add to $V_{\bar z}f$ any field $i\,\partial_{\bar z}\chi$ with $\chi$ real and $|\nabla\chi|\le C|f|$. For instance $\bar f$ is of this form, so a constant amplitude $a$ can be removed wherever a cutoff is possible.

So the whole question is a bound for $\operatorname{Re}$ of the Beurling transform of $\tau/f$ after a good choice of $\chi$.

## 3. Cases with a constant that does not depend on $f$

One zero of any order; $f=e^{\lambda z}$; the plateau case: $f$ equal to constants on regions of arbitrary shape, dense simple zeros on their boundaries and fast growth outside. In the last case $V=(v+i\eta)/f$ with $v$ the logarithmic potential of $\delta_w-\sigma$, where $\sigma\ge0$ is a measure on the boundary of the region with bounded Cauchy transform; it exists because the boundary is a continuum, whose capacity $\gamma_+$ is at least $c$ times its diameter. Harmonic measure in place of $\sigma$ is not good enough at reentrant corners.

## 4. Smallest missing lemma

Let $K^w$ solve (LIN) with $\rho=|f(w)|\delta_w$. It is enough to move $\delta_w$ once to a place where $|f|$ is larger by a big factor $A$; then one can sum over the stages with a gain $1/A$ in each. Let $\Omega_1\ni w$ be the component of $\{|f|<A|f(w)|\}$. It is simply connected, and by the maximum principle $f=A|f(w)|\,B\circ\phi^{-1}$ with a conformal map $\phi:\mathbb D\to\Omega_1$, $\phi(0)=w$, and a Blaschke product $B$ with $|B(0)|=1/A$.

**Missing:** *for every $A$ there is $C(A)$, and there is a constant $C_2$ independent of $A$, such that for every simply connected $\Omega_1$ and every Blaschke product $B$ with $|B(0)|=1/A$ there are $V$ and a measure $\sigma\ge0$ of mass $1$ on $\{|f|\ge A|f(w)|\}$ with* $4\operatorname{Re}\partial_z(V_{\bar z}f)=\delta_w-\sigma$, $|V_{\bar z}|+|\operatorname{Re}V_z|\le\frac{C(A)}{|f(w)||z-w|}$, *and such that the remaining contributions satisfy* $\int\frac{d\sigma(\zeta)}{|f(\zeta)|}\,|\nabla K^\zeta(z)|\le\frac{C_2}{A}\sup(\ldots)$ *in the sense of the bootstrap.*

The zeros of $B$ satisfy $\sum(1-|\zeta_j|)\approx\log A$. So from $w$ one can reach a part of $\partial\Omega_1$ of harmonic measure at least $\frac12$ through a sawtooth region in which $|f|\ge c(A)|f(w)|$ except near a controlled number of zeros. The open point is at the boundary of this region: $\arg f$ oscillates at all scales there, the zeros form rough walls, and I do not know how to choose the flux such that the Beurling transforms from all these scales add up to a bounded strain. In the plateau case this is the measure with bounded Cauchy transform.
