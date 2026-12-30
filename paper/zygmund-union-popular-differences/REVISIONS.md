Curated by Paata Ivanisvili

# Revisions of paper/zygmund-union-popular-differences

**Version 1.1 (final), 30 December 2026, 01:27 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). 21 changes, listed below with old and new text. The definition of consecutive blocks excludes empty blocks (needed for Corollary 1.4); Theorem 1.2(c) and Proposition 7.1(c) allow empty pieces; Proposition 7.2(c)(iv) needs the growth condition only from an index j_0 on, with proof; the other changes are in the abstract, in the introduction and in the comparison of Section 7. No number of a statement or formula has changed. 14 pages.

**Version 1.0 (draft), 30 December 2026, 00:33 PT.** 13 pages, `main.tex` md5 b8b83d67324f1badb3f29509ef805744; the object of both audits.

## Where the two reports differ, and how it was decided
1. *Corollary 1.4 and blocks.* Audit 2 calls Corollary 1.4 valid as printed; audit 1 asks for "nonempty" in the definition of consecutive blocks. Audit 1 is right: with empty blocks every pair of finite disjoint sets A, B is one cluster with the blocks A, ∅, ∅, B (J = 4), and the corollary would answer the open question. With nonempty blocks the proof is correct, as both reports say.
2. *Section 1.3, last sentence.* Both reports find the old sentence wrong for the same reason and give different texts. The new sentence takes "in terms of μ(E)" from audit 2 and the second half, which names both reasons, from audit 1.
3. *Section 1.4, meaning of o(1).* The text of audit 2 is taken (it defines the symbol).
4. *Section 1.5.* The text of audit 2 is taken ("earlier results").
5. *End of Section 7.* The parenthesis on [Iv2, Theorem 4] is that of audit 1, because it says that in part (b) the index j_0 depends on the sequence. Audit 1 also restricts [Iv3, Theorem 1.2] to part (a). The last sentence is that of audit 2.
6. *Proposition 7.2(c), first line.* Audit 1 found "By (a) the numbers r_i(v) are different" correct; audit 2 notes that (a) says this only for indices i of the same parity. Audit 2 is right about the reference; the numbers are different also by (7.2). Its text is taken.

## All changes of main.tex, old and new text
A1 = audit 1, A2 = audit 2, with the number of the issue.

**1. abstract** (A2.1; minor). Old:
```latex
It is enough to know this for the $r$ on one side of $0$,
```
New:
```latex
If this part tends to $0$ as the bound for ``many'' grows, it is enough to know this for the $r$ on one side of $0$,
```

**2. abstract** (A1, optional 1; optional). Old:
```latex
A special case are pairs whose popular differences come from a sparse graph.
```
New:
```latex
A special case is that of pairs whose popular differences come from a sparse graph.
```

**3. Section 1.1** (A1, optional 2; optional). Old:
```latex
for all $E$ of positive measure if $R(\Lambda)<\infty$. Nazarov
```
New:
```latex
for all $E$ of positive measure if $R(\Lambda)<\infty$; see also \cite[\S3.4]{N93}. Nazarov
```

**4. Theorem 1.2(c)** (A1.2; minor). Old:
```latex
be a partition such that every $C_j$ is contained in $A$ or in $B$, and let $D_j$ be the union of all $C_i$ with $i>j$ that lie in the other one of the two sets than $C_j$.
```
New:
```latex
be a disjoint union, where some of the sets may be empty, such that every $C_j$ is contained in $A$ or in $B$, and let $D_j$ be the union of all $C_i$ with $i>j$ that lie in the other one of the two sets than $C_j$ (and $D_j=\emptyset$ if $C_j=\emptyset$).
```

**5. Section 1.2, definition of consecutive blocks (Corollary 1.4)** (A1.1; minor, necessary). Old:
```latex
if it is their disjoint union and every element of $I_i$ is smaller than every element of $I_{i+1}$ for $1\le i<t$.
```
New:
```latex
if these sets are nonempty, $\Lambda'$ is their disjoint union, and every element of $I_i$ is smaller than every element of $I_{i+1}$ for $1\le i<t$.
```

**6. Section 1.3, first paragraph** (A2.8; cosmetic). Old:
```latex
with respect to a sequence that grows fast enough \cite[Theorems~4, 5]{Iv2};
```
New:
```latex
with respect to a sequence that grows fast enough, or in which every term divides the next one and the ratios are large in terms of the digits \cite[Theorems~4, 5]{Iv2};
```

