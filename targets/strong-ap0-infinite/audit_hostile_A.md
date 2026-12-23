Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `strong-ap0-infinite`, problem N002)

Audited file: `targets/strong-ap0-infinite/constructor_A.md`, md5 8836070a76681d64c2949ae80bb2d1e5 (checked), 477 lines, with `code_A/`.
Date: 21 December 2026. Start 14:08 PT, first verdict 14:27 PT, last change 14:41 PT.

## 1. Verdict

**No fatal error.** I checked every inequality, exponent, constant and quantifier in Sections 2–9. No mathematical statement or proof has to be changed. The fixes in
Section 3 concern credits and one normalisation. They are all minor, fully specified, and already built into the sheet patch.

| Claim | Verdict |
|---|---|
| Proposition A (sharp growth N^β for Schauder decompositions) | **VALID**; the example for sharpness needs a credit (F2) |
| Corollary A.1 (unconditional constants of bases) | **VALID WITH FIXES** (F2 credit, F4 normalisation of the basis constant in the comparison with Nikolski) |
| Theorem 1 (i)–(vi) | **VALID WITH FIXES** (F1 credit: Volberg 1997, (3.12), (3.13)) |
| Theorem 2 (a)–(e) | **VALID** |
| Theorem 3 (a), (b) | **VALID** |
| Theorem 4 (a)–(d) | **VALID WITH FIXES** (F3 credit: the qualitative failure follows from known results) |
| Theorem 5 | **VALID** |
| Remarks 5.1, 6.1, 8.1, 9.1 | correct (9.1 is not used) |
| Section 10 (relation to the sheet) | correct; F5 sharpens one sentence |

Status of the sheet (item 7 of the task): **answer**, not "partial result". Reasons in Section 5.

## 2. Line by line

**Setting.** ⟨ρ⟩_{I,p} is equivalent to |·| (closed graph theorem; lower bound by ⟨m^p⟩_I^{1/p} with m measurable because E is separable). All dual norms are taken with respect to
equivalent norms, so ν** = ν and "ν ≤ cμ ⇒ μ* ≤ cν*" may be used in infinite dimensions. ∫_I log ρ*_t(y) is well defined in (−∞,∞]. The vector ⟨g⟩_I is the weak integral; it exists by (4.1).
Equality in (4.1) for a suitable g uses (L^p(I;E))* = L^q(I;E), which holds for a Hilbert space E.

**Theorem 1.** (i) Hahn–Banach in one direction, G = y^⊥ in the other. (ii) dist(x,G;ρ_t) ≤ ρ_t(x−z), then the infimum over z ∈ G. (iii) Lemma 1 for ρ_t(x)^p and for ρ*_t(y)^{−p}; the
lower bound ⟨v⟩_I ≥ (C⟨ρ⟩*_{I,p}(y))^{−p} is Jensen plus (S). (iv) uses (ii) only with G = {0}. (v) two lines. (vi) I recomputed the matrix, the measure estimate in its three cases, the constant
1/2 = exp⟨log|cos|⟩_{[0,π]}, and the bound 1/(2√2 δ). All correct.

**Lemma 1.** The selected intervals are proper subintervals; |Ω_{k+1}∩I'| ≤ (2/a)|I'|; ϑ = 1−e^{−M_0}/2 in case (1), 1/2 in case (2); the series converges because a^sϑ = ϑ^{1/2}. In (4) the doubling
(3.2) follows from the exponential form of A_∞; |Ω| ≤ |I|/2 by the choice of b; the iteration gives v ≥ κ^{k+1}⟨v⟩_I outside Ω^{(k+1)}. Correct.

**Lemma 2 (no doubling assumed).** The jump from the parent is a_Î|Î|^{−1/2} ≤ S(t) ≤ ελ, so no property of v is used there. The truncated sum g has ∫|g|² ≤ ε²λ²|I_i| because S_I is monotone along a chain.
∫h*²v ≤ 8∫λ(v{h*>λ}/16+v{S>ελ})dλ = ¼∫h*²v+4ε^{−2}∫S²v. Correct; this is the only place where doubling could have entered.

