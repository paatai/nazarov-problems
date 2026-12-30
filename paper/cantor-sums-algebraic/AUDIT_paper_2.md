Curated by Paata Ivanisvili

# Paper audit 2: paper/cantor-sums-algebraic/main.tex (N189, N190)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 3 minor issues (credit for a device; two statements that have to be made exact), 2 cosmetic ones. The proofs of Theorems 1.1 and 1.2 are complete and correct. Besides standard facts they depend on two published theorems only (Matveev; Evertse and Ferretti); these are quoted exactly, and their proofs were not read. No step depends on a computation.

md5 of the main.tex that is read: 1c2e47a92d2391ba98064d3d59bd438e. Started 29 December 2026, 20:28 PT. The report of the other auditor (n189_AUDIT_paper_1.md) is not opened.

## Table of statements

| Step | What was checked | Result |
|---|---|---|
| Section 1.1, Remark 1.4 (table) | all values of d_a+d_b, thickness products, norms recomputed by hand | OK |
| Remark 1.3, Lemma 3.3 | M(θ) = θ iff integer, Pisot or Salem; second place | OK |
| Section 2, Lemmas 2.1–2.4 | φ_τ ≥ abs(cos)^{p_*}, splitting, constants 16De^{2C}, Fejér kernel | OK |
| Lemma 3.1 | product formula, infinitely many S-units of bounded height, Northcott | OK |
| Lemma 3.2 | Matveev with A_3 = Dr, t ≤ 3; case ζR = 1 excluded by Lemma 3.1 | OK |
| Lemma 3.4 | Vandermonde at the last D indices; Galois conjugates; both types of places | OK |
| Lemma 4.1 | telescoping Σ_J − Σ_{J−1} = c_J b^{−J}; q_b = b^{1−D}P′(b); heights | OK |
| Lemma 5.2 | intervals (t, C_3 t log 2d] contain corrections; log d ≤ C(1+M) log log d | OK |
| Lemma 5.3 | list of at most 2(q+1)² S-integers, both cases, n = 1, 2, order C_6, C_7, C_Υ, C_5; profile fixes all data of Theorem EF; independence of α | OK, given Theorem EF as quoted |
| Proposition 5.4 | tree, expensive levels, q ≈ (log M)^{1/3} | OK |
| Lemma 6.1, Lemma 6.3 | witness for h = n−i, both clocks, energy 4(E_z+E_{z′}); records determine v/u up to Cn^{−a_1−3} against λ(2n)^{−a_1} | OK |
| Lemma 6.4 (coding) | claim M > m, schedule, prefix-free words, tests of every q, cost of a step, sums over at most two ranges | OK |
| Lemmas 7.1–7.4, Prop. 7.5 | mass bound ϱ^m, exponent 1−(s_β+s_γ)log_2(1/ϱ) < 0 (the only use of d_a+d_b > 1), subadditivity over the rotation, Weyl and Jensen | OK |
| Prop. 7.5, last part | F_{d,n,0} ≤ C·R_β R_γ on [−β^n, β^n], uniform in d | OK |
| Lemmas 8.1, 8.2, Prop. 8.3 | Gibbs identity, paid blocks, bracket negative for n ≥ n_0 uniformly in d; exponents 1/240 < 1/200 and 1/200 < 1/60 < 1/30 | OK |
| Section 9.1 (contact point) | maximum attained, choice of t by the integral of −M′/(M log²M), W ≥ W_*, log(2+d) ≤ √W | OK |
| Section 9.2, Lemmas 9.2, 9.3 | window L_0 for the clock values, corrections vanish below c_*, cost identity (9.2), energy bound (9.3), weights for a span | OK |
| Section 9.3 (parameters, cut) | Γ(3T_0) ≤ exp(Cy^{1/2}) = o(W), mean over T, (9.5) to (9.7) | OK |
| Lemma 9.4 (sum of copies) | fourth-order inequality (constant 1/4), min(Kp², 1/K) summed over powers of 2, choice of K | OK |
| Lemma 9.5 (records) | three cases p_i ≷ K^{−12}, visible or not; CK^{−5}p_i; mean over χ for the reports (the event "visible" does not depend on χ) | OK |
| Lemma 9.6 | minimal covering, 1/𝔇, a_i ≥ K^{−40}/𝔇 | OK |
| Lemma 9.7, up to the end of (NP) | lower bound by the reports, two recurrent sequences, indices, α ≠ 0 and α′ ≠ 0, constants independent of C_11; λ not used | OK |
| Lemma 9.7, end under (Alg) | signs, (9.18), Matveev in Q(β,γ,λ), C_12 and C_13 before C_11 | OK |
| Lemma 9.9 | h = d+T+C_9+j, number of steps ≥ cy^{13}, growth 1+c/𝔇 against e^{Cy^4} | OK |
| End of Prop. 9.1 | chain rule for K copies, C_9 last stages, kept stages near the cut, contradiction W ≤ o(W)+log 2 | OK |
| Theorems 1.1, 1.2 | Hausdorff–Young, t_* = (2−2κ)/(1−2κ) > 2, scaling λ′ = λc_b/c_a, positive measure of the support | OK |
| Remarks 11.1, 11.2 | Borel–Cantelli count; suprema 2.1305 and 2.0912 recomputed | OK |
| Theorem EF against arXiv:1008.2340 | (1.3), (1.5), (1.6), Theorem 1.2, (1.7), Lemma 15.3: constants, normalisation of the absolute values, disjoint sets I_i | OK, quoted exactly |
| Theorem M against arXiv:1707.07519 | Theorem 2 there; same height, same constants | OK, quoted exactly |
| Statements about NPS, Sh, ShS, JX, H1, H2, H3, H4, CFMZ1, CFMZ2 | each statement of Section 1 compared with the text of the source (H1 to H4: commit c0dc6d1b50) | OK, see the issues for the definition of E |
| Programs of the paper | check_identities.py: output reproduced exactly; pressure.cpp: compiled and run, all ten lines reproduced; nothing in main.tex refers to them | OK, no proof depends on them |
| Second reading of Sections 3 to 10 | every estimate read again, independently of the first reading; in particular Lemma 5.3 (profiles, both cases, n = 1, 2), Lemma 6.4 (schedule against decoder), Lemma 9.5 (three cases, mean over χ), Lemma 9.7 (both endings) | OK, no gap |
| Own programs | table_and_exponents.py (all entries of the table, sup of t in Remark 11.2, list of the integer pairs, q from 5 to 25), recurrent_sequences.py (Lemmas 3.1, 3.4, 4.1), pressure_control.cpp (Z_{0,n,τ} for six pairs and two control pairs outside the hypotheses, where the sums do grow) | OK |
| Build | three runs of pdflatex in /tmp: 26 pages, no undefined reference, no overfull box; text equal to main.pdf | OK |
| Credit for the device of Section 4 and Lemma 3.4 | compared with Bufetov–Solomyak (arXiv:1305.7373, Prop. 5.5) and Varjú–Yu (arXiv:2004.09358, Lemmas 3.1, 3.2) | both devices are older; see the issues |
| Sheets N189, N190, changed parts | diff against the previous commit; outline of the proof, examples, credits, open cases; E defined on N189, subsection A, as in Shmerkin's proof | N189 correct; N190 needs one fix, see the issues |
| Machine test of Lemma 6.4 | coding_test.py: encoder (schedule from the right) and decoder (from the left) for all integers abs(z) ≤ β^n, ten parameter sets, n up to 12, up to 31251 different words: claim M > m, sum of the M at most 2E, number of paid blocks, prefix-free, decoder returns z | OK |

