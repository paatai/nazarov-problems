# Revisions — paper/density-zero-spectrum

## Revision 1
Written on 2026-12-08 against `AUDIT_paper_1.md` (PASS WITH FIXES: S1–S5, M1, C1; optional P1–P7) and `AUDIT_paper_2.md`
(PASS WITH FIXES: S1–S3, C1, P1; optional O1–O4). Both audits were made on revision 0: `main.tex` md5
d0f6e5b7af80fca38d7d7f438a80eac6, `main.pdf` md5 6989ddada2e666aec013191ccefb97c8, 14 pp. Revision 1: `main.tex` md5
12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1, 15 pp.

Every required fix of both audits is applied with the auditors' replacement text. The scope fixes of the two audits (audit 1
S1–S5: Nazarov's partition condition (3.4); audit 2 S1–S3: lattice skeletons and the periodization argument) are merged into one
scope statement, which appears in the abstract, §1.3 after Corollary 1.1, §1.4, after Corollary 5.3, and the first item of §8:

> Theorem 1 is new in its generality (besides the separation of Λ ∪ (Λ + Λ) it needs no growth or arithmetic hypotheses). The
> periodization argument also excludes fast-growing Riesz skeletons and skeletons in a lattice pℤ with p > 2W, among them the
> 4Wℤ skeletons that carry singular measures in Corollaries 1.1 and 5.3 (Corollary 3.4(a), for every function). Nazarov's
> theorem excludes every example on sets satisfying (3.4), for instance skeletons whose differences are more than 4W apart.
> So Theorem 1 gives information not available from (3.4) or periodization only for separated sets whose periodizations
> Λ + [−W, W] + cℤ all have full measure and which violate (3.4). Riesz skeletons satisfying (S1) violate (3.4) (Remark 3.7(2)),
> and no Riesz skeleton with full periodizations is known (Problem 2). Theorem 2 is not affected.

No theorem statement or proof changed. The numbering of all statements and equations is unchanged (no numbered item or equation
was added or removed). The page count grew from 14 to 15 because of the longer §1.2(5), §1.4 and Remark 3.7(2).

