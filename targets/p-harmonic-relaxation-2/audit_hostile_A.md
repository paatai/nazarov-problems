Curated by Paata Ivanisvili

# Hostile audit A — asynchronous ℓ^p-relaxation with boundary values (problem N218)

Audited files: `constructor_A.md`, md5 004eafcdafd86902dcff04953c4d1043 (Theorems 1–6); `constructor_A2.md`, md5 71ae8a512cd76dc30a86b489b926ca4d (Theorems 7, 8). Statements also compared with `blind_statements_A.md`, md5 863ad5f8565ca569ebca92f778b97285. No reconstruction file and no `code_blind_*` folder was opened. Code: `code_audit_A/`.

**DRAFT OF THE FINAL VERSION (22:50 PT, 21 December 2026); Section 6 is still being filled in.**

---

## 1. Verdicts

| claim | verdict | remark |
|---|---|---|
| Lemma 1 (counting; p ≠ 3 and p = 3) | VALID | re-derived with all exponents and the constant 640 |
| Lemma 2 (sup-norm stability, p ≥ 2; the core) | VALID | re-derived; every inequality also tested numerically |
| Lemma 3 (stability, 1 < p < 2) | VALID | re-derived |
| Lemmas 4, 5, 6, Proposition 7 | VALID | re-derived; the order of the constants is correct |
| **Theorem 1, Theorem 1′** (p ≥ 2; the conjecture) | **VALID** | no fix in statement or proof |
| **Theorem 2** (1 < p < 2, upper bound) | **VALID** | – |
| **Theorem 3** (joint lower bound, p ≥ 2, every ε ∈ (0,1)) | **VALID** | one constant for all ε; n ≥ n_p |
| **Theorem 4(a)** (p = 2: C n(t_B log(1/ε) + log n)) | **VALID** | no other check so far; derived twice, see Section 4 |
| **Theorem 4(b)** | **VALID** | for every graph, also when t_B = 1 |
| **Theorem 5** (arbitrary order) | **VALID WITH FIXES** | the range 0 < ε ≤ 1/2 is missing in the statement (fix 1) |
| **Theorem 6** (consensus without log n) | **VALID** | – |
| **Theorem 7** (`constructor_A2.md`; 1 < p < 2, every order) | **VALID** | – |
| **Theorem 8** (`constructor_A2.md`; zero data, every order) | **VALID** | – |
| Section 15 (match with the question) | VALID WITH FIXES | fix 2 |
| Section 18 (sheet text) | VALID WITH FIXES | fixes 3–6; accepted text in Section 8 |
| Novelty | new as far as I can tell (Theorems 1, 1′, 3, 4(a), 5, 6 for p ≠ 2, 8); Theorem 2 new in the interior count; Theorem 7 known, new proof | Section 7 |

I found no error in any proof. All fixes concern a missing range, one incorrect remark on the source, and the wording of the sheet.
