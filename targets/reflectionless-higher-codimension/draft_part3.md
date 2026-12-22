# 4. Theorem 1: the potential is (n+1)-plurisubharmonic

**4.1. Proof of Theorem 1.** DK(w)=|w|^{-n-1}(I-(n+1)w⊗w/|w|^2) for w != 0. For a linear subspace E of dimension n+1, with w_{E^⊥} the component of w orthogonal to E,

(4.1) tr_E DK(w)=|w|^{-n-1}((n+1)-(n+1)|w_E|^2/|w|^2)=(n+1)|w_{E^⊥}|^2|w|^{-n-3}>=0.

For X not in Σ we may differentiate (3.3) twice under the integral: D^2u(X)=∫DK(X-y)dμ(y), which gives formula (1.2). It vanishes if and only if y-X in E for μ-a.e. y, that is Σ ⊂ X+E. Then μ is flat by [CF].
*Restriction to a plane.* Let F=X_0+E. For y not in F the function Φ(.-y) is smooth on F with Laplacian (4.1); for y in F it is the fundamental solution of the Laplacian of F≅R^{n+1}: Δ_FΦ(.-y)=w_{n+1}δ_y, w_{n+1}=|S^n|. The function u|_F is continuous, and the truncated integrals (over |y|<N, with the affine terms) converge locally uniformly on F. So in the sense of distributions on F

(4.2) Δ_F(u|_F)=w_{n+1}μ|_F+(n+1)(∫_{R^d\F}|(X-y)_{E^⊥}|^2|X-y|^{-n-3}dμ(y))dX>=0.

In particular the right side is a locally finite measure, and u|_F is subharmonic. ∎

**4.2.** Let φ_ε(x)=ε^{-d}φ_1(x/ε) be a radial mollifier, φ_1>=0 in C_c^∞(B(0,1)), ∫φ_1=1, and u_ε=u*φ_ε. Then u_ε is smooth, |∇u_ε|<=L and tr_E D^2u_ε>=0 everywhere, for every E (averages of translates of u). Moreover:

**4.3. Lemma.** There are c_1 in (0,1/4), c_2>0, depending only on d,n,c_0,C_0,φ_1, such that for every x in Reg: (a) ∇u_ε(x)->0 as ε->0; (b) for all ε<=ε(x), all X with |X-x|<=c_1ε and all (n+1)-dimensional subspaces E: tr_E D^2u_ε(X)>=c_2/ε.
*Proof.* Let v_ε(ξ)=(u(x+εξ)-u(x))/ε. By 3.4(iv) and Lemma 3.3(c),(d), every sequence ε_j->0 has a subsequence along which v_ε->m|ξ_{T^⊥}| locally uniformly, T=T_x, m in [m_1,m_2]. We have ∇u_ε(x)=∇(v_ε*φ_1)(0)->m∇(|._{T^⊥}|*φ_1)(0)=0 by symmetry.
Next D^2u_ε(x+εξ)=ε^{-1}D^2(v_ε*φ_1)(ξ). By symmetry D^2(|._{T^⊥}|*φ_1)(0)=a·π_{T^⊥} with a=m_d^{-1}∫|ξ_{T^⊥}|Δφ_1dξ, m_d=d-n, and a>0 because Δ|ξ_{T^⊥}| is a non-zero positive distribution. Also tr_E π_{T^⊥}=(n+1)-tr(π_Eπ_T)>=1. Since D^2 and D^3 of v*φ_1 on B(0,1) are controlled by the oscillation of v on B(0,2), (b) follows with c_2=m_1a/2 and c_1 small. ∎

# 5. Theorem 2: quasi-minimality modulo 2

