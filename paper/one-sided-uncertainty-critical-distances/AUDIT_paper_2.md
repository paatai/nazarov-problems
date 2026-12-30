Curated by Paata Ivanisvili

# N130, "A one-sided uncertainty principle for decay in distribution, III: critical distances at many scales" (version 0.96): paper audit, auditor 2

**Verdict: ACCEPT WITH FIXES** (0 fatal, 0 major, 2 minor, 6 cosmetic). All theorems, corollaries and lemmas are true as printed, and all proofs are complete. The fixes concern sentences of the introduction, one sketch in Section 9, one phrase in a proof and one reference.

main.tex md5 60f1a98e70b57309708b5712b4015df0, 23 pages. Started 12:01 PM PT, December 30, 2026, finished 12:21 PM PT, December 30, 2026. The report of auditor 1 was not opened.

## 1. Table of statements

"VALID" means: I derived the statement and every printed step of its proof again, with the printed hypotheses and constants. Numbers are those of the PDF.

| Place | Statement | Verdict | What was recomputed |
|---|---|---|---|
| Theorem 1.1 | removal of far parts, additive loss C_0(ωM)^{1/2} | VALID | Sections 3 to 5; order of the constants (Section 3.3 below) |
| Theorem 1.2 | uniqueness with n groups of critical scales | VALID | Section 7.2; losses, weak limit |
| Corollary 1.3 | at least M^μ/log²M critical scales | VALID | choice of the i_j, n = n_1+1, 3μ+s ≤ θ, 4μ ≤ θ; text after it |
| Theorem 1.4, Corollary 1.5 | long intervals | VALID | Section 8 |
| 1.1, 1.5 to 1.7 | history, open cases, ideas | VALID WITH FIX (Issues 1, 2, 3) | |
| Lemma 2.1 | Gabor transform | VALID | formula for f*, Gaussian tail e^{−2πd²} |
| Lemma 2.2 | polynomials, Remez | VALID | T_N(13/3) ≤ 11^N, 4A, kernel of the projection |
| Lemma 2.3 | Taylor polynomial, gain e^{−40N} | VALID | product q, number of factors, 3B−B(1+u)^{1/2}, 6πK, K = 8e^{41} |
| Lemma 2.4 | kernels k_+, k_0 | VALID | c_ν ≤ 3, π^{−2ν}, 44^N(4/100π)^ν, moments up to N |
| Lemma 2.5, (2.1), (2.2) | off-diagonal decay, cut-off a | VALID | regularization e^{εx}; second claim by f* |
| Proposition 3.1 | from the phase plane to F | VALID | all distances (≥ R/10), sums η+3e^{−2M}, η+5e^{−2M} |
| Proposition 4.1, (4.2)–(4.4) | positive frequencies | VALID | every 0 < T ≤ M and every L ≥ 1; 0.361, 320, 9.49, 12.57; sum 8.5 of 10 |
| (5.1)–(5.3) | constants and kernels of the scale j | VALID | V_0 ≥ 100ν, supports of the transforms, tails |
| Proposition 5.2, (5.4)–(5.8) | one polynomial in each variable, Σe_j ≤ ε_0 | VALID | 0.27C_5M in the window; 11√2 < 16, 11√8.05 < 32; choice of τ |
| (5.9), (5.10) | one polynomial at each scale | VALID | 100, 4408 ≤ 5000 |
| Proposition 5.3, (5.11)–(5.13) | neighbouring scales | VALID | near and far points; 22(1+\|x′\|/X_j); 4.5·2 = 9 |
| Proposition 5.1, (5.14) | m′ = min(m+N, M−40N) | VALID | 440^{3N}121^{2N} = e^{27.85N}; 683 ≤ 700 |
| Theorem 6.1 | removal of a group of scales | VALID | Section 3.1 below |
| Lemma 6.2 | cut-off θ, majorant Ω | VALID | both cases of Ω; tested for N_0 = 8 … 2000 |
| Lemmas 6.3, 6.4 | Jensen, Poisson integrals | VALID | factor e^{4πAη}; 3/γ′ |
| Lemma 6.5, (6.3) | small at most frequencies ⇒ small at all | VALID | periodization, mean of n_ξ, Hölder; Corollary B of [9] quoted correctly |
| Lemma 6.6 | most frequencies | VALID | contour, 4π+3/2 < 15, 109κ, 15.8κ, −2.03m |
| Lemmas 6.7, 6.8, 6.9 | all frequencies; none near 0; return | VALID | choice of C_7; y in Lemma 6.8; 75.3κ ≤ 80κ |
| Proposition 6.10, Lemmas 6.11, 6.12 | all columns | VALID | Section 3.1 below |
| Proposition 7.1, (7.2) | last step, weak convergence | VALID | σ, ε = 10^{−3}, Y = 4X, exponents −0.017M, −0.003M |
| Remark 7.2 | sets of infinite measure | VALID | ρ = 2^{q_1+h+2} |
| Lemma 8.1 | local Taylor polynomials | VALID | 32A², 4000πeA·max(2δ,1/M) |
| (8.1), (8.2), Lemma 8.2 | spectrum, grid, good points | VALID | number of predecessors 2^{j+1}−1 or 2^j; 5w ≤ (3m−1)L |
| (8.3)–(8.7), end of Section 8 | boxes and chains | VALID | 9, 4.29 ≤ 6, 4825 ≤ 5000, level 2M/5 |
| Remark 9.1 | necessity of a condition (sketch) | VALID WITH FIX (Issue 4) | Mehler kernel; n f_1(−n+τ) ≈ e^{−2πn\|τ\|} and \|Vf_1(−n,−n)\| ≈ 1.3/(1+2πn²) numerically |
| Remarks 9.2, 9.3, open questions | | VALID | exponent count n⁴ab < M |

