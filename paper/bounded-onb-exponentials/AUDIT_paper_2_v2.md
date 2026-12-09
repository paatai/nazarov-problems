# Paper audit 2 of version 2: `paper/bounded-onb-exponentials/` (N187)

- Paper: version 2, 18 pp. `main.tex` md5 `1fd31ffc0eb9e04f2ab5704e88c31a77`, `main.pdf` md5 `ba44e979cc3e6a4b73788f7afd840b74`.
  Both were checked at the start and again at the end of this audit and were unchanged. Source and code are in commit
  `38c63e0f`. Version 1 (commit `d89c7c5b`, FINAL) was compared using only the text diff
  `git diff d89c7c5b 38c63e0f -- paper/bounded-onb-exponentials/main.tex` (182 insertions, 6 deletions). No PDF or
  other binary file was diffed or regex-processed.
- Read: `targets/ROLES.md`, `STATUS.md`, `targets/bounded-onb-exponentials/AUDIT.md` (second pass and coordinator's
  verdict), `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`, the source `data/src/P054/main.tex`,
  and all of `main.tex`.
- Independent of paper auditor 1: I did not read their files or their scratch directory.
- Scratch code and outputs are in `code_audit2_v2/`. No git writes. No file was edited except this one and that directory.
  Every run used at most 2 processes, under `nice -n 10` and `timeout 600`.
- Numbering below is that of the fresh build (Section E). "l." means a line of `main.tex`.

## Verdict: **PASS WITH FIXES**

The new mathematics is correct and complete as written:

- Theorem D with C = 3.31.
- Lemmas 6.3, 6.5, 6.6 and 6.9.
- The proof in Section 6.4.
- Proposition 7.2 with formula (7.3).
- The Gram matrix Id − X\*X in Section 7.

I checked every step myself (Section A) and certified every decimal inequality again with independent interval
arithmetic: 39 checks, all true. All six scripts were rerun, and every number the paper quotes from them is reproduced
(Section C). The fresh build is clean and has 18 pages. The author line, metadata and acknowledgment are as required.

Four wording fixes are required. None of them affects a proved statement.

- **R1.** Remark 6.10(b) states an unproved numerical observation as a fact.
- **R2.** The abstract and Section 1.3 call the bounded family "a basis of the second cluster that is orthogonal to the
  first". Read literally, this is false.
- **R3.** Remark 6.10(a) says "sup_I|g| ≤ 1.21" "for n ≤ 1024". This fails at n = 5, where the value is 1.2222.
- **R4.** The last sentence of Section 7 says that for D < 1.56n "we have no bound for the remainders". The first
  assertion of Proposition 7.2 does give such a bound for √2·n < D < 1.56n.

## Required fixes (exact)

**R1.** Location: l. 664, Remark 6.10(b) "Why two weights", first sentence (p. 15).

- Old text: `With one fixed semicircle weight $W_L$ the last Gram--Schmidt function $g$ is not uniformly bounded. Numerically (part~(6)), the maximum of`
- New text: `With one fixed semicircle weight $W_L$ the last Gram--Schmidt function $g$ is, numerically, not uniformly bounded (we do not prove this): in part~(6), the maximum of`

Reason: the paper proves no lower bound for the fixed-weight construction. The evidence is part (6) of
`check_one_point.py`: 1.23 or 1.39 at n = 16, 2.07 at n = 256 and 3.25 at n = 4096, which I reproduced. This
follows the rule of `ROLES.md` that numerical claims are evidence only and must not be stated as facts. Section 1.3
already hedges the same point ("is, numerically, of size about $n^{1/6}$").

**R2.** Two locations, the abstract and Section 1.3.

(a) Location: l. 46, abstract, second-to-last sentence.

- Old text: `For $D\ge1.56n$ we construct a basis of the second cluster that is orthogonal to the first and bounded on the interval, but we cannot orthonormalise it with control; we report numerical evidence.`
- New text: `For $D\ge1.56n$ we construct a basis, bounded on the interval, of the orthogonal complement of the first cluster in the span of both clusters, but we cannot orthonormalise it with control; we report numerical evidence.`

(b) Location: l. 122, last sentence of the paragraph after Theorem D (p. 3).

- Old text: `the same estimate gives a basis of the second cluster that is orthogonal to the first and bounded by $4.6$ on $I$ (Proposition~\ref{prop:remainders})`
- New text: `the same estimate gives a basis, bounded by $4.6$ on $I$, of the orthogonal complement of the first cluster in the span of both clusters, for the semicircle weight on $3I$ (Proposition~\ref{prop:remainders})`

Reason: no basis of the second cluster space e_D P_{n−1} is orthogonal to P_{n−1}. For example,
⟨e_D, 1⟩ in L²(W_0) equals e^{iD/2} J_0(3D/2), which is generally nonzero. What Proposition 7.2 and the paragraph
after it construct is the family e^{iD/2} r_l∘t, l < n. This is a basis of the orthogonal complement of P_{n−1} in
H_{n,D} for W_0, as l. 685 states correctly.

