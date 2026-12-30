Curated by Paata Ivanisvili

# N054, complex measures, file 2a (Lemma 10 and Claim (a)): blind reconstruction

Started: 30 December 2026, 12:42 PM PT. Input: EX/blind_inputs/n054_C2_2a.md (md5 9cb7c6c846ee29cf72e3a98e6f265945) and my own report n054_B1_blind_reconstruction.md. No other n054 file, no folder targets/cauchy-transform-zero-* or targets/pv-cauchy-measures-*, no brief or sheet of N054 was opened.

**Verdict: both claims are PROVED, level 1 (no hints).** No gap is known to me; the conventions (a)–(d) in Section 4 are my reading of the definitions.

| Claim | Status | Level |
|---|---|---|
| Lemma 10 (end points of ends) | PROVED (Sections 1, 2) | 1 |
| Claim (a) (finite measure, formula (0.1), masses = residues, total mass, solution off the atoms, (0.2)) | PROVED (Section 3; [L1], [L2] quoted) | 1 |

## 0. Plan

1. *Regular crossings (Lemma 1.2).* A row {φ_s x} and a column {ψ_t y} could a priori meet at parameters of a null set, with positive flux. In my report on B1 this was excluded with (P); (P) is not available here. I exclude it with (S3) and the embedding: exceptional crossings force columns to return to a row after arbitrarily short times, and this contradicts Z_ψ = iZ_φ ≠ 0.
2. *Lemma 10.* The loops c(x) of an end are mapped to Jordan curves γ_x. Length–area: their length tends to 0. Almost all half-orbits of the end cross γ_x exactly once, from its left to its right side. The side in which they start has an area that does not tend to 0, so they end in the small side. This gives the limit point x_A. If two disjoint ends had the same end point, the half-orbits of the first one would also cross the segment ψ_{[0,t']}x of the second one, whose length t' ≈ t_0 is already used up.
3. *Claim (a), existence.* Cut off with A^k: F_k = 1_{A^k}ε/Z_φ is the Cauchy transform of the image ν_k of the jumps of 1_{M_+∩A^k}. By (N_e) the ν_k converge on S² to ν_c+Σc_jδ_{x_j}.
4. *Masses.* Count the jumps of 1_{M_+∩A^k}·1_{I}(Z), I the inside of γ_x. The total is 0, the crossings with the loop give ±(t'+ia'), the rest is 2πν_k(I). For x → end this gives c_j = m_j. (No line integral of F and no potential theory is needed.)
5. *Solution off the atoms:* [L2]. 

## 1. Regular crossings

**1.0. Conventions.** M is a standard Borel space, the flows are Borel after a change on an invariant null set, and the data in (S) are chosen measurably in x; projections of Borel sets are universally measurable. *Row* of x: {φ_s x}; *column* of x: {ψ_t x}. "Typical" = outside of a suitable null set. |.| = Lebesgue measure. Z: M → S² is an embedding, X = M/ι.
*For z_0 ∈ S² almost no orbit meets z_0.* (So, after a rotation of S², every embedding is one in ℂ, and [L1] may be used.) Let f_δ(z) = min{1, log⁺(1/|z-z_0|)/log(1/δ)}; ∫_{S²}|∇f_δ|²dA <= C/log(1/δ). Let Q be a set of finite measure of points x for which Z(φ_s x) = z_0 for some s ∈ [0,1]. Then 1-f_δ(Z(x)) <= ∫_0^1|∇f_δ|(Z)|Z_φ|(φ_s x)ds. Integrate over Q and use (E2): μ(Q)-∫_Q f_δ(Z)dμ <= μ(Q)^{1/2}(2∫|∇f_δ|²dA)^{1/2} → 0, and ∫_Q f_δ(Z)dμ → 0 by (E3). So μ(Q) = 0; the same for ψ. ∎

**Lemma 1.1 (area formula; [B1 report, Lemma 1.1]).** *For a.e. x there is a null set S_0(x) ⊂ ℝ such that for Borel G >= 0 and bounded intervals J, J'*
(1.1) ∫_J∫_{J'}G(s,ψ_tφ_s x)dt ds = ∫_M Σ_{(s,t)∈J×J', s∉S_0(x), ψ_tφ_s x=b}G(s,b)dμ(b); *the same for φ_sψ_t x with a null set T_0(x) of parameters t.*
*Proof.* Use (S) with ω = 1, r_i = 2^{-i} and sets Σ_i; a.e. s lies in Σ_i for all large i. By (S2) and since ψ_{t_0} preserves μ, (s,t) ↦ ψ_tφ_s x is injective and measure preserving on (I∩Σ_i)×(t_0-r_i,t_0+r_i), |I| = δ. Countably many such sets cover J×J' up to S_0(x)×J'; make them disjoint and add. ∎ 
(1.1) stays true if S_0(x) is replaced by a larger null set A: by (1.1) for G·1_A(s), the crossings with s ∈ A∖S_0(x) do not contribute.

**Regular parameters.** Fix a null set N_0 = ιN_0 ⊂ M (it will contain all points at which something is wrong that happens only on a null set). *From now on S_0(x) contains also {s : φ_s x ∈ N_0} and is invariant under the period if the row is periodic; the same for T_0(x) and columns.* N_0 contains at least the points p at which one of the following fails (null sets, by Fubini):
(R1) Z(φ_·p), Z(ψ_·p) have locally absolutely continuous versions; both are equal to Z(p) at time 0 and differentiable there, with the derivatives v = Z_φ(p) ≠ 0 and iv, and 0 is a Lebesgue point of both derivatives;
(R2) for g = ε, and for the countably many functions g = 1_{A^k}, 1_{A_j} that occur later, g(φ_·p) and g(ψ_·p) are a.e. equal to g(p) near time 0.

**Lemma 1.2 (crossings are regular).** *For a.e. x: μ(ψ_ℝ{φ_s x : s ∈ S_0(x)}) = 0 and μ(φ_ℝ{ψ_t x : t ∈ T_0(x)}) = 0.* 
So for a.e. x a.e. column meets the row of x only at regular parameters. The proof is given for the first claim; the second one is the same with φ, ψ exchanged.

*(a) The grid.* Let L > 0. For typical x use (S) with L in place of l and ω → 0 as r → 0. By (S3), for all (s,t) ∈ (-L,L)×(-r,r) but a set of measure o(r) we have t ∈ T and
(1.2) φ_sψ_t x = ψ_{t_1}φ_{s_1}x with s_1 ∈ Σ, |s_1-s|+|t_1-t| = o(r).
By (S2) the map (s,t) ↦ (s_1,t_1) is injective and preserves the measure on I×T for intervals |I| <= δ/2. In particular s_1 ∉ S_0(x) for a.e. (s,t). *Change of the base point:* use (1.2) at x' for (s,-t), and put x = ψ_{-t}x'. Since (x',t) ↦ (ψ_{-t}x',t) preserves μ×dt, Fubini's theorem gives a sequence r = r_j → 0 such that for a.e. x
(1.3) for all (s,t) ∈ (-L,L)×(-r,r) but a set of measure o(r) the column of φ_s x meets the row of x' = ψ_t x in a point φ_{s'}x' with s' ∉ S_0(x'), |s'-s| = o(r), at a time in (-2r,2r).
(The exceptional measures, divided by r, are bounded and tend to 0 for a.e. x', so they tend to 0 in L¹ on sets X_0 of finite measure; note μ(ψ_tX_0∖X_0) → 0.)

*(b) Exceptional crossings give quick returns.* Suppose that the first claim is false. Then for some l ∈ ℕ and v > 0, with W(x) := {φ_a x : a ∈ S_0(x), |a| < l/2}, the set G of the x with μ(ψ_{(0,1)}W(x)) >= v has positive measure; we replace G by a subset with 0 < μ(G) < ∞. For r > 0 let
 𝖠_r(x') := {s' ∈ (-5l,5l)∖S_0(x') : ψ_τφ_{s'}x' ∈ W(x') for some τ with 0 < |τ| < 3r}, 𝖠_0(x') := ∩_{r>0}𝖠_r(x').
*Claim: Q_0 := {(x',s') : x' ∈ G, s' ∈ 𝖠_0(x')} has positive measure.*
Let x ∈ G be typical and use (S) with L = 4l, r = r_j. For all t ∈ (-r,r) but a set of measure o(r) we have t ∈ T, x' := ψ_t x ∈ G (Lebesgue's theorem on the orbit), and (1.3) holds for all s but a set of measure o(1). Fix such a t. As W(x') ⊂ h_t ⊂ H, (S3) gives μ(ψ_{(0,1)}(W(x')∖P)) <= ωr, so μ(ψ_{(0,1)}(W(x')∩P)) >= v/2. A point of W(x')∩P has the form ψ_{t_2}φ_{s_2}x with s_2 ∈ Σ, |t_2| < r. Let A_t be the set of these s_2. Then ψ_{(0,1)}(W(x')∩P) ⊂ ψ_{(-1,2)}{φ_{s_2}x : s_2 ∈ A_t}, and this set has a measure <= 3|A_t| (by (1.1) for s_2 ∉ S_0(x); for the null set A_t∩S_0(x) ⊂ Σ by (S2)). So |A_t| >= v/6. By (1.3) for all s_2 ∈ A_t but a set of measure o(1) the column of φ_{s_2}x meets the row of x' also in φ_{s'}x', s' ∉ S_0(x'), |s'| < 5l, at a time in (-2r,2r). The two points are different, because the parameter of one of them lies in S_0(x') and that of the other does not. So s' ∈ 𝖠_r(x').
*Measure of 𝖠_r(x').* Let A'_t be the set of the remaining s_2, |A'_t| >= v/7. By (S2) the set Π = {ψ_{t''}φ_{s_2}x : s_2 ∈ A'_t, |t''| < r} has a measure >= 2r·max_I|A'_t∩I| >= c(x)rv, I intervals of length δ(x). And Π ⊂ {ψ_{τ}φ_{s'}x' : s' ∈ 𝖠_r(x'), |τ| < 3r}, which has a measure <= 6r|𝖠_r(x')| by (1.1). So |𝖠_r(x')| >= c(x)v/6.
Hence there are c_1, c_2 > 0 such that for all large j the set {x' ∈ G : |𝖠_{r_j}(x')| >= c_1} has a measure >= c_2 (integrate over x ∈ G and |t| < r_j and use the invariance of μ). These sets decrease in j. So |𝖠_0(x')| >= c_1 on a set of measure >= c_2, and |Q_0| >= c_1c_2.

*(c) Regular quick returns.* For r_1 ∈ (0,1/4) let
 R_{r_1}(x) := {s_1 ∈ (-6l,6l) : ψ_{τ'}φ_{s_1}x = φ_{s_2}x for some 0 < |τ'| < 2r_1 and some s_2 ∈ (-6l,6l)∖S_0(x)}.
*Claim:* (1.4) ∫_G|R_{r_1}(x)|dμ(x) >= ½|Q_0| *for every r_1.*
By the definition of Q_0 there is τ_0 = τ_0(r_1) > 0 such that 𝒢 := {(x',s') ∈ Q_0 : ψ_τφ_{s'}x' ∈ W(x') for some τ with τ_0 < |τ| < r_1} has a measure >= ½|Q_0|. Let x ∈ G be typical, use (S) with L = 6l, and let r → 0, r ≪ τ_0. Let t ∈ T, x' = ψ_t x, s' ∈ 𝒢(x') (the section), and suppose that (1.2) holds: φ_{s'}x' = ψ_{t_1}φ_{s_1}x. The point p_2 = ψ_τφ_{s'}x' lies in W(x') ⊂ H. 
*If p_2 ∈ P,* then p_2 = ψ_{t_2}φ_{s_2}x with s_2 ∈ Σ, |t_2| < r, so φ_{s_2}x = ψ_{τ'}φ_{s_1}x, τ' = τ+t_1-t_2, 0 < τ_0-3r < |τ'| < 2r_1. If moreover s_2 ∉ S_0(x), then s_1 ∈ R_{r_1}(x).
*The other s_1 form a set of measure o(1):* let r' > 0 be fixed, Σ' = Σ_{r'}(x) the set in (S) for r'. For a measurable set B_1 of parameters s_1, (S2) gives μ(ψ_{(0,1)}{φ_{s_1}x : s_1 ∈ B_1}) >= r'|B_1∩I∩Σ'| for intervals I of length δ(x). If p_2 ∉ P, the column of φ_{s_1}x meets H∖P within the time 1; so for the set B_1 of these s_1 (for all t ∈ T together) the left side is <= 5μ(ψ_{(0,1)}(H∖P)) <= 5ωr (cover (-1,2) by five translates of (0,1)). Hence |B_1| <= C(x)(ωr/r')+r', and |B_1| → 0 if first r → 0, then r' → 0. If s_2 ∈ Σ∩S_0(x), the column of φ_{s_1}x passes through {φ_{s_2}x : s_2 ∈ Σ∩S_0(x)}, whose ψ-saturation is a null set by (S2); these s_1 form a null set.
So for all (s',t), |t| < r, s' ∈ 𝒢(ψ_t x), but a set of measure o(r) we have s_1 ∈ R_{r_1}(x). As (s',t) ↦ (s_1,t_1) preserves the measure on pieces and moves the points only by o(r), |{(s',t) : |t| < r, s' ∈ 𝒢(ψ_t x)}| <= 2r|R_{r_1}(x)|+o(r). Divide by 2r, integrate over x ∈ G and let r → 0; since (2r)^{-1}∫_{-r}^r∫_G|𝒢(ψ_t x)|dμdt → ∫_G|𝒢(x')|dμ(x'), this gives (1.4).

*(d) Contradiction.* The sets R_{r_1}(x) decrease with r_1. So by (1.4) there are a typical x and s_1 ∉ S_0(x) with s_1 ∈ R_{r_1}(x) for all r_1. Put p = φ_{s_1}x. There are τ_j → 0, τ_j ≠ 0, and b_j ∈ (-6l,6l)∖S_0(x) with q_j := ψ_{τ_j}p = φ_{b_j}x. As p, q_j ∉ N_0, (R1) says that Z has the same value at q_j along the column of p and along the row of x. We may assume b_j → b. Then Z(φ_b x) = lim Z(q_j) = Z(p), and by [L1] φ_b x = p or φ_b x = ιp. Hence Z(φ_{b+h}x) = Z(φ_h p) or Z(φ_{b+h}x) = Z(φ_hιp) = Z(ιφ_{-h}p) = Z(φ_{-h}p). With h_j = b_j-b and a local coordinate of S² at Z(p), (R1) gives
 ivτ_j+o(|τ_j|) = Z(q_j)-Z(p) = ±vh_j+o(|h_j|), v ≠ 0.
But |ivτ_j∓vh_j| = |v|(τ_j²+h_j²)^{1/2}, and τ_j ≠ 0: a contradiction. This proves Lemma 1.2. ∎

**Corollary 1.3.** *For a.e. x:*
*(i) For bounded measurable B ⊂ ℝ and bounded G:* ∫_M Σ_{0<u<=1, t∈B, φ_u y=ψ_t x}G(t)dμ(y) = ∫_B G(t)dt, *and for a.e. y only parameters t ∉ T_0(x) occur. In particular μ(φ_{(0,1)}{ψ_t x : t ∈ B}) <= |B|, also with φ_{(-1,0)}. The same holds with φ, ψ exchanged.*
*(ii) The row and the column of x are null sets.*
*(iii) (self-crossings) No point of N_0 lies on the row of x and at the same time on the column of x or of ιx.*
*Proof.* (i): (1.1) for the points y = φ_{-u}ψ_t x, and Lemma 1.2. (ii): (i) for B = {0}. (iii): By Lemma 1.2 for x and ιx, E_x := φ_ℝ(N_0∩(column of x ∪ column of ιx)) is a φ-invariant null set. If (iii) is false for the point ψ_τx (whose column and whose image under ι have the same columns as x, ιx), then ψ_τx ∈ E_x. By (1.1) for 1_{E_x}(φ_sψ_τx) the set of these τ is a null set. Now use Fubini's theorem. ∎

**Lemma 1.4 (loops are Jordan curves).** *Let x be typical, and let ψ_{[0,t']}x and the piece of the row between x and φ_{a'}x = ψ_{t'}x form a simple closed curve c(x) in M_+. Then γ_x := Z(c(x)) is a rectifiable Jordan curve in S². For a.e. y the row of y meets γ_x (that is, Z(φ_u y) ∈ γ_x) exactly when φ_u y ∈ ψ_{[0,t']}x or φ_u y ∈ ιψ_{[0,t']}x, and if φ_u y ∈ M_+ for a.e. u near this time, then only the first case is possible. The same holds for columns and the φ-piece of c(x).*
*("In M_+" is only used in the weak form: ε = 1 at a.e. parameter of the two pieces.)*
*Proof.* By 1.3(iii) the closing point is not in N_0, so by (R1) Z∘c is continuous and closed; it is absolutely continuous. Let b ≠ b' be points of c(x) with the same value of Z. By [L1] b' = ιb. If b = ψ_t x, b' = ψ_{t_2}x, then ιψ_{t+h}x = ψ_{t_2-h}x for all h, so ε(ψ_{t_2-h}x) = -ε(ψ_{t+h}x), which is impossible, since for h between 0 and t_2-t both points lie in the ψ-piece. The same for two points of the φ-piece. If b = ψ_t x and b' = φ_s x = ιψ_t x = ψ_{-t}ιx, then b' lies on the row of x and on the column of ιx, so b' ∉ N_0, b = ιb' ∉ N_0, and (R2) gives ε(b') = 1 = ε(b), against ε∘ι = -ε. So Z∘c is injective.
Let y be typical for x and Z(φ_u y) ∈ γ_x. By [L1] φ_u y ∈ c(x)∪ιc(x). Points of the rows of x and ιx do not occur for a.e. y, by 1.3(ii). If φ_u y = ιψ_t x = ψ_{-t}ιx, then this point is not in N_0 by Lemma 1.2 (for ιx), so by (R2) ε(φ_u y) = -ε(ψ_t x) = -1, and ε = -1 on the row of y near this time. ∎

**Lemma 1.5 (sides).** *Let c(x), γ_x be as in Lemma 1.4; orient γ_x from Z(x) along the ψ-piece to Z(ψ_{t'}x) and back along the φ-piece. Let D_l be the component of S²∖γ_x with the larger index of γ_x, D_r the other one (index in any chart ℂ of S² that contains γ_x; another chart adds a constant). For a.e. y: whenever the row of y meets ψ_{[0,t']}x, it passes there from D_l to D_r. Whenever the column of y meets the φ-piece of c(x), it passes from D_l to D_r if a' > 0, and from D_r to D_l if a' < 0.*
*Proof.* By Jordan's theorem the index has two values, which differ by 1. Let the row of y meet the ψ-piece in p = ψ_t x = φ_u y. For a.e. y, 0 < t < t' and p ∉ N_0. By (R1), γ_x has at p the derivative iv, p is a Lebesgue point of γ_x', and the row of y has the derivative v; γ_x passes through z_0 = Z(p) only once. So for small h > 0 the points β_± = Z(φ_{u±h}y) = z_0±hv+o(h) have distances >= ch from γ_x, and with γ = γ_x(t+τ)
 ind(β_+)-ind(β_-) = (1/2πi)∫γ'(β_+-β_-)/((γ-β_+)(γ-β_-))dτ.
The part |τ| >= κ is O(h). For |τ| < κ the kernel is <= Ch/(|τ|+h)², so by the Lebesgue point property γ' may be replaced by iv, then γ by z_0+ivτ and β_± by z_0±hv, with errors that tend to 0 for h → 0, κ → 0. The limit is (1/2πi)∫_ℝ iv·2v/((ivτ'-v)(ivτ'+v))dτ' = (1/2πi)∫_ℝ -2i/(1+τ'²)dτ' = -1. The φ-piece is traversed in the direction -sgn(a')v, and a column crosses it in the direction iv; the same computation gives the change -sgn(a'). ∎

## 2. Proof of Lemma 10

Let A be a forward end (for backward ends replace φ_s by φ_{-s}; see the end of 2.3).

**2.1. Half-orbits.** B_n := φ_nA∖φ_{n+1}A = φ_nB_0, so A = ⊔_{n>=0}B_n, μ(B_n) = t_0. A consists of half-orbits; each of them meets B_0 in an interval of length 1, and flux(Y) = μ(Y∩B_0) for a union Y of half-orbits.
(2.1) *If every half-orbit in Y contains an interval of length 1 that lies in E ⊂ A, then flux(Y) <= μ(E):* ∫_{B_0}∫_{-1}^∞1_E(φ_u y)du dμ(y) = ∫_E|{u >= -1 : φ_{-u}p ∈ B_0}|dμ(p) <= μ(E), and the inner integral on the left is >= 1 for y ∈ Y∩B_0.
With E = φ_{(0,1)}({ψ_t x : t ∈ B}∩A) and 1.3(i): 
(2.2) *for a.e. x and every B, the half-orbits of A that meet {ψ_t x : t ∈ B} in a point of A have a flux <= |B|.*

**2.2. Good loops.** *For every n outside of a finite set there is a set B'_n ⊂ B_n with μ(B_n∖B'_n) → 0 and numbers δ_n, ℓ_n → 0, S_n → ∞ such that every x ∈ B'_n is typical and*
(G1) *x has a δ_n-loop c(x), with t', a';* (G2) *γ_x = Z(c(x)) has a length <= ℓ_n (in S²);* (G3) |{t ∈ [0,t_0+1] : ψ_t x ∈ A∖φ_{S_n}A}| <= δ_n.
*Proof.* (G1) is the definition of an end. (G2): for x ∈ A let q(x) = ∫_0^{t_0+1}|Z_ψ(ψ_t x)|²dt+∫_{|s|<=|a_0|+1}|Z_φ(φ_s x)|²ds. As the flows preserve μ, Σ_n∫_{B_n}q dμ <= C∫_M|Z_φ|²dμ <= 8πC by (E2). So ∫_{B_n}q dμ → 0, and the square of the length of γ_x is <= C q(x). (G3): for fixed S ∈ ℕ, Σ_n∫_{B_n}|{t ∈ [0,t_0+1] : ψ_t x ∈ A∖φ_SA}|dμ(x) <= (t_0+1)μ(A∖φ_SA) = (t_0+1)St_0, so the n-th term tends to 0; let S = S_n → ∞ slowly. ∎
For x ∈ B'_n, γ_x is a Jordan curve (Lemma 1.4). It lies in a closed cap of radius ℓ_n; let I_x be the component of S²∖γ_x that lies in this cap (the *inside*), and O_x the other one.

**2.3. Crossing the loop.** *There is n_1 such that for n >= n_1 and x ∈ B'_n all y ∈ B_0, but a set of measure ε_n → 0 (ε_n does not depend on x), have the property: there is u_x(y) >= S_n-1 with*
(2.3) Z(φ_u y) ∈ O_x for 0 <= u < u_x(y), Z(φ_u y) ∈ I_x for u > u_x(y). *Moreover I_x = D_r.*
*Proof.* By (G1) all half-orbits of A but a flux δ_n meet ψ_{[0,t']}x exactly once; let u_x(y) be this time. By (2.2) and (G3) this happens in a point of φ_{S_n}A but for a flux δ_n; then u_x(y) >= S_n-1 > 0. Half-orbits of A lie in M_+, so by Lemma 1.4, for a.e. y, Z(φ_u y) ∉ γ_x for all other times u >= 0. By Lemma 1.5 Z(φ_u y) lies in D_l for 0 <= u < u_x(y) and in D_r for u > u_x(y). If D_l = I_x, then Z(y) ∈ I_x for all these y, a subset of B_0 of measure >= t_0-2δ_n, and (E2) gives ∫|Z_φ|²dμ <= 2·area(I_x) <= Cℓ_n² over this subset. But Z_φ ≠ 0 a.e. ([L1]) and μ(B_0) < ∞, so the integral of |Z_φ|² over subsets of B_0 of measure >= t_0/2 is bounded below by a positive number. So D_l = O_x, D_r = I_x for large n. ∎

**2.4. The end point.** Choose a sequence n(i) → ∞ with Σε_{n(i)} < ∞ and points x_i ∈ B'_{n(i)}. By the Borel–Cantelli lemma a.e. y ∈ B_0 satisfies (2.3) for x = x_i and all i >= i(y). So Z(φ_u y) lies for u > u_{x_i}(y) in I_{x_i}, whose diameter is <= 2ℓ_{n(i)} → 0. Hence Z(φ_u y) converges for u → ∞. For two such points y, y' the limits lie in the closure of the same set I_{x_i} for all large i; so they are equal. Call the limit x_A. A.e. x ∈ A lies on the half-orbit of such a y. This proves the first claim of Lemma 10. *We also note:*
(2.4) *after a null set has been removed from B'_n, for all n >= n_1 (n_1 larger) and x ∈ B'_n: x_A ∈ I_x ⊂ B(x_A,2ℓ_n), and I_x = D_r.*
Indeed, x_A ∉ γ_x for a.e. x by 1.0, and x_A lies in the closure I_x∪γ_x by (2.3), since ε_n < t_0.
*Backward ends:* in the proof the half-orbits are run through in the direction of decreasing time, so they pass from D_r to D_l. Everything else is the same, and (2.4) holds with I_x = D_l.

**2.5. Disjoint ends have different end points.** Let A, Ã be disjoint ends, of any type, with fluxes t_0, t̃_0, and suppose x_A = x_Ã =: x_*. Let x ∈ B'_n be a good point for A, with the loop c(x), and n → ∞. By (2.4) x_* ∈ I_x ⊂ B(x_*,2ℓ_n). Let B̃_0 be the set B_0 for Ã. For a.e. y ∈ B̃_0 we have Z(y) ≠ x_*, so Z(y) ∉ I_x∪γ_x for n >= n(y), while Z(φ_{±u}y) → x_* for u → ∞ (+ for a forward, - for a backward end). So the half-orbit of y meets γ_x. As it lies in M_+, Lemma 1.4 shows that it meets ψ_{[0,t']}x, in a point of Ã. So the half-orbits of Ã that meet {ψ_t x : t ∈ [0,t'], ψ_t x ∈ Ã} have a flux >= t̃_0-o(1), and by (2.2) for Ã the set B̃ = {t ∈ [0,t'] : ψ_t x ∈ Ã} has |B̃| >= t̃_0-o(1). In the same way (G1) and (2.2) give |B| >= t_0-δ_n for B = {t ∈ [0,t'] : ψ_t x ∈ A}. As A∩Ã is a null set, |B∩B̃| = 0 for typical x. So t_0+t̃_0-o(1) <= t' <= t_0+δ_n, and t̃_0 <= o(1): a contradiction. **Lemma 10 is proved.** ∎

## 3. Proof of Claim (a): the measure ν

**3.0. Notation.** By 1.0 almost no orbit meets ∞, so Z is an embedding in ℂ. By Lemma 10 the end points x_j are different. a.e. orbit meets no x_j (J is countable). B_k := M_+∩A^k. N_0 contains the exceptional points in (R2) for ε, all 1_{A^k} and all 1_{A_j}. For k large Var_φ(1_{A^k})+Var_ψ(1_{A^k}) <= ΣC_j+1. *Product rule at a jump:* with g^∓ the values before and after,
(3.1) (fg)^+-(fg)^- = (f^+-f^-)g^-+f^+(g^+-g^-).
*Zero total:* if G is bounded, vanishes outside of a set of finite measure, and is along a.e. row piecewise constant with an integrable number of jumps in (0,1], then
(3.2) ∫_MΣ_{0<s<=1}[jump of G(φ_·x) at s]dμ(x) = ∫_M(G(φ_1x)-G(x))dμ = 0; the same for ψ.
*Integration by parts:* for f ∈ C^1(S²), ∫_{B_k}(f∘Z)_φdμ = -D_φ1_{B_k}(f∘Z), and the same for ψ. (Integrate 1_{B_k}·f∘Z along the row over (0,1], then over M; μ(B_k) < ∞, and (f∘Z)_φ ∈ L¹(B_k), since |(f∘Z)_φ| <= C|Z_φ| in the metric of S² and ∫|Z_φ|²dμ < ∞.)

**3.1. The cut-off functions.** By [L1] Z is injective on X up to a null set, and Z_φ∘ι = -Z_φ. So F(Z(x)) := ε(x)/Z_φ(x), F := 0 off Z(M), and F_k(Z(x)) := 1_{A^k}(x)F(Z(x)) are well defined a.e. in ℂ. As M is the disjoint union of M_+ and ιM_+, the area formula in [L1] gives for ι-invariant g >= 0
(3.3) ∫_{M_+}g|Z_φ|²dμ = ∫_{Z(M)}g(Z^{-1}(z))dA(z).
Let ν_k be the finite complex measure ∫f dν_k = (1/2π)(D_φ+iD_ψ)1_{B_k}(f∘Z) on S²; ν_k({∞}) = 0, and ‖ν_k‖ <= C for all k. *Claim: F_k = 𝒞ν_k a.e. in ℂ* (𝒞 = Cauchy transform).
(i) By (3.3) and the Cauchy–Schwarz inequality ∫_ℂ|F_k|(1+|z|²)^{-1}dA = ∫_{B_k}|Z_φ|(1+|Z|²)^{-1}dμ <= μ(B_k)^{1/2}(∫_M|Z_φ|²(1+|Z|²)^{-2}dμ)^{1/2} < ∞.
(ii) For f ∈ C_c^∞(ℂ), Z_ψ = iZ_φ gives (f∘Z)_φ+i(f∘Z)_ψ = 2(∂̄f)(Z)·conj(Z_φ). So by (3.3), as ε = 1 on M_+,
 ∫F_k∂̄f dA = ∫_{B_k}(∂̄f)(Z)conj(Z_φ)dμ = ½∫_{B_k}[(f∘Z)_φ+i(f∘Z)_ψ]dμ = -½(D_φ+iD_ψ)1_{B_k}(f∘Z) = -π∫f dν_k,
that is, ∂̄F_k = πν_k.
(iii) So g := F_k-𝒞ν_k is an entire function. ∫_ℂ|𝒞ν_k|(1+|z|²)^{-1}dA < ∞, since sup_w∫|z-w|^{-1}(1+|z|²)^{-1}dA(z) < ∞. The mean value property on {R < |z-z_0| < 2R} gives |g(z_0)| <= C∫_{|z|>R/2}|g|(1+|z|²)^{-1}dA → 0 for R → ∞. So g = 0. ∎

**3.2. The limit k → ∞.** Let ∫f dν_c := (1/2π)(D_φ+iD_ψ)1_{M_+}(f∘Z), a finite complex measure on S², since Var_φ(ε), Var_ψ(ε) < ∞. *ν_c has no atoms, and ν_c({∞}) = 0,* because almost no orbit meets a given point.
By (3.1) with f = 1_{M_+}, g = 1_{A^k} we have ν_k = ν_k'+ν_k'', where ν_k' comes from the jumps of 1_{M_+} with the weight 1_{A^k}(before the jump), and ν_k'' from the jumps of 1_{A^k} with the weight 1_{M_+}(after the jump).

*(a) ν_k' → ν_c in total variation.* Let n(x) be the number of the jumps of ε(φ_·x) in (-1,1]; n ∈ L¹(μ). It is enough to show that ∫_MΣ_{s∈(0,1]}1[ε jumps at s, 1_{A^k}(φ_{s'}x) = 0 for s' < s near s]dμ → 0 (ψ is treated in the same way). For such a pair (x,s) and h ∈ (0,1) either 1_{A^k}(φ_{s'}x) = 0 for a.e. s' ∈ (s-h,s), or 1_{A^k} jumps along the row at some s' ∈ (s-h,s) ⊂ (-1,1].
- First alternative: these pairs contribute at most ∫_MΣ_s h^{-1}∫_{s-h}^s(1-1_{A^k}(φ_{s'}x))ds'dμ → 0, by dominated convergence (n ∈ L¹, 1_{A^k} → 1 a.e.).
- Second alternative: the contribution is at most ∫_{Q_k}n dμ, Q_k = {x : 1_{A^k} jumps along the row in (-1,1]}. By (N_e) Q_k ⊂ Q_k^0∪∪_jQ_k^j, according to the part to which the jump belongs. By Chebyshev's inequality μ(Q_k^0) → 0 (the rest) and μ(∪_{j>j_0}Q_k^j) <= 2Σ_{j>j_0}C_j; so ∫n dμ over these sets is small for large j_0, k (absolute continuity of the integral). For j <= j_0 a point x ∈ Q_k^j has Z(φ_{s'}x) ∈ V_{k,j} for some s' ∈ [-1,1]. For a.e. x the compact curve Z(φ_{[-1,1]}x) does not contain x_j, so x ∉ Q_k^j for large k, and ∫_{Q_k^j}n dμ → 0 by dominated convergence. ∎

*(b) ν_k''.* Let c_{k,j} be the total mass of the part j of ν_k''; |c_{k,j}| <= C_j. For a subsequence c_{k,j} → c_j for every j ∈ J, |c_j| <= C_j. The part j lives on V_{k,j}, whose diameter tends to 0, and has a variation <= C_j; the rest tends to 0 in variation. As ΣC_j < ∞, with ν̂ := ν_c+Σ_{j∈J}c_jδ_{x_j} we get
(3.4) ∫f dν_k → ∫f dν̂ for f ∈ C(S²), *and also* ν_k(I) → ν̂(I) for every open set I ⊂ S² with x_j ∉ ∂I for all j
(for the second claim: for large k V_{k,j} is contained in I or disjoint from I; for ν_k' use (a)).

*(c) Formula (0.1).* Let ν := ν̂ restricted to ℂ, a finite measure. For f ∈ C_c(ℂ) the function w ↦ ∫f(z)(z-w)^{-1}dA(z) is continuous on S², with the value 0 at ∞. So by (3.4) ∫f 𝒞ν_kdA → ∫f 𝒞ν dA. The functions F_k = 𝒞ν_k are bounded in L^{3/2}(B(0,R)) for every R. They converge a.e. to F: the image under Z of the null set where 1_{A^k} does not tend to 1 has area 0, by (3.3). By Vitali's theorem F_k → F in L¹(B(0,R)). Hence **𝒞ν = F a.e. in ℂ**, that is 𝒞ν = 0 a.e. off Z(M), and 𝒞ν(Z(x)) = ε(x)/Z_φ(x) for a.e. x ∈ M (the preimage of a set of area 0 is a null set, by (E2) and Z_φ ≠ 0 a.e.). This is (0.1).

*(d) Total mass.* (3.2) for G = 1_{B_k} gives ν_k(S²) = 0, so ν̂(S²) = 0 by (3.4) with f = 1. Hence ν(ℂ) = -c_j if x_j = ∞ for some (one) j, and ν(ℂ) = 0 if ∞ is not one of the x_j.

**3.3. The masses: c_j = m_j.** Fix j, let A = A_j be a forward end, and let x ∈ B'_n be a good point for A as in 2.2–2.4, typical also with respect to the countably many points x_i and sets A^k. Let c(x), γ_x, t', a' be as there, I := I_x ∋ x_j. No x_i lies on γ_x = ∂I. Consider
 G_k := 1_{M_+}·1_{A^k}·1_I(Z) = 1_{B_k}·1_I(Z), supported in B_k, μ(B_k) < ∞.
*Jumps along rows.* By Lemma 1.4 and 1.3(i), along a.e. row 1_I(Z) is piecewise constant with an integrable number of jumps in (0,1], and in M_+ it can jump only at crossings with ψ_{[0,t']}x. By 1.3(i) these crossings are regular; so by (R2) neither 1_{M_+} nor 1_{A^k} jumps there, and they have there the values 1 and 1_{A^k}(ψ_t x). By Lemma 1.5 and I = D_r (2.4) the jump of 1_I(Z) is +1 at each of them. All other jumps of G_k are the jumps of 1_{B_k} at points with Z ∈ I (Z is not on γ_x there, for a.e. row). So (3.2) and 1.3(i) with G(t) = 1_{A^k}(ψ_t x) give
(3.5) 0 = ∫_0^{t'}1_{A^k}(ψ_t x)dt+D_φ1_{B_k}(1_I∘Z).
*Jumps along columns.* In M_+ they occur at the crossings with the φ-piece {φ_s x : s between 0 and a'}, and by Lemma 1.5 the jump of 1_I(Z) is sgn(a'). So
(3.6) 0 = sgn(a')∫_{s between 0 and a'}1_{A^k}(φ_s x)|ds|+D_ψ1_{B_k}(1_I∘Z).
For typical x, 1_{A^k}(ψ_t x) → 1 for a.e. t and 1_{A^k}(φ_s x) → 1 for a.e. s. Let k → ∞ along the subsequence of 3.2(b). Then (D_φ+iD_ψ)1_{B_k}(1_I∘Z) → -(t'+ia'), while the left side is 2πν_k(I) → 2πν̂(I) by (3.4). So
(3.7) ν̂(I_x) = -(t'+ia')/2π.
Now let n → ∞, x ∈ B'_n. By (2.4) x_j ∈ I_x ⊂ B(x_j,2ℓ_n), so ν̂(I_x) → ν̂({x_j}) = c_j; here ν_c has no atoms, and x_i ≠ x_j for i ≠ j by Lemma 10. And t' → t_0, a' → a_0. Hence c_j = -(t_0+ia_0)/2π = m_j.
*Backward ends:* I = D_l by (2.4), so the jumps have the opposite signs, ν̂(I_x) = (t'+ia')/2π, and c_j = (t_0+ia_0)/2π = m_j. ∎

**3.4. Conclusion.** So ν = ν_c+Σ_{x_j≠∞}m_jδ_{x_j}; ν_c has no atoms; ν(ℂ) = -m_j if x_j = ∞, and ν(ℂ) = 0 if ∞ is not one of the x_j (3.2(d)). *Off its atoms ν is a solution:* let D be the countable set of the x_j ≠ ∞. As Re m_j = ∓t_0/2π ≠ 0, D is exactly the set of the atoms of ν. For bounded f with f = 0 on D, ∫f dν = ∫f dν_c = (1/2π)(D_φ+iD_ψ)1_{M_+}(f∘Z). F = 𝒞ν satisfies (0.1). So [L2] gives C(ν) = 0 at |ν|-a.e. point outside of D, that is, at |ν|-a.e. point z with ν({z}) = 0.
*(0.2):* ν is a solution if and only if C(ν) = 0 also at every atom, i.e. at every x_j ≠ ∞. By definition C_rν(x_j) = ∫_{|w-x_j|>r}dν(w)/(x_j-w), so this is (0.2). **Claim (a) is proved.** ∎

## 4. Self-check

**Quoted.** [L1] (Lemma 1.2(d), 1.4, 2.3, 3.1) and [L2] (3.4, once). [B] and [Q] are not used. Standard facts: Jordan's curve theorem, Vitali's convergence theorem, Lebesgue points, Fubini. (P) and (N) are not used. Lemma 1.1 and parts (a), (b) of the proof of Lemma 1.2 are taken from my report on B1 (md5 65b95c5a…) and are written out again here; parts (c), (d) are new and replace (P).

**Conventions that a reader should accept.** (a) M is standard Borel, the flows are Borel after a change on an invariant null set, the data in (S) can be chosen measurably in x. (b) "Preserve the measure" in (S2) includes that images of null sets are null sets. (c) "Meet" in Definition 5 means actual intersection of the orbits in M. (d) "c(x) in M_+" is used only in the weak sense ε = 1 at a.e. parameter; if it is meant for every point of c(x), Lemma 1.4 becomes simpler and nothing else changes.

**Signs, checked by hand in the model F = m/z.** φ_s z = ze^{s/m}, ψ_t z = ze^{it/m}. For m = -(t_0+ia_0)/2π, (it_0-a_0)/m = -2πi, so ψ_{t_0}z = φ_{a_0}z, and the loop has the index -1 at 0: the end 0 lies on the right side, as in (2.4). For t_0 > 0 the orbits of φ tend to 0 for s → +∞ (forward end). At ∞ the same orbits form a backward end with the residue (t_0+ia_0)/2π = -m, and ν = mδ_0 has ν(ℂ) = m = -(residue at ∞), as in 3.2(d).

**Where each hypothesis enters.** (S3): Lemma 1.2 (without it, exceptional crossings can carry flux). (E1), Z_φ ≠ 0: Lemma 1.2(d) and Lemma 1.5. (E2): short loops 2.2 and the choice of the side 2.3. Disjointness of the ends: 2.5, and through x_i ≠ x_j in 3.3. ΣC_j < ∞: finiteness of ν and dominated convergence in 3.2(a), (b). Finite variation of ε: ν_c is finite and 3.2(a).

**Order of the limits.** In 1.2: first r → 0 for fixed r_1 (with τ_0(r_1) and r' fixed), then r' → 0, then r_1 → 0. In 3.3: x fixed, k → ∞ along one subsequence that does not depend on j and x, then x → end.

**Points to attack.** Lemma 1.2(c) (the sets B_1 and the measure preserving map (s',t) ↦ (s_1,t_1)); 1.3(iii); 2.3 (uniformity in x ∈ B'_n); 3.2(a), second alternative. So far only I have checked the text.

**Finished:** 30 December 2026, 01:02 PM PT (started 12:42 PM PT).