### Required fixes
| # | Audit, item | Location | New text (in brief) |
|---|---|---|---|
| 1 | Audit 2 S1, merged with audit 1 S1/S3 | Abstract, after "…a set of finite measure and a set of uniform density zero." | Audit 2's sentence ("Since the periodization argument also excludes Riesz skeletons of fast growth and skeletons contained in a lattice pℤ with p > 2W (among them the skeletons for which we construct singular measures), … our first result … gives new information only for skeletons Λ such that Λ + [−W, W] + cℤ has full measure for every c > 0"), with three merges so that it states the same scope as §1.4: the clause "and a theorem of Nazarov excludes every spectrum contained in a set that satisfies his partition condition," after the parenthesis; "which needs no growth or arithmetic hypotheses beyond the separation condition," after "our first result"; "and Λ + [−W, W] violates the partition condition" at the end of the scope clause. Audit 2's final clause "and we do not know whether any Riesz skeleton satisfying our growth conditions has this property" became the sentence "Riesz skeletons satisfying our growth conditions violate it, but we do not know whether any of them has the first property." |
| 2 | Audit 1 C1 | §1.1, paragraph after the quote | Verbatim: "an earlier sentence of the same remark says that \|Q ∩ (−R, R)\| cannot be bounded" (was "the sentence preceding the quoted one says …"). Checked against `data/src/P113/main.tex`, lines 213–222: the sentence immediately before the quote is "However the proof above shows that it may increase arbitrarily slowly." |
| 3 | Audit 1 S1 | §1.2, item (5) | Block S1 verbatim: Nazarov's theorem stated under his partition condition (3.4) (Σ = ⊔Σ_j, sup_j\|Σ_j\| < ∞, H(Σ) < ∞), with C depending on \|E\| and the two bounds; the dyadic condition as Nazarov's sufficient condition (every such Σ has D* = 0); (3.4) with H(Σ) ≤ 2W for Λ + [−W, W] when the differences of distinct elements of Λ are more than 4W apart; "No example has its spectrum in a set satisfying (3.4)." The Hadamard example is kept. |
| 4 | Audit 2 S2(b) | §1.3, after Corollary 1.1 | Verbatim: "This is Corollary 5.3 below. The skeletons in its last statement lie in the lattice 4Wℤ, so for them Corollary 3.4(a) shows that no nonzero function vanishing off a set of finite measure has its spectrum in Λ + [−W, W]." Followed by the pointer "Section 1.4 explains for which skeletons Theorem 1 gives information that is not available from such known exclusions." (scope statement at Corollary 1.1). |
| 5 | Audit 1 S3, merged with audit 2 S2 | §1.4 (Scope), "new content" sentence | Block S3 verbatim ("Nazarov's theorem (Section 1.2(5)) excludes all examples on skeletons satisfying his partition condition (3.4), for instance when the differences of distinct elements of Λ are more than 4W apart from each other; Riesz skeletons satisfying (S1) violate (3.4) (Remark 3.7(2)). The new content of Theorem 1 therefore concerns skeletons for which Λ + [−W, W] + cℤ has full measure for every c > 0 and Λ + [−W, W] violates (3.4).") The preceding periodization sentence now begins with lattice skeletons (audit 2 S2): "Skeletons contained in a lattice pℤ with p > 2W violate this (Corollary 3.4(a)), among them the skeletons constructed for Corollary 5.3(iii), which carry singular measures; so do Riesz skeletons that grow fast enough and skeletons of bounded degree with fast growth (Corollary 3.6)." After S3: "Theorem 1 is new in its generality, since besides the separation of Λ ∪ (Λ + Λ) it needs no growth or arithmetic hypotheses on Λ, but beyond these known exclusions it gives information only for such skeletons, and no such Riesz skeleton is known:" joined to the unchanged sentence "we do not prove that such Riesz skeletons satisfying (S1) and (S2) exist, although we expect that they do; see Problem 2." Last sentence added: "Theorem 2 is not affected by these exclusions, which concern functions vanishing off sets of finite measure, while Theorem 2 concerns all of H_{Λ,W}." |
| 6 | Consistency with fixes 1 and 5 | §1.5, first sentence | Appended: "; for Theorem 1 this refers to the statement in its generality, and Section 1.4 describes the skeletons for which it adds information to known exclusions." |
| 7 | Audit 1 S2 | Remark 3.7(2), end | Block S2 verbatim (failure of (3.4) for every Riesz skeleton satisfying (S1) and for Λ^{[d]}, d ≥ 2: the double-counting bound Σ_{J>i}(4W² − Σ_ν\|Σ_ν ∩ L_{J,0}\|\|Σ_ν ∩ L_{J,i}\|) ≤ 4W·H, then Σ_{J>m}(4W²m − 2WM) ≤ 4Wm·H and H = ∞ for m > M/(2W)), with one change of notation: the auditor's interval C_J = k_J + [−W, W] is called L_{J,0}, because C_J = ∏_{j<J}(2A_j + 1) throughout the paper, including item (4) of the same remark. The argument was rechecked. |
| 8 | Audit 2 S2(a) | Proof of Corollary 5.3, end | Verbatim: "The skeletons constructed for (iii) lie in 4Wℤ; by Corollary 3.4(a) with c = 4W and b = W, no nonzero function vanishing off a set of finite measure has its spectrum in Λ + [−W, W], so for these skeletons property (ii) also follows from the periodization argument." |
| 9 | Scope statement at Corollary 5.3 | New paragraph after the proof of Corollary 5.3 | "For a Riesz skeleton satisfying (S1) and (S2), Nazarov's theorem does not apply, since (3.4) fails (Remark 3.7(2)), but property (ii) follows from the periodization argument unless Λ + [−W, W] + cℤ has full measure for every c > 0; no such Riesz skeleton is known (Section 1.4 and Problem 2)." |
| 10 | Audit 1 M1 | Remark 5.9, second sentence | Block M1 verbatim: "if B_ρ denotes the closed ball of radius ρ in the chosen norm, the sets μ + B_{2W}, μ ∈ Λ + Λ, are pairwise disjoint when Λ + Λ is 4W-separated in this norm, and the Lipschitz bound of Lemma 2.2 holds along every line, with a constant depending on n, W and the norm" (was "the sets μ + [−2W, 2W]ⁿ"; cubes are wrong for a general norm). |
| 11 | Audit 2 C1 | Proposition 7.1, lead-in | "every sufficiently large integer N = N(n)" (was "every sufficiently large N = N(n)"). |
| 12 | Audit 2 P1 | Remark after Proposition 7.5, first two sentences | Verbatim: "Besides the measure of S, the function F enters Proposition 7.5 only through the constant C in the hypothesis M_J ≤ Cσ_J⁴, which appears in (7.6). For product-like amplitudes this hypothesis holds only with a constant C that grows exponentially with the number of levels: if …" (was "The structure of the skeleton enters … This hypothesis fails for product-like amplitudes"). The computation M_J/σ_J⁴ = (35/18)^{\|L\|} and the truncated Riesz products are unchanged. |
| 13 | Audit 1 S4, plus the scope statement | §8, first item | Block S4 verbatim ("If Λ + [−W, W] satisfies Nazarov's partition condition (3.4) (Section 1.2(5)), there are no examples, by [Na, §3.5]. This covers sets of bounded measure in the dyadic intervals I_k (…) and skeletons whose differences of distinct elements are more than 4W apart from each other, but not Riesz skeletons satisfying (S1) (Remark 3.7(2)).") followed by "By this item and the next one, Theorem 1 gives information not available from these known exclusions only for skeletons such that Λ + [−W, W] + cℤ has full measure for every c > 0 and Λ + [−W, W] violates (3.4); no such Riesz skeleton is known (Problem 2)." |
| 14 | Audit 1 S5 = Audit 2 S3 | §8, Problem 2 and the paragraph after it | Identical statements in both audits: "Is there a Riesz skeleton Λ satisfying (S1) and (S2) such that Λ + [−W, W] + cℤ has full measure for every c > 0?" The paragraph after it is block S5 verbatim ("…while neither the periodization argument of Section 3 nor Nazarov's theorem [Na, §3.5] gives information (Remark 3.7(2)). We expect a positive answer, … but we have not proved this."). The general question for arbitrary Λ is dropped: both audits sketch a positive answer by random constructions (audit 1 §3.5(d), audit 2 §10), and those sets satisfy (3.4), so Nazarov's theorem already excludes every example on them. Audit 1 notes this for its construction. For audit 2's construction it follows from the forbidden sets (O − λ_i) ± 4W and O/2 ± 2W, which, with the 4W-separation of Λ, keep the differences of distinct elements more than 4W apart. The paper makes no claim about the general question. |

