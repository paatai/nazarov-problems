Curated by Paata Ivanisvili

# Paper audit 2 — `paper/reverse-jensen-gauge/main.tex` (problem N174)

Monday 21 December 2026, started 17:42 PT; first complete version 17:59 PT.

| File | md5 |
|---|---|
| `main.tex`, version read (draft 1, 17:35 PT) | 7a714d8723ae8629c78480ed009b0404 |
| `main.tex`, on disk at 18:06 PT (unchanged, Section 6) | 7a714d8723ae8629c78480ed009b0404 |

## 0. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.**

Every theorem, lemma and remark is correct as printed, except for two missing hypotheses in Remark 3.3 (M4). All proofs are complete. The abstract and the introduction claim nothing beyond the theorems. The most important fix is the credit for Lemma 5.1 (M1): the source itself attributes this fact to Hansen and Netuka.

## 1. My own derivation, and comparison

I read the draft once and then derived the main inequality again from the statements. I used a different argument, without a supermartingale.

*Claim.* Let U be any nonnegative kernel with the hypotheses (18), (19), (20) of Proposition 3.2. Then Σ_{k≥0} U^k 1(x) ≤ exp(∫ψ dπ).

*Proof.* The left side is 1 plus the total mass of all chains x → z_1 → … → z_k, k ≥ 1, with weight U(x,dz_1)U(z_1,dz_2)…U(z_{k−1},dz_k).
Let m_j = min_{i≥j} ξ(z_i). Cut the chain after every j < k with m_{j+1} > m_j + δ.
- At a cut, ξ(z_j) = m_j and ξ(z_{j+1}) ≥ m_{j+1} > ξ(z_j) + δ. So by (19) the factor is at most π(dz_{j+1}). The first factor is at most π(dz_1) by (18).
- In a block z_a, …, z_b without cuts, m_b ≤ m_a + (b−a)δ ≤ ξ(z_a) + (b−a)δ, and ξ(z_b) = m_b. So 1 ≤ ∏ e^{λδ} e^{−λ(ξ(z_{i+1})−ξ(z_i))}. The block is therefore bounded by π(dz_a) followed by steps of Ũ(w,dz) = e^{λδ} e^{−λ(ξ(z)−ξ(w))} U(w,dz).
- The last points v_1, …, v_l of the blocks satisfy ξ(v_1) < … < ξ(v_l).

Let σ = Σ_p π Ũ^p. Its mass is ∫ Σ_p Ũ^p 1 dπ ≤ ∫ψ dπ, since ψ dominates the minimal solution of 1 + Ũψ ≤ ψ by (20). By symmetry in v_1, …, v_l the sum over all chains is at most Σ_l σ(E_0)^l/l!. ∎

*Comparison.* For a process, Kac's formula says that the left side is E_x[e^{A_ζ}]. The bound is the same number exp(∫ψ dπ) as in Proposition 3.2, so the supermartingale loses nothing against the count of chains. The derivation also confirms the sentence in Section 1.3 that the argument of the source can be adapted to Theorem 3. The two inputs (forgetting beyond a small threshold δ, which needs the metrization; Cauchy–Schwarz for ∫ψ dπ) are the same as in the paper.
For the supermartingale I checked separately that the drift of e^{A}Φ(Z) is e^{A}(Φ−Ψ) dA ≤ 0.

## 2. Statements and proofs, line by line

