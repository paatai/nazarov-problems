# Paper audit 2 — paper/tsirelson-moderate (problem N077)

**Status: PASS WITH FIXES.** The mathematics is complete and correct, and Theorems 1, 2 and Corollary 3 are proved as stated,
including the uniform bound C|λ|^{1/8} in Theorem 1. There are no mathematical or scope fixes. Two citation fixes and three
presentation fixes are required; each one replaces a single sentence or phrase.

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Audited files: `main.tex`
(md5 95df8691764b3d7009eb172f78ea3391), `main.pdf` (md5 dc55966ac9000f17dbb60816587a8fa0), `STATUS.md`. Order of work: the
paper was read and re-derived first, as a referee, from the paper alone; numerics came next, and only then the comparison with
`targets/tsirelson-moderate/{AUDIT.md, constructor_A.md, audit_hostile.md, blind_reconstruction.md}`. No git write command was
run and the paper was not edited. Third-party sources were downloaded to /tmp only. Scripts are in `code_audit2/` (20 KB,
single-threaded).

## 1. Required fixes

### 1.1 Mathematical

None.

### 1.2 Scope

None.

### 1.3 Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | §1.1, `main.tex` l. 80 | In arXiv:1003.4237v1 the quoted passage starts on the last line of page 8 ("Here is a recent result of Tsirelson [52]:"); Theorem 1.4 and the question are on page 9. | Replace `We quote the passage from page~9 of the arXiv version of \cite{NS10};` by `We quote the passage from pages~8--9 of the arXiv version of \cite{NS10};` |
| C2 | §1.3, l. 153 | The paper says Beffara and Gayet used Gaussian interpolation. They did not: their quasi-independence theorem (arXiv:1605.08605v2, §4, theorem labelled `Bakounine`; "Theorem 4.3 of [BG]" in Rivera–Vanneuville's account) compares the sign vectors by spectral truncation, Pinsker's inequality and Gershgorin's theorem, giving d_TV ≤ C(m+n)^{8/5}η^{1/5}. Their source contains no interpolation, Slepian, Kahane or Piterbarg. Rivera and Vanneuville do interpolate, X_t = √t X + √(1−t) Y with block-independent Y (their Proposition `p.general_formula`, "an interpolation argument", close to Piterbarg's formula), and they describe their quasi-independence approach as new compared with [BG]. | Replace `It has been used to compare nodal sets of Gaussian fields with nodal sets of fields with independent parts, for example by Beffara and Gayet \cite{BG17} and by Rivera and Vanneuville \cite{RV19}.` by `It has been used by Rivera and Vanneuville \cite{RV19} to compare nodal sets of Gaussian fields with nodal sets of fields with independent parts; the earlier quasi-independence estimate of Beffara and Gayet \cite{BG17}, for the signs of a Gaussian field at finitely many points, was obtained by a total-variation bound instead.` |

### 1.4 Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §1.2, l. 122 | The sentence calls all three constants "very large". In the worked example λ₀ = 5.6·10⁻⁵ is small and r₁ = 38 is moderate; only C ≈ 3.9·10⁶ is very large. | Replace `The constants $\lambda_0$, $r_1$ and $C$ are explicit (Section~\ref{sec:proof1}), but very large (Remark~\ref{rem:constants}).` by `The constants $\lambda_0$, $r_1$ and $C$ are explicit (Section~\ref{sec:proof1}); $C$ is very large and $\lambda_0$ is small (Remark~\ref{rem:constants}).` |
| P2 | Remark 8.1, l. 680, first sentence | Same problem as P1. | Replace `All constants in the proof are explicit, and they are very large.` by `All constants in the proof are explicit; the constant $C$ is very large and $\lambda_0$ is small.` |
| P3 | Remark 8.1, l. 680 | "Only for \|λ\| ≤ 5.6·10⁻²⁵" is inaccurate. η_I is increasing, η_I(5.6·10⁻²⁵) = 0.0277, and max(η_I, η_II) ≤ 0.03 holds up to λ ≈ 7.0·10⁻²⁵ (first violation at 7.04·10⁻²⁵). The value 5.6·10⁻²⁵ comes from the coarse grid 10^{−k/8} in `code/constants_budget.py` ("(grid)" in its output). The sufficient statement is true; the word "only" is not. | Delete "only" before "for" and append ", but not for \|λ\| ≥ 7.1·10⁻²⁵" before the final full stop. The exact old and new LaTeX is in the block below. |