## Issues

No fatal and no major issue. Five issues: 1 to 3 are minor (credit, exact statements), 4 and 5 are cosmetic. All old texts occur exactly once in the files; `n189_paper_audit2_code/fixes.py` contains the fixes as data and writes patched copies, which compile (paper, both sheets, no undefined reference).

### Issue 1 (minor, credit). The device of Section 4 and Lemma 3.4 are older for one series

Section 1.3 lists the use of the recurrence of the minimal polynomial under "New are the following points" and names only preprints of December 2026 for it. The device is in two refereed papers: A. I. Bufetov and B. Solomyak (Adv. Math. 260 (2014), arXiv:1305.7373), proof of Proposition 5.5, formulas (5.3) to (5.6), for algebraic integers, and P. P. Varjú and H. Yu (Anal. PDE 15 (2022), arXiv:2004.09358), proof of Lemma 3.1, for all algebraic numbers. Lemma 3.4 (i), (ii) of the paper is Lemma 3.1 of Varjú and Yu (a number β in Q(λ) with height at most C_1 n and distance at most e^{−C_2 K n}), with the same argument for β in Q(λ) (Lemma 3.2 there). The idea of Lemma 3.4 (iv), a second conjugate of modulus greater than 1 against a lower bound for a nonzero algebraic number, is Proposition 5.5 of Bufetov and Solomyak. New in the paper are two bases at the same time and the use inside the transport step.