## 2. Issues

All corrections together were tested (`fixes.py`): every old text occurs once; 23 pages, no undefined references, no number changes.

### Issue 1 (minor). Section 1.7, line 169: (Q1) and the quoted theorems

(Q1) is asked here for all M ≥ M(f) with an absolute constant c. [9, Theorem C] and [10, Theorem 1] are statements for a, b → ∞. They give (1+|E|)(1+|Σ|) ≥ cM with an absolute c if |E| and |Σ| tend to infinity with M; if one of the measures stays bounded, the constant that follows from them depends on f. (For a condition on the whole line the stronger form is true, too: Lemma 6.5 with ξ_* = 0 gives ‖f̂1_{R_−}‖ ≤ exp(C(1+|E|)(1+|Σ|))e^{−M/2}, and for f̂ = 0 on R_− one uses the integrability of log|f|/(1+x²).)

Old:
```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes \cite[Theorem~C]{SHARP}. If one of the two exceptional sets is an interval $(-a,0)$, then the answer is yes with a sharp constant \cite{SOU}.
```
New:
```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes for exceptional sets whose measures tend to infinity with $M$ \cite[Theorem~C]{SHARP}. The same is true, with a sharp constant, if one of the two exceptional sets is an interval $(-a,0)$ \cite{SOU}.
```

### Issue 2 (minor). Section 1.6, line 162: x and ξ are exchanged

The sentence speaks of the approximation at x ≈ −r and of a bound at all ξ. The next sentences explain the other case: the part of f̂ from x ≥ −2r, the half-plane for f̂ and the set Σ give the bound (4.1) for ξ ≈ −r and all x.

Old:
```latex
The polynomial approximation at $x\approx-r$ needs a bound for the density at all $\xi$, also at $\xi>0$, where nothing is known.
```
New:
```latex
The polynomial approximation at $\xi\approx-r$ needs a bound for the density at all $x$, also at $x>0$, where nothing is known.
```

### Issue 3 (cosmetic). Section 1.5, line 153

"(ii)" stands after Theorem 1.4, which has its own condition (ii); condition (ii) of Theorem 1.2 is meant.

Old:
```latex
because of the logarithms in (ii): products
```
New:
```latex
because of the logarithms in condition (ii) of Theorem~\ref{t:C}: products
```

### Issue 4 (cosmetic). Remark 9.1, line 844

With the printed bound the squares, integrated outside of the intervals, are only O(e^{−2M(1+c)}/n), and the sum over n diverges. The factor 1/n is there (the integral over t gives n^{−1}e^{−2πn|τ|}), and with it the next sentence is right.

Old:
```latex
$|f_1(-n+\tau)|\le C_\eta e^{-(2\pi-\eta)n|\tau|}$
```
New:
```latex
$|f_1(-n+\tau)|\le\frac{C_\eta}ne^{-(2\pi-\eta)n|\tau|}$
```

### Issue 5 (cosmetic, credit). Section 1.6, line 164

The main tool of [9] for the case of one whole-line condition is Theorem A there; Corollary B is a consequence of it.

Old:
```latex
It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}, which is also the main tool for the case in which one of the two conditions holds on the whole line.
```
New:
```latex
It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}. This is a consequence of \cite[Theorem~A]{SHARP}, which is the main tool for the case in which one of the two conditions holds on the whole line.
```

### Issue 6 (cosmetic). Proof of Proposition 5.2, Step 5, line 386

"smaller than every power of e^{N/10}" is not what is meant. Needed: 40.8N+N/10 < 41N and −39.975N+N/10 < −39N.

Old:
```latex
By \eqref{eq:N}, and since $\ell^2$ is smaller than every power of $e^{N/10}$, this is at most $\frac12\eps_0$ for large $M$.
```
New:
```latex
By \eqref{eq:N}, and since every fixed multiple of $\ell^2$ is at most $e^{N/10}$ for large $M$, this is at most $\frac12\eps_0$.
```

