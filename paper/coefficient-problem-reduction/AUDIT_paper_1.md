Curated by Paata Ivanisvili

# Paper audit 1 of `paper/coefficient-problem-reduction` (N141, N142)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. Nine minor changes: seven in the paper (two of them close small gaps, in the proof of Proposition 9 and in Remark 6.1(a)), one each in the sheets N141 and N142. All theorems are true as printed. Finished Wed Dec 30 01:11:11 AM PST 2026.
Text read: project branch, commit 288ab1c94 (paper last changed in 9477d62af), main.tex md5 e85806c71d56366b2e11f03e7ef97c93 (513 lines). Started Wed Dec 30 12:52:27 AM PST 2026. Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of the second auditor was not opened.

## 1. Table of statements

| Statement | Result | Remark |
|---|---|---|
| Theorem 1 | VALID | all constants recomputed |
| Remark on completeness (Baire; read before by its author only) | VALID | |
| Theorem 2 (a), (b), (c), (d); the remark on φ and ϕ after (1.4) | VALID | |
| Theorem 3, Corollary 4, Lemma 3.1 | VALID | |
| Proposition 3.2, Remark 3.3 (a), (b) | VALID | |
| Theorem 5, Corollaries 6 and 7 | VALID | |
| Examples (1), (2) and Section 4.1 (read before by its author only) | VALID | |
| (1.9), Lemmas 5.1 and 5.2, Theorem 8, Remark 5.3 | VALID | also tested by a program |
| Proposition 9 | VALID WITH FIX | the proof does not treat strategies with total cost < 1 (Change 2) |
| Remark 6.1(a) (read before by its author only) | VALID WITH FIX | the statement is right; one step of the argument is missing (Change 3) |
| Abstract, introduction, credits | VALID WITH FIX | five sentences (Changes 1, 4–7) |
| Sheets N141, N142 | VALID WITH FIX | one unproved claim on complex scalars (Change 8), two sentences (Change 9) |

## 2. Necessary changes (numbered: old text, new text)

Each old text occurs exactly once. With Changes 1–7 the paper compiles without warnings (13 pages; tested on a copy).

**Change 1** (minor; abstract, line 40). The weights τ_j tend to 0, so the functionals x_j/τ_j are not "slightly changed" for large j.
Old:
```latex
on which the same two conditions hold for slightly changed functionals;
```
New:
```latex
on which the same two conditions hold, with almost the same constant, for the functionals $x_j/\tau_j$ with suitable weights $1\ge\tau_1\ge\tau_2\ge\dots>0$;
```

**Change 2** (minor (small gap); proof of Proposition 9, line 438). (6.1) and the argument are for Λ ≥ 1. A strategy whose worst total cost is < 1 is not covered. It costs at least 1/(1+η) ≥ 2/3, because ‖x‖ ≥ 1 at the end, and with this the bound follows.
Old:
```latex
This proves the proposition: a strategy that always wins with a total cost of at most $\Lambda$ needs the opposite of \eqref{eq:game}, hence $\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.
```
New:
```latex
This proves the proposition. Indeed, let $\Lambda_0<\infty$ be the total cost of a winning strategy in the worst case. We have $\|x\|\ge1$ when the solver wins, and a move with the cost $\gamma$ increases $\|x\|$ at most by $(1+\eta)\gamma$; so $\Lambda_0\ge\frac23$. For $\Lambda=\max(\Lambda_0,1)\le\frac32\Lambda_0$ the opposite of \eqref{eq:game} holds, hence $\Lambda_0\ge\frac23\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.
```