**1a. Paper, line 150.** Old: `This device occurs also in \cite{CFMZ1} for rational ratios and in \cite{CFMZ2,H3} for algebraic ratios, in each case for one series.`
New: `For one series this device is known: Bufetov and Solomyak \cite[proof of Proposition~5.5]{BS} use it for algebraic integers, Varj\'u and Yu \cite[proof of Lemma~3.1]{VY} for all algebraic ratios, and it occurs in the recent preprints \cite{CFMZ1} for rational ratios and \cite{CFMZ2,H3} for algebraic ratios. New is its use for two different bases.`

**1b. Paper, line 152.** After `Liouville's inequality at a second place replaces Matveev's bound, and no condition on $\lambda$ is needed.` add: `(For one series, whose ratio is the inverse of an algebraic integer with a second conjugate outside the closed unit disc, the growth at this conjugate is used in a similar way in \cite[Proposition~5.5]{BS}.)`

**1c. Paper, line 365.** After `It concerns integer sequences that satisfy the recurrence of a minimal polynomial.` add: `Parts (i) and (ii) correspond to \cite[Lemma~3.1]{VY}; for algebraic integers and archimedean places the idea of part (iv) is in \cite[proof of Proposition~5.5]{BS}.`

**1d, 1e. Paper, bibliography.** Add after [Br] and at the end:
`\bibitem[BS]{BS} A.~I.~Bufetov and B.~Solomyak, \emph{On the modulus of continuity for spectral measures in substitution dynamics}, Adv.\ Math.\ \textbf{260} (2014), 84--129; arXiv:1305.7373 (the number of the proposition is that of the arXiv version).`
`\bibitem[VY]{VY} P.~P.~Varj\'u and H.~Yu, \emph{Fourier decay of self-similar measures and self-similar sets of uniqueness}, Anal.\ PDE \textbf{15} (2022), no.~3, 843--858; arXiv:2004.09358 (the number of the lemma is that of the arXiv version).`

**1f, 1g. Sheet N189, line 124.** Old: `this condition and the use of the minimal polynomial for rounding errors occur also in \cite{Hok4}, for one series.`
New: the same sentence and then `For one series the use of the minimal polynomial and of a further conjugate are older: \cite[Proposition~5.5]{BS14}, \cite[Lemma~3.1]{VY22}.` Add the two bibliography entries `BS14` and `VY22` (texts in `fixes.py`, 1g).

### Issue 2 (minor, exact statement). Which set E?

Theorem 1.3 of [Sh] says only that some set E of dimension 0 exists. "It contains the reciprocals of all Pisot and Salem numbers" and "what remains open are pairs of numbers of E" are statements about the set that is constructed in the proof: x belongs to E if for some k ≥ 1 the number x^{−k} lies in none of the sets G_l of [Sh, Proposition 2.2]. The sheet N189 defines this set (subsection A), the paper does not. Moreover the paper excludes integers from the Pisot numbers (Section 1.2), so the integers have to be named.

**2a. Paper, line 88.** Old: `if $a\notin E$ or $b\notin E$; the set $E$ is not explicit, it contains the reciprocals of all Pisot and Salem numbers, and we know of no number in closed form that is proved to lie outside $E$.`
New: `if $a\notin E$ or $b\notin E$. The theorem states only that such a set exists; in this paper $E$ always denotes the set that is constructed in its proof (the definition is repeated in \cite[(5.1)]{CS}). This set contains the reciprocals of all integers $\ge2$ and of all Pisot and Salem numbers \cite[Section~2.2]{Shm14}, and we know of no number in closed form that is proved to lie outside $E$.`

