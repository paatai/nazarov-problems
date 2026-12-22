Curated by Paata Ivanisvili

# AUDIT — target `fiid-three-colouring` (N193; 21 December 2026, PT)

**Problem.** N193: the least number χ_IID(T_d) of colours of a factor-of-IID proper colouring of the d-regular tree (Lyons–Nazarov 2009, Section 5).
**Claims.** Theorem 1: χ_IID(T_4) = χ^Γ_IID(T_4) = 3 for every group Γ that acts simply transitively on the vertices (R. Thornton, arXiv:2402.02575, Problem 4.1). Theorem 2: approximate Γ-FIID proper k-colourings of T_d force k(1−1/k)^{d/2} ≥ 1. Theorem 3: χ_IID(T_6) = 4 and χ_IID(T_5) ≤ 4.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 9275f6de307c0b1a5c7dd49f7dcedb2b (audited version); 0c404de87c9f95dfb927f045b95a6f54 (now) | the only change is the appended section "Errata after the audit" (F1–F4) |
| `audit_hostile_A.md` | 232145102756582d598dd95752ac890f | hostile audit |
| `blind_statements_A.md` | e7b9f1504986daf1e5f3665898c7e3f8 | the statements given to the blind reader |
| `blind_reconstruction_A.md` | bbc3b04b8f8caa24325821209e79f0cc | blind reconstruction, level 1 |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | certificates and tests |

## Verdict: VERIFIED
- **Hostile audit A** (22:50 PT): Theorems 1 and 3, Lemmas 1–4, Proposition 5, Lemma 6 and the certificate VALID; Proposition 7 VALID with one missing sentence (F3); Theorem 2 VALID, but known in substance (F2); sheet text with fixes (F1, F2). The finite certificate was confirmed by an independent program in interval arithmetic and, for (d,k) = (4,3), by the closed form of Shi and Wormald; all deterministic statements passed a brute-force test on 274,000 random trees.
- **Blind reconstruction A, level 1** (bc-fa77bd0e; 22:39 PT): Theorems 1–3 VALID, no correction. The proof is different and shorter: one uniformly random order of all vertices, a closed equation x = (1−t)g(x) for the probability that a vertex is uncoloured, and the criterion xg′(x) < g(x) on (0,1], which is a polynomial inequality that can be checked by hand for (4,3), (5,4), (6,4). Theorem 2 is proved by a first moment count on random permutation graphs.
- **Reading by the recorder** (22:55 PT; the recorder is the author of the hostile audit): the blind proof was checked line by line (Sections 1–5), and the polynomial identities of its Section 3 with a computer algebra system. No objection. The sheet gives this proof in brief and mentions the first one.

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | the asymptotic constant is known (Rahman–Virág, Bernshteyn), so it is not open | errata; sheet |
| F2 | credit: Molloy–Reed (in Shi–Wormald II, Theorem 1.3) and Aronesty (arXiv:2612.08173) for the lower bound; Bowen, Rahman–Virág, Backhausz–Szegedy for the entropy inequality; Shi–Wormald I, (4.21)–(4.22), for the linear system; Achlioptas–Moore for the greedy rule | errata; sheet |
| F3 | Proposition 7(b): the path stays in [0,1]^𝒯 | errata |
| F4 | rounding in `certificate.out` | errata |

## Known, new, open
- **Known:** the lower bounds; χ_IID(T_3) = 3; approximate 3-colourings of T_4, approximate 4-colourings and exact 5-colourings of T_6 (Thornton); the values for random regular graphs (Shi–Wormald); χ_IID(T_d) = (1+o(1))d/ln d.
- **New as far as we can tell:** exact FIID 3-colourings of T_4 and exact FIID 4-colourings of T_5 and T_6. This answers Thornton's Problem 4.1 and, with Bowen's theorem on weak isomorphism of Bernoulli shifts, Problem 1.1 of the AIM problem list "Descriptive graph theory" (measurable chromatic number of the shift of F₂ on 2^{F₂}: it is 3).
- **Open:** whether χ_IID(T_5) is 3 or 4; the exact values for d ≥ 7.
- **In its check, not on the sheet:** χ_IID(T_d) ∈ {4,5} for 7 ≤ d ≤ 9 and χ_IID(T_d) ∈ {5,6} for 10 ≤ d ≤ 13 (`audit_hostile_A.md`, A4; report `audit_extension_B.md` expected).

Recorded on the sheet N193 (partial) at 22:58 PT, 21 December 2026.
