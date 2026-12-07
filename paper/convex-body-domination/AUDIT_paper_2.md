**Status: IN PROGRESS (last saved 2026-12-07 17:20 UTC by the system clock, which was reset during the session; earlier stamps used the old clock). Duties 1, 4, 5 done; duty 2 partly done; duty 3 in progress. Nothing below is final.**

# Paper audit 2 — paper/convex-body-domination

Audited files: `main.tex` md5 9911f92f6b88ab04ee54203afcdc9e80, `main.pdf` md5 39a9db92ba5c6c4783e2c431ae9208ff (these match `STATUS.md`).

## Duty 1. Blind checks of items 8–14 of "Statements beyond the verified list"

Protocol: for each item I read only the statement (and the statements of the lemmas it uses), wrote my own derivation in
`/tmp/cbdp_audit2/`, and only then read the paper's proof.

### Item 8. Theorems 1.8 and 1.9 (explicit constants, sparseness (2·3^d)^{-1}, globalization, remainder bound) — VALID

Inputs used (statements only): Lemma 5.6 (ℓ²_n local estimate, dyadic P_j, Σ|P_j| ≤ |P|/2, constant c_*), Lemma 5.7 (change of
frame), Lemma 2.7 (⟨|AF|⟩_Q = c_m^{-1}M*_V(AK), F ∈ V a.e.), Lemma 2.8 (M*_V(A^{-*}π_V L) ≤ (K·L)M_V(AK)), Lemma 2.4
(c_m^{-1} ≤ √(πm/2)), John, MM*-estimate.

My derivation.
- Pointwise local step. K = ⟨⟨f⟩⟩_{3P}, V = span K, m = dim V. If m = 0 then f = 0 a.e. on 3P and D_P = 0. Otherwise take A with
  B_V ⊂ AK ⊂ √m B_V; Lemma 2.7 on the cube 3P gives ⟨|Af|⟩_{3P} ≤ √m·c_m^{-1} ≤ √(π/2) m, Lemma 5.7 gives D_P ∈ V and
  |AD_P| ≤ √(π/2) c_* m a.e. on P, hence AD_P ∈ √(π/2)c_* m B_V ⊂ √(π/2)c_* m AK, i.e. D_P ∈ √(π/2) c_* n K (0 ∈ K, m ≤ n).
- Form local step. Same K, V, A in ℓ-position. D_P·g = AD_P·A^{-*}π_V g, so |∫_P D_P·g| ≤ c_* c_m^{-1}M*_V(AK)·|P|·c_m^{-1}
  M*_V(A^{-*}π_V⟨⟨g⟩⟩_P) ≤ c_* c_m^{-2} M_V(AK)M*_V(AK)|P|(K·⟨⟨g⟩⟩_P) ≤ (π/2)C_0 c_* m log(m+1)|P|(K·⟨⟨g⟩⟩_P), and
  ⟨⟨g⟩⟩_P = 3^d⟨⟨g1_P⟩⟩_{3P} ⊂ 3^d⟨⟨g⟩⟩_{3P} gives |P| K·⟨⟨g⟩⟩_P ≤ |3P| K·⟨⟨g⟩⟩_{3P}.
- Iteration: generations 𝒫_k with Σ_{𝒫_k}|P| ≤ 2^{-k}|R|; E_P = P∖∪_j P_j are pairwise disjoint (tree argument: a cube of a
  later generation lies in a child of every earlier-generation cube that meets it), |E_P| ≥ |P|/2 = (2·3^d)^{-1}|3P|; Q ↦ 3Q is
  injective, so {3P} is (2·3^d)^{-1}-sparse. A.e. x lies in finitely many generations, so T(f1_{3R}) = Σ_{P∋x} D_P(x) a.e. on R.
