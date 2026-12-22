Curated by Paata Ivanisvili

# Second check of Proposition B (by-product for N133), `audit_hostile_A.md`, Section 7

Object: `targets/hadamard-log-power/audit_hostile_A.md`, md5 f0f828fcd9bb981be9ab42e71f088a41, lines 107–116. Work: 22 December 2026, 01:17 to 02:02 PT.

## Verdict: Proposition B with (i) and (ii) is VALID. No correction in the statement or in the proof.

| Question | Answer |
|---|---|
| 1. Own proof of (i) from the statement | Found and written down before the printed proof was read (Section 1). It gives the general formula and (ii) as well, with N(ν_j/2) in place of N(ν_j/4). |
| 1. Printed proof | Every step holds, with the constants as printed (Section 2). Really needed: more than N(\|E'\|) shifts, c_0·n ≤ 1/16, \|E'\| ≥ c\|E\|. |
| 2. What is new | The bound with the logarithm, (CR/μ)^{(CR/μ)²}, is **in print since 2003** (O. Kovrizhkin, J. Math. Anal. Appl. 288, Lemma 1); our records had it only as bookkeeping of Nazarov's proof. New as far as I can tell: no logarithm in (i), no ε in (ii). |
| 2. β* ∈ [1,2] | Unchanged. β* is an infimum; now β = 2 itself is admissible. |
| 3. Uniform in Λ? | Yes: Λ enters only through R(Λ) (and K). B_2 sets: log C ≤ C/\|E\|² for all E. Arcs: the true order is R/\|E\| (Section 4). |
| 3. Further gain through N(ν)? | No: 1/ν is the exact order for the Erdős–Turán B_2 sets on arcs. |
| 3. Further gain elsewhere? | **Yes, for special classes** (Section 5): log C ≤ C(R/\|E\|)·log(2K) for unions of K arcs, and ≤ C(R/\|E\|)·log(2N) for every E if Λ lies in an interval of length N. This removes log(R/μ) from item (3) of the sheet. Complete proofs in Section 5; a second reader recomputed them line by line: VALID. **Not on the sheet**, because nobody has reconstructed them from the statement alone. |
| 4. Recorded | Sheet N133 with a complete proof, index entry, openness line, log, progress (list at the end). |

## Statement

**Statement.** Λ ⊂ ℤ, L²_Λ = {f ∈ L²(𝕋) : spec f ⊂ Λ}, C(E,Λ) is the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|², f ∈ L²_Λ, and R(Λ) = sup_{r≠0} card{(λ,λ') ∈ Λ² : λ−λ' = r}. A set E' with |E'| > 0 has at most N bad directions if there is a subspace V ⊂ L²_Λ, dim V ≤ N, with ∫_{E'}|g|² ≥ (|E'|/2)‖g‖² for all g ∈ L²_Λ, g ⊥ V.

**Proposition B.** If every E' has at most N(|E'|) bad directions, N non-increasing, then log C(E,Λ) ≤ CΣ_{j≥0, ν_j≤1}(N(ν_j/4) + log(2/ν_j))², ν_j = 2^j|E|. Hence (i) log C(E,Λ) ≤ CR(Λ)²/|E|² if 1 ≤ R(Λ) < ∞, and (ii) log C(E,Λ) ≤ C(p)R(Λ)²K⁴/|E|^{4/p} if moreover ‖g‖_p ≤ K‖g‖_2 for all g with spectrum in {λ−λ' : λ ≠ λ'}, p > 2.

## 1. Own proof (written down before the printed proof was read)

*What I had seen before:* the statement, and by accident the first line of the printed proof (n ≈ 2N(|E|/4) + 2log(2/|E|), c_0 = 1/(16n), the words δ_*, E_1, E_2, "as in Proposition 5.2"). The proof below is a different one. It gives N(ν_j/2) in place of N(ν_j/4).

Notation: functions and sets on 𝕋 = ℝ/ℤ are extended 1-periodically; ‖·‖ is the norm of L²(𝕋); C denotes absolute constants. The only black box is **Nazarov's lemma** (Algebra i Analiz 5 (1993), Theorem 1.5): if p(s) = Σ_{l≤m}c_le^{iα_ls} with real α_l, I is an interval and G ⊂ I, |G| > 0, then sup_I|p| ≤ (A|I|/|G|)^{m−1}sup_G|p|.
Applied to {s ∈ G : |p|² ≤ (2/|G|)∫_G|p|²} it gives

(1.1)  ∫_I|p|² ≤ (C_0|I|/|G|)^{2m}∫_G|p|².

### Lemma 1 (one window, arbitrary subsets)

Let f ∈ L²(𝕋), f ≠ 0, 0 < δ ≤ 4, n ≥ 1, κ ≥ 0, and suppose that for all s_0,…,s_n ∈ [0,δ] there is a ∈ ℂ^{n+1}, |a| = 1, with ‖Σa_kf(·+s_k)‖ ≤ κ. Let E ⊂ 𝕋, 0 < γ ≤ 1, Y = {y ∈ 𝕋 : |{s ∈ [0,δ] : y+s ∈ E}| ≥ γδ}. Then

    (1/δ)∫_Y∫_0^δ|f(y+s)|² ds dy ≤ (C/γ)^{Cn}(∫_E|f|² + κ²).

*Proof.* Let v_s = f(·+s) ∈ L²(𝕋), and let D_m(s_1,…,s_m) be the Gram determinant of v_{s_1},…,v_{s_m} (D_0 = 1). It is continuous.

*(a)* If s_0,…,s_n ∈ [0,δ], some |a_i| ≥ (n+1)^{−1/2}, so the distance of v_{s_i} from the span of the others is at most (n+1)^{1/2}κ, and D_{n+1}(s_0,…,s_n) ≤ (n+1)κ²·max_iD_n(s_0,…,ŝ_i,…,s_n). Let m ≤ n be maximal with D_m ≢ 0 on [0,δ]^m; m ≥ 1. If m < n, then D_{m+1} ≡ 0. So in all cases, for all points in [0,δ],

(1.2)  D_{m+1}(s_0,…,s_m) ≤ (n+1)κ²·max_iD_m(s_0,…,ŝ_i,…,s_m).

*(b)* Let G ⊂ [0,δ], |G| ≥ γ'δ, 1 ≤ l ≤ m+1, s_2,…,s_l fixed. Then

(1.3)  ∫_0^δD_l(s,s_2,…,s_l) ds ≤ (C_0/γ')^{2l}∫_GD_l(s,s_2,…,s_l) ds.

Indeed ⟨v_s,v_{s'}⟩ = Σ_λ|f̂(λ)|²e^{2πiλ(s−s')}, and by the Cauchy–Binet formula D_l(s_1,…,s_l) = (1/l!)Σ_{λ_1,…,λ_l}Π|f̂(λ_i)|²·|det(e^{2πiλ_is_k})|². As a function of s_1 every determinant is an exponential sum with at most l real frequencies; use (1.1) for each term.

*(c) Fixed nodes.* Let s* ∈ [0,δ]^m be a maximum point of D_m, W = span{v_{s*_k}}, w_1,…,w_m an orthonormal basis of W consisting of fixed linear combinations of the v_{s*_k}, and ρ(y) = Σ|w_i(y)|², so ∫_𝕋ρ = m. For s ∈ [0,δ] let Σ_kβ_k(s)v_{s*_k} be the projection of v_s to W and e*_s(y) = f(y+s) − Σβ_k(s)f(y+s*_k). By Cramer's rule and the Cauchy–Schwarz inequality for Gram determinants,
|β_k(s)|² ≤ D_m(s* with s*_k replaced by s)/D_m(s*) ≤ 1, and ‖e*_s‖² = D_{m+1}(s,s*)/D_m(s*) ≤ (n+1)κ² by (1.2). So η(y)² := (1/δ)∫_0^δ|e*_s(y)|² ds satisfies ∫_𝕋η² ≤ (n+1)κ².

*(d) Nodes that depend on y.* Let y ∈ Y, G_y = {s ∈ [0,δ] : y+s ∈ E}, i(y) = ∫_{G_y}|f(y+s)|² ds, and let G be the set of all s ∈ G_y with |f(y+s)|² ≤ 4i(y)/(γδ) and |e*_s(y)|² ≤ 4η(y)²/γ. Then |G| ≥ γδ/2. By (1.3), D_m does not vanish almost everywhere on G^m, so there is σ ∈ G^m with D_m(σ) ≥ ½sup_{G^m}D_m > 0. For s ∈ [0,δ] let Σ_jb_j(s)v_{σ_j} be the projection of v_s to the span of the v_{σ_j}, and e_s = v_s − Σ_jb_j(s)v_{σ_j}. As in (c), and by (1.3) and (1.2) (all points in G),

    ∫_0^δ|b_j(s)|² ds ≤ ∫_0^δD_m(σ with σ_j replaced by s) ds/D_m(σ) ≤ (2C_0/γ)^{2m}∫_GD_m(σ with σ_j replaced by s) ds/D_m(σ) ≤ 2δ(2C_0/γ)^{2m},
    ∫_0^δ‖e_s‖² ds = ∫_0^δD_{m+1}(s,σ) ds/D_m(σ) ≤ (2C_0/γ)^{2m+2}∫_GD_{m+1}(s,σ) ds/D_m(σ) ≤ 2δ(n+1)κ²(2C_0/γ)^{2m+2}.

*(e) Evaluation at y.* By the definition of e*, for every y and s

    f(y+s) = Σ_jb_j(s)f(y+σ_j) + u_s(y) + e*_s(y) − Σ_jb_j(s)e*_{σ_j}(y),   u_s = Σ_k[β_k(s) − Σ_jb_j(s)β_k(σ_j)]v_{s*_k} ∈ W.

Here u_s = e_s − e*_s + Σ_jb_j(s)e*_{σ_j}, so ‖u_s‖ ≤ ‖e_s‖ + (1+Σ_j|b_j(s)|)(n+1)^{1/2}κ, and |u_s(y)|² ≤ ‖u_s‖²ρ(y), because u_s ∈ W; this bound holds for every choice of σ. Since σ_j ∈ G, |f(y+σ_j)|² ≤ 4i(y)/(γδ) and |e*_{σ_j}(y)|² ≤ 4η(y)²/γ. We square, integrate over s ∈ [0,δ] and use (d):

    (1/δ)∫_0^δ|f(y+s)|² ds ≤ (C/γ)^{Cn}(i(y)/δ + κ²ρ(y) + η(y)²)   (y ∈ Y).

Finally we integrate over Y; ∫_𝕋i(y) dy = δ∫_E|f|², ∫ρ ≤ n, ∫η² ≤ (n+1)κ². (Only the last inequality is integrated, so σ need not depend measurably on y.) ∎

### Lemma 2 (one step)

Let E ⊂ 𝕋, 0 < |E| ≤ 1, f ∈ L²_Λ, f ≠ 0, I = ∫_E|f|², n = max(1,⌊N(|E|/2)⌋). Then either ‖f‖² ≤ (Cn/|E|)^{Cn}I, or there are an integer j ≥ 0 and a set E⁺ ⊃ E with

    |E⁺| ≥ |E|(1 + c2^j/((j+1)²n)),   ∫_{E⁺}|f|² ≤ exp(Cn(j+1) + C log(2n/|E|))·I,   2^j ≤ C(j+1)²n/|E|.

*Proof.* Let ω(s) = |E∖(E−s)|. This is continuous, ω(0) = 0 and ω(s+s') ≤ ω(s)+ω(s'). Let δ_* be the largest δ ∈ [0,1] with ω ≤ |E|/(16n) on [0,δ]. Then ω ≤ |E|/(4n) on [0,4δ_*]. For s_0,…,s_n ∈ [0,4δ_*] the set E' = ∩_k(E−s_k) has measure at least |E| − (n+1)|E|/(4n) ≥ |E|/2, so it has at most n bad directions, and there is a unit vector a such that
g = Σa_kf(·+s_k) ∈ L²_Λ is orthogonal to V_{E'}. Hence ‖g‖² ≤ (4/|E|)∫_{E'}|g|² ≤ (4/|E|)Σ_k∫_{E'}|f(x+s_k)|² dx ≤ κ² := 4(n+1)I/|E|. So Lemma 1 can be used for every δ ≤ 4δ_*.

*If δ_* = 1,* use Lemma 1 with δ = 1, γ = |E|, Y = 𝕋. This is the first alternative.

*If δ_* < 1,* then ω(δ_*) = |E|/(16n). Let B = {x ∈ E : x+δ_* ∉ E}, |B| = |E|/(16n), and α(x) = (1/(2δ_*))|{s ∈ [−δ_*,δ_*] : x+s ∈ E}|. For almost every x ∈ B we have α(x) > 0. Let B_j = {x ∈ B : 2^{−j−1} < α(x) ≤ 2^{−j}}. There is j with |B_j| ≥ c(j+1)^{−2}|B|. Let N_j be the union of the arcs (x−δ_*,x+δ_*), x ∈ B_j.
Let δ = 4δ_*, γ = 2^{−j−2}, and Y as in Lemma 1. If x ∈ B_j and y ∈ [x−2δ_*,x−δ_*], then [y,y+δ] ⊃ [x−δ_*,x+δ_*], and this interval contains E-mass > 2^{−j}δ_* = γδ; so y ∈ Y. If z ∈ [x−δ_*,x+δ_*], then z ∈ [y,y+δ] for all these y. So θ(z) := (1/δ)∫_0^δ1_Y(z−s) ds ≥ 1/4 on N_j ∪ (B_j+δ_*), and by Lemma 1

    ∫_{N_j∪(B_j+δ_*)}|f|² ≤ 4∫_𝕋θ|f|² = (4/δ)∫_Y∫_0^δ|f(y+s)|² ds dy ≤ (C2^j)^{Cn}(1+4(n+1)/|E|)I.

Let E⁺ = E ∪ N_j ∪ (B_j+δ_*). *Gain.* B_j+δ_* is disjoint from E, so |E⁺∖E| ≥ |B_j|; this suffices for j ≤ 1. Let j ≥ 2. If 2δ_* < 1, a compact part of N_j is covered by finitely many of the arcs, and in a minimal subcover no point lies in three arcs; hence |E∩N_j| ≤ 2^{−j}·2|N_j|. If 2δ_* ≥ 1, then N_j = 𝕋 (up to one point) and |E| ≤ 2δ_*α(x) ≤ 2^{1−j}. In both cases
|E∩N_j| ≤ 2^{1−j}|N_j| ≤ ½|N_j|. Since B_j ⊂ E∩N_j, it follows that |N_j| ≥ 2^{j−1}|B_j| and |N_j∖E| ≥ 2^{j−2}|B_j|. So |E⁺∖E| ≥ c2^j(j+1)^{−2}|E|/n, and 2^{j−1}|B_j| ≤ |N_j| ≤ 1 gives the bound for 2^j. ∎

### Conclusion

Start with E and apply Lemma 2 repeatedly. Let ν = ν_i, n_ν = max(1,N(ν/2)), and consider the steps that start from sets with measure in [ν,2ν). A step with index j multiplies the measure by at least 1+x_j, x_j = c2^j/((j+1)²n_ν), and costs (in log of the constant) at most K_j = Cn_ν(j+1) + C log(2n_ν/ν). For all steps in this range except the last one, 1+x_j < 2, and Σlog(1+x_j) ≤ log 2, so Σx_j ≤ 1. Their total cost is at most
max_jK_j/x_j ≤ C max_j(j+1)²2^{−j}n_ν[n_ν(j+1)+log(2n_ν/ν)] ≤ Cn_ν(n_ν+log(2n_ν/ν)). The last step costs at most Cn_ν(j+1)+C log(2n_ν/ν) with j ≤ C log(2n_ν/ν). Together at most C(N(ν/2)+log(2/ν))². The process stops, because every step multiplies the measure by a factor bounded away from 1 and the measure is at most 1; the final application of the first alternative costs Cn log(Cn/|E|), which is of the same order. Hence

    log C(E,Λ) ≤ CΣ_{i≥0, ν_i≤1}(N(ν_i/2) + log(2/ν_i))².                                   (1.4)

This is Proposition B, since N(ν/2) ≤ N(ν/4).

**(i)** The compression of multiplication by χ_{E'} to L²_Λ has the matrix (χ̂_{E'}(λ−λ')) in the basis of the exponentials, with diagonal |E'|. The Hilbert–Schmidt norm of the off-diagonal part satisfies Σ_{λ≠λ'}|χ̂_{E'}(λ−λ')|² ≤ R(Λ)Σ_{r≠0}|χ̂_{E'}(r)|² ≤ R(Λ)|E'|. So at most R(Λ)|E'|/(|E'|/2)² = 4R(Λ)/|E'| eigenvalues are smaller than |E'|/2, N(ν) = 4R(Λ)/ν, and (1.4) is at most
CΣ_i(R/ν_i + log(2/ν_i))² ≤ C(R²/|E|² + log³(2/|E|)) ≤ CR²/|E|².

**(ii)** Now only r ∈ D := {λ−λ' : λ ≠ λ'} occur, and Σ_{r∈D}|χ̂_{E'}(r)|² = sup|∫χ_{E'}g|² over g with spectrum in D (up to a reflection; D = −D) and ‖g‖_2 ≤ 1, hence ≤ K²|E'|^{2−2/p}. So N(ν) = 4RK²ν^{−2/p}, with RK² ≥ 1, and (1.4) is at most C(p)(R²K⁴|E|^{−4/p} + log³(2/|E|)) ≤ C(p)R²K⁴|E|^{−4/p}. ∎

All constants are absolute (in (ii) they depend on p only); Λ enters only through N.

## 1a. Shorter version of the own proof (the text on the sheet N133)

After reading the printed proof I replaced two parts of Section 1. This version is printed in full on the sheet N133 ("The power 2 without loss", Steps 1–4).
- *No density levels.* The added set U is the union of all arcs J with |J| ≤ δ and |J∩E| ≥ ½|J|, as in Proposition 5.2 of the paper. Let B = {x ∈ E : x+δ ∉ E}, |B| = |E|/(16n), and let A be the set of the x ∈ E for which the density of E in (x,x+s) falls below ¾ for some s < δ. Points of A give |U∖E| ≥ |A|/20 (Vitali), points x ∈ B∖A give x+δ ∈ U∖E. So |U∖E| ≥ |B|/21 = |E|/(336n).
- *Arcs of different lengths.* Lemma 1 is replaced by an estimate for a family of arcs of length ≤ δ that covers no point more than twice. The window of an arc of length l is [r,r+l], and one takes the mean over the position r ∈ [0,3δ]. So the two error terms are controlled by ∫ρ = m and by ‖e_s‖² ≤ (n+1)κ², without a maximal function.

The result is log C(E,Λ) ≤ CΣ_jN(ν_j/2)(N(ν_j/2) + log(2/ν_j)), slightly better than Proposition B.

The text on the sheet was recomputed line by line by a second reader (verdict of 22 December 2026, 02:01 PT): Steps 1–4 VALID, no gap; only changes of wording, all carried out. His numerical tests (evidence only): the inequality for one arc in Step 1 on 413 random examples, and |U∖E|/|B| on 2383 random sets (at least 2/3; the proof needs 1/21).

## 2. The printed proof, line by line

The paper is `paper/rademacher-fourier-exponent-two/main.tex`, md5 06a8f24b5fdd29a4c37ce44152befcec. It is used with Ω = one point, ζ_m = 1, b = 0, so X = L²_Λ.

| Step (lines 113 ff.) | Recomputed | What it needs |
|---|---|---|
| n = ⌈2N(\|E\|/4)+2log(2/\|E\|)⌉+8, c_0 = 1/(16n) ≤ 1/128 | clear, n ≥ 12 | – |
| δ_*, E_1, E_2 as in Prop. 5.2 | \|E_1\| ≥ ½\|E\|; if δ_* < 1 also \|E_2\| ≥ ½\|E\| | 0 < c_0 < 1 |
| ∫_{τ/2}^{τ}∫_{E_1}N_t ≤ c_0nτ\|E_1\| | each k = 1,…,n contributes (1/k)\|(x,x+kτ)∖E\| ≤ c_0τ, because nτ = δ_* | c_0n ≤ 1/16 gives τ\|E_1\|/16 |
| \|T\| ≥ 3τ/8 | ∫_{E_1}N_t > ½\|E_1\| on a set of t of measure at most τ/8; τ/2−τ/8 = 3τ/8 | exactly the hypothesis of Lemma 4.2 and Prop. 4.3 |
| N_t = 0 on half of E_1, \|E'\| ≥ \|E\|/4 | N_t is an integer, so {N_t ≥ 1} has measure at most ∫N_t | all n+1 shifts are used; the pigeonhole principle of Lemma 5.1 and the condition D·h(16c_0) ≤ 1/8 are not needed |
| a unit vector c with g = Σc_kf_{kt} ⊥ V | dim V ≤ N(\|E\|/4) ≤ n/2 < n+1 | n+1 > N(\|E\|/4); the factor 2 in n is not needed |
| ‖g‖² < e^{4n}I | ‖g‖² ≤ 2(n+1)I/\|E'\| ≤ 8(n+1)I/\|E\| ≤ 4(n+1)e^{(n−8)/2}I | log(2/\|E\|) ≤ n/2; this is the only use of the term 2log(2/\|E\|) |
| Prop. 4.3 (with Lemmas 4.1, 4.2) | proofs read again: they use n ≥ 1, \|T\| ≥ 3τ/8 and the relation (with "<") for every t ∈ T | nothing about D, c_0, E or the size of n |
| Lemma 4.5 | (a) with δ_* = nτ ≤ 1, factor e^{2πn}; (b) is Parseval's formula | – |
| Prop. 5.2, δ_* = 1 | \|E\| ≥ 1−c_0 ≥ ½, Lemma 2.2 with S = E | c_0 ≤ ½ |
| Prop. 5.2, δ_* < 1, set U | \|J_x∖E\| = c_0\|J_x\|; quarters: \|J'∖E\| ≤ 4c_0\|J'\| ≤ ¼\|J'\|; 0.75/1.4 > ½; Vitali: \|U∖E\| ≥ (c_0/5)\|E_2\| ≥ (c_0/10)\|E\| | c_0 ≤ 1/16 |
| Prop. 5.2, integral over U | arcs of length ≤ δ_*/2 inside windows of length δ_*, Lemma 2.2 with 2n+1 frequencies, double covering: factor e^{Cn} | nothing about c_0; "n ≤ CL" is used in the paper only to write e^{CL}, not here |
| Iteration | in [ν_j,2ν_j): n ≤ n_j, a factor ≥ 1+1/(160n_j) per step, so at most Cn_j steps, cost e^{Cn_j} each | N ≥ 1 absorbs the constants 8 and 9 |
| (i) | squared Hilbert–Schmidt norm ≤ R\|E'\|, so at most 4R/\|E'\| eigenvalues ≤ −\|E'\|/2; the sum is geometric; log³(2/\|E\|) ≤ C/\|E\|² | R ≥ 1 |
| (ii) | Σ_{r∈D}\|χ̂_{E'}(r)\|² ≤ K²\|E'\|^{2−2/p} by duality, D = −D; N(ν) = max(1,4RK²ν^{−2/p}) | R, K ≥ 1; C(p) ≤ Cp³ |

The statement "Definition 2.1 with N(|E'|) in place of D log(2/|E'|)" is used for the sets E' only, with |E'| ≥ |E|/4, as it should be.

## 3. Comparison with the sheet and with `paper/zygmund-exponent`

**On record in the project.** Theorem 3.6 of Nazarov (1993) with 2+ε; exp{B'R²μ^{−2}log(BR/μ)} as bookkeeping of his proof (`targets/zygmund-exponent/constructor_A.md`, l. 64; `paper/zygmund-exponent/main.tex`, l. 148, 441, 676 with α = 1).

**In the literature (missed so far).** O. Kovrizhkin, *A version of the uncertainty principle for functions with lacunary Fourier transforms*, J. Math. Anal. Appl. 288 (2003), no. 2, 606–633, Lemma 1: if |λ_k−λ_l−(λ_{k'}−λ_{l'})| ≤ 1 for at most N pairs (k',l'), for every k ≠ l, then ∫_E|g|² ≥ (CN/|E|)^{−(CN/|E|)²}∫_I|g|² for E ⊂ I, |I| = 1, g = Σc_ke^{2πiλ_kx}, λ_k real. He sketches the changes in Nazarov's proof. The bound is also quoted in the zbMATH review (zbMATH DE number 2032930). So the exponent 2 with a logarithm in place of ε has been in print since 2003. Two of our reports need a correction:
- `targets/zygmund-exponent/audit_hostile.md`, l. 240–244: "None tracks the exponent of μ(E)", with the arXiv paper math/0212129 taken for the journal article. They are two different texts; the arXiv text has no explicit constant.
- `targets/hadamard-log-power/audit_hostile_A.md`, l. 85: the constant quoted there, exp(−(ln CN)N²(C/|E|)^{C(m+1)}), is that of Theorem 4 of the thesis (polynomial coefficients); Lemma 1 of the journal article is better.

**New as far as I can tell.** (i) without the logarithm, with an absolute constant times R², so β = 2 is admissible in the definition of β*; (ii) with 4/p in place of 4/p+ε (Nazarov 1995, Theorem 2; Sartori 2023, Theorem 4.3). Consequence for ‖f‖ = 1: |{|f| < e^{−t}}| ≤ CR(Λ)t^{−1/2}, that is, log(1+1/|f|) ∈ weak L^{1/2}, the endpoint of Corollary 3.7; in case (ii) the exponent is −p/4. Searches: works that cite Kovrizhkin 2003 (eight in Semantic Scholar; only Saucedo–Tikhonov 2026 is related, and it has no rate), three web searches on quantitative forms of Zygmund's theorem. Nothing better was found.

**β\*.** The statement "β* ∈ [1,2]" is not changed, and the sentence of the author ("the question whether β* < 2 is untouched") is right.

## 4. Uniformity, B_2 sets, arcs

- *Uniformity.* Both proofs use Λ only through the function N(ν), and N(ν) = 4R/ν depends on R only. For B_2 sets (R = 1): log C(E,Λ) ≤ C/|E|² for every measurable E, with one absolute C. The dependence R² is not claimed to be sharp.
- *Arcs.* Here Proposition B is not sharp: the exponent is 1, log C(E,Λ) ≤ CR/|E|. This is classical up to the dependence on R (Mandelbrojt's theorem), and it follows from Step 1 on the sheet with windows of length |E|/2, see Proposition 1(a) below with K = 1. The Erdős–Turán sets S_p show that the order 1/|E| is right for R = 1 (sheet, item (5)).
- *Exact number of bad directions.* For S_p and arcs of length ν = 1/(12πep) at least 1/(24πeν) eigenvalues are ≤ ν/4 (sheet, item (5)). So every subspace V as in the hypothesis has dimension at least c/ν: N(ν) ≍ 1/ν is the exact order, already for R = 1. Replacing 4R/ν by the exact number can change only the constant. The loss is in the number ≍ n of steps that are needed to double the measure; it comes from c_0 ≍ 1/n, that is, from the wish that all n+1 shifts of a point stay in E. With a constant c_0 one gets only a set E' of measure e^{−cn}|E| (pigeonhole principle), and N(|E'|) is then exponentially large. This works only for logarithmic N (Proposition 2 below).
- *Numerical test (evidence only).* C(E,Λ) = 1/(smallest eigenvalue of (χ̂_E(λ−λ'))). For S_p = {2pk + (k² mod p)}, p = 5, 7, 11, 13, 17, and arcs of length 0.02 to 0.5 (150 digits): |E|·log C lies between 0.18 and 0.44, and |E|²·log C ≤ 0.21. For S_7, S_13, S_23, |E| between 0.2 and 0.6 and sets E (unions of cells of length 2^{−15}) found by alternating minimization over f and E from six starting sets: |E|²·log C ≤ 0.58, with nearly the same values for the three spectra; at |E| = 0.2 log C = 4.5, against 1.8 on arcs. For Λ = {0,…,12} (R = 12), |E| ≥ 0.3, and for a set with R = 7 the quotient |E|²·log C/R² is at most 0.04. No conflict with (i), and no trend with p.

## 5. Further gain for special classes (not recorded on the sheet)

Found while I answered question 3. A second reader recomputed both proofs line by line (verdict of 22 December 2026, 02:01 PT): VALID, no gap; his suggestions on wording are carried out here. Nobody has reconstructed the propositions from the statements alone, so they are not recorded on the sheet. "Step 1, 2, 4" are the steps of the proof on the sheet N133.

**Proposition 1.**
(a) If E is a union of at most K arcs, |E| > 0, then log C(E,Λ) ≤ C·(R/|E|)·log(2K).
(b) If Λ lies in an interval of length N ≥ 1, then log C(E,Λ) ≤ C·(R/|E|)·log(2N) for every measurable E, |E| > 0.

*Proof.* (a) We add the end points of the arcs to E and assume E ≠ 𝕋. Let ℓ_0 = |E|/(2K), and let F_0 be the union of the components of E of length at least ℓ_0. Then |F_0| ≥ |E|/2 and C(E,Λ) ≤ C(F_0,Λ).
*One step.* Let F ≠ 𝕋 be a finite union of disjoint closed arcs of length at least ℓ, 0 < ℓ < 1. Let f ∈ L²_Λ, f ≠ 0, I = ∫_F|f|², n = ⌊8R/|F|⌋ (so n ≥ 8). For s_0,…,s_n ∈ [0,ℓ/2] the set E' = ∩_k(F − s_k) contains [a, b−ℓ/2] for every component [a,b] of F, so |E'| ≥ |F|/2. By Step 4 it has a subspace V with dim V ≤ 4R/|E'| ≤ 8R/|F|, hence dim V ≤ n, and as in Step 2 there is a unit vector (α_0,…,α_n) with ‖Σα_kv_{s_k}‖² ≤ κ² := 4(n+1)I/|F|. So the hypothesis of Step 1 holds with δ = ℓ/8. For every end point of every component take the arc of length ℓ/8 with this midpoint. At least half of it lies in F. No point lies in three of these arcs: otherwise three end points would lie on an arc of length ℓ/8, but one of the two intervals between the middle one and its neighbours is a whole component of F, of length at least ℓ. By Step 1, and because 1/|F| ≤ n+1,

    ∫_{F⁺}|f|² ≤ I + C^n(I + κ²) ≤ C^n I,   F⁺ = {x : dist(x,F) ≤ ℓ/16}.

F⁺ is 𝕋 or a finite union of disjoint closed arcs of length at least (9/8)ℓ.
*Iteration.* F_{i+1} = F_i⁺, ℓ_i = (9/8)^iℓ_0. As long as F_i ≠ 𝕋, |F_i| ≥ max(|E|/2, ℓ_i), so F_i = 𝕋 for some i. Therefore

    log C(E,Λ) ≤ C Σ_{i: F_i ≠ 𝕋} R/|F_i| ≤ (C R/|E|) Σ_{i≥0} min(1, K(8/9)^i) ≤ (C R/|E|) log(2K).

(b) After multiplication by an exponential the spectrum lies in [0,N], so |f|² is a trigonometric polynomial of degree at most N. If it is constant, then ‖f‖² = |E|^{−1}∫_E|f|², and log(1/|E|) ≤ R/|E|. Otherwise all its level sets are finite, so there is c such that F = {|f|² ≤ c} has measure |E|, and then ∫_F|f|² ≤ ∫_E|f|². As |f|² − c has at most 2N zeros (with multiplicity), F is a union of at most N arcs and finitely many points. Use (a) for F. ∎

**Proposition 2.** Let D ≥ 1, and suppose that for every E' with |E'| > 0 there is a subspace V as in Step 2 with dim V ≤ D·log(2/|E'|). Then log C(E,Λ) ≤ C(D)·log²(2/|E|).

*Proof.* Let h(p) = p·log(e/p) (0 < p ≤ 1); a set with M elements has at most e^{h(p)M} subsets with at most pM elements. Choose c_0 = c_0(D) ∈ (0,1/64] with D·h(8c_0) ≤ 1/8. Let f ∈ L²_Λ, f ≠ 0, I = ∫_E|f|². Repeat Step 2 with n = ⌈2D·log(4/|E|)⌉ and with δ ∈ (0,1] the largest number such that ω ≤ c_0|E| on [0,δ]; then ω ≤ 4c_0|E| on [0,4δ]. Let s_0,…,s_n ∈ [0,4δ] and let m(x) be the number of k with x+s_k ∉ E. Then ∫_E m ≤ 4c_0(n+1)|E|, so m ≤ 8c_0(n+1) on a subset of E of measure at least |E|/2. By the pigeonhole principle there is a set Q ⊂ {0,…,n} with |Q| ≥ (1−8c_0)(n+1) ≥ (7/8)(n+1) such that E' = ∩_{k∈Q}(E−s_k) has measure at least ½|E|e^{−h(8c_0)(n+1)}. For this E' dim V ≤ D·log(4/|E|) + D·h(8c_0)(n+1) ≤ n/2 + (n+1)/8 < |Q|. So there is a unit vector (α_k), supported in Q, with Σα_kv_{s_k} ⊥ V, and

    ‖Σα_kv_{s_k}‖² ≤ (2/|E'|)(n+1)I ≤ (n+1)e^{n/2+(n+1)/8}I ≤ κ² := C^nI,

because 4/|E| ≤ e^{n/2} and h(8c_0) ≤ 1/8. So the hypothesis of Step 1 holds for all s_0,…,s_n ∈ [0,4δ]. If δ = 1, then 1−|E| ≤ c_0, and Step 1 gives ‖f‖² ≤ C^nI. If δ < 1, then |B| = ω(δ) = c_0|E|, and the set U of Step 2 satisfies |U∖E| ≥ |B|/21 = c_0|E|/21 and ∫_U|f|² ≤ C^nI. Every step multiplies the measure by at least 1 + c_0/21, so after at most C(D)·log(2/|E|) steps, each at the cost C^n with n ≤ C(D)·log(2/|E|), we arrive at ‖f‖². ∎

**What this means.** Proposition 1(a) contains the classical bound for one arc and replaces item (3) of the sheet, (16R/μ)log(A_1KR³/μ⁵)+…, by C(R/μ)log(2K), but without an explicit constant. Together with (i): log C(E,Λ) ≤ C(R/|E|)·min{R/|E|, log(2N)} if Λ lies in an interval of length N. Proposition 2 is Theorem 3 of `paper/rademacher-fourier-exponent-two` for Ω = one point and b = 0, with a second proof that does not use the approximate spectrum (Section 4 of that paper). So for the power 2 for Hadamard gaps, which is under a second reconstruction, only the count of the bad directions (at most D(q)·log(2/|E'|)) is needed in addition. I did not check that count here and do not claim the Hadamard case.

## 6. Sentences in other files that are now outdated or incomplete (not changed)

- `paper/zygmund-exponent/main.tex` (FINAL): l. 118 and 155 (add Kovrizhkin 2003 for the exponent 2 with a logarithm); l. 441 ("the proof of Theorem 3.6 …, log C ≲ R²μ^{−2}log(R/μ)": the logarithm can be dropped); l. 155 (4/p+ε, now 4/p). All theorems stay true. The questions in Section 8 stay open.
- `paper/rademacher-fourier-exponent-two/main.tex` (FINAL): l. 502, last sentence of Question (3) (B|E|^{−4/p−ε}, now 4/p, by the tools of this same paper).
- `paper/log-integrability-spectra/main.tex`: l. 67 and 88 quote 2+ε and 4/p+ε; still true as quotations.
- Sheets N127, N128, N132, N233 quote 2+ε and 4/p+ε. Optional pointer: "the ε can be dropped, see N133". The answers recorded there do not change: for N128, p = 4 gives only |{|f| < e^{−t}}| ≤ C/t, not the integrability of log|f|.

## 7. Files changed

- `targets/hadamard-log-power/second_check_proposition_B.md` (this report)
- `problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.tex`, `problem.pdf`: head; "Upper bound", "Best known results now"; new subsection "The power 2 without loss" (theorem, complete proof, credit); one clause each in "Proof in brief" and "Still open"; audit records and paper lines; reference Kovrizhkin
- `catalog/openness/E1_uncertainty.md`: one dated line at the end of the block P005-Q4
- `/tmp/coord/yaml/N133.yaml`, `/tmp/coord/log/N133.md`, `/tmp/coord/progress/N133.md`
