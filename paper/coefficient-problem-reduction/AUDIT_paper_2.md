Curated by Paata Ivanisvili

# Audit 2 of paper/coefficient-problem-reduction

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 8 minor and 2 cosmetic changes (numbered list below).
md5 of the main.tex that was read: e85806c71d56366b2e11f03e7ef97c93 (version 1.0, commit 288ab1c94).
Time: 30 December 2026, 00:52 to 01:10 PT. The report of the other auditor was not opened.

All theorems, corollaries, propositions and lemmas are true as printed, with these hypotheses and constants. Every step was derived twice from main.tex. Both changes that concern a proof (1 and 2) are in Section 6; the statements stay as they are.

## Table of statements
| Statement | Result |
|---|---|
| Section 1.1, 1.2: C-large ⇒ dual condition, φ_K, remark with ϕ | VALID |
| Theorem 1 | VALID |
| Theorem 2(a)–(d), preliminary remark in Section 2.2 | VALID ((c): change 9) |
| Completeness is needed (after Theorem 2; new, read only by its author) | VALID (credit: change 8) |
| Theorem 3, Corollary 4, Lemma 3.1 | VALID |
| Proposition 3.2 and the text before it | VALID (sentence after it: change 10) |
| Remark 3.3(a), (b) | VALID |
| Theorem 5, Corollaries 6 and 7, Examples (1), (2) | VALID (sentence on C(T): change 5) |
| Section 4.1, compact groups (new, read only by its author) | VALID |
| (1.9) with zero entries, Lemma 5.1(a), (b), Lemma 5.2 | VALID |
| Theorem 8 (exponent 153ε, constant 8, 8e^{153}), Remark 5.3 | VALID |
| Proposition 9 | VALID; proof VALID WITH FIX (changes 1, 4) |
| Remark 6.1(a) (read only by its author) | true; VALID WITH FIX (change 2) |
| Remark 6.1(b) | FALSE as printed ("exactly"), one sentence (change 3) |

## Necessary changes (old text → new text; line numbers of main.tex)

**1. minor. Section 6, proof of Proposition 9, after (6.1), line 438.** (6.1) is used for Λ ≥ 1 only. A strategy whose worst-case cost is below 1 is not excluded by the text. (It exists at most for costs ≥ 2/3, so the statement is right.)
Old: `This proves the proposition: a strategy that always wins with a total cost of at most $\Lambda$ needs the opposite of \eqref{eq:game}, hence $\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.`
New: `This proves the proposition. Let a strategy always win with a total cost of at most $\Lambda_0$. A move with the cost $\gamma$ increases $\|x\|$ at most by $(1+\eta)\gamma$, and $\|x\|\ge1$ after a win; so $\Lambda_0\ge\frac1{1+\eta}\ge\frac23$. Hence \eqref{eq:game} is false for $\Lambda=\frac32\Lambda_0\ge1$, and this gives $\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.`

**2. minor. Remark 6.1(a), line 470.** The claim is true, but two points are missing. (i) Between the choice of b and that of v an index with b_j > 0 has two possible levels, so R_0 and the comparison of the supply with t_k must be defined with the larger one (the text does this only for l_k). (ii) (1.9) contains v ∈ |b|V, hence |v| ≤ |b|, and the adversary of the proof may violate this; what is used is the inequality in (1.9).
Old: part (a) from `(a) By the same proof, with the cost $2|b|$` to `for $\eps=-1$ if $j\in A'$.`
New: `(a) The same proof shows: all corrections $w\pm v$ with $b_j=0$ or $b_j\ge|w_j|$ for every $j$, which use of every new vector $v$ only the inequality in \eqref{eq:near}, have a total cost $\sum|b|$ of at least $c(\eta)(\ln m)^{\eta/6}$ in the worst case. Let $x_j=|w_j|\sqrt m$, and let $z_j=2b_j\sqrt m$ if $b_j>0$ and $z_j=x_j$ if $b_j=0$. If $b_j>0$, the possible new levels are $b_j\sqrt m\pm x_j\le z_j$. We take the cost $\gamma=2|b|$ and $\frac\eta2$ in place of $\eta$; then $\|z\|\le\|x\|+\gamma$, and $\frac\eta2\gamma=\eta|b|$. Between the choices of $b$ and $v$ the numbers $z_j$ take the place of the $x_j$: an index of $R_k$ is counted in $l_k$ if $z_j>t_k$, the set $R_0$ is defined by $z_j\le t_0$, and the elements of the supply are compared with $t_k$ by means of $z_j$. The adversary chooses the sign of $v_j$ such that the smaller level occurs for $\eps=1$ if $j\in A$ and for $\eps=-1$ if $j\in A'$. If this level is greater than $t_k$, he changes $|v_j|$ such that it becomes $t_k$; for this an error of at most $(z_j-t_k)/\sqrt m$ is sufficient.`
(Checked by hand and by a simulation. If one wants |v| ≤ |b| as well: the adversary takes no supply from the l_k removed indices and multiplies v_j at these indices by a factor ≥ 1−0.34η²; the error stays below η|b|.)

