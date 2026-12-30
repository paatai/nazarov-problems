Curated by Paata Ivanisvili

# Paper audit 2 (hostile): `paper/centres-higher-dimensions` (N121, d ≥ 3), draft 0.1

**Verdict: ACCEPT WITH FIXES.** The fixes are two sentences (one in the abstract, one on a credit). All theorems, lemmas, constants, examples and programs are correct as printed. I found no gap.

*Text:* `main.tex`, 3471 lines, md5 `ca0748e54733ba67020b91bb4e8008cb` (the same file in the commit 6c9f31e88 of 30 December 2026, 05:06 PT); `main.pdf`, 72 pages, md5 `5d2311ca665e4bdf78064ed3596f60cf`; sheet N121 version 2, md5 `81b6156653f5372b846d7ecb52bd04df`.
*Auditor 2, independent of auditor 1; I did not open his report.* Finished: 05:07 PT, 30 December 2026.

*Method.* I read all of `main.tex`, derived every proof, evaluated every inequality with a numerical constant myself, ran all programs, read their sources against the text, wrote an own program for each statement that is taken from a computer, tried to refute the theorems numerically, and compared quotations with the sources and with the sheet.

## 1. Statements

Numbers are those of the PDF. "Derived" means: I wrote the proof down myself from the statement or line by line, with all constants recomputed.

| Statement | Verdict | What was recomputed |
|---|---|---|
| Theorem 1, d ≥ 6 (Section 3) | VALID | Lemma 3.1; Chebyshev step (Δ = 0 for d ≥ 6, since κ₆ = 0.835543 > 0.797885); c₁(6) = 1.737715; ϱ̄ < 0.65032; A < 1.781; ℓ(0.6) < 0.46038; 0.03774; 0.01740; ξ < 0.10470; 0.15486; D/ϱ_m ≥ 0.41917 > 1/n |
| Theorem 1, d = 5 | VALID | κ′ = 0.568404, c_* = 0.908451, D_* = 0.244132, C_* = 1.152582; Case 1: 0.40449 > 0.317184; Case 2: 0.28302 > 0.152067 |
| Theorem 1, d = 4 (Section 4): Lemma 4.1, (4.1)–(4.9), Proposition 4.2, Remark 4.3 | VALID | κ′ = q − 6/q, c_* = 2 − 4/π, C_* = 5 − 4/π − 3π/4; μ has mass 2 − 4/π and first moment 3/2 − 3/π; x₀ = 0.42153; case T ≤ ϱ/2: 0.4649 > 0.456855 |
| Theorem 1, d = 3 (Section 5): Lemmas 5.1–5.6, Proposition 5.7 | VALID | e, e′, e″ (β_* = −2/√77, e′(β_*) = 0.2750845, max e = 0.05584049); k(t), ∫k = −π/6; spindle; (5.12)–(5.29) term by term |
| Proposition 5.8 (Statement (C)), Lemmas 5.10–5.12, Proposition 5.13 | VALID | W: length 2.8108·10⁻¹⁰, loss 5.946·10⁻¹⁵ < 6·10⁻¹⁵, cell 30933, position 0.32360, gain 3.845·10⁻⁷; closed forms of Z, Θ, Λ, r₀, r₁, r₂; sums of the table in 5.23 |
| Lemma 5.9 and Section 5.12 (m ≤ 10⁻⁵ by hand) | VALID | 95.19 < 96, 202.14 < 203, 19.82 < 20; I₊ = 1/18 + 31π/1152 = 0.1400949; 0.0514788; 10.9463; 179.85 + 51.97 + 4.93 < 240 |
| Theorem 3 (Section 6): Lemmas 6.1–6.11, Remark 6.12 | VALID | J(χ) (all logarithms), true minimum of (J−1)/sin²χ is 0.18841 > 0.17, the 22 numbers of the table; A_d = 1 − 7.88235/d; d = 12: e₀ = 1.044156, ϑ = 1.975180, Y ≤ 0.68296, bracket ≥ 6.8529; d ≥ 13: e₀ = 0.834291, ϑ = 2.583613, Y ≤ 0.0378; d = 11: Y ≈ 140.4 |
| "Best possible" (6.11), "false for d = 3" (6.12) | VALID | circumballs of the cones, heights 1/d and (2/3)(1 − η/2), (1+η)/3 against (1+πη/4)/3 |
| Theorem 2 (Section 7): Proposition 7.1, Lemmas 7.2, 7.4, 7.5, 7.7, 7.9, 7.10, Proposition 7.12 | VALID | cases A and B of the decomposition, W(β,χ), 16G²+2(1+3t)G ≤ 8, t₀.₅₆ = 0.554286, 0.170992 < 0.1711, table of φ₂ (seven intervals), Lipschitz bounds (7.26), tents, Γ₂, F, B_L, B_R, 0.27839 < 0.279, 0.26201 < 0.263 |
| Lemmas 7.3, 7.6, 7.8, 7.11, 7.13 (computer assisted) | VALID | see Section 4 of this report |
| "½ is best possible" (7.9) | VALID | g at 1/4, o at 1/2, mean width → 1/2 |
| Theorem 4 (Lemma 8.1), Corollary 8.2 | VALID | support points of K₁ and K₀, monotonicity in τ, derivatives (8.1), limits 2 and 1; equality bodies are convex, have R = 1 and diameter 1 (α ≤ π/6) |
| Theorem 5 (8.2–8.4), Lemma 8.3, Table 3, Remark 8.4 | VALID | both cases C ≥ S and C < S; S_d, ϑ_d, k_d, r_d; quotients 0.8775 ≤ 0.89 and 0.8222 ≤ 0.84; flat bodies: (z,0) is the only incentre |
| Theorem 6 (a), (b), Lemma 9.1 | VALID | Ê₃ = 0.654508, Ê₄ = 0.698484; the two-line proof of R² + \|s−o\|² < (w̄/2γ_d)² is correct |
| Theorem 6 (c), examples (i)–(v), Remark 9.2 | VALID | K_ε: volumes and areas, \|g_k − z\| ≤ m/(m+k+1)·diam L; order of the limits (first m, then ε, then k) is right |
| Table 1, Table 2 | VALID | Table 1 in ball arithmetic; Table 2 agrees with Table 1 of [Five] for d ≥ 3 |
| Lemma 2.1, quoted facts of Section 2 | VALID | limits for thin cones, constants 1/3, 3π/16, 4/5, 1/2 |

