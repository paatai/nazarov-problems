# Paper audit 1 — paper/phi-symmetric-measures

Audited version: `main.tex` md5 29fba21cf8adfce82f96af9c45eb93b1 (852 lines), `main.pdf` md5 d978f08a513a018e6c2db1852d7faf05 (19 pp.).
Both md5s were re-checked at the end of the audit and are unchanged.
Auditor: paper auditor 1, 2026-12-08, from about 14:30 UTC (report skeleton 14:33) to about 15:05 UTC. Scratch: `code_audit1/` (my own exact check) and `/tmp/phi_paper_audit1/`
(build copy, Crossref and arXiv records, arXiv sources of [CS] and [Vi]). I did not read `AUDIT_paper_2.md` or the other auditor's scratch.

## Verdict

**PASS WITH FIXES.** All the mathematics is correct. Every result stated as proved has either been verified (hostile audit plus a
blind reconstruction) or is fully proved in the paper, and I checked each proof line by line. The PDF is byte-identical to a
fresh build of `main.tex`. Six textual fixes are required (F1–F6 below). None of them changes a theorem, a proof strategy or a
claimed answer:

- F1: a false sentence in the abstract about the three-coset family;
- F2: an attribution to [Ma2, Lemma 3.6] that rests only on a commented-out passage of the [JNT] TeX source;
- F3: Problem 4 omits "non-zero";
- F4: a small gap at the end of the proof of Theorem D (the translation step);
- F5: §1.6 Scope omits the open large-scales problem on the line;
- F6: a literally false sentence in §6.3 about which JNT lemmas assume power growth.

Optional improvements O1–O6 follow the required fixes.

## 1. Required fixes (exact text)

Each "old" string occurs exactly once in `main.tex`.

**F1 (abstract, line 52; mathematical misstatement).** The abstract says that the three-coset measures have a support that is
not symmetric about each of its points. If all three weights are positive, the support is the whole triangular lattice
$A^\sharp$, which is a group and therefore symmetric about each of its points. The body of the paper is correct (§1.3 after
Theorem B, Lemma 5.4, Proposition 5.6): such a $\mu_w$ fails only the measure-level reflection invariance. My script
(`code_audit1/`, part B) finds 24 non-exceptional weight vectors in $\{0,1,2,3\}^3$ whose support is symmetric about every
point; all of them have three positive weights.

Replace
> In the plane, the counting measure on the vertices of the hexagonal tiling, and more generally a triangular lattice with weights that are constant on the three cosets of a sublattice of index three, is $\varphi$-symmetric for every $\varphi$, but its support is not symmetric about each of its points; the reason is a rotation by $2\pi/3$ about every point of the support.

by
> In the plane, the counting measure on the vertices of the hexagonal tiling is $\varphi$-symmetric for every $\varphi$, but its support is not symmetric about each of its points; more generally, a triangular lattice with weights that are constant on the three cosets of a sublattice of index three is $\varphi$-symmetric for every $\varphi$ and, unless the three weights are equal or two of them vanish, not of the expected form. The reason is a rotation by $2\pi/3$ about every point of the support.

**F2 (§1.5, line 153; unsupported attribution).** The paper says that Theorem A for $\varphi=\one_{[0,1)}$ "is obtained in the
proof of [Ma2, Lemma 3.6]". The paper itself says (line 144) that [Ma2] was not consulted, and STATUS item 8 confirms that the
claim rests on [JNT] TeX lines 912–923. That passage is commented out: it is part of an abandoned argument, and shortly before it
(line 905) the source has the remark "Issue: Doubling sequences of radii not sufficient ...". It also says something weaker:
the classification follows "by repeating of the proof of Lemma 3.6 of [Mat2]". The book exercise is enough as the credit.

Replace
> it is Exercise~2 of Chapter~20 of Mattila's book \cite{Ma1}, and it is obtained in the proof of \cite[Lemma~3.6]{Ma2}.

by (preferred)
> it is Exercise~2 of Chapter~20 of Mattila's book \cite{Ma1}.

or, to keep the pointer, in the style §1.1 already uses for unprinted text,
> it is Exercise~2 of Chapter~20 of Mattila's book \cite{Ma1}; a commented-out passage of the \TeX{} source of arXiv:1612.04754v1 (lines 912--923) states that it also follows by repeating the proof of \cite[Lemma~3.6]{Ma2}, which we have not consulted.

