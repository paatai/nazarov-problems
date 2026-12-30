Curated by Paata Ivanisvili

# Revisions of paper/centres-circumcentre-high-dimensions

**Version 1.0 (final), 30 December 2026, 09:50 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). One statement is corrected: in Theorem 3(a) the condition φ < π/2 was missing. All other theorems, lemmas and constants are unchanged, and so are the numbers of all statements and equations (only equation (6.4) is gone; it belonged to a proof that is replaced by a shorter one). New are the Remarks 3.2 and 6.1. 16 pages, `main.tex` md5 68df73994c1b061f99e6b1229b46f719.

**Version 0.2 (draft), 30 December 2026, 08:06 PT.** First published version (commit 8685fcdce), 16 pages, `main.tex` md5 40d86333bbaf6ce66f8358b6258b800a; the object of both audits.

## Where the two reports propose different texts for one place

1. *Abstract, result (5); thin cylinders before Theorem 2; bracket in Proposition 2.2; formula for f in Section 5:* texts of audit 2.
2. *The constant √3:* text of audit 1 (Remark 3.2); audit 2 gives the same example in one sentence.
3. *Section 2.3:* texts of audit 1; the reports agree in the content.
4. *Section 2.5:* the general remark is from audit 1, the sentence on the trivial case a₀ ≤ 1−H from audit 2. The sentence on the letter ϱ is by the merger (audit 2, optional O6, asks for another letter).
5. *Section 6.3:* both auditors found the same shorter proof. The text is the one of audit 2, with a instead of h for max F.
6. *Remark 6.1:* text of audit 2; audit 1 has the same argument in short form.

By the merger: the pointers to the two remarks (changes 7 and 8), the reference in change 9, and change 23.

## Not applied

Audit 1, optional O3 (margins of the computation in Lemma 2.3): the two reports give different numbers for the smallest excess (0.0044 and 0.0069), and it is not needed.

## All changes of main.tex, old and new text (A1 = audit 1, A2 = audit 2)

**1. PDF information (line 8)** (A1.9, A2.10; cosmetic). The title of an older version.
Old:
```latex
pdftitle={The circumcentre, the boundary centroid and the Steiner point of a convex body in high dimensions}
```
New:
```latex
pdftitle={The centroids, the Steiner point and the circumcentre of a convex body in high dimensions}
```

**2. Title page** (A1.12, A2 (Section 7); cosmetic). Fixed date and version.
Old:
```latex
\date{Draft, version 0.2, \today}
```
New:
```latex
\date{Version 1.0, 30 December 2026}
```

**3. Abstract, result (5)** (A1.8, A2.12; minor). The constant is the value of an extremal problem, not a number.
Old:
```latex
(5) For every $d\ge2$ we find the best constant, relative to the diameter, for the component
```
New:
```latex
(5) For every $d\ge2$ we describe, by an extremal problem for concave functions on simplices, the best constant, relative to the diameter, for the component
```

**4. Section 1.2, before Theorem 2** (A1.3, A2.5; minor). Thin cylinders give only values close to c_{d−1}; the strict inequality comes from other bodies.
Old:
```latex
\cite[Theorem~2]{Two}, where the lower bound comes from thin cylinders over the extremal bodies for $c_{d-1}$.
```
New:
```latex
\cite[Theorem~2]{Two}. Thin cylinders over convex bodies in $\R^{d-1}$ give values that are arbitrarily close to $c_{d-1}$ \cite[Section~10]{Five}.
```

**5. Theorem 3(a)** (A1.1, A2.1; minor (the printed statement was false for obtuse angles)). The condition φ < π/2 was missing.
Old:
```latex
between $x-o$ and $s-o$ satisfies $\tan\varphi<
```
New:
```latex
between $x-o$ and $s-o$ satisfies $\varphi<\frac\pi2$ and $\tan\varphi<
```

**6. Section 1.2, after Theorem 3** (A1.4, A2.4; minor). References for the planar values.
Old:
```latex
For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ and $\varkappa_0$ are from \cite[Theorem~7]{Five}.
```
New:
```latex
For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ are from \cite[Proposition~5.3]{Five}, and $\varkappa_0$ is from \cite[Theorem~7]{Five}.
```

