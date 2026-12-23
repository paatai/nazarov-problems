Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): fluctuations of order r of the number of zeros of the Gaussian entire function

- Input: `blind_statements_A.md`, md5 569cb5cca4b1ff1e409e16ab0fcfe666. Nothing else in the target folder was listed or opened. The hints file was not opened. The sheet N076, the folders `jlm-*`, `gef-linear-statistics*` and `paper/jlm-constants` were not opened.
- Tuesday 22 December 2026. Start 01:16 PT; first version, with all proofs, 01:32 PT; final version 01:46 PT. The proofs are those of the first version; Sections 9–11 and a few explanations were added.
- **All proofs below were found at level 1.** The literature was searched only after the first version was on file.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1, the limit p_1: exists, finite, convex, even | VALID | Section 4.1 |
| Theorem 1, LDP for Φ_T/T, good rate I | VALID | Section 4.3 |
| Theorem 1, properties of I (finite, continuous, strictly increasing on [0,∞)) | VALID | Sections 4.2, 7.1 |
| Theorem 2, LDP for (n(r)−r²)/r and the tail limits | VALID | Section 5 |
| Theorem 3(a) | VALID | Section 6 |
| Theorem 3(b), with the error O(δ log δ) | VALID | Section 7 |

No correction of a statement is needed.

**The weak points that were attacked first.**
- *Exponential moments for all θ.* |∇U| has infinite variance, but the flux through a short arc is an increment of an argument. It is controlled by a ratio of two maxima, and this ratio has all moments, also jointly for many arcs (Section 2).
- *Zeros near the segment.* They make the flux discontinuous as a function of F. They only matter on events whose probability decays like exp(−cd²) at distance d from a cut (Lemmas 3.1 and 3.3).
- *Long-range dependence.* On ℝ the process F(x)e^{−x²/2} has analytic paths, so its values on one short interval determine it everywhere. There is no mixing in total variation, and blocks cannot be replaced by independent ones exactly. The coupling of Lemma 3.2 has a small error instead.
- *Curvature.* It enters only through one arc of a fixed length L (Section 5).

**Route.**
1. The flux through a short arc is at most C(1+log(max of |F| over a disc / max over a smaller disc)). Taylor coefficients at distant points are almost independent; this gives E exp(q|Φ_T|) ≤ exp(C(1+q)⁴(T+1)) for all q.
2. F is an integral of white noise on the plane. If one cuts the plane along a line and resamples the noise on one side, one gets two *independent* Gaussian entire functions that agree with F on their own side up to an error exp(−d²/2) at distance d from the cut. The error in the flux sits near the cut: all its exponential moments are bounded, whatever the lengths of the two parts are.
3. A binary tree of such cuts replaces the flux by a sum of i.i.d. fluxes through blocks of length L. The error per unit length is O_s(1/L) at exponential order s, and it is quadratic in s near 0.
4. So Theorem 1 follows from Cramér's theorem; no differentiability of p_1 is needed. The circle is treated in the same way with arcs of length L, which become straight as r → ∞. The quadratic bound in 3 allows us to interchange the limits T → ∞ and θ → 0 (Theorem 3(a)).
5. Large δ: a Gaussian change of measure gives the upper bound for J. The convexity of y ↦ ∫U(x+iy)dx + Ty² and an explicit Vandermonde determinant give the lower bound.

## 1. Conventions

C, c are positive absolute constants that may change from line to line. D(a,ρ) is the open disc, dA the area measure. All Gaussian families are centred and circular (Eξη = 0), so their law is determined by the numbers Eξη̄. "Standard" means E|ξ|² = 1. "GEF" means Gaussian entire function.

Put F\*(z) = F(z)e^{−|z|²/2}, U = log|F\*|. For a ∈ ℂ let F_a(z) = F(a+z) exp(−āz−|a|²/2). From E F(z)F̄(w) = e^{zw̄} we get

(1.1) F_a is a GEF, and |F_a(z)| = e^{|z|²/2}|F\*(a+z)|;

(1.2) |E F\*(z) \overline{F\*(w)}| = e^{−|z−w|²/2}.

The functions F(e^{iα}z) and \overline{F(z̄)} are GEFs too. Hence

(1.3) U∘A has the same law as U for every isometry A of the plane.

An *arc* is a segment or an arc of a circle of radius ≥ 1 (the whole circle is allowed), with a continuous unit normal ν; |γ| is its length. If F has no zero on γ, let

Φ_F(γ) = (1/2π) ∫_γ ∂_νU ds.

The mean number of zeros in a Borel set B is |B|/π. So a given arc almost surely contains no zero. By (1.3), Φ_F(Aγ) has the law of Φ_F(γ) for every isometry A (Aγ carries the image of ν). We have Φ_F([0,T]) = Φ_T with ν = i. For the circle |z| = r with the outer normal, Φ_F = n(r)−r² by Green's formula, because Δlog|F| = 2πΣδ_{zeros} and Δ|z|²/2 = 2.

(1.4) If h is analytic without zeros near γ, then ∫_γ ∂_ν log|h| ds = −Δ_γ arg h, where Δ_γ arg is the increment of a continuous argument along γ in the direction τ = −iν. (Cauchy–Riemann: ∂_ν log|h| = Re(iτh′/h) = −Im(τh′/h).)

So for two functions F, F′ without zeros on γ

(1.5) Φ_F(γ) − Φ_{F′}(γ) = −(1/2π) Δ_γ arg(F/F′).

(1.6) E|Φ_F(γ)| < ∞ and E Φ_F(γ) = 0. Indeed |∇U(0)| = |ζ_1/ζ_0| has a finite mean, the law of ∇U(z) does not depend on z and is invariant under rotations by (1.3). So E∂_νU(z) = 0, and we can use Fubini's theorem.

## 2. Exponential moments of the flux

**Lemma 2.1.** Let f ≢ 0 be entire, M = max_{|z|≤6}|f|, m = max_{|z|≤1}|f|. If γ ⊂ D̄(0,1) is an arc with |γ| ≤ 2 and f has no zero on γ, then |Δ_γ arg f| ≤ C log(M/m).

