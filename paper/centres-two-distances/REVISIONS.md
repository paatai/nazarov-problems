Curated by Paata Ivanisvili

# Revisions of paper/centres-two-distances

**Version 1.0 (final), 30 December 2026.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). No theorem, lemma, proof or constant has changed, and no number of a statement or equation. The credits are more exact: the plan of Section 5 is that of [Five, Section 8]; McMullen's theorem for the mean width; the limits of β_d and β_d′ were known; Durocher's conjecture. The paper now says that Theorem 3(c) for d = 4 uses Δ_3 = ½c_3, whose proof contains a rigorous computation. Theorem 4 is announced as "some properties" of the extremal bodies. Section 4.1 says for which balls the bound d/(d+1) holds. New in `code/`: `best_class.py` (table in Section 7.1); `numbers.py` is now `section2_numbers.py`, because the old name hides a module of the standard library of Python (with it, numpy cannot be imported in this folder).

**Version 0.1 (draft), 30 December 2026, 04:45 PT.** First version, 16 pages, `main.tex` md5 ff4240fe5f7b2bd0ad9c0fcb5cd930c2.

## Where the two reports propose different texts for one place

1. *Abstract and the sentence before Theorem 4 (changes 3 and 12).* Text of audit 2 ("some properties"); it promises less than the text of audit 1.
2. *Δ_3 (change 9).* Text of audit 2; it also says where the value is used. Changes 18 and 23 are the same in both reports.
3. *Remark at the end of Section 2 (change 13).* Both texts together; the sentence on 3 ≤ d ≤ 7 stands at the end, so that "They" refers to the numbers of this paper.
4. *Table in Section 7.1 (change 21).* Text of audit 2 (decimal expansions in place of the words "rounded up").

The wording of the changes 2, 4, 10 (second sentence), 11, 15 and 16 is by the merger; the reports give the content, but no text.

## All changes of main.tex, old and new text (A1 = audit 1, A2 = audit 2)

**1. Title page** (A1.7, A2 optional 8; cosmetic). Fixed date and version. Old:
```latex
\date{Draft, version 0.1, \today}
```
New:
```latex
\date{Version 1.0, 30 December 2026}
```

**2. Abstract** (A2 optional 5; optional). For d <= 7 the constants for s and i are in a companion paper. Old:
```latex
$|s-i|\le C\diam K$ in every dimension. They are equal
```
New:
```latex
$|s-i|\le C\diam K$ in every dimension; for $d\le7$ they are in a companion paper. They are equal
```

**3. Abstract** (A1.1a, A2.5a; minor). Theorem 4 gives properties, not a description, of the extremal bodies. Old:
```latex
The constant $\beta_d$ is attained, and we describe the bodies for which this happens.
```
New:
```latex
The constant $\beta_d$ is attained, and we prove some properties of the bodies for which this happens.
```

**4. Section 1.2, after (1.2)** (A2 optional 4; optional (credit)). Conjecture of Durocher for m = 3. Old:
```latex
For the circumradius and $m=2$ this is a theorem of Durocher and Kirkpatrick \cite{DK}.
```
New:
```latex
For the circumradius and $m=2$ this is a theorem of Durocher and Kirkpatrick \cite{DK}; the value of $\cE_3$ was conjectured by Durocher, see \cite{High}.
```

**5. Section 1.2, after Theorem 1** (A1 optional 1; optional). The dimensions are named. Old:
```latex
What is new here is the proof of the inequalities for $d\ge8$. The first of these constants are
```
New:
```latex
What is new here is the proof of the inequalities for $d\ge8$. The first of these constants, for $d=8$, $9$, $10$, are
```

**6. Section 1.2, last paragraph** (A2.3a; minor (credit)). McMullen's theorem for the mean width. Old:
```latex
For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}.
```
New:
```latex
For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}; for the mean width the inequality $|s-i|\le\wb(K)/(2\gamma_d)$, where $\gamma_d$ is the mean width of a segment of length $1$, follows from a theorem of McMullen \cite{McM}.
```

**7. Section 1.3, before (1.3)** (A2.7a; cosmetic). Reference for the uniqueness of c_n. Old:
```latex
let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ of
```
New:
```latex
let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ (see \cite[Section~6.1]{Five}) of
```

