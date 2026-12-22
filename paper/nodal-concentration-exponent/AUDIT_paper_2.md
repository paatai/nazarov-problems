Curated by Paata Ivanisvili

# Paper audit 2: `paper/nodal-concentration-exponent/main.tex`

Audited file: draft 1 of 22 December 2026, 03:37 PT, 15 pages, md5 `9458f8917d99197b66423a1abf834e75` (the md5 in `STATUS.md`; the same at the end of the audit). Problem N087.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 5.**

All theorems are correct as printed and all proofs are complete. The five fixes concern the wording of statements and of the introduction; they are in `code_audit2/fixes.diff`.

**Optional improvement (needs a second check before it is used):** the same proof, with a different treatment of the small nodal lines and a lower cut-off, gives the power 3/2 of the logarithm instead of 5/2 in Theorems 1 and 4. See Section 5 and `code_audit2/optional_log.diff`.

## 1. Answers to the points of the task

**1. Upper bound (Theorem 1).** Correct. Range: 0 < ε ≤ ε₀ and n ≥ n₀(ε), where nothing is said about n₀(ε), because it contains the unknown rate of the convergence E N(f_n)/n² → a. With the mean in place of a·n², n ≥ ε⁻¹³ is enough (Remark 5.1; checked: η⁻¹² = c₂⁻¹²ε⁻¹² log³⁰(1/ε) ≤ ε⁻¹³ for small ε). The power 5/2 of the logarithm is the sum of three contributions, and each of them was checked: 1 from the cut-off height M = Aℓ/L, 1/2 from ∫₀¹ dt/(1−t+s₀) ≤ log(2/s₀) with s₀ = η⁹⁰, and 1 from the number of the scales L ≤ 2/η (ℓ = log(1/η)).

**2. Lower bound (Theorem 2).** Correct. The event has the probability at least exp(−48A²εn/a), with an absolute constant A. Order of the choices: κ, then R₀, T, A, ϱ₀ (all absolute), then ε, ϱ = 16ε/a, b = A²/ϱ, R = C₄/ε, and last n. *Rough computation of the size:* the band has the relative area sin ϱ, so removing its nodal domains changes N/n² by about aϱ; the dimension is ϱ²n and the relative entropy is ½ϱ²n(b − log(1+b)) ≈ ½A²ϱn. So the cost is about (A²/2a)·εn, linear in ε. The simulation agrees with this (`check_large_n.txt`, n = 400, A² = 6): for ϱ = 0.1, 0.2, 0.4 the mean of N/n² decreases by ε = 0.0044, 0.0079, 0.0146, and the relative entropy is 64, 67, 67 times εn (errors 7, 5, 2). A cost of the order √ε·n would change this ratio by the factor 1.8. For n = 60 and 120 the ratio is between 47 and 64 for A² = 4 and between 139 and 168 for A² = 16 (`check_change_of_law.txt`, Part 1).

**3. The deterministic lemma (Lemma 4.1).** Complete and correct. The flow z′ = −v∇u_s/|∇u_s|² moves the nodal lines in B(x,3L+½) by at most 2β³ and gives a bijection between the components that count for ψ(u) and those that count for ψ(u+v); components that are not contained in B(x,3L) contribute 0 on both sides. There are at most CL² components, each term changes by at most Cβ³L⁻³, so the total change is at most Cβ³/L, which is more than is claimed.

**4. "The optimal power of ε".** It is defined precisely: p_* is the infimum of the powers p in (1.1), where the prefactor C(ε) is arbitrary. So it is a statement about n → ∞ for fixed small ε. It refers to deviations in **both** directions. The bound of Theorem 1 holds for each tail. Theorem 2 is about the lower tail. So the optimal power is 1 for two-sided deviations and for the lower tail; **for the upper tail alone only "at most 1" is known.** The paper says this only in item (2) of Section 1.5; see finding 1. That p = 1 itself is not known is said clearly (item (1)).

**5. Abstract and introduction** claim what is proved, except for the small points in findings 1–3.

## 2. Statements: is the proof complete and correct?

Statements marked (*) are those that `STATUS.md` lists as new or changed with respect to the checked reports.