**R3.** Location: l. 662, Remark 6.10(a), third sentence (p. 15).

- Old text: `Numerically (\texttt{check\_one\_point.py}, part~(5)), for $n\le1024$ and grids of $D$ the bases of the proof`
- New text: `Numerically (\texttt{check\_one\_point.py}, part~(5)), for $n\in\{2,3,4,8,16,64,256,1024\}$ and grids of $D$ the bases of the proof`

Reason: part (5) computes only these eight values of n. For n = 5 just above the switch (L = 3, D decreasing to
1.17·6 = 7.02), sup_I|g| = 1.2222 > 1.21. Supporting runs:

- `code_audit2_v2/point_n5_output.txt` (mpmath, 40 digits): 1.22221 at D = 7.020001, attained at t = 0, with ‖R‖² = 0.9136.
- `audit2_v2_checks_output.txt` part (7): the same value from Gram–Schmidt of 1, x, …, x⁴, e_D computed by quadrature
  from the monomials at 60 digits.
- `scan_kappa_output.txt` and `scan_g_above_output.txt`: n = 5 is the only n ≤ 40 above 1.21.

The other figures in the sentence remain true for n = 5: the bound 1.70, the constant 1.503, and ‖R‖² ≥ 0.911 (my
minimum over n ≤ 64 and six larger n was 0.9145). An alternative fix is to add n = 5 to the list in part (5) and
replace `$\sup_I|g|\le1.21$` by `$\sup_I|g|\le1.23$`.

**R4.** Location: l. 728, last sentence of Section 7 (p. 17).

- Old text: `and for $D<1.56n$ we have no bound for the remainders.`
- New text: `and for $D\le\sqrt2\,n$ we have no bound for all the remainders (for $\sqrt2\,n<D<1.56n$ the first assertion of Proposition~\ref{prop:remainders} bounds them by a constant that depends on $D/n$).`

Reason: the first assertion of Proposition 7.2 holds for every δ ∈ (0, φ_0). Take
δ = φ_0 − arcsin(4n/(3D)). This is positive exactly when 4n/(3D) < sin φ_0 = 2√2/3, that is, when D > √2·n. Then
Λ sin(φ_0 − δ) = 2n ≥ n + l + 1 for every l < n, so sup over |t| ≤ 1/3 of |r_l| is at most b_3(1 + a(δ)). This gives
4.79 at D = 1.5n and 5.25 at D = 1.45n, uniformly in n. As written, the sentence contradicts the paper's own
proposition.

## A. Mathematics of the new material: my own check

**A.1 Weights, admissibility and (6.1)–(6.2).**

- Normalisation: ∫W_L = (4/(πL))(L/2)∫_{−1}^{1}(1−t²)^{1/2}dt = 1, and ∫f(t_L)W_L dx = ∫f dμ.
- Bound (6.1): on I we have |t_L| ≤ 1/L, and |U_k(cos φ)| = |sin((k+1)φ)|/sin φ ≤ (1−t²)^{−1/2} ≤ b_L.
- Extremes of W_L: m_L = min_I W_L is attained at |t_L| = 1/L, and M_L = 4/(πL) at t_L = 0. Hence M_L/m_L = b_L.
- Containment: I ⊂ I_L ⊂ 3I exactly when 1 < L ≤ 3.
- Lemma 2.2 with λ = (m_LM_L)^{−1/2}: the weight λW_L satisfies λW_L ≥ b_L^{−1/2} on I and λW_L ≤ b_L^{1/2}·1_{I_L} ≤ b_L^{1/2}·1_{3I}.
  The functions (m_LM_L)^{1/4}u_j are orthonormal in L²(λW_L).
- Hence (6.2): C = max{b_L^{1/2}, B(m_LM_L)^{1/4}}, with (m_LM_L)^{1/4} = 2(πL)^{−1/2}(1 − L^{−2})^{1/8}.
- Against Definition 1.2 with C = 3.31: b_L^{1/2} ≤ 1.3005 ≤ 3.31 and b_L^{−1/2} ≥ 0.769 ≥ 1/3.31. So the produced
  weights are 3.31-admissible, measurable and zero outside I_L ⊂ 3I.
- Numerical confirmation on 30001 points of [−1.5, 2.5]:
  - L = 1.24: min over I is 0.768960, max is 1.300457.
  - L = 3: min over I is 0.970984, max is 1.029884.
  - Both are zero outside 3I.

**A.2 Lemma 6.3.**

- (a) Write c_m = (1/π)∫_0^π e^{iΛcos φ}cos(mφ)dφ = i^m J_m(Λ) (DLMF 10.9.2). Then c_{−m} = c_m, because
  i^{−m}J_{−m} = i^{−m}(−1)^m J_m = i^m J_m. The contour formula is the substitution ζ = e^{iφ}.