### Optional suggestions taken (wording or bibliographic data only; no statement, proof or scope changed)
| Audit, item | Location | New text (in brief) |
|---|---|---|
| Audit 1 P1 | §1.3, after Corollary 1.1 | "Under stronger separation hypotheses, Theorem 1 extends to functions with finitely many values (Corollaries 5.5 and 5.6)." |
| Audit 1 P4 | §1.1, second paragraph | "(we then say that Q has *density zero*)" after "\|Q ∩ (−R, R)\| = o(R) as R → ∞"; the term is used in §1.2(3), (4). |
| Audit 1 P5 = Audit 2 O4 | Proof of Lemma 2.1 | "is covered, up to one point, by an interval of radius R_1 and an interval of radius R_2". |
| Audit 1 P6 | §1.2, item (3) | "In [NO], in the normalization used there (in which cos k_nt has frequencies ±k_n), the spectrum of 1_S is contained in …". Checked against `data/src/P113/main.tex`, lines 157–172: spec G_n ⊂ (k_n + 2Q_{n−1}) ∪ (−k_n + 2Q_{n−1}) for G_n = F_{n−1}(1 − F_{n−1}) cos k_nt. |
| Audit 1 P7 ([HJ], [Ka]); Audit 2 O1 ([Ka], same text) | Bibliography, [HJ] and [Ka] | [HJ]: "vol. 28," after "Grenzgebiete (3),"; [Ka]: Russian original "no. 3, 397–411 (Russian)". Both confirmed in zbMATH on 2026-12-08 (Ergebnisse 3. Folge 28; "translation from Mat. Sb., Nov. Ser. 117(159), 397-411 (1982)"). |
| Audit 2 O2 | Bibliography, [Ki] | "Zap. Nauchn. Sem. POMI 467 (2018), 108–115 (Russian); English transl., J. Math. Sci. (N.Y.) 243 (2019), no. 6, 895–899", in the format of [Ka] and [Na]. Confirmed in zbMATH on 2026-12-08 ("translation from Zap. Nauchn. Semin. POMI 467, 108-115 (2018)"). |

