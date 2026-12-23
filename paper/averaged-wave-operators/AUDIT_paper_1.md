Curated by Paata Ivanisvili

# AUDIT_paper_1: averaged-wave-operators (draft 1)

Audited file: `main.tex`, md5 589bbee4e3a89502b32f40df75ed4efd (1238 lines, 27 pages), unchanged at the end of the audit. 22 December 2026, 08:55 to 09:35 PT. The files of the other paper auditor were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.** No theorem and no step of a proof has to be changed. All fixes are in `code_audit1/fixes.diff` (tested: applies with `patch -p1`, compiles without warnings, 27 pages).

**Rank three in Theorem 1 (b), in its last sentence and in Corollary 2: the proof is complete and correct.** I read Sections 5–8 line by line, derived every formula again and tested the construction with own programs (Section 4 below). Together with the hostile audit of the target this makes two complete readings by persons other than the writer. The number 3 can stay.

*Note for the coordinator and the merger.* `blind_reconstruction_A3.md` (md5 849476decfebba7042aece08e6881664, marked as final) has ended **without** a proof of (b₃) ⇒ (c): "NOT RECONSTRUCTED … no sign that it is false". I opened it only after my own check of Sections 5–8 was complete. The step that is missing there, "(OS)", is what Lemmas 6.1, 7.1 and 7.2 of the paper supply. The obstacle that is named there (heavy masses far away make |G_μ| much larger than the local density) is treated in the paper by the number 𝔪_J = |G_μ(ζ_J)| and the radius r_J. So the plan "a blind reconstruction will finish before the merge" has not given the expected second confirmation; the present audit gives it.

## 2. Issues (all MINOR; the exact texts are in `fixes.diff`)

| No. | Place | Issue | Fix |
|---|---|---|---|
| 1 | after Theorem 6; abstract, Remark 16.1 | μ_{1/3} is the classical Cantor measure only after scaling by ½. On the circle a change of scale is not a unitary equivalence, so the statement about "the classical Cantor measure" in the abstract is not literally Theorem 6 | say it, and say that theorem and proof hold for the law of tΣω_iλ^i, 0 < t < 2π. (Checked: the support then has length less than π, all distances are multiplied by t, and Theorems 1 and 5, Lemma 15.1 and Section 16.2 with r = t3^{−ℓ} apply without change) |
| 2 | after Corollary 8 | The credit is too narrow ("For one term … [BK]"). For singular μ the whole corollary follows from Bessonov's theorem, because every term b_j(U)α_j(V) has a commutator of rank at most two | say it; the own proof is direct and does not need that μ is singular |
| 3 | Section 8.4 | the letter M is the multiplication operator on L²(ν) and at the same time the upper summation index ("T^{(M)} → T", "TM − MT") | index q (four places) |
| 4 | Section 8.3, condition (4) | N_0 is not defined (m = 1) | "where N_0 = 0" |
| 5 | Section 1.5 | bounded functions of V with commutators of rank two are in Sections 3 and 4 of Kapustin 2012 (Lemma 3.1 there), not only in Section 4 | "Sections 3 and 4" |
| 6 | Section 1.5 | the formula for D_N(X) is not literally in Bessonov's Lemmas 4 and 5. He has W_+U − UW_−, and for Cesàro means the Fejér kernel | "compare …; there the Fejér kernel takes the place of G_N, with an error of norm O(1/N)" |
| 7 | Section 5 | "μ and ν belong to the family of Clark measures of one inner function": Section 5 allows measures that are not singular, and then the function is not inner | "If μ is singular, then …" |

## 3. The statements, one by one

| Statement | Result of my check |
|---|---|
| Theorem 1 (a)–(d), last sentence | correct, proof complete |
| Corollaries 2 and 3 | correct, proof complete |
| Theorem 4 (new text, read before by nobody but the writer) | correct, proof complete; details in Section 4 |
| Theorem 5, Lemma 15.1 | correct, proof complete (sign checked with P₊) |
| Theorem 6 | correct, proof complete; see issue 1 for the scale |
| Theorem 7, Corollary 8, Lemma 17.1, Remarks 17.2, 17.3 | correct, proof complete |
| Short proof of Theorem A (Bessonov) | correct, proof complete |

*Statements that had fewer than two checks:*

* number three in Theorem 1 (b) and Corollary 2; the last sentence of Theorem 1: **complete and correct**;
* Lemma 10.1, Lemma 11.1 (c), Proposition 13.1 (locality), formula (14.2) for ν = 2: **complete and correct**;
* Remark 9.1 (convergence almost everywhere only for discrete measures): **complete and correct**;
* Remark 16.1 (the necessary condition is not sufficient): **complete and correct**;
* last sentence of Section 3 (uniform convergence for ‖X‖ ≤ 1): **complete and correct**. The bound for bounded f, g depends on ‖X‖ only; general f, g by approximation.

