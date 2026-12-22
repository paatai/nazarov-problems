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
