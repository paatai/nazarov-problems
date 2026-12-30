Curated by Paata Ivanisvili

# INTEGRATION: target `szego-all-weights` (problem N149), 29 December 2026, 21:14 PT

Checked by two blind reconstructions (level 1, without hints), a hostile audit (final, no fatal issue; D(3′) valid for every A), a third reading by the integrator, and a status panel (3 of 3 for solved). The paper is a draft; its two paper audits are pending.

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness`; (c) files; (d) notes for the three older papers; (e) what was not done.

## (a) `problems.yaml`, entry N149: new fields (progress full, result solved)

Unchanged: `id`, `slug`, `title`, `area`, `catalog_ids`, `source`, `source_short`, `year`, `literature_status: PARTIALLY SOLVED`, `solution_citation: ''`, `openness_file`. The list `status_refs` keeps its fifteen entries, and three are added at the end:

```yaml
  - label: S. A. Denisov, S. Kupin, J. Approx. Theory 139 (2006) — on the circle, for every weight a local nonnegative density (not computed) decides
    url: https://arxiv.org/abs/math/0404506
    locator: Lemma 2.2, Thm 2.3
  - label: C. I. Byrnes, A. Lindquist, S. V. Gusev, A. S. Matveev, IEEE Trans. Automat. Control 40 (1995) — rational covariance extensions with prescribed zeros; the minimizers on the circle and their recursion
    url: https://doi.org/10.1109/9.471206
    locator: main theorem; no sum rules
  - label: P. Yuditskii, Adv. Math. 323 (2018) — one of the authors of the source writes that only for the Chebyshev weights the criterion could be converted to explicit relations on the coefficients
    url: https://arxiv.org/abs/1505.00972
    locator: Section 1.2, p. 10 of the arXiv version
