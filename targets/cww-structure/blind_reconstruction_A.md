Curated by Paata Ivanisvili

# N034: blind reconstruction (Theorem A and claims A1-A8)

Started 29 December 2026, 17:26 Pacific time; complete text 19:25, revised until the time given at the end. Level 1: only the statements file `blind_inputs/n034_blind_statements.md` was read; nothing about this problem in the repository or in the shared folder was opened. The article arXiv:2204.01336 was read (known facts of the setting).

## 0. Status table

| claim | verdict |
|---|---|
| Theorem A, item 1 (arcs) | PROVED (certified computation) |
| Theorem A, item 2 (extremal splittings) | PROVED (certified computation) |
| Theorem A, item 3 (formulas, analyticity) | PROVED |
| Theorem A, item 4 (error bounds) | PROVED |
| Theorem A, item 5 (regularity) | PROVED |
| Theorem A, item 6 (chain, value of c) | PROVED (certified computation) |
| A1 | PROVED (Section 2, by hand) |
| A2 | PROVED, certified computation; other reduction (Section 3) |
| A3 | PROVED, certified computation (Section 4) |
| A4 | PROVED WITH CHANGED CONSTANTS: slope of λ at a_1 is -682.3T_1³ (Sections 4, 5) |
| A5 | PROVED (other domains J_s; Section 5) |
| A6 | PROVED (Section 6) |
| A7 | PROVED, certified computation (Section 7) |
| A8 | PROVED (Sections 6, 8) |

Programs: `n034_blind_code/`. The certified statements are listed in Appendix A, independent tests in Appendix B.

### Overview of the proof

*Known facts used* (from the statements file / arXiv:2204.01336): 𝔹≤K:=1/(1+x²) on [0,∞); 2K(M(a,b))≥K(a)+K(b) for a,b≥0; 𝔹(1)=½; 𝔹=cΦ on [√3,∞), 𝔹≤cΦ; 2Φ(M(a,b))≥Φ(a)+Φ(b) if M(a,b)≥√3; 𝔹 is the least function of its class.

1. (Section 3) The four-point inequality is reduced by two mixed second derivatives: first in (y₁,y₄), which is estimated by hand with the density w; the rest are two three-point inequalities, whose mixed second derivatives in (a,c) are rational expressions with a strictly positive minimum after scaling (64000 boxes, no subdivision).
2. (Section 4) The functions λ_i=log c_*-L near a_i are defined by a recursion that contracts strongly; this gives the chain, c_* and c≥c_*.
3. (Section 5) In one zone I work with the inverse functions X_s(ℓ) of L_{H_s} ("profiles"). The maximizing pair for H_s at the slope e^ℓ solves a=X_{s^-}(ℓ+P), b=X_{s^+}(ℓ+R). The Lipschitz constants of the X_s compose by an exact formula (Lemma 5.3) whose loss is only of order h⁶ in one step; so all X_s are uniformly Lipschitz. With the four-point inequality this gives the strong inequality for all labels, and B_i=sup H_s.
4. (Section 6) For fixed ℓ the numbers h_s(ℓ)=max(H_s-e^ℓΦ) form a strictly concave function of the label s with gains ψ(X_s,X_t)~|X_s-X_t|⁴. The optimal label as a function of ℓ gives the arcs; a corner of s↦h_s(ℓ) at every dyadic s (comparison (p+q)⁴>(8/7)(p⁴+q⁴)) gives q_s<r_s, and all lengths follow.
5. (Section 7) The glued function satisfies the inequality for all pairs: pairs in one zone by 3., the others by monotonicity in a, in b, or along M=const, and by direct estimates; so it is a supersolution, 𝔹=B̂, c=c_*.
6. (Section 8) Theorem A.

## 1. Notation and elementary identities

All functions of a pair a≤b are written in the variables μ=(a+b)/2, h=(b-a)/2; d=1+h², m=M(a,b)=μ/√d, U=1+bh=d+μh, V=1-ah=d-μh, z=μh/d. Then

(1.1) M_a=U/(2d^{3/2})=(1+z)/(2√d), M_b=V/(2d^{3/2})=(1-z)/(2√d), M_{ab}=μ(1-2h²)/(4d^{5/2}).

Proof: ∂_a=½(∂_μ-∂_h), ∂_b=½(∂_μ+∂_h) and M=μd^{-1/2}; for M_ab differentiate U/(2d^{3/2}) in b: [(h+b/2)d-(3/2)Uh]/(2d^{5/2}), and b=μ+h, U=d+μh give (3h/2+μ/2)d-(3h/2)(d+μh)=(μ/2)(1-2h²). ∎

By definition e^{P}=2M_aφ(m)/φ(a), e^{R}=2M_bφ(m)/φ(b), g=R-P, σ:=R+P. In the variable t=Φ(x) (so dt=-φdx) this means

(1.2) ∂Φ(M)/∂t_a=½e^{P(a,b)}, ∂Φ(M)/∂t_b=½e^{R(a,b)}; ∂ψ/∂t_a=½(1-e^P), ∂ψ/∂t_b=½(1-e^R).

(1.3) g=2μh-log((1+z)/(1-z)), σ=log(1-z²)-log d+h²+μ²h²/d.

**Lemma 1.1 (derivatives of P,R,g).** With q:=μ²-d=d(m²-1), as long as U,V>0:
g_h=2μh²(3-μ²+h²)/(UV), g_μ=-2h³q/(UV), σ_μ=z g_μ, z g_h-σ_h=2h³q/d²,
R_b=½h²[ μ(3-μ²+h²)/(dV) - h(q/d)(1/V+1/d) ], R_a=-½h²[ μ(3-μ²+h²)/(dV) + h(q/d)(1/V-1/d) ],
P_a=½h²[ μ(3-μ²+h²)/(dU) + h(q/d)(1/U+1/d) ], P_b=-½h²[ μ(3-μ²+h²)/(dU) - h(q/d)(1/U-1/d) ],
J:=P_aR_b-P_bR_a=-h⁶(m²-1)²/(UV).

Proof. UV=d²-μ²h²=d²(1-z²), z_μ=h/d, z_h=μ(1-h²)/d². g_μ=2h-2z_μ/(1-z²)=2h(UV-d)/(UV) and UV-d=h²d-μ²h²=-h²q. g_h=2μ-2z_h/(1-z²)=2μ(UV-1+h²)/(UV) and UV-1+h²=h²(3+h²-μ²). σ_μ=-2zz_μ/(1-z²)+2μh²/d=z(2h-2z_μ/(1-z²))=zg_μ. σ_h=-2zz_h/(1-z²)-2h/d+2h+2μ²h/d², hence zg_h-σ_h=2μz-2h³/d-2μ²h/d²=2μ²h³/d²-2h³/d=2h³q/d². Now R=(σ+g)/2, P=(σ-g)/2, R_b=½(R_μ+R_h), etc.: R_μ=½(1+z)g_μ=-h³q/(dV), R_h=½(1+z)g_h-h³q/d²=μh²(3-μ²+h²)/(dV)-h³q/d² (because (1+z)/(UV)=1/(dV)); P_μ=-½(1-z)g_μ=h³q/(dU), P_h=-½(1-z)g_h-h³q/d²=-μh²(3-μ²+h²)/(dU)-h³q/d². This gives the four formulas. Finally J=½(σ_ag_b-σ_bg_a)=¼(σ_μg_h-σ_hg_μ)=¼g_μ(zg_h-σ_h). ∎

**Lemma 1.2 (signs).** For 1≤a≤b≤√3: P≤0≤R, P_a≥0≥P_b, R_b≥0≥R_a, g≥0; -0.0205<P, R<0.0331.
Proof. q≥0 since m≥a≥1; b≤√3 gives √3-μ≥h, so 3-μ²≥h(√3+μ). P_a≥0 and R_a≤0 are visible (V≤d). P_b≤0 because U≥d. R_b≥0: h(q/d)(1/V+1/d)≤2h(μ²-1)/(dV), and μ(3-μ²)≥μh(√3+μ)≥2h(μ²-1), since √3μ+2≥μ². As P=R=0 for a=b, P decreases and R increases in b, so P≤0≤R; R is largest and P smallest at (a,b)=(1,√3): R(1,√3)=0.03287…, P(1,√3)=-0.02035…. ∎

Also V=1-ah>0 for 1≤a≤b≤√3 (ah≤√3(√3-1)/2<0.64), hence M_a,M_b>0 and a≤M(a,b)≤b; M(a,b)≤μ always (for μ≥0).

**Convention.** For a decreasing function H with derivative: L_H=log(-H'/φ), that is -H'=φe^{L}; as a function of t=Φ(x) the derivative of H is e^{L}. "Concave in Φ" means concave as a function of t.

## 2. The density formula (A1)

**Proposition 2.1.** Put k(p,q)=φ(M)μh²(3-μ²+3h²)/(4d^{7/2}) (all quantities at the pair (p,q)). For all real a≤b: ψ(a,b)=∬_{a<p<q<b}k(p,q)dpdq. With w=k/(φ(a)φ(b)) this is A1: ψ=∬wφφ, w=φ(m)h²μ(3-μ²+3h²)/(4d^{7/2}φ(a)φ(b)).

Proof. ψ_{ab}=-∂_a∂_bΦ(M)=∂_a(φ(M)M_b)=φ(M)(M_{ab}-M·M_aM_b), and by (1.1) M·M_aM_b-M_{ab}=μ[(d²-μ²h²)-(1-2h²)d]/(4d^{7/2})=μh²(3+3h²-μ²)/(4d^{7/2}). So ψ_{ab}=-k. On the diagonal ψ=ψ_a=ψ_b=0 (M_a=M_b=½ there). Hence ψ_a(p,b)=-∫_p^bk(p,q)dq and ψ(a,b)=-∫_a^bψ_a(p,b)dp=∬k. ∎

**Proposition 2.2.** On 1≤a<b≤√3, w>0, ∂_b log w≥1/(2h)>0 and ∂_a log w<0.

Proof. w>0 as μ≤√3. ∂_b log w=-mM_b+1/(2μ)+1/h+(3h-μ)/(3-μ²+3h²)-(7/2)h/d+b. Here mM_b=μ(1-z)/(2d)≤μ/2, b=μ+h, and since 3-μ²≥h(√3+μ)≥2hμ, (3h-μ)/(3-μ²+3h²)≥-1/(2h). So ∂_b log w≥1/(2h)+(1/(2μ)+μ/2)+h-(7/2)h≥1/(2h)+1-(5/2)h>1/(2h), because h≤(√3-1)/2<0.4.
∂_a log w=-mM_a+1/(2μ)-1/h-(μ+3h)/(3-μ²+3h²)+(7/2)h/d+a. mM_a=μ(1+z)/(2d)≥μ/2, because (1+z)/d=(d+μh)/d²≥1 iff d+μh≥d² iff μ≥h+h³, true. So a-mM_a≤μ/2-h, and ∂_a log w≤½(1/μ+μ)+(5/2)h-1/h≤1.16+0.92-2.73<0 (h≤0.3661, 1≤μ≤√3). ∎

**A1: PROVED.**

## 3. The four-point inequality (A2)

**Theorem 3.1.** Let 1≤y₁≤y₂≤y₃≤y₄≤√3, M_ij=M(y_i,y_j). Then M(M₁₄,M₂₃)≥M(M₁₂,M₃₄) and M(M₁₄,M₂₃)≥M(M₁₃,M₂₄). The second inequality is strict if y₁<y₂ and y₃<y₄; the first one is strict if at least two of the three gaps y₂-y₁, y₃-y₂, y₄-y₃ are positive.

I do not use (A'),(B'),(FI); the reduction is different. Since Φ(M(a,b))=½(Φ(a)+Φ(b))-ψ(a,b) and Φ decreases, the claims are D₁≥0, D₂≥0 for

D₁=½ψ₁₄+½ψ₂₃+ψ(M₁₄,M₂₃)-½ψ₁₂-½ψ₃₄-ψ(M₁₂,M₃₄) (=Φ(M(M₁₂,M₃₄))-Φ(M(M₁₄,M₂₃))),
D₂=½ψ₁₄+½ψ₂₃+ψ(M₁₄,M₂₃)-½ψ₁₃-½ψ₂₄-ψ(M₁₃,M₂₄).

**Step 1 (mixed derivative in y₁,y₄).** Let t_i=Φ(y_i), w_ij=w(y_i,y_j). By (1.2) ∂_{t₁}∂_{t₄}Φ(M₁₄)=w₁₄ and ∂_{t₁}∂_{t₄}ψ₁₄=-w₁₄. Let Q=P(M₁₄,M₂₃) if M₁₄≤M₂₃ and Q=R(M₂₃,M₁₄) otherwise, so that ∂ψ(M₁₄,M₂₃)/∂Φ(M₁₄)=½(1-e^Q), and let S=∂²ψ(x,M₂₃)/∂Φ(x)² at x=M₁₄. The chain rule gives
-∂_{t₁}∂_{t₄}D₁=K₁:=½e^Qw₁₄-¼S e^{P₁₄+R₁₄}-¼w(M₁₂,M₃₄)e^{P₁₂+R₃₄},
-∂_{t₁}∂_{t₄}D₂=K₂:=½e^Qw₁₄-¼S e^{P₁₄+R₁₄}-¼w(M₁₃,M₂₄)e^{P₁₃+R₂₄}.

**Lemma 3.2.** S≤0.79 w₁₄. Hence K₁,K₂≥0.027 w₁₄>0 if y₁<y₄.
Proof. μ,h,d,m belong to (y₁,y₄) (m=M₁₄), and μ',h',d',m',U',V' to the pair formed by m and n:=M₂₃. By Proposition 2.1 w₁₄=φ(m)μh²(3-μ²+3h²)/(4d^{7/2}φ(y₁)φ(y₄)), and
(3.1) d^{7/2}φ(y₁)φ(y₄)/φ(m)²=exp((7/2)log d+m²-μ²-h²)=exp((7/2)log d-m²h²-h²)≤exp(h²(5/2-m²))≤e^{3h²/2}≤1.2227 (h²≤0.133975).
*Case n≥m.* S=½e^{Q}P_a(m,n)/φ(m), Q≤0, and by Lemma 1.1 P_a≤½[μ'h'²(3-μ'²+h'²)+2h'³(μ'²-1)]. As n≤y₃≤y₄: 2h'≤y₄-m=h+μ-μ/√d≤h+μh²/2, and μh=(y₄²-y₁²)/4≤½, so h'≤(h/2)(1+μh/2)≤(5/8)h. Also μ'≤(m+y₄)/2≤μ+h/2≤μ(1+0.134) (μ≥1+h). So μ'h'²≤¼·(5/4)²·1.134·μh²≤0.4431μh². Next μ'=m+h', so 3-μ'²+h'²≤3-m²=3-μ²+m²h²≤3-μ²+3h². Finally 3-μ²+3h²≥h(√3+μ), μ'≤μ+h/2≤(μ+√3)/2 and
(μ'²-1)/(μ(√3+μ))≤(μ+√3)/(4μ)-1/(μ(√3+μ))=¼+(1/μ)(√3/4-1/(√3+μ))≤¼+√3/4-1/(2√3)<0.395,
so 2h'³(μ'²-1)≤2(5/8)³·0.395·μh²(3-μ²+3h²)≤0.193μh²(3-μ²+3h²). Together S≤(0.6361/4)μh²(3-μ²+3h²)/φ(m), and with (3.1) S≤0.6361·1.2227·w₁₄<0.778w₁₄.
*Case n≤m.* S=½e^{Q}R_b(n,m)/φ(m), Q=R(n,m)≤0.0331, and R_b≤½μ'h'²(3-μ'²+h'²)/V' (Lemma 1.1; m'≥1). As n≥y₁, 2h'≤m-y₁≤h. So V'=1-nh'≥1-√3·0.18302>0.682, μ'≤m≤μ, and μ'=m-h' gives 3-μ'²+h'²=3-m²+2mh'≤3-μ²+3h²+μh≤(3/2)(3-μ²+3h²), because ½(3-μ²)≥½h(√3+μ)≥μh. So S≤¼·1.0337·¼·(3/2)/0.682·μh²(3-μ²+3h²)/φ(m)≤(0.5685/4)…, and S≤0.5685·1.2227w₁₄<0.70w₁₄.
Now e^Q≥e^{-0.0205}>0.9797, P≤0, e^{R}≤1.0337, and w(M₁₂,M₃₄),w(M₁₃,M₂₄)≤w₁₄ by Proposition 2.2 (y₁≤M₁₂≤M₃₄≤y₄, y₁≤M₁₃≤M₂₄≤y₄). So K_j/w₁₄≥0.48985-0.25843(1+0.79)>0.027. ∎

