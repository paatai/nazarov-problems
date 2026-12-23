Curated by Paata Ivanisvili

# Paper audit 1: "One construction for the two theorems of Beurling and Malliavin"

Audited: `main.tex`, md5 fc4f957e4cc33a319c7f786bef125906 (draft 1, 24 pages, 33 references), at the start and at the end of the audit. 22 December 2026, 03:38–04:03 PT. The other auditor's file was not opened.

## 1. Verdict: ACCEPT WITH FIXES
**FATAL 0, MAJOR 0, MINOR 8.** Every proof was read line by line and re-derived; all are complete and correct. The main claim is right: one construction proves Theorem BM1, the harder half of Theorem BM2 and their product, and neither theorem nor the multiplier theorem is used. The eight fixes concern credit and the wording of claims in the abstract and the introduction (Section 5; `code_audit1/fixes.diff`, tested: applies with `patch -p1`, compiles without warnings, 24 pages).

| Statement | Proof as printed |
|---|---|
| Lemma 2.1, Lemma 2.2, facts (H1)–(H3) | complete, correct |
| Lemma 3.1 (scale function), Remark 3.2, Lemma 3.3 | complete, correct |
| Lemma 4.1 (rising sun), Lemma 4.2 | complete, correct |
| Proposition 5.1 | complete, correct |
| Proposition 6.1 (test with prescribed zeros) | complete, correct |
| Proposition 7.1, **Theorem 1.1**, Remarks 7.2, 7.3 | complete, correct |
| Lemmas 8.1, 8.2 | complete, correct |
| Proposition 9.1, Lemma 9.2, **Theorem 1.2** | complete, correct |
| Lemmas 10.1, 10.2, **Theorem 1.3**, Remark 10.3 | complete, correct |
| Proposition 11.1, **Theorem 1.4** | complete, correct |
| **Theorem 1.5** | complete, correct |
| Lemma 13.1, **Theorem 1.6** | complete, correct |
| **Theorem 1.7** | complete, correct |

## 2. Hidden use of BM1, BM2 or the multiplier theorem: none
I went through every fact that is quoted and not proved.

| Quoted fact | Where used | Depends on BM1/BM2/multiplier? |
|---|---|---|
| Zygmund's estimate for conjugate functions of bounded functions (H1) | Prop. 6.1 | no; proved in three lines |
| outer functions, Smirnov's theorem (H2) | Prop. 6.1 | no |
| log\|f\| ∈ L¹(P) and the Poisson bound for f ∈ H² (H3) | Sections 10, 13 | no |
| log⁺\|F(x+iy)\| ≤ P_{\|y\|}*log⁺\|F\|(x)+A₀\|y\| for the Cartwright class (Koosis I, Chapter III) | (11.1) | no; elementary theory of functions of exponential type, before the chapters on multipliers |
| Phragmén–Lindelöf, Jensen's formula, Schwarz lemma, Hahn–Banach | Sections 9–14 | no |

- The order of the proofs has no loop: Sections 2–7 give Theorem 1.1. Theorem 1.2 uses Sections 2–6, 8, 9. Theorems 1.4, 1.6, 1.7 use Theorem 1.1 and Proposition 11.1. Theorem 1.5 uses only Sections 3, 4, 8 and its own hypothesis.
- [Iv1] and [Iv2] are not used in any proof.
- The only factor of small exponential type is ((e^{2πiax}−1)/(2πiax))^K. It gives polynomial decay and does not depend on Ω or Λ, so it is not a multiplier theorem in disguise.
- The sharp condition σ > D*(Λ) comes from ∫b = π in Lemma 2.2 and from the constant 1+O(ε) in Lemma 3.1(d); I checked both constants.

## 3. Does the paper answer the source question honestly?
The question (Mashreghi–Nazarov–Havin, §3.3) reads in the original: "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." The quotation in the paper agrees with the original word by word; the omitted sentence is marked. **Yes, the answer is honest.** Section 1.5 says that this is a judgement, gives the reasons, and names the two features of the usual proofs that remain (further zeros, one factor of small type). One reason is worded too strongly (M2), and "products of the two classes" in the abstract is not literally Theorem 1.6 (M1). Against the sheet N150 nothing more is claimed.

