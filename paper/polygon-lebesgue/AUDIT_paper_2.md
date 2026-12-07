# Paper audit 2 — `paper/polygon-lebesgue/` (independent)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 53a871c29da705fddd0ffb13862d63a1 (945 lines), `main.pdf` md5 5b7a63464e81863e5b5f6cfe1c710917 (20 pp.).
Report created 2026-12-07 05:59 UTC, completed 06:40 UTC. Scratch work in `/tmp/pa2poly` only; at most 2 cores; no git write
commands.
Re-review (round 1) of the revised version (`main.tex` md5 ae06bf845126a6ab1e3795cef2f94808) is appended at the end: verdict PASS.
Source of [NP]: `kkr.tex` fetched from the archive URL of the task; the 2022 URL redirects to the snapshot 20230322041041
cited in the paper (md5 cb6810181e5f0008c6c37b22b01bcee4, 1573 lines). All "kkr.tex line" references below are to this file.
Parts are numbered by the tasks of the assignment. The detailed checks (Parts 1, 3, 4, 5) come first, then my own derivations
(Part 2), then the required changes and optional suggestions. Line numbers without a prefix refer to `main.tex`.

## Summary
The paper answers two questions of Nazarov and Podkorytov [NP]. Theorem 1.3 gives
I_λ(α) = (2/π³)(log²λ − log²(λ/q_n)) + O(log λ (log log λ + log(A_n + 2))). From it the paper gets ω = Ω = 2/π³ (Corollary 1.4(d))
and the existence of lim L_λ(W_α)/log²λ = 8/π³ when μ(α) = 2 (Corollary 1.5). It extends the latter to polygons without parallel
sides (Theorem 1.6, limit (2/π³)(s + s′)).

- **Main line.** I re-derived it (Theorem 4.2, Theorem 1.3, Corollary 1.4(a)–(d), Proposition 6.8, Corollary 1.5, and all lemmas
  they use) and found no mathematical error. Every inequality, constant and quantifier I checked is correct.
- **Beyond the verified list.** Before reading the paper's proofs I derived these statements myself: Proposition 4.1 with
  arbitrary phases and windows, all of §7, and Remark 7.10. All of them hold, and the paper's proofs agree with my derivations.
- **Three small defects need fixing:**
  1. Lemma 7.5 needs λ ≥ 3 in its hypothesis. As stated, its bounds fail at λ = 1 for sides of horizontal length ≥ 5.
  2. A line range in the [NP] citation at line 722 is wrong.
  3. Line 791 understates [NP]: their formula at kkr.tex lines 1269–1279 already separates the sides of different slopes. For
     polygons without parallel sides it is the first formula of Theorem 7.9 with o(log²λ), and the paper should say so.
- **Build, rules and numerics.**
  - The build is clean and the committed PDF is current.
  - The metadata and the acknowledgment line follow the project rules.
  - The scripts reproduce `checks.txt` and `norms.txt` byte for byte.
  - My own computation for a triangle with three quadratic-irrational slopes (λ ≤ 6400) is consistent with Theorem 7.9.

## FINAL VERDICT
**PASS WITH MINOR REVISIONS.** Required changes R1–R3 are at the end of this report; none of them affects any result.

Verdicts on the statements beyond the verified list (STATUS.md items 1 and 3, Remark 7.10; derivations in Part 2):

| Statement | Verdict |
|---|---|
| Proposition 4.1 for arbitrary phases (\|b_k\| = \|w_k\|) and windows [M, M′] | VALID |
| Lemma 7.1 (shifted exact formula) | VALID |
| Lemma 7.2 (reduction with carries) | VALID |
| Theorem 7.3 (inhomogeneous sums, uniform in θ) | VALID |
| Lemma 7.4 (i)–(iv) | VALID |
| Lemma 7.5 | VALID after R1 (as stated it fails for λ ≤ 1, which the hypothesis allows when b_Γ − a_Γ ≥ 5; no use is affected) |
| Lemma 7.6 (shear inequality) | VALID |
| Lemma 7.7 (no interaction) | VALID |
| Corollary 7.8 | VALID |
| Theorem 7.9, hence Theorem 1.6 | VALID |
| Remark 7.10 | VALID |

I also checked STATUS.md items 2 and 4 line by line, but not blind (I read the proofs first). Those are Proposition 6.4, Lemma 6.6
and Theorem 6.7 for general polygons, Lemma 6.5 for general s, and Remark 5.2. All are correct.

## Part 1. Main line: detailed checks (task 1)

I read every proof line by line and recomputed every constant. Where the text says "clearly" or "the same", I wrote the step out.

**§2.**
- Lemma 2.1: in (a), ‖E‖₁ ≤ 2(½ + ½ log N) = 1 + log N. In (c), use τ ↦ qτ. In (d), use Σ v e(vτ) = N D_N − Σ_{u<N} D_u, which
  gives 2N(1 + log(N+1)).
- Lemma 2.2: 1/sin y − 1/y ≤ π²/24 < 1 on (0, π/2]. The integration by parts uses |Θ| ≤ 1.
- Lemma 2.3(a): the harmonic-function proof of the periodic Boole identity is correct. U = (1/π)arg(F − is) takes values in
  (−½, ½) because Re F > 0, its boundary values are ±½, and U(0) = −(1/π)arctan(s/A).
- Lemma 2.3(b): |P| ≤ B + ½(|f_u| + |f_v|). Splitting into four parts costs a factor √2, and 2·(8√2/π)·2 = 14.4 < 15.
- Lemma 2.4: d_m ≥ (m − 1)δ/2, and d_m ≥ mδ/2 in case (a).
- Lemma 2.6: x ≠ 0, and xy < 0 when y ≠ 0. Consecutive q_mβ − p_m have opposite signs, and the last one vanishes when m + 1 = n.
  Then 1/(q_m(a_{m+1} + 2)) ≥ 1/((A_n + 2)d). Equality does occur for 2/3 (d = 1, A_n + 2 = 3), as the paper states.

**§3.**
- Lemma 3.1: (a) F = q/(ω − 1) and inversion on Z/q. (b) The bounds on |w_k|; each |k| occurs at most twice, so
  Λ_q ≤ ½(1 + log q). (c) Correct.
- Lemma 3.2: the cases q ∤ v (where {pv/q} ∈ [1/q, 1 − 1/q]) and q | v; |γ|λ < 1/q; the constant 3 is correct.

**§4.**
- Proposition 4.1 and Lemmas 4.3–4.7: see Part 2(a). I derived it first, then checked the paper's proof constant by constant.
- Theorem 4.2: S_λ(p/q) = w₀D_λ + P with M = 0, M′ = λ, N = λ + 1. Since w₀ < ½, |I_λ − ‖P‖₁| ≤ 1 + log(λ + 1), and
  T_q(λ + 1) − T_q(λ) = O(log λ/λ).
- Peak structure and the factor 2: the triangle inequality gives Λ_q‖D_λ‖₁ ≈ (4/π³) log q log λ. The truth is
  (2/π³) log q (2 log λ − log q), half of that for q ≈ λ, because peak k keeps only (4/π²)|w_k| log(λ/|k|) up to the window loss.
  So "twice the truth" (line 138) is correct.

**§5.**
- Theorem 1.3: replacing λ by ⌊λ⌋ changes the main term by at most (4/π³) log q_n/λ = O(1). The proof then combines Lemma 3.2,
  Lemma 2.6 and Theorem 4.2 with log(1/c) = log(A_n + 2). For λ ≥ 8, L ≤ 2 log λ and log L ≤ 2 log log λ
  (log log 8 = 0.73 > log 2). The hypotheses λ ≥ 8 and q_n ≥ 2 are exactly what the proof uses.
- Lemma 5.1: correct, including uniformity of log(λ/q_n) = o(log λ) on [q_n, q_{n+1}).
- Corollary 1.4:
  - (a) If q_n = 1, then q_{n+1} ≤ A + 1, so q_n ≥ 2 once λ ≥ A + 2. The main term is (2/π³) log²λ + O_A(1).
  - (b) q_n ≥ 2 for λ ≥ q₂.
  - (c) "If" is (b). "Only if" is NP item 4) with 2 < M < μ(α); μ is a supremum, so such approximations occur infinitely often.
  - (d) In the covering argument, 0 ≤ p ≤ q because q^{1−M} < 1, and the total length Σ 2(q + 1)q^{−M} tends to 0. Then
    ω(α) = Ω(α) = 2/π³ almost everywhere, so ω = Ω = 2/π³.
- Remark 5.2: q_n^{1+ε} ≤ a_{n+1}q_n < q_{n+1}, and the ratio 1 − (ε/(1+ε))² is right.

