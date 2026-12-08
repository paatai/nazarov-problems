# Paper audit 1: `paper/sat-composition/main.tex` / `main.pdf`

**Status: PASS WITH FIXES.** The mathematics is correct and complete; I found no gap in any proof. Two statements outside the
proofs are false as written: the arc criterion in the abstract, and one sentence of §1.3. A third (a §1.3 bullet) needs the
qualifier J ≠ T. One relevant prior paper is not cited. A few presentation points need fixing. None of the fixes changes a
theorem, a proof or the scope.

Audited object: `main.tex` (md5 `65669d12a39c74b719f36a23dee34baa`) and `main.pdf` (md5 `475212468dabf716fd115f04d8a0c28e`),
13 pages; both md5 values match `STATUS.md`. Scope fixed by `targets/sat-composition/AUDIT.md` (coordinator verdict VERIFIED;
fixes R1–R4 and the rotation exclusion S4). Numbering is that of the compiled PDF. Line numbers refer to `main.tex`. The exact
replacement texts are in the code blocks below each table; they are LaTeX, to be pasted as they are.

## Required fixes

### Mathematical

| # | Location | Problem | Replacement |
|---|---|---|---|
| M1 | Abstract (line 48), the sentence beginning "As consequences we obtain, for maps that extend continuously to an open set V of the circle on which they are unimodular, the criterion …" | Two hypotheses of Corollary 8.3 are missing: "not a rotation" and "modulus less than 1 a.e. off V". Without them the criterion is false. Counterexamples: φ(z) = −z with V = T (Remark 8.4(a)). Also φ(z) = (z − 1/2)/(1 − z/2) with V = {e^{it} : cos t < 1/2}: there the modulus of φ′(e^{it}) is (3/4)/(5/4 − cos t) < 1, but C_φ is not SAT because φ is inner (Corollary 8.6). This is an R1 omission. | block M1 |
| M2 | §1.3, after Theorem B (line 112): "Whether $C_\varphi$ is SAT depends only on $E$ and on $\beta$ restricted to $E$." | False as written. The identity and z ↦ −z both have E = T and β ≡ 1, but only the identity is SAT. Theorem B, which this sentence summarizes, excludes the identity. | block M2 |
| M3 | §1.3, first bullet (line 116): "(take $V$ the interior of the arc $J$)" | If J = T is allowed, the weakened statement fails: φ(z) = −z satisfies the derivative bound on T and is not SAT. Under NS's hypothesis sup over D of the modulus of φ′ < 1, J = T cannot occur, but under the weakened bound it can. Remark 8.4(b) correctly assumes J ≠ T. | block M3 |

Block M1 (replaces the part of the sentence before the semicolon; the rest of the sentence, from "and, for inner functions",
is unchanged):
```latex
As consequences we obtain, for maps other than rotations that extend continuously to an open set $V$ of the circle on which they are unimodular and that have radial limits of modulus less than $1$ almost everywhere off $V$, the criterion $|\varphi'|\le1$ on $V$, which sharpens a sufficient condition of Nazarov and Shapiro;
```
Block M2:
```latex
For $\varphi$ other than the identity, whether $C_\varphi$ is SAT depends only on $E$ and on $\beta$ restricted to $E$.
```
Block M3:
```latex
(take $V$ the interior of the arc $J\ne\T$)
```

### Scope

No required fix. N167 SOLVED is supported by Theorems A and B. No rate is claimed: the abstract ends with "No rate of
convergence is obtained." and rates are Problem 1. Corollary 8.2, inequality (8.7), the non-SAT property of inner maps and the
method behind the "if" half of Corollary 8.3 are credited to Nazarov–Shapiro, and the novelty claims are hedged. **The LMMN
hedge must stay as it is** (§1.5: "we could read only its abstract"; the end of Remark 7.2). I could not obtain the full text
either (Details, §3).

### Citation

| # | Location | Problem | Replacement |
|---|---|---|---|
| C1 | §1.2 (line 74); Remark 7.2 (line 369); bibliography | Uncited prior work on exactly the question of Remark 7.2: M. Salehi Sarvestani, *Toeplitzness of weighted composition operators*, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8, doi:10.30495/MACA.2020.679850 (the DOI resolves; I read the full text). Its Propositions 3.1 and 3.2 are the weighted versions of [NS, Propositions 3.1, 3.2]. If the modulus of φ is < 1 a.e., the weighted operator is SAT with symbol 0. If φ(0) = 0, φ ≠ id, the weight ≢ 0 and the operator is SAT, then the modulus of φ is < 1 a.e. So it contains the case φ(0) = 0 of Remark 7.2. Its Theorem 3.3 is about adjoints. It has nothing for φ(0) ≠ 0, so the novelty claims are unaffected. | blocks C1(i)–(iii) |
| C2 | §1.2, fourth bullet (line 72): `\cite[p.~15]{NS}` | The paper gives [NS] page numbers from the 2005 preprint, and says so in the other two places: line 58 ("p. 2 of the authors' preprint dated December 1, 2005") and line 405 ("pp. 17–18 of the preprint"). It does not say so here. The published article occupies pp. 193–210, so "p. 15" cannot be found there. | block C2 |

