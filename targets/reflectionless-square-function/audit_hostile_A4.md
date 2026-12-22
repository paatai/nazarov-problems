Curated by Paata Ivanisvili

# Hostile audit of `constructor_A4.md` and `constructor_A5.md` (N052(a), limits of the method for s >= 4/3)

Audited versions: `constructor_A4.md` md5 956ed415a93798baf34228778c3875a1, `constructor_A5.md` md5 a67490f27527c3dee01c391e91d8ebab (both equal to the ready files), statements `blind_statements_A4.md` 6e65ce29..., `blind_statements_A5.md` 2de69016..., `errata_A.md` 62acb235.... Tuesday 22 December 2026, started 11:42 PT; final version 12:16 PT.
Disclosure: the two statements files were read because the task names them. No blind reconstruction was opened. Notation of the audited files: κ_c=2(2-s), τ=σ-2, 𝒦=𝒮+N.

# 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A4.1 (no control of an even square function) | VALID |
| Theorem A4.2 under (S') (3.1–3.6) | VALID; second proof of its critical step in Section 3.1 below |
| Theorem A4.2 under (S) (3.7) | VALID |
| Proposition A4.3 | VALID; one sentence should be added (R1) |
| Corollary A4.4 | VALID |
| Theorem A4.5 (non-negative densities, (S')) | VALID |
| Theorem A5.1, Corollary A5.2 | VALID |
| Remarks on what this means for N052(a) (A4: Comment 2 and 5.1; A5: 4.2; `errata_A.md`, item 1; last sentence of the A5 ready file) | TOO STRONG; fixes W1–W3, no proof is affected |

**No error in a proof was found.** The results are statements about one way to use the cubic identity. They say nothing about N052(a). The two statements files agree with the theorems of the constructor files.

# 2. Line by line

**A4, 2.1–2.3.** Ξ_R and |y∧z| are symmetric functions of the triangle; the two linear maps have determinant ±1; so ∬NG_R=0. The substitution z=y-u, the exponents (convergence at u=0 iff θ<d-σ_1, at ∞ iff θ>d-σ_2; C_θ<∞ needs θ<d-1, s+θ<d, s+1+θ>d), and the vanishing of the y-integral are correct. κ_2<=2 is used for s+1+θ>d. The expansion has non-negative coefficients, the exchange of the sums is dominated by |𝒦|G_R. The limit in 2.3 is correct.
**3.1.** Correct. "For almost every v" means almost every v with χ(v)>0.
**3.2.** Symmetries, the substitutions (y,z)->(-y,z-y), (-z,y-z) and the values x(ω,ω), x(ω,2ω) recomputed: correct.
**3.3.** The six orders of the points, dy'=ω_1^{-d}dω, the bound for g (this is the place where s>1 is used: one needs A' in (2-s,1)), the bounds for φ and the oddness: correct.
**3.4.** See Section 3.1.
**3.5.** (U+V)^2<=4UV forces U=V; s(2^{-j}λ)=2^{jA}s(λ) contradicts s(λ)->0. Correct.
**3.6.** Polar coordinates, the Mellin transform on κ_1<Re κ<κ_2, and L~(1-A)>0 recomputed: correct.
**3.7.** See Section 3.2.
**3.8.** N^- is integrable against G_R, N^+<=N_1^-+N_2^-; correct. 𝒦_1 need not be a function of the side lengths.
**3.9.** (3.10): the density of ((gω)'',(gω_2)'') is bounded near (0,0) because the map from orthonormal pairs (dimension 2d-3) to R^{2(d-2)} is a submersion there; the three cases (a, b small or not) are fine. Weak-* convergence of B_h|y∧z|^{d-2} is used against 𝒦 in L^1(|y∧z|^{-(d-2)}dydz) on bounded sets, correct. γ is convex with γ'(π/2)=0; the formula for (a-|φ-φ'|)_+ needs a<=π/2, which holds. First variation at a null vector of a form that is non-negative on the cone, truncation, uniqueness theorem, differentiation in A_2: correct. The final reduction ρ->ρ_+=2max(ρ_o,0) is correct.
**4.** ∬𝒮G is bounded uniformly in δ (inner integral O(r^ν), ν=1-κ/2-δ, both ranges of |η| checked), and M_l(0)>0 would give c/δ. Correct with (R1).
**A5.** Every formula of 2.1–2.4 was recomputed: ψ_0e=-(1-κ/2); s-2-e=2σ-3; r(1-rc)u^{e-2}=((e+2)/e)ru^e-(1/e)∂_r(r^2u^e); ψ_0+(e+2)/e=τ/|e|, ψ_0+(s-1)/e=-τ/|e|; the inversion r->Y/r; the exponents at 0 and ∞ (-ζ, -ζ-1/2, (s+1)/2-2, (s-4)/2); the sign of Δ. Corollary: sizes of 𝒦_κ near 0, z, ∞; the strip |Im ξ|<min(κ/2,1-κ/2) contains ±iτ exactly because 2-s<κ<3-s (and 1<s<2). Correct.

# 3. The four points named in the task

## 3.1. The distributional identity (Lemma 3.2, formula (3.4))

*The proof is correct.* S_1 is not locally integrable at b=0 if A<=κ_1, but the difference with the truncated terms is, in L^1_loc, at most Cε^{2A-κ_1}, and A>κ_1/2. No mass on the lines a=0, b=0, a=b is lost.

*A second proof of (3.4), without distributions on R^2 (mine).* Let w(ω_1,ω_2)=∬𝒮(y,z)|y∧z|^{-θ}e^{i(ω_1.y-ω_2.z)}dydz, η=ω_1-ω_2, z=y-u, v=u/|u|. For fixed u the function [K_s(y)-K_s(y-u)].v|y∧u|^{-θ} is in L^1(dy). It is the difference of a function k_u and of its translate by u, k_u(y)=|u|^{-θ}K_s(y).v|y∧v|^{-θ}; k_u is locally integrable, odd and homogeneous of degree A-d with 0<A<1.
In polar coordinates, with ∫_0^∞r^{A-1}sin(rx)dr=c_A sgn(x)|x|^{-A}, its Fourier transform is the function 2ic_A|u|^{-θ}|η|^{-A}G_0(v.η/|η|) with G_0 from 3.6. (G_0 is continuous, because the bound for g in Lemma 3.1 also holds for slightly larger exponents.) So for η != 0

    w(ω_1,ω_2) = ic_A|η|^{-A} ∫W'(|u|)|u|^{-θ}G_0(v.η/|η|)[e^{iω_2.u}-e^{iω_1.u}]du.

G_0 is odd, so only the sines count, and ∫W'(|u|)|u|^{-θ}G_0(v.e)sin(λu.e)du=∫φ(b)sin(λb)db=2s(λ). Hence for collinear frequencies

    w(λ_1e,λ_2e) = 2c_A sgn(λ_1-λ_2)|λ_1-λ_2|^{-A}[s(λ_1)-s(λ_2)].

With t(ω_1,ω_2)=w(ω_1,ω_2)+w(ω_2-ω_1,ω_2)+w(ω_2-ω_1,-ω_1) this is (3.4), term by term; and λ_2->λ_1 gives t(λe,λe)=4c_Aλ^{-A}s(λ), since s is Hölder continuous of an order larger than A.

*Numerical check in the original variables* (`code_audit_A4/check_fourier.py`; d=4, three choices of (s,κ_1,κ_2,A), λ=1/2, 1, 2): t(λe,λe), computed as a d-dimensional integral without reduction to one dimension, agrees with 4c_Aλ^{-A}s(λ) with relative errors between 1·10^{-6} and 9·10^{-6}, and x(λ,λ)x(2λ,2λ)-x(λ,2λ)^2 is clearly negative in all cases.

## 3.2. Large scales, limit along an ultrafilter (3.7)

*Correct.* The points that could fail, and why they do not:
- (3.7) needs only that the coefficients a_k(θ) increase with θ and that every term of the expansion is >=0.
- The uniform bound for x_R(ω,ω) comes from (3.8) with ω_1=ω_2; it uses x_R(-ω,-ω)=x_R(ω,ω), which is the invariance under -1.
- Mass could escape to |y|=∞ in the limit. Step 2 excludes this: ω->e_ω is equicontinuous in the seminorms for large R, because t is continuous and t(0,0)=0. Without Step 2 the conclusion of Step 4 would not follow from Step 3.
- Step 3: V_w is in 𝔙 because the two pieces have integrable Fourier transforms (order δ'-δ>0 at the origin, δ>0 at infinity). The function q(V_w,g) vanishes for real w and is analytic, so it vanishes in the strip.
- The ultrafilter is a convenience. All bounds are uniform in R, and only a separable part of 𝔙 is needed (functions f_ν with ν in L^1 and countably many e_ω); a diagonal sequence does the same.

## 3.3. The class of kernels

*Is it the class that is used in `constructor_A.md`?* Not literally, and the text should say so in the first lines: [A] uses only pure powers. The kernels with κ_1<κ_2 are the natural candidates for an extension. The class is as large as one can wish in three respects, and restricted in three.
- *Large (1).* K_W with arbitrary W' is the general rotation-equivariant vector kernel in R^d, d>=3. So all linear, translation- and rotation-equivariant choices of the second factor F in ∫R^sρ.F ρ are covered (as functions).
- *Large (2), not in the file (mine): the correction need not be isometry invariant.* Let N(x;y,z) be any correction with ∭N ρ(x)ρ(y)ρ(z)=0 for all ρ and |N(x;y,z)|<=N*(|x-y|,|x-z|,|y-z|), where N* satisfies the size condition (S). Average over rotations and over translations by |a|<=L, and take a weak-* limit in L^∞(N*dxdydz) as L->∞. The limit is an invariant null kernel with the same bound, and non-negativity for almost every x is preserved, because 𝒮 is invariant. So Theorems A4.1 and A4.2 also exclude such corrections.
- *Large (3): the class of densities.* It would be enough to have 𝒬_x(ρ)>=0 for ρ>=0 with ρ(B(y,r))<=r^s and x in supp ρ. This is not weaker than 𝒬_0(ρ)>=0 for all ρ>=0 in C_c^∞: multiply by a small constant and add a small bump at x. So Theorem A4.5 is about the right cone.
- *Restricted (1).* Corrections are functions with (S); singular ones (distributions, or kernels that are more singular than the natural size) are not covered. For Theorem A4.5 one also needs integrability at large scales.
- *Restricted (2).* Only exact non-negativity is excluded, not non-negativity up to an error that can be absorbed.
- *Restricted (3).* κ_1<κ_2. See W1.

*A direct argument for the main point (mine; no size condition, ρ>=0 only).* Let 1<s<2, κ_1<κ_c<κ_2, and let N be any correction for which ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx for ρ in C_c^∞. Then no inequality ∫𝒬_x(ρ)ρ(x)dx >= c∫∫_1^2|∫φ(|y-x|/r)ρ(y)dy|^2(dr/r)ρ(x)dx (ρ>=0) with c>0 and ∫φ(t)t dt != 0 holds.
Test with ρ(y)=χ(y'/R)h^{2-d}ψ(y''/h), y=(y',y'') in R^2×R^{d-2}, a thick 2-plane. Divide by R^2, let h->0 and then R->∞. The right side tends to a positive number. On the left the components of R^sρ and K_W*ρ normal to the plane are O(h^{2-s}) and O(h^{2-s-κ_1}), their product is O(h^{κ_c-κ_1})->0. By symmetry the tangential components see only the differences of χ(./R); they are O(R^{2-s}) and O(R^{-1}log R+R^{2-s-κ_2}), and their product is O(R^{1-s}log R+R^{κ_c-κ_2})->0.
In words: the s-Riesz transform of a 2-plane vanishes on the plane, so a form of this kind cannot see 2-planes, whatever the correction is. This is the obstruction in the sheet's paragraph "Where the method stops". New in A4.2 and A4.5 is that not even 𝒬_x>=0 is possible.

## 3.4. Is it fair to say that the proof for s<4/3 "cannot be extended" in this way?

*Yes, for exactly one way:* second kernel with exponents κ_1<κ_2 (small scales, large scales), correction of natural size, non-negativity for every single x. For 4/3<=s<2 this is the relevant case: the scheme of [A] needs κ_1<κ_c at small scales and κ_2>s at large scales, and then Theorem A4.5 applies to non-negative densities. *No,* if it is read as a statement on the identity in general; see W1 and W2. The last line of `blind_statements_A4.md` ("a certain method of proof ... cannot work") is acceptable only with this explanation.

# 4. Required changes (wording only)

**W1. "Null planes and positivity exclude each other" is not proved.** A5, 4.2 says this, `errata_A.md`, item 1, says that A4.3 is "a proof of a stronger statement" than the remark in [A, 10.4], and A4, Comment 2, says that A4.3 confirms that remark (and quotes it with M_l>0 instead of M_l>=0). The remark asks for homogeneous forms with M_l>=0 on the real line and M_l(iτ)=0 for all even l. Proposition A4.3 gives M_l(0)=0 for such forms. It does not exclude forms that vanish both at ξ=0 and at ξ=±iτ, for example multipliers of the type ξ^2(ξ^2+τ^2)·(positive function).
This is not a detail: for 4/3<=s<3/2 and a pure power κ in (s,3-s) such forms would be a natural way to continue the argument of [A] beyond κ_c (compare [A, 10.5]). Theorem A4.2 does not apply to them, because κ_1=κ_2.
*Correct wording:* "a non-negative homogeneous form has M_l(0)=0 for all even l; so forms with M_l>0 on the whole real line do not exist, with or without null planes. Whether there are forms with M_l>=0, M_l(0)=0 and M_l(iτ)=0 for all even l is open."
*What can be said (mine, sketch only).* For null parts built from Ψ(p,u)=p^{-2σ}h(u/p) with h(x)=cx^e+(finitely many powers of higher order)+(a smooth function of x^2), and τ != 0, such forms do not exist. The contribution of a power u^{-b} to M_l(ξ) is of size l^{b-d} and depends on ξ only in relative order l^{-2} (Stirling's formula; `check_large_degree.py`). So M_l(0)=0 for large even l forces the value c=ψ_0 of [A]. Then M_l(ξ)=l^{s+κ-d-3}(βξ^2+γ_l+o(1)) for bounded complex ξ, with the constant β>0 of [A]. Now M_l(0)=0 gives γ_l->0, and M_l(iτ)=0 gives γ_l->βτ^2, a contradiction. But a general three-point null part, for example E(p,q,r)=r^{e-2}(p-q)^2 made null, changes β, and this argument says nothing about it.

**W2. A4, 5.1.** The sentence "for s>=4/3+η_d, N052(a) cannot be obtained from an identity of this type whose right side is non-negative for each x separately" must be restricted to kernels with κ_1<κ_2 and corrections with (S). The next sentence ("Positivity can only come from the integration in x") should be: "Not excluded are: pure powers κ>κ_c with null planes (see Comment 2), forms that are non-negative up to an error, and positivity after integration in x."

**W3. A4, 5.1, last sentence (N047).** In [A] the maximum principle is deduced from N052(a) by compactness, not from the identity. Say: "The same remark applies to N047 as far as it is deduced from N052(a)."

**R1. Proposition A4.3.** Say that the series of integrals in the representation of 𝒬_0 converges absolutely for every ρ in C_c^∞(R^d\{0}). Then M_l>=0 follows from (P1): by the closed graph theorem ∫_{|ξ-ξ_0|<1}|M_l|dξ grows at most polynomially in ξ_0, and one can test with ρ whose Mellin transform is concentrated near ±ξ_0.

**R2. Comment 4.** (S') is needed on an open interval that contains some θ>d-2, not only for one θ (as in Theorem A4.5 itself).

**R3. Credit.** A4 has no paragraph on the literature. Add: for W'(r)=r^{-s} (κ=0) and N>=0 without a positive semidefinite part the impossibility is due to H. Farag (Publ. Mat. 43 (1999), 251–260; Pacific J. Math. 196 (2000), 317–339) for integers s>=2; for all s>1 the symmetrization changes sign (L. Prat, Int. Math. Res. Not. 2004, no. 19, 937–981, Section 4). The positive semidefinite case for κ=0 is Theorem 3(i) of `targets/riesz-forms-higher-degree`.

# 5. Numerical checks (evidence only; `code_audit_A4/`)

- `check_A5_formula.py`, part 1: I(c)=2∫_0^∞𝒦_κ(rω,ω')r dr straight from the kernel, c=-0.95,...,0.95, seven pairs (s,κ), against Δ(κ): the relative deviation is at most 10^{-9} in six cases and 1.2·10^{-6} for (1.45,1.5), where the tail r^{-0.05} is cut off. (The file A5 had 3·10^{-3}.)
- Part 2: for homogeneous kernels the identity behind A4.3 has a form that does not contain d: ∫_0^∞∫_{-1}^1𝒦(r,c)r^{σ-1}(1-c^2)^{(σ-3)/2}dcdr=0. It holds separately for 𝒮, for the null part of [A], for the additional null part of A5 and for random null parts, with an error of at most 4·10^{-9} (at most 10^{-14} in three of four cases), while the integrals of the absolute values are between 0.007 and 55.
- `check_fourier.py`: see 3.1. `check_large_degree.py`: see W1.
- Outputs are in the `.txt` files of the same names.

# 6. Novelty

Searches (22 December 2026: web, two queries; [A, Section 11]; the literature section of `targets/riesz-forms-higher-degree`): nothing equivalent. The nearest known results are Farag's (R3). The results are new as far as I can tell, but they are remarks on a method and should not be presented as progress on N052(a). The open status of N052(a) for the other s is unchanged; nothing new on 1<s<d-1 was found.

# 7. Accepted wording for the sheet N052 (one remark after "Where the method stops")

*A remark on kernels whose exponent depends on the scale.* Let $\frac43\le s<2$. One might replace $K'$ in (i) by $K_W(x)=W'(|x|)\,x/|x|$ with $|W'(r)|\le Cr^{-s-\kappa_1}$ for $r\le1$ and $|W'(r)|\le Cr^{-s-\kappa_2}$ for $r\ge1$, where $0<\kappa_1<2(2-s)$ and $s<\kappa_2\le2$, and replace the term with $w(y)-w(x)$ in $Q_x$ by another one, given by a function $N(|y-x|,|z-x|,|y-z|)$ whose integral against $\rho(x)\rho(y)\rho(z)$ vanishes for all $\rho$. This does not give non-negative forms: if $W'\ne0$, then for every $N$ of natural size there is a function $\rho\ge0$ in $C_c^\infty(\mathbb R^d)$ with $Q_x(\rho)<0$. The reason is that the power $|(y-x)\wedge(z-x)|^{-\theta}$ of the area of the triangle $x,y,z$ is positive definite in $(y,z)$ and symmetric in the three points, and that its pairing with the kernel of $Q_x$ is zero for $d-s-\frac{\kappa_2}2<\theta<d-s-\frac{\kappa_1}2$. This concerns only this way to use the identity. It says nothing about (a), and it does not exclude other functions $N$ for a pure power $\kappa>2(2-s)$, or positivity after integration in $x$.

*Notes for the recorder.*
- "Of natural size" means: the kernel of $Q_x$ times $|(y-x)\wedge(z-x)|^{-\theta}$ is integrable over $\mathbb R^d\times\mathbb R^d$ for these $\theta$. This is Theorem A4.5 (with Theorem A4.2): $\sigma_1<2$ holds because $\kappa_1<2(2-s)$, so the interval contains some $\theta>d-2$; and $\sigma_2\le s+1<3\le d$.
- If only integrability on bounded sets is assumed, $\rho$ has to be real, not $\rho\ge0$ (Theorem A4.2).
- The words "the proof cannot be extended" without the description of the kernel, or "no identity of this type", should not be used.
- Theorem A5.1 should not be on the sheet; it is an example without a consequence. No change on the sheets N047 and N055.
- My additions in Sections 3.1, 3.3 and W1 have been read by nobody else; the text above does not use them.
