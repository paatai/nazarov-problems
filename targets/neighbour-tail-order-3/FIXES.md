Curated by Paata Ivanisvili

# N066, neighbour-tail-order-3: fixes for constructor_A.md

Written Wednesday 30 December 2026, 02:04 PT, by the constructor of `neighbour-tail-order-2`, after the hostile audit `n066_A3_audit_hostile.md` (valid with fixes I1, I2; cosmetic remarks I3-I6).
Applies to the version with md5 9a558745ec701703ac7cf18a360610b1. **That file is not changed: the blind reader is still working. Apply these replacements after his report.**
Every "Old" text is copied exactly and occurs exactly once in that version. No theorem, lemma or corollary changes.
Dry run on a scratch copy: all 15 replacements apply; the corrected text then has the md5 55616faa789341bde22dbd27e17a77d6.

## Fix 1 (I1, required): hypothesis in (G4)

**1a. Section 3, (G4), first sentence.** Old:
```
Let R_1 be an odd integer >= 101.
```
New:
```
Let R_1 be an odd integer >= 101 with 64(log R_1)/R_1 <= 1/2, that is, R_1 >= 867 (the condition ε <= 1/2 of [AT, Lemma l:slow], which is used in Step 3 there).
```

**1b. Section 3, (G4), end of the last sentence.** Old:
```
where both brackets b_1, b_2 tend to 0 as R_1 -> infinity.)
```
New:
```
where both brackets b_1, b_2 tend to 0 as R_1 -> infinity: log b_1 = -λ_0e^{-4}(log R_1)²+O(log R_1) with λ_0 from [AT, Lemma l:size], and log b_2 <= CR_1-cR_1 log R_1. If b_1, b_2 <= 1, one can take κ(R_1) = min_i log(1/b_i)/100-5-log 2; for the other R_1 put κ(R_1) = 0, then the bound is trivial.)
```
*Reason.* Among the odd integers >= 101 the condition holds exactly from 867 on (0.5004 at 865, 0.4994 at 867; (log R)/R decreases). (G4) is used only in Theorem C, step 1, where R_1 is large.

## Fix 2 (I2, required): status of [Up, Theorem 1]

**2a. Section 2 (ledger), row "Lemmas 0-4, Theorem A".** Old:
```
Sections 4-7; checked once by the author, not audited |
```
New:
```
Sections 4-7; hostile audit 30 December 2026: valid; uses [Up, Theorem 4(a)] |
```

**2b. Section 2, row "Lemmas 5, 6".** Old:
```
Section 8; not audited; uses (G3) |
```
New:
```
Section 8; hostile audit 30 December 2026: valid; uses (G3) |
```

**2c. Section 2, row "Theorems B, C, Corollaries 1, 2", and one new row after it.** Old:
```
Section 9; not audited; Theorem C uses (G4), B and Corollary 1 use [Up, Theorem 1] |
```
New:
```
Section 9; hostile audit 30 December 2026: valid with two small fixes, included here. Theorem B and Corollary 1 depend on [Up, Theorem 1]. Theorem C uses (G4) and takes from [Up, Theorem 1] only the number c_0 > 0 and the description of the saddles s_k; its proof needs only T -> ∞ |
| [Up, Theorem 1] and [Up, Theorem 4(a)] | [proof given] in `targets/neighbour-tail-upper/constructor_A.md` (md5 cddd06f2b36e25e52decc7aac9283a0f). That target has no audit and no blind reconstruction of its own; both statements were checked line by line in the hostile audit of the present text and found correct |
```

**2d. Section 3, first line.** Old:
```
(F1)-(F6) and Theorems 1, 4 of [Up]; [AT] =
```
New:
```
(F1)-(F6) and Theorems 1, 4(a) of [Up] (status: Section 2); [AT] =
```

**2e. Section 9, proof of Theorem B.** Old:
```
By [Up, Theorem 1] and its proof, outside an event of outer probability <= C_0e^{-NY} = C_0exp(-N^{7/5}), all s_k lie within distance N² of z,
```
New:
```
By [Up, Theorem 1] and the paragraph "Positions" of its proof (for z = 0 all s_k lie in the square |Re ζ|, |Im ζ| <= N²/16), outside an event of outer probability <= C_0e^{-NY} = C_0exp(-N^{7/5}), all s_k lie within distance N² of z,
```
*For a sheet only.* Then add at the end of Theorem 1 in `targets/neighbour-tail-upper/constructor_A.md`: "Outside the same event all s_k lie in D(z,N²)." I have not changed that file.

## Cosmetic (I3-I6, optional)

**3 (I3). Section 1, end of the definition of D-short.** Old:
```
is contained in D(s,D).
```
New:
```
is contained in D(s,D). (If there is no admissible arc, (s,e) is D-short. In a (D,K)-regular cell this does not happen for strongly T-thin pairs with T >= T_*, see Lemma 4.)
```

**4 (I4). The distance R(D,K) gets the name R_*(D,K); the set of regular functions keeps the name R(D,K).** (The letters R_0 and L proposed in the audit are taken: (8.2) and Lemma 1.) Four places.
Section 7, Step 2. Old:
```
So for R >= R(D,K) the matrix
```
New:
```
So for R >= R_*(D,K) the matrix
```
Section 7, Step 3, claim. Old:
```
for S >= S_*, R >= R(D,K).*
```
New:
```
for S >= S_*, R >= R_*(D,K).*
```
Section 7, Step 3, off the diagonal. Old:
```
by the choice of R = R(D,K).
```
New:
```
by the choice of R = R_*(D,K).
```
Section 9, Theorem C, step 4. Old:
```
mutual distances >= R(D,K), where
```
New:
```
mutual distances >= R_*(D,K), where
```

**5 (I4). Section 7, Step 1: one constant B.** Old:
```
Let B be as in Lemma 2 and κ := 1/(4B);
```
New:
```
Let B be the larger one of the constants B in Lemmas 1 and 2 (both lemmas remain true with a larger B), and κ := 1/(4B);
```

**6 (I5). Section 7, Step 3: definition of Φ_j.** Old:
```
is defined and C² on Q, and |Φ_j(t)| <= e^{-S/2} for all t in Σ_α, because Δ_α(H) depends only on H and the label.
```
New:
```
is defined and C² on Q; here the label α_j is continued from t° along Q. For t in Σ_α the offset of the (κ,S)-connection of F_j^t with this label is the same number Φ_j(t), because σ(F_j^t) meets J_δ(F_j^t) only once (Section 5). So |Φ_j(t)| <= e^{-S/2} for all t in Σ_α.
```

**7 (I6). Section 8, proof of Lemma 5.** Old:
```
Let M = K^{1/10}, K large.
```
New:
```
Let M = K^{1/10}, K >= K_0(D); for K < K_0(D) the claim is trivial if C_D is large enough.
```
