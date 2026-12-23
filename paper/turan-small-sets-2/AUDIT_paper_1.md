Curated by Paata Ivanisvili

# Paper audit 1 — paper/turan-small-sets-2 (N234)

22 December 2026, 05:32–06:02 PT.

**Audited:** `main.tex`, md5 cd4714d72ecaaaf6c820cd4fc9b49515 (12 pages; the author's version of 06:00 PT). I began with the version of 05:26 PT (md5 d14f929e…). The author has changed five places since then: at 05:33 PT (md5 097497b3…) the condition in the abstract, a hint for the remark on Halász's theorem in Section 1.3, the credit sentence, and an explicit x_0 in the proof of Corollary 1.4; at 06:00 PT the words "of equal length" in Section 1.3. I checked all five; they are correct, and the last one was needed.
**Not opened:** the report of the other paper auditor and the blind reconstruction of the target.

## 1. Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 10 MINOR

Every statement is correct as printed, and every proof is complete. The paper claims nothing beyond its theorems. The ten fixes concern credit, wording and one count in a heuristic remark; no theorem and no constant changes. They are in `code_audit1/fixes.diff` (tested: 12 pages, no warnings, no overfull lines).

`code_audit1/optional.diff` holds an addition of mine with complete proofs. It answers problem (2) of Section 7.2 in the sense of Problem Q. It needs a second check before it is used (Section 6).

## 2. Statements and proofs

I derived every step again from the text. "Once" marks statements that had only one check, or are new in the paper (N1–N6 in `STATUS.md`). For them: **proof complete and correct**.

| Statement | Result | What I checked in particular |
|---|---|---|
| Proposition 1.1 | correct | window [s−r, s+r] ⊂ I with r = abs(E)^{1/2} ≤ 1/4; converse for all abs(X) ≤ 1, with Lemma 2.5(i) for abs(X) ≥ 2x_0 |
| Theorem 1.2 | correct | 30n² · Cn^{3/2} = C'n^{7/2}; E_δ is taken in ℝ, not in I |
| Corollary 1.3 (once: N1, N2) | correct | (4.4) for every δ > 0, then the infimum; θ(E) is finite |
| (1.7) and the example with G (once: N2) | correct | components of E_δ have length ≥ 2δ; the constant 2 covers √3; monotonicity of ψ is used |
| Corollary 1.4 (once: N1) | correct | δ = y^{2/3}/m; (1+√3)y^{1/3} ≤ 3y^{1/3}; choice of x_0 in the second part |
| Remark on Halász at every scale (Section 1.3) | correct in the version of 06:00 PT | "of equal length" is needed: otherwise a long interval can have only a short gap next to it. For m ≥ 1/abs(E) such intervals every covering gives θ(E) ≥ 1/2, as claimed ("not small") |
| Theorem 1.5, Corollary 1.6 (once: N1) | correct | all powers of 2 and of r in (5.2), (5.3); K_* ≤ 2^{12}; 7r/256 < r/32; r^{−5/2}abs(E) ≤ abs(E)^{1/6}; 2^{−14}τr^{−11/2} ≤ τ^{1/12} |
| Theorem 1.7 (once: N3) | correct | order of the choices η, r, L, κ, n_0; exponents 1/4+1/4 in (a), 1/4+3/8 in (b); r/64 + 2Labs(E)q in (c) |
| Lemma 2.5 (ii) (once: N4) | correct | (πn/2)²·abs(E) ≤ 1/2 |
| Proposition 2.6 | correct | dimension ≥ 3n; H ≤ 8n−1; degree of HD ≤ N; r_j = 0 on J; 2/7 − 1/8 = 9/56 ≥ 1/8; exponent M−1 ≤ 2#J in Theorem 2.2; J = ∅ |
| Lemma 3.1 | correct | a = (r−t_*)/(1−2r) ≤ 2r ≤ 1/2, so Halász's theorem applies |
| Lemma 4.1 | correct | density 4 of σ; Ny ≥ 9/4 and at most Ny indices; σ−y < 2ε; 1/4 + 1/2 < 1; N ≥ 16n gives ε ≤ 1/2 |
| Remark 4.2 | correct | W ⊂ I; 2εw = (32/65)abs(M) < abs(M)/2 |
| Proposition 4.3 (once: N1) | correct | three cases in the proof of (4.3); 2εw ≤ δ; ρ²/96 divided by ρ/2 is ρ/48 ≤ w/24 |
| Remark 4.4 (once: N5) | correct | g ≥ (1−abs(E))/(m+1) ≥ abs(E) needs (m+2)abs(E) ≤ 1; m(m+2) ≤ 4m²; degenerate components |
| Lemma 5.1 | correct | the centre of K_t is a 1-Lipschitz function of t; measure ≤ 2h for fixed y; the part of U outside I has measure ≤ ηh/2; S = ∅ |
| Remark 6.1 (once: N6) | correct | C/L ≤ c_0/8 follows from 2C/(ηL) ≤ c_0/8 |
| Remark 6.2 | marked as heuristic; plausible | abs(E ∩ V_ρ) ≈ 2(hρ)^{1/2}, equal to the spacing up to a constant |
| Section 7.1 | correct after fix 7 | the example with q-periodic values; bound (1.3) for fixed ε |
| Section 7.2 (2), replacement of E by a level set | correct | the new set lies in E, is relatively open, has finitely many components, and the supremum outside it does not change |

**Used from outside:** Halász's theorem, Nazarov's Turán lemma on the circle and on an interval, Theorem A of the first paper, Erdélyi's Nikolskii inequality. The hypotheses are satisfied wherever they are used.

## 3. The fixes (all MINOR; exact texts in `fixes.diff`)

| # | Place | Fix |
|---|---|---|
| 1 | Section 1.2, lower bound | The argument needs that every polynomial of degree < n **is a limit** of sums in 𝓔_n. The text says the converse (limits are polynomials). |
| 2 | Section 1.1, "Problem Q holds on 𝓚" | The class in Corollary 1.6 (and in [Iv1, Corollary 3.2(b)]) depends on n, which the definition does not provide for. One sentence added. |
| 3 | Sections 1.2 and 4.1, credit | Halász wrote in 1983 (p. 260) that √a "can probably be replaced by a" for values on both sides, and noted in a footnote that such inequalities need no condition on the exponents. Both should be credited. |
| 4 | Sections 1.2, 1.3, 2, comparison with the first paper | [Iv1, Section 12 and Remark 3.3] already has Λabs(E) ≥ cn and positive density of E at the scale h around a maximum point. The text after Theorem 1.7 should say so. Also: the rate 7.2√x in [Iv1, Corollary 3.2(b)] is better than x^{1/6} under the stronger condition there. References made precise. |
| 5 | Section 1.3, credit | The random dilation is used in [Iv2], too (sets in the middle of I), not only the lattice inequality. |
| 6 | Section 1.2 | "For arbitrary real frequencies, [Iv1] shows …" is followed by results for restricted classes: "For real frequencies". |
| 7 | Section 7.1, heuristic remark | With density θ about **16nθ** of the outermost points fall into E, not 8nθ: there are 2(8n−2) of them. Also, θ already denotes the number θ(E); now d. |
| 8 | Proof of Corollary 1.3 | Since δ ≤ abs(E_δ)/2, the maximum r = max{32abs(E_δ), δ} is always 32abs(E_δ). Shorter: 6√(2r) = 48abs(E_δ)^{1/2}. |
| 9 | Remark 4.4 | Theorem 2.1 needs a > 0; points at distance 0 are covered by continuity. |
| 10 | Preamble | unused macro `\Z` removed |

## 4. What is new compared with `paper/turan-small-sets`

The paper's own statement of what is new is right; with fix 4 the comparison is complete.

| Here | First paper | Comparison |
|---|---|---|
| Proposition 1.1 | – | new there; elementary, and presented as such |
| Theorem 1.2, Corollary 1.3, Proposition 4.3 | – | new |
| Corollary 1.4 | Proposition 10.3: m fixed, rate 6√3(4x)^{1/(2m)} | m = o(1/abs(E)); better rate for every fixed m ≥ 2, since 1/3 > 1/(2m) |
| Remark 4.4 | Propositions 10.2 and 10.3 | same tool; the rate m·x^{1/2} replaces x^{1/(2m)} |
| Theorem 1.5, Corollary 1.6 | Theorem A, Corollary 3.2(b): Λabs(E) ≤ φ(n), rate 7.2√x | weaker condition Λabs(E)² ≤ φ(n), weaker rate x^{1/6} |
| Theorem 1.7, Remark 6.1 | Section 12 (1) and (4), Remark 3.3 | one dense place becomes at least c/abs(E) of them; Λabs(E) ≥ cn becomes Λabs(E)² ≥ κn |
| Lemma 2.5(ii) | Lemma 2.11 | two lines from it |

A search of arXiv on 22 December 2026 (12 queries on Turán–Nazarov, Remez and Nikolskii inequalities, exponential sums with small exceptional sets, unions of intervals, power sums with gaps, sparse Fourier extrapolation) found no overlap. "New as far as we know" is justified.

## 5. References and house style

| Reference | Checked against | Result |
|---|---|---|
| [Hal], Theorem 1; p. 260 | page images | statement and hypotheses as quoted; 259–269 |
| [Na93], Theorems 1.4, 1.5 | scan of the Russian original | constant 16e/π, normalized measure; A = 316 at the end of the proof of Theorem 1.5 |
| [Na00] | page images | 0 ≤ q ≤ 2, exponent linear in the measure of the complement; 239–246 |
| [Er], Theorem 2.1.3 | arXiv version, Theorem 2.3; Crossref | statement and the role of Denisov's inequality as described. The numbering of the published version is taken from the first paper; I have not seen that version |
| [BE00], Theorem 2.1 | authors' version; Crossref | real a_j and λ_j, s ≤ 1/2, as quoted |
| [LR], Corollary 2.1 | scan | constant 2√6·log 2 < 3.4 in the exponent for k_0 = n_0 = 1; 297–304 |
| [Zh], Theorem 1.1 | arXiv:2607.10501v2 | as quoted |
| [FY] | arXiv version; Crossref | the quantity is ≥ the measure, may be positive for finite sets, same absolute constant |
| [NP] | archived page | quotation exact |
| [Iv1], [Iv2] | current files | all numbers quoted from [Iv1] agree with its version 2.1; the title of the sheet agrees |

House style: author line and pdfauthor exactly as prescribed; the disclosure sentence occurs once; no e-mail address, no other product or company name; no internal jargon; no undefined or unused references. The claims in the abstract match Corollaries 1.3, 1.4, 1.6, Theorem 1.7 and Proposition 1.1.

## 6. Optional addition (mine; not checked by anybody else) — `optional.diff`, to be applied after `fixes.diff`

Problem (2) of Section 7.2 asks whether the rate O((m·abs(E))^{1/2}) is possible for unions of m intervals for all m. In the sense of Problem Q the answer is **yes**.

- **Proposition 4.4 (replaces Remark 4.4).** For all n, m ≥ 1, P ∈ 𝓔_n and unions E ⊂ I of at most m intervals with abs(E) ≤ 1/2: ‖P‖_I ≤ (30n²)^m · e^{C(m·abs(E))^{1/2}n} · ‖P‖_{I∖E}. Remark 4.4 has the rate m·abs(E)^{1/2}.
- **Corollary 4.5.** If φ(t)/t → 0, then Problem Q holds for unions of at most φ(1/abs(E)) intervals with B(x) = C·sup_{0<y≤x}(yφ(1/y))^{1/2}; the second part of Corollary 1.4 has the exponent 1/3.
- **Remark 4.6.** At the centre the rate for m intervals is linear in m·abs(X): this is (4.3) with ρ = 1, δ = 1/(128m). So the exponent 1/3 in (1.8) comes from the ends of the interval only.

*Idea.* Remark 4.4 starts from the longest gap. If half of the components are clustered next to it, this costs m·abs(E)^{1/2}. The new proof starts from a point t_0 around which every interval K contains at most 8m·abs(K) components and at most 8·abs(E)·abs(K) of the measure of E; such points exist by the maximal inequality. Then the steps of the chain, grouped by the dyadic size of the current interval, cost a geometric series. For Corollary 4.5: if m > n/(log n)², then abs(E) ≤ (log n)²/n, and (1.8) already gives e^{o(n)}.

*Still open:* a bound with this rate and only a power of n as factor, for all m.

**Points to attack in a second check:** the constant 2 in the maximal inequality; abs(J_i) ≥ (i+1)/(16m); the two bounds for the group A_l; the case distinction in Corollary 4.5.

## 7. Numerics (evidence only; no proof depends on it)

- `check_lattice.py`: the proof of Proposition 2.6 carried out with 60 digits in 360 configurations (n ≤ 3; imaginary, real, complex, clustered and large exponents; six types of J, among them all admissible indices). Every claim of the proof holds. The exact best constant is at most 3.97, below 16n/ϑ and far below 128β^{4#J}.
- `check_window.py`: Lemma 4.1 with exact rational arithmetic, 2500 sets. The number of holes is at most 0.33 of the bound. The bound for the outermost indices is attained. Condition (4.1) held for 90 of the sets, and there every dilation was good.
- `check_intervals.py`: the chain of Section 6 on 1500 sets. Its cost is at most 3.8(m·abs(E))^{1/2} (proved: 78). Starting from the longest gap, the cost grows like √m on the clustered example (1.7, 2.8, 3.6, 4.7 for m = 8, 32, 64, 128).
- `check_constants.py`: the inequalities between the parameters in the proofs of Theorems 1.5 and 1.7, Corollary 1.4 and Remark 4.4 at 1 000 000 random parameter values. No violation.

## 8. Files

| File in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` (against main.tex cd4714d7…; result 57d47f10…) | 10e6b076c71b0e3236074b783fc30a9d |
| `optional.diff` (after `fixes.diff`; result 3afd6161…, 13 pages) | fccbc0507835f14cf0ceede937459af2 |

Both are used with `patch -p1` inside the paper folder. Tested on a copy in this order: they apply without fuzz, and both versions compile without warnings. `optional.diff` does not apply without `fixes.diff`.
