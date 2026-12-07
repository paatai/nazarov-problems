# Blind reconstruction B — level 1

Role: independent referee (blind reconstructor), **level 1** (only hypotheses and claimed conclusion given).
Blindness: no other file of this target folder, no STATE/PROGRESS, no git history about this target was read.
Sources allowed and used: `problems/N004-*/problem.tex`, `data/src/P011/main.tex` (source TeX of NTV), literature.

## Setting
- 𝒟 = dyadic intervals of ℝ; I± the halves; ⟨f⟩_I = |I|^{-1}∫_I f; v, w locally integrable, positive a.e.
- Δ_I f = ⟨f⟩_{I−} − ⟨f⟩_{I+}; p_I = Δ_I v/⟨v⟩_I, q_I = Δ_I w/⟨w⟩_I; w(E) = ∫_E w; p > 2, p' = p/(p−1).
- (B1) ⟨v⟩_J⟨w⟩_J^{p−1} ≤ C_{B1} for all J ∈ 𝒟;
- (B3) ∫_J (Σ_{I⊆J} |Δ_I v|² χ_I)^{p'/2} w ≤ C_{B3} v(J) for all J;
- (B5) ∫_J (Σ_{I⊆J} |p_I q_I| ⟨v⟩_I χ_I)^{p'} w ≤ C_{B5} v(J) for all J.
- Quadratic A_p constant [w,v]_{p,p}: best constant in
  ‖(Σ_Q (a_Q⟨w⟩_Q)² χ_Q)^{1/2}‖_{L^p(v)} ≤ [w,v]_{p,p} ‖(Σ_Q a_Q² χ_Q)^{1/2}‖_{L^p(w)}
  over all finitely supported a = (a_Q) ≥ 0.

## Claim to reconstruct (level 1)
For p > 2: [w,v]_{p,p} ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}) for an explicit function Φ_p (finite whenever the three
constants are finite). In particular the copied list of Nazarov–Treil–Volberg implies the quadratic A_p condition.

## Log of steps
(Steps are appended below as they are completed.)

- Step 0 (done): file created; read `problem.tex` (N004) and the NTV source for the list (B1, B3, B5 are the joint A_p,
  the v-square-function testing and the T_0 testing on the adjoint side).
