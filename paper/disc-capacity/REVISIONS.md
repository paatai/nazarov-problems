# Revisions — paper/disc-capacity

## Version 2, final text (22 December 2026, 04:12 PT): paper audits 3 and 4 merged

Before (draft 1, the audited text): `main.tex` md5 db1e4327d24de3380870af47058557d9, 12 pages. After: `main.tex` md5 c8711b392d9f1685642ee54a446790c5, 14 pages.
Both audits: ACCEPT WITH FIXES, fatal 0, major 0; minor 3 (audit 3) and 5 (audit 4). All eight points are applied. The optional additions stay in the final text on the basis of a complete check of their proofs, `SECOND_CHECK_optional.md`.

**Fixes**

| Request | Place | Change |
|---|---|---|
| Audit 3, MINOR 1 | §1.5 | "The first part of the proof is similar there." |
| Audit 3, MINOR 2 = audit 4, M2 | §5, Remark 5.2 | V_𝔻(F) = log(1/cap_𝔻 F) ∈ [0,∞] for every F ⊂ 𝔻; "with values in [0,∞], where t/0 = ∞ and t/∞ = 0" |
| Audit 3, MINOR 3; audit 4, M5 | §1.4, proof of Corollary 1.8 | "If P ≢ 0 is a polynomial"; zeros "counted with multiplicity" |
| Audit 4, M1 | §7, two places | "we have not carried this out": both paragraphs are removed, because Theorem 1.4(c) and Theorem 1.9 now prove what they expected |
| Audit 4, M3 | §6.4 (before: §6.3) | v = U_{μ−mδ_a} − M, so that v(a) is defined |
| Audit 4, M4 | §1.5 | "compact with cap K > 0" |

**Optional additions of the auditors that are used**

| Addition | Place | Content |
|---|---|---|
| Audit 4, addition 1 | Theorem 1.4(c), the paragraph after the theorem, the paragraph after Proposition 1.6, §4, abstract, §1.6, §7 | exact order up to absolute constants, for all c |
| Audit 4, addition 2 | Theorem 1.9, §3.3, abstract, §7 | bound for the area; sharp order for fixed c and δ |
| Audit 4, addition 3 | §1.2, §6.3 | the lower bounds for sets in the closed disc |
| Audit 3, optional addition 2 | §1.4, Proposition 4.2 | polynomials attain the order |
| Audit 3, optional addition 1 | last sentence of §6.3 | only the remark that the upper bounds do not change |

**Wording by the merger:** the sentence on the area in the abstract; the sentence before (1.3); one linking sentence before Theorem 1.9; short reasons in the proofs of Theorems 1.4(c) and 1.9 (`SECOND_CHECK_optional.md`, Section 6).

Numbers that changed: Theorem 1.9 (Green capacity) is now Theorem 1.10, Section 6.3 is now Section 6.4. New numbers: Theorem 1.9, Proposition 4.2, Section 6.3, (3.7), (4.2), (4.3). All other numbers of statements are as in the audited draft.
Build: three pdflatex runs, no warnings, no overfull or underfull boxes, no undefined references.

## Version 2 (22 December 2026): the question is answered

Reason: the inequality that version 1 stated as Problem 2 is proved (sheet N147; `targets/disc-capacity-2/AUDIT.md`). The paper was rewritten around it. The text of version 1.2 (`main.tex` md5 454531e23b04aaa07b1c672614cb32b5) is not repeated here. This is the list of the changes.

**New**
1. Title "Capacity of sublevel sets of logarithmic potentials in the disc: the sharp order" (before: "... an exact Green-capacity bound and Möbius obstructions"); new abstract and introduction.
2. Theorem 1.2 (main inequality), Corollary 1.3, Theorem 1.4 (exact order), Corollary 1.5, Propositions 1.6 and 1.7, Corollary 1.8, with complete proofs in Sections 2 to 4.
3. Section 7: open questions about constants, area, other sets.
4. References: Andrievskii (two papers), Cuyt–Driver–Lubinsky, Erdélyi–Li–Saff, Garnett–Marshall, Guedj–Zeriahi, Lubinsky, Malinnikova, Zeriahi.

