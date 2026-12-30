Curated by Paata Ivanisvili

# N054, paper/pv-cauchy-complex-atoms (version 1): paper audit 1

Started: Wed Dec 30 12:27:56 AM PST 2026. Finished: Wed Dec 30 12:39:12 AM PST 2026.

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 3 minor (all about credit or about one sentence of the introduction), 4 cosmetic. No theorem, constant or proof has to be changed.

**Read:** `paper/pv-cauchy-complex-atoms/main.tex`, md5 998249a16a89df4c82a6355d0af124db (436 lines, 9 pages), commit f2feac670; own build: same text as the stored PDF, no warnings. Also: STATUS.md; sheet N054 (md5 686517258779d9d78940e28a0e48ce0f), part (I); the target folder only for the record on O'Neil's paper; the companion papers S, Z, L. I did not open the report of the other auditor.

## 1. Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1.1(a), (b) | VALID | residue 2m·C_rν(z); countably many atoms; "⇒" with Theorem 1.6, "⇐" with (c) |
| Theorem 1.1(c) | VALID | Section 2, A below |
| Remark 1.2 | VALID | L¹ convergence of 𝒞ν′(z+ry); (w−z)(𝒞ν′)² → 0 in measure |
| Lemma 2.1 | VALID | \|1/(y−u)+1/u\| ≤ 2R/\|u\|²; dyadic sum CM/R′; the constants c_k(R′) are bounded, because the first part is bounded in L¹(B(0,1)) |
| Remark 2.2 | VALID | restriction to the good set keeps the density almost everywhere |
| Theorem 1.3(a) | VALID | Section 2, B |
| Theorem 1.3(b) | VALID | identity (3.2); compactness; O'Neil's Theorem 5.1.1 is for complex circulations, and his proof gives π(V_a) = U, that is, all masses as in (b) |
| Theorem 1.3(c) | VALID | 3 masses: all three equations; 4 masses: u_i = α+βa_i, the sum is 1, u_i = β(a_i−d); converse |
| Theorem 1.4, Lemmas 4.1, 4.2 | VALID (issue 7) | Section 2, C |
| Corollary 1.5 | VALID | (a) = [S, Theorem 4(c)]; (b) three points; (c) |
| Theorem 1.6 (quoted) | VALID as quoted | [S, Theorem 2] (for a larger set of points), [Z, Theorem 1] with h = 0 |
| Section 5 | VALID | see optional 2 |

## 2. The deciding steps, derived again

**A. Theorem 1.1(c).** Step 1: {r: T_r ≥ A} is bounded by ‖ν‖/A and closed from the left, so r_A exists; right continuity gives T_{r_A} = A. With t_k = A_k, M = 1 the limit measure has μ(B(0,1)) ≥ 1, but F_{r_A}/A → 0: contradiction. Step 2: 2∂̄s = (2πf(x)/q)μ, a positive measure times the unit vector f(x)|q|/q; so s is a monotone function of ⟨y,e⟩ with values ±1, and the jump 2 gives μ = (|q|/π)ℋ¹ on the line. Step 3: a(r) is continuous, because r ↦ |B(x,r)∩G| is, so its limit set is an interval inside {0,1}. If T_{r_k} ≥ c, the line meets the closed unit disc, and T_{2r_k} ≥ √3κ > κ for large k. Radii ϱ_k: if 2ϱ_k ≤ τ_k, then 2ϱ_k would be a larger radius with T ≥ κ/2; so 2ϱ_k > τ_k and T_{τ_k} ≥ κ/4. Then μ(B(0,R)) ≥ m_0R for all R excludes c_0 ≠ 0. Step 4: mean of 1/(y−u) over the unit disc: −ū or −1/u; the second integral is C_rν(x) with the sign + (checked). Density κ = |q|/π, in agreement with |q| = π|g| in Section 2.4.
Section 2.4: μ° = 0 by Theorem 1.6(b); atoms have density 0 at ℋ¹-almost every point of E; ∫ds/(y−sτ) = −iπ/τ on the left side of ℝτ, +iπ/τ on the right side.

**B. Theorem 1.3(a).** A correction has |ζ| ≤ 2^{−n}|w_l−w_i| for all earlier l, so the distances d_k decrease strictly to 0 and every atom with index ≤ n_k has distance ≥ d_k from w_i. For d_{k+1} ≤ r < d_k the sum C_rν(w_i) is e_{n_k}(i) = 0 plus terms with n > n_k that are no corrections of i: ≤ 2^{−n_k}. If i is corrected finitely often, the series converges absolutely and e_{n−1}(i) = 0 for infinitely many n. Every mass is used exactly once.