**Step 2.** With y₂≤y₃ fixed, D₂ vanishes if y₁=y₂ and if y₄=y₃ (the two pairings coincide). So D₂=∫_{y₁}^{y₂}∫_{y₃}^{y₄}φ(u)φ(v)K₂(u,y₂,y₃,v)dvdu≥0, and >0 if y₁<y₂, y₃<y₄. In the same way
(3.2) D₁=∫_{y₁}^{y₂}∫_{y₃}^{y₄}φφK₁dvdu+E_a(y₂,y₃,y₄)+E_b(y₁,y₂,y₃), where for a≤b≤c
E_a(a,b,c)=D₁(a,a,b,c)=½ψ(a,c)+½ψ(a,b)+ψ(M_ab,M_ac)-½ψ(b,c)-ψ(a,M_bc),
E_b(a,b,c)=D₁(a,b,c,c)=½ψ(a,c)+½ψ(b,c)+ψ(M_ac,M_bc)-½ψ(a,b)-ψ(M_ab,c)
(and D₁(y₂,y₂,y₃,y₃)=0). It remains to show E_a,E_b>0 for a<b<c.

**Step 3 (three points).** E_a(a,b,b)=0, and by (1.2), all exponentials telescope:
∂E_a/∂Φ(c)=¼[e^{R(a,M_bc)+R(b,c)}-e^{R(M_ab,M_ac)+R(a,c)}]. So ∂_cE_a>0 follows from Θ_R(a,b,c)>0, where
Θ_R(a,b,c):=R(a,c)+R(M_ab,M_ac)-R(a,M_bc)-R(b,c).
Likewise E_b(b,b,c)=0 and ∂E_b/∂Φ(a)=¼[e^{P(a,b)+P(M_ab,c)}-e^{P(a,c)+P(M_ac,M_bc)}], so ∂_aE_b<0 (and E_b>0 for a<b) follows from Θ_P(a,b,c)>0, where
Θ_P(a,b,c):=P(a,b)+P(M_ab,c)-P(a,c)-P(M_ac,M_bc).
Both functions vanish for a=b and for b=c (check: e.g. Θ_R(a,b,b)=R(a,b)+0-R(a,b)-0). So for a<b<c
Θ_R(a,b,c)=∫_a^b∫_b^c(-∂_u∂_vΘ_R)(u,b,v)dvdu, and the same for Θ_P.

**Lemma 3.3 (certified).** For 1≤a≤b≤c≤√3, a<c, with T=√3-a and h_ac=(c-a)/2:
-∂_a∂_cΘ_R≥0.165·T·h_ac, -∂_a∂_cΘ_P≥0.174·T·h_ac.

Proof. By the chain rule, with ' for the pair (M_ab,M_ac) in the first and (M_ac,M_bc) in the second formula,
-∂_a∂_cΘ_R=-R_ab(a,c)+R_ab(a,M_bc)M_b(b,c)-[R'_abM_a(a,b)+R'_bbM_a(a,c)]M_b(a,c)-R'_bM_ab(a,c),
-∂_a∂_cΘ_P=P_ab(a,c)-P_ab(M_ab,c)M_a(a,b)+[P'_aaM_b(a,c)+P'_abM_b(b,c)]M_a(a,c)+P'_aM_ab(a,c).
By Lemma 1.1 R_b=½h²β(μ,h), P_a=½h²α(μ,h) with the rational functions
β=μ(3-μ²+h²)/(dV)-h(q/d)(1/V+1/d), α(μ,h)=β(μ,-h).
So R_ab=-(h/2)[β-(h/2)(β_μ-β_h)], R_bb=(h/2)[β+(h/2)(β_μ+β_h)], P_ab=(h/2)[α+(h/2)(α_μ+α_h)], P_aa=-(h/2)[α-(h/2)(α_μ-α_h)]. Every term contains the factor h of its pair. Put a=√3-T, c=√3-Ty, b=a+θ(c-a), 0≤T≤√3-1, 0≤y≤1, 0≤θ≤1, and √3-μ=TC, h=TH; then 3-μ²=TC(√3+μ), so β=T·β̂ with β̂ rational and without cancellation, and the two left sides divided by T·h_ac are expressions A(T,y,θ), B(T,y,θ) which are continuous on the closed box (the quotients of half lengths are h(a,M_bc)/h_ac=(1+θ)/2-O(T), h(M_ab,M_ac)/h_ac=(1-θ)/2+O(T), etc., written out in the program). The program `four_point.py` evaluates A and B in interval arithmetic (only + - * / and square roots, outward rounding) on 40³=64000 closed boxes covering [0,0.7321]×[0,1]×[0,1] ⊃ the domain, and finds A≥0.165389, B≥0.174793 on every box. ∎
(Independent test: the formulas agree with difference quotients of the definitions computed with 40 digits.)

So E_a,E_b>0 for a<b<c, and Theorem 3.1 follows from (3.2) and Step 2; for the strictness of D₁: if y₁<y₂, y₃<y₄ the double integral is positive; if y₂<y₃<y₄ then E_a(y₂,y₃,y₄)>0; if y₁<y₂<y₃ then E_b(y₁,y₂,y₃)>0. ∎

**A2: PROVED** (with a certified computation; other reduction than in the statement; the three inequalities (A'),(B'),(FI) were not needed and not examined).

## 4. Scaled functions, the integer arcs near a_i and the contact chain (A3, A4)

**4.0. Scaled functions.** For T>0 and Y₁≥Y₂ let a=√3-TY₁, b=√3-TY₂, C=(Y₁+Y₂)/2, H=(Y₁-Y₂)/2 (μ=√3-TC, h=TH). Put
ĝ=g/T⁴, R̂=R/T⁴, P̂=P/T⁴, ŷ=(√3-M(a,b))/T, ψ̂=ψ/T⁵ (functions of Y₁,Y₂;T), and r̂_a=R_a/T³, etc., Ĵ=J/T⁶.
They extend smoothly to T=0; for T=0: ĝ=4CH³, R̂=½H³(4C-H), P̂=-½H³(4C+H), ŷ=C, ψ̂=½φ(√3)CH⁴, r̂_a=-3CH², r̂_b=3CH²-2H³, p̂_a=3CH²+2H³, p̂_b=-3CH², Ĵ=-4H⁶. With q=μH/d, s₅(x)=Σx^k/(2k+5), t₆(x)=Σx^k/(k+3), u(x)=Σ(-x)^k/(k+2), (1.3) gives without cancellation
(4.1) ĝ=(2μH³/d³)[C(2√3-TC)/3+2TH²+T³H⁴]-2Tq⁵s₅(T²q²), R̂+P̂=μ²H⁴/d²+H⁴u(h²)-q⁴/2-T²q⁶t₆(T²q²), ŷ=C+μTH²/(√d(1+√d)).
All programs below use ball arithmetic (python-flint) with these formulas (`scaled.py`); boxes in Y₁,Y₂ are treated with centred forms and the derivatives of Lemma 1.1 (∂ĝ/∂Y₁=p̂_a-r̂_a, etc.; ∂ψ̂/∂Y₁=½φ(a)(1-e^P)/T⁴, ∂ψ̂/∂Y₂=-½φ(b)(e^R-1)/T⁴). Scaling rule: ĝ(Y₁,Y₂;T)=Y₁⁴ĝ(1,Y₂/Y₁;TY₁), and so on.

**4.1. The recursion for λ.** Let λ=log c_*-L; the value of c_* does not enter the equations for λ. Suppose H_i is given near a with H_i'=-c_*φe^{-λ_i}, λ_i'<0, ϱ:=-1/λ_i'. Consider the curve {(a,b): λ_i(a)=g(a,b)} and x=M(a,b), λ_{i+1}(x):=R(a,b), H_{i+1}(x):=½(H_i(a)+c_*Φ(b)). Differentiation gives (if 1+ϱg_a>0, M_b-ϱκ>0, κ:=M_ag_b-M_bg_a)
(4.2) da/db=-ϱg_b/(1+ϱg_a), dx/db=(M_b-ϱκ)/(1+ϱg_a)>0, λ_{i+1}'(x)=(R_b-ϱJ)/(M_b-ϱκ),
because R_b(1+ϱg_a)-R_aϱg_b=R_b-ϱ(P_aR_b-P_bR_a). Moreover H_{i+1}'=-c_*φe^{-λ_{i+1}}: from e^{-g}=φ(b)M_a/(φ(a)M_b) we get dH_{i+1}=-½c_*[φ(a)e^{-g}da+φ(b)db]=-½c_*(φ(b)/M_b)dx=-c_*φ(x)e^{-R}dx. For i=0: H_0 is defined at the point 1 only (value ½), a≡1, and the formulas hold with ϱ=0.
Also (4.3) κ=(P_a+R_b)/√d: indeed κ=(1/(2√d))[(1+z)g_b-(1-z)g_a]=(1/(2√d))(g_h+zg_μ) and P_a+R_b=½(σ_μ+g_h)=½(zg_μ+g_h).

**Lemma 4.1 (certified: `leftfun.py`).** Let N_0={1}. There are compact intervals N_i=[l_i,e_i]⊂(1,√3), i≥1, and real-analytic functions λ_i>0 on N_i such that
(a) λ̂_i(x):=λ_i(x)/(√3-x)⁴ decreases from 0.48 at l_i to 0.09 at e_i, and -λ_i'(x)≥K_i(√3-x)³ with K_1=672.7, K_2=133.5, K_3=132.3, K_4=142.1, K_5=145.1, K_i=145.7 (i≥6);
(b) for x∈N_{i+1} there is a pair a=A_i(x)∈N_i, b>√3, V>0, with M(a,b)=x, λ_i(a)=g(a,b) (for i=0 only a=1) and λ_{i+1}(x)=R(a,b); A_i: N_{i+1}→N_i is continuous and |A_i'|<1/10; x, a(b), b increase together.
(c) √3-N_i⊂T_i·[0.996,1.002] for 1≤i≤5 and ⊂(0,0.0002] for i≥6 (T_i as in Proposition 4.2).

Proof. Induction on i. Let a∈N_i, T=√3-a and b=a+2Tz, i.e. Y₁=1, Y₂=1-2z in the unit T. The program checks for T=√3-1, z∈[1.1221,1.1256] (i=0), for T∈T_i[0.996,1.002], |z-z_i|≤0.003 (1≤i≤5), and for T∈[0,0.0002], z∈[0.7965,0.8025] (i≥6), for all ϱT³∈[0,1/130] (ϱ=0 if i=0): V>0, 0.09<ĝ(1,1-2z;T)<0.48 and |T∂_Tĝ|<10 (i≥1), 1+ϱg_a>0, M_b-ϱκ>0, ϱ|g_b|/(M_b-ϱκ)<1/10, R̂/ŷ⁴>0.48 at the left end of the z-interval and <0.09 at the right end, and (-R_b+ϱJ)/(M_b-ϱκ)≥K_{i+1}(Tŷ)³.
By (a) for N_i the function λ̂_i takes every value in [0.09,0.48], and (√3-a)|dλ̂_i/da|≥K_i-4·0.48>130; so for every z there is exactly one a=a(z)∈N_i with λ̂_i(a)=ĝ(1,1-2z;√3-a), that is λ_i(a)=g(a,b). On the smooth curve z↦(a(z),b(z)) formula (4.2) holds; b increases with z (db(1+(1-2z)ϱg_b/(1+ϱg_a))=2Tdz, and the bracket is positive). So the curve gives a decreasing function λ_{i+1}(x) on an interval of x, λ̂_{i+1}=R̂/ŷ⁴ runs from a value >0.48 to a value <0.09, and (√3-x)dλ̂_{i+1}/dx=4λ̂_{i+1}+λ_{i+1}'(x)/(√3-x)³≤4λ̂_{i+1}-K_{i+1}<0 as long as λ̂_{i+1}<33. So N_{i+1}={0.09≤λ̂_{i+1}≤0.48} is an interval, and (a),(b) hold; A_i'=da/dx=-ϱg_b/(M_b-ϱκ) by (4.2).
(c): the point a_{i+1} of the chain (and the points a_{i+1}^± used in its computation, see below) lies in N_{i+1} with 0.4098<λ̂_{i+1}(a_{i+1})<0.4202, and |d log(√3-x)|≤|dλ̂_{i+1}|/(K_{i+1}-1.92), which gives the relative range [1-0.0026,1+0.0007] for √3-N_{i+1}; for i≥6 use T_6<0.00018919 and √3-x=Tŷ<0.21T. ∎

