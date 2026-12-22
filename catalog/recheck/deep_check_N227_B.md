Curated by Paata Ivanisvili

# N227 and N084(a): independent complete reading of arXiv:2609.11444v2, Theorem 1.6 (reading B)

Started Tuesday 22 December 2026, 02:04 PT. First version saved 02:24 PT. Verdict and all sections up to Section 11 final at 02:32 PT; Section 12 was added at 02:37 PT and last changed at 02:57 PT.

## 0. Answers

1. **Lower bound (Theorem 1.6 = Theorem 6.1): correct.** One imported statement, the small cube estimate (Proposition 6.3), is stronger than its printed source: Donnelly and Fefferman prove it for "a suitable cube", the paper uses it for arbitrary cubes. The stronger statement is true. Section 4 contains a complete elementary proof, and also a change of base points after which the printed statement is enough. So nothing remains open. Everything else in the proof is complete as printed.
   **Sharpness (Proposition 6.6): correct and complete** for every n ≥ 3, including n = 3.
2. **N227: answered completely; the answer is yes, for every d > 0.** More precisely |{P>0} ∩ B| ≥ c (log(1+N))^{−2}. The step from Theorem 1.6 to polynomials is not in the paper; it takes four lines (Section 5).
3. **N084: part (a), the question of Nazarov, Polterovich and Sodin on harmonic functions, is answered:** the optimal bound has the exact order (log β)^{1−n} for every n ≥ 3. **Part (b), eigenfunctions on manifolds, is not treated** (Section 6).

**Verdict: Theorem 1.6 VALID WITH FIXES (one fix, complete, given here); Proposition 6.6 VALID.** By the rules of the catalog: positive reading; SOLVED (preprint) if the other reading is positive too.

## 1. What was read, and independence