P3, exact text. Old:

```latex
So for this $h$ the written proof certifies a relative error of at most $3\%$ in Theorem~\ref{thm:main} only for $|\lambda|\le5.6\cdot10^{-25}$ (and all $r\ge38$).
```

New:

```latex
So for this $h$ the written proof certifies a relative error of at most $3\%$ in Theorem~\ref{thm:main} for $|\lambda|\le5.6\cdot10^{-25}$ (and all $r\ge38$), but not for $|\lambda|\ge7.1\cdot10^{-25}$.
```

After these fixes, update `STATUS.md` item 7 (the 3% range) and item 11 (the tool credits) to match.

### 1.5 Optional (recommended, not required)

| # | Location | Remark | Suggested text |
|---|---|---|---|
| O1 | Abstract, l. 56 | Same issue as P1, in shorthand. | `All constants are effective, but they are very large.` → `All constants are effective, but the constant in the error bound is very large.` |
| O2 | §1.3, l. 151 | "At the scale t ≍ r the Gaussian asymptotics hold for t = o(r)" reads as self-contradictory. | `Together with \cite{Iva26}: at the scale $t\asymp r$ the Gaussian asymptotics hold for $t=o(r)$, persist` → `Together with \cite{Iva26}: the Gaussian asymptotics hold for $t=o(r)$, persist` |
| O3 | §1.3, l. 151 | [Iva26, Remark 3.8] holds for r ≥ r₂. | `for $1\le t\le r$ \cite[Remark~3.8]{Iva26}` → `for $1\le t\le r$ and large $r$ \cite[Remark~3.8]{Iva26}` |
| O4 | §5.4, l. 589 | The rate of η_II/λ^{1/8} is not among "the rates listed after (5.5)"; it is immediate from the formula for η_II. | `by the rates listed after \eqref{eq:regime1}` → `by the rates listed after \eqref{eq:regime1} and the formula for $\eta_{II}$` |
| O5 | Remark 8.1, l. 680 | V_r^{1/2} is a seminorm in h, not a linear function; positive homogeneity is all that is used. | `Since $X_r$ and $V_r^{1/2}$ are linear in $h$,` → `Since $X_r$ is linear in $h$ and $V_r^{1/2}$ is positively homogeneous of degree one in $h$,` |
| O6 | Remark 8.3, l. 688 | The regularization also costs the term C₁G²(6σ_Xλ + 8λ²) of η₆. | `and the shift of the means in (E4).` → `the shift of the means in (E4), and the last term of $\eta_6$ in (E5).` |

## 2. Referee verification (from the paper alone)

Every displayed inequality was re-derived by hand. Only points with content are listed here.

- **§2.** The Green identity X_r = ∫ g_r(u + γ/2) dm and E X_r = 0 are cited from [Iva26, Lemma 2.2]. The covariance
  k(y) = ¼Li₂(e^{−|y|²}) comes from [NS11, Lemma 2.2] with ρ = |K| = e^{−|y|²/2}. The bound k ≤ (π²/24)e^{−|y|²} holds because
  Li₂(x)/x is increasing, and ∫k = πζ(3)/4. The substitution in Lemma 2.2(c) is correct, and s_h > 0. Lemma 2.3 (Gershgorin) and
  Lemma 2.4 (density ratio (ν₊/ν₋)^N, log((1+x)/(1−x)) ≤ 3x for x ≤ 0.045) are correct. In Lemma 2.7 the derivative formula
  follows from Gaussian integration by parts with the stated polynomial bounds; it is [Ta11, Lemma 1.3.1].
- **§3.** Lemma 3.1(a)–(c) were checked line by line: the constants are 1.913 ≤ 2, 4.867 ≤ 5 and 2.0634 ≤ 2.07, and
  e^{−a} ≤ 1 − 0.875a for a ≤ ¼. Parts (d) and (e) hold. In Lemma 3.2 (Jensen over a cell), S(y) is finite off a countable set,
  and joint measurability and Tonelli apply. Lemma 3.3(a): β_j ∈ [−½, ½], and E|ζ|^β = Γ(1 + β/2) gives φ(β/2) + (β/2)log ν₊.
  Lemma 3.3(b) uses convexity of the cgf (log E e^{bρ} ≤ 2b log E e^{ρ/2}), a = ε²/ν₊ ≤ ε², and the monotonicity of a log(1/a).
  Lemma 3.4(b) uses Kolmogorov–Rozanov with Var ρ ≤ 5ε², which gives (5π/2)M²m(A)ε². In Lemma 3.5, |Λ‴| ≤ 8E_μ|Y|³,
  E e^{μY} ≥ c^{−1/4}, and 8(4/e)³/6 = 4.25 ≤ 4.3.