**Proposition 4.2 (A3).** There is exactly one sequence with a_0=1, a_j∈N_j, b_j>√3, a_{j+1}=M(a_j,b_j), λ_j(a_j)=g(a_j,b_j) (j≥1); equivalently R(a_j,b_j)=g(a_{j+1},b_{j+1}) for all j≥0. With T_j=√3-a_j, b_j=a_j+2T_jz_j:

| j | T_j | z_j |
|---|---|---|
| 0 | 0.732050807568877 | 1.122770573915569 |
| 1 | 0.324544290682784 | 0.911681063291608 |
| 2 | 0.098661481217688 | 0.828953032168515 |
| 3 | 0.022583452007944 | 0.805908181495182 |
| 4 | 0.004669334433527 | 0.800795211585342 |
| 5 | 0.000942255458422 | 0.799745843177717 |
| 6 | 0.000189182299771 | 0.799534409937067 |

(digits truncated); z_j∈[0.79947,0.7995] for j≥7; z_j∈[0.7994812,0.7994815] and T_{j+1}/T_j∈[0.200517,0.200520] for j≥10.

Proof. The compact sets A_0∘…∘A_{n-1}(N_n), and for fixed j the sets A_j∘…∘A_{n-1}(N_n)⊂N_j, decrease with n and have length ≤10^{-(n-j)}|N_n|. So there is exactly one sequence a_j∈N_j with A_j(a_{j+1})=a_j; it is the sequence of the statement (λ_{j+1}(a_{j+1})=R(a_j,b_j) by construction and =g(a_{j+1},b_{j+1})). Numbers (`chain.py`): starting from z_0^-<z_0^+ (difference <10^{-39}) the forward recursion was computed with 700 bits for 14 steps; all intermediate values satisfy 0.09<λ̂_j<0.43, and at step 14 λ̂_14(z_0^-)>0.42 (>0.43, or larger than ĝ(1,1-2·0.77;T_14)=0.4205…) and λ̂_14(z_0^+)<0.09, while λ̂_14(a_14)=ĝ(1,1-2z_14;T_14)<0.4115 for z_14∈[0.7965,0.8025]. Since all maps are monotone (Lemma 4.1(b)), a_j^-<a_j<a_j^+ and b_j^-<b_j<b_j^+ for j≤13. This gives the table. For j≥7: λ̂_{j+1}(a_{j+1})=ĝ(1,1-2z_{j+1};T_{j+1})=R̂(1,1-2z_j;T_j)/ŷ⁴, z_{j+1}∈[0.7965,0.8025]; the quotient decreases in z_j (Lemma 4.1) and the program checks for T∈[0,0.00004] that it is above the range of ĝ at z_j=0.79947 and below it at 0.7995; with this smaller interval for z_{j+1} and T≤3.06·10^{-7} the same check gives the interval for j≥10. ∎

**4.2. The number c_*.** All ψ_j:=ψ(a_j,b_j)>0 (ψ̂(1,1-2z_j;T_j)>0, computed). For the constant c of the setting put e_j=cΦ(a_j)-𝔹(a_j)≥0. The inequality for (a_j,b_j) and 𝔹(b_j)=cΦ(b_j) give e_{j+1}≤cΦ(a_{j+1})-½𝔹(a_j)-½cΦ(b_j)=½e_j-cψ_j, so e_0≥2cψ_0+2e_1≥…≥cΣ_{j<n}2^{j+1}ψ_j. As e_0=cΦ(1)-½, V_0=Σ2^{j+1}ψ_j converges, c(Φ(1)-V_0)≥½, that is
(4.4) c≥c_*:=1/(2(Φ(1)-V_0)), and certified c_*=1.286112477438938997772… (error <10^{-21}).
(Terms j≤10 computed, tail ≤2^{12}·0.01·(0.2006T_10)⁵·1.001.)
Put E_i=c_*Σ_{j≥i}2^{j-i+1}ψ_j and F_i=E_i/(c_*T_i⁵)=2ψ̂(1,1-2z_i;T_i)+2(T_{i+1}/T_i)⁵F_{i+1}: F_0=0.0424346, F_1=0.0287570, F_2=0.0211136, F_3=0.0189067, F_4=0.0184165, F_5=0.0183160, F_6=0.0182957, F_i∈[0.01827,0.01832] for i≥7.

**4.3. The functions H_i near a_i (first part of A4).** H_0(1)=½, H_{i+1}(x)=½(H_i(a)+c_*Φ(b)) for x∈N_{i+1}, (a,b) as in Lemma 4.1(b). By 4.1, H_i'=-c_*φe^{-λ_i}. By induction c_*Φ(a_i)-H_i(a_i)=E_i: for i=0 this is the definition of c_*, and E_{i+1}=½E_i-c_*ψ_i. Also H_i≤𝔹 on N_i, by induction from c_*≤c and the inequality for 𝔹. Values of the slope: -λ_{i+1}'(a_{i+1})/T_{i+1}³=682.3 (i=0), 141.6, 142.0, 153.5, 157.0, 157.8 (i=1,…,5).

## 5. The tree in one zone (A4 second part, A5)

Fix i≥0 and use the unit T=T_i: Y=(√3-x)/T; ρ:=T_{i+1}/T_i. All constants "certified" below are produced by `run_zones.py` (class `Zone` in `zone.py`) for i=0,…,6 with the exact chain data and for all i≥7 at once (T∈[0,0.00004], z_i∈[0.79947,0.7995], F_i, ρ balls). Here 1-spectral means the left side of (5.2). Table of the parameters (the numbers r are upper, the last column lower bounds):

| i | y_c | λ_c | r_1 | r_{1/2} | r̂ | 1-spectral (level 1; ≥2) |
|---|---|---|---|---|---|---|
| 0 | 0.4520 | 0.28893 | 0.0663 | 0.0252 | 0.0663 | 0.993; 0.997 |
| 1 | 0.3650 | 0.1483 | 0.8740 | 0.4261 | 0.8741 | 0.845; 0.931 |
| 2 | 0.3360 | 0.1098 | 2.2501 | 1.6351 | 2.2576 | 0.601; 0.734 |
| 3 | 0.3320 | 0.1006 | 3.0374 | 2.7688 | 3.0682 | 0.489; 0.552 |
| 4 | 0.3310 | 0.0985 | 3.2279 | 3.1161 | 3.2697 | 0.466; 0.496 |
| 5 | 0.3310 | 0.0981 | 3.2796 | 3.2151 | 3.3248 | 0.460; 0.480 |
| 6 | 0.3310 | 0.0981 | 3.2901 | 3.2355 | 3.3360 | 0.459; 0.477 |
| ≥7 | 0.3310 | 0.0980 | 3.2933 | 3.2421 | 3.3395 | 0.458; 0.475 |

**Lemma 5.1 (the graph of H_{i+1}; certified, `graph`).** There is an interval J_{i+1}=[x_c,x_E], x_c=√3-Ty_c, N_{i+1}⊂J_{i+1}, such that:
(a) every x∈J_{i+1} is M(a,b) with a=a(b)∈N_i, b>√3, V>0, λ_i(a)=g(a,b) (a=1 for i=0); x increases with b; λ_{i+1}(x):=R(a,b) is analytic, -λ_{i+1}'>0 on J_{i+1}, and λ_{i+1} extends the function of Lemma 4.1. With H_{i+1}(x):=½(H_i(a)+c_*Φ(b)) we have H_{i+1}'=-c_*φe^{-λ_{i+1}}.
(b) H_{i+1}(x)=max{½(H_i(a')+c_*Φ(b')): a'∈N_i, b'≥√3, M(a',b')=x}, attained only for (a(b),b).
(c) There is b_R such that for all a∈N_i: M(a,b_R)<x_E, and R(a,b)<0 for b≥b_R as long as V>0 and M(a,b)<√3.
Proof. (a) Let Y(N_i)⊂[1-δ⁻,1+δ⁺] (δ^∓ from the proof of Lemma 4.1(c); δ^-≤0.0026, δ^+≤0.0006; δ^∓=0 if i=0). K:=K_i(1-δ⁻)³ is a lower bound for the slope of λ_i/T⁴ as a function of Y on Y(N_i)=[1-δ⁻,1+δ⁺]. For every b of the range λ_i(a')-g(a',b) changes sign on N_i, because 0.095T⁴<g(a',b)<0.479T⁴ for all a'∈N_i (checked), and it is strictly monotone in a' (K>|g_a|/T³). So a(b)∈N_i exists and is unique, and |Y_a-1|≤|ĝ(1,Y_b)-ĝ(1,1-2z_i)|/(K-sup|∂ĝ/∂Y₁|). With this enclosure the program checks on 240 closed boxes of b: M_b>0, M_b-ϱκ>0, 1+ϱg_a>0, -R_b+ϱJ>0 for all ϱT³∈[0,1/K]; then (4.2) applies. For b=b_i the point is a_{i+1}, so near a_{i+1} the curve is the one of Lemma 4.1 (a(b) is unique); Y(x_c)=y_c is larger than the Y-coordinate of l_{i+1}, and Y(x_E)<Y(e_{i+1}), so by monotonicity N_{i+1}⊂J_{i+1} (λ_{i+1}/(√3-x)⁴ is monotone near N_{i+1}, checked). (The same check for √3≤b≤b(x_c) shows that a(b)∈N_i exists and is unique also there, as claimed in A4; this is not needed below.) (b) For fixed x and a' the equation M(a',b')=x has at most one solution b' with V>0, and a possible second solution (V≤0) is larger, hence worse. Along b'(a') we have, as in 4.1, d/da'[H_i(a')+c_*Φ(b')]=c_*φ(a')[e^{-g(a',b')}-e^{-λ_i(a')}], which has the sign of λ_i(a')-g(a',b'(a')); this function is strictly decreasing in a' since K>|g_a|+|g_b|M_a/M_b (certified, units T³) for all a'∈N_i and all b' of the range enlarged by 0.008T on both sides, which contains the b' in question. It vanishes for a'=a(b). (c) R<0 is checked for all a∈N_i at b=b_R, and R_b<0 (sign of the numerator of β in Lemma 1.1) for b≥b_R on boxes up to the first box with V<0 or M>√3. ∎

**Restrictions.** From now on H_i is used only on 𝔇_0:=N_i and H_{i+1} only on 𝔇_1:=[x_c,e_{i+1}].

**5.1. Profiles.** A *profile* is a nondecreasing Lipschitz function X:ℝ→[1,√3), constant near -∞ and near +∞; its range is a compact interval dom=[α,β]. A continuous function H on dom *has the profile X* if for x∈dom, ℓ∈ℝ: X(ℓ)=x ⟺ H(y)≤H(x)+e^ℓ(Φ(y)-Φ(x)) for all y∈dom. So H is concave in Φ, strictly decreasing, and e^ℓ is a supergradient at X(ℓ). Put h(ℓ)=max_{dom}(H-e^ℓΦ); the maximum is attained exactly at X(ℓ), and
(5.1) h'(ℓ)=-e^ℓΦ(X(ℓ)), H(x)=min_ℓ(h(ℓ)+e^ℓΦ(x)).
Examples: H_0 on {1}: X≡1. A C¹ function H on [α,β] with L_H strictly increasing and L_H'≥k>0: X=L_H^{-1} on [L_H(α),L_H(β)], continued by the constants α and β; Lipschitz constant 1/k. So H_i on 𝔇_0 has a profile X_0 with constant ≤T^{-3}/K (0 for i=0), and H_{i+1} on 𝔇_1 has a profile X_1 with constant ≤r_1T^{-3}.

**Lemma 5.2 (combination).** Let H_∓ have profiles X_∓ and domains [α_∓,β_∓]⊂[1,√3]. Suppose that for every ℓ the system
(S_ℓ) a=X_-(ℓ+P(a,b)), b=X_+(ℓ+R(a,b)), (a,b)∈dom_-×dom_+
has at most one solution. Then it has exactly one solution (a(ℓ),b(ℓ)); X(ℓ):=M(a(ℓ),b(ℓ)) is continuous and nondecreasing with range [M(α_-,α_+),M(β_-,β_+)]; the function H(x):=max{½(H_-(a)+H_+(b)): (a,b)∈dom_-×dom_+, M(a,b)=x} on this interval has the profile X (once X is known to be Lipschitz), and for every x the maximum is attained at exactly one pair, namely (a(ℓ),b(ℓ)) for any ℓ with X(ℓ)=x. (P,R are defined by (1.2) also for a>b; then P(a,b)=R(b,a).)
Proof. G_ℓ(a,b)=½(H_-(a)+H_+(b))-e^ℓΦ(M(a,b)) has a maximum h(ℓ) on the compact rectangle. At a maximum point, as a function of t=Φ(a), ½H_- is concave and e^ℓΦ(M) is C¹ with derivative ½e^{ℓ+P}; so e^{ℓ+P} is a supergradient of H_- at a relative to dom_- (one-sided conditions at the ends included), i.e. a=X_-(ℓ+P); the same for b. So every maximum point solves (S_ℓ); there is exactly one solution and it is the only maximum point. By compactness it depends continuously on ℓ. As a maximum of functions affine in σ=e^ℓ, h is convex in σ, with derivative -Φ(X(ℓ)); so X is nondecreasing. For ℓ→-∞ the maximum point tends to (α_-,α_+), for ℓ→∞ to (β_-,β_+) (M_a,M_b>0); X is constant near ±∞ as X_∓ are and P,R are bounded. For every pair with M(a,b)=x we have ½(H_-(a)+H_+(b))≤h(ℓ)+e^ℓΦ(x) for all ℓ, with equality iff (a,b)=(a(ℓ),b(ℓ)). Hence H(x)=h(ℓ)+e^ℓΦ(x) if X(ℓ)=x, H(y)≤h(ℓ)+e^ℓΦ(y) for all y, with equality iff X(ℓ)=y. ∎

