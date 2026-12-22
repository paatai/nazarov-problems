## 6. The local picture

Fix a junction c on a bar of level j ≥ 1, its frame, h = h_c, and put Λ = Λ_c+r = b+V+p_h(z²)+r as in (5.4), (5.6). U_Λ = log|Λ|−½|z|² is U_f in the frame of c, up to a constant. φ_h is as in Lemma 3(c), and
 w(t) = ϖ/(1+min(t,R)) (t ≥ 0).
If |x| ≤ R and |y| ≤ 3w(|x|), then |Im z²| ≤ 6ϖ ≤ 1/(4n), and the disc of radius 1/(16n(1+|x|)) around z lies in Ω_n; similarly with x and y exchanged. We use Cauchy's estimates in these discs, and in discs of radius ¼ if |z| ≥ R.

**Lemma 6 (main bar).** Let z = x+iy, |x| ≤ 2R_j, dist(x,∂I_c) ≥ R_j (for the root also: position s_c+x ≥ R_J), |y| ≤ 2w(|x|). Then Λ(z) ≠ 0,
 −¼ ≤ ∂_xU_Λ(z) ≤ −c(μ_j+θe^{−|x|}) < 0, and −∂_yU_Λ(z)·sgn y ≥ ½|y| if |y| ≥ ½w(|x|).
*Proof.* By Lemma 1(a) and (5.5), b♭ ≥ c for |y| ≤ y_0. Write Λ = b(1+ω), ω = (V+p_h(z²)+r)/b. We claim that
 (6.1) |ω| ≤ Cδ_0e^{−x²/5}+Cε_j, δ_0 = θ_1+μ_{j−1}+τ+e^{−n/2},
on the discs mentioned above. Write V+p_h(z²) = (V−e^{−h−z²/2})+(p_h(z²)−φ_h)+(T_h−e^{z²/2}). *First term:* since e^{−z²/2} = (2π)^{−1/2}∫_ℝk_{iv}(z)dv, its ♭ is at most (2π)^{−1/2}∫|1−e^{−G_{j−1}(|v|)}1_{|v|≤ℓ_{j−1}}|e^{−(x²+(y−v)²)/2}dv ≤ Ce^{−x²/2}(θ_1+μ_{j−1}+e^{−Δ²/4}), because G_{j−1}(v) ≤ θ_1+μ_{j−1}v for v ≤ R_{j−1}. *Second term:* ♭ ≤ τe^{|x²−y²|/8−(x²+y²)/2} ≤ Cτe^{−3x²/8}. *Third term:* |(1+ζ)^{1/n}−1| ≤ |ζ| for |ζ| ≤ ½, and Re(z²+h) ≥ x²+¾; so ♭ ≤ e^{−y²}e^{−n(x²+3/4)}. If |x| ≥ R, we use instead V♭ ≤ Ce^{−x²/2}, |p_h(z²)|♭ ≤ e^{−x²/4} ≤ τe^{−x²/5}. This proves (6.1). By Cauchy's estimate, for |y| ≤ 2w(|x|),
 (6.2) |ω'| ≤ Cnδ_0e^{−x²/8}+C_Qε_j.