| Statement | Result | What was checked |
|---|---|---|
| Theorem 1 | correct | (5)–(8) agree with the objects in the proof of Theorem 3 (E_0 = Ω∖{x,y}, λ = 1/2, ν = ψπ); hypotheses of Theorem 2 in Section 5.5: finiteness off the diagonal also for α = n = 2 (Harnack, Ω∖{y} connected), G(y,y) = ∞ because n ≥ α |
| Theorem 2(a) | correct | 𝔪{h=∞} = 0, formula (27), isometry (28), limits h of c_jG(·,y_j) |
| Theorem 2(b) | correct | {t<τ_V} ∈ F_t; X_t ∈ V for all t < τ_V; h·U_V = T_V·h; the quasi-metric is used only for the upper bound, the norm only for U_V; valid for all h of the theorem, not only for G(·,y) |
| Theorem 3 | correct | μ{d(x,·)=0} = 0 and hence U(w,{d(x,·)=0}) = 0 for all w; direction of the triangle inequality for non-symmetric d; D ≥ (1−γ^{−2/β})D(x,z); constant C_0 recomputed |
| Theorem 4 | correct | all formulas verified in exact arithmetic (Section 3) |
| (15), Lemma 2.1 | correct | type (A2) by the time change; product rule with values at ζ; localization at A ≥ n; Fatou; start at a point with Ψ = ∞ > Φ |
| Lemma 3.1 | correct | atoms are covered, since the n+1 sets are disjoint |
| Proposition 3.2 | correct | both choices in the infimum; (19) is used beyond the level s + δ ≥ ξ(w) + δ; λ = 0 and infinite π are allowed |
| Remark 3.3 | correct, hypotheses incomplete (M4) | iteration of 1+UΨ ≤ Ψ |
| Lemma 4.1 | correct | induction with p = 0 and p = N−1; analytic sets |
| Remark 4.2, (14) | correct | induction on k |
| Section 5.1, transience | correct | new short argument, checked step by step; the definition of transience and the statement on the transform agree with the text of Getoor–Glover (Sections 1 and 5, Proposition 5.1) |
| Lemma 5.1 | correct, credit missing (M1) | symmetry group of the 4-cycle; division by ϱ(u,y)ϱ(v,y)ϱ(w,y) |
| Lemma 7.1, second proof, last paragraph | correct | all four steps; geometric mean of martingales; value γ(1−1/N) ≥ 1 |

**Scope (rule: proved by both earlier checks).** Theorems 1–4 are covered by the hostile audit and by the blind reconstruction of the target. Four points need a word.
- *Remark 3.3 (kernels, Riesz kernels with 2 < α < n)* is on the sheet and passed the hostile audit, but the blind reconstruction did not prove it: its Remark (v) in Section 2 says that its method does not work for kernels that do not belong to a process. The derivation in Section 1 above is an independent complete proof for arbitrary kernels, so the remark can stay.
- *Theorem 2(b) for general h.* The blind report states it for h = G(·,y). Its Section 3.6 gives the inputs (3.1)–(3.3) for the general h, and its Section 4 uses only these.
- *Section 7* comes from the blind report, and the hostile audit did not see it. I checked every step, including the last paragraph, and tested the steps exactly (Section 3). It is correct.
- *Section 5.1, transience.* This argument is new in the paper, as STATUS.md says. It only connects the setting with the hypotheses of a reference. It is correct.

## 3. Computations (`code_audit2/`)

Linear algebra is exact (fractions). Norm bounds are certified by an exact LDLᵀ factorization of ρ²M − UᵀMU. Only powers, logarithms and exponentials use 60 digits.

- `chain_tests.py`, seeds 2 and 3, 250 trials each (`run_seed2.txt`, `run_seed3.txt`): **no violation.** Chains with 3–7 states, rates between 2^{−6} and 2^7; norms 0.1, 0.5, 0.9, 0.99, 0.999.
  - A: non-symmetric chains, random reference measure, non-symmetric d, equality or strict inequality in (12). All 2529 starting points: D^β ≤ d ≤ K²D^β, (18), (19), (20) with equality, Φ ≤ Ψ, gauge ≤ Φ, Φ(x) ≤ e^{Π(−∞)}, ∫ψdπ ≤ C_0∫dμ/d, and the drift of M.
  - B: symmetric chains with a random modifier m: Lemma 5.1 and (1.9) exactly, then the same list.
  - C: random sets V, with the norm of T_V only: 1818 cases, 979 of them with ‖T‖ > 1.
  - S: Proposition 3.2 for arbitrary nonnegative matrices U that need not belong to a process, with the smallest admissible π and ψ and random λ, δ (40028 checks of Φ ≤ Ψ; equality occurs).
  - Second proof: Lemma 7.1(c) as an exact identity at every state, Lemma 7.1(b), (32), the block step and the product.
