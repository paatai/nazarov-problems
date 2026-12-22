Curated by Paata Ivanisvili

# Additions to `constructor_A.md` (constructor A, 21–22 December 2026)

`constructor_A.md` (md5 in `MAIN_READY.txt`) is frozen for the audit; this file only adds to it. Notation, numbering of theorems and formulas are those of `constructor_A.md`.
Contents: A. two mathematical additions with proofs; B. literature search record and credit; C. LaTeX for the six sheets; D. small corrections of wording.

---

# A. Mathematical additions

## A.1. Upper bound; two-sided estimate [proved]

**Proposition A.1.** Let 1<s<d (any pair, s integer or not) and let ν be a finite measure with growth Λ. Then

    sup_{δ>0} ∫∬_{|x-y|>δ,|x-z|>δ} |B_x(y,z)| dν(y)dν(z)dν(x) <= C ∫ W^ν dν,
    sup_{δ>0} ∫ |R^s_δ ν|^2 dν <= C ( ∫ W^ν dν + Λ^2 ν(R^d) ).

So for good (s,d), s not an integer, with constants that depend only on d and s,

    ∫W^νdν + Λ^2ν(R^d)  ≍  sup_{δ>0}∫|R^s_δν|^2dν + Λ^2ν(R^d)  ≍  liminf_{δ->0}∫|R^s_δν|^2dν + Λ^2ν(R^d).

*Proof.* The second estimate follows from the first one and Theorem 2'. The last display follows from it and Theorem 4(a). For the first estimate put θ(y,u)=ν(closed ball B(y,u))/u^s and use (5.2).
*Part p/q in [1/e,e].* Here r<=4p. By Fubini, ∫_{r<=R}r^{1-s}dν(z) = (s-1)∫_0^R u^{-s}ν(r<=u)du + R^{1-s}ν(r<=R) <= C∫_0^{2R}θ(y,u)du, because Rθ(y,R)<=C∫_R^{2R}θ(y,u)du. In the same way ∫_{p>=v}p^{-s-1}dν(x)<=(s+1)∫_v^∞θ(y,w)w^{-2}dw. So this part is at most

    C∫dν(y)∫dν(x) p^{-s-1}∫_0^{8p}θ(y,u)du <= C∫dν(y)∫_0^∞θ(y,u)∫_{u/8}^∞θ(y,w)w^{-2}dw du.

With u=e^a, w=e^b the kernel is e^{a-b}1_{b>=a-log 8}, which is bounded on L^2(R) by Schur's test; so the inner integral is <=C∫_0^∞θ(y,u)^2du/u=CW^ν(y).
*Part p/q not in [1/e,e].* Let θ_j=2^{-js}ν(2^j<=|x-y|<2^{j+1}). The integral of C(pq)^{-s}min(p/q,q/p) over y,z is <=CΣ_{j,k}2^{-|j-k|}θ_jθ_k<=CΣθ_j^2<=CW^ν(x). QED

(The upper bound for ∫|R^s_δν|^2dν is known: Mateu–Prat–Verdera for the method, Eiderman–Nazarov–Volberg 2010, proof of Theorem 4.6. The proof above is short because the kernel B_x is small off the diagonal.)

## A.2. The identity is exact for measures with finite Wolff energy [proved]

**Proposition A.2.** Let 1<s<d, let ν be a finite measure with growth Λ and ∫W^νdν<∞. Then ∭|B_x(y,z)|dν^3<∞, the limit below exists, and

    lim_{δ->0} ∫ |R^s_δ ν|^2 dν = (1/(2(s-1))) ∫∬ B_x(y,z) dν(y)dν(z)dν(x).

If (s,d) is good, then for ν-a.e. x the inner integral is >=0, and it is the limit of Q_{x,δ}(ν), δ->0, which are the sums of squares (5.4).
*Proof.* ∭|B_x|dν^3<∞ by Proposition A.1 and monotone convergence. By 5.2 the difference of the two sides, truncated at δ, is ∭_{E_δ}B_x-2(s-1)∭_{E_δ}K(x-y).K(x-z), E_δ={p>δ,q>δ,r<=δ}. The first integral tends to 0, since 1_{E_δ}->0 a.e. with respect to ν^3 (r>0 a.e.).
The second one is at most C∫δ^sθ(y,δ)∫_{p>δ}p^{-2s}dν(x)dν(y) <= C∫θ(y,δ)∫_δ^∞(δ/w)^sθ(y,w)dw/w dν(y) <= CΛ∫θ(y,δ)dν(y). As W^ν<∞ ν-a.e., θ(y,δ)->0 ν-a.e.; θ<=Λ; so it tends to 0 by dominated convergence. The statement on x follows by Fubini and dominated convergence. QED

So for non-integer s and good pairs, for every measure for which the question makes sense, ∫|R^sν|^2dν *is* a sum of squares, without error term.

## A.3. Comparison with weighted positivity (remark)

