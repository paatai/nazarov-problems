Curated by Paata Ivanisvili

# STATUS: `paper/abn-two-intervals/` (problem N131, second paper)

Status: DRAFT, paper audit pending

**Version 1.0 (draft)**, 29 December 2026, 21:42 PT. "Two intervals of equal length against an arbitrary set in the uncertainty principle". 9 pages, 15 references, `amsart`. Target: `targets/abn-exponent-2/`.

| File | md5 |
|---|---|
| `main.tex` | 0627fa6c64ee534c93f23609e166bdd9 |
| `main.pdf` (contains a time stamp, changes with every build) | def954a99398f339a18d2c86d6b471e3 |
| `code/check_formulas.py` (evidence only), output in `check_formulas_output.txt` | b7fa7340e793a2b2407281c1c348f71a |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes.

## Sources

| Source | md5 | State |
|---|---|---|
| `targets/abn-exponent-2/A/section_M2.md` (Theorem M2) | 00b30f2933945e3f46ddb73dc8a9a5e8 | hostile audit: valid |
| hostile audit `n131_M2_audit_hostile.md` | c94d8983fb0c0132a4f5f08333162f3b | final; additions I1 to I6 |
| blind reconstruction `n131_M2_blind_reconstruction.md` | 1330a38881f0b55b6907f19220431808 | final, 22:45 PT: both claims proved at level 1, another proof |

## Theorems and proofs

| Paper | Content | Proof taken from | Checked by |
|---|---|---|---|
| Theorem 1.1 | exact inequality for two intervals of equal length against an arbitrary set | section_M2.md, rewritten; I1 to I4 and I6 built in | hostile audit; blind reconstruction (level 1) |
| Theorem 1.2 | equality only for intervals; strict at a positive distance | new, written during the integration (shorter than the version in Section 3(b) of the audit) | **nobody yet** except the author of the text |
| Corollary 1.3 | constant of the Amrein-Berthier-Nazarov inequality | Theorem 1.1, the formula C = 1/(1−norm), Fuchs 1964 | hostile audit (without "strict") |

Changes against section_M2.md: Lemma 4.2(i),(ii) (b has no zeros, S > 0) have a shorter proof by one formula, (4.2); Lemma 2.1(c) replaces the estimate of log⁺|m∓β|^{-1} (I1); λ = λ_0(4cβ) is proved in Section 7 and not assumed before.

## Points that a paper auditor should attack

1. **Theorem 1.2, Section 8 (no earlier check).** Step 1: Σ is a superlevel set of |f̂|², hence a finite union of intervals. Step 2: the quotient f̂_1/f̂_2 is continuous at a pole of m, but θ(y) has no limit as y → ∞. Step 3: Titchmarsh's theorem and the inequality for c′. If a gap is found and cannot be closed, delete Section 8, Theorem 1.2, one sentence of the abstract, and the word "strict" in Corollary 1.3; nothing else depends on it.
2. Lemma 6.1 and the functions q_1, q_2 at the end points of Σ and at the poles of m; the exact compensation of the exponentials.
3. The signs in (4.1), in the Plemelj formula and in (5.2) to (5.6); the comparison (5.5) needs R′(0) ≥ 0, which is proved only in Step 2.
4. Lemma 3.1: the boundary condition of the operator at ±c, simplicity, analytic continuation.
5. The novelty statement in Section 1.2 (search of December 2026) and the quotations of Donoho-Stark (Conjecture 1, Theorem 10), Abreu-Speckbacher (Theorem 1.1) and Zelent.
6. Section 1.4: the smaller exponent for intervals that are far apart is only mentioned; it is proved on the sheet N131, not here.
