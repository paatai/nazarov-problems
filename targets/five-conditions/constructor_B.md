# constructor_B — five-conditions (P011-Q2), round 2

Mechanism (different from constructor A's spine weights): a potential-theoretic / Bellman-function reformulation in which
only the product s = ⟨v⟩⟨w⟩, the relative jumps (x, y) and the Lebesgue potential X̄ of the T_0-charge enter; three exact
one-step identities along the w-random walk; one explicit Bellman function Ψ(s, X̄) = s − X̄/2 + X̄²/(4s).

**Headline.** (N2) is FALSE: the implication holds. In fact (1.1) and (T0-1) alone imply (1.2):

> **Theorem 1 [proved].** If (1.1) holds with constant Q and (T0-1) holds with constant T, then (1.2) holds with constant
> (16/3)Q + 3T. Symmetrically (v ↔ w), (1.1) with Q and (T0-2) with T' give (1.3) with constant (16/3)Q + 3T'.

Consequently the five conditions of NTV are **not independent**; the list reduces to (1.1), (T0-1), (T0-2), and these three
are mutually independent (by constructor A's examples). (N3) remains open; Section 3 reduces it.

Status of this file: final for round 2. Sections 0–1 prove Theorem 1 (settles (N2)); Section 2 updates the table;
Sections 3–6 reduce (N3) (exact identities, two sufficient conditions, necessary features of a witness, failed designs,
numerics). (N3) remains open.

---------------------------------------------------------------------------------------------------------------------------

## 0. Notation and normalized forms

Notation of NOTE.md §2. For I ∈ 𝒟 with left/right halves I_-, I_+ put a = ⟨v⟩_I, b = ⟨w⟩_I, s = s_I = ab, and define
x = x_I, y = y_I by

  ⟨v⟩_{I_-} = a(1+x), ⟨v⟩_{I_+} = a(1−x), ⟨w⟩_{I_-} = b(1+y), ⟨w⟩_{I_+} = b(1−y).

So Δ_I v = 2ax, Δ_I w = 2by, and |x|, |y| < 1 because all averages are positive. The children's products are
s_{I_-} = s(1+x)(1+y), s_{I_+} = s(1−x)(1−y). Further:

- X(I) := Σ_{I'⊆I} |Δ_{I'}v||Δ_{I'}w||I'| = Σ_{I'⊆I} 4|x_{I'}y_{I'}| s_{I'}|I'| ∈ [0,∞],  X̄(I) := X(I)/|I|;
  recursion X̄(I) = 4|xy|s + (X̄(I_-) + X̄(I_+))/2.
- m = m_I := (X̄(I_-) + X̄(I_+))/2; if m > 0 define d = d_I ∈ [−1,1] by X̄(I_-) = m(1+d), X̄(I_+) = m(1−d); if m = 0 put d = 0.
- ℓ = ℓ_I := 4|xy|(4|xy|s + X̄(I_-) + X̄(I_+)) = 16x²y²s + 8|xy|m  (the "T0-charge").
- G = G(I) := X̄(I)²/s_I;  D = D_I := (m²/s)(d−x)²/(1−x²) ≥ 0;  D' = D'_I := (m²/s)(d−y)²/(1−y²) ≥ 0.
- w-walk: from I go to I_- with probability w(I_-)/w(I) = (1+y)/2 and to I_+ with probability (1−y)/2. (In all formulas
  below, Σ_± pairs the probability (1±y)/2 with the half whose averages are a(1±x), b(1±y): sign + ↔ I_-, sign − ↔ I_+.)
  For I ⊆ J, π_w(J→I) := w(I)/w(J) (the probability
  that the w-walk started at J visits I). For a function Φ on 𝒟: E_w[Φ(child) | I] := Σ_± (w(I_±)/w(I)) Φ(I_±).
  The v-walk, π_v, E_v are defined the same way with v.

### Lemma 0 (normalized forms) [proved]
For every J ∈ 𝒟 (sums of nonnegative terms, values in [0,∞]):
(a) LHS(1.2)(J)/⟨w⟩_J = Σ_{I⊆J} π_w(J→I)·4y_I²s_I;   LHS(1.3)(J)/⟨v⟩_J = Σ_{I⊆J} π_v(J→I)·4x_I²s_I.
(b) LHS(T0-1)(J)/⟨w⟩_J = Σ_{I⊆J} π_w(J→I) ℓ_I;   LHS(T0-2)(J)/⟨v⟩_J = Σ_{I⊆J} π_v(J→I) ℓ_I.
(c) G(J) = X̄(J)²/s_J ≤ LHS(T0-1)(J)/⟨w⟩_J and G(J) ≤ LHS(T0-2)(J)/⟨v⟩_J.

Proof. (a) (Δ_I w)²⟨v⟩_I|I| = 4y²b²a|I| = 4y²s_I·w(I), and w(I)/(|J|⟨w⟩_J) = π_w(J→I). Same for (1.3).
(b) f_I := |I|^{-1}⟨w⟩_Iα_I = |Δ_Iv||Δ_Iw|/⟨v⟩_I = 4|x_Iy_I|b_I and F_J := Σ_{I⊆J} f_Iχ_I. Two dyadic intervals are nested or
disjoint, so ∫_J F_J² v = Σ_I f_I² v(I) + 2Σ_I f_I Σ_{I'⊊I} f_{I'} v(I'). Since f_{I'}v(I') = 4|x'y'|s'|I'|, the inner sum is
X(I) − 4|x_Iy_I|s_I|I|. Hence ∫_J F_J²v = Σ_{I⊆J} f_I(2X(I) − 4|x_Iy_I|s_I|I|) = Σ_{I⊆J} 4|x_Iy_I| b_I|I|(2X̄(I) − 4|x_Iy_I|s_I)
= Σ_{I⊆J} w(I) ℓ_I, because 2X̄(I) − 4|xy|s = 4|xy|s + X̄(I_-) + X̄(I_+). Divide by w(J) = |J|⟨w⟩_J. (This is constructor A's
Lemma 1.1 rewritten.) (T0-2): g_I = 4|x_Iy_I|a_I, and the same computation gives Σ v(I)ℓ_I.
(c) ∫_J F_J v = Σ_{I⊆J} f_I v(I) = X(J). By Cauchy–Schwarz X(J)² ≤ (∫_J F_J² v)·v(J) = [LHS(T0-1)(J)/⟨w⟩_J]·w(J)v(J)
= [LHS(T0-1)(J)/⟨w⟩_J]·s_J|J|². Divide by |J|²s_J. Same with G_J = Σ g_Iχ_I and ∫_J G_J w = X(J). ∎

Remark (readings ⊆ / ⊊). The paper writes I ⊂ J in (T0-1),(T0-2). Under (1.1) the two readings are equivalent: the
term I = J contributes f_J²v(J) = 16x²y²s_J w(J) ≤ 16Q w(J), so (T0-1) with ⊊ and constant T' implies (T0-1) with ⊆ and
constant 2T' + 32Q (by (A+B)² ≤ 2A² + 2B²); similarly for (1.2) the term I = J is 4y²s_J ≤ 4Q. All conclusions below are
stated for the ⊆ reading and hence also hold for ⊊ (LHS only decreases).

## 1. Theorem 1: (1.1) + (T0-1) ⇒ (1.2)

### Lemma 1 (three exact one-step identities) [proved]
For every I with X̄(I_±) < ∞:
 (i)   E_w[s(child) | I] − s = s(y² + 2xy);
 (ii)  E_w[X̄(child) | I] − X̄(I) = y m d − 4|xy| s;
 (iii) E_w[G(child) | I] − G(I) = D − ℓ;   and (mirror) E_v[G(child) | I] − G(I) = D' − ℓ.

Proof. (i) Σ_±((1±y)/2)s(1±x)(1±y) = (s/2)[(1+y)²(1+x) + (1−y)²(1−x)] = (s/2)(2 + 2y² + 4xy).
(ii) ((1+y)/2)m(1+d) + ((1−y)/2)m(1−d) = m(1 + yd), and X̄(I) = m + 4|xy|s.
(iii) ((1+y)/2)·m²(1+d)²/(s(1+x)(1+y)) + ((1−y)/2)·m²(1−d)²/(s(1−x)(1−y)) = (m²/(2s))[(1+d)²/(1+x) + (1−d)²/(1−x)]
= (m²/(2s))(2 + 2d² − 4dx)/(1−x²) = (m²/s)[1 + (d−x)²/(1−x²)]  (note 1 + d² − 2dx − (1−x²) = (d−x)²).
On the other hand G(I) = (m + 4|xy|s)²/s = m²/s + 8|xy|m + 16x²y²s = m²/s + ℓ. Subtract. If m = 0 both children have X̄ = 0,
E_w[G(child)] = 0, G(I) = 16x²y²s = ℓ and D = 0, so (iii) holds. The mirror identity is the same computation with
(1±x)/2 in place of (1±y)/2 (the y-dependence cancels the other way). ∎

### Theorem 1 [proved]
Let sup_{I∈𝒟} s_I ≤ Q and Σ_{I⊆J} π_w(J→I)ℓ_I ≤ T for all J ∈ 𝒟 (i.e. (1.1) with constant Q, (T0-1) with constant T).
Then for all J ∈ 𝒟:  |J|^{-1} Σ_{I⊆J} |Δ_I w|²⟨v⟩_I|I| ≤ ((16/3)Q + 3T)⟨w⟩_J.

Proof. By Lemma 0(c), G(I) ≤ T for every I; in particular X̄(I) ≤ √(TQ) < ∞, so Lemma 1 applies everywhere. Put

  Ψ := s − X̄/2 + G/4 = (3/4)s + (X̄ − s)²/(4s).

Then 0 ≤ Ψ ≤ s + G/4 ≤ Q + T/4.

Step inequality: E_w[Ψ(child) | I] − Ψ(I) ≥ (3/4)y²s − (5/16)ℓ.  Indeed by Lemma 1,
 E_w[Ψ(child)] − Ψ = s(y² + 2xy) − ½(ymd − 4|xy|s) + ¼(D − ℓ) = y²s + 2s(xy + |xy|) − ½ymd + D/4 − ℓ/4.
Here xy + |xy| ≥ 0, and −½ymd = −½ym(d−x) − ½xym ≥ −½|y|m|d−x| − ½|xy|m. By the AM–GM inequality
 ½|y|m|d−x| = ½·[|y|(s(1−x²))^{1/2}]·[m|d−x|(s(1−x²))^{−1/2}] ≤ ¼y²s(1−x²) + ¼D,
and ½|xy|m ≤ ℓ/16 since ℓ ≥ 8|xy|m. Hence E_w[Ψ(child)] − Ψ ≥ y²s − ¼y²s(1−x²) − ℓ/16 − ℓ/4 ≥ ¾y²s − (5/16)ℓ.

Summation: fix J and N ≥ 1; let 𝒟_k(J) be the dyadic subintervals of J of length 2^{−k}|J|. Since π_w(J→I_±) =
π_w(J→I)·w(I_±)/w(I), multiplying the step inequality by π_w(J→I) and summing over I ∈ 𝒟_k(J), k < N, telescopes
(all quantities finite, 0 ≤ Ψ ≤ Q + T/4):
 ¾ Σ_{k<N} Σ_{I∈𝒟_k(J)} π_w(J→I) y_I²s_I ≤ Σ_{I∈𝒟_N(J)} π_w(J→I)Ψ(I) − Ψ(J) + (5/16) Σ_{k<N}Σ_{I∈𝒟_k(J)} π_w(J→I)ℓ_I
  ≤ (Q + T/4) − 0 + (5/16)T = Q + (9/16)T.
Multiply by 16/3: Σ_{k<N}Σ π_w(J→I)·4y_I²s_I ≤ (16/3)Q + 3T. Let N → ∞ and use Lemma 0(a). ∎

### Corollary 2 [proved]
(a) (1.1) + (T0-2) ⇒ (1.3) with constant (16/3)Q + 3T' (apply Theorem 1 to (w, v); the five conditions are permuted by
v ↔ w as in NOTE §2).
(b) (N2) fails in both orientations: {(1.1),(1.3),(T0-1),(T0-2)} ⇒ (1.2) and {(1.1),(1.2),(T0-1),(T0-2)} ⇒ (1.3).
**The five conditions are not independent.**
(c) In Theorems 0.2/0.3 of NTV the list can be shortened: sup_σ‖T_σ‖_{L²(w^{-1})→L²(v)} < ∞ ⟺ (1.1) + (T0-1) + (T0-2)
⟺ (1.1) + [T_0 bounded L²(w^{-1})→L²(v)] (the last by Thm 0.3). [proved, given NTV Thms 0.2, 0.3]
(d) The three remaining conditions (1.1), (T0-1), (T0-2) are mutually independent: (T0-1)+(T0-2) ⇏ (1.1) (constructor A,
Thm 2.1: there (1.2),(1.3),(T0-1),(T0-2) hold and (1.1) fails); (1.1)+(T0-2) ⇏ (T0-1) (constructor A, Prop. 4.1 + gluing
Lemma 3.1: (1.1),(1.3),(T0-2) hold, (1.2),(T0-1) fail) and the mirror (1.1)+(T0-1) ⇏ (T0-2). [proved, relying on
constructor A's C1, C2, C5, which are tagged proved in NOTE.md]

Sanity checks. [numerical, exact rational arithmetic] code_B/verify_identities.py checks Lemma 1 (i)–(iii), the step
inequality, Lemma 0(c) and Theorem 1 at every node of 630 random trees (depth ≤ 6, three random families including
heavy-tailed anticorrelated and sparse-spike weights), with all potentials also cross-checked against code_A/dyadic.py;
code_B/brute.py checks that the potentials of code_B/tree.py equal the five left-hand sides computed directly from the
definitions (75 random trees). All checks pass with exact equality / inequality. Largest observed ratio
sup(1.2) / ((16/3)Q + 3T): 0.565. Adversarial local optimisation of the same ratio (code_B/opt_xy.py, target TH1, float,
depths 3–9) climbs to 0.695, 0.744, 0.769, 0.782, 0.788, 0.791, 0.792 and saturates; the maximisers are exact w-spines
with v almost constant, where the sharp constant is 4Q (constructor A, Cor. 1.4), i.e. ratio → 3/4, plus a small gain from
the last generation. So the constant (16/3)Q + 3T is within a factor ≈ 1.3 of optimal on these configurations.
Consistency with known data: constructor A's spine blocks (Prop. 4.1) have (1.2) ≈ 8/η and (T0-1) ≳ 0.3/η — both fail
together, as Theorem 1 requires; the exact-spine bound (1.2) ≤ 8Q + 12(T0-1) of constructor A §5.5(a) is a special case
(with other constants); A's numerical plateau (1.2)/max(others) ≈ 5.56 is consistent with a bounded ratio.

Where the earlier heuristics went wrong: constructor A §5.4 expected that the (1.2)-mass could hide from (T0-1) at
intervals with small Lebesgue-future activity X̄ ≪ s. Lemma 1(ii) shows that the only way the w-walk can see more activity
than the Lebesgue potential X̄ predicts is through the covariation term ymd, and Lemma 1(iii) shows that (T0-1) pays for
(d − x)², which by AM–GM pays for ym(d − x) against y²s; the remaining part xym is directly a part of ℓ.

---------------------------------------------------------------------------------------------------------------------------

## 2. The table after Theorem 1

"Fail-set" F = set of conditions a pair violates (constructor A §6). Realisable fail-sets are closed under unions (A's
gluing Lemma 3.1).

**Excluded fail-sets [proved].** By Theorem 1 and Corollary 2(a): if (1.1) ∉ F, then (1.2) ∈ F ⇒ (T0-1) ∈ F and
(1.3) ∈ F ⇒ (T0-2) ∈ F. This excludes 7 of the 16 fail-sets not containing (1.1):
{1.2}, {1.3}, {1.2,1.3}, {1.2,T0-2}, {1.3,T0-1}, {1.2,1.3,T0-1}, {1.2,1.3,T0-2}.

| fail-set, (1.1) true | status |
|---|---|
| ∅ | realised (v = w = 1) |
| {1.2, T0-1} | realised (constructor A, Prop. 4.1 + Lemma 3.1) |
| {1.3, T0-2} | realised (mirror) |
| {1.2, 1.3, T0-1, T0-2} | realised (union) |
| {T0-1} ; {T0-2} | open — each is exactly (N3) (resp. its mirror), see §3 |
| {T0-1, T0-2} | open — would follow from (N3) + mirror by union |
| {1.2, T0-1, T0-2} ; {1.3, T0-1, T0-2} | open — would follow from (N3) by union with A's blocks |

With (1.1) ∈ F, constructor A realises {1.1}, {1.1,1.2,T0-1}, {1.1,1.3,T0-2} and all five; the other 12 are open
(Theorem 1 uses (1.1) and says nothing there). Total: 8 of 32 fail-sets realised, 7 impossible, 17 open.
"(1.1)+(1.2)+(1.3) ⇏ T_0 bounded" (A's (M3')) holds iff one of {T0-1}, {T0-2}, {T0-1,T0-2} is realised (Cor. 2(c)).
P011 l. 504 asserts that (1.1)–(1.3) are "in general" not sufficient for sup_σ‖T_σ‖ < ∞; if that remark is correct, one of
these three cells is realised [conditional on that remark, which P011 does not prove and we did not check].

Answer to P011 §10, item 2 ("whether the 5 conditions … are independent. This is most probably so"): **no** — (1.2)
follows from (1.1)+(T0-1) and (1.3) from (1.1)+(T0-2) [proved, Theorem 1]; the independent core is (1.1), (T0-1), (T0-2)
[proved, Cor. 2(d)]. What remains of the question is (N3), the Sawyer-type asymmetry of T_0 inside the class
(1.1)+(1.2)+(1.3).

---------------------------------------------------------------------------------------------------------------------------

## 3. (N3): exact reductions and necessary features of a witness

**Reduction [proved].** By Corollary 2(a), (1.3) follows from (1.1)+(T0-2). Hence
(N3) ⟺ {(1.1), (1.2), (T0-2)} ⇏ (T0-1).

Notation. τ₁(I) := LHS(T0-1)(I)/⟨w⟩_I = Σ_{I'⊆I} π_w(I→I')ℓ_{I'}, τ₂(I) := LHS(T0-2)(I)/⟨v⟩_I = Σ_{I'⊆I} π_v(I→I')ℓ_{I'}
(Lemma 0(b)), P2(I) := LHS(1.2)(I)/⟨w⟩_I. For a function f on 𝒟 put Δf(I) := f(I_-) − f(I_+). Then for every I

  (3.0)  E_w[f(child) | I] − E_v[f(child) | I] = ((y−x)/2)·Δf(I).

Truncation. Fix J and N ≥ 1. For I ∈ 𝒟_k(J), k ≤ N, let τ₂^N(I) be the sum defining τ₂(I) restricted to I' ∈ 𝒟_j(J),
j < N. Then τ₂^N = 0 on 𝒟_N(J), 0 ≤ τ₂^N ≤ τ₂, and τ₂^N(I) = ℓ_I + E_v[τ₂^N(child) | I] for k < N; likewise τ₁^N, and
τ₁^N(J) ↑ τ₁(J) as N → ∞. Write E_N[φ] := Σ_{k<N} Σ_{I∈𝒟_k(J)} π_w(J→I) φ_I.

### Lemma 3.1 (exact reductions) [proved]
Let γ_I := ((y_I − x_I)/2)·Δτ₂^N(I). Then
 (a) τ₁^N(J) = τ₂^N(J) + E_N[γ];
 (b) if X̄ < ∞ on 𝒟: τ₁^N(J) = G(J) − Σ_{I∈𝒟_N(J)} π_w(J→I)G(I) + E_N[D], and
     τ₂^N(J) = G(J) − Σ_{I∈𝒟_N(J)} π_v(J→I)G(I) + Σ_{k<N} Σ_{I∈𝒟_k(J)} π_v(J→I)D'_I.

Proof. (a) By (3.0) and the recursion for τ₂^N, ℓ_I = τ₂^N(I) − E_w[τ₂^N(child) | I] + γ_I for I ∈ 𝒟_k(J), k < N. Multiply
by π_w(J→I) and sum over k < N: since π_w(J→I_±) = π_w(J→I)·w(I_±)/w(I), the first two terms telescope to
τ₂^N(J) − Σ_{I∈𝒟_N(J)} π_w(J→I)τ₂^N(I) = τ₂^N(J). (b) Sum Lemma 1(iii) in the same way. ∎

So (T0-1) and (T0-2) differ exactly by the w-walk sum of the covariation γ between the bias y − x of the two walks and the
jump of the (T0-2)-potential. An (N3) witness must make E_N[γ] unbounded while 0 ≤ τ₂ ≤ T'.

### Proposition 3.2 (relative A_∞ makes the two T_0 tests equivalent) [proved]
Let (T0-2) hold with constant T' and V := sup_J Σ_{I⊆J} π_w(J→I)(y_I − x_I)²/(1 − y_I²) < ∞. Then (T0-1) holds with
constant T'(1 + √(2V) + 4V). (Neither (1.1) nor (1.2) is used.)

Proof. Fix J, N and write τ := τ₂^N, A := E_N[|γ|], S := E_N[(1−y²)(Δτ)²/4]; note E_N[(y−x)²/(1−y²)] ≤ V.
(1) By Lemma 3.1(a), E_N[ℓ] = τ₁^N(J) ≤ T' + A.
(2) At I ∈ 𝒟_k(J), k < N, put β := τ(I) − E_w[τ(child) | I] = ℓ_I − γ_I. Under the w-walk, τ(child) takes the values
τ(I_-), τ(I_+) with probabilities (1+y)/2, (1−y)/2, so its variance is ((1−y²)/4)(Δτ)² and
  E_w[τ(child)² | I] − τ(I)² = ((1−y²)/4)(Δτ)² − β·(τ(I) + E_w[τ(child) | I]).
Multiplying by π_w(J→I) and telescoping (τ = 0 on 𝒟_N(J)):
  S = −τ(J)² + E_N[β·(τ + E_wτ(child))] ≤ 2T'·E_N[max(β,0)] ≤ 2T'(E_N[ℓ] + A) ≤ 2T'(T' + 2A),
because 0 ≤ τ + E_wτ(child) ≤ 2T' and max(β,0) ≤ ℓ + |γ|.
(3) By Cauchy–Schwarz, A = E_N[(|y−x|/√(1−y²))·(√(1−y²)|Δτ|/2)] ≤ √(V·S) ≤ √(V(2T'² + 4T'A)). Hence
A² − 4VT'A − 2VT'² ≤ 0, i.e. A ≤ 2VT' + √(4V²T'² + 2VT'²) ≤ (4V + √(2V))T'.
By (1), τ₁^N(J) ≤ T'(1 + √(2V) + 4V); let N → ∞. ∎

Meaning of V. For u := dv/dw one has ⟨u⟩^w_I := v(I)/w(I) = a/b, and the relative jumps of I ↦ ⟨u⟩^w_I to the halves
I_-, I_+ are (x−y)/(1+y) and −(x−y)/(1−y), with w-variance (x−y)²/(1−y²). So V is the Fefferman–Kenig–Pipher/Buckley
square sum of u with respect to the measure w ("v ∈ A_∞(w)" in summation form), and V = ∞ means that the v-walk and the
w-walk become singular along w-typical paths. Compare P011 Thm 3.2 (w ∈ A_∞(v), both weights doubling ⇒ [T_0 bounded ⟺
(1.1)]): Proposition 3.2 is a different statement (no doubling; it concludes (T0-2) ⇒ (T0-1)) and is not a consequence
of it.

### Proposition 3.3 (Cauchy–Schwarz bounds for (T0-1)) [proved]
Let (T0-2) hold with constant T'. For J ∈ 𝒟 put
  Γ(J) := Σ_{I⊆J} π_w(J→I) G(I),  M(J) := Σ_{I⊆J} π_w(J→I) x_I² m_I²/s_I,  K(J) := Σ_{I⊆J} π_w(J→I)·4x_I²
(K(J) is constructor A's K_{v|w} at J). Then
 (i)   τ₁(J) ≤ 4√(P2(J)·Γ(J));
 (ii)  τ₁(J) ≤ 4P2(J) + 4√(P2(J)·M(J));
 (iii) τ₁(J) ≤ 2√(T'·K(J)·P2(J));
and M(J) ≤ min(Γ(J), T'K(J)/4).

Proof. From ℓ = 16x²y²s + 8|xy|m and X̄ = m + 4|xy|s we get ℓ ≤ 8|xy|X̄ ≤ 8|y|X̄. (i) Cauchy–Schwarz for the measure
π_w(J→·) on {I ⊆ J}: Σ π_w·8|y|X̄ ≤ 8(Σ π_w y²s)^{1/2}(Σ π_w X̄²/s)^{1/2} = 4P2^{1/2}Γ^{1/2}. (ii) 16x²y²s ≤ 4·(4y²s),
and Σ π_w 8|xy|m ≤ 8(Σ π_w y²s)^{1/2}(Σ π_w x²m²/s)^{1/2} = 4P2^{1/2}M^{1/2}. (iii) Lemma 0(c) for (T0-2) at I gives
X̄(I) ≤ (T's_I)^{1/2}, so ℓ ≤ 8T'^{1/2}|x||y|s^{1/2}, and Cauchy–Schwarz gives 8T'^{1/2}(K/4)^{1/2}(P2/4)^{1/2}.
Finally m ≤ X̄ gives m²/s ≤ G ≤ T', so x²m²/s ≤ G and x²m²/s ≤ T'x². ∎

(iii) is constructor A's Lemma 5.2 without its hypothesis (P011 Lemma 3.3): in the (N3) setting, (T0-2) itself gives
X̄ ≤ √(T's) (Lemma 0(c)).

### Corollary 3.4 (necessary features of an (N3) witness) [proved]
If (1.1), (1.2), (T0-2) hold and (T0-1) fails, then sup_J M(J) = ∞ (hence sup_J K(J) = ∞ and sup_J Γ(J) = ∞) and V = ∞.
Quantitatively: M(J) ≥ τ₁(J)²/(64·P2(J)) at every J with τ₁(J) ≥ 8P2(J), and V ≥ (τ₁(J)/T' − 3/2)/5 for every J
(from τ₁/T' ≤ 1 + √(2V) + 4V and √(2V) ≤ ½ + V).
In words: the w-walk must pass, an unbounded expected number of times, through intervals where v oscillates (|x| bounded
below) and where the Lebesgue potential of the T_0-charge below is of maximal order (m²/s comparable with T'); and the
v-walk and the w-walk must become singular along w-typical paths. In particular constructor A's necessary condition
"K_{v|w} = ∞" for (N3) [conditional there] is now unconditional.
Proof. Proposition 3.3(ii) (with τ₁ − 4P2 ≥ τ₁/2) and Proposition 3.2. ∎

### Remark 3.5 (why the Theorem 1 method does not extend) [identity proved; conclusion heuristic]
At a "free" interval (y_I = 0) one has ℓ_I = 0 and no (1.2)-charge, yet γ_I = −(x_I/2)Δτ₂(I) can be as large as
|x_I|T'/2 in absolute value: no inequality at a single node controls γ by the charges of (1.2), (T0-1), (T0-2) at that
node, so a proof of the implication must be global. At free intervals the product makes the w-martingale step
s → s(1±x), with E_w[log(s(child)/s)] = ½log(1−x²) < 0, and there is no positive lower bound on s. A function Φ(s, X̄, τ₂)
whose w-drift absorbs |x||Δτ₂|/2 at every free node would have to be concave with |∂_s²Φ|·s² bounded below on (0, Q],
hence unbounded. [heuristic — we did not formalise this]

---------------------------------------------------------------------------------------------------------------------------

## 4. Designs tried for an (N3) witness [heuristic; all failed]

These are budget computations, not proofs.
(a) Single lineage. The w-walk follows one lineage and leaves it with probability η/2 per generation into "v-territory"
that carries the (T0-2)-charge. The separating interval has |y| ≥ 1 − η and its v-heavy half has product ≈ 2ηs, so by
Lemma 0(c) the charge of one generation is ≲ 8m ≲ 4√(2T'ηs). Over ≈ 2/η generations, τ₁ ≲ 8√(2T's/η), while
P2 ≳ (2/η)·4s. Hence τ₁ ≲ 4√(T'·P2) ≤ 2(T' + P2): bounded. (This is Proposition 3.3(iii) with K ≈ 1/η.)
(b) Chains of free intervals. A finite chain of free intervals (y = 0, x = 1 − δ) along the v-heavy halves, ending in
an inactive interval, with the next generation placed in the v-light halves. The w-walk reaches the next generation with
probability 1 − 2^{−n} (n = chain length), the v-walk only with probability ≈ nδ/2, so by Lemma 3.1(a) the w-walk gains
≈ τ₂(next generation) per generation. But each passage multiplies the product s by ≈ δ, the charges of the next
generation are ≲ 8|xy|√(T's) (Lemma 0(c)), and raising s again along w-typical paths costs (1.2)-charge of order s per
generation (E_w[log(s(child)/s)] ≤ (1+y)log(1+y) + (1−y)log(1−y) ≈ y², with equality iff x = y). Keeping charges of order
√(T's) also needs X̄ ≈ √(T's), i.e. v-territory below each generation, which brings back the trade-off of (a). The best
balance we found was again τ₁ ≲ C(√(T'·P2) + T').
(c) Finite-state self-similar designs. An infinite chain of identical free intervals gives Δτ₂ = 0 (the v-walk leaves
the chain almost surely, so both halves have the same (T0-2)-potential), so the gain in (b) needs finite chains, i.e. an
unbounded state (generation counter, current scale of s). No finite-state design we tried gave unbounded ratios.

---------------------------------------------------------------------------------------------------------------------------

## 5. Numerical evidence [numerical]

code_B/opt_xy.py: float64, autograd gradients, L-BFGS-B over the relative jumps (x_I, y_I) = 0.999999·tanh(θ) of a full
depth-N tree with s_root = 1, smoothed maximum (log-sum-exp, β up to 300), warm starts from depth N−1; the reported ratio
is recomputed with exact maxima. Objective: τ₁(root) divided by the maximum over all nodes of
- N3: {s, P2, P3, τ₂};  N3w: {s, P2, τ₂} (equivalent up to constants by Cor. 2(a));
- M3': {s, P2, P3} ((T0-2) dropped; A's (M3'));  W12: {s, P2}.

| depth N | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N3 | 2.50 | 3.00 | 3.45 | 4.20 | 4.25 | 4.82 | 4.91 | 5.21 | | | |
| N3w | | | | 4.20 | 4.32 | 4.82 | 4.91 | 5.21 | 6.04 | 6.04 | 6.40 |
| M3' | 9.33 | 10.59 | 11.58 | 13.59 | 13.59 | 15.98 | 16.38 | 17.09 | | | |
| W12 | 11.92 | 12.81 | 15.77 | 20.68 | 22.71 | 25.39 | 25.39 | 25.38 | 26.04 | 28.77 | |

Structure of the optima (code_B/inspect_opt.py). The N3/N3w optima are exact w-spines (|y| at the parametrisation bound
at every interval of the w-path), with s oscillating in [0.8, 8.4] along the spine; this is the regime where constructor A
proved (T0-1) ≤ 16·(1.2) (A §5.5(a)), and the growth is consistent with saturation below that bound. The (1.3)-constraint
is never active (P3 ≤ 6.6 while P2 ≈ τ₂ ≈ 16–18 at the optima; N3 and N3w differ only at N = 7, by optimizer variance),
as Cor. 2(a) leads one to expect. The W12 optima are v-spine-like with large P3 and τ₂ (A proved
(T0-1) ≤ 256Q on v-spines). Interpretation: no growth mechanism is visible at depth ≤ 13. Local optimisation over full
trees cannot reach the multiscale states that Cor. 3.4 requires (V = ∞ needs unboundedly many generations of walk
separation). Evidence only.

Exact checks of Section 3 [numerical, exact rational arithmetic]: code_B/verify_N3.py checks Lemma 3.1(a),(b) and
Proposition 3.3(i)–(iii) at every node, and Proposition 3.2 at the supremum, on 474 random trees (depth ≤ 6, three
families). All pass; the largest ratio sup τ₁ / [T'(1 + √(2V) + 4V)] among trees with V > 0 is 0.986.

---------------------------------------------------------------------------------------------------------------------------

## 6. Status and the remaining gap

- (N2): **settled — the implication holds** [proved, Theorem 1]: C_{1.2} ≤ (16/3)C_{1.1} + 3C_{T0-1}, and the mirror
  C_{1.3} ≤ (16/3)C_{1.1} + 3C_{T0-2}. The five conditions are not independent; (1.1), (T0-1), (T0-2) are [proved, Cor. 2].
- (N3): **open.** Proved: (N3) ⟺ {(1.1),(1.2),(T0-2)} ⇏ (T0-1) (Cor. 2(a)); τ₁ = τ₂ + E_w Σγ exactly (Lemma 3.1);
  (T0-2) + [V < ∞] ⇒ (T0-1) (Prop. 3.2); τ₁ ≤ 4P2 + 4√(P2·M) and τ₁ ≤ 2√(T'·K·P2) under (T0-2) (Prop. 3.3); a witness
  needs M = K = Γ = V = ∞ (Cor. 3.4).
- Smallest missing statements.
  (N3-yes) Under (1.1), (1.2), (T0-2): sup_J Σ_{I⊆J} π_w(J→I) x_I²m_I²/s_I < ∞. By Prop. 3.3(ii) this would give (T0-1),
  so (N3) would fail as well and (1.1)+(1.2)+(T0-2) would imply all five conditions (with the mirror statement, also
  (1.1)+(1.3)+(T0-1) would).
  (N3-no) For every L, a normalized block (A's Lemma 3.1) with (1.1), (1.2), (T0-2) bounded by an absolute constant and
  τ₁(root) ≥ L. If C₀ bounds the three constants, Cor. 3.4 forces V ≥ (L/C₀ − 3/2)/5 and, for L ≥ 8C₀,
  M(root) ≥ L²/(64C₀) [proved]: the gains γ of Lemma 3.1 must come from many generations of walk separation across
  intervals where x²m²/s is not small. By §4 the separating intervals cannot all have |y| close to 1, and an unbounded
  state seems necessary [heuristic].

Code (all in code_B/): tree.py (exact/float potentials), brute.py (direct definitions), verify_identities.py (Section 1),
verify_N3.py (Section 3), opt_xy.py and inspect_opt.py (Section 5; outputs only in /tmp).