With V=U-U(x), U=|.|^{1-s}*μ, one has μ=c(-Δ)^{(d+1-s)/2}U and ∬B_xdμdμ=2∫|X-x|^{-s-1}[V-(X-x).∇V]dμ(X). So the positivity of the form is an inequality of the type "∫(-Δ)^λV.(V-(X-x).∇V)w dX>=0" with a power weight w.
Inequalities ∫(-Δ)^λu.u.w dX>=0, w the fundamental solution, are Maz'ya's *weighted positivity*; Eilertsen proved that for real λ it holds for 0<λ<=1 and n/2-1<=λ<n/2 and fails for λ in an interval [Λ_n,n/2-Λ_n], Λ_n->1, non-empty for n>8.
Our condition has the same shape: it holds for min(s,d-s)<=3 and fails in the middle for large d (d>=12). In our case the exact set of exponents is known, namely (G).

---

# B. Literature

## B.1. What was searched for the identity (21 December 2026, 20:55–22:30 PT)

- Web search: "identity L^2 norm Riesz transform of measure Weiss monotonicity formula square function"; "stationary Riesz interaction energy monotonicity Mellin transform spherical harmonics"; "Mateu–Prat–Verdera conjecture solved 2026"; "Riesz transforms uniform rectifiability higher codimension 2026"; "weighted positivity fractional Laplacian";
  "Riesz transform measure monotonicity formula rectifiability David–Semmes"; "symmetrization Riesz kernels positive after integration Menger curvature higher dimension"; "Tolsa 2026 Riesz transform higher codimension"; "sum of square functions spherical harmonics gamma digamma d<=11"; "Wiener test of order one weighted integral identity"; "Pohozaev identity Riesz potential lower bound Riesz transform"; "David–Semmes problem Heisenberg group method".
- arXiv (abstracts): the record of the queries is in B.3.
- Papers opened for this purpose: Farag 1999 and 2000 (no pointwise non-negative symmetrization for the Riesz kernels of dimension m>=2); Prat 2004, Lemma 4.2 (p_s is comparable to L^{-2s} for 0<s<1 and changes sign for s>1); Lerman–Whitehouse, *High-dimensional Menger-type curvatures II*, arXiv:0809.0137 (they state that the link between their curvatures and the L^2 norm of the Riesz transform is open);
  Eiderman–Nazarov–Volberg 2010, Lemma 5.1 (upper bound for the symmetrized kernel); Eilertsen 2000; Mayboroda–Maz'ya 2009 (weighted identities with spherical harmonics in logarithmic coordinates for the biharmonic operator); the unrefereed preprint on higher codimension (heights, fractional energy, packing); Cao, arXiv:2612.21895 (Heisenberg group; energy of height functions); Chen–Liu–Liu, arXiv:2609.32179 (reflectionless measures, orthogonal energy);
  Tolsa, ICM 2026, arXiv:2607.16457 (Question 4.4: the David–Semmes problem for 1<n<d-1 is open).
- None of them contains the identity of Theorem 2, a decomposition of ∫|R^sμ|^2dμ into non-negative terms for s>1, or the criterion (G).

## B.2. Verdict and credit

| Claim | Verdict |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL |
| Theorem 2 | NEW AS FAR AS WE CAN TELL; for s=d-1 it is the integrated form of a known formula (Weiss 1999 for obstacle type problems); the use for Riesz transforms of measures was not found |
| Theorem 2', 3, 6 | NEW AS FAR AS WE CAN TELL |
| Theorem 4, 1<s<d-1 | NEW AS FAR AS WE CAN TELL; for d-1<s<d known (Jaye–Nazarov–Reguera–Tolsa 2020) |
| Theorem 5(a), 2<=n<=d-2 | no refereed proof known; claimed for all pairs by an unrefereed preprint of 2026 with a different method; for n=d-1 known (Nazarov–Tolsa–Volberg 2014) |
| Theorem 5(b),(c), 2<=n<=d-2 | NEW AS FAR AS WE CAN TELL; for n=d-1 known (Nazarov–Tolsa–Volberg 2014; Dabrowski–Tolsa 2021/2026, Tolsa 2021) |
| Corollary 7 | NEW AS FAR AS WE CAN TELL |
| Proposition A.1 | the upper bound is known, the two-sided form is new for 1<s<d-1 |
| Proposition A.2 | NEW AS FAR AS WE CAN TELL |

*Credit.* Symmetrization of ∫|Rμ|^2dμ: Melnikov, Melnikov–Verdera (s=1), Mateu–Prat–Verdera (0<s<1). Square functions and rectifiability: David–Semmes, Mattila–Preiss, Mayboroda–Volberg, Jaye–Nazarov–Tolsa. Conical measures and the composition of two dilations: standard in geometric measure theory (tangent measures, Mattila, Preiss) and in free boundary problems.
Domination from above and from below (6.4): Jaye–Nazarov–Volberg, Jaye–Nazarov, Jaye–Nazarov–Reguera–Tolsa. Positivity of Mellin multipliers and its failure in high dimension: Maz'ya, Eilertsen. The identity itself was found independently twice in this project (`SKETCH.md`; `catalog/recheck/sweep2_B.md`, Section 0.1).

