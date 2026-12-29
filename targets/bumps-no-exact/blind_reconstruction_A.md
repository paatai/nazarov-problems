Curated by Paata Ivanisvili

# N019, bumps for general measures: blind reconstruction A

**Level of the reconstruction: 1 (statements only).**

- Start: Tue Dec 29 09:28:06 AM PST 2026.
- Proofs complete and saved (Sections 0–7), before `constructor_A.md` was opened: Tue Dec 29 09:52:15 AM PST 2026.
- End, with the comparison (Section 8): Tue Dec 29 10:03:45 AM PST 2026.

*What was read before the proofs were complete.* `blind_statements_A.md` of this folder, the sheet `problems/N019-…/problem.tex`, and `paper/bumps-for-measures/main.tex` (version of 21–23 December). Not opened: `constructor_A.md`, the audit files of this folder and their programs, `catalog/recheck/sweep_2026_12_29_older/`, and every other file on N019 written after 28 December 2026.

*What is used.* From the paper only two things, and both are proved again here: the 2ⁿ dyadic lattices of its Lemma 2.1 (Fact 3 below), and the idea of its Proposition 8.1 that a smooth version of a sparse operator is a Calderón–Zygmund operator (Section 2, Step 3). From outside: the Riesz transforms are bounded on L²(ℝⁿ,dx) (E. M. Stein, *Singular integrals and differentiability properties of functions*, Princeton 1970, Ch. III, §1), and the maximal operator is bounded on L²(ℝⁿ,dx) (same book, Ch. I, Theorem 1). Everything else is proved.

**Verdicts (details in Section 5).** Theorem 1: VALID. Theorem 2: VALID. Theorem 3 (a), (b), (c), (d): VALID. Proposition 4: VALID. All were proved independently. Section 6 contains remarks (hypotheses that are not needed, stronger forms, wording), Section 7 a stronger form of Theorem 1 with absolutely continuous measures, Section 8 the comparison with the constructor's file.

---

## 0. Conventions and five facts

### 0.1 Conventions

|x| is the Euclidean norm, |x|_∞ = max|x_i|, B(x,r) is a ball. Cubes are Q = z+[0,ℓ)ⁿ; for s > 0 let sQ be the half-open cube with the same centre and the side sℓ(Q). C(n) is a constant that depends only on n and may change from line to line. The supremum over the empty set is 0; 1/∞ = 0; |x−y|^{−2n} = ∞ if x = y.

Let T be a Calderón–Zygmund operator (CZO) with kernel K. Put K_δ(x,y) = K(x,y)χ(|x−y|/δ) for x ≠ y and K_δ(x,x) = 0. Since ω is increasing and ∫_0^1ω(t)dt/t < ∞, we have ω(t) → 0 for t → 0, and the kernel estimates show that K is continuous off the diagonal. So K_δ is a Borel function, and

(0.1)  |K_δ(x,y)| ≤ C_K|x−y|^{−n}, |K_δ(x,y)| ≤ C_Kδ^{−n}  (because K_δ(x,y) = 0 if |x−y| ≤ δ).

**Meaning of "T_μ is bounded".** If μ is only locally finite and f ∈ L²(μ), then the integral T_{μ,δ}f(x) need not converge. I read the definition as follows: there is N < ∞ such that

(0.2)  ‖T_{μ,δ}f‖_{L²(ν)} ≤ N‖f‖_{L²(μ)} for all δ > 0 and all bounded Borel functions f with bounded support.

For these f the integral converges absolutely for every x by (0.1). Nothing below depends on this choice: the unboundedness proofs use only indicator functions of cubes, and the boundedness proofs give absolute convergence ν-a.e. and the estimate for all f ∈ L²(μ). For the class 𝓑 both readings are equivalent, see Remark 1 in Section 6.

### 0.2 Five facts

**Fact 1 (symmetry).** *If (μ,ν) ∈ 𝓑, then (ν,μ) ∈ 𝓑.*

*Proof.* Let T be a CZO with kernel K, and let T^t be its transpose, ∫(T^tG)F dx = ∫G(TF)dx for F,G ∈ L²(dx). It is bounded on L²(dx). If F and G are bounded and have compact supports with a positive distance, then ∫(T^tG)F dx = ∬K(x,y)F(y)G(x)dy dx; so T^tG(y) = ∫K(x,y)G(x)dx for a.e. y ∉ supp G. Hence T^t is a CZO with the kernel K^t(x,y) = K(y,x) and the same C_K and ω. Let N be a constant for which (0.2) holds with T^t in place of T. Let g be a bounded function with bounded support and h(x) = T_{ν,δ}g(x) = ∫K_δ(x,y)g(y)dν(y). By (0.1), |h| ≤ C_Kδ^{−n}∫|g|dν < ∞. For r > 0 put f = 1_{B(0,r)}h̄. By Fubini's theorem (all functions are bounded, all supports are bounded)

∫_{B(0,r)}|h|²dμ = ∫f h dμ = ∫g·(T^t)_{μ,δ}f dν ≤ N‖g‖_{L²(ν)}(∫_{B(0,r)}|h|²dμ)^{1/2}.

The left side is finite. So it is at most N²‖g‖²_{L²(ν)}. Let r → ∞. ∎

**Fact 2 (Hilbert–Schmidt pairs).** *Let 𝓗 be the set of all pairs of measures with ∬|x−y|^{−2n}dμ(y)dν(x) < ∞. Then 𝓗 ⊂ 𝓑, and (μ,ν) ∈ 𝓗 if and only if (ν,μ) ∈ 𝓗.*

*Proof.* The integrand is ∞ on the diagonal, so (μ×ν)({x = y}) = 0, and μ, ν have no common atom. Let T be a CZO. For ν-a.e. x the number P(x) = ∫|x−y|^{−2n}dμ(y) is finite, and for these x and all f ∈ L²(μ) the Cauchy–Schwarz inequality and (0.1) give |T_{μ,δ}f(x)|² ≤ C_K²P(x)‖f‖²_{L²(μ)}. Integrate with respect to ν. ∎

**Fact 3 (dyadic lattices).** A *dyadic lattice* is a family 𝒟 = ⋃_{k∈ℤ}𝒟_k, where 𝒟_k is a partition of ℝⁿ into cubes of side 2^{−k} and every cube of 𝒟_k is a union of cubes of 𝒟_{k+1}. *There are dyadic lattices 𝒟¹,…,𝒟^{2ⁿ} such that every cube Q is contained in a cube P of one of them with ℓ(P) < 6ℓ(Q).*

*Proof.* Let n = 1. Let 𝒟⁰ consist of the intervals 2^{−k}([0,1)+j) and 𝒟¹ of the intervals 2^{−k}([0,1)+j+(−1)^k/3), j,k ∈ ℤ. The second family is a dyadic lattice, too, because 2^{−(k−1)}(j+(−1)^{k−1}/3) = 2^{−k}(2j−(−1)^k+(−1)^k/3), so that the end points of generation k−1 are end points of generation k. Let J = [a,a+h), and choose k with 3h ≤ 2^{−k} < 6h. An end point of an interval of 𝒟⁰_k and an end point of an interval of 𝒟¹_k have distance at least 2^{−k}/3 ≥ h. So the open interval (a,a+h) contains no end point of one of the two families, and then J is contained in one interval of this family. For n ≥ 2 take the 2ⁿ products of these families (one of the two in each coordinate, with the same k in all coordinates), and apply this to the n projections of Q, which have the same length. ∎

**Fact 4 (maximal function).** Let μ be a measure.
*(a) For every real t the set {Mμ > t} is open. So Mμ: ℝⁿ → [0,∞] is lower semicontinuous, and it is a Borel function.*
*(b) If σ is a finite measure and λ > 0, then |{Mσ > λ}| ≤ 3ⁿσ(ℝⁿ)/λ.*
*(c) If Mμ(x₀) < ∞, then ⟨μ⟩_Q ≤ (2|x−x₀|_∞+2)ⁿMμ(x₀) for all x and all cubes Q ∋ x with ℓ(Q) ≥ 1; and Mμ < ∞ almost everywhere.*

*Proof.* (a) For t < 0 the set is ℝⁿ. Let t ≥ 0 and Mμ(x) > t. There is a cube Q ∋ x with μ(Q) > t|Q|. If ε > 0 is small, then Q′ = (1+ε)Q satisfies μ(int Q′) ≥ μ(Q) > t|Q′|, since Q ⊂ int Q′. So x ∈ int Q′ ⊂ {Mμ > t}.

(b) Let K be a compact subset of {Mσ > λ}. By the proof of (a) every point of K lies in an open cube U with σ(U) > λ|U|. Finitely many of these open cubes cover K. Choose from this finite list, one after the other, a largest cube that is disjoint from the cubes chosen before. We get disjoint cubes U_1,…,U_N. Every cube U of the list meets some U_i with ℓ(U_i) ≥ ℓ(U), and then U ⊂ 3U_i. So |K| ≤ 3ⁿΣ|U_i| ≤ 3ⁿλ^{−1}Σσ(U_i) ≤ 3ⁿσ(ℝⁿ)/λ. Take the supremum over K.

(c) Let d = |x−x₀|_∞, x ∈ Q, ℓ(Q) ≥ 1, and let Q̂ be the cube with the centre of Q and the side ℓ(Q)+2d+1. Then |x₀−c_Q|_∞ ≤ d+ℓ(Q)/2 < ℓ(Q̂)/2, so x₀ ∈ Q̂ and ⟨μ⟩_Q ≤ (|Q̂|/|Q|)⟨μ⟩_{Q̂} ≤ (1+(2d+1)/ℓ(Q))ⁿMμ(x₀) ≤ (2d+2)ⁿMμ(x₀). For the second statement let R > 0 and |x|_∞ ≤ R. The averages over the cubes Q ∋ x with ℓ(Q) ≥ 1 are at most (2R+2|x₀|_∞+2)ⁿMμ(x₀). The cubes Q ∋ x with ℓ(Q) < 1 lie in L = [−R−1,R+1]ⁿ, so their averages are at most M(μ1_L)(x), and μ1_L is a finite measure. By (b), M(μ1_L) < ∞ a.e. ∎

**Fact 5 (singular measures have infinite density).** *For μ_sing-almost every x: sup{⟨μ⟩_Q: Q ∋ x, ℓ(Q) < r} = ∞ for every r > 0.*

