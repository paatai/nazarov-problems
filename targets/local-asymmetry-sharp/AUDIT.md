Curated by Paata Ivanisvili

# AUDIT — target `local-asymmetry-sharp` (N081 and N083(a); fourteenth pass, analytic functions and evolution questions)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`; the constructor (own choice within its area) chose N081 at 12:54 PT.

## Constructor A (bc-b9112bfb; delivered 13:26 PT)
`constructor_A.md` md5 9eef120d2e0b8f190ec599116855df35, 445 lines; `code_A/check_similarity.py` (evidence only).

**STATUS: PROVED** (constructor), complete answers to N081 and to question (a) of N083.

**Theorems.**
- **Theorem 2** (Schrödinger form): ΔF + qF = 0 in the unit disc, ‖q‖_∞ ≤ 1/8, F(0) = 0 ⇒ Area{|z| < 1/4, F > 0} ≥ c/log(3 + β), β the doubling
  exponent; NPS Theorem 3.2 without (log log)^{−1/2}.
- **Theorem 3** (N081): on every closed C^∞ surface ratio(f, D) ≥ a/log λ for every λ ≥ 3 and every disc D with {f > 0} ∩ ½D ≠ ∅.
- **Theorem 4**: for λ ≥ λ_0(g) and radius R ≥ λ^{−1/2}, ratio ≥ (b/log λ)(1 + log min(R√λ, log λ)).
- **Corollary 5** (N083(a)): a ratio ≤ C/log λ_i forces r_i = O(λ_i^{−1/2}); on 𝕊² the admissible sequences of radii are exactly those with
  sup r_i√λ_i < ∞ (with the verified item (D) of the N083 sheet).

**Method.** F = φu; g = φu + iv/φ satisfies ∂̄g = (∂̄ log φ)ḡ; similarity principle g = e^sG with |s| ≤ 1/2, G holomorphic, G(0) = 0; F > 0 where |arg G| < π/3;
sector theorem of Nazarov–Sodin (2004). Theorem 4: growth of the doubling exponent along chains of zeros, and counting of cells at all scales.

**Launched 13:38 PT:** hostile audit A (bc-8e7c34ae), blind A at level 1 (bc-91f96be2; claims A1–A5 in `blind_statements_A.md`), both due 14:55 PT.

## Hostile audit A (bc-8e7c34ae; 14:03 PT; `audit_hostile_A.md`, md5 3f85bc500cd818ab96bc49780c158880)
**Everything VALID** (Corollary 5(ii) after a one-word fix). Every line, constant and radius of §§2–7 was recomputed; the similarity principle was tested with independent code in the extremal case |∇log φ| = ½. Fixes:
- **F1**: Corollary 5(ii) needs degrees n_i ≥ 1.
- **F2** (credit): the conjugate function and the ∂̄-equation are in Kenig–Silvestre–Wang (2015), §2, for Landis' conjecture; cited on the sheet.
- **F3–F5**: the N083 sheet answers its last open point; the sector theorem of Nazarov–Sodin (2004) is listed among the known results; the charts are chosen once.
- **R1** (an improvement found by the auditor, NOT verified): log can be replaced by log² in Theorem 4. **R3**: one sentence on the N082 sheet had to change (done).

Literature: no source implies the results. The combination of the similarity principle with a sector of opening less than π is new as far as the auditor can tell; both ingredients are known.

## Blind reconstruction A (level 1; bc-91f96be2; 14:18 PT; `blind_reconstruction_A.md`, md5 3dbb643fd3e6e750758531bdc2885fc6)
**A1–A4 VALID, with complete proofs by a different route; A5: no prior source found.** The quasiregular map w = u + iv of Nazarov–Polterovich–Sodin is kept, but no area is moved through a quasiconformal map. Growth is measured by the
largest number of solutions of w = ic, c real. If this number does not double from r to r + 5ρ, the inverse branches of w at its zeros, continued along rays, give disjoint channels in {u > 0}, each of area at least
cρ²/ν by a length–area estimate, together at least cρ². For larger discs the same lemma is chained over unit steps from a well-chosen zero. No correction to the statements; n_i ≥ 1 is needed in A4(ii), as in F1.

## Coordinator's verdict (14:26 PT)
**N081: solved, answer yes.** On every smooth closed surface the ratio is at least a/log λ, without the double logarithm. **N083(a): solved.** The wavelength is the slowest possible scale: on the round sphere a sequence of radii is admissible if and only if
r_i√λ_i is bounded; with the earlier passes both questions of N083 are answered. The two proofs are independent and share only the factorization F = φu and the Donnelly–Fefferman estimate. I read both and agree. Sheets N081, N083 and N082 (one remark) changed 14:26 PT.

## Extensions under review (launched 14:26 PT; nothing on the sheets yet)
- **E1**: the lower bound c(K)/log(3+β) for the real part of every K-quasiregular map, hence for all planar equations div(A∇u) = 0 with measurable coefficients (remark after Theorem 4.2 in `blind_reconstruction_A.md`).
- **E2** = R1 of the audit: ratio ≥ (b/log λ)(1 + log² min(R√λ, log λ)).
- Hostile audit B (bc-019c1e60), due 15:35 PT; blind B at level 1 (bc-6762e399; claims B1–B4 in `blind_statements_B.md`), due 15:40 PT.

## Hostile audit B (`audit_hostile_B.md`, md5 aea7f46145f83fa14328dc0a97f0ff41) and blind reconstruction B (`blind_reconstruction_B.md`, md5 cea888e525246992a6ac706c7920edfa)
- **E1**: VALID WITH FIXES (F1–F5; every fix is written out in §2 of the audit; the symmetry of A is not needed). Blind: B1, B2 VALID by a complete independent proof, which gives every sector of values.
- **E2**: VALID (F6: constants in the last step). Blind: B3 VALID. B4: nothing found in print; the counting lemma behind the square is known on the square grid (Balister et al., PNAS 2018, Theorem 4) and is now cited.

**STATUS of both extensions: VERIFIED**, 15:36 PT. Sheets N081 and N083 changed with the auditor's diffs, plus the citation required by the blind reconstruction and Logunov's talk of 2022.
The paper `paper/local-asymmetry-sharp/` contains both extensions; its two paper audits are running. *(Added on 31 December 2026: final since 21 December 2026, 16:22 PT, after two independent paper audits.)*
