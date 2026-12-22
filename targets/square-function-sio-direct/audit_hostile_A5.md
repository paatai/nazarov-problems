Curated by Paata Ivanisvili

# Hostile audit A5 — target `square-function-sio-direct`, `constructor_A5.md` (N058)

Final version, 22 December 2026, 07:15 PT. Object: `constructor_A5.md`, md5 0f88cce21c0b36e630a6e317fb546969 (134 lines); also `NOTE.md`, `MAIN_READY_A5.txt`, `code_A5/`. No `blind_*` file of the target was opened. [JNT] = B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112, read in the version arXiv:1612.04754. Own checks: `code_audit_A5/` (evidence only).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem K: Wolff energy ≤ C(d,s,φ)(∫S_ν²dν + Λ²ν(R^d)), s ∉ ℤ | **VALID.** Every step was derived again; no gap, no wrong constant or exponent |
| Corollary L (a), (b): the same bound for all odd kernels; (iii) ⇒ (iv) ⇒ (i) for s ∉ ℤ | **VALID** ("locally finite" is to be added in (b)) |
| Constant for s near an integer | not treated in the text; Section 2: it must blow up at least like 1/dist(s,ℤ); the proof as written gives exp(C/dist(s,ℤ)), and a power of 1/dist(s,ℤ) after a small change |
| Credit ("Credit", Section 8) | **VALID WITH FIXES** (K1, K2): the estimate (1.1), in a stronger form, is in [JNT], Theorem 3.1; two ingredients have predecessors |
| Meaning for N058 and sheet text (Section 9) | **VALID WITH FIXES** (K3, K6): the question of the source stays open for non-integers in the same range as before |

**Novelty.** The statement is known. The proof is new as far as I can tell: no compactness-free proof of (iii) ⇒ (iv) was found.

## 1. The proof of Theorem K, step by step

| Step | What was checked | Result |
|---|---|---|
| Section 2: w, (2.1), (2.2) | ρw′ = −mw+φ; w ≥ φ/m; both derivatives; H_t ≥ 0, tr H_t ≤ m | correct (also numerically) |
| (2.3), (2.4), (2.5) | b_t = −∫_1^∞λ^{s−m}R_{λt}ν dλ; Taylor's formula for \|h\| ≤ t; m−s−1 ≥ 1 | correct |
| Finiteness | W_t ≤ Ct^{−s}ν(R^d), so 𝒲 < ∞ for δ > 0; this is needed for the absorption | correct |
| Section 3: D(x,t) ≥ 2^{−d−1}D(x,t_1) | the factor is 2^{q+s} = 2^{d+1} | correct |
| Lemma 1 (a)–(c) | Hölder with exponents 3/2 and 3; the sum in i needs 2m > d+2s, the sum over z needs m > d | correct |
| Lemma 1 (d) | exponent (t′/t″)^{q+s} = (t′/t″)^{d+1} against (t″/t′)^d cubes: one power is left, and it sums over t″ = 2^kt′. The exponent is sharp (small clusters, one in each cube of side t′) | correct |
| Lemma 1, end | κ = 2^{−m}Γ; the case t″ > T: the first set does not depend on k, the second gives (T/t″)^{2q}, q > 1 | correct |
| (4.1) | ∫w(\|x−z\|/t′)/(t′^sW_{t′}(x))dν(x) ≤ C_m; no doubling is used | correct |
| Lemma 2 | supp p ⊂ {\|h\| ≥ t′} gives (t/\|h\|)² ≤ (t/t′)² ≤ R⁸; tail C_mΓ2^{−i(m−s−q)}, s+q = d+1; ΓR^{−(m−d−1)/2} = Γ^{−1} | correct |
| Lemma 2, last part | a space of dimension N_+ meets the complement of a space of dimension N_1 < N_+ | correct |
| (5.1) | R^{−4} ≤ t′/t ≤ R^{−1} for i = 2, 3; a set of measure σ > R^{−1} meets the allowed t′; two different exceptional sets are used in the right order | correct |
| (5.2) | dϱℓ+2σ(m+d) = cℓ/8+c/4 ≤ cℓ | correct |
| (5.3)–(5.5) | at most d jumps in each residue class, also if j−2 < a; chains of steps 2 and 3 stay in the run; one more lost step at j_0+1; b = ∞ | correct. A random and adversarial test of the bookkeeping finds no violation, and equality occurs in (5.5) |
| (6.1) | three kinds of beginnings of a run; geometric sums; Γ^{4d}R^{−2cL} ≤ Γ^{−4d−2} | correct |
| β-bad j, γ-bad j | each 2^k belongs to one j; T = t_j ≥ δ or T = 2^k > t_j ≥ δ, so only G* on [δ,∞) is used; for the fourth term 2^k < t_a ≤ t_{a+i} | correct |
| Order of the constants | c, C_0, q; then m, η; then ϱ, σ, L; then Γ and R = Γ^η. C_0 does not depend on m, L not on Γ; the constants of Lemma 1 do not depend on Γ | correct |

