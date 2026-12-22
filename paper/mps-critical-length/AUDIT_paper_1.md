Curated by Paata Ivanisvili

# Paper audit 1 — `paper/mps-critical-length`, draft 1, and the changed passages of `paper/mps-inequality`, version 4

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 5. All fixes are in the final versions of 06:12 PT (Section 5).

**New (optional, needs a second check): Question 9.2 of the paper has a positive answer.** Section 6 describes the theorem; the complete proof is in `code_audit1/optional_chains.diff`.

All theorems, corollaries, propositions and lemmas are correct as printed, and all proofs are complete and correct. The one major issue is a wording in the abstract, in Section 1.1 and in Section 9 (and in three places of the companion paper): it claims more than Theorem 1.7 proves, and read literally it claims an answer to the question that the paper calls open.

| | |
|---|---|
| audited `main.tex` | md5 `6d047395bc81ce169a2a550347a67da7`, 658 lines, 14 pages (start 05:23 PT and end of the audit) |
| companion `paper/mps-inequality/main.tex` | md5 `35b80a6d127817e308b3d769ad4b47c8` |
| fixes for this paper | `code_audit1/fixes.diff` |
| fixes for the companion | `code_audit1/fixes_mps_inequality.diff` (use inside `paper/mps-inequality`) |
| tests | `code_audit1/check_local_functions.py/.txt`, `code_audit1/check_lattice_run.py/.txt` |
| optional new theorem | `code_audit1/optional_chains.diff`, `code_audit1/optional_chains_mps_inequality.diff` (both for the final versions of 06:12 PT), test `code_audit1/check_chains.py/.txt` |

Both fix diffs apply with `patch -p1` to the audited versions; the patched copies compile without warnings, undefined references or overfull lines (15 and 25 pages).

## 1. Statements and proofs

I derived every step again. "Twice" means: checked twice before this draft, according to `STATUS.md`.

| Statement | Before | Result of this audit |
|---|---|---|
| Thm 1.1 | theorem twice; closed form of the constant new | **proof complete and correct.** Scaling gives λ → Lλ, ρ → ρ/L, A → A/L, hence (ρA)^{3/2}/L². γ = (A/2)^{1/2} is allowed, as 6/π² ≥ 1/2. (B/M)(B + H/γ) ≤ C/(ρA) |
| Cor 1.2 | exponent 3 once | **complete and correct.** The formula for the transform of cos(πt/T), the off-diagonal sum 2/(πT) and A = (Δ−1)/π are right; (ρA)^{3/2} is of order (Δ−1)³ |
| Cor 1.3 (a), (b) | (a) twice, (b) for one choice of parameters | **complete and correct.** In (b) the translated sets have distances > R_0 + γ, so their union is separated and has upper density ≤ κL < T |
| Cor 1.4 | once with a constant | **complete and correct.** ρ = L/4 gives (LA/4)^{3/2}/L² = A^{3/2}L^{−1/2}/8 |
| Thm 1.5 | twice; first lines of Section 7 new | **complete and correct**, including the reduction to runs outside θ + Z and the case that a run meets θ + Z |
| Cor 1.6 (a), (b) | twice; derivation of (b) new | **complete and correct.** Case κR_0 < 1, disjoint runs, K = ⌊κR_0⌋, η = min{1, R_0 − K} checked |
| Thm 1.7 | twice | correct; the error term is 80εW with ε = 1/(40π²) |
| Cor 1.8 | (a) once, (b) immediate | **complete and correct** |
| Lemma 2.1 | — | correct (2 + √2 < 4; telescoping; 1 − e^{−ε} ≥ ε/2) |
| Lemma 2.2 | common form new | **complete and correct**, constant 32 in both parts |
| Lemma 2.3 | twice, proof by density | correct |
| Lemma 2.4 | — | correct (π²/4 ≤ 3) |
| Lemma 2.5 (i)–(iii) | once each | **complete and correct** |
| Lemma 2.6 (Ingham) | read once | **complete and correct**: signs of P(n), sum of (−1)^n P(n) = ∏ k/ν_k > 0 |
| Prop 4.1 | twice; shorter bounds in (c) new | **complete and correct**; (b): 1/4 + 1/8 + 1/8 = 1/2; both sums of logarithms and the sum over S checked |
| Remark 4.2 | — | **complete and correct** |
| Lemma 5.1 | once | **complete and correct**: size of the clusters, disjointness of the J_B, main terms of the far clusters, bound of Q on Im ξ = ±1 and in the strip, lower bound of Q′ also for λ close to an integer, partial fractions |
| Prop 6.1 | statement twice, **proof new** | **complete and correct**: ‖v−1‖² = δ/(2+δ); 20ε < 1/2; the elements below; above the run i > M (factor (1−x)/δ) and i ≤ M (Lemma 2.5 (iii) and Lemma 2.4) |
| Remark 7.1 | once | correct, with Theorem H of the companion as printed there |
| Remark 9.1 | once | **complete and correct**, mean 2/π |
| Section 9, failure of the L² bound on Λ_n | new | **correct**: gaps 3/2 and 5/2; the Hilbert matrix (x+y+g)^{−1} with g ≥ 1/2 has norm π |
| Remark 9.3 | not proved | says so; the numbers agree with the scripts (Section 4) |

