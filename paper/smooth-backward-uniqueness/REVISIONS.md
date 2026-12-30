Curated by Paata Ivanisvili

# Revisions after paper audits 1 and 2: `paper/smooth-backward-uniqueness/main.tex`

Both audits returned PASS WITH MINOR REVISIONS:

- `AUDIT_paper_1.md`: 4 required items (R1–R4) and 8 optional items (O1–O8).
- `AUDIT_paper_2.md`: 1 required item (R1) and 3 optional items (O1–O3).

All required items are applied, and all optional items except audit 1 O1. The note at the end of `targets/smooth-backward-uniqueness/AUDIT.md` (Theorem L is to be presented as partly known, and the novelty claim rests on Theorem A and Corollaries B, B′, C) is implemented by audit 1 R3 and R4 below.

No statement of a theorem, corollary, proposition or lemma was changed. The only change to a proof is in Lemma 5.1 (audit 2 R1).

## Versions

| file | audited version | revised version |
|---|---|---|
| `main.tex` | md5 `aff93d69fd2257ce995347348cdfdbf4`, 671 lines | md5 `0889e701ab1c2731b65bf4085c5af603`, 677 lines |
| `main.pdf` | md5 `15421693f084d7c81d7bcad27187bdbf`, 15 pages | md5 `65124772bad531376d4419b53af88080`, **16 pages** |

**Line numbers.** All line numbers below refer to the revised `main.tex`. Every edit replaced text inside a paragraph that occupies a single source line, so lines 1–647 have the same numbers in both versions. The two new bibliography entries shift later lines: by 3 after l. 647, and by 6 after old l. 668. Changed lines: 44, 64, 80, 104, 144, 147, 152, 155, 157, 159, 182, 409, 421, 477, 484, 530, 565, 648–649 (new), 664, 672–673 (new).

**Build and checks**

- `pdflatex` three times: no warnings, no overfull or underfull boxes, and no undefined references in `main.log`.
- `pdftotext`: no `??`, and all citations resolve. The new entries are [Ly] = [13] and [Z1] = [21].
- `latexmk -c` was run. The directory contains only `main.tex`, `main.pdf`, `code/`, `STATUS.md`, `REVISIONS.md` and the two audit reports.
- PDF metadata: Author is Paata Ivanisvili, and the Creator and Producer fields are empty.
- The mandated acknowledgment sentence is still l. 608, the last line of text before the bibliography. It remains the only mention of tools in the TeX and in the PDF text. Publisher names appear only in bibliography entries.
- `code/check_constants.py` was re-run. Its output is identical to `code/check_constants_output.txt`.
- The numbering of sections, theorems, lemmas, remarks and equations is unchanged.

## Locators in [AN1] (CPAM numbering)

Audit 1 checked the 1961 Courant Institute report version of Agmon–Nirenberg. There, Lyubič's theorem is in Ch. III, §8, and the analyticity theorem is in Ch. IV, §12. The paper cites the journal version, Comm. Pure Appl. Math. 16 (1963), 121–239, whose numbering differs. I checked that version's table of contents and text:

- **Finite Cauchy problem.** It is in Chapter I, §1 ("Finite Cauchy problem", p. 130), as Theorem 1.1.
  - Agmon and Nirenberg introduce it as "essentially the same as a result of Yu. I. Lyubič", and note that it holds also for weak solutions.
  - Statement: a solution of \(\frac1i u'-\mathcal A u=0\) on \([0,T]\) with \(u(T)=0\), where \(R(\lambda)=O(e^{a\operatorname{Im}\lambda})\) on a Jordan arc going to \(\infty\) inside a closed angle in the open upper half-plane. If \(T>a\), then \(u(t)=0\) for \(t\ge a\).
- **Chapter III** of the CPAM version is "Stability at infinity" (§§9–10), and §8 there is "Completeness of exponential solutions".
- **Analyticity.** It is Theorem 4.4, in Chapter IV ("Regularity of solutions"), §12 ("Sufficient conditions").
  - The resolvent is required to exist in the double sector \(|\arg(\pm\lambda)|\le\alpha\), with \(0<\alpha<\pi/2\), and to satisfy \(|R(\lambda)|=O(\exp\{A|\operatorname{Im}\lambda|+\epsilon|\lambda|\})\) for every \(\epsilon>0\).
  - The solution \(u\) is \(C^1\) on \(|t|<a\) with values in \(D_{\mathcal A}\), and \(Lu=f\) is analytic there.
  - Conclusion: \(u\) is analytic on \(|t|<a-A\).

The paper therefore cites [AN1, §1], [AN1, Theorem 1.1] and [AN1, Chapter IV, Theorem 4.4].

**Lyubič.** The entry is Dokl. Akad. Nauk SSSR **130** (1960), no. 5, 969–972 (Russian); English transl., Soviet Math. Dokl. **1** (1960), 110–113. These data agree with the reference list of the CPAM version of [AN1].

---

## Audit 1 (`AUDIT_paper_1.md`)

### R1 (required): the NZ hypothesis is misquoted in the abstract

*Request.* Add NZ's hypothesis that \(\mathcal G\) has bounded derivatives.

*Change (l. 44).* "when $\cG$ is smooth, $\cG(0)=0$ and …" now reads:

```
when $\cG$ is smooth with bounded derivatives, $\cG(0)=0$ and $\sup\|D\cG\|\le\frac14$
```

### R2 (required): l. 80, "These nonlinearities are not smooth"

*Request.* This claim is not proved for the companion paper's Theorem 1.2. Replace it by the finite-order-extinction argument of Remark 6.2, and extend Remark 6.2 to cases (b) and (c).

*Change (l. 80).* The old sentence was "These nonlinearities are not smooth; for the first construction, no continuous nonlinearity for which the constructed curve is a solution is differentiable at the origin \cite[Proposition~7.4]{Iv}." It is replaced by:

```
For the construction of \cite[Theorem~1.1]{Iv}, no continuous nonlinearity for which the constructed curve is a solution is differentiable at the origin \cite[Proposition~7.4]{Iv}; the solutions constructed for \cite[Theorem~1.2]{Iv} vanish only to finite order at the extinction time, so no $\cG$ satisfying \eqref{eq:NZhyp} admits them (Remark~\ref{rem:finiteorder}).
```

*Change (Remark 6.2, l. 565).* The remark now covers all three cases of [Iv, Theorem 1.2]:

```
Let $\gamma_0\in(0,1]$. In case (a) of \cite[Theorem~1.2]{Iv}, the solution $x$ of \cite[Theorem~5.5]{Iv}, which together with the zero solution violates backward uniqueness for a Lipschitz nonlinearity with constant at most $\gamma_0$, satisfies $\|x(t)\|=\frac{\sqrt3}2\eps(1-t/t')^{256/\gamma_0^2}$ for $0\le t<t'$ and $x(t)=0$ for $t\ge t'$. In case (b), the solution of \cite[Corollary~5.6]{Iv} has norm $\|x(t/\eta)\|$ at time $t$, and in case (c), the proof of \cite[Theorem~5.11]{Iv} gives $\|x(t)\|\ge c\,(1-t/t')^{1/\mu}$ for $0\le t<t'$, where $t'$ is the extinction time of that solution and $c,\mu>0$ are constants. So in all three cases the solution vanishes only to finite order at its extinction time. By Proposition~\ref{prop:structure}(a), applied to $x_1=x$ and to the solution $x_2=0$, there is no $\cG$ satisfying \eqref{eq:NZhyp} for which such an $x$ is a solution. (This also follows directly from \cite[Theorem~1.3]{NZ}, since $x$ is not $C^\infty$ at the extinction time.)
```

*Change (l. 147).* "such as the transport solution of \cite[Theorem~5.5]{Iv}" now reads "such as the transport solutions of \cite[Theorem~1.2]{Iv} (Remark~\ref{rem:finiteorder})".

### R3 (required): credit for the closed-range and \(A\le0\) cases of Theorem L

*Request.* At l. 144 and l. 159, credit these cases to [Iv, Theorem 1.3(a),(b)].

*Change (l. 144).* This sentence is new:

```
If $A$ has closed range or $A\le0$, it follows from \cite[Theorem~1.3(a),(b)]{Iv}, which applies to every $\cG$ with Lipschitz constant less than $1$ and does not require bounded solutions.
```

The full new paragraph is quoted under R4.

*Change (l. 159).* The list of known special cases now reads: "its special cases $L=0$, $A$ with closed range, $A\le0$, and $A\ge0$ injective were known \cite{NZ,Iv}".

### R4 (required): attribution of Theorem L and of analyticity in time without a semigroup

*Request.* The method of Theorem L is classical (Lyubič 1960; Agmon–Nirenberg 1963), and for injective \(A\), Theorem L follows from their theorem via \(v=Ae\). The audit asks for the following:

- correct the description of [AN1] at l. 157;
- cite Lyubič, after verifying the bibliographic data;
- attribute the method at l. 144 and l. 152;
- cite [AN1, Ch. IV] at l. 155 for the linear case of analyticity;
- tone down the novelty claim at l. 159. Theorem L is a known-method result, new only in the generality stated if at all, and the novelty rests on Theorem A and Corollaries B, B′, C.

*Change (l. 157, description of [AN1]).* [AN1] is removed from the list of log-convexity works, and the Lyubič–Agmon–Nirenberg method is described. New paragraph:

```
\emph{Backward uniqueness.} The classical backward uniqueness theorems for abstract parabolic equations of \cite{AN2,BT,ESS,Gh,Ku,LM} use logarithmic convexity or related arguments and need a symmetric principal part that is regular in time; see \cite[\S1.4]{Iv} for why they do not apply directly to \eqref{eq:main}. A different method, which needs no symmetry, is due to Lyubi\v{c} \cite{Ly}; see \cite[\S1]{AN1}. It gives backward uniqueness for $\frac1iu'=\mathcal Au$, with a closed operator $\mathcal A$ in a Banach space, provided that the resolvent of $\mathcal A$ satisfies a growth condition along a curve that goes to infinity inside a closed angle in the open upper half-plane; the proof uses the Fourier transform, the Phragm\'en--Lindel\"of principle and the Paley--Wiener theorem. Theorem~\ref{thm:L} is an application of this method. Deriving backward uniqueness from analyticity in time is classical; the point here is Theorem~\ref{thm:A}.
```

*Change (l. 144).* This paragraph contains the attribution, the R3 credit, and the deduction from [AN1, Theorem 1.1] via \(v=Ae\) for injective \(A\). It replaces "… For indefinite $A$ there is no semigroup in either time direction, and we use a Fourier--Laplace transform instead." New paragraph:

```
No boundedness of $e$ is assumed, and Theorem~\ref{thm:L} does not use \cite{NZ}. Several special cases are known. For $L=0$ the conclusion can be obtained from the spectral representation of solutions in \cite[\S3]{NZ} (see Lemma~3.5 and Remark~3.6 there). If $A$ has closed range or $A\le0$, it follows from \cite[Theorem~1.3(a),(b)]{Iv}, which applies to every $\cG$ with Lipschitz constant less than $1$ and does not require bounded solutions. For $A\ge0$ injective it is \cite[Theorem~1.3(c)]{Iv}, proved there by realizing $A^{1/2}e$ as an orbit of a holomorphic semigroup. For indefinite $A$ there is no semigroup in either time direction, and we use instead the Fourier--Laplace transform method of Lyubi\v{c} \cite{Ly} and Agmon and Nirenberg \cite[\S1]{AN1}. In fact, for injective $A$, Theorem~\ref{thm:L} can be deduced from the theorem of Lyubi\v{c} in the form \cite[Theorem~1.1]{AN1}. Indeed, after complexification, $v:=Ae$ satisfies $\frac1iv'=\mathcal Av$, where $\mathcal A:=i(I-L)A^{-1}$ is a closed operator whose domain is the range of $A$. By Step~3 of the proof in Section~\ref{s:L}, its resolvent $(\lambda-\mathcal A)^{-1}=iA(I-L+i\lambda A)^{-1}$ is bounded on every ray $\{\arg\lambda=\phi\}$ with $0<\phi<\pi$ and $|\cos\phi|>\|L\|$. After a mollification in time, \cite[Theorem~1.1]{AN1} gives $v=0$, hence $e=0$. Our proof is self-contained, and it also covers non-injective $A$.
```

*Change (l. 152, ideas of the proof of Theorem L).* This sentence is prepended:

```
We follow the method of Lyubi\v{c} \cite{Ly} and Agmon and Nirenberg \cite[\S1]{AN1}.
```

*Change (l. 477, first sentence of Section 5).* New sentence:

```
The proof of Theorem~\ref{thm:L} follows the method of Lyubi\v{c} \cite{Ly} and Agmon and Nirenberg \cite[\S1]{AN1}; see the discussion after Theorem~\ref{thm:L}.
```

*Change (l. 155, analyticity in time).* These sentences are inserted:

```
For linear equations, analyticity in time does not require a semigroup: Agmon and Nirenberg \mbox{\cite[Chapter~IV, Theorem~4.4]{AN1}} proved it for $C^1$ solutions of $\frac1iu'-\mathcal Au=f$ with $f$ analytic, assuming only a growth condition on the resolvent of the closed operator $\mathcal A$ in a double sector around the real axis. Applied to $v=Ax$ and $\mathcal A=i(I-L)A^{-1}$ as in the discussion after Theorem~\ref{thm:L}, with the resolvent bound of Step~3 in Section~\ref{s:L}, this gives the qualitative analyticity in Theorem~\ref{thm:A} when $\cG=L$ is linear and $A$ is injective.
```

The `\mbox` keeps the citation from breaking across the page 4/5 boundary. The next sentence, which was "Theorem~\ref{thm:A} shows that bounded solutions are nevertheless analytic in time, …", now reads:

```
Theorem~\ref{thm:A} shows that bounded solutions are analytic in time also for nonlinear $\cG$ and for non-injective $A$, with a radius of analyticity at least $t/(4Q)$ that does not depend on $A$.
```

*Change (l. 159, novelty).* The old text was "As far as we can tell, Theorem~\ref{thm:A}, Corollaries~\ref{cor:B}, \ref{cor:Bprime} and~\ref{cor:C}, and Theorem~\ref{thm:L} are new. The proof of Theorem~\ref{thm:L} is elementary, and its special cases $L=0$ and $A\ge0$ injective were known \cite{NZ,Iv}." It is replaced by:

```
As far as we can tell, Theorem~\ref{thm:A} and Corollaries~\ref{cor:B}, \ref{cor:Bprime} and~\ref{cor:C} are new; the novelty of this paper rests on these results. Theorem~\ref{thm:L} is an application of the method of Lyubi\v{c} and Agmon--Nirenberg \cite{Ly,AN1}. For injective $A$ it can be deduced from their theorem, as explained after Theorem~\ref{thm:L}, and its special cases $L=0$, $A$ with closed range, $A\le0$, and $A\ge0$ injective were known \cite{NZ,Iv}. It is new, if at all, only in the generality stated. Its point is the resolvent bound of Step~3 of its proof, which holds for every bounded self-adjoint $A$, whatever its sign, and we include a self-contained proof that also covers non-injective $A$.
```

*Change (l. 80).* The phrase "In this paper we remove both obstructions for analytic nonlinearities, and the first one for linear nonlinearities." now reads "… for analytic nonlinearities and, by a classical method, the first one for linear nonlinearities."

*Change (abstract, l. 44; the optional part of R4(c)).* "by a Fourier--Laplace transform argument." now reads "by the Fourier--Laplace transform method of Lyubi\v{c} and of Agmon and Nirenberg."

*Change (bibliography, l. 648–649).* New entry:

```
\bibitem{Ly}
Yu.~I.~Lyubi\v{c}, \emph{Conditions for the uniqueness of the solution to Cauchy's abstract problem}, Dokl. Akad. Nauk SSSR \textbf{130} (1960), no.~5, 969--972 (Russian); English transl., Soviet Math. Dokl. \textbf{1} (1960), 110--113.
```

*Locators.* The CPAM numbering is used: [AN1, §1], [AN1, Theorem 1.1] and [AN1, Chapter IV, Theorem 4.4]. The audit's "Ch. III, §8" refers to the 1961 report; see "Locators in [AN1]" above. The audit's Schur-complement reduction of non-injective \(A\) is not reproduced. The paper instead states that its self-contained proof covers non-injective \(A\), and it no longer claims that this case is new.

### Optional items of audit 1

- **O1 (l. 70): drop "lines 1785–1786 of its source file".** Not applied. The brief for this paper specifies the quotation by that location (arXiv:2203.14862, §5, source lines 1785–1786). The paper gives both the page (p. 18 of v1) and the source lines, so either can be used to check the quotation. Dropping it is a one-phrase change if the auditors insist.
- **O2 (l. 104).** Applied in two places:
  - The scaling sentence now reads "if $x$ solves \eqref{eq:main} and $\lambda>0$, then $y(s):=x(\lambda s)$ solves …".
  - The \(Q=40\) sentence now reads "so, letting $\rho\to\infty$ in \eqref{eq:Q}, one can take $Q=40$". Here \eqref{eq:Q} is (1.5).
- **O3 (Remark 3.4, l. 409).** Applied. This sentence is appended:

  ```
  That the power $t^{-k}$ cannot be improved for fixed $k$ was already observed in \cite[Remark~2.4]{NZ}, with a diagonal operator $A$; the point here is the dependence on $k$ and the radius of analyticity.
  ```
- **O4 (l. 64).** Applied: "some further reductions \cite{PZ,Z1}". The new entry [Z1] is at l. 672–673:

  ```
  K.~Zumbrun, \emph{Invariant manifolds for a class of degenerate evolution equations and structure of kinetic shock layers}, in: Theory, Numerics and Applications of Hyperbolic Problems~II (Aachen, 2016), Springer Proc. Math. Stat. \textbf{237}, Springer, Cham, 2018, 691--714; arXiv:1612.06489.
  ```
- **O5 (Remark 3.6, l. 421).** Applied. This sentence is inserted:

  ```
  In Corollary~\ref{cor:C}, the constant $\frac14$ in the condition $\ell_0<\frac14$ and in the definition of $r_1$ is then replaced by $\gamma$, and the constant $48$ in the bilinear case by $12/\gamma$.
  ```

  The new constant follows from \(r_1=\gamma/(12\|B\|)\) for \(\ell_0=0\), \(C_{\mathcal G}=\|B\|\) and \(\rho=1\).
- **O6 ([Pa], l. 664).** Applied: "Applied Mathematical Sciences \textbf{44}, Springer-Verlag, New York, 1983." This is a publisher, which the writing rule allows.
- **O7 (Remark 5.2, l. 530).** Applied. This sentence is inserted:

  ```
  A bound on a single ray in the open upper half-plane would suffice, as in \cite[Theorem~1.1]{AN1}: since $\|V(\zeta)\|\le\|w\|_{L^1}$ on the real axis, Lemma~\ref{lem:PL} can be applied in the two sectors between the real axis and the ray.
  ```
- **O8 (l. 60, l. 181–182): NZ's "for all \(k\)".** Applied via the footnote at l. 182; see audit 2 O1.

---

## Audit 2 (`AUDIT_paper_2.md`)

### R1 (required): Lemma 5.1 with \(M=0\)

*Request.* The statement (l. 480) allows \(M=0\), and \(M=0\) is possible in the proof of Theorem L (l. 518). The proof (l. 484) chooses \(R_0\) with \(|F_\epsilon|\le M\) outside a disc, which fails for \(M=0\). Use \(M+\eta\) and let \(\eta\to0\).

*Change (l. 484).* The old text was "Choose $R_0>0$ such that $|F_\epsilon|\le M$ on … gives $|F_\epsilon|\le M$ on $\Sigma\cap\{|z|\le R\}$. Hence $|F_\epsilon|\le M$ on $\Sigma$, and letting $\epsilon\to0$ gives $|F|\le M$." It is replaced by:

```
Let $\eta>0$, and choose $R_0>0$ such that $|F_\epsilon|\le M+\eta$ on $\Sigma\cap\{|z|\ge R_0\}$. For $R\ge R_0$, the maximum principle on the bounded region $\Sigma\cap\{|z|<R\}$, whose boundary consists of two segments in $\partial\Sigma$ and an arc of the circle $\{|z|=R\}$, gives $|F_\epsilon|\le M+\eta$ on $\Sigma\cap\{|z|\le R\}$. Hence $|F_\epsilon|\le M+\eta$ on $\Sigma$. Letting $\eta\to0$ and then $\epsilon\to0$ gives $|F|\le M$.
```

The statement of Lemma 5.1 (l. 480, \(M,C,c\ge0\)) and its use at l. 518–522 are unchanged and now covered for \(M=0\).

### O1 (l. 59–61 and l. 182): NZ's "for all \(k\)"

*Change (l. 182).* "The hypotheses of \cite[Theorem~1.3]{NZ} are exactly …" now reads "… are the boundedness and self-adjointness of $A$, condition \eqref{eq:NZhyp},\footnote{…} and $x\in L^\infty$". The new footnote is:

```
In \cite{NZ} the last condition in \eqref{eq:NZhyp} is stated as $\sup\|D^k\cG\|<\infty$ for all $k$; read with $k=0$, it would also require $\cG$ to be bounded. This makes no difference. The constants in \cite[Theorem~1.3]{NZ} depend only on $\sup\|D^j\cG\|$ for $1\le j\le k+1$, and boundedness can be arranged without changing $\cG$ on the values of a given bounded solution $x$. Indeed, let $R\ge\|x\|_{L^\infty}$, let $h\in C^\infty([0,\infty))$ satisfy $h(r)=r$ for $r\le R$ and $0\le h'\le1$, with $h$ constant for large $r$, and put $\pi_R(z):=h(\|z\|)\,z/\|z\|$ for $z\ne0$ and $\pi_R(0):=0$. Then $\pi_R$ has bounded derivatives of all orders, $\|D\pi_R(z)\|\le\max\{h'(\|z\|),h(\|z\|)/\|z\|\}\le1$, and $\pi_R(z)=z$ for $\|z\|\le R$. So $\cG\circ\pi_R$ is bounded and satisfies \eqref{eq:NZhyp}, and $x$ is a weak $L^2_\loc$ solution of \eqref{eq:main} with $\cG\circ\pi_R$ in place of $\cG$.
```

This covers the unbounded maps to which the paper applies NZ: linear \(\mathcal G\) at l. 104, and the cut-off \(\widetilde{\mathcal G}\) in Corollary C and Remark 4.3.

### O2 (l. 64): cite [Z1]

Applied; see audit 1 O4. The entry [Z1] is at l. 672–673.

### O3 (l. 664): Pazy's publisher

Applied; see audit 1 O6.

---

## Other edits

- **l. 157.** The citation list is sorted as `\cite{AN2,BT,ESS,Gh,Ku,LM}`, so it prints as [2, 3, 6, 8, 11, 12].
- **Page count.** It grew from 15 to 16 because of the added text. The bibliography starts on p. 16.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

---

# Version 2, revision 1

Everything above this line is the unchanged record of version 1. This section records the revision of version 2 (commit c4d1b191) after its two paper audits:

- `AUDIT_paper_1_v2.md` (md5 `fa2e69815552c356ca6e16a87a1258bb`): PASS WITH FIXES, with 3 required fixes (R1–R3, all wording) and 5 optional suggestions (O1–O5).
- `AUDIT_paper_2_v2.md` (md5 `2ecaa106dc1fef4b8829d70f0d54d573`): PASS, with 0 required fixes and 6 optional suggestions (O1–O6).

All three required fixes are applied with the auditor's exact texts. The adopted optional suggestions are audit 1 O1, O2 and O3 and audit 2 O2, O4 and O6. Audit 2 O3 is merged with audit 1 O2, which concerns the same phrase of the abstract. The suggestions not adopted are listed at the end with reasons.

No statement of a theorem, lemma, proposition or corollary changed, and no proof changed. The changes are in the abstract, the last paragraph of §1.3, §1.5, two paragraphs of §1.6, Remark 7.7(a), the sentence after the list (a)–(g) of Example 7.17, and the paragraph "Quasi-analytic classes" of §8.

## Versions

| file | audited (version 2) | revised (version 2, revision 1) |
|---|---|---|
| `main.tex` | md5 `c6982b9c697db2234a233a57862efd14`, 1070 lines | md5 `357506b7dde78f040d73054646a4f2bc`, 1070 lines |
| `main.pdf` | md5 `c382699ebc7bb7ba7da59c8a4b88d631`, 26 pages | md5 `13b6e42ebec0232179fd6956002371d5`, **26 pages** |
| `code/check_v2.py` | md5 `4647cdf8936deddf8cfe53c85fec56d4` | md5 `22776a66e866f3d33253235adffd0fdc` (one check added) |
| `code/check_v2_output.txt` | md5 `0de0ab2c9a3833367ccfc51d7d8dea4e`, 62 checks | md5 `1ef9d31d4f21842e8bf2af4247bab82d`, 63 checks |

**Line numbers.** Every edit replaced text inside a paragraph that occupies a single source line, and no line was added or removed. So old and new line numbers coincide ("l. n → l. n" below). The changed lines are 45, 173, 181, 190, 192, 802, 945 and 981. Page numbers refer to the revised PDF.

## Build and checks

- Four `pdflatex` passes (`timeout 600 nice -n 10`) in a fresh /tmp directory, all with exit code 0; only `main.pdf` was copied back, and there are no auxiliary files in the paper directory. The final `main.log` has no warnings, no overfull or underfull boxes, no undefined references or citations and no rerun request; its only hit for these words is the banner of the package `rerunfilecheck`.
- 26 pages, as before; the bibliography still starts on p. 25, and the mandated acknowledgment line is still the last line before it. Only the page break between pp. 23 and 24 moved.
- `pdftotext`: no `??`. The new cross-references print as intended: Remark 3.4 (`rem:sharp`), Lemmas 7.1 and 7.2, Corollaries B_M, 7.8 and 7.9, Remark 7.5(a) and Remark 7.20.
- `pdfinfo`: Title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty. The `\author` line, `pdfauthor` and the acknowledgment line are unchanged.
- A grep over `main.tex`, the PDF text and `code/` for names of companies, labs, products or software agents and for e-mail addresses finds only the mandated acknowledgment line.
- `code/check_v2.py` (`timeout 600 nice -n 10`, about 2 s): 63 checks, all `[OK]`, ending with "All checks passed.". The new check confirms the inequality \(M^\sharp_l\le4^l(l!)^2\) that R2 adds to Example 7.17: it checks \(\varrho_i\le4i^2\) exactly and the product inequality in logarithms, for \(l\le2^{17}\). The other 62 output lines are byte-identical to the previous output. `code/check_constants.py` is unchanged, and its rerun output is identical to `code/check_constants_output.txt`.

## Required fixes (audit 1)

### R1 — the open question included sequences for which Theorem A_M is false

*(a) §1.3, last paragraph, l. 173 → l. 173 (p. 5).* Old:

```
We do not know whether Theorem~\ref{thm:AM} and Corollary~\ref{cor:BM} hold for every log-convex $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic.
```

New (the auditor's text):

```
We do not know whether Corollary~\ref{cor:BM} holds for every log-convex $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic, nor whether Theorem~\ref{thm:AM}, with a constant depending on $M$ in place of $Q_M$, holds for every such $M$ with $M_1=1$ and $M_l\ge c^l\,l!$ for some $c>0$ and all $l$; some lower bound of this kind is needed, since for $\cG=0$ Remark~\ref{rem:sharp} excludes, for instance, $M_l=(l!)^{1/2}$.
```

*(b) §8, paragraph "Quasi-analytic classes", first sentence, l. 981 → l. 981 (p. 25).* Old:

```
Do Theorem~\ref{thm:AM} and Corollary~\ref{cor:BM} hold for every log-convex sequence $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic?
```

New (the auditor's text):

```
Does Corollary~\ref{cor:BM} hold for every log-convex sequence $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic? Does Theorem~\ref{thm:AM}, with a constant depending on $M$ in place of $Q_M$, hold for every such $M$ with $M_1=1$ and $M_l\ge c^l\,l!$ for some $c>0$ (by Remark~\ref{rem:sharp}, some lower bound of this kind is needed)?
```

The auditor's main proposal was used, not the minimal alternative (deleting "Theorem~\ref{thm:AM} and"). The next sentence of §1.3 ("we give such a sequence $M^\sharp$") is unchanged. As the audit notes, \(M^\sharp\) satisfies the new lower bound after normalization, since \(M^\sharp_l/4^l\ge4^{-l}l!\) by Example 7.17(d). A scratch recomputation (not saved) confirms the audit's numbers for \(M_l=(l!)^{1/2}\) and \(\mathcal G=0\): with \(Q_M=40\) and \(t=1\), the lower bound of Remark 3.4 first exceeds (1.9) at \(k=4322\).

### R2 — "our results do not apply" to M♯ is not true of Theorem A_M

*(a) §1.3, last paragraph, l. 173 → l. 173 (p. 5).* Old:

```
so that our results do not apply to it,
```

New (the auditor's text):

```
so that our backward uniqueness results do not apply to it,
```

*(b) Example 7.17, second sentence of the paragraph after the list (a)–(g), l. 945 → l. 945 (p. 24).* Old:

```
So our results do not apply under \eqref{eq:GM} with $M=M^\sharp$, even after domination.
```

New (the auditor's text):

```
So Corollaries~\ref{cor:BM}, \ref{cor:BMprime} and~\ref{cor:CM} do not apply under \eqref{eq:GM} with $M=M^\sharp$, even after domination. Theorem~\ref{thm:AM}, which does not use quasi-analyticity, still applies after domination, for instance by $(l!)^2$, since $M^\sharp_l\le4^l(l!)^2$ by (c); but every strongly log-convex sequence that dominates $M^\sharp$ has a class that is not quasi-analytic.
```

The inequality \(M^\sharp_l\le4^l(l!)^2\) follows from (c), since \(\max\{4,i^2\}\le4i^2\) for \(i\ge1\). It is the one new numerical inequality in Section 7, and the new check in `code/check_v2.py` confirms it (see "Build and checks"). The abstract, which used the same phrase, is changed under audit 1 O2 below.

### R3 — how strong log-convexity is used

*§1.3, first sentence of the last paragraph, l. 173 → l. 173 (p. 4).* Old:

```
and we use it only through an inequality for weighted compositions (Lemma~\ref{lem:W}).
```

New (the auditor's text):

```
and we use it only through the elementary inequalities of Lemmas~\ref{lem:weights} and~\ref{lem:W}, the second of which is an inequality for weighted compositions.
```

## Adopted optional suggestions

### Audit 1 O1 — the inequality behind the classical composition theorem

*§1.5, paragraph on Theorem A_M and Corollary B_M, l. 181 → l. 181 (p. 5).* Old:

```
Without the factors $\lambda_{a_i}^{1/2}$, this is the inequality behind the classical composition theorem
```

New (the auditor's text):

```
Without the factors $\lambda_{a_i}^{1/2}$ and $m_2^{(l-1)/2}$, this is the inequality behind the classical composition theorem
```

### Audit 1 O2 and audit 2 O3, merged — the abstract

*Abstract, l. 45 → l. 45 (p. 1).* Old:

```
we give such a sequence to which our results do not extend.
```

New:

```
we give such a sequence to which our uniqueness results do not apply.
```

This deviates from both auditors' texts. Audit 1 O2 proposed "our uniqueness results do not extend", for consistency with R2. Audit 2 O3 proposed "our results do not apply", to match §1.3 and Example 7.17. Audit 2's exact text would contradict R2, since Theorem A_M does apply to \(M^\sharp\) after domination. The merged text takes "uniqueness" from audit 1 and "apply" from audit 2, so the abstract now matches the corrected §1.3 ("our backward uniqueness results do not apply to it") and Example 7.17.

### Audit 1 O3 — redundant clause in Remark 7.7(a)

*Remark 7.7(a), l. 802 → l. 802 (p. 20).* Old:

```
(a) For $N_k=k!$, Lemma~\ref{lem:identityM}, combined with the Denjoy--Carleman theorem, gives only the special case
```

New (the auditor's deletion):

```
(a) For $N_k=k!$, Lemma~\ref{lem:identityM} gives only the special case
```

Audit 2 O5 concerns the same clause. Its concern, that the clause reads as if the theorem were an extra ingredient, is removed by the deletion.

### Audit 2 O2 — heuristic status in §8

*§8, paragraph "Quasi-analytic classes", l. 981 → l. 981 (p. 25).* Old:

```
By Lemma~\ref{lem:noweight} and the heuristic Remark~\ref{rem:heuristic}, a proof for $M^\sharp$ would need cancellations in the Fa\`a di Bruno sum or a mechanism other than quasi-analyticity in time.
```

New (the auditor's text):

```
Lemma~\ref{lem:noweight} and the heuristic Remark~\ref{rem:heuristic} suggest that a proof for $M^\sharp$ would need cancellations in the Fa\`a di Bruno sum or a mechanism other than quasi-analyticity in time.
```

### Audit 2 O4 — time regularity in the class of M

*§1.6, paragraph "Quasi-analytic classes", l. 190 → l. 190 (p. 6).* Old:

```
The point of Theorem~\ref{thm:AM} is that regularity in time in the class of the nonlinearity persists for degenerate and indefinite $A$, with constants that do not depend on $A$.
```

New (the auditor's text):

```
The point of Theorem~\ref{thm:AM} is that regularity in time in the class of the nonlinearity persists for degenerate and indefinite $A$ (on half-lines, for derivation-closed $M$; Remark~\ref{rem:timeclass}(a)), with constants that do not depend on $A$.
```

### Audit 2 O6 — Lemma 7.19 in the novelty paragraph

*§1.6, paragraph "Novelty", l. 192 → l. 192 (p. 6).* Old:

```
and for Lemma~\ref{lem:noweight} on the limits of our method.
```

New (the auditor's text):

```
and for Lemma~\ref{lem:noweight}, which concerns the limits of our method (Remark~\ref{rem:heuristic}).
```

## Suggestions not adopted

- **Audit 1 O4** (Lemma 7.19, the choice \(v_i:=i\,\xi_i\)): it simplifies a proof that both audits found correct; it is not a correction, and it would change the mathematics of the proof.
- **Audit 1 O5** (Remark 7.20, transfer to \((0,\infty)\) by \(y(t):=f(\log t)\)): it adds a new mathematical claim (the bound \(\sum_l|s(k,l)|\,l!\le C^kk!\) for Stirling numbers of the first kind) that would need its own proof, inside a remark that is labelled heuristic.
- **Audit 2 O1** (citations of Tanabe 1967 and Kannai–Raimondo 2013 in §1.6): it adds two references known to the auditor only from abstracts and metadata, and it would renumber the bibliography; it is not a correction.
- **Audit 2 O3, exact text** ("our results do not apply"): it would contradict R2; merged with audit 1 O2 instead (see above).
- **Audit 2 O5** (Remark 7.7(a), "whose proof uses the Denjoy--Carleman theorem"): superseded by audit 1 O3, which deletes the same clause.

Audit 2's observation on Lemma 7.2(b) asks for no change. Its note for `STATUS.md` (item 11, the Rudin locators) is taken up in `STATUS.md`, part "Version 2", which also records the version-2 audits and this revision.

# Version 2, revision 2 (22:03 PT, 21 December 2026): status of the question

The question of [NZ, Section 5] under (1.2) (the "Question") and Problem 6.3 have been answered since, in the negative (`targets/smooth-backward-nonuniqueness/AUDIT.md`; sheet N181). Exactly eight lines of `main.tex` differ from version 2, revision 1:
- l. 45 (abstract): "For general smooth G the question remains open, and so does ..." → "... was open when this paper was written; it has been answered since, in the negative (see the note in the last section). The case of general log-convex sequences ... remains open; ...".
- l. 81 (introduction, last sentence of the paragraph): "remains open" → "was open when this paper was written; it has been answered since, in the negative (see the note in Section 8)".
- l. 176 (introduction, "Smooth counterexamples"): the same for the Question; "a hypothetical counterexample" → "any counterexample"; "which is open" (Problem 6.3) → "this problem has been answered since as well, also in the negative".
- l. 567 (first sentence of Section 6): "a hypothetical counterexample" → "any counterexample", and one sentence that points to the note.
- l. 601 (before Problem 6.3): "which we have not been able to solve" → "which was open when this paper was written; its answer is negative (see the note in Section 8)".
- l. 622 (Remark 6.5(a)): one sentence in parentheses added: the examples found since answer both questions.
- l. 977 (Section 8, "General smooth nonlinearities"): "was open when this paper was written", followed by a dated note with the result (no proof; "will be given elsewhere"). The last sentence ("a positive answer to Problem 6.3 would settle it") was deleted.
- l. 979 (Section 8, "Intermediate regularity"): "it was open when this paper was written. By the note above the answer is yes, even for G in C^∞"; the remark that the results of the paper do not apply was deleted.
No statement, proof, number or reference of the paper changed. `main.tex` md5 3c066f1e366bc5576f590c1e267fcac8; `main.pdf` 26 pages, md5 e0938c7a43c33aebd9bbc01a5b77fbb8; four runs, clean log.

**30 December 2026, 15:17 PT: one reference.** Section 8, note of 21 December 2026. Old: `The proofs will be given elsewhere (problem N181 of this collection).` New: `The proof is in the companion paper \emph{Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations} (2026), Theorem~1.1 \cite{Iv2}; the statement on Problem~\ref{prob:ML} follows by Proposition~\ref{prop:ML}(i).` Checked there: Theorem 1.1 with M_l = (l!)^s, s > 1, is the statement of the note (same operator, bound, solutions and extinction time). The negative answer to Problem 6.3 follows from it by Proposition 6.4(i), as the new sentence says. New reference [11]; the old references [11] to [27] are now [12] to [28]. No other change. `main.tex` md5 `480abfcabcdc55536c95e81af113d760` (before: `4f55b7e20bec36239d92087c3ebafb71`), `main.pdf` md5 `445b14c61896eb36e5b11317da1b0801` (changes with every build), 27 pages (before: 26; the old last page was full).