**7. Section 1.2, after Theorem 5** (A2 optional O2, A1 optional O2; optional). Pointer to the new Remark 6.1.
Old:
```latex
So $|g-o|\le h_d^*\diam K$ if $g-o$ is orthogonal to contact points with $o$ in their convex hull.
```
New:
```latex
So $|g-o|\le h_d^*\diam K$ if $g-o$ is orthogonal to contact points with $o$ in their convex hull; this is also sharp (Remark~\ref{r:sym}).
```

**8. Section 1.3, idea of Theorem 2** (A1.5, A2 optional O3; minor). Pointer to the new Remark 3.2.
Old:
```latex
(Lemma~\ref{l:proj}), whose constant $\sqrt3$ is sharp.
```
New:
```latex
(Lemma~\ref{l:proj}), whose constant $\sqrt3$ is sharp (Remark~\ref{r:sqrt}).
```

**9. Section 2.1** (A1 optional O5, A2 optional O4; optional). Reference for Linhart's inequality and its case of equality.
Old:
```latex
By Linhart's inequality $M>1$. As
```
New:
```latex
By Linhart's inequality \cite{Lin} (see also \cite[Section~6.3]{High}) $M>1$. As
```

**10. Proposition 2.2** (A2.6, A1 optional O7; minor). Θ = 0 < t does not occur.
Old:
```latex
\textup{(}If $\theta=0$, the second term in $D$ is omitted.\textup{)}
```
New:
```latex
\textup{(}If $t>0$, then $\theta>0$, because $\theta=0$ means that all $\tau_j$ are $0$.\textup{)}
```

**11. Section 2.3 (first paragraph, Lemma 2.3) and proof of Lemma 2.4** (A1.6, A2.6; minor). The slice y = 0 < t is not covered by the program and is not needed.
Old:
```latex
For $y=1$ let $h=0$.)
```
New:
```latex
For $y=1$ let $h=0$. If $t>0$, then $y>0$, because $\theta>0$.)
```
Old:
```latex
$c_0(t)\le c\le1$, $0\le y\le1$, $0\le h\le1$, $\theta=ty$
```
New:
```latex
$c_0(t)\le c\le1$, $0\le y\le1$ (and $y>0$ if $t>0$), $0\le h\le1$, $\theta=ty$
```
Old:
```latex
and all $y,h\in[0,1]$.
```
New:
```latex
and all $y\in(0,1]$, $h\in[0,1]$.
```

**12. Section 2.5, before (2.18)** (A1.7, A2.7, A2 optional O6; minor). The quoted lemmas stand under other assumptions; empty sections; two uses of the letter ϱ.
Old:
```latex
As in \cite[Section~6.8]{High} the function $\varrho(a)$ is concave
```
New:
```latex
(The radii $\varrho(a)$ and $\varrho_m$ are not related to the number $\varrho$. We use some facts from \cite[Sections~6.4--6.10]{High}. Their proofs do not use the standing assumptions made there, $d\ge12$ and the special direction; they hold for every convex body, every direction and every $d\ge3$. If $K_a=\emptyset$, that is, $a<1-h_K(e)$, we put $v(a)=p(a)=\varrho(a)=0$.) As in \cite[Section~6.8]{High} the function $\varrho(a)$ is concave
```

**13. Section 2.5, Steps 1 and 3** (A1.10, A2 optional O5; cosmetic). The number k is exactly 8/5 for d = 8.
Old:
```latex
For $d=8$ we have $k=1.6000\ldots$ and
```
New:
```latex
For $d=8$ we have $k=\frac85$ and
```
Old:
```latex
For $d=8$ this is a calculation with $k=1.6000\ldots$.
```
New:
```latex
For $d=8$ this is a calculation with $k=\frac85$.
```

**14. Section 2.5, Step 3** (A2.7, A1.7; minor). Use of [High, Lemma 6.11]; the trivial case.
Old:
```latex
Hence \cite[Lemma~6.11]{High} gives
```
New:
```latex
If $a_0\le1-H$, then $f=1$, and the next inequality is trivial. Otherwise it follows from \cite[Lemma~6.11]{High} (see the remark before \eqref{e:sec}):
```

