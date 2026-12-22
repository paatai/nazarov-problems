Curated by Paata Ivanisvili

# STATUS — paper/boundary-doubling-c1-domains

**Status: draft 1, before the paper audits; the results are under check** (hostile audit and blind reconstruction of both source reports). The draft must not be treated as verified until these checks are positive.

- Title: "The doubling index at the boundary of C^1 domains". 13 pages, `amsart`.
- Problem: N099 (P132-Q1), question of Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), remark after Lemma 4.
- Targets: `targets/lipschitz-cone-nodal-count` (Theorem 1), `targets/boundary-doubling-modulus` (Theorems 2 and 3, Corollary 4).

| File | md5 |
|---|---|
| `main.tex` | 6f7f62bf68118b79cb04641b54b60770 |
| `main.pdf` | 8fc321b93efa215621317839594289f0 |
| `targets/lipschitz-cone-nodal-count/constructor_A.md` | a2762fb7e256bba8d4102bc55e63f142 |
| `targets/boundary-doubling-modulus/constructor_A.md` | abb15fa3b56afed4377c9df06dea3ca3 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no overfull boxes. Auxiliary files removed.

## Map

| Paper | Source |
|---|---|
| Theorem 1, Sections 2-5 | `lipschitz-cone-nodal-count/constructor_A.md` §§1-6 (with the clarifications of `constructor_A2.md`) |
| Theorems 2, 3, Corollary 4, Section 6 | `boundary-doubling-modulus/constructor_A.md` §§1-4 |
| Remarks in Section 7 | `constructor_A.md` §7, `constructor_A2.md` items 7-9 |

## Points a referee should check first

1. Lemma 3.1 (step lemma): Steps 4 (Green's identity, Hadamard's formula), 5 (Brouwer) and 6 (change of h on all balls).
2. Lemma 4.3 (one stage), second phase: domination by X' right after the creation step.
3. Lemma 6.5, Step 3: the multiplier estimate, uniform in k.
4. If only one of the two source reports is confirmed, the other part has to be removed; Sections 2-5 and Section 6 are independent of each other.

## Bibliography

Data checked against Crossref on 22 December 2026, except Plis 1963 (not in Crossref; data as usually quoted).
