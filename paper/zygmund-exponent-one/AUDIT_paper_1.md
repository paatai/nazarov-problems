Curated by Paata Ivanisvili

# N133: paper audit 1 of paper/zygmund-exponent-one

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 4 minor issues, 2 cosmetic ones.

main.tex, md5 677f24e87d07c48917a70844d8fa14c9 (version 1.1, 24 pages). Started 22:05 PT, finished 22:20 PT, 29 December 2026.

I derived the whole proof again, line by line, with all constants: Theorem 1.4 (Sections 4 to 7), the reduction (Section 3), Sections 8 to 10. The theorems are true as printed and the proofs are complete. The minor issues concern credits, one incomplete list and the sheet; no estimate changes. I had not worked on N133 before, and I did not open the report of the other auditor.

## 1. All statements

| Statement | Verdict |
|---|---|
| Theorem 1.1 (log¹⁷), β* = 1 | VALID |
| Proposition 1.2 (one spectrum, all measures) | VALID (also checked with an own program) |
| Theorem 1.3 (i), (ii), failure for s = 1 | VALID; the last part is a quoted theorem of a companion paper, quoted correctly |
| Theorem 1.4 (local theorem, log¹⁴), also in the form (7.16) with log⁴ | VALID |
| Theorem 1.5 (exponent 2/q) | VALID; the list of changes in its proof is incomplete (issue 2) |
| Range a > 18 in Havin's question | VALID |
| (2.1), (2.2), approximation of elements of E*_n | quoted; VALID as used |
| Theorem 3.2, Lemma 3.3, Proposition 3.4 | VALID |
| Lemmas 3.5, 3.6, 3.7, 3.8 | VALID |
| Lemmas 4.1, 4.2 | VALID (random tests: 400 and 3,000 cases, no violation) |
| Proposition 4.3 (linear Remez inequality) | VALID |
| Lemmas 5.1, 5.2, 5.3 | VALID |
| Lemmas 6.1, 6.2, 6.3, (6.2), (6.3) | VALID |
| Lemma 7.1 (one scale), Lemma 7.2 (jump), Section 7.4 | VALID |
| Proposition 8.1 (i), (ii) | VALID; credit for the example in (ii) is missing (issue 3) |
| Section 9: counterexample to uniform bounds for s > 1 | VALID |
| Section 11: at least log⁴ from Section 3; the other remarks | correct |
| Introduction, abstract | correct, except one sentence in Section 1.4 (issue 1) |

The four points that only the integrator had read (Theorem 1.5; Proposition 1.2; Proposition 8.1(ii); a > 18) are correct.

## 2. Issues

All replacement texts for the paper were inserted in a copy of main.tex and compiled together: no error, no undefined reference, no overfull box, 24 pages.

**Issue 1 (minor, credit; must be fixed). Section 1.4, "Inequalities of Remez type", line 161.** "For small removed sets two results without logarithms are known" is not correct. A third one is the nearest relative of Theorem 1.4 and answers a question of Nazarov himself: `paper/small-exceptional-sets` (final, problem N234), Theorem 1.1. Section 9.2 of that paper asks for the linear law in the middle of the interval; Theorem 1.4 answers this up to logarithms, and the paper should say so. Replace the sentence by

```latex
For small removed sets three results without a logarithm of $n$ are known. Two of them concern other systems.
```

and add this paragraph after "are also in \cite[Section~2]{Er}.":

```latex
\emph{Small removed sets and arbitrary real frequencies.} Nazarov asked whether the loss in \eqref{eq:TN}, for an interval $I$ of length $1$, is at most $e^{B(|I\setminus G|)n+o(n)}$ with a function $B(x)\to0$ as $x\to0$. This is true \cite[Theorem~1.1]{Iv5}: if $p\in\cE_n$, $I$ is a bounded interval, $H\subset I$ is measurable and $|H|\le\varrho|I|$, $0<\varrho\le\frac1{10}$, then
\[
\sup_I|p|\le\exp\Bigl\{\frac{C(\log\log\frac1\varrho)^2}{\log\frac1\varrho}\,n\Bigr\}\sup_{I\setminus H}|p| .
\]
This estimate holds up to the end points of $I$ and contains no logarithm of $n$. But for $\varrho\approx\frac1n$ the exponent is still almost of the order $n$, and in Section~\ref{s:red} it would give only the exponent $2$ of $\frac1{|E|}$. If $n$ is large and $\frac1n\le\varrho\le\log^{-15}(en)$, then Theorem~\ref{t:local} is better. Up to powers of $\log(en)$ in the exponent it also answers the question in \cite[Section~9.2]{Iv5} whether $|p(0)|\le Cn^Ce^{C|X|n}\sup_{[-1,1]\setminus X}|p|$ for all $p\in\cE_n$ and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$.
```