**Kept, shortened or restated**
| Version 1.2 | Version 2 |
|---|---|
| §1.1, quotation in the wording of the arXiv version, p. 15 | §1.1, wording of the journal version, pp. 57–58 |
| Definition 3.1 (admissible triple) | Definition 1.1 |
| Theorem A, Lemmas 2.1, 2.2, 2.3(iii), 4.1, 4.2 | Theorem 1.9, (G1), (G2), Lemma 5.1 |
| Remark 4.3 | Remark 5.2 |
| Lemma 5.1, Theorem B, Corollary B1 | Corollary 5.3; the constant σ_E of Theorem B is replaced by 2 |
| Lemma C0, Lemma 2.3(i), formula (6.2) | Section 4: μ_a, Lemma 4.1, (4.1), for total mass 1 and real a |
| Proposition C and its consequences (i), (ii) | Theorem 1.4(b), Corollary 1.5 (stronger: all pairs of δ and cap E) |
| Remarks 6.3 and 6.4 | paragraph after Corollary 5.3 |
| Proposition 3.4 | Proposition 6.1 |
| §3(b) | §6.2 |
| Lemma S(ii) | §6.3, for admissible u, with a new short proof |
| Problems 1 and 2 | Corollary 1.3 and Theorem 1.2 |

**Removed**
- The statements (Q_ideal), (Q_κ), (Q_unif), (Q_δ₀), (Q_log), (Q_𝔻) and Lemma 3.3 (relations between them): decided by the theorems.
- Lemma 6.1 (least mass for m log|φ_a|), Proposition C(a)–(c) and (iii), Lemma S(i), Lemma 7.1, Remark 7.2 with the linear program: correct, but no longer needed.
- Problems 3 and 4, Example 8.1 and the notes of versions 1.1 and 1.2.
- The paragraph on numerical checks; `code/lemma_S_lp.py` and its output. `code/check_numbers.py` was rewritten for the new statements.
- References Armitage–Gardiner, Landkof, the companion note on four remarks, sheet N147.

No statement of version 1.2 that is kept was found to be wrong.