*Proof.* Let |w| ≤ 1, |f(w)| = m. Let z_1,…,z_n be the zeros of f in D̄(0,2), with multiplicity. Then |z_j−w| ≤ 3, and Jensen's formula in D(w,5) ⊂ D(0,6) gives n log(5/3) ≤ log(M/m). Let P = Π(z−z_j) and g = f/P. On |z| = 4 we have |P| ≥ 2ⁿ ≥ 1, so |g| ≤ M on D̄(0,4). Also |g(w)| ≥ m3^{−n}. So v = log(M/|g|) is harmonic and nonnegative in a neighbourhood of D̄(0,2), and v(w) ≤ log(M/m)+n log 3 ≤ C log(M/m). By Harnack's inequality v ≤ Cv(w) in D(0,3/2), hence |∇v| ≤ Cv(w) in D̄(0,1). By (1.4), |Δ_γ arg g| ≤ ∫_γ|∇v|ds ≤ 2Cv(w). For p ∉ γ the increment of arg(z−p) along γ is at most 2π in absolute value (at most π for a segment, and at most the increment 2π along the full circle if p is inside the circle, at most π if p is outside). Summing over the z_j, |Δ_γ arg f| ≤ 2πn + 2Cv(w) ≤ C log(M/m). ∎

For a ∈ ℂ let M_a(F) = max_{|z|≤6}|F_a|, m_a(F) = max_{|z|≤1}|F_a|, Y_a(F) = log(M_a/m_a) ≥ 0. By (1.1), U(a+z) = log|F_a(z)|−|z|²/2. So (1.4) and Lemma 2.1 give

(2.1) |Φ_F(γ)| ≤ C_0(1+Y_a(F)) for every arc γ ⊂ D̄(a,1) with |γ| ≤ 2 that contains no zero of F.

We call a sequence a_1,…,a_n of points *spread* if |a_j−a_k| ≥ |j−k|/5 − 1 for all j, k.

**Lemma 2.2.** If a_1,…,a_n is spread and q ≥ 0, then E exp(q Σ_j Y_{a_j}(F)) ≤ exp(C_1(1+q)⁴n).

*Proof.* We may assume q ≥ 1. By the Cauchy–Schwarz inequality it is enough to bound E ΠM_{a_j}^{2q} and E Πm_{a_j}^{−2q}.

*Positive moments.* |F_a|² is subharmonic and |F_a(z)|² ≤ e^{49}|F\*(a+z)|² for |z| ≤ 7. So M_a² ≤ C∫_{D(a,7)}|F\*|²dA. A point lies in at most C of the discs D(a_j,7), because the sequence is spread. Let V be the union of these discs, |V| ≤ 49πn. Then ΣM_{a_j}² ≤ C_2 𝓘 with 𝓘 = ∫_V|F\*|²dA. The covariance operator of F\* on L²(V) has a continuous kernel with absolute value e^{−|z−w|²/2}, so its norm is at most 2π and its trace is |V|. With its eigenvalues μ_i, 𝓘 has the law of Σμ_i|ξ_i|² with i.i.d. standard ξ_i. So for ε ≤ 1/(4π)

(2.2) E e^{ε𝓘} = Π(1−εμ_i)^{−1} ≤ exp(2ε|V|).

Since q log t ≤ ε′t + q log(q/(eε′)) for t > 0, we get with ε′ = 1/(4πC_2) that E ΠM_{a_j}^{2q} ≤ exp(nq log(Cq) + Cn).

*Negative moments.* Let J ≥ 1 be an integer and let ζ_{a,k} be the coefficients in F_a(z) = Σζ_{a,k}z^k/√k!. For fixed a they are i.i.d. standard. By Cauchy's inequality on |z| = 1, m_a ≥ |ζ_{a,k}|/√k!. So

(2.3) m_a^{−s} ≤ (J!)^{s/2} (max_{k<J}|ζ_{a,k}|)^{−s}, s > 0.

Let a ≠ b and d = |a−b| ≥ 6√J. For k, l < J

(2.4) |E ζ_{a,k} \overline{ζ_{b,l}}| ≤ e^{−d²/8}.

To see this write ζ_{a,k} = √k! ρ^{−k}(1/2π)∫F_a(ρe^{it})e^{−ikt}dt with ρ = √J. Here √k! ρ^{−k} ≤ 1, and for |z| = |w| = ρ, by (1.1) and (1.2), |E F_a(z)\overline{F_b(w)}| = e^{ρ²}e^{−|a+z−b−w|²/2} ≤ exp(J−(d−2√J)²/2). As 2√J ≤ d/3 and J ≤ d²/36, the exponent is at most −d²(2/9−1/36) ≤ −d²/8.

Let R = ⌈60√J⌉ and split {1,…,n} into the R residue classes modulo R. If j ≠ k are in one class 𝒦, then |a_j−a_k| ≥ |j−k|/5−1 ≥ |j−k|/10 ≥ 6√J. So by (2.4) the covariance matrix of (ζ_{a_j,k})_{j∈𝒦,k<J} is I+E, where E vanishes on the diagonal blocks and the sum of the absolute values in each row of E is at most 2JΣ_{i≥1}exp(−i²R²/800) ≤ 2JΣ_{i≥1}e^{−4.5iJ} ≤ 1/2. So the eigenvalues of I+E are in [1/2, 3/2]. With N = J|𝒦| the density of this vector is at most π^{−N}2^N e^{−(2/3)|ζ|²}. Hence EΨ(ζ) ≤ 3^N EΨ(√(3/2) ξ) for Ψ ≥ 0 and a standard Gaussian vector ξ. If s ≤ J, then E(max_{k<J}|ξ_k|)^{−s} ≤ 1+∫_1^∞ u^{−2J/s}du ≤ 2, because P(max_{k<J}|ξ_k| ≤ t) ≤ t^{2J}. So by (2.3)

E Π_{j∈𝒦} m_{a_j}^{−s} ≤ (2·3^J (J!)^{s/2})^{|𝒦|} ≤ exp(CJ² log(J+1)|𝒦|), s ≤ J.

Hölder's inequality for the R classes gives E Π_j m_{a_j}^{−2q} ≤ Π_𝒦(E Π_{j∈𝒦} m_{a_j}^{−2qR})^{1/R}. We take J = ⌈(122q)²⌉; then 2qR ≤ 2q·61√J ≤ J. So the product is at most exp(CJ²log(J+1)n/R) ≤ exp(CJ^{3/2}log(J+1)n) ≤ exp(Cq⁴n). ∎

**Corollary 2.3.** Let ℓ_T(θ) = log E e^{θΦ_T} for T > 0, ℓ_0 = 0. Then 0 ≤ ℓ_T(θ) ≤ C(1+|θ|)⁴(T+1).

