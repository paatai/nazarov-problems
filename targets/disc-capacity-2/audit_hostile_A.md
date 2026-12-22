Curated by Paata Ivanisvili

# Hostile audit A: `targets/disc-capacity-2/constructor_A.md` (problem N147)

Audited file: md5 91fbe9fbcfd90de0231205a99a82ad4a. Started Monday 21 December 2026, 22:23 PT. No `blind_*` file of the target was read.
(DRAFT, early save; numerics still running.)

Notation of the report: Lambda = log(1/cap E), l = log(1/R), c' = c + R/delta, C_0 = log(175/2), A_t = {z in D : u(z) <= -t}, R_* in (e^{-Lambda}, 1] with R_*(Lambda - log(1/R_*)) = delta.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 0-4, Proposition 5 | VALID |
| Theorem 1 | VALID |
| Theorem 2, with the consequence (c+eps) | VALID |
| Theorem 3(a) | VALID |
| Theorem 3(b), with "Consequences" (exponent 1-c optimal, no bound k(c)(cap E)^c for fixed delta) | VALID |
| "sharp for every pair (delta, cap E)" (Status paragraph; Section 8) | FALSE as worded; fix F1 |
| Section 7, item 4, last clause | FALSE; fix F2 (not used anywhere) |
| Overall | **VALID WITH FIXES** (wording only; no step of a proof changes) |

I found no gap in any proof.
