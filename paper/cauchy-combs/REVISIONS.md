Curated by Paata Ivanisvili

# Revisions of paper/cauchy-combs

- Version 1, 30 December 2026, 05:33 PT: first complete version, written directly for all finite positive measures. No earlier version was published. Changes against the target texts: one compactness lemma for both existence proofs; the rules (C1) to (C6) for the lines of a measure are proved once, for arbitrary measures, and this gives the criterion (Theorem 1.7) and a part of Theorem 1.4.
- Version 1.1, 30 December 2026, 06:49 PT: the fixes of two independent paper audits (`AUDIT_paper_1.md` = P1, `AUDIT_paper_2.md` = P2; both ACCEPT WITH FIXES, no fatal and no major issue). 25 replacements. No statement changed except for the clause on the zeros of l in Proposition 12.1 and the letter in (3.3); no number of a section, statement or equation changed.
- Version 1.2, 30 December 2026, 08:31 PT: new Section 13 (Theorem U: canonical embeddings, and when there is only one), five short passages of the abstract and of Section 1, five references. No number of the older text changed. The draft of 07:39 PT had two independent paper audits (`AUDIT_paper_U_1.md` = U1, `AUDIT_paper_U_2.md` = U2; both ACCEPT WITH FIXES, no fatal and no major issue). After them 15 replacements in the draft, among them the new Section 13.9 with two propositions of U2 (read by U1, `READER_merge.md`). No number of the draft changed.

## The replacements of version 1.1, exact texts

1. **abstract** (P1 m2)
   - old: `We characterize the combs that occur by rules for sets that do not cross and by one condition at almost every line that does not end at an atom. For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg.`
   - new: `The combs satisfy rules for sets that do not cross and one condition at almost every line that does not end at an atom, and every such comb without atoms occurs. For measures on a line the combs are the comb-like domains of Melnikov, Poltoratski and Volberg, and the condition extends the one that they found for rectifiable domains.`
2. **Proposition 1.8(c)** (P1 c9)
   - old: `For an atom $x_j$ the integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`
   - new: `Let $x_j$ be an atom. The integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`
3. **1.7, Example (7)** (P1 m1)
   - old: `every measurable way to pair the points of a circle without crossings is realized almost everywhere by the outside of a compact connected set.`
   - new: `every measurable way to pair the points of a circle that preserves length and has no crossings is realized almost everywhere by the outside of a compact connected set.`
4. **1.7, Example (10)** (P1 m4)
   - old: `They have lines, by the symmetry $z\mapsto\overline z$; here $A=\Sm$, and the conditions (iii) and (iv) are empty.`
   - new: `They have lines: a primitive $U+iV$ of $F$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>h(v)\}$, the inverse map together with its reflection $z\mapsto\overline z$ is a system of lines (compare Section~\ref{s:line}), and $h=-\infty$ almost everywhere, because almost every line ends on the support. So $A=\Sm$, and the conditions (iii) and (iv) are empty.`
5. **1.9, combs** (P1 c11)
   - old: `The folded comb was suggested by an anonymous reader of an earlier version of \cite{N054}.`
   - new: `The folded comb was suggested in a review of an earlier version of \cite{N054} within the same project.`
6. **1.9, weldings** (P1 m5)
   - old: `and the complement of the image can be any full continuum.`
   - new: `and the complement of the image can contain an arbitrary full continuum \cite[Theorem~1.3]{Glue}.`
7. **1.10, (Q4)** (P2 I-2)
   - old: `This follows from a structure theorem of Tolsa \cite[Theorem~1.3]{To}, see also \cite[Theorem~2]{S},`
   - new: `At $\nu$-almost every point $x$ without mass $C(\nu)$ exists, so $\sup_{\eps>0}\bigl|\int_{|x-w|>\eps}\frac{d\nu(w)}{x-w}\bigr|<\infty$, and the claim follows from a structure theorem of Tolsa \cite[Theorem~1.1]{To}, see also \cite[Theorem~2]{S},`
8. **proof of Lemma 1.12** (P2 I-7c)
   - old: `The measures $\nu_\rho(A)=\rho^{-1}\nu(x+\rho A)$ converge`
   - new: `The measures $\nu_\rho(E)=\rho^{-1}\nu(x+\rho E)$ converge`
9. **proof of Lemma 1.12** (P1 c1)
   - old: `converges in $L^1(B(0,K))$ to $\pm\pi g(x)n$ on the two sides of $\R l$,`
   - new: `converges in $L^1(B(0,K))$ to $\pi g(x)n$ on the two sides of $\R l$,`