```

All other fields:

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved: the question is when the sum rule functional Λ_A(J) of a Jacobi matrix is finite, for a polynomial weight A ≥ 0. There is an exact condition on the coefficients for every A and all J, and the complete list of the weights for which it is ''the quadratic condition ⟨A(J_0)dj, dj⟩ < ∞ and dj ∈ ℓ^r'' with one exponent r, as in Simon''s conjecture. Not known is, for many weights, for example (x − √2)⁶ and (2 − x)⁴(2 + x)², a condition as explicit as Simon''s. The label was decided by three fresh readers, 3 of 3 (29 December 2026; catalog/recheck/panel_N149_A.md, panel_N149_B.md, panel_N149_C.md); it is a judgement call, because the source states a belief and no precise conjecture. Let 2k be the number of the zeros of A in [−2, 2], counted with multiplicity. Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0, each pair (q_{n+k}, p_{n+k+1}) is, up to an error in ℓ², a fixed continuous function Ψ_A of the k pairs before it, and, only if A(2)A(−2) = 0, one more series of nonnegative terms, computed from the same data, converges. Ψ_A comes from an extremal problem for measures with given moments and is described by algebraic equations. Its linear part at the free matrix is the quadratic condition of the source, for every A, also if A(2)A(−2) = 0. The literal counterpart of Simon''s conjecture, ''the quadratic condition and dj ∈ ℓ^r'' with one exponent r, is right for exactly four kinds of weights: A has in [−2, 2] no zeros; or only double zeros; or exactly the zeros 2 and −2, with equal multiplicities; or exactly one zero, at 2 or at −2, of multiplicity 4. Then r is the multiplicity plus 2. The second kind contains Theorem 6.4 of the source and a theorem of Kupin (2004), the third one answers a question of Kupin (2005) for the weights (4 − x²)^(2k+1/2), the fourth one, for example A = (2 − x)⁴, is new. On the circle there is an exact condition of the same kind for every nonnegative trigonometric polynomial as weight; its linear part is Simon''s quadratic condition. More explicit conditions on the line: if A(±2) ≠ 0 and all zeros of A in (−2, 2) have multiplicity 2 or 4, then Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶ and the quadratic condition holds with dj replaced by dj − B(dj), where B(dj) is an explicit quadratic expression of finite range; if there are double zeros as well, one condition in ℓ⁴ is added. For A = x⁴ this is p_n − 1, q_n ∈ ℓ⁶, q_{n−1} + 2q_n + q_{n+1} ∈ ℓ² and p_n + 2p_{n+1} + p_{n+2} − 4 + q_n²/2 ∈ ℓ². If A(±2) ≠ 0 and dj ∈ ℓ⁶, there is a condition of this kind for zeros of every multiplicity. For every A: if dj ∈ ℓ⁴, the functional is finite if and only if the quadratic condition holds; if the first differences of p_n and q_n are in ℓ², the condition is 2(p_n − 1) ± q_n ∈ ℓ^(μ± + 2), where μ± is the multiplicity of ±2 as a zero of A; if the coefficients are of bounded variation modulo a period, it is a sum over the gaps and the band edges of the local periodic matrices. On the circle, Lukic''s modification of Simon''s conjecture (a decomposition of the Verblunsky coefficients into pieces that oscillate at the critical points) is true whenever all critical points have multiplicity at most 2, and for all multiplicities if the coefficients are in ℓ⁶; Simon''s conjecture itself is true for one critical point of any order and for the vertices of a regular polygon with equal multiplicities. If multiplicity 3 is allowed, the decomposition is in general neither sufficient (Yan 2026, preprint) nor necessary, also for Jacobi matrices with spectrum [−2, 2], for example for A = (x − √2)⁶ and for A = (2 − x)²(x − 1)⁴. Known before: that for every A some local nonnegative density decides (Nazarov, Peherstorfer, Volberg and Yuditskii; Denisov and Kupin 2006 on the circle), without a description of it; A = U_l² (Theorem 6.4 of the source) and A = (4 − x²)² with compact J − J₀ (Kupin 2004); on the circle the case that the multiplicities add up to at most 2 (Simon; Simon and Zlatoš 2005) and conditional or one-sided results (Yan 2018, Golinskii and Zlatoš 2007, Lukic 2013, Du 2023, Breuer, Simon and Zeitouni 2018); the minimizers are known in systems theory (Byrnes, Georgiou, Gusev, Lindquist, Matveev). New as far as we can tell. Not known: conditions as explicit as for x⁴ for all J if A has a zero of multiplicity at least 6 in (−2, 2), or if A vanishes at 2 or −2, has a zero of multiplicity at least 4 in [−2, 2] and is not one of the four kinds above; whether for some of these weights the quadratic condition and several ℓ^p conditions for filtered sequences suffice; whether the second series can be omitted if A(2)A(−2) = 0; Kupin''s weights (4 − x²)^(m−1/2) with even m for general J (these A are negative outside [−2, 2] and not in the source)'
  papers:
  - szego-all-weights
  - jacobi-higher-order-szego
  - jacobi-higher-order-szego-2
  - simon-one-critical-point
  target: szego-all-weights
  progress: full
  result: solved
  short_title: 'Jacobi counterpart of Simon''s higher-order Szegő conjecture: an exact condition for every polynomial weight, with the quadratic condition as its linear part (not explicit for many weights), and all weights for which the quadratic condition and one ℓ^r condition suffice'
  keywords:
  - Jacobi matrices
  - sum rules
  - higher-order Szegő theorem
  - exact condition for every weight
  - Simon's conjecture
  - Lukic's conjecture
  - Killip–Simon theorem
  - entropy minimizers
  - moment problem
  - rational covariance extension
  - Boole's identity
  - block Jacobi matrices
  - discrete Schrödinger operators
  - Lyapunov exponent
  - orthogonal polynomials on the unit circle
  - Verblunsky coefficients
  - Schur parameters
  - Geronimus relations
  - one critical point
  - Zakharov–Shabat system
  - Korteweg–de Vries equation
  recorded: '2026-12-29 HH:MM PT'
  recorded_commit: '(commit)'
```

The reservation (second sentence after "solved") must not be cut off in short versions of the text: all three readers of the panel made it a condition. The `short_title` contains it in the words "not explicit for many weights". (The yaml text was checked with a parser.)