| Statement | Result | What was derived again |
|---|---|---|
| Corollary 3 | **complete and correct** | both directions, all n ≥ 1, ε₀ < ε < 1 |
| Lemma 2.1 | **complete and correct** | (a)–(c) from Claims 2.2–2.4 of [NS09]; the radius 1/n there is at most 1.005 on X; (d) by disjoint domains Ω_Γ |
| Lemma 2.2 | **complete and correct** | variances; net argument, probability O(R³ν²δ²) |
| (*) Lemma 2.3, new proof | **complete and correct** | cos(t/ν) = 1 − 2s² sin²(φ/2); shift of the contour by 10i; \|sin(φ/2)\| ≤ cosh 5 ≤ e⁵; λ_k² ≤ exp(−10\|k\| + 16e⁵R) |
| (*) Lemma 2.4 | **complete and correct** | formula for \|d^n_{kl}\|² with orthonormal Jacobi polynomials; **the bound was compared with the original paper** (Section 4); integral of (sin θ)^(−1/2) |
| Lemmas 3.1, 3.2 | **complete and correct** | Schur averages; local entropies; the four consequences with their constants |
| Proposition 3.3 | **complete and correct** | derivatives by Hermite expansion; (3.5)–(3.7), each with the factor d²/D² or τ; the two derivatives at the start vanish (evenness; trace and independence of direction and length); Itô's formula for y₁ and y₂; the elementary fact on y′ ≤ α + 2β√y; the time integrals |
| (*) Remark 3.4 | **correct** | y₂(0) = ϖ²/D gives the additional term C√η·\|ϖ\| |
| Lemma 4.1 | **complete and correct** | see point 3 above |
| Lemma 4.2 | **complete and correct** | grid of 50 geodesics; Jensen's formula; \|k_t\|² = P_n(cos((t−t̄)/ν)); average of S_j² |
| Lemma 4.3 | **complete and correct** | both kinds of terms T_{x,i}; Lemma 3.2(b) with K = 0 |
| Lemma 4.4, Proposition 4.5 | **complete and correct** | covariance of the low modes at least ½I; γ_d(𝒩) ≤ Cη⁶ + …; the factor 1/(5ℓ) from Lemma 3.2(c) cancels the ℓ in M; Dτ ≤ η from n ≥ η⁻¹² |
| Theorem 4 (all laws Q with finite entropy) | **complete and correct** | lines longer than 2/η; sum over the scales |
| Theorem 1 | **complete and correct** | conditional law; both one-sided events |
| (*) Remark 5.1 | **correct** | see point 1 |
| (*) Lemma 6.1, new proof | **complete and correct** | ball of radius l/4 around a closed curve of length l < ν; the discs U_i; at most one exceptional domain |
| (*) Lemma 6.2 | **complete and correct** | inner and outer level domains Ω^t, Ω^(−t); the case of a domain that reaches \|y\| = 3R |
| (*) Lemma 6.3 | **complete and correct** | weak limit of the measures μ_n; no atoms at ±cos ϱ; tightness; measurability of F^R; passage to the plane |
| Lemma 6.4 | **complete and correct** | lower bound for α; covariance of Re(e^{iy₁}ζ); P{\|Z\| ≤ t}; the rectangle of area 2R₀ |
| Theorem 2 | **complete and correct** | (6.2) and the three ranges of latitudes; Markov's inequality; density with respect to γ′; χ² bound |
| (*) Remark 6.5 | **correct** | entropy ½𝔡(b − log(1+b)) ≤ A²ϱn |

The statements agree with the sheet N087 (Theorems A and B there). Theorem 4 was not among the statements of the blind reconstruction in full generality; the proof printed here covers all laws with finite relative entropy, without a condition on the density.

## 3. Findings

Each old text occurs exactly once in `main.tex`.

### Finding 1 (MINOR). Say after Corollary 3 what is known for each tail

The title and the abstract speak of "the optimal exponent". A reader will take this for both tails. The only place that says that the lower bound is about one tail is item (2) of Section 1.5.

Old text:

```
Theorem~\ref{thm:upper} is a consequence of the next theorem, which is about a change of the law.
```

New text:

```
The number $p_*$ refers to deviations in both directions. The bound of Theorem~\ref{thm:upper} holds for each of the two tails, and by Theorem~\ref{thm:lower} the optimal power for the lower tail alone is $1$ as well. For the upper tail alone we know only that the optimal power is at most $1$; see (2) in Section~\ref{ss:open}.

Theorem~\ref{thm:upper} is a consequence of the next theorem, which is about a change of the law.
```

Old text: `\subsection{What remains open}`. New text: `\subsection{What remains open}\label{ss:open}`.

### Finding 2 (MINOR). Section 1.4: two sentences

(a) The conditional mean differs from a by at least ε only for a deviation to one side; for the two-sided event the two parts could cancel. The proof of Theorem 1 uses one-sided events.

Old text:

```
If a deviation of size $\eps$ has the probability $e^{-\eta D}$, then
```

New text:

```
If a deviation of size $\eps$ to one side has the probability $e^{-\eta D}$, then
```

(b) In Section 6 of [NS09] the event is ξ₀² ≥ 1 together with a small sum of the other ξ_k². So the rest of f_n is also made small.

Old text:

```
The lower bound in \cite{NS09} comes from a large multiple of a zonal harmonic.
```

New text:

```
The lower bound in \cite{NS09} comes from the event that a zonal harmonic dominates the rest of $f_n$.
```

### Finding 3 (MINOR). Abstract: Theorem 4 is stated without "η small"

For η close to 1 the printed inequality is false, because log(1/η) tends to 0.

Old text:

```
if a law on the spherical harmonics of degree $n$ has relative entropy at most $\eta(2n+1)$ with respect to the law of $f_n$, then the mean of $N$ changes by at most $C\eta\log^{5/2}(1/\eta)\,n^2$ for $n\ge n_1(\eta)$.
```

New text:

```
if $\eta>0$ is small, $n\ge n_1(\eta)$, and a law on the spherical harmonics of degree $n$ has relative entropy at most $\eta(2n+1)$ with respect to the law of $f_n$, then the mean of $N$ changes by at most $C\eta\log^{5/2}(1/\eta)\,n^2$.
```

### Finding 4 (MINOR). Ranges of constants

The logarithms need ε₀ < 1 and η₀ < 1; the proof of Corollary 3 also uses ε₀ < 1. In Lemma 3.2(c) p must be positive.

| Old text | New text |
|---|---|
| `There are absolute constants $c,\eps_0>0$, and` | `There are absolute constants $c>0$ and $\eps_0\in(0,1)$, and` |
| `There are absolute constants $C,\eta_0>0$, and` | `There are absolute constants $C>0$ and $\eta_0\in(0,1)$, and` |
| `If $A\subset\R^d$ is measurable and $\gamma_d(A)\le p<1$, then` | `If $0<p<1$ and $A\subset\R^d$ is measurable with $\gamma_d(A)\le p$, then` |

### Finding 5 (MINOR). Lemma 4.2: u(c_j(t)) for complex t is not defined in the statement

Old text:

```
Moreover, $\avg_xS_j(u)^2\le CL^2|u|^2/D$.
```

New text:

```
Here $u(\mathbf c_j(t))$, $t\in\C$, denotes the entire function that extends $t\mapsto u(\mathbf c_j(t))$, $t\in\R$. Moreover, $\avg_xS_j(u)^2\le CL^2|u|^2/D$.
```

## 4. Citations and novelty

| Reference | Compared with | Result |
|---|---|---|
| [NS09, Theorem 1.1, Remark 1.2], Claims 2.2–2.4, Sections 5, 6 | arXiv:0706.2409 | quotation exact; the claims contain what Lemma 2.1 uses; the limit of the means is in Section 5. **Right** (see finding 2(b)) |
| [NS10, Section 5.4] | arXiv:1003.4237 | the wish is repeated there word for word. **Right** |
| [EMN94, Theorem 1] | **the original paper** (web page of A. Magnus) | inequality (2): max √(1−x²) w(x) p_n(w,x)² ≤ 2e(2 + √(α²+β²))/π for all α, β ≥ −1/2 and all n ≥ 0. This is what Lemma 2.4 uses. **Right**; the reservation in `STATUS.md`, item 2, can be deleted |
| [Leh13, Proposition 1, Theorem 2] | arXiv:1006.3028 | **Right** |
| [Roz17, Theorem 1.3] | arXiv:1604.00638 | c(ε) ≳ ε^((d+2)²−1). **Right** |
| [Pri26, Theorems 1.6, 1.9, 1.10] | arXiv:2012.10302 | power 16 in all three. **Right** |
| [GMPPS25, Corollaries 2.18, 2.19] | arXiv:2512.17076 | the components of order one and two vanish; 2.19 covers the Betti numbers of the zero set. **Right** |
| [Sze75, Section 4.8, Theorem 8.1.1] | the book | Laplace's first integral (4.8.10); Mehler–Heine. **Right** |
| [Iva26] | `paper/nodal-concentration/main.tex` | exponent 3 + 6/m for every m ≥ 3, uniform in n. **Right** |
| [AW15], [CCE09], [Eld18], [Foe86], all bibliographic data | Crossref | **Right** (also the erratum of [EMN94]) |
| [Vil68, Chapter III] | not available | standard formula; tested numerically: avg‖Π_xΠ_y*‖²_HS = d²/D in all digits |

*Novelty.* Searched on 22 December 2026, 03:50–04:10 PT: arXiv (9 queries; the programming interface failed, so the search pages were used), Crossref, zbMATH Open, HAL, DataCite with Zenodo, Hexagon (search page), World Research State (12,197 titles of September to December 2026, read by a filter for nodal, excursion, zero set, spherical harmonic, random wave), and a general web search. The only results found on exponential concentration of the number of nodal domains are [NS09], [Roz17], [Pri26] and the companion paper. Nothing was found on the optimal exponent, on lower bounds e^(−C(ε)n) with C(ε) → 0 as ε → 0, or on the entropy inequality of Theorem 4. The sentence "As far as we know, … are new" can stay.