10. **proof of Lemma 3.1** (P2 I-7a)
   - old: `Let $A_i$ be the set of all $v\in\Sm_1$ with $C_u(v)=C^i$ up to a null set. The sets $A_i$ cover almost all of $\{H<u\}$. For almost every $w\in C^i$ we have $C_u(w)=C^i$, so $C^i\subset A_i$ up to a null set. Conversely $J(v,w)<u$ for almost all $(v,w)\in A_i\times C^i$. So for almost every $w\in C^i$ almost all of $A_i$ lies in $C_u(w)$, which is $C^i$. Hence $A_i=C^i$ up to a null set,`
   - new: `Let $V_i$ be the set of all $v\in\Sm_1$ with $C_u(v)=C^i$ up to a null set. The sets $V_i$ cover almost all of $\{H<u\}$. For almost every $w\in C^i$ we have $C_u(w)=C^i$, so $C^i\subset V_i$ up to a null set. Conversely $J(v,w)<u$ for almost all $(v,w)\in V_i\times C^i$. So for almost every $w\in C^i$ almost all of $V_i$ lies in $C_u(w)$, which is $C^i$. Hence $V_i=C^i$ up to a null set,`
11. **Lemma 3.4, (3.3)** (P1 c2 = P2 I-7b)
   - old: `\iint_{A}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(A)}\varphi\,dA\qquad\text{for measurable $A\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`
   - new: `\iint_{S}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(S)}\varphi\,dA\qquad\text{for measurable $S\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`
12. **proof of Lemma 3.9** (P1 c3 = P2 I-4)
   - old: `We consider levels $u$ for which $\{U=u\}$ has area $0$, Proposition`
   - new: `We consider levels $u$ for which $\{U=u\}$ has area $0$, $\{H=u\}$ has length $0$, Proposition`
13. **Proposition 4.4(iii)** (P1 c4)
   - old: `By (i) and (ii) $a(v)$ is unique; so the map $a$ is measurable.`
   - new: `By (i) and (ii) $a(v)$ is unique. So the graph of $a$ is a measurable set, and $a$ is measurable.`
14. **6.2, choice of delta** (P2 opt. 2)
   - old: `We choose $\delta$ such that $(N+1)\delta'\le\frac{\eps a}{100}$.`
   - new: `We choose $\delta\le\frac1{10}$ such that $(N+1)\delta'\le\frac{\eps a}{100}$.`
15. **Lemma 6.3, (T0)** (P1 c5)
   - old: `By \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`
   - new: `Since $V'\cap A=\varnothing$, by \eqref{eq:atomsets} the part of $V'$ in the sets $\{e_n=x_j\}$, $j\le j_k$, has a measure that tends to $0$. So by \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`
16. **7.1** (P1 c6)
   - old: `are at most the integral of $|F\cdot\mathbf n|$, where $F\cdot\mathbf n$ is the component of $\nabla U$ in the direction normal to the segments.`
   - new: `are at most the integral of $|\nabla U\cdot\mathbf n|$, where $\mathbf n$ is the unit normal of the segments.`
17. **8.2** (P1 m3)
   - old: `consists of $2N$ points $q_1,\dots,q_{2N}$ of $\Sm$ in the positive order, an involution`
   - new: `consists of $2N$ points $0\le q_1<\dots<q_{2N}<2\pi m$ of $\Sm=\R/2\pi m\Z$, an involution`
18. **9.2** (P1 c7 = P2 I-5)
   - old: `By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.`
   - new: `By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself up to a null set.`
19. **9.4, end of the proof of Theorem 1.5(b)** (P2 I-3)
   - old: `So \eqref{eq:Crho} holds for $\nu$-almost every $x$ without mass.`
   - new: `So \eqref{eq:Crho} holds for $\nu$-almost every $x$ without mass. At an atom it holds, too, because $\rho\,C_\rho(x)\to0$ as $\rho\to0$ for every $x\in\C$, by dominated convergence.`
20. **10.1, proof of Corollary 1.9** (P2 I-1)
   - old: `By (E1), (E2) and (E3) $Z$ is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies`
   - new: `By Proposition~\ref{prop:lines0}(b) $Z$ is bounded on $\{B<u<u_1\}$ for every $u_1$, so by (E1), (E2) and (E3) it is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies`
21. **12.2** (P2 opt. 3)
   - old: `Then (T) holds, because $J(v,w)=H(v)$ for $w$ near $v$.`
   - new: `The finite combs of Section~\ref{ss:finite} are finite in this sense. Then (T) holds, because $J(v,w)=H(v)$ for $w$ near $v$.`
22. **Proposition 12.1** (P1 c8 = P2 I-6)
   - old: `The numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`
   - new: `If the zeros of the lengths $l$ on the atoms are fixed, the numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`
