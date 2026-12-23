Curated by Paata Ivanisvili

# Corrections for `paper_addition_B.diff` (new Section 7.1 of `paper/lattice-lebesgue-general`)

22 December 2026, 11:00 PT. For the author of the paper draft. Audited diff: md5 `a9654d969833b17eb75b2313d6ff3db8`; it applies to `main.tex`, md5 `63446a9d789bf26a578b7b6128eb3eff`.

**State of the source.** `constructor_B.md` (md5 `a3f5df876c4e772825d642c6ba7633c4`) has now both checks: hostile audit VALID WITH FIXES (`audit_hostile_B.md`, md5 `58730c66d7e90e5eeadd57e367ea9388`; the fixes concern wording and credit), blind reconstruction of level 1 VALID (`blind_reconstruction_B.md`, md5 `35c692008ec4dfe097197c7bc2e2f649`, own proofs, no correction necessary). So Section 7.1 may be used with the corrections below. Theorem "transfer" and items (1) and (3) of the corollary need no change. The second sentence of item (2) uses Theorems 1.4(3), 5.2(2) and Corollary 5.3(2) of the paper. Both paper audits found their proofs complete and correct, and part 2 of the target has now both checks, too (`audit_hostile_A2.md`, `blind_reconstruction_A2.md`: all statements VALID; state 12:27 PT). The blind reconstruction proves Theorem 1.4(2) with every constant $c<\frac12C_0^2\gamma$ in place of $\frac18C_0^2\gamma$.

**How to apply.** First `fixes.diff` of the paper audits, then `paper_addition_B.diff` (the abstract has to be merged by hand, as paper audit 2 says), then B1–B5. Every old text occurs exactly once in the patched file. Tested on draft 1 with the diff: three runs, 22 pages, no warnings, no overfull boxes.

## B1 (MINOR, credit): Section 1.4, new paragraph "If the upper Minkowski dimension …"

The companion paper has more than domains: no condition on the boundary, but a condition on one projection. Neither result contains the other. Example that only the new result covers: disjoint discs inside the unit disc with rapidly decreasing radii, sum of the diameters less than 2, which accumulate exactly at the unit circle (F2 of the audit).

Old:

```latex
For sets with interior points a growth faster than $\ln N$ was known for domains \cite[Theorem~1.8]{I}, and for general sets under the assumption that an inverse theorem of an unrefereed preprint is correct \cite[Section~1.4]{I}.
```

New:

```latex
A growth faster than $\ln N$ was known, without a condition on the boundary, for bounded domains and, more generally, for bounded sets $W$ with interior points for which the closure of $\{\xi\cdot x:x\in W\}$ exceeds $\{\xi\cdot x:x\in\interior W\}$ only by a null set for one primitive $\xi\in\Z^2$ \cite[Theorem~1.8]{I}. Neither that theorem nor Corollary~\ref{c:transfer}(1) contains the other. For all bounded sets with interior points the growth follows if an inverse theorem of an unrefereed preprint is correct \cite[Section~1.4]{I}.
```

## B2 (MINOR): Corollary "c:transfer", item (2)

The text does not say which set satisfies the hypothesis. It may be any linear image of W; this is what makes the directions of the corner free.

Old:

```latex
In particular this is true if the hypothesis of Theorem~{\rm\ref{t:typical}(3)}, Theorem~{\rm\ref{t:direction}(2)} or Corollary~{\rm\ref{c:cones}(2)} holds.
```

New:

```latex
In particular this is true if one linear image $TW$ satisfies the hypothesis of Theorem~{\rm\ref{t:typical}(3)}, Theorem~{\rm\ref{t:direction}(2)} or Corollary~{\rm\ref{c:cones}(2)}. So the sides of the corner in Theorem~{\rm\ref{t:typical}(3)} may have any two directions.
```

## B3 (REQUIRED (F6)): Corollary "c:transfer", item (4), statement

"Open and connected" is not needed (both checks found this independently), and a condition in measure is enough.

Old:

```latex
\item Let $W$ be open and connected, $\nu\in S^1$ and $u_-=\inf_{x\in W}\nu\cdot x$, and suppose that there are $c,A>0$ such that for all small $t>0$ the set $W\cap\{x:\nu\cdot x=u_-+t\}$ contains a segment of length $ct^A$. Then $W$ satisfies \eqref{e:N}.
```

New:

```latex
\item Let $\nu\in S^1$ and $u_-=\inf_{x\in W}\nu\cdot x$, and for $t>0$ let $s_\nu(t)$ be the supremum of the lengths of the segments $I\subset\{x:\nu\cdot x=u_-+t\}$ with $\abs{I\setminus W}=0$. Suppose that there are $h,C,\gamma'>0$ with $\abs{\{t\in(0,h):s_\nu(t)<\delta\}}\le C\delta^{\gamma'}$ for $0<\delta\le1$. Then $W$ satisfies \eqref{e:N}. For example, it is enough that $s_\nu(t)\ge ct^A$ for all small $t>0$, with some $c,A>0$.
```