**8. Section 1.3, after (1.4)** (A2.7b; cosmetic). Reference for the asymptotics of c_n. Old:
```latex
and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$. Let $\Delta_n$
```
New:
```latex
and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$ \cite[Section~6.1]{Five}. Let $\Delta_n$
```

**9. Section 1.3, after (1.4)** (A1.2a, A2.2a; minor). The value of Delta_3 needs a rigorous computation; where it is used. Old:
```latex
Then $\Delta_n\ge\frac12c_n$; for $n=2$ Eggleston \cite{Egg} and for $n=3$ \cite{N121} proved $\Delta_n=\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}.
```
New:
```latex
Then $\Delta_n\ge\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}. Eggleston \cite{Egg} proved $\Delta_2=\frac12c_2$. We also have $\Delta_3=\frac12c_3$; the proof in \cite{N121} contains a rigorous computation. In this paper the value of $\Delta_3$ is used only in Theorem~\ref{t:D}(c) for $d=4$.
```

**10. Section 1.3, after Theorem 2** (A2.4, A2 optional 2; minor (credit)). The limits were known from [High]; the mean width (sheet, Table 2). Old:
```latex
The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}.
```
New:
```latex
The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}, and the limits $\beta_d\to1$ and $\beta_d'\to\frac1{\sqrt2}$ for $d\to\infty$ are in \cite[Theorem~6(c)]{High}. With Linhart's inequality $R\le\wb(K)/(2\gamma_d)$ (see \cite[Section~1.4]{High}) the theorem gives $|b-o|<\frac d{2(d+1)\gamma_d}\,\wb(K)$ for the mean width $\wb(K)$.
```

**11. Section 1.3, after Theorem 3** (A1 optional 2, A2 optional 6; optional). Jung's theorem: reference and the bound that follows with Theorem 2. Old:
```latex
By Jung's theorem $\beta_d'\le\sqrt{d/(2d+2)}\,\beta_d$ for every $d$.
```
New:
```latex
By Jung's theorem \cite{Jung} $\beta_d'\le\sqrt{d/(2d+2)}\,\beta_d$ for every $d$; so $\beta_d'<\frac1{\sqrt2}\bigl(\frac d{d+1}\bigr)^{3/2}$ for $d\ge3$ by Theorem~\ref{t:R}.
```

**12. Section 1.3, before Theorem 4** (A1.1b, A2.5b; minor). The same as in the abstract. Old:
```latex
The last theorem describes the bodies for which $\beta_d$ is attained.
```
New:
```latex
The last theorem contains some properties of the bodies for which $\beta_d$ is attained.
```

**13. Remark at the end of Section 2** (A1.4, A2.6; cosmetic). The sentence is about d >= 8; Lemma 2.7; new name of the program. Old:
```latex
The proof needs no computer; the explicit numbers in Lemmas \ref{l:loc} and~\ref{l:num} are elementary. They are checked again in ball arithmetic by the program \texttt{code/numbers.py}.
```
New:
```latex
The proof for $d\ge8$ needs no computer; the explicit numbers in Lemmas \ref{l:loc}, \ref{l:diff} and~\ref{l:num} are elementary. They are checked again in ball arithmetic by the program \texttt{code/section2\_numbers.py}. (For $3\le d\le7$ the proof in \cite{High} uses three digits of the numbers $\cE_m$ and $\cE_m'$, $2\le m\le7$.)
```

**14. After Lemma 3.1** (A2.1b; minor (credit)). A forerunner in [Five]. Old:
```latex
since the mean curvature is nonnegative. We also use
```
New:
```latex
since the mean curvature is nonnegative. For polytopes and for the fields $(h_K(u)-\ip xu)(x-Nx)$, where $u$ is a unit vector and $N$ is a symmetric matrix with $NK\subset K$, the inequality is \cite[Lemma~2.3]{Five}. We also use
```

**15. Proof of Lemma 3.2** (A2 optional 7; optional (credit)). The integrated formula is in [Five]. Old:
```latex
We integrate over $u$ with respect to $\sigma$. As
```
New:
```latex
We integrate over $u$ with respect to $\sigma$; this gives \cite[(2.6)]{Five}. As
```

