# Blind reconstruction, LEVEL 2 — Examples R and R′ (N036)

Role: blind reconstructor (level 2). Input read: `targets/ROLES.md`, `targets/weak-boundedness/level2_statements_R.md`
(statements only), `problems/N036-*/problem.tex`. No other file of the target folder was read.
Scratch code: `targets/weak-boundedness/code_blindL2/`.

Status: COMPLETE (level 2). Verdicts in §8: Example R VALID, Example R′ VALID (all statements reconstructed; several constants improved).

## Statements to prove (from `level2_statements_R.md`)

§A (digit kernel calculus)
1. Properties of g, Θ, θ_j (g ∈ C_c^∞((5/8,15/8)), 0 ≤ g ≤ 1, ∫g = 1, Σ_n g(s+n) = 1; ∫θ_j = 2).
2. Lemma 4.1 (periodisation).
3. Digits: s_i i.i.d. uniform signs, s_i = sign cos(2π 2^{Mi} t) a.e.
4. Lemma 4.2 (main term) — used only as a model; for Example R its analogue is Lemma R1.
5. Lemma 4.3 (a), (b), (c) (with the R-3 correction: (b), (c) for the Λ-weighted form; (a) replaced by R2).
6. Kernel of §4.1/§6.2: smooth, symmetric, |K| ≤ C/|x−y|, |∇K| ≤ C/|x−y|² (CZ, d = 1).
7. Measure growth μ₀(B(x,r)) ≤ 4r for Example R (and R′).
8. "Where K lives" (blocks do not interact; on the layers K = K₁).
9. Lemma 4.4 (offset) and (4.1).

§B
10. Lemma Q (a), (b) with constant 7·10^{-4}, for every n ≥ 2^{10}.
11. Lemma R1 (main terms, errors ≤ n 2^{12−M}|J|; general-ε version).
12. Lemma R2 (all intervals): |B^ε(1_J, θ1_J)| ≤ 33|J| (or 37, R-4), |B^ε(1_J,1_J)| ≤ 44|J|.
13. ¬(W1) for Example R: Φ_ε(Q_n) ≥ (8/π)·7·10^{-4} n^{1/4} − 1/4, μ₀(AQ_n) ≤ 1.
14. (W2)_a for Example R with A = a, all squares, all ε (with corrections R-1, R-2).

§C
15. Example R′ setup: smooth symmetric CZ kernel, growth, 1D calculus in t_n.
16. ¬(W3) for Example R′ (discs B_n).
17. (W4)_a for Example R′ with A = 3a, all discs, all ε.

(Work log and proofs follow.)

---------------------------------------------------------------------------------------------------------------------------

## 0. Conventions used below

* To avoid the clash of notation in the statements file, the convolution kernels are written κ_i (not θ_i):
  κ_i(s) := 2^{Mi} g(2^{Mi}|s|), κ_i^ε := κ_i·1_{|s|>ε}. The letter θ_i always denotes the martingale E[θ | F_i].