**2b. Sheet N189, line 266.** Old: `\item \emph{The question itself} for pairs $a,b\in E$ with`
New: `\item \emph{The question itself} for pairs $a,b\in E$ (the set defined in subsection~A) with`

### Issue 3 (minor, exact statement). What stays open for the measure of C_a + C_b

For absolute continuity (N189) the description is exact: a and b in E, at least one of them transcendental, d_a+d_b > 1, log b/log a irrational. For the measure of C_a+C_b (N190, part (a), and the paper) one more settled case has to be taken out: in Pourbarat's open set U, and in the rectangle Q of part B, C_a+C_b contains an interval. The sheet N190 says so itself in Section 2 ("This answers (a) for all pairs in U, also in the intersection of U with E×E"), but the displayed "remaining question" includes these pairs. The header of N190 ("remains open only for pairs ...") is correct as it stands.

**3a. Paper, line 101.** Old: `What remains open are pairs of numbers of $E$ of which at least one is transcendental.`
New: `What remains open are pairs of numbers of $E$ of which at least one is transcendental; for the question on $|C_a+C_b|$ these are only the pairs with $(\frac1a-2)(\frac1b-2)>1$ outside a neighbourhood of a pair of Pourbarat \cite{Pou} in which $C_a+C_b$ contains an interval.`

**3b. Paper, line 1204 (open question 1).** Old: `(For $(\frac1a-2)(\frac1b-2)\le1$ the second question has the answer yes by the gap lemma.)`
New: `(The second question has the answer yes for $(\frac1a-2)(\frac1b-2)\le1$, by the gap lemma, and for all pairs in a neighbourhood of the pair of \cite{Pou}.)`

**3c. Sheet N190, line 307.** Old: `The answer is yes if $a\notin E$ or $b\notin E$ \cite{Shm14}, if $(\frac1a-2)(\frac1b-2)\le1$ (gap lemma), and if $a$ and $b$ are algebraic (Theorem~E).`
New: `The answer is yes if $a\notin E$ or $b\notin E$, where $E$ is the set in the proof of \cite[Theorem~1.3]{Shm14} (defined in the sheet of problem N189, subsection~A), if $(\frac1a-2)(\frac1b-2)\le1$ (gap lemma), if $(a,b)$ lies in Pourbarat's open set $U$ or in the rectangle $Q$ of part~B (then $C_a+C_b$ contains an interval), and if $a$ and $b$ are algebraic (Theorem~E).`

**3d. Sheet N190, line 311.** Old: `\emph{Let $a,b\in E$, at least one of them transcendental, $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$ and $(\frac1a-2)(\frac1b-2)>1$. Is $\mathrm{Leb}(C_a+C_b)>0$?}`
New: `\emph{Let $a,b\in E$, at least one of them transcendental, $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$, $(\frac1a-2)(\frac1b-2)>1$ and $(a,b)\notin U\cup Q$. Is $\mathrm{Leb}(C_a+C_b)>0$?}`

The line for N190 in `targets/cantor-sums-algebraic/INTEGRATION.md`, part (c), needs the same addition.

### Issue 4 (cosmetic). Table in Remark 1.4

The definition in Section 1.2 excludes integers, so 3 and q are not Pisot numbers.
**4a. Line 136.** Old: `$(2+\sqrt3,3)$ & $1.157\ldots$ & Pisot numbers & algebraic\\` New: `$(2+\sqrt3,3)$ & $1.157\ldots$ & $2+\sqrt3$ is a Pisot number & algebraic\\`
**4b. Line 137.** Old: `& Pisot numbers, $q\in\Z$ & algebraic\\` New: `& $q\in\Z$, $1+\sqrt2$ is a Pisot number & algebraic\\`

### Issue 5 (cosmetic). Paper, line 101

Old: `have the answer yes for every pair of algebraic numbers.` New: `have the answer yes for every pair of algebraic numbers with $d_a+d_b>1$ and $\log b/\log a\notin\Q$.`

## Optional improvements

