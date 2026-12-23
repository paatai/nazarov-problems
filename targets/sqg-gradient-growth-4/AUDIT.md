Curated by Paata Ivanisvili

# AUDIT — target `sqg-gradient-growth-4` (N165: growth of the gradient for the critical SQG equation; 22 December 2026, PT)

Earlier targets on the same problem: `sqg-gradient-growth`; `sqg-gradient-growth-2` (bound c(M/log M)^{1/2}); `sqg-gradient-growth-3` (exponents below 4/7, contained in the present result).

## Files
| file | md5 |
|---|---|
| `proof_A.tex` (complete proof; the audited file) | 24a8c78163f9b2cc7f594879b2e3d167 |
| `proof_A.pdf` (18 pages) | cfcc901f7f19afc5c91af7a8f86a6b95 |
| `constructor_A.md`, audited version (claims, bearing, sheet text) | ec5f9fdb1d0544f0ae35fce822c92f82 |
| `constructor_A.md`, with the section "Errata after the audit" | aee7d28d623b009ee1bb2237c187c93c |
| `audit_hostile_A.md` | 2a8d37dbfb6856014bf7f30ca4d5d5cb |
| `blind_statements_A.md` | 0bfa8aed15151d4103b0da3bb9250c80 |
| `blind_reconstruction_A.md` (contains a second proof) | 4f8b42631de264741611f1a723b8fe48 |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence only.

## Claims
G(M) = sup{sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞ : ‖θ₀‖_∞ ≤ M} for the critical SQG equation, on 𝕋² (smooth periodic data) and on ℝ² (Schwartz data).
- **Theorem 1:** for every α < 2/3 there are c_α, M_α > 0 with G(M) ≥ c_αM^α for M ≥ M_α, on both domains. **This is the recorded result** (Theorem A of the sheet).
- **Theorem 2** (the form that is proved): for 0 < ε ≤ 1/500 and small κ there is a datum on 𝕋² with mean zero, bounded with its gradient by C, whose solution with viscosity κ has a gradient ≥ cκ^{−2/3+10ε} before the time log(1/κ).

## Verdict (22 December 2026, 13:40 PT): VERIFIED (partial result for N165)
- **Hostile audit A** (09:08–09:23 PT): Theorems 1 and 2 VALID; no gap; four changes of wording. Caveat stated there: Sections 3 and 7 of the proof repeat the argument of `sqg-gradient-growth-3`, which the same auditor had checked before.
- **Blind reconstruction A, level 1** (folder first seen 09:08 PT, complete proof 13:28 PT, final file 13:33 PT; only the statements were known, the file with hints was not opened): both statements VALID, with a complete proof by another route. The first version (saved 13:07 PT) had the mechanism, but not yet a proof of Theorem 2. Disclosed there: the reader had seen the names of the files in this folder once, and had read version 2 of the paper and the sheet N165, which do not contain this result.
- **The second proof.** Steady state that vanishes near the walls, in a symmetry class in which it is stable up to translations (no growing modes); the dissipation as a random noise in the particle paths; reference curves instead of the viscous comparison front; a functional that measures the distance between the level lines and these curves. The amplitude of the front is κ^{1/3−4ε}, not κ^{1/3+10ε}. The same limit 2/3.
- **Recorder's reading** (same agent as hostile audit A): the second proof read completely once, Sections 0–8, with the steps that its Section 10 names first (Lemma 6 (b)–(d), Section 7 (i), (ii), (v)); no gap found. This is one reading and not a hostile audit. The proof on the sheet and in the paper is the one of the constructor.

## Fixes
W1–W4 of `audit_hostile_A.md`, and two points of the paper audits (credit to Denisov and to Jeong–Yao–Zhou; O is a hyperbolic point only up to an error of size b): listed in "Errata after the audit" of `constructor_A.md` and applied on the sheet, except W4, which concerns the notation in `proof_A.tex` only. The hostile audit had missed the credit to Denisov.

## Known and new
Known: the upper bound Ce^{CM} (Miao–Xue 2012 on ℝ²; from Dabkowski–Kiselev–Silvestre–Vicol 2014 on 𝕋²); hyperbolic points compress fronts (Constantin–Majda–Tabak 1994); a perturbation at hyperbolic points of a steady state kept in place by conserved quantities and symmetries (Denisov 2009, Jeong–Yao–Zhou 2025, for the Euler equation; He–Kiselev 2021 for growth near a hyperbolic point in the inviscid SQG equation); the density p (Killworth–McIntyre 1985, (5.15); −p in McIntyre–Shepherd 1987, (7.11); stability bounds of Dritschel 1988); energy–Casimir functionals (Arnold).
New as far as we can tell: the lower bound with every exponent below 2/3 on both domains; the inequality for p with strain and fractional dissipation; the steady state with a built-in plateau.

## Heuristic, not claimed
That these constructions do not give an exponent above 2/3.

## Paper
`paper/sqg-gradient-growth/main.tex`, version 3 (23 pages, md5 21b2a50e3eb51f19a6d9735418e26d26 at the time of this record), contains Theorems 1 and 2 with the constructor's proof; both paper audits: ACCEPT WITH FIXES, all fixes applied there. Final since 22 December 2026, 13:41 PT.

## Open
The true growth of G(M); whether G is bounded by a power of M.

Recorded on the sheet N165 (partial) at 13:40 PT, 22 December 2026.
