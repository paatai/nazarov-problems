# Status — paper/burgers-continuity

- Target: burgers-continuity (P046-Q4, problem N171). Question of Kiselev, Nazarov and Shterenberg, Dyn. Partial Differ. Equ. 5
  (2008), 211–240, arXiv:0804.3549, Remark 1 immediately after Theorem 5.3 at the end of §5 (p. 31 of arXiv:0804.3549v1, p. 237 of
  the journal version; source `data/src/P046/main.tex`, lines 2059–2063): if u_0 ∈ H^r, 0 < r < 1/2, does the solution of
  Theorem 5.3 converge to u_0 in H^r? **Answered: yes** (Theorem A). The remark is quoted verbatim in §1.
- Paper: `main.tex` / `main.pdf`, **14 pp.** (revised after both paper audits; see `REVISIONS.md`), "On a question of Kiselev, Nazarov
  and Shterenberg: continuity in H^r, 0<r<1/2, for the critical fractal Burgers equation", author line "Curated by Paata Ivanisvili"
  (no affiliation, address or e-mail); PDF metadata: Author "Curated by Paata Ivanisvili", empty Creator and Producer, no
  `PTEX.Fullbanner`. Three pdflatex passes, log without warnings, overfull boxes or undefined references; auxiliary files
  (`main.aux`, `main.log`, `main.out`) removed. The required acknowledgment line is the last line
  before the bibliography; the paper names no company, lab or software agent anywhere else and uses no internal labels.

## Contents and status of the results
Numbering of the paper; the corresponding items of `targets/burgers-continuity/constructor_A.md` and their status from
`targets/burgers-continuity/AUDIT.md` are given in the last column.

| Item | Statement | Status |
|---|---|---|
| Theorem A (§1) = Thm. 8.2 + proof in §8 | for real u_0 ∈ H^r(𝕋), 0 < r < 1/2, no L^∞ assumption: the KNS Theorem 5.3 solution lies in C([0,∞); H^r) and sup_{t>0} [u(t)]_r² ≤ K_r [u_0]_r², K_r = 2^{1+2r} + 3^{1+2r}/(2(1−2r)) + 2^{3+4r}/3 | constructor Theorem A(a)–(c); **VERIFIED (hostile + blind, 2026-12-06 12:49 PT)**; new as far as we can tell |
| Thm. 8.2(a) | sharper form [u(t)]_r² ≤ R(u_0) + K_r C(u_0) for u_t + uu_x + Λu = 0; for the solution of (1.1) itself, C(u_0) + K_r R(u_0) (§1 comment (2), proof of Theorem A) | the optional improvement noted by the hostile audit (each error term ≤ C(u_0)/2); proved in the paper (two lines from Thm. 7.1 and Prop. 5.1); confirmed by both paper audits |
| Lemma 2.1 | [f]_r² = c_r Σ\|k\|^{2r}\|f̂(k)\|², c_r = 2π(2π)^{2r}/(Γ(1+2r) sin πr) | standard; closed form checked numerically (`constants.txt`) |
| Lemmas 2.2–2.3 | kernel formula and maximum principle for Λ; positivity ∫φ(w)Λw ≥ 0 | known (Córdoba–Córdoba, Resnick, KNS Lemma 5.1); constructor Lemma 1; verified |
| Lemmas 2.5–2.6 | Galilean invariance; smooth solutions U_ψ for ψ ∈ H^1 (from KNS Thm. 3.1) | known; constructor Lemma 3, §2; verified |
| Lemmas 3.1, 3.2, Cor. 3.4, Lemma 3.5 | L² bound; L¹-comparison, used only with constant 0; Galilean L¹-comparison Φ_{u(t_2)}(h,λ) ≤ Φ_{u(t_1)}(h+λ(t_2−t_1),λ); Oleinik bound u_x ≤ 1/(t−t_1) | known in substance (Kružkov, Droniou–Gallouët–Vovelle, Alibaud, Oleinik; for fractal Burgers on ℝ the one-sided bound is Alibaud–Andreianov, Prop. 3.1, credited after Lemma 3.5); constructor Lemmas 1′, 2, Cor. 4, Lemma 5; verified; corrected Oleinik proof confirmed by both paper audits |
| Remark 3.3 | the comparison with a constant c ≠ 0 is not available in general: explicit examples with I′(0+) = 9/5 for c = 1 and I′(0+) = (9/5)\|c\| for every c ≠ 0 | example of the blind reconstruction, extended to every c ≠ 0 (paper audit 1, R6); derivatives computed in the paper; numerics for c = 1 in `counterexample_c.txt` |
| Lemma 4.1, Prop. 4.2(a)–(c), (e) | rough solution S(t)u_0 as L¹-limit, independent of the approximation; comparison and contraction; semigroup; L² bound; Galilean reduction to mean zero | known in substance; constructor Prop. 6(a)–(c); verified |
| Prop. 4.2(d), (f) | every solution produced by the proof of KNS Thm. 5.3 (any smooth data, subsequence, p) equals −S(t)(−u_0), with the continuation for t > 1 made explicit; S(t)u_0 ∈ H^1 for t > 0 | constructor Prop. 6(d); verified (hostile audit, identification) |
| Remark 4.3 | uniqueness among solutions smooth for t > 0 that attain u_0 in L¹; uniqueness among weak solutions (KNS §5, Remark 2) left open | verified; open part not addressed |
| Lemma 4.4 | Galilean comparison and Oleinik bound for the rough solution | constructor Lemma 7; verified |
| (5.1)–(5.3), Prop. 5.1, Remark 5.2 | layer-cake splitting [f]_r² = R(f) + C(f); R(u(t)) ≤ R(u_0) for all t > 0, which uses the Oleinik bound | constructor (5.1)–(5.2), Prop. 8; verified; new as far as we can tell |
| Lemma 6.1, Cor. 6.2 | subdivision inequality N Φ_f(h,λ) ≤ Φ_f(Nh, λ−(N−1)σ); Φ_{u(t)}(h,λ) ≤ (h/(θλt)) Φ_{u_0}(h+λt,(1−θ)λ) | constructor Lemma 9, Cor. 10; verified; new as far as we can tell |
| Thm. 7.1 | C(u(t)) ≤ (1+1/M)^{1+2r} C(u_0) + A_1E_1(t) + A_2E_2(t), with E_1, E_2 ≤ C(u_0)/2 and E_i(t) → 0 as t → 0 | constructor Thm. 11; verified; new as far as we can tell |
| Lemma 8.1, Remark 8.3 | Hilbert space lemma; order of limits (t → 0 first, then M → ∞) | standard / — |
| §9.1 | the constant; optimizing θ and M in Thm. 7.1 gives about 0.94 K_r (ratio → 8/9 as r ↑ 1/2); uniformity of the optimal constant in r open | numerical minimization in `constants.txt` |
| §9.2 | extensions to the line, W^{r,q}, other dissipations (open range 1/2 < α < 3/4, 0 < r < 3/2 − 2α, by KNS Thms. 1.1, 6.1) and the inviscid equation | **not proved**; labelled as such in the paper |
| §9.3 | continuity of the data-to-solution map in H^r; uniformity of the convergence at t = 0 on bounded sets | not claimed |
| §10 | numerics (structural inequalities, Remark 3.3, Table 1: growth of [u(t)]_r for u_0 = A sin 2πx with ν > 0, not converged in ν for r ≥ 0.4; resolved computations with ν = 0: ratio 1.061 at r = 0.49 for A = 7, 1.183 at r = 0.48 for A = 10) | evidence only, stated as such; not used in the proofs |

