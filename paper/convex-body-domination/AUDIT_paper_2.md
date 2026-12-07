**Status: COMPLETE (saved 2026-12-07 17:26 UTC by the system clock). Verdict: PASS WITH MINOR REVISIONS — 4 required text changes (R1–R4), no mathematical error in any result. Re-review round 1 (saved 17:33 UTC): all changes applied correctly; one remaining required change RR1 (undefined symbols in the sentence added at l. 121). Re-review round 2 (appended at the end, saved 17:55 UTC): RR1 resolved, the added real-to-complex reduction in Remark 4.12 is correct, build and PDF clean — PASS.**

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
paper leaves implicit, both routine (only (a) is worth a parenthesis, optional O5): (a) exchanging Σ_{P∈𝒫_i} with ∫_R in the identity for
∫_R Tf·g (justified because Σ_{P∈𝒫_i} 1_P T(f1_{3P}) converges in L²(R), the supports being disjoint and
Σ‖1_P T(f1_{3P})‖²_2 ≤ ‖T‖²‖f‖²_∞3^d|R|); (b) "a cube of 𝒯(R) strictly contained in P lies in one of the P_j" is proved by the
tree argument above (stated in the paper as a parenthetical reason; immediate because all cubes of 𝒯(R) are dyadic
subcubes of R, hence nested or disjoint).

### Item 9. Corollary 1.10, the (r,s) upper bound via γ^{r,s}_n ≤ γ^{1,1}_n — VALID

Lemma 2.1(1) gives ⟨⟨u⟩⟩_{L¹(Q)} ⊂ ⟨⟨u⟩⟩_{L^r(Q)}, so ⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q ≤ ⟨⟨f⟩⟩_{L^r(Q)}·⟨⟨g⟩⟩_{L^s(Q)} and
(F^{1,1}_n)(C,η) ⇒ (F^{r,s}_n)(C,η). With Theorem 1.9 for H (d = 1, ‖H‖ = 1, c_K = 1/π, ω(t) = 4t/π, ‖ω‖_Dini = 2/π) this gives
the upper bounds; the lower bounds are Theorem 1.6/1.7 with κ_H(n) ≥ 0.21 (0.21/4.27 = 0.04918 ≥ 0.049, 0.21/4.07 = 0.0516 ≥
0.051). The constant C is absolute because c_* and C_0 are.

### Item 10. Remark 5.8 (comparison; where NPTV lose a factor n) — VALID

Checked against `data/src/P114/main.tex`, lines 741–828 (NPTV Lemma 3.2 and its proof): the scalar hypothesis is applied with
ε = δd^{-1} to the d coordinate functions f_k (constant Cε^{-1} = Cd/δ: the factor n of the remark), ⟨|f_k|⟩ ≤ √d α_k and
P ⊂ √d 𝓔 give the other factor d, total Cd² (penultimate display of that proof; see R1). The remark's statement that combining Theorem 1.8 with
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

## Duty 2. The verified core as written

- **Fixes of the hostile audit.** F1 applied: no sharpness claim for the factor n of Proposition 1.5(2); Remark 3.2 claims only
  that the factor of Lemma 3.1 cannot be below √m, and §6.2(4) says the best factor is unknown. F2 applied: no Theorem 4.1, no
  (H6), no conditional n log n bound for "general T" anywhere (search for `H6`, `conditional`, `randomi`: no hits); the
  Lorist–Nieraeth attribution is correct. F3 applied: Remark 6.3 states hypothesis (iii) of [NPTV, Lemma 3.2]. The hostile
  audit's own optional points are also taken over: its O1 (Cotlar with ν = 1/2: the square-root average in the proof of
  Lemma 5.3) and its O2 (Theorem 3.7 applied to the two 1-separated pieces, Remark 4.10); its O4 is respected (no claim that
  Haar shifts satisfy (ML)).
- **Match with the verified arguments.** The test functions (s_k = 2^{-Lk}, L = max(n,3), quarter patterns, (S1)–(S4)), the index
  classes, Lemmas 4.1–4.6 with Corollary 4.4, Proposition 4.7, Lemmas 4.8–4.9 and Theorems 1.6–1.7 are those of `constructor_A.md` §2 as re-derived in
  `audit_hostile.md` §2, with the same constants (ρ_3 = 0.88393, 1 + 1/ln 2 = 2.44270, 4.2625 ≤ 4.27, 3.1053 + 2.7679/(σ−1),
  0.8142√n, 4.07√n, c_H = 4G/π², 1.0566 < 1.06, 0.37n − 0.16). Theorems 1.8–1.9 follow constructor_A §3 with the local estimate
  now proved in full (Lemmas 5.2–5.6, BEYOND item 7, assigned to auditor 1) and its constant renamed c_* (constructor: 2C_1);
  the final constants 2·3^d√(π/2)c_*n and π3^dC_0c_*n log(n+1) agree with the constructor's 4√(π/2)3^dC_1n and
  2π3^dC_0C_1n log(n+1) under c_* = 2C_1.