**Theorem 2.** (a)⇒(b) Hölder with exponents p(1+s) and its dual < q. (b)⇒(c) maximal intervals exist because {a*>λ} has finite measure. (c)⇒(d) duality with the explicit g. (d)⇒(a): the families 𝒮_k are disjoint,
the members inside J ∈ 𝒮_k have total length ≤ 2|J|, and w(A) ≤ C_3^p(K/2)^{1−p}w(I_0), which is small since p > 1. (e) (d) plus Lemma 1(4). Correct.

**Lemma 3 and Theorem 3(b).** The duality is correct in both directions. ⟨W_N⟩_I y = (1+m)y, |r·y| = √m, so C² ≥ (1+m)/2. The constant 18 is correct (Hoeffding term 2e^{−2}log 4 = 0.375 < 0.4).

**Proposition A.** *Step 0:* the middle factor is the unitary Halmos matrix; the factorisation gives exactly Z = −UB*V. *Step 1:* minimising over λ gives |⟨a,b⟩| ≤ ρ‖a‖‖b‖ with ρ² = 1−1/Q = sin²(πβ/2).
*Step 2:* the domain is split along F_0 ⊃ F_1 ⊃ …, the range along E_1 ⊂ E_2 ⊂ …. The prescribed entries are i < j. B_m^{s+1} contains exactly one new entry (i,j) = (m+s,m); its other rows are B_m^s and its other
columns are B_{m+1}^s, both of norm ≤ ρ. So one new diagonal is filled at each step, and different m do not interfere. *Step 3:* ⟨Xa,b⟩ = ⟨Π_lXa,b⟩ = ⟨Π_la,b⟩ = ⟨a,b⟩ for a ∈ F_l, b ∈ E_l.
*Step 4:* triangularity turns φ on |z| = 1 into τ(a^{(z)},a^{(z)}), which lies in ‖a^{(z)}‖² times the disc of centre 1 and radius sin(πβ/2). An interior zero forces φ ≡ 0 because β < 1. The Schwarz–Pick bound is correct.
*Step 5:* numerical radius ≤ M gives norm ≤ 2M; (1−1/N)^{−(N−1)} ≤ e. The final constant 2e·2^β(1+ρ)/(1−ρ) is correct.
*Limits:* Q → 1 gives β ≈ (2/π)ρ. This agrees with first order perturbation theory: G = Id+ρA with the entries 1/(π|k−l|) of A, k ≠ l, is admissible to first order (the corner blocks of A are Hilbert matrices of norm ≤ 1), and ρ(A𝟏,𝟏)/N ≈ (2/π)ρ log N.
Q → ∞ gives 1−β ≈ (2/π)Q^{−1/2}, in agreement with the exponentials.

**Lemmas 4–7.** I recomputed (i cot(s/2))^β, the domination 4^β|1−e^{is}|^{−β}, |1−c e^{±iθ}| = sin θ for c = cos θ, the Schur complement in Lemma 6, and all constants in (8.2)–(8.5). Correct.

**Corollary A.1.** The dual decomposition ran p_k^* has the partial sum projections P_m^*, and ‖p_k‖ ≤ 2Q^{1/2}. Correct.

**Theorem 3(a).** With y = ⟨W⟩_Jx one has (x,y) = A/|J| = ⟨ρ⟩*_{J,2}(y)². The weight u = ρ*_t(y)^{−2} depends on J and x, but its A_∞ constant is C² for all of them, by Theorem 1(ii) on 𝓓(J); so C_3 = C_3(C).
(F1) is Cauchy–Schwarz, (F3) is Jensen plus (S). The triangle inequality is used in L²(J;u). (7.1) holds. In the norm |||·||| the cross term is absorbed exactly: ‖P_mf‖_W²+M²D(P_mf) ≤ (1+η)C²‖f‖_W²+M²D(f).
V_N is complete in this norm since it is equivalent to D^{1/2}. |||f^{(k)}|||² = (1+M²)D(f^{(k)}). The derivative β'(Q) = 1/(πQ√(Q−1)) and the choice η = 1/(1+log N) are correct. The weighted form is correct.