The question of the source is quoted correctly: Nazarov, Algebra i Analiz 7 (1995), no. 2, p. 107, last sentence of the first paragraph of Section 1. The paper answers it for classes of sets and says in the abstract, in 1.1 and in Section 9 that it stays open in general.

Theorem 1.5 and Corollaries 1.6 and 1.8 (a) hold for all complex coefficients, with constants that do not depend on N, θ, the frequencies or the coefficients. I checked this through all quantifiers.

## 2. Issues and exact replacements

All replacements are in `fixes.diff`. Every old text occurs exactly once.

### I1 (MAJOR): "if the coefficients lie in a half-plane" claims too much

Theorem 1.7 has Re(ω̄a_j) on the right side, not |a_j|. The abstract, Section 1.1 and Section 9 say that *the inequality* (with |a_j|) holds for coefficients in a half-plane. This is not proved. It would even answer Nazarov's question: the numbers i·x_j with real x_j lie in the closed right half-plane, and by Remark 9.1 real coefficients are enough. (With an open half-plane the same follows by a limit.) Correct is: the inequality holds if the arguments lie in a fixed arc of length less than π.

1. Abstract. Old: `We also prove the inequality for arbitrary real frequencies and intervals of every length if the coefficients lie in a half-plane; in particular`
   New: `For arbitrary real frequencies and intervals of every length we prove the inequality if the arguments of the coefficients lie in a fixed arc of length less than $\pi$; in particular`
2. Section 1.1. Old: `And we prove it for all sets of frequencies if the coefficients lie in a half-plane (Section~\ref{ss:halfplane}).`
   New: `And we prove it for all sets of frequencies if the arguments of the coefficients lie in a fixed arc of length less than $\pi$ (Section~\ref{ss:halfplane}).`
3. After Theorem 1.7. After the sentence `… for a suitable $\omega$.` add: `For coefficients that only lie in a half-plane, the theorem with $|a_j|$ in place of $\re(\bar\omega a_j)$ would answer the question completely, since real coefficients are enough for this (Remark~\ref{rem:real}) and the numbers $ix$, $x\in\R$, lie in a half-plane.`
4. Section 9, after Question 9.2. Old: `For coefficients in a half-plane the answer is positive by Theorem~\ref{thm:main3}.`
   New: `If the arguments of the coefficients lie in a fixed arc of length less than $\pi$, the answer is positive by Theorem~\ref{thm:main3}.`

The same wording in the companion paper: see Section 3.

### I2 (MINOR, credit): localized biorthogonal functions in Kahane's paper

The proof of Lemme 6 in Kahane's paper (p. 304) constructs, for a well distributed sequence of density 1 and every ε > 0, entire functions D_m of exponential type π + ε with D_m(λ_n) = δ_{mn} and |D_m(w)| ≤ A(1 + |w − λ_m|²)^{−1}e^{(π+ε)|Im w|}. These are the transforms of functions as in (4.1) on a longer interval. The paper should say so, as its title is about such functions.

Section 1.7. Old: `occurs in Avdonin's theorem \cite{Av}. As far as we know,`
New: `occurs in Avdonin's theorem \cite{Av}. On intervals longer than the density of the frequencies, biorthogonal functions with quadratically decaying Fourier transforms occur in the proof of Kahane's theorem \cite[Lemme~6]{Ka}. As far as we know,`

### I3 (MINOR, significance): Corollary 1.4 answers a question of the survey

The survey [JS, Section 5, Question 3] asks for a quantitative version of Nazarov's theorem on short intervals if the gaps tend to infinity. Corollary 1.4 gives it together with the explicit L² bound of Haraux ([JS, Corollary 2.6]).

Section 1.2. Old: `they write that it would be interesting to obtain an estimate of the constant. Theorem~\ref{thm:main1} expresses it through an $L^2$ constant.`
New: `they write that it would be interesting to obtain an estimate of the constant; a quantitative version is also asked for in \cite[Section~5, Question~3]{JS}. Theorem~\ref{thm:main1} expresses the constant through an $L^2$ constant, for which an explicit bound due to Haraux is given in \cite[Corollary~2.6]{JS}.`