### Issue 7 (cosmetic). English, lines 131, 153, 156

Old:
```latex
Another case are \emph{critical chains}: suppose
```
New:
```latex
Another case is that of \emph{critical chains}: suppose
```

Old:
```latex
Left are the functions for which, for all large $M$, the critical scales are so many that they cannot be covered as in Theorem~\ref{t:C}.
```
New:
```latex
What is left are the functions for which, for all large $M$, there are too many critical scales to cover them as in Theorem~\ref{t:C}.
```

Old:
```latex
Let $x$ be of the size $-r$, $r\ge r_0$.
```
New:
```latex
Let $x\approx-r$ with $r\ge r_0$.
```

Old:
```latex
for $\xi$ of the size $-r$ and $|x|\le8r$
```
New:
```latex
for $\xi\approx-r$ and $|x|\le8r$
```

### Issue 8 (cosmetic). Reference [3]

The article has been accepted by Amer. J. Math. with a longer title (journal page and page of the author, seen today); part I of this work already has this entry.

Old:
```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions decreasing rapidly on a half-line}, arXiv:2310.20188 (2023).
```
New:
```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions and distributions decreasing rapidly on a half-line}, Amer. J. Math., to appear; arXiv:2310.20188 (there with the title \emph{Spectral clumping for functions decreasing rapidly on a half-line}).
```

## 3. Points of special care (own derivations)

**3.1 Theorem 6.1 (removal of a group of scales): true as printed, proof complete.** The steps that decide it:
1. *Pieces.* θ_Yf = ΣP_i + θ_{X_{J+1}}f; columns without mass of E and the last piece are ≤ e^{−m} together, (6.6). At most J+1 ≤ 2J columns remain, and Σa_k ≤ 2a.
2. *One column.* In Lemma 6.6 the contour goes down with the slope γ = λ/30. The growth e^{4πXη} of ĝ and the exponent ½·3Xη of D_1 give e^{15Xη} = e^{15u+λX|s|/2} against the decay e^{−λX|s|} of the transform of χ_X. For |s| > R_X the factor e^{−N_0} with N_0 ≥ 8m wins (exponent −2.03m). The frequencies in [−S_X/4,∞), where nothing is known, enter only with 1.1m·24η/(πS_X) ≤ ½Xη; this is why S_X = 400κm/X.
3. *Bookkeeping.* u_k is the smallest number for which the exceptional frequencies have measure ≤ y_*. The minimum exists (the sets A_u increase to A_{u′} for u ↓ u′). If u_k > 1, then ∫D decreases by at least γu_ky_*/3; as ∫D_0 ≤ mb, Σu_k ≤ 2J+3ε_1m/(γκ²). With ε_1³ = κ²Jab/m both main terms are equal to (κ²Jabm²)^{1/3}; so the loss is C(κJ+ε_1m), and not more for more columns.
4. *Induction.* From column k to k+1: g⁺ = g_{(k)}−P_{(k)}−R; Jensen at the depth y_k gives e^{4πu_k/γ+3u_k}, and 4π+3γ ≤ 14 fits to the factor 7u_k/γ in τ_k. The region moves from ξ < −S_X/4 to ξ < −S_{X⁺}/4 because S_{X⁺} ≥ 2S_X.
5. *Return.* 4πX_{(k)}H_{k−1} ≤ (2π/γ)Σ_{j<k}u_j ≤ log(τ_{k−1}/τ_0), since X_{(k)} ≤ 2^{−(k−j)}X_{(j)}. So the way back to the real axis costs no more than what is already counted.
6. *New in this version.* Y ≥ M is enough: M(κa/Y)^{1/2} ≤ (κaM)^{1/2} ≤ κ^{2/3}(aM²)^{1/3} ≤ CL, because a ≤ M by (6.1) and b, J ≥ 1. One θ for both levels: 8m′ ≤ 8M ≤ N_0 and N_0 ≤ 8M+1 ≤ 9(M−CL) for small c_6. In the second step Σ ⊂ (−2^JY,0) is used, in the first one E.
Section 6 of `../one-sided-distribution-3/constructor_A.md` and Step T of `constructor_5_v2.md` have the same steps; the differences (J+1 columns, ε_1 not constant, start with τ_0 = 4e^{−m}) are carried out correctly.