**§6.**
- Definition 6.1 and the half-disc argument: correct.
- Lemma 6.2: I checked it at s = 0, where the count is ⌊y₂⌋ − ⌈y₁⌉ + 1. I also checked:
  - the Stieltjes integration by parts with ψ(y−) = −ψ(−y);
  - ψ̂(r) = −1/(2πir) and the sign of c_r;
  - Σ|c_r| ≤ 2 log 2/π.

  `checks.txt` (6) confirms the formula numerically.
- Lemma 6.3: (a) (2/π)(1 + log(πℓ/2)) ≤ 1 + log(1 + ℓ) for ℓ ≥ 2/π; the minimum of the difference is ≈ 0.73, at ℓ ≈ 1.75.
  (b) Correct.
- Proposition 6.4, for all polygons:
  - Step 1 (structure of the columns) and Step 2 (Euler–Maclaurin with −ψ(−y) = ψ(y) + 1_Z(y)) are correct.
  - Step 3 bounds the five remainders X, S₁ − D̃_λ, B − B^♭, Z and S₃ correctly. For Z, the map (t, s) ↦ qt + ps preserves
    measure. The choice s₀ = min(½, 1/(4A_W)) gives |t + α_Γ s| ≤ ¾ in Lemma 6.3(b). The three s-ranges are handled correctly.
  - The bound ∫|D̃_λ(t, s)| dt ≤ C_W log λ/|s| holds.
- Lemma 6.5, for general s: I checked the edge formula, the disjoint cones of half-angle θ₀/4, (6.2) and (6.3),
  H − |G_Γ| ≤ |x|/(2π²|y|³), K(Z) = (2/π) log Z + O(1), and the scaling ∬_Q|D̃_λ| = ∬_{[−λ/2,λ/2]²}|F_W|.
- Lemma 6.6: ||a − b| − |a| − |b|| ≤ 2 min(|a|, |b|), with the cut at |s| = 1/log λ; the factor 4 is absorbed in C_W.
- Theorem 6.7: correct. For small λ all quantities are bounded and log 3 · log log 3 > 0.
- Proposition 6.8 (formula (*)):
  - the sides of W_α and their signs (hypotenuse upper, bottom lower), and β_{Γ₀} = −½ Σ e(m·);
  - the comparison with S_λ (the terms v = 0 and v = λ, and ψ versus {·});
  - I_λ(α) ≤ C_α log²λ in all three cases;
  - s = 3 in Lemma 6.5, since the slopes 0, ∞ and α are distinct.
- Corollary 1.5: the lattice set depends only on ⌊λ⌋. Rational α gives I_λ = O_α(log λ). The irrational case follows from
  Corollary 1.4(c), and the error for bounded partial quotients from Corollary 1.4(a).

**No error found in the main line.**

## Part 3. Problems, openness, novelty, credit (task 3)

**Quotations and citations.**
- I checked these kkr.tex quotations word for word: §0 item 3) (lines 478–484, Question 1.1), §2 (lines 692–702, Question 1.2),
  item 4) (lines 662–664) and formula (*) (lines 464–474). The main proposition is at lines 639–672.
- The paper says the citation in (*) is blank in the file. That is correct: kkr.tex line 464 reads "In [] the case of $W$ being a
  triangle". "Presumably [Po]" is a fair reading.
- I checked the [KLi21] Remark 2.1 quotation and the [KL18] phrase "does not hold in general" against the arXiv sources.
- The [KLi21] normalization factors 4π² and 2π, and the value 4/π², are right.
- The "irrational part" remark at the end of §9 is right: α = −n₂/n₁, θ = n₂, N = ⌊n₁⌋, with the factor 4π².

**Problems and openness.**
- Questions 1.1 and 1.2 are stated faithfully.
- Line 93 ("As far as we can tell, neither question has been answered") is consistent with targets/polygon-lebesgue/AUDIT.md:
  "new as far as we can tell"; papers from 2021 still call both questions open.
- §9 poses Questions 9.1–9.4 as the paper's own. The heuristic for 9.2 is labelled as a heuristic, and calling Table 3
  "inconclusive" is fair.

**Novelty.**
- The novelty sentence (line 142) claims: Proposition 4.1, Theorem 1.3, Corollary 1.4(a), (b), (d), the existence part of
  Corollary 1.5 for irrational α, Theorem 7.3 and Theorem 1.6. It credits the "only if" parts and the rational case to NP and the
  earlier work.
- This is consistent with AUDIT.md, and it rightly does not claim Theorem 7.9 (see R3).
- Theorem 1.6 is new as far as I can tell. NP's Proposition 2 II (kkr.tex 1521–1532) leaves the asymptotics of the slope
  contributions open, and evaluating them needs Theorem 7.3, uniform in θ.

**Credit to NP**, all correct:
- reduction to a convergent (§3, 785–807);
- the infinite expansion (739–781);
- the single-peak idea (§4);
- the proof of item 4) (§5, 1044–1202);
- the decomposition (§1, 496–624; §6, 1210–1245);
- the separation outline (§6);
- the shear inequality (1258–1265);
- M_α (1454–1465) and Proposition 2 I/II (1503–1517, 1521–1532).

There are two inaccuracies. Line 722 has a wrong line range, which R2 fixes. Line 791 understates NP's formula, which R3 fixes.

## Part 4. References (task 4)

- **Crossref.** All five DOIs resolve to the cited works, with matching authors, titles, volumes, issues and pages:
  - [Bo] 10.1098/rstl.1857.0037
  - [KL18] 10.1090/tran/7225
  - [KLi21] 10.1090/proc/15438
  - [Po] 10.1007/BF01665052
  - [Sk] 10.1007/BF01680022
- **zbMATH.** All data agree with the bibliography:
  - [NP] Zbl 0859.42011: St. Petersburg Math. J. 7, No. 4, 663–680 (1996), translated from Algebra Anal. 7, No. 4, 214–238 (1995).
  - [Po] Zbl 0592.42008 (Russian original, Zap. LOMI 149, 142–149) and Zbl 0658.42007 (J. Sov. Math. 42, No. 2, 1640–1646).
  - [Sk] Zbl 0516.42013 (Zap. LOMI 125, 154–165) and Zbl 0556.42004 (J. Sov. Math. 26, 2404–2411).
- **Title of [NP].** The paper uses the title of kkr.tex (line 397). zbMATH gives the printed translation as "On the behavior of
  *the* Lebesgue constants …" (optional O4).
- **Other entries.** The arXiv identifiers 1801.00608 and 2004.12236 are correct, and [Kh] is standard.
- **Rule check.** The bibliography contains no company names; the university name and the web-archive URL are neither
  technology companies nor AI labs.

## Part 5. Build, rules, numerics (task 5)

**Build and rules.**
- **Build.** I ran pdflatex three times in `/tmp/pa2poly/build` on an unmodified copy of `main.tex`.
  - The log has no errors, warnings, undefined references, or overfull/underfull boxes. The only regex hit is the package name
    `infwarerr`.
  - The output is 20 pages, and its pdftotext output is identical to that of the committed `main.pdf`, so the committed PDF is
    current.
- **Metadata** (pdfinfo of the committed PDF): Author "Curated by Paata Ivanisvili"; Creator and Producer empty (line 5); the
  `\author` line (36) is exactly "Curated by Paata Ivanisvili".
- **Acknowledgment line.** The last line before the bibliography (line 918, under `\subsection*{Acknowledgments}` at line 917) is
  exactly the prescribed acknowledgment sentence. I searched main.tex, STATUS.md and code/ case-insensitively for company, lab,
  product and agent names. There is no other occurrence in the paper or its code; STATUS.md only notes that the required
  sentence is the only one.

**Rerun of the paper's numerics.**
- I copied the code to `/tmp/pa2poly/code`, deleted the outputs, and ran with `taskset -c 0,1` and the thread variables set to 2.
  `checks.py` took 14 s and `norms.py` 63 s.
- Both reproduce `checks.txt` and `norms.txt` **byte for byte**.
- Every number in §8 agrees with these outputs after rounding:
  - Tables 1–3;
  - the ranges 1.60–1.76 and 54 → 227;
  - 0.0286 versus 0.0299, and 0.35 → 0.25 (not monotone), 4.7 and 0.045;
  - 1.82–1.95, variation below 0.05 in θ, and below 0.01 between main terms;
  - 18 %–67 %;
  - the accuracy bounds 6·10⁻³, 2·10⁻¹², 10⁻⁷ and 4·10⁻⁷, and the 439685 values in 300 cases.
- "About a minute on two processor cores" matches the measured 77 s.

