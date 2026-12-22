Curated by Paata Ivanisvili

# Paper audit 1: `paper/sparse-information-loss`

*On the information lost when Calderón–Zygmund operators are replaced by sparse operators*, draft 1, 22 pages, problem N028 (partial).
Audited file: `main.tex`, md5 `62fd607aba36de1232a82e97d5b93fe9` at the start (03:24 PT) and at the end (04:07 PT), 22 December 2026.
The other auditor's files were not opened.

## Verdict: ACCEPT WITH FIXES

**0 FATAL, 0 MAJOR, 11 MINOR.** All proofs are complete and correct. The fixes concern credits, references and a few sentences; no statement and no proof changes. `code_audit1/fixes.diff` contains all of them (tested: `patch -p1` inside the paper folder, three runs of pdflatex, no warnings, no overfull boxes, 23 pages).

## 1. Proofs

Every proof was read line by line as if it were new, and all of them a second time after the check of the literature.

| statement | result |
|---|---|
| Lemmas 2.1–2.3, (F1)–(F5) | correct |
| Theorem 1, Remark 3.3, Proposition 1.1 (Lemmas 3.1, 3.2) | correct |
| Construction, Lemmas 4.1, 4.2, (4.2)–(4.6) | correct; sparseness 3/8, side ratios 4, 2, 2^{r+3}, 2^{r+2} and numbers of children recomputed |
| Lemma 5.2, (5.2), (5.3) | correct; both cases of (5.2) (8^n Nω(2^{3−r}) and 32^n Σω̃) recomputed |
| Lemmas 5.3, 5.4, Proposition 5.1, Steps 1–3, (5.6), (5.7), dyadic version (5.8) | correct |
| Theorem 2 (a)–(e), including the new short proof of (c) | correct |
| Proposition 1.2 | correct |
| Theorem 3 (a), (b), (c) | correct |
| Lemma 7.1, Theorem 4 (a) for martingale transforms, Theorem 4 (b) with the new weight | correct |
| Theorem 6 (a), (b), Lemma 9.1, Proposition 9.2 (merged proof), closing remark | correct |
| Section 10, items 2 and 6 | correct |

**Statements that had only one earlier check (Section 8).**

- **Theorem 5** (maximal function): *proof complete and correct.* Points that I checked in detail: the kernel formula for the average over the shifted grids and its bounds of size and smoothness (Lemma 8.1; T̄1 = T̄*1 = 0 because Δ_I1 = 0 and K̄(x,·) has bounded support); in Lemma 8.2 the choice A = 2^{n+2}, d_k ≥ λ_{k+1}π_{k+1} − 2^nλ_k at all points, π_k ≥ 3/4 with C₃ = (8n)^n, d_{k−1} ≥ λ_k/2, the case M₀μ ≤ C₃λ₁ with (8.1), and i₀ → −∞ with constants that do not depend on i₀; the reduction to dyadic lattices and the Carleson embedding.
- **Theorem 4 (a) for the class 𝒦₀**: *proof complete and correct.* The averages of σ along a chain of principal cubes grow at least by the factor 2, so the factor 4/3 is right; the operators that are used are self-adjoint with bounded kernels, so the second inequality in (7.1) follows by symmetry.

**New combinations named in STATUS.md:** one construction and one estimate for all examples, the new proof of Theorem 2 (c), the weight in Theorem 4 (b), Lemma 7.1, Proposition 9.2: all correct.

## 2. Which part of the question is answered

Section 1.1 quotes the question verbatim (compared with arXiv:1508.05639, beginning of Section 14), says that it fixes neither the operators nor the inequalities nor a measure of the loss, lists the four versions that are answered, and refers to Section 10 for open versions. This agrees with the sheet N028 (partial), and the paper claims nothing beyond the sheet except the items explained in STATUS.md. One point of the sheet's list of open questions is missing: matrix weights (M10).

## 3. Issues (all MINOR)