- Globalization: annuli 3^{k+1}Q_0∖3^kQ_0 split into the 3^d − 1 non-central subcubes R, each with 3R ⊃ 3^kQ_0 ⊃ supp f.
- Forms: the remainder after generation k is Σ_{𝒫_{k+1}} ∫_P T(f1_{3P})·g, bounded by Cauchy–Schwarz by
  ‖T‖‖f‖_∞‖g‖_∞ 3^{d/2} Σ_{𝒫_{k+1}}|P| ≤ 3^{d/2}‖T‖‖f‖_∞‖g‖_∞ 2^{-k-1}|R| → 0; finitely many R meet supp g.
- Constants: C/η = 2·3^d·√(π/2)c_* n and (π/2)C_0c_* n log(n+1)·2·3^d = π3^dC_0c_* n log(n+1), as stated.

Comparison with §5.3–5.4: the paper's proofs are the same argument, step for step, with the same constants. Two details the
paper leaves implicit, both routine and not requiring a change: (a) exchanging Σ_{P∈𝒫_i} with ∫_R in the identity for
∫_R Tf·g (justified because Σ_{P∈𝒫_i} 1_P T(f1_{3P}) converges in L²(R), the supports being disjoint and
Σ‖1_P T(f1_{3P})‖²_2 ≤ ‖T‖²‖f‖²_∞3^d|R|); (b) "a cube of 𝒯(R) strictly contained in P lies in one of the P_j" is proved by the
tree argument above (stated without proof in the paper; true).

### Item 9. Corollary 1.10, the (r,s) upper bound via γ^{r,s}_n ≤ γ^{1,1}_n — VALID

Lemma 2.1(1) gives ⟨⟨u⟩⟩_{L¹(Q)} ⊂ ⟨⟨u⟩⟩_{L^r(Q)}, so ⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q ≤ ⟨⟨f⟩⟩_{L^r(Q)}·⟨⟨g⟩⟩_{L^s(Q)} and
(F^{1,1}_n)(C,η) ⇒ (F^{r,s}_n)(C,η). With Theorem 1.9 for H (d = 1, ‖H‖ = 1, c_K = 1/π, ω(t) = 4t/π, ‖ω‖_Dini = 2/π) this gives
the upper bounds; the lower bounds are Theorem 1.6/1.7 with κ_H(n) ≥ 0.21 (0.21/4.27 = 0.04918 ≥ 0.049, 0.21/4.07 = 0.0516 ≥
0.051). The constant C is absolute because c_* and C_0 are.

### Item 10. Remark 5.8 (comparison; where NPTV lose a factor n) — VALID

Checked against `data/src/P114/main.tex`, lines 741–828 (NPTV Lemma 3.2 and its proof): the scalar hypothesis is applied with
ε = δd^{-1} to the d coordinate functions f_k (constant Cε^{-1} = Cd/δ: the factor n of the remark), ⟨|f_k|⟩ ≤ √d α_k and
P ⊂ √d 𝓔 give the other factor d, total Cd² (last display). The remark's statement that combining Theorem 1.8 with
Proposition 1.5(2) gives only n² is correct (n·n).

### Item 11. Proposition 6.2, (ML)(ε_0,c) ⇒ (PW_n)(√(π/2)cn, 3^{-d}ε_0) — VALID

My derivation: the change of frame (Lemma 5.7) uses only linearity of T, (ML) in dimension m = dim V (allowed: (ML) is assumed
for every n), and 3P_j ⊂ 3P, which holds for any cube P_j ⊂ P (not only dyadic ones). The iteration needs only (a) the cubes of
one generation are pairwise disjoint and (b) each child is strictly inside its parent (Σ|P_j| ≤ (1−ε_0)|P| < |P|); then the
tree argument gives disjoint E_P with |E_P| ≥ ε_0|P| = 3^{-d}ε_0|3P|, the k-th generation has measure ≤ (1−ε_0)^k|R|
(summable), and the rest is as in Theorem 1.8. C/η = √(π/2)3^dε_0^{-1}cn. The paper's short proof says exactly this. The
sentence "By Lemma 5.6, Dini CZOs satisfy (ML)(1/2, c_*)" is correct.

### Item 12. Remark 6.3 (hypotheses of [NPTV, Lemma 3.2]; order n²) — VALID