**Theorem 4.** (a) ⟨f_2⟩_J = 0 and ⟨W⟩_J ≤ Q⟨W^{−1}⟩_J^{−1} give ‖P_m‖² ≤ Q. (b) (8.6): ⟨r_kr_l⟩_I = δ_{kl} if max(k,l) ≥ m, I ∈ 𝓓_m. (W_Nf_c,f_c) = (Gc,c) for every t. (c) A dyadic interval lies in one I_j or is [0,2^{−m});
in the second case ⟨W⟩_I = g_0Id because ⟨W_j⟩_{[0,1)} = g_0Id, and ⟨W^{−1}⟩_I ≤ Qg_0^{−1}Id by Lemma 6. So the A_2 constant is ≤ Q also for intervals with infinitely many pieces. The Haar support in the generations j,…,2j−1 is right.
(d) The Kahane–Khinchin inequality is applied to |v_0+Σr_kv_k| after symmetrisation with ε_0; the dual norms go in the right direction; ρ_t(f_c(t)) and ρ*_t(D(t)Gc) do not depend on t. Correct for every 1 < p < ∞.

**Consistency of Theorems 3(a) and 4(b).** If the strong constants of the weights W_N stayed below some C' < Q^{1/2}, Theorem 3(a) would contradict Theorem 4(b). They do not: for y supported in the first m coordinates and I ∈ 𝓓_m the function ρ*_t(y) is constant on I, so the strong constant of W_N is at least
max_m‖P_m‖, and this tends to Q^{1/2} as N → ∞ (numerically confirmed). So the two theorems fit together exactly.

**Theorem 5.** The splitting index j depends on I, the lacunarity R does not. |S−S⁰| ≤ 2R^{−1/2} entrywise in all four regions. S⁰ ≥ 0 has unit diagonal, so G∘S⁰ ≥ λ_min(G)Id. The pinching uses only |q| ≤ 1, so negative values of the
sinc function do no harm; for G^{−1} it uses ‖P_j^*‖ = ‖P_j‖. (1+ρ)²Q = (1+ρ)/(1−ρ). As ρ, ε → 0 the bound tends to 1, so every bound > 1 admits some β > 0. The bound D(f) ≤ (20/3)Ng_0 is correct.

## 3. Fixes (exact replacement text)

All line numbers refer to `constructor_A.md`. The sheet text of Section 13 there is superseded by `code_audit_A/n002_sheet.diff`, which contains F1–F5.

**F1 (credit, Theorem 1(ii),(iii)).** The strong (A_{p,0}) condition is the condition A_{p,∞} of Volberg 1997, (2.2). He derives from (2.1), (2.3) that ρ_t(x)^p is A_∞ uniformly in x, (3.12), and the reverse Hölder inequality (3.13).
The paper assumes dim E < ∞, but this argument does not use it. Replace lines 406 and 407 by

> | Thm 1(i),(ii) | (ii) for ρ_t(x)^p KNOWN: Volberg 1997, (3.12), from (2.1) and (2.3); the argument is dimension-free. Quotient form and ρ*_t(y)^{−p}: new as far as we can tell, elementary |
> | Thm 1(iii) | (RH) KNOWN: Volberg 1997, (3.13), stated for dim E < ∞ with a proof that does not use the dimension. (SI) and its equivalence with (S): for dim E < ∞ known (Bu–Hytönen–Yang–Yuan, arXiv:2311.05974, Proposition 4.1); dimension-free form NEW AS FAR AS WE CAN TELL, routine |

