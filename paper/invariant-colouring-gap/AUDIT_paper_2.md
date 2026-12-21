Curated by Paata Ivanisvili

# Paper audit 2 of `paper/invariant-colouring-gap/main.tex`

- Object: "Invariant random colourings of Cayley graphs can need arbitrarily many colours" (problem N194), 15 pages,
  md5 `50b8b45edff4f80c8b7db72b9d944b7f` (checked at the start and at the end).
- Auditor 2 (hostile referee). Date: 21 December 2026, 14:45–15:25 PT. I had not seen this work before. I read `STATUS.md`
  of the paper, but not the sources in `targets/invariant-colouring-gap/` and no other `AUDIT_paper_*` file.

## 1. Verdict

**ACCEPT WITH FIXES.** No FATAL issue. All theorems of the paper are correct and their proofs are complete; I found no earlier proof of any
result that the paper claims as new. There are thirteen fixes:

- one MAJOR fix, which concerns the literature only (fix 1): the question of Lyons and Schramm was asked independently, in other language, by Simon and
  Tomkowicz (arXiv 2018 and 2022), who also have a partial result. The paper does not know this work. It must be cited, and the paper answers their question;
- twelve MINOR fixes: one numbered statement (Lemma 7.1) is false as written but is used only where it is true (fix 2); five places need a missing condition or a
  clearer wording (3–6 and 11); four credits should be completed (7–9 and 13); one "open question" has a short positive answer by the method of the
  paper (10, full proof supplied); one optional reference (12).

All fixes were applied to a copy in `/tmp`; every text to be replaced occurs exactly once in `main.tex`, and the copy compiles without
warnings (16 pages).

## 2. Verdict for every numbered statement

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 | CORRECT | follows from Theorem 3.1, Lemma 2.1(a), (f) |
| Corollary 1.2 | CORRECT | pair (3, c+1); `c >= chi(G) = 3` as Question 10.5 requires |
| Theorem 1.3 (a), (b), (c) | CORRECT | (b): `S` generates because `U` does; (c) uses `chi(Gamma,U) < infinity` |
| Theorem 1.4 (a), (b), (c) | CORRECT | |
| Corollary 1.5 | CORRECT | |
| Theorem 1.6 | CORRECT | lower bound holds for every periodic colouring, because `Aut(G) = Gamma`; can be strengthened to Cayley graphs (fix 10) |
| Theorem 1.7 | CORRECT | uses Lemma 7.1 only for chordless cycles |
| Eq. (1.1), criterion for proper colourings | CORRECT | |
| Lemma 2.1 (a)–(f) | CORRECT | needs the convention `chi_inv = infinity` for infinite `S` (fix 4) |
| Lemma 2.2 | CORRECT | |
| Eq. (3.1), Theorem 3.1 | CORRECT | |
| Lemma 3.2 (a), (b) | CORRECT | |
| Facts (i), (ii), Eq. (3.3) | CORRECT | |
| Lemma 3.3 | CORRECT | |
| Remark 3.4 | CORRECT | |
| Lemma 4.1 and the examples of Section 4 | CORRECT | |
| Section 5.2 (definitions, conventions, comparison) | CORRECT | quotations checked in the source |
| Proposition 5.1 | CORRECT | |
| Lemma 7.1 | **FALSE AS WRITTEN**, correct for cycles without chords | fix 2 |
| Lemma 8.1 | CORRECT | the hypothesis that `W` has more than `K` elements is needed (checked) |
| Theorem 8.2 | CORRECT | 16 generators, `1/2 <= q <= 1/4` |
| Theorem 8.3 and the sentence after it | CORRECT | the introduction omits `n >= 2` (fix 3); wording of `D` (fix 11) |
| Theorem 8.4 | CORRECT | `2m+6` generators, `2/5 <= q <= 2/7`; the introduction omits `m >= 7` odd (fix 3) |
| Remark 8.5 | CORRECT | |
| Proposition 9.1 | CORRECT for non-empty `Y` | fix 5 |
| Proposition 9.2 | CORRECT | known for infinite groups and generating sets; citation missing (fix 7) |
| Text after Proposition 9.2 | CORRECT for free actions | fix 6 |
| Section 10, (1)–(3), (5) | fine | `K_{3,3}` in (5) checked |
| Section 10, (4) | not open | positive answer below (fix 10) |

Abstract and introduction: every claim is proved in the text, apart from the missing ranges in fix 3. The list of new results in Section 1.4 is right as far as
I can see, but the history of the question is incomplete (fix 1).

## 3. Fixes