Compared with `data/src/P114/main.tex` lines 741–770 (statement) and 776–828 (proof): hypotheses (i)–(iii) are stated
correctly (including the covering hypothesis (iii) and "C = C(T,N) does not depend on f", which the remark renders as
"independent of f and ε" — correct since C = C(T,N)); the use of (iii) (maximal cubes of ∪_k 𝒢_k cover each 𝒢_k) is described
correctly; the order n² for fixed δ is the factor Cd² (with C ∝ δ^{-1}). F3 is applied.

### Item 13. Remark 6.4 (cube example; Hadamard and Urysohn) — VALID

My derivation (rows of A^{-1}): AK = {x : |a^i·x| ≤ 1}, r(AK) = min_i 1/|a^i| ≤ |det A^{-1}|^{-1/n} = |det A|^{1/n} by
Hadamard; |AK| = 2^n|det A|; Urysohn gives M*(AK) ≥ 2|det A|^{1/n}|B|^{-1/n} ≥ 2|B|^{-1/n} r(AK). The paper's version
(ellipsoid E = r A^{-1}B = SB ⊂ K, |Se_i| ≤ 1, Hadamard for S) is equivalent and correct; c_n^{-1} = √(π/2)E|G| follows
from the proof of Lemma 2.4. Asymptotics 2c_n^{-1}|B|^{-1/n} ~ 2√(πn/2)√(n/(2πe)) = n/√e: correct (numerical check below).

### Item 14. Remark 4.13 — CONFIRMED (labelled unverified, used nowhere)

Remark 4.13 is titled "Not part of our results", says "without proof and without the verification applied to the rest of
this paper", uses "appears to give", and ends "Nothing in this paper depends on these values." A search of `main.tex` for
`0.122`, `n/5`, `eighth`, `appears to` finds only line 564 (the remark itself); the abstract, Theorems 1.6–1.7, Corollary 1.10
and §6 use only the verified constants n/8.54, 0.049n, √n/8.2, 0.051√n.

## Duty 4. Citations and quotations (interim; sources downloaded to `/tmp/cbdp_audit2/`, nothing saved in the repository)

- **Quotation.** Compared with `data/src/P114/main.tex` lines 359 and 361 (macros \cz, \bI_d, \F^d, \ref{s:HaarShift}
  expand to "Calderón–Zygmund", I_d, F^d, "3.3"): verbatim. Location "Section 1, page 3 of arXiv:1701.01907v3" is correct
  (page 3 of the v3 PDF, `data/pdf/P114_arxiv.txt`; §1 "Motivations, definitions and results").
- **[NPTV].** Lemma 3.2, Remark 3.3, Theorem 3.4 (η = 3^{-N}/2), Lemma 3.5, Definition 3.6, Theorem 3.7: numbering confirmed
  from the arXiv text. Big Haar shift of complexity r: kernels on Q×Q, constant on R×S with R,S ∈ ch^{r+1}Q, |K_Q| ≤ |Q|^{-1},
  T_Q1_Q = T_Q^*1_Q = 0 — so ½S qualifies with r = 1 (Remark 4.10 correct). **Inaccuracy:** §1.3(1) says the factor Cd² is
  "in the last display of that proof"; in the source the last display is the measure bound Σ_{Q∈𝒢}|Q| ≤ d·(2d)^{-1} = 1/2,
  and Cd² is in the penultimate display (Tf ∈ Cd²𝓔 + … ⊂ Cd²⟨⟨f⟩⟩ + …). See required change R1.
