# Paper audit 2 — version 2 (N078: large and huge deviations of smooth linear statistics of GEF zeros)

**Verdict: PASS. Required fixes: 0.** (Two optional, non-blocking suggestions are listed in Section G.)

- **Target.** Version 2 of `paper/gef-deviations/`: `main.tex` md5 `651452d602bd0da754ebadf5fa41aa6a`, `main.pdf`
  md5 `265c3497a206b8c226c717a07fed5b65`, **25 pages**, 1153 lines. Both md5s were checked at the start of this audit and again at
  the end; both match the values recorded for version 2 in `STATUS.md`. The paper's `main.tex` and `main.pdf` are unmodified in the
  working tree.
- **Baseline.** Version 1 (FINAL) is commit `054bf3bf` (`main.tex` md5 `fb3c4b63b1cc60b17208c67b5341ffef`, `main.pdf`
  md5 `79c8dc8e4750c812f54e2cbb04007abe`, 17 pages).
- **Independence.** This audit is **independent of paper audit 1 (v2)**, whose report file was **not read** and with which no
  coordination took place. The re-derivation of Section 6 below was done from the statements in `main.tex`, not from the construction
  notes, `STATUS.md`, or `code/`.
- **Scope.** The audit rests on an independent re-derivation of all of Section 6 (Theorem 6.1, Corollaries 6.2 and 6.3, Theorem 6.4,
  Remarks 6.5 and 6.6, Lemma 6.7, Proposition 6.8, equations (6.1)–(6.6), Lemma 6.9, Corollary 6.10) together with a fresh build,
  a literature check against the arXiv sources, a version-1/version-2 diff, a name/e-mail scan, and an item-by-item review of the
  `STATUS.md` "Version 2" entry.
- **Answer to N078.** The paper leaves N078 **PARTIAL**, as stated, and strengthens it: for every real continuous compactly supported
  `h` the regime `t ≫ r³` (i.e. `λ ≫ r²`) is settled at the level of logarithmic asymptotics, uniformly in `r ≥ 1`. This is correct.

**Status: COMPLETE** (was IN PROGRESS).

Reproducibility of this audit: the independent numerical checks are in `paper/gef-deviations/code_audit2_v2/check_audit2_v2.py`
(output `check_audit2_v2.txt`); they were run single-threaded at `nice -n 10`. Builds were done in `/tmp`; no file outside
`AUDIT_paper_2_v2.md` and `code_audit2_v2/` was created or modified, and no git operation was performed.

---

## A. Build, metadata, author line, acknowledgment, code

**Build.** A fresh copy of `main.tex` was compiled in a clean `/tmp` directory with four
`pdflatex -interaction=nonstopmode -halt-on-error` passes at `nice -n 10`. The log is clean:

- no warnings, no `LaTeX Warning`, no undefined references, no undefined citations;
- no overfull or underfull boxes;
- no "Rerun to get cross-references right" after the fourth pass;
- output is **25 pages**.

**PDF reproducibility.** The freshly built PDF is identical to the committed `main.pdf` after normalising the three
non-deterministic fields `/CreationDate`, `/ModDate` and `/ID`; apart from those, the byte streams agree. So the committed PDF is the
compiled output of the committed source.

**Metadata.** `pdfinfo` reports Title *Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire
function*, **Author `Curated by Paata Ivanisvili`**, and **empty Creator and Producer**. The source sets the same author in both the
`\author{\NoCaseChange{Curated by Paata Ivanisvili}}` command (line 51) and the `\hypersetup{...,pdfauthor={Curated by Paata
Ivanisvili},pdfcreator={},pdfproducer={}}` line (line 5).

**Acknowledgment.** The acknowledgment is a single sentence on line 1090 that mentions only software agents. It is the **last content
line before `\begin{thebibliography}`** (now after Appendix A) and is **identical to version 1**. The name scan (Section E) confirms
that this is the only place — in the source and in the PDF text — where a software-agent name occurs.

**Code.** All three scripts were copied to `/tmp` and rerun single-threaded at `nice -n 10`:

- `code/check_huge.py` (md5 `45dd924bd6c6c04986c46c4ad814e07f`) runs in ≈1.2 s, prints **18 checks, all passing**, and its output
  reproduces `code/check_huge.txt` (md5 `0b054158a5f2a73f0d3d809ff1ba1ced`) **byte for byte**.
