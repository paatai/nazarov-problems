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
