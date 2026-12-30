Curated by Paata Ivanisvili

# REVISIONS — paper/mps-critical-length

## Version 2.1 (29 December 2026, 18:21 PT): notes on the later paper only

Nazarov's question, which this paper calls open, has a negative answer: `paper/mps-critical-length-counterexample`, Theorem 1.1 (sheet N138). No theorem, proof, constant or number of a statement changed. The new sentences were not read by the paper auditors.

Basis: version 2, final, `main.tex` md5 `7d7b6b0818406d4290131e315d7d9e68`, 22 pages. Result: `main.tex` md5 `9bd96994b12d0364162ddb98fa97dd88`, 23 pages.

1. **Date line.** Old: `\date{Version 2, 22 December 2026}`. New: `\date{Version 2.1, 29 December 2026}`.
2. **Abstract, last two sentences.** Old: `For general frequencies and coefficients Nazarov's question remains open. We describe what a counterexample would have to contain and the simplest case that we cannot decide.` New: `In general the inequality fails for $\Delta=1$, as is shown in a later paper. We describe what a counterexample must contain and the simplest case that we cannot decide.`
3. **End of Section 1.1, new paragraph:** `\emph{Added on 29 December 2026.} The question has a negative answer: by \cite[Theorem~1.1]{Iv3} there is no absolute constant in \eqref{eq:mps} for all $1$-separated sets, not even for real coefficients and for gaps less than $2$. The theorems of this paper are not affected, but the sentences that call the question open are outdated. Question~\ref{q:chains} remains open.`
4. **Bibliography, new entry** [Iv3] before [JKS]: `Curated by Paata Ivanisvili, \emph{The McGehee--Pigno--Smith inequality for real frequencies fails at the critical length}, 2026.`

## Version 2, final (22 December 2026, 14:02 PT)

**Status: final.** Two readers read the new parts completely (`AUDIT_paper_v2_1.md`, `AUDIT_paper_v2_2.md`; both ACCEPT WITH FIXES, 0 fatal, 0 major). All fixes are applied, see the table below. Reason for version 2: Theorems E and F of the sheet N138 (`targets/mps-alternating-cosets`, both with hostile audit and blind reconstruction, level 1). Theorem E answers the last question of version 1 and Question 9.2 of `paper/mps-inequality`; Theorem F answers Question 9.4(a) there for every θ ∉ ½+ℤ, for sets with λ_j − λ_1 ≤ Qj.

Basis: version 1, final, `main.tex` md5 `ce163593cbfa70fa2cc21dce4a97a8a0`, 15 pages. Result: `main.tex` md5 `7d7b6b0818406d4290131e315d7d9e68`, 22 pages; three runs of pdflatex without warnings, no overfull or underfull boxes. The abstract has 1917 characters (arXiv limit 1920).

**New:** Section 1.6 with Theorems 1.9 and 1.11 and Corollaries 1.10 and 1.12, and Section 9 with complete proofs (about 7 pages).

- *Theorem 1.9: for Q ≥ 1 and 0 < κ ≤ 1 there is c(Q,κ) > 0 such that ∫_I|Σa_je(λ_jt)|dt ≥ cΣ|a_j|/j for all complex a_j, if the λ_j are 1-separated, λ_j − λ_1 ≤ Qj, and they are the disjoint union of lattice runs, in increasing order and in arbitrary cosets of ℤ, whose starting ranks satisfy r_{i+1} ≥ (1+κ)r_i for i ≥ 2. Corollary 1.10: an absolute constant for all chains of dyadic blocks θ_i + {2^i,…,2^{i+1}−2}.*
- *Theorem 1.11: for 0 ≤ η < ½ and Q ≥ 1 the same inequality holds with c = c_3(1−2η)²/(1+Q), c_3 > 0 absolute, if the λ_j are 1-separated, λ_j − λ_1 ≤ Qj, and their residues modulo 1 lie in one arc of length η. Corollary 1.12: a constant c(θ,Q) for all 1-separated subsets of ℤ ∪ (θ+ℤ) with λ_j − λ_1 ≤ Qj, θ ∉ ½+ℤ.*

