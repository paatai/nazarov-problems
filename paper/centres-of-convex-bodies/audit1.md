Curated by Paata Ivanisvili

# Paper audit 1 — `paper/centres-of-convex-bodies`, draft 1 (N121)

"Sharp bounds for the distances between five centres of a convex body"

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 7.

Final version, 22 December 2026, 14:00 PT.

I read every line and derived every step again. All theorems, propositions, lemmas and entries of the table are correct as printed, and all proofs are complete and correct. The three programs were rerun and give the same output. No inequality was violated in the tests on random bodies.

| | |
|---|---|
| audited `main.tex` | md5 `cbcfca89246f3fc5b3ab905144a42d47`, 1186 lines, 25 pages; unchanged at the end of the audit |
| fixes | `code_audit1/fixes.diff` (`patch -p1` inside the paper folder), md5 `8395e4d9295f914d1b074219ec77c898`. The patched copy compiles in three runs without any message, 25 pages; no number of a statement or formula changes |
| optional additions | `code_audit1/optional.diff`, md5 `aff9e867d6398de725b1532190bb3c55` (apply after `fixes.diff`; 25 pages, no messages). Section 5; needs a second check |
| controls | six scripts in `code_audit1/` with their outputs. Evidence only; no proof uses them |

Of the project files I read `STATUS.md` and, for one citation, the lines on Dekster, Franzsen and Sz.-Nagy in the reports of the targets.

## 1. Statements and proofs

### 1a. The points that `STATUS.md` asks to check first