**Fix 1 (MAJOR; missing literature, no error in a proof). Section 1.4 and Section 9.** R. S. Simon and G. Tomkowicz, "Paradoxical decompositions and finitary
rules" (arXiv:1805.10225, 2018, Question 1) and "Paradoxical decompositions and finitary colouring rules" (arXiv:2211.05126, 2022, Section 5 and
Question 3), study colouring rules for measure preserving actions. A rule is *paradoxical* if it can be satisfied almost everywhere, but by no colouring
that is measurable for a finitely additive invariant extension of the measure. They ask whether the rule "neighbours in the Cayley graph have different
colours", with finitely many colours, can be paradoxical; "our first instinct is to believe that such a colouring rule P cannot be paradoxical". They
give an example with 17 colours in which the adjacency depends on the place in the probability space (Proposition 5; talks in Warsaw 2024 and Toronto
2025; I did not check this proof). They do not mention Lyons and Schramm, and neither [Fer] nor this paper mentions them. I found no later paper that answers the question.

For free actions the rule with `k >= chi(Gamma,S)` colours is paradoxical as soon as `k < chi_inv(Gamma,S)` (corollary below). So [Fer] and Theorem 3.1
answer their question, Theorem 3.1 with an arbitrarily large gap. (For free actions on standard spaces the converse holds too, so it is the question of
Lyons and Schramm in other words: colour orbit by orbit such that every Borel set of positive measure meets every pattern of positive probability. This
is not needed.) The claims of novelty are not touched, but a paper on this question has to say it. In Section 1.4 insert after `is due to Ferudun \cite{Fer}.` (first sentence)

```latex
Simon and Tomkowicz asked a question of the same kind in another language \cite[Question~1]{ST1}, \cite[Question~3]{ST2}: can the rule that neighbours in the Cayley graph have different colours, with finitely many colours, be \emph{paradoxical} for a measure preserving action of a finitely generated group, that is, can it be satisfied almost everywhere, but by no colouring that is measurable with respect to a finitely additive invariant extension of the measure? Their first instinct was that it cannot. They gave an example with $17$ colours in which the adjacency depends on the place in the probability space \cite[Proposition~5]{ST2}. By Corollary~\ref{cor:paradoxical} below, \cite{Fer} and Theorem~\ref{thm:pairs} give a positive answer to their question.
```
In Section 9 insert after the proof of Proposition 9.2 (it becomes Corollary 9.3)

```latex
\begin{corollary}\label{cor:paradoxical}
Let $S\not\ni1$ be a finite symmetric generating set of $\Gamma$, let $\chi(\Gamma,S)\le k<\chinv(\Gamma,S)$, and consider a free measure preserving action of $\Gamma$ on a probability space $(X,\mu)$. There is a map $c\colon X\to[k]$ with $c(s\cdot x)\ne c(x)$ for almost all $x\in X$ and all $s\in S$. But no such map is measurable with respect to a finitely additive $\Gamma$-invariant probability measure that extends $\mu$ to a $\Gamma$-invariant algebra of subsets of $X$.
\end{corollary}

\begin{proof}
Let $f_0$ be a proper $k$-colouring of $\Cay(\Gamma,S)$. We choose a point $x_0$ in every free orbit and put $c(g^{-1}\cdot x_0)=f_0(g)$ for $g\in\Gamma$; on the other orbits $c$ is arbitrary. Since $s\cdot(g^{-1}\cdot x_0)=(gs^{-1})^{-1}\cdot x_0$, the map $c$ has the required property. Now let $c$ be any map with this property, and suppose that it is measurable with respect to a measure $m$ as in the statement. For finite sets $E\subset\Gamma$ and $p\in[k]^E$ let $\nu_E(p)=m(\{x\in X:c(g^{-1}\cdot x)=p(g)\text{ for all }g\in E\})$. By Kolmogorov's extension theorem there is a probability measure $\nu$ on $[k]^\Gamma$ with these finite-dimensional distributions. It is $\Gamma$-invariant, because $m$ is, and $\nu(\{f:f(g)=f(gs)\})=0$ for $g\in\Gamma$ and $s\in S$, because $m$ vanishes on all sets of its domain that are contained in $\mu$-null sets. So $\nu$ is the law of an invariant random proper $k$-colouring, in contradiction to $k<\chinv(\Gamma,S)$.
\end{proof}

For $S=S_{k,K}$ this applies to every free measure preserving action of $F_2$ and to all numbers of colours from $k$ to $K-1$.
```
and add before `\bibitem{Ti}`

```latex
\bibitem{ST1}
R.~S.~Simon and G.~Tomkowicz, \emph{Paradoxical decompositions and finitary rules}, preprint, 2018, arXiv:1805.10225.

\bibitem{ST2}
R.~S.~Simon and G.~Tomkowicz, \emph{Paradoxical decompositions and finitary colouring rules}, preprint, 2022, arXiv:2211.05126.
```