## 4. The points that STATUS.md asks to check first
1. *Lemmas 10.1, 10.2.* Correct. The disc {|z−x′| < 3r} contains {|z−x| < 2r}; the area of the annulus is 3πr²; the mean of πσ|Im z| over a circle of radius r is 2σr; #𝒩·log 2 ≤ 12σr+a; every zero is moved to the nearest point of c̄, which does not increase |x−z_j| for x ∈ c.
2. *(11.1).* Correct. The inequality is used for F at height −h/2 and for F₁(z) = F(z−ih/2) at height h/2; F₁ is in the class because P_{h/2}*Ω ∈ L¹(P); P_{h/2}*P_{h/2} = P_h; the two constants add up to A₀h.
3. *Lemma 13.1 and its use; (13.2).* Correct. |a_j−x| < 4ℓ₀(x) gives ℓ₀(a_j) ≥ ¾ℓ₀(x), so |b_j| < (16/3)ℓ₀(a_j) < 6ℓ₀(a_j). In Section 14: 6·17/16 < 7 and 1+2+7 = 10.
4. *Section 12.* Correct: mε ≤ ¼; N_j ≤ (σ/3)L_j since (σ/6)L_j ≥ 10/3; D*(Λ_i) ≤ 5σ/(9m); 1/6−2πe/240 = 0.0955 > 1/12.
5. *Remark 7.3* (second reading). The proof of [MNH, Theorem 2] is complete and correct. I checked in particular the range of U (|U| ≥ 0.8B at |t−x| = BL(x)), the bound Cε/L(x) for the difference of the two kernels, which uses |k′|+|sk″| ≤ C/|s|, and the passage r → 0 (the boundary terms are O(r log(1/r))). The statement is that of the source.
6. *Remark 10.3* (second reading). Correct; m_c(g) ≤ sup_c g because V_c^μ ≥ μ(c̄).

The older delicate points are also right: the growth estimate (3.4) in its three cases and the order B, A′, ϑ; (5.1), where |I_j| ≤ εL turns a sum over points into an integral with the factor 1+O(ε); (6.4), where the unprescribed measure μ₀ is paid for by the last term of (2.8); the duality in Lemma 9.2 (weak compactness, sign of ν, constant 4).

## 5. Issues (all MINOR; old and new text in `code_audit1/fixes.diff`)
- **M1. "Products of majorants of the two classes" (abstract, Section 1.3).** In (1.3) the second factor is not 1_{ℝ∖Λ} but ∏|x−λ|/ℓ(x), which tends to 0 at the points of Λ. A product e^{−ℓ}1_{ℝ∖Λ} is in general not a lower bound of an admissible majorant. New: "by products of a positive majorant as in the first theorem and an explicit factor that vanishes on a discrete set". In the abstract also "The same construction" for "The same formula": for Theorems 1.2 and 1.3 other measures are added to (1.6).
- **M2. Section 1.5, first reason.** "Positive majorants and zeros enter the formula (1.6) in the same way" is not exact: a Lipschitz weight enters only through L, the set Λ through L and through the measure. New text says this. The sentence on Theorem 1.6 is corrected as in M1.
- **M3. Missing credit: Redheffer's problem.** On p. 41 of the monograph [Kh2] that is cited here, Khabibullin also writes that Redheffer had posed the problem of a direct proof of Theorem BM2, elementary in a reasonable sense, without the multiplier theorem. (Redheffer 1972, the source named there, says that an independent proof of his stability theorem "would therefore give a new solution to the completeness problem", and that he had set it as a research problem.) This is the second thing that the paper does, so the reader should know that it was asked for. One sentence is added. (The sheet N150 has it.)
- **M4. Page numbers.** The quotation begins on p. 728 and ends on p. 729.
- **M5. Theorem 1.2 as a statement.** For Theorems 1.1 and 1.4 the paper says that the statement follows by multiplication; the same is true for Theorem 1.2 and is not said. Added. "The same formula" becomes "the same construction" in two places.
- **M6. Section 1.7, on [Iv2].** "There, too, … complex analysis is replaced by real-variable arguments" suggests that this is so here; but the proofs use outer functions, H², Jensen's formula and the Schwarz lemma. The clause is deleted.
- **M7. Khabibullin's remark.** He writes that the multiplier theorem can be derived from Theorem BM2 "с некоторыми сокращениями" (with some reductions). The restriction is added, and Theorem 1.5 is called a precise form of the remark.
- **M8. "One first constructs a nonzero function of the Cartwright class."** Not true for [Kh1]: the introduction there says that the proof avoids the constructive step; the existence is proved without a construction. "Finds" for "constructs", and half a sentence on [Kh1].