| no. | place | issue |
|---|---|---|
| M1 | abstract, (1) | The equivalence needs condition (M3). Without it the statement is false as written: let Φ(f;g) = 0 if |{g>α}| ≤ ‖f‖₁/α for all α>0, and Φ = ∞ otherwise. This depends only on |f| and monotonically on g, and it holds for all normalized operators by (3.3), but not for the sparse operator of two nested cubes Q′ ⊂ Q (take f = 1_{Q′}). Add "quasi-subadditively". |
| M2 | Section 1.2 | The cited sparse bounds assume that ω is subadditive; the paper assumes only that ω is nondecreasing. Harmless: a subadditive majorant with comparable Dini integral exists. |
| M3 | Section 1.3, "One weight" | The A₂ theorem is used for kernels with a Dini modulus; [Hyt12] treats Hölder moduli. Add [Lac17, HRT]; sharpness is [Pet07]. |
| M4 | after Theorem 5 | "For one operator Theorem 5 is false; see Section 1.4": the example there consists of two measures, not weights. Theorem 6 (b) of the paper gives weights, even σ = w^{-1}. |
| M5 | Section 1.4, "All operators" | Rutsky's theorem is about the maximal function on X and X′; the sparse operators were added by Nieraeth (he says so before his Theorem 1.2). Also worth saying: for L²(w) and H Theorem 6 (a) improves the exponent 2 of his Theorem A to 3/2 (this is on the sheet). |
| M6 | Section 1.4, "Two weights" | Closest known result to Theorem 5 is missing: in the same paper Rutsky proves that boundedness of all Riesz transforms from X to Y gives boundedness of M from X to Y if M is bounded on Y′. No conflict with the novelty claim: for Y = L²(w) his condition is w ∈ A₂. |
| M7 | Section 1.4, "One weight" | [Tsu14, Remark 2.3] is the number in the author's version. In the journal the remark has the number 2.7. |
| M8 | Section 1.4, last lines | "a loss in the power of the characteristic is known: compare …" does not say for which operators. For the Hilbert transform there is no such loss (2×2 weights attain Q^{3/2}); the loss concerns scalar martingale transforms and 2×2 weights. Also add Honzík–Lerner (December 2026, on the sheet): the sparse bound loses in the dependence on the Dini integral of the kernel. |
| M9 | Section 10, item 1 | [RS] has two measures. For weights the claim follows from Theorem 2, for every operator in 𝒦₀. |
| M10 | Section 10 | Matrix weights are missing in the list of open points. |
| M11 | references | [HM] has appeared: Arch. Math. (Basel) 109 (2017), no. 1, 49–58. Title of [DPTV] in the journal: *The matrix A₂ conjecture fails*. New entry [HL26]. |

## 4. Citations