*Points that I tried to break.* (i) A circular choice of m, Γ, L: there is none. (ii) A repetition of "decay, growth" without cost: each repetition needs a bad scale, that is, a large square function or a point of fast growth. (iii) Measures with almost only quiet scales (symmetric grids whose number of directions changes with the scale, mean dimension s = 1/2, 2/3, 3/2): the quotient of the Wolff energy and ∫S_ν²dν stays between 2 and 11 and grows neither with the number of generations nor clearly with the ratio of the scales (`aud4_theoremK.txt`).

## 2. The constant for s near an integer

Write C(d,s,φ) for the best constant in (1.1) and ε = dist(s,ℤ).

**(a) Lower bound: C(d,s,φ) ≥ c(d,φ)/ε.** Let n be the nearest integer, D the unit ball of R^n (a point if n = 0).
- *s < n.* ν = ℋ^n on D ⊂ R^d. Then Λ ≤ C, the left side of (1.1) is at least c∫_0^{1/2}t^{2(n−s)−1}dt ≥ c/ε. By symmetry R_tν(x) = 0 for 2t < 1−|x|, and |R_tν| ≤ C min(1,t^{−s−1}); so S_ν(x)² ≤ C+C log(2/(1−|x|)), and the right side is at most C·C(d,s,φ).
- *s > n.* ν = normalized Lebesgue measure on D×B^{d−n}(r), r = e^{−1/ε}. Then t^{−s}ν(B(x,t)) ≤ Cr^{−ε} = Ce, so Λ ≤ C, and t^{−s}ν(B(x,t)) ≥ c for |x′| ≤ 1/2, 2r ≤ t ≤ 1/2 (for n = 0: ν(B(x,t)) = 1 for t ≥ 2r). So the left side is at least c/ε. For r ≤ t ≤ (1−|x′|)/2 only the component normal to D is left, |R_tν(x)| ≤ Crt^{n−s−1}, with square integral ≤ Cr^{−2ε} = Ce²; the other scales give at most C+C log(2/(1−|x′|))+C log⁺(r/dist(x,∂)), as before. ∎

Numerically (`aud3_constant.txt`) ε times the quotient tends to 0.38, 0.41 and about 0.35 for n = 1, s ↑ 1; n = 0, s ↓ 0; n = 1, s ↓ 1.

**(b) The proof as written.** m can be chosen depending on d only; then η, C_0 and all C_m are bounded in terms of d and φ, uniformly in s ∈ (0,d). The conditions on Γ are powers of 1/c (c = ε/2), except one: R^c ≥ 2 before (6.1), which means Γ ≥ 2^{1/(ηc)}. This gives C ≤ exp(C(d,φ)/ε).

