Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 6 minor ones, 1 cosmetic one. Paper auditor 1 of paper/reflectionless-scheme (N051). main.tex md5 5ccfaf8744e4fdb460d28be019e99a95, main.pdf md5 a231f20afbaff2b1e2d500bbcbdeec95; both read completely. Time: 29 December 2026, 21:57 PT. The report of the other auditor was not opened.

What the verdict rests on: every step below was derived again by hand from main.tex. Two results are used as black boxes: [F, Theorem 3] (quoted correctly; I also read its proof in the companion paper once and found no error, but this was not a full audit of that paper) and the theorem of David and Semmes (book not accessible to me, see issue 1).

## 1. Statements

| statement | verdict | what was checked |
|---|---|---|
| Theorem 1 (known) | VALID WITH FIX | proof complete, given the theorem of David and Semmes; dependence of θ, M: issue 1 |
| Theorem 2 (F1), (F2) | VALID | (F2): 9ε_0²C_0=(9/16)ε_1<ε_1; (F1) is Lemma 3.2 with osc=0, diam E=∞ |
| (1.2), independence of B | VALID | also numerically, 4 balls |
| (2.1)–(2.5) | VALID | exponent n+1 in (2.5): factor r/r' from the Lipschitz constant, r^{-n} from the norming |
| Lemma 2.1 | VALID | (jM)^{-1}φ_j is admissible; jM·j^n·j^{-n-2}=M/j; regularity needs only diam E_j→∞ |
| Lemma 2.2 | VALID | "for all j" may be "for all large j", as used in Lemma 5.1 |
| Section 2.3, (2.8) | VALID | [KRS12, Thm 2.1], r=1/4: c=1/2-1/3=1/6, diam ≤ 2·4/3<3; c_1ℓ(Q)<(2/3)diam E |
| Theorem 3 (quoted) | QUOTED CORRECTLY | same class, same pairing; ε_1=ε² |
| Lemma 3.1 | VALID | both O(1) terms in (3.2) are uniform in M |
| Lemma 3.2 | VALID | W minimal in the class (3.3); the blow-up at a stays in the class and lies in W∩e^⊥; k=n excluded by Theorem 3 |
| Lemma 4.1 | VALID | F depends on Q_0 only; sign I_Q=-∫φ_Q g (also numerically); Schur weights ℓ(Q)^{n/2} give ℓ'/ℓ and ℓ/ℓ' |
| Lemma 5.1, Corollary 5.2 | VALID | for ρ=ρ_i one takes k=i-1; index step tested on 2·10^5 random cases |
| Section 6.1 | VALID | order η→(A_2,τ_2)→(λ,A_1,τ_1)→N→(A,τ)→κ→C_bad; C_R enters only through C_bad |
| Lemma 6.1 | VALID | (A_2+C_1)ℓ(Q')≤Aℓ(Q'), factor (4A/A_2)^{n+1} |
| Proposition 6.2 | VALID | (b) for T is (b) for Q with i≥2N; decay tested on random trees |
| (6.4), Section 6.5 | VALID WITH FIX | wording of the semicontinuity: issue 2 |
| Remarks 6.3, 6.4 | VALID | all constants in 6.3 recomputed |

## 2. Issues (line numbers of main.tex)

