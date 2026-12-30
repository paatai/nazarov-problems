Curated by Paata Ivanisvili

# Revisions: paper/triangle-dissection

## Version 1.3 (15:10 PT, 29 December 2026): every multiple of 3 is admissible (others); the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 3 (N230).

1. version line (line 43 of the text before)
   Old:
```tex
\date{Version 1.2, 22 December 2026}
```
   New:
```tex
\date{Version 1.3, 29 December 2026}
```

2. abstract (line 49 of the text before)
   Old:
```tex
is known to contain $k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2$ for all $k\ge1$,
```
   New:
```tex
is known to contain $k^2,2k^2,5k^2,10k^2$ for all $k\ge1$, every multiple of $3$ (public texts of others of 27~December 2026, not refereed, one of them checked by a proof assistant),
```

3. Section 1.2, known elements of S (line 81 of the text before)
   Old:
```tex
S\supseteq\{k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2:k\ge1\}\cup\{7j^2:j\ge36\},
```
   New:
```tex
S\supseteq\{k^2,2k^2,5k^2,10k^2,3k:k\ge1\}\cup\{7j^2:j\ge36\},
```

4. Section 1.2, known elements of S (line 83 of the text before)
   Inserted after
```tex
together with Laczkovich's multiples.
```
   the text
```tex
 That $3k\in S$ for every $k$ was proved in December 2026, in two unrefereed manuscripts of the account yingqi-z20 \cite{Lib} and, with other arrays of triangles and checked by a proof assistant, by the account dtq1997 \cite{DTQ} (note added on 29~December 2026). The pieces are finite unions of triangles, in general not connected. So $21\in S$, although $\Fb(7,21)=\emptyset$ by Theorem~\ref{thmA}(d).
```

5. new reference (line 364 of the text before)
   Inserted before
```tex
\bibitem[Fer26]{Fer}
```
   the text
```tex
\bibitem[DTQ26]{DTQ} dtq1997 (name of the account), \emph{Congruent dissections of polygons}, 27~December 2026, \url{https://github.com/dtq1997/polygon-dissection}, commit f634e4a2; the proof was checked by a proof assistant according to the author.
```

6. new reference (line 392 of the text before)
   Inserted before
```tex
\end{thebibliography}
```
   the text
```tex
\bibitem[YZ26]{Lib} yingqi-z20 (name of the account), \emph{Dividing an equilateral triangle into $3q$ congruent parts, and all multiples of $3$} and \emph{An equilateral triangle can be divided into $3$ times any positive integer of congruent parts} (in Chinese; titles translated), unrefereed manuscripts, 27~December 2026, \url{https://github.com/yingqi-z20/congruent-polygon-dissections}, commit 3aafb5bd.
```

md5 before: `main.tex` 4c02451175831faf79ce2b1b25658430; after: `main.tex` 8272b3f61c3911aa26d5fa78b7bb3b46, `main.pdf` 1a408fe8d32f18be28f29094454b8598, 10 pages. Every old string occurred exactly once.

## Version 1.2 (03:09 PT, 22 December 2026): five congruent convex pieces are impossible (He); a withdrawn reference; the paper stays FINAL

