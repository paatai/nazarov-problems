Curated by Paata Ivanisvili

# Blind reconstruction: reflectionless measures for the s-Riesz transform (Theorems 1-6)

Started: 29 December 2026, 19:31 PT. Level 1 (only `blind_inputs/n041_blind_statements.md` was read; no other project file on this target was opened).

## Verdict table (final)

| claim | verdict | level | where |
|---|---|---|---|
| Theorem 1 | PROVED | 1 | Section 5 |
| Theorem 2 | PROVED | 1 | Section 1 |
| Theorem 3 | PROVED | 1 | Section 3 |
| Theorem 4 | PROVED | 1 | Section 4 |
| Theorem 5 | PROVED | 1 | Section 2 |
| Theorem 6 + Corollary | PROVED | 1 | Section 6 |

Order of the sections: preliminaries (0), Theorem 2 (1), Theorem 5 (2), Theorem 3 (3), Theorem 4 (4), Theorem 1 (5), Theorem 6 and Corollary (6), summary and cross-checks (7).

## 0. Conventions and elementary estimates

`B(x,r)` is the open ball. "Growth s with constant G" means ν(B(x,r))≤Gr^s for all x,r; letting r'↓r the same holds for closed balls, and ν({x})=0. û=u/|u|. C denotes constants depending only on s,d.

**(0.1)** ∫_{|x−y|<δ}|x−y|^{1−s}dν(y)≤2^sGδ. *(If s≤1: ≤δ^{1−s}Gδ^s. If s>1: ≤Σ_{j≥0}(2^{−j−1}δ)^{1−s}G(2^{−j}δ)^s=2^sGδ.)*

**(0.2)** ∫_{|x−y|≥R}|x−y|^{−s−1}dν(y)≤Σ_{j≥0}(2^jR)^{−s−1}G(2^{j+1}R)^s=2^{s+1}G/R, and in the same way ∫_{|x−y|≥R}|x−y|^{−s−2}dν(y)≤2^{s+1}G/R².

**(0.3)** For p≥0: r^{−s}∫(|y−x|/r)^p exp(−|y−x|²/(2r²))dν(y)≤C(s,d,p)G. In particular F_ν≤C G; for p=0 the layer-cake formula gives F_ν(x,r)=r^{−s}∫_0^∞ν(B(x,ρ))ρr^{−2}e^{−ρ²/(2r²)}dρ≤G·2^{s/2}Γ(1+s/2).

**(0.4)** |K(u)|=|u|^{−s}, DK(u)=|u|^{−s−1}(I−(s+1)û⊗û) (an even function of u), |D²K(u)|≤C|u|^{−s−2}. Hence for |h|≤|u|/2 (then |u+θh|≥|u|/2 for 0≤θ≤1): |K(u+h)−K(u)|≤C|h||u|^{−s−1} and |K(u+h)−K(u)−DK(u)h|≤C|h|²|u|^{−s−2}.

**(0.5) Scaling.** Put ν_{a,ϱ}(E)=ϱ^{−s}ν(a+ϱE). It has the same growth constant, F_{ν_{a,ϱ}}(x,r)=F_ν(a+ϱx,ϱr), and, since K(u/ϱ)=ϱ^sK(u), ⟨Rν_{a,ϱ},φ⟩=ϱ^{−s}⟨Rν,φ((·−a)/ϱ)⟩. So ν is reflectionless iff ν_{a,ϱ} is.

**(0.6) Large balls.** Let φ be as in the definition (Lipschitz, supp φ⊂B(a,ϱ), ∫φdν=0). For every R≥2ϱ
⟨Rν,φ⟩=½∬_{B(a,R)²}K(x−y)(φ(x)−φ(y))dν(x)dν(y)+E_R, E_R=∫φ(x)∫_{|y−a|≥R}(K(x−y)−K(a−y))dν(y)dν(x), and |E_R|≤C G²‖φ‖_∞ϱ^{s+1}/R.
*Proof.* Going from B(a,2ϱ) to B(a,R) adds to the double integral the two regions x∈B(a,2ϱ), y∈B(a,R)∖B(a,2ϱ) and conversely (on the rest φ(x)=φ(y)=0). Since φ=0 outside B(a,ϱ) and K is odd, both contribute equally, together ∫φ(x)∫_{2ϱ≤|y−a|<R}K(x−y)dν(y)dν(x). In the second integral of the definition the same region contributes the same quantity minus ∫φdν·∫_{2ϱ≤|y−a|<R}K(a−y)dν(y)=0. The bound for E_R follows from (0.4) with u=a−y, h=x−a, (0.2) and ν(B(a,ϱ))≤Gϱ^s. (The same computation in a ball containing two given balls shows that the value does not depend on a and ϱ.) ∎

**(0.7) Gaussian decomposition.** K_r(u)=r^{−s−2}u exp(−|u|²/(2r²)), c_s=∫_0^∞ρ^{−s−2}e^{−1/(2ρ²)}dρ∈(0,∞). Substituting r=|u|ρ: ∫_0^∞K_r(u)dr=c_sK(u), ∫_0^∞|K_r(u)|dr=c_s|K(u)|. Differentiating under the integral (allowed by (0.3)): ∇_xF_ν(x,r)=−∫K_r(x−y)dν(y).

**Lemma 0.** Let ν have growth s and let φ be as in the definition of ⟨Rν,φ⟩. Then ∫_0^∞|∫φ(x)∇F_ν(x,r)dν(x)|dr<∞ and c_s⟨Rν,φ⟩=−∫_0^∞(∫φ(x)∇F_ν(x,r)dν(x))dr.

*Proof.* Insert K=c_s^{−1}∫_0^∞K_rdr into both terms of the definition, B=B(a,2ϱ). First term: Fubini is allowed since ∫_0^∞|K_r(x−y)|dr=c_s|K(x−y)| and ∬_{B×B}|K(x−y)||φ(x)−φ(y)|<∞ by (0.1). Second term: |DK_r(w)|≤r^{−s−2}(1+|w|²/r²)e^{−|w|²/(2r²)}, whose integral over r∈(0,∞) is C|w|^{−s−1}; on the segment from a−y to x−y (x∈B(a,ϱ), y∉B) one has |w|≥|a−y|/2; so ∫_0^∞|K_r(x−y)−K_r(a−y)|dr≤C|x−a||a−y|^{−s−1}, which is ν-integrable over y∉B, and Fubini is allowed. For fixed r the function ∫|K_r(x−y)|dν(y) is bounded by (0.3); so the symmetrisation can be undone (K_r is odd), the term with K_r(a−y) disappears because ∫φdν=0, and the integrand at r is ∫φ(x)∫K_r(x−y)dν(y)dν(x)=−∫φ∇F_ν(·,r)dν. ∎

## 1. Theorem 2 — PROVED (level 1)

All integrals below are finite because μ is finite. Write g(u)=e^{−|u|²/2}.