**(c) A small change (mine, one check only).** Replace R^c ≥ 2 by the factor (1−R^{−2c})^{−1} ≤ 1+1/(2cℓ) ≤ 1/c in the geometric sums. The factors 2 and 2R^{C_0} in (6.1) become C/c and CR^{C_0}/c; besides, L ≤ C(d)/c and 1/σ ≤ C(d)/c. The absorption needs only C(d,φ)c^{−1}Γ^{−1/4} ≤ 1/2, Lemma 2 needs R ≥ C(d,φ)c^{−3}, and R^{−1} < σ needs R ≥ C(d)/c. So Γ = C(d,φ)c^{−A} with A = A(d) is enough, and C(d,s,φ) ≤ C(d,φ)ε^{−A′(d)}. For s in a compact subset of (0,d)∖ℤ all bounds are uniform.

So "explicit constants" in the Status should read "computable constants" (K4).

## 3. The last term in (1.1) is superfluous (mine, one check only; it agrees with [JNT])

In (6.1) the first term may be replaced by C(Γ,m)ω_a², a = a(r) the smallest j with t_j ≥ δ. For r ∈ [1,R) the point t_a runs once through [δ,Rδ). So 𝒲_δ ≤ C∫S_ν²dν + C∫∫_δ^{Rδ}W_t²(dt/t)dν with C independent of δ. If ∫S_ν²dν < ∞, then ∫∫_0^∞W_t²(dt/t)dν < ∞ by (1.1), and the last term tends to 0 as δ → 0. Hence, for every finite ν with some growth constant Λ < ∞,

 ∫∫_0^∞(ν(B(x,t))/t^s)²(dt/t)dν(x) ≤ C(d,s,φ)∫S_ν²dν.

## 4. Credit

1. **The estimate is in [JNT], and it is stronger there.** Theorem 3.1 of [JNT]: for s ∉ ℤ there are C, A with Σ_{Q∈𝒟}D_μ(Q)²I_μ(Q) ≤ CΣ_{Q∈𝒟}S^A_μ(Q) for every measure μ with sup_QD_μ(Q) < ∞. With (2.3) (the Wolff energy of a finite measure is at most C times the left side) and the bounded overlap in (3.1), f = 1, this is exactly the inequality of Section 3 above. So Theorem 1.1 is not "the qualitative form"; the quantitative form for all finite measures of growth s is Theorem 3.1. The proof there is by contradiction with weak limits (Lemma 7.2, Alternative 8.2), as the text says.
2. **(2.4)** is a version at finite scales of [JNT], Lemma 4.2 (after Mattila–Preiss): correct. "Grows at infinity like an integer power": Lemma 4.3 says that the logarithmic derivative tends to k = dim span supp μ along doubling scales, and Lemma 4.4 gives growth faster than R^{k−ε}. Acceptable as a summary.
3. **Finitely many scales, no compactness: there are predecessors.** Ruiz de Villa–Tolsa (Indiana Univ. Math. J. 59 (2010), 115–130, arXiv:0812.2421, Lemmas 3 and 4) use the trace of the derivative of a smoothed Riesz transform on an (n+1)-dimensional space, n < s < n+1, at one well chosen scale, and get the explicit factor n+1−s; Mayboroda–Volberg (arXiv:0906.2666, Theorem 1.1 and Proposition 2.1, the latter taken from the first paper) apply it to the square function. Both need positive and finite upper density. They must be cited. New in A5: no density condition; all scales are compared through the integer N_+.
4. **Removal of fast growth.** [JNT], Lemma 8.1 ("domination from above", from the paper with Reguera) selects cubes that are not dominated by larger ones and absorbs the others. It has the same purpose as Lemma 1 and Section 6 here. Different in A5: a threshold for each point and all smaller scales, with the small factor Γ^{−1/2}.
5. Corollary L (a) is Theorem K together with Lemma A.2 of Jaye–Nazarov, arXiv:1507.08329 (∫|T_{K,δ}ν|²dν ≤ C·Wolff energy for all finite ν); the proof in the text is correct and self-contained.

