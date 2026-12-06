# Graph of local maxima of the gravitational allocation potential (Nazarov–Sodin–Volberg, Question 12.6)

**Status: PARTIAL. An analogous model was solved (Holden–Peres–Zhai). The original Gaussian analytic function question is OPEN.**

## Origin
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), §12 "Questions", Question 12.6.

## Citing work
N. Holden, Y. Peres, A. Zhai, *Gravitational allocation for uniform points on the sphere*, Ann. Probab. 49 (2021). arXiv:1704.08238.

## Attributing text (verbatim)
Holden–Peres–Zhai, §1:
> "The next theorem shows that the expected number of local maxima of the potential \(U\) is of order \(\frac{n}{\log n}\). The theorem addresses a question of Nazarov, Sodin, and Volberg [NSV07, Question 12.6], who, in the context of gravitational allocation to the zero set of a Gaussian analytic function, ask about properties of the graph whose vertices are maxima for the potential \(U\) and whose edges formed by allocation cell boundaries."

## Restatement
Let \(f\) be the planar Gaussian entire function with zero set \(Z\), and \(U(z)=\log|f(z)|-|z|^2/2\) the random potential. Gravitational allocation sends each point along the gradient flow of \(U\) to a zero, and the basins of the zeros tile the plane.

Question: describe the random planar graph whose vertices are the local maxima of \(U\) and whose edges run along basin boundaries. What are its density, degree distribution, and so on?

## Partial results
- Holden–Peres–Zhai: in the analogous model of \(n\) i.i.d. uniform points on the sphere with the gravitational potential, the expected number of local maxima is \(\Theta(n/\log n)\).
- Abreu (arXiv:2210.06721): the mean density of local maxima of \(|f|e^{-|z|^2/2}\) for the Gaussian entire function is 1/3 per zero, i.e. \(1/(3\pi)\) per unit area. Converting this into basin-graph statistics needs further identities. See `nsv-allocation-basin-neighbours.md`.

## Assessment
The question is somewhat open-ended ("properties of the graph"). A sharp sub-question is the expected degree of a maximum-vertex, or the mean number of cells meeting at a maximum. Difficulty: medium–hard. Possibly tractable via Kac–Rice combined with the topology of the gradient flow.