**No statement is false, no constant is wrong, and I found no gap.**

## 2. Necessary changes (two sentences; no mathematics is concerned)

**N1 (minor, abstract, line 70).** "For the entries that remain open we give explicit bounds" is not quite true: the pair g, o and the diameter is open for d ≥ 4 (Section 11), and for this entry the paper contains only the limit in Theorem 6(c); explicit bounds are in [Five, Theorem 4(a)].

OLD:
```latex
For the entries that remain open we give explicit bounds, and we show that for the diameter and the circumradius
```
NEW:
```latex
For the entries that remain open, except for the centroid and the circumcentre relative to the diameter, we give explicit bounds, and we show that for the diameter and the circumradius
```

**N2 (minor, credit, Section 1.5, line 170).** [MRTY, Theorem 1.1] contains only the bounds by the width and by the diameter. The entries D_d/γ_d and 2D_d of the first row are derived in [Five, Section 3.1].

OLD:
```latex
The entries without a number of a theorem are from \cite{Five}, those for $g$, $b$ from \cite{MRTY}, and the entry for $s$, $g$ and the width from \cite{Iva}.
```
NEW:
```latex
The entries without a number of a theorem are from \cite{Five}, except that the bounds for $g$, $b$ by the width and by the diameter are from \cite{MRTY}, and the bound for $s$, $g$ by the width is from \cite{Iva}.
```

## 3. Optional improvements

