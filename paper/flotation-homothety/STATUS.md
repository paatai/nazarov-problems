# Status — paper/flotation-homothety

Written 2026-12-08. Version 1 was finished at 17:07 UTC and revision 1 at 17:46 UTC, by the system clock (see
`REVISIONS.md`). The writer performed no git write operations; only the read-only `status`, `log`, `show`, `diff`,
`ls-files` and `check-ignore` were used.

- Target: flotation-homothety (P144-Q1; problem N123, `problems/N123-restricted-versions-of-the-homothety-conjecture/`).
  - Source: M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu and V. Yaskin, *Two results on the homothety conjecture for
    convex bodies of flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026), no. 1, 93–108, doi:10.33044/revuma.5089
    ([ANRSY]; journal version, published online 9 December 2025). Text checked in `data/pdf/P144.txt`.
  - §1.1 quotes the question verbatim from [ANRSY, p. 94] (lines 63–70 of `P144.txt`, from "The homothety conjecture in R²
    says" to "and/or λ."). The quote is followed by "Here [5] is [SW2] in our list"; [5] of [ANRSY] is Schütt–Werner 1994.
  - Also taken from the journal version and checked there:
    - the definitions of body, W^±, t(θ) and K^D, and K^D = ∅ for D ∈ (½, 1) (pp. 93–94);
    - K_δ = K^D (p. 94);
    - Theorems 1.1 and 1.2 (p. 94), quoted;
    - c(α) = min_{k≥4 even}(cos α − sin(kα)/(k sin α))² (p. 101, line 501);
    - the multiplier μ_k(α) of the quasi-differential of F_α(ρ) = cos α ρ − ρ_δ (p. 103, lines 606–610).
- Answer and scope, as in the coordinator's verdict in `targets/flotation-homothety/AUDIT.md` (2026-12-08 07:48 PT):
  **N123 is PARTIAL.**
  - Proved: C² limits, after linear normalisation, of origin-symmetric solutions of K^D = λK with D → ½ are ellipses
    (Theorem 1.1), with Corollaries 1.2–1.4.
  - Open:
    - the symmetric case for a single D without closeness to the disc (Question (Q));
    - local rigidity near ellipses uniform as D → ½ (Problem 6.3, the constructor's Lemma L*);
    - solutions with non-smooth Radon limits, such as the affine-regular hexagon.
  - The abstract (last sentence), §1.6 (Scope) and §6.5 (first and last paragraphs) say this. The numerics of §6.4 are
    evidence only, and §1.6 and §6.4 say so.
- Paper: `main.tex` / `main.pdf`, **13 pp.**
  - Title: "Symmetric planar bodies homothetic to their convex bodies of flotation: C² limits as the density tends to one
    half are ellipses". Running head: "Symmetric flotation homotheties near density one half".
  - **md5 (revision 1): `main.tex` fc13e059a9ea1c62dd4c1ab99892e919 (607 lines); `main.pdf`
    0e79ef47eaa0e0cfceb559ba99c8df5d.**
  - The audited version 1 had `main.tex` 4e5ed65a249a6401f3552b3717a6ce6a and `main.pdf` 487fa72627ae46d7a65dc917c5d7dd69,
    also 13 pp.
  - Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or e-mail.
    `\NoCaseChange` is the LaTeX kernel command (defined in `latex.ltx`), as in the companion, so no local definition is
    needed.
  - PDF metadata:
    - Title is the title above (`C\texttwosuperior{}` in `pdftitle` gives "C²");
    - Author is "Curated by Paata Ivanisvili";
    - Subject, Keywords, Creator and Producer are empty;
    - `\pdfsuppressptexinfo=-1`.
  - The preamble is that of `paper/flotation-continuum/main.tex` (hyperref with `hidelinks`), plus this paper's macros.
  - Build (pdfTeX 1.40.25, TeX Live 2023):
    - revision 1: four pdflatex passes in /tmp with `SOURCE_DATE_EPOCH=1796751699` (2026-12-08 17:41:39 UTC, the PDF's
      CreationDate) and `FORCE_SOURCE_DATE=1`; version 1 used `SOURCE_DATE_EPOCH=1796748884`;
    - no warnings, no undefined references, no over- or underfull boxes;
    - two independent pinned builds give the same md5;
    - no auxiliary files in the directory.
  - The directory contains the writer's `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md` and `code/`. It also contains
    the auditors' `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/` and `code_audit2/`.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording. A case-insensitive search of `main.tex`, the PDF text, `code/`,
    `REVISIONS.md` and this file for company, lab and product names finds nothing else; this file does not repeat the line.
- Companion: `paper/flotation-continuum/main.tex` (N124) is cited as [Iv]: "Curated by Paata Ivanisvili, *A continuous
  family of pairwise affinely non-equivalent planar bodies homothetic to their convex bodies of flotation*, companion
  preprint, 2026".
  - The bibliography entries [ANRSY], [BL], [SW1], [SW2], [St] and [WY] are copied verbatim from the companion.
  - So is the §1.1 sentence on the known results of [SW2], [St] and [WY]. The [FRSY] sentence after it is the writer's.
- Structure:
  - §1:
    - 1.1: definitions, the quote, known results, [ANRSY] Theorems 1.1–1.2 quoted, [Iv], Question (Q);
    - 1.2: the regime D → ½ and Radon bodies;
    - 1.3: Theorem 1.1 and Corollaries 1.2–1.4;
    - 1.4: idea of the proof;
    - 1.5: relation to earlier work (credits);
    - 1.6: Scope;
    - 1.7: organisation and conventions, including which versions of [ANRSY], [BMT], [FRSY] and [Za] the page and
      statement numbers refer to.
  - §2: Lemmas 2.1–2.2, Proposition 2.3 (planar Meyer–Reisner), Proposition 2.4 (reformulation), Remark 2.5,
    Proposition 2.6 (limits), Definition 2.7, Remark 2.8.
  - §3: (S1)–(S3), the class 𝒦 with (K1)–(K3), Lemmas 3.1–3.4.
  - §4: Lemma 4.1, Lemma 4.2, Remark 4.3, Lemma 4.4, Example 4.5.
  - §5: proofs of Theorem 1.1 and Corollaries 1.2–1.4.
  - §6:
    - 6.1: the heuristic solvability condition;
    - 6.2: Remark 6.1, on the multipliers of [ANRSY];
    - 6.3: Remark 6.2, the quadratic defect;
    - 6.4: numerical evidence;
    - 6.5: open problems, with Problem 6.3, and the scope restated.
- Sources in `targets/flotation-homothety/`: `NOTE.md`, `constructor_A.md` (statements and proofs), `audit_hostile.md`
  (fixes F1–F3, simplifications R1–R2, literature), `blind_reconstruction.md` (G1–G6, independent proofs and constants),
  and the coordinator's verdict in `AUDIT.md`. The script in `code/` is from `code_hostile/`.

## Main results (numbering of the compiled paper)
- **Theorem 1.1** (constructor's Theorem 9). Let K_n be origin-symmetric with K_n^{D_n} = λ_nK_n, D_n → ½. If, for some
  A_n ∈ GL(2), ‖h_{A_nK_n} − h_{K_0}‖_{C²} → 0 for a convex body K_0, then K_0 is an ellipse centred at the origin. No
  curvature hypothesis on K_0 (R2).
- **Corollary 1.2** (the hostile's "single-body corollary"). If K is origin-symmetric, h_K ∈ C², and K^{D_n} = λ_nK with
  D_n → ½, then K is an ellipse.
- **Corollary 1.3** (constructor's Corollary 10(a), with F2 and F3). For a non-elliptic origin-symmetric K_0 with
  h_{K_0} ∈ C², there exist η > 0 and ε > 0 such that no origin-symmetric solution with D ∈ (½ − ε, ½) is C²-η-close to
  K_0 modulo GL(2). In particular this holds for the smooth non-elliptic Radon bodies of Example 4.5, so the continuation
  route fails in the C² topology.
- **Corollary 1.4** (constructor's Corollary 10(b), compactness form). In the class rB ⊂ K ⊂ RB, ‖h_K‖_{C^{m,α}} ≤ M
  (m ≥ 2), solutions with D close to ½ are C^m-close to ellipses.

## Numbering map (constructor_A.md → paper)
| constructor_A.md | paper |
|---|---|
| Lemma 1(a) (0 < t_δ < h, t_δ(θ + π) = t_δ(θ)) | §2, text before Lemma 2.1 |
| Lemma 1(b) (planar Meyer–Reisner) | Lemmas 2.1, 2.2 and Proposition 2.3 (proof of blind G1) |
| Lemma 1(c) (reformulation) | Proposition 2.4 |
| Lemma 1(d) (midpoint characterization, "iff") | Remark 2.5: only the direction K^D = λK ⟹ midpoint λx(θ), via Proposition 2.3; not used. The constructor's formula for d/dθ A(θ, λh(θ)) and the converse are not included |
| Proposition 2 | Proposition 2.6 (blind G2 constants), Definition 2.7, Remark 2.8 |
| Lemma 3 | Lemma 3.1 (and (S1)–(S3), (K1)–(K3)) |
| Ψ₂ (§3) | (3.3) and Lemma 3.2 |
| Lemma 4 (expansion) | Lemma 3.3 (first claim only; the derivative estimate is not needed by R1) |
| "common modulus" (proof of Theorem 9) | Lemma 3.4 |
| Lemma 5(i) and the lower bound of Lemma 8 | Lemma 4.1 and (3.2) |
| Lemma 5(ii) (F ∈ C¹, F' = det(x, y')) | proof of Remark 6.2 |
| Lemma 5(iii) | Lemma 4.2(i)–(ii) |
| R2 (hostile) | Lemma 4.2(iii) |
| Lemma 7 | Lemma 4.2(iv)–(v) and Remark 4.3 |
| Lemma 6 (linearization) | §6.1 (heuristic, not used) |
| Lemma 8 (quadratic defect) | Remark 6.2 (not used) |
| Theorem 9, Step 6 (Hill equation) | Lemma 4.4 (Ermakov–Pinney, as in blind G6) |
| Theorem 9 | Theorem 1.1, proved in §5 (Steps 1–6) |
| Corollary 10(a), (b); single-body corollary | Corollaries 1.3, 1.4; Corollary 1.2 |
| §6 (Lyapunov–Schmidt picture, multipliers) | §6.1 and Remark 6.1 |
| Lemma L* (§7) | Problem 6.3 |
| Radon manifold, quarter-arc completion (§6) | Example 4.5 |
| §7 (what remains for (Q+)), item (i) | §1.6 and §6.5, reworded as suggested by the hostile audit |

The script `code/test_radon.py` prints the constructor's labels: "Lemma 5(iii)" is Lemma 4.2(i)–(ii), "Lemma 7" is
Lemma 4.2(iv)–(v) with Remark 4.3, and "Lemma 4" is Lemma 3.3.

## Fixes and simplifications, and where they are applied
- **F1** (Lemma 1(b), uniform slope bound in the approximation step): moot.
  - Proposition 2.3 is proved directly for every origin-symmetric convex body, by the reflected-cap argument of blind G1
    (Lemmas 2.1–2.2); there is no approximation step.
  - The fact behind F1 (ℓ(θ, ·) is even and concave, hence non-increasing on [0, h(θ)]) is stated at the start of §2 and
    used in Proposition 2.6(a).
- **F2**: Corollary 1.3 reads "There exist η > 0 and ε > 0 such that no origin-symmetric convex body K with K^D = λK for some
  D ∈ (½ − ε, ½) and λ > 0 satisfies h_{AK} ∈ C²(T) and ‖h_{AK} − h_{K_0}‖_{C²} < η for some A ∈ GL(2)". The false
  sentence "every C² neighbourhood …" does not appear.
- **F3**: "fails in the C² topology" appears in three places:
  - the abstract;
  - the last sentence of §1.2;
  - the paragraph after Corollary 1.3: "Thus the continuation route described in Section 1.2 fails in the C² topology
    (modulo GL(2)). Solutions that converge to K_0 only in a weaker topology are not excluded."
- **R1** (adopted, with proof):
  - Step 4 of the proof of Theorem 1.1 uses only Lemma 4.1 (F ≥ F∘ψ for every K ∈ 𝒦), and Step 5 the involution
    ψ_0∘ψ_0 = id + π (Lemma 4.2(ii)).
  - The sentence after the proof says that the quantitative form (Remark 6.2) is not needed.
  - §1.4 describes the proof this way.
- **R2** (adopted, with proof):
  - Theorem 1.1 assumes only h_{K_0} ∈ C², and the paragraph after it says so.
  - Step 2 obtains 𝗋_0 > 0 from Lemma 4.2(iii), 𝗋(θ)𝗋(ψ(θ)) = c|x(θ)|³/h(θ)³. This is proved for every Radon body with
    C² support function (flagged item 1).
  - Corollaries 1.2–1.4 assume only C² (respectively C^{m,α}) support functions.
- **Blind G1 note** ("the parenthetical needs λ ∈ (0, 1)"): Proposition 2.4 states "K^D = λK if and only if λ < 1 and …".
- **Hostile note on constructor §7** (the ℓ_p/ℓ_q curves have neither corners nor segments; suggested wording):
  - §1.6 and §6.5 say that the results say nothing about solutions whose normalised support functions are not precompact
    in C², nor about non-elliptic solutions that converge in C² to an ellipse. Since revision 1 (audit 1, Fix D, and
    audit 2, Fix 3), §6.5 says that the last case would be excluded by a positive answer to Problem 6.3 with m = 2.
  - The constructor's "corner ↔ flat piece" degeneration and "only remaining room" are not used.
  - See flagged item 12 for the description of the ℓ_p/ℓ_q curves.

## Contents and status of the results
"VERIFIED" means in the coordinator's verified list of `AUDIT.md` (hostile audit and blind reconstruction). "BEYOND" means
beyond that list; these items are flagged in the next section.

| Item | Statement | Source | Status |
|---|---|---|---|
| §1.1 | quote of [ANRSY, p. 94]; [ANRSY] Theorems 1.1, 1.2; known results ([SW2], [St], [WY]; [FRSY, Thm 5.2]) | `P144.txt`; companion wording ([SW2], [St], [WY]); FRSY arXiv text | checked against the sources |
| Thm. 1.1 | C² limits (mod GL(2)) of origin-symmetric solutions with D_n → ½ are ellipses; no curvature hypothesis on K_0 | constructor Thm 9 with R1, R2 | VERIFIED (hostile VALID; blind G6 VALID); NEW as far as we can tell |
| Cor. 1.2 | single body with h_K ∈ C² and D_n → ½ is an ellipse | hostile ("single-body corollary") | VERIFIED; NEW as far as we can tell |
| Cor. 1.3 | isolation in C² mod GL(2) of non-elliptic K_0 with h_{K_0} ∈ C² (F2); route fails in C² (F3) | constructor Cor 10(a) | VERIFIED WITH FIXES; NEW as far as we can tell |
| Cor. 1.4 | compactness form for C^{m,α}-bounded classes, m ≥ 2, conclusion in C^m | constructor Cor 10(b) | VERIFIED (compactness form); the general-m statement is BEYOND (item 5) |
| Lemmas 2.1, 2.2 | reflected cap stays in K; every half-plane through the chord midpoint cuts off ≥ δ | blind G1 | VERIFIED (blind G1) |
| Prop. 2.3 | h_{K_δ} = t_δ; chord midpoints in K_δ | constructor Lemma 1(b); blind G1 | KNOWN (Meyer–Reisner 1991); VERIFIED (F1 moot) |
| Prop. 2.4 | K^D = λK ⟺ λ < 1 and Φ_λ ≡ (½ − D)\|K\|/(2λ) | constructor Lemma 1(a), (c) | VERIFIED |
| Remark 2.5 | midpoint (Dupin) property, as used in [FRSY, proof of Thm 5.2] | constructor Lemma 1(d) | not used |
| Prop. 2.6 | (a) 0 ≤ Φ_0 − Φ_λ ≤ (λ/2)Φ_0 ≤ λR²/2 for every λ ∈ (0, 1]; (b) ‖Φ_0 − c‖ ≤ λR²/2, r²/2 ≤ c ≤ R², (r²/(πR²))λ ≤ ½ − D ≤ (2R²/(πr²))λ; (c) Hausdorff limits are Radon; (2.3) | constructor Prop 2, constants of blind G2 | KNOWN in substance (Zawalski 2025, §3.3); VERIFIED (blind G2); (c) with general r ≤ R and (2.3) are item 4 |
| Def. 2.7, Remark 2.8 | Radon bodies; JK = cK°; IK = 2JK; GL(2) invariance; ellipses and the hexagon; Radon curves | Zawalski; [BP], [Ra], [Day], [MS] | classical; the hexagon computation is item 11 |
| (S1)–(S3), (K1)–(K3) | support-function facts; the class 𝒦 | — | elementary |
| Lemma 3.1 | chord endpoints β_+, b; ∂_uβ_+, ∂_ub, ∂²_ub; sin(β_+ − θ) ≥ r/(2R) for \|u\| ≤ r/2 | constructor Lemma 3 | VERIFIED; the global form and the last bound are item 2 |
| Lemma 3.2 | Ψ_2 = h³∂²_uℓ(θ,0)/12 = −F³/(6(𝗋h³)∘ψ) | constructor §3 | VERIFIED |
| Lemma 3.3 | ‖Φ_λ − Φ_0 − λ²Ψ_2‖ ≤ (R³/6)λ²ω(Rλ) for λ ≤ r/(2R) | constructor Lemma 4, blind G3 reading and constant | VERIFIED (blind G3) |
| Lemma 3.4 | C²-convergent sequences: common class, F_n → F_0, ψ_n → ψ_0, Ψ_2 and Ψ_2∘ψ converge; explicit common ω | constructor (proof of Thm 9) | VERIFIED in substance; the explicit form is item 2 |
| Lemma 4.1 | F = max_{p∈K} det(y, p); F∘ψ ≤ F | constructor Lemma 5(i), Lemma 8 (lower bound); hostile R1 | VERIFIED |
| Lemma 4.2 | (i), (ii) conjugacy, ψ∘ψ = id + π; (iii) 𝗋·𝗋∘ψ = c\|x\|³/h³ > 0; (iv) q·q∘ψ = c⁴; (v) Ψ_2 = −q/(6c), Ψ_2∘ψ = −c³/(6q) | constructor Lemmas 5(iii), 7; hostile R2 | (i)–(ii) classical (Radon, Day, Martini–Swanepoel), VERIFIED; (iii) is R2, proof written here (item 1); (iv)–(v) VERIFIED (Lemma 7) |
| Remark 4.3 | centro-affine form; c⁴k(x)k(x*) = 1 from [BMT, Thms 5.4, 5.5] | constructor Lemma 7 proof; hostile literature | VERIFIED; the identity follows in one line from BMT (cited, not claimed); item 10 |
| Lemma 4.4 | 𝗋h³ ≡ c² ⟹ K = TB | blind G6 (Ermakov–Pinney) | classical; VERIFIED (blind G6) |
| Example 4.5 | smooth non-elliptic Radon bodies (quarter arc completed by rotated polarity) | Radon's construction; constructor §6; hostile code | classical construction; the written verification is item 6 |
| §6.1 | ∂_sΦ_0 = c(g + g∘ψ); Ψ_2 must be ψ-even | constructor Lemma 6, §6 | heuristic, labelled "not used in the proofs" |
| Remark 6.1 | μ_k expansions; c(α) ≤ (256/9)β⁶(1 + O(β²)) → 0 | constructor §6; [ANRSY, pp. 101, 103] | BEYOND (item 8) |
| Remark 6.2 | 0 ≤ F − F∘ψ ≤ C_*(F')², with the constructor's C_* | constructor Lemma 8 | VERIFIED (hostile; blind G5); not used |
| §6.4 | numerical evidence (`code/test_radon.py`) | hostile `code_hostile/` | evidence only (item 9) |
| Problem 6.3 | uniform local rigidity near ellipses as D → ½ | constructor Lemma L* | open |

## Items beyond the verified list (flagged for the paper auditors)
1. **Lemma 4.2(iii) (proof of R2).** On a Radon body with h ∈ C², comparing |y'| from y = (c/h)e' with y = x∘ψ gives
   𝗋(θ)𝗋(ψ(θ)) = c|x(θ)|³/h(θ)³ > 0. Hence 𝗋 > 0, K ∈ 𝒦(min h, max h, min 𝗋, max 𝗋) and ψ = ψ_K. Lemma 4.2(i)–(ii) are
   proved for h ∈ C² only, without the constructor's C²_+ assumption. The hostile states R2 without proof.
2. **Lemmas 3.1 and 3.4 (explicit common modulus).**
   - Lemma 3.1 defines β_+ on the whole range |u| < h(θ) and proves sin(β_+ − θ) ≥ r/(2R) for |u| ≤ r/2.
   - Lemma 3.4(c) gives ω(s) = L_1ω_𝗋(L_βs) + L_2L_βs, with L_1 = (2R/r)³𝗋_−^{−2}, L_2 = 3(2R/r)⁴𝗋_−^{−1} and
     L_β = 2R/(𝗋_−r).
   - This is the blind's reading of the constructor's "common modulus" (a modulus of ∂²_ub on |u| ≤ r/2 with
     λ ≤ r/(2R)); the constants are written here. Only ∂²_ub is needed, not the constructor's ∂_θ∂_uw (R1).
3. **The constant R³/6** in Lemma 3.3 (blind G3/G6), and the resulting −(R³/3)ω(Rλ_n) in Step 4 of Theorem 1.1.
4. **Proposition 2.6.**
   - (a) and (b) are the blind G2 constants; (a) is stated for every λ ∈ (0, 1].
   - (c) uses arbitrary bounds r ≤ R instead of the John position.
   - The radial bound (2.3), ‖ρ_L − ρ_{L'}‖ ≤ (R/r)‖h_L − h_{L'}‖, comes from L' ⊂ L + εB ⊂ (1 + ε/r)L.
5. **Corollary 1.4 in general form.**
   - The constructor states the compactness form for classes relatively compact in C² with C²_+ limits.
   - The paper states it for m ≥ 2 and α ∈ (0, 1], with rB ⊂ K ⊂ RB, ‖h_K‖_{C^{m,α}} ≤ M and conclusion
     ‖h_K − h_E‖_{C^m} < η.
   - Proof: Arzelà–Ascoli and Theorem 1.1. C²_+ limits are not needed, by R2.
   - The John-position remark after it (r = 1, R = √2) uses John's theorem without a citation.
   - The paragraph after Problem 6.3 says that a positive answer would give rigidity in these classes after a linear
     change of variables. In version 1 this was an unproved implication, worded as "would show". Revision 1 (audit 1,
     Fix E) adds the auditor's proof after it; the writer checked it (`REVISIONS.md`, change 4).
6. **Example 4.5 (written verification).**
   - With g supported in [π/8, 3π/8], h_1 = 1 + εg, the completed radial function ρ is C^∞.
   - u = 1/ρ satisfies (u + u'')(φ_1(s)) = ρ_1³/(𝗋_1h_1³) > 0 on [0, π/2] and u + u'' = 𝗋_1(· − π/2) on [π/2, π]. So
     K = L° is convex by (S3).
   - h_K = h_1 on [0, π/2] and h_K(ν) = 1/ρ_1(ν − π/2) on [π/2, π]; Φ_0 ≡ 1.
   - K is not an ellipse, because ∂K contains a unit-circle arc and K ≠ B.
   - The classical formulas for the curvature and the tangent distance of φ ↦ e(φ)/u(φ) are used without citation.
7. **Lemma 4.4.** u = h² solves u'' + 4u = 2E, so h = |M^{1/2}e|. The proof follows blind G6, written out here; it
   replaces the constructor's Hill-equation Step 6.
8. **Remark 6.1.**
   - For kβ ≤ 1, with absolute constants: μ_k = (k² − 4)β³/6 + O(k⁴β⁵) for k ≡ 2 (mod 4), and μ_k = 2β + O(k²β³) for
     k ≡ 0 (mod 4).
   - c(α) ≤ μ_6² = (256/9)β⁶(1 + O(β²)), and ½ − D = (β + sin β cos β)/π.
   - "μ_k is of order λ³ for fixed k ≥ 6, k ≡ 2 (mod 4), while μ_2 ≡ 0."
   - The attribution of μ_k is to [ANRSY, p. 103] (the quasi-differential of F_α), and of c(α) to the proof of
     [ANRSY, Theorem 1.1] (p. 101).
9. **§6.4 (numerics).**
   - The body of `code/test_radon.py` has h_1 = 1 + 0.05 sin⁴(2s)(1 + 0.7 cos 2s). This h_1 − 1 is not compactly supported
     in (0, π/2) as in Example 4.5.
   - Version 1 said only that h_1 − 1 vanishes to fourth order at 0 and π/2 instead of near them. Revision 1 (audit 1,
     Fix B) adds the expansions of the two expressions for h_K at the junctions, up to O(t⁶): 1 + 1.36t⁴ and 1 − 0.24t⁴
     near 0, and 1 + 0.24t⁴ and 1 − 1.36t⁴ near π/2. It also says that h_K is C³ but not C⁴, which suffices for
     Lemmas 3.3 and 4.2. Both audits confirmed the C³ count, and the writer checked the expansions with sympy.
   - Every number quoted is copied from `code/test_radon_output.txt`: min 𝗋_1 ≈ 0.0817; 23 grid angles; 2.2·10⁻¹⁶, 2.2·10⁻¹⁵,
     1.0·10⁻¹⁰; k ∈ [0.157, 10.49] at 200 points; max|Ψ_2 − Ψ_2∘ψ| = 1.11; the values at θ = 0.3.
   - The methods are read from `code/geom.py`: Brent's method, 48-point Gauss–Legendre quadrature, and central
     differences with step 10⁻⁵.
10. **[BMT] numbering and reading.**
    - Theorems 5.4 and 5.5 are numbered as in arXiv:1809.02975v1. In its source each environment type has its own counter,
      numbered within sections (`\numberwithin{teo}{section}`), so §5 has Theorems 5.1–5.5.
    - Thm 5.4 states u'(t) = u(t + g(t)). Its proof, using that the unit circle and the unit anti-circle coincide, derives
      u'(t) = u(t + m(t)), i.e. g = m.
    - Thm 5.5 states that m(t) + m(t + m(t)) is constant, equal to l(∂B_a)/2.
    - The identification of BMT's normalisation (arc length in the norm; norm = anti-norm) with det(X, X') ≡ 1 at c = 1 is
      the paper's reading.
    - The numbering of the journal version was not checked; the bibliography entry says that theorem numbers refer to
      the arXiv version.
11. **Remark 2.8(ii) (by hand).**
    - For the regular hexagon H with vertices e(kπ/3), JH has vertices e(π/6 + kπ/3), and H° has vertices
      (2/√3)e(π/6 + kπ/3); so JH = (√3/2)H°.
    - GL(2) invariance follows from A^{−T} = (det A)^{−1}JAJ^{−1}.
12. **ℓ_p/ℓ_q Radon curves (§6.5).**
    - That the regular (4n+2)-gons and the mixed ℓ_p-ℓ_q norms are Radon norms is from Martini–Swanepoel, checked in the
      arXiv source of [MS].
    - The quadrant convention (ℓ_p where ξ_1ξ_2 ≥ 0) is that of [MS].
    - "C¹ and strictly convex, curvature tending to 0 on one side and to ∞ on the other at the points where the arcs
      meet" is the writer's computation, not taken from [MS]. Near (1, 0) the ℓ_p arc is
      ξ_1 = (1 − |ξ_2|^p)^{1/p} ≈ 1 − |ξ_2|^p/p, whose curvature tends to 0 if p > 2 and to ∞ if p < 2.
    - The hostile's parenthetical ("curvature 0 at one point and ∞ at its conjugate") is imprecise and was not used.
    - Revision 1 (audit 1, Fix C) rewrote the sentence that introduces these examples. It no longer suggests that
      non-C² limits of solutions are known to exist; the examples are now offered as Radon bodies without C² support
      functions.
13. **Zawalski citations** (numbering of arXiv:2507.11850v1).
    - §3.3: the rescaled floating bodies converge to (IK)*; the paper says "showed", since the text says "It is not
      difficult to see" and gives a short argument.
    - The remark after Theorem 4.19: homothetic to I*K ⟺ Radon curve; the answer to the limiting problem is negative;
      [BP, Problem 5].
    - Theorem 4.17 (body of buoyancy; symmetric, C² boundary, δ = ½ vol₂).
14. **Radon 1916.**
    - The title and pages follow the zbMATH/JFM record 46.1114.08: "Über eine besondere Art ebener konvexer Kurven",
      Leipz. Ber. 68, 123–128 (1916). That record's review (by Blaschke) describes the curves invariant under polarity in
      a circle composed with a right-angle rotation.
    - [MS] cites the paper as "… ebener Kurven", 68 (1916), 23–28, and Zawalski as "… ebener Kurven", 68 (1916), 131–134.
    - Audit 1 resolved the conflict in favour of the paper's entry. JFM 46.1111.01 places Blaschke's paper in the same
      volume at pp. 129–136, and the record of the Saxon Academy archive gives pp. 123–128.
    - The paper itself was not read. Remark 2.8(iii) and Example 4.5 rely on the JFM review and on [MS].
    - [MS] (arXiv source, line 359) states that Radon constructed the norms for which normality is symmetric and proved
      that his construction gives all of them. It adds that Birkhoff and Day (the cited [Day]) gave later constructions,
      all formulated in terms of polarity and a 90° rotation.
15. **Rodriguez Marcondes–Stancu.**
    - §1.5 quotes one sentence of the abstract verbatim and says nothing more.
    - The writer obtained the manuscript text from the repository record (kept in /tmp only). It concerns the regime of
      small δ for smooth bodies with positive Gauss curvature, not the regime D → ½.
16. **Not cited, or cited without a reference.**
    - Florentin–Schütt–Werner–Zhang 2022 (named by the hostile as quoting Meyer–Reisner; not read).
    - Schneider's book: John's theorem, Blaschke's selection theorem and the Arzelà–Ascoli theorem are used without
      citation.
    - Danskin's theorem is named without citation in the heuristic §6.1.
    - Busemann–Petty Problem 5 is cited in Remark 2.8(i) and §1.5. It was read on p. 91 of the scanned journal PDF (kept
      in /tmp only): "Are the ellipsoids characterized by the property that C(u) is constant (i.e. independent of u for
      fixed K)?".
    - Here C(u) is the maximal cone with base the central section K(u) and apex in K. In the plane its area is
      h(θ)ρ(θ + π/2) = Φ_0(θ), so the condition is that K is a Radon body, as Remark 2.8(i) says. The comment after
      Problem 5 relates it to Radon's curves. This identification is the writer's, consistent with [Za].
17. **Text.** The following are the writer's formulations:
    - the abstract;
    - the title;
    - §1.2–§1.6;
    - the paragraph after Theorem 1.1 (Hausdorff limits of linear images exist along subsequences and are Radon bodies);
    - the "idea of proof" (§1.4);
    - the open-problem paragraphs of §6.5.
    - Since revision 1, some passages are in the auditors' words: the second sentence of the last paragraph of §1.2
      (audit 2, Fix 2), the regularity sentences of §6.4 (audit 1, Fix B), and the proof after Problem 6.3 and two phrases
      of the last paragraph of §6.5 (audit 1, Fixes C–E, and audit 2, Fix 3).

## Weakened or not included
- Nothing verified is weakened.
- Not included:
  - the constructor's Lemma 1(d) derivative formula and its converse direction, and its formula (1.4) (t + t'' > 0);
  - the derivative estimate in Lemma 4 (not needed, R1);
  - the constructor's numerics of §8 (Levenberg–Marquardt solves, frozen slice) and the hostile's other scripts
    (Lemma 1 on polygons, the Lemma 4 trigonometric check, Lemma 8);
  - the constructor's remark on the eighth Busemann–Petty condition;
  - the formal Lyapunov–Schmidt claims beyond §6.1 (multiplier (k² − 4)/3 of the reduced map, "square system");
  - the constructor's sketch for Lemma L* (only Problem 6.3, posed as a question).
- Corollary 1.3 is the F2 form, not the constructor's "every C² neighbourhood" sentence.

## Credits (as printed in the paper, §1.5 and elsewhere)
- Proposition 2.3: planar case of Meyer–Reisner 1991 (title of Proposition 2.3 and the sentence after its proof).
- Proposition 2.6: known in substance (Zawalski 2025, §3.3, and the remark after his Theorem 4.19); "Only the explicit
  bounds in Proposition 2.6 are added here."
- Lemma 4.2(i)–(ii): classical (Radon 1916, Day 1947, Martini–Swanepoel 2006).
- Lemma 4.2(iv): "follows in one line from Theorems 5.4 and 5.5 of Balestro, Martini and Teixeira [BMT] (Remark 4.3); we
  did not find it stated explicitly."
- Lemma 4.4: classical.
- Theorem 1.1 and Corollaries 1.2–1.4: "new as far as we can tell".
- Corollary 1.2 compared with [FRSY, Theorem 5.2] ("not comparable"); [FRSY, Theorem 5.1] and [Za, Theorem 4.17]
  mentioned.
- Rodriguez Marcondes and Stancu: abstract quoted, neutrally.
- The paper does not cite internal documents. Recorded here:
  - R1 and R2 are the hostile auditor's;
  - Lemmas 2.1–2.2, the constants of Proposition 2.6, the R³/6 and the reading of the common modulus, and the
    Ermakov–Pinney proof of Lemma 4.4 follow the blind reconstruction.

## References
Sixteen items. Each was checked against a primary record (Crossref, zbMATH, the arXiv source or PDF, a journal scan, or the
repository page), or copied verbatim from the audited companion.
- [ANRSY]:
  - from the companion;
  - Crossref (doi:10.33044/revuma.5089: pp. 93–108);
  - `P144.txt` header (Vol. 69, No. 1, 2026; published online 9 December 2025).
- [BL], [SW1], [SW2], [St], [WY]: copied verbatim from the companion's bibliography.
- [BMT]: Crossref (doi:10.1007/s00605-019-01291-9: Monatsh. Math. 190 (2019), no. 2, 213–236), and the source of
  arXiv:1809.02975v1 (title "A new geometric viewpoint on Sturm–Liouville eigenvalue problems"; Theorems 5.4 and 5.5
  checked).
- [BP]: Crossref (doi:10.7146/math.scand.a-10457: Math. Scand. 4 (1956), from p. 88), zbMATH Zbl 0070.39301 (pp. 88–94),
  and Problem 5 on p. 91 of the journal scan (item 16).
- [Day]: Crossref (doi:10.1090/S0002-9947-1947-0022312-9: Trans. Amer. Math. Soc. 62 (1947), 320–337). [MS] cites it, as
  MR9:192c, for a later construction of Radon norms.
- [FRSY]: arXiv:2610.10229v1 text; Theorems 5.1 and 5.2 and the Dupin-property step of the proof of 5.2 checked.
- [Iv]: the companion; exact title from `paper/flotation-continuum/main.tex`.
- [MR]: Crossref (doi:10.1007/BF00181409: Geom. Dedicata 37 (1991), no. 3), and zbMATH Zbl 0731.52002 (pp. 327–337).
  Content as in the hostile's literature report.
- [MS]: Crossref (doi:10.1007/s00010-006-2825-y: Aequationes Math. 72 (2006), no. 1–2, 110–138); content checked in the
  arXiv source (math/0409200), kept in /tmp only.
- [Ra]: zbMATH/JFM 46.1114.08, "Über eine besondere Art ebener konvexer Kurven", Leipz. Ber. 68, 123–128 (1916); review
  signed by Blaschke (item 14).
- [RMS]: the Spectrum Research Repository record (Concordia University, eprint 997132). It lists the item as an article
  dated 11 February 2026; its citation ends "(Unpublished)", and it shows "Refereed: No". Title and authors are from the record; the
  abstract is quoted.
- [Za]: arXiv:2507.11850v1 text. Checked:
  - §3.3 ("It is not difficult to see that lim d_H(ε⁻¹F_δ(K), I*K) = 0");
  - Theorem 4.17;
  - the remark after Theorem 4.19 ("the answer to the limiting case of Question 1 is negative").

## Code (`code/`)
- `code/geom.py`, `code/test_radon.py` and `code/test_radon_output.txt` are byte-identical copies of
  `targets/flotation-homothety/code_hostile/`:
  - md5 134ba50aa0dd1f943d4fa2a287f128b9 (`geom.py`), c0e551444312a193b81b0858eae70233 (`test_radon.py`) and
    261cb2823850c5972aba6899c0dee9c5 (`test_radon_output.txt`; in `code_hostile/` the same file is `test_radon.out`);
  - `python3 test_radon.py` (numpy, scipy and sympy; about one second) prints, byte for byte, the content of
    `test_radon_output.txt`. The writer re-ran it in /tmp, and both auditors did too;
  - the folder is 20 KB.
- Evidence only; §6.4 is the only place that refers to it, and since revision 1 it names `code/test_radon_output.txt`.
- All three files are tracked in git. The coordinator renamed the output file, so the `*.out` rule of `.gitignore` no
  longer applies.

## Paper audits and revision 1
Both audits covered version 1 (`main.tex` 4e5ed65a…, `main.pdf` 487fa726…). Neither found a mathematical error; each
rebuilt the PDF byte for byte and checked every flagged item.

- **Paper audit 1** (`AUDIT_paper_1.md`, 17:06–17:39 UTC; scratch `code_audit1/`): PASS WITH FIXES.
  - Required fixes A–E: the file name in §6.4 (A); the regularity of the numerical body in §6.4 (B); the overstatement on
    non-C² limits in §6.5 (C); "with m = 2" in §6.5 (D); a proof of the implication after Problem 6.3 (E).
  - Optional suggestions: O1 (the §1.2 sentence on [ANRSY]) and O2 (citations of standard results).
  - Audit 1 also resolved the Radon 1916 page conflict in favour of the paper's entry (flagged item 14).
- **Paper audit 2** (`AUDIT_paper_2.md`, 17:06–17:33 UTC; independent numerics in `code_audit2/`): PASS WITH FIXES.
  - Required fixes 1–3: the file name in §6.4 (1); the §1.2 sentence on [ANRSY] (2); "with m = 2" in §6.5 (3).
  - One optional suggestion: a C³ sentence in §6.4.
  - Audit 2 also noted the stale `test_radon.out` references in this file, now corrected.
- **Revision 1** (writer, finished 17:46 UTC; details in `REVISIONS.md`):
  - Every required fix was applied with the auditor's exact text. The changes are on §1.2 line 90 (audit 2, Fix 2), §6.4
    line 536 (A = 1 and B), §6.5 line 545 (E) and §6.5 line 547 (C, and D = 3).
  - Where both audits fixed the same passage (A and 1, D and 3), their texts are identical and were applied once.
  - O1 and audit 2's optional sentence are covered by Fix 2 and Fix B respectively. O2 was not adopted.
  - No other statement, proof or constant changed; a word diff against version 1 shows changes on those four lines only.
  - New md5 values: `main.tex` fc13e059a9ea1c62dd4c1ab99892e919, `main.pdf` 0e79ef47eaa0e0cfceb559ba99c8df5d; 13 pp.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 fc13e059…, `main.pdf` md5 0e79ef47…, 13 pp.;
the added proof after Problem 6.3 checked by both). Credit as recorded in `targets/flotation-homothety/AUDIT.md`: Theorem 1.1 (= Theorem 9) and its corollaries
new as far as we can tell; N123 PARTIAL. Marked final 2026-12-08 09:51 PT.

(History) Version 1: awaiting two independent paper audits (finished 17:07 UTC). Both audits returned PASS WITH FIXES.

(Coordinator, 2026-12-08: `code/test_radon.out` renamed `code/test_radon_output.txt` so that it is tracked (project rule: paper outputs are .txt); content unchanged.)

(History) Revision 1 was awaiting confirmation by both paper auditors; both re-reviews returned PASS.