## 5. What this means for N058

The source asks for proofs that do not go through (iv). Theorem K bounds the Wolff energy, so it is a new proof of (iii) ⇒ (iv), and the text says so. But two sentences contradict this: "For integers 14 ≤ s ≤ d−14, d ≥ 54, the question stays open" (Status) and "Open, as direct implications: integers s with 14 ≤ s ≤ d−14, d ≥ 54" (Section 9; also in `NOTE.md`, `MAIN_READY_A5.txt`). They suggest that the non-integers are settled. Direct proofs are still missing for *all* pairs, integer or not, in the open range of the sheet: d ≥ 52, s > 13, d−s > 13, except the further settled pairs. And not all these integers are open: for d = 54 only 20 ≤ s ≤ 34 (AUDIT, Part 3). The status of the sheet and the macros `\provedrange`, `\openrange` do not change.

## 6. Corollary L

(a) Oddness of K_{t′} gives the difference K_t(x−y)−K_t(z−y), |x−z| ≤ 2t′ ≤ t/4, hence the factor t′/t; the support is in |x−y| < 3t and w ≥ c_m on [0,3]; Schur's test in log t: correct. The truncation error is at most 4^sΛ. (b) Growth CN: the proof in [A], Section 2, holds for every s > 0 (choose the number of subcubes with (m/3)^s ≥ 4); it is also [JNT], Lemma 2.4. ∫S_ν²dν ≤ N²μ(Q) for ν = 1_Qμ. The T1 theorem needs growth, testing on cubes, oddness and one derivative (Tolsa, Adv. Math. 164 (2001), Theorem 1.3, for every real order); the norm is ≤ CN by scaling. μ must be locally finite.

## 7. Required fixes

| No. | Fix |
|---|---|
| K1 | Status and Section 8: "(1.1), even without the term Λ²ν(R^d), is contained in [JNT], Theorem 3.1 with (2.3) and (3.1); there it is proved by contradiction. New is only the proof." |
| K2 | Credit: cite Ruiz de Villa–Tolsa 2010 and Mayboroda–Volberg 2009 for the trace argument at finite scales without compactness (positive and finite upper density), and [JNT], Lemma 8.1, for the removal of fast growth. "New" are the monotone integer N_+ over all scales, without a density condition, and the form of the absorption. |
| K3 | Status, Section 9, `NOTE.md`, `MAIN_READY_A5.txt`: the open range of the question is the one of the sheet, for integers and non-integers (Section 5 above). |
| K4 | "explicit constants" → "computable constants"; add that C(d,s,φ) ≥ c/dist(s,ℤ). |
| K5 | Small: "locally finite" in Corollary L (b). Section 8: domination from above is Section 8 of [JNT]; the rectifiability of the support of the limit is used in Sections 5–8. In the Idea, "faster than t^{d−s}" should be "by more than the factor Γ(T/t)^{d+1−s}". The formula numbers printed by `check_identities.py` ((3.1), (3.3), (3.4)) are (2.1), (2.2) in the text. |
| K6 | Sheet text: use the wording of Section 8. |

Optional: Sections 2 (c) and 3 (both need a second reader).

## 8. Accepted wording for the sheet N058

A small addition before "Credits, novelty, and what remains open"; no change of status, range or macros. Test build on a copy of the sheet (07:14 PT): no overfull box, no undefined reference, 11 pages instead of 10. One new reference, to be placed before `\bibitem{MeVe95}`:

```latex
\bibitem{RT10} A.~Ruiz de Villa, X.~Tolsa, \emph{Non existence of principal values of signed Riesz transforms of non integer dimension}, Indiana Univ.\ Math.\ J.\ \textbf{59} (2010), no.~1, 115--130; arXiv:0812.2421.
```

