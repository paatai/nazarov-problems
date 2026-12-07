STATUS (2026-12-07 21:47 UTC): paper audit 1 COMPLETE. Verdict: PASS WITH MINOR REVISIONS (required R1–R5, optional O1–O6).
Audited version: `main.tex` md5 da5cab24dce18c56687516e10a87f974 (checked at start and end), the committed `main.pdf`, and
`STATUS.md` as of 21:18 UTC. `AUDIT_paper_2.md` and `code_audit2/` were not read.

# Paper audit 1: `paper/intersection-twisted/main.tex`

"Periodic and twisted fixed points of the intersection body operator, and its dynamics on convex bodies", 16 pp.

Sources used: `targets/ROLES.md`; `targets/intersection-twisted/` (`NOTE.md`, `AUDIT.md`, `audit_hostile.md`,
`blind_reconstruction.md`, `blind_statements.md`); `data/pdf/P076.txt` (FNRZ, published); `data/src/P068/main.tex` (FNRZ, arXiv).
Third-party texts I downloaded are in `/tmp/pa1_it/`: MSY arXiv v4, Lin 2026, Spektor 2026, Saroglou–Zvavitch, Alfonseca–Kim,
and the published Wei–Wang–Lu article. My build and the rerun of `code/` are in `/tmp/pa1_it/build` and `/tmp/pa1_it/run`.
Nothing was written in the repository except this file.

## Summary
- I re-derived every proof in §§2–7 line by line and found no mathematical error. Every statement in the paper is either on the
  verified list of `AUDIT.md` or is one of the nine items listed in `STATUS.md` as beyond it. All nine are valid; item 8 needs a
  corrected cross-reference (R2).
- The credit in §1.3 matches `audit_hostile.md` and the coordinator's conclusion in `AUDIT.md`:
  - Lemma 3.1 is known in substance (Wei–Wang–Lu Theorem 4.2 at i = 0, with an index misprint; Lin (7.3));
  - the scalar case of Theorem A follows from Lin together with MSY;
  - the twisted case, Propositions 4.1 and 4.3, Corollary 4.4, Theorems B–D and Lemma 6.5 are new as far as we can tell.
  One credit sentence understates the overlap with Lin (R3).
- Citations: all checked items are accurate except the title of [FNRZ10] (R1).
- The code reruns reproduce every number in §8. One sentence in §8.2 contradicts Table 2 (R4).
- The build is clean, and the metadata, author line and acknowledgment are as required.
- Writing is clear and careful. The abstract says "the answer is yes" right after a question whose literal answer is "no" (R5).

## Duty 1: statements, proofs and credit

### Scope
I compared the paper's statements with the verified list (`AUDIT.md`: blind T1–T6, hostile audit) using the table in `STATUS.md`,
and checked that the table matches the compiled numbering. Nothing goes beyond the verified list except the nine flagged items
(Duty 2). The heuristic material (constructor §6.5(c)–(d) and `NOTE.md` C10) is not claimed:
- Remark 7.5 is titled "a heuristic, not used anywhere";
- it says the cylinder/disc family is not invariant, that the exact cylinder/disc model is "not accurate even at leading order",
  and that no quantitative conclusions are drawn (F4);
- it states no model constant;
- §8 opens with "evidence only; nothing in Sections 2–7 depends on them";
- the false claim "the model improves as r → 0" (F5) is absent.

### §1 (statements and credit)
- Theorem A, Corollary 1.2 and Theorems B–D are stated exactly as verified, with the right hypotheses: n ≥ 3, star bodies with
  continuous positive radial function, and no symmetry assumed in Theorems A, C and D.
