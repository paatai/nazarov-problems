Curated by Paata Ivanisvili

# REVISIONS: `paper/a1-weak-type-definability`

## Version 1.0, 30 December 2026, 20:24 PT: merge of the two paper audits

Base: the frozen version 2 of the text (30 December 2026, 17:00 PT), `main.tex` md5 `ef1f6640e0644cd26a3ef2bc3f678135`. New: md5 `9ab126a66ca3d0fe39c4f5cf505fca86`. 20 changes of the text; each old text occurred exactly once. The auditors had read the copy of 16:25 PT (md5 `4a938b22511df498bfd294b378610353`); it differs from the base only in one sentence of Section 6.7, "Result" (the smallest slack is given for F too), and this sentence is changed here (change 16). All numbers of theorems, lemmas and equations are unchanged.

### 1. Section 1.2, after Theorem 1.3 (Audit 2, issue 2)

The last digits are not certified, and $\log_2\frac54$ is not the place of the maximum.

Old:
```latex
Numerically $1.26891\le P\le1.26922$, and the graph of $P$ is close to that of a sinusoid.
```
New:
```latex
Numerically $P$ takes its values between about $1.2689$ and $1.2693$, and the graph of $P$ is close to that of a sinusoid.
```

### 2. Section 1.5 (Audit 1, issue 6; Audit 2, issue 1)

Credits: only [IV17] follows [LNO]; [NRVV15] and [NRVV18] are older and have smaller powers of the logarithm.

Old:
```latex
is due to Lerner, Ombrosi and P\'erez \cite{LOP}, and Os\k{e}kowski \cite{Os17} found explicit special functions for it. Lower bounds are in \cite{NRVV15,NRVV18,IV17,Os21}, following ideas of \cite{LNO} for the Hilbert transform.
```
New:
```latex
is due to Lerner, Ombrosi and P\'erez \cite{LOP}; Os\k{e}kowski \cite{Os17} proved it with explicit special functions. The first lower bounds, of order $Q(\log Q)^p$ with $p\le\frac13$, are in \cite{NRVV15,NRVV18}. The order $Q\log Q$ is in \cite{IV17}, following the ideas of \cite{LNO} for the Hilbert transform, and in \cite{Os21}, with an explicit construction.
```

### 3. Section 2.1, definition of a jump (Audit 2, optional 1)

The trivial jump is used in (5.11), in the proof of Lemma 6.6 and in Step 5 of Appendix A.

Old:
```latex
if the three points are on one horizontal or vertical line. $C$, $C_1,\dots$ denote
```
New:
```latex
if the three points are on one horizontal or vertical line (the case $z_+=z_-=z$ is allowed). $C$, $C_1,\dots$ denote
```

### 4. Remark 4.4 (1) (Audit 2, issue 2)

The last digits are not certified.

Old:
```latex
The computed values without error bounds are $1.26922$ and $1.26891$.
```
New:
```latex
The computed values without error bounds are about $1.2692$ and $1.2689$.
```

### 5. Section 5.1, the criterion (Audit 2, optional 2)

The hypotheses on $g$ itself are stated.

Old:
```latex
By (Y4) one has to find biconcave functions $g_p\ge g$, $0\le p\le1$,
```
New:
```latex
By (Y4) one has to find a biconcave function $g$ with \eqref{eq:bdry} and $g(t,t)\ge0$, and biconcave functions $g_p\ge g$, $0\le p\le1$,
```

### 6. Lemma 5.11, last sentence (Audit 1, issue 1; Audit 2, issue 3)

The term $\frac{\kappa^2}4k(u)^2$ has no factor $u$ for a general $k$. The only use, (5.34), is not affected.

Old:
```latex
If $p=0$, the error term is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.
```
New:
```latex
If $p=0$ and $|k(u)|\le\ell^CA(u)$, the error term at $u$ is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.
```

### 7. Proof of Lemma 5.11 (Audit 1, issue 1; Audit 2, issue 3)

The same.

Old:
```latex
for $p=0$ they contain a factor $u$, except for squares of $O(\delta^2)$.
```
New:
```latex
for $p=0$ and $|k(u)|\le\ell^CA(u)$ they contain a factor $u$, except for squares of $O(\delta^2)$.
```

### 8. Proof of Lemma 5.16, before (5.34) (Audit 1, issue 1; Audit 2, issue 3)

The new hypothesis is true here.

Old:
```latex
Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$.
```
New:
```latex
Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$, and $|k^\natural|\le\ell^CA$ there.
```

### 9. Lemma 6.7, hypotheses (Audit 1, issue 4)

At the ends of the steps the program raises $G$; so small jumps have to be allowed.

