Curated by Paata Ivanisvili

# Sketch: a Turán inequality across a central gap (lead L8; context N129, N234)

Started 22:05 PT, 21 December 2026. Main problem chosen: (b) of the task, the question of Halász (1983, p. 260): can the exponent
$n\sqrt a$ in $|f(0)|\le30n^2e^{6n\sqrt a}\max_{a\le x\le a+1}|f|$ be replaced by $na$ when $f(0)$ is compared with values on both sides,
$\max_{a\le|x|\le a+1}|f(x)|$? (Here $f=\sum_{j\le n}b_je^{\lambda_jx}$.) Status: a proof was found, see `constructor_A.md`.

## Ideas and how they fared

1. **Reduction to even functions** (survives). $c(x)=\frac12(f(x)+f(-x))=\sum b_j\cosh(\lambda_jx)$ has $c(0)=f(0)$ and is bounded on
   $[a,1]$ by the maximum on both sides. So the two-sided problem for exponential sums is the one-sided problem for sums of $\cosh$.
2. **Lattice values are Chebyshev polynomials** (survives, key step). $\cosh(k\lambda\tau)=T_k(\cosh\lambda\tau)$. A polynomial
   $R=\sum_k\hat R_kT_k$ that vanishes at the points $\eta_j=\cosh(\lambda_j\tau)$, has $\hat R_0=1$ and no coefficients in a gap
   $1\le k<M$ gives $c(0)=-\sum_{k\ge M}\hat R_kc(k\tau)$. So the problem becomes: $n$ prescribed zeros and a gap of length $M\asymp na$
   in the Chebyshev spectrum, with small coefficients.
3. **First construction** $R=\Pi^2S$, $\Pi=\prod(y-\eta_j)$, $S$ of degree $<M$ (survives only with a loss). Remez for $\Pi$ and Turán for
   $S$ give the exponent $Cna\log(e/a)$; when all $\eta_j$ coalesce, this construction really loses the logarithm.
4. **Better multiplier** (survives, gives the full result). Replace $\Pi$ by the projection $\Phi$ of the constant $1$ onto the
   polynomials of degree $<4n$ that vanish at the $\eta_j$. The space of sequences spanned by $k\mapsto z^k$ is shift-invariant, so the
   averaging argument of Borwein and Erdélyi (Nikolskii inequality at the centre of an interval) shows that $\Phi$ has mean $\ge\frac12$.
   So $|\Phi|\ge\frac14$ on one eighth of the circle, and Turán's lemma on that set costs only $C^M=e^{O(na)}$.
5. **Attempts in the opposite direction.** Counterexamples with exponent $n\sqrt a$ would need the point $0$ to look like an endpoint of
   the curve $x\mapsto(e^{\lambda_jx})_j$. Symmetry folds the curve, and a fold is quadratic, which turns the gap $a$ into $a^2$ and the
   endpoint law $\sqrt{a^2}$ into $a$. Arithmetic progressions with step $2\pi/(1+a)$ give $e^{\pi(n-1)a(1+o(1))}$, polynomials give
   $e^{(n-1)a(1+o(1))}$. A linear-programming search over frequencies (`code_A/lp_extremal.py`) found no superlinear growth.
6. **General measurable exceptional sets** (partly). The lattice can avoid holes (Theorem 2), which gives the measurable version when the
   set stays away from the ends of the window (Corollary 3). Sets that reach the ends are not covered: the multiplier $|\Phi|^2$ has
   spectral width $8n$, and the top $8n$ lattice points must be free of holes.

## Other problems of the list, briefly

* N134 (general heads): translations need a gcd structure; approximate translations need simultaneous approximation of $n$ numbers to
  precision $e^{-cn}$, which is impossible for generic lacunary heads; no new idea survived a first test.
* N161: exactness of zero sets is not stable under the lift to $\mathbb T^{\mathbb N}$; no progress.
* N125, N131: only reductions, no new step.