## 4. Points of attack

**The criterion, (c) ⇒ (d) ⇒ (a).** Lemma 3.1: with x, y ∈ F and 2r ≤ |x−y| ≤ (K−1)r the sum of two positive numbers would be at most 3/2 times the smaller one. The relation |x−y| < 2r is transitive because K−1 ≥ 4. Lemma 3.2: ‖β‖₂² ≤ CN/c and ‖β′‖₂² ≤ C(N/c)³ give Σ|β̂| ≤ CN/c, also if N/c is only bounded from below by 1/π. The sums of constants 4ε and 8ε + 4C/c are right.

**The failure of (c), rank three.**

* Section 4: reduction for μ_a and μ_d correct (μ_s ≠ 0 and fails (c)). Lemma 4.1: residue classes modulo 4 close up because M_j is even; the constants 48, 3/q and the three measures δ₀/4, δ₀/8, δ₀/32 fit.
* Lemma 5.2: recursion (5.2), the formula for κ_n and |κ_n| = 4|P_n| derived again; (5.3) is the same Hilbert–Schmidt norm in two representations, and it is correct also if ν has atoms.
* Lemma 5.3 (c): all signs checked. The bracket in (5.5) is 2(|P_{n+1}|² − |P_{n−1}|²), and the sum telescopes. The algebra for the rank ([T,V] of rank one, V − U of rank one, so rank ≤ 1 + 2) is right.
* Lemma 6.1: in Case 1 the three terms are at most C𝒫_ν(x_J,s) ≤ Cρ_J/𝔪_J²; in Case 3 the product is ηb/(125ε) = 126/125 > 1, a contradiction to (5.6).
* Lemma 7.1: order of the constants K; K₁, b; c₁, ε₂; C₃; ε₁; L₁ without a circle. (7.2) uses only (6.1). In Case II F is continuous from the right, so F(r_J) ≤ ½F(2L₁s). The bound 𝔪_J ≤ Cρ_J, (ii) and (iii) derived again.
* Lemma 7.2: correct. Second confirmation: the off-diagonal part is a case of the weighted Hilbert inequality of Montgomery and Vaughan, since |x_J − x_{J′}| ≥ 10(r_J + r_{J′}).
* Section 8: ν ⊥ μ; the sets K_m lie in a μ-null set, so Lemma 8.1 can be used again at every stage; conditions (2)–(4) are uniform in the choice of K_m; hypotheses of the Cotlar–Stein lemma fulfilled; the remainder is at most 2Σ_{l>m}2l4^{−l} + Σ_{l>m}2^{−l}.

*Numerical tests of this part (evidence only).* `check_formulas.py`: 40 random atomic measures; Lemmas 5.1–5.3 hold up to 10^{−11}, and the fourth singular value of XU − UX is 10^{−15}. `check_onescale.py`: the construction of Sections 5–7 for Cantor measures, biased Bernoulli measures and random cascades with very unequal masses, three seeds. For all arcs that are split (η ≥ 1/32) the quotient (2/N)Π_N(α_J,β_J)/(μ(J)‖T‖_HS) is at least 0.055, and 𝒫_μ𝒫_ν ≤ 0.25. The formula of Lemma 5.3 (c) agrees with a direct computation from the powers of U. For the arcs with (6.2) the constants in Lemma 7.1 (iv), (v) are at most 602 and 94; without (6.2) values up to 2·10⁵ and 8·10⁴ occur, so this hypothesis is really used.

**Theorem 4.**

* Lemma 10.1 recomputed by hand and in rational arithmetic: matrix, zero sums, −11/9, rank 7 of the derivative, determinant −2310. The argument with (u,v) is complete.
* (11.4) derived again, and tested for a random family (deviation 10^{−11}). Lemma 11.1 (c): τ_v and G_{vy}/G_v depend only on the digits after v, and ϱ_v enters only through the even function η(ϱ_vτ_v), so Δ₂ = |ϱ_v² − ϱ_{ṽ}²| is right.
* Lemma 12.1: all four parts of (X_nf,h) checked, also for n < m.
* Proposition 13.1: 𝓛_v ∈ 𝓡; contraction; in the locality part the term with k digits after the common beginning has the factor δ^k, and κ² ≤ δ⁴ absorbs Δ₂; the induction for Z_r ≤ δ^{r/2} closes.
* (14.2) for ν = 2: the replacement of 2 by 2·1_{Nϱ_v ≤ 1} concerns finitely many v for each N, and is allowed by (13.3).
* Renewal step: independence of the last L digits, φ depends on j ≤ q digits, the limit c_L^ν is a Cauchy sequence. λ₁ ≠ 0 for small κ.
* `check_tree.py` (own code, trees with 64 points, κ = 3·10^{−3} to 10^{−4}): the equations are solvable near z⁰ with ‖z − z⁰‖/δ bounded; rank three; ‖X‖ about 1; the mean of ∫Φ_v^1dr/r tends to −0.23996i, the formula gives −0.23998i.