The numbers of all other theorems, lemmas and equations of Sections 1–8 are unchanged. Section 9 of version 1 is now Section 10 (Remark 9.1 → 10.1; Question 9.2 → 10.2 with another content; Remark 9.3 is removed), Sections 1.6 and 1.7 are now 1.7 and 1.8. No theorem, proof or constant of version 1 has changed.

**Against draft 1 of version 2** (12:53 PT): Section 9 begins with Lemma 9.1, the former "End of the proof", now used for both theorems; its third hypothesis is the weaker bound 2^{3k/2}y^{−2}. The rest of the proof of Theorem 1.9 is Section 9.1 without a change of the argument (numbers: 9.1 → 9.2, 9.2 → 9.3, 9.3 → 9.4, 9.4 → 9.5, 9.5 → 9.6). New are Section 9.2, Theorem 1.11, Corollary 1.12 and the text on them.

**Where the proofs come from** (files in `targets/mps-alternating-cosets/`).

| Paper | Source | Differences from the source |
|---|---|---|
| Theorem 1.9, Corollary 1.10 | `constructor_A.md`, Theorem 1 and Corollary 2 (hostile audit and blind reconstruction VALID) | none; Q = 2 in the corollary, as in the blind reconstruction |
| Lemma 9.1 | `constructor_A.md`, Section 5; `constructor_A2.md`, Section 4; small frequencies with Ingham's inequality as in `blind_reconstruction_A.md`, Section 2 | one lemma for both theorems; blocks by position; explicit constants; uses Lemmas 2.1 and 2.6 of the paper |
| Proposition 9.2 | `blind_reconstruction_A.md`, Theorem 1′ | none in the statement |
| Lemma 9.3 | `constructor_A.md`, Lemma 3; the closed formula with two reciprocal Gamma functions is that of `blind_reconstruction_A.md`, 3.2 | one lemma for junctions on the whole line; the growth in the plane follows from the closed formula, without the Phragmén–Lindelöf principle |
| Choice of the junctions | compensation on the half-axis without frequencies: `constructor_A.md`, 3.2; eight junctions with the exponent −¼ for the decay: `blind_reconstruction_A.md`, 3.3 | **new (N1):** the power α_i at p_i is compensated by two junctions near −p_i/ϱ and −ϱp_i with the exponents −α_i/2, not by a continuous displacement of the zeros. So Lemma 4 of the constructor (comparison of sums and integrals) is not needed |
| Lemma 9.4 | `constructor_A.md`, Lemma 5 | same statement; proof for the new junctions |
| Proposition 9.5 | `constructor_A.md`, Proposition 6 | blocks by position, not by rank; **new proof of the L² bound (N2):** Parseval's identity on the coset of the run that carries the data. There the function is known on the run itself, and elsewhere absolute values suffice. So the Hilbert transform (Lemma 7 of the constructor) is not needed |
| Remark 9.6 | version 1, second paragraph after Question 9.2 | moved; the last four sentences are new |
| Theorem 1.11, Corollary 1.12 | `constructor_A2.md`, Theorem 2 and Corollary 3 (hostile audit and blind reconstruction VALID) | none; the explicit constant is that of the sheet (Theorem F) |
| Proposition 9.7 | `blind_reconstruction_A2.md`, Section 5, remark 3; sheet, proof of Theorem F | explicit constant |
| Lemma 9.8 | `constructor_A2.md`, Lemma 1 (Kadec's proof) | stated with the constant A; only the lower bound and duality are used, not the completeness |
| Proof of Proposition 9.7: completion | `blind_reconstruction_A2.md`, Section 1; sheet, Step 1 | min Λ = 1 in place of n_1 = 1 |
| Proof of Proposition 9.7: multiplier | sheet, Theorem F, Step 2 (the same function) | **new (N3):** it is estimated only for y ≥ 0 and at the points of ½+ℤ, where the terms cancel in pairs |
| Proof of Proposition 9.7: T_k | `constructor_A2.md`, Proposition 4 | **new (N3):** the L² bound and the maximum of T_k are read off from the values of the transform on ½+ℤ (Parseval's identity; the coset ½+ℤ is used also in `blind_reconstruction_A2.md`, 3.4). So no estimate near the poles of the multiplier is needed (Lemmas 2(c) and 3(b) of the constructor; 3.2 of the blind reader) |

Both theorems have two complete proofs, checked independently. The proofs in the paper are shorter. Both readers of version 2 checked their new steps (N1)–(N3) line by line and found them complete and correct. (Reader 1 made the blind reconstructions of both theorems. Reader 2 had no part in the work on them.) Numerical tests: `code_check_v2/` (evidence only). For Theorem 1.9: Lemmas 9.3 and 9.4 and Proposition 9.5; the norms of T_k level off as k and the number of the runs grow. For Theorem 1.11 (`check_arc.py`): (9.18); the functions T_k for η = 0.25, 0.4, 0.48 without any truncation; interpolation errors about 1e-8; Parseval's identity gives the same norm on two different cosets.

**Fixes of the two readings of draft 2** (`main.tex` 5d9846e5246107d76584e208464498fb). R1 = `AUDIT_paper_v2_1.md` (m1–m7), R2 = `AUDIT_paper_v2_2.md` (I1–I4). No statement, constant or number changed.

| Place | Fix | Source |
|---|---|---|
| Abstract | "in a fixed arc shorter than ½" | R1-m1 |
| Section 1.5, last paragraph | the condition λ_j − λ_1 ≤ Qj; starting ranks, not points; the exact statement for θ in place of ½ | R1-m2 = R2-I1; text of R1 |
| Section 1.7, idea of Theorem 1.9 | the transform of T has to be small far above the block, and where this comes from | R1-m3 |
| Lemma 9.3, Case 2 | why ζ₀ − 1 is a zero | R1-m4 |
| Proposition 9.5 | the two cases behind the constant 2/7 | R1-m5 |
| Remark 9.6 | λ in the i-th and μ in the (i+1)-st block, μ − λ = x + y + g | R1-m6 = R2-I2; merged |
| Proposition 9.7 | "So … Hence" in place of "In particular … in particular … So" | R1-m7 |
| Section 10, after Question 10.2 | the constant depends on θ | R2-I3 |
| Section 10, last paragraph | what is not decided: a constant that does not depend on n and L | R2-I4 |

**Changed lines.** Each old text occurs exactly once in version 1. For the full texts compare `main_v1.tex` and `main.tex`.

1. **Title page, new line \date after \author.** Version 1 l. 35, version 2 l. 35–36.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}} / \date{Version 2, 22 December 2026}`
2. **Abstract, new sentence after the sentence on the runs that may be added.** Version 1 l. 41, version 2 l. 42.
   - Old: `The frequencies in $\theta+\mathbb Z$ are arbitrary, and boundedly many long runs in other cosets of $\mathbb Z$ may be added. We also prove the inequality`
   - New: `The frequencies in $\theta+\mathbb Z$ are arbitrary, and boundedly many long runs in other cosets of $\mathbb Z$ may be added. The same holds if $\lambda_j-\lambda_1\le Qj$ and either the frequencies form a chain of runs in arbitrary cosets of $\mathbb Z$ whose starting ranks grow geometrically, or their residues modulo $1$ lie in a fixed arc shorter than $\frac12$, for example in $\{0,\theta\}$ with $0<\theta<\frac12$. We also prove the inequality`
3. **Section 1.1, last paragraph.** Version 1 l. 61, version 2 l. 62.
   - Old: `in which the number of pieces is not bounded (Section~\ref{ss:critical}). And we prove it`
   - New: `in which the number of pieces is not bounded (Sections~\ref{ss:critical} and~\ref{ss:chains}). And we prove it`
4. **Section 1.5, end of the last paragraph; new Section 1.6 (Theorems 1.9 and 1.11, Corollaries 1.10 and 1.12).** Version 1 l. 168, version 2 l. 169–207.
   - Old: `We cannot decide the question for them (Section~\ref{s:open}).`
   - New: two sentences in place of it (for sets with λ_j − λ_1 ≤ Qj the answer is positive if the starting ranks grow geometrically, and for every θ ∉ ½+ℤ in place of ½; open for ℤ and ½+ℤ and equal lengths). Then the new Section 1.6 with Theorems 1.9 and 1.11, Corollaries 1.10 and 1.12 and the remarks on them.
5. **Section 1.7 (before: 1.6), two new paragraphs at the end.** Version 1 l. 177, version 2 l. 216–220.
   - New: one paragraph each with the idea of the proof of Theorem 1.9 and of Theorem 1.11. The old text is unchanged.
6. **Section 1.8 (before: 1.7), Credit.** Version 1 l. 180, version 2 l. 223.
   - Old: `occur in the proof of Kahane's theorem \cite[Lemme~6]{Ka}. As far as we know, Theorems~\ref{thm:main1}, \ref{thm:main2} and~\ref{thm:main3} are new.`
   - New: `occur in the proof of Kahane's theorem \cite[Lemme~6]{Ka}. Interpolation by means of entire functions that behave like powers of the distances from given points is standard in the theory of Paley--Wiener spaces, see Lyubarskii and Seip \cite{LS}. The lower $L^2$ bound in Section~\ref{ss:proofarc} is due to Kadec \cite{Kad}. As far as we know, Theorems~\ref{thm:main1}, \ref{thm:main2}, \ref{thm:main3}, \ref{thm:main4} and~\ref{thm:main5} are new.`