- (b) Use sin²φ·U_lU_k = ½[cos((k−l)φ) − cos((k+l+2)φ)] and dμ = (2/π)sin²φ dφ. Then
  γ_k = c_k − c_{k+2} = i^k(J_k + J_{k+2}) = (2(k+1)/Λ)i^k J_{k+1}.
- (c) Parseval. Moreover R ≠ 0, since e^{iΛt} is not a polynomial for Λ ≠ 0.

All correct.

**A.3 Lemma 6.5.** This is telescoping with U_k − U_{k−2} = 2cos(kφ) and c_{−k} = c_k. Correct; it also holds
numerically to 9e−40 at six random parameter sets (part (6) of my checks).

**A.4 Lemma 6.6, the contour deformation.**

- The kernel: Σ_{k=p}^{q} z^kζ^{−k−1} = [(z/ζ)^{q+1} − (z/ζ)^p]/(z − ζ). K is a Laurent polynomial times G, so it is
  analytic on ℂ∖{0}.
- The deformation: the arc |ψ − φ| ≤ δ and the new path (radial segment, arc of radius ρ, radial segment) bound the
  closed annular sector {1 ≤ r ≤ ρ, |ψ − φ| ≤ δ}, which does not contain 0. Cauchy's theorem applies.
- Modulus of G: for ζ = re^{iψ}, Re[(iΛ/2)(ζ + ζ^{−1})] = −(Λ/2)(r − r^{−1})sin ψ, so
  |G| = exp(−(Λ/2)(r − r^{−1})sin ψ). On the sector sin ψ > 0, because δ < min{φ, π − φ}.
- **The bound |G(ζ)||ζ|^{−h} ≤ 1.**
  - For h ≥ 0 both factors are at most 1.
  - For h < 0: log r ≤ ½(r − r^{−1}) for r ≥ 1, since the difference vanishes at r = 1 and has derivative
    ½(1 − 1/r)² ≥ 0. Hence |G|r^{−h} ≤ exp(−½(r − r^{−1})(Λ sin ψ + h)) ≤ 1 whenever Λ sin ψ ≥ −h.
  - The hypothesis (6.7) gives this for h = p. For h = q + 1 > p, either h ≥ 0, or −h < −p ≤ Λ sin ψ.
  - Hence |K| ≤ 2/|z − ζ| on the new path.
- Distances:
  - On the outer arc, |z − ζ| ≥ ρ − 1.
  - On the segments, |1 − re^{±iδ}|² = 1 − 2r cos δ + r² increases for r ≥ 1, so |z − ζ| ≥ 2 sin(δ/2).
  - On the rest of the unit circle, |K| ≤ 1/|sin((ψ − φ)/2)|.
- Integrals:
  - ∫_δ^π dθ/sin(θ/2) = 2 log cot(δ/4), which gives the term (2/π) log cot(δ/4).
  - Outer arc: (1/2π)·2δρ·2/(ρ − 1).
  - Segments: (1/2π)·2(ρ − 1)/sin(δ/2).
- Choice of ρ: with ε = ρ − 1 = (2δ sin(δ/2))^{1/2}, the AM–GM optimum, δ/ε = ε/(2 sin(δ/2)) = (δ/(2 sin(δ/2)))^{1/2}.
  The two terms sum to (2/π)[δ + (2δ/sin(δ/2))^{1/2}], which is (6.8).

The lemma is correct as stated: any p ≤ q, and the "in particular" case p = −m. The remark that the hypothesis is
automatic for p ≥ 0 is also right. Numerical stress test (my part (2)):

- 700 random (Λ, φ, δ) with Λ ∈ [0.3, 250], one third with δ near min{φ, π − φ}.
- All admissible pairs, by brute force over all pairs (no convex-hull shortcut).
- Worst |A_{p,q}|/a(δ) is 0.381; worst ratio to the sharper bound (2/π)[log cot(δ/4) + 2 + δ] is 0.381.
- The paper's "about 0.33" refers to its own grid; the rerun gives 0.3345.
- The sharper bound quoted after the lemma is consistent with my checks. N(δ) < (2/π)(2 + δ) on a grid of
  (0, π/2], with minimum gap 0.27. Moreover a(δ) − (2/π)[log cot(δ/4) + 2 + δ] = (2/π)[(2δ/sin(δ/2))^{1/2} − 2] > 0.

**A.5 Lemma 6.9 (Bessel estimates).**

(a) Sturm comparison. u = x^{1/2}J_ν satisfies u″ = ((ν² − ¼)x^{−2} − 1)u. By the power series, u > 0 and u′ > 0 near
0. If x_z ≤ X were the first zero, then u″ ≥ 0 on (0, x_z), so u′ ≥ u′(x_1) > 0 and u(x_z) ≥ u(x_1) > 0, a
contradiction. Correct.

(b) Positivity and the ratio bound.

- Positivity: for ν ≥ n + 1 ≥ 3, Λ ≤ θν ≤ 0.98ν < (35/36)^{1/2}ν ≤ (ν² − ¼)^{1/2}, where the last step holds exactly
  when ν ≥ 3. So J_ν(Λ) > 0.