*Proof.* Let Z be a Borel set with |Z| = 0 and μ_sing(ℝⁿ∖Z) = 0. Let 𝒟 be a dyadic lattice. For i,N ∈ ℕ let G be the set of all x ∈ Z such that ⟨μ⟩_P ≤ N for all P ∈ 𝒟 with x ∈ P and ℓ(P) ≤ 2^{−i}. Since 𝒟 is countable, G is a Borel set, and |G| = 0. Let η > 0 and let O ⊃ G be open with |O| < η. The maximal cubes among all P ∈ 𝒟 with ℓ(P) ≤ 2^{−i}, P ⊂ O and P ∩ G ≠ ∅ are disjoint, they cover G, and μ(P) ≤ N|P| for each of them. So μ(G) ≤ N|O| ≤ Nη, and hence μ(G) = 0. Every x ∈ Z for which the supremum is finite for some r > 0 lies in one of these countably many sets G. ∎

---

## 1. Theorem 1

### 1.1 Necessary bumps are controlled by a potential

For a measure σ put P_σ(x) = ∫|x−y|^{−2n}dσ(y) ∈ [0,∞].

**Lemma 1.** *Let (β,γ) be a necessary pair of bumps and let σ ≠ 0 be a measure. There is a constant C = C(β,γ,σ) < ∞ such that*

(1.1)  β_Q(σ) ≤ C|Q|P_σ(x) *and* γ_Q(σ) ≤ C|Q|P_σ(x) *for all cubes Q with σ(Q) > 0 and all x ∈ Q.*

*Proof.* Choose R₀ with σ(B(0,R₀)) > 0. For |x| ≤ R we have

(1.2)  P_σ(x) ≥ κ_R := (R+R₀)^{−2n}σ(B(0,R₀)) > 0.

Suppose that there is no such C for β. Then for every j ∈ ℕ there are a cube Q_j with σ(Q_j) > 0 and a point x_j ∈ Q_j with β_{Q_j}(σ) > 4^j|Q_j|P_σ(x_j). In particular 0 < P_σ(x_j) < ∞. (The cubes Q_j need not be different, and β_{Q_j}(σ) may be ∞.) Put

ν′ = Σ_{j≥1}2^{−j}P_σ(x_j)^{−1}δ_{x_j}.

By (1.2), ν′(B(0,R)) ≤ κ_R^{−1} for all R, so ν′ is locally finite. Moreover ∬|x−y|^{−2n}dσ(y)dν′(x) = Σ_j2^{−j} = 1. So (σ,ν′) ∈ 𝓗 ⊂ 𝓑 by Fact 2. Since (β,γ) is necessary, A := [σ,ν′]_{β,γ} < ∞. We have σ(Q_j) > 0 and ν′(Q_j) ≥ 2^{−j}P_σ(x_j)^{−1} > 0, so

β_{Q_j}(σ)·2^{−j}P_σ(x_j)^{−1}|Q_j|^{−1} ≤ β_{Q_j}(σ)⟨ν′⟩_{Q_j} ≤ β_{Q_j}(σ)γ_{Q_j}(ν′) ≤ A.

Hence 4^j|Q_j|P_σ(x_j) < β_{Q_j}(σ) ≤ A2^j|Q_j|P_σ(x_j), that is 2^j < A for all j ∈ ℕ. This is a contradiction. The proof for γ is the same, with the pair (ν′,σ) ∈ 𝓗. ∎

So a necessary bump of σ can be tested without the second measure of the pair. This is where the product structure of [μ,ν]_{β,γ} enters. The next corollary is all that we need.

**Corollary 1.** *Let μ,ν ≠ 0, and suppose that there is A < ∞ such that every cube Q with μ(Q)ν(Q) > 0 contains a point x with |Q|²P_μ(x)P_ν(x) ≤ A. Then [μ,ν]_{β,γ} < ∞ for every necessary pair (β,γ) of bumps.*

*Proof.* Multiply the inequalities (1.1) for β, σ = μ and for γ, σ = ν. ∎

### 1.2 The pair (μ°,ν°)

*The Cantor set.* For k ≥ 0 let 𝓘_k be the set of the 2^k intervals [a,a+4^{−k}] with a = Σ_{i=1}^kd_i4^{−i}, d_i ∈ {0,3}, and let 𝓘 = ⋃𝓘_k. For I = [a,a+4u] ∈ 𝓘_k, u = 4^{−k−1}, the intervals of 𝓘_{k+1} in I are [a,a+u] and [a+3u,a+4u]. We call the open interval G_I = (a+u,a+3u) the *gap* of I. Let C = ⋂_k⋃𝓘_k; the set [0,1]∖C is the disjoint union of the gaps G_I, I ∈ 𝓘. Let m be the probability measure on C with m(I) = 2^{−k} for I ∈ 𝓘_k. It has no atoms.

The left end points of the intervals of 𝓘_k are different integer multiples of 3·4^{−k}. Hence

(1.3)  two different intervals of 𝓘_k have distance at least 2·4^{−k}; a closed interval of length at most 2·4^{−k} meets at most two intervals of 𝓘_k.

(If it met three of them, its length would be at least 2·4^{−k}+4^{−k}+2·4^{−k}.)

*The points.* For I = [a,a+4u] ∈ 𝓘_k put z_I^− = a+(3/2)u and z_I^+ = a+(5/2)u. Let D be the set of all these points and F = C ∪ D. Then

(1.4)  G_I contains exactly two points of F, namely z_I^±. Their distance is u = 4^{−k−1}, and their distance from ℝ∖G_I is u/2. So dist(z_I^±,C) = 4^{−k}/8.

*The measures.* Let w_k = 2^k4^{−2nk} and

ν₁ = Σ_{k≥0}w_kΣ_{I∈𝓘_k}(δ_{z_I^−}+δ_{z_I^+}).

Let μ° and ν° be the images of m and ν₁ under s ↦ se_n, where e_n is the last unit vector. So both measures live on a segment of the x_n-axis. We have μ°(ℝⁿ) = 1 and ν°(ℝⁿ) = 2Σ_k2^kw_k = 2Σ_k4^{(1−2n)k} ≤ 2Σ_k4^{−k} = 8/3. Since μ° has no atoms, there is no common atom.

### 1.3 Proof of (i)

For x = se_n and y = te_n the kernel is (x_n−y_n)|x−y|^{−n−1} = κ(s−t) with κ(t) = t|t|^{−n−1}, t ≠ 0. We have κ′(t) = −n|t|^{−n−1} < 0 on both half-lines. For s ∉ C let G(s) = ∫κ(s−y)dm(y); the integral converges absolutely.

Let I ∈ 𝓘_k. For y ∈ C the numbers z_I^−−y and z_I^+−y have the same sign, because the interval [z_I^−,z_I^+] lies in the gap of I. Therefore

κ(z_I^−−y)−κ(z_I^+−y) = ∫_{z_I^−−y}^{z_I^+−y}n|t|^{−n−1}dt > 0.

If y ∈ C ∩ I, then |t| ≤ 4^{−k} in this integral, and it is at least 4^{−k−1}·n·4^{k(n+1)} = (n/4)4^{nk}. So G(z_I^−)−G(z_I^+) ≥ (n/4)4^{nk}m(I) = (n/4)4^{nk}2^{−k}: there is no cancellation in this difference, and the part of m outside of I only helps. By a²+b² ≥ (a−b)²/2,

G(z_I^−)²+G(z_I^+)² ≥ (n²/32)4^{2nk}4^{−k}.

Multiply by w_k = 2^k4^{−2nk} and sum over the 2^k intervals of 𝓘_k; the result is at least n²/32. So ∫G²dν₁ ≥ Σ_{k≥0}n²/32 = ∞.

Now let R be the Riesz transform of (i) and f = 1_{[−2,2)ⁿ}. Then f = 1 on supp μ° and ‖f‖²_{L²(μ°)} = 1. If x = z_I^±e_n, I ∈ 𝓘_k, and 0 < δ ≤ 4^{−k}/16, then |x−y| ≥ 2δ for all y ∈ supp μ° by (1.4), so R_{μ°,δ}f(x) = G(z_I^±). By Fatou's lemma liminf_{δ→0}∫|R_{μ°,δ}f|²dν° ≥ ∫G²dν₁ = ∞. So the operators R_{μ°,δ} are not uniformly bounded from L²(μ°) to L²(ν°). This is (i). For n = 1 the kernel is 1/(x−y). ∎

### 1.4 Mass bounds and holes

(1.5)  *m([s−r,s+r]) ≤ 4r^{1/2} for all s ∈ ℝ and r > 0.*

If r ≥ 1, this is clear. If 4^{−i−1} < r ≤ 4^{−i} with an integer i ≥ 0, then by (1.3) the interval meets at most two intervals of 𝓘_i, and m([s−r,s+r]) ≤ 2·2^{−i} = 4(4^{−i−1})^{1/2} < 4r^{1/2}.

(1.6)  *ν₁([p−r,p+r]) ≤ C(n)r^{2n−1/2} for all p ∈ C and r > 0.*

If r ≥ 1, this follows from ν₁(ℝ) ≤ 8/3. Let 4^{−i−1} < r ≤ 4^{−i}, i ≥ 0, and put i′ = max(i−1,0). Let I ∈ 𝓘_j and let z = z_I^+ or z = z_I^− be a point of [p−r,p+r]. By (1.4), 4^{−j}/8 ≤ |z−p| ≤ r ≤ 4^{−i}, so 4^{i−j} ≤ 8 < 16 and j ≥ i−1. So j ≥ i′, and I lies in an interval of 𝓘_{i′} that meets [p−r,p+r]. By (1.3) there are at most two such intervals (2r ≤ 2·4^{−i} ≤ 2·4^{−i′}), and each of them contains 2^{j−i′} intervals of 𝓘_j. Therefore

ν₁([p−r,p+r]) ≤ Σ_{j≥i′}2·2^{j−i′}·2w_j = 4·2^{i′}4^{−2ni′}Σ_{j≥i′}4^{(1−2n)(j−i′)} ≤ (16/3)(4^{−i′})^{2n−1/2} ≤ (16/3)(16r)^{2n−1/2},

because 2^{j−i′}2^j = 2^{i′}4^{j−i′} and 4^{−i′} ≤ 4·4^{−i} < 16r.

(1.7)  *Every interval J ⊂ ℝ of finite length ℓ > 0 contains a point s with |s−y| ≥ ℓ/96 for all y ∈ F.*

Let J′ be the open middle third of J.

*Case 1: J′ ∩ C = ∅.* Then J′ lies in a component of ℝ∖C, that is, in (−∞,0), in (1,∞) or in a gap. Such a component contains at most two points of F. So J′ contains an open interval of length at least ℓ/9 without points of F, and its midpoint s has distance at least ℓ/18 from F.