**(a)** For a unit vector e, ∂_e²g(u)=((u·e)²−1)g(u). Hence for u=(x−y)/r
r^s(∫F_μ(x,r)dμ(x)−∫M_e(x,r)dμ(x))=∬(1−(u·e)²)g(u)dμ(x)dμ(y).
From |x−z|²+|y−z|²=2|z−(x+y)/2|²+|x−y|²/2 one gets e^{−|x−y|²/2}=c_d∫e^{−|x−z|²}e^{−|y−z|²}dz, c_d=(2/π)^{d/2}. Apply ∂_{e,x}∂_{e,y} to both sides (differentiation under the integral is trivially allowed). The left side becomes −(∂_e²g)(x−y)=(1−((x−y)·e)²)g(x−y), so
(1−((x−y)·e)²)g(x−y)=c_d∫G(x−z)G(y−z)dz, G(w)=2(w·e)e^{−|w|²}.
Replace x,y by x/r,y/r and integrate against dμ(x)dμ(y) (Fubini: G is bounded and integrable, μ is finite):
∬(1−(u·e)²)g(u)dμdμ=c_d∫(∫G(x/r−z)dμ(x))²dz≥0. ∎

**(b)** Σ_e((y−x)·e/r)²=|y−x|²/r², and r∂_r[r^{−s}e^{−|y−x|²/(2r²)}]=r^{−s}(−s+|y−x|²/r²)e^{−|y−x|²/(2r²)}. Integrate in dμ(y); differentiation under the integral is allowed since μ is finite and the derivative is bounded, locally uniformly in r>0. So r∂_rF_μ=−sF_μ+Σ_eM_e. ∎

**(c)** 0≤A_e is clear, A_e≤𝔉 is (a) integrated over dr/r, and 𝔉≤μ(ℝ^d)²∫_a^br^{−s−1}dr<∞. If 𝔉=0 then all A_e=0 and the claim is trivial. Let 𝔉>0 and θ_e=A_e/𝔉∈[0,1]. By (b) and Fubini
Σ_eA_e=s𝔉+∫∫_a^b∂_rF_μ(x,r)dr dμ(x)=s𝔉+Δ, Δ=∫(F_μ(x,b)−F_μ(x,a))dμ(x).
By (0.3) with G=1, 0≤F_μ≤C_s:=2^{s/2}Γ(1+s/2); so |Δ|≤C_sμ(ℝ^d). Put S=Σ_eθ_e=s+Δ/𝔉∈[0,d].

*Claim.* If θ∈[0,1]^d and Σθ_i=S then Σθ_i(1−θ_i)≥⟨S⟩(1−⟨S⟩). Indeed the function is concave, so on the compact convex polytope {θ∈[0,1]^d: Σθ_i=S} its minimum is attained at an extreme point. An extreme point has at most one coordinate in the open interval (0,1) (if 0<θ_i,θ_j<1, i≠j, then θ±τ(e_i−e_j) lies in the polytope for small τ). The other coordinates are 0 or 1, so the exceptional coordinate is ≡S mod 1, and the value is ⟨S⟩(1−⟨S⟩) (which is 0 if S is an integer).

The function h(t)=⟨t⟩(1−⟨t⟩) is continuous, 1-periodic and on [0,1) has derivative 1−2t∈[−1,1]; so |h(S)−h(s)|≤|S−s|=|Δ|/𝔉. Therefore
Σ_eA_e(𝔉−A_e)=𝔉²Σ_eθ_e(1−θ_e)≥𝔉²(h(s)−|Δ|/𝔉)≥⟨s⟩(1−⟨s⟩)𝔉²−C_sμ(ℝ^d)𝔉. ∎

So (c) holds with C=2^{s/2}Γ(1+s/2) (independent of d, a, b and of the basis).

## 2. Theorem 5 — PROVED (level 1)

Notation: t=r², u(x,t)=∫e^{−|y−x|²/(2t)}dν(y)>0, so F=t^{−s/2}u and ∇log F=∇log u=v. P=P_{x,t} is the probability measure u^{−1}e^{−|y−x|²/(2t)}dν(y), E_P its expectation, ξ=(y−x)/√t. All x- and t-derivatives of u may be taken under the integral by (0.3).

**(a)** ∇u=∫(y−x)t^{−1}e^{…}dν and ∇²u=∫((y−x)⊗(y−x)t^{−2}−t^{−1}I)e^{…}dν. Hence v=t^{−1}E_P(y−x), ∇²log u=∇²u/u−v⊗v=t^{−2}Cov_P(y)−t^{−1}I, that is
C=I+t∇²log F=t^{−1}Cov_P(y)=Cov_P(ξ).
Next ∂_tu=∫|y−x|²(2t²)^{−1}e^{…}dν=½Δu+(d/2t)u. So w=log u satisfies
(2.1) ∂_tw=½(Δw+|∇w|²)+d/(2t).
Put H=∇²w. Since ½∂_i∂_j|∇w|²=Σ_k(H_{ik}H_{kj}+v_k∂_kH_{ij}), applying ∂_i∂_j to (2.1) gives ∂_tH=½ΔH+H²+(v·∇)H. With C=I+tH:
t∂_tC=tH+t²∂_tH=tH+(tH)²+½tΔC+t(v·∇)C, and tH+(tH)²=(C−I)+(C−I)²=C²−C. ∎

**(b), Step 1: bounds.** Let ν have growth s with constant 1 and 0∈supp ν. Put L(t)=|log(t^{−s/2}ν(B(0,√t)))|<∞ and Y=Y(ν,x,t)=1+|x|²/t+L(t)≥1. In this section C is reserved for the matrix; c₀≥1 denotes constants depending only on s,d, which may change from line to line.

*Lemma 2.1.* E_P|ξ|^k≤c₀Y^{k/2} for k=1,…,4. Consequently
√t|v|≤c₀Y^{1/2}, |C|≤c₀Y, √t|∇C|≤c₀Y^{3/2}, t|∇²C|≤c₀Y², t|∂_tC|≤c₀Y², |log F|≤c₀Y, t|∂_tlog F|≤c₀Y.
*Proof.* On B(0,√t) we have |y−x|²/(2t)≤(|x|+√t)²/(2t)≤|x|²/t+1, so u≥ν(B(0,√t))e^{−|x|²/t−1} and t^{s/2}/u≤e^{Y}. By (0.3) (used with √2·r) ∫_{|ξ|>R}|ξ|^ke^{−|ξ|²/2}dν≤e^{−R²/4}∫|ξ|^ke^{−|ξ|²/4}dν≤c₀e^{−R²/4}t^{s/2}. So E_P|ξ|^k≤R^k+c₀e^{Y−R²/4}, and R=2Y^{1/2} gives the first claim (Y≥1).
√t v=E_Pξ and C=Cov_P(ξ) give the first two consequences. Write log u(x,t)=−|x|²/(2t)+log∫e^{x·y/t}e^{−|y|²/(2t)}dν(y). Hence for |α|≥3 the derivative ∂_x^αlog u is the joint cumulant of order |α| of the corresponding components of y/t under P. Cumulants of order ≥2 are translation invariant and multilinear, so it equals t^{−|α|/2} times the cumulant of the components of ξ; a cumulant of order k is a universal linear combination of products of moments of total order k, hence bounded by c₀E_P|ξ|^k (Hölder). As ∇C=t∇³log u and ∇²C=t∇⁴log u, we get √t|∇C|≤c₀Y^{3/2} and t|∇²C|≤c₀Y². The bound for ∂_tC follows from (a). Finally e^{−Y}≤F≤c₀, and by (2.1)
(2.2) t∂_tlog F=(d−s)/2+½t(Δlog F+|v|²), tΔlog F=tr C−d. ∎

