Curated by Paata Ivanisvili

# SKETCH: N091, lower bounds for the number of large nodal components of random spherical harmonics

Target `large-components-lower`. Started 04:10 PT, 22 December 2026. Main problem: N091. N089 (upper bound for the number of components of spherical harmonics) was looked at first as the second choice, see the end.

**Known (sheet N091, item (3)).** If $\pi_+(r,Kr)$, the probability that $\{f_n>0\}$ crosses the annulus $r\le d(x,\cdot)\le Kr$, is below $\frac12$, i.e. if a circuit of each sign occurs with probability $>\frac12$, then there are $\gtrsim r^{-2}$ nodal components of diameter $\asymp r$ on average. No other lower bound is known.

**Idea that works: circuits at one scale, averages at a smaller scale.** Suppose that with *some* positive probability $\eta$ a positive circuit surrounds $B(y,r)$ in $A(y;r,Kr)$. Let $s=r/L$. For $x\in B(y,r/4)$ let "only $+$ at $x$" mean: at scale $s$ around $x$ there is no crossing and no circuit of $\{f_n<0\}$. "Only $+$" and "only $-$" exclude each other, and $f_n\sim-f_n$; so "only $+$" has probability $\le\frac12$. Local observables at scale $s$, averaged over $B(y,r/4)$, are close to their mean if $L$ is large, *uniformly in the scale* (blind reconstruction of `nodal-large-components`, Lemma 2.2, valid on the sphere up to macroscopic scales). So with high probability $B(y,r/2)$ contains a connected negative set of diameter $\ge s$. Inside the positive circuit it is enclosed, and the outer boundary of its nodal domain is a nodal component of diameter between $r/L$ and $2Kr$ inside $B(y,Kr)$. Disjoint discs give different components: $\gtrsim r^{-2}$ components, the conjectured order. (Even with high probability, by averaging the good event over the whole sphere.)

**Consequences.**
1. With the chain argument of `nodal-whole-plane` (Theorem B, on the sphere): the lower bound holds at every scale $r$ at which the probability of four nodal arcs crossing $A(x;2r,(K-1)r)$ is below $1/\lceil2\pi(K+1)\rceil$ for one $K$. One scale, no limit to the plane wave.
2. The mean number of nodal components of diameter $\ge n^{-\alpha}$ tends to infinity, unless along a subsequence circuits disappear at all mesoscopic scales (probability $\to0$ uniformly as $r\to0$). In that case both signs cross almost every annulus at all these scales, and four-arm probabilities stay $\ge1/m-o(1)$ for every $K$.

**What fails.** In the second case nothing forces many *components*: large nodal arcs exist everywhere, but one component can carry them all (test model: spanning tree and dual tree on the sphere; its interface is a single curve). The tools used here do not exclude it.

**Rejected first ideas.** (i) Barrier with Bessel functions: density $e^{-CR^2}$ at scale $R$, useless for $R=n^{1-\alpha}$. (ii) Counting arcs instead of components: same obstruction. (iii) Euler characteristic, Gauss–Bonnet, sums over the nesting tree: identities hold trivially. (iv) Antipodal symmetry: one invariant component ($n$ odd) or an invariant domain ($n$ even), no growth.

**N089 (second choice).** Idea: for non-singular harmonics, nodal domains whose area is close to the Faber–Krahn minimum must, outside places of large local growth, be simply connected (thin tentacles force large growth by quantitative unique continuation), and their parent domains contain a ring of definite width around them. This gives an upper bound below Pleijel's constant for components, but only by a tiny amount governed by the growth lemma; no clear gain over the constant that Donnelly's extension of Bourgain's and Steinerberger's bounds gives for all domains. Not pursued.

**Note of 05:10 PT, 22 December 2026 (from the constructor of `targets/spherical-harmonics-count-upper`).** N089 is taken by that target (order of the lead). Your main problem N091 is not touched.