*Case 2: there is p ∈ J′ ∩ C.* Then (p−ℓ/3,p+ℓ/3) ⊂ J. If ℓ ≥ 6, let s = p+3ℓ/10 ∈ J. Since p ≥ 0, F ⊂ [0,1] and 1 ≤ ℓ/6, the distance of s from F is at least 3ℓ/10−ℓ/6 = 2ℓ/15. If ℓ < 6, let k ≥ 0 be the least integer with 4^{−k} < ℓ/3. Then 4^{−k} ≥ ℓ/12: for k = 0 this holds because ℓ < 6, and for k ≥ 1 because 4^{−(k−1)} ≥ ℓ/3. Let I = [b,b+4u] ∈ 𝓘_k be the interval that contains p, u = 4^{−k−1}, and let s = b+2u be its midpoint. Then |s−p| ≤ 2u < ℓ/3, so s ∈ J. By (1.4) the distance of s from F is u/2 = 4^{−k}/8 ≥ ℓ/96.

### 1.5 Proof of (ii)

We check the hypothesis of Corollary 1 for the pair (μ°,ν°). Let Q be a cube with μ°(Q) > 0 and ℓ = ℓ(Q). (We do not need ν°(Q) > 0.) Since Q meets the x_n-axis, J = {s: se_n ∈ Q} is an interval of length ℓ, and J ∩ C ≠ ∅. Choose p ∈ J ∩ C, let s ∈ J be the point in (1.7), and let x = se_n ∈ Q. Put r_j = 2^jℓ/96 for j ≥ 0. All y ∈ F satisfy |s−y| ≥ r₀, so F is covered by the sets {y: r_j ≤ |s−y| < 2r_j}, j ≥ 0. By (1.5)

P_{μ°}(x) = ∫|s−y|^{−2n}dm(y) ≤ Σ_{j≥0}r_j^{−2n}m([s−2r_j,s+2r_j]) ≤ Σ_{j≥0}4(2r_j)^{1/2}r_j^{−2n} ≤ C(n)ℓ^{1/2−2n}.

Since |s−p| ≤ ℓ = 96r₀ ≤ 96r_j, we have [s−2r_j,s+2r_j] ⊂ [p−98r_j,p+98r_j], and by (1.6)

P_{ν°}(x) = ∫|s−y|^{−2n}dν₁(y) ≤ Σ_{j≥0}r_j^{−2n}C(n)(98r_j)^{2n−1/2} = C(n)Σ_{j≥0}r_j^{−1/2} ≤ C(n)ℓ^{−1/2}.

Therefore |Q|²P_{μ°}(x)P_{ν°}(x) ≤ ℓ^{2n}·C(n)ℓ^{1/2−2n}·C(n)ℓ^{−1/2} = C(n), for cubes of all sizes and for all n ≥ 1. Corollary 1 gives (ii). ∎

### 1.6 The other assertions of Theorem 1

Let 𝒯 be a set of CZOs that contains the Riesz transform R of (i), and let 𝓑_𝒯 be the set of the pairs of measures without common atoms for which T_μ is bounded for all T ∈ 𝒯. (R is a CZO: it is bounded on L²(dx), and its kernel satisfies the conditions with ω(t) = C(n)t. If 𝒯 is the set of all CZOs, then 𝓑_𝒯 = 𝓑.) Let 𝓕 be a family of pairs of bumps such that for all pairs of measures without common atoms

(μ,ν) ∈ 𝓑_𝒯 ⟺ [μ,ν]_{β,γ} < ∞ for all (β,γ) ∈ 𝓕.

Let (β,γ) ∈ 𝓕. If (μ,ν) ∈ 𝓑, then (μ,ν) ∈ 𝓑_𝒯 because 𝓑 ⊂ 𝓑_𝒯, and so [μ,ν]_{β,γ} < ∞. So (β,γ) is necessary in the original sense, and (ii) gives [μ°,ν°]_{β,γ} < ∞. This holds for all (β,γ) ∈ 𝓕 (also if 𝓕 is empty). Hence (μ°,ν°) ∈ 𝓑_𝒯, and R_{μ°} is bounded, which contradicts (i). So there is no such family. A pair (β,γ) that is necessary and sufficient, for 𝓑 or for 𝓑_𝒯, would give the family 𝓕 = {(β,γ)}: the condition [μ,ν]_{β,γ} < ∞ would be equivalent to (μ,ν) ∈ 𝓑_𝒯. So there is no such pair. This proves Theorem 1. ∎

---

## 2. Theorem 2

By Fact 1 it is enough to prove the statement about μ_sing. Let μ and ν be measures without common atoms for which this statement is false. We construct a CZO T for which T_μ is not bounded; so (μ,ν) ∉ 𝓑.

**Step 1 (one lattice and a null set).** Let Z be a Borel set with |Z| = 0 and μ_sing(ℝⁿ∖Z) = 0. Then μ_sing(A) = μ(A) for all Borel sets A ⊂ Z. For a dyadic lattice 𝒟 and ε > 0 let B(𝒟,ε) be the set of all x ∈ Z such that for every r > 0 there is P ∈ 𝒟 with x ∈ P, ℓ(P) < r and ⟨μ⟩_P⟨ν⟩_P ≥ ε. Since 𝒟 is countable, B(𝒟,ε) is a Borel set.

Let x ∈ Z be a point for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 as ℓ(Q) → 0, Q ∋ x. There are η > 0 and cubes Q_i ∋ x with ℓ(Q_i) → 0 and ⟨μ⟩_{Q_i}⟨ν⟩_{Q_i} ≥ η. By Fact 3 there are P_i ⊃ Q_i with ℓ(P_i) < 6ℓ(Q_i) in the lattices 𝒟¹,…,𝒟^{2ⁿ}. Then ⟨μ⟩_{P_i}⟨ν⟩_{P_i} ≥ 36^{−n}η, and infinitely many P_i belong to the same lattice 𝒟^t. So x ∈ B(𝒟^t,36^{−n}η).

Hence the set of these points x is contained in the countable union of the sets B(𝒟^t,1/i), t ≤ 2ⁿ, i ∈ ℕ. By assumption it is not a μ_sing-null set. So there are 𝒟 = 𝒟^t and ε = 1/i with μ(B(𝒟,ε)) > 0, and there is a cube P₀ ∈ 𝒟 such that

E = B(𝒟,ε) ∩ P₀ satisfies μ(E) > 0 and |E| = 0.

**Step 2 (a sparse family that covers E infinitely often).** For P ∈ 𝒟, P ⊂ P₀, we define a family 𝓕(P). Since |E ∩ P| = 0, there is an open set O_P ⊃ E ∩ P with |O_P| ≤ |P|/2. Let 𝓕(P) be the set of the maximal cubes among all P′ ∈ 𝒟 with P′ ⊊ P, P′ ⊂ O_P and ⟨μ⟩_{P′}⟨ν⟩_{P′} ≥ ε. The cubes of 𝓕(P) are disjoint, their union has Lebesgue measure at most |P|/2, and they cover E ∩ P: if x ∈ E ∩ P, then there are arbitrarily small cubes P′ ∈ 𝒟 with x ∈ P′ and ⟨μ⟩_{P′}⟨ν⟩_{P′} ≥ ε, and the small ones lie in O_P and are strictly contained in P.

Put 𝓕₁ = 𝓕(P₀), 𝓕_{i+1} = ⋃_{P∈𝓕_i}𝓕(P) and 𝓢 = ⋃_{i≥1}𝓕_i. By induction the cubes of 𝓕_i are disjoint, they are contained in P₀, and they cover E. Every cube of 𝓕_{i+1} is strictly contained in a cube of 𝓕_i, so the families 𝓕_i have no common elements. For P ∈ 𝓢 let E_P = P∖⋃𝓕(P). Then |E_P| ≥ |P|/2, and the sets E_P, P ∈ 𝓢, are disjoint. (Let P ∈ 𝓕_i and P′ ∈ 𝓕_j be different cubes with i ≤ j that intersect. Then i < j and P′ is contained in a cube of 𝓕(P), so E_{P′} ∩ E_P = ∅.)

**Step 3 (the operator).** Let φ: ℝⁿ → [0,1] be smooth with φ = 1 on [0,1]ⁿ and φ = 0 outside of [−1,2]ⁿ. For P = z+[0,ℓ)ⁿ let φ_P(x) = φ((x−z)/ℓ). Put

K(x,y) = Σ_{P∈𝓢}|P|^{−1}φ_P(x)φ_P(y) for x ≠ y, and ⟨TF,G⟩ = Σ_{P∈𝓢}|P|^{−1}∫φ_PF dx∫φ_PG dx for F,G ∈ L²(dx).

*T is bounded on L²(dx).* The function φ_P vanishes outside of the closed cube P* with the centre of P and the side 3ℓ(P). Let M*F(x) be the supremum of the averages of |F| over all closed cubes that contain x. For x ∈ P the average of |F| over P* is at most M*F(x). Hence

Σ_{P∈𝓢}|P|^{−1}∫φ_P|F|dx∫φ_P|G|dx ≤ 9ⁿΣ_{P∈𝓢}|P|·inf_PM*F·inf_PM*G ≤ 2·9ⁿΣ_{P∈𝓢}∫_{E_P}M*F·M*G dx ≤ 2·9ⁿ‖M*F‖_{L²}‖M*G‖_{L²} ≤ C(n)‖F‖_{L²}‖G‖_{L²}.

*Kernel estimates.* If φ_P(x)φ_P(y) ≠ 0, then x,y ∈ P* and |x−y|_∞ ≤ 3ℓ(P). For fixed x and i at most 4ⁿ cubes P ∈ 𝒟 with ℓ(P) = 2^{−i} satisfy x ∈ P*. (In each coordinate the left end point of P lies in a closed interval of length 3ℓ(P), and it belongs to a translate of ℓ(P)ℤ.) So for x ≠ y

0 ≤ K(x,y) ≤ 4ⁿΣ{2^{in}: 2^i ≤ 3/|x−y|_∞} ≤ 2·4ⁿ(3/|x−y|_∞)ⁿ ≤ C(n)|x−y|^{−n}.

In the same way the sum of the absolute values of the gradients in x or in y is at most 4ⁿ‖∇φ‖_∞Σ{2^{i(n+1)}: 2^i ≤ 3/|x−y|_∞} ≤ C(n)|x−y|^{−n−1}. In a neighbourhood of a point (x,y) with x ≠ y only finitely many terms are different from 0, because ℓ(P) is bounded from below there and all P lie in P₀. So K is smooth off the diagonal. If |x−y| > 2|x−x′|, then all points of the segment from x to x′ have distance at least |x−y|/2 from y; so |K(x,y)−K(x′,y)| ≤ C(n)|x−x′||x−y|^{−n−1}. The kernel is symmetric. So the kernel conditions hold with ω(t) = C(n)t.