- `code/gram_eigs.py` (md5 `621651d2820204f7a7ce98e35c0763dd`) and `code/check_constants.py` run and reproduce their committed
  `.txt` outputs.

These md5s agree with `STATUS.md`.

---

## B. Literature and credit

All statements attributed to the external works were checked against their arXiv TeX sources (read in `/tmp` only).

**[Kri06], Theorem 1** (arXiv `math/0510588`, `\begin{theorem}\label{thm:planar}`). For the planar GEF and a **fixed radius** `r`,
for every `ε>0` there is `C₂=C₂(ε,r)` with
`e^{-½ m² log m + O(m²)} ≤ P[n(r) ≥ m] ≤ C₂ e^{-(½-ε) m² log m}` for all `m ≥ 1`; in particular
`P[n(r) ≥ m] = e^{-(½+o(1)) m² log m}`. **Both bounds are stated and proved.** This matches the paper's Remark 6.6:
"for a fixed radius, `log P{n(ρ) ≥ N} = -(½+o(1)) N² log N` as `N → ∞`".

- *The writer's addition (new, and correct): Theorem 1 covers a fixed `r`.* The paper claims (last paragraph of §1.3, Remark 6.6)
  that `[Kri06, Theorem 1]` gives the fixed-`r` case of Theorem 6.1(a) for `h ≥ 0`, and the lower bound for `-log P₊` for a fixed `r`
  for **every** continuous `h`. I verified this: with `r` fixed, `n(r,h) ≤ M₊ n(R₀ r)` and `R₀ r` fixed, so
  `P₊ ≤ P{n(R₀ r) ≥ N}` with `N = ⌈(λ - (r²/π)‖h‖₁)/M₊⌉ → ∞`; Theorem 1 then gives
  `-log P₊ ≥ (½+o(1)) N² log N`, and since `log Q = log(λ/r²) ∼ log N ∼ log λ` for fixed `r`, this is
  `(1+o(1)) J₊`, i.e. the lower bound for `-log P₊`. For `h ≥ 0`, a disc of radius `δr` about a maximum supplies the matching
  upper bound, giving all of Theorem 6.1(a) at fixed `r`. The reductions are sound.

**[Kri06], Theorem 3** (`\begin{theorem}\label{thm:verylarge}`). Fix `α>2`; then
`P[n(r) ≥ r² + γ r^α] = e^{-(α/2-1) γ² r^{2α} log r (1+o(1))}`. This matches the paper's §1.3 and Remarks 5.1/6.6 (with `τ=γ`).
Inside the **proof** of this theorem the arXiv text contains, verbatim, "**We omit the proof of the upper bound, as it follows the
same lines as that of Theorem~\ref{thm:planar}** …". So the proof of the **upper** bound for the probability is omitted, exactly as
the paper reports (Remark 5.1 and §1.3). The paper correctly says nothing about the lower-bound proof (hostile note O2). (The
arXiv lower-bound proof has a minor internal slip, but that is the source's, not this paper's; the paper only relies on the
*statement* of Theorem 3.)

**[GN19], Theorem 6** (arXiv `1609.00084`). At scale `N = pρ²`, `P{n(ρ) = ⌊pρ²⌋} = exp(-Z_p ρ⁴ + O(ρ² log²ρ))` for fixed `p ≠ 1`,
with `Z_p = (p²/4)(2 log p - 1)` for `p ≥ e`. §4.4 writes the **upper** bound in the tail form `n(r) ≥ pr²` and, for `p>1`, leaves
some details to the reader; §6 proves the **lower** bound. The paper's Remark 6.6 reports all of this accurately, and credits
Ghosh–Nishry for the large-`c` asymptotics of Corollary 6.3 **for `h ≥ 0`** (the qualifier is correct: one disc cannot produce the
matching bound when `h` changes sign). The derived bounds in Remark 6.6,
`c^{(3)}₊(c) ≥ R₀⁴ Z_p` and `C^{(3)}₊(c) ≤ (ν²/4)(2 log ν + 4 log(1/δ) - 1)`, were checked symbolically
(`δ⁴ Z_{ν/δ²} = (ν²/4)(2 log ν + 4 log(1/δ) - 1)`, and `Z_p = ∫₀^p x log x dx`); both identities hold.