**3. minor. Remark 6.1(b), line 470.** The word "exactly" is wrong: if all answers of the adversary came from one V, only overwriting would be expensive for this V; L(V) could still be bounded.
Old: `To find such a set is exactly the task of a counterexample.`
New: `Even if they did, this would only show that overwriting is expensive for this $V$, and not that $L(V)$ is large.`

**4. minor. Section 6, "The answer to one move", line 452.** For k = 1 and in all exceptional cases the supply is the same set R_0; the sets have to be disjoint.
Old: `He takes $2l_k$ elements of the supply.`
New: `He takes $2l_k$ elements of the supply, different ones for different $k$.`

**5. minor (credit and hypothesis). Section 1.3, last paragraph, line 156.** Nazarov's theorem is for real functions and needs inf_j‖x_j‖ > 0 (so it is described in [CPB, Section 1.1]); the complex case is [CPB, Remark 4.1].
Old: `For $X=C(T)$ the second question has a positive answer for all Bessel families in $L^2$, by Nazarov's theorem \cite[Part~3]{Na}, and for characters`
New: `For $X=C(T)$ the second question has a positive answer for all Bessel families in $L^2$: finite $C$-largeness gives $\|x_j\|\ge\frac1C$ for all $j$, and this is sufficient by Nazarov's theorem \cite[Part~3]{Na} (for complex scalars see \cite[Remark~4.1]{CPB}). For characters`

**6. minor (credit). Section 1.5, line 184.** Bang's method does not use random signs; the signs come from an extremal property.
Old: `Random signs are a classical tool for the coefficient problem, from de~Leeuw, Katznelson and Kahane to Bang's method in \cite{Na}. There they are used to find a solution. Here they remove the interaction`
New: `The choice of signs is a classical tool for the coefficient problem: de~Leeuw, Katznelson and Kahane \cite{dLKK} use random signs, and in Bang's method \cite{Bang,Na} the signs are chosen by an extremal property. There the signs are used to find a solution. Here random signs remove the interaction`

**7. minor. Section 1.1, line 54.** The abstract says "if and only if", but the text proves the dual condition only for C-large spaces.
Old: `If $X$ is $C$-large, then it satisfies the following \emph{dual condition}`
New: `If $X$ is large, then it is $C$-large for some $C$ \cite[p.~272]{Na}. If $X$ is $C$-large, then it satisfies the following \emph{dual condition}`

**8. minor (credit). Section 1.2, line 111.** The example is known from the companion.
Old: `The dual condition holds with every $c<1$, but by Baire's theorem`
New: `The dual condition holds with every $c<1$ \cite[Proposition~3.7]{LS}, but by Baire's theorem`

**9. cosmetic. Proof of Theorem 2(b), (c), line 250.** (a) also uses (1.1) and c_0 ≥ c/2.
Old: `So (c) follows from the proof of (a), which uses only \eqref{eq:Dfin}.`
New: `So (c) follows from the proof of (a) with $c=\frac1C$, which uses only \eqref{eq:B} and \eqref{eq:Dfin}; again we may assume that $c_0\ge\frac c2$.`