### Optional suggestions not taken
- Audit 1 P2 (the sentence after Proposition 7.5): superseded by the required audit 2 P1, which rewrites the same sentence.
- Audit 1 P3 ([Ki, KP] with "arbitrary prescribed disjoint intervals"): it strengthens the description of a cited result.
- Audit 2 O3 (delete the normalization clause in the lead-in of Proposition 7.1): the clause is correct as it stands, and the
  audit calls it harmless.
- Audit 1 §3.5(e) (interleaved skeletons violating (3.4) with full periodizations) and audit 2's alternative to S3 (prove the
  general case of Problem 2): these add results.

### Build
Three pdflatex passes (stable after the third): no errors, no warnings, no undefined references or citations, no overfull or
underfull boxes; 15 pages. PDF Title is the paper title, PDF Author "Curated by Paata Ivanisvili", Creator and Producer empty
(`pdfinfo`). Auxiliary files removed. The author line and the acknowledgment line are unchanged. The only occurrence of a company
or product name in the directory outside the auditors' files is the acknowledgment line of `main.tex`.

## Version 2, revision 1 (2026-12-09 01:41 PT, coordinator)
Applied with the auditors' exact texts (`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`):
- Audit 1 R1: Proposition 8.8, ρ_j taking values in [a, a+κ] with a density bounded by D.
- Audit 1 R2: Remark 8.9, what the proof uses (ρ_j ∈ [a, a+κ]; non-concentration for (H); densities for linear independence).
- Audit 1 R3 = audit 2 R2: §1.3, ", when k_1 > 4W".
- Audit 1 R4 = audit 2 R1: after Proposition 8.13, the a.e. limit only when bounded in L² (audit 1's wording).
- Audit 1 R5: §1.5, Bugeaud's Cor. 2.6, due to Pisot, Vijayaraghavan and Rédei for λ = 1.
- Audit 2 R3: abstract and §1.3, F_0 nonzero.
- Audit 2 R4: abstract and §9, the spectra of the fibres lie in the sets K(α) (Proposition 8.12 is about K(α)).
No other change. Clean build, 22 pp.

## Version 2, revision 2 (2026-12-09 01:46 PT, coordinator)
Auditor 2 confirmed revision 1; auditor 1 failed it on one phrase (§1.3, l. 139: the merged wording dropped the band-limitation of F_0). Applied verbatim:
- "If $F_0\ne0$ and the real functions" → "If $F_0$ is nonzero and band-limited, the real functions".
No other change. Clean build, 22 pp.

## Version 2.1 (01:02 PT, 22 December 2026): one item added to the known results (regular spectra); the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N161.

1. Section 1.2 (Known results), new last item of the list. Old: "For instance, no example has its spectrum in $\{0,\pm k_1,\pm k_2,\dots\}+[-W,W]$ when $\inf_j k_{j+1}/k_j>1$.
\end{enumerate}" New: "For instance, no example has its spectrum in $\{0,\pm k_1,\pm k_2,\dots\}+[-W,W]$ when $\inf_j k_{j+1}/k_j>1$.
\item \emph{Regular spectra.} Let $\varphi$ be a continuous increasing function on $[0,\infty)$ with $\varphi(0)=0$ and $\sum_n\varphi(n)/n^2<\infty$, and let $Q\subset\R$ be such that for all $N>1$, $t\in\R$ and $1\le\ell\le N$ the set $Q\cap[t-N,t+N]$ is covered by $\varphi(N/\ell)$ intervals of length $\ell$. Jaye and Mitkovski \cite[Theorem~1.6]{JM}, extending a theorem of Bourgain and Dyatlov \cite{BD}, proved that $\|f\|_2\le C\|f\|_{L^2(E_\sigma)}$ for every $f\in L^2(\R)$ with $\spec f\subset Q$, if $E_\sigma$ is the $\sigma$-neighbourhood, $\sigma>0$, of a set $E$ whose measure in every interval of length $1$ is at least $\gamma>0$; here $C$ depends on $\varphi$, $\sigma$ and $\gamma$. Hence, after a dilation, a nonzero $F\in L^2(\R)$ with $\spec F\subset Q$ cannot vanish on intervals of a fixed length at bounded distances from each other.
\end{enumerate}"
2. Bibliography, new entry [BD]. Old: "\bibitem[Be]{Be}" New: "\bibitem[BD]{BD}
J. Bourgain and S. Dyatlov, \emph{Spectral gaps without the pressure condition}, Ann. of Math. (2) \textbf{187} (2018), no.~3, 825--867. \doi{10.4007/annals.2018.187.3.5}

\bibitem[Be]{Be}"
3. Bibliography, new entry [JM]. Old: "\bibitem[Ka]{Ka}" New: "\bibitem[JM]{JM}
B. Jaye and M. Mitkovski, \emph{Quantitative uniqueness properties for $L^2$ functions with fast decaying, or sparsely supported, Fourier transform}, Int. Math. Res. Not. IMRN \textbf{2022}, no.~16, 12148--12179. \doi{10.1093/imrn/rnab075}. (Theorem number of arXiv:1808.02149v4.)

\bibitem[Ka]{Ka}"
4. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
5. Version line "Version 2.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 9fc41f27f3705028423f866943501732, `main.pdf` 12bf664004504738c28e53d3ccb5a7a2. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.2 (09:03 PT, 22 December 2026): dated note, the question is answered; the paper stays FINAL

Reason: the question of Nazarov and Olevskii has a positive answer, see `paper/uniform-density-zero-spectrum` (final since 22 December 2026, both paper audits passed). For indicator functions the question remains open. The sentences of version 2.1 that called the question open are replaced. This version contains the proposal of 06:48 PT in a shorter form and, in addition, the places in the abstract, in Section 1.4 and in Section 9.

No theorem, proof, problem or number changed (the numbers of all 69 labels were compared). Every old text occurred exactly once.

1. Date line.
   Old: `\date{Version 2.1, 22 December 2026}`
   New: `\date{Version 2.2, 22 December 2026}`
2. Abstract, third sentence.
   Old: `We do not answer this question. We study spectra`
   New: `We do not answer this question here. (Note added on 22 December 2026: the answer is positive; see the companion paper \emph{A function with support of finite measure and spectrum of uniform density zero}.) We study spectra`
3. Abstract, last sentence.
   Old: `The question remains open; our results are partial.`
   New: `Our results on the question are partial. For indicator functions it remains open.`
4. Section 1.1, after Question 1.
   Old: `We do not answer Question~\ref{q:NO}. This paper proves two new restrictions`
   New: `We do not answer Question~\ref{q:NO} here. (Note added on 22 December 2026: the answer is positive. For every set $S$ of finite measure and every $\delta>0$ there is a function that is equal to $\one_S$ off a set of measure at most $\delta$ and has a spectrum of uniform density zero \cite{UD}. For indicator functions the question remains open. The theorems and problems of this paper are not affected; \cite{UD} contains a shorter proof of Theorem~\ref{thm:B}.) This paper proves two new restrictions`
5. Section 1.4, first sentence.
   Old: `Question~\ref{q:NO} remains open, and our results are partial. Theorem~\ref{thm:B} shows`
   New: `Our results on Question~\ref{q:NO} are partial. (Note added on 22 December 2026: the question is answered in \cite{UD}; for indicator functions it remains open.) Theorem~\ref{thm:B} shows`
6. Section 9, first sentence.
   Old: `Question~\ref{q:NO} remains open, and the results of this paper are partial. For spectra`
   New: `The results of this paper on Question~\ref{q:NO} are partial. (Note added on 22 December 2026: the answer is positive \cite{UD}, but this does not settle the problems below.) For spectra`
7. Section 9, after Problem 1.
   Old: `A positive answer for one such skeleton answers Question~\ref{q:NO} positively, by Lemma~\ref{lem:S}(b).`
   New: `A positive answer for one such skeleton gives another example, by Lemma~\ref{lem:S}(b).`
8. Bibliography, new item before [Zy].
   Old: `\bibitem[Zy]{Zy}`
   New: `\bibitem[UD]{UD} Curated by Paata Ivanisvili, \emph{A function with support of finite measure and spectrum of uniform density zero}, companion preprint, 2026.  \bibitem[Zy]{Zy}`

md5: `main.tex` 20b905e00238bcbee22d275cbf3a9b2c, `main.pdf` 5ae38a0b211192316b9862fa4f651015. 22 pages. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