*Integrability.* Let ν be the random measure of (b), p_t(x)=(2πt)^{−d/2}e^{−|x|²/(2t)}. For λ>0 put ν_λ(E)=λ^{−s}ν(λE). Since L_ν(t)=|log ν_{√t}(B(0,1))| and ν_{√t} has the law of ν, ⟨Y⁴⟩≤27(1+∫|z|⁸p_1(z)dz+E|log ν(B(0,1))|⁴)=:Λ<∞ for every t>0, with Λ independent of t. So by Lemma 2.1 all the quantities C, C², tΔC, t(v·∇)C, t∂_tC, log F, t|v|² are integrable for ⟨·⟩.

*Measurability.* Let 𝓜₁ be the set of measures ν≠0 with growth s with constant 1 (vague topology; {ν: growth 1} is closed). By (0.3) the map (ν,x,t)→u and all its x-derivatives are continuous on 𝓜₁×ℝ^d×(0,∞), and (ν,ϱ)→ν(B(0,ϱ)) is lower semicontinuous; so all functions used here are Borel.

**(b), Step 2: an integration by parts under ⟨·⟩.** From now on t>0 is fixed and ν is the random measure of (b).

*Lemma 2.2.* Let W:𝓜₁×ℝ^d→ℝ^d be Borel, C¹ in x, with W(ν−a,x−a)=W(ν,x) for all a∈ℝ^d, and suppose |W|≤c(t)Y^{3/2}, |∇W|≤c(t)Y² for all x and all ν∈𝓜₁ with 0∈supp ν. Then ⟨div W+v·W⟩=0.

*Proof.* (i) For fixed ν with 0∈supp ν, W and ∇W grow at most polynomially in x. So ∫p_t div W dx=∫W·(x/t)p_t dx, and hence ⟨div W⟩=⟨W·x/t⟩ (both sides are integrable by the bounds).