**Own experiment: a triangle with three quadratic-irrational slopes.** This is evidence only.
- **Setup.**
  - The triangle W has vertices (0, 0), (1, √2 − 1) and (x₂, φx₂), where φ = (1 + √5)/2, x₂ = (√2 − 1 − σ₃)/(φ − σ₃) ≈ 0.4878 and
    σ₃ = 1 − √3.
  - Its sides are: the bottom side of slope √2 − 1 (lower, ε = −1), the left side of slope φ (upper), and the right side of
    slope 1 − √3 (upper, with ν = √2 − 1 − σ₃). All three slopes have bounded partial quotients, so μ = 2 and Theorem 1.6 predicts
    L_λ/log²λ → 12/π³ = 0.3870.
  - Control: the triangle with nearby rational slopes 2/5, 8/5 and −3/4 (same construction, exact rational arithmetic for the
    lattice points and for ψ).
- **Method** (script `/tmp/pa2poly/tri.py`, 2 cores).
  - On a grid of Q = [−½, ½]² with oversampling 4 in each direction (midpoints in s), each s-row gets FFTs in m of the column
    geometric sums (for D_λ) and of the boundary sums (for Φ = Σ ε_Γ B_Γ).
  - D̃_λ is computed in closed form by integrating over the columns.
  - ‖β_Γ‖₁ is a 1D Riemann sum with oversampling 64.
- **Validation.**
  - At λ = 50, the lattice-point count and D_λ, D̃_λ and Φ at 20 random points agree with direct lattice summation, adaptive
    quadrature and direct boundary sums to within 4·10⁻¹³.
  - Oversampling 8 instead of 4 changes all norms by at most 10⁻⁴ (λ ≤ 200 and λ = 1600).

| λ | L_λ (irr.) | ∬\|D̃_λ\| | Σ_Γ‖β_Γ‖₁ | L_λ − ∬\|D̃_λ\| | L_λ − ∬\|D̃_λ\| − Σ‖β_Γ‖₁ | L_λ/log²λ | control: L_λ − ∬\|D̃_λ\| | control: L_λ − ∬\|D̃_λ\| − Σ‖β_Γ‖₁ |
|---|---|---|---|---|---|---|---|---|
| 50 | 7.5776 | 5.8491 | 3.6833 | 1.7285 | −1.9549 | 0.4951 | 1.6264 | −1.7348 |
| 100 | 9.8494 | 7.4588 | 4.7117 | 2.3906 | −2.3211 | 0.4644 | 2.1280 | −1.8259 |
| 200 | 12.4582 | 9.2544 | 5.8531 | 3.2038 | −2.6493 | 0.4438 | 2.6423 | −1.8195 |
| 400 | 15.4432 | 11.2359 | 7.1046 | 4.2073 | −2.8973 | 0.4302 | 3.1746 | −1.7760 |
| 800 | 18.7523 | 13.4034 | 8.5956 | 5.3489 | −3.2467 | 0.4197 | 3.6587 | −1.8221 |
| 1600 | 22.3686 | 15.7569 | 10.1757 | 6.6117 | −3.5640 | 0.4110 | 4.1884 | −1.8911 |
| 3200 | 26.3729 | 18.2963 | 11.9469 | 8.0766 | −3.8703 | 0.4049 | 4.7064 | −1.8911 |
| 6400 | 30.6921 | 21.0216 | 13.9019 | 9.6705 | −4.2314 | 0.3996 | — | — |

The full outputs are in `/tmp/pa2poly/tri_irr.txt` and `/tmp/pa2poly/tri_rat.txt`. The control's own L_λ are 7.4813 … 23.0144.

**What the table shows.**
- For the irrational triangle, the increments of L_λ − ∬|D̃_λ| per doubling of λ themselves increase (0.66, 0.81, 1.00, 1.14,
  1.26, 1.47, 1.59), so the excess over ∬|D̃_λ| is of order log²λ.
- For the control the increments stay at about 0.5 (linear in log λ), as Theorem 7.9 and Lemma 7.5(ii) predict for rational
  sides.
- The remainder L_λ − ∬|D̃_λ| − Σ_Γ‖β_Γ‖₁ in the formula of Theorem 7.9 changes by about −0.33 per doubling (≈ −0.47 log λ) for
  the irrational triangle. For the control it stays at −1.8 ± 0.1. Both are far inside O(log^{3/2}λ).
- The two halves of the argument behave the same way:
  - ∬|Φ| − Σ‖β_Γ‖₁, the loss in Lemma 7.7, goes from −1.37 to −3.31;
  - ∬|D̃_λ − Φ| − ∬|D̃_λ| − ∬|Φ|, the loss in Lemma 6.6, goes from −1.28 to −1.68 for 400 ≤ λ ≤ 6400.
- L_λ/log²λ decreases to 0.3996 at λ = 6400, towards 12/π³ = 0.3870. Each ‖β_Γ‖₁ is (2/π³)log²λ + O(log λ): at λ = 6400 they are
  5.07, 4.37 and 4.46, against (2/π³)log²6400 = 4.95.

Conclusion: consistent with Theorem 7.9 and Theorem 1.6 at these λ; this is not a test of the asymptotic constants.

## Part 2(a). Own derivation of Proposition 4.1 for arbitrary phases and windows (written BEFORE reading the proof in §4)

Read so far: §1–§3 and the statement of Proposition 4.1 (lines 1–308). Notation as in the paper: F_N(τ) = |sin πNτ / sin πτ|,
x_k = {kp/q} (k ∈ K_q), |b_k| = |w_k| ∈ [1/(2π|k|), min(1/(4|k|), 1/(2π|k|) + 1/(2q))], L = log q + 2, (S_c): ‖dp/q‖ ≥ c/|d| for 0<|d|<q.

**Step 0 (windows reduce to phases).** E_{M,M′}(t − x_k) = e(M(t − x_k)) D_{N−1}(t − x_k), so P(t) = e(Mt) Σ_k b′_k D_{N−1}(t − x_k) with
b′_k = b_k e(−Mx_k), |b′_k| = |b_k|. Hence the window [M, M′] is the window [0, N−1] with other unimodular phases; the statement for
arbitrary phases on [0, N−1] implies the one for all windows. Only |E_{M,M′}| = F_N enters, except in the weak-type step, which is
valid for complex coefficients (Lemma 2.3(b)).

**Step 1 (trivial regime).** c ≤ ‖p/q‖ ≤ 1/2, so log(1/c) ≥ log 2, and log L ≥ log(2 + log 2) > 0.98: the factor
(log L + log(1/c)) is ≥ 1.67, so every O(L + log N) error is admissible. If log(1/c) ≥ L the claim is trivial: ‖P‖₁ ≤ Λ_q(1 + log N)
≤ L(1 + log N)/2 and 0 ≤ T_q(N) ≤ (4/π³)·log q·log N, so |‖P‖₁ − T_q(N)| ≤ C L (L + log N) ≤ C (L + log N) log(1/c).
So assume log(1/c) < L. Also q = 2 is trivial (one peak, ‖P‖₁ = (1/4)‖F_N‖₁ = (1/π²)log N + O(1), T_2(N) = O(log N)); assume q ≥ 3,
so L² > 8.

**Step 2 (windows).** ρ_k = c/(|k|L²) ≤ 1/16, I_k = [x_k − ρ_k, x_k + ρ_k]. Dyadic blocks B_m = {k ∈ K_q : 2^m ≤ |k| < 2^{m+1}}:
two distinct indices j, k of B_m satisfy 0 < |j − k| < min(q, 2^{m+2}), so by (S_c) their points are c/2^{m+2}-separated. For j ≠ k:
‖x_j − x_k‖ ≥ c/|j − k| ≥ c/(|j| + |k|).

*Points inside a window.* If j ≠ k and ‖x_j − x_k‖ ≤ 2ρ_k, then |j − k| ≥ |k|L²/2, so |j| ≥ |k|(L²/2 − 1). An arc of length 4ρ_k
contains at most 4ρ_k·2^{m+2}/c + 1 points of B_m, so
Σ_{j ≠ k, ‖x_j − x_k‖ ≤ 2ρ_k} |b_j| ≤ Σ_{m ≤ log₂q} (4/(|k|L²) + 2^{−m−2}·1[2^{m+1} > |k|(L²/2 − 1)]) ≤ C/(|k|L).   (W)

*Disjoint "good" windows.* Call j bad if x_j ∈ 2I_k for some k ≠ j with |k| ≤ |j| (|k| = |j| is impossible: ‖2jp/q‖ ≥ c/(2|j|) >
2ρ_j). If |j| ≥ |k| and I_j ∩ I_k ≠ ∅ then ‖x_j − x_k‖ ≤ ρ_j + ρ_k ≤ 2ρ_k, so j is bad: the good windows are pairwise disjoint.
By (W), Σ_{bad j} |b_j| ≤ Σ_k C/(|k|L) ≤ C.