*Proof.* Divide [0,T] into ⌈T⌉ equal intervals, use (2.1) at their midpoints and Lemma 2.2. The lower bound is Jensen's inequality and (1.6). ∎

## 3. Decoupling

**Lemma 3.1 (small values).** If γ ⊂ D̄(a,1) is an arc with |γ| ≤ 2 and 0 < ε ≤ 1, then P(min_γ|F\*| ≤ ε) ≤ C√ε.

*Proof.* Let K = max_{|z|≤1}|F_a′|; EK² ≤ C. So P(K > ε^{−1/4}) ≤ C√ε. Suppose K ≤ ε^{−1/4} and |F\*(a+z)| ≤ ε for some a+z ∈ γ. Then |F_a(z)| ≤ e^{1/2}ε ≤ 2ε, and |F_a| ≤ 3ε at the next point of a net on γ−a with at most 2ε^{−5/4}+2 points and arc-length distance ≤ ε^{5/4}. For each point P(|F_a(z)| ≤ 3ε) ≤ 9ε², since E|F_a(z)|² ≥ 1. The union has probability at most Cε^{3/4}. ∎

**Lemma 3.2 (coupling).** Let ℂ = H′∪H″ be a partition into Borel sets. There are GEFs F, F′, F″ on one probability space such that F′ and F″ are independent and

E|F−F′|²(z)e^{−|z|²} ≤ 2exp(−dist(z,H″)²), E|F−F″|²(z)e^{−|z|²} ≤ 2exp(−dist(z,H′)²).

*Proof.* A *noise* is an isonormal Gaussian process W on L²(ℂ,dA): W(φ) is linear in φ and E W(φ)\overline{W(ψ)} = ∫φψ̄dA. The functions e_k(w) = w̄^k e^{−|w|²/2}/√(πk!) are orthonormal. For a Borel set H let

F_{W,H}(z) = Σ_k W(1_H e_k) z^k/√k!.

The coefficients have variance ≤ 1, so this is an entire function, and F_{W,H}(z) = W(1_Hκ_z) with κ_z(w) = π^{−1/2}exp(zw̄−|w|²/2). F_W := F_{W,ℂ} is a GEF. Moreover

E|F_{W,H}(z)|²e^{−|z|²} = (1/π)∫_H e^{−|z−w|²}dA(w) ≤ exp(−dist(z,H)²).

Let W, W̃ be independent noises, and W′(φ) = W(1_{H′}φ)+W̃(1_{H″}φ), W″(φ) = W̃(1_{H′}φ)+W(1_{H″}φ). These are two independent noises. Let F = F_W, F′ = F_{W′}, F″ = F_{W″}. Then F−F′ = F_{W,H″}−F_{W̃,H″} and F−F″ = F_{W,H′}−F_{W̃,H′}. ∎

*Chains and admissible cuts.* A *chain* relative to a Borel set H is a finite sequence of arcs β_1,…,β_n with disjoint interiors and lengths ≤ 1, whose midpoints a_1,…,a_n are spread and satisfy dist(a_j,H) ≥ j/5−1. Let an arc γ be divided into two arcs γ′, γ″ (if γ is a circle, both have two common endpoints). The cut is *admissible* for the partition ℂ = H′∪H″ if γ′ is a union of at most two chains relative to H″ and γ″ is a union of at most two chains relative to H′.

**Lemma 3.3 (one cut).** For an admissible cut and the functions of Lemma 3.2 let Δ = Φ_F(γ)−Φ_{F′}(γ′)−Φ_{F″}(γ″). Then EΔ = 0 and

log E e^{sΔ} ≤ ψ(s) := C_3 s²(1+|s|)⁸ for all s ∈ ℝ.

*The constant does not depend on the lengths of γ′ and γ″.*

*Proof.* EΔ = 0 by (1.6). |Δ| is at most the sum over at most four chains of Σ_j|Δ_j|, where Δ_j = Φ_F(β_j)−Φ_{F′}(β_j) (or with F″). By Hölder's inequality it is enough to show for one chain and all s ≥ 0 that

(3.1) E exp(sΣ_j|Δ_j|) ≤ exp(C(1+s)⁸).

Let d_j = max(j/5−1,0) and ε_j = exp(−d_j²/16) ≤ 1. Put G = F−F′ and |G|\* = |G|e^{−|z|²/2}. The function |G(a_j+z)exp(−ā_jz−|a_j|²/2)|² = e^{|z|²}|G|\*(a_j+z)² is subharmonic. So by Lemma 3.2

E max_{D̄(a_j,1)}|G|\*² ≤ C∫_{D(a_j,2)}E|G|\*²dA ≤ C exp(−max(d_j−2,0)²) ≤ C exp(−d_j²/2),

and P(max_{D̄(a_j,1)}|G|\* > ε_j²) ≤ Cε_j^{−4}exp(−d_j²/2) = C exp(−d_j²/4). By Lemma 3.1, P(min_{β_j}|F′\*| ≤ 2ε_j) ≤ C exp(−d_j²/32). Let B_j be the union of these two events. So P(B_j) ≤ C exp(−d_j²/32).

Outside B_j we have |G/F′| ≤ ε_j/2 ≤ 1/2 on β_j. So F/F′ = 1+G/F′ has an argument between −ε_j and ε_j on β_j, and |Δ_j| ≤ ε_j by (1.5). On B_j, (2.1) gives |Δ_j| ≤ Z_j := C_0(2+Y_{a_j}(F)+Y_{a_j}(F′)). Hence Σ|Δ_j| ≤ Σε_j + Σ1_{B_j}Z_j ≤ C + Σ1_{B_j}Z_j.

Let i be the largest index for which B_i occurs. Then exp(sΣ_j1_{B_j}Z_j) ≤ exp(sΣ_{j≤i}Z_j). So in any case

exp(sΣ_j1_{B_j}Z_j) ≤ 1+Σ_i 1_{B_i} exp(sΣ_{j≤i}Z_j).

By the Cauchy–Schwarz inequality and Lemma 2.2 (for F and for F′),

E exp(sΣ_j1_{B_j}Z_j) ≤ 1+Σ_i P(B_i)^{1/2}(E exp(2sΣ_{j≤i}Z_j))^{1/2} ≤ 1+CΣ_{i≥1}exp(−ci²+C(1+s)⁴i) ≤ exp(C(1+s)⁸).