- Further remarks in §1 that are correct:
  - the Borel-set extension (Remark 3.3);
  - "This settles Question 1.1 when m ≤ 2 and T is a multiple of the identity" (IK = cK implies I²K = c'K);
  - the Busemann-inequality remark ("we do not use this");
  - "Theorem B does not need [FNRZ]".
- §1.3 credit:
  - Lemma 3.1: the description of Wei–Wang–Lu is accurate. As printed, (4.3) uses W̃_{n−i−1} with the exponent i. For i = 0
    its two sides scale as λ^{n−1} and λ^{(n−1)²} under K ↦ λK, so it is not dilation invariant. Their proof, (3.1) followed by
    (2.9), gives the inequality with W̃_i and the exponent n − i − 1, which at i = 0 is Lemma 3.1.
  - Lin (7.3) at m = n − 1 and Lin (1.6) are quoted correctly.
  - The duality with Schneider's inequality is described accurately.
  - The Lutwak–Zhang mechanism is cited without a proposition number, as reported by the hostile audit (Prop. 2.7 there).
  - Scalar case: the derivation from Lin's Theorem 1.2 (n ≥ 2, 1 ≤ m < n, star bodies without symmetry) and MSY is correct,
    including the doubling I^rK = cK ⇒ I^{2r}K = c'K. Lin indeed does not state the consequence for I; his only use of MSY is
    to explain why his ball theorem stops at m ≤ n − 2.
  - "Theorem A should therefore be regarded as a short consequence of known results" matches the hostile audit.
  - Defect (R3): the sentence "For T = c Id and an even period, Proposition 4.1(a) is contained in ... [Lin26, Theorem 1.2]" is
    narrower than what the previous paragraph of §1.3 shows. For T = c·Id every period is covered after doubling. For general T,
    (a) is the first half of the proof of Theorem A, which the hostile audit calls "a three-line corollary of the known
    inequality, GL-invariance and MSY".
  - The precedents for Theorem B match the hostile audit's list: LaSalle, Saroglou–Zvavitch Theorem 1.3, and Alfonseca–Kim
    Theorem 2.

### §2
- Lemma 2.2: correct, including the continuity proof via V_k, where ‖V_k − Id‖ = |u_k − u|.
- Lemma 2.3: the prism proof is correct. The height of AP over u^⊥ is ⟨Av, u⟩ = |A^tu|, and homogeneity gives
  ρ_{IK}(A^tu) = ρ_{IK}(v)/|A^tu|.
- Corollary 2.4: (b) by induction with (A^{(m)})^{−t} = A^{(m+1)}; (c) because |I(AK)| = |det A|^{n−1}|IK|.
- Lemma 2.5: correct. The slab proof uses the coarea density (1 − t²)^{(n−3)/2}, which is at most (1 − ε²)^{−1/2} also for n = 2,
  and the bound |θ − w| ≤ 2|t|.
- Corollary 2.6 and Lemma 2.7: correct; the equality case of Hölder follows from continuity and positivity.
- Lemma 2.8(a)–(e): all elementary and correct.
- Lemma 2.9:
  - (a): v_{n,2l} = ∏(1 − (n−2)/(n+2i−3)), and the integral comparison is correct.
  - (b): Jensen plus self-adjointness.
  - (c): injectivity on even functions.
  - n = 3 sharpness: v_{3,2l} = binom(2l,l)4^{−l} ~ (πl)^{−1/2}.

### §3
- Lemma 3.1: correct for n ≥ 2. It gives |IK| = Ṽ(K, I²K) ≤ |K|^{(n−1)/n}|I²K|^{1/n}, with equality iff I²K = cK.
- Remark 3.2 (n = 2): correct (Duty 2, item 1).
- Proof of Theorem A: correct. The chain β(K) ≤ … ≤ β(I^mK) = β(TK) = β(K) gives equality at the first step; then Lemma 3.1 and
  MSY Theorem 1.1 apply. The sentence after the proof, about β(I^mK) = β(K) and about ellipsoids solving I^mK = TK, is correct.
- Proof of Corollary 1.2: correct, including the Borel-set variant.
- Remark 3.3: correct except for one wrong cross-reference (R2; Duty 2, item 8). My reading of MSY Remark 1.4 (arXiv v4,
  line 191 of the source) agrees with the paper: Theorem 1.1 holds for star-shaped bounded Borel sets with I²K = cK up to null
  sets, and K can be modified on a null set to become a centred ellipsoid when |K| > 0.

### §4 (twisted equations)
- Proposition 4.1:
  - (a) uses only Lemma 3.1 and Corollary 2.4(c), so it holds for n ≥ 2;
  - (b) |det T||K| = c'^n|K|;
  - (c) gives cRK = I²K = cK, hence RK = K, and R(IK) = I(RK) = IK.
  The sentence on n = 2 after the proof is correct.
- Lemma 4.2: the recursions e_{m+1} = (n−1)e_m + 1 and f_{m+1} = (n−1)f_m + (−1)^m hold, with e_0 = f_0 = 0, because
  |det A^{(m)}| = |det A|^{(−1)^m}.
- Proposition 4.3, which includes the blind's T4 fix:
  - (a): correct. Since VB_n = B_n, V is orthogonal.
  - (b): correct. (sA)^{(m)}V(sA)^{−1} equals A^{(m)}VA^{−1} for even m and s^{−2}A^{−t}VA^{−1} for odd m, so λ_s = λ or λs².
    Comparing determinants forces c = λ_s. Since nf_m = N for even m and N + 2 for odd m, the condition is s^N c_m(A) = λ in both
    cases. The step "by (a), sAB_n is a solution iff c_m(sA) = λ_s" uses the converse part of the proof of (a) for the
    representative sA. That proof works for every A with K = AB_n, and in any case A' = sAU with U ∈ O(n) gives the same
    c_m (O5).
  - (c): correct. nf_m + (−1)^m − 1 = N and e_m/N = 1/(n−2); for even m, |det T| = λ^n.
  - The paragraph after the proof states the T4 fix correctly: λ fixes the dilate, and T fixes the volume.
- Corollary 4.4:
  - (a): correct, via the real Jordan form of a matrix that is diagonalizable over ℂ with unimodular eigenvalues.
  - (b): correct. Replacing A by λ^{−1/2}A normalizes λ, and T^{−t}T = AW²A^{−1}.
  - (c): correct, via S = PP^t, Id + W with W skew, the normal form of W, and the scaling Δ = diag((1 + a_j²)^{−1/4}).
  - (d): correct. T² = Id, |det T| = 1, and T^tT = [[1,2,0],[2,5,0],[0,0,1]] has eigenvalues 3 ± 2√2 and 1.

### §§5–7
- §5:
  - Lemma 5.1: correct.
  - Lemma 5.2: correct (Duty 2, item 3).
  - Estimate (5.1): (1+δ)^{−1}C' ⊆ C ⊆ (1+δ)C'.
  - Proof of Theorem B: correct. Busemann's theorem keeps the iterates convex; John and Blaschke give compactness; the limit L
    is origin-symmetric and contains B_n; then Lemma 5.1. Strict monotonicity comes from Lemma 5.2.
- §6:
  - Theorem 6.1 states FNRZ Theorem 1 correctly.
  - Theorem C: correct; Lemma 5.1 gives an iterate K_j, j ≥ 1, within 1 + δ_n.
  - (6.1) and (6.2): correct. The inequalities (1+k)² ≤ 2(1 + k(k+n−2)) and 1 + k(k+n−2) ≤ (n−1)(1+k)² hold for n ≥ 2.
  - Lemmas 6.2–6.4: correct (Duty 2, item 4).
  - Lemma 6.5: the exponents check for both n ≥ 4 and n = 3. Λ_i = (n−1)ω_{n−1}b_{i+1}^{n−2} bounds φ' on the range of Rg_i.
  - Proof of Theorem D: correct. Lemma 2.8(e) gives B_n ⊆ L_k ⊆ DB_n, and the uniform limit ρ ≥ ω_{n−1}^{e_p} defines a star
    body.
  - Remark 6.6: correct (Duty 2, item 5).
- §7:
  - Lemma 7.1(a), (b): correct. In both midpoint arguments the sign choice for q is harmless, because the conclusion is symmetric
    under q ↦ −q.
  - Lemma 7.2: correct (Duty 2, item 6).
  - Proposition 7.3: correct. The exponent arithmetic checks: |x'| ≤ hε = ε^{1/n}; |K_ε| ≤ ω_n + 2ω_{n−1}; ρ_{IK_ε} = ω_{n−1}
    when |u_n| ≥ sin ε; ρ_{IK_ε}(e_1) ≥ c_n h^{n−1}ε^{n−2}/(n−1) = c_nε^{−1/n}/(n−1); t ≤ C'_nε^{1−1/n}.
  - Proposition 7.4: correct (Duty 2, item 7).
  - Remark 7.5: labelled as a heuristic (see Scope).

## Duty 2: the nine statements beyond the verified list (blind check)
| # | Item | Verdict | Notes |
|---|---|---|---|
| 1 | Remark 3.2 (n = 2) | VALID | ρ_{IK}(u) = ρ_K(v) + ρ_K(−v) for v ⊥ u, so ρ_{I²K}(u) = 2(ρ_K(u) + ρ_K(−u)). Then ρ_K(−u) = (c/2 − 1)ρ_K(u); applying it twice and using positivity gives c = 4 and K = −K. The converse is immediate. |
| 2 | Corollary 4.4(d), even m | VALID | T² = Id makes T diagonalizable with eigenvalues ±1, and \|det T\|^{1/3} = 1; then Corollary 4.4(a). |
| 3 | Lemma 5.2 and the strictness clause of Theorem B | VALID | With E = sA^{−t}B_n and s^{n−1} = \|det A\|/ω_{n−1}, IE = AB_n = IK'. R kills the even continuous function ρ_{K'}^{n−1} − ρ_E^{n−1}, so it vanishes by Lemma 2.9(c). Equality β(K_j) = β(K_{j+1}) makes K_j an ellipsoid (MSY), and descending through the origin-symmetric K_{j−1}, …, K_0 gives a contradiction. |
| 4 | Harmonic-analysis proofs (Lemma 2.9, n = 3 sharpness, Lemmas 6.2–6.4) | VALID | Lemma 6.2: tail bound τ_{k₀} → 0 exactly when s > (n−1)/2; total boundedness. Lemma 6.3: Step 1 uses Bessel for ∇_S Y/√(k(k+n−2)) and (α'² + k(k+n−2)α²/r²)r^{n−1} ≥ k(α²r^{n−2})'; the boundary term at ε vanishes since n ≥ 3. Step 2: Green's formula gives Σ k r^{2k+n−2}‖g_k‖². Step 3 uses the extension φ̃. Lemma 6.4: Lagrange's identity, ‖Y∘e^{tX} − Y‖ ≤ \|t\|‖XY‖, the lower semicontinuity bound (6.3), and the Lipschitz bound. The constant Λ² is correct (sharper than the blind's n(n−1)Λ²/2). |
| 5 | Remark 6.6 (basin open) | VALID | d(I^{j₀}K', B_n) ≤ d(K', K)^{(n−1)^{j₀}} d(K_{j₀}, B_n), and I^{j₀}K' is origin-symmetric for j₀ ≥ 1. Optional wording O4. |
| 6 | Lemma 7.2(b), C_n, use in Proposition 7.3 | VALID | For \|u_n\| ≥ 1/√2 the first bound gives √2 ω_{n−1}r^{n−2}ℓ, using r ≤ ℓ. For \|u_n\| < 1/√2, the parametrization x' = z − (u_n x_n/\|u'\|)w has area factor (1 + u_n²/\|u'\|²)^{1/2} = 1/\|u'\| < √2, with \|z\| ≤ r and \|x_n\| ≤ ℓ. In Proposition 7.3, with r = ε^{1/n} ≤ ℓ = h: max ρ_{IK_ε} ≤ ω_{n−1} + C_nε^{−1/n} ≤ C'_nε^{−1/n}. |
| 7 | Proposition 7.4 | VALID | z ≤ min{ω_{n−1}ε^{n−1}/\|u_n\|, C_nε^{n−3}}, and the split at \|u_n\| = ε gives ∫z^p → 0, also for n = 3. Jensen (Rw)^k ≤ R(w^k) and ∫R(w^k) = ∫w^k give \|I²K_ε\| → \|I²B_n\|. Lemma 7.1(a) gives d ≥ 1/(3ε). |
| 8 | Remark 3.3, measure theory | VALID WITH FIXES (R2) | The reflection E(u) in (e_n − u)^⊥ is Borel in u with E(u)e_n = u. Tonelli gives measurability. μ = μ' follows from Lemma 2.5, Stone–Weierstrass and uniqueness of finite Borel measures, so self-adjointness holds for Borel f, g ≥ 0. Null sets: ∫H^{n−2}(N ∩ S_u)dσ = (n−1)ω_{n−1}σ(N). Positivity: ∫ρ_{IK} = ω_{n−1}∫ρ_K^{n−1} > 0, then Hölder. The reading of MSY Remark 1.4 is correct. Fix: "the previous paragraph" in "The chain" points to "Positivity"; the step needs "Null sets". |
| 9 | §8.2, reduction to P = diag(a, a, c) | VALID | The conditions ρ_K^{−2} ≤ θ^tPθ ≤ s²ρ_K^{−2} are linear in P. Averaging over the rotation group gives a symmetric P commuting with all rotations about x₃, hence diag(a, a, c). The minimal s² equals max(1/(qρ_K²))·max(qρ_K²) with q = 1 + (c/a − 1)θ₃², so it depends only on c/a. Its sublevel sets in c/a are intervals (images of convex sets), so golden-section search after a scan is appropriate. I checked by hand that d(B_2 × [−1,1], B_3) = √2. |

## Duty 3: citations
| Citation in the paper | Checked against | Result |
|---|---|---|
| FNRZ quote (p. 2630), abstract (Lutwak), 𝕊_2 remark, Theorem 1 and Corollary (p. 2631), [Gardner, Thm 8.1.6], (2.1) with [Groemer, Lemma 3.4.7] and the display k^{−(d−2)} after it | `data/pdf/P076.txt` | accurate; omissions marked [...] |
| Quote on p. 2 of the preprint | `data/src/P068/main.tex` | accurate |
| [FNRZ10] bibliography entry | arXiv abs page of 1003.4056 (only v1) and the source's `\title` | **wrong title**: the arXiv title is "The behavior of iterations of the intersection body operator in a small neighborhood of the unit ball" (R1) |
| MSY Theorem 1.1, Remark 1.4, "partial answer", §1 (Busemann [Gardner, Thm 8.1.10], [Gardner, Cor. 9.4.5], Petty) | MSY arXiv v4 source | accurate |
| Lin (1.6), (1.12), Theorem 1.2, Lemma 7.1, (7.3); E_{n−1} ∝ β^{1/n} | Lin arXiv:2611.23812 source | accurate; the I-consequence is not stated there |
| Spektor quotations, §1.3 and §6.2 | Spektor arXiv:2607.09412 source | verbatim; section numbers correct |
| Wei–Wang–Lu Theorem 4.2, (4.3), (3.1), (2.9); I is a radial Blaschke–Minkowski homomorphism (3.10) | published PDF (IMPAN) | accurate, including the index description |
| Saroglou–Zvavitch inequality (1) and Theorem 1.3; [Sch1] = Schneider 1987, [Sc2, p. 570] = Schneider's book | arXiv:1511.03381 source | accurate |
| Alfonseca–Kim Theorem 2 | arXiv:1304.3359 source | accurate |
| Lin–Xiong title and authors | arXiv abs page | accurate |
| [Gar06] Thm 8.1.6 (linear rule) and Thm 8.1.10 (Busemann), 2nd ed. | Alfonseca–Kim (Canad. J. Math. 2015) cite the 2006 edition with these numbers; MSY cite 8.1.10 and 9.4.5 | consistent |
| [Gro96] Lemma 3.4.7; [Sch14] p. 570 and §1.8; [Joh48]; [SW71] Ch. IV §2 | as cited by FNRZ and Saroglou–Zvavitch; standard | not inspected in the books; consistent with secondary sources |
| [LZ97] (mechanism only) | Project Euclid blocked automated access; no other copy found | not verified independently; cited without a proposition number, consistent with the hostile audit |
| Bibliographic data: MSY, WWL15 (pages 243–253; the published PDF ends on p. 253, so the hostile audit's 243–252 was the slip), SZ17, AK15, FNRZ11, LZ97, Lut88, Sch87 | Crossref | all agree |
| Lin26, Spe26 | arXiv abs pages | authors, titles and numbers agree |

The blind's remark on FNRZ's decay order is handled correctly. After Lemma 2.9 the paper says that FNRZ print k^{−(d−2)} and that
only the bound (a) is used. The true order is k^{−(n−2)/2}, as the n = 3 case in the paper shows (optional O6).

## Duty 4: code
`python3 lemma1_check.py fine`, `python3 orbit_dbm.py 0.03 0.925 0.95` and `python3 orbit_dbm.py 0.1 0.6 0.925` were run on copies in
`/tmp/pa1_it/run`, single-threaded, in about 1.5 min in total. The outputs agree with `code/*_out*.txt`.
- Table 1 is reproduced digit for digit:
  - Q ∈ [0.80883, 0.99091] for the twelve non-ellipsoids (the paper's "between 0.8088 and 0.9910" is a correct enclosure);
  - Q = 1 to ten digits for the ball and the ellipsoid;
  - β(B_3) = 3π²/4.
- Error bounds stated in §8.1, all reproduced:
  - Lutwak residual: at most 2.28·10⁻¹³ for the smooth bodies and 2.03·10⁻⁴ for the non-smooth ones;
  - linear rule and β(AK) = β(K): at most 1.5·10⁻¹⁴ and 7.5·10⁻⁴.
- The code matches the description of the bodies; the Hölder body and the bumpy body are not origin-symmetric.
- Table 2 is reproduced, together with these claims from §8.2:
  - alternation for j ≤ 6, with ratios above 400 for even j and between 22.2 and 28.6 for odd j, in both orbits;
  - for r = 0.1: starting distances 9.71 and 9.87, below 1.4 from j = 7 and from j = 12;
  - distances at j = 13 of 1.034, 1.092, 1.037 and 1.197;
  - β increasing at every step in all four runs;
  - check values 1.000000 and 1.414214.
- One mismatch: "afterwards the orbits approach the ball quickly". The second orbit has d = 5.92 at j = 9 and 16.29 at j = 10
  (Table 2 itself), and only from j = 11 on does it stay below 2.1. Also, "β increases slowly" for j ≤ 8 does not fit the first
  orbit, where β goes 4.76, 5.69, 6.80, 7.31 for j = 5–8. See R4.

## Duty 5: build, metadata, names
- Three `pdflatex` passes in `/tmp/pa1_it/build`: no warnings, no undefined references or citations, no overfull or underfull
  boxes; 16 pages.
- The committed `main.pdf` matches the source. A byte comparison with my build differs only in CreationDate, ModDate and ID, in
  68 bytes. `main.tex` md5 is da5cab24dce18c56687516e10a87f974.
- Metadata and author line:
  - Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title correct;
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the PDF shows the line uncapitalized.
- The prescribed acknowledgment sentence is the only text under "Acknowledgments" (line 702), directly before
  `\begin{thebibliography}`. No other company, lab, product or agent name occurs in `main.tex`, the PDF text, `STATUS.md` or
  `code/`; the one match in `STATUS.md` is the sentence describing that line.
- The PDF carries the `PTEX.Fullbanner` entry, which names the TeX distribution. Other papers in the repository suppress it
  (optional O1).
- `code/__pycache__/` (created 21:30, not by me) is git-ignored.

## Duty 6: writing
The paper is well organized and precise. It lists the standard facts it uses, states every hypothesis, keeps heuristics and
numerics apart from the proofs, and is candid about credit. I found these points:
- The abstract has the polarity problem fixed by R5.
- Wrong or imprecise sentences in the body: R2, R3 and R4.
- Small wording points: O2–O6.

## Required changes
- **R1** (bibliography, line 716, entry [FNRZ10]). Replace
  `\emph{The unit ball is an attractor of the intersection body operator}, preprint, arXiv:1003.4056, 2010.`
  with
  `\emph{The behavior of iterations of the intersection body operator in a small neighborhood of the unit ball}, preprint, arXiv:1003.4056, 2010.`
- **R2** (Remark 3.3, paragraph "The chain", line 336). Replace
  `Since $\rho_{I^mK}=\rho_{TK}$ almost everywhere, the previous paragraph gives`
  with
  `Since $\rho_{I^mK}=\rho_{TK}$ almost everywhere, the paragraph on null sets gives`
- **R3** (§1.3, line 119). Replace
  `For $T=c\,\Id$ and an even period, Proposition~\ref{p:twistfree}(a) is contained in the case $m=n-1$ of \cite[Theorem~1.2]{Lin26}.`
  with
  `For $T=c\,\Id$, Proposition~\ref{p:twistfree}(a) is contained in the case $m=n-1$ of \cite[Theorem~1.2]{Lin26}, after doubling the period if it is odd, as above; for general $T$ it is the first step of the proof of Theorem~A and uses only Lemma~\ref{l:mono} and the $\GL(n)$-invariance of $\beta$.`
- **R4** (§8.2, line 654). Replace
  `while $\beta(I^jK)$ increases slowly from about $3.98$; afterwards the orbits approach the ball quickly.`
  with
  `while $\beta(I^jK)$ increases from about $3.98$ to $7.31$ and to $5.80$, respectively. From $j=9$ on, the distance in the first orbit stays below $2.3$; in the second orbit it is $5.92$ at $j=9$ and $16.29$ at $j=10$, and it stays below $2.1$ from $j=11$ on.`
- **R5** (abstract, line 49). FNRZ's question as literally asked ("Do there exist any other fixed or periodic points?") has the
  answer no. So "the answer is yes", placed right after it, can be read as the opposite of the result. Replace
  `We observe that the answer is yes, also without the symmetry assumption, and that this is a short consequence of known results:`
  with
  `We observe that it does, also without the symmetry assumption, so that the class of the ball is the only fixed and the only periodic point, and that this is a short consequence of known results:`

## Optional changes
- **O1** (line 2, after `\documentclass{amsart}`): add `\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi`, which removes
  the `PTEX.Fullbanner` entry naming the TeX distribution.
- **O2** (abstract, line 49): "the affine invariant $\abs{IK}/\abs{K}^{n-1}$" → "the linear invariant
  $\abs{IK}/\abs{K}^{n-1}$". β is GL(n)-invariant, but not translation-invariant, since I is taken with respect to the origin.
- **O3** (line 112): "from $B_3$ for nine steps before it converges" → "from $B_3$ for its first nine iterates before it
  converges".
- **O4** (Remark 6.6, line 549): "is open." → "is open with respect to the Banach--Mazur distance."
- **O5** (proof of Proposition 4.3(b), line 383): after "Hence, by (a), $sAB_n$ is a solution if and only if
  $c_m(sA)=\lambda_s$" insert ", since the proof of the converse in (a) applies to every $A'$ with $A'B_n=sAB_n$, in particular
  to $A'=sA$".
- **O6** (line 291): "(The display following \cite[(2.1)]{FNRZ11} gives the order $k^{-(d-2)}$; we only use the bound~(a).)" →
  "(The display following \cite[(2.1)]{FNRZ11} gives the order $k^{-(d-2)}$; the order is $k^{-(d-2)/2}$, as the case $n=3$
  shows. We only use the bound~(a).)"

VERDICT: PASS WITH MINOR REVISIONS (required R1–R5; optional O1–O6).

## Re-review (round 1)

Status: completed 2026-12-07, 22:05 UTC. I checked `main.tex` (md5 05e1ad4a885cb1689849e60426471ca5) against the pre-round
source `/tmp/it_before_rev.tex` (md5 da5cab24dce18c56687516e10a87f974), and `main.pdf` (md5 7029196e8948cb6dff99e65a435322b5,
17 pages). Only the inserted text was checked. `AUDIT_paper_2.md` was not read.

### Inserted text
The diff touches lines 49, 112, 115, 117, 119, 291, 336, 356, 383, 625, 654 and 716 and nothing else. Every change is listed
in `REVISIONS.md`, Round 1.

- **Line 49 (abstract).** Correct.
  - "We observe that it does" now answers "whether ... forces $K$ to be an ellipsoid".
  - "the class of the ball is the only fixed and the only periodic point" is Theorem A.
  - "$\GL(n)$-invariant quantity" is right, since $\beta(TK)=\beta(K)$ (Lemma 2.3).
  - "$I^2K=cRK$ with $c>0$ and $R$ orthogonal forces $RK=K$" is Proposition 4.1(c).
- **Line 112.** Correct. On both grids, the first orbit stays between $7$ and $34$ for $j=0,\dots,8$: $7.05$–$33.29$ at 6000
  colatitudes and $7.02$–$33.29$ at 24000.
- **Line 115.** Correct.
  - LZ97, Proposition 2.7, states that $V(\Gamma^*_p\Gamma^*_pK)\ge V(K)$ for star bodies, with equality only for dilates.
  - It is derived from the symmetric identity of Lemma 2.5, through (2.6), and the dual mixed volume inequality (1.6). This is
    the same mechanism.
  - LZ97 was inaccessible in the first round. This time I read its text through its DOI landing page, 10.4310/jdg/1214460036.
- **Line 117.** Correct.
  - Spe26 has a single version (v1, 10 Jul 2026), and Lin26 v1 is dated 18 Nov 2026, so "Before \cite{Lin26} appeared" is
    accurate.
  - The quotations are unchanged, and "In view of \cite{Lin26} and \cite{MSY25}, ... nevertheless" reads correctly after them.
- **Line 119.** The mathematics is correct; the notation is not.
  - Mathematics: if $I^mK=cK$, then $I^{2m}K=c'K$. So $K$ is periodic up to dilation for $I_{n-1}$, which is a multiple of
    $I^2$, and Lin's Theorem 1.2 gives $I^2K=c''K$.
  - For general $T$, the proof of Proposition 4.1(a) is the chain in the proof of Theorem A, which uses only Lemma 3.1 and
    $\beta(TK)=\beta(K)$.
  - Notation: within one clause, $m$ is both Lin's index ("the case $m=n-1$") and the period of Proposition 4.1(a)
    ("$I^{2m}K=c'K$"). Read literally, the clause says $I^{2(n-1)}K=c'K$.
  - The previous paragraph, which the clause refers to, calls the period $r$ ("if $I^rK=cK$ for some $r\ge1$, then
    $I^{2r}K=c'K$"). See the verdict.
- **Line 291.** Correct.
  - In FNRZ (Adv. Math. 226, p. 2636), the proof of Lemma 3(3) uses only the decay of the multipliers $v_{d,k}$. With the true
    order $k^{-(d-2)/2}$, the same proof gives $Rf\in U_{\alpha+(d-2)/2}$.
  - Step 3 of the proof of Lemma 6 takes $\delta=1/2$ in Lemma 3(2) and gets $\beta=\alpha-1/2+d-2>\alpha$. With the true
    gain, $\beta=\alpha-\delta+(d-2)/2$. For $d=3$ this needs $\delta<1/2$, which Lemma 3(2) allows, since it holds for every
    $\delta>0$.
  - The other use of Lemma 3(3), the smoothing step in Section 6, needs only a positive gain.
  - So Theorem 1 of FNRZ is unaffected, as the new text says.
- **Line 336.** Correct. "The paragraph on null sets" points to the paragraph headed "Null sets."; the old "previous paragraph"
  pointed to "Positivity.".
- **Line 356.** Correct.
- **Line 383 (my O5).** Inserted verbatim. Correct.
- **Line 625.** Correct. The script's bumpy body is $0.35$ plus three exponential bumps $e^{-a(1-\langle\theta,v\rangle)}$ with
  $a=12,25,8$, so "three smooth bumps" fits.
- **Line 654.** Correct on both grids; see the rerun below.
- **Line 716.** Correct. This is the title of arXiv:1003.4056.

### Rerun on a grid of 24000 colatitudes
To check line 654, I ran a copy of `code/orbit_dbm.py` in `/tmp` with one change: `N, M = 24000, 24000`. Both runs were
single-threaded: 251 s for `0.03 0.925 0.95` and 278 s for `0.1 0.6 0.925`. The built-in checks still give $1.000000$ and
$1.414214$.

- **$r=0.03$, first orbit.** Every entry of Table 2 changes by less than $1.2\%$. The largest change is in $\dBM$ at $j=10$:
  $2.230\to2.205$, which is $1.1\%$.
- **$r=0.03$, second orbit.**
  - For $j\le6$, every entry changes by less than $0.7\%$.
  - For $j\ge7$, $\beta$ changes by up to $1.61\%$ ($j=8$: $5.8044\to5.8978$).
  - $\dBM$ changes by up to $7.6\%$ of the table value ($j=12$: $2.046\to1.890$). The paper's $8.3\%$ is the same change measured
    from the new value, $1.890$, so as an upper bound it is correct.
- **Every statement of the paragraph holds on the 24000 grid.**
  - For $j\le8$, the distances stay above $7$ in the first orbit and above $12$ in the second. The minima are $7.021$ and
    $12.321$, both at $j=7$.
  - The distance is below $2.3$ from $j=9$ on in the first orbit (maximum $2.205$) and from $j=11$ on in the second (maximum
    $1.890$). In the second orbit it is $5.675$ at $j=9$ and $15.818$ at $j=10$.
  - For $j\le6$, $\max\rho/\min\rho$ is at least $413.2$ for even $j$ and between $22.17$ and $28.56$ for odd $j$.
  - For $r=0.1$, the distances start at $9.707$ and $9.874$. They are below $1.4$ from $j=7$ on and from $j=12$ on, with $1.410$
    at $j=11$. No printed $r=0.1$ value moves by more than $0.001$.
  - At $j=13$ the four distances are $1.033$, $1.087$, $1.037$ and $1.197$, and $\beta$ increases at every step in all four runs.
- The narrowest margins are $7.021$ against "above $7$" and $1.197$ against "below $1.2$". Both hold on both grids.

### Build, PDF, metadata
- **Build.** I ran three pdflatex passes on a copy of the source in `/tmp`.
  - The first two passes give only the usual undefined-reference and rerun messages.
  - The third pass gives no warnings, no undefined references, and no overfull or underfull boxes: 17 pages, 441107 bytes.
- **Committed PDF.** The committed `main.pdf` has the same size as this build. The two files differ in 70 bytes, all in
  `/CreationDate`, `/ModDate` and the trailer `/ID`, and their extracted text is identical. So the committed PDF matches the
  source.
- **Metadata.** The PDF Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and the title is unchanged (line 5
  is unchanged).
- **Author line and acknowledgment.** The author line (line 43) and the prescribed acknowledgment sentence (line 702) are
  unchanged.
- **Other.** `PTEX.Fullbanner` is still present; that was optional O1, which was not applied. The inserted text contains no
  company names.

### Optional
- **Line 654.** "$\dBM$ by up to $8.3\%$" is correct as a bound. Measured from the table value, which is the usual convention,
  the largest change is $7.6\%$; "by up to $7.6\%$" would state it exactly.

VERDICT (round 1): one remaining change. In line 119, replace `applied to $I^{2m}K=c'K$ as in the previous paragraph` with `applied to $I^{2r}K=c'K$ as in the previous paragraph`, so that $m$ no longer denotes both Lin's index $n-1$ and the period.
