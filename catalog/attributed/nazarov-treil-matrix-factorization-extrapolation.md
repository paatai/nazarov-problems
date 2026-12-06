# Jones factorization and Rubio de Francia extrapolation for matrix \(A_p\) weights (Nazarov–Treil problem)

**Status: SOLVED** by M. Bownik and D. Cruz-Uribe (arXiv 2022; Math. Ann. 2026).

## Origin
F. Nazarov, S. Treil, *The hunt for a Bellman function: applications to estimates for singular integral operators and to other classical problems of harmonic analysis*, Algebra i Analiz 8 (1996), §11.5.4. The text below is as quoted by Cruz-Uribe:
> "Actually, the whole theory of scalar \((A_p)\)-weights can be transferred to the matrix case except two results...the Peter Jones factorization and the Rubio-de-Francia extrapolation theory. But today (May 1, 1996) we do not know what the analogues of these two things are in high dimensions."

## Citing works (attribution, verbatim)
- M. Bownik, D. Cruz-Uribe, *Extrapolation and factorization of matrix weights*, arXiv:2210.09443; Math. Ann. (2026), Introduction:
  > "The purpose of this paper is to extend the theory of matrix \(\mathcal A_p\) weights by proving the Jones factorization theorem and the Rubio de Francia extrapolation theorem in this setting. Our work answers a longstanding open question first raised (we believe) by Nazarov and Treil in 1996 [§11.5.4]."
- D. Cruz-Uribe, *Recent results on matrix weighted norm inequalities*, arXiv:2508.13352 (2025):
  > "In the 1990s Nazarov and Treil posed two fundamental problems: extend the Jones factorization theorem and the Rubio de Francia extrapolation theorem to matrix weights. ... These problems were finally solved in 2022."

## Restatement
For \(d\times d\) matrix weights \(W\) and the matrix \(\mathcal A_p\) class (Nazarov–Treil–Volberg):
- **Factorization:** find an analogue of \(w=w_1w_2^{1-p}\) with \(w_i\in A_1\).
- **Extrapolation:** if an operator is bounded on \(L^{p_0}(W)\) for all \(W\in\mathcal A_{p_0}\), show it is bounded on \(L^p(W)\) for all \(W\in\mathcal A_p\), \(1<p<\infty\).

Bownik–Cruz-Uribe do this using convex-set-valued maximal operators (convex-body Rubio de Francia algorithm).

## Remaining related problem (not attributed to Nazarov)
Cruz-Uribe (2025) notes that "applying extrapolation to the sharp bound for \(p=2\) yields a worse estimate than is known for other values of \(p\). It is an interesting problem to understand why extrapolation fails in the matrix case to give the best possible dependence."

The matrix \(A_2\) conjecture (exponent 1) was posed by Bickel–Petermichl–Wick and Pott–Stoica, not by Nazarov. It was disproved by Domelevo–Petermichl–Treil–Volberg (arXiv:2402.06961): the sharp exponent is \(3/2\), the bound Nazarov–Petermichl–Treil–Volberg proved in 2017.

## Assessment
Precise. It was hard (open for about 26 years) and is now solved.