**Issue 1 (minor). Section 6.5, line 483, and the last sentence of Theorem 1.** That θ and M depend only on n, d and the constants is attributed to [DS93]. The accessible statements, [BHS23, Theorem 1.0.4] and [Tol15, Theorem 2.5] (also arXiv:2106.12661, Theorem 1.4), are qualitative: they do not speak about constants. The book was not at hand for the integrator (STATUS.md), for the checker of N046 (catalog/recheck/deep_check_N046_A.md) or for me. The claim is standard, and I do not doubt it, but it is quoted from a source that was not opened. It can be derived from the qualitative theorem alone.
Fix A (recommended): replace Remark 6.3 (lines 485–493) by the remark in Section 3 of this report; it also covers bounded supports, so the present Remark 6.3 is no longer needed. In line 483 replace "and $\theta$ and $M$ depend only on $n$, $d$, the constants of regularity and the constants in \eqref{eq:carleson}. The theorem is stated" by
```latex
with constants $\theta$ and $M$. That they can be chosen depending only on $n,d,c_0,C_0,C_R$ is shown in Remark~\ref{re:bounded}. The theorem is stated
```
Fix B (short): keep Remark 6.3 and add after the sentence in line 483
```latex
This dependence is not stated in \cite{BHS23} and \cite{Tol15}; it is part of the proof in \cite{DS93}.
```
Fix B is a statement about the book, so somebody has to look at the book first.

**Issue 2 (minor). Section 6.4, line 475.** "for a fixed plane the sum … is a lower semicontinuous function of the plane" contradicts itself, and the compactness is needed for all (x,r) near a given point, not for one (x,r). Replace the sentence "Indeed, for a fixed plane … which form a compact set." by
```latex
Indeed, let $f(P,x,r)$ be the sum of the two suprema in \eqref{eq:b}. Since the balls are open, $f$ is a lower semicontinuous function of $(P,x,r)$. We have $f(P,x,r)\le2r$ for every plane $P$ through $x$, and $f(P,x,r)\ge\dist(x,P)$ for every $P$. So only planes with $\dist(x,P)\le2r$ matter in the infimum. As long as $(x,r)$ stays in a compact subset of $E\times(0,\infty)$, these planes lie in a compact set of planes. Hence $r\,b_\mu(x,r)=\inf_Pf(P,x,r)$ is a lower semicontinuous function of $(x,r)$.
```

**Issue 3 (minor). Section 1.2, line 85.** (a) "the same is proved in [F, Theorem 1]" refers to measures with bounded Riesz transform; [F] does not assume this. (b) The case n=1, d≥3 is not mentioned. (c) [JN19, Proposition 3.1] is about measures with (1.1) for all r>0 (definition in Section 2.1 there); Theorem 1 also covers bounded supports. Replace the text from "For $n=d-1$ the same" to "\cite[Proposition~3.1]{JN19}." by
```latex
For $n=d-1$ all measures in $\cR$ are flat, also without the assumption that the Riesz transform is bounded \cite[Theorem~1]{F}. For $n=1$ and $d\ge3$ the classification is stated as known in \cite[after Question~4.10]{Tol26}, with a reference to \cite{JN14}. For $2\le n\le d-2$ it is not known whether all measures in $\cR$ are flat \cite[Question~1.2(b)]{JN19}, \cite[Question~4.10]{Tol26}. If this is true for some $n$ and $d$, then the conclusion of Theorem~\ref{th:DS} follows for these $n$ and $d$ and for measures that satisfy \eqref{eq:AD} for all $r>0$ \cite[Proposition~3.1]{JN19}.
```

**Issue 4 (minor). Section 1.5, line 116, and the sheet, line 118.** "a uniform measure is flat if it is flat at infinity": [Tol15, Theorem 2.4(b)] says more, and this is what corresponds to (F2): it is enough that the tangent measure at infinity is close to a plane (β ≤ τ_0). Replace in the paper "a uniform measure is flat if it is flat at infinity." by
```latex
a uniform measure is flat if it is almost flat at infinity \cite[Theorem~2.4]{Tol15}.
```
and on the sheet "that a uniform measure is flat if it is flat at infinity," by "that a uniform measure is flat if it is almost flat at infinity,".

**Issue 5 (minor). Section 1.1, line 68.** The range "1<n<d≤59" is not in [SF, Theorem 1.8(d)] but in [SF, Theorem 1.2(c)]; 1.8(d) is the consequence for the pairs of 1.2. Replace `\cite[Theorem~1.8(d)]{SF}` by
```latex
\cite[Theorems~1.2 and~1.8(d)]{SF}
```