7. **New Section 9 before the last section (which becomes Section 10).** Version 1 l. 581, version 2 l. 624–922.
   - New: the complete Section 9. The title of the next section is unchanged.
8. **Section 10 (before: 9), new Question 10.2 with new text in place of Question 9.2, the two paragraphs after it and Remark 9.3.** Version 1 l. 591–607, version 2 l. 932–944.
   - Old: Question 9.2 (is the constant uniform for the chains of dyadic blocks alternately in ½+ℤ and ℤ?); two paragraphs on it; Remark 9.3 ("a plan; nothing in this remark is proved", with numerical values).
   - New: Question 10.2 (n runs of L consecutive elements, alternately in ℤ and ½+ℤ), one paragraph on what is known for these sets, one informal paragraph on where the proofs of Theorems 1.9 and 1.11 stop, one paragraph on a second open case (gaps 5/3 between the runs). The second old paragraph (no uniform L² bound) is now Remark 9.6. Remark 9.3 is removed: Theorem 1.9 gives more than its plan. So the scripts `code/free_points.py` and `code/cleared_zones.py` are no longer mentioned in the paper.
9. **Bibliography, new entry [Kad] after [Ka].** Version 1 l. 644, version 2 l. 981–984.
   - Old: `\bibitem[Ko]{Ko}`
   - New: `\bibitem[Kad]{Kad} / M.~I.~Kadec, \emph{The exact value of the Paley--Wiener constant}, Dokl. Akad. Nauk SSSR \textbf{155} (1964), 1253--1254 (Russian); English transl., Soviet Math. Dokl. \textbf{5} (1964), 559--561. // \bibitem[Ko]{Ko}`
