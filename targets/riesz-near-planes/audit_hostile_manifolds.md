Curated by Paata Ivanisvili

# Hostile audit of n045_P2_audit_version/constructor_P1_manifolds.md (N045, N050: Theorem 1, Corollary 2, Theorem 3)

**Verdict. Theorem 1: VALID. Theorem 3: VALID WITH FIXES (one quotation). Corollary 2: VALID WITH FIXES, and the main fix is essential:** its proof contains a false step; with a smaller number ε_1(s,m,d) in place of ε/2 the statement is true, and a complete new proof is given (F1). After F1 and F2 all claims stand.

Text read: md5 f99c95bb06ccc847d198442d82db072d. Started 30 December 2026, 20:11 PT, finished 30 December 2026, 20:25 PT. No blind report was opened.

| Statement | Verdict |
|---|---|
| (2.1), (2.2), (2.3), Lemma 4 | **VALID** |
| **Theorem 1** (s ∉ ℤ, (s,m) positive, every d ≥ m) | **VALID**; three cosmetic fixes (F3–F5) |
| **Corollary 2, first statement** (almost every x) | **VALID WITH FIXES.** The proof in the text is INVALID at one step (a false claim on densities). With a smaller number ε_1(s,m,d) in place of ε/2 the statement is true; complete new proof in F1 |
| **Corollary 2, "in particular"** (submanifolds, Lipschitz graphs) | **VALID WITH FIXES**: it needs a direct proof, which is short and gives ε in place of ε/2 (F1) |
| Lemma 5, Lemma 6, estimate on K (second part of Theorem 3) | **VALID** |
| **Theorem 3** (n-rectifiability) | **VALID WITH FIXES** (quotation of the last step, F2) |

Black boxes: [P], Theorem 1 (order 15, audited by me on 30 December); for "m ≤ 62" and "m ≤ 64" also `constructor_P1_fixed_d.md`, Theorem 2, which has its own audit. Everything with dimension ≤ s+15 or ≤ n+15 does not depend on the second file.

## 1. The attacks asked for

| Step | What I checked | Result |
|---|---|---|
| (2.2), ψ_j independent of m and T | [I], 6.1–6.4 read again: the sequence ψ_j is fixed by s and d; N comes from the compactness lemma with A = A_0(s,d); the pair (s,d) need not be positive before the last line. "Admissible" without the exceptional case: the rigidity lemma does not change | true |
| (2.3), uniform in T | Y restricted to the sphere of T has degrees l, l−2, …; for l ≠ 1 all components have ∫φt^{s−1}dt = 0, so it does not matter whether degree 1 occurs; for l = 1 only degree 1 occurs. The inequality is an upper bound for square functions, so missing components do no harm. B_0 is rotation invariant | true |
| Projection, fat pairs | sides ≥ 2^{−A}M change by ≤ 4·2^{−A'}M; uniform continuity on a compact set of triples (degenerate ones included) | right |
| Projection, close pairs | r ≤ \|P_T(y−z)\|+2ερ' ≤ \|P_T(y−z)\|+h because 2e³ερ ≤ h. The average over v−w at scale h gives ≤ C max(\|P_T(y−z)\|,h)^{1−s} ≤ C r^{1−s}, since s−1 < m. So \|B^h\| ≤ Ck also for r ≪ h; these pairs are controlled by n_u, integrated over u and x | right (A' ≥ 2 needed) |
| Order of the constants | c_0, C_1 depend on s, m, d; then L, A (C_L), A' (η(A,A'), C_L), ε (C_{A,L}, (3.2)); W_δ < ∞ is absorbed | right |
| Corollary 2, passage to a subset | uniform density of F' in itself | **false**, F1 |
| Corollary 2, measurability | N_ε is even a Borel set | F3 |
| Theorem 3, errors for C^{1,α} | ∭_{p,q<ρ}t^{2α}k dμ³ ≤ CΛ²Σ_{2^k≤2ρ}2^{2αk}μ(K); square functions: ∫ω(2br)²dr/r < ∞ | right |
| Theorem 3, from K to E | R^n is bounded on L²(H^n\|_{E∩K}) with the same norm (restriction); growth with Λ = 2^n‖R^n‖ < ∞ by [I], 6.5 (no atoms); submanifolds are σ-compact; pieces with m_1 ≤ n are trivial | right |
| Theorem 3, last step | [JNT18, Theorem 3.2]: only sup D_μ(Q) < ∞ is assumed, any codimension. [AT15, Theorem 7.1] has only a sketch of proof in the source; erratum 3 of [I] replaces it | F2 |