**7. Section 1.3, second paragraph** (A2, optional 1; optional). Old:
```latex
the results on anchored pairs, on two translates and on popular differences in few dyadic intervals (Proposition~\ref{prop:old}).
```
New:
```latex
the results on anchored pairs, on boundedly many translates and on popular differences in few dyadic intervals (Proposition~\ref{prop:old} and the remarks after its proof).
```

**8. Section 1.3, last sentence** (A1.8, A2.2; minor). First half from audit 2, second half from audit 1. Old:
```latex
give one bound for all sets of positive measure, while in the hypotheses of the earlier theorems just quoted the parameters are unbounded.
```
New:
```latex
give one bound in terms of $\mu(E)$ for all sets $E$ of positive measure, while the earlier theorems just quoted give no such bound: either they restrict the set $E$, or their parameters are unbounded for these pairs.
```

**9. Section 1.4, first paragraph** (A2.7, A1.10; cosmetic). Text of audit 2. Old:
```latex
$g=-\frac12+o(1)$ on $E$ as $n\to\infty$, and
```
New:
```latex
$g=-\frac12+o(1)$ on $E$ as $n\to\infty$, where $o(1)$ stands for functions that tend to $0$ in $L^2(\T)$, and
```

**10. Section 1.4, second paragraph** (A1.9, A2.6; minor). The first sentence is the same in both reports. Old:
```latex
This contradicts Jensen's inequality, or its version for few dyadic intervals from \cite{Iv4}. Hence no $r<0$ has a large weight, and the same argument with $S=A$ gives a contradiction.
```
New:
```latex
This contradicts the version of Jensen's inequality for few dyadic intervals from \cite{Iv4}. Hence no $r<0$ has a large weight, and the same argument with $S=A$ gives $\sum_{a\in A}\rho(a,a)\to0$. Then $\sum_{b\in B}\rho(b,b)\to0$ in the same way, but the two sums add up to $1$.
```

**11. Section 1.4, third paragraph** (A1.11; cosmetic). Old:
```latex
but $g=U+V$, where $U$ contains the frequencies $r>0$ and $V$ those with $r<0$, becomes $e^{i\vartheta}U+V$.
```
New:
```latex
but $g=U+V+o(1)$, where $U$ contains the frequencies $r>0$ and $V$ those with $r<0$ that come from $\cQ$, becomes $e^{i\vartheta}U+V+o(1)$.
```

**12. Section 1.5** (A1.12, A2.3; minor). Text of audit 2. Old:
```latex
and that are not covered by Theorem~\ref{thm:W}.
```
New:
```latex
and that are covered neither by Theorem~\ref{thm:W} nor by the earlier results quoted in Section~\ref{ss:known}.
```

**13. Section 1.5** (A1, optional 3; optional). Old:
```latex
by \cite[Section~8]{Iv4} there are,
```
New:
```latex
by the proof of \cite[Theorem~8.1]{Iv4} there are,
```

**14. Proposition 7.1(c)** (A1, optional 5; reason of A1.2; optional). The remark after the proof uses $D=0$ and sets that can be empty. Old:
```latex
There is a partition $A\cup B=\Lambda^{(1)}\cup\dots\cup\Lambda^{(J)}$ such that for all
```
New:
```latex
There are an integer $D\ge0$ and a disjoint union $A\cup B=\Lambda^{(1)}\cup\dots\cup\Lambda^{(J)}$, where some of the sets may be empty, such that for all
```

**15. Section 7, after the proof of Proposition 7.1** (A2, optional 1; optional). The proof in report 2 is complete, and audit 1 agrees (checked again by the merger): for i < j a representation k = lambda'-lambda with lambda in Gamma+s_i, lambda' in Gamma+s_j gives the difference k-(s_j-s_i) of two elements of Gamma. Old:
```latex
because only $k=s$ can have more than $R$ representations. The theorems in \cite{Iv1,Iv4} hold for any number of translates and of sets with bounded $R$; for more than two they are not contained in Theorem~\ref{thm:Z}.
```
New:
```latex
because only $k=s$ can have more than $R$ representations. In the same way (c) contains the case that $A\cup B$ lies in $J$ translates $\Gamma+s_1,\dots,\Gamma+s_J$ of a set $\Gamma$ with $R(\Gamma)\le R$: we divide $A\cup B$ into disjoint sets $\Lambda^{(j)}\subset\Gamma+s_j$, $1\le j\le J$, and take $D=1$, because for given $i,j$ only $k=s_j-s_i$ can have more than $R$ representations. The theorems in \cite{Iv1,Iv4} hold also for spectra that are not unions of two sets with bounded $R$, and in this generality they are not contained in Theorem~\ref{thm:Z}.
```