**Step 3 (main term).** By Lemma 2.2 (ρ_k ≤ 1/2): |b_k|∫_{I_k} F_N(t − x_k) dt = |w_k|((4/π²)log⁺(Nρ_k) + O(1)). With
|w_k| = 1/(2π|k|) + O(1/q), Λ_q ≤ L/2, X = Nc/L², K = ⌊q/2⌋ (each |k| < q/2 occurs twice in K_q, |k| = q/2 once):
Σ_k |w_k|∫_{I_k}F_N(t − x_k) = (4/π³) Σ_{k ≤ K} k^{−1} log⁺(X/k) + O(L + log N).
For X > 1, K′ = min(K, X): Σ_{k ≤ K′} k^{−1}log(X/k) = log X log K′ − ½log²K′ + O(1 + log X) (monotone pieces of u ↦ log(X/u)/u),
which is ½log²X if K′ = X and ½(log²X − log²(X/K)) if K′ = K. Hence the main term is (2/π³)(log²X − (log⁺(X/K))²) + O(L + log N).
Since 0 ≤ log N − log X = log(L²/c) = O(log L + log(1/c)) and |log(q/K) − log 2| ≤ 1, comparing with T_q(N) costs
O((min(log N, L) + 1)(log L + log(1/c))) + O((log L + log(1/c))²), and the last term is ≤ C L (log L + log(1/c)) because log(1/c) < L.
Bad windows: Σ_{bad k}|b_k|∫F_N ≤ C(1 + log N).

**Step 4 (interaction).** On I_k write P = b_k E_{M,M′}(· − x_k) + R_k. Then Σ_k ∫_{I_k}|R_k| ≤ Σ_k Σ_{j ≠ k}|b_j|∫_{I_k}F_N(t − x_j)dt.
(i) Pairs with ‖x_j − x_k‖ ≤ 2ρ_k: ∫_{I_k}F_N(· − x_j) ≤ 1 + log N, and by (W) the sum is ≤ (1 + log N)Σ_k C/(|k|L) ≤ C(1 + log N).
(ii) Pairs with ‖x_j − x_k‖ > 2ρ_k: on I_k, ‖t − x_j‖ ≥ ‖x_j − x_k‖/2, so ∫_{I_k}F_N(· − x_j) ≤ 2ρ_k/‖x_j − x_k‖ and the term is
≤ (1/(2L²))·c/(|j||k|‖x_j − x_k‖). For j ∈ B_a, k ∈ B_b with b ≤ a, Lemma 2.4(b) (separation c/2^{a+2}, nearest distance
≥ c/(2^{a+1} + 2^{b+1})) gives Σ_{j ∈ B_a} 1/‖x_j − x_k‖ ≤ (2(2^{a+1} + 2^{b+1}) + 2^{a+3}(a+1)log 2)/c, hence
Σ_{k ∈ B_b}Σ_{j ∈ B_a} c/(|j||k|‖x_j − x_k‖) ≤ C(a + 1); for b > a sum first over k ∈ B_b with j fixed: ≤ C(b + 1). Summing over
a, b ≤ log₂ q: Σ_{j≠k} c/(|j||k|‖x_j − x_k‖) ≤ C log³q, so (ii) ≤ C L. (The order of summation matters: summing over j first
for all blocks produces a spurious q/L² from the nearest point.)
So Σ_k ∫_{I_k}|R_k| ≤ C(L + log N).

**Step 5 (off the windows).** U = ∪_k I_k. For t ∉ U and each block B_m, t is at distance ≥ c/(2^{m+1}L²) from every point of
B_m, so by Lemma 2.4(b) Σ_{k ∈ B_m}|b_k|F_N(t − x_k) ≤ (1/(2^{m+3}))Σ 1/‖t − x_k‖ ≤ L²/(2c) + (m + 1)/c, and
Y := sup_{T∖U}|P| ≤ C L³/c. Layer cake with Lemma 2.3(b) (B = Λ_q ∈ [1/(2π), L/2]):
∫_{T∖U}|P| ≤ ∫_0^Y min(1, 15B/y)dy ≤ 15B(1 + log⁺(Y/(15B))) ≤ C L(log L + log(1/c)).

**Step 6 (conclusion).** Upper bound: ‖P‖₁ ≤ Σ_{all k}∫_{I_k}|P| + ∫_{T∖U}|P| (overlaps only help).
Lower bound: ‖P‖₁ ≥ Σ_{good k}∫_{I_k}|P| ≥ Σ_{good k}(|b_k|∫_{I_k}F_N(· − x_k) − ∫_{I_k}|R_k|). Steps 3–5 give
|‖P‖₁ − T_q(N)| ≤ C(log N + L)(log L + log(1/c)). Only |b_k| and the separation entered, apart from Lemma 2.3(b).

*Peak structure / factor 2.* The k-th peak is kept only on a window of radius ≍ c/|k| (up to the L² loss), so it contributes
(4/π²)|w_k| log(N/|k|) instead of (4/π²)|w_k| log N; Σ_{k ≤ q/2} (1/k)log(N/k) ≈ ½log²N for q ≈ N, while the triangle inequality
gives Σ(1/k)log N ≈ log q log N: the factor 2. The tails 1/‖t − x_k‖ beyond the windows are controlled collectively by Lemma 2.3(b).

**Verdict on statement 1 of STATUS.md (Proposition 4.1, arbitrary phases |b_k| = |w_k| and windows [M, M′]), own derivation:
the statement is true.** (Comparison with the paper's proof: below.)

**Comparison with the paper's proof (lines 323–449), read after the derivation above.** Same architecture (windows of radius
≍ c/(|k|L²), interaction via a double sum over dyadic blocks, sup bound O(L³/c) off the windows, layer cake with Lemma 2.3(b)).
Differences: the paper uses Y = 8L²/c, open windows U_k, and the partition V_k = {κ(t) = k} where κ(t) is the index of largest |k|
among the windows containing t (the *small* window wins; the loss is E_U), whereas I discarded the "bad" indices (the *large* window
wins). Both are correct. Every constant was rechecked: (4.1) and δ_j; (4.2) needs L² ≥ 4 (true, L ≥ 2); |k′| > 15|k| on overlaps;
Lemma 4.3 (16(1 + (j+1)log 2) ≤ 27.1(j+1), Σ_{m ≤ J₁} m² ≤ J₁³, factor 2 from symmetry gives 54.2 ≤ 55 — the doubling is implicit
in the text but the constant 55 accounts for it); Lemma 4.4 (count 2^{j+4−i}/(cY) + 1, log(3·2^{j+1−i}) ≤ m + 3,
Σ_j Σ_{m ≤ j}(m + 3) ≤ 4J₁³, Σ_m 2^{−m−1}(m + 3) = 2.5); Lemma 4.5 (case k ∈ Π(k′): V_k ∩ U_{k′} = ∅ and ‖t − x_{k′}‖ < 3ρ_k,
integral log(3|k′|/|k|); numerics 22.7L + 3.7L ≤ 27L and 5.6L ≤ 6L with J₁ ≤ 1.45L, J₁³ ≤ 3.05L³); Lemma 4.6 (η_j, Z₀ ≤ 6.35L³/c
≤ 6.6L³/c, monotonicity of x(1 + log⁺(Z₀/x))); Lemma 4.7 (all cases q = 2, X < ⌈q/2⌉, X ≥ ⌈q/2⌉; 1 < q/(2K′) ≤ 2); the passage
X = N/Y → N (log Y ≤ 5log L + log(1/c); (log⁺u)² − (log⁺v)² ≤ 2log⁺u·log(u/v)). The proof uses |b_k| only, and E_{M,M′} only
through |E| ≤ min(N, 1/(2‖τ‖)), Lemma 2.2 and Lemma 2.3(b) (complex coefficients). **Statement 1 (Proposition 4.1 for arbitrary
phases and windows): VALID.**

## Part 2(b). Own derivations for §7 (written from the statements only, BEFORE reading the proofs at lines 684–815)

Read for this part: the statements at lines 667–683, 688–690, 702–708, 713–720, 736–741, 750–754, 763–768, 780–785, 793–799 and
the definitions of §6 (β_Γ, B_Γ, ε_Γ).

