Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: the endpoint of the growth theorem, and notes on the open directions

Constructor A, second part. Started Tuesday 22 December 2026, 04:35 PT. This file supplements `constructor_A.md` (md5 5b7bfee3ee863cacacdef634796fd4ee), which is not changed; "[A, 4.5]" means Section 4.5 of that file. The notation of [A] is used (nice, θ_μ, χ_R, ν=χ_Rμ, h_κ, κ_c=2(2-s), D_ν, δ_ν, W_τ, S_δ, J^0(κ,ε,R)).

**Status: PARTIAL.** Proved: Theorem A2.1 below. The other sections are notes (computations and numerical experiments, tagged as such).

---

# 1. The endpoint of Theorem 2(b) for 1<s<2

**Theorem A2.1.** Let d>=3 and 4/3<=s<2, and let μ be a nice reflectionless measure for the s-Riesz transform in R^d. If

    limsup_{R->∞} R^{-4/3} μ(B(0,R)) < ∞,

then μ=0. In other words, limsup_{R->∞}R^{-4/3}μ(B(0,R))=∞ for every non-zero nice reflectionless measure.

For s=4/3 this is contained in Theorem 5(a) of [A]. For 4/3<s<2 Theorem 2(b) of [A] gives limsup_{R->∞}R^{-g}μ(B(0,R))=∞ only for g<2k/3=4/3 (k=⌈s⌉=2). So the new point is the exponent 4/3 itself. By the same argument one gets the quantitative form

    (1.1)   ∫∫_0^∞ δ_μ(x,r)^2 (dr/r) dμ(x) <= C(d,s) ( limsup_{R->∞} R^{-4/3}μ(B(0,R)) )^3 ,

which is then used with the limit equal to a finite number; the conclusion is that this number is 0.

**1.1. Conventions.** Let 4/3<s<2, κ_c=2(2-s), so 0<κ_c<4/3<s. After multiplication by a constant, μ is 1-nice. For R_0>=1 put M(R_0)=sup_{T>=R_0}T^{-4/3}μ(B(0,T)); this is finite for every R_0 (for R_0<=T<=T_0 it is at most a constant, because T^{-4/3}μ(B(0,T)) is bounded on bounded intervals of T>=1), non-increasing in R_0, and M(R_0)->M_*:=limsup_{R->∞}R^{-4/3}μ(B(0,R)) as R_0->∞.
C denotes constants that depend only on d and s. κ' denotes a fixed number with

    max(0,2κ_c-2)<κ'<κ_c   (possible, since κ_c<2),