**15. Section 3.2, first sentences** (A2.3; minor). A body that is nearly optimal is enough; the existence of an optimal one was proved with a computation.
Old:
```latex
By \cite[Theorem~2]{Two} there is a convex body $K\subset\R^d$ with $o=0$, $R=1$ and $|b|=\beta_d$. We write $\beta=\beta_d$. We fix
```
New:
```latex
Let $K\subset\R^d$ be a convex body with $o=0$, $R=1$ and $|b|\ge\beta_d-d^{-2}$. We write $\beta=|b|$; then $\beta>c_{d-1}-d^{-2}$ by \cite[Theorem~2]{Two}. We fix
```

**16. New Remark 3.2 after Lemma 3.1** (A1.5, A2 optional O3; minor). The constant √3 is sharp; this was claimed without a proof.
Old:
```latex
a contradiction.
\end{proof}
```
New:
```latex
a contradiction.
\end{proof}
\begin{remark}\label{r:sqrt}
The constant $\sqrt3$ in Lemma~\ref{l:proj} is sharp. Let $e$ and $-e$ be the contact points, and let $z=te$, where $t$ is uniformly distributed in $[-\sqrt3\,\sigma,\sqrt3\,\sigma]$. Then $\E|z|^2=\sigma^2$. For $0<c<\sqrt3\,\sigma$ the condition $\E\,\pi_c(z-x_0)=0$ holds only for $x_0=0$, and $\operatorname{Prob}(z\in D_c)=\frac c{\sqrt3\,\sigma}$.
\end{remark}
```

**17. Section 3.4, last lines** (A2.3; minor). The same as in Section 3.2.
Old:
```latex
we have $\beta_d\le1-\frac1d-(\varkappa-o(1))\,d^{-4/3}$. This proves
```
New:
```latex
we have $\beta\le1-\frac1d-(\varkappa-o(1))\,d^{-4/3}$, and $\beta_d\le\beta+d^{-2}$. This proves
```

**18. Proof of Lemma 4.1** (A1 optional O6; optional). The case ψ_0 = π/2.
Old:
```latex
and $u\le0$ on $[\psi_0,\frac\pi2]$. Hence
```
New:
```latex
and $u\le0$ on $(\psi_0,\frac\pi2]$. Hence
```

**19. Proof of Theorem 3(a)** (A1.1, A2.1; minor). The condition φ < π/2 was missing.
Old:
```latex
whose angle $\varphi$ with $e$ satisfies $\tan\varphi<\frac1{dI_d}$.
```
New:
```latex
whose angle $\varphi$ with $e$ satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\frac1{dI_d}$.
```

**20. Section 5, definition of f** (A1.2, A2.2; minor). "largest" had to be "smallest"; the new text is an explicit formula.
Old:
```latex
and let $f$ be the largest function on $L$ such that
\[
f(x)\ge1-t\quad\text{for }x\in(1-t)E+tL,\ 0\le t\le1 .
\]
```
New:
```latex
and for $x\in L$ let
\[
f(x)=\max\bigl\{1-t:\ 0\le t\le1,\ x\in(1-t)E+tL\bigr\} .
\]
```

**21. New Remark 6.1 after the proof of Theorem 5(b)** (A2 optional O2, A1 optional O2; optional). Symmetric maximizers; h*_d is also sharp for |g−o| itself.
Old:
```latex
This proves (b), because $|g-o|\ge\ip{g-o}{(0,e)}$.\qed
```
New:
```latex
This proves (b), because $|g-o|\ge\ip{g-o}{(0,e)}$.\qed

\begin{remark}\label{r:sym}
The supremum in \eqref{e:h} is attained by a function $T$ that is invariant under all permutations of the coordinates. Indeed, the quotient of the integrals is at most $\max T$; so by Blaschke's theorem a subsequence of the convex sets $\{(w,\tau):0\le\tau\le T(w)\}$ of a maximizing sequence converges to a set of this kind with $T\in\mathcal T_m$, and there are maximizers. Take one for which the second moment of this set about the axis over the centre of $W_m$ is as small as possible. On every line in the direction $e_i-e_j$ the function $q_m$ is concave and symmetric about $\{w_i=w_j\}$. So Steiner symmetrization in this direction leads to a function in $\mathcal T_m$ with the same integrals of powers and with a smaller second moment, unless $T$ is symmetric about $\{w_i=w_j\}$. For a symmetric $T$ the centroid of $K_\eps$ is a multiple of $(0,e)$. Hence $h_d^*$ is also the best constant in $|g-o|\le h_d^*\diam K$ for the bodies for which $g-o$ is orthogonal to contact points with $o$ in their convex hull.
\end{remark}
```

