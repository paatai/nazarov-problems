# Status — paper/rough-burgers

- Target: rough-burgers (P046-Q3; problem N170). The question is the uniqueness of the rough-data solution of Kiselev, Nazarov
  and Shterenberg, *Blow up and regularity for fractal Burgers equation* (Dyn. Partial Differ. Equ. 5 (2008) 211–240;
  arXiv:0804.3549v1), Theorem 5.3, for u_t = uu_x − (−Δ)^{1/2}u on the circle with u₀ ∈ L^p, 1 < p < ∞. The paper quotes
  verbatim from `data/src/P046/main.tex`:
  - the introduction, TeX l. 305–310 (p. 4 of the arXiv PDF);
  - Remark 2 after Theorem 5.3, TeX l. 2065–2069 (arXiv p. 31; journal p. 237);
  - the Definition of weak solution, TeX l. 215–229 (arXiv p. 2);
  - Theorem 5.3 with (95)–(97), TeX l. 2036–2056.
  It also quotes item 2 of the open problems of Kiselev's survey (arXiv:1009.0540, TeX l. 1614; checked in the TeX source, kept in /tmp).
  Page numbers were checked in the arXiv and journal PDF texts (kept in /tmp).
- Answer, with the scope of `targets/rough-burgers/AUDIT.md` (coordinator's conclusion, 06:48 PT):
  - **No** in the distributional class: for every p ∈ (1,∞) and T > 0, distributional solutions in C([0,T]; L^p) are not unique.
    The same holds for the weak solutions in the sense of KNS. The datum is U(x) = (2/π) log tan(πx/2), which satisfies
    ½U² − H̃U = ½. It is compared with the KNS solution, which is bounded for t > 0, and with the switched family u^{t₀}.
  - Verified positive results:
    - L² stationary solutions correspond to inner functions, and bounded ones are constant.
    - Uniqueness when |u + v − 2c(t)| ≤ 2θ with θ < 1.
    - Uniqueness in the Oleinik class, for every L^p datum.
    - Lemma M implies uniqueness in 𝒲^b_p.
  - **Open:**
    - uniqueness in 𝒲^b_p (reduced to Lemma M);
    - uniqueness in the energy class;
    - uniqueness among bounded solutions of large oscillation;
    - whether a bounded or smooth datum can have two solutions in 𝒲_p.
  - The abstract, §1.3 (Table 1), §8 and §9 all say this.
- Paper: `main.tex` / `main.pdf`, **18 pp.**, titled "Non-uniqueness of rough-data solutions of the critical fractal Burgers equation".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). The PDF Author is "Curated by Paata Ivanisvili", and Creator
    and Producer are empty.
  - Built with three pdflatex passes: no warnings, no undefined references or citations, no over- or underfull boxes. Auxiliary files
    removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/rough-burgers/`:
  - `NOTE.md`, `AUDIT.md` and `constructor_A.md` (all proofs);
  - `audit_hostile_A.md` (fixes F-1, F-2, C-1, C-2, C-3, L-1, and the literature), `audit_hostile_B.md` (fixes and literature),
    and `blind_reconstruction_B.md`;
  - the companion paper `paper/burgers-continuity/main.tex` (FINAL), cited as [Iva26], with theorem numbers taken from its compiled
    aux file.
- Fixes applied:
  - F-1: (P1) in §2.5, constants are fixed points, via the uniqueness part of [Iva26, Lemma 4.1] and (S1).
  - F-2: Theorem 3.3(e), with the exact wording.
  - C-1: proof of Theorem 4.1(b); u^{t₀} ∈ C([0,T]; L²), so dw/dt = g ∈ C([0,T]; H⁻¹) and there is no singular part at t₀.
  - C-2 and C-3: Remark 4.2(i), (ii). L-1: §1.4.
  - Hostile B:
    - δ₀ ≤ δ < 4 − δ₀ in Corollary 6.2(b);
    - the line v(0) = u₀ in the proofs of Theorem 1.6 (Step 0) and Proposition 1.7;
    - no 𝒲^∞ clause (only the variant L^∞ ∩ C([0,T]; L¹) appears, in Remark 8.2, with proof);
    - Remark 6.3: the norm is 1, a supremum that is not attained;
    - F5: Remark 6.4(c); F7: Remark 7.2(c);
    - F6: no entropy formulation of Lemma M is claimed.
  - Blind B: the case θ = 1 is **not** stated. Remark 6.3 says "we make no claim about the endpoint θ = 1", and the claim that θ < 1
    "cannot be relaxed" is removed.
- Not claimed:
  - Remark 3.4 (infinite traces) and items (3), (4) of the evidence for Lemma M are marked heuristic.
  - Extensions to other orders, or to the line, are explicitly not stated (Remark 7.2(d)).
  - The θ = 1 case of Theorem 1.5.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`; constructor numbering is in brackets. "BEYOND" means beyond the
verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes: KNS introduction, Remark 2, Definition, Theorem 5.3; Kiselev's survey, item 2 | from the sources |
| Def. 1.1, 1.2 | Distributional solutions; classes 𝒲_p, 𝒲^b_p, ℰ (energy), 𝒪 (Oleinik) | definitions (as in `NOTE.md`) |
| (H1)–(H5) | Hardy-space facts; (H4) conjugate relation; (H5) q∘I ∈ H² via the harmonic majorant P[\|F*\|²] (replaces Littlewood subordination) | (H1)–(H3) standard [Duren, Ch. 1–2]; (H4) as in the constructor; (H5) proof BEYOND |
| Lemma 2.1 | Time traces for distributional solutions in C([0,T); L¹): (a) v(0) = u₀, (b) identity on [t₁, t₂] with test functions in C^∞(𝕋×[t₁,t₂]), (c) restart at t₁ | BEYOND as written (used in the constructor; proof by mollified ramps) |
| Lemma 2.2 | Galilean invariance of distributional solutions: u(x − λt, t) + λ | BEYOND (used informally in the constructor) |
| Lemma 2.3 | One-sided bound f(x+h) − f(x) ≤ κh for a.e. h ⟹ \|f − ∫f\| ≤ κ/2 a.e. | BEYOND |
| (S1)–(S8) | Facts on S(t) from [Iva26]: Prop. 4.2(a)–(f), Lemmas 2.2, 2.3, 4.1, 4.4(ii), Def. 2.4, Lemma 2.6, Remark 4.3, Theorem A = Theorem 8.2(d) | cited; numbers checked in the companion's compiled aux and TeX |
| (P1)–(P5) | (P1) constants are fixed points (F-1); (P2) mean preserved; (P3) L^q contraction; (P4) maximum principle; (P5) ‖S(t)u₀ − ∫u₀‖_∞ ≤ 1/(2t) | (P1) F-1 applied; (P5) for V is hostile A's own check; (P2)–(P5) as written BEYOND |
| Lemma 2.4 | S(·)u₀ is a distributional solution, L²_loc also for 1 < p < 2 (via (P5)); C([0,∞); L^r) for r ≤ p (weak convergence plus convergence of norms); energy class | (a) verified [Lemma 3.1] by another route (KNS (96)); the route via (P5), (b) at r = p and (c) BEYOND |
| Lemma 3.1, 3.2 | Series of q (Cauchy product), O_n bounds, boundary values q(e^{2πix}) = ½ + ½V² + iV; q conformal onto Ω, homeomorphism of the closed disc onto Ω̄ ∪ {∞} | verified [Lemma 2.1, Lemma 4.1] |
| Thm 3.3 | V: oddness, bounds (3.1), L^p, exp class iff c < π/2; sine series, H^s iff s < ½; ½V² + H̃V = ½; weak form; violation of every one-sided bound (F-2 wording) | verified [Theorem 1]; ‖V‖₂ = 1 BEYOND (one line) |
| Remark 3.4 | Logarithmic singularity, infinite traces | heuristic, marked, not used |
| Thm 1.3 = Thm 4.1 | Non-uniqueness: u^{t₀} distributional and KNS-weak solutions, in C([0,∞); L^p) ∩ C([0,∞); H^s); ‖u_KNS(t)‖_∞ ≤ 1/(2t); pairwise distinct | verified [Theorem 2]; C-1 applied; the bound 1/(2t) is from Lemma 2.3 and (P5) (hostile A checked it) |
| Remark 4.2 | What the counterexample does not touch (C-2); KNS threshold δ > ½ cannot be lowered once data are below H^{1/2} (C-3); not in BMO | verified [Remark 3.2] with fixes C-2, C-3; the explicit BMO lower bound BEYOND (one line) |
| Remark 4.3 | Scaling to circles of every length | BEYOND |
| Thm 1.4 (§5) | L² stationary solutions ⟺ constants or Im q(I*), I inner; C = Re q(I(0)) − ½, ∫u = Im q(I(0)); bounded ⟹ constant | verified [Proposition 3]; the formula ∫u = Im q(I(0)) and the (H5) route BEYOND |
| Remark 5.1(a) | Examples V(x + a), V(nx); Möbius maps give V(x′) with tan πx′ = ((1+a)/(1−a)) tan πx; for 0 ≤ a < 1 this is [JD, eq. (35)] with A = (1−a)/(1+a) (written proof via half-angle tangents) | BEYOND (hostile A checked numerically to 10⁻²⁴; `code/` checks again) |
| Remark 5.1(b) | Travelling waves W(x − ct) are Galilean boosts of stationary solutions; bounded ⟹ constant | verified in substance [Remark 4.2(c)]; the proof via Lemma 2.2 BEYOND |
| Lemma 6.1, Thm 1.5 | Scalar ODE lemma with initial term; uniqueness and the stability bound (1 − θ)⁻¹T^{1/2}‖u₀ − v₀‖₂ when \|u + v − 2c\| ≤ 2θ < 2 | verified [Lemma 5.1, Theorem 4] |
| Cor. 6.2 | (a) oscillations ≤ 4θ < 4; (b) δ₀ ≤ δ < 4 − δ₀ | verified [Cor. 5.2] with hostile B's fix |
| Remark 6.3 | The Duhamel operator has norm 1, not attained; the ratio 1 − 2(1 − e^{−L})/L + (1 − e^{−2L})/(2L); no claim at θ = 1 | norm 1 not attained: verified (hostile B, blind B); the ratio formula BEYOND (checked in `code/`) |
| Remark 6.4 | (a) Galilean invariance and other circles; (b) order λ < 1: per-mode norm (2π\|k\|)^{1−λ}; (c) ess osc S(t)u₀ ≤ 1/t, but → ∞ as t → 0 for unbounded data | (a), (b) verified [Cor. 5.2(c), Remark 5.3(b)]; (c) F5, proof BEYOND |
| Lemma 7.1, Thm 1.6 | Adjoint problem (existence, maximum principle, ‖φ_x‖ ≤ e^{κ(t₂−t)}‖ψ′‖); uniqueness in 𝒪(T) for every L^p datum, any rate κ_ε | verified [Lemma 6.1, Theorem 5] with the v(0) = u₀ line; the written Galerkin existence proof BEYOND |
| Remark 7.2 | Comments; 𝒪(T) ⊂ 𝒲^b_p(T) by Theorem 1.6 (F7) | F7 applied |
| Lemma M, Prop. 8.1, Prop. 1.7 | Lemma M ⟺ one-sided bound; Lemma M ⟹ uniqueness in 𝒲^b_p(T) | verified [Proposition 7.1] with the v(0) = u₀ line and without the 𝒲^∞ clause; Prop. 8.1 BEYOND (two lines, from Theorem 1.6 and (S6)) |
| Remark 8.2 | Under Lemma M, uniqueness also in L^∞ ∩ C([0,T]; L¹) ⊂ 𝒲^b_p for every p | BEYOND (replaces the dropped 𝒲^∞ clause) |
| §8 evidence | (1) Lemma M when the oscillations sum to less than 4; (2) no bounded stationary solutions or travelling waves; (3), (4) heuristic | (1) BEYOND (from Cor. 6.2(a), as in constructor §7); (2) from Thm 1.4; (3), (4) heuristic |
| §8 literature | AA's introduction sentence quoted verbatim; AA weak solutions are bounded by Definition 2.2; status of [KNS, DDL, MW, CC] | as in hostile B §5; neutral wording |
| §9 | Problems 9.1–9.4 | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 2.1 (time traces), as organized and proved here, including the restart property (c).
2. Lemma 2.2 (Galilean invariance at the level of distributional solutions), and its use in Remark 5.1(b) and Remark 6.4(a).
3. Lemma 2.3 (|f − ∫f| ≤ κ/2 for one-sided Lipschitz f), and (P5): ‖S(t)u₀ − ∫u₀‖_∞ ≤ 1/(2t) for every u₀ ∈ L¹ and t > 0.
   This gives the bound ‖u_KNS(t)‖_∞ ≤ 1/(2t) in Theorem 1.3(c), which hostile A also checked independently.
