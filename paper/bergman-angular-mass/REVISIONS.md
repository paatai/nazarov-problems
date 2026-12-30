Curated by Paata Ivanisvili

# Revisions: paper/bergman-angular-mass

**30 December 2026, 14:17 PT: the legend of the marks.** Section 1.4 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, Sections 3 to 5, S10 and the confirmation round; audit 2: "all checked"), and since then no new one was added. Old: `statements marked \newinpaper{} are new in this write-up and await audit;` New: `statements marked \newinpaper{} are new in this write-up (they were checked by the audits of this paper);` No other change. `main.tex` md5 `18933d755a8b7bc4f48489f9726b7d2f` (before: `9d58e6148cee8576c48f1d730feacb55`), `main.pdf` md5 `560da734a9b4e65ab394789a9799bcfe` (changes with every build), 12 pages as before.

## Version 1.3 (15:19 PT, 29 December 2026): dead link marked; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 20.

1. version line (line 43 of the text before)
   Old:
```tex
\date{Version 1.2, 22 December 2026}
```
   New:
```tex
\date{Version 1.3, 29 December 2026}
```

2. reference: the public repository is no longer accessible (line 444 of the text before)
   Old:
```tex
file \nolinkurl{ortel-smith-bergman-angular-mass.md}.
```
   New:
```tex
file \nolinkurl{ortel-smith-bergman-angular-mass.md} (no longer public on 29~December 2026).
```

md5 before: `main.tex` db4fb55a0dc82b5713ed6b6c29ed3ded; after: `main.tex` 9d58e6148cee8576c48f1d730feacb55, `main.pdf` 8cd47ba69a03230051cb05c3a4cd63f7, 12 pages. Every old string occurred exactly once.

## Version 1.2 (17:03 PT, 22 December 2026): credit for the first answer to the Question; the paper stays FINAL

Reason: `catalog/recheck/sweep5_B.md`, Section 3.1; `catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `The question has been answered since, in the affirmative, for every sector (see the note in Section~\ref{sec:open}).
\end{abstract}`
   - New: `The question has been answered since, in the affirmative, for every sector, first by A.~V\'azquez Velasco on 18~December 2026 (see the note in Section~\ref{sec:open}).
\end{abstract}`
3. Section 1.1, after the Question.
   - Old: `The Question was open when this paper was written. The answer is yes \cite[Theorem~1]{Iv26}; see the note in Section~\ref{sec:open}.`
   - New: `The Question was open when this paper was written. The answer is yes, as was first proved by V\'azquez Velasco \cite{Vaz26}; another proof is in \cite{Iv26}. See the note in Section~\ref{sec:open}.`
4. Section 7, note at the end.
   - Old: `\emph{Note added in version~1.1 (December 2026).} The answer to the Question is yes: $\delta(\eps)>0$ for every $\eps\in(0,\pi)$ \cite[Theorem~1]{Iv26}. By Proposition~\ref{prop:halfplane}(b) the answer to Problem~\ref{prob:L} is yes, too. The conjecture of Ortel and Smith quoted in Section~\ref{sec:known} follows \cite[Corollary~3]{Iv26}. The proof there gives no explicit value of $\delta(\eps)$; so the explicit bounds of Theorem~\ref{thm2} are not contained in it.`
   - New: `\emph{Note added in version~1.1 and corrected in version~1.2 (December 2026).} The answer to the Question is yes: $\delta(\eps)>0$ for every $\eps\in(0,\pi)$. This was first proved by V\'azquez Velasco \cite{Vaz26} (public text of 18~December 2026, not refereed), who also deduced the conjecture of Ortel and Smith quoted in Section~\ref{sec:known}. Another proof, found independently three days later, is in \cite[Theorem~1]{Iv26}. By Proposition~\ref{prop:halfplane}(b) the answer to Problem~\ref{prob:L} is yes, too. Neither proof gives an explicit value of $\delta(\eps)$; so the explicit bounds of Theorem~\ref{thm2} are not contained in these texts.`
