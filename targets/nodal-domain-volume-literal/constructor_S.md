Curated by Paata Ivanisvili

# N093, printed question: is vol(G_0) finite almost surely, and is there a tail estimate? (constructor S, version 2)

Version 2: Tuesday 29 December 2026, 20:34 PT. (Version 1 of 20:27 PT is in old/; new in version 2: exact quotation from the journal, spectral measure with full support in Theorem 1, Theorems 2 and 3, table of the open classes.)

## 1. Status

**DISPROVED as printed, in every dimension m >= 2.**
* The probability P{vol(G_0) < oo} need not be 1. For m >= 3 it is < 1 even for the Bargmann-Fock field (literature, Theorem 3). For m = 2 it can be < 1, and as small as we like, for real-analytic fields whose spectral measure has full support R^2 and whose covariance tends to 0 along every line that is not parallel to one fixed direction (Theorem 1, new).
* There is no tail estimate. For m = 2 this is so even for isotropic fields with nonnegative covariance that tends to 0 and with a spectral density: there vol(G_0) is finite almost surely, but P{vol(G_0) > t} can decay more slowly than any given function (Theorem 2, new).
* *Not claimed:* anything about P{vol(G_0) < oo} for planar fields whose covariance tends to 0 and changes sign, in particular for the random plane wave (Section 8).

## 2. The printed sentence and the hypotheses in force

Source: F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205-278. I compared the journal PDF (pp. 206-208) with arXiv:1507.02017v1 (pp. 2-4): the passages are identical.

* p. 206, Section 1.1 "The translation invariant case": "Suppose F: R^m -> R is a continuous Gaussian random function with translation-invariant distribution [...]" (spectral measure ρ, covariance k(x-y)). The dimension m is arbitrary in the whole section.
* p. 207: "**Theorem 1.** Suppose that the spectral measure ρ of a continuous Gaussian translation-invariant function F satisfies the following conditions: (ρ1) ∫|λ|^4 dρ(λ) < ∞; (ρ2) ρ has no atoms; (ρ3) ρ is not supported on a linear hyperplane. Then there exists a constant ν ≥ 0 such that [...]. Furthermore, ν > 0 provided that (ρ4) there exist a finite compactly supported Hermitian measure μ with spt(μ) ⊂ spt(ρ) and a bounded domain D ⊂ R^m such that Fμ|_{∂D} < 0 and (Fμ)(u_0) > 0 for some u_0 ∈ D."
* p. 208, Section 1.1.3 "What can be said about the constant ν?": "It is worth noting that the limiting constant ν̄ equals the expectation E{vol(G_0)^{-1}}, where G_0 is the connected component of R^m \ Z(F) containing the origin (or any other given point in R^m). The random variable vol(G_0) is, perhaps, even more mysterious than N(R;F). **Our theorem shows that P{vol(G_0) < +∞} > 0, but we still do not even know how to prove that this probability is 1, not mentioning any efficient tail estimate for its distribution.**"

So the hypotheses in force are exactly those of "our theorem", (ρ1)-(ρ4), for every m. The sentence does not repeat them; it names no dimension, no special field, no decay of the covariance, no density and no support condition. Measures on spheres are mentioned in Section 1.1.2 as examples for (ρ4), the plane wave (Lebesgue measure on the circle) in Sections 1.6.2 and 1.6.3 in connection with the constant ν, not with vol(G_0). The only remark on degenerate measures is in 1.1.2: "The measures not satisfying (ρ4) have to be very degenerate. In particular, the support of any measure not satisfying (ρ4) has to be contained in a quadratic hypersurface in R^m." All measures below satisfy (ρ4); in Theorems 1-3 they have full support.

## 3. Claims

**Setting.** F: R^m -> R, m ≥ 2, is a continuous centred Gaussian function with translation-invariant law, E F(x)F(y) = k(x-y), k(x) = ∫ e^{2πi x·λ} dρ(λ), ρ a finite symmetric Borel measure. Z(F) = {F = 0}; G_0 is the component of R^m \ Z(F) that contains the origin. (ρ1)-(ρ4) are the conditions of Section 2.

**Theorem 1.** Let m ≥ 2, ε > 0, and let ω: [1,∞) -> (0,1) with ω(t) -> 0 as t -> ∞. There is an F with (ρ1)-(ρ4) such that
 (A) P{vol(G_0) = ∞} ≥ 1-ε;
 (B) P{t < vol(G_0) < ∞} ≥ ω(t) for all sufficiently large t.
Moreover spt ρ = R^m, the sample paths are real-analytic, and |k(x)| ≤ k(0) exp(-x_1²) for all x ∈ R^m.