**Lemma 7.1 (shifted exact formula).** pj/q + θ = (pj + j₀)/q + β₀/q; with r = pj + j₀ and r mod q ≤ q − 1, ((r mod q) + β₀)/q < 1,
so {pj/q + θ} = {r/q} + β₀/q. Lemma 3.1(a) with r = pj + j₀ and e(−kpj/q) = e(−jx_k) gives
f_{p/q,θ,N} = (w₀ + β₀/q)D_N + Σ_k w_k e(−kj₀/q) D_N(· − x_k). The new phases have |b_k| = |w_k|. **VALID.**

**Lemma 7.2 (reduction with carries).** γ = α − p/q, |γj| < 1/q for 0 ≤ j ≤ N; u_j = {pj/q + θ} = (r_j + β₀)/q with
r_j = (pj + j₀) mod q. Then {αj + θ} = u_j + γj − 1[j ∈ P₊] + 1[j ∈ P₋], P₊ = {u_j + γj ≥ 1}, P₋ = {u_j + γj < 0}.
j ∈ P₊ forces γ > 0, r_j = q − 1 (a single residue class of j mod q, as p is invertible) and γj ≥ (1 − β₀)/q, i.e. j ≥ j*:
P₊ is a set of consecutive terms of an arithmetic progression with difference q. j ∈ P₋ forces γ < 0, r_j = 0 and
|γ|j > β₀/q: again consecutive terms of a progression. At most one of P± is nonempty. With Lemma 2.1(c),(d):
‖f_{α,θ,N} − f_{p/q,θ,N}‖₁ ≤ (1/(qN))·2N(1 + log(N + 1)) + (1 + log(N + 1)) ≤ 3(1 + log(N + 1)) ≤ 4(1 + log(N + 1)).
(q = 1 included: u_j = {θ}.) For θ = 0, P₊ = ∅ and P₋ = {j > 0 : q | j} (Lemma 3.2). **VALID.**

**Theorem 7.3.** For convergents, |α − p_n/q_n|N < N/(q_nq_{n+1}) < 1/q_n. Lemma 7.2, then Lemma 7.1 with |w₀ + β₀/q| < 1, then
Proposition 4.1 with M = 0, M′ = N, phases b_k = w_k e(−kj₀/q) and c = 1/(A_n + 2) (Lemma 2.6); T_q(N + 1) − T_q(N) = O(1) and
L ≤ log N + 2 give the same error as in Theorem 1.3, with constants independent of θ. **VALID** (given Proposition 4.1 with phases).

**Lemma 7.4.** (iv) From Lemma 7.1: ‖f‖₁ ≤ (1 + Λ_q)(1 + log(N + 1)) ≤ (2 + log q)(1 + log(N + 1)); q = 1: f = {θ}D_N.
(ii) Dirichlet: 1 ≤ q′ ≤ N with |q′α − p′| ≤ 1/(N + 1), so |α − p′/q′|N < 1/q′ (reduce to lowest terms; the inequality survives).
Then f = f_{p′/q′} + γΣ_j j e(j·) ∓ Σ_{P±} e(j·), and: f_{p′/q′} = (w₀ + β₀/q′)D_N + Σ_k b_k D_N(· − x_k) has weak type
15(1 + Λ_{q′})/y by Lemma 2.3(b) (the points 0, x_k are distinct); |γΣ j e(jt)| ≤ |γ|(N|D_N| + Σ_{u<N}|D_u|) ≤ 1/‖t‖, weak type
2/y; a progression sum has |·| ≤ 1/(2‖q′t‖), weak type 1/y. Hence |{|f| > y}| ≤ C₂ log N/y for N ≥ 3. (i) From (ii) and |f| ≤ N + 1
by the layer cake, or from Lemma 7.2 + (iv) with q′ ≤ N. (iii) E = {|f| > y₀}, y₀ = C₂ log N·e^{√log N}: |E| ≤ e^{−√log N} and
∫_{T∖E}|f| ≤ ∫₀^{y₀} min(1, C₂log N/y)dy = C₂ log N(1 + √log N) ≤ 2C₂ log^{3/2}N for N ≥ 3 (log 3 > 1). **VALID.**

**Lemma 7.5.** The number of integers in an open interval of length ℓ lies in [ℓ − 1, ℓ + 1), so J ∈ [ℓ − 2, ℓ) with
ℓ = λ(b_Γ − a_Γ) ≥ 5, hence J ≥ 3. (My first draft said "(ℓ − 1, ℓ + 1)" and "J ≥ 4". That is wrong when ℓ = 5 and the endpoints
are integers; J ≥ 3 is what Lemma 7.4 needs.) Substituting m = m₀ + j: β_Γ(τ) = e(m₀τ)Σ_{j ≤ J}({α_Γ j + θ_Γ} − ½)e(jτ), which is the
formula; the norm difference is ≤ ½‖D_J‖₁. (i), (ii), (iii) from Lemma 7.4(i), (iv), (iii) with N = J, using log J = log λ + O_W(1)
and e^{−√log J} ≤ C_W e^{−√log λ} (√x − √(x − c) ≤ c/√x). **VALID.**

**Lemma 7.6 (shear).** Second identity: translation invariance in t for each s. First: put u = t + α″s, δ = α′ − α″; the inner
integral is ∫_{−1/2}^{1/2}1_E(u + δs)ds = |δ|^{−1}∫_{I}1_E over an interval I of length |δ|, which is ≤ ⌈|δ|⌉|E|/|δ| ≤ (1 + 1/|δ|)|E|.
**VALID.**

**Lemma 7.7 (no interaction).** Upper bound: triangle inequality. Lower bound: A_i = {(t,s): t + α_i s ∈ E_i},
A′_i = A_i ∖ ∪_{j≠i}A_j (disjoint). ∬|H| ≥ Σ_i∬_{A′_i}(|G_i| − Σ_{j≠i}|G_j|), G_i(t,s) = g_i(t + α_i s);
∬_{A′_i}|G_i| ≥ ∫_{E_i}|g_i| − Σ_{j≠i}(1 + 1/|α_i − α_j|)|E_j|‖g_i‖₁ and ∬_{A′_i}|G_j| ≤ (1 + 1/|α_i − α_j|)|E_i|‖g_j‖₁ by
Lemma 7.6; relabelling, the two error sums coincide, which gives exactly the factor 2 of the statement. **VALID.**

**Corollary 7.8.** Theorem 6.7 with M_λ ≤ C_W log²λ from Lemma 7.5(i) (small λ trivial). **VALID** (given Theorem 6.7, which I
checked for general polygons, see Part 1).

**Theorem 7.9 / Theorem 1.6.** Corollary 7.8 + Lemma 6.5 give L_λ = (2s/π³)log²λ + ∬|Σ_Γ ε_Γ B_Γ| + O(log λ log log λ). Rational
sides: ∬|B_Γ| = ‖β_Γ‖₁ ≤ C log λ (Lemma 7.5(ii)), removed at cost O(log λ). Irrational sides have pairwise distinct slopes (no
parallel sides), so Lemma 7.7 with ω = ε_Γ, θ = λν_Γ, g = β_Γ, E = E_Γ (Lemma 7.5(iii)) gives
∬|Σ_irr| = Σ_irr‖β_Γ‖₁ + O(log^{3/2}λ) + O(e^{−√log λ}log²λ) = Σ_irr‖β_Γ‖₁ + O(log^{3/2}λ). For the second part,
‖β_Γ‖₁ = ‖f_{α_Γ,θ_Γ(λ),J(λ)}‖₁ + O(log λ), and Theorem 7.3 — uniform in θ, which is essential because θ_Γ moves with λ — with
Lemma 5.1 gives (2/π³)log²J + o(log²J), and log J = log λ + O(1); bounded type: O(log λ log log λ). Theorem 1.6 follows.
**VALID.**

**Comparison with the paper's §7 proofs (lines 684–819), read after the derivations above.** The proofs agree with my
derivations. The differences below are not errors, except the one recorded as R1:
- **Lemma 7.2** (line 698). The paper bounds both progression sums, giving 2/q + 2 ≤ 4. At most one of P± is nonempty
  (P₊ ≠ ∅ forces γ > 0, P₋ ≠ ∅ forces γ < 0), which would give 3 (optional O2). The remark at line 700 is correct: P₊ = ∅ for
  θ = 0, and the lemma then reduces to Lemma 3.2.
- **Theorem 7.3.** Same argument. At line 711, w₀ + β₀/q < (q − 1)/(2q) + 1/q ≤ 1.
- **Lemma 7.4(ii).** The paper applies Lemma 2.3(b) to f_{p/q} and Chebyshev's inequality to R = f_α − f_{p/q}, with
  ‖R‖₁ ≤ 4(1 + log(N + 1)). This is shorter than my three-part decomposition, and the constants are right. Parts (iv), (i) and
  (iii) are as in my derivation. The Dirichlet step uses |qα − p| < 1/N with q ≤ N, which is correct.