**16. End of Section 4.1** (A2 optional 1; optional). What the proof uses; balls with their centre in K. Old:
```latex
This proof is also valid for $d=2$.
```
New:
```latex
This proof is also valid for $d=2$. It uses only that $0\in K$ and that $K$ lies in the unit ball. So $|b-q|<\frac d{d+1}R'$ for every ball $B(q,R')$ that contains $K$ and has its centre $q$ in $K$; equality is impossible, because then (for $q=0$, $R'=1$) $K$ would be a ball with the centre $b$ and the radius $\frac1{d+1}<|b|$ and would not contain $0$.
```

**17. Section 5, first lines** (A2.1a; minor (credit)). The plan of the proof is that of [Five, Section 8]. Old:
```latex
In this section we prove Theorem~\ref{t:D}. The letter $C$ denotes
```
New:
```latex
In this section we prove Theorem~\ref{t:D}. The proof of the upper bound in (a) and the proof of (b) follow the plan of \cite[Section~8]{Five}, where the same statements are proved for $g$ in place of $b$: contact points with weights, the inequality \eqref{e:N} (it is \cite[Lemma~8.4(b)]{Five}; we give another proof), contact points of small height, a field with quadratic weights, and one inequality for the means. Lemma~\ref{l:div} replaces \cite[Lemma~8.2]{Five}, which is the analogous inequality for the volume. The normalization of the weights and the pointwise inequality \eqref{e:point} are different here. The letter $C$ denotes
```

**18. Section 5.3** (A1.2b, A2.2b; minor). References for Delta_{d-1} = c_{d-1}/2. Old:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$.
```
New:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$ by \cite{Egg} for $d=3$ and by \cite{N121} for $d=4$.
```

**19. Remark at the end of Section 6** (A1.5; cosmetic). Points of U in P_0: by continuity. Old:
```latex
\bigl[(d-1)(x_v-\beta)+x_v\bigr]\dd S$, and it is not positive.
```
New:
```latex
\bigl[(d-1)(x_v-\beta)+x_v\bigr]\dd S$, and it is not positive. This gives the inequality on $U\setminus P_0$, and by continuity on $U$.
```

**20. Section 7.1** (A1.3; minor). The program for the row "best value found". Old:
```latex
The maxima over $\alpha$ and $\psi$ are approximately as follows.
```
New:
```latex
The maxima over $\alpha$ and $\psi$ are approximately as follows (program \texttt{code/best\_class.py}; floating-point arithmetic, $\psi$ an even polynomial of degree $6$).
```

**21. Table in Section 7.1** (A1.6, A2.8; cosmetic). 5/6 and 6/7 were rounded up. Old:
```latex
upper bound $\frac d{d+1}$&$0.750$&$0.800$&$0.834$&$0.858$
```
New:
```latex
upper bound $\frac d{d+1}$&$0.75$&$0.8$&$0.833\ldots$&$0.857\ldots$
```

**22. References** (A2 optional 6; optional). New entry for Jung's theorem. Old:
```latex
\bibitem{N121}
```
New:
```latex
\bibitem{Jung}
H.~W.~E. Jung, \emph{\"Uber die kleinste Kugel, die eine r\"aumliche Figur einschlie\ss t}, J. Reine Angew. Math. \textbf{123} (1901), 241--257, DOI 10.1515/crll.1901.123.241.

\bibitem{N121}
```

**23. References, [N121]** (A1.2c, A2.2c; minor). Folder with the proof of Delta_3 = c_3/2. Old:
```latex
found in the papers of F.~Nazarov, December 2026.
```
New:
```latex
found in the papers of F.~Nazarov, December 2026. The proof of $\Delta_3=\frac12c_3$ is in the folder \texttt{targets/centroid-circumcentre-diameter} of the collection.
```

**24. References** (A2.3b; minor (credit)). New entry for McMullen's theorem. Old:
```latex
\bibitem{MRTY}
```
New:
```latex
\bibitem{McM}
P. McMullen, \emph{The Hausdorff distance between compact convex sets}, Mathematika \textbf{31} (1984), no.~1, 76--82, DOI 10.1112/S0025579300010676.

\bibitem{MRTY}
```