**22. Section 6.3, the case m = 1** (A1 optional O1, A2 optional O1; optional (both auditors found this proof independently)). A shorter proof of h_{1,d} = c_d/2 without symmetrization and polar coordinates; the older proof was correct.
Old:
```latex
For such a function $F$ let $Q_F=\{(x,y):|x|\le1,\ 0\le y\le F(x)\}$ and
\[
\mathcal J(F)=\int_{-1}^1\Bigl(\frac{F^d}d-\frac{\gamma F^{d-1}}{d-1}\Bigr)\dd x=\int_{Q_F}(y-\gamma)\,y^{d-2}\dd x\dd y .
\]
We show that $\mathcal J(F)\le0$ for all $F$, with equality for one function $F_0$. This means that $2h_{1,d}=\gamma=c_d$.

Steiner symmetrization of $Q_F$ about the line $x=0$ does not change $\mathcal J(F)$, and $Q_F$ remains a convex subset of the unit disc that contains $[-1,1]\times\{0\}$. So let $F$ be even. In the half $x\ge0$ we use polar coordinates with the centre $(1,0)$, that is, $(x,y)=(1-r\cos\theta,\,r\sin\theta)$ with $0<\theta<\frac\pi2$. Let $r(\theta)$ be the length of the ray with the angle $\theta$ in $Q_F\cap\{x\ge0\}$, and $r_+(\theta)$ its length in the quarter disc $\{x,y\ge0,\ x^2+y^2\le1\}$. Then
\[
\mathcal J(F)=2\int_0^{\pi/2}(\sin\theta)^{d-2}\,\Phi_\theta(r(\theta))\dd\theta,\qquad\Phi_\theta(r)=r^d\Bigl(\frac{r\sin\theta}{d+1}-\frac\gamma d\Bigr).
\]
We have $\Phi_\theta(r)>0$ if and only if $r\sin\theta>\eta$, and $\Phi_\theta$ increases for $r\sin\theta\ge\gamma$. As $r(\theta)\le r_+(\theta)$, it follows that
\begin{equation}\label{e:Phi}
\Phi_\theta(r(\theta))\le\max\{0,\Phi_\theta(r_+(\theta))\}.
\end{equation}
If $F(0)\le\eta$, then $r(\theta)\sin\theta\le\eta$ for all $\theta$, and $\mathcal J(F)\le0$. Let $F(0)>\eta$. The set $Q_F$ contains the triangle with the vertices $(0,0)$, $(1,0)$, $(0,F(0))$; so $r(\theta)=r_+(\theta)$ if $\tan\theta\le\eta$. The height $r_+(\theta)\sin\theta$ at which the ray leaves the quarter disc is $\tan\theta$ for $\theta\le\frac\pi4$ and $\sin2\theta$ for $\theta\ge\frac\pi4$. So it is at least $\eta$ exactly for $\theta_0\le\theta\le\theta_1$, where $\tan\theta_0=\eta$, $\sin2\theta_1=\eta$ and $\theta_1>\frac\pi4$. We use \eqref{e:Phi} for $\theta\ge\theta_0$ and get
\[
\mathcal J(F)\le2\int_0^{\theta_1}(\sin\theta)^{d-2}\,\Phi_\theta(r_+(\theta))\dd\theta .
\]
The right side is $\mathcal J(F_0)$ for the function $F_0$ for which $Q_{F_0}$ is the convex hull of $[-1,1]\times\{0\}$ and $\{x^2+y^2\le1,\ y\ge\eta\}$, because the segment from $(1,0)$ to the point of the unit circle at the height $\eta$ has the angle $\theta_1$. We compute $\mathcal J(F_0)$ with an integration over $x$ first. The width of $Q_{F_0}$ at the height $y$ is $2(1-y^2)^{1/2}$ for $y\ge\eta$, and it is an affine function of $y$ with the value $2$ at $y=0$ for $y\le\eta$. As $\gamma=\frac{d\,\eta}{d+1}$,
\[
\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0,\qquad\int_0^\eta(y-\gamma)\,y^{d-2}\dd y=-\frac{\eta^d}{(d-1)d(d+1)} .
\]
So
\[
\tfrac12\,\mathcal J(F_0)=\int_\eta^1(y-\gamma)\,y^{d-2}\sqrt{1-y^2}\dd y-\frac{\eta^d}{(d-1)d(d+1)}=0
\]
by \eqref{e:cn} for $n=d$.\qed
```
New:
```latex
For such a function $F$ let
\[
\mathcal J(F)=\int_{-1}^1\Bigl(\frac{F^d}d-\frac{\gamma F^{d-1}}{d-1}\Bigr)\dd x=\int_{-1}^1\int_0^{F(x)}(y-\gamma)\,y^{d-2}\dd y\dd x .
\]
We show that $\mathcal J(F)\le0$ for all $F$, with equality for some $F$. This means that $2h_{1,d}=\gamma=c_d$.

Let $a=\max F$, and for $0\le y\le a$ let $\ell(y)$ be the length of the interval $\{x:F(x)\ge y\}$. Then $\ell$ is concave, $\ell(0)=2$, $\ell(y)\le2\sqrt{1-y^2}$, and $\mathcal J(F)=\int_0^a(y-\gamma)\,y^{d-2}\,\ell(y)\dd y$. As $\gamma=\frac{d\,\eta}{d+1}$,
\[
\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0,\qquad\int_0^\eta(y-\gamma)\,y^{d-2}\dd y=-\frac{\eta^d}{(d-1)d(d+1)} .
\]

Let $a>\eta$. The function $(\ell(y)-2)/y$ does not increase, and $y-\gamma$ changes its sign from $-$ to $+$ at $\gamma\in(0,\eta)$. So
\[
\int_0^\eta(y-\gamma)\,y^{d-2}\,(\ell(y)-2)\dd y\le\frac{\ell(\gamma)-2}\gamma\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0 .
\]
For $y\ge\eta$ we use $\ell(y)\le2\sqrt{1-y^2}$. Hence
\[
\tfrac12\,\mathcal J(F)\le\int_\eta^1(y-\gamma)\,y^{d-2}\sqrt{1-y^2}\dd y-\frac{\eta^d}{(d-1)d(d+1)}=0
\]
by \eqref{e:cn} for $n=d$. There is equality if $\ell$ is affine on $[0,\eta]$ and $\ell(y)=2\sqrt{1-y^2}$ for $y\ge\eta$, that is, if $\{(x,y):0\le y\le F(x)\}$ is the convex hull of $[-1,1]\times\{0\}$ and $\{x^2+y^2\le1,\ y\ge\eta\}$.

Let $a\le\eta$. If $a\le\gamma$, then $\mathcal J(F)\le0$ is clear. If $a>\gamma$, we use that $\ell(y)/y$ does not increase, and get
\[
\mathcal J(F)\le\frac{\ell(\gamma)}\gamma\int_0^a(y-\gamma)\,y^{d-1}\dd y=\frac{\ell(\gamma)}\gamma\;a^d\Bigl(\frac a{d+1}-\frac\gamma d\Bigr)\le0 .\qed
\]
```

**23. Section 7, last item** (A1 optional O4; optional). The gap d = 9 in the list.
Old:
```latex
and for $m=4$ if $d=10$, $11$.
```
New:
```latex
and for $m=4$ if $d=10$, $11$; for $d=9$ the values for $m=3$ and $m=4$ are nearly equal.
```

**Program.** `code/four_variables.cpp`, line 2, comment (A1.11, A2.11; cosmetic): "in Section 2.5" is now "in Lemma 2.3 and Lemma 2.4 (Sections 2.3 and 2.4)".