```latex
\subsection*{Non-integer $s$, all dimensions: (iii)$\Rightarrow$(iv) without compactness}
For every non-integer $s\in(0,d)$ and every finite measure $\nu$ on $\R^d$ with growth $\Lambda$,
\[
\int\int_0^\infty\Bigl(\frac{\nu(B(x,t))}{t^s}\Bigr)^2\frac{dt}t\,d\nu(x)\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr),\qquad C=C(d,s,\varphi).
\]
This is the quantitative form of (iii)$\Rightarrow$(iv). It is known, even without the last term: see \cite[Theorem~3.1 and (2.3)]{JNT18}, proved there by contradiction with weak limits of measures. We have a short proof without compactness. Since it goes through the Wolff energy, \emph{it is not of the kind that the authors ask for, and the range in which the question is answered does not change}.

\emph{Idea.} Let $W_t(x)$ be a smooth version of $t^{-s}\nu(B(x,t))$. Then $t\,\partial_t\log W_t=\operatorname{tr}H_t-s$, where $H_t(x)\ge0$ is a normalized second moment matrix of $\nu$ around $x$ at the scale $t$. Where the square function is small, every direction that $\nu$ has near $x$ at a much smaller scale is almost an eigenvector of $H_t(x)$ with an eigenvalue close to $1$ (the formula of Mattila and Preiss \cite{MP95}, \cite[Lemma~4.2]{JNT18}, at finitely many scales). So the number of large eigenvalues of $H_t(x)$ does not decrease as $t$ grows. It is an integer between $0$ and $d$; hence it is constant except at boundedly many scales, and then $\operatorname{tr}H_t$ is close to an integer. As $s$ is not an integer, $W_t$ grows or decays geometrically, and its square sum is controlled by the scales at which the square function is large. The points around which $\nu(B(x,t))$ grows faster than $t^{d+1}$ have small measure, and their contribution is absorbed.

\emph{Credits.} At one scale, and for measures with positive and finite upper density, the same trace argument was used without compactness by Ruiz de Villa and Tolsa \cite{RT10} and by Mayboroda and Volberg \cite{MaVo09b}; a selection of cubes that removes fast growth is in \cite[Lemma~8.1]{JNT18}. New as far as we can tell: the comparison of all scales through the number of large eigenvalues, without a condition on the density.
```

## 9. Numerical checks (`code_audit_A5/`, evidence only, own programs)

- `aud1_identities`: (2.2), (2.5) and the representation of b_t in dimensions 1–4 (relative errors 10^{−4} to 10^{−13}); (2.3), (2.4) and the trace inequality of Lemma 2 on random multiscale measures: no violation.
- `aud2_bookkeeping`: (5.3)–(5.5) and the sum beyond L blocks on 60000 random and adversarial sequences: no violation.
- `aud3_constant`: Section 2 (a).
- `aud4_theoremK`: 30 measures on which most scales are quiet.
- The numbers in Remark 2 of the text agree with `code_A5/check_identities.txt`.

## 10. Literature (22 December 2026, 07:03–07:11 PT)

Read: [JNT], Sections 1–8; arXiv:0812.2421 (all), arXiv:0906.2666 (all), arXiv:1604.02014 (structure: (i) ⇒ (iv) for s ∉ ℤ, also with weak limits), arXiv:1507.08329, Appendix A. Titles of the works that Semantic Scholar lists as citing [JNT] (8), arXiv:1604.02014 (1), arXiv:0812.2421 (17), arXiv:0906.2666 (11); seven arXiv queries (Wolff energy; square functions and non-integer order; Mattila–Preiss); three web searches, one with the words of the proof. A preprint of October 2026 on Preiss's theorem (arXiv:2610.20385) also follows the eigenvalues of second moment matrices, but for measures with controlled density and with blow-downs. No proof of (iii) ⇒ (iv) for s ∉ ℤ without compactness was found. The list of OpenAlex (11 works) could not be read (limit of requests). No text from a copy of this repository appeared.

*Independence.* I had no part in parts 1–4 of this target or in their audits. I am to be the recorder of this part.