* B_i^ε(f,f') := ∫Λ_i c_i f'(κ_i^ε*f) + ∫Λ_i c_i f(κ_i^ε*f') (single scale), B^ε = Σ_i B_i^ε. In §4 (Example S) Λ_i ≡ 1.
  Rewriting the second integral (κ_i^ε even) gives B_i^ε(f,f') = ∫∫ f'(t) f(u) κ_i^ε(t−u)[Λ_ic_i(t)+Λ_ic_i(u)] du dt;
  in particular **B^ε is symmetric in its two arguments** and is the bilinear form of K₁·1_{|t−u|>ε}.
* supp g ⊂ [5/8+β, 15/8−β] for some β > 0, so κ_i(s) ≠ 0 only for (5/8)2^{−Mi} < |s| < (15/8)2^{−Mi}; 0 ≤ κ_i^ε ≤ κ_i, ∫κ_i = 2.
  Scale i is *untruncated* if ε ≤ (5/8)2^{−Mi} (κ_i^ε = κ_i), *killed* if ε ≥ (15/8)2^{−Mi} (κ_i^ε = 0), *partial* otherwise.
  Since 2^M ≥ 64 > 3, at most one scale is partial, and the untruncated scales are i ≤ m(ε) for some m(ε).
* Level-l node (l ≥ 1): a set {t ∈ I : the binary digits b_1…b_{Ml+2} of frac(t) are prescribed}; it is an interval of length
  |N_l| := 2^{−(Ml+2)} (t ↦ frac(t) is a translation on [−1/2,0) and on [0,1/2)). Level 0: I itself (|N_0| := 1).
  s_1,…,s_l are constant on a level-l node. 𝓔_l := set of endpoints of level-l nodes. Note |N_{l}| = 2^{M−2}·2^{−M(l+1)}
  for l ≥ 1, hence for l ≥ 0 and i ≥ l+1: 2^{−Mi} ≤ 2^{2−M}|N_l|.
* "Within w of 𝓔": the set of points at distance < w from 𝓔. A level-(i−1) node N contains a subset of measure ≤ 2w near its
  two endpoints, a fraction ≤ 2w/|N_{i−1}| of N.

## 1. The §A calculus

### 1.1 The profile g [proved]
g = ω*1_{[3/4,7/4]}, so g(s) = ∫_{3/4}^{7/4} ω(s−u)du ∈ [0, ∫ω] = [0,1]; supp ω ⊂ [−1/8+β, 1/8−β] gives supp g ⊂ [5/8+β, 15/8−β];
g ∈ C^∞ (derivatives fall on ω); ∫g = ∫ω·|[3/4,7/4]| = 1; Σ_n g(s+n) = ∫ω(s−u)Σ_n 1_{[3/4,7/4]}(u+n)du = ∫ω(s−u)du = 1
(the inner sum is 1 except on a countable set). Θ(z) = g(|z|) is C^∞ since g vanishes on [0,5/8]. ∫θ_j = 2∫_0^∞ 2^j g(2^j s)ds = 2.
Also ∫_0^∞ σ g(σ)dσ ≤ 15/8 (used repeatedly), hence ∫_0^∞ s κ_i(s) ds ≤ (15/8) 2^{−Mi}.

### 1.2 Lemma 4.1 (periodisation) [proved]
(θ_j*P)(t) = ∫_0^∞ 2^j g(2^j s)[P(t−s)+P(t+s)]ds = ∫_0^∞ g(σ)[Q_−(σ)+Q_+(σ)]dσ with Q_±(σ) := P(t ± 2^{−j}σ), 1-periodic.
For a bounded 1-periodic Q, ∫_ℝ g Q = Σ_n ∫_0^1 g(σ+n)Q(σ)dσ = ∫_0^1 Q (Fubini: g ≥ 0, Σ_n g(·+n) = 1, and g = 0 on (−∞,0]).
Each of ∫_0^1 Q_± equals 2^j∫_0^{2^{−j}}P. Hence (θ_j*P)(t) = 2·2^j∫_0^{2^{−j}}P for every t. ∎

### 1.3 Digits [proved]
frac(2^{Mi}t) = 0.b_{Mi+1}b_{Mi+2}…; cos(2πx) > 0 iff x ∈ [0,1/4)∪(3/4,1) iff the first two digits of x are 00 or 11 (up to the
null set of dyadic rationals), so s_i = sign c_i a.e. Under Lebesgue measure on [−1/2,1/2) (equivalently on [0,1) via frac)
the digits are i.i.d. fair bits; the pairs (b_{Mi+1},b_{Mi+2}), i ≥ 1, are disjoint (M ≥ 2), so the s_i are i.i.d. fair signs.
The same holds under the normalised Lebesgue measure on a level-l node for the s_i with i > l (their digits are free there).

### 1.4 Lemma C (the only "probabilistic" input of the calculus) [proved]
*Let N be a level-(i−1) node (i ≥ 1; N = I if i = 1) and let Ψ be a bounded function of the digit pairs (s_1,…,s_n)
(i.e. Ψ = ψ(s_1(t),…,s_n(t))). Then |E_N[c_i Ψ] − (2/π)E_N[s_i Ψ]| ≤ 2π2^{−M}‖Ψ‖_∞.*

Proof. Under uniform t ∈ N, the digits b_{Mi+3},…,b_{M(i+1)} (M−2 of them) are i.i.d. fair and independent of all other digits,
and Ψ does not depend on them. Condition on all other digits. Then x := frac(2^{Mi}t) = q/4 + k2^{−M} + v with q ∈ {0,1,2,3}
fixed (q = 2b_{Mi+1}+b_{Mi+2}), v ∈ [0,2^{−M}] fixed, and k uniform on {0,…,2^{M−2}−1}. Each value cos(2πx_k) differs by at most
2π2^{−M} from the mean of cos(2π·) over the cell [q/4+k2^{−M}, q/4+(k+1)2^{−M}], and the cells tile [q/4,(q+1)/4]. So the
conditional mean of c_i is 4∫_{q/4}^{(q+1)/4}cos(2πx)dx + r with |r| ≤ 2π2^{−M}; the integral equals 2/π for q ∈ {0,3} and −2/π
for q ∈ {1,2}, i.e. (2/π)s_i. Multiply by Ψ and average. ∎

Consequences used below (for a level-(i−1) node N, with λ_i, θ_{i−1}, d_i constant on N and E_N[s_iθ] = E_N[s_iθ_i] = d_i):
  E_N[c_iθ] = (2/π)d_i + O(2π2^{−M}),  E_N[c_iθ_{i−1}] = O(2π2^{−M}),  E_N[c_i] = 0 exactly (N is a union of whole periods of c_i
  when i ≥ 2, since |N_{i−1}| = 2^{M−2}·2^{−Mi}; for i = 1, N = I has length 1, also a union of periods).

### 1.5 Local form of the convolutions (Lemma P) [proved]
*Let J be an interval, i ≥ 1, f = 1_J or f = θ1_J, and t ∈ J with dist(t, ℝ∖J) ≥ 2^{1−Mi}. Then (κ_i^ε*1_J)(t) = m_i(ε) := ∫κ_i^ε
(= 2 if scale i is untruncated). If moreover dist(t, 𝓔_{i−1}) ≥ 2^{1−Mi} (for i = 1 nothing extra) and scale i is untruncated,
then (κ_i*θ1_J)(t) = 2θ_{i−1}(t). In general 0 ≤ κ_i^ε*f ≤ 2 when 0 ≤ f ≤ 1.*

Proof. κ_i^ε(t−·) is supported in (t−2^{1−Mi}, t+2^{1−Mi}) ⊂ J, which gives the first claim. Under the second hypothesis this
window also lies in the level-(i−1) node N ∋ t, where θ(u) = P(u) := θ(s_1(N),…,s_{i−1}(N), s_i(u),…,s_n(u)). P is defined on ℝ and
2^{−Mi}-periodic (adding 2^{−Mi} to u only changes digits of position ≤ Mi), and 2^{Mi}∫_0^{2^{−Mi}}P = E[θ | s_1..s_{i−1} = values on N]
= θ_{i−1}(t) because the digits of position > Mi are i.i.d. fair on a period. Lemma 4.1 gives (κ_i*P)(t) = 2θ_{i−1}(t). ∎

### 1.6 Lemma 4.3 (b), (c) [proved, with better constants]; Lemma 4.3(a) for the §4 kernel [proved]
Only |Λ_ic_i| ≤ 1 is used, so everything below holds for the §4 form (Λ ≡ 1) and for the Λ-weighted form of §6.2/§C.

**(b)** For 0 ≤ f, f' ≤ 1: |B_i^ε(f,f')| ≤ ∫|f'|·‖κ_i^ε*f‖_∞ + ‖f‖_∞‖κ_i^ε*f'‖_1 ≤ 2‖f'‖_1 + 2‖f'‖_1 = 4‖f'‖_1, and by the symmetry
of B_i^ε also ≤ 4‖f‖_1. If f, f' are supported in an interval of length ℓ, then B_i^ε(f,f') = 0 unless (5/8)2^{−Mi} < ℓ, which
implies 2^{−Mi} < 2ℓ. Hence |B^ε(f,f')| ≤ 4 n(ℓ) min(‖f‖_1,‖f'‖_1). ∎

**(c) (general form, Lemma Adj).** *Let F be an interval, E a Borel set with E ∩ F = ∅, E ∪ F contained in an interval of length ℓ,
and w_E, w_F Borel weights with values in [0,1]. Then |B^ε(w_E1_E, w_F1_F)| ≤ 12.2 ℓ (≤ 12.01ℓ if M ≥ 12).* This contains 4.3(c)
(66ℓ, E a union of ≤ 2 intervals) and the weighted version of R-3.

Proof. |B_i^ε(w_E1_E,w_F1_F)| ≤ 2∫_F∫_E κ_i(t−u) du dt. Write F = [α,β] (or with open ends). Each u ∈ E lies left of α or right of
β, and for s > 0 the set {t : t ≥ α > t−s} has length s, so ∫_F∫_{E∩(−∞,α)} κ_i(t−u) ≤ ∫_0^∞ sκ_i(s)ds ≤ (15/8)2^{−Mi}; same on the
right. So |B_i^ε| ≤ 7.5·2^{−Mi}, and B_i^ε = 0 unless 2^{−Mi} < (8/5)ℓ. Summing the geometric series (ratio 2^{−M} ≤ 2^{−6}):
|B^ε| ≤ 7.5·1.6·(1−2^{−6})^{−1}ℓ ≤ 12.2ℓ. ∎

**(a) for the §4 kernel (Λ ≡ 1, any M ≥ 6, any k).** For an interval J of length ℓ: by Lemma P, B_i^ε(1_J,1_J) = 2∫_J c_i(κ_i^ε*1_J)
= 2m_i∫_Jc_i + O(2·2·|{t∈J: dist(t,ℝ∖J) < 2^{1−Mi}}|) and the last set has measure ≤ 2^{2−Mi}. |∫_J c_i| ≤ 1/(π2^{Mi}) for every
interval. So |B_i^ε(1_J,1_J)| ≤ (4/π + 16)2^{−Mi}, zero unless 2^{−Mi} < 1.6ℓ; sum: ≤ (4/π+16)·1.6·(1−2^{−M})^{−1}ℓ ≤ 28.1ℓ ≤ 37ℓ. ∎
(For the Λ-weighted form, (a) is replaced by Lemma R2(iii), §4 below, as in correction R-3.)

### 1.7 Lemma 4.2 (§4 main term) [proved; the first bound holds with the better main term (√2/π)√k]
Here θ := χ_G = 1{S>0}, Λ ≡ 1, J = I, θ_i = P(S>0 | s_1..s_i), d_i as in Lemma Q's notation.
*Step 1 (exact main terms up to errors).* B(1_I,χ_G) = Σ_i [T1_i + T2_i], T1_i = ∫_I c_iχ_G(κ_i*1_I), T2_i = ∫_I c_i(κ_i*χ_G).
By Lemma P, κ_i*1_I = 2 off a set of measure ≤ 2^{2−Mi}; so T1_i = 2E[c_iχ_G] + O(2^{3−Mi}) = (4/π)E[s_iχ_G] + O(4π2^{−M} + 2^{3−M})
(Lemma C). κ_i*χ_G = 2θ_{i−1} off the set within 2^{1−Mi} of 𝓔_{i−1} ∪ ∂I, of measure ≤ 2^{4−M} (fraction 2^{2−Mi}/|N_{i−1}|), so
T2_i = 2E[c_iθ_{i−1}] + O(2^{5−M}) = O(4π2^{−M} + 2^{5−M}). Similarly B(χ_G,χ_G) = 2Σ_i∫_I c_iχ_G(κ_i*χ_G) = 4Σ_iE[c_iχ_Gθ_{i−1}]
+ O(k2^{6−M}) = (8/π)Σ_iE[θ_{i−1}s_iχ_G] + O(k(64+8π)2^{−M}). Per-scale errors: (40+8π)2^{−M} resp. (64+8π)2^{−M}, below the
claimed (144+8π)2^{−M} resp. (256+8π)2^{−M}.
*Step 2 (the martingale quantities).* Σ_iE[s_iχ_G] = E[S·1{S>0}] = E|S|/2 (S symmetric). E[s_iχ_G] = E[s_iθ_i] = E[d_i] and
E[θ_{i−1}s_iχ_G] = E[θ_{i−1}d_i]. With x := s_1+…+s_{i−1} and S'' a sum of k−i further signs, d_i = ½[P(x+1+S''>0) − P(x−1+S''>0)]
= ½P(S'' = −x) (x+S'' is even because k is odd); so d_i is invariant under the global flip s ↦ −s, while θ_{i−1} ↦ 1−θ_{i−1}
(S is odd, never 0). Hence E[θ_{i−1}d_i] = E[(1−θ_{i−1})d_i] = E[d_i]/2 and Σ_iE[θ_{i−1}d_i] = E|S|/4.
*Step 3 (E|S| ≥ √(k/2)).* Let S_N be a sum of N fair signs and p_m := P(S_{2m}=0) = C(2m,m)4^{−m}. Averaging |y+1|, |y−1|
gives |y| if |y| ≥ 1 and 1 if y = 0; hence E|S_{2m}| = E|S_{2m−1}| (S_{2m−1} odd) and E|S_{2m+1}| = E|S_{2m}| + p_m, so
E|S_{2m+1}| = Σ_{j≤m}p_j = (2m+1)p_m (induction: p_{m+1}/p_m = (2m+1)/(2m+2)). Also p_m ≥ 1/(2√m) (m ≥ 1; induction, using
(2m+1)²(m+1) ≥ 4m(m+1)²). So for k = 2m+1: E|S| ≥ (2m+1)/(2√m) ≥ √((2m+1)/2) = √(k/2) (equivalent to 2m+1 ≥ 2m).
Conclusion: B(1_I,χ_G) ≥ (2/π)E|S| − k(40+8π)2^{−M} ≥ (√2/π)√k − k(144+8π)2^{−M}, and
B(χ_G,χ_G) = (8/π)E|S|/4 + O(k(64+8π)2^{−M}) ≥ (√2/π)√k − k(256+8π)2^{−M} ≥ √k/(2√2π) − k(256+8π)2^{−M}. ∎

### 1.8 The kernels are smooth symmetric CZ kernels (d = 1) [proved]
For each of the kernels (§4.1, §6.2, §C): the (n,i) term [resp. (k,i)] is C^∞ (ζ, Λ_i = λ_i*ρ_{w_i}, cos and Θ are C^∞), symmetric
in (x,y) (Θ is even), and vanishes unless (5/8)2^{−Mi} < |x−y| < (15/8)2^{−Mi} (< 1/32 in §4 as M ≥ 6; < 2^{−23} in R, R′ as
M_n ≥ 24) and min(|σ(x)|,|σ(y)|) < 1/4, where σ is the transversal coordinate of block n (x₂−Y_n, resp. s_n(x)). The strips
{|σ| < 1/4 + 1/32} of distinct blocks are disjoint
(Y_{n+1}−Y_n ≥ 20 for horizontal layers; perpendicular distance n/(√2η_{n+1}) between the lines p_n+ℝe for R′), and the annuli of
distinct i are disjoint (2^M > 3). So at most one term is non-zero at each (x,y), the sum is locally finite off the diagonal,
K ∈ C^∞ off the diagonal, symmetric, and with the active (n,i): |K| ≤ 2·2^{Mi}‖g‖_∞ < (15/4)/|x−y| ≤ 4/|x−y|;
|∇φ_{n,i}| ≤ ‖ζ'‖_∞ + ‖Λ_i'‖_∞ + 2π2^{Mi} ≤ (‖ζ'‖_∞+‖ρ‖_∞+2π)2^{Mi} (using |Λ_i'| ≤ 2‖ρ‖_∞/w_i = ‖ρ‖_∞2^{Mi−2}, see below), so
|∇_xK| + |∇_yK| ≤ 2·2^{2Mi}(‖ζ'‖+‖ρ‖+2π+2‖g'‖) ≤ C₁/|x−y|². By the mean value theorem on the segment [x,x'] (all of whose points
are at distance ≥ |x−y|/2 from y when |x−y| ≥ 2|x−x'|), |K(x,y)−K(x',y)| + |K(y,x)−K(y,x')| ≤ 8C₁|x−x'|/|x−y|²: the CZ
smoothness with α = 1.
*Λ_i.* λ_i(t) = λ_i(s_1(t),…,s_{i−1}(t)) is 1-periodic, constant on level-(i−1) nodes, |λ_i| ≤ 1. Level-(i−1) nodes have length
2^{M−2}2^{−Mi} ≥ 2^{10}2^{−Mi} > 2w_i = 2^{4−Mi}, so each window (t−w_i,t+w_i) contains at most one jump of λ_i (size ≤ 2):
Λ_i = λ_i off the w_i-neighbourhood of 𝓔_{i−1}, |Λ_i| ≤ 1, |Λ_i'| ≤ 2‖ρ_{w_i}‖_∞ = 2‖ρ‖_∞/w_i, and the total variation of Λ_i
on an interval J is ≤ 2·#(𝓔_{i−1} ∩ (J+(−w_i,w_i))). For i = 1, λ_1 is a constant and Λ_1 = λ_1. ∎

### 1.9 Measures, growth, where K lives [proved]
*Example R:* μ₀ = Σ_n[θ dt⊗δ_{Y_n−η_n} + (1−θ)dt⊗δ_{Y_n+η_n}], t ∈ I; θ = θ^{(n)} ∈ [0,1]. A disc of radius r meets a line in a chord of
length ≤ 2r, so it carries ≤ 2r of each layer (density ≤ 1). If it meets one block only: ≤ 4r. If it meets two blocks, 2r ≥
Y_{n+1}−Y_n−1 ≥ 20000, and it meets at most 1 + 2r/20 blocks, each of mass ∫θ+∫(1−θ) = 1: mass ≤ 1 + r/10 ≤ 4r. So μ := μ₀/4
satisfies μ(B(x,r)) ≤ r. *Example R′:* the same argument (lines at mutual distance ≥ 2^{10}/(√2η) ≫ 1).
*Where K lives:* if x, y ∈ supp μ₀ and K(x,y) ≠ 0, the active term (n,i) has |x−y| < 1/32 and one of x, y in the strip of block n;
so both points lie within 1/4 + 1/32 of block n's line, hence (by the block separation) both lie in block n. Blocks do not
interact, and P_ε(E,F) = Σ_n P_ε(E,F)|_n. On block n, ζ(±η_n) = 1 and the kernel restricted to one layer is K₁(t,u)
(t, u = the coordinates along the layer); for x on one layer and y on the other, K(x,y) = Σ_i2^{Mi}[Λ_ic_i(t)+Λ_ic_i(u)]g(2^{Mi}ρ),
ρ := |x−y| = ((t−u)²+4η_n²)^{1/2} (in R′ by rotation invariance of |·| and of Θ). For §4 (spines) the spine points are at
vertical distance ≥ 1−η from Y_k, hence invisible to K. [All proved.]
*§4.2 growth (Example S):* consecutive blocks are ≥ 39k apart; a disc of radius r ≤ 1 meets one block: ≤ 2r+2r+2r; r > 1: the spine
line carries ≤ 2r, the layers of ≤ 1+r blocks carry ≤ 1+r; total ≤ 3r+1 ≤ 6r. [proved]

### 1.10 Lemma 4.4 and (4.1) [proved, with error δ_n·min(·) where δ_n ≤ 15.3‖g'‖_∞2^{−Mn} + 26·2^{−2Mn} ≤ ‖g'‖_∞+1]
Let D(t,u) := 1_{ρ>ε}K(x,y) − 1_{|t−u|>ε}K₁(t,u) (x, y on opposite layers). Then D = 1_{ρ>ε}(K−K₁) + (1_{ρ>ε}−1_{|t−u|>ε})K₁.
(i) 0 ≤ ρ−|t−u| ≤ 2η; the i-th term of K−K₁ vanishes unless |t−u| < (15/8)2^{−Mi} and is ≤ 2^{Mi}·2·‖g'‖2^{Mi}·2η. Integrating in
u over an interval of length (15/4)2^{−Mi}: ∫|K−K₁|du ≤ 15‖g'‖ηΣ_{i≤n}2^{Mi} ≤ 15.3‖g'‖2^{−Mn} (η = 2^{−2Mn}).
(ii) The second term needs |t−u| ≤ ε < ρ; if ε ≤ 2η then K₁(t,u) = 0 (|t−u| ≤ 2η < (5/8)2^{−Mn}); if ε > 2η, u ranges over a set of
measure ≤ 2(ε−(ε²−4η²)^{1/2}) ≤ 8η²/ε, K₁ ≠ 0 forces (5/8)2^{−Mi} < |t−u| ≤ ε for a single i and |K₁| ≤ 2·2^{Mi}; so
∫|·|du ≤ 16·2^{Mi}η²(8/5)2^{Mi} ≤ 26·2^{−2Mn}.
By the symmetry of all bounds in t ↔ u, sup_t∫|D|du and sup_u∫|D|dt are ≤ δ_n. Hence for weights 0 ≤ w^± ≤ 1 on E^∓ ⊂ I:
|∫∫ w^−(t)w^+(u)D(t,u)du dt| ≤ δ_n min(‖w^−‖_1,‖w^+‖_1). This is Lemma 4.4 (w^± = indicators), and also its weighted form.
(4.1): writing P_ε(F,E)|_n = Σ_{σ,τ∈{−,+}} ∫∫ f_E^σ(t) f_F^τ(u)·[kernel between layers σ, τ], the two same-layer terms are exactly
∫∫f_E^σ f_F^σ K₁1_{|t−u|>ε}, and the two cross terms equal the K₁-terms up to D. Hence
  P_ε(F,E)|_n = B^ε(f_F, f_E) + err,  |err| ≤ δ_n[min(‖f_E^−‖,‖f_F^+‖) + min(‖f_E^+‖,‖f_F^−‖)] ≤ δ_n min(μ₀(E∩U_n), μ₀(F∩U_n)),
which is (4.1) (stated there with the weaker 2(‖g'‖+1)μ₀((E∪F)∩U_n)). The same holds verbatim for §4 (Lebesgue densities) and for
R, R′ with f_E^− = θ·1{t : point of L^− in E}, f_E^+ = (1−θ)·1{t : point of L^+ in E}. ∎

## 2. Lemma Q [proved, with 0.0055·n^{1/4} in place of 7·10^{−4}·n^{1/4}]

**Reformulation.** Let X_i := λ_id_i (F_{i−1}-measurable, |X_i| ≤ |d_i|). Take any F_{i−1}-measurable e_i and define the
*bookkeeping process* Z^f_0 := 0, Z^f_i := Z^f_{i−1} − X_i + e_is_i. Then Z^f_n − Z^f_l = −Σ_{i>l}X_i + Σ_{i>l}e_is_i and, taking E[·|F_l],
  (Q1)  E[Σ_{i>l}X_i | F_l] = Z^f_l − E[Z^f_n | F_l].
Moreover E[θ_{i−1}X_i] = E[θ_{i−1}Z^f_{i−1}] − E[θ_{i−1}Z^f_i] (as E[θ_{i−1}e_is_i] = 0) and E[(θ_i−θ_{i−1})Z^f_i] =
E[d_is_i(Z^f_{i−1}−X_i+e_is_i)] = E[d_ie_i]; summing,
  (Q2)  E[Σ_{i=1}^nθ_{i−1}X_i] = θ_0Z^f_0 − E[θ_nZ^f_n] + E[Σ_i d_ie_i].
So if Z^f takes values in [−1,0] on every atom, (Q1) gives (a), and (Q2) with Z^f_0 = 0, θ_n ≥ 0 gives
E[Σλ_iθ_{i−1}d_i] ≥ E[Σd_ie_i].

**Construction.** n ≥ 2^{10}. N₀ := 2⌈√n⌉, K := ⌊√N₀⌋ (≥ 8), c := K, δ := 1/(2N₀), L := 2K². W_i := s_1+…+s_i, τ := min{i : |W_i| = N₀}
(min ∅ = ∞). θ := 1/2 + δW_{n∧τ} ∈ [0,1]; θ_i = 1/2 + δW_{i∧τ} (optional stopping for the bounded stopped walk), so
θ_i − θ_{i−1} = d_is_i with d_i = δ·1{τ ≥ i} (F_{i−1}-measurable). Write Z^f = δz with z integer. For steps i ≤ τ:
 * descent, i = 1,…,N₀: λ_i = 1 (X_i = δ), e_i = 0; at the end z = −N₀, i.e. Z^f = −1/2;
 * cycles q = 1,…,⌊(n−N₀)/L⌋ occupying the steps N₀+(q−1)L+1,…,N₀+qL; in each cycle, with w' := sum of the signs of the cycle so far:
   *active* steps while |w'| < K and fewer than K² active steps were made: λ_i = 0, e_i = cδ, so z ↦ z + c s_i;
   then *passive* steps while z ≠ −N₀: λ_i = sgn(z+N₀), e_i = 0, so z ↦ z − sgn(z+N₀); then *idle* (λ_i = e_i = 0);
 * remaining steps idle.
For steps i > τ: λ_i = e_i = 0 (forced: d_i = 0). All choices depend on s_1..s_{i−1} only.
*Range of Z^f.* In an active phase z = −N₀ + c w' with |w'| ≤ K, so |Z^f + 1/2| ≤ cKδ = K²/(2N₀) ≤ 1/2; a passive phase moves z
monotonically to −N₀ in c|w'| ≤ K² steps, which fit in the cycle (active ≤ K², passive ≤ K², L = 2K²); after τ, z is frozen. So
Z^f ∈ [−1,0] everywhere, which proves **(a)**: |E[Σ_{i>l}λ_id_i | F_l]| ≤ 1 for all l and all atoms. Also λ_i ∈ {−1,0,1}.

**Proof of (b).** E[Σd_ie_i] = cδ²·E[A], A := #{active steps i ≤ n∧τ}. Let A' := number of active steps in [1,n] of the same rule
run without stopping (the rules coincide for i ≤ τ). Then A ≥ A' − (n−τ)^+.
 * Each cycle contains min(K², τ_K) active steps, τ_K the exit time of a fresh simple random walk from (−K,K). By Kolmogorov's
   maximal inequality P(τ_K > t) ≥ 1 − t/K², so E min(K²,τ_K) = Σ_{t<K²}P(τ_K>t) ≥ K² − (K²−1)/2 ≥ K²/2. With
   ⌊(n−N₀)/L⌋ ≥ (n−N₀)/(2K²) − 1 cycles: E[A'] ≥ (n−N₀)/4 − K²/2 ≥ n/4 − 3N₀/4.
 * E(n−τ)^+ = Σ_{t<n}P(max_{j≤t}|W_j| ≥ N₀) ≤ Σ_{t<n} t/N₀² ≤ n²/(2N₀²) ≤ n/8 (Kolmogorov; N₀² ≥ 4n).
Hence E[A] ≥ n/8 − 3N₀/4 ≥ n/8 − 1.5√n − 1.5, and with K ≥ √N₀ − 1 ≥ √2n^{1/4} − 1, N₀ ≤ 2√n + 2:
  E[Σλ_iθ_{i−1}d_i] ≥ cδ²E[A] = (K/(4N₀²))E[A] ≥ (√2x−1)(x⁴/8 − 1.5x² − 1.5)/(16(x²+1)²),  x := n^{1/4} ≥ 2^{5/2}.
Dividing by x: (√2−1/x) increases in x, and y ↦ (y²/8−1.5y−1.5)/(y+1)² increases (its derivative times (y+1)³ is 1.75y+1.5 > 0);
at x = 2^{5/2} (y = 32) the bound is (1.23744)(78.5/1089)/16 = 0.005575. So **E[Σ_{i≤n}λ_iθ_{i−1}d_i] ≥ 0.0055·n^{1/4} ≥ 7·10^{−4}n^{1/4}**
for every n ≥ 2^{10}. ∎

*Numerical evidence* (`code_blindL2/lemmaQ_check.py`): on a toy instance (n = 16, N₀ = 4, K = 2, all 2^{16} paths) (Q1) holds exactly and
max_{l,atom}|E[Σ_{i>l}X_i|F_l]| = 0.5; (Q2) holds exactly. Monte Carlo of the actual construction: E[b]/n^{1/4} ≈ 0.072, 0.059, 0.050,
0.047 for n = 2^{10}, 2^{12}, 2^{14}, 2^{16} (proven lower bounds 0.0056, 0.0079, 0.0092, 0.0100), and Z^f stayed in [−1,0].
*Remark.* Lemma Q is used only through (a) and (b); λ_i ∈ [−1,1] F_{i−1}-measurable, θ ∈ [0,1] a function of s_1..s_n, exactly as stated.

## 3. Lemma R1 [proved; per-scale errors ≤ 589·2^{−M}|J| and ≤ 601·2^{−M}|J|, so |e₁|,|e₂| ≤ n2^{10}2^{−M}|J| ≤ n2^{12−M}|J|]

Setting of §6.2: M = M_n ≥ 12, 2^M ≥ 2^{14}n, scales i = 1..n. J a level-l node (l ≥ 0), |J| = |N_l|.
*Scales i ≤ l vanish:* (5/8)2^{−Mi} ≥ (5/8)2^{−Ml} > |N_l|, so κ_i^ε(t−u) = 0 for t, u ∈ J.
*Scales i > l, untruncated.* J is a union of level-(i−1) nodes and ∂J ⊂ 𝓔_{i−1}. In J: the set within 2^{1−Mi} of 𝓔_{i−1} has
measure ≤ 2^{4−M}|J|; the set within w_i = 2^{3−Mi} of 𝓔_{i−1} has measure ≤ 2^{6−M}|J| (fractions 2^{2−Mi}/|N_{i−1}|, 2^{4−Mi}/|N_{i−1}|;
empty for i = 1 in the second case since Λ_1 = λ_1). Off the first set, Lemma P gives κ_i*1_J = 2, κ_i*θ1_J = 2θ_{i−1}; on it, both
differ from these by ≤ 2. Off the second set Λ_i = λ_i, and |Λ_i−λ_i| ≤ 2 on it. On each level-(i−1) node N ⊂ J (Lemma C):
E_N[c_iθ] = (2/π)d_i(N) + O(2π2^{−M}), E_N[c_i] = 0.
 * B_i(1_J,θ1_J) = T1_i + T2_i with T1_i = ∫_JΛ_ic_iθ(κ_i*1_J), T2_i = ∫_JΛ_ic_i(κ_i*θ1_J).
   T1_i = 2∫_JΛ_ic_iθ + O(2^{5−M}|J|) = 2∫_Jλ_ic_iθ + O((2^5+2^8)2^{−M}|J|) = (4/π)|J|E_J[λ_id_i] + O((32+256+4π)2^{−M}|J|).
   T2_i = 2∫_JΛ_ic_iθ_{i−1} + O(2^{5−M}|J|) = 2Σ_N|N|λ_i(N)θ_{i−1}(N)E_N[c_i] + O((32+256)2^{−M}|J|) = O(288·2^{−M}|J|).
 * B_i(θ1_J,θ1_J) = 2∫_JΛ_ic_iθ(κ_i*θ1_J) = 4∫_JΛ_ic_iθθ_{i−1} + O(2^{6−M}|J|) = 4∫_Jλ_ic_iθθ_{i−1} + O((2^6+2^9)2^{−M}|J|)
   = (8/π)|J|E_J[λ_iθ_{i−1}d_i] + O((64+512+8π)2^{−M}|J|).
(E_J averages the node values: on J the s_i, i > l, are i.i.d. fair.) Summing over the ≤ n scales l < i ≤ n gives both identities,
with |e₁| ≤ n(576+4π)2^{−M}|J|, |e₂| ≤ n(576+8π)2^{−M}|J|, both ≤ n2^{10−M}|J| ≤ |J|/16 in Example R. For ε < 2^{−Mn}/2 every
scale is untruncated, so B^ε = B. ∎
*General ε (first identity).* Call scale i *kept* if ε < 2^{−Mi}/2 (then it is untruncated). The intervals [2^{−Mi}/2, (15/8)2^{−Mi})
are pairwise disjoint (2^M > 15/4), so at most one scale i_ε has ε in its interval; all other non-kept scales are killed. Kept scales
i > l obey the computation above; scale i_ε contributes |B_{i_ε}^ε(1_J,θ1_J)| ≤ 4min(|J|,‖θ1_J‖₁) ≤ 4|J| (§1.6(b)). Hence
B^ε(1_J,θ1_J) = (4/π)|J|E_J[Σ_{i>l, kept}λ_id_i] + e₁' + e₃, |e₁'| ≤ n2^{12−M}|J|, |e₃| ≤ 4|J|. ∎
*Node bound (consequence).* The kept scales are an initial segment i ≤ m, and by Lemma Q(a) twice,
|E_J[Σ_{l<i≤m}λ_id_i]| = |E_J[Z_l] − E_J[Z_m]| ≤ 2 (Z_j := E[Σ_{i>j}λ_id_i | F_j]); so for nodes |B^ε(1_J,θ1_J)| ≤ (8/π + 1/16 + 4)|J|.

## 4. Lemma R2 [proved: (ii) with 18.7 in place of 33 (so correction R-4 is not needed), (iii) with 31.8 in place of 44]

Let J ⊂ I be an interval, ℓ := |J| > 0, ε > 0.

**(iii) |B^ε(1_J,1_J)| ≤ 31.8ℓ.** B_i^ε(1_J,1_J) = 2∫_JΛ_ic_i(κ_i^ε*1_J) = 2m_i(ε)∫_JΛ_ic_i + O(2^{4−Mi}) (Lemma P; the boundary layer has
measure ≤ 2^{2−Mi} and |κ_i^ε*1_J − m_i| ≤ 2). Λ_i is C^∞, so integrating by parts,
|∫_JΛ_ic_i| ≤ (2 + TV(Λ_i;J))/(2π2^{Mi}) and TV(Λ_i;J) ≤ 2#{p ∈ 𝓔_{i−1}: dist(p,J) < w_i} ≤ 2(ℓ/|N_{i−1}| + 2) (§1.8).
So |∫_JΛ_ic_i| ≤ (3/π)2^{−Mi} + (4/π)2^{−M}ℓ and |B_i^ε(1_J,1_J)| ≤ (12/π+16)2^{−Mi} + (16/π)2^{−M}ℓ, and B_i^ε = 0 unless
2^{−Mi} < 1.6ℓ. Summing (geometric series ≤ 1.6004ℓ, at most n scales, n2^{−M} ≤ 2^{−14}): ≤ 31.72ℓ + 0.001ℓ. ∎
(No martingale property is needed; the same proof with Λ ≡ 1 is §1.6(a).)

**(ii) |B^ε(1_J,θ1_J)| ≤ 18.7ℓ.** If ℓ = 1, J = I is the level-0 node and the node bound of §3 gives ≤ 6.7. Otherwise let l ≥ 0 with
|N_{l+1}| ≤ ℓ < |N_l| (if l ≥ n all scales vanish). Scales i ≤ l vanish (as in §3, ℓ < |N_l|). Scale l+1 and the partial scale (if
any): ≤ 4ℓ each (§1.6(b)). Killed scales: 0. Remaining: untruncated scales i ∈ [l+2, m]. For these, 2^{−Mi} ≤ 2^{2−M}|N_{i−1}| ≤ 2^{2−M}ℓ.
 *Localisation.* Let G_i := {t ∈ J : dist(t,ℝ∖J) ≥ 2^{1−Mi}, dist(t,𝓔_{i−1}) ≥ 2^{1−Mi}}. At most ℓ/|N_{i−1}| + 2 points of 𝓔_{i−1}
 are within 2^{1−Mi} of J, so |J∖G_i| ≤ (ℓ/|N_{i−1}| + 3)2^{2−Mi} ≤ 2^{6−M}ℓ. By Lemma P, B_i(1_J,θ1_J) = ∫_J h_i + R_i with
 h_i := Λ_ic_i(2θ + 2θ_{i−1}) and |R_i| ≤ 4|J∖G_i| ≤ 2^{8−M}ℓ. Replacing Λ_i by λ_i costs ≤ 8·(ℓ/|N_{i−1}|+2)2w_i ≤ 3·2^{9−M}ℓ.
 *Splitting into nodes.* J = P_i^L ∪ (⋃ full level-(i−1) nodes N ⊂ J) ∪ P_i^R with |P_i^L|, |P_i^R| ≤ |N_{i−1}|. On a full node
 ∫_N λ_ic_i(2θ+2θ_{i−1}) = |N|λ_i(N)[(4/π)d_i(N) + ρ_N], |ρ_N| ≤ 4π2^{−M} (Lemma C; the θ_{i−1}-part is exactly 0). On the two
 remnants, |∫| ≤ 4(|P_i^L| + |P_i^R|) ≤ 8|N_{i−1}|.
 *Regrouping (where Lemma Q(a) enters).* Let 𝒩* be the maximal nodes of level ≥ l+1 contained in J (disjoint; J contains no level-l
 node since ℓ < |N_l|). Every full level-(i−1) node N ⊂ J (i−1 ≥ l+1) lies in exactly one N* ∈ 𝒩*, of level L* ≤ i−1, and
 conversely all level-(i−1) subnodes of N* are full nodes of J. Hence
   Σ_{i=l+2}^{m} Σ_{N full, level i−1} (4/π)|N|λ_i(N)d_i(N) = (4/π) Σ_{N*∈𝒩*} |N*| E_{N*}[Σ_{L*<i≤m} λ_id_i],
 and |E_{N*}[Σ_{L*<i≤m}λ_id_i]| ≤ 2 by Lemma Q(a) at levels L* and m (as in §3). This is ≤ (8/π)Σ|N*| ≤ (8/π)ℓ.
 *Total.* 4ℓ + 4ℓ + (8/π)ℓ + 8Σ_{j≥l+1}|N_j| + n(2^8 + 3·2^9 + 4π)2^{−M}ℓ ≤ (8 + 2.547 + 8.003 + 0.111)ℓ ≤ 18.7ℓ. ∎
**(ii′)** |B^ε(1_J,(1−θ)1_J)| ≤ |B^ε(1_J,1_J)| + |B^ε(1_J,θ1_J)| ≤ 50.5ℓ.
*Remark on R-4.* With this bookkeeping the constant 33 of R2(ii) is correct; no change to 37 is required.

## 5. Example R

Data as in §6.2 (θ, λ_i from §2 with n signs, M = M_n, η_n = 2^{−2M_nn}, Y_n = 10n²); kernel CZ, symmetric (§1.8); μ = μ₀/4 has
μ(B(x,r)) ≤ r (§1.9); blocks do not interact (§1.9). Since μ = μ₀/4, P^μ = P^{μ₀}/16 and μ(E) = μ₀(E)/4; below everything is
for μ₀ and constants change by a factor 4. U_n := L_n^−∪L_n^+, h_n^± := Y_n ± η_n.

### 5.1 ¬(W1) [proved]
Q_n := [−1/2,1/2]×[Y_n−1, Y_n] contains h_n^− and not h_n^+, and no other block (blocks are ≥ 20n apart), so μ₀|_{Q_n} is the inner
layer of block n and Φ_ε(Q_n) is a same-layer integral: Φ_ε(Q_n) = B^ε(θ1_I, θ1_I) exactly. For ε < 2^{−M_nn}/2, by §3 (J = I, l = 0)
and Lemma Q(b): Φ_ε(Q_n) ≥ (8/π)·0.0055·n^{1/4} − 1/16 (≥ (8/π)·7·10^{−4}n^{1/4} − 1/4 as claimed). For n > A, AQ_n lies in
the strip |x₂ − (Y_n − 1/2)| ≤ A/2 which meets only block n, so μ₀(AQ_n) ≤ 1. Given A ≥ 1, C < ∞ choose n > A with
(8/π)·0.0055n^{1/4} − 1/16 > 4C and ε < 2^{−M_nn}/2: |Φ^μ_ε(Q_n)| > Cμ(AQ_n). So (W1) fails for every A, C. ∎

### 5.2 (W2)_a with A = a, for every a > 1 [proved]
*Claim.* For every closed square Q and ε > 0: |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ C_aμ₀(aQ), C_a := max(63.6 + ‖g'‖_∞, 4n₀(a)), where n₀(a) is the
least n₀ ≥ 2^{10} with 2^{M_nn} ≥ 6.4a/(a−1) for all n ≥ n₀ (n ↦ M_nn is increasing; for all a ≥ 1 + 2^{−20000}, n₀(a) = 2^{10}).
Since K is symmetric, P_ε(E,F) = P_ε(F,E); and μ₀(aQ) ≤ μ₀(a·aQ). So both inequalities of (W2)_a hold with A = a.
*Proof.* Let Q have centre (z₁,z₂) and half-side r > 0 (r = 0 is trivial: μ₀ has no atoms). V := [z₂−r,z₂+r], V_a := [z₂−ar,z₂+ar],
J := I∩[z₁−r,z₁+r] ⊂ J_a := I∩[z₁−ar,z₁+ar]. Q ∩ L_n^± is J×{h_n^±} if h_n^± ∈ V and empty otherwise; likewise for aQ with V_a, J_a.
By (4.1), P_n := P_ε(aQ,Q)|_n = B^ε(f_{aQ}, f_Q) + err_n, |err_n| ≤ δ_nμ₀(Q∩U_n) ≤ (‖g'‖_∞+1)μ₀(Q∩U_n) (in fact δ_n → 0). Cases:
 (A) h_n^± ∈ V. f_Q = 1_J, f_{aQ} = 1_{J_a}; B^ε(1_{J_a},1_J) = B^ε(1_J,1_J) + B^ε(1_{J_a∖J},1_J), so |·| ≤ 31.8|J| + 12.01|J_a|
     (R2(iii), Lemma Adj with F = J, E = J_a∖J) ≤ 43.9|J_a| = 43.9μ₀(aQ∩U_n).
 (B) h_n^− ∈ V, h_n^+ ∉ V (then h_n^+ > z₂+r). (B1) h_n^+ ∈ V_a: f_Q = θ1_J, f_{aQ} = 1_{J_a}; |B^ε(1_{J_a},θ1_J)| ≤ 18.7|J| + 12.01|J_a|
     ≤ 30.8μ₀(aQ∩U_n) (R2(ii), Lemma Adj with weight θ on F = J). (B2) h_n^+ ∉ V_a: then z₂+ar < h_n^+ ≤ z₂+r+2η_n, so
     r < 2η_n/(a−1) and |J_a| < 4aη_n/(a−1); both densities live on the inner layer, so P_n = B^ε(θ1_{J_a},θ1_J) exactly. If
     n ≥ n₀(a), |J_a| ≤ (5/8)2^{−M_nn}, K₁ vanishes on J_a×J_a and P_n = 0; if n < n₀(a), |P_n| ≤ 4n‖θ1_J‖₁ ≤ 4n₀(a)μ₀(Q∩U_n)
     (§1.6(b)) — this is correction R-2.
 (C) h_n^+ ∈ V, h_n^− ∉ V: as (B) with θ replaced by 1−θ: (C1) ≤ 50.5|J| + 12.01|J_a| ≤ 62.6μ₀(aQ∩U_n) (R2(ii′)); (C2) as (B2).
 (D) h_n^± ∉ V: μ₀(Q∩U_n) = 0 and P_n = 0.
In (A), (B1), (C1) aQ contains both layers over J_a, so μ₀(aQ∩U_n) = ∫_{J_a}(θ + 1−θ) = |J_a|. Summing over n:
|P_ε(aQ,Q)| ≤ Σ_n |P_n| ≤ C_a Σ_n μ₀(aQ∩U_n) = C_aμ₀(aQ). ∎
*On R-1.* The bound in (B1) is in terms of |J_a| = μ₀(aQ∩U_n), not μ₀(Q∩U_n) = ∫_Jθ (which can be ≪ |J_a|); so the proof gives A = a,
as in R-1. (Whether A = 1 also works was not examined; it is not claimed.)

**Conclusion R [proved]:** for every a > 1, (W2)_a holds and (W1) fails, for one fixed μ (μ(B(x,r)) ≤ r) and one fixed smooth
symmetric CZ kernel of dimension 1 on ℝ².

## 6. Example R′

*Setup [proved].* (t,s) := (t_n, s_n) is an orthonormal coordinate system centred at p_n. On L_n^± one has s = ±η_n, ζ(s) = 1, so
φ_{n,i}(x) = Λ_i(t)c_i(t) and |x−y| = |t−u| (same layer) or ((t−u)²+4η_n²)^{1/2} (opposite layers): the kernel restricted to block n is
literally the one of Example R, and §§1.6–1.10, 3, 4 hold verbatim in the coordinate t = t_n. CZ bounds, symmetry, growth μ₀(B(x,r)) ≤ 4r
and non-interaction of blocks: §1.8, §1.9 (the lines p_n+ℝe are n/(√2η_{n+1}) ≥ 2^{10}/(√2η_{2^{10}+1}) apart).

### 6.1 ¬(W3) [proved]
B_n = B̄(c_n, R_n), c_n := p_n − R_ne^⊥, R_n = 1/(4η_n). For p_n + te ∓ η_ne^⊥: |·−c_n|² = t² + (R_n ∓ η_n)², which is ≤ R_n² iff
t² ≤ ±2R_nη_n − η_n² = ±1/2 − η_n²; so B_n ⊃ L_n^− (|t| ≤ 1/2) and B_n ∩ L_n^+ = ∅. For m ≠ n the e^⊥-coordinate of block m relative
to c_n is (Y'_m − Y'_n)/√2 + R_n ± η_m: for m > n it is ≥ n/(√2η_{n+1}) + R_n − η_m > AR_n as soon as n/(√2η_{n+1}) > A/(4η_n), i.e.
A < 2√2·n·η_n/η_{n+1} (and η_n/η_{n+1} ≥ 2^{2M_n} ≥ 2^{48}, so this holds for all large n); for m < n it is
≤ −(n−1)/(√2η_n) + R_n + 1 < −AR_n once n ≥ A + 2. So for n ≥ n₁(A), AB_n ∩ supp μ₀ ⊂ U_n and μ₀(AB_n) ≤ 1, and μ₀|_{B_n} is the
inner layer of block n. Hence
Φ_ε(B_n) = B^ε(θ1_I,θ1_I) ≥ (8/π)·0.0055n^{1/4} − 1/16 for ε < 2^{−M_nn}/2 (§3, Lemma Q(b)), and (W3) fails for every A, C. ∎

### 6.2 (W4)_a with A = 3a, for every a > 1 [proved]
*Claim.* For every closed disc B and ε > 0: |P_ε(aB,B)| = |P_ε(B,aB)| ≤ C'_aμ₀(3aB), C'_a := max(155.4 + ‖g'‖_∞, 15n₀'(a)), where
r_*(a) := max(1, 2/(a−1)) and n₀'(a) is the least n₀ ≥ 2^{10} with 2^{M_nn} ≥ 3.2a·r_*(a) for all n ≥ n₀. As μ₀(3aB) ≤ μ₀(3a·aB),
both inequalities of (W4)_a hold with A = 3a.
*Proof.* Fix a block n, write η := η_n, and let B = B̄(z,r), z = (z_t,z_s) in block coordinates. For σ ∈ {−,+} and R > 0 put
ρ_σ := |z_s − ση| and J^σ(R) := I ∩ [z_t − h_σ(R), z_t + h_σ(R)], h_σ(R) := (R² − ρ_σ²)^{1/2} (J^σ(R) := ∅ if R < ρ_σ): the t-projection
of B̄(z,R) ∩ L_n^σ. All these chords are centred at z_t, so their inclusions are decided by the half-lengths. By symmetry (swap the
layers and θ ↔ 1−θ; the bounds R2(ii′), Lemma Adj cover 1−θ) assume z_s ≤ 0; then ρ_− ≤ ρ_+ and J^+(R) ⊂ J^−(R) for all R.
If B misses the line s = −η it misses both layers and P_n = 0. Otherwise ρ_− ≤ r, hence |z_s| ≤ r + η.
 *Tiny discs, r < r_*(a)η.* diam(aB) < 2a r_*(a)η; for n ≥ n₀'(a) this is ≤ (5/8)2^{−M_nn}, so K = 0 on (aB∩U_n)² and P_n = 0.
 For n < n₀'(a): for x ∈ U_n, ∫_{U_n}|K(x,y)|dμ₀(y) ≤ Σ_{i≤n} 2·2^{M_ni}μ₀(B(x,(15/8)2^{−M_ni})) ≤ 15n, so |P_n| ≤ 15n₀'(a)μ₀(B∩U_n).
 *Main case, r ≥ r_*(a)η.* (1) J^−(r) ⊂ J^+(ar): h_−(r)² ≤ h_+(ar)² ⟺ 4η(−z_s) ≤ (a²−1)r², implied by 4η(r+η) ≤ (a²−1)r², which
 holds for r ≥ 2η/(a−1) (the positive root of (a²−1)x² − 4ηx − 4η²). (2) J^−(ar) ⊂ J^+(3ar): ⟺ 4η(−z_s) ≤ 8a²r², implied by
 4η(r+η) ≤ 8r², true for r ≥ η. Put F := J^+(r), D := J^−(r)∖F = D_L ∪ D_R (two intervals), F_a := J^+(ar), D_a := J^−(ar)∖F_a,
 Ĵ := J^−(ar). Then f_B = 1_F + θ1_D, f_{aB} = 1_{F_a} + θ1_{D_a}, F ∪ D ⊂ F_a (by (1)), D_a ∩ F_a = ∅, everything ⊂ Ĵ, and by (2)
 and J^+(3ar) ⊂ J^−(3ar): μ₀(3aB∩U_n) = ∫_{J^−(3ar)}θ + ∫_{J^+(3ar)}(1−θ) ≥ |J^+(3ar)| ≥ |Ĵ|. By (4.1), P_n = B^ε(f_{aB},f_B) + err,
 |err| ≤ δ_nμ₀(B∩U_n) ≤ (‖g'‖_∞+1)μ₀(3aB∩U_n), and
  B^ε(f_{aB},f_B) = B^ε(1_{F_a},1_F) + Σ_{X=L,R}B^ε(1_{F_a},θ1_{D_X}) + B^ε(1_F,θ1_{D_a}) + Σ_{X=L,R}B^ε(θ1_{D_a},θ1_{D_X})
  (symmetry of B^ε used in the third term). Bounds: first ≤ 31.8|F| + 12.01|F_a| (R2(iii) + Adj with E = F_a∖F); each of the
  second ≤ 18.7|D_X| + 12.01|F_a| (D_X ⊂ F_a: R2(ii) on D_X + Adj with E = F_a∖D_X, weight θ on D_X); third ≤ 12.01|Ĵ| (Adj: interval
  F, E = D_a disjoint from F ⊂ F_a, weight θ on E); each of the fourth ≤ 12.01|Ĵ| (Adj: interval D_X ⊂ F_a, E = D_a). Total
  ≤ 122.6|Ĵ| (for z_s > 0, with R2(ii′) in place of R2(ii): ≤ 154.4|Ĵ|) ≤ 154.4μ₀(3aB∩U_n).
Summing over n gives the claim. ∎
*Why 3a.* The terms with θ1_{D_a} are bounded by |D_a|, which is controlled by μ₀ of a disc whose *outer-layer* chord covers J^−(ar);
(2) shows 3aB is such a disc. (The proof does not show that A = a fails; that is not claimed.)

**Conclusion R′ [proved]:** for every a > 1, (W4)_a (with A = 3a) holds and (W3) fails, for one fixed μ and one fixed smooth symmetric
CZ kernel of dimension 1.

## 7. Numerics (evidence only)
* `code_blindL2/lemmaQ_check.py`: see §2 (identities (Q1), (Q2) exact on all 2^{16} paths of a toy instance; (a) holds with margin
  0.5 there; Monte Carlo (b)/n^{1/4} ≈ 0.072…0.047 for n = 2^{10}…2^{16}, above the proven 0.0056…0.0100).
* `code_blindL2/calculus_check.py`: reduced scale M = 9, n = 2 (scales 2^{−9}, 2^{−18}), grid 2^{−22}, smooth ω and ρ, test martingale
  θ = 1/2 + 0.3s_1 + (0.15+0.05s_1)s_2, λ_1 = 1, λ_2 = s_1, Λ_2 = λ_2*ρ_{w_2}. Results: B(1_I,θ1_I) = 0.44388 vs (4/π)E[Σλ_id_i] =
  0.44563; B(θ1_I,θ1_I) = 0.55664 vs (8/π)E[Σλ_iθ_{i−1}d_i] = 0.56023; on a level-1 node B(1_J,θ1_J)/|J| = 0.2496 vs 0.2547 (the
  relative deviations 0.4–2% are of the predicted order 2^{4−M}); on 40 random intervals and truncations, max |B^ε(1_J,θ1_J)|/|J| =
  0.44 and max |B^ε(1_J,1_J)|/|J| = 0.29 (proved bounds 18.7, 31.8). The factors 4/π, 8/π and the vanishing of the
  θ_{i−1}-terms are thus confirmed at small scale. Real parameters (M ≥ 24, n ≥ 2^{10}) are out of numerical reach.

## 8. Verdicts (level 2)

| Statement | Verdict |
|---|---|
| §A: properties of g, Θ, θ_j; Lemma 4.1; digits | VALID (reconstructed) |
| §A: Lemma 4.2 (both bounds) | VALID (reconstructed; the first bound holds even with main term (√2/π)√k) |
| §A: Lemma 4.3(a) (§4 kernel), (b), (c) | VALID (reconstructed; (a) with 28.1, (c) with 12.2, for any disjoint E and [0,1] weights) |
| §A: kernel CZ bounds (§4.1, §6.2, R′), measure growth, "where K lives" | VALID (reconstructed) |
| §A: Lemma 4.4 and (4.1) | VALID (reconstructed; error δ_n·min(·) with δ_n → 0) |
| Lemma Q (a), (b), constant 7·10^{−4} | VALID (own construction; (b) with 0.0055·n^{1/4} for all n ≥ 2^{10}) |
| Lemma R1 (both identities, error n2^{12−M}|J|, general-ε version) | VALID (reconstructed; errors ≤ n2^{10−M}|J|) |
| Lemma R2 (ii) 33 and (iii) 44 | VALID (reconstructed with 18.7 and 31.8; correction R-4 unnecessary; Λ-weighted 4.3(a) even holds with 37) |
| Example R: ¬(W1) | VALID (reconstructed) |
| Example R: (W2)_a with A = a, all squares, all ε (corrections R-1, R-2) | VALID (reconstructed) |
| Example R′: setup, ¬(W3) | VALID (reconstructed) |
| Example R′: (W4)_a with A = 3a, all discs, all ε | VALID (reconstructed; no random-walk estimates needed with A = 3a) |

*Notes for the coordinator.* (1) R-3 is right that the §4 proof of 4.3(a) does not transfer verbatim (it uses |∫_J c_i| = O(2^{−Mi}),
which fails for a general weight |Λ_i| ≤ 1, e.g. Λ_i ≈ sgn c_i); with the actual Λ_i (bounded variation per node, n2^{−M} ≤ 2^{−14})
the Λ-weighted 4.3(a) holds with 31.8 ≤ 37, so the replacement by R2(iii) is harmless either way. (2) R-4 is unnecessary (18.7 ≤ 33).
(3) My Lemma Q construction (stopped walk θ plus a reflected bookkeeping process Z^f in [−1,0]) is independent of the original.
(4) In ¬(W1)/¬(W3) the threshold n depends on A (n > A, resp. n ≥ n₁(A)), as it should.

**Overall (level 2): Example R — VALID; Example R′ — VALID.** No statement was found false. Not assessed (no content given or out of
scope): the remark "growth ≈ (log 1/η)^{1/4} is the best this mechanism can give" (its "upper bound below" is not in the statements file),
the reference to F2, and the verification of Example S (§4.3, withheld). Comparison with the written proof was not possible under the
blindness rule and is left to the coordinator.
