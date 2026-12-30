Curated by Paata Ivanisvili

# N091, hostile audit of `targets/large-components-flips/constructor_S.md` (version 2, md5 53f03916b184cdc81e9330a6bb5857da)

Start: Wed Dec 30, 12:23 AM Pacific, 2026. End: see the last line. I read the sheet N091, the text (Sections 1–5) and Theorem 4 of `other_reader_notes_N.md` (md5 903581e6a9ab4499db34219bca6efe10) line by line and recomputed all estimates. I opened no other report on this target and no blind report. Programs: `n091_S_audit_code/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem B: E N_{R/4} ≥ c n^{0.01}π₄^{(n)}(R) − 3, R₀ ≤ R ≤ n^{0.4} | **VALID** |
| Theorem C: E N_R ≥ c n²(π₄^{(n)}(4R)/R)^C − C | **VALID WITH FIXES** (F1, F2 in Section 4; both short, no exponent changes) |
| Theorem 4 of the notes N (π₄ ≥ cρ^{−C₂}), used for the corollaries | **VALID** (checked here; the classical facts it quotes were not) |
| Corollary B′ | **VALID** |
| Corollary A: c n²R^{−C} ≤ E N_R ≤ C n²R^{−1−c}, 1 ≤ R ≤ cn | **VALID** (one wrong item number, F4) |
| Credit | **to be fixed** (F3): the scheme of Sections 2–4 is that of Nazarov and Sodin 2020 |

Section 6 of the text makes no claim; I did not audit its heuristics.

## 2. The points named by the author

* **(F2).** Correct for n ≥ n₀. In the variables f(x), ∇f(x), r^{−1}(∇f(y)−∇f(x)), r^{−3}(f(y)−f(x)−(r/2)∂_u(f(x)+f(y))) the covariance matrix is bounded above and below, the change of variables has the determinant r^{−5}, and for values ≤ r³ the new variables stay bounded. In Lemma 1 it is used with values ≤ n^{−0.9} and r ≥ n^{−0.07}, in Lemma 9 with values ≤ θ^{39} and r ≥ θ^{11}: allowed (n^{−0.9} < n^{−0.21}, θ^{39} < θ^{33}).
* **Lemma 3 (ii), Lemma 4.** Correct, see 3.1.
* **Proposition 8 (b), (d).** Correct. (b): for D′ ≠ ±D the two closed curves in the projective plane meet, and D∩(±D′) = ∅, so they meet at a vertex; every bad domain then has a corner at one fixed vertex, which gives ≤ 4. (d): all G_u, 0 < u ≤ 1, have non-zero values at all points ±p_i, so by Lemma 3 (i) there is no critical zero; the points y₁, y₂ have |g′| ≥ 3C₁s > |G_u−g′|, so they never meet the nodal set.
* **(N) and Lemma 10.** Correct after F1 and F2, see 3.3.

## 3. The three points that decide the validity, with my own derivation

**3.1. Independent coins without independence of the field (Lemmas 2–4).** Let T_ε be the map f ↦ g_{εf(p)} on {f ∈ 𝒢}. It is well defined and injective for fixed ε once the unordered set 𝒫 is known, and by Lemma 3 (ii) f and T_εf have the same 𝒫. In the coordinates (p, v, g⁰), v_i = f(p_i), it is v ↦ εv. By Kac–Rice the law of f in these coordinates has the density q_p(v)Π|det∇²(g⁰+Σv_jh_j)(p_i)|. Under v ↦ εv the first factor changes by exp(O(ks²)), each determinant (≥ η²/2) by O(s log n); with k ≤ n^{0.2}, s = n^{−1.99}, η = n^{−0.06} the product changes by 1+O(n^{−1.67}log n). So T_ε changes the measure by 1+o(1), and averaging over ε costs nothing. The only non-trivial input is the invariance of 𝒫. A new point x of 𝒫 would be far from 𝒫, where f changes only by C₁a = C₁s n^{−0.2} in C²; so f itself would have a critical point with | |f|−s | ≤ C₁a, or a degenerate one, or a point of 𝒫 there. The second and the third property in (4) exclude the first two, the definition of 𝒫 the last.

**3.2. Many large domains from V four-arm saddles (Proposition 8).** Let V saddles of a function g′ on the sphere have the value 0. Faces: 2−V+2V+(q−1) ≥ V+2. The 4V corners are distributed over at least V+2 domains, so more than 5V/9 of them have 1 to 8 corners. If the values at all corners of such a domain D (sign σ) get the sign −σ, then D is cut off; for coins this has probability ≥ 2^{−8}. After the change D is still large, because it contains a point near a corner p and a point at distance about 3R/4 from p: the nodal lines that bound the corner have to leave B(p,R). This is the only place where the four arms are used, and only for the saddles in the graph; saddles without four arms are resolved beforehand by their own coins. In the scenario of one tree-like nodal line the argument gives cV separate large domains, as it should.

**3.3. Theorem C: why the inverse map has boundedly many values.** f_D arises from f by changing the signs of ≤ 8 values at distances ≥ R₁ from each other; the density changes by a factor ≤ 2. It remains to recover the set P from (f_D,D′). P is the set of the weak contacts adjacent to D′; this needs that the set of contacts next to the domain does not change along the path f_t. It could change in two ways. (a) A contact appears or disappears: its value or one of the clean conditions is then at the threshold, up to s′; these points form E(f), with E#E(f) ≤ Cn²(sθ^{20}+s′). (b) The domain is joined or cut at a saddle q far from P: if two sectors at q are joined in B(q,R), only a part inside B(q,R) is gained or lost; otherwise q has four arms to the distance R, and by Kac–Rice in (u,q) with the speed ≤ C|v|R₁^{−1/2} the mean number of these events is ≤ Cn²s′. Both numbers are small against the mean number of contacts, ≥ cn²sπ₄(4R) ≥ cn²sθ, because s′ = C₀sθ³. The integral over the path is right: with x = |1−2u|, ∫₀¹|w|x^{−2}1{x > |w|/s}dx = s−|w| ≤ s.

## 4. Issues, with the complete text of each fix

Fatal: none.

**F1 (to be fixed; 5.1, 5.3).** *Defect.* A clean point moves by up to Cs/η when f changes by Cs. So on the circle d(x,p) = 4R the function changes by up to C𝓁s/η, which is much larger than Ks. Hence "clean ⇒ weakly clean" is not proved for (c3), nor "z₀ clean ⇒ z₀ ∈ L(f)". The outer radii in (c0), (c2), (c4) have the same (harmless) boundary effect. *Fix.*
(a) Add to the parameters: "T = s/η² = sθ^{−20}". Replace (c3) by "(c3) there is no x with d(x,p) = 4R, |f(x)| ≤ T, |∂_τf(x)| ≤ T".
(b) Replace the definition by: "*Weakly clean* means the same with K/2, T/2, 2𝓁, η/2, b/2 in place of K, T, 𝓁, η, b and with the radii 2R₁ in (c0), R₁ in (c2), 4R in (c4) diminished by 1; *very weakly clean* the same with K/4, T/4, 4𝓁, η/4, b/4 and these radii diminished by 2. If two functions differ by ≤ Cs in C³ on B(p,2R₁) and K is large, a clean point of one is a weakly clean point of the other, and a weakly clean point is very weakly clean: the point moves by ≤ Cs/η, so on the circles of radius 4R about the two points the functions and their derivatives along the circle differ by ≤ C𝓁s/η ≪ T. (Where a weak contact is involved, distances '≥ R₁' below mean ≥ R₁−2.)"
(c) Lemma 9 (i): "(c3), mesh width T: C n²s·(R/T)·T·T𝓁 = C n²s·RT𝓁" (this is ≤ C n²sθ^{79}𝓁).
(d) In 5.3 after "(if z₀ is clean, then z₀ ∈ L(f) by (c2), (c3))" add: "Compare first f_t and f on the same disc B(z₀,4R): they differ by ≤ Cs, so by (c2), (c3) for z₀ the sectors at the critical point are joined there for both or for none. Then move the centre from z₀ to z, by ≤ Cs/η: by (c3), with the tolerance T, the nodal set of f_t is transversal to all circles in between."

**F2 (to be fixed; (N), Lemma 10).** *Defect.* P is read off at the time τ itself, but (N) is stated for t < τ; and if the domain is cut at q at the time τ, it is then the union of two domains, so P is not the set of the contacts next to one of them. *Fix.* In (N) write "t < τ, or t = m and τ = ∞, or t = τ < ∞, where D_τ then means the set of the points that lie in D_t for all t < τ close to τ" (same proof; so q is not a weak contact of f_τ). In Lemma 10 write "D_τ is a nodal domain with a sector at q of g − Σg(z)χ_z, or the union of two of them with opposite sectors at q: at most 6 possibilities", and 2^{14} for 2^{13}.

**F3 (to be fixed; credit).** The text has no credit paragraph. Add at the end of Section 1: "*Credit.* The scheme of Sections 2–4 is due to F. Nazarov and M. Sodin, *Fluctuations in the number of nodal domains* (J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730): the few, widely separated critical points with values of size n^{−2+ε} (their Section 9), the independence of the signs of these values (Section 10), the graph of degree four and Euler's formula for the number of faces with few vertices (Section 12.3), and the faces that meet antipodal vertices (Section 14.3, Lemma 22). They use it for the variance of the number of components. New here: only saddles with four long arms are kept in the graph, and the domains that are cut off are then large (Proposition 8 (d)); the exact comparison of measures in Lemma 4; Theorem C. Four-arm saddles: D. Beliaev, M. McAuley, S. Muirhead (Electron. J. Probab. 25 (2020), no. 93)."

**F4 (wrong number; Corollary A).** "The upper bound is on the sheet (item (2))": read "item (1)"; item (2) is the plane.

**F5 (cosmetic).** For "Theorem 4 of `other_reader_notes_N.md`" cite Theorem A of `targets/nodal-large-components-uncond/constructor.md` (md5 d4f8253ce15fed7531123b4e337a0d5f): the same statement, written out in full there.

## 5. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| (F1)–(F3) | decay, independence at a point, density r^{−5}, Borell | correct |
| Lemma 1 | six exponents of n (also by program): −0.23, −0.38, −0.60, −0.38, −0.19, −1.78 (up to log²); second moment | correct, ≤ n^{−0.18} |
| Lemmas 2, 3 | Gram matrix, kn^{−0.4} ≤ n^{−0.2}; (i)–(iii); Newton step 3C₁a n^{0.1} | correct |
| Lemma 4, 5 | see 3.1; det ∇²f = v²/4−λ² up to O(1/n); (n^{0.02}n^{−0.18})^{1/2} = n^{−0.08} | correct |
| Lemmas 6, 7 | both directions; tree of domains, δ < d/2 | correct |
| Proposition 8 | (a)–(d), n even and odd | correct |
| 5.1, Lemma 9 | exponents of θ: 40, 67, 79 (with F1), 23, all ≥ 20 | correct with F1 |
| 5.2, 5.3, (N) | D is also a domain of f̂₀; short events change only a part in B(q,R); adjacency to a weak contact is constant in time | correct with F1, F2 |
| Lemma 10 | Jacobian is block triangular; speed; ∫ ≤ s; 2^{14} choices | correct with F2 |
| 5.5 | D′ ⊂ D_m, connected; diam ≥ 2R by (c4), b²/𝓁 ≫ s; D ↦ D′ injective for fixed (P,S) | correct |
| Notes N, Step 1 | curves in the projective plane; Kac–Rice constant: N²/4 zeros per path, so π₄ ≥ (2−o(1))N^{−2} | correct |
| Notes N, Step 2 | n²max\|P̃^k−J_k\| constant (program, n = 50…400) | correct |
| Notes N, Step 3 | counts (i)–(iv), order of d, λ, ρ₁, d₂, c₁; both cases of the claim; Cameron–Martin shift only in the modes k ≥ 3 | correct |
| Notes N, end | even n ⇒ plane wave ⇒ every n, ρ ≤ n^{c₂} | correct |
| Corollaries | B′: n^{0.01−0.005}; A: three ranges of R | correct with F4 |

## 6. What remains unchecked

The classical facts used as quoted: Kac–Rice with marks, Bulinskaya, Borell, Łojasiewicz's inequality (in the count of Theorem 4; no explicit exponent), Cameron–Martin, curves in the projective plane. Items (1) and (6) of the sheet, used in Corollary A. Theorem 5 of the notes N (not used here). The heuristics of Section 6.

## 7. Closing paragraphs

**(1) The question of the sheet, and what this adds.** The question (order of the mean number of components of diameter ≥ n^{−α}, 0 < α < 1) stays open; Theorems B and C give growth only for α close to 1. Compared with what is there:
* Item (6) of the sheet has, for 1 ≤ R ≤ cn, the lower bounds c(n/R)²e^{−CR} and ½. The unconditional bound that was just integrated (Theorems A, B of `nodal-large-components-uncond`) gives n^{2−C_*β} components with diameters between n^{−1+β} and n^{−1+C_*β}, for n ≥ n₀(β); it needs the *upper* bound for four arms from N096.
* **New here:** (i) a general implication: a lower bound for π₄^{(n)}(4R) at *one* distance R gives many components of diameter ≥ R, without any upper bound for four arms; so the growth for α close to 1 has a second proof that does not depend on N096. (ii) Corollary A, a power bound from both sides for *all* n and 1 ≤ R ≤ cn, with absolute constants. It is not stated in the integrated text (it could be derived from its plane version and the coupling, for R ≤ n^{small}).
* **Not new:** the range of α; the conjectured order; diameters in a fixed dyadic window.

*Recommendation:* one short item, placed directly after the unconditional bound; no new headline, no change of status, no separate paper. Proposed text: "*From four arms to many large components.* There are absolute constants c, C > 0 and R₀ such that for all n and R₀ ≤ R ≤ cn the mean number of nodal components of diameter at least R/n is at least cn²(π₄^{(n)}(4R)/R)^C − C. With the lower bound for π₄^{(n)} above and items (1), (6) this gives cn²R^{−C} ≤ E N_R ≤ Cn²R^{−1−c} for all n ≥ 1 and 1 ≤ R ≤ cn. The proof changes the signs of the values of f_n at a few low saddles with four long arms, so that a nodal domain is cut off; the scheme is that of Nazarov and Sodin [NS20]. No upper bound for π₄ is used."

**(2) Novelty and credit.** One search, together with the searches of the sheet: I found no lower bound of this kind for large nodal components. The mechanism (independent signs at near-critical saddles, graph of degree four, Euler's formula) is that of Nazarov and Sodin 2020 and has to be credited (F3). New as far as I can see: its use for *large* components through four-arm saddles, and the density version with one domain at a time.

End: Wed Dec 30, 12:34 AM Pacific, 2026. Curated by Paata Ivanisvili
