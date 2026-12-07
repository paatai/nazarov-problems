# Paper audit 2 — paper/sparse-matrix-weights

Referee: paper auditor 2 (independent of auditor 1). Audited version: `main.tex` md5 d47e5293b6ecb0d39dbbbb6a4c031cc4,
`main.pdf` md5 6114672a713f11c49aadda7486ed0610 (23 pp.). Started 2026-12-07 13:06 UTC.

Status: COMPLETE (13:31 UTC). **Verdict: PASS WITH MINOR REVISIONS** — one required change (R1, a false
unconditional inequality in the introduction), optional changes O1–O9. Details in §8.

## 0. Scope and method
- Duty 1: independent derivations of items 13–23 of `STATUS.md` (read statement, derive, then compare with the paper).
- Duty 2: the verified core as written (Theorem 4.6 line by line; Theorem 5.3 as a conditional result; the other proofs);
  rerun of `code/`; additional independent code for §5 (`code_audit2/`).
- Duties 3–5: wording vs status, citations, build.
- Sources downloaded to `/tmp/audit2_src/` only (not in the repository): DP26 arXiv:2611.29784 (TeX, compiled in /tmp to read
  off the numbering), DPTV arXiv:2402.06961, BYY arXiv:2609.33560, CU arXiv:2508.13352, BCTW arXiv:1611.06667 (DPTV and BCTW
  compiled in /tmp with a stub for the missing `bbm`/`MnSymbol` packages, to read off the numbering); BW and IKP from earlier
  /tmp downloads of their arXiv sources; NPTV from `data/src/P114/main.tex` (compiled in /tmp after disabling `MnSymbol`).
  [TV] (Adv. Nonlinear Stud. 25 (2025) 285–297, open access): the publisher blocks scripted downloads; a public web-archive
  snapshot (2025-04-29) of the publisher's open-access full-text page was retrieved and read (see item 23).
