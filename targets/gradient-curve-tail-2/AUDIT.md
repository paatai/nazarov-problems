Curated by Paata Ivanisvili

# AUDIT — target `gradient-curve-tail-2` (problem N064; December 2026, PT)

**Superseded by `../gradient-curve-tail-3/AUDIT.md`** (P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R)). The results below are correct; they were not put on the sheet.

| Statement | Source | Checks |
|---|---|---|
| P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³); Λ(R)/R → ∞ | `constructor_A.md` | hostile audit A: VALID; blind reconstruction A (level 1): VALID |
| … ≤ exp(−cR^{4/3}/log R) | `constructor_A2.md` | hostile audit A, Section 4: VALID; contained in the next line |
| … ≤ exp(−cR^{4/3}(log R)^{−1/3}) | `blind_reconstruction_A.md`, Part I | hostile audit B: VALID |
| … ≤ exp(−cR^{3/2}(log R)^{−5/2}) | `blind_reconstruction_A.md`, Part II | hostile audit C: VALID; the exponent has a second, independent proof in `../gradient-curve-tail-3/` |

## Files
| File | md5 |
|---|---|
| `constructor_A.md` | b190fbd1ca481a122776a01a94125ba9 (9a73ba4e04f2f70a2e96b0846b9bf39b before the errata) |
| `constructor_A2.md` | 8e082e1d4fffb0b8bcb76e1fb02ffe3f |
| `audit_hostile_A.md` (21 December 2026, 22:25–22:38 PT) | 3a85a3292f5ddc22d704e3eacda5dc15 |
| `audit_hostile_B.md` (22:40–22:50 PT) | eac8745d5fbb37aed2726d87b5bd3923 |
| `audit_hostile_C.md` (22:58–23:10 PT) | 0f2583a68f0718f85beaf912320f5172 |
| `blind_statements_A.md` | 478c644c76e870a4ec05efbae343f07d |
| `blind_reconstruction_A.md` | 32da113d6d123172c7a32e4b0e4a2783 |

## Fixes
W1 (credit: D'Acunto–Kurdyka, Ann. Polon. Math. 127 (2021), 13–50), W2–W4 (wording): in `constructor_A.md`, "Errata after the audit". No mathematical fix was needed.

## What is still of interest here
Part I of the blind reconstruction is a proof of about one and a half pages of Λ(R)/R → ∞, without Theorem 1.4 of Nazarov–Sodin–Volberg.

**Update 22 December 2026, 00:45 PT.** The problem is solved: −log P{ℓ_z > R} is of exact order R^{3/2}(log R)^{1/4}; see `../gradient-curve-tail-3/AUDIT.md`.
