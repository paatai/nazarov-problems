Curated by Paata Ivanisvili

# N133 (constructor A), level 2 hints: statements only, in the order of use

C, c > 0: absolute constants. E_n = sums Σ_{j≤n}c_je(λ_jx), λ_j real. [z±r]=[z−r,z+r].

## Part I (Theorem C); n=R/ν, L=log(en)
f = trigonometric polynomial with spectrum in Λ, |f| not constant; m(t)=μ{|f|≤e^t}; Φ(n)=sup{(F([16n],3ρ)+L)/ρ : 2^{−15}/n≤ρ≤1/500}.

**One step.** Let 0<ν=m(t)<1. Then ‖f‖²≤2e^{2t}, or there are g≥0, c_0∈(0,1] with m(t+g)≥(1+c_0)ν, g≤CL²Φ(n)c_0, c_0≥1/(CnL²). (Iterate.) From now on t=0, E={|f|≤1}, H=𝕋∖E, ε=2^{−15}/n, |H|>ε.

**Clean radius.** r(z), z∈E: the largest r such that H has density ≤ε in [z±s] for all s≤r. σ = median of r on E.

**Filling.** N = σ/4-neighbourhood of {r≥σ}. Then ∫_N|f|²≤Cn.

**Determinantal selection.** σ_1=σ/32, m=[16n], f=Σc_λe(λx). The Gram determinants D_l of l shifts f(·+s_i), averaged over s∈[0,σ_1]^l, satisfy av D_{m+1}≤Cn⁵ av D_m. Hence there are m frequencies of f whose exponentials span T*⊂L²(0,σ_1) (normalized) with Σ|c_λ|²dist(e(λ·),T*)²≤Cn⁵; so there are p_y∈E_m (y∈𝕋) with ∫_𝕋 σ_1^{−1}∫_0^{σ_1}|f(y+x)−p_y(x)|²dxdy≤Cn⁵.

**Good windows.** If r(z)≤σ, there is an arc W, |W|=r(z)/q, q=320⌈log₂(1/ε)⌉, 5W⊂[z±2r(z)], whose density d_W=|H∩W|/|W| is ≥ε, with either d_W≤1/1000 and |H∩5W|≤2d_W|5W|, or d_W=1/1000.

**Transition.** There are such W_i with disjoint 5W_i, S=Σ|W_i|≥ν/(CL), and p_i∈E_m with Σ∫_{5W_i}|f−p_i|²≤Cn⁵. For a subfamily of total length ≥S/2: 1<|f|≤exp(F(m,3d_W)+CL) on a part of W_i of measure ≥½d_W|W_i| (if d_W=1/1000: 1<|f|≤e^{Cn}).

## Part III (Theorem B); ℓ=log n
W=[±½], |p|≤1 on 5W∖H, ρ'=max(ρ,1/n)≤ℓ^{−17}; h=ℓ⁴, J=⌈ℓ⌉+1, w_i=e^{−hi}, ξ_i=e^{h(i+1/2)}. P_i = partition of the frequencies into maximal groups with consecutive gaps ≤ξ_i. A gap has index l if it lies in (ξ_{l−1},ξ_l]. p_γ = part of p in the class γ.

**Linear Remez lemma.** P in a q-dimensional translation invariant space of exponential polynomials, I an interval, 0<κ≤¼, 0<w≤κ|I|/8, V⊂I, I∖V≠∅ a finite union of closed intervals of length ≥w, |P|≤1 on I∖V, |V+[±w]|≤v|I|, Y=log(|I|/w). Then log|P(y)|≤C(1+qvY/κ)Y+C log(eq) if dist(y,∂I)≥κ|I|.

**Extraction.** γ∈P_i, r≤½, rξ_i≥n⁴, [y±r]⊂5W: |p_γ(y)|≤Cℓ sup_{[y±r]}|p|+e^{−n²}.

**Few clusters, small density.** x∈W, 1≤R_1≤3/2, 1/n≤κ≤1/8, w≤n^{−3}, |z−x|≤R_1−2κ, a,d≥0, m≥C an integer. Q∈E_n has its frequencies in N_0 intervals of length ≤1/w; |Q|≤e^a on [z±w]∖H, |H∩[z±w]|≤2dw; |Q(y)|≤e^{a+m/2}(|y−z|/w)^m for |y−z|≥w, |y−x|≤R_1; |Q(y)|≤(C(1+|y|))^n on ℝ. Then |Q|≤C√n·e^{a+CdN_0m} on [z±w/4].

**Typical point.** For γ∈P_{k+j}, k≥2, let β_0 be the largest class of P_{k−2} in γ, μ_k(γ)=#γ−#β_0; for k≤1 μ_k(γ)=#γ. There is x∈W∖H with
(T1) |H∩[x±r]|≤Cρr, 0<r≤2;
(T2) |q(x)|≥n^{−6(μ_k(γ)+D)}sup_{[x±2w_k]}|q| for k≥0, 1≤j≤J, γ∈P_{k+j}, γ∉P_{k−2}, 0≤D≤n²; here q is p_γ with p_{β_0}=e(λx)A replaced by e(λx)·(Taylor polynomial of A of degree <D at the centre of the interval [lw_k,(l+1)w_k] that contains x); q=p_γ, D=0 if k≤1;
(T3) |p_γ|≤2|p_γ(x)| on [x±w_{i+2}] for γ∈P_i.

**Growth function.** U(θ)=log⁺sup_{[x±Re^{−θ}]}|p| with an R∈[1,5/4] such that log⁺sup over the radius R+1/(8ℓ) is ≤2G, G:=U(0). Γ(θ)=1+sup(U(θ−s)−U(θ))/max(1,s) over the s>0 with Re^{s−θ}≤R+1/(8ℓ). There are θ_k∈[kh+1,kh+h/4] with Σ_{k∈K}Γ(θ_k)≤3#K+20ℓG/h for all finite K⊂{1,2,…}. θ_0=0, r_k=Re^{−θ_k}, u_k=U(θ_k), X_k=u_k−u_{k+1}, X_*=K_1²ℓ⁶ (K_1 a large constant).

**Steep step.** Let X_k≥X_*+K_1ℓ²Γ(θ_k) (k=0: X_0≥max(G/2,X_*)). Then for some 2≤j≤J: X_k≤Cℓ^{15}ρ'Σ_{γ∈P_{k+j}}μ_k(γ). On the way: there are j, M≥1, τ≤X_k/3 such that M classes of P_{k+j} have sup|p_γ|≥e^{u_k−τ} on [x±r'], at most eM classes of P_{k+j−1} have sup≥e^{u_k−τ−X_k/4J} on a slightly larger interval, r'≈r_k, and μ_k(γ)≥X_k/(17ℓ) for the M classes.

**Small to large.** Σ_{k≥2}Σ_{γ∈P_{k+j(k)}}μ_k(γ)≤(J+2)n log₂n for all choices 1≤j(k)≤J.

**Flat steps.** k≥2 not steep, D_k=X_*+K_1ℓ²Γ(θ_k), u_k≥4D_k, N_1=c/(ρ'h). (a) At least N_1 classes β∈P_{k−2} have sup_{[x±r_k]}|p_β|≥e^{u_k−2D_k}. (b) If at most N_1/8 gaps have an index in [k−1,k'], k'≥k, then u_{k'}≥u_k−3D_k.

**Sum.** G/2≤ΣX_k (steep k) +4ΣD_k over a sequence of flat "states" k, each followed by the first k' at which more than N_1/8 gaps have been met; there are ≤Cℓ⁴nρ' such states, and the term with G/h in the sum of the Γ(θ_k) is absorbed.