- `example_check.py` (`example_check.txt`): Theorem 4 for L = 1,…,8, 12, 16, 24. Exact: G(·,y) = 1/Λ, formula (30), bounds (31), b/2 ≤ ‖T‖ ≤ 7b, the bound 5.9b for the stopped chain, mean ≤ 2b. A lower bound for every admissible κ, from the Ptolemy quotient, grows from 0.59 (L = 1) to 3.49 (L = 24).
- `own_chain_bound.py`: the bound of Section 1 for each of 82771 chains, exactly.

## 4. Citations

Data of all 21 entries were compared with the DOI registry, with arXiv or with the publisher; all are correct, apart from the missing publication data in M2. (The registry gives volume 79 for Doob 1957; the journal archive gives 85, as in the paper.)

| Source | Opened | Result |
|---|---|---|
| Frazier–Nazarov–Verbitsky | TeX source | quotation verbatim; numbers (1.7)–(1.10), Theorems 1.1, 1.2, 3.1, Lemmas 2.2, 2.4, Corollary 3.3 correct; description of the proof correct; hypotheses as used |
| Frazier–Verbitsky, uniform domains | TeX source | two-sided bound for the exit at a boundary point and the quotation correct; **published** (M2) |
| Frazier–Verbitsky 2017 | text | Lemma 3.4 there credits Hansen–Netuka for Lemma 5.1 of the paper |
| Kalton–Verbitsky 1999 | text | defines quasi-metric kernels, (1.6) and Section 3; not cited (M3) |
| Hansen–Netuka 2012 | preprint text | Proposition 8.1, Corollary 8.2: G(·,a) is a modifier (M1) |
| Getoor–Glover | text | class of processes, transience and transform as stated in Section 5.1 |
| Bogdan–Hansen–Jakubowski, Bogdan–Jakubowski–Sydor | text, TeX source | Theorem 3.2 and condition KqK ≤ (η+Q)K as described |
| Stummer–Sturm | text of the introduction | as described |
| Chung–Zhao; stable processes; Chung–Walsh | tables of contents only | Sections 2.2, 2.3, 5.1; 1.1, 2.4; Chapter 11 have the right subjects |
| Cranston–McConnell | first pages; proof as described later by one of the authors | level sets {h = 2^m}, as described |
| Dellacherie–Meyer | table of contents; secondary source | débuts are nos. IV.50–51; volume 29 correct |
| Doob, Khas'minskii, Frink, Heinonen, Kechris, Chen, Chen–Song, Fitzsimmons–Pitman, Grigor'yan–Verbitsky | registry data only | data correct; content not opened (Heinonen's Proposition 14.5 is quoted by the source with the same content) |

Search for earlier work: no probabilistic proof of (1.10) was found. The citation index lists 25 works that cite the source. None of the titles announces such a proof. Of the four papers from 2026 I opened the two that could matter (arXiv:2610.32821, on loop-erased random walk, and arXiv:2611.22870): both quote the inequality as a tool.

## 5. Issues with replacement texts

All are MINOR. Each old text occurs exactly once. All replacements together are in `code_audit2/fixes.diff` (made by `code_audit2/make_fixes.py`); the result compiles without warnings and without overfull lines, and it has 13 pages, the last one with two entries of the bibliography. Without the optional M6 it has 12 pages.

**M1 (credit for Lemma 5.1).** That d = h·h/G is a quasi-metric for h = G(·,y) is Proposition 8.1 and Corollary 8.2 of Hansen and Netuka. The source says so at the end of its Section 3, and Frazier–Verbitsky 2017 at Lemma 3.4. The paper cites only Ptolemy's inequality.
Old: ``The next lemma contains Ptolemy's inequality for quasi-metrics \cite[Lemma~2.2]{FNV}.``
New: ``The next lemma says that $h$ is itself a modifier of $G$ on $E_h$. For $h=G(\cdot,y)$ this is due to Hansen and Netuka \cite[Proposition~8.1 and Corollary~8.2]{HN}; see also the end of \cite[Section~3]{FNV} and \cite[Lemma~3.4]{FV17}. The proof uses Ptolemy's inequality for quasi-metrics \cite[Lemma~2.2]{FNV}, which we prove again.``
Insert before ``\bibitem{Hei}``: ``\bibitem{HN} W.~Hansen and I.~Netuka, \emph{On the Picard principle for $\Delta+\mu$}, Math. Z. \textbf{270} (2012), no.~3--4, 783--807.``

**M2 (publication data).** Old: ``in uniform domains}, arXiv:2011.04083 (2020).`` New: ``in uniform domains}, Pure Appl. Funct. Anal. \textbf{7} (2022), no.~3, 993--1024; arXiv:2011.04083.``

