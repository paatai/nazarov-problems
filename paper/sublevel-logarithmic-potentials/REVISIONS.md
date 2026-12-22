# Revisions — paper/sublevel-logarithmic-potentials

## Revision 1 (2026-12-08)

- From revision 0 (commit 44485466): `main.tex` md5 1707fb6e4fdab926eda747181ad0659b, `main.pdf` md5
  bfc007c37f75bb65c8455f4c14786ade.
- To revision 1: `main.tex` md5 c20309c00fe36f407fc6477ae105fd59, `main.pdf` md5 546ed67c61ef1d2f2f2f11aa73783fb4,
  12 pages.
- Audits addressed:
  - `AUDIT_paper_1.md` (md5 8c69546c…): PASS WITH FIXES, one required fix (F1), optional suggestions O1–O9.
  - `AUDIT_paper_2.md` (md5 2b0a1534…): PASS WITH FIXES, two required fixes (R1, R2), optional suggestions O1–O6.
- Line numbers: "old" refers to the revision 0 `main.tex`, "new" to the revision 1 `main.tex`. One line was inserted at
  new l. 6, so old l. n is new l. n+1 for 6 ≤ n ≤ 519. Three lines were inserted after old l. 519 (new ll. 521–523).
- No statement of a theorem, proposition, lemma or corollary was changed. The numbers of all labelled items and equations
  are the same as in revision 0; this was checked by comparing the `.aux` files of the two builds.
- Every quoted old text below occurs on the stated old line, and every new text on the stated new line. Both were checked
  mechanically against the two files.

### A. Required fixes

#### A1. Audit 1 F1 and audit 2 R1, merged: Remark 6.2 is labelled as a sketch
- Remark title, old l. 473 → new l. 474. This is audit 2's exact text.
  - Old (l. 473): `\begin{remark}[the route suggested in~\cite{BNS}]\label{rem:route}`
  - New (l. 474): `\begin{remark}[the route suggested in~\cite{BNS}; a sketch]\label{rem:route}`
- Last sentence of the remark, old l. 474 → new l. 475.
  - Old (l. 474): `This route gives no information on the logarithmic factor.`
  - New (l. 475): `This route gives no information on the logarithmic factor. We only outline this argument; the details are not given, and nothing in this paper depends on this remark.`
- How the two texts were merged:
  - Audit 2 proposed "We only outline this argument; nothing in this paper depends on this remark."
  - Audit 1 proposed "We only outline it; the details are not given, and nothing in this paper depends on this remark."
  - The merged sentence contains audit 2's sentence plus audit 1's clause "the details are not given". It differs from
    audit 1's sentence only in "it" → "this argument" (audit 2's wording).

#### A2. Audit 2 R2, applied together with audit 1 O1: the abstract
- Location: old l. 37 → new l. 38.
  - Old (l. 37): `Consequently, the bound $|E|^{c+\varepsilon}$ holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$; the dependence on $\delta_0$ cannot be removed; and no bound $\kappa|E|^c(\log(1/|E|))^{-p}$ with $p<2(1-c)$ holds, in particular not the logarithmically corrected bound $\kappa|E|^c(\log(e/|E|))^{c-1}$.`
  - New (l. 38): `Consequently, the bound $|E|^{c+\varepsilon}$ holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$, and no bound $\kappa|E|^c(\log(1/|E|))^{-p}$ with $p<2(1-c)$ holds, in particular not the logarithmically corrected bound $\kappa|E|^c(\log(e/|E|))^{c-1}$. A polynomial example shows that for $\varepsilon<1-c$ the dependence on $\delta_0$ cannot be removed.`
- Deviation from audit 2's exact text:
  - R2 asked to replace the clause in place by `for $\varepsilon<1-c$ the dependence on $\delta_0$ cannot be removed;`.
  - Audit 1 O1, which is adopted, moves that clause out of the "Consequently" sentence. The clause follows from
    Theorem 1.4(a), not from the two results stated before it.
  - R2's qualifier "for $\varepsilon<1-c$" is inserted verbatim into the sentence that audit 1 O1 adds. Apart from that
    qualifier, the old and new texts are audit 1's exact texts.