- **§4, Proposition 4.1** (constant 1/16, no smallness). The integrability and uniform-integrability steps are correct. The
  2×2 cross block of a circular pair is B_pq = ½(Re K, −Im K; Im K, Re K), which is |K|/2 times a rotation; I re-derived all four
  entries. The real gradient bound is |∇ψ_ε| ≤ 1/(2ε). The constant is ½ (interpolation) · |K|/2 · 1/(4ε²) = |K|/(16ε²) per
  ordered pair, and nothing else enters. Lemma 4.2: in (a), |z − z′| ≥ d(z) + w/2, the layer density is 4(L − 2x) ≤ 4L, and the
  Mills bound applies; (b) holds; in (c) the frame consists of four L × w/2 rectangles, and ℓ ≤ L is used.
- **§5, Theorem 1.** The counting bounds (5.2) hold: N_ℓ(A_C) ≤ 16C₁r²/(Lℓ) because w + 2ℓ = 4ℓ. Both Hölder inequalities hold,
  including the lower one with p/q = δ. Each η_i of (E1)–(E5) was recomputed from the lemma it uses, and the stated hypotheses
  hold: (V1) for (E1), (V2) and (V4) for (E3), (V3) for |μ| ≤ a/4. Assembly: each of the upper and lower bounds carries
  λ²r²(η₁ + … + η₆) once, and dividing by λ²V_r/2 ≥ λ²s_h²r²/4 gives exactly the factor **4/s_h²**, together with p − 1 = δ and
  1 − 1/p ≤ δ. The O-rates after (5.5) are correct, and they give η_I/λ^{1/8} → 1. Regime II: c₅, ℓ′, a′ = 1/(2rℓ′) and the
  138 = ⌈4.3·8·4⌉ in (5.6) are correct. The reduction to λ > 0 via −h holds because all constants are invariant under h ↦ −h.
- **Uniformity of Theorem 1 (STATUS BEYOND 1).** This is proved. In Regime I (r ≥ max(r₀, λ^{−1/2})), r enters only through
  n_ℬ ≤ C₁r²/L², the bounds (5.2) and Var X_U ≤ G²σ_X²πR₀²r², and each is r² times a function of λ and h. All error terms are
  therefore λ²r²η_i(λ), and the relative error η_I(λ) does not depend on r. In Regime II (r₀′ ≤ r < λ^{−1/2}) the bound
  138c₅^{5/4}λrℓ′³/s_h² is converted by λr < λ^{1/2} and ℓ′³ = (6 log r)^{3/2} < (3 log(1/λ))^{3/2}, which needs r > 1, into
  η_II(λ) = O(λ^{1/2}log^{3/2}(1/λ)). Both η_I/λ^{1/8} and η_II/λ^{1/8} are continuous on (0, λ₀] with finite limits at 0, so
  C < ∞ depends only on h. No r⁻¹log^{3/2}r term is needed.
- **§6.** In Lemma 6.1 both Chebyshev bounds under Q_n and the two exponent identities are exact; the worst-case coefficients
  are −0.4332τ² ≤ −0.4τ² and −1.4243τ² ≤ −1.4τ². The lower bound comes out as −x²[½ + 3τ + 2.5τ² + η(1+τ)²/2], which is at least
  −(½ + 3τ + 3τ²)x². Finiteness of Λ°_n for large n follows from the limsup hypothesis. In Theorem 2 the bounded-t case is
  handled by Curtiss, Pólya and Φ̄(T) ∈ (0, ½], and the t_n → ∞ case by λ_n = θt_n/(s_hr_n) → 0 and Lemma 6.1 with η = 0. Both
  tails are covered by h ↦ −h. The uniform version (BEYOND 5) is a correct contradiction argument; the function t(r) built there
  satisfies t/r → 0.
