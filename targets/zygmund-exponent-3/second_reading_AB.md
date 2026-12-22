Curated by Paata Ivanisvili

# Second reading of Propositions A and B of `audit_hostile_A.md` (N133)

**STATUS: DRAFT, NOT FINAL. No verdict yet.** Sections 1 and 2 were written before the auditor's proofs were opened; only the statements (lines 59–62 and 81–84), the definition of D_ηF (line 56) and the sheet N133 had been read.

Notation of the sheet: L²_Λ, R(Λ), C(E,Λ), v_s = f(·+s), H_j = 𝕋∖P_j. Facts used from the sheet: (F1) for |E′| > 0 there is V ⊂ L²_Λ, dim V ≤ 4R/|E′|, with ∫_{E′}|g|² ≥ ½|E′|‖g‖² for g ⊥ V (Step 4); (F2) the local estimate of Step 1; (F3) the bathtub reduction to arc-sets; (F4) log C(J,Λ) ≤ CR/|J| for an arc J ((a) with K = 1); (F5) ‖g‖_4² ≤ (1+R)^{1/2}‖g‖_2² for g ∈ L²_Λ (Zygmund).

## 1. Own proof of Proposition B

(i) ⇒ (iii): ∫_{D_ηF}|f|² ≤ ‖f‖² ≤ C(F,Λ)∫_F|f|².

(iii) ⇒ (i). By (F3) let E = F be an arc-set, F ≠ 𝕋. For x ∈ F, not a right end point, let r(x) ∈ (0,½] be the largest number with |[x,x+t]∖F| ≤ (η/2)t for 0 < t ≤ r(x).
*(1) [x,x+r(x)/2] ⊂ D_ηF up to the point x.* For y = x+t, 0 < t ≤ r(x)/2, use the scale s = t: |[y−t,y]∖F| ≤ (η/2)t, and |[y,y+t]∖F| ≤ |[x,x+2t]∖F| ≤ ηt.
Let r_0 be a median of r on F: r ≥ r_0 on a set of measure ≥ ½|F|, and r ≤ r_0 on a set of measure ≥ ½|F|. Put G = D_ηF∪F; by (iii) ∫_G|f|² ≤ exp(A_R|F|^{−β})∫_F|f|².
*(2) Relations.* G_1 = ∪{[x,x+r(x)/2] : r(x) ≥ r_0} is contained in G up to a null set, |G_1| ≥ ½|F|, and its components have length ≥ r_0/2. For s_0,…,s_n ∈ [0,r_0/4] the set E′ = ∩(G_1−s_k) contains the left half of every component, so |E′| ≥ ¼|F|, and with n = ⌊16R/|F|⌋ and (F1) some unit combination of the v_{s_k} has norm² ≤ κ² = C(n+1)²∫_G|f|². So (F2) can be used for G with δ = r_0/16.
*(3) Gain.* If r_0 = ½, then G_1 contains an arc of length ¼, and (F4) finishes the proof at the cost exp(CR). Let r_0 < ½ and x with r = r(x) ≤ r_0. By maximality |[x,x+r]∖F| = (η/2)r. Let U be the union of the arcs J, |J| ≤ δ, |J∩F| ≥ ½|J|. Either U ⊃ [x,x+r]∖F, or some arc in [x,x+r] of length r/16 has less than half of its measure in F; the arc [x,x+r/16] has at least half of it in F, so by continuity some arc of length r/16 in [x,x+r] has exactly half. In both cases |(U∩[x,x+r])∖F| ≥ min(η/2, 1/32)r. By Vitali's lemma |U∖F| ≥ cη|F|.
So ∫_{F∪U}|f|² ≤ exp(A_R|F|^{−β}+CR/|F|)∫_F|f|² (first for a finite union of arcs with half of the gain), and the measure grows by the factor 1+cη. Iterate: Σ_j(1+cη)^{−jβ} ≤ C/η because β ≥ 1. This gives B_R = (C/η)(A_R+R). ∎
