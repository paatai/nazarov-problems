Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (0 fatal, 0 major, 4 minor, 3 cosmetic). Paper: `paper/cauchy-combs`, version 1, commit e59b43d0e; main.tex md5 65763f46494e2c04dd938d8aff08fa38, main.pdf md5 696d9acfd2e02d07a773665b003aab6b. Second auditor, order of reading: Sections 12, 11, …, 1. The first auditor's report was not read. Started 30 December 2026, 06:17, finished 06:42 (Pacific time).

# Audit of the paper "Positive measures with vanishing Cauchy transform and folded combs" (second auditor)

## 0. Summary
After a first reading of Section 1 for the definitions I read the complete paper line by line, in the order 12, 11, 10, 9, 8 (with 5), 4, 6, 7, 3, 2, 1. I checked every step of every proof, derived the main steps myself and recomputed the constants. I found **no fatal and no major error**. There are 4 minor issues (I-1 to I-4: a missing citation, a wrong theorem number, a hypothesis of a quoted theorem that is not mentioned at the atoms, a missing condition in a list of levels) and 3 cosmetic ones (I-5 to I-7). Each fix is one sentence or less, and no statement of the paper changes. The eight "Points to attack" of STATUS.md were checked separately; all of them hold (see Section 4). The parts that are marked as new in STATUS.md are correct, apart from I-1 (proof of Corollary 1.9) and I-4 (Lemma 3.9).

