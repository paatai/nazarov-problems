# STATUS — paper/ad-regular-zbar-kernel

Status: draft (awaiting two paper audits)

- Title: *Singular integrals with kernel z̄/z² on self-similar sets*
- Problem: N053 (P094-Q1; question of Jaye and Nazarov, IMRN 2018, §1). The question is **not** answered. The paper excludes
  SSC self-similar sets (all kernels in span{z̄/z², z/z̄², 1/z, 1/z̄}, in particular every k_t). Non-self-similar AD-regular sets
  and self-similar sets with touching pieces remain open (§11 of the paper).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or e-mail
  addresses. A grep of the whole folder for company and product names, e-mail patterns and URLs finds only that line.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `b8aa2cebde7c68624e15e389c96f51b5` | amsart |
| `main.pdf` | `4447563bda88ceac88e30065b3103cf6` | **17 pages** |
| `code/indep_cm.py` → `code/indep_cm.txt` | | the audit's independent fixed-point integrals (Table 1), ~2 s |
| `code/ssc_tools.py`, `code/twisted_scan.py` → `code/twisted_scan_{H7,T3,Sq4}.txt` | | energy ratios (§10) |

Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023), three `pdflatex` passes in `/tmp`. The log has no warnings, no undefined
references or citations, and no overfull or underfull boxes (the two overfull boxes of the first build, 21.5pt in Table 1 and 56pt
in the energy paragraph, were removed). PDF metadata: Title "Singular integrals with kernel conj(z)/z^2 on self-similar sets",
Author "Curated by Paata Ivanisvili", Creator and Producer empty.

Reproducibility (Python 3.12.3, numpy 2.5.5, scipy 1.18.1), run inside `code/`:
`python3 indep_cm.py` (2.1 s), `python3 twisted_scan.py T3 8` (33 s), `python3 twisted_scan.py H7 5` (4 min),
`python3 twisted_scan.py Sq4 7` (4 min). Re-run from a scratch copy of `code/`, all four reproduce the shipped `.txt` files byte
for byte. The H7, T3 and Sq4 outputs are identical to `targets/ad-regular-zbar-kernel/code_B/`, and `indep_cm.txt` is identical
to `code_hostile_B/`.

## Numbering map (paper ↔ verification passes)

| paper | constructor B (v3) | blind B2 / blind B (level 1) | hostile B |
|---|---|---|---|
| Theorem A (finite G; witness; p.v. fail a.e.) | Theorem B | L1–L6, Theorem B (§§2–8) | Theorem B: valid |
| Theorem A (any G) | Theorem B∞ | M1–M3 (§§9–11) | Theorem B∞: valid |
| Theorem B | Corollaries B′, 6.4 | Corollary B′ (§8, repaired), M4 (§12) | Corollaries B′, 6.4: valid |
| Proposition C | Proposition 5.1 | level 1: S1 | Proposition 5.1: valid |
| Proposition D | Huovinen discussion | level 1: S5 | §3 (flatness; frozen sets H_m) |
| Lemmas 2.4, 2.7, 2.8, 2.11–2.13 | §§2–3 preliminaries | F-lemmas (F1–F9), §12.2 | checked in constructor's form |
| Lemma 3.1, Remark 3.2 | CM criterion with rotations | L1, L1′ (vector form), CM-step table | valid (scalar K) |
| Lemmas 4.1, 4.2 | cone measure / cone field | L3 | valid |
| Lemmas 5.1–5.6, Proposition 5.7 | rigidity, ∂²_z̄K = −π∂_zδ₀, commutator | L4, L5, L5′, Lemma R, L6 | valid |
| Lemmas 6.1, 6.2, Corollary 6.3 | density, cone-field identities | Lemma D, L2, B′ steps 3–4 | valid (W_0 form) |
| Lemmas 7.2, 7.3, 7.6, 7.7 | Theorem B∞ / Corollary 6.4 steps | M1, M2, M3, M4 | valid |

## Item table (verification source of each statement)

"both" = hostile audit B and blind reconstruction (B2, or B level 1 where stated); "hostile-only"; "blind-only"; "new in the
paper" = written by the paper writer and not checked by any pass. Items marked (†) in the paper are the hostile-only remarks.