**Fix 2 (MINOR; the statement is false as written). Lemma 7.1.** Take `K_5` with the 5-cycle `w_1...w_5` and one pendant neighbour at every
`w_l`. Every `w_l` has exactly one neighbour outside the cycle, the outer colours can be chosen not all equal, but `K_5` has no proper
3-colouring. The proof only treats the edges of the cycle. In the proof of Theorem 1.7 the cycles `w_{i,1}(g),...,w_{i,L}(g)` have no
chords and the triangles cannot have any, so nothing else changes. Replace

```latex
Let $w_1,\dots,w_L$ be a cycle of odd length $L\ge3$ in a graph, and suppose
```
by
```latex
Let $w_1,\dots,w_L$ be a cycle without chords, of odd length $L\ge3$, in a graph, and suppose
```

**Fix 3 (MINOR). Section 1.2, last paragraph: missing ranges.** For `n = 1` the claim "`chi = 3`" is false (the group is `Z^2`, the graph is
bipartite, `chi = chi_inv = 2`), and for `<a,b | a^5 = b^m>` the value `chi_inv = 5` is proved only for odd `m >= 7`. Replace

```latex
generators of $F_N\times\Z^n$, $N=(3^n-1)/2$, with $\chi=3$ and $\chinv=2^n$ (Theorem~\ref{thm:product}), and generators of the one-relator groups $\langle a,b\mid a^5=b^m\rangle$ with $\chi=3$ and $\chinv=5$
```
by
```latex
generators of $F_N\times\Z^n$, $n\ge2$, $N=(3^n-1)/2$, with $\chi=3$ and $\chinv=2^n$ (Theorem~\ref{thm:product}), and generators of the one-relator groups $\langle a,b\mid a^5=b^m\rangle$, $m\ge7$ odd, with $\chi=3$ and $\chinv=5$
```

**Fix 4 (MINOR). Section 1.1: the value infinity.** Lemma 2.1 and Propositions 5.1 and 9.1 allow infinite `S`; for `S_infinity` there is no
finite `K`. Replace

```latex
is the least $K$ such that $\Cay(\Gamma,S)$ has an invariant random proper $K$-colouring. Clearly
```
by
```latex
is the least $K$ such that $\Cay(\Gamma,S)$ has an invariant random proper $K$-colouring; we put $\chinv(\Gamma,S)=\infty$ if there is no such $K$, which can happen only for infinite $S$. Clearly
```

**Fix 5 (MINOR). Proposition 9.1.** For `Y` empty the statement is false. Replace `let $\Gamma$ act on a finite set $Y$ such that` by

```latex
let $\Gamma$ act on a finite non-empty set $Y$ such that
```

**Fix 6 (MINOR). Section 9, last paragraph.** The graph of an action is defined for free actions only. For the action on one point the
sentence is false if loops are disregarded. Replace `For the set $S_\infty$ of Theorem~\ref{thm:infinite} no measure preserving action of
$F_2$ has` by

```latex
For the set $S_\infty$ of Theorem~\ref{thm:infinite} no free measure preserving action of $F_2$ has
```

**Fix 7 (MINOR, credit). Proposition 9.2 is in the literature.** I read the published version of [CKT] (Ergodic Theory Dynam. Systems 33 (2013)):
Proposition 7.2 says that for infinite `Gamma` and finite generating `S` there is an invariant random `k`-colouring if and only if some free
action has `chi_mu <= k`, with the same proof as here; Theorem 6.2 gives for every free action `a` a free action `b` with
`chi_mu(b) = chi_mu^ap(a)`. Together they are Proposition 9.2. The paper cites only [KM, p. 79]. In Section 9 replace
`compare \cite{CK} and \cite[Section~6.7]{KM}.` by

```latex
compare \cite{CK} and \cite[Section~6.7]{KM}. For infinite $\Gamma$ and generating sets $S$ Proposition~\ref{prop:measurable} follows from \cite[Theorem~6.2 and Proposition~7.2]{CKT}; we include the short proof.
```
In the introduction give the exact places: replace `by a theorem of Conley, Kechris and Tucker-Drob \cite{CKT}; see` by

```latex
by a theorem of Conley, Kechris and Tucker-Drob \cite[Corollary~7.4]{CKT}; see
```
and `by \cite[7.6]{CKT}; see` by