## 1. Table of all statements
| statement | verdict |
|---|---|
| Theorem 1.4 (a), (b), (c) | VALID |
| Theorem 1.5 (a), (b) | VALID (I-3: one sentence on the atoms before Tolsa's theorem is quoted) |
| Theorem 1.6 (a), (b), (c) | VALID |
| Theorem 1.7 | VALID |
| Proposition 1.8 (a), (b), (c) | VALID |
| Corollary 1.9 | VALID WITH FIX (I-1, missing citation) |
| Corollary 1.10 and the remarks after it | VALID |
| Proposition 1.11 | VALID |
| Lemma 1.12; fact (Q4) | VALID; (Q4) VALID WITH FIX (I-2, wrong theorem number) |
| Examples (1)–(10) | VALID |
| Lemma 2.1 | VALID |
| Lemmas 3.1–3.4, Propositions 3.5–3.8 | VALID |
| Lemma 3.9 | VALID WITH FIX (I-4, one more condition on the level u) |
| Proposition 3.10, with the statement on crossing | VALID |
| Lemmas 4.1–4.3, Proposition 4.4 | VALID |
| Lemma 5.1 | VALID |
| Lemmas 6.1–6.4 | VALID |
| Lemmas 7.1–7.3 | VALID |
| Lemmas 8.1–8.4 | VALID |
| Lemmas 9.1–9.3, 9.5, Propositions 9.4, 9.6 | VALID |
| Lemmas 10.1–10.5 | VALID |
| Proposition 12.1 | VALID (I-6: "up to a common factor" after a choice of zero points) |
| Proposition 12.2 | VALID |

## 2. Issues
(number, class, place, what is wrong, exact replacement text)

**I-1 (minor; missing citation).** Section 10.1, proof of Corollary 1.9 (main.tex, line 1214). "By (E1), (E2) and (E3) Z is locally in W^{1,2} on {u>B}": (E3) bounds the integral of |Z_u|² only over sets on which Z is bounded, so the local boundedness of Z is needed (as in the proof of Proposition 1.11, where it is cited). Replace `By (E1), (E2) and (E3) $Z$ is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies` by `By Proposition~\ref{prop:lines0}(b) $Z$ is bounded on $\{B<u<u_1\}$ for every $u_1$, so by (E1), (E2) and (E3) it is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies`

**I-2 (minor; wrong theorem quoted).** Section 1.10, (Q4) (line 326). For a solution off its atoms C(ν)(x)=0 at almost every x without mass. This gives sup_ε|C_ε(ν)(x)|<∞, the hypothesis of Tolsa's Theorem **1.1**. The hypothesis of his Theorem 1.3, C_ρ(x)=o(ν(B(x,ρ))/ρ), does not follow, because the lower linear density at x could be 0 a priori. The conclusion is correct. Replace `This follows from a structure theorem of Tolsa \cite[Theorem~1.3]{To}, see also \cite[Theorem~2]{S},` by `At $\nu$-almost every point without mass $C(\nu)$ exists, so $\sup_{\eps>0}\bigl|\int_{|x-w|>\eps}\frac{d\nu(w)}{x-w}\bigr|<\infty$, and the claim follows from a structure theorem of Tolsa \cite[Theorem~1.1]{To}, see also \cite[Theorem~2]{S},`

**I-3 (minor; hypothesis of a quoted theorem not verified at the atoms).** Section 9.4, end of the proof of Theorem 1.5(b) (line 1174). Tolsa's Theorem 1.3 asks for (9.12) at ν-almost every point, but (9.12) is proved only at points without mass. At an atom it is trivial; this should be said. After `So \eqref{eq:Crho} holds for $\nu$-almost every $x$ without mass.` add: `At an atom it holds, too, because $\rho\,C_\rho(x)\to0$ as $\rho\to0$ for every $x\in\C$, by dominated convergence.`

**I-4 (minor; missing condition).** Section 3.3, proof of Lemma 3.9 (line 510), list of the good levels. In Step 1 "a common point would be Z(u,v)", and v is taken in a class of the level u. For v with H(v)=u the common point could be the end e(v), and such v lie in no class of the level u. This is harmless only if {H=u} is a null set, which holds for all but countably many u. Replace `for which $\{U=u\}$ has area $0$, Proposition` by `for which $\{U=u\}$ has area $0$ and $\{H=u\}$ has length $0$, Proposition`

**I-5 (cosmetic; wrong reference).** Section 9.2 (line 1058). That v_0 and v_0' have the same class follows from (C2), not from (a). Replace `By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.` by `By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself up to a null set.`

**I-6 (cosmetic; choice of coordinates).** Proposition 12.1 (line 1388). β_j depends also on the fixed point of A_j from which l is measured: q→e^{iθ}q multiplies β_j by a number of modulus 1. So β_1,…,β_n are determined up to a common factor only after these points are fixed (the conditions β_j=0 do not depend on the choice). Replace `The numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.` by `If the zeros of the lengths $l$ on the atoms are fixed, the numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`

**I-7 (cosmetic; notation).** The letter A is reserved for {H=−∞} and A_j for the atoms, but it is used again: A_i in the proof of Lemma 3.1 (line 390, six times), "A⊂Ω*" in Lemma 3.4 (line 423), ν_ρ(A) in the proof of Lemma 1.12 (line 337). In Lemma 3.1 this is confusing, since atoms are discussed two lines before the lemma. Replace `A_i` by `V_i` in the proof of Lemma 3.1, `A` by `S` in (3.3) (`for measurable $S\subset\Omega^*$`), and `\nu_\rho(A)=\rho^{-1}\nu(x+\rho A)` by `\nu_\rho(E)=\rho^{-1}\nu(x+\rho E)`.

## 3. Optional improvements
1. *Abstract:* "For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg" can be read as if the condition were in [MPV]. They decide only the rectifiable domains; the condition (1.3) is from [N054, part (C)]. Better: "For measures on a line this is a known one-sided condition on the comb-like domains that were introduced by Melnikov, Poltoratski and Volberg."
2. *6.2:* add "and δ≤1/10" to the choice of δ. It is used in 6.4(a), where 3δρ_b must be small compared with ε_k. (It follows from the present choice if C(ε)≥1.)
3. *8.2 and 12.2* define "finite comb" twice, with different meanings. In 12.2 one could add: "The combs of Section 8.2 are finite in this sense."
4. *Section 11, proof of (11.1):* the restriction v_1<v'<v_3 is not needed; for every v'∈A_j∩I the pair {v_2,−v'} separates v_1 and v_3.
5. *12.3, (C3):* add "and the pairs in one component are nested".
6. The sheet (version 3) numbers the conditions of an embedding (E1)–(E4) and calls (T) there (T*). One sentence in STATUS.md or in the sheet would help readers who use both texts.
7. *STATUS.md:* it refers to Sections "3.1 to 3.5" and "3.6". In the PDF Section 3 has the subsections 3.1–3.4, and the rules (C1)–(C6) are proved in 3.4.

## 4. Notes on what was checked, section by section
**Section 12.** 
- *12.1 (Proposition 1.11).* Recomputed: F(g(q))=m_j/(q g'(q)); the difference of the two expansions is −m_jβ/α²; ∂_ζ log r(g(ρζ),Q_u) at 0 is ρβ/α; κ(ζ)=4ρ_0ζ/(1+ζ)² maps the disc onto ℂ∖[ρ_0,∞) (it is −4ρ_0k(−ζ), k the Koebe function); the quotient of the coefficients is −2+4ρ_0β/α; equality in Bieberbach's theorem for −2 gives κ itself, so g(q)=x_j+αq. The use of (E3) with a bounded Borel set B shows Z_u=0 on the other lines: correct. Q_u=g(|q|<e^{u/m_j}) because U=u on the boundary of the image: correct.
- *12.2 (Proposition 12.1).* Uniqueness proof checked: Z is in W^{1,2} and holomorphic across seams, across the levels where cylinders are glued, and across folds (equal traces by (E4)); bounded near the finitely many vertices; pole at ∞ by (E5). Correct. Existence depends on the surface in Lemma 8.2 (see Section 8).
- *12.3 (Proposition 12.2).* Checked: (C1)–(C6), (T); |A|=2l, so m_1=l/π; the involution has only the fixed points P, Q; Y_n is open because the folded intervals accumulate only at K, which is not in Y; van Kampen; the condenser argument (φ=0 near K⁺ because K⁺ is not in Y); both generators of π_1(Y∖{P,Q}) act non-trivially in both coverings; f is injective and odd; (E2) for u<0 with the class A; (E5) from the simple pole of g in e^{−2(u+iv)}; the curves belong to the support (v would be strictly monotone with values in K; also for the side u<0, where v tends to the end points of A, which are in K). 2k bounded components: correct.

**Section 11 (Corollary 1.10).** Checked: the reflected pair is a system of lines, including (E2) with the orientation; the rotation by s/2; (C4) and (C5) give (11.1) (the restriction v_1<v'<v_3 is not needed); h is u.s.c., h=H a.e., statement (3) and the merging of overlapping intervals; (T)⇔(1.3); classes (α,β)∪(−β,−α), ends real; Lemma 2.1(b) for the atoms. Existence of ν_ℝ for every u.s.c. h: I derived it (the boundary values of Im Φ^{-1} are monotone and must run through the whole interval (0,πm)). Correct.

**Section 10.** 
- *10.1.* Theorem C(a): correct. Proposition 1.8: J(v,w)<t ⇔ e(w)∈D_t (compact curve, U u.s.c.); (a), (b) with t≥(m/3)log r and D_t⊂B(0,2e^{4t/m}); (c) with both estimates for J_U(0,y) recomputed: correct. Corollary 1.9: correct, but the boundedness of Z that is needed for "locally in W^{1,2}" is not cited (issue below).
- *10.2.* Lemma 10.1: the three parts of f have disjoint domains and images; measurability by compact graphs; correct. Lemma 10.2: recomputed ψ_u+iψ_v=2φ_{z̄}(Z_1)·conj ∂_uZ_1, the partial integrations on lines and level curves, the cancellation of the terms with Y_uψ, and the limit of the term with χ_n' on the atoms: correct. Theorem C(c): correct.
- *10.3.* Sectors from the lower length bound; Lemma 10.3 (jump ∓πi k d t̄ recomputed); Lemma 10.4 (E' lies on the graph of q; the domain lies in O); Lemma 10.5. Step 1: correct. Step 2: recomputed, the two equations give 2ya_1∓a_1²/q=a_2 for both signs, so a_1=0: correct. Steps 3, 4: correct.

**Section 9.**
- *Lemma 9.1.* Density of k is 0 or 1; choice of p with k(B(p,t))=o(t²), l(B(p,t))=O(t²); ∂̄(χ_t(G)g)=g∂̄χ_t(G) in L¹ → 0; correct. *Lemma 9.2(b).* Constants recomputed: 4cr²+4cr²+4cr²=12cr², 6cr by Fubini, 6cr+3cr<r for c<1/9, |h_r−h_{r/2}|≤3cr, |H−H_0|≤8cr: correct.
- *Lemma 9.3.* (E3) is conformally invariant with φ=ψ(s∘M_j)|D(s∘M_j)|²; compactness of the slices; signs for x<0; strong convergence by means over windows of width b; the equation passes to the limit; the traces at x=0: 2(x+c_j)·4π: correct.
- *Proposition 9.4.* Step 1 (Hersch) needs that the image measure has no atoms: Lemma 3.2(c), also for the constant parts u≤H(v). Step 2: T_{r,t}(A_j)=B_j: correct. Step 3 (point 7 of STATUS): recomputed: K_{tr}=T_{r,t}(t^{−1}K_r); a disc K_r that meets |W|<1 has radius ≤1/8; the radius grows by the factor 15/8 in every step; free discs: 2a−1/16≥15a/8 for a≥1/2, the free radius cannot fall below 1 again: correct. Step 4: normal form of M_r^{−1}, a_*=e(v_0): correct.
- *Lemma 9.5, Proposition 9.6.* Weak convergence 1_{A_r}Y^r_x→1; f(r)≤3+(3/4π)f(3r)≤3+f(3r)/4; iteration: correct.
- *Proof of Theorem B(b).* ν(B(x,|b_r|))=(2/π+o(1))r; 2∂_wh^r(0)=(b_r/r)C_{|b_r|}(x); (9.12) for all ρ: correct. The last step quotes Tolsa and [S], [Z] (see "Quoted results"). *Theorem D:* correct.

**Section 8.**
- *Lemma 8.1.* Remark (R) is correct ("separates" is an open condition, and products of sets have positive measure near points of density); (C3) in the three mixed cases, (C4) by J_j(w_1)≤J(w_1,w_2), (C5) under t↦max(t,−N): correct.
- *8.2, Lemma 8.2.* The extension to intervals satisfies (C3)–(C5) also for points in one interval or in partner intervals (checked case by case). Blocks do not cross (three cases); a minimal gap contains a block without gaps; angles jπ and the coordinate (w−w_i)^{2/j}, j=1 at the centre of a fold: correct.
- *Lemma 8.3.* (πm/N)#{…}→|{g≠g_1}| (2N points): correct; variance O(1/N) and N=k²: correct.
- *Lemma 8.4.* Constants recomputed: U≤m log 2 at a boundary point y, |y|≤1; log(1/8)−log 2=−log 16: correct. (b): ν_N(|w|≤1)≥|C_0|/4π and Lemma 2.1(a): correct.
- *Proof of Theorem B(a).* Weak convergence of 1_{C_N}e_N on V (three error terms), passage to the limit in the substitution v→τ_N(v): correct. Atoms: H_N(v)≤J_N(v,w)<min(u,u'), distance ≤4r: correct.

**Section 5 (Lemma 5.1, point 1 of STATUS).** Convergence of means on E_j(u); the comparison with means over P (P⊂{H<u}, |P|>0 at points of density); Cauchy sequence in L²(Ω_k); (E1); (E2) with the kernels k_n (the class of v_1 of the level u is contained in C_n, so q_n=∂_uZ_n on it; k_n→k boundedly and q_n→q weakly); (E3) by lower semicontinuity; the last claim for a general class C by C_n⊂C_n(t_k): correct.

**Section 4.**
- *Lemma 4.1.* Cyclic order from (C3), T'=−1 from |τ(E)|=|E|: correct. *Lemma 4.2.* d_L is Lipschitz with constant 1; χ∘τ=−χ; (b): τ maps both arcs between v and w to themselves, which contradicts Lemma 4.1 at v: correct.
- *Lemma 4.3.* k·(i∇φ)=χ F̄·∇φ, F̄(Z)|Z_u|²=Z_u; k·Z_u=0 and k·iZ_u=χ recomputed; L² away from x_i because χ≠0 forces H>−L off A_i: correct.
- *Proposition 4.4 (point 2 of STATUS).* (i), (ii) (component (u_1,u_2) with u_2≤u*; U would be constant in D and on ∂D by (Q3)), (iii) (two relatively closed sets, one is empty), (iv), (v): Lemma 3.9 may be applied to the second system, because Ĥ=H∘a, Ĵ=J(a,a), Ẑ satisfy all assumptions of 3.1 with the same ν and k_0=0; same direction since c'=i/F(c) for both curves; correct.

**Section 6 (point 4 of STATUS).**
- *6.1.* Flux, classes, crossing of arcs in a large disc: correct. *6.2, Lemma 6.1.* Nodes: ¾ε²±¼ε²; diameter ≤√17 ε²ρ≤6ε²ρ; crossings out of R_i ≤4δ'ρ; entering through I_i^+ ≥(aΔξ−6δ')ρ; |P|≥(aΔξ−10δ')ρ; |L|≤11δ'ρ: correct.
- *Lemma 6.2 with atoms.* Y and Y' can meet only on an edge of the other label; then the line is in P_μ∪L_μ: contradiction also for the two labels (b,i,+), (b,i,−) of one rectangle; the word lemma (≤2K−2 letters) checked: correct.
- *6.4.* Kolmogorov–Riesz; (6.7), (6.8); (a) 2aε²ρ+3δρ<ε; (b) flux ≤3aε²ρ; (c), (d): correct. *Lemma 6.3:* the comparison function depends on n only through the finite relation ~, the error C(ε_k+|{|H−t|≤3ε_k}|)→0 because |{H=t}|=0; one diagonal sequence serves all t in a countable dense set, the other levels follow by monotonicity; (T0) by reverse Fatou: correct. *Lemma 6.4:* correct, also for tuples and at atoms; k_0=0: correct.

**Section 7 (point 5 of STATUS).**
- *Lemma 7.1.* (a) |V_j|Kρ≤∫_{D_j}|F|≤θ'ρ² and |V|≤Cθ'/K→0; (b) each gap G_i has an end point in G, Σd_i=o(ρ): correct. *Lemma 7.2.* The connected sets Y_i are disjoint (B_i misses the other lines); orientation of the two sides of Γ' under the exterior map: correct.
- *Lemma 7.3.* (a) (2a+ε)ρ+2ερ and 2πν(annulus)=8εaρ+o(ρ)≤10εaρ; (b) S_B^+∩e^{-1}(B')⊂S_{B'}^+; (c) k_x(S^±)=θ^±/2a≤½, k_x(V_j)→0, so two atoms of mass ½: correct. (T) in 7.5 from h≥∫θ_B^+: correct. Theorem A: correct.

**Section 3.**
- *Lemmas 3.1–3.4.* Correct (3.1: A_i=C^i; 3.2(c): ∫ϱ²=2π∫_1^∞dt/t²; 3.3: ∫_CZ_u=0; 3.4: area formula with multiplicity ≤1).
- *Proposition 3.5.* ∂̄G_L=πν_L (sign recomputed), growth O(R(log R)^{1/2}) of ∫|G_L|: E=0: correct. *3.6, 3.7:* correct.
- *Proposition 3.8 (J=J_U).* ∂̄g_i=π(ν_i−ω_i), curl of ḡ_i is 0 because this measure is real; a(v) is constant because J<∞; ψ_iψ_k=0; θ_i∈{0,1} constant on components; conclusion for almost every u: correct. *Lemma 3.9 (Jordan curves):* correct with the small addition I-2. 
- *Proposition 3.10 (point 3 of STATUS).* Crossing lemma: s≥u if classes occur; ℓ_w misses D_1; D_1∩D_2=∅; common level u_0∈[s,t], then t→s along a pair (i,k) that occurs infinitely often: correct. (C3): the two cases for w (level sets of J(v,·) of positive length; H(w)=s): correct. τ∘τ=id by disjoint triangles: correct.

**Section 2 and Lemma 1.12.** Capacity ≥d/4; the three ranges of |w| in (a), the two in (b), K_1=m log(8(2R+8)); blow-up of ∇U and the constant c_ρ→0 by Jensen's formula: recomputed, correct.

**Section 1.** Definitions 1.1–1.3: consistent; "separates" is symmetric; the decomposition of A into the sets A_j follows from (C2), (C6). Examples: (1) Z=2cosh W; (2), (3) the rules checked, angles 2π/3 from three half discs; (4) recomputed: F(z)→a/(bz) at 0, positive densities, A has length 2πa/b; (5), (6), (7) correct; (9): (C4), (C5) hold, (T) fails, (T0) holds, so Section 8 and Proposition 3.8 apply; (10): J_U, lines and U(e(v))=−∞ checked for Cantor measures on ℝ. The remarks after Theorem 1.7 on (i), (iii), (iv) are justified by (10), (5), (9). The abstract and 1.8 claim nothing that is not proved; the statement on novelty ("our searches were short") is fair.

**Quoted results.** 
- *Opened and compared:* [JN], p. 4 of arXiv:1409.8556 (verbatim); [MPV], p. 306 of the published version (verbatim, end of the sentence omitted correctly); [EY, Theorem 5] with the definitions before it (all u.s.c. h, regions modulo shifts): used correctly; [S, Theorem 2] (allows atoms), [Z, Theorem 1], [Glue, Theorems 1.3 and 1.5], sheet part (C)(b): used correctly; Tolsa: only the abstract (point masses are allowed in both theorems) and Theorem 1.1 as quoted in [Z]; see I-2, I-3.
- *Not opened:* Federer, Fuglede, Hörmander 4.1.9, Ransford 3.8.3, Falconer 3.14, 3.15, Mattila–Melnikov, Hersch, Brelot–Choquet, Haegi, Lin–Rohde. The statements agree with what I know of them.

**Sheet N054, version 3, Theorem 1.** Parts (a)–(e) agree with Theorems 1.4–1.7 and Proposition 1.8. I did not audit the rest of the sheet.

**Formal points.** First page and pdfauthor correct; the acknowledgments sentence is the prescribed one; no other names of companies or products; no e-mail address; no undefined reference or citation, no unused bibliography entry; 40 pages, the figure is correct and readable.

**Numerical test (25 random measures of 3–5 point masses).** 400 000 comparisons of rule (C5) with J computed as the minimax level of U: no violation; |A_j|/|𝕊|=m_j/m within the grid error; c_j=−m_jβ/α² with relative error 10^{−7}.