## Round 1 (2026-12-07 15:16 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/dc_before_rev.tex (md5 be9c19e6c1839627949bbcb626470a06); after: `main.tex` md5
96191c6350debf3cba7814361d8c1290, `main.pdf` md5 ac44d2f3dc635eb4cbe85c6f58227730 (11 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 = audit 2 R2 (required; audit 1's text) | abstract | "with equality when $u$ is a negative multiple of a Green function and $E=\{u\le-\delta\}$" |
| Audit 1 R2 = audit 2 R1 (required; audit 1's text) | §1.3 | "and, for $E\subset\overline D(a,\eta/2)$ with $\eta=1-|a|$, up to the factor $\frac c23^{-c}\eta^{1-c}$, whose order $\eta^{1-c}$ is sharp." |
| Audit 1 R3 (required) | §1.3, one-atom bullet | "If $0<m\le1$, …" |
| Audit 2 R3 (required) | bibliography [BGZ] | Complex analysis and digital geometry, Uppsala 2009, pp. 57–74; arXiv:0802.3265 |
| Audit 2 O1–O7 (optional) | abstract; Remark 6.3; Prop. C(iii); Remark 7.2(c); Remark 4.3; (Q_unif); §1.1 | "this order is sharp"; "at most $e(2m)^{1-c}$"; "$\asymp_c$"; the supremum tends … (bounded by Lemma S(ii)); "Theorem A rests on two classical facts"; "$\gamma\in[0,1)$"; "a factor at least of order $(\log(1/|E|))^{1-c}$" |

Not applied (optional): audit 1 O1–O11, audit 2 O8–O12 (wording). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 11 pp.;
metadata unchanged.

## Version 1.1 (00:20 PT, 22 December 2026): the disc question has been answered

Reason: the precise form (Q_δ) of the disc question and its logarithmically corrected form (Q_log) have been proved (sheet N147; `targets/disc-capacity-2/`). Places of `main.tex` that differ from version 1 (round 1, 7 December 2026):

1. Abstract.
   - Old: "where $\cpt$ is logarithmic capacity? This remains open. We prove the following."; "The open case is that of sets $E$ near the unit circle."
   - New: "where $\cpt$ is logarithmic capacity? (The answer is yes; this has been proved since, see the note in Section~\ref{sec:open}.) We prove the following."; "The case that is not covered here is that of sets $E$ near the unit circle."
2. End of §1.3.
   - Old: "The question \Qdelta\ remains open; the open case is that of sets $E$ near $\T$ (Section~\ref{sec:open})."
   - New: "The results of this paper leave \Qdelta\ open for sets $E$ near $\T$; it has been proved since for all $E$ (see the note in Section~\ref{sec:open})."
3. §3.
   - Old: "The statements \Qdelta\ and \Qlog\ are open."
   - New: "The statements \Qdelta\ and \Qlog\ were open when this paper was written; both have been proved since (see the note in Section~\ref{sec:open})."
4. §8: new paragraph "Note added in version 1.1" at the beginning (the inequality with an absolute constant; Problems 1 and 2 are answered, Problems 3 and 4 are not needed).
5. Bibliography: new entry [N147].
6. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull or underfull boxes, no undefined references. 12 pages, metadata unchanged.
md5: `main.tex` 53a14741988065fdde452ed1f3354500, `main.pdf` 85d838069d264e7ddd688680935dd40f.

## Version 1.2 (00:22 PT, 22 December 2026): two false sentences and further status sentences

Reason: solved on the problem sheet N147; list of the sentences in Section 9 of `targets/disc-capacity-2/audit_hostile_A.md`; see `catalog/recheck/paper_credit_updates_C.md`.

1. Section 1.1, last sentence.
   - Old: `by a factor at least of order $(\log(1/|E|))^{1-c}$, and, as far as we know, the asymptotic bound $|E|^{c+\eps}$ has not been proved \cite[\S2, Theorem~2.2 and Corollary~2.3]{Iv}.`
   - New: `by a factor at least of order $(\log(1/|E|))^{1-c}$ \cite[\S2, Theorem~2.2 and Corollary~2.3]{Iv}. The asymptotic bound $|E|^{c+\eps}$ has been proved since, and for fixed $\delta$ the sharp order of the best lower bound is $|E|^c(\log(1/|E|))^{-2(1-c)}$ \cite[Theorem~1.1 and Corollary~1.2]{Iv2}.`
2. Section 1.2, last sentence.
   - Old: `We also state a stronger, logarithmically corrected conjecture \Qlog.`
   - New: `We also state a stronger, logarithmically corrected form \Qlog, which is now a theorem (see the note in Section~\ref{sec:open}).`
3. Section 3, last sentence.
   - Old: `and all three are false; \Qlog\ is a strengthening proposed here.`
   - New: `and all three are false; \Qlog\ is a strengthening proposed here, and it is true (see the note in Section~\ref{sec:open}).`
4. Remark after Theorem A, last sentence.
   - Old: `It settles the variant \QG\ completely, but not the question \Qdelta: it ignores the mass bound and gives nothing in logarithmic capacity near $\T$, where Proposition~\ref{prop:C} shows a genuine loss.`
   - New: `It settles the variant \QG\ completely, but by itself it does not answer \Qdelta: it does not use the mass bound and gives nothing in logarithmic capacity near $\T$, where Proposition~\ref{prop:C} shows a genuine loss.`
5. Section 8, note.
   - Old: `\emph{Note added in version 1.1 (December 2026).} Both statements have been proved since. There is an absolute constant $k>0$ with \[ \cpt A_{c\delta}\ge k\,(\cpt E)^c\min\Bigl\{1,\frac\delta{\log(1/\cpt E)}\Bigr\}^{1-c} \] for all $c\in(0,1)$ and all $(u,E,\delta)\in\cA$ \cite{N147}. This is \Qlog\ with a constant that does not depend on $c$, and it implies \Qdelta\ (Lemma~\ref{lem:relations}). It answers Problems~\ref{prob:main} and~\ref{prob:log}, also for sets $E$ near $\T$. The proof compares $u$ with the logarithmic equilibrium potential of $E$ on a slightly larger disc and does not need Problems~\ref{prob:ML} and~\ref{prob:stop}. The rest of this section is the text of version~1.`
   - New: `\emph{Note added in December 2026.} Problems~\ref{prob:main} and~\ref{prob:log} have been solved since, both positively. There is an absolute constant $k>0$ with \[ \cpt A_{c\delta}\ge k\,(\cpt E)^c\min\Bigl\{1,\frac\delta{\log(1/\cpt E)}\Bigr\}^{1-c} \] for all $c\in(0,1)$ and all $(u,E,\delta)\in\cA$ \cite{N147}. This is \Qlog\ with a constant that does not depend on $c$, and it implies \Qdelta\ (Lemma~\ref{lem:relations}), also for sets $E$ near $\T$. The proof compares $u$ with the logarithmic equilibrium potential of $E$ on a slightly larger disc. It uses only the total mass of $\mu$, through the inequality $u\le\log^+|z|$, and it does not need Problems~\ref{prob:ML} and~\ref{prob:stop}. Version~1 of this paper said that the mass near $E$ must enter any proof and that a proof near $\T$ has to interpolate between small and large mass near $E$; both statements are wrong and have been corrected below. Otherwise the rest of this section is the text of version~1, with a few sentences brought up to date.`
6. Section 8, after Problem 1.
   - Old: `So the open case is that of sets $E$ near $\T$: sets in discs $\overline D(a,\eta/2)$ with $\eta\ll(\cpt E)^{\eps/(1-c)}$, and sets whose diameter is large compared with their distance to $\T$. Heuristically, in the last case the sublevel sets near an atom close to $\T$ resemble half-discs, and the question contains a circle analogue of the interval question \cite[\S2]{Iv}.`
   - New: `So the case that is not covered by these results is that of sets $E$ near $\T$: sets in discs $\overline D(a,\eta/2)$ with $\eta\ll(\cpt E)^{\eps/(1-c)}$, and sets whose diameter is large compared with their distance to $\T$.`
7. Section 8, after Problem 2.
   - Old: `Even the separated case $E\subset\overline D(a,\eta/2)$ with $\eta\ll\delta/\log(1/\cpt E)$ is open.`
   - New: `The results of this paper do not give \Qlog\ even in the separated case $E\subset\overline D(a,\eta/2)$ with $\eta\ll\delta/\log(1/\cpt E)$.`
8. Section 8, false sentence 1.
   - Old: `The mass near $E$ must enter any proof. In the M\"obius family`
   - New: `The loss depends on the mass near $E$. In the M\"obius family`
9. Section 8, false sentence 2.
   - Old: `A proof of \Qdelta\ near $\T$ therefore has to interpolate between the regime of small mass near $E$`
   - New: `One way to prove \Qdelta\ near $\T$ would be to interpolate between the regime of small mass near $E$`
10. Section 8, before Problem 3.
   - Old: `The following lemma, if true, would be the key local step. For $z_0\in\D$`
   - New: `The following lemma, if true, would be the local step of such a proof. For $z_0\in\D$`
11. Section 8, after Problem 3.
   - Old: `so that a two-constants argument localized to a disc around $z_0$ that leaves $\D$ cannot be used directly.`
   - New: `so that a two-constants argument localized to a disc around $z_0$ that leaves $\D$ cannot be used directly. In \cite{N147} this difficulty is met for the whole set $E$: the part of an extremal measure that lies outside $\D$ is moved into $\D$ at a bounded cost.`
12. Section 8, last sentence.
   - Old: `a step of the same kind would be needed in the interval version.`
   - New: `in the interval version a stopping time of this kind is used in \cite{Iv2}.`
13. Reference [Iv2]. Inserted: `\bibitem[Iv2]{Iv2} Curated by Paata Ivanisvili, \emph{Sublevel sets of logarithmic potentials on an interval: the sharp order}, companion preprint, 2026.`
14. Version line "Version 1.2, 22 December 2026" on the first page.

md5: `main.tex` 454531e23b04aaa07b1c672614cb32b5, `main.pdf` 9ff57913cdb5343409593fbf0cde3625. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
