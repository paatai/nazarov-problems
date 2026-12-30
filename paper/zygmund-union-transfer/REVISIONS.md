Curated by Paata Ivanisvili

# Revisions of paper/zygmund-union-transfer

**Version 1.1 (final), 30 December 2026, 02:39 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES). 19 changes, listed below with old and new text. All theorems, corollaries, lemmas and propositions of version 1.0 were found true as printed, and none of them is changed. The comparison in Section 1.3 is corrected: Proposition 8.1 is about Theorem 1.2 only, and Theorem 1.7 applies to its pairs; Section 8.1 now contains the proof that no single one of the three theorems contains the results (v) and (vi). The other changes are credits, quotations and small clarifications. No number of a statement or formula has changed. 16 pages.

**Version 1.0 (draft), 30 December 2026, 01:44 PT.** 15 pages, `main.tex` md5 7677f061cb5e843ad86e1790b678326b; the object of both audits.

## Where the two reports differ, and how it was decided
1. *The sentence on (v) and (vi) in Section 1.3* (audit 1, issues 1 and 2: minor; audit 2, issue 1: major, only the text). Both auditors found independently that the pairs of Proposition 8.1 satisfy Theorem 1.7 with M = Z_1 and K = 2. Audit 2 restricts the sentence to Theorems 1.2 and 1.7 and proves the case of Theorem 1.5 in an optional item. Audit 1 keeps it for all three theorems and gives the complete proof. The text of audit 1 is taken; it contains everything that audit 2 asks for, and one sentence of audit 2 is added.
2. *Bounds for special sets E.* The text of audit 2 is taken, because it also names the results of the fifth paper; the last sentence is that of audit 1.
3. *Credit for Theorem 1.7.* The words are those of audit 2. Its sentence that it is new that the union need not be a union of boundedly many sets from Z_R is not taken: by audit 1, Lemma 5.1 and Proposition 3.4 of the first paper together already give Theorem 1.7. Checked again by the merger: for mu(E') = m' >= 1/2 the exceptional space in that lemma has the dimension at most 4K(1-m')/c_M(1/2)^2, which is less than 1 if m' is close to 1; this is hypothesis (N1) of the proposition, and the lemma itself is (N2).
4. *Proof of Corollary 1.6.* Audit 1 calls the compactness argument new as far as we can tell; audit 2 makes no claim and names the fourth paper. The text of audit 2 is taken.
5. *Bonami.* The text of audit 2 is taken, who read the source.

## All changes of main.tex, old and new text
A1 = audit 1, A2 = audit 2, with the number of the issue.

**1. abstract** (A1, optional 1; optional). The old words could be read as a statement on all these unions. Old:
```latex
We prove that the unions of $J$ sets with $R\le R_0$ form a uniform family if, after the removal of pairs
```
New:
```latex
We prove that the unions of $J$ sets with $R\le R_0$ with the following property form a uniform family: after the removal of pairs
```

**2. abstract** (A1.5, A2.4; minor). Text of audit 1. Old:
```latex
The proofs are short and include a new proof of the theorem for one set, without an explicit bound.
```
New:
```latex
The proofs are short; for one set they give a version of Nazarov's proof without an explicit bound.
```

**3. Section 1.1** (A1, optional 2; A2, optional 2; optional). Zygmund's paper of 1948 treats lacunary series and sums of finitely many of them; the form with R < infinity is Nazarov's formulation (first paper, Section 1.1). Old:
```latex
if $R(\Lambda)<\infty$ \cite{Zy,Zyg}. Nazarov
```
New:
```latex
if $R(\Lambda)<\infty$ \cite{Zy,Zyg}; see \cite[\S3.4]{N93} for this form of the theorem. Nazarov
```

**4. after Definition 1.1** (A1.8; cosmetic). Old:
```latex
and his question is whether the unions of two sets from $\cZ_R$ form a uniform family.
```
New:
```latex
and his question is whether the unions of two sets from $\cZ_R$ form a uniform family for every $R$. (The question whether there is, for every pair of sets with $R<\infty$, a bound in terms of $\mu(E)$ that may depend on the pair is equivalent to this one \cite[Theorem~1.1]{Iv1}.)
```

**5. Section 1.3, first paragraph** (A1.7, A2.7; A2, optional 2; minor). Bonami: text of audit 2, who opened the source. Zygmund, Theorem 6: proposed by audit 2, read by the merger in the scan of the volume (pp. 58, 59). Old:
```latex
This follows from Mikheev's theorem \cite{Mik} on $\Lambda(p)$-sets, $p>2$; for sums of a bounded number of terms of a lacunary sequence it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```
New:
```latex
This follows from Mikheev's theorem \cite{Mik} on $\Lambda(p)$-sets, $p>2$. For finite unions of lacunary sequences, and for functions without frequencies in an interval $(-p_0,p_0)$ that depends on $E$, it is an older theorem of Zygmund \cite[Theorem~6]{Zy}. For the sums $\pm n_{i_1}\pm\dots\pm n_{i_k}$ of $k$ different terms of a sequence of positive integers with $n_{i+1}\ge3n_i$ it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```

**6. Section 1.3 (i)** (A2.6; cosmetic). Old:
```latex
by Nazarov's theorem, which gives an explicit bound \cite[Theorem~3.6]{N93}.
```
New:
```latex
by Nazarov's theorem, which gives $C(E,\Lambda)\le\exp\{B\,\mu(E)^{-2-\eps}\}$ for every $\eps>0$, where $B$ depends only on $\eps$ and $R(\Lambda)$ \cite[Theorem~3.6]{N93}.
```

**7. Section 1.3 (vi)** (A2.5; minor). Old:
```latex
with popular differences only between neighbouring blocks \cite[Theorems~1.2, 1.6]{Iv5}.
```
New:
```latex
with popular differences only between neighbouring blocks \cite[Theorem~1.2(b),~(c), Corollary~1.7]{Iv5}.
```

**8. Section 1.3, after the list** (A1.6, A2.2; minor). Text of audit 2 (it is more complete); last sentence of audit 1. Old:
```latex
There are also bounds for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}. We know of no other uniform bounds for unions of spectra.
```
New:
```latex
There are also bounds that hold only for some of the sets $E$: for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}, or if $E$ belongs to a fixed class of sets that are not too rough, for example if $E$ is a union of at most $n$ arcs \cite[Theorem~1.5]{Iv1}, \cite[Theorem~1.2(b)]{Iv3}; and, under conditions on the popular differences of two sets from $\cZ_R$, for $\mu(E)>\frac13$ \cite[Theorem~1.3]{Iv4} and for $\mu(E)\ge m$, where the condition depends on $m$ \cite[Theorem~1.2(a), Corollary~1.5]{Iv5}. We know of no other bounds in terms of $\mu(E)$ for unions of spectra.
```

**9. Section 1.3, what is new** (A1.3, A2.3; minor (credit)). Credit in the words of audit 2; the second proof with an explicit bound is from audit 1. The sentence that began with "For example" is moved forward and reworded, because it belongs to Theorem 1.7. Old:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters}. For example, \cite[Corollary~1.4]{Iv5} on clusters of at most $J$ blocks follows from Theorem~\ref{thm:clusters} and (v).
```
New:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters} in this generality. Theorem~\ref{thm:clusters} and (v) give \cite[Corollary~1.4]{Iv5} on clusters of at most $J$ blocks. The method of Theorem~\ref{thm:clusters}, an estimate in every cluster and a Hilbert--Schmidt bound for the pairs from different clusters, is known: Nazarov used it on the real line \cite[\S3.5]{N93}, and for sets of integers it is \cite[Lemma~5.1]{Iv1}, from which the results in (ii) were derived. This lemma and \cite[Proposition~3.4]{Iv1} also give a proof of Theorem~\ref{thm:clusters} with a bound that is explicit in terms of $c_\cM$, $K$ and $\mu(E)$. The hypothesis of that proposition on sets of measure close to $1$ is satisfied, because for them the exceptional space in the lemma is $\{0\}$. The scheme of the proof of Theorem~\ref{thm:transfer} is that of \cite[Proposition~5.1]{Iv4}.
```

**10. Section 1.3, proof of Corollary 1.6** (A1.4, A2.4; minor (credit)). Text of audit 2. Old:
```latex
The proof of Corollary~\ref{cor:naz} is also new as far as we can tell; it gives no explicit bound.
```
New:
```latex
The proof of Corollary~\ref{cor:naz} follows Nazarov's proof: it consists of his count (Lemma~\ref{lem:sparse}) and of his argument with translations, here in a version by compactness (Lemma~\ref{lem:red}). It is short, but it gives no explicit bound. The case $J=1$ of \cite[Theorem~1.1]{Iv4} contains such a proof, too.
```

**11. Section 1.3, what is not contained** (A1.1, A2.1; major in A2, minor in A1 (one sentence, no theorem)). Text of audit 1, because the merged Section 8.1 contains the proof for all three theorems (change 17). Old:
```latex
On the other hand, our theorems with a family $\cM=\cZ_{R'}$ and fixed parameters do not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}).
```
New:
```latex
On the other hand, none of our three theorems, applied once with $\cM=\cZ_{R'}$ and with fixed parameters, contains the results in (v) and (vi) (Proposition~\ref{prop:notin} and the remarks after its proof).
```

**12. Section 1.5** (A1.10; cosmetic). Old:
```latex
More necessary conditions are in \cite[Theorem~1.3]{Iv4} and
```
New:
```latex
More necessary conditions are in \cite[Theorems~1.1, 1.3]{Iv4} and
```

**13. Section 2, before the proof of Lemma 2.1** (A2, optional 3; optional (credit)). Old:
```latex
Explicit versions are in \cite[Sections~3.1--3.4]{N93} and \cite[Sections~2.2, 2.3]{Iv2}.
```
New:
```latex
Explicit versions are in \cite[Sections~3.1--3.4]{N93} and \cite[Sections~2.2, 2.3]{Iv2}. In an unpublished preprint Nazarov states this step separately, with the number of small functions as a hypothesis; see \cite[Section~1.4]{Iv1}.
```

**14. proof of Lemma 2.1, Step 1** (A2.8; cosmetic). Old:
```latex
If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then so is $t_i-t_j$ for $i\ne j$.
```
New:
```latex
If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then $t_i-t_j$ is uniformly distributed for $i\ne j$.
```

**15. Section 3.2** (A1.9, A2.3; cosmetic (credit)). Old:
```latex
so that $p_1+\dots+p_J=1$. By \eqref{eq:gAB}
```
New:
```latex
so that $p_1+\dots+p_J=1$. We use the same functions as in the proof of \cite[Proposition~5.1]{Iv4}. By \eqref{eq:gAB}
```

**16. Section 8.1, after Proposition 8.1** (A2.1; minor). Old:
```latex
does not contain the results in (v) and (vi) of Section~\ref{ss:known}.
```
New:
```latex
does not contain the results in (v) and (vi) of Section~\ref{ss:known}. The other two theorems are discussed after the proof; Theorem~\ref{thm:clusters} applies to these pairs.
```

**17. end of Section 8.1** (A1.2, A2.1; A2, optional 1; minor). Text of audit 1; it contains the clusters and the two quotations of audit 2 and the proof in its optional item 1. The sentence "This gives another proof" is from audit 2. Old:
```latex
\subsection{Popular differences that form large grids}\label{ss:baer}
```
New:
```latex
\emph{The other two theorems.} The pairs of Proposition~\ref{prop:notin} satisfy the hypotheses of Theorem~\ref{thm:clusters} with $\cM=\cZ_1$ and $K=2$. For $x\in V$ let $C_x$ be the set of all $r_x+s_L$ with $x\in L$ and all $r_x+t_H$ with $x\in H$. The elements of $C_x-r_x$ are some of the numbers $s_L$, $t_H$, so $R(C_x)\le1$. A difference of an element of $C_x$ and an element of $C_y$, $x\ne y$, has the form $r_x-r_y+e-e'$, where $e$ and $e'$ are among the numbers $s_L$, $t_H$. It determines $x$ and $y$, and also $e$ and $e'$ if $e\ne e'$. If $e=e'$, then $e$ belongs to the only set in $\mathbf L$ or to the only set in $\mathbf H$ that contains $x$ and $y$. So every $r\ne0$ has at most two representations by elements of different clusters $C_x$. This gives another proof of the first statement in (b).

But Theorem~\ref{thm:clusters} with $\cM=\cZ_{R'}$ and fixed $R'$, $K$ does not contain (v) and (vi) either. Take the pairs in Corollary~\ref{cor:cases}(d) for the incidence graphs of finite projective planes, with positive numbers $r_v$ that grow by factors of at least $10$. Then $M(k)\le1$ for all $k<0$ \cite[Example~5.2]{Iv4}, so they satisfy (v) and (vi). On the other hand $\Lambda_1\cup\Lambda_2\in\cC(\cZ_{R'},K)$ is possible only if the average degree of the graph is at most $R'+2K$ \cite[Theorem~3(a)]{Iv2}.

For Theorem~\ref{thm:transfer} with $\cM=\cZ_{R'}$ and fixed $J,T,R'$ we use the pairs of Proposition~\ref{prop:notin} again. Suppose that $\Lambda_1\cup\Lambda_2$ is a disjoint union of sets $\Lambda^{(1)},\dots,\Lambda^{(J)}$ with $\Gamma_1,\dots,\Gamma_J\in\cZ_{R'}$ as in Theorem~\ref{thm:transfer}, and let $p>J^2T$. Let $(L,H)\in\mathbf I$ and $k=s_L-t_H$. There are $i,j$ such that $a\in\Lambda^{(i)}$ and $b\in\Lambda^{(j)}$ for more than $T$ of the $p$ pairs $(a,b)\in\Lambda_1\times\Lambda_2$ with $a-b=k$. So $k\in\Gamma_i$ if $j\le i$, and $-k\in\Gamma_j$ if $i<j$. Hence there are $\sigma\in\{1,-1\}$ and $l\le J$ with $\sigma(s_L-t_H)\in\Gamma_l$ for at least $\frac1{2J}\#\mathbf I$ of the pairs $(L,H)\in\mathbf I$. As in part (a) of the proof it follows for large $p$ that there are $L\ne L'$ and at least $(p+1)/(8J^2)$ sets $H$ for which this holds for $(L,H)$ and for $(L',H)$. So $R'\ge R(\Gamma_l)\ge(p+1)/(8J^2)$, which is false for large $p$.

\subsection{Popular differences that form large grids}\label{ss:baer}
```

**18. Section 8.2, before Lemma 8.3** (A1, optional 5; optional). Old:
```latex
\cite[Construction~15, Theorem~16]{RRT}; we give the proof for our case.
```
New:
```latex
\cite[Construction~15, Theorem~16]{RRT} (numbers of the arXiv version); we give the proof for our case.
```

**19. proof of Proposition 8.2, Step 5** (A2, optional 4; optional). The set X in the next sentence refers to K_G modulo N before the translation. Old:
```latex
Let $n_0=q^2+q+1$, so that $n\le n_0=\#\cK_G$.
```
New:
```latex
The sum in \eqref{eq:grid} and the numbers $\#A$, $\#B$ do not change if $A$ is translated, so we compute them for the original set $A$. Let $n_0=q^2+q+1$, so that $n\le n_0=\#\cK_G$.
```