**O1 (new information on the first open question; Section 6.12, after its last sentence, line 2178).** The text shows that the inequality fails for d = 3, but not by how much, and it does not say why d = 3 is special. I can offer two facts.
(a) First order for thin cones (radius η, height 1): |c(∂K)−o| = (½ − 1/d) + η/d + O(η²) and w̄ = γ_d + η∫|u′|dσ + O(η²) with ∫|u′|dσ/γ_d = √π Γ(d/2)/Γ((d−1)/2). Checked numerically for d = 3, 4, 5, 7, 11.
(b) For d = 3 thin cones (at most 0.33577) are far from optimal. The polytope below gives 0.359660…; I computed its facets with rational numbers, and b, w̄ in ball arithmetic (poly3_cert.py): b = (0, 0.4803444…, 0), w̄ = 1.3355481…. (Facets: two trapezoids over the edge from (−1,0,0) to (1,0,0), the rectangle of the four points with y = 14/15, and six triangles; 8 vertices, 15 edges, 9 facets.) This does not concern any statement of the paper; Theorem 3 only says that the inequality fails for d = 3.

OLD:
```latex
So the inequality of Theorem~\ref{t:bo} is false for $d=3$.
```
NEW:
```latex
So the inequality of Theorem~\ref{t:bo} is false for $d=3$.

\begin{remark}
(a) Let $K_\eta$ be the cone of Section~\ref{s:H2-2.8}. In the same way one finds for every $d\ge3$ and $\eta\to0$
\[
\frac{|c(\partial K_\eta)-o(K_\eta)|}{\wb(K_\eta)}=\frac{d-2}{2d\gamma_d}\Bigl[1+\Bigl(\frac2{d-2}-\sqrt\pi\;\frac{\Gamma(\frac d2)}{\Gamma(\frac{d-1}2)}\Bigr)\eta+O(\eta^2)\Bigr].
\]
The coefficient of $\eta$ is $2-\frac\pi2>0$ for $d=3$, and it is negative for $d\ge4$. So thin cones are counterexamples only for $d=3$.

(b) For $d=3$ there are bodies that are worse than thin cones. Let $K$ be the convex hull of the eight points $(\pm1,0,0)$, $(\pm\frac35,\frac45,0)$, $(\pm\frac2{15},\frac{14}{15},\pm\frac13)$ of the unit sphere. It contains two antipodal points of the sphere, so $o(K)=0$. One computes $c(\partial K)=(0,\,0.48034\ldots,\,0)$ and $\wb(K)=1.33554\ldots$. So the quotient is $0.3596\ldots$, and the sharp constant for $d=3$ is at least $0.3596$. (Numerically, the convex hull of a diameter and an elliptic cap of the ball gives $0.376\ldots$.)
\end{remark}
```

**O2 (Section 7.8.3(g), line 3062).** Condition (5) is condition (3) again, because ℓ_Z is the lower end of the interval for the sum.

OLD:
```latex
\item[(5)] $\frac18\ell_Z>\frac35$, against \eqref{e:H2-6.4};
```
NEW:
```latex
\item[(5)] $\frac18\ell_Z>\frac35$ (this is condition (3) again, tested for the number $\frac18\ell_Z$ that is used in (6));
```

**O3 (Section 7.8.3, last remark, line 3079).** It helps the reader to know how much room the two statements have. Numbers from my programs (own_B.cpp, own_Cmin.py).

OLD:
```latex
So $-0.02$ cannot be replaced by a positive number.)
```
NEW:
```latex
So $-0.02$ cannot be replaced by a positive number. By a numerical minimization the smallest value of $F$ minus the cost is about $-0.0061$, at $\eta=0$, $\rho_1=\rho_2\approx0.456$ and $S\approx-0.325$; and in Lemma~\ref{l:H2-12.3} the number $0.0201$ may be replaced by $0.032$. So there is much room in both statements.)
```

**O4 (Section 7.8.2, line 2994).** The variable G′ is not needed: A is affine in G′ with the slope 3κ/(2C) − 8 ≤ 3/0.693 − 8 < 0.

OLD:
```latex
On every other box the program proves $A>0.0201$ for all its points with one pair $\gamma,\gamma'$
```
NEW:
```latex
(As $\kappa\le2$ and $C\ge\sqrt{1-0.72^2}>0.69$, the slope $\frac{3\kappa}{2C}-8$ of $A$ in the variable $G'$ is negative; so only the largest $G'$, that is $\min(\frac35,G_*(S'))$, would have to be considered.) On every other box the program proves $A>0.0201$ for all its points with one pair $\gamma,\gamma'$
```

**O5 (Remark 4.3).** My minimization gives 0.0975 for the difference and 0.379 for the right side (ϱ = 1.13, A = 3.95, T = 1, σ(0) = 0.38).