**Lemma 5.3 (uniqueness and composition of slopes).** Let X_∓ have Lipschitz constants r_∓, and let Q⊂dom_-×dom_+ be a convex set containing all solutions of (S_ℓ), with |P_a|≤p₁, |P_b|≤p₂, |R_a|≤p₃, |R_b|≤p₄ on Q. If
(5.2) 1-r_-p₁-r_+p₄-r_-r_+p₂p₃>0,
then (S_ℓ) has at most one solution, and X is Lipschitz with the constant sup𝓡(a,b;r_-,r_+), the supremum over the solutions, where
𝓡(a,b;ϱ_-,ϱ_+)=[M_aϱ_-+M_bϱ_+-κϱ_-ϱ_+]/Δ, Δ=1-P_aϱ_--R_bϱ_++Jϱ_-ϱ_+.
Moreover (for 1≤a≤b≤√3) 𝓡 is nondecreasing in ϱ_-∈[0,r_-] and ϱ_+∈[0,r_+], and with r=max(r_-,r_+), W=P_a+R_b, if rW+r²|J|<1,
(5.3) 𝓡≤𝓡(a,b;r,r)=d^{-1/2}r(1-rW)/(1-rW-r²|J|)≤r/(1-r²|J|/(1-rW)), |J|=h⁶(m²-1)²/(UV).
Proof. For two solutions the mean value theorem on Q gives |Δa|≤r_-(p₁|Δa|+p₂|Δb|), |Δb|≤r_+(p₃|Δa|+p₄|Δb|); if they differ, multiplication gives (1-r_-p₁)(1-r_+p₄)≤r_-r_+p₂p₃, contrary to (5.2). In the same way the solution is a Lipschitz function of ℓ. Let ℓ'=ℓ+δ, δ↓0. Then Δa=ϱ_-(δ+P_aΔa+P_bΔb+o(δ)), Δb=ϱ_+(δ+R_aΔa+R_bΔb+o(δ)) with some ϱ_∓∈[0,r_∓]. Solving this linear system and using M_ag_b-M_bg_a=κ (as R_b-P_b=g_b, R_a-P_a=g_a) one finds ΔM/δ=𝓡(a,b;ϱ_-,ϱ_+)+o(1); the determinant is Δ≥1-r_-p₁-r_+p₄-r_-r_+p₂p₃>0 (Δ is bilinear and J≥-|P_bR_a|). Differentiation gives
∂𝓡/∂ϱ_-=M_a(1-ϱ_+g_b)²/Δ², ∂𝓡/∂ϱ_+=M_b(1+ϱ_-g_a)²/Δ²:
the numerator of the first one is (M_a-κϱ_+)(1-R_bϱ_+)+M_bϱ_+(P_a-Jϱ_+), and from the definition of P,R we have P_b=M_ab/M_a-mM_b, R_b=M_bb/M_b-mM_b+b, R_a=M_ab/M_b-mM_a, so M_ag_b=M_aR_b-M_bR_a; with this identity the numerator becomes (1-ϱ_+g_b)(M_a-ϱ_+(M_aR_b-M_bR_a))=M_a(1-ϱ_+g_b)². The second formula is symmetric (M_bg_a=-(M_bP_a-M_aP_b)). So the upper derivative of X is ≤𝓡(a,b;r_-,r_+), and X, being continuous and monotone, is Lipschitz with the supremum. (5.3): κ=W/√d by (4.3), M_a+M_b=1/√d by (1.1). ∎

**5.2. The tree.** Labels are the dyadic s∈[0,1] (they stand for the labels i+s of Theorem A). The level of s is the least n with 2ⁿs∈ℤ; for level n≥1 the parents are s^∓=s∓2^{-n} (levels <n, one of them exactly n-1). Consecutive labels of level n are s=k2^{-n}, t=(k+1)2^{-n}; they are the parents of (s+t)/2. H_0,H_1 (with domains 𝔇_0,𝔇_1) are given; H_s:=max{½(H_{s^-}(a)+H_{s^+}(b)): a∈dom_{s^-}, b∈dom_{s^+}, M(a,b)=x}, dom_s=[α_s,β_s]=[M(α_{s^-},α_{s^+}),M(β_{s^-},β_{s^+})].

**Theorem 5.4.** For every zone and every dyadic s∈(0,1): (S_ℓ) for the parents of s has exactly one solution for each ℓ (so Lemma 5.2 applies), and:
(a) X_s is Lipschitz with constant ≤r̂T^{-3} for all s∈[0,1] (r̂ of the table, r̂≤3.34); so L_{H_s}'≥0.299T³ wherever it exists.
(b) X_s(ℓ)<X_t(ℓ) for all ℓ and s<t.
(c) There are numbers D_n with 0<b-a≤D_nT for the solutions (a,b) belonging to labels of level n≥1, D_n≤C2^{-n}, C absolute. For consecutive s<t of level n≥0: C^{-1}2^{-n}T≤X_t(ℓ)-X_s(ℓ)≤C2^{-n}T for all ℓ.
(d) r̂T^{-3}g(a,b)≤0.03(b-a) if a≤b lie in one and the same dom_s.
(e) If 0<s<1 has level m and n≥m, then [X_{s+2^{-n}}(ℓ)-X_s(ℓ)]/[X_s(ℓ)-X_{s-2^{-n}}(ℓ)]∈[1/8,8].

Proof. The constants come from the procedures `graph` and `levels`; see (C5),(C6) in Appendix A. We use the scaled coordinates; H=(Y_a-Y_b)/2, C=(Y_a+Y_b)/2. For pairs with 0≤H≤C≤1+δ⁺ let c₀,…,c₃ be the suprema of |p̂_a|/H²,|p̂_b|/H²,|r̂_a|/H²,|r̂_b|/H², and c₄ that of |Ĵ|/H⁶; as ĝ,|P̂|,R̂ vanish for H=0 and their H-derivatives at fixed C are combinations of p̂_a,…,r̂_b, we have ĝ≤c₅H³, |P̂|≤c₆H³, R̂≤c₇H³ with c₅=(c₀+c₁+c₂+c₃)/3, c₆=(c₀+c₁)/3, c₇=(c₂+c₃)/3. Also 0≤ŷ-C≤e:=(√3/2)TH² by (4.1).

*Level 1.* X_0 has the constant 1/K (0 if i=0), X_1 the constant r_1=max over 𝔇_1 of the inverse slope of λ_{i+1}/T⁴. (5.2) is checked on Q=𝔇_0×𝔇_1. r_{1/2} is the maximum over a∈𝔇_0, b∈𝔇_1 of 𝓡(a,b;ϱ_-,ϱ_+) with ϱ_-=1/K and ϱ_+=the inverse slope at b (at the end points, where X_1 is constant, ϱ_+ is smaller).

*Induction step.* Suppose (a),(b) hold for labels of level <n, with Lipschitz constant r. Let s<t be consecutive labels of level n-1, u=(s+t)/2, and let (a,b) solve (S_ℓ) for u.
(i) a<b. If a≥b, then P(a,b)≥0≥R(a,b), a≤X_s(ℓ)+rT^{-3}P, b≥X_t(ℓ)-rT^{-3}|R|, so with (b) 0≤a-b<rT^{-3}g(b,a), in scaled form 2H<rc₅H³ (H the half distance of the pair (b,a)), contrary to rc₅H²<2 (checked).
(ii) So P≤0≤R, a=X_s(ℓ+P)≤X_s(ℓ), b=X_t(ℓ+R)≥X_t(ℓ), and
(5.4) X_t(ℓ)-X_s(ℓ)≤b-a≤X_t(ℓ)-X_s(ℓ)+rT^{-3}g(a,b).
(iii) (5.2) is checked on a convex set Q containing all solutions: for n=2,3,4 Q={(a,b)∈dom_s×dom_t: a≤b} with the explicit domains; for n≥5 Q={a≤b≤a+D_nT} with |P_a|≤c₀h², etc. So there is one solution, and by (5.3) X_u has a constant ≤r/(1-r²c₄H⁶/(1-r(c₀+c₃)H²)), H=D_n/2 (for n≤4: with suprema on Q).
(iv) Crossing: X_s(ℓ)≤a+rT^{-3}|P|, X_t(ℓ)≥b-rT^{-3}R, so
[X_u(ℓ)-X_s(ℓ)]/T≥H-e-r|P̂|≥η_nH, [X_t(ℓ)-X_u(ℓ)]/T≥H-rR̂≥η_nH, η_n:=min(1-√3TH/2-rc₆H², 1-rc₇H²) at the largest H; checked: η_1≥0.29, η_n≥0.78 (n≥2), and 1-η_n≤C2^{-n}. This gives (b) for the labels of level n.
(v) Also X_u(ℓ)-X_s(ℓ)≤M(a,b)-a≤(b-a)/2 and X_t(ℓ)-X_u(ℓ)≤b-M(a,b)≤((b-a)/2)(1+√3TH/2), so for the next level, by (5.4), D_{n+1}≤½D_n(1+√3TD_n/4)+r(c₅/8)D_{n+1}³.
A priori, D_n≤S for n≥5, S:=max over consecutive labels σ<τ of level 4 of (sup dom_σ-inf dom_τ) in the coordinate Y: with w:=max|dom_σ| (levels ≤4) we have |dom_u|≤max(|dom_s|,|dom_t|) for all u since M_a,M_b≥0, M_a+M_b=d^{-1/2}≤1, and the corresponding maxima S_n satisfy S_{n+1}≤½S_n+½w+(√3T/8)S_n²; w+(√3T/4)S²<S is checked, so S_n≤S for all n. On [0,S] the function D-r(c₅/8)D³ increases (checked), so the inequality for D_{n+1} gives an explicit bound. The program does this for n=5,…,39; D_40<0.51D_39<10^{-10}, and the same inequalities give D_{n+1}<0.51D_n for all n≥39, D_{n+1}/D_n=½+O(2^{-n}), and a total factor <1+10^{-6} for the remaining constants of (5.3). r̂ is the product.
(c) The upper bounds are clear; the lower bound follows from X_1-X_0≥T(1-δ^--y_c)≥0.54T and X_u-X_s, X_t-X_u≥½η_n(X_t-X_s), Πη_n>0. (e) By (iv),(v) one step changes the quotient by a factor between η_n/ζ_n and ζ_n/η_n, ζ_n=(1+√3TH/2)/(1-rc₅H²/2), and at the level m of s it lies in [η_m/ζ_m,ζ_m/η_m]; the product of all ζ_n/η_n, n≥1, is ≤7.91 (computed for n<40, the rest is <1+10^{-9}). (d) r̂c₅(w/2)²/2≤0.03. ∎
(Values: D_5,D_6,D_8≤0.053,0.027,0.0068 for i=0 and ≤0.173,0.088,0.022 for i≥4.)

**Lemma 5.5 (exchange).** Let s<t, y'∈dom_t, y∈dom_s, y'≤y. Then y'∈dom_s, y∈dom_t and H_s(y)+H_t(y')≤H_s(y')+H_t(y).
Proof. By (b) α_s≤α_t≤y'≤y≤β_s≤β_t. In the variable t=Φ(x) let e^{ℓ} be a supergradient of H_t at a point x∈[y',y] (X_t(ℓ)=x); then X_s(ℓ)≤x, so all supergradients of H_s at points right of x are ≥e^ℓ. Hence (H_s-H_t)∘Φ^{-1} has nonnegative derivative almost everywhere on the interval, and H_s(y')-H_s(y)≥H_t(y')-H_t(y). ∎

For a label s let H_s^*(x)=H_s(max(x,α_s)) for x≤β_s (constant to the left of dom_s); it is nonincreasing.

**Theorem 5.6 (strong inequality; A5(c)).** For all dyadic s,t∈[0,1], a∈dom_s, b∈dom_t: M(a,b)≤β_{(s+t)/2} and
(5.5) H_s(a)+H_t(b)≤2H^*_{(s+t)/2}(M(a,b)).
The same holds for H_s^*, H_t^* and all a≤β_s, b≤β_t in [1,√3]. For s=t there is equality only if a=b.

Proof. The second statement follows from the first one: replacing a by max(a,α_s) and b by max(b,α_t) increases M(a,b) and H^* is nonincreasing.

*Case s=t.* Let H=H_s, X=X_s, and let E(a,b)=2H(M(a,b))-H(a)-H(b) (a≤b in dom_s, M(a,b)∈[a,b]) attain its minimum over {a≤b} at (a,b) with a<b; let {ℓ: X(ℓ)=x}=[ℓ^-(x),ℓ^+(x)] and m=M(a,b). Moving a to the right (t_a decreases) does not decrease E; the one-sided derivatives in t are e^{ℓ^+} in this direction, so ℓ^+(a)≥P(a,b)+ℓ^+(m). Moving b to the left gives ℓ^-(b)≤R(a,b)+ℓ^-(m). Both moves are possible also at the ends of dom_s. Subtracting, ℓ^-(b)-ℓ^+(a)≤g(a,b), and b-a=X(ℓ^-(b))-X(ℓ^+(a))≤r̂T^{-3}g(a,b)≤0.03(b-a) by (a),(d), a contradiction. So the minimum is 0 and is attained only for a=b.

