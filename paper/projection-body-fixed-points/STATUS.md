# STATUS — paper/projection-body-fixed-points

Status: **Version 1: draft (awaiting paper audits)** (2026-12-09, 23:25 UTC; `main.tex` md5 66084da6eb492b5094b649f8f61f7381,
`main.pdf` md5 f38137b70fe1b876e9b4779a9a6a8924, **15 pp.**). Not committed: the writer ran no git commands that write.

- Title: *Fixed points of the projection body operator in R³: prisms, mixed configurations and bodies of revolution*
- Problem: N108, fixed points of the projection body operator ([FNRZ11, §1]; [FNRZ10, §1]), read as (FP) ΠK = TK and
  (P2) Π²K = cK. **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`). The paper proves Theorem A (structure in
  R³ with finitely many atoms, sharpened: strictly convex, prism, or mixed type 𝒞ₙ (n ≥ 2) / 𝒫ₙ (n ≥ 3)), Theorem B (no
  Z+C, Z+I, Z+C+I solves (P2)), Theorem C (bodies of revolution: cylinder or strictly convex; normal form T = diag(aU, b)) and
  Proposition D (cylinder linearization L, √2 ≤ r(L) ≤ π/2). Known in substance and credited: (FP) ⇒ (P2), the product formula
  and family, Weil's theorem with the matroid write-up of its proof. Open (§7): Lemma S, Lemma M, infinitely many atoms, the
  converse (P2) ⇒ (FP), the classification (Conjecture 1.3).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." No affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, URLs and absolute paths finds only
  the acknowledgment line (and `@` as the matrix product in Python).

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `targets/projection-body-fixed-points/AUDIT.md` | `c98f0dd2b321b68b6fa7abe9d7497879` | coordinator's verdict: scope, tags, list of fixes |
| `targets/projection-body-fixed-points/NOTE.md` | `7030ddaad33aea4c48afe6b67c45facb` | problem statement, readings (FP)/(P2), literature |
| `targets/projection-body-fixed-points/constructor_A.md` | `646f15fc0b459a4514bd182646370220` | original write-up (all results) |
| `targets/projection-body-fixed-points/audit_hostile_A.md` | `edd70fc09cb0d021eec75d13eb2d9d10` | hostile audit; every fix applied (table below) |
| `targets/projection-body-fixed-points/blind_reconstruction_A.md` | `543f787d657c31432d02d78be1c8c726` | blind reconstruction; adopted arguments (below) |
| `targets/projection-body-fixed-points/blind_statements_A.md` | `b7011965b545aed4b8ac9d624a33000a` | statements R1–R7 given to the blind pass |
| `problems/N108-fixed-points-of-the-projection-body-operator/problem.tex` | `9f52c35f73a9b9d544a2bfa8632d8c1b` | problem source |
| `data/src/P068/main.tex` | `2d20cfe074ad76f579cb3e3bc04b370d` | FNRZ10 preprint source (quotation, §1) |
| `data/pdf/P076.txt` | `8dbf2544417ba52286e1eea5fca6b66c` | FNRZ11 published text (quotation, §1; its refs [2],[6],[12] = Gar95, Kol05, Wei71) |
| `paper/central-section-perimeters/main.tex` | `3df6f5019e1f845581e63ec0bb321f58` | house style |
| `paper/bonnesen-sections/main.tex` | `bbd9a1f00c70bd89150ef835094033e5` | house style |
| `code_A/`, `code_hostile_A/`, `code_blind_A/` | per file, see Code | scripts copied into `code/` |

Bibliographic data: Crossref queries (`/tmp/crq.py`, outside the repository) for Sar15, Iva18, Gre70, Her73, BK68, Mot51, KM58,
Wei71, BL88, BM90. FNRZ10, FNRZ11, MSY25, Sch87, SZ17 and Gar95 as in `paper/intersection-twisted`; Gar06, Gar26 and Sch14 as in
`paper/bonnesen-sections`. The arXiv numbers of MS26 (NOTE) and OMS21 (hostile m10) come from the sources. dBE48, Pet71 and
Kol05 are from memory (flagged).

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `66084da6eb492b5094b649f8f61f7381` | amsart, house style |
| `main.pdf` | `f38137b70fe1b876e9b4779a9a6a8924` | **15 pages** |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 4 JSON outputs; no `.out`, no `__pycache__` |

- Build: pdfTeX (TeX Live, Debian), **four passes** in `/tmp/pbfp-build`; only `main.pdf` copied back. No LaTeX warnings, no
  undefined references or citations, no multiply defined labels, **no overfull boxes** (two of 13pt and 24pt in the first build
  were fixed), no underfull boxes.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject, Keywords empty.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction (`blind_reconstruction_A.md`, "R").

| paper | content | C | R | status in paper |
|---|---|---|---|---|
| Conj. 1.3 | C3 / Cd | Conj. C3, Cd (NOTE) | — | conjecture, formulated here |
| Thm A | structure, n = 1 excluded | Thm 3.3 + Cor. 3.6 | R6, sharpened by R4 | new as far as we can tell |
| Thm B | no Z+C, Z+I, Z+C+I | Thm 3.5 | R4, Lemmas 4.1–4.4 | new; proof = R's face-normal comparison |
| Thm C | revolution: cylinder or strictly convex; normal form | Thm 4.1, §4 normal form | R5 | new |
| Prop. D = Prop. 5.5 | cylinder linearization, √2 ≤ r(L) ≤ π/2 | Prop. 4.2 | R7 (explicit L) | new |
| Lemma 2.3 | faces of zonoids | §0 (Z5) | — | standard |
| Prop. 2.5 | generating measure of ΠZ(μ) in R³ | §0, Lemma 3.1 setup | — | standard computation |
| Lemma 2.6 | rules (a)–(c) for μ∧μ′ | inside Lemma 3.1, Thm 3.5 | inside Lemmas 4.2–4.4 | written for the paper |
| Prop. 3.1 | (FP) ⇒ (P2), c = \|ΠK\|/\|K\| | Prop. 1.5 | R1 | known in substance (m9) |
| Prop. 3.2, Cor. 3.3 | product formula, prisms | Prop. 1.1, Cor. 1.2 | R2 | known in substance |
| Prop. 3.4, Cor. 3.5 | products of solutions, known family | Prop. 1.3, Cor. 1.4 | R2 | known in substance; m1 applied |
| Lemma 3.6, Thm 3.7, Rem. 3.8 | zonotope generators; Weil; R³ case | Lemma 2.1, Thm 2.2 | R3, Lemmas 3.1–3.2 | Weil's theorem; proof known in substance (S1) |
| Def. 4.1, Lemma 4.2 | decomposition; structure of ν | Lemma 3.1 | R6 | m2 applied |
| Lemma 4.3 | T⋆ preserves decomposition, \|A\| = \|R\| | Lemma 3.2 | R6 | |
| Thm 4.4 | structure with n = 1 types | Thm 3.3 | R6 | m5 applied |
| Rem. 4.5 | self-duality of the mixed types | §3, remark after Thm 3.3 | — | |
| Lemma 4.6 | projection lemma | — | Lemma 4.4 | from R |
| Lemma 4.7 | face lemma (generating-measure form) | Thm 3.5 proof | Lemmas 4.1–4.3 | ‡ |
| (4.8), §4.4 | proof of Thm B, Cases A, B, Z+I | Thm 3.5 | R4 (B1)–(B5) | Case B bookkeeping ‡ |
| Rem. 4.9 | ball + disc check | — | `revolution_R4_check.py` | numerical |
| Lemma 5.1 | invariant generating measures | Thm 4.1 proof | R5 | |
| Prop. 5.2 | normal form T = diag(aU, b) | §4 normal form | R5 | m6 applied (both steps) |
| (5.3) | reduced equation, kernel k(ψ, θ) | (⋆) of §4 | R5 | |
| (5.4), Prop. 5.5 | L, L*1 bounds, two-cycle | Prop. 4.2 | R7 | m8 applied |
| §6.1–6.3 | numerics | §6 | R3, R7 numerics | numerical; m7 applied |
| Rem. 6.1 | cube first variation | §5 | — | [formal]; M1 applied |
| Lemma S, Lemma M | open | §8 | — | open |

## Hostile fixes (`audit_hostile_A.md`)

| fix | item | where applied |
|---|---|---|
| S1 | Thm 2.2 proof known in substance: Weil counts facets (Bourgain–Lindenstrauss §1(v)); matroid phrasing is a repackaging | §1.2, §1.5, Thm 3.7 and its proof |
| M1 | §5 tag "[formal]" only; first-variation sub-claim false for general μ₁ | Rem. 6.1: tag [formal]; E₃ statement given only for μ₁ᶜ carried by E₁∪E₂∪E₃, with the false general claim named |
| m1 | Cor. 1.4: centred factors; (FP)/(P2) classes separately; balls | Cor. 3.5, Prop. 3.4 |
| m2 | Lemma 3.1(2): condition μ(S²∖(U_z∪{±z})) > 0; Fubini for non-rich circles | Lemma 4.2(2) statement and proof |
| m3 | citations: Greene (modular equality), Heron (equality structure), Basterfield–Kelly, Motzkin T_d, Dilworth | §3.3 facts (i), (ii), refs Gre70, Her73, BK68, Mot51 (Dilworth not cited separately) |
| m4 | polytope ⇒ zonotope step | proof of Thm 3.7 |
| m5 | de Bruijn–Erdős: near-pencil **or projective plane**; latter excluded over R | Rem. 3.8, proof of Thm 4.4 |
| m6 | normal form: identity component; O(2)×{±1} ⊂ Sym(K) | proof of Prop. 5.2 |
| m7 | two misreported numbers: ball error ≤ 7·10⁻⁴ (not 3·10⁻⁴); 10 of 13 runs at the floor, three still decreasing | §6.2, with the original numbers named; first polar cell (7.60 vs 2π) mentioned |
| m8 | "no genuine eigenvector" → "nature of the top of the spectrum not settled"; max L*²1 = 2.128 > 2 | after Prop. 5.5, §6.3 |
| m9 | (FP) ⇒ (P2) known in substance | §1.5 |
| m10 | OMS21 is arXiv:2104.11552 | bibliography |
| m11 | (P2) solution = equality case of class reduction = 2-periodic point modulo homotheties | §1.2 |

Blind items adopted: face-normal comparison (Thm B, hence Thm C); normal form T = diag(aU, b); Thm B excludes the one-atom
configurations (sharpened Thm A); explicit L with r(L) = √2 numerically; Greene-modularity route mentioned in Rem. 3.8.

## Code (`code/`; all rerun for this paper, outputs reproduced exactly)

Reruns in `/tmp/pbfp-run` (`nice -n 10`, 2 threads): JSON outputs identical to `code_A/` (0 differences), blind `.txt`
identical to `code_blind_A/`, hostile outputs identical to `code_hostile_A/*.out` except the `time` lines appended there.
Total run time about 4.5 minutes (longest: `R7_two_step_long.py` 88 s, `R7_operator.py` 79 s).

| script (source) | md5 | output (md5) |
|---|---|---|
| `writer_checks.py` (this paper) | `e5e56861c1d51abceff808900dc01a5a` | `writer_checks.txt` (`579839fe03e43bad145333585d9f1e07`) |
| `rev_zonoid.py` (C; module, no output) | `bb0c126df5199007f117c96ba050bea9` | — |
| `test_rev.py` (C) | `0f3608698d4dee66acc8a5304d6094aa` | `test_rev.txt` (`09ddb1a85e0f7ff50f14550832551acf`) |
| `rev_iterate.py` (C) | `156f770813cb19f1f9d82184af35e87f` | `rev_iterate.txt` (`efcff27738fd13a66197c6a5527b8264`), `rev_iterate.json` (`538238cf94ba7ca6cda6688661f12d27`) |
| `rev_newton.py` (C) | `1067278ede69a14a60a7e277f89a61b1` | `rev_newton.txt` (`bf9f972a62362df20a1f0b890ff52f99`), `rev_newton.json` (`76e777df5903c18c31ecef4f9f6ebf23`) |
| `cyl_linear.py` (C) | `4b2b934d73df781dfb17b99e956f51f8` | `cyl_linear.txt` (`9f744a794109b7119a2569df699b6531`), `cyl_linear.json` (`6ae193bcab9c557d8a7ab47388a8460c`) |
| `zonotope_checks.py` (C) | `200b9595bc159273cdc1debc7ebe72e2` | `zonotope_checks.txt` (`d9db863439619050f0af0c9404fed284`), `zonotope_checks.json` (`95cb32b0f51c8f79e2a205db2426b1df`) |
| `zonotope_audit.py` (hostile) | `fd2e7774e854deee53e07d3c40029c15` | `zonotope_audit.txt` (`307623577ca18a2385e3860c027f921e`) |
| `adjoint_L.py` (hostile) | `79d2417091f07f0a741f435cdc07e502` | `adjoint_L.txt` (`258feb40e82f8cf63b4f235c7308a296`) |
| `cyl_linear_rerun.py` (hostile; import path changed from an absolute path to the script's directory) | `ef19850d72c7ecbab5b0035eece6c566` | `cyl_linear_rerun.txt` (`27870b87bc310b51cde4373459a93737`) |
| `blind_zonotope_checks.py` (blind `zonotope_checks.py`, renamed) | `80eacc956ec56e98ce37646d3cd641c8` | `blind_zonotope_checks.txt` (`3e9b9bfcc2e4433367be5f7253ff2c90`) |
| `R7_operator.py` (blind) | `bc642f91b1f2a29af5321cff656b075d` | `R7_operator.txt` (`0998789184fb432e8a1b53d3e656d0a3`) |
| `R7_two_step.py` (blind) | `4cfbd3438135b19f8688cd5a1559fe24` | `R7_two_step.txt` (`f88b0f4a7ce344e5b7a7230b556b0eb0`) |
| `R7_two_step_long.py` (blind) | `bebfac6b834df78831b5594aa27be4d6` | `R7_two_step_long.txt` (`7ad2a704cfb60e4b54f91c486bd5a3d9`) |
| `revolution_R4_check.py` (blind) | `38f6d0bd50306b45d1d5e4dee630c4e6` | `revolution_R4_check.txt` (`ec44950540583e1278a08e53f64db799`) |

`code_A/README.md` (which contains the two misreported numbers) was not copied.

## Flagged items

1. **Not seen:** Weil's paper [Wei71] (method described from [BL88, §1] and [SZ17, §1], [MSY25, §9.2]); the Chen–Feng–Li–Xi–Xu
   proof of Petty's conjecture for d = 3 (cited only as reported in [Gar26], no bibitem); Heron [Her73] checked from its
   abstract by the hostile audit, not by the writer.
2. **Locators not checked against the books:** [Gar06, Chapter 4] (Cauchy formula, (1.2)); [Sch14, §1.7, §3.5] (faces,
   zonoids); [Sch14, p. 570] (class reduction, from the intersection-twisted paper); Problem 4.4 of [Gar06] (taken from
   NOTE/[Gar26]; the paper says only that [Gar26] reports on the question under that number).
3. **Bibliographic data from memory, not checked online:** [dBE48] (Indag. Math. 10 (1948) 421–423), [Pet71] (Oklahoma 1971,
   26–41), [Kol05] (series number 116), [Gar95] (place New York as in FNRZ11).
4. **Quotation:** the FNRZ paragraph is quoted from the published text (`data/pdf/P076.txt`) with references renamed; the MSY
   phrase "very interesting" is taken from NOTE, not from the paper itself.
5. **‡ items (written for this paper, checked by neither pass):** Lemma 4.7 (face lemma in generating-measure form) and the
   bookkeeping of Case B in §4.4.
6. **Numerical only:** r(L) = √2; "only ellipsoids among strictly convex bodies of revolution" (N = 60, 120); Rem. 4.9. The
   numbers produced only by `writer_checks.py` (projection-lemma check, Gauss–Legendre adjoint iteration, Richardson values
   1.41442 and 1.41424) were not seen by either pass.
7. **Formal only:** Remark 6.1 (cube).
8. No result about fixed points with infinitely many atoms; Lemma S and Lemma M remain open.

## Page count

15 pages (`main.pdf`, md5 `f38137b70fe1b876e9b4779a9a6a8924`).
