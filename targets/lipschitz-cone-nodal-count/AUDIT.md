Curated by Paata Ivanisvili

# AUDIT — target `lipschitz-cone-nodal-count` (N099; 22 December 2026, PT)

**Problem.** N099 (catalog P132-Q1), remark after Lemma 4 in A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244. Let h ≢ 0 be harmonic in Ω, continuous on the closure and zero on ∂Ω ∩ B, where ∂Ω ∩ B is a Lipschitz graph. Is the doubling index N_h(x₀,r) bounded, uniformly for x₀ ∈ ∂Ω ∩ ¼B and 0 < r < R/16? (The name of the folder is historical. The target concerns the doubling index, not the number of nodal domains.)
**Result.** No, for every d ≥ 3, for arbitrary and for small Lipschitz constant, already for C¹ domains. **VERIFIED** (two independent complete proofs). Consequence: strong unique continuation at boundary points fails for C¹ domains. For d = 2 the answer is yes (sheet, item (2)).

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | a2762fb7e256bba8d4102bc55e63f142 as audited; 0dea41a1280c0708d3c9f5813c51dc5d with the appended errata | Theorem 1 (d = 3), Theorem 2 (d ≥ 4), Corollary 3; first proof |
| `constructor_A2.md` | 065adb6fe8f9f0fcb3ebda0e6184e2f5 | nine remarks (order of constants, notation, one misprint, bounded C¹ domains, bad set of dimension d − 3, nodal domains) |
| `audit_hostile_A.md` | cb6b0e2abbb9545953ec4da315c0ee92 | hostile audit |
| `blind_statements_A.md` | 83cf1be02ee86efe359810d882f2dd80 | level 1: statements only |
| `blind_reconstruction_A.md` | e3aeac4ae5c84067417593f6a1db333e | second, different, complete proof |
| `code_A/` | – | exponents of cones (illustration only); no proof uses a computation |

## 2. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | preliminary version 00:18, final 01:40 | Lemmas 1–5, Theorems 1, 2, Corollary 3: VALID, every step derived again; eight fixes F1–F8, text only |
| Blind reconstruction A, level 1 | 00:12–01:55 | all claims VALID, own complete proof by a different mechanism; no correction |
| Reading of the blind proof by the recorder (= author of the hostile audit) | 01:56–02:10 | no gap; see Section 4 |

**Fixes.** F1–F8 are listed in the section "Errata after the audit" at the end of `constructor_A.md`. They concern the wording of the proposed sheet text, the list of open questions, two missing references and one misprint in a remark. No step of the proof changes. The sheet uses the corrected wording.

## 3. The two proofs

1. *`constructor_A.md`.* In circular cones of half-angle γ the zonal exponents behave like πj/γ and the sectoral ones like m/sin γ. So the modes of degree N and N + 1 are in the opposite order in a slightly narrower or wider cone (Lemma 2). Step lemma (Lemma 3): a small change of the boundary at one scale changes the angle and gives prescribed values to finitely many coefficients at the vertex (Hadamard's formula, linear independence, Brouwer). Closing and reopening the cone with exact cancellation of the slowly decaying modes raises the degree by one (Lemma 5); iteration with slopes tending to 0.
2. *`blind_reconstruction_A.md`.* Only cones narrower than the half-space. The p-th exponent, p = b(b+1)/2, meets the (p+1)-st one at an angle π/2 − a, a ≤ 22/b (Lemma 2, Sturm comparison). The leading exponent is moved along the p-th branch and back along the (p+1)-st one; at each crossing the leading vector is turned inside the eigenspace by a slow perturbation that is not rotationally symmetric (Lemmas 6, 7). Each move is inserted at a very small scale; the lower coefficients are removed by a change of the boundary data on |y| = 1 that tends to 0 (Lemma 9). By-product: slopes of order 1/b at the scales where the degree is about b. By Theorem 1 of `targets/boundary-doubling-modulus` this order cannot be improved.

## 4. Notes of the recorder on the blind proof

Read completely, after the verdict of the hostile audit. Recomputed:
- Lemma 1 (derivatives of latitude and logarithm; |∇f| ≤ 2(|α| + |α_t| + |α_φ|)).
- Lemma 2: the expansion of 1/sin², both bounds for the exponents, the choice q² − 1 = 27/b (8.64 b > 2b + 2), a ≤ 22/b. Own numerical test (collocation, all orders m, with multiplicities): the p-th and the (p+1)-st exponent first meet at a = 2.53/b, 2.15/b, 2.02/b for b = 20, 40, 60, between the sectoral mode of order b and a mode of order 1.
- Lemmas 3 and 4: symbol of the operator in the weighted spaces, position of the weight relative to the exponents.
- Lemma 6: the commutator [Ξ, Δ_S] and the boundary term −B(G), the sign in (5.2), the orders η^{±1/2} in (5.3)–(5.5), the behaviour at t → −∞. Lemma 6′: B(G)u = −(2μ+1)u′.
- Lemma 7 (v): the three ranges of radii; the difference to the outer cone is of lower order because κ₀ = μ − γ/2 lies below all exponents of the cluster.
- Lemma 9: the bound m ≤ m/2 + C e^{−νT}, the estimate of ĥ − h on B_ρ, the order in which q and z are chosen. Lemma 10: the chain of bases by compactness, the count |𝓛| < p ≤ |𝓛| + |J|.
- Section 8: (8.1)–(8.3) cover all radii; slopes at most 50/b.
- Remark on Section 9 there: "the factor 2 alone is not formally enough" refers to that computation. The formula in §6 of `constructor_A.md` gives Theorem 2 from Theorem 1 with the factor 2.

## 5. Known and new

*Known:* bounded index for C^{1,Dini} domains (Adolfsson–Escauriaza 1997, Kukavica–Nyström 1998), convex domains (Adolfsson–Escauriaza–Kenig 1995), d = 2; growth at most r^{−a} for small constant (the source); at conical points the index has a limit in (0, ∞] (Kriventsov–Li 2025, who leave the value ∞ open); for C¹ domains the normal derivative vanishes at most on a null set (Tolsa 2023). The scheme goes back to Pliś (1963) and Miller (1974) for operators with Hölder continuous coefficients in the interior.
*New as far as we can tell:* the theorem; no earlier example of an unbounded index, or of infinite order at a boundary point near which h = 0 on the boundary, was found (46 arXiv queries, works citing ten key papers, web, older literature). It also answers a question of Gallegos (Calc. Var. PDE 62 (2023), 113, "Further questions"): points of infinite vanishing order can occur in the Lipschitz case, for every d ≥ 3.
*Not contradicted:* Tolsa's theorem. The points of infinite order in the examples form a single point (d = 3) or a set of dimension d − 3.

## 6. Open

The sharp modulus of continuity of the normal (d ≥ 3), see `targets/boundary-doubling-modulus/AUDIT.md`; a quantitative bound in the plane; log-spiral vertices with large twist; log-periodic vertices.

## 7. Record

Recorded on the sheet N099 (answered negatively, "disproved") on 22 December 2026, 02:11 PT, together with the complement `targets/boundary-doubling-modulus`. Older positive results: `targets/boundary-doubling-lipschitz/AUDIT.md`.