**Change 3** (minor (small gap); Remark 6.1(a), line 470). The cost of a move in the proof is γ = ‖y1_S‖, not |b|. And for an index j of the supply R₀ with 2b_j√m > t₀ the smaller new level can be larger than t₀, so that |δ_j| ≤ t₀ fails; such j must be left out. The sentence is in the working text (`audit_hostile_A.md`, end of Section F) and was lost.
Old:
```latex
(a) By the same proof, with the cost $2|b|$ in place of $|b|$ and $\frac\eta2$ in place of $\eta$, all corrections
```
New:
```latex
(a) By the same proof, with $\gamma=2|b|$ and with $\frac\eta2$ in place of $\eta$, all corrections
```
Old:
```latex
and an index of $R_k$ is counted in $l_k$ if $2b_j\sqrt m>t_k$. In the supply the adversary chooses the signs of the $v_j$ with $b_j>0$ such that the smaller level occurs for $\eps=1$ if $j\in A$ and for $\eps=-1$ if $j\in A'$.
```
New:
```latex
and an index of $R_k$ is counted in $l_k$ if $2b_j\sqrt m>t_k$; so \eqref{eq:pay} holds with $\gamma=2|b|$. Let $R_0$ be the set of all other $j$ whose possible new levels are at most $t_0$. Since $2b_j\sqrt m>t_0$ for at most $\frac m{16}$ indices, again $|R_0|\ge\frac m2$. In the supply the adversary chooses the signs of the $v_j$ with $b_j>0$ such that the smaller level $b_j\sqrt m-x_j$ occurs for $\eps=1$ if $j\in A$ and for $\eps=-1$ if $j\in A'$, and he lowers it to $t_k$ if it is larger.
```

**Change 4** (minor; Section 1.3, line 156). Nazarov's ψ_j and f are real; the paper allows complex scalars and speaks of characters in the same sentence.
Old:
```latex
For $X=C(T)$ the second question has a positive answer for all Bessel families in $L^2$, by Nazarov's theorem \cite[Part~3]{Na}, and for characters on the circle and homogeneous spaces it follows by the known argument
```
New:
```latex
For $X=C(T)$ and real functions the second question has a positive answer for all Bessel families in $L^2$, by Nazarov's theorem \cite[Part~3]{Na}; for complex functions see \cite[Section~1.3]{MM}. For characters on the circle and homogeneous spaces a positive answer follows by the known argument
```

**Change 5** (minor (false as printed); Section 1.3, line 132). For one V ⊂ ℝ^m all 2^m sign vectors form a finite list. Proposition 10 of [CPB] excludes lists of bounded length.
Old:
```latex
they cannot be taken from a finite list in general, even if $L(V)=1$.
```
New:
```latex
they cannot be taken from a list whose length has a bound that does not depend on $m$, not even if $L(V)=1$.
```

**Change 6** (minor; Section 1.5, line 184). In Bang's method the signs are not random; they maximize a functional.
Old:
```latex
Random signs are a classical tool for the coefficient problem, from de~Leeuw, Katznelson and Kahane to Bang's method in \cite{Na}. There they are used to find a solution. Here they remove the interaction
```
New:
```latex
The choice of signs is a classical tool for the coefficient problem: de~Leeuw, Katznelson and Kahane use random signs, and in Bang's method in \cite{Na} the signs are chosen such that a functional is maximal. There the signs are used to find a solution. Here random signs remove the interaction
```

**Change 7** (minor; Section 1.3, line 144). (1.8) forbids a wrong sign of the size of v at far indices, not only one that is "much larger than v".
Old:
```latex
So the approximations $F_i$ may be much too large at far indices, but they must not have the wrong sign there and be much larger than $v$.
```
New:
```latex
So the approximations $F_i$ may be much too large at far indices, but there a part with the wrong sign must be small compared with $v$, and everywhere it must be at most a constant times $|v_j|$.
```

**Change 8** (minor, but an unproved statement; sheet N141, line 93, Reduction Theorem). "The same is true" includes (R2), "if and only if". For complex X only "if" is proved: φ_ℂ(c) ≤ φ_ℝ(2c/π). The sheet says itself in the part "Open" that the converse is not known, and `audit_hostile_main.md` (Issue 1) says so, too. The paper is right (Theorem 2(b) uses φ_𝕂).
Old:
```latex
For complex $X$ the same is true with FD-Q3 for the same real bodies, if $c_0<c$ is replaced by $c_0<2c/\pi$ in (R1), and $c_0<1/C$ by $c_0<2/(\pi C)$ in (R3).
```
New:
```latex
For complex $X$ the statements (R1), (R3) and the ``if'' part of (R2) are true with FD-Q3 for the same real bodies, if $c_0<c$ is replaced by $c_0<2c/\pi$ in (R1), and $c_0<1/C$ by $c_0<2/(\pi C)$ in (R3). The conjecture for all complex spaces is equivalent to the complex form of FD-Q3, for absolutely convex bodies in $\mathbb C^m$; we do not know whether it implies FD-Q3.
```