## B4 (REQUIRED together with B3): proof of the corollary, item (4), up to the end of the proof

Proof of the new item (4). It is shorter: no lower semicontinuity and no middle part.

Old:

```latex
For (4) let $T$ be a rotation that maps $\nu$ to $(1,0)$. By (2) it is enough … (from here to the end of the proof, including the displayed formula and "for large $N$ and all $b$.")
```

New:

```latex
For (4) let $T$ be a rotation that maps $\nu$ to $(1,0)$. By (2) it is enough to show that typical translates of $V=TW$ satisfy a bound $c'\ln^2N$ with $c'>0$. We may assume that $\gamma'\le1$. Let $R=\Z^2\cap(NV+b)$. The numbers $u(k_1)=\frac{k_1-b_1}N$, $k_1\in\Z$, that belong to $(u_-,u_-+h)$ are $J_0\ge hN-1$ in number, and for almost every $b$ their columns precede all other nonempty columns of $R$. By hypothesis and \eqref{e:unfold} the expected number of those $k_1$ among them for which $\varrho(u(k_1))<N^{-1/2}$, with $\varrho$ as in Section~\ref{s:typicalintro} for the set $V$, is at most $CN^{1-\gamma'/2}$. So with probability $1-o(1)$ there are at most $N^{1-\gamma'/4}$ of them. For almost every $b$ the other columns have at least $\frac12N^{1/2}$ points, if $N$ is large. The place of such a column among the nonempty columns is at most its place among the $J_0$ columns. So by Lemma~\ref{l:fibres}(1), with probability $1-o(1)$,
\[
\norm R\ge C_0^2\,\ln\bigl(\tfrac12N^{1/2}\bigr)\sum_{N^{1-\gamma'/4}+1<j\le hN-1}\frac1j\ge c'\ln^2N .
\]
If $s_\nu(t)\ge ct^A$ for $0<t<h$, then $s_\nu(t)<\delta$ implies $t<(\delta/c)^{1/A}$, and the hypothesis holds with $\gamma'=\frac1A$.
```

## B5 (REQUIRED (F1, F6)): last paragraph of the new Section 7.1

The old last sentence is false: a set may touch a supporting line with thin sections only at some small distances and long sections at others (a chain of discs joined by thin necks). For a multiple of a lattice vector the example in (4) is known from version 3 of the companion paper; the credit is missing. Paper audit 2 (Section 6) corrects the same sentence; its version is also right, but refers to the old item (4).

Old:

```latex
For domains $W$ the first statement holds without a condition on the boundary \cite[Theorem~1.8]{I}. By (4), if \eqref{e:N} fails for a bounded domain $W$ with a regular boundary, then in every direction $\nu\in S^1$ the domain touches its supporting line only with tips that are thinner than every power of the distance from this line.
```

New:

```latex
For domains $W$ the first statement holds without a condition on the boundary \cite[Theorem~1.8]{I}. If $\nu$ is a multiple of a vector in $\Z^2$, then the example in (4) is contained in version~3 of \cite{I} (see \cite[Section~1.6]{I}), for all bounded sets $W$ and without a condition on the boundary. By (4), if \eqref{e:N} fails for a bounded set $W$ of positive area with a regular boundary, then for every $\nu\in S^1$ and all $h,\gamma'>0$ the measure of $\{t\in(0,h):s_\nu(t)<\delta\}$ is not $O(\delta^{\gamma'})$ as $\delta\to0$. In particular, for every $\nu\in S^1$ and every $A>0$ there are arbitrarily small $t>0$ with $s_\nu(t)<t^A$. For other small $t$ the sections may be long.
```

## Optional

1. **Theorem "transfer".** With λ = N^κ and an integer matrix A nearest to (N/λ)T^{-1} the word "nondecreasing" can be omitted, and H is not needed. For given b and b″ ∈ [0,1)² choose x₀ ∈ ℤ² with v = x₀+Ab″−b ∈ [0,1)²; then (x₀+Am−b)/N = (T^{-1}+E)y+v/N with y = (m−b″)/λ. The new text of the sheet N223 has this version of the proof.
2. **Item (3), slower decay.** If the measure is only at most C exp(−c(ln 1/δ)^a) with 0 < a < 1, then the norms are at least c′(ln N)^{1+a}. Both checks have this. One sentence is enough.
3. **`STATUS.md`,** section "Possible addition": the source is now checked twice (see above).

## Not to be used before a second reading

`audit_hostile_B.md`, Section 5.2 (Theorem E): for sets W with a boundary of upper Minkowski dimension less than n the inequality (N) is equivalent to ∫_{[−N,N]ⁿ}|1̂_W| ≥ c lnⁿN for all large N. This would complete Section 1.5 of the paper: the continuous analogue is false in general, but for sets with a regular boundary it is equivalent to the conjecture. Section 5.3 (Theorem L): item (4) at every locally exposed point of W or of its complement. Both have one reader so far.