```latex
by \cite[Proposition~7.6]{CKT}; see
```
(The number 7.6 is right for the published version. In the authors' preprint of March 2011 the same statements are 5.2, 6.2, 6.4 and 6.6.)

**Fix 8 (MINOR, credit). Theorem 1.6: the known gap.** Abrishami et al. show themselves that `chi(G)` colours do not suffice (3 against 4 colours;
Remark 4.7: `3k` against at least `4k`). The reader should learn this. Replace `The answer is negative; already $\varphi(3)$ does not exist.` by

```latex
By their examples \cite[Section~4.3]{AEG} one cannot take $\varphi(\chi)=\chi$: for every $k\ge1$ they have a graph $G$ with $\chi(G)=3k$ and with periodic proper colourings, all of which use at least $4k$ colours. We show that the answer is negative; already $\varphi(3)$ does not exist.
```

**Fix 9 (MINOR, credit). Section 1.4: subshifts without invariant measure.** [BSS, Section 4] constructs the paradoxical subshift and proves that it
is non-empty. That it has no invariant measure is not said there, but the authors remark it in Section 9.1 (after Question 9.2). That every
non-amenable group has a non-empty subshift of finite type without invariant probability measure is stated in print by Barbieri and Meyerovitch
(introduction of the paper below). Section 7 proves the property by Step 2; the credits should say where it was noted before. Replace
`if its parameters are chosen suitably. The second` by

```latex
if its parameters are chosen suitably; that these constructions admit no invariant measure is remarked in \cite[Section~9.1]{BSS}, and the existence of such subshifts on all non-amenable groups is stated in \cite[Section~1]{BMe}. The second
```
and add before `\bibitem{BSS}`

```latex
\bibitem{BMe}
S.~Barbieri and T.~Meyerovitch, \emph{The Lanford--Ruelle theorem for actions of sofic groups}, Trans. Amer. Math. Soc. \textbf{376} (2023), no.~2, 1299--1342; arXiv:2112.02334.
```

**Fix 10 (MINOR; recommended strengthening, not needed for correctness). Question (4) of Section 10 is not open.** Theorem 1.6 holds with Cayley
graphs, by a short argument with the tools of the paper. As it stands, the list of open questions contains a question that a reader can
answer. Insert the following after the proof of Theorem 1.6 (it becomes Proposition 6.1; no other number changes). This text is new; it should
get an independent check before it is used. I checked it line by line, and a finite model by computer (Section 6 below).

```latex
The graph in this proof is not a Cayley graph. With some more care one can also use Cayley graphs.

\begin{proposition}\label{prop:periodicCayley}
For every $K\ge3$ there are a group $\Gamma$ and a finite symmetric generating set $S\not\ni1$ of $\Gamma$ such that the graph $G=\Cay(\Gamma,S)$ has $\chi(G)=3$ and a periodic proper colouring, but every periodic proper colouring of $G$ uses at least $K$ colours.
\end{proposition}

\begin{proof}
Let $T=S_{3,K}\subset F_2$. Since $F_2$ is residually finite, there are arbitrarily large $n$ and homomorphisms $\phi$ from $F_2$ to the symmetric group $N$ of degree $n$ that are injective on $T$. We take $n\ge5$ with $|N|>|T|+4$. The permutations $y_1=(1\,2)$ and $y_2=(1\,2\,\dots\,n)$ generate $N$ and have different orders, and the centre of $N$ is trivial. Let $M=N\setminus\{y_1,y_2\}$, $H=N\times\Z/3$, $\Gamma=F_2\times H$ and
\[
S=\{(t,h_t):t\in T\}\cup\{(1,u)^{\pm1}:u\in M\times\{1\}\},\qquad h_t=(\phi(t),0)\in H .
\]
The set $S$ is symmetric and $1\notin S$. We have $1\in M$, and $M$ generates $N$, because $|M|>|N|/2$. So the second part of $S$ generates $\{1\}\times H$, and $S$ generates $\Gamma$.

\emph{Chromatic numbers.} If $f_1\colon F_2\to\Z/3$ is a proper colouring of $\Cay(F_2,T)$, then $(g,(u,i))\mapsto f_1(g)+i$ is a proper $3$-colouring of $G$. The map $g\mapsto(g,(\phi(g),0))$ is an isomorphism of $F_2$ onto a subgroup of $\Gamma$, and it maps $T$ into $S$. So $\chi(G)=3$ and $\chinv(\Gamma,S)\ge K$ by Lemma~\ref{lem:facts}(b) and Theorem~\ref{thm:SkK}. With $\pi$ as in Section~\ref{ss:lower} the homomorphism $(g,(u,i))\mapsto(\pi(g),i)$ from $\Gamma$ to $\Z/K\times\Z/3$ maps no element of $S$ to $0$. It is a proper colouring of $G$ that is preserved by the left multiplications with the elements of its kernel, so it is periodic.

\emph{The vertex stabilizers in $\Aut(G)$ are finite.} For $s\in S$ the edge $\{x,xs\}$ lies in exactly $|\{y\in S:y^{-1}s\in S\}|$ triangles. Let $s=(t,h_t)$ with $t\in T$. If $y=(1,u)^{\pm1}$ with $u\in M\times\{1\}$, then $y^{-1}s\notin S$, because its first coordinate is $t\ne1$ and its $\Z/3$-coordinate is not $0$. So the edge lies in at most $|T|$ triangles. All other edges have the form $\{x,xs\}$ with $s=(1,(u,1))$, $u\in M$. If $v\in M$ and $(vu)^{-1}\in M$, then $y=(1,(v,1))^{-1}$ satisfies $y^{-1}s=(1,(vu,2))=(1,((vu)^{-1},1))^{-1}\in S$. So the edge lies in at least $|N|-4>|T|$ triangles. Hence every $\theta\in\Aut(G)$ permutes the edges of the second kind, and also the components of the graph formed by them, which are the sets $\{g\}\times H$, $g\in F_2$. So $\theta(g,h)=(\bar\theta(g),\alpha_g(h))$, where $\bar\theta$ is a permutation of $F_2$ and $\alpha_g$ belongs to the finite group $A$ of all automorphisms of the graph $\Cay(H,S_H)$, $S_H=(M\times\{1\})\cup(M\times\{1\})^{-1}$. Let $g\in F_2$ and $t\in T$. The edges between $\{g\}\times H$ and $\{gt\}\times H$ are the edges $\{(g,h),(gt,hh_t)\}$, $h\in H$. So there is $t'\in T$ with
\[
\bar\theta(gt)=\bar\theta(g)t'\qquad\text{and}\qquad\alpha_{gt}(h)=\alpha_g(hh_t^{-1})\,h_{t'}\quad(h\in H).
\]
Given $\alpha_g$ and $t$, there is only one $t'\in T$ for which $h\mapsto\alpha_g(hh_t^{-1})h_{t'}$ belongs to $A$. Indeed, if $t'$ and $t''$ have this property, then the right multiplication with $h_{t'}^{-1}h_{t''}$ belongs to $A$. So $S_H$ is invariant under the conjugation with this element, and the conjugation with $z=\phi(t')^{-1}\phi(t'')$ maps $M$ and $\{y_1,y_2\}$ onto themselves. Since $y_1$ and $y_2$ have different orders, $z$ commutes with both of them. So $z=1$, and $t'=t''$. Since $T$ generates $F_2$, it follows that $\theta$ is determined by $\bar\theta(1)$ and $\alpha_1$. So the stabilizer $R$ of the vertex $1$ in $\Aut(G)$ has at most $|A|$ elements.

\emph{Lower bound for periodic colourings.} Let $c$ be a periodic proper colouring of $G$ with $r$ colours, let $P$ be the group of all automorphisms of $G$ that preserve $c$, and let $x_1,\dots,x_q\in\Gamma$ represent the orbits of $P$ on $V(G)=\Gamma$. We consider $\Gamma$ as a subgroup of $\Aut(G)$. If $\gamma\in\Gamma$ is the image of $x_i$ under $p\in P$, then $x_i^{-1}p^{-1}\gamma$ fixes the vertex $1$. So $\Gamma$ is contained in the union of the finitely many cosets $Px_i\rho$, $1\le i\le q$, $\rho\in R$, and $\Gamma\cap P$ has finite index in $\Gamma$. As in the proof of Theorem~\ref{thm:periodic}, a random translate of $c$ is an invariant random proper colouring of $\Cay(\Gamma,S)$ with at most $r$ colours. So $r\ge\chinv(\Gamma,S)\ge K$.
\end{proof}
```
add after Theorem 1.6 in the introduction

```latex
The graph $G$ can also be chosen as a Cayley graph, see Proposition~\ref{prop:periodicCayley}.
```
and replace Question (4) by

```latex
\item[(4)] \emph{Periodic colourings of Cayley graphs.} Can one take $\Gamma=F_2$ in Proposition~\ref{prop:periodicCayley}?
```
If the proposition is not included, Question (4) should at least say what is missing: the proof of the lower bound works for every Cayley graph
`Cay(Gamma,S)` with `chi_inv(Gamma,S) >= K` whose automorphism group has finite vertex stabilizers. Minimal text:

```latex
\item[(4)] \emph{Periodic colourings of Cayley graphs.} Does Theorem~\ref{thm:periodic} hold with Cayley graphs $G$? The lower bound in its proof works for every graph $\Cay(\Gamma,S)$ with $\chinv(\Gamma,S)\ge K$ in whose automorphism group the vertex stabilizers are finite.
```

**Fix 11 (MINOR, wording). Theorem 8.3, the set `D`.** "`D` in `Z^n` contains exactly one vector of every pair" does not exclude further vectors, for
example `(2,0)`, for which the homomorphism to `(Z/2)^n` would fail; only the stated rank `(3^n-1)/2` excludes them. Replace
`Let $n\ge2$ and let $D\subset\Z^n$ contain exactly one vector of every pair $\{h,-h\}$ with $h\in\{-1,0,1\}^n\setminus\{0\}$.` by

```latex
Let $n\ge2$ and let $D\subset\{-1,0,1\}^n\setminus\{0\}$ contain exactly one vector of every pair $\{h,-h\}\subset\{-1,0,1\}^n\setminus\{0\}$.
```

**Fix 12 (MINOR, optional reference).** The question was asked again in public for quasi-transitive graphs and `Aut`-invariant measures by I. Agol
(December 2024). Replace `Problem~6.66 of the survey of Kechris and Marks \cite{KM}.` by

```latex
Problem~6.66 of the survey of Kechris and Marks \cite{KM}, and it was asked again by Agol \cite{Ag} for $\Aut(G)$-invariant measures and quasi-transitive graphs.
```
and add after `\bibitem{AEG}`

```latex
\bibitem{Ag}
I.~Agol, \emph{Automorphism-invariant probability measure on the space of minimal colorings of a graph}, question 483588 on \url{https://mathoverflow.net/q/483588}, December 2024.
```

**Fix 13 (MINOR, credit). Section 1.4: the mechanism is older than [Fer].** The text says that the comparison of incompatible frequencies on two kinds of
pieces, together with a construction along a tree, "is due to \cite{Fer}". For proper colourings this is right as far as I know. The idea itself is
classical: in Hausdorff's paradox (1914) one set would have the measures 1/2 and 1/3 (recalled in Section 1 of arXiv:2211.05126), and Piantadosi (2008,
Section 4, Example 3) uses it for a non-empty subshift of finite type on `F_2` without periodic points (the colours follow RGBRGB... along one generator
and R alternates with G or B along the other). Replace `This mechanism is due to \cite{Fer}.` by

