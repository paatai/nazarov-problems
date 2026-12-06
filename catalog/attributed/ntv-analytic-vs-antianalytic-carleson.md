# Analytic vs. anti-analytic operator Carleson embeddings (Nazarov–Treil–Volberg)

**Status: SOLVED (negative answer), Rydhe 2017.**

## Citing work
- Eskil Rydhe, *Vectorial Hankel operators, Carleson embeddings, and notions of BMOA*, GAFA 27 (2017). arXiv:1604.05505.
- Also: E. Rydhe, PhD thesis (Lund 2017), *On some topics in operator theory: an unfinished story about mathematics*. Its introduction calls this the resolution of a *conjecture* of Nazarov, Treil and Volberg.

## Attributing text (verbatim)
Rydhe, arXiv:1604.05505, Introduction (paragraph before the Corollary on the anti-analytic Carleson embedding):
> "In the scalar case it is obvious that these two conditions are equivalent. In the general case, this is no longer obvious. In fact, whether or not the two conditions define the same class of functions was posed as an open question by Nazarov, Treil, and Volberg in [NTV 1997]. They later restated the question in a joint paper with Pisier [NPTV 2002]. We answer this question in the negative:"

Rydhe thesis, introduction:
> "Perhaps the highlight of this thesis is the affirmative resolution of the conjecture by Nazarov, Treil, and Volberg [16], that there exists an operator-valued measure for which the corresponding analytic Carleson embedding is bounded while the anti-analytic ditto is not."

Original sources of the question: F. Nazarov, S. Treil, A. Volberg, *Counterexample to the infinite-dimensional Carleson embedding theorem*, C. R. Acad. Sci. Paris 325 (1997); and F. Nazarov, G. Pisier, S. Treil, A. Volberg, *Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts*, J. Reine Angew. Math. 542 (2002).

## Restatement
Let \(H\) be a separable infinite-dimensional Hilbert space, \(L=B(H)\), and \(\phi:\mathbb D\to L\) analytic. Let \(\mathcal O_1(H)\) be the \(H\)-valued analytic functions on a neighbourhood of \(\overline{\mathbb D}\) with \(\|f\|_{H^2(H)}\le1\). Compare two conditions:
- **Analytic embedding:** \(\sup_{f\in\mathcal O_1(H)}\int_{\mathbb D}\|(D\phi)(z)f(z)\|_H^2(1-|z|^2)\,dA(z)<\infty\).
- **Anti-analytic embedding:** \(\sup_{f\in\mathcal O_1(H)}\int_{\mathbb D}\|(D\phi)(z)f(\bar z)\|_H^2(1-|z|^2)\,dA(z)<\infty\). Rydhe calls this class \(\mathrm{BMOA}_{\mathcal C}(L)\).

In the scalar case the two conditions coincide. Question: do they define the same class of operator-valued symbols?

## Answer
No. Rydhe constructs a bounded analytic \(\phi:\mathbb D\to L\) satisfying the analytic condition but not the anti-analytic one. Consequently the corresponding operator BMOA classes differ, with strict inclusions.

## Assessment
Precise. The question is closed. Difficulty was "hard" (it was open for about 20 years). Not a target.
