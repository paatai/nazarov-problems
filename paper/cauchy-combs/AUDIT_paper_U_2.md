Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Paper: `EX/merge/cauchy-combs-1.2/paper/cauchy-combs`, version 1.2 (draft); main.tex md5 46efba0d90af7c0c3aa62494b6073145, main.pdf md5 27df9b57afb99d306ab1ee144dd2eaf5. Scope: Section 13 (pages 39 to 46) and changes 1 to 5 of CHANGES.md. Auditor 2; the report of the other auditor was not read. Started 30 December 2026, 07:43 (Pacific time); finished 08:13.

# Audit of Section 13 (canonical embeddings) and of the changes 1 to 5 in version 1.2 of "cauchy-combs"

## 0. Summary
All statements of Section 13 (Theorem 13.2, Corollary 13.3, Lemmas 13.4 and 13.5, Propositions 13.6 and 13.7, the bound in 13.8) are correct, and so are their proofs. I derived every step again and read the section a second time. The results of version 1.1 are used correctly: the existence of an embedding (Section 8; it needs only (T0), as Theorem 13.2 does; used in Step 2 of 13.3, and avoidable by 13.6), Theorem 1.4(b), Theorem 1.6(a) and (b), Proposition 1.8(a), Propositions 3.5 to 3.8 and 12.1, Lemmas 3.1 to 3.4, 4.1 and 4.2(a), Section 10.3, Step 4. No circle: none of them uses Section 13. The nine "Points to attack" of CHANGES.md are answered in Section 4 of this report.

**Fatal: 0. Major: 0. Minor: 3** (issue 1: a false sentence in 13.5, "there is no level with only one class"; issue 2: 1.8 says "only a sufficient condition", but the same paragraph has two; issue 3: (T0) is missing in the first paragraph of Section 13). **Cosmetic: 2.** All five are corrections of one sentence each.

**Two additions, both mine and both unread by others.** They concern the list in 13.7 and the bound in 13.8, not the proofs of the paper:
- 3.3: S+λT with S=½(P+Q), T=½(P−Q), |λ|≤1, is an embedding for every such comb, and it omits the area ½πs(1−|λ|²). So the bound πs/2 is attained, and s=0 if and only if no embedding omits a set of positive area.
- 3.4: there is a closed set K of length 0 and capacity 0 with s>0. This answers the last sentence of 13.7(1).

The paper is complete without them.

## 1. Verdict per statement
| statement | verdict | remark |
|---|---|---|
| Definition 13.1 | consistent | limits in (W4) exist; every embedding is a holomorphic function on the comb |
| Theorem 13.2(a) | VALID | Steps 1 to 6 derived again; λ = area holds everywhere |
| Theorem 13.2(b) | VALID | signs and the factor 2π recomputed; test with the outside of a disc |
| Theorem 13.2(c) | VALID | (i)⇔(ii)⇒(v)⇒(iii)⇒(iv)⇒(ii) complete |
| Theorem 13.2(d) | VALID | also with symmetric combs and with atoms |
| Corollary 13.3 | VALID | |
| Lemma 13.4 | VALID | |
| Lemma 13.5 | VALID | |
| 13.5, first sentence | FALSE as written | issue 1; nothing depends on it |
| Proposition 13.6 | VALID | wording of Step 2: 3.1 |
| Proposition 13.7, and the second proof of Theorem 1.5(a) for J≤B | VALID | no embedding is used |
| 13.7, what is not known | correct | (1) and (2) can be improved: 3.2 to 3.4 |
| 13.8, bound πs/2 | VALID | attained for every comb: 3.3 |
| 13.8, credits | correct | checked with [AB]; [Sch], [VG], [ILRS] not read |
| Changes 1, 2, 4, 5 | VALID | |
| Change 3 (Section 1.8) | VALID WITH FIX | issues 2 and 4 |
| First paragraph of Section 13 | VALID WITH FIX | issue 3 |