**Theorem 5.** The window 1 + 2τ < |s| < K − 2τ is not empty since τ < (K−1)/4. (15.2) holds for all bounded X by weak density. The estimate uses only r_j.

**Theorem 6.** Step 2: 3^{n−i}(k + ½) is again a half-integer, so there are at most four t_c for each jump, and at most one zero among d_{i+1}, …, d_n (all four cases checked); 2^{−n}3^{n/4} → 0. Step 3: S_m → log 2 (numerically 0.6931497 for m = 12). Step 4: Bessel's inequality with ‖H_k‖ ≤ 2‖X‖.

**Theorem 7.** (17.2)–(17.4) derived again and tested with random matrices. Lemma 17.1 is needed exactly where Σb_jΦα_j = 0 is used.

## 5. Citations and history

* *Opened:* Bessonov (arXiv:1106.5203: Theorem 1 for all s-regular methods, in particular Cesàro; Lemmas 4, 5); Bessonov–Kapustin (arXiv:1504.03820: conjecture, theorem, question on p. 4); Kapustin 2010 (Russian original: p. 50, Conjecture 1.2 on p. 51, Theorems 6.1 and 7.1); Kapustin 2012 (Lemma 3.1, Theorem 4.3: every singular μ without atoms); Kapustin 2013 (Section 2, Theorem 3.1, proof of Corollary 4.2); Kapustin 2015 (Theorem 1.1); Cima–Ross–Wogen (Theorem 1.18); Sarason (Section 12); Nazarov–Volberg (quotation compared word by word). All are quoted correctly, up to issues 5 and 6.
* *Bibliographic data:* 19 entries compared with Crossref, no error. Not in Crossref or not queried: Feller, Mattila, Stein, the companion paper.
* *Named in the task, but not quoted in this paper:* Poltoratski 2000, Gamal' 2020, Aleksandrov, Baranov–Bessonov–Kapustin 2011. They concern the existence of operators with a commutator of rank one and the symbols of truncated Toeplitz operators. Poltoratski and Gamal' are quoted in the companion paper; here they are not needed.
* *Novelty:* searches on 22 December 2026 (arXiv, web, titles and abstracts): no other work on the conjecture for rank three or on condition (c). The claim "new as far as we know" is fair. No text of an older copy of this repository appeared.
* *Sheet:* the paper claims more than the sheet N013 only in the number three (Section 1) and in Remarks 9.1 and 16.1 and the last sentence of Section 3, which I checked.

## 6. House style

Author line and `pdfauthor` as prescribed; the disclosure sentence stands exactly once, in the prescribed wording; no other mention of tools or companies; no e-mail address; no internal jargon. Compilation without warnings. Some letters have several meanings in different sections (δ, η, K, Λ, F), always with a new definition; only M (issue 3) collides inside one paragraph.

## 7. Optional additions (`optional_additions.diff`; not needed for acceptance; one check only, so a second reader must check them before use)

* **O1. Atoms.** In the last sentence of Theorem 1 the hypothesis "has no atoms" can be dropped. *Proof.* If μ is singular and fails (c), then by Section 4.1 its part μ_s without atoms is not zero and fails (c). If X_s is an example of rank r for μ_s, then X_s ⊕ 0 is one for μ, because L²(μ) = L²(μ_s) ⊕ L²(μ_d) reduces U.
* **O2. The question of Bessonov and Kapustin** (Section 1.6, (3)). They ask whether the linear span of the commutators with a kernel that is symmetric up to a multiplier *coincides* with the set of all commutators for which the averaged wave operators exist. One inclusion is false for μ_λ, 0 < λ ≤ 1/3. *Proof.* Let X be as in Theorem 6 (i) and Z = X − X^t. Since (XU − UX)^t = −(X^tU − UX^t), the commutator of Z is K + K^t with K = XU − UX; its kernel is symmetric and its rank is at most six. By (2.1) D_N(Z) = D_N(X) + D_N(X)^t. As D_N(X) does not tend to 0, it has a limit point Y ≠ 0; Y is a multiplication operator, so Y^t = Y, and 2Y is a limit point of D_N(Z). If both averaged wave operators of Z existed, D_N(Z) would converge to 2Y ≠ 0, in contradiction to Theorem 6 (ii). ∎ The other inclusion stays open.

## 8. Files in `code_audit1/`

| File | md5 |
|---|---|
| `fixes.diff` | 2f9083359340744b3408b451887ce96e |
| `optional_additions.diff` (against the draft; applies also after `fixes.diff`) | 28987d00974f7c86a6461f41a8194ba7 |

`check_formulas.py`, `check_tree.py`, `check_onescale.py` with outputs `.out`.
