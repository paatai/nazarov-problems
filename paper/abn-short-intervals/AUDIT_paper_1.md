Curated by Paata Ivanisvili

# N131, paper `paper/abn-short-intervals` (version 1.0): paper audit 1

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 6 (M1–M6). Cosmetic: 5 (C1–C5). Two changes on the sheet (S1, S2). All theorems and all proofs are correct; the fixes concern one degenerate case of a lemma, one definition, and sentences in the abstract and the introduction. M3 (what Nazarov conjectured) should not be left out.
Read: `main.tex`, md5 7e258a00d847257efed752cfeba6f0ad (587 lines, 13 pages), commit 5e85821a6; `code/pw_test.py`, md5 eb78445c139118807abe9a6d26d58dc5. Started: Wednesday 30 December 2026, 01:47 PT. Finished: 02:06 PT. I have not opened the report of the other auditor.

## 1. Statements
| Statement | What I did | Result |
|---|---|---|
| Theorem 1.1 (`t:short`) | constants recomputed: exponent sum ≤ π+8.70ε′ ≤ π+10ε′; case of overlapping intervals; \|E\| = 0 | VALID (say that Σ is measurable) |
| Theorem 1.2 (`t:remove`) | every constant of (3.1) recomputed; Steps 1–5 derived again; ρ = exp(−C′q²/(εθ)) confirmed | VALID |
| Theorem 1.3 (`t:shape`) (a), (b), (c) | derived again, with Prop. 6.3 | VALID |
| Theorem 1.4 (`t:weight`) | Lemmas 4.1, 4.2 derived again; layer cake formula | VALID |
| definition of u_E before Theorem 1.5 | false for E = (0,1)∪(1,2) | VALID WITH FIX (M2) |
| Theorem 1.5 (`t:point`) (a), (b) | derived again; C depends on Σ only through \|Σ\|: yes | VALID |
| Corollary 1.7 (`c:pw`) | derived again | VALID |
| Lemma 2.1 (`l:delta`) | (a) fails for \|E\| = \|Σ\| = 0: C(E,Σ) = ½, δ = 1; (b)–(d) derived | VALID WITH FIX (M1) |
| (2.1), (2.2), (2.3) | (2.3) derived from the quoted sup-norm lemma; (2.1), (2.2): see Section 4 | VALID |
| Lemma 2.2 (`l:red`) | remainder c^{2n}/(n!)², Plancherel, L, λ, number of intervals recomputed | VALID |
| Corollary 3.1 (`c:dual`) | from Lemma 2.1(c) | VALID |
| remark in italics after the proof of Theorem 1.1 | derived; Lemma 2.2 with m+q intervals, then Theorem 1.2 | VALID |
| Lemma 4.1, Lemma 4.2, Remark 4.3 | derived again; residues also for k = j, k ≠ j, k = 0 | VALID |
| (5.1), (5.2), Lemma 5.1 (a), (b), Corollary 5.2 | derived again | VALID |
| Lemma 6.1 (`l:local`), Lemma 6.2 (`l:cont`) | all constants recomputed | VALID |
| Proposition 6.3 (`p:compact`) | order h → s → ρ_2 → σ → ρ_1 → k checked; factors 1+2+4+4 = 11 | VALID |

## 2. Issues (necessary changes: old text, new text)
**M1 (minor). Lemma 2.1(a), line 157.** False if \|E\| = \|Σ\| = 0: then the right side of (1.1) is 2‖f‖², so C(E,Σ) = ½, but δ(E,Σ) = 1, and 1 < 1/C = 2. The formula C = 1/(1−r) in the proof needs P_E ≠ 0 or P_Σ ≠ 0.
Old: `\item[(a)] $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.`
New: `\item[(a)] If $\abs E+\abs\Sigma>0$, then $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.`

And in the proof, line 165. Old: `For orthogonal projections $P,Q\ne0$ one has` New: `For orthogonal projections $P,Q$ that are not both $0$ one has`

**M2 (minor). Definition of u_E, line 106.** The sentence "There is exactly one positive harmonic function u_E in D_E that tends to 0 at all points of ℝ∖E° …" is false for E = (0,1)∪(1,2): the point 1 belongs to ℝ∖E°, it is an isolated boundary point, hence removable, and a positive harmonic function cannot tend to 0 there. Section 5 has the convention, the statement does not.
Old: `For a finite union $E$ of intervals let $E^\circ$ be its interior and $D_E=\C\setminus(\R\setminus E^\circ)$.`
New: `For a finite union $E$ of intervals let $E^\circ$ be its interior and $D_E=\C\setminus(\R\setminus E^\circ)$; here two components of $E$ with a common end point are united first, which changes $E$ only by a finite set.`

