Curated by Paata Ivanisvili

# REVISIONS: paper/sqg-gradient-growth-2

## Version 1.1 (30 December 2026, 03:11 PT)
Merge of two independent paper audits of version 1 (`main.tex` md5 cd4db5ad44f9a8dcdf571e31d04621f8): `AUDIT_paper_1.md` (A1) and `AUDIT_paper_2.md` (A2), both ACCEPT WITH FIXES. The merger is the author of A1. No theorem, lemma, constant or number of a formula changes. 14 places; the line numbers are those of version 1.

**M1.** Section 1.2, Chen and Zhang, line 62 (A2 issue 1 (major), A1 issue 2). The sentence mixed two theorems: the travelling dipole with the energy–Casimir argument gives Theorem 1.1 (finite energy, almost exponential growth); double exponential growth is Theorem 1.2 (Bahouri–Chemin cross, vorticity not integrable). Text of A2, with the numbers of the theorems and the exact form of the coercivity ((3.10) of that paper: two constraints) from A1.

Old:
```latex
Recently Chen and Zhang \cite{CZ} proved double exponential growth of the vorticity gradient for the Euler equation on $\R^2$, at the hyperbolic point behind a travelling dipole, with an energy--Casimir argument in which the second variation is coercive. In our problem it is not.
```
New:
```latex
Recently Chen and Zhang \cite{CZ} constructed two smooth solutions of the Euler equation on $\R^2$ whose vorticity gradients grow fast for all large times. The first one \cite[Theorem~1.1]{CZ} has finite energy, and its vorticity gradient grows faster than $e^{ct^\beta}$ for all $c>0$ and $\beta<1$; it uses the hyperbolic point behind a travelling dipole, which is controlled by an energy--Casimir argument with a second variation that is coercive at fixed impulse and modulo translations. The second one \cite[Theorem~1.2]{CZ} has a bounded vorticity that is not integrable, and its vorticity gradient grows double exponentially; it uses the hyperbolic point of the Bahouri--Chemin cross. Our stability argument in Section~\ref{s:2} does not use coercivity.
```

**M2.** Section 1.2, [KN] and [HK], line 62 (A2 issue 5, A1 issue 1). [KN] uses a stable shear flow, not a hyperbolic point. Text of A2.

Old:
```latex
see Constantin, Majda and Tabak \cite{CMT}; for the equation without dissipation see also Kiselev and Nazarov \cite{KN} and He and Kiselev \cite{HK}.
```
New:
```latex
see Constantin, Majda and Tabak \cite{CMT}. For the equation without dissipation He and Kiselev \cite{HK} used a hyperbolic point to construct solutions that become singular or have exponentially growing second derivatives, and Kiselev and Nazarov \cite{KN} obtained growth of high Sobolev norms near a stable shear flow.
```

**M3.** Section 1.3, first sentence, line 69 (A2 issue 4). [L1] names two reasons for the exponent 2/3, not three; growth of errors by e^{σt} is not one of them. Checked in [L1], end of Section 1.

Old:
```latex
In \cite{L1} three effects limit the exponent to $\frac23$: the fluid of the front returns to the hyperbolic point, the viscous tail of the front disturbs its surroundings, and errors grow by the factor $e^{\sigma t}$ with the strain $\sigma$.
```
New:
```latex
The construction in \cite{L1} is limited to exponents below $\frac23$ for two reasons (see the end of Section~1 there): fluid from the jumps of the steady state returns to the hyperbolic point, and the dissipation changes the values on both sides of the front, while the argument tolerates only a very small change of these values.
```

**M4.** Section 1.3, line 69 (A2 issue 6, A1 optional 2). Proposition 4.2 holds for t ≤ T₀ = C₀ℓ only.

Old:
```latex
is controlled for all times.
```
New:
```latex
is controlled up to the time $C\ell$.
```

**M5.** Section 1.3, line 69 (A2 issue 10). That the fluid does not return is shown in Section 6.3.

Old:
```latex
does not return in the time $C\ell$ (Section~\ref{s:1}).
```
New:
```latex
does not return in the time $C\ell$ (Sections~\ref{s:1} and~\ref{s:4}).
```

**M6a.** proof of Lemma 3.2, line 130 (A2 issue 3, A1 issue 5). The range A/2 < x₁ < A was missing. The same estimate holds up to x₁ = A (kernel of Λ^{-1} on functions of x₁: (1/π)·log[(T+t)/(T−t)] ≥ (2/π)·t/T, t = tan(πx₁/2D), T = tan(πy₁/2D)). Text of A2, because it covers both lemmas; A1 used the monotonicity in x₁.

Old:
```latex
For $0<x_1\le A/2$, we have
```
New:
```latex
For $0<x_1\le A$ we have
```

**M6b.** proof of Lemma 3.3, line 137 (A2 issue 3, A1 issue 5). The same.