**10. cosmetic. Sentence after Proposition 3.2, line 309.** For |u_0| = 1 no increase is possible.
Old: `at every target $u_0\ge a$; but`
New: `at every target $u_0\ge a$ with $|u_0|<1$; but`

## Optional improvements
1. Remark 3.3(a), line 312: "This space is $C$-large for every $C>1$" → "This space is $1$-large" (take v^i ∈ |a^i|V_i; the minimum in L(V_i) = 1 is attained).
2. Section 1.4, after Proposition 9: refer to Remark 6.1(a). It is the statement on real corrections w ± v; in the game the new level is y_j, but for one sign the real level is b_j+|w_j| > y_j.
3. Text before Proposition 3.2, line 299: "solves the first n inequalities for the target u" uses finite C-largeness for the indices j ≤ n with u_j > 0 and for the normalized target; five words would help. The same in the proof of Corollary 6 (choice of G_n).
4. Theorem 2(a): for finite families the proof gives the better bound φ_K(c).
5. Section 1.4: the sheet N141, item (xix), has a second proof with L(V) ≤ (1+Cε^{1/4})(ln(em))^{Cε}; a remark could say that the constant can be brought close to 1.
6. Bibliography: give the versions of [LS] (1.1) and [MM] (1.0), since numbers of theorems are quoted, and cite [MM, Corollary 4].
7. Abstract: "weakly compact operators" → "uniformly bounded weakly compact operators".
8. Example (2) says "translations", Section 4.1 "left translations"; use the second.

## Sources
* Opened and compared: [LS] (Question 1.4, Theorem 1.5, Proposition 3.7), [CPB] (Theorem 8 with its proof, Proposition 10, Remark 4.1, Sections 1.1, 1.4), [MM] (Corollary 4), [Fort] (Theorem 2; scan). The descriptions of the method of [CPB] (overwriting; loss of order √ε per stage) are right.
* From secondary sources only: the theorem on convex series [Lif, Jam].
* Not opened: [Na] (no connection to the archive; the quotations agree word for word with the sheets N141, N142 and catalog/papers/P014.md, the page numbers 272, 273, 282 were not checked), [dLKK], [LP] (agrees with the description on the sheet N141), [Hei] (access refused), [Bang].

## Sheets N141 and N142
Both agree with the paper: Reduction Theorem, (R1)–(R3), the constants 2c/π and 2/(πC), item (xix) of N141; Reduction, (xiii), (xiv) of N142. No change is necessary.

## Formal points
Title page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is as prescribed; no other company or product names, no e-mail addresses; no undefined references or citations, every bibliography entry is cited; 13 pages; main.pdf belongs to this main.tex. Compiled in a temporary folder: the original and a copy with all ten changes give 13 pages each, without errors, undefined references or overfull boxes.

---
# Working record

## Working record, Section 1.2 and Section 2 (derived again line by line)
| statement | result |
|---|---|
| φ_K nonincreasing, φ_K ≥ 1, remark with ϕ | VALID (L(V) ≥ 1 because v ∈ λV ⊂ λB^m, |v| ≥ 1) |
| Theorem 1 | VALID. Recomputed: E N² = Σθ_k²Σ_l r^{2(l−k)}(…); l ≤ k+1 gives ≤ r²; l ≥ k+2 uses (2.4) with index l−1 (k ≤ l−2) and gives ≤ β/2; r²+β/2 ≤ 1+3β for β ≤ 1/8; (1−β)−(1−4β)(1+3β/2) = 3β/2+6β²; Σσ_k² ≤ 2/(3β); β^{−3/2} = 8δ^{−3/2}. N(F_ε) < ∞ by (2.4). Completeness used in 𝒞 and in Mazur's theorem |
| (2.1) and its converse with smaller constants | VALID |
| Theorem 2(a), infinite and finite families, Σa_j² = 1 | VALID |
| Theorem 2(b) (ℓ²-sum), (d) (2/π) | VALID |
| Theorem 2(c) | VALID; the reader needs the remark "we may assume c₀ ≥ c/2, c = 1/C" also here (cosmetic) |
| Remark on completeness (read only by its author before) | VALID: W = ∪(W∩span(ψ_1..ψ_n)), Baire, convexity; (1.7) fails for b = e_{n+1} |