```latex
\bibitem[Iv5]{Iv5}
Curated by Paata Ivanisvili, \emph{Tur\'an's lemma with a small exceptional set}, preprint, 2026.
```

(Checked: for |X| ≤ 1/50 use W = [−1/5,1/5]; for |X| > 1/50 use (2.1). With ρ = log^{−15}(en) the exponents are Cn/log(en) and Cn(log log log n)²/log log n, up to constants.)

**Issue 2 (minor). Proof of Theorem 1.5, item "Iteration", line 1091.** The list of the places where n = R/ν was used misses two: the case of constant |f| in Section 3.1 (log(1/|E|) ≤ n) and the last line of the proof of Theorem 3.2 (4/|E| ≤ 4n). Both are harmless. Add at the end of the item:

```latex
In the last line of the proof of Theorem~\ref{t:red} and in the case of constant $|f|$ in Section~\ref{ss:prel} the inequality $\frac1{|E|}\le n$ is replaced by $\frac1{|E|}\le n^{q/2}$; so $\log\frac4{|E|}\le C_q\log(2en)\le C_q\Phi_F(2n)$.
```

**Issue 3 (minor, credit). Section 8.2, Proposition 8.1(ii).** The sums Σe(N^k y) and the passage to independent variables are already used for the same purpose in `paper/small-exceptional-sets`, Section 1.2, proof of (1.6). After "So \eqref{eq:local} is false without the logarithm." add:

```latex
The sums in the proof of (ii), and the passage to independent random variables, are used for the same purpose in \cite[Section~1.2, proof of (1.6)]{Iv5}, there for removed sets of measure $e^{-cn}$.
```

**Issue 4 (minor; sheet and Section 11.1).** The sheet (in the repository, md5 f064555e…) states the results with other powers: log²⁰ in Theorems 1, 2(a), 4, log¹⁷(en) in Theorem 3, and a > 21. Both versions are true, but nothing explains the difference. In the paper, item "Proof A", line 1101, first sentence:

```latex
\item \emph{Proof A} gives \eqref{eq:local} with $\log^{17}(en)$, and so \eqref{eq:main} with $\log^{20}$; these are the forms stated in \cite{N133}.
```

On the sheet, when the paper is final, replace the sentence "A paper with complete proofs … is in preparation." by

```latex
The paper \emph{The exponent in Nazarov's quantitative Zygmund theorem} (\texttt{paper/zygmund-exponent-one/main.pdf}) contains complete proofs of Theorems~1, 2(a), 3 and~4 with better powers of the logarithm: $17$ in place of $20$ in Theorems~1, 2(a) and~4, and $14$ in place of $17$ in Theorem~3. So $a>18$ is enough in item~(ii) of \emph{What remains open}. It also contains one set $\Lambda$ with $R(\Lambda)=1$ for which $\log C(E,\Lambda)\ge c/\mu(E)$ for finite unions of arcs $E$ of every measure in $(0,\frac12]$.
```

and in the line before Theorem 4 "so far read by one reader only" by "checked by two readers" (this audit is the second reading). I found no wrong statement on the sheet.

**Issue 5 (cosmetic). Reference [Er], line 1128,** is published. Replace by

```latex
T.~Erd\'elyi, \emph{Inequalities for exponential sums}, Sb. Math. \textbf{208} (2017), no.~3, 433--464, \href{https://doi.org/10.1070/SM8670}{doi:10.1070/SM8670}; numbering of \href{https://arxiv.org/abs/1602.02315}{arXiv:1602.02315}.
```

**Issue 6 (cosmetic). Section 11.2, item (5).** The project has partial answers to this question of Nazarov. Add:

```latex
Partial answers are in \cite{Iv6} and \cite{Iv7}; for example, there is such a bound for all $E$ with $|E|>\frac12$ \cite{Iv7}.
```