- **§7.** In Proposition 7.1, θ ∈ [κ, (1+2τ)κ] gives λ = θ/s_h ≤ λ₀ and Cλ^{1/8} ≤ τ²/16 = η, so (6.1) holds. For the rates,
  τ = 4C^{1/2}(2κ/s_h)^{1/16} gives (τ²/(16C))⁸ = 2κ/s_h and κ₀(τ) = 2κ/(1+2τ) ≥ κ, hence ½ − (C/2)(2/s_h)^{1/8}κ^{1/8} from below
  and ½ + O(κ^{1/16}) from above. Corollary 3 follows, and the conversion 1/(2σ²) = 8π/ζ(3) is correct.
- **§8.** In Remark 8.1 the scaling λ′ = Gλ gives λ₀(h) = λ₀(h/G)/G, C(h) = G^{1/8}C(h/G) and r₁(h) = r₁(h/G). For the example h:
  Δh = (1 − u)(3u − 1) with u = |z|², G = 1, ‖Δh‖² = 2π/15, s_h² = π²ζ(3)/30 = 0.3955, C₁ = 18.46, c₄ = 7.505, c₅ = 146.8. In
  Remark 8.2, with δ = λ^α, η₁ = O(λ^{1/2−α}log^{3/2}), (V1) holds for small λ, and nothing else changes. The error is
  O(λ^α + λ^{1/2−α}log^{3/2} + λ^{1/4}log^{1/4}), which is o(1) for 0 < α < ½ and O(λ^{1/4}log^{3/2}(1/λ)) for α = ¼.

## 3. STATUS.md BEYOND items

| Item | Content | Verdict |
|---|---|---|
| 1 | Theorem 1 with C\|λ\|^{1/8}, uniform in r ≥ r₁ = r₀′ | Fully proved (§2 above). |
| 2 | Proposition 4.1, constant 1/16, no smallness; η₃; the constructor's (V2) not needed | Fully proved. Also checked by Monte Carlo (worst ratio 0.476). |
| 3 | Factor 4/s_h² in (5.5) | Fully proved. The constructor's 8/s_h² is merely looser. |
| 4 | Lemma 6.1; Proposition 7.1 and its rates | Fully proved. The constants were confirmed in rational arithmetic. |
| 5 | Uniform version of Theorem 2 | Fully proved. |
| 6 | Remark 8.1, scale reduction | Fully proved (see O5 for wording). |
| 7 | Remark 8.1, numbers | Reproduced independently. C = 3.84·10⁶ here versus 3.86·10⁶ from `code/`, which differ only through rounding of inputs. The "only" in the 3% statement is wrong (P3). |
| 8 | Remark 8.2, δ = λ^α, rate for α = ¼ | Fully proved. |
| 9 | Appendix A | The three scripts reproduce `code/*.out` exactly. Evidence only. |
| 10 | Lemma 3.1(e); Lemma 2.2(b) for two functions | Fully proved. |
| 11 | §1.3 novelty and tool credits | Novelty is fine; the search found nothing earlier. The credit of interpolation to [BG17] is wrong and must be reverted (C2). |

## 4. Scope

The scope statements in the paper and in STATUS.md are correct and consistent with `AUDIT.md` (coordinator: VERIFIED).

- N077 is SOLVED. Theorem 2 replaces t log²r/r → 0 by t/r → 0 in Theorem 1.4 of [NS10], for both tails. Bounded t is covered
  by the CLT, and the new range is r/log²r ≲ t ≪ r.
- The constants are effective and astronomically large. The written proof is informative only for |λ| ≲ 7·10⁻²⁵ in the
  example, and the paper says so (Remark 8.1, after P3).
- Companion problems: Problem 7.2 ("Small κ") is answered by Corollary 3, Problem 7.4 ("The intermediate range") by Theorem 2,
  and Problems 7.1 and 7.3 remain open, as stated.
- Remark 8.3 states which properties of F are used, and §9 lists the open questions. No claim goes beyond the GEF.

## 5. Comparison with the verified scope (done last)

- `AUDIT.md` verified T1 with the error C_h(λ^{1/8} + r⁻¹log^{3/2}r) (constructor) and |λ|^{1/16}log^{3/2}(e/|λ|) uniformly
  (blind reconstruction). The paper's uniform C|λ|^{1/8} is stronger than both. It combines the constructor's r-free λ^{1/8}
  bound in Regime I with an r-free bound in Regime II (the conversion in §2 above), and it is proved.
