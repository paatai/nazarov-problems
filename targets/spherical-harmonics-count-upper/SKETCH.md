Curated by Paata Ivanisvili

# SKETCH: N089, an upper bound for the number of nodal components of spherical harmonics

Target `spherical-harmonics-count-upper`. Started 04:18 PT, sketch written 05:25 PT, 22 December 2026.

Notation: $f\not\equiv0$ a real spherical harmonic of degree $n$ on $S^2$, $Z=\{f=0\}$, $N(f)$ the number of components of $Z$, $D(f)$ the number of nodal domains, $\kappa_N=\limsup_n n^{-2}\max N$, $\kappa_D=\limsup_n n^{-2}\max D$, $j=j_{0,1}=2.4048\ldots$, $\theta_n$ the first zero of $P_n(\cos\theta)$.

**Known (sheet, `targets/spherical-harmonic-components`).** $0.25108\le\kappa_N\le 4/j^2-\delta=0.6916\ldots$ with a tiny $\delta$; the upper bound is the one for domains (Pleijel, Bourgain, Steinerberger, Donnelly). $\kappa_D\ge\frac12$.

**Idea 1 (works): length instead of area.** Every great circle meets $Z$ in at most $2n$ points, so the length of $Z$ is at most $2\pi n$ (Crofton). Each component $K$ of $Z$ has a nodal domain in each component of its complement, so by Faber–Krahn and the isoperimetric inequality its length is at least $2\pi\sin\theta_n$. Hence
$$N(f)\le\frac n{\sin\theta_n},\qquad \kappa_N\le\frac1j=0.41583\ldots<\frac12\le\kappa_D .$$
For domains the same argument gives only $2/j=0.83$, because every nodal arc is used from both sides; for components it is used once. Consequence: the maximal number of domains is never attained by a non-singular harmonic ($n\ge2$), and harmonics with $\ge n^2/2$ domains have at least $(\frac12-\frac1j-o(1))n^2$ singular points with multiplicity.

**Idea 2 (works): the constant $1/j$ is not attained.** If $N\approx n^2/j$, almost all components are almost circles of radius $j/n$, and almost all zeros on almost all great circles are real and lie on them. Inside such a component $f\approx cJ_0(nr)$; on typical lines this persists outside (growth bound from the weak-type inequality of Kolmogorov), so the arcs next to it have length $\ge(j_{0,2}-j_{0,1})/n$. The arcs then need more than the total length $2\pi$: $\frac\pi2j_{0,1}+j_{0,2}-j_{0,1}=6.89>2\pi$.

**Idea 3 (fails): inequalities for real algebraic curves without the Laplace equation.** Harnack: $\sim n^2$. Comessatti–Petrovskii for the double cover of the quadric branched along a curve of bidegree $(2k,2k)$: at most $\sim\frac34n^2$ ovals of one sign bounding discs. Critical points (at most $2(n^2-n+1)$): $\sim n^2$. All are weaker than Pleijel.

**Idea 4 (opposite direction, so far fails): more components.** Local patterns: the square grid has density $\frac1{4\pi^2}$, i.e. $n^2/\pi=0.318n^2$, if all crossings are opened with one sign; the hexagonal pattern gives $0.276n^2$. Globally the two-wave patterns on the round sphere are the separable ones (two families of confocal curves), with at most $n^2/4$. The caps left free by $Y_{n,n/2}$ can be filled only where the resolving term $\sin^n\theta\cos n\varphi\approx2^{-n}$ allows it, which is the reason for the small gain in the earlier paper.

**Idea 5 (open): the bound by $\frac1{4\pi}\cdot$ density for local patterns.** By the length argument every planar solution of $\Delta u+u=0$ with zero density at most $1/\pi$ on lines has at most $\frac1{4\pi j}=0.0331$ components per unit area. The best pattern known to me is the square grid, $0.0253$. The gap between $\frac14$ and $\frac1j$ is therefore partly local, partly global.

---

**Status at 06:05 PT.** Ideas 1 and 2 are carried out in `constructor_A.md`. The proof of Idea 2 became shorter and stronger than sketched above: almost minimal components are *rare* ($\le\eta n^2$ for every $\eta>0$), because two copies of the pattern $J_0(\sqrt{d^2+t^2})$ at bounded distance on one great circle would make the limit function periodic.

**Attempts to get an explicit constant below $1/j$ (none of them finished; recorded for later passes).**
1. *Shape of the components.* Useless alone: the ovals of the hexagonal pattern are only $0.04\%$ longer than the minimum. The gain must come from the non-real zeros on great circles (the hexagonal pattern uses $30.2$ of $45.6$ area units per oval for real zeros).
2. *Exact identity.* For non-singular $f$ the non-real zeros of $f$ on a random great circle satisfy $\mathbb E_C\sum_l2\pi\,(-\operatorname{Im}T''/T')(z_l)=\pi n(n-1)$, sum over the zeros in the upper half-plane (class formula, averaged). Singular crossings of two arcs contribute $\pi$ each. This forces non-real zeros unless there are about $n^2$ almost-crossings, while Faber–Krahn allows at most $0.69n^2$ faces. Missing: a bound of the weight $-\operatorname{Im}T''/T'$ by the number of non-real zeros (clusters of zeros).
3. *Bezout with derivatives of $f$.* $f$ and $\operatorname{Re}(e^{i\alpha}\,\partial_z^3f)$ (suitably globalized) have at most $2n^2$ common zeros, and the second function has at least 6 zeros on every oval along which $(\partial_\nu-i\partial_\tau)^3f$ does not wind around $0$. Such ovals number at most $n^2/3$. Circles have this property, but it is lost already for a deformation of size $2\%$ in the fourth Fourier mode (squares have only 2 zeros).
4. *Mass balance.* $\int f=0$ on every disc of radius $j_{1,1}/n$, and $|u|\le A\sin\operatorname{dist}(\cdot,\{u=0\})$ if $|u|\le A$. If all extremal values had the same size, this would give $0.357n^2$. Different amplitudes destroy the argument.
5. *Local barrier.* The square grid with all crossings opened in the same way has density $n^2/\pi$; so local arguments cannot go below $0.318$.
6. *Growth in mean square (carried out for single $f$, `constructor_A2.md`).* The fraction of real zeros on great circles is at most $\inf_\tau\frac{\frac12\log I_0(2\tau)+\kappa(f)}\tau$, where $\kappa(f)$ is the logarithm of the quotient of the quadratic and the geometric mean of $|f|$. For a universal constant one would need a bound of this quotient at the scale $1/n$ at most places where ovals occur. Not available: amplitudes of neighbouring ovals may differ strongly.