**Theorem 2** (m = 2). Let ω be as in Theorem 1. There is an F on R² with isotropic law, k ∈ C^∞, k ≥ 0, k(x) -> 0 as |x| -> ∞, and with an absolutely continuous ρ with spt ρ = R² (so (ρ1)-(ρ4) hold), such that vol(G_0) < ∞ almost surely and P{vol(G_0) > t} ≥ ω(t) for all sufficiently large t.

**Theorem 3** (m ≥ 3; a consequence of Duminil-Copin, Rivera, Rodriguez and Vanneuville 2023). For the Bargmann-Fock field on R^m, k(x) = exp(-|x|²/2), one has P{vol(G_0) = ∞} > 0.

**Corollary.** For no m ≥ 2 do (ρ1)-(ρ4) imply P{vol(G_0) < ∞} = 1, or any upper bound for P{t < vol(G_0) < ∞} that tends to 0 as t -> ∞ and depends only on m (or is of a form fixed in advance). The infimum of P{vol(G_0) < ∞} over all F with (ρ1)-(ρ4) is 0; by Theorem 1 of the source it is not attained.

**Ledger.** Theorem 1: [proved], elementary. Theorem 2: tail [proved], elementary; finiteness by Alexander's theorem (or by Theorem `bounded` of the project paper `nodal-domains-bounded`). Theorem 3: [proved], given the cited theorem.

## 4. Proof of Theorem 1