and τ_1>0 is so small that κ_c-2τ_1>=(κ'+κ_c)/2 and τ_1<=τ_0, where τ_0 is the number of [A, Lemma C]. We write κ=κ_c-2τ with 0<τ<=τ_1; then κ'<κ<κ_c and b:=2-2κ+κ' lies in a compact subinterval of (0,2) that depends only on s.

*Remark on homogeneity.* [A, 4.1(c)] and [A, Proposition 6.3(b)] are stated for C_1>=1, but their proofs give them for every C_1>0. Indeed all terms in [A, 4.5(ii)] are either η^2h_κ(4R), or a product of the form C_1^2R^{2(g-s)}·R^{-κ}·m with m<=CC_1R^g, that is at most CC_1^3η^{-2s}R^{3g-2s-κ}; and [A, 4.5(i)] is a qualitative statement that needs no lower bound for C_1. In Lemma 6.1 the number 𝔅 is only required to be positive.

**1.2. Lemma A2.2.** *Let μ be 1-nice and reflectionless, 4/3<s<2, and suppose that μ(B(0,t))<=C_1t^{4/3} for all t>=1, with some C_1>0. Then for all R>=1 and 0<τ<=τ_1*

    W_τ(χ_Rμ) <= C C_1^3 R^{2τ}.

*Proof.* Put g=4/3<s. Note 3g-2s=κ_c.

*Step 1.* h_{κ'}(R)<=C(κ')C_1^3R^{κ_c-κ'} for R>=1. By [A, Proposition 6.3(b)] with κ' in place of κ (the hypotheses of [A, Section 6] hold: (P) since s<=3, (NI) since κ'<κ_c, and s+κ'<s+κ_c=4-s<3<=d), for every η in (0,1] and R>=1

    h_{κ'}(R) <= C'{ η^2 h_{κ'}(4R) + C_1^3 η^{-2s} R^{κ_c-κ'} },      C'=C'(d,s,κ').

Choose η so that C'η^2=4^{-s-1}. As 0<κ_c-κ'<s, iteration gives for all J>=1

    h_{κ'}(R) <= 4^{-(s+1)J}h_{κ'}(4^JR) + C'C_1^3η^{-2s}Σ_{0<=j<J}4^{-(s+1)j}(4^jR)^{κ_c-κ'} <= 4^{-(s+1)J}h_{κ'}(4^JR) + C(κ')C_1^3R^{κ_c-κ'}.

By [A, Proposition 6.3(a)], h_{κ'}(4^JR)<=C(4^JR)^{s-κ'} (μ is 1-nice), so the first term tends to 0 as J->∞.

*Step 2.* |J^0(κ,ε,R)|<=CC_1^3R^{2τ} for all 0<ε<=R, R>=1 and κ=κ_c-2τ. By [A, 4.5(ii)] (applied with κ_1=κ_c; the first display there holds with a constant that does not depend on κ in (0,κ_c])

    |J^0(κ,ε,R)| <= (C/R) ∫dν(x)∫_ε^{16R} θ_ν(x,r) r^{1-κ} N_1(x,r) dr/r,     N_1(x,r)=∫_{r/4}^∞θ_μ(x,t)dt/t+r^{-1}∫_0^{6r}θ_μ(x,t)dt.

By the Cauchy–Schwarz inequality this is at most (C/R)·h_{κ'}(R)^{1/2}·S^{1/2} with S=∫dν(x)∫_0^{16R}r^bN_1(x,r)^2dr/r. Since b lies in a compact subinterval of (0,2), Hardy's inequalities give, with constants depending only on s,

    ∫_0^{16R}r^bN_1^2dr/r <= C{ ∫_0^{100R}θ_μ(x,t)^2t^bdt/t + R^b( ∫_{100R}^∞θ_μ(x,t)dt/t )^2 }

(for the first part of N_1 this needs b>0, for the second part b<2; the part of the first integral in N_1 over t>=100R does not depend on r).
Let x in supp ν, so |x|<2R.
- For t<=R the ball B(x,t) lies in B(0,3R), where χ_{4R}=1, so θ_μ(x,t)=θ_{χ_{4R}μ}(x,t), and ν<=χ_{4R}μ. So ∫dν∫_0^Rθ_μ^2t^bdt/t <= R^{b+κ'}h_{κ'}(4R) <= CC_1^3R^{b+κ_c} by Step 1.
- For R<=t<=100R, θ_μ(x,t)<=R^{-s}μ(B(0,102R))<=CC_1R^{g-s}. Since m=ν(R^d)<=μ(B(0,2R))<=CC_1R^g, this part contributes at most CC_1^2R^{2(g-s)+b}m<=CC_1^3R^{3g-2s+b}=CC_1^3R^{κ_c+b}.
- For t>=100R, θ_μ(x,t)<=CC_1t^{g-s}, so (∫_{100R}^∞θ_μdt/t)^2<=CC_1^2R^{2(g-s)}, and this part contributes at most CC_1^3R^{κ_c+b}.
So S<=CC_1^3R^{κ_c+b}, and with Step 1

    |J^0(κ,ε,R)| <= (C/R)( C_1^3R^{κ_c-κ'}·C_1^3R^{κ_c+2-2κ+κ'} )^{1/2} = CC_1^3R^{κ_c-κ} = CC_1^3R^{2τ}.

*Step 3.* By the proof of [A, Lemma C] (the lines before the bound for J^0; they use only that μ is nice and reflectionless), for τ<=τ_0

    W_τ(χ_Rμ) <= C liminf_{j->∞} |J^0(κ,ε_j,R)|     along some sequence ε_j->0.

With Step 2 this proves the lemma. QED

**1.3. Proof of (1.1) and of Theorem A2.1.** Let 4/3<s<2, M_*<∞.
(a) *Let μ be as in Lemma A2.2. Then ∫∫_0^∞δ_μ^2(dr/r)dμ<=CC_1^3.* Fix R>=1. Let τ->0 in Lemma A2.2; by Fatou's lemma ∫∫_0^∞δ_{χ_Rμ}^2(dr/r)d(χ_Rμ)<=CC_1^3. Let R->∞. For fixed x and r, ||(χ_Rμ)^{x,r}-μ^{x,r}||_*<=r^{-2}∫_{|z|>=R}(1+|z-x|/r)^{-8}dμ(z)->0, so δ_{χ_Rμ}(x,r)->δ_μ(x,r). As χ_Rμ=μ on B(0,R), Fatou's lemma gives the claim.
(b) *Scaling.* Let R_0>=1 and μ_0(F)=R_0^{-s}μ(R_0F). Then μ_0 is 1-nice and reflectionless, and μ_0(B(0,t))=R_0^{-s}μ(B(0,R_0t))<=R_0^{4/3-s}M(R_0)t^{4/3} for t>=1. By (a), ∫∫δ_{μ_0}^2(dr/r)dμ_0<=CR_0^{4-3s}M(R_0)^3.
Since μ_0^{x,r}=R_0^{2-s}μ^{R_0x,R_0r}, δ_{μ_0}(x,r)=R_0^{2-s}δ_μ(R_0x,R_0r), and so ∫∫δ_{μ_0}^2(dr/r)dμ_0=R_0^{4-2s-s}∫∫δ_μ^2(dr/r)dμ. So ∫∫δ_μ^2(dr/r)dμ<=CM(R_0)^3 for every R_0>=1. Let R_0->∞: this is (1.1).
(c) *M_*=0.* Suppose M_*>0, and let R_j->∞ with R_j^{-4/3}μ(B(0,R_j))->M_*. Put λ_j(F)=R_j^{-4/3}μ(R_jF). For t>=1, λ_j(B(0,t))=R_j^{-4/3}μ(B(0,R_jt))<=M(R_j)t^{4/3}; so the λ_j are uniformly bounded on bounded sets, with uniformly small tails in the sense that ∫_{|y|>T}(1+|y|)^{-8}dλ_j^{x,r}(y)->0 as T->∞, uniformly for (x,r) in compact sets. A subsequence converges weakly to a measure λ, and λ(closed B(0,1))>=M_*>0, λ(B(0,t))<=M_*t^{4/3} for all t>0 (for the open ball, weak limits give λ(B(0,t))<=liminf λ_j(B(0,t))<=M_*t^{4/3}).
As in (b), δ_{λ_j}(x,r)=R_j^{2-4/3}δ_μ(R_jx,R_jr). So for every A>1

    ∫_{B(0,A)}∫_{1/A}^A δ_{λ_j}(x,r)^2(dr/r)dλ_j(x) = R_j^{4/3-4/3}∫_{B(0,AR_j)}∫_{R_j/A}^{AR_j}δ_μ(x,r)^2(dr/r)dμ(x) -> 0,

because the integral in (1.1) is finite. By the uniform bounds above, δ_{λ_j}->δ_λ uniformly on B(0,A)×[1/A,A] (the argument of [A, (e5)]; only local bounds and the tail bound are used). So δ_λ(x,r)=0 for λ-almost every x and all r>0, and, by continuity of δ_λ, for all x in supp λ. As in [A, B.4], λ=cH^2 on a 2-plane, which meets the closed ball B(0,1) because λ(closed B(0,1))>0. So λ(B(0,t))>=cπ(t^2-1) for t>=1, and this is at most M_*t^{4/3} for all t>=1 only if c=0. So λ=0, a contradiction to λ(closed B(0,1))>=M_*>0.
(d) So M_*=0, and by (1.1) δ_μ=0. As in [A, B.4], μ is a multiple of H^2 on a 2-plane, and as μ is nice, μ=0. QED

*Remarks.* 1. For k=⌈s⌉>=3 the same argument gives limsup_{R->∞}R^{-2k/3}μ(B(0,R))=∞ if (P) holds, once [A, Lemmas A and B] are written for k-planes ([A, B.6, Remark 1]). This is not written out here.
2. The exponent 4/3 is the exponent at which the bound R^{3g-2s-κ} of [A, 4.1(c)] is scale-invariant for κ=κ_c. At an exponent g>4/3 the method gives no information. We do not know whether a nice reflectionless measure for 4/3<s<2 with growth R^{4/3}log R could exist.
3. We could not prove the analogous endpoint for Theorem 2(a) (g=4/(3s-1), all large R): there the bound of [A, Proposition 6.3(a)] has a factor (1+log(1/a_*))^2 at the critical exponent, and a sequence of radii with small mass gives no control at the other radii.