```latex
For proper colourings this mechanism is due to \cite{Fer}. The comparison of frequencies itself is old: in Hausdorff's paradox one set would have the measures $\frac12$ and $\frac13$, see \cite[Section~1]{ST2}, and Piantadosi \cite[Section~4]{Pi} used it for a non-empty subshift of finite type on $F_2$ without periodic points.
```
and add before `\bibitem{Se}`

```latex
\bibitem{Pi}
S.~T.~Piantadosi, \emph{Symbolic dynamics on free groups}, Discrete Contin. Dyn. Syst. \textbf{20} (2008), no.~3, 725--738.
```

## 4. What I checked by hand

**Section 1.** Quantifiers of all statements against the proofs. Definition of Cayley graph (right multiplication), of the action and of
invariance are used consistently. Bounds `|S|+1` and `|S|` (the second for infinite groups, also for `|S| = 2`).

**Section 2.** (a)–(f) for finite and infinite `S`, for empty `S'`, `S_i`, for infinite products. (b): `sigma` is a permutation of `T`,
`f_{sigma(t)}(lambda_t .)` are independent with the right law. (c): `xi q_0^{-1}` is uniform. Lemma 2.2: `i' in I` gives
`f(g_{i'}v) = f(g_{i'})`, the number of indices is `m+1`, invariance is used for left multiplication only.

