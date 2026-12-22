Curated by Paata Ivanisvili

# Revisions: paper/rademacher-fourier-exponent-two

## Version 2.0 (04:33 PT, 22 December 2026): Theorem 3 and Section 7 on series with Hadamard gaps

Reason: order of the coordinator of 22 December 2026; `targets/hadamard-log-power/AUDIT.md` (hostile audit A and blind reconstruction B: valid). The basis is `main_with_theorem3.tex` (md5 23d15c3d54a00f0c61123b14f06d6eac), that is, draft 1 with all fixes of both audits. "Old" is version 1.1.

1. Title and `pdftitle`.
   - Old: `The sharp exponent in the distributional inequality for Rademacher Fourier series`
   - New: `The sharp exponent in the distributional inequality for Rademacher Fourier series and for series with Hadamard gaps`
   - Running title. Old: `The sharp exponent for Rademacher Fourier series`. New: `The sharp exponent for Rademacher Fourier series and Hadamard gaps`
2. Version line. Old: `Version 1.1, 22 December 2026`. New: `Version 2.0, 22 December 2026`. The layout command `\enlargethispage{3pt}` of version 1.1 is not needed any more.
3. Abstract, new after "Both results are sharp up to the value of $C$.":
   - `The proof also gives the power $2$, in place of Nazarov's power $10$, for functions on the circle whose Fourier series have Hadamard gaps and for all subsets of the circle of positive measure. For the frequencies $2^k$ this power is optimal, even for arcs.`
   - Key words: `lacunary series` added.
4. Section 1.2, after Theorem 2.
   - Old: `and it applies to other systems; see Theorem~\ref{t:general}.`
   - New: `and it applies to other systems.`, then the definition of Hadamard gaps and Theorem 3 (text of draft 1).
5. Section 1.3, paragraph on Nazarov's work.
   - Old: `For functions $f\in L^2(\T)$ whose spectrum has Hadamard gaps (…) Nazarov proved in an unpublished note \cite{Na95} that $\int_\T|f|^2\,d\theta\le\exp\bigl(C\log^{10}\frac2{|E|}\bigr)\int_E|f|^2\,d\theta$ for $E\subset\T$, $|E|>0$, with a constant $C$ that depends on the spectrum, and he remarked:`
   - New: `For series with Hadamard gaps Nazarov proved in an unpublished note \cite{Na95} that all powers of $\log|f|$ are integrable, and he obtained the inequality of Theorem~\ref{t:hadamard} with $\log^{10}\frac2{|E|}$ in the exponent and with a constant that depends on $\Lambda_0$. He remarked:`
6. Section 1.3, last paragraph.
   - Old: `As far as we know, Theorems~\ref{t:main} and~\ref{t:log} are new, apart from the example in Theorem~\ref{t:log}(b).`
   - New: `As far as we know, Theorems~\ref{t:main}--\ref{t:hadamard} are new, apart from the example in Theorem~\ref{t:log}(b) and from the last statement of Theorem~\ref{t:hadamard}, which Nazarov's remark asserts without proof.`
7. Section 1.4, "Few bad directions", new at the end: `For series with Hadamard gaps (Section~\ref{s:hadamard}) we apply the chain rule to the dyadic filtration of the circle, divided into blocks of a bounded number of scales. For all but $O(\log\frac2{|E'|})$ blocks the entropy of $E'$ in the block is small, and then $E'$ has little influence on the exponentials whose frequencies lie well inside the block.`
8. Section 2.1. Old: `We are mainly interested in the case $\cM=\Z$, $\zeta_m=\xi_m$, where $X=\RF$. If $\Omega$ is a point and $\zeta_m=1$, then $X$ consists of the functions in $L^2(\T)$ with spectrum in $\cM$.` New: `There are two cases of interest: $\cM=\Z$, $\zeta_m=\xi_m$, where $X=\RF$; and the case in which $\Omega$ is a point, $\zeta_m=1$ and $\cM$ has Hadamard gaps.` After Theorem 4 the sentence `Theorem~\ref{t:hadamard}` follows `from Theorem~\ref{t:general} and Proposition~\ref{p:hadamard}` is added.
9. New Section 7, "Series with Hadamard gaps": Proposition 7.1 and the proof of Theorem 3, text of draft 1. One parenthesis is new, in Step 3 after (7.8): `(The level $l_0=0$ does not occur here because $|m|\ge2^G$, and $j$ is unique because $B\ge4G$.)` It is item 2 of the optional list of hostile audit A.
10. Section 8.2 (old 7.2), item (3): `Functions without random signs`, with the sentence `We expect this if $\cM$ has Hadamard gaps, where Nazarov has the power $10$, but we do not claim it here.`, is replaced by `Other spectra` (text of draft 1). The note of version 1.1 on the $\eps$ and the reference to sheet N133 are kept. The question on the growth of $C(q)$ as $q\to1$ is back.

Theorem 3 of version 1.1 is now Theorem 4, and Section 7 is now Section 8. No other theorem, proof or number changed.

md5: `main.tex` 3d6b3b6231cb8d410e2903d074cb1106, `main.pdf` 6694ab2d30d759aee573b32fd5a5da47. Build: as described in `STATUS.md`.

## Version 1.1 (02:58 PT, 22 December 2026): a note on the exponent 4/p; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT; part (1); `targets/hadamard-log-power/second_check_proposition_B.md`, Section 6; sheet N133.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Section 7.2, item (3), end.
   - Old: `has the inequality with $B|E|^{-4/p-\eps}$ in the exponent, for every $\eps>0$ and with $B=B(\eps,\cM)$.`
   - New: `has the inequality with $B|E|^{-4/p-\eps}$ in the exponent, for every $\eps>0$ and with $B=B(\eps,\cM)$. (Note added in version~1.1, December 2026: the $\eps$ can be dropped \cite{N133}.)`
3. Bibliography, new entry.
   - Old: `\bibitem{Na}`
   - New: `\bibitem{N133}
Curated by Paata Ivanisvili, \emph{Optimal exponent $\beta^*$ in the quantitative Zygmund theorem}, problem sheet N133 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem{Na}`
4. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` c061031673d9bde659a4aac9840b8dc9, `main.pdf` 3aea9dad54aa1d72127a40e29edbd8da. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