**16. Section 7, before Proposition 7.2** (A1.13; cosmetic). Old:
```latex
Now we describe pairs to which the new results apply, but not the earlier ones.
```
New:
```latex
Now we describe pairs for which the new results, but not the earlier ones, give one bound for all sets of positive measure.
```

**17. Proposition 7.2(c)** (A1.3, A2.4; minor). Old:
```latex
Let $J,D,d,K,R'\in\N$, $\alpha>0$
```
New:
```latex
Let $J,D,d,K,R',j_0\in\N$, $\alpha>0$
```

**18. Proposition 7.2(c)(iv)** (A1.4, A2.4; minor). Old:
```latex
for some positive integers $N_j$ with $N_{j+1}\ge(2D+2)N_j$;
```
New:
```latex
for some positive integers $N_1<N_2<\cdots$ with $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$;
```

**19. proof of Proposition 7.2(c), first line** (A2.5; cosmetic). Old:
```latex
(c) By (a) the numbers $r_i(v)$, $1\le i<L$, $v\in[V]$, are different.
```
New:
```latex
(c) By (a), and since $r_{i+1}(v')\ge50\,r_i(v)$, the numbers $r_i(v)$, $1\le i<L$, $v\in[V]$, are different.
```

**20. proof of Proposition 7.2(c)(iv)** (A1.5, A1.6, A2.4; minor). The two texts are the same up to words; the start is from audit 1, `for all $j\ge j_0$ with` from audit 2. Old:
```latex
(iv) We count the elements of $s+\Sigma$ in $[1,H]$. Let two of them have the digits $(k_j)$ and $(k_j')$, and let $j$ be the largest index with $k_j\ne k'_j$. Since $\sum_{i<j}N_i\le\frac{N_j}{2D+1}$, the modulus of their difference is at least $N_j-2D\sum_{i<j}N_i\ge\frac{N_j}{2D+1}$. As it is smaller than $H$, we have $N_j<(2D+1)H$. So these elements have the same digits $k_j$ for all $j$ with $N_j\ge(2D+1)H$. At most $h=1+\log_2((2D+1)H)$ indices remain. So there are at most $(1+2Dh)^d$ such elements. But the $V^2$ numbers $x_1(z)$ are in $[1,H]$, and $H=(LV^2)^4+1$. So $V^2\le(1+2Dh)^d$, which is false for large $V$.
```
New:
```latex
(iv) We count the elements of $s+\Sigma$ in $[1,H]$. There are at most $(2D+1)^{j_0}$ possibilities for the digits $k_j$ with $j<j_0$; we fix one of them. Let two elements with these first digits have the digits $(k_j)$ and $(k_j')$, and let $j\ge j_0$ be the largest index with $k_j\ne k'_j$. Since $\sum_{j_0\le i<j}N_i\le\frac{N_j}{2D+1}$, the modulus of their difference is at least $N_j-2D\sum_{j_0\le i<j}N_i\ge\frac{N_j}{2D+1}$. As it is smaller than $H$, we have $N_j<(2D+1)H$. So these elements have the same digits $k_j$ for all $j\ge j_0$ with $N_j\ge(2D+1)H$. At most $h=1+\log_2((2D+1)H)$ indices $j\ge j_0$ remain. So there are at most $(2D+1)^{j_0}(1+2Dh)^d$ elements of $s+\Sigma$ in $[1,H]$. But the $V^2$ numbers $x_1(z)$ are in $[1,H]$, and $H=(LV^2)^4+1$. So $V^2\le(2D+1)^{j_0}(1+2Dh)^d$, which is false for large $V$.
```

**21. end of Section 7** (A1.7, A2.4, A2.5; minor). Parenthesis from audit 1 (it says what happens in part (b)), last sentence from audit 2. Old:
```latex
\cite[Theorems~4, 5]{Iv2}, \cite[Theorems~1.1, 1.2]{Iv3} and \cite[Theorem~1.1]{Iv4} are not satisfied with bounded parameters. By (a) no $r>0$ is popular together with $-r$,
```
New:
```latex
\cite[Theorems~4, 5]{Iv2}, \cite[Theorems~1.1, 1.2(a)]{Iv3} and \cite[Theorem~1.1]{Iv4} are not satisfied with bounded parameters. (In \cite[Theorem~4(a)]{Iv2} we may assume that $Q\ge2D+2$. The growth conditions in parts (b) and (c) of that theorem give $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$; in (c) the index $j_0$ depends only on the parameters named there, in (b) it depends on the sequence.) The theorems that hold for all pairs with $R(A),R(B)\le R$ apply, but they restrict the set $E$. Since the numbers $r_i(v)$ are different, (a) shows that no $r>0$ is popular together with $-r$,
```