Block C1(i), line 74, replaces "and weighted composition operators on Banach spaces of holomorphic functions \cite{LMMN}.":
```latex
and weighted composition operators on $H^2$ \cite{Sa} and on Banach spaces of holomorphic functions \cite{LMMN}.
```
Block C1(ii), Remark 7.2, inserted before "We do not know whether this remark is contained in \cite{LMMN}.":
```latex
For $\varphi(0)=0$ the equivalence also follows from \cite[Propositions~3.1 and~3.2]{Sa} together with Corollary~\ref{cor:origin}.
```
Block C1(iii), bibliography, after the item [Ru] (then update "Eighteen items" in `STATUS.md`):
```latex
\bibitem[Sa]{Sa}
M. Salehi Sarvestani, \emph{Toeplitzness of weighted composition operators}, Math. Anal. Contemp. Appl. \textbf{2} (2020), no.~1, 1--8. \doi{10.30495/MACA.2020.679850}
```
Block C2:
```latex
\cite[p.~15 of the preprint]{NS}
```

### Presentation

| # | Location | Problem | Replacement |
|---|---|---|---|
| P1 | §1.2 (line 74): "We use two lemmas from \cite{WAT}, but not its main theorem." | Inaccurate. The main theorem of [WAT] is invoked after Corollary 8.10 ("although $T_n\to0$ in the weak operator topology \cite{WAT}"). [WAT, §2.2, (2.1), Remark 5.6, Examples 7.2(b) and 7.5] are also cited. The intended, true, statement is about the proofs of Theorems A and B. | block P1 |
| P2 | Problem 1 (line 497): "… can decay arbitrarily slowly." | Stated without justification. It is true, and one line proves it. | block P2 |

Block P1:
```latex
The proofs of Theorems~\ref{thm:A} and~\ref{thm:B} use two lemmas from \cite{WAT}, whose short proofs we recall, but not its main theorem; the latter is used only in the illustration after Corollary~\ref{cor:infinite}.
```
Block P2 (replaces "can decay arbitrarily slowly."):
```latex
can decay arbitrarily slowly: if $\varphi=zu$ with $u$ outer and $|u|<1$ a.e.\ on $\T$, then $T_n1=u^n$ and $\|T_n1\|^2=\int_\T|u|^{2n}\dd m$, where $|u|$ on $\T$ can be prescribed.
```

### Recommended, not required

- O1. Remark 8.4(c) (line 405), "Excising small arcs around these points, one is in the situation of that proof." The
  argument is correct but is a sketch. The proof in [NS] treats one arc, and V may have infinitely many components.
  Suggested replacement:
  ```latex
  Keeping finitely many components of $V$ and compact subarcs of them that cover $V$ up to a set of small measure, and excising small arcs around these points, one is in the situation of that proof; its input \cite[Proposition~2.3]{NS} applies, since $\varphi$ is not a rotation and $|\varphi|<1$ a.e.\ off $V$.
  ```
- O2. Example 8.11 (line 486), "because $\sin x+\cos x\le\sqrt2<\pi/2$". The use of cos x ≥ 0 is implicit here. Suggested:
  ```latex
  because $\sin x+\cos x\le\sqrt2<\pi/2\le\frac\pi2(1+\cos x)$
  ```
- O3. Problem 2 (line 501), "our proof uses the Hilbert space structure only through Lemma 3.2 and the Cauchy–Schwarz
  inequality in Lemma 4.2". Lemma 3.3 also uses an H² result ([NS, Theorem 2.2]). Suggested:
  ```latex
  our proof uses the Hilbert space structure mainly through Lemma~\ref{lem:dual}, Lemma~\ref{lem:SATzero} (via \cite[Theorem~2.2]{NS}) and the Cauchy--Schwarz inequality in Lemma~\ref{lem:CC}
  ```
- O4. §1.1 (line 56), "If the sequence converges only in the weak operator topology, $T$ is ... (WAT)". The word "only"
  suggests that SAT operators are not WAT, which is false (SAT implies WAT). Suggested: delete "only".

## Details

(Written incrementally; sections follow.)
