# Curated by Paata Ivanisvili
# The corrections of the three hostile audits as old/new pairs.  Usage: python3 fixes.py <folder with the audited texts> <output folder>
# The audited texts stay unchanged; the corrected ones are written as *_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]
md=lambda b:hashlib.md5(b).hexdigest()
T3=[
('C1',"""*Measurability.* If all critical points of U_f in the closed unit disc are nondegenerate (this holds a.s.), then near f the saddles in D(0,1) and their separatrices up to a given time depend continuously on the function, and the
life is lower semicontinuous. So the sets below are measurable up to null sets.""",
"""*Measurability.* Let Ω_0 be the set of full measure on which all zeros of f are simple and all critical points of U_f are nondegenerate. The set of all pairs (f,s), f ∈ Ω_0, s a saddle of U_f in D(0,1), is a Borel set with finite sections. So the saddles and the two separatrices of each of them can be numbered
by Borel functions of f (theorem of Lusin and Novikov), and (f,r) ↦ γ(r) is a Borel function on the Borel set where it is defined. All conditions in Sections 4, 6 and 7 have the form: for one of these countably many curves there are finitely many real numbers (times, parameters) that satisfy Borel conditions; here
P_g(B) is a Borel function of f, γ and the times. So the events considered, and the sets 𝒩, 𝓗, 𝓔(Y,a), 𝒯_b, are analytic sets. Analytic sets are measurable with respect to the completion of every Borel probability measure, and so are their sections. Hence Fubini's theorem can be used, and P* can be replaced by P in all theorems."""),
('C2a',"which after T units of time still has to travel a distance ≥ 1 is at most C exp(−T^{c_3}).*","which after T units of time still has a remaining part of diameter ≥ 1 is at most C exp(−T^{c_3}).*"),
('C2b',"""has a descending separatrix that after $T$ units
of time still has to travel a distance $\\ge1$ is""","""has a descending separatrix whose remaining part
after $T$ units of time has diameter $\\ge1$ is"""),
('C3',"**7.7. The choice of ζ.** Let φ_1 = ν = K^{−50}.","**7.7. The choice of ζ.** In 7.7–7.9 *stop* means a stop in a slow interval; so there are at most m_0 of them in (0,r_a). Let φ_1 = ν = K^{−50}."),
('C4',"(By Lemma 9(i) a separatrix needs at most the time T^{c_3} from the distance exp(−T^{c_3}) to the distance ϱ_0;","(The proof of Lemma 9(i) uses only that K³|γ−s| is small; so it holds here for |γ−s| ≤ 100ϱ_0 = 100K^{−5}. By Lemma 9(i) a separatrix needs at most the time T^{c_3} from the distance exp(−T^{c_3}) to the distance ϱ_0;"),
('C5',"> (a) ρ ≤ Y on [0,r_a], r_a ≥ 8Δ;   (b) ρ(r_2) = Y+Δ,","> (a) ρ ≤ Y on [0,r_a], r_a ≥ 8Δ, and r_a is at least 8Δ later than the beginning of its slow interval;   (b) ρ(r_2) = Y+Δ,"),
('C6',"The functionals Im V_g(t_i) are Gaussian with standard deviations ≤ e^{4M}, so by","The functionals Im V_g(t_i) are Gaussian with standard deviations ≤ e^{4M}, because |V_g(t)| ≤ ∫e^{−2u}|h'||X|du, where h' has a standard deviation ≤ CKe^{M} on γ, and the integral near s converges like e^{M} by (g4). So by"),
('C7',"\n## 8. Numerical checks","""
**7.10. Theorem 2 from Theorem 3 (added after the audit).** Let N = t^{c_0}, K = N^{small}, and let f be in the good event of 6.1. By Lemma 7 and |F(s_1)| ≥ 1+N^{−1/20} the point s_1 is the only critical point in D(s_1,3N^{−1/2}). If s = s_1, then U(γ(r_2)) ≤ U(s)−N^{−2}, but |U−U(s)| ≤ K²e^{−2t} in D(s,e^{−t}), a contradiction.
So |s−s_1| ≥ 3N^{−1/2}, and γ enters D(s_1,N^{−1/2}) at some time r' in [0,r_2]. In this disc |X| ≤ K²|z−s_1|, hence r_2−r' ≥ (t−log N)/K² ≥ t^{1/2}. So r_2 ≥ T := t^{1/2} (an earlier clock makes the times larger), and by (c) the event of Theorem 3 with this T occurs. This gives Theorem 2 with c_1 = c_3/2 or smaller. So Theorem 2 does not depend on Proposition 13. ∎

## 8. Numerical checks"""),
('N1',"the exact exponent for D_z is not known.","the exact exponent for D_z is not known. *(Added: this is out of date. The second text, `constructor_A2.md`, Theorem 5, proves P{D_z ≥ R} ≥ exp(−CR^{8/5}); so under (SB) the exponent for D_z is 8/5.)*"),
]
D2=[
('C1',"has a descending separatrix γ, clock at K^{−5}, K = C_1M², with U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most C exp(−T/M^{C_4}).","has a descending separatrix γ, clock at K^{−5}, K = C_1M², where C_1 is the absolute constant of Lemma 7 of [A], with U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most C exp(−T/M^{C_4})."),
('C2',"and for fixed M the rate is linear in T.","and for M^{C_4} ≤ T ≤ e^{M} the rate is linear in T."),
('C3',"we take C_4 ≥ 2C_6'+1, so that T ≥ K^{C_6'}.","we take C_4 ≥ 2C_6'+1, so that T ≥ K^{C_6'}. (This also gives cΔ ≥ T/M^{C_4} for large M, because Δ = T/K^{60} and C_6' > 60.)"),
('C4',"on the pieces of γ of the length K^{−3}|δ| before and after both points.*","on the pieces of γ of the length K^{−3}|δ| before and after both points.* The slow eigendirections at the two points can be compared also if the two times belong to different slow intervals: by Lemma 14(i) |F| ≥ 0.99 at both points, and |F'| ≤ K³ in the discs of radius 1/K about them; as |δ| ≤ K^{−12}, |F| ≥ 0.98 on the segment between them, and the slow eigendirection, as a line field, varies on it by ≤ CK³|δ|."),
('C5',"by (4.2) and (Z1') at r = 0, Ψ ≥ 19Λϱ_0+(κ_1/8)(|u_0|−1)²,","by (4.2) and (Z1') at r = 0, Ψ ≥ 19Λϱ_0+(κ_1/8)(|u_0|−1)² (if |u(0)−u_0| < 1, the second term is ≤ κ_1 and the bound follows from (4.2)),"),
('C6',"After q' we have U < −M on γ, so by (3) |q'−e| ≤ R/8,","After q' we have U < −M on γ, so by (3), applied to the pieces of γ from a point after q' to e, and by passing to the limit, |q'−e| ≤ R/8,"),
('C7',"First X_1, Y_1, then G, then ℓ_0 ≥ 3S,","First X_1, Y_1, then X_2, η_0, C_4 of Lemma 5.3, then G, then ℓ_0 ≥ 3S,"),
('C8a',"\\emph{The farthest neighbour.} Let $D_z$ be the largest distance","\\emph{The farthest neighbour.} Let $\\varrho_z$ be the largest distance"),
('C8b',"\\exp(-CR^{8/5})\\le\\mathbb P\\{D_z\\ge R\\}\\le C\\exp(-R^{1+c}),\\qquad R\\ge1 .","\\exp(-CR^{8/5})\\le\\mathbb P\\{\\varrho_z\\ge R\\}\\le C\\exp(-R^{1+c})\\qquad\\text{for }R\\ge1,\\ C,c>0\\text{ absolute}."),
('C8c',"the first variation of the\ncurve is degenerate, then the second one is not, uniformly in the length of the curve.","the first variation of the\ncurve is degenerate, then the second one is not, uniformly in the length of the curve. (The upper bound rests on two texts, constructor\\_A.md and constructor\\_A2.md.)"),
]
A3=[
('C1',"(The sets that occur are given by finitely many conditions on saddles and trajectories that depend continuously on f; so they are measurable up to null sets, as in 4.6 of [A], and E* = E.)",
"""(*Measurability.* Let Ω_0 be the set of full measure on which all zeros of f are simple, all critical points of U_f are nondegenerate, and no two saddles are connected. It is covered by countably many relatively open sets on each of which finitely many continuous functions of f give all the saddles in the closed disc of radius 2. So these saddles and their two separatrices can be numbered by Borel functions of f, and
(f,r) ↦ γ(r) is a Borel function that is continuous in r. A condition for all r in an interval with Borel end points can be tested at rational r. The times r_a, r_2 of the leg j are unique, and the stops can be numbered in their order; so these times are Borel functions on the Borel sets where they exist. The box B is given by finitely many
linear functionals of g that are Borel functions of f; so P_g(B) is a Borel function of f, and φ'(0), φ''(0) are Borel functions of (f,g). Hence 𝒩^{(u)}_𝒥 and 𝒩_a are Borel functions of f, N^♯(F_θ,G_θ) is a Borel function of (θ,f,g), and the sets 𝒯_b are Borel sets. So E* = E, Fubini's theorem can be used, and P* = P in Theorem 6 and Corollary 9.)"""),
('C2',"Separatrices that end near the place where they are slow (diameter < ½ ahead) are not considered in the three texts.","For separatrices that end near the place where they are slow (diameter < ½ ahead) we only have Theorem 1 of [A], that is, the exponential rate if the initial piece satisfies (i) and (ii)."),
('C3',"The rest of the argument (windows, boxes, legs) needs only log G ≥ C(M+log T+m_0).","The windows and boxes need log G ≥ C(K³+M+log T+m_0), and Lemma 33 needs T ≥ CK²m_0Δ. With m_0 = K^{44} these two conditions alone lead to the threshold T ≥ CK^{90}. So for the exponent 8/5 also the number of the slow intervals and the loss of 17K²Δ per slow interval have to be improved, not only Proposition 25."),
('C4',"where r^♯ = r_2+K and [r_a,r_2] is the leg j_n (r^♯ = 0, if 𝒥 is empty); r^♯ ≤ T; and γ has all legs j ∈ 𝒥.","where r^♯ = r_2+K and [r_a,r_2] is the leg j_n (r^♯ = 0, if 𝒥 is empty); r^♯ ≤ T; and γ has all legs j ∈ 𝒥. For u > 0 the slow intervals are defined with 2.1η in place of 2η, as in the proof of Claim 2 in 7.5 of [A]; Lemma 14 of [A] holds for x ≤ 20η."),
('C5',"only the following is used:* (3.2); T ≤ e^{M};","only the following is used:* (3.2); T ≤ e^{M}; T ≥ K^{50} (for the bound T² in Lemma 16(c) of [A]; this follows from K^{60}Δ ≤ T/100);"),
('C6',"the matrix DX(s) has an inverse of the norm ≤ 1/δ_s),","the matrix DX(s) has an inverse of the norm ≤ 1/δ_s; by the implicit function theorem s_ϑ is analytic for |ϑ| ≤ δ²e^{−CM}; for |ϑ| ≤ δ³e^{−CM} the eigenvalues of the linearisation at s_ϑ are λ+O(δ²) and −δ_s(1+O(δ)); the unstable manifold is the fixed point of a contraction with the weight e^{−3r/2}, whose constants depend on K and on the gap 2+2δ_s of the eigenvalues, but not on 1/δ_s),"),
('C7',"(For a given point the corresponding probability is $e^{-2T}$.)","(A given point lives longer than $T$ with the probability $e^{-2T}$.)"),
]
for src,L,dst,m in (('constructor_A.md',T3,'constructor_A_v2.md','257a6de7a7a50af42cd113b8e9d35d25'),('constructor_A2.md',D2,'constructor_A2_v2.md','8959d8d6d06d62ece202031ef97cd8bc'),('constructor_A3.md',A3,'constructor_A3_v2.md','132b944529dad09bf9b1074ac65a61f7')):
    b=open(os.path.join(S,src),'rb').read(); assert md(b)==m,src; t=b.decode('utf-8')
    for i,o,n in L:
        c=t.count(o); assert c==1,(src,i,c,o[:90]); t=t.replace(o,n)
    head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
    t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections of the hostile audit, listed in FIXES.md. The audited version is kept unchanged.)*\n'+t[len(head):]
    open(os.path.join(O,dst),'w',encoding='utf-8').write(t); print(dst,len(L),'replacements, md5',md(t.encode('utf-8')))