23. **12.3, (C3)** (P2 opt. 5)
   - old: `(C3) holds because the components are disjoint intervals.`
   - new: `(C3) holds because the components are disjoint intervals and the pairs in one component are nested.`
24. **references, [Arc]** (P1 c10a)
   - old: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2, 2026.`
   - new: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2.1, 2026.`
25. **references, [Glue]** (P1 c10b)
   - old: `gluing data, hidden continua and typical solutions}, companion preprint, 2026.`
   - new: `gluing data, hidden continua and typical solutions}, companion preprint, version~1.1, 2026.`

## The changes of version 1.2, exact texts (draft of 07:39 PT against version 1.1; corrections after the audits: last section)

1. **Abstract** (one sentence added after an unchanged one)
   - old: `In general it does not.`
   - new: `In general it does not. For compact support two linear minimum problems on the comb decide whether it has only one embedding up to similarities.`
2. **Section 1.8, first paragraph** (one sentence taken out; it stands, with its reference, in the new paragraph)
   - old: `If one measure with a given comb lies on a closed connected set of locally finite length, the embedding is unique up to maps $z\mapsto az+b$. In general there can be infinitely many; for combs that are glued along locally finitely many arcs the uniqueness is a question of removable sets \cite[Theorem~1.5]{Glue}.`
   - new: `In general there can be infinitely many; for combs that are glued along locally finitely many arcs the uniqueness is a question of removable sets \cite[Theorem~1.5]{Glue}.`
3. **Section 1.8, end** (new paragraph)
   - old: `(nothing)`
   - new: `\emph{How many embeddings?} If one measure with a given comb lies on a closed connected set of locally finite length, the embedding is unique up to maps $z\mapsto az+b$, by Step~4 in Section~\ref{ss:gamma}. For combs of solutions with compact support Section~\ref{s:canonical} gives an exact answer. Two linear minimum problems on the comb, in which no measure occurs, give two canonical embeddings $P$ and $Q$. The embedding is unique if and only if $P=Q$, and if $P\ne Q$, there are uncountably many solutions off their atoms with this comb, no two of which are images of each other under maps $z\mapsto az+b$ (Theorem~\ref{thm:U}). If the support is not compact, we have only a sufficient condition (Proposition~\ref{prop:Ue}). We do not describe all embeddings of a comb with $P\ne Q$.`
4. **Section 1.9, last sentence** (one theorem added to the list)
   - old: `We know of no earlier statement of Theorems~\ref{thm:A}, \ref{thm:B}, \ref{thm:C} and~\ref{thm:D}; our searches were short.`
   - new: `We know of no earlier statement of Theorems~\ref{thm:A}, \ref{thm:B}, \ref{thm:C}, \ref{thm:D} and~\ref{thm:U}; our searches were short.`
5. **Section 1.10, plan** (one sentence added after an unchanged one)
   - old: `Theorem~\ref{thm:C}, Proposition~\ref{prop:size} and Corollary~\ref{cor:compact} are proved in Section~\ref{s:samecomb}, Corollary~\ref{cor:line} in Section~\ref{s:line}, and Proposition~\ref{prop:balance} in Section~\ref{s:balance}.`
   - new: `the same sentence, and then: Section~\ref{s:canonical} constructs canonical embeddings by linear minimum problems and decides when a comb with bounded $J$ has only one embedding up to maps $z\mapsto az+b$; it also has a second proof that such a comb has an embedding.`
6. **Section 13**, new, pages 39 to 46: between the end of Section 12 and the Acknowledgments.
7. **References**, three new entries: [ILRS], [Sch], [VG].

## The replacements in the draft of version 1.2 after the two audits, exact texts

1. **1.8** (U1 c2 = U2 issue 4)
   - old: `The embedding is unique if and only if $P=Q$, and if $P\ne Q$,`
   - new: `The embedding is unique up to maps $z\mapsto az+b$ if and only if $P=Q$, and if $P\ne Q$,`
2. **1.8** (U2 issue 2)
   - old: `If the support is not compact, we have only a sufficient condition (Proposition~\ref{prop:Ue}).`
   - new: `If the support is not compact, we have only sufficient conditions, the one at the beginning of this paragraph and Proposition~\ref{prop:Ue}.`
3. **13, first paragraph** (U1 c1 = U2 issue 3)
   - old: `we show that every folded comb whose function $J$ is bounded from above has embeddings that are given by linear minimum problems on the comb, and that these problems decide whether the comb has other embeddings.`
   - new: `we show that every folded comb with (T0) whose function $J$ is bounded from above has embeddings that are given by linear minimum problems on the comb, and that these problems decide whether there is only one embedding up to maps $z\mapsto az+b$.`
