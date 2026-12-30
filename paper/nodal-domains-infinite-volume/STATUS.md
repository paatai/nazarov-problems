Curated by Paata Ivanisvili

# STATUS — paper/nodal-domains-infinite-volume

Status: DRAFT, paper audit pending

- Title: "Nodal domains of infinite volume and slowly decaying volume tails for stationary Gaussian fields". Version 1.0, Tuesday 29 December 2026, 21:28 PT. 11 pages, 17 references, `amsart`.
- Problem N093 (Nazarov–Sodin 2016, Section 1.1.3, p. 208). Target: `targets/nodal-domain-volume-literal`.
- **The random plane wave, and all planar fields with k → 0 and covariance of variable sign, stay open.** The abstract and Sections 1.1 and 1.4 say so.

| File | md5 |
|---|---|
| `main.tex` | 04cfc7fefdf6b0af82b340e45736a625 |
| `main.pdf` | b885e297ccdd50727b19121c146ee3bd |

`code/check_constants.py`: elementary numerical checks of the constants in Lemmas 3.3, 5.3, 5.4 and of the covariance in Section 8 (all passed, 29 December 2026). No proof depends on it.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

## Sources

| Source | md5 | Used for |
|---|---|---|
| `targets/nodal-domain-volume-literal/constructor_S.md` | 820257ece4978c0ed4fad9898e5ee92d | statements; idea of all constructions |
| `n093_blind_reconstruction.md` (level 1) | c880b7fb1e493de65c42518beb336791 | proofs of Theorems 1.1, 1.2 and 1.3 as printed in the paper |
| `n093_audit_hostile.md` | 815db96c1dfb16a387316d1fee936880 | credits, scope, Section 8 (first form of the counterexample) |

The proofs of the blind reconstruction were chosen, because they are shorter: Theorem 1.1 needs no monotonicity of ω and gives entire paths; in Theorem 1.2 a two-scale argument replaces the multi-scale argument of the constructor.

## New

Theorem 1.1 (every m ≥ 2, all conditions of the source: infinite volume with probability at least 1 − ε, no tail bound on the event of finite volume). Theorem 1.2 (planar isotropic fields with k ≥ 0, k → 0: arbitrarily slow tails). Proposition 1.4 (Theorem 2.2 of Alexander 1996 needs one more hypothesis). Theorem 1.3 is a consequence of a theorem of Duminil-Copin, Rivera, Rodriguez and Vanneuville and is credited to them.

## How often the statements were checked

- Theorems 1.1, 1.2, 1.3: constructor, hostile audit (VALID), blind reconstruction (level 1). The hostile audit read the constructor's proofs, not the proofs printed here. The printed proofs come from the blind reconstruction; the integrator checked them line by line while writing. **So the printed proof of Lemma 5.1 has had one author and one reader.**
- Proposition 1.4: found in the hostile audit, simplified by the integrator (the same person). **No second reader yet.**
- The integrator is the hostile auditor of the target.

## Points that a paper auditor should attack

1. Lemma 5.1: is it true that K does not depend on n? (Lemma 5.4: the order of the choices of K and n_0; the bound (n+2)^2 2^(−n/4).)
2. Lemma 5.4: independence of the very bad squares with D = 4 (neighbourhoods of size nr, both fields).
3. The proof of Lemma 5.1, Case 2: the claim that every large square that meets S' is very bad; the use of the boundary bumping theorem.
4. Section 6: the order of the choices. p_(j+1) depends on ℓ_0, …, ℓ_(j−1) only, and T_j is chosen before ℓ_j.
5. Lemma 4.2: the use of Alexander's Theorem 3.4 for isotropic fields only; Lemma 2.3 and the facts (i), (ii) on continua.
6. Proposition 1.4: every hypothesis of Alexander's Theorem 2.2, in the wording of the journal; the statement in Section 8 that the reflections repair the theorem.
7. Section 1.4: credits. Is there an older example of a planar field with (ρ1)–(ρ4) and an unbounded nodal domain?