**F2 (credit, lower bounds in Proposition A and Corollary A.1; Lemmas 4, 5, (8.5)).** The extremal example is in print with the same exponent. Append to line 281, and append to the last cell of line 412:

> The example is known: Nikolski 2014, Theorem 4.1 (after Spijker, Tracogna and Welfert 2003), uses the exponentials z^k, 0 ≤ k < N, in L²(𝕋,|(1−t)/(1+t)|^α), the value ‖P_+‖ = 1/sin(π(1−α)/2) = 1/cos(πα/2) of Krupnik and Verbitsky (1977), and the rotation p(z) ↦ p(−z), and gets ub ≥ N^α/10. New is the upper bound with the same exponent.

**F3 (credit, Theorem 4).** Append to the last cell of line 413:

> The qualitative failure of the imbedding under (A_{2,2}^{dy}) follows from the unbounded martingale transforms of Gillespie et al. 2001: if K(W) and K(W^{−1}) were finite, the last lines of the proof of Theorem 4(a) would give ‖T_σ‖ ≤ (Q K(W)K(W^{−1}))^{1/2} for all σ. New are the rates, the exact exponents and the explicit weights.

**F4 (normalisation, Corollary A.1 against Nikolski).** Append to line 412, after "so the order is 1/b.":

> Nikolski's constant is b(X) = sup_{k≤l}‖P_{[k,l]}‖, and max_m‖P_m‖ ≤ b(X) ≤ 2max_m‖P_m‖. So Corollary A.1 holds with b(X) in place of b, and together with his example (ε ≤ 2/b(X)) it shows that the order is 1/b(X). The sharp value ε = (2/π)arcsin(1/b) is proved for b = max_m‖P_m‖.

**F5 (Section 10, second precise version, all intervals).** Replace in lines 393–394 the words "for all intervals Theorem 5 excludes any implication with uniform constants." by

> for all intervals the answer is also no, by published results: the operator weights of Gillespie et al. 2004 (on the circle) and of arXiv:2604.18303, Theorem 10.1 with p = 2, X = ℓ², satisfy (A_{2,2}), hence strong (A_{2,0}) for W and W^{−1} (Theorem 1(iv)), but the Hilbert transform is unbounded on L²(W), so by Pott's theorem W and W^{−1} do not both satisfy her condition.

**F6 (missing reference).** Add to Section 11: M. Lauzon, Indiana Univ. Math. J. 56 (2007), 1723–1748 (maximal functions and martingale transforms for operator weights under a reverse Hölder condition; reflexive Banach spaces). It does not treat the strong (A_{p,0}) condition.

Optional remarks, no action needed. (1) "Uniform scalar A_∞" is the condition A_∞^{sc} of the recent literature on matrix weights. (2) For p = 2 and dim E < ∞, Theorem 2(c) with a constant depending on dim E is a case of the Carleson embedding theorem
of Culiuc and Treil, since (RH) gives Σ_{J⊂I}β_J⟨W⟩_J ≤ C∫_I W; the dimension-free form is the point here. (3) β denotes both the exponent and Carleson sequences; the sheet uses α_I for the latter.

## 4. Computer checks

Own scripts in `code_audit_A/` (independent of `code_A/`), evidence only.
* *Proposition A* (`propA_checks.py`): seven random decompositions with summands of dimension 1 to 3, Q from 1.7 to 42. The minimal norm of X, computed as a semidefinite programme, equals ρ (ratio 1.000000); wrong-side entries of τ ≤ 6·10^{−9}; values of φ in the sector; growth ratio ≤ 1.
* *Extremal values* (`propA_checks.py`, `propA_sdp_large.py`): K*(2) = 1+ρ. The local exponents decrease towards β and stay below the exponent log_2(1+ρ) of the doubling argument. For ρ = 0.5 and ρ = 0.7071, N ≤ 32, the fit aN^β+b has residuals 0.016 and 0.067 (doubling exponent: 0.146 and 0.270).
  For ρ = 0.9 the range N ≤ 32 does not separate the two fits; the proof does.