*K is the kernel of T.* Let F and G be bounded with compact supports of positive distance. Then ∬K(x,y)|F(y)||G(x)|dy dx < ∞, and Fubini's theorem gives ⟨TF,G⟩ = ∬K(x,y)F(y)G(x)dy dx. This holds for all such G, so TF(x) = ∫K(x,y)F(y)dy for a.e. x ∉ supp F.

So T is a CZO. It depends on the pair (μ,ν).

**Step 4 (T_μ is not bounded).** Let f = 1_{P₀}, so that ‖f‖²_{L²(μ)} = μ(P₀) < ∞. Let x ∈ P₀ be no atom of μ. All integrands are nonnegative, and χ(|x−y|/δ) → 1 as δ → 0 for y ≠ x. By Fatou's lemma, by μ({x}) = 0 and by φ_P ≥ 1_P, P ⊂ P₀,

liminf_{δ→0}T_{μ,δ}f(x) ≥ ∫_{P₀∖{x}}K(x,y)dμ(y) = Σ_{P∈𝓢}|P|^{−1}φ_P(x)∫_{P₀}φ_Pdμ ≥ A(x) := Σ_{P∈𝓢}⟨μ⟩_P1_P(x).

The set of the atoms of μ is countable, and it is a ν-null set, because μ and ν have no common atoms. So this holds for ν-a.e. x ∈ P₀. By Fatou's lemma again, and because the square of a sum of nonnegative numbers is at least the sum of the squares,

liminf_{δ→0}∫|T_{μ,δ}f|²dν ≥ ∫_{P₀}A²dν ≥ Σ_{P∈𝓢}⟨μ⟩_P²ν(P) = Σ_{P∈𝓢}⟨μ⟩_P⟨ν⟩_Pμ(P) ≥ εΣ_{i≥1}Σ_{P∈𝓕_i}μ(P) ≥ εΣ_{i≥1}μ(E) = ∞.

(For the equality: ⟨μ⟩_P²ν(P) = ⟨μ⟩_P·μ(P)ν(P)/|P|.) So (0.2) fails for T, and (μ,ν) ∉ 𝓑. This proves Theorem 2. ∎

---

## 3. Theorem 3

Here v = 1/Mμ, with v(x) = 0 if Mμ(x) = ∞. By Fact 4(a), v is a Borel function.

### 3.1 Proof of (a)

*v is locally bounded.* Let R > 0. Since μ ≠ 0, there is a cube Q₀ ⊃ B(0,R) with μ(Q₀) > 0. So Mμ ≥ ⟨μ⟩_{Q₀} > 0 on B(0,R), and v ≤ 1/⟨μ⟩_{Q₀} there. In particular v dx is a measure, and it has no atoms. So μ and v dx have no common atoms.

*v > 0 a.e.* By Fact 4(c), Mμ < ∞ a.e.

*⟨μ⟩_Q sup_Qv ≤ 1.* If μ(Q) = 0, the left side is 0, because v is bounded on Q. If μ(Q) > 0, then Mμ ≥ ⟨μ⟩_Q on Q and v ≤ 1/⟨μ⟩_Q on Q.

*(μ,v dx) ∉ 𝓑.* We show:

(3.1)  *Let x be a point with sup{⟨μ⟩_Q: Q ∋ x, ℓ(Q) < r} = ∞ for all r > 0. Then there are cubes Q_t ∋ x (for all large t) with ℓ(Q_t) → 0 as t → ∞ and ⟨μ⟩_{Q_t}⟨v⟩_{Q_t} > 4^{−1}9^{−n}.*

By Fact 5, μ_sing-a.e. x satisfies the hypothesis of (3.1). Suppose that (μ,v dx) ∈ 𝓑. By Theorem 2, ⟨μ⟩_Q⟨v⟩_Q → 0 as ℓ(Q) → 0, Q ∋ x, for μ_sing-a.e. x. Since μ_sing ≠ 0, some x has both properties. This contradicts (3.1).

*Proof of (3.1).* Let A₀ be the supremum of ⟨μ⟩_Q over all Q ∋ x with ℓ(Q) ≥ 1. By Fact 4(c), A₀ < ∞. For t > A₀ let ℓ_t = sup{ℓ(Q): Q ∋ x, ⟨μ⟩_Q > t}. This set of cubes is not empty by the assumption on x, and all its cubes have ℓ(Q) < 1; so they lie in the compact set L = x+[−1,1]ⁿ, and ℓ(Q)ⁿ < μ(Q)/t ≤ μ(L)/t. Hence 0 < ℓ_t ≤ (μ(L)/t)^{1/n} → 0 as t → ∞. By the definition of ℓ_t

(3.2)  ⟨μ⟩_R ≤ t for every cube R ∋ x with ℓ(R) > ℓ_t.

Choose Q_t ∋ x with ⟨μ⟩_{Q_t} > t and ℓ := ℓ(Q_t) > ℓ_t/2. Let x′ ∈ Q_t and let R be a cube with x′ ∈ R.

– Let ℓ(R) ≥ ℓ. Since |x−c_R|_∞ ≤ |x−x′|_∞+|x′−c_R|_∞ ≤ ℓ+ℓ(R)/2 < 2ℓ(R), the cube 4R contains x. Its side is at least 4ℓ > ℓ_t. So ⟨μ⟩_R ≤ 4ⁿ⟨μ⟩_{4R} ≤ 4ⁿt by (3.2).

– Let ℓ(R) < ℓ. Then R ⊂ Q̃ := 3Q_t, because |y−c_{Q_t}|_∞ ≤ |y−x′|_∞+ℓ/2 < 3ℓ/2 for y ∈ R. So ⟨μ⟩_R ≤ M(μ1_{Q̃})(x′).

Let λ = 2·9ⁿt ≥ 4ⁿt. If x′ ∈ Q_t and Mμ(x′) > λ, then there is a cube R ∋ x′ with ⟨μ⟩_R > λ. It is of the second kind, so M(μ1_{Q̃})(x′) > λ. The cube Q̃ contains x and has the side 3ℓ > ℓ_t; so μ(Q̃) ≤ 3ⁿt|Q_t| by (3.2). By Fact 4(b)

|{x′ ∈ Q_t: Mμ(x′) > λ}| ≤ 3ⁿμ(Q̃)/λ ≤ 9ⁿt|Q_t|/λ = |Q_t|/2.

So v ≥ 1/λ on a subset of Q_t of measure at least |Q_t|/2, ⟨v⟩_{Q_t} ≥ 1/(2λ), and ⟨μ⟩_{Q_t}⟨v⟩_{Q_t} > t/(2λ) = 1/(4·9ⁿ). ∎

### 3.2 Proof of (b)

Suppose that B := sup{β_Q(μ)/inf_QMμ: μ(Q) > 0} < ∞. (If μ(Q) > 0, then 0 < ⟨μ⟩_Q ≤ inf_QMμ, and inf_QMμ < ∞ because Mμ < ∞ a.e.) Then sup_Qv = 1/inf_QMμ. The function v is a locally bounded Borel function, v ≥ 0, and ∫_Qv dx > 0 for every cube Q, because v > 0 a.e. So for every cube Q with μ(Q) > 0

β_Q(μ)γ_Q(v dx) ≤ B inf_QMμ·C_γ sup_Qv = BC_γ.

So [μ,v dx]_{β,γ} ≤ BC_γ < ∞, and (μ,v dx) ∈ 𝓑, because (β,γ) is sufficient. This contradicts (a). Hence B = ∞. Since inf_QMμ ≥ ⟨μ⟩_Q, the supremum of β_Q(μ)/⟨μ⟩_Q is infinite, too. ∎

### 3.3 A chain of cubes

(3.3)  *Let β satisfy β_Q(σ) ≤ C₀β_{Q′}(σ) for Q ⊂ Q′, ℓ(Q′) ≤ 2ℓ(Q). Let R ⊂ R′ be cubes, σ(R) > 0, and let N ≥ 0 be an integer with ℓ(R′) ≤ 2^Nℓ(R). Then β_R(σ) ≤ C₀^Nβ_{R′}(σ).* (We assume C₀ ≥ 1, as we may.)

Indeed, let h_i = min(2^iℓ(R),ℓ(R′)), 0 ≤ i ≤ N. There are cubes R = R₀ ⊂ R₁ ⊂ … ⊂ R_N = R′ with ℓ(R_i) = h_i: if [a,a+h) ⊂ [a′,a′+h′) and h ≤ h₁ ≤ h′, then a₁ = max(a′,a+h−h₁) satisfies a′ ≤ a₁ ≤ a and a+h ≤ a₁+h₁ ≤ a′+h′, and we use this in each coordinate. Since σ(R_i) ≥ σ(R) > 0, all β_{R_i}(σ) are defined.

### 3.4 Proof of (c)

By the second property with λ = 1 and b = −a, β_Q(δ_a) = β_{Q−a}(δ₀). So let a = 0. Let Q′ be a cube with 0 ∈ int Q′, and suppose that β_{Q′}(δ₀) < ∞. Choose r > 0 with (−r,r)ⁿ ⊂ Q′, and an integer N with ℓ(Q′) ≤ 2^Nr.

Let Q be any cube with 0 ∈ Q and let λ = r/ℓ(Q). The cube λQ contains 0 and has the side r, so λQ ⊂ (−r,r)ⁿ ⊂ Q′. (If 0 ∈ [q,q+r), then −r < q ≤ 0 and q+r ≤ r.) The image of δ₀ under x ↦ λx is δ₀. By the second property and (3.3)

|Q|β_Q(δ₀) = |Q|λⁿβ_{λQ}(δ₀) = rⁿβ_{λQ}(δ₀) ≤ rⁿC₀^Nβ_{Q′}(δ₀).

So sup{β_Q(δ₀)/⟨δ₀⟩_Q: 0 ∈ Q} = sup{|Q|β_Q(δ₀): 0 ∈ Q} < ∞. But δ₀ is a finite singular measure, δ₀ ≠ 0, so this contradicts (b) for μ = δ₀. Hence β_{Q′}(δ₀) = ∞. ∎

### 3.5 Proof of (d)

*A Cantor measure on all scales.* For t > 0 and b ∈ ℝⁿ let m^{t,b} be the image of m under x ↦ tx+b. For j ≥ 0 let A_j be the set of the integers Σ_{i=0}^{j−1}d_i4^i, d_i ∈ {0,3} (A₀ = {0}). By the self-similarity of m