**M3 (minor, but necessary). Section 1.1, line 52: what the source says.** "he asked for the best exponent" is not what \cite{N93} says. The source names a value: "the conjectured inequality C ≤ A_δ e^{(π/2+δ)μ(E)μ(Σ)}" (quoted verbatim on the sheet and in \cite{Iv}). This value is refuted by two intervals. The reader must learn this here.
Old: `and he asked for the best exponent. Let $\kappa^*$`
New: `and he remarked that his method gives an exponent $w<10.6$, ``which is nevertheless very far from the conjectured inequality'' $C(E,\Sigma)\le A_\delta e^{(\frac\pi2+\delta)\abs E\abs\Sigma}$ with arbitrarily small $\delta>0$ \cite[\S2.2]{N93}; the passage is quoted in full in \cite{Iv}. This conjecture fails already for two intervals, which have the exponent $\pi$. So the question is whether $\pi$ is the best exponent. Let $\kappa^*$`

**M4 (minor). Abstract, line 40: "short" depends on ε.** The abstract speaks of a bound "for every ε>0" and says that such a bound is proved if Σ consists of one interval (or two equal ones) "and of boundedly many short intervals". In Theorem 1.1 the admissible length ρ(q,ε)b depends on ε; for one fixed Σ the theorem gives the exponent π+ε only for ε ≥ ε_0(Σ). The abstract claims more than the theorem.
Old: `and of boundedly many short intervals at arbitrary positions. The main step`
New: `and of boundedly many short intervals at arbitrary positions; how short they must be depends on their number and on $\eps$. The main step`

The same in Section 1.1, line 52. Old: `We enlarge the class of sets for which the exponent is $\pi$,` New: `We enlarge the class of sets for which the exponent $\pi+\eps$ is known,`

**M5 (minor). Section 1.5, line 140.** "it enlarges E only by a set of measure O(qnh)" is false for general E (it is true, with a factor M, for a union of M intervals); this is why Theorem 1.2 has the hypothesis \|E^♯\| ≤ 2\|E\|.
Old: `it enlarges $E$ only by a set of measure $O(qnh)$,`
New: `it replaces $E$ only by $E+[-qnh,0]$,`

**M6 (minor, credit). Sections 1.4 and 4.** (i) \cite{Roc} is cited without a place; what is used is his Theorem 1 with its proof (the products F^k v_i, v_i an orthonormal basis of (FH²)^⊥, form an orthonormal basis of H²). (ii) The formula (4.2) for the adjoint is in the disc \cite[Theorem~4.4]{CMS} (Γ_b^* = Lπ(J_0)^{-1}, L the transfer operator); this should be said, since the adjoint is the main tool of Theorem 1.4.
Old (line 137): `(Rochberg \cite{Roc}, Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}.`
New: `(Rochberg \cite[Theorem~1 and its proof]{Roc}, Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}. The adjoint of the composition with a finite Blaschke product is computed in \cite[Theorem~4.4]{CMS}; formula \eqref{L} is its analogue on the line.`
Old (line 367): `see \cite{Roc} and \cite[Theorem~3.3]{CMS}.` New: `see \cite[Theorem~1 and its proof]{Roc} and \cite[Theorem~3.3]{CMS}.`

**Cosmetic.**
C1. Lines 383 and 392: `$\max u_J=l/2$` → `$\max_Ju_J=l/2$` (twice; u_J is unbounded in ℂ).
C2. Theorem 1.1, line 58: `Let $\Sigma\subset\Sigma_0\cup R_1\cup\dots\cup R_q$.` → `Let $\Sigma\subset\Sigma_0\cup R_1\cup\dots\cup R_q$ be measurable.`
C3. Lemma 6.1: Σ+[0,ε|Σ|] may have infinite measure, and then δ is not defined by (1.2); this is said only inside the proof (line 454). Add at the end of the statement: `If $\Sigma+[0,\eps\abs\Sigma]$ has infinite measure, then $\delta$ on the right side means the infimum in \eqref{delta}.`
C4. Line 308: `each contained in at most $m$ intervals of length` → `each contained in a union of at most $m$ intervals of length`.
C5. Line 179: `For an interval $\Sigma_0$ this is contained in \cite[Theorem~1.1]{AS}.` → `For an interval $\Sigma_0$ it also follows from \cite[Theorem~1.1]{AS} and the asymptotic formula in \cite{Fuc}.` (\cite{AS} compares two norms; a text search found no asymptotic formula or exponential bound in it.)