- **Line-by-line reading of §§2–5** (statements of Theorems 1.x, proofs of §§3–5, with §4 in full): every inequality and
  constant re-derived; no gap except the false generalization in Remark 4.11 (required change R2) and the two implicit routine
  details noted under Item 8.
- **Remark 4.11 as written is false** (found in the line-by-line reading; Remark 4.11 is BEYOND item 4, assigned to auditor 1).
  (S1)–(S4) constrain f_k, g_k only on [0,1), while Lemma 4.5 and the case x ∉ [0,1) of Proposition 4.7 use that f and g vanish
  outside [0,1). Counterexample: T = identity; f_k, g_k equal to Example S on [0,1) and to 1 on [1,6), 0 elsewhere. They take
  values in {−1,0,1} and satisfy (S1)–(S4) (1 and 6 lie on every grid s_k/4·ℤ), and Σ_k∫f_kg_k = 5n, so the remark would give
  γ^{1,1}_n(I) ≥ 5n/4.27. But γ^{1,1}_n(I) ≤ 1: for f, g ∈ L^∞_c, the dyadic cubes of side 2^{-j} meeting the supports form a
  1-sparse family, ⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q ≥ |⟨f⟩_Q·⟨g⟩_Q|, and Σ_Q|Q|⟨f⟩_Q·⟨g⟩_Q = ∫E_jf·E_jg → ∫f·g. With "vanishing outside [0,1)"
  added, the remark is correct (the proofs of §4 then apply verbatim). Nothing else in the paper uses Remark 4.11.
