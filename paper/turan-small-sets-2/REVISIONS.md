Curated by Paata Ivanisvili

# Revisions — paper/turan-small-sets-2

## Revision 4 (30 December 2026, 12:33 PT): version 2 of the later paper; the paper stays FINAL

1. `main.tex`, line 35
   - Old:
```
\date{Version 1, revision 3, 29 December 2026}
```
   - New:
```
\date{Version 1, revision 4, 30 December 2026}
```
2. `main.tex`, line 185
   - Old:
```
$x\le\frac1{10}$ and with $\eps_n=0$; see \cite[Theorem~1.1]{Iv3}. The better rates that the present paper proves for special classes are not contained in that result.
```
   - New:
```
$x\le\frac1{10}$ and with $\eps_n=0$; see \cite[Theorem~1.1]{Iv3}. (Version~2 of \cite{Iv3}, 30 December 2026: with $\eps_n=0$ one can take $B(x)=C/\log\frac1x$ for $x\le\frac1{10}$, and with $\eps_n=\log(Cn)$ even $B(x)=C\,x^{1/21}(\log\frac ex)^{2/3}$ for $x\le\frac12$; see \cite[Theorem~1.4, Corollary~1.5]{Iv3}.) The better rates that the present paper proves for special classes are not contained in these results.
```
3. `main.tex`, line 623
   - Old:
```
\emph{Tur\'an's lemma with a small exceptional set}, companion preprint, 2026.
```
   - New:
```
\emph{Tur\'an's lemma with a small exceptional set}, companion preprint, version~2, December 2026.
```

## Revision 3 (29 December 2026, 18:40 PT): Problem Q is answered in a later paper; the paper stays FINAL

1. `main.tex`, line 35 (version line; changed)
   - Old:
```
\date{Version 1, 22 December 2026}
```
   - New:
```
\date{Version 1, revision 3, 29 December 2026}
```
2. `main.tex`, line 41 (abstract; changed)
   - Old:
```
The question remains open.
```
   - New:
