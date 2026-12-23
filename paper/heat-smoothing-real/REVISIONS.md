Curated by Paata Ivanisvili

# Revisions — paper/heat-smoothing-real

The history of versions 1 and 2 (with their audits and revisions 1 and 2) is in `STATUS.md`. This file starts with version 2.1.

## Reference (18:27 PT, 22 December 2026)

Bibliography entry [HI26]: one sentence added, which names arXiv:2612.36345 (22 December 2026), the newer text of the same authors on the counterexamples for 1 < p < 2. Nothing else changed. `main.tex` md5 bb25d27a5017a1895a2a7536bc42a570.

## Version 2.1 (22:32 PT, 21 December 2026): status sentences

Reason: two preprints were checked independently twice in this project (`catalog/recheck/sweep2_G.md`, block N213; `catalog/recheck/second_check_N213.md`): Heilman–Ivanisvili
(18 November 2026; the conjecture and its weak form are false for 1 < p < 2) and Cortooms (17 December 2026; the rate c_p·d/(log d)² for p ≥ 2). The same checks showed that one
sentence of the paper was wrong: (C1) is not "a priori stronger" than (W), because of tensor powers. No theorem, proof, number or label changed. Twelve places of `main.tex` differ from version 2, revision 2.

1. Abstract.
   - Old: "It is open for $p>2$; for $1<p<2$ a 2026 note, not journal-refereed, claims that it fails, with examples at levels $d=o(n)$."
   - New: "For $1<p<2$ it is false (Heilman and Ivanisvili, 2026 preprint), with examples at levels $d=o(n)$. For $p>2$ it is open; the rate $c_pd/(\log d)^2$ in place of $cd$ is known (Cortooms, 2026 preprint)."
2. §1.2, linear Bernstein–Markov inequality. Old: "for $1<p<2$ it is claimed false in \cite{HI26} (see below)". New: "for $1<p<2$ it is false \cite{HI26} (see below)".
3. §1.2, end.
   - Old: "For $1<p<2$, a note of Heilman and Ivanisvili \cite{HI26}, dated 18 November 2026, claims that the dimension-free Markov--Bernstein inequalities and the heat smoothing conjecture fail on the cube, already for real functions; its examples have levels $d$ with $d/n\to0$. The note is not journal-refereed, and we have not checked its proofs. Its claim concerns only $1<p<2$: …"
   - New: "For $1<p<2$, Heilman and Ivanisvili \cite{HI26} (preprint of 18 November 2026) show that the dimension-free Markov--Bernstein inequalities and the heat smoothing conjecture, also in its weak form, fail on the cube, already for real functions; their examples have levels $d$ with $d/n\to0$. For $p\ge2$, Cortooms \cite[Theorem~1]{Cort26} (preprint of 17 December 2026) proves $\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p$ on $\cT^n_d$ with $\lambda=\frac{p-1}{256p^2}\,d/(1+\lfloor\log_2d\rfloor)^2$, that is, (C1) up to a factor $(\log d)^2$. Neither preprint is refereed. The proofs of these two results on tail functions were checked independently twice in this project, the part of \cite{HI26} on low degrees once; the curator of this paper is a co-author of \cite{HI26}. The result of \cite{HI26} concerns only $1<p<2$: …"
4. §1.3, paragraph after Theorem A (**the wrong sentence**).
   - Old: "Only (C1) is a priori stronger than (W). The next results show that it is not stronger on levels proportional to $n$."
   - New: "The form (C1) is not stronger than (C2) either: if (C2) holds for all $n\ge d\ge1$, apply it to the function $f(x^1)\cdots f(x^m)$ in $\cT^{nm}_{md}$ and take $m$-th roots; as $m\to\infty$, the constant $C$ becomes $1$, with the same $c$. So for each fixed $p$ the forms (W), (C1) and (C2) are equivalent. The next results relate them to a Bernstein inequality on levels proportional to $n$."
5. §1.5, first paragraph. Old: "remain open. For $1<p<2$ they are claimed false in \cite{HI26}". New: "remain open; they are known up to the factor $(\log d)^2$ of \cite{Cort26}. For $1<p<2$ they are false \cite{HI26}".
6. §1.5, after Problem 1.3. Old: "claimed false for $1<p<2$". New: "false for $1<p<2$".
7. §1.6, list of changes of version 2. Old: "the claim of \cite{HI26}". New: "the preprint \cite{HI26}".
8. Remark 4.2. Old: "… makes Theorem~C useless, and whether (W) implies (C1) there is open." New: "… makes Theorem~C useless. There (W), assumed for all $n\ge d\ge1$, implies (C1) through Theorem~A and the tensor powers in the paragraph after it."
9. §9.6. Old: "Neither form conflicts with the claim of \cite{HI26}". New: "… with the result of \cite{HI26}".
10. §10, after Problem 10.2. Old: "For $1<p<2$ the note \cite{HI26} claims a negative answer to Problem~10.2." New: "For $1<p<2$ the answer to Problem~10.2 is negative \cite{HI26}."
11. Bibliography, [HI26]: "note, 18 November 2026 (not journal-refereed)" became "preprint, 18 November 2026 (posted on the web page of the second author; not refereed; automated assistance disclosed by the authors)".
12. Bibliography: new entry [Cort26].

Left unchanged: the quotation of the source, the numerical statements of §10 (they describe computations for n ≤ 1600), and the acknowledgment line.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 19 pages, metadata unchanged.
md5: `main.tex` 6b593fb6feda8ff5c9f11c20fea37399, `main.pdf` bc6fb584ae928e149f4a4ad4798f88ac.
