Curated by Paata Ivanisvili

# AUDIT — target `density-zero-spectrum-3` (N161; 22 December 2026, PT)

**Question.** F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum* (arXiv:1701.09114; 2018), Remark at the end of Section 2: can the spectrum Q of a nonzero F ∈ L²(ℝ) that vanishes off a set of finite measure have *uniform* density zero, that is, sup_x|Q∩(x−R,x+R)|/(2R) → 0?

## Verdict (22 December 2026, 06:09 PT): VERIFIED — solved, the answer is **yes**
**Theorem 1′.** For every ω : (0,∞) → (0,∞) with ω(R) → ∞ there are a real-valued F ∈ L¹(ℝ)∩C₀(ℝ), F ≢ 0, that vanishes off a set of finite measure, and R₀ such that |spec F∩(x−R,x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R₀. For given ε, X > 0 one can also have |{F ≠ 0}| < ε and spec F∩(−X,X) = ∅.
- With ω(R) = √R this answers the question as it is posed (Theorem 1). Best possible: ω cannot be bounded (Benedicks 1985).
- **Not an indicator function.** For F = 1_S the question of uniform density, and even D*(spec 1_S) < 1, stays **open**.

The literature status stays STILL OPEN; the status of the project changes from partial to **solved**.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | f6318f021dd425e08c7101a9f5a1877b (audited), ade56f80fe65ddbc37523fc101e0a694 (now) | first proof (pulse trains), Theorem 1; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | dbff49b7fb04176da965d45393de49c7 | hostile audit of the first proof |
| `blind_statements_A.md` | 8f116a013612421a2402ba52943b403d | Theorem 1, given to reconstruction A |
| `blind_reconstruction_A.md` | a9a6df81a8eb49b9e12fdcd86b668825 | reconstruction A (level 1): second proof (tree), and Theorem 1′ |
| `audit_hostile_B.md` | c3ac564dec99168a5167a573265660fc | hostile audit of the second proof and of Theorem 1′ |
| `blind_statements_B.md` | f58fde78bd4faad7eaded487dc4b4f88 | Theorem 1′, given to reconstruction B |
| `blind_reconstruction_B.md` | b01175956c6187aef114caaa6e9b5d5f | reconstruction B (level 1): third proof |

`code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`: numerical tests; no proof uses them. **Not part of this record:** `constructor_A2*.md`, `blind_*_A2.md` and `NOTE_indicators.md` (indicator functions), which are still in checks.

## Checks
- **Hostile audit A** (05:18–05:49 PT). Theorem 1 with the first proof: VALID; four small fixes (a factor 2, one missing reason, wording).
- **Blind reconstruction A** (level 1; first complete proof 05:26 PT, final 05:41 PT). Theorem 1 VALID with another proof. New: Theorem 1′.
- **Hostile audit B** (05:49–06:03 PT). The second proof and Theorem 1′: VALID, no correction. Credits to be added (B1).
- **Blind reconstruction B** (level 1, Theorem 1′ from the statement alone; 05:30–05:56 PT). VALID, third proof; also the exact condition for a prescribed R₀ (its Section 6.1).
- **Third reading of reconstruction B** by the recorder, who is the author of both hostile audits and opened it after the second verdict was saved: read line by line, Section 6.1 included; correct.

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1 (uniform density zero, real values, gap) | A: VALID | A: VALID | contained in the theorem |
| Theorem 1′ | B: VALID | B: VALID | theorem with proof |
| ω cannot be bounded | B: VALID | A and B: VALID | yes |
| Given ε and X; prescribed R₀ | third reading: VALID | B: proved | theorem; Remark (c) |

**The proof on the sheet** is a short version written by the recorder. It takes the tree and the order of the choices from the second proof, and the quasi-norm Σ|c|^{1/4} for the sizes from the third. Every step is a step of one of the two checked texts, but this arrangement itself has not yet been read by a second person.

## Fixes
F1–F4 of audit A and the credits of audit B are listed as errata at the end of `constructor_A.md` and respected on the sheet.

## Known and new
- **New as far as we can tell:** Theorem 1′ and Theorem 1. No earlier example with uniform density zero was found, neither on ℝ nor on the circle.
- **Known:** the case x = 0, even with indicator functions (Nazarov–Olevskii). ω cannot be bounded (Benedicks 1985; Amrein–Berthier 1977). The single step, a product with a polynomial q(λt) of mean value 1, and separate frequencies for single pieces: Men'shov's correction method (Olevskii 1985, Section 1). Correction theorems with sparse spectrum (Arutyunyan 1984; Kislyakov; Ivanisvili–Kislyakov 2010; Kislyakov 2019 for ℝⁿ): the prescribed set contains arbitrarily long intervals. A separate frequency for each piece of bounded bandwidth, for approximation in L^p with p < 1: Aleksandrov 2008, Theorem 5.12. Almost everywhere convergent series with almost lacunary spectrum: Kozma–Olevskii 2001. Trains of short intervals at the integers: Kargaev–Volberg 1992.
- Searches of 22 December 2026 by three readers: arXiv, Crossref, OpenAlex, Semantic Scholar, zbMATH, web, preprint servers; all works that cite the source.

## Open
(1) Indicator functions. (2) Whether the spectrum can lie in Λ+[−W,W] for a Riesz skeleton Λ (Problem 1 of `paper/density-zero-spectrum`).

## Outdated statements (not changed)
`paper/density-zero-spectrum/main.tex`: l. 53 (abstract, "We do not answer this question"), l. 144 and l. 799 ("remains open, and our results are partial"), l. 811 ("A positive answer for one such skeleton answers Question …"; the implication is correct, but the question is now answered). Its theorems and its Problems 1, 1′ and 3 are not affected. `targets/density-zero-spectrum/NOTE.md` and `AUDIT.md` (state of 9 December 2026).

## Recorded
22 December 2026, 06:09 PT: sheet N161, index entry `/tmp/coord/yaml/N161.yaml`, `/tmp/coord/log/N161.md`, `/tmp/coord/progress/N161.md`, `catalog/openness/E2_approx_fourier.md` (one line).