## Working record, quotations and credits (Section 1)
* [LS, Question 1.4], [LS, Theorem 1.5], [CPB, Theorem 8], [CPB, Proposition 10], [CPB, Sections 1.1, 1.4], [MM] (Corollary 4 there: L(V) ≤ C d(V)^{−6} ln(em)): compared with the PDFs of the companions; numbers and statements agree.
* The two quotations of Nazarov agree with the verbatim quotations in the sheets N141, N142 and in catalog/papers/P014.md. The archived source itself could not be opened today (no connection to web.archive.org), so the page numbers 272, 273, 282 of the Russian original were not checked.
* The example of an incomplete space after Theorem 2 is already in [LS] (Proposition 3.7 and the text after Question 1.3); no reference is given.

## Working record, Sections 1.3, 3, 4 (without 4.1)
| statement | result |
|---|---|
| Lemma 3.1, Step 1 | VALID (U ∋ all u ≤ 0, y_j ≥ 0, sup = C‖Σy_js_jx_j‖, real scalars) |
| Lemma 3.1, Step 2 | VALID (|w_{k+1}−u| ≤ σ/2; u = Σ2^{−k}u_k; f = Σ2^{−k}f_k) |
| Corollary 4 | VALID |
| Theorem 3 | VALID (Baire in ℰ; u₀ = a+t(u₁−a) has |u₀| < 1; h = ρy/|y| gives (3.1)) |
| Theorem 5 | VALID (weights θ(1−θ)^{k−1}; θ(1+M)+κ = δ/2; case k = 1 uses |v_j| ≥ a_j) |
| Corollary 6 | VALID (rescale the finite target (w_ja_j)_{j≤n} to norm 1 before finite largeness is used; the text omits it, harmless) |
| Corollary 7, Example (1) | VALID (eigenspaces are finite-dimensional, so λ_j → ∞) |

## Working record, Proposition 3.2, Remark 3.3, Section 4.1
| statement | result |
|---|---|
| S(u) ≠ ∅ (text before Prop. 3.2) | VALID (corrected: for a target u with zero entries or |u| < 1 use finite C-largeness for the finite set I = {j ≤ n: u_j > 0} and the normalized target; this gives exact solutions F_n with ‖F_n‖ ≤ C) |
| Proposition 3.2, all three assertions | VALID (closed graph because the right side of (3.2) depends on finitely many s_j; Fort; ℰ is complete) |
| Remark 3.3(a) | VALID (Σ1/(4i²) = π²/24 < 1; norm of the block functional = max over V_i). The space is even 1-large |
| Remark 3.3(b) | VALID |
| Section 4.1 (new, read only by the author) | VALID: w = Π½(1+d^{−1}Re χ) ∈ [0,1] equals 1 exactly on the common kernel K_n, powers concentrate at K_n, K_n ↓ {e}; ∫k_nπ(g)dg is a real scalar; T_n is self-adjoint on L²; every H_π contains finitely many ψ_j, so lim_j t = 0; M = 1, B₀ = 1 in Corollary 6 |

## Working record, Section 5 (Theorem 8, new text)
| statement | result |
|---|---|
| (1.9) | VALID, also with zero entries |
| f ∈ C¹, f(0) ≤ 12 | VALID (128ε ≤ 4, 16p−8p² ≤ 8) |
| Lemma 5.1(a), (b), majorant (5.1) for y < 0 and y > T | VALID; constants recomputed: −8h′² ≤ −4h²+8δ², total 1/(2ε)+16 |
| Lemma 5.2 | VALID: −4E+E+32εE ≤ −2E; ΣE_i ≤ 6ρ; at most 6ρ^{−1/2} steps; 6ρ^{1/4} |
| Start (ten stages), 2^{−60} | VALID: 2^{12}ρ^{1/4} ≤ 1 for ρ ≤ 2^{−48}; (5/4)^{10} = 9.313; 32 ≤ ε^{−1/12} ⇔ ε ≤ 2^{−60}; (11/12)·9.3 = 8.525 |
| Iteration, number k of stages | VALID: 34/ln(5/4) = 152.4; √2·5·e^{34ε} < 8; k = 0 included |
| Theorem 8, "in particular" | VALID with C = 153, constant 8, C′ = 8e^{153} |