- Scratch: `/tmp/smw_a2/` and `paper/sparse-matrix-weights/code_audit2/` (one script, one output file, both < 11 kB).
  (My first scratch directory name in /tmp collided with another audit's directory; I removed only my own copies there.)

## 1. Build, PDF, metadata, writing rules (duty 5)
- Three `pdflatex` passes on a copy of `main.tex` in /tmp: exit 0 each time; the final log has no `Warning`, no undefined
  reference or citation, no `Overfull`/`Underfull` box. 23 pages. Auxiliary files only in /tmp.
- The rebuilt PDF has the same size (546970 bytes) as the committed one, and `pdftotext -layout` of the two is identical; a
  byte comparison shows differences only in `/CreationDate`, `/ModDate` and `/ID`. **The committed PDF is current.**
- `pdfinfo`: Title "Positive sparse operators and matrix weights: the exponent 3/2 is sharp in dimension three, and linear
  bounds for balanced 2x2 weights"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty. `\author{\NoCaseChange{Curated
  by Paata Ivanisvili}}` (line 48), `pdfauthor={Curated by Paata Ivanisvili}` (line 5). Correct.
- Acknowledgment (lines 1028–1029): an unnumbered "Acknowledgments" subsection containing exactly the required one-line
  acknowledgment, character for character the same line as in the other papers of the repository (not quoted here, since
  this report is not a paper). It is the only company/product mention in `main.tex` and in the PDF text (case-insensitive
  scan for company, lab and product names). DP26's own AI-assistance disclosure is not mentioned. Correct.

## 2. Code (duty 2, rerun)
Both scripts were rerun single-threaded (`taskset -c 0`, all BLAS/OpenMP thread-count variables set to 1) in /tmp:
`dp3_checks.py all` (7.4 s), `dptv_checks.py 50 3 0.1 100` (5.2 s), `50 2 0.3 1`, `1000 3 0.45 4`. **All four outputs are
byte-identical to the stored `code/out_*.txt`.** Every number quoted in Remark 4.7, §9.1 (text and Table 1), §9.2 and
Remark 8.6 was compared with these outputs and agrees (e.g. [W_N]/N: 5.0472 → 2.1281; ‖L_I‖/[W_N]^{3/2} ∈ [0.1420, 0.1453];
Λ_N/‖L_I‖ ∈ [0.6015, 0.6511]; S′_< norms 10.674491, 8.688420, 65.512324; S_< norms 19.634/10.675, 18.155/8.688,
104.831/65.512; dense-vs-Gram rel. error ≤ 7.4·10⁻¹³; balance ≤ 5.9·10⁻¹⁴; Table 1 row by row).
Independent code for §5: see §5 below.

## 3. Independent derivations, items 13–23 (duty 1)
(Each item: statement read, own derivation written first, then compared with the paper.)

### Item 13 — Proposition 4.2 for general R ∈ D. **VALID.**
Own derivation. From W = E(−b)ᵀD(p)E(−b): E(b)ᵀe₁ = e₁ and E(−b)e₃ = e₃, so Ve₁ = pE(b)e₁ = p(1, b, b²/2) and
We₃ = pE(−b)ᵀe₃ = p(b²/2, −b, 1); ⟨WVe₁,Ve₁⟩ = V₁₁ = p and ⟨VWe₃,We₃⟩ = W₃₃ = p. All entries are integrable (W, V ∈ L¹).
Put f = 1_R Ve₁, g = 1_R We₃: ‖f‖²_{L²(W)} = ‖g‖²_{L²(V)} = p(R). Pointwise |⟨h,k⟩| = |⟨W^{1/2}h, W^{−1/2}k⟩| ≤ ⟨Wh,h⟩^{1/2}⟨Vk,k⟩^{1/2},
so ∫L_S f·g ≤ ‖L_S f‖_{L²(W)}‖g‖_{L²(V)} ≤ ‖L_S‖_W p(R). And ∫L_S f·g = Σ_{I∈S}|I|⟨f⟩_I·⟨g⟩_I. For dyadic I, R: I∩R ∈ {∅, I, R}.
(i) I∩R = ∅: term 0. (ii) I ⊂ R: ⟨f⟩_I·⟨g⟩_I = (⟨p⟩,⟨pb⟩,½⟨pb²⟩)·(½⟨pb²⟩,−⟨pb⟩,⟨p⟩) = ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩²_I =
(2|I|²)⁻¹∬_{I×I}p(x)p(y)(b(x)−b(y))² ≥ 0. (iii) I ⊋ R: ⟨f⟩_I = (|R|/|I|)⟨Ve₁⟩_R, same for g, so the term is
|I|(|R|/|I|)²·(variance on R) ≥ 0. Dropping (iii) and dividing by p(R) > 0 gives the claim.
Comparison: the paper's proof (lines 382–392) is this argument, with the same three cases. Nothing missing.

### Item 14 — Definition 4.3, facts (a)–(c), Lemma 4.4. **VALID** (optional wording O2, O3).
Identification with DP26 §4 (TeX lines 783–812): "in each dyadic half of an active interval, its right child continues and its
left child exits", p = 2^j/√N on exits of step j and 2^N/√N on intervals reaching step N, b = Σ_j 2^{−j/2}Σ_{I∈I_j}η_I, and the
quadratic form z₁²/p + (z₂−bz₁)² + p(z₃−bz₂+½b²z₁)². This is Definition 4.3 with c = N^{−1/2} and (4.1). DP26 also states the
formula for p_I (their (eq:three-p-average)) and ∫_K pη_K = 0, as the paper says (line 425).
Own derivations.
- (a) Induction: I_{j+1} consists of two disjoint quarters of each element of I_j, so 2^{j} disjoint intervals of length 4^{−j}.
  If I ∈ I_j, I′ ∈ I_k, j < k ≤ N, I∩I′ ≠ ∅: I′ lies in an element of I_{j+1}, i.e. in a continuing quarter K of some I″ ∈ I_j;
  then I″ meets I, so I″ = I and I′ ⊂ K ∈ {I_{−+}, I_{++}}; η_I is constant on each quarter.
- (b) Each active interval is the disjoint union of its two exits and its two continuing quarters; iterating, I⁰ is the disjoint
  union of all exits and the 2^N final intervals; count 2(2^N−1)+2^N = 3·2^N−2. If a terminal T meets I ∈ I_j and T is an exit
  of I′ ∈ I_k: k < j is impossible (by (a), I ⊂ a continuing quarter of I′, disjoint from the exits of I′), k = j forces I′ = I,
  and k > j gives T ⊂ I′ ⊂ a continuing quarter of I by (a); a final T lies in a continuing quarter of I by (a) with k = N.
  So p, b (each η_I is constant on quarters of I and 0 off I) are constant on terminal intervals, W_N is a finite step function
  with positive definite values, hence a matrix weight. The paper's one-line argument (line 410) omits the cases k ≤ j, I′ ≠ I
  of the exit case; they are immediate (optional O3).
- (c) If J is neither active nor a half of an active interval, the active intervals containing J form a finite chain (dyadic
  intervals containing J are nested; I⁰ is one); let I ∈ I_j be the smallest. J ⊊ I and J is not a half, so J lies in a quarter
  of I; that quarter is an exit, or an element of I_{j+1}, which cannot be active by minimality, so j+1 = N and it is final.
  Matches the paper (line 408). Fact (c) is exactly what Lemmas 4.5 and 5.2 need (the tree of Definition 5.1 is the same).
- Lemma 4.4 (1): inside I ∈ I_j the exits of step j+r (0 ≤ r < M) have total length 2^{r}·2·4^{−j−r−1} = 2^{−r−1}|I|, the finals
  2^M·4^{−N} = 2^{−M}|I|. Hence ⟨p⟩_I = Σ_{r<M}2^{−r−1}c2^{j+r} + 2^{−M}c2^N = c2^j(1+M/2) and
  c2^j⟨p^{−1}⟩_I = Σ_{r<M}2^{−2r−1} + 4^{−M} = (2/3)(1−4^{−M}) + 4^{−M} = (2+4^{−M})/3.
  (2): each half of K ∈ I is an exit of K plus an element of I_{k+1}; by (1) the two halves have equal p-mass; the η_K with
  K ⊂ I are exactly the non-constant terms of b on I (by (a)), so ∫_I pu = 0.
  (3): for K′ ⊊ K in I, η_K is constant on K′ so ∫pη_Kη_{K′} = ±∫_{K′}pη_{K′} = 0; hence ∫_I pu² = Σ_{K⊂I}2^{−k(K)}p(K) =
  c4^{−j}Σ_{i<M}2^{−i}(1+(M−i)/2); with Σ_{i<M}2^{−i} = 2−2^{1−M} and Σ_{i<M}(M−i)2^{−i} = 2(M−1)+2^{1−M} this is
  c4^{−j}(1+M−2^{−M}). (4): same orthogonality without p: ∫_I u² = Σ_{i<M}2^{i}2^{−j−i}4^{−j−i} = 2^{−j}4^{−j}(4/3)(1−4^{−M}).
  (5): for x ∈ I let K_0(x) ⊋ … ⊋ K_τ(x) be the active intervals inside I containing x (τ ≤ M−1), ε_i = η_{K_i}(x); then
  u = Σ_{i≤τ}2^{−(j+i)/2}ε_i. The event {τ = t, ε = e} is the exit in the half e_t of the step-(j+t) interval selected by
  e_0…e_{t−1} (plus the final interval of that half when t = M−1); its p-mass depends only on t. So under p dx/p(I), given τ = t,
  the ε_i are i.i.d. symmetric signs, and E(Σa_iε_i)⁴ = 3(Σa_i²)² − 2Σa_i⁴ ≤ 3(Σa_i²)² with Σ_{i≥0}2^{−(j+i)} = 2·2^{−j}: total
  ∫_I pu⁴ ≤ 12·4^{−j}p(I). The case M = 0 is trivial.
  Comparison: identical to the paper's proofs (lines 429–445), constants included. Brute force (code, N ≤ 7): closed forms to
  1.8·10⁻¹⁵, and the ratio ⟨pu⁴⟩_I/(12·4^{−j}⟨p⟩_I) ≤ 0.60.
- Wording (optional O2): line 413, "and u = 0 on final intervals" should read "and u = 0 on I if I is final" (u, defined
  relative to I, does not vanish on the final intervals inside a non-final I; only the case I ∈ I_N is meant).

### Item 15 — Lemma 4.5 (halves case and comparison with τ_N). **VALID.**
Own derivation of (4.2)/(4.3): tr(W(x)V(y)) = tr(D(p_x)E(δ)D(p_y)^{−1}E(δ)ᵀ) = Σ_{i,k}D(p_x)_{ii}E(δ)²_{ik}D(p_y)^{−1}_{kk}
= p_y/p_x + 1 + p_x/p_y + p_yδ² + p_xδ² + p_xp_yδ⁴/4. Averaging over J×J with ⟨pu⟩_J = 0: the δ² terms give
2(⟨pu²⟩+⟨p⟩⟨u²⟩); the δ⁴ term gives ¼(2⟨p⟩⟨pu⁴⟩ + 6⟨pu²⟩²) (odd cross terms contain ⟨pu⟩ = 0). This is (4.3).
Halves: J = I_ω = (exit, p = c2^j, u = 0) ∪ (K = I_{ω+} ∈ I_{j+1}, u = u_K) with β = B_K = B_I + ω2^{−j/2}; p(exit) = c2^j4^{−j−1},
p(K) = 4^{−j−1}c2^{j}(1+M), so ⟨p⟩_J = ½c2^j(2+M); ⟨p^{−1}⟩_J = ½(1/(c2^j) + (2+4^{1−M})/(3c2^{j+1})) ≤ 3/(4c2^j);
⟨pu²⟩_J = ½c(M − 2^{1−M}) ≤ cM/2; ⟨u²⟩_J = (1/3)2^{−j}(1−4^{1−M}) ≤ 2^{−j}/3; ⟨pu⁴⟩_J ≤ ½·12·4^{−j−1}c2^j(1+M) =
(3/2)c2^{−j}(1+M). Inserting: tr ≤ 1 + ¾(2+M) + c(2+4M)/3 + (3/8)c²((2+M)(1+M)+M²) ≤ 1 + ¾(N+2) + (2+4N)/(3√N) + 3(N+2)²/(4N),
using (2+M)(1+M)+M² ≤ 2(N+2)². Comparison with τ_N: (2+4N) ≤ (14+10N); ¾(N+2) − (N+2)(2+4^{−N})/3 ≤ (N+2)/12 ≤ (9/4)(N+2)²/N.
Active case: the four bounds and the monotonicity (3+M)(2+4^{−M−1}) − (2+M)(2+4^{−M}) = 2 − ¼(5+3M)4^{−M} > 0 re-derived.
Numerical form: 1 + 4/3 + 1/12 + 3.3 + 18 = 23.717 ≤ 23.72; for N ≥ 400, (10/3)√N ≤ N/6 and 24 ≤ 3N/50, total 3.8933N < 3.9N.
Comparison: all lines of the paper (lines 466–488) agree. Code: ratios trace/bound ≤ 0.797 (active) and ≤ 0.772 (halves).

### Item 16 — Theorem 4.6 (3) asymptotics and (4) for all Q ≥ 1. **VALID** (optional O1: the constant can be doubled).
Own derivation: (1+m/2)(1+m−2^{−m}) = 1 + 3m/2 + m²/2 − (1+m/2)2^{−m}; Σ_{m≤N}(1+3m/2+m²/2) = N + 3N(N+1)/4 +
N(N+1)(2N+1)/12 = N³/6 + N² + 11N/6; θ_N = Σ_{m≤N}(1+m/2)2^{−m} ∈ (0, 2) since Σ_{m≥1}2^{−m} = 1, Σ m2^{−m} = 2. Then
Λ_N = 2Σ_N/(√N(N+2)) = (1/3)N^{3/2}(1 + 4/N + O(N⁻²)). For Q < 1564, N_d(Q) ≥ ‖E_{I⁰}‖_{L²} = 1 (W = Id, [Id] = 1 ≤ Q) and
1564^{−3/2} = 1.617·10⁻⁵ > 1.6·10⁻⁵; for Q ≥ 1564, 0.0215 > 1.6·10⁻⁵. Upper bound for all Q ≥ 1 from Remark 3.7 + Cor. 3.6.
Observation (optional O1): (N+1)(2N+7) ≥ 2N(N+2), so Σ_N ≥ N(N+1)(2N+7)/12 ≥ N²(N+2)/6 and **Λ_N ≥ N^{3/2}/3** for all N
(the code's min Λ_N/(N^{3/2}/6) = 2.0027 agrees). The paper's N²(N+2)/12 loses a factor 2; with N^{3/2}/3 the constant of
Theorem 1 becomes 0.043 (= 2·0.021559, rounded down), and the constants in Cor. 4.9 / Remark 6.5 improve accordingly. Not
required; the stated constants are correct.

### Item 17 — Remark 4.8 (the classical characteristic). **VALID.**
Own derivation. (I⁰)_{−+} = [¼,½) ∈ I_1; taking at each further step the continuing quarter of the right half (the rightmost
quarter) ends at step N with the final interval [½−4^{−N}, ½), where p = c2^N. The exit of I⁰ in its right half is
(I⁰)_{+−} = [½,¾), where p = c. For the (non-dyadic) J = [½−4^{−N}, ½+4^{−N}): ⟨p⟩_J = ½c(2^N+1), ⟨p^{−1}⟩_J = ½c^{−1}(2^{−N}+1),
product ¼(2^N+1)(2^{−N}+1) ≥ 2^{N−2}. Matrix lower bound for an arbitrary interval J and vector e: pointwise
|⟨e,y⟩|² = |⟨V^{1/2}e, W^{1/2}y⟩|² ≤ v_e⟨Wy,y⟩; averaging with y = W_J^{−1}e gives ⟨v_e^{−1}⟩_J ≤ 1/⟨W_J^{−1}e,e⟩; and with
z = W_J^{−1/2}e, ‖W_J^{1/2}V_J^{1/2}‖² ≥ ⟨W_J^{1/2}V_JW_J^{1/2}z,z⟩/|z|² = ⟨V_Je,e⟩/⟨W_J^{−1}e,e⟩ ≥ ⟨v_e⟩_J⟨v_e^{−1}⟩_J.
With e = e₁, v_{e₁} = V₁₁ = p, so [W_N]_{A₂} ≥ 2^{N−2}. Nothing dyadic is used, as the paper says.
Comparison: lines 538–539 agree (including "rightmost final interval in (I⁰)_{−+}"). The stored code output gives
⟨p⟩_J⟨p^{−1}⟩_J = 1.5625, 2.53, 4.52, 8.51, 16.50, 32.50 for N = 2,…,7, i.e. ¼(2^N+1)(2^{−N}+1).

### Item 18 — Corollary 4.9 (cross term of order Q³). **VALID.**
Own derivation. F_{I⁰}e₁ = Σ_{I∈I}1_I V_Ie₁ = L_I(Ve₁). With R = I⁰ no interval of I strictly contains R, so the pairing with
g = We₃ is exactly Σ_I|I|var_I = c²Σ_N = Λ_N·½c(N+2) = Λ_N p(I⁰); ‖g‖²_V = p(I⁰) = v_{e₁}(I⁰) = ‖1_{I⁰}e₁‖²_V. Hence
‖F_{I⁰}e₁‖_W ≥ Λ_N‖1_{I⁰}e₁‖_V, so 𝔗 ≥ Λ_N. Lemma 3.5 with η = ½ and Q = [W_N]: ‖F_{I⁰}e₁‖² ≤ 8[W_N]²v_{e₁}(I⁰) + 2X, so
2X ≥ (Λ_N² − 8[W_N]²)v_{e₁}(I⁰). For N ≥ 400: Λ_N² ≥ N³/36 and 8·3.9²N² = 121.68N² < 122N², so X ≥ (N³/72 − 61N²)v.
For Q ≥ 3.5·10⁴ and N = ⌊Q/3.9⌋: N ≥ 8974 ≥ 8784 (the threshold for N³/72 − 61N² ≥ N³/144), N ≥ (1 − 3.9/35000)Q/3.9 ≥ 0.9975Q/3.9,
and (1/144)(0.9975/3.9)³ = 1.162·10⁻⁴ ≥ 10⁻⁴. The averages of W_N ⊕ I_{d−3} are block diagonal and e₁ lies in the first block,
so the cross term and [W] are those of W_N. Upper bound 𝒳_d(Q) ≤ ½(N_d(Q)+Q^{1/2})² = O_d(Q³) by Cor. 3.6 and Remark 3.7.
Comparison: lines 545–554 agree.

### Item 19 — Remarks 4.10 and 6.5. **VALID.**
Remark 4.10. For V = W^{−1}, ‖V^{1/2}L_SW^{1/2}‖_{L²} = ‖(W^{1/2}L_SV^{1/2})*‖ = ‖L_S‖_{L²(W)}, the joint characteristic is [W],
and [NPTV, Remark 4.4] gives [W]_{A∞}, [V]_{A∞} ≤ 4[W] and states "the same holds for the dyadic versions". The product form
[NPTV, Lemma 5.6] then gives O_d(Q^{1/2}·(4Q)^{1/2}(4Q)^{1/2}) = O_d(Q^{3/2}), the sum form [NPTV, Lemma 5.7] O_d(Q). Since the
scalar majorant L̃ dominates V^{1/2}L_SW^{1/2} pointwise, ‖L̃‖ ≥ ‖L_S‖_W ≥ cQ^{3/2} on the weights of Theorem 1; so the sum form
cannot hold for general ½-sparse families (it would give N_d(Q) ≤ C_dQ) and the product form is sharp up to a d-dependent
constant. Matches lines 555–557.
Remark 6.5. The proof of Theorem 6.1 gives 𝔗 ≤ κQ with κ = 2η^{−1/2}(1+2γ(η^{−1}−1))^{1/2} = (8(1+2γ))^{1/2} for η = ½; with
𝔗 ≥ Λ_N (Cor. 4.9) and Q = [W_N], (1.1) forces Λ_N² ≤ 8(1+2γ)[W_N]², i.e. γ ≥ Λ_N²/(16[W_N]²) − ½. For N ≥ 400:
Λ_N²/(16[W_N]²) ≥ N³/(36·16·3.9²N²) = N/8760.96 ≥ N/8761, and N ≥ [W_N]/3.9 with 3.9·8761 = 34167.9 ≤ 34168. Matches line 722.

### Item 20 — Lemma 5.2: [W] ≤ 160N for all biases. **VALID.**
Own derivation. W(x) = [[1/p+qb², −qb], [−qb, q]], V(y) = [[p, pb], [pb, 1/q+pb²]] give
tr(W(x)V(y)) = p_y/p_x + q_x/q_y + q_xp_y(b_x−b_y)² ≥ 0. On I ∈ I_j write b = B_I + u; ∫_I pu = 0 (each active K has halves of
equal p-mass ½p(K)). Averaging over I×I, the B_I² and B_I⟨qu⟩ terms cancel and tr(W_IV_I) = p_I⟨p^{−1}⟩_I + q_I⟨q^{−1}⟩_I +
p_I⟨qu²⟩_I + q_I⟨pu²⟩_I. Growth factors (s ≥ ¾, a ≤ ¼): 2s ≥ 3/2, 2s(1±a) ≥ 9/8, 2s(1±a)^{1/2} ≥ κ = 3√3/4 = 1.29904. Exit
densities: p = 2p_K/N ≥ 2p_I/N, q = 2(1±a)q_K/N ≥ 3q_I/(2N); on finals p = p_K ≥ p_I, q = q_K ≥ q_I. Hence p_I⟨p^{−1}⟩_I ≤ N/2,
q_I⟨q^{−1}⟩_I ≤ 2N/3. Along the chain of active K_i ∋ x inside I, d_{K_i} ≥ κ^i d_I, so |u| ≤ (κ/(κ−1))√N/d_I with
κ/(κ−1) = 4.34405 ≤ 4.35; then p_I⟨qu²⟩ + q_I⟨pu²⟩ ≤ 2·4.35²N = 37.845N < 37.9N and tr < (0.5+0.667+37.9)N = 39.07N < 39.1N.
Halves: nonnegative integrand and |J| = |I|/2 give tr(W_JV_J) ≤ 4tr(W_IV_I) < 156.4N < 157N. Inside terminal intervals W is
constant. Fact (c) (same tree) and ‖A^{1/2}B^{1/2}‖² = λ_max(A^{1/2}BA^{1/2}) ≤ tr(AB) give [W] ≤ 160N.
Comparison: lines 589–609 agree; DP26 Lemma 11 is "N/8 ≤ [W] ≤ C₀N, uniformly over all the allowable biases", with the same
growth factors, exit densities and geometric series, so the attribution "upper bound of [DP, Lemma 11] with an explicit constant;
we follow their proof" is accurate. Independent numerics (§5): max [W]/N = 2.58; every intermediate bound holds with margin.

### Item 21 — Theorem 5.3 (conditional). **VALID, conditional on Hypothesis (DP) = [DP26, Lemma 10] and nothing else.**
Own derivation. Step 1: ‖f‖²_W = ∫⟨e₁,Ve₁⟩ = ∫p = 1 and ⟨Wz,z⟩ = z₁²/p + q(z₂−bz₁)², so ‖L_If‖²_W ≥ ∫_F q(L(pb) − bLp)².
Step 2: on a final interval with address ω, the active intervals containing x are K_0 ⊋ … ⊋ K_{N−1}; ⟨pb⟩_{K_k} = B_{K_k}p_{K_k};
b(x) − B_{K_k} = Σ_{i≥k}(√N/d_{K_i})ω_{i+1}; exchanging sums and p_{K_k} = (2s)^{k−i}p_{K_i} gives
L(pb) − bLp = −√N Σ_i γ_iX_{K_i}ω_{i+1}, γ_i = Σ_{m=0}^{i}(2s)^{−m} ∈ [1, 1/(1−2/3)] = [1,3].
Step 3: the q-mass of the final interval is Π_k (s/2)(1+ω_{k+1}a_k) = s^N2^{−N}Θ_N(ω) and X_{K_i} = X_i(ω), so the integral over F
is exactly s^N N E_P[Θ_NY²] (verified numerically to 10 digits, §5). (Θ_k) is a positive mean-one P-martingale; P_a = Θ_NP;
P_a(ω_{k+1} = ±1 | F_k) = ½(1±a_k).
Step 4: E_{P_a}[ω_{k+1} − a_k | F_k] = 0 and Var = 1 − a_k², so E_{P_a}Y₂² = ΣE_{P_a}[γ_k²X_k²(1−a_k²)] ≤ 9ΣE_P[Θ_kX_k²] = 9N.
Z_{k+1}Θ_{k+1}^{−1/2} = (Z_k+a_k)Θ_k^{−1/2} telescopes to Z_NΘ_N^{−1/2} = Σa_kX_k ≥ 0, so Y₁ ≥ Z_NΘ_N^{−1/2} ≥ 0 and
E_{P_a}Y₁² ≥ E_P[Θ_N Z_N²Θ_N^{−1}] = E_PZ_N² ≥ c_*N log N. The triangle inequality gives ½(c_*N log N)^{1/2} exactly when
(c_* log N)^{1/2} ≥ 6, i.e. c_* log N ≥ 36 (the stated hypothesis).
Step 5: s^N = (1−1/N)^N ≥ (3/4)^4 = 81/256 = 0.3164 > 4/14 = 0.2857 (increasing in N), so ‖L_I‖² ≥ (c_*/14)N² log N.
Last claim: N_0 = max{4, N_*, e^{36/c_*}}, Q ≥ max{320², 160(N_0+1)}, N = ⌊Q/160⌋ ≥ N_0, [W] ≤ 160N ≤ Q, N ≥ Q/160 − 1 ≥ Q/320
(Q ≥ 320), N(log N)^{1/2} increasing, log(Q/320) ≥ ½log Q iff Q ≥ 320²; c = (c_*/28)^{1/2}/320.
External inputs: only Hypothesis (DP). Lemma 5.2 and Theorem 4.6(1) are proved in the paper; DP26 Lemma 11 is credited, not used.
Comparison: lines 611–662 agree in every step and constant.

### Item 22 — Definition 5.1 and Hypothesis (DP). **VALID.**
DP26 Lemma 10 ("Binary second moment"), verbatim: "Let ω_j be independent fair signs under P. For every sufficiently large N
there are predictable choices 0 ≤ a_j ≤ 1/4, where a_j depends only on the first j signs, such that Z_0 = 0,
Z_{j+1} = (Z_j + a_j)√(1+ω_{j+1}a_j), E_P Z_N² ≥ cN log N." Hypothesis (DP) (lines 564–570) is this statement with the constants
named (c_* absolute, N_* the threshold) and the biases indexed 0 ≤ k < N as functions of (ω_1,…,ω_k): a faithful formalization.
Definition 5.1 vs DP26 §3.1 ("A finite weight on two continuing branches"): N ≥ 4, s = 1 − 1/N, the same tree, the same table of
mass fractions ((1−s)/2, s/2 for p; (1−s)(1+ωa_j)/2, s(1+ωa_j)/2 for q), the same b, W and f = W^{−1}e₁ = (p,pb)ᵀ; DP26's
(eq:path) p_j = (2s)^j, q_j = p_jΛ_j, X_j = Λ_j^{−1/2} is (5.1) with Θ = Λ. Own checks: dividing continuing masses by |I|/4 gives
(5.1); det W = (1/p+qb²)q − q²b² = q/p; W^{−1} = (p/q)[[q, qb],[qb, 1/p+qb²]] = V; the address map is a bijection I_j → {±1}^j, so
"a_I = a_j(ω(I))" is exactly a predictable bias. Code: (5.1) holds to 6·10⁻¹⁶ for random predictable biases.

### Item 23 — Literature claims (BYY, CU, TV, sparse integral operators). **VALID** (optional wording O4, O6, O8, O9).
- BYY: Theorem 1.1 is the lower bound ct^{1+1/(p(p−1))} for non-degenerate convolution CZOs on L^p(W), m×m weights with
  classical A_p characteristic ≤ t, m ≥ 3 (m ≥ 2 if the odd part is non-degenerate); for p = 2 the exponent is 3/2. Their §2.3
  weights are W = (L*L)^{p/2}, L = De^{−ΦJ_q} (Prop. 2.8): for p = 2 this is EᵀD²E with E unipotent, so "of the form EᵀDE" (line
  99) is right for p = 2 (O4). The quadratic test vector is in the proof of Prop. 2.9, and DP26 §4 credits it there (line 161).
  §§2.2–2.3 are "Cantor-type functions and scalar weights" and "special matrix weights from nilpotent shift matrices" (line 1022).
- CU: §2 defines sparse operators as the operators L_S; the §4 quotation (line 161) is verbatim, preceded in CU by the remark
  that the convex-body exponent is optimal for p = 2 by DPTV. (CU §4 also discusses vector-valued sparse operators; the paper's
  next clause covers that reading — optional O6.)
- TV: read in full. Theorem 2.4 gives cQ^{3/2} for 2×2 weights with dyadic characteristic ≤ Q, for the operator
  f ↦ Σ_I⟨W^{−1}⟩_I⟨Wf⟩_I1_{E_I} with E_I ⊂ I, |E_I| = ½|I|; it depends on the weight and is not L_S. Exactly as stated in
  lines 96 and 161; TV §4 is the self-similar chain construction used in §9.6. Bibliographic data correct. `STATUS.md` still says
  TV "Not rechecked"; it is now checked (for the coordinator; I did not edit `STATUS.md`). Optional O8: mention "2×2" and
  "dyadic characteristic" in line 96.
- Sparse integral operators (line 161): an unproved remark; the argument is sound (if all sparse integral operators with
  ‖K_I‖ ≤ |I|^{−1} had norms O(Q^α), α < 3/2, the NPTV domination would give the same for the Hilbert transform, contradicting
  DPTV). Its setting is ℝ, the classical characteristic and finitely many shifted dyadic grids (optional O9: say so).

## 4. The verified core as written (duty 2)

### Theorem 1 = Theorem 4.6, line by line (lines 492–533). **Correct.**
- Variance identity and positivity: Lemma 4.1 and Proposition 4.2 (item 13): every term of the pairing is a weighted variance
  ⟨p⟩⟨pb²⟩ − ⟨pb⟩² ≥ 0, and terms with I ⊋ R are nonnegative too.
- (1) Sparseness: E_I = I_{−−} ∪ I_{+−}, |E_I| = |I|/2; for I′ ⊊ I in I, I′ ⊂ I_{−+} ∪ I_{++} by fact (a), so E_{I′} ∩ E_I = ∅;
  disjoint intervals have disjoint E's. #I = Σ_{j<N}2^j = 2^N − 1; children I_{−+}, I_{++} for j < N−1. Correct.
- (2) [W_N] ≤ τ_N over **all** dyadic intervals: Lemma 4.5 treats active intervals, halves of active intervals and subintervals
  of terminal intervals (where W_N is constant, product Id), and fact (c) shows these are all dyadic J (item 14). Correct.
- (3) For I ∈ I_j, M = N−j: ⟨p⟩⟨pb²⟩ − ⟨pb⟩² = ⟨p⟩⟨pu²⟩ = c²2^j(1+M/2)(1+M−2^{−M}); ×4^{−j}, ×2^j intervals, Σ over M = 1..N gives
  c²Σ_N; p(I⁰) = ½c(N+2); Λ_N = 2cΣ_N/(N+2). Σ_N ≥ N(N+1)(2N+7)/12 ≥ N²(N+2)/12 gives Λ_N ≥ N^{3/2}/6 (true; O1: also ≥ N^{3/2}/3).
- (4) Q ≥ 1564, N = ⌊Q/3.9⌋ ≥ 401 ≥ 400, so [W_N] ≤ 3.9N ≤ Q; N > Q/3.9 − 1 ≥ 0.9975064·Q/3.9; (1/6)(0.9975/3.9)^{3/2} = 0.021559 ≥
  0.0215. Embedding: W_N ⊕ I_{d−3} has block-diagonal averages, so [W] = max([W_N], 1) = [W_N] and ‖L_I‖_W ≥ ‖L_I‖_{W_N}.
  For 1 ≤ Q < 1564: N_d(Q) ≥ 1 ≥ Q^{3/2}/1564^{3/2}, 1564^{−3/2} = 1.617·10⁻⁵ > 1.6·10⁻⁵. Correct.
- "Consequently cQ^{3/2} ≤ N_d(Q) ≤ C_dQ^{3/2}" (Theorem I): the upper bound in the dyadic setting is Remark 3.7 + Cor. 3.6 (the
  BW/IKP bounds are for the classical characteristic and are not what is needed here; the paper says so in line 93). Correct.
- The weight is real, constant on the terminal intervals (a finite dyadic partition), and S = I is ½-sparse. Correct.

### Theorem 2 = Theorem 5.3. **Correct as a conditional result**, conditional on exactly [DP26, Lemma 10] (= Hypothesis (DP));
the conditionality is stated in the abstract, in the header of Theorem II, in §1.3, §1.4, the title of §5, line 562, the theorem
header (line 611), the Organization paragraph and §10. See items 20–22.

### Other proofs (read and checked)
- §2: Lemma 2.1 (‖A^{1/2}B^{1/2}‖² = ‖A^{1/2}BA^{1/2}‖; V_I ≥ W_I^{−1} via the pointwise Cauchy–Schwarz inequality and (2.2) with
  y = W_I^{−1}e); Lemma 2.2; Lemma 2.3 (Jensen ⟨u^{1/2}⟩^{−2} ≤ ⟨u^{−1}⟩, then Doob's inequality with constant 4); (2.4). Correct.
- §3: Proposition 3.1 (B*WB = G_W; W^{1/2}L_SW^{−1/2} = XY*; ‖XY*‖² = ρ(X*XY*Y); invariance under A*WA); Remark 3.2;
  Theorem 3.3 (r = 0 specialization of BCTW, see §7); Theorem 3.4 (λ_J = Σ_{I⊋J}|J|/|I| ≤ 1, 𝔗₁ ≤ 𝔗 + Q^{1/2}, the arithmetic
  (C^{1/2}+½)(𝔗+𝔗*+2Q^{1/2}) + 𝔗 + 𝔗*, and 𝔗 ≤ ‖L_S‖ + Q^{1/2}); Lemma 3.5; Cor. 3.6 (the equivalence needs α ≥ 1, as stated);
  Remark 3.7. Correct.
- §6: Theorem 6.1 (‖F_Je‖² ≤ Q(1+2γ(η^{−1}−1))Σv_e(I) ≤ κ²Q²v_e(J)); C(2) = 72e, √C(2) = 13.98984 < 13.99,
  30.98·4 + 28.98 = 152.9 < 155, √24 = 4.89898, 30.98·4.899 + 28.98 = 180.75 < 181; Cor. 6.2 (commuting: Re(V_IP) =
  V_I^{1/2}PV_I^{1/2} ≤ QV_I); Cor. 6.3; Cor. 6.4 (K₁(½,1) = 54.60 < 54.7). Correct.
- §7: Lemma 7.1 ((1−δ²)²α̃β̃^# = Q(1−q²)(1−q²x²); (1−q²x)² − (1−q²)(1−q²x²) = q²(1−x)²; (1−q²x²) − (1−q²x)² = q²x(2−x−q²x);
  ratio ≥ (1−q²)r²E > E; 1.313 ≤ 2s_n − 1/r ≤ 1.5); the martingale identities (coefficient (α̃+δ²β̃)/(1+δ²) = α; ½(r + 1/Q) = 1);
  leaf balance (2s_n − 1/r)Id; Definition 7.2 averages (λw^{−1} = v) and its identification with the proof of DPTV Lemma 3.4
  (after rescaling, Δ = (Id − (w^{1/2}vw^{1/2})^{−1})^{1/2} = μId); Proposition 7.3 (the four cases cover D). Correct.
- §8: Lemma 8.1; Lemma 8.2 (kernel of R^{−+} is 2|I|^{−1}1_{I+}(x)1_{I−}(y) ≤ 2× that of L_A; 110 = 2·55 > 2·54.7; E_{I±} = I_{±−}
  gives ½-sparseness of A_±); Lemma 8.3 (disjoint I: ‖Π‖² ≤ [W]); Lemmas 8.4–8.5 (a_{σ(J)} = Ua_J, b_{σ(J)} = −Ub_J by induction
  with U = a₀a₀* − b₀b₀*; C_σ^{−1}R^{−+}_AC_σ = R^{+−}_{σ(A)}; unitary equivalences L²(W) ≅ L²(W∘σ) ≅ L²(UWU) commuting with R);
  Theorem 8.7 (a)–(d); Cor. 8.8 (½c₀Q^{3/2} ≥ 362Q ≥ 181Q + Q^{1/2} for Q ≥ (724/c₀)²); Remark 8.9; Hypothesis (H) is DPTV
  Lemma 5.1 as described (f = 1_{I⁰}W^{−1}a_{I⁰}, constants uniform for small δ₀, truncation at the end of DPTV §4.5.2). Correct.

## 5. Independent numerics for §5 (`code_audit2/dp2_audit.py`, output `code_audit2/out_dp2_audit_N8.txt`)
Own implementation (not derived from `code/`) of the weight of Definition 5.1 on the 4^N cells, N = 4,…,8, for five bias
rules: a ≡ 0, a ≡ ¼, random predictable biases, a = ¼ iff Σω > 0, a = ¼ iff the last sign is −1. Single-threaded, 0.7 s total.
- [W] over all 2·4^N − 1 dyadic intervals: max [W]/N = 2.58 (≤ 160); max tr(W_IV_I)/N on active intervals 3.94 (< 39.1), on
  halves 1.80 (< 157); max p_I⟨p^{−1}⟩_I/N = 0.373 (≤ ½), q_I⟨q^{−1}⟩_I/N = 0.411 (≤ ⅔), |u|d_I/√N = 2.90 (≤ 4.35); (5.1) to 6·10⁻¹⁶.
- ‖f‖²_W = 1 exactly; Step 2 identity on every final interval to 8.5·10⁻¹⁴ with 1 ≤ γ_i ≤ 3; Step 3 identity
  ∫_F q(L(pb) − bLp)² = s^N N E_P[Θ_NY²] to 10 digits; ‖L_If‖² ≥ that bound in all 25 runs.
- Exact ‖L_I‖_W from the Gram formula: ‖L_I‖_W/[W] ∈ [0.82, 1.27] for N ≤ 8. (Theorem 5.3 needs c_* log N ≥ 36, far beyond
  brute force; no growth is expected to be visible at N ≤ 8, consistent with §9 and Problem 10.1.)

## 6. Wording vs status (duty 3)
- Dyadic characteristic: stated in the abstract ("dyadic matrix A₂ characteristic"), §1.1 (with the NPTV §5.2 quotation
  "we deal only with dyadic operators, and all our A₂ and A∞ conditions are the dyadic ones", verified), line 114, Theorem 4.6
  and Remark 4.8. This is the source's setting. Correct.
- Open: classical characteristic (abstract, line 114, Remark 4.8, Problem 10.2) and d = 2 (abstract, line 122, Problem 10.1).
  Correct.
- Theorem 2 conditional on DP26 Lemma 10 everywhere (§4 above); Theorem 4(c)/Cor. 8.8 conditional on DPTV Lemma 5.1, stated
  in the abstract ("assuming their lower bound for a dyadic paraproduct"), Theorem IV, line 899 and Cor. 8.8's header. Correct.
- Credits (§1.4): weight, test functions, trace formula and [W_N] ≤ C₀N credited to DP26 §4, test vector to BYY via DP26;
  the paper's contribution stated as the variance observation and explicit constants; Theorem 2's proof credited to DP26
  Theorem 1's proof; "new as far as we can tell" for Theorems 1–4 (Theorem 2 "as a statement"). Correct.
- **Wording error (R1):** line 114 says "while [W_N] ≤ 3.9N" without the condition N ≥ 400. This is false for small N:
  [W_2] = 10.094 > 7.8 (`code/out_dp3_checks.txt` line 21; Remark 4.7 itself says [W_N]/N = 5.05 at N = 2). Lemma 4.5 and
  Theorem 4.6(2) state it correctly ("for N ≥ 400").

## 7. Citations and quotations (duty 4) — all locators checked against the sources
| Locator in the paper | Source content | OK |
|---|---|---|
| NPTV Thm 1.1, Rem. 4.4, §6 item (i) quote (lines 79–82), §6 item (ii), §2.1, §5, §5.2 (quote line 89), Lemmas 4.1, 4.3, 5.6, 5.7 | as described; quotes verbatim | yes (Lemma 2.3: O7) |
| DPTV Thm 1.1; Lemmas 3.1, 3.2, 3.4, 5.1; §4, §§4.3–4.5, §4.5.1, §4.5.2 (and its end); (4.5)–(4.10); §5 | (4.5) = s_I, (4.6) = stretching x₋ = x/Q, y₋ = (2−1/(sr))y, (4.7) halves, (4.8) tilde formulas, (4.9) frames, (4.10) stretch; Lemma 3.4 proof W = (I±Δ) after rescaling | yes |
| DP26 Thms 1, 2; Lemmas 10, 11; §3, §3.1, §4 | Lemma 10 = binary second moment; Lemma 11 = N/8 ≤ [W] ≤ C₀N; §3.1 = 2×2 weight; §4 = 3×3 weight | yes |
| BCTW Thm 4.1, Lemma 3.6, Def. 2.6, Thm 5.5 + remark (C(d) = e·d³(d+1)²), §3.1, Example 1.2, §2.1.1 remark after Example 2.2 (quote), §4.3 | as described; quote verbatim | yes (§4.3: O5) |
| BW Theorem 1.4 | sparse operators ≲ [W]^{3/2} | yes |
| IKP Proposition 4.7 | sparse operators ≲ [W]^{3/2} (one earlier proposition of §4 in the arXiv source is inside a comment block, so the sparse bound is numbered 4.7) | yes |
| BYY Thm 1.1, §2.3, §§2.2–2.3, proof of Prop. 2.9 | see item 23 | yes (O4) |
| CU §2, §4 (quote) | see item 23 | yes (O6) |
| TV Thm 2.4, §4 | see item 23 | yes (O8) |

## 8. Verdict
**PASS WITH MINOR REVISIONS.** All items 13–23 are VALID (Theorem 5.3 as a result conditional on DP26 Lemma 10 only); Theorems
4.6, 5.3, 6.1, 8.7 and all other proofs are correct as written; the code reproduces byte-identically; the build is clean and the
committed PDF is current; metadata, author line and acknowledgment are exact.

Required:
- **R1** (line 114): replace "while $[W_N]\le3.9N$." by "while $[W_N]\le3.9N$ for $N\ge400$ (Lemma~\ref{l:char3})." —
  the unconditional statement is false for N = 2 ([W_2] = 10.09 > 7.8).

Optional:
- **O1** (lines 501, 517, 523; Cor. 4.9, Remark 6.5): (N+1)(2N+7) ≥ 2N(N+2) gives Λ_N ≥ N^{3/2}/3, which doubles the constant
  0.0215 to 0.043 and improves the constants of Cor. 4.9 and Remark 6.5.
- **O2** (line 413): "and $u=0$ on final intervals" → "and $u=0$ on $I$ if $I$ is final".
- **O3** (line 410): in the proof of fact (b), add the exit cases k < j (impossible by (a)) and k = j (then I′ = I).
- **O4** (line 99): "Their weights are of the form $E^{\mathsf T}DE$" → "For $p=2$ their weights are of the form
  $E^{\mathsf T}DE$" (for general p they are (EᵀD²E)^{p/2}).
- **O5** (line 163): cite "[BCTW, Theorem 4.5 and §4.3]": the bound of the second testing constant by the first one and the
  A₂ condition is stated just before BCTW Theorem 4.5 (§4.2); §4.3 draws the conclusion.
- **O6** (line 161): optionally note that CU §4 also discusses vector-valued (convex-body) sparse operators.
- **O7** (line 204): the label "[NPTV, Lemma 4.1]" of Lemma 2.3 → "cf. [NPTV, Lemma 4.1]" (that lemma is the maximal bound
  ∫_Q M_Qw ≤ 4[w]∫_Qw; the sparse sum of Lemma 2.3 follows from it in one line, as the paper's proof shows).
- **O8** (line 96): add "for $2\times2$ weights with dyadic characteristic at most $Q$" to the TV bullet.
- **O9** (line 161): state the setting of the sparse-integral-operator remark (ℝ, classical characteristic, finitely many
  shifted dyadic grids).

For the coordinator (not paper changes): `STATUS.md` item 23 / References can record that TV Theorem 2.4 and §4 were checked
against the full text and agree with the paper.

## Re-review (round 1)

Completed 2026-12-07 13:49 UTC. Inputs: `REVISIONS.md` (round 1); `main.tex` md5 aba2aa4bd3b6ea1a66c7fa940ac659ae, diffed
against the pre-revision source (md5 d47e5293b6ecb0d39dbbbb6a4c031cc4); `main.pdf` md5 e95bae7ceb16eabff4740b2a3ef47de8.
`diff` shows exactly 23 changed lines (54, 96, 99, 109, 114, 124, 156, 161, 163, 204, 290, 410, 412, 501–502, 517, 519, 523, 529,
549, 553, 722, 935, 943), and the line count is unchanged (1065). Each changed line was read in context; nothing else changed.
Line numbers below refer to the revised `main.tex`.

### RR1. Required change R1 and optional changes O1–O9 of this audit

| Item | Revised text | Check |
|---|---|---|
| R1 (l.114) | "while $[W_N]\le3.9N$ for $N\ge400$ (Lemma~\ref{l:char3})" | applied as requested ✓ |
| O1 (l.517–519) | Σ_N ≥ N(N+1)(2N+7)/12 ≥ N²(N+2)/6 "since (N+1)(2N+7) ≥ 2N(N+2); this is Λ_N ≥ N^{3/2}/3" | 2N²+9N+7 ≥ 2N²+4N, and Λ_N = 2Σ_N/(√N(N+2)) ≥ N^{3/2}/3 ✓ |
| O1, propagation | see the list below | all ✓ |
| O2 (l.412) | "$u=0$ on $I$ if $I$ is final" | ✓ |
| O3 (l.410) | proof of fact (b) with the exit cases k < j and k = j | complete ✓ (see below) |
| O4 (l.99) | "For $p=2$ their weights are of the form $E^{\mathsf T}DE$" | ✓ |
| O5 (l.163) | "[BCTW, §§4.2–4.3], which observes (just before Theorem 4.5 there) that …" (merged with audit 1's R1) | ✓, checked against the BCTW text: §4.2 says that for big Haar shifts with finitely many terms, condition (ii) follows from a testing condition like (i) and the A₂ condition; the estimate of the second testing constant (via Lemma 4.4) comes just before Theorem 4.5 |
| O6 (l.161) | "where sparse operators are the operators $L_\cS$ \cite[\S2]{CU} (the same section of \cite{CU} also discusses vector-valued sparse operators)" | **wrong locator**, see RR5 |
| O7 (l.204) | "cf. [NPTV, Lemma 4.1]" | ✓ |
| O8 (l.96) | "lower bound $cQ^{3/2}$, over $2\times2$ weights with dyadic characteristic at most $Q$, for the operator …" | ✓ (agrees with TV Theorem 2.4) |
| O9 (l.161) | "(on $\R$, for the classical characteristic and sparse families from finitely many shifted dyadic grids)" | ✓ |

How O1 propagates (each constant re-derived):
- Theorem 4.6(3)–(4) (l.501–502), with its proof (l.523, l.529). For Q ≥ 1564 and N = ⌊Q/3.9⌋ ≥ 401, we have N ≥ (1 − 3.9/1564)Q/3.9
  ≥ 0.9975Q/3.9 and [W_N] ≤ 3.9N ≤ Q. Hence ‖L_𝓘‖_{W_N} ≥ N^{3/2}/3 ≥ (1/3)(0.9975/3.9)^{3/2}Q^{3/2} = 0.043117…Q^{3/2} ≥ 0.043Q^{3/2} ✓.
  The case Q < 1564 is unchanged and still valid.
- The constant 0.043 appears in the abstract (l.54), Theorem 1 (l.109) and §9.1 (l.943, which also states Λ_N ≥ N^{3/2}/3) ✓.
- Corollary 4.9 (l.549, l.553). Λ_N² ≥ N³/9 and 8[W_N]² ≤ 8·3.9²N² = 121.68N² < 122N², so 2X ≥ (N³/9 − 122N²)v. That is,
  X ≥ (N³/18 − 61N²)v for N ≥ 400 ✓. For Q ≥ 10⁴, N = ⌊Q/3.9⌋ ≥ 2564 ≥ 2196, so N³/18 − 61N² ≥ N³/36 ≥ (1/36)(0.9975/3.9)³Q³
  = 4.65·10⁻⁴Q³ ≥ 4·10⁻⁴Q³ ✓, with [W_N ⊕ I_{d−3}] = [W_N] ≤ 3.9N ≤ Q.
- Remark 6.5 (l.722). Λ_N²/(16[W_N]²) − ½ ≥ (N³/9)/(16·3.9²N²) − ½ = N/2190.24 − ½ ≥ N/2191 − ½. Since N ≥ [W_N]/3.9 and
  3.9·2191 = 8544.9, this is ≥ [W_N]/8545 − ½ ✓.
- No old constant remains in `main.tex`; a grep for 0.0215, N^{3/2}/6, N²(N+2)/12, N³/72, 1/144, 3.5·10⁴, 8761 and 34168 finds
  nothing. The new bound is asymptotically sharp, since Λ_N = ⅓N^{3/2}(1 + O(1/N)); the code's minimum of Λ_N/(N^{3/2}/3) over
  2 ≤ N ≤ 3000 is 1.0013 ≈ 1 + 4/3000.

Fact (b) (O3). Terminal intervals are the exits of active intervals (steps 0, …, N−1) and the final intervals (step N). Let T be
terminal and meet I ∈ 𝓘_j, where j ≤ N−1. Suppose first that T is an exit of some I′ ∈ 𝓘_k with k ≤ j. If k < j, then by (a) I lies
in a continuing quarter of I′, which is disjoint from the exits of I′, a contradiction. If k = j, then I′ = I because the elements
of 𝓘_j are disjoint, so T is a quarter of I. Otherwise T lies in an element of 𝓘_k with k > j that meets I: an exit of I′ ∈ 𝓘_k with
k > j lies in I′, and a final interval is itself in 𝓘_N with N > j. Then (a) applies. All cases are covered ✓.

### RR2. Changes requested by audit 1
- R1 (l.163): BCTW §§4.2–4.3 ✓ (checked against the BCTW text, as in O5 above).
- R2 (l.124, l.156): "show, assuming the paraproduct lower bound of \cite[Lemma~5.1]{DPTV}, that …" and "First, given the input
  from \cite[Lemma~5.1]{DPTV}, …" ✓. Both are accurate: Theorem 4 (= Theorem 8.7 with Corollary 8.8) is conditional on Hypothesis
  (H), which is DPTV Lemma 5.1, as §1.3 and §8 state.
- O1 (l.290): λ_J → ξ_J in (3.1) and in its use in the proof of the upper bound of Theorem 3.4 ✓. No stale λ_J remains in §3; the
  λ_J at l.783–794 and l.964 is the unrelated quantity of §§7 and 9.
- O2 (l.935, l.156): Remark 8.9 is split, so the second sentence now reads "Under Hypothesis~(H), by Theorem~\ref{t:C}(d), …" ✓.
  Theorem 8.7(d) assumes ‖Π_{𝒮<}‖_W ≥ c₀Q^{3/2}, which is what (H) supplies. The phrase "the growth of $\Pi$ proved in \cite{DPTV}"
  (l.156) is accurate ✓.
- O3 (= my O4) and O4 (= my O7) ✓, see RR1.
- Audit 1's changes introduce no error.

### RR3. Code
- `code/dp3_checks.py` (md5 aa958f0463a80a5b910e3f0a0884ae00) differs from the pre-revision script only in the two checks of
  Theorem 4.6(3)–(4), which are three print statements at script l.287 and l.292–294. The checks now test
  min_{2≤N≤3000} Λ_N/(N^{3/2}/3) ≥ 1 and min over the Q-grid in [1564, 10⁹] of (N^{3/2}/3)/Q^{3/2} ≥ 0.043, with N = ⌊Q/3.9⌋, and
  they print (0.9975/3.9)^{1.5}/3. They test the new constants ✓.
- I reran `python3 dp3_checks.py all` in a fresh /tmp copy, pinned to one core with the thread counts of the numerical libraries
  set to 1; it took 7.6 s. The output is byte-identical to the new `code/out_dp3_checks.txt` (md5 18b1c4ffe902e4b771c8562ba99f0002,
  7511 bytes) ✓. Compared with the previous output, only lines 39–41 differ: 1.0013 (≥ 1), 0.043122 (≥ 0.043) and 0.043117.
- `dptv_checks.py` and its three output files are byte-identical to the versions rerun in the first audit, so those byte-identical
  reruns still apply.

### RR4. Build, PDF, metadata, STATUS
- Three pdflatex passes on a /tmp copy of `main.tex` all exit with status 0. There are no warnings, no undefined references and no
  over- or underfull boxes, and the PDF has 23 pages ✓.
- The rebuilt PDF has the same size as the committed `main.pdf` (548487 bytes) and the same `pdftotext -layout` text. The bytes
  differ only in /CreationDate, /ModDate and /ID ✓, so the committed PDF matches the source.
- PDF metadata: Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty ✓. The author
  line, the metadata lines and the Acknowledgments subsection are unchanged against the pre-revision source (same text, same line
  numbers) ✓.
- `STATUS.md` records TV as checked: References (l.240–244, "**Checked by paper audit 2**, which read the full text: …") and the log
  (l.287, l.293) ✓. Three bookkeeping notes for the coordinator; none of them is a paper change:
  (i) l.34 still lists the pre-revision md5s of `main.tex` and `main.pdf` (d47e5293…, 6114672a…), although `REVISIONS.md` refers
  to `STATUS.md` for the new ones;
  (ii) the §1.2 row (l.84) still says "checked against the sources, except TV (see References)";
  (iii) the BCTW entry of References (l.232) still says "Theorem 4.1 and §4.3", while the paper now cites §§4.2–4.3.

### RR5. Remaining issue
- l.161, which implements my O6, reads "…where sparse operators are the operators $L_\cS$ \cite[\S2]{CU} (the same section of
  \cite{CU} also discusses vector-valued sparse operators); …". The nearest antecedent of "the same section" is [CU, §2]. But CU §2
  ("Scalar weighted norm inequalities") contains only the scalar sparse operator T_S. The vector-valued sparse operators T̃_S, with
  kernels φ_Q, from the convex body domination of NPTV, are in CU §4 ("Matrix weights and matrix weighted norm inequalities"),
  the section the quotation comes from. As written, the locator is wrong, or at best ambiguous between §2 and §4.

### Verdict (round 1)
**Not yet PASS. One required change remains:**
- **RR-R1** (l.161): replace "(the same section of \cite{CU} also discusses vector-valued sparse operators)" by
  "(\cite[\S4]{CU} also discusses vector-valued sparse operators)", or delete the parenthetical, which was optional.

Everything else is applied correctly and verified. After this one-line change the paper may be marked final; a round-2 check
then needs only the diff of l.161, a clean rebuild and the PDF match.

## Round-2 check

Completed 2026-12-07 13:53 UTC. Inputs: `REVISIONS.md` (Round 2), `main.tex` md5 8f263385c5f2b1875d5c1440cdff60f3 and `main.pdf`
md5 2adcfa13416916c9d22d4ef5c0bfd26b; both match the stated values.

- **Diff.** The round-1 source `/tmp/smw_main_round1.tex` has md5 aba2aa4bd3b6ea1a66c7fa940ac659ae, which is the version re-reviewed
  above. Against it, only l.161 differs, and the line count is unchanged (1065). Within l.161 the only change is "(the same section
  of \cite{CU}" → "(\cite[\S4]{CU}". The sentence now reads "…the operators $L_\cS$ \cite[\S2]{CU} (\cite[\S4]{CU} also discusses
  vector-valued sparse operators); …". This is exactly RR-R1, and the locator is correct: CU §4 contains the vector-valued sparse
  operators, and CU §2 the scalar definition ✓.
- **Build.** Three pdflatex passes on a /tmp copy all exit with status 0. There are no warnings, no undefined references and no
  over- or underfull boxes, and the PDF has 23 pages ✓.
- **PDF.** The rebuilt PDF has the same size as the committed one (548464 bytes) and the same `pdftotext -layout` text; the bytes
  differ only in /CreationDate, /ModDate and /ID. The committed PDF therefore matches the source, and it shows "[CU, §2] ([CU, §4]
  also discusses vector-valued sparse operators)" ✓.
- **Metadata.** Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty ✓. The author
  line and the Acknowledgments subsection are unchanged, since only l.161 changed ✓.
- **STATUS.md** (bookkeeping only, not a paper issue). Two of the three notes are fixed: the §1.2 row now says "TV checked by paper
  audit 2", and the BCTW References entry now cites §§4.2–4.3 ✓. The "Files" bullet (l.34–35) lists the md5s of rounds 0 and 1.
  The current round-2 md5s (8f263385…, 2adcfa13…) appear only in the log (l.303), abbreviated; the coordinator may want to add
  them to the "Files" bullet when marking the paper final.

### Final verdict
**PASS.** The paper may be marked final. Every required and optional change from both audits is applied correctly; the
mathematics, constants, citations, code reproducibility, build, PDF and metadata are all verified.