4. **13.1** (U2 issue 5)
   - old: `For every embedding $Z$ exactly one of the maps $aZ+b$ is normalized.`
   - new: `For every embedding $Z$ exactly one of the maps $aZ+b$ is normalized. The set $Z(\Omega)$ is defined up to a null set, see the beginning of Section~\ref{ss:Uprep}.`
5. **13.5** (U1 m1 = U2 issue 1)
   - old: `If $J$ is not bounded, there is no level with only one class, and we have only a sufficient condition for uniqueness.`
   - new: `If $J$ is not bounded, $\Sm$ is not a class of any level, and we have only sufficient conditions for uniqueness: Step~4 in Section~\ref{ss:gamma}, and Proposition~\ref{prop:Ue} below.`
6. **proof of Proposition 13.6, Step 2** (U2 3.1)
   - old: `The proof of Lemma~\ref{lem:compose}(a) shows that $\varphi(Z)\in\mathcal W$.`
   - new: `The proof of Lemma~\ref{lem:compose}(a) shows that $\varphi(Z)\in\mathcal W$; (W3) follows from (E3), because $\varphi$ has compact support.`
7. **13.7(1)** (U2 3.4)
   - old: `If its capacity is $0$, we do not know whether $s=0$.`
   - new: `If its capacity is $0$, both cases occur: $s=0$ if the set is finite, and by Proposition~\ref{prop:capzero} there is a set of capacity $0$ with $s>0$.`
8. **13.7(2)** (U1 o2 = U2 3.2, and U2 3.3)
   - old: `We know the embeddings $P^t$. By \eqref{eq:extremal} every normalized embedding $Z$ satisfies $\Re a_1(Q)\le\Re a_1(Z)\le\Re a_1(P)$.`
   - new: `We know the embeddings $P^t$ and, by Proposition~\ref{prop:disc}, the embeddings $\frac12(P+Q)+\frac\lambda2(P-Q)$ with $|\lambda|<1$. By the same proposition the numbers $a_1(Z)$ of all normalized embeddings form a closed disc of radius $\frac s2$.`
9. **13.8, credits** (U1 m2)
   - old: `$P$ and $Q$ are the horizontal and the vertical slit map of Koebe, Gr\"otzsch and de Possel, $s$ is the span`
   - new: `The way from a minimum problem for the real part over the conjugate function to a conformal map onto a slit domain, as in Section~\ref{ss:Ua}, is due to Hilbert \cite{Hil}, and Courant \cite{Cou} carried it out for all surfaces of this kind. $P$ and $Q$ are the horizontal and the vertical slit map, see also Koebe, Gr\"otzsch and de Possel, $s$ is the span`
10. **13.8, credits** (U1 m2)
   - old: `Short searches found no version of Theorem~\ref{thm:U} for measurable combs, and no construction of the embedding of a folded circle directly from Dirichlet's principle.`
   - new: `Short searches found no version of Theorem~\ref{thm:U}, and no construction of an embedding by Dirichlet's principle, for combs that are only measurable.`
11. **13.8, omitted area** (U2 3.3)
   - old: `For plane domains this bound is classical, see \cite{Sch}.`
   - new: `For plane domains this bound is classical, see \cite{Sch} and \cite[Section~3]{AB}.`
12. **13.8, omitted area** (U2 3.3)
   - old: `and the first two terms are together at least $\frac12\|P_u-Q_u\|^2=\pi s$.`
   - new: `and the first two terms are together at least $\frac12\|P_u-Q_u\|^2=\pi s$. By Proposition~\ref{prop:disc} equality holds for $Z=\frac12(P+Q)$.`
13. **13.9, new** (U2 3.3, 3.4): new text before the Acknowledgments, see `main.tex`, Section 13.9 (Propositions 13.8 and 13.9).
14. **references** (U1 m2)
   - old: `\bibitem[EY]{EY}`
   - new: `\bibitem[Cou]{Cou} R.~Courant, \emph{\"Uber die Anwendung des Dirichletschen Prinzipes auf die Probleme der konformen Abbildung}, Math. Ann. \textbf{71} (1911), 145--183. / \bibitem[EY]{EY}`
15. **references** (U1 m2)
   - old: `\bibitem[H\"o]{Ho}`
   - new: `\bibitem[Hil]{Hil} D.~Hilbert, \emph{Zur Theorie der konformen Abbildung}, Nachr. Ges. Wiss. G\"ottingen, Math.-Phys. Kl. (1909), 314--323. / \bibitem[H\"o]{Ho}`