**Section 3.** `beta_delta^j a^delta = s_{delta,j}`; `(K-1)/(K^3+1) < 1/K^2`; `K(K-1)/2` pairs; `pi(s_{delta,j}) = delta`. Lemma 3.2(a) in the three
cases `i = 0`, `i' = 0`, both non-zero; (b) with gaps of length one and `Z` finite, infinite or empty. (i), (ii), level function, induction in
Lemma 3.3 including `i = 0`. Prescribed places `0, 4, 6, 9, 12, ...` have distance at least 2. The three kinds of edges, including those for which
the `b`-syllable disappears (`i = 0`, `i + Kj = 0`, `i + j = 0`). Remark 3.4.

**Section 4.** The section `sigma`, `Theta(S) = T`, `n_i` in the kernel, `S` generates. Lemma 4.1: `k_0` is uniform because only finitely many
representatives occur. Maps from right-angled Artin groups and surface groups are well defined. Tits alternative in the form for finitely
generated groups in every characteristic.

**Section 5.** Two applications of Poincaré's theorem; `sA = {f : f(s) = kappa}`; one map `c_*` for infinitely many places. The equivalence of
chromatic recurrence with `chi = infinity` (passage to inverses). The case `T_1` different from the identity. `B` and `b^{-1}B` cover `F`,
`a^k B` is disjoint from `B`. Minimal subsystem of the space of 3-colourings. Proposition 5.1: the sets `{f(1) = f(s)}` are open and closed.
Remark (no fix): the sentence that the result of [Fa] gives no set `R` as in the question is right for a simple reason. If two cells suffice for
`R`, then `Cay(Gamma,R)` is bipartite and has an invariant random 2-colouring by Lemma 2.1(a), (b), so `R` is not a set of measurable recurrence.