(3.4)  m = 2^{−jn}Σ_{a∈A_jⁿ}m^{4^{−j},4^{−j}a}.

Different elements of A_j are different multiples of 3, so their distance is at least 3.

For K ≥ 0 let m_K = 2^{Kn}m^{4^K,0}. It lives on [0,4^K]ⁿ. The restriction of m_{K+1} to [0,4^K]ⁿ is m_K: by (3.4) with j = 1, m_{K+1} = 2^{Kn}Σ_{a∈{0,3}ⁿ}m^{4^K,4^Ka}, and for a ≠ 0 the measure m^{4^K,4^Ka} lives on the cube 4^K(a+[0,1]ⁿ), which does not meet [0,4^K]ⁿ. So m_K ≤ m_{K+1}, and m_∞(A) = lim_Km_K(A) defines a measure on ℝⁿ whose restriction to [0,4^K]ⁿ is m_K for every K ≥ 0, and m_∞ vanishes outside of [0,∞)ⁿ. We have m_∞([0,4^K]ⁿ) = 2^{Kn}, so m_∞ is locally finite. It is singular, because every m_K is singular.

*m_∞ is a measure as in (a).* We have (m_∞)_sing = m_∞ ≠ 0. Let x₀ = (−1,…,−1) and let R ∋ x₀ be a cube with m_∞(R) > 0. Then R contains a point of [0,∞)ⁿ, so ℓ(R) > 1, and R ∩ [0,∞)ⁿ ⊂ [0,ℓ(R)]ⁿ. If 4^{K−1} < ℓ(R) ≤ 4^K, K ≥ 1, then ⟨m_∞⟩_R ≤ 2^{Kn}4^{−(K−1)n} = 4ⁿ2^{−Kn} ≤ 2ⁿ. So Mm_∞(x₀) ≤ 2ⁿ < ∞.

*The quotients.* Let Q* ⊃ [−1,2)ⁿ be a cube and suppose that β_{Q*}(m) < ∞. Let Q be a cube with m_∞(Q) > 0, let k ∈ ℤ be the integer with 4^{k−1} < ℓ(Q) ≤ 4^k, and choose K ≥ max(k,0) so large that Q ∩ [0,∞)ⁿ ⊂ [0,4^K]ⁿ. By (3.4) with j = K−k

m_K = 2^{Kn}2^{−(K−k)n}Σ_{a∈A_jⁿ}m^{4^k,4^ka} = 2^{kn}Σ_{a∈A_jⁿ}m^{4^k,4^ka}.

The measure m^{4^k,4^ka} lives on the cube S_a = 4^k(a+[0,1]ⁿ). If a ≠ a′, then in some coordinate the projections of S_a and S_{a′} have distance at least 3·4^k−4^k = 2·4^k > ℓ(Q). So Q meets at most one of the cubes S_a, and exactly one, because m_∞(Q) = m_K(Q) > 0. Let S_a be this cube and b = 4^ka. Then m_∞ = 2^{kn}m^{4^k,b} on Q.

Put Q̃ = 4^{−k}(Q−b). It has the side 4^{−k}ℓ(Q) ∈ (1/4,1] and meets [0,1]ⁿ, so Q̃ ⊂ [−1,2)ⁿ ⊂ Q*. (If [q,q+h) with h ≤ 1 contains a point of [0,1], then q > −1 and q+h ≤ 2.) By the locality of β, by homogeneity, by the second property and by (3.3), with an integer N such that 4ℓ(Q*) ≤ 2^N,

β_Q(m_∞) = β_Q(2^{kn}m^{4^k,b}) = 2^{kn}β_Q(m^{4^k,b}) = 2^{kn}4^{−kn}β_{Q̃}(m) ≤ 2^{−kn}C₀^Nβ_{Q*}(m).

(m(Q̃) = m^{4^k,b}(Q) > 0.) On the other hand, Q and S_a intersect and have sides at most 4^k, so there is a cube R ⊃ Q ∪ S_a with ℓ(R) = 3·4^k. Hence for all x ∈ Q

Mm_∞(x) ≥ m_∞(S_a)/|R| ≥ 2^{kn}/(3·4^k)ⁿ = 3^{−n}2^{−kn}.

So β_Q(m_∞) ≤ 3ⁿC₀^Nβ_{Q*}(m) inf_QMm_∞ for all cubes Q with m_∞(Q) > 0, where N does not depend on Q. This contradicts (b) for μ = m_∞. Hence β_{Q*}(m) = ∞. ∎

---

## 4. Proposition 4

For j ∈ ℕ let y_j = je₁ and x_j = (j+2^{−j})e₁, and let

μ = Σ_{j≥1}δ_{y_j}, ν = Σ_{j≥1}4^{−jn}δ_{x_j}.

Both measures are locally finite. Since 0 < 2^{−j} ≤ 1/2, no x_i is an integer multiple of e₁, and there is no common atom.

*(μ,ν) ∈ 𝓑.* Let T be a CZO, f ∈ L²(μ) and f_j = f(y_j), so that ‖f‖²_{L²(μ)} = Σ|f_j|². We have |x_i−y_i| = 2^{−i} and |x_i−y_j| ≥ |i−j|−1/2 ≥ |i−j|/2 for i ≠ j. By (0.1) and the Cauchy–Schwarz inequality

|K_δ(x_i,y_i)f_i| ≤ C_K2^{in}|f_i|,  |Σ_{j≠i}K_δ(x_i,y_j)f_j|² ≤ C_K²Σ_{j≠i}(|i−j|/2)^{−2n}‖f‖² ≤ C(n)C_K²‖f‖².

Therefore ‖T_{μ,δ}f‖²_{L²(ν)} = Σ_i4^{−in}|Σ_jK_δ(x_i,y_j)f_j|² ≤ 2C_K²Σ_i|f_i|²+2C(n)C_K²‖f‖²Σ_i4^{−in} ≤ C(n)C_K²‖f‖², uniformly in δ > 0.

*The supremum.* Let Q_j = je₁+[0,2^{1−j})ⁿ. It contains y_j and x_j. So ⟨μ⟩_{Q_j} ≥ 2^{(j−1)n} and ⟨ν⟩_{Q_j} ≥ 4^{−jn}2^{(j−1)n}, and ⟨μ⟩_{Q_j}⟨ν⟩_{Q_j} ≥ 4^{−n}. Let θ: (0,∞) → [1,∞) be nondecreasing with ∫_1^∞dt/(tθ(t)) < ∞. Then θ is unbounded, because otherwise the integral would be infinite. So θ(t) → ∞ as t → ∞, and

⟨μ⟩_{Q_j}⟨ν⟩_{Q_j}θ(max{⟨μ⟩_{Q_j},⟨ν⟩_{Q_j}}) ≥ 4^{−n}θ(2^{(j−1)n}) → ∞ as j → ∞. ∎

---

## 5. Verdicts

| Statement | Verdict | Idea of the proof |
|---|---|---|
| Theorem 1 (i) | VALID (independently proved) | in each gap of the Cantor set there are two point masses; the difference of the values of the transform at these two points has no cancellation |
| Theorem 1 (ii) | VALID (independently proved) | gliding hump: for a necessary pair each factor can be tested with a sum of point masses, and Hilbert–Schmidt pairs are in 𝓑; so β_Q(σ) ≤ C_σ∣Q∣P_σ(x) for all x ∈ Q |
| Theorem 1, consequences (pairs, families, 𝓑_𝒯) | VALID (independently proved) | 𝓑 ⊂ 𝓑_𝒯, so "necessary for 𝓑_𝒯" implies "necessary" |
| Theorem 2 | VALID (independently proved) | a Lebesgue null set can be covered infinitely often by the cubes of one sparse family; the smooth sparse operator of this family is a CZO |
| Theorem 3 (a) | VALID (independently proved) | almost maximal cubes with ⟨μ⟩_Q > t and the weak type inequality give ⟨μ⟩_Q⟨1/Mμ⟩_Q ≥ 4^{−1}9^{−n}; then Theorem 2 |
| Theorem 3 (b) | VALID (independently proved) | sup_Q(1/Mμ) = 1/inf_QMμ |
| Theorem 3 (c) | VALID (independently proved) | dilation invariance of δ₀ and a chain of cubes |
| Theorem 3 (d) | VALID (independently proved) | (b) for the Cantor measure that is self-similar on all scales, large and small |
| Proposition 4 | VALID (independently proved) | a sum of dipoles δ_{y_j}, 4^{−jn}δ_{x_j} with ∣x_j−y_j∣ = 2^{−j} |

---

## 6. Remarks

**Remark 1 (the two readings of "bounded").** *Suppose that (0.2) holds for every CZO T (N may depend on T). Then either ν = 0, or ∫_{|x−y|>δ}|x−y|^{−2n}dμ(y) < ∞ for all x and all δ > 0. So T_{μ,δ}f(x) converges absolutely for all f ∈ L²(μ) and all x, and (0.2) holds for all f ∈ L²(μ).* So for 𝓑 it does not matter how the definition in the statements is read. (I did not examine this for a single operator; nothing below needs it.)

Proof. Let φ be smooth, 0 ≤ φ ≤ 1, φ = 1 on [−1,1]ⁿ, φ = 0 outside of [−2,2]ⁿ, and H(x,y) = Σ_{i∈ℤ}2^{−in}φ(2^{−i}x)φ(2^{−i}y). As in Section 2, Step 3, this is the kernel of a CZO: the cubes 2^i[−1,1)ⁿ have the disjoint subsets 2^i[−1,1)ⁿ∖2^{i−1}[−1,1)ⁿ of proportion 1−2^{−n} ≥ 1/2, and only the terms with 2^i ≥ |x−y|_∞/4 are different from 0, so that the series for H and for its gradient converge geometrically off the diagonal. If 2^{i−1} < max(|x|_∞,|y|_∞) ≤ 2^i, then H(x,y) ≥ 2^{−in} ≥ 2^{−n}max(|x|,|y|)^{−n}. Let ν(B(0,R)) > 0 and δ < R. For R′ > 3R put f(y) = |y|^{−n}1_{3R<|y|<R′}. For |x| < R and 3R < |y| < R′ we have |x−y| > 2R > 2δ. So the operator applied to f is at least 2^{−n}∫|y|^{−n}f dμ on B(0,R), and (0.2) gives 2^{−n}‖f‖²_{L²(μ)}ν(B(0,R))^{1/2} ≤ N‖f‖_{L²(μ)}. Let R′ → ∞: ∫_{|y|>3R}|y|^{−2n}dμ(y) ≤ 4ⁿN²/ν(B(0,R)) < ∞. This implies the first claim (if |y| > 2|x|, then |x−y| ≥ |y|/2; on bounded sets |x−y|^{−2n} ≤ δ^{−2n}). Then f_i = f1_{|f|≤i}1_{B(0,i)} satisfies T_{μ,δ}f_i → T_{μ,δ}f everywhere, and Fatou's lemma completes the proof.