**Issue 6 (minor). Section 1.1, lines 70–74.** The quotation is verbatim, but it starts after the sentence to which the word "analogous" refers. And "In this paper we carry out such a generalization" should say at once what is changed: in [JN14] the key step is the classification (Proposition 8.5), and this step is not generalized here for 2≤n≤d-2. The paper says so only in Sections 1.2 and 1.5. In line 70 replace "They wrote about higher dimensions:" by
```latex
After a remark on the theorem of Mattila and Preiss, which generalizes a theorem of Mattila to higher dimensions, they wrote:
```
and line 74 by
```latex
In this paper we carry out such a generalization for all $1\le n<d$, with one change: the key step of \cite{JN14}, a classification of the reflectionless measures, is replaced by two weaker statements.
```

**Issue 7 (cosmetic). Sections 4 and 6.** The letter F is a ball in the proof of Lemma 4.1 and a cell F(T) in Section 6 (and the label [F] in the sources). Suggestion: write $B_0$ for the ball in Section 4 (9 places in lines 326–341).

## 3. Text for issue 1, fix A (replaces Remark 6.3, lines 485–493)

This text is new. I derived it for this report and only I have read it, so auditor 2 or the integrator should check it before it goes into the paper.

```latex
\begin{remark}[the constants, and bounded supports]\label{re:bounded}
In \cite[Theorem~1.0.4]{BHS23} and \cite[Theorem~2.5]{Tol15} the theorem of David and Semmes is stated without the dependence of $\theta$ and $M$ on the constants, and in \cite{Tol15} only for measures that satisfy \eqref{eq:AD} for all $r>0$. This weak form is enough. Suppose that $\theta$ and $M$ cannot be chosen as in Theorem~\ref{th:DS}. Then for $j=1,2,\dots$ there are an AD-regular measure $\mu_j$ whose Riesz transform is bounded with the constant $C_R$, a point $x_j\in E_j=\supp\mu_j$ and a radius $0<r_j<\diam E_j$ such that
\begin{equation}\label{eq:nobig}
\mu_j\bigl(B(x_j,r_j)\cap g(B^n(0,r_j))\bigr)<\tfrac1j\,r_j^n\qquad\text{for all $j$-Lipschitz maps }g\colon B^n(0,r_j)\to\R^d .
\end{equation}

\emph{Localization.} There is a compact set $A_j\subset E_j\cap\bar B(x_j,5r_j)$ that contains $E_j\cap B(x_j,r_j)$ and for which $\mu_j\rest A_j$ satisfies \eqref{eq:AD} with constants that depend only on $n,d,c_0,C_0$. To see this, let $4^{-k}\le r_j<4^{1-k}$ and $A^0=E_j\cap B(x_j,r_j)$, let $A^{i+1}$ be the union of all cells of generation $k+i$ that meet $A^i$, and let $A_j$ be the closure of $\bigcup_iA^i$. Let $y\in A^m$ and $i\ge0$. There is a point $y'\in A^i$ with $|y-y'|\le4\cdot4^{-k-i}$: if $i\ge m$ take $y'=y$, and if $i<m$ go from $A^m$ to $A^{m-1}$, then to $A^{m-2}$, and so on; the steps have length at most $3\cdot4^{-k-m+1},3\cdot4^{-k-m+2},\dots,3\cdot4^{-k-i}$. The cell of generation $k+i$ that contains $y'$ lies in $A_j\cap B(y,8\cdot4^{-k-i})$. By \eqref{eq:mass} this gives the lower bound in \eqref{eq:AD} for $\mu_j\rest A_j$; the upper bound is clear. The Riesz transform of $\mu_j\rest A_j$ is bounded with the constant $C_R$, because its truncations are restrictions of those of $\mu_j$. So \eqref{eq:carleson} holds for $\mu_j\rest A_j$, with constants that do not depend on $j$.

\emph{Gluing.} Let $P$ be a linear $n$-plane, let $e\in P$ and $e'\perp P$ be unit vectors, and let $q_j=2^{-j}e+4^{-j}e'$. Let $A_j'$ be the image of $A_j$ under a similarity with ratio $4^{-j}/(40r_j)$ that maps $x_j$ to $q_j$. Then $A_j'\subset B(q_j,\frac14\,4^{-j})$. Hence $\dist(A_j',P)\ge\frac12\,4^{-j}$, and $\dist(A_i',A_j')\ge\frac12\,4^{-i}$ for $i<j$. Let $E^*=P\cup\bigcup_jA_j'$. This set is closed, and $cr^n\le\cH^n(E^*\cap B(x,r))\le Cr^n$ for all $x\in E^*$ and all $r>0$. Indeed, the sets $A_i'$ with $4^{-i}\le4r$ have total measure at most $Cr^n$, and at most one of the other sets $A_i'$ meets $B(x,r)$. For the lower bound use $A_j'$ if $x\in A_j'$ and $r<4\cdot4^{-j}$, and $P$ in all other cases.

Let $0<\eps<1$, $x\in E^*$ and $r>0$, and suppose that the number \eqref{eq:b} for $E^*$ is larger than $\eps$. (1) If $x\in A_j'$ and $r<\frac12\,4^{-j}$, then $E^*$ and $A_j'$ coincide in $B(x,r)$, and the number for $A_j'$ is larger than $\eps$, too. (2) In all other cases we compare $E^*$ with $P$. There is an $i$ with $A_i'\cap B(x,r)\ne\emptyset$ and $\eps r<2\cdot4^{-i}$. Moreover $r\ge\frac12\,4^{-i}$ and $|x-q_i|<3\cdot4^{-i}/\eps$. So the pairs $(x,r)$ in (2) with $r<R$ contribute at most
\[
\sum_{4^{-i}\le2R}\log\frac4\eps\;\cH^n\bigl(E^*\cap B(q_i,3\cdot4^{-i}/\eps)\bigr)\le C_\eps'R^n
\]
to the integral in \eqref{eq:carleson} for $E^*$ and a ball $B(x_0,R)$. For the pairs in (1) we use \eqref{eq:carleson} for the sets $A_j'$. At most one set $A_j'$ with $\diam A_j'>2R$ meets $B(x_0,R)$, and the sets with $\diam A_j'\le2R$ contribute together at most $C_\eps'\sum_j(\diam A_j')^n\le C_\eps'R^n$. So $E^*$ satisfies the bilateral weak geometric lemma.

By the theorem of David and Semmes $E^*$ is uniformly $n$-rectifiable, with some constants $\theta$ and $M$. The ball $B(q_j,\frac1{40}4^{-j})$ corresponds to $B(x_j,r_j)$, and in it $E^*=A_j'$. After rescaling we get $M$-Lipschitz maps $g_j\colon B^n(0,r_j)\to\R^d$ with $\mu_j\bigl(B(x_j,r_j)\cap g_j(B^n(0,r_j))\bigr)\ge c\,\theta\,r_j^n$. For large $j$ this contradicts \eqref{eq:nobig}.
\end{remark}
```