This is (3.1). So E e^{s|Δ|} ≤ exp(C(1+s)⁸). For |s| ≤ 1 we use EΔ = 0: E e^{sΔ} ≤ 1+(s²/2)E Δ²e^{|Δ|} ≤ 1+Cs². For |s| ≥ 1 we use (1+|s|)⁸ ≤ s²(1+|s|)⁸. ∎

**Lemma 3.4 (tree).** Let L ≥ 1 and N ∈ ℕ, and let γ be (S) a segment of length NL, or (C) a circle of radius ≥ 1 and length NL with N even. Let γ_1,…,γ_N be its consecutive arcs of length L. There are a GEF F and *independent* GEFs F_1,…,F_N on one probability space such that 𝒟 = Φ_F(γ)−Σ_iΦ_{F_i}(γ_i) satisfies

log E e^{s𝒟} ≤ NΨ(s), Ψ(s) := C_4 s²(1+|s|)⁸, for all s ∈ ℝ.

*Proof.* *The tree.* The nodes are sets of consecutive arcs γ_i. The root is the set of all of them. In case (C) the root has two children, the half-circles with N/2 arcs each. Every other node with m ≥ 2 arcs has two children, consisting of its first ⌈m/2⌉ and its last ⌊m/2⌋ arcs. The leaves are the single arcs. Let γ_ν be the union of the arcs of a node ν with the children ν′, ν″.

*The cuts are admissible.* Divide each part into equal arcs of a length λ ∈ [1/2,1] and number them from the cut. In case (S) let H′, H″ be the half-planes bounded by the line orthogonal to γ through the cut. Then |a_j−a_k| = λ|j−k| and dist(a_j,H″) = (j−1/2)λ. In case (C) at the root, H′ and H″ are the half-planes bounded by the diameter through the two cuts. Divide each half-circle into two quarter-circles and number their arcs from the nearest cut. For a node different from the root, γ_ν is an arc of a circle with an angle α ≤ π, and its two parts have angles ≤ 2α/3 ≤ 2π/3. Let H′, H″ be the half-planes bounded by the line through the centre and the cut. A point at the arc-length distance t from the cut, with t/r ≤ 2π/3, has the distance r sin(t/r) ≥ 0.4t from this line. For t = (j−1/2)λ this is at least j/5−1. Two midpoints with arc-length distance t = λ|j−k| ≤ 2πr/3 have the distance 2r sin(t/2r) ≥ 2t/π ≥ |j−k|/π. So all the sequences are chains.

*The coupling.* The root gets a noise W. Every inner node ν gets a further noise W̃_ν; all these are independent. If ν has the noise W_ν, its children get W_{ν′} and W_{ν″}, defined from W_ν and W̃_ν as in the proof of Lemma 3.2, with the partition of ν. Let F_ν = F_{W_ν} and let Δ_ν = Φ_{F_ν}(γ_ν)−Φ_{F_{ν′}}(γ_{ν′})−Φ_{F_{ν″}}(γ_{ν″}). Then 𝒟 = Σ_νΔ_ν over the inner nodes, and Lemma 3.3 holds for every Δ_ν.

*Independence.* The noises W_{ν′} and W_{ν″} are independent, and independent of the noises W̃_μ of the nodes μ below ν. All noises below ν′ are functions of W_{ν′} and of the W̃_μ with μ below or equal to ν′; the same holds for ν″. By induction the pairs (W_ν,W̃_ν), ν ∈ 𝒜, are independent for every set 𝒜 of pairwise incomparable nodes. In particular the F_i of the leaves are independent. If the nodes in 𝒜 are inner nodes, then the Δ_ν, ν ∈ 𝒜, are independent.

*Summation.* Let h(ν) = ⌈log₂ m(ν)⌉, where m(ν) is the number of arcs of ν. The children of ν have smaller h. So the nodes with h(ν) = h ≥ 1 are incomparable, and each has more than 2^{h−1} arcs. So their number is at most N2^{1−h}. Let q_h = π²h²/6, so Σ1/q_h = 1. By Hölder's inequality and independence

log E e^{s𝒟} ≤ Σ_h (1/q_h) Σ_{h(ν)=h} log E exp(q_h s Δ_ν) ≤ Σ_h (N2^{1−h}/q_h) ψ(q_h s) ≤ CN s²(1+|s|)⁸ Σ_h 2^{−h}q_h⁹. ∎

## 4. Proof of Theorem 1

### 4.1 The limit

Let p > 1, 1/p+1/q = 1, L ≥ 1 and θ ∈ ℝ. Then

(4.1) limsup_{T→∞} ℓ_T(θ)/T ≤ ℓ_L(pθ)/(pL) + Ψ(2qθ)/(2qL),

(4.2) liminf_{T→∞} ℓ_T(θ)/T ≥ p ℓ_L(θ/p)/L − pΨ(2qθ/p)/(2qL).

*Proof.* Write T = NL+R with 0 ≤ R < L. By Lemma 3.4(S) and by (1.3) we can realize Φ_T as

(4.3) Φ_T = S_N+𝒟+Φ_F([NL,T]), S_N = X_1+…+X_N with i.i.d. copies X_i of Φ_L.

Hölder's inequality with the exponents p, 2q, 2q gives ℓ_T(θ) ≤ (N/p)ℓ_L(pθ)+(N/2q)Ψ(2qθ)+(1/2q)ℓ_R(2qθ). The last term is bounded for fixed L, q, θ by Corollary 2.3, and N/T → 1/L. This is (4.1). In the same way (θ/p)S_N = (θ/p)(Φ_T−𝒟−Φ_F([NL,T])) gives Nℓ_L(θ/p) ≤ (1/p)ℓ_T(θ)+(N/2q)Ψ(2qθ/p)+(1/2q)ℓ_R(−2qθ/p), and (4.2) follows. ∎

Let p̄(θ) and p̲(θ) be the limsup and the liminf of ℓ_T(θ)/T. They are finite by Corollary 2.3, and p̄ is convex as a limsup of convex functions; so p̄ is continuous. Let L → ∞ in (4.1) along a sequence with ℓ_L(pθ)/L → p̲(pθ). This gives p̄(θ) ≤ p̲(pθ)/p for all θ and all p > 1, so p̲(θ) ≥ p·p̄(θ/p). For p ↓ 1 we get p̲ ≥ p̄. So p_1 = lim ℓ_T/T exists and is finite, and it is convex. It is even, because Φ_T and −Φ_T have the same law by (1.3) (reflection in ℝ). Moreover