**Section 6 (focus).** `F_2` has no involution, so `S` splits into `s_i^{±1}`. The new paths have length `i+2 >= 3`, so `G` is a simple graph.
Degrees: old `4d >= 12`; `x_1` has degree 3, `y` degree 1, all other new vertices degree 2. `|C(g,i)| = i+2` determines `i`. `theta` maps the old
neighbour of `x_1` to the old neighbour of the image, and the old neighbour of `x_{i+1}` likewise, so `theta(g s_i) = theta(g) s_i`, and
`theta = theta(1).` on `Gamma`. The kernel is trivial (pendant vertex). So **every** group of automorphisms is a subgroup of `Gamma`, and the lower
bound holds for every periodic colouring, with no assumption on the group that preserves it. `c(hug) = c(ug)`, uniform measure on `H\Gamma`
under right multiplication. The periodic colouring by the orbits of `ker pi` is proper for all three kinds of edges.

**Section 7 (focus).** Lemma 7.1 for `L = 3` and larger `L`, order of the choices, counterexample with chords (fix 2). Step 1: right-hand Følner
condition, `T = E^r`, Hall's condition for the family indexed by `Gamma x {1,2}`. (A), (B). Step 2: `sum p >= 2` and `sum p <= 1`. Step 3: no loops
because `1` is not in `S`; `L > d` gives an edge to `f(g)`, so the clause cycle is connected to the reference triangle; local finiteness;
connectedness; freeness. Step 4: `u(gs)` and `u(g)` have the two common neighbours `v(g)`; equality with colour T at `x`, F at `x-bar`;
equivariance. Step 5: both kinds of clause gadgets have outer colours T and F. Consequence for amenable groups. The argument of Step 2 applied to
the subshift of [BSS, Definition 4.2] gives `p_G = p_B = 1`, a contradiction, so the statement in the last paragraph is right.

**Section 8 (focus).** Lemma 8.1, sharpness and necessity of `|W| > K`. Theorem 8.2: `4 + 12 = 16` elements; 4-cycle `1, a, a^2, a^3`; exponents
`w - v` in `{±1, ±2, ±3}`; image `{1,2,3}` in `Z/4`; `c_i` in `P` by parity. Theorem 8.3: `|D| = (3^n-1)/2`, `c/(m+1) < 4^{-n}`, fewer than `4^n/2`
pairs, (8.2) for both elements of a pair, the cases `i = 0`, `i + j = 0`; quotient `F x (Z/2)^n`. Theorem 8.4: `8 + (2m-2)` generators, the eight
differences, double counting `sum |X_i| <= 8`, adjacency of `b^{e_n}` and `b^{o_{n'}}`, `kappa` on `Z/10`, tree of cosets, (A) and (B) in all cases.
Remark 8.5: `sum |X_i| <= 6` gives four one-point sets; `m >= 5` is needed for `|W| > 3`.

**Section 9 (focus).** Invariance of `c(g^{-1}y)`; for the limit in Proposition 9.2 only events with finitely many coordinates are used; freeness of
the product action. Passage to balls in finite quotients. **Section 10.** `s_{2,w-v}` with `1 <= w-v <= 5 <= K^3`, six different vertices.

## 5. Literature

Quotations compared with the sources (downloaded, not kept in the repository):

| Claim in the paper | Result |
|---|---|
| Question of Lyons and Schramm in [LN, Section 5] | quotation exact |
| [AL, Question 10.5], planar case `c = 4` | correct; `c` at least the chromatic number, quasi-transitive infinite graph |
| Abért, Question 31; [KM, Problem 6.66], [KM, p. 79], date of [KM] | correct |
| [CKT] bound by the number of generators and equivalence of `Gamma`- and `Aut`-invariance | correct (Corollary 7.4, Proposition 7.6 of the published version) |
| [Fer]: group, seven generators, `chi = 3`, `chi_inv = 4`, Lemmas 2 and 3, DOI | correct; I also checked its proof, it is correct |
| [BM]: Definitions 1.1, 1.2, Theorems 2.4, 2.5, 2.6(a), (c), (d), Question 4.3 C, the guess "yes" | correct, quotation exact (preprint of July 1997) |
| [Be1, p. 55], [Be2, Conjecture 11.5] | correct |
| [AEG, Problem 4.9], definition of periodic (version 3) | correct; see fix 8 |
| [BSS, Section 4], Proposition 4.3 | correct; see fix 9 |
| [CC, Theorem 4.9.2] | correct (read in the second edition; same number in two papers that cite the first edition) |
| [Fa, Theorem 2.7] | correct, version 2 is the current one |
| [KM, Section 6.7, Theorem 6.59], [LN]: `chi_mu` of Bernoulli shifts of `F_n` | correct |

