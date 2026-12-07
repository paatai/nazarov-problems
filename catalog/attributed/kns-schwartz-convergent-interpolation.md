# Schwartz-convergent Fourier interpolation formulas for supercritical pairs (Kulikov–Nazarov–Sodin)

**Status: PARTIALLY SOLVED.** Cassese–Ramos (2025) give "a first partial answer" for a sub-range of power sequences. The general supercritical case is OPEN.

## Origin
A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, arXiv:2306.14013 (2023).
- They prove that every supercritical pair \((\Lambda,M)\) is a uniqueness pair for the Schwartz space. Supercritical means
  \[\limsup_{|j|\to\infty}|\lambda_j|^{p-1}(\lambda_{j+1}-\lambda_j)<\tfrac12,\qquad \limsup_{|j|\to\infty}|\mu_j|^{q-1}(\mu_{j+1}-\mu_j)<\tfrac12,\qquad \tfrac1p+\tfrac1q=1.\]
- They upgrade this to an interpolation formula
  \[f=\sum_{\lambda\in\Lambda}f(\lambda)a_\lambda+\sum_{\mu\in M}\widehat f(\mu)b_\mu,\]
  which converges in a weighted Sobolev-type Hilbert space \(\mathcal H_{s,p,q}\).

Verbatim (KNS, after the interpolation corollary):
> "On the other hand, it is important to note that the functions \(a_\lambda, b_\mu\) depend on \(s\) and that we do not know whether there exists a similar interpolation formula convergent in the topology of the Schwartz space \(\mathcal S\)."

## Citing work
G. Cassese, J. P. G. Ramos, *On the regularity of Fourier interpolation formulas*, arXiv:2503.15733 (2025).

## Attributing text (verbatim)
Cassese–Ramos, Introduction:
> "(ii) that a certain subset of the interpolation formulae considered by Kulikov–Nazarov–Sodin may actually be upgraded to be convergent in the Schwartz class, giving a first partial answer to a question posed by the authors of [KNS]."

Cassese–Ramos, section heading "An answer to a question of Kulikov, Nazarov and Sodin":
> "Now that we have found a family of critical \(\mathcal S\)-interpolation pairs, we can use them and the tools that we have developed to answer positively to the question of Kulikov, Nazarov and Sodin:
> **Theorem.** Given \(\alpha, \beta<\frac 29\), there exists a constant \(c\) such that, the pair \((\{\pm cn^\alpha\}, \{\pm cn^\beta\})\) is a \(\mathcal S\)-interpolation pair."

(The source reads "Given \(\alpha,\frac 29\), \(\beta<\frac 29\)", an evident typo for \(\alpha,\beta<\frac29\).)

> "**Remark.** While the result is does not cover the whole range of sequences introduced by Kulikov, Nazarov and Sodin, our method is susceptible to automatic generalisations: an improvement in the estimates concerning the decay of \(a_n, \widehat a_n\) automatically implies ... an improvement in the admissible range of the theorem above."

## Restatement
Let \((\Lambda,M)\) be a \((p,q)\)-supercritical pair, \(1/p+1/q=1\). Do there exist functions \(a_\lambda,b_\mu\in\mathcal S\) such that, for every \(f\in\mathcal S\),
\[f=\sum_{\lambda\in\Lambda}f(\lambda)a_\lambda+\sum_{\mu\in M}\widehat f(\mu)b_\mu,\]
with the series converging in the Fréchet topology of \(\mathcal S\)? (Cassese–Ramos call such pairs strong \(\mathcal S\)-interpolation pairs.) Cassese–Ramos show that convergence in \(\mathcal S\) is equivalent to the existence of a strong Schauder frame, which in turn is equivalent to complementedness of the range of the evaluation operator.

## Known
- **Power pairs:** yes for \((\{\pm cn^\alpha\},\{\pm cn^\beta\})\) with \(\alpha,\beta<2/9\) and suitable \(c\) (Cassese–Ramos 2025). Such a pair is supercritical when \(\alpha+\beta<1\), so most of the range is open.
- **Critical case:** yes for the critical Radchenko–Viazovska pair \((\sqrt n,\sqrt n)\) and its small perturbations (Ramos–Sousa; Cassese–Ramos).
- **Related:** Berghaus–Bondarenko–Radchenko–Seip–Sun (arXiv:2512.18677) show that the Radchenko–Viazovska basis functions do not form a Riesz basis of the even part of the KNS space \(\mathcal H\). They call this "a problem that arises naturally from the work of Kulikov, Nazarov, and Sodin".

## Assessment
- **Precision:** precise (a yes/no question for each pair, or for the whole class).
- **Difficulty:** medium–hard. The remaining step is quantitative: better decay estimates for the interpolating functions \(a_n,\widehat a_n\) would extend the range automatically, per Cassese–Ramos's remark.
- **Tractability:** extending the range \(\alpha,\beta<2/9\) (for example to \(\alpha=\beta<1/2\)) looks **possibly tractable**.