[Ma2] stays cited elsewhere (lines 66, 144, 153, 159 and 727), so the bibliography entry is still needed.

**F3 (Problem 4, line 795; ill-posed as written).** Theorem A lists only non-zero measures. The zero measure satisfies the
hypothesis of Problem 4 vacuously, so the question as written has the trivial answer "no".

Replace
> Is every measure $\mu$ on $\R$ with $H_\mu(x,t)=0$

by
> Is every non-zero measure $\mu$ on $\R$ with $H_\mu(x,t)=0$

**F4 (proof of Theorem D, line 638, last sentence; gap).** The proof begins "Translating, we may assume $x_0=0$". After this
translation $0\in S$ always holds, so the final sentence "If $0\in S$, ..." concerns only the translated measure, where its
hypothesis is automatic. The last assertion of Theorem D ("$\mu\in\cJ_d$ if $0\in\supp\mu$") is about the original measure,
and $\cJ_d$ is not translation invariant. So the reduction does not cover that assertion as written. The missing step is
short: the list of Theorem A is translation invariant.

Replace
> If $0\in S$, Lemma~\ref{lem:J1} shows that $\mu$ belongs to $\cJ_1$ on $L$, hence to $\cJ_d$.

by
> Since the list of Theorem~\ref{thm:A} is invariant under translations, the original measure is one of these measures placed on the line $L+x_0$. If $0$ lies in its support, this line passes through $0$, and Lemma~\ref{lem:J1}, applied on it, shows that the original measure belongs to $\cJ_1$ on $L+x_0$, hence to $\cJ_d$.

**F5 (§1.6 Scope, line 162; scope incomplete).** Scope lists three open problems (Gaussian growth in the plane, discrete
planar symmetric measures, the non-discrete case for $d\ge3$). It omits the fourth, large scales on the line, which is stated
only in Remark 3.8 and Problem 4. STATUS.md says that "the abstract, §1.6 and §7" state all four; §1.6 does not.

Replace
> Whether every $\varphi$-symmetric measure on $\R^2$ has Gaussian growth, the description of discrete symmetric measures in the plane, and the non-discrete case in dimensions $d\ge3$ remain open;

by
> Whether every $\varphi$-symmetric measure on $\R^2$ has Gaussian growth, the description of discrete symmetric measures in the plane, the non-discrete case in dimensions $d\ge3$ and, on the line, whether the condition at the large scales $t\ge T$ alone suffices for the conclusion of Theorem~\ref{thm:A} (Problem~\ref{prob:large}) remain open;

**F6 (§6.3, line 631; false as written).** The sentence "only [JNT, Lemma 4.1], which is not used, assumes power growth" is
false as a statement about [JNT, §4]. Lemma 4.6 (TeX line 1082: "Suppose that $\mu$ is a $\varphi$-symmetric measure with
power growth") and Proposition 4.7 also assume it, and the paper's own §1.4 (line 150) says that [JNT, Lemma 4.6] "needs
power growth there". The intended statement concerns Lemmas 4.1–4.4, and for those it is true (checked in the source:
Lemma 4.1 at line 892 assumes (4.1); Lemmas 4.2, 4.3 and 4.4 at lines 927, 974 and 1003 do not). The same inaccuracy appears
in STATUS.md ("Lemma 4.1 (the only lemma of §4 that assumes power growth)") and should be corrected there too.

Replace
> only \cite[Lemma~4.1]{JNT}, which is not used, assumes power growth.

by
> of \cite[Lemmas~4.1--4.4]{JNT}, only Lemma~4.1, which is not used, assumes power growth.

I applied F1–F6 to a copy in `/tmp/phi_paper_audit1/fixed/` (and separately the alternative F2 in `fixed_alt/`). Both
versions build with four pdflatex passes, with no warnings, undefined references or over- or underfull boxes, and both stay at
19 pages. After applying the fixes, update the md5s in STATUS.md and its Credits paragraph (for F2).

## 2. Optional improvements (not required for PASS)