4. (P2)–(P4): the mean is preserved; L^q contraction for 1 ≤ q < ∞ (via [Iva26, Lemma 2.3] and Fejér means); maximum principle.
5. Lemma 2.4:
   - (a) for 1 < p < 2, the L²_loc bound obtained from (P5) (not from KNS (96));
   - (b) S(t)u₀ → u₀ in L^p itself, for every u₀ ∈ L^p, by weak convergence plus convergence of norms;
   - (c) S(·)u₀ ∈ ℰ(T), with the bound (T + 1/(4π))‖u₀‖₂².
6. (H5): F ∈ H², ω: 𝔻 → 𝔻 ⟹ F∘ω ∈ H², via the harmonic majorant P[|F*|²]. It is used in Theorem 1.4 in place of Littlewood's principle.
7. Theorem 3.3(c): ‖V‖₂ = 1. Remark 4.2(ii): the explicit lower bound for the mean oscillation of U.
8. Theorem 1.4: ∫u = Im q(I(0)).
9. Remark 5.1(a): the identification of the Möbius members with Joulin–Denet's family [JD, eq. (35)] for 0 ≤ a < 1, A = (1−a)/(1+a),
   with the written proof via half-angle tangents. The range 0 < A ≤ 1 is taken from `code_auditA/jd_family.py`, since the JD paper
   itself was not re-read.
