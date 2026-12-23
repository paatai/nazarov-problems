Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target weak-type-supersolution (N027)

Read for this task: the statements files of this target and of weak-type-multipliers, and the common rules. Started 21 December 2026, 23:35 PT. The proofs below were written
before any literature search.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (i)–(iv) and the claims on B_1 | **VALID**, complete proof | Sections 1–3 |
| Lemma (obstacle) | **VALID**, complete proof | Section 4 |
| Corollary 2 (two-sided level set, constant K(Q)) | **VALID**, complete proof | Section 5 |
| Corrections | none | |

**Route.** Everything is reduced to B_1. If m_− > m_+ = m, then B_1(V_−) can only grow when m_− is replaced by m. The new point may leave D_Q, but it
satisfies w_− ≤ 2w ≤ 2Qm = Sm, and all estimates hold for m ≤ w ≤ Sm. So one works on a convex slice m = const. There G is concave in the
directions |Δλ| ≤ |Δf|, by a second derivative estimate in which 42 = 32+6+4, and G ≥ w on the boundary of {|f| ≤ ½, |1−λ| ≤ 1}. Corollary 2 comes
from B_1, not from B, because B_1 = w on both sides |1−λ| ≥ 1.

## 1. Notation and three elementary estimates

Q ≥ 1, S = 2Q, a = S|f|, μ = 1−λ, L(a) = (1+a)log(1+a), and

    H = 3w − (1+a)w²/(S²m) − m,      G = KF + μ²H − 42 m L(a),      K = K(Q) = 84(Q+1)log(1+Q)+4Q.

Let D̃ be the set of all (F,f,λ,w,m) with m > 0, F ≥ |f|m, **m ≤ w ≤ Sm**. So D_Q ⊂ D̃. On D̃ define B_1 by the same formula as on D_Q. Note that
|f| ≤ ½ means a ≤ Q, and that 1+a ≤ 1+Q ≤ S if a ≤ Q.

**Lemma 1.** On D̃ ∩ {|f| ≤ ½}:
(1) H ≥ w;   (2) KF − 42mL(a) ≥ 2am ≥ 0;   (3) G ≥ μ²w+2am. In particular G ≥ 0, G ≥ w if |μ| ≥ 1, and G ≥ w if |f| = ½.

Proof. (1) w/(Sm) ≤ 1 and (1+a)/S ≤ 1, so (1+a)w²/(S²m) ≤ w. Also m ≤ w. (2) The function L(a)/a is nondecreasing on (0,∞), because its derivative is
(a−log(1+a))/a² ≥ 0. So 42L(a) ≤ 42a(Q+1)log(1+Q)/Q for 0 ≤ a ≤ Q. On the other hand KF ≥ K|f|m = Kam/(2Q) = am(42(Q+1)log(1+Q)/Q+2).
(3) Add (1) times μ² and (2). If |f| = ½, then a = Q and 2am = Sm ≥ w. ∎

**Consequences on D̃.** 0 ≤ B_1 ≤ w, and B_1 = w if |1−λ| ≥ 1.

**Lemma 2 (monotonicity in m).** Let m ≤ m′, and let (F,f,λ,w,m), (F,f,λ,w,m′) ∈ D̃. Then B_1(F,f,λ,w,m′) ≤ B_1(F,f,λ,w,m).

Proof. All points with m″ ∈ [m,m′] are in D̃. If |f| > ½ or |μ| ≥ 1, then B_1 = w at all of them. Let |f| ≤ ½ and |μ| < 1. As w ≤ Sm″ and L(a) ≥ a,

    ∂G/∂m = μ²((1+a)w²/(S²m²) − 1) − 42L(a) ≤ μ²a − 42a ≤ 0.  ∎

## 2. Concavity on the slices m = const

**Lemma 3.** Fix m > 0. Let ℓ be a segment in {(F,f,λ,w) : F ≥ |f|m, m ≤ w ≤ Sm, |f| ≤ ½, |1−λ| ≤ 1} whose direction (F′,f′,λ′,w′) satisfies |λ′| ≤ |f′|. Then
G(·,m) is concave on ℓ.