- Recurrence: for ν ≥ n + 2, 2ν − Λq_ν = ΛJ_{ν−1}/J_ν > 0, so q_{ν−1} = Λ/(2ν − Λq_ν).
- The number r_θ is the smaller root of θr² − 2r + θ = 0, so r = θ/(2 − θr).
- Downward induction: q_ν ≤ r together with ν ≥ n + 2 gives
  q_{ν−1} ≤ θ(n+1)/((n+1)(2 − θr)) = r. The start comes from q_ν → 0, and the starting index can be taken
  arbitrarily large, so q_ν ≤ r for all ν ≥ n + 1.

Correct. Numerically, all J_ν > 0 for n + 1 ≤ ν ≤ n + 61, with the maximum ratio below r_θ:

| θ | max ratio | r_θ |
|---|---|---|
| 0.7254 | 0.42450 | 0.42966 |
| 0.9 | 0.61182 | 0.62679 |
| 0.98 | 0.76536 | 0.81735 |

**A.6 Proof of Theorem D.**

- Reductions:
  - D = 0 gives P_n, which has a 1-good pair (Proposition 3.1).
  - D < 0 follows by reflection (Lemma 2.5(ii)).
  - n = 1 gives a two-point progression, which has a (9/8)^{1/4}-good pair (Proposition 4.10).
  - These leave n ≥ 2 and D > 0, which Lemmas 6.5 and 6.9(b) and the factor 1/(n+1) ≤ 1/3 require.
- The basis:
  - e_D = e^{iD/2}e^{iΛt_L} with Λ = LD/2.
  - U_k∘t_L has degree k and positive leading coefficient, so Gram–Schmidt gives U_k∘t_L for k < n.
  - The last vector is (e_D − proj)/‖·‖ = e^{iD/2}R(t_L)/‖R‖_μ, so g is the true Gram–Schmidt vector, not merely up to a phase.
- Orthonormality: confirmed independently (my part (7)) by Gram–Schmidt from the monomials with Gauss–Chebyshev
  quadrature at 60 digits, for n ∈ {2, 3, 5, 8} and eight values of D/(n+1) on both sides of the switch.
  - Orthonormality error 2e−61.
  - Polynomial block equals U_k∘t_L to 2e−57.
  - Last vector equals e^{iD/2}R(t_L)/‖R‖ to 9e−33.
- Case D ≤ 1.17(n+1), L = 1.24:
  - Λ = 0.62D ≤ 0.7254(n+1), and 0.62·1.17 = 0.7254 exactly.
  - |γ_{n+j}|/|γ_n| = ((n+j+1)/(n+1))·J_{n+j+1}/J_{n+1} ≤ (1 + j/(n+1))r^j.
  - Σ_j (1 + j/(n+1))r^j = 1/(1−r) + r/((n+1)(1−r)²).
  - The tail series converges uniformly on |t| ≤ 1/L, and its sum is R there: the L² limit agrees on a
    μ-a.e. subsequence, and both functions are continuous.
  - ‖R‖ ≥ |γ_n| > 0.
  - B_g ≤ 1.691189 × 2.193604 = 3.709799 < 3.7098, and C < 3.7098 × 0.888579 = 3.29645 < 3.2965.
- Case D > 1.17(n+1), L = 3:
  - Setup: Λ = 1.5D > 1.755(n+1) ≥ 5.265, so v < 1/1.755.
  - Step (i): ψ lies in [φ_0 − δ, π − φ_0 + δ] ⊂ (0, π), an interval symmetric about π/2. Hence
    sin ψ ≥ sin(φ_0 − 0.62) = 0.573654 > 0.569801, and so Λ sin ψ > n + 1 ≥ n − 1, which is (6.7) for p = −(n−1).
  - Step (ii), Watson's inequality, valid for Λ > ν ≥ ½: |J_ν| ≤ (2/(πΛ))^{1/2}(1 − v²)^{−1/4} for ν ∈ {n, n+1}.
    This is monotone in Λ and in v, so it is at most 0.383586 < 0.3836. Then
    |S_n| ≤ 2.86 + 2 × 0.3836 × 1.060660 = 3.673739 < 3.6738.
  - Step (iii):
    - Σ_{k<n}|γ_k|² = (4/Λ²)Σ_{ν≤n} ν²J_ν².
    - f(y) = y²(Λ² − y²)^{−1/2} increases, so Σ_{ν=1}^{n} f(ν) ≤ ∫_1^{n+1} f ≤ ∫_0^{n+1} f.
    - With y = Λ sin θ, the integral is (Λ²/2)(arcsin v − v(1 − v²)^{1/2}).
    - The derivative of arcsin v − v(1 − v²)^{1/2} is 2v²(1 − v²)^{−1/2}, so the bound increases in v.
    - At v = 1/1.755 the value is 0.1757207 < 0.17573.
  - Step (iv): B_g < 4.6738/0.82427^{1/2} = 5.14794 < 5.1480, and C < 5.1480 × 0.641949 = 3.30475 < 3.3048.