### B. Ransford citations (audit 1 §5, audit 2 B.2: the theorem numbers rested on secondary citations)
- What could be verified against the book itself. The source is the free preview images on the publisher's pages for
  [Ra] (doi:10.1017/CBO9780511623776): Contents p. vii, the first pages of Chapter 3 (p. 53) and Chapter 5 (p. 127), and
  Index p. 225.
  - Theorem 3.1.2, used as (P1), is verified verbatim on p. 53: "With this notation, p_μ is subharmonic on ℂ, and
    harmonic on ℂ \ (supp μ). Also p_μ(z) = μ(ℂ)log|z| + O(|z|^{−1}) as z → ∞." Definition 3.1.1 on the same page defines
    p_μ(z) = ∫log|z − w| dμ(w), which is the paper's U^μ. The citation is unchanged.
  - The Contents (p. vii) verify §2.3 "The Maximum Principle" (p. 29) and §3.3 "Equilibrium Measures" (p. 58).
  - Chapter 5 is "Capacity" (pp. 127–160). Definition 5.1.1 on p. 127 gives c(K) = e^{I(ν)}, which is the convention of
    Remark 2.5.
  - The Index (p. 225) has the entry "capacity, estimate via … length, 138".
- What could not be verified: the numbers 2.3.1, 3.3.4, 5.2.4 and 5.3.2(c) themselves.
  - The one digitized copy is restricted; its search-inside request returned HTTP 403.
  - A book-search service returned HTTP 429.
  - These four citations are therefore replaced by section, chapter or page citations, each verified as above. The
    statement is named in the text each time.
- (P2), old l. 149 → new l. 150.
  - Old (l. 149): `(apply \cite[Theorem~2.3.1]{Ra} to each component of $G$)`
  - New (l. 150): `(apply the maximum principle for subharmonic functions on domains \cite[\S2.3]{Ra} to each component of $G$)`
- After Lemma 2.3, old l. 191 → new l. 192.
  - Old (l. 191): `(cf.~\cite[Corollary~5.2.4]{Ra})`
  - New (l. 192): `(cf.~\cite[Chapter~5]{Ra})`
- Remark 2.5, old l. 217 → new l. 218. The rest of this line is in C5.
  - Old (l. 217): `for compact sets $K\subset\R$ \cite[Theorem~5.3.2(c)]{Ra}: by Frostman's theorem \cite[Theorem~3.3.4]{Ra},`
  - New (l. 218): `for compact sets $K\subset\R$ \cite[p.~138]{Ra}: by Frostman's theorem \cite[\S3.3]{Ra},`
- No second reference was added for these facts:
  - (P1) is verified directly, and the section title for (P2) is verified.
  - The capacity facts appear only in context sentences. Lemma 2.3 and Lemma 2.4 are proved in the paper.
  - The open-access survey [An2] was checked and does not state these facts.

### C. Optional suggestions adopted

#### C1. Audit 1 O2 and audit 2 O6 (first item): the domain of ψ in Theorem 1.4(a), fixed in the proof only
- Location: old l. 461 → new l. 462.
  - Old (l. 461): `For Theorem~\ref{thm:main}(a) take $\psi(s)=\kappa s^c(\log(1/s))^{-2(1-c)}$, and for Corollary~\ref{cor:eps}`
  - New (l. 462): `For Theorem~\ref{thm:main}(a) take $s'=e^{-2}$ and $\psi(s)=\kappa s^c(\log(1/s))^{-2(1-c)}$ for $0<s\le e^{-2}$, $\psi(s)=1$ for $e^{-2}<s\le1$; for Corollary~\ref{cor:eps}`
- Deviation from the auditors' texts:
  - Both auditors' texts change the statement of Theorem 1.4(a) at old l. 121 (ψ defined on (0, s_1]). Theorem
    statements are not changed in this revision, so l. 121 (new l. 122) is unchanged.
  - Instead, the instance of ψ used for Theorem 1.1(a) is extended by 1 on (e^{−2}, 1], so that it maps (0,1] into
    (0,∞) and still satisfies ψ(s)/s → ∞, and s′ = e^{−2} is used. The examples then have |F_δ(u)| ≤ e^{−2}, where ψ is
    the original function, so the conclusion about κ is unchanged. Audit 1's companion change at l. 461
    (a ≤ min{s′, s_1}) is not needed.