- **O1 (line 95).** In "and $\varphi>0$ on $[0,b_\varphi)$ by monotonicity", positivity on $[0,b_\varphi)$ follows from the
  definition of $b_\varphi$. Monotonicity (with continuity) is what gives $\varphi=0$ on $[b_\varphi,\infty)$, and the
  sentence does not say this. Suggested: "and $\varphi>0$ on $[0,b_\varphi)$ by the definition of $b_\varphi$, while
  $\varphi=0$ on $[b_\varphi,\infty)$ because $\varphi$ is continuous and non-increasing."
- **O2 (proof of Corollary 6.6, line 646).** Theorem D is stated for $s\ge0$, and "the lower bound for large $r$ forces $s=0$"
  only gives $s\le0$. In both places $s\ge0$ is automatic, because $C^{-1}r^s\le\mu(B(x,1))$ for $r<1$. Suggested: start the
  proof with "Letting $r\to0$ in the lower bound shows $s\ge0$."
- **O3 (line 150).** "So, for planar measures with Gaussian growth, the failure of the expectation is confined to purely
  atomic measures" follows from the conditional Corollary F. Suggested: insert ", given Mattila's description," after
  "Gaussian growth".
- **O4 (line 119).** "and $\mu_w$ is not, unless the three weights are equal or two of them vanish
  (Proposition~\ref{prop:Hnot})". The non-invariance itself is Lemma 5.4. Suggested: "(Lemma~\ref{lem:cosets} and
  Proposition~\ref{prop:Hnot})".
- **O5 (Lemma 6.1, Step 1, line 571).** "$h$ vanishes for at most one $s$" needs $e\ne0$. Suggested: "Let $x_1\ne x_2$ in
  $B(x_0,r)$"; the case $x_1=x_2$ is trivial.
- **O6 (line 155).** The "folklore" sentence about equilibrium of honeycomb vertices has no citation. It is harmless as worded,
  but it could be dropped, since nothing depends on it.

## 3. Checklist

### (1) Statements and proofs, line by line

I read the whole paper and checked every proof, including all writer's additions. I found no mathematical error beyond F1
(abstract only) and F4 (exposition of a reduction).

- **§2.** Lemma 2.1: (a)–(b) are standard. In (c), Dynkin's π–λ theorem is applied to the Jordan parts on the π-system
  $\{(0,r):0<r\le\eps\}$, which contains $(0,\eps)$. In (d), the closed-ball π-system $\{(0,r]\}$ gives (2)⇒(3), and
  (4)⇒(1),(2) via $\psi=\one_{[0,r)}$ and $\psi=\one_{[0,r]}$. Lemmas 2.2 and 2.3 are correct. Lemma 2.4 is correct:
  (a) by $\sigma_y\sigma_x$; (b) because $2\Lambda\subset E$ is uniformly discrete, $\Lambda/2\Lambda$ is finite, $f$ takes
  finitely many values, and the local count $N\,m\,\omega_kr^k\le\mu(B(z,2r))$ shows the union is locally finite, hence
  closed; (c) because $\sigma_x(V+e)=V+2e_0-e$. Lemma 2.5 is correct (point at maximal distance from $q$, then the sign
  argument). Lemma 2.6 is correct.
- **§3, Theorem A.** Lemma 3.1, Corollary 3.2, Propositions 3.3 and 3.4 and the assembly are correct for every $\varphi\in\fF$
  with no growth hypothesis. Proposition 3.4 handles $S=\R$ by mollification and $t\to0$. Lemma 3.5 and Corollary 3.6 carry
  the "0 in the support" fix on both sides. The examples in the remark after Corollary 3.6 (the zero measure,
  $\sum_{n\text{ odd}}\delta_n\in\cJ_1$, and $\delta_1\notin\cJ_1$) are correct. Corollary 3.7 is correct: $0\in\supp\nu$
  follows from $\supp\mu=\supp\nu+V$, and the three cases are in $\cJ_d$ with the stated $E$ and $k$. Remark 3.8 is correct,
  including its last sentence: the proof of Corollary 3.2(i) uses only arbitrarily large $t$.