**C. Theorem 1.4.** *Lemma 4.1.* The kernel of T_γ−H is −i(φ(x)−φ(t))/((x−t)(z(x)−z(t))), size ≤ η_0/|x−t|. In the normalization without 1/π the Stein–Weiss formula is |{|H1_{A′}| > y}| = 2|A′|/sinh y (checked for an interval). Exponents: 5/8·6/5 = 3/4 < 1, 5/8·6 ≤ 10. (b): cosh(b_±/2) = ∓i sinh(b_0/2), sinh(b_±/2) = ∓i cosh(b_0/2); g = (i/π)Ψ_+ has the jump −2πig = 2Ψ_+ = Ψ_+−Ψ_−; ½·5/4 = 5/8 gives g ∈ L^{5/4}; at the end points of the arcs the difference is o(1/|z−p|), so the singularities are removable; the limit n → ∞ is correct.
*Lemma 4.2.* |λ_c| ≤ 16U_cs_c²/l_c. Because of U_c ≥ 1, (4.1) gives U_cs_c ≤ τ_c. (i) 4+32 = 36τ_c for z = z_j and all c, also c = j; (ii) 2+64 = 66τ_c, sum 132k_0; (iii) ½λ_jb_j′(z_j) = u_j, so the terms u_jcosh cancel, 8+64 = 72τ_j; |R_j| ≤ 204k_0. (4/3)(5/4)G_j+1 ≤ U_j. The map goes from 𝒳 into 𝒳. s_j, A_j depend on the masses and points only, not on the unknowns; no circle.
*Section 4.4.* On A_j: ≥ ¾|z_j−z_c|; 5|m_j|/s_j; 10|m_j|/s_j; all without N. (4.6) is C|m_j|τ_j, summable; so ν_N → ν in total variation. F_N−𝒞ν_N is entire and 0 at ∞. The points z_j are isolated in the closed null set, so the constant term of F at z_j is C(ν)(z_j). On A_j the principal value is ½(F_++F_−) = 0.

## 3. Own tests

Programs of my own, not those of the target (`n054_atoms_paper_audit1_code/`, with output). (i) Theorem 1.3(c): 200 random families with 3 masses and 200 with 1, ω, ω², d: largest field 2·10^{−15}. (ii) Theorem 1.3(a): placement of 21 masses, 9 corrections: after each one the field is 0. (iii) Theorem 1.4 on an interval, fixed point map of Lemma 4.2 and density of Section 4.4: masses (1,1), (1+i,2i), (1,i,−2) and the exceptional family (1,1,ω,ω²). Fields at the z_j: from 2.2 to 11.2 without β, at most 6·10^{−14} with β; principal value on A_j at most 3·10^{−14} (relative); for (1,1) the variation ‖β‖ falls from 0.050 to 0.013 when s falls from 0.01 to 0.001. So the signs in Section 4 are right.

## 4. Sources

| Source | Result |
|---|---|
| [ON], machine-read full text | Lemma 1.2.1, Definition 3.1.1, Theorem 5.1.1 with proof, Theorem 8.1.1: agree with the use in the paper. The words of Theorem 8.1.1 do not say "real" (issue 5). The text of Lemma 3.2.2 itself is missing in the copy; the proof of Theorem 5.1.1 uses it as the paper says |
| [MPV], arXiv 0704.0621 | the three quotations and "Section 3" are correct |
| [JN], arXiv 1409.8556, Section 1.2 | quotation correct |
| [LY], arXiv 2403.07537 | complete lists for ±1 and for −1, 2: correct |
| [NO], arXiv 1006.0543 | odd number of points: correct |
| [S], [Z] (both final), [L] (draft) | Theorems 2, 3, 4 of S and Theorem 1 of Z are quoted correctly; see issues 1, 2 |
| Crossref | [Ca], [HM], [JN], [MPV], [NO], [ON], [Pr], [SW], [To]: data correct |
| not opened | [Ca], [SW], [Pr], [To], [Ma], [HM] |

A short search (30 December 2026) for infinite families of point vortices with given circulations, and for exceptional complex circulations of four vortices, found nothing that contains the parts called new. This is no proof of novelty.

## 5. Issues with exact replacement texts (lines of main.tex)

