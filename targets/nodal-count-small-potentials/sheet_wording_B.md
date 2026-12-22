Curated by Paata Ivanisvili

# Prepared wording (B) for the N092 sheet and the index

**Not in use.** This text may replace wording (A) only after Theorem B (`blind_statements_B.md`; proof: `audit_hostile_A.md`, Section 6) has passed both of its checks. Prepared on 21 December 2026, 22:47 PT. Status word and disk do not change (UNCLEAR, partial).

Each block below replaces the passage of `problems/N092-*/problem.tex` that begins and ends with the words given under "from" and "to" (both included). If a check changes the statement, change the block first. Block B7 is to be used only if the addition on uniformity in t is also VALID; it is inserted after the paragraph of block B3.

## B1: head, line "Our progress"
from: `\textbf{Our progress:} verified (passed hostile audit` — to: `See the section \emph{Our progress}.`
```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- partial: reading (ii) has a negative answer for open
cones of small smooth potentials, in a strong form: for every $\delta>0$ there is such a cone for which all but a $\delta$-portion of the
eigenfunctions $\varphi_j$ have at most $\delta\lambda_j$ nodal components. Perturbations of the metric are open. The version ``at least some
portion of them'' of 2020 is decided only in part: for these potentials at most a $\delta$-portion can have the count of random spherical
harmonics. Earlier: reading (i) for windows of growing width, and for the eigenvalue
clusters of $-\Delta+V$ on the round sphere, with an exponential lower tail. See the section \emph{Our progress}.
```

## B2: remark after the precise restatement
from: `For small potentials it is false for an open set of $V$` — to: `for metrics it is open.`
```latex
For small potentials it is false for an open set of $V$, even for most of the eigenfunctions, so it does not hold for generic small $V$ (see
\emph{Our progress}); for metrics it is open.
```

## B3: theorem, corollary and the paragraph after them
from: `\begin{theorem*}` — to: `eigenfunctions themselves form a special basis.`
```latex
\begin{theorem*}
For every $\delta\in(0,1)$ there are a real polynomial $V_0$, restricted to $\mathbb S^2$, and a $C^2$-neighbourhood $\mathcal U$ of $V_0$ in
$C^\infty(\mathbb S^2;\R)$ with the following property. For all $V\in\mathcal U$ and $t>0$ there is $n_0(V,t)$ such that for $n\ge n_0(V,t)$ at
least $(1-\delta)(2n+1)$ of the $2n+1$ eigenvalues of $-\Delta+tV$ in the $n$-th cluster (with multiplicity) are such that every real
eigenfunction $\varphi\not\equiv0$ of this eigenvalue has at most $\delta n^2$ nodal domains.
\end{theorem*}
\begin{corollary*}
For every $\delta\in(0,1)$ there is a non-empty set $\mathcal V_\delta\subset C^\infty(\mathbb S^2;\R)$, open in the $C^2$-topology, with
$t\mathcal V_\delta\subset\mathcal V_\delta$ for all $t>0$, such that for every $V\in\mathcal V_\delta$ and every orthonormal basis
$(\varphi_j)$ of real eigenfunctions of $-\Delta+V$, ordered by the eigenvalues $\lambda_1\le\lambda_2\le\dots$,
\[
\liminf_{J\to\infty}\ \frac1J\,\#\bigl\{j\le J:\ N(\varphi_j)\le\delta\lambda_j\bigr\}\ge1-\delta .
\]
\end{corollary*}
\noindent So for these potentials a randomly chosen eigenfunction has, with probability at least $1-\delta-o(1)$, at most $\delta\lambda$ nodal
components. If $\delta<a$, then $N(\varphi_j)=(a+o(1))\lambda_j$ fails along every subsequence of density one, and at most a $\delta$-portion of
the eigenfunctions can have about $a\lambda_j$ nodal components. Since $t\mathcal V_\delta\subset\mathcal V_\delta$, the set $\mathcal V_\delta$
contains potentials that are arbitrarily small with all derivatives. So reading (ii) has a negative answer for open cones of small smooth
potentials; it cannot hold for generic small $V$, and for a random smooth $V$ whose law gives positive probability to every non-empty open set
it fails with positive probability. As $V_0$ one can take the polynomial $(x_1^2-x_3^2)\sum_{k<p}c_kx_2^{2k}$ whose mean over the great circle
orthogonal to $\omega$ is $(\omega_1^2-\omega_3^2)(1+\omega_2^2+\dots+\omega_2^{2p-2})$, with $p$ large (for $p=2$ it is
$\frac83(x_3^4-x_1^4)$). For the simpler potentials $V_\varepsilon=d_1x_1^2+d_2x_2^2+d_3x_3^2+\varepsilon x_1^4$, $d_1<d_2<d_3$,
$0<|\varepsilon|<\varepsilon_0(d,\delta)$, and all potentials $C^2$-close to them the same holds with some proportion $c>0$ in place of
$1-\delta$. Reading (i) is not affected: a Gaussian combination of the eigenfunctions of a cluster has $(a+o(1))\lambda$ nodal components for
every smooth $V$ (item (2) below), but the eigenfunctions themselves form a special basis.
```

