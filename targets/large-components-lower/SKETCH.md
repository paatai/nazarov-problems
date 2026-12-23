Curated by Paata Ivanisvili

# SKETCH: N091, lower bounds for the number of large nodal components of random spherical harmonics

Target `large-components-lower`. Started 04:10 PT, 22 December 2026; rewritten 07:36 PT. Main problem: N091. N089 (upper bound for the number of components of spherical harmonics) was looked at first as the second choice, see the end.

**Known (sheet N091, item (3)).** If a circuit of $\{f_n>0\}$ in $A(x;r,Kr)$ has probability $p_n(r,Kr)>\frac12$, there are $\gtrsim r^{-2}$ nodal components of diameter $\asymp r$ on average. No other lower bound is known.

**Idea that works: circuits at one scale, averages at a smaller scale.** Let $p_n(r,Kr)\ge\eta$ with *some* $\eta>0$, and let $s=r/L$. For $x\in B(y,r/4)$ let "only $+$ at $x$" mean: at scale $s$ around $x$ there is no crossing and no circuit of $\{f_n<0\}$. "Only $+$" and "only $-$" exclude each other, and $f_n\sim-f_n$; so "only $+$" has probability $\le\frac12$. Local observables at scale $s$, averaged over $B(y,r/4)$, have variance $\le CKs/r$, *uniformly in the scale and in the observable* (`nodal-large-components`, blind reconstruction, Lemma 2.2). So outside probability $\frac\eta2$ the disc $B(y,r/2)$ contains a connected negative set of diameter $\ge s$, if $s=c\eta r/K$. Inside the positive circuit it is enclosed, and the outer boundary of its nodal domain is a nodal component of diameter between $s$ and $2Kr$ inside $B(y,Kr)$. Disjoint discs give different components: $\ge\frac\eta{2K^2}r^{-2}$ on average.

**Consequences.**
1. The dependence on $\eta$ and $K$ is polynomial. So $p_n(n^{-\alpha},n^{-\alpha+\varepsilon})\ge n^{-\varepsilon}$ for all $\varepsilon$ gives the exponent $2\alpha$; and if the mean number of components of diameter $\ge n^{-\alpha}$ stays bounded, circuits have polynomially small probability at all scales between $n^{-\alpha}$ and $1$.
2. With the chain argument of `nodal-whole-plane` (Theorem B, on the sphere) circuits can be replaced by "four arms with probability slightly below $1/\lceil2\pi(K+1)\rceil$".
3. Without any hypothesis: both signs have connected sets of diameter $\ge r$ in almost every disc of radius $\lambda r$. They are separated by a nodal component of diameter $\ge r$. So long components are dense; they contain $\ge cr^{-2}$ disjoint arcs of span $r$ (the conjectured order for arcs) and carry length $\ge c/r$.
4. Barrier method: diameters up to $c\log n/n$ occur $n^{2-\varepsilon}$ times.

**What fails: the crossing case.** If circuits have polynomially small probability, large nodal arcs exist everywhere, but one component can carry them all (test model: spanning tree and dual tree on the sphere). Ideas tried:
- *Switching saddle points.* $k$ saddles with four long arms and independent signs give at least $ck$ long components (planar graph: half of the vertices of $G$ or of $G^*$ have bounded degree). The map $f\mapsto f-2f(z)P_n(\cos d(z,\cdot))$ switches one saddle and preserves the law. *Fails so far:* the change is of size $|f(z)|(n\,d)^{-1/2}$ at distance $d$, and it can switch other saddles that decide connections; and branches may be thick, i.e. cut only by switching many saddles at once.
- *Topological identities, antipodal symmetry, restriction to great circles, Euler characteristic, Gauss–Bonnet:* no information on the number of long components.
- *Barrier with Bessel functions:* density $e^{-CR}$ at scale $R$, useless for $R=n^{1-\alpha}$.

**N089 (second choice).** Idea: for non-singular harmonics, nodal domains whose area is close to the Faber–Krahn minimum must, outside places of large local growth, be simply connected (thin tentacles force large growth by quantitative unique continuation), and their parent domains contain a ring of definite width around them. This gives an upper bound below Pleijel's constant for components, but only by a tiny amount governed by the growth lemma. Not pursued.

**Note of 05:10 PT, 22 December 2026 (from the constructor of `targets/spherical-harmonics-count-upper`).** N089 is taken by that target (order of the lead). Your main problem N091 is not touched.