- **Lemma 7.5.** The paper's J ≥ 3 is right; see my correction above. But the hypothesis λ ≥ 5/(b_Γ − a_Γ) does not make λ
  large:
  - for a side with b_Γ − a_Γ ≥ 5 it allows λ = 1 (and λ < 1 when b_Γ − a_Γ > 5);
  - there (i) and (ii) would force ‖β_Γ‖₁ ≤ 0, and log^{3/2}λ in (iii) is undefined for λ < 1.

  The proof needs log J = log λ + O_W(1) with log λ bounded away from 0, so λ ≥ 3 must be added (R1). All uses of the lemma are
  for large λ: Corollary 7.8 ("for large λ"), Theorem 7.9 ("We may assume that λ is large") and Remark 7.10.
- **Lemmas 7.6 and 7.7, Corollary 7.8, Theorem 7.9 and Remark 7.10.** Same arguments as mine, and the constants are right: the
  factor 2 in Lemma 7.7, the bounded e^{−√log λ}log²λ, and the exponent 1 + ε/2 in Remark 7.10.
- **Attributions** at lines 722 and 791: see R2 and R3.

## Part 2(c). Own derivation of Remark 7.10

(The remark contains its own short argument; I derived it independently.) By Theorem 7.9 and the second part of it for the other
irrational sides, L_λ/log²λ = (2/π³)(s + s′ − 1) + ‖β_{Γ₁}‖₁/log²λ + o(1). J(λ) = #(Z ∩ (λa, λb)) − 1 satisfies
λ(b − a) − 2 ≤ J ≤ λ(b − a); at each λ at most one integer crosses each endpoint, so J changes by at most 2 at a time and every
integer interval [T, T + 2] (T large) is hit. For n in the subsequence with n large, a_{n+1} ≥ q_n^ε gives q_{n+1} > q_n^{1+ε}
> q_n^{1+ε/2} + 2 and q_{n+1} > q_n + 2. Choose λ_n with J ∈ [q_n, q_n + 2] and λ′_n with J ∈ [q_n^{1+ε/2}, q_n^{1+ε/2} + 2]; both lie
in [q_n, q_{n+1}). Theorem 7.3 (uniform in θ) and log A_n = o(log q_n) give ‖f‖₁/log²J → 2/π³ along λ_n and
→ (2/π³)(1 − (ε/(2 + ε))²) along λ′_n, since log(J/q_n)/log J → (ε/2)/(1 + ε/2). With log J = log λ + O(1), the two limits of
L_λ/log²λ differ. (The exponent 1 + ε/2 rather than 1 + ε leaves room for the +2.) **VALID.**

Comparison: the remark's own argument (lines 817–819) is the one above; the constants and the choice 1 + ε/2 coincide.

## Required changes

None of these affects any theorem, corollary or proof of a stated result.

**R1 (line 737, Lemma 7.5: hypothesis).**
- Replace "Let $\Gamma$ be a non-vertical side of a polygon $W$ and $\lambda\ge5/(b_\Gamma-a_\Gamma)$."
  by "Let $\Gamma$ be a non-vertical side of a polygon $W$ and $\lambda\ge\max\bigl(3,5/(b_\Gamma-a_\Gamma)\bigr)$."
- Reason: if b_Γ − a_Γ ≥ 5 the current hypothesis allows λ = 1, and allows λ < 1 when b_Γ − a_Γ > 5. Then J ≥ 3 and β_Γ ≠ 0 in
  general. But (i) and (ii) claim ‖β_Γ‖₁ ≤ C log²1 = 0 and ≤ C log 1 = 0, and log^{3/2}λ in (iii) is undefined for λ < 1.
- With λ ≥ 3 the proof at line 745 works unchanged: log J = log λ + O_W(1) with log λ > 1, and all quantities are bounded for λ
  in a bounded range.
- Every use is for large λ, so nothing else changes: Corollary 7.8 (line 788), Theorem 7.9 (line 801) and Remark 7.10.

**R2 (line 722, location of the proofs in [NP]).**
- Replace "these are proved in \cite[\S3, lines 785--834]{NP}."
  by "these are proved in \cite[\S3]{NP}, in lines 739--781 (item 1)), 785--807 (item 2)) and 811--834 (item 5))."
- Reason: kkr.tex §3 begins at line 735. "proving (1)" is at line 781, "proving a half of (2)" at line 807, and "proving (5)" at
  line 834. So item 1), which corresponds to Lemma 7.4(iv), is proved outside the cited range. The paper itself cites lines
  739–781 for this argument at lines 138 and 276.

**R3 (line 791, and line 136: credit for the separated formula).**
- The problem: NP's formula (kkr.tex 1269–1279, stated for every polygon) is

      L_λ = ∬|D̃_λ| + Σ_α ∬ |Σ_{Γ: α_Γ = α} ε(Γ) e(ν_Γ λ s) Σ_m {α m + λ ν_Γ} e(m(t + α s))| + o(log²λ).

  The boundary terms are already split into groups of parallel sides, by the argument of kkr.tex 1255–1265 (property (5) and the
  shear inequality).
- Corollary 7.8 has a single norm of the sum over all sides, so line 791 ("Corollary 7.8 is the formula of [NP, lines
  1269–1279]") understates NP.
- For polygons without parallel sides, NP's formula together with item 2) of their §0 is, in substance, the first formula of
  Theorem 7.9 with o(log²λ) in place of O(log^{3/2}λ). The paper does not claim Theorem 7.9 as new (line 142), and it credits the
  method of separation at lines 140 and 669. But the formula itself is credited nowhere.
- Replace line 791 by:
  "Corollary~\ref{cor:star-all} is the first step of the formula of \cite[\S6, lines 1269--1279]{NP}. That formula, whose
  remainder is $o(\log^2\lambda)$, also separates the contributions of sides with different slopes, by the argument sketched in
  \cite[\S6, lines 1255--1265]{NP}, which Lemmas~\ref{lem:shifted-bounds}--\ref{lem:nointeraction} carry out. For polygons
  without parallel sides it gives, together with \cite[\S0, item 2)]{NP}, the first formula of Theorem~\ref{thm:nopar} with
  $o(\log^2\lambda)$ in place of $O(\log^{3/2}\lambda)$."
- In line 136 replace "and $\beta_\Gamma$ is an inhomogeneous sawtooth sum attached to the side $\Gamma$, as in \cite[\S6]{NP};"
  by "and $\beta_\Gamma$ is an inhomogeneous sawtooth sum attached to the side $\Gamma$, as in \cite[\S6]{NP}; with
  $o(\log^2\lambda)$ in place of $O(\log^{3/2}\lambda)$ this formula is, in substance, the formula of \cite[\S6,
  lines 1269--1279]{NP};".

## Optional suggestions

- **O1 (line 646).** "(Corollary~\ref{cor:star-all})" → "(Lemma~\ref{lem:boundary-sums}(i))". The bound M_λ ≤ C_W log²λ is
  proved in Lemma 7.5(i); Corollary 7.8 only uses it.
- **O2 (line 698, proof of Lemma 7.2).** Note that at most one of P₊ and P₋ is nonempty, since P₊ ≠ ∅ forces γ > 0 and P₋ ≠ ∅
  forces γ < 0. This gives the constant 3 instead of 4; it is not needed.
- **O3 (line 367, proof of Lemma 4.3).** The last sentence ends with (27.1/c)J₁³, which bounds only the pairs with i ≤ j. Add
  "and the doubling from the first sentence gives Σ₂ ≤ (54.2/c)J₁³ ≤ (55/c)J₁³". The constant 55 in the statement already
  accounts for the doubling.
- **O4 (line 935, [NP]).** Optionally add that the printed translation is titled "On the behavior of the Lebesgue constants for
  two-dimensional Fourier sums over polygons" (Zbl 0859.42011). The present title is that of kkr.tex.
- **O5 (lines 140 and 669).** The outline of [NP, §6] is cited with two different line ranges, 1206–1290 and 1246–1279.
  Harmonize them, for example 1246–1279 for the separation and 1206–1245 for the decomposition.
- **O6 (§8).** Theorem 1.6 has no numerical illustration. A short table like the one in Part 5 of this report (a triangle with
  three quadratic-irrational slopes and a rational control) would fit §8 and need one new script in `code/`.

## Re-review (round 1)

Written 2026-12-07, completed 07:25 UTC. Same rules as round 0: scratch work in `/tmp/pa2poly` only, no git write commands, and
this file is the only file written. For this round `AUDIT_paper_1.md` was read, as the re-review request permits.