- `constructor_A.md` §4.2–4.3 has η_II(r) = 138c₅^{5/4}(6 log r)^{3/2}/(s_h²r) and the factor 8/s_h². The paper keeps the
  r-form as a side bound in (5.6) and tightens 8 to 4 correctly.
- `blind_reconstruction.md` T4′ has the same constant 1/16, from the Wirtinger bound |∂ψ_ε| ≤ 1/(4ε), which is the same as the
  real bound 1/(2ε) with the operator norm |K|/2, and needs no smallness. This agrees with Proposition 4.1. Its Monte Carlo worst
  ratio was 0.240; mine is 0.476 in a different two-point case. Neither is close to 1.
- `audit_hostile.md` §5 says "Piterbarg's formula as used by Beffara–Gayet (2017)". This is the source of the inaccuracy fixed by
  C2; see the log.

## 6. Log of checks

- Read `targets/ROLES.md`, all of `main.tex` (as a referee, from the paper alone) and `STATUS.md`. §§2–7 were re-derived a second
  time at the end.
- **Hygiene.** The md5 sums of `main.tex` and `main.pdf` match STATUS. pdfinfo gives Author "Curated by Paata Ivanisvili", empty
  Creator and Producer, and 15 pages. The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with
  `pdfauthor={Curated by Paata Ivanisvili}`. The acknowledgment (l. 738) is a single sentence, byte-identical to the one
  prescribed in the task; it is not reproduced here because of the writing rule. A grep for company and AI-lab names over the
  tex, STATUS, code and PDF text finds only that sentence. Clean build in `/tmp/pa2_tsm/build` (3 passes of pdflatex): exit 0;
  the only "warning" in the log is the `infwarerr` package banner; no undefined references, no overfull or underfull boxes; the
  `pdftotext` output of the rebuilt PDF is identical to that of the committed PDF. All 19 bibitems are cited, and no citation is
  missing.
- **ICM quote** against `data/src/P067/ICM2010-final.tex` lines 544–567. It is verbatim apart from macros: `\mathbb P`→`\Prob`,
  `\cite{Tsirel}`→`\cite{Ts08}`, `\eqref{eq:var1}`→`\eqref{eq:variance}`. Theorem 1.4 is the 4th theorem of §1 (theorem counter
  within sections), the subsection is §1.4.4, eq. (1.1) = `eq:var1` (no shared-counter environment before it), and [Tsirel] =
  arXiv:0801.1050v1. In the arXiv v1 PDF (downloaded to /tmp), "Here is a recent result of Tsirelson [52]:" is the last line of
  **page 8**, while Theorem 1.4 and the question are on page 9 (fix C1). The survey (l. 355–358) also confirms that [ST, Part I]
  proved asymptotic normality for h ∈ C²₀, as the paper cites [ST04].
- **Companion** `paper/gef-deviations/main.tex`, compiled in /tmp to get the numbers. Lemma 2.1 (lem:gef), 2.2 (lem:identity),
  2.4 (lem:phi), 3.1 (lem:jensen), 3.2 (lem:density), 3.4(a) (lem:gram), 4.3(c) (lem:onepoint, Kolmogorov–Rozanov including the
  circular case), Theorem 1.1(a)–(c), Corollary 1.4 (K > 8σ‖Δh‖/A₊), Remark 3.8 (the bound −c′t²/log(er/t) for r ≥ r₂,
  1 ≤ t ≤ r), and Problems 7.1 (rate function), 7.2 (Small κ), 7.3 (Macroscopic and larger deviations) and 7.4 (The
  intermediate range) are all as cited. The companion's title is as in [Iva26].