**Change 9** (minor; sheet N142, lines 125 and 123). As Changes 7 and 4.
Old:
```latex
So the $F_i$ may be much too large at far indices, but they must not have the wrong sign and be much larger than $v$ there.
```
New:
```latex
So the $F_i$ may be much too large at far indices, but there a part with the wrong sign must be small compared with $v$.
```
Old:
```latex
For $X=C(T)$ the answer is yes for all Bessel systems \cite[Part~3]{N97}; new are the invariant subspaces.
```
New:
```latex
For $X=C(T)$ the answer is yes for all Bessel systems (\cite[Part~3]{N97} for real functions; for complex functions see (vii)); new are the invariant subspaces.
```

## 3. Section by section: derivations

**Section 2.1, Theorem 1 (every step derived again; correct).** Order of choice n₁, 𝒲₁, n₂, 𝒲₂, …: (2.4) for n_k involves only 𝒲₁,…,𝒲_{k−1}, which exist when n_k is chosen. (2.3): compactness of the unit vectors b ≥ 0 supported in J_k; correct. Target: Σa_j²/τ_j² ≤ |a|²+Σ_k(1−|a|²)2^{−k} = 1. E N²: factor (σ_k/σ_l)² = r^{2(l−k)}; l ≤ k+1 gives ≤ r² (Bessel for G_k); for l ≥ k+2 (2.4) with the index l−1 is allowed because k ≤ l−2; term ≤ β2^{−(l−1)}r^{2−2k} ≤ β2^{−(l−1)}, sum over l ≥ 3 equals β/2; (1+β)²+β/2 = 1+5β/2+β² ≤ 1+3β for β ≤ 1/8. E A ≥ Σ_lθ_l·(1−β)cθ_l = (1−β)c. (1−β)−(1−4β)(1+3β/2) = 3β/2+6β². |s_k| = θ_k/N(F_ε), Σ|s_k|² = N^{−2} ≤ (βc)^{−2}. 1−r^{−2} = β(2+β)/(1+β)² ≥ 1.679β at β = 1/8. (βc)^{−1}(2/(3β))^{1/2} ≤ c^{−1}β^{−3/2} = 8δ^{−3/2}c^{−1}. Degenerate cases (θ_k = 0, b = 0, K = ℂ) are harmless.
**Remark on completeness.** Correct: W is a compact metric space, W = ∪_n(W∩E_n) with E_n = span(ψ₁,…,ψ_n); some W∩E_n has a relative interior point w₀, and w₀+t(w−w₀) ∈ E_n for small t gives W ⊂ E_n; then (1.7) fails for b = e_{n+1}.
**Section 2.2, Theorem 2.** Preliminary remark, (a), (b), (c), (d) derived again; correct. In (a) the finite case uses d(V) ≥ c and φ(c) ≤ φ(c₀) ≤ 8δ^{−3/2}c^{−1}φ(c₀). In (b) the target (2^{−n}aⁿ) has norm 3^{−1/2}; ‖v_n‖ > 4ⁿ/2ⁿ. (c) and (b): if c₀ < c/2, replace it by c/2 (φ is nonincreasing). (d): mean of |Re(e^{iϑ}z)| is 2|z|/π.
**Section 3.** Lemma 3.1 (Steps 1, 2), Corollary 4, Theorem 3 (Baire in ℰ, u₀ = a+t(u₁−a) gives a relative interior point with |u₀| < 1), Proposition 3.2, Remark 3.3(a), (b): correct. Fort's theorem gives a residual set; the points of continuity of a map into a metric space form a G_δ, and ℰ is complete, so "dense G_δ" is right.
**Section 4.** Theorem 5: (1−θ)(1−κ)−Mθ−δ/2 ≥ 1−θ−κ−Mθ−δ/2 = 1−δ; correct for all δ ∈ (0,1). Corollaries 6 and 7: correct (the order of the subsequences is right: first (G_n) with v_j = lim x_j(G_n), then for fixed i a further one). Section 4.1: h_ϱ = ½(1+Re χ_ϱ/d_ϱ) equals 1 only on ker ϱ; the kernels of finitely many ϱ shrink to {e} by compactness, so high powers of products concentrate; T_n is self-adjoint in L², and t_{nπ} is real; correct.
**Section 5.** (1.9), Lemma 5.1(a), (b) (also the majorant (5.1) for y < 0 and y > T), Lemma 5.2 (Φ ≤ 12ρ, gain 3E−32εE ≥ 2E, ≤ 6ρ^{−1/2} steps, 6ρ^{1/4}), the ten starting stages (2^{12}ρ^{3/2} ≤ ρ^{5/4} iff ρ ≤ 2^{−48}; (5/4)^{10} = 9.313; 32ε ≤ ε^{11/12} iff ε ≤ 2^{−60}; 9.3·11/12 = 8.525), the iteration and 34/ln(5/4) = 152.4 ≤ 153, 5√2 e^{34ε} ≤ 8: correct.
**Section 6.** Proposition 9: all constants recomputed ((80Λ/η)² ≥ 6144Λ²/η²; 4 ln 2 = 2.7726 ≤ 2.8; 2(2η/7)² = 0.1633η²; exceptional part η²/6; loss (16/7)·η/√96 ≤ 0.117); correct for Λ ≥ 1; see Change 2 for strategies with total cost < 1. Remark 6.1(a) (read so far by its author only): derived again, correct: with x_j = |w_j|√m, γ = 2|b| one has γ² = m^{−1}Σ(2b_j√m)², the error is ≤ (η/2)γ, both new levels are ≤ 2b_j√m, and the supply R₀ has to be restricted to indices with 2b_j√m ≤ t₀ (at least 9m/16 of them); see Change 3.