Proof. *Points with f ≠ 0.* Differentiate along ℓ. Put q = a′ = ±Sf′, r = w/(Sm) ∈ (0,1], p = w′/(Sm). Then |μ′| ≤ |q|/S, |μ| ≤ 1, a″ = w″ = μ″ = 0 and

    H/m = 3Sr−(1+a)r²−1,   H′/m = 3Sp−2(1+a)rp−qr²,   H″/m = −2(1+a)p²−4qrp,   L″(a) = 1/(1+a),
    G″/m = 2μ′²H/m + 4μμ′H′/m + μ²H″/m − 42q²/(1+a).

We use 1/S ≤ 1/(1+a) and put X = |μp|.
* 2μ′²H/m ≤ 6Sμ′² ≤ 6q²/S ≤ 6q²/(1+a).
* 0 ≤ 2(1+a)r ≤ 2S, so |3S−2(1+a)r| ≤ 3S and 4|μμ′||H′|/m ≤ 4|μ|(|q|/S)(3S|p|+|q|) ≤ 12X|q|+4q²/(1+a).
* μ²H″/m ≤ −2(1+a)X²+4μ²|p||q| ≤ −2(1+a)X²+4X|q|.

Together G″/m ≤ −2(1+a)X²+16X|q|+(10−42)q²/(1+a) ≤ (32+10−42)q²/(1+a) = 0, because 16X|q| ≤ 2(1+a)X²+32q²/(1+a).

*Points with f = 0.* If f ≡ 0 on ℓ, then λ′ = 0 and G″/m = μ²H″/m ≤ 0. Otherwise f vanishes at one point of ℓ. There a = S|f| has a convex corner, its derivative
jumps by 2S|f′| > 0, and ∂G/∂a = −μ²w²/(S²m)−42m < 0 at a = 0. So the derivative of G along ℓ jumps down. Hence G is concave on ℓ. ∎

**Lemma 4.** Fix m > 0. B_1(·,m) is concave on every segment in the convex set {(F,f,λ,w) : F ≥ |f|m, m ≤ w ≤ Sm} whose direction satisfies |λ′| ≤ |f′|.

Proof. Parametrize the segment by τ ∈ [0,1]. T = {τ : |f| ≤ ½, |1−λ| ≤ 1} is a closed interval or empty. Put e = w−B_1 ≥ 0. We show that e is convex on
[0,1]; then B_1 = w−e is concave, because w is affine. For τ ∉ T we have e = 0, by definition if |f| > ½ and by Lemma 1 if |f| ≤ ½, |1−λ| > 1. On T, e = max(0, w−G) is
convex by Lemma 3. If an end point τ_1 of T is a limit of points of [0,1]∖T, then |f| = ½ or |1−λ| = 1 at τ_1 by continuity, so G ≥ w and e(τ_1) = 0. If both end
points of T are of this kind, then e = 0 on T by convexity, and e = 0 on [0,1]. If T = [0,τ_1] and only τ_1 is of this kind, then e is convex, nonnegative and
e(τ_1) = 0, so e is nonincreasing on T, and its extension by 0 to [0,1] is convex. The case T = [τ_1,1] is symmetric. If there is no such end point, then T is
empty or T = [0,1]. ∎

## 3. Proof of Theorem 1

**B_1 satisfies (ii).** Let (V,V_+,V_−) be an admissible splitting, m = m_+ ≤ m_−. Let V′_− be the point V_− with m_− replaced by m. Then F_− ≥ |f_−|m_− ≥ |f_−|m,
w_− ≥ m_− ≥ m and w_− = 2w−w_+ ≤ 2Qm = Sm. So V′_− ∈ D̃, and B_1(V_−) ≤ B_1(V′_−) by Lemma 2. V is the midpoint of V_+ and V′_−, and all three points lie in the
slice with this m. The direction satisfies |Δλ| ≤ |Δf|. By Lemma 4 B_1(V) ≥ ½(B_1(V_+)+B_1(V′_−)) ≥ ½(B_1(V_+)+B_1(V_−)).

