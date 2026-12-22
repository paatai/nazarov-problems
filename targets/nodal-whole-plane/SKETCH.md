Curated by Paata Ivanisvili

# SKETCH: N093 (a) in the whole plane for the random plane wave

Target `nodal-whole-plane`. Started 02:25 PT, 22 December 2026.

**Notation.** $A(z;r,R)=\{r\le|x-z|\le R\}$. $\mathrm{Circ}_R$: a closed curve in $\{F>0\}$ surrounds $\{|x|\le R\}$. $a_4(r,R)$: probability that at least four nodal arcs cross $A(0;r,R)$, i.e. that two different components of $\{F>0\}\cap A(0;r,R)$ cross. BAD: (a) fails.

## 0. Reformulation
(a) holds iff $\limsup_R\mathbb P(\mathrm{Circ}_R)>0$; in BAD $\mathbb P(\mathrm{Circ}_R)\to0$, so every annulus of fixed ratio is crossed by both signs with probability $\to1$.

## 1. Main idea (works): gluing by uniqueness instead of positive association
In BAD every disc of radius $R$ sends a $+$ arm to distance $KR$ with probability $\to1$. Put $m\approx2\pi(K+1)$ such discs in a closed chain at distance $(K+1)R$ from $0$. If no disc of the chain has four alternating arms, neighbouring arms belong to the same crossing component; so all arms are joined and there is a $+$ circuit. Hence
$$\mathbb P(\text{circuit at scale }R)\ge\frac{1-m\,a_4(2R,(K-1)R)}{1+m}\qquad\text{for all }R,K.$$
No positive association, no decay of correlations, no symmetry except $F\sim-F$. **Consequence:** (a) holds if the four-arm probability at level $0$ is below $c/K$ at infinitely many scales $R$, for one $K$ (four-arm exponent $>1$; critical percolation: $5/4$).

## 2. Second conditional theorem
Weak positive association for connection events in rectangles (uniform lower bound for $\mathbb P(E_1\cap\dots\cap E_k)$ in terms of $\min\mathbb P(E_i)$) implies (a) for all fields with the symmetries of the square. Neither mixing nor uniqueness is needed, because infinitely many good scales are enough. (For *all* increasing events the property is false for the plane wave: $\int\psi F=0$ if $\hat\psi=0$ on the unit circle.)

## 3. Kill tests
**Test model (UST).** Thicken the uniform spanning tree of $\mathbb Z^2$ (colour $+$) and its dual tree (colour $-$), with a uniform random shift. Stationary, ergodic (not mixing under all translations), symmetries of the square, colours exchangeable, smooth interface; both colours have one unbounded component. So BAD holds. *Every argument that applies to this model is dead.*

| Idea | Verdict |
|---|---|
| (1) compactness, symmetry, winding | dead alone: UST has all these properties; its branches wind in both directions |
| (2) box crossing with the slit-plane theorem instead of positive association | dead alone (UST). With gluing by uniqueness it becomes Section 1; the price is the four-arm bound. UST: four-arm exponent $3/4<1$, consistent |
| (3) finiteness, uniqueness of unbounded domains | dead alone: double the Peano curve of the UST, i.e. put $n$ parallel strips between tree and dual tree; this gives any even number of unbounded domains |
| (4) exact alternative on $\mathbb{RP}^2$ | dead alone: a spanning tree of a graph on $\mathbb{RP}^2$ and its dual satisfy the alternative (one of them has exactly one cycle, and it is non-contractible). It gives circuits at the largest scale only; nothing is transported to smaller scales |
| level shift (spectral mass near $0$) | not available for the plane wave (no positive function solves $\Delta h=-h$ on $\mathbb R^2$). For other fields it gives four-arm exponent $\ge1$; the criterion needs $>1$ |

## 3a. Added at 03:50 PT: finite range
For colourings of the triangular lattice with finite range of dependence, self-duality, lattice symmetries and bounded conditional probabilities, box crossing holds WITHOUT positive association: explore the first crossing from one side, take the second path from an independent copy and use only its last part, join by a bounded number of vertices. (Known in substance: Shyta 2026, Bollobás and Riordan 2010.) So positive association is not the point; for the plane wave there is no unexplored independent region. Numerically the four-arm exponent of the plane wave is close to 5/4.

## 4. What a proof for the plane wave must use
A property that fails for the UST. Candidates: (i) four-arm bound $o(1/K)$ at infinitely many scales; (ii) weak positive association of connection events at level $0$.

## 5. Plan for the report
Theorem A (reformulations), Theorem B (inequality above and criterion), Theorem C (criterion by weak association), Theorem D (structure in the case BAD), Proposition E (spherical harmonics, $\mathbb{RP}^2$), Section on the test model. Everything that is not proved is marked [open].