(4.4) 0 ≤ p_1(θ) ≤ C(1+|θ|)⁴ for all θ, and p_1(θ) ≤ Cθ² for |θ| ≤ 1.

The second bound is (4.1) with L = 1, p = q = 2, since ℓ_1(2θ) ≤ Cθ² for |θ| ≤ 1 by (1.6) and Corollary 2.3.

### 4.2 The function I

I = p_1\* is convex, even and lower semicontinuous. I ≥ 0 and I(0) = 0, because p_1 ≥ 0 = p_1(0). As p_1 is finite, I(x) ≥ θ|x|−p_1(θ) for every θ, so the sublevel sets are bounded, hence compact: I is good. By (4.4), I(x) ≥ sup_{|θ|≤1}(θx−Cθ²) > 0 for x ≠ 0. I is finite on ℝ by Section 7.1. A finite convex function is continuous. If 0 ≤ x < y, then I(x) ≤ (x/y)I(y) < I(y) by convexity. So I is strictly increasing on [0,∞).

### 4.3 The large deviation principle

*Upper bound.* For x ≥ 0 Chernoff's inequality gives limsup T^{−1}log P(Φ_T ≥ xT) ≤ −sup_{θ≥0}(θx−p_1(θ)) = −I(x), since θx−p_1(θ) ≤ 0 for θ < 0; similarly for x ≤ 0 and P(Φ_T ≤ xT). For a closed set A ∌ 0 let x_+ and x_− be the points of A that are nearest to 0 on both sides (as far as they exist). As I is monotone on both half-lines, inf_A I = min I(x_±), and the upper bound follows. For 0 ∈ A it is trivial.

*Lower bound.* Let x ∈ ℝ and δ > 0. It is enough to show that liminf T^{−1}log P(|Φ_T/T−x| < 3δ) ≥ −I(x). Let I(x) < ∞. Use (4.3). For large T

(4.5) P(|Φ_T/T−x| < 3δ) ≥ P(|S_N/(NL)−x| < δ) − P(|Φ_T−S_N| > δT).

*Second term.* For every s > 0, by Lemma 3.4 and the Cauchy–Schwarz inequality, limsup T^{−1}log P(|Φ_T−S_N| > δT) ≤ −sδ+Ψ(2s)/(2L). Choose s with sδ ≥ I(x)+2. Then for L ≥ L_0(x,δ) this is at most −I(x)−1.

*First term.* By Cramér's theorem for the i.i.d. variables X_i the liminf of T^{−1}log P(|S_N/(NL)−x| < δ) is at least −inf_{|y−x|<δ}I_L(y), where I_L(y) = sup_λ(λy−Λ_L(λ)) and Λ_L = ℓ_L/L. (The rate function of S_N/N is ℓ_L\*, and ℓ_L\*(Ly) = L·I_L(y); N/T → 1/L.) We claim

(4.6) limsup_{L→∞} inf_{|y−x|≤δ/2} I_L(y) ≤ I(x).

By the minimax theorem (the function λy−Λ_L(λ) is affine in y on a compact interval and concave and continuous in λ) the infimum is sup_λ g_L(λ), g_L(λ) = λx−(δ/2)|λ|−Λ_L(λ). The functions Λ_L are convex and converge pointwise to p_1, hence uniformly on compact sets. Let A > 0 with δA/2 > I(x)+1. On [−A,A], g_L ≤ I(x)+o(1). At λ = ±A, g_L(λ) ≤ I(x)−δA/2+o(1) < 0 = g_L(0) for large L. As g_L is concave, g_L < 0 outside [−A,A]. So sup g_L ≤ I(x)+o(1), which is (4.6).

Given η ∈ (0,1/4), choose L ≥ L_0 with inf_{|y−x|<δ}I_L(y) ≤ I(x)+η. Then the first term in (4.5) is at least exp(−T(I(x)+2η)) for large T, and the second one is at most exp(−T(I(x)+1/2)). So the liminf is at least −I(x)−2η. ∎

## 5. Proof of Theorem 2

Fix L ≥ 1. For large r let N = 2⌊πr/L⌋ and L_r = 2πr/N. So N is even, L_r ≥ L, L_r → L and N/(2πr) → 1/L as r → ∞. Let Γ_r be the arc z_r(t) = ir(e^{−it/r}−1), 0 ≤ t ≤ L_r, with the normal ν_r(t) = ie^{−it/r}. It is an arc of length L_r of a circle of radius r, with the outer normal, and z_r(t) → t, ν_r(t) → i uniformly for t ≤ 2L.

For one GEF F let X = Φ_F([0,L]) and ε_r = Φ_F(Γ_r)−X. Almost surely F has no zeros on [0,L]; then ∇U is continuous near [0,L], and ε_r → 0. By (2.1) and Lemma 2.2, E exp(s|ε_r|) ≤ C(s,L) for all large r and every s. So the variables exp(s|ε_r|) are uniformly integrable, and

(5.1) E exp(s|ε_r|) → 1 as r → ∞, for every s ≥ 0.

Every arc γ_i of length L_r of the circle |z| = r is the image of Γ_r under an isometry that respects the normals. So by Lemma 3.4(C) and (1.3) we can realize n(r)−r² = Φ_F({|z| = r}) as

(5.2) n(r)−r² = Σ_{i≤N}(X_i+ε_{r,i})+𝒟,

where the pairs (X_i,ε_{r,i}) are i.i.d. copies of (X,ε_r), X has the law of Φ_L, and log E e^{s𝒟} ≤ NΨ(s).

*The limit.* Let ℓ°_r(θ) = log E exp(θ(n(r)−r²)). Hölder's inequality with the exponents p, 2q, 2q gives ℓ°_r(θ) ≤ (N/p)ℓ_L(pθ)+(N/2q)log E e^{2qθε_r}+(N/2q)Ψ(2qθ). By (5.1), limsup ℓ°_r(θ)/(2πr) is at most the right side of (4.1). Similarly the liminf is at least the right side of (4.2). For L → ∞ and then p ↓ 1 we get

(5.3) lim_{r→∞} (2πr)^{−1}log E exp(θ(n(r)−r²)) = p_1(θ) for every θ ∈ ℝ.

