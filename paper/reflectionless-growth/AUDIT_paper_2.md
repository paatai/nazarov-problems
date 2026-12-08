# Paper audit 2 — paper/reflectionless-growth

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f, `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9
("Isolated clusters and gaps in reflectionless measures for Riesz transforms", 13 pp., revision 0).
Sources read: `targets/ROLES.md`, the paper in full, `STATUS.md`, `targets/reflectionless-growth/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction}.md`, [JN2] TeX `data/src/P104/main.tex` and arXiv v1 PDF text `data/pdf/P104.txt`.
Scratch code: `paper/reflectionless-growth/code_audit2/` (numerics are evidence only).

Status: IN PROGRESS.

## Verdict
(pending)

## 1. Question, definitions, scope

**Question 10.4 (verbatim, location, openness): correct.** Compared with the [JN2] TeX (l. 1153–1158) and the arXiv v1 PDF
text (the arXiv stamp in `data/pdf/P104.txt` reads `arXiv:1507.08329v1`; the printed date "October 3, 2018" is the `\today`
of the arXiv rebuild). The quote in §1.1 is word for word, including the sentence "We would be especially interested if one
could answer this question with ε = s/2", which in [JN2] follows the `ques` environment (the paper puts it inside the quote
block; harmless). Location "§10 Behaviour at Infinity, p. 28" is right. The question is declared open in the abstract, §1.1,
§1.6 and §9.

**Cited locations in [JN2] v1 (all checked in the PDF text):** p. 25 (first sentence of §10, the hope about Question 1.2,
Lemma 10.1, (10.1), (10.2), "Any Λ-reasonable measure is also uniformly diffuse at infinity"); p. 27 (Proposition 10.2 and the
start of its proof "Let us suppose that µ is a finite reflectionless measure satisfying (10.2)"); pp. 27–28 (coordinate test
x_j, the vector identity, summation over j); p. 28 (Remark 10.3, Question 10.4); §1.1, p. 2 ("every measure of this form
[cH^s|_L] is reflectionless for any s-dimensional CZO"); §1.3, p. 5 ("infinite energy" bullet; §1.3 runs pp. 3–5); §2.1,
p. 5 (measure, Λ-nice); §2.3, pp. 7–8 (diffuse, pairing, restricted growth, reflectionless); Lemma 9.3, p. 24 (uses the
divergence of the Riesz field, positive for s < d−1). [JN1] v1 (`data/src/P097`): §3 bilinear forms, §4 reflectionless
measures, §5 nice measures, §8 weak convergence (uniformly diffuse, uniformly restricted growth; "any sequence of Λ-nice
measures is uniformly diffuse with uniformly restricted growth"). The description in §9.1(c) is accurate.

**Definitions (§1.2) versus [JN2, §§2.1, 2.3]: identical.** Measure = non-negative locally finite Borel; Λ-nice
µ(B(x,r)) ≤ Λr^s for every (open) ball; diffuse |x−y|^{1−s} ∈ L¹_loc(µ×µ); restricted growth ∫_{|x|≥1}|x|^{−s−α}dµ < ∞ with
α = 1 for the Riesz kernel (|x|^{s+1}K(x) = x is Lipschitz); pairing with H_{f,φ} = ½[f(y)φ(x) − φ(y)f(x)]; extension
⟨R(fµ),1⟩_µ = ⟨R(fµ),ψ⟩_µ + ∫R(fµ)(1−ψ)dµ with ψ ∈ Lip_0, ψ ≡ 1 on a neighbourhood of supp f; reflectionless = this vanishes
for every f ∈ Lip_0 with ∫f dµ = 0; no L²(µ)-boundedness. The ψ-independence argument in §1.2 is correct (χ = ψ − ψ' vanishes
on a neighbourhood V of supp f, so supp χ ⊂ ℝ^d∖V, the two halves are separately integrable, and the swap gives
⟨R(fµ),χ⟩_µ = ∫R(fµ)χ dµ).

**Precise form (§1.3) and scope (§1.6): correct and not overclaiming.** (Q_JN) ⇔ "∃ε > 0, µ(B(0,R)) ≥ R^{s/2+ε} for large R"
is right (take ε = (a − s/2)/2). Reading ε = s/2 as the scale-invariant (Q_s) is stated as a reading, with the reason
(µ ↦ cµ). Implications (Q_s) ⇒ (Q_JN) ⇒ (P) ⇒ (P′) and the change of centre are right. The paper proves none of these, says so
in the abstract, §1.3, §1.6, after Theorem E, Remark 8.2 and §9, and the only unconditional growth statement is
µ(ℝ^d) = ∞, credited as known.

## 2. Correctness (independent re-derivations)
(pending)

## 3. Numerical checks (evidence only)
(pending)

## 4. Literature, credits, bibliography
(pending)

## 5. Form: author line, metadata, acknowledgment, compilation
(pending)

## 6. Required fixes
(pending)

## 7. Optional suggestions
(pending)
