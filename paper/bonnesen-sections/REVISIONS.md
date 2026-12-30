Curated by Paata Ivanisvili

# Revisions — paper/bonnesen-sections

## Version 1, revision 1 (2026-12-09 06:37 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1.md` (R1–R9) and `AUDIT_paper_2.md` (R1–R5), with their exact texts:
- Abstract and §1.3: audit 1 R1(a), (b) (Lemma V is the missing step at second order); R2 (C³ qualification for families); R3 (accurate summary of the numerics).
- §9.3: audit 1 R4 (= audit 2 R4): four random starts for s = 1, L = 17, 19; warm start from the best minimizer for L − 2.
- §1.4: audit 1 R5 (Proposition 4.4 known in substance); R7 (Gardner's update: only the report on Problem 8.9, the NRZ13 non-uniqueness examples).
- §1.2: audit 1 R6 (= audit 2 R1): 'which implies M_K < P_K'.
- §1.2: audit 2 R2: NRZ13 Theorem 2 (even d ≥ 4: non-congruent bodies of revolution with the same central section, maximal section and projection functions).
- Remark 7.1 and §9: audit 2 R3 (κ_3 ≈ 2.9; the 2.83 of the 561-direction script is biased low; finer computation 2.92).
- Bibliography: audit 1 R8 (GG99: A. A. Giannopoulos, pp. 593–613); audit 1 R9 (= audit 2 R5, with audit 1's year): RYZ, editors, vol. 25, 2013 (label [RYZ13], key unchanged).
No other change. Clean build, 16 pp.

## Note of 22 December 2026, 19:39 PT: a missing credit and two notes

1. `main.tex`, line 91
   - Old:
```
… was communicated to us by Nazarov.'' The pointwise statement ($M_K\equiv …
```
   - New:
```
… was communicated to us by Nazarov.'' For $\R^3$ this is already in Bonnesen's paper of 1926 \cite[p.~271]{Bon26}, with a reference to a theorem of Blaschke. The pointwise statement ($M_K\equiv …
```
2. `main.tex`, line 95
   - Old:
```
… discs \cite{BF87}, so the planar analogue fails.
```
   - New:
```
… discs \cite{BF87}, so the planar analogue fails. \emph{Note added on 22 December 2026:} if $P_K$ is constant and all chords of $K\subset\R^3$ through one interior point have the same length, then $K$ is a ball; the same holds in $\R^d$, $3\le d\le6$, if $P_K$ is constant and all hyperplane sections through one interior point have the same volume \cite[(A1), (A2)]{N110}.
```
3. `main.tex`, line 580
   - Old:
```
… record two identities and the numerical evidence.
```
   - New:
```
… record two identities and the numerical evidence. \emph{Note added on 22 December 2026:} without the square of the mean value in $V_\varphi$, that is, for the function $u\mapsto\int_{C_u}(\pa_u\varphi)^2\dd s$, the statement is true: if $\varphi$ is odd and this function is constant, then $\varphi=0$ \cite[(A4)]{N110}. Lemma~V itself is still open.
```
4. `main.tex`, line 692
   - Old:
```
This work was done with Grok Bot and Cursor agents.
```
   - New:
```
The proofs in this paper were generated using Grok Bot using Grok Build.
```
5. `main.tex`, line 702 (inserted)
```
\bibitem[Bon26]{Bon26} T.~Bonnesen, \emph{Beweis f\"ur die Maximaleigenschaft der Kugel nebst einem Beitrag zur Theorie der konvexen K\"orper}, Math. Ann. \textbf{95} (1926), 267--276.
```
6. `main.tex`, line 724 (inserted)
```
\bibitem[N110]{N110} Curated by Paata Ivanisvili, \emph{Constant maximal sections together with constant projections}, problem sheet N110 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `59c7624ca6501180a93a2e3e1436eb5f`, `main.pdf` md5 `33e2a84f0684a268cc73b5dcd97b8498`, 16 pages.

## Note of 29 December 2026, 21:09 PT: real-analytic functions; the paper stays FINAL

1. `main.tex`, line 580 (Section 9, first paragraph; inserted)
```
 \emph{Note added on 29 December 2026:} for every $d\ge3$ the statement of Lemma~V is true for all odd functions on $S^{d-1}$ that extend holomorphically to a certain fixed, large complex neighbourhood of the sphere, and there is no counterexample to Question~\ref{q:main} whose support function is close to $1$ on this neighbourhood \cite{RAP}. For smooth functions Lemma~V is still open.
```
2. `main.tex`, line 732 (bibliography, new entry [RAP]; inserted)
```
\bibitem[RAP]{RAP} Curated by Paata Ivanisvili, \emph{Real-analytic perturbations of the ball with constant maximal sections and constant projections}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `d0bd75b5dfd7f42faec82e6e062d023d`, `main.pdf` md5 `03a4d7875794108e38003b5bf47af64b`, 16 pages. The text before: `main.tex` md5 `59c7624ca6501180a93a2e3e1436eb5f`, `main.pdf` md5 `33e2a84f0684a268cc73b5dcd97b8498`.

**30 December 2026, 14:17 PT: the legend of the marks.** Section 1.4 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, verdict and the part on Section 5; audit 2, O9, which asks for this update), and since then no new one was added. Old: `Statements marked \newinpaper{} are new in this write-up and await audit;` New: `Statements marked \newinpaper{} are new in this write-up (they were checked by the audits of this paper);` No other change. `main.tex` md5 `c3aeb17cf14ff993e879f0be10af62cb` (before: `d0bd75b5dfd7f42faec82e6e062d023d`), `main.pdf` md5 `fa28013cefda9ec9b007ad6d3b2e9e0c` (changes with every build), 16 pages as before.