**Remark 2 (Theorem 1 holds for many classes).** The proof of (ii) uses the necessity of (β,γ) only for pairs in 𝓗 (Hilbert–Schmidt pairs), and one measure of these pairs is purely atomic. So Theorem 1 holds for every class 𝓧 of pairs with 𝓗 ⊂ 𝓧 and (μ°,ν°) ∉ 𝓧. Examples: the class for a single Riesz transform; the class for all operators with |K(x,y)| ≤ C|x−y|^{−n}, bounded on L²(dx), without any smoothness; the class of all pairs without common atoms for which the sparse forms are uniformly bounded, that is N₂(μ,ν) < ∞ in the notation of the paper. In the last case 𝓗 ⊂ 𝓧, because Σ{|Q|^{−1}: x,y ∈ Q ∈ 𝒟} ≤ C(n)|x−y|^{−n} for every dyadic lattice, and (μ°,ν°) ∉ 𝓧 by Theorem 1.4 of the paper. The proof also gives a little more than the statement: for all n ≥ 1 both measures live on a segment of a line, μ° has no atoms, and ν° is purely atomic.

**Remark 3 (more information in Lemma 1).** For a necessary pair the lemma gives, for each measure σ ≠ 0 separately, β_Q(σ) ≤ C_σ|Q|inf_{x∈Q}∫|x−y|^{−2n}dσ(y). If σ has holes of proportional size in all cubes, the right side is comparable with the average with a tail Σ_{k≥0}2^{−kn}⟨σ⟩_{2^kQ}. So for such measures σ a necessary bump is at most a constant (which depends on σ) times an average with a tail; it cannot contain an additional logarithm.

**Remark 4 (Theorem 2).** The operator in the proof has a positive, symmetric kernel that is smooth off the diagonal, with ω(t) = C(n)t, and the test function is the indicator of one cube. So the conclusion of Theorem 2 holds already if sup_{δ>0}‖T_{μ,δ}1_P‖_{L²(ν)} and sup_{δ>0}‖T_{ν,δ}1_P‖_{L²(μ)} are finite for all these operators T and all cubes P. The norm of T on L²(dx) and the constants in its kernel estimates depend only on n; only the family 𝓢 depends on the pair (μ,ν).

**Remark 5 (Theorem 3 (a)).** By (3.1) limsup⟨μ⟩_Q⟨v⟩_Q ≥ 4^{−1}9^{−n} at every point x where the averages of μ are unbounded. So the violation of the conclusion of Theorem 2 is uniform. The value 1/∞ = 0 of v is used on a null set; this should be said in the statement.

**Remark 6 (Theorem 3 (b)).** The hypothesis on γ is used only for the one function u = 1/Mμ, and the sufficiency of (β,γ) only for the one pair (μ,(Mμ)^{−1}dx).

**Remark 7 (Theorem 3 (c)): the homogeneity is not needed, "interior" is needed.** The proof of (c) does not use β_Q(tσ) = tβ_Q(σ). For a point a ∈ Q ∩ ∂Q the conclusion can fail. Example: let Φ be a Young function with ∫^∞dt/Φ(t) < ∞, let γ be the Orlicz bump (c times the norm of the density in L^Φ(Q), and ∞ if σ has a singular part on Q), and let β be the same bump, except that β_Q(σ) = ⟨σ⟩_Q if σ restricted to Q is a multiple of a point mass at a point of Q ∩ ∂Q. The three properties hold; for the third one note that int Q ⊂ int Q′, so if σ restricted to Q′ is a multiple of a point mass at a point of ∂Q′ and σ(Q) > 0, then this point lies on ∂Q. The pair (β,γ) is sufficient: if μ,ν ≠ 0 and [μ,ν]_{β,γ} < ∞, then for all large cubes Q neither μ nor ν has a singular part on Q (μ(int Q) > 0, so μ restricted to Q is not a point mass on ∂Q), and the usual Orlicz bump theorem applies. But β_Q(δ₀) = 1 for Q = [0,1)ⁿ.

**Remark 8 (Theorem 3 (d) holds for more cubes).** *Under the assumptions of (d), β_Q(m) = ∞ for every cube Q with m(Q) > 0.* Proof: every hyperplane {x_i = c} is an m-null set, because the one-dimensional Cantor measure has no atoms; so m(int Q) > 0, and there is x ∈ supp m ∩ int Q. For large j the cube S = 4^{−j}(a+[0,1]ⁿ), a ∈ A_jⁿ, of generation j that contains x satisfies Q″ := 4^{−j}(a+[−1,2)ⁿ) ⊂ Q. The other cubes of generation j have distance at least 2·4^{−j} from S in the maximum norm, so they do not meet Q″, and m = 2^{−jn}m^{4^{−j},4^{−j}a} on Q″. Hence β_{Q″}(m) = 2^{−jn}4^{jn}β_{[−1,2)ⁿ}(m) = ∞ by (d), and (3.3) gives β_Q(m) = ∞. So the restriction to cubes Q ⊃ [−1,2)ⁿ in the statement is not needed.

**Remark 9 (normalization of the bumps on the sheet).** The definition requires β_Q(σ) ≥ ⟨σ⟩_Q. The norm in L^Φ(Q) and the number ⟨σ⟩_QΛ_Q(σ) of the sheet satisfy this only up to a constant factor: ⟨u⟩_Q ≤ Φ^{−1}(1)‖u‖_{L^Φ(Q)} by Jensen's inequality, and Λ_Q(σ) ≥ c > 0. One has to multiply them by a constant. The remark after Theorem 3 is correct: ⟨Φ(u/λ)⟩_Q ≤ 1 for λ = sup_Qu/Φ^{−1}(1); and with u = s, ⟨s⟩_Q ≤ (sup_Qs)^{1/2}⟨s^{1/2}⟩_Q ≤ (sup_Qs)^{1/2}A^{−1}(1)‖s^{1/2}‖_{L^A(Q)}, so that ⟨σ⟩_QΛ_Q(σ) ≤ ⟨s⟩_Q²/‖s^{1/2}‖²_{L^A(Q)} ≤ A^{−1}(1)² sup_Qs. Here Φ^{−1}(1) = max{t: Φ(t) ≤ 1}.

**Remark 10 (Proposition 4).** The integral condition on θ is used only to conclude that θ(t) → ∞. So the supremum is infinite for every nondecreasing unbounded θ ≥ 1. For a bounded θ it is finite for all pairs in 𝓑, because the A₂ condition is necessary (paper, Section 1.1). The measures can be chosen finite: let y_j = je₁, x_j = (j+4^{−j})e₁, μ = Σ_{j≥1}2^{−j}δ_{y_j} and ν = Σ_{j≥1}2^j4^{−2jn}δ_{x_j}. The part of T_{μ,δ} with i ≠ j is of Hilbert–Schmidt type, because |x_i−y_j| ≥ 1/2 and both measures are finite. For i = j we have |K_δ(x_i,y_i)|²μ({y_i})ν({x_i}) ≤ C_K²4^{2in}·2^{−i}·2^i4^{−2in} = C_K². And for Q_j = je₁+[0,2·4^{−j})ⁿ the product of the averages is at least 4^{−n}, while ⟨μ⟩_{Q_j} ≥ 2^{−j}4^{jn}2^{−n} ≥ 2^{j−n} → ∞.

**Remark 11 (wording).** (1) In the family version of Theorem 1 the family may be empty; the proof covers this. (2) For 𝓑_𝒯 the words "necessary" and "sufficient" have to be read with 𝓑_𝒯 in place of 𝓑. (3) In (d), "β as in (c)" includes that there is γ such that (β,γ) is a pair as in (b).

---

## 7. Addendum (not asked for): Theorem 1 with absolutely continuous measures

The pair in Section 1 is singular. One may ask whether exact bumps exist at least for weights. They do not.

**Theorem 1′.** *For every n ≥ 1 there are nonnegative functions w,v ∈ L¹(ℝⁿ) with bounded supports such that μ° = w dx and ν° = v dx satisfy (i) of Theorem 1 and*
*(ii′) [μ°,ν°]_{β,γ} < ∞ for every pair (β,γ) of bumps such that [μ,ν]_{β,γ} < ∞ for all absolutely continuous pairs (μ,ν) ∈ 𝓑.*
*So no pair of bumps, and no family of pairs of bumps, describes the absolutely continuous pairs in 𝓑, even if the bumps are defined only for absolutely continuous measures. The same holds for 𝓑_𝒯 as in Theorem 1.*

**7.1 The pair.** We keep 𝓘_k, C, G_I, κ of Section 1. For I = [a,a+4u] ∈ 𝓘_k, u = 4^{−k−1}, let

y_I^− = a+(7/5)u, z_I^− = a+(9/5)u, z_I^+ = a+(11/5)u, y_I^+ = a+(13/5)u.

Let Y_k = {y_I^±: I ∈ 𝓘_k}, Z_k = {z_I^±: I ∈ 𝓘_k}, Y = ⋃Y_k, Z = ⋃Z_k, F = C ∪ Y ∪ Z, and g(p) = 4^{−k} for p ∈ Y_k ∪ Z_k. These four points and the two end points of G_I have mutual distances at least 2u/5 = 4^{−k}/10. So

(7.1)  |p−q| ≥ g(p)/10 for p ∈ Y ∪ Z, q ∈ F, q ≠ p; and |p−q| ≥ max(g(p),g(q))/10 for p,q ∈ Y ∪ Z, p ≠ q.

Let a_k = 2^{−k}/((k+1)(k+2)), b_k = (k+1)2^k4^{−2nk}, μ₁ = Σ_ka_kΣ_{p∈Y_k}δ_p and ν₁ = Σ_kb_kΣ_{p∈Z_k}δ_p. We have |Y_k| = |Z_k| = 2^{k+1}, μ₁(ℝ) = 2 and ν₁(ℝ) ≤ 2Σ(k+1)4^{−k} = 32/9. For I ∈ 𝓘_k

(7.2)  μ₁(I) = Σ_{j≥k}2^{j−k}·2a_j = 2·2^{−k}Σ_{j≥k}1/((j+1)(j+2)) = 2·2^{−k}/(k+1).

Let θ = θ(n) ∈ (0,1/5000] be small; it is fixed in 7.4. For p ∈ Y ∪ Z let B_p = pe_n+θg(p)[−1/2,1/2)ⁿ and let λ_p be the normalized Lebesgue measure on B_p. Put