#### C2. Audit 1 O3 and audit 2 O2: the point mass is written δ_{{a}}, so that it no longer clashes with the threshold δ_0
- Audit 1's notation `\delta_{\{a\}}` is used. All point masses are rewritten, including the two that audit 1 did not
  list (old ll. 459 and 474), for consistency. At its definition the words "the unit point mass at $a$" are added.
- Old l. 58 → new l. 59.
  - Old (l. 58): `so that $\log|z-a|$ has Riesz measure $\delta_a$. For`
  - New (l. 59): `so that $\log|z-a|$ has Riesz measure $\delta_{\{a\}}$, the unit point mass at $a$. For`
- Old l. 133 → new l. 134 (two occurrences).
  - Old (l. 133): `with $\mu_m=m\delta_0+\nu_m$, where`
  - New (l. 134): `with $\mu_m=m\delta_{\{0\}}+\nu_m$, where`
  - Old (l. 133): `essentially the potential of the atom $m\delta_0$ (Remark`
  - New (l. 134): `essentially the potential of the atom $m\delta_{\{0\}}$ (Remark`
- Old l. 299 → new l. 300.
  - Old (l. 299): `\mu_m=m\delta_0+\nu_m,`
  - New (l. 300): `\mu_m=m\delta_{\{0\}}+\nu_m,`
- Old l. 450 → new l. 451.
  - Old (l. 450): `of the atom $m\delta_0$, normalized`
  - New (l. 451): `of the atom $m\delta_{\{0\}}$, normalized`
- Old l. 459 → new l. 460.
  - Old (l. 459): `$\mu=n^{-1}\sum_j\delta_{1-\omega^j}$`
  - New (l. 460): `$\mu=n^{-1}\sum_j\delta_{\{1-\omega^j\}}$`
- Old l. 474 → new l. 475.
  - Old (l. 474): `$\mu_n=n^{-1}\sum_{j\le k_n}\delta_{\zeta_{n,j}}$`
  - New (l. 475): `$\mu_n=n^{-1}\sum_{j\le k_n}\delta_{\{\zeta_{n,j}\}}$`

#### C3. Audit 1 O4 (also covers audit 2 O3 in part): the radius in Remark 4.13
- Old l. 450 → new l. 451. This is audit 1's exact text.
  - Old (l. 450): `with the radius $R=(\log(1/|K|))^{-2}$`
  - New (l. 451): `with the radius $\Lambda^{-2}=(\log(1/|K|))^{-2}$`

#### C4. Audit 1 O5 and audit 2 O6 (second item): P ≢ 0
- Audit 1's exact texts.
- Old l. 129 → new l. 130.
  - Old (l. 129): `Let $P$ be a polynomial of degree at most $n$ with`
  - New (l. 130): `Let $P\not\equiv0$ be a polynomial of degree at most $n$ with`
- Old l. 478 → new l. 479.
  - Old (l. 478): `Let $P$ be a polynomial of degree at most $n\ge1$ with`
  - New (l. 479): `Let $P\not\equiv0$ be a polynomial of degree at most $n\ge1$ with`

#### C5. Audit 2 O4 and audit 1 O6 (in part): Remark 2.5, and a reference for the Cartan-type estimate
- Remark 2.5, old l. 217 → new l. 218 (the citations on this line are in B):
  - Old (l. 217): `on $\C$. The proof above avoids both results.`
  - New (l. 218): `on $\C$. Conversely, the energy $\int U^\nu\dd\nu$ of the measure $\nu$ of Lemma~\ref{lem:measure} is at least $\log(|K|/4)$, so the lemma implies $\operatorname{cap}(K)\ge|K|/4$. The proof above avoids both results; it is the potential-level form of the classical proof of that inequality, which uses that $\sigma$ is $1$-Lipschitz and maps $K$ onto $[0,|K|]$.`
  - The "Conversely" sentence is audit 2 O4: I(ν) ≥ log(|K|/4) implies cap K ≥ |K|/4. The last clause is the Remark 2.5
    part of audit 1 O6. Neither auditor gave an exact text.
