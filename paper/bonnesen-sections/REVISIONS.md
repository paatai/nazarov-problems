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