### I4 (MINOR, citation): how [BR, Theorem 5] is used

That theorem is about polynomials on the circle, an exponent p and a symmetric measurable set. A reader does not find the printed statement there without a change of scale.

Section 1.4. Old: `such that $\int_{|t|\le1/2}|f|\le\eps\int_{|t|\le1}|f|$. For even powers`
New: `such that $\int_{|t|\le1/2}|f|\le\eps\int_{|t|\le1}|f|$; namely $f(t)=g(t/2)$ with a polynomial $g$ from that theorem for the exponent $1$ and the set $\frac14<|t|<\frac12$, whose integer frequencies have gaps at least $2$. For even powers`

### I5 (MINOR): the computed quantity in Remark 9.3

The script frees all integers in [−δp, p + δp]; the end points have distance δp + 1/2 from S.

Old: `Suppose now that all integers at distance at most $\delta p$ from $S$ are removed from $\Lambda$,`
New: `Suppose now that all integers in $[-\delta p,p+\delta p]$ are removed from $\Lambda$,`

### I6 (MINOR, scripts)

The first lines of `code/free_points.py` and `code/cleared_zones.py` say "the remark on critical chains (Section 8)". It is Remark 9.3. Replace `Evidence for the remark on critical chains (Section 8).` by `Evidence for Remark 9.3.` in both files.

## 3. The companion paper, version 4

I compared all changed passages with the statements of the new paper.

- Correct as printed: exponent 3 in "Known results" (Corollary 1.2; C(Δ) = c(Δ)/Δ); order log N of L_N(1) (Theorem 1.7, Theorem 1.2 (b)); the two sentences after Tables 1 and 4 on configurations with almost constant argument; the case after Question 9.1 (Corollary 1.6 (a)); the discussion after Question 9.4: in (a) two maximal runs in one coset are always separated by an element of the other coset, so after the removal of the long runs condition (1.5) is empty for K large; in (b) one gap ≥ 1 + η among K + 1 consecutive elements gives span ≥ K + η; the last paragraph on L_N(1); the reworded Remarks 6.10 and 7.7 (no change of content). No theorem, proof or table is changed.
- **Same overclaim as I1** in three places. Replacements (`fixes_mps_inequality.diff`):
  1. Abstract. Old: `for all frequencies if the coefficients lie in a half-plane, and for all coefficients if` New: `for all frequencies if the arguments of the coefficients lie in a fixed arc of length less than $\pi$, and for all coefficients if`
  2. Introduction. Old: `for all $1$-separated sets if the coefficients lie in a half-plane, in particular for $a_j=1$,` New: `for all $1$-separated sets if the arguments of the coefficients lie in a fixed arc of length less than $\pi$, in particular for $a_j=1$,`
  3. After Question 9.2. Old: `For coefficients in a half-plane, in particular for $a=(1,\dots,1)$, the answer is positive by` New: `If the arguments of the coefficients lie in a fixed arc of length less than $\pi$, in particular for $a=(1,\dots,1)$, the answer is positive by`
- The sheet of N138 has the same phrase ("for all coefficients in a common half-plane"); it needs the same correction.
- Not a changed passage: a file name with internal jargon is visible in the text (`constants_blind_C.py`, Remark 7.6).

## 4. Citations, data, scripts, form

- Opened and compared: JKS Theorem 1.1 (iii) (T ≥ 72, constant 1/122, weights 1/(k+1)) and its remark that T = 1 is open; JKSW Theorem 1.5, the text after it, and "its validity for T = 1/γ is an open question"; JS Section 2.2 (Proposition 2.4), Theorem 4.2 (δ^{15/2}) with the sentence on δ^{7+η}, Section 5, Questions 2 and 3; Kahane, Théorème 4 (separated sequences, upper density, every longer interval) and Lemme 6; Bonami–Révész Theorem 5; Weber Theorem 1. The hypotheses agree with their use. Theorems 1.2 (b), D, H and Question 9.3 of the companion: numbers, hypotheses and constants agree with the quotations.
- Bibliographic data agree with Crossref for BR, HL, In1, In2, JKS, JKSW, JS, Ka, MPS, We. Av, Ko and Na are not in Crossref; the data agree with the usual references (for Av also with Olevskii–Ulanovskii, Univ. Lecture Ser. 65).
- Search for missed earlier work (arXiv and web, December 2026): nothing on the case Δ = 1 beyond the cited papers. A recent preprint (arXiv:2610.14981) applies the inequality of [JKS] to homomorphisms of the Wiener algebra; it does not touch the critical length.
- The two scripts of the paper reproduce their output files exactly; the numbers in Remark 9.3 are rounded correctly.
- Own tests: Lemma 5.1 on 12 random sets (the relations hold up to rounding, C_0 ≤ 11 for K ≤ 3); Proposition 6.1 on 6 runs; Lemma 2.6 on 300 sets (largest sum 1.97 < 2); Theorem 1.7 on 200 examples.
- Form: author line, `pdfauthor`, acknowledgment as required; no internal jargon; three runs of pdflatex without warnings, no overfull lines.

