Curated by Paata Ivanisvili

# Second check of Proposition 6.1 (Audit 1, point m13, code_audit1/optional_kappa.diff)

Checked by paper auditor 2, 21 December 2026, 23:26 to 23:30 PT. Objects: optional_kappa.diff, md5 c929b3eb1584df0a2aff67c897810244, on top of
code_audit1/fixes.diff, md5 2502102224ac7736127b22060eca7340, and main.tex, md5 f548eafaf37e4c92fe45e9a8d1295595.

## Verdict: VALID

The statement is correct and the proof is complete. No mathematical error was found. Six small corrections of notation and wording (K1-K6 below)
should go in with it; the only one that adds content is K4 (the failure for all smaller s, which the new text of Section 10 uses).
With this check the proposition has two checks (Audit 1 and this one) and can go into the paper.

The statement was also found independently: code_audit2/addendum_s0.md, Proposition B, was written before I opened Audit 1 and proves the same
for diagonal A, for example A = diag(1;2^-k;-2^-n), by another route (approximate solutions and perturbation of a Toeplitz operator, instead of
A = W Sigma D W^T and the sign function). Both proofs give the same symbol cos(c h(z)) and the same critical number z_0 = tanh(pi^2/(4 artanh m)).

## Line by line

| Step | Checked | Result |
|---|---|---|
| Statement | G(x) = Lx is C^2, G(0) = 0, norm of DG(0) equal to m < 1, so Theorem 3 applies. kappa(beta x) = 0 = kappa(0) for all real beta, so (a) fails; beta x is not in H^1 although kappa(beta x) = 0 is in Ran(A_+^{1/2}), so (b) fails. The first statement of Theorem 3 and Theorems 1, 2, 4 are not affected, and there is no conflict with the range s > s_0. | correct |
| 1 | h maps onto the strip of width 1; the norm of exp(-chJ) is exp(c times \|Im h\|). (W W^T) has the block t_{j-n} in row n, column j, with t_k the Fourier coefficients of Phi Phi^*: recomputed from the sum over i >= max(n,j). Phi^* = exp(c conj(h) J) because J^T = -J, so the symbol is mu(cosh c - i sgn sinh c J) = 1 - i m sgn J with mu = 1/cosh c. L is self-adjoint, its norm is the supremum m of the symbol. A is injective because W^T and Sigma D are. | correct |
| 2 | Ax = WDE_t f (Sigma = 1 on P_0 H), (Ax)' = -mu W E_t f = -mu W W^T x. The condition on f is the K_s condition for the operator mu^{-1} Sigma D. (x(0)-Lx(0))_+ = mu P W f. The argument for x not in H^1 uses Lemma 3.3 with kappa = 0 and the bound of (Sf)' in Lemma 3.2. | correct |
| 3 | The (1,1) entry of Phi is cos(ch). Zeros: h(z) real forces z real, z_k = tanh((2k+1)pi^2/(4c)), all simple; u is even. The norm of R on the weighted space is r, that of the right shift is 1/r, and the product of the two right-inverse factors is checked: (1-z_0^{-2}R^2)(-z_0^2 R_+^2) = 1 - z_0^2 R_+^2. Kernel and Q depend on m and r only. | correct |
| 4, blocks | Off-diagonal blocks of E at most 2K^2 q^{-max(n,j)}, diagonal ones 2K^2 q^{-n-1} because Phi(0) = 1. After the conjugation the exponents are -(1/2-theta)(n-j) for n > j, -(1/2+theta)(j-n) for n < j and -1 on the diagonal; since theta <= 1/4 the row and column sums are at most C q^{-1/4}, C depending on m only (q >= 2). | correct |
| 4, comparison of D and A | Dx = (D(W^T)^{-1}D^{-1}) Sigma W^{-1} Ax recomputed; the triangular operator has norm at most 2K. Löwner-Heinz for D^2 <= (2K^2)^2 A^2 gives the powers, with constant (2K^2)^rho <= 2K^2. The factorization D^theta = \|A\|^theta T with the norm of T at most 2K^2 is the adjoint statement. | correct |
| 4, integral | The resolvent identity is exact. sgn A - sgn Sigma D = 2(P-P_0) because both operators are injective. The principal value may be replaced by the integral because the integrand is absolutely integrable by the next lines. Both square integrals equal pi times the norm squared. psi with finite support makes D^{-theta}psi meaningful, and the bound for such psi gives (6.3). | correct |
| 5 | D^{-theta} W D^theta = Phi(rR). P_0 P W f = u(R)f + R_1 f, and R_1 maps the weighted space into itself with norm at most C K q^{-1/4}. (u(R)+R_1)f = 0 recomputed; f != 0 for large q. The last step needs the unweighted case of (6.3) and is right. Order of the choices: m, then r in (z_0,z_1), then q, then s. | correct |
| Other changes of the diff | The sentence after Theorem 3, "What is new" and the new last paragraph of Section 10 are justified (the latter with K4). | correct |

## Own numerical test (code_audit2/check_prop61.py, output check_prop61.txt; evidence only)

