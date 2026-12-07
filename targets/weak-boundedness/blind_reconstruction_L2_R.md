# Blind reconstruction, LEVEL 2 — Examples R and R′ (N036)

Role: blind reconstructor (level 2). Input read: `targets/ROLES.md`, `targets/weak-boundedness/level2_statements_R.md`
(statements only), `problems/N036-*/problem.tex`. No other file of the target folder was read.
Scratch code: `targets/weak-boundedness/code_blindL2/`.

Status: IN PROGRESS.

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

**(a) for the §4 kernel (Λ ≡ 1, any M ≥ 2, any k).** For an interval J of length ℓ: by Lemma P, B_i^ε(1_J,1_J) = 2∫_J c_i(κ_i^ε*1_J)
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
*Step 3 (E|S| ≥ √(k/2)).* For k = 2m+1, E|S| = (2m+1)·C(2m,m)/4^m (standard: E|S_{2m+1}| = E|S_{2m}| + P(S_{2m}=0) = …; or
by the reflection identity) and C(2m,m) ≥ 4^m/(2√m), so E|S| ≥ (2m+1)/(2√m) ≥ √((2m+1)/2).
[Check of the formula used: E|S_{2m+1}| = E|S_{2m}+s| = E|S_{2m}| + P(S_{2m}=0) (|y±1| averages to |y| for y ≠ 0 and to 1 for y = 0)
and E|S_{2m}| = 2m·C(2m−1,m−1)/2^{2m−1}·½·… — instead of this route we verified numerically for k ≤ 401 that E|S_k| ≥ √(k/2);
an analytic route that needs no formula: Szarek's sharp Khintchine inequality E|Σa_is_i| ≥ 2^{−1/2}(Σa_i²)^{1/2}.]
Conclusion: B(1_I,χ_G) ≥ (2/π)E|S| − k(40+8π)2^{−M} ≥ (√2/π)√k − k(144+8π)2^{−M}, and
B(χ_G,χ_G) = (8/π)E|S|/4 + O(k(64+8π)2^{−M}) ≥ (√2/π)√k − k(256+8π)2^{−M} ≥ √k/(2√2π) − k(256+8π)2^{−M}. ∎

### 1.8 The kernels are smooth symmetric CZ kernels (d = 1) [proved]
For each of the kernels (§4.1, §6.2, §C): the (n,i) term [resp. (k,i)] is C^∞ (ζ, Λ_i = λ_i*ρ_{w_i}, cos and Θ are C^∞), symmetric
in (x,y) (Θ is even), and vanishes unless (5/8)2^{−Mi} < |x−y| < (15/8)2^{−Mi} (≤ 2^{−10}) and min(|σ(x)|,|σ(y)|) < 1/4, where σ is
the transversal coordinate of block n (x₂−Y_n, resp. s_n(x)). The strips {|σ| < 1/4 + 2^{−10}} of distinct blocks are disjoint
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
*Where K lives:* if x, y ∈ supp μ₀ and K(x,y) ≠ 0, the active term (n,i) has |x−y| < 2^{−10} and one of x, y in the strip of block n;
so both points lie within 1/4 + 2^{−10} of block n's line, hence (by the block separation) both lie in block n. Blocks do not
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