**Version checked.**
- `main.tex` md5 ae06bf845126a6ab1e3795cef2f94808 (945 lines) and `main.pdf` md5 2f104c7ef3a65bba199bdbfbb67e5f94 (20 pages).
  Both md5s were recomputed and match the request.
- Inputs: `REVISIONS.md`, `AUDIT_paper_1.md` (required and optional items) and `STATUS.md` (read only).
- Method: a line diff and a read-only word diff (`git diff --no-index --word-diff`) of the version audited in round 0 (md5
  53a871c2…, my copy in `/tmp/pa2poly/build`) against the revision.
  - Exactly 14 lines differ, and each was replaced by one line: 70, 136, 141, 367, 476, 495, 644, 723, 737, 745, 791, 905, 913
    and 915. This is the list in `REVISIONS.md`.
  - Both versions have 945 lines, so the line numbers in the round-0 parts of this report still apply.
  - Nothing else changed. The abstract (lines 41–47) and the statements of Theorems 1.3, 1.6, 7.3 and 7.9 are untouched.
  - `code/` is byte-identical to my round-0 copy (`common.py`, `checks.py`, `norms.py`, `checks.txt`, `norms.txt`).
- Every new quotation of a source was checked against `kkr.tex` (md5 cb6810181e5f0008c6c37b22b01bcee4) and the arXiv sources of
  [KL18] and [KLi21].

### 1. My required changes R1–R3

**R1 (Lemma 7.5, hypothesis): applied correctly.**
- Line 737 now reads "$\lambda\ge\max\bigl(3,5/(b_\Gamma-a_\Gamma)\bigr)$", exactly as specified. The conclusions (i)–(iii) are
  unchanged.
- The proof (line 745) now adds "in particular $J\ge3$ and $\log J=\log\lambda+O_W(1)$, where $\log\lambda>1$ since
  $\lambda\ge3$". Both claims hold:
  - The open interval (λa_Γ, λb_Γ) has length λ(b_Γ − a_Γ) ≥ 5, so it contains at least 4 integers and J ≥ 3.
  - J ≥ λ(b_Γ − a_Γ) − 2 ≥ (3/5)λ(b_Γ − a_Γ), which gives log J = log λ + O_W(1).
  - log 3 > 1, so log log λ and log^{3/2}λ in (i)–(iii) are defined and positive.
- I checked every reference to the lemma (lines 644, 788, 791, 806, 810 and 818), and each is compatible with the new hypothesis:
  - **Line 644**, which now reads "Lemma 7.5(i) and the proof of Corollary 7.8". The bound M_λ ≤ C_W log²λ for every λ ≥ 3 is
    the lemma for large λ, plus boundedness for λ in a bounded range. The proof of Corollary 7.8 (line 788) says exactly this:
    "for large λ, and for small λ the quantities are bounded". The reference is correct.
  - **Line 788** (Corollary 7.8): large λ, and small λ is bounded. Correct.
  - **Line 791** (new paragraph): it uses 7.5(ii) only in an asymptotic statement. Correct.
  - **Lines 806 and 810** (proof of Theorem 7.9): line 802 says "We may assume that λ is large". Correct.
    - The statement of Theorem 7.9 for λ ≥ 3 is unaffected. β_Γ is defined for every λ in §6, independently of the lemma, and
      every quantity is bounded for λ in a bounded range.
  - **Line 818** (Remark 7.10): only at λ_n, λ′_n → ∞. Correct.
- `STATUS.md` (row for Lemma 7.5) carries the new hypothesis.

**R2 (location of the proofs in [NP]): applied correctly.**
- It was applied in the per-item form, which also settles audit 1's R1 on the same line.
- Line 723 now reads: "these are proved in \cite[\S3]{NP}: item 1) in lines 739--781, the upper bound in item 2) in lines
  785--807 and item 5) in lines 811--834."
- In `kkr.tex`:
  - The rational case begins at line 739 ("First of all consider the case α = p/q") and ends at line 781 ("proving (1).").
  - The argument from Dirichlet's theorem runs from line 785 to line 807 ("proving a half of (2)"). That half is the upper bound,
    which is what (i) uses.
  - The concentration argument runs from line 811 to line 834 ("proving (5).").
- The matching earlier in the same sentence is correct: (i) is the upper bound in item 2), (iii) is item 5) and (iv) is item 1).
- "The upper bound in item 2)" is more precise than my wording.

**R3 (credit for NP's formula at `kkr.tex` lines 1269–1279, and what Corollary 7.8 adds): applied correctly, and more fully than
requested.**
- Line 136 adds: "With $o(\log^2\lambda)$ in place of $O(\log^{3/2}\lambda)$, this formula is, in substance, what the formula of
  \cite[\S6, lines 1269--1279]{NP} gives for polygons without parallel sides (see the discussion after
  Corollary~\ref{cor:star-all})". This is my sentence, with a pointer added.
- Line 791 is now a paragraph. I checked it sentence by sentence:
  1. "Corollary 7.8 is the first step towards the formula of [NP, §6, lines 1269–1279]: it makes precise the separation of D̃_λ
     from the boundary sums asserted in [NP, §6, lines 1256–1257]." Correct. `kkr.tex` 1256–1257: "Therefore we are able again
     to separate the contribution of D̃_{W,λ} into L_λ from that of the sum Σ_Γ …".
  2. "What it adds to [NP] is a complete proof of this step, for every polygon and every real λ ≥ 3, with the same remainder
     O_W(log λ log log λ) as in (1.1); in [NP, §6] the remainder of the decomposition is described as 'small terms', and the
     formula has the remainder o(log²λ)." Correct.
     - "small terms" is at `kkr.tex` line 1243, and the formula at 1269–1279 ends with o(log²λ).
     - What is claimed as added is exactly what Theorem 6.7 and Corollary 7.8 prove (re-derived in Part 2(b)).
  3. "Corollary 7.8 does not separate the sides of different slopes, whereas the formula of [NP] does: up to O_W(log λ), its
     second term is Σ_α ∬_Q |Σ_{Γ: α_Γ=α} ε_Γ B_Γ|, the sum over the slopes α of the non-vertical sides." The parenthesis adds:
     "replacing {·} by ψ and the closed ranges of m by open ones costs Dirichlet kernels". Correct:
     - NP's ε(Γ) (`kkr.tex` 1218–1219) is +1 iff W and the trapezoid T(Γ) below Γ lie on the same side of Γ, so it is the
       paper's ε_Γ.
     - NP's sum runs over the non-vertical sides (`kkr.tex` 1211), and e^{2πiν_Γλs} = e(λν_Γ s).
     - Replacing {x} by ψ(x) = {x} − 1/2 changes each inner sum by −½ Σ_m e(m(t + α_Γ s)). After the measure-preserving shear,
       its L¹(Q) norm is O_W(log λ).
     - The closed and open ranges differ by at most two terms of modulus at most 1.
  4. "the separation rests on the argument sketched in [NP, §6, lines 1257–1265], which uses property 5) and the shear
     inequality". Correct: these are the lines where `kkr.tex` separates the slopes.
  5. "If no two sides are parallel, this term is Σ_Γ ‖β_Γ‖₁ + O_W(log λ), and with Lemmas 6.5 and 7.5(ii) the formula of [NP]
     becomes the first formula of Theorem 7.9 with o(log²λ) in place of O(log^{3/2}λ)." Correct:
     - For one side, ∬_Q |B_Γ| = ‖β_Γ‖₁ exactly, by the shear.
     - Lemma 6.5 evaluates ∬|D̃_λ|, and 7.5(ii) removes the rational slopes.
  6. "The proof of Theorem 7.9 carries out the argument of [NP] in this case (Lemmas 7.4–7.7)." The credit is correct.
- So the formula is now credited at both places I named, and no novelty is claimed for the separated formula. The novelty claims
  that remain are unchanged and correct:
  - Theorem 7.3;
  - the remainder O(log^{3/2}λ);
  - the evaluation of ‖β_Γ‖₁ that gives Theorem 1.6.

### 2. Audit 1's items as applied

- **Audit 1 R1 (citation ranges, line 723).** This is the same line as my R2, and it is correct (see above).
- **Audit 1 R2 (Corollary 7.8 wording, line 791).** Audit 1 asked that the comment say:
  - that Corollary 7.8 makes precise the separation asserted in `kkr.tex` 1256–1257;
  - that NP's formula in addition splits the boundary terms by slope.

  Sentences 1 and 3 of the new paragraph say both. One paragraph thus meets audit 1's R2 and my R3 without contradiction.
- **Audit 1 R3 (the conditional remark after Question 9.3, line 905).** Correct and explicitly conditional:
  - *What NP assert.* The paragraph reports that Part II of NP's Proposition 2 asserts that the quantities I′_λ(α_j) satisfy
    items 1)–4) and a two-dimensional analogue of item 5). This is accurate: `kkr.tex` 1532 reads "satisfy (1)-(4) and
    two-dimentional analog of (5)".
  - *The evaluation of I′ without parallel sides.* With 𝓜_{α_Γ} = 4/π (line 911; the mean of |e(bt) − e(at)| = 2|sin π(b−a)t|
    is 4/π), I′_λ(α_Γ) = (π/4)‖Σ_{λa_Γ≤m≤λb_Γ} {α_Γ m + λν_Γ} e(m·)‖₁ = (π/4)‖β_Γ‖₁ + O_W(log λ). This is correct, by the same
    Dirichlet-kernel estimate as above.
  - *The conditional answer to Question 9.3.* "Granting item 4) for I′_λ", the answer is yes when exactly one side has an
    irrational slope α with μ(α) > 2 and the other irrational slopes have exponent 2. The argument is
    L_λ/log²λ = (2/π³)(s + s′ − 1) + (4/π)I′_λ(α)/log²λ + o(1). This is right:
    - the formula comes from Theorem 7.9 and its second assertion for slopes of exponent 2, as in Remark 7.10;
    - μ(α) > 2 gives the hypothesis of NP's item 4) (`kkr.tex` 662–664: |α − p/q| ≤ q^{−M} with some M > 2, infinitely often).
  - *The hedge.* "We state this only conditionally, since the proof in \cite[\S6]{NP} is an outline", followed by an accurate
    account of what an unconditional proof would need. Nothing in the paper uses the conditional conclusion.