- **John position and ℓ-position.** John's theorem is used for symmetric bodies in V (B_V ⊂ AK ⊂ √m B_V, cited [Joh48]);
  Theorem 2.6 (MM*) is stated for symmetric bodies, linear A on V, absolute C_0, log(m+1); the cited combination
  (FTJ/Lewis ℓ-position bounded by the K-convexity constant, Pisier's log bound, [Pis89, Ch. 2–3]) is correct (see Duty 4).
- **Code rerun.** `code/check_constants.py` copied to `/tmp/cbdp_audit2/` and run single-threaded (`OMP_NUM_THREADS=1`, standard
  library only, < 0.2 s): output identical to `code/check_constants.txt` (`diff` empty; 32 checks OK, "ALL CHECKS PASSED").
  The script's closed form for ∬(x−y)^{-1} over rectangles was re-derived (∂_x∂_y[(x−y)log|x−y| − (x−y)] = −(x−y)^{-1}).
  Cosmetic: its docstring says "Theorems 1.7 and 1.8" for the lower-bound constants, which are Theorems 1.6 and 1.7 of the
  paper (optional O8; `code/` not edited).
- **Independent numerics (evidence only).** `code_audit2/check_audit2.py` (numpy and mpmath, single-threaded, 36 s, 13 KB;
  output `code_audit2/check_audit2.out`), written from the statements, not from `code/`:
  - A. Both examples, n = 3 (L = 3, 2500 intervals) and n = 4 (L = 4, 1200 intervals), random and adversarial intervals
    (endpoints near grid points of every scale, intervals leaving [0,1)): exact P_{1,1} (n = 3, maximum over zonotope
    vertices), exact P_{2,2} (Gram matrices), exact P^pw. No violation of Corollary 4.4 (margins ≥ 0.73), of Lemma 4.6(1)
    (|N(J)| ≤ N*(x), with equality attained), or of the pointwise majorants of Proposition 4.7 (margins ≥ 0.34). Maximal
    values P_{1,1} = 0.698 (S) and 0.750 (H) for n = 3, consistent with the hostile audit.
  - B. ∫_0^1 N* = 1.46875 (n = 3) and 1.34570 (n = 4), computed exactly (N* is constant on cells of mesh s_n/4); Monte Carlo in
    exact integer arithmetic 1.24, 1.14, 1.05 (n = 5, 6, 8); bound 1 + (n/L)(1 + 1/ln 2) = 3.4427.
  - C. Lemma 4.9 by two methods not used in `code/`: the Fourier series Σ_m ψ(m) = 0.37122687 = 4G/π² (difference 5·10^{-12});
    direct quadrature of ⟨HW,V⟩ from H1_{[c,d)} = π^{-1}log|(x−c)/(x−d)|: ⟨HW,V⟩ − Nc_H = −0.067314, −0.068768, −0.069199
    for N = 1, 2, 4 (bound 1.06; these agree to 6 digits with `code/check_constants.txt`).
  - D. Remark 6.4: 2c_n^{-1}|B_n|^{-1/n}/(n/√e) = 1.161, 1.0266, 1.00049, 1.000007 for n = 10, 10², 10⁴, 10⁶; and
    M*(AK) ≥ 2|B_n|^{-1/n}r(AK) for 200 random A in each of n = 2, 3, 4 (smallest ratio 1.15).

## Duty 3. Wording versus status

- **Novelty.** §1.5 says "As far as we can tell, Theorems 1.6, 1.7 and 1.9 are new"; Theorem 1.8 "may be folklore";
  Proposition 1.5 "is elementary", with its ingredients credited to [NPTV, Lemma 3.2] and [Hyt, Lemma 4.1]. This matches
  STATUS.md (R2, R3, R5 new as far as we can tell; R4 possibly folklore; R1 known in substance) and the literature conclusions of
  `audit_hostile.md` §7. "(Q-pw) is open, and the growth rates in (Q-rate) have not been determined" is hedged ("As far as we
  know"). No priority, sharpness or optimality claims ("first" occurs only as an ordinal or inside the NPTV quotation,
  "optimal" only in the question of §6.2(3), "sharp" only in a label).
- **Credits.** NPTV (Theorems 3.4, 3.7, Lemma 3.2), Hytönen (Proposition 4.6, Corollary 5.4, Examples 5.7, 5.10), Laukkarinen–
  Lorist (Theorem A), Lerner (3.4), Lorist–Nieraeth, FTJ/Lewis/Pisier for the MM*-estimate, John: all credited where used. The
  globalization partition of §5.3 is Lerner's (proof of [Ler16, Theorem 3.1]) and is not credited (optional O4).
- **Overclaims of scope** (all minor, none affects a theorem):
  - §6.2(3) says "the necessary loss is n" for all (r,s) with 1/r + 1/s > 1, but Theorem 1.6 covers only r, s ∈ [1,2]. For
    s > 2 the L^s bodies are larger, so the lower bound does not transfer. Required change R4. (STATUS.md line 18 repeats
    "between 1 and 1 + 1/r + 1/s"; the curator may wish to align it.)
  - §1.3(3) states the LL bound "in our notation" for arbitrary real forms and refers to Remark 4.12, which treats only Λ_S
    and Λ_H. For a general real form, the passage to a complex scalar bound needs the four forms Λ(u_i, v_j) with four sparse
    families, and the union of four sparse families of arbitrary cubes is sparse only via a Carleson-to-sparse theorem for
    general collections [Hänninen, Ark. Mat. 56 (2018) 333–339, arXiv:1709.10457: Carleson over unions ⇔ sparse, same
    constant, for any countable family of Borel sets]. The statement is true; the justification is missing. Required
    change R3.
  - Abstract: "For sparse forms this was proved by Laukkarinen and Lorist" omits 1/r + 1/s > 1 (r, s are not yet defined
    there); "Hence the exponent of n in any general implication … is at least 1" and the parallel sentence after Theorem 1.7
    are proved for r, s ∈ [1,2] only. Optional O1.
  - §1.1/§1.2: "The quoted passage asks whether …" and "the quoted passage, and its bilinear analogue, ask the following"
    (including (Q-rate)). The passage states an unproved general claim; it does not ask (Q-rate). Optional O3.
- **The paper's own limitations are stated honestly**: Remark 3.2 and §6.2(4) (F1), the remark after Proposition 6.2 ("We do not
  know whether (PW_1) implies (ML)"), §6.2(1)–(2) (gaps √n versus n, the logarithm), Remark 4.13 (unverified constants).

## Duty 4. Citations and quotations (sources downloaded to `/tmp/cbdp_audit2/`, nothing saved in the repository)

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
  bodies"). The paper's statement matches. Title and authors match. The translation "in our notation" for general real
  forms is not covered by Remark 4.12 (see Duty 3 and R3).
- **[Hänninen 2018]** (not cited by the paper; proposed in R3): Ark. Mat. 56 (2018), no. 2, 333–339,
  doi:10.4310/arkiv.2018.v56.n2.a8 (Crossref); arXiv:1709.10457, main theorem: for a locally finite Borel measure without
  point masses and a countable collection of Borel sets, coefficients are Carleson (Σ_{S⊂Ω}λ_S ≤ Cμ(Ω) for every union Ω of
  sets of the collection) if and only if they are sparse, with the same constant.
- **[Hyt] arXiv:2301.00617** (compiled locally for numbering): Lemma 4.1 (John, n^{3/2}), Proposition 4.6 (ε_n = nε,
  C_n = Cn^{3/2}; the single-scale hypothesis includes a covering condition), Corollary 5.4 ((1−ε_n)-sparse, c_n = cn^{3/2}),
  Example 5.7 (Dini CZOs: same class as Definition 5.1, and "[Ler16, (3.4)] is formally slightly weaker … as observed in
  [NPTV, Proof of Theorem 3.4]"), Example 5.10 (Banach-valued CZOs, local estimate with L¹(3Q;E)). All as cited.
- **[Ler16]** NYJM 22 (2016) 341–349 (journal page; title matches). Display (3.4) is the recursive claim
  |T(fχ_{3Q_0})|χ_{Q_0} ≤ c_nC_T|f|_{3Q_0} + Σ_j|T(fχ_{3P_j})|χ_{P_j}; the partition of ℝ^n used in the globalization of
  Theorems 1.8–1.9, and the passage to the (2·3^d)^{-1}-sparse family {3Q}, are those of the proof of [Ler16, Theorem 3.1]
  (uncredited in §5.3; optional O4).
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

## Duty 5. Build and writing rules — PASS

- Three `pdflatex` passes on a copy of `main.tex` in `/tmp/cbdp_audit2/build/`: exit code 0 each time; the log of the third pass
  contains no `Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box (the only grep hit is the package
  name `infwarerr`); 17 pages.
- Committed `main.pdf` versus the fresh build: same size (470635 bytes), `pdftotext -layout` outputs identical; the only byte
  differences are `/CreationDate`, `/ModDate` and the document `/ID`. md5 of `main.tex` and `main.pdf` match `STATUS.md`.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF text shows "Curated by Paata Ivanisvili" on the title
  page and in the even-page running heads. `pdfinfo`: Title "On the dimension dependence of convex body domination", Author
  "Curated by Paata Ivanisvili", Creator and Producer empty; no XMP packet.
- The last line before `\begin{thebibliography}` (line 801) is exactly the mandated acknowledgment sentence, compared
  character by character with the sentence prescribed in the audit task (it is not repeated here because of the hygiene rule
  of `targets/ROLES.md`). It sits under `\subsection*{Acknowledgments}`, which amsart sets as a run-in heading, as in the other
  papers of the project.
- Name search in `main.tex` and the PDF text (company, lab, product, agent and software names, "agent", "bot", e-mail
  domains): the only hit is that acknowledgment line. "Cambridge University Press" in [Pis89] is a publisher.

## Verdict: PASS WITH MINOR REVISIONS

No mathematical error in any theorem, proposition, lemma or corollary. Blind items 8–13: VALID; item 14: confirmed. Fixes F1–F3
are applied, Theorem 4.1/(H6) does not appear, and the blind-reconstruction constants appear only in Remark 4.13, marked
unverified and unused. Build, metadata and writing rules: pass. The four required changes are local text corrections: one
false remark that nothing uses, one unjustified restatement of a known result, one overstated scope, and one wrong pointer
into a source.

### Required changes

- **R1** (§1.3, item 1; `main.tex` line 119). Replace "(the factor $Cd^2$ in the last display of that proof, in their
  notation)" by "(the factor $Cd^2$ in the penultimate display of that proof, in their notation)". In [NPTV] the last display
  of the proof of Lemma 3.2 is the measure bound Σ_{Q∈𝒢}|Q| ≤ 1/2.
- **R2** (Remark 4.11; line 556). Replace "and some functions $f_k,g_k$ with (S1)--(S4)" by "and some functions
  $f_k,g_k\colon\R\to\{-1,0,1\}$, vanishing outside $[0,1)$, with (S1)--(S4)". As written, the remark is false (counterexample
  in Duty 2: the identity operator, with test functions equal to 1 on [1,6)).
- **R3** (§1.3, item 3, line 121, together with Remark 4.12, line 560). The sentence "In our notation (see
  Remark~\ref{r:complex} for real versus complex scalars), $\gamma^{r,s}_n\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1$" claims the
  bound for all real forms, but Remark 4.12 treats only Λ_S and Λ_H. Do one of the following.
  (a) Insert in Remark 4.12, after "which is sparse by the Carleson argument given there.":
  "More generally, let $\Lambda$ be a real form satisfying $(\F^{r,s}_1)(C,\eta)$, extended bilinearly to complex functions
  by $\Lambda(u,v)=\Lambda(u_1,v_1)-\Lambda(u_2,v_2)+i\Lambda(u_1,v_2)+i\Lambda(u_2,v_1)$. Bounding the four real terms with four
  $\eta$-sparse families gives $|\Lambda(u,v)|\le4C\sum_{Q\in\cS}|Q|\av{|u|^r}_Q^{1/r}\av{|v|^s}_Q^{1/s}$, where $\cS$ is the
  union of the four families. Since $\sum_{Q\in\cS,\,Q\subset\Omega}|Q|\le4\eta^{-1}|\Omega|$ for every union $\Omega$ of cubes
  of $\cS$, the family $\cS$ is $\eta/4$-sparse by~\cite{Han18}. So \cite[Theorem~A]{LL} applies to the complex extension of
  $\Lambda$, and the second part of this remark gives $\gamma^{r,s}_n\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1$ for real forms."
  Also add the bibliography item "\bibitem[Han18]{Han18} T.~S.~H\"anninen, \emph{Equivalence of sparse and Carleson
  coefficients for general sets}, Ark. Mat. \textbf{56} (2018), no.~2, 333--339." (checked on Crossref and against
  arXiv:1709.10457).
  (b) Or restrict the claim: replace the sentence by "In our notation, for $T\in\{\Sib,H\}$ this gives
  $\gamma^{r,s}_n(T)\lesssim_{d,r,s}n^{1+1/r+1/s}$ (Remark~\ref{r:complex})."
- **R4** (§6.2, item 3; line 788). Replace "and the necessary loss is $n$ (Theorem~\ref{t:intro-forms} with
  Remark~\ref{r:complex})" by "and, for $r,s\in[1,2]$, the necessary loss is at least $n$ (Theorem~\ref{t:intro-forms} with
  Remark~\ref{r:complex})". Theorem 1.6 does not cover r > 2 or s > 2.

### Optional changes

- **O1** (scope phrases). In the abstract (line 51), replace "For sparse forms this was proved" by "For $(r,s)$ sparse forms with
  $1/r+1/s>1$ this was proved", and "Hence the exponent of $n$" by "Hence, for $r,s\in[1,2]$, the exponent of $n$". After
  Theorem 1.7 (line 157), replace "So Theorem~\ref{t:intro-forms} shows that any implication" by "So
  Theorem~\ref{t:intro-forms} shows that, for $r,s\in[1,2]$ with $\sigma>1$, any implication".
- **O2** (line 121). Replace "answered (Q-form) in the affirmative:" by "answered (Q-form) in the affirmative for
  $1/r+1/s>1$:".
- **O3** (lines 67 and 107). Replace "The quoted passage asks whether" by "The quoted passage leaves open whether", and "In this
  language the quoted passage, and its bilinear analogue, ask the following." by "In this language the quoted passage leads
  to the following questions." The passage states an unproved claim, and (Q-rate) is the paper's own question.
- **O4** (§5.3, line 726). After "form a countable partition $\mathcal R$ of $\R^d$", add "(as in the proof
  of~\cite[Theorem~3.1]{Ler16})".
- **O5** (§5.4, line 745). After the displayed identity for $\int_RTf\cdot g$, add: "(the sums over $\mathcal P_i$ may be exchanged
  with the integral, since the functions $\one_PT(f\one_{3P})$, $P\in\mathcal P_i$, have disjoint supports and
  $\sum_{P\in\mathcal P_i}\|T(f\one_{3P})\|_2^2\le3^d\|T\|^2\|f\|_\infty^2|R|$)".
- **O6** (§1.3, item 2; line 120). Replace "a scalar single-scale estimate with exceptional set of relative measure
  $\varepsilon$" by "a scalar single-scale estimate with exceptional set of relative measure $\varepsilon$, required for every
  disjoint family of cubes covering the exceptional cubes,". This is the form of the hypothesis of [Hyt, Proposition 4.6].
- **O7** (`STATUS.md`, for the curator). Lines 50 and 106 repeat "the factor Cd² in the last display" (see R1). Line 18 gives
  the optimal exponent as "between 1 and 1 + 1/r + 1/s", but the lower bound 1 is proved only for r, s ∈ [1,2] (see R4). If R3(a)
  is adopted, the reference count becomes twelve.
- **O8** (`code/check_constants.py`, docstring). "Theorems 1.7 and 1.8" should be "Theorems 1.6 and 1.7".

## Re-review (round 1)

Audited files: `main.tex` md5 7399bcb54493054971371d3d35ab56a2, `main.pdf` md5 02aa9a1c64d0e201aea9bad835a2ab74 (as in
`REVISIONS.md`), against the pre-revision source `/tmp/cbdp_main_before_rev.tex` (md5 9911f92f…, the version audited above).
`diff` shows exactly 12 changed source lines (51, 67, 107, 119–121, 157, 536, 556, 726, 748, 788); nothing else changed.

### 1. My required and optional changes

| Item | Where | Applied | Comment |
|---|---|---|---|
| R1 | l. 119 | yes, verbatim | "penultimate display" |
| R2 | l. 556 (Remark 4.11) | yes, verbatim | the counterexample no longer applies; with the support condition the remark follows from §4 as written |
| R3, option (b) | l. 121 | yes, verbatim | correct by Remark 4.12, but the new sentence uses the symbols 𝖲 and H before they are introduced (l. 143); see RR1 |
| R4 | l. 788 | yes, in audit 1's wording (R2(a)) | "for r,s ∈ [1,2] a loss of order at least n is necessary …; for r > 2 or s > 2 we have no lower bound": correct, and it contains R4 |
| O1 | abstract l. 51, l. 157 | yes (abstract and l. 157 in audit 1's equivalent wording) | "Hence, for such r,s, … (r,s) sparse forms is at least 1"; l. 157 "for r,s ∈ [1,2] with 1/r+1/s>1" |
| O2 | l. 121 | yes | "in the affirmative for 1/r+1/s>1" |
| O3 | l. 67, l. 107 | yes, verbatim | |
| O4 | l. 726 | yes, verbatim | [Ler16, Theorem 3.1] is the right place (checked in the journal PDF) |
| O5 | l. 748 | yes | placed directly after the display; the bound Σ‖T(f1_{3P})‖²_2 ≤ ‖T‖²‖f‖²_∞Σ|3P| ≤ 3^d‖T‖²‖f‖²_∞|R| is right and gives L²(R) convergence of the generation sums, since 1_P D_P = 1_P T(f1_{3P}) − Σ_j 1_{P_j}T(f1_{3P_j}) with the P_j in the next generation (l. 699) |
| O6 | l. 120 | yes, verbatim | accurate: Hytönen's condition is for disjoint families not strictly inside an exceptional cube that cover all exceptional cubes; for dyadic cubes this is the same as "every exceptional cube lies in a cube of the family", which is how the paper uses "covers" (Remark 6.3) |
| O7 | `STATUS.md` ll. 18, 50, 106 | yes | "penultimate display" twice; "between 1 (lower bound proved for r, s ∈ [1,2]) and 1 + 1/r + 1/s"; the reference count stays eleven (R3(b), 11 `\bibitem`s) |
| O8 | `code/check_constants.py` l. 7 | yes | only that docstring line differs; rerun single-threaded, output identical to `code/check_constants.txt` |

### 2. Audit 1's changes

- **Audit 1 R1** (Remark 4.11 support condition) is the same change as my R2; applied once, correctly.
- **Audit 1 R2** (scope r, s ∈ [1,2]): (a) l. 788, (b) l. 157 and (c) the abstract are applied verbatim and are correct.
  "For r > 2 or s > 2 we have no lower bound" is accurate: for s > 2 the L^s bodies are larger, so neither the hypothesis nor
  the conclusion transfers from s = 2.
- **Audit 1 O7** (Remark 4.10, l. 536): "each bounded on L² with norm at most ½ (the operators T_K act on the mutually orthogonal
  spaces spanned by the Haar functions of the children of K)". Correct: T_K swaps h_{K−} and h_{K+} and vanishes on the
  orthogonal complement of their span; these two-dimensional spaces are mutually orthogonal for distinct K, so a sum of T_K
  over any set of K has norm ≤ 1, and each parity part of ½𝖲 has norm ≤ ½. L² boundedness is part of NPTV's definition of a
  (generalized) big Haar shift (`data/src/P114/main.tex` l. 1082), and the parity split matches NPTV's definition of
  1-separated shifts (T_Q ≠ 0 only for Q ∈ ∪_j 𝒟_{k+2j}; l. 1110 there).
- **Audit 1 O1** (= my O8): see above.
- None of these changes introduces an error.

### 3. The general real-form claim after R3(b)

`\gamma^{r,s}_1` no longer occurs anywhere. The remaining uses of [LL, Theorem A] are:
- the abstract, which describes Laukkarinen–Lorist's theorem in their own (complex) setting;
- l. 121, now restricted to 𝖲 and H via Remark 4.12;
- l. 157, the lower-bound side, transferred to complex implications by Remark 4.12;
- §6.2(3), l. 788: "the known loss is at most of order n^{1+1/r+1/s} [LL]" for bilinear forms, which is LL's complex statement,
  with the lower bound again transferred by Remark 4.12.

No statement still relies on γ^{r,s}_n ≲ n^{1+1/r+1/s}γ^{r,s}_1 for general real forms. Remark 4.12 itself is unchanged and
still says only what is needed ("This does not affect the comparison with Theorem 1.6").

### 4. Build, PDF, metadata, writing rules

- Three `pdflatex` passes on a copy in `/tmp/cbdp_audit2/build_r1/`: exit 0 each time. The third log has no warning, undefined
  reference, or over/underfull box; 17 pages.
- Committed `main.pdf` versus the fresh build: same size (471572 bytes), identical `pdftotext -layout` output. The only byte
  differences are `/CreationDate`, `/ModDate` and `/ID`.
- Metadata are unchanged: `\hypersetup` (l. 5) and `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 46) are as
  before. `pdfinfo` gives Author "Curated by Paata Ivanisvili", Creator and Producer empty, and no XMP. The author line
  appears on the title page and in the 8 even-page running heads.
- The last line before `\begin{thebibliography}` is still exactly the mandated acknowledgment sentence (l. 801, unchanged).
  A name search of the revised source finds no other company, lab, product or agent name.
- `STATUS.md` (not a paper file): line 21 still lists the pre-revision md5s (9911f…, 39a9…) in the "Paper" bullet, while the
  Status section (l. 144) has the current ones (optional, for the curator).

### Verdict (round 1): one remaining required change

- **RR1** (§1.3, item 3, l. 121). The sentence added under R3(b), which I proposed, uses the symbols 𝖲 and H 22 lines before
  they are defined (l. 143). Replace
  "In our notation, for $T\in\{\Sib,H\}$ this gives $\gamma^{r,s}_n(T)\lesssim_{d,r,s}n^{1+1/r+1/s}$ (Remark~\ref{r:complex})."
  by
  "In our notation, for the sibling Haar shift $\Sib$ and the Hilbert transform $H$ of Theorem~\ref{t:intro-forms} below, this
  gives $\gamma^{r,s}_n(T)\lesssim_{r,s}n^{1+1/r+1/s}$ for $T\in\{\Sib,H\}$ (Remark~\ref{r:complex})."
  (The subscript d is dropped because both operators act on ℝ.)

Everything else passes. Once RR1 is applied verbatim and the three-pass build is still clean, the paper may be marked final
without another round of review from me. I applied RR1 verbatim to a scratch copy (`/tmp/cbdp_audit2/build_rr1/`): three
passes exit 0, no warning or over/underfull box, still 17 pages, and the sentence renders as intended.

Optional (not blocking): in `STATUS.md`, update the md5s in line 21. At l. 788, "we have no lower bound" could read "we have
no lower bound growing with $n$".

## Re-review (round 2)

2026-12-07, 17:46–17:55 UTC. Audited `main.tex` md5 938d226945c3044f04b535c8f7ddae98 and `main.pdf` md5
de5e44374794e3e5aaf6cf968269f818, the values in `REVISIONS.md` Round 2. I diffed them against the pre-round source
`/tmp/cbdp_main_before_rr1.tex` (md5 7399bcb5…). Exactly two lines change: l. 121 (§1.3 item 3) and l. 560 (Remark 4.12,
new "Third, …" paragraph). Lines 1–120 and 561 to the end are byte-identical to the pre-round source. Scratch:
`/tmp/cbdp_audit2/build_r2/`.

### My RR1
Resolved. The symbols 𝖲 and H are named in the sentence where they first appear ("for $T\in\{\Sib,H\}$, the sibling Haar
shift and the Hilbert transform of Theorem 1.6 below"), and their bound is now $\lesssim_{r,s}$.

**Correction to my round-1 check (3).** Audit 1 is right. The paper's functions are real unless stated otherwise (l. 70),
and Definition 1.3 uses ℝⁿ-valued functions, so the abstract (l. 51), the first sentence of §1.3 item 3 and §6.2(3) (l. 788) are statements about real
forms. They therefore did need the real-form transfer, and my reading of them as descriptions of LL's complex setting was
too lenient. The new paragraph supplies the transfer, which settles the point.

### The reduction (Remark 4.12, "Third, …")
Correct. Each step checks against the paper and the sources:
1. **The scalar hypothesis.** For n = 1, $(\F^{r,s}_1)(C,\eta)$ is the scalar (r,s) sparse form bound for real u, v
   (l. 105), with 1 ≤ r, s < ∞ from Definition 1.3.
2. **The complex extension.** $\Lambda(u,v)=\Lambda(u_1,v_1)-\Lambda(u_2,v_2)+i(\Lambda(u_1,v_2)+\Lambda(u_2,v_1))$ is
   ℂ-bilinear; I checked $\Lambda(iu,v)=i\Lambda(u,v)$. This is LL's convention: they treat bilinear forms
   $L^\infty_c\times L^\infty_c\to\mathbb C$ and extend them by $\Lambda(\vec f,\vec g)=\sum_j\Lambda(f_j,g_j)$.
   - On real ℝⁿ-valued functions this extension equals the paper's $\Lambda(f,g)$.
   - $|\Lambda(u,v)|\le\sum_{j,k}|\Lambda(u_j,v_k)|$.
3. **The four families.** For the η-sparse family of the real pair $(u_j,v_k)$, take
   $a_Q=\av{|u_j|^r}_Q^{1/r}\av{|v_k|^s}_Q^{1/s}$.
   - Since $|u_j|\le|u|$ and $|v_k|\le|v|$, we have $a_Q\le\av{|u|^r}_Q^{1/r}\av{|v|^s}_Q^{1/s}\le m(x)$ for $x\in Q$.
   - Lemma 2.2 (`l:sparsesum`) then gives $|\Lambda(u_j,v_k)|\le C\eta^{-1}\int m$; summing the four pairs gives
     $4C\eta^{-1}\int m$.
   - $\int m<\infty$, because $m(x)\lesssim|x|^{-d(1/r+1/s)}$ at infinity for $u,v\in L^\infty_c$, and $1/r+1/s>1$.
4. **From ∫m to a sparse form.** [LoN, (2.1)] is $\|M_{\vec r}(\vec f)\|_{L^1}\eqsim\sup_{\mathcal S}\sum_{Q\in\mathcal
   S}|Q|\prod_j\av{f_j}_{r_j,Q}$.
   - LoN number equations by section, and this is the first numbered equation of their §2.
   - The supremum runs over sparse families, which in LoN means ½-sparse (§2.2 there).
   - With $\vec r=(r,s)$, the supremum is finite, so a ½-sparse $\mathcal S$ attaining half of it gives
     $\int m\lesssim_{d,r,s}\sum_{Q\in\mathcal S}|Q|\av{|u|^r}_Q^{1/r}\av{|v|^s}_Q^{1/s}$.
   - This is exactly the first step of LL's proof of their Theorem 3.4, the arbitrary-cube form of Theorem A, which cites
     the same equation.
5. **Applying LL and returning to real forms.** The complex extension satisfies the hypothesis of [LL, Theorem A] with
   constant $\lesssim_{d,r,s}\eta^{-1}C$ and sparseness ½. Its conclusion holds for ℂⁿ-valued functions, with a
   $1/(2\cdot3^d)$-sparse family and constant $\lesssim_{d,r,s}n^{1+1/r+1/s}\eta^{-1}C$.
   - The second part of the remark restricts this to real f, g at a factor 4, so $(\F^{r,s}_n)(C_n,1/(2\cdot3^d))$ holds
     with $C_n\lesssim n^{1+1/r+1/s}\eta^{-1}C$.
   - Hence $\gamma^{r,s}_n(\Lambda)\le2\cdot3^dC_n$. Taking the infimum over (C, η) gives the claim, which is trivial if
     $\gamma^{r,s}_1(\Lambda)=\infty$.

**The new l. 121 sentence** is correct in both parts. The general bound is the reduction above. For 𝖲 and H (d = 1),
$\gamma^{r,s}_1\lesssim1$, because $(\PW_1)$ implies $(\F^{r,s}_1)$ (l. 536) and both operators have pointwise sparse
bounds with absolute constants. With the reduction, the abstract, §6.2(3) and `STATUS.md` l. 18 are justified as written.

### Build, PDF, metadata
- **Build.** Three `pdflatex` passes on a copy each exit with status 0. The final log has no LaTeX or package warning, no
  undefined reference, no rerun request and no over- or underfull box; its only matches are package banners and an info
  line. The PDF has 17 pages.
- **Committed PDF.** It matches the fresh build: both are 473237 bytes and `pdftotext -layout` output is identical.
  - All 17 pages rendered at 80 dpi are pixel-identical.
  - All 70 differing bytes lie inside the `/CreationDate`, `/ModDate` and `/ID` strings.
  - There is no XMP metadata.
- **Metadata.** `pdfinfo` shows Title "On the dimension dependence of convex body domination", Author "Curated by Paata
  Ivanisvili", and empty Creator and Producer.
- **Unchanged parts of the source.** `\hypersetup` (l. 5) and `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
  (l. 46) are unchanged. So are the mandated acknowledgment sentence (l. 801, still the last line before the
  bibliography) and the bibliography.
- **Writing rule.** A name search of `main.tex` finds names only in that acknowledgment line.
- **The inserted text.** It renders correctly in the PDF, with citations [LoN22, (2.1)] and [LL26, Theorem 3.4] and
  "Lemma 2.2".

### Notes (not blocking, outside the paper)
- `REVISIONS.md` Round 2 (and the round-2 request) calls `l:sparsesum` "Lemma 2.4". It is Lemma 2.2; Lemma 2.4 is
  `l:gauss`. The paper itself prints the correct number via `\ref`.
- `STATUS.md` l. 21 still lists the pre-revision md5s (9911f…, 39a9…); l. 145 has the current ones.

**Verdict (round 2): PASS — the paper may be marked final.**