| paper item | statement | source |
|---|---|---|
| Theorem A, finite G, unboundedness | T_K unbounded on L²(μ′) for every AD-regular μ′ with supp E | **both** |
| Theorem A, any G | the same with irrational rotations / reflections | **both** (hostile B∞; blind M1–M3) |
| Theorem A, second part | a witness w with Φ(w) ≠ 0, T*1 = ∞ a.e., p.v. fail a.e. | **both** for a witness with ε_w = id (constructor's form); the stated refinement "S_w is a homothety" (L_w = id) is **blind-only** (B2 §8 steps 3–4 with k = K) |
| Theorem B, finite G | every k ≠ 0 in span{K, K̄, C, C̄} | **blind-only** for the vector-kernel proof used (B2 repair); the hostile checked the constructor's route, given as Remark 6.4 (†) |
| Theorem B, any G | the same | **both** (hostile Cor. 6.4; blind M4) |
| Proposition C | sector criterion; vertex of the hull is a fixed point | **both** (hostile Prop. 5.1; blind level 1 S1) |
| Remark after Prop. C | π/3 cannot be replaced by 2π/3 (hexagon H_7(r_0^*)); condition not necessary (four-corner set) | **new in the paper**, numerical (uses Table 1) |
| Proposition D, first part | no self-similar subset of E_H has positive length; E_H not self-similar | **both** (hostile flatness argument, which the paper follows; blind level 1 S5, different argument). The derivations of (H1)–(H3) and Lemma 9.1 are written out in the paper (**new details**) |
| Proposition D, second part | frozen sets H_m are SSC; T_{k_{-1}} unbounded | **hostile-only** (§3.3, sign argument and numerics). The SSC check via the rectangle Q and the null-set argument for the sign are **new details** |
| Lemma 2.4 | basic facts (a)–(e) | **both** (blind F-lemmas; hostile on constructor's equivalents) |
| Remark 2.6 | "E not contained in a line" is automatic (density-point argument) | **new in the paper**, unaudited (not used: the hypothesis is kept in all statements) |
| Lemmas 2.7, 2.8 | blocks; cylinder integrals (KF), (KF′) and bounds | **both**; constants re-derived by the writer |
| Lemmas 2.11, 2.12, 2.13 | Cotlar; ball estimate; pure unrectifiability | **both**; constants re-derived (see flags) |
| Lemma 3.1 | extended CM criterion, vector form | scalar K: **both**; vector form: **blind-only** (L1′) |
| Remark 3.2 | which CM steps change | **blind** (B2 table; blind level 1 noted that CM's Thm 2.3 is stated for rotation-free IFS) |
| Lemmas 4.1, 4.2 | cone measure; cone field, bianalytic extension | **both** |
| Lemmas 5.1–5.4, 5.6 | Taylor rigidity; connected complement (Hurewicz–Wallman); ∂²_z̄K = −π∂_zδ₀; P-field; commutator | **both** |
| Lemma 5.5 | support-rigidity Lemma R | **blind-only** (B2 repair of the Weyl-lemma step) |
| Proposition 5.7 | the two cone fields do not differ by a constant | **both** (packaging of L5/L6 by the writer) |
| Remark 5.8 (†) | elliptic alternative to Lemma R | **hostile-only** |
| Lemma 6.1 | density of {S_a p : L_a = id} | **both** (blind Lemma D is in this form) |
| Lemma 6.2, Corollary 6.3 | cone-field identities; witness in W_id for every k | for K with W_0: **both**; W_id form and general k: **blind-only** |
| Remark 6.4 (†) | capture-word route to Theorem B, finite G | **hostile-only** |
| Lemma 7.2 | M1 bound A_0 ≤ 2Θ + C_osc + 3/δ_1 | **both** (constant re-derived) |
| Lemma 7.3 | twisted Livšic: Lipschitz solution of h = F + Uh | **both** |
| Lemma 7.6, proof of Thm A (any G) | spiral cones J = 11, J′ = 22 | **both** |
| Lemma 7.7, proof of Thm B (any G) | rotation averaging; MMV excludes the Cauchy part | **both** |
| Remark 7.8 (†) | kernels z̄ⁿ/zⁿ⁺¹ | **hostile-only** |
| Table 1 | fixed-point integrals (four-corner, H_7(r_0^*), H_m) | output of the hostile's independent code; the hostile reports agreement with the constructor's code; re-run by the writer (identical) |
| §10 energy ratios | J_L(K)/J_L(C) on rotated families | constructor's numerics, re-run by the writer (identical); the heuristic link to boundedness is neither proved nor audited |
| §1.1–1.2 | JN quote; literature (MMV, David–Léger, CMPT, Chunaev, CMT, Huovinen, CM, CU, David 2001, Chousionis 2009, Jaye–Merchán, Mattila) | from NOTE.md §§1–3 and hostile §§1, 8; the JN quote was checked by the writer against the arXiv TeX source (`data/src/P094/`) |
| §1.5 novelty | "new as far as we can tell" for K, K̄, rotated k_t with t ∈ [−√2, −t₀], Re(aK + bC) with a b̄³ ∉ ℝ; Theorem A in this generality | coordinator verdict + hostile §8 searches (dated 2026-12-06/09) |

## Hostile-audit minor fixes applied

1. **Huovinen wording.** [Huo01] gives principal values a.e. (Thm 3.1) and L² boundedness on a subset F ⊂ E_H with H¹(F) > 0
   (Cor. 3.8, via Tolsa 2000). The phrase "bounded on L²(H¹|_E)" is quoted only as Jaye–Nazarov's description.
2. **Novelty outside the window.** Rotated k_t with t outside [−√2, −t₀], and span{C, C̄}, are stated as already covered by
   known rectifiability theorems. Novelty is claimed only for K, K̄, the window, and combinations with a b̄³ ∉ ℝ, crediting
   CM14 Remark 2.5 for particular gaskets.
3. **David 2001** cited (§1.2 and §1.5), together with Jaye–Merchán 2021 and Mattila's survey (hostile item M3).
4. The extension of CM's criterion to rotations and reflections is proved (Lemma 3.1), not cited, and Remark 3.2 lists the
   changed steps. This was the remark of blind level 1.

## Things I am unsure about (for the paper audits)

1. **Huovinen 2001 was not read by the writer.** The construction in §9 (including the growth condition
   m_{k+1} > (16^{k+4} m_0⋯m_k)², the numbering Thm 3.1 / Cor. 3.8, and "compact, AD-regular, purely unrectifiable") is taken
   from the hostile audit, which read the journal PDF. (H1)–(H3) are derived from that description.
2. **David 2001 and Jaye–Merchán 2021** are described from the hostile audit, and the writer has not read them. Jaye–Merchán is
   listed as a 2021 preprint; its publication status was not checked.
3. **Theorem numbers in books**, taken from the passes and not checked: Hurewicz–Wallman (sum theorem Thm II 2;
   non-separation, Ch. IV) and Mattila 1995, Thm 15.19 (approximate tangents). Livšic 1972 is cited from memory. The proof of
   Lemma 7.3 is self-contained.
4. **JN quote location**: "[JN18, §1], p. 2 of the arXiv version". The published page was not checked. One sentence is omitted
   ([…]) and the reference numbers are renumbered.
5. **Constants re-derived by the writer** differ from the passes. Lemma 2.12 has c₀/δ₁ (blind: 4c₀/δ₁), the proof of Lemma 4.2
   has 16ρ_Q (blind: 10), and C_osc = 20Ac₀D/δ₁ in general (blind: 52AD/δ₁ for K). Only finiteness is used, but the audits
   should recheck.
6. **Writer additions not covered by any pass**: Remark 2.6; the remark after Proposition C; the SSC and null-set details in
   Proposition D; the explicit witness J = 1^N, J′ = 2^N in Corollary 6.3, which follows blind B2 §8 but is written as a
   standalone corollary.
7. **Numerics**: the bounds exclude floating-point rounding. The π/3-periodicity of the H7 ratios was observed only on multiples
   of π/12. The four-corner energy ratio (0.0032) moved by about 6% under extrapolation. The vanishing at r_0^* holds within the
   Table 1 bounds (≤ 3.0·10⁻¹⁰). Exact vanishing at a nearby r_0 follows from a sign change and continuity in r_0.
8. pdftitle renders z̄ as "conj(z)" in the PDF metadata.
9. Bibliographic details (volumes, pages, arXiv numbers) come from the passes and the JN source. They were not checked
   against MathSciNet.

## Sources read (md5)

- `targets/ROLES.md` 29591905c29f7e8ce274ec770f358e29
- `targets/ad-regular-zbar-kernel/AUDIT.md` 9c615b466aa92ead168d48d093e1c0fa
- `targets/ad-regular-zbar-kernel/NOTE.md` fd67490a8154d800f0babde93ae95d02 (§§1–3)
- `targets/ad-regular-zbar-kernel/constructor_B.md` 9b991bbf3167026f0c016d3174db845c (v3)
- `targets/ad-regular-zbar-kernel/blind_reconstruction_B2.md` 6d9a999835228b08742d93b36dc3da4a
- `targets/ad-regular-zbar-kernel/blind_reconstruction_B.md` 63ada2d3eaaa0acdb0fd4926aaba944f
- `targets/ad-regular-zbar-kernel/audit_hostile_B.md` 58f4bbce9bd1a0ed5db1a9a04f3c3948
- `problems/N053-an-ad-regular-purely-unrectifiable-measure-with/problem.tex` 0f11ee140ace4e68e655f75684257735
- `data/src/P094/ThreerotationsJulyPV.tex` 008567a2270e782c8c6b7c8d97a7ddec (JN arXiv source; quote and bibliography)
- house style: `paper/bounded-onb-exponentials/main.tex`

No git commands that write were run. Files were written only in this folder (`main.tex`, `main.pdf`, `STATUS.md`, `code/`)
and in `/tmp`.