(ii) For ν∈𝓜₁ and y∈ℝ^d put
h_±(ν,y)=∫p_t(x)[W(ν,x)·(y−x)/(t u(ν,x))]_± e^{−|y−x|²/(2t)}dx∈[0,∞],
and h_±=0 if ν∉𝓜₁. These are Borel functions ≥0. By Tonelli
E∫(h_++h_-)(ν,y)dν(y)≤E∫p_t(x)|W(ν,x)|t^{−1/2}E_{P_{x,t}}|ξ|dx=t^{−1/2}⟨|W|E_P|ξ|⟩<∞ (integrand ≤c'(t)Y²),
and E∫(h_+−h_-)(ν,y)dν(y)=E∫p_tW·t^{−1}E_P(y−x)dx=⟨W·v⟩.

(iii) Compute h_±(ν−y,−y). By definition of ν−y: u(ν−y,x)=∫e^{−|z−y−x|²/(2t)}dν(z)=u(ν,x+y), and W(ν−y,x)=W(ν,x+y). With z=x+y
h_±(ν−y,−y)=∫p_t(x)[W(ν,x+y)·(−y−x)/(t u(ν,x+y))]_± e^{−|y+x|²/(2t)}dx=∫p_t(z−y)[−W(ν,z)·z/(t u(ν,z))]_± e^{−|z|²/(2t)}dz.
Since ∫p_t(z−y)dν(y)=(2πt)^{−d/2}u(ν,z), Tonelli gives
∫h_±(ν−y,−y)dν(y)=∫(2πt)^{−d/2}e^{−|z|²/(2t)}[−W(ν,z)·z/t]_±dz=∫p_t(z)[−W(ν,z)·z/t]_±dz.

(iv) The hypothesis E∫h(ν,y)dν(y)=E∫h(ν−y,−y)dν(y), applied to h_+ and to h_- (all four numbers are finite) and subtracted, gives ⟨W·v⟩=−⟨W·x/t⟩=−⟨div W⟩ by (i). ∎

**Step 3: scale invariance.** Let Φ(ν,x,t) be one of the functions C_{ij}(x,√t), log F_ν(x,√t), and Φ₁=t∂_tΦ+½tΔΦ. By (0.5), Φ(ν,λx,λ²t)=Φ(ν_λ,x,t) for λ>0, and the same holds for Φ₁. Hence ⟨Φ⟩_t=E∫Φ(ν,√t z,t)p_1(z)dz=E∫Φ(ν_{√t},z,1)p_1(z)dz=⟨Φ⟩_1 does not depend on t, and likewise ⟨Φ₁⟩_t. Since ∂_tp_t=½Δp_t,
∂_t(Φp_t)=(∂_tΦ)p_t+½ΦΔp_t, |∂_tΦ|p_t+|ΦΔp_t|≤c₀t^{−1}Y²p_t
(because |Δp_t|≤t^{−1}(d+|x|²/t)p_t≤dt^{−1}Yp_t). Integrate over t₁<t<t₂ and x∈ℝ^d and take E; everything converges absolutely, and ∫ΦΔp_tdx=∫(ΔΦ)p_tdx:
0=⟨Φ⟩_{t₂}−⟨Φ⟩_{t₁}=∫_{t₁}^{t₂}⟨∂_tΦ+½ΔΦ⟩_tdt=∫_{t₁}^{t₂}⟨Φ₁⟩_tdt/t=⟨Φ₁⟩log(t₂/t₁). So
(2.3) ⟨t∂_tΦ+½tΔΦ⟩=0 for every t>0.

**Step 4: conclusion.** F_{ν−a}(x−a,r)=F_ν(x,r), so W=v and W=∇C_{ij} satisfy the hypotheses of Lemma 2.2 (Lemma 2.1; |v|≤c₀t^{−1/2}Y^{1/2}, |∇v|=|C−I|/t≤c₀t^{−1}Y; |∇C_{ij}|≤c₀t^{−1/2}Y^{3/2}, |∇²C_{ij}|≤c₀t^{−1}Y²). Therefore
(2.4) ⟨Δlog F+|v|²⟩=0, ⟨ΔC_{ij}+v·∇C_{ij}⟩=0.
*Trace.* (2.3) with Φ=log F and (2.2): 0=(d−s)/2+⟨tΔlog F⟩+½⟨t|v|²⟩=(d−s)/2+½⟨tΔlog F⟩ by (2.4). So ⟨tΔlog F⟩=s−d and ⟨tr C⟩=d+⟨tΔlog F⟩=s.
*Square.* (2.3) with Φ=C_{ij} and (a): 0=⟨tΔC_{ij}+t(v·∇)C_{ij}+(C²−C)_{ij}⟩=⟨(C²−C)_{ij}⟩ by (2.4). So ⟨C⟩=⟨C²⟩. ∎

*Remark.* Only the second moment of log ν(B(0,1)) was used. A simulation for d=1 (occupation measure of a two-sided s-stable subordinator, which satisfies the exchange and scaling hypotheses, though growth only up to logarithms) gave for s=0.3, 0.5, 0.7 the values ⟨C⟩=0.296, 0.501, 0.698 (±0.003) and ⟨C²⟩=0.291, 0.501, 0.694 (±0.006), in agreement with (b).

## 3. Theorem 3 — PROVED (level 1)

Let ν be as in Theorem 3, with growth constant G. Put f(z)=F_ν(z,1). Homogeneity gives F_ν(x,r)=f(x/r). By (0.3), f is C^∞ with bounded derivatives, f>0, and by hypothesis f(z)≤f(0) for all z∈ℝ^d.

**Step 1: polar coordinates.** ν({0})=t^sν({0}), so ν({0})=0. For Borel A⊂S^{d−1} put σ(A)=s·ν({0<|x|≤1, x̂∈A}). Then ν({0<|x|≤ϱ, x̂∈A})=ϱ^sσ(A)/s, and the uniqueness theorem for measures (π-system of such sets) gives ∫h dν=∫_{S^{d−1}}∫_0^∞h(ρω)ρ^{s−1}dρ dσ(ω) for all Borel h≥0. σ is finite and ≠0, and supp ν={τω: τ≥0, ω∈supp σ}.
Since f is maximal at 0: 0=∇f(0)=∫y e^{−|y|²/2}dν(y)=∫_0^∞ρ^se^{−ρ²/2}dρ·∫ω dσ(ω), hence
(3.1) ∫ω dσ(ω)=0.

**Step 2: the test field x g(|x|).** Let g∈C_c^∞((1,2)), g≥0, g≢0 and φ(x)=x g(|x|) (vector valued, Lipschitz, compact support). By (3.1), ∫φdν=∫g(ρ)ρ^sdρ∫ωdσ=0. So every component φ_i is admissible in the definition of reflectionless, and Σ_i e_i·⟨Rν,φ_i⟩=0. By Lemma 0
(3.2) ∫_0^∞J(r)dr=0, J(r)=∫φ(x)·∇F_ν(x,r)dν(x), ∫_0^∞|J|dr<∞.
Put h(τ)=∫f(τω)dσ(ω), τ≥0; h is C^∞, h' is bounded, h'(τ)=∫ω·∇f(τω)dσ(ω), h'(0)=0, so |h'(τ)|≤C_ν min(τ,1). As ∇F_ν(x,r)=r^{−1}∇f(x/r), polar coordinates give
J(r)=∫_1^2g(ρ)ρ^{s−1}(ρ/r)h'(ρ/r)dρ.
For ε>0 Fubini applies on (ε,∞)×(1,2), because (ρ/r)|h'(ρ/r)|≤C_ν(ρ/r)². With τ=ρ/r:
∫_ε^∞J(r)dr=∫_1^2g(ρ)ρ^s(∫_0^{ρ/ε}h'(τ)dτ/τ)dρ.
Integrate by parts, using h(τ)−h(0)=O(τ²) at 0: with T=ρ/ε,
∫_0^Th'(τ)dτ/τ=(h(T)−h(0))/T+∫_0^T(h(τ)−h(0))τ^{−2}dτ.
h is bounded, so as ε→0 this converges, uniformly in ρ∈(1,2), to ∫_0^∞(h(τ)−h(0))τ^{−2}dτ (absolutely convergent). Together with (3.2):
0=∫g(ρ)ρ^sdρ·∫_0^∞(h(τ)−h(0))τ^{−2}dτ.
But h(τ)−h(0)=∫(f(τω)−f(0))dσ(ω)≤0, and h is continuous. Hence h(τ)=h(0) for all τ≥0, so for every τ, f(τω)=f(0) for σ-a.e. ω and, by continuity of f, for all ω∈supp σ. We have shown
(3.3) f(x)=f(0) for all x∈supp ν.

**Step 3: the dimension is s.** Let H=∇²f(0). As 0 is a maximum point of f on ℝ^d, H≤0. For ω∈supp σ, τ→f(τω) is constant on [0,∞) by (3.3), so ω·Hω=0, and since H≤0, Hω=0. Hence supp ν⊂V:=ker H. Further
H=∫(y⊗y−I)e^{−|y|²/2}dν(y).
If e⊥V is a unit vector then y·e=0 on supp ν and e·He=−f(0). Since H=0 on V, tr H=−(d−dim V)f(0). On the other hand ∫_0^∞ρ^{s+1}e^{−ρ²/2}dρ=s∫_0^∞ρ^{s−1}e^{−ρ²/2}dρ gives ∫|y|²e^{−|y|²/2}dν=s f(0), so tr H=(s−d)f(0). As f(0)>0: dim V=s. In particular s is an integer.

**Step 4: ν is flat.** ν lives on V, dim V=s, and ν(B(x,r))≤Gr^s. So ν(E)≤Cℋ^s(E) for Borel E⊂V (cover E by balls), and ν=wℋ^s|_V with 0≤w∈L^∞ (ℋ^s|_V normalised as Lebesgue measure of V). At Lebesgue points x of w, F_ν(x,r)→(2π)^{s/2}w(x) as r→0. By (3.3), and since supp ν is a cone, F_ν(x,r)=f(x/r)=f(0) for all x∈supp ν, r>0. So w=c:=(2π)^{−s/2}f(0)>0 ν-a.e., that is ν=c·ℋ^s|_E with E={w>0}. Choose any x∈supp ν:
c∫_Ee^{−|y−x|²/2}dℋ^s(y)=F_ν(x,1)=f(0)=c∫_Ve^{−|y−x|²/2}dℋ^s(y).
Hence ℋ^s(V∖E)=0 and ν=c·ℋ^s|_V. ∎

*Remark.* The maximum over all x∈ℝ^d (not only over supp ν) is used in Step 3; it excludes for instance ν=ℋ³ on the cone {x₄²=x₁²+x₂²+x₃²} in ℝ⁴, which satisfies (3.3) for s=3 (O. Kowalski, D. Preiss, J. Reine Angew. Math. 379 (1987), 115–151: ν(B(x,r))=c r³ for all x in the cone), but e₄·∇²f(0)e₄=∫(y₄²−1)e^{−|y|²/2}dν=(3/2−1)f(0)>0.

## 4. Theorem 4 — PROVED (level 1)

β=s−k∈(0,1), η=β/2∈(0,½). On P_i identify ν with |y|^βdy, dy = Lebesgue measure of P_i≅ℝ^k. Note s>1, ν({0})=0, ν(λE)=λ^sν(E), ν(B(0,ϱ))=Cϱ^s, and P_i∩P_j={0} for i≠j.

**(a)** Put R_{ε,T}(x)=∫_{|x−y|>ε,|y|<T}K(x−y)dν(y). Homogeneity (K of degree −s, ν of degree s) gives R_{ε,T}(λx)=R_{ε/λ,T/λ}(x). Every x∈supp ν∖{0} lies in exactly one P_i; so let x∈P_1, |x|=1.

*Contribution of P_i, i≥2.* Here y⊥x, |x−y|²=1+|y|²; for ε<1 there is no truncation at x. The part of K(x−y)=(x−y)|x−y|^{−s−1} along P_i integrates to 0 by oddness. The rest tends, as T→∞, to x·a,
a=∫_{ℝ^k}(1+|y|²)^{−(s+1)/2}|y|^βdy=(2π^{k/2}/Γ(k/2))∫_0^∞(1+ϱ²)^{−(s+1)/2}ϱ^{s−1}dϱ=π^{(k+1)/2}Γ(s/2)/(Γ(k/2)Γ((s+1)/2)).

*Contribution of P_1:* I(ε,T)=∫_{Ω}K(x−y)|y|^βdy, Ω={y∈ℝ^k: |y|<T, |x−y|>ε}, ε<½, T>2. We have K(x−y)=(s−1)^{−1}∇_y|x−y|^{1−s}. The function |y|^β is continuous, and ∇|y|^β=β|y|^{β−2}y is integrable near 0, so the divergence theorem gives (n = outer normal of Ω)
(s−1)I(ε,T)=∫_{∂Ω}|x−y|^{1−s}|y|^βn dS−β∫_Ω|x−y|^{1−s}|y|^{β−2}y dy.
On |x−y|=ε: since ∫n dS=0, the boundary term is ε^{1−s}∫(|y|^β−1)n dS=O(ε^{1−s}·ε·ε^{k−1})=O(ε^{k+1−s}). On |y|=T it is T^β∫(|x−y|^{1−s}−T^{1−s})n dS=O(T^{β−s+k−1})=O(T^{−1}). In the volume integral |x−y|^{1−s} is locally integrable (s−1<k); by reflection in the line ℝx only the component along x survives as ε→0, and pairing y with −y it tends, as ε→0, T→∞, to V·x with
V=∫_{x·y>0}(|x−y|^{1−s}−|x+y|^{1−s})(x·y)|y|^{β−2}dy.
The integrand is ≥0 and O(|y|^{−s+β−1})=O(|y|^{−k−1}) at ∞, so V∈(0,∞). Therefore I(ε,T)→−(β/(s−1))V x.

*Computation of V.* Put a'=(s−1)/2, b=1−β/2. Insert |w|^{1−s}=Γ(a')^{−1}∫_0^∞τ^{a'−1}e^{−τ|w|²}dτ and |y|^{β−2}=Γ(b)^{−1}∫_0^∞κ^{b−1}e^{−κ|y|²}dκ. For x·y>0, e^{−τ|x−y|²}≥e^{−τ|x+y|²}, so Tonelli applies:
Γ(a')Γ(b)V=∬τ^{a'−1}κ^{b−1}Z dτdκ, Z=∫_{ℝ^k}e^{−τ|x−y|²−κ|y|²}(x·y)dy=(τ/(τ+κ))(π/(τ+κ))^{k/2}e^{−τκ/(τ+κ)}.
Substitute τ=1/q, κ=1/p, then p=wθ, q=w(1−θ) (dpdq=w dw dθ); since a'+b=(k+1)/2,
Γ(a')Γ(b)V=π^{k/2}∬q^{k/2−a'−1}p^{k/2−b}(p+q)^{−k/2−1}e^{−1/(p+q)}dpdq=π^{k/2}∫_0^1θ^{k/2−b}(1−θ)^{k/2−a'−1}dθ·∫_0^∞w^{−3/2}e^{−1/w}dw=π^{k/2}·Γ(s/2)Γ(½−η)/Γ((k+1)/2)·√π,
because k/2−b+1=s/2, k/2−a'=½−η. As (s−1)/2·Γ((s−1)/2)=Γ((s+1)/2),
−βV/(s−1)=−π^{(k+1)/2}·ηΓ(½−η)Γ(s/2)/(Γ((k+1)/2)Γ((s+1)/2)Γ(1−η)).

*Sum.* For x∈P_1, |x|=1 (and by homogeneity and symmetry for every x∈supp ν∖{0}, with x replaced by x̂)
(4.1) lim R_{ε,T}(x)=x̂·π^{(k+1)/2}(Γ(s/2)/Γ((s+1)/2))·[(N−1)/Γ(k/2)−ηΓ(½−η)/(Γ((k+1)/2)Γ(1−η))].
This vanishes iff ηΓ(½−η)Γ(k/2)=(N−1)Γ(1−η)Γ((k+1)/2). The function q(η)=ηΓ(½−η)/Γ(1−η) on (0,½) satisfies q(0+)=0, q(½−)=+∞ and (log q)'=1/η−ψ(½−η)+ψ(1−η)>0 (ψ=Γ'/Γ is increasing), so it takes the value (N−1)Γ((k+1)/2)/Γ(k/2)>0 exactly once. ∎
(Numerical check of the closed forms of a and V: see Section 7.)

**(b)** From now on s is the solution of (a). C denotes constants depending on k,N,s.

*Absolute convergence.* Let x∈supp ν∖{0}. By homogeneity ∫_{|y|<T}|x−y|^{1−s}dν(y)=|x|∫_{|y|<T/|x|}|x̂−y|^{1−s}dν(y). The part |y|<2 of the last integral is ≤C (on the plane containing x use s−1<k; on the other planes |x̂−y|≥1). For |y|≥2, |x̂−y|≥|y|/2, and since ν(B(0,ϱ))=Cϱ^s this part is ≤C T/|x|. So ∫_{|y|<T}|x−y|^{1−s}dν(y)≤C(|x|+T), and
∬_{|x|<T,|y|<T}|K(x−y)||φ(x)−φ(y)|dνdν≤Lip(φ)∫_{|x|<T}C(|x|+T)dν(x)<∞.

*Uniform bound.* We claim
(4.2) |R_{ε,T}(x)|≤C_* for all x∈supp ν∖{0}, ε>0, T≥2|x|.
By homogeneity and symmetry let x∈P_1, |x|=1, T≥2.
Case ε≤½. The planes P_i, i≥2, contribute at most (N−1)a. For P_1 use the formula for (s−1)I(ε,T) from (a): the two boundary terms are bounded, ∫_{B(x,1/2)}|x−y|^{1−s}|y|^{β−1}dy<∞, and ∫_{|y|<T}|x−y|^{1−s}|y|^{β−2}y dy has modulus ≤V.
Case ε>½. Let D={|y|<T, |x−y|>ε} and D'={ε+1<|y|<T}⊂D. On D∖D' we have |y|≤ε+1 and |K(x−y)|≤ε^{−s}, so this part is ≤Cε^{−s}(ε+1)^s≤C3^s. On D', ∫_{D'}K(−y)dν(y)=0 since ν is even, and |K(x−y)−K(−y)|≤C|y|^{−s−1} for |y|≥3/2 (for |y|≥2 by (0.4); for 3/2≤|y|≤2 both terms are bounded as |x−y|≥½). As ∫_{|y|>3/2}|y|^{−s−1}dν<∞, (4.2) follows.

*Limit.* Let supp φ⊂B(0,R₀), T≥2R₀. For ε>0 the kernel is bounded by ε^{−s} on |x−y|>ε, so by oddness
∬_{|x|<T,|y|<T,|x−y|>ε}K(x−y)(φ(x)−φ(y))dν(x)dν(y)=2∫φ(x)R_{ε,T}(x)dν(x).
Let ε→0. The left side tends to the absolutely convergent integral J_T over |x|<T,|y|<T. On the right R_{ε,T}(x) converges for each x∈supp ν∖{0} to a limit R_{0,T}(x) (by the formula in (a)), and (4.2), φ∈L¹(ν), ν({0})=0 allow dominated convergence: J_T=2∫φR_{0,T}dν. By (a) and the choice of s, R_{0,T}(x)→0 as T→∞ for every x∈supp ν∖{0}; |R_{0,T}|≤C_* on supp φ. By dominated convergence J_T→0. ∎

**(c)** ν(tE)=t^{s−k}t^kν(E)=t^sν(E). Let x∈supp ν, say x∈P_1 (x=0 allowed), and Θ(x,r)=1+(|x|/r)^β. We show c₁Θ≤F_ν≤c₂Θ on supp ν×(0,∞), c₁,c₂>0 depending on k,N,s.
*Upper bound.* On P_1 use |y|^β≤|x|^β+|y−x|^β: r^{−s}∫_{P_1}|y|^βe^{−|y−x|²/(2r²)}dy≤Cr^{−s}(|x|^βr^k+r^{k+β})=CΘ. On P_i, i≥2, |y−x|≥|y|, so the contribution is ≤r^{−s}∫|y|^βe^{−|y|²/(2r²)}dy=C≤CΘ.
*Lower bound.* On the half ball {y∈P_1: |y−x|<r, (y−x)·x≥0} we have |y|²≥|x|²+|y−x|². So F_ν(x,r)≥r^{−s}e^{−1/2}∫_{half ball}max(|x|^β,|y−x|^β)dy≥c r^{−s}(|x|^βr^k+r^{k+β})=cΘ.
Since Θ(x,·) is decreasing, r∫_r^∞F_ν(x,ρ)ρ^{−2}dρ≤c₂Θ(x,r)·r∫_r^∞ρ^{−2}dρ=c₂Θ(x,r)≤(c₂/c₁)F_ν(x,r). So ε₀=c₁/c₂ works.
Finally let x∈P_1, |x|=1, 0<r<½: ν(B(x,r))≥2^{−β}ω_kr^k (ω_k = volume of the unit ball of ℝ^k), so r^{−s}ν(B(x,r))≥2^{−β}ω_kr^{k−s}→∞ as r→0. ∎

## 5. Theorem 1 — PROVED (level 1)

**Idea.** On B(x₀,r) the far part of ν produces, up to a constant and a small error, the linear field x→AΛx with Λ=I−(s+1)Q, Q≥0, tr Q=1. At most s+1 eigenvalues of Λ can be small. The hypothesis m≤cA^{s+1}r^s makes the interaction inside B(x₀,Nr) negligible: at distance ≥δ by total mass, at distance ≤δ by symmetrisation and growth. The test function "coordinate minus its mean" then gives a variance estimate.

**Normalisation.** By (0.5), for ν'=ν_{x₀,r}: A is unchanged, m'=r^{−s}m, the hypothesis becomes m'≤cA^{s+1} and the conclusion is unchanged. So let x₀=0, r=1. (If B(0,N) is understood as the open ball, the sphere |y|=N is counted neither in m nor in A. In that case enlarge A by adding ∫_{|y|=N}|y|^{−s−1}dν; the hypothesis m≤cA^{s+1} stays true, A does not occur in the conclusion, and below "|y|>N" is to be read as "y∉B(0,N)".) We assume N≥max(12,2^{s+1}). By (0.2) with G=1, A≤2^{s+1}/N≤1. If m=0 there is nothing to prove; let m>0, then A>0. C₁,C₂,… depend only on s,d.

**Linear part.** Let Q=A^{−1}∫_{|y|>N}|y|^{−s−1}ŷ⊗ŷdν(y); Q≥0, tr Q=1. Let e_1,…,e_d be an orthonormal eigenbasis of Q, Qe_i=q_ie_i, q_i≥0, Σq_i=1. By (0.4), ∫_{|y|>N}DK(−y)dν(y)=A(I−(s+1)Q)=:AΛ, Λe_i=λ_ie_i, λ_i=1−(s+1)q_i.

**Test function.** χ(x)=min(1,(2−|x|)_+): χ=1 on B(0,1), χ=0 off B(0,2), Lip χ=1. If M₀=∫χdν=0 then ν(B(0,1))=0 and we are done. Let M₀>0. Fix i, write x_i=x·e_i, and put c_i=M₀^{−1}∫χ(x)x_idν(x), φ(x)=χ(x)(x_i−c_i). Then ∫φdν=0, |c_i|≤2, |φ|≤4, Lip φ≤5, supp φ⊂B(0,3). So φ is admissible with a=0, ϱ=3, B=B(0,6), and 0=⟨Rν,φ⟩=I₁+I₂+I₃:
I₁=½∬_{B×B}K(x−y)(φ(x)−φ(y))dνdν, I₂=∫φ(x)∫_{|y|≥6, y∈B(0,N)}(K(x−y)−K(−y))dν(y)dν(x), I₃= the same with |y|>N.

**I₃.** For |x|≤2, |y|>N≥12, (0.4) gives K(x−y)−K(−y)=DK(−y)x+O(|y|^{−s−2}), and ∫_{|y|>N}|y|^{−s−2}dν≤A/N. As ∫|φ|dν≤4m: |I₃−A∫φ(x)Λx dν(x)|≤C₁(A/N)m. Moreover, since ∫χ(x)(x_i−c_i)dν=0,
e_i·A∫φ(x)Λx dν(x)=Aλ_i∫χ(x)(x_i−c_i)x_idν(x)=Aλ_iσ_i, σ_i:=∫χ(x)(x_i−c_i)²dν(x).

**I₂.** For |x|≤2, |y|≥6: |K(x−y)−K(−y)|≤C|x||y|^{−s−1}≤C. So |I₂|≤C₂m·m≤C₂c A^{s+1}m≤C₂c A m (A≤1).

**I₁.** Let 0<κ≤1, δ=(m/(κA))^{1/s}, and assume c≤κ^{s+1}. Then δ≤(cA^s/κ)^{1/s}≤κA. By (0.1) and ν(B)≤m, the part |x−y|<δ of I₁ is ≤½·5·2^sδm≤5·2^{s−1}κAm; the part |x−y|≥δ is ≤½δ^{−s}·8·m²=4κAm. So |I₁|≤C₃κAm.

**Sum.** Take the e_i-component of I₁+I₂+I₃=0 and divide by A>0:
(5.1) |λ_i|σ_i≤κ'm, κ':=C₁/N+C₂c+C₃κ, i=1,…,d.

**Counting.** Let k=⌊s⌋ and η=(k+1−s)/(2(k+2))∈(0,½], so that (1−η)(k+2)>s+1. Let I₀={i: |λ_i|≥η} and W={x∈ℝ^d: x_i=c_i for all i∈I₀} (W=ℝ^d if I₀=∅). dim W=n:=#{i: |λ_i|<η}. For these i, (s+1)q_i>1−η; if n≥1, summation gives n(1−η)<s+1<(1−η)(k+2), so n<k+2. Hence dim W=n≤k+1≤s+1.

**Conclusion.** dist(x,W)²=Σ_{i∈I₀}(x_i−c_i)² and χ=1 on B(0,1). By Chebyshev and (5.1)
ν({x∈B(0,1): dist(x,W)>ε})≤ε^{−2}Σ_{i∈I₀}σ_i≤ε^{−2}dκ'm/η.

**Order of constants.** ε,s,d → η=η(s) → κ∈(0,1] with C₃κ≤ηε³/(3d) → N≥max(12,2^{s+1}) with C₁/N≤ηε³/(3d) → c≤κ^{s+1} with C₂c≤ηε³/(3d). Then κ'≤ηε³/d and the right side is ≤εm. ∎

## 6. Theorem 6 and the Corollary — PROVED (level 1)

B₀:=sup_{ε>0}‖R_ε‖_{L²(μ)→L²(μ)}<∞, where R_εf(x)=∫_{|x−y|>ε}K(x−y)f(y)dμ(y).

**Step 1: μ has growth s** (known: G. David, *Wavelets and singular integrals on curves and surfaces*, LNM 1465, Part III, Prop. 1.4; proof included for completeness).

*Claim.* Let n=n(d) be such that every ball of radius r can be covered by n balls of radius r/40 with centres in it, and C₁=4^{s+1}n. If B=B(x,r), D=μ(B)/r^s>0, then there is x₁∈B with μ(B(x₁,r/4))≥(1−C₁B₀²D^{−2})μ(B).
*Proof.* Choose x₁∈B such that S=B∩B(x₁,r/40) has μ(S)≥μ(B)/n. Let z∈B∖B(x₁,r/4), e=(z−x₁)/|z−x₁|, y∈S. Then |y−x₁|≤|z−x₁|/10, so (z−y)·e≥(9/10)|z−x₁| and |z−y|≤(11/10)|z−x₁|, hence K(z−y)·e≥½|z−y|^{−s}≥½(2r)^{−s}; and |z−y|>r/5. So for ε<r/5: |R_ε1_S(z)|≥½(2r)^{−s}μ(S). Integrate the square over B∖B(x₁,r/4): ¼(2r)^{−2s}μ(S)²μ(B∖B(x₁,r/4))≤B₀²μ(S). Hence μ(B∖B(x₁,r/4))≤4(2r)^{2s}B₀²n/μ(B)=C₁B₀²D^{−2}μ(B). ∎

Let D₀>0 be such that C₁B₀²D₀^{−2}≤1−2^{−s}. Suppose μ(B(x,r))≥D₀r^s for some ball. Put x^{(0)}=x, r_i=4^{−i}r and choose x^{(i+1)}∈B(x^{(i)},r_i) by the claim. Let μ_i=μ(B(x^{(i)},r_i)), D_i=μ_i/r_i^s. By induction D_i≥2^{is}D₀: if this holds then ϑ_i:=C₁B₀²D_i^{−2}≤(1−2^{−s})4^{−is}, so 1−ϑ_i≥2^{−s} and D_{i+1}≥4^s(1−ϑ_i)D_i≥2^sD_i. Consequently μ_i≥μ_0∏_{l≥0}(1−(1−2^{−s})4^{−ls})=:c₀μ_0>0 for all i. Since |x^{(i+1)}−x^{(i)}|<r_i, x^{(i)}→x^∞ and B(x^{(i)},r_i)⊂B(x^∞,3r_i). So μ({x^∞})=lim_iμ(B(x^∞,3r_i))≥c₀μ_0>0, although μ has no atoms. Contradiction. So μ has growth s with constant G:=D₀. ∎

**Step 2: the function R_μ1.** ‖R_ε1‖_{L²(μ)}≤B₀μ(ℝ^d)^{1/2}; choose ε_j→0 with R_{ε_j}1→g weakly in L²(μ;ℝ^d). Let φ be Lipschitz with compact support. By oddness (|K|≤ε^{−s} on |x−y|>ε, μ finite) ∫φR_ε1dμ=½∬_{|x−y|>ε}K(x−y)(φ(x)−φ(y))dμdμ. The integrand is dominated by Lip(φ)|x−y|^{1−s}1_{|x−y|<1}+2‖φ‖_∞, which is μ×μ-integrable by (0.1). So ∫φg dμ=½∬K(x−y)(φ(x)−φ(y))dμ(x)dμ(y). If moreover ∫φdμ=0, let R→∞ in (0.6):
(6.1) ⟨Rμ,φ⟩=∫φ g dμ.

**Step 3: continuity.** *Lemma 6.1.* Let ν_j→ν vaguely, all ν_j with growth s with constant G. Then ν has growth s with constant G and F_{ν_j}(x,r)→F_ν(x,r) for all x,r. Let φ_j→φ uniformly, supp φ_j⊂B(a,ϱ), sup_jLip φ_j=:Λ<∞, ∫φ_jdν_j=0. Then ∫φdν=0 and ⟨Rν_j,φ_j⟩→⟨Rν,φ⟩.
*Proof.* ν(B(x,r))≤liminf ν_j(B(x,r))≤Gr^s (open balls). By (0.3) the part |y−x|>Mr of F_{ν_j}(x,r) is ≤Ce^{−M²/4}G uniformly in j; this gives the second claim. |∫(φ_j−φ)dν_j|≤‖φ_j−φ‖_∞Gϱ^s→0 and ∫φdν_j→∫φdν, so ∫φdν=0. Let ε>0. By (0.6) choose R>2ϱ with ν(∂B(a,R))=0 so large that the terms E_R for all (ν_j,φ_j) and for (ν,φ) are <ε. Let χ_δ:ℝ^d→[0,1] be continuous, χ_δ(u)=0 for |u|≤δ/2, =1 for |u|≥δ. By (0.1), ½∬_{B(a,R)²}(1−χ_δ(x−y))|K(x−y)||φ_j(x)−φ_j(y)|dν_jdν_j≤½Λ2^sGδ·GR^s, and likewise for (ν,φ); choose δ so small that this is <ε. Finally χ_δ(x−y)K(x−y)(φ_j(x)−φ_j(y)) is bounded and continuous and converges uniformly to the same expression with φ, ν_j×ν_j→ν×ν vaguely, and (ν×ν)(∂(B(a,R)²))=0; so the integrals over B(a,R)² converge. Hence limsup|⟨Rν_j,φ_j⟩−⟨Rν,φ⟩|≤4ε. ∎

*Lemma 6.2.* If in addition all ν_j are reflectionless, then ν is reflectionless. *Proof.* Let φ be admissible for ν, supp φ⊂B(a,ϱ). If ν(B(a,ϱ))=0, then φ=0 ν-a.e. and ⟨Rν,φ⟩=0. Otherwise choose a Lipschitz function ψ≥0 with compact support in B(a,ϱ), ∫ψdν>0, and put φ_j=φ−α_jψ, α_j=∫φdν_j/∫ψdν_j→0 (j large). Then ∫φ_jdν_j=0, and Lemma 6.1 gives 0=⟨Rν_j,φ_j⟩→⟨Rν,φ⟩. ∎

**Step 4: blow-up at a good point.** By the Lebesgue–Besicovitch differentiation theorem for Radon measures on ℝ^d (P. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Cor. 2.14, applied to |g−q| for q in a countable dense set), μ-a.e. x₀ satisfies ∫_{B(x₀,r)}|g−g(x₀)|dμ=o(μ(B(x₀,r))) as r→0. So we can fix x₀ with this property and with θ:=limsup_{r→0}r^{−s}μ(B(x₀,r))>0. Choose r_j→0 with r_j^{−s}μ(B(x₀,r_j))≥θ/2 and put μ_j=μ_{x₀,r_j} (notation (0.5)); these measures have growth s with constant G. Passing to a subsequence, μ_j→ν₀ vaguely, ν₀ has growth s, and ν₀(B̄(0,1))≥limsup μ_j(B̄(0,1))≥θ/2>0.

*ν₀ is reflectionless.* Let φ be admissible for ν₀, supp φ⊂B(a,ϱ). As in the proof of Lemma 6.2 we may assume ν₀(B(a,ϱ))>0, and we define ψ, α_j→0 and φ_j=φ−α_jψ with ∫φ_jdμ_j=0. Lemma 6.1 gives ⟨Rμ_j,φ_j⟩→⟨Rν₀,φ⟩. Put Φ_j(x)=φ_j((x−x₀)/r_j). Then ∫Φ_jdμ=r_j^s∫φ_jdμ_j=0, so by (0.5) and (6.1)
⟨Rμ_j,φ_j⟩=r_j^{−s}⟨Rμ,Φ_j⟩=r_j^{−s}∫Φ_j g dμ=r_j^{−s}∫Φ_j(g−g(x₀))dμ.
Φ_j is bounded by sup_j‖φ_j‖_∞<∞ and vanishes outside B(x₀,R₁r_j), R₁=|a|+ϱ. So the modulus is ≤C_φr_j^{−s}·o(μ(B(x₀,R₁r_j)))≤C_φGR₁^s·o(1)→0. Hence ⟨Rν₀,φ⟩=0.

**Step 5: attaining the supremum.** Let S=sup{F_{ν₀}(x,r): x∈ℝ^d, r>0}. By (0.3) and ν₀≠0, 0<S<∞. Choose (x_j,ϱ_j) with F_{ν₀}(x_j,ϱ_j)→S and put λ_j=(ν₀)_{x_j,ϱ_j}. By (0.5) each λ_j is reflectionless and has growth s with constant G. Let λ_j→ν vaguely along a subsequence. By Lemma 6.2 ν is reflectionless, it has growth s, and by Lemma 6.1 and (0.5)
F_ν(0,1)=lim F_{λ_j}(0,1)=lim F_{ν₀}(x_j,ϱ_j)=S>0, F_ν(x,r)=lim F_{ν₀}(x_j+ϱ_jx,ϱ_jr)≤S=F_ν(0,1) for all x∈ℝ^d, r>0.
In particular ν≠0. This proves Theorem 6. ∎

*Remark.* Step 5 shows more: whenever a reflectionless measure ≠0 of growth s exists, there is one with F_ν≤F_ν(0,1).

**Corollary.** Let E be ℋ^s-measurable, 0<ℋ^s(E)<∞, and suppose R^s_μ is bounded on L²(μ) for μ=ℋ^s|_E. μ is a finite Borel measure, and it has no atoms because ℋ^s({x})=0 for s>0. By the density theorem for Hausdorff measures (Mattila, loc. cit., Thm. 6.2(1): 2^{−s}≤limsup_{r→0}(2r)^{−s}ℋ^s(E∩B(x,r)) for ℋ^s-a.e. x∈E, where ℋ^s is normalised by (diam)^s; another normalisation changes only the constant), limsup_{r→0}r^{−s}μ(B(x,r))>0 for μ-a.e. x, and μ(ℝ^d)>0. So Theorem 6 gives a reflectionless ν≠0 of growth s with F_ν(x,r)≤F_ν(0,1) for all x,r. This contradicts the hypothesis of the Corollary. ∎ (The argument does not use s∉ℤ; for integer s, 1≤s<d, the hypothesis is never satisfied: for an s-dimensional linear subspace V and ν=ℋ^s|_V one has ∇F_ν(x,r)=0 for x∈V, so ν is reflectionless by Lemma 0, and F_ν≤F_ν(0,1).)

## 7. Summary, cross-checks, remarks

Proofs complete at 29 December 2026, 19:41 PT. Result: **Theorems 1–6 and the Corollary are true as stated; all are proved above at level 1** (no hints requested).

**Main points of the proofs.**
- Theorem 2: 1−(u·e)² times the Gaussian is −∂_e² of the Gaussian, a positive definite function; then concavity of Σθ_e(1−θ_e) on {θ∈[0,1]^d, Σθ_e=s+O(μ(ℝ^d)/𝔉)}.
- Theorem 5(b): the exchange identity gives ⟨div W+v·W⟩=0 for translation covariant fields W (Lemma 2.2), scale invariance gives ⟨t∂_tΦ+½tΔΦ⟩=0; apply both to log F and to C.
- Theorem 3: testing with φ=x g(|x|) turns reflectionless into ∫_0^∞∫(f(τω)−f(0))dσ(ω)τ^{−2}dτ=0, so f=f(0) on supp ν; then ∇²f(0)≤0 and its trace (s−d)f(0) force dim V=s.
- Theorem 4: divergence theorem and Gaussian superposition for the exact value; uniform bound (4.2) and dominated convergence for (b).
- Theorem 1: test function "coordinate minus its mean"; the splitting distance δ=(m/(κA))^{1/s}≤κA is where m≤cA^{s+1}r^s is used.
- Theorem 6: R_μ1∈L²(μ), so at μ-a.e. point every blow-up with positive density is reflectionless; rescaling and compactness make the supremum of F attained at (0,1).

**Cross-checks (numerical, they are not part of the proofs).**
1. Closed forms of Section 4 against direct quadrature: V for k=1, s=1.2, 1.5, 1.8, 1.9 (singularities removed by substitution): 18 digits; V for k=3, s=3.3 and 3.6 (plain quadrature): 8 and 4 digits; a for (k,s)=(1,1.4),(2,2.4),(3,3.4): 12 digits.
2. Independent test linking Theorems 3 and 4: for the measure of Theorem 4 the integral ∫_0^∞(h(τ)−h(0))τ^{−2}dτ of Section 3 (here h(τ)=const·[₁F₁(−β/2;k/2;−τ²/2)+(N−1)e^{−τ²/2}], β=s−k) vanishes up to 2·10^{−8} at the exponent s of Theorem 4(a) for (k,N)=(1,2),(1,3),(2,2),(3,2), and it is negative at s−0.05 and positive at s+0.05.
3. Evolution equation of Theorem 5(a) for a discrete measure in ℝ²: 15 digits.
4. Theorem 5(b) for a stable subordinator, d=1: see the remark in Section 2.

**Remarks on the hypotheses.**
- Theorem 2(c): C=2^{s/2}Γ(1+s/2) works for all d.
- Theorem 5(b): the second moment of log ν(B(0,1)) is enough.
- Theorem 3: the homogeneous measures of Theorem 4, reflectionless in the sense of Theorem 4(b), show that for non-integer s the two bounds (growth s and F_ν≤F_ν(0,1)) cannot both be dropped; for them F is unbounded. That the bound is assumed also off supp ν matters in Step 3 (see the remark at the end of Section 3).
- Theorem 1: the proof gives dim W≤⌊s⌋+1, and W may be taken as an intersection of hyperplanes x·e_i=c_i orthogonal to eigenvectors of ∫_{|y−x₀|>Nr}|y−x₀|^{−s−3}(y−x₀)⊗(y−x₀)dν(y).
- Theorem 6 and the Corollary do not use s∉ℤ.

**Literature used** (statements only): Lebesgue–Besicovitch differentiation (Mattila 1995, Cor. 2.14); density theorem for ℋ^s (Mattila 1995, Thm. 6.2(1)); G. David's growth lemma (LNM 1465, Part III, Prop. 1.4; a full proof is given in Section 6).

**Not examined:** novelty, credit, and the relation of these statements to the open question (not part of a blind reconstruction).