**Credits as printed** (abstract, last paragraph of §1.3, Remarks 5.1 and 6.6) are consistent and attribute to `[Kri06]`/`[GN19]`
exactly what their statements give, reserve to the paper what is new (uniformity in `r ≥ 1`; the overcrowding bound uniform in radius
and number of zeros, Lemma 6.9/Corollary 6.10; lower bounds for sign-changing `h` via the two-circle event; the rate Theorem 6.4),
and credit the **methods** to `[ST05, Kri06, GN19]`. The phrase "Krishnapur proved" of version 1 is gone.

**Bibliographic data.** Crossref and arXiv were consulted; the entries agree:
`[Kri06]` doi `10.1007/s10955-006-9159-y` (J. Stat. Phys. **124** (2006), no. 6, 1399–1423), arXiv `math/0510588`;
`[GN19]` doi `10.1002/cpa.21800` (Comm. Pure Appl. Math. **72** (2019), no. 1, 3–62), arXiv `1609.00084`;
`[ST05]` doi `10.1007/bf02785373` (Israel J. Math. **147** (2005), 371–379). The one new entry, **[Iva26]** (the companion paper
`paper/tsirelson-moderate/`), has a title and author line matching that paper's `main.tex` and PDF; it has no DOI/arXiv number and is
cited as "preprint (2026)". The bibliography has 19 items (version 1: 18).

---

## C. Independent re-derivation of Section 6

I re-derived each statement by hand from the paper's definitions and confirmed the quantitative claims with an independent script
(`code_audit2_v2/check_audit2_v2.py`, 12 checks, all passing). The script is deliberately implemented differently from
`code/check_huge.py`: where `check_huge.py` tests a hand-chosen constant, the script instead evaluates the **exact** quantity that the
constant bounds (the exact small-ball product in Lemma 6.7(b), the exact `Θ₀` of Lemma 6.9 Step 4, the full
`1.582 e^{-4N² log L}+e^Θ` against Corollaries 6.10 and in Theorem 6.4), and recomputes Table 2 with an independent root finder and
optimiser (`mpmath`, 40 digits).