* *Exponentials* (`exponentials.py`): Lemma 4 by quadrature; ‖P_m‖²/Q increases with N and stays < 1; (8.2)–(8.5) hold for 50 values of β and N ≤ 1024; the slope of log‖alternating multiplier‖ between N = 256 and 1024 is β to four digits.
* *Theorem 4* (`dyadic_weights.py`): weights built cell by cell, A_2 constant ≤ Q over all dyadic intervals, also for the direct sum in (c); K_N = ‖G‖/g_0; for p = 1.3 and p = 4 the ratio in (d) stays below κ_pκ_qQ^{1/2}.
* *Theorem 3(a)* (`strong_condition.py`): random weights, also weights with one very heavy cell and A_2 constant far above C²: (7.1) holds, |||P_m|||² ≤ (1+η)C², max(C_a,C_b) ≤ A_2^{1/2} ≤ C_aC_b, and the quotient inequality of Theorem 1(i) holds in codimension 1, 2, 3.
* *Theorem 5* (`theorem5.py`): scan of 10^4 interval lengths, resonances included: the A_2 constant stays below (1+ρ)/(1−ρ), in fact below Q; a discrete Hilbert transform reproduces the predicted ratio to 14 digits.
* *Examples* (`examples.py`): both examples; for W_δ the constant in Theorem 2(c) stays ≤ 2.4 while the strong constant grows to 127.
* The scripts in `code_A/` reproduce the numbers quoted by the constructor.

## 5. Is this an answer to N002?

Yes, with the status **answer**.
1. The sheet asks whether the condition, alone or with its dual, implies "any nontrivial property of W or estimate in L^p(W)". It does: Theorems 1, 2 and 3(a), with constants independent of dim E. Alone it also gives a power saving in the imbedding theorem,
   which uniform scalar A_∞ does not give; so it is strictly stronger than scalar A_∞ in its consequences.
2. For p = 2 the source introduces (A_{2,0}) as the hypothesis of the imbedding theorem. For this theorem the answer is no, and the exponent of the loss is determined.
3. The two precise versions named on the sheet are settled: the first one positively (first inequality of Proposition 5.1 in arXiv:2604.18303 from the strong condition alone, both from the two strong conditions), the second one negatively (F5).
4. What stays open (upper bounds for p ≠ 2, growth in n, weights with a finite imbedding constant) is not part of the question.

The weak point is honest to state: the positive half is elementary and its first part is Volberg's. The new mathematics is the negative, sharp half and Proposition A.

## 6. Novelty

Sources read today: the TeX draft of the source (1 May 1996, relevant sections); Volberg 1997; Nikolski 2014; Vitse 2004; N. I. Gurarii, Dokl. Akad. Nauk SSSR 193 (1970), 974–977 (the Hilbert space case); Gillespie et al. 2004 and the 1999 preprint of the 2001 paper; arXiv:2604.18303; Petermichl–Pott–Reguera, arXiv:1811.05838 (introduction, statements); abstracts and relevant passages of
arXiv:2109.09643, 1301.4844, 2512.10025, 2608.06272, 2402.06961, 2605.19637, 2609.14584, 2610.29118, 2611.29784, 2609.28521, 2612.24981, 2103.17005, 2311.05974, and the 2026 survey of Petermichl on the matrix A_2 conjecture. Citing works of McCarthy–Schwartz (48), Spijker–Tracogna–Welfert (43) and Nikolski 2014 (8) were listed;
nineteen web searches and ten listing queries were made.