## 4. Quotations and credits

| Source | Opened? | Result |
|---|---|---|
| Nazarov 1997 | author's English text coe.tex (author's server, md5 c3402904982be7cf9e50b36405998875; the archived copy and Math-Net did not answer) | definition, conjecture ("iff"), "quite old", both quotations word by word right. All functions there are real (ψ_j: T → ℝ), Part 3 (C(T)) included: see Change 4. Pages 272, 273, 282 of the Russian original not seen by me; they were compared with the original in `paper/coefficient-problem-u/AUDIT_paper_1.md` |
| Lust-Piquard 1997 | full text (web copy) | Example (c): the dual condition is equivalent to "ℓ² embeds in E₀(X)"; question (ii): is N(g) = inf{‖f‖ : |g| ≤ |f|} equivalent to a norm. The paper describes this correctly. The multiplier argument is her proof of Theorem 3(d) with Lemma 9 (for K(ℓ²), Cohen factorization); right as a reference for the argument |
| Heiman 1983 | abstract and extracts | C(G), G compact, ‖f‖_∞ ≤ C‖A‖₂, ‖f̂(σ)‖₂ ≥ ‖A^σ‖₂: correctly used ("for continuous functions on compact groups see") |
| Jameson 1972, Lifshits 1970 | Jameson: abstract, and the theorem as quoted by Borwein; Lifshits: Russian text of Theorem 1 | int C = int cl C for CS-closed sets in metrizable spaces, and for ideally convex sets in Banach spaces: correctly used |
| Fort 1951 | statement in three later papers | upper semicontinuous, compact values in a metric space, Baire space: continuity on a dense G_δ; correctly used |
| de Leeuw–Katznelson–Kahane 1977, Bang 1951 | not opened | bibliographic data right; the statements are those of Nazarov's and Heiman's texts |
| [LS] | yes | Question 1.4 and Theorem 1.5 have the stated content (for ℝ) |
| [CPB] v2.1 | yes | Theorem 8(b), Proposition 10, Sections 1.1 and 1.4: right. The proof of Theorem 8 is described correctly (b_j = 3ta_j > |w_j| on the bad set, level t → (1−6η)t with η = 2√ε, mass ρ → ρ^{3/2}). "Finite list": see Change 5 |
| [MM] v1.0 | yes | Corollary 4: L(V) ≤ C d(V)^{−6} ln(em): right |