- **[LL] arXiv:2608.24802, Theorem A** (main.tex lines 259–269): 1 ≤ r,s < ∞, 1/r + 1/s > 1, Λ: L^∞_c × L^∞_c → ℂ bilinear,
  hypothesis with an η-sparse family and constant C_Sp, conclusion for ℂ^n-valued functions with a 1/(2·3^d)-sparse family
  and constant ≲_{d,r,s} n^{1+1/r+1/s}η^{-1}C_Sp; the dot product of bodies is the bilinear one (Section "General convex
  bodies"). The paper's statement matches. Title and authors match.
- **[Hyt] arXiv:2301.00617** (compiled locally for numbering): Lemma 4.1 (John, n^{3/2}), Proposition 4.6 (ε_n = nε,
  C_n = Cn^{3/2}; the single-scale hypothesis includes a covering condition), Corollary 5.4 ((1−ε_n)-sparse, c_n = cn^{3/2}),
  Example 5.7 (Dini CZOs: same class as Definition 5.1, and "[Ler16, (3.4)] is formally slightly weaker … as observed in
  [NPTV, Proof of Theorem 3.4]"), Example 5.10 (Banach-valued CZOs, local estimate with L¹(3Q;E)). All as cited.
- **[Ler16]** NYJM 22 (2016) 341–349 (journal page; title matches). Display (3.4) is the recursive claim
  |T(fχ_{3Q_0})|χ_{Q_0} ≤ c_nC_T|f|_{3Q_0} + Σ_j|T(fχ_{3P_j})|χ_{P_j}; the partition of ℝ^n used in the globalization of
  Theorems 1.8–1.9 is the one in the same proof.
- **[LN] Lemma 6.3** (lastversion.tex §6): "If 𝒮 ⊂ 𝒟 is Λ-Carleson, then 𝒮 is 1/Λ-sparse" (dyadic lattice), as used.
- **[LoN]**: scalar sparse domination of multilinear operators ⇒ vector-valued sparse domination for tuples of quasi-Banach
  function spaces with a multilinear UMD condition; averages of norms. As described.
- **MM*-estimate (Theorem 2.6).** The cited combination is standard: Lewis/Figiel–Tomczak-Jaegermann give u with
  ℓ(u)ℓ((u^{-1})^*) ≤ m K(X); since E‖G‖_K = E|G|·M(K) ≤ ℓ(u) and (E|G|)² ≥ m/2, M(K)M*(K) ≤ 2K(X); Pisier:
  K(X) ≤ C log(1 + d(X,ℓ²_m)) ≤ C log(1+√m). So Theorem 2.6 holds with an absolute C_0 (necessarily C_0 ≥ 1/log 2, as the
  case m = 1 shows; the paper's remark "for m = 1 the product equals 1" is correct). Pisier's book chapter titles and pages
  (Ch. 2 "Gaussian Variables. K-Convexity", pp. 13–26; Ch. 3 "Ellipsoids", pp. 27–40) confirmed on Crossref.
- **Bibliographic data** (Crossref, zbMATH, OpenAlex, publisher pages): NPTV Adv. Math. 318 (2017) 279–306 ✓; Hyt JMAA 529
  (2024) no. 2, 127565 ✓; LN Expo. Math. 37 (2019) no. 3, 225–265 ✓; FTJ Israel J. Math. 33 (1979) no. 2, 155–171 ✓; Lew
  Mathematika 26 (1979) no. 1, 18–29 ✓; Pis82 Ann. of Math. 115 (1982) no. 2, first page 375 ✓; Pis89 Cambridge Tracts 94
  (1989) ✓; LoN Math. Z. 301 (2022) no. 1, 1107–1141 — Crossref/zbMATH/OpenAlex/Springer RIS give the article pagination
  1–35, the TU Delft copy of the final published version gives 1107–1141 (35 pages), so the paper's entry is correct; Ler16 ✓;
  Joh48 standard ✓.

## Duty 2. The verified core as written (interim)

- **Fixes of the hostile audit.** F1 applied: no sharpness claim for the factor n of Proposition 1.5(2); Remark 3.2 claims only
  that the factor of Lemma 3.1 cannot be below √m, and §6.2(4) says the best factor is unknown. F2 applied: no Theorem 4.1, no
  (H6), no conditional n log n bound for "general T" anywhere (search for `H6`, `conditional`, `randomi`: no hits); the
  Lorist–Nieraeth attribution is correct. F3 applied: Remark 6.3 states hypothesis (iii) of [NPTV, Lemma 3.2]. The optional
  points O1 (Cotlar with ν = 1/2: the square-root average in the proof of Lemma 5.3) and O2 (Theorem 3.7 applied to the two
  1-separated pieces, Remark 4.10) of the hostile audit are taken over; O4 is respected (no claim that Haar shifts satisfy (ML)).
- **Match with the verified arguments.** The test functions (s_k = 2^{-Lk}, L = max(n,3), quarter patterns, (S1)–(S4)), the index
  classes, Lemmas 4.2–4.6, Proposition 4.7, Lemmas 4.8–4.9 and Theorems 1.6–1.7 are those of `constructor_A.md` §2 as re-derived in
  `audit_hostile.md` §2, with the same constants (ρ_3 = 0.88393, 1 + 1/ln 2 = 2.44270, 4.2625 ≤ 4.27, 3.1053 + 2.7679/(σ−1),
  0.8142√n, 4.07√n, c_H = 4G/π², 1.0566 < 1.06, 0.37n − 0.16). Theorems 1.8–1.9 follow constructor_A §3 with the local estimate
  now proved in full (Lemmas 5.1–5.6, BEYOND items 1–7, audited by auditor 1) and its constant renamed c_* (constructor: 2C_1);
  the final constants 2·3^d√(π/2)c_*n and π3^dC_0c_*n log(n+1) agree with the constructor's 4√(π/2)3^dC_1n and
  2π3^dC_0C_1n log(n+1) under c_* = 2C_1.
- **Line-by-line reading of §§2–5** (statements of Theorems 1.x, proofs of §§3–5, with §4 in full): every inequality and
  constant re-derived; no gap except the false generalization in Remark 4.11 (required change R2) and the two implicit routine
  details noted under Item 8.
- **John position and ℓ-position.** John's theorem is used for symmetric bodies in V (B_V ⊂ AK ⊂ √m B_V, cited [Joh48]);
  Theorem 2.6 (MM*) is stated for symmetric bodies, linear A on V, absolute C_0, log(m+1); the cited combination
  (FTJ/Lewis ℓ-position bounded by the K-convexity constant, Pisier's log bound, [Pis89, Ch. 2–3]) is correct (see Duty 4).
- **Code rerun.** `code/check_constants.py` copied to `/tmp/cbdp_audit2/` and run single-threaded (`OMP_NUM_THREADS=1`, standard
  library only, < 0.2 s): output identical to `code/check_constants.txt` (`diff` empty; 32 checks OK, "ALL CHECKS PASSED").
  The script's closed form for ∬(x−y)^{-1} over rectangles was re-derived (∂_x∂_y[(x−y)log|x−y| − (x−y)] = −(x−y)^{-1}).
  Cosmetic: its docstring says "Theorems 1.7 and 1.8" for the lower-bound constants, which are Theorems 1.6 and 1.7 of the
  paper (optional O-item; `code/` not edited).

## Duty 5. Build and writing rules — PASS

- Three `pdflatex` passes on a copy of `main.tex` in `/tmp/cbdp_audit2/build/`: exit code 0 each time; the log of the third pass
  contains no `Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box (the only grep hit is the package
  name `infwarerr`); 17 pages.
- Committed `main.pdf` versus the fresh build: same size (470635 bytes), `pdftotext -layout` outputs identical; the only byte
  differences are `/CreationDate`, `/ModDate` and the document `/ID`. md5 of `main.tex` and `main.pdf` match `STATUS.md`.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF text shows "Curated by Paata Ivanisvili" on the title
  page and in the even-page running heads. `pdfinfo`: Title "On the dimension dependence of convex body domination", Author
  "Curated by Paata Ivanisvili", Creator and Producer empty; no XMP packet.
- The last line before `\begin{thebibliography}` is exactly "This work was done with Grok Bot and Cursor agents." (under
  `\subsection*{Acknowledgments}`, which amsart sets as a run-in heading, as in the other papers of the project).
- Name search in `main.tex` and the PDF text (company, lab, product, agent and software names, "agent", "bot", e-mail
  domains): the only hit is that acknowledgment line. "Cambridge University Press" in [Pis89] is a publisher.