10. Remark 4.3: Theorem 1.3 on circles of every length, by scaling.
11. Remark 6.3: the closed-form ratio for f = e^{2πikx}1_{(0,T)} and the lower bound 1 − 2/L.
12. Remark 6.4(c): ess osc S(t)u₀ → ∞ as t → 0 when u₀ ∉ L^∞. The comment after Corollary 6.2 that ess osc S(t)u₀ → δ₀ for bounded data.
13. Lemma 7.1: the written Galerkin existence proof, and the smoothness of the adjoint solution up to the endpoints.
14. Proposition 8.1 (Lemma M is equivalent to a one-sided bound on (t₁ + ε, t₂)).
15. Remark 8.2: under Lemma M, uniqueness in L^∞(𝕋×(0,T)) ∩ C([0,T]; L¹), and its inclusion in 𝒲^b_p(T).
16. §8, evidence item (1): the conclusion of Lemma M when esssup_t osc v(t) + osc v(t₁) < 4.

## References
Sixteen items.
- [KNS08]: checked against `data/src/P046/main.tex` (arXiv TeX) and the arXiv and journal PDF texts (in /tmp). The checks cover:
  - the quotes and their pages;
  - Theorems 2.8, 3.1, 3.2 and 5.3;
  - the equation numbers (79), (85), (95)–(97), shifted by one in the journal version;
  - the weak-plus-norm argument on p. 31.
- [Iva26] (companion): `paper/burgers-continuity/main.tex`, compiled in /tmp to read off the theorem numbers. Numbers used: Lemma 2.2 (Λf ≥ 0 at a maximum),
  Lemma 2.3 (positivity), Def. 2.4, Lemma 2.6, Lemma 4.1 (uniqueness of U_ψ), Prop. 4.2(a)–(f), Remark 4.3, Lemma 4.4(ii),
  Theorem 8.2(d) = Theorem A. Cited in the required form "Curated by Paata Ivanisvili, ..., 2026".
- [AA10]: arXiv:0907.3695v3 text (in /tmp); the paper cites the numbering of this version and says so in the bibliography. The checks cover:
  - the introduction sentence on λ = 1 (verbatim; their references [24], [15], [27], [12]);
  - Definition 2.2 (weak solutions in L^∞); hostile A calls it Definition 2.4, but v3 numbers it 2.2;
  - Theorem 1.1, Propositions 3.1 and 5.2, Remark 3.1, and the limits ±1 in (5.3), which appear in the proof of Proposition 5.2.
- [Kis10]: arXiv:1009.0540 TeX (in /tmp): item 2 of "Conclusions and some open problems".
- [TFH85]: eq. (4.22) as an integral, per hostile A's reading of the scan (not re-read here).
- [JD08]: §IV closed form, §V formal check, eq. (35), per hostile A §J and `code_auditA/jd_family.py` (not re-read here).
- [MM92], [Røn93]: per hostile A §J. [CdR15]: arXiv number per `AUDIT.md` and hostile B §5.
- [DDL09]: abstract only (as hostile B), and the paper says so.
- [CC10], [MW09]: per hostile B §5.
- [Ali07], [DGV03], [Ole57], [CC10], [DDL09], [MW09], [KNS08]: bibliographic data copied from the companion paper's bibliography.
- [Dur70]: cited for chapters 1–2 only, without theorem numbers.

