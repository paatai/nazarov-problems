# STATUS — paper/projection-body-fixed-points

Status: **FINAL (version 1, revision 1; 2026-12-09 16:14 PT). Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)").** Paper 94.

Earlier status: Version 1, revision 1 (2026-12-10, 00:10 UTC): every required fix of both paper audits applied; awaiting confirmation. `main.tex` md5 5551037452e18bcca0cd0db5039bd6e1, `main.pdf` md5 f791835ed3fde7cadfbf6013cde389e3, **15 pp.**
Audit 1 (`AUDIT_paper_1.md`, F1–F6) and audit 2 (`AUDIT_paper_2.md`, F1–F8) both returned PASS WITH FIXES on version 1.
History: Version 1: draft (2026-12-09, 23:25 UTC; `main.tex` md5 66084da6eb492b5094b649f8f61f7381, `main.pdf` md5
f38137b70fe1b876e9b4779a9a6a8924, 15 pp.). Not committed: the writer ran no git commands that write, and did not edit the audit
files or `code_audit1/`, `code_audit2/`.

- Title: *Fixed points of the projection body operator in R³: prisms, mixed configurations and bodies of revolution*
- Problem: N108, fixed points of the projection body operator ([FNRZ11, §1]; [FNRZ10, §1]), read as (FP) ΠK = TK and
  (P2) Π²K = cK. **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`). The paper proves the following.
  - Theorem A: the structure in R³ when the generating measure has finitely many atoms. K is strictly convex, a prism, or of
    mixed type 𝒞ₙ (n ≥ 2; the other circles pass through a common atom) or 𝒫ₙ (n ≥ 3).
  - Theorem B: no Z+C, Z+I or Z+C+I solves (P2).
  - Theorem C: a body of revolution is a cylinder or strictly convex, with normal form T = diag(aU, b).
  - Proposition D: the cylinder linearization L has √2 ≤ r(L) ≤ π/2.

  Credited: Weil's theorem is known. Known in substance: (FP) ⇒ (P2), the product formula and family, and the matroid proof of
  Weil's theorem. Open (§7): Lemma S, Lemma M, infinitely many atoms, the converse (P2) ⇒ (FP), and the classification
  (Conjecture 1.3).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`, both unchanged.
  The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or
  e-mail addresses.

## Revision 1: fixes from the paper audits

Line numbers refer to the revised `main.tex`. "As written" means the auditor's replacement text was used verbatim.

| audit | item | location | done |
|---|---|---|---|
| 1 | F1: abstract, "zonoid" → "nonzero zonoid" (Z = {0} gives a prism, which solves (P2)) | l. 60, abstract | yes, as written |
| 1 | F2(a): Theorem A (𝒞ₙ), "pass through one common atom" | l. 115, Theorem A | yes, as written |
| 1 | F2(b): proof of Thm 4.4, z_*^⊥ = TL ∈ T𝓛_c(μ) = 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ)}, so z_* is an atom | l. 370, proof of Thm 4.4 | yes, as written; checked (see below) |
| 1 | F3: Prop. D, "Numerically r(L) = √2" moved out of the statement and labelled [numerical]; upper bound not proved | l. 136, after Prop. D | yes, as written |
| 1 + 2 | audit 1 F4 = audit 2 F7: max L*²1 ≈ 2.128 > 2 labelled [numerical] | l. 515, §5.3 | yes, merged: audit 2's text (≈ and the label). Audit 1's extra word "numerically" is dropped as redundant with the label |
| 1 (+ 2) | audit 1 F5 = audit 2 S1: "in our numerical experiments only ellipsoids were found … [numerical]" | l. 131, §1.4 | yes, as written |
| 1 | F6(a): "known or known in substance" | l. 139, §1.5 | yes, as written |
| 1 | F6(b): "Theorem 3.7 is known: it is Weil's theorem … Its matroid proof is known in substance: …" | l. 139, §1.5 | yes, as written |
| 2 | F1: [OMS21] near the ball: balls in place of ellipsoids, valuations intertwining rigid motions, Π not covered [OMS21, §1] | l. 92, §1.2 | yes, as written |
| 2 | F2: §7, "Only local results are known [SZ17, Iva18]; for other Minkowski valuations see [OMS21]" | l. 558, §7 | yes, as written |
| 2 | F3: Weil bodies are only the products whose factors are segments and centrally symmetric planar convex bodies | l. 139, §1.5 | yes, as written |
| 2 | F4: Basterfield–Kelly for incidence spaces | l. 289, §3.3 fact (i) | yes, as written (supersedes audit 1 S3) |
| 2 | F5: Gar06 dropped from the list of searched sources | l. 141, §1.5 | yes, as written. Gar06 is still cited for Chapter 4 and Problem 4.4 |
| 2 | F6: proof of Lemma 2.3, directional-derivative argument replaces "by approximation" | l. 175, proof of Lemma 2.3 | yes, as written; checked (see below) |
| 2 | F8: §8, exactness claim now excepts the timing line of `test_rev.txt` | l. 561, §8 | yes, as written. The file was not regenerated, because `test_rev.py` prints a wall-clock time that changes on every run |