| Place | Result |
|---|---|
| **Lemma 6.1**, Cases A and B | **Complete and correct.** Case B with 𝓑(w,w) = 0: 𝓑 ≥ 0 on L with equality only on ℝw; if p₁ = −w/\|w\| is omitted, z is a positive multiple of w, and at least two points remain, since p₂ = z would lie in the closed cone |
| **Proposition 6.2**, Steps 1–4 | **Complete and correct.** Step 2: cot β_max = cot(φ₀−δ), and δ < a₀ gives s < s₊. Step 3: the recession directions of the region between the two rays have ℓ₁ > 0, so the polygon is bounded and its vertices are the four points named. Step 4: (6.8) and G′ = nd sin^{n−1}χ (1−cos χ)[η − s/d − ℓ₁(χ)] derived again; the cases β̄ ≤ χ_*, β̄ > φ₀+a_s, χ > β̄ are all covered |
| Lemma 6.3, (6.9), uniform form, (6.10) | correct; all formulas of Section 6.4 compared with `circumradius_functions.py`, they agree |
| **Section 7.2** (new; d ≥ 10) | **Complete and correct.** All integrals derived again; the three brackets have the monotonicity that is used; 0.146 − 0.031 = 0.115 > 1/9. (By quadrature the minimum of (d−1)A₁ is 1.005 for d = 8, so the argument seems to work from d = 8 on; this is not needed) |
| **(7.3), Lemma 7.1, φ₁** | **Complete and correct**, also for τ_j = 1; the quadratic identity for α < κ holds |
| **Lemma 7.3** (φ₂) | **Complete and correct**; g₊′, g₋′ are the partial derivatives of w₁, w₂ along β = B(α), and the four cases of the comparison are right |
| **Lipschitz bounds in Section 7.4** | **Correct.** I computed ∂_cφ₂ on all seven intervals |
| **Proposition 8.5**, Steps 3–6 | **Complete and correct**: (8.4), (8.5), the divergence of ψ_i(x−p_i), all terms of Y, \|∇H\| ≤ 6δ^{1/2}Q^{−2}, the factor 16c/d², (8.8) and the final constant −½a²T |
| **Proposition 4.2**, h₋ = 0 and general bodies | **Complete and correct**: K_m ⊂ K with all p_j ∈ K_m has the same o, R, N, and h_{K_m}(−u) = 0. One dropped term should be named (M6) |
| **Lemma 2.2, (2.3)** (short proof of Linhart's inequality) and its strict form at the beginning of Section 7 | **Complete and correct** |
| Correction no. 1 in `STATUS.md` (Lemma 2.1(b)) | right: equality for cones; the strict form is proved and is enough for "Low points" |

### 1b. The other statements

| Statement | Result |
|---|---|
| Lemma 2.1, Lemma 2.3, (2.3)–(2.7) | correct |
| Theorem 5(a), (3.2), rows g,i and b,i, row i,o (3.5) | complete and correct, with the sharpness families |
| Proposition 4.1 (also equality for h₋ = 0), Lemma 4.3, Propositions 4.4, 4.5, Section 4.5 | complete and correct |
| Theorem 5(b), Lemma 5.1, Propositions 5.2, 5.3 (with the case of equality) | complete and correct; (5.4), (5.5) computed again |
| Lemmas 5.5, 5.6, Proposition 5.4 | complete and correct, also T = 0 and d = 2 |
| Section 6.1, Section 6.6 | correct; M* is the union of M₃ (s = 0) and its reflection |
| Lemma 7.2, (7.6); the bound √((d−1)/(d+1)) without a computer | complete and correct |
| Section 7.5 | correct; 0.42751 > 0.42512 recomputed |
| Proposition 8.1, the three bounds in Theorem 4(a) | complete and correct; the polynomial 4d³+16d²+12d−16 and the cases d = 5, 6, ≥ 7 recomputed |
| Lemmas 8.2–8.4, Theorem 4(b), (c) | complete and correct; the constant 43/3600 is right |
| Theorem 1 | correct. The first row rests on [NRY], [MRTY], the row s,g on [Iva], as the paper says |
| Section 9 | all bounds that are mentioned there are correct |

## 2. Programs

| Command | Result of the rerun |
|---|---|
| `mean_width_verify.py` | ALL PROVED; output identical except for the running time |
| `circumradius_verify.py boxes 125` | OK, 101 boxes; identical except for the running time |
| `circumradius_verify.py fixed 3 1000` | every integer OK; identical except for the running time |

I read the code line by line. Every quantity agrees with the formula in the text; the covers of [q₋,q₊], of [0,1/5] and of the ranges of ρ and x have no gaps; the remainder bounds of the Taylor polynomials and the enclosures of φ₂(Y) and g₃ are right; the intervals of ρ in Case 2 reach (d+1)c_d/(d−1). For d = 3 the lower limit −1 is used exactly where it is needed.

Independent evaluation (`constants_check.py`, `section7_check.py`): 𝓔(s) directly from (6.6) for d = 3, 4, 5, 7, 10, 30, 125, 1000 is negative at 60 points of (−ε,s₊), and the values differ from those of the program by less than 10⁻¹¹; (S1)–(S3) hold; J_{φ₂} by quadrature from the differential equations agrees with the program to 2·10⁻⁹; (7.2) holds for φ₁ and φ₂ at 1500 random points; the remarks "−1.3 to −0.9" and "F < −0.01" in Section 6.5 are right (largest value −0.0101).

## 3. Tests of the inequalities on convex bodies

`random_bodies.py` computes all five centres and all four sizes for random polytopes (Gaussian points, points on the sphere, flat and long bodies, cones, wedges, bodies with two antipodal contact points). The best direction u and the worst incentre are found by linear programming. Centres and sizes are exact up to rounding for d = 2, 3; for d = 4 the Steiner point and the mean width use 131072 directions.

| d | bodies | violations | remarks |
|---|---|---|---|
| 2 | 600 + 2500 | 0 | 20 of the 34 entries with a constant or an upper bound reach more than 0.99 of it; i,o for the width reaches 1.0000 (equality occurs) |
| 3 | 700 | 0 | g,o relative to R reaches 0.945 |
| 4 | 160 | 0 | g,o relative to the mean width reaches 0.992 |

The same runs test Theorem 5(a), (b) and Lemma 7.2: no violation. `families.py`: all sharpness families of the paper approach their constants from below, for example 0.5965 of c₃ = 0.5971 for (6.11) with ϑ = 0.06, and 0.7461 of 0.75 for the pair b,o. `local_search.py` starts at such bodies in dimension 3 and improves the quotient by random perturbations: after 260 steps for each of eight entries no constant is exceeded (0.990 for g,o and R; 0.995 for g,o and 0.997 for b,o relative to the width; 0.965 for s,i and the mean width; the others stay below 0.95).

## 4. Issues and exact replacements

All replacements are in `fixes.diff`. Every old text occurs exactly once.

### M1 (MINOR): internal note in the source

The source contains a comment before Section 9 about a section that may be inserted "after it has been checked". It is not visible in the PDF, but it must not stay in the final source.

Old: `% PLACE: a separate section on the case d = 3 relative to the diameter can be inserted here, before the open questions, after it has been checked. Then adapt the first item below, the table and the abstract.` New: delete the line and the empty line after it.

### M2 (MINOR): citation of Dekster

The paper quotes Dekster's inequality from [GMR]. That preprint (it has one version) gives no number of a lemma, and according to the report of the target the original was not opened. I could read only its abstract. So the number "Lemma 1.3" has no source that was checked.

Old: `and Dekster \cite[Lemma~1.3]{Dek} proved` New: `and Dekster \cite{Dek} proved`

### M3 (MINOR, credit): Sz.-Nagy's bound in every dimension

Section 1.6 quotes Sz.-Nagy for d = 2, 3. The second item of Section 9 proves the same inequality for every d, but does not say so.

1. Old: `times the distance of the two supporting planes parallel to it, and that this is sharp.` New: the same, followed by `The same bound for every $d\ge2$ follows from Theorem~\ref{t:more}(a); see the second item in Section~\ref{s:open}.`
2. Old: `give $2d\,\ip bu<(2d-1)\hp-\hm$.` New: `give $2d\,\ip bu<(2d-1)\hp-\hm$, that is, $2d\,(\hp-\ip bu)>w_K(u)$.`

### M4 (MINOR): status of the first row

"Settled for all ten pairs in every dimension" should name the preprint at this place, too.

Old: `is settled for all ten pairs in every dimension.` New: `is settled for all ten pairs in every dimension; for the pair $g$, $b$ and $d\ge3$ this rests on the unrefereed preprint \cite{MRTY}.`

### M5 (MINOR): proof of Lemma 4.3(a), ambiguous sentence

"The lowest point of the convex hull of all contact points on the line ℝu" can be read as the hull of the contact points that lie on the line.

Old: `Let $q$ be the lowest point of the convex hull of all contact points on the line $\R u$.` New: `Let $q$ be the lowest point of the line $\R u$ that belongs to the convex hull of all contact points.`

### M6 (MINOR): proof of Proposition 4.2, a term is dropped without a word

Old: `So $\E[\varphi\ip{N\nu}\nu]\le2\,\E\varphi-2k+2N_{uu}k$ by \eqref{e:three}.` New: `So $\E[\varphi\ip{N\nu}\nu]\le2\,\E\varphi-2k+2N_{uu}k$ by \eqref{e:three} and $N_{uu}\,\E\varphi\ge0$.`

### M7 (MINOR): Section 7, the case g = o

Old: `Let $d\ge4$, $o=0$, $R=1$ and $G=|g|>0$, $v=g/G$.` New: `Let $d\ge4$, $o=0$ and $R=1$. If $g=0$, there is nothing to prove; so let $G=|g|>0$ and $v=g/G$.`

## 5. Optional additions (`optional.diff`; one reader so far)

1. **Sz.-Nagy's theorem in every dimension, with sharpness** (end of Section 3.3). For every d ≥ 2: 2d(h₊ − ⟨b,u⟩) > w_K(u). Proof: Theorem 5(a) for a point p with ⟨p,u⟩ = −h₋, and |K| < |∂K|(h₊ − ⟨b,u⟩). Sharp for flat cones: d(h₊ − ⟨b,u⟩) = β/(α+β) for height 1, and β/α → 1. With it the second item of Section 9 becomes shorter.
2. **The pair s, i relative to R for d ≥ 3** (Section 9, third item). The best constant is at least 1.1153…, and not 1 as in the plane. Proof: a flat body with a small ball at a prescribed point x has x as an incentre, and s and R do not depend on the dimension of the surrounding space; so the constant is at least sup |s(L)−x|/R(L) over the convex bodies L of dimension d−1, which is the number of Durocher and Kirkpatrick for d = 3. Control: `optional_check.py`.

## 6. Citations and house style

- Opened today: [NRY] (quotation compared word by word), [MRTY] (Theorem 1.1, width and diameter, all n ≥ 2, attribution of D_n to [MTY]), [GMR] (the remark, for R = 1), [BH] (Theorem 1.4, credit to Linhart); abstracts or indexed text of [DK] (1.1153), [Fra] (Lemma 3), [Dek]. All agree with their use, except for M2.
- Crossref: the data of BH, Dek, DK, Dut, Joh, Joh2, Lin, MTY, NRY, Sco agree. Numdam: Egg. zbMATH: SzN. Not opened: the originals of [Dut], [Egg], [Sco], [Lin], [SzN], [CFG].
- Author line, `pdfauthor` and the Acknowledgments sentence are as required. All entries of the bibliography are cited. No internal words except for M1. The abstract claims nothing beyond the theorems; it says which results are computer-assisted.