**M3 (credit for quasi-metric kernels).** In Section 1.3, old: ``The upper bound in \eqref{eq:FNV}, and hence (1.10), is due to Frazier, Nazarov and Verbitsky. They prove it``
New: ``Quasi-metric kernels were studied before by Kalton and Verbitsky \cite{KV}. The upper bound in \eqref{eq:FNV}, and hence (1.10), is due to Frazier, Nazarov and Verbitsky. They prove it``
Insert before ``\bibitem{Ke}``: ``\bibitem{KV} N.~J.~Kalton and I.~E.~Verbitsky, \emph{Nonlinear equations and weighted norm inequalities}, Trans. Amer. Math. Soc. \textbf{351} (1999), no.~9, 3441--3497.``

**M4 (hypotheses in Remark 3.3).** The definition (1) does not contain symmetry, which Lemma 5.1 uses, and ω is not introduced there.
Old: ``For a quasi-metrically modifiable Borel kernel $\mathcal K$ on a Lusin space, the kernel``
New: ``Let $\mathcal K$ be a symmetric, quasi-metrically modifiable Borel kernel with values in $(0,\infty]$ and $\omega$ a $\sigma$-finite measure on a Lusin space. Then the kernel``

**M5 (notation in Section 6).** The letter r is used for the rates r(u,v) and for the number r = L/(L+1).
Old: ``\sum_vr(u,v)(g(u)-g(v))+\Lambda\one_{\{u=y\}}g(u)$, where $r(u,v)$ are the rates.``
New: ``\sum_va(u,v)(g(u)-g(v))+\Lambda\one_{\{u=y\}}g(u)$, where $a(u,v)$ are the rates.``

**M6 (optional references: stable case, survey).** Old: ``Frazier and Verbitsky \cite{FV17,FV20}.`` New: ``Frazier and Verbitsky \cite{FV17,FV20,FV21}, the last one for $0<\alpha<2$; see also the survey \cite{F24}.``
Insert before ``\bibitem{Fr}``: ``\bibitem{FV21} M.~W.~Frazier and I.~E.~Verbitsky, \emph{Existence of the gauge for fractional Laplacian Schr\"odinger operators}, J. Geom. Anal. \textbf{31} (2021), no.~9, 9016--9044; arXiv:1802.07173.``
Insert before ``\bibitem{FNV}``: ``\bibitem{F24} M.~W.~Frazier, \emph{Positive solutions and estimates for the Poisson and Martin kernels for the time-independent Schr\"odinger equation}, La Matematica \textbf{3} (2024), no.~4, 1565--1587.``

**M7 (abstract).** One sentence speaks of a symmetric Green function and the next one says that symmetry is not needed.
Old: ``It needs neither symmetry nor a lower bound for the potential kernel, and it gives``
New: ``Its general form needs neither symmetry nor a lower bound for the potential kernel, and it gives``

**Writing.** Author line, acknowledgment sentence and metadata are as required. No undefined symbol, no undefined reference, no uncited entry, no repeated word, no overfull line. Nothing in the paper needs to be cut.

## 6. Frozen version

The freeze was announced for 17:52–17:56 PT. `main.tex` and `STATUS.md` did not change between 17:42 PT and the last check at 18:06 PT. So the version that I read is the version on disk (md5 7a714d8723ae8629c78480ed009b0404), and `diff` between the two is empty. `fixes.diff` was tested against this file with `patch -p1`. If a later version appears, run `code_audit2/make_fixes.py`; it stops if an old text does not occur exactly once.
