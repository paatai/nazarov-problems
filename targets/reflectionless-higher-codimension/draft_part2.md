# 3. The potential, compactness and regular points (all 2<=n<=d-1)

**3.1. Notation and imported facts.** K(x)=x|x|^{-n-1}, Φ(x)=-|x|^{1-n}/(n-1), so ∇Φ=K. m=d-n. C, c>0 depend only on d,n,c_0,C_0. For μ in 𝓡=𝓡(d,n,c_0,C_0), x in Σ=supp μ and r>0 let μ_{x,r}(A)=r^{-n}μ(x+rA); this is again in 𝓡, and 0 in supp μ_{x,r}. Weak limits of μ_{x,r_j} are called *blow-ups* at x if r_j->0 and *blow-downs* if r_j->∞.
E(x,r)=inf_P(r^{-n-2}∫_{B(x,r)}dist(y,P)^2dμ(y))^{1/2}, P running through the affine n-planes. From [BR] (file `targets/constant-potential-flat/blind_reconstruction_A.md`, Sections 1 and 2; valid for all 1<=n<d) I use:

- (3.1) ∫_{B(x,r)}|x-y|^{1-n}dμ<=Cr, ∫_{|x-y|>=r}|x-y|^{-n-1}dμ<=C/r for all x in R^d.
- [BR 1.1] *Compactness*: if μ_j in 𝓡, 0 in Σ_j, a subsequence converges weakly to some μ in 𝓡 with 0 in Σ; limits of points of Σ_j lie in Σ, and every point of Σ is such a limit.
- [BR 1.2] |∫_{r<=|y-x|<R}K(x-y)dμ(y)|<=C_1 for x in Σ, 0<r<R.
- [BR 1.3] If z in Σ, |e|=1 and (y-z).e<=|y-z|^2/(2ρ_0) for all y in Σ∩B(z,ρ_0), then ∫_{B(z,ρ_0)}|(y-z).e||y-z|^{-n-1}dμ(y)<=C_2 (independent of ρ_0).
- [BR 1.6] If Σ lies in an n-plane, μ is flat.
- [BR (2.1),(2.2)] E(x,r)<=(R/r)^{(n+2)/2}E(z,R) if B(x,r) ⊂ B(z,R); and if μ_j->μ, x_j->x, r<r': limsup E_{μ_j}(x_j,r)<=(r'/r)^{(n+2)/2}E_μ(x,r'), E_μ(x,r)<=(r'/r)^{(n+2)/2}liminf E_{μ_j}(x_j,r').
- [BR, Theorem 2] There is ε>0 such that liminf_{R->∞}E(x_0,R)<ε for one x_0 in Σ implies that μ is flat. *In particular a measure with one flat blow-down is flat.*
- [CF] Codimension one: every measure in 𝓡(n+1,n,c_0,C_0) is flat (Theorem 1 of `targets/constant-potential-flat`; two proofs there).

Consequence of [CF]: *if Σ lies in an affine (n+1)-plane, then μ is flat*, because the definition of "reflectionless" involves only the restriction of K to that plane.

**3.2. The normalized potential.** Let ζ in C_c^∞([0,2)), ζ=1 on [0,1], 0<=ζ<=1, and c(y)=(1-ζ(|y|))K(-y). For Lipschitz φ with compact support and a bounded Borel set E that contains a neighbourhood of supp φ put

Λ(φ)=(1/2)∬_{E×E}K(x-y)(φ(x)-φ(y))dμ(x)dμ(y)+∫φ(x)∫_{E^c}[K(x-y)-c(y)]dμ(y)dμ(x)-∫φdμ∫_E c dμ.

This does not depend on E, and μ is reflectionless if and only if there is A in R^d with

(3.2) Λ(φ)=A∫φdμ for all such φ

(proof as in [BR 3.1]: for ∫f dμ=0 one has ⟨R(fμ),1⟩=-Λ(f)). Put U_0(x)=∫[Φ(x-y)-Φ(-y)(1-ζ(|y|))-x.c(y)]dμ(y) and

(3.3) u(x)=U_0(x)-A.x.

The integral converges absolutely and locally uniformly by (3.1), because the integrand is O(|x|^2|y|^{-n-1}) for |y|>=2|x|+2. Off Σ, ∇u(x)=∫[K(x-y)-c(y)]dμ(y)-A. We call u, and also u+const, *the potential* of μ.

**3.3. Lemma.** (a) |∇u|<=L=L(d,n,c_0,C_0) off Σ, and u is Lipschitz with constant L. (b) The potential of μ_{x,r} is z->(u(x+rz)-u(x))/r. (c) If μ=κH^n on an n-plane P, then u=bκ dist(.,P)+const, b=∫_{R^n}(1+|y|^2)^{-(n+1)/2}dy; κ, and so m=bκ, lies in a compact interval [m_1,m_2] ⊂ (0,∞) depending on d,n,c_0,C_0. (d) If μ_j->μ in 𝓡, 0 in Σ_j, and u_j(0)=0=u(0), then u_j->u locally uniformly on R^d and all derivatives of u_j converge to those of u locally uniformly off Σ.
*Proof.* (a) As in [BR 3.3]: let x not in Σ, δ=dist(x,Σ)=|x-z|, z in Σ, φ(y)=φ_0(|y-z|/δ) a standard cut-off (1 for |y-z|<=δ, 0 for |y-z|>=2δ), E=B(z,4δ), M=∫φdμ>=c_0δ^n. Subtract Λ(φ)/M=A from ∫[K(x-y)-c(y)]dμ(y):
∇u(x)=∫_E K(x-y)dμ(y)-(2M)^{-1}∬_{E×E}K(ξ-y)(φ(ξ)-φ(y))dμdμ+M^{-1}∫φ(ξ)∫_{E^c}[K(x-y)-K(ξ-y)]dμ(y)dμ(ξ).
By |x-y|>=δ on Σ and (3.1) each term is <=C. Since Σ has Lebesgue measure 0 and u is continuous with distributional gradient equal to this bounded function (|K| is locally integrable), u is Lipschitz.
(b) Both sides have the same gradient off supp μ_{x,r} up to a constant vector, and (3.2) for μ and for μ_{x,r} determines this vector (take one φ with ∫φ != 0). (c) Direct computation: ∫_PK(z-y)dy=b z_N/|z_N|, z_N the normal component; Λ(φ)=A∫φ holds with the A that belongs to this symmetric field, because K is odd. The bounds for κ follow from c_0<=κω_n<=C_0.
(d) As in [BR 1.1], Λ_j(φ)->Λ(φ) for fixed φ, so A_j->A by (3.2) (choose φ with ∫φdμ>0). The derivatives of order k>=1 of u_j converge locally uniformly off Σ, since the kernels are continuous there and the tails are uniformly small by (3.1). The u_j are equi-Lipschitz with u_j(0)=0, and |Σ|=0; so u_j->u locally uniformly. ∎

**3.4. Lemma (regular points).** There are ε_2,δ_0 in (0,1/4], depending only on d,n,c_0,C_0, such that for μ in 𝓡, x in Σ, r>0 with E(x,r)<=ε_2:
(i) Σ∩B(x,δ_0r) is the part in B(x,δ_0r) of a C^{1} graph {p+g(p)}, g from an n-plane P to P^⊥, |Dg|<=1/9, defined over a disc of radius 2δ_0r; H^n restricted to it is comparable to μ;
(ii) u=u(x) on Σ∩B(x,δ_0r);
(iii) (m_1/2)dist(X,Σ)<=u(X)-u(x)<=L dist(X,Σ) for X in B(x,δ_0r);
(iv) E(y,s)->0 as s->0, for y in Σ∩B(x,δ_0r); the blow-ups at y are the measures κH^n on the tangent plane T_y, κ possibly depending on the sequence.
*Proof.* This is [BR, Lemma 4.1, (a)–(f)] with the following changes: the hyperplane e^⊥ is replaced by an n-dimensional subspace T and |z.e| by |z_{T^⊥}|; in (a) use Lemma 3.3(c),(d) for the limits. Part (d) of that proof gives the graph (the projection of Σ to P covers the disc, and two points of Σ are never separated mainly in the direction P^⊥); part (e) (a chain of points with steps s_N and error κ(s_N)s_N, κ(s)->0) gives (ii);
part (f) gives (iii): if y is a nearest point of Σ to X and s=|X-y|, then |(X-y)_{T^⊥}|>=(1-κ)s for the plane T=T(y,s), since otherwise there would be a point of Σ nearer to X; so u(X)-u(y)>=m_1(1-κ)s-κs>=m_1s/2. The upper bound is Lemma 3.3(a). (iv) and the C^1 property follow from E(y,s)<=C(s/r)^{1/2} ([BR, Corollary 2.4 and (4.3)]) and [BR 1.5, 1.6]. ∎

**Definition.** Reg=Reg(μ) is the set of x in Σ with E(x,r)<=ε_2 for some r>0, S=S(μ)=Σ\Reg. S is closed, Reg is an n-dimensional C^1 submanifold of R^d\S, and u is locally constant on Reg. By 3.4(iv), x in S if and only if limsup_{s->0}E(x,s)>0, and then E(x,s)>ε_2 for **all** s>0.

**3.5. Lemma.** (a) If μ_j->μ in 𝓡, x_j in S(μ_j), x_j->x, then x in S(μ). (b) If μ is not flat, then 0 in S(μ_∞) for every blow-down μ_∞ of μ.
*Proof.* (a) E_{μ_j}(x_j,s)>ε_2 for all s; by (2.2) of [BR] E_μ(x,2s)>=cε_2 for all s>0, so x is not regular by 3.4(iv). (b) By [BR, Theorem 2] E(x,R)>=ε/2 for all large R; so E_{μ_∞}(0,s)>=cε for all s>0 by (2.2). ∎