Checks of this text: |q_i-q_j| ≥ 2^{-i-1} for i<j, minus ¼(4^{-i}+4^{-j}), is ≥ ½·4^{-i} for all i ≥ 1 (also by program for i ≤ 39). In (2): r > dist(x,A_i') ≥ ½·4^{-i} if x∈P or x∈A_j' with j≠i, and r ≥ ½·4^{-i} by assumption if x∈A_i'. A point of A_i' has distance less than 2·4^{-i} from P. Two sets A_i', A_j' (i<j) with diameters > 2R that meet B(x_0,R) would have distance < 2R < ½·4^{-j}, a contradiction. diam A_j' ≥ c·4^{-j}, so the scales between ½diam A_j' and ½·4^{-j} contribute at most C(diam A_j')^n. The truncations of μ_j⌞A_j: for f on A_j extended by 0, R_{μ_j⌞A_j,δ}f is the restriction of R_{μ_j,δ}f to A_j.

## 4. Quoted results and sources

Opened (arXiv versions, TeX sources; numbers of theorems counted by program):
- [JN14] arXiv:1307.1156: quotation in Section 1.1 verbatim (Section 1); Sections 5 and 7; Proposition 8.5. All correct.
- [JN19] arXiv:1507.08329: Question 1.2(b), Section 2.3 (smooth cut-off there, sharp ball here; same value), Proposition 3.1, Section 4 (oscillation coefficient, not normalized), Section 7, criterion LCV. All correct; one restriction, see issue 3(c).
- [Tol15] arXiv:1310.0658: Theorem 2.5; (1.1) for all r>0 there, as Remark 6.3 says; Sections 3 and 4. Correct, except issue 4.
- [Tol26] arXiv:2607.16457: Question 4.10. Correct. Tolsa includes the boundedness of the Riesz transform in his definition; for regular measures this is no restriction.
- [KRS12] arXiv:1011.0683: Theorem 2.1. Correct.
- [BHS23] arXiv:2306.12933: Definitions 1.0.1–1.0.3, Theorem 1.0.4. Correct, radii 0<r<diam E; qualitative.
- [NToV14] arXiv:1212.5229: only the list of sections (10 "Tangent measures and geometric flattening", 15 "Abundance of flat cells") and the passage on half-spaces in Section 10. Consistent with the use.
- [F] md5 78e1248686ea3304008118bb7c45750e: Theorems 1 and 3 (Corollary 2 has the same counter). Correct.
- [SF]: Definition 1.1 to Theorem 1.8. Correct, except issue 5.

Not opened: [Chr90], [Dav91], [DS91], [DS93], [Mat95], [MMV96], [Vih96]. [UR26]: the server refused the download (error 403); the references to it were compared only with catalog/recheck/deep_check_N046_A.md, and they agree.

## 5. Introduction, sheet, formal points

- Abstract and introduction: every sentence follows from the theorems. Theorem 1 is called known in the abstract, in its title and in Section 1.5. Nothing known is claimed as new. The credits for (F1), (F2), the plan and the counting are given.
- Sheet (md5 1236941fadee9f5f47621699e047e9c1): I read the header, Sections 1 and 2 and the new parts of Section 3. Theorem S is the same as Theorems 1 and 2 of the paper; W_A(x,r) is another normalization of osc. In step 4 the dyadic radii 2^i r give b_μ(0,R) ≤ 2ε_0 for all R ≥ 1 by (2.7), as claimed. One correction: issue 4. The older Theorems (A–G) were not audited again. The words "draft, paper audit pending" have to be changed after the audits.
- Formal points: first page, pdfauthor and acknowledgments as required; no e-mail address; no undefined reference in the PDF; 11 pages, 17 references, as STATUS.md says.
- All texts of issues 1 (fix A) to 6 were put into a private copy of main.tex (not in the shared folder). It compiles without errors, undefined references or overfull boxes and has 12 pages; the new remark keeps the number 6.3.

## 6. Optional

1. In the TeX source of arXiv:1507.08329, directly after Question 1.2, there is a sentence that is commented out, so it is not in the arXiv PDF: "It is possible that one could still solve the David-Semmes problem affirmatively by invoking the reflectionless measure machinery even if there is a counterexample to part (b), as there are weaker statements that would suffice for those purposes." So the authors knew that less than the classification is enough. Please check whether the published version (J. Eur. Math. Soc. 21) has such a sentence. If it has, "What is new" in Section 1.5 must quote it.
2. One sentence that the constants λ, ε_0, θ, M are not explicit, because compactness is used in Lemmas 3.2 and 5.1 and in [F].
3. Lemma 2.2: "for all j" → "for all large j".