- Remark 6.1, old l. 466 → new l. 467 (audit 1 O6, "one [reference] for the Boutroux–Cartan lemma in Remark 6.1"):
  - Old (l. 466): `for measures $\nu$ of mass $M>0$ and $H>0$. A dyadic stopping time`
  - New (l. 467): `for measures $\nu$ of mass $M>0$ and $H>0$ (cf.\ the Boutroux--Cartan lemma \cite[Th\'eor\`eme~III, p.~273]{Ca}). A dyadic stopping time`
- New bibliography entry, inserted after old l. 519 (new ll. 521–523, with a blank line 523):
  - New (l. 521): `\bibitem[Ca]{Ca}`
  - New (l. 522): `H.~Cartan, \emph{Sur les syst\`emes de fonctions holomorphes \`a vari\'et\'es lin\'eaires lacunaires et leurs applications}, Ann. Sci. \'Ecole Norm. Sup. (3) \textbf{45} (1928), 255--346, \href{https://doi.org/10.24033/asens.786}{doi:10.24033/asens.786}.`
- How the reference was checked:
  - The bibliographic data agree with the DOI metadata record.
  - The statement was read in the article, which is openly accessible (Chapitre II, §14, Théorème III, p. 273). Points
    M with MP_1 × ⋯ × MP_n ≤ hⁿ lie in at most n discs whose radii sum to 2eh.
  - With h = H/e and equal atoms of mass M/n, this gives the estimate of Remark 6.1 for such measures. Hence "cf." and
    "Cartan-type".
- The bibliography now has 13 items.

#### C6. Audit 1 O7 and audit 2 O5: the missing factor 2 in [BNS] is located
- Old l. 474 → new l. 475. This is audit 1's exact text.
  - Old (l. 474): `and a factor $2$ is missing in one estimate`
  - New (l. 475): `and a factor $2$ is missing in the bound for the remainder set in the proof of the comparison lemma`

#### C7. Audit 1 O8: the range of ε in the paraphrase of the BNS spreading lemma
- Old l. 129 → new l. 130. Audit 1 gave no exact text.
  - Old (l. 129): `The spreading lemma of~\cite{BNS} says that if $|P|\le e^{-\delta n}$`
  - New (l. 130): `The spreading lemma of~\cite{BNS} says that, for $0<\eps<(1-c)/(2-c)$, if $|P|\le e^{-\delta n}$`

#### C8. Audit 1 O9: the hidden engine banner in the PDF Info dictionary
- One line inserted after old l. 5, as new l. 6. This is the guarded form used by other papers in the repository.
  - New (l. 6): `\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\relax\fi`
- The new PDF contains no PTEX.* keys.

#### C9. Audit 2 O1: Remark 6.1 is also labelled a sketch, and §1.5 says so
- Audit 2's exact texts.
- Old l. 465 → new l. 466.
  - Old (l. 465): `\begin{remark}[a second proof]\label{rem:second}`
  - New (l. 466): `\begin{remark}[a second proof; a sketch]\label{rem:second}`
- Old l. 142 → new l. 143.
  - Old (l. 142): `contains remarks on a second proof, on the route suggested in~\cite{BNS}, and on polynomials.`
  - New (l. 143): `contains sketches of a second proof and of the route suggested in~\cite{BNS}, and remarks on polynomials.`

#### C10. Audit 2 O6 (third item): the hypotheses in "Relation to the polynomial lemmas"
- Old l. 129 → new l. 130.
  - Old (l. 129): `for every measurable $E$ with $|E|\le2e^{-2}$, provided that`
  - New (l. 130): `for every measurable $E$ with $|E|\le2e^{-2}$, $|P|\le e^{-\delta n}$ on $E\subset I$ and $\delta\ge\delta_0$, provided that`
- Minor deviation: audit 2's phrase "with |P| ≤ e^{−δn} on E ⊂ I and δ ≥ δ_0" is inserted with its leading "with"
  replaced by a comma, to avoid "with … with".