*The LDP.* We show that (n(r)−r²)/(2πr) satisfies the large deviation principle with speed 2πr and rate function I. The upper bound follows from (5.3) as in Section 4.3. For the lower bound we use (5.2) in place of (4.3). The only change is the second term: P(|Σε_{r,i}+𝒟| > δ·2πr) ≤ e^{−2πrsδ}·E exp(s|Σε_{r,i}+𝒟|), and by (5.1) and Lemma 3.4 the limsup of (2πr)^{−1}log of this is at most −sδ+Ψ(2s)/(2L), as before.

Since (n(r)−r²)/r = 2π·(n(r)−r²)/(2πr), a change of variables gives speed r and the rate function J(x) = 2πI(x/2π). J is finite, continuous, even and strictly increasing on [0,∞). So for A = (δ,∞) and A = [δ,∞) the infimum of J over A is J(δ), and the same holds for (−∞,−δ), (−∞,−δ] and for {|x| > δ}, {|x| ≥ δ}. The upper bound for closed sets and the lower bound for open sets give all the limits in Theorem 2. ∎

## 6. Proof of Theorem 3(a)

Let V_L = Var Φ_L. All exponential moments of Φ_L are finite and EΦ_L = 0. So ℓ_L(θ) = V_Lθ²/2+O_L(|θ|³) as θ → 0. Divide (4.1) and (4.2) by θ² and let θ → 0:

limsup_{θ→0} p_1(θ)/θ² ≤ pV_L/(2L)+2C_4q/L, liminf_{θ→0} p_1(θ)/θ² ≥ V_L/(2pL)−2C_4q/(pL).

This holds for all L ≥ 1 and p > 1. For L → ∞ and then p ↓ 1 we see that σ² := lim V_L/L exists and that

(6.1) p_1(θ) = σ²θ²/2+o(θ²) as θ → 0.

*The value of σ².* In (5.2), Var 𝒟 ≤ 2C_4N (compare the coefficients of s² in E e^{s𝒟} ≤ e^{NΨ(s)}, using E𝒟 = 0), VarΣε_{r,i} = N Var ε_r = o(r), and VarΣX_i = NV_L. By the triangle inequality in L² and by N/r → 2π/L,

limsup_{r→∞} |(Var n(r)/r)^{1/2}−(2πV_L/L)^{1/2}| ≤ (4πC_4/L)^{1/2}.

As Var n(r)/r → c_1 (known), L → ∞ gives σ² = c_1/(2π).

*Conclusion.* For small x: with θ = x/σ², I(x) ≥ x²/(2σ²)+o(x²). Conversely let η ∈ (0,1). There is θ_0 > 0 with p_1(θ) ≥ (1−η)σ²θ²/2 for |θ| ≤ θ_0. By convexity and p_1(0) = 0, p_1(θ) ≥ |θ|p_1(θ_0)/θ_0 ≥ (1−η)σ²θ_0|θ|/2 for |θ| ≥ θ_0. So if |x| < (1−η)σ²θ_0/2, then I(x) ≤ max_θ(θx−(1−η)σ²θ²/2) = x²/(2(1−η)σ²). Hence I(x)/x² → 1/(2σ²), and

J(δ)/δ² = 2πI(δ/2π)/δ² → 1/(4πσ²) = 1/(2c_1). ∎

*Check of the constant, not used in the proof.* The covariance of log|ξ| and log|η| is Li₂(|Eξη̄|²)/4 for standard ξ, η. So Cov(U(z),U(w)) = Li₂(e^{−|z−w|²})/4, and by differentiation the covariance of ∂_yU(x) and ∂_yU(x+t) is −(1/2)log(1−e^{−t²}). So V_L/L → (1/4π²)∫_ℝ−(1/2)log(1−e^{−t²})dt = (1/8π²)·√π·Σk^{−3/2} = ζ(3/2)/(8π^{3/2}) = c_1/(2π).

## 7. Proof of Theorem 3(b), and finiteness of I

On the real line let G(x) = F(x)e^{−x²/2}. This is a stationary Gaussian process with E G(x)\overline{G(y)} = e^{−(x−y)²/2} = ∫e^{−iλ(x−y)}f(λ)dλ, f(λ) = (2π)^{−1/2}e^{−λ²/2}. By (1.4), 2πΦ_T = −∫_0^T Im(G′/G)dx, because e^{−x²/2} > 0.

### 7.1 Upper bound for I

**Lemma 7.1.** Let ψ ≥ 0 be a bounded measurable function on ℝ with compact support, and

m = (1/2π)·∫λf e^{−ψ}dλ / ∫f e^{−ψ}dλ, 𝓗 = (1/2π)∫(ψ−1+e^{−ψ})dλ.

Then p_1(θ) ≥ θm−𝓗 for all θ ∈ ℝ. So I(m) ≤ 𝓗.

*Proof.* Let B be an isonormal Gaussian process on L²(ℝ), φ_x(s) = (2/π)^{1/4}e^{−(x−s)²}, and G(x) = B(φ_x). This is a realization of G, since ⟨φ_x,φ_y⟩ = e^{−(x−y)²/2}; and |φ̂_0|² = f for the unitary Fourier transform. Let κ = 1−e^{−ψ}, so 0 ≤ κ ≤ 1−η with some η > 0, and let K be the Fourier multiplier with the symbol κ. For a set J = [−a,T+a] the operator 1_JK1_J on L²(J) is nonnegative with the continuous kernel k(x−y), k(0) = (1/2π)∫κ. So it is of trace class (Mercer). Let (e_j) be an orthonormal basis of L²(J) of eigenfunctions, with the eigenvalues κ_j ∈ [0,1−η]. The variables b_j = B(e_j) are i.i.d. standard. Let Q be the measure with

dQ/dP = Π_j (1−κ_j)^{−1}exp(−|b_j|²((1−κ_j)^{−1}−1)).

Under Q the b_j are independent with variances 1−κ_j, and B on L²(ℝ∖J) is unchanged and independent of them. So E_Q B(φ)\overline{B(χ)} = ⟨φ,χ⟩−⟨1_Jφ,K1_Jχ⟩, and the relative entropy is

D(Q|P) = Σ_j h(κ_j), h(t) = −log(1−t)−t.

h is convex and increasing with h(0) = 0. The function |ê_j|² is a probability density and κ_j = ∫κ|ê_j|². By Jensen's inequality h(κ_j) ≤ ∫h(κ)|ê_j|² = ⟨e_j,h(K)e_j⟩. The sum over j is the trace of 1_Jh(K)1_J, so

(7.1) D(Q|P) ≤ (|J|/2π)∫h(κ)dλ = |J|𝓗.