## 3. Own derivations and tests
*Theorem 1.2.* With n ≤ 2ηT: C_0\|Z\|+4qn ≤ (4C_0q²/θ+8q)ηT = ε(1/6+θ/(3C_0q))T ≤ εT/2. In (3.8) one needs 2T ≥ Λ+log(128/c_0²), which holds since Λ ≤ T/2 and log(128/c_0²) < T. In Step 3, √(15/16)−¼ = 0.718 ≥ ½. In Step 4 the mean of the negative part over V is at most ⅓(\|V\|+1)/\|V\| ≤ 1. In (3.9) the last term is at most c_0²e^{−Λ−2C_0T}/64, that is, half of the left side. So δ ≥ (c_0/128)e^{−εT/2}δ(E^♯,Σ′).
*Theorem 1.1.* ε′+ε′(1+ε′)+π(1+ε′)² ≤ π+8.70ε′ for ε′ ≤ 1/10. With Corollary 5.2 in place of (2.2) (π+ε′ in place of π) the sum is ≤ π+9.91ε′, so the remark after Corollary 5.2 (independence of \cite{AS}, \cite{TI}) is right.
*Lemma 6.1.* D_{i+1} = K(Λ_i) > D_i, so among M+1 non-increasing numbers in {1,…,M} two consecutive ones agree; παK = e^{2αC_0/ε}, k ≥ εT/(2α), hence \|φ\| ≤ e^{−C_0T} for \|x\| ≥ K; ks²/5 ≤ π²εT/80 ≤ εT/8.
*Proposition 6.3.* The order of choice has no circle: h (from Lemma 6.2 for the finite set 𝒫), s, ρ_2 (depends on s, M, N), σ (depends on ρ_2), ρ_1 = ρ(q,s,σ), and k last. The cost is s+2s+4s+4s = 11s ≤ ε/2.
*Theorem 1.5(b), case 2.* Case 1 is used only for an interval of length \|Σ\|, so C depends on Σ only through \|Σ\|.
*Tests (own programs, evidence only).* (i) 20,000 random parameter sets: no violation in the inequalities between the constants of Section 3. (ii) Lemma 4.1 for 300 random E; orthogonality in Remark 4.3 up to 10^{−12}. (iii) Lemma 2.1(b), (c): agreement up to 3·10^{−12}. (iv) T = 6, 311 pairs: δ(E,Σ′∪R)/δ(E^♯,Σ′) ≥ e^{0.46} for \|R\| ≤ 0.3\|Σ′\|, all converged. (v) Theorem 1.4 with ϱ = 1 off a random interval I ∋ 0, 400 random E with 2–5 components: log(K_E/K_J) ≤ −2.6·10^{−4}, so no violation. (vi) Question 1.6: a hill climb over the shapes (22 s for each case) finds a larger excess log K(x)/(2π)−|Σ|u_E(x) than the random pairs of the paper (0.74–0.78): for 2+2, 3+2, 3+3 components 0.98, 0.95, 0.88 at T = 4 and 0.86, 1.04, 1.10 at T = 8. So the maximum falls for 2+2 and rises slowly for 3+3 components (0.88, 1.03, 1.10 at T = 4, 6, 8). This is not a violation, since C in (1.4) is free, and the sentence of the paper stands; but the search is short and decides nothing.