## Working record, Section 6
| statement | result |
|---|---|
| Parameters: n, t_n ≥ 7/8, ΣN_k ≤ m/8, N_n ≥ 2 | VALID: 4 ln 2 = 2.773 < 2.8; 64/κ = 6144Λ²/η² < (80Λ/η)²; ⌊z⌋ ≥ z/2 for z ≥ 1 |
| Reserves, (6.2), supplies, both signs | VALID (|x| ≤ 1.5Λ, ≤ m/4 indices above 4Λ, |R_0| ≥ 5m/8) |
| ‖δ‖ | VALID: 8/49 < 0.17, 16/96 = 1/6, sum 0.33η²γ² |
| Loss of R_k | VALID: (16/7)η/√96 < 1/2 |
| "This proves the proposition" | incomplete for a worst-case cost < 1 ((6.1) needs Λ ≥ 1): one sentence is missing, see necessary change 1 |
| Remark 6.1(a) (read only by its author) | true, but not proved by the text as it stands: (i) R_0 has to be defined with the larger possible level 2b_j√m; (ii) (1.9) contains v ∈ |b|V, hence |v| ≤ |b|, and the answers of the adversary violate this if he adds errors outside of {b_j > 0}. Both are repaired in necessary change 2 |
| Remark 6.1(b) | fine |

## Working record, comparison with the sheets
* N141 (lines 45–70, 190–194): Reduction Theorem, (R1)–(R3), complex constants 2c/π and 2/(πC), item (xix), Cc^{−6} ln(em) in (xviii): agree with Theorems 1, 2, 8 and with Section 1.2. The sheet has ln(em) ≤ exp(c_1/ε), the paper has c_1 = 1 with a larger C′: no contradiction.
* N141 (xix) mentions a second proof with the better constant 1+Cε^{1/4}. The paper does not mention it (optional improvement).
* N142: (xiii) = Theorem 3 and Proposition 3.2, (xiv)(a), (b), (c) = Corollaries 6, 7 and Theorem 5 (the sheet has δ ≤ 1/2 in the proof, the paper δ ∈ (0,1)), Reduction = Theorem 2(c): agree.

## Second pass (30 December, from 1:00 PT)
Sections 2, 3, 4, 4.1, 5, 6 were derived a second time line by line from main.tex. All statements VALID; no fatal and no major error. The earlier remark on S(u) was withdrawn. Remaining points (all minor or cosmetic): see the numbered list above.
* Credits, compared with [CPB, Sections 1.1, 1.4] (final, audited): Nazarov's theorem for C(T) is stated there "for real functions"; "large implies C-large for some C" is quoted there from [Na, p. 272] and is missing in the present paper although the abstract says "if and only if"; Bang's method is described there by the change of one sign (extremal choice), not as a random choice.
* Tests: Lemma 5.1(a), (b) at 2·10^6 random points (ε from 10^{−5} to 1/32): no violation. One step of Lemma 5.2 with 6·10^4 random w, v: no violation. The adversary of Remark 6.1(a) in the repaired form (necessary change 2) was simulated against random solvers: reserves disjoint and refilled, all levels ≤ t_k for both signs.
* Fort's theorem (upper semicontinuous, nonempty compact values, Baire space → metric space: continuous on a dense G_δ) and the theorem on convex series (int C = int cl C for ideally convex sets) agree with their use; checked from secondary sources.
* Fort's paper was opened (publi.math.unideb.hu, scan): its Theorem 2, "If f is upper semi-continuous on T, then f is continuous at points of a residual set" (f with nonempty compact values in a metric space), is what the proof of Proposition 3.2 needs; ℰ is a complete metric space, so a residual set contains a dense G_δ.