**Standing paragraph (§6, lines 725–733).** `Q = λ/r²`, `J_± = ½(λ/M_±)² log Q`, and the identity
`J_±(r,t/r) = (t²/2M_±²r²) log(t/r³)` with `Q = t/r³` are correct. The two facts drawn from Section 2 — `E n(r,h) = (r²/π)∫h dm` for
continuous `h`, and "almost surely no zero on a given circle" — follow from Lemma 2.2 by mollification, as claimed. Line 733's
inventory of outside dependencies ("the proofs in this section use only Lemmas 2.1(b) and 2.2 and, in the proof of Corollary 6.3,
Corollary 3.7(a)") is accurate (see Corollary 6.3 and Section G).

**Lemma 6.7 (two-circle domination).**
- *(a) Domination.* On `ρ₁ ≤ |z| ≤ ρ₂`, the event forces `|ξ_N| ≥ 1`, `|ξ_n| ≤ y_n = (1/3N) ρ₁^{N-n} √(n!/N!)` for `n<N`, and
  `|ξ_{N+j}| ≤ j+1`. The paper bounds the Rouché ratio by `1/3 + 23/121 = 190/363 < 1`. I recomputed the **exact** worst-case ratio
  `Σ_{n≠N} |ξ_n| |e_n(z)| / |e_N(z)|` over a grid of radii in `[ρ₁, ρ₂]` and over `N`, using exact factorials (no `(N+j)! ≥ N! N^j`
  simplification): the maximum is `0.5233 < 190/363 = 0.5234`. So `Φ` has exactly `N` zeros in `D(0,ρ₁)` and none in the annulus.
- *(b) Probability.* `P(E_N) ≥ exp(-N² log(√N/ρ₁) - N log₊(1/ρ₁))`. I evaluated the **exact** lower bound
  `log P(|ξ_N|≥1) + Σ_{j≥1} log P(|ξ_{N+j}|≤j+1) + Σ_{n<N} log P(|ξ_n|≤y_n)` using the true exponential law of `|ξ|²` (no
  `1-e^{-x} ≥ x/2` step), over 40 `(N, ρ₁)` cases with `N` from 80 to 3000 and `ρ₁` from `0.01` to `√(N/144)`; it exceeds the stated
  bound in every case (minimum margin `55.5`), and `y_n ≤ 1/(3N)` holds throughout.

**Proposition 6.8.** The substitution `ρ₁ = δr`, `ρ₂ = 2R₀ r` (so `144 ρ₂² = 576 R₀² r²`) and
`N = ⌊(λ + (r²/π)‖h‖₁)/(M₊ - ω(δ))⌋ + 1` into Lemma 6.7, re-centred by Lemma 2.1(b) at a near-maximum of `h(·/r)` with the centring
term `(r²/π)∫h`, gives `P₊(r,λ) ≥ exp(-N² log(√N/(δr)) - N log₊(1/(δr)))`. Correct.

**Reduction (6.3), (6.4).** `n(r,h) ≤ M₊ n(R₀ r)` (support of `h(·/r)` lies in `D(0, R₀ r)`) and
`P₊(r,λ) ≤ P{n(R₀ r) ≥ ⌈(λ - (r²/π)‖h‖₁)/M₊⌉}` are elementary and correct.

**Lemma 6.9 (uniform overcrowding).** I reproduced all five steps: (1) the good event `G = {|ζ_n|² ≤ b+n}` with `b = 4N² log L` and
`P(Gᶜ) ≤ 1.582 e^{-b}`, Parseval, and the concavity bounds (6.5); (2) Jensen's formula at `R = √N`; (3) Poisson–Jensen with
`q_± = (1±ε)/(1∓ε)` giving `max_{|w|=ερ}|F| ≤ e^{-x}`; (4) the Cauchy/small-ball product
`Θ₀ = -2Nx + Σ_{n<N} log n! - N(N-1) log(ερ)`; (5) the bookkeeping to
`Θ = -(½-2ε)N² log L + N²(¾+log(1/ε)+2ε) + 9.5 N log N + 4.83 N + ¼`. I evaluated the **exact** `Θ₀` (exact `Σ log n!`, exact `x`)
against `Θ` on 115 grid points `(ρ ≥ 1, N ≥ 2, L = N/ρ² ≥ e, ε ∈ (0,½])`: `Θ₀ ≤ Θ` everywhere, with margin (max `Θ₀-Θ = -26.9`).
The conclusion `P{n(ρ) ≥ N} ≤ 1.582 e^{-4N² log L} + e^Θ` holds.

**Corollary 6.10.** With `ε = η/8`, each of the two terms of Lemma 6.9 is at most `½ e^{-(½-η)N² log L}` once `L ≥ L_η`, where `L_η`
is defined by (6.6). I verified the full inequality `log(1.582 e^{-4N² log L} + e^Θ) ≤ -(½-η)N² log L` directly on a grid with `L` at
and above `L_η` (up to astronomically large `N`, via `mpmath`): it holds with room to spare. I also recomputed `L_η` as the root of
(6.6) with an independent solver: `log L_η = 19.04, 31.26, 71.76, 162.00, 1024.61` for `η = 0.3, 0.2, 0.1, 0.05, 0.01`, matching
Remark 6.5(c)'s `≈ 19.0, 31.3, 71.8, 162.0, 1024.6`.

**Theorem 6.1.** *Upper bound for `P₊`* via (6.3)/(6.4) and Corollary 6.10 (uniform in `r` and in `N`); *lower bound* via the
re-centred two-circle event (Proposition 6.8). The `η`-bookkeeping of part (a) uses
`(1+η)(1-η/4)² - 1 = η/2 - 7η²/16 + η³/16` (checked symbolically) and `log L ≥ log Q - log₊(2M₊R₀²) ≥ 1`. Part (b) (`M₊=0 ⇒ P₊=0`
for `λ ≥ (r²/π)‖h‖₁`) is immediate from `n(r,h) ≤ 0` a.s. there. Part (c) gives the lower ratio `1-4η` using `log 2 ≤ η J₊` for large
`Q`. All correct, and uniform in `r ≥ 1`.

**Corollary 6.2.** `t = τ r^{1+β}`, `β>2`: `Q = τ r^{β-1}/r → ∞`, and Theorem 6.1 gives
`log P{±r n̄ > t} = -(β/2-1+o(1))(τ/M_±)² r^{2β} log r`; `P = 0` eventually if `M_± = 0`. Correct.

**Corollary 6.3 (`t = cr³`).** *Large `c`*: `-log P₊ ≥ (½-η) N² log L` via Corollary 6.10, giving
`c^{(3)}₊(c) ≥ (½-η)((c-‖h‖₁/π)/M₊)² log L_c` with ratio to `(c²/2M₊²) log c` tending to `1-2η`; letting `η→0` and using the
Proposition 6.8 upper bound (asymptotic to `(c²/2M₊²) log c` as `δ→0`) gives both `c^{(3)}₊ ∼ C^{(3)}₊ ∼ (c²/2M₊²) log c`.
*Positivity for small `c`*: the majorant `g = h_s + d_s ψ ≥ h` (with `d_s = ‖h_s - h‖_∞ → 0`) chosen so that
`∫(g-h) ≤ πc/2`, so `{n̄(r,h) > cr²} ⊂ {n̄(r,g) > (c/2)r²}`, and **Corollary 3.7(a)** applied to `g` with `λ = (c/2)r²` gives
`-log P₊(r,cr²) ≥ (πc/18G_g) r⁴`, `G_g = ‖Δg‖_∞`, hence `c^{(3)}₊(c) ≥ πc/(18G_g) > 0`. I confirmed Corollary 3.7(a) is the
Gershgorin-based estimate (`L=3`, `θ=1/(9G)`, `ν_± = 1 ± ε_L` from Lemma 3.4(a)), so it does **not** use the interpolation theorem —
consistent with the paper's claim that no proof in Section 6 does.

**Theorem 6.4 (rate; flagged hostile-audit only).** *Lower bound*: with `ε = 1/log L` and `L ≥ e^{e²}`,
`Θ ≤ -½N² log L + N²(log log L + 4) + 9.5 N log N + 4.83 N + ¼`, and `9.5 N log N + 4.83 N + ¼ + log 2 ≤ N²` (as `L ≥ e^{e²}`), so
`-log P{n(ρ)≥N} ≥ ½ N² log L (1 - 2(log log L + 5)/log L)`. I checked this full chain numerically over 18 cases (via `mpmath`, `log L`
up to 2000): it holds. *Upper bound*: `ω(δ) ≤ C₄ δ²` from Taylor at the maximum, `δ = (log Q)^{-1/2}`, and `(1-y)^{-2} ≤ 1+6y` on
`[0,½]` (checked on a grid) give `-log P₊ ≤ J(1 + C₅ log log Q/log Q)`. Together, `|-log P_±/J_± - 1| ≤ C_h log log Q/log Q`.
Correct. (See Section G, optional note O1, on one implicit threshold.)

**Equations (6.1), (6.2).** `(6.1)` (`E₊` reduces `n̄` deviations to a disc overcrowding) is routine. The sum bounds `(6.2)`,
`Σ_{k≤N} k log k ≤ ((N+1)²/2) log(N+1) - (N+1)²/4 + ¼` and `Σ_{n<N} log n! ≤ (N²/2) log N - N²/4 + ¼`, were verified exactly up to
`N = 10⁶`.

**Remark 6.5(c) / Appendix A, Table 2.** For `h(z) = (1-|z|²)³₊` (`M₊=1`, `‖h‖₁=π/4`, `ω(δ)=1-(1-δ²)³`) and `R₀ = 1.01`, the two
limit formulas above Table 2 are
`(1-1/4Q)² [(1-4ε) log L - 3/2 - 2 log(1/ε) - 4ε]/log Q` with `L = (Q-¼)/R₀²`, and `ν²(log ν + 2 log(1/δ))/(Q² log Q)` with
`ν = (Q+¼)/(1-δ²)³`. I reproduced them and, with an independent optimiser, obtained the exact table entries
(lower `0.2548, 0.5109, 0.7262, 0.9314, 0.9911, 0.9989`; upper `1.4177, 1.2679, 1.1468, 1.0359, 1.0046, 1.0006`). I confirmed that the
stated `ε = 1/(2 log L + 2)` is optimal (scan around it), found the best `δ` numerically (`0.093` at `Q=10⁶` down to `0.0027` at
`Q=10^{10000}`), confirmed the lower bound at `Q = 10⁴` is **negative** (`-0.0368`), and confirmed that the finite-`r` bounds from the
actual Proposition 6.8 and Lemma 6.9 converge to these limits as `r → ∞`.

Conclusion: **every statement in Section 6 is correct.** The items `STATUS.md` marks "hostile only" (Theorem 6.4, Lemma 6.9 and
Corollary 6.10 as standalone statements, the two-circle event) are confirmed here by an independent derivation and by exact-quantity
numerics.

---

## D. Consistency of version 2 with version 1

`git diff 054bf3bf` (and a build of version 1 for comparison) confirms the changes are exactly those `STATUS.md` lists:

- **Unchanged**: title, author line, Theorems 1.1–1.3 and Corollary 1.4, and Sections 2–4, except one cross-reference in the proof of
  Lemma 3.4 ("see §6" → "see Appendix A").
- **Abstract / §1.1–§1.4**: the new material on `t ≳ r³` (Theorem 6.1, Corollaries 6.2/6.3, the credits, the "Huge deviations"
  paragraph, the "overcrowding" keyword, the organisation sentence). The `t ≳ r³` scope sentence at the end of the "Deviations with
  `t ≳ r³`" paragraph in §1.2 is accurate.
- **Remark 5.1** (label `rem:krishnapur`, **number 5.1 unchanged**) is retitled "Relation to `[Kri06, Theorem 3]`" (was "Relies on
  `[Kri06, Theorem 3]`") and rewritten as `STATUS.md` describes.
- **Section 7**: Problems 7.1–7.4 keep their numbers and order; **7.3 is retitled "Macroscopic deviations"** (was "Macroscopic and
  larger deviations"); a new opening paragraph says Problems 7.2 and 7.4 are answered in `[Iva26]`.
- **Appendix A** is the old Section 6 ("Numerical evidence"), text and Table 1 unchanged except the first paragraph (three scripts)
  and a new last paragraph with Table 2.
- **Label numbers** (comparing the two builds' `.aux` files): of the 50 labels present in both versions, the **only** one whose number
  changed is `sec:numerics` (`6 → A`); version 2 adds 22 new labels (Section 6). This is exactly the claimed numbering map.
- **Companion paper.** `paper/tsirelson-moderate/main.tex` cites this paper (under the mutual key `[Iva26]`) at Theorem 1.1,
  Corollary 1.4, Remark 3.8, Lemmas 2.1, 2.2, 3.2 and 3.4(a), and Problems 7.1, 7.2, 7.3 and 7.4; **all of these keep their numbers in
  version 2** (they are among the 50 unchanged labels), so every citation remains correct. The companion still refers to Problem 7.3 by
  its version-1 title ("macroscopic and larger deviations"); that text is in the companion paper, which is not part of this audit and
  was not edited. Informational only — not a defect of this paper. (`STATUS.md`'s list of companion-cited items names only Theorem 1.1,
  Corollary 1.4, Remark 3.8 and Problems 7.2 and 7.4; the fuller list above does not change the conclusion, since all cited items keep
  their numbers.)

---

## E. Name scan

A scan was run over `main.tex`, the PDF text (`pdftotext`), `STATUS.md`, `code/`, and this audit's own scratch files, for a long list
of technology-company, AI-lab and AI-product names and for e-mail addresses. (The search patterns were held ROT13-encoded in a
throwaway `/tmp` script that prints only `file:line` plus the ROT13 of the match, so no plaintext company name was written to any
file; the e-mail search used a standard address regex.)

Findings:

- The **only** matches to the name list are (i) the mathematical symbol `λ` — the LaTeX control sequence for the Greek letter, which
  appears throughout the paper as the deviation parameter and is **not** a company reference; and (ii) **two software-agent names that
  occur only on the acknowledgment line** (`main.tex` line 1090 and the corresponding line of the PDF text), nowhere else.
- **No e-mail address** occurs in any scanned file.
- The author line is `Curated by Paata Ivanisvili` in both the `\author` command and the PDF metadata, and the acknowledgment line is
  the only mention of software agents and is the last line before the bibliography.

So the paper complies with the naming and author/acknowledgment requirements. (This report deliberately does not repeat the
software-agent names; it refers to "the acknowledgment line".)

---

## F. `STATUS.md` "Version 2" — item by item

| `STATUS.md` claim | Result |
|---|---|
| `main.tex` md5 `651452…` (1153 lines), `main.pdf` md5 `265c…`, 25 pp. | Confirmed (md5s, `wc -l`, `pdfinfo`). |
| Version 1 = `054bf3bf`, md5s and 17 pp.; v1 audit files and `check_constants.*`, `gram_eigs.txt` unchanged | Confirmed. |
| Four pdflatex passes, clean log, no aux left behind; `pdfinfo` Author set, Creator/Producer empty | Confirmed (Section A). |
| Grep for company/product/agent names and e-mails finds only the acknowledgment line | Confirmed (Section E). |
| Answer: N078 PARTIAL, stronger; `t ≫ r³` settled uniformly in `r ≥ 1`; open: rate at `t≍r`, limits at `t=cr³` | Confirmed. |
| "What changed and where" (abstract, §1.1–§1.4, Lemma 3.4 xref, §5.5/Remark 5.1, new Section 6, Section 7, Appendix A, [Iva26]) | Confirmed (Section D). |
| Numbering map: only `sec:numerics` changes number (`6→A`); companion's cited items keep numbers | Confirmed (`.aux` diff, Section D). |
| constructor B → paper map; notation `m→N`, `t₁,t₂→ρ₁,ρ₂`; constants list | Confirmed against Section 6. |
| Verification table (Thm 6.1 … App. A/Table 2), with "hostile only" flags | Confirmed; the "hostile only" items re-derived independently (Section C). |
| Credits (Kri06 Thm 3 upper bound + h≥0; GN19 large-c for h≥0; writer's Kri06 Thm 1 fixed-r; new items; methods) | Confirmed (Section B). |
| Hostile fixes F1 (majorant + Cor 3.7(a)), F3 (credits), O2, O3, O4 applied | Confirmed in the text (Sections B, C, D). |
| Flagged items 1–11 (Thm 6.4; Lemma 6.9/Cor 6.10; Cor 6.3 small-c; standing paragraph; Thm 6.1(c); credits/lit; [Iva26]; Rem 6.5(b),(c); §1.2 scope; layout) | All examined; all correct (Sections B–E; Section G for 6.5(b) and 6.4). |
| References: 19 items, [Iva26] new; Crossref/arXiv data for [Kri06],[GN19],[ST05]; arXiv statements of [Kri06],[GN19] | Confirmed (Section B). |
| Reproducibility: `check_huge.py` md5 `45dd…`, output md5 `0b05…`, 18 checks, byte-reproducible; `gram_eigs.py` md5 `6216…` | Confirmed (Section A). |

No discrepancy between `STATUS.md` and the paper was found.

---

## G. Required fixes and optional suggestions

### Required fixes

**None.** No statement in Section 6 (or in the parts of §1 and §5–§7 that depend on it) is false, and the literature and credits are
accurate. The verdict is **PASS**, not PASS WITH FIXES.

### Optional suggestions (non-blocking; the paper is correct as written)

- **O1 — make one threshold explicit (Theorem 6.4, lower bound).** The proof writes
  `N ≥ (λ/M₊)(1 - ‖h‖₁/(πQ))` and then `L = N/ρ² ≥ L_Q := Q/(2M₊R₀²)`. The factor `2` in `L_Q` uses
  `(1 - ‖h‖₁/(πQ)) ≥ ½`, i.e. `Q ≥ 2‖h‖₁/π`. This is one of the "finitely many" enlargements of `Q_h` announced at the start of the
  proof, so nothing is missing; a half-sentence ("enlarging `Q_h` so that `Q ≥ 2‖h‖₁/π`, whence `L ≥ Q/(2M₊R₀²)`") would spare the
  reader the back-calculation.
- **O2 — a parenthetical in Remark 6.5(b).** Remark 1.5 ends "The proofs in Section 6 do not use [the interpolation theorem]
  either", which is correct (the only Section-3 input to a Section-6 proof is Corollary 3.7(a), which is Gershgorin-based). Remark
  6.5(b), however, invokes Corollary 3.6 (the *sharp* constant `4/A_±`, which does use the interpolation theorem) to state the `c→0`
  asymptotics. There is no contradiction — 6.5(b) is a remark, not a proof — but a half-clause noting that 6.5(b) uses the sharp
  Corollary 3.6 (unlike the proofs) would pre-empt a careful reader's double-take.

---

### Verdict

**PASS.** The main results of Section 6 are correct — re-derived by hand and corroborated by independent exact-quantity numerics — the
literature is reported and credited accurately, version 2 is consistent with version 1 and with `STATUS.md`, the build is clean and
reproducible, the metadata and author line are as required, and the only software-agent mention is the acknowledgment line. **Required
fixes: 0.** Two optional, non-blocking clarifications are offered above.