## 4. Quotations and credits
| Source | Opened? | Result |
|---|---|---|
| \cite{Roc} Rochberg 1973 | yes (journal page) | Theorem 1 and its proof contain the orthogonal decomposition; see M6 |
| \cite{CMS} Courtney–Muhly–Schmidt | yes (arXiv:1003.2806) | Theorem 3.3: Cuntz family S_i(e_n) = v_ib^n for an orthonormal basis v_i of H²⊖bH², b any non-constant inner function. With b = (B−i)/(B+i) and v_k = e_k(x)(x+i)/(B(x)+i) this is Remark 4.3. Correct; add Theorem 4.4 (M6) |
| \cite{Ryf} | no; seen through \cite{CMS} | "[16, Theorem 3] … isometry on H^p if and only if φ is an inner function that vanishes at the origin": fits |
| \cite{Kov} | yes (arXiv) | Theorem 2 with γ = ½ and intervals of length 2\|E\| gives C_n^{1+b\|E\|}: correct |
| \cite{AS} | yes (arXiv, v1) | Theorem 1.1 as quoted; it names Conjecture 1 of Donoho and Stark; see C5 |
| \cite{N93}, Theorem 1.5 | through \cite{Kov} (his (14)) | statement as used in (2.3) |
| \cite{N93}, Theorem 2.2 and \S2.2 | no (author's site behind a bot check) | numbers 130, 66 and the conjecture as in \cite{Iv} and on the sheet; see M3 |
| \cite{TI} | yes, version 1.2 | Theorem 1.1, Corollary 1.3 give (2.2): C ≤ Ae^{πT}/√(1+T) |
| \cite{Iv} | yes, version 2.0 | 8 log 2, and π+η if one set is an interval: correct |
| \cite{Ran}, \cite{Nor}, \cite{Let}, \cite{Boo}, \cite{Fuc} | no | statements standard; bibliographic data of all entries with a DOI agree with the publishers' records |

## 5. The program
`code/pw_test.py` read line by line and run again (one thread, numpy 2.6.0, scipy not used): all numbers agree with `pw_test_output.txt` (its first line was added by hand). The formula K(x) = ⟨(1−A)^{-1}v_x, v_x⟩, the kernel A, and u_E′ = −P/√\|∏\| with the M conditions ∫P/√ = 0 are right. (Line with `F = np.fft.rfft(...)` computes a variable that is never used.)

## 6. The sheet N131
Compared statement by statement (md5 17774b4cef9f35d3eefba5283b8bfc9e). The items on short intervals, weights and fixed shapes, remark (d), the proofs of these items and "What is missing" agree with Theorems 1.1–1.5, Corollary 1.7 and Section 1.3 of the paper, with the same dependence of the constants. Two changes:
**S1 (as M4).** Line 28. Old: `The exponent $\pi$ also holds, for \emph{every} set $E$ of finite measure, if $\Sigma$ is the union of one interval, or of two intervals of equal length, and of boundedly many much shorter intervals at arbitrary positions (30~December 2026).` New: `For every $\eta>0$ the exponent $\pi+\eta$ also holds, for \emph{every} set $E$ of finite measure, if $\Sigma$ is the union of one interval, or of two intervals of equal length, and of boundedly many much shorter intervals at arbitrary positions; how much shorter depends on their number and on $\eta$ (30~December 2026).`
Line 160. Old: `or a union of boundedly many intervals that are far apart compared with their lengths. \emph{What is missing` New: `or a union of boundedly many intervals that are far apart compared with their lengths (in the last two cases with $\pi+\eta$ in place of $\pi$; what ``much shorter'' and ``far apart'' mean depends on the number of the intervals and on $\eta>0$). \emph{What is missing`
**S2 (as M2).** Remark (d). Old: `(here $E$ is open)` New: `(here $E$ is open, and components with a common end point are united)`

## 7. Formal points
First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgment sentence: exact. No other names of companies or products, no e-mail addresses. Three runs: no undefined references, no overfull boxes, 13 pages; the text of my PDF equals that of the committed one. With all changes of Section 2 the paper compiles without warnings (13 pages).

## 8. Optional improvements
1. Theorem 1.2: say that E^♯ is measurable (a union of non-degenerate intervals differs from its interior by a countable set).
2. After Theorem 1.1: "a/b is close to 1" → "a/b ≥ (π−ε)/(π+ε)".
3. End of Section 1.3: add "at distances comparable to their lengths"; for far-apart intervals the exponent is known ("Separated pieces").
4. Lemma 4.2: PW was defined for sets of finite measure only; ℋ_τ needs [τ,∞).
5. After Corollary 5.2: say that (2.2) is replaced by Corollary 5.2 and that the sum of the exponents is still at most π+10ε′.
6. Proposition 6.3, Step 3: name ρ_1 = ρ(q,s,σ) and say that k is chosen after it.
7. Program: delete the unused line with `np.fft.rfft`.
8. The final paper `abn-two-intervals`, line 91, says that Nazarov "raised the question of the best exponent"; the wording of M3 would be better there, too.

## 9. Not checked
\cite{N93} itself (the numbers 130, 66, Theorem 1.5, the quotation: second hand, see Section 4); \cite{Ran}, \cite{Nor}, \cite{Ryf}, \cite{Let}, \cite{Boo}, \cite{Fuc} not opened; the proofs in \cite{TI}, \cite{Iv}, \cite{AS}. The other reports on this paper and the target folder: not read.