OLD:
```latex
differ by at least about $0.09$, while the right side is about $0.37$.
```
NEW:
```latex
differ by at least about $0.09$, while the right side is about $0.38$.
```

## 4. Programs

**4.1 Programs of the paper, all run here** (sources in `code/`, md5 of `main.tex` as above; 4 threads where possible). I read the sources of `cert_N121_d3_sb_iv.cpp`, `thm2_region1.cpp`, `thm2_region2.cpp`, `ivl.hpp`, `nu_table.py`, `partA_radius.py`, `partA_main.cpp`, `partA_ends.cpp`, `partA_small.py`, `thm5_values.py`, `thm1_numbers.py`, `d3_constants.py` against the text: they compute what the text says, and every shortcut goes in the safe direction.

| Program | Result here | Printed in the paper |
|---|---|---|
| thm1_numbers.py | all True | – |
| nu_table.py | same table | – |
| thm2_region1.cpp / thm2_region2.cpp | 102822 / 2190796 boxes, 0 not verified | the same |
| theorem2_own.cpp | 122511 + 2232116 boxes, proved | 2354627 = the sum |
| cert_N121_d3_sb_iv.cpp (one run, 4 threads) | 729924 boxes, 0 open, PROVED | 743945 in 17 parts, one thread; the text says that the number can differ |
| cert_N121_d3_sb_iv_log.cpp, then check_N121_d3_sb_boxes.cpp | 728488 boxes, 0 open; STATEMENT (C) CONFIRMED, 0.00104 | 729232; 0.00104 |
| d3_constants.py | 34 of 34 | – |
| partA_radius.py, partA_small.py | proved, −0.0126, 32 intervals, margin 0.00014 | the same |
| partA_main.cpp, partA_ends.cpp | 5091 and 218082 boxes, proved | the same |
| own_h2_BC.cpp | 4832 and 263574 boxes, proved | – |
| thm5_values.py | verified for 3 ≤ d ≤ 7, false for d = 8 | the same |

**4.2 My own programs, one for each statement that is taken from a computer** (they are not in the shared folder, because the task names only this file; I can deliver them). "Proof (fl.)" means: a complete cover by boxes in ordinary floating point numbers, where every accepted inequality has an explicit reserve that is far larger than all rounding errors; it is not formally verified interval arithmetic. "Balls" means ball arithmetic.

| Statement | My program | Result |
|---|---|---|
| Proposition 4.2 (d = 4) | own_d4_cover.cpp: other partition (T/ϱ ≤ 5/2 and T/ϱ ≥ 5/2), 5 nodes, uniform for ϱ → 0, reserve 10⁻⁸ | proved, 1090086 boxes, 0 failures. Proof (fl.) |
| the same | own_d4.py, minimization over ϱ, σ, A (heuristic) | smallest slack 0.0975 at ϱ = 1.13, T = 1 |
| Statement (C), d = 3 | own_C.cpp: own closed forms in 1−y, table of 𝖤⁺ in the parameter β (nodes q = −e′(β), no root finding), 48 × 16 cells, own test of the cover and of the tiling, long double intervals | 3242802 start boxes cover 𝒟; tiling: 0 exceptions; 2560505 excluded boxes, all contradicting Lemma 5.3 or Lemma 5.9; 728488 boxes with min ℋ > 0, smallest ℋ/m₂² = 1.03·10⁻³; 0 failures. Proof (fl.) |
| Lemma 7.3 | own_71.py | proved, 729 pieces (balls); largest value on a grid: −0.014894 at s = 3/5 |
| Lemma 7.6 | own_72.py (quadrature, 25 digits) | A₁(−0.99) = 0.268393, A₁′ = −5.17470; A₁(−0.9) = 0.158365, A₁′ = −0.419084; A₁(−0.1) = 0.0950774, A₁′ = −0.00372085; (1)–(4) true, smallest margin 1.8·10⁻⁴ |
| Lemma 7.8 | own_73.py: closed form of J_φ₂ compared with a direct quadrature of the definition (difference 2·10⁻¹⁵), then 96 intervals for ρ × 20000 points with the Lipschitz bounds (7.26) | holds after all losses with margin 0.00199. Proof (fl.) |
| Lemma 7.11 (statement (B)) | own_B.cpp: only G′ = min(3/5, G_*(S′)) is needed; 80 other nodes | proved, 2332 boxes; also proved with 0.032 in place of 0.0201 (4930 boxes). Proof (fl.) |
| Proposition 7.12 / Lemma 7.13 (statement (C)) | own_C2.cpp: no derivatives, reserve 10⁻⁹ | proved, 196686 boxes. Proof (fl.) |
| the same | own_Cmin.py: the original F, all variables, 3·10⁷ samples and local minimization (heuristic) | min(F − cost) = −0.00610, largest \|S\| = 0.5735 |
| Tables 1 and 3 | own_8.py (balls, sign of the derivative certified on 4000 cells) | all entries right, also the directions of rounding |