Old:
```latex
and let $G_i(t)$, $0\le i\le n$, be absolutely continuous on $[\tau,1]$ with $G_i(1)\ge0$.
```
New:
```latex
and let $G_i(t)$, $0\le i\le n$, be functions on $[\tau,1]$ with $G_i(1)\ge0$ that are absolutely continuous except for finitely many jumps with $G_i(t-)\ge G_i(t+)$.
```

### 10. Lemma 6.7, last sentence (Audit 1, issue 4)

$G_\rho$ is constant for $\rho\ge\rho_n$; so the convex function has to be nonincreasing.

Old:
```latex
If $G_\rho(t)$ is only within $\eps_0$ of a convex function of $\rho$, the same is true if
```
New:
```latex
If $G_\rho(t)$ is only within $\eps_0$ of a convex and nonincreasing function of $\rho$, the same is true if
```

### 11. Proof of Lemma 6.7 (Audit 1, issue 4)

The same two points.

Old:
```latex
and Lemma~\ref{lem:LP}(a) gives the claim. If $\hat G\le G\le\hat G+\eps_0$ with $\hat G$ convex in $\rho$, then
```
New:
```latex
and Lemma~\ref{lem:LP}(a) gives the claim; the jumps do no harm, because they increase $G_\rho$ when $t$ decreases. If $\hat G\le G\le\hat G+\eps_0$ with $\hat G$ convex and nonincreasing in $\rho$, then
```

### 12. Section 6.7, the numbers F(1,y) (Audit 1, optional 1)

The number that the program uses.

Old:
```latex
$\beta_1$ is the smallest number for which $F(1,y)$ is not smaller than \eqref{eq:mix}.
```
New:
```latex
$\beta_1$ is $1+10^{-15}$ times the smallest number for which $F(1,y)$ is not smaller than \eqref{eq:mix}.
```

### 13. Section 6.7, Contact (Audit 1, issue 2; Audit 2, issue 4(a); the condition of Lemma 6.3(b) and the bracket: found in the merge)

There was no margin at $t_*$ and at the eight points (violations up to $8.7\cdot10^{-18}$), and because of rounding $W$ could be smaller than $\Phi$ by about $10^{-18}p_1$. Now $W$ is raised at these nodes, and the check is made with $113$ bits. The sentence in brackets on $m_i\equiv0$ says what the program has always checked.

Old:
```latex
The program checks that $W$ satisfies \eqref{eq:latconc} at the nodes with $xy\ge\frac1{30}p_1$, with a margin for the rounding errors in $f$, and that $W$ is larger than the computed level function for $\lambda p_1$ in the cells with $\frac1{30}p_1\le xy\le\frac1{10}p_1$. (On the axes the two functions are equal.)
```
New:
```latex
Because of the rounding errors in $f$, some of the numbers $W(x,y)$, $(x,y)\notin\mathcal C$, are first replaced by slightly larger ones: where the condition of Lemma~\ref{lem:lat}(b) requires it, and, if $y_j$ is $t_*$ or one of the eight points, at $(x,y_j)$ and $(y_j,x)$, until \eqref{eq:latconc} is true. (If $(x,y_j)\in\mathcal C$, then $(x,y_{j-1})$ and $(x,y_{j+1})$ belong to $\mathcal C$ too, and (i) below applies.) All changes together are smaller than $8\cdot10^{-18}p_1$, and none is made in $[0,s]^2$. Then the program checks with $113$ bits that $W$ satisfies \eqref{eq:latconc} at the nodes with $xy\ge\frac1{30}p_1$, with a margin if $y_j\in X$. (If $m_i\equiv0$, then the slope of $(1-\lambda)L_{V_i}+\lambda m_i$ changes by $1-\lambda$ at $V_i$, and the last term in \eqref{eq:latconc} for $W$ is $(1-\lambda)\omega_{ik}$.) It also checks that $W$ is larger than the computed level function for $\lambda p_1$ in the cells with $\frac1{30}p_1\le xy\le\frac1{10}p_1$. (On the axes the two functions are equal.)
```

### 14. Section 6.7, Contact, the numbers \lambda (Audit 2, issue 4(b))

For the pairs with $\lambda$ closer to $1$ the condition is now checked with this $\lambda$.

Old:
```latex
This gives (D), with $\lambda=(1+10^{-5})^{-1}$ or closer to $1$.
```
New:
```latex
This gives (D), with $\lambda=(1+10^{-5})^{-1}$. For a few pairs with $y_{i+1}y_J$ close to a level $p_1$ we take $\lambda=y_{i+1}y_J/p_1\le1-1.6\cdot10^{-6}$, and everything is checked with this $\lambda$.
```

### 15. Section 6.7, Result (Audit 1, issue 3)

The right measure of the errors.

Old:
```latex
The error of one evaluation of \eqref{eq:pair} is smaller than $10^{-17}p$.
```
New:
```latex
In one evaluation of \eqref{eq:pair} the errors of $g$, $g'$ and $\mu$ are smaller than $10^{-17}p$.
```