μ° = Σ_ka_kΣ_{p∈Y_k}λ_p, ν° = Σ_kb_kΣ_{p∈Z_k}λ_p.

These are finite absolutely continuous measures with bounded supports. For x ∈ B_p we have |x_n−p| ≤ θg(p)/2 and |x−pe_n| ≤ √nθg(p)/2.

**7.2 Mass bounds and holes.** Let ρ(r) = 1+max(0,log₄(1/r)).

(7.3)  *μ₁([p−r,p+r]) ≤ 48r^{1/2}/ρ(r) and ν₁([p−r,p+r]) ≤ C(n)r^{2n−1/2}ρ(r) for p ∈ C, r > 0.*

For r ≥ 1 this follows from the total masses. Let 4^{−i−1} < r ≤ 4^{−i}, i ≥ 0, i′ = max(i−1,0). If q ∈ Y_j ∪ Z_j and |q−p| ≤ r, then 4^{−j}/10 ≤ r ≤ 4^{−i} by (7.1), so j ≥ i−1 and j ≥ i′. As in the proof of (1.6), [p−r,p+r] contains at most 4·2^{j−i′} points of Y_j, and as many of Z_j. So

μ₁([p−r,p+r]) ≤ Σ_{j≥i′}4·2^{j−i′}a_j = 4·2^{−i′}/(i′+1), ν₁([p−r,p+r]) ≤ Σ_{j≥i′}4·2^{j−i′}b_j = 4·2^{i′}4^{−2ni′}Σ_{h≥0}(i′+1+h)4^{(1−2n)h} ≤ (64/9)(i′+1)(4^{−i′})^{2n−1/2}.

Here 2^{−i′} ≤ 4·2^{−i−1} < 4r^{1/2}, 4^{−i′} < 16r, i′+1 ≤ i+1 ≤ ρ(r), and ρ(r) < i+2 ≤ 3(i′+1).

(7.4)  *Every interval J of finite length ℓ > 0 contains a point s with |s−y| ≥ ℓ/240 for all y ∈ F.*

The proof is that of (1.7). In Case 1 a component of ℝ∖C contains at most four points of F, and we get the distance ℓ/30. In Case 2 with ℓ < 6 the midpoint of I has the distance u/5 = 4^{−k}/20 ≥ ℓ/240 from F.

**7.3 The potentials.** *There is A = A(n) such that every cube Q with μ°(Q)ν°(Q) > 0 contains a point x that has a positive distance from supp μ° ∪ supp ν° and satisfies |Q|²P_{μ°}(x)P_{ν°}(x) ≤ A.*

Let ℓ = ℓ(Q) and let J be the projection of Q to the x_n-axis. The cube Q meets B_y and B_z for some y ∈ Y, z ∈ Z. So there are y′,z′ ∈ J with |y′−y| ≤ θg(y)/2, |z′−z| ≤ θg(z)/2. Let s ∈ J be the point in (7.4), and let x be a point of Q with x_n = s.

Let p ∈ Y ∪ Z. Let q be one of the points y, z with q ≠ p, and q′ the corresponding point of J. By (7.1), max(g(p),g(q))/10 ≤ |p−q| ≤ |p−s|+|s−q′|+|q′−q| ≤ |p−s|+ℓ+θg(q)/2, so g(p)/20 ≤ |p−s|+ℓ ≤ 241|p−s|, because ℓ ≤ 240|p−s|. So θg(p)/2 ≤ |p−s|/2, and for all x′ ∈ B_p

(7.5)  |x−x′| ≥ |s−x′_n| ≥ |s−p|−θg(p)/2 ≥ |s−p|/2 ≥ ℓ/480.

So x has a positive distance from the supports, and P_{μ°}(x) ≤ 4ⁿ∫|s−p|^{−2n}dμ₁(p), P_{ν°}(x) ≤ 4ⁿ∫|s−p|^{−2n}dν₁(p).

Similarly max(g(y),g(z))/10 ≤ |y−z| ≤ ℓ+θ max(g(y),g(z)), so g(y) ≤ 20ℓ. The point y lies in an interval of 𝓘 of length g(y), so there is p₀ ∈ C with |y−p₀| ≤ g(y) ≤ 20ℓ, and |s−p₀| ≤ ℓ+θg(y)/2+20ℓ ≤ 22ℓ. Let r_j = 2^jℓ/240 and R_j = 2r_j+22ℓ. Then [s−2r_j,s+2r_j] ⊂ [p₀−R_j,p₀+R_j], ℓ ≤ R_j ≤ 5300r_j and R_j ≤ 2^{j+5}ℓ. Hence ρ(R_j) ≤ ρ(ℓ) ≤ ρ(R_j)+(j+5)/2 ≤ (j+4)ρ(R_j). Since |s−p| ≥ r₀ for all p ∈ F, (7.3) gives

∫|s−p|^{−2n}dμ₁(p) ≤ Σ_{j≥0}r_j^{−2n}·48R_j^{1/2}/ρ(R_j) ≤ C(n)ρ(ℓ)^{−1}Σ_{j≥0}(j+4)r_j^{1/2−2n} ≤ C(n)ℓ^{1/2−2n}/ρ(ℓ),

∫|s−p|^{−2n}dν₁(p) ≤ Σ_{j≥0}r_j^{−2n}·C(n)R_j^{2n−1/2}ρ(R_j) ≤ C(n)ρ(ℓ)Σ_{j≥0}r_j^{−1/2} ≤ C(n)ℓ^{−1/2}ρ(ℓ).

The product of these two bounds and of |Q|² = ℓ^{2n} is C(n).

**7.4 Proof of (i).** Let K(ξ) = ξ_n|ξ|^{−n−1} for ξ ∈ ℝⁿ∖{0}, so K(te_n) = κ(t) and |∇K(ξ)| ≤ (n+2)|ξ|^{−n−1}. Let U(x) = ∫K(x−x′)dμ°(x′) for x at a positive distance from supp μ°, and G(s) = ∫κ(s−p)dμ₁(p) for s ∈ Z.

*Comparison of U and G.* Let z ∈ Z_k, x ∈ B_z, p ∈ Y and x′ ∈ B_p. By (7.1) the vectors x−x′ and (z−p)e_n differ by at most √nθ max(g(z),g(p)) ≤ 10√nθ|z−p|. If 10√nθ ≤ 1/2, then the segment between them stays in {|ξ| ≥ |z−p|/2}, and |K(x−x′)−κ(z−p)| ≤ c_nθ|z−p|^{−n}. So

|U(x)−G(z)| ≤ c_nθ∫|z−p|^{−n}dμ₁(p).

Let r_j = 2^j4^{−k}/10. By (7.1), |z−p| ≥ r₀ for p ∈ Y, and there is p₀ ∈ C with |z−p₀| ≤ 4^{−k} ≤ 10r_j. Since 12r_j ≤ 2^{j+1}4^{−k}, we have k+1 = ρ(4^{−k}) ≤ (j+2)ρ(12r_j), and (7.3) gives

∫|z−p|^{−n}dμ₁(p) ≤ Σ_{j≥0}r_j^{−n}·48(12r_j)^{1/2}/ρ(12r_j) ≤ C(k+1)^{−1}Σ_{j≥0}(j+2)r_j^{1/2−n} ≤ c′_nH_k, H_k := 4^{nk}2^{−k}/(k+1),

because n ≥ 1 > 1/2.

*The main term.* Let I ∈ 𝓘_k. No point of Y lies in [z_I^−,z_I^+], and z_I^+−z_I^− = 4^{−k}/10. As in 1.3, κ(z_I^−−p)−κ(z_I^+−p) is positive for all p ∈ Y, and it is at least n(4^{−k}/10)4^{k(n+1)} = (n/10)4^{nk} for p ∈ Y ∩ I. By (7.2), G(z_I^−)−G(z_I^+) ≥ (n/5)H_k.

*Conclusion.* Now fix θ = θ(n) so small that in addition 10√nθ ≤ 1/2 and 2c_nc′_nθ ≤ n/10. Then U(x)−U(x̃) ≥ (n/10)H_k for all x ∈ B_{z_I^−}, x̃ ∈ B_{z_I^+}. So |U| ≥ (n/20)H_k on all of B_{z_I^−} or on all of B_{z_I^+}. Each of these cubes has the ν°-measure b_k. Therefore

∫U²dν° ≥ Σ_{k≥0}2^kb_k(n/20)²H_k² = Σ_{k≥0}(n/20)²/(k+1) = ∞.

By (7.1), for z ∈ Z_k, x ∈ B_z and x′ ∈ B_p, p ∈ Y, we have |x−x′| ≥ |z−p|/2 ≥ 4^{−k}/20. So with f = 1_{[−2,2)ⁿ} (which is 1 on supp μ°) the truncated integrals at x are equal to U(x) for δ ≤ 4^{−k}/40, and Fatou's lemma gives (i) as in 1.3.

**7.5 Proof of (ii′) and of the consequences.** Let (β,γ) be as in (ii′). *Let σ ≠ 0 be an absolutely continuous measure. There is C such that β_Q(σ) ≤ C|Q|P_σ(x) and γ_Q(σ) ≤ C|Q|P_σ(x) for all cubes Q with σ(Q) > 0 and all x ∈ Q with dist(x,supp σ) > 0.* The proof is that of Lemma 1. We only replace δ_{x_j} by the normalized Lebesgue measure λ′_j on a cube x_j+[0,ε_j)ⁿ ⊂ Q_j, where ε_j ≤ 1 is so small that √nε_j ≤ dist(x_j,supp σ)/2. For x in this cube and y ∈ supp σ we have |x−y| ≥ |x_j−y|/2, hence P_σ(x) ≤ 4ⁿP_σ(x_j). So ν′ = Σ_j2^{−j}P_σ(x_j)^{−1}λ′_j is absolutely continuous and locally finite, and ∬|x−y|^{−2n}dσ(y)dν′(x) ≤ 4ⁿ; the rest is unchanged. Together with 7.3 this proves (ii′). The consequences follow as in 1.6. ∎

*Programs.* `code_blind_A/check_pair.py` tests, for n = 1, 2, 3 and random cubes of side 4^{−6} to 300, the holes (1.7) and (7.4), the boundedness of |Q|²P_μP_ν on all scales and the lower bounds for the testing integral (for 7.1 with point masses in place of the cubes B_p). `code_blind_A/check_constants.py` tests single inequalities: (1.5), (1.6), (7.3) with the constants of the proofs, the bound 4^{−1}9^{−n} in (3.1) in two examples, the self-similarity used in 3.5 in exact arithmetic, and the comparisons of ρ in 7.3 and 7.4. No violation was found. No proof depends on the programs.