## (b) `catalog/openness/E2_approx_fourier.md`, block P028-Q1: one line at the end

- Update 2026-12-29 (second one; literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 19–21; `targets/szego-all-weights/AUDIT.md`; `paper/szego-all-weights`, draft): for every polynomial A ≥ 0 and all J of the source's class there is an exact condition for Λ_A(J) < ∞: p_n → 1, q_n → 0, the pairs (q_n, p_(n+1)) satisfy a recursion given by algebraic equations up to an error in ℓ², and, only if A(2)A(−2) = 0, one more series of nonnegative terms converges; the linear part of the recursion is ⟨A(J₀)dj, dj⟩ < ∞. "Quadratic condition and dj ∈ ℓ^r" (one exponent r) is an exact condition if and only if A has in [−2, 2] no zeros, or only double zeros, or exactly the zeros ±2 with equal multiplicities, or exactly one zero, at 2 or −2, of multiplicity 4. The same kind of condition holds on the circle for every nonnegative trigonometric polynomial. Not known: for many weights, for example (x − √2)⁶ and (2 − x)⁴(2 + x)², a condition as explicit as Simon's; conditions with several exponents (Lukic's form of 2013) are not excluded; whether the second series can be omitted. Our progress: solved, by a panel of three readers (3 of 3); a judgement call, because the source states a belief and no precise conjecture. A search on 29 December 2026 (arXiv, OpenAlex, the works that cite Denisov–Kupin, Breuer–Simon–Zeitouni and Lukic) found none of these results; related in systems theory: Byrnes, Lindquist, Gusev, Matveev (1995), Byrnes, Georgiou, Lindquist (2001), Karlsson, Lindquist, Ringh (2016).

## (c) Files (paths of the repository; here in `integration/n149/`)

| File | State | md5 |
|---|---|---|
| `problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.tex` | final, header "solved"; 25 pages; starts from the file on the branch (md5 892eb96b…, unchanged at 6803ee8d2) | a412042bace62804bee676311ceb08d0 |
| `problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.pdf` | changed | d8eace5c388bc75c951a6402caa3a394 |
| `header_solved.tex` | the header block of the sheet (not for the repository) | fdea69b8c46410cfc5269288a8e49a6e |
| `paper/szego-all-weights/main.tex` | new, draft, 26 pages | f33475cda70a1d417f528645021ad6aa |
| `paper/szego-all-weights/main.pdf`, `STATUS.md`, `code/` | new | f48548f7e0df8dbe64efe78f7954e551 (pdf) |
| `targets/szego-all-weights/AUDIT.md`, `INTEGRATION.md` | new | |

To be copied by the coordinator: `EX/panels/panel_A_N149.md`, `panel_B_N149.md`, `panel_C_N149.md` to `catalog/recheck/panel_N149_A.md`, `panel_N149_B.md`, `panel_N149_C.md` (the sheet names these files). Into `targets/szego-all-weights/`: `n149_blind_reconstruction_1.md` as `blind_reconstruction_1.md`, `n149_blind_reconstruction_2.md` as `blind_reconstruction_2.md`, `n149_blind_reconstruction_2_code/` as `code_blind_2/`, `n149_audit_hostile_A.md` as `audit_hostile_A.md`, `n149_audit_code/` as `code_audit_A/`.

## (d) Notes for the three older papers (texts only, nothing was changed there)

All three papers are final. Their theorems stay correct. Some sentences in the sections on open questions are out of date. I propose one dated note in each place and one new reference; no theorem, proof or number changes.

New reference in all three papers (key `IV`):

```latex
\bibitem{IV}
Curated by Paata Ivanisvili, \emph{An exact higher-order Szeg\H{o} condition for every polynomial weight}, companion paper, 2026 (\path{paper/szego-all-weights/main.pdf} in the same repository).
```

**[I] `paper/jacobi-higher-order-szego`** (version 1.1 → 1.2; `\date` line).

At the end of Section 1.6 "What is open":

```latex
\emph{Note added in version~1.2 (29 December 2026).} An exact condition for $\Lambda_A(J)<\infty$ is now known for every $A$ and all $J\in\cJ$: the pairs $(q_n,p_{n+1})$ satisfy a certain recursion up to an error in $\ell^2$, and if $A(2)A(-2)=0$, one more series converges \cite[Theorem~1.2]{IV}. The linear part of the recursion is \eqref{eq:r2}. For many weights this condition is not explicit. All $A$ for which ``\eqref{eq:r2} and $\ddj\in\ell^r$'' is an exact condition are listed in \cite[Theorem~1.5]{IV}.
```

At the beginning of Section 10 "Comments and open questions", after the note of version 1.1:

```latex
\emph{Note added in version~1.2 (29 December 2026).} For items~1, 3 and~4 see also the note in Section~\ref{ss:open}. The question at the end of item~3 has the answer yes for $N=1$ \cite[Theorem~1.2]{III} and no for $N\ge2$ \cite[Theorem~1.5]{IV}. In item~4 the condition for one zero at $2$ or $-2$ of multiplicity $4$ is \eqref{eq:r2} and $\ddj\in\ell^6$ \cite[Theorem~1.6]{IV}.
```

The references of [I] and of [II] do not contain [III]. For these notes the entry has to be added in both papers:

```latex
\bibitem{III}
Curated by Paata Ivanisvili, \emph{Simon's higher-order Szeg\H{o} conjecture for one critical point of any order, and its Jacobi counterpart at the ends of the spectrum}, companion paper, 2026 (\path{paper/simon-one-critical-point/main.pdf} in the same repository).
```

**[II] `paper/jacobi-higher-order-szego-2`**, at the end of Section 1.7 "What is open":

```latex
\emph{Note added in version~1.1 (29 December 2026).} For these weights an exact condition for all $J\in\cJ$ is now known \cite[Theorem~1.2]{IV}, and on the circle there is one for every weight \cite[Theorem~1.7]{IV}. They are less explicit than Theorems~\ref{thm:circle} and~\ref{thm:line}. Explicit conditions are not known in general; for zeros of multiplicity $4$ at $2$ or $-2$ only, and for zeros exactly at $\pm2$ with equal multiplicities, see \cite[Theorem~1.6]{IV} and \cite[Theorem~1.2]{III}.
```

**[III] `paper/simon-one-critical-point`**, at the end of Section 1.6 "What is open":

```latex
\emph{Note added in version~1.1 (29 December 2026).} In (2) the case $A=(2-y)^4$ is settled: the condition is $(S-1)^4\ddj\in\ell^2$ and $\ddj\in\ell^6$ \cite[Theorem~1.6]{IV}. An exact, but in general not explicit, condition for every $A$ and all $J\in\cJ$ is in \cite[Theorem~1.2]{IV}, and for every weight on the circle in \cite[Theorem~1.7]{IV}. This concerns (1), (2) and (4), but not (3).
```

After Proposition 11.2 the sentence "We do not know the condition for $A=(2-y)^4$." should get the addition "(See the note in Section~\ref{ss:open}.)".


## (e) What was not done

1. The two paper audits of `paper/szego-all-weights` (pending). Points for the auditors are in its `STATUS.md`.
2. No explicit constants (as agreed).
3. Not in the paper, but in the target folder: the closed formulas for one double zero (constructor, (9.4), (9.5)), the remark on the infimum of Λ_A as a potential (II.8, Remark 2), and the proofs of blind reconstruction 2 that avoid [I, Theorem 2], [I, Proposition 7.2] and [III, Proposition 11.2].
4. The files `problems.yaml`, `catalog/openness/*`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` and the three older papers were not edited.
5. The final print of the source was not seen. The numbers (A.41), (A.15), Theorem A.4, Theorem 1.5 and the two quotes from the introduction are from the page proofs (https://www.academia.edu/14016358/On_generalized_sum_rules_for_Jacobi_matrices); the introduction is the same in the author version of 1 July 2004, up to small changes of the wording. The word "the" in "related to this quadratic form the condition" is a proposal of the typesetter in the proofs, so the final print may differ there. Yuditskii is quoted from arXiv:1505.00972v1, p. 10.
