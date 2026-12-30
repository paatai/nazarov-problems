Curated by Paata Ivanisvili

# Corrections to `constructor_A.md` (from the hostile audit; none concerns the validity of a theorem)

The text itself is not changed, so that the md5 sum of the audited version stays.

- **F1 (Lemma 2.1, non-smooth K; two lines are missing).** Text of the auditor: "Let φ be of class C² in a neighbourhood of K and φ ≥ 0 on K. Choose smooth convex bodies K_i that contain K and converge to K, and e_i → 0 with φ+e_i ≥ 0 on K_i. Then p is in K_i, and (2.1) holds for K_i and φ+e_i. All integrands are continuous functions of (x,ν), and the support measures of K_i, that is, the images of the surface measures under x ↦ (x,ν(x)), converge weakly to the one of K (Schneider, Convex Bodies, Section 4.2). So (2.1) holds for K and φ. If φ is only Lipschitz and differentiable almost everywhere on ∂K, use mollifications φ_r: they are uniformly Lipschitz, and ∇φ_r(x) → ∇φ(x) at every point where φ is differentiable."
- *C1 (Section 3, Step 4).* If A is replaced by a nearby value A′ for which {s = 2A′} has no surface measure, then (d+1)A′ = 2 is only approximately true. Add: "The bounds of Step 5 are uniform for A′ near A, and we let A′ → A in (3.6)."
- *C2 (Lemma 1.1).* "Let a = 0 in this proof" means: after a translation, which is undone at the end.
- *C3 (Theorem 2).* For d = 3 the bound in Theorem 2 is weaker than the known bound 5/6. (Both are replaced by d/(d+1), see `AUDIT.md`.)
- *C4 (Theorem 4(b)).* The finite set P exists because 0 is in conv Z (Carathéodory) and q is not a contact point, or by the definition of superfluous.

In the paper `centres-two-distances` F1 is not needed: the divergence inequality (Lemma 3.1) is proved there for every convex body and Lipschitz weights by the argument of the blind reader (nearest-point map and area formula). C1 and C2 do not occur, because Theorem 3 and the lemma on bodies that become flat have other proofs there. C4 is carried out.

## Corrections to the second text, `constructor_A2.md` (hostile audit `../centres-all-dimensions/audit_hostile_T67_BO2.md`)

Both theorems are valid as they stand.

- *F7 (Remark 3).* 5/6 = 0.8333…, not 0.8334.
- *F8 (optional).* The proof of Theorem 5 uses only 0 ∈ K ⊂ B(0,1). So it gives more: |b−q| < (d/(d+1)) r for every ball B(q,r) that contains K and has its centre q in K.