Reason: Z. He, *No equilateral triangle splits into five congruent convex pieces*, version 1.0, 10 December 2026, 7 pp. (unrefereed; DOI 10.5281/zenodo.25035492, record removed from the repository, text on the author's site). The finite computation in it was repeated by this project with an independent exact program (`catalog/recheck/sweep3_F.md`, Section 2.1; `catalog/recheck/code_N230_five/`). The old sentence "No impossibility result is known for polygonal or disconnected pieces" is no longer correct. The paper [Bee26] was withdrawn by its author on 24 September 2026 ("Lemma 9 is not correct as stated. The theorem has meantime been proved by Vico Bonfioli").

1. Section 1.2, last item on triangular pieces. Old: "See \cite{Bee26} for isosceles triangles." New: "The same statement for isosceles triangles was announced in \cite{Bee26}; that paper was withdrawn on 24~September 2026, with a reference to a proof by Bonfioli \cite{Bon26}."
2. Section 1.2, last sentence. Old: "No impossibility result is known for polygonal or disconnected pieces." New: "No integer is known to lie outside~$S$. Besides the results for triangular pieces and for pieces made of grid cells one impossibility result is known: according to an unrefereed manuscript of He \cite{He26} (10~December 2026), $\Delta$ cannot be cut into $5$ congruent convex pieces."
3. Bibliography, new entries [Bon26] (V. Bonfioli, DOI 10.5281/zenodo.23400433) and [He26] (Z. He, with the address of the text).
4. Version line "Version 1.2, 22 December 2026" on the first page.

No theorem, proof or number of a statement changed. The number 5 stays admissible, because pieces may be disconnected; 7 is not touched. **The new sentences were not read by the paper auditors.**

md5: `main.tex` 7744ab67955ba885e2668c7befa7606c, `main.pdf` 2fbc027948bad3d91568f1d4f004d60b (10 pages). Version 1.1: `main.tex` d9dcbc7230cb5cc8b6f72803004cb328, `main.pdf` e3bf0682412872b2c174098c316c5438. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.1 (01:01 PT, 22 December 2026): one credit added (Ferudun, OEIS A397706); the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N230.

1. Section 1.4, paragraph "Credits and novelty". Old: "Theorem~\ref{thmA} is new as far as we can tell; Dam\'asdi" New: "For connected pieces, parts (a) and~(c) of Theorem~\ref{thmA} are contained in an earlier computation of Ferudun \cite{Fer} (29~September 2026), who counted the tilings of $\Delta_n$ by $n$ polyiamonds that are images of each other under $G$; there are none for $n=7$ and $n=11$. Otherwise Theorem~\ref{thmA} is new as far as we can tell; Dam\'asdi"
2. Bibliography, new entry [Fer26]. Old: "\bibitem[FLPT24]{FLPT}" New: "\bibitem[Fer26]{Fer} A.~Ferudun, sequence A397706 in the On-Line Encyclopedia of Integer Sequences, 29~September 2026, \url{https://oeis.org/A397706}.

\bibitem[FLPT24]{FLPT}"
3. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
4. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` d9dcbc7230cb5cc8b6f72803004cb328, `main.pdf` e3bf0682412872b2c174098c316c5438. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## 22 December 2026, 22:48 PT: outdated status sentences corrected; the paper stays FINAL

1. Section 1.2, last item. Old: "Besides the results for triangular pieces and for pieces made of grid cells one impossibility result is known: according to an unrefereed manuscript of He \cite{He26} (10~December 2026), $\Delta$ cannot be cut into $5$ congruent convex pieces." New: "Besides the results for triangular pieces and for pieces made of grid cells, impossibility results are known for convex pieces: if $p\ge5$ is a prime number, then $\Delta$ cannot be cut into $p$ or into $2p$ congruent convex pieces \cite[Theorem~2]{CCP}; for $5$ pieces this is due to He \cite{He26} (unrefereed manuscript, 10~December 2026). So $7,11,13,14,17,19$ are impossible with convex pieces."
2. Bibliography, new entry. New: "\bibitem[CCP]{CCP} Curated by Paata Ivanisvili, \emph{Dividing an equilateral triangle into congruent convex pieces}, companion preprint, 2026."

No theorem, proof or number of a statement changed. The numbers 7, 11, 13, 14, 17, 19 stay undecided for the question of the paper, in which the pieces need not be convex. The new sentences were not read by the paper auditors.

md5: `main.tex` 4c02451175831faf79ce2b1b25658430 (before: 7744ab67955ba885e2668c7befa7606c), `main.pdf` 508ea764ba16c7b77301265c186b58b3 (before: 2fbc027948bad3d91568f1d4f004d60b), 10 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The texts of the old and the new PDF were compared word by word.