*Opened in this audit, claim confirmed:* [LN] (quotation, Definition 2.1, Theorem 3.1, Lemmas 6.3 and 6.6, Section 8, Theorem 13.2 with 3^n families and the constant 14·3^n), [RS] Theorem 1.9 and Section 6, [LSU12] Section 10, [Nie] Theorems 1.2 and A, [FHF] Section 2.3 and Remark 2.3, [HM], [Kak22] Proposition 1.8, [HP13] Theorem 1.3 and (1.5), [Li26] Theorem 1.2, [Ler26], [DiP26], [CLR], [Cen26], [DP26] Theorem 1, [NPTV], [DPTV] Theorem 1.1, [BCMP] (which also quotes the theorem of [NTV99]), [Lac13] Theorem D, [Lac17], [HRT], [Ler16] Theorem 3.1, [LSU09] Theorem 1.11, [Tre15] Theorem 2.1, [Tsu14] (author's version).

*Not opened:* [Fuj78] (not accessible; the inequality with 2Q is confirmed by [Tsu14]), [Rut16] (abstract only; M5 and M6 use only what the abstract says), the journal version of [Tsu14] (the number 2.7 is taken from the publisher's text as shown by a search engine, and agrees with a count of the numbered items). For [BB18], [Ler13b], [DJ84], [FS72], [Saw82], [Hyt12], [Ler13a], [Pet07] I rely on later papers and on general knowledge.

*Bibliographic data* of all journal references were compared with Crossref and zbMATH; only the entries in M11 had to be changed.

## 5. Novelty

Searches on 22 December 2026: 22 queries in the arXiv listing (sparse operators against martingale transforms, Riesz and Hilbert transforms, one and two weights, loss, converse estimates, Fujii–Wilson constants), three web searches. No statement of Theorems 2–6 or of Proposition 1.2 was found. The newest related preprint, Y. Wu, arXiv:2612.24322 (15 December 2026), compares H with characteristics of two weights and does not overlap. "As far as we know" is used once and is appropriate.

## 6. House style

Author line and pdfauthor as required, disclosure sentence exactly once, no names of products, companies, assistants or project members, no e-mail addresses, no internal jargon, no undefined references, 35 references, all cited. `code/` is not mentioned in the paper.

## 7. Own numerical checks (evidence only)

- `hilbert_norm.py`: weight of Theorem 6 (b), N = 1,…,5. [w]/N² between 15 and 23, the discretised norm of H divided by N between 12 and 17 and decreasing in N, ‖𝒜_𝒮(σ1)‖²/(N³σ([0,1))) between 5.2 and 3.3 (the paper proves ≥ 1).
- `lambda_growth.py`: exact Carleson constants for the family in `optional_lambda.diff`, and brute-force check of the side ratios and numbers of children for n = 1.
- `lp_lemmas.py`: random tests of the two elementary inequalities in `optional_exponents.diff` and of the A_p constant of its weight.

## 8. Optional statements (not part of the fixes; they need a second check before use)

Both diffs are to be applied after `fixes.diff`, in any order; all combinations were compiled without warnings. Their proofs were checked only by me.

**`optional_exponents.diff`** answers one half of open item 2 in Section 10. New Section 8.4 with Theorem 7: *Theorems 4 and 5 hold for all 1 < p < ∞.* That is, ‖M(fσ)‖_{L^p(w)} ≤ C sup_{𝒦₀}‖T‖_{p;σ→w}‖f‖_{L^p(σ)}; if a ≤ ⟨σ⟩_Q^{p−1}⟨w⟩_Q ≤ A on a Λ-Carleson family 𝒮, then ‖𝒜_𝒮‖_{p;σ→w} ≤ CΛ(1+log₂(A/a)) times the supremum over the martingale transforms, or over 𝒦₀; in particular the loss on L^p(w), w ∈ A_p, is at most of order 1+log[w]_{A_p}, and the logarithm is attained for every p. The proof takes two pages: Khintchine's inequality replaces the orthogonality of random signs, an elementary lemma on sums of a_Q1_Q in L^p replaces the square, and the L^p testing theorem of [LSU09, Tre15] is used. What to check first: (8.5) (the exponent 2−p < 1 and the weak type inequality; for p > 2 the roles of σ and w are exchanged) and the admissibility of the weight in (c). The analogue of Theorem 6 for p ≠ 2 stays open.

**`optional_lambda.diff`** (Section 10, item 4). The exponent C(Λ)δr in Theorem 3 (c) must grow linearly in Λ, as in the paper's upper bound: for all k ≥ 1, r ≥ 4 there is a (4/3)(k+1)-Carleson family with (i) for r+3 and (ii) for n(r+3), and weights with ‖T‖ ≤ 1 for all T ∈ 𝒦_δ and ‖𝒜_𝒮‖ ≥ c(n,δ)2^{δkr}. In the same way C(n,Λ) ≥ c_nΛ in Theorem 3 (a). The proof (one paragraph) adds k−1 intermediate cubes above every marked cube of 𝒮_{N,kr}. The exact rate stays open.

## 9. Files

| file in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` | a8f328fa0711dd9d39d01e611b619541 |
| `hilbert_norm.out` | 0d362606bc1c218bce9802821359c07d |
| `hilbert_norm.py` | 9502f93a27c686888b2d1e79a601b131 |
| `lambda_growth.out` | ef33866202e5ff86deec7d4dca5a77d2 |
| `lambda_growth.py` | 80f012289ecaa4d744c3e070e5c596c7 |
| `lp_lemmas.out` | 75accf771c1bf8a7482a23060137eb67 |
| `lp_lemmas.py` | ec883f54044adbbbb0bbfbde6a97866d |
| `optional_exponents.diff` | b3b2ec4c7c92e5ec850b4c5bede7b264 |
| `optional_lambda.diff` | 7662f18186fed6d159a7a389bc2436a8 |

## Appendix: exact replacements in `fixes.diff`

Every old text occurs exactly once in `main.tex`.

**M1.** Old:

```tex
an inequality that depends only on $|f|$ and monotonically on $|Tf|$ holds uniformly for all normalized operators
```

New:

```tex
an inequality that depends only on $|f|$, and monotonically and quasi-subadditively on $|Tf|$, holds uniformly for all normalized operators
```

**M2.** Old:

```tex
with a sparse family that depends on $f$ \cite{Lac17,HRT,Ler16}. For a cube $P$
```

New:

```tex
with a sparse family that depends on $f$ \cite{Lac17,HRT,Ler16}. (There $\omega$ is also subadditive. This is no restriction: $\sup_{s\ge t}\frac ts\,\omega(\min(s,\frac12))$ is a subadditive majorant of $\omega$ on $(0,\frac12]$ with a comparable Dini integral.) For a cube $P$
```

**M3.** Old:

```tex
are at most $C[w]_{A_2}$, and the first power is sharp for both \cite{Hyt12,Ler13a,Pet07}.
```

New:

```tex
are at most $C[w]_{A_2}$ \cite{Hyt12,Ler13a,Lac17,HRT}, and the first power is sharp for both \cite{Pet07}.
```

**M4.** Old:

```tex
For one operator Theorem~\ref{t:max} is false; see Section~\ref{ss:known}.
```

New:

```tex
For the Hilbert transform alone in place of $\cK_0$ Theorem~\ref{t:max} is false, even if $\sigma=w^{-1}$; see Theorem~\ref{t:H}(b).
```

**M5.** Old:

```tex
For a Banach function space $X$ with the Fatou property Rutsky \cite{Rut16} and Nieraeth \cite[Theorem~1.2]{Nie} proved that all Calder\'on--Zygmund operators are bounded on $X$ if and only if all sparse operators are uniformly bounded on $X$; if $X$ is order-continuous, then $\sup_\cS\|\cA_\cS\|_{X\to X}\le C\|T\|_{X\to X}^2$ for every non-degenerate linear operator $T$ \cite[Theorem~A]{Nie}.
```

New:

```tex
Let $X$ be a Banach function space with the Fatou property. Rutsky \cite{Rut16} proved that all Calder\'on--Zygmund operators are bounded on $X$ if and only if the maximal function is bounded on $X$ and on the associate space $X'$. Nieraeth \cite[Theorem~1.2]{Nie} added the uniform boundedness of all sparse operators on $X$ to these equivalent conditions. If $X$ is order-continuous, then $\sup_\cS\|\cA_\cS\|_{X\to X}\le C\|T\|_{X\to X}^2$ for every non-degenerate linear operator $T$ \cite[Theorem~A]{Nie}; for $X=L^2(w)$ and $T=H$ Theorem~\ref{t:H}(a) gives the exponent $\frac32$ in place of $2$.
```

**M6.** Old:

```tex
These measures are adapted to one operator. By Theorem~\ref{t:max} such an example is impossible for the class $\cK_0$.
```

New:

```tex
These measures are adapted to one operator. By Theorem~\ref{t:max} such an example with weights is impossible for the class $\cK_0$. A related result is due to Rutsky \cite{Rut16}: if $X\subset Y$ are Banach function spaces as above and the maximal function is bounded on $Y'$, then it is bounded from $X$ to $Y$ whenever all Riesz transforms are. For $Y=L^2(w)$ the condition on $Y'$ means that $w\in A_2$; Theorem~\ref{t:max} has no condition on the weights, but it needs the larger class $\cK_0$.
```

**M7.** Old:

```tex
see \cite[Remark~2.3]{Tsu14}
```

New:

```tex
see \cite[Remark~2.7]{Tsu14}
```

**M8.** Old:

```tex
For matrix weights a loss in the power of the characteristic is known: compare \cite{DP26} with \cite{NPTV,DPTV}. (The papers \cite{Cen26,DP26} are unrefereed preprints.)
```

New:

```tex
For homogeneous kernels $\Omega(x/|x|)|x|^{-n}$, $n\ge2$, where $\Omega$ has mean value $0$ and $\|\Omega\|_\infty=1$, Honz\'ik and Lerner \cite[Theorem~1]{HL26} proved that the norm on $L^2(w)$ is at most $C_nD^{1/2}[w]_{A_2}$, where $D$ is the Dini integral of the modulus of continuity of $\Omega$; the sparse bound gives $D$ in place of $D^{1/2}$. For matrix weights with the $A_2$ characteristic $Q$ sparse bounds give the order $Q^{3/2}$ \cite{NPTV}. For the Hilbert transform this order is attained by $2\times2$ weights \cite{DPTV}. But for martingale transforms with scalar coefficients and real $2\times2$ weights the norm is at most $CQ(1+\log Q)^{1/2}$ \cite{DP26}, so in this case a power of $Q$ is lost. (The papers \cite{Cen26,DP26,HL26} are unrefereed preprints.)
```

**M9.** Old:

```tex
For two weights and one operator the loss can be infinite \cite{RS}.
```

New:

```tex
For two weights the loss can be infinite for every single operator in $\cK_0$, by Theorem~\ref{t:two}; for the Hilbert transform and two measures see also \cite{RS}.
```

**M10.** Old:

```tex
For sparse bounds adapted to such inequalities see \cite{CLR}.
\end{enumerate}
```

New:

```tex
For sparse bounds adapted to such inequalities see \cite{CLR}.
\item[7.] \emph{Matrix weights.} All weights in this paper are scalar. For matrix weights a loss is known in one case (see Section~\ref{ss:known}); we do not know the largest loss for the classes of operators considered here.
\end{enumerate}
```

**M11a.** Old:

```tex
\emph{Muckenhoupt--Wheeden conjectures for sparse operators}, preprint (2016), arXiv:1609.03889.
```

New:

```tex
\emph{Muckenhoupt--Wheeden conjectures for sparse operators}, Arch.\ Math.\ (Basel) \textbf{109} (2017), no.~1, 49--58; arXiv:1609.03889.
```

**M11b.** Old:

```tex
\emph{The matrix $A_2$ conjecture fails, i.e.\ $3/2>1$}, Invent.
```

New:

```tex
\emph{The matrix $A_2$ conjecture fails}, Invent.
```

**M11c.** Old:

```tex
\bibitem{Hyt12}
```

New:

```tex
\bibitem{HL26} P.~Honz\'ik and A.~K. Lerner, \emph{The sharp power of the $A_2$ characteristic for rough homogeneous singular integrals}, unrefereed preprint (2026), arXiv:2612.32143.
\bibitem{Hyt12}
```