- **Text read:** Zhehui Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, arXiv:2609.11444v2, 22 September 2026, 43 pages; TeX source (md5 b91a57783d351327239c5936381c4467) and PDF (md5 4d414d3576ee7cd16e05b9166adaca8f). Version 1 (10 September 2026) contains only the result on nodal volume. There is no version 3. Sections 1–6 were read line by line, twice. Appendix A (another proof of Nadirashvili's conjecture) is not used by Theorem 1.6 and was not read.
- **Sources opened for the comparison of hypotheses:** Logunov–Priya–Sartori, arXiv:2303.07165 [LPS] (Lemma 6.5 with proof, Claims A.4 and C.4, Appendix C); Nazarov–Polterovich–Sodin, arXiv:math/0402412 [NPS] (§§2, 6.1, 7.4); Logunov, arXiv:1605.02589v3, Theorem 1.2; Donnelly–Fefferman, Invent. Math. 93 (1988) [DF], pp. 174–177; Erdélyi's Remez inequality for trigonometric polynomials, through his paper of 2018, which contains a stronger form. *Not opened:* the sources of Theorem 1.3 of the paper (upper bound for the nodal volume; standard). By Remark R6 below, Theorem 1.6 does not need it.
- **Independence.** Neither the report of the other reader nor any file in `targets/positivity-volume-analytic` was opened before this verdict was written. I did read the sheets N227 and N084. They contain a one-page outline of this project's own proof of the same theorem. So I knew the scheme of that proof (layers, compactness, bounded doubling, spherical average of the function of [NPS]) but none of its details. In a list of running processes I saw that the other reader also runs a numerical check of the sharpness example; I saw the name of the script, not its content or output.

## 2. The theorem and the structure of the proof

**Theorem 1.6 (verbatim).** "Let B=B(p,1)⊂ℝⁿ be a unit ball and n≥3. There exists a positive constant c_n, depending only on n, such that every non-zero harmonic function u: B→ℝ with u(p)=0 satisfies ℋⁿ({u>0}∩½B) ≥ c_n(log(1+𝒩(½B)))^{1−n}." Here 𝒩(½B) = log₂(sup_B|u|/sup_{½B}|u|).

Scheme:
(i) For stable growth, i.e. 𝒩(B₂) ≤ S𝒩(B_{1/2}), the function g = |∇log|f|| is at least a𝒩 on a set of measure ≥ η(n,S). This uses a lower bound for ∫g^{1/2} (Section 4 of the paper) and an upper bound for ∫g^{3/4} (Section 3). Near such points f has a zero at distance ≤ L₀/𝒩.
(ii) Outside a set of measure η/2 the function has bounded L²-doubling at the scale 1/𝒩 (Lemma 6.4). With a zero nearby, the mean value property gives a definite part of a ball of radius ~1/𝒩 on which f > 0. A covering argument gives |{f>0}∩B₂| ≥ c(n,S).
(iii) In general, split 11/10 ≤ |x| ≤ 19/10 into layers on which the frequency is constant up to the factor 10. There are at most C log(1+𝒩) of them. A layer of width w contains a ball of radius ~w with stable growth, hence a volume ≥ c wⁿ on which f > 0. The widths have sum ≥ c, and Hölder's inequality gives the exponent 1−n.

## 3. Table

| Statement (numbering of v2) | Verdict | What was checked |
|---|---|---|
| Lemma 2.1 (compactness of T⁻¹log\|f\|) | VALID | Jensen: R′/\|ζ\| > (3/2)/(5/4) = 6/5, so m_j log(6/5) ≤ 2CT_j. Blaschke factor; Re(R²−ᾱz) > 1/4 and \|R²−ᾱz\| ≤ 5/2 for \|z\| ≤ 3/4. Zeros are symmetric and are moved to Im ≤ 0, which changes nothing on ℝ. L¹-continuity of a ↦ log\|·−a\| up to the real axis. Im F_j ≥ 1. With F = X+iY: Im w = −2X/(X²+(Y+1)²), hence \|Im w_j\| ≤ min(1,2\|v_j′\|) ≤ C_q\|v_j′\|^q. w_j is continuous up to I (value 1 at real zeros). Harmonic measure of the half disc; reflection; w ≠ 1 on I by the maximum principle, so F is holomorphic across I with Re F = 0. U_x = −Re F, so the trace of U is constant on I. log\|x+iy−a\| decreases as y↓0 because Im a ≤ 0: this gives the value of the potential at *every* x. Truncation of the kernel gives the pointwise upper limit. |
| Corollary 2.2 (lower bound for ∫\|f′/(Tf)\|^q) | VALID | By contradiction: −ε ≤ limsup v_j(0) ≤ c and c\|J\| = lim∫_J v_j ≤ −b\|J\|, but ε < b. The constants depend only on (C,b,ε,q,s,J). |
| Theorem 3.1 (Logunov) | import, matches | ℋⁿ⁻¹({u=0}∩B(p,r)) ≥ c_n r^{n−1} if u(p)=0. |
| Proposition 3.2 (∫g^q ≤ C(1+ℋⁿ⁻¹)^q, q<1) | VALID | g ≤ 2n/min(1/20,d(x)); packing with balls of radius t/3; the t-neighbourhood of the zero set has volume ≤ C t ℋⁿ⁻¹; weak type estimate and integration, which needs q < 1. Empty zero set included. |
| (4.3)–(4.8) frequency identities | VALID | dβ/dlog r = 2Σ(k−β)²p_k ≥ 0; log(L(r₂)/L(r₁)) = ∫β/t; L(a) ≤ M(a) ≤ C(n,a/R)L(R). |
| Lemma 4.2 (inner decay) | VALID | 𝒩log2 − logC₀ ≤ β(21/20)log(21/10); M(149/100) ≤ C₁L(299/200) ≤ C₁M(3/2)exp(−c_n𝒩log(300/299)). |
| Lemma 4.3 (outer growth) | VALID | 9/4 = (3/2)^θ(7/2)^{1−θ}, θ = log(14/9)/log(7/3) ≈ 0.521; absorption of M(4)^{1−θ}. |
| Lemma 4.4 (many good directions) | VALID | \|P_k(ξ)\| ≤ C(1+k)^{(n−2)/2}3^{−k}M(3); truncation at m = ⌈Λ𝒩⌉; Remez on great circles through a maximum point with loss e^{C₁ms}; \|sin t\| ≥ s/(4π) off a set of length s/2; double covering of the sphere. Order of choices: Λ, then s, then δ = c s^{n−1}, then the threshold for 𝒩. |
| Remez inequality (Erdélyi 1992, Theorem 2) | import, matches | The 1992 paper was not opened. The author's 2018 paper gives max\|Q\| ≤ T_{2n}(sec(s/2)) if \|{\|Q\| ≤ 1}\| ≥ 2π−s, and T_{2n}(sec(s/2)) ≤ e^{2ns} for s ≤ 1/2. |
| Proposition 4.1 and the left inequality of (4.35), ∫_{B_{8/5}}g^{1/2} ≥ c𝒩^{1/2} | VALID | φ(ζ) = f_ξ(3/2+ζ/4): \|3/2+ζ/4\| < 2 on 𝔻₂; [−7/100,−3/50] is mapped to [593/400,297/200] ⊂ (0,149/100); change of variables gives ∫_{37/25}^{38/25}\|∂_r log\|u\|\|^{1/2}dr ≥ (κ/2)𝒩^{1/2} for every good direction ξ. |
| Lemma 5.1 (stable ball; [LPS, Lemma 6.5]) | VALID | I read the proof in [LPS]. The ball of radius w touches the sphere \|x\| = ρ from inside at a maximum point of \|u\|; 4D ⊂ {ρ−5w ≤ \|x\| ≤ ρ+3w}. Growth across half of D gives 𝒩(D/2) ≥ c v w, and the frequency bound on the shell gives 𝒩(2D) ≤ C v w. Needs v w ≥ L_n log(1/w). A direct proof is in R7. |
| Theorem 1.3 (ℋⁿ⁻¹({u=0}∩B) ≤ C𝒩(B)) | import, standard | Source not opened. If u has a zero in B then 𝒩(B) ≥ c_n by compactness, so the form without an additive constant is consistent. Not needed: Remark R6. |
| Lemma 6.2 (balance) | VALID | M² ≤ (d₀/\|B\|)∫_B f², ∫_B f = 0, so M\|{f>0}∩B\| ≥ ½∫\|f\| ≥ ∫_B f²/(2M). |
| **Proposition 6.3** (small cubes; [DF, Prop. 5.11], [LPS, Prop. C.1]) | **VALID WITH FIXES** | True, but quoted in a stronger form than printed in [DF]. Complete proof in Section 4. |
| Lemma 6.4 (bounded doubling at scale L₀/T) | VALID (with Section 4) | Three-sphere step with θ = log(4/3)/log4 and a chain of bounded length; extension to ℂⁿ by [LPS, Claim C.4]; mesh fixed before ε; two grids shifted by h/2: overlap 2^{−n}hⁿ > 2^{−n−2}hⁿ; √n h < r/2; all cubes of the chain lie in x+[−17r,17r]ⁿ, and only centres near bad cubes are removed: measure ≤ C(n,A₀,L₀)ε. |
| Proposition 6.5 (stable growth ⇒ \|{f>0}∩B₂\| ≥ c) | VALID | Hölder with exponents 3/2 and 3: \|E\| ≥ c₀³/(8C₀²). A zero in B(x,r) follows from g(x) ≥ a𝒩 if L₀ > C_n/a and 𝒩 is large. B(z,4r) ⊂ B(x,16r). Disjoint balls B(z_i,2r), covering by B(z_i,5r). |
| Theorem 6.1 (= 1.6) | VALID | Case β(11/10) ≤ v_*: doubling 2^{n+2v_*} on B_{1/2}, B₁, and 𝒩 ≥ c_n because u(0)=0. Case β(11/10) > v_*: β(19/10) ≤ C(𝒩+1), number of layers m ≤ C log(1+𝒩) (uses 𝒩 ≥ c_n again), Σw_j = 1/50, discarded width ≤ 1/100, v_jw_j ≥ 50Q, v_jw_j/log(1/w_j) ≥ eQ, 4D_j disjoint. Hölder: Σw_jⁿ ≥ m^{1−n}(Σw_j)ⁿ. 𝒩 = ∞ is trivial. |
| **Proposition 6.6** (sharpness) | **VALID** | See Section 7. |
| Remark 6.7 (no larger order is possible) | VALID | From 𝒩_R → ∞. |

Small remarks on the text, without influence on the result: the lower bound 𝒩 ≥ c_n is used in both cases of the proof of Theorem 6.1 but mentioned only in the first; the abstract states the theorem for u harmonic in 4B, the theorem itself only needs u harmonic in B.

## 4. The fix: the small cube estimate for arbitrary cubes

**The discrepancy.** Proposition 5.11 of [DF] says (verbatim): "Suppose R is a suitable cube contained in Q. Subdivide R into cubes R_μ of sides having length B₅/d." Its proof begins: "We may assume G(0) = 1. Choose R ⊂ W(U) where W(U) is obtained from Lemma 5.10." There W is a fixed polynomial map, which depends only on n. It sends the coordinate hyperplanes to 0 and their complement into itself, its Jacobian vanishes on the coordinate hyperplanes, and U is an open set on which W is a diffeomorphism. So a cube R ⊂ W(U) does not meet the coordinate hyperplanes; in particular 0 ∉ R. Proposition C.1 of [LPS], and Proposition 6.3 of the paper, state the estimate for every sub-cube R ⊂ ½Q₀ and refer to [DF]. Lemma 6.4 of the paper applies it to cubes of side ½ (in the variable z) that contain 0 near their centre. This is not covered by the printed text of [DF].

**Repair A (with [DF] exactly as printed).** Fix a cube c+[−ℓ,ℓ]ⁿ ⊂ W(U); it depends only on n. Inequality (6.7) of the paper holds, with the same proof, for |p| ≤ 17/10 and for every smaller b = b(n). Take patches K_α of side sℓ/4 with centres p_α, points a_α with |a_α−(p_α−sc)| ≤ sℓ/16 and |f(a_α)| ≥ e^{−C₁T}, and the two grids on cubes of side sℓ with centre p_α. In the variable z = (x−a_α)/s both cubes lie in c+[−ℓ,ℓ]ⁿ, because ℓ/16+ℓ/2 < ℓ and the shift tends to 0. The rest of the proof of Lemma 6.4 is unchanged.

**Repair B (a proof for arbitrary cubes).** This makes the paper correct as it stands, and it does not use [DF]. Lemmas R1–R3 follow the proof of Proposition 5.1 of [DF] (near and far zeros, weak type (1,1)), with explicit constants. The passage to several variables is different: [DF] need the normalization F = 1 on the coordinate hyperplanes, here an integral bound for log G and the concavity of the logarithm are enough.

J = [−½,½]; avg_X is the mean value over X.

**Lemma R1 (one variable).** Let F be holomorphic in a neighbourhood of {|z| ≤ 2}, |F| ≤ e^{M} there, t₀ ∈ J, F(t₀) ≠ 0. Put Φ(t) = M − log|F(t)| ∈ [0,∞] and Φ₀ = Φ(t₀). Then
(a) ∫_J Φ(t)dt ≤ 24Φ₀;
(b) log|F(t)| = g(t) + Σ_{i=1}^m log|t−α_i| on J with m ≤ 5.5Φ₀ and |g′| ≤ 79Φ₀.

*Proof.* Let α₁,…,α_m be the zeros in |z−t₀| ≤ 5/4. Jensen's formula in |z−t₀| < 3/2 gives m log(6/5) ≤ Φ₀, so m ≤ 5.485Φ₀. Divide F by the Blaschke factors b_i(z) = (3/2)(z−α_i)/(9/4−(z−t₀)·conj(α_i−t₀)). The quotient F₁ has no zero in |z−t₀| ≤ 5/4, |F₁| ≤ e^M, and |F₁(t₀)| ≥ |F(t₀)|. So u = M − log|F₁| is harmonic and ≥ 0 in |z−t₀| < 5/4 and u(t₀) ≤ Φ₀. For t ∈ J we have |t−t₀| ≤ 1. Harnack's inequality gives u(t) ≤ 9Φ₀, and the gradient estimate in the disc of radius 1/4 about t gives |u′(t)| ≤ 8·9Φ₀ = 72Φ₀. On J the denominators have modulus between 1 and 7/2 and logarithmic derivative at most 5/4. This gives (b): 72+1.25·5.485 < 79. Moreover |b_i(t)| ≥ (3/7)|t−α_i| and ∫_J log(1/|t−α|)dt ≤ ∫_J log(1/|t|)dt = 1+log2. So ∫_JΦ ≤ 9Φ₀ + 5.485Φ₀(log(7/3)+1+log2) < 24Φ₀. ∎

**Lemma R2 (weak type).** For α₁,…,α_m ∈ ℂ and λ > 0: |{t∈ℝ : |Σ_i Re 1/(t−α_i)| > λ}| ≤ 4m/λ.

*Proof.* We may replace α_i by its conjugate, so let Im α_i ≤ 0. Then V(z) = iΣ1/(z−α_i) maps the upper half-plane into {Re V > 0}, and Im V(t) = Σ Re 1/(t−α_i) for real t. For Re V > 0 let ω(V) = 1 − θ(V)/π, where θ(V) is the angle under which the segment [−iλ,iλ] is seen from V. This is a harmonic function with values in (0,1), and ω ≥ ½ if |Im V| ≥ λ. So ω∘V is bounded, harmonic in the upper half-plane and continuous up to ℝ except at finitely many points. By the Poisson formula and monotone convergence
½|{|Im V(t)| > λ}| ≤ ∫_ℝ ω(V(t))dt = lim_{y→∞} πy·ω(V(iy)).
Since V(iy) = (m/y)(1+o(1)) and ω(V) = (2/(πλ))Re V + o(|V|) as V → 0, the limit is 2m/λ. ∎

**Lemma R3 (one variable, small intervals).** For K ≥ 1 and 0 < ε < 1 there is H₁ = H₁(K,ε) with the following property. Let D ≥ 1, let F, M, Φ be as in R1, F ≥ 0 on J, and Φ(t₀) ≤ KD for some t₀ ∈ J. Let an interval J′ ⊂ J be divided into intervals I_ν of length h ≤ 1/D. Then there is E ⊂ J′, |E| ≤ ε, with
H₁^{−1} avg_{I_ν}F ≤ F(t) ≤ H₁ avg_{I_ν}F for all ν and all t ∈ I_ν∖E.

*Proof.* Use R1(b): m ≤ 5.5KD, |g′| ≤ 79KD. Put c = ε/(88K), N₀ = 176K/ε, N₁ = 88K/ε, λ = 176KD/ε, and let E′ be the union of
E₁ = {t : |t−α_i| < ch for some i}, |E₁| ≤ 2chm ≤ ε/8;
E₂ = {t : more than N₀ of the α_i satisfy |t−α_i| ≤ 2h}, |E₂| ≤ 4hm/N₀ ≤ ε/8;
E₃ = {t : Σ_{|t−α_i|>2h} h²/|t−α_i|² > N₁}, |E₃| ≤ 2hm/N₁ ≤ ε/8, because each α contributes at most ∫min(1/4,h²/s²)ds = 2h;
E₄ = {t : |Σ_i Re 1/(t−α_i)| > λ}, |E₄| ≤ 4m/λ ≤ ε/8 by R2.
Let t ∈ I_ν∖E′ and t′ ∈ I_ν. The function g changes by at most 79K. Each of the at most N₀ zeros with |t−α_i| ≤ 2h contributes at most log(3h/(ch)) to log F(t′) − log F(t). For the other zeros put w_i = (t′−t)/(t−α_i); then |w_i| ≤ ½ and log|1+w_i| ≤ Re w_i + |w_i|², so they contribute at most h(λ + N₀/(ch)) + N₁. Altogether
F(t′) ≤ ΓF(t), logΓ = 79K + N₀(log(3/c)+1/c) + 176K/ε + N₁.
The mean over t′ gives avg_{I_ν}F ≤ ΓF(t) for t ∈ I_ν∖E′. If |I_ν∩E′| ≤ h/2, the mean over t ∈ I_ν∖E′ gives F(t′) ≤ 2Γavg_{I_ν}F for all t′ ∈ I_ν. The other I_ν have total length ≤ 2|E′|; add them to E′. The result is a set E with |E| ≤ 2|E′| ≤ ε, and H₁ = 2Γ. ∎

**Proposition R4 (several variables, arbitrary cube).** For n ≥ 1, K ≥ 1 and 0 < ε < 1 there is H = H(n,K,ε) with the following property. Let D ≥ 1. Let G be holomorphic in a neighbourhood of 𝒫 = {z∈ℂⁿ : |z_i| ≤ 2}, |G| ≤ e^M on 𝒫, G ≥ 0 on Jⁿ, and log G(0) ≥ M − KD. Let R ⊂ Jⁿ be a cube of side ½, divided into equal cubes Q of side h ≤ 1/D. Then there is a Borel set E ⊂ R, |E| ≤ ε, with
H^{−1} avg_Q G ≤ G(x) ≤ H avg_Q G for all Q and all x ∈ Q∖E.

*Proof.* Put Φ = M − log G ≥ 0. Apply R1(a) with t₀ = 0 in the variables x_n, x_{n−1},…,x_1, one after the other: ∫_{Jⁿ}Φ ≤ 24ⁿΦ(0) ≤ 24ⁿKD.
For x ∈ Q ⊂ R let G_j(x) be the mean of G over the first j coordinates of Q, with x_{j+1},…,x_n fixed; G₀ = G, G_n = avg_Q G. As a function of any of the remaining variables G_j is holomorphic near |z_i| ≤ 2, it is ≥ 0 on J and ≤ e^M in modulus. Since log is concave, Φ_j = M − log G_j is at most the corresponding mean of Φ, so ∫_RΦ_j ≤ ∫_RΦ ≤ 24ⁿKD.
Fix j ∈ {1,…,n} and let y denote the coordinates other than x_j. The minimum of Φ_{j−1}(y,·) over the side J_j of R is at most 2∫_{J_j}Φ_{j−1}(y,t)dt. So it is at most K₁D, K₁ = 4n24ⁿK/ε, except for y in a set of measure ≤ ε/(2n). For all other y apply R3 to F = G_{j−1}(y,·) with K₁ and ε/(2n). With H₁ = H₁(K₁,ε/(2n)) this shows that the Borel set
E_j = {x∈R : G_{j−1}(x) ≤ H₁G_j(x) ≤ H₁²G_{j−1}(x) is false}
has measure at most ε/n. Off E = ∪E_j the assertion holds with H = H₁ⁿ. ∎

**R5. Use in Lemma 6.4.** Let G_α(z) = (f^ℂ(a_α+sz))² as in the paper, with s so small that a_α+s𝒫 lies in the domain of f^ℂ. There |G_α| ≤ C_n²e^{2A₀T}, G_α(0) ≥ e^{−2C₁T} and G_α ≥ 0 at real points. Take D = AT and K = 1. The grids of the paper have the side 1/(2⌈AT⌉) ≤ 1/D in the variable z, and both cubes have side ½ and lie in Jⁿ. So R4 gives (6.9) of the paper for both grids, with a constant that depends only on n and ε. The mesh does not depend on ε. The rest of the proof of Lemma 6.4 is unchanged. (The same argument proves Proposition 6.3 as stated: for a cube R with |R| ≤ ε take E = R; otherwise the side of R is at least ε^{1/n}, which replaces ½; take K = C_n and D = d/C_n if the small cubes have side ≤ C_n/d.) ∎

**Remark R6 (Theorem 1.6 needs no estimate of nodal volume).** In Proposition 6.5 the bound ∫_{B_{8/5}}g^{3/4} ≤ C𝒩^{3/4} is taken from Proposition 3.2 (Logunov's theorem) and Theorem 1.3. It also follows from R1 and R2. On a line in a coordinate direction with F as in R1, |(log|F|)′| > λ ≥ 158Φ₀ has measure ≤ 8m/λ ≤ 44Φ₀/λ, so ∫_J|(log|F|)′|^{3/4}dt ≤ CΦ₀^{3/4}. Choose t₀ on each line such that Φ₀ is minimal; then Φ₀ ≤ ∫_JΦ. Integrate over the lines, use Hölder's inequality and ∫_{Jⁿ}Φ ≤ 24ⁿΦ(0) ≤ C𝒩, and add over the patches and the n directions. So, apart from standard facts on harmonic functions, Theorem 1.6 needs only two results from the literature: the Remez inequality on circles and the stable ball lemma of [LPS]. The second one has a short proof:

**R7. Lemma 5.1 directly.** Let v ≤ β ≤ 10v on [ρ−10w,ρ+10w] ⊂ [1,2]. Choose x₀ with |x₀| = ρ, |u(x₀)| = M(ρ), and let D = B((1−w/ρ)x₀,w). Then D ⊂ B_ρ, x₀ ∈ ∂D, ½D ⊂ B_{ρ−w/2}, and 4D lies in {ρ−5w ≤ |x| ≤ ρ+3w}. The L² norm of the Poisson kernel gives M(a) ≤ C_n(1−a/R)^{−(n−1)/2}L(R) for a < R. Hence
sup_{½D}|u| ≤ M(ρ−w/2) ≤ C w^{−(n−1)/2}L(ρ−w/4) ≤ C w^{−(n−1)/2}e^{−vw/8}L(ρ), sup_D|u| = M(ρ) ≥ L(ρ);
sup_{4D}|u| ≤ M(ρ+3w) ≤ C w^{−(n−1)/2}L(ρ+4w) ≤ C w^{−(n−1)/2}e^{40vw}L(ρ), sup_{2D}|u| ≥ |u(x₀)| ≥ L(ρ).
So 𝒩(½D)log2 ≥ vw/8 − C log(1/w) and 𝒩(2D)log2 ≤ 40vw + C log(1/w). If vw ≥ L_n log(1/w) with L_n large, then 𝒩(½D) ≥ c_n vw and 𝒩(2D) ≤ S_n𝒩(½D). ∎

*Numerical illustration (not used as an argument).* On 400 random polynomials the largest observed constants were 2.25 in R1(a) (claimed 24), 1.10 and 1.76 in R1(b) (claimed 5.5 and 79) and 2.13 in R2 (claimed 4). For three families of harmonic functions in the plane with D = 20,…,320 the 50, 90, 99 and 99.9 per cent quantiles of |log G − log avg_Q G| on a grid of mesh 1/D around the base point show no growth in D.

## 5. Match with N227

**Question (verbatim).** "Let P be a harmonic polynomial of degree N>0 in ℝ³ such that P(0)>0. Is it true that, for every d>0, there exists c_d>0 such that the measure of the set of points x in the unit ball satisfying P(x)>0 is at least c_dN^{−d}?"

**Answer from Theorem 1.6.** If P > 0 on B(0,½), the measure is at least π/6. Otherwise P has a zero p with |p| < ½, on a segment from 0 to a point of B(0,½) where P ≤ 0. Put u(y) = P(p+y/2) for |y| < 1. Then u is harmonic, u(0) = 0, u ≢ 0. On each line through 0 the function u is a polynomial of degree ≤ N in one variable, so |u| ≤ T_N(2)sup_{B_{1/2}}|u| ≤ (2+√3)^N sup_{B_{1/2}}|u| on B₁. Hence 𝒩 ≤ N log₂(2+√3) < 1.9N, and Theorem 1.6 with n = 3 gives
|{P>0}∩B(p,¼)| = ⅛|{u>0}∩B_{1/2}| ≥ (c₃/8)(log(1+1.9N))^{−2}.
Since B(p,¼) ⊂ B(0,1) and (log(1+1.9N))² ≤ C_dN^d for all N ≥ 1, the measure is at least c_dN^{−d}, with c_d independent of P and N. ∎

*Word by word:* dimension 3 — covered (n ≥ 3); P(0) > 0 instead of u(p) = 0 — handled by the reduction; unit ball — yes; every d > 0 — yes; c_d depends only on d — yes. **No part of the question remains open.**

*Exact order for polynomials.* This is not asked and not in the paper. With H_n and ℰ from Section 7 put v(x) = H_n(R+Rx₁,Rx′) − ℰ(R) + 1. In B₁ the set {v > −½} lies in {|x′| < 2/R} for large R. The Taylor polynomial of degree N of v at 0 differs from v by less than ½ on B₁ if N ≥ Ce^{3R}, because |v| ≤ 2exp(e^{3R}) in B₂. So for R = (1/3)log(N/C) it is a harmonic polynomial with value 1 at 0 and positivity set of measure ≤ C_n(log N)^{1−n} in B₁. A small homogeneous harmonic polynomial of degree N makes the degree equal to N. So the infimum over all P of degree N has the exact order (log N)^{−2} for n = 3, N ≥ 2.

## 6. Match with N084

**Printed text ([NPS, §7.4]).** "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds. This problem has the following counterpart for harmonic functions on the unit ball 𝔹⊂ℝⁿ, n≥3. Let u be a non-zero harmonic function on 𝔹 vanishing at the origin. What is the optimal bound for Vol({u>0}) in terms of its doubling exponent β(𝔹,u)?"

- **Harmonic functions: answered, for every n ≥ 3.** β(𝔹,u) = (log2)𝒩(½𝔹), and Vol({u>0}∩𝔹) ≥ Vol({u>0}∩½𝔹). So Theorem 1.6 gives Vol({u>0}) ≥ c_n(log(2+β))^{1−n}.
  *Optimality for the volume in the whole ball.* Proposition 6.6 estimates the volume in ½𝔹 with the doubling index from ½𝔹 to 𝔹. For the question one needs the volume in 𝔹. Take v_R(x) = u_R(x/2). Then Vol({v_R>0}∩𝔹) ≤ 2ⁿω_{n−1}R^{1−n}, and by the computation of Step 4 of the paper with the radii ¼ and ½, β(𝔹,v_R) = e^{2R} − e^{3R/2} + o(1), log β = 2R + o(1). So the order is attained. This variant is immediate but is not written in the paper.
  With the notation of the sheet: **Φ_n(β) ≍ (log β)^{1−n}**. So Φ_n(β) ≥ β^{−o(1)} is true, and Φ_n(β) ≳ 1/log β is false for every n ≥ 3. The belief of [NPS] that β^{1−n} is far from sharp is confirmed.
- **Eigenfunctions (first sentence; part (b) of the sheet): not treated.** The paper says: "No result for general variable-coefficient equations is asserted here."
- **Not determined:** the constants, and the behaviour of the best constant in n.

## 7. The sharpness example in detail

ℰ is entire, |ℰ| ≤ C₀ outside Π₊ = {Re z ≥ 0, |Im z| ≤ π/2} and |ℰ − exp exp z| ≤ C₀ in Π₊. I checked [NPS, (6.3), (6.4)] in the source, including the proof that the difference is bounded. The symmetrization ½(ℰ(z)+conj ℰ(z̄)) keeps both bounds.
*Direct construction.* For b ∈ (π/2,π) and a > 0 let Ω = {Re z > −a, |Im z| < b}, I(z) = (2πi)^{−1}∫_{∂Ω}exp(e^ζ)dζ/(ζ−z), and ℰ = 1_Ω·exp exp z − I(z). The integral converges because |exp(e^{x±ib})| = exp(−|cos b|e^x). By Cauchy's theorem ℰ does not depend on a and b; so it is entire. For given z choose b ∈ {0.6π,0.9π} and a ∈ {1,2} such that z has distance ≥ 0.4 from ∂Ω; then |I(z)| ≤ C. Finally |exp exp z| ≤ e on Ω∖Π₊.

H_n(t,y) = ∫_{S^{n−2}}ℰ(t+iy·ω)dμ(ω) is real and harmonic because Σω_j² = 1. For r = |y| ≥ 2 and t ≥ 0
H_n = (α_n/(i r^{n−3})) ∫_{t−ir}^{t+ir} ℰ(z)(r²+(z−t)²)^{(n−4)/2}dz.
In the open rectangle −1 < Re z < t, |Im z| < r one has Re(r²+(z−t)²) = r²+(Re z−t)²−(Im z)² > 0. So the power has a holomorphic branch, and the path can be moved to t−ir → −1−ir → −1+ir → t+ir. The endpoints t±ir are simple zeros of r²+(z−t)², and the exponent is ≥ −½ > −1, so small arcs contribute nothing in the limit. The new path lies outside Π₊ because r ≥ 2 > π/2; there |ℰ| ≤ C₀.
For n ≥ 4 this gives |H_n| ≤ C_n(1+t+r)^{n−2}. For n = 3 on the horizontal sides |r²+(z−t)²| = s|s∓2ir| ≥ 2rs, which contributes C√(ℓ/r), ℓ = t+1; on the left side Re(r²+(z−t)²) ≥ ℓ², which contributes Cr/ℓ. Both are ≤ C(ℓ+r).

u_R(x) = H_n(R+2Rx₁,2Rx′) − ℰ(R). For |x| < ½ and |x′| ≥ 1/R: |2Rx′| ≥ 2 and |H_n| ≤ C_n(1+3R)^{n−2} < ℰ(R), so u_R < 0. Hence {u_R>0}∩B_{1/2} ⊂ {|x′| < 1/R}, a cylinder of volume ≤ ω_{n−1}R^{1−n}. From |H_n(t,y)| ≤ exp(e^t)+C₀ and the values on the axis, log sup_{B_ρ}|u_R| = e^{(1+2ρ)R}+o(1) for ρ = ½, 1. So 𝒩_R log2 = e^{3R}−e^{2R}+o(1) and log(1+𝒩_R) = 3R+O(1). ∎

*Numerical illustration (not used as an argument), n = 3.* With ℰ defined by a Cauchy integral: H₃(t,r) for t = 1,2,3,4 is between 0.10 and 0.55 for r = 1.57, 2, 3, while H₃(4,0) = 5.1·10²³ and H₃(4,1) = 5.5·10¹¹.

## 8. Attempts to refute

- *Dimension two.* The same scheme with n = 2 gives 1/log β, which is the known sharp order of [NPS]. No contradiction.
- *Extension of the planar example* by constants in the other variables: volume ~1/log β, larger than (log β)^{1−n}. No contradiction.
- *Equality in Hölder's inequality (heuristic).* For the function u_R the frequency grows like e^{cRt}, so there are ~R layers of width ~1/R, and in each of them {u_R>0} has volume ~R^{−n}. The sum is R^{1−n}. Upper and lower bounds agree layer by layer.
- *Homogeneous polynomials of degree k:* β ≡ k, so there is one layer and the proof gives a volume ≥ c_n. For sectorial and zonal harmonics this is clear directly.
- *Functions with bounded frequency:* Case 1 gives a constant; 𝒩 is bounded below because u(0) = 0, so the right-hand side is bounded.
- *Growth concentrated near the boundary, 𝒩 = ∞:* the right-hand side is 0.
- *Order of constants in Lemma 6.4:* A₀, L₀ (from the first part of Proposition 6.5), then δ, then the mesh and ε, then T₀. There is no circle: L₀ and δ depend only on the moment constants.

## 9. The five weakest points and why they hold

1. **The small cube estimate for arbitrary cubes.** The printed source is weaker than the quotation. Two complete repairs are in Section 4.
2. **The pointwise upper limit in Lemma 2.1 at a prescribed point.** L¹ convergence would not be enough for Corollary 2.2. It holds because the zeros are reflected into the closed lower half-plane and carry positive mass; so the potential is the decreasing limit of its values from above, and the limit is the same constant at every point of I.
3. **The exponent in the Remez inequality in Lemma 4.4.** A loss e^{Cm} would destroy the proof, since ε = b/8 is small. The loss is e^{C₁ms} with s free, and s is chosen after the degree constant Λ.
4. **Counting and discarding layers.** The number of layers may be large only through log(1+𝒩); this needs β(19/10) ≤ C(𝒩+1), which follows from the monotonicity of β up to radius 7/2 < 4. Thin layers are discarded with a geometric series in v_j^{−1/2}, not by counting.
5. **n = 3 in the contour argument.** The kernel has the exponent −½ at both endpoints. It is integrable, and the horizontal sides are estimated directly.

## 10. Provenance and reception

One named author. Unrefereed preprint. Automated assistance is disclosed by the author, who states that he wrote and verified all statements and proofs and takes full responsibility. J. Greilhuber, A. Logunov and M. Sodin are thanked for the observation that the method for nodal volumes also gives the positivity set. The paper builds on [LPS] (stable growth, layers), [DF], [NPS] and Logunov's theorem.

On 22 December 2026 I found no later version, erratum, withdrawal, objection or published check, and no competing text (searches in arXiv by title words, topic and author). A later joint paper of the same author on critical sets (arXiv:2612.11442, 7 December 2026) does not cite it. Two citation indexes refused the queries because of request limits, so I have no citation data.

## 11. Proposed text for the sheets

**N227, "Previous results":**

> *Solution.* Z. Wang \cite[Thm.~1.6]{Wang} (preprint, version 2 of 22 September 2026): for n ≥ 3 every non-zero harmonic u on the unit ball B′ = B(p,1) with u(p) = 0 satisfies ℋⁿ({u>0}∩½B′) ≥ c_n(log(1+𝒩))^{1−n}, 𝒩 = log₂(sup_{B′}|u|/sup_{½B′}|u|), and the order is optimal. With the reduction above this answers the question: yes, for every d > 0, and even |{P>0}∩B| ≥ c(log(1+N))^{−2}. The application to polynomials is not mentioned in \cite{Wang}. The preprint is unrefereed; automated assistance is disclosed by the author. Its proof was read completely and independently twice by this project; one quoted estimate (Donnelly and Fefferman, Proposition 5.11) is used in a stronger form than printed, and a complete proof of that form is in the report of the second reading.

**N084, "Literature status":** part (a) solved by the same preprint, Φ_n(β) ≍ (log β)^{1−n}; part (b) not treated there.

Bibliography: Z. Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, arXiv:2609.11444v2 (22 September 2026), Theorem 1.6 and Proposition 6.6. H. Donnelly, C. Fefferman, *Nodal sets of eigenfunctions on Riemannian manifolds*, Invent. Math. 93 (1988), 161–183, Proposition 5.11. A. Logunov, L. Priya, A. Sartori, *Almost sharp lower bound for the nodal volume of harmonic functions*, Comm. Pure Appl. Math. 77 (2024), no. 12, 4328–4389.

## 12. Comparison with the other reading (written 02:37 PT, after the verdict)

I opened `deep_check_N227_A.md` (md5 7080e3557340f596b4eb01437fdaa6a5, saved 02:35 PT) after my verdict was on file (02:32 PT; md5 of that version 474a706be4306b2b03ba881922723666). Sections 0–11 above were not changed afterwards.

- **Same verdict on every statement and on all three questions.** Both readers found, independently, the same single discrepancy (Proposition 6.3) and the same first repair (change of the base points; Repair A here, Section 5 there).
- Reader A also notes that in [DF] the threshold for d may depend on ε, while Proposition 6.3 says "depending on n". This is harmless, because T₀ in Lemma 6.4 may depend on δ. R4 needs no threshold at all (D ≥ 1).
- *Different second proofs of Lemma 6.4.* Here: the small cube estimate for arbitrary cubes (R1–R5). There (6.5): bounded doubling on almost all lines through a point, then in all directions by Cauchy's estimate and a Remez inequality. I checked 6.5 of A step by step and found it correct.
- *Large gradient without nodal volumes.* Here R6 (lines in coordinate directions), there 6.4 (radii). Both are correct; the version of A is shorter.
- *Remez inequality.* A proves in 6.2 a version with the exponent 3m√s, which is enough for Lemma 4.4. I checked it: the even part about a maximum point is an algebraic polynomial in cos θ, (2+s)/(2−s) ≤ 1+4s/3 and arccosh(1+δ) ≤ √(2δ). So the last import disappears: **with R4–R7 and 6.2 of A, Theorem 1.6 rests on textbook facts only.**
- *Volume in the whole ball (N084).* A shows that u_R itself is negative in 𝔹 outside the tube, because for t < 0 all points t+iy·ω lie outside Π₊. This is simpler than my dilation and gives the same order.
- *Theorem 1.4 (nodal volume; Conjecture 1.3 of [LPS]).* It was not part of my task, but I read Section 5 of the paper completely, because the layers are defined there. I agree with A that the proof is correct: the terms 10^j w_jⁿ and Hölder's inequality with Σ10^{−j/(n−1)} avoid a loss from the number of layers. Section 5 uses Logunov's theorem (Theorem 3.1). Appendix A of the paper gives another proof of that theorem; reader A has read it, I have not.
- *Remark on A, without influence on the result:* the bound for H_n has the number (6.26) in v2, not (6.13) (corrected by A in the meantime). A wrong time in the head of the first version of A was corrected by A at 02:37 PT; the verdicts did not change, also not in its last version that I saw (md5 9e89380592883ace5c7a0e96c39e755e, with a comparison with the project's own proof).
- *Earlier remark.* The audit of the project's own proof (`targets/positivity-volume-analytic/audit_hostile_A.md`, Section 5, 21 December) had already noticed the words "a suitable cube" and suggested a change of base points, without pursuing it. The own proof does not use the preprint and gives the same bounds.

**Comparison of Sections 0–3 in detail (02:57 PT; report A with md5 5b459146fc04bb25a252eb2f8a9c5cac).** There is no contradiction. My Sections 0–3, 5 and 6 correspond to Sections 0–3 of A.

| point | A | B | result |
|---|---|---|---|
| hypothesis of Theorem 1.6 | u harmonic in B is enough (the abstract says 4B); 𝒩 ≥ c(n); 𝒩 = ∞ is trivial | the same | agree |
| reduction for N227 | zero p with \|p\| < ½, u(y) = P(p+y/2), Chebyshev on lines, 𝒩 < 2N | the same, 𝒩 < 1.9N (log₂(2+√3) = 1.89997) | agree; the sheet uses 2N. The reduction takes three lines and is ours: the preprint does not mention polynomials |
| bound for N227 | (c₃/8)(log(1+2N))^(−2) | (c₃/8)(log(1+1.9N))^(−2) | the same up to the constant |
| exact order for polynomials | Taylor polynomial of u_R of degree D ≥ 2exp(5R), plus 1; degree at most D | the same idea in other coordinates, N ≥ Ce^(3R), and a small homogeneous polynomial of degree N | both correct; the small term is needed if the degree must be exactly N, as in the question |
| N084(a), volume in the whole ball | u_R itself is negative in 𝔹 outside the tube; log β = 3R + o(1) | dilation u_R(x/2); log β = 2R + o(1) | both correct; the sheet uses A |
| N084(a), all values of β | R = ⅓log β gives β(𝔹,u_R) = β − β^(2/3) + o(1) ≤ β for large β; for bounded β nothing is to be shown | not written out | A is more complete |
| N084(b) | not treated in the preprint | the same | agree |
| Theorem 1.4 (nodal volume) | valid; answers no printed question of the list | valid (read with Section 5 of the preprint) | agree |

**Second proof of the project.** For the sheet I read `targets/positivity-volume-analytic/blind_reconstruction_A.md` line by line in the case of harmonic functions and polynomials: Lemmas 3–7, Propositions 8 and 9 and Theorem L for the Euclidean metric, Sections 7.1, 7.3 and 8.1. It is correct. It does not use zeros, moments of the logarithmic gradient or frequency layers, and it was written before the preprint was opened. So there is a proof of Theorem 1.6 that is independent of the preprint.

**Conclusion: two independent complete readings, both positive. N227: SOLVED (preprint). N084: part (a) SOLVED (preprint), part (b) not treated.**
