Curated by Paata Ivanisvili

# STATUS: paper/busemann-petty-5-certificates

Status: draft, waiting for the checks (draft 1, before the paper audits)

- Title: *The fifth Busemann–Petty problem in dimensions five to eight*. Problem N112. 12 pages, 18 references. Version of 22 December 2026, @@TIME@@ PT.
- Target: `targets/busemann-petty-5-linear/`, parts A2 (n = 6) and A3 (n = 5, 7, 8).
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | @@TEX@@ |
| `main.pdf` | @@PDF@@ (changes with every build) |
| source `constructor_A2.md` | audited ee9d4c6e8a2413e950cd8a688840c312; with errata d8e295d03024f42be03cdf0983ba3c28 |
| source `constructor_A3.md` | 24c481799e82734fc66de18c7af5d82f |
| `audit_hostile_A2.md`, `audit_hostile_A3.md` | 5a6a1658a3f0772726dc05f301ce2311, a4fb65a52a0c2c0e771282902f5c2174 |
| `blind_reconstruction_A2.md` (version of 15:25 PT) | 34da8e50412c5142f87518fd1d132159 |
| `code/certs_n5.txt`, `certs_n6.txt`, `certs_n7.txt`, `certs_n8.txt` | 3f18fb04f415495b63560bf715fd2ac5, 7a37746da1afc94260c4b0a2417413fc, d1f0f35e754067a34098eb956e3a01a5, 838b73b118aad952441340deb7618c83 |
| `code/verify.cpp`, `cover.py` | @@V@@, @@C@@ |
| `code/second_verify.py`, `second_cover.py` | @@SV@@, @@SC@@ |

## State of the checks

| n | hostile audit | blind reconstruction |
|---|---|---|
| 6 | VALID (A2), with own verifier and own covering | VALID, level 2, with own certificates (287 boxes) and own programs |
| 5, 7, 8 | VALID (A3), with own verifier and own covering | **running** (`blind_reconstruction_A3.md`) |

The paper must not be called finished before the blind reconstruction of A3 has a verdict.

## Statements and sources

| paper | source | checks |
|---|---|---|
| Theorem 1 | Theorem 1 of A2, Theorem 1′ of A3 | see above |
| Lemma 2.1, Lemmas 2.2 and 2.3 | A2, Sections 1 and 2 | audit VALID; proved in the blind report (Section 2) |
| Lemma 3.1 | A2, (3.1)–(3.3); A3, (2) | audit VALID; (2.5) of the blind report |
| Lemma 3.2 | A2, proof of Proposition 2; here with a proof by averaging over rotations instead of a reference to distributions | audit VALID; new wording of the proof |
| Proposition 3.3(a) | A2, Proposition 2 | audit VALID; blind VALID (level 1) |
| Proposition 3.3(b) | A3, Lemma 1 | audit VALID; blind A3 running |
| Lemma 3.5 | A2, Lemma 4.1 | audit VALID; (3.1) of the blind report |
| Propositions 4.1 and 4.2 | A3, Propositions 2 and 3 | audit VALID; blind A3 running |
| **Proposition 4.3** | **by the writer** | see "Points with fewer than two checks", 1 |
| Propositions 5.1 and 5.2 | A2, Section 7; A3, Section 4 | two pairs of programs |
| Remark 5.4, sentence on n = 4 | A3, Section 5, item 3 | numerical evidence of the constructor only, labelled so |

## One type of certificate for all dimensions

The paper uses only the certificates of A3. This covers n = 6 as follows.
- The 122 certificates of A2 with c₁ > 1 are certificates of A3 without terms ζ_j. They were only written in the format of A3 (the number −Z became Z).
- The two certificates of A2 near the ball (T¹ = 0, another condition (P′)) are replaced by two **new** certificates of the type of A3, for the same c₂ = 1.008 and slightly larger intervals [r, R]. They were found with `search3.py` of A3 (15:17 PT).
- The new list for n = 6 was verified with both verifiers and both covering programs: 124 of 124, everything covered.

## Points with fewer than two checks. The paper audits should look at them first.

1. **Proposition 4.3** (certificates near the ball exist for every n ≥ 3) and the sentences on the local theorem after it. The audit of A3 checked the infinitesimal version (its Section 5, item 1); the choice of the numbers is from there. The complete proof is by the writer. Test of the writer: with the explicit choice all conditions hold for n = 3, 4, 5, 6, 9, 20 (floating point). It is not used in the proof of Theorem 1.
2. **The two new certificates for n = 6** (see above): verified by both programs, run by the writer.
3. The description of the programs in Sections 5.2–5.6.

## Corrections of the audits that are included

- A2, fix 1 (the plane): the wrong remark is not in the paper. Fix 2: `cover.py` rounds the upper end of the range of v upwards. Fix 3: no reference to working files. Fix 4: "computer-assisted" stands in the abstract and directly after Theorem 1.
- A3, fix 1: the sentence "this works for every n ≥ 3" is replaced by Proposition 4.3. Fixes 2 and 3 as for A2.

## Programs

- `verify.cpp` is `code_A3/verify3.cpp`, `cover.py` is `code_A2/check_cover.py` (with the fix), `second_verify.py` is `code_audit_A3/verify_certs3.py` together with the functions of `code_audit_A2/verify_certs.py` that it uses, `second_cover.py` is `code_audit_A2/verify_cover.py`, `search.py` is `code_A3/search3.py`. Only comments and file names were changed.
- All programs were run again in `code/`. For n = 5, 7, 8 the outputs `verify_nN.txt` and `cover_nN.txt` are identical with those of the target; the second programs give the same numbers of boxes as in the audits.
- Third test (floating point, own code of the writer, from the formulas as printed in the paper, not in the folder): for all 630 sets of multipliers the matrices in (S) are positive definite for l ≤ 1200 and Ψ < 0 at 4000 random points (ρ, h, c) with many values of (y, z, s).

## How to add further dimensions

1. In `main.tex`: the macros `\dims`, `\dimwords`, `\nextdim` at the beginning, the title, Tables 1 and 2. Nothing else in the text depends on the list. In `code/README.txt`: title, list of N, running times.
2. The files `certs_nN.txt` and the outputs in `code/`.
3. *State of n = 9 and n = 10 (`code_A4/`, not frozen at 15:35 PT):* the program of A3 does **not** accept these certificates. They need the changed program `verify4.cpp` (one more choice of θ, θ′; for (S) only the end points of the interval for 1/λ_l are tested). This program accepts the lists for n = 5, …, 8 as well. The second verifier needs the same choice of θ, θ′ and, for n = 9, single degrees l beyond 400. If A4 is used, replace `verify.cpp` for all n and add in Section 5.2 the sentence that it is enough to test the two end points, because λ_l^{-1}M_l is an affine function of λ_l^{-1} for given ν_l. @@A4@@

## What a referee should check first

1. Proposition 4.1: that EΨ ≥ 0 uses the isotropic position (degree 2) and the normalization (degree 0), and the direction of all inequalities in (4.2).
2. Condition (P′) and the proof of Proposition 4.2.
3. Lemma 2.2, in particular the monotonicity, and its use for whole cells in Section 5.4.
4. (E2): Descartes' rule and the sign of C₁.
5. Section 5.2: the replacement of ν_l, ν_l², 1/λ_l by intervals for l > L.
6. Proposition 4.3.

## Literature

Taken from the companion papers `busemann-petty-8` and `busemann-petty-high-dimensions` (both final, bibliographic data checked there) and from the sheet N112. No new search for this draft; the searches of the constructor and of the audits (22 December 2026) found no other result for all bodies in a fixed dimension.