Under Q the pair (G(x),G′(x)) is Gaussian and E_Q|G(x)|² ≥ η. So G′(x) = α(x)G(x)+H with H independent of G(x), and E_Q[G′/G] = α(x), E_Q|G′/G| ≤ C(ψ). Here α(x) = E_Q[G′Ḡ]/E_Q|G|². If 1_JK1_J is replaced by K, we get α_∞ = −i∫λfe^{−ψ}/∫fe^{−ψ}, so −Im α_∞ = 2πm. For x ∈ [0,T] the replacement changes the covariances by at most ‖1_{ℝ∖J}φ_x′‖‖φ_x‖+‖φ_x′‖‖1_{ℝ∖J}φ_x‖ and a similar term, which is ≤ ε(a) with ε(a) → 0 as a → ∞, uniformly in x and T. So |E_QΦ_T−Tm| ≤ Tε_ψ(a), ε_ψ(a) → 0.

For a random variable X with E_Q|X| < ∞ we have log E e^X ≥ E_QX−D(Q|P). So ℓ_T(θ) ≥ θTm−|θ|Tε_ψ(a)−(T+2a)𝓗. Divide by T, let T → ∞ and then a → ∞. ∎

*The choice of ψ.* For ω ≥ 2 let b = 4log ω, ω_1 = (ω²+2b)^{1/2}, and ψ(λ) = (ω²−λ²)/2+b on [−ω_1,ω], ψ = 0 elsewhere; ψ ≥ 0. Then fe^{−ψ} = f(ω)ω^{−4} on [−ω_1,ω] and fe^{−ψ} = f elsewhere. We use ∫_ω^∞f = f(ω)(ω^{−1}+O(ω^{−3})), ∫_ω^∞λf = f(ω), and f(ω_1) = f(ω)ω^{−4}. So

∫fe^{−ψ} = f(ω)(ω^{−1}+O(ω^{−3})), ∫λfe^{−ψ} = f(ω)(1−ω^{−4}b−ω^{−4}),

and 2πm = ω+O(1/ω). Moreover

2π𝓗 ≤ ∫ψ ≤ ∫_{−ω}^{ω}(ω²−λ²)/2 dλ+b(ω+ω_1) = (2/3)ω³+O(ω log ω).

m is a continuous function of ω and tends to ∞. So for every large x there is ω = 2πx+O(1/x) with m = x, and

(7.2) I(x) ≤ ω³/(3π)+O(ω log ω) = (8π²/3)x³+O(x log x), x → ∞.

In particular I(x) < ∞ for all large x. As I is convex and even, I is finite on ℝ. (This was used in Sections 4.2 and 5. Section 7.1 uses only the existence of p_1.)

### 7.2 Lower bound for I

We show that for θ ≥ 8π²

(7.3) p_1(θ) ≤ θ^{3/2}/(3√2 π)+Cθ^{1/2}log θ.

*Step 1: a deterministic inequality.* Let h > 0, and let V_x(y) be the flux through the vertical segment [x,x+iy] with the normal 1. Green's formula in the rectangle [0,T]×[0,y] says

Φ_F([0,T]+iy)−Φ_T+V_T(y)−V_0(y) = (number of zeros in the rectangle)−Ty/π ≥ −Ty/π.

We integrate over y ∈ [0,h]. The integral of Φ_F([0,T]+iy) is (1/2π)∫_0^T(U(x+ih)−U(x))dx. So

(7.4) Φ_T ≤ Th/(2π)+(1/2πh)∫_0^T(U(x+ih)−U(x))dx+𝓔, 𝓔 = (1/h)∫_0^h(|V_T(y)|+|V_0(y)|)dy.

By (2.1), Lemma 2.2 and (1.3), E e^{s𝓔} ≤ C(s,h) for all s, uniformly in T.

*Step 2: Hölder's inequality.* Let β = θ/(2πh) ≥ 2, p_b = 1+β^{−2}, p_a = 2(1+β²). As 1/p_b+2/p_a = 1, we get

(7.5) p_1(θ) ≤ θh/(2π)+limsup_T T^{−1}(1/p_a)log E exp(p_aβ∫_0^TU(x+ih)dx)+limsup_T T^{−1}(1/p_b)log E exp(−p_bβ∫_0^TU(x)dx);

the third factor, with 𝓔, does not contribute. The limsup may be taken along any sequence T → ∞, because the limit p_1(θ) exists.

*Step 3: the positive exponent.* By (1.3) we can put h = 0. With b = p_aβ and ε = (8π)^{−1/2}, bU = (b/2)log|G|² ≤ ε|G|²+(b/2)log(b/(2eε)). The covariance operator of G on L²([0,T]) has the norm ≤ √(2π) and the trace T, so E exp(ε∫_0^T|G|²) ≤ e^{2εT} as in (2.2). So the second term in (7.5) is at most (β/2)log(Cp_aβ)+C ≤ Cβ log β.

*Step 4: the negative exponent.* Let β′ = p_bβ = β+1/β. Choose q ≥ 1 with 2q−2/q = β′, so q = β′/2+O(1/β). Let T = n/q with n ∈ ℕ. Since ∫_0^TU = ∫_0^{1/q}Σ_{i<n}U(x+i/q)dx is a mean over x ∈ [0,1/q] of (1/q)Σ_{i<n}U(x+i/q), the convexity of the exponential function and stationarity give

E exp(−β′∫_0^TU) ≤ E Π_{i<n}|G(i/q)|^{−β′/q}, β′/q = 2−2q^{−2}.

The covariance matrix A = (exp(−(i−j)²/2q²))_{i,j<n} has the norm ≤ Σ_{k∈ℤ}e^{−k²/2q²} ≤ 4q. As the density of (G(i/q))_i is at most π^{−n}(det A)^{−1}e^{−|w|²/‖A‖}, and π^{−1}∫|w|^{−2+2/q²}e^{−|w|²/S}dA(w) = S^{1/q²}Γ(1/q²) ≤ S^{1/q²}q²,

(7.6) E Π_{i<n}|G(i/q)|^{−β′/q} ≤ (det A)^{−1}((4q)^{1/q²}q²)^n ≤ (det A)^{−1}(Cq²)^n.

With x_i = e^{i/q²} we have A_{ij} = e^{−i²/2q²}e^{−j²/2q²}x_i^j. So by Vandermonde's formula

