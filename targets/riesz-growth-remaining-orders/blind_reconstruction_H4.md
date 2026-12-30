Curated by Paata Ivanisvili

# N055-H4: blind reconstruction (integers s >= 6 in all dimensions; thin clusters)

Started: 30 December 2026, 04:05 AM PT. Input: EX/blind_inputs/n055_H4_blind_statements.md (md5 21bd3aa92cb1001c97ea0dc03d548c7d) and, as given facts, EX/blind_inputs/n055_R4_blind_statements.md (md5 ce0fd4781c4eaab50242e5d0417bca0e, S2 there). Used: my reports [B1], [B2], [B3], [B4] (EX/n055_R_, n055_R2_, n055_R3_blind_reconstruction.md, n055_G2_blind_reconstruction_2.md), the papers of the repository and the four finished audit versions named in the task. None of the excluded files was opened.

| Statement | Verdict | Level |
|---|---|---|
| S1 (all integers s >= 6, all d >= s+2, exponents g < s/2+3/(s^2-7)) | **PROVED**, with the given thinness facts; the first level is used for all radii t_+ <= r <= T^{1-ε}, which is B7 of the R4 blind report (see 7.1). The case t >= T^{1-ε_0}, which the given fact excludes by hypothesis, is settled here for all d (Section 6). For s >= 8 the proof gives the larger exponent s/2+(s²-5s-2)/(2s(s+5)) (5.5) | 1 |
| S2 (no concentration of energy in thin clusters) | **PROVED** (complete proof in Sections 1–3; z explicit in s, C_0, c_0) | 1 |


## 1. S2: conventions, reduction, choice of a projection

**1.0. Conventions.** C, c > 0 depend on d, s, n, C_0, c_0, Λ_0 (and on γ below) only; they change from line to line. K(v) = v|v|^{-s-1}. For a finite measure ω on a Euclidean space, E(ω) = ∬|x-y|^{1-s}dωdω; E^{1/2} is a seminorm (|v|^{1-s} is positive definite), and ∬|x-y|^{1-s}dωdω' <= E(ω)^{1/2}E(ω')^{1/2}. m := ν(B(0,2)) (if m = 0 there is nothing to prove), m <= Λ_0. By (e3) ν has no atoms in B(0,4). For T <= T_0(d,s,…) the claim follows from (e1): ∬_{|x-y|<=r}|x-y|^{1-s}dνdν <= CΛ_0T_0^{C_0}r. So **T is large** below. 

**1.1. Reduction to n = ⌊s⌋+1.** As n > s-1, n is ⌊s⌋ or ⌊s⌋+1 (n = s-1 is excluded). If n = ⌊s⌋ and d > n, replace L by a subspace L' ⊃ L with dim L' = n+1; its complement N' lies in N, so (e4) holds for L'. If n = d = ⌊s⌋, regard ν as a measure on ℝ^d × {0} ⊂ ℝ^{d+1}: K(x-y) lies in ℝ^d, so only the ℝ^d-components of X on ℝ^d × {0} matter in (e2), and all hypotheses hold in ℝ^{d+1} with L = ℝ^{d+1}, N = {0}. So from now on
(1.1) n = ⌊s⌋+1, hence s < n <= s+1.

**1.2. Constants.** C_2 := 2C_0+4, ρ_0 := T^{-C_2}. Let γ ∈ (0,1/8] be small; it will be fixed in 3.3, depending on s, C_0, c_0 only, and such that s-1+γ/2 is not an integer. κ := s-1+γ, κ' := s-1+2γ < n. η := T^{-c_0/(4(s+2))}.
A pair (x,y) of different points of B(0,4) is *flat* if |x_N-y_N| <= η|x-y|, otherwise *non-flat* (nf).

**1.3. Lemma (projection).** *There is a linear map π(x) = x_L+Ax_N, A: N → L, |A| <= 1/20, such that*
(1.2) ∬_{nf}(|x-y|^{1-s}+|x-y|^{-κ'}+|π(x)-π(y)|^{1-s}+|π(x)-π(y)|^{-κ'})dν(x)dν(y) <= CT^{-c_0/4} (x, y ∈ B(0,4)), *if 2γC_2 <= c_0/8.*
*For flat pairs* |π(x)-π(y)-(x-y)_L| <= η|x-y| *and* |π(x)-π(y)| = (1+O(η))|x-y|; *for all pairs* |π(x)-π(y)| <= 1.05|x-y|.
*Proof.* On |x-y| >= ρ_0 we have |x-y|^{-κ'} <= CT^{2γC_2}|x-y|^{1-s}, and for non-flat pairs |x-y|^{1-s} <= η^{-2}|x_N-y_N|²|x-y|^{-s-1}. So by (e4) the part of ∬_{nf}|x-y|^{-κ'} with |x-y| >= ρ_0 is <= CT^{2γC_2}η^{-2}T^{-c_0}. The part with |x-y| < ρ_0 is, by (e1), <= CΛ_0T^{C_0}ρ_0^{s-κ'} <= CT^{C_0-C_2/2} <= CT^{-2} (s-κ' = 1-2γ >= 1/2) [here y ∈ B(0,4), and (e1) at x with |x| < 4]. 
Now let A be uniformly distributed in the ball of radius 1/20 of the Hilbert–Schmidt norm of Hom(N,L). For w ∈ N, w ≠ 0, the vector Aw = |w|A(w/|w|) has a density on L that is <= C|w|^{-n}, and |Aw| <= |w|. As κ' < n and s-1 < n, for every v ∈ L and p ∈ {s-1,κ'} the mean of |v+Aw|^{-p} over A is <= C|w|^{-n}∫_{|u|<=|w|}|v+u|^{-p}du <= C|w|^{-p}. For a non-flat pair and w = x_N-y_N this is <= Cη^{-p}|x-y|^{-p}. So the mean over A of ∬_{nf}|π(x)-π(y)|^{-p}dνdν is <= Cη^{-p}{T^{2γC_2}η^{-2}T^{-c_0}+T^{-2}}. Here p+2 <= s+2, so η^{-p-2} <= T^{c_0/4}; and we may assume c_0 <= 1. The sum is <= CT^{c_0/4+c_0/8-c_0}+CT^{c_0/4-2} <= CT^{-c_0/4}. Hence some A satisfies (1.2). The other claims are clear, since |x-y-(x-y)_L| = |x_N-y_N|. (If N = {0}, then π = id and there are no non-flat pairs.) ∎

*Notation.* x̂ := π(x). On B(0,4) let
 𝔢(dx) = (∫_{B(0,4)}|x-y|^{1-s}dν(y))dν(x), 𝔢_nf(dx) = (∫_{y: (x,y) nf}(|x-y|^{1-s}+|x̂-ŷ|^{1-s})dν(y))dν(x), 𝔪 := π_#(η𝔢+𝔢_nf).
𝔪 is a measure on L with 𝔪(L) <= Cη, because T^{-c_0/4} <= η. Balls of L are denoted by B_L.

## 2. S2: monotone energy density on L

**2.1. The extension.** Let a = s-n ∈ [-1,0). If a > -1, let 𝕏 = L×[0,∞) with points Z = (X,y) and the measure d𝗆 = y^adXdy; if a = -1 (s an integer, n = s+1), let 𝕏 = L, d𝗆 = dX. In both cases 𝗆 is homogeneous of degree s+1 under dilations about points of L. For a finite measure ω on L with compact support and E(ω) < ∞ let U(Z) = ∫|Z-(X',0)|^{1-s}dω(X'). Then div(y^a∇U) = 0 for y > 0 and -y^a∂_yU → c_1ω for y → 0 (a > -1), or -ΔU = c_1ω (a = -1), with c_1 = c_1(s,n) > 0, and
(2.1) ∫∇ψ·∇U d𝗆 = c_1∫ψ dω for ψ in the energy space, ∫|∇U|²d𝗆 = c_1E(ω).
For P ∈ L, ρ > 0 let B_ρ = {Z: |Z-P| < ρ} and
 𝒟_ω(P,ρ) = ρ^{1-s}∫_{B_ρ}|∇U|²d𝗆.