10. **Bibliography, new entry [LS] after [Ko].** Version 1 l. 647, version 2 l. 987–990.
   - Old: `\bibitem[MPS]{MPS}`
   - New: `\bibitem[LS]{LS} / Yu.~I.~Lyubarskii and K.~Seip, \emph{Complete interpolating sequences for Paley--Wiener spaces and Muckenhoupt's $(A_p)$ condition}, Rev. Mat. Iberoamericana \textbf{13} (1997), no.~2, 361--376. // \bibitem[MPS]{MPS}`
11. **Bibliography, new entry [Yo] at the end.** Version 1 l. 656, version 2 l. 999–1002.
   - Old: `\end{thebibliography}`
   - New: `\bibitem[Yo]{Yo} / R.~M.~Young, \emph{An Introduction to Nonharmonic Fourier Series}, Academic Press, New York, 1980; revised first edition, San Diego, 2001. // \end{thebibliography}`

---

## Version 1

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 6d047395bc81ce169a2a550347a67da7 | 658 lines, 14 pages; read completely by both paper auditors |
| **final** | ce163593cbfa70fa2cc21dce4a97a8a0 | 658 lines, 15 pages; this version (06:12 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (I1–I6, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (M1, m1–m5, `code_audit2/fixes.diff`), N = found while the merge was prepared, in neither audit. These are all changes.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract; Section 1.1, last paragraph; Section 9, after Question 9.2 | "if the arguments of the nonzero coefficients lie in a fixed arc of length less than π"; before: "if the coefficients lie in a half-plane". Theorem 1.7 bounds the integral by ΣRe(ω̄a_j)/j, and for real coefficients of both signs this is 0 | A1-I1, A2-M1 | A2 ("nonzero": the number 0 has no argument) |
| Abstract | "on intervals of every length that are centred at 0"; before: "intervals of every length". The condition on the arguments is not invariant under translations in t; for λ_j = j, a_j = 1 the integral over [¼, ¾] is at most √2/2 for all N. Both audits had kept the old words | N | — |
| Section 1.2, before Corollary 1.4 | the survey [JS, Section 5, Question 3] asks for a quantitative version; an argument of Haraux gives an explicit L² bound | A1-I3 | A1, with [JS, Section 2.3] in place of [JS, Corollary 2.6]: the corollary only states that a constant exists, the explicit constant is in the lines after its proof |
| After Theorem 1.7 | real coefficients of both signs satisfy the hypothesis with ω = i, but then the right-hand side is 0; by Remark 9.1 it is enough to answer the question for them | A1-I1 (3), A2-m1 | merged: first half A2, reference to Remark 9.1 from A1 |
| After Theorem 1.7 | one sentence with the example for [¼, ¾] | N | — |
| Section 1.4, Bonami–Révész | how their Theorem 5 gives the assertion: exponent 1, gaps at least 2, the set ¼ < \|t\| < ½, then t replaced by t/2 | A1-I4, A2-m2 | merged |
| Section 1.6, last paragraph | "For Theorem 1.7 all u_k can be taken equal"; before: "For coefficients in a half-plane all u_k can be equal" | N, follows from A1-I1 = A2-M1 | — |
| Section 1.7 | credit: on intervals longer than the density, biorthogonal functions with quadratically decaying Fourier transforms occur in the proof of Kahane's theorem [Ka, Lemme 6] (compared with p. 304 of the source) | A1-I2 | A1 |
| Remark 9.3 | "all integers in [−δp, p+δp] are removed"; before: "all integers at distance at most δp from S" (compared with the script) | A1-I5 | A1 |
| Bibliography, [BR] and [We] | "numbering as in the arXiv version" | A2-m3 | A2 |
| `code/free_points.py`, `code/cleared_zones.py`, first line | "Evidence for Remark 9.3"; before: "the remark on critical chains (Section 8)" | A1-I6, A2-m4 | A1 |

A2-m5 and the same change of A2-M1 in the other paper: see `paper/mps-inequality/REVISIONS.md`, "Version 4".

## Correction of the note of version 2.1 (29 December 2026, 19:49 PT)

One sentence at the end of Section 1.1. Old: `Question~\ref{q:chains} remains open.` New: `The example does not decide Question~\ref{q:chains}.` Reason: paper audit 2 of `paper/mps-critical-length-counterexample`. No theorem, proof, constant or number changed. `main.tex` md5 `b0e8cc95eb2751d3851d2f370c055c5e`, 23 pages.