det A = Π_{i<n}e^{−i²/q²}·Π_{i<j<n}(e^{j/q²}−e^{i/q²}) = Π_{k=1}^{n−1}(1−e^{−k/q²})^{n−k},

because Σ_{i<j<n}j = Σ_{j<n}j². The function t ↦ log(1−e^{−t}) is increasing and negative, and ∫_0^∞log(1−e^{−t})dt = −π²/6. So

(7.7) −log det A ≤ −nΣ_{k≥1}log(1−e^{−k/q²}) ≤ nq²π²/6.

With n = qT the third term in (7.5) is at most π²q³/6+Cq log(q+1) = π²β³/48+O(β log β), because q³ = β³/8+O(β).

*Step 5: the choice of h.* Together p_1(θ) ≤ θh/(2π)+π²β³/48+Cβ log β. Put h = (θ/8)^{1/2}. Then β = 4h/π (so β ≥ 2 if θ ≥ 8π²; indeed β ≥ 4), and

θh/(2π) = 4h³/π, π²β³/48 = 4h³/(3π), sum = 16h³/(3π) = θ^{3/2}/(3√2π).

This proves (7.3).

*Conclusion.* For x ≥ 1 take θ = 8π²x². Then θx = 8π²x³ and θ^{3/2}/(3√2π) = (16π²/3)x³. So

(7.8) I(x) ≥ θx−p_1(θ) ≥ (8π²/3)x³−O(x log x), x → ∞.

By (7.2) and (7.8), J(δ) = 2πI(δ/2π) = 2π·(8π²/3)(δ/2π)³+O(δ log δ) = (2/3)δ³+O(δ log δ). ∎

## 8. Imported facts

- Cramér's theorem for i.i.d. real variables, lower bound for open sets (Dembo–Zeitouni, Theorem 2.2.3; no moment condition is needed there).
- Jensen's formula, Harnack's inequality, Mercer's theorem, the minimax theorem for a function that is affine in one variable on a compact interval and concave and continuous in the other one.
- Var n(r) = (c_1+o(1))r, used only for the value of σ² in Section 6; the direct computation at the end of Section 6 gives the same value.
- The Gärtner–Ellis theorem is not used.

## 9. Numerical checks (`code_blind_A/`; at most two threads)

They support the proofs and are not part of them.
- `check_constants.py`: the determinant formula and (7.7) in high precision; σ² = 0.0586436213 = c_1/(2π); the two bounds of Section 7 with all error terms. For m ≈ 10 the upper bound 𝓗 of Lemma 7.1, with ψ as in Section 7.1 and b the best of 2, 3 and 4 times log ω, is 1.012 times (8π²/3)m³. For x = 8 and x = 32 the lower bound (7.8) is 0.974 and 0.998 times (8π²/3)x³. The differences divided by x log x stay bounded.
- `simulate.py`: (A) the variance of Φ_T for T = 2, 4, 8 agrees with the exact integral. The estimates (ℓ_8−ℓ_4)/4 of p_1(θ) for θ = 0.5, 1, 2, 3 are 0.0074, 0.0293, 0.1157, 0.2548. (B) (2πr)^{−1}log E exp(±θ(n(r)−r²)) for r = 5.5, averaged over the two signs: 0.0073, 0.0293, 0.1149, 0.2471, in agreement with (5.3); Var n(r)/r = 0.3705 (c_1 = 0.3685). (C) For one cut of [−T,T], with planar noise, EΔ² = 0.140, 0.222, 0.234, 0.232 and E e^{2|Δ|} = 2.06, 2.64, 2.74, 2.72 for T = 1, 2, 4, 8, and EΔ = 0 within the statistical error: the error of a cut does not grow with the length, as Lemma 3.3 says. (D) The bound (2.4) holds with a large margin.

## 10. Literature (searched after the first version)

- **The question.** F. Nazarov and M. Sodin (Proc. ICM 2010, vol. III, 1450–1484; arXiv:1003.4237, Section 1.4.3) ask to show that for α ≤ 2 and δ > 0 the limit of r^{−φ(α)}log P{|n(r)−r²| > δr^α} exists, and to find its value; φ(1) = 1. Theorem 2 gives the existence for α = 1. The value is −J(δ); it is described by p_1 and not explicit.
- **Order of magnitude.** F. Nazarov, M. Sodin, A. Volberg (Comm. Math. Phys. 284 (2008), 833–865): P{|n(r)−r²| > r^α} lies between exp(−r^{φ(α)±ε}). They use almost independent fluxes through separated arcs and Bernstein's inequality.
- **The constant 2/3.** S. Ghosh and A. Nishry (Comm. Pure Appl. Math. 72 (2019), 3–62, formula (8.1)): for b ∈ (4/3,2), P[n(r) = ⌊r²±ar^b⌋] = exp(−(2a³/3)r^{3b−2}(1+o(1))); they say that the lower bound holds for b ∈ (1,2). So the leading term in Theorem 3(b) is the known constant of the neighbouring regime. In their survey (Constr. Approx. 48 (2018), 101–136, Remark 5.1) they write about the corresponding law for Coulomb gases that no expression seems to be known at the critical exponent 1.
- **Variance.** (1.2) in the ICM survey: Var n(rG) = (ζ(3/2)+o(1))/(8π^{3/2})·r·L(∂G). For the unit disc this is c_1r, as used in Section 6.
- **Winding and flux.** J. Buckley, N. Feldheim (Probab. Theory Related Fields 172 (2018), 583–614) and J. Buckley, M. Sodin (J. Stat. Phys. 168 (2017), 300–330) prove variance asymptotics and central limit theorems for increments of the argument. They have no large deviations.
- **Real zeros of stationary Gaussian processes.** R. Basu, A. Dembo, N. Feldheim, O. Zeitouni (IMRN 2020, no. 23, 9769–9796) prove exponential concentration. In Remark 1.5 they say that for sign changes of a process in discrete time a large deviation principle could be obtained by approximation, which they do not carry out.
- **Cramér's theorem** was compared with the text of Dembo–Zeitouni: Theorem 2.2.3 is stated for i.i.d. real variables without a moment condition.

*Verdict.* I found no earlier statement or proof of Theorem 1, Theorem 2 or Theorem 3(a). Theorem 3(b) is new as a statement on the rate function at the critical scale, with the credit for the constant as above.

## 11. Disclosures

- No search result came from a copy of this repository.
- A list of the terminal sessions on the shared machine was displayed once (01:37 PT). It showed only names of sessions of other workers; none of them was opened.