## 5. The final versions of 06:12 PT

`main.tex` md5 `ce163593cbfa70fa2cc21dce4a97a8a0`, companion md5 `619ac8a62f85a515aa32962bdaf48f16`. I compared both with the audited versions line by line. All fixes are applied, and nothing else is changed except for the points that `STATUS.md` lists. These are correct:

- "on intervals of every length that are centred at 0" and the example λ_j = j, a_j = 1 on [1/4, 3/4]: there |Σ e(jt)| ≤ 1/|sin πt| ≤ √2, so the integral is at most 0.71 for all N.
- "Real coefficients of both signs satisfy the hypothesis with ω = i, but then the right-hand side is 0": correct, and by Remark 9.1 this is the whole question.
- The explicit L² bound is quoted from [JS, Section 2.3]: better than my reference to the corollary, because the constant is in its proof.
- The scale change in the sentence on [BR, Theorem 5] is right.

## 6. Optional: a positive answer to Question 9.2

**Theorem.** There is an absolute constant c > 0 such that (1.1) holds for all n, all complex a_j and the chains Λ_n of Question 9.2 (runs {2^i, …, 2^{i+1} − 2} + θ_i, θ_i = 0 for even i, 1/2 for odd i). The proof uses only that θ_i = 1/2 never holds for two consecutive i.

This is the case that the paper calls the simplest one it cannot decide, and the companion calls it the first open case. `optional_chains.diff` applies to the final `main.tex` (md5 `ce163593…`) and gives a version with 18 pages (md5 `7974bca6b6e703ca0639e5c3f55a17ca`), three runs without warnings. It adds Theorem 1.9 and the new Section 9 with the complete proof, replaces Question 9.2 by the question for all 1-separated subsets of Z ∪ (1/2 + Z), and removes Remark 9.3 (the plan), which is then obsolete, together with the two scripts in `code/`. The numbers of the other statements stay the same up to Section 8; the old Section 9 becomes Section 10. `optional_chains_mps_inequality.diff` changes three sentences of the companion.

**Why the obstacle of the paper disappears.** For the jump 1/2 the functions Ψ_λ still exist, but the norm of b ↦ Σ b_λΨ_λ from ℓ² to L²(I) grows with the length of the run, since |Q| behaves like (distance to the junction)^{−1/2}. This exponent is critical for L² only. The proof uses three changes:

1. Families of numbers on Λ are measured in ℓ² of each dyadic block with the weight D^{−1/4}, where D is the relative distance to the ends of the block. The numbers u_λ/r(λ) have bounded norm.
2. The pieces p_i = Σ_{λ∈Γ_i} β_λΨ_λ satisfy |p_i| ≤ C and ‖p_i‖_3 ≤ C2^{−i/3} (weighted discrete Hilbert transform and the Hausdorff–Young inequality). The damping factors satisfy ‖G_i − 1‖_3 ≤ Cε2^{−i/3} (theorem of M. Riesz). Hölder's inequality with three functions in L³ bounds the errors in the weighted norm by Cε.
3. The errors are small in this norm, not at every single frequency. So they are removed by iteration. The result is a bounded F with F̂(λ) = u_λ/r(λ) exactly.

**Points for the second check:** Lemma 9.2 (bounds of Q; the factors ρ_j of higher blocks are not close to 1, only their ratios are controlled, and they cost the factor 2^{(i−m)/3}); (9.8) and (9.9) (weighted Hilbert transform); in 9.2 the pairings between neighbouring runs; in 9.4 the replacement of p_i by p_{i,m} for i ≤ m − 2.

**Test** (`check_chains.txt`): for n = 11 the constants in |p_i| ≤ C, ‖p_i‖_3 ≤ C2^{−i/3} and in (9.8) stay below 1.1 for i = 1, …, 9, while 2^{i/2}‖p_i‖_2 grows from 1.08 to 1.60. The iteration of the proof with ε = 0.7 contracts with a factor at most 0.28 for n = 4, …, 10 (N up to 2036) and four choices of u; max |F| grows slowly from 4.1 to 5.9, with decreasing steps for n of the same parity.