```
The question has been answered in the meantime; see the note at the end of Section~1.3.
```
3. `main.tex`, line 185 (end of Section 1.3; inserted)
```
\emph{Note added on 29 December 2026.} Problem~Q has a positive answer for all pairs $(P,E)$, with $B(x)=C(\log\log\frac1x)^2/\log\frac1x$ for $x\le\frac1{10}$ and with $\eps_n=0$; see \cite[Theorem~1.1]{Iv3}. The better rates that the present paper proves for special classes are not contained in that result.
```
4. `main.tex`, line 622 (bibliography; inserted)
```
\bibitem[Iv3]{Iv3}
Curated by Paata Ivanisvili, \emph{Tur\'an's lemma with a small exceptional set}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `557b22d492f917967854bd39876e1ffa`, `main.pdf` md5 `4cb560cdaae3effdd60822272be8f3a0`, 14 pages.

## Revision 2 (22 December 2026, 07:06 PT): after paper audit 3; the paper is FINAL

`main.tex` 2f79c08f07ef2a0a4c5e8bd7b881a095, 14 pages. Paper audit 3 (`AUDIT_paper_3_additions.md`) derived the three additions of revision 1 again (Section 4.4; Corollary 1.6 with ψ; Remark 5.2): all correct, no statement and no constant changed. Two small changes of the text:

1. Section 1.3, paragraph "As far as we know": "whose proofs use only the theorem of Halász, (1.8) and an elementary covering argument" → "whose proofs use only (1.2), the theorem of Halász, (1.8) and an elementary covering argument". Reason: for m|E| > 1/16 the proof of Proposition 4.4 uses Lemma 2.5(i), that is (1.2).
2. Remark 5.2: "By part (i) of the proof of Lemma 4.1, the event" → "By part (i) of the proof of Lemma 4.1, which uses neither N ≥ 16n nor (4.1), the event". Reason: in the remark N ≥ 8n only.

`diff_after_audits.diff` was made new; it contains all changes since the version that paper audit 1 read (md5 cd4714d7...), these two included.

## Revision 1 of draft 1 (22 December 2026, 06:36 PT)

`main.tex` 7a77cd3f180b4d3f11de04971a35b4b3, 14 pages. Based on the version that paper audit 1 read (md5 cd4714d72ecaaaf6c820cd4fc9b49515); paper audit 2 read md5 097497b32b5975c1dbdb662133514ea2, which differs from it only in the words "of equal length" in Section 1.3. `diff_after_audits.diff` contains every change since then.

**Paper audit 1** (`AUDIT_paper_1.md`: ACCEPT WITH FIXES, 0 FATAL, 0 MAJOR, 10 MINOR). `code_audit1/fixes.diff` was applied without changes (result md5 57d47f10597d40dbd95f2d62dede4e63, as the audit states).

| Fix | Place |
|---|---|
| 1 (polynomials are limits of sums in E_n) | Section 1.2 |
| 2 (class conditions that contain n) | Section 1.1 |
| 3 (credit to Halász, p. 260 and footnote) | Sections 1.2 and 4.1 |
| 4 (comparison with the first paper, rate 7.2x^(1/2)) | after Corollary 1.6, after Theorem 1.7, Section 2 |
| 5 (random dilation also in [Iv2]) | Section 1.3 |
| 6 ("For real frequencies") | Section 1.2 |
| 7 (16nd of the 2(8n−2) outermost points; letter d) | Section 7.1 |
| 8 (r = 32\|E_δ\| in the proof of Corollary 1.3) | Section 4.3 |
| 9 (points at distance 0) | now in the proof of Proposition 4.4 |
| 10 (unused macro) | preamble |

**Paper audit 2** (`AUDIT_paper_2.md`: ACCEPT WITH FIXES, 0 FATAL, 0 MAJOR, 5 MINOR). Items 1, 2, 3 and 5 are contained in the fixes 1, 8, 7 and 10 of audit 1. Item 4 (unused equation number (4.5)) is no longer needed: the number is now used in Corollary 4.5.

**Additions with new content** (each needs a cross-check; details in `STATUS.md`, Section 3):
- Section 4.4: Proposition 4.4, Corollary 4.5, Remark 4.6, from `code_audit1/optional.diff`, applied without changes (result md5 3afd6161a3335f3883fe7e8c960f46a3, as the audit states).
- Corollary 1.6 with ψ, from `code_audit2/optional_spread.diff`, merged by hand with fix 4 of audit 1; the condition in the abstract.
- Remark 5.2 (better exponents in Theorem 1.5), after the proof of blind reconstruction A.

**Checks of the target** (hostile audit A, version of 05:12 PT; blind reconstruction A, version of 06:18 PT):

| Item | Where in the paper |
|---|---|
| Audit A, F1: bound for very small sets | Lemma 2.5(ii); factor C n^(7/2); ε_n does not depend on E or m |
| Audit A, F2: quadratic and Cantor-type frequency sets | paragraph after Theorem 1.7; Section 7.2 (1) |
| Audit A, F3: condition on n for counterexamples | Theorem 1.7: n ≥ n₀(c₀) |
| Audit A, F4: central version for small \|X\| | Proposition 1.1; large \|X\| by Lemma 2.5(i) |
| Audit A, recommended: lattice points in the sketch | Section 1.4 |
| Audit A, Remark S, O1–O3 | Lemma 2.5(ii), Theorem 1.7, Proposition 4.3 and Remark 6.1, (1.7) |
| Blind reconstruction A: no correction demanded | – |
| Blind reconstruction A: better exponents | Remark 5.2 |

Not used from the blind reconstruction: its bound for the ends (after the preprint of Zhang) and the smaller powers of n in front; they do not change any rate.

## Draft 1 (05:26–06:00 PT)
First complete version, 12 pages. Changes between 05:26 and 06:00 PT: the condition in the abstract, the hint "apply Theorem 2.1 at every point of E", the credit sentence, an explicit x₀ in the proof of Corollary 1.4, and "of equal length" in Section 1.3. Paper audit 1 checked these five changes.