```latex
\bibitem[Iv6]{Iv6}
Curated by Paata Ivanisvili, \emph{On Nazarov's question about unions of two Zygmund spectra}, preprint, 2026.

\bibitem[Iv7]{Iv7}
Curated by Paata Ivanisvili, \emph{Zygmund's inequality for unions of spectra: large sets, and sums with few digits}, preprint, 2026.
```

## 3. Optional improvements

1. Section 8.1, Step 3: name the constant for |J_3| < m ≤ 1/2, for example c = min(1/(3πe²), |J_3| log 2).
2. After Theorem 1.5: the exponent 4/q without ε is in [N133].
3. Γ is the Gamma function in Lemma 5.3 and the growth of u in Section 7; one of them could get another letter.
4. Lemma 5.3: say that Σ_2 is bounded and measurable (Vitali's lemma is used for it).
5. Lemma 7.2: 𝒢_ν is not empty because K_{i,j}(D) ≥ N_* > 0 is an integer; this matters if N_* < 1.
6. Section 1.4: `small-exceptional-sets`, Section 1.2, quotes a remark of Nazarov from the preprint of [Na4], that he has "no idea how to get the good estimate for arbitrary exponential polynomials and sets E close to the whole interval I". Theorem 1.4 is a local answer. To be compared with the source before it is used.

## 4. The nine points of STATUS.md

1. Section 10, list of places: two are missing, both harmless (issue 2). I searched Section 3 for every use of n = R/ν and of 1/ν ≤ n.
2. Lemmas 3.6, 3.7: V is the span of eigenvectors for one set E', which is a symmetric function of the shifts; the selection rule is equivariant, so the exchangeability argument is right. Averaging: the sum over i costs the factor m+1, the choice of a_i another one.
3. Proposition 4.3: a cell between two lost cells at a distance 2 ≤ c'−c ≤ K would have both types. The loss is ≤ (7/K)|U_i| per step and K = 64T. The mean of the losses is taken over a set of measure ≥ κ|J|/4.
4. Lemma 5.2: C_3 comes only from α ≥ 1/2 and the geometric growth of m_i; c_* is chosen after it. Not circular.
5. Lemma 5.3: multiplicities enter only through N(ξ,t) and q; the N_0 different frequencies count in Σ_1. All constants are uniform for n ≥ 3.
6. Lemma 7.1: order c_8, c_7, C_8, n_0 is respected. Step 6: at most one cluster has more than half of the elements, all other frequencies are charged. Step 9: K_+ ≤ eK_− cancels K_+.
7. Lemma 7.2: cl(n⁵/r, λ) is left continuous in r, so the supremum is attained. N_* < 1 makes no trouble.
8. (7.15): every way of stopping, (i), (ii), (B), is covered by the summand of the last scale.
9. Credits: issues 1, 3, 6. The description of the other proofs in Section 11.1 agrees with the records (the author of Theorem LF had the statements and the lists of key lemmas, level 2).

## 5. What I did not check

- Sources that I could not open: see the paragraph "Sources" in the log. The quotation from Nazarov 1993 was compared only with the project's own record. Nazarov 1995 (exponent 4/q+ε, remark on 1/(2q−1)) was compared with the sheet and, for the first statement, with Sartori's Theorem 4.3.
- Proofs A, B, C of the local estimate, and the proofs in the companion papers.
- The parts of the sheet that repeat older results ((a) to (f) and their proofs), except for the statements quoted in the paper.
- The search for earlier results was not repeated in databases; I compared with the papers of this project and with the sources named above.

## Log

**Sections 1.2, 2, 3 (read line by line, all constants recomputed).** Correct.
- Theorem 1.1 from Theorems 1.4 and 3.2: 3+14 = 17; range 2^{-16}/n ≤ ρ ≤ 1/500, 3ρ ≤ 1/100. Theorem 1.3(i) from Theorem 1.1: 2t ≤ C(R/μ)log^17(2eR/μ), and μ ≥ t^{-2} or μ < t^{-2} ≤ t^{-1}. Range a > 18 for φ: ∫(log t)^{17−a}dt/t < ∞ exactly for a > 18.
- Lemma 3.3: matrix |E'|Id+T_0, number of eigenvalues ≤ 4R/|E'|. Proposition 3.4 ⇒ Theorem 3.2: c ≤ 2log(1+c) on (0,1]; the case ν_f(t_J) = 1.
- Lemma 3.6: P(z+t_k ∈ H) ≤ 2δ; 2Mδ ≤ 1/16 (uses ⌈n⌉ ≤ 2n); P(G) ≥ 7/8; at most 32n ≤ M/16 indices; 4Mδ ≤ 1/8; 7/8−1/16−1/8 = 11/16; |f(y)|² ≤ 2M+4E[...], so 20M is correct.
- Lemma 3.7: |E''| ≥ (15/32)ν; κ_1² ≤ Cn³; D_{m+1} ≤ (m+1)κ_1²ΣD_m; Cauchy–Binet and Andréief with the factor l! correct; (m+1)²κ_1² ≤ Cn⁵.
- Lemma 3.8: mean δ < 1/1000; at most M_0 steps; r+2M_0w+3w ≤ 2r; |5W_i| ≤ σ_1/2 needs Q ≥ 320; S ≥ ν/(80Q). End: κ_3² ≤ Cn⁷, B ≤ Cn⁴, |f| > 1 on H, the classes, g ≤ Cℓ²Φ_F(n)c in both cases.

**Section 4 (read line by line, all constants recomputed).** Correct.
- Lemma 4.1: dim V ≥ 3q; |T∖G| ≤ 1/2; 1/δ = 8·1264^{2(b−1)} ≤ e^{20b}; the relation holds with multiplicities, also if several ω give the same point; case {0}: (1/4)/(9/16) = 4/9.
- Lemma 4.2: weight ≤ (1/τ_0)(1+2/Y) ≤ 3/τ_0; (a) (4/9)·24q/d < 11q/d; (b) 24q|B∩W|/s, 1+48q|B∩W|/s, factor 48q/s.
- Proposition 4.3: v ≥ κ/24 by (2.1); 108 = 48·9/4, 112 = 48·7/3, 56 = 112/2; 1+56ζe^{20+960ζ} ≤ e^{21+1016ζ}; the cells of both types; loss ≤ (7/K)|U_i| ≤ 14κ|J|/(64T) per step; Î_c ⊂ [z±4R_i]; mean 64KvT/κ, 130048 = 1016·2·64; contradiction with v < κ/24. All intervals stay in [x_0±κ|J|] ⊂ J.

**Section 5 (read line by line, all constants recomputed).** Correct.
- Lemma 5.1: Σa_i ≤ ηΔ/2 uses 1+log n = ℓ; derivative bound (k!)^{1/α}. n ≥ 3 gives 1/2 < α < 1 and 1/α < 2.
- Lemma 5.2: n_i ≤ m_i/10; number of terms of the divided difference ≤ 2^{m+l−1}; k ≤ 13.7 m_{i'}; k/k_i ≤ 28·2^{i'−i}; C_3 depends only on α ≥ 1/2, so c_* can be chosen after it; 6^{1/10} < e; Σe^{−2m_i} ≤ 0.49.
- Lemma 5.3: Σ_2 is measurable and bounded; the factor 7 (3-fold enlargement of a finite disjoint family, then a compact set); ΣN_i ≤ q; γ^{−1/α} ≤ Cℓ also for n = 3; the energy integral and the exponent 2g are correct.

**Section 6 (read line by line, all constants recomputed).** Correct.
- Lemma 6.1: kernel, L¹ norm, tail ∫_1^∞(5s)^n s^{−N−1}ds with 4+as ≤ 5s. Lemma 6.2: complex shifts |ζ| ≤ 1/ω, Cauchy estimates; 2ω ≤ nσ needs only n ≥ 2.
- (6.2): 316·5/4.95 < e^{5.8} < e^7. (6.3): ∫(1+|t|)^n|k| ≤ 2^nCℓ+1. Lemma 6.3: Σr_i < 1/24; |Z| ≤ 1580e^{−10ℓ}; 1/4+1/4+1/20 < 1.

**Section 7.1, 7.2 (Lemma 7.1; read line by line, all constants recomputed).** Correct.
- (7.1): (1+θ)^{8ℓ} ≤ e^{0.4} < 3/2, 2^{8ℓ−1} > 7n for all n. Levels: σ_{−1} ≥ n^{12}/2 at interior scales.
- Step 1: K_{0,M+1} ≥ 1 because τ_0 ≥ ℓ⁴/4 ≥ log n; e^{M+1} > n; K_− < N_* because j+1 ≥ 1; 4(M+2) ≤ 10ℓ. Step 2: S' ∉ Rel_{l+1}. Step 3: a'ω = n⁴, hω = n^{−2}, #Ω ≤ Cn² ≤ n³, 1 ≤ g ≤ 17D, dist ≥ 2η·2h = h/2.
- Step 4: 3·120·2 = 720. Step 5: ½n⁷ ≥ n⁴; [y±h/2] meets three cells, all typical because V contains the neighbours. Step 6: at most one β; β disjoint from the other clusters; n⁷aσ_{−1} = n⁴, 2a ≤ n²a/2, (2n^{−2})^m ≤ e^{−1.75(D+Γ)} for n ≥ 16.
- Step 7: r_3−r_2−h ≥ w/4, κ ≥ c/ℓ², h ≤ w/64, T ≤ Cℓ², so ℓ²·ℓ⁴·ℓ² = ℓ⁸. Steps 8, 9: correct; Cℓ⁹ρK_+m ≤ Cc_7D with C independent of c_7. Order c_8, c_7, C_8, n_0: not circular.

**Section 7.3, 7.4 (Lemma 7.2 and the end of the proof of Theorem 1.4).** Correct.
- Lemma 7.2: r_* ≤ n^{−15}a because j ≥ 1; rσ = n⁵; (T2) for G_r; 4C_5²ℓ² ≤ e^{4ℓ}; K ≥ N_* > 0 gives K ≥ 1 also if N_* < 1; 20·2^ν+4 ≤ 24·2^ν; the supremum of the set R is attained (left continuity of the clusters); a' is interior also for a = a_1.
- End: D = min(2D_k, u(a_k)) is not in 𝒟(a_k) in case (iii); Σ2^{ν_k} ≤ 6nℓ²/N_*; k_0−1 ≤ Σ2^{ν_k}; 15(M+3)−3 ≥ 10(M+2); ΣCh ≤ n+(M+3)n log_2 n; telescoping of Γ; ℓ⁴·nρℓ^{10} is the main term. (7.18) holds with n ≥ n_0, and e^{7n} for n < n_0.
- So Theorem 1.4, and with Section 3 Theorem 1.1, are proved as printed.

**Sections 8, 9, 10 (the four points seen by one reader only; everything derived again).** Correct, one list is incomplete (minor issue).
- Proposition 1.2: S_p, |J_p| = (p−1)/(2πe²p²), (8.1): 1/(p|J_p|) ≥ 2πe². Blocks: r ∈ [b_i,D_i) or (D_i,3D_i); λ' is the residue modulo b_i. Bertrand step correct; for |J_3| < m ≤ 1/2 the constant c ≤ |J_3| log 2 is needed. Own program (`/tmp/n133/sharp.py`, exact integers): 11 blocks, 195 elements, 18,915 positive differences, no repetition; the bound for |f_p| on J_p holds with a large margin for p ≤ 13.
- Proposition 8.1(i): cosh 2τ = (1+ρ²)/(1−ρ²), 2d ≥ n−2 ≥ n/3. (ii): P(|Z| ≥ s) ≤ 4e^{−s²/(4n)} = 4/(5n); weak convergence and the closed set used in the right direction; ratio n/s = ½(n/log 5n)^{1/2}.
- Section 9: correct; φ(e^t) nondecreasing for log t ≥ a; convergence exactly for a > 18.
- Theorem 1.5: (10.1), 4·4^{2/q} ≤ 16 for q ≥ 2, terminal case, 1/ν ≤ n^{q/2}, n(|E|/2) ≤ 2n(|E|). All places of Section 3 where n = R/ν enters were searched by me: two harmless ones are missing in the list.

**Sources.** Opened by me: Friedland arXiv:2606.24823, Erdélyi arXiv:1602.02315 (Theorem 14.5: correct quotation), Sartori arXiv:2101.06985 (Theorem 4.3: integers p > 2, exponent 4/p+ε: correct), Deshpande et al. ("volume sampling": correct), and the companion papers in the repository. NOT opened: Nazarov 1993 and 1995 (the archive answered "too many requests", the university page has a bot protection, which I did not try to pass; Math-Net.Ru did not answer), Nazarov 1992 and 2000, Borwein–Erdélyi 2000, Kovrizhkin, Zygmund, Erdős–Turán, Hörmander. For Nazarov 1993 I compared with the project's record `catalog/papers/P005.md`: quotation of §3.4, Theorems 1.5 (316), 2.2 (transform with e^{−2πiλx}), 3.6, Corollary 3.7, §4.3 agree.