Checks of the two fixes that touch proofs:
- **Audit 1 F2(b).** In the case μ_d ≠ 0 the proof has already shown R(μ) = 𝓛_c(μ) and 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ)}, the latter
  by Lemma 4.2(2). The atoms T𝒜(μ) of ν lie on the great circle TL. So TL = z_*^⊥ ∈ T𝓛_c(μ) = 𝓛_c(T⋆μ) (Lemma 4.3), and z_*
  is an atom. Remark 4.5 still holds for the sharpened type: the common atom of ν is the pole of L. Lemma M now refers to the
  sharpened (𝒞ₙ), which suffices together with Theorem A.
- **Audit 2 F6.** The difference quotients (|⟨u+tx,v⟩| − |⟨u,v⟩|)/t are bounded by |⟨x,v⟩| ≤ |x|, which is integrable for finite
  μ. Their limits are sgn⟨u,v⟩⟨x,v⟩ off u^⊥ and |⟨x,v⟩| on u^⊥. Dominated convergence then gives
  h′(u;x) = ⟨x,x_u⟩ + h_{Z(μ|u^⊥)}(x), and [Sch14, Thm 1.7.2] (h_{F(K,u)} = h′_K(u;·)) gives the face.

Optional suggestions applied:
- Audit 1 S5 = audit 2 S2: [Sch14, pp. 570–571] at both places (ll. 87, 225).
- Audit 1 S11 = audit 2 S5: [numerical] added in Remark 3.8 (l. 307).
- Audit 1 S8: the title of §3 is now "Known results and results known in substance", with the matching sentence in §1.6
  (ll. 216, 146). This keeps the title consistent with F6.

Optional suggestions not applied:
- Audit 1: S1, S2 (the CFLXX26 bibitem was not verified by the writer), S3 (superseded by audit 2 F4), S4, S6, S7, S9, S10, S12
  and S13.
- Audit 2: S3, S4, S6, S7, S8 and S9.

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `paper/projection-body-fixed-points/AUDIT_paper_1.md` | `92842710cbc23d3c9d171f0d0e0b4eba` | paper audit 1 (commit 9d00c21e); fixes F1–F6 |
| `paper/projection-body-fixed-points/AUDIT_paper_2.md` | `fa421e61d67e6cf4330b7ae463122626` | paper audit 2 (commit 9d00c21e); fixes F1–F8 |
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

Bibliographic data: Crossref queries for Sar15, Iva18, Gre70, Her73, BK68, Mot51, KM58, Wei71, BL88 and BM90 (`/tmp/crq.py`,
outside the repository).
- FNRZ10, FNRZ11, MSY25, Sch87, SZ17 and Gar95 are as in `paper/intersection-twisted`.
- Gar06, Gar26 and Sch14 are as in `paper/bonnesen-sections`.
- The arXiv numbers of MS26 (NOTE) and OMS21 (hostile m10) come from the sources.
- dBE48, Pet71 and Kol05 were written from memory; both paper audits confirmed them.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `5551037452e18bcca0cd0db5039bd6e1` | amsart, house style, 632 lines |
| `main.pdf` | `f791835ed3fde7cadfbf6013cde389e3` | **15 pages**, 444890 bytes |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 4 JSON outputs; no `.out`, no `__pycache__`; unchanged in revision 1 |