- **[NS11] Lemma 2.2** = `lemma_covar` in `data/src/P064/main.tex` (title "Fluctuations in random complex zeroes: Asymptotic
  normality revisited"; theorem counter within sections; Lemma 2.1 = `lem_expansion` is the only result before it in §2). It
  states E(log|ζ₁| − c₀)(log|ζ₂| − c₀) = ¼Σρ^{2α}/α² with c₀ = −γ/2, as cited.
- **Tsirelson sources** (arXiv e-prints, downloaded to /tmp). [Ts19] §1: (1.5) is the linear response formula for
  n(r,h) − E n(r,h) under λ log²r → 0, with limit (σ²/2)‖Δh‖². A footnote says "There, however, n(r,h) is written, mistakenly,
  instead of n(r,h) − E n(r,h)", about [NS-ICM, Th. 1.4]. Splittability of log|F| − ½|z|² + ½γ is Theorem 5.25 (§5.4), with
  sufficient conditions in §4 ("Dimension two: basics") and §5 ("Dimension two: more"). The paper applies [IV, Theorem 1.5 and
  Corollary 1.6], where IV = arXiv:1810.05673. The 2008 reference was "published in [2008, Introduction] without the value of σ,
  and with rather sketchy proofs", so "announced" is fair. [Ts18] §1: Theorem 1.5 (linear response for splittable stationary
  fields on ℝ^d under λ log^d r → 0) and Corollary 1.6 (moderate deviations under (c log^d r)²/r^d → 0); the numbers 1.5 and 1.6
  are confirmed (shared counter after Definitions 1.1–1.4). [Ts16] `sect1.tex` l. 104–107: "The condition (c log r)²/r → 0 leaves
  a small gap between Corollary 3 and large deviations (c²/r = const)". All as cited.
- **[BG17]/[RV19] content (fix C2).** Sources of arXiv:1605.08605v2 and arXiv:1711.05009v3 were downloaded to /tmp. BG: the
  "Quantitative independence" paragraph, Proposition `inde` and Theorem `Bakounine` (§4 "Discretized percolation"). The proof
  splits the eigen-decomposition at a threshold λ, controls small components by Markov's inequality, then bounds
  d_TV(N(0,Σ_Z), N(0,I)) by Pinsker's inequality and log det Σ_Z by Gershgorin. A grep finds no "interpol", "Slepian", "Kahane"
  or "Piterbarg" anywhere in the source or its bibliography. RV: the abstract speaks of "a new approach towards
  quasi-independence for crossing events". Their introduction lists BG's ingredient ii) as "a quasi-independence result for
  finite dimensional Gaussian fields (see Theorem 4.3 of [bg_16])". Proposition `p.general_formula` has X_t = √t X + √(1−t) Y
  with block-independent Y, described as "an interpolation argument", and the acknowledgments say Piterbarg's work was pointed
  out after the manuscript was written. The paper's sentence is therefore right for [RV19] and wrong for [BG17].