"Random signs … to Bang's method": in Bang's method the signs are not random but maximize a functional; see Change 6. No wrong claim of novelty was found.

## 5. Comparison with the sheets N141, N142

*Verbatim statements* of both sheets: compared with the author's text, word by word right.
| Paper | Sheet | Agreement |
|---|---|---|
| Theorems 1, 2 | N141, Reduction Theorem (R1)–(R3) with proof; N142, Reduction | yes, except the "only if" of (R2) for complex X (Change 8). The bound ‖F‖ ≤ 8δ^{−3/2}c^{−1} is only in the paper. The complex case of (R1), d ≥ (2/π)(1−δ)c for the real parts, is right, and so is c₀ < 2/(πC) |
| Theorem 8 | N141, (xix), first statement, with proof | yes. "ln(em) ≤ exp(c₁/ε)" and "≤ e^{1/ε}" differ only in C′. The second proof named there (factor 1+Cε^{1/4}) is not in the paper; the sheet says who has read it |
| Corollary 4 | N141, (xvii)(b) | yes |
| Theorem 3, Proposition 3.2 | N142, (xiii) with proof | yes. The set S(a′) of the sheet (approximate solutions for all n and δ) equals the set defined by (3.2), by separation in ℝⁿ |
| Theorem 5, Corollaries 6, 7, Section 4.1 | N142, (xiv)(a)–(c) with proof | yes (Change 9). The proof of (c) on the sheet has other constants; checked: ½ − 1/7 − 1/8 = 13/56 ≥ 1/5, Mθ/(1−θ) = M/(8M+7) ≤ 1/7 |
| Proposition 9, Remark 6.1 | not on the sheets | nothing to compare |

Both sheets say that the questions are open. This is right.

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: exactly as prescribed, and no other name of a company or product. No e-mail address. My own build (three runs): 13 pages, no error, no undefined reference, no overfull box; its text is identical to that of the committed main.pdf. All 11 references are cited, and their data were compared where the source could be opened. Abstract: 1624 characters, with Change 1 1710 (below 1920). Both sheets compile without errors (N142: one overfull box of 1.8 pt, source line 103).
Program: `n141_AUDIT_paper_reduction_1_code/check_reduction.py` (output `.out`): constants of Section 2.1, Lemma 5.1 (2·10⁶ random cases each; for part (a), where floating point fails for tiny h, the six largest values of each of the 4000 batches were recomputed in 60 digits), one step of Lemma 5.2 against a searching adversary, Section 5.3, and the constants of Proposition 9 for 42 pairs (η,Λ): no violation. The proofs were checked by hand; the program is only a sanity check.

## 7. Optional improvements

1. Line 309: "at every target $u_0\ge a$" → "at every target $u_0\ge a$ with $|u_0|<1$".
2. Line 351: |·| has two meanings in one line; "and $|v|\le|b|$, so that" → "and the Euclidean norm of $v$ is at most $|b|$, so that".
3. Line 348: "have this property if" → "have this property after division by their integrals if".
4. Line 312: "This space is $C$-large for every $C>1$." → "This space is $1$-large." (each block is solved with the norm $|a^i|$).
5. Abstract: "eigenvectors of weakly compact operators" → "eigenvectors of the adjoints of weakly compact operators on $X$".
6. Line 154: "whose spherical harmonics have degrees in a given set" → "whose expansions in spherical harmonics contain only degrees in a given set".
7. Line 250: the remark on $c_0\ge\frac c2$ is needed for (c), not for (b) (there one can take $c_0=\frac c2$); move it behind the sentence on (c).