1. **Why it is not known whether E has a transcendental element** (paper line 101, sheet N189 line 268). If θ > 1 is transcendental, u > 0 and the distance of uθ^n from the integers tends to 0, then θ^{−k} belongs to E for every k ≥ 1 (take t = uθ^m in [1, θ] in the definition; only finitely many n are counted for each l). Whether such θ and u exist is the first problem of Salem's list and is open (K. D. Nguyen, arXiv:2604.18875, Problems 1.1). So a proof that E contains only algebraic numbers would solve that problem in the negative. Proposed text: `fixes.py`, O1a and O1b.
2. **Earlier result at algebraic λ.** For Pisot numbers 1/a, 1/b with irrational log b/log a and algebraic λ ≠ 0 the Fourier transform tends to 0 (Nguyen, Theorem 1.6; it is on the sheet N189, not in the paper). Proposed sentence and reference: `fixes.py`, O2a and O2b.
3. **Sheet N189, header, line 32.** For absolute continuity the gap lemma gives nothing, so the example can be (1+√2, q) with 3 ≤ q ≤ 25; this contains the pair (1+√2, 3) that Section 2 names as open before Theorem 1. (`fixes.py`, O3.)
4. `code/pressure_output.txt`: a control outside the hypotheses makes the illustration meaningful. With the same κ I get for (1+√2, (1+√2)²), λ = 1, the values 2.50, 2.97, 3.62, 4.41, 5.37, 6.54, 7.96, 9.69 for n = 2, 4, ..., 16, and for (5, 6), where d_a+d_b < 1, the values 8.4, 12.5, 20.9, 38.3, 107.9 for n = 2, 4, ..., 10; for all pairs in `pressure_output.txt` the sums stay below 4.2.
5. **Uniformity in λ** (after Theorem 1.2, line 120). The exponent p_* does not depend on λ, and the paper says that the norm may depend on λ. Under (NP) more is true: every constant of Sections 2 to 9 depends on λ only through an upper and a lower bound for abs(λ) (C_* in Lemma 2.4; c_1, C_1 in (6.1); n_1 in Lemma 6.3; Section 7; C_9; Lemma 9.3), because the height of λ enters only at the end of Lemma 9.7 under (Alg). In Proposition 7.5 one needs that o(n) is uniform for λ in a compact set; this holds because the functions f_m depend continuously on λ in the supremum norm, so that finitely many functions g are enough. Proposed sentence after "may depend on $\lambda$.": `Under \textup{(NP)} all constants in the proof depend on $\lambda$ only through an upper and a lower bound for $|\lambda|$ (in the proof of Proposition~\ref{p:initial} one uses in addition that $f_m$ depends continuously on $\lambda$). So in this case the norm is bounded for $\lambda$ in every compact subset of $\R\setminus\{0\}$.`

## Answers to the points named in the task

- **From the arithmetic input to L^t.** Theorem EF gives Lemma 5.3 and the subexponential count (Proposition 5.4), uniformly in the scaling; the count gives short codes (Lemma 6.4); entropy and energy (Lemma 8.2) turn the codes into the local bound; the transport gives a bound for Z_{0,n,τ} that does not depend on n; with the mask inequality (2.4) this is an L^{p_*} bound for the Fourier transform, p_* = 2−2κ < 2, and Hausdorff–Young gives t_* = (2−2κ)/(1−2κ) > 2. The exponent depends on β and γ only.
- **d_a+d_b > 1** is used once, in Lemma 7.3 through (2.2).
- **Pisot and Salem numbers.** Under (Alg) no property of the conjugates is used; for units the place v_* of Lemma 3.1 is archimedean. (NP) fails exactly for pairs of integers, Pisot and Salem numbers, and then (i) gives algebraic λ only; Theorem 4.1 of [NPS] shows that this cannot be improved to all λ for integers and Pisot numbers.
- **pressure.cpp**: reproduced; an illustration; nothing depends on it.
- **Examples** (5/2,5), (7/3,9), (3+√2,3), (2+√3,3), (1+√2,q): hypotheses, columns and the range 5 ≤ q ≤ 25 are correct.
- **What stays open**: exact on N189; on N190 and in the paper one settled case has to be excluded (Issue 3).

## Log (Pacific time, 29 December 2026)

20:28 start, commit 210d5686e; first reading of main.tex, all sections. 20:40 programs of the paper run; then comparison with the sources and second reading of Sections 3 to 10. 20:50 own programs. 20:54 credits and sheets. 20:57 issues written. 21:05 to 21:11 machine test of Lemma 6.4. 21:12 report closed. The repository was only read; the report of the other auditor was not opened. Automated reader.