- Watson's inequality on the ranges used: checked with double precision for 16 values of n ≤ 1024 and 12 values of
  Λ/(1.755(n+1)) ∈ [1, 30]. All true within a relative tolerance of 1e−12; the largest ratio is 1.0000000000,
  approached as Λ → ∞, where both sides are about 2/(πΛ).
- The proved bounds compared with the true sizes:

  | quantity | largest true value | proved bound |
  |---|---|---|
  | \|J_ν\| | 0.3125 | 0.3836 |
  | sup \|S_n\| | 0.2055 | 3.6738 |
  | Σ_{k<n}\|γ_k\|² | 0.0882 | 0.17573 |
  | sup_I \|g\| | 1.2222 | 5.1480 |

- **Final constant:** max{3.2965, 3.3048} < 3.31. Also 1 and (9/8)^{1/4} < 3.31 from the reductions. A C′-good pair
  with C′ ≤ C is C-good, so Theorem D holds with C = 3.31.
- The produced pair, (λW_L, (m_LM_L)^{1/4}·basis), is a 3.31-good pair exactly in the sense of Definition 1.2 (A.1).

**A.7 Proposition 7.2 and Section 7.**

- T is an isometry onto the odd functions, up to the factor ½: ⟨f,h⟩_μ = (1/π)∫_{−π}^{π} Tf·\overline{Th}.
- T maps P_{n−1} onto span{sin φ, …, sin nφ}. For odd F, s_nF is odd and is the projection onto all trigonometric
  polynomials of degree ≤ n, so T(Πf) = s_n(Tf).
- The Fourier coefficients of Ee^{±imφ} are c_{j∓m}. This gives (7.3), with both ranges correct:
  [−n−m, n−m] and [−n+m, n+m].
- The hypothesis for p = −n − m implies it for p = −n + m. Then sin φ ≥ sin φ_0 = 1/b_3 gives |Π| ≤ b_3·a(δ).
- At D ≥ 1.56n: 2.34n × 0.857793 ≥ 2.0072n ≥ n + l + 1, and |r_l| ≤ b_3(1 + a(0.2)) = 4.56958 < 4.6.
- Gram matrix: ⟨r_l, r_{l′}⟩ = δ_{ll′} − Σ_k X_{kl}\overline{X_{kl′}}. With the paper's convention (Gram entry
  (l′, l) equal to ⟨r_l, r_{l′}⟩), this is Id − X\*X.
- The conclusion about Problem 2 via (6.2) is correct: dim H_{n,D} = 2n, and the Chebyshev block is bounded by b_3.
- Numerically (my part (8)), for n ∈ {3, 6, 10}, D/n ∈ {1.56, 2, 3} and l ∈ {0, n/2, n−1}:
  - Quadrature X_{kl} agrees with c_{k−l} − c_{k+l+2} to 5e−31.
  - Direct projection agrees with (7.3) to 1e−30.
  - max |Π| = 0.493 against the bound 3.509; max |r_l| = 1.147 against 4.57.

**A.8 Decimals.** All 39 checks are certified by `mpmath.iv` at 50 digits (`audit2_v2_checks_output.txt` part (1)).
The method:

- No inverse trigonometric functions are used. φ_0 enters only through cos φ_0 = 1/3, sin φ_0 = 2√2/3 and
  sin(φ_0 − d) = (2√2 cos d − sin d)/3.
- arcsin(1/1.755) is bracketed by certified values of sin. Exact decimal identities are checked with rational arithmetic.

Every inequality used in Section 6.4 and Proposition 7.2 is covered, together with every printed decimal: 1.69118…,
0.88857…, 1.06066…, 0.64194…, 2.85995…, 0.57365…, 0.56980…, 0.175720…, 0.85779… and 4.5695…. The values
(35/36)^{1/2} > 0.98 and r_θ < 0.42966 are covered as well. Each printed value is a correct truncation.

## B. Consistency

- **Abstract, introduction and statement list.**
  - The abstract, Theorem D (Section 1.3), Section 1.4, the Organisation paragraph and Remark 6.10(c) agree on the
    statement: C = 3.31 for all n ≥ 1 and D ∈ ℝ, with H = P_{n−1} ⊕ span{e_D} for D ≠ 0.
  - They also agree on the method: semicircle weights with L = 1.24 for |D| ≤ 1.17(n+1) and L = 3 above, the
    Jacobi–Anger lemma, and the contour shift.
  - Exceptions: the "basis of the second cluster" wording (R2), and the small points O1–O4 below.