The symbol identity holds to 30 digits, and the blocks of L are 2m/(pi(j-n)) J for odd j-n. For m = 0.99, r = 0.9 and q = 10^2 to 10^6 the two norms in (6.3) are
about 3.2/q, far below q^{-1/4}; the norm of D A^{-1} is 3.7 (bound 28.2). For q = 1000 exactly two singular values of kappa decrease with the number of places, by the
factor 0.436 over 4 places (predicted 0.4368); the kernel of u(R) is two-dimensional for r in (z_0,z_1).

## Corrections (all MINOR)

To be applied after fixes.diff and optional_kappa.diff of Audit 1; each old text then occurs exactly once. The same as code_audit2/kappa_corrections.diff.
Tested: the chain of the three patches applies, three runs of pdflatex without warnings, 17 pages.

- **K1.** alpha is the norm of A throughout the paper (Section 3.1) and cannot be the exponent in Step 4.
- **K2.** The letter vartheta is the angle in Step 1 and an exponent in Step 4.
- **K3.** v is a function in Step 3 and a vector in Step 5.
- **K4.** The same x shows the failure for every smaller s > 1/2. This is what "not possible for s close to 1/2" in Section 10 needs.
- **K5.** "Both do not depend" is ambiguous.
- **K6.** Convention for the symbol of a block Toeplitz operator.

**K1**

old:

```latex
and $|D^\alpha x|\le2K^2\bigl||A|^\alpha x\bigr|$ for $0\le\alpha\le1$ by the L\"owner--Heinz inequality.
```

new:

```latex
and $|D^\rho x|\le2K^2\bigl||A|^\rho x\bigr|$ for $0\le\rho\le1$ by the L\"owner--Heinz inequality.
```

**K2a**

old:

```latex
Since $\operatorname{Im}h(e^{i\vartheta})=\frac12\operatorname{sgn}\vartheta$ for $0<|\vartheta|<\pi$,
```

new:

```latex
Since $\operatorname{Im}h(e^{i\lambda})=\frac12\operatorname{sgn}\lambda$ for $0<|\lambda|<\pi$,
```

**K2b**

old:

```latex
\mu\,\Phi\Phi^*(e^{i\vartheta})=\mu\,e^{-2ic\operatorname{Im}h(e^{i\vartheta})J}=\mu\bigl(\cosh c-i\operatorname{sgn}(\vartheta)\sinh c\,J\bigr)=1-im\operatorname{sgn}(\vartheta)J .
```

new:

```latex
\mu\,\Phi\Phi^*(e^{i\lambda})=\mu\,e^{-2ic\operatorname{Im}h(e^{i\lambda})J}=\mu\bigl(\cosh c-i\operatorname{sgn}(\lambda)\sinh c\,J\bigr)=1-im\operatorname{sgn}(\lambda)J .
```

**K3**

old:

```latex
So $v=PWf$ satisfies $v=(P-P_0)v$. As $\|P-P_0\|<1$ for large $q$ by \eqref{eq:PP}, $v=0$.
```

new:

```latex
So $y=PWf$ satisfies $y=Py-P_0y=(P-P_0)y$. As $\|P-P_0\|<1$ for large $q$ by \eqref{eq:PP}, $y=0$.
```

**K4a**

old:

```latex
So for $\cG(x)=Lx$ and this $s$ the statements \textup{(a)} and \textup{(b)} of Theorem~\ref{thm:mfd} are false for every $\eta>0$.
```

new:

```latex
So for $\cG(x)=Lx$ the statements \textup{(a)} and \textup{(b)} of Theorem~\ref{thm:mfd} are false for this $s$ and for every smaller $s>\frac12$, whatever $\eta>0$ is.
```

**K4b**

old:

```latex
because otherwise $x=\cS Lx$ and $\|x'\|\le\|(Lx)'\|\le m\|x'\|$ by Lemmas~\ref{lem:equiv} and~\ref{lem:S}, and $x=0$.
```

new:

```latex
because otherwise $x=\cS Lx$ and $\|x'\|\le\|(Lx)'\|\le m\|x'\|$ by Lemmas~\ref{lem:equiv} and~\ref{lem:S}, and $x=0$. The multiples $\beta x$, $\beta\in\R$, are solutions with $\kappa(\beta x)=0$, and they belong to $H^{s'}(0,\infty)$ for $\frac12<s'\le s$. This gives the last assertion.
```

**K5**

old:

```latex
Both do not depend on $q$.
```

new:

```latex
Neither the kernel nor $Q$ depends on $q$.
```

**K6**

old:

```latex
The operator $WW^{\mathsf T}$ is the block Toeplitz operator with the symbol $\Phi\Phi^*$ on the unit circle.
```

new:

```latex
The operator $WW^{\mathsf T}$ is the block Toeplitz operator with the symbol $\Phi\Phi^*$ on the unit circle; its block in row $n$ and column $j$ is the Fourier coefficient of $\Phi\Phi^*$ with the index $j-n$.
```

## For the writer, when both audits are merged

- Proposition 6.1 can be added with K1-K6. The sheet's open item (3) is then answered: s_0 = 1/2 is in general not allowed if DG(0) != 0.
- Not covered by this check: Proposition A of code_audit2/addendum_s0.md (s_0 = 1/2 is allowed if the negative spectrum of A does not accumulate at 0). It has one check only, by its finder. Without it the text of Section 10 in
  optional_kappa.diff is right as it stands.
