# Paper audit 2 — paper/sparse-matrix-weights

Referee: paper auditor 2 (independent of auditor 1). Audited version: `main.tex` md5 d47e5293b6ecb0d39dbbbb6a4c031cc4,
`main.pdf` md5 6114672a713f11c49aadda7486ed0610 (23 pp.). Started 2026-12-07 13:06 UTC.

Status: IN PROGRESS (interim save 13:40 UTC).

## 0. Scope and method
- Duty 1: independent derivations of items 13–23 of `STATUS.md` (read statement, derive, then compare with the paper).
- Duty 2: the verified core as written (Theorem 4.6 line by line; Theorem 5.3 as a conditional result; the other proofs);
  rerun of `code/`.
- Duties 3–5: wording vs status, citations, build.
- Sources downloaded to `/tmp/audit2_src/` only (not in the repository): DP26 arXiv:2611.29784 (TeX, compiled in /tmp to read
  off the numbering), DPTV arXiv:2402.06961, BYY arXiv:2609.33560, CU arXiv:2508.13352, BCTW arXiv:1611.06667; NPTV from
  `data/src/P114/main.tex` (compiled in /tmp after disabling the missing `MnSymbol` package, to read off the numbering).
  [TV] (Adv. Nonlinear Stud. 25 (2025) 285–297, open access, CC-BY): the publisher blocks scripted downloads, but the
  Wayback Machine snapshot of 2025-04-29 of the publisher's full-text HTML page was retrieved and read (see item 23).
- Scratch: `/tmp/smw_a2/` and `paper/sparse-matrix-weights/code_audit2/`.

## 1. Build, PDF, metadata, writing rules (duty 5)
- Three `pdflatex` passes on a copy of `main.tex` in /tmp: exit 0 each time; the final log has no `Warning`, no undefined
  reference or citation, no `Overfull`/`Underfull` box. 23 pages. Auxiliary files only in /tmp.
- The rebuilt PDF has the same size (546970 bytes) as the committed one, and `pdftotext -layout` of the two is identical; a
  byte comparison shows differences only in `/CreationDate`, `/ModDate` and `/ID`. **The committed PDF is current.**
- `pdfinfo`: Title "Positive sparse operators and matrix weights: the exponent 3/2 is sharp in dimension three, and linear
  bounds for balanced 2x2 weights"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty. `\author{\NoCaseChange{Curated
  by Paata Ivanisvili}}` (line 48), `pdfauthor={Curated by Paata Ivanisvili}` (line 5). Correct.
- Acknowledgment (lines 1028–1029): `\subsection*{Acknowledgments}` + "This work was done with Grok Bot and Cursor agents." — the
  same line as in all other papers of the repository; it is the only company/product mention in `main.tex` and in the PDF text
  (case-insensitive scan for company, lab and product names). DP26's own AI-assistance disclosure is not mentioned. Correct.

## 2. Code (duty 2, rerun)
Both scripts were rerun single-threaded (`taskset -c 0`, `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`) in /tmp:
`dp3_checks.py all` (7.4 s), `dptv_checks.py 50 3 0.1 100` (5.2 s), `50 2 0.3 1`, `1000 3 0.45 4`. **All four outputs are
byte-identical to the stored `code/out_*.txt`.** Every number quoted in Remark 4.7, §9.1 (text and Table 1), §9.2 and
Remark 8.6 was compared with these outputs and agrees (e.g. [W_N]/N: 5.0472 → 2.1281; ‖L_I‖/[W_N]^{3/2} ∈ [0.1420, 0.1453];
Λ_N/‖L_I‖ ∈ [0.6015, 0.6511]; S′_< norms 10.674491, 8.688420, 65.512324; S_< norms 19.634/10.675, 18.155/8.688,
104.831/65.512; dense-vs-Gram rel. error ≤ 7.4·10⁻¹³; balance ≤ 5.9·10⁻¹⁴; Table 1 row by row).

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

(items 17–23 and duties 2–4: see below; being written)