- **The "further test case" is settled consistently.**
  - Version 1 had a parenthetical before Problem 2 ("already the point $0$ with multiplicity $n\ge2$ together with the
    single point $D=n$ is not covered") and listed a "further test case" among the open questions. Both are removed.
  - The lead-in now credits Theorem D. The "What is known" paragraph (l. 685) lists Theorem D and, correctly, the
    orthogonal complement of P_{n−1} for D ≥ 1.56n.
  - The open-questions list (l. 728) no longer contains the test case (but see R4).
  - The change list in `STATUS.md` matches the text diff.
- **Credit (Section 1.4).** "Theorem D and Lemma 6.6 new as far as we can tell" agrees with the coordinator's second-pass
  verdict. The classical ingredients are described correctly, and Proposition 7.2 is described correctly as a direct
  consequence of Lemma 6.6.
- **Verification (Section 1.5).** The second-pass sentence is accurate. Both checks confirmed Theorem B1 = Theorem D,
  Lemma 3.3 = Lemma 6.6 and Proposition B2 = Proposition 7.2 (`AUDIT.md`, coordinator's verdict).
  - The audit's corrections are described accurately: δ = 0.625 → 0.62, the false intermediate bounds 3.673, 0.1754
    and 5.147, and C < 3.3048.
  - "Lemma 6.5 and Lemma 6.9(b) were checked by the audit only" is right. The blind reconstruction used its own
    projection formula (its Lemma 1.2(b)) instead of Lemma 6.5. It used a Riccati comparison for ν·J_ν (its Lemma 4.2
    and Corollary 4.3) instead of the downward induction, while its positivity lemma is the same as Lemma 6.9(a).
  - The first-pass sentences are unchanged from version 1.
- **No flatness or boundedness claim for the two-cluster Gram–Schmidt.** l. 704 gives 1.307, 1.321, 1.354 /
  1.229, 1.240, 1.248 / 1.154, 1.166, 1.171 and says "These values increase with $n$, and the data do not show whether
  they stay bounded." The old "flat on $I$" in the last paragraph is now "close to the barrier", and it concerns the
  optimised bases of Table 1.
- **Numbering and cross-references** (from the `.aux` of the fresh build):

  | Item | Number |
  |---|---|
  | sec:onepoint | Section 6 |
  | (6.1)–(6.2) | eq:bL, eq:CL |
  | Lemma 6.3 | lem:expansion, with (6.4) = eq:gamma |
  | Lemma 6.5 | lem:identity |
  | Lemma 6.6 | lem:JA, with (6.7) and (6.8) |
  | Lemma 6.9 | lem:besselratio |
  | Remark 6.10 | rem:D |
  | Remark 7.1 | rem:barrier |
  | Problem 2 | prob:two |
  | Proposition 7.2 | prop:remainders, with (7.3) |
  | Table 1 | tab:evidence |

  Every reference in the new text points to the intended item, with no undefined references:

  - Lemma 2.2 (rescaling).
  - Lemma 2.5(i), (ii).
  - Propositions 3.1 and 4.10.
  - Lemma 5.2(b) (cross-Gram matrix).
  - Lemma 5.4 (Watson).
  - Lemma 2.7 (symmetric orthonormalisation).
  - Proposition 2.8 (limits).
  - Parts (1)–(7) of `check_one_point.py`.

## C. Reruns of `code/`

All six scripts were run from byte-identical copies in `code_audit2_v2/rerun/` (md5 checked).

| script | run | result |
|---|---|---|
| `check_ap_construction.py` | as is | output identical apart from the timing line (4.4 s) |
| `check_separated.py` | as is | identical apart from timing (0.9 s) |
| `check_clusters.py` | as is | identical apart from timing (80.0 s) |
| `check_one_point.py` | as is | identical apart from timing (124.5 s); 17 certified checks true |
| `two_cluster_evidence.py` | as is | identical apart from timing (one row 76 s → 75 s, total 186.4 s) |
| `two_cluster_semicircle.py` | worker `gs_grid_max` imported unchanged from the identical copy; the 12 jobs split into two 2-process runs (`run_tcs_part.py`), since the full run needs about 1170 CPU-s | all 12 lines identical to the committed output (maximum, function index, grid point, largest ball radius); wall time 350.2 s + 274.6 s |

Every number the paper quotes matches the outputs:

- After Lemma 6.6: 0.3345, quoted as "about 0.33".
- Remark 6.10(a): 1.6912 (≤ 1.70), 1.5028 (≤ 1.503), above the switch 1.2072 (≤ 1.21) and 0.9118 (≥ 0.911).
- Remark 6.10(b):
  - n = 16: 1.2267 and 1.3943.
  - n = 256: 2.0699 and 2.0700.
  - n = 4096: 3.2456 for both L.
  - The windows [0.6667, 0.7071] and [1.6129, 2.7277]. For L = 1.24 the window lies above the switch once n ≥ 3,
    since 2n/1.24 ≥ 1.17(n+1) exactly when n ≥ 2.64.
- Section 7:
  - ‖X\*X‖ = 1.398, 1.662, 2.071, 2.404, 2.766, 3.108, 3.473. The value at n = 16 for D = 6n is 0.552, and the values
    at n = 8 for D = 3n and 4n are below 1.
  - The remainders are at most 1.1952 (≤ 1.20).
  - The nine two-cluster values. The hidden midpoint behind "1.240" is 1.2395032, so the rounding is correct.
- Table 1 and the values from version 1 are unchanged.

## D. Independent checks (`code_audit2_v2/`)

- `audit2_v2_checks.py` writes `audit2_v2_checks_output.txt` in 13.6 s, one process. It contains:
  - (1) the 39 certified decimals;
  - (2) the Lemma 6.6 stress test;
  - (3) N(δ);
  - (4) Lemma 6.9(b);
  - (5) Watson and steps (ii)–(iv);
  - (6) Lemma 6.5;
  - (7) the Theorem D bases by quadrature from the monomials, and the weight admissibility;
  - (8) Proposition 7.2 against (7.3);
  - (9) the two-cluster Gram–Schmidt at n = 32, with the cross-Gram matrix computed by quadrature instead of Bessel
    functions, at 120 and 160 digits. It reproduces 1.2465 (function 55, x = 56/4800), 1.1966 (function 50,
    x = 96/4800) and 1.1564 (function 62, x = 275/4800). Each is the maximum over the 64 functions at that point; the
    two precisions agree to 1e−117.
- `scan_g_above.py`, `scan_kappa.py`, `point_n5.py`: the R3 finding.
- `run_tcs_part.py`: the split rerun of `two_cluster_semicircle.py`.

## E. Build, metadata, author line, acknowledgment

- Fresh build in `/tmp/a2v2b_build/` from `main.tex` alone (md5 checked), with four `pdflatex -interaction=nonstopmode`
  passes, all with exit code 0.
- The log has "Output written on main.pdf (18 pages)". It has no warnings: the only match for "warning" is a package
  description line. There are no undefined references or citations, no overfull or underfull boxes, and no "Label(s)
  may have changed".
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 18 pages.
- l. 39 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and l. 5 sets `pdfauthor={Curated by Paata Ivanisvili}`.
  There is no `\address`, `\email`, `\thanks` or `\curraddr`, no "@", and no affiliation. The publisher name in the
  Watson reference is not an affiliation.
- The acknowledgment (l. 730–731, unnumbered, before the bibliography) is exactly the required acknowledgment sentence.
  It is byte-identical to the line in `d89c7c5b` and in the FINAL commit `21323c22`, which both version-1 audits
  passed. It is the only place where software is named, and this file does not repeat it.

## F. Optional suggestions

- **O1.** Abstract l. 46, "an interval whose length depends on $D/n$": the switch is at |D| = 1.17(n+1), so L is not a
  function of D/n alone. Suggest "depends on $D/(n+1)$".
- **O2.** Section 1.4 l. 129, "where the summation range stays below $\Lambda\sin\psi$": the hypothesis (6.7)
  constrains only the lower end, and q is arbitrary. Suggest "where the lower end of the summation range is at least
  $-\Lambda\sin\psi$".
- **O3.** Section 1.3 l. 122, "The switch is needed:". Suggest "The switch is needed for this construction:", since the
  support is numerical.
- **O4.** Section 1.3 l. 122: the Gram–Schmidt description is that of the proof for n ≥ 2 and D ≠ 0. For n = 1 the
  proof uses Proposition 4.10, and for D = 0, Proposition 3.1. A parenthetical "(for $n\ge2$)" would match Section 6.4.
- **O5.** "An independent proof gives $2.86$" (l. 122 and Remark 6.10(a)) and "gives the slightly smaller bound"
  (after Lemma 6.6) rest on the blind reconstruction only. They are not proved in the paper and not audited. Suggest
  "(not reproduced here)". Both are consistent with my numerics. The figure 2.86 is also what the paper's own tools
  give above the switch: Proposition 7.2 with l = 0 in place of Lemma 6.5 and step (ii) gives
  (1 + b_3·2.86)/0.82427^{1/2} × 0.641949 ≈ 2.852.
- **O6.** For the coordinator, outside the paper: `STATUS.md` says the largest ball radius in `two_cluster_semicircle.py`
  is ≤ 1.9e−261. The committed output and my rerun give 3.2e−168 (n = 256, D = 3n). The paper makes no claim about it.

## Confirmation round (version 2, revision 1)

- Checked: source commit `6489b1d1`. `main.tex` md5 `0ac9d8b1cddce863d3d1eb849e22dcd2` (the committed file is
  identical). The working-tree `main.pdf` md5 is `4d49af7d1448479df3af4734e648260a`; it was checked at the start and
  end and was not diffed or processed. I also read the record "Version 2, revision 1" in `REVISIONS.md`.
- Only the text diff `git diff 38c63e0f 6489b1d1 -- paper/bounded-onb-exponentials/main.tex` was used: 7 insertions
  and 7 deletions, 774 lines before and after.
- Changed lines: l. 46, 122, 627, 633, 662, 664 and 728. Every other line is byte-identical.
- For each changed line, I applied exactly the substitutions listed below to the old line and obtained the new line.
  So nothing else changed. In particular the author line, the metadata and the acknowledgment line are untouched.

### Verdict: **PASS**

**R1** (l. 664, Remark 6.10(b)): resolved. My new text is present verbatim:

> With one fixed semicircle weight $W_L$ the last Gram--Schmidt function $g$ is, numerically, not uniformly bounded (we do not prove this): in part~(6), the maximum of

The old sentence is gone, and the remark reads correctly in context.

**R2** (l. 46 abstract and l. 122 §1.3): resolved. Both new texts are present verbatim:

- (a) "we construct a basis, bounded on the interval, of the orthogonal complement of the first cluster in the span of
  both clusters, but …"
- (b) "the same estimate gives a basis, bounded by $4.6$ on $I$, of the orthogonal complement of the first cluster in the
  span of both clusters, for the semicircle weight on $3I$ (Proposition~\ref{prop:remainders})"

The phrase "basis of the second cluster that is orthogonal to the first" no longer occurs anywhere. Both statements now
agree with l. 685 and with Proposition 7.2.

**R3** (l. 662, Remark 6.10(a)): resolved. The new text "for $n\in\{2,3,4,8,16,64,256,1024\}$ and grids of $D$" is
present verbatim. With this scope, every figure in the sentence matches part (5) of `check_one_point.py`: 1.6912 ≤ 1.70,
1.5028 ≤ 1.503, 1.2072 ≤ 1.21 and 0.9118 ≥ 0.911.

**R4** (l. 728, last sentence of Section 7): resolved by the other auditor's wording, which is accurate. Taking its
three clauses in turn:

1. "for $D<1.56n$ we have no bound for the remainders that is uniform in $D/n$". This is true. As D/n decreases to √2,
   the admissible δ tends to 0 and a(δ) tends to ∞, and below √2·n the case l = n − 1 is not covered (clause 3).
2. "for $\sqrt2\,n<D<1.56n$ the first assertion of Proposition~\ref{prop:remainders}, with a smaller $\delta$, gives a
   bound that depends on $D/n$". This is true. Every δ with 0 < δ ≤ φ_0 − arcsin(4n/(3D)) satisfies
   Λ sin(φ_0 − δ) ≥ 2n ≥ n + l + 1 for all l < n, and such δ exist exactly when 4n/(3D) < sin φ_0 = 2√2/3, that is,
   when D > √2·n. The bound b_3(1 + a(δ)) is 4.79 at D = 1.5n and 5.25 at D = 1.45n, uniformly in n.
   - Remark, not an error: for 1.5544n ≤ D < 1.56n even δ = 0.2 still works, since sin(φ_0 − 0.2) = 0.857793 ≥ 4n/(3D).
     A smaller δ works too, because the hypothesis only gets weaker as δ decreases, so "with a smaller δ" is not false there.
3. "for $D\le\sqrt2\,n$ it gives none for $l=n-1$". This is true. Since 0 < φ_0 − δ < φ_0 < π/2, we have
   sin(φ_0 − δ) < sin φ_0 = 2√2/3 for every admissible δ ∈ (0, φ_0). So
   Λ sin(φ_0 − δ) < (3D/2)(2√2/3) = √2·D ≤ 2n = n + l + 1 at l = n − 1, and the hypothesis fails for every δ. The same
   holds at D = √2·n, by the strict inequality.
   - The clause correctly restricts itself to l = n − 1. For smaller l the hypothesis can still hold below √2·n: it
     holds when √2·D > n + l + 1.

The inconsistency with Proposition 7.2 is removed.

**Other changes:**

- l. 122: "The switch appears to be needed:" replaces "The switch is needed:". It introduces no error, and it agrees
  with my optional suggestion O3.
- l. 627: "$r:=r_\theta=0.4296559\ldots$" replaces "$r:=r_\theta<0.42966$". The value is right: r_θ = 0.42965595896…
  (certified with `mpmath.iv`, 50 digits), so "0.4296559…" is a correct truncation. Lemma 6.9(b) gives the ratio bound
  ≤ r_θ exactly as now stated.
- l. 633: "$\Bigr)=3.709798\ldots<3.7098$". With r = r_θ exactly, b_{1.24}(1/(1−r) + r/(3(1−r)²)) = 3.70979895751…
  (certified). So "3.709798…" is a correct truncation and < 3.7098 holds.
  - No stale decimal remains: 0.42966 no longer occurs, and the later uses of 3.7098 (l. 635 and l. 637) are
    unchanged and correct.

**Build:**

- A fresh copy of `main.tex` alone (md5 checked) was built in `/tmp/a2v2c_build/` with four
  `pdflatex -interaction=nonstopmode` passes, all with exit code 0.
- The log has "Output written on main.pdf (18 pages)". There are no warnings, undefined references or citations, no
  overfull or underfull boxes, and no "Label(s) may have changed".
- The label numbers are unchanged: Theorem D, Lemma 6.6, Lemma 6.9, Remark 6.10, Problem 2, Proposition 7.2, (7.3) and
  Table 1 are on pp. 3, 13, 14, 15, 15, 16, 16 and 17.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 18 pages.

No required fixes remain.