**B_1(F,f,1,w,m) ≤ KF on D_Q.** If |f| ≤ ½, then G = KF−42mL(a) ≤ KF. If |f| > ½, then B_1 = w ≤ Qm < 2Q|f|m ≤ 2QF ≤ KF.

The remaining claims on B_1 were proved in Section 1. For V = (F,f,λ,w,m) and t > 0 let V^t = (tF,tf,tλ,w,m) ∈ D_Q. Then B(V) = inf_t B_1(V^t).

(i) 0 ≤ B ≤ w is clear. If λ ≤ 0, then |1−tλ| ≥ 1 and B_1(V^t) = w for all t.
(ii) If (V,V_+,V_−) is an admissible splitting, so is (V^t,V_+^t,V_−^t). So B_1(V^t) ≥ ½(B_1(V_+^t)+B_1(V_−^t)) ≥ ½(B(V_+)+B(V_−)). Take the infimum over t.
(iii) Take t = 1/λ: B(V) ≤ B_1(F/λ,f/λ,1,w,m) ≤ KF/λ. Since Q+1 ≤ 2Q and log(1+Q) ≥ log 2 > 2/3, K ≤ 168Q log(1+Q)+6Q log(1+Q) = 174Q log(1+Q).
(iv) G depends on f only through |f|. Monotonicity in m follows from Lemma 2 for every V^t. The substitution t → ts gives B(V^s) = B(V). G is homogeneous of
degree 1 in (F,w,m), so B_1(sF,f,λ,sw,sm) = sB_1(F,f,λ,w,m), and the same holds for B. ∎

## 4. Proof of the Lemma (obstacle)

Let φ = f_±, w = w_± on I_±, ε as in the definition of N_0(V), and let c_± be the value of ε(φ,h_I)h_I on I_±. Then c_− = −c_+ and |c_+−c_−| = |ε||f_+−f_−| ≤ |f_+−f_−|. If λ ≤ 0,
then B(V) = w and the claim is trivial. Let λ > 0. Then c_± > λ on at most one half. If there is none, the quantity is 0 ≤ B(V). Let c_+ > λ, say. Put

    V_± = (|f_±|w_±, f_±, λ−c_±, w_±, w_±) ∈ D_Q.

The averages are F, f, λ, w, min(w_+,w_−) = m, and |λ_+−λ_−| = |c_+−c_−| ≤ |f_+−f_−|. So (V,V_+,V_−) is an admissible splitting. As λ−c_+ < 0, B(V_+) = w_+. By (ii) and (i)
B(V) ≥ ½B(V_+) = ½w_+ = |I|^{-1}w{ε(φ,h_I)h_I > λ}. Take the supremum. (If there are no such φ, w for a given V, there is nothing to prove.) ∎

## 5. Proof of Corollary 2

Dividing φ by a number we may work with level 1. ess inf_I w ≥ ⟨w⟩_I/Q > 0, so φ ∈ L¹(I). For dyadic J ⊂ I let m_J = ess inf_J w > 0, ψ_J the (constant) value on J of the sum of the
terms ε_{J′}(φ,h_{J′})h_{J′} with J′ ⊋ J, and

    V_J = (⟨|φ|w⟩_J, ⟨φ⟩_J, 1−ψ_J, ⟨w⟩_J, m_J).

V_J ∈ D_Q, because ⟨|φ|w⟩_J ≥ m_J|⟨φ⟩_J| and w ∈ A_1(Q). (V_J,V_{J_+},V_{J_−}) is an admissible splitting: the averages are right, m_J = min(m_{J_+},m_{J_−}), and
|ψ_{J_+}−ψ_{J_−}| = |ε_J||⟨φ⟩_{J_+}−⟨φ⟩_{J_−}|. Iterate (ii) for B_1 over n generations. With ψ_n = Σ_J ψ_J1_J, J of generation n, and B_1(V_J) = ⟨w⟩_J if |ψ_J| ≥ 1, B_1 ≥ 0,

    K⟨|φ|w⟩_I ≥ B_1(⟨|φ|w⟩_I, ⟨φ⟩_I, 1, ⟨w⟩_I, m_I) ≥ Σ_J (|J|/|I|)B_1(V_J) ≥ |I|^{-1}w{|ψ_n| ≥ 1}.