- **§4, Theorem C.** Theorem 4.1 is the theorem of supports [Hö, Thm 4.3.3]. Lemma 4.2 (the one-sided Titchmarsh lemma by
  truncation) and Proposition 4.3 (log-scale push-forward of $\rho_x$, then convolution) are correct; Corollaries 4.4 and 4.5
  follow. I re-derived Remark 4.6 in closed form: $\int_0^2u^{1+i\gamma}\varphi_*(u)\,du=(1+2^{i\gamma})/(2+i\gamma)=0$
  because $2^{i\gamma}=-1$, and $\rho_0((0,t))=\Re\bigl(t^{2+i\gamma}/(2+i\gamma)\bigr)\ne0$ in general.
- **§5, Theorem B.** I checked Lemma 5.1 by direct computation: $R\omega_1=\omega_2-\omega_1$, $R\omega_2=-\omega_1$ and
  $Rv=v-\omega_1$, so $\Theta_p(C_j)=C_j$. Proposition 5.2 follows from Lemma 2.3, since $R$ has no fixed vector; the bound
  $(R+r_0)^2/r_0^2=12(R+r_0)^2\le48R^2$ holds for $R\ge1$. Lemma 5.4 is correct: with two cosets, $2y-x$ lands in the third;
  with three, $w_2=w_1$ and $w_2=w_0$. Lemmas 5.3 and 5.5 and Proposition 5.6 are correct, and so is the converse for
  exceptional $w$. I checked the honeycomb and three-coset claims, including non-membership in the JNT class, by hand and by
  exact computation (§5 of this report). In Proposition 5.7, part (a) is correct ($R\oplus(-I_n)$ has no fixed vector). In the
  $\nu_2$ part of (b), $\pi(V+e)$ is a point, so $V\subset W$; $k<n$ would give $\nu(V+e)=0$; $\pi$ is injective on $E$; and
  evaluating on $(B+p')\times(p''+[0,1]^n)$ returns $\mu_w$. All correct. Remark 5.8 is correct: $g(\mathsf D_n)=\mathsf D_n$,
  $g(q)-q\in\mathsf D_n$, $W(\mathsf D_n)$ has no fixed vector for $n\ge2$, $2q-0=\mathbb 1\notin\mathsf D_n^+$ for odd $n$,
  and $\mathsf D_3$ is the fcc lattice, with $q$ a quarter of the cell diagonal.
- **§6.** Lemma 6.1 is correct: the chain rule for $G_t(h(s))$ almost everywhere, then the differentiation theorem localized
  to a ball (R1). Lemma 6.3 is correct. Lemma 6.4 is correct: Step 1 handles the boundary atoms at $|s-s'|=bt$ by sign;
  Step 2's induction gives a strictly decreasing sequence with gaps $\ge\ell_0$; Step 3 applies Lemma 6.1 on all of
  $(-\delta/2,\delta/2)$ after Step 2; Step 4 needs the global Proposition 4.3, as the paper says.
  **Theorem D**: the inequality $\mu(B(0,2R))/(2R)^s\ge2^{-s}R^{(k-s)/2}\,\cI_\mu(B(0,R))/R^{k-\eps}$ is correct. I checked
  [JNT, Lemma 4.4] (TeX lines 1003–1028) in the source: neither the statement nor the proof uses power growth. The proof uses
  Lemma 4.3 only at doubling scales, and the non-doubling alternative directly. Sharpness by the honeycomb is correct
  (Proposition 5.2 and Proposition 5.6). The only issue is F4. Corollary 6.6 is correct (see O2). **Theorem E**: I checked
  the proof through (6.7), (6.8) and Lemmas 6.9–6.10, including the entire function $w$ and its Gaussian-growth bound, real
  analyticity of $u_\lambda$, the dilation argument replacing the Fourier step, and the Baire category step. I also checked
  the use of Theorem C at isolated points, the real-analytic implicit function theorem, and the supporting half-plane at
  points of non-zero curvature. X1 is applied (Lemma 6.9: "As in step (c′) of the proof of Lemma 6.1 ...") and so is X2 (the
  majorant $\max\{M_x,s_0^{-2}\mu(B(x,1))\}\varrho(\eta)^2$). Correct. Corollary 6.11 is correct: Theorem D gives $k\le2$,
  then Theorem A or Theorem E.
- **Corollary F** is correct as an implication. It uses exactly two facts. From [Ma1, p. 283]: the only symmetric measures in
  $\R^2$ without atoms are $c\,m_2$, $c\,\cH^1|_L$ and the two-weight families of parallel lines. From [Vi, §1]: a symmetric
  measure in the plane is "either discrete or continuous". The latter is used only in the weak form "has an atom ⇒ purely
  atomic". I checked the [Vi, §1] sentence verbatim in arXiv:1906.10866v2 (`01_SYM_intro.tex`, line 11). The [Ma1] wording
  is from the hostile audit and NOTE K9; I had no access to the book. The membership in $\cJ_2$ when $0\in\supp\mu$ (choice
  of $V$, $E$, $f$, exchange of $a$ and $b$) and the converse paragraph (purely atomic with balanced shells ⇒ symmetric, the
  class strictly larger than the atomic part of $\cJ_2$ because of $\mu_w$) are correct.
- **§7.** Definition 7.1 and Question 7.2 are well posed. Proposition 7.3 (a)–(e) is correct. In (b), $\pi$ is injective on
  $E$, $\pi(E_+)$ is locally finite, and $(\sigma_x)_\#\nu=\nu$. In (e), $c\,\cH^1|_L=c\,\delta_p\otimes\cH^1|_{L-p}$. The
  claim that for $d=2$, given Mattila's description, Question 7.2 amounts to "is every $\varphi$-symmetric measure symmetric"
  is correct, by (a) in one direction and Corollary F in the other. Problems 1–4 are well posed, except for F3.

### (2) Provenance of results stated as proved

I compared every row of the STATUS table with the paper. All items marked VERIFIED match the coordinator's list in
`targets/phi-symmetric-measures/AUDIT.md`. The remaining items are hostile-only (Lemma 2.6, Corollaries 6.6 and 6.11, the first
parts of Remark 3.8), blind-A-only (Remark 4.6), the writer's own (flagged items below) or conditional (Corollary F). Each of
them has a complete proof in the paper, which I checked. Nothing is stated as proved that is neither verified nor proved in the
paper. Corollary F and Proposition 7.3(e) are clearly marked as conditional in their statements, in §1.4 and in §1.6. The
literature used as black boxes is [Hö, Thm 4.3.3], [JNT, Lemmas 4.4 and 4.6], [Ma1, Thms 2.12, 6.9, Lemma 2.13] and
[KP, Thm 2.3.5]. Each is used within its hypotheses.

### (3) The JNT expectation and the scope

- **Quote.** I compared it with `data/src/P110/main.tex`. It is verbatim as printed. The only differences are `$$` versus `\[`,
  the source typo `\Bigl)` set as `\Bigr)`, spacing, and the citation labels Mat2→Ma2 (which the paper notes).
- **Location.** §4 begins at line 828 with the section heading; line 830 is a commented-out line; the quoted text is lines
  832–842. So "Section 4 ... begins as follows" and "lines 828–842" are accurate, and p. 15 of arXiv v1 is confirmed in
  `data/pdf/P110.txt`.
- **Unprinted question.** The earlier version of the question (lines 865–871) is inside `\begin{comment}`, and the paper
  correctly calls it unprinted.
- **Other JNT references.** The cited numbers §1.3, §2.1, (4.1) and Lemmas 4.1–4.6 match arXiv v1.
- **Answer.** The answer is stated as the source poses the question: true on the line, false for every $d\ge2$, with the
  "reasonably non-degenerate" proviso discussed at line 101. The claim that it is false "for every admissible $\varphi$ and
  under power growth" is justified, since Theorem B's examples work for every bounded Borel $\varphi$ with bounded support
  and grow like $R^d$.
- **Open problems.** Problems 1–4 cover growth in the plane, discrete planar symmetric measures, the non-discrete case for
  $d\ge3$ and large scales on the line. §1.6 lists the first three only (F5).

### (4) Credits (X5)

- §1.5 credits Theorem A for $\varphi=\one_{[0,1)}$ to Mattila's book, Chapter 20, Exercise 2. This matches the exercise text
  transcribed in `audit_hostile.md` §4.2. The added [Ma2, Lemma 3.6] clause needs F2.
- Discrete examples for odd $d\ge3$ are credited to Coulangeon–Schürmann. I checked arXiv:1802.02072v1 myself:
  - Theorem 4.3 is the criticality characterization, with condition (1) "All non-empty shells $\Lambda_x(r)$ ... are balanced";
  - Proposition 6.1 says that every shell of $\mathsf D_n^+$ is a spherical 3-design;
  - §6 defines $\mathsf D_n^+=\mathsf D_n\cup(\frac{\mathbb 1}{2}+\mathsf D_n)$, states that it is a lattice iff $n$ is even, and
    identifies $W(\mathsf D_n)$.

  So "[CS, Proposition 6.1 with Theorem 4.3]" and "[CS, §6]" are accurate.
- The planar examples are called "new as far as we can tell, but elementary". The honeycomb is not mentioned in [CS]; the
  hostile audit grepped both [CS] papers.
- The other credits are accurate as far as I could check them against the sources available: Exercises 3 and 4 (via the
  hostile audit), [MP] and [Ma1, Thm 20.9] for the Ahlfors–David regular case, [Vi], and [JN, Prop. 9.1 and the remark]
  (checked in `data/src/P108/main.tex`, lines 509–520).
- The survey citation "[Ma3, §11, 'Principal values']" is accurate. In arXiv:2112.00540, §11 is "Singular integrals"; its
  subsection "Principal values" contains "We could not say very much about them, except that the AD-$m$-regular symmetric
  measures are flat."

### (5) Bibliography

All 11 entries are cited and every `\cite` resolves. I checked the DOIs of the ten published items against Crossref: titles,
journals, volumes, issues, pages and years agree; [Ma2]'s Crossref title is "... Rectifiability of Measures in the Plane", as
in the entry. The five arXiv identifiers are the current versions: 1612.04754v1, 1604.02014v1, 1802.02072v1, 1906.10866v2 and
2112.00540v3. [JN] is correctly marked as a preprint. I could not verify the book-internal numbers myself: [Hö, Thm 4.3.3],
[KP, Thm 2.3.5], and [Ma1] p. 283, Exercises 2–4, Thms 2.12, 6.9, 20.9 and Lemmas 2.13, 20.6. They agree with the hostile
audit's transcriptions and with my knowledge of these books, and STATUS item 12 discloses this.

### (6) Author line, acknowledgment, names

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor={Curated by Paata Ivanisvili}`. PDF metadata:
  Author "Curated by Paata Ivanisvili", Creator and Producer empty. There is no affiliation or e-mail. The name occurs nowhere
  else in the TeX.
- The acknowledgment (unnumbered subsection, line 812, just before the bibliography) is the prescribed sentence, word for word
  identical to the sentence used in the project's other papers. I scanned `main.tex`, the PDF text, the raw PDF, `code/` and
  `STATUS.md` with a list of company, product and AI-lab names. The only real match is that sentence and its rendering in the
  PDF; the other hit was the word "Mathematical" in a bibliography entry.

### (7) Build and md5

- A copy of `main.tex` in `/tmp/phi_paper_audit1/build/` compiles with four pdflatex passes (TeX Live 2023). The log has no
  warnings, no undefined references or citations, and no over- or underfull boxes; the output has 19 pages.
- The default build differs from the committed PDF only in 68 bytes (CreationDate, ModDate and the PDF ID); the size (497 852
  bytes) and the pdftotext output are identical.
- With `SOURCE_DATE_EPOCH` set to the committed creation date (2026-12-08 14:31:43 UTC) and `FORCE_SOURCE_DATE=1`, the rebuilt
  PDF is byte-identical: md5 d978f08a513a018e6c2db1852d7faf05, as in STATUS.md.

## 4. Items flagged in STATUS.md

1. Lemma 2.1(c)–(d): fully proved and correct (see §3(1)).
2. Lemma 2.4(a)–(b): fully proved and correct, including the finite-union-of-cosets argument and the closedness of the union.
3. Corollary 3.7: fully proved and correct.
4. Remark 3.8, last sentence: correct. The proof of Corollary 3.2(i) uses only $t\to\infty$.
5. Remark 4.6: correct. I re-derived the closed form exactly, and my script confirms it (part D).
6. Proposition 5.7(b), $\nu_2$ part: fully proved and correct.
7. Remark 5.8: the $W(\mathsf D_n)$ argument is correct. "Diamond for $n=3$" is elementary and correct. The lattice statement
   for even $n$ is indeed in [CS, §6] (I checked the source).
8. Corollary F's secondary sources: the implication is valid. Only the two facts listed in §3(1) are used, and "discrete" is
   used only as "purely atomic". The [Vi] sentence was checked by me; the [Ma1] text comes from the audits. The
   [Ma2, Lemma 3.6] phrase needs F2.
9. The converse after Corollary F: correct.
10. §7: Definition 7.1, Question 7.2 and Proposition 7.3 are correct. Problem 2's rotation question is natural, since every
    known example has the property. Problem 3's remark about negative curvature is correct as a heuristic. Problem 4 needs F3.
11. Lemma 6.4 with $\delta/2$, and Step 2: correct (see §3(1)).
12. Citations checked only indirectly: [Hö, Thm 4.3.3] and [KP, Thm 2.3.5] are consistent with my knowledge of the books.
    [Ma1, Lemma 20.6] is only compared with, not used. Using [JN] for context is fine. The folklore sentence is optional (O6).
13. Hostile-only items (Lemma 2.6, Corollaries 6.6 and 6.11, first parts of Remark 3.8): all fully proved in the paper and
    correct (see O2 for a cosmetic point in Corollary 6.6).

## 5. Numerical evidence

- **Writer's scripts.** I ran the three scripts in `code/` from a copy in `/tmp`. They take 0.4 s, 0.1 s and 44 s, and all three
  outputs are byte-identical to the committed ones. Every number in Appendix A matches the outputs:
  - 25–57 centres and 1775–10830 shells, all with zero shell sums, and the doubled-atom control is non-zero;
  - $\mathsf D_3^+$: four centres from both cosets, doubled squared radius $\le200$ (radius $\le\sqrt{50}$), all sums zero, and
    $2q-0\notin\mathsf D_3^+$;
  - worst floating-point ratio $1.05\cdot10^{-12}\le1.1\cdot10^{-12}$, controls 0.354, 0.5, 0.5 and $8.8\cdot10^{-17}$;
  - $|H_\mu(0,t)|\le6.3\cdot10^{-30}<10^{-29}$, with shell integrals 0.0225, 0.0815, −1.47 and −23.6.

  The md5s of the scripts and outputs agree with STATUS.md.
- **My own check.** `code_audit1/indep_check.py` (0.8 s; output `indep_check_output.txt`) is written independently, with
  different coordinates and enumeration. It uses exact integer arithmetic.
  - **A.** Three-coset measures in Eisenstein coordinates $a+b\omega$, with coset $(a+b)\bmod3$ (that is, modulo
    $(1-\omega)$). All difference vectors with norm $\le147$ are enumerated, so there is no truncation box. Every shell sum
    vanishes for 14 weight vectors (including 10 random ones). The doubled-atom control is non-zero, and $z\mapsto p+\omega(z-p)$
    preserves every coset.
  - **B.** Lemma 5.4 holds exactly on all 63 weight vectors in $\{0,1,2,3\}^3\setminus\{0\}$. The 24 non-exceptional vectors
    whose support is symmetric about every point are exactly the ones behind F1.
  - **C.** $\mathsf D_3^+$ (radius² $\le50$) and $\mathsf D_5^+$ (radius² $\le12$): all shells about six centres from both cosets
    are balanced. $\mathsf D_n^+$ is closed under $q+q$ exactly for even $n$ ($2\le n\le9$).
  - **D.** Remark 4.6 in closed form: $H_\mu(0,t)=F(t)+F(2t)/4=0$, where
    $F(T)=\Re\bigl(T^{2+i\gamma}/(2+i\gamma)\bigr)$, and the $\rho_0$ values equal the writer's.

## Re-review of revision 1

Re-reviewed 2026-12-08, 15:12–15:15 UTC. Revision 1: `main.tex` md5 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines), `main.pdf`
md5 f6c8b613a0da35884c1d008c6409812e (19 pp.). Compared with the audited draft in commit d63dcc8 (`main.tex` md5 29fba21c…,
confirmed with `git show`). I read `REVISIONS.md`, but not `AUDIT_paper_2.md`.

**Verdict: PASS.**

- **Only the listed passages changed.** `git diff d63dcc8 -- paper/phi-symmetric-measures/main.tex` has exactly seven one-line
  hunks, at lines 52, 95, 153, 162, 631, 638 and 795: the seven passages listed in `REVISIONS.md`. The file still has 852
  lines. In each line I stripped the common prefix and suffix, and the changed span is exactly the replaced phrase.
  Everything else in those lines, and every other line of the paper, is unchanged. No other statement, proof or constant
  changed. The author line, `pdfauthor` and the acknowledgment line are untouched.
- **F2–F6 are applied verbatim.** I compared the revision with my own copy of the draft with F1–F6 applied (alternative F2
  text, `/tmp/phi_paper_audit1/fixed_alt/`). Lines 153 (F2, alternative text), 162 (F5), 631 (F6), 638 (F4) and 795 (F3) are
  character-for-character identical to it. The only lines that differ from my copy are 52 and 95, where the other auditor's
  text was used.
- **Abstract (line 52), the other auditor's text instead of my F1.** The new end of the sentence is "is $\varphi$-symmetric
  for every $\varphi$, because the rotation by $2\pi/3$ about any point of the support preserves it; but, unless the three
  weights are equal or two of them vanish, it is not invariant under the point reflection about each point of its support,
  and for the hexagonal tiling the support itself is not symmetric about each of its points." It is correct:
  - the rotation $\Theta_p$, $p\in S_w$, preserves $\mu_w$ (Lemma 5.1(b)), and by Lemma 2.3 this is exactly why $\mu_w$ is
    $\varphi$-symmetric (Proposition 5.2);
  - invariance under the point reflection about every support point is equivalent to the property of Lemma 5.4, which holds
    exactly for exceptional $w$. It is the property that all members of $\cJ_d$ have (Lemma 2.4(c)), so its failure is what
    places $\mu_w$ outside the expected form (Proposition 5.6);
  - the statement about the support is now made only for the honeycomb, where it is true (the remark after Proposition 5.2).

  The false claim of the draft is gone. The text is at least as precise as my F1: it names the failing property instead of
  only its consequence, and it attaches the rotation to $\varphi$-symmetry. Its wording "the point reflection about each
  point of its support" matches §1.3 (line 119).
- **Line 95 (the other auditor's fix 3; covers my O1).** The new text is "$\varphi>0$ on $[0,b_\varphi)$ by the definition of
  $b_\varphi$, and $\varphi=0$ on $(b_\varphi,\infty)$ because $\varphi$ is non-negative and non-increasing". It is correct
  and complete for membership in $\fF$: for $u>b_\varphi$ there is a zero $u'<u$, so $0\le\varphi(u)\le\varphi(u')=0$, and no
  continuity is needed. The sentence remains grammatical, as a list of four facts.
- **Build.** A copy of `main.tex` in `/tmp/phi_paper_audit1/rev1_build/` compiles with four pdflatex passes. The log has no
  warnings, no undefined references or citations, and no over- or underfull boxes; the output has 19 pages. PDF Title and
  Author ("Curated by Paata Ivanisvili") are unchanged, and Creator and Producer are empty. The pdftotext output equals that
  of the committed PDF. Rebuilt with `SOURCE_DATE_EPOCH` set to the committed CreationDate (2026-12-08 15:07:19 UTC) and
  `FORCE_SOURCE_DATE=1`, the PDF is byte-identical to the committed `main.pdf`: md5 f6c8b613a0da35884c1d008c6409812e. All
  changed passages appear in the rendered text.
- **STATUS.md.** It records `main.tex` 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines) and `main.pdf`
  f6c8b613a0da35884c1d008c6409812e (19 pp.); both match. It also records the md5 of this report before this section was
  appended (7f0a6dd1…), which matched. The STATUS corrections asked for in F6 (JNT Lemma 4.6 and Proposition 4.7 also assume
  power growth) and for F2 (Credits paragraph, item 8) are present.
- `code/` is unchanged since d63dcc8 (script and output md5s as in STATUS.md), and `code_audit1/` is as I left it.