- Step 1 (done, on paper): proposed route, four links:
  (A) duality: [w,v]_{p,p}^2 ≤ ‖M_{(w)}(·v)‖_{L^s(v)→L^s(w)}, s = p/(p−2), where M_{(w)}g = sup_Q ⟨w⟩_Q⟨g⟩_Q χ_Q;
  (B) Sawyer-type testing theorem for M_{(w)}(·v) (proof by level sets + Carleson embedding);
  (C) the maximal testing (T) ∫_R (sup_{Q⊆R}⟨w⟩_Q⟨v⟩_Qχ_Q)^s w ≤ C_T v(R) follows from (B1) and the maximal
      testing (MT) ∫_J (M^J v)^{p'} w ≤ C_MT v(J);
  (D) (MT) follows from (B1),(B3),(B5) by the Doob decomposition, under the probability w dx/w(J), of the Lebesgue
      martingale X_n of v: the drift on I is ⟨v⟩_I p_I q_I/4 (controlled by B5), the martingale increments are bounded by
      |Δ_I v| (controlled by B3, via Doob + Burkholder in L^{p'}), and X_0 = ⟨v⟩_J (controlled by B1).
  Tentative constant: [w,v]_{p,p} ≤ √p (C_B1^{1/p} + p(p−1) C_B3^{1/p'} + C_B5^{1/p'}/4).
- Step 2 (done) [numerical, evidence only]: sanity check of each link on dyadic trees of depth 7–10 (code in /tmp, not in
  the repo), p ∈ {2.5, 3, 4, 6}, 12 weight families (independent / correlated multiplicative cascades, near one-weight pairs,
  i.i.d. log-normal, power weights) plus a "spike" family (v ≈ unit point mass at 0, w = x^{1/(p−1)}).
  Results: every ratio predicted to be ≤ 1 was ≤ 1 (link D: ≤ 0.15; link C: ≤ 1, equality when both sides are attained
  on one leaf; links A+B: lower bound of [w,v]^2 found by L-BFGS ≤ p·C_T^{(p−2)/p}; final: √(lower bound) ≤ 0.21·√p·Λ).
  The Doob-decomposition identities (drift = ⟨v⟩_I p_I q_I/4, E^P[dM|F]=0, |dM| ≤ |Δ_I v|) hold to 2e−16.
  Spike family, p = 3, depth n = 4…10: C_B1 = 0.5 fixed, C_B3, C_B5, C_MT, C_T grow linearly in n, the optimized lower bound
  of [w,v]^2 grows (0.78 → 0.90), and stays inside the predicted window [(2/p)C_T^{1/s}, p C_T^{1/s}].
- Step 3 (done): full proof with constants written below (Theorem, Lemmas 1–5).
- Step 4 (done): converse bound (Remark 1) and checks of cited theorems (Doob; Burkholder, Astérisque 157–158 (1988),
  Thm 3.1, text verified at numdam.org).
- Step 5 (done): literature cross-check against Vuorinen, Studia Math. 237 (2017), arXiv:1504.05759 (§3 definition, §6
  examples). His quadratic 𝒜_{p,p} constant [σ,w]_{p,p} with σ = our w (input) and his w = our v (output) is exactly the
  [w,v]_{p,p} above. His separating example for p > 2 (Lemma 6.1 b), obtained via his duality Lemma 3.1) is, in our
  notation, v = χ_{Q_0}, w = Σ_{k≥1}|Q_0^{(k)}|^{p'−1}χ_{Q_0^{(k)}∖Q_0^{(k−1)}}, |Q_0| = 1. There (B1) holds but (B3) fails:
  for J = Q_0^{(K)} and x ∈ Q_0^{(k)}∖Q_0^{(k−1)}, S_J v(x) ≥ |Δ_{Q_0^{(k)}} v| = 2^{−(k−1)}, so
  ∫_J (S_J v)^{p'} w ≥ Σ_{k=1}^K 2^{−(k−1)p'}·2^{k(p'−1)}·2^{k−1} = 2^{p'−1}K while v(J) = 1. Consistent with the Theorem.
  [numerical] On trees of depth 4…10 (ε = 1e−6 background added to make the weights positive), p = 3, 4: C_B1 ≈ 0.6 stays
  bounded while C_B3, C_B5, C_MT, C_T grow linearly in the depth and the optimized lower bound for [w,v]_{p,p}^2 grows,
  inside the window of Remark 1; in the swapped orientation all constants stay bounded.
  I did not find the two-sided characterization of Remark 1 in [Vu17] §3 or §6; its novelty is not assessed here.

---

## Reconstructed theorem [proved, this file]

Notation: p > 2, p' = p/(p−1), s := p/(p−2) (so s' = p/2), and

  Λ := C_{B1}^{1/p} + p(p−1)·C_{B3}^{1/p'} + (1/4)·C_{B5}^{1/p'}.

**Theorem.** Under (B1), (B3), (B5),

  [w,v]_{p,p} ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}) := √p · C_{B1}^{1/(2(p−1))} · Λ^{(p−2)/(2(p−1))} ≤ √p · Λ.

(The last inequality: C_{B1}^{1/p} ≤ Λ, so C_{B1}^{1/(2(p−1))} = (C_{B1}^{1/p})^{p/(2(p−1))} ≤ Λ^{p/(2(p−1))}, and
p/(2(p−1)) + (p−2)/(2(p−1)) = 1.) Scaling check: under v → tv, w → τw each of C_{B1}^{1/p}, C_{B3}^{1/p'}, C_{B5}^{1/p'}
and [w,v]_{p,p} is multiplied by (tτ^{p−1})^{1/p}, and so is Φ_p.

Chain: (B1)+(B3)+(B5) ⟹ (MT) [Lemma 5] ⟹ with (B1) (T) [Lemma 4] ⟹ boundedness of M_{(w)}(·v) [Lemma 3] ⟹ quadratic
A_p [Lemma 1]:
  [w,v]_{p,p}^2 ≤ K' ≤ p·C_T^{(p−2)/p} ≤ p·(C_{B1}^{p/((p−1)(p−2))}·C_MT)^{(p−2)/p} ≤ p·C_{B1}^{1/(p−1)}·Λ^{p'(p−2)/p},
