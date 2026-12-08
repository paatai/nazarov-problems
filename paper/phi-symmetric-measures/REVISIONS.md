# Revisions — paper/phi-symmetric-measures

## Revision 1 (2026-12-08, from the two paper audits)

- Audited version: `main.tex` md5 29fba21cf8adfce82f96af9c45eb93b1 (852 lines), `main.pdf` md5
  d978f08a513a018e6c2db1852d7faf05 (19 pp.).
- Revision 1: `main.tex` md5 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines), `main.pdf` md5
  f6c8b613a0da35884c1d008c6409812e (19 pp.).
- Paper audit 1 (`AUDIT_paper_1.md`) and paper audit 2 (`AUDIT_paper_2.md`) both returned PASS WITH FIXES. Every required
  fix is applied with the auditor's exact replacement text: audit 1 F1–F6 and audit 2 fixes 1–3. Two passages are addressed by
  both audits; for each, one auditor's text was applied, as explained below.
- `main.tex` differs from the audited version in exactly seven lines (52, 95, 153, 162, 631, 638, 795; each change stays within
  its line, so the line numbers are the same before and after). No other statement, proof or constant changed. The author line,
  the PDF metadata (Title, Author, empty Creator and Producer) and the acknowledgment line are unchanged.
- Build: four pdflatex passes in place (15:07 UTC). No warnings, no undefined references or citations, no over- or underfull
  boxes; 19 pp.; auxiliary files removed. `code/` and the auditors' folders `code_audit1/`, `code_audit2/` were not changed.

| # | Location (line) | Audit | Change |
|---|---|---|---|
| 1 | Abstract (52) | audit 1 F1 and audit 2 fix 1 (same passage); **audit 2's text applied** | false support claim for the three-coset family replaced |
| 2 | §1.2, paragraph after Definition 1.1 (95) | audit 2 fix 3 | justification that admissible φ belong to 𝔉 completed |
| 3 | §1.5 (153) | audit 1 F2 and audit 2 fix 2 (same passage); **audit 1's alternative F2 text applied** | [Ma2, Lemma 3.6] attributed to the commented-out passage of the [JNT] TeX source |
| 4 | §1.6 Scope (162) | audit 1 F5 | the open large-scales problem on the line added |
| 5 | §6.3, opening paragraph, before the proof of Theorem D (631) | audit 1 F6 | "only [JNT, Lemma 4.1]" restricted to Lemmas 4.1–4.4 |
| 6 | Proof of Theorem D, last sentence (638) | audit 1 F4 | translation step for the 𝒥_d conclusion added |
| 7 | Problem 4 (795) | audit 1 F3 | "every non-zero measure" |

The auditors cite the same lines, except that audit 2 cites the abstract as line 51 and fix 3 as line 97 (the lines are 52 and 95).