## 2. The points that decide the validity, own derivation

**(a) Why the density step in Section 4 is false.** The text needs one compact set F' with three properties at once: the energy of the non-planar scales is bounded on F'; F' ⊂ F_0; and at every x ∈ F' at least the part 1−ε/4 of μ(B(x,r)) lies in F' for all r < r_0. Lebesgue's theorem with Egorov gives F' ⊂ F_1 such that F_1 has uniform density at the points of F'. It does not give this for F' in itself. *Counterexample:* μ = Lebesgue measure on a line, F_0 compact, nowhere dense, |F_0| > 0. Let F' ⊂ F_0 be compact, |F'| > 0. F' has a complementary interval (a,b) with a ∈ F', b−a < r_0 (otherwise F' would contain an interval). For r = b−a the ball B(a,r) loses (a,b), at least half of its mass. Taking μ' = μ|_{F_1} does not help either: then for x ∈ F_1∖F' one has only ∫1_{N_ε(μ')}θ²dr/r ≤ k_0+CΛ²log(1/r_0(x)), and log(1/r_0(x)) need not be integrable. So Theorem 1, which needs an integral over x, cannot be applied.

**(b) The repair.** Do not cut μ off outside F, smear it: replace the mass at x by a uniform distribution on B(x,ℓ(x)), ℓ(x) = λ(δ+dist(x,F)). Then (1) small scales r < ℓ cost only O(1), because the smeared measure has dimension d > s there; (2) at scales r ≫ ℓ(x) the point x is, compared with r, close to a point y ∈ F, and planarity for μ at (y,r_+) passes to the smeared measure at (w,r), unless B(w,r) is light compared with B(w,6r); the light pairs cost C(ε_1/ε)²W and are absorbed; (3) the Riesz transform of the smeared measure is bounded in L² by the maximal operator R_*μ and a term S with ‖S‖_{L²(μ)}² ≤ C‖μ‖ (duality with the centred maximal function). No density of F is used, and Theorem 1 is applied as it stands. The factor ε_1/ε must be small; this is why ε/2 is replaced by ε_1. Full text: F1. The inclusions used there were also tested at random (46,000 configurations, d = 3, 4, 5; no violation).

**(c) The projection step.** Let r = |y−z|, y, z ∈ G. Fat pairs: r > 2^{−A}M, the perturbation 4h ≤ 4·2^{−A'}M is small compared with all sides when A' ≫ A. Other pairs: B^h(y,z) is an average of B_0 over v, w; by (A2) it is ≤ CM^{−s−1}(p̃^{1−s}+q̃^{1−s}+average of |P_T(y−z)+v−w|^{1−s}), and the average is finite and ≤ C h^{1−s} for |P_T(y−z)| ≤ 4h because s−1 < m. As r ≤ |P_T(y−z)|+h, one has max(|P_T(y−z)|,h) ≥ r/2, hence ≤ C r^{1−s}. So B and B^h have the same majorant Ck, and its integral over the pairs that are not fat is the quantity of Lemma 4, C(1+A)²2^{−A}(W_δ+‖μ‖). The distances are never compared pointwise with εr; this is correct.

**(d) Lemma 6.** For n_y = N_T(y−x), n_z = N_T(z−x): the changes of P, Q, R are |n_y|², |n_z|², |n_y−n_z|², and the differences of two of them have a factor that is the change in the direction of the third side: ||n_y|²−|n_z|²| ≤ 2ω²rM, ||n_y|²−|n_y−n_z|²| ≤ 3ω²qM, ||n_z|²−|n_y−n_z|²| ≤ 3ω²pM. In B near R = 0 the terms are (P−Q)^jR^bg with b+j/2 ≥ 1−H and |P−Q| ≤ 2R^{1/2}M, so a change of P−Q by κMR^{1/2} costs only the factor κ. *Test* (own program, kernel of order 15 and □B, 160 triples for each thickness, smallest/largest side from 1 to 10⁻⁶, ω = .1 and .001): |B_x−B_x^T|/(ω²k) is bounded, about 15 times sup|B|/k.

## 3. The fixes, complete texts

**F1** (essential). Corollary 2, lines 16–18 (from "> **Corollary 2 (N045, every d).**" to "with constant <eps/2."), and Section 4, lines 62–63 (the whole proof). Replace the statement and the proof by the following text. ([NTV98]: see F2b.)

> **Corollary 2 (N045, every d).** Let s>1 be not an integer, (s,m) a positive pair, d>=m, eps as in Theorem 1. There is eps_1 in (0,eps/2), depending only on s, m, d, such that for every finite measure mu on R^d with growth, R^s_mu bounded on L^2(mu) and H^s(supp mu)<oo:
> (a) for mu-almost every x: int_0^1 1{(x,r) in N_{eps_1}}theta(x,r)^2dr/r=oo;
> (b) mu(F)=0 for every Borel set F such that every x in F has an m-plane T_x through x with limsup_{y->x, y in F}dist(y,T_x)/|y-x|<eps; for example for every C^1 submanifold F of dimension <=s+15 and for every m-dimensional Lipschitz graph F with constant <eps.

*Proof of (b).* We may assume F in supp mu. For k=1,2,... let F_k be the set of x in F for which there is an m-dimensional linear T with dist(y,x+T)<=eps|y-x| for all y in F with |y-x|<1/k. F_k is closed in F (the Grassmannian is compact), and F is the union of the F_k. Let mu'=mu|_{F_k}. If x in F_k and r<1/k, then mu'({y in B(x,r): dist(y,x+T)>eps r})=0, so (x,r) is eps-planar for mu'. By Theorem 1 W(mu')<=C(||R^s_mu||^2+Lambda^2)mu'(R^d)+C int int_{1/k}^oo theta_{mu'}(x,r)^2(dr/r)dmu'(x)<oo. So mu'=0 ([I], 6.7), and mu(F)=0. For a C^1 submanifold of dimension m_1 with s<m_1<=s+15 use the pair (s,m_1); if m_1<s, then H^s(F)=0 and mu(F)=0 by growth. []

*Proof of (a).* Let Lambda=1. C depends only on s, m, d; C_eps also on eps; K is any finite number that does not depend on delta. If d=m, all pairs are planar and (b) applies; let d>m. Suppose (a) is false for the number eps_1 chosen below. The integral in (a) is a Borel function of x; so there are a compact F in supp mu, mu(F)>0, and k_0 with int_0^1 1_{N_{eps_1}}(x,r)theta(x,r)^2dr/r<=k_0 for all x in F. Put lambda=eps/100, 0<delta<1, l(x)=lambda(delta+dist(x,F)) (a lambda-Lipschitz function), eta_x=normalized Lebesgue measure on B(x,l(x)), and mu~=int eta_x dmu(x). So mu~ has a bounded density and the mass ||mu||. Always x, z in supp mu and |w-x|<l(x).
*1. Growth.* mu~(B(w,r))<=C min(1,(r/l(w))^{d-s})r^s. If r>=l(w), only points z with |z-w|<=3r contribute. If r<l(w), only points z with |z-w|<=3l(w), and there l(z)>=l(w)/2, eta_z(B(w,r))<=C(r/l(w))^d. Hence mu~ has growth C, W(mu~)<oo (l>=lambda delta), and int_0^{l(w)}theta_{mu~}(w,r)^2dr/r<=C.
*2. Riesz transform:* int|R^s mu~|^2dmu~<=K, where R^s mu~(w)=int K(w-w')dmu~(w'); by 1 this converges absolutely, and R^s_kappa mu~ tends to it uniformly as kappa->0, so this integral is the lower limit in Theorem 1. If |x-z|>8l(x), then l(z)<=l(x)+lambda|x-z|, so for w' in B(z,l(z)) we have |(w-w')-(x-z)|<=|x-z|/2 and |K(w-w')-K(x-z)|<=C(l(x)+l(z))|x-z|^{-s-1}. The z with |x-z|<=8l(x) contribute at most int_{|w-w'|<=11l(x)}|w-w'|^{-s}dmu~(w')<=C by 1. So |R^s mu~(w)|<=R_*mu(x)+C(1+S(x)), R_*mu(x)=sup_{kappa>0}|R^s_kappa mu(x)|, S(x)=int l(z)(|x-z|+l(z))^{-s-1}dmu(z). R_* is bounded on L^2(mu) ([NTV98, Theorem 1.1(3)]), so int(R_*mu)^2dmu<=K. For g>=0, int Sg dmu=int l(z)int g(x)(|x-z|+l(z))^{-s-1}dmu(x)dmu(z)<=C int M_mu g dmu<=C||g||_2||mu||^{1/2}, M_mu the centred maximal operator (dyadic annuli and growth; Besicovitch's theorem). So int S^2dmu<=C||mu||.
*3. Scales that are not planar for mu~.* Let y in F, |x-y|=dist(x,F). The scales r<l(x)/lambda^2 contribute at most C_eps to int 1_{N_eps(mu~)}(w,r)theta_{mu~}(w,r)^2dr/r, the scales r>1/4 at most K. Let l(x)/lambda^2<=r<=1/4. Then delta, |x-y|<=lambda r and |w-y|<=2lambda r. If w' in B(w,r) and w' in B(z,l(z)), then |z-y|<=1.05r and l(z)<=2lambda r. Let r_+ in [2r,4r].
 - Suppose (y,r_+) is eps_1-planar for mu for some such r_+, with T. If dist(z,y+T)<=eps_1r_+, then dist(w',w+T)<=l(z)+4eps_1r+|w-y|<=(4lambda+4eps_1)r<=eps r, if eps_1<=eps/8. So mu~({w' in B(w,r): dist(w',w+T)>eps r})<=eps_1mu(B(y,4r))<=eps_1mu~(B(w,6r)). If (w,r) in N_eps(mu~), then theta_{mu~}(w,r)<=6^s(eps_1/eps)theta_{mu~}(w,6r).
 - If (y,r_+) in N_{eps_1}(mu) for all r_+ in [2r,4r], then theta_{mu~}(w,r)<=4^s theta_mu(y,r_+) for these r_+, so theta_{mu~}(w,r)^2<=C int_{2r}^{4r}1_{N_{eps_1}}(y,t)theta_mu(y,t)^2dt/t; the integral of this over r<=1/4 with respect to dr/r is at most Ck_0.
Hence int int_{N_eps(mu~)}theta_{mu~}^2(dr/r)dmu~<=K+C(eps_1/eps)^2W(mu~).
*4. Conclusion.* Theorem 1 for mu~ gives W(mu~)<=K+C_3(eps_1/eps)^2W(mu~), C_3=C_3(s,m,d). Let eps_1=eps min(1/8,(2C_3)^{-1/2}). As W(mu~)<oo, W(mu~)<=K. For x in F, r>=delta we have l(x)=lambda delta<=r/2 and l(z)<=r/2 for z in B(x,r); so B(x,r) is moved into B(w,2r), theta_mu(x,r)<=2^s theta_{mu~}(w,2r), and int_F int_delta^oo theta_mu^2(dr/r)dmu<=4^sW(mu~)<=K. Let delta->0: int_0^oo theta_mu(x,r)^2dr/r<oo for almost every x in F, so mu(F)=0 by [I], 6.7. Contradiction. []

**F2a** (to be fixed). Section 5, last step, line 82. [AT15, Theorem 7.1] is given there only with a sketch of proof; erratum 3 of [I] replaces it.

Old: `and by [AT15, Theorem 7.1] E cap K is n-rectifiable, as in [I], 8.3.`

New: `and 0<limsup_{r->0}mu(B(x,r))r^{-n}<oo mu-almost everywhere. By Lemma A.4 (p=1) of constructor_A2.md in targets/riesz-square-function (it uses [ENV25, Theorem 2.11]) the lower density of mu is positive mu-almost everywhere, so int_0^1beta_{mu,2}(x,r)^2dr/r<oo, and E cap K is n-rectifiable by [AT15, Theorem 1.1] ([I], erratum 3).`

**F2b** (to be fixed). head, line 5. List of the theorems used after F1 and F2a.

Old: `Published theorems used (only for integers): [JNT18, Theorem 3.2], [AT15, Theorem 7.1], in the form quoted in [I], 8.2, 8.3.`

New: `Published theorems used: for Corollary 2(a) [NTV98, Theorem 1.1(3)] (F. Nazarov, S. Treil, A. Volberg, Weak type estimates and Cotlar inequalities for Calderon-Zygmund operators on nonhomogeneous spaces, Int. Math. Res. Not. 1998, no. 9, 463-487); for integers [JNT18, Theorem 3.2], [ENV25, Theorem 2.11], [AT15, Theorem 1.1], in the form quoted in [I], 8.2, erratum 3, and constructor_A2.md, Lemma A.4.`

**F3** (cosmetic). Definition, line 11. Simpler and stronger.

Old: `(It is universally measurable, being the complement of an analytic set.)`

New: `(It is a Borel set: mu({y in B(x,r): dist(y,x+T)>eps r}) is a lower semicontinuous function of (x,r,T) by Fatou's lemma, so its minimum over the compact Grassmannian is lower semicontinuous in (x,r).)`

**F4** (cosmetic). Section 3, Step 1, line 43. Then the set of bad (x,u) is a Borel set; nothing else changes.

Old: `Call u *bad* (for x) if (x,r') is in N_eps for all r' in [e^2rho,e^3rho], and *good* otherwise.`

New: `Call u *bad* (for x) if (x,r') is in N_eps for almost all r' in [e^2rho,e^3rho], and *good* otherwise.`

**F5a** (cosmetic). Section 3, line 40. Step 3(c) uses |P_T(y-x)+v|>=p/2, that is 2h<=p/2.

Old: `Constants C do not depend on the parameters L>=1, A>=1, A'>=1, eps,`

New: `Constants C do not depend on the parameters L>=1, A>=1, A'>=2, eps,`

**F5b** (cosmetic). Section 3, Step 4, line 55. rho' and T, hence V^j_r, need not depend measurably on (x,u).

Old: `Use |a|^2>=|b|^2/2-|a-b|^2, and integrate over r>=C'delta and over the good u.`

New: `Use |a|^2>=|b|^2/2-|a-b|^2 and integrate over r>=C'delta, for each good u. This gives a lower bound for the first term in (3.3) that is measurable in (x,u); insert it in (3.3), and then integrate over the good u.`

*Remark on the use of F1.* If the text says only "there is ε", nothing changes for the reader: ε_1 depends only on s, m, d. In all texts for the sheets the number in the statement on almost every x has to be ε_1 and not ε/2.

## 4. Closing remarks

**(1) Do the theorems answer the questions of the sheets?** No, and the text does not claim it. N045: open remain the pairs with d−s > 15 and s > 15 that are not settled otherwise. New is a restriction: if μ ≠ 0 is a counterexample, then for m ≤ s+15 at almost every point the scales at which μ is not ε_1-close to an m-plane carry infinite energy ∫θ²dr/r; and no counterexample gives positive mass to a C¹ submanifold of dimension ≤ s+15 or to an m-dimensional Lipschitz graph with constant < ε. N050: the answer is yes for sets that are covered, up to measure zero, by countably many C^{1,α} submanifolds of dimension ≤ n+15, in every ambient dimension; for general sets nothing new. C¹ without a Dini condition stays open for integers.

**(2) Novelty and credit.** In a short search I found neither statement. Known: codimension one (Nazarov, Tolsa, Volberg; Jaye, Nazarov, Reguera, Tolsa for d−1 < s < d; the full characterization in codimension one, arXiv:2402.08615); all codimensions if a whole class of kernels is bounded (Jaye, Nazarov, Tolsa); AD-regular measures (preprint quoted on N046). The proof that a form for one m-plane is stable under small deviations is new as far as I can tell. The device in F1 (smearing at the scale of the distance to a good set) is standard in the theory of nonhomogeneous spaces (suppressed kernels of Nazarov, Treil and Volberg).

**Not checked:** `constructor_P1_fixed_d.md` (only the statement of its Theorem 2 was read); [A], Section 7, and [I], Sections 4, 5 and 6.1–6.7, were read as sources but not audited again; the test program of the constructor was not opened. My two test programs were run in a temporary folder and are not stored. The new proof in F1 is mine and has not been read by a second person.

DONE