**Construction.** Let γ be the Gaussian law on R with ∫e^{2πisu}dγ(u) = K(s) := e^{-s²}. Let A_0, A_j, B_j (j ≥ 1), A'_i, B'_i (3 ≤ i ≤ m), A''_j, B''_j (j ≥ 1) be independent centred stationary Gaussian processes on R with covariance K and continuous paths. Let v_1, v_2, ... be a dense sequence in R^{m-1} with |v_j| ≤ j. Let σ > 0 and 1 = ε_1 > ε_2 > ... > 0 (chosen below). Write x = (x_1,x'), x' = (x_2,...,x_m) and

 F(x) = σA_0(x_1) + Σ_{j≥1} 2^{-j}[A_j(x_1)cos(2πε_j x_2) + B_j(x_1)sin(2πε_j x_2)] + Σ_{i=3}^m [A'_i(x_1)cos(2πx_i) + B'_i(x_1)sin(2πx_i)]
  + Σ_{j≥1} 2^{-j}[A''_j(x_1)cos(2πv_j·x') + B''_j(x_1)sin(2πv_j·x')].

E sup_{|s|≤S}|A_0(s)| < ∞ for every S; so the series converge almost surely uniformly on {|x_1| ≤ S} for every S, F is continuous, and by dominated convergence almost surely
 (1) sup_{x'}|F(s,x') - F(0,x')| -> 0 as s -> 0.
F is centred Gaussian with covariance k(x-y),
 k(x) = K(x_1)·[σ² + Σ_j 4^{-j}cos(2πε_j x_2) + Σ_{i≥3}cos(2πx_i) + Σ_j 4^{-j}cos(2πv_j·x')],
so its law is translation-invariant, |k(x)| ≤ k(0)e^{-x_1²}, and ρ = γ ⊗ κ, where κ is a discrete measure on R^{m-1} with atoms at 0, ±ε_j e_2, ±e_i (i ≥ 3) and ±v_j.

**Conditions.** As the v_j are dense and spt γ = R, spt ρ = R^m; this gives (ρ3). (ρ1): Σ4^{-j}|v_j|^4 < ∞. (ρ2): ρ({(u,v)}) = γ({u})κ({v}) = 0. (ρ4): let μ = (½-m)δ_0 + ½Σ_{i=1}^m(δ_{e_i}+δ_{-e_i}); its Fourier integral ½-m+Σ_i cos 2πx_i is ½ at 0, and on the boundary of D = {|x_i| < ½ for all i} it is at most ½-m+(m-1)-1 = -3/2. *Analyticity:* the processes A_j etc. extend to entire functions with E sup_{|z|≤S}|A_j(z)| = C(S) < ∞ (K is entire), and |cos(2πv_j·z')| ≤ e^{2πhj} for |Im z'| ≤ h; for 2πh < log 2 the series converges locally uniformly in {|Im z'| < h}, so F extends holomorphically to a neighbourhood of R^m.

**(A).** Let S_0 = Σ_{j≥1}2^{-j}(|A_j(0)|+|B_j(0)|+|A''_j(0)|+|B''_j(0)|) + Σ_{i≥3}(|A'_i(0)|+|B'_i(0)|). The law of (A_0(0),S_0) depends neither on σ nor on the ε_j; S_0 < ∞ and A_0(0) ≠ 0 almost surely. Fix σ with P{σ|A_0(0)| > S_0} ≥ 1-ε. On this event F(0,x') has the sign of A_0(0) and |F(0,x')| ≥ σ|A_0(0)|-S_0 > 0 for all x' ∈ R^{m-1}. By (1) there is δ > 0 such that F ≠ 0 on (-δ,δ)×R^{m-1}. This set is connected, contains the origin and has infinite volume, and it lies in G_0. This proves (A) for every choice of the ε_j.

**(B), Step 1: a large finite domain.** Write ‖a‖ = sup_{|s|≤1}|a(s)|, c(s) = m-3/2+(3/2)s², M = 100m. For J ≥ 1 let Ω_J be the event that
 ‖σA_0+Mc‖ ≤ 1, ‖2^{-J}A_J-M‖ ≤ 1, ‖2^{-J}B_J‖ ≤ 1, ‖A'_i-M‖ ≤ 1 and ‖B'_i‖ ≤ 1 (3 ≤ i ≤ m), and
 Σ_{j≠J}2^{-j}(‖A_j‖+‖B_j‖) + Σ_{j≥1}2^{-j}(‖A''_j‖+‖B''_j‖) ≤ 1 (first sum over j ≥ 1, j ≠ J).
On Ω_J, for |x_1| ≤ 1 and all x' ∈ R^{m-1},
 (2) |F(x) - M·b(x)| ≤ 3+2(m-2)+1 = 2m, where b(x) = cos(2πε_J x_2) + Σ_{i=3}^m cos(2πx_i) - c(x_1).
Let Π_J = {|x_1| < 1, |x_2| < 1/(2ε_J), |x_i| < ½ (3 ≤ i ≤ m)}. On ∂Π_J either |x_1| = 1, then c = m and b ≤ (m-1)-m = -1; or one of the m-1 cosines is -1, then b ≤ (m-2)-1-(m-3/2) = -3/2. So F ≤ -M+2m < 0 on ∂Π_J.
Let δ_m ∈ (0,½) with cos(2πδ_m) ≥ 1-1/(10m), and Q_J = {|x_1| ≤ 1/5, |x_2| ≤ 1/(16ε_J), |x_i| ≤ δ_m (3 ≤ i ≤ m)}. On Q_J
 b ≥ cos(π/8)+(m-2)(1-1/(10m))-(m-3/2)-(3/2)/25 ≥ 0.92-0.1-0.5-0.06 = 0.26, so F ≥ 26m-2m > 0.
Q_J is connected and contains the origin, so Q_J ⊂ G_0 ⊂ Π_J on Ω_J. With a_m = (2/5)(1/8)(2δ_m)^{m-2} > 0 we get
 (3) P{a_m/ε_J ≤ vol(G_0) < ∞} ≥ p_J := P(Ω_J).

**Step 2: p_J > 0, and p_J does not depend on the ε_j.** The second statement is clear, since Ω_J is defined by the processes A, B alone.
*Lemma 0.* For every continuous a: [-1,1] -> R and η > 0 we have P{‖A_0-a‖ < η} > 0.
*Proof.* The topological support of a centred Gaussian measure on a separable Banach space is the closure of its Cameron-Martin space H (Bogachev, Gaussian Measures, Theorem 3.6.1). The space here is C[-1,1], and H contains the functions s -> K(s-s'), |s'| ≤ 1. If a finite signed measure ν on [-1,1] annihilates them, then 0 = ∬K(s-s')dν(s)dν(s') = ∫|ν^(u)|²dγ(u), ν^(u) = ∫e^{2πisu}dν(s). So ν^ = 0 and ν = 0. By the Hahn-Banach theorem H is dense in C[-1,1]. ∎
The conditions in Ω_J on A_0, on A_J, on B_J, on each A'_i and B'_i, and the last one are independent. The first ones have positive probability by Lemma 0. For the last one choose n with Σ_{j>n}2^{-j}·4E‖A_0‖ ≤ ¼; by Markov's inequality the terms with j > n have a sum ≤ ½ with probability at least ½, and independently of this the finitely many processes with j ≤ n that occur have norms ≤ 1/8 with positive probability (then their terms have a sum ≤ ½). So p_J > 0.

**Step 3: choice of the ε_j.** We may assume that ω is non-increasing (replace ω(t) by sup_{t'≥t}ω(t')). Let t_J = a_m/(2ε_J). Put ε_1 = 1, and for J ≥ 2 choose ε_J ∈ (0,ε_{J-1}/2] so small that ω(t_J) ≤ p_{J+1}. This is possible, because p_{J+1} > 0 does not depend on the ε_j. If J ≥ 3 and t_{J-1} ≤ t < t_J, then by (3)
 P{t < vol(G_0) < ∞} ≥ P{2t_J ≤ vol(G_0) < ∞} ≥ p_J ≥ ω(t_{J-1}) ≥ ω(t).
As t_J -> ∞, (B) holds for all t ≥ t_2. ∎

## 5. Proof of Theorem 2

**Construction.** Let q ∈ C_c^∞(R²) be radial, q ≥ 0, q(x) = 0 for |x| ≥ 1/4, ∫q² = 1, and let G = q*W with white noise W on R². G is a smooth isotropic centred Gaussian field with covariance k_0 = q*q ≥ 0, k_0(0) = 1, k_0(x) = 0 for |x| ≥ ½. Hence the restrictions of G to finitely many sets with pairwise distances ≥ ½ are independent. Let G_1, G_2, ... be independent copies of G, T_1 = 1, T_{i+1} = N_iT_i with odd integers N_i ≥ N_* (an absolute constant, Lemma 2), chosen below, and
 F(x) = Σ_{j≥1} 2^{-j}G_j(x/T_j).
Derivatives of all orders converge locally uniformly (E sup_{|x|≤S}|∂^αG| < ∞, T_j ≥ 1), so F ∈ C^∞; its law is isotropic, and k(x) = Σ4^{-j}k_0(x/T_j) ≥ 0. For |x| ≥ T_i the terms with j ≤ i vanish, so k(x) ≤ Σ_{j>i}4^{-j} -> 0. The spectral measure has the density Σ4^{-j}T_j²|q^(T_jλ)|², which is positive almost everywhere because q^ is a real-analytic function ≢ 0; moreover ∫|λ|^p dρ = Σ4^{-j}T_j^{-p}∫|λ|^p|q^|² < ∞ for all p ≥ 0. So (ρ1)-(ρ3) hold, spt ρ = R², and (ρ4) holds as in Section 4.

**Finiteness.** k ≥ 0 and k(x) -> 0, so by K. S. Alexander (Ann. Probab. 24 (1996), 1653-1674, Theorem 3.4: for a stationary C¹ Gaussian field on R² with nonnegative covariance that tends to 0 at infinity almost surely all components of all level sets are bounded) all components of {F = 0} are bounded. Then all nodal domains are bounded: otherwise, by ergodicity and because -F has the law of F, almost surely both {F > 0} and {F < 0} have an unbounded component, D_+ and D_-. Let W be the component of the complement of the closure of D_+ that contains D_-, and let γ be a component of {F = 0} contained in ∂W. As ∇F ≠ 0 on {F = 0} almost surely and γ is bounded, γ is a closed curve, and D_+ and W lie on different sides of it. So one of them is bounded, a contradiction. A second reference with complete proofs: Theorem `bounded` in `paper/nodal-domains-bounded` of this project, with ρ_0 = ρ (its hypotheses: no atoms, ∫|λ|^8dρ < ∞, density bounded below near 0; here the density is ≥ ¼|q^(λ)|² and q^(0) > 0).

**Squares.** For i ≥ 1 the *i-squares* are the closed squares T_i(z+[-½,½]²), z ∈ Z² (z is the index). As N_i is odd, every (i+1)-square is a union of N_i² i-squares. Two i-squares are *adjacent* if they share a side, *-adjacent* if they are different and share a point. The *diameter* of a set of i-squares is the largest ℓ^∞ distance of two indices. Paths and *-paths consist of different squares; connected and *-connected sets are defined in the same way.

Fix J ≥ 2 and ℓ > 0. For j < J a j-square Q is *blocked* if min_{x∈Q} 2^{-j}G_j(x/T_j) ≤ -ℓ/J. The probability of this is at most ε := P{min_{[-½,½]²}G ≤ -ℓ/J}, and ε -> 0 as ℓ -> ∞ (J fixed). *Good* squares: a 1-square is good if it is not blocked. For 2 ≤ i ≤ J-1 an i-square Q is good if (a) it is not blocked and (b) among the (i-1)-squares contained in 3Q (same centre, three times the side) there is no *-connected set of bad (= not good) squares of diameter ≥ N_{i-1}/10. Let b_i be the probability that a given i-square is bad.

*Independence.* By induction the event {Q is good} depends only on the restrictions of the fields G_j(·/T_j), j ≤ i, to the 1.5T_i-neighbourhood of Q (ℓ^∞ distance), since T_i + 1.5T_{i-1} ≤ 1.5T_i. For i-squares with pairwise index distances ≥ 5 these neighbourhoods have pairwise distances ≥ 4T_i-3T_i = T_i > T_j/2; so the events that they are good are independent.

*Lemma 1.* Let b_i ≤ b and 8b^{1/81} ≤ 1. For n ≥ 1 the probability that a given i-square Q belongs to a *-connected set of bad i-squares of diameter ≥ n is at most (8b^{1/81})^{n/2}.
*Proof.* Such a set contains a square whose index has distance ≥ n/2 from that of Q. So there is a *-path of h = ⌈n/2⌉ bad squares starting at Q. There are at most 8^{h-1} *-paths of this length, and each contains at least h/81 squares with pairwise index distances ≥ 5; these are bad independently of each other. The probability is at most 8^{h}b^{h/81} ≤ (8b^{1/81})^{n/2}. ∎

*Lemma 2.* There are absolute constants N_* and b_* > 0 with 8b_*^{1/81} ≤ ¼ such that, if all N_i ≥ N_* and 2ε ≤ b_*, then b_i ≤ 2ε for 1 ≤ i ≤ J-1; moreover 9N²(8(2ε)^{1/81})^{N/20} ≤ ε for all N ≥ N_*.
*Proof.* b_1 ≤ ε. Let b_{i-1} ≤ 2ε =: b ≤ b_*, N = N_{i-1}. By Lemma 1 (diameter ≥ N/10, at most 9N² squares in 3Q) b_i ≤ ε + 9N²(8b^{1/81})^{N/20} = ε + 9N²a^{N/1620} with a = 8^{81}b. If a ≤ ½ and N ≥ N_* := 3240, then 9N²a^{N/1620} ≤ 9N²2^{2-N/1620}a² ≤ C_0a² = C_0 8^{162}b² with C_0 = sup_{N≥3240}9N²2^{2-N/1620} < ∞, and this is ≤ ½b if b_* is small enough. So 9N²(8b^{1/81})^{N/20} ≤ ½·2ε = ε and b_i ≤ 2ε. ∎

We say that an i-square P is *surrounded* if there is a finite *-connected set S of bad i-squares such that the centre of P lies in a bounded component of the complement of the union of S (closed squares). If 2ε ≤ b_*, the probability of this is at most 16(2ε)^{1/81}: a horizontal ray from the centre of P to the right and one to the left must meet S; so, if P has the index 0, S contains squares with indices (r,0) and (-r',0), r, r' ≥ 1, and has diameter ≥ r+1; by Lemma 1 the probability is at most Σ_{r≥1}y^{(r+1)/2} = y/(1-y^{1/2}) ≤ 2y with y = 8(2ε)^{1/81} ≤ ¼.

*Lemma 3.* Let 2 ≤ i ≤ J, N = N_{i-1}, and let Q be an i-square such that among the (i-1)-squares contained in Q there is no *-connected set of bad ones of diameter ≥ N/10.
 (1) There are a path of good (i-1)-squares in Q from the left to the right side of Q and one from the bottom to the top. All such paths lie in one connected component K(Q) of the set of good (i-1)-squares contained in Q (component with respect to adjacency).
 (2) Let i ≤ J-1 and let Q, Q' be adjacent good i-squares. Then K(Q) and K(Q') lie in one connected set of good (i-1)-squares in Q ∪ Q'.
 (3) Let P be the central (i-1)-square of Q. If P is good and not surrounded, then P ∈ K(Q).
*Proof.* We use planar duality in rectangular grids: if there is no path of good squares from left to right, there is a *-path of bad squares from bottom to top, and vice versa; and a left-right path of squares and a bottom-top path of squares have a square in common.
(1) A *-path of bad squares that joins opposite sides of Q has diameter ≥ N-1 ≥ N/10.
(2) Let Q' be to the right of Q. All (i-1)-squares in Q ∪ Q' lie in 3Q. A *-path of bad squares from the bottom to the top of Q ∪ Q' would have diameter ≥ N-1. So there is a path π of good squares in Q ∪ Q' from the left side of Q to the right side of Q'. Its part before it leaves Q for the first time is a left-right path of Q, so it lies in K(Q); its part after it enters Q' for the last time lies in K(Q'). The other positions of Q' are treated in the same way.
(3) Let C be the connected component that contains P of the set of good (i-1)-squares contained in Q. If C contains no square of the outermost rows and columns of Q, then all squares adjacent to C lie in Q and are bad. The set of those which can be joined to infinity by a path of squares outside C is *-connected (external boundary of a finite connected set; Kesten 1982, Á. Timár, Proc. Amer. Math. Soc. 141 (2013), 475-480) and surrounds P, a contradiction. So C contains a path from P to one of the outermost rows or columns, say to the last column (the other cases are similar). Let Q_+ be the grid formed by the columns of Q from the central one to the last one. After its last visit to the central column our path is a left-right path of Q_+. A *-path of bad squares from left to right in Q_+ would have diameter ≥ (N-1)/2 ≥ N/10; so there is a path of good squares from the bottom to the top of Q_+. It meets our path, and by (1) it lies in K(Q). So P ∈ K(Q). ∎

*Lemma 4.* To every good i-square Q (1 ≤ i ≤ J-1) and to every pair of adjacent good i-squares Q, Q' one can assign open connected sets U(Q) ⊂ int Q and V(Q,Q') ⊂ int(Q ∪ Q') with U(Q) ∪ U(Q') ⊂ V(Q,Q') that contain no point of a blocked j-square for any j ≤ i, such that U(Q) has area ≥ 1 and U(P) ⊂ U(Q) if i ≥ 2 and P ∈ K(Q).
*Proof.* i = 1: U(Q) = int Q, V(Q,Q') = int(Q ∪ Q'). The points of these sets belong to no other 1-square, and Q, Q' are not blocked. i ≥ 2: let U(Q) be the union of all U(P), P ∈ K(Q), and all V(P,P') with adjacent P, P' ∈ K(Q). Let K(Q,Q') be the connected component of the set of good (i-1)-squares contained in Q ∪ Q' that contains K(Q) ∪ K(Q') (Lemma 3 (2)), and let V(Q,Q') be the union of all U(P), P ∈ K(Q,Q'), and all V(P,P') with adjacent P, P' ∈ K(Q,Q'). These sets are connected because K(Q) and K(Q,Q') are, and they are contained in int Q and int(Q ∪ Q'). By induction they contain no point of a blocked j-square with j < i. The points of int Q belong to no other i-square than Q, those of int(Q ∪ Q') to none except Q and Q'; both are not blocked. The area of U(Q) is at least that of some U(P). ∎

**The lower bound for the tail.** Let Q_i^0 = T_i[-½,½]² (1 ≤ i ≤ J) and H_J(x) = Σ_{j<J}2^{-j}G_j(x/T_j). Let 𝒜 be the event that (a) for 1 ≤ i ≤ J-1 the square Q_i^0 is good and not surrounded, and (b) among the (J-1)-squares contained in Q_J^0 there is no *-connected set of bad ones of diameter ≥ N_{J-1}/10. If 2ε ≤ b_*, then by Lemmas 1 and 2
 P(𝒜^c) ≤ 2Jε + 16J(2ε)^{1/81} + ε.
On 𝒜 Lemma 3 (3) applies to Q_2^0,...,Q_J^0 (for a good i-square condition (b) of goodness implies the hypothesis of Lemma 3). So Q_{i-1}^0 ∈ K(Q_i^0) for 2 ≤ i ≤ J, and by Lemma 4
 0 ∈ int Q_1^0 = U(Q_1^0) ⊂ U(Q_2^0) ⊂ ... ⊂ U(Q_{J-1}^0).
Let Γ be the union of all U(P), P ∈ K(Q_J^0), and all V(P,P') with adjacent P, P' ∈ K(Q_J^0). Γ is a connected subset of int Q_J^0, contains the origin, and has area at least N_{J-1}, because K(Q_J^0) contains a left-right path, hence at least N_{J-1} squares P, and the sets U(P) ⊂ int P are disjoint and have area ≥ 1. No point of Γ belongs to a blocked j-square with j < J; so H_J > -(J-1)ℓ/J > -ℓ on Γ.
Now let ℓ = ℓ_J be so large that P(𝒜) ≥ ½. This choice depends only on J and q, *not on the numbers N_i ≥ N_**.

*The slow part.* Let S_J(x) = Σ_{j≥J}2^{-j}G_j(x/T_j) and ‖g‖ = max_{[-½,½]²}|g|, C_G = E‖G‖. For x ∈ Q_J^0 and j ≥ J we have x/T_j ∈ [-½,½]². So S_J ≥ ℓ_J on Q_J^0 if min_{[-½,½]²}G_J ≥ 2^J(ℓ_J+2C_G) and Σ_{j>J}2^{-j}‖G_j‖ ≤ 2C_G. The second event has probability ≥ ½ (Markov), and the first one has a positive probability: the function h = q*1_{|y|≤3} lies in the Cameron-Martin space of G and is equal to ∫q > 0 on [-½,½]²; the laws of G and G+λh are equivalent, and P{min_{[-½,½]²}(G+λh) ≥ c} > 0 for every c if λ is large. So P{S_J ≥ ℓ_J on Q_J^0} ≥ e_J > 0 with e_J depending only on J and q.
S_J and H_J are independent. With probability at least c_J := e_J/2 we have F = H_J+S_J > 0 on Γ, hence Γ ⊂ G_0, and
 (4) P{vol(G_0) ≥ N_{J-1}} ≥ c_J > 0 (J ≥ 2), where c_J depends only on J and q.

**Choice of the N_i.** Let ω be non-increasing without loss of generality. For J = 2,3,... choose the odd number N_{J-1} ≥ N_*, larger than N_{J-2} if J ≥ 3, so large that ω(N_{J-1}) ≤ c_{J+1}. For J ≥ 3 and N_{J-2} ≤ t < N_{J-1} we get from (4) P{vol(G_0) > t} ≥ c_J ≥ ω(N_{J-2}) ≥ ω(t). So the bound holds for all t ≥ N_1. ∎

## 6. Proof of Theorem 3

Let f be the Bargmann-Fock field on R^m, m ≥ 3. Its spectral measure has a positive Gaussian density, so (ρ1)-(ρ4) hold. H. Duminil-Copin, A. Rivera, P.-F. Rodriguez, H. Vanneuville (Ann. Probab. 51 (2023); arXiv:2108.08008v3, Theorem 1.1 and formula (1)) prove ℓ_c(m) > 0 for ℓ_c(m) = sup{ℓ : P(there is an unbounded component in {f ≥ ℓ}) = 1}. So almost surely {f > 0} has an unbounded component. It contains a rational point; by stationarity P{G_0 is unbounded} > 0. It remains to show:

*Almost surely every unbounded component of {f ≠ 0} has infinite volume.* Let 𝒰 be the set of the unbounded components with finite volume, Q_z = z+[0,1)^m for z ∈ Z^m, and n_z the number of components of {f ≠ 0} that meet Q_z. *E n_0 < ∞:* let B be an open ball that contains the closure of Q_0. A component contained in B contains a critical point of f; for any other component G that meets Q_0, G ∩ ∂B is a non-empty open subset of ∂B, and each of its components contains a critical point of the restriction of f to ∂B. So n_0 is at most the number of critical points of f in B plus that of f|_{∂B}, and both have finite means by the Kac-Rice formula. Now let for R ∈ N
 m_R(w,z) = Σ_{G ∈ 𝒰, G∩Q_z ≠ ∅} vol(G ∩ Q_w)/vol(G) if |z-w| ≤ R, and m_R(w,z) = 0 otherwise.
By stationarity E m_R(w,z) depends only on z-w, so Σ_z E m_R(0,z) = Σ_w E m_R(w,0) ≤ E#{G ∈ 𝒰 : G∩Q_0 ≠ ∅} ≤ E n_0. As R -> ∞ the left side tends to E Σ_{G∈𝒰}(vol(G∩Q_0)/vol(G))·#{z : G∩Q_z ≠ ∅}, where the last factor is infinite. So vol(G∩Q_0) = 0 for all G ∈ 𝒰 almost surely, by stationarity also with Q_w in place of Q_0, and 𝒰 = ∅ almost surely. ∎

(Elementary examples for m ≥ 3: additive fields g_1(x_1)+...+g_m(x_m), S. Muirhead, Theory Probab. Math. Statist. 106 (2022), Theorem 1.5.)

## 7. How this answers the sentence

* "[we] do not even know how to prove that this probability is 1": it is not 1 in general, in no dimension m ≥ 2. For m ≥ 3 it is not 1 for the most regular field there is (Theorem 3). For m = 2 Theorem 1 gives fields with full spectral support, real-analytic paths and P{vol(G_0) = ∞} as close to 1 as we like.
* "not mentioning any efficient tail estimate": there is none under (ρ1)-(ρ4). For m = 2 there is none even for isotropic fields with k ≥ 0, k -> 0 and a spectral density (Theorem 2), a class in which the first question has the answer "yes".

## 8. Natural classes: what is known and what stays open

| class | is P{vol(G_0) < ∞} = 1? | tail estimate? |
|---|---|---|
| (ρ1)-(ρ4), any m ≥ 2 (the printed generality) | **no** (Theorems 1, 3) | **no** (Theorem 1) |
| (ρ1)-(ρ4) and spt ρ = R^m, m ≥ 2 | **no** (Theorems 1, 3) | **no** |
| m ≥ 3, smooth positive spectral density, fast decay | **no** (Bargmann-Fock, literature) | for the finite part: not studied here |
| m = 2, k ≥ 0, k -> 0 | yes (Alexander 1996) | **no** in general (Theorem 2); polynomial bound if in addition k = O(\|x\|^{-β}), β > 4, and square symmetry (Beffara-Gayet, Rivera-Vanneuville) |
| m = 2, k -> 0 (this holds for every ρ with a density), k changes sign | **open in general**; Alexander's Conjecture 3.11 says yes; proved for the class (*) of the sheet | open in general; polynomial bound in the class (*) with square symmetry and decay \|x\|^{-β}, β > 4 |
| m = 2, additive fields g_1(x_1)+g_2(x_2), covariances o(1/log) | yes (Muirhead 2022) | exact power for equal variances (sheet) |
| m = 2, random plane wave | **open** | open |
| m ≥ 3, monochromatic wave | no for large m (Rivera 2021); open for moderate m (Sarnak's conjecture: no) | open |

In Theorem 1 with m = 2 the covariance does not tend to 0 along the x_2-axis. By the Riemann-Lebesgue lemma a planar example with a spectral density would have k -> 0 and would disprove Alexander's conjecture; I do not have one and do not expect one.

## 9. Literature

Read for this text: the source (journal PDF, pp. 205-209, and arXiv v1, Sections 1.1 and 1.6), arXiv:2108.08008v3 (introduction), arXiv:2111.09059v2 (introduction), arXiv:1605.08605 (Corollary 1.4: K. S. Alexander proved the boundedness "for general positive kernels"). The article of Alexander itself was not accessible to me; its Theorem 3.4 is quoted from the sheet of N093, and the project paper `nodal-domains-bounded` gives an independent complete proof for our field.
* Known: the negative answer for m ≥ 3 (Duminil-Copin et al. 2023; Muirhead 2022 for additive fields; Rivera 2021 for the monochromatic wave in high dimension).
* New as far as we can tell: Theorem 1 for m = 2 (elementary; experts may know that such fields exist) and the statement on tails; Theorem 2. The sheet lists the planar case under (ρ1)-(ρ4) as open.
* Methods: percolation of good squares on several scales is standard (renormalization, Peierls argument).

## 10. Steps that an auditor should attack

1. Section 2: does the printed sentence speak about all F with (ρ1)-(ρ4)? 2. Theorem 1: the bound (2), the sign of b on ∂Π_J, and that p_J does not depend on the ε_j. 3. Theorem 2: Lemma 2 (constants uniform in N_i ≥ N_* and in J); the independence of good squares at index distance ≥ 5; Lemma 3 (3) (centre square and external boundary); Lemma 4 (common corners of squares: a point of int(Q ∪ Q') belongs to no third square); that ℓ_J and c_J do not depend on the N_i, so that the choice of N_{J-1} is not circular. 4. Finiteness in Theorem 2 (hypotheses of Alexander's theorem). 5. Theorem 3: the mass transport argument.

## 11. Proposed sheet text (LaTeX)

```
\textbf{Answer (December 2026): no in every dimension $m\ge2$, and there is no tail estimate in this generality.}
\begin{theorem*}
\emph{(1)} Let $m\ge2$, $\varepsilon>0$ and $\omega(t)\to0$ as $t\to\infty$. There is a continuous translation-invariant Gaussian function $F$ on $\R^m$ with $(\rho1)$--$(\rho4)$,
$\operatorname{spt}\rho=\R^m$ and real-analytic sample paths such that $\P\{\operatorname{vol}(G_0)=\infty\}\ge1-\varepsilon$ and $\P\{t<\operatorname{vol}(G_0)<\infty\}\ge\omega(t)$ for all large $t$.
\emph{(2)} For $m=2$ there is an isotropic $F$ with a spectral density and with a nonnegative covariance that tends to $0$ at infinity, such that almost surely
$\operatorname{vol}(G_0)<\infty$, but $\P\{\operatorname{vol}(G_0)>t\}\ge\omega(t)$ for all large $t$.
\end{theorem*}
\noindent\emph{Proof in brief.} (1) $F(x)=\sigma A_0(x_1)+\sum_j2^{-j}\bigl(A_j(x_1)\cos2\pi\langle v_j,x'\rangle+B_j(x_1)\sin2\pi\langle v_j,x'\rangle\bigr)$ with $x=(x_1,x')$, independent stationary
processes $A_j,B_j$ on $\R$ and suitable frequencies $v_j\in\R^{m-1}$. If $\sigma|A_0(0)|$ exceeds $\sum_j2^{-j}(|A_j(0)|+|B_j(0)|)$, then $F$ has one sign near the hyperplane $\{x_1=0\}$. With a
probability that does not depend on the frequencies one term with a very small frequency dominates near $\{x_1=0\}$ in such a way that $G_0$ is bounded and very large.
(2) $F(x)=\sum_j2^{-j}G_j(x/T_j)$ with independent copies $G_j$ of a field of finite range and rapidly increasing scales $T_j$. If the terms with $j\ge J$ are large near $0$, then $G_0$ contains
a component of $\{\sum_{j<J}2^{-j}G_j(\cdot/T_j)>-\ell_J\}$ of diameter $T_J$; a Peierls argument on $J$ scales shows that this has a probability bounded below independently of the $T_j$.
Finiteness is Alexander's theorem. \hfill$\square$
```
For planar fields whose covariance tends to 0 and changes sign the first question stays open, also for the random plane wave.