*Optional, not in the diff.* (a) In Theorem 1.6(ii) one can take c = 1 (replace ℓ by ℓ+log(1/c) if c < 1). (b) The formula numbers (1.1), (5.1), (7.2), (7.4) are never used. (c) In Section 1.6 the survey of Y. Belov and V. Havin (arXiv:1309.7130) could be named next to [MNH, §3.4]; the companion paper cites it.

## 6. Citations compared with the originals
| Reference | Opened | Result |
|---|---|---|
| [MNH] §§0.2, 1.14, 2.1, 3.1, 3.3, 3.4 | yes | quotation, Theorems 1 and 2, equivalence by Koosis, energy theorem, discretization, doubts about full admissibility: as cited; M4 |
| [MP] §§1.1, 4, 5 (arXiv) | yes | definition of the density (same as here), quotation "(so far) a necessary step in the proof", little multiplier theorem, majorants with a one-sided bound: as cited |
| [Ka] (Séminaire Bourbaki 225) §§4, 5 | yes | Jensen's formula integrated over the centres ("comme Koosis"); intervals with mean value 0: as cited |
| [Ko2] (0.2), §3 | yes | regularity condition and criterion: as described |
| [Ko1] §§2, 5; [Ko5] §§1, 2, 4 | yes (parts) | superharmonic majorants, finite energy; Green's function of the strip \|y\| < Y(x), sequence of functional relations, Ahlfors–Carleman: as described |
| [Kh2] pp. 40–41, 64 | yes | as cited, with M3 and M7 |
| [Kh1], [KT] | yes (introductions) | both use the multiplier theorem; M8 |
| [KTK] (through arXiv:1104.2683), [KhKh] (arXiv) | yes (statements) | as described |
| [Be] Theorem 2; [BaHa] Theorems 1.1, 1.2; [Po1] Theorem 4, §5.5 | yes | as described |
| [Po3], [Li] | yes (passages on BM2) | both use the multiplier theorem |
| [Re] (published text), Theorem 78 and the remark after it, introduction | yes | "It is not hard to show that Theorem 78 implies Theorem 77 …; This makes it appear doubtful that an elementary proof of Theorem 78 will be found": as described. The introduction calls the multiplier theorem "indispensable for final determination of the completeness interval" |
| [Va1] (introduction), [BNS] (through [Iv2]) | yes | as described |
| [BM1], [BM2], [Ko3], [Ko4], [Ko6], [HJ], [Ma], [dB], [Du], [Ga], [Po2], [Va2] | no | |
| [Iv1] Theorems 1.3, 1.7; [Iv2] | yes | numbers and contents agree with the final versions |

Bibliographic data: all 22 DOIs agree with the registry. [BNS] has the DOI 10.7146/math.scand.a-14448, which could be added. Every reference is cited, no citation is undefined.

## 7. Novelty
Searched on 22 December 2026: two web searches and 12 arXiv queries (the two theorems with density, multiplier, majorant, zeros; completeness of exponentials; radius of completeness; admissible majorants), and the works citing or neighbouring the source that are listed above. The closest recent items: B. N. Khabibullin, E. G. Kudasheva, arXiv:2210.09406 (multiplier theorem with a subharmonic majorant, after averaging or off an exceptional set; it uses the multiplier theorem and does not treat prescribed zeros); A. Bergman, arXiv:2509.21229 (cited). No common proof of the two theorems, no proof of the harder half of Theorem BM2 without the multiplier theorem, and no statement like Theorem 1.3 or Theorem 1.6 was found. The paragraph "What is new" is fair.

## 8. House style
Author line and pdfauthor are exactly "Curated by Paata Ivanisvili". The disclosure sentence stands once, in the unnumbered Acknowledgments. No other names of products, companies, models or assistants, no e-mail addresses, no internal jargon. The build has no warnings and no overfull lines.

## 9. Numerical tests (evidence only; `code_audit1/check_new_lemmas.py`)
Lemma 10.1 and the measure in Lemma 10.2 on 1800 random configurations (up to 39 zeros per period, near and far from the line, with clusters): all inequalities hold, with a margin. Lemma 8.1 on random families and on families that accumulate at a point on up to 240 dyadic scales, where only 15 per cent of the intervals are kept: share of the squares ≥ ½, sum ≤ 12.6 (bound 40π). Kernel identity (2.11): error 10⁻⁶.

## 10. Not checked
The books and papers marked "no" in Section 6; the text of [Be] beyond Theorem 2.