- **[Ta11, Lemma 1.3.1]** (author's online copy of Volume I, §1.3 "Gaussian Interpolation and the Smart Path method"): for
  u(t) = √t u + √(1−t) v with u, v independent, φ′(t) = ½Σ(E u_iu_j − E v_iv_j) E ∂²F/∂x_i∂x_j(u(t)), for F smooth with
  derivatives of moderate growth. This is Lemma 2.7 of the paper. The paper states Lemma 2.7 for C² functions with polynomial
  bounds and proves it; its application (Proposition 4.1) uses a C^∞ function with polynomially bounded derivatives, which
  Talagrand's hypotheses also cover. **[DZ98, Theorem 2.3.6]** is the Gärtner–Ellis theorem. Its ε-family formulation covers the
  speed t_n² used in the remark after the proof of Theorem 2.
- **arXiv API.** Titles, authors and dates of 1605.08605, 1711.05009, math/0210090 (Israel J. Math. 144 (2004) 125–149),
  1003.4237 (Proc. ICM 2010 Vol. III, 1450–1484, Hindustan Book Agency), 1003.4251 (IMRN 2011 no. 24, 5720–5759), 0801.1050,
  1612.08396, 1706.00991, 1711.05247, 1810.05673 and 1909.03238 all agree with the bibliography.
- **Crossref.** [BG17] Publ. Math. IHÉS 126 (2017) 131–176, doi 10.1007/s10240-017-0093-0; [RV19] AIHP Probab. Stat. 55 (2019)
  no. 3, 1679–1711, doi 10.1214/18-AIHP931; [Ka86] Israel J. Math. 55 (1986) no. 1, 109–110, doi 10.1007/BF02772698; [Cu42] Ann.
  Math. Statist. 13 (1942) no. 4, 430–433, doi 10.1214/aoms/1177731541; [KR60] Theory Probab. Appl. 5 (1960) no. 2, 204–208, doi
  10.1137/1105018; [FH99] J. Phys. A 32 (1999) no. 16, 2961–2981, doi 10.1088/0305-4470/32/16/006; [NS11] doi
  10.1093/imrn/rnr007; [ST04] doi 10.1007/BF02984409. All agree with the bibliography; the published [ST04] title punctuation
  "Random complex zeroes, I. Asymptotic normality" differs only by a comma. The bibliography gives no DOIs; this is consistent
  with the companion's amsart style and is not required.
- **Novelty.** A web search for moderate deviations of GEF linear statistics in the full range t = o(r) found nothing beyond
  [Ts08], [Ts19] and [NS10].
- **Numerics (evidence only).** The three scripts of `code/`, re-run single-threaded from a /tmp copy, reproduce `code/*.out`
  exactly. Run times are 2.9 s, 50.7 s and 48.7 s (the paper says about 3, 50 and 50 s). Table 1 = `gef_sim.out`. The
  independent scripts in `code_audit2/` were coded from the paper's formulas, not from `code/`:
  - `recheck_constants.py` (4 s).
    - Lemma 3.1(a)–(c): worst ratios 0.962, 0.658 and 0.905 on a slightly wider grid. The paper's 0.959, 0.658 and 0.914 are
      grid-dependent; in (a) the ratio tends to 1 as ε → 0, which the analytic proof covers. The intermediate step of 3.1(c)
      holds (ratio 0.996), and E₁(1) = 0.21938.
    - Lemma 2.3: ε₃ = 0.044930 and max ε_ℓe^{ℓ²/2} = 4.0444 on [3, 10], by a direct 2D lattice sum.
    - Lemma 2.5 (φ ≤ ζ(2)x² on |x| ≤ ½): max ratio 0.690. Lemma 3.5: 8(4/e)³ = 25.491.
    - Lemma 6.1: the three algebraic identities hold exactly in rational arithmetic, and the worst coefficients on the parameter
      region are −0.433, −1.424 and 2.536 (claimed ≤ −0.4, ≤ −1.4 and ≤ 3).
    - Lemma 4.2(a): exact double sums over 5×5 block arrays are 0.05–0.07 of the bound.
    - V_r/r² for h = (1−|z|²)³₊/12, by an independent Fourier–Bessel formula: 0.1388, 0.2005, 0.2324, 0.3190, 0.3613, 0.3726
      and 0.3926 at r = 2, 2.6, 3, 5, 8, 10 and 30, matching the paper.
    - Budget of Remark 8.1: (V1)–(V4) hold on a fine grid for all λ ≤ 6.5·10⁻⁵, so λ₀ = 5.6·10⁻⁵ is valid and slightly
      conservative. η_I(10⁻²⁰) = 0.876, η_I(10⁻²⁵) = 0.0154 and η_II(10⁻²⁵) = 1.28·10⁻⁴. C = 3.84·10⁶ with λ₀ = 5.6·10⁻⁵;
      `code/` gives 3.86·10⁶, and the paper says ≈ 3.9·10⁶. The Regime II conditions hold for r ≥ 37.3, so r₀′ = 38 is valid.
      η_I is increasing, η_I/λ^{1/8} → 1 and η_II/λ^{1/8} → 0.
    - 3% threshold: **7.0·10⁻²⁵**, with η_I(5.6·10⁻²⁵) = 0.0277 and the first violation at 7.04·10⁻²⁵ (fix P3).
  - `decoupling_mc.py` (2 s, 2·10⁶ samples per case): discretized Proposition 4.1 for two blocks of 2 or 3 points with complex
    K (so the phases matter), positive, negative and mixed exponents, and ε ∈ {0.1, 0.3, 0.5, 1}. The ratios |D|/bound are 0.203,
    0.087, 0.335, 0.062 and 0.002. The paper's worst two-point case gives D = 0.943 ± 0.002 (exact value 0.942), a ratio of
    0.476. No violation.

## Re-review of revision 1

**Verdict: PASS.** All five of my required fixes (C1, C2, P1, P2, P3) are applied correctly. The other change, the abstract's
last sentence, introduces no error. Nothing else in the paper changed, the build is clean, and the md5 values in STATUS.md
match. No required fix remains.

Files checked: `main.tex` (md5 94f51e1b4918b052832beadaa7f03975), `main.pdf` (md5 c94f4001f50685b806638e0fef3f5413),
`REVISIONS.md` and `STATUS.md`, as of commit 0ed77ee. `AUDIT_paper_1.md` was not read. The paper was not edited and no git write
command was run.

- **Nothing else changed.** The revised `main.tex` was compared with my /tmp copy of the audited original (md5
  95df8691764b3d7009eb172f78ea3391). Only lines 56, 80, 122, 153 and 680 differ. Applying the six intended replacements below to
  the original gives a file that is byte-for-byte identical to revision 1. In the paper directory the revision commit touched
  only `main.tex`, `main.pdf`, `STATUS.md` and the new `REVISIONS.md`. `code/` is unchanged, and nothing in the directory
  changed after that commit.
- **C1 (§1.1, l. 80).** The text now reads "We quote the passage from pages~8--9 of the arXiv version of \cite{NS10}". Correct.
- **C2 (§1.3, l. 153).** My replacement sentence was applied verbatim. [RV19] is credited with the interpolation, and [BG17]
  with a quasi-independence estimate for the signs of a Gaussian field at finitely many points, obtained by a total-variation
  bound. Correct.
- **P1 (§1.2, l. 122) and P2 (Remark 8.1, first sentence).** Both read "$C$ is very large and $\lambda_0$ is small", verbatim as
  proposed. Correct.
- **P3 (Remark 8.1).** The new text is "certifies a relative error of at most $3\%$ … for $|\lambda|\le7\cdot10^{-25}$ (and all
  $r\ge38$), but not for $|\lambda|\ge7.1\cdot10^{-25}$". This uses 7·10⁻²⁵ where I proposed 5.6·10⁻²⁵, so I re-checked it with
  the paper's own functions `etas` and `eta_II_lam` from `code/constants_budget.py`.
  - At the endpoints: η_I(7·10⁻²⁵) = 0.029949 and η_II(7·10⁻²⁵) = 3.2·10⁻⁴, while η_I(7.1·10⁻²⁵) = 0.030096.
  - The bound crosses 0.03 at 7.035·10⁻²⁵; my independent script put the first violation at 7.04·10⁻²⁵.
  - η_I is strictly increasing on a 2·10⁵-point geometric grid of [10⁻¹²⁰, 5.6·10⁻⁵]. The maximum of max(η_I, η_II) on
    (0, 7·10⁻²⁵] is 0.029949, and its minimum on [7.1·10⁻²⁵, λ₀] is 0.030096.

  Both halves of the sentence are therefore correct, with a margin of 0.17% at 7·10⁻²⁵. Correct.