*Case s<t.* Let N be the maximum of the levels of s,t; induction on N. All labels are multiples of 2^{-N}. If t-s=2^{-N}, then s,t are the parents of (s+t)/2 (one of them has level N, the other a smaller level, or N=0), and (5.5) is the definition of H_{(s+t)/2}. Let t-s≥2·2^{-N}. If s has level N let (y₁,y₂) be the maximizing pair for H_s(a), so a=M(y₁,y₂), H_s(a)=½(H_{s^-}(y₁)+H_{s^+}(y₂)); if the level is smaller put y₁=y₂=a, s^-=s^+=s. In the same way b=M(y₃,y₄), t^∓. Then σ₁:=s^-≤σ₂:=s^+≤σ₃:=t^-≤σ₄:=t^+ have levels ≤N-1 and H_s(a)+H_t(b)=½ΣH_{σ_j}(y_j). Let z₁≤z₂≤z₃≤z₄ be the numbers y_j in increasing order. By Lemma 5.5 (applied to neighbours in the wrong order, repeatedly) z_j∈dom_{σ_j} and
(5.6) ΣH_{σ_j}(y_j)≤ΣH_{σ_j}(z_j).
By induction (or by the case of equal labels) H_{σ₁}(z₁)+H_{σ₄}(z₄)≤2H^*_{u'}(M(z₁,z₄)), H_{σ₂}(z₂)+H_{σ₃}(z₃)≤2H^*_{u''}(M(z₂,z₃)), u'=(σ₁+σ₄)/2, u''=(σ₂+σ₃)/2. Put u=(s+t)/2, x=M(M(z₁,z₄),M(z₂,z₃)). If both s and t have level N, then u'=u''=u and by the first case H_u^*(M(z₁,z₄))+H_u^*(M(z₂,z₃))≤2H_u^*(x). If exactly one of them has level N, then u',u''=u∓2^{-N-1} (in some order) are multiples of 2^{-N}, u has level N+1, so u',u'' are its parents, and by definition of H_u the sum is again ≤2H_u^*(x). In both cases x≤β_u. The pairs {y₁,y₂},{y₃,y₄} form one of the three pairings of z₁,…,z₄; so by the four-point inequality (Theorem 3.1) M(a,b)≤x≤β_u, and H_s(a)+H_t(b)≤2H_u^*(x)≤2H_u^*(M(a,b)). ∎

**Corollary 5.7.** Let B_i(x)=sup{H_s^*(x): s∈𝔻∩[0,1], x≤β_s} on [l_i,e_{i+1}]. Then 2B_i(M(a,b))≥B_i(a)+B_i(b) for all a,b∈[l_i,e_{i+1}]. B_i is nonincreasing, continuous on [l_i,e_{i+1}), concave in Φ, and h^B(ℓ):=sup(B_i-e^ℓΦ)=sup_sh_s(ℓ). For all s,t, ℓ:
(5.7) h_s(ℓ)+h_t(ℓ)≤2h_{(s+t)/2}(ℓ)-2e^ℓψ(X_s(ℓ),X_t(ℓ)),
(5.8) h_u(ℓ)≤½(h_s(ℓ)+h_t(ℓ))+e^ℓψ(a,b), if s,t are the parents of u and (a,b) solves (S_ℓ) for u;
(5.9) (h_t-h_s)'(ℓ)=e^ℓ(Φ(X_s(ℓ))-Φ(X_t(ℓ)))>0 for s<t.
In particular s↦h_s(ℓ) is (dyadically midpoint-) concave and s↦H_s^*(x) too.
Proof. The first claim is (5.5). If B_i jumped down at an interior point x, choose a<x<b close to x with M(a,b)>x and get 2B_i(x+)≥B_i(x-)+B_i(x+), a contradiction; at the left end B_i(l_i)=H_0(l_i) because H_s(α_s)≤½(H_{s^-}(α_{s^-})+H_{s^+}(α_{s^+}))≤…≤H_0(l_i). Concavity in Φ: otherwise there are u<v and an affine function A of Φ with A=B_i at u,v and min(B_i-A)<0; for small η>0 the function A_η=A+η(Φ-Φ(u))(Φ-Φ(v)) still has min(B_i-A_η)<0, attained at an interior point x; for the splittings (a,b)=(X(x,-τ),X(x,τ)), X(x,τ)=(x+τ)/√(1-τ²), τ→0, the inequality for B_i gives 2A_η(x)≥A_η(a)+A_η(b), but the right side is 2A_η(x)+2ητ²φ(x)²+o(τ²), a contradiction. h^B=sup h_s: H_s^*(x)-e^ℓΦ(x)≤h_s(ℓ) for all x≤β_s. (5.7): put a=X_s(ℓ), b=X_t(ℓ) in (5.5); the left side is h_s+h_t+e^ℓ(Φ(a)+Φ(b)), the right side is ≤2h_{(s+t)/2}+2e^ℓΦ(M(a,b)). (5.8): h_u(ℓ)=½(H_s(a)+H_t(b))-e^ℓΦ(M(a,b)) and Φ(M)=½(Φ(a)+Φ(b))-ψ. (5.9) is (5.1) and (b). ∎

**A4: PROVED WITH CHANGED CONSTANTS** (Lemma 4.1, 5.1; with a slightly different description of the domains; the slope of λ at a_1 is -682.3T_1³, not about -635T_1³; the other constants are confirmed). **A5: PROVED** (with other domains J_s; the constant k_*≥0.16 is confirmed: L'≥0.299T_i³; B_i has the inequality on [l_i,e_{i+1}]).

## 6. The arcs in one zone (A6)

**6.1. Arcs and optimal labels.** Fix a zone i. For s∈𝔻∩[0,1] let I_s={x∈dom_s: H_s(x)=B_i(x)}, 𝓛_s={ℓ∈ℝ: h_s(ℓ)=h^B(ℓ)} ("s is optimal at ℓ").

**Lemma 6.1.** (a) 𝓛_s is a closed interval, I_s=X_s(𝓛_s) is a compact interval (perhaps empty), and for x∈I_s the numbers ℓ∈𝓛_s with X_s(ℓ)=x are the supergradients (exponents) of B_i at x. (b) If s<t, then every element of 𝓛_s is smaller than every element of 𝓛_t, and every point of I_s is to the left of every point of I_t. (c) If s∉{0,1}, x∈I_s and (a,b) is the maximizing pair in the definition of H_s(x), then a∈I_{s^-}, b∈I_{s^+}. (d) B_i is differentiable at every point of I_s that is an interior point of dom_s at which H_s is differentiable.
Proof. (a) By (5.9) {ℓ: h_t≤h_s} is a closed left half-line for t>s and a closed right half-line for t<s; so 𝓛_s is a closed interval. If ℓ∈𝓛_s and x=X_s(ℓ), then B_i(x)≤h^B(ℓ)+e^ℓΦ(x)=h_s(ℓ)+e^ℓΦ(x)=H_s(x), so x∈I_s, and e^ℓ is a supergradient of B_i at x. Conversely let x∈I_s and e^ℓ a supergradient of B_i at x (B_i is concave in Φ); then h^B(ℓ)=B_i(x)-e^ℓΦ(x)=H_s(x)-e^ℓΦ(x)≤h_s(ℓ), so ℓ∈𝓛_s and X_s(ℓ)=x. (At the end points l_i, e_{i+1} of the interval only s=0 resp. s=1 is concerned, and there the statement follows from Proposition 6.3, whose proof does not use this lemma.) (b) If ℓ∈𝓛_s∩𝓛_t, then (5.7) gives h_{(s+t)/2}(ℓ)≥h^B(ℓ)+e^ℓψ(X_s(ℓ),X_t(ℓ))>h^B(ℓ), impossible. The order follows from (5.9); if ℓ∈𝓛_s, ℓ'∈𝓛_t, then X_s(ℓ)<X_t(ℓ)≤X_t(ℓ'). (c) 2B_i(x)=2H_s(x)=H_{s^-}(a)+H_{s^+}(b)≤B_i(a)+B_i(b)≤2B_i(x). (d) A supergradient of B_i at x is one of H_s. ∎

In scaled form put e^ℓ=c_*e^{-λ}, λ=T⁴λ̂, λ̌=(1-e^{-λ})/T⁴, t̂(Y)=(Φ(√3-TY)-Φ(√3))/T, and for a point x=√3-TY with a value v: F=(c_*Φ(x)-v)/(c_*T⁵). Then h_s(ℓ)=c_*(1-e^{-λ})Φ(√3)+c_*T⁵D_s(λ̂), D_s(λ̂)=max over dom_s of λ̌t̂(Y)-F_s(Y), and (5.7)-(5.9) become
(6.1) D_s+D_t≤2D_{(s+t)/2}-2e^{-λ}ψ̂(X_s,X_t), (6.2) D_u≤½(D_s+D_t)+e^{-λ}ψ̂(a,b), (6.3) D_s-D_t increases strictly in λ̂ for s<t.

**Lemma 6.2.** Let ψ̂_n be the value of ψ̂ at the solution (a,b) of (S_ℓ) for the label 2^{-n-1}, ψ̂_n' the value for the label 1-2^{-n-1}. If 2(D_{1/2}-D_0)+Σ_{n≥1}2^{n+1}ψ̂_n<0 at λ̂, then 0 is the only optimal label at λ̂. If 2(D_{1/2}-D_1)+Σ_{n≥1}2^{n+1}ψ̂'_n<0, then 1 is the only optimal label.
Proof. By concavity in s, (D_s-D_0)/s≤lim_n2^n(D_{2^{-n}}-D_0) for every dyadic s>0, and by (6.2) 2^{n+1}(D_{2^{-n-1}}-D_0)≤2^n(D_{2^{-n}}-D_0)+2^{n+1}ψ̂_n. ∎

**Proposition 6.3 (ends of the gap; certified, `ends`).** With the constants

| i | 0 | 1 | 2 | 3 | 4 | ≥5 |
|---|---|---|---|---|---|---|
| Λ_i^- | 0.1525 | 0.119 | 0.0985 | 0.0922 | 0.0906 | 0.0902 |
| Λ_i^+ | 0.1686 | 0.1468 | 0.1341 | 0.13 | 0.13 | 0.13 |

(i) label 1 is not optimal at λ̂=λ_c; (ii) label 0 is the only optimal label at λ̂=Λ_i^+; (iii) label 1 is the only optimal label at λ̂=Λ_i^-; (iv) λ̂_i(a_i)>Λ_i^+, λ_{i+1}(a_{i+1})/T⁴<Λ_i^-, and Λ_i^->0.09.
Proof (procedure `ends`, statement (C7) in Appendix A). For a point x=√3-TY with a value v write D(λ̂;x)=λ̌t̂(Y)-F.
(i) If b∈𝔇_1, then D_{1/2}(λ_c)≥D(λ_c;M(a_i,b)) with the value ½(H_i(a_i)+H_{i+1}(b)). For a suitable b this exceeds D_1(λ_c)=D(λ_c;x_c) by at least 0.0169, 0.0024, 0.0005, 0.0003 (i=0,1,2,3) and 0.0002 (i≥4).
(ii),(iii) *Upper bound for D_{1/2}(λ̂).* Let (a,b) be the solution of (S_ℓ) for the label 1/2. By Φ(M)=½(Φ(a)+Φ(b))-ψ we have D_{1/2}=𝔊(a,b):=½D(λ̂;a)+½D(λ̂;b)+e^{-λ}ψ̂(a,b), and
∂𝔊/∂t̂(a)=½[λ̌(λ̂-P̂)-λ̌(λ̂_i(a))], ∂𝔊/∂t̂(b)=½[λ̌(λ̂-R̂)-λ̌(λ̂_{i+1}(b))] (here λ̌(·) is the function λ̂↦(1-e^{-λ̂T⁴})/T⁴, λ̂_i(a)=λ_i(a)/T⁴).
b lies between two explicit points of 𝔇_1: for fixed a the function b↦λ̂_{i+1}(b)+R̂(a,b) increases in Y_b (since r_1|r̂_b|<1), and it is <λ̂ at the first and >λ̂ at the second point for all a∈N_i; at the solution it is =λ̂ (or b is the end point x_c). The dependence on b between these points is estimated by the mean value theorem with the small derivative above. The dependence on a: λ̂_i(a')-(λ̂-P̂(a',b)) increases in Y_{a'} with slope ≥K-2 and is ≥0 between the solution a and a_i; so 𝔊(a,b)≤𝔊(a_i,b)+sup φ·(λ̂_i(a_i)-λ̂-|P̂|)²/(4(K-2)) (no correction for i=0).
*The other terms.* D_0(Λ^+)≥D(Λ^+;a_i); D_1(Λ^-)≥D(Λ^-;x_Λ) for a point x_Λ of the graph with λ̂_{i+1}(x_Λ) slightly smaller than Λ^-. ψ̂_1,ψ̂_1' are bounded with explicit bounds for X_{1/2} and X_1 at the values of λ̂ that occur (shifts by |P̂|,R̂≤0.012), ψ̂_2,ψ̂_3,ψ̂_4 in (ii) by the domains of the labels 1/4,1/8,1/16, and all others by ψ̂≤const·H⁴ and the recursion D'≤½D+…+r̂(c₅/8)D'³ of Theorem 5.4 for the nodes with one parent 0 (resp. 1), a geometric series. The sums in Lemma 6.2 are ≤-0.0012, -0.0003, -0.0002, -0.0002, -0.0003 in (ii) and ≤-0.0002, -0.0006, -0.0002, -0.0002, -0.0002 in (iii) (for i=0,1,2,3 and i≥4). (iv) comparison of numbers. ∎

**Proposition 6.4 (A6 for the integer labels).** 𝓛_0=(-∞,ℓ_r], 𝓛_1=[ℓ_q,∞), and with λ̂(ℓ)=(log c_*-ℓ)/T⁴: Λ_i^-≤λ̂(ℓ_q)<λ̂(ℓ_r)≤Λ_i^+, λ̂(ℓ_q)<λ_c. Put r_i=X_0(ℓ_r), q_{i+1}=X_1(ℓ_q). Then I_0=[l_i,r_i] and a_i<r_i<e_i if i≥1 (I_0={1}, r_0=1 if i=0), I_1=[q_{i+1},e_{i+1}] and x_c<q_{i+1}<a_{i+1}. B_i=H_i on [l_i,r_i], B_i=H_{i+1} on [q_{i+1},e_{i+1}], and for r_i<x<q_{i+1} all supergradients e^ℓ of B_i at x satisfy Λ_i^-≤λ̂(ℓ)≤Λ_i^+. If x∈I_s, 0<s<1, and one of the parents of s is 0 (is 1), then the corresponding point a of the maximizing pair satisfies a=1 or a_i<a≤r_i (the point b satisfies q_{i+1}≤b<e_{i+1}).
Proof. The intervals 𝓛_s are ordered (Lemma 6.1), 0 is optimal at Λ_i^+ and 1 at Λ_i^-; this gives the first claims; ℓ_r<ℓ_q since 𝓛_0∩𝓛_1=∅. At λ̂_i(a_i)>Λ_i^+ label 0 is optimal, so a_i∈I_0 and λ̂_i(r_i)≤Λ_i^+<λ̂_i(a_i), i.e. a_i<r_i; λ_i(e_i)=0.09(√3-e_i)⁴<0.09T⁴<Λ_i^-T⁴ gives r_i<e_i. In the same way x_c<q_{i+1} (since λ̂(ℓ_q)<λ_c) and q_{i+1}<a_{i+1}. For r_i<x<q_{i+1} the supergradients lie between ℓ_r and ℓ_q. Last claim: a∈I_0 by Lemma 6.1(c), and ℓ+P(a,b) with ℓ∈𝓛_s is a supergradient of H_i at a (Lemma 5.2), so λ_i(a)=λ(ℓ)+|P(a,b)|≤(Λ_i^++|P̂|)T⁴<λ_i(a_i) (checked for all a∈N_i, b∈𝔇_1; for other b∈dom_{s^+} the pair is closer and |P| smaller, as P_b≤0). If b=e_{i+1}, then λ(ℓ)≤λ_{i+1}(e_{i+1})+R(a,b)≤0.09T_{i+1}⁴+sup_{a∈N_i}R(a,e_{i+1})<Λ_i^-T⁴ (checked; R_a≤0), contradiction. ∎

**6.2. Fine structure inside a zone.** In the following C,c>0 are absolute constants (independent of i,s,n,ℓ): all bounds of Theorem 5.4 are uniform in i, and the scaled functions are smooth on the compact set of the parameters T∈[0,√3-1], 0.19≤Y₂≤Y₁≤1.001. For pairs of this kind, by Proposition 2.1,
(6.4) ψ̂(Y₁,Y₂;T)=κ(Y₁-Y₂)⁴(1+O(Y₁-Y₂)), κ=φ(x)x(√3+x)Y/192, x=√3-TY, for any Y∈[Y₂,Y₁]; c≤κ≤C.
Let s be a label, n≥level(s), and (for fixed ℓ, if the labels exist) p_n=[X_s(ℓ)-X_{s-2^{-n}}(ℓ)]/T, q_n=[X_{s+2^{-n}}(ℓ)-X_s(ℓ)]/T. By Theorem 5.4: c2^{-n}≤p_n,q_n≤C2^{-n}, and since the solution (a,b) for the label s+2^{-n-1} satisfies |a-X_s(ℓ)|+|b-X_{s+2^{-n}}(ℓ)|≤r̂T^{-3}g(a,b)=O(8^{-n})T and M(a,b)=(a+b)/2+O((b-a)²), (b-a)²=O(4^{-n})T²,
(6.5) p_{n+1}=½p_n(1+O(2^{-n})), q_{n+1}=½q_n(1+O(2^{-n})), 1/8≤p_n/q_n≤8 (0<s<1).
Define d_s^+(λ̂)=lim_n2^n(D_{s+2^{-n}}-D_s) (s<1), d_s^-(λ̂)=lim_n2^n(D_s-D_{s-2^{-n}}) (s>0). By (6.1) the first sequence is nondecreasing, the second nonincreasing in n; by (6.2) and (6.4)
(6.6) 0≤d_s^+-2^n(D_{s+2^{-n}}-D_s)≤Σ_{k≥n}2^{k+1}ψ̂(solution for s+2^{-k-1})≤C8^{-n}, 0≤2^n(D_s-D_{s-2^{-n}})-d_s^-≤C8^{-n}.
By concavity s is optimal iff d_s^-≥0≥d_s^+ (one condition for s=0,1). The derivative of D_s in λ̂ is e^{-λ}t̂(X_s) (by (5.1)), so for t=s+2^{-n} (consecutive labels)
(6.7) -C≤(d/dλ̂)[2^n(D_t-D_s)]≤-c, and d_s^± are Lipschitz functions which decrease with rates between c and C.

**Proposition 6.5.** (a) d_s^-(λ̂)>d_s^+(λ̂) for all 0<s<1 and all λ̂. (b) For 0<s<1 of level m, 𝓛_s corresponds to a nondegenerate interval [λ_s',λ_s'']⊂(λ̂(ℓ_q),λ̂(ℓ_r)) with λ_s''-λ_s'≤C8^{-m}; X_s is strictly increasing on 𝓛_s, so I_s=[q_s,r_s] with q_s<r_s, and r_s-q_s≤C8^{-m}T. (c) For consecutive labels s<t of level n: 0<λ̂(r_s)-λ̂(q_t)≤C8^{-n} and c2^{-n}T≤q_t-r_s≤C2^{-n}T. (d) B_i is continuously differentiable on (l_i,e_{i+1}) (for i=0 on (1,e_1)).
Proof. (a) Put δ_n=2D_s-D_{s-2^{-n}}-D_{s+2^{-n}}, w=e^{-λ}. By (6.1) and (6.4) δ_n≥2wκ(p_n+q_n)⁴(1-O(2^{-n})); by (6.2) for the labels s±2^{-n-1}: δ_{n+1}≥½δ_n-wκ(p_n⁴+q_n⁴)(1+O(2^{-n})). Hence, with (6.5),
d_s^--d_s^+=lim_N2^Nδ_N≥2^nδ_n-wκΣ_{k≥n}2^{k+1}(p_k⁴+q_k⁴)(1+O(2^{-k}))≥2^{n+1}wκ[(p_n+q_n)⁴-(8/7)(p_n⁴+q_n⁴)-O(2^{-n})(p_n+q_n)⁴],
since Σ_{j≥0}2^j16^{-j}=8/7. For θ=p_n/q_n∈[1/8,1]: (1+θ)⁴-(8/7)(1+θ⁴)=4θ+6θ²+4θ³-(1+θ⁴)/7≥0.45 (it increases in θ), and the case θ∈[1,8] is symmetric. For n large the bracket is positive.
(b) At λ̂=λ̂(ℓ_r) label 0 is optimal and s is not, so D_s<D_0 and d_s^-≤(D_s-D_0)/s<0; at λ̂(ℓ_q) d_s^+≥(D_1-D_s)/(1-s)>0. So d_s^+ has a zero λ_s' and d_s^- a zero λ_s'' between them, by (a) λ_s'<λ_s'', and s is optimal exactly on [λ_s',λ_s'']. By (6.7) c(λ_s''-λ_s')≤d_s^-(λ_s')-d_s^-(λ_s'')=(d_s^--d_s^+)(λ_s')≤2^mδ_m≤2^{m+1}ψ̂(a,b)≤C8^{-m}, where (a,b) is the solution for s. X_s is strictly increasing on 𝓛_s (induction on the level): if X_s were constant on a nondegenerate interval 𝓛'⊂𝓛_s, then the maximizing pair (a,b) would be the same for all ℓ∈𝓛' (Lemma 5.2) and X_{s^+}(ℓ+R(a,b))=b on 𝓛'. The numbers ℓ+R(a,b) belong to 𝓛_{s^+}: for all b' we have B_i(b')≤2B_i(M(a,b'))-B_i(a)≤2B_i(x)+2e^ℓ(Φ(M(a,b'))-Φ(x))-B_i(a), with equality for b'=b, so e^{ℓ+R(a,b)} is a supergradient of the concave function B_i at b; now use Lemma 6.1(a). If s^+<1 this contradicts the induction hypothesis; if s^+=1, then x_c<q_{i+1}≤b<e_{i+1} is an interior point of 𝔇_1 where X_1 is strictly increasing, a contradiction. The length of I_s is ≤r̂T(λ_s''-λ_s').
(c) r_s corresponds to λ_s' (d_s^+=0) and q_t to λ_t'' (d_t^-=0); λ_t''<λ_s' by Lemma 6.1(b). By (6.6) 2^n(D_t-D_s)≥-C8^{-n} at λ_s' and ≤C8^{-n} at λ_t''; with (6.7) λ_s'-λ_t''≤C8^{-n}. If ℓ_s<ℓ_t are the corresponding values of ℓ, then q_t-r_s=[X_t(ℓ_t)-X_s(ℓ_t)]+[X_s(ℓ_t)-X_s(ℓ_s)]; the first bracket is between c2^{-n}T and C2^{-n}T, the second is ≥0 and ≤r̂TC8^{-n}.
(d) If x is in an arc I_s, the supergradients of B_i at x are the ℓ∈𝓛_s with X_s(ℓ)=x; by (b) (and since X_0, X_1 are strictly increasing where they are not at the ends of 𝔇_0,𝔇_1) there is only one, if x is not an end point of [l_i,e_{i+1}] and x≠1. If x∈(r_i,q_{i+1}) is in no arc, then for every n it lies between two consecutive arcs of labels in 2^{-n}ℤ, and by (c) all supergradients at x differ by at most C8^{-n}T⁴ in ℓ. A concave function that is differentiable everywhere is C¹. ∎

**A6: PROVED** (all constants of the statement for λ(r_i+) confirmed: 0.1686, 0.1468, 0.1341, 0.13).

## 7. The global function (A7)

**7.1. Definition.** B̂:=B_i on [l_i,r_{i+1}] (i≥0, l_0=1), B̂:=c_*Φ on [√3,∞). On the overlap [l_{i+1},r_{i+1}] both B_i and B_{i+1} are H_{i+1} (Proposition 6.4), so B̂ is well defined on [1,∞). Put λ=λ_B̂:=log c_*-L_B̂ and F_B(x)=c_*Φ(x)-B̂(x).

**Lemma 7.1.** B̂ is C¹ on (1,∞), decreasing, concave in Φ; λ is nonincreasing, λ>0 on (1,√3), λ=0 on [√3,∞); B̂<c_*Φ on [1,√3), B̂(1)=½ and B̂≤𝔹 on [1,∞).
Proof. By Proposition 6.5(d) B̂ is C¹ and concave in Φ on (1,√3), λ>0 there since Λ_i^->0. F_B'=-c_*φ(1-e^{-λ})<0 on (1,√3). For i≥1 F_B(l_i)=c_*Φ(l_i)-H_i(l_i)=E_i+c_*∫_{l_i}^{a_i}φ(1-e^{-λ_i})dx is >0 and ≤CT_i⁵, and λ≤λ_i(l_i)≤CT_i⁴ to the right of l_i. So F_B decreases to 0 at √3, F_B>0 on [1,√3), and B̂ and its derivative are continuous at √3. B̂≤𝔹: by induction H_s≤𝔹 on dom_s for all labels (4.3 and the inequality for 𝔹); for x<α_s, H_s^*(x)=H_s(α_s)≤𝔹(α_s)≤𝔹(x); and c_*≤c. ∎

**7.2. Derivatives of E.** For 1≤a<b let m=M(a,b), E(a,b)=2B̂(m)-B̂(a)-B̂(b). From 2M_aφ(m)=φ(a)e^P, 2M_bφ(m)=φ(b)e^R:
(7.1) ∂_bE=c_*φ(b)[e^{-λ(b)}-e^{R-λ(m)}]: E increases in b where R(a,b)<λ(m)-λ(b) (V>0), decreases where >;
(7.2) ∂_aE=c_*φ(a)[e^{-λ(a)}-e^{P-λ(m)}]: E increases in a where λ(a)<λ(m)-P(a,b);
(7.3) along the curve M(a,b)=m, V>0 (a increasing, b decreasing): dE/da=c_*φ(a)[e^{-λ(a)}-e^{-λ(b)-g(a,b)}]: E decreases where λ(a)>λ(b)+g(a,b).
If V≤0, then M_b≤0 and E increases in b. Since λ(b)≤λ(m) (m<b), (7.1) gives: E increases in b wherever V>0 and R(a,b)<0.

**7.3. Easy pairs.** (i) If m≥√3: 2B̂(m)=2c_*Φ(m)≥c_*Φ(a)+c_*Φ(b)≥B̂(a)+B̂(b) (known fact). (ii) If m≤a: E>0 or a=b, by monotonicity; in particular if a≥√3>m. (iii) If a,b∈[l_i,r_{i+1}]: E≥0 by Corollary 5.7.
So let i≥0, l_i≤a<l_{i+1}, b>r_{i+1}, m<√3 ("far pairs"). Unit T=T_i, a=√3-TY₁, b=√3-TY₂, y=ŷ(Y₁,Y₂), ρ=T_{i+1}/T_i.

Bounds used in the programs (all follow from Section 6; Λ^±=Λ_i^±, y_Λ=the coordinate of the point of the graph of Lemma 5.1 with λ̂=Λ^-, y_Λ≤Y(q_{i+1})):
(B1) λ≤Λ_{i+1}^+T_{i+1}⁴ to the right of r_{i+1}; λ≤Λ^+T⁴ to the right of r_i.
(B2) λ(x)/T⁴≥λ_low(Y): =Λ^- for Y≥y_Λ, =λ_{i+1}(x)/T⁴ for Y(e_{i+1})≤Y≤y_Λ, =0 for smaller Y. (For x∈(r_{i+1},e_{i+1}]: if ℓ is the exponent with X_0(ℓ)=x in zone i+1, then the maximum point of B̂-e^ℓΦ is ≥X_0(ℓ)=x, so L(x)≤ℓ. In the program Y(e_{i+1}) is replaced by a slightly smaller number; for the points x>e_{i+1} concerned λ_{i+1}(x)<0.09T_{i+1}⁴<Λ_{i+1}^-T_{i+1}⁴≤λ(x).)
(B3) F:=F_B/(c_*T⁵), as a function of t̂(Y), is convex, nondecreasing, and 0 at Y=0. Upper bounds: F≤F_{i+1} on 𝔇_1; F≤F' at every point with a value ½(H(a')+H(b')) of a tree; chords between such points (y_c; a point of label 3/4; a point y_2 of label 1/2 with a'=a_i; a_i; and between √3 and a_{i+1}). Lower bounds: tangents at points of I_{i+1}; F≥λ̌t̂-D^{up}(λ̂), D^{up}=max(D_0,D_{1/2},D_1)+Σ_{n≥2}sup ψ̂ (sup over nodes of level n), by (6.2); F(Y)≥F_i-Λ̌^+(t̂(1)-t̂(Y))-(λ̂_i(a_i)-Λ^+)²φ/(2K) for a point right of r_i; and the analogous bound to the right of r_{i+1}.

**Lemma 7.2 (a∈I_i∩N_i=[l_i,r_i]).** For all b>r_{i+1} with m<√3: E(a,b)≥0, with equality iff b>√3, m∈I_{i+1} and (a,b) is the maximizing pair of Lemma 5.1(b).
Proof. (1) m∈[x_c,e_{i+1}]: here b>√3, because Y₂=2C-Y₁≤2y_c-Y₁<0, and 2B̂(m)≥2H_{i+1}(m)≥H_i(a)+c_*Φ(b)=B̂(a)+B̂(b). Equality means B̂(m)=H_{i+1}(m), i.e. m∈[q_{i+1},r_{i+1}], and maximality. (2) m∈(e_{i+1},x_E]: again 2H_{i+1}(m)≥H_i(a)+c_*Φ(b) by Lemma 5.1(b); and B̂-H_{i+1} is ≥0 at e_{i+1} and increases on [e_{i+1},x_E], because there λ_{i+1}<0.09T_{i+1}⁴<Λ_{i+1}^-T_{i+1}⁴≤λ (note x_E<q_{i+2}). So E>0. (3) b≥b_R: by Lemma 5.1(c) R<0 as long as V>0, m<√3, so E increases in b, and at b_R we are in case (1) or (2). (4) m<x_c. The program finds Y_x<ρ (|Y_x|<0.2) such that R̂(Y₁,Y₂)+Λ_{i+1}^+ρ⁴<λ_low(y) for all Y₁∈Y(N_i), Y₂∈[Y_x,ρ]; by (7.1), (B1) E increases in b on this range of b, starting from b=r_{i+1}, where E≥0 (7.3(iii)); so E>0 there. For the remaining Y₂<Y_x: put 𝒢(y)=½(F(a)+F(b))-ψ̂(Y₁,Y₂), so E=2c_*T⁵(𝒢(y)-F(y)). For fixed a, d𝒢/dt̂(y) is the λ̌-value of R̂+λ̂(b)≥R̂, and 𝒢(y_c)≥F_{i+1}(y_c) by (1). By (B3) F(y)≤F_{i+1}(y_c)+∫S dt̂ with S=the slopes of the chords. The program checks that ∫_{y_c}^{y}(λ̌(R̂)-S)dt̂>0 for all y∈(y_c,y_x], uniformly for Y₁∈Y(N_i) (60 bins; the first integrand is positive). ∎

**Lemma 7.3 (Y₄≤Y₁<Y(r_i)).** With Y₄=0.96, 0.92 (i=0,1), 0.88 (i≥2): E>0 for all b>r_{i+1}.
**Lemma 7.4 (y₅≤Y₁≤Y₄).** With y₅=0.4461, 0.335, 0.305, 0.302, 0.30 (i=0,1,2,3; ≥4): E>0 for all b>r_{i+1}.
Proof of both. Fix Y₁ and let Y₂ run from ρ to smaller values (b from r_{i+1} to the right). The program (`far`, procedure `sweep`) distinguishes boxes in (Y₁,Y₂):
- *first part*: as long as R̂+Λ_{i+1}^+ρ⁴<λ_low(y) on all boxes since Y₂=ρ, E increases in b, so E(a,b)>E(a,r_{i+1})≥0;
- *R<0*: E increases in b on every interval of b on which R<0 (or V≤0); at its left end E>0 by the other cases (R is continuous and there R≥0, or b=r_{i+1}). Once R̂<0 on a box, the program continues with the sign of R_b (numerator of β): R stays negative while R_b<0. The sweep ends when V<0 or m>√3 on a box (then use 7.2 and 7.3(i));
- *all other boxes* for Lemma 7.4: F(Y₁)+F(Y₂)-2F(y)-2ψ̂(Y₁,Y₂)>0 is verified with the bounds (B3), i.e. E>0 (the left side divided by Y₁⁵ is ≥2.9·10^{-6} for i=0, and ≥0.0083, 0.0104, 0.0093, 0.0088 for i=1,2,3, ≥4);
- *all other boxes* for Lemma 7.3 (Y₁∈[Y₄,1]): λ_low(y)-P̂(Y₁,Y₂)>Λ^+ and R_a<0 are verified. Let (a,b) be a point with R(a,b)≥0 not in the first part. Move a to the left with fixed b. As long as the points (a',b) are in such boxes, E increases in a' by (7.2) and (B1), and R(a',b)≥R(a,b)≥0. So we arrive either at a'=r_i, where E≥0 by Lemma 7.2, or at a point of the first part, where E>0; hence E(a,b)>0. ∎

**Lemma 7.5 (Y(l_{i+1})<Y₁≤y₅).** Here a∈I_{i+1}, a<l_{i+1}, and E>0 for all b>r_{i+1}.
Proof. y₅<y_Λ, so a∈(q_{i+1},l_{i+1}). We may assume V>0 (7.2). Move a to the right on the curve M=m. Then h decreases, V=1-ah increases (d(ah)=da[h-(a/2)(1+U/V)]<0 since h<1/a<a), and we stop at a'=l_{i+1} or when the curve reaches the diagonal. We show λ(a')>λ(b')+g(a',b') on the way; then by (7.3) E decreases, so E(a,b)>E(end point)≥0: at the diagonal E=0, and at a'=l_{i+1}∈I_{i+1}∩N_{i+1} use 7.3(iii) (b'≤r_{i+2}) or Lemma 7.2 for the zone i+1. Checked facts, with T'=√3-a'∈T·[Y(e_{i+1}),y₅]: (A) λ(a')≥0.48T'⁴ (Lemma 4.1 at l_{i+1}, λ_{i+1}/(√3-x)⁴ increases to the left near N_{i+1}, and direct check farther left); (B) sup_bg(a',b)<0.4764T'⁴; (C) g(a',b)+Λ_{i+1}^+T'⁴<0.48T'⁴ for b≤√3; (D) k_{min}(Y₁-Y₂)>ĝ(Y₁,Y₂) for both points in [Y(e_{i+1}),y₅], where k_min is a lower bound of the slope of λ_{i+1}. (B) covers b'≥√3 (λ(b')=0); (C) covers r_{i+1}≤b'≤√3, by (B1) and T_{i+1}<T'; (D) covers b'≤r_{i+1} (then b'∈I_{i+1}).
(For (B): g_b=h²[a(3-a²)-4h(a²-1)-4ah²]/(UV), by Lemma 1.1, changes its sign once from + to -; the program evaluates ĝ(1,Y₂;T') on -1.45≤Y₂≤1 and checks g_b<0 at Y₂=-1.45.) ∎

**7.4. Points a<1.** Let B̃=B̂ on [1,∞), B̃(x)=K(x)=1/(1+x²) on [0,1], B̃=1 on (-∞,0]. B̃ is continuous and nonincreasing, and B̃≤K on [0,∞) (B̂≤𝔹≤K).

**Lemma 7.6 (certified: `left_region.py`).** 2B̃(M(a,b))>B̃(a)+B̃(b) for all 0≤a<1, b>a with M(a,b)>1.
Proof. (a+b)²>4+(b-a)² iff ab>1; so 0<a<1<1/a<b, and m²-1=4(ab-1)/(4+(b-a)²), m≤√(1+a²) (the maximum over b, attained for V=0, b=a+2/a). E:=2B̂(m)-K(a)-B̂(b).
*(1) 0.75≤a<1, b≤3.42.* ∂_aE=-2c_*φ(m)e^{-λ(m)}M_a+2a/(1+a²)². By (B1) λ(m)≤0.1686(√3-1)⁴<0.04843, and the program checks c_*φ(m)e^{-0.04843}U/d^{3/2}>2a/(1+a²)² for all a∈[0.75,1], 1/a≤b≤3.42. So E decreases in a up to a=1 (ab>1 stays true), and E(a,b)>E(1,b)≥0 by Section 7.3 and Lemma 7.2.
*(2) 0.4≤a≤0.75, b≤a+2/a.* F_B=c_*Φ-B̂ is convex in Φ, F_B(1)=E_0, F_B(a_1)=E_1, and F_B is decreasing in x; let e(m) be the chord on [1,a_1] and E_1 for m≥a_1. Checked: 2(c_*Φ(m)-e(m))-K(a)-c_*Φ(b)>0.
*(3) 0<a≤0.4, b≤a+2/a.* With β=ab∈(1,2+a²]: ½-B̂(m)≤c_*φ(1)(m-1)≤c_*φ(1)·2(β-1)a²/(4a²+(β-a²)²), 1-K(a)=a²/(1+a²), and B̂(b)≤c_*Φ(b)≤c_*e^{-b²/2}/b=a²·c_*be^{-b²/2}/β²≤a²·2.5c_*e^{-3.125β²}/β (b=β/a≥2.5β, and be^{-b²/2} decreases for b>1). So E/a²≥1/(1+a²)-4c_*φ(1)(β-1)/(4a²+(β-a²)²)-2.5c_*e^{-3.125β²}/β, and this is checked to be ≥0.0064 for 0≤a≤0.4, 1≤β≤2.16.
*(4)* If b>a+2/a (V<0), then m decreases in b, so E increases in b, starting from E>0 at b=a+2/a (for a≥0.75 only b>3.42>a+2/a is concerned, starting from b=3.42). ∎

**Theorem 7.7 (A7).** B̃ satisfies 2B̃(M(a,b))≥B̃(a)+B̃(b) for all real a,b. Consequently c=c_* and 𝔹=B̂ on [1,∞). Moreover, for a<b with 1<M(a,b)<√3 there is equality 2𝔹(M(a,b))=𝔹(a)+𝔹(b) only if either a,b∈[l_i,r_{i+1}] for some i, or a∈I_i∩N_i, b>√3, M(a,b)∈I_{i+1} and (a,b) is the pair of Lemma 5.1(b).
Proof. a,b≥1: Sections 7.2-7.3, Lemmas 7.2-7.5 (every a∈[1,√3) is in one of the intervals [l_i,l_{i+1})). Let 0≤a<1, b≥a. If M(a,b)>1: Lemma 7.6. If M(a,b)≤1: 2B̃(M)=2K(M)≥K(a)+K(b)≥B̃(a)+B̃(b). If x=M(a,b)>0 and a<0, then a=X(x,-τ), b=X(x,τ) with x<τ<1, and b=X(x,τ)>X(x,x), 2B̃(x)≥B̃(0)+B̃(X(x,x))≥B̃(a)+B̃(b). If x≤0, B̃(x)=1. So B̃ is one of the functions over which 𝔹 is minimal: 𝔹≤B̃. With B̂≤𝔹 (Lemma 7.1) 𝔹=B̂ on [1,∞), and c=c_*. The equality statement: the strict inequalities in the Lemmas; for a<1 (then 𝔹(a)≤K(a)=B̃(a), 𝔹=B̃ on [1,∞)) Lemma 7.6 is strict; negative a does not occur for M(a,b)>1. ∎

**A7: PROVED** (certified computation; the statement about B̂ and the minimum principle were replaced by monotonicity arguments).

## 8. Proof of Theorem A; the claims A8

**8.1. The arcs.** For s∈𝔻∖ℤ, i=⌊s⌋, let I_s be the arc with label s-i of the zone i (Proposition 6.5); I_0={1}; for an integer i≥1 let I_i=[q_i,r_i] (q_i from the zone i-1, r_i from the zone i; q_i<a_i<r_i, Proposition 6.4). On I_i 𝔹=H_i, on I_s, s∉ℤ, 𝔹=H_s.

**Item 1.** q_s<r_s for s>0 and r_s<q_t for s<t: Propositions 6.4, 6.5(b), Lemma 6.1(b). I_s⊂(1,√3) for s>0 (α_s>1 since M(1,b)>1 for b>1). r_i→√3 since √3-r_i≤T_i→0. Density: a point of [r_i,q_{i+1}] has distance ≤C2^{-n} from an arc of level ≤n (Proposition 6.5(c)). ∎

**Proposition 8.1.** Let a<b, a,b∈[l_i,r_{i+1}], x=M(a,b), 2𝔹(x)=𝔹(a)+𝔹(b). Then x∈I_s for a non-integer s∈(i,i+1), and (a,b) is the maximizing pair in the definition of H_s(x) (so a∈I_{s^-}, b∈I_{s^+}).
Proof. *Step 1: a and b lie in arcs.* Suppose that a∈(r_i,q_{i+1}) is in no arc. Let f=𝔹∘Φ^{-1} (increasing, concave, C¹ in t=Φ), and let τ(t)=Φ(M(Φ^{-1}(t),b)). By (1.2) τ''=-½e^PP_a/φ(a), and P_a>0 for a<b≤√3 (Lemma 1.1); so τ''≤-2c' near t_a=Φ(a), c'>0. For large n let s'<t' be consecutive labels of level n with a₁:=r_{s'}<a<a₂:=q_{t'}; t_j=Φ(a_j), t_a=ϑt₁+(1-ϑ)t₂, 0<ϑ<1. Then τ(t_a)≥ϑτ(t₁)+(1-ϑ)τ(t₂)+c'ϑ(1-ϑ)(t₁-t₂)², and with f'≥c''>0 and concavity f(τ(t_a))≥ϑf(τ(t₁))+(1-ϑ)f(τ(t₂))+c'c''ϑ(1-ϑ)(t₁-t₂)². On the other hand f(t_a)≤ϑf(t₁)+(1-ϑ)f(t₂)+ϑ(1-ϑ)ω(t₁-t₂), where ω is the oscillation of f'=e^L on the gap. Hence
E(a,b)≥ϑE(a₁,b)+(1-ϑ)E(a₂,b)+ϑ(1-ϑ)(t₁-t₂)[2c'c''(t₁-t₂)-ω].
E≥0, t₁-t₂≥c_i2^{-n}, ω≤C8^{-n} (Proposition 6.5(c)); so E(a,b)>0 for n large, a contradiction. The same proof works for b, with R_b>0.
*Step 2.* Let a∈I_σ, b∈I_τ (labels of the zone i, in [0,1]), σ≤τ. By (5.5) 2𝔹(x)=H_σ(a)+H_τ(b)≤2H_u^*(x)≤2𝔹(x), u=(σ+τ)/2. If σ=τ, equality in (5.5) gives a=b, excluded. So σ<τ; x≥α_u (otherwise 𝔹(x)=H_u(α_u)≤𝔹(α_u)<𝔹(x)), so x∈I_u. Let N be the maximal level of σ,τ. If τ-σ=2^{-N}, then σ,τ are the parents of u, and (a,b) is the maximizing pair (unique by Lemma 5.2). If τ-σ>2^{-N}, look at the proof of (5.5): y₁<y₂ lie in the arcs of the parents of σ if σ has level N, etc. (Lemma 6.1(c)). If both labels have level N, then y₁<y₂, y₃<y₄, y₁<y₃, y₂<y₄, y₁<y₄ and either y₂≤y₃ (pairing (12|34), z₁<z₂ and z₃<z₄) or y₃<y₂ (then σ^+=τ^-, pairing (13|24), z₁<z₂, z₃<z₄). If only σ has level N, then z=(y₁,y₂,b,b) with y₁<y₂<b (σ^+<τ), pairing (12|34); similarly if only τ has level N. In all cases Theorem 3.1 is strict: M(a,b)<M(M(z₁,z₄),M(z₂,z₃)), and since H_u is strictly decreasing on dom_u, (5.5) is strict; contradiction. ∎

**Item 2.** x∈I_{i+1}: the pair (a,b) of Lemma 5.1(b) satisfies 2𝔹(x)=H_i(a)+cΦ(b)≤𝔹(a)+𝔹(b)≤2𝔹(x), so it is extremal, a∈N_i with 𝔹(a)=H_i(a), i.e. a∈I_i, and b>√3. x∈I_s, s∉ℤ: the maximizing pair of H_s(x) is extremal and a∈I_{s^-}, b∈I_{s^+} (Lemma 6.1(c)). By Theorem 7.7 and Proposition 8.1 every extremal splitting of a point of (1,√3) is of one of these two forms, for an arc that contains x; the arcs are disjoint and the pairs unique. So there is exactly one extremal splitting on the arcs, and none outside. ∎

**Item 3.** The two formulas for 𝔹 are the definitions of H_{i+1}, H_s together with Item 2 and the inequality for 𝔹. If a>1, the maximizing pair is a minimum of E≥0 at which 𝔹 is differentiable (b≥√3 or b in an arc), so (7.1),(7.2) vanish: λ(b)=λ(x)-R, λ(a)=λ(x)-P, i.e. L(b)-L(a)=R-P=g(a,b). *Analyticity:* H_{i+1} is analytic with λ_{i+1}'<0 on J_{i+1}⊃I_{i+1} (interior). For s∉ℤ, by induction on the level: near ℓ∈𝓛_s the system (S_ℓ) is analytic, because the points a,b belong to I_{s^∓} and are not end points of 𝔇_0,𝔇_1 (Proposition 6.4), where X_{s^∓} are analytic with derivatives ϱ_∓≥0 (X_0≡1 if i=0) and ϱ_+>0. Its Jacobian determinant is Δ>0 (Lemma 5.3), so a,b,X_s are analytic in ℓ, and X_s'=𝓡(a,b;ϱ_-,ϱ_+)≥𝓡(a,b;0,ϱ_+)=M_bϱ_+/(1-R_bϱ_+)>0. So L=X_s^{-1} is analytic near I_s with 0<L'<∞, and 𝔹''+x𝔹'=-φe^LL'<0. *Finite sum:* by induction: 𝔹(1)=½, p_0=1; on I_{i+1} 𝔹(x)=½(𝔹(a)+cΦ(b)) gives p_{i+1}=p_i/2 and total weight ½(1-p_i)+½=1-p_{i+1}; on I_s p_s=½(p_{s^-}+p_{s^+}), so p is affine on [i,i+1]: p_s=2^{-i}(1-(s-i)/2). All b_j>√3 (Item 2). ∎

**Item 4.** 𝔹-ℓ≥0 by concavity in Φ. On the gap 𝔹-ℓ≤(oscillation of e^L)·|Φ(r_s)-Φ(q_t)|≤C8^{-n}T_i⁴·C2^{-n}T_i, by Proposition 6.5(c). The other two bounds are Proposition 6.5(b),(c). (So 𝔹-ℓ≤C16^{-n}T_i⁵.) ∎

**Item 5.** 𝔹∈C¹(1,∞): Lemma 7.1. *Corner:* 𝔹≤K on [0,1], 𝔹(1)=K(1)=½, so for x<1 (𝔹(1)-𝔹(x))/(1-x)≥(K(1)-K(x))/(1-x)→K'(1)=-½. And 𝔹'(1+)=-cφ(1)e^{-λ(1+)}, λ(1+)=λ(ℓ_r)≤0.1686(√3-1)⁴<0.04843 (zone 0), so 𝔹'(1+)≤-0.780066·0.95272<-0.743. *L:* continuous and nondecreasing on (1,√3). Let 𝒦=(1,√3)∖∪I_s. In the zone i the set 𝒦 is for every n contained in 2ⁿ gaps of level n, and L maps each of them onto an interval of length ≤C8^{-n}; so |L(𝒦∩zone i)|≤C4^{-n}→0 and |L(𝒦)|=0. On every I_s, s>0, L is Lipschitz (analytic near I_s). So L maps null sets to null sets; being continuous, monotone and bounded it is absolutely continuous (Banach-Zaretskii). ∫_𝒦L'dx=|L(𝒦)|=0, so L'=0 almost everywhere on 𝒦. *Positive measure:* an interval between two arcs contains gaps G of level n for all large n (in one zone i); |G|≥c2^{-n}T_i, and the arcs in G have total length ≤Σ_{m>n}2^{m-n}C8^{-m}T_i≤C8^{-n}T_i<|G| if n is large. ∎

**Item 6.** Proposition 4.2, (4.4), 4.2 and Theorem 7.7 (c=c_*); a_i∈I_i by Proposition 6.4 (a_0=1). The value: 1.286112477438938997772 (error <10^{-21}). ∎

**Certified position of the first arcs.** From a_i<r_i<e_i, x_c<q_{i+1}<√3-T_iy_Λ and the numbers of `zones_log.txt`:
I_1: 1.40116<q_1<1.40535, 1.407506<r_1<1.407670; I_2: 1.61357<q_2<1.62005, 1.633389<r_2<1.633642; I_3: 1.69889<q_3<1.70097, 1.709467<r_3<1.709526.
This implies the inclusions of the statement: [1.40548,1.40750]⊂I_1⊂[1.40050,1.40775], [1.6207,1.6333]⊂I_2⊂[1.6069,1.6338], [1.7021,1.7094]⊂I_3⊂[1.6970,1.7096].

**A8.** (a) An arc of level n+1 in a gap G of level n lies in the open gap, so its length is <|G|; it is ≤C8^{-n}T_i, and |G|≥c2^{-n}T_i, so θ_n≤C4^{-n}. (b) Proposition 6.5(a),(b): if I_s were a point, then d_s^-=d_s^+ at some λ̂, and the proof of (a) gives (8/7)(D⁴+D'⁴)≥(D+D')⁴(1-o(1)) for the neighbouring points X_{s∓2^{-n}}(ℓ), with 1/8≤D/D'≤8, which is impossible. (The stated ratio bounds ½…2 were not needed; my certified bound for the ratio is 8.) (c) B_i^{(n)}≤𝔹 on D_i, since 𝔹 is a majorant which is concave in Φ; B_i^{(n)}≥H_s=𝔹 on the arcs of level ≤n; on a gap of level n B_i^{(n)} is at least the chord ℓ, so 𝔹-B_i^{(n)}≤𝔹-ℓ≤C16^{-n}T_i⁵ by Item 4. ∎

**A8: PROVED.** **Theorem A: PROVED**, all items (with certified computations).

## 9. Remarks

1. *What was not used or not examined.* The inequalities (A'),(B'),(FI) of A2 (another reduction), the minimum principle of A7 (replaced by monotonicity in one variable), the domains J_s of A5 (mine are the ranges of the maps X_s). The claims about these objects in the statements file are therefore neither confirmed nor refuted, except as said in the text.
2. *Changed constant:* the slope of λ_1 at a_1 is -682.3T_1³ (checked independently: dλ/dx=(∂_bR/∂_bM)(1,b_0)=-23.3252…); the value -635T_1³ is attained near x=1.4072.
3. *Constants of the statement which are confirmed:* λ(r_i+)≤0.1686T⁴, 0.1468T⁴, 0.1341T⁴, 0.13T⁴; 𝔹'(1+)<-0.74; the numbers T_j, z_j, c; the positions of I_1,I_2,I_3; k_*≥0.16 (I get 0.299); slope of λ_{i+1} on my J_{i+1} ≤-0.30T_i³ (statement: -0.265).
4. *Level.* Level 1: no key lemmas were requested.

## Appendix A. The certified statements

All programs use closed boxes that cover the stated domains. `ivec.py`: IEEE double intervals with outward rounding by one unit after each of + - * / √ (these operations are correctly rounded). `scaled.py`: python-flint `arb` balls, 120-700 bits, formulas (4.1) and Lemma 1.1; series for s₅,t₆,u with explicit tails; ψ̂ by the closed formula with the complementary error function if T is a number, and for T∈[0,0.00004] by |ψ̂-½φ(√3)CH⁴|≤T·𝒦·H⁴/3: by Proposition 2.1 ψ̂=∬H'²·A(T)(2√3C'+T(3H'²-C'²)) with A=φ(M)μ/(4d^{7/2}), and |A(T)(2√3C'+T(3H'²-C'²))-(3/2)φ(√3)C'|≤T𝒦, 𝒦:=sup(|A'|·2√3|C'|+|A||3H'²-C'²|).

(C1) `four_point.py`: Lemma 3.3: A(T,y,θ)≥0.165 and B(T,y,θ)≥0.174 on [0,0.7321]×[0,1]². 64000 boxes.

(C2) `chain.py`: Proposition 4.2 and (4.4) (enclosures of z_0^±, T_j, z_j for j≤10, the intervals for j≥7 and j≥10, c_*).

(C3) `leftfun.py`: the list of inequalities in the proof of Lemma 4.1.

(C4) `zone.py`, `graph`: Lemma 5.1. For ζ in the closed interval [ζ_c,ζ_E] (240 boxes), b=√3-T(1-2ζ), all Y_a in the ball that contains Y(a(b)), all ϱT³∈[0,1/K]: 0.09<ĝ(Y_a,Y_b)/Y_a⁴<0.48; M_b>0; M_b-ϱκ>0; 1+ϱg_a>0; k:=(-R_b+ϱJ)/((M_b-ϱκ)T³)>0; near N_{i+1}: kY-4λ̂_{i+1}>0. For a∈N_i, |Y_b-(1-2ζ)|≤0.008: 0.095<ĝ<0.479 and K>|ĝ-derivatives|: K>|p̂_a-r̂_a|+|p̂_b-r̂_b|M_a/M_b. At ζ_R=ζ_E-0.004: R̂<0 for all a∈N_i, Y(x_E)<ŷ(1-δ^-,1-2ζ_R), and R_b<0 for b≥b_R until V<0 or M>√3.

(C5) `graph`: r_1=max 1/k over the boxes that meet 𝔇_1, r_{1/2}=max over the same boxes of 𝓡 (ϱ_-=1/K, ϱ_+=1/k, a∈N_i), Δ>0 for all smaller ϱ_∓, and (5.2) for the label 1/2 on N_i×𝔇_1.

(C6) `levels`: for the labels of level 2,3,4 (5.2) on {a≤b}∩dom×dom, r̂c₅H²<2, η>0, the constants (5.3); w+(√3T/4)S²<S; for n=5,…,39 (5.2), η_n>0, (5.3) and the recursion for D_n; D_40<0.51D_39; Πζ_n/η_n<8; r̂c₅w²/8≤0.03.

(C7) `ends`: Proposition 6.3 (i)-(iv); Λ^++|P̂(a,b)|<λ̂_i(a_i) for a∈N_i, b∈𝔇_1; R̂(a,e_{i+1})+0.09ρ⁴<Λ^- for a∈N_i.

(C8) `far`: Lemma 7.2(4) (Y_x; ∫(λ̌(R̂)-S)dt̂>0 on 60 bins), Lemma 7.3 (24 boxes in Y₁, steps 0.02 in Y₂, bisection), Lemma 7.4 (60 boxes in Y₁, steps Y₁/40, bisection), Lemma 7.5 (A)-(D).

(C9) `left_region.py`: Lemma 7.6 (three regions, 100+274+601 boxes after bisection).

Order of the runs: `chain.py`, `leftfun.py`, `run_zones.py` (about one minute), `left_region.py`, `four_point.py`. Logs: `chain_log.txt`, `leftfun_log.txt`, `zones_log.txt`, `left_region_log.txt`.

## Appendix B. Independent tests (not part of the proof)

1. All derivative formulas (Lemma 1.1, Lemma 3.3) against difference quotients with 40 digits. 2. K₁,K₂ and the four-point inequality on random 4-tuples. 3. The function B̂ was computed in floating point from trees of level 5 in the zones 0-4 (label functions checked against exact values to 10^{-11}); on 12 million random pairs (a,b), including a<1 and b>√3, min E=-7.7·10^{-9}, which is the size of the error of the level 5 approximation. 4. The bounds (B2),(B3) and the upper bounds of D_0,D_{1/2},D_1 used by the programs were compared with these numerical functions at sample points in the zones 0-4: the inequalities hold up to 4·10^{-11}, the size of the floating point error (D_1 was compared only for λ̂≤λ_c, because the program uses the restricted domain 𝔇_1). The strong inequality (5.5) was tested on random points for all labels of level ≤4 in the zones 0,1,3 (violations ≤3·10^{-8}, interpolation error), and the composition formula of Lemma 5.3 against numerical derivatives (agreement to 5 digits). 5. The values λ̂(r_i), λ̂(q_{i+1}) found numerically: 0.1637, 0.1536 (i=0); 0.1450, 0.1224 (1); 0.1314, 0.1011 (2); 0.1275, 0.0946 (3); 0.1267, 0.0932 (4).

(End of the report. Last revision: 29 December 2026, 19:24 Pacific time.)