All replacements were tried in a copy: no errors, no overfull boxes, 10 pages (now 9; the sheet names the number of pages).

**1. Minor (credit). Section 1.2, line 80, last sentence.** The criterion for measures with atoms and a density on a rectifiable set is already in the companion paper S (Remark 10.2 there). New in Theorem 1.1 is that no structure is assumed. Replace `the criterion was proved in \cite[Theorem~3]{S}.` by
```latex
the criterion was proved in \cite[Theorem~3]{S}, and for $\sum_jm_j\delta_{z_j}+g\,\cH|_E$ in \cite[Remark~10.2]{S}.
```

**2. Minor (credit). Section 1.4, line 127.** The closest earlier result to Theorem 1.4 is not mentioned: [L, Theorem 1.7], positive masses at prescribed points plus a small positive density on arcs. After `by a different method, with isolated atoms on a line.` insert the new paragraph
```latex
\emph{Atoms together with a density.} Let $m_1,\dots,m_n>0$, and let $z_1,\dots,z_n$ be given distinct points. By \cite[Theorem~1.7]{L} there is a positive measure $\beta$ without atoms and of small mass, carried by finitely many analytic arcs near these points, such that $\sum_jm_j\delta_{z_j}+\beta$ is a solution. There the positions of the atoms are prescribed. In Theorem~\ref{thm:sets} the set $E$ is prescribed, the masses are complex, and there may be infinitely many.
```

**3. Minor. Section 1.4, line 123.** "We use this result only in one direction of Theorem 1.1" is not true: Corollary 1.5(a) and (c) use it, too (Section 4.5). Replace the sentence by
```latex
We use this result in one direction of Theorem~\ref{thm:criterion} and in Corollary~\ref{cor:uniqueness}.
```

**4. Cosmetic. Section 1.1, line 58.** The equation holds almost everywhere only. Replace `every point vortex, and every point of every vortex sheet, is at rest.` by `every point vortex, and almost every point of every vortex sheet, is at rest.`

**5. Cosmetic. Section 1.4, line 125.** O'Neil's Theorem 8.1.1 is printed without the word "real" and so seems to contradict Theorem 1.3(c). Replace `\cite[Theorem~8.1.1]{ON}; see also` by
```latex
\cite[Theorem~8.1.1]{ON} (the circulations in that chapter are real, so there is no conflict with the exception in Theorem~\ref{thm:masses}(c)); see also
```

**6. Cosmetic. Section 1.2, line 61.** In Section 4.1 |A′| is a length. Replace `and $|A|$ is the area of a set $A\subset\C$.` by `and $|A|$ is the area of a set $A\subset\C$; for $A\subset\R$ it is the length.`

**7. Cosmetic. Section 4.2, first sentence.** (4.2) needs a small η_0 ("the direction of dw is almost constant"), and Lemma 4.1 says only that some η_0 exists. Replace `rotated Lipschitz graphs with constant at most $\eta_0$.` by `rotated Lipschitz graphs with constant at most $\eta_0$, and we may assume that $\eta_0\le\frac14$.` (With η_0 ≤ 1/4 and small k_0 the phase varies by less than 0.3, and (4.2) follows with room to spare.)

## 6. Optional

1. Section 4.5(b): the three points are the case n = 3 of the theorem of Newton and Ostrovskyi; a citation `\cite{NO}` would be fair.
2. Section 5: some families with σ(I) = 0 for a proper subset have equilibria, for example six masses 1 and three masses −1 (zeros of two successive Adler–Moser polynomials, see [LY]; I = {1,1,1,−1}; checked numerically). One could say so.
3. Section 1.2: Melnikov, Poltoratski and Volberg have the identity (𝒞ν)² = 2𝒞(C(ν)ν) for measures with a summable maximal function; it explains why the square is the right function.

## 7. Introduction, sheet, formal points

- Abstract and introduction follow from the theorems. The paper says itself that the criterion is a test and not a list of the solutions, and that at the atoms it is the equation. So the open question of [JN] and [MPV] is not called solved. Correct.
- Sheet N054, part (I)(a), (c), (d) and "Novelty and credit for (I)": same statements, same hypotheses; no correction needed. (I)(b) is not in the paper, as STATUS.md says. When the paper is final: number of pages and the words "Both are drafts, paper audits pending".
- First page, pdfauthor, sentence in the acknowledgments: correct. No other product or company name, no e-mail address, no undefined reference.