### D. Suggestions not adopted
- Audit 1 O2 and audit 2 O6 (first item), in the auditors' exact form (the domain of ψ in the statement of
  Theorem 1.4(a)): theorem statements are not changed in this revision; the gap is closed in the proof instead (C1).
- Audit 1 O6, references for Lemmas 2.1, 2.2 and 3.1: these lemmas are proved in full and called classical. No accessible
  copy of [Ra] or [ST] allowed a precise location to be checked, and unchecked locations would repeat the Ransford problem.
- Audit 2 O2, a bold δ for point masses: audit 1's notation δ_{{a}} was used instead, for the same purpose (C2).
- Audit 2 O3, a global renaming of R: the only place where the two meanings meet, Remark 4.13, is fixed by C3. Elsewhere
  each R is fixed at the start of its own section.

### E. Build and checks
- Build: four pdflatex passes in a scratch directory under /tmp (`nice -n 10`, `timeout 600`), all with exit code 0.
  - The final log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - rerunfilecheck reports that `main.out` has not changed.
  - A second four-pass build differs from the first only in /CreationDate, /ModDate and /ID.
- PDF: 12 pages, 398211 bytes.
  - Title is the paper title and Author is "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are
    empty, and there are no PTEX.* keys.
  - Page shifts relative to revision 0: Theorem 1.4 is now on p. 3 (was p. 2), Lemma 3.2 on p. 6 (was p. 5), and §4
    starts on p. 7 (was p. 6).
- Scripts: the three scripts of `code/` were rerun on copies in /tmp (`nice -n 10`, one thread each).
  - Runtimes: `check_preliminaries.py` 8.5 s, `check_lower_bound.py` 5.4 s, `check_examples.py` 7.4 s.
  - All three outputs are byte-identical to the committed `*_output.txt` files, so `code/` is unchanged.
- Author line, acknowledgment and names:
  - `\author` and `pdfauthor` are unchanged.
  - The acknowledgment line is unchanged and is still the only mention of software tools in the paper.
  - No e-mail address and no company name was added.

## Version 1.1 (00:21 PT, 22 December 2026): status sentences

Reason: the disc version is solved on the problem sheet N147; see `catalog/recheck/paper_credit_updates_C.md`.

1. Section 1.4, scope.
   - Old: `and we do not consider the version of the Problem for the disc suggested in~\cite[p.~58]{BNS}. See Section~\ref{sec:questions}.`
   - New: `and we do not treat the version of the Problem for the disc suggested in~\cite[p.~58]{BNS}, which has been solved since~\cite{N147}. See Section~\ref{sec:questions}.`
2. Note at the end of Section 7. Inserted: `\emph{Note added in version 1.1 (December 2026).} The last question has been answered~\cite{N147}. Let $\mathbb D$ be the open unit disc, let $u=U^\mu+C$ with $\mu(\C)\le1$ and $u\le0$ on $\mathbb D$, let $\delta>0$, and let $E\subset\mathbb D$ be a Borel set of positive logarithmic capacity with $u\le-\delta$ on $E$. Then \[ \operatorname{cap}\{z\in\mathbb D:u(z)\le-c\delta\}\ \ge\ k\,(\operatorname{cap}E)^c\,\min\Big\{1,\frac{\delta}{\log(1/\operatorname{cap}E)}\Big\}^{1-c} \] for all $c\in(0,1)$, with an absolute constant $k>0$ (the minimum is $1$ if $\operatorname{cap}E=1$). For fixed $c$ and $\delta$ this order is sharp as $\operatorname{cap}E\to0$. So the power of the logarithm is $1-c$ for the capacity in the disc, against $2(1-c)$ for the length on the interval. The difference comes from the growth of $u$: at distance $R$ from the disc the upper bound for $u$ is of order $R$, and at distance $R$ from the interval it is of order $\sqrt R$.`
3. Acknowledgment.
   - Old: `This work was done with Grok Bot and Cursor agents.`
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
4. Reference [N147]. Inserted: `\bibitem[N147]{N147} Curated by Paata Ivanisvili, \emph{Disc version with capacity}, problem sheet N147 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
5. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` bd288f777b535d9d055f91abf015f6d3, `main.pdf` c123a46b7121e4a392875bde25f1ec2c. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