Next, let ρ = b'/b−z. By (5.5), E_x[g'] ≥ c(μ_j+θe^{−|x|}) and, for |y| ≤ y_0, |E_z[g']| ≤ C(μ_j+θe^{−|x|}): for |x| ≥ R_j−1 the terms with θ are ≤ e^{−R_j+1} ≤ μ_j, and values of g' at a distance ≥ R_j from x contribute at most e^{−R_j²/3} ≤ ε_j (g' may be negative there for the root). By Lemma 1(c) and Cauchy's estimate |ρ(z)−ρ(x)| ≤ C|y|(μ_j+θe^{−|x|})+C|y|ε_j. So −Re ρ(z) ≥ c(μ_j+θe^{−|x|}) for |y| ≤ 2ϖ. As ∂_xU_Λ−i∂_yU_Λ = ρ+2iy+ω'/(1+ω), it remains to compare: Cnδ_0e^{−x²/8} ≤ C'nδ_0e^{−|x|}, and nδ_0 ≤ C(θ/n+n/(ΔQ)+nQ^{−4}) is ≤ θ times a constant that is as small as we like (Q large, then Δ large); C_Qε_j ≤ cμ_j/10 by the choice of ε_j. This gives the bounds for ∂_xU_Λ. Finally Lemma 1(b) gives −∂_yU_Λ sgn y ≥ 0.9|y|−2|ω'|, and 2|ω'| ≤ w(|x|)/10: indeed Cnδ_0(1+|x|)e^{−x²/8} ≤ Q^{−3/2} ≤ n^{−4}/40, and C_Qε_j ≤ ϖ/(40(1+R)). ∎

**Lemma 7 (child, near the main bar).** Let z = x+iy, ϖ/2 ≤ |y| ≤ 2, |x| ≤ 3ϖ, and U_T = log|T_h|−½|z|². Then Λ(z) ≠ 0 and |∇(U_Λ−U_T)| ≤ λ. Hence ∂_xU_Λ sgn x ≤ λ and ∂_yU_Λ sgn y ≤ λ; if x²−y² ≥ −h, then −∂_yU_Λ sgn y ≥ ½|y|; if x²−y² ≤ −h, then −∂_xU_Λ sgn x ≥ ½|x|−λ.
*Proof.* On Ω_n∩{|x| ≤ 1, |y| ≤ 3} write Λ = T_h(1+ω), ω = [(b−e^{z²/2})+(V−e^{−h−z²/2})+(p_h(z²)−φ_h)+r]/T_h. By Lemma 3(a) T_h♭ ≥ (1/40)e^{−min(x²,y²)} ≥ c. As before, (b−e^{z²/2})♭ ≤ (2π)^{−1/2}∫|1−e^{−g(s)}1_{I_c}|e^{−((x−s)²+y²)/2}ds ≤ C(θ+μ_j+e^{−Δ²/4}), and the other terms are bounded as in Lemma 6. So
 (6.3) |ω| ≤ Cδ_1, δ_1 = θ+θ_1+μ_j+μ_{j−1}+τ+ε_{j−1}, and |ω^{(k)}| ≤ C_kn^kδ_1 at the points z of the lemma, k ≤ 3,
since |Im z²| ≤ 12ϖ ≤ 1/(4n). As nδ_1 ≤ Cn/Q² ≤ λ/C, the first claim follows, and the others from Lemma 3(b), as λ ≤ ϖ/100. ∎

**Lemma 8 (axis of the child).** Let 1 ≤ |y| ≤ R_{j−1} and ν(y) = μ_{j−1}+θ_1e^{−|y|}. Then −∂_yU_Λ(iy)·sgn y ≥ cν(y).
*Proof.* By symmetry let y > 0. Let 𝒩(y) = Λ(iy)e^{−y²/2}, so U_Λ(iy) = log|𝒩(y)|. We compute the four terms; γ denotes a standard real Gaussian variable.
 *Main bar.* b(iy)e^{−y²/2} = e^{−y²/2}(2π)^{−1/2}∫_{I_c}e^{−g(s)+isy−s²/2}ds. As g is odd on [−R_j,R_j], this is e^{−y²}+e_2(y)+ie_3(y)+(tails), e_2 = e^{−y²/2}E[(cosh g(γ)−1)cos(yγ)1_{|γ|≤R_j}], e_3 = −e^{−y²/2}E[sinh g(γ)·sin(yγ)1_{|γ|≤R_j}]. From |g(s)| ≤ θ+μ_j|s| we get |e_2|+|e_2'| ≤ C(θ+μ_j)²(1+y)e^{−y²/2} and |e_3|+|e_3'| ≤ C(θ+μ_j)(1+y)e^{−y²/2}. The tails and their derivatives are ≤ Ce^{−R_j²/3} ≤ ε_{j−1}. *(The point is that the slope of the main bar acts on the child only in second order.)*
 *Polynomial.* p_h(−y²)e^{−y²/2} = φ_h(iy)e^{−y²/2}+e_4(y), |e_4|+|e_4'| ≤ Cnτ(1+y)e^{−3y²/8} (Lemma 3(c) and Cauchy's estimate in the variable X = z², radius 1/(2n)).
 *Child.* V(iy)e^{−y²/2} = e^{−h}(1−m(y)), 1−m = Ψ*γ, Ψ(v) = e^{−G_{j−1}(|v|)}1_{|v|≤ℓ_{j−1}}, where γ also denotes the Gaussian density.
 By the definition of φ_h, φ_h(iy)e^{−y²/2}+e^{−y²}+e^{−h} = T_h(iy)e^{−y²/2} = t(y) := (e^{−ny²}+e^{−nh})^{1/n}. Hence
 (6.4) 𝒩 = t−e^{−h}m+e_2+e_4+ie_3+e_5, where |e_5|+|e_5'| ≤ C_Qε_{j−1} comes from r and the tails.
 t is decreasing and t ≥ e^{−h}. Ψ is even and nonincreasing in |v|, so
 m'(y) = ∫_{(0,∞)}(−dΨ(v))(γ(y−v)−γ(y+v)) ≥ 0,
and for y ≥ 1 the part v ∈ [y,y+1] gives m'(y) ≥ c·∫_y^{y+1}G_{j−1}'(v)dv ≥ c'ν(y) (for y ≥ R_{j−1}−1 note θ_1e^{−y} ≤ μ_{j−1}; G_{j−1} ≤ 1). So Re 𝒩' ≤ −c''ν(y)+C[(θ+μ_j)²+nτ](1+y)e^{−3y²/8}+C_Qε_{j−1} ≤ −(c''/2)ν(y), because (1+y)e^{−3y²/8} ≤ Ce^{−y}, (θ+μ_j)²+nτ ≤ θ_1/(large constant) [θ² = θ_1·n²θ, μ_j ≤ 1/Δ], and ε_{j−1} ≤ e^{−Δ}μ_{j−1}. Also Re 𝒩 ≥ e^{−h}(1−m)−small ≥ c, |𝒩| ≤ C, and |Im 𝒩·Im 𝒩'| ≤ C(θ+μ_j)²(1+y)²e^{−y²}+C_Qε_{j−1} is ≤ a small multiple of ν(y) for the same reason. Now (log|𝒩|)' = (Re 𝒩 Re 𝒩'+Im 𝒩 Im 𝒩')/|𝒩|² ≤ −cν(y). ∎

**Lemma 9 (child, off its axis).** Let z = x+iy, 1 ≤ |y| ≤ R_{j−1}, and |x| ≤ 3ϖ if |y| ≤ 2, |x| ≤ 2w(|y|) if |y| ≥ 2.
(a) If |y| ≥ 2, then −∂_xU_Λ sgn x ≥ ½|x| for |x| ≥ ½w(|y|), and ∂_yU_Λ sgn y ≤ λ.
(b) Λ(z) ≠ 0 and ∇U_Λ(z) ≠ 0.
*Proof.* Let y > 0. *Case y ≥ 2.* Write Λ = V(1+ω), ω = [(b−e^{z²/2})+(p_h(z²)−φ_h)+(T_h−e^{−h−z²/2})+r]/V. V is a bar function (Lemma 1 with ζ = −iz = y−ix and the density e^{−h−G_{j−1}(|v|)}), V♭ ≥ c. For |x| ≤ ½ in Ω_n: (b−e^{z²/2})♭ ≤ C(θ+μ_j+e^{−Δ²/4})e^{−y²/2}, (p_h−φ_h)♭ ≤ Cτe^{−3y²/8}, and by (4.1) (T_h−e^{−h−z²/2})♭ ≤ e^{n(x²−y²+h)} ≤ e^{−ny²/4}, as y²−h−x² ≥ y²−2.85 ≥ y²/4. For y ≥ R use b♭ ≤ Ce^{−y²/2}, |p_h(z²)|♭ ≤ e^{−y²/4} ≤ τe^{−y²/5}. So with δ_2 = θ+μ_j+τ+e^{−n/2}
 (6.5) |ω| ≤ Cδ_2e^{−y²/5}+Cε_{j−1}, |ω^{(k)}| ≤ ω_k(y) := Cn^kδ_2e^{−y²/8}+C_Qε_{j−1} (k ≤ 3), for |x| ≤ 2w(y).
Lemma 1(b) for V gives −∂_xU_Λ sgn x ≥ 0.9|x|−2ω_1, and 2ω_1 ≤ w(y)/10 as in Lemma 6. By Lemma 1(c), ∂_yU_V = Re ρ_V ≤ Ce^{−R_{j−1}²/3}+C|x|·(…) ≤ λ/2, and (a) follows. (b) Suppose ∇U_Λ(z) = 0. Then |x| ≤ 3ω_1(y). U_V is even in x, and ∂_yU_V(x+iy) = Re ρ_V(y−ix) with ρ_V real on ℝ and |ρ_V''| ≤ C(ν(y)+ε_{j−1}) near y (Lemma 1(c), as E_y[G_{j−1}'] ≤ Cν(y)); so |∂_yU_V(x+iy)−∂_yU_V(iy)| ≤ Cx²(ν(y)+ε_{j−1}). Hence
 |∂_yU_Λ(z)−∂_yU_Λ(iy)| ≤ Cx²(ν+ε_{j−1})+C|x|(ω_2+ω_1²) ≤ Cω_1²ν+Cn³δ_2²e^{−y²/4}+C_Qε_{j−1}.
The first term is ≤ small·ν; the second is ≤ C'n³δ_2²e^{−y}, and n³δ_2² ≤ Cn³(θ²+μ_j²+τ²+e^{−n}) is ≤ small·θ_1 (up to a part ≤ small·μ_{j−1}²·Q); the third is ≤ small·μ_{j−1}. By Lemma 8 ∂_yU_Λ(z) ≤ −(c/2)ν(y) < 0, a contradiction.
 *Case 1 ≤ y ≤ 2.* Use Λ = T_h(1+ω) and (6.3). If x²−y² ≥ −h, Lemma 7 gives ∂_yU_Λ ≠ 0. If x²−y² ≤ −h and ∇U_Λ(z) = 0, then ½|x| ≤ 2|ω'| by Lemma 3(b), so |x| ≤ Cnδ_1. The derivatives of order k of log T_h = z²/2+(1/n)log(1+e^{−n(z²+h)}) are ≤ C_kn^{k−1} (k ≥ 1) for |z| ≤ 3, |Im z²| ≤ 1/(4n), and U_T is even in x. So |∂_yU_Λ(z)−∂_yU_Λ(iy)| ≤ Cn²x²+C|x|n²δ_1 ≤ Cn⁴δ_1², and δ_1² ≤ C(θ²+μ_{j−1}²+τ²+ε_{j−1}²) makes this ≤ small·(θ_1+μ_{j−1}) ≤ (c/2)ν(y). Lemma 8 gives again ∂_yU_Λ(z) < 0. ∎

(In these comparisons "small" means: as small as we like if first Q and then Δ is large. Used: n is logarithmic in Q; θ ~ Q^{−2}, θ_1 = θ/n², τ = Q^{−4}, e^{−n/2} ≤ Q^{−4}; μ_j ≤ μ_{j−1} ≤ 1/Δ; ε_{j−1} ≤ e^{−Δ}μ_{j−1}².)

**Lemma 10 (plain parts).** (a) *Leaves.* In the frame of a leaf, at z = x+iy with Δ ≤ x ≤ ℓ_0−Δ, |y| ≤ 2w(R): U_f is finite, ∂_xU_f < 0, and −∂_yU_f sgn y ≥ ½|y| for |y| ≥ ½w(R).
(b) *Centre.* For |x| ≤ R_J, |y| ≤ 2w(R): −∂_yU_f sgn y ≥ ½|y| for |y| ≥ ½w(R); ∂_xU_f·sgn x < 0 if 1 ≤ |x| ≤ R_J; and U_f is strictly concave on [−1,1]×[−w(R),w(R)].
*Proof.* (a) Only the leaf is own, so f = κa_BM(b+r), b = (2π)^{−1/2}∫_0^{ℓ_0}e^{−G_0(s)}k_sds, r♭ ≤ C_Qε_0, b♭ ≥ c. By Lemma 1(c), −Re ρ ≥ cμ_0 (as in Lemma 6), and (r/b)' = O(C_Qε_0) is smaller. The second claim is Lemma 1(b).
(b) Here f = A(0)(b+r), b with the density e^{−μ_J|s|} for |s| ≤ R_J, and r♭ ≤ C_Qε_J. By Lemma 1(c), up to O(ε_J), ρ(z) = −μ_J𝒮(z), 𝒮(z) = E_z[sgn(s)1_{|s|≤R_J}]. As μ_J → 0, 𝒮 converges with its derivatives, uniformly for |x| ≤ 2, |y| ≤ y_0, to 𝒮_0(z) = E[sgn(γ+z)] (an entire function, real on ℝ) with 𝒮_0'(x) = 2γ(x) ≥ 0.4 for |x| ≤ 1; and 𝒮(x)sgn x ≥ ½ for |x| ≥ 1. So ∂_xU_f sgn x ≤ −½μ_J+C(|y|μ_J+C_Qε_J) < 0 for 1 ≤ |x| ≤ R_J. For |x| ≤ 1, |y| ≤ w(R), since ∂_xU_b−i∂_yU_b = ρ+2iy: ∂²_{xx}U_f = −μ_JRe 𝒮'+O(C_Qε_J) ≤ −0.3μ_J, |∂²_{xy}U_f| ≤ 2μ_J, ∂²_{yy}U_f = −2−∂²_{xx}U_f ≤ −1. The determinant of the Hessian is ≥ 0.3μ_J−4μ_J² > 0. The first claim is Lemma 1(b). ∎