**3.2 The window ends at C_0M, and there is no condition on the tails: correct.** The upper end is used at three places only: in Proposition 4.1 for pairs in one short interval (product ≤ C_4M/20) and near η (≤ 0.104C_4M), and in Step 3 of Proposition 5.2 (≤ 0.27C_5M). Proposition 4.1 holds for every L with the depth T = (ωM/L)^{1/2}/5; the maximal function makes it possible that t = T/|ξ| depends on ξ. So one application covers all scales, (5.5), (5.6). In Section 5 all errors are proportional to σ_j or to integrals over the strips I_j^{(2)}, which overlap at most twice; the crosses Z_j do not disturb the comparison, because near points of D_j lie in Z_j ∩ Z_{j+1}.

**3.3 Order of the constants: no circle.** C_2 (from φ_1), C_3 (Lemma 2.3, about 10^{20}), C_4 ≥ max(C_2,320), C_5 = max(2·10⁴,C_4), then C_0 (N ≤ 40C_3k ≤ M/1000, C_0 ≥ C_5, C_0 ≥ 1600C_3+9), then c_0 = 1/(64C_0²); separately C_A, C_7, c_8, C_8, c_6, C_6; δ_1 = δ(4), then C_1. "M large" depends only on these. Theorem 1.1 says something only for ω < M/C_0²; for larger ω (1.7) is trivial.

**3.4 The gain.** E(r) ≤ e^{−2m} is used through the weight e^{−B(1+|ξ|/X)^{1/2}} with B ≥ 20k against the bound e^{11k√L} for ξ ≤ LX_j. The loss 440^{3N}121^{2N} ≤ e^{28N} is smaller than the gain e^{−39N}, and it occurs once, because P_j and P_{j+1} are both compared with the density (Proposition 5.3). The kernel k_{j+1} reproduces polynomials of degree ≤ N; the tails with polynomial weight are e^{−3.5M}.

**3.5 The groups (Section 7.2).** With q = q_l+1 in (A) no point |x| ≥ 2^q of the present sets lies at a critical scale; J_l = q_l−p_l+h+2 is the right number; groups that are close to each other do no harm, because every step only makes the sets smaller. Losses M/8+M/8. The operators are self-adjoint contractions, and 1−T_i sees φ or its transform only on (−∞,−M/2); 4n+2 ≤ CM^{1/4}.

**3.6 Tests.** `tests.py` (constants; kernels; Ω and the transforms of χ_X, χ_X°; (4.4) for the worst clusters, ratio ≤ 0.85; the Plancherel identity in Step 4 of Section 4; w and its transform; counts of Section 8) and `remark_9_1.py`. I did not open `check_constants.py`.

## 4. Quoted results, comparison with the sources, credits

| Quotation | Result |
|---|---|
| [9, Corollary B], [9, Theorem C] (`paper/semi-one-sided-sharp`) | opened. Corollary B is quoted correctly. Theorem C: Issue 1 |
| [8, Theorem 1.2], [8, Section 1.3] (`paper/one-sided-uncertainty-square-root`) | opened, correct. (Q1) there is asked along sequences a, b → ∞; the form here is slightly stronger (Issue 1) |
| [10] (`paper/distributional-uncertainty-tail`), [6], [7] | opened, correct up to Issue 1 |
| [3] Malman | opened (arXiv); Issue 8 |
| [5] Nazarov 1993 | not opened (the archive and the journal page did not answer); the statements agree with the quotations in the two final papers [7], [8] |
| [1, Section 5.1] Remez, [2] Lev–Olevskii, [4] Morgan | not opened; bibliographic data agree with Crossref; the inequality of Remez is used in its usual form |

Sources of the target: Theorem 1.1 = Theorem P with a shorter window and without the condition on X; Theorem 1.2 = Theorem Q with log⁴ in place of log⁵ and without the condition on X; Corollary 1.3 = R+; Theorem 1.4 = Theorem H/I with R ≥ C_1M/λ and the level 2M/5; Theorem 6.1 = Step T with Y ≥ M. All stronger forms are proved in the paper. The credits are fair. The novelty claim is limited to "we know no quantitative theorem …"; I made no new search.

## 5. Formal points and English

Own build: 23 pages, no warnings, no undefined references, no overfull box; the text of the frozen PDF is identical with my build. First page and pdfauthor are right; the acknowledgments sentence is there once; no other names of companies or products, no e-mail address. All 10 references are cited. English: Issue 7; otherwise clear.

## 6. Optional items

1. After Theorem 1.1: "The theorem is trivial if $C_0k\ge M$."
2. Section 1.1: a word that (Q1) in [8] is asked along sequences.
3. κ and λ have two meanings each (κ in Corollary 1.5 and in (6.2), λ in Theorem 1.4 and in (6.2)); one could write $\varkappa$ in Section 6.
4. Section 7.2: "a union of at most n intervals of integers with J elements altogether" – say that J is the number of elements of the union.

Own programs: `EX/n130_AUDIT_paper_C_2_code/` (`tests.py`, `remark_9_1.py`, `fixes.py`, outputs). No proof uses them.