- **Abstract, last sentence (l. 56).** "All constants are effective, but the error bound is informative only for $\lambda$
  astronomically close to $0$." Here λ and the error bound C|λ|^{1/8}(λ²/2)Var X_r are defined earlier in the abstract.
  - With C ≈ 3.9·10⁶, the displayed relative error C|λ|^{1/8} is below 1 only for |λ| < C⁻⁸ ≈ 2·10⁻⁵³.
  - The explicit bound max(η_I, η_II) of §5 is below 1 only for λ < 1.44·10⁻²⁰ (computed with the paper's functions).

  The sentence is accurate under either reading and agrees with Remark 8.1. It also supersedes my optional O1. No error.
- **Build.** I rebuilt in a fresh copy, `/tmp/pa2_tsm/rev1/build`, with three pdflatex passes: exit 0 each time. The log has no
  warnings (the only match for "warning" is the `infwarerr` package banner), no undefined references or citations, no overfull
  or underfull boxes, and no rerun request. The `pdftotext` output of the rebuild is identical to that of the committed
  `main.pdf`. pdfinfo gives Author "Curated by Paata Ivanisvili", empty Creator and Producer, and 15 pages.
- **md5 values.** `main.tex` is 94f51e1b4918b052832beadaa7f03975 and `main.pdf` is c94f4001f50685b806638e0fef3f5413. Both equal
  the values in `STATUS.md` (l. 24) and in `REVISIONS.md`.
- **STATUS.md content.** The revised entries (the 3% range in l. 19–20 and item 7, the [BG17] credit in l. 50, the audit record)
  agree with the revised paper. One optional update, not required: l. 153 still lists [BG17] and [RV19] under "content not
  inspected", although audit 2 inspected both (fix C2).
- **Hygiene.** The author line, the PDF Author field and the acknowledgment are unchanged; line 738 is not among the changed lines.
- **Optional items.** O2–O6 were not applied. They remain optional and are not required.