**Counterexamples that I tried.**
- *One atom, no teeth:* only Z=1/q, s=0. *Several atoms, finite combs:* P=Q by Proposition 12.1, no conflict with (d).
- *Outside of a disc* (plane domain, no folds): P=z+1/z, Q=z−1/z, s=2; (13.2), (13.7) and the bound πs/2 hold with the right constants.
- *Symmetric combs with s>0:* if the comb is invariant under the rotation by r, then P^t and P^{t'} with t'−t=r/m mod π give similar measures. So "no two" in (d) is true only for a suitable uncountable set of solutions, and this is what the theorem says and proves.
- *Teeth that accumulate, s=0:* Example (7) with K={0}∪{2^{−n}}. In the half plane the set {dist(·,K)=ρ} has length ≤Cρ(N(ρ)+1), where N(ρ)≤C+log_2(1/ρ) is the number of the intervals longer than 2ρ, and ∫dρ/(ρ N(ρ))=∞; so the surface is parabolic. P=Q, in agreement with (c).
- *Teeth that accumulate, s>0:* K of positive capacity (Example (8)), and even K of capacity 0 (3.4). No conflict with (a) to (d).
- *Atoms together with s>0:* (E4) at an atom needs the levels u_n→−∞ with L(u_n)→0; Step 5 gives them for every atom, also if atoms accumulate, since only the class of one atom is used.
- *J not bounded:* the Cauchy distribution refutes the sentence in issue 1; it does not touch Proposition 13.6.

## 2. Issues, with old and new text
No fatal and no major issue. Every old text below occurs exactly once in main.tex (checked by a script).

**Issue 1 (minor; a false sentence without consequences).** Section 13.5, first sentence. "There is no level with only one class" is false. Counterexample: the comb of ν=dx/(π(1+x²)) on the real line, H(v)=−log|sin v|, τ(v)=−v, J(v,w)=max(H(v),H(w)), m=1. It is a folded comb with (T0), J is not bounded, and {H<u} is the only class of every level u>0. What is meant is that 𝕊 is not a class. Moreover Step 4 of 10.3 is a second sufficient condition, as 13.7(3) says.
- Old: `If $J$ is not bounded, there is no level with only one class, and we have only a sufficient condition for uniqueness.`
- New: `If $J$ is not bounded, $\Sm$ is not a class of any level, and we have only sufficient conditions for uniqueness: Step~4 in Section~\ref{ss:gamma}, and Proposition~\ref{prop:Ue} below.`

**Issue 2 (minor; the paragraph contradicts itself).** Section 1.8, new paragraph (change 3). Its first sentence is a condition that also holds for supports that are not compact.
- Old: `If the support is not compact, we have only a sufficient condition (Proposition~\ref{prop:Ue}).`
- New: `If the support is not compact, we have only sufficient conditions, the one at the beginning of this paragraph and Proposition~\ref{prop:Ue}.`

**Issue 3 (minor; hypothesis missing).** Section 13, first paragraph. Existence is proved with (T0) only; and "other embeddings" always exist (aP+b).
- Old: `we show that every folded comb whose function $J$ is bounded from above has embeddings that are given by linear minimum problems on the comb, and that these problems decide whether the comb has other embeddings.`
- New: `we show that every folded comb with (T0) whose function $J$ is bounded from above has embeddings that are given by linear minimum problems on the comb, and that these problems decide whether there is only one embedding up to maps $z\mapsto az+b$.`

**Issue 4 (cosmetic).** Section 1.8, new paragraph: "unique" without "up to maps".
- Old: `The embedding is unique if and only if $P=Q$, and if $P\ne Q$,`
- New: `The embedding is unique up to maps $z\mapsto az+b$ if and only if $P=Q$, and if $P\ne Q$,`

**Issue 5 (cosmetic).** Theorem 13.2 uses P^t(Ω) and Z(Ω), which are defined only at the beginning of 13.2.
- Old: `For every embedding $Z$ exactly one of the maps $aZ+b$ is normalized.`
- New: `For every embedding $Z$ exactly one of the maps $aZ+b$ is normalized. The set $Z(\Omega)$ is defined up to a null set, see the beginning of Section~\ref{ss:Uprep}.`

## 3. Optional improvements
**3.1. Proposition 13.6, Step 2.** The proof of Lemma 13.4(a) begins with "Z is bounded on {u<c}", which is false for unbounded J. Old: `The proof of Lemma~\ref{lem:compose}(a) shows that $\varphi(Z)\in\mathcal W$.` New: `The proof of Lemma~\ref{lem:compose}(a) shows that $\varphi(Z)\in\mathcal W$; (W3) follows from (E3), because $\varphi$ has compact support.`

**3.2. 13.7(2), sharper and without new work.** Let c_0=½(a_1(P)+a_1(Q)), δ=a_1(P)−a_1(Q). (13.2) with Z=P^{t'} gives Re((1−e^{iψ})δ)≥0 for all ψ, so δ=s is real; then (13.2) for all t is |a_1(Z)−c_0|≤s/2. Old: `By \eqref{eq:extremal} every normalized embedding $Z$ satisfies $\Re a_1(Q)\le\Re a_1(Z)\le\Re a_1(P)$.` New: `By \eqref{eq:extremal} $a_1(P)-a_1(Q)=s$, and every normalized embedding $Z$ satisfies $|a_1(Z)-\frac12(a_1(P)+a_1(Q))|\le\frac s2$, with equality only for the embeddings $P^t$.`

**3.3. A disc of embeddings (my own addition; it needs a second reader).** Let S=½(P+Q), T=½(P−Q). *Proposition. For |λ|≤1 the function Z_λ=S+λT is a normalized embedding, and |ℂ∖Z_λ(Ω)|=½πs(1−|λ|²).* For |λ|=1 these are the P^t, λ=e^{2it}. So the bound of 13.8 is attained by ½(P+Q) for every comb; s=0 if and only if every embedding omits only a set of area 0; and by 3.2 the numbers a_1(Z) fill the closed disc. For plane domains this is classical (p+q is univalent, [AB, Section 3]).

*Step 1.* For c∈ℝ let ∫k dν_c=(1/2πm)∫_𝕊k(max(c,H(v)),v)dv, a probability measure. *Let Z be a normalized embedding and g a holomorphic function on the comb with qg→1 as q→0. For almost every ζ'=(u',v')∈Ω*

∫(g−g(ζ'))/(Z−Z(ζ'))dν_c=1, with absolute convergence. (∗)

Let φ∈C_c^∞(ℂ), Φ(z)=∫φ(w)dA(w)/(z−w), so ∂Φ/∂z̄=πφ, and k=gΦ(Z). Then k_u=−ik_v+2πgφ(Z)·conj(Z_u), and ∫_{H<u}k_v dv=0 for almost every u by (W2). So ∫k dν_u has the derivative (1/m)∫_{H<u}gφ(Z)conj(Z_u)dv, and it tends to ∫φdA as u→∞. By (13.3) and Z_u≠0 (Proposition 3.6)

∫φdA−∫gΦ(Z)dν_c=(1/m)∫_{Z({u>c})}φ·((g/Z_u)∘Z^{-1})dA.

φ is arbitrary, so ∫g/(Z−w)dν_c=1−(1/m)1_{u'>c}g(ζ')/Z_u(ζ') for almost every w=Z(ζ'). For g=1 the limit is 0 instead of ∫φdA, so ∫1/(Z−w)dν_c=−(1/m)1_{u'>c}/Z_u(ζ'). This gives (∗).

*Step 2.* In (∗) let Z=P^t=S+λT, λ=e^{2it}, g=S, and r(ζ)=(T(ζ)−T(ζ'))/(S(ζ)−S(ζ')), with r=∞ if only the denominator is 0. (Both differences are 0 only on a ν_c-null set, because the integral of 1/|P^t−P^t(ζ')| converges.) By Fubini, for almost every ζ' and almost every λ with |λ|=1

∫dν_c/(1+λr)=1.

Since Re 1/(1+λr)=½+½(1−|r|²)/|1+λr|² and ν_c is a probability measure, ∫(1−|r|²)/|1+λr|²dν_c=1. For |r|≠1 the mean of |1−|r|²|/|1+λr|² over |λ|=1 is 1 (Poisson kernel). We take the mean of the positive and of the negative part: ν_c{|r|<1}−ν_c{|r|>1}=1. So |r|<1 ν_c-almost everywhere. (In short: 1_{|r|<1} is the mean of the functions (S−S(ζ'))/(P^t−P^t(ζ')) over t, and each of them has the mean value 1.)

*Step 3.* All c together: |T(ζ)−T(ζ')|≤|S(ζ)−S(ζ')| for almost all pairs in Ω×Ω. Outside of a null set N all points are points of approximate continuity of S and T, and P is injective; so the inequality holds for all ζ,ζ'∉N. Let |λ|<1 and Z_λ(ζ)=Z_λ(ζ'). Then |S(ζ)−S(ζ')|=|λ||T(ζ)−T(ζ')|≤|λ||S(ζ)−S(ζ')|, so S and T, and with them P, have the same values at ζ and ζ', and ζ=ζ'. So Z_λ is injective outside of N. (E1), (E2), (E4) are linear conditions, (E5) holds because of the pole at q=0, and (E3) is the area formula in the proof of Lemma 3.4, which uses only (E1), (E2). So Z_λ is an embedding.

*The area.* Z_λ−P=−(1−λ)T, a_1(P)−a_1(Z_λ)=½(1−λ)s, and ∬|T_u|²=½πs. (13.2) with t=0 gives πs·Re(1−λ)=½πs|1−λ|²+|ℂ∖Z_λ(Ω)|. ∎

*Test:* outside of a disc S=1/q, T=q, r=−qq', and Z_λ=z+λ/z omits an ellipse of area π(1−|λ|²); s=2. 

*Possible new text in 13.7(2), if a second reader agrees:* old: `We know the embeddings $P^t$.` new: `We know the embeddings $P^t$ and the embeddings $\frac12(P+Q)+\frac\lambda2(P-Q)$ with $|\lambda|<1$.` Then 13.8 can say that equality holds for ½(P+Q). For combs whose atoms are isolated the condition β=0 of Proposition 1.11 is linear in λ; so it can be decided which of these embeddings are balanced. This is a partial answer to 13.7(4).

**3.4. 13.7(1), last sentence: capacity 0 does not decide (my own addition; it needs a second reader).** For finite sets s=0. *Claim: there is a closed set K of length 0 and capacity 0 for which s>0.* 

*Reduction.* m=1, H=J=0. Let X be the surface that one gets from {u≥0}∖K if one glues v with τ(v) at u=0 and adds the point q=0. A compact set in X has a positive distance from K, so it meets only finitely many folded intervals; hence X is simply connected. If X is hyperbolic, it is conformally equivalent to the outside of a disc and to the outside of a segment, with q=0 at ∞. These are two embeddings that are not related by a map az+b, so s>0 by Theorem 13.2(c). X is hyperbolic if D(φ)≥c_0>0 for all smooth φ with compact support in X and φ=1 for u≥1.

*The set.* Let P_j=4^{j+2}, ε_j=½e^{−πP_j}, h_0=1. A block of order j is an interval of length h_j that contains P_j "hulls" with equal gaps ℓ_j, the first one at its left end and the last one at its right end. Each hull is one point, except for the hulls number P_j/4 and P_j+1−P_j/4; these are blocks of order j+1, of length h_{j+1}=ε_jℓ_j. Start with one block of order 0. K_J consists of the points of the orders <J and of the 2^J blocks of order J; K is the intersection of the closed sets K_J. |K|≤2^J h_J→0.

*Capacity 0.* Let K' be the set of all points of K that lie in blocks of all orders; K∖K' is countable. For a probability measure μ on K' and every j≥1
∬log(1/|x−y|)dμdμ ≥ Σ_B μ(B)² log(1/h_j) ≥ 2^{−j}log(1/h_j) ≥ 2^{−j}πP_{j−1} = π2^{j+2},
where B runs over the 2^j blocks of order j (the integrand is ≥0, because |x−y|≤1). So the energy is infinite.

*Geometry.* Around a hull κ of a block of order j let d=log(ℓ_j/(2 dist(W,κ)))>0, and let α∈(0,π) be the angle. Every gap is folded at its centre. So the side α=0 of a hull is glued to the side α=π of the next hull, with the same d. Hence the half discs around the hulls of one block form a flat half strip {d>0} of width πP_j. For the two hulls that are blocks the half annulus h_{j+1}<dist<ℓ_j/2 is a column of width π and of depth log(ℓ_j/(2h_{j+1}))=πP_j, up to a bi-Lipschitz map with an absolute constant that keeps d. (Without the folds the columns would be separate, with the resistance P_j each. The folds let the current spread over all columns; this is why the capacity of K is not the right quantity.)

*Estimate.* D_R(φ) is the Dirichlet integral over R, C an absolute constant. For a block B of order j let M_B be the mean of φ over the segment {u=h_j, v∈B}, and let R_B be the set {dist(W,B)<h_j} without the two sets {dist(W,B')<h_{j+1}}, where B' are the two blocks of order j+1 in B. The sets R_B of all blocks are disjoint. *For each B' in B we have |M_B−M_{B'}|²≤C(1+log P_j)D_{R_B}(φ).* The path from {u=h_j} to B' has five parts; each of them changes the mean by at most (C D)^{1/2}, and part 4 by at most (C log P_j·D)^{1/2}:
1. vertical segments from {u=h_j, v∈B} down to the half circles dist=ℓ_j/2 (they have length ≤h_j, and |B|=h_j);
2. on the top d=0 of the strip, from the weight ½sin α to the uniform weight, separately in each of the P_j−1 cells between the centre lines of neighbouring hulls;
3. in the rectangle 0<d<πP_j between the centre lines of the first and of the last hull, from the top to the half circle {|·−e|=πP_j/8, d<πP_j}, where e is the centre of the end of the column of B' (trace inequality; the rectangle has bounded eccentricity);
4. along the half circles around e: the means satisfy |M(ρ_2)−M(ρ_1)|²≤(1/π)log(ρ_2/ρ_1)·D, from ρ_2=πP_j/8 to ρ_1=π/2;
5. from the half circle of radius π/2 through the end of the column to {u=h_{j+1}, v∈B'} (trace inequality).

*Sum.* Let a_j be the mean of the 2^j numbers M_B, and E_j the sum of D_{R_B}(φ) over the blocks of order j. By the inequality of Cauchy and Schwarz |a_j−a_{j+1}|≤2^{−j}Σ_B(C(1+log P_j)D_{R_B}(φ))^{1/2}≤(C(1+log P_j)2^{−j}E_j)^{1/2}. Since ΣE_j≤D(φ), we get |a_0−a_J|²≤C·D(φ)·Σ_j(1+log P_j)2^{−j}≤C'D(φ). Here a_0=1, because φ=1 for u≥1=h_0, and a_J=0 for large J, because φ=0 near K. So D(φ)≥1/C'. ∎

*Numerical check of the estimate* (flat model: P columns of width π, two of them end at the depth πP; resistance from the top to the two ends): P=16, 32, 64, 128, 256 gives 1.25, 1.32, 1.39, 1.45, 1.51, a growth like (log P)/(4π); without the folds it is P/2.

*Possible new text, if a second reader agrees.* Old: `If its capacity is $0$, we do not know whether $s=0$.` New: `If its capacity is $0$, both cases occur: $s=0$ for finite sets, and there is a set of capacity $0$ with $s>0$.` with the proof above in a remark. Without the proof the old sentence can stay.

**3.5. Section 13.1.** One line after Theorem 13.2 could say what the case s=0 means for plane domains: the complement is a null set of the class N_D of [AB]. The credits say this only in 13.8.

## 4. What was checked, step by step
**Files.** `reverse_check.py` run by me: version 1.1 (md5 15403ecb…, commit a7633db24) is recovered byte for byte. So only Section 13, the changes 1 to 5 and three references are new.

**13.1.** Definition 13.1: the limits in (W4) exist by (W1), (W3) for v∉A. Every embedding is a holomorphic function on the comb: correct (Proposition 3.7(b) for the class 𝕊, then (E3)). Normalization: correct. Test with the outside of a disc (q=1/z): P=z+1/z, Q=z−1/z, s=2, and (13.2) for Z=z, t=0 reads 2π=π+π: correct.

**13.2.** *Rules, localization:* correct (the class C is invariant under τ; w(c,·)=0 makes 1_{Ω_C}w continuous on the lines). *Lemma 13.4:* recomputed: k(Z)·∇f(Z)|Z_u|²=a f(Z)_u+b f(Z)_v; div k=0 gives curl(ik)=0; p_u=Re(ik·conj Z_u)=−b, p_v=Re(k·conj Z_u)=a: correct. *Lemma 13.5 (point 4):* uniform convergence on the lines gives (W1), (W4), also for v∈A only (W1) is needed; (W2) from the convergence of ∂_vw_n(u,·) in L² for almost every u; cut-off: 2∬_{u>n}|∇w|²+(2/n²)∫_n^{2n}∫w², upper limit ≤8∬_{u>n_0}w_u²: correct.

**13.3, Theorem 13.2(a).** 
- *Step 1.* The functional is bounded because ∫_𝕊Δx⁰dv=0 for every u; sign of the partial integration; w_0 has no term αu since D(w_0)<∞; uniqueness by density of 𝒲_0: correct.
- *Step 2.* p_u=−x_v, p_v=x_u, g_v=ig_u, ∇x·∇p=0: correct.
- *Step 3 (point 1).* For x: D(w)=∬_{Ω_C∩{x>K}}|∇x|²=0. For p: w=1_{Ω_C}xη(p) is in 𝒲_0, since η(p)=0 on the level c and p may be truncated; ∇x·∇w=η(p)|g_u|²: correct.
- *Step 4 (point 2).* ∇x·∇φ(g)=φ_x(g)|g_u|²; λ is invariant under real translations and equals the area outside of a disc, hence everywhere: correct.
- *Step 5 (point 3).* ∫L(u)²du≤|𝕊|D_c(x); levels with L(u_n)→0; Step 3 on Ω_{C(u_n)}: one limit for almost all v∈A_j: correct. (E3) with equality, omitted area 0: correct.
- *Step 6.* e^{−it}R=P cos t−iQ sin t: correct.

**13.4.**
- *(b).* Area inside Z(c,·): πr²−πΣn|a_n|²r^{−2n}; mean value ½Re(αβ) of Re(αe^{−iθ})Re(βe^{iθ}) gives ∫_𝕊y∂_ux_t=πRe(e^{−2it}δ)+O(1/r); sign: a_1(P^t)−a_1(Z)=−δ: correct.
- *(c).* s: (13.2) with t=0, Z=Q. (i)⇔(ii): the two signs t=0, π/2. (ii)⇒(v): ∇x, ∇p orthogonal of length |P_u|, so ∫_{|z|<R}(f_1²+f_2²)=∬_{|P|<R}|∇w|²; truncation and Poincaré: correct. (v)⇒(iii)⇒(iv)⇒(ii): correct.
- *(d) (point 5).* P^t−P^{t'}=½(e^{2it}−e^{2it'})(P−Q)≠0 for 0≤t≠t'<π. Equivalence of the pairs by Theorem 1.6(a); k=0 by the distributions of H and J; a=e^{ir/m}, b=0; for given t and r at most one t'. ℛ is closed; if ℛ=𝕊: one atom (then s=0), or τ(v)=v+πm, against (C3). So every class of related parameters is finite: correct.

**13.5, Proposition 13.6 (point 6).** First sentence of the section: issue 1. Step 1: U(Z)=u, e(v)∈D, J=J_U: correct. Step 2: φ(Z)∈𝒲 also if J is not bounded, because φ has compact support ((E3) bounds the energy); Z'φ(Z) vanishes outside of Ω_C and for u≥c, and it is in 𝒲_b: correct. Step 3: correct.

**13.6, Proposition 13.7 (point 7).**
- *Step 1.* (i) from (C4), (ii) from (C5), (iii): l takes the values l(v_1), l(v_2) only there, so l(v) decides whether v∈G; (iv) from Lemma 4.1. Correct. Lemma 4.1 and the proof of Lemma 4.2(a) use only (C1), (C3) and measure theory, for every s∈𝕊; no embedding.
- *Step 2.* (t1)–(t3) checked in (W1)–(W4). (t3): ∫_{G∖A}k' is its own negative, since τ maps G∖A to itself and k'∘τ=−k'. Correct.
- *Step 3.* f is constant and square integrable at −∞, so f=0; classes of almost every level are decreasing limits of classes of rational levels: correct.
- *Step 4.* f_h'(s)=∫_Cx_v(s,v)k_h'(l(v))dv (sign checked); limit X(v_1)−X(v_2) at Lebesgue points in the coordinate l; other classes by (ii) and Step 3: correct.
- *Step 5.* (13.9) with s_1=u, s_2=c_0 gives (W2) for p with p_v=x_u: correct.
- *Step 6.* k_h is as in (t3): it vanishes at v_0 and at v_1 because d_L(v_1,v_0)=0, and k_h'=0 a.e. on {H≤−L}⊃A. d_L(v_0+r,v_0)=r−o(r); positive lower bound inside I; the two end arcs have length h+o(h). Left side: p(u_2,v_1)−p(u_2,v_0); right side: Y(v_0)−Y(v_1); with p(u_2,·)=p*−Y: p*(v_1)=p*(v_0). All statements hold for almost every pair (v_0,u_2) and all h=1/n: correct.
- *The second proof of Theorem 1.5(a)* for bounded J uses Step 1, this proposition and Steps 3–5 of 13.3; none of them uses an embedding: correct.

**13.7.** (1) Correct as a list of what is not known, but the last sentence can be answered, see 3.4. (2) The two bounds are (13.2) with t=0 and t=π/2: correct; (13.2) gives more, see 3.2, and there are more embeddings than the P^t, see 3.3. (3) Both conditions are proved in the paper (Step 4 of 10.3; Proposition 13.6): correct, and it shows that a sentence of 1.8 and one of 13.5 are not exact (issues 2 and 1). (4) If s=0, all embeddings are aP+b, and balance is invariant under z↦az+b: correct. (5) Correct as a question.

**13.8 (point 9).**
- *Slit maps.* Re P satisfies (13.1) for all w∈𝒲_0, that is, the natural (Neumann) condition; so Im P is constant on every boundary component and P is the horizontal slit map, Q the vertical one. The order in the text is correct.
- *[AB, Theorem 6].* I read the paper in a text version with damaged formulas. The displayed statement is lost there, but the proof and a later use show what it says: E is a null set of the class N_D if and only if every univalent function on its complement is linear, and in the proof this is p=q. So the credit for (i)⇔(ii)⇔(iv) is correct. The same section has the area bound: p+q is univalent, and ½(p+q) omits the area πs/2.
- *[Sch]* Duke Math. J. 10 (1943), 209–216, *[VG]* Siberian Math. J. 18 (1977), no. 1, 35–50, *[ILRS]* arXiv:2310.20627 (Ivrii, Lin, Rohde, Sygal, "Shapes of infinite conformally balanced trees"): bibliographic data checked, correct. These three were not read. (The area bound that 13.8 credits to [Sch] is also in [AB, Section 3].)
- *Omitted area.* 2πs=‖Z_u−P_u‖²+‖Z_u−Q_u‖²+2|ℂ∖Z(Ω)| and ‖a‖²+‖b‖²≥½‖a−b‖²: correct.

**Changes 1 to 5 (point 8).** 1 (abstract): correct; the solutions with compact support are the case J≤B by Proposition 1.8(a), and (13.1) with t=0, π/2 are the two linear problems. 2: the sentence was only moved. 3: correct up to issues 2 and 4; "uncountably many" is Theorem 13.2(d), which needs (T), and (T) holds for combs of solutions. 4: agrees with 13.8, where (a)–(c) are called classical for Riemann surfaces. 5: correct.

**Corollary 13.3.** Theorem 1.4(b) gives (T), Proposition 1.8(a) gives J≤B, Theorem 1.6(b) excludes the second case of (d): correct; no circle, since 1.6(b) does not use Section 13.

FINISHED