and p'(p−2)/p = (p−2)/(p−1). Taking square roots gives the Theorem.

### Notation and elementary facts
- 𝒟(J) := {I ∈ 𝒟 : I ⊆ J}; 𝒟_n(J) := {I ∈ 𝒟(J) : |I| = 2^{−n}|J|}. Dyadic intervals are half-open, so 𝒟_n(J) is an
  exact partition of J.
- For every I ∈ 𝒟: 0 < v(I) < ∞ and 0 < w(I) < ∞ (local integrability and positivity a.e.). Hence p_I, q_I are defined.
- ⟨v⟩_{I−} = ⟨v⟩_I + Δ_I v/2, ⟨v⟩_{I+} = ⟨v⟩_I − Δ_I v/2, and the same for w. In particular
  1 − q_I/2 = ⟨w⟩_{I+}/⟨w⟩_I ∈ [0,2] and 1 + q_I/2 = ⟨w⟩_{I−}/⟨w⟩_I ∈ [0,2].
- For a weight u and h ≥ 0: ⟨h⟩^u_Q := u(Q)^{−1}∫_Q h u (finite if h ∈ L^t(u), t ≥ 1, by Hölder).
- M^J v(x) := sup{⟨v⟩_Q : Q ∈ 𝒟(J), x ∈ Q}, x ∈ J (localized dyadic maximal function).
- m_R(x) := sup{⟨w⟩_Q⟨v⟩_Q : Q ∈ 𝒟(R), x ∈ Q}, x ∈ R.
- M_{(w)}g(x) := sup{⟨w⟩_Q⟨g⟩_Q : Q ∈ 𝒟, x ∈ Q} for g ≥ 0 locally integrable (a countable supremum, so measurable).
- Constants (possibly +∞ a priori):
  C_MT := sup_{J∈𝒟} v(J)^{−1}∫_J (M^J v)^{p'} w   (maximal testing condition (MT));
  C_T  := sup_{R∈𝒟} v(R)^{−1}∫_R m_R^s w          (testing condition (T));
  K'   := sup{ ‖M_{(w)}(hv)‖_{L^s(w)} : h ≥ 0, ‖h‖_{L^s(v)} ≤ 1 }.

### Cited theorems (exact statements)
- **Doob's maximal inequality.** If (f_n)_{n≥0} is a real martingale on a probability space with respect to a filtration
  (𝓕_n) and 1 < q < ∞, then ‖max_{0≤n≤N}|f_n|‖_q ≤ q'·‖f_N‖_q for every N.
- **Burkholder's square-function inequality** (D. L. Burkholder, *Sharp inequalities for martingales and stochastic
  integrals*, Astérisque 157–158 (1988), 75–94, Theorem 3.1). Let 1 < q < ∞, q* := max(q, q'). For every martingale
  f = (f_n)_{n≥0} (real or Hilbert-space valued) on any probability space, with respect to any filtration, with difference
  sequence d_0 = f_0, d_k = f_k − f_{k−1}, and S(f) := (Σ_{k≥0}|d_k|²)^{1/2}:
  (q*−1)^{−1}‖S(f)‖_q ≤ ‖f‖_q ≤ (q*−1)‖S(f)‖_q, where ‖f‖_q := sup_n ‖f_n‖_q.
  No regularity of the filtration is required. Applied to the stopped martingale (f_{n∧N})_n (whose square function is
  S_N(f) := (Σ_{k≤N}|d_k|²)^{1/2} and whose norm is ‖f_N‖_q, because ‖f_n‖_q is nondecreasing in n) it gives
  ‖f_N‖_q ≤ (q*−1)‖S_N(f)‖_q.
- Nothing else is cited: the dyadic Carleson embedding and the Sawyer-type testing theorem for M_{(w)}(·v) are proved below.

### Lemma 1 (linearization by L^{p/2}-duality). [w,v]_{p,p}^2 ≤ K'.
*Proof.* Let a = (a_Q) ≥ 0 be finitely supported; put b_Q := a_Q², r := p/2 (so r' = s),
F := Σ_Q b_Q χ_Q, G := Σ_Q b_Q⟨w⟩_Q² χ_Q. Both are finite sums of bounded multiples of indicators of bounded intervals,
hence G ∈ L^r(v), F ∈ L^r(w). The claimed inequality for a is exactly ‖G‖_{L^r(v)} ≤ [w,v]_{p,p}^2 ‖F‖_{L^r(w)} (both
sides of the defining inequality raised to the power 2). By duality ‖G‖_{L^r(v)} = sup ∫ G h v over h ≥ 0 with
‖h‖_{L^s(v)} ≤ 1. For such h, and every Q, since ⟨w⟩_Q⟨hv⟩_Q ≤ M_{(w)}(hv)(x) for all x ∈ Q,
  ⟨w⟩_Q² ∫_Q hv = ∫_Q w(x)·⟨w⟩_Q⟨hv⟩_Q dx ≤ ∫_Q M_{(w)}(hv) w.
Summing with weights b_Q:
  ∫ G h v = Σ_Q b_Q⟨w⟩_Q²∫_Q hv ≤ ∫ F·M_{(w)}(hv) w ≤ ‖F‖_{L^r(w)} ‖M_{(w)}(hv)‖_{L^s(w)} ≤ K'‖F‖_{L^r(w)}.
Hence ‖G‖_{L^r(v)} ≤ K'‖F‖_{L^r(w)} for every admissible a, i.e. [w,v]_{p,p}^2 ≤ K'. ∎

### Lemma 2 (finite dyadic Carleson embedding). Let u be a weight, 1 < t < ∞, 𝒬 ⊂ 𝒟 finite, μ_Q ≥ 0 (Q ∈ 𝒬) with
Σ_{Q∈𝒬, Q⊆R} μ_Q ≤ A·u(R) for every R ∈ 𝒬. Then Σ_{Q∈𝒬} μ_Q (⟨h⟩^u_Q)^t ≤ A·(t')^t·‖h‖^t_{L^t(u)} for all h ≥ 0 in L^t(u).
*Proof.* Let M_𝒬h(x) := max{⟨h⟩^u_Q : Q ∈ 𝒬, x ∈ Q} (0 if there is no such Q). For λ > 0 let ℛ_λ be the maximal
elements of {Q ∈ 𝒬 : ⟨h⟩^u_Q > λ}; they are pairwise disjoint with union {M_𝒬h > λ}.
(i) Σ_{Q: ⟨h⟩^u_Q > λ} μ_Q ≤ Σ_{R∈ℛ_λ} Σ_{Q⊆R} μ_Q ≤ A Σ_{R∈ℛ_λ} u(R) = A·u({M_𝒬h > λ}).
(ii) u({M_𝒬h > λ}) = Σ_{R∈ℛ_λ} u(R) < λ^{−1} Σ_{R∈ℛ_λ} ∫_R h u = λ^{−1}∫_{M_𝒬h>λ} h u.
(iii) M_𝒬h is bounded and vanishes off the bounded set ∪𝒬, so ‖M_𝒬h‖_{L^t(u)} < ∞, and by the layer-cake formula and (ii)
  ‖M_𝒬h‖_t^t ≤ ∫_0^∞ tλ^{t−2}∫_{M_𝒬h>λ} h u dλ = t'∫ h (M_𝒬h)^{t−1} u ≤ t'‖h‖_t ‖M_𝒬h‖_t^{t−1},
so ‖M_𝒬h‖_{L^t(u)} ≤ t'‖h‖_{L^t(u)}.
(iv) By the layer-cake formula and (i): Σ_Q μ_Q(⟨h⟩^u_Q)^t = ∫_0^∞ tλ^{t−1} Σ_{Q:⟨h⟩^u_Q>λ} μ_Q dλ ≤ A‖M_𝒬h‖_t^t
≤ A(t')^t‖h‖_t^t. ∎

### Lemma 3 (Sawyer-type testing theorem for M_{(w)}(·v)). K' ≤ 2s'·C_T^{1/s} = p·C_T^{(p−2)/p}.
*Proof.* Assume C_T < ∞. Fix h ≥ 0 in L^s(v), put g := hv, and for N ≥ 1 let
𝒟^N := {Q ∈ 𝒟 : 2^{−N} ≤ |Q| ≤ 2^N, Q ⊆ [−2^N, 2^N)} (finite, increasing in N, with union 𝒟). Let
φ_N(x) := max{⟨w⟩_Q⟨g⟩_Q : Q ∈ 𝒟^N, x ∈ Q} (0 if none). Then φ_N ↑ M_{(w)}g pointwise, so by monotone convergence it
suffices to prove ‖φ_N‖_{L^s(w)} ≤ 2s'C_T^{1/s}‖h‖_{L^s(v)}.
φ_N takes finitely many finite values. For k ∈ ℤ let Ω_k := {φ_N > 2^k} and 𝒬_k := the maximal elements of
{Q ∈ 𝒟^N : ⟨w⟩_Q⟨g⟩_Q > 2^k}; then Ω_k = ⊔_{Q∈𝒬_k} Q. For Q ∈ 𝒬_k put E(Q,k) := Q \ Ω_{k+1}. The sets E(Q,k) are
pairwise disjoint over all pairs (Q,k) (for fixed k because the Q ∈ 𝒬_k are disjoint; for k < k' because
E(Q,k) ∩ Ω_{k+1} = ∅ while E(Q',k') ⊆ Ω_{k'} ⊆ Ω_{k+1}), ⊔_{Q∈𝒬_k} E(Q,k) = Ω_k \ Ω_{k+1}, and only finitely many are
nonempty. Since {φ_N > 0} = ⊔_k (Ω_k \ Ω_{k+1}), φ_N ≤ 2^{k+1} on Ω_k \ Ω_{k+1}, and 2^k < ⟨w⟩_Q⟨g⟩_Q =
⟨w⟩_Q⟨v⟩_Q⟨h⟩^v_Q for Q ∈ 𝒬_k,
  ∫ φ_N^s w ≤ Σ_k 2^{(k+1)s} w(Ω_k\Ω_{k+1}) = 2^s Σ_k Σ_{Q∈𝒬_k} 2^{ks} w(E(Q,k)) ≤ 2^s Σ_{Q∈𝒟^N} μ_Q (⟨h⟩^v_Q)^s,
  μ_Q := Σ_{k : Q∈𝒬_k} (⟨w⟩_Q⟨v⟩_Q)^s w(E(Q,k))   (finitely many nonzero terms).
Carleson condition: for R ∈ 𝒟^N, every Q ⊆ R satisfies m_R ≥ ⟨w⟩_Q⟨v⟩_Q on Q, and the sets E(Q,k) ⊆ Q ⊆ R are disjoint,
so Σ_{Q∈𝒟^N, Q⊆R} μ_Q ≤ Σ_{(Q,k): Q⊆R} ∫_{E(Q,k)} m_R^s w ≤ ∫_R m_R^s w ≤ C_T v(R).
Lemma 2 (u = v, t = s, A = C_T) gives Σ_Q μ_Q(⟨h⟩^v_Q)^s ≤ C_T (s')^s ‖h‖^s_{L^s(v)}, hence
‖φ_N‖_{L^s(w)} ≤ 2s'C_T^{1/s}‖h‖_{L^s(v)}. With s' = p/2 and 1/s = (p−2)/p the constant is p·C_T^{(p−2)/p}. ∎

### Lemma 4 ((B1) and (MT) imply (T)). C_T ≤ C_{B1}^{p/((p−1)(p−2))}·C_MT.
*Proof.* For every Q: ⟨w⟩_Q⟨v⟩_Q = (⟨v⟩_Q⟨w⟩_Q^{p−1})^{1/(p−1)}·⟨v⟩_Q^{(p−2)/(p−1)} ≤ C_{B1}^{1/(p−1)}⟨v⟩_Q^{(p−2)/(p−1)}.
Taking the supremum over Q ∈ 𝒟(R), Q ∋ x: m_R ≤ C_{B1}^{1/(p−1)}(M^R v)^{(p−2)/(p−1)} on R. Raise to the power
s = p/(p−2); since s(p−2)/(p−1) = p' and s/(p−1) = p/((p−1)(p−2)):
m_R^s ≤ C_{B1}^{p/((p−1)(p−2))}(M^R v)^{p'}. Integrate against w over R and use (MT) for J = R. ∎

### Lemma 5 ((B1), (B3), (B5) imply (MT); Doob decomposition under the measure w). C_MT ≤ Λ^{p'}.
*Proof.* Fix J ∈ 𝒟. Probability space: J with P := w dx / w(J); filtration 𝓕_n := σ(𝒟_n(J)), n ≥ 0. Let
X_n := Σ_{I∈𝒟_n(J)} ⟨v⟩_I χ_I (bounded, 𝓕_n-measurable). Then M^J v = sup_{n≥0} X_n on J and X_0 ≡ ⟨v⟩_J.
*Drift.* On I ∈ 𝒟_n(J), P(I±|I) = w(I±)/w(I) = ⟨w⟩_{I±}/(2⟨w⟩_I), and X_{n+1} − X_n = ⟨v⟩_{I−} − ⟨v⟩_I = +Δ_I v/2
on I−, X_{n+1} − X_n = ⟨v⟩_{I+} − ⟨v⟩_I = −Δ_I v/2 on I+. Hence
  D_n := E^P[X_{n+1} − X_n | 𝓕_n] = (Δ_I v/2)·(⟨w⟩_{I−} − ⟨w⟩_{I+})/(2⟨w⟩_I) = Δ_I v·q_I/4 = ⟨v⟩_I p_I q_I/4  on I.
*Decomposition.* A_n := Σ_{k<n} D_k, M_n := X_n − X_0 − A_n. Then (M_n) is a P-martingale with M_0 = 0 and increment on
I ∈ 𝒟_n(J): M_{n+1} − M_n = (Δ_I v/2)(1 − q_I/2) = (Δ_I v/2)⟨w⟩_{I+}/⟨w⟩_I on I−, and
−(Δ_I v/2)(1 + q_I/2) = −(Δ_I v/2)⟨w⟩_{I−}/⟨w⟩_I on I+; so |M_{n+1} − M_n| ≤ |Δ_I v| χ_I (both factors lie in [0,2]).
Consequently, pointwise on J:
  sup_n |A_n| ≤ (1/4)·V_5,  V_5 := Σ_{I∈𝒟(J)} |p_I q_I|⟨v⟩_I χ_I;   S(M) ≤ S_J v := (Σ_{I∈𝒟(J)} |Δ_I v|²χ_I)^{1/2};
  M^J v = sup_n X_n ≤ ⟨v⟩_J + (1/4)V_5 + sup_n |M_n|.
*Norms in L^{p'}(P).* With q = p' ∈ (1,2): q' = p and q* − 1 = p − 1. Doob and Burkholder give, for every N,
‖max_{n≤N}|M_n|‖_{p'} ≤ p‖M_N‖_{p'} ≤ p(p−1)‖S_N(M)‖_{p'} ≤ p(p−1)‖S_J v‖_{p'}; let N → ∞ (monotone convergence).
The three conditions give, writing ρ := (v(J)/w(J))^{1/p'}:
  ⟨v⟩_J ≤ C_{B1}^{1/p}ρ   [because ⟨v⟩_J^{p'} w(J)/v(J) = ⟨v⟩_J^{1/(p−1)}⟨w⟩_J = (⟨v⟩_J⟨w⟩_J^{p−1})^{1/(p−1)} ≤ C_{B1}^{1/(p−1)}];
  ‖S_J v‖_{L^{p'}(P)} = (w(J)^{−1}∫_J (S_J v)^{p'} w)^{1/p'} ≤ C_{B3}^{1/p'}ρ   (B3);
  ‖V_5‖_{L^{p'}(P)} ≤ C_{B5}^{1/p'}ρ   (B5).
By Minkowski in L^{p'}(P): ‖M^J v‖_{L^{p'}(P)} ≤ (C_{B1}^{1/p} + p(p−1)C_{B3}^{1/p'} + C_{B5}^{1/p'}/4)ρ = Λρ, i.e.
∫_J (M^J v)^{p'} w = w(J)‖M^J v‖^{p'}_{L^{p'}(P)} ≤ Λ^{p'} v(J). ∎

The Theorem follows from Lemmas 1, 3, 4, 5 as displayed above. [proved]

### Remarks
1. **Converse (so (T) characterizes the quadratic A_p condition for p > 2)** [proved]:
   (2/p)·C_T^{(p−2)/p} ≤ [w,v]_{p,p}^2 ≤ p·C_T^{(p−2)/p}.
   Upper bound: Lemmas 1 and 3. Lower bound: (a) K' ≥ C_T^{1/s}: test h = χ_R, since M_{(w)}(χ_R v) ≥ m_R on R and
   ‖χ_R‖_{L^s(v)} = v(R)^{1/s}. (b) K' ≤ (p/2)[w,v]_{p,p}^2: fix h ≥ 0, ‖h‖_{L^s(v)} ≤ 1, N, and φ_N as in Lemma 3; choose
   for each x the largest Q(x) ∈ 𝒟^N attaining the maximum, E_Q := {Q(x) = Q} (disjoint, E_Q ⊆ Q). For u ≥ 0 with
   ‖u‖_{L^{p/2}(w)} ≤ 1 put b_Q := w(Q)^{−1}∫_{E_Q} uw. Then ∫φ_N u w = Σ_Q b_Q⟨w⟩_Q²∫_Q hv ≤ ‖G_b‖_{L^{p/2}(v)}
   ≤ [w,v]_{p,p}^2‖F_b‖_{L^{p/2}(w)}, and for ψ ≥ 0 with ‖ψ‖_{L^s(w)} ≤ 1: ∫F_bψw = Σ_Q ∫_{E_Q}uw·⟨ψ⟩^w_Q ≤
   ∫u·M_{𝒟^N}ψ·w ≤ s' (Lemma 2 (iii) with u = w, t = s), and s' = p/2. So ‖φ_N‖_{L^s(w)} ≤ (p/2)[w,v]_{p,p}^2; let N → ∞.
   Then C_T^{1/s} ≤ K' ≤ (p/2)[w,v]_{p,p}^2, which is the lower bound.
   [The numerics of Step 2 respect this two-sided window.]
2. **Only half of the copied list is used**: (B1) and the two adjoint-side testing conditions (B3), (B5). The
   conditions with v and w interchanged (w-square-function testing in L^p(v), the other T_0 testing) are not needed.
3. **Mechanism in one line**: under the probability w dx/w(J), the Lebesgue martingale of v is no longer a martingale;
   its Doob drift on I is exactly ⟨v⟩_I p_I q_I/4 — the summand of (B5) — and its martingale part has
   increments bounded by |Δ_I v| — the summand of (B3); so (B1)+(B3)+(B5) control ∫_J (M^J v)^{p'} w, and by (B1) this
   maximal testing controls the testing condition (T), which is equivalent to the quadratic A_p condition for p > 2.
4. **p-dependence**: Φ_p ≤ √p·Λ with Λ containing p(p−1) (Doob × Burkholder at exponent p'). As p ↓ 2,
   Φ_p → √2·C_{B1}^{1/2} (correct order: for p = 2, [w,v]_{2,2}^2 ≤ C_{B1} by the joint A_2 condition directly).
5. **Hypotheses actually used**: v, w locally integrable and positive a.e. (only to have 0 < v(I), w(I) < ∞, so that p_I,
   q_I, P are defined); a finitely supported (only to make F, G bounded with compact support in Lemma 1). No doubling,
   A_∞ or regularity assumption; Burkholder's inequality is valid for arbitrary filtrations, and the w-weighted dyadic
   filtration here is not regular.

### Comparison with the written proof
Not performed: the blindness rule of this task forbids opening any other file of this target folder. The coordinator
should compare the mechanism above (Doob decomposition of the v-martingale under w + Sawyer-type testing for
M_{(w)}(·v) after L^{p/2}-duality) and the constant Φ_p with the written proof.

## Verdict (level 1): VALID
Independent reconstruction succeeded. For p > 2,
  [w,v]_{p,p} ≤ Φ_p := √p · C_{B1}^{1/(2(p−1))} · (C_{B1}^{1/p} + p(p−1)C_{B3}^{1/p'} + C_{B5}^{1/p'}/4)^{(p−2)/(2(p−1))}
             ≤ √p · (C_{B1}^{1/p} + p(p−1)C_{B3}^{1/p'} + C_{B5}^{1/p'}/4).
No missing step. Cited theorems: Doob's maximal inequality; Burkholder's square-function inequality (Astérisque 157–158
(1988), Thm 3.1), both for arbitrary filtrations. Numerical checks [numerical] agree with every link.
