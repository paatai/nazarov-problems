# Curated by Paata Ivanisvili
# Corrections of constructor_A4.md (issues 2, 5, 9, 10 of audit_hostile_A5_A4.md).  Used by apply_fixes.py.
A4=[
('head',"Started 30 December, 06:44 PT. Checked only by the author.","30 December 2026. State of the checks: `AUDIT.md` (hostile audit and one more reader; no blind reconstruction)."),
('issue 5, statement (a)'," (a) |Ê(r)| ≤ C(log p)/p for all r ≠ 0; (b) ⟨1_Eα_c,β_c⟩ = sin(πm)/π+O(1/p) for all p−1 classes c.",
 " (a) |Ê(r)| ≤ 1/p for all r ≠ 0; (b) ⟨1_Eα_c,β_c⟩ = sin(πm)/π+O(1/p) for all p−1 classes c, and the same for β'_c = (p−1)^{-1/2}(p^{1/2}β_c−1) in place of β_c, that is, without the frequency t = 0."),
('issue 5, proof of (a)',"(a) 1_E = 1_{y_3≠0}Σ_jF̂(j)ω(−jy_1y_2/y_3), |F̂(j)| ≤ 1/(2|j|) for 0 < |j| < p/2; the coefficient of 1_{y_3≠0}ω(−jy_1y_2/y_3) at ξ is p^{-1}1{ξ_1ξ_2 = jξ_3}−p^{-2} for j ≠ 0. ∎",
 "(a) (hostile auditor) 1_E = 1_{y_3≠0}Σ_jF̂(j)ω(−jy_1y_2/y_3) with F = 1_J, F̂(0) = |J|/p, |F̂(j)| ≤ 1/2 for j ≠ 0, Σ_jF̂(j) = F(0) = 1. At ξ ≠ 0 the coefficient of 1_{y_3≠0} is −1/p if ξ_1 = ξ_2 = 0 and 0 otherwise; for j ≠ 0 that of 1_{y_3≠0}ω(−jy_1y_2/y_3) is p^{-1}1{ξ_1ξ_2 = jξ_3}−p^{-2}. So Ê(ξ) = −p^{-1}F̂(0)1{ξ_1=ξ_2=0}+p^{-1}Σ_{j≠0, jξ_3=ξ_1ξ_2}F̂(j)−p^{-2}(1−F̂(0)). If ξ_3 ≠ 0, the sum has at most one term, and no term if ξ_1 = ξ_2 = 0. If ξ_3 = 0 and ξ_1ξ_2 = 0, then (ξ_1,ξ_2) ≠ 0 and Ê(ξ) = (1−F̂(0))(p^{-1}−p^{-2}). If ξ_3 = 0 and ξ_1ξ_2 ≠ 0, there is no term. In all cases |Ê(ξ)| ≤ 1/p. *For β'_c:* ⟨1_Eα_c,1⟩ = p^{-1/2}Σ_sÊ(−(s,cs,cs²)) = O(p^{-1/2}) by (a), so the value changes by O(1/p). ∎"),
('issue 2',"With free characters χ_c of a further factor the classes are orthogonal blocks and R(∪V_c×χ_c) = R(∪U_c×χ_c) = 1.",
 "*Disjoint spectra.* 0 lies in V_c and in U_c (and V_c∩U_c = {0}), so it has to be removed. Let Λ_1 = ∪_cV_c×{χ_c}, Λ_2 = ∪_c(U_c∖{0})×{χ_c}, where {χ_c} is a B_2-set of characters of a further factor. These sets are disjoint, R(Λ_1) = R(Λ_2) = 1, and the classes are orthogonal blocks: for c ≠ c' the difference χ_c−χ_{c'} gives c and c', and then (s−s',cs−c's') gives s and s'; for c = c' the difference (x,cx,cx(s+s')) gives c, s and s'. So for the set E times the further factor the cross compression has at least p−1 singular values ≥ sin(πm)/π−O(1/p)."),
('issue 10, title',"**Proposition 3 (independent random signs: true up to boundedly many dimensions).**","**Proposition 3 (independent random signs).**"),
('issue 10, last claim',"So the form is o(1) up to a bounded number of dimensions if η·log D → 0.",
 "So for every ϑ > 0 the form is ≤ ϑ up to O(mϑ^{-2}log D) dimensions, if η·log D ≤ c(ϑ,m,R). (The first version said \"up to a bounded number of dimensions\"; this is not proved.)"),
('issue 10, proof',"For the last claim take σ⁴ = η/log D. ∎","For the last claim take σ² = cϑ²/log 2D with a small absolute constant c. ∎"),
('issue 10, consequence',"So the failure in Proposition 2 comes from coherent signs, not from the sizes |Ê(r)|.","So the failure in Proposition 2, for p−1 dimensions, comes from coherent signs, not from the sizes |Ê(r)|, because p−1 is much larger than log p."),
('issue 9, level in Z',"These are examples in 𝔽_p³ (torsion, p → ∞); in ℤ only the level min{m,1−m}/150 is known.",
 "These are examples in 𝔽_p³ (torsion, p → ∞); in ℤ the sheet has the level min{m,1−m}/150. (The hostile auditor has a proof of the level (1−ϑ)m in ℤ for m ≤ m_ϑ, Section 6.3 of his report. It has one proof and no second reader, and it is not on the sheet.)"),
('issue 9, dense classes',"Separated classes are settled by Corollary 17; dense classes are open.","Separated classes are settled by Corollary 17 (`../union-two-spectra-7`); dense classes are settled for random translations and at most p^{1/2−δ} classes (item (xxix) of the sheet)."),
]