Bibliography: all entries with a DOI were compared with Crossref, the preprints with arXiv, the other addresses were opened. No error found. ([CMT] has
the title "Brooks' theorem ..." in the journal and "Brooks's theorem ..." on arXiv; the paper follows the journal. Crossref gives pp. 1–62 for
[Be1]; other papers and the author's version have 1–61.) Serre, Section I.1.3 (Corollary 1 of Proposition 2) and Section I.4.1 (Theorem 7): read, correct. Not opened: Tits, Følner, Hall (standard statements, used
correctly).

Priority. Searches up to 21 December 2026: arXiv (abstract search for invariant random colourings, periodic colourings, chromatic, measurable
and topological recurrence, non-amenable groups), the lists of works that cite [LN], [BM], [CKT], [CMT] and [AEG] (all years), [CK] (since 2014) and [AL] (since 2022; titles only), general web search, the
repositories that hold [Fer] and [Fa], and 71 later and earlier papers on the first author's page of [BM] and McCutcheon's lecture notes of 1999 (for Question 4.3 C). I found **no earlier or parallel result** on: an unbounded gap or the set of pairs, examples on free, torsion-free or
one-ended groups, Question 4.3 C of [BM], Problem 4.9 of [AEG]. Closest: [Fer]; the preprints of Simon and Tomkowicz (fix 1); L. Waite, "Planar 1-ended graphs can be periodically coloured"
(arXiv:2604.22705), which treats other problems of [AEG]; arXiv:2603.27899, which recalls Bergelson's conjecture as open. Warning for the
authors, no fix: Proposition 4.14 of arXiv:2603.27899 states for all semigroups that topological and chromatic recurrence are equivalent. This
contradicts [BM, Theorem 2.6(c)]; the paper uses the correct statement.

The credit to Ferudun in Section 1.4, Remark 8.5 and the introduction is fair (see fix 13 for the older idea behind it). The acknowledgments sentence is the one prescribed in
`targets/ROLES.md`.

## 6. Computer checks (own code, `code_audit2/`; evidence only)

- `check_free_group.py`: the colouring of Lemma 3.3 evaluated on random elements of `F_2`, with many edges at which a `b`-syllable disappears.
  Theorem 3.1 for (k,K) = (3,3), (3,4), (3,5), (4,4), (4,6), (5,7), (3,8), about 490 000 edges; Theorem 1.4(c), 36 000 edges; Theorem 8.2, 240 000
  edges. No bad edge. Image of `S_{k,K}` in `Z/K` is `{1,...,K-1}`.
- `check_gadgets.py`: Lemma 7.1 for `L = 3, 5, 7` exhaustively, and the counterexample with chords. Section 6 with finite groups in place of `F_2`
  (Z/11, Z/13, S_4, A_5): vertex stabilizers trivial, `chi(G) = max(chi(Cay), 3)`. Section 7 with Z/2, Z/3, Z/4, exhaustively: a family of truth values
  comes from a proper 3-colouring if and only if (A) and (B) hold. With two copies of the group there is no 3-colouring (also Z/5, S_3), with
  one copy there is one, as it must be.
- `check_section8.py`: Lemma 8.1 for small `K`, `|W|`; 200 random actions of `F_2` without fixed points of `S_0`, none 3-colourable; colouring rule of
  Theorem 8.3 for n = 2, 3 and an action on 603 points with m = 64 that is not 3-colourable; Theorem 8.4 for m = 5, 7, 9, 11, 15 (colouring rule,
  number of generators, `kappa`, least number of one-point sets) and random actions on 70, 90 and 140 points, not 4-colourable.
- `check_question4.py`: finite models of the graph in fix 10 (`F_2` replaced by S_4, S_4 x C_2, a subgroup of S_4 x C_5, and A_5; `N` = S_4 or A_5; `phi`
  injective on `T`, not always injective): the edges of the first kind lie in at most 2 triangles, the others in at least `|N|-4`; an automorphism
  that fixes one fibre pointwise is trivial; the graph is 3-colourable whenever the base graph is.

The output of all scripts is in `code_audit2/RESULTS.txt`; every script ends with "ALL OK", total running time under one minute on one core.