### 1. Abstract (line 52): audit 1 F1 / audit 2 fix 1
Old (the end of the sentence that begins "In the plane, the counting measure on the vertices of the hexagonal tiling, and more
generally a triangular lattice with weights that are constant on the three cosets of a sublattice of index three,"):
> is $\varphi$-symmetric for every $\varphi$, but its support is not symmetric about each of its points; the reason is a rotation by $2\pi/3$ about every point of the support.

New (audit 2, fix 1, verbatim):
> is $\varphi$-symmetric for every $\varphi$, because the rotation by $2\pi/3$ about any point of the support preserves it; but, unless the three weights are equal or two of them vanish, it is not invariant under the point reflection about each point of its support, and for the hexagonal tiling the support itself is not symmetric about each of its points.

Choice. Both replacements are correct. Audit 2's text is the more precise of the two, for three reasons.
- It says what the rotation explains: the φ-symmetry (Lemma 5.1(b) and Lemma 2.3, combined in Proposition 5.2).
- It names the property that fails for non-exceptional weights: invariance under the point reflection about each point of the
  support (Lemma 5.4). The members of 𝒥_d have this invariance (Lemma 2.4(c)), so audit 1's conclusion "not of the expected
  form" (Proposition 5.6) follows from it.
- It keeps the statement about the support only for the hexagonal tiling (the remark after Proposition 5.2).

Audit 1's text ("... and, unless the three weights are equal or two of them vanish, not of the expected form. The reason is a
rotation by $2\pi/3$ about every point of the support.") does not say which property the rotation is the reason for.

### 2. §1.2 (line 95): audit 2 fix 3
Old:
> and $\varphi>0$ on $[0,b_\varphi)$ by monotonicity.

New (verbatim):
> $\varphi>0$ on $[0,b_\varphi)$ by the definition of $b_\varphi$, and $\varphi=0$ on $(b_\varphi,\infty)$ because $\varphi$ is non-negative and non-increasing.

Audit 1's optional O1 addresses the same sentence; it is covered by this fix and was not applied separately.

### 3. §1.5 (line 153): audit 1 F2 / audit 2 fix 2
Old:
> it is Exercise~2 of Chapter~20 of Mattila's book \cite{Ma1}, and it is obtained in the proof of \cite[Lemma~3.6]{Ma2}.

New (audit 1, F2, alternative text, verbatim):
> it is Exercise~2 of Chapter~20 of Mattila's book \cite{Ma1}; a commented-out passage of the \TeX{} source of arXiv:1612.04754v1 (lines 912--923) states that it also follows by repeating the proof of \cite[Lemma~3.6]{Ma2}, which we have not consulted.

Choice. Three texts were available:
- audit 1's preferred option, deleting the clause;
- audit 1's alternative, attributing the claim to the commented-out passage;
- audit 2's fix 2, also attributing it: "and a passage that is commented out in the \TeX{} source of arXiv:1612.04754v1
  (lines 912--923) says that it can be obtained by repeating the proof of \cite[Lemma~3.6]{Ma2}."

The two attributing texts are more precise than deletion: the source of the remark becomes explicit instead of being dropped.
Of the two, audit 1's alternative is the more precise:
- it gives the line numbers;
- it follows the passage's own wording ("by repeating of the proof of Lemma 3.6 of [Mat2]", [JNT] TeX line 915);
- it says in place that [Ma2] was not consulted, which agrees with §1.4.

### 4. §1.6 Scope (line 162): audit 1 F5
Old:
> Whether every $\varphi$-symmetric measure on $\R^2$ has Gaussian growth, the description of discrete symmetric measures in the plane, and the non-discrete case in dimensions $d\ge3$ remain open;

New (verbatim):
> Whether every $\varphi$-symmetric measure on $\R^2$ has Gaussian growth, the description of discrete symmetric measures in the plane, the non-discrete case in dimensions $d\ge3$ and, on the line, whether the condition at the large scales $t\ge T$ alone suffices for the conclusion of Theorem~\ref{thm:A} (Problem~\ref{prob:large}) remain open;

### 5. §6.3 (line 631): audit 1 F6
Old:
> only \cite[Lemma~4.1]{JNT}, which is not used, assumes power growth.

New (verbatim):
> of \cite[Lemmas~4.1--4.4]{JNT}, only Lemma~4.1, which is not used, assumes power growth.

Audit 2's optional O1 proposes the same change, with `\cite[Lemma~4.1]{JNT}` in place of "Lemma~4.1". Audit 1's required text
was applied.

### 6. Proof of Theorem D (line 638): audit 1 F4
Old:
> If $0\in S$, Lemma~\ref{lem:J1} shows that $\mu$ belongs to $\cJ_1$ on $L$, hence to $\cJ_d$.

New (verbatim):
> Since the list of Theorem~\ref{thm:A} is invariant under translations, the original measure is one of these measures placed on the line $L+x_0$. If $0$ lies in its support, this line passes through $0$, and Lemma~\ref{lem:J1}, applied on it, shows that the original measure belongs to $\cJ_1$ on $L+x_0$, hence to $\cJ_d$.

### 7. Problem 4 (line 795): audit 1 F3
Old:
> Is every measure $\mu$ on $\R$ with $H_\mu(x,t)=0$

New (verbatim):
> Is every non-zero measure $\mu$ on $\R$ with $H_\mu(x,t)=0$

### Not applied
The coordinator's instruction for revision 1 is that no other statement, proof or constant may change. So these optional
suggestions are not applied:
- audit 1: O2 (s ≥ 0 at the start of the proof of Corollary 6.6), O3 ("given Mattila's description," at line 150), O4 (cite
  Lemma 5.4 at line 119), O5 ("x_1 ≠ x_2" in Lemma 6.1, Step 1) and O6 (drop the folklore sentence);
- audit 2: O2 (also cite [Ma3, §10.3] at line 144).

Audit 1's O1 and audit 2's O1 are covered by changes 2 and 5. Audit 2's O3 asks for no change.

The remark on `STATUS.md` in audit 1 F6 and audit 2's O4 concern `STATUS.md`, not the paper. They are applied there: [JNT, Lemma
4.6] also assumes power growth. The Credits paragraph and flagged item 8 of `STATUS.md` were updated for change 3.
