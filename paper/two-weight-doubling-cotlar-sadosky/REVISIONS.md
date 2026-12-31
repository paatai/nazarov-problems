Curated by Paata Ivanisvili

# Revisions of paper/two-weight-doubling-cotlar-sadosky

**Version 1.03 (final), 30 December 2026, 20:09 PT.** Dated note. `main.tex` md5 ec927198888181c44a5293817e9cf0bf, 15 pages, 32 references. 4 changes against version 1.02; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `paper/one-riesz-transform-two-functions`, Theorem 1.1 (final after two paper audits).

*Sections 1.2, 1.4 and 3.*
Old:
```latex
For $p=2$ and one Riesz transform less than doubling is enough if one also tests on one linear function.
```
New:
```latex
For $p=2$ and one Riesz transform less than doubling is enough if one also tests on one linear function. (In \cite[Theorem~1.1]{OR}, which was written after this paper, the following statement is proved without the hypothesis \eqref{eq:variance}, by a longer argument.)
```

Old:
```latex
For one Riesz transform and two arbitrary measures we do not know a characterization for $p\ne2$, and for $p=2$ we do not know whether tests on the functions $(c_2+c_3x_i)\one_R$ are sufficient; Section~\ref{sec:obstruction} shows an obstruction for the known method.
```
New:
```latex
For one Riesz transform and two arbitrary measures we do not know a characterization for $p\ne2$; for $p=2$ tests on the functions $(c_2+c_3x_i)\one_R$ are sufficient \cite[Theorem~1.1]{OR}. Section~\ref{sec:obstruction} shows why the method of \cite{IT} alone is not enough for this.
```

Old:
```latex
It is possible that the positivity of the factor $|x-y|^{-n-1}$ helps; we have no proof.
```
New:
```latex
The proof in \cite{OR} uses in addition that the factor $|x-y|^{-n-1}$ is positive.
```

Old:
```latex
\bibitem[R]{Rel}
```
New:
```latex
\bibitem[OR]{OR} Curated by Paata Ivanisvili, \emph{One Riesz transform, two arbitrary measures: tests on two functions}, unrefereed preprint, December 2026.
\bibitem[R]{Rel}
```

**Version 1.02 (final), 30 December 2026, 19:47 PT.** Dated note. `main.tex` md5 daf4aefa4129b7bcec022984ec56a3f9, 15 pages, 31 references. 1 change against version 1.01; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `targets/two-weight-all-exponents/AUDIT.md`, texts B13, B14 (hostile audit and blind reconstruction).

*Section 1.4, “One doubling measure”.*
Old:
```latex
or with zeros of infinite order, we know of no characterization for two arbitrary measures.
```
New:
```latex
or with zeros of infinite order, we know of no characterization for two arbitrary measures. (Note of 30~December 2026: if $\Omega\ge0$ and all its zeros are of finite order, comparable with finite sums of powers of linear functions, then boundedness is characterized for all $1<p<\infty$ and all pairs of measures by tests on $\one_R$ and on such powers times $\one_R$; one-sided zeros are allowed. The proof is not contained in this paper.)
```

**Version 1.01 (final), 30 December 2026, 12:48 PT.** Dated note. `main.tex` md5 c62c71cb22de10cacdd928a3a7443620, 15 pages, 31 references. Two changes against version 1.0; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper as a part of it; its source has two paper audits of its own.

*Section 1.3, after Corollary 1.9.* Old:
```latex
Certificates for one operator with further auxiliary operators are not excluded if $n\ge3$; see Section~\ref{ss:notexcluded}.
```
New:
```latex
Certificates for one operator with further auxiliary operators are not excluded here if $n\ge3$; see Section~\ref{ss:notexcluded}. (Note added on 30~December 2026: they are not a criterion either, for any finite number of auxiliary operators whose symbols are smooth on an open dense set \cite[Corollary~1.3]{NFC}.)
```