### 16. Section 6.7, Result (Audit 1, issue 3)

What the program tests now.

Old:
```latex
Apart from the identities, all conditions hold for $\Phi$ and for $F$, and the smallest slack is $3.4\cdot10^{-15}p$.
```
New:
```latex
Apart from the identities, all conditions hold for $\Phi$ and for $F$; the smallest slack is $3.4\cdot10^{-15}p$. They remain true if $2\cdot10^{-17}p$ is subtracted from $g$ and $g'$ and added to $\mu$; so rounding errors and the changes of $W$ do no harm.
```

### 17. Section 6.7, The limit problem (Audit 1, issue 4)

The hypotheses of Lemma 6.7 that the program checks on every step.

Old:
```latex
The distance of $G_\rho$ from its convex hull in $\rho$ is measured; it is $\le\eps_0=6.6\cdot10^{-15}$ on all steps.
```
New:
```latex
On every step the program checks that $c_\rho$ increases in $\rho$, and that $G_\rho$ is within $\eps_0=6.6\cdot10^{-15}$ of the largest convex nonincreasing function of $\rho$ below it. At the ends of the steps $G_\rho$ is only raised.
```

### 18. Remark 6.9 (Audit 1, optional 2; request of the coordinator)

The independent check of the second number (level 2 of a blind reconstruction, double precision). That the programs of the two other certificates are not included is said in `certificates/README.md`.

Old:
```latex
They are not used here. As a test of the program
```
New:
```latex
They are not used here. An independent check with another majorant of $h$ and other programs, also in double precision without error bounds, gives $1.269143$. As a test of the program
```

### 19. Section 7.2, question (2) (Audit 2, issue 2)

The last digits are not certified.

Old:
```latex
The computed values lie between $1.26891$ and $1.26922$, and the graph is close to that of a sinusoid.
```
New:
```latex
The computed values lie between about $1.2689$ and $1.2693$, and the graph is close to that of a sinusoid.
```

### 20. Layout, before the acknowledgments (Merge)

So the last reference is not alone on a page.

Old:
```latex
\subsection*{Acknowledgments}
```
New:
```latex
\enlargethispage{2\baselineskip}
\subsection*{Acknowledgments}
```

### Changes of the folder `certificates/`

- **`upper_outer.cpp`** (md5 `742e8192d24ff215659b532ef01b4aca` → `a0f6be91f75644c53be81e39482ba9bb`). (a) The third inequality in (6.12) is tested with 2·10⁻¹⁷p subtracted from g and g′ (before the square roots) and added to μ (Audit 1, issue 3). (b) The certificate for the contact function W is computed with 113 bits (function `cert`): W is raised where Lemma 6.3(b) requires it, and at t_* and the eight points, outside the contact set, until (6.7) holds; both changes together must be ≤ 8·10⁻¹⁸p; then (6.7) must hold at all nodes with uv ≥ p/30, with a margin ≥ 10⁻¹⁷ at the points of X (Audit 1, issue 2; Audit 2, issue 4(a)). (c) For the pairs with λ closer to 1 the certificate is computed again with their own λ (Audit 2, issue 4(b)). (d) Two more tests: the contact index is monotone where (E) uses this, and u·v₋ ≥ p/30 at the last node without contact. No test became weaker.
- **`upper_inner.cpp`** (md5 `d5a092e6f99ea594c94af3d64856e706` → `2c43a4d6c61bc9c83fe007db75ebf05d`). (a) At the beginning of every step (6.17) is compared with the last evaluation; a missing amount (largest one: 7.27·10⁻⁹) is paid in the neutral mode, in total about 4.63·10⁻¹¹ in G (Audit 2, issue 5). (b) On every step the program tests that c_ρ increases in ρ, and it measures the distance of G_ρ from a convex *and nonincreasing* function (Audit 1, issue 4). New value G₀(2⁻¹¹) ≤ 0.3460788321 (before: 0.3460788320); the bound 1.26914523 is unchanged.
- **New complete runs** of both programs, new files `upper_outer_Phi.log`, `upper_outer_F.log`, `upper_outer_F_top.log`, `upper_inner_7over4.log`. 0 violations; all numbers of the old logs are reproduced, except the ones named here.
- **`h64.bin`** (10.7 MB, sha256 `175fc321ddcfeddb17bde0df15892083a3621e999e826bbc813c20bf7569b5a9`) is now in the folder (Audit 1, issue 5; Audit 2, issue 6).
- **`README.md`**: the quick test of part 1 does not write to `h64.bin` any more; description of the two programs; the sentence on the ninth digit; the other certificates of Remark 6.9 are not included (Audit 1, issue 5 and optional 2; Audit 2, issue 6).
- Unchanged: `lower_outer.cpp`, `lower_inner.cpp` and their three logs. Both auditors repeated these runs with the same digits.