## B4: proof in brief, second half
from: `For $V=V_\varepsilon$ and $\mu$ slightly above the saddle value` — to: `different at almost every point.`
```latex
It remains to find $V$ for which this describes all $x$ outside a set of small area, for all $\mu$ outside a set of small measure. If
$\bar V$ were $\cos2\phi$, $\phi$ the longitude about the $x_2$-axis, then for every $x$ with $x_2\ne0$ the longitude would map $C_x$
diffeomorphically onto a circle; so for every $\mu\in(-1,1)$ there are exactly four intersection points, and the two values of
$|\partial_\tau\bar V|$ differ by $4(1-\mu^2)|x_1x_3|/|x_2|$. Thus the amplitudes are different for almost every $x$. The function
$\cos2\phi$ is not smooth at the two poles of the $x_2$-axis, and $(1-\omega_2^{2p})\cos2\phi$ with large $p$ is a polynomial substitute that
changes only a small set of $x$ and $\mu$. For a quadratic form $V$ the two amplitudes are equal at every point, by symmetry (the operator is
separable and the nodal lines form a grid), so terms of higher degree are necessary.
```

## B5: end of the proof in brief
from: `The proportion of the eigenvalues with such $\mu$ has a positive limit` — to: `compactness argument.`
```latex
The proportion of the eigenvalues with such $\mu$ tends to the relative area of the corresponding set of $\omega$ by Weinstein's theorem
\cite{Wei77}. All conditions depend only on $\bar V$ and its first derivatives, are stable, and are not changed by $V\mapsto tV$. The corollary
follows because $N(\varphi)\le D(\varphi)-1$ for every real eigenfunction that has a zero (Euler's formula). Two independent proofs were found:
one with the averaged equation to all orders in $1/n$, one with errors $O(1/n)$ and a compactness argument.
```

## B6: what remains open, second item
from: `\item The version of 2020, ``at least some portion of them''` — to: `This is not decided for any $V\in\mathcal V$.`
```latex
\item The version of 2020, ``at least some portion of them'': for $V\in\mathcal V_\delta$, $\delta<a$, at most a $\delta$-portion of the
eigenfunctions can have about $a\lambda_j$ nodal components. Whether for a given $V$ such a small portion exists is not decided; we also do not
know one potential with $N(\varphi_j)=o(\lambda_j)$ along a subsequence of density one.
```
Then, in the third item, replace `Potentials outside $\mathcal V$;` by `Potentials outside these cones;`.

## B7 (only if the addition is VALID): uniformity
```latex
In the theorem the number $n_0(V,t)$ can be chosen independent of $t\in(0,1]$; so for a fixed $V$ the effect does not move to higher energies
when the potential $tV$ tends to $0$.
```

## Index (`our_status`), first part up to "Earlier results"
```text
verified (passed hostile audit and blind reconstruction) — partial: reading (ii) (individual eigenfunctions) has a negative answer for open cones of small smooth potentials, in a strong form; perturbations of the metric are open. Theorem: for every δ in (0, 1) there is a non-empty C²-open set of smooth potentials on the round sphere, invariant under multiplication by t > 0 (so it contains arbitrarily small potentials), such that for each of its elements V and all n ≥ n₀(V) at least (1 − δ)(2n + 1) of the 2n + 1 eigenvalues of −Δ + V near n(n + 1) are such that every real eigenfunction has at most δn² nodal domains. So a randomly chosen eigenfunction has, with probability at least 1 − δ − o(1), at most δλ nodal components. For δ < a, the Nazarov–Sodin constant of random spherical harmonics, N(φ_j) = (a + o(1))λ_j fails along every subsequence of density one, and at most a δ-portion of the eigenfunctions can have about aλ_j nodal components (so the version “at least some portion of them” of 2020 is decided only in part). The potentials are explicit polynomials and their neighbourhoods; for d₁x₁² + d₂x₂² + d₃x₃² + εx₁⁴ with small ε ≠ 0 the same holds with some positive proportion.
```
`short_title`: `Nodal components on a perturbed sphere — for open cones of small potentials all but a δ-portion of the eigenfunctions violate the random-wave count; for random combinations the count holds`