- **Build (revision 1).** pdfTeX (TeX Live, Debian), **four passes** in `/tmp/pbfp-build-r1`, each with exit code 0. Only
  `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes** and no underfull boxes.
- **Numbering.** Unchanged from version 1: all 53 labels have the same numbers. Two items moved one page later: Lemma 4.6
  (now p. 9) and Prop. 5.2 (now p. 11).
- **PDF metadata.** Title as above and Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords are empty.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction (`blind_reconstruction_A.md`, "R").

| paper | content | C | R | status in paper |
|---|---|---|---|---|
| Conj. 1.3 | C3 / Cd | Conj. C3, Cd (NOTE) | — | conjecture, formulated here |
| Thm A | structure, n = 1 excluded; (𝒞ₙ) with a common atom | Thm 3.3 + Cor. 3.6 | R6 (dual condition (L)), sharpened by R4 | new as far as we can tell |
| Thm B | no Z+C, Z+I, Z+C+I | Thm 3.5 | R4, Lemmas 4.1–4.4 | new; proof = R's face-normal comparison |
| Thm C | revolution: cylinder or strictly convex; normal form | Thm 4.1, §4 normal form | R5 | new |
| Prop. D = Prop. 5.5 | cylinder linearization, √2 ≤ r(L) ≤ π/2 | Prop. 4.2 | R7 (explicit L) | new; r(L) = √2 numerical |
| Lemma 2.3 | faces of zonoids | §0 (Z5) | — | standard; directional-derivative proof (audit 2 F6) |
| Prop. 2.5 | generating measure of ΠZ(μ) in R³ | §0, Lemma 3.1 setup | — | standard computation |
| Lemma 2.6 | rules (a)–(c) for μ∧μ′ | inside Lemma 3.1, Thm 3.5 | inside Lemmas 4.2–4.4 | written for the paper |
| Prop. 3.1 | (FP) ⇒ (P2), c = \|ΠK\|/\|K\| | Prop. 1.5 | R1 | known in substance (m9) |
| Prop. 3.2, Cor. 3.3 | product formula, prisms | Prop. 1.1, Cor. 1.2 | R2 | known in substance |
| Prop. 3.4, Cor. 3.5 | products of solutions, known family | Prop. 1.3, Cor. 1.4 | R2 | known in substance; m1 applied |
| Lemma 3.6, Thm 3.7, Rem. 3.8 | zonotope generators; Weil; R³ case | Lemma 2.1, Thm 2.2 | R3, Lemmas 3.1–3.2 | Weil's theorem known; matroid proof known in substance (S1; audit 1 F6) |
| Def. 4.1, Lemma 4.2 | decomposition; structure of ν | Lemma 3.1 | R6 | m2 applied |
| Lemma 4.3 | T⋆ preserves decomposition, \|A\| = \|R\| | Lemma 3.2 | R6 | |
| Thm 4.4 | structure with n = 1 types | Thm 3.3 | R6 | m5 applied; common atom (audit 1 F2) |
| Rem. 4.5 | self-duality of the mixed types | §3, remark after Thm 3.3 | — | |
| Lemma 4.6 | projection lemma | — | Lemma 4.4 | from R |
| Lemma 4.7 | face lemma (generating-measure form) | Thm 3.5 proof | Lemmas 4.1–4.3 | ‡; verified by both paper audits |
| (4.8), §4.4 | proof of Thm B, Cases A, B, Z+I | Thm 3.5 | R4 (B1)–(B5) | Case B bookkeeping ‡; verified by both paper audits |
| Rem. 4.9 | ball + disc check | — | `revolution_R4_check.py` | numerical |
| Lemma 5.1 | invariant generating measures | Thm 4.1 proof | R5 | |
| Prop. 5.2 | normal form T = diag(aU, b) | §4 normal form | R5 | m6 applied (both steps) |
| (5.3) | reduced equation, kernel k(ψ, θ) | (⋆) of §4 | R5 | |
| (5.4), Prop. 5.5 | L, L*1 bounds, two-cycle | Prop. 4.2 | R7 | m8 applied |
| §6.1–6.3 | numerics | §6 | R3, R7 numerics | numerical; m7 applied |
| Rem. 6.1 | cube first variation | §5 | — | [formal]; M1 applied |
| Lemma S, Lemma M | open | §8 | — | open |

## Hostile fixes (`audit_hostile_A.md`, applied in version 1)

| fix | item | where applied |
|---|---|---|
| S1 | Thm 2.2 proof known in substance: Weil counts facets (Bourgain–Lindenstrauss §1(v)); matroid phrasing is a repackaging | §1.2, §1.5 (reworded in revision 1 per audit 1 F6), Thm 3.7 and its proof |
| M1 | §5 tag "[formal]" only; first-variation sub-claim false for general μ₁ | Rem. 6.1: tag [formal]; E₃ statement given only for μ₁ᶜ carried by E₁∪E₂∪E₃, with the false general claim named |
| m1 | Cor. 1.4: centred factors; (FP)/(P2) classes separately; balls | Cor. 3.5, Prop. 3.4 |
| m2 | Lemma 3.1(2): condition μ(S²∖(U_z∪{±z})) > 0; Fubini for non-rich circles | Lemma 4.2(2) statement and proof |
| m3 | citations: Greene (modular equality), Heron (equality structure), Basterfield–Kelly, Motzkin T_d, Dilworth | §3.3 facts (i), (ii), refs Gre70, Her73, BK68, Mot51 (Dilworth not cited separately; BK68 wording corrected in revision 1 per audit 2 F4) |
| m4 | polytope ⇒ zonotope step | proof of Thm 3.7 |
| m5 | de Bruijn–Erdős: near-pencil **or projective plane**; latter excluded over R | Rem. 3.8, proof of Thm 4.4 |
| m6 | normal form: identity component; O(2)×{±1} ⊂ Sym(K) | proof of Prop. 5.2 |
| m7 | two misreported numbers: ball error ≤ 7·10⁻⁴ (not 3·10⁻⁴); 10 of 13 runs at the floor, three still decreasing | §6.2, with the original numbers named; first polar cell (7.60 vs 2π) mentioned |
| m8 | "no genuine eigenvector" → "nature of the top of the spectrum not settled"; max L*²1 = 2.128 > 2 | after Prop. 5.5 (labelled [numerical] in revision 1), §6.3 |
| m9 | (FP) ⇒ (P2) known in substance | §1.5 |
| m10 | OMS21 is arXiv:2104.11552 | bibliography |
| m11 | (P2) solution = equality case of class reduction = 2-periodic point modulo homotheties | §1.2 |

Blind items adopted:
- the face-normal comparison (Theorem B, hence Theorem C);
- the normal form T = diag(aU, b);
- Theorem B excludes the one-atom configurations (sharpened Theorem A); in revision 1, also the common atom of (𝒞ₙ);
- the explicit operator L, with r(L) = √2 numerically;
- the Greene-modularity route, mentioned in Remark 3.8.

## Code (`code/`; rerun for this paper; unchanged in revision 1)

Reruns in `/tmp/pbfp-run` (`nice -n 10`, 2 threads):
- the JSON outputs are identical to `code_A/` (0 differences);
- the blind `.txt` outputs are identical to `code_blind_A/`;
- the hostile outputs are identical to `code_hostile_A/*.out` except for the `time` lines appended there.

Total run time was about 4.5 minutes; the longest scripts were `R7_two_step_long.py` (88 s) and `R7_operator.py` (79 s).

Both paper audits reran every script (files in `code_audit1/` and `code_audit2/`). Every output reproduced byte for byte except
the first line of `test_rev.txt`, `prep <seconds>`, which is a wall-clock time. §8 now says so (audit 2 F8).

| script (source) | md5 | output (md5) |
|---|---|---|
| `writer_checks.py` (this paper) | `e5e56861c1d51abceff808900dc01a5a` | `writer_checks.txt` (`579839fe03e43bad145333585d9f1e07`) |
| `rev_zonoid.py` (C; module, no output) | `bb0c126df5199007f117c96ba050bea9` | — |
| `test_rev.py` (C) | `0f3608698d4dee66acc8a5304d6094aa` | `test_rev.txt` (`09ddb1a85e0f7ff50f14550832551acf`; line 1 is a timing) |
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

1. **Not seen by the writer.**
   - Weil's paper [Wei71]. Audit 1 confirmed its bibliographic data and that its reference list contains Mot51 and KM58.
   - The Chen–Feng–Li–Xi–Xu preprint, which audit 1 found to exist. The paper cites it only as reported in [Gar26], without
     a bibitem.
2. **Locators checked by no one against the books.**
   - [Sch14, §1.7], which now carries h_{F(K,u)} = h′_K(u;·) in the proof of Lemma 2.3.
   - [Sch14, §3.5], for the uniqueness of generating measures.
   - [Sch14, pp. 570–571]. MSY25 and Gar26 give this range and SZ17 gives p. 570, as read by the audits.
   - [Gar06, Chapter 4], whose chapter title audit 2 confirmed from the publisher's table of contents.
3. **Resolved by the paper audits.**
   - The dBE48, Pet71 and Kol05 data.
   - Heron's theorem (audit 2).
   - The MSY phrase "very interesting" (audit 2 read MSY25).
   - Problem 4.4 in [Gar26].
   - The two ‡ items, reproved by both audits and checked numerically on zonotopes by both.
   - The numbers produced only by `writer_checks.py` (audit 2).
4. **Numerical only.**
   - r(L) = √2.
   - Only ellipsoids were found among strictly convex bodies of revolution (N = 60, 120).
   - Remark 4.9.
   - max L*²1 ≈ 2.128.
5. **Formal only:** Remark 6.1 (cube).
6. **Open:**
   - Lemma S;
   - Lemma M, for the sharpened (𝒞ₙ) and (𝒫ₙ);
   - fixed points with infinitely many atoms;
   - the converse (P2) ⇒ (FP);
   - the classification.

## Page count

15 pages (`main.pdf`, md5 `f791835ed3fde7cadfbf6013cde389e3`; `main.tex` md5 `5551037452e18bcca0cd0db5039bd6e1`).