- **Audit 1 O1 (line 70).** The [KL18] source (line 195) reads "it follows from the result of Skopina [Sk]". So "is stated in
  [KL18, §1] as a consequence of a result of Skopina" is accurate.
- **Audit 1 O2 (line 915).** The [KLi21] source (lines 337–338) has 2π∫_{−π}^{π}|Σ_{0≤k≤n₁}{n₂(1 − k/n₁)}e^{ikx}|dx. With
  x = 2πt this is 4π²‖f_{α,θ,N}‖₁, so the statement is correct.
  - "the factor 4π² comes from their normalization" agrees with line 93, which is in the cited §1.2: there, Lebesgue constants
    are multiplied by 4π².
- **Audit 1 O3 (Remark 5.2, line 476).** Correct; it replaces "is close to" and "at most" by a proved "equals":
  - a_{n+1} ≥ q_n^ε gives q_n < q_n^{1+ε} ≤ a_{n+1}q_n < q_{n+1}.
  - For large n we have q_n ≥ 2 and λ ≥ 8, so Theorem 1.3 applies with the same n at both points.
  - At λ = q_n^{1+ε} the main term is (2/π³)((1+ε)² − ε²)log²q_n = (2/π³)(1 − (ε/(1+ε))²)log²λ.
  - The error C log λ (log log λ + log(A_n + 2)) is o(log²λ) along the subsequence. This is because
    A_n = max{a_1, …, a_n} (line 96) does not involve a_{n+1}.
- **Audit 1 O4 (line 495).** The convention "the index Γ runs over the non-vertical sides" is consistent with the definition of
  β_Γ and with NP (`kkr.tex` 1211, 1508). It covers M_λ, Theorem 6.7, Proposition 6.8, Corollary 7.8 and Theorem 7.9. In
  Theorem 7.9 the count s in 2s/π³ still includes the vertical sides, through Lemma 6.5.
- **Audit 1 O5 (a numerical companion for Proposition 6.4).** Not applied. The reason holds: numerics are evidence only, and new
  material would be unaudited at the confirmation stage.

### 3. My optional suggestions as applied

- **O1 (line 644): applied**, in a better form than I suggested ("Lemma 7.5(i) and the proof of Corollary 7.8"). It also covers
  the bounded range of λ that R1 excludes from the lemma. Correct.
- **O2 (Lemma 7.2, P₊ and P₋): not applied.** The reason holds: the remark is correct, but it only improves an unused constant.
- **O3 (line 367): applied.** "…$\le\frac{27.1}cJ_1^3$, and the factor $2$ from the symmetry gives
  $\Sigma_2\le\frac{54.2}cJ_1^3\le\frac{55}cJ_1^3$." Correct, since 2 × 27.1 = 54.2.
- **O4 (title of the printed translation of [NP]): not applied.** The reason holds: the title is known only from secondary
  records, misspelt in one of them, and §1.4 already says the printed translation was not compared.
- **O5 (two line ranges for NP's §6 outline): applied.**
  - Line 141 now cites 1246–1279, the range already used at line 669. `kkr.tex` 1246 begins the extension to inhomogeneous
    sums, and 1269–1279 is the formula.
  - The decomposition keeps its own range, 1210–1245, at line 544.
  - All NP line citations in `main.tex` are now consistent with `kkr.tex`.
- **O6 (a numerical illustration of Theorem 1.6): not applied.** The reason holds, as for audit 1's O5. My experiment stays in
  Part 5 of this report.
- **Line 913** (new wording accompanying audit 1's R3) reads: "the contribution of each group of parallel sides is described by
  the quantities I′_λ(α_j) recalled after Question 9.3, but their asymptotics is not determined there." Accurate: NP's items
  1)–5) (`kkr.tex` 643–672) give bounds, a criterion for a positive lower limit, the nonexistence of the limit, and
  concentration, but no limit value.

### 4. No new unconditional claim

Each new mathematical assertion is one of the following:
- **A proved step:**
  - the doubling at line 367;
  - J ≥ 3 and log λ > 1 at line 745;
  - the two values in Remark 5.2 (line 476), from Theorem 1.3 as checked above.
- **A notational convention:** line 495.
- **A statement about the literature, checked against the source:** lines 70, 136, 141, 723, 913 and 915, and the parts of 791
  and 905 that report [NP].
- **An elementary identity that no proof uses:**
  - line 791: NP's second term is Σ_α ∬|Σ ε_Γ B_Γ| + O_W(log λ), and for a single side it is ‖β_Γ‖₁ + O_W(log λ);
  - line 905: I′_λ(α_Γ) = (π/4)‖β_Γ‖₁ + O_W(log λ).

The only answer to an open question in the new text (Question 9.3, line 905) is stated conditionally, in so many words. No
statement of a theorem, proposition, lemma or corollary changed, except that the hypothesis of Lemma 7.5 was strengthened. No new
novelty claim was made.

### 5. Build, metadata, writing rule

- **Fresh build.** I built in `/tmp/pa2poly/build_r1` from a copy of `main.tex` alone, with three runs of
  `pdflatex -interaction=nonstopmode -halt-on-error`.
  - All three runs exited with status 0.
  - In `main.log` the only match of warning|overfull|underfull|undefined|error is the package line of `infwarerr`. So there is no
    warning, no overfull or underfull box, and no undefined reference or citation.
  - There is no "??" in the PDF text.
- **The committed PDF is current.** pdftotext of the fresh build and of the committed `main.pdf` are byte-identical, and both have
  20 pages. I rendered and inspected page 17 (the paragraph after Corollary 7.8) and page 19 (the paragraph after Question 9.3);
  the layout is clean.
- **Metadata.** pdfinfo of both the committed and the fresh PDF gives:
  - Title "On two questions of Nazarov and Podkorytov on Lebesgue constants of polygons with irrational slopes";
  - Author exactly "Curated by Paata Ivanisvili";
  - Creator and Producer empty;
  - no XMP packet, and all fonts embedded.

  In the source, line 5 has `pdfcreator={},pdfproducer={}` and line 36 has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- **Writing rule.** I searched `main.tex`, the PDF text, `code/`, `REVISIONS.md` and `STATUS.md`, case-insensitively, for names
  of companies, labs, products and agents.
  - The only match is the required acknowledgment sentence at line 918 and its rendering in the PDF.
  - Line 918 is still the last line before `\begin{thebibliography}`.
  - `REVISIONS.md` and `STATUS.md` use the word "agents" only generically.

  This report names none of them.

### Verdict (round 1)

**PASS.**
- All required changes of both audits are applied correctly.
- The optional changes that were applied are correct and introduce no new error, and the declined ones have sound reasons.
- No new unconditional claim was added.
- The build, the committed PDF, the metadata and the writing rule all check out.

No required change remains. One optional wording nit, not required: at line 913, only the form of I′_λ without parallel sides is
displayed after Question 9.3, while the definition for a group of parallel sides is in `kkr.tex` 1521–1532. "recalled after
Question 9.3" could read "mentioned after Question 9.3 and defined in \cite[\S6, lines 1521--1532]{NP}".