## Reproducibility (`code/`)
`code/check_rough_burgers.py` runs single-threaded in about 2 s (Python 3, mpmath); its output is `code/check_rough_burgers.txt`, and all
42 checks pass. It checks:
- Lemma 3.1(a): the Cauchy-product coefficients (exact rationals, n ≤ 40) and the bounds on O_n (n ≤ 10⁵).
- Lemma 3.1(b): the boundary values of q. Lemma 3.2: q(𝔻) ⊂ Ω at 2000 random points.
- Theorem 3.3:
  - the bounds (3.1);
  - the sine coefficients (k = 1, 2, 3, 10, 50);
  - the identity ½V² + H̃V = ½ at six points, with H̃ computed as a principal-value integral (errors ≤ 4·10⁻³¹);
  - ‖V‖₂ = 1;
  - the weak form for six trigonometric test functions.
- The BMO lower bound of Remark 4.2.
- The Möbius members against V(x′) and against [JD, eq. (35)] (a = 0.05, 0.4, 0.8; errors ≤ 2·10⁻²⁴). The identity
  ½u² + H̃u = Re q(−a) − ½ and ∫u = 0 for a = 0.4.
- The ratio formula of Remark 6.3.

## Status
Version 1 written 2026-12-07 (main.tex and main.pdf in this directory). Statements beyond the verified list: items 1–16 above.

**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 87c6befd…, main.pdf md5 a5513437…, 18 pp.).
- Every required change of both audits is applied (audit 1 R1, R2; audit 2 R1, R2), and the optional ones except audit 1 O1.
- The θ = 1 case of the oscillation theorem is not claimed.
- Current files: `main.tex` md5 87c6befd1bd1d5ab6cb8d255850fbe0d, `main.pdf` md5 a551343778518a9202aa30bf12eb61cb (18 pp.).

## Audits
- 2026-12-07 07:43 PT: paper audit 1 (bc-1a4cf04d…) and paper audit 2 (bc-82290903…) launched (time box ~3 h). Blind checks of the statements beyond
  the verified list, derived before reading the paper's proofs: audit 1 items 1–8; audit 2 items 9–16.
- 2026-12-07 08:08 PT: paper audit 2 (bc-82290903…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 9–16 all VALID by independent
  derivation (the Joulin–Denet eq. (35) family with 0 < A ≤ 1 checked against their arXiv source); Theorems 1.3–1.6 and §§2–8 correct; every
  `targets/rough-burgers/AUDIT.md` fix applied; `code/` reproduces exactly; quotes, theorem numbers and Crossref data correct; clean build; no
  θ = 1 claim. Not checked (sources unreachable): TFH eq. (4.22) number, the content of DGV, the Dong–Du–Li abstract, KNS journal numbering.
  Required R1 (Remark 4.2(i), l. 505: "The whole family {u^{t₀}} is excluded" is false for u⁰ — "All members u^{t₀} with t₀ > 0 are excluded"),
  R2 (§1.4, l. 221: the claim on infinite one-sided limits rests on a heuristic remark — "a heuristic computation (Remark 3.4) indicates that");
  optional O1–O9.
- 2026-12-07 08:11 PT: paper audit 1 (bc-1a4cf04d…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** Items 1–8 all VALID by independent
  derivation (extra numerical check of ∫u = Im q(I(0)) with complex Möbius parameters); Theorems 1.3–1.6, Prop. 1.7 and §§3–8 correct, every
  AUDIT.md fix applied, no θ = 1 claim; scripts byte-identical (42/42); KNS quotes verbatim with correct pages; clean build. Required R1 (l. 221:
  heuristic wording; "in L²"), R2 (l. 56: (85) → (86) in the journal-numbering sentence); optional O1–O5.
- 2026-12-07 08:11 PT: revision round 1 applied by the coordinator (all required changes; optional changes except audit 1 O1); see `REVISIONS.md`.
  Re-reviews by both auditors launched.
- 2026-12-07 08:17 PT: re-reviews (round 1): paper audit 2 **PASS** (its R1, R2, O1, O3–O9 applied; audit 1's changes correct; journal numbering
  (85) → (86) and Remark 2 on p. 237 confirmed against the journal text; clean build; PDF matches the logged md5); paper audit 1 **PASS** (its R1, R2,
  O2–O5 applied; Remark 8.2's new statements correct; clean build). Paper marked FINAL.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 35471c8ea599ff0857a34c9a49ffd04b (before: 87c6befd1bd1d5ab6cb8d255850fbe0d), `main.pdf` 18 pages, md5 26ad17a931b7e157239e07f6b17ca88d (before: a551343778518a9202aa30bf12eb61cb); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