*Quotations.*
* Nikolski 2014, §1.2: "But it is still unclear whether a sharp value of ε is of the order 1/b(X_N)² (as in McCarthy–Schwartz' theorem), or 1/b(X_N) (as in the example discussed)"; the same sentence is repeated in §4. Remark to 3.6.8: "It is not known whether the degrees of sublinear growth for ub(X_N) given in 3.6.7 and
  3.6.8 are sharp"; the coincidence of two methods "is an argument to guess that these degrees are sharp as b(X_N) is sufficiently large". So the constructor quotes correctly, and Corollary A.1 shows that this guess is wrong.
* Vitse 2004, Lemma 3.2: "UB(E_N) ≤ c_1B(E_N)N^{1−b}, where b ≥ c_2/B(E_N)²", and for every B > 1 an exponential basis with "UB(E_N) ≥ N^{1−1/B}/(6√B)". Same gap. No contradiction with Corollary A.1, because (2/π)arcsin(1/B) ≤ 1/B.
* N. I. Gurarii 1970: for all 1 < r ≤ s < ∞ a separable Hilbert space has a basis for which r and s are the exact exponents in B‖α‖_{ℓ_s} ≤ ‖Σα_ke_k‖ ≤ A‖α‖_{ℓ_r} (systems |t|^{±α}cos nt). The exponents are not related to the basis constant.
* After 2014: arXiv:2109.09643 (bases of ℓ_2 with conditionality constants ≈ m^α for each α < 1) and arXiv:2608.06272, Proposition 2.1 (August 2026: partial sum projections ≤ 5/(1−α), alternating multiplier between n^α/2 and 2n^α). The latter only says that by Gurarii–Gurarii and James the growth is "at most like m^β for some β < 1".
  arXiv:2512.10025, §6 (2025–2026) recalls Nikolski's bound and says: "it is not clear how exactly ε depends on K here" (K the Kreiss constant). No paper gives the sharp exponent in terms of the basis constant.
* Dimension growth: the 1999 preprint: "What exactly is the dependence on dimension? We do not know. But this article shows that there is definitely a logarithmic blow up with the dimension", with sup‖T‖ ≥ a(log n)^{1/2}; Gillespie et al. 2004, Theorem 1.1: ‖H‖ ≥ a log n. The papers of 2024–2026 on the matrix A_2 conjecture concern the power of the A_2
  constant for fixed size. No power lower bound in n was found.
* Infinite dimensions: no paper that studies the strong (A_{p,0}) condition (A_{p,∞}) for dim E = ∞ was found.

| Claim | Verdict |
|---|---|
| Theorem 1 | uniform A_∞ of ρ_t(x)^p and (RH) KNOWN (Volberg 1997); (SI) KNOWN for dim E < ∞ (arXiv:2311.05974, Proposition 4.1); the rest elementary, NEW AS FAR AS WE CAN TELL in dimension-free form; (v) is close to Lauzon–Treil 2007 and is not claimed |
| Theorem 2 | method known; statement NEW AS FAR AS WE CAN TELL |
| Theorem 3 | NEW AS FAR AS WE CAN TELL |
| Proposition A, Corollary A.1 | upper bound with the sharp exponent NEW AS FAR AS WE CAN TELL; example KNOWN (F2) |
| Theorem 4 | rates NEW AS FAR AS WE CAN TELL; qualitative failure known in substance (F3) |
| Theorem 5 | power growth in n NEW AS FAR AS WE CAN TELL; unboundedness and logarithmic growth KNOWN |

## 7. Sheet patch

`code_audit_A/n002_sheet.diff` (unified diff, `patch -p1` from the repository root). It changes the progress line; adds to Section 2 Volberg's condition A_{p,∞}, the two papers of Gillespie et al., and Lauzon 2007; replaces "No progress yet." by a section with four theorems, the complete proof of the upper bound in Proposition A,
the idea of the other proofs, a paragraph on what was known, and the open points; adds seven references. The status wording presupposes that the blind reconstruction also passes. Test: applied to a clean copy, three runs of pdflatex without errors, undefined references, or overfull boxes; 5 pages (before: 3); all pages inspected.
The disclosure sentence and the audit record line occur once each.