*References, new entry [NFC].* Old:
```latex
\bibitem[NTV08]{NTV08}
```
New:
```latex
\bibitem[NFC]{NFC} Curated by Paata Ivanisvili, \emph{The condition of Cotlar and Sadosky in higher dimensions: finitely many auxiliary operators do not help}, unrefereed preprint, December 2026.
\bibitem[NTV08]{NTV08}
```

**Version 1.0 (final), 30 December 2026, 11:32 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). `main.tex` md5 bf06eeb067d30c8f4dc5b5c2cb46be95, 15 pages. No number of a section, statement or equation of version 0.96 has changed. New statements: the last sentence of Theorem 1.6, the converse in case (iii) of Theorem 1.5, Remark 6.2.

**Version 0.96 (draft), 30 December 2026, 10:23 PT.** 14 pages, `main.tex` md5 5b9741ac7294dff3ba3d0ab716eff352. Object of both audits.

## Where the two reports differ, or where a report is not followed
1. *Linearly dependent symbols (change 11).* Both reports noticed the gap. The text of audit 2 is used: it also says that then not every annihilator is a polynomial. The merger wrote "for every bounded function rho" (the annihilators have to be locally integrable).
2. *Abstract and Sections 1.3, 6.3 (changes 1, 13, 24).* Both reports restrict "larger systems". The texts of audit 1 are used; the last sentence is from audit 2 (change 25).
3. *Section 3, the sum over all leaves (change 19).* Same content in both reports; text of audit 1.
4. *No certificate for one operator (changes 29, 30).* Audit 1: "not even for a = 0"; audit 2: "Theorem 1.5(i)", "for any a". Both are in the text.
5. *After Corollary 1.9 (change 12).* Audit 2, optional 1, is contained in the text of audit 1.
Nothing else is left out: all issues and all optional items of both reports are applied.