**2.2. Lemma.** *(a) For a radial Lipschitz function φ with compact support, r = |Z-P|, Y(X) = φ(|X-P|)(X-P) and F(Y) := ½∬K(X-X')·(Y(X)-Y(X'))dωdω,*
(2.2) ∫{½[(s-1)φ+rφ']|∇U|²-rφ'(∂_rU)²}d𝗆 = (s-1)c_1F(Y).
*(b) E(ω|_{B_L(P,ρ)}) <= Cρ^{s-1}𝒟_ω(P,2ρ), and ω(B_L(P,ρ)) <= Cρ^{s-1}𝒟_ω(P,2ρ)^{1/2}.*
*Proof.* (a) Let first ω = f dX with f ∈ C_c^∞. Put 𝐘 = φ(r)(Z-P), so D𝐘 = φI+rφ'ẑ⊗ẑ and y^{-a}div(y^a𝐘) = (s+1)φ+rφ' (the same formula holds for a = -1). For y > 0
 div[y^a(½|∇U|²𝐘-(𝐘·∇U)∇U)] = y^a[½((s+1)φ+rφ')|∇U|²-∇U·D𝐘∇U],
and the bracket is the integrand of (2.2). Integrate over {y > δ} and let δ → 0. The y-component of 𝐘 is φy, and y^{1+a}|∇U|² → 0; the boundary term that remains is ∫(𝐘·∇U)y^a∂_yU dX → -c_1∫Y·∇_XU f dX = (s-1)c_1∫Y·(K∗f)f dX = (s-1)c_1F(Y). For a = -1 use -ΔU = c_1f in the same way. For general ω take ω_ε = ω∗ϕ_ε with a mollifier on L. Then E(ω_ε-ω) → 0, so the left sides converge by (2.1). The right side F_ε(Y) is an integral over dωdω of a mollification of K(X-X')·(Y(X)-Y(X')) in (X,X'), which is bounded by C_Y times the mollification of |X-X'|^{1-s}, hence by C_Y|X-X'|^{1-s} (as s-1 < n). So F_ε(Y) → F(Y) by dominated convergence.
(b) By the approximation of (a) it is enough to consider smooth ω. Let ζ = ζ(|Z-P|/ρ) be a cut-off, ζ = 1 on B_ρ, supp ζ ⊂ B_{2ρ}, ω' = ζω, U' its potential. By (2.1)
 c_1E(ω') = c_1∫U'ζdω = ∫∇(ζU')·∇U d𝗆 <= (∫_{B_{2ρ}}|∇U|²d𝗆)^{1/2}‖∇(ζU')‖_{L²(𝗆)}, 
and ‖∇(ζU')‖ <= ‖∇U'‖+C‖U'/|Z-P|‖ <= C‖∇U'‖ = C(c_1E(ω'))^{1/2} by Hardy's inequality along rays (∫f²r^{s-2}dr <= (2/(s-1))²∫f'²r^sdr; d𝗆 = r^sdr dσ). This gives the first claim, and E(ω|_{B_L(P,ρ)}) >= (2ρ)^{1-s}ω(B_L(P,ρ))² the second one. ∎

**2.3. Consequence.** Let 0 < ρ < R_0 and let φ(r) = ρ^{1-s}-R_0^{1-s} for r <= ρ, φ(r) = r^{1-s}-R_0^{1-s} for ρ <= r <= R_0, φ(r) = 0 for r >= R_0. Then (s-1)φ+rφ' = (s-1)ρ^{1-s}·1_{r<ρ}-(s-1)R_0^{1-s}1_{r<R_0} and -rφ' >= 0, so (2.2) gives, with Y = Y_{P,ρ} := φ(|X-P|)(X-P),
(2.3) 𝒟_ω(P,ρ) <= 𝒟_ω(P,R_0)+2c_1F(Y_{P,ρ}).
With g(r) := (ρ+r)^{1-s} we have |Y(X)| <= Crg(r), r = |X-P|, and, since φ <= Cg and |rφ'| <= Cg,
(2.4) |Y(X)-Y(X')| <= C|X-X'|{g(|X-P|)+g(|X'-P|)}.
(If |X-X'| <= ½max(|X-P|,|X'-P|,ρ), this follows from |DY| <= Cg on the segment; otherwise let |X-P| <= |X'-P| =: r'; then |Y(X)|+|Y(X')| <= C(ρ+|X-P|)^{2-s}+C(ρ+r')^{2-s} <= C(ρ+|X-P|)g(|X-P|), and |X-X'| >= c(ρ+r').)

**2.4. The equation for the projected measure.** Let χ(x) = χ_1(x_N)χ_2(x̂), where χ_1, χ_2 are Lipschitz cut-offs with values in [0,1], = 1 on balls of radius 5/4 and = 0 outside of balls of radius 4/3. For χ(x) ≠ 0 we have |x_L| <= 1.05·4/3 and |x|² < 4, so supp χ ⊂ B(0,2); and χ = 1 on B(0,1). Let ω := π_#(χν). By (1.2), E(ω) <= C. Fix R_0 := 1/16.
*Claim.* For P ∈ L, |P| <= 9/8, 0 < ρ < R_0 and Y = Y_{P,ρ},
(2.5) F(Y) <= C(1+1/m)∫|Y|dω + C∫g(|X-P|)d𝔪(X), ∫g(|X-P|)d𝔪 <= C∫_ρ^{10}r^{1-s}𝔪(B_L(P,r))dr/r.
*Proof.* The second bound is clear, as g(t) <= C∫_{max(t,ρ)}^{10}r^{-s}dr for t <= 6. Test (e2) with X(x) = χ(x)²Y(x̂) ∈ L; X is Lipschitz with compact support in B(0,2). Since
 χ(x)²Y(x̂)-χ(y)²Y(ŷ) = χ(x)χ(y)(Y(x̂)-Y(ŷ))+(χ(x)-χ(y))(χ(x)Y(x̂)+χ(y)Y(ŷ)),
we get ½∬K(x-y)·(Y(x̂)-Y(ŷ))χ(x)χ(y)dνdν = -∫G·χ²Y(x̂)dν+Err, |Err| <= ∬|x-y|^{-s}|χ(x)-χ(y)|χ(x)|Y(x̂)|dν(x)dν(y). The first term is <= Λ_0(1+1/m)∫|Y|dω.
*Err.* If Y(x̂) ≠ 0, then |x̂| <= 9/8+1/16 < 5/4, so χ_2(x̂) = 1. If |ŷ| >= 5/4, then |x-y| >= c, and these y contribute at most CΛ_0∫|Y|dω. If |ŷ| < 5/4, then |χ(x)-χ(y)| = |χ_1(x_N)-χ_1(y_N)| <= C|x_N-y_N|, which is <= Cη|x-y| for flat pairs and <= C|x-y| for non-flat ones. As |Y| <= Cg, these y contribute at most C∫g(|x̂-P|)(η𝔢+𝔢_nf)(dx) = C∫g(|X-P|)d𝔪.
*Projection of the kernel.* We compare K(x-y)·(Y(x̂)-Y(ŷ)) with K(x̂-ŷ)·(Y(x̂)-Y(ŷ)). By 1.3 and (2.4) the difference is at most C{g(|x̂-P|)+g(|ŷ-P|)} times η|x-y|^{1-s} for flat pairs, and times |x-y|^{1-s}+|x̂-ŷ|^{1-s} for non-flat pairs (use |x̂-ŷ| <= 1.05|x-y|). So the difference of the double integrals is <= C∫g(|X-P|)d𝔪. Since ½∬K(x̂-ŷ)·(Y(x̂)-Y(ŷ))χ(x)χ(y)dνdν = F(Y), (2.5) follows. ∎

**2.5. Proposition (centre bound).** Let 𝖬 := (1+1/m)^{2(s-2)/s} >= 1. *Let |P| <= 9/8, ρ_0 <= ρ_1 <= R_0/4, and suppose that*
(2.6) r^{1-s}𝔪(B_L(P,r)) <= 𝖬/log T for ρ_1 <= r <= 10.
*Then 𝒟_ω(P,ρ) <= C𝖬 for ρ_1 <= ρ <= R_0. Consequently r^{1-s}ω(B_L(P,r)) <= C𝖬^{1/2} and r^{1-s}E(ω|_{B_L(P,r)}) <= C𝖬 for r >= ρ_1.*
*Proof.* Let 𝒟_* = sup{𝒟_ω(P,ρ'): ρ_1 <= ρ' <= R_0} < ∞. By (2.3), (2.5), (2.6), and log(10/ρ_1) <= C log T, for ρ_1 <= ρ <= R_0
 𝒟_ω(P,ρ) <= C+C(1+1/m)∫|Y_{P,ρ}|dω+C𝖬.
By 2.2(b), ω(B_L(P,r)) <= min{m, C𝒟_*^{1/2}r^{s-1}} for ρ_1 <= r <= R_0/2. As |Y| <= C(ρ+|X-P|)^{2-s} and s > 2, with r_* defined by r_*^{s-1} = m𝒟_*^{-1/2},
 ∫|Y|dω <= CΣ_{j>=0, 2^jρ<=1}(2^jρ)^{2-s}ω(B_L(P,2^jρ)) <= C{r_*𝒟_*^{1/2}+m} = C{m^{1/(s-1)}𝒟_*^{(s-2)/(2(s-1))}+m}.
So 𝒟_* <= C𝖬+C(1+1/m)^{(s-2)/(s-1)}𝒟_*^{(s-2)/(2(s-1))} (recall m <= Λ_0). Since 1-(s-2)/(2(s-1)) = s/(2(s-1)), either 𝒟_* <= 2C𝖬 or 𝒟_* <= C(1+1/m)^{2(s-2)/s} = C𝖬. The consequences follow from 2.2(b) for r <= R_0/2, and for larger r from ω(L) <= m <= C, E(ω) <= C. ∎

## 3. S2: the bad part, the cubic form, conclusion

**3.1. Lemma (bad centres carry little energy).** *There is a set S ⊂ L, a countable union of balls, such that (2.6) with ρ_1 = ρ_0 holds for every P ∈ L∖S with |P| <= 9/8, and E(ω|_S) <= Cη(log T)².*
*Proof.* Let 𝒫 be the set of P, |P| <= 9/8, for which (2.6) with ρ_1 = ρ_0 fails, and for P ∈ 𝒫 let ρ(P) be the supremum of the r ∈ [ρ_0,10] with r^{1-s}𝔪(B_L(P,r)) > 𝖬/log T. As 𝔪(L) <= Cη, ρ(P)^{s-1} <= Cη log T, so ρ(P) <= 10^{-3}R_0. Choose r(P) ∈ [ρ(P)/2,ρ(P)] with r(P)^{1-s}𝔪(B_L(P,r(P))) > 𝖬/log T. By Vitali's lemma there are P_i ∈ 𝒫 such that the balls B_L(P_i,r_i), r_i = r(P_i), are disjoint and 𝒫 ⊂ S := ∪B_L(P_i,5r_i). So
(3.1) Σr_i^{s-1} <= (log T/𝖬)𝔪(L) <= Cη log T/𝖬.
Proposition 2.5 holds for P_i with every ρ_1 > ρ(P_i), so with ρ_1 = 3r_i. Hence E(ω|_{B_L(P_i,6r_i)}) <= C𝖬r_i^{s-1}, ω(B_L(P_i,5r_i)) <= C𝖬^{1/2}r_i^{s-1}, and for X ∈ B_L(P_i,5r_i)
 ∫_{|X-X'|>r_i}|X-X'|^{1-s}dω(X') <= CΣ_{j>=0,2^jr_i<=10}(2^jr_i)^{1-s}ω(B_L(P_i,2^{j+3}r_i))+C <= C𝖬^{1/2}log T.
E(ω|_S) <= Σ_i∫_{B_L(P_i,5r_i)}∫_S|X-X'|^{1-s}dω(X')dω(X). Splitting the inner integral at |X-X'| = r_i we get E(ω|_S) <= CΣ_i{𝖬r_i^{s-1}+𝖬^{1/2}r_i^{s-1}𝖬^{1/2}log T} <= Cη(log T)² by (3.1). ∎

**3.2. The good set.** Let χ_3 be a Lipschitz cut-off, 0 <= χ_3 <= 1, χ_3 = 1 on B(0,1), χ_3(x) ≠ 0 only if |x_N| <= 9/8 and |x̂| <= 9/8; so χ_3 <= χ. Let
 𝖦 := {x: χ_3(x) > 0, x̂ ∉ S, ∫_{y: (x,y) nf}|x̂-ŷ|^{-κ'}dν(y) <= 1}, ν_g := χ_3 1_𝖦 ν, ν_b := χ_3ν-ν_g, ω_g := π_#ν_g <= ω.
(i) *For x ∈ 𝖦 and all r > 0: ω(B_L(x̂,r)) <= C𝖬^{1/2}r^{s-1}, and for r <= ρ_0 also ω(B_L(x̂,r)) <= CT^{C_0}r^s+r^{κ'}.* For r >= ρ_0 this is 2.5. Let r < ρ_0. If |ŷ-x̂| < r and (x,y) is flat, then |y-x| <= 2r, and ν(B(x,2r)) <= CT^{C_0}r^s <= Cr^{s-1}. The non-flat y with |ŷ-x̂| < r have ν-measure at most r^{κ'} <= r^{s-1}.
(ii) *E(ν_b) <= Cη𝖬^{1/2}(log T)²; and E(ν_b) <= Cη(log T)²+Cm𝖬^{1/2}log T.* The part of ν_b on {x̂ ∈ S} has energy <= CE(ω|_S), since |x̂-ŷ| <= 1.05|x-y|. Let R' be the set of the other points with χ_3 > 0, x ∉ 𝖦. By (1.2), ν(R') <= min(m,CT^{-c_0/4}) <= min(m,Cη). For x ∈ R' the potential ∫_{R'}|x-y|^{1-s}dν(y) is <= C𝖬^{1/2}log T: for |x-y| >= ρ_0 use |x-y| >= |x̂-ŷ|/1.05, ν(B(x,r)∩R') <= ω(B_L(x̂,1.05r)) and 2.5; for |x-y| < ρ_0 use (e1). So E(ν|_{R'}) <= Cν(R')𝖬^{1/2}log T. As E^{1/2} is a seminorm, (ii) follows (𝖬 >= 1).

**3.3. The case of small mass.** Let c_11 := c_0/(64(s+2)). Suppose m <= T^{-c_11}. *Then E(ν|_{B(0,1)}) <= CT^{-c_12} with c_12 = c_11/s.* Indeed ν|_{B(0,1)} <= ν_g+ν_b, and E(ν_g) <= CE(ω_g) <= Cm𝖬^{1/2}log T by (i) (for r < ρ_0 the sum of r^{1-s}ω(B_L(x̂,r)) over dyadic r is bounded by (i)). Now m𝖬^{1/2} = m(1+1/m)^{(s-2)/s} <= 2m^{2/s} for m <= 1; with (ii) the claim follows, since η(log T)² <= CT^{-c_12}.

**From now on m > T^{-c_11}.** So 𝖬 <= (2T^{c_11})^{2} <= 4T^{2c_11}. Fix γ ∈ (0,1/8] with 2γC_2 <= c_11 and s-1+γ/2 ∉ ℤ. (Then also the condition of 1.3 holds.) Then, by (ii),
(3.2) E(ν_b) <= CT^{c_11}(log T)²η <= Cη^{3/4}, since T^{c_11} = η^{-1/16}.

**3.4. The test field.** Let b := 2-γ, so s-b+1 = κ, and
 Z(X) := (K_{s-b}∗ω_g)(X) = ∫(X-X')|X-X'|^{-κ}dω_g(X'), X ∈ L.
*Potential.* For x ∈ 𝖦, by (i), ∫|x̂-X'|^{-κ}dω_g(X') <= C∫_{ρ_0}^{10}r^{-γ}𝖬^{1/2}dr/r+C∫_0^{ρ_0}(T^{C_0}r^{1-γ}+r^γ)dr/r+C <= C_γT^{γC_2}𝖬^{1/2} =: 𝖬_3. For arbitrary X ∈ L choose x ∈ 𝖦 with |X-x̂| <= 2dist(X,π(𝖦)); then |x̂-X'| <= 3|X-X'| for X' ∈ π(𝖦). So sup_L∫|X-X'|^{-κ}dω_g(X') <= C𝖬_3, and as |K_{s-b}(u)-K_{s-b}(u')| <= C|u-u'|(|u|^{-κ}+|u'|^{-κ}),
(3.3) |Z(X)-Z(X')| <= C𝖬_3|X-X'|, 𝖬_3 <= C_γT^{2c_11} = C_γη^{-1/8}.
*Size.* In the same way r^{1-s}ω_g(B_L(X,r)) <= C𝖬^{1/2} for all X ∈ L, r > 0. With r_* := (m𝖬^{-1/2})^{1/(s-1)}, and as 0 < 1-γ < s-1,
(3.4) |Z(X)| <= C∫_0^{10}r^{1-γ}min{𝖬^{1/2},mr^{1-s}}dr/r+Cm <= C_γ(r_*^{1-γ}𝖬^{1/2}+m) =: 𝖬_4. If m <= 1, then 𝖬^{1/2} is comparable with m^{-(s-2)/s}, r_* with m^{2/s}, so 𝖬_4 <= C_γ(m^{(4-2γ-s)/s}+1); hence always
(3.5) m𝖬_4 <= C_γ.

**3.5. The upper bound.** Test (e2) with X(x) = χ_3(x)²Z(x̂), a Lipschitz field with compact support in B(0,2) and values in L. As in 2.4, with |χ_3(x)-χ_3(y)| <= C|x-y|,
 |½∬K(x-y)·(Z(x̂)-Z(ŷ))χ_3(x)χ_3(y)dνdν| <= Λ_0(1+1/m)∫χ_3²|Z(x̂)|dν+C𝖬_4∬|x-y|^{1-s}dνdν <= C𝖬_4.
Replace χ_3ν by ν_g: by (3.3) the integrand is <= C𝖬_3|x-y|^{1-s}, so the change is <= C𝖬_3{E(ν_b)^{1/2}E(χ_3ν)^{1/2}+E(ν_b)} <= C𝖬_3η^{3/8} <= C, by (3.2). Replace K(x-y) by K(x̂-ŷ): by 1.3 the change is <= C𝖬_3∬(η|x-y|^{1-s}+1_nf(|x-y|^{1-s}+|x̂-ŷ|^{1-s}))dνdν <= C𝖬_3η <= C. So
(3.6) J := ½∬K(X-X')·(Z(X)-Z(X'))dω_g(X)dω_g(X') <= C_γ(𝖬_4+1).

**3.6. The lower bound.** For a finite measure ω' on L = ℝ^n put 
 H_b(ω') = ∬_0^∞(r^{-s}ω'(B_L(X,r)))²r^b(dr/r)dω'(X).
*Claim: H_b(ω_g) <= C_γJ.* This is [Ref, Theorem 4, (3.8), Proposition 5.4] on ℝ^n for the pair of exponents s_1 = s-b = s-2+γ and s_1+b = s. Let us check the hypotheses there (for the ONE value b of the parameter called κ there): 1 < s_1, because s > 3; 0 < b < 2; s_1+b = s < n by (1.1); the condition (P) of [Ref] holds, because s_1 >= s-2 >= n-3; and s_1+b/2 = s-1+γ/2 is not an integer. (In [Ref] the proofs of 3.4–5.4 use the non-integrality for the given value of the parameter only.) In the notation there (r^{-s_1}ω'(B))²r^{-b} = (r^{-s}ω'(B))²r^b. So for every bounded density ω' >= 0 with compact support and every ε > 0
 ∫∫_ε^∞(r^{-s}ω'(B_L(X,r)))²r^b(dr/r)dω' <= C_γ{∫(K_s∗ω'_ε)·(K_{s-b}∗ω'_ε)dω'_ε+ε^{-b}∫_0^∞Φ(r)min(r/ε,(r/ε)^{-a'})dr/r}, a' > b, Φ(r) = ∫(r^{-s_1}ω'(B_L(X,r)))²dω' <= C_{ω'}min(r^{2(n-s_1)},r^{-2s_1}).
As n-s_1 > b, the last term tends to 0 for ε → 0, and we get H_b(ω') <= C_γ∫(K_s∗ω')·(K_{s-b}∗ω')dω' = C_γ·½∬K(X-X')·(Z'(X)-Z'(X'))dω'dω', Z' = K_{s-b}∗ω'.
Apply this to ω' = ω_g∗ϕ_ε, ϕ_ε a mollifier on L supported in B_L(0,ε). Here Z' = Z∗ϕ_ε, which has the Lipschitz constant C𝖬_3 and converges to Z uniformly; as in 2.2(a) the right side converges to C_γJ by dominated convergence. Since (ω_g∗ϕ_ε)(B_L(X+u,r)) >= ω_g(B_L(X,r-2ε)) for |u| <= ε, Fatou's lemma gives H_b(ω_g) <= C_γJ. ∎

**3.7. End of the proof of S2.** Let 0 < r <= 1. By (3.6), 3.6, (3.5) and the Cauchy–Schwarz inequality
 ∬_{|x-y|<=r}|x-y|^{1-s}dν_gdν_g <= C∬_{|X-X'|<=2r}|X-X'|^{1-s}dω_gdω_g <= C∫dω_g(X)∫_0^{4r}t·t^{-s}ω_g(B_L(X,t))dt/t <= C H_b(ω_g)^{1/2}(m∫_0^{4r}t^{2-b}dt/t)^{1/2} <= C_γ(m𝖬_4+m)^{1/2}r^{γ/2} <= C_γr^{γ/2}.
Moreover ∬|x-y|^{1-s}(dν_bdν_g+dν_bdν_b) <= CE(ν_b)^{1/2} <= Cη^{3/8}. As ν|_{B(0,1)} <= ν_g+ν_b, in the case m > T^{-c_11}
(3.7) e(r) := ∬_{B(0,1)²,|x-y|<=r}|x-y|^{1-s}dνdν <= C(r^{γ/2}+T^{-c_12}) for 0 < r <= 1 (note η^{3/8} <= T^{-c_12}),
and for m <= T^{-c_11} this holds by 3.3. If r >= ρ_0 = T^{-C_2}, then T^{-c_12} <= r^{c_12/C_2}. If r < ρ_0, then by (e1) e(r) <= CΛ_0T^{C_0}r <= Cr^{1/2}, because T^{C_0} <= ρ_0^{-1/2}. So S2 holds with
 **z = min{γ/2, c_12/C_2, 1/2}**, which depends only on s (that is, n), C_0, c_0. ∎

*Remark.* The conditions of S2 are used as follows: s > 3 for s_1 = s-2+γ > 1 (cubic form); n <= s+1 for the extension and for (P); n > s-1 for the projection; (e1) only at the scales below T^{-C_2}; (e4) for flatness.

## 4. S1: setting, given facts, notation

**4.0. Conventions.** s >= 6 is an integer, d >= s+2, g_s := s/2+3/(s²-7). μ is normalized: μ(B(x,r)) <= r^s, 0 ∈ supp μ. m(r) := μ(B(0,r)), E(B) := ∬_{B×B}|x-y|^{1-s}dμdμ, θ(r) := r^{-s}m(r), **Θ(r) := (r^{-s-1}E(B(0,r)))^{1/2}** (energy density at the origin). Since E(B(0,r)) >= (2r)^{1-s}m(r)²,
(4.0) θ(r) <= CΘ(r).
Suppose that S1 is false: for some g < g_s there are C_* and T → ∞ with m(T) <= C_*T^g. We may take g > s/2-1/10. T is always a large element of this sequence. ε_0 ∈ (0,1/100) is a small number that will tend to 0 at the end; 0 < ε_9 <= ε_0² and 0 < ε_8 <= ε_9², 0 < ε <= ε_8² are chosen after each other (each one small, depending on s and on the previous ones, see 5.2). C, c depend on s, d, C_*, μ and these numbers, not on T; C_s depends on s only.

**4.1. The local equation** ([B1, (4.1)]; it holds for all s, d). M := m(T), a := ∫_{|y|>=T/8}|y|^{-s-1}dμ <= C/T, t := (M/a)^{1/(s+1)}. For Lipschitz X with supp X ⊂ B(0,T/16)
(4.1) ½∬_{B(0,T/8)²}K(x-y)·(X(x)-X(y))dμdμ = -∫(q+F)·X dμ, |F(x)-𝐀x| <= C(a/T)|x|²,
 𝐀 = ∫_{|y|>=T/8}|y|^{-s-1}(I-(s+1)ŷ⊗ŷ)dμ(y).
(a > 0: otherwise μ is finite with support in a ball, q+F is constant on it, and the test with X = x-p, p the centre of mass, gives energy 0, a contradiction.)
Let α_1 <= … <= α_d be the eigenvalues of 𝐀, e_i the eigenvectors. As tr_P𝐀 >= (p-s-1)a for p-dimensional subspaces P, Σ_{i<=s+1}α_i >= 0 and α_{s+2} >= a/(s+2). Put a_1 := α_{s+1} >= 0; so |α_i| <= sa_1 for i <= s+1. L' := span(e_1,…,e_{s+1}), N' := L'^⊥ ≠ {0}, b' ∈ N' with 𝐀b' = -q_{N'}, z(x) := x_{N'}-b'.

**4.2. Facts that are used about T.** t_+ := T^εt, T_1 := T^{1-ε}, h(r) := T^{2ε-1}r².
(T0) *t < T^{1-ε_0} for the radii T of our sequence.*
(T1) *First level of thinness:* |z(x)| <= h(r) for x ∈ supp μ, |x| <= r, t_+ <= r <= T_1; so |b'| = |z(0)| <= h(t_+).
(T2) *Second level:* let t' := (M/a_1)^{1/(s+1)}, w_1 := (a/a_1)t'²/T. If a_1T/a >= T^{ε_9/2}t', then supp μ∩B(0,T^{ε_9/100}t') lies in the T^{ε_9/8}w_1-neighbourhood of an s-dimensional affine plane.
(T2) is the given second-level version of S2 of the R4 statements. (T1) is the given fact S2 of the R4 statements, with P = {x_{N'} = b'}, in the form for all radii r <= T_1; see 7.1 for this point. (T0) is proved in Section 6.
Let
 f(r) := a_1r+aT^{2ε-1}r²; f(r)/r is non-decreasing, f(r)/r² non-increasing.
Let r_0 be the root of Mr^{-s} = f(r) and t_1 := max(t_+,r_0). Then
(4.2) Mr^{-s} <= f(r)(t_1/r)^{s+1} for r >= t_1; M <= f(t_1)t_1^s; t_1 <= T^{1-4ε_0/5}; t_1 <= CT^ε(MT/a)^{1/(s+2)}.
(Third and fourth: aT^{2ε-1}r_0^{s+2} <= M = at^{s+1}; so r_0^{s+2} <= min(Tt^{s+1},MT/a). And r_0 >= ct, since f(r) <= 2ar for r <= t, because a_1 <= a.) By (4.1), (T1) and (𝐀x+q)_{N'} = 𝐀z, on supp μ∩B(0,r), r <= T_1,
(4.3) |q+F(x)| <= |q_{L'}|+Cf(max(r,t_+)), |(q+F(x))_{N'}-𝐀z(x)| <= C(a/T)r², |(q+F(x))_{L'}-q_{L'}| <= C(a_1r+(a/T)r²).

**4.3. Lemma (energy in thin directions).** Let V be a subspace of ℝ^d, b_V ∈ V, ζ(x) = x_V-b_V, 0 < r <= T/2^{10}, H >= |ζ| on supp μ∩B(0,2r). Then N_V(r) := ∬_{B(0,r)²}|x_V-y_V|²|x-y|^{-s-1}dμdμ satisfies
(4.4) N_V(r) <= C{(H/r)²E(B(0,2r))+Hm(2r)∫_{2r<=|y|<T/8}|ζ(y)||y|^{-s-1}dμ(y)+∫_{B(0,2r)}(-(q+F)·ζ)_+dμ}.
*Proof.* X = φ²ζ in (4.1), φ = 1 on B(0,r), φ = 0 off B(0,3r/2), Lipschitz constant 4/r. For ζ = ζ(x), ζ' = ζ(y), φ = φ(x), φ' = φ(y), x, y ∈ B(0,2r)∩supp μ,
 (x-y)·(X(x)-X(y)) = (ζ-ζ')·(φ²ζ-φ'²ζ') >= ½(φ²+φ'²)|ζ-ζ'|²-H|φ-φ'|(φ+φ')|ζ-ζ'| >= ¼(φ²+φ'²)|ζ-ζ'|²-2H²|φ-φ'|².
For φ(x) ≠ 0, |y| >= 2r the integrand is >= -φ²|ζ||ζ'||x-y|^{-s-1} >= -CH|ζ(y)||y|^{-s-1}. ∎
For V = N', ζ = z the last integrand in (4.4) is <= C(a/T)r²H, by (4.3), since 𝐀 is positive on N'.

**4.4. No concentration at the scales above t_1.** For ρ <= T_1 let F_*(ρ) := |q_{L'}|+f(ρ) and 𝖧(ρ) := E(B(0,ρ))+ρF_*(ρ)m(ρ). 𝖧 is non-decreasing, and T^{-C_s} <= 𝖧(ρ) <= T^{C_s} for 1 <= ρ <= T_1 (|q| <= C: there is ρ ∈ [1,T/64] with m(4ρ) <= 4^{s+1}m(ρ), since m(ρ) <= ρ^s; test (4.1) with X = φe, φ a cut-off between B(0,ρ) and B(0,2ρ), and use θ <= 1. Moreover a >= c_μT^{-s-1} and m(ρ) >= c_μ := m(1) > 0).
**Lemma 4.4.** *There is z_0 = z_0(s,ε_0) ∈ (0,1) such that for T^{ε_8}t_1 <= ρ <= T^{1-ε_0/2}*
(4.5) E(B(0,ρ)) <= CT^{-z_0ε_8}𝖧(16ρ).
*Proof.* Apply S2 with n = s+1, L = L', N = N' to ν(B) := μ(ρB)/Z, Z² := ρ^{s-1}𝖧(16ρ).
(e1) ν(B(x,r)) <= ρ^sr^s/Z <= T^{C_0}r^s with C_0 = C_0(s). (e3) ∬_{B(0,4)²}|x-y|^{1-s}dνdν = ρ^{s-1}E(B(0,4ρ))/Z² <= 1, and so ν(B(0,4)) <= C.
(e2) Moving the charges with 4ρ <= |y| < T/8 to the right side of (4.1) we get (e2) with G(x) = (ρ^s/Z)[(q+F)(ρx)+∫_{4ρ<=|y|<T/8}K(ρx-y)dμ(y)]. By (4.3) and (4.2) the bracket is <= CF_*(ρ)+CMρ^{-s} <= CF_*(ρ) on supp μ. As ν(B(0,2)) = m(2ρ)/Z and ρ^sF_*(ρ)m(2ρ) <= ρ^{s-1}𝖧(16ρ) = Z², we have |G| <= C/ν(B(0,2)).
(e4) By (4.4) with r = 4ρ, H = h(8ρ), and |z(y)| <= h(|y|) for |y| <= T_1, |z(y)| <= 2|y| for |y| >= T_1:
 N_{N'}(4ρ) <= C{(H/ρ)²E(B(0,8ρ))+Hm(8ρ)[(h(ρ)/ρ)Mρ^{-s}+MT_1^{-s}+(a/T)ρ²]} <= C(h(ρ)/ρ)𝖧(16ρ),
because MT_1^{-s} <= Mρ^{-s} <= f(ρ). Here h(ρ)/ρ = T^{2ε-1}ρ <= T^{-ε_0/4}. So (e4) holds with c_0 = ε_0/8 (T large).
So S2 gives, with z_0 = z(s+1,s,C_0,ε_0/8) and for every r_1 ∈ (0,1], that the pairs with |x-y| <= r_1ρ contribute at most Cr_1^{z_0}𝖧(16ρ) to E(B(0,ρ)). The other pairs contribute at most (r_1ρ)^{1-s}m(ρ)² = r_1^{1-s}·ρ·ρ^{-s}m(ρ)·m(ρ) <= r_1^{1-s}(t_1/ρ)^{s+1}ρf(ρ)m(ρ) <= r_1^{1-s}T^{-(s+1)ε_8}𝖧(16ρ), by (4.2). Take r_1 = T^{-ε_8}. ∎

**Lemma 4.5.** Let t_2 := T^{2ε_8}t_1. For large T: *(a) |q_{L'}| <= Cf(t_2). (b) Θ(ρ) <= Cf(ρ) for t_2 <= ρ <= 64t_2.*
*Proof.* (a) Suppose |q_{L'}| >= K_0f(t_2) with a large constant K_0. Let T^{ε_8}t_1 <= ρ <= t_2/64, e := q_{L'}/|q_{L'}|, X := φe, φ a cut-off between B(0,ρ) and B(0,2ρ) with Lipschitz constant 1/ρ. By (4.3) e·(q+F) >= |q_{L'}|-Cf(2ρ) >= ½|q_{L'}| on supp X∩supp μ. The left side of (4.1) is at most Cρ^{-1}E(B(0,4ρ))+CMρ^{-s}m(2ρ). So by (4.2) and (4.5) (for 4ρ), as F_*(ρ) <= 2|q_{L'}|,
 ρF_*(ρ)m(ρ) <= C{E(B(0,4ρ))+T^{-ε_8}ρf(ρ)m(2ρ)} <= CT^{-z_0ε_8}𝖧(64ρ).
With (4.5): 𝖧(ρ) <= CT^{-z_0ε_8}𝖧(64ρ) for T^{ε_8}t_1 <= ρ <= t_2/64. We can iterate this at least cε_8log T times, and get 𝖧(T^{ε_8}t_1) <= (CT^{-z_0ε_8})^{cε_8log T}T^{C_s}, which is smaller than every power of T: a contradiction to 𝖧 >= T^{-C_s}.
(b) By (a), F_*(16ρ) <= Cf(ρ) for ρ >= t_2. So (4.5) gives E(B(0,ρ)) <= CT^{-z_0ε_8}{E(B(0,16ρ))+ρf(ρ)M} for t_2 <= ρ <= T^{1-ε_0/2}. As t_2 <= T^{1-3ε_0/4}, we can iterate this at least cε_0log T times; since ρf(ρ) grows at most by the factor 16³ in each step, we get E(B(0,ρ)) <= ρf(ρ)M for t_2 <= ρ <= 64t_2 and large T. Now M <= f(t_1)t_1^s <= f(ρ)ρ^s. ∎
In particular, on supp μ∩B(0,64t_2)
(4.6) |q+F(x)| <= Cf(t_2), and Θ(r) <= Cf(t_2) for t_2 <= r <= 64t_2, Mt_2^{-s} <= f(t_2).

**4.5. The monotone density at the origin.** Let w_* := T^{8ε}t²/T. Dyadic sums over radii are written Σ_r.
**Lemma 4.6.** *Let w_* <= R <= t_2, and Γ >= f(t_2)+Σ_{R<=r<=64t_2}Θ(r). Then rΘ(r) <= CRΓ for w_* <= r <= R.*
*Proof.* This is the argument of Section 2 for the single centre P = 0, L = L', N = N', n = s+1 (so 𝕏 = L').
*Heights.* Put H(r) := h(max(2r,t_+)), so |z| <= H(r), |b'| <= H(r) on supp μ∩B(0,2r). As h(t_+) = T^{4ε-1}t² = T^{-4ε}w_* and h(r)/r <= CT^{2ε-1}t_2 <= T^{-4ε} for r <= 128t_2, we have H(r) <= CT^{-4ε}r for w_* <= r <= 64t_2. Consequently, for w_* <= r <= 8R,
(4.7) x ∈ supp μ, |x| <= 64R, |x_{L'}| <= 2r imply |x| <= 3r.
*Energy in the directions of N'.* Let D := sup{rΘ(r): w_* <= r <= 64R}; RΘ(r) <= CRΓ for R <= r <= 64R. So for these r: E(B(0,r)) <= r^{s-1}D², m(r) <= Cr^{s-1}D. In (4.4) with V = N', w_* <= r <= 32R, the integral over |y| >= 2r is at most Σ_{2r<=ρ<=64t_2}CH(ρ)ρ^{-1}Θ(2ρ)+C(h(t_2)/t_2)Mt_2^{-s}+CMT_1^{-s} <= CT^{-4ε}(D/r+Γ), and (a/T)r² <= f(t_2) <= Γ. So
 N_{N'}(r) <= CT^{-4ε}r^{s-1}(D+RΓ)².
*Projection.* Let η := T^{-ε/(s+2)}, and call (x,y) flat if |x_{N'}-y_{N'}| <= η|x-y|. As in 1.3 (mean over A; there are at most C log T dyadic radii) there is π(x) = x_{L'}+Ax_{N'}, |A| <= 1/20, such that for all dyadic r ∈ [w_*,32R]
 ∬_{nf,B(0,r)²}(|x-y|^{1-s}+|x̂-ŷ|^{1-s})dμdμ <= C(log T)η^{-(s+1)}N_{N'}(r) <= CT^{-2ε}r^{s-1}(D+RΓ)².
If |x| <= 3r and |x-y| >= r (r >= w_*, y ∈ B(0,64R)), then |x_{N'}-y_{N'}| <= CT^{-4ε}|x-y|, so (x,y) is flat.
*The measure ω.* Let χ(x) = χ_1(|x|/(8R))χ_2(|x_{L'}|/R), χ_1, χ_2 cut-offs, = 1 on [0,2] and = 0 on [4,∞); ω := π_#(χμ). By (4.7) supp μ has no point with |x_{L'}| <= 4R and 16R <= |x| <= 64R; so on supp μ only χ_2 matters. By (4.7) and |x̂-x_{L'}| <= CT^{-4ε}r, the points of supp(χμ) with |x̂| <= r lie in B(0,3r), w_* <= r <= 4R. 
*Comparison of densities.* For r <= R: E(B(0,r)) <= CE(ω|_{B_L(0,2r)}) <= Cr^{s-1}𝒟_ω(0,4r) by 2.2(b), and 𝒟_ω(0,R) <= CR^{1-s}E(ω) <= CR^{1-s}{E(B(0,32R))+T^{-2ε}R^{s-1}(D+RΓ)²} <= C(RΓ)²+CT^{-2ε}D². Hence
(4.8) D² <= C sup{𝒟_ω(0,ρ): w_* <= ρ <= R}+C(RΓ)²+CT^{-2ε}D².
*Monotonicity.* Use (2.3) with P = 0, R_0 = R, w_* <= ρ <= R, Y = Y_{0,ρ}, and test (4.1) with X = χ(x)²Y(x̂). As in 2.4,
 F(Y) <= ∫|q+F||Y(x̂)|χ²dμ+|Err|+C∬_{(supp χ)²}(g(|x̂|)+g(|ŷ|))[η|x-y|^{1-s}+1_nf(|x-y|^{1-s}+|x̂-ŷ|^{1-s})]dμdμ.
Here |q+F| <= CΓ by (4.6). In Err: Y(x̂) ≠ 0 means |x̂| <= R, |x| <= 3R, and χ(y) ≠ 1 implies |x-y| >= cR; so |Err| <= C∫|Y|dω·{Σ_{R<=r<=64t_2}Θ(r)+Mt_2^{-s}} <= CΓ∫|Y|dω. By |Y(X)| <= C(ρ+|X|)^{2-s}, ∫|Y|dω <= CΣ_{ρ<=r<=R}r^{2-s}m(3r) <= CΣ_rrD <= CRD. In the last double integral let |x̂| ~ r >= ρ (or |x̂| <= r = ρ). The pairs with |x-y| <= r contribute at most Cr^{1-s}{ηE(B(0,8r))+T^{-2ε}r^{s-1}(D+RΓ)²}, the pairs with |x-y| ~ ρ' > r are flat and contribute at most Cr^{1-s}ηρ'^{1-s}m(3r)m(8ρ') <= CηD(D+RΓ). Summing over the dyadic r and ρ' we get at most CT^{-ε/(s+3)}(D+RΓ)². Altogether, for w_* <= ρ <= R,
 𝒟_ω(0,ρ) <= C(RΓ)²+CΓRD+CT^{-ε/(s+3)}(D+RΓ)².
With (4.8): D² <= C(RΓ)²+CRΓD+CT^{-ε/(s+3)}D², hence D <= CRΓ. ∎

**4.6. Below w_*: the form with κ = 4.**
**Lemma 4.7.** *In the situation of Lemma 4.6: RΓ·max(1,w_*)^{(s-5)/2} >= c > 0 for large T, if R >= 1.*
*Proof.* Let c_μ' := E(B(0,1)) > 0. If w_* <= 1, then Lemma 4.6 with r = 1 gives (c_μ')^{1/2} = Θ(1) <= CRΓ. Let w_* > 1. As 4 < s-1, the theorem on the first variation of the Riesz energy with weights in the all-dimensions paper ([V, Theorem 1.3(a), Corollary on regularized fields]) gives for ν = φμ, φ a cut-off between B(0,w_*) and B(0,2w_*), N(x) = (1+|x|²)^{1/2}
 𝓔 := ∬(N(x)N(y))^{-2}|x-y|^{1-s}dνdν <= C∬K(x-y)·(N(x)^{-4}x-N(y)^{-4}y)dνdν (all d).
𝓔 >= cc_μ', and 𝓔 >= cr^{-4}r^{1-s}m(r)², so m(r) <= Cr^{(s+3)/2}𝓔^{1/2} for 1 <= r <= w_*. Test (4.1) with X = φ²N^{-4}x. On supp X∩supp μ |q+F| <= CΓ. By Lemma 4.6 Θ(r) <= CRΓ/r for w_* <= r <= R; so Σ_{w_*<=r<=64t_2}Θ(r)+Mt_2^{-s} <= CRΓ/w_*. As in [V, Lemma on the cut-off], the pairs with φ(x) ≠ φ(y) contribute at most C(RΓ/w_*)∫_{B(0,2w_*)}N^{-3}dμ+Cw_*^{-4}E(B(0,8w_*)), and E(B(0,8w_*)) <= Cw_*^{s-1}(RΓ)². Finally ∫_{B(0,2w_*)}N^{-3}dμ <= CΣ_{1<=r<=2w_*}r^{-3}m(r) <= Cw_*^{(s-3)/2}𝓔^{1/2}. Hence
 𝓔 <= C(RΓ/w_*)w_*^{(s-3)/2}𝓔^{1/2}+Cw_*^{s-5}(RΓ)², so cc_μ' <= 𝓔 <= Cw_*^{s-5}(RΓ)². ∎

## 5. S1: the two cases and the end of the proof

**5.1. Case II: a_1 <= T^{ε_9}(a/T)t_1.** Use Lemma 4.6, 4.7 with R = t_2, Γ = Cf(t_2) (allowed by (4.6); w_* <= t_2 because t < T^{1-ε_0}). Here f(t_2) = a_1t_2+aT^{2ε-1}t_2² <= T^{2ε_9}(a/T)t_1², so with Lemma 4.7
(5.1) c <= T^{3ε_9}(a/T)t_1³·max(1,w_*)^{(s-5)/2}.

**5.2. Case I: a_1 > T^{ε_9}(a/T)t_1.** Then f(t_2) <= 2a_1t_2, and M = f(r_0)r_0^s shows that r_0 is comparable with t' = (M/a_1)^{1/(s+1)}; as t_+ <= CT^εr_0, we have ct' <= t_1 <= CT^εt'. So the hypothesis of (T2) holds, and B(0,8t_2) ⊂ B(0,T^{ε_9/100}t') (ε_8, ε are small against ε_9). Hence supp μ∩B(0,8t_2) lies in the H_1-neighbourhood of an affine s-plane b''+V^⊥, H_1 := T^{ε_9/8}w_1, w_1 = (a/a_1)t'²/T. Let
 w_2 := max(1,T^{ε_9/4}w_1). By a_1T/a > T^{ε_9}t_1, w_1 <= CT^{-ε_9}t', so w_2 <= T^{-ε_9/2}t_2. Since a_1 <= a and t' >= t, w_1 >= t²/T, so w_2 >= w_*.
**Proposition 5.1.** *Let a' := ε_9/8. For large T: Θ(r) <= T^{ε_9/8}f(t_2)(t_2/r)^{a'} for w_2 <= r <= t_2.*
*Proof.* Suppose that this fails for T = T_j → ∞. Let r_j ∈ [w_2,t_2] be such that Θ(r)r^{a'} <= 2Θ(r_j)r_j^{a'} for all r ∈ [w_2,t_2]; so 2Θ(r_j) >= T^{ε_9/8}f(t_2)(t_2/r_j)^{a'}. As Θ(r) <= (t_2/r)^{(s+1)/2}Θ(t_2) <= Cf(t_2)(t_2/r)^{(s+1)/2} for r <= t_2, J_j := t_2/r_j → ∞ (like a power of T). Let ν_j(B) := μ(r_jB)/(r_j^sΘ(r_j)). Then for 1 <= ρ <= J_j
(5.2) ∬_{B(0,ρ)²}|x-y|^{1-s}dν_jdν_j = ρ^{s+1}Θ(ρr_j)²/Θ(r_j)² <= 4ρ^{s+1-2a'}, with the value 1 for ρ = 1; hence ν_j(B(0,ρ)) <= Cρ^{s-a'}.
*S2 for ν_j.* Fix ρ_0 >= 1 and put r = 4ρ_0r_j. The restriction of ν_j to B(0,4ρ_0), dilated by 1/ρ_0, satisfies the hypotheses of S2 with n = s and with constants that may depend on ρ_0, not on j: (e1) because θ_μ <= 1 and Θ(r_j) >= T^{-C_s} (r_j >= 1); (e3) by (5.2); (e2) with the field G_j(x) = Θ(r_j)^{-1}{(q+F)(r_jx)+∫_{r<=|y|<T/8}K(r_jx-y)dμ(y)}, which is bounded, since |q+F| <= Cf(t_2) <= CT^{-ε_9/8}Θ(r_j) on supp μ∩B(0,t_2) by (4.6), and the integral is at most CΣ_{r<=r'<=t_2}Θ(r')+CMt_2^{-s} <= C{ρ_0^{-a'}+T^{-ε_9/8}}Θ(r_j). (e4) for the normal space V of the plane: use (4.4) with ζ(x) = x_V-b'', H = H_1. We have |ζ| <= H_1 on supp μ∩B(0,8t_2) and |ζ(y)| <= 2|y| for |y| >= 8t_2; so
 N_V(r) <= C{(H_1/r)²E(B(0,2r))+H_1m(2r)[Σ_{r<=r'<=8t_2}(H_1/r')Θ(r')+Mt_2^{-s}+f(t_2)]} <= C_{ρ_0}(H_1/r_j)r_j^{s+1}Θ(r_j)²,
and H_1/r_j <= H_1/w_2 <= T^{-ε_9/8}. So (e4) holds with c_0 = ε_9/8. By S2 there is z > 0 such that for every ρ_0
(5.3) ∬_{B(0,ρ_0)²,|x-y|<=τ}|x-y|^{1-s}dν_jdν_j <= C_{ρ_0}τ^z for 0 < τ <= 1 and all large j.
*The limit.* After rotations we may assume that the s-planes are parallel to ℝ^s×{0}; |b''|/r_j <= H_1/r_j → 0, as 0 ∈ supp μ. A subsequence of ν_j converges weakly to a measure ν on ℝ^s×{0} = ℝ^s. By (5.2) and (5.3) with a small τ, ∬_{B(0,1)²,|x-y|>τ}|x-y|^{1-s}dν_jdν_j >= 1/2, so ν_j(B(0,1)) >= c and **ν ≠ 0**. We check the hypotheses of [B3, Theorem 2] with k = s.
(L1) ν(B(0,ρ)) <= Cρ^{s-a'} for ρ >= 1, by (5.2).
(L3) Let X ∈ Lip_0(ℝ^s;ℝ^s), X̂(x',x'') = X(x')χ(x''). For large n, with the charges in B(0,n)∖… treated as in (e2),
 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫G_{j,n}·X̂dν_j, |G_{j,n}| <= C(n^{-a'}+T_j^{-ε_9/8}) on supp X̂.
The integrand on the left is continuous off the diagonal and at most C|x-y|^{1-s}; by (5.3) the pairs with |x-y| < τ contribute at most C_nτ^z, uniformly in j. So we can let j → ∞ (for almost every n, so that ∂B(0,n) is a null set) and then n → ∞ (the pairs with |y| > n contribute at most CΣ_{ρ>=n}ρ^{-s}ν(B(0,2ρ)) → 0): ½∬K(x-y)·(X(x)-X(y))dνdν = 0.
(L2) By (5.3), ∬_{B(0,ρ)²,|x-y|<=τ}|x-y|^{1-s}dνdν <= C_ρτ^z. Fix ρ and regard ν|_{B(0,16ρ)} (dilated) as a measure on ℝ^s×{0} ⊂ ℝ^{s+1}. Then 2.4 and 2.5 apply with L = ℝ^{s+1}, N = {0}, π = id, 𝔪 = 0 and a bounded field G (the charges outside B(0,16ρ), by (L1)); so ν(B(x,r)) <= C_ρr^{s-1} for |x| <= ρ, 0 < r <= 1. With ν_ρ = χ_ρν (supported in B(0,2ρ)) and |x-y|^{1-s} >= r^{1-s} for |x-y| <= r we get for b ∈ (2-z,2)
 ∬_0^1(r^{-s}ν_ρ(B(x,r)))²r^b(dr/r)dν_ρ(x) <= C_ρ∫_0^1r^{-2s+b+(s-1)}[∫ν_ρ(B(x,r))dν_ρ(x)]dr/r <= C_ρ∫_0^1r^{-s-1+b}r^{s-1+z}dr/r = C_ρ∫_0^1r^{b-2+z}dr/r < ∞,
and the part r >= 1 is finite, as b < 2s.
So ν = 0 by [B3, Theorem 2], a contradiction. ∎

**5.3. End of Case I.** By Proposition 5.1 and (4.6), Γ := f(t_2)+Σ_{w_2<=r<=64t_2}Θ(r) <= CT^{ε_9/4}f(t_2). 
*If w_2 = 1:* 0 < c <= Θ(1) <= CT^{ε_9/4}f(t_2) <= CT^{ε_9/4}at_2 <= CT^{ε_9/4-1}t_2 <= CT^{ε_9/4-3ε_0/4} → 0, a contradiction.
*If w_2 = T^{ε_9/4}w_1:* Lemmas 4.6 and 4.7 with R = w_2 give c <= Cw_2Γ·max(1,w_*)^{(s-5)/2}, and w_2Γ <= CT^{ε_9/2}(a/a_1)(t'²/T)·2a_1t_2 <= CT^{ε_9}(a/T)t_1³: the unknown a_1 cancels, and (5.1) holds again.

**5.4. The exponent.** By (4.2), t_1 <= CT^ε(MT/a)^{1/(s+2)}, and w_* = T^{8ε}(M/a)^{2/(s+1)}/T. So in both cases, for large T,
(5.4) 1 <= T^{4ε_9}(a/T)(MT/a)^{3/(s+2)}·max{1,T^{-1}(M/a)^{2/(s+1)}}^{(s-5)/2}.
The right side is increasing in M. It is increasing in a, too, because
 1-3/(s+2)-(s-5)/(s+1) = (3s+9)/((s+1)(s+2)) > 0.
As a <= C/T and M <= C_*T^g, we may insert a = C/T, M = C_*T^g. The exponent of T on the right side is then
 4ε_9-2+3(g+2)/(s+2)+max{0,(s-5)(2g+1-s)/(2(s+1))}.
If the maximum is 0, this is 4ε_9-2+3(g+2)/(s+2) < 0, since g < g_s < 2(s-1)/3 (s >= 6; g_s = (s-1)(s-2)(s+3)/(2(s²-7))). Otherwise it is equal to
(5.5) 4ε_9+[(s²-7)/((s+1)(s+2))](g-g_s), g_s = s/2+3/(s²-7),
(check: for g = s/2 the sum of the terms without ε_9 is (4-s)/(2(s+2))+(s-5)/(2(s+1)) = -3/((s+1)(s+2)), and its derivative in g is 3/(s+2)+(s-5)/(s+1) = (s²-7)/((s+1)(s+2))). As g < g_s, this is negative if ε_9 is small, and (5.4) is false for large T. This contradiction proves S1, provided that (T0), (T1), (T2) are available. ∎

**5.5. Remark (a better exponent for s >= 8).** For s >= 7 part (b) of [V, Theorem 1.3] allows κ = (s+1)/2 in Lemma 4.7 (μ is positive). Then (s-5)/2 is replaced by (s-1-κ)/2 = (s-3)/4 in 4.7, (5.1), (5.4), and the result is every
 g < s/2+(s²-5s-2)/(2s(s+5)),
which is the exponent of S1 for s = 7 and larger for s >= 8 (for s = 8: 4.1058 instead of 4.0526; the gain over s/2 tends to 1/2 instead of 0). With the general formula: κ gives g < s/2+[(s-4)(s+1)-(s-1-κ)(s+2)]/(2[3(s+1)+(s-1-κ)(s+2)]).

## 6. S1: the scale t is not too large (proof of (T0))

In dimensions with positivity of the form κ = s-1 this was easy ([B3, 3.3]). In all dimensions one has to exclude that B(0,T) lies in a strong, almost uniform field q of far charges, balanced by the pressure of the surrounding charges. The tool is a new test field.

**6.1. The field.** Let 1 < 2m < s-3, |e| = 1, r > 0. For x ∈ ℝ^d let u = x·e, x_⊥ = x-ue, ρ = (|x_⊥|²+r²)^{1/2}, |x|_r = (|x|²+r²)^{1/2} = (u²+ρ²)^{1/2}, tan ϑ = u/ρ, ϑ_* := arctan(m^{-1/2}). Put 𝖷(x) = 0 for u <= 0,
(I) 𝖷(x) = uρ^{-2m}e+mu²ρ^{-2m-2}x_⊥ for 0 < u <= ρm^{-1/2},
(II) 𝖷(x) = P(ϑ)|x|_r^{-2m}x for u >= ρm^{-1/2},
where P(ϑ_*) = (1+1/m)^m, P'/P = p_1, and p_1 is linear on [ϑ_*,π/2], p_1(ϑ_*) = 4m^{1/2}, p_1(π/2) = 0. On the interface both formulas give ρ^{-2m}x, so 𝖷 is locally Lipschitz. We have |𝖷| <= C|x|_r^{1-2m}, |D𝖷| <= C|x|_r^{-2m}, and e·𝖷 >= c_s|𝖷|.
Weights: A := m^{1/2}uρ^{-m-1} in (I), A := P^{1/2}|x|_r^{-m} in (II), A := 0 for u <= 0; A is continuous, and A² <= C|𝖷|/|x|_r. Let f := ((2m+2)/(s-1))^{1/2}x_⊥/ρ in (I) and f := (s-1)^{-1/2}((2m)^{1/2}x̂-p_1(8m)^{-1/2}τ̂) in (II), where x̂ is the radial and τ̂ = ∂_ϑx̂ the angular unit vector in the (u,ρ)-plane [ρ-direction = (x_⊥,r)/ρ in ℝ^{d+1}, of which only the ℝ^d-part matters]. f is continuous: at ϑ_*, (2m)^{1/2}x̂-2^{1/2}τ̂ = (2m+2)^{1/2}·(ρ-direction). |f|² <= (2m+2)/(s-1) =: 1-2δ_1 < 1.
**Lemma 6.1.** *There is ϑ_1 = ϑ_1(s,m) > 0 such that for v = x-y, |v| <= ϑ_1min(|x|_r,|y|_r)*
(6.1) v·(𝖷(x)-𝖷(y)) >= (1-½δ_1)A(x)A(y)|v|²-(s-1)(A(x)f(x)·v)(A(y)f(y)·v).
*Proof.* *Infinitesimal version.* In (I), 𝖷 = (∂_uΦ)e-∇_⊥Φ with Φ = ½u²w, w = ρ^{-2m}; the mixed terms cancel, and v·D𝖷v = w(v·e)²-½u²D²w(v_⊥,v_⊥) = w(v·e)²+A²[|v_⊥|²-(2m+2)(v·x_⊥/ρ)²] >= A²(|v|²-(s-1)(f·v)²), since A² = m(u/ρ)²w <= w. In (II), v·D𝖷v = P|x|_r^{-2m}[|v|²-2m(v·x̂)²+p_1(v·x̂)(v·τ̂)] = A²(|v|²-(s-1)(f·v)²)+A²(p_1²/(8m))(v·τ̂)².
*Region u,u' >= ρ/(4m^{1/2}).* There A >= c|x|_r^{-m}, and A, f have Lipschitz constants <= C|x|_r^{-m-1}, C|x|_r^{-1}. Integrating v·D𝖷v over the segment we get (6.1) with an error <= Cϑ_1A(x)A(y)|v|².
*Region 0 <= u,u' <= ρ/(2m^{1/2}).* With w' = w(y) etc., and V = v·e,
 v·(𝖷(x)-𝖷(y)) = ½V²(w+w')+½V(u+u')[(w-w')-½v_⊥·(∇w+∇w')]-¼(u²+u'²)v_⊥·(∇w-∇w').
The bracket is a trapezoidal error, O(|v|³ρ^{-3}w). Use (u+u')² = 4uu'+V², u²+u'² = 2uu'+V²: the second term is >= -Cϑ_1wV²-Cϑ_1³uu'wρ^{-2}|v|². In the third term v_⊥·(∇w-∇w') = D²w(v_⊥,v_⊥) at the midpoint, up to O(|v|⁴ρ^{-4}w); replacing values at the midpoint by products of values at x and y costs again only the relative error O(|v|²ρ^{-2}). So the sum is >= (1-Cϑ_1)wV²+A(x)A(y){|v_⊥|²-(s-1)(f(x)·v)(f(y)·v)-Cϑ_1²|v|²}, and A(x)A(y) <= w/2 here. This is (6.1).
*If u' <= 0 < u:* A(y) = 0, V >= u, and v·𝖷(x) >= Vuw-Cu²|v|w/ρ >= 0. If u, u' <= 0, both sides are 0. For small ϑ_1 these cases cover all pairs. ∎

**6.2. Lemma (mass in a uniform field).** *There is ϑ_2 = ϑ_2(s,m) > 0 with the following property. Let p ∈ ℝ^d, 0 < r <= R/16, B(p,8R) ⊂ B(0,T/16), Q := |q|, and suppose*
 |F(x)| <= ϑ_2Q for x ∈ supp μ∩B(p,8R), and 𝔖(p,r) := Σ_{j>=0, 2^jr<=T/4}(2^jr)^{-s}μ(B(p,2^jr)) <= ϑ_2Q.
*Then* (6.2) Qμ(B(p,r)) <= C(r/R)^{2m-1}R^{-1}E(B(p,8R)).
*Proof.* Let e = q/Q and let 𝖷 be the field of 6.1 with the origin at p_0 = p-2re. Test (4.1) with X = φ²𝖷, φ a cut-off between B(p,R) and B(p,2R). The right side is <= -cQ∫φ²|𝖷|dμ, as e·𝖷 >= c_s|𝖷|. 
*Far pairs,* |v| >= ϑ_1min(|x|_r,|y|_r) (distances from p_0): then |v| >= c max(|x|_r,|y|_r), so they contribute at least -C∫φ²(x)|𝖷(x)|∫_{|v|>=c|x|_r}|v|^{-s}dμ(y)dμ(x) >= -C𝔖(p,r)∫φ²|𝖷|dμ.
*Near pairs.* φ²𝖷-φ'²𝖷' = φφ'(𝖷-𝖷')+(φ-φ')(φ𝖷+φ'𝖷'). The second part is ≠ 0 only for points at distance ~ R from p, and contributes at least -CR^{-1}R^{1-2m}E(B(p,8R)). For the first part use (6.1) and a partition of unity Σ_kχ_k² = 1, χ_k supported where |x|_r ~ 2^kr, with Lipschitz constants C(2^kr)^{-1}; Σ_kχ_kχ_k' = 1-½Σ_k(χ_k-χ_k')² = 1-O(ϑ_1²). So the first part is, for small ϑ_1, at least
 ½Σ_k∬_{near}|v|^{-s-1}{(1-δ_1)A_kA_k'|v|²-(s-1)(A_kf·v)(A_k'f'·v)}dμdμ, A_k := φχ_kA.
Extend the k-th integral to all pairs: the additional pairs have |v| >= c2^kr and contribute at most C(2^kr)^{1-s}(∫A_kdμ)² <= C(2^kr)^{1-s}μ(B(p,C2^kr))∫A_k²dμ <= C𝔖(p,r)∫φ²χ_k²|𝖷|dμ, because A² <= C|𝖷|/|x|_r. By the tensor lemma of [V] (Lemma `lem:tensor`, valid for 1 < s < d) the full integral is >= ∬|v|^{1-s}A_kA_k'{1-δ_1-f·f'}dμdμ >= δ_1∬|v|^{1-s}A_kA_k'dμdμ >= 0.
Altogether cQ∫φ²|𝖷|dμ <= C𝔖(p,r)∫φ²|𝖷|dμ+CR^{-2m}E(B(p,8R)). For small ϑ_2 the first term on the right is absorbed. On B(p,r) u ∈ [r,3r] and ρ <= 2r, so |𝖷| >= cr^{1-2m}. ∎

**6.3. Proof of (T0): set-up.** Suppose that t >= T^{1-ε_0} for infinitely many T of the sequence; consider these T. We write X ≲ Y if X <= CT^{C_sε_0}Y, where C_s depends on s only; ε_0 is small, depending on g_s-g. As M = at^{s+1}, a ≲ MT^{-s-1}. Let κ := 4 if s = 6, κ := (s+1)/2 if s >= 7, δ := (s+1-κ)/2 (δ = 3/2, and δ = (s+1)/4 >= 2), β := s-δ. Then g < g_s < κ < β < s-1. Let 2m := s-3-ε_0 in 6.1.
E(B(0,·)) and m(·) are between c and T^{C_s} on [1,T]; so by the pigeonhole principle there is R ∈ [T^{1-ε_0},2^{-14}T] with E(B(0,2^8R)) <= CE(B(0,2^{-8}R)), m(2^8R) <= Cm(2^{-8}R), C = C(ε_0). Put 𝖤 := E(B(0,R)), Q := |q| <= C. For p ∈ B(0,2R): sup|F| on B(0,2^6R) and 𝔖(p,2^{-8}R) are ≲ MT^{-s} ≲ T^{g-s}.
*The forms with exponent κ.* As in the proof of Lemma 4.7 (now with the centre p ∈ B(0,2R), N = (|x-p|²+r²)^{1/2}, 0 < r <= ρ <= R/16, φ a cut-off between B(p,ρ) and B(p,2ρ); [V, Theorem 1.3(a)] for s = 6, (b) for s >= 7) the number 𝓔 := ∬(NN')^{-κ/2}|x-y|^{1-s}φφ'dμdμ satisfies
(6.3) 𝓔 <= C{ρ^{-κ}E(B(p,8ρ))+(Q+sup|F|+𝔖(p,ρ))∫_{B(p,2ρ)}N^{1-κ}dμ}, 𝓔 >= cr^{-κ}E(B(p,r)), 𝓔 >= cr'^{1-s-κ}μ(B(p,r'))² (r <= r' <= ρ).
Bounding the integral with the last inequality (and μ(B(p,2ρ))² <= Cρ^{s-1}E(B(p,8ρ)) for the outer part) we get
(6.4) 𝓔 <= Cb(p,ρ), b(p,ρ) := ρ^{-κ}E(B(p,8ρ))+((Q+sup|F|+𝔖(p,ρ))ρ^δ)², so μ(B(p,r)) <= Cr^βb(p,ρ)^{1/2} for r <= ρ.
Together with θ_μ <= 1 and δ > 1: ∫_{|p-y|<ρ}|p-y|^{1-s}dμ(y) <= C∫_0^{2ρ}min(1,r^{-δ}b(p,ρ)^{1/2})dr <= C min(ρ,b(p,ρ)^{1/(2δ)}) =: bound (U).

**6.4. Q is not small:** *Q >= c_9R^{-δ} with a small constant c_9 > 0.* Otherwise b(p,R/16) <= C(R^{-κ}𝖤+c_9²+T^{-c}) for p ∈ B(0,R), and (U) gives 𝖤 <= Cm(R){1+(R^{-κ}𝖤)^{1/(2δ)}}+CR^{1-s}m(R)². Divide by R^κ: since m(R)R^{-κ} ≲ T^{g-κ} and m(R)²R^{1-s-κ} ≲ T^{2(g-β)}, R^{-κ}𝖤 <= T^{-c}. So (6.4) for p = 0, r = 1 gives 0 < c <= E(B(0,1)) <= C(T^{-c}+c_9²), which is false for small c_9.
As β > g, it follows that sup|F|+𝔖(p,2^{-8}R) <= T^{-c}Q for p ∈ B(0,2R).

**6.5. Local scales.** For p ∈ B(0,R) let r_p be the largest dyadic multiple r = 2^{-j}R, j >= 9, with 𝔖(p,r) > ϑ_2Q (r_p := 0 if there is none). By Lemma 6.2 (with R/16 in place of R), for r_p < r <= 2^{-8}R
(6.5) μ(B(p,r)) <= C(r/R)^{ν}𝖤/(QR), ν := 2m-1 = s-4-ε_0.
Let r_m > 0 be defined by r_m^{s-ν} = R^{-ν-1}𝖤Q^{-2}; so r_m^4 ≲ T^{-(s-3)}𝖤Q^{-2}. Since θ(p,r_p) <= 2^sθ(p,2r_p), (6.5) gives ϑ_2Q < 𝔖(p,r_p) <= Cr_p^{ν-s}R^{-ν-1}𝖤/Q+T^{-c}Q; so **r_p <= Cr_m**. Also 𝔖(p,r_p) <= CQ.
*Energy near p.* Use (6.3) with ρ = R/16 and a regularization r >= r_p, and (6.5) for ∫N^{1-κ}dμ <= CΣ_{r'>=r}r'^{1-κ}μ(B(p,r')):
(6.6) r^{-κ}E(B(p,8r)) <= C{R^{-κ}𝖤+Σ_{r<=r'<=R}r'^{1-κ+ν}R^{-ν-1}𝖤} for r_p <= r <= R/2^{8}, r > 0
(for r' comparable with R use Qm(2^8R) <= CR^{-1}𝖤, which is (6.2) for p = 0 together with the choice of R).
Here 1-κ+ν = s-3-κ-ε_0. So for r >= max(r_p,1) the right side is ≲ R^{-κ}𝖤 if s >= 7, and ≲ r^{-1}R^{-3}𝖤 if s = 6.
*Potential.* For p ∈ B(0,R) split U(p) = ∫_{B(0,R)}|p-y|^{1-s}dμ(y) at r_p. For r > r_p we have r^{1-s}μ(B(p,r)) <= CQmin(r,r_m^{s-ν}r^{1-s+ν}), so these scales give <= CQr_m, and the scales ~ R give <= CR^{1-s}m(R). For the scales below r_p use (U) with ρ = r_p, where b(p,r_p) <= r_p^{-κ}E(B(p,8r_p))+C(Qr_p^δ)². As Q <= C and δ >= 1,
(6.7) U(p) <= C{1+r_mQ^{1/δ}+min(r_p,[r_p^{-κ}E(B(p,8r_p))]^{1/(2δ)})1_{r_p>=1}+R^{1-s}m(R)}.
Integrate over B(0,R). The last term contributes CR^{1-s}m(R)² <= T^{-c}RQm(R) <= T^{-c}𝖤, by (6.2) for p = 0 and the choice of R; so it can be dropped.

**6.6. s >= 7.** Put 𝖸 := T^{-κ}𝖤. By (6.6) the third term in (6.7) is ≲ 𝖸^{1/(2δ)}. Since 1/δ <= 1/2 and Q >= c_9R^{-δ}, r_mQ^{1/δ} ≲ (T^{-(s-3)}𝖤)^{1/4}Q^{-(1/2-1/δ)} ≲ (T^{-(s-3)+2δ-4}𝖤)^{1/4} = 𝖸^{1/4}, because 2δ = s+1-κ. So 𝖸 ≲ T^{g-κ}{1+𝖸^{1/(2δ)}+𝖸^{1/4}}, hence 𝖸 <= T^{-c}.
Now let p = 0, r^♯ := r_0. If r^♯ <= 1, then (6.6) with r = 1 gives c <= E(B(0,8)) ≲ 𝖸, a contradiction. If r^♯ > 1, then by (6.4), (6.6) c <= E(B(0,1)) <= Cb(0,r^♯) ≲ 𝖸+(Qr^{♯δ})², so Q ≳ r^{♯-δ}, and r^{♯4} ≲ r_m^4 ≲ T^{-(s-3)}𝖤r^{♯2δ}. As 2δ >= 4 and r^♯ <= R, 𝖤 ≳ T^{s-3}r^{♯(4-2δ)} ≳ T^{s+1-2δ} = T^κ, a contradiction to 𝖸 <= T^{-c}.

**6.7. s = 6** (κ = 4, 2δ = 3). For r = r_p >= 1 the third term in (6.7) is ≲ min(r,(r^{-1}T^{-3}𝖤)^{1/3}) <= (T^{-3}𝖤)^{1/4}, and r_mQ^{2/3} ≲ (T^{-3}𝖤)^{1/4}Q^{1/6} ≲ (T^{-3}𝖤)^{1/4}. So 𝖤 ≲ M{1+(T^{-3}𝖤)^{1/4}}, that is, 𝖤 ≲ M+M^{4/3}T^{-1}.
*Upper bound for Q.* By (6.2) (p = 0) and θ_μ <= 1, Qm(2^{-8}R) <= CR^{-1}𝖤 <= CR^{-1}m(R)^{7/6}; so Q ≲ T^{-1}M^{1/6} -> 0. As 𝔖(0,1) >= m(1) > 0, we have r^♯ := r_0 >= 1.
*Lower bound for 𝖤:* 𝖤 ≳ T³Q^{-1/3}. By (6.4) c <= Cb(0,r^♯). Either r^{♯-4}E(B(0,8r^♯)) >= c; then, since θ_μ <= 1 and θ(8r^♯) <= CQ, E(B(0,8r^♯)) <= Cr^♯m(8r^♯) <= CQr^{♯7}, so r^♯ >= cQ^{-1/3}, and (6.6) gives 𝖤 ≳ T³r^♯ ≳ T³Q^{-1/3}. Or Qr^{♯3/2} >= c; then r_m^4 >= cr^{♯4} >= cQ^{-8/3}, so 𝖤 ≳ T³Q²Q^{-8/3} = T³Q^{-2/3} ≳ T³Q^{-1/3}.
Hence 𝖤 ≳ T³(T^{-1}M^{1/6})^{-1/3} = T^{10/3}M^{-1/18}. With the upper bound: M^{19/18} ≳ T^{10/3} or M^{25/18} ≳ T^{13/3}, so M ≳ T^{min(60/19,78/25)} = T^{3.12}. But M <= C_*T^g, g < g_6 = 90/29 = 3.1034…: a contradiction for small ε_0. This proves (T0). ∎

## 7. What the proof of S1 uses; the status of (T1)

**7.1.** Proved here: S2 (Sections 1–3), (T0) in all dimensions (Section 6), and the chain of Sections 4, 5. Used as given: (T2), the second-level thinness; and **(T1), the first-level thinness, for all radii t <= r <= T^{1-ε}**. The statement S2 of the R4 file says this only for |x| <= t. In all proofs of thinness that I know ([G, Section 6], [B1, Proposition 6], [B3, (3.4)]) the claim is proved by induction from r = T_1 = T^{1-ε} down to r = t_+, so the version for all r is what is proved there, and I take it as the meaning of the given fact. If only the literal form |x| <= t is available, then the proof of S1 has **one gap**: flatness of supp μ near the plane x_{N'} = b' in B(0,T^{1-ε_0/2}) outside of B(0,t). It is needed in Lemma 4.4 (hypothesis (e4) at the scales ρ >= T^{ε_8}t_1) and, if a_1 is much smaller than a, in Lemma 4.6 for the scales between t and t_1 = (MT/a)^{1/(s+2)}. Everything else is independent of it.

**Added 30 December 2026, 06:54 AM PT: there is no gap at this point.** Thinness for all radii t_+ <= r <= T_1 is statement B7 (part of Theorem B, PROVED) of `n055_R4_blind_reconstruction.md` (md5 95deb110…): sup of Y(ρ)ρ^{-2} over [t_+,T_1] is <= CT^{ε_1-1}. The coordinator pointed this out; I read that statement and did not check its proof.

**7.2. How weak a form of (T1) suffices.** In Sections 4 and 5 (T1) is used for t < r only in the form |z| <= T^{-4ε}r on supp μ∩B(0,r), T^{ε}t <= r <= T^{1-ε_0/2} (relative flatness), and for the bound a|z| <= Cf(r) in (4.3). The latter can be avoided for r > t, since in Lemmas 4.4–4.6 only L'-valued test fields occur (also in Sections 1–3 only L-valued fields X are used, so (e2) is needed only for these), and in Lemma 4.7 the N'-component of the field has the good sign.

## 8. Self-check

1. *S2, order of the constants:* C_0, c_0, s → C_2 = 2C_0+4 → c_11 = c_0/(64(s+2)) → γ (2γC_2 <= c_11, s-1+γ/2 ∉ ℤ) → η → T_0. γ does not depend on m = ν(B(0,2)). The projection depends on ν and T, which is harmless.
2. *S2, small mass:* the factor 1/ν(B(0,2)) in (e2) is the reason for the weights 𝖬 = (1+1/m)^{2(s-2)/s}. The stopping rule (2.6) contains 𝖬, so the bound for the bad part in 3.1 does not contain it; in 3.7 the powers of m cancel (m𝖬_4 <= C).
3. *S2, test of sharpness:* ν = σH^{s-1} on an (s-1)-plane, smoothed at the scale τ_0: the energy is ~ σ²log(1/τ_0), and the virial identity in the normal directions gives σ² <= Cτ_0. This is consistent with e(r) <= Cr^z, and it shows that information at the smallest scale is needed: without (e1) the constant would depend on T.
4. *The identity (2.2)* was checked numerically for n = 3, s = 2, two Gaussian charges and the function φ of 2.3 (`code_n055_H4_blind/stress_identity_check.py`), and its sign with φ = 1 (both sides are ½(s-1)c_1E(ω)).
5. *The cubic form* is used only for s_1 = s-2+γ > 1 on ℝ^n with s < n <= s+1; there the condition (P) of [Ref] holds in every case, so no dimension d enters.
6. *The exponent:* (5.5) was checked in exact arithmetic for s = 6,…,13 against 3(g+2)/(s+2)-2+(s-5)(2g+1-s)/(2(s+1)) = 0.
7. *Lemma 6.1* was checked numerically (`code_n055_H4_blind/field_check.py`, random pairs, s = 6, 7, 9, 14; the difference of the two sides is >= 0 for small ϑ_1).
8. *(T0), s = 6* is close: it gives M >= T^{3.12-}, and g_6 = 3.1034….
9. *Points to attack:* 2.5 (absorption with the power of m); 3.1 (Vitali and the potential at distance > r_i); (4.8) and the T^{-ε}-bookkeeping in Lemma 4.6; (6.6), (6.7); the use of (T1) for r > t.

**What is cited:** [Ref] (targets/reflectionless-square-function/constructor_A.md): Theorem 4, (3.6)–(3.8), 5.1–5.4. [V] (paper reflectionless-all-dimensions): Theorem 1.3, Corollary on regularized fields, the tensor lemma. [B3, Theorem 2] (Liouville theorem on ℝ^s). [B1, 4.1] (local equation).


**Finished:** 30 December 2026, 06:20 AM PT (started 04:05 AM PT). Programs and outputs: `EX/code_n055_H4_blind/`.

