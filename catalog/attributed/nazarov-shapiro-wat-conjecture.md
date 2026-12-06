# The WAT conjecture: weak asymptotic Toeplitzness of composition operators (Nazarov–Shapiro)

**Status: OPEN, with partial results (Cesàro and diagonal-mean decay).**

## Origin
F. Nazarov, J. H. Shapiro, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ. 52 (2007), 193–210.

## Citing works
- Bassam Shayya, *The WAT conjecture on the torus*, Proc. Amer. Math. Soc. 139 (2011). zbMATH 1227.42009.
- F. Abi-Khuzam, arXiv:1909.06634. Formulates a higher-dimensional version.
- Ž. Čučković, M. Nikpour (2013): a related Nazarov–Shapiro question, see `nazarov-shapiro-adjoint-toeplitz.md`.

## Attributing text (verbatim)
Shayya, abstract:
> "Let \(\varphi\) be a bounded holomorphic function on the unit disc \(U\subset\mathbb C\), let \(k\) be an integer, and define the sequence \(\{c_n\}\) by \(c_n=\int_{\partial U}\varphi(z)^n z^{k-n}dz\). Nazarov and Shapiro conjectured that if \(\|\varphi\|_{L^\infty(U)}\le1\) and \(\varphi\) is not a rotation, then \(\lim_{n\to\infty}c_n=0\). A consequence of this conjecture would be that any composition operator is weakly asymptotically Toeplitz on the Hardy space \(H^2(U)\)."

Shayya, §1:
> "The WAT conjecture, as formulated by Nazarov and Shapiro in [6], asserts that the weak asymptotic Toeplitzness of \(C_\varphi\) continues to hold when \(\varphi(0)\neq 0\)."

The PDF text extraction dropped the "\(\ne\)" symbol. The conjecture concerns \(\varphi(0)\ne0\), since the case \(\varphi(0)=0\) is easy.

Abi-Khuzam, arXiv:1909.06634:
> "This is a higher dimensional version of an earlier conjecture of Nazarov and Shapiro, the truth of which would imply that any composition operator is weakly asymptotically Toeplitz on the Hardy space \(H^{2}\). Shayya proved that the arithmetic means of the main diagonal entries, \(\{b_{n,n}\}\), decay ..."

## Restatement
Let \(\varphi:\mathbb D\to\mathbb D\) be holomorphic and not a rotation, and fix \(k\in\mathbb Z\). Then
\[
\widehat{\varphi^n}(n-k)=\frac1{2\pi}\int_0^{2\pi}\varphi(e^{i\theta})^n e^{-i(n-k)\theta}\,d\theta\;\longrightarrow\;0\qquad(n\to\infty).
\]
Equivalently, \(S^{*n}C_\varphi S^n\) converges weakly on \(H^2\), where \(S\) is the shift.

## Known
- **\(\varphi(0)=0\):** easy.
- **Cesàro \((C,\alpha)\) convergence to 0 for every \(\alpha>0\):** Shapiro (\(\alpha=1\) by Nazarov–Shapiro).
- **Shayya:** decay of arithmetic means of the diagonal entries, plus torus versions.
- The full pointwise statement is open, even for \(k=0\), as far as this search found.
- **Origin note.** Nazarov's own "Unsolved problems" web page lists this as problem 10 and credits it to Shapiro. The page was archived in 2008 at `web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html`. Verbatim:
  > "10) Joel Shapiro's question about an analytic function in the unit disk. Let f be an analytic function in the unit disk such that |f(z)|≤1 for all z in the unit disk and f is not the identity function. Is it true that the integrals of f(z)^n z^{-n} over the unit circumference with respect to the Lebesgue measure tend to 0 as n tends to infinity?"

  So the question is Shapiro's, studied jointly and published as a Nazarov–Shapiro conjecture.
- **Status recheck (December 2026):** OpenAlex lists 6 works citing Nazarov–Shapiro 2007 since 2020. None claims the conjecture (for example Lin–Lu–Zu, arXiv:2607.04102).

## Assessment
Very precise and elementary to state; one-variable complex analysis. Difficulty: hard, but **possibly tractable**. Natural tools are saddle-point asymptotics of \(\varphi^n\) near boundary points where \(|\varphi|=1\), and the Julia–Carathéodory angular derivative. Recent literature (after about 2020) was not exhaustively checked; recheck before committing effort.