Old:
```latex
for $x_1\le\frac A2$; so there
```
New:
```latex
for $x_1\le A$; so there
```

**M7.** proof of Lemma 3.3, function q, line 137 (A2 issue 2). A function q with the old bound does not exist for large D: with m = log q/(2μ) one has m(R) = R, m′(R) = 1, |m″| ≤ C′μ, so m(R+1) ≤ R is impossible. The bound is used only for convergence. With the new bound: m concave, slope 1 up to R and −1 from R+1/μ on; then q ≤ e⁴·e^{2μ(2R−x₂)}. Derived again by the merger.

Old:
```latex
$q\le e^{2\mu(2R+1-x_2)}$ for $x_2\ge R$
```
New:
```latex
$q\le Ce^{2\mu(2R-x_2)}$ for $x_2\ge R$
```

**M8.** proof of Lemma 5.1, Conclusion, line 287 (A2 issue 8). Where Θ_b is patched, ψ_b ≤ 1 allows a positive, exponentially small Θ_b. On {ψ_b ≤ 7/8} Θ_b ≤ 0, and the cut-offs live on {ψ_b ≤ 13/16}.

Old:
```latex
\le b$ on $\{\psi_b\le1\}$
```
New:
```latex
\le b$ on $\{\psi_b\le\frac78\}$
```

**M9.** Section 6.2, line 296 (A2 issue 7, A1 issue 4). 𝒟_{1/2} is used in Sections 7.3 and 7.4.

Old:
```latex
a number that depends on $K$ and $\eps$). For $1\le\lambda\le2$ let
```
New:
```latex
a number that depends on $K$ and $\eps$). For $\frac12\le\lambda\le2$ let
```

**M10.** References, [CEF2], line 508 (A2 issue 9, A1 issue 3). The paper has appeared.

Old:
```latex
preprint, arXiv:2312.11636 (2023).
```
New:
```latex
J. Funct. Anal. \textbf{289} (2025), no.~9, 111086; arXiv:2312.11636.
```

**O1.** Remark 8.1, line 499 (A2 optional 1). Explanation for periodic functions; the proof in [CV] (Theorem 2.5) was read again by the merger: it uses only ‖f‖_∞.

Old:
```latex
the nonlinear maximum principle of Constantin and Vicol \cite{CV} bounds
```
New:
```latex
the nonlinear maximum principle of Constantin and Vicol \cite{CV} (Corollary~2.6 there; the proof uses only that $\theta(\cdot,t)$ is bounded and smooth on $\R^2$, so it also holds for periodic functions) bounds
```

**O2.** proof of Lemma 6.1, front zone, line 339 (A2 optional 2, A1 optional 1). Reason for the growth rate; proposed by both reports. Text of A2.

Old:
```latex
for $|X_2|\le1$ $X_1$ grows exponentially in $\tau$ at a rate $\ge c$,
```
New:
```latex
for $|X_2|\le1$ $X_1$ grows exponentially in $\tau$ at a rate $\ge c$ (since $X_1|X_2|\le Cs_1$, either $|X_2|\le s_1^{1/2}$ and $-u_{*1}\ge\frac12U_0(X_1)$, or $X_1\le Cs_1^{1/2}$ and $-u_{*1}\ge\frac12\varphi_*'(X_2)X_1$),
```

**O3.** proof of Lemma 7.2, line 446 (A2 optional 3; A1, table, Lemma 7.2). Why C₄ does not depend on C₁; the same reason in both reports.

Old:
```latex
only $B^{(0)}$ and Lemma~\ref{l:flow} matter in \eqref{Bprop}.
```
New:
```latex
only $B^{(0)}$ and the bounds of first order in Lemma~\ref{l:flow} matter in \eqref{Bprop}, and these bounds do not depend on $C_1$.
```

### Where the reports differ
- Chen and Zhang: A2 calls the wrong sentence major, A1 minor. The correction is the same.
- The range A/2 < x₁ < A, [KN], [CEF2]: different texts for the same fix; the text of A2 was taken.
- Issues 2 (function q), 4, 8 and 10 of A2 were not found by A1. The merger checked each of them; all are right.

### Not applied (optional items only; every necessary fix of both reports is applied)
- A1, optional 3: Jeong and Kim as a second source for "G is unbounded". Proposed by one report only; the source is on the sheet.
- A1, optional 5 and 6 (explicit n ≥ 150/ε; issue numbers of the journals): no need.
- A1, optional 4, and A2, optional 5 (letters with several meanings): each use is defined.
- A1, optional 7: one page is still 1.5 pt too high.
- A2, optional 4: ‖∇Θ₀‖_∞ ≤ C log ℓ in Theorem 1.2. It would change the statement of a theorem.

## Version 1 (30 December 2026, 02:07 PT)
First version, 13 pages, md5 cd4db5ad44f9a8dcdf571e31d04621f8 (commit f5d21717e). Deviations from the audited text T: see `STATUS.md`.
