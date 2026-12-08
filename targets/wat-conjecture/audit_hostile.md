STATUS (2026-12-08 02:40 UTC, hostile auditor, IN PROGRESS — interim save): line-by-line audit of `constructor_A.md`
(version of 01:45 UTC). Interim finding: no fatal error found so far in §1–§4. Verdicts provisional until this line says FINAL.

# wat-conjecture — Hostile audit (with literature check) of constructor A

Audited version: `constructor_A.md`, status line "2026-12-08 01:45 UTC, constructor A, complete first pass §0–§8".
Source checked against: Nazarov–Shapiro preprint `data/pdf/P044.txt` (pp. 7–11: WAT Conjecture, Thm 2.2, remark on p. 10,
Prop. 2.3, Cor. 2.4; pp. 12–18: Section 3).

## Interim notes

- §1 / Theorem 1: checked; correct (band property of Rajchman measures).
- Lemma 2.1–2.4, Theorem 2: checked line by line; no gap found. Lemma 2.2 can use the holomorphic G = zφ' − φ.
- Lemma 3.1, 3.2, Theorem 3: checked; reflection, nontangential approach, change of variables, Borel extension all fine.
- Main Theorem cover: E ⊂ E_fin ∪ (E ∩ O_>) is a tautology (β ≤ 1 ⇒ β < ∞; β = ∞ ⇒ β > 1).
- Numerics (`code_audit/lowner_sharp.py`): exact densities of ψ_*m for truncated lacunary products agree with constructor's
  histograms; sharp annulus Löwner inequality holds (ratio ≤ 0.823); negative control (automorphism, hypothesis violated)
  breaks it (ratio 1.798).
- Literature: open per Shapiro 2010 survey, Shayya 2011, Abi-Khuzam 2019; 21 citing works of NS (OpenAlex), none claims it.