So |I|^{-1}w{|ψ_n| ≥ λ′} ≤ K⟨|φ|w⟩_I/λ′ for all n and λ′ > 0. ψ_n → ψ a.e. by Burkholder's theorem. For λ′ < λ a.e. point of {|ψ| ≥ λ} lies in {|ψ_n| ≥ λ′} for all large n. By
Fatou's lemma |I|^{-1}w{|ψ| ≥ λ} ≤ K⟨|φ|w⟩_I/λ′. Let λ′ → λ. ∎

## 6. Tests

1. *Constants.* With S = 2Q the only properties used are w_− ≤ 2w ≤ Sm, 1+a ≤ S, 42 ≥ 32+6+4, K/(2Q) ≥ 42(Q+1)log(1+Q)/Q and 2am = Sm ≥ w at |f| = ½ (from the
term 4Q in K). So the numbers 84, 42, 4 are exactly what this proof needs. No optimality is claimed.
2. *Symbolic check.* The formula for G″/m in Lemma 3 was verified symbolically. Over 4·10^6 random admissible directions with Q between 1.02 and 3000, normalized by |q| = 1, the
largest value of (1+a)G″/m was −10.8.
3. *Random splittings.* For Q = 1, 1.2, 2, 5, 30, 1000 the inequality (ii) for B_1 was tested on 2·10^6 random admissible splittings each, including m_+ ≠ m_− and w_− > Qm. In 18 to 38
percent of them B_1(V) < w. No violation was found. The same holds for B (infimum over a grid of t, 4000 splittings for each Q).
4. *The statement is not trivial.* B < w as soon as λ > 0 and KF < λw. For λ ≤ 0 and for |1−λ| ≥ 1 (for B_1) the functions are equal to w, as they must be by the obstacle.
5. *Two-sided level sets.* B gives only {ψ ≥ λ}, since B(V) = w is guaranteed only for λ ≤ 0. The function B_1 with starting value λ = 1 gives {|ψ| ≥ 1}. This is why
Corollary 2 has the constant K(Q) and not 2K(Q).

The code of items 2 and 3 is not stored in the repository, since no code folder was named for this task. These checks are not part of the proof.

## 7. Literature (searched on 22 December 2026 from 00:47 PT, after Sections 1–5 were on file at 00:38 PT)

* A. K. Lerner, S. Ombrosi, C. Pérez, *A_1 bounds for Calderón–Zygmund operators related to a problem of Muckenhoupt and Wheeden*, Math. Res. Lett. 16 (2009), 149–156: the
  estimate of Corollary 2 with cQ log Q in place of K(Q), as quoted in [NRVV], Theorem 1.2.
* [NRVV] F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg, Anal. PDE 11 (2018), 2089–2109, arXiv:1612.03958: Bellman function of the weighted problem and the lower bound
  cQ(log Q)^{1/3} (Theorem 1.1). A lemma on supersolutions is stated for the unweighted problem (Lemma 2.2). No explicit supersolution for Q > 1 was found there.
* P. Ivanisvili, A. Volberg, arXiv:1711.10578, Theorem 3.2: for some martingale transforms and weights with [w]_{A_1} → ∞ the weak norm is ≥ c[w]_{A_1} log[w]_{A_1}. The analogous
  result for the Hilbert transform is Theorem 1.1 of A. K. Lerner, F. Nazarov, S. Ombrosi, Anal. PDE 13 (2020), 1939–1954, arXiv:1710.07700. So in Corollary 2,
  and hence in (iii) for functions with (i) and (ii), the constant cannot be o(Q log Q) as Q → ∞.

**Verdict:** the estimate of Corollary 2 is known, as the statements file says. An explicit function with the properties of Theorem 1 was not found in these sources, nor in arXiv title
and abstract searches. No result from a web copy of this repository appeared.