5. Bibliography, new entry [Vaz26].
   - Old: `no.~2, 498--502, doi:10.1090/S0002-9939-1988-0962819-2.

\end{thebibliography}`
   - New: `no.~2, 498--502, doi:10.1090/S0002-9939-1988-0962819-2.

\bibitem[Vaz26]{Vaz26} A.~V\'azquez Velasco, \emph{The Ortel--Smith angular mass conjecture for the Bergman space}, public text (not refereed; automated assistance disclosed by the author), 18~December 2026, 05:47~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop}, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/28440f42b028534dbdfe44bb82d70b2729019552/research/major-open-problems-2026-12-16/analysis/ortel-smith-bergman-angular-mass.md}{commit 28440f42b0}, file \nolinkurl{ortel-smith-bergman-angular-mass.md}.

\end{thebibliography}`

No theorem, proof or number of a statement changed.

md5: `main.tex` db4fb55a0dc82b5713ed6b6c29ed3ded, `main.pdf` 5aebe9b3ebb7a92ff33d972513087706 (version 1.1: 9fe749ffc4b53bb34a7482da0e6eaeee, a630f1bd845ce5b3ffbdc4c14472a5b3). 12 pages, as before. Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull boxes; two slightly underfull lines in the list of programs in Section 9, the same as before. No git command that writes was run.

## Version 1.1 (01:34 PT, 22 December 2026): the Question of the paper is answered; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 5 (search of the other papers); `targets/bergman-angular-mass-2/AUDIT.md`; sheet N062; paper `bergman-angular-mass-sectors`.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Abstract, last sentences.
   - Old: `These improvements are incremental, and the question remains open for every $\eps\le83.69^\circ$. Numerical experiments, which are evidence only, do not decide whether $\delta(\eps)$ vanishes.`
   - New: `These improvements are incremental, and they leave the question open for every $\eps\le83.69^\circ$; numerical experiments, which are evidence only, did not decide whether $\delta(\eps)$ vanishes. The question has been answered since, in the affirmative, for every sector (see the note in Section~\ref{sec:open}).`
3. Section 1.1, after the Question.
   - Old: `\end{question*}
The function $f(z)=z$ gives`
   - New: `\end{question*}
The Question was open when this paper was written. The answer is yes \cite[Theorem~1]{Iv26}; see the note in Section~\ref{sec:open}. The function $f(z)=z$ gives`
4. Section 7, first sentence.
   - Old: `The Question remains open for $\eps\le\eps_C=83.6968975\ldots^\circ$,`
   - New: `The results of this paper leave the Question open for $\eps\le\eps_C=83.6968975\ldots^\circ$,`
5. Section 7, note at the end.
   - Old: `and only affects the range of Theorem~\ref{thm2}.`
   - New: `and only affects the range of Theorem~\ref{thm2}.

\emph{Note added in version~1.1 (December 2026).} The answer to the Question is yes: $\delta(\eps)>0$ for every $\eps\in(0,\pi)$ \cite[Theorem~1]{Iv26}. By Proposition~\ref{prop:halfplane}(b) the answer to Problem~\ref{prob:L} is yes, too. The conjecture of Ortel and Smith quoted in Section~\ref{sec:known} follows \cite[Corollary~3]{Iv26}. The proof there gives no explicit value of $\delta(\eps)$; so the explicit bounds of Theorem~\ref{thm2} are not contained in it.`
6. Bibliography, new entry [Iv26].
   - Old: `\bibitem[Liu15]{Liu15}`
   - New: `\bibitem[Iv26]{Iv26} Curated by Paata Ivanisvili, \emph{The Marshall--Smith inequality for Bergman functions without univalence}, preprint, 2026.

\bibitem[Liu15]{Liu15}`
7. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`
8. (01:41 PT) Section 1.4, last sentence on the literature search.
   - Old: `None of them treats non-univalent $f$, states an explicit range of sectors, or improves $C_0<7$.`
   - New: `As far as we saw, none of them states an explicit range of sectors or improves $C_0<7$. Two results of P\'erez-Gonz\'alez and Ramos Fern\'andez for functions that are not univalent were missed in version~1; they are described in \cite[Section~1.3]{Iv26}.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 9fe749ffc4b53bb34a7482da0e6eaeee, `main.pdf` a630f1bd845ce5b3ffbdc4c14472a5b3 (before item 8: cf5b481513b24cc4bb4581ed39f45e4b, df39acf2cdfda6b14cced67e166e1426). Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; two slightly underfull lines in the list of programs in Section 9, the same as in version 1; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
