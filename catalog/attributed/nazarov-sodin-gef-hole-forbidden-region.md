# Forbidden region for Gaussian entire function zeros on the hole event (Nazarov–Sodin)

**Status: SOLVED, Ghosh–Nishry 2019. Extended to general hole shapes by Nishry–Wennman.**

## Citing works
- Subhroshekhar Ghosh, Alon Nishry, *Gaussian complex zeros on the hole event: the emergence of a forbidden region*, Comm. Pure Appl. Math. 72 (2019). arXiv:1609.00084.
- Alon Nishry, Aron Wennman, *The forbidden region for random zeros: appearance of quadrature domains*. arXiv:2009.08774. Restates the attribution.

## Attributing text (verbatim)
Ghosh–Nishry, abstract:
> "... a large ``forbidden region'' between a singular part supported on the boundary of the (scaled) hole and the equilibrium measure far from the hole. In particular, this answers a question posed by Nazarov and Sodin, and is in stark contrast to the corresponding result of Jancovici, Lebowitz, and Manificat in the random matrix setting: there is no such region for the Ginibre ensemble."

Ghosh–Nishry, introduction:
> "(the appearance of some type of a forbidden region or a gap was suspected by Nazarov and Sodin, see also [Hough 2005, Fig. 2])."

Nishry–Wennman, introduction:
> "This phenomenon was suspected to occur for circular holes by Nazarov and Sodin, and it was recently proved by Ghosh and the first-named author in [GhoshNishry1]."

## Restatement
Let \(F(z)=\sum_n \xi_n z^n/\sqrt{n!}\) be the planar Gaussian entire function, with \(\xi_n\) i.i.d. standard complex Gaussians. Condition on the hole event \(\{F\ne0 \text{ on } |z|<r\}\).

Question: as \(r\to\infty\), does the conditional zero process have a macroscopic gap (forbidden region) next to the hole?

## Answer
Yes. After scaling by \(r\), the conditional empirical measure converges to
\[
e\cdot(\text{arc length on } |z|=1)\;+\;\mathbf 1_{\{|z|\ge\sqrt e\}}\,\frac{dA(z)}{\pi}.
\]
So the annulus \(\{r<|z|<\sqrt e\,r\}\) is asymptotically empty of zeros.

Nishry–Wennman treat general hole shapes, where the forbidden regions are described by quadrature domains. They list further problems, which are their own and not attributed to Nazarov.

## Assessment
Precise. Solved. Not a target.