---

## 8. Comparison with `constructor_A.md`

This section was written after Sections 0–7 were finished and saved (9:52 AM Pacific time); only then was `constructor_A.md` opened. Sections 0–7 were not changed afterwards.

### 8.1 Result

The statements are the same. I checked every proof in `constructor_A.md` line by line and found **no error in the proofs** of Theorem 1, Theorem 2, Theorem 3 (a)–(d) and Proposition 4. The inaccuracies in 8.3 concern the summary and the comments, not the proofs. So all statements now have two proofs that were found separately. The main idea of Theorem 1 (ii), a gliding hump with sums of point masses, is the same in both files. The pair for n ≥ 2 in Theorem 1, the proof of Theorem 2 and the pair in Proposition 4 are different. The proofs of Theorem 3 (b), (c), (d) are nearly the same.

### 8.2 Differences

| Item | `constructor_A.md` | this file |
|---|---|---|
| Theorem 1, the pair | two pairs: for n ≥ 2 the Lebesgue measure on [0,1]^{n−1}×{0} and point masses above it; for n = 1 the Cantor measure and one point mass in each gap, chosen where the transform is large | one pair for all n: the Cantor measure on the x_n-axis and two point masses in each gap; no choice is needed, because the difference of the two values is estimated. For n = 1 the two pairs are almost the same |
| Theorem 1 (i) for n ≥ 2 | the kernel is positive for the pair | the kernel changes sign; the lower bound comes from monotonicity on the axis |
| Lemma 1 | the same idea (gliding hump, sums of point masses, Hilbert–Schmidt operators), but σ has to be porous; the bound is the average with a tail P_Q(σ) | no hypothesis on σ ≠ 0; the bound is ∣Q∣P_σ(x) for every x ∈ Q. This contains the constructor's lemma: if x is the point of the hole, then ∣Q∣P_σ(x) ≤ C(κ)P_Q(σ) |
| the A₂ estimate with tails | Lemma 2, a general criterion (growth of order s and 2n−s), for all cubes | direct computation for the cubes that meet the support of μ° |
| Theorem 2 | a priori bound for all finite sparse forms (Lemma 3, by a gliding hump), then a finite sparse family; it is sparse because ⟨μ⟩_P doubles, so ⟨μ⟩_P → ∞ is needed | one operator from one infinite sparse family; it is sparse because of open sets of small Lebesgue measure around the null set; ⟨μ⟩_P → ∞ is not needed |
| Theorem 3 (a) | centred cubes Q(x,t_j) with almost maximal averages among the sides ≥ t_j; Mμ is a countable supremum | cubes that contain x with ⟨μ⟩_Q > t and almost maximal side; Mμ is lower semicontinuous |
| Theorem 3 (b) | the same | the same |
| Theorem 3 (c) | the same idea | the same idea |
| Theorem 3 (d) | the same measure m_∞; first β_{3G}(m_∞) for the construction cubes G, then all cubes | the same measure m_∞; all cubes at once |
| Proposition 4 | dipoles of the fixed size 1/2 with the masses 2^j and 2^{−j} | dipoles of the size 2^{−j} with the masses 1 and 4^{−jn} |
| measures with densities | "Not claimed: an analogue of (1) for measures with densities" | Theorem 1′ in Section 7 proves this analogue |

### 8.3 Inaccuracies in `constructor_A.md` (none of them affects a proof)

1. **"on *every* singular measure" is too strong.** Item (3) at the beginning and the paragraph "No homogeneous bump" say that a sufficient bump β, with γ as in (b), exceeds the averages by an unbounded factor on every singular measure. Theorem 3 (b) has the hypothesis Mμ(x) < ∞ for at least one x, and it cannot be omitted.
*Example.* Let γ_Q(σ) = ‖s‖_{L^∞(Q)} if σ = s dx on Q, and γ_Q(σ) = ∞ if σ has a singular part on Q. Let β_Q(σ) = γ_Q(σ) if Mσ ≢ ∞, and β_Q(σ) = ⟨σ⟩_Q if Mσ ≡ ∞. These are bumps, and γ_Q(u dx) ≤ sup_Qu. The pair is sufficient. Indeed, let μ,ν ≠ 0 and [μ,ν]_{β,γ} < ∞. Then ν = v dx, and ‖v‖_{L^∞(Q)} ≥ ε > 0 for all cubes Q that contain a certain cube Q₀. Suppose that Mμ ≡ ∞. For a.e. x ∈ Q₀ the averages of μ over the cubes Q ∋ x with ℓ(Q) < 1 are bounded (Fact 4(b)); so there are cubes Q_i ∋ x with ⟨μ⟩_{Q_i} → ∞ and ℓ(Q_i) ≥ 1, hence ℓ(Q_i) → ∞, because μ is locally finite. For large i we have Q₀ ⊂ 4Q_i and β_{4Q_i}(μ)γ_{4Q_i}(ν) ≥ 4^{−n}⟨μ⟩_{Q_i}ε → ∞, a contradiction. So Mμ ≢ ∞, β_Q(μ) = γ_Q(μ), and μ, ν have densities w, v with ‖w‖_{L^∞(Q)}‖v‖_{L^∞(Q)} ≤ C for all Q with μ(Q)ν(Q) > 0. This is stronger than the Orlicz bump condition with Φ(t) = t², so (μ,ν) ∈ 𝓑. But the singular measure μ = Σ_{j≥1}4^{jn}δ_{2^je₁} satisfies Mμ ≡ ∞ (the cubes [−2^{j+1},2^{j+1})ⁿ have averages at least 2^{jn}4^{−n}), and so β_Q(μ) = ⟨μ⟩_Q for all Q.
One should write "on every measure μ with μ_sing ≠ 0 and Mμ ≢ ∞".

2. **The summary of (c) and (d) leaves out hypotheses.** Item (3) at the beginning mentions only homogeneity and invariance. The third property (β_Q(σ) ≤ C₀β_{Q′}(σ) for Q ⊂ Q′, ℓ(Q′) ≤ 2ℓ(Q)) is needed for point masses, and locality is used for Cantor measures. Without the third property (c) is false: let γ be an Orlicz bump (∞ if there is a singular part on Q), and let β be the same bump except that β_Q(σ) = ⟨σ⟩_Q if σ restricted to Q is a multiple of the point mass at the centre of Q. This β is homogeneous, invariant and local. The pair is sufficient: if μ,ν ≠ 0, [μ,ν]_{β,γ} < ∞ and μ had a singular part, then one could move a large cube a little such that μ restricted to it is not a multiple of the point mass at its centre, and the supremum would be ∞. But β_Q(δ_{c_Q}) = |Q|^{−1}, and c_Q is an interior point. The statement (c) itself is correct, since it contains the third property.

3. **Homogeneity is not used in (c)**, neither here (Remark 7) nor in the constructor's proof. It can be moved to (d).

4. **Proof of (d), finiteness of Mm_∞(x).** "It is covered by at most C(n) cubes of 𝒢_k" is not literally true, because x lies in no cube of 𝒢_k. Only the part of the cube that carries m_∞ is covered; this is what is needed.

5. **The meaning of T_{μ,δ}f for f ∈ L²(μ)** is not explained when the integral diverges; see 0.1 and Remark 1. The proofs are not affected: the estimate in Lemma 1 holds with absolute convergence for all f ∈ L²(σ), and the other proofs use bounded functions with compact supports or the function 1 on a measure with compact support.

6. **Literature for Theorem 3 (a).** By duality, the boundedness of T_μ from L²(w dx) to L²((Mw)^{−1}dx) is the inequality ‖T^th‖_{L²(w)} ≤ C‖h‖_{L²(Mw)}. For densities its failure for p = 2 is contained in C. Pérez, *Weighted norm inequalities for singular integral operators*, J. London Math. Soc. (2) 49 (1994), 296–308, doi:10.1112/jlms/49.2.296 (abstract: the inequality holds with M^{[p]+1}w and fails with M^{[p]}w; so for p = 2 it fails even with M²w). This is more precise than the reference to Reguera and Thiele, who treat the weak type inequality for p = 1. I checked only the abstract.

### 8.4 The steps that the constructor lists for an auditor

1. *Lemma 1.* Correct. If |a_j| ≤ R, porosity gives κℓ(Q_j) ≤ |a_j−x₀|, so large cubes do not occur for bounded a_j, and small cubes are harmless, because the integral in t_j is bounded from below by ∫(|x|+R′)^{−2n}dσ > 0. The estimate for the pair (σ,τ) uses only |K| ≤ C_K|x−y|^{−n}, so it holds for every CZO.
2. *Lemma 2 for cubes far from E.* Correct. With d = max{ℓ,dist(c,E)} all balls B(c,2^jd), j ≥ −1, have radii at least dist(c,E)/2, also the ball B(c,d/2), which may contain a point mass of ν.
3. *Porosity.* Correct, for n = 1 and for n ≥ 2. (In a numerical test the largest hole in an interval was at least 0.13ℓ for n = 1; the text claims ℓ/256. For n = 2 it was at least 0.28ℓ.)
4. *Theorem 2.* Correct: Borel measurability, the passage to one lattice, the sparseness of finite subfamilies, and the use of (2) for the cube R.
5. *(4) and (5) in Theorem 3 (a).* Correct, also for infinite μ: only (3) is used for large cubes, and the weak type inequality is applied to the finite measure μ restricted to Q(x,4t).
6. *m_∞ for negative k.* Correct; it agrees with 3.5.

### 8.5 Suggestions for a final text

- State (3) in the summary with the hypothesis Mμ ≢ ∞, and mention the third property.
- State (c) without homogeneity, and (d) for all cubes Q with m(Q) > 0 (Remark 8).
- One can use one pair for all n (Section 1.2), or keep the constructor's pair for n ≥ 2, for which the kernel is positive and the lower bound in (i) is immediate.
- Theorem 1′ (Section 7) answers the question that the constructor leaves open for densities: also for weights no pair and no family of pairs of bumps is exact. It was not among the blind statements, and nobody else has checked it. It needs its own audit before it is used.

*Programs written after `constructor_A.md` was opened:* `code_blind_A/check_constructor.py` (constructor's pairs for n = 1, 2: holes, boundedness of P_Q(μ)P_Q(ν), growth of the testing integral; inequality (7.5) and the bound of 7.3 for the pair of Section 7) and `code_blind_A/check_saturation.py` (for n = 1 the maximum of P_Q(μ)P_Q(ν) does not grow with the generation). No violation was found.