## 5. Optional improvement: the power 3/2 of the logarithm

**Statement.** Theorems 1 and 4 and Remark 5.1 hold with log^(3/2) in place of log^(5/2); n₁(η) = η⁻¹² does not change.

**Where the logarithm is lost in the draft.** The height M = Aℓ/L is needed only for L < ℓ. For L ≥ ℓ the height A/L is enough, because a nodal line count ψ_x^L > A/L forces one of the 2J terms in T_x to be at least 3L, and this has the probability at most Ce^(−3L/2) ≤ Cη.

**Changes in the proof.** Let L₀ be the power of 2 with ℓ ≤ L₀ < 2ℓ.
1. All nodal lines of diameter up to 2L₀ are put into one functional: χ_{L₀} = χ(·/L₀), and χ_L is as before for L = 2L₀, 4L₀, … ≤ 2/η. The sum of the χ_L is still χ(·/L₁).
2. M = A for L = L₀; then nothing is cut, by (4.4). M = A/L for L > L₀. In the proof of Lemma 4.3 the threshold 3ℓL becomes 3L:
   * E_Q avg_x log⁻|f(q_j)| 1{log⁻|f(q_j)| ≥ 3L} ≤ 2(η + 2e^(−3L/2)) ≤ 6η, because L ≥ ℓ;
   * E_Q avg_x log⁺S_j 1{log⁺S_j ≥ 3L} ≤ e^(−3L)·CL² ≤ Ce^(−ℓ) = Cη.
3. K = ⌈C₃L⌉, which is at least C₃ℓ. In Lemma 4.4(d) we have d ≤ CL and ML ≤ 2Aℓ, so (2M/5ℓ)(dη + η^(5/2)) ≤ Cη, and CAη⁻⁸⁰64^(−K) ≤ η. So the error in (d) is at most Cη.
4. In Proposition 4.5, Md ≤ Cℓ for L = L₀ and Md ≤ C for L > L₀. So Proposition 3.3 gives the bound Cℓ^(3/2)η for L = L₀ and Cℓ^(1/2)η for every L > L₀.
5. In the proof of Theorem 4 the sum is C(ℓ^(3/2) + ℓ·ℓ^(1/2))η n² ≤ Cℓ^(3/2)η n².

Lemmas 4.1, 4.2, 4.4(a)–(c), Section 3 and Section 6 do not change. The text does not become longer. The full new text is in `optional_log.diff` (to be applied after `fixes.diff`). The sentence "We do not try to optimize the power of the logarithm" can stay. *Limit of the method:* 1 comes from the number of the scales and 1/2 from the time integral; I see no simple way to remove either.

## 6. Remark on the upper tail (evidence only)

Item (2) of Section 1.5 is a real question and not a technical gap. By rotation invariance the first-order effect of a small change of the variances vanishes, and the second-order effect is a quadratic form. In the simulation (`check_change_of_law.txt`, Part 2, n = 100, variances 1 + s·g_l(m/n) with g_l a Legendre polynomial, l = 2, 4, 6, both signs of s) no change raises the mean of N beyond the statistical error, and all significant changes lower it. The change of the mean of N/n² is about linear in η (relative entropy η(2n+1)), as Theorem 4 predicts: between −0.12η and −0.17η for l = 2, between −0.09η and −0.14η for l = 4, and at most 0.04η in absolute value for l = 6. So the method of Section 6 (a change of the variances of the modes) will probably not give a lower bound for the upper tail.

## 7. House style

The author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, in the unnumbered subsection "Acknowledgments". No e-mail addresses, no other names of products, companies, models or assistants, no internal words. The draft compiles without warnings and without overfull or underfull boxes.

## 8. Files in `code_audit2/`

* `fixes.diff` (findings 1–5): `patch -p1 < fixes.diff` in the folder of `main.tex`. Tested on a copy: 15 pages, no warnings, no undefined references.
* `optional_log.diff` (Section 5), after `fixes.diff`. Tested on a copy: 15 pages, no warnings, no undefined references. **Do not use it before a second check.**
* `check_lemmas.py`, `.txt`: Lemma 2.4 for K = 1, 3, 6, 12 and n = 50, 200, 600 (Dτ√n is bounded in n, and its growth in K is slower than K^(9/2)); the bound of Erdélyi, Magnus and Nevai for 120 cases; decay of the modes in Lemma 2.3.
* `check_change_of_law.py`, `.txt` and `check_large_n.py`, `.txt`: the simulations of Section 1, point 2, and of Section 6. The nodal domains are counted on a grid with 16 (for n = 400: 12) points per wavelength; with 7 points per wavelength the grid produced a false first-order effect of about 10⁻³.