**4.3 Attempts to refute the theorems.** (i) Polytopes in ℝ³ with 4 to 8 vertices, local maximization of 11 quotients; (ii) bodies of revolution in ℝ^d with concave piecewise linear profiles, d = 3, 4, 5, 6, 8, 12, 13, 20, and for the pair b, o all d from 4 to 11; (iii) for b, o also bodies {(x,y,z): (x,y,\|z\|) ∈ K′} that contain a diameter of the circumscribed ball, 3 ≤ d ≤ 12. No quotient is above a proved constant. The pair b, o and the mean width: for d = 3 the constant 1/3 is exceeded by the factor 1.079 (certified, see O1) and numerically by 1.129; for 4 ≤ d ≤ 11 I found no counterexample (thin cones give the largest values, up to 0.9984 times the constant at finite radius; family (iii) gives at most 0.948 for d = 4 and less for larger d). So my experiments support "yes" for the first question in Section 11.

## 5. Comparison with the sheet N121 (version 2)

The first page, Table 2, Theorems F, G, H (higher dimensions, Steiner point, limits), Theorem B(b), (e), the ideas of the proofs and the list of open entries agree with the paper: same constants, same ranges of d, same open entries. The count 10 / 11 / 13 / 12 of open entries is right. No change is necessary. One optional addition (list "What remains open", (3)):

OLD:
```latex
for $d=3$ it is larger than this number, which is $\frac13$.
```
NEW:
```latex
for $d=3$ it is larger than this number, which is $\frac13$: the convex hull of the points $(\pm1,0,0)$, $(\pm\frac35,\frac45,0)$, $(\pm\frac2{15},\frac{14}{15},\pm\frac13)$ gives $0.3596\ldots$.
```

## 6. Sources and formal points

*Opened in full text:* Durocher's thesis (page of the author, 260 pages): Theorem 4.22 (lower bound (405+51√17)/512) and Conjecture 4.23 are quoted correctly, the upper bound 2 is there from Lemma 4.4, the plane case is Theorem 4.20. arXiv:1909.00782 (Böröczky, Hug): Theorem 1.4 (i) is Linhart's inequality with equality for segments, (ii) is the stability with constants "depending on n": described correctly. arXiv:2611.11635: Theorem 1.1 (width and diameter; see N2). arXiv:2305.15646: concluding remarks. Companion papers [Five] (Theorems 2, 3, 4, 5(b), Remark 9.4, Section 10, Section 3.1), [Plane], [Iva]: contents and numbers as quoted.
*Only bibliographic data (Crossref: title, volume, pages, year, all right):* Linhart, McMullen, Steinhagen, Durocher and Kirkpatrick, Nazarov–Ryabogin–Yaskin, Johansson, Schneider, Böröczky–Hug. *Not opened:* the texts of Linhart, McMullen, Steinhagen, Sz.-Nagy, Croft–Falconer–Guy and Schneider's book. The numbers of Schneider's sections (7.1, 7.4, Chapter 7) and Steinhagen's constants are the usual ones.
*Formal points:* author and pdfauthor right; sentence in the acknowledgments right and no other name of a technology company or AI product; no e-mail address; 72 pages, no "??", no text in the margins; every bibliography item is cited, no undefined or double label. The letters Λ, μ, σ, T, W have different meanings in different sections; Sections 5.1, 6.1, 7 and 7.4 warn the reader, so I propose no change.