The merger derived the new statements again (the last sentence of Theorem 1.6; the converse in Theorem 1.5(iii): with b_0 = 2b one needs 2b - v >= b and (C'u + 2b(s^2 - rho^2))b >= 4s^2b^2, which holds for C' = 2C(s^2 + rho^2); Remark 6.2 for all n >= 3; the reduction for dependent symbols), and compared the bibliographic data of [CNS], [CP], [D], [R] with Crossref.

## All changes (A1 = audit 1, A2 = audit 2, with the number of the issue)
| no. | source | class | place | change |
|---|---|---|---|---|
| 1 | A1.1, A2.2 | minor | abstract | which operators the second result is about |
| 2 | A1.12 | cosmetic | abstract | the norms in the tests are over all of R^n |
| 3 | A1.11 | cosmetic | Section 1.2, after Theorem 1.1 | the tests for smooth kernels need the condition (1.2) |
| 4 | A1 optional (a) | optional | Section 1.2, after Corollary 1.2 | the tests imply the quadratic A_p condition: this was proved, but not stated |
| 5 | A1.7, A2.4 | minor | Section 1.2 | one pair of measures: [IT, Remark 12.5(b)] |
| 6 | A1.11 | cosmetic | Section 1.2, "What was known" | "we know of two earlier results" |
| 7 | A2.1 | minor (credit) | Section 1.3, first paragraph | the theorem of Cotlar and Sadosky is quoted in [NTV08]; the form for measures on the line is in [D] (Domínguez 1990) |
| 8 | A2.1 | minor (credit) | Section 1.3, first paragraph | reference for the class of h |
| 9 | A2 optional 2 | optional | Theorem 1.5, last sentence | "only if" becomes "if and only if" in case (iii) |
| 10 | A1.2 | minor | Theorem 1.6, last sentence | also if only some of the R_j have the weight v |
| 11 | A2.3, A1.8 | minor | after Theorem 1.7 | systems with linearly dependent symbols |
| 12 | A1.2, A2 optional 1 | minor | after Corollary 1.9 | no certificate for one operator even for u = v = 1, and why |
| 13 | A1.6, A2.2 | cosmetic | before "What was known", Section 1.3 | "some larger systems" |
| 14 | A1.4, A2 optional 6 | minor (literature) | Section 1.3, "What was known" | exact quotation of [CS75]; Cruz-Uribe and Pérez 2002 |
| 15 | A1.4 | minor (literature) | Section 1.3, "What was known" | the later quotation from [CMP] is no longer needed at this place |
| 16 | A2.7 | cosmetic | Section 1.3, "What was known" | what (2.7) in [Ba] says |
| 17 | A1.3 | minor (credit) | Section 1.3, "Parts of the theorems are classical" | Rellich 1940; Carro, Naibo and Soria-Carro 2024 |
| 18 | A2 optional 5 | optional | Section 1.4 | [S98, Theorem 3.5] is for one weight |
| 19 | A1.9, A2.6 | cosmetic | Section 3, after (3.1) | the sum is over all leaves in P |
| 20 | A2 optional 2 | optional | Section 5.1, end of the proof | proof of the converse in case (iii) |
| 21 | A1 optional (b) | optional | Remark 5.1 | annihilators if the values of the symbol lie on a line |
| 22 | A2 optional 4 | optional | Section 5.3, first lines | linear independence over R and over C |
| 23 | A1.2 | minor | Section 5.2, end of the proof | one entry with the weight v is enough |
| 24 | A1.6, A2.2 | cosmetic | Section 6.3, first lines | "there can be more annihilators" |
| 25 | A2.2 | minor | Section 6.3, first lines | "need not be necessary" |
| 26 | A2 optional 3 | optional | Section 6.3, "Existence" | growth of X and of DX |
| 27 | A1.10 | cosmetic | Section 6.3, step (2) | which tensor is meant |
| 28 | A1 optional (c) | optional | Section 6.3, step (4) | the integration avoids the point 0 |
| 29 | A1.5, A2.5 | cosmetic / minor | Section 6.3, after the proof | no certificate for one operator, also for a = 0 |
| 30 | A2.5 | minor | Section 6.3, after the proof | "Theorem 1.5(i)" |
| 31 | A1 optional (d) | optional | Section 6.3, new Remark 6.2 | the first part of Proposition 6.1 holds for all n >= 3 |
| 32 | A1.3, A1.4 |  | references | [CNS], [CP] |
| 33 | A1.3 |  | references | [R] |
| 34 | A2.1 |  | references | [D] |

## Old and new texts

**1.** Old:
```latex
We determine all such quadratic forms for every homogeneous multiplier operator with a smooth symbol in $\R^n$, $n\ge2$, for the vector of the Riesz transforms and for individual Haar multipliers. There are so few of them that the pointwise inequality holds only for trivial pairs of weights. So the criterion has no analogue of the same form for these operators. For larger systems, for example all Riesz transforms of order two in $\R^3$, such conditions are not trivial, but they
```
New:
```latex
We determine all such quadratic forms for every homogeneous multiplier operator in $\R^n$, $n\ge2$, whose symbol is smooth and not constant, for the vector of the Riesz transforms, and for the Haar multipliers with coefficients $\pm1$ whose signs change infinitely often at almost every point. There are so few of them that the pointwise inequality holds only for trivial pairs of weights. So for these operators the criterion has no analogue of the same form, that is, with quadratic forms in $f$ and the images of $f$ under the given operators. For some larger systems this is different: for the system of all Riesz transforms of order two in $\R^3$ such conditions are not trivial, but they
```

**2.** Old:
```latex
for $p=2$ these are the two usual tests. Without a doubling measure
```
New:
```latex
for $p=2$ these are the two usual tests, with norms over all of $\R^n$. Without a doubling measure
```

**3.** Old:
```latex
it needs smooth kernels, but no hypothesis on the maximal function
```
New:
```latex
it needs smooth kernels with \eqref{eq:WN}, but no hypothesis on the maximal function
```

**4.** Old:
```latex
The tests are global, that is, the norms
```
New:
```latex
The proof shows more: under the hypotheses of the theorem the tests imply the quadratic $A_p$ condition \eqref{eq:Ap}, \eqref{eq:Apdual}. So this condition is necessary for the boundedness, although the kernel may vanish; without a doubling measure this is false, for example for one Riesz transform and $\sigma=w=$ surface measure on $\{x_i=0\}$, $n\ge2$. The tests are global, that is, the norms
```

**5.** Old:
```latex
are not uniformly bounded \cite[Proposition~12.4]{IT}.
```
New:
```latex
are not uniformly bounded \cite[Proposition~12.4 and Remark~12.5(b)]{IT}.
```

**6.** Old:
```latex
For \emph{one} doubling measure there are two earlier results.
```
New:
```latex
For \emph{one} doubling measure we know of two earlier results.
```

**7.** Old:
```latex
By the theorem of Cotlar and Sadosky \cite{CS1}, in the form given in \cite{NTV08}, the inequality
```
New:
```latex
By the theorem of Cotlar and Sadosky \cite{CS1}, which is quoted in \cite{NTV08}, the inequality
```

**8.** Old:
```latex
belongs to the Hardy class $H^1(\R)$. (In \cite{CS1} the theorem
```
New:
```latex
belongs to the Hardy class $H^1(\R)$; in this form, for measures on the line, the theorem is contained in \cite[Section~III]{Dom}. (In \cite{CS1} the theorem
```

**9.** Old:
```latex
and \textup{(ii)} only if $v=0$ a.e., and in the case \textup{(iii)} only if $v\le b\le Cu$ a.e.\ with constants
```
New:
```latex
and \textup{(ii)} only if $v=0$ a.e., and in the case \textup{(iii)} if and only if $v\le b\le Cu$ a.e.\ with constants
```

**10.** Old:
```latex
if and only if there are constants $b,C$ with $v\le b\le Cu$ a.e.
\end{theorem}
```
New:
```latex
if and only if there are constants $b,C$ with $v\le b\le Cu$ a.e. This remains true if only some of the $R_j$, at least one, have the weight $v$, for example if $\diag(Cu,-v,0,\dots,0)$ is used in Definition~\textup{\ref{def:annihilator}(b)}.
\end{theorem}
```

**11.** Old:
```latex
and finite systems of iterated Riesz transforms.
```
New:
```latex
and finite systems of iterated Riesz transforms whose symbols are linearly independent together with $1$. (If $1,m_1,\dots,m_M$ are linearly dependent, for example because of $R_1^2+R_2^2=-1$, let $c\ne0$ be a real vector with $c\cdot F=0$ for all $f$. Then $\rho(x)\,cc^{\mathsf T}$ is an annihilator for every bounded function $\rho$. But if $m_1$ is not constant, the statement on certificates remains true: choose a basis of the span of $1,m_1,\dots,m_M$ among these functions that contains $1$ and $m_1$, write $F=EF'$ with a constant real matrix $E$, and apply the theorem to $E^{\mathsf T}NE$.)
```

**12.** Old:
```latex
not even for one weight $u=v$. For one operator the difference
```
New:
```latex
not even for one weight $u=v$. In the cases (i) and (ii) of Theorem~\ref{thm:one} there is no certificate even for $u=v=1$. This has a simple reason: the annihilators are constant, so a certificate with $v\ne0$ would express $\int|Tf|^2\,dx$ as a linear combination of $\int f^2\,dx$ and $\int f\,Tf\,dx$, and this is not possible. For one Riesz transform this defect disappears if the other Riesz transforms are admitted as auxiliary operators, but then, too, there is a certificate only for $v\le b\le Cu$ (Theorem~\ref{thm:riesz}). Certificates for one operator with further auxiliary operators are not excluded if $n\ge3$; see Section~\ref{ss:notexcluded}.

For one operator the difference
```

**13.** Old:
```latex
For larger systems in $\R^n$, $n\ge3$, this
```
New:
```latex
For some larger systems in $\R^n$, $n\ge3$, this
```

**14.** Old:
```latex
Cotlar and Sadosky asked for an extension of their results to $\R^n$ \cite[last remark]{CS75}. We found no theorem that excludes a condition of this kind. Sadosky writes
```
New:
```latex
In a paper on one measure Cotlar and Sadosky call it ``the most important question'' to extend their results to $L^p$ and $\R^n$ \cite[Section~5, remark~(e)]{CS75}. We found no theorem that excludes a condition of this kind. Cruz-Uribe and P\'erez write in the introduction of \cite{CP} that the results of Cotlar and Sadosky ``do not extend to higher dimensions or more general operators''; no proof is given there. In the introduction of \cite{CMP} it is said that the condition ``does not readily extend to higher dimensions and general singular integrals''. Sadosky writes
```

**15.** Old:
```latex
; this explains why the method fails. In the introduction of \cite{CMP} it is said that the condition ``does not readily extend to higher dimensions and general singular integrals''. Ba
```
New:
```latex
; this explains why the method fails. Ba
```

**16.** Old:
```latex
Ba\~nuelos \cite[(2.7)]{Ban} determines the multipliers for which Cotlar's identity holds; it fails for the Riesz transforms and for
```
New:
```latex
Cotlar's identity is equivalent to a condition on the multiplier that is written down in \cite[(2.7)]{Ban}; the identity fails for the Riesz transforms and for
```

**17.** Old:
```latex
The identities behind the annihilators in Theorem~\ref{thm:riesz} are Rellich identities for the half-space (Remark~\ref{rem:killing}).
```
New:
```latex
The identities behind the annihilators in Theorem~\ref{thm:riesz} are Rellich identities \cite{Rel} for the half-space (Remark~\ref{rem:killing}). For the Hilbert transform the identities $\int\ip{NF}F\,dx=0$ with \eqref{eq:NH} and $h=1/\Phi'$, where $\Phi$ is a conformal map of the half-plane onto the domain above a Lipschitz graph, are proved in this way in \cite[Theorem~1.2]{CNS} and are used there for weighted estimates.
```

**18.** Old:
```latex
there is an analogue of the criterion; see \cite{CS90} and \cite[Theorem~3.5]{Sad98}.
```
New:
```latex
there is an analogue of the criterion; see \cite{CS90}, and for one weight \cite[Theorem~3.5]{Sad98}.
```

**19.** Old:
```latex
for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$, and if
```
New:
```latex
for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$ (and with the sum over all $\eta\in P$, as in \cite[(6.1)]{IT}), and if
```

**20.** Old:
```latex
+s^2b^2/(b-v)\ge\varrho^2b$. This proves Theorem~\ref{thm:one}. \qed
```
New:
```latex
+s^2b^2/(b-v)\ge\varrho^2b$. Conversely, let $v\le b\le Cu$. Then $2bN^0$ is a certificate with the constant $C'=2C(s^2+\varrho^2)$, because $2b-v\ge b$ and $(C'u+2b(s^2-\varrho^2))\,b\ge4s^2b^2$. This proves Theorem~\ref{thm:one}. \qed
```

**21.** Old:
```latex
So for the Beurling--Ahlfors transform,
```
New:
```latex
For the line $\re(\beta z)=c$, $\beta\in\C$, $c\in\R$, they are given by $\ip{NF}F=b\,(2\re(\beta\,\overline f\,Tf)-2c|f|^2)$. So for the Beurling--Ahlfors transform,
```

**22.** Old:
```latex
Let $n=2$ and let $1,m_1,\dots,m_M$ be real-analytic and linearly independent on $S^1$.
```
New:
```latex
Let $n=2$ and let $1,m_1,\dots,m_M$ be real-analytic and linearly independent on $S^1$. (Linear independence over $\R$ and over $\C$ is the same here, because $m_j(-\xi)=\overline{m_j(\xi)}$.)
```

**23.** Old:
```latex
give $v\le-\alpha\le Cu$ a.e. The affine function
```
New:
```latex
give $v\le-\alpha\le Cu$ a.e.; for this the entry of one $R_j$ with the weight $v$ is enough. The affine function
```

**24.** Old:
```latex
For systems of more operators in $\R^n$, $n\ge3$, there are more annihilators, and they are of use for weights.
```
New:
```latex
For systems of more operators in $\R^n$, $n\ge3$, there can be more annihilators, and they can be of use for weights.
```

**25.** Old:
```latex
It also shows that the existence of a certificate is still not necessary for the weighted inequality.
```
New:
```latex
It also shows that the existence of a certificate need not be necessary for the weighted inequality.
```

**26.** Old:
```latex
and every smooth vector field $X$ with polynomial growth, and also for
```
New:
```latex
and every smooth vector field $X$ for which $X$ and $DX$ have polynomial growth, and also for
```

**27.** Old:
```latex
of the components of $\operatorname{curl}\operatorname{curl}A$.
```
New:
```latex
of the components of the tensor $\operatorname{curl}(\operatorname{curl}A)^{\mathsf T}$.
```

**28.** Old:
```latex
over the cylinder $\{|x_1|<1,\ x_2^2+x_3^2<\delta^2\}$.
```
New:
```latex
over the cylinder $\{|x_1|<1,\ x_2^2+x_3^2<\delta^2\}$, first in $x_1$; for almost all $(x_2,x_3)$ the line of integration avoids $0$.
```

**29.** Old:
```latex
By Theorem~\ref{thm:one} there is none without auxiliary operators if $a\ne0$.
```
New:
```latex
By Theorem~\ref{thm:one} there is none without auxiliary operators, not even for $a=0$.
```

**30.** Old:
```latex
By Theorem~\ref{thm:one} there is none without auxiliary operators,
```
New:
```latex
By Theorem~\ref{thm:one}(i) there is none without auxiliary operators,
```

**31.** Old:
```latex
\emph{Not excluded} are certificates
```
New:
```latex
\begin{remark}\label{rem:alln}
The first part of Proposition~\ref{prop:second} holds for all $n\ge3$: for the system of all $R_jR_k$ in $\R^n$ and $u=v=|x|^{-a}$, $-n<a<n-2$, there is a certificate. In the proof one replaces $\operatorname{cof}G$ by $N_2(G)=\sigma_2(G)\cdot1-(\operatorname{tr}G)\,G+G^2$, where $\sigma_2(G)=\frac12((\operatorname{tr}G)^2-|G|^2)$. This matrix is divergence free for $G=D^2g$, and it is $\operatorname{cof}G$ for $n=3$. If $\operatorname{tr}G=0$, then $-E:N_2(G)=|x|^{-a}\bigl(\frac{n-2-a}2|G|^2+a|Ge|^2\bigr)$, and $|Ge|^2\le\frac{n-1}n|G|^2$. The rest of the proof does not change.
\end{remark}

\emph{Not excluded} are certificates
```

**32.** Old:
```latex
\bibitem[CS]{CS1}
```
New:
```latex
\bibitem[CNS]{CNS} M.~J.~Carro, V.~Naibo, and M.~Soria-Carro, \emph{Rellich identities for the Hilbert transform}, J. Funct. Anal. \textbf{286} (2024), no.~4, 110271, \doi{10.1016/j.jfa.2023.110271}; arXiv:2405.02725.
\bibitem[CP]{CP} D.~Cruz-Uribe and C.~P\'erez, \emph{On the two-weight problem for singular integral operators}, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) \textbf{1} (2002), no.~4, 821--849.
\bibitem[CS]{CS1}
```

**33.** Old:
```latex
\bibitem[S08]{Sad08}
```
New:
```latex
\bibitem[R]{Rel} F.~Rellich, \emph{Darstellung der Eigenwerte von $\Delta u+\lambda u=0$ durch ein Randintegral}, Math. Z. \textbf{46} (1940), 635--636, \doi{10.1007/BF01181459}.
\bibitem[S08]{Sad08}
```

**34.** Old:
```latex
\bibitem[GJ]{GJ}
```
New:
```latex
\bibitem[D]{Dom} M.~Dom\'inguez, \emph{Weighted inequalities for the Hilbert transform and the adjoint operator in the continuous case}, Studia Math. \textbf{95} (1990), no.~3, 229--236, \doi{10.4064/sm-95-3-229-236}.
\bibitem[GJ]{GJ}
```