The four points that `AUDIT.md` asks the paper to make explicit are in the paper: comparison with constant 0 plus Galilean boost
(§1 "The method", Lemma 3.2, Remark 3.3, Cor. 3.4); the Oleinik bound in the rarefaction estimate (§1, proof of Prop. 5.1,
Remark 5.2); the factor (1+1/M)^{1+2r} with M → ∞ after t → 0 (§1, Thm. 7.1, Thm. 8.2(b), Remark 8.3); the restart argument for
t > 0 (Thm. 8.2(d), with Prop. 4.2(f)). The relation to the open uniqueness question is in §1 "Uniqueness" and Remark 4.3.

## code/
All files are < 1 MB; every output is `.txt`. Python 3 with numpy, scipy, mpmath and sympy.
- `burgers.py`: Fourier pseudo-spectral ETDRK4 solver for u_t + uu_x + Λu = νu_xx (2/3-dealiasing), the H^r seminorm on the
  Fourier side, Φ_f, and R, C by quadrature in h.
- `constants.py` → `constants.txt`: symbolic check of A_1, A_2 and K_r at θ = 1/2, M = 1; closed form of c_r against quadrature
  (r = 0.1, 0.25, 0.3, 0.45; agreement to at least 13 digits); table of K_r; minimization of the constant of Thm. 7.1 over θ and
  M ≥ θ (decrease of 5.5–6.4% for 0.1 ≤ r ≤ 0.45, 10.8% at r = 0.499).
- `inviscid.py` → `inviscid_A7.txt` (`python3 inviscid.py`, about 4 min), `inviscid_A10.txt` (`python3 inviscid.py 10 8192 16384`):
  the equation with ν = 0 on two grids; spectral tail, t max u_x, [u(t)]_r²/[u_0]_r² at t = k t_s/20, 20 ≤ k ≤ 30. A = 7: resolved,
  ratio 1.061 at r = 0.49, t = 1.3 t_s (grids agree to 1.5e-12). A = 10: resolved at t = 1.15 t_s (ratio 1.183 at r = 0.48),
  under-resolved from t = 1.2 t_s on (t max u_x > 1).
- `counterexample_c.py` → `counterexample_c.txt`: Remark 3.3 (n = 1024, ν = 0): (I(t)−I(0))/t = 1.797 at t = 2.5e-4, I(0.02) = 0.0633
  > I(0) = 0.0318, boosted quantity non-increasing.