**5.1. Chains.** I use rectifiable chains modulo 2 (Fleming; Federer 4.2.26): a rectifiable k-chain is a countably k-rectifiable Borel set of finite H^k measure, up to null sets; sum = symmetric difference; mass M(.)=H^k; ∂ is defined in the space of flat chains. A bounded Borel set A ⊂ Reg defines the n-chain [A]. Facts:
(F1) every rectifiable n-cycle Z with compact support is the boundary of a rectifiable (n+1)-chain M of least mass, with compact support.
(F2) *First variation.* If M is mass minimizing with ∂M=Z, then |∫div_{T_yM}X(y)d||M||(y)|<=∫|X|d||Z|| for every C^1 vector field X with compact support. [Let φ_t be the flow of X. (φ_t)_#M differs from a competitor for the boundary Z only by the trace of Z under the flow, which has mass <=|t|∫|X|d||Z||+o(t). So M(M)<=M((φ_t)_#M)+|t|∫|X|d||Z||+o(t) for t of both signs.]
(F3) *Slices.* For a rectifiable chain M with ∂M=Z rectifiable and x in R^d, for a.e. s>0: ∂(M⌞B(x,s))=Z⌞B(x,s)+⟨M,s⟩ with a rectifiable slice ⟨M,s⟩ carried by ∂B(x,s), and ∫_0^r M(⟨M,s⟩)ds<=||M||(B(x,r)).
(F4) *Isoperimetric inequality.* A rectifiable (n-1)-cycle T with compact support bounds a rectifiable n-chain Y with M(Y)<=C(n,d)M(T)^{n/(n-1)} (n>=2).
(F5) *Constancy.* Two rectifiable n-chains with compact support in an n-plane and with the same boundary coincide.

**5.2. Proof of Theorem 2.** Let A ⊂ Reg be a bounded Borel set, Y a rectifiable n-chain with compact support, ∂Y=∂[A]. Let Y* be a Borel set that carries Y, and Z=[A]+Y, a cycle, ||Z||<=H^n⌞A+||Y||. Let M be as in (F1).

*Step 1.* Take X=χ∇u_ε in (F2), χ a cut-off that is 1 near supp M: ∫tr_{T_yM}D^2u_ε(y)d||M||(y)<=∫_A|∇u_ε|dH^n+L·M(Y). By 4.3(a) and dominated convergence the first term on the right tends to 0 as ε->0.

*Step 2. For H^n-a.e. x in A\Y*: liminf_{ρ->0}ρ^{-n-1}||M||(B(x,ρ))>=c_3(n)>0.* Let P be the sheet of Reg near x, a C^1 manifold. For H^n-a.e. x in A\Y* the n-density at x of Y* and of P\A is 0. For a.e. small s let W_s=⟨M,s⟩+Y⌞B(x,s)+[(P\A)∩B(x,s)]. By (F3) and Z⌞B(x,s)=[A∩B(x,s)]+Y⌞B(x,s) we get ∂W_s=∂[P∩B(x,s)].
Let π be the orthogonal projection to T_xP. By (F5) π_#W_s=π_#[P∩B(x,s)], whose mass is >=(1/2)ω_ns^n for small s. So M(⟨M,s⟩)>=(1/2)ω_ns^n-o(s^n). Integrate over s in (0,ρ) and use (F3).

*Step 3.* Let η>0. By Egorov's theorem there are ρ_0>0 and a compact set A' ⊂ A\Y* with H^n(A')>=H^n(A\Y*)-η such that for x in A' and ρ<=ρ_0: ||M||(B(x,ρ))>=(c_3/2)ρ^{n+1}, and 4.3(b) holds for ε<=ρ_0. For ε<=ρ_0 take a maximal 2c_1ε-separated subset {x_i} of A'. As H^n(A'∩B(x_i,2c_1ε))<=Cμ(B(x_i,2c_1ε))<=Cε^n, it has at least cε^{-n}H^n(A') points. The balls B(x_i,c_1ε) are disjoint and tr D^2u_ε>=0 everywhere. So
∫tr_{T_yM}D^2u_εd||M||>=Σ_i(c_2/ε)(c_3/2)(c_1ε)^{n+1}>=cH^n(A').
With Step 1, ε->0 and then η->0: H^n(A\Y*)<=C M(Y). Since H^n(A∩Y*)<=M(Y), the proof is complete. ∎

**5.3. Corollary.** (a) Σ has no non-empty compact subset A ⊂ Reg that is relatively open in Σ. (b) Let G ⊂ R^d be open and let A ⊂ Reg∩G be relatively open in Σ and relatively closed in G. If y in A and B(y,r) ⊂ G, then H^n(A∩B(y,r))>=cr^n.
*Proof.* (a) A is a compact C^1 manifold without boundary, so ∂[A]=0; take Y=0: H^n(A)=0, a contradiction. (b) Let a(s)=H^n(A∩B(y,s))>0 for 0<s<r. For a.e. s, ∂[A∩B(y,s)] is the slice of [A] by ∂B(y,s), of mass <=a'(s). By (F4) and Theorem 2, a(s)<=C a'(s)^{n/(n-1)}, so (a^{1/n})'>=c a.e.; a is non-decreasing, so a(r)>=cr^n. ∎