- `checks.py` → `checks_2048.txt` (`python3 checks.py 2048 0.02`): Lemma 4.4(i), Lemma 6.1, Oleinik bound, monotonicity of R; three
  data sets, r = 0.3. No violation.
- `checks2.py` → `checks2_8192.txt` (`python3 checks2.py 8192 0.004 10 0.45`): the same for u_0 = 10 sin 2πx + 3 sin(6πx+1),
  r = 0.45, plus C(u(t))/C(u_0) (up to 1.48) and the right-hand side of Thm. 7.1 (14 to 52 times C(u_0)). No violation.
- `amplification.py` → `amplification_A10.txt` (`python3 amplification.py 10 8192:0.004 16384:0.002`), `amplification_A40.txt`
  (`python3 amplification.py 40 16384:0.008 32768:0.004`): Table 1, max_t [u(t)]_r²/[u_0]_r² for u_0 = A sin 2πx (up to 2.37 at
  A = 40, r = 0.48; values for r close to 1/2 not converged in ν, as stated in §10).

## References
Sixteen items, with bibliographic data checked: KNS (journal data and arXiv number), Alibaud–Andreianov, Alibaud–Andreianov–Ouédraogo,
Alibaud, Bényi–Oh, Biler–Funaki–Woyczyński, Chan–Czubak (added in revision), Córdoba–Córdoba (2003, 2004), Dong–Du–Li,
Droniou–Gallouët–Vovelle, Kassam–Trefethen, Kružkov (with English translation), Miao–Wu, Oleinik (with English translation), Resnick
(thesis). Statements of KNS used in the paper (Theorems 2.5, 3.1, 3.2, 5.3, 6.1, 6.2, Lemmas 5.1–5.2, Step II of §5, Remark 1 after
Theorem 1.2, Remarks 1–2 of §5) were checked against `data/src/P046/main.tex` and `data/pdf/P046.txt`. The paper states that it uses
the equation and page numbers of arXiv:0804.3549v1 and gives the journal numbers ((80), (86), (96)–(98), p. 237), checked against the
journal PDF. Alibaud–Andreianov, Prop. 3.1 (Oleĭnik's inequality) was checked against arXiv:0907.3695v3.

## Status
**FINAL**: both paper audits PASS on the current version (14 pp.; re-reviews 2026-12-06 14:53 and 14:55 PT, see Audits below). All
required changes of both paper audits and most optional ones are applied; every change is recorded in `REVISIONS.md`.

## Audits
- 2026-12-06 13:36 PT: paper audit 1 (bc-e81979b8…) and paper audit 2 (bc-3f9089b5…) launched, with explicit checks of the corrected Oleinik-bound
  proof and of the sharper bound R(u_0) + K_r C(u_0) (both beyond the target's audited text).
- 2026-12-06 14:07 PT: paper audit 1: PASS WITH MINOR REVISIONS (mathematics correct, incl. the corrected Oleinik proof and the sharper bound; no
  prior answer found). Required wording: credit [AA, Prop. 3.1] for the Oleinik bound; KNS numbering = arXiv v1; abstract's 'no energy estimate';
  hedge the numerics and fix Table 1's time set; r < 3/2 − 2α in §9.2(3); soften 'false for c ≠ 0'. To be applied with audit 2's list.
- 2026-12-06 14:21 PT: paper audit 2: PASS WITH MINOR REVISIONS (Theorem A, the corrected Oleinik proof, the sharper bound and K_r confirmed with an
  independent ν = 0 solver; required: abstract 'no energy estimate in H^r'; KNS numbering = arXiv; §9.2(3) r < 3/2 − 2α citing KNS §6).
  Writer resumed with both lists.
- 2026-12-06 14:39 PT: revisions applied (`REVISIONS.md`): all required items of both audits; optional items applied except audit 1 O6
  (kinetic solutions) and audit 2 O4 (Karch–Miao–Xu, Phan–Stefanov), and parts of audit 2 O6–O7 not proved in the paper. 14 pp.
  Awaiting confirmation by both auditors.
- 2026-12-06 14:41 PT: revisions applied (REVISIONS.md; 14 pp.). New: an example (every c ≠ 0) on the comparison with a constant c — to be checked by
  both auditors. Confirmations requested from audit 1 (bc-e81979b8…) and audit 2 (bc-3f9089b5…).
- 2026-12-06 14:53 PT: audit 1 re-review: **PASS** (all six changes correct; the new c ≠ 0 example checked analytically and numerically,
  I′(0⁺) = 9|c|/5). Awaiting audit 2's confirmation.
- 2026-12-06 14:55 PT: audit 2 re-review: **PASS** (three fixes correct; c ≠ 0 example confirmed; §10 numbers reproduce). **FINAL**: both paper
  audits PASS on the current version (14 pp.).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 fbb5bf49c3c862f448a5200a1fb4f145 (before: 788ff474be55ba50e316fcf59a0dcd6c), `main.pdf` 14 pages, md5 aed8e70e6e258bd76f07b958574b48db (before: aa975bd7544826a11cd598b77905138c); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
